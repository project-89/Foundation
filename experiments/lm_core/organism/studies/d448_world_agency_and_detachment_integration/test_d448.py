"""
Comprehensive Unit, AST Purity, Invariance, & Causality Test Suite (`test_d448.py`)
for Stage S12 (`d448_world_agency_and_detachment_integration`).

ZERO bare `assert`s (`_require` everywhere so `python3` and `python3 -O` execute identically!).
"""
from __future__ import annotations

import inspect
import math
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

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402

from d448_body import (  # noqa: E402
    Agency2Config,
    Agency2DriveParams,
    Agency2ThreeWayCore,
    S3CoreConfig,
    S3WorldCore,
    _require,
    build_abelian_z6_so12,
    build_s3_regular_so12,
    herfindahl_coherence,
    integrate_lohe_rk4,
    s3_commutes,
    s3_inv,
    s3_mul,
    settle_three_osc_lohe_rk4,
    settle_two_osc_lohe_rk4,
    three_osc_amp_quat_exact,
    two_osc_amp_quat_exact,
    unit_vec,
)
from d448_lang import (  # noqa: E402
    LeakyCoreLangCoupled,
    ReadOnlyLangInterface,
    check_4phase_clause_grammar,
    parse_utterance_for_ear_lang,
)
from d448_stats import (  # noqa: E402
    audit_pure_physics_ast,
    audit_seed_disjointness,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    holm_bonferroni,
    verify_rk4_lohe_and_group_unit_checks,
)
from d448_worlds import (  # noqa: E402
    D448Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    S3ConsequenceWorld,
    port_decode_channel,
)


def test_ast_and_body_purity() -> None:
    res = audit_pure_physics_ast(_PKG_DIR)
    _require(len(res["bare_assert_files"]) == 0, f"Bare asserts found: {res['bare_assert_files']}")
    _require(len(res["violations"]) == 0, f"Forbidden imports found: {res['violations']}")
    _require(len(res["d448_body_forbidden_hits"]) == 0, f"Forbidden body hits: {res['d448_body_forbidden_hits']}")
    _require(res["d448_body_argmax_text_count"] == 0, f"Raw argmax text in body: {res['d448_body_argmax_text_count']}")
    _require(res["clean"], f"AST purity failed: {res}")


def test_seed_disjointness() -> None:
    res = audit_seed_disjointness(DEV_SEEDS, FRESH_SEEDS)
    _require(res["clean"], f"Seed disjointness failed: {res}")


def test_rk4_lohe_analytic_and_dissipation() -> None:
    inv2 = 1.0 / math.sqrt(2.0)
    inv3 = 1.0 / math.sqrt(3.0)
    dt, steps = 0.02, 100
    tau = dt * steps

    # 2-way Speak/Wait boundary check
    r_wait = settle_two_osc_lohe_rk4(0.9, 0.2, gain=1.0, dt=dt, n_steps=steps)
    q_ex = two_osc_amp_quat_exact(inv2, inv2, 0.9, 0.2, tau)
    _require(float(np.linalg.norm(r_wait["q"] - q_ex)) < 1e-8, "2-osc RK4 mismatch vs twoOscAmpQuat")
    _require(r_wait["first_wins"], "2-osc higher drive failed to win")
    _require(r_wait["energy_final"] < r_wait["energy_init"], "2-osc energy failed to dissipate")

    r_spk = settle_two_osc_lohe_rk4(0.1, 0.8, gain=1.0, dt=dt, n_steps=steps)
    _require(not r_spk["first_wins"], "2-osc second drive failed to win")

    # 3-way {Learn, Replay, Skip} strict winner checks
    r_l = settle_three_osc_lohe_rk4(0.8, 0.3, 0.0, gain=1.0, dt=dt, n_steps=steps)
    q3_ex = three_osc_amp_quat_exact(inv3, inv3, inv3, 0.8, 0.3, 0.0, tau)
    _require(float(np.linalg.norm(r_l["q"] - q3_ex)) < 1e-8, "3-osc RK4 mismatch vs threeOscAmpQuat")
    _require(r_l["mode"] == "learn", f"Expected learn, got {r_l['mode']}")
    _require(r_l["energy_final"] < r_l["energy_init"], "3-osc energy failed to dissipate")

    r_r = settle_three_osc_lohe_rk4(0.2, 0.9, 0.0, gain=1.0, dt=dt, n_steps=steps)
    _require(r_r["mode"] == "replay", f"Expected replay, got {r_r['mode']}")

    r_s = settle_three_osc_lohe_rk4(-0.4, -0.3, 0.0, gain=1.0, dt=dt, n_steps=steps)
    _require(r_s["mode"] == "skip", f"Expected skip, got {r_s['mode']}")

    # General 6-osc and 8-osc sphere norm conservation
    a6 = integrate_lohe_rk4(np.full(6, 1.0 / math.sqrt(6.0)), np.array([2.0, 0.1, -0.5, 0.3, 0.0, -0.2]), dt=0.04, n_steps=80)
    _require(abs(float(np.linalg.norm(a6)) - 1.0) < 1e-10, "6-osc RK4 norm drift")
    _require(herfindahl_coherence(a6) > 0.95, f"6-osc failed to concentrate: H={herfindahl_coherence(a6)}")


