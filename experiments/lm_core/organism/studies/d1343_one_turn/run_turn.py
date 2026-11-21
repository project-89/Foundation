"""d1343 (DESIGN 11.343): THE DEPTH LAW'S PROBE WITH A PASSIVE RECORD OF EVERY TRAINING ITEM.
This is studies/d1213_law/run_probe.py, imported and run unchanged (its own main), with one addition: after each
training presentation of the trained organism, its clock and its state are read and kept. Nothing is written to the
organism and no random number is drawn, so a run through this file is the run through run_probe.py (the twin's line
T-C2 shows it with same_run.py).

usage (from a snapshot's studies/d388_vocab): python3 ../d1343_one_turn/run_turn.py SEED K DEPTH OUT.json PER_COMBO
    EXTRA_JSON [CHECKPOINTS]        (run_probe.py's arguments; env PROBE_FINAL_PKL as run_probe.py)
env TURN_EVAL_PER_COMBO=N   for a smoke run only: the evaluation's size (history_world's EVAL_PER_COMBO, 24 as built)
                            is set to N before main runs, as studies/d1247_rung128/run_probe.py does with 1; such a
                            run's accuracies mean nothing
Writes run_probe.py's outputs, and OUT.items.npz with one row per training presentation, in order:
  elapsed    the trajectory's age after the item (time units; the substrate's own count of steps x DT)
  crc        CRC-32 of the fast state after the item (every unit's complex amplitude, as bytes)
  held       windows during which the pacemaker stood still, so far (0 with no pacemaker)
  extra      further windows timed inside a turn, so far (`one_turn`: filing's turn_extra; 0 as built)
  over       further windows that did not fit in their turn, so far (`one_turn`: turn_over; 0 as built)
  searches, novelty   the filing's counts of searches and of novelty races, so far"""
import os
import sys
import zlib

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1213_law"))
import run_probe as rp  # noqa: E402  (its imports install the vocabulary world)

KEYS = ("elapsed", "crc", "held", "extra", "over", "searches", "novelty")
REC = {k: [] for k in KEYS}
_attach = rp.attach_hooks


def attach_hooks(org, world, depth, n_train, rec):
    _attach(org, world, depth, n_train, rec)
    inner, total = org.learn_from_reward, (depth + 1) * n_train      # run_probe's own hook; the training's items

    def learn_from_reward(cue, mask, is_rewarded):
        out = inner(cue, mask, is_rewarded)
        if len(REC["elapsed"]) < total:
            st, pm = org.filing.stats, getattr(org, "_pacemaker", None)
            REC["elapsed"].append(float(org.substrate.elapsed))
            REC["crc"].append(zlib.crc32(np.ascontiguousarray(org.substrate.state).tobytes()))
            REC["held"].append(0 if pm is None else int(sum(pm.held.values())))
            REC["extra"].append(int(st.get("turn_extra", 0)))
            REC["over"].append(int(st.get("turn_over", 0)))
            REC["searches"].append(int(st.get("searches", 0)))
            REC["novelty"].append(int(st.get("novelty_races", 0)))
        return out

    org.learn_from_reward = learn_from_reward


rp.attach_hooks = attach_hooks
if os.environ.get("TURN_EVAL_PER_COMBO"):
    rp.hw.EVAL_PER_COMBO = int(os.environ["TURN_EVAL_PER_COMBO"])

if __name__ == "__main__":
    try:
        rp.main()
    finally:
        np.savez_compressed(sys.argv[4] + ".items.npz", elapsed=np.asarray(REC["elapsed"], np.float64),
                            crc=np.asarray(REC["crc"], np.uint32),
                            **{k: np.asarray(REC[k], np.int64) for k in KEYS[2:]})
