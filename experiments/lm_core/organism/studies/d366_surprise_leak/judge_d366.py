"""d366 readings (DESIGN 11.137; development, no claim): the surprise unit leaking in time (surprise_tau 8), on d365's
seeds 109-116 and world, against d365's runs (archived): CBP_T against FS4RX_CBP (the leak alone), CBP_OT against
FS4RX_CBP and CBP_O, CBP_OST against FS4RX_CBP and CBP_OS. Reported per arm: errors and their ratio to the baseline,
target 0's final accuracy and its paired difference from the baseline (mean, range, seeds losing more than 0.05), the
targets 1-5 final mean, the new targets reaching 0.9, and the gate openings on target 0's trials during the new targets'
learning.
The readings, written before the run:
  R1 the leak removes born open's old-cue cost: CBP_OT's mean paired target-0 difference from the baseline >= -0.03,
     at most 2 of 8 seeds losing more than 0.05, and its mean errors ratio <= 0.8;
  R2 the same for CBP_OST;
  R3 the leak alone (CBP_T): reported, no line.
usage: python3 judge_d366.py TRACE_DIR D365_TRACE_DIR"""
import json
import os
import sys

import numpy as np

tdir, bdir = sys.argv[1], sys.argv[2]
SEEDS = list(range(109, 117))


def load(path):
    d = json.load(open(path))
    gates = sum(1 for r in d["rows"] if not r["new"] and r["target"] == 0 and r["ev"].get("phys_gate_opened"))
    return {"errors": sum(t["errors"] for t in d["targets"]), "t0": d["final"]["0"],
            "later": float(np.mean([d["final"][str(j)] for j in range(1, d["T"])])),
            "reached": sum(1 for t in d["targets"] if t["blocks_to_0.9"] is not None), "gates0": gates}


base = {s: load(os.path.join(bdir, f"FS4RX_CBP_{s}.json")) for s in SEEDS}
prev = {a: {s: load(os.path.join(bdir, f"{a}_{s}.json")) for s in SEEDS} for a in ("CBP_O", "CBP_OS")}


def show(name, A):
    ratio = np.array([A[s]["errors"] / base[s]["errors"] for s in SEEDS])
    dt0 = np.array([A[s]["t0"] - base[s]["t0"] for s in SEEDS])
    dl = np.array([A[s]["later"] - base[s]["later"] for s in SEEDS])
    print(f"== {name}: errors ratio " + " ".join(f"{x:.2f}" for x in ratio) + f" (mean {ratio.mean():.2f}); reached 0.9 "
          + " ".join(str(A[s]["reached"]) for s in SEEDS) + f" (sum {sum(A[s]['reached'] for s in SEEDS)}/40)")
    print("    target 0 final " + " ".join(f"{A[s]['t0']:.2f}" for s in SEEDS) + f"; paired difference from the baseline mean "
          f"{dt0.mean():+.3f} (range {dt0.min():+.2f} to {dt0.max():+.2f}); seeds losing more than 0.05: {int(np.sum(dt0 < -0.05))}/8"
          f"; target-0 gate openings {sum(A[s]['gates0'] for s in SEEDS)}")
    print(f"    targets 1-5 final, paired difference from the baseline mean {dl.mean():+.3f}")
    return ratio.mean(), dt0.mean(), int(np.sum(dt0 < -0.05))


show("FS4RX_CBP (d365 baseline)", base)
for a in ("CBP_O", "CBP_OS"):
    show(f"{a} (d365)", prev[a])
out = {}
for arm in ("CBP_T", "CBP_OT", "CBP_OST"):
    out[arm] = show(arm, {s: load(os.path.join(tdir, f"{arm}_{s}.json")) for s in SEEDS})
for name, arm in (("R1", "CBP_OT"), ("R2", "CBP_OST")):
    r, d, n = out[arm]
    ok = d >= -0.03 and n <= 2 and r <= 0.8
    print(f"    {name} {arm}: mean target-0 difference {d:+.3f} (>= -0.03), losing seeds {n} (<= 2), errors ratio {r:.2f} (<= 0.8): "
          f"{'HOLDS: the leak removes the old-cue cost' if ok else 'does not hold'}")
