"""Independent post-grade SVD, eligibility, dual-checkpoint, native-stability,
cross-score, and Gate A-E verifier for the Rung 31 directional-shell study.

Does NOT import directional_verify, directional_grade, or directional_native.
Independently computes:
- Proper-rotation Kabsch SVD C-alpha RMSD, size-normalized Ds, and Rg.
- Strict target-wide recognition eligibility from raw case labels & balance records.
- All three restart endpoints at BOTH move-4 (sweep 32) and move-8 (sweep 64) checkpoints,
  under common, iso-common, and own-law selectors.
- Neutral static prepack polar and full scores (including accuracy, mean_gap, median_gap).
- Native-fold stability drift & |dRg| directly from raw native_trajectories.json.gz.
- All preregistered Gates A-E per (target x stratum) cell and shared verdicts + pass counts.
- All sealed end, mid, neutral, and radius-baseline pair choices and recognition splits.
"""
from collections import defaultdict
from pathlib import Path
from statistics import fmean, median
import sys

import numpy as np
from scipy.special import i0e, i1e

from check_collective_return import read
from check_elastic_results import measured
from contact_panel import digest, encode, require
from directional_worker import ARMS, HB_R, HB_WEIGHT, N_SHARDS, PRIMARY_ARM, WEIGHT
from tip_archive import checked, save

TOL = 1e-8
SMD_LIMIT = 0.10
STRATUM_KS_LIMIT = 3.0 / 12.0
POOLED_KS_LIMIT = 4.0 / 24.0
RG_CALIPER = 0.05
COMFORT_FIELDS = ("strain", "clash", "local", "backbone")
SHARED_GATE_KEYS = (
    "gate_A_neutral", "gate_A_dynamic", "gate_A_dynamic_iso_sel", "gate_A_directional",
    "gate_B_directional", "gate_B_restoration",
    "gate_C_motion", "gate_C_native", "gate_C_native_mid", "gate_C_motion_and_native",
    "gate_D_recognition_common", "gate_D_recognition_own",
    "gate_E_hb_refinement", "gate_E_hb_recognition_common", "gate_E_hb_recognition_own",
    "gate_E_np_refinement", "gate_E_np_recognition_common", "gate_E_np_recognition_own",
)


def _svd_rmsd(x, ref):
    p = np.asarray(x, float)[:, 1, :]
    q = np.asarray(ref, float)[:, 1, :]
    pc = p - p.mean(axis=0, keepdims=True)
    qc = q - q.mean(axis=0, keepdims=True)
    h = pc.T @ qc
    u, _, vt = np.linalg.svd(h)
    r = vt.T @ u.T
    if np.linalg.det(r) < 0.0:
        vt[-1, :] *= -1.0
        r = vt.T @ u.T
    diff = pc @ r.T - qc
    return float(np.sqrt(np.mean(np.sum(diff * diff, axis=1))))


def _indep_rg(x):
    ca = np.asarray(x, float)[:, 1, :]
    c = ca - ca.mean(axis=0, keepdims=True)
    return float(np.sqrt(np.mean(np.sum(c * c, axis=1))))


def _indep_shape(x, ref):
    arr = np.asarray(x, float)
    r = _indep_rg(arr)
    r0 = _indep_rg(ref)
    d = _svd_rmsd(arr, ref)
    ds = _svd_rmsd(arr * (r0 / r), ref)
    require(abs(d * d - (r - r0) ** 2 - (r / r0) * ds * ds) < 1e-7, "indep scale identity")
    return d, ds, r, abs(r - r0)


def _indep_vmin(c, r):
    c = np.asarray(c, float)
    r = np.asarray(r, float)
    out = np.zeros_like(c, dtype=float)
    mask = (c > 0.0) & (r > 0.0) & (c * r > 4.0)
    if np.any(mask):
        cm, rm = c[mask], r[mask]
        lo = np.zeros_like(cm)
        hi = 0.5 * cm * rm
        for _ in range(64):
            mid = 0.5 * (lo + hi)
            up = cm * (i1e(mid) / i0e(mid)) > 2.0 * mid / rm
            lo = np.where(up, mid, lo)
            hi = np.where(up, hi, mid)
        km = 0.5 * (lo + hi)
        log_i0 = np.log(i0e(km)) + np.abs(km)
        out[mask] = km * km / rm - cm * log_i0
    return out


def _indep_smd_ks(left, right):
    left = np.asarray(left, float)
    right = np.asarray(right, float)
    delta = left - right
    spread = float(np.sqrt(((left - left[0]).var(ddof=1) + (right - right[0]).var(ddof=1)) / 2.0)) if len(left) > 1 else 0.0
    gap = float(delta.mean())
    smd = float(gap / spread) if spread > 0.0 else (0.0 if gap == 0.0 else None)
    t = np.unique(np.concatenate((left, right)))
    cnt = np.searchsorted(np.sort(left), t, side="right") - np.searchsorted(np.sort(right), t, side="right")
    ks = float(np.max(np.abs(cnt)) / len(left))
    return smd, ks, float(np.max(np.abs(delta)))


