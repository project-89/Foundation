#!/usr/bin/env python3
"""d282 scoring (DESIGN 11.61), written before any learning run with the encoding feedback gate.

  gate     the development wave's gate: the fresh wave runs only if physical selection with the decoupled gap (gap
           before every competition) reaches accuracy >= 0.90 on 96 cues at 448 registers on at least 3 of the 4
           development seeds 101-104. Exit status 0 = open, 1 = closed. Writes results/gate_d282.txt.
  claims   the preregistered claim on fresh seeds 281-288 (each bar must hold on >= 7 of 8 seeds):
             C1  accuracy on A96 >= 0.90
             C2  the shuffled-reward null on A96 <= 0.35
             C3  accuracy - null >= 0.50 (same seed)
           PASS iff C1, C2 and C3 all hold. Writes results/claims_d282.txt.
  report   a table of every result file present.
usage: score_d282.py gate|claims|report [--results DIR]"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ARM = "physical-decoupled-every-fb0"
DEV, FRESH = (101, 102, 103, 104), tuple(range(281, 289))
GATE_ACC, GATE_SEEDS = 0.90, 3
C1, C2, C3, NEED = 0.90, 0.35, 0.50, 7


def load(results, name):
    path = os.path.join(results, f"train_{name}.json")
    return json.load(open(path)) if os.path.exists(path) else None


def no_accept(d):
    return d["stats"]["no_accept"] / max(d["stats"]["searches"], 1)


def gate(results):
    rows = [(s, load(results, f"{ARM}_A96_{s}")) for s in DEV]
    lines = [f"d282 gate (DESIGN 11.61): {ARM}, A96, 448 registers, width 64; open iff acc >= {GATE_ACC} on >= "
             f"{GATE_SEEDS} of {len(DEV)} dev seeds"]
    ok = 0
    for s, d in rows:
        if d is None or "acc" not in d:
            lines.append(f"  seed {s}: missing")
            continue
        ok += d["acc"] >= GATE_ACC
        lines.append(f"  seed {s}: acc {d['acc']:.3f}  train {d['train_success']:.3f}  no_accept {no_accept(d):.3f}  "
                     f"in use {d['in_use']}  {d['train_seconds'] / 3600:.2f} h")
    opened = ok >= GATE_SEEDS
    lines.append(f"  {ok} of {len(DEV)} seeds at or above {GATE_ACC}: gate {'OPEN' if opened else 'CLOSED'}")
    open(os.path.join(results, "gate_d282.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return opened


def claims(results):
    lines = [f"d282 claims (DESIGN 11.61, preregistered): {ARM}, A96, 448 registers, width 64, fresh seeds "
             f"{FRESH[0]}-{FRESH[-1]}; each bar on >= {NEED} of {len(FRESH)}"]
    c1 = c2 = c3 = 0
    for s in FRESH:
        a, z = load(results, f"{ARM}_A96_{s}"), load(results, f"{ARM}_shuffled_A96_{s}")
        acc = a["acc"] if a and "acc" in a else None
        null = z["acc"] if z and "acc" in z else None
        c1 += acc is not None and acc >= C1
        c2 += null is not None and null <= C2
        c3 += acc is not None and null is not None and acc - null >= C3
        extra = (f"  train {a['train_success']:.3f}  no_accept {no_accept(a):.3f}  in use {a['in_use']}"
                 if a and "acc" in a else "")
        lines.append(f"  seed {s}: acc {acc if acc is None else round(acc, 3)}  null "
                     f"{null if null is None else round(null, 3)}{extra}")
    verdict = c1 >= NEED and c2 >= NEED and c3 >= NEED
    lines.append(f"  C1 acc >= {C1}: {c1}/{len(FRESH)}   C2 null <= {C2}: {c2}/{len(FRESH)}   "
                 f"C3 acc - null >= {C3}: {c3}/{len(FRESH)}")
    lines.append(f"  CLAIM {'PASSES' if verdict else 'FAILS'}")
    open(os.path.join(results, "claims_d282.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return verdict


def report(results):
    for path in sorted(glob.glob(os.path.join(results, "train_*.json"))):
        d = json.load(open(path))
        print(f"{os.path.basename(path)[6:-5]:<48} acc {d.get('acc', float('nan')):.3f}  train "
              f"{d['train_success']:.3f}  no_accept {no_accept(d):.3f}  resets/search "
              f"{d['stats']['resets'] / max(d['stats']['searches'], 1):.2f}  in use {d['in_use']}  "
              f"{d['train_seconds'] / 3600:.2f} h")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=("gate", "claims", "report"))
    p.add_argument("--results", default=os.path.join(HERE, "results"))
    a = p.parse_args()
    if a.cmd == "gate":
        sys.exit(0 if gate(a.results) else 1)
    if a.cmd == "claims":
        claims(a.results)
    else:
        report(a.results)


if __name__ == "__main__":
    main()
