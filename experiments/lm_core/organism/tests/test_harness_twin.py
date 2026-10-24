#!/usr/bin/env python3
"""THE HARNESS TWIN: the ported experiment harness against v15's, record for record.

gate.py and worlds.py are ports of v15's gate_life.py, scale_study.py and world1.py. This test shows that the port is
exact. For the same organism configuration and the same seeds, it runs

    reference   v15's own harness (gate_life, scale_study) driving this package's organism through v15_adapter
                (the path test_twin.py already proved identical to v15's research code), and
    port        gate.py driving the same organism through its public API,

and requires every result record to be identical (compared as JSON, every number exactly, nothing rounded).

Two records are normalized before comparing, because the port deliberately reports less (gate.py explains why):
"train_seconds" is wall time, and the routing report's "recycled", "prototypes" and "splits" are v15 bookkeeping that
the clean organism does not have.

CASES
    worlds         worlds.py against world1.py at width 16 and at width 64 (the latter in a child process, since
                   world1 reads NURSERY_WIDTH at import): cue codes, action codes, rules, sets, outcomes, and the
                   noise and mask that `present` draws, for the bandit, factor (G1, G2), chain and similar worlds
    life           the unified organism (screen + beat): part_life, 96 presentations per cue
    chain          the unified organism: part_chain (CHAIN, A_ONLY, B_ONLY)
    factor         screen: part_factor G1 and G2
    controls       screen: part_controls (frozen and shuffled organisms)
    similar        screen: part_similar
    ladder_screen  screen at 64 registers: the Gate's part_ladder (A12, A24) and the scaling ladder (A24, with the
                   matched reads, and shuffled)
    ladder_physical  physical selection, width 16: the Gate's part_ladder and the scaling ladder
    physical64     physical selection at width 64 (child process): the scaling ladder at 24 cues (slow: minutes)
Presentations per cue: 96 (HARNESS_TWIN_PER_CUE overrides, for a quick smoke run; physical64 uses a quarter of it).

usage: python3 -m pytest experiments/lm_core/organism/tests/test_harness_twin.py -x
       python3 test_harness_twin.py [--case worlds|life|chain|factor|controls|similar|ladder_screen|ladder_physical|physical64]
"""

from __future__ import annotations

import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("NURSERY_KERNEL", "1")

import json  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
EXPERIMENTS = os.path.dirname(os.path.dirname(PKG))
NURSERY = os.path.join(os.path.dirname(PKG), "nursery_gate_v0")
sys.path[:0] = [EXPERIMENTS, NURSERY, HERE]      # HERE: so that test_twin (the v15 reference machinery) imports

from lm_core.organism import gate, worlds  # noqa: E402
import test_twin as TT  # noqa: E402   (puts v15 on the path; builds the adapter organism inside v15's harness)
import world1  # noqa: E402

GL, SS, T = TT.GL, TT.SS, TT.T
PER_CUE = int(os.environ.get("HARNESS_TWIN_PER_CUE", "96"))
SEED = 241
EVAL_REPS = {"gate": 24, "scale": 12}