def _indep_eligibility(pid_pairs_by_st, labels, balance):
    all_pairs = pid_pairs_by_st["compact"] + pid_pairs_by_st["extended"]
    pooled_ok = len(all_pairs) == 24
    for field in (*COMFORT_FIELDS, "rg"):
        left = [labels[i][field] for i, _ in all_pairs]
        right = [labels[j][field] for _, j in all_pairs]
        smd, ks, _ = _indep_smd_ks(left, right)
        if smd is None or abs(smd) > SMD_LIMIT or ks > POOLED_KS_LIMIT + 1e-12:
            pooled_ok = False
    require(pooled_ok == all(balance["pooled"]["gates"].values()), "indep pooled balance gate parity")

    st_oks = {}
    for st in ("compact", "extended"):
        pairs = pid_pairs_by_st[st]
        st_bal = balance["strata"][st]
        calipers = st_bal["calipers"]
        ok_count = len(pairs) == 12
        ok_cal = ok_smd = ok_ks = ok_count
        for field in (*COMFORT_FIELDS, "rg"):
            left = [labels[i][field] for i, _ in pairs]
            right = [labels[j][field] for _, j in pairs]
            smd, ks, mg = _indep_smd_ks(left, right)
            lim = RG_CALIPER + 1e-12 if field == "rg" else calipers[field] + 1e-12
            if mg > lim:
                ok_cal = False
            if smd is None or abs(smd) > SMD_LIMIT:
                ok_smd = False
            if ks > STRATUM_KS_LIMIT + 1e-12:
                ok_ks = False
        rg_diff = np.array([labels[i]["rg"] - labels[j]["rg"] for i, j in pairs], float)
        ok_sign = ok_count and abs(int(np.sum(rg_diff > 1e-12)) - int(np.sum(rg_diff < -1e-12))) <= 2
        st_ok = ok_count and ok_cal and ok_smd and ok_ks and ok_sign
        require(st_ok == bool(st_bal["ok"]), f"indep stratum {st} gate parity")
        st_oks[st] = st_ok
    target_ok = st_oks["compact"] and st_oks["extended"] and pooled_ok
    require(target_ok == bool(balance["ok"]), "indep target ok parity")
    return dict(compact=target_ok, extended=target_ok)


def _dir_ok(vals):
    return len(vals) > 0 and fmean(vals) < 0.0 and median(vals) < 0.0 and sum(x < -TOL for x in vals) > len(vals) / 2.0


def _acc(pairs, score_fn):
    gaps = [score_fn(j) - score_fn(i) for i, j in pairs]
    wins = sum(g > 0.0 for g in gaps)
    ties = gaps.count(0.0)
    return dict(
        wins=wins,
        ties=ties,
        accuracy=(wins + 0.5 * ties) / len(pairs),
        mean_gap=fmean(gaps),
        median_gap=median(gaps),
    )