def test_s3_vs_abelian_group_algebra() -> None:
    _require(s3_mul(1, 2) != s3_mul(2, 1), "S_3 generators must not commute")
    for g in range(6):
        _require(s3_mul(g, s3_inv(g)) == 0 and s3_mul(s3_inv(g), g) == 0, f"Inverse failed for {g}")
    n_comm = sum(1 for g in range(6) for d in range(6) if s3_commutes(g, d))
    _require(n_comm == 18, f"Expected 18 commuting pairs in S_3, got {n_comm}")
    uc = verify_rk4_lohe_and_group_unit_checks()
    _require(uc["rk4_check"]["passed"], f"RK4 unit check failed: {uc['rk4_check']}")
    _require(uc["group_check"]["passed"], f"Group unit check failed: {uc['group_check']}")
    _require(uc["core_sig_check"]["passed"], f"CoreSys sig check failed: {uc['core_sig_check']}")


def test_strict_unit_norm_and_causality() -> None:
    world = S3ConsequenceWorld(44801, salt=777, noise_sigma=0.22)
    eps = world.sample_episodes(44801, salt=778, n_episodes=6, n_ticks=6)
    for ep in eps:
        g = ep["g0"]
        for t in range(6):
            o = world.make_obs(g, ep["d_seq"][t], ep["eps_coset"][t], ep["eps_dist"][t])
            _require(abs(float(np.linalg.norm(o)) - 1.0) < 1e-12, "World observation not unit norm")
            g = s3_mul(1, s3_mul(g, ep["d_seq"][t]))
    # Verify non-commuting action order sensitivity: a1 = s_a, a2 = s_b gives different obs/state than reversed
    g_ab = s3_mul(1, s3_mul(2, 0))
    g_ba = s3_mul(2, s3_mul(1, 0))
    _require(g_ab != g_ba, "Order reversal failed to separate final states")


