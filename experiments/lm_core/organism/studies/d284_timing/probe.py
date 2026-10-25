#!/usr/bin/env python3
"""
d284: HOW LONG MUST EACH PHASE OF A TRIAL BE? THE READ-SIDE PROBE (dev bodies, no claim)
=====================================================================================

Every phase of a trial is a fixed window: the gap 100 steps, the race 800, the recall 800, each learning run 800
(organism.Timing, v15's lengths). A 96-cue run at 448 registers takes 2.3-2.5 hours because it simulates about 28
million steps. DESIGN 11.63 derives how long each phase needs from the dynamics; this probe measures it on organisms
that have already learned (bodies saved by d280_selection_scale/measure.py), without learning anything:

  settle   for each cue (one noisy presentation, the frozen evaluation streams), run the gap, then the race, then the
           recall, recording every 10 steps:
             - the race: each register's power; when the eventual winner first leads every other register by a factor
               of 2 and stays ahead, and when it crosses the lit threshold
             - the recall: the mouth's read (read_mouth) and its score for the final action; when the read first
               settles on its final answer and stays there, and when the score reaches 90% of its final value
  read     the frozen evaluation (measure.evaluate: 12 noisy presentations of every cue) with shorter windows:
           the organism's timing replaced by the one given (gap, race, recall).

usage:
  probe.py settle --body PATH --seed S --cues K [--n 96]
  probe.py read --body PATH --seed S --cues K --gap-steps G --race R --recall C [--record N --record-every E]
Results go to results/ as JSON.
"""

from __future__ import annotations

import os

os.environ.setdefault("NURSERY_WIDTH", "64")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import pickle  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d280_selection_scale"))

import numpy as np  # noqa: E402

import measure as M  # noqa: E402  (sets the import path for lm_core)
from lm_core.organism import organism as O  # noqa: E402
from lm_core.organism.body import read_mouth  # noqa: E402

RESULTS = os.path.join(HERE, "results")
CHUNK = 10


def load(path):
    org = pickle.load(open(path, "rb"))
    return org


def first_stable(flags):
    """Index of the first True after which every flag stays True (len if never)."""
    flags = np.asarray(flags, dtype=bool)
    if not flags.any() or not flags[-1]:
        return len(flags)
    bad = np.flatnonzero(~flags)
    return 0 if len(bad) == 0 else int(bad[-1]) + 1