# ---------------------------------------------------------------- comparing records
def clean(record, v15: bool):
    """A record as plain JSON data, with the two normalizations described at the top of the file."""
    data = json.loads(json.dumps(record, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
    data.pop("train_seconds", None)
    if v15 and isinstance(data.get("routing"), dict):
        for k in ("recycled", "prototypes", "splits"):
            data["routing"].pop(k, None)
    return data


def first_difference(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        if set(a) != set(b):
            return f"{path}: keys {sorted(set(a) ^ set(b))}"
        for k in a:
            d = first_difference(a[k], b[k], f"{path}/{k}")
            if d:
                return d
        return None
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            d = first_difference(x, y, f"{path}[{i}]")
            if d:
                return d
        return None
    return None if a == b else f"{path}: {a!r} vs {b!r}"


def compare(name, reference, port, times):
    ref, new = clean(reference, True), clean(port, False)
    print(f"{name}: v15 harness {times[0]:.1f} s, ported {times[1]:.1f} s, {len(json.dumps(ref))} bytes of results", flush=True)
    d = first_difference(ref, new)
    assert d is None, f"{name}: records differ at {d}"


def v15_side(spec, registers, eval_reps, fn):
    """fn(variant) under v15's harness with the adapter organism; returns (record, seconds)."""
    with TT.harness(registers):
        T.CFG["eval_reps"] = eval_reps
        t0 = time.time()
        return fn(f"organism:{spec}"), time.time() - t0


def config_for(spec, registers, width):
    selection, _, beat = spec.partition("+")
    return {"selection": selection, "beat": bool(beat), "registers": registers, "width": width}


def check(name, spec, registers, width, eval_reps, v15_fn, port_fn):
    """The same part on both harnesses, compared."""
    ref, t_ref = v15_side(spec, registers, eval_reps, v15_fn)
    t0 = time.time()
    new = port_fn(config_for(spec, registers, width))
    compare(name, ref, new, (t_ref, time.time() - t0))


# ---------------------------------------------------------------- the cases
def case_life():
    check("life", "screen+beat", 16, 16, EVAL_REPS["gate"], lambda v: GL.part_life(SEED, v, "bandit", PER_CUE),
          lambda c: gate.part_life(SEED, c, PER_CUE, EVAL_REPS["gate"]))


def case_chain():
    check("chain", "screen+beat", 16, 16, EVAL_REPS["gate"], lambda v: GL.part_chain(SEED, v, "bandit", PER_CUE),
          lambda c: gate.part_chain(SEED, c, PER_CUE, EVAL_REPS["gate"]))


def case_factor():
    for rule in ("G1", "G2"):
        check(f"factor {rule}", "screen", 16, 16, EVAL_REPS["gate"],
              lambda v: GL.part_factor(SEED, v, "bandit", PER_CUE, rule),
              lambda c: gate.part_factor(SEED, c, rule, PER_CUE, EVAL_REPS["gate"]))


def case_controls():
    check("controls", "screen", 16, 16, EVAL_REPS["gate"], lambda v: GL.part_controls(SEED, v, "bandit", PER_CUE),
          lambda c: gate.part_controls(SEED, c, PER_CUE, EVAL_REPS["gate"]))


def case_similar():
    check("similar", "screen", 16, 16, EVAL_REPS["gate"], lambda v: GL.part_similar(SEED, v, "bandit", PER_CUE),
          lambda c: gate.part_similar(SEED, c, PER_CUE, EVAL_REPS["gate"]))


def ladders(spec, registers, width, per_cue):
    check(f"gate ladder ({spec}, {registers} registers, width {width})", spec, registers, width, EVAL_REPS["gate"],
          lambda v: GL.part_ladder(101, v, "bandit", per_cue),
          lambda c: gate.part_ladder(101, c, per_cue, EVAL_REPS["gate"]))
    for kind, kw in (("plain", {}), ("reads", {"reads": True}), ("shuffled", {"shuffled": True})):
        if kind == "reads" and spec != "screen":
            continue                                    # the reads change race_size: a screen-only measurement
        check(f"scaling ladder A24 {kind} ({spec}, {registers} registers, width {width})", spec, registers, width,
              EVAL_REPS["scale"], lambda v: SS.ladder(101, v, 24, per_cue, **kw),
              lambda c: gate.part_ladder_n(101, c, 24, per_cue, EVAL_REPS["scale"], **kw))


def case_ladder_screen():
    ladders("screen", 64, 16, PER_CUE)


def case_ladder_physical():
    ladders("physical", 16, 16, max(PER_CUE // 4, 8))


def case_physical64():
    assert world1.N_SITES == 64, "this case runs with NURSERY_WIDTH=64"
    per_cue = max(PER_CUE // 4, 8)
    check("scaling ladder A24 (physical, 64 registers, width 64)", "physical", 64, 64, EVAL_REPS["scale"],
          lambda v: SS.ladder(101, v, 24, per_cue), lambda c: gate.part_ladder_n(101, c, 24, per_cue,
                                                                                  EVAL_REPS["scale"]))


def case_worlds():
    """worlds.py against world1.py at the width world1 was imported with (16, or 64 in the child process)."""
    width = world1.N_SITES
    made = {"bandit": (lambda: world1.make_bandit_world(7), lambda: worlds.make_bandit_world(7, width=width)),
            "bandit pool 96": (lambda: world1.make_bandit_world(7, n_ladder_max=96),
                               lambda: worlds.make_bandit_world(7, n_ladder_max=96, width=width)),
            "chain": (lambda: world1.make_chain_world(7), lambda: worlds.make_chain_world(7, width=width)),
            "similar": (lambda: T.similar_world(7), lambda: worlds.similar_world(7, width=width))}
    for rule in ("G1", "G2"):
        made[f"factor {rule}"] = (lambda rule=rule: world1.make_factor_world(7, rule),
                                  lambda rule=rule: worlds.make_factor_world(7, rule, width=width))
    for name, (old_fn, new_fn) in made.items():
        old, new = old_fn(), new_fn()
        assert np.array_equal(old.cue_codes, new.cue_codes), f"{name}: cue codes differ"
        assert np.array_equal(old.action_codes, new.action_codes), f"{name}: action codes differ"
        assert old.rule == new.rule and old.sets == new.sets, f"{name}: rule or sets differ"
        assert old.outcome.keys() == new.outcome.keys() and all(np.array_equal(old.outcome[k], new.outcome[k])
                                                                for k in old.outcome), f"{name}: outcomes differ"
        assert (old.kappa, old.mask_frac) == (new.kappa, new.mask_frac)
        rng_old, rng_new = np.random.default_rng(3), np.random.default_rng(3)
        for cue in (0, len(old.cue_codes) - 1):
            a, b = old.present(cue, rng_old, 5), new.present(cue, rng_new, 5)
            assert np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1]), f"{name}: present() differs"
        assert rng_old.bit_generator.state == rng_new.bit_generator.state, f"{name}: present() drew differently"
        assert old.revise(0, 3).rule == new.revise(0, 3).rule
    print(f"worlds: {len(made)} worlds identical to world1 at width {width}", flush=True)


CASES = {"worlds": case_worlds, "life": case_life, "chain": case_chain, "factor": case_factor,
         "controls": case_controls, "similar": case_similar, "ladder_screen": case_ladder_screen,
         "ladder_physical": case_ladder_physical, "physical64": case_physical64}


def run_child(case, width):
    """A case in a fresh process (world1 and v15 read NURSERY_WIDTH at import)."""
    env = {**os.environ, "NURSERY_WIDTH": str(width), "NURSERY_KERNEL": "1"}
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "--case", case], env=env)
    assert r.returncode == 0, f"case {case} failed in its child process"


# ---------------------------------------------------------------- pytest
def test_worlds_width16():
    assert world1.N_SITES == 16
    case_worlds()


def test_worlds_width64():
    run_child("worlds", 64)


def test_life():
    case_life()


def test_chain():
    case_chain()


def test_factor():
    case_factor()


def test_controls():
    case_controls()


def test_similar():
    case_similar()


def test_ladder_screen():
    case_ladder_screen()


def test_ladder_physical():
    case_ladder_physical()


def test_physical_width64():
    run_child("physical64", 64)


if __name__ == "__main__":
    if "--case" in sys.argv:
        CASES[sys.argv[sys.argv.index("--case") + 1]]()
    else:
        t0 = time.time()
        for fn in (case_worlds, case_life, case_chain, case_factor, case_controls, case_similar, case_ladder_screen,
                   case_ladder_physical):
            fn()
        run_child("worlds", 64)
        run_child("physical64", 64)
        print(f"ported harness identical to v15's ({time.time() - t0:.0f} s)")
