"""Independent post-grade SVD, eligibility, cross-score, and verdict checker
for the Rung 31 responsive backbone-binding + bounded 3D coordination study.

Does NOT import backbone_verify or backbone_grade. Independently computes:
- Proper-rotation Kabsch SVD C-alpha RMSD, size-normalized Ds, and Rg.
- Within-stratum and pooled recognition eligibility from raw case labels & balance records.
- All three restart endpoints per (case, arm), common-selected AND own-selected starts.
- All preregistered gates (A, B, C, D_common, D_own, E_hb, E_site) per (target x stratum)
  cell and all shared verdicts + pass counts.
- All sealed arm, neutral, and radius-baseline pair choices and endpoint cross-scores.
Asserts exact equality with results.json and returns the independently derived verdicts.
"""
from collections import defaultdict
from pathlib import Path
from statistics import fmean, median
import sys

import numpy as np
from scipy.special import i0e, i1e

from backbone_worker import ARMS, HB_WEIGHT, R_CAP, WEIGHT
from check_collective_return import read
from check_elastic_results import measured
from contact_panel import digest, encode, require
from tip_archive import save

TOL = 1e-8
SMD_LIMIT = 0.10
STRATUM_KS_LIMIT = 3.0 / 12.0
POOLED_KS_LIMIT = 4.0 / 24.0
RG_CALIPER = 0.05
COMFORT_FIELDS = ("strain", "clash", "local", "backbone")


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


def _wrong_way_beats(m_new, m_ref):
    return (
        m_new["outward"] < m_ref["outward"]
        and m_new["inward"] >= m_ref["inward"]
        and m_new["outward"] * m_ref["accepted"] < m_ref["outward"] * m_new["accepted"]
    )


def _acc(pairs, score_fn):
    gaps = [score_fn(j) - score_fn(i) for i, j in pairs]
    wins = sum(g > 0.0 for g in gaps)
    ties = gaps.count(0.0)
    return dict(wins=wins, ties=ties, accuracy=(wins + 0.5 * ties) / len(pairs))


def _indep_neutral(neutral, t, n_res, blind_alpha):
    """Independently reconstruct all 7 neutral static prepack scores from raw fields."""
    res_i = np.array([int(z[0]) for z in t["sites"]], dtype=int)
    n_local = (np.minimum(2, res_i) + np.minimum(2, (n_res - 1) - res_i)).astype(float)
    H = R_CAP - n_local
    b0 = np.array([z[2] for z in t["sites"]], float)
    s0 = np.asarray(t["s_raw"], float)
    r_unb0 = n_local + s0
    r_sat0 = n_local + (H * s0) / (H + s0)
    r_tanh0 = n_local + H * np.tanh(s0 / H)
    I0 = np.asarray(neutral["I"], float)
    c0 = np.minimum(b0, I0)
    hb0 = float(t["terms"]["hb"])
    m0 = float(neutral["score"] - hb0 - t["terms"]["directional"])
    v_sat0 = float(WEIGHT * np.sum(_indep_vmin(c0, r_sat0)))
    v_unb0 = float(WEIGHT * np.sum(_indep_vmin(c0, r_unb0)))
    v_tanh0 = float(WEIGHT * np.sum(_indep_vmin(c0, r_tanh0)))
    v_blind0 = float(WEIGHT * blind_alpha * np.sum(_indep_vmin(b0, r_sat0)))
    rebuilt = dict(
        score_common=m0 + hb0 + v_sat0,
        score_common_no_hb=m0 + v_sat0,
        score_common_r6=m0 + hb0,
        score_common_unb=m0 + hb0 + v_unb0,
        score_common_tanh12=m0 + hb0 + v_tanh0,
        score_common_blind=m0 + hb0 + v_blind0,
        score_inherited=float(neutral["score"]),
    )
    for k, v in rebuilt.items():
        require(abs(v - neutral[k]) < 1e-7, f"indep neutral {k} mismatch: {abs(v - neutral[k])}")
    return rebuilt


