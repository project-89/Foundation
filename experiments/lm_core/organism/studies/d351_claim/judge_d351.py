"""d351's preregistered rule (DESIGN 11.123), applied once to the development results: claim bells, the readiness echo
as physics.

Part A, the transfer world (K = 8), per arm in arms_transfer.txt, seeds 105-108 (d350's lines):
  E1 "same" B held out >= 0.85 on at least 3 of 4; E2 "other" B held out <= 0.15 on at least 3 of 4;
  E3 "same" A >= 0.95, B trained >= 0.90, context cues >= 0.95, every seed; E4 "same" SHUFFLED and FROZEN B trained
  <= 0.40, every seed.
Part S, many cues in sequence (K = 16, T = 6; d352's world), per arm in arms_seq.txt against d352's FS4R (without):
  S1 mean blocks to 0.9 over targets 2-5 <= 2 on at least 3 of 4; S2 first-block accuracy (targets 2-5) at least 0.20
  above the arm without on at least 3 of 4; S3 every target's final accuracy >= 0.85 on at least 3 of 4 (d352's lines).
Part G, the Gate (seeds 101-104), per arm in arms_gate.txt against the same organism without claim bells in d346b
  (../d346_sibling/results_d346b/gate, FS4R or FS9R):
  G1 (no harm) every rung R1-R5 passes on at least as many seeds as without, A after B min >= 0.98 or no lower than
     without, hops min >= 0.85 or no lower than without, every control <= 0.55.
usage: python3 judge_d351.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
SEEDS = [105, 106, 107, 108]
GSEEDS = [101, 102, 103, 104]
CTRL_KEYS = ("frozen_A", "frozen_B", "shuffled_A", "shuffled_B", "frozen_new_rule")


def arms(name):
    path = os.path.join(here, name)
    return [line.split("|", 1)[0] for line in open(path) if line.strip()] if os.path.exists(path) else []


def load(*p):
    return json.load(open(os.path.join(*p)))


print("== Part A: the transfer world, K = 8")
for arm in arms("arms_transfer.txt"):
    R = {(p, s): load(rdir, "transfer", f"{arm}_{p}_{s}.json") for p in ("same", "other") for s in SEEDS}
    g = lambda p, k: np.array([R[(p, s)]["eval"][k] for s in SEEDS])
    sh = np.array([R[("same", s)]["shuffled"]["B_trained"] for s in SEEDS])
    fr = np.array([R[("same", s)]["frozen"]["B_trained"] for s in SEEDS])
    lines = {
        "E1 same B held >= 0.85 on >= 3/4": int(np.sum(g("same", "B_held") >= 0.85)) >= 3,
        "E2 other B held <= 0.15 on >= 3/4": int(np.sum(g("other", "B_held") <= 0.15)) >= 3,
        "E3 same A >= 0.95, B trained >= 0.90, context >= 0.95 every seed":
            bool(np.all(g("same", "A") >= 0.95) and np.all(g("same", "B_trained") >= 0.90) and np.all(g("same", "context") >= 0.95)),
        "E4 same shuffled and frozen B trained <= 0.40 every seed": bool(np.all(sh <= 0.40) and np.all(fr <= 0.40)),
    }
    print(f"== {arm}")
    for p in ("same", "other"):
        print(f"  {p}: A " + " ".join(f"{x:.3f}" for x in g(p, "A")) + "; B trained " + " ".join(f"{x:.3f}" for x in g(p, "B_trained"))
              + "; B held " + " ".join(f"{x:.3f}" for x in g(p, "B_held")) + "; context " + " ".join(f"{x:.3f}" for x in g(p, "context")))
    print("  same nulls on B trained: shuffled " + " ".join(f"{x:.2f}" for x in sh) + ", frozen " + " ".join(f"{x:.2f}" for x in fr))
    for k, v in lines.items():
        print(f"    {k}: {'yes' if v else 'NO'}")

print("== Part S: many cues in sequence (K = 16, T = 6), against d352's FS4R without the echo")
d352 = os.path.join(here, "../d352_sequence/results")


def blocks(r):
    return [13 if x["blocks_to_0.9"] is None else x["blocks_to_0.9"] for x in r["targets"]]


def first(r):
    return [x["curve"][1] if len(x["curve"]) > 1 else x["curve"][0] for x in r["targets"]]


for arm in arms("arms_seq.txt"):
    try:
        R1 = {s: load(rdir, "seq", f"{arm}_{s}.json") for s in SEEDS}
    except FileNotFoundError:
        print(f"  {arm}: not found")
        continue
    try:
        R0 = {s: load(d352, f"FS4R_{s}.json") for s in SEEDS}
    except FileNotFoundError:
        R0 = None
    s1, s2, s3 = [], [], []
    for s in SEEDS:
        b1, f1 = blocks(R1[s]), first(R1[s])
        line = f"  seed {s}: {arm} blocks to 0.9 {b1}, errors {[x['errors'] for x in R1[s]['targets']]}, first block {[round(x, 2) for x in f1]}"
        if R0 is not None:
            b0, f0 = blocks(R0[s]), first(R0[s])
            line += f" | FS4R blocks {b0}, first block {[round(x, 2) for x in f0]}"
            s2.append(float(np.mean(f1[1:]) - np.mean(f0[1:])) >= 0.20)
        print(line)
        print(f"    final every target {[round(v, 2) for v in R1[s]['final'].values()]}")
        s1.append(float(np.mean(b1[1:])) <= 2.0)
        s3.append(min(R1[s]["final"].values()) >= 0.85)
    print(f"    S1 mean blocks to 0.9 over targets 2-5 <= 2 on >= 3/4: {'yes' if sum(s1) >= 3 else 'NO'} ({s1})")
    if R0 is not None:
        print(f"    S2 first-block accuracy (targets 2-5) >= without + 0.20 on >= 3/4: {'yes' if sum(s2) >= 3 else 'NO'} ({s2})")
    print(f"    S3 every target's final accuracy >= 0.85 on >= 3/4: {'yes' if sum(s3) >= 3 else 'NO'} ({s3})")

print("== Part G: the Gate (seeds 101-104), against the same organism without claim bells (d346b)")
gdir = os.path.join(rdir, "gate")
bdir = os.path.join(here, "../d346_sibling/results_d346b/gate")


def gate_summary(path, name):
    R = {}
    for s in GSEEDS:
        for part in ("life", "controls"):
            R[(part, s)] = load(path, f"{name}_R64_W64_{part}_{s}.json")
    rungs = {s: gate.seed_rungs(R, s) for s in GSEEDS}
    count = {k: sum(bool(rungs[s].get(k, False)) for s in GSEEDS) for k in ("R1", "R2", "R3", "R4", "R5")}
    ab = min(R[("life", s)]["A_after_B"] for s in GSEEDS)
    hop = min(R[("life", s)]["chain_in_life_hop"] for s in GSEEDS)
    ctrl = max(R[("controls", s)][k] for s in GSEEDS for k in CTRL_KEYS)
    return count, ab, hop, ctrl


for arm in arms("arms_gate.txt"):
    base = arm.rsplit("_CB", 1)[0]
    try:
        c1, ab1, hop1, ctrl1 = gate_summary(gdir, arm)
    except FileNotFoundError:
        print(f"  {arm}: not found")
        continue
    try:
        c0, ab0, hop0, ctrl0 = gate_summary(bdir, base)
    except FileNotFoundError:
        c0, ab0, hop0, ctrl0 = None, None, None, None
    print(f"  {arm}: R1-R5 {[c1[k] for k in ('R1', 'R2', 'R3', 'R4', 'R5')]}/4, A after B min {ab1:.3f}, hops min {hop1:.3f}, "
          f"largest control {ctrl1:.3f}")
    if c0 is not None:
        print(f"  {base} (d346b, without): R1-R5 {[c0[k] for k in ('R1', 'R2', 'R3', 'R4', 'R5')]}/4, A after B min "
              f"{ab0:.3f}, hops min {hop0:.3f}, largest control {ctrl0:.3f}")
        ok = (all(c1[k] >= c0[k] for k in c1) and (ab1 >= 0.98 or ab1 >= ab0) and (hop1 >= 0.85 or hop1 >= hop0)
              and ctrl1 <= 0.55)
        print(f"    G1 no harm: {'yes' if ok else 'NO'}")
