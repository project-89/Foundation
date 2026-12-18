"""Independent post-grade SVD, eligibility, cross-score, and verdict checker.

Does NOT import capacity_verify or capacity_grade. Independently computes:
- Proper-rotation Kabsch SVD C-alpha RMSD, size-normalized Ds, and Rg.
- Within-stratum and pooled recognition eligibility from raw case labels & balance records.
- All three restart endpoints per (case, arm) for Gate E restart-averaged contrasts.
- All five preregistered gate suites (A, B, C, D, E) per (target x stratum) cell
  and all shared verdicts + pass counts.
- Sealed arm and radius-baseline pair choices (decomp, inherited, no_opp, rg_baseline)
  and fixed-endpoint cross-scores (cross_decomp_r6, cross_decomp_clr).
Asserts exact equality with results.json and returns the independently derived verdicts.
"""
from collections import defaultdict
from pathlib import Path
from statistics import fmean, median
import sys

import numpy as np
from scipy.special import i0e, i1e

from capacity_worker import ARMS, WEIGHT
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
    """Independent proper-rotation (det R = +1) Kabsch C-alpha RMSD."""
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
    """Independently recompute within-stratum and pooled recognition eligibility from raw labels."""
    # Recompute pooled 24-pair gates independently from raw labels
    all_pairs = pid_pairs_by_st["compact"] + pid_pairs_by_st["extended"]
    pooled_ok = len(all_pairs) == 24
    for field in (*COMFORT_FIELDS, "rg"):
        left = [labels[i][field] for i, _ in all_pairs]
        right = [labels[j][field] for _, j in all_pairs]
        smd, ks, _ = _indep_smd_ks(left, right)
        if smd is None or abs(smd) > SMD_LIMIT or ks > POOLED_KS_LIMIT + 1e-12:
            pooled_ok = False
    require(pooled_ok == all(balance["pooled"]["gates"].values()), "indep pooled balance gate parity")

    elig = {}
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
        elig[st] = st_ok and pooled_ok
    return elig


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


def _trial_from_raw(trial, t, ref, law):
    """Independently compute selected trial path metrics, activation, and cross-scores."""
    frames = np.asarray(trial["moves"], float)[:, 16:].reshape(4, *ref.shape)
    require(np.array_equal(frames[-1], np.asarray(trial["bb"], float)), "endpoint frame")
    trace = np.asarray(trial["trace"], float)[1:].reshape(32, 3)[3::8, :2]
    accepted = trace[:, 0] > trace[:, 1]
    require(np.array_equal(accepted, np.asarray(trial["steps"], float)[:, 2] > 0.0), "accepted flags")

    start = _indep_shape(t["bb"], ref)
    prev = start
    inward = outward = sh_in = sh_out = 0
    for s in range(4):
        cur = _indep_shape(frames[s], ref)
        if accepted[s]:
            dr = cur[0] - prev[0]
            ds = cur[1] - prev[1]
            if dr < -TOL:
                inward += 1
            elif dr > TOL:
                outward += 1
            if ds < -TOL:
                sh_in += 1
            elif ds > TOL:
                sh_out += 1
        prev = cur

    # Independent activation metrics for Gate A
    sh = trial["shell"]
    b0 = np.array([z[2] for z in t["sites"]], float)
    r0_g = np.asarray(t["r_eff"], float)
    b_post3 = np.asarray(sh["exposure"][3], float)
    r_post3_g = np.asarray(sh["r_eff"][3], float)
    r0_eff = np.full_like(r0_g, 6.0) if law in (0, 1) else r0_g
    r3_eff = np.full_like(r_post3_g, 6.0) if law in (0, 1) else r_post3_g
    I_slot0 = np.asarray(sh["I"][0][0], float)
    I_slot3 = np.asarray(sh["I"][3][1], float)
    I_end = np.asarray(trial["I"], float)
    K_end = np.asarray(trial["K"], float)

    cr0 = np.minimum(b0, I_slot0) * r0_eff
    cr3 = np.minimum(b_post3, I_slot3) * r3_eff
    cr_end = np.minimum(b_post3, I_end) * r3_eff
    pers_mask = (cr0 > 4.0) & (cr_end > 4.0)

    # Independent cross-scoring energies on this endpoint
    base_decomp = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide", "hb", "directional"))
    polar_full = float(WEIGHT * np.sum(b_post3 - np.minimum(b_post3, I_end)))
    v_clr = float(WEIGHT * np.sum(_indep_vmin(np.minimum(b_post3, I_end), r_post3_g)))
    common_eq = base_decomp + trial["clash"] + polar_full + trial["solvent"] + trial["internal"]

    return dict(
        delta=prev[0] - start[0],
        d_shape=prev[1] - start[1],
        d_rg=prev[2] - start[2],
        d_rerr=prev[3] - start[3],
        score=trial["score"],
        score_decomp=trial["score_decomp"],
        score_no_opp=trial["score_no_opp"],
        cross_decomp_r6=common_eq,
        cross_decomp_clr=common_eq + v_clr,
        accepted=int(accepted.sum()),
        inward=inward,
        outward=outward,
        shape_inward=sh_in,
        shape_outward=sh_out,
        n_sites=int(len(K_end)),
        sup_slot3=int(np.sum(cr3 > 4.0)),
        pers_mask=pers_mask,
        k_end=K_end,
    )