def _trial_from_raw(trial, t, ref, cfg, blind_alpha):
    _, coord_mode, site_law, _, _, hb_mode = cfg
    n_res = len(ref)
    frames = np.asarray(trial["moves"], float)[:, 20:].reshape(4, *ref.shape)
    require(np.array_equal(frames[-1], np.asarray(trial["bb"], float)), "endpoint frame")
    trace = np.asarray(trial["trace"], float)[1:].reshape(32, 3)[3::8, :2]
    accepted = trace[:, 0] > trace[:, 1]
    require(np.array_equal(accepted, np.asarray(trial["steps"], float)[:, 2] > 0.0), "accepted flags")

    start = _indep_shape(t["bb"], ref)
    prev = start
    inward = outward = sh_in = sh_out = expanding = contracting = 0
    for s in range(4):
        cur = _indep_shape(frames[s], ref)
        if accepted[s]:
            dr = cur[0] - prev[0]
            ds = cur[1] - prev[1]
            drg = cur[2] - prev[2]
            if dr < -TOL:
                inward += 1
            elif dr > TOL:
                outward += 1
            if ds < -TOL:
                sh_in += 1
            elif ds > TOL:
                sh_out += 1
            if drg > TOL:
                expanding += 1
            elif drg < -TOL:
                contracting += 1
        prev = cur

    # Independent site coordination & activation metrics
    sh = trial["shell"]
    res_i = np.array([int(z[0]) for z in t["sites"]], dtype=int)
    n_local = (np.minimum(2, res_i) + np.minimum(2, (n_res - 1) - res_i)).astype(float)
    H = R_CAP - n_local
    b0 = np.array([z[2] for z in t["sites"]], float)
    s0 = np.asarray(t["s_raw"], float)
    b3 = np.asarray(sh["exposure"][3], float)
    s3 = np.asarray(sh["s_raw"][3], float)
    r_unb0 = n_local + s0
    r_sat0 = n_local + (H * s0) / (H + s0)
    r_unb3 = n_local + s3
    r_sat3 = n_local + (H * s3) / (H + s3)
    r_tanh3 = n_local + H * np.tanh(s3 / H)

    if coord_mode == 0:
        r0_eff = np.full_like(r_sat0, 6.0)
        r3_eff = np.full_like(r_sat3, 6.0)
    elif coord_mode == 1:
        r0_eff, r3_eff = r_unb0, r_unb3
    else:
        r0_eff, r3_eff = r_sat0, r_sat3

    I_slot0 = np.asarray(sh["I"][0][0], float)
    I_slot3 = np.asarray(sh["I"][3][1], float)
    I_end = np.asarray(trial["I"], float)
    K_end = np.asarray(trial["K"], float)

    cr0 = np.minimum(b0, I_slot0) * r0_eff
    cr3 = np.minimum(b3, I_slot3) * r3_eff
    cr_end = np.minimum(b3, I_end) * r3_eff
    pers_mask = (cr0 > 4.0) & (cr_end > 4.0)

    # Independent endpoint HB equilibrium energy from sparse touched edges
    arr = np.asarray(trial["hb_touched"], float).reshape(-1, 10) if len(trial["hb_touched"]) else np.zeros((0, 10))
    hb_eq_end = float(HB_WEIGHT * np.sum(_indep_vmin(arr[:, 7], np.full(len(arr), 6.0)))) if len(arr) else 0.0
    hb_eq0 = float(t["terms"]["hb"])
    require(abs(hb_eq_end - trial["hb_eq_end"]) < 1e-7, "indep hb_eq_end parity")

    # Independent common, own, and cross-score recomputations
    base_inh = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    base_decomp = base_inh - hb_eq0 - t["terms"]["directional"]
    c_end = np.minimum(b3, I_end)
    polar_end = float(WEIGHT * np.sum(b3 - c_end))
    m_end = base_decomp + trial["clash"] + polar_end + trial["solvent"] + trial["internal"]
    v_sat = float(WEIGHT * np.sum(_indep_vmin(c_end, r_sat3)))
    v_unb = float(WEIGHT * np.sum(_indep_vmin(c_end, r_unb3)))
    v_tanh = float(WEIGHT * np.sum(_indep_vmin(c_end, r_tanh3)))
    v_blind = float(WEIGHT * blind_alpha * np.sum(_indep_vmin(b3, r_sat3)))
    hb_own = hb_eq0 if hb_mode == 0 else hb_eq_end

    if site_law == 0:
        v_own = 0.0
    elif site_law in (1, 2):
        v_own = v_unb if coord_mode == 1 else v_sat
    else:
        v_own = v_blind

    sc_common = m_end + hb_eq_end + v_sat
    sc_own = m_end + hb_own + v_own
    sc_no_hb = m_end + v_sat
    sc_held_hb = m_end + hb_eq0 + v_sat
    sc_r6 = m_end + hb_eq_end
    sc_unb = m_end + hb_eq_end + v_unb
    sc_tanh = m_end + hb_eq_end + v_tanh
    sc_blind = m_end + hb_eq_end + v_blind
    sc_inh = base_inh + trial["clash"] + polar_end + v_own + trial["solvent"] + trial["internal"] + (
        0.0 if hb_mode == 0 else (hb_eq_end - hb_eq0)
    )

    for lbl, got, rec in (
        ("score_common", sc_common, trial["score_common"]),
        ("score_own", sc_own, trial["score_own"]),
        ("score_common_no_hb", sc_no_hb, trial["score_common_no_hb"]),
        ("score_common_held_hb", sc_held_hb, trial["score_common_held_hb"]),
        ("score_common_r6", sc_r6, trial["score_common_r6"]),
        ("score_common_unb", sc_unb, trial["score_common_unb"]),
        ("score_common_tanh12", sc_tanh, trial["score_common_tanh12"]),
        ("score_common_blind", sc_blind, trial["score_common_blind"]),
        ("score_inherited", sc_inh, trial["score_inherited"]),
    ):
        require(abs(got - rec) < 1e-7, f"indep {lbl} mismatch: {abs(got - rec)}")

    return dict(
        delta=prev[0] - start[0],
        d_shape=prev[1] - start[1],
        d_rg=prev[2] - start[2],
        d_rerr=prev[3] - start[3],
        score_common=sc_common,
        score_own=sc_own,
        score_common_no_hb=sc_no_hb,
        score_common_held_hb=sc_held_hb,
        score_common_r6=sc_r6,
        score_common_unb=sc_unb,
        score_common_tanh12=sc_tanh,
        score_common_blind=sc_blind,
        score_inherited=sc_inh,
        accepted=int(accepted.sum()),
        inward=inward,
        outward=outward,
        shape_inward=sh_in,
        shape_outward=sh_out,
        expanding=expanding,
        contracting=contracting,
        n_sites=int(len(K_end)),
        sup_slot3=int(np.sum(cr3 > 4.0)),
        pers_mask=pers_mask,
        k_end=K_end,
    )


