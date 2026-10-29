"""d346's preregistered rule (DESIGN 11.118), applied once to the development results; writes chosen.json.

Arms FS9 and FS4 (arms.txt). For each arm:
  E1  K = 32 (seeds 105-108; 512 per combination): evaluation targets >= 0.85 on at least 3 of 4.
  E2  K = 32: SHUFFLED and FROZEN targets <= 0.40 on every seed whose targets are >= 0.85.
  E3  K = 32: memories per target (registers answering each target cue in the evaluation) <= 16 on every seed.
  E4  K = 32: no collapse on any seed (the last eighth of the training curve at least its best eighth - 0.10).
  E5  K = 32: context cues >= 0.95 on every seed.
  E6  K = 8 (seeds 105, 106, 111, 112; 384 per combination): targets >= 0.85 on at least 3 of 4.
  E7  stage 2's world (seeds 105-108): targets >= 0.85 on at least 3 of 4, P/Q >= 0.95 on every seed, SHUFFLED and
      FROZEN targets <= 0.70 on every seed (d335's line).
  E8  the Gate (seeds 101-104): R1-R4 on every seed, R5 on at least 3 of 4, A after B >= 0.98 and the chain's single
      hops in life >= 0.85 on every seed, every control <= 0.55 on every seed (d335's line).
An arm QUALIFIES if E1-E8 all hold. Among the qualifiers the one with the highest K = 32 mean target is chosen; within
0.01, the one with the fewer registers in use at K = 32 (mean over seeds). If none qualifies, chosen.json says so.
Reported, no rule: the multi-lit share of outcomes at K = 32, registers in use, the K = 8 and world means.
usage: python3 judge_d346.py RESULTS_DIR [ARMS_FILE]   (d346b: arms_d346b.txt; the rule is unchanged)"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
arms = []
for line in open(os.path.join(here, sys.argv[2] if len(sys.argv) > 2 else "arms.txt")):
    if line.strip():
        name, extra = line.rstrip("\n").split("|", 1)
        arms.append((name, json.loads("{" + extra + "}")))
K32, K8, WSEEDS, GSEEDS = [105, 106, 107, 108], [105, 106, 111, 112], [105, 106, 107, 108], [101, 102, 103, 104]
CTRL_KEYS = ("frozen_A", "frozen_B", "shuffled_A", "shuffled_B", "frozen_new_rule")


def collapsed(r):
    c = np.asarray(r["train_curve"], float)
    e = [c[k * len(c) // 8:(k + 1) * len(c) // 8].mean() for k in range(8)]
    return e[-1] < max(e) - 0.10, e


summary = []
for name, extra in arms:
    A = {s: json.load(open(os.path.join(rdir, "kworld", f"{name}_K32_{s}.json"))) for s in K32}
    B = {s: json.load(open(os.path.join(rdir, "kworld", f"{name}_K8_{s}.json"))) for s in K8}
    W = {s: json.load(open(os.path.join(rdir, "world", f"{name}_{s}.json"))) for s in WSEEDS}
    t32 = np.array([A[s]["eval"]["target"] for s in K32])
    sh = np.array([A[s]["shuffled"]["target"] for s in K32])
    fr = np.array([A[s]["frozen"]["target"] for s in K32])
    mem = np.array([max(A[s]["memories_per_target"].values()) for s in K32])
    col = [collapsed(A[s]) for s in K32]
    c32 = np.array([A[s]["eval"]["context"] for s in K32])
    use = np.array([A[s]["in_use"] for s in K32])
    multi = np.array([A[s]["stats"].get("outcome_lit_multi", 0) / max(A[s]["stats"].get("outcome_lit", 1), 1) for s in K32])
    t8 = np.array([B[s]["eval"]["target"] for s in K8])
    t = np.array([W[s]["eval"]["target"] for s in WSEEDS])
    pq = np.array([W[s]["eval"]["context"] for s in WSEEDS])
    nulls = np.array([[W[s]["shuffled"]["target"], W[s]["frozen"]["target"]] for s in WSEEDS])
    R = {}
    for s in GSEEDS:
        for part in ("life", "controls"):
            R[(part, s)] = json.load(open(os.path.join(rdir, "gate", f"{name}_R64_W64_{part}_{s}.json")))
    rungs = {s: gate.seed_rungs(R, s) for s in GSEEDS}
    count = lambda k: sum(bool(rungs[s].get(k, False)) for s in GSEEDS)
    ab = min(R[("life", s)]["A_after_B"] for s in GSEEDS)
    hop = min(R[("life", s)]["chain_in_life_hop"] for s in GSEEDS)
    ctrl = max(R[("controls", s)][k] for s in GSEEDS for k in CTRL_KEYS)
    good = t32 >= 0.85
    lines = {
        "E1 K = 32 targets >= 0.85 on >= 3/4": int(good.sum()) >= 3,
        "E2 K = 32 shuffled and frozen <= 0.40 where targets >= 0.85": bool(np.all((sh[good] <= 0.40) & (fr[good] <= 0.40))),
        "E3 K = 32 memories per target <= 16 every seed": bool(np.all(mem <= 16)),
        "E4 K = 32 no collapse": not any(c for c, _ in col),
        "E5 K = 32 context cues >= 0.95 every seed": bool(np.all(c32 >= 0.95)),
        "E6 K = 8 targets >= 0.85 on >= 3/4": int(np.sum(t8 >= 0.85)) >= 3,
        "E7 world targets >= 0.85 on >= 3/4, P/Q >= 0.95 every seed, nulls <= 0.70":
            int(np.sum(t >= 0.85)) >= 3 and bool(np.all(pq >= 0.95)) and bool(np.all(nulls <= 0.70)),
        "E8 Gate R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, hops >= 0.85, controls <= 0.55":
            all(count(k) == 4 for k in ("R1", "R2", "R3", "R4")) and count("R5") >= 3 and ab >= 0.98 and hop >= 0.85
            and ctrl <= 0.55,
    }
    print(f"== {name}")
    print("  K = 32 targets " + " ".join(f"{x:.3f}" for x in t32) + f" (mean {t32.mean():.3f}); shuffled "
          + " ".join(f"{x:.2f}" for x in sh) + "; frozen " + " ".join(f"{x:.2f}" for x in fr))
    print("    memories per target (max of the two) " + " ".join(str(int(x)) for x in mem) + "; context cues "
          + " ".join(f"{x:.3f}" for x in c32) + "; in use " + " ".join(str(int(x)) for x in use)
          + "; multi-lit " + " ".join(f"{x:.3f}" for x in multi))
    for s, (c, e) in zip(K32, col):
        print(f"    seed {s} eighths " + " ".join(f"{x:.2f}" for x in e) + (" COLLAPSE" if c else ""))
    print("  K = 8 targets " + " ".join(f"{x:.3f}" for x in t8) + f" (mean {t8.mean():.3f})")
    print("  world targets " + " ".join(f"{x:.3f}" for x in t) + f", P/Q min {pq.min():.3f}, nulls max {nulls.max():.3f}")
    print(f"  Gate R1-R5 {[count(k) for k in ('R1', 'R2', 'R3', 'R4', 'R5')]}/4, A after B min {ab:.3f}, hops min "
          f"{hop:.3f}, largest control {ctrl:.3f}")
    for k, v in lines.items():
        print(f"    {k}: {'yes' if v else 'NO'}")
    summary.append({"arm": name, "extra": extra, "qualifies": all(lines.values()), "k32_mean": float(t32.mean()),
                    "in_use_mean": float(use.mean()), "lines": lines})

qual = [a for a in summary if a["qualifies"]]
if qual:
    best = max(a["k32_mean"] for a in qual)
    near = [a for a in qual if a["k32_mean"] >= best - 0.01]
    chosen = min(near, key=lambda a: a["in_use_mean"])
    out = {"chosen": chosen["arm"], "extra": chosen["extra"], "k32_mean": chosen["k32_mean"],
           "in_use_mean": chosen["in_use_mean"], "qualifiers": [a["arm"] for a in qual]}
else:
    out = {"chosen": None, "qualifiers": []}
print("CHOICE:", json.dumps(out))
with open(os.path.join(rdir, "chosen.json"), "w") as f:
    json.dump(out, f, indent=1)
