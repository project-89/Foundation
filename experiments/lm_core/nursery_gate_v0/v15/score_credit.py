#!/usr/bin/env python3
"""d130: score the substrate-credit suites (chaining R6, compositional generalization G1/G2) side by side for the
physics learner and the notebook twins (same tag). G1: action = f1; G2: action = (f1 + f2) mod 4 on 6 held-out
combinations (10 trained). Chain: x -> o (consequence revealed, written only into the substrate) then o -> a (rewarded);
the chained test presents x and scores a(o(x)), which was never trained.
argv: TAG CLASS [CLASS ...]"""
import json, os, sys  # noqa: E401
import numpy as np
DEV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v09", "artifacts", "v014_dev")
SEEDS = tuple(int(x) for x in os.environ.get("SCORE_SEEDS", "101,102,103,104").split(","))


def load(tag, cls, suite, seed):
    p = os.path.join(DEV, tag, f"{cls}_{suite}_{seed}.json")
    return json.load(open(p))["result"] if os.path.exists(p) else None


def row(vals):
    v = [x for x in vals if x is not None]
    return " ".join("  -  " if x is None else f"{x:.3f}" for x in vals) + (f" | mean {np.mean(v):.3f}" if v else "")


def main():
    tag, classes = sys.argv[1], sys.argv[2:]
    for cls in classes:
        print(f"\n## {cls} ({tag})")
        for g in ("G1", "G2"):
            d = [load(tag, cls, g, s) for s in SEEDS]
            print(f"{g} held-out (test_after)  ", row([x["test_after"] if x else None for x in d]))
            print(f"{g} trained (train_after)  ", row([x["train_after"] if x else None for x in d]))
        d = [load(tag, cls, "chain", s) for s in SEEDS]
        for var, key in (("CHAIN", "chained_x_to_a"), ("CHAIN", "B_prime_o_to_a"), ("A_ONLY", "chained_x_to_a"),
                         ("B_ONLY", "chained_x_to_a")):
            print(f"chain {var:6s} {key:15s}", row([x[var][key] if x else None for x in d]))


if __name__ == "__main__":
    main()
