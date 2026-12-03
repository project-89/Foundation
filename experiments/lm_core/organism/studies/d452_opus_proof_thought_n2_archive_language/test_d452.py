"""
Comprehensive Unit, AST Purity, RK4 Stability, Live Haar SO(48) Vault, Causality Proofs,
Independent Oracle, & Statistical Test Suite (`test_d452.py`) for Stage S11-v3
(`d452_opus_proof_thought_n2_archive_language`).

ZERO bare assertions (`require` everywhere so `python3` and `python3 -O` execute identically!).
"""
from __future__ import annotations

import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402

from d452_body import (  # noqa: E402
    S11V3BodyConfig,
    build_householder_so_d,
    build_so3_block_lie_pair,
    exp_so_pure_physics,
    require,
    verify_s11v3_body_unit_checks,
)
from d452_probes import (  # noqa: E402
    D452Config,
    ExternalWorldOracle,
    _V_ANS,
    _V_ATAG,
    _V_AUX,
    _V_ENT,
    _V_OBJ,
    _V_QTAG,
    _V_REL,
    _V_WH,
    default_hyperparams_doc,
    evaluate_single_seed,
)
from d452_stats import (  # noqa: E402
    audit_contrast_nonredundancy,
    audit_pure_physics_ast,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    holm_bonferroni,
    run_disjointness_and_purity_audit,
)
from d452_vault import (  # noqa: E402
    fit_commuting_lie_generators_alt_procrustes,
    verify_haar_so48_payload_fiber_vault_invariance,
    verify_n2_hessians_spd,
    verify_so_det_plus_one,
)


def test_ast_and_body_purity() -> None:
    res = audit_pure_physics_ast()
    require(len(res["bare_assert_files"]) == 0, f"Bare asserts found: {res['bare_assert_files']}")
    require(len(res["violations"]) == 0, f"Forbidden imports/idents: {res['violations']}")
    require(len(res["d452_body_forbidden_hits"]) == 0, f"Forbidden body hits: {res['d452_body_forbidden_hits']}")
    require(len(res["d452_body_arm_regime_branch_hits"]) == 0, f"Arm/regime branches in body: {res['d452_body_arm_regime_branch_hits']}")
    require(all(v == 0 for v in res["d452_body_raw_text_counts"].values()), f"Raw forbidden text in body: {res['d452_body_raw_text_counts']}")
    require(res["clean"], f"AST purity check failed: {res}")


def test_body_rk4_stability_500_contraction_and_lie_algebra() -> None:
    uc = verify_s11v3_body_unit_checks(45201)
    require(uc["passed"], f"Body unit checks failed: {uc}")
    require(uc["rk4_max_amp_factor"] < 0.85, f"RK4 unstable: {uc['rk4_max_amp_factor']}")
    require(uc["n_contract_500"] == 500 and uc["max_contract_dist_500"] < 1e-3, f"500-perturbation check failed: {uc}")
    hess = verify_n2_hessians_spd(uc["n2_hessians_list"], min_eig_floor=0.5)
    require(hess["ok"], f"N2 Hessian SPD check failed: {hess}")
    vault = verify_haar_so48_payload_fiber_vault_invariance(45201)
    require(vault["ok"], f"Haar SO(48) vault check failed: {vault}")

    rng = np.random.default_rng(45299)
    om_a, om_b = build_so3_block_lie_pair(build_householder_so_d(48, rng))
    ra = exp_so_pure_physics(om_a, alpha=0.95)
    rb = exp_so_pure_physics(om_b, alpha=-1.20)
    require(verify_so_det_plus_one(ra)["ok"] and verify_so_det_plus_one(rb)["ok"], "SO(48) exp det != +1")
    ka, kb, meta = fit_commuting_lie_generators_alt_procrustes(om_a, om_b, seed=45201)
    require(meta["lie_commutator_fro"] < 1e-12, f"Commuting Lie generators failed: {meta}")
    require(verify_so_det_plus_one(exp_so_pure_physics(ka, 0.8))["ok"] and verify_so_det_plus_one(exp_so_pure_physics(kb, 0.8))["ok"], "Cartan exp not SO(48)")