def _indep_eval_suite(pairs, raw, stratum, elig, live_arm, r6_arm, fixed_arm, eq_arm, blind_arm):
    near_l = [raw[i][live_arm] for i, _ in pairs]
    near_r6 = [raw[i][r6_arm] for i, _ in pairs]
    near_fix = [raw[i][fixed_arm] for i, _ in pairs]
    near_eq = [raw[i][eq_arm] for i, _ in pairs]
    near_bl = [raw[i][blind_arm] for i, _ in pairs]

    # Gate A
    n_sites = sum(r["sel"]["n_sites"] for r in near_l)
    sup_slot3 = sum(r["sel"]["sup_slot3"] for r in near_l)
    pers_k_l, pers_k_r6 = [], []
    pers_pos = 0
    for rl, rr in zip(near_l, near_r6, strict=True):
        pm = rl["sel"]["pers_mask"]
        kl = rl["sel"]["k_end"][pm]
        kr = rr["sel"]["k_end"][pm]
        pers_k_l.extend(kl.tolist())
        pers_k_r6.extend(kr.tolist())
        pers_pos += int(np.sum(kl > 0.0))
    pers_n = len(pers_k_l)
    mean_kl = fmean(pers_k_l) if pers_n else 0.0
    mean_kr = fmean(pers_k_r6) if pers_n else 0.0
    gate_A = (
        (sup_slot3 / n_sites if n_sites else 0.0) >= 0.05
        and pers_n > 0
        and pers_pos == pers_n
        and mean_kl > 0.50
        and mean_kl > 2.0 * mean_kr
    )

    # Gate B
    d_rmsd = [r["sel"]["delta"] for r in near_l]
    d_shape = [r["sel"]["d_shape"] for r in near_l]
    d_rg = [r["sel"]["d_rg"] for r in near_l]
    d_rerr = [r["sel"]["d_rerr"] for r in near_l]
    rg_dir_ok = (median(d_rg) > 0.0) if stratum == "compact" else (median(d_rg) < 0.0)
    gate_B_dir = _dir_ok(d_rmsd) and _dir_ok(d_shape) and (fmean(d_rerr) < 0.0) and rg_dir_ok
    gate_B = gate_B_dir and (fmean(d_rmsd) <= -0.10) and (fmean(d_shape) <= -0.03)

    # Gate C
    def mv_agg(rs):
        return {k: sum(r["sel"][k] for r in rs) for k in ("accepted", "inward", "outward")}
    mv_l, mv_r6, mv_bl = mv_agg(near_l), mv_agg(near_r6), mv_agg(near_bl)
    gate_C = _wrong_way_beats(mv_l, mv_r6) and _wrong_way_beats(mv_l, mv_bl)

    # Gate D
    acc_l = _acc(pairs, lambda idx: raw[idx][live_arm]["sel"]["score_decomp"])["accuracy"]
    acc_r6 = _acc(pairs, lambda idx: raw[idx][r6_arm]["sel"]["score_decomp"])["accuracy"]
    acc_bl = _acc(pairs, lambda idx: raw[idx][blind_arm]["sel"]["score_decomp"])["accuracy"]
    acc_fix = _acc(pairs, lambda idx: raw[idx][fixed_arm]["sel"]["score_decomp"])["accuracy"]
    acc_eq = _acc(pairs, lambda idx: raw[idx][eq_arm]["sel"]["score_decomp"])["accuracy"]
    gate_D = elig and (acc_l > 0.50) and (acc_l > acc_r6) and (acc_l > acc_bl)

    # Gate E (selected + 3-restart average, both RMSD and Ds, vs fixed AND eq)
    def beats_living(cmp_rows):
        sel_r = [u["sel"]["delta"] - v["sel"]["delta"] for u, v in zip(near_l, cmp_rows, strict=True)]
        sel_s = [u["sel"]["d_shape"] - v["sel"]["d_shape"] for u, v in zip(near_l, cmp_rows, strict=True)]
        avg_r = [fmean(u["all_delta"]) - fmean(v["all_delta"]) for u, v in zip(near_l, cmp_rows, strict=True)]
        avg_s = [fmean(u["all_d_shape"]) - fmean(v["all_d_shape"]) for u, v in zip(near_l, cmp_rows, strict=True)]
        return _dir_ok(sel_r) and _dir_ok(sel_s) and _dir_ok(avg_r) and _dir_ok(avg_s)

    gate_E_ref = beats_living(near_fix) and beats_living(near_eq)
    gate_E_rec = elig and (acc_l > acc_fix) and (acc_l > acc_eq)
    gate_E_comb = gate_E_ref and gate_E_rec

    return dict(
        gate_A_activation=gate_A,
        gate_B_restoration=gate_B,
        gate_B_directional=gate_B_dir,
        gate_C_wrong_way=gate_C,
        gate_D_recognition=gate_D,
        gate_E_living_refinement=gate_E_ref,
        gate_E_living_recognition=gate_E_rec,
        gate_E_living_combined=gate_E_comb,
    )


