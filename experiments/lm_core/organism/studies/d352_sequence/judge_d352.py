"""d352's preregistered rule (DESIGN 11.124), applied once to the development results.

Per seed (105-108), for the arm with the echo (FS4R_E) and without (FS4R), targets 1-5 arriving one at a time:
  blocks(t) = blocks of one trial per context until target t reaches 0.9 (13 if never within 12).
  S1 (cheap new cues) with the echo, the mean of blocks(t) over targets 2-5 <= 2 on at least 3 of 4 seeds;
  S2 (sharing is the cause) with the echo, a new cue's accuracy after its FIRST block (one trial per context),
     averaged over targets 2-5, is at least 0.20 above the arm without, on at least 3 of 4 seeds;
  S3 (old cues live) with the echo, every target's final accuracy >= 0.85 on at least 3 of 4 seeds.
Reported, no rule: blocks(t) and errors(t) for every target, both arms (errors: failures on the new cue while it is
learned, against the ideal search's bounds 3 n = 12 with a shared class state and 3 K = 48 without).
usage: python3 judge_d352.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

rdir = sys.argv[1]
SEEDS = [105, 106, 107, 108]
R = {(a, s): json.load(open(os.path.join(rdir, f"{a}_{s}.json"))) for a in ("FS4R", "FS4R_E") for s in SEEDS}


def blocks(r):
    return [13 if x["blocks_to_0.9"] is None else x["blocks_to_0.9"] for x in r["targets"]]


def first(r):
    return [x["curve"][1] if len(x["curve"]) > 1 else x["curve"][0] for x in r["targets"]]


s1, s2, s3 = [], [], []
for s in SEEDS:
    e, n = R[("FS4R_E", s)], R[("FS4R", s)]
    be, bn = blocks(e), blocks(n)
    fe, fn = first(e), first(n)
    print(f"seed {s}: target 0 last quarter echo {e['target0_last_quarter']:.2f} / without {n['target0_last_quarter']:.2f}")
    print(f"  blocks to 0.9 (targets 1-5): echo {be} | without {bn}")
    print(f"  errors while learning:       echo {[x['errors'] for x in e['targets']]} | without {[x['errors'] for x in n['targets']]}")
    print(f"  after the first block:       echo {[round(x, 2) for x in fe]} | without {[round(x, 2) for x in fn]}")
    print(f"  final, every target:         echo {[round(v, 2) for v in e['final'].values()]} | without {[round(v, 2) for v in n['final'].values()]}")
    s1.append(float(np.mean(be[1:])) <= 2.0)
    s2.append(float(np.mean(fe[1:]) - np.mean(fn[1:])) >= 0.20)
    s3.append(min(e["final"].values()) >= 0.85)
print(f"S1 with the echo, mean blocks to 0.9 over targets 2-5 <= 2 on >= 3/4: {'yes' if sum(s1) >= 3 else 'NO'} ({s1})")
print(f"S2 with the echo, first-block accuracy (targets 2-5) >= without + 0.20 on >= 3/4: {'yes' if sum(s2) >= 3 else 'NO'} ({s2})")
print(f"S3 with the echo, every target's final accuracy >= 0.85 on >= 3/4: {'yes' if sum(s3) >= 3 else 'NO'} ({s3})")