def test_independent_external_world_oracle_5token_and_register() -> None:
    ep_miss = {"is_known": False, "e_true": 3, "r_true": 1, "pol_query": False, "ctx_reg": 2}
    good_q = [_V_WH + 2, _V_AUX + 3 * 1 + 2, _V_ENT + 3 * 3 + 2, _V_REL + 3 * 1 + 2, _V_QTAG + 2]
    bad_reg_q = [_V_WH + 0, _V_AUX + 3 * 1 + 2, _V_ENT + 3 * 3 + 2, _V_REL + 3 * 1 + 2, _V_QTAG + 2]
    bad_syn_q = [_V_AUX + 3 * 1 + 2, _V_WH + 2, _V_ENT + 3 * 3 + 2, _V_REL + 3 * 1 + 2, _V_QTAG + 2]
    r_good = ExternalWorldOracle.evaluate_episode(good_q, ep_miss)
    r_reg = ExternalWorldOracle.evaluate_episode(bad_reg_q, ep_miss)
    r_syn = ExternalWorldOracle.evaluate_episode(bad_syn_q, ep_miss)
    require(r_good["syntax_valid"] and r_good["reg_ok"] and r_good["task_success"], f"Valid Q rejected: {r_good}")
    require(r_reg["syntax_valid"] and (not r_reg["reg_ok"]) and (not r_reg["task_success"]), f"Wrong register accepted: {r_reg}")
    require((not r_syn["syntax_valid"]) and (not r_syn["task_success"]), f"Bad syntax accepted: {r_syn}")

    ep_known = {"is_known": True, "e_true": 2, "r_true": 0, "obj_true": 4, "same_pol_true": True, "ctx_reg": 1}
    good_a = [_V_ANS + 1, _V_ENT + 3 * 2 + 1, _V_REL + 1, _V_OBJ + 3 * 4 + 1, _V_ATAG + 1]
    bad_reg_a = [_V_ANS + 0, _V_ENT + 3 * 2 + 0, _V_REL + 0, _V_OBJ + 3 * 4 + 0, _V_ATAG + 0]
    require(ExternalWorldOracle.evaluate_episode(good_a, ep_known)["task_success"], "Valid answer rejected")
    require(not ExternalWorldOracle.evaluate_episode(bad_reg_a, ep_known)["task_success"], "Wrong register answer accepted")


def test_w4_pbase_and_dfa_live_causality_proofs() -> None:
    row = evaluate_single_seed(45201, default_hyperparams_doc(), D452Config(), run_unit_checks=True)
    cuc = row["body_unit_checks"]["w4_causality_unit_checks"]
    require(cuc["pbase_causally_necessary"], f"p_base random noise drop < 0.25: {cuc}")
    require(cuc["dfa_causally_necessary"], f"DFA removal drop < 0.25: {cuc}")
    require(cuc["non_one_hot_support_ok"], f"PoE support < 3: {cuc}")
    require(cuc["zero_w_sanity_ok"], f"W:=0 sanity failed: {cuc}")
    rec = row["W24_3_TransitiveSleepArchive"]["live_haar_vault_receipt"]
    require(rec["ok"] and rec["haar_nonid_fro"] > 8.0, f"Live in-loop Haar vault failed: {rec}")


def test_stats_exact_dp_wilcoxon_holm_bh_and_nonredundancy() -> None:
    uc = dp_wilcoxon_unit_check()
    require(uc["verified"], "DP Wilcoxon unit check failed")
    hm = holm_bonferroni({"a": 0.001, "b": 0.02, "c": 0.03, "d": 0.50}, alpha=0.05)
    require(hm["a"]["significant_at_0_05"] and not hm["d"]["significant_at_0_05"], f"Holm unexpected: {hm}")
    bh = benjamini_hochberg_directional(
        {"s1": 0.001, "s2": 0.01, "s3": 0.04, "s4": 0.60},
        {"s1": True, "s2": False, "s3": True, "s4": True},
        q=0.05,
    )
    require(bh["s1"]["confirmed_directional"] and bh["s2"]["significant_reversal"], f"BH unexpected: {bh}")
    nr = audit_contrast_nonredundancy(
        {"P1": np.array([1.0, 2.0, 3.0, 4.0, 5.0])},
        {"S1": np.array([2.0, 4.0, 6.0, 8.0, 10.0])},
        r_threshold=0.80,
    )
    require(not nr["ok"] and nr["max_abs_primary_secondary_r"] > 0.99, f"Rescaled copy escaped audit: {nr}")


def test_seed_disjointness_and_live_setprofile() -> None:
    audit = run_disjointness_and_purity_audit()
    require(audit["clean"], f"Seed disjointness failed: {audit}")
    require(audit["pure_physics_ast_audit"]["clean"], f"AST audit failed: {audit['pure_physics_ast_audit']}")
    require(
        audit["live_runtime_evaluate_seed"]["zero_scipy_ml_autograd_pickle_confirmed"],
        f"Live sys.setprofile failed: {audit['live_runtime_evaluate_seed']}",
    )


def run_all_tests() -> None:
    tests = [
        test_ast_and_body_purity,
        test_body_rk4_stability_500_contraction_and_lie_algebra,
        test_independent_external_world_oracle_5token_and_register,
        test_w4_pbase_and_dfa_live_causality_proofs,
        test_stats_exact_dp_wilcoxon_holm_bh_and_nonredundancy,
        test_seed_disjointness_and_live_setprofile,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} TESTS PASSED.")


if __name__ == "__main__":
    run_all_tests()
