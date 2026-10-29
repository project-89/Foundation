"""d350's preregistered rule (DESIGN 11.122), applied once to the development results.

Part A, the transfer world (K = 8), per echo arm in arms_transfer.txt, seeds 105-108:
  E1 (transfer)   "same" B held out >= 0.85 on at least 3 of 4 seeds (d349's O1 line);
  E2 (signature)  "other" B held out <= 0.15 on at least 3 of 4 seeds (d349's O2 line);
  E3 (no harm)    "same" A >= 0.95, B trained >= 0.90, context cues >= 0.95, every seed;
  E4 (nulls)      "same" SHUFFLED and FROZEN B trained <= 0.40, every seed.
  Printed alongside: d348's FS9R (no echo) and d349's oracle chord 1.0 (the ceiling).
Part C, the new cue (newcue_world.py), per pair of arms (X without, X_E with the echo), seeds 105-108:
  N1 (faster)     with the echo, C's evaluated accuracy after 2 blocks (2 trials per context) is at least 0.20 above the
                  arm without it, on at least 3 of 4 seeds;
  N2 (old cues)   with the echo, A and B after the last block >= 0.90 on every seed.
  Reported: C's whole curve, both arms.
Part B, the K-context world (K = 32, 128 per combination), per echo arm in arms_k32.txt, seeds 105-108:
  K1 (scale)      targets >= 0.85 on at least 3 of 4 seeds;
  reported: the first eighth at >= 0.85, memories per target and registers in use, beside d349's chord 0 and chord 1.0.
usage: python3 judge_d350.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
SEEDS = [105, 106, 107, 108]


def arms(name):
    path = os.path.join(here, name)
    return [line.split("|", 1)[0] for line in open(path) if line.strip()] if os.path.exists(path) else []


def load(*p):
    return json.load(open(os.path.join(*p)))


print("== Part A: the transfer world, K = 8")
d348 = os.path.join(here, "../d348_transfer/results")
d349 = os.path.join(here, "../d349_oracle/results/transfer")
for label, base, prefix in (("no echo (d348 FS9R)", d348, "FS9R"), ("oracle chord 1.0 (d349)", d349, "FS9R_C10")):
    try:
        R = {(p, s): load(base, f"{prefix}_{p}_{s}.json") for p in ("same", "other") for s in SEEDS}
        print(f"  {label}: same B held " + " ".join(f"{R[('same', s)]['eval']['B_held']:.3f}" for s in SEEDS)
              + "; other B held " + " ".join(f"{R[('other', s)]['eval']['B_held']:.3f}" for s in SEEDS))
    except FileNotFoundError:
        print(f"  {label}: not found")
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

print("== Part C: a new cue (K = 8)")
nc = arms("arms_newcue.txt")
for arm in [a for a in nc if not a.endswith("_E")]:
    pair = arm + "_E"
    if pair not in nc:
        continue
    R0 = {s: load(rdir, "newcue", f"{arm}_{s}.json") for s in SEEDS}
    R1 = {s: load(rdir, "newcue", f"{pair}_{s}.json") for s in SEEDS}
    at = lambda R, s, b, k="C": next(x[k] for x in R[s]["curve"] if x["block"] == b)
    last = max(x["block"] for x in R1[SEEDS[0]]["curve"])
    gain2 = np.array([at(R1, s, 2) - at(R0, s, 2) for s in SEEDS])
    old = np.array([min(at(R1, s, last, "A"), at(R1, s, last, "B")) for s in SEEDS])
    for s in SEEDS:
        print(f"  seed {s}: C by block, {arm} " + " ".join(f"{x['C']:.2f}" for x in R0[s]["curve"])
              + f" | {pair} " + " ".join(f"{x['C']:.2f}" for x in R1[s]["curve"])
              + f"; stage 1 {R0[s]['stage1_last_quarter']:.2f} / {R1[s]['stage1_last_quarter']:.2f}")
    print(f"    N1 C after 2 blocks with the echo >= without + 0.20 on >= 3/4: "
          f"{'yes' if int(np.sum(gain2 >= 0.20)) >= 3 else 'NO'} (gains " + " ".join(f"{x:+.2f}" for x in gain2) + ")")
    print(f"    N2 A and B after the last block >= 0.90 every seed (echo arm): {'yes' if bool(np.all(old >= 0.90)) else 'NO'}"
          + " (" + " ".join(f"{x:.2f}" for x in old) + ")")

print("== Part B: the K-context world, K = 32, 128 per combination")
d349k = os.path.join(here, "../d349_oracle/results/k32")
for label, base, names in (("d349", d349k, ["FS4R_C0", "FS4R_C10", "FS9R_C0", "FS9R_C10"]), ("d350", os.path.join(rdir, "k32"), arms("arms_k32.txt"))):
    for arm in names:
        try:
            R = {s: load(base, f"{arm}_{s}.json") for s in SEEDS}
        except FileNotFoundError:
            print(f"  {label} {arm}: not found")
            continue
        t = np.array([R[s]["eval"]["target"] for s in SEEDS])
        mem = [max(R[s]["memories_per_target"].values()) for s in SEEDS]
        first = []
        for s in SEEDS:
            c = np.asarray(R[s]["train_curve"], float)
            e = [c[k * len(c) // 8:(k + 1) * len(c) // 8].mean() for k in range(8)]
            first.append(next((k + 1 for k, x in enumerate(e) if x >= 0.85), None))
        print(f"  {label} {arm}: targets " + " ".join(f"{x:.3f}" for x in t) + f" (mean {t.mean():.3f}); memories/target "
              + " ".join(str(int(x)) for x in mem) + "; in use " + " ".join(str(R[s]["in_use"]) for s in SEEDS)
              + "; first eighth >= 0.85: " + " ".join(str(x) for x in first))
        if label == "d350":
            print(f"    K1 targets >= 0.85 on >= 3/4: {'yes' if int(np.sum(t >= 0.85)) >= 3 else 'NO'}")
