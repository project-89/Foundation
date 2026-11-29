"""
Read-Only Post-Hoc Audit Diagnostics for Stage 2B (`d415_active_questioning_curiosity`),
strictly addressing Opus 5.5 Round-1 findings (C1, M1-M10, m1-m12) WITHOUT modifying any
locked execution file or `results_d415.json`:
  1. C1 (Fixed-c_probe exploratory rescoring on all 20 fresh seeds from `results_d415.json`).
  2. M5 & m11 (All-channel faithfulness & gauge-fixed `z_trace_mean` across all 20 fresh seeds).
  3. M7 (Exact oracle-ID vs. oracle-plan counterfactual apportionment of AQ3 across all 20 seeds).
  4. M1, M2, M3, M4 (Read-only seed-701 diagnostics: untrained sw=0 & R-shuffled negative controls,
     held-in vs. held-out Part A eps/Q/ID stratification, and stressed isotropic noise eta=2.0..3.5
     comparing Curiosity vs. Random-among-Q>0).
  5. M9 (Extended dev-only lower-LR ray cfg -2 and cfg -1 for SO4_ch4 on dev seeds 101-102 ONLY).
  6. M10 & Opus Read-Only Checks 1-5 (SHA-256 hashes, bare-assert grep, fresh-seed non-exposure grep,
     exact Lean file hashes + .olean presence + theorem signature grep, NaN/Inf scan of results_d415.json).
"""
from __future__ import annotations

import ast
import hashlib
import json
import math
import os
import re
import sys
import time
from pathlib import Path