def test_lang_detachment_invariance_and_leaky_control() -> None:
    sig_params = list(inspect.signature(S3WorldCore.step_core).parameters.keys())
    _require(sig_params == ["self", "obs_vec"], f"CoreSys leaks extra params: {sig_params}")

    world = S3ConsequenceWorld(44801, salt=888, noise_sigma=0.20)
    eps = world.sample_episodes(44801, salt=889, n_episodes=8, n_ticks=6)
    L_s3, R_s3 = build_s3_regular_so12()
    core_att = S3WorldCore(L_s3, R_s3, world.coset_protos, world.dist_protos, cfg=S3CoreConfig())
    core_det = S3WorldCore(L_s3, R_s3, world.coset_protos, world.dist_protos, cfg=S3CoreConfig())
    lang = ReadOnlyLangInterface()
    lst = lang.init_lang()

    utts = []
    for ep in eps:
        core_att.reset()
        core_det.reset()
        ga = ep["g0"]
        gd = ep["g0"]
        for t in range(6):
            d_t = ep["d_seq"][t]
            oa = world.make_obs(ga, d_t, ep["eps_coset"][t], ep["eps_dist"][t])
            od = world.make_obs(gd, d_t, ep["eps_coset"][t], ep["eps_dist"][t])
            ra = core_att.step_core(oa)
            rd = core_det.step_core(od)
            lst, u, rcpt = lang.lang_step(core_att.snapshot_readonly(), lst)
            utts.append(u)
            _require(rcpt["grammar_ok"], f"Grammar failed on: {u}")
            _require(rcpt["max_ungrounded_prob"] == 0.0, f"PoE ungrounded prob nonzero: {rcpt}")
            _require(rcpt["poe_strict_veto_applied"], f"PoE veto vacuous: {rcpt}")
            _require(float(np.max(np.abs(core_att.core_state_vector() - core_det.core_state_vector()))) == 0.0, "Core drift!")
            aa = port_decode_channel(ra["amps"])
            ad = port_decode_channel(rd["amps"])
            _require(aa == ad, "Action mismatch between attached and detached!")
            ga = s3_mul(aa, s3_mul(ga, d_t))
            gd = s3_mul(ad, s3_mul(gd, d_t))
    _require(len(set(utts)) >= 12, f"Low utterance diversity in mini-test: {len(set(utts))}")

    # Verify LeakyCore round-trip EAR_lang parsing works on both interrogative and declarative clauses
    ok_g, mood_i = check_4phase_clause_grammar(["what", "will", "left-swap", "clear", "face-one", "under", "slip-bc", "?"])
    _require(ok_g and mood_i == "interrogative", "4-phase interrogative check failed")
    parsed_i = parse_utterance_for_ear_lang("what will left-swap clear face-one under slip-bc ?")
    _require(parsed_i is not None and parsed_i[1] == 1 and parsed_i[2] == 2, f"Interrogative parse failed: {parsed_i}")
    parsed_d = parse_utterance_for_ear_lang("cw-twist cancels slip-ab from cycle-fwd toward origin .")
    _require(parsed_d is not None and parsed_d[1] == 4 and parsed_d[2] == 1 and parsed_d[0][4] == 1.0, f"Declarative parse failed: {parsed_d}")


def test_agency2_hard_budget_conservation() -> None:
    cfg = Agency2Config(e_max=5.0, m_max=4, c_learn=1.0, c_replay=0.45)
    core = Agency2ThreeWayCore(cfg, Agency2DriveParams())
    rng = np.random.default_rng(12345)
    for t in range(25):
        x = unit_vec(rng.standard_normal(cfg.dim))
        y = np.zeros(cfg.n_classes, dtype=np.float64)
        y[t % cfg.n_classes] = 1.0
        core.apply_mode("learn" if t % 2 == 0 else "replay", x, y)
        _require(core.energy_used <= cfg.e_max + 1e-9, f"Energy budget exceeded: {core.energy_used} > {cfg.e_max}")
        _require(core.arch_count <= cfg.m_max, f"Archive slot cap exceeded: {core.arch_count} > {cfg.m_max}")


def test_stats_exact_dp_wilcoxon_holm_bh() -> None:
    uc = dp_wilcoxon_unit_check()
    _require(uc["verified"], "DP Wilcoxon unit check failed")
    hm = holm_bonferroni({"a": 0.001, "b": 0.02, "c": 0.03, "d": 0.50}, alpha=0.05)
    _require(hm["a"]["significant_at_0_05"] and not hm["d"]["significant_at_0_05"], f"Holm unexpected: {hm}")
    bh = benjamini_hochberg_directional(
        {"s1": 0.001, "s2": 0.01, "s3": 0.04, "s4": 0.60},
        {"s1": True, "s2": False, "s3": True, "s4": True},
        q=0.05,
    )
    _require(bh["s1"]["confirmed_directional"] and bh["s2"]["significant_reversal"], f"BH unexpected: {bh}")


def run_all_tests() -> None:
    tests = [
        test_ast_and_body_purity,
        test_seed_disjointness,
        test_rk4_lohe_analytic_and_dissipation,
        test_s3_vs_abelian_group_algebra,
        test_strict_unit_norm_and_causality,
        test_lang_detachment_invariance_and_leaky_control,
        test_agency2_hard_budget_conservation,
        test_stats_exact_dp_wilcoxon_holm_bh,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} TESTS PASSED.")


if __name__ == "__main__":
    run_all_tests()
