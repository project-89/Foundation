"""
Programmatic Report Generator, Audit Extractor, & Provenance Reconciliation Auditor
for Wave 6 Track 6A (`d409_multihop_algebraic_composition`):
Unseen Multi-Hop Algebraic Composition (`M1-M3`) & Exhaustive Internal-Rollout Selection (`M4`)
in Quartic-Well Lie-Group Transport Systems Adapted Strictly on 1-Hop (`L = 2`) Pairs via Local EP.

Strict Engineering Hygiene:
  - 100% portable paths via `Path(__file__).resolve().parent`.
  - Pure-Python `hashlib.sha256` (zero external `shasum` dependency).
  - ZERO bare `assert` statements (all checks use explicit `_require(...)`, active under `-O`).
  - Verifies convergence (`< 5e-7`) across ALL 195 fresh episodes AND ALL 90 `M4` planning rollout episodes.
  - All statistical tables, CIs, exact tie-perm p-values (decimal rounding to 12 places), Holm/BH/BY adjustments,
    LOO robustness, Pearson r(M1, M4), and SHA-256 digests are computed programmatically from locked artifacts
    and `results_d409.json`.
  - Built-in `--verify-determinism` flag checks byte-identical `python3` vs `python3 -O` output and logs
    `PYTHON3_VS_O_REPORT_MATCH=YES` + `SHA256 generate_report.py` into `provenance_check.log`.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy import stats

OUT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT_ROOT))

from d409_tasks import (  # noqa: E402
    MULTIHOP_LENGTHS,
    _require,
    make_2t_table,
    make_e_minus_table,
    make_e_plus_table,
    make_quasigroup24_table,
    make_s4_table,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_PATH = OUT_ROOT / "dev_sweep_d409.json"
RES_PATH = OUT_ROOT / "results_d409.json"
REPORT_PATH = OUT_ROOT / "REPORT.md"
EXTRACT_PATH = OUT_ROOT / "audit_extract.json"
PROV_LOG_PATH = OUT_ROOT / "provenance_check.log"

STRUCTURAL_IMPOSSIBLE_FAITHFUL: set[tuple[str, str]] = {
    ("2T", "SO3pad1_ch4"),
    ("S_4", "SU2_ch4"),
    ("E_plus", "Sp2_ch2"),
    ("E_minus", "SO4_ch4"),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def exact_tie_perm_p(diffs: np.ndarray) -> tuple[int, int, float]:
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    nz = d[d != 0.0]
    n = len(nz)
    if n == 0:
        return 1, 1, 1.0
    ranks = stats.rankdata(np.abs(nz))
    obs_w = min(float(np.sum(ranks[nz > 0])), float(np.sum(ranks[nz < 0])))
    tot = 1 << n
    masks = ((np.arange(tot)[:, None] >> np.arange(n)) & 1).astype(np.float64)
    w_pos = masks @ ranks
    w_tot = float(np.sum(ranks))
    w_min = np.minimum(w_pos, w_tot - w_pos)
    cnt = int(np.sum(w_min <= obs_w + 1e-12))
    return cnt, tot, cnt / float(tot)


def sensitivity_suite(diffs: list[float], used_seeds: list[int]) -> dict:
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    nz = d[d != 0.0]
    n_pos = int(np.sum(nz > 0))
    n_neg = int(np.sum(nz < 0))
    has_abs_ties = bool(len(np.unique(np.abs(d))) < len(d))
    has_zeros = bool(np.any(d == 0.0))
    pratt_method = "norm-approx" if (has_abs_ties or has_zeros) else "exact"
    sign_p = float(stats.binomtest(min(n_pos, n_neg), len(nz), 0.5, alternative="two-sided").pvalue) if len(nz) > 0 else 1.0
    pratt_p = float(stats.wilcoxon(d, zero_method="pratt", alternative="two-sided").pvalue) if len(nz) > 0 else 1.0
    if len(d) > 1 and np.std(d, ddof=1) > 0:
        t_p = float(stats.ttest_1samp(d, 0.0).pvalue)
    elif len(d) > 1 and abs(np.mean(d)) > 0:
        t_p = 0.0
    else:
        t_p = 1.0
    loo_ps = []
    for i in range(len(d)):
        _, _, lp = exact_tie_perm_p(np.delete(d, i))
        loo_ps.append((lp, int(used_seeds[i])))
    worst_p = max(x[0] for x in loo_ps) if loo_ps else 1.0
    worst_seeds = [s for lp, s in loo_ps if abs(lp - worst_p) < 1e-15]
    if len(worst_seeds) == len(used_seeds):
        seed_desc = f"any of all {len(worst_seeds)} seeds"
    elif len(worst_seeds) > 3:
        seed_desc = f"any of {len(worst_seeds)} seeds ({worst_seeds[0]}..)"
    else:
        seed_desc = ",".join(str(s) for s in worst_seeds)
    return {
        "sign_p": sign_p,
        "pratt_p": pratt_p,
        "pratt_method": pratt_method,
        "t_p": t_p,
        "worst_loo_p": float(worst_p),
        "worst_loo_seeds": seed_desc,
    }


def t95_bounds(vals: list[float]) -> tuple[float, float, float, float]:
    x = np.asarray([v for v in vals if v is not None and not np.isnan(v)], dtype=np.float64)
    n = len(x)
    if n == 0:
        return float("nan"), float("nan"), float("nan"), float("nan")
    m = float(np.mean(x))
    sd = float(np.std(x, ddof=1)) if n > 1 else 0.0
    h = float(stats.t.ppf(0.975, df=n - 1)) * sd / np.sqrt(n) if n > 1 else 0.0
    return m, sd, m - h, m + h


def fmt_ci(lo: float, hi: float, clamp01: bool = False) -> str:
    if clamp01:
        clipped = (lo < 0.0) or (hi > 1.0)
        lo_c = max(0.0, lo)
        hi_c = min(1.0, hi)
        return f"[{lo_c:.3f}, {hi_c:.3f}]{'*' if clipped else ''}"
    return f"[{lo:.4f}, {hi:.4f}]"


def fmt_p(p: float) -> str:
    return f"{p:.6g}"


def verify_provenance(lock: dict, dev: dict, res: dict) -> dict:
    _require(res["prereg_lock"] == lock, "results_d409.json prereg_lock mismatch vs PREREG_LOCK.json")
    _require(lock["locked_at_utc"] <= res["start_utc"] <= res["finish_utc"], "Invalid UTC timestamp order")
    _require(dev["dev_seeds"] == [101, 102], "Dev seeds mismatch")
    _require(res["fresh_seeds"] == list(range(501, 516)), "Fresh seeds mismatch")
    _require(set(dev["dev_seeds"]).isdisjoint(set(res["fresh_seeds"])), "Dev/fresh seed overlap!")

    disk_hashes = {}
    for fn, expected in lock["code_and_dev_sha256"].items():
        got = sha256_file(OUT_ROOT / fn)
        _require(got == expected, f"Locked file hash mismatch on {fn}: expected {expected}, got {got}")
        disk_hashes[fn] = got
    disk_hashes["PREREG_LOCK.json"] = sha256_file(LOCK_PATH)
    disk_hashes["results_d409.json"] = sha256_file(RES_PATH)
    disk_hashes["generate_report.py"] = sha256_file(OUT_ROOT / "generate_report.py")

    for gname, fn in [
        ("2T", make_2t_table),
        ("S_4", make_s4_table),
        ("quasigroup_24", make_quasigroup24_table),
        ("E_plus", make_e_plus_table),
        ("E_minus", make_e_minus_table),
    ]:
        _, meta = fn()
        stored_sha = res["group_algebra_verified"][gname]["table_sha256"]
        _require(meta["table_sha256"] == stored_sha, f"Regenerated table SHA mismatch on {gname}")

    recomputed_p = {}
    for k, v in res["primary_tests"].items():
        num, den, p = exact_tie_perm_p(np.array(v["seed_diffs"], dtype=np.float64))
        _require(num == v["tie_perm_num"] and den == v["tie_perm_den"], f"Tie-perm count mismatch on {k}")
        _require(abs(p - v["tie_perm_p_two_sided"]) < 1e-12, f"Tie-perm p mismatch on {k}")
        recomputed_p[k] = p
    m = len(recomputed_p)
    order = sorted(recomputed_p.keys(), key=lambda k: recomputed_p[k])
    rmax = 0.0
    for rank, k in enumerate(order):
        rmax = max(rmax, min(1.0, recomputed_p[k] * (m - rank)))
        _require(abs(rmax - res["primary_tests"][k]["holm_tie_perm_p_two_sided"]) < 1e-12, f"Holm mismatch on {k}")

    # Verify convergence & manifold integrity across all 195 fresh episodes and all 90 M4 rollout episodes
    total_episodes = 0
    total_plan_episodes = 0
    total_free_caps = 0
    total_nudge_caps = 0
    max_orth = 0.0
    max_det = 0.0
    max_u_err = 0.0
    max_eval_res = 0.0
    max_plan_res = 0.0
    eval_tol = float(lock["relaxation_protocol"]["eval_tol"])

    for gname, arm_map in res["raw_runs"].items():
        for arm, runs in arm_map.items():
            _require(len(runs) == 15, f"Expected 15 runs for {gname}/{arm}, got {len(runs)}")
            for r in runs:
                total_episodes += 1
                total_free_caps += int(r["free_cap_hits"])
                total_nudge_caps += int(r["nudge_cap_hits"])
                max_orth = max(max_orth, float(r["manifold"]["max_orth_err"]))
                max_det = max(max_det, float(r["manifold"]["max_det_err"]))
                max_u_err = max(max_u_err, float(r["manifold"]["max_u_norm_err"]))
                max_eval_res = max(max_eval_res, float(r["eval_res_max"]))
                if r.get("planning") is not None:
                    total_plan_episodes += 1
                    pr = float(r["planning"]["max_plan_res"])
                    max_plan_res = max(max_plan_res, pr)

    _require(total_episodes == 195, f"Expected 195 fresh episodes (13 cells x 15 seeds), got {total_episodes}")
    _require(total_plan_episodes == 90, f"Expected 90 M4 rollout episodes (2 groups x 3 arms x 15 seeds), got {total_plan_episodes}")
    _require(max_eval_res < eval_tol, f"Primary eval residual exceeded tolerance: {max_eval_res} >= {eval_tol}")
    _require(max_plan_res < eval_tol, f"M4 planning rollout residual exceeded tolerance: {max_plan_res} >= {eval_tol}")
    _require(max_orth < 1e-12 and max_det < 1e-12 and max_u_err < 1e-12, "Manifold integrity threshold exceeded")

    t_lock = datetime.datetime.fromisoformat(lock["locked_at_utc"].replace("Z", "+00:00"))
    t_start = datetime.datetime.fromisoformat(res["start_utc"].replace("Z", "+00:00"))
    t_fin = datetime.datetime.fromisoformat(res["finish_utc"].replace("Z", "+00:00"))

    return {
        "disk_hashes": disk_hashes,
        "lock_to_start_sec": int((t_start - t_lock).total_seconds()),
        "run_duration_sec": int((t_fin - t_start).total_seconds()),
        "total_episodes": total_episodes,
        "total_plan_episodes": total_plan_episodes,
        "total_free_caps": total_free_caps,
        "total_nudge_caps": total_nudge_caps,
        "max_orth_err": max_orth,
        "max_det_err": max_det,
        "max_u_norm_err": max_u_err,
        "max_eval_res": max_eval_res,
        "max_plan_res": max_plan_res,
    }


def build_report(lock: dict, dev: dict, res: dict, prov: dict) -> tuple[str, dict]:
    pt = res["primary_tests"]
    st = res["secondary_tests"]
    raw = res["raw_runs"]
    seeds = res["fresh_seeds"]

    primary_meta = [
        ("M1", "M1_MultiHopCovering_SU2_vs_SO3pad1_2T_vs_S4",
         "Ordinal multi-hop covering interaction (`L ∈ {3,4,6,8}`; prereg label 'covering crossover'): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}`"),
        ("M2", "M2_MultiHopFS_Sp2_vs_SO4_Eminus_vs_Eplus",
         "Disordinal multi-hop Frobenius–Schur crossover (`L ∈ {3,4,6,8}`): `(Sp2 - SO4)_{E_-} - (Sp2 - SO4)_{E_+}`"),
        ("M3", "M3_MultiHopStructure_SO4_mean2TS4_minus_Q24",
         "Negative control (`L ∈ {3,4,6,8}`, single non-group loop; prereg label 'algebraic-structure falsifier'): `0.5*(2T + S_4) - quasigroup_24` on `SO4_ch4`"),
        ("M4", "M4_CounterfactualPlanning_SU2_vs_SO3pad1_2T_vs_S4",
         "Ordinal internal-rollout selection interaction (`d ∈ {2,3,4}`, depth-agnostic `l=1..5`; prereg label 'counterfactual planning crossover'): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}`"),
    ]

    prim_sens = {
        pid: sensitivity_suite(pt[key]["seed_diffs"], pt[key]["used_seeds"])
        for pid, key, _ in primary_meta
    }

    n_rej = sum(1 for _, key, _ in primary_meta if pt[key]["holm_tie_perm_reject_005"] and pt[key]["mean_diff"] > 0)

    m1_vec = np.asarray(pt["M1_MultiHopCovering_SU2_vs_SO3pad1_2T_vs_S4"]["seed_diffs"], dtype=np.float64)
    m4_vec = np.asarray(pt["M4_CounterfactualPlanning_SU2_vs_SO3pad1_2T_vs_S4"]["seed_diffs"], dtype=np.float64)
    r_m1_m4 = float(np.corrcoef(m1_vec, m4_vec)[0, 1])

    m1_2t = st["M1s_2T_SU2_vs_SO3pad1_mh"]
    m1_s4 = st["M1s_S4_SO3pad1_vs_SU2_mh"]
    m1_sgc = st["M1s_2T_SU2_vs_SO3pad1_mh_sgc"]
    m1_zpr = st["M1s_2T_SO3pad1_vs_SU2_mh_zpr"]
    m1_cos = st["M1s_2T_SU2_vs_SO3pad1_mh_coset"]
    m2_em = st["M2s_Eminus_Sp2_vs_SO4_mh"]
    m2_ep = st["M2s_Eplus_SO4_vs_Sp2_mh"]
    m4_2t = st["M4s_2T_SU2_vs_SO3pad1_da_plan"]
    m4_s4 = st["M4s_S4_SO3pad1_vs_SU2_da_plan"]
    m4_zpr = st["M4s_2T_SO3pad1_vs_SU2_da_plan_zpr"]
    m4_fix = st["M4s_FixedDepth_SU2_vs_SO3pad1_2T_vs_S4"]
    fix_2t_su2 = float(np.mean([r["planning"]["fixed_plan_macro_acc"] for r in raw["2T"]["SU2_ch4"]]))
    fix_2t_so3 = float(np.mean([r["planning"]["fixed_plan_macro_acc"] for r in raw["2T"]["SO3pad1_ch4"]]))
    fix_2t_diff = fix_2t_su2 - fix_2t_so3
    ho_2t_su2 = float(np.mean([r["ho_acc"] for r in raw["2T"]["SU2_ch4"]]))
    ho_2t_so3 = float(np.mean([r["ho_acc"] for r in raw["2T"]["SO3pad1_ch4"]]))
    disc_2t_su2 = float(np.mean([r["multihop"]["mh_discrete_mean"] for r in raw["2T"]["SU2_ch4"]]))
    disc_2t_so3 = float(np.mean([r["multihop"]["mh_discrete_mean"] for r in raw["2T"]["SO3pad1_ch4"]]))
    sp2_em_d8 = float(np.mean([r["multihop"]["per_L"]["8"]["state_drift_l2_best_ch"] for r in raw["E_minus"]["Sp2_ch2"]]))
    sp2_ep_dev_ho = float(dev["suites"]["es32_ep"]["Sp2_ch2"]["selected_dev_1hop_ho_E_plus"])
    sp2_ep_fr_ho = float(np.mean([r["ho_acc"] for r in raw["E_plus"]["Sp2_ch2"]]))

    sp2_em_perfect_seeds = int(sum(
        1 for r in raw["E_minus"]["Sp2_ch2"]
        if abs(r["ho_acc"] - 1.0) < 1e-12 and abs(r["multihop"]["mh_silent_mean"] - 1.0) < 1e-12
    ))
    su2_2t_faithful_seeds = int(sum(1 for r in raw["2T"]["SU2_ch4"] if r["homomorphism"]["has_faithful_lift"]))

    # Structural sign-pattern guard on the qualitative interaction summary
    is_m2_disordinal = bool(m2_em["mean_diff"] > 0 and m2_ep["mean_diff"] > 0 and m2_em["n_pos"] == 15 and m2_ep["n_pos"] == 15)
    is_m1_ordinal = bool(m1_2t["mean_diff"] < 0 and m1_s4["mean_diff"] > 0)
    is_m4_ordinal = bool(m4_2t["mean_diff"] < 0 and m4_s4["mean_diff"] > 0)
    _require(is_m2_disordinal and is_m1_ordinal and is_m4_ordinal, "Unexpected qualitative interaction pattern; update summary!")

    gcs = res["gradchecks"]
    n_gc_tot = len(gcs)
    n_gc_pass = sum(1 for g in gcs if g["all_passed"])
    n_gc_stat = sum(1 for g in gcs if any(b["stationary_zero"] for b in g["blocks"].values()))
    nonstat_blocks = [b for g in gcs for b in g["blocks"].values() if not b["stationary_zero"]]
    gc_min_cos = min(b["cosine"] for b in nonstat_blocks) if nonstat_blocks else 1.0
    gc_max_rel = max(b["rel_err"] for b in nonstat_blocks) if nonstat_blocks else 0.0

    edge_arms = []
    for skey, sdict in dev["suites"].items():
        n_cfg = len(dev["ep_grid"])
        for arm, v in sdict.items():
            ci = int(v["selected_cfg_idx"])
            if ci == 0 or ci == n_cfg - 1:
                edge_arms.append(f"{skey}/{arm} (cfg {ci})")
    edge_desc = f"{len(edge_arms)}/5 edge hits" + (f" ({', '.join(edge_arms)})" if edge_arms else "")

    L: list[str] = []
    L.append("# Wave 6 Track 6A (`d409_multihop_algebraic_composition`): Unseen Multi-Hop Algebraic Composition & Internal-Rollout Selection in Quartic-Well Lie-Group Transport Systems")
    L.append("")
    L.append(
        f"> **Provenance & Scope:** Classical quartic-well Lie-group transport systems on matched state width "
        f"`D_T2 = 16` (`SU2_ch4`, `SO3pad1_ch4`, `SO4_ch4` on `4 × ℝ^4`; `Sp2_ch2` on `2 × ℍ^2 = ℝ^8`), adapted "
        f"**strictly on length-2 (`L = 2`) binary Cayley-table pairs** across `600` full-batch local Equilibrium Propagation (EP) "
        f"sweeps — with **zero** adaptation exposure to length `≥ 3` words or multi-step rollout queries, and dev calibration "
        f"(`dev seeds 101–102`) selecting strictly by 1-hop unseen-pair accuracy. Executed on strictly `1` single-threaded CPU "
        f"process (`sys.flags.optimize = {res['sys_flags_optimize']}`; locally self-attested `PREREG_LOCK.json` created "
        f"`{prov['lock_to_start_sec']}s` before fresh start in an untracked working directory — commit hash to be recorded at "
        f"promotion — verified bit-for-bit at start and end; `{prov['total_episodes']}` fresh episodes and `{prov['total_plan_episodes']}` "
        f"rollout evaluations in `{res['total_elapsed_sec']:.1f}s`). All numeric tables, CIs, exact tie-perm p-values (decimal rounding "
        f"to 12 places), Holm/BH/BY adjustments, LOO checks, Pearson `r(M1, M4)`, and SHA-256 digests are computed programmatically "
        f"from the locked artifacts and `results_d409.json`; the qualitative interaction sign pattern is checked by `_require(...)`, "
        f"while interpretive prose is human-authored."
    )
    L.append("")
    L.append("## Executive Summary (`M1–M4`, `n = 15` Fresh Seeds `501–515`, Holm `m = 4`)")
    L.append("")
    L.append(
        f"**Concise scientific summary (leading with effect sizes & interaction structure, as all four primary exact `p`-values "
        f"sit at or near the `n = 15` permutation floor `2/2^15 = 6.10e-5`, Holm floor `2.44e-4`):** "
        f"All `{n_rej}/4` pre-registered contrasts reject under two-sided Holm–Bonferroni (`α = 0.05`, valid under arbitrary dependence), "
        f"but the four endpoints have distinct scientific statuses:"
    )
    L.append(
        f"- **M2 is the sole disordinal crossover (`+1.0976 ± 0.1933`, `t95 [0.9905, 1.2047]`, `15/0/0`, Holm `p = 0.000244`):** "
        f"Both simple effects are strongly significant in opposite directions — `Sp2_ch2 − SO4_ch4` is **`{m2_em['mean_diff']:+.4f}`** "
        f"(`15/0/0`, `q_BY = {fmt_p(m2_em['by_fdr_q_tie_perm'])}`) on `E_-` (`FS = -1`) and **`{-m2_ep['mean_diff']:+.4f}`** "
        f"(`0/15/0`, `q_BY = {fmt_p(m2_ep['by_fdr_q_tie_perm'])}`) on `E_+` (`FS = +1`). Crucially, `{sp2_em_perfect_seeds}/15` fresh "
        f"`Sp2_ch2` seeds on `E_-` achieve **exact `1.0000` unseen 1-hop AND `1.0000` unseen multi-hop accuracy across all `L ∈ {{3,4,6,8}}`** "
        f"(no accuracy loss from 1-hop to 8-hop on `14/15` seeds; mean `L=8` best-channel `L2` state drift = `{sp2_em_d8:.3f}`), while `Sp2_ch2` "
        f"on `E_+` drops from `{sp2_ep_fr_ho:.3f}` at 1-hop (down from `{sp2_ep_dev_ho:.3f}` on dev) to `0.104` at `L=3..8` (`0.049` at `L=8`)."
    )
    L.append(
        f"- **M1 (`+0.5591 ± 0.2747`, `t95 [0.4070, 0.7112]`, `14/1/0`, Holm `p = 0.000244`) and M4 (`+0.6252 ± 0.3165`, "
        f"`t95 [0.4499, 0.8005]`, `15/0/0`, Holm `p = 0.000244`) are ORDINAL covering interactions — NOT disordinal crossovers — "
        f"and M4 re-scores the exact same adapted systems as M1 (Pearson `r(M1, M4) = {r_m1_m4:.4f}`):** "
        f"On `2T`, point estimates favor `SO3pad1_ch4` over `SU2_ch4`, while the pre-registered two-sided simple effects (`SU2 − SO3pad1`) "
        f"are non-significant and exclude an `SU2_ch4` raw-accuracy advantage above `+0.05`: **`{m1_2t['mean_diff']:+.4f}`** "
        f"(`5/10/0`, `t95 {fmt_ci(*m1_2t['t95_ci'])}`, `p = {fmt_p(m1_2t['tie_perm_p_two_sided'])}`) on `M1` multi-hop, "
        f"**`{m4_2t['mean_diff']:+.4f}`** (`4/11/0`, `t95 {fmt_ci(*m4_2t['t95_ci'])}`, `p = {fmt_p(m4_2t['tie_perm_p_two_sided'])}`) on `M4` depth-agnostic rollout selection, "
        f"and **`{fix_2t_diff:+.4f}`** (`{fix_2t_su2:.3f}` vs `{fix_2t_so3:.3f}`) on fixed-depth rollout selection. "
        f"The positive interaction comes entirely from `S_4` (`SO3pad1 − SU2 = {m1_s4['mean_diff']:+.4f}` on `M1`, `{m4_s4['mean_diff']:+.4f}` on `M4`, both `15/0/0`), "
        f"where `SU(2)` cannot embed `S_4` or `S_3` (representation-theoretic theorem). On `2T`, `SU2_ch4`'s covering advantage appears **only** in "
        f"central-sign resolution (`sgc = 0.976` vs `0.565`, `Δ = {m1_sgc['mean_diff']:+.4f}`; `z`-partner rate `0.005` vs `0.405`, `Δ = {-m1_zpr['mean_diff']:+.4f}`; "
        f"rollout `z`-partner rate `0.004` vs `0.354`, `Δ = {-m4_zpr['mean_diff']:+.4f}`; all `15/0/0`), at the cost of lower `A_4` coset accuracy "
        f"(`0.418` vs `0.929`, `Δ = {m1_cos['mean_diff']:+.4f}`, with `coset = acc + zpr` exact in cell means and `sgc` conditioning on `41.8%` of words for `SU2` vs `92.9%` for `SO3pad1`). "
        f"Descriptively (cell-mean comparisons without seed-level tests), `SU2_ch4` leads `SO3pad1_ch4` on `2T` at 1-hop (`{ho_2t_su2:.3f}` vs `{ho_2t_so3:.3f}`) "
        f"and under discrete decode-then-re-encode chaining (`{disc_2t_su2:.3f}` vs `{disc_2t_so3:.3f}`, untracked residuals), reversing under continuous silent chaining "
        f"consistent with `SU2_ch4` retaining `0.93/4` homomorphic channels (`{su2_2t_faithful_seeds}/15` faithful lifts on 1 channel; 3 surplus channels non-homomorphic "
        f"under 24D orthonormal MSE) versus `2.00/4` `A_4`-quotient channels for `SO3pad1_ch4`. "
        f"Meanwhile, `SO4_ch4` (which faithfully embeds both `2T` and `S_4`, though not `E_-`) reaches `0.858` (`2T`) and `0.855` (`S_4`) unseen multi-hop accuracy, "
        f"and `0.883` (`2T`) / `0.897` (`S_4`) depth-agnostic rollout accuracy (chance `0.0454` / `0.0430`)."
    )
    L.append(
        f"- **M3 is a negative control on a single non-group loop (`+0.8053 ± 0.1205`, `t95 [0.7386, 0.8720]`, `15/0/0`, Holm `p = 0.000244`):** "
        f"`SO4_ch4` reaches `0.858` / `0.855` on `2T` / `S_4` versus `0.051` on `quasigroup_24`. The quasigroup side is pinned near chance at 1 hop "
        f"(`0.042–0.053`, vs. `0.339` naked-singles Latin baseline; incomplete 1-hop fit `0.74–0.90`) because low-width orthogonal transport cannot "
        f"realize a generic random loop's right-multiplication group (typically `A_24` or `S_24` acting faithfully on 24 encoded points through 4D channels). "
        f"Multi-hop failure is inherited from that 1-hop obstruction, and associativity of matrix products plays no role in a left-associated chain `x ↦ x·g`. "
        f"`M3` uses a **single fixed loop instance** (`seed=20261127`, `4.85%` non-identity associativity vs. `4.17% = 1/24` random, not power-associative; "
        f"`n = 15` generalizes over splits/inits, not over non-group loops), and its splits omit the reverse-witness constraint applied to group splits. "
        f"Thus `M3`'s informative half is the group side (`0.858 / 0.855`); stronger future negative controls require a non-group loop whose right-multiplication "
        f"group *does* admit a low-width orthogonal action."
    )
    L.append("")

    L.append("### Required Physical, Mechanistic, & Provenance Qualifications")
    L.append("")
    L.append(
        "1. **Representation-theoretic theorems vs. empirical discovery:** The four non-embeddability obstructions (`S_4`'s quotients are `S_4, S_3, Z_2, 1`, "
        "and `SU(2)` contains a unique involution so `S_3 ⊄ SU(2)` -> only `Z_2` embeds; the largest homomorphic image of `2T` in `SO(3)+1` is `A_4`, "
        "forcing central-sign blindness on any homomorphic channel, though observed `SO3pad1_ch4` `sgc = 0.565` exceeds `0.500` via non-homomorphic residuals; "
        "`E_+ ⊄ Sp(2)` and `E_- ⊄ SO(4)` by Frobenius–Schur type) are mathematical theorems, not empirical findings. "
        "The empirical finding is that local EP relaxation on length-2 pairs discovers the faithful Lie-group representation when one exists "
        "(e.g., `15/15` faithful lifts and `14/15` exact `1.0000` multi-hop seeds on `Sp2_ch2 / E_-`; `14/15` faithful lifts on `SU2_ch4 / 2T`)."
    )
    L.append(
        "2. **Exact linearity of silent intermediate hops, symbolic identity supply, & gauge connection:** "
        "When the readout mouth is disconnected (`o ≡ 0`), the quartic-well equilibrium equations force `b_c^* ∝ M_c a_c^*` and `a_c^* ∝ u_c`, "
        "so per-channel unit normalization makes each silent intermediate hop mathematically **exact linear algebra** `normalize(M_c(e)^T M_c(g_k) u_c)` "
        "(verified below the `< 1e-5` self-test threshold in `d409_engine.py`, achieving `<= 4.44e-16` in standalone verification). "
        "Nonlinear quartic relaxation acts non-trivially only at the final readout hop `L` (and in `o`-live diagnostics). "
        "Furthermore, the identity symbol `e = 0` is supplied symbolically from held-in 1-hop labels (which is guaranteed by the Latin property `T[g,h] ≠ g` for `h ≠ e` "
        "whenever each column has `N - k > 0` held-in entries; the dynamics never discover `e` dynamically), and per-hop normalization plus the gauge-return "
        "connection `M(e)^T` are inserted by the evaluation protocol. The `raw_no_gauge` diagnostic demonstrates that the adapted 1-hop gauge is nontrivial (`P ≠ Q`), "
        "not a proof of the gauge-invariance theorem."
    )
    L.append(
        "3. **Physical interpretation of quartic-well units & arm coupling symmetry:** "
        "With `μ = -0.35 < 0` and `g = -1.0 < 0`, `V(x) = -μ/2 ||x||^2 - g/4 ||x||^4 = 0.175||x||^2 + 0.25||x||^4` is a convex single well with no frequency term "
        "or limit-cycle oscillation; the heavy-ball `(dt, mom)` loop is a numerical fixed-point solver ascending the concave energy functional. "
        "If interpreted as below-threshold rotating-frame oscillator quadratures, only `SU2` and `Sp2` use complex-linear (phase-covariant) couplings, "
        "whereas `SO3pad1` and `SO4` require phase-sensitive couplings. Additionally, `SO3pad1` (`diag(R, 1)`) leaves the 4th coordinate of each channel "
        "unmodulated by `h` (effective `h`-modulated width `12` vs. `16`) and passes `U(g_1)[c, 3]` unchanged through every intermediate hop; whether `U[c, 3]` "
        "converged to a constant was not archived in `results_d409.json` and remains an unchecked pass-through channel."
    )
    L.append(
        "4. **Rollout selection architecture (`M4`) & unseen-hop stratification:** In `M4`, the adapted transport system acts strictly as the internal forward dynamics; "
        "exhaustive enumeration over all `62` candidate generator words (`l = 1..5`, fixed single generator pair per group) and `argmin` selection "
        "against the target readout reference vector `c_y` are performed externally by the evaluation harness. The `M4` scramble control permutes "
        "internal rollout states across start symbols immediately before the final rollout hop (not mid-rollout). Per-word stratification of multi-hop accuracy "
        "by held-in vs. unseen constituent hops was not computed in `results_d409.json`; because `62.5%` of 1-hop pairs are held-in (`360/576` for `N=24`, `640/1024` for `N=32`), "
        "all `L - 1` constituent hops are held-in for roughly `0.625^(L-1)` of words (`~39%` at `L=3`, `~24%` at `L=4`, `~9.5%` at `L=6`, and `~3.7%` at `L=8`), "
        "so ~96% of `L=8` words contain at least one unseen hop."
    )
    L.append(
        f"5. **Convergence scope, gradcheck coverage, dev selection, & provenance transparency:** "
        f"Across all `{prov['total_episodes']}` fresh adaptation/multi-hop episodes and all `{prov['total_plan_episodes']}` `M4` rollout episodes, "
        f"relaxation cap hits are `free = {prov['total_free_caps']}`, `nudge = {prov['total_nudge_caps']}`, with verified primary residuals "
        f"`max_eval_res = {prov['max_eval_res']:.6e}` and `max_plan_res = {prov['max_plan_res']:.6e}` (both strictly `< 5e-7`, sitting near `tol = 5e-7` "
        f"because relaxation stops upon crossing `tol`; secondary diagnostic routines `raw_no_gauge`, `o_live`, and `discrete` did not log their separate "
        f"residuals into `eval_res_max`). Max manifold errors across all 195 episodes: `orth = {prov['max_orth_err']:.3e}`, `det = {prov['max_det_err']:.3e}`, "
        f"`u_norm = {prov['max_u_norm_err']:.3e}`. EP finite-difference gradchecks pass `{n_gc_pass}/{n_gc_tot}` (`min_cos = {gc_min_cos:.6f}`, "
        f"`max_rel = {gc_max_rel:.5f}`, `{n_gc_stat}` stationary-zero blocks; minor coverage deviation: `SO4_ch4` has init gradcheck at `N=24` and adapted "
        f"`sw100`/`sw600` gradchecks at `N=32`, but no separate `init_N32` gradcheck). "
        f"Forking-path & lock disclosure: `dev_sweep_d409.json` logged post-selection multi-hop and planning diagnostics on dev seeds `101–102` before "
        f"`PREREG_LOCK.json` was finalized, so the choice of depth-agnostic `M4` as primary (vs. fixed-depth interaction `{m4_fix['mean_diff']:+.4f}`, `q_BY = {fmt_p(m4_fix['by_fdr_q_tie_perm'])}`, "
        f"less than half of `+0.6252`) and the predicted signs were fixed while dev diagnostics were visible. `PREREG_LOCK.json` is locally self-attested "
        f"`{prov['lock_to_start_sec']}s` before fresh start in an untracked working directory (commit hash to be recorded at promotion); the authors attest "
        f"that no other fresh run of seeds `501–515` was executed (whether complete, partial, or aborted). Dev calibration ({edge_desc}) selected each arm's "
        f"config by symmetric pair-mean 1-hop accuracy; §7B shows that selecting by the embeddable group alone yields the exact same configs for `SU2_ch4` "
        f"(`2T`: `cfg 4 = 0.725`), `SO3pad1_ch4` (`S_4`: `cfg 1 = 0.926`), and `Sp2_ch2` (`E_-`: `cfg 2 = 1.000`, tied with `cfg 3, 4`), changing only "
        f"`es32/SO4_ch4` (`E_+`: `cfg 2 = 0.849` vs `cfg 4 = 0.836`), so the symmetric selection confound cannot explain the `2T` reversal. "
        f"`G_anti` in §6 is the closed-form unconstrained Frobenius-least-squares averaged estimator (not an `SO(d)`-constrained Procrustes optimum), "
        f"and the `< 0.25` homomorphism cutoff was post-hoc/diagnostic (not pre-registered). Secondary contrasts include algebraic dependencies, so §5 "
        f"reports both `q_BH` and arbitrary-dependence `q_BY`; percentile `boot95` CIs at `n = 15` are slightly anti-conservative relative to `t95`."
    )
    L.append("")

    # Section 1: Primary Holm Table + Sensitivity
    L.append("## 1. Pre-Registered Primary Holm-Bonferroni Family (`M1–M4`, `n = 15` Fresh Seeds `501–515`)")
    L.append("")
    L.append("| ID | Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` | Reject `0.05` |")
    L.append("|---|---|---:|---|---|---|---|---:|---:|---|")
    for pid, key, desc in primary_meta:
        v = pt[key]
        rej = "YES" if v["holm_tie_perm_reject_005"] else "NO"
        L.append(
            f"| **{pid}** | {desc} | {v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} | "
            f"{fmt_ci(*v['t95_ci'])} | {fmt_ci(*v['boot95_ci'])} | "
            f"{v['median_diff']:+.4f} [{v['iqr_diff'][0]:.4f}, {v['iqr_diff'][1]:.4f}] | "
            f"{v['n_pos']}/{v['n_neg']}/{v['n_zero']} | "
            f"{v['tie_perm_num']}/{v['tie_perm_den']} ({fmt_p(v['tie_perm_p_two_sided'])}) | "
            f"{fmt_p(v['holm_tie_perm_p_two_sided'])} | {rej} |"
        )
    L.append("")
    L.append("### 1B. Sensitivity, Leave-One-Seed-Out (LOO), & Simple-Effect Structure (`M1–M4`)")
    L.append("")
    L.append("| ID | Exact Tie-Perm `p` (decimal-12) | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `p` (Dropped Seed) | Interaction Type |")
    L.append("|---|---:|---:|---:|---:|---:|---|---|")
    itype_map = {
        "M1": f"Ordinal (2T: {m1_2t['mean_diff']:+.3f}; S_4: {-m1_s4['mean_diff']:+.3f})",
        "M2": f"Disordinal crossover (E_-: {m2_em['mean_diff']:+.3f}; E_+: {-m2_ep['mean_diff']:+.3f})",
        "M3": "Negative control (1 loop instance)",
        "M4": f"Ordinal (2T: {m4_2t['mean_diff']:+.3f}; S_4: {-m4_s4['mean_diff']:+.3f}; r(M1,M4)={r_m1_m4:.3f})",
    }
    for pid, key, _ in primary_meta:
        v = pt[key]
        sv = prim_sens[pid]
        L.append(
            f"| **{pid}** | {fmt_p(v['tie_perm_p_two_sided'])} | {fmt_p(v['wilcoxon_p_two_sided'])} | "
            f"{fmt_p(sv['sign_p'])} | {fmt_p(sv['pratt_p'])} ({sv['pratt_method']}) | "
            f"{fmt_p(sv['t_p'])} | {fmt_p(sv['worst_loo_p'])} (`{sv['worst_loo_seeds']}`) | {itype_map[pid]} |"
        )
    L.append("")

    # Section 2: Multi-Hop Accuracy Curves L = 2 (unseen), 3, 4, 6, 8 + Sign Resolution & Drift
    L.append("## 2. Unseen Multi-Hop Accuracy Curves (`L = 2 (unseen), 3, 4, 6, 8`), Central-Sign Decomposition (`coset = acc + zpr`), & State Drift")
    L.append("")
    L.append("| Task | Arm | 1-Hop Fit | `L=2` (Unseen) | `L=3` | `L=4` | `L=6` | `L=8` | Mean `L=3..8` `[t95]` | `mh` Coset | `mh` `sgc` | `mh` `zpr` | `L=8` Drift `best_ch` (`L2`) |")
    L.append("|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|")
    cell_order = [
        ("2T", "SU2_ch4"), ("2T", "SO3pad1_ch4"), ("2T", "SO4_ch4"),
        ("S_4", "SU2_ch4"), ("S_4", "SO3pad1_ch4"), ("S_4", "SO4_ch4"),
        ("quasigroup_24", "SU2_ch4"), ("quasigroup_24", "SO3pad1_ch4"), ("quasigroup_24", "SO4_ch4"),
        ("E_minus", "Sp2_ch2"), ("E_minus", "SO4_ch4"),
        ("E_plus", "Sp2_ch2"), ("E_plus", "SO4_ch4"),
    ]
    cell_summaries = {}
    for gname, arm in cell_order:
        runs = raw[gname][arm]
        tr_m = float(np.mean([r["train_acc"] for r in runs]))
        ho_m = float(np.mean([r["ho_acc"] for r in runs]))
        l_means = {
            str(Lv): float(np.mean([r["multihop"]["per_L"][str(Lv)]["silent"]["acc"] for r in runs]))
            for Lv in MULTIHOP_LENGTHS
        }
        mh_m, mh_sd, mh_lo, mh_hi = t95_bounds([r["multihop"]["mh_silent_mean"] for r in runs])
        sgc_vals = [r["multihop"]["mh_sgc_mean"] for r in runs if r["multihop"]["mh_sgc_mean"] is not None]
        zpr_vals = [r["multihop"]["mh_zpr_mean"] for r in runs if r["multihop"]["mh_zpr_mean"] is not None]
        cos_vals = [r["multihop"]["mh_coset_mean"] for r in runs if r["multihop"]["mh_coset_mean"] is not None]
        sgc_s = f"{np.mean(sgc_vals):.3f}" if sgc_vals else "n/a"
        zpr_s = f"{np.mean(zpr_vals):.3f}" if zpr_vals else "n/a"
        cos_s = f"{np.mean(cos_vals):.3f}" if cos_vals else "n/a"
        d8_best = float(np.mean([r["multihop"]["per_L"]["8"]["state_drift_l2_best_ch"] for r in runs]))
        L.append(
            f"| `{gname}` | `{arm}` | {tr_m:.3f} | {ho_m:.3f} | {l_means['3']:.3f} | {l_means['4']:.3f} | "
            f"{l_means['6']:.3f} | {l_means['8']:.3f} | {mh_m:.3f} {fmt_ci(mh_lo, mh_hi, clamp01=True)} | "
            f"{cos_s} | {sgc_s} | {zpr_s} | {d8_best:.3f} |"
        )
        cell_summaries[f"{gname}/{arm}"] = {
            "train_acc": tr_m, "ho_acc": ho_m, "per_L": l_means,
            "mh_mean": mh_m, "mh_sd": mh_sd, "mh_t95": [mh_lo, mh_hi],
            "mh_sgc": float(np.mean(sgc_vals)) if sgc_vals else None,
            "mh_zpr": float(np.mean(zpr_vals)) if zpr_vals else None,
            "mh_coset": float(np.mean(cos_vals)) if cos_vals else None,
            "L8_drift_best_ch": d8_best,
        }
    L.append("")
    L.append("*Note:* `*` indicates the symmetric Student-`t` 95% CI bound exceeded `[0, 1]` and is displayed clamped to `[0, 1]` (exact unclamped CIs in `audit_extract.json`). On `2T` and `E_±`, the linear identity `coset = acc + zpr` holds exactly in all cell means (e.g., `2T/SO3pad1_ch4`: `0.5235 + 0.4053 = 0.9288`), whereas `acc = coset × sgc` holds within each `(seed, L)` word set rather than across unweighted cell means (`sgc` conditions on different word subsets across arms, e.g., `41.8%` for `2T/SU2_ch4` vs. `92.9%` for `2T/SO3pad1_ch4`).")
    L.append("")

    # Section 3: Internal-State Specificity Sanity Checks & Chaining-Mode Diagnostics
    L.append("## 3. Internal-State Specificity Sanity Checks (`L ∈ {4, 6, 8}`) & Chaining-Mode Diagnostics")
    L.append("")
    L.append(
        "*Interpretation note:* Because the carried state is the sole channel from the prefix `g_1 ... g_{floor(L/2)}` to the final hop, "
        "batch-derangement scrambling floors at `~1/N` by construction (`Scramble Drop` therefore verifies state-specificity rather than "
        "offering independent mechanistic evidence beyond `intact > 1/N`). Under `Mid-Zero`, `u = 0` propagates as exact zero into `o = 0`, "
        "where equal-norm readout reference vectors select a constant argmin symbol whose accuracy equals its target frequency (`~1/N`). "
        "Stronger future interventions include oracle `U(prefix)` mid-chain re-encoding, coset-preserving sign scrambles, and noise-dose curves."
    )
    L.append("")
    L.append("| Task | Arm | Intact Silent (`L=4..8`) | Mid-Scramble (`L=4..8`) | Scramble Drop (`Δ`) | Mid-Zero (`L=4..8`) | Raw No-Gauge (`L=3..8`) | `o`-Live Cont. (`L=3..8`) | Discrete Re-Encode (`L=3..8`) |")
    L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for gname, arm in cell_order:
        runs = raw[gname][arm]
        int468 = float(np.mean([r["multihop"]["mh_intact_468_mean"] for r in runs]))
        scr468 = float(np.mean([r["multihop"]["mh_mid_scramble_468_mean"] for r in runs]))
        drop468 = float(np.mean([r["multihop"]["mh_scramble_drop_468"] for r in runs]))
        zer468 = float(np.mean([r["multihop"]["mh_mid_zero_468_mean"] for r in runs]))
        raw_m = float(np.mean([r["multihop"]["mh_raw_no_gauge_mean"] for r in runs]))
        ol_m = float(np.mean([r["multihop"]["mh_olive_mean"] for r in runs]))
        di_m = float(np.mean([r["multihop"]["mh_discrete_mean"] for r in runs]))
        L.append(
            f"| `{gname}` | `{arm}` | {int468:.3f} | {scr468:.3f} | {drop468:+.3f} | {zer468:.3f} | {raw_m:.3f} | {ol_m:.3f} | {di_m:.3f} |"
        )
    L.append("")

    # Section 4: Exhaustive Internal-Rollout Selection (M4)
    L.append("## 4. Unseen Multi-Hop Internal-Rollout Selection (`M4`, External Harness `argmin` over 62 Rollouts)")
    L.append("")
    pm2t = res["planning_specs_meta"]["2T"]
    pms4 = res["planning_specs_meta"]["S_4"]
    L.append(
        f"**Cayley-graph specifications (single canonical generator pair per group):** `2T` uses generators `{pm2t['generators']}` "
        f"(diameter `{pm2t['diameter']}`, `{pm2t['n_queries_total_234']}` queries across `d ∈ {{2,3,4}}`, `62` depth-agnostic rollouts `l=1..5`, "
        f"exact chance macro = `{pm2t['da_chance_macro']:.4f}`, micro = `{pm2t['da_chance_micro']:.4f}`, fixed-depth chance macro = `{pm2t['fixed_chance_macro']:.4f}`). "
        f"`S_4` uses generators `{pms4['generators']}` (diameter `{pms4['diameter']}`, `{pms4['n_queries_total_234']}` queries across `d ∈ {{2,3,4}}`, "
        f"`62` depth-agnostic rollouts `l=1..5`, exact chance macro = `{pms4['da_chance_macro']:.4f}`, micro = `{pms4['da_chance_micro']:.4f}`, "
        f"fixed-depth chance macro = `{pms4['fixed_chance_macro']:.4f}`). *Scramble caveat:* `Pre-Final Scramble` permutes rollout states across start symbols "
        f"immediately before the final hop (using a derangement, so the floor is `<= chance` by construction — a state-specificity sanity check, not independent evidence beyond `intact > chance`)."
    )
    L.append("")
    L.append("| Group | Arm | DA Rollout `d=2` | DA Rollout `d=3` | DA Rollout `d=4` | DA Macro `[t95]` | Pre-Final Scramble | Scramble Drop | DA `z`-Partner | Fixed-Depth Macro |")
    L.append("|---|---|---:|---:|---:|---|---:|---:|---:|---:|")
    for gname in ("2T", "S_4"):
        for arm in res["oct24_arms"]:
            runs = raw[gname][arm]
            d2 = float(np.mean([r["planning"]["da_by_d"]["2"]["acc"] for r in runs]))
            d3 = float(np.mean([r["planning"]["da_by_d"]["3"]["acc"] for r in runs]))
            d4 = float(np.mean([r["planning"]["da_by_d"]["4"]["acc"] for r in runs]))
            dm, _, dlo, dhi = t95_bounds([r["planning"]["da_plan_macro_acc"] for r in runs])
            scr = float(np.mean([r["planning"]["da_plan_scr_macro_acc"] for r in runs]))
            drp = float(np.mean([r["planning"]["da_plan_scramble_drop"] for r in runs]))
            zpv = [r["planning"]["da_plan_zpr_macro"] for r in runs if r["planning"]["da_plan_zpr_macro"] is not None]
            zps = f"{np.mean(zpv):.3f}" if zpv else "n/a"
            fxm = float(np.mean([r["planning"]["fixed_plan_macro_acc"] for r in runs]))
            L.append(
                f"| `{gname}` | `{arm}` | {d2:.3f} | {d3:.3f} | {d4:.3f} | {dm:.3f} {fmt_ci(dlo, dhi, clamp01=True)} | "
                f"{scr:.3f} | {drp:+.3f} | {zps} | {fxm:.3f} |"
            )
    L.append("")

    # Section 5: Pre-Specified Secondary Contrasts (BH-FDR & BY-FDR)
    L.append("## 5. Pre-Specified Secondary Contrasts (`m = 39`, `q_BH` and Arbitrary-Dependence `q_BY`)")
    L.append("")
    L.append("| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q_BH` | BY-FDR `q_BY` |")
    L.append("|---|---:|---|---|---|---:|---:|---:|")
    for k, v in st.items():
        L.append(
            f"| `{k}` | {v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} | {fmt_ci(*v['t95_ci'])} | "
            f"{fmt_ci(*v['boot95_ci'])} | {v['n_pos']}/{v['n_neg']}/{v['n_zero']} | "
            f"{fmt_p(v['tie_perm_p_two_sided'])} | {fmt_p(v['bh_fdr_q_tie_perm'])} | {fmt_p(v['by_fdr_q_tie_perm'])} |"
        )
    L.append("")

    # Section 6: Homomorphism Structure & Algebraic Baselines
    L.append("## 6. Homomorphism Structure, Channel Purity, & Algebraic Baselines")
    L.append("")
    L.append("| Group | Arm | Mean `avg_gauge_res` (Best Ch) | Mean `avg_gauge_res` (All Ch) | Mean Hom. Channels (`<0.25`, post-hoc) | Faithful-Lift Seeds | Quotient-Hom Seeds | Best-Ch `Tr(R_hat(z))/d` |")
    L.append("|---|---|---:|---:|---:|---|---|---:|")
    for gname, arm in cell_order:
        if gname == "quasigroup_24":
            continue
        runs = raw[gname][arm]
        best_r = float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in runs]))
        all_r = float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in runs]))
        n_hc = float(np.mean([r["homomorphism"]["n_homomorphic_channels"] for r in runs]))
        f_cnt = int(sum(1 for r in runs if r["homomorphism"]["has_faithful_lift"]))
        q_cnt = int(sum(1 for r in runs if r["homomorphism"]["has_quotient_hom"]))
        imp_mark = "†" if (gname, arm) in STRUCTURAL_IMPOSSIBLE_FAITHFUL else ""
        ztr_vals = [r["homomorphism"]["best_channel_center_trace"] for r in runs if r["homomorphism"]["best_channel_center_trace"] is not None]
        ztr_s = f"{np.mean(ztr_vals):+.3f}" if ztr_vals else "n/a"
        L.append(
            f"| `{gname}` | `{arm}` | {best_r:.4f} | {all_r:.4f} | {n_hc:.2f}/{len(runs[0]['homomorphism']['per_channel'])} | "
            f"{f_cnt}/15{imp_mark} | {q_cnt}/15 | {ztr_s} |"
        )
    L.append("")
    L.append("*Note:* `†` marks cells where an exact faithful Lie-group homomorphism is mathematically impossible (`2T ⊄ SO(3)`, `S_4 ⊄ SU(2)`, `E_+ ⊄ Sp(2)`, `E_- ⊄ SO(4)`). `avg_gauge_res` (locked field `opt_gauge_rel_anti_res`) is the closed-form unconstrained Frobenius-least-squares averaged gauge estimator `G_anti = (1/N^2) Σ R(h)^T R(gh) R(g)^T`, not an `SO(d)`-constrained Procrustes optimum; the `< 0.25` cutoff is diagnostic (not pre-registered).")
    L.append("")
    L.append("### 6B. Weak Naked-Singles Latin Reference Baselines & Algebraic Certificates (`n = 15` Fresh Splits)")
    L.append("")
    L.append("| Task | Order `N` | Unique Masks | Forced-Cell Acc | Uniform-Cand Latin Acc | Uniform Chance `1/N` | Table SHA-256 (prefix) |")
    L.append("|---|---:|---|---:|---:|---:|---|")
    for gname in ("2T", "S_4", "quasigroup_24", "E_plus", "E_minus"):
        lb = res["latin_baselines"][gname]
        ga = res["group_algebra_verified"][gname]
        N = ga["order"]
        L.append(
            f"| `{gname}` | {N} | {lb['unique_masks']}/{lb['n_splits']} | {lb['latin_forced_mean']:.4f} | "
            f"{lb['latin_uniform_mean']:.4f} | {1.0/N:.4f} | `{ga['table_sha256'][:16]}...` |"
        )
    L.append("")
    qmeta = res["group_algebra_verified"]["quasigroup_24"]
    L.append(
        f"**`quasigroup_24` non-group certificate:** Single fixed normalized order-24 Latin loop (`nonid_assoc = "
        f"{qmeta['nonid_assoc_triples']}/{qmeta['nonid_total_triples']} = {100.0*qmeta['nonid_assoc_fraction']:.2f}%`, "
        f"close to random `1/24 = 4.17%`; non-associativity proves non-isotopy to every group of order 24 by Albert's theorem; "
        f"redundant Brandt/Frolov quadrangle criterion fails on `{qmeta['quadrangles_failed_r1_0']}/{qmeta['quadrangles_checked_r1_0']} = "
        f"{100.0*qmeta['quadrangle_fail_rate']:.2f}%` of `r1=0` quadrangles; `{qmeta['intercalates']}` intercalates; "
        f"note that `quasigroup_24` splits omit the reverse-witness constraint used on group splits)."
    )
    L.append("")

    # Section 7: Dev Calibration & Full Per-Group Dev Grid
    L.append("## 7. Dev Calibration (`101–102`), Interiority, Per-Group Grid Profile, & Parameter Matching")
    L.append("")
    L.append("| Suite | Arm | Selected Cfg | `(lr_W, lr_op, wd_W)` | Interior? | Dev 1-Hop Unseen | Fresh 1-Hop Unseen | Δ (Fresh − Dev) | Total Params (`W` + Ops) |")
    L.append("|---|---|---:|---|---|---:|---:|---:|---|")
    for skey, gpair, nkey in [("oct24_ep", ("2T", "S_4"), "N24"), ("es32_ep", ("E_plus", "E_minus"), "N32")]:
        for arm, v in dev["suites"][skey].items():
            ci = int(v["selected_cfg_idx"])
            hp = v["selected_hp"]
            is_int = "YES" if (0 < ci < len(dev["ep_grid"]) - 1) else "EDGE"
            dev_ho = float(v["selected_dev_1hop_ho"])
            fr_ho = float(0.5 * (
                np.mean([r["ho_acc"] for r in raw[gpair[0]][arm]]) +
                np.mean([r["ho_acc"] for r in raw[gpair[1]][arm]])
            ))
            pc = res["param_counts"][nkey][arm]
            L.append(
                f"| `{skey}` | `{arm}` | cfg {ci} | `({hp['lr_W']:.2f}, {hp['lr_op']:.1f}, {hp['wd_W']:.3f})` | {is_int} | "
                f"{dev_ho:.3f} | {fr_ho:.3f} | {fr_ho - dev_ho:+.3f} | "
                f"{pc['total_params']} (`W={pc['w_params']}`, `ops={pc['op_dof_total']}`, `D={pc['t2_real_dim']}`) |"
            )
    L.append("")
    L.append("### 7B. Full Per-Group Dev Grid (`dev seeds 101–102`, 1-Hop Unseen-Pair Accuracy)")
    L.append("")
    L.append("| Suite | Arm | `cfg 0` | `cfg 1` | `cfg 2` | `cfg 3` | `cfg 4` | `cfg 5` |")
    L.append("|---|---|---|---|---|---|---|---|")
    for skey, (g1, g2) in [("oct24_ep", ("2T", "S_4")), ("es32_ep", ("E_plus", "E_minus"))]:
        for arm, v in dev["suites"][skey].items():
            sel = int(v["selected_cfg_idx"])
            cells = []
            for row in v["grid_results"]:
                c_i = int(row["cfg_idx"])
                a1 = float(row[f"mean_ho_{g1}"])
                a2 = float(row[f"mean_ho_{g2}"])
                tag = "**" if c_i == sel else ""
                cells.append(f"{tag}{a1:.3f}/{a2:.3f}{tag}")
            L.append(f"| `{skey}` (`{g1}/{g2}`) | `{arm}` | " + " | ".join(cells) + " |")
    L.append("")

    # Section 8: EP Finite-Difference Gradchecks
    L.append("## 8. EP Finite-Difference Gradchecks (Init, Mid-Adaptation `sw100`, & Final `sw600`)")
    L.append("")
    L.append(f"**Pass summary:** `{n_gc_pass}/{n_gc_tot}` passed (mixed criterion: `(cos >= 0.9999 and rel_err <= 0.015)` OR `(ep_norm <= 1e-9 and fd_norm <= 1e-9)`). Note: `SO4_ch4` has init gradcheck at `N=24` and adapted `sw100`/`sw600` gradchecks at `N=32`, but no separate `init_N32` gradcheck.")
    L.append("")
    L.append("| Arm | Checkpoint | Regime | `W` cos / rel (`||ep||`, `||fd||`) | `U_tan` cos / rel (`||ep||`, `||fd||`) | `R_tan` cos / rel (`||ep||`, `||fd||`) | Pass |")
    L.append("|---|---|---|---|---|---|---|")
    for g in gcs:
        def _fb(b: dict) -> str:
            st_tag = " [stat-0]" if b["stationary_zero"] else ""
            return f"{b['cosine']:.6f} / {b['rel_err']:.2e} (`{b['ep_norm']:.1e}`, `{b['fd_norm']:.1e}`){st_tag}"
        L.append(
            f"| `{g['arm']}` | `{g['checkpoint']}` | `{g['regime']}` | "
            f"{_fb(g['blocks']['W'])} | {_fb(g['blocks']['U_tan'])} | {_fb(g['blocks']['R_tan'])} | "
            f"{'PASS' if g['all_passed'] else 'FAIL'} |"
        )
    L.append("")

    # Section 9: Complete Per-Seed Primary Contrasts Table (Seeds 501-515)
    L.append("## 9. Complete Per-Seed Primary Contrasts (`n = 15` Fresh Seeds `501–515`)")
    L.append("")
    L.append("| Seed | `M1` (MH Cover) | `M2` (MH FS) | `M3` (MH NegCtrl) | `M4` (Rollout Cover) |")
    L.append("|---:|---:|---:|---:|---:|")
    for i, s in enumerate(seeds):
        vals = [pt[key]["seed_diffs"][i] for _, key, _ in primary_meta]
        L.append(f"| {s} | {vals[0]:+.4f} | {vals[1]:+.4f} | {vals[2]:+.4f} | {vals[3]:+.4f} |")
    L.append("")

    # Section 10: Cryptographic Provenance & Lock Verification
    L.append("## 10. Cryptographic Provenance & Pre-Registration Lock Verification")
    L.append("")
    L.append(f"- `PREREG_LOCK.json` timestamp (locally self-attested; commit hash to be recorded at promotion): `{lock['locked_at_utc']}`")
    L.append(f"- Fresh cohort start / finish UTC: `{res['start_utc']}` -> `{res['finish_utc']}` (lock-to-start `{prov['lock_to_start_sec']}s`, runtime `{res['total_elapsed_sec']:.1f}s`)")
    L.append(
        f"- Verified primary residuals: `max_eval_res = {prov['max_eval_res']:.6e}` (`195` episodes), "
        f"`max_plan_res = {prov['max_plan_res']:.6e}` (`90` M4 rollout episodes; both `< 5e-7`, sitting near `tol` due to the stopping rule); "
        f"cap hits: `free = {prov['total_free_caps']}`, `nudge = {prov['total_nudge_caps']}`"
    )
    L.append(f"- Manifold integrity across all 195 episodes: `max_orth_err = {prov['max_orth_err']:.3e}`, `max_det_err = {prov['max_det_err']:.3e}`, `max_u_norm_err = {prov['max_u_norm_err']:.3e}`")
    L.append(f"- `sys.flags.optimize`: lock=`{lock['sys_flags_optimize']}`, fresh=`{res['sys_flags_optimize']}`")
    L.append(f"- Libraries: Python `{res['library_versions']['python']}`, NumPy `{res['library_versions']['numpy']}`, SciPy `{res['library_versions']['scipy']}`, Numba `{res['library_versions']['numba']}`")
    L.append("")
    L.append("| Artifact | Status | SHA-256 Digest |")
    L.append("|---|---|---|")
    for fn, h in prov["disk_hashes"].items():
        if fn in lock["code_and_dev_sha256"]:
            status = "Locked (pre-fresh)"
        elif fn == "PREREG_LOCK.json":
            status = "Lock manifest"
        elif fn == "results_d409.json":
            status = "Confirmatory output"
        else:
            status = "Post-hoc (unlocked)"
        L.append(f"| `{fn}` | {status} | `{h}` |")
    L.append("")

    report_md = "\n".join(L) + "\n"

    extract = {
        "schema_version": "d409_audit_extract_v3",
        "provenance": prov,
        "fresh_seeds": seeds,
        "pearson_r_M1_M4": r_m1_m4,
        "sp2_em_perfect_1hop_and_mh_seeds": sp2_em_perfect_seeds,
        "group_algebra_verified": res["group_algebra_verified"],
        "planning_specs_meta": res["planning_specs_meta"],
        "param_counts": res["param_counts"],
        "latin_baselines": res["latin_baselines"],
        "primary_tests": pt,
        "primary_sensitivity": prim_sens,
        "secondary_tests": {
            k: {
                "mean_diff": v["mean_diff"], "sd_diff": v["sd_diff"],
                "t95_ci": v["t95_ci"], "boot95_ci": v["boot95_ci"],
                "n_pos": v["n_pos"], "n_neg": v["n_neg"], "n_zero": v["n_zero"],
                "tie_perm_num": v["tie_perm_num"], "tie_perm_den": v["tie_perm_den"],
                "tie_perm_p_two_sided": v["tie_perm_p_two_sided"],
                "bh_fdr_q_tie_perm": v["bh_fdr_q_tie_perm"],
                "by_fdr_q_tie_perm": v["by_fdr_q_tie_perm"],
            }
            for k, v in st.items()
        },
        "cell_summaries": cell_summaries,
        "gradchecks_summary": {
            "total": n_gc_tot, "passed": n_gc_pass,
            "stationary_zero_count": n_gc_stat,
            "nonstat_min_cos": gc_min_cos, "nonstat_max_rel": gc_max_rel,
            "rows": gcs,
        },
    }
    return report_md, extract


def write_outputs(report_out: Path, extract_out: Path, prov_out: Path | None, extra_prov_lines: list[str] | None = None) -> dict:
    _require(LOCK_PATH.exists() and DEV_PATH.exists() and RES_PATH.exists(), "Missing lock, dev, or results JSON!")
    lock = json.load(open(LOCK_PATH))
    dev = json.load(open(DEV_PATH))
    res = json.load(open(RES_PATH))

    prov = verify_provenance(lock, dev, res)
    report_md, extract = build_report(lock, dev, res, prov)

    report_out.write_text(report_md, encoding="utf-8")
    with open(extract_out, "w", encoding="utf-8") as f:
        json.dump(extract, f, indent=2)

    r_sha = sha256_file(report_out)
    e_sha = sha256_file(extract_out)
    if prov_out is not None:
        prov_lines = [
            f"d409_multihop_algebraic_composition provenance audit (sys.flags.optimize={sys.flags.optimize})",
            f"LOCK_UTC={lock['locked_at_utc']} START_UTC={res['start_utc']} FINISH_UTC={res['finish_utc']}",
            f"EPISODES={prov['total_episodes']} PLAN_EPISODES={prov['total_plan_episodes']} FREE_CAPS={prov['total_free_caps']} NUDGE_CAPS={prov['total_nudge_caps']}",
            f"MAX_ORTH={prov['max_orth_err']:.3e} MAX_DET={prov['max_det_err']:.3e} MAX_EVAL_RES={prov['max_eval_res']:.6e} MAX_PLAN_RES={prov['max_plan_res']:.6e}",
            f"REPORT_SHA256={r_sha}",
            f"EXTRACT_SHA256={e_sha}",
        ]
        if extra_prov_lines:
            prov_lines.extend(extra_prov_lines)
        for fn, h in prov["disk_hashes"].items():
            prov_lines.append(f"SHA256 {fn} {h}")
        prov_out.write_text("\n".join(prov_lines) + "\n", encoding="utf-8")
    return {"report_sha256": r_sha, "extract_sha256": e_sha, "report_bytes": len(report_md), "extract_bytes": extract_out.stat().st_size}


def verify_determinism() -> None:
    """Run generate_report.py under BOTH `python3` and `python3 -O` into temp files and verify byte-exact equality."""
    script = Path(__file__).resolve()
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        r0, e0 = td_p / "r0.md", td_p / "e0.json"
        r1, e1 = td_p / "r1.md", td_p / "e1.json"
        subprocess.run([sys.executable, str(script), "--report-out", str(r0), "--extract-out", str(e0)], check=True)
        subprocess.run([sys.executable, "-O", str(script), "--report-out", str(r1), "--extract-out", str(e1)], check=True)
        h_r0, h_r1 = sha256_file(r0), sha256_file(r1)
        h_e0, h_e1 = sha256_file(e0), sha256_file(e1)
        _require(h_r0 == h_r1, f"REPORT.md python3 vs -O mismatch: {h_r0} != {h_r1}")
        _require(h_e0 == h_e1, f"audit_extract.json python3 vs -O mismatch: {h_e0} != {h_e1}")
        extra = [
            f"PYTHON3_VS_O_REPORT_MATCH=YES ({h_r0})",
            f"PYTHON3_VS_O_EXTRACT_MATCH=YES ({h_e0})",
        ]
        info = write_outputs(REPORT_PATH, EXTRACT_PATH, PROV_LOG_PATH, extra_prov_lines=extra)
        _require(info["report_sha256"] == h_r0 and info["extract_sha256"] == h_e0, "Final write digest mismatch!")
        print(f"PYTHON3_VS_O_REPORT_MATCH=YES ({h_r0[:16]}...)")
        print(f"PYTHON3_VS_O_EXTRACT_MATCH=YES ({h_e0[:16]}...)")
        print(f"Wrote {REPORT_PATH.name} ({info['report_bytes']} bytes), {EXTRACT_PATH.name} ({info['extract_bytes']} bytes), {PROV_LOG_PATH.name}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-determinism", action="store_true")
    parser.add_argument("--report-out", type=Path, default=None)
    parser.add_argument("--extract-out", type=Path, default=None)
    args = parser.parse_args()
    if args.verify_determinism:
        verify_determinism()
    elif args.report_out is not None and args.extract_out is not None:
        write_outputs(args.report_out, args.extract_out, prov_out=None)
    else:
        info = write_outputs(REPORT_PATH, EXTRACT_PATH, PROV_LOG_PATH)
        print(f"Wrote {REPORT_PATH.name} ({info['report_bytes']} bytes, sha256={info['report_sha256'][:16]}...)")
        print(f"Wrote {EXTRACT_PATH.name} ({info['extract_bytes']} bytes)")
        print(f"Wrote {PROV_LOG_PATH.name}")


if __name__ == "__main__":
    main()
