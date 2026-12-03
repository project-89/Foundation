"""
Comprehensive Unit, AST Purity, Wave-24 Lean Witness, Vault Invariance, & Statistical Test Suite
(`test_d451.py`) for Stage S11-v2 (`d451_wave24_thought_n2_archive_language_integration`).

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

from d451_body import (  # noqa: E402
    build_householder_so_d,
    d4_regular_rep,
    require,
    verify_s11v2_body_unit_checks,
)
from d451_probes import ExternalWorldOracle, _ENT_OFFSET, _REL_OFFSET, _OBJ_OFFSET  # noqa: E402
from d451_stats import (  # noqa: E402
    audit_contrast_nonredundancy,
    audit_pure_physics_ast,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    holm_bonferroni,
    run_disjointness_and_purity_audit,
)
from d451_vault import (  # noqa: E402
    fit_commuting_so_pair_alt_procrustes,
    make_commuting_power_pair,
    verify_haar_so48_payload_fiber_vault_invariance,
    verify_n2_hessians_spd,
    verify_so_det_plus_one,
)


def test_ast_and_body_purity() -> None:
    res = audit_pure_physics_ast()
    require(len(res["bare_assert_files"]) == 0, f"Bare asserts found: {res['bare_assert_files']}")
    require(len(res["violations"]) == 0, f"Forbidden imports/idents: {res['violations']}")
    require(len(res["d451_body_forbidden_hits"]) == 0, f"Forbidden body hits: {res['d451_body_forbidden_hits']}")
    require(len(res["d451_body_arm_regime_branch_hits"]) == 0, f"Arm/regime branches in body: {res['d451_body_arm_regime_branch_hits']}")
    require(all(v == 0 for v in res["d451_body_raw_text_counts"].values()), f"Raw forbidden text in body: {res['d451_body_raw_text_counts']}")
    require(res["clean"], f"AST purity check failed: {res}")


def test_wave24_body_and_spectral_unit_checks() -> None:
    uc = verify_s11v2_body_unit_checks(45101)
    require(uc["passed"], f"Body unit checks failed: {uc}")
    hess = verify_n2_hessians_spd(uc["n2_hessians_list"], min_eig_floor=0.5)
    require(hess["ok"], f"N2 Hessian SPD check failed: {hess}")
    vault = verify_haar_so48_payload_fiber_vault_invariance(45101)
    require(vault["ok"], f"Haar SO(48) vault check failed: {vault}")


def test_alt_procrustes_beats_skew_only_on_involution() -> None:
    rng = np.random.default_rng(45199)
    r_r, r_f, _ = d4_regular_rep(build_householder_so_d(48, rng))
    require(verify_so_det_plus_one(r_r)["ok"] and verify_so_det_plus_one(r_f)["ok"], "D4 SO(48) det != +1")
    r_ab_r, r_ab_f, meta = fit_commuting_so_pair_alt_procrustes(r_r, r_f, seed=45101)
    require(meta["commutator_fro"] < 1e-12, f"AltProcrustes comm too large: {meta['commutator_fro']}")
    require(meta["nonid_a_fro"] > 4.0 and meta["nonid_b_fro"] > 4.0, f"AltProcrustes too close to I: {meta}")
    require(
        meta["tr_align_alt_procrustes"] > meta["tr_align_skew_only"] + 1.0,
        f"AltProcrustes failed to beat skew-only on involutive R_f: {meta}",
    )
    r1, r3, pw_meta = make_commuting_power_pair(r_r)
    require(pw_meta["commutator_fro"] < 1e-12, f"PowerPair comm failed: {pw_meta}")
    require(verify_so_det_plus_one(r_ab_r)["ok"] and verify_so_det_plus_one(r_ab_f)["ok"], "AltProcrustes not SO(48)")
    require(verify_so_det_plus_one(r1)["ok"] and verify_so_det_plus_one(r3)["ok"], "PowerPair not SO(48)")


def test_external_world_oracle_strict_four_way_parsing() -> None:
    ep_miss = {"is_known": False, "e_true": 3, "r_true": 1, "pol_query": False}
    good_q = [0, 2, _ENT_OFFSET + 3, _REL_OFFSET + 1]  # what doesnt hoist-crane guards
    bad_pol = [0, 1, _ENT_OFFSET + 3, _REL_OFFSET + 1]
    bad_ent = [0, 2, _ENT_OFFSET + 2, _REL_OFFSET + 1]
    bad_syn = [2, 0, _ENT_OFFSET + 3, _REL_OFFSET + 1]
    r_good = ExternalWorldOracle.evaluate_episode(good_q, ep_miss)
    r_pol = ExternalWorldOracle.evaluate_episode(bad_pol, ep_miss)
    r_ent = ExternalWorldOracle.evaluate_episode(bad_ent, ep_miss)
    r_syn = ExternalWorldOracle.evaluate_episode(bad_syn, ep_miss)
    require(r_good["syntax_valid"] and r_good["task_success"], f"Valid Q rejected: {r_good}")
    require(r_pol["syntax_valid"] and (not r_pol["task_success"]), f"Wrong polarity accepted: {r_pol}")
    require(r_ent["syntax_valid"] and (not r_ent["task_success"]), f"Wrong entity accepted: {r_ent}")
    require((not r_syn["syntax_valid"]) and (not r_syn["task_success"]), f"Bad syntax accepted: {r_syn}")

    ep_known = {"is_known": True, "e_true": 2, "r_true": 0, "obj_true": 4, "same_pol_true": True}
    good_a = [3, _ENT_OFFSET + 2, _REL_OFFSET + 0, _OBJ_OFFSET + 4]
    bad_obj = [3, _ENT_OFFSET + 2, _REL_OFFSET + 0, _OBJ_OFFSET + 5]
    require(ExternalWorldOracle.evaluate_episode(good_a, ep_known)["task_success"], "Valid answer rejected")
    require(not ExternalWorldOracle.evaluate_episode(bad_obj, ep_known)["task_success"], "Wrong object accepted")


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
        {"S1": np.array([2.0, 4.0, 6.0, 8.0, 10.0])},  # rescaled copy -> |r| == 1.0!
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
        test_wave24_body_and_spectral_unit_checks,
        test_alt_procrustes_beats_skew_only_on_involution,
        test_external_world_oracle_strict_four_way_parsing,
        test_stats_exact_dp_wilcoxon_holm_bh_and_nonredundancy,
        test_seed_disjointness_and_live_setprofile,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} TESTS PASSED.")


if __name__ == "__main__":
    run_all_tests()