def settle(args):
    org = load(args.body)
    world = M.make_bandit_world(args.seed, n_ladder_max=max(M.POOL, args.cues))
    cues = world.cues(f"A{args.cues}")[:args.n]
    rng, dyn = np.random.default_rng([M.EVAL_SEED, args.cues]), np.random.default_rng([M.EVAL_SEED, 2, args.cues])
    sub, body = org.substrate, org.body
    first, per = body.first_hidden, 2
    t = org.timing
    rows = []
    for c in cues:
        noisy, mask = world.present(c, rng, 1)
        cue2, mask2 = noisy[:1], mask[:1]
        quench = np.zeros(body.n_units)
        # the race (exactly _compete, in chunks): gap, then the window with the mouth disconnected
        sub.mouth_hidden_scale = O.ENCODING_SCALE
        try:
            org._run_gap(dyn)
            sub.sensory_feedback_scale = org.encoding_feedback
            powers = []
            for _ in range(t.race // CHUNK):
                sub.run(CHUNK, cue2, mask2, excitability_offset=quench, rng=dyn)
                h = sub.state[0, first:]
                powers.append((np.abs(h) ** 2).reshape(-1, per).sum(1))
        finally:
            sub.mouth_hidden_scale = 1.0
            sub.sensory_feedback_scale = 1.0
        powers = np.array(powers)
        winner = int(np.argmax(powers[-1]))
        others = np.delete(powers, winner, axis=1).max(axis=1)
        lead = first_stable(powers[:, winner] > 2.0 * others)
        lit = first_stable(powers[:, winner] > sub.lit_threshold)
        # the recall: mouth reconnected, cue still on
        org.search_quench = quench
        reads, scores = [], []
        for _ in range(t.recall // CHUNK):
            sub.run(CHUNK, cue2, mask2, excitability_offset=quench, rng=dyn)
            m = sub.state[:, body.mouth]
            reads.append(int(read_mouth(m, world.action_codes)[0]))
            scores.append(np.abs(np.mean(np.exp(1j * (np.angle(m[0])[None, :] - world.action_codes)), axis=1)))
        reads, scores = np.array(reads), np.array(scores)
        final = int(reads[-1])
        read_settle = first_stable(reads == final)
        sc = scores[:, final]
        score90 = first_stable(sc >= 0.9 * sc[-1])
        rows.append({"cue": int(c), "winner": winner, "correct": bool(final == world.rule[c]),
                     "race_lead": lead * CHUNK, "race_lit": lit * CHUNK, "read_settle": read_settle * CHUNK,
                     "score90": score90 * CHUNK, "final_score": float(sc[-1]), "start_read": int(reads[0]),
                     "winner_power": float(powers[-1, winner]), "runner_up_power": float(others[-1])})
    q = lambda k: {p: float(np.percentile([r[k] for r in rows], p)) for p in (50, 90, 99, 100)}
    out = {"body": os.path.basename(args.body), "cues": len(rows), "acc_one_read": float(np.mean([r["correct"] for r in rows])),
           "race_lead": q("race_lead"), "race_lit": q("race_lit"), "read_settle": q("read_settle"),
           "score90": q("score90"), "rows": rows}
    os.makedirs(RESULTS, exist_ok=True)
    name = f"settle_{os.path.basename(args.body)[:-4]}.json"
    json.dump(out, open(os.path.join(RESULTS, name), "w"), indent=0)
    print(f"{name}: acc(1 read) {out['acc_one_read']:.3f}  race lead p50/p90/p99/max {list(out['race_lead'].values())}  "
          f"lit {list(out['race_lit'].values())}  read settles {list(out['read_settle'].values())}  "
          f"score90 {list(out['score90'].values())}", flush=True)


def read(args):
    org = load(args.body)
    t = org.timing
    org.timing = O.Timing(gap=args.gap_steps or t.gap, race=args.race or t.race, recall=args.recall or t.recall,
                          learn=t.learn, record=args.record or min(t.record, args.race or t.race, args.recall or t.recall),
                          record_every=args.record_every or t.record_every, tune=t.tune)
    world = M.make_bandit_world(args.seed, n_ladder_max=max(M.POOL, args.cues))
    cues = world.cues(f"A{args.cues}")
    t0 = time.time()
    acc, per = M.evaluate(org, world, cues, args.cues, reps=12)
    seconds = time.time() - t0
    out = {"body": os.path.basename(args.body), "timing": dict(org.timing._asdict()), "acc": acc,
           "eval_seconds": round(seconds, 1)}
    os.makedirs(RESULTS, exist_ok=True)
    tag = ".".join(str(x) for x in (org.timing.gap, org.timing.race, org.timing.recall))
    name = f"read_{os.path.basename(args.body)[:-4]}_t{tag}.json"
    json.dump(out, open(os.path.join(RESULTS, name), "w"), indent=0)
    print(f"{name}: acc {acc:.3f} ({seconds:.0f}s)", flush=True)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("settle", "read"):
        s = sub.add_parser(name)
        s.add_argument("--body", required=True)
        s.add_argument("--seed", type=int, required=True)
        s.add_argument("--cues", type=int, required=True)
    sub.choices["settle"].add_argument("--n", type=int, default=96)
    r = sub.choices["read"]
    for name in ("gap-steps", "race", "recall", "record", "record-every"):
        r.add_argument(f"--{name}", type=int, default=0)
    a = p.parse_args()
    settle(a) if a.cmd == "settle" else read(a)


if __name__ == "__main__":
    main()
