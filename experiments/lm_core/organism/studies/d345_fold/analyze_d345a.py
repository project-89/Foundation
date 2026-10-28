"""d345a's report (DESIGN 11.117): co-lighting and the bank's context overlap, from trace_k.py's output.
usage: python3 analyze_d345a.py PREFIX [PREFIX ...]   (PREFIX.json and PREFIX.npz)"""
import json
import sys

import numpy as np


def report(prefix):
    o = json.load(open(prefix + ".json"))
    K, R = o["K"], o["registers"]
    ev = [e for e in o["events"] if e[0] == "t"]
    fill = next((j for j, e in enumerate(ev) if e[6] >= R), len(ev))
    print(f"== {prefix.split('/')[-1]}: K {K}, {R} registers, {len(ev)} target trials, bank full at target trial "
          f"{fill if fill < len(ev) else 'never'}")

    def window(es, name):
        n = len(es)
        if not n:
            return
        multi = sum(len(e[7]) > 1 for e in es)
        none = sum(len(e[7]) == 0 for e in es)
        extras = [(e, s) for e in es for s in e[7] if s[0] != e[5]]
        cat = {"sibling": 0, "other target": 0, "context cue": 0, "unkeyed": 0}
        sib = []
        for e, s in extras:
            if s[2] < 0.5:
                cat["unkeyed"] += 1
            elif s[1] == e[3]:
                cat["sibling"] += 1
                sib.append(s)
            elif s[1] >= K:
                cat["other target"] += 1
            else:
                cat["context cue"] += 1
        ne = max(len(extras), 1)
        rewarded = np.mean([e[4] for e in es])
        line = (f"  {name}: {n} trials, rewarded {rewarded:.2f}, multi-lit {multi / n:.3f}, none-lit {none / n:.3f}; "
                f"extra lit slots {len(extras)}: " + ", ".join(f"{k} {v / ne:.2f}" for k, v in cat.items()))
        print(line)
        if sib:
            g = np.array([s[4] for s in sib if s[4] is not None])
            w = np.array([s[7] for s in sib if len(s) > 7 and s[7] is not None])
            r = np.array([s[5] for s in sib if s[5] is not None])
            agree = np.mean([s[6] for s in sib])
            print(f"    siblings: gain >= 1.0 {np.mean(g >= 1.0):.2f} (median {np.median(g):.2f}); |W| < 0.6 "
                  f"{np.mean(w < 0.6):.2f} (median {np.median(w):.2f}); W.a median {np.median(r):.2f}; answer right "
                  f"for the pair {agree:.2f}")
        routed = [s for e in es for s in e[7] if s[0] == e[5]]
        if routed:
            g = np.array([s[4] for s in routed if s[4] is not None])
            w = np.array([s[7] for s in routed if len(s) > 7 and s[7] is not None])
            print(f"    routed slots: gain median {np.median(g):.2f}, |W| median {np.median(w):.2f}")

    window(ev[:fill], "before the bank fills")
    if fill < len(ev):
        window(ev[fill:], "after")
    q = len(ev) // 4
    for k in range(4):
        part = ev[k * q:(k + 1) * q]
        print(f"  quarter {k + 1}: rewarded {np.mean([e[4] for e in part]):.2f}, multi-lit "
              f"{np.mean([len(e[7]) > 1 for e in part]):.3f}, none-lit {np.mean([len(e[7]) == 0 for e in part]):.3f}, "
              f"in use {part[-1][6]}")

    z = np.load(prefix + ".npz")
    means = z["a_sum"] / np.maximum(z["a_n"], 1)[:, None]
    unit = means / np.maximum(np.linalg.norm(means, axis=1, keepdims=True), 1e-12)
    ov = unit @ unit.T
    off = ov[~np.eye(K, dtype=bool)]
    cls = np.arange(K) % 4
    same = (cls[:, None] == cls[None, :]) & ~np.eye(K, dtype=bool)
    diff = cls[:, None] != cls[None, :]
    print(f"  bank readings (per-context means): |overlap| between contexts max {np.abs(off).max():.3f}, p99 "
          f"{np.quantile(np.abs(off), 0.99):.3f}, mean {off.mean():+.3f}; same class mean {ov[same].mean():+.3f}, "
          f"other class mean {ov[diff].mean():+.3f}; mean length of the per-context means "
          f"{np.linalg.norm(means, axis=1).mean():.2f} (1 = every trial the same)")
    m = K // 4
    if m >= 1:
        mu = np.abs(off).max()
        print(f"  ContextCapacity group bar for groups of {m}: (2m - 1) mu = {(2 * m - 1) * mu:.2f} (needs < 1)")
        margins = []
        for c in range(4):
            members = np.flatnonzero(cls == c)
            row = unit[members].sum(axis=0)
            reads = unit @ row
            margins.append(reads[members].min() - np.delete(reads, members).max())
        print(f"  measured group-row margins by class (min member read - max non-member read): "
              + " ".join(f"{x:+.2f}" for x in margins))
    S, C = z["a_samples"].astype(float), z["a_ctx"]
    if len(S):
        S = S / np.maximum(np.linalg.norm(S, axis=1, keepdims=True), 1e-12)
        reads = S @ unit.T
        own = reads[np.arange(len(S)), C]
        reads[np.arange(len(S)), C] = -np.inf
        best_other = reads.max(axis=1)
        print(f"  single trials: overlap with own context's mean median {np.median(own):.2f}, with the best other "
              f"context's median {np.median(best_other):.2f}; own above every other on {np.mean(own > best_other):.2f}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        report(p)
