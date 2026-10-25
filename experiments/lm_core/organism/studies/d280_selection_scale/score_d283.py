#!/usr/bin/env python3
"""d283 scoring (DESIGN 11.62), written before any full learning run with the Hebbian trace.

The arm: the d282 configuration (physical selection, decoupled gap before every competition, encoding feedback gate 0)
with keys learned by the Hebbian trace in a tuning window (organism.py, tuning="hebbian") instead of the computed
running average. The control: the same configuration with computed keys (the d282 arm), on the same seeds.

  gate     the development wave's gate: the fresh wave runs only if the Hebbian arm reaches accuracy >= 0.90 on 96
           cues at 448 registers on at least 3 of the 4 development seeds 101-104. Exit status 0 = open, 1 = closed.
           Writes results/gate_d283.txt.
  claims   the preregistered claim on fresh seeds 289-296:
             C1  Hebbian accuracy on A96 >= 0.90                      on >= 7 of 8 seeds
             C2  the Hebbian arm's shuffled-reward null <= 0.35       on >= 7 of 8 seeds
             C3  Hebbian accuracy - its null >= 0.50 (same seed)      on >= 7 of 8 seeds
             C4  PARITY: the mean over the 8 seeds of (Hebbian accuracy - computed accuracy, same seed) >= -0.02
           PASS iff C1-C4 all hold. Writes results/claims_d283.txt.
  report   a table of every result file present, with key purity (each cue's best in-use key match to its clean code).
usage: score_d283.py gate|claims|report [--results DIR]"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ARM = "physical-decoupled-every-fb0-hebb"
CONTROL = "physical-decoupled-every-fb0"
DEV, FRESH = (101, 102, 103, 104), tuple(range(289, 297))
GATE_ACC, GATE_SEEDS = 0.90, 3
C1, C2, C3, C4, NEED = 0.90, 0.35, 0.50, -0.02, 7


def load(results, name):
    path = os.path.join(results, f"train_{name}.json")
    return json.load(open(path)) if os.path.exists(path) else None


def no_accept(d):
    return d["stats"]["no_accept"] / max(d["stats"]["searches"], 1)


def purity(d):
    matches = [r["home_match"] for r in d.get("static", []) if r.get("home_match") is not None]
    return (float(np.mean(matches)), float(np.min(matches))) if matches else (float("nan"), float("nan"))


def acc_of(d):
    return d["acc"] if d and "acc" in d else None


def gate(results):
    lines = [f"d283 gate (DESIGN 11.62): {ARM}, A96, 448 registers, width 64; open iff acc >= {GATE_ACC} on >= "
             f"{GATE_SEEDS} of {len(DEV)} dev seeds"]
    ok = 0
    for s in DEV:
        d = load(results, f"{ARM}_A96_{s}")
        if acc_of(d) is None:
            lines.append(f"  seed {s}: missing")
            continue
        ok += d["acc"] >= GATE_ACC
        p = purity(d)
        lines.append(f"  seed {s}: acc {d['acc']:.3f}  train {d['train_success']:.3f}  no_accept {no_accept(d):.3f}  "
                     f"in use {d['in_use']}  key purity {p[0]:.3f} (min {p[1]:.3f})  {d['train_seconds'] / 3600:.2f} h")
    opened = ok >= GATE_SEEDS
    lines.append(f"  {ok} of {len(DEV)} seeds at or above {GATE_ACC}: gate {'OPEN' if opened else 'CLOSED'}")
    open(os.path.join(results, "gate_d283.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return opened


def claims(results):
    lines = [f"d283 claims (DESIGN 11.62, preregistered): {ARM} against {CONTROL}, A96, 448 registers, width 64, "
             f"fresh seeds {FRESH[0]}-{FRESH[-1]}; C1-C3 each on >= {NEED} of {len(FRESH)}, C4 on the mean"]
    c1 = c2 = c3 = 0
    diffs = []
    for s in FRESH:
        a, z, c = (load(results, f"{ARM}_A96_{s}"), load(results, f"{ARM}_shuffled_A96_{s}"),
                   load(results, f"{CONTROL}_A96_{s}"))
        acc, null, ctrl = acc_of(a), acc_of(z), acc_of(c)
        c1 += acc is not None and acc >= C1
        c2 += null is not None and null <= C2
        c3 += acc is not None and null is not None and acc - null >= C3
        if acc is not None and ctrl is not None:
            diffs.append(acc - ctrl)
        fmt = lambda x: "missing" if x is None else f"{x:.3f}"
        extra = ""
        if acc is not None:
            p = purity(a)
            extra = f"  train {a['train_success']:.3f}  in use {a['in_use']}  key purity {p[0]:.3f}"
        if ctrl is not None:
            pc = purity(c)
            extra += f"  | computed: in use {c['in_use']}  key purity {pc[0]:.3f}"
        lines.append(f"  seed {s}: Hebbian {fmt(acc)}  null {fmt(null)}  computed {fmt(ctrl)}{extra}")
    mean_diff = float(np.mean(diffs)) if len(diffs) == len(FRESH) else None
    c4 = mean_diff is not None and mean_diff >= C4
    verdict = c1 >= NEED and c2 >= NEED and c3 >= NEED and c4
    lines.append(f"  C1 acc >= {C1}: {c1}/{len(FRESH)}   C2 null <= {C2}: {c2}/{len(FRESH)}   "
                 f"C3 acc - null >= {C3}: {c3}/{len(FRESH)}   C4 mean(Hebbian - computed) "
                 f"{'missing' if mean_diff is None else f'{mean_diff:+.4f}'} >= {C4}: {'yes' if c4 else 'no'}")
    lines.append(f"  CLAIM {'PASSES' if verdict else 'FAILS'}")
    open(os.path.join(results, "claims_d283.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return verdict


def report(results):
    for path in sorted(glob.glob(os.path.join(results, "train_*.json"))):
        d = json.load(open(path))
        p = purity(d)
        st = d["stats"]
        print(f"{os.path.basename(path)[6:-5]:<52} acc {d.get('acc', float('nan')):.3f}  train "
              f"{d['train_success']:.3f}  no_accept {no_accept(d):.3f}  resets/search "
              f"{st['resets'] / max(st['searches'], 1):.2f}  in use {d['in_use']}  purity {p[0]:.3f}/{p[1]:.3f}  "
              f"tuned/run {st.get('tuned_registers', 0) / max(st.get('tune_runs', 1), 1):.2f}  "
              f"multi {st.get('tune_multi', 0)}  {d['train_seconds'] / 3600:.2f} h")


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