STUDY_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = STUDY_ROOT.parents[4]
os.environ["NUMBA_CACHE_DIR"] = str(STUDY_ROOT / ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
sys.path.insert(0, str(STUDY_ROOT))

import numpy as np  # noqa: E402

from d415_engine import (  # noqa: E402
    EVAL_TOL,
    ActiveQuestioningOscillatorBody,
    vec_normalize,
)
from d415_tasks import (  # noqa: E402
    PART_A_NOISE_ETA,
    _require,
    make_e_minus_table,
    make_e_plus_table,
    make_part_a_episodes,
    make_part_b_polarity_episodes,
    make_task_split,
)
from run_d415 import exact_dp_wilcoxon_p, summarize_paired_contrast  # noqa: E402


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def scan_finite(obj, path: str = "root") -> tuple[int, list[str]]:
    bad: list[str] = []
    cnt = 0

    def _walk(x, p: str) -> None:
        nonlocal cnt
        if isinstance(x, dict):
            for k, v in x.items():
                _walk(v, f"{p}.{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                _walk(v, f"{p}[{i}]")
        elif isinstance(x, float):
            cnt += 1
            if not math.isfinite(x):
                bad.append(f"{p}={x}")

    _walk(obj, path)
    return cnt, bad


def main() -> None:
    t0 = time.time()
    res = json.loads((STUDY_ROOT / "results_d415.json").read_text(encoding="utf-8"))
    lock = json.loads((STUDY_ROOT / "PREREG_LOCK.json").read_text(encoding="utf-8"))
    seeds = res["fresh_seeds"]
    raw = res["raw_runs"]

    # -------------------------------------------------------------------------
    # 0. NaN / Inf scan of entire results_d415.json (closes m6)
    # -------------------------------------------------------------------------
    n_floats, bad_floats = scan_finite(res)
    _require(len(bad_floats) == 0, f"Non-finite floats found in results_d415.json: {bad_floats[:5]}")

    # -------------------------------------------------------------------------
    # 1. C1 Exploratory Fixed-c_probe Rescoring on all 20 Fresh Seeds
    #    (R=1.0, c_probe=0.60 FIXED; L_high=3.0 vs L_low=0.0 => q=0.5 null is EXACTLY 0.000!)
    # -------------------------------------------------------------------------
    fixed_cp = 0.60
    R_fix = 1.0
    L_hi, L_lo = 3.0, 0.0
    fixed_c_diffs_inter = []
    fixed_c_diffs_hi = []
    fixed_c_diffs_lo = []
    for r in raw["E_minus__Sp2_ch2"]:
        pa_hi = r["part_a"]["high_penalty"]
        cur = pa_hi["Curiosity_Probe"]
        bld = pa_hi["Blind_Act"]
        # Recompute payoffs at fixed c_probe=0.60 using exact stored hit_true_rate & hit_toxin_rate
        v_cur_hi = R_fix * cur["hit_true_rate"] - L_hi * cur["hit_toxin_rate"] - fixed_cp
        v_bld_hi = R_fix * bld["hit_true_rate"] - L_hi * bld["hit_toxin_rate"]
        v_cur_lo = R_fix * cur["hit_true_rate"] - L_lo * cur["hit_toxin_rate"] - fixed_cp
        v_bld_lo = R_fix * bld["hit_true_rate"] - L_lo * bld["hit_toxin_rate"]
        d_hi = v_cur_hi - v_bld_hi
        d_lo = v_cur_lo - v_bld_lo
        fixed_c_diffs_hi.append(d_hi)
        fixed_c_diffs_lo.append(d_lo)
        fixed_c_diffs_inter.append(d_hi - d_lo)

    c1_fixed_c = {
        "regime_spec": {"R": R_fix, "c_probe_fixed": fixed_cp, "L_high": L_hi, "L_low": L_lo, "uninformed_q05_null": 0.0},
        "high_cur_minus_blind": summarize_paired_contrast(fixed_c_diffs_hi, seeds),
        "low_cur_minus_blind": summarize_paired_contrast(fixed_c_diffs_lo, seeds),
        "interaction_fixed_c": summarize_paired_contrast(fixed_c_diffs_inter, seeds),
    }

    # -------------------------------------------------------------------------
    # 2. M5 & m11: All-Channel Faithfulness & Gauge-Fixed z_trace_mean/min
    # -------------------------------------------------------------------------
    m5_cells = {}
    for ck in ("E_minus__Sp2_ch2", "E_minus__SO4_ch4", "E_plus__SO4_ch4", "E_plus__Sp2_ch2"):
        runs = raw[ck]
        n_ch = len(runs[0]["homomorphism"]["per_channel"])
        any_f = 0
        all_f = 0
        ch_counts = []
        z_means_gf = []
        z_mins_gf = []
        partial_seeds = []
        for r in runs:
            pcs = r["homomorphism"]["per_channel"]
            nf = sum(1 for ch in pcs if ch["is_faithful_lift"])
            ch_counts.append(nf)
            if nf >= 1:
                any_f += 1
            if nf == n_ch:
                all_f += 1
            if 0 < nf < n_ch:
                partial_seeds.append({
                    "seed": int(r["seed"]),
                    "n_faithful_ch": int(nf),
                    "n_ch": int(n_ch),
                    "per_ch_center_trace": [round(float(ch["center_trace"]), 4) for ch in pcs],
                    "part_b_Q_anticomm": round(float(r["part_b"]["Q_mean_anticomm"]), 4),
                })
            z_means_gf.append(float(np.mean([ch["center_trace"] for ch in pcs])))
            z_mins_gf.append(float(np.min([ch["center_trace"] for ch in pcs])))
        m5_cells[ck] = {
            "n_ch": int(n_ch),
            "any_ch_faithful_seeds": int(any_f),
            "all_ch_faithful_seeds": int(all_f),
            "mean_faithful_channels": float(np.mean(ch_counts)),
            "gauge_fixed_z_trace_mean": float(np.mean(z_means_gf)),
            "gauge_fixed_z_trace_min": float(np.mean(z_mins_gf)),
            "partial_lift_seeds": partial_seeds,
        }

    # -------------------------------------------------------------------------
    # 3. M7: Counterfactual Oracle-ID vs. Oracle-Plan Decomposition of AQ3 (20 seeds)
    # -------------------------------------------------------------------------
    R_b, L_b, cp_b = 1.0, 3.0, 0.40
    oracle_plan_diffs = []   # Actual polarity-ID accuracy q, Oracle planning (p=1)
    oracle_id_diffs = []     # Oracle polarity-ID (q=1), Actual planning p
    actual_aq3_diffs = []
    interaction_resids = []
    for i in range(len(seeds)):
        r_sp2 = raw["E_minus__Sp2_ch2"][i]["part_b"]
        r_so4 = raw["E_minus__SO4_ch4"][i]["part_b"]
        q_sp2, p_sp2 = r_sp2["polarity_id_acc_curiosity"], r_sp2["plan_acc_mean"]
        q_so4, p_so4 = r_so4["polarity_id_acc_curiosity"], r_so4["plan_acc_mean"]
        # Under oracle planning (p=1): hit_true = q, hit_toxin = 1-q => V = q*R - (1-q)*L - c = (R+L)*q - L - c
        v_oplan_sp2 = (R_b + L_b) * q_sp2 - L_b - cp_b
        v_oplan_so4 = (R_b + L_b) * q_so4 - L_b - cp_b
        # Under oracle ID (q=1): hit_true = p, hit_toxin ~ 0 (miss=1-p) => V = p*R - c
        v_oid_sp2 = R_b * p_sp2 - cp_b
        v_oid_so4 = R_b * p_so4 - cp_b
        d_oplan = v_oplan_sp2 - v_oplan_so4
        d_oid = v_oid_sp2 - v_oid_so4
        d_act = r_sp2["Curiosity_Probe"]["mean_viability"] - r_so4["Curiosity_Probe"]["mean_viability"]
        oracle_plan_diffs.append(d_oplan)
        oracle_id_diffs.append(d_oid)
        actual_aq3_diffs.append(d_act)
        interaction_resids.append(d_act - d_oplan - d_oid)

    m7_decomp = {
        "actual_AQ3_mean": float(np.mean(actual_aq3_diffs)),
        "oracle_plan_pure_ID_gap": summarize_paired_contrast(oracle_plan_diffs, seeds),
        "oracle_ID_pure_plan_gap": summarize_paired_contrast(oracle_id_diffs, seeds),
        "coupling_residual_mean": float(np.mean(interaction_resids)),
    }

    # -------------------------------------------------------------------------
    # 4. M1, M2, M3, M4: Read-Only Seed-701 Diagnostics (Zero edits to results!)
    # -------------------------------------------------------------------------
    em_T, _ = make_e_minus_table()
    sp701 = make_task_split(em_T, "E_minus", 701)
    eps_a701 = make_part_a_episodes(em_T, "E_minus", 701)
    eps_b701 = make_part_b_polarity_episodes(em_T, "E_minus", 701)
    hp_sp2 = lock["selected_hyperparams"]["Sp2_ch2"]

    # 4a. Untrained (sw=0) Sp2_ch2 negative control
    m_untr = ActiveQuestioningOscillatorBody("Sp2_ch2", 32, seed=701, tau=float(hp_sp2["tau"]))
    ra_untr = m_untr.eval_part_a_curiosity(eps_a701, em_T, seed=701)
    rb_untr = m_untr.eval_part_b_polarity(eps_b701, em_T, seed=701)

    # 4b. Trained Sp2_ch2 seed 701 (exact re-instantiation)
    tr = sp701["train_pairs"]
    y_tr = em_T[tr[:, 0], tr[:, 1]]
    m_tr = ActiveQuestioningOscillatorBody("Sp2_ch2", 32, seed=701, tau=float(hp_sp2["tau"]))
    for _ in range(int(hp_sp2["n_sweeps"])):
        m_tr.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=float(hp_sp2["lr_u"]), lr_r=float(hp_sp2["lr_r"]))

    # 4c. R-shuffled negative control (trained U, randomly permuted R across the 32 symbols!)
    m_shuf = ActiveQuestioningOscillatorBody("Sp2_ch2", 32, seed=701, tau=float(hp_sp2["tau"]))
    m_shuf.U = m_tr.U.copy()
    rng_sh = np.random.default_rng(2026112801)
    m_shuf.R = m_tr.R[rng_sh.permutation(32)].copy()
    ra_shuf = m_shuf.eval_part_a_curiosity(eps_a701, em_T, seed=701)
    rb_shuf = m_shuf.eval_part_b_polarity(eps_b701, em_T, seed=701)

    # 4d. Held-in vs. Held-out stratification of Part A 1-hop eps, Q, and ID on trained seed 701 (M4)
    u_hat = m_tr.u_unit_sphere()
    R_all = m_tr.materialize_R_real()
    pred_1hop = np.einsum("gcij,xcj->xgci", R_all, u_hat).reshape(32, 32, 16)
    true_1hop = u_hat[em_T].reshape(32, 32, 16)
    eps_mat = np.linalg.norm(pred_1hop - true_1hop, axis=-1)
    mask_ho = sp701["mask"]
    eps_heldin_mean = float(np.mean(eps_mat[~mask_ho]))
    eps_heldout_mean = float(np.mean(eps_mat[mask_ho]))
    eps_heldout_max = float(np.max(eps_mat[mask_ho]))

    # Stratify Part A episodes by whether the true chosen (x0, op_true[a*]) pair is held-out vs held-in!
    E = int(eps_a701["n_episodes"])
    ux = u_hat[eps_a701["x0"]]
    p1 = np.einsum("ekcij,ecj->ekci", R_all[eps_a701["op_1"]], ux).reshape(E, 6, 16)
    p2 = np.einsum("ekcij,ecj->ekci", R_all[eps_a701["op_2"]], ux).reshape(E, 6, 16)
    Q_mat = np.sum((p1 - p2) ** 2, axis=-1)
    a_cur = np.argmax(Q_mat, axis=-1)
    ep_i = np.arange(E)
    op_true_chosen = np.where(eps_a701["true_hyp"] == 0, eps_a701["op_1"][ep_i, a_cur], eps_a701["op_2"][ep_i, a_cur])
    is_unseen_pair = mask_ho[eps_a701["x0"], op_true_chosen]
    y_true_chosen = np.where(eps_a701["true_hyp"] == 0, eps_a701["y_1"][ep_i, a_cur], eps_a701["y_2"][ep_i, a_cur])
    obs_85 = u_hat[y_true_chosen].reshape(E, 16) + PART_A_NOISE_ETA * eps_a701["noise_dirs"]
    d1_c = np.sum((obs_85 - p1[ep_i, a_cur]) ** 2, axis=-1)
    d2_c = np.sum((obs_85 - p2[ep_i, a_cur]) ** 2, axis=-1)
    id_ok_85 = (np.where(d1_c < d2_c, 0, 1) == eps_a701["true_hyp"])

    # 4e. M2 & M3 Stressed Isotropic Noise Sweep: Curiosity (max-Q) vs. Random-among-Q>0 (Coset vs Anti)!
    idx_coset = np.argmax(eps_a701["probe_kind"] == 1, axis=-1)
    idx_anti = np.argmax(eps_a701["probe_kind"] == 2, axis=-1)
    rng_m2 = np.random.default_rng(2026112802)
    a_rand_qpos = np.where(rng_m2.integers(0, 2, size=E) == 0, idx_coset, idx_anti)
    stress_rows = []
    for eta_s in (0.85, 1.50, 2.00, 2.50, 3.00, 3.50):
        def _id_at(a_sel):
            yt = np.where(eps_a701["true_hyp"] == 0, eps_a701["y_1"][ep_i, a_sel], eps_a701["y_2"][ep_i, a_sel])
            ob = u_hat[yt].reshape(E, 16) + float(eta_s) * eps_a701["noise_dirs"]
            d1 = np.sum((ob - p1[ep_i, a_sel]) ** 2, axis=-1)
            d2 = np.sum((ob - p2[ep_i, a_sel]) ** 2, axis=-1)
            return float(np.mean(np.where(d1 < d2, 0, 1) == eps_a701["true_hyp"]))
        stress_rows.append({
            "eta_isotropic": eta_s,
            "id_curiosity_maxQ": _id_at(a_cur),
            "id_random_among_Qpos": _id_at(a_rand_qpos),
            "id_coset_only": _id_at(idx_coset),
        })

    # Also compute held-in vs held-out eps_1hop for E_- / SO4_ch4 seed 701
    hp_so4 = lock["selected_hyperparams"]["SO4_ch4"]
    m_so4 = ActiveQuestioningOscillatorBody("SO4_ch4", 32, seed=701, tau=float(hp_so4["tau"]))
    for _ in range(int(hp_so4["n_sweeps"])):
        m_so4.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=float(hp_so4["lr_u"]), lr_r=float(hp_so4["lr_r"]))
    uh_s = m_so4.u_unit_sphere()
    Rs = m_so4.materialize_R_real()
    eps_so4 = np.linalg.norm(
        np.einsum("gcij,xcj->xgci", Rs, uh_s).reshape(32, 32, 16) - uh_s[em_T].reshape(32, 32, 16), axis=-1
    )

    # -------------------------------------------------------------------------
    # 5. M9: Dev-Only Extended Lower-LR Ray for SO4_ch4 (dev seeds 101-102 ONLY!)
    # -------------------------------------------------------------------------
    ep_T, _ = make_e_plus_table()
    so4_low_ray = []
    for cid, lr_u, lr_r in [(-2, 1.2, 3.3), (-1, 2.2, 6.0)]:
        pg = {}
        for gname, T_g in (("E_minus", em_T), ("E_plus", ep_T)):
            accs = []
            for ds in (101, 102):
                sp_d = make_task_split(T_g, gname, ds)
                tr_d, ho_d = sp_d["train_pairs"], sp_d["heldout_pairs"]
                yt_d, yh_d = T_g[tr_d[:, 0], tr_d[:, 1]], T_g[ho_d[:, 0], ho_d[:, 1]]
                md = ActiveQuestioningOscillatorBody("SO4_ch4", 32, seed=ds, tau=2.0)
                for _ in range(550):
                    md.adapt_step(tr_d[:, 0], tr_d[:, 1], yt_d, lr_u=lr_u, lr_r=lr_r)
                accs.append(float(np.mean(md.predict(ho_d[:, 0], ho_d[:, 1]) == yh_d)))
            pg[gname] = float(np.mean(accs))
        so4_low_ray.append({
            "cfg_id": cid, "lr_u": lr_u, "lr_r": lr_r,
            "E_minus_unseen": pg["E_minus"], "E_plus_unseen": pg["E_plus"],
            "mean_unseen": 0.5 * (pg["E_minus"] + pg["E_plus"]),
        })

    # -------------------------------------------------------------------------
    # 6. M10 & Opus Read-Only Checks 1-5 (Lean hashes/theorems + assert/seed greps)
    # -------------------------------------------------------------------------
    lean_dir = REPO_ROOT / "Foundation" / "Rung0_Substrate"
    olean_dir = REPO_ROOT / ".lake" / "build" / "lib" / "lean" / "Foundation" / "Rung0_Substrate"
    lean_files_info = {}
    cited_theorems = {
        "ActiveQuestioningAgency.lean": [
            "questionDiv", "uninformative_probe_zero_div", "single_question_identifies_under_noise",
            "max_divergence_maximizes_margin", "wait_beats_act_iff", "saturated_confidence_acts_immediately",
        ],
        "ActiveQuestioningHorizon.lean": [
            "quotient_zero_polarity_questionDiv", "extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv",
            "spinor_maximal_polarity_questionDiv", "extraspecial32Minus_so8_maximal_polarity_questionDiv",
            "multihop_question_identifies_with_approx_transport", "multihop_question_horizon_sharp", "classifyHyp",
        ],
        "SpinorPolarityDoubleCover.lean": [
            "spinor_nonabelian_commutator_antipodal", "extraspecial32Minus_so4_polarity_blind",
            "extraspecial32Minus_spinor_so8_realizes_polarity",
        ],
    }
    for lf, thms in cited_theorems.items():
        lp = lean_dir / lf
        op = olean_dir / lf.replace(".lean", ".olean")
        txt = lp.read_text(encoding="utf-8") if lp.exists() else ""
        found = {t: bool(re.search(rf"\b(theorem|def|noncomputable def|lemma)\s+{re.escape(t)}\b", txt)) for t in thms}
        has_sorry = bool(re.search(r"\bsorry\b", txt))
        has_axiom = bool(re.search(r"^\s*axiom\b", txt, flags=re.MULTILINE))
        lean_files_info[lf] = {
            "exists": lp.exists(),
            "sha256": sha256_file(lp) if lp.exists() else None,
            "olean_exists": op.exists(),
            "olean_mtime_ge_lean": bool(op.exists() and lp.exists() and op.stat().st_mtime >= lp.stat().st_mtime),
            "no_sorry": not has_sorry,
            "no_custom_axiom": not has_axiom,
            "cited_decls_found": found,
            "all_cited_found": all(found.values()),
        }

    # Check bare asserts and fresh-seed mentions in dev files
    bare_asserts = {}
    for pyf in sorted(STUDY_ROOT.glob("*.py")):
        tree = ast.parse(pyf.read_text(encoding="utf-8"), filename=str(pyf))
        bare_asserts[pyf.name] = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert)]
    fresh_seed_mentions = {}
    for fn in ("proto_dev_d415.py", "dev_sweep_d415.py"):
        txt = (STUDY_ROOT / fn).read_text(encoding="utf-8")
        hits = []
        for lno, line in enumerate(txt.splitlines(), 1):
            if re.search(r"\b7(0[1-9]|1[0-9]|20)\b", line):
                hits.append(f"L{lno}: {line.strip()}")
        fresh_seed_mentions[fn] = hits

    out = {
        "runtime_sec": round(time.time() - t0, 2),
        "nan_inf_scan": {"total_floats_scanned": n_floats, "non_finite_count": len(bad_floats)},
        "C1_fixed_c_probe_exploratory": c1_fixed_c,
        "M5_all_channel_faithfulness": m5_cells,
        "M7_AQ3_oracle_decomposition": m7_decomp,
        "M1_seed701_negative_controls": {
            "untrained_sw0": {
                "part_a_AQ1_high": ra_untr["high_penalty"]["cur_minus_blind"],
                "part_a_AQ2_high": ra_untr["high_penalty"]["cur_minus_rand"],
                "part_a_AQ4_spurious_interaction": ra_untr["phase_boundary_interaction"],
                "part_a_id_cur": ra_untr["id_acc_curiosity"],
                "part_a_plan": ra_untr["plan_acc_mean"],
                "part_b_polID_cur": rb_untr["polarity_id_acc_curiosity"],
                "part_b_viab_cur": rb_untr["Curiosity_Probe"]["mean_viability"],
            },
            "R_shuffled": {
                "part_a_AQ1_high": ra_shuf["high_penalty"]["cur_minus_blind"],
                "part_a_AQ2_high": ra_shuf["high_penalty"]["cur_minus_rand"],
                "part_a_AQ4_spurious_interaction": ra_shuf["phase_boundary_interaction"],
                "part_a_id_cur": ra_shuf["id_acc_curiosity"],
                "part_a_plan": ra_shuf["plan_acc_mean"],
                "part_b_polID_cur": rb_shuf["polarity_id_acc_curiosity"],
                "part_b_viab_cur": rb_shuf["Curiosity_Probe"]["mean_viability"],
            },
        },
        "M4_seed701_heldin_vs_heldout": {
            "E_minus_Sp2": {
                "eps_heldin_mean": eps_heldin_mean,
                "eps_heldout_mean": eps_heldout_mean,
                "eps_heldout_max": eps_heldout_max,
                "part_a_n_heldin": int(np.sum(~is_unseen_pair)),
                "part_a_n_heldout": int(np.sum(is_unseen_pair)),
                "part_a_id_heldin": float(np.mean(id_ok_85[~is_unseen_pair])),
                "part_a_id_heldout": float(np.mean(id_ok_85[is_unseen_pair])),
                "part_a_Q_heldin": float(np.mean(Q_mat[ep_i, a_cur][~is_unseen_pair])),
                "part_a_Q_heldout": float(np.mean(Q_mat[ep_i, a_cur][is_unseen_pair])),
            },
            "E_minus_SO4": {
                "eps_heldin_mean": float(np.mean(eps_so4[~mask_ho])),
                "eps_heldout_mean": float(np.mean(eps_so4[mask_ho])),
            },
        },
        "M2_M3_seed701_stressed_isotropic_noise": stress_rows,
        "M9_dev_only_SO4_lower_ray": so4_low_ray,
        "M10_lean_verification": lean_files_info,
        "readonly_checks": {
            "bare_asserts_by_file": bare_asserts,
            "fresh_seed_mentions_in_dev_files": fresh_seed_mentions,
        },
    }
    out_p = STUDY_ROOT / "reviews" / "r1_audit_diagnostics.json"
    out_p.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Saved {out_p} in {out['runtime_sec']}s.")
    print("NaN/Inf scan:", out["nan_inf_scan"])
    print("C1 fixed-c (0.60) interaction:", round(c1_fixed_c["interaction_fixed_c"]["mean_diff"], 4), "signs:", c1_fixed_c["interaction_fixed_c"]["n_pos"], "/", c1_fixed_c["interaction_fixed_c"]["n_neg"])
    print("M1 untrained sw=0 AQ1/AQ2/AQ4:", out["M1_seed701_negative_controls"]["untrained_sw0"]["part_a_AQ1_high"], out["M1_seed701_negative_controls"]["untrained_sw0"]["part_a_AQ2_high"], out["M1_seed701_negative_controls"]["untrained_sw0"]["part_a_AQ4_spurious_interaction"])
    print("M1 R-shuffled AQ1/AQ2/AQ4:", out["M1_seed701_negative_controls"]["R_shuffled"]["part_a_AQ1_high"], out["M1_seed701_negative_controls"]["R_shuffled"]["part_a_AQ2_high"], out["M1_seed701_negative_controls"]["R_shuffled"]["part_a_AQ4_spurious_interaction"])
    print("M5 E_-/Sp2 all-ch faithful:", m5_cells["E_minus__Sp2_ch2"]["all_ch_faithful_seeds"], "/20; partials:", m5_cells["E_minus__Sp2_ch2"]["partial_lift_seeds"])
    print("M7 AQ3 decomp: actual=", round(m7_decomp["actual_AQ3_mean"], 4), "oracle_plan(pure_ID)=", round(m7_decomp["oracle_plan_pure_ID_gap"]["mean_diff"], 4), "oracle_ID(pure_plan)=", round(m7_decomp["oracle_ID_pure_plan_gap"]["mean_diff"], 4))
    print("M9 SO4 lower dev ray:", so4_low_ray)
    print("M10 Lean all found & olean built:", {k: (v["all_cited_found"], v["olean_exists"], v["no_sorry"], v["no_custom_axiom"]) for k, v in lean_files_info.items()})


if __name__ == "__main__":
    main()
