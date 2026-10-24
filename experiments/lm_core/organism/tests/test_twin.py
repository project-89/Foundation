#!/usr/bin/env python3
"""BIT-FOR-BIT TWIN: the flat Organism against the v15 arms it was flattened from, driven through the SAME v15
protocol code (gate_life.part_life / part_chain, scale_study.ladder). test_minimal_scaffold.make is patched so the
variant names "organism:<selection>[+beat]" build this package's Organism from the same seeds and world codes; every
other variant name builds v15's class as before. Each case compares the protocol's JSON output and, for every organism
the protocol made or restarted, its couplings C, dynamical state w, rng state and filing records (np.array_equal).

  a  unified organism (screen, beat) vs FEMSGIWSR3, width 16, 16 registers: part_life and part_chain, seed 241
  b  screen without the beat vs FEMSGIWS, width 16, 64 registers: ladder(101, A24)
  c  physical selection vs FEMSGIWF, width 64, 64 registers: ladder(101, A24), in a child process (NURSERY_WIDTH=64)
  d  the supervised protocol (test_minimal_scaffold.episode: reads on a given register, the supersede loop) on the
     unified organism, part_life seed 241 at 8 presentations per cue
Presentations per cue: 96 (ORGANISM_TWIN_PER_CUE overrides, for a quick smoke).

usage: python3 -m pytest experiments/lm_core/organism/tests -x      or      python3 test_twin.py [--case a|b|c|d]
Runtime (2026-10-23, 10-core laptop under load ~9; v15 + flat, sequential): a 38 s, b 23 s, c 10.3 min (width 64,
every register racing), d 5 s; the whole suite 11.4 min under pytest.
"""

from __future__ import annotations

import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("NURSERY_KERNEL", "1")

import contextlib  # noqa: E402
import json  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)                                   # experiments/lm_core/organism
EXPERIMENTS = os.path.dirname(os.path.dirname(PKG))           # experiments/
V15 = os.path.join(os.path.dirname(PKG), "nursery_gate_v0", "v15")
sys.path[:0] = [EXPERIMENTS, V15]

from lm_core.organism import Organism  # noqa: E402  (as lm_core.organism: nursery_gate_v0/organism.py owns 'organism')
import gate_life as GL  # noqa: E402
import scale_study as SS  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402

PER_CUE = int(os.environ.get("ORGANISM_TWIN_PER_CUE", "96"))
V15_ARM = {"screen+beat": "lv-resC-cal-L4-MV583-FEMSGIWSR3", "screen": "lv-resC-cal-L4-MV583-FEMSGIWS",
           "physical": "lv-resC-cal-L4-MV583-FEMSGIWF"}


# ---------------------------------------------------------------- driving both through the v15 protocol
@contextlib.contextmanager
def harness(registers):
    """Patch test_minimal_scaffold.make (variant 'organism:<spec>' -> the flat Organism) and gate_life.restart, and
    record every organism made or restarted, in order. Sets T.BODY_EXTRA as scale_study does."""
    seen = []
    make0, restart0 = T.make, GL.restart

    def make(seed, variant, world, tag=0):
        if variant.startswith("organism:"):
            spec = variant.split(":", 1)[1]
            n_reg = T.BODY_EXTRA.get("modules", 16)
            assert T.BODY_EXTRA.get("n_hidden", 2 * n_reg) == 2 * n_reg
            sc = Organism(world.action_codes, seed=seed, tag=tag, registers=n_reg, width=world.action_codes.shape[1],
                          selection=spec.split("+")[0], beat=spec.endswith("+beat"))
            for k, v in T.ARM_EXTRA.items():
                setattr(sc, k, v)
        else:
            sc = make0(seed, variant, world, tag)
        seen.append(sc)
        return sc

    def restart(sc, key):
        sc2 = restart0(sc, key)
        seen.append(sc2)
        return sc2

    T.make, GL.restart = make, restart
    T.BODY_EXTRA.clear()
    if registers != 16:
        T.BODY_EXTRA.update(n_hidden=2 * registers, modules=registers)
    try:
        yield seen
    finally:
        T.make, GL.restart = make0, restart0
        T.BODY_EXTRA.clear()