def check(folder):
    folder = Path(folder)
    summary = read(folder / "results.json")
    seal = read(folder / "choices.json.gz")
    inputs = read(folder / "inputs.json.gz")
    labels_doc = read(folder / "labels.json.gz")
    labels = labels_doc["cases"]
    provenance = labels_doc["provenance"]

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
            raw[i] = {}
            for arm, cfg in ARMS.items():
                _, law, _, _ = cfg
                trials = row["arms"][arm]
                best = int(np.argmin([tr["score"] for tr in trials]))
                require(len(trials) == 3 and best == row["starts"][arm], "restart choice")
                # Retain ALL 3 restart endpoints independently
                all_m = [_indep_shape(tr["bb"], ref) for tr in trials]
                sel = _trial_from_raw(trials[best], row["initial"], ref, law)
                raw[i][arm] = dict(
                    sel=sel,
                    all_delta=[m[0] - d0 for m in all_m],
                    all_d_shape=[m[1] - ds0 for m in all_m],
                )

    # Independently verify sealed arm choices and sealed radius-only choices
    for mode, key in (("decomp", "score_decomp"), ("inherited", "score"), ("no_opp", "score_no_opp")):
        for arm in ARMS:
            picks = [min(pair, key=lambda idx: raw[idx][arm]["sel"][key]) for pair in inputs["fixtures"]]
            require(picks == seal["choices"][mode][arm], f"choice verify {mode}/{arm}")
    rg_comp_picks = [min(pair, key=lambda idx: raw_rg[idx]) for pair in inputs["fixtures"]]
    rg_ext_picks = [min(pair, key=lambda idx: -raw_rg[idx]) for pair in inputs["fixtures"]]
    require(rg_comp_picks == seal["choices"]["rg_baseline"]["prefer_compact"], "rg_baseline compact choice")
    require(rg_ext_picks == seal["choices"]["rg_baseline"]["prefer_extended"], "rg_baseline extended choice")

    errors = defaultdict(float)

    def cmp_dict(label, got, exp):
        for k, v in got.items():
            err = abs(v - exp[k])
            require(err < 1e-7, f"{label}.{k} discrepancy {err}")
            errors[label] = max(errors[label], float(err))

    suites = dict(
        primary_single_warm=(
            "single_reff_clr_live_warm", "single_r6_lag_live_high",
            "single_reff_clr_fixed_warm", "single_reff_clr_eq", "single_blind_comp_live_warm",
        ),
        sensitivity_single_high=(
            "single_reff_clr_live_high", "single_r6_lag_live_high",
            "single_reff_clr_fixed_high", "single_reff_clr_eq", "single_blind_comp_live_warm",
        ),
        secondary_block_warm=(
            "block_reff_clr_live_warm", "block_r6_lag_live_high",
            "block_reff_clr_fixed_warm", "block_reff_clr_eq", "block_blind_comp_live_warm",
        ),
    )
    gate_keys = (
        "gate_A_activation", "gate_B_restoration", "gate_B_directional",
        "gate_C_wrong_way", "gate_D_recognition", "gate_E_living_refinement",
        "gate_E_living_recognition", "gate_E_living_combined",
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
                    f"eligibility mismatch {pid}/{st}: indep={elig_map[st]} graded={cell['eligible_recognition']}")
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
                                                           "shape_inward", "shape_outward")}
                cmp_dict("moves", mv, cell["arms"][arm]["moves"])
                for rkey, skey in (
                    ("rank_decomp", "score_decomp"),
                    ("rank_inherited", "score"),
                    ("rank_no_opp", "score_no_opp"),
                    ("cross_decomp_r6", "cross_decomp_r6"),
                    ("cross_decomp_clr", "cross_decomp_clr"),
                ):
                    cmp_dict(rkey, _acc(pairs, lambda idx, a=arm, s=skey: raw[idx][a]["sel"][s]),
                             cell["arms"][arm][rkey])

            # Compare independently derived rg_baseline summary
            cmp_dict("rg_base_comp", _acc(pairs, lambda idx: raw_rg[idx]), cell["rg_baseline"]["prefer_compact"])
            cmp_dict("rg_base_ext", _acc(pairs, lambda idx: -raw_rg[idx]), cell["rg_baseline"]["prefer_extended"])

            # Independently derive all 3 gate suites and compare every verdict against results.json
            derived_gates = {}
            for sname, s_arms in suites.items():
                got_g = _indep_eval_suite(pairs, raw, st, elig_map[st], *s_arms)
                exp_g = cell["gates"][sname]
                for gk in gate_keys:
                    require(got_g[gk] == bool(exp_g[gk]),
                            f"gate mismatch {pid}/{st}/{sname}/{gk}: indep={got_g[gk]} graded={exp_g[gk]}")
                derived_gates[sname] = got_g
            derived_cells[pid][st] = dict(eligible_recognition=elig_map[st], gates=derived_gates)

    # Verify pooled-stratum eligibility matches AND of target-stratum eligibilities
    for st in ("compact", "extended"):
        exp_pool_elig = all(derived_cells[pid][st]["eligible_recognition"] for pid in pids)
        require(exp_pool_elig == bool(summary["pooled"][st]["eligible_recognition"]),
                f"pooled stratum eligibility mismatch {st}")

    # Independently derive shared verdicts & pass counts and compare against summary["shared"]
    derived_shared = {}
    for sname in suites:
        derived_shared[sname] = {
            gk: all(derived_cells[pid][st]["gates"][sname][gk] for pid in pids for st in ("compact", "extended"))
            for gk in gate_keys
        }
        derived_shared[sname]["pass_counts_of_6"] = {
            gk: sum(bool(derived_cells[pid][st]["gates"][sname][gk]) for pid in pids for st in ("compact", "extended"))
            for gk in gate_keys
        }
        for gk in gate_keys:
            require(derived_shared[sname][gk] == bool(summary["shared"][sname][gk]),
                    f"shared gate mismatch {sname}/{gk}")
            require(derived_shared[sname]["pass_counts_of_6"][gk] == summary["shared"][sname]["pass_counts_of_6"][gk],
                    f"shared count mismatch {sname}/{gk}")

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