def _indep_eval_gates(pairs, raw, stratum, elig):
    A6 = "single_hb_live_sat_clr_live_warm"
    A4 = "single_hb_live_r6_lag_live_high"
    A7 = "single_hb_eq_sat_clr_live_warm"
    A8 = "single_hb_fixed_sat_clr_live_warm"
    A9 = "single_hb_live_sat_clr_fixed_warm"
    A10 = "single_hb_live_sat_clr_eq"
    A11 = "single_hb_live_sat_blind_live_warm"

    near6 = [raw[i][A6] for i, _ in pairs]
    near4 = [raw[i][A4] for i, _ in pairs]
    near7 = [raw[i][A7] for i, _ in pairs]
    near8 = [raw[i][A8] for i, _ in pairs]
    near9 = [raw[i][A9] for i, _ in pairs]
    near10 = [raw[i][A10] for i, _ in pairs]
    near11 = [raw[i][A11] for i, _ in pairs]

    # Gate A
    n_sites = sum(r["sel"]["n_sites"] for r in near6)
    sup_slot3 = sum(r["sel"]["sup_slot3"] for r in near6)
    pk6, pk4 = [], []
    pers_pos = 0
    for r6, r4 in zip(near6, near4, strict=True):
        pm = r6["sel"]["pers_mask"]
        k6 = r6["sel"]["k_end"][pm]
        k4 = r4["sel"]["k_end"][pm]
        pk6.extend(k6.tolist())
        pk4.extend(k4.tolist())
        pers_pos += int(np.sum(k6 > 0.0))
    pers_n = len(pk6)
    mean_k6 = fmean(pk6) if pers_n else 0.0
    mean_k4 = fmean(pk4) if pers_n else 0.0
    gate_A = (
        (sup_slot3 / n_sites if n_sites else 0.0) >= 0.05
        and pers_n > 0
        and pers_pos == pers_n
        and mean_k6 > 0.50
        and mean_k6 > 2.0 * mean_k4
    )

    # Gate B
    d_rmsd = [r["sel"]["delta"] for r in near6]
    d_shape = [r["sel"]["d_shape"] for r in near6]
    d_rg = [r["sel"]["d_rg"] for r in near6]
    d_rerr = [r["sel"]["d_rerr"] for r in near6]
    rg_dir_ok = (median(d_rg) > 0.0) if stratum == "compact" else (median(d_rg) < 0.0)
    gate_B_dir = _dir_ok(d_rmsd) and _dir_ok(d_shape) and (fmean(d_rerr) < 0.0) and rg_dir_ok
    gate_B = gate_B_dir and (fmean(d_rmsd) <= -0.10) and (fmean(d_shape) <= -0.03)

    # Gate C
    def mv_agg(rs):
        return {k: sum(r["sel"][k] for r in rs) for k in ("accepted", "inward", "outward")}
    gate_C = _wrong_way_beats(mv_agg(near6), mv_agg(near4)) and _wrong_way_beats(mv_agg(near6), mv_agg(near11))

    # Gate D (common & own)
    def acc_com(arm):
        return _acc(pairs, lambda idx: raw[idx][arm]["sel"]["score_common"])["accuracy"]
    def acc_own(arm):
        return _acc(pairs, lambda idx: raw[idx][arm]["own_sel"]["score_own"])["accuracy"]

    c6, c4, c11 = acc_com(A6), acc_com(A4), acc_com(A11)
    o6, o4, o11 = acc_own(A6), acc_own(A4), acc_own(A11)
    gate_D_com = elig and (c6 > 0.50) and (c6 > c4) and (c6 > c11)
    gate_D_own = elig and (o6 > 0.50) and (o6 > o4) and (o6 > o11)

    # Gate E (isolated HB vs 7/8, isolated site vs 9/10)
    def beats(cmp_rows):
        sel_r = [u["sel"]["delta"] - v["sel"]["delta"] for u, v in zip(near6, cmp_rows, strict=True)]
        sel_s = [u["sel"]["d_shape"] - v["sel"]["d_shape"] for u, v in zip(near6, cmp_rows, strict=True)]
        avg_r = [fmean(u["all_delta"]) - fmean(v["all_delta"]) for u, v in zip(near6, cmp_rows, strict=True)]
        avg_s = [fmean(u["all_d_shape"]) - fmean(v["all_d_shape"]) for u, v in zip(near6, cmp_rows, strict=True)]
        return _dir_ok(sel_r) and _dir_ok(sel_s) and _dir_ok(avg_r) and _dir_ok(avg_s)

    gate_E_hb_ref = beats(near7) and beats(near8)
    gate_E_hb_rec_com = elig and (c6 > acc_com(A7)) and (c6 > acc_com(A8))
    gate_E_hb_rec_own = elig and (o6 > acc_own(A7)) and (o6 > acc_own(A8))
    gate_E_site_ref = beats(near9) and beats(near10)
    gate_E_site_rec_com = elig and (c6 > acc_com(A9)) and (c6 > acc_com(A10))
    gate_E_site_rec_own = elig and (o6 > acc_own(A9)) and (o6 > acc_own(A10))

    return dict(
        gate_A_activation=gate_A,
        gate_B_restoration=gate_B,
        gate_B_directional=gate_B_dir,
        gate_C_wrong_way=gate_C,
        gate_D_recognition_common=gate_D_com,
        gate_D_recognition_own=gate_D_own,
        gate_E_hb_refinement=gate_E_hb_ref,
        gate_E_hb_recognition_common=gate_E_hb_rec_com,
        gate_E_hb_recognition_own=gate_E_hb_rec_own,
        gate_E_site_refinement=gate_E_site_ref,
        gate_E_site_recognition_common=gate_E_site_rec_com,
        gate_E_site_recognition_own=gate_E_site_rec_own,
    )


