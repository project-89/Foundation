"""11.215's arm lines where they name the 64-back cells (judge_1215.py reads the ladder and the horizon pair only).
Arm ks. Written on 2026-11-10 before any 64-back output was read; the readings are fixed here.

  H-BOUND   on each of the fourteen: max_answer_column <= 2 + 1e-9 at every checkpoint (.law.json) and in the trained
            organism (.cert.json's bound), and the bound acted (answer_gain_cut > 0 after training).
  H-READ    on C64d (one cell, 6 runs) and on C64f (one cell, 8 runs), from each run's .cert.json: every run's replay
            identical; cell mean of the owner recalls with no filler lit >= 0.95; cell mean of the owner recalls
            certified unit by unit >= 0.80; and the trend: on each seed (105, 106) C64d's mean certified share (its
            three paths) >= the seed's D32 ladder cell mean - 0.05. (The pooled comparison is printed beside it.)
  PHYSICS   judge_c6s.py's exit status on the fourteen.
A line whose runs are not all present is reported as incomplete, not as holding.

usage: judge_c64_arm.py RUNS64_DIR LADDER_RUNS_DIR"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KAPPA, EPS = 2.0, 1e-9
DEV = [f"C64d_{s}_t{t}" for s in (105, 106) for t in (0, 1, 2)]
FRESH = [f"C64f_{s}" for s in range(1301, 1309)]


def main(argv):
    runs, ladder = argv[0], argv[1]
    paths = {n: os.path.join(runs, n + ".json") for n in DEV + FRESH}
    have = {n: p for n, p in paths.items() if os.path.exists(p) and os.path.exists(p + ".law.json")}
    complete = len(have) == len(paths)
    out = [f"64-back runs present: {len(have)} of {len(paths)}"]
    bad, acted = [], []
    for n, p in have.items():
        law = json.load(open(p + ".law.json"))
        cols = [c.get("max_answer_column") for c in law["checkpoints"]]
        if any(c is None or c > KAPPA + EPS for c in cols):
            bad.append((n, cols))
        acted.append(law["checkpoints"][-1]["stats"].get("answer_gain_cut", 0) > 0)
        cp = p + ".cert.json"
        if os.path.exists(cp) and not json.load(open(cp))["bound"]["holds"]:
            bad.append((n, "cert bound"))
    hb = complete and not bad and all(acted)
    out.append(f"H-BOUND (64 back): {'HOLDS' if hb else 'FAILS' if bad or not all(acted) else 'incomplete'} "
               f"(violations {bad[:4]}; bound acted on {sum(acted)} of {len(acted)})")
    certs = {n: json.load(open(p + ".cert.json")) for n, p in have.items() if os.path.exists(p + ".cert.json")}
    read_ok, read_complete = True, complete and len(certs) == len(paths)
    for cell, names in (("C64d", DEV), ("C64f", FRESH)):
        cs = [certs.get(n) for n in names]
        if any(c is None for c in cs):
            out.append(f"  {cell}: incomplete ({sum(c is not None for c in cs)} of {len(names)} certificates)")
            continue
        ident = all(c["replay_identical"] for c in cs)
        nolit = float(np.mean([c["share_no_filler_lit"] for c in cs]))
        cert = float(np.mean([c["share_certified"] for c in cs]))
        ok = ident and nolit >= 0.95 and cert >= 0.80
        read_ok &= ok
        out.append(f"  {cell}: replays identical {'yes' if ident else 'NO'}; no filler lit {nolit:.3f} (asked 0.95); "
                   f"certified {cert:.3f} (asked 0.80; loose {np.mean([c['share_certified_loose'] for c in cs]):.3f}); "
                   f"per run certified " + ", ".join(f"{c['share_certified']:.3f}" for c in cs)
                   + f"; owners right {np.mean([c['owner_right'] for c in cs]):.3f}: {'ok' if ok else 'FAIL'}")
    pooled = []
    for s in (105, 106):
        d32 = [os.path.join(ladder, f"L32_{s}_t{t}.json.cert.json") for t in (0, 1, 2)]
        c64 = [certs.get(f"C64d_{s}_t{t}") for t in (0, 1, 2)]
        if not all(os.path.exists(f) for f in d32) or any(c is None for c in c64):
            out.append(f"  trend, seed {s}: incomplete")
            read_complete = False
            continue
        a = float(np.mean([json.load(open(f))["share_certified"] for f in d32]))
        b = float(np.mean([c["share_certified"] for c in c64]))
        pooled.append((a, b))
        ok = b >= a - 0.05
        read_ok &= ok
        out.append(f"  trend, seed {s}: C64d certified {b:.3f} against D32 {a:.3f} (asked at least D32 - 0.05): "
                   f"{'ok' if ok else 'FAIL'}")
    if len(pooled) == 2:
        out.append(f"  trend, pooled (printed, not the line): C64d {np.mean([b for _, b in pooled]):.3f} against D32 "
                   f"{np.mean([a for a, _ in pooled]):.3f}")
    out.append(f"H-READ (64 back): {'HOLDS' if read_ok and read_complete else 'incomplete' if not read_complete else 'FAILS'}")
    files = list(have.values())
    rc = subprocess.run([sys.executable, os.path.join(HERE, "judge_c6s.py")] + files, capture_output=True, text=True)
    out.append(f"PHYSICS (judge_c6s, 64 back): {'PASSES' if rc.returncode == 0 and complete else 'FAILS' if rc.returncode else 'incomplete'} "
               f"on {len(files)} runs")
    if rc.returncode:
        out.append(rc.stdout[-1500:])
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1:])
