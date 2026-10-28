"""d335's preregistered choice rule (DESIGN 11.114), applied once to the calibration's results; writes chosen.json.

Arms F2 (11.111; its results are d333's, d334's and d332's: the same code path), FG and FGS (d335). An arm QUALIFIES if
  K = 8 (seeds 105, 106, 111, 112; 384 per combination): targets >= 0.85 on at least 3 of 4;
  stage 2's world (seeds 105-108; 192 per combination): targets >= 0.85 on at least 3 of 4, P/Q >= 0.95 on every seed,
      SHUFFLED and FROZEN targets <= 0.70 on every seed;
  the Gate (seeds 101-104): R1-R4 on every seed, R5 on at least 3 of 4, A after B >= 0.98 and the chain's single hops in
      life >= 0.85 on every seed, every control <= 0.55 on every seed.
Among the qualifiers the one with the highest K = 8 mean is chosen; within 0.01, the one with the fewer mean pairs per
combination to 0.9 (training target accuracy averaged over a sixteenth of training; a run that never reaches 0.9 counts
400). If no arm qualifies, chosen.json says so and d336 does not run.
usage: python3 choose_d335.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
arms = [("F2", None)]
for line in open(os.environ.get("ARMS_FILE", os.path.join(here, "arms.txt"))):
    if line.strip():
        name, extra = line.rstrip("\n").split("|", 1)
        arms.append((name, json.loads("{" + extra + "}")))
KSEEDS, WSEEDS, GSEEDS = [105, 106, 111, 112], [105, 106, 107, 108], [101, 102, 103, 104]
CTRL_KEYS = ("frozen_A", "frozen_B", "shuffled_A", "shuffled_B", "frozen_new_rule")


def paths(arm):
    if arm == "F2":
        kw = {s: os.path.join(here, "..", "d333_learning_time" if s < 109 else "d334_k16", "results", "kworld",
                              f"F2_K8_{s}.json") for s in KSEEDS}
        w = {s: os.path.join(here, "..", "d332_facilitation", "results", "world", f"F2_{s}.json") for s in WSEEDS}
        g = os.path.join(here, "..", "d332_facilitation", "results", "gate")
    else:
        kw = {s: os.path.join(rdir, "kworld", f"{arm}_K8_{s}.json") for s in KSEEDS}
        w = {s: os.path.join(rdir, "world", f"{arm}_{s}.json") for s in WSEEDS}
        g = os.path.join(rdir, "gate")
    return kw, w, g


def pairs_to(r, bar=0.9):
    c = np.asarray(r["train_curve"], float)
    n, combos = len(c), 2 * r["K"]
    w = max(1, n // 16)
    m = np.convolve(c, np.ones(w) / w, mode="valid")
    hit = np.flatnonzero(m >= bar)
    return (hit[0] + w) / combos if len(hit) else 400.0


summary = []
for name, extra in arms:
    kp, wp, gdir = paths(name)
    KW = {s: json.load(open(kp[s])) for s in KSEEDS}
    W = {s: json.load(open(wp[s])) for s in WSEEDS}
    k8 = np.array([KW[s]["eval"]["target"] for s in KSEEDS])
    p9 = np.array([pairs_to(KW[s]) for s in KSEEDS])
    t = np.array([W[s]["eval"]["target"] for s in WSEEDS])
    pq = np.array([W[s]["eval"]["context"] for s in WSEEDS])
    nulls = np.array([[W[s]["shuffled"]["target"], W[s]["frozen"]["target"]] for s in WSEEDS])
    R = {}
    for s in GSEEDS:
        for part in ("life", "controls"):
            R[(part, s)] = json.load(open(os.path.join(gdir, f"{name}_R64_W64_{part}_{s}.json")))
    rungs = {s: gate.seed_rungs(R, s) for s in GSEEDS}
    count = lambda k: sum(bool(rungs[s].get(k, False)) for s in GSEEDS)
    ab = min(R[("life", s)]["A_after_B"] for s in GSEEDS)
    hop = min(R[("life", s)]["chain_in_life_hop"] for s in GSEEDS)
    ctrl = max(R[("controls", s)][k] for s in GSEEDS for k in CTRL_KEYS)
    lines = {
        "K = 8 targets >= 0.85 on >= 3/4": int(np.sum(k8 >= 0.85)) >= 3,
        "world targets >= 0.85 on >= 3/4, P/Q >= 0.95 every seed, nulls <= 0.70":
            int(np.sum(t >= 0.85)) >= 3 and bool(np.all(pq >= 0.95)) and bool(np.all(nulls <= 0.70)),
        "Gate R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, hops >= 0.85, controls <= 0.55":
            all(count(k) == 4 for k in ("R1", "R2", "R3", "R4")) and count("R5") >= 3 and ab >= 0.98 and hop >= 0.85
            and ctrl <= 0.55,
    }
    print(f"== {name}")
    print("  K = 8 targets " + " ".join(f"{x:.3f}" for x in k8) + f" (mean {k8.mean():.3f}); pairs per combination to "
          "0.9 " + " ".join("never" if x >= 400 else f"{x:.0f}" for x in p9))
    print("  world targets " + " ".join(f"{x:.3f}" for x in t) + f", P/Q min {pq.min():.3f}, nulls max {nulls.max():.3f}")
    print(f"  Gate R1-R5 {[count(k) for k in ('R1', 'R2', 'R3', 'R4', 'R5')]}/4, A after B min {ab:.3f}, hops min "
          f"{hop:.3f}, largest control {ctrl:.3f}")
    for k, v in lines.items():
        print(f"    {k}: {'yes' if v else 'NO'}")
    summary.append((name, extra, all(lines.values()), float(k8.mean()), float(p9.mean())))
qual = [a for a in summary if a[2]]
if not qual:
    choice = {"chosen": None, "reason": "no arm qualifies on development; d336 does not run"}
else:
    best = max(qual, key=lambda a: a[3])
    close = [a for a in qual if best[3] - a[3] <= 0.01]
    best = min(close, key=lambda a: a[4])
    choice = {"chosen": best[0], "extra": best[1], "k8_mean": best[3], "pairs_to_0.9": best[4],
              "qualifiers": [a[0] for a in qual]}
    if best[0] == "F2":
        choice["extra"] = {"context_mode": "gain", "gain_split": "crossing", "gain_rule": "distance",
                           "imprint": "recruited", "context_gain": 0.4, "context_leak": 0.7, "gain_dead": 0.4,
                           "gain_up": 0.4, "fit_dead": 0.3}
json.dump(choice, open(os.environ.get("CHOSEN_OUT", os.path.join(here, "chosen.json")), "w"), indent=1)
print("CHOICE:", json.dumps(choice))