def state(sc) -> dict:
    """Everything an organism carries forward: couplings, dynamical state, rng, filing records, logs."""
    return {"C": sc.organism.C, "w": sc.sub.w, "carved": sc.carved, "n_acc": sc.n_acc,
            "rng": json.dumps(sc.organism.rng.bit_generator.state, default=str),
            "addr_stats": json.dumps(sc.addr_stats), "leak": json.dumps(sc.leak_sums),
            "beat_log": json.dumps(getattr(sc, "_beat_log", None)),
            "active": None if sc.sub.active is None else sc.sub.active.tolist(),
            "eg_state": json.dumps({int(k): v for k, v in getattr(sc, "_eg_state", {}).items()}, sort_keys=True),
            "stale": json.dumps([getattr(sc, "_clock", 0), list(getattr(sc, "_rec", [])),
                                 np.asarray(getattr(sc, "_last_use", np.zeros(sc.n_registers, dtype=int))).tolist()]),
            "next_register": sc.next_register, "engaged": json.dumps(sorted(sc.engaged.items()))}


def run(spec, registers, fn):
    """fn(variant) on v15's arm and on the flat organism; returns their (json output, states, seconds)."""
    out = {}
    for impl, variant in (("v15", V15_ARM[spec]), ("flat", f"organism:{spec}")):
        with harness(registers) as seen:
            t0 = time.time()
            res = fn(variant)
            secs = time.time() - t0
            res.pop("train_seconds", None)
            out[impl] = (json.dumps(res, default=lambda o: o.item() if hasattr(o, "item") else str(o)),
                         [state(s) for s in seen], secs)
    return out


def check(name, out):
    (j15, s15, t15), (jf, sf, tf) = out["v15"], out["flat"]
    print(f"{name}: v15 {t15:.1f} s, flat {tf:.1f} s, {len(s15)} organisms", flush=True)
    assert jf == j15, f"{name}: protocol outputs differ"
    assert len(sf) == len(s15), f"{name}: {len(sf)} organisms made against v15's {len(s15)}"
    for i, (a, b) in enumerate(zip(s15, sf)):
        for k in a:
            if isinstance(a[k], np.ndarray):
                assert a[k].dtype == b[k].dtype and np.array_equal(a[k], b[k]), f"{name}: organism {i} {k} differs"
            else:
                assert a[k] == b[k], f"{name}: organism {i} {k} differs: {a[k]!r} vs {b[k]!r}"


# ---------------------------------------------------------------- the cases
def case_a():
    T.CFG["eval_reps"] = 24                                         # gate_life's default
    check("a life", run("screen+beat", 16, lambda v: GL.part_life(241, v, "bandit", PER_CUE)))
    check("a chain", run("screen+beat", 16, lambda v: GL.part_chain(241, v, "bandit", PER_CUE)))


def case_b():
    T.CFG["eval_reps"] = SS.EVAL_REPS                               # scale_study's 12
    check("b ladder", run("screen", 64, lambda v: SS.ladder(101, v, 24, PER_CUE)))


def case_c():
    from w1.organism_w1 import N_P
    assert N_P == 64, "case c runs with NURSERY_WIDTH=64"
    T.CFG["eval_reps"] = SS.EVAL_REPS
    check("c ladder (width 64)", run("physical", 64, lambda v: SS.ladder(101, v, 24, PER_CUE)))


def case_d():
    T.CFG["eval_reps"] = 6
    check("d supervised life", run("screen+beat", 16, lambda v: GL.part_life(241, v, "supervised", 8)))


def run_child(case, width):
    """A case in a fresh process (v15's modules read NURSERY_WIDTH at import)."""
    env = {**os.environ, "NURSERY_WIDTH": str(width), "NURSERY_KERNEL": "1"}
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "--case", case], env=env)
    assert r.returncode == 0, f"case {case} failed in its child process"


# ---------------------------------------------------------------- pytest
def _width16():
    from w1.organism_w1 import N_P
    return N_P == 16


def test_a_unified_vs_FEMSGIWSR3():
    assert _width16()
    case_a()


def test_b_screen_vs_FEMSGIWS():
    assert _width16()
    case_b()


def test_c_physical_vs_FEMSGIWF_width64():
    run_child("c", 64)


def test_d_supervised_protocol():
    assert _width16()
    case_d()


if __name__ == "__main__":
    cases = {"a": case_a, "b": case_b, "c": case_c, "d": case_d}
    if "--case" in sys.argv:
        cases[sys.argv[sys.argv.index("--case") + 1]]()
    else:
        t0 = time.time()
        case_a()
        case_b()
        case_d()
        run_child("c", 64)
        print(f"all twins bit-identical ({time.time() - t0:.0f} s)")
