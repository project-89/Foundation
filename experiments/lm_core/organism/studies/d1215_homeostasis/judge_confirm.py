"""11.215's H-CONFIRM-dev and H-CONFIRM-fresh (11.214's lines as amended in 11.215: without the retrodiction clause),
applied to the fourteen 64-back runs. Written on 2026-11-10 before any 64-back output was read; the readings below
are fixed here, not after the values.

  the committed prediction (DESIGN 11.215, commit 4deb0bc6d): at P_c = 120 per combination C64d's mean is 0.814, with
  the 90% prediction interval [0.730, 0.899].
  H-CONFIRM-dev: C64d's mean lies inside the committed interval and is at least 0.70, and every run is valid.
  H-CONFIRM-fresh: C64f's mean lies inside the development interval and is at least 0.72; at least 6 of 8 runs reach
  0.65; at most 2 of 8 are over the slot line.

READINGS.
  A run's accuracy is its target accuracy at the end of training: the checkpoint with P = P_c in NAME.json.law.json
  (it must equal NAME.json's own eval).
  Valid is judge_1214.valid at that checkpoint: slots in use at most 120 of 128, nulls (the larger of shuffled and
  frozen targets) at most 0.35, contexts and fillers at least 0.95.
  Over the slot line: slots in use above 120 of 128 at that checkpoint.
  A mean is the plain mean over the cell's runs (6 for C64d: seeds 105 and 106, tags 0 to 2; 8 for C64f: seeds 1301 to
  1308), invalid runs included (the lines name the cell's mean; an invalid run is reported and fails the dev line).
  "Inside" includes the interval's ends. The development interval is the committed one.
  Nothing is judged on a part: if a run of a cell is missing, that cell's line is "not complete".
Reported beside the lines, with no line of their own: each run's accuracy and validity at the checkpoints 48 and 96,
the cell's spread, and the mean's distance from the prediction.

usage: judge_confirm.py RUNS64_DIR [OUT_JSON] [--pc N]   (--pc is for testing the script on other files; the judging
uses 120)"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1213_law")]
from judge_1214 import valid  # noqa: E402

PRED, LO, HI = 0.814, 0.730, 0.899
DEV = [f"C64d_{s}_t{t}" for s in (105, 106) for t in (0, 1, 2)]
FRESH = [f"C64f_{s}" for s in range(1301, 1309)]


def read_run(runs_dir, name, pc):
    f = os.path.join(runs_dir, name + ".json")
    if not (os.path.exists(f) and os.path.exists(f + ".law.json")):
        return None
    run, law = json.load(open(f)), json.load(open(f + ".law.json"))
    cks = {int(c["P"]): c for c in law["checkpoints"]}
    if pc not in cks:
        return None
    end = cks[pc]
    assert int(run["depth"]) == int(law["depth"]) and int(run["per_combo"]) == pc, name
    assert abs(run["eval"]["target"] - end["eval"]["target"]) < 1e-12, name
    ok, nl = valid(end)
    row = {"name": name, "acc": float(end["eval"]["target"]), "valid": bool(ok), "in_use": int(end["in_use"]),
           "nulls": float(nl), "context": float(end["eval"]["context"]),
           "filler": float(end["eval"].get("filler", 1.0)), "over_slots": bool(end["in_use"] > 120), "earlier": {}}
    for P in sorted(cks):
        if P != pc:
            o, n = valid(cks[P])
            row["earlier"][P] = {"acc": float(cks[P]["eval"]["target"]), "valid": bool(o),
                                 "in_use": int(cks[P]["in_use"]), "nulls": float(n)}
    return row


def show(row):
    e = ", ".join(f"P{P} {v['acc']:.3f}{'' if v['valid'] else ' INVALID'} (slots {v['in_use']})"
                  for P, v in row["earlier"].items())
    return (f"  {row['name']}: {row['acc']:.3f}{'' if row['valid'] else ' INVALID'} (slots {row['in_use']}, nulls "
            f"{row['nulls']:.2f}, contexts {row['context']:.3f}, fillers {row['filler']:.3f}); earlier: {e}")


def main(argv):
    pc = 120
    if "--pc" in argv:
        i = argv.index("--pc")
        pc, argv = int(argv[i + 1]), argv[:i] + argv[i + 2:]
    runs_dir = argv[0]
    out_json = argv[1] if len(argv) > 1 else None
    out, res = [f"11.215: H-CONFIRM on the 64-back runs (P_c {pc}; prediction {PRED:.3f}, interval [{LO:.3f}, {HI:.3f}])"], {}
    for cell, names in (("C64d", DEV), ("C64f", FRESH)):
        rows = [read_run(runs_dir, n, pc) for n in names]
        have = [r for r in rows if r is not None]
        out.append(f"{cell}: {len(have)} of {len(names)} runs")
        out += [show(r) for r in have]
        if len(have) < len(names):
            out.append(f"H-CONFIRM-{'dev' if cell == 'C64d' else 'fresh'}: not complete")
            res[cell] = {"complete": False, "runs": have}
            continue
        acc = np.array([r["acc"] for r in have])
        mean, sd = float(acc.mean()), float(acc.std(ddof=1))
        inside = LO <= mean <= HI
        out.append(f"  mean {mean:.3f} (sd {sd:.3f}; min {acc.min():.3f}, max {acc.max():.3f}); mean minus the "
                   f"prediction {mean - PRED:+.3f}; inside the interval: {'yes' if inside else 'no'}")
        if cell == "C64d":
            all_valid = all(r["valid"] for r in have)
            parts = {"inside": inside, "at_least_0.70": mean >= 0.70, "every_run_valid": all_valid}
            out.append(f"H-CONFIRM-dev: inside {'yes' if inside else 'no'}; mean at least 0.70 "
                       f"{'yes' if mean >= 0.70 else 'no'}; every run valid {'yes' if all_valid else 'no'}: "
                       f"{'HOLDS' if all(parts.values()) else 'FAILS'}")
        else:
            reach = int((acc >= 0.65).sum())
            over = int(sum(r["over_slots"] for r in have))
            parts = {"inside": inside, "at_least_0.72": mean >= 0.72, "six_reach_0.65": reach >= 6,
                     "at_most_two_over_slots": over <= 2}
            out.append(f"H-CONFIRM-fresh: inside {'yes' if inside else 'no'}; mean at least 0.72 "
                       f"{'yes' if mean >= 0.72 else 'no'}; runs reaching 0.65: {reach} of 8 (asked 6); over the slot "
                       f"line: {over} of 8 (at most 2); invalid runs (reported): "
                       f"{sum(not r['valid'] for r in have)}: {'HOLDS' if all(parts.values()) else 'FAILS'}")
        res[cell] = {"complete": True, "mean": mean, "sd": sd, "parts": parts, "holds": bool(all(parts.values())),
                     "runs": have}
    print("\n".join(out))
    if out_json:
        json.dump({"pc": pc, "prediction": PRED, "interval": [LO, HI], "cells": res}, open(out_json, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