def _indep_neutral(neutral, t, iso_amp):
    I0 = np.asarray(neutral["I"], float)
    b_iso = np.asarray(t["b_iso"], float)
    b_fwd = np.asarray(t["b_fwd"], float)
    b_cone = np.asarray(t["b_cone"], float)
    b_hemi = np.asarray(t["b_hemi"], float)
    b_rev = np.asarray(t["b_rev"], float)
    r_sat = np.asarray(t["r_sat"], float)

    p_iso = float(WEIGHT * np.sum(np.maximum(b_iso - I0, 0.0)))
    p_fwd = float(WEIGHT * np.sum(np.maximum(b_fwd - I0, 0.0)))
    p_amp = float(iso_amp * p_iso)
    p_cone = float(WEIGHT * np.sum(np.maximum(b_cone - I0, 0.0)))
    p_hemi = float(WEIGHT * np.sum(np.maximum(b_hemi - I0, 0.0)))
    p_rev = float(WEIGHT * np.sum(np.maximum(b_rev - I0, 0.0)))
    v_sat = float(WEIGHT * np.sum(_indep_vmin(np.minimum(b_iso, I0), r_sat)))

    hb0 = float(t["terms"]["hb"])
    base_inh = float(t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide")))
    base_decomp = base_inh - hb0 - float(t["terms"]["directional"])
    m0 = base_decomp + float(neutral["clash"])

    rebuilt = dict(
        polar_iso=p_iso,
        polar_fwd=p_fwd,
        polar_iso_amp=p_amp,
        polar_cone=p_cone,
        polar_hemi=p_hemi,
        polar_rev=p_rev,
        score_common=m0 + p_fwd + hb0,
        score_iso_common=m0 + p_iso + hb0,
        score_iso_amp_common=m0 + p_amp + hb0,
        score_cone_common=m0 + p_cone + hb0,
        score_hemi_common=m0 + p_hemi + hb0,
        score_rev_common=m0 + p_rev + hb0,
        score_site_sat=m0 + p_iso + hb0 + v_sat,
        score_fwd_site_sat=m0 + p_fwd + hb0 + v_sat,
        score_inherited=float(neutral["score"]),
    )
    for k, v in rebuilt.items():
        require(abs(v - neutral[k]) < 1e-7, f"indep neutral {k} mismatch: {abs(v - neutral[k])}")
    return rebuilt


def _recompute_ckpt_scores(rec, hb_eq_ckpt, hb0, base_inh, base_decomp, cfg, iso_amp):
    _, shell_mode, site_law, hb_mode, _ = cfg
    sh = np.asarray(rec["shells"], float)
    I_vec = np.asarray(rec["I"], float)
    b_iso, b_fwd, b_cone, b_hemi, b_rev, r_sat = [sh[:, c] for c in range(6)]
    p_iso = float(WEIGHT * np.sum(np.maximum(b_iso - I_vec, 0.0)))
    p_fwd = float(WEIGHT * np.sum(np.maximum(b_fwd - I_vec, 0.0)))
    p_amp = float(iso_amp * p_iso)
    p_cone = float(WEIGHT * np.sum(np.maximum(b_cone - I_vec, 0.0)))
    p_hemi = float(WEIGHT * np.sum(np.maximum(b_hemi - I_vec, 0.0)))
    p_rev = float(WEIGHT * np.sum(np.maximum(b_rev - I_vec, 0.0)))
    v_sat = float(WEIGHT * np.sum(_indep_vmin(np.minimum(b_iso, I_vec), r_sat)))
    p_exp = p_fwd if shell_mode == 1 else (p_amp if shell_mode == 2 else p_iso)
    require(abs(p_exp - rec["polar"]) < 1e-7, "indep ckpt polar mismatch")
    if site_law == 1:
        require(abs(v_sat - rec["v_eq"]) < 1e-7, "indep ckpt v_eq mismatch")
    else:
        require(rec["v_eq"] == 0.0 and rec["lag"] == 0.0, "indep polar-only zero V/lag")
    m_np = base_decomp + rec["clash"] + rec["solvent"] + rec["internal"]
    hb_own = hb0 if hb_mode == 0 else hb_eq_ckpt
    out = dict(
        score_common=m_np + p_fwd + hb_eq_ckpt,
        score_iso_common=m_np + p_iso + hb_eq_ckpt,
        score_iso_amp_common=m_np + p_amp + hb_eq_ckpt,
        score_cone_common=m_np + p_cone + hb_eq_ckpt,
        score_hemi_common=m_np + p_hemi + hb_eq_ckpt,
        score_rev_common=m_np + p_rev + hb_eq_ckpt,
        score_site_sat=m_np + p_iso + hb_eq_ckpt + v_sat,
        score_fwd_site_sat=m_np + p_fwd + hb_eq_ckpt + v_sat,
        score_own=m_np + rec["polar"] + hb_own + rec["v_eq"],
        score_inherited=base_inh + rec["clash"] + rec["polar"] + rec["v_eq"]
                        + rec["solvent"] + rec["internal"] + rec["hb_eq_shift"],
    )
    for k, v in out.items():
        require(abs(v - rec[k]) < 1e-7, f"indep ckpt {k} mismatch: {abs(v - rec[k])}")
    return out


def _trial_from_raw(trial, t, ref, cfg, iso_amp):
    frames = np.asarray(trial["moves"], float)[:, 22:].reshape(8, *ref.shape)
    require(np.array_equal(frames[3], np.asarray(trial["mid"]["bb"], float)), "mid frame")
    require(np.array_equal(frames[7], np.asarray(trial["bb"], float)), "end frame")
    trace = np.asarray(trial["trace"], float)[1:].reshape(64, 3)[3::8, :2]
    accepted = trace[:, 0] > trace[:, 1]
    require(np.array_equal(accepted, np.asarray(trial["steps"], float)[:, 2] > 0.0), "accepted flags")

    start = _indep_shape(t["bb"], ref)
    prev = start
    inward = outward = sh_in = sh_out = expanding = contracting = 0
    mid_acc = mid_in = mid_out = mid_sh_in = mid_sh_out = mid_exp = mid_con = 0
    for s in range(8):
        cur = _indep_shape(frames[s], ref)
        if accepted[s]:
            d_r = cur[0] - prev[0]
            d_s = cur[1] - prev[1]
            d_g = cur[2] - prev[2]
            if d_r < -TOL:
                inward += 1
            elif d_r > TOL:
                outward += 1
            if d_s < -TOL:
                sh_in += 1
            elif d_s > TOL:
                sh_out += 1
            if d_g > TOL:
                expanding += 1
            elif d_g < -TOL:
                contracting += 1
        if s == 3:
            mid_m = cur
            mid_acc = int(accepted[:4].sum())
            mid_in, mid_out = inward, outward
            mid_sh_in, mid_sh_out = sh_in, sh_out
            mid_exp, mid_con = expanding, contracting
        prev = cur
    end_m = prev

    hb0 = float(t["terms"]["hb"])
    base_inh = float(t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide")))
    base_decomp = base_inh - hb0 - float(t["terms"]["directional"])

    # Independent HB eq from sparse hb_touched
    hb_arr = np.asarray(trial["hb_touched"], float).reshape(-1, 15) if len(trial["hb_touched"]) else np.zeros((0, 15))
    hb_eq_mid = float(HB_WEIGHT * np.sum(_indep_vmin(hb_arr[:, 7], np.full(len(hb_arr), HB_R)))) if len(hb_arr) else 0.0
    hb_eq_end = float(HB_WEIGHT * np.sum(_indep_vmin(hb_arr[:, 11], np.full(len(hb_arr), HB_R)))) if len(hb_arr) else 0.0
    require(abs(hb_eq_mid - float(trial["shell"]["hb_eq"][3])) < 1e-7, "indep mid hb_eq")
    require(abs(hb_eq_end - float(trial["shell"]["hb_eq"][7])) < 1e-7, "indep end hb_eq")

    end_sc = _recompute_ckpt_scores(trial, hb_eq_end, hb0, base_inh, base_decomp, cfg, iso_amp)
    mid_sc = _recompute_ckpt_scores(trial["mid"], hb_eq_mid, hb0, base_inh, base_decomp, cfg, iso_amp)

    return dict(
        **end_sc,
        delta=float(end_m[0] - start[0]),
        d_shape=float(end_m[1] - start[1]),
        d_rg=float(end_m[2] - start[2]),
        d_rerr=float(end_m[3] - start[3]),
        bb_hash=digest(frames[7].tobytes()),
        accepted=int(accepted.sum()),
        inward=inward,
        outward=outward,
        shape_inward=sh_in,
        shape_outward=sh_out,
        expanding=expanding,
        contracting=contracting,
        mid=dict(
            **mid_sc,
            delta=float(mid_m[0] - start[0]),
            d_shape=float(mid_m[1] - start[1]),
            d_rg=float(mid_m[2] - start[2]),
            d_rerr=float(mid_m[3] - start[3]),
            accepted=mid_acc,
            inward=mid_in,
            outward=mid_out,
            shape_inward=mid_sh_in,
            shape_outward=mid_sh_out,
            expanding=mid_exp,
            contracting=mid_con,
        ),
    )


def _indep_check_native(folder, native_doc, iso_amp):
    raw_nat = read(folder / "native_trajectories.json.gz")
    require(
        digest(checked(folder / "native_trajectories.json.gz")) == native_doc["trajectories_sha256"],
        "native trajectories sha256",
    )
    A1 = PRIMARY_ARM
    A4 = "single_fwd_hb_live_np_live"
    nat_ok_end = {}
    nat_ok_mid = {}
    max_nat_err = 0.0
    for pid in ("1vii", "1crn", "1pgb"):
        ref = measured(pid)[1]
        r0 = _indep_rg(ref)
        row = raw_nat[pid]
        t = row["initial"]
        end_drifts = {}
        mid_drifts = {}
        avg3_drifts = {}
        iso_drifts = {}
        for arm, cfg in ARMS.items():
            parsed = [_trial_from_raw(tr, t, ref, cfg, iso_amp) for tr in row["arms"][arm]]
            st_e = min(range(3), key=lambda k: parsed[k]["score_common"])
            st_i = min(range(3), key=lambda k: parsed[k]["score_iso_common"])
            st_m = min(range(3), key=lambda k: parsed[k]["mid"]["score_common"])
            require(
                st_e == row["starts"][arm]
                and st_i == row["starts_iso"][arm]
                and st_m == row["mid_starts"][arm],
                f"native start {pid}/{arm}",
            )
            re_doc = native_doc["targets"][pid]["arms"][arm]["end"]["common"]
            ri_doc = native_doc["targets"][pid]["arms"][arm]["end"]["iso"]
            ra_doc = native_doc["targets"][pid]["arms"][arm]["end"]["avg3"]
            rm_doc = native_doc["targets"][pid]["arms"][arm]["mid"]["common"]
            all_e = [_indep_shape(row["arms"][arm][k]["bb"], ref) for k in range(3)]
            e_m = all_e[st_e]
            i_m = all_e[st_i]
            m_m = _indep_shape(row["arms"][arm][st_m]["mid"]["bb"], ref)
            avg_r = fmean(x[0] for x in all_e)
            avg_g = fmean(x[3] for x in all_e)
            max_nat_err = max(
                max_nat_err,
                abs(e_m[0] - re_doc["rmsd_drift"]),
                abs(e_m[1] - re_doc["d_shape"]),
                abs((e_m[2] - r0) - re_doc["d_rg"]),
                abs(e_m[3] - re_doc["abs_d_rg"]),
                abs(i_m[0] - ri_doc["rmsd_drift"]),
                abs(i_m[3] - ri_doc["abs_d_rg"]),
                abs(avg_r - ra_doc["rmsd_drift"]),
                abs(avg_g - ra_doc["abs_d_rg"]),
                abs(m_m[0] - rm_doc["rmsd_drift"]),
                abs(m_m[3] - rm_doc["abs_d_rg"]),
            )
            end_drifts[arm] = (e_m[0], e_m[3])
            mid_drifts[arm] = (m_m[0], m_m[3])
            avg3_drifts[arm] = (avg_r, avg_g)
            iso_drifts[arm] = (i_m[0], i_m[3])
        nat_ok_end[pid] = (end_drifts[A1][0] < end_drifts[A4][0]) and (end_drifts[A1][1] < end_drifts[A4][1])
        nat_ok_mid[pid] = (mid_drifts[A1][0] < mid_drifts[A4][0]) and (mid_drifts[A1][1] < mid_drifts[A4][1])
        nat_ok_avg3 = (avg3_drifts[A1][0] < avg3_drifts[A4][0]) and (avg3_drifts[A1][1] < avg3_drifts[A4][1])
        nat_ok_iso = (iso_drifts[A1][0] < iso_drifts[A4][0]) and (iso_drifts[A1][1] < iso_drifts[A4][1])
        require(nat_ok_end[pid] == bool(native_doc["targets"][pid]["gate_C_native_end"]), f"native gate_C end {pid}")
        require(nat_ok_mid[pid] == bool(native_doc["targets"][pid]["gate_C_native_mid"]), f"native gate_C mid {pid}")
        require(nat_ok_avg3 == bool(native_doc["targets"][pid]["gate_C_native_avg3_end"]), f"native gate_C avg3 {pid}")
        require(nat_ok_iso == bool(native_doc["targets"][pid]["gate_C_native_iso_end"]), f"native gate_C iso {pid}")
    require(max_nat_err < 1e-7, f"native SVD drift err {max_nat_err}")
    return nat_ok_end, nat_ok_mid, max_nat_err


def _indep_eval_gates(pairs, raw, raw_neutral, stratum, eligible_recog, nat_ok_end, nat_ok_mid):
    A1 = PRIMARY_ARM
    A2 = "block_iso_hb_live_np_live"
    A3 = "block_iso_amp_hb_live_np_live"
    A4 = "single_fwd_hb_live_np_live"
    A6 = "block_fwd_hb_eq_np_live"
    A7 = "block_fwd_hb_fixed_np_live"
    A8 = "block_fwd_hb_live_np_eq"
    A9 = "block_fwd_hb_live_np_fixed"

    def near_sel(arm):
        return [raw[i][arm]["sel"] for i, _ in pairs]

    def near_iso(arm):
        return [raw[i][arm]["iso_sel"] for i, _ in pairs]

    def near_avg(arm, field):
        return [fmean(raw[i][arm][field]) for i, _ in pairs]

    def acc_com(arm):
        return _acc(pairs, lambda idx: raw[idx][arm]["sel"]["score_common"])

    def acc_own(arm):
        return _acc(pairs, lambda idx: raw[idx][arm]["own_sel"]["score_own"])

    def acc_neut(k):
        return _acc(pairs, lambda idx: raw_neutral[idx][k])

    # Gate A
    nf = acc_neut("polar_fwd")
    ni = acc_neut("polar_iso")
    na = acc_neut("polar_iso_amp")
    nr = acc_neut("polar_rev")
    gate_A_neutral = (
        eligible_recog
        and nf["mean_gap"] > 0.0
        and nf["mean_gap"] > ni["mean_gap"]
        and nf["mean_gap"] > na["mean_gap"]
        and nf["mean_gap"] > nr["mean_gap"]
        and nf["accuracy"] > ni["accuracy"]
        and nf["accuracy"] > nr["accuracy"]
    )
    m1_r = fmean(x["delta"] for x in near_sel(A1))
    m1_s = fmean(x["d_shape"] for x in near_sel(A1))
    m1_ar = fmean(near_avg(A1, "all_delta"))
    m1_as = fmean(near_avg(A1, "all_d_shape"))

    def beats_dyn(ctrl):
        return (
            m1_r < fmean(x["delta"] for x in near_sel(ctrl))
            and m1_s < fmean(x["d_shape"] for x in near_sel(ctrl))
            and m1_ar < fmean(near_avg(ctrl, "all_delta"))
            and m1_as < fmean(near_avg(ctrl, "all_d_shape"))
        )

    gate_A_dynamic = beats_dyn(A2) and beats_dyn(A3)
    m1_ir = fmean(x["delta"] for x in near_iso(A1))
    m1_is = fmean(x["d_shape"] for x in near_iso(A1))
    gate_A_dynamic_iso_sel = (
        m1_ir < fmean(x["delta"] for x in near_iso(A2))
        and m1_is < fmean(x["d_shape"] for x in near_iso(A2))
        and m1_ar < fmean(near_avg(A2, "all_delta"))
        and m1_as < fmean(near_avg(A2, "all_d_shape"))
        and m1_ir < fmean(x["delta"] for x in near_iso(A3))
        and m1_is < fmean(x["d_shape"] for x in near_iso(A3))
        and m1_ar < fmean(near_avg(A3, "all_delta"))
        and m1_as < fmean(near_avg(A3, "all_d_shape"))
    )
    gate_A_directional = gate_A_neutral and gate_A_dynamic

    # Gate B
    d1 = [x["delta"] for x in near_sel(A1)]
    s1 = [x["d_shape"] for x in near_sel(A1)]
    g1 = [x["d_rg"] for x in near_sel(A1)]
    e1 = [x["d_rerr"] for x in near_sel(A1)]
    rg_ok = (median(g1) > 0.0) if stratum == "compact" else (median(g1) < 0.0)
    gate_B_dir = _dir_ok(d1) and _dir_ok(s1) and (fmean(e1) < 0.0) and rg_ok
    gate_B_rest = gate_B_dir and (fmean(d1) <= -0.10) and (fmean(s1) <= -0.03)

    # Gate C
    n1, n4 = near_sel(A1), near_sel(A4)
    acc1, out1, in1 = sum(x["accepted"] for x in n1), sum(x["outward"] for x in n1), sum(x["inward"] for x in n1)
    acc4, out4, in4 = sum(x["accepted"] for x in n4), sum(x["outward"] for x in n4), sum(x["inward"] for x in n4)
    gate_C_motion = (
        acc1 > 0 and acc4 > 0
        and (out1 / acc1) < (out4 / acc4)
        and in1 >= in4
        and m1_r < fmean(x["delta"] for x in n4)
        and m1_s < fmean(x["d_shape"] for x in n4)
    )
    gate_C = gate_C_motion and bool(nat_ok_end)

    # Gate D
    r1c, r2c, r3c = acc_com(A1), acc_com(A2), acc_com(A3)
    r1o, r2o, r3o = acc_own(A1), acc_own(A2), acc_own(A3)
    nc = acc_neut("score_common")
    gate_D_com = (
        eligible_recog and r1c["accuracy"] > 0.50 and r1c["mean_gap"] > 0.0
        and r1c["accuracy"] > nc["accuracy"]
        and r1c["accuracy"] > r2c["accuracy"]
        and r1c["accuracy"] > r3c["accuracy"]
    )
    gate_D_own = (
        eligible_recog and r1o["accuracy"] > 0.50 and r1o["mean_gap"] > 0.0
        and r1o["accuracy"] > nc["accuracy"]
        and r1o["accuracy"] > r2o["accuracy"]
        and r1o["accuracy"] > r3o["accuracy"]
    )

    # Gate E
    def distinct_cnt(ctrl):
        return sum(raw[i][A1]["sel"]["bb_hash"] != raw[i][ctrl]["sel"]["bb_hash"] for i, _ in pairs)

    def ref_pass(ctrl):
        return (
            distinct_cnt(ctrl) > 0
            and fmean(raw[i][A1]["sel"]["delta"] - raw[i][ctrl]["sel"]["delta"] for i, _ in pairs) < 0.0
            and fmean(raw[i][A1]["sel"]["d_shape"] - raw[i][ctrl]["sel"]["d_shape"] for i, _ in pairs) < 0.0
            and fmean(fmean(raw[i][A1]["all_delta"]) - fmean(raw[i][ctrl]["all_delta"]) for i, _ in pairs) < 0.0
            and fmean(fmean(raw[i][A1]["all_d_shape"]) - fmean(raw[i][ctrl]["all_d_shape"]) for i, _ in pairs) < 0.0
        )

    gate_E_hb_ref = ref_pass(A6) and ref_pass(A7)
    gate_E_hb_rc = (
        eligible_recog and distinct_cnt(A6) > 0 and distinct_cnt(A7) > 0
        and r1c["accuracy"] > acc_com(A6)["accuracy"]
        and r1c["accuracy"] > acc_com(A7)["accuracy"]
    )
    gate_E_hb_ro = (
        eligible_recog and distinct_cnt(A6) > 0 and distinct_cnt(A7) > 0
        and r1o["accuracy"] > acc_own(A6)["accuracy"]
        and r1o["accuracy"] > acc_own(A7)["accuracy"]
    )
    gate_E_np_ref = ref_pass(A8) and ref_pass(A9)
    gate_E_np_rc = (
        eligible_recog and distinct_cnt(A8) > 0 and distinct_cnt(A9) > 0
        and r1c["accuracy"] > acc_com(A8)["accuracy"]
        and r1c["accuracy"] > acc_com(A9)["accuracy"]
    )
    gate_E_np_ro = (
        eligible_recog and distinct_cnt(A8) > 0 and distinct_cnt(A9) > 0
        and r1o["accuracy"] > acc_own(A8)["accuracy"]
        and r1o["accuracy"] > acc_own(A9)["accuracy"]
    )

    return dict(
        gate_A_neutral=gate_A_neutral,
        gate_A_dynamic=gate_A_dynamic,
        gate_A_dynamic_iso_sel=gate_A_dynamic_iso_sel,
        gate_A_directional=gate_A_directional,
        gate_B_directional=gate_B_dir,
        gate_B_restoration=gate_B_rest,
        gate_C_motion=gate_C_motion,
        gate_C_native=bool(nat_ok_end),
        gate_C_native_mid=bool(nat_ok_mid),
        gate_C_motion_and_native=gate_C,
        gate_D_recognition_common=gate_D_com,
        gate_D_recognition_own=gate_D_own,
        gate_E_hb_refinement=gate_E_hb_ref,
        gate_E_hb_recognition_common=gate_E_hb_rc,
        gate_E_hb_recognition_own=gate_E_hb_ro,
        gate_E_np_refinement=gate_E_np_ref,
        gate_E_np_recognition_common=gate_E_np_rc,
        gate_E_np_recognition_own=gate_E_np_ro,
    )


def check(folder):
    folder = Path(folder)
    inputs = read(folder / "inputs.json.gz")
    labels_doc = read(folder / "labels.json.gz")
    labels = labels_doc["cases"]
    provenance = labels_doc["provenance"]
    seal = read(folder / "choices.json.gz")
    summary = read(folder / "results.json")
    native_doc = read(folder / "native.json")
    iso_amp = float(seal["iso_amp_scale"])
    require(abs(iso_amp - float(summary["iso_amp_scale"])) < 1e-15, "iso_amp parity")

    pids = ("1vii", "1crn", "1pgb")
    refs = {pid: measured(pid)[1] for pid in pids}

    nat_ok_end, nat_ok_mid, max_nat_err = _indep_check_native(folder, native_doc, iso_amp)

    groups = defaultdict(list)
    for pair in inputs["fixtures"]:
        i, j = sorted(pair, key=lambda k: labels[k]["band"] == "far")
        groups[labels[i]["pid"], labels[i]["stratum"]].append((i, j))

    raw = {}
    raw_neutral = {}
    raw_rg = {}
    for shard in range(N_SHARDS):
        rows = read(folder / f"trajectories-{shard}.json.gz")
        for pos, row in enumerate(rows):
            i = shard + N_SHARDS * pos
            ref = refs[labels[i]["pid"]]
            t = row["initial"]
            raw_rg[i] = _indep_rg(inputs["items"][i]["bb"])
            require(abs(raw_rg[i] - row["neutral"]["rg"]) < 1e-10, "neutral rg parity")
            raw_neutral[i] = _indep_neutral(row["neutral"], t, iso_amp)
            raw[i] = {}
            for arm, cfg in ARMS.items():
                parsed = [_trial_from_raw(tr, t, ref, cfg, iso_amp) for tr in row["arms"][arm]]
                b_com = min(range(3), key=lambda k: parsed[k]["score_common"])
                b_iso = min(range(3), key=lambda k: parsed[k]["score_iso_common"])
                b_own = min(range(3), key=lambda k: parsed[k]["score_own"])
                m_com = min(range(3), key=lambda k: parsed[k]["mid"]["score_common"])
                m_iso = min(range(3), key=lambda k: parsed[k]["mid"]["score_iso_common"])
                m_own = min(range(3), key=lambda k: parsed[k]["mid"]["score_own"])
                require(
                    b_com == row["starts"][arm] and b_iso == row["starts_iso"][arm]
                    and b_own == row["starts_own"][arm] and m_com == row["mid_starts"][arm]
                    and m_iso == row["mid_starts_iso"][arm] and m_own == row["mid_starts_own"][arm],
                    f"indep restart choice {arm}",
                )
                raw[i][arm] = dict(
                    sel=parsed[b_com],
                    iso_sel=parsed[b_iso],
                    own_sel=parsed[b_own],
                    mid_sel=parsed[m_com]["mid"],
                    mid_iso_sel=parsed[m_iso]["mid"],
                    mid_own_sel=parsed[m_own]["mid"],
                    all_delta=[p["delta"] for p in parsed],
                    all_d_shape=[p["d_shape"] for p in parsed],
                    mid_all_delta=[p["mid"]["delta"] for p in parsed],
                    mid_all_d_shape=[p["mid"]["d_shape"] for p in parsed],
                )

    # Verify EVERY sealed choice array (end, mid, neutral, rg_baseline)
    common_modes = (
        ("common", "score_common"),
        ("iso_common", "score_iso_common"),
        ("iso_amp_common", "score_iso_amp_common"),
        ("cone_common", "score_cone_common"),
        ("hemi_common", "score_hemi_common"),
        ("rev_common", "score_rev_common"),
        ("site_sat", "score_site_sat"),
        ("fwd_site_sat", "score_fwd_site_sat"),
    )
    for mode, key in common_modes:
        for arm in ARMS:
            p_end = [min(pair, key=lambda idx: raw[idx][arm]["sel"][key]) for pair in inputs["fixtures"]]
            p_mid = [min(pair, key=lambda idx: raw[idx][arm]["mid_sel"][key]) for pair in inputs["fixtures"]]
            require(p_end == seal["choices"][mode][arm], f"end choice {mode}/{arm}")
            require(p_mid == seal["choices"]["mid"][mode][arm], f"mid choice {mode}/{arm}")
    for arm in ARMS:
        require(
            [min(pair, key=lambda idx: raw[idx][arm]["iso_sel"]["score_iso_common"]) for pair in inputs["fixtures"]]
            == seal["choices"]["iso_selected_iso"][arm], f"iso_selected_iso/{arm}",
        )
        require(
            [min(pair, key=lambda idx: raw[idx][arm]["iso_sel"]["score_common"]) for pair in inputs["fixtures"]]
            == seal["choices"]["iso_selected_common"][arm], f"iso_selected_common/{arm}",
        )
        require(
            [min(pair, key=lambda idx: raw[idx][arm]["own_sel"]["score_own"]) for pair in inputs["fixtures"]]
            == seal["choices"]["own"][arm], f"own/{arm}",
        )
        require(
            [min(pair, key=lambda idx: raw[idx][arm]["own_sel"]["score_inherited"]) for pair in inputs["fixtures"]]
            == seal["choices"]["inherited"][arm], f"inherited/{arm}",
        )
        require(
            [min(pair, key=lambda idx: raw[idx][arm]["mid_iso_sel"]["score_iso_common"]) for pair in inputs["fixtures"]]
            == seal["choices"]["mid"]["iso_selected_iso"][arm], f"mid iso_selected_iso/{arm}",
        )
        require(
            [min(pair, key=lambda idx: raw[idx][arm]["mid_iso_sel"]["score_common"]) for pair in inputs["fixtures"]]
            == seal["choices"]["mid"]["iso_selected_common"][arm], f"mid iso_selected_common/{arm}",
        )
        require(
            [min(pair, key=lambda idx: raw[idx][arm]["mid_own_sel"]["score_own"]) for pair in inputs["fixtures"]]
            == seal["choices"]["mid"]["own"][arm], f"mid own/{arm}",
        )
        require(
            [min(pair, key=lambda idx: raw[idx][arm]["mid_own_sel"]["score_inherited"]) for pair in inputs["fixtures"]]
            == seal["choices"]["mid"]["inherited"][arm], f"mid inherited/{arm}",
        )

    for nk in (
        "polar_fwd", "polar_iso", "polar_iso_amp", "polar_cone", "polar_hemi", "polar_rev",
        "score_common", "score_iso_common", "score_iso_amp_common",
        "score_cone_common", "score_hemi_common", "score_rev_common",
        "score_site_sat", "score_fwd_site_sat", "score_inherited",
    ):
        require(
            [min(pair, key=lambda idx: raw_neutral[idx][nk]) for pair in inputs["fixtures"]]
            == seal["choices"]["neutral"][nk], f"neutral choice {nk}",
        )
    require(
        [min(pair, key=lambda idx: raw_rg[idx]) for pair in inputs["fixtures"]]
        == seal["choices"]["rg_baseline"]["prefer_compact"], "rg compact",
    )
    require(
        [min(pair, key=lambda idx: -raw_rg[idx]) for pair in inputs["fixtures"]]
        == seal["choices"]["rg_baseline"]["prefer_extended"], "rg extended",
    )

    errors = defaultdict(float)
    errors["native_svd"] = max_nat_err

    def cmp_dict(label, got, exp):
        for k, v in got.items():
            err = abs(v - exp[k])
            require(err < 1e-7, f"{label}.{k} discrepancy {err}")
            errors[label] = max(errors[label], float(err))

    gate_keys = SHARED_GATE_KEYS

    derived_cells = {}
    for pid in pids:
        elig_map = _indep_eligibility(
            dict(compact=groups[pid, "compact"], extended=groups[pid, "extended"]),
            labels, provenance[pid]["balance"],
        )
        derived_cells[pid] = {}
        for st in ("compact", "extended"):
            pairs = groups[pid, st]
            cell = summary["targets"][pid][st]
            require(elig_map[st] == bool(cell["eligible_recognition"]), f"elig {pid}/{st}")
            for arm in ARMS:
                near = [raw[i][arm]["sel"] for i, _ in pairs]
                near_m = [raw[i][arm]["mid_sel"] for i, _ in pairs]
                cmp_dict("rmsd", dict(mean=fmean(r["delta"] for r in near), median=median(r["delta"] for r in near),
                                      closer=sum(r["delta"] < -TOL for r in near)), cell["arms"][arm]["rmsd"])
                cmp_dict("shape", dict(mean=fmean(r["d_shape"] for r in near), median=median(r["d_shape"] for r in near),
                                       closer=sum(r["d_shape"] < -TOL for r in near)), cell["arms"][arm]["shape"])
                cmp_dict("rg", dict(mean=fmean(r["d_rg"] for r in near), median=median(r["d_rg"] for r in near)),
                         cell["arms"][arm]["rg"])
                cmp_dict("rerr", dict(mean=fmean(r["d_rerr"] for r in near), median=median(r["d_rerr"] for r in near)),
                         cell["arms"][arm]["rerr"])
                cmp_dict("mid_rmsd", dict(mean=fmean(r["delta"] for r in near_m), median=median(r["delta"] for r in near_m)),
                         cell["arms"][arm]["mid"]["rmsd"])
                cmp_dict("mid_shape", dict(mean=fmean(r["d_shape"] for r in near_m), median=median(r["d_shape"] for r in near_m)),
                         cell["arms"][arm]["mid"]["shape"])
                mv = {k: sum(r[k] for r in near) for k in ("accepted", "inward", "outward",
                                                           "shape_inward", "shape_outward",
                                                           "expanding", "contracting")}
                cmp_dict("moves", mv, cell["arms"][arm]["moves"])
                mv_m = {k: sum(r[k] for r in near_m) for k in ("accepted", "inward", "outward",
                                                               "shape_inward", "shape_outward",
                                                               "expanding", "contracting")}
                cmp_dict("moves_mid", mv_m, cell["arms"][arm]["moves_mid"])
                for rkey, skey in (
                    ("rank_common", "score_common"),
                    ("rank_iso_common", "score_iso_common"),
                    ("rank_iso_amp_common", "score_iso_amp_common"),
                    ("rank_cone_common", "score_cone_common"),
                    ("rank_hemi_common", "score_hemi_common"),
                    ("rank_rev_common", "score_rev_common"),
                    ("rank_site_sat", "score_site_sat"),
                    ("rank_fwd_site_sat", "score_fwd_site_sat"),
                ):
                    cmp_dict(rkey, _acc(pairs, lambda idx, a=arm, s=skey: raw[idx][a]["sel"][s]),
                             cell["arms"][arm][rkey])
                    cmp_dict(f"mid_{rkey}", _acc(pairs, lambda idx, a=arm, s=skey: raw[idx][a]["mid_sel"][s]),
                             cell["arms"][arm]["mid"][rkey])
                cmp_dict("rank_iso_sel_iso", _acc(pairs, lambda idx, a=arm: raw[idx][a]["iso_sel"]["score_iso_common"]),
                         cell["arms"][arm]["rank_iso_selected_iso"])
                cmp_dict("rank_iso_sel_com", _acc(pairs, lambda idx, a=arm: raw[idx][a]["iso_sel"]["score_common"]),
                         cell["arms"][arm]["rank_iso_selected_common"])
                cmp_dict("rank_own", _acc(pairs, lambda idx, a=arm: raw[idx][a]["own_sel"]["score_own"]),
                         cell["arms"][arm]["rank_own"])
                cmp_dict("rank_inherited", _acc(pairs, lambda idx, a=arm: raw[idx][a]["own_sel"]["score_inherited"]),
                         cell["arms"][arm]["rank_inherited"])
                cmp_dict("mid_rank_own", _acc(pairs, lambda idx, a=arm: raw[idx][a]["mid_own_sel"]["score_own"]),
                         cell["arms"][arm]["mid"]["rank_own"])

            cmp_dict("rg_base_comp", _acc(pairs, lambda idx: raw_rg[idx]), cell["rg_baseline"]["prefer_compact"])
            cmp_dict("rg_base_ext", _acc(pairs, lambda idx: -raw_rg[idx]), cell["rg_baseline"]["prefer_extended"])
            for nk in (
                "polar_fwd", "polar_iso", "polar_iso_amp", "polar_cone", "polar_hemi", "polar_rev",
                "score_common", "score_iso_common", "score_iso_amp_common",
                "score_cone_common", "score_hemi_common", "score_rev_common",
                "score_site_sat", "score_fwd_site_sat", "score_inherited",
            ):
                cmp_dict(f"neutral_{nk}", _acc(pairs, lambda idx, f=nk: raw_neutral[idx][f]), cell["neutral"][nk])

            got_g = _indep_eval_gates(pairs, raw, raw_neutral, st, elig_map[st], nat_ok_end[pid], nat_ok_mid[pid])
            exp_g = cell["gates"]
            for gk in gate_keys:
                require(got_g[gk] == bool(exp_g[gk]), f"gate {pid}/{st}/{gk}: indep={got_g[gk]} graded={exp_g[gk]}")
            derived_cells[pid][st] = dict(eligible_recognition=elig_map[st], gates=got_g)

    for st in ("compact", "extended"):
        exp_pool_elig = all(derived_cells[pid][st]["eligible_recognition"] for pid in pids)
        require(exp_pool_elig == bool(summary["pooled"][st]["eligible_recognition"]), f"pooled elig {st}")

    # Verify eligible vs exploratory split including all cross-scores
    elig_pairs = [
        p for pid in pids for st in ("compact", "extended")
        if derived_cells[pid][st]["eligible_recognition"]
        for p in groups[pid, st]
    ]
    expl_pairs = [
        p for pid in pids for st in ("compact", "extended")
        if not derived_cells[pid][st]["eligible_recognition"]
        for p in groups[pid, st]
    ]
    rsplit = summary["recognition_split"]
    require(
        rsplit["eligible_strata"] == sum(int(derived_cells[pid][st]["eligible_recognition"])
                                         for pid in pids for st in ("compact", "extended"))
        and rsplit["eligible_pairs"] == len(elig_pairs)
        and rsplit["exploratory_pairs"] == len(expl_pairs),
        "recognition_split counts",
    )
    if elig_pairs:
        for arm in ARMS:
            cmp_dict("split_elig_com", _acc(elig_pairs, lambda idx, a=arm: raw[idx][a]["sel"]["score_common"]),
                     rsplit["eligible"][arm]["common"])
            cmp_dict("split_elig_iso", _acc(elig_pairs, lambda idx, a=arm: raw[idx][a]["sel"]["score_iso_common"]),
                     rsplit["eligible"][arm]["iso_common"])
            cmp_dict("split_elig_amp", _acc(elig_pairs, lambda idx, a=arm: raw[idx][a]["sel"]["score_iso_amp_common"]),
                     rsplit["eligible"][arm]["iso_amp_common"])
            cmp_dict("split_elig_own", _acc(elig_pairs, lambda idx, a=arm: raw[idx][a]["own_sel"]["score_own"]),
                     rsplit["eligible"][arm]["own"])
    if expl_pairs:
        for arm in ARMS:
            cmp_dict("split_expl_com", _acc(expl_pairs, lambda idx, a=arm: raw[idx][a]["sel"]["score_common"]),
                     rsplit["exploratory"][arm]["common"])
            cmp_dict("split_expl_iso", _acc(expl_pairs, lambda idx, a=arm: raw[idx][a]["sel"]["score_iso_common"]),
                     rsplit["exploratory"][arm]["iso_common"])
            cmp_dict("split_expl_amp", _acc(expl_pairs, lambda idx, a=arm: raw[idx][a]["sel"]["score_iso_amp_common"]),
                     rsplit["exploratory"][arm]["iso_amp_common"])
            cmp_dict("split_expl_own", _acc(expl_pairs, lambda idx, a=arm: raw[idx][a]["own_sel"]["score_own"]),
                     rsplit["exploratory"][arm]["own"])

    derived_shared = {
        gk: all(derived_cells[pid][st]["gates"][gk] for pid in pids for st in ("compact", "extended"))
        for gk in gate_keys
    }
    derived_shared["pass_counts_of_6"] = {
        gk: sum(bool(derived_cells[pid][st]["gates"][gk]) for pid in pids for st in ("compact", "extended"))
        for gk in gate_keys
    }
    for gk in gate_keys:
        require(derived_shared[gk] == bool(summary["shared"][gk]), f"shared gate {gk}")
        require(derived_shared["pass_counts_of_6"][gk] == summary["shared"]["pass_counts_of_6"][gk],
                f"shared count {gk}")

    return dict(
        cases=len(raw),
        arms=len(ARMS),
        max_errors=dict(errors),
        native_gate_C_end=nat_ok_end,
        native_gate_C_mid=nat_ok_mid,
        derived_cells=derived_cells,
        shared=derived_shared,
        ok=True,
    )


if __name__ == "__main__":
    src = Path(sys.argv[1])
    res = check(src)
    if len(sys.argv) > 2:
        save(Path(sys.argv[2]), encode(res))
    print(encode(res).decode())
