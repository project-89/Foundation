"""The link lines of 11.214 on the soft ladder, cell by cell, from the judge's own link rows (link_rows.py).
Development, no line; nothing is re-judged. Single thread.

1. each link quantity by depth and checkpoint;
2. H-LINK2 and H-LINK4 as judged, and where they miss;
3. H-LINK5's statistic bin by bin and run by run;
4. a null for H-LINK5's statistic: the depth labels shuffled over the runs (all 18, and inside each seed).
usage: python3 links_by_cell.py LINK_ROWS_JSON"""
import json
import math
import sys
from collections import defaultdict

import numpy as np

PS = (24, 48, 96, 160, 256)
DS = (16, 24, 32)


def bin_of(nb):
    return int(min(6, math.floor(math.log2(max(1, int(nb)))))) if int(nb) > 0 else 0


def stat(rows, label):
    """judge_1214.py's H-LINK5 statistic, with each run's depth taken from `label`. Returns (max spread, by bin)."""
    qd = defaultdict(lambda: defaultdict(lambda: [0.0, 0]))
    for r in rows:
        D = label[(r["D"], r["s"], r["t"])]
        for nb, (qv, cnt) in r["q_bins"].items():
            e = qd[bin_of(nb)][D]
            e[0] += qv * cnt
            e[1] += cnt
    sp = {}
    for b, dd in qd.items():
        if len(dd) >= 2 and all(n >= 20 for _, n in dd.values()):
            m = [t / n for t, n in dd.values()]
            sp[b] = max(m) - min(m)
    return (max(sp.values()) if sp else float("nan")), sp


def main(argv):
    rows = json.load(open(argv[0]))

    def cell(D, P, k):
        v = [r[k] for r in rows if r["D"] == D and r["P"] == P and r[k] is not None and math.isfinite(r[k])]
        return np.mean(v) if v else float("nan")

    print("1. LINK QUANTITIES BY DEPTH (columns: P24 P48 P96 P160 P256; mean over the 6 runs)")
    for k, fmt in (("s2", ".3f"), ("ratio", ".2f"), ("x_read", ".4f"), ("u", ".2f"), ("u_star", ".2f"),
                   ("storage", ".2f"), ("sigma_m", ".2f"), ("sigma_pred", ".2f"), ("step_win", ".3f"),
                   ("top_right", ".3f"), ("win_right", ".3f"), ("q", ".3f"), ("n_W", ".1f"), ("m_R", "+.2f"),
                   ("m_R_star", "+.2f"), ("m_W_star", "+.2f"), ("in_use", ".0f")):
        print(f"  {k:10s} " + " | ".join(f"D{D}: " + " ".join(format(cell(D, P, k), fmt) for P in PS) for D in DS))

    print("2. H-LINK2 AND H-LINK4")
    last = {}
    for r in rows:
        key = (r["D"], r["s"], r["t"])
        if key not in last or r["P"] > last[key]["P"]:
            last[key] = r
    for D in DS:
        v = [r["ratio"] for r in last.values() if r["D"] == D]
        a = [r["ratio"] for r in rows if r["D"] == D]
        print(f"  H-LINK2 D{D}: as judged (last valid checkpoint) {np.mean(v):.3f} (runs {min(v):.2f}-{max(v):.2f}); "
              f"over all checkpoints {np.mean(a):.3f}")
    gap = defaultdict(list)
    for r in rows:
        gap[(r["D"], r["P"])].append(abs(r["top_right"] - r["win_right"]))
    print("  H-LINK4 |top - winner| by cell: " + " | ".join(
        f"D{D}: " + " ".join(f"{np.mean(gap[(D, P)]):.3f}" for P in PS) for D in DS))
    print(f"    as judged (all rows) {np.mean([abs(r['top_right'] - r['win_right']) for r in rows]):.4f}; "
          f"signed top - winner {np.mean([r['top_right'] - r['win_right'] for r in rows]):+.4f}")
    for D in DS:
        for s in (105, 106):
            v = [abs(r["top_right"] - r["win_right"]) for r in rows if r["D"] == D and r["s"] == s]
            print(f"    D{D} seed {s}: {np.mean(v):.3f}", end=";")
    print()

    print("3. H-LINK5, BIN BY BIN (q = a right-class winner answers right; recalls pooled over checkpoints)")
    runs = sorted({(r["D"], r["s"], r["t"]) for r in rows})
    obs, sp = stat(rows, {u: u[0] for u in runs})
    names = {0: "0-1", 1: "2-3", 2: "4-7", 3: "8-15", 4: "16-31", 5: "32-63", 6: "64 or more"}
    for b in sorted(names):
        line = []
        for D in DS:
            tot = n = 0.0
            per_run = []
            for u in runs:
                if u[0] != D:
                    continue
                t_ = n_ = 0.0
                for r in rows:
                    if (r["D"], r["s"], r["t"]) == u:
                        for nb, (qv, cnt) in r["q_bins"].items():
                            if bin_of(nb) == b:
                                t_ += qv * cnt
                                n_ += cnt
                tot += t_
                n += n_
                if n_:
                    per_run.append(t_ / n_)
            line.append(f"D{D} {tot / n if n else float('nan'):.3f} (n {int(n)}; runs with recalls {len(per_run)}"
                        + (f", their q {min(per_run):.2f}-{max(per_run):.2f}" if per_run else "") + ")")
        print(f"  {names[b]:>10s} writes: " + "; ".join(line) + f"; spread {sp.get(b, float('nan')):.3f}")
    print(f"  the statistic (largest spread): {obs:.3f}")

    print("4. THE STATISTIC WHEN DEPTH CANNOT MATTER (depth labels shuffled over the runs; 2,000 shuffles each)")
    rng = np.random.default_rng(7)
    for name, groups in (("over all 18 runs", [runs]),
                         ("inside each seed", [[u for u in runs if u[1] == s] for s in (105, 106)])):
        perm = []
        for _ in range(2000):
            label = {}
            for g in groups:
                lab = rng.permutation([u[0] for u in g])
                label.update({u: int(l) for u, l in zip(g, lab)})
            perm.append(stat(rows, label)[0])
        perm = np.array(perm)
        print(f"  {name}: median {np.median(perm):.3f}, 5th-95th percentile {np.percentile(perm, 5):.3f}-"
              f"{np.percentile(perm, 95):.3f}, smallest {perm.min():.3f}; at or below the line's 0.06: "
              f"{int(np.sum(perm <= 0.06))} of {len(perm)}; at or above the observed {obs:.3f}: "
              f"{np.mean(perm >= obs):.3f}")


if __name__ == "__main__":
    main(sys.argv[1:])
