"""11.215's arm lines (DESIGN 11.215, PREREGISTERED; written before any FCXP0KH run that counts). The law's own lines
(H-STRUCT, H-EXP, H-LINK1-5, P_c) are judge_1214.py's on the same RUNS_DIR; this judge reads the arm's:
  H-BOUND    every run: max_answer_column <= 2 + 1e-9 at every checkpoint and in the trained organism (.law.json, and
             .cert.json's bound), and the bound acted (answer_bounds > 0 after training);
  H-READ     every ladder cell (D x seed, 3 tags): each run's replay identical (.cert.json); cell mean of the owner
             recalls with no filler lit >= 0.95; cell mean of the owner recalls certified unit by unit >= 0.90;
  H-SLIP     cell mean of the owners' late slip (P 208-256; answer_chain.py's chain, serving homes = every home with
             >= 15% of a unit's rewarded wins over the run's second half) <= 0.05, at every depth;
  H-HOLD     every cell's mean evaluation at P256 >= its mean at P160 - 0.03;
  H-HORIZON  each HZ32 run: the P512 evaluation >= its P256 checkpoint - 0.03 and >= its P384 checkpoint - 0.03; its
             owners' slip over P 384-512 <= 0.05;
  GUARDS     the Gate h: 20 of 20 rung lines pass (gate_h_score.txt); K = 32 h: target >= 0.90 on 4 of 4 (S_K32_*);
  PHYSICS    judge_c6h.py passes on every run and Gate life (its exit status).
A line whose runs are not all present is reported as incomplete, not as holding.
usage: judge_1215.py RUNS_DIR [GATE_DIR]   (GATE_DIR defaults to RUNS_DIR/../gate_h)"""
import glob
import json
import os
import subprocess
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KAPPA, EPS = 2.0, 1e-9
DEPTHS, SEEDS, TAGS = (16, 24, 32), (105, 106), (0, 1, 2)


