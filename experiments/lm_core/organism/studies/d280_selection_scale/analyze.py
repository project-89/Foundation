#!/usr/bin/env python3
"""Summaries of d280's logs (measure.py). For a training log: the competitions binned by how many registers were in
use, with the crowd's parts, the inhibition, how many registers lit, and whether the cue's home register lit and won;
and the trials' failure rates over time. For a read log: the same for the frozen reads, plus accuracy and the
familiar search's outcomes, and the arithmetic crowd against the number of stored memories.
usage: analyze.py RESULT.json [RESULT.json ...]"""

from __future__ import annotations

import json
import sys

import numpy as np


def table(rows, key, bins):
    print(f"  {'in use' if key == 'in_use' else key:>10} {'n':>5} {'crowd home/used/spare':>24} {'inhib':>6} {'n_lit':>6}"
          f" {'home lit':>8} {'won':>5} {'home match':>10} {'best other':>10} {'home power':>10} {'n_spare>f':>9}"
          f" {'n_used>f':>8}")
    for lo, hi in bins:
        sel = [r for r in rows if lo <= r[key] < hi and r["home"] is not None]
        if not sel:
            continue
        mean = lambda f: float(np.mean([f(r) for r in sel]))
        print(f"  {f'{lo}-{hi - 1}':>10} {len(sel):>5} "
              f"{mean(lambda r: r['crowd']['home']):>7.2f}/{mean(lambda r: r['crowd']['used']):>6.2f}/"
              f"{mean(lambda r: r['crowd']['spare']):>6.2f}   {mean(lambda r: r['inhibition']):>6.2f} "
              f"{mean(lambda r: r['n_lit']):>6.2f} {mean(lambda r: r['home_lit']):>8.2f} "
              f"{mean(lambda r: r['winner_is_home']):>5.2f} {mean(lambda r: r['home_match']):>10.3f} "
              f"{mean(lambda r: r['best_other_match']):>10.3f} {mean(lambda r: r['home_power']):>10.2f} "
              f"{mean(lambda r: r['crowd']['n_spare_above']):>9.1f} {mean(lambda r: r['crowd']['n_used_above']):>8.1f}")


def main():
    for path in sys.argv[1:]:
        d = json.load(open(path))
        print(f"== {path.split('/')[-1]}")
        if "trials" in d:
            t = np.asarray(d["trials"])
            print(f"  trials {len(t)}  success {t[:, 1].mean():.3f}  in use at end {d['in_use']}  acc {d.get('acc')}")
            n = len(t)
            for lo in range(0, n, max(n // 8, 1)):
                s = t[lo:lo + max(n // 8, 1)]
                print(f"  trials {lo:>5}-{lo + len(s) - 1:<5} success {s[:, 1].mean():.2f}  no_accept {s[:, 3].mean():.2f}"
                      f"  resets {s[:, 2].mean():.2f}  in use {s[-1, 4]}")
        if "cross_match" in d:
            print("  cross-match (cue-pattern key match, clean codes):")
            for k, v in d["cross_match"].items():
                if v:
                    print(f"    {k:>22}: mean {v['mean']:.3f} p90 {v['p90']:.3f} p99 {v['p99']:.3f} "
                          f"frac>floor {v['frac_above_floor']:.3f} mean>floor {v['mean_above_floor']:.4f}")
        if "static" in d:
            s = d["static"]
            print(f"  static crowd per cue (cue patterns): home {np.mean([r['home'] for r in s]):.3f} "
                  f"used {np.mean([r['used'] for r in s]):.3f} spare {np.mean([r['spare'] for r in s]):.3f}; "
                  f"home match {np.mean([r['home_match'] for r in s if r['home_match'] is not None]):.3f}")
        if "crowd_vs_stored" in d:
            print("  arithmetic crowd vs stored memories (others returned to birth):")
            for k, v in d["crowd_vs_stored"].items():
                print(f"    k={k:>3}: home {v['home']:.3f} used {v['used']:.3f} spare {v['spare']:.3f} "
                      f"(registers kept {v['registers_kept']})")
        if "acc_physical" in d:
            reads = d["reads"]
            print(f"  physical-selection read: acc {d['acc_physical']:.3f}")
            if "search_accepted" in reads[0]:
                print(f"  familiar search: accepted {np.mean([r['search_accepted'] for r in reads]):.3f} "
                      f"resets {np.mean([r['search_resets'] for r in reads]):.2f} "
                      f"familiar {np.mean([r['familiar'] for r in reads]):.3f}")
        rows = d.get("competitions", [])
        if rows:
            firsts = [r for r in rows if r["first"]]
            print(f"  competitions {len(rows)} (first of their search {len(firsts)})")
            mx = max(r["in_use"] for r in rows) + 1
            edges = sorted({0, 1, 6, 12, 24, 48, 72, 96, 128, mx})
            bins = [(a, b) for a, b in zip(edges[:-1], edges[1:]) if a < mx]
            print("  first competitions of each search:")
            table(firsts, "in_use", bins)
            later = [r for r in rows if not r["first"]]
            if later:
                print("  re-competitions after a rejection:")
                table(later, "in_use", bins)


if __name__ == "__main__":
    main()
