"""Record an experiment's organisms into the run store, as the experiment runs them (the probe changes nothing).

usage (from lab/):
  python -m engine.record --protocol gate-life --seed 191 [--variant V] [--teach bandit] [--per-cue 96]
  python -m engine.record --target gate_life:part_chain --args '[191, "lv-resC-cal-L4-MV583-FEMSG", "bandit", 96]'
options: --title T  --stride 20 (record every n steps)  --eval-reps 24  --mech '{"relay_gain": 8, ...}'  --tags a,b
Every organism the target makes (test_minimal_scaffold.make) becomes a track of the run.
"""

from __future__ import annotations

import argparse
import importlib
import json
import os
import traceback

import numpy as np

from . import NG  # noqa: F401
from . import probe as PR
from .store import RunWriter

import gate_life as GL  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402

VARIANT = "lv-resC-cal-L4-MV583-FEMSG"


def train_protocol(seed, variant=VARIANT, teach="bandit", per_cue=96, sets="A,B"):
    """A short life: learn each set in turn (the Gate's draws and streams), evaluating every set after each."""
    world = T.make_bandit_world(seed)
    sc = T.make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    out = {}
    names = sets.split(",")
    for s in names:
        out[f"pre_{s}"] = T.evaluate(sc, world, s, 0)[0]
    for s in names:
        out[f"train_success_{s}"] = GL.train(sc, world, world.cues(s), per_cue, rng, teach)
        for s2 in names:
            out[f"{s2}_after_{s}"] = T.evaluate(sc, world, s2, 0)[0]
    return out


PROTOCOLS = {
    "gate-life": ("gate_life", "part_life", "The Gate lived by one organism (11.39): A, rest, restart, B, revision, chain"),
    "gate-chain": ("gate_life", "part_chain", "R6: chain, A-only and B-only organisms (fresh)"),
    "gate-ladder": ("gate_life", "part_ladder", "A12 and A24 ladders (fresh organisms)"),
    "gate-controls": ("gate_life", "part_controls", "Frozen and shuffled controls"),
    "gate-similar": ("gate_life", "part_similar", "Near copies (similar cues, a different answer)"),
    "train": (None, None, "Learn A then B with evaluations after each"),
}


def mech_hook(probe, mech):
    """Apply mechanism settings to every organism the target makes, before it lives (as derive_selfmoving does)."""
    attach = probe.attach

    def attach_with_mech(sc, world=None, label=None):
        for k, v in mech.items():
            if k in ("kappa", "tau_a", "mode"):
                setattr(sc.sub, k, v)
            else:
                setattr(sc, k, v)
        if "kappa" in mech:
            sc.sub.a = None
        return attach(sc, world, label)
    probe.attach = attach_with_mech


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--protocol", choices=sorted(PROTOCOLS))
    ap.add_argument("--target", help="module:function")
    ap.add_argument("--args", default="[]")
    ap.add_argument("--seed", type=int, default=191)
    ap.add_argument("--variant", default=VARIANT)
    ap.add_argument("--teach", default="bandit")
    ap.add_argument("--per-cue", type=int, default=None)
    ap.add_argument("--sets", default="A,B")
    ap.add_argument("--title")
    ap.add_argument("--stride", type=int, default=20)
    ap.add_argument("--eval-reps", type=int, default=24)
    ap.add_argument("--mech", default=None)
    ap.add_argument("--tags", default="")
    ap.add_argument("--notes", default="")
    ap.add_argument("--run-id", default=None)
    a = ap.parse_args(argv)
    per_cue = a.per_cue or GL.PER_CUE.get(a.teach, 96)
    if a.protocol:
        mod, fn, desc = PROTOCOLS[a.protocol]
        if a.protocol == "train":
            target, args = train_protocol, [a.seed, a.variant, a.teach, per_cue, a.sets]
        else:
            target, args = getattr(importlib.import_module(mod), fn), [a.seed, a.variant, a.teach, per_cue]
        title = a.title or f"{a.protocol} seed {a.seed} {a.teach}"
        source = {"protocol": a.protocol, "target": f"{mod or 'engine.record'}:{fn or 'train_protocol'}",
                  "args": args, "description": desc}
    elif a.target:
        mod, fn = a.target.split(":")
        target, args = getattr(importlib.import_module(mod), fn), json.loads(a.args)
        title = a.title or f"{fn} {args}"
        source = {"target": a.target, "args": args}
    else:
        ap.error("--protocol or --target")
    T.CFG["eval_reps"] = a.eval_reps
    mech = json.loads(a.mech) if a.mech else None
    source.update({"eval_reps": a.eval_reps, "mech": mech, "code": T.code_version()})
    run = RunWriter(title, "protocol", source, a.stride, [t for t in a.tags.split(",") if t], a.notes, a.run_id)
    probe = PR.Probe(run=run, stride=a.stride)
    if mech:
        mech_hook(probe, mech)
    PR.install(probe)
    print(f"recording {run.id} -> {run.dir}", flush=True)
    try:
        res = target(*args)
        probe.detach_all()
        run.close("complete", results=res)
        print(f"complete {run.id}: {sum(t.n_episodes for t in probe.tracks)} episodes on {len(probe.tracks)} tracks",
              flush=True)
    except KeyboardInterrupt:
        run.close("stopped")
        raise
    except Exception as e:                                          # noqa: BLE001
        run.close("failed", error=f"{e!r}\n{traceback.format_exc()}")
        raise
    return run.id


if __name__ == "__main__":
    main()