def slip(run_json, lo, hi, share=0.15):
    """answer_chain.py's slip e = P(wrong | last right) over serving homes' own-class trials in [lo, hi) per combination
    (studies/d1214_erosion/scratch/answer_chain.py, CHAIN_SHARE 0.15), returned with its count."""
    r = json.load(open(run_json))
    z = np.load(run_json + ".trace.npz", allow_pickle=True)
    p = np.asarray(z["pres"])
    D = int(np.asarray(z["meta"])[2])
    rew = np.asarray(r["train_curve"], int)
    n_train = len(rew)
    m0, mD = p[:, 1] == 0, p[:, 1] == D
    ctx = np.full(n_train, -1); ctx[p[m0, 0]] = p[m0, 2]
    tg = np.full(n_train, -1); tg[p[mD, 0]] = p[mD, 2]
    th = np.full(n_train, -1); th[p[mD, 0]] = p[mD, 3]
    d = defaultdict(Counter)
    for n in range(n_train // 2, n_train):
        if rew[n] == 1:
            d[(ctx[n] % 4, tg[n])][th[n]] += 1
    own_of = {}
    for k, v in d.items():
        tot = sum(v.values())
        for h, cnt in v.items():
            if cnt >= share * tot and h not in own_of:
                own_of[h] = k
    seqs = defaultdict(list)
    for n in range(n_train):
        h = int(th[n])
        if h in own_of and own_of[h] == (int(ctx[n]) % 4, int(tg[n])):
            seqs[h].append((n, int(rew[n])))
    T = Counter()
    for h, s in seqs.items():
        for j in range(1, len(s)):
            n, ok = s[j]
            if lo <= (n + 1) / 16.0 < hi:
                T[(s[j - 1][1], ok)] += 1
    return T[(1, 0)] / max(T[(1, 0)] + T[(1, 1)], 1), T[(1, 0)] + T[(1, 1)]


def ck_eval(law, P):
    c = [x for x in law["checkpoints"] if int(x["P"]) == P]
    return c[0]["eval"]["target"] if c else None


def main(argv):
    runs_dir = argv[0]
    gate_dir = argv[1] if len(argv) > 1 else os.path.join(runs_dir, "..", "gate_h")
    out, verdict = [], {}
    names = {(d, s, t): os.path.join(runs_dir, f"L{d}_{s}_t{t}.json") for d in DEPTHS for s in SEEDS for t in TAGS}
    present = {k: v for k, v in names.items() if os.path.exists(v) and os.path.exists(v + ".law.json")}
    hz = sorted(glob.glob(os.path.join(runs_dir, "HZ32_*_t3.json")))
    hz = [h for h in hz if os.path.exists(h + ".law.json")]
    complete = len(present) == len(names)
    out.append(f"ladder runs present: {len(present)} of {len(names)}; horizon runs: {len(hz)} of 2")
    # H-BOUND
    bad, acted = [], []
    for path in list(present.values()) + hz:
        law = json.load(open(path + ".law.json"))
        cols = [c.get("max_answer_column") for c in law["checkpoints"]]
        if any(c is None or c > KAPPA + EPS for c in cols):
            bad.append((os.path.basename(path), cols))
        acted.append(law["checkpoints"][-1]["stats"].get("answer_bounds", 0) > 0)
        cp = path + ".cert.json"
        if os.path.exists(cp) and not json.load(open(cp))["bound"]["holds"]:
            bad.append((os.path.basename(path), "cert bound"))
    hb = complete and len(hz) == 2 and not bad and all(acted)
    verdict["H-BOUND"] = hb
    out.append(f"H-BOUND: {'HOLDS' if hb else 'FAILS' if bad or not all(acted) else 'incomplete'} "
               f"(violations {bad[:4]}; bound acted on {sum(acted)} of {len(acted)})")
    # H-READ, H-SLIP, H-HOLD per cell
    read_ok, slip_ok, hold_ok, read_complete = True, True, True, True
    rows = []
    for d in DEPTHS:
        for s in SEEDS:
            cell = [present.get((d, s, t)) for t in TAGS]
            if any(c is None for c in cell):
                rows.append(f"| {d} | {s} | incomplete |")
                read_complete = False
                continue
            certs = [json.load(open(c + ".cert.json")) if os.path.exists(c + ".cert.json") else None for c in cell]
            if any(x is None or not x["replay_identical"] for x in certs):
                read_ok = False
                nolit = cert = float("nan")
            else:
                nolit = float(np.mean([x["share_no_filler_lit"] for x in certs]))
                cert = float(np.mean([x["share_certified"] for x in certs]))
                read_ok &= nolit >= 0.95 and cert >= 0.90
            sl = float(np.mean([slip(c, 208, 256)[0] for c in cell]))
            slip_ok &= sl <= 0.05
            laws = [json.load(open(c + ".law.json")) for c in cell]
            e256 = float(np.mean([json.load(open(c))["eval"]["target"] for c in cell]))
            e160 = float(np.mean([ck_eval(l_, 160) for l_ in laws]))
            hold_ok &= e256 >= e160 - 0.03
            rows.append(f"| {d} | {s} | {nolit:.3f} | {cert:.3f} | {sl:.3f} | {e160:.3f} -> {e256:.3f} |")
    out.append("| D | seed | no filler lit | certified | late slip | eval P160 -> P256 |")
    out.append("|---|---|---|---|---|---|")
    out.extend(rows)
    for name, ok in (("H-READ", read_ok), ("H-SLIP", slip_ok), ("H-HOLD", hold_ok)):
        verdict[name] = ok and read_complete
        out.append(f"{name}: {'HOLDS' if ok and read_complete else 'incomplete' if ok else 'FAILS'}")
    # H-HORIZON
    hz_ok = len(hz) == 2
    for h in hz:
        law = json.load(open(h + ".law.json"))
        e512 = json.load(open(h))["eval"]["target"]
        e256, e384 = ck_eval(law, 256), ck_eval(law, 384)
        sl, n = slip(h, 384, 512)
        ok = e256 is not None and e384 is not None and e512 >= e256 - 0.03 and e512 >= e384 - 0.03 and sl <= 0.05
        hz_ok &= ok
        out.append(f"  {os.path.basename(h)}: P256 {e256}, P384 {e384}, P512 {e512:.3f}; slip P 384-512 {sl:.3f} "
                   f"(n {n}): {'ok' if ok else 'FAIL'}")
    verdict["H-HORIZON"] = hz_ok
    out.append(f"H-HORIZON: {'HOLDS' if hz_ok else 'incomplete' if len(hz) < 2 else 'FAILS'}")
    # GUARDS
    gs = os.path.join(gate_dir, "..", "gate_h_score.txt") if not os.path.exists(os.path.join(gate_dir, "gate_h_score.txt")) \
        else os.path.join(gate_dir, "gate_h_score.txt")
    n_pass = open(gs).read().count("seeds pass -> PASSES") if os.path.exists(gs) else 0
    k32 = {s: json.load(open(f))["eval"]["target"] for s in (105, 106, 107, 108)
           for f in [os.path.join(runs_dir, f"S_K32_{s}.json")] if os.path.exists(f)}
    g_ok = n_pass == 20 and len(k32) == 4 and all(v >= 0.90 for v in k32.values())
    verdict["GUARDS"] = g_ok
    out.append(f"GUARDS: the Gate h {n_pass} of 20 rung lines; K = 32 h {k32}: {'HOLD' if g_ok else 'not yet / FAIL'}")
    # PHYSICS
    files = [v for v in present.values()] + hz + [os.path.join(runs_dir, f"S_K32_{s}.json") for s in k32]
    rc = subprocess.run([sys.executable, os.path.join(HERE, "judge_c6h.py")] + files +
                        (["--gate", gate_dir, "101,102,103,104"] if n_pass else []),
                        capture_output=True, text=True).returncode if files else 1
    verdict["PHYSICS"] = rc == 0 and complete
    out.append(f"PHYSICS (judge_c6h): {'PASSES' if rc == 0 else 'FAILS'} on {len(files)} runs"
               f"{' and the Gate lives' if n_pass else ''}")
    out.append("ARM LINES: " + ", ".join(f"{k} {'HOLDS' if v else 'no'}" for k, v in verdict.items()))
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1:])
