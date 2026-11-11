"""11.233 control K-C1: TWO RUNS ARE THE SAME RUN, BIT FOR BIT (passive; no dynamics is run here).
Compares two finished run_probe.py runs: the trained organisms (replay.digest: couplings, state, bells, key trace,
filing records, counters), the training traces (every array of NAME.json.trace.npz) and the evaluations at every
checkpoint (NAME.json.law.json, the timings left out). Used to show that the code with the `write_keys` switch, at
its default, is the code without it: the same short run from the new snapshot and from the ladder's snapshot.
usage: same_run.py SNAPSHOT_STUDIES RUN_DIR_A NAME_A RUN_DIR_B NAME_B   (exit status 0 only if everything is equal)"""
import json
import os
import sys

import numpy as np


def strip(x):
    if isinstance(x, dict):
        return {k: strip(v) for k, v in x.items() if k not in ("seconds", "elapsed_run")}
    if isinstance(x, list):
        return [strip(v) for v in x]
    return x


def main():
    studies, da, na, db, nb = sys.argv[1:6]
    sys.path[:0] = [os.path.join(studies, "d1225_replay")]
    import replay
    ok = True
    ea, eb = replay.load(da, na, studies)[4], replay.load(db, nb, studies)[4]
    ha, hb = replay.digest(ea), replay.digest(eb)
    for k in sorted(set(ha) | set(hb)):
        same = ha.get(k) == hb.get(k)
        ok &= same
        print(f"organism {k}: {'same' if same else 'DIFFERENT'}")
    ta = np.load(f"{da}/{na}.json.trace.npz", allow_pickle=True)
    tb = np.load(f"{db}/{nb}.json.trace.npz", allow_pickle=True)
    for k in sorted(set(ta.files) | set(tb.files)):
        same = k in ta.files and k in tb.files and np.array_equal(np.asarray(ta[k]), np.asarray(tb[k]))
        ok &= same
        print(f"trace {k}: {'same' if same else 'DIFFERENT'}")
    la = strip(json.load(open(f"{da}/{na}.json.law.json")))
    lb = strip(json.load(open(f"{db}/{nb}.json.law.json")))
    same = la == lb
    ok &= same
    print(f"checkpoints ({len(la['checkpoints'])}): {'same' if same else 'DIFFERENT'}")
    print("K-C1", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