def check(folder):
    folder = Path(folder)
    summary = read(folder / "results.json")
    seal = read(folder / "choices.json.gz")
    inputs = read(folder / "inputs.json.gz")
    labels_doc = read(folder / "labels.json.gz")
    labels = labels_doc["cases"]
    provenance = labels_doc["provenance"]
    blind_alpha = float(seal["blind_alpha"])

    require(
        digest((folder / "inputs.json.gz").read_bytes()) == seal["input_sha256"] == labels_doc["input_sha256"],
        "input sha256 lock",
    )

    groups = defaultdict(list)
    n_cases = len(inputs["items"])
    require(sorted(i for p in inputs["fixtures"] for i in p) == list(range(n_cases)), "fixture partition")
    for pair in inputs["fixtures"]:
        i, j = sorted(pair, key=lambda k: labels[k]["band"] == "far")
        a, b = labels[i], labels[j]
        require(a["pid"] == b["pid"] and a["stratum"] == b["stratum"]
                and (a["band"], b["band"]) == ("near", "far"), "paired fixture labels")
        groups[a["pid"], a["stratum"]].append((i, j))

    pids = sorted({lbl["pid"] for lbl in labels})
    refs = {pid: measured(pid)[1] for pid in pids}

    raw = {}
    raw_rg = {}
    raw_neutral = {}
    for shard in range(4):
        f = folder / f"trajectories-{shard}.json.gz"
        require(digest(f.read_bytes()) == seal["shards"][shard], f"shard {shard} sha256")
        for off, row in enumerate(read(f)):
            i = shard + 4 * off
            lbl = labels[i]
            ref = refs[lbl["pid"]]
            d0, ds0, rg0, _ = _indep_shape(inputs["items"][i]["bb"], ref)
            r0_ref = _indep_rg(ref)
            require((1.5 <= d0 <= 3.5) if lbl["band"] == "near" else (4.5 <= d0 <= 8.0), "rmsd band")
            if lbl["stratum"] == "compact":
                require(-0.50 - 1e-7 <= rg0 - r0_ref <= -0.10 + 1e-7, "compact rg band")
            else:
                require(0.10 - 1e-7 <= rg0 - r0_ref <= 0.50 + 1e-7, "extended rg band")
            raw_rg[i] = rg0
            raw_neutral[i] = _indep_neutral(row["neutral"], row["initial"], len(ref), blind_alpha)
            raw[i] = {}
            for arm, cfg in ARMS.items():
                trials = row["arms"][arm]
                require(len(trials) == 3, "3 restarts")
                all_parsed = [_trial_from_raw(tr, row["initial"], ref, cfg, blind_alpha) for tr in trials]
                best_com = min(range(3), key=lambda k: all_parsed[k]["score_common"])
                best_own = min(range(3), key=lambda k: all_parsed[k]["score_own"])
                require(best_com == row["starts"][arm] and best_own == row["starts_own"][arm], "restart choice")
                raw[i][arm] = dict(
                    sel=all_parsed[best_com],
                    own_sel=all_parsed[best_own],
                    all_delta=[p["delta"] for p in all_parsed],
                    all_d_shape=[p["d_shape"] for p in all_parsed],
                )

    # Independently verify EVERY sealed arm, neutral, and radius-baseline choice array
    for mode, key in (
        ("common", "score_common"),
        ("common_no_hb", "score_common_no_hb"),
        ("common_held_hb", "score_common_held_hb"),
        ("common_r6", "score_common_r6"),
        ("common_unb", "score_common_unb"),
        ("common_tanh12", "score_common_tanh12"),
        ("common_blind", "score_common_blind"),
    ):
        for arm in ARMS:
            picks = [min(pair, key=lambda idx: raw[idx][arm]["sel"][key]) for pair in inputs["fixtures"]]
            require(picks == seal["choices"][mode][arm], f"choice verify {mode}/{arm}")
    for arm in ARMS:
        p_own = [min(pair, key=lambda idx: raw[idx][arm]["own_sel"]["score_own"]) for pair in inputs["fixtures"]]
        p_inh = [min(pair, key=lambda idx: raw[idx][arm]["own_sel"]["score_inherited"]) for pair in inputs["fixtures"]]
        require(p_own == seal["choices"]["own"][arm], f"choice verify own/{arm}")
        require(p_inh == seal["choices"]["inherited"][arm], f"choice verify inherited/{arm}")

    for nk in (
        "score_common", "score_common_no_hb", "score_common_r6",
        "score_common_unb", "score_common_tanh12", "score_common_blind",
        "score_inherited",
    ):
        picks = [min(pair, key=lambda idx: raw_neutral[idx][nk]) for pair in inputs["fixtures"]]
        require(picks == seal["choices"]["neutral"][nk], f"neutral choice verify {nk}")

    rg_comp_picks = [min(pair, key=lambda idx: raw_rg[idx]) for pair in inputs["fixtures"]]
    rg_ext_picks = [min(pair, key=lambda idx: -raw_rg[idx]) for pair in inputs["fixtures"]]
    require(rg_comp_picks == seal["choices"]["rg_baseline"]["prefer_compact"], "rg_baseline compact")
    require(rg_ext_picks == seal["choices"]["rg_baseline"]["prefer_extended"], "rg_baseline extended")

    errors = defaultdict(float)

    def cmp_dict(label, got, exp):
        for k, v in got.items():
            err = abs(v - exp[k])
            require(err < 1e-7, f"{label}.{k} discrepancy {err}")
            errors[label] = max(errors[label], float(err))

    gate_keys = (
        "gate_A_activation", "gate_B_restoration", "gate_B_directional",
        "gate_C_wrong_way", "gate_D_recognition_common", "gate_D_recognition_own",
        "gate_E_hb_refinement", "gate_E_hb_recognition_common", "gate_E_hb_recognition_own",
        "gate_E_site_refinement", "gate_E_site_recognition_common", "gate_E_site_recognition_own",
    )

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
            require(elig_map[st] == bool(cell["eligible_recognition"]),
                    f"eligibility mismatch {pid}/{st}")
            for arm in ARMS:
                near = [raw[i][arm]["sel"] for i, _ in pairs]
                d_rmsd = [r["delta"] for r in near]
                d_shape = [r["d_shape"] for r in near]
                d_rg = [r["d_rg"] for r in near]
                d_rerr = [r["d_rerr"] for r in near]
                cmp_dict("rmsd", dict(mean=fmean(d_rmsd), median=median(d_rmsd),
                                      closer=sum(x < -TOL for x in d_rmsd)), cell["arms"][arm]["rmsd"])
                cmp_dict("shape", dict(mean=fmean(d_shape), median=median(d_shape),
                                       closer=sum(x < -TOL for x in d_shape)), cell["arms"][arm]["shape"])
                cmp_dict("rg", dict(mean=fmean(d_rg), median=median(d_rg)), cell["arms"][arm]["rg"])
                cmp_dict("rerr", dict(mean=fmean(d_rerr), median=median(d_rerr)), cell["arms"][arm]["rerr"])
                mv = {k: sum(r[k] for r in near) for k in ("accepted", "inward", "outward",
                                                           "shape_inward", "shape_outward",
                                                           "expanding", "contracting")}
                cmp_dict("moves", mv, cell["arms"][arm]["moves"])
                for rkey, skey in (
                    ("rank_common", "score_common"),
                    ("rank_common_no_hb", "score_common_no_hb"),
                    ("rank_common_held_hb", "score_common_held_hb"),
                    ("rank_common_r6", "score_common_r6"),
                    ("rank_common_unb", "score_common_unb"),
                    ("rank_common_tanh12", "score_common_tanh12"),
                    ("rank_common_blind", "score_common_blind"),
                ):
                    cmp_dict(rkey, _acc(pairs, lambda idx, a=arm, s=skey: raw[idx][a]["sel"][s]),
                             cell["arms"][arm][rkey])
                cmp_dict("rank_own", _acc(pairs, lambda idx, a=arm: raw[idx][a]["own_sel"]["score_own"]),
                         cell["arms"][arm]["rank_own"])
                cmp_dict("rank_inherited", _acc(pairs, lambda idx, a=arm: raw[idx][a]["own_sel"]["score_inherited"]),
                         cell["arms"][arm]["rank_inherited"])

            cmp_dict("rg_base_comp", _acc(pairs, lambda idx: raw_rg[idx]), cell["rg_baseline"]["prefer_compact"])
            cmp_dict("rg_base_ext", _acc(pairs, lambda idx: -raw_rg[idx]), cell["rg_baseline"]["prefer_extended"])
            for nk in (
                "score_common", "score_common_no_hb", "score_common_r6",
                "score_common_unb", "score_common_tanh12", "score_common_blind",
                "score_inherited",
            ):
                cmp_dict(f"neutral_{nk}", _acc(pairs, lambda idx, f=nk: raw_neutral[idx][f]), cell["neutral"][nk])

            got_g = _indep_eval_gates(pairs, raw, st, elig_map[st])
            exp_g = cell["gates"]
            for gk in gate_keys:
                require(got_g[gk] == bool(exp_g[gk]),
                        f"gate mismatch {pid}/{st}/{gk}: indep={got_g[gk]} graded={exp_g[gk]}")
            derived_cells[pid][st] = dict(eligible_recognition=elig_map[st], gates=got_g)

    for st in ("compact", "extended"):
        exp_pool_elig = all(derived_cells[pid][st]["eligible_recognition"] for pid in pids)
        require(exp_pool_elig == bool(summary["pooled"][st]["eligible_recognition"]),
                f"pooled stratum eligibility mismatch {st}")

    # Independently verify eligible-vs-exploratory recognition split aggregate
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
        "recognition_split counts mismatch",
    )
    if elig_pairs:
        for arm in ARMS:
            cmp_dict("split_elig_com", _acc(elig_pairs, lambda idx, a=arm: raw[idx][a]["sel"]["score_common"]),
                     rsplit["eligible"][arm]["common"])
            cmp_dict("split_elig_own", _acc(elig_pairs, lambda idx, a=arm: raw[idx][a]["own_sel"]["score_own"]),
                     rsplit["eligible"][arm]["own"])
    if expl_pairs:
        for arm in ARMS:
            cmp_dict("split_expl_com", _acc(expl_pairs, lambda idx, a=arm: raw[idx][a]["sel"]["score_common"]),
                     rsplit["exploratory"][arm]["common"])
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
        require(derived_shared[gk] == bool(summary["shared"][gk]), f"shared gate mismatch {gk}")
        require(derived_shared["pass_counts_of_6"][gk] == summary["shared"]["pass_counts_of_6"][gk],
                f"shared count mismatch {gk}")

    return dict(
        cases=len(raw),
        arms=len(ARMS),
        max_errors=dict(errors),
        derived_cells=derived_cells,
        shared=derived_shared,
        ok=True,
    )


if __name__ == "__main__":
    src = Path(sys.argv[1])
    res = check(src)
    if len(sys.argv) > 2:
        save(Path(sys.argv[2]), encode(res))
    else:
        print(encode(res).decode())
