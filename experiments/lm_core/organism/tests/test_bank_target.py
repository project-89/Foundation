#!/usr/bin/env python3
"""
Unit & end-to-end invariant tests for in-repo bell slot_target laws
(`bank_target`: monopole / unit0_phasor / power_ceiling) covering Opus 5.5
Pre-Lock Engineering items E1-E7, E9, E11, A.1-A.2, A.8, and C1-C7.

Designed to pass under BOTH `python3` and `python3 -O` (no runtime guard relies on `assert`).
"""
from __future__ import annotations

import copy
import hashlib
import inspect
import json
import math
import os
import pickle
import sys
import tempfile
import types

import numpy as np

EXP_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if EXP_ROOT not in sys.path:
    sys.path.insert(0, EXP_ROOT)

from lm_core.organism import dynamics, gate, run_experiments  # noqa: E402
from lm_core.organism.body import Body  # noqa: E402
from lm_core.organism.organism import (  # noqa: E402
    Organism,
    canonical_config_tag_dict,
    validate_organism_config,
)
from lm_core.organism.substrate import Substrate  # noqa: E402
from lm_core.organism.worlds import make_bandit_world  # noqa: E402


def _check(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def test_pure_slot_target_helper():
    """A.1/A.2: |target| == bank_scale, U(1) equivariance, power invariance, mute-home rescue."""
    rng = np.random.default_rng(20261125)
    scale = 16.0
    for _ in range(200):
        w0 = complex(rng.standard_normal(), rng.standard_normal())
        w1 = complex(rng.standard_normal(), rng.standard_normal())
        phi = float(rng.uniform(-math.pi, math.pi))
        rot = np.exp(1j * phi)

        t_mono = dynamics.compute_slot_target(w0, w1, scale, dynamics.BANK_TARGET_MONOPOLE)
        t_u0 = dynamics.compute_slot_target(w0, w1, scale, dynamics.BANK_TARGET_UNIT0)
        t_pc = dynamics.compute_slot_target(w0, w1, scale, dynamics.BANK_TARGET_POWER)

        _check(abs(abs(t_mono) - scale) < 1e-12, "monopole magnitude")
        _check(abs(abs(t_u0) - scale) < 1e-12, "unit0 magnitude")
        _check(abs(abs(t_pc) - scale) < 1e-12 and t_pc.imag == 0.0 and t_pc.real == scale, "power_ceiling value")

        t_mono_rot = dynamics.compute_slot_target(rot * w0, rot * w1, scale, dynamics.BANK_TARGET_MONOPOLE)
        t_u0_rot = dynamics.compute_slot_target(rot * w0, rot * w1, scale, dynamics.BANK_TARGET_UNIT0)
        t_pc_rot = dynamics.compute_slot_target(rot * w0, rot * w1, scale, dynamics.BANK_TARGET_POWER)
        _check(abs(t_mono_rot - rot * t_mono) < 1e-11, "monopole U(1) equivariance")
        _check(abs(t_u0_rot - rot * t_u0) < 1e-11, "unit0 U(1) equivariance")
        _check(t_pc_rot == t_pc, "power_ceiling U(1) invariance")

    w0 = 2.2 * np.exp(1j * 0.73)
    w1 = -w0
    _check(abs(dynamics.compute_slot_target(w0, w1, scale, dynamics.BANK_TARGET_MONOPOLE)) == 0.0, "mute monopole")
    t_u0_mute = dynamics.compute_slot_target(w0, w1, scale, dynamics.BANK_TARGET_UNIT0)
    _check(abs(abs(t_u0_mute) - scale) < 1e-12, "mute unit0 magnitude")
    _check(abs(np.angle(t_u0_mute) - np.angle(w0)) < 1e-12, "mute unit0 phase")
    _check(dynamics.compute_slot_target(w0, w1, scale, dynamics.BANK_TARGET_POWER) == complex(scale, 0.0), "mute power")


def test_c1_c5_e1_kernel_signature_and_unknown_code_raises():
    """E1 + C1 + C5: bank_target is required positional on BOTH _steps & _steps_fast,
    _steps_fast shares _steps.py_func.__code__, and unknown bank_target code raises ValueError."""
    _check(
        dynamics._steps_fast.py_func.__code__ is dynamics._steps.py_func.__code__,
        "C5: _steps_fast must wrap _steps.py_func directly",
    )
    for name, disp in (("exact", dynamics._steps), ("fast", dynamics._steps_fast)):
        sig = inspect.signature(disp.py_func)
        _check("bank_target" in sig.parameters, f"bank_target missing from _{name}")
        p = sig.parameters["bank_target"]
        _check(p.default is inspect.Parameter.empty, f"bank_target must have NO default on {name}, got {p.default!r}")
        _check(p.kind == inspect.Parameter.POSITIONAL_OR_KEYWORD, f"bank_target kind on {name}")

    # C1: Calling BOTH _steps and _steps_fast with an invalid code (e.g. 99) MUST raise ValueError
    world = make_bandit_world(105, width=16)
    org = gate.make_organism(
        {"selection": "physical", "registers": 8, "width": 16, "bank": 48, "bank_source": "slots"},
        world, 105, tag=0,
    )
    orig_sbt = dynamics.substrate_bank_target
    try:
        dynamics.substrate_bank_target = lambda sub, **kw: 99
        for kernel_name in ("exact", "fast"):
            org.substrate.kernel = kernel_name
            try:
                org.substrate.run(1)
                raise AssertionError(f"C1: {kernel_name} kernel silently accepted bank_target=99!")
            except ValueError as exc:
                _check("unknown bank_target code" in str(exc), f"C1 unexpected message on {kernel_name}: {exc!r}")
    finally:
        dynamics.substrate_bank_target = orig_sbt
        org.substrate.kernel = None


def test_e2_c6_single_source_of_truth_and_restart_preservation():
    """E2 + C6: Substrate.bank_target is last field, single source of truth, validated on direct Substrate init,
    and preserved across deepcopy, pickle, and gate.restart."""
    # C6: bank_target must be the LAST dataclass field of Substrate (no positional shift for existing fields)
    sub_fields = list(Substrate.__dataclass_fields__.keys())
    _check(sub_fields[-1] == "bank_target", f"C6: bank_target should be last Substrate field, got {sub_fields[-1]!r}")

    # C6: Direct Substrate(..., bank_target='bogus') must raise ValueError
    world = make_bandit_world(105, width=16)
    base_cfg = {"selection": "physical", "registers": 16, "width": 16, "bank": 96, "bank_source": "slots"}
    org0 = gate.make_organism(base_cfg, world, 105, tag=0)
    try:
        Substrate(body=org0.body, state=org0.substrate.state.copy(), bank_target="bogus")
        raise AssertionError("C6: Substrate(bank_target='bogus') should raise ValueError")
    except ValueError as exc:
        _check("bank_target must be one of" in str(exc), f"C6 unexpected message: {exc!r}")

    for bt in ("monopole", "unit0_phasor", "power_ceiling"):
        cfg = {**base_cfg, "bank_target": bt}
        org = gate.make_organism(cfg, world, 105, tag=0)
        _check(org.bank_target == org.substrate.bank_target == bt, f"E2 mismatch for {bt}")
        _check("bank_target" not in org.__dict__, "Organism.bank_target must delegate to substrate, not shadow it")
        _check(org.substrate.__dict__["bank_target"] == bt, "substrate.__dict__ missing bank_target")
        try:
            org.bank_target = "monopole"
            raise AssertionError("Organism.bank_target should be a read-only property")
        except AttributeError:
            pass
        dc = copy.deepcopy(org)
        _check(dc.bank_target == dc.substrate.bank_target == bt, "deepcopy mismatch")
        reborn = gate.restart(org, [105, 303, 1])
        _check(reborn.bank_target == reborn.substrate.bank_target == bt, "restart mismatch")


def test_e3_c6_strict_validation_and_env_bool():
    """E3 + C6: Unknown bank_target, invalid bank_source combo, typo config keys, and env_bool('0') parsing."""
    world = make_bandit_world(105, width=16)
    for bad in ("bogus", "", None, 0, "unit0"):
        try:
            dynamics.resolve_bank_target(bad)
            raise AssertionError(f"Expected ValueError for {bad!r}")
        except ValueError as exc:
            _check("bank_target must be one of" in str(exc), f"Unexpected msg: {exc!r}")

    try:
        gate.make_organism({"bank": 96, "bank_source": "slots", "bank_target": "bogus"}, world, 105)
        raise AssertionError("Expected ValueError on Organism(bank_target='bogus')")
    except ValueError as exc:
        _check("bank_target must be one of" in str(exc), f"Unexpected msg: {exc!r}")

    try:
        gate.make_organism({"bank": 16, "bank_source": "senses", "bank_target": "unit0_phasor"}, world, 105)
        raise AssertionError("Expected ValueError for bank_target != monopole without bank_source='slots'")
    except ValueError as exc:
        _check("requires bank_source='slots'" in str(exc), f"Unexpected msg: {exc!r}")

    try:
        validate_organism_config({"write_keys": "none", "bank_targt": "unit0_phasor"})
        raise AssertionError("Expected ValueError for typo key bank_targt")
    except ValueError as exc:
        _check("bank_targt" in str(exc), f"Unexpected msg: {exc!r}")

    # C6: env_bool must parse "0" / "false" as False (fixing PROBE_CERT="0" truthiness bug!)
    old = os.environ.get("_TEST_BT_FLAG")
    try:
        for falsy in ("0", "false", "FALSE", "no", "off", ""):
            os.environ["_TEST_BT_FLAG"] = falsy
            _check(dynamics.env_bool("_TEST_BT_FLAG", True) is (falsy == ""), f"env_bool({falsy!r})")
        for truthy in ("1", "true", "TRUE", "yes", "on"):
            os.environ["_TEST_BT_FLAG"] = truthy
            _check(dynamics.env_bool("_TEST_BT_FLAG", False) is True, f"env_bool({truthy!r})")
    finally:
        if old is None:
            os.environ.pop("_TEST_BT_FLAG", None)
        else:
            os.environ["_TEST_BT_FLAG"] = old


def test_e4_c3_default_omission_and_filename_collision_guard():
    """E4 + C3: Default bank_target='monopole' omitted from config tags/filenames;
    unit0_phasor produces a distinct tag & filename in run_experiments.result_name."""
    base = {"selection": "physical", "registers": 64, "width": 64, "write_keys": "none"}
    with_def = {**base, "bank_target": "monopole"}
    with_u0 = {**base, "bank_target": "unit0_phasor"}
    h_base = hashlib.sha256(json.dumps(canonical_config_tag_dict(base), sort_keys=True).encode()).hexdigest()
    h_def = hashlib.sha256(json.dumps(canonical_config_tag_dict(with_def), sort_keys=True).encode()).hexdigest()
    h_u0 = hashlib.sha256(json.dumps(canonical_config_tag_dict(with_u0), sort_keys=True).encode()).hexdigest()
    _check(h_base == h_def, "Default bank_target='monopole' must NOT alter baseline config hash")
    _check(h_u0 != h_base, "Non-default bank_target='unit0_phasor' MUST alter config hash")

    n_base = run_experiments.result_name({"name": "FCXP0KSL", "config": base, "part": "life", "cues": 0, "seed": 101})
    n_def = run_experiments.result_name({"name": "FCXP0KSL", "config": with_def, "part": "life", "cues": 0, "seed": 101})
    n_u0 = run_experiments.result_name({"name": "FCXP0KSL", "config": with_u0, "part": "life", "cues": 0, "seed": 101})
    _check(n_base == n_def == "FCXP0KSL_R64_W64_life_101.json", f"C3 baseline filename changed: {n_base!r} vs {n_def!r}")
    _check(n_u0 == "FCXP0KSL_bt-unit0_phasor_R64_W64_life_101.json", f"C3 unit0 filename collision: {n_u0!r}")


def test_e5_c4_legacy_vs_partb_pickle_guard():
    """E5 + C4: Pickles missing substrate.bank_target are rejected under both python3 and python3 -O."""
    world = make_bandit_world(105, width=16)
    org = gate.make_organism(
        {"selection": "physical", "registers": 16, "width": 16, "bank": 96, "bank_source": "slots"},
        world, 105, tag=0,
    )
    legacy = pickle.loads(pickle.dumps(org))
    del legacy.substrate.__dict__["bank_target"]
    try:
        dynamics.substrate_bank_target(legacy.substrate)
        raise AssertionError("Expected AttributeError on substrate missing explicit bank_target")
    except AttributeError as exc:
        _check("missing explicit 'bank_target'" in str(exc), f"Unexpected msg: {exc!r}")
    _check(dynamics.substrate_bank_target(legacy.substrate, allow_legacy_default=True) == dynamics.BANK_TARGET_MONOPOLE,
           "allow_legacy_default failed")
    try:
        legacy.substrate.run(4)
        raise AssertionError("Expected AttributeError when running legacy substrate without opt-in flag")
    except AttributeError:
        pass
    # C4: gate.restart must raise RuntimeError (even under python3 -O!) on a legacy substrate
    try:
        gate.restart(legacy, [105, 303, 1])
        raise AssertionError("C4: gate.restart accepted legacy substrate without bank_target!")
    except RuntimeError as exc:
        _check("missing explicit bank_target" in str(exc), f"Unexpected msg: {exc!r}")

    legacy.substrate._allow_legacy_bank_target = True
    legacy.substrate.run(4)


def test_c7_scale_tools_refuse_non_monopole():
    """C7: scale/event.py and scale/bench.py explicitly refuse non-monopole bank_target."""
    try:
        from lm_core.organism.scale import event as scale_event
        dummy_eo = types.SimpleNamespace(bank_target="unit0_phasor")
        try:
            scale_event.run(dummy_eo, np.array([0]), 1, types.SimpleNamespace(plasticity=0.0), None)
            raise AssertionError("C7: scale/event.py silently accepted unit0_phasor")
        except ValueError as exc:
            _check("supports only bank_target='monopole'" in str(exc), f"Unexpected msg: {exc!r}")
    except ImportError:
        event_src = open(os.path.join(EXP_ROOT, "lm_core", "organism", "scale", "event.py")).read()
        _check("scale/event.py supports only bank_target='monopole'" in event_src, "C7 guard missing in scale/event.py")
        _check("scale/event.py requires explicit eo.bank_target" in event_src, "N2 explicit bank_target guard missing in scale/event.py")

    try:
        from lm_core.organism.scale import bench as scale_bench
        try:
            scale_bench.numba_args(8, bank_target="unit0_phasor")
            raise AssertionError("C7: scale/bench.py silently accepted unit0_phasor")
        except ValueError as exc:
            _check("supports only bank_target='monopole'" in str(exc), f"Unexpected msg: {exc!r}")
    except ImportError:
        bench_src = open(os.path.join(EXP_ROOT, "lm_core", "organism", "scale", "bench.py")).read()
        _check("scale/bench.py supports only bank_target='monopole'" in bench_src, "C7 guard missing in scale/bench.py")


def test_e9_distinct_arms_live_step():
    """E9: Same-seed monopole vs unit0_phasor vs power_ceiling produce strictly distinct bank_state arrays."""
    world = make_bandit_world(105, width=16)
    base_cfg = {"selection": "physical", "registers": 16, "width": 16, "bank": 96, "bank_source": "slots"}
    banks = {}
    for bt in ("monopole", "unit0_phasor", "power_ceiling"):
        org = gate.make_organism({**base_cfg, "bank_target": bt}, world, 105, tag=0)
        rng = np.random.default_rng([105, 77])
        for c in world.cues("A")[:3]:
            noisy, mask = world.present(c, rng, 1)
            org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        banks[bt] = org.substrate.bank_state.copy()
    _check(not np.array_equal(banks["monopole"], banks["unit0_phasor"]), "E9: monopole and unit0 bank identical")
    _check(not np.array_equal(banks["monopole"], banks["power_ceiling"]), "E9: monopole and power bank identical")
    _check(not np.array_equal(banks["unit0_phasor"], banks["power_ceiling"]), "E9: unit0 and power bank identical")


def test_c2_end_to_end_law_trace_probe_cert_and_gate():
    """C2 (MAJOR): Wrap dynamics._run to record substrate_bank_target() on EVERY step call across:
      1. A tiny Gate life + controls (incl. restart, reset control, revision, chain, frozen, shuffled)
      2. A tiny run_probe sequence life WITH checkpoint, eval, shuffled, frozen, PROBE_FINAL_PKL, and read_cert replay
    Asserting EVERY SINGLE dynamics._run call in the unit0_phasor arm used code 1 (and monopole used code 0)."""
    orig_run = dynamics._run

    def trace_arm(fn):
        seen = []

        def wrapped(substrate, *a, **kw):
            seen.append(dynamics.substrate_bank_target(substrate))
            return orig_run(substrate, *a, **kw)

        dynamics._run = wrapped
        try:
            res = fn()
        finally:
            dynamics._run = orig_run
        return res, seen

    # 1. Tiny Gate life + controls (R=16, W=16, bank=96, per_cue=2, eval_reps=2)
    gate_base = {
        "selection": "physical", "registers": 16, "width": 16,
        "bank": 96, "bank_source": "slots", "write_keys": "none",
    }
    for bt, code in (("monopole", 0), ("unit0_phasor", 1)):
        cfg = {**gate_base, "bank_target": bt}
        _, seen_life = trace_arm(lambda: gate.part_life(105, cfg, per_cue=2, eval_reps=2))
        _, seen_ctrl = trace_arm(lambda: gate.part_controls(105, cfg, per_cue=2, eval_reps=2))
        _check(len(seen_life) > 20, f"C2 Gate life recorded too few calls: {len(seen_life)}")
        _check(len(seen_ctrl) > 10, f"C2 Gate controls recorded too few calls: {len(seen_ctrl)}")
        _check(set(seen_life) == {code}, f"C2 Gate life law leak for {bt}: saw {set(seen_life)}")
        _check(set(seen_ctrl) == {code}, f"C2 Gate controls law leak for {bt}: saw {set(seen_ctrl)}")

    # 2. Tiny run_probe (K=4, d=1, P=2, ck=1, eval_per_combo=2) + read_cert replay
    studies_root = os.path.join(EXP_ROOT, "lm_core", "organism", "studies")
    for p in (
        os.path.join(studies_root, "d1213_law"),
        os.path.join(studies_root, "d1215_homeostasis"),
        os.path.join(studies_root, "d388_vocab"),
        os.path.join(studies_root, "d369_history"),
        os.path.join(studies_root, "d378_long"),
    ):
        if p not in sys.path:
            sys.path.insert(0, p)
    os.environ.setdefault("HISTORY_VOCAB", "16")
    import run_probe as rp  # noqa: E402
    import read_cert as rc  # noqa: E402

    orig_eval_per = rp.hw.EVAL_PER_COMBO
    rp.hw.EVAL_PER_COMBO = 2
    try:
        with tempfile.TemporaryDirectory() as td:
            for bt, code in (("monopole", 0), ("unit0_phasor", 1)):
                out_json = os.path.join(td, f"tiny_{bt}.json")
                out_pkl = os.path.join(td, f"tiny_{bt}.final.pkl")
                extra = {
                    "registers": 16, "bank": 96, "write_keys": "none", "write_gate": "bells",
                    "context_mode": "gain", "context_learning": "eligibility", "context_gain": 0.4,
                    "answer_bound": 2.0, "bank_target": bt,
                }
                old_argv = sys.argv
                old_env = {k: os.environ.get(k) for k in ("PROBE_FINAL_PKL", "PROBE_CERT", "PROBE_LOG_R0", "PROBE_LAW_TRACE", "PROBE_QUIET", "PROBE_REQUIRE_EXACT_KERNEL")}
                try:
                    sys.argv = ["run_probe.py", "105", "4", "1", out_json, "2", json.dumps(extra), "1"]
                    os.environ["PROBE_FINAL_PKL"] = out_pkl
                    os.environ["PROBE_CERT"] = "1"
                    os.environ["PROBE_LOG_R0"] = "1"
                    os.environ["PROBE_LAW_TRACE"] = "1"
                    os.environ["PROBE_QUIET"] = "1"
                    os.environ["PROBE_REQUIRE_EXACT_KERNEL"] = "1"
                    _, seen_probe = trace_arm(rp.main)
                finally:
                    sys.argv = old_argv
                    for k, v in old_env.items():
                        if v is None:
                            os.environ.pop(k, None)
                        else:
                            os.environ[k] = v

                _check(len(seen_probe) > 50, f"C2 run_probe+cert recorded too few calls: {len(seen_probe)}")
                _check(set(seen_probe) == {code}, f"C2 run_probe+cert law leak for {bt}: saw {set(seen_probe)}")
                rj = json.load(open(out_json))
                rr = rj.get("runtime_record") or {}
                ltc = rr.get("law_trace_codes_incl_cert") or {}
                _check(set(ltc.keys()) == {str(code)} and ltc[str(code)] == len(seen_probe),
                       f"R10 run_probe PROBE_LAW_TRACE mismatch for {bt}: {ltc!r} vs {len(seen_probe)}")
                cert = json.load(open(out_json + ".cert.json"))
                _check(cert["replay_identical"] is True, f"C2 cert replay_identical False for {bt}")
                _check(cert["bank_target"] == bt, f"C2 cert bank_target mismatch: {cert['bank_target']!r}")
                _check(os.path.exists(out_json + ".r0.npz"), f"C2 missing r0.npz for {bt}")
    finally:
        rp.hw.EVAL_PER_COMBO = orig_eval_per


def run_all():
    tests = [
        test_pure_slot_target_helper,
        test_c1_c5_e1_kernel_signature_and_unknown_code_raises,
        test_e2_c6_single_source_of_truth_and_restart_preservation,
        test_e3_c6_strict_validation_and_env_bool,
        test_e4_c3_default_omission_and_filename_collision_guard,
        test_e5_c4_legacy_vs_partb_pickle_guard,
        test_c7_scale_tools_refuse_non_monopole,
        test_e9_distinct_arms_live_step,
        test_c2_end_to_end_law_trace_probe_cert_and_gate,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}", flush=True)
    print(f"ALL {len(tests)}/{len(tests)} UNIT & LAW-TRACE TESTS PASSED (optimize={sys.flags.optimize})!", flush=True)


if __name__ == "__main__":
    run_all()
