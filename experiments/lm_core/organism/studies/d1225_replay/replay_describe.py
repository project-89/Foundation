"""11.225 part R, the numbers DESCRIBED WITHOUT A LINE (passive: reads the hooked pass, the run's trace, part P's file).
(a) per filler cue: the share of its presentations whose main search accepts nothing, beside part P's predicted
    failure of that cue's main home from the keys as saved (post hoc comparison; expectation written before the run:
    rank agreement at least 0.9, measured a little above predicted since the pass goes on wearing the keys);
(b) the miss: noisy match minus the bar at the first race, on searches that accept nothing and on accepted ones;
(c) the second race of a search that accepts nothing: its winner (the same home, another home of the cue, another),
    whether that winner is in use, its match against its bar, the quench on the first winner;
(d) what is still lit from the presentation before: the amplitude of the previous presentation's last winner on entry
    to the first race and after the gap, beside the mean of all registers.
usage: replay_describe.py RUN_DIR NAME D1225_DIR"""
import collections
import json
import sys

import numpy as np


def main():
    run_dir, name, d = sys.argv[1:4]
    r = json.load(open(f"{run_dir}/{name}.json"))
    K = int(r["K"])
    tp = np.asarray(np.load(f"{run_dir}/{name}.json.trace.npz", allow_pickle=True)["pres"])
    z = np.load(f"{d}/{name}.hooked.npz")
    pres, race, race_f, search = z["pres"], z["race"], z["race_f"], z["search"]
    before, gap, match, quench = z["before"], z["gap"], z["match"], z["quench"]
    R = match.shape[1]
    tab = np.zeros((R, int(max(tp[:, 2].max(), pres[:, 2].max())) + 1), int)
    np.add.at(tab, (tp[:, 3], tp[:, 2]), 1)
    own = np.where(tab.sum(1) > 0, tab.argmax(1), -1)
    by_pres = collections.defaultdict(list)
    for s in range(len(search)):
        by_pres[int(search[s, 0])].append(s)
    lo = np.concatenate([[0], search[:-1, 6]])
    fail_q, n_q = collections.Counter(), collections.Counter()
    miss = {"none": [], "familiar": []}
    second = collections.Counter()
    sec_in_use, sec_margin, q_first = [], [], []
    lit = {"none": [], "familiar": []}
    for i in range(len(pres)):
        s = by_pres[i][0]
        k, q = int(lo[s]), int(pres[i, 2])
        X = int(race[k, 2])
        kind = "none" if not search[s, 2] else ("familiar" if search[s, 3] else "new")
        n_q[q] += 1
        if kind == "new":
            continue
        miss[kind].append(float(race_f[k, 0] - race_f[k, 1]))
        if i > 0:
            P = int(search[by_pres[i - 1][-1], 1])
            g = gap[k]
            lit[kind].append((float(before[k, P]), float(before[k].mean()),
                              float(g[P]) if np.isfinite(g[P]) else np.nan, float(np.nanmean(g)), int(P == X)))
        if kind == "none":
            fail_q[q] += 1
            if search[s, 6] - lo[s] >= 2:
                Y = int(race[k + 1, 2])
                second["same home" if Y == X else ("another home of the cue" if own[Y] == q else "another")] += 1
                sec_in_use.append(int(race[k + 1, 3]))
                sec_margin.append(float(race_f[k + 1, 0] - race_f[k + 1, 1]))
                q_first.append((float(quench[k + 1, X]), float(np.delete(quench[k + 1], X).mean())))
    P_ = json.load(open(f"{d}/P_{name}.json"))
    best = {}
    for p in P_["pairs"]:
        if p["cue"] >= K + 2 and (p["cue"] not in best or p["n"] > best[p["cue"]]["n"]):
            best[p["cue"]] = p
    print(f"{name}: (a) per filler cue: predicted from the saved keys (part P) and measured in the pass")
    xs, ys = [], []
    for q in sorted(best):
        m = fail_q[q] / max(n_q[q], 1)
        xs.append(best[q]["fail"]); ys.append(m)
        print(f"   cue {q:2d} home {best[q]['home']:3d}: predicted {best[q]['fail']:.3f}  measured {m:.3f}  ({n_q[q]} presentations)")
    xs, ys = np.array(xs), np.array(ys)
    rk = lambda a: np.argsort(np.argsort(a))
    print(f"   rank agreement {np.corrcoef(rk(xs), rk(ys))[0, 1]:.3f}; correlation {np.corrcoef(xs, ys)[0, 1]:.3f}; "
          f"mean predicted {xs.mean():.3f}, mean measured {ys.mean():.3f}; mean |difference| {np.abs(xs - ys).mean():.3f}")
    for kind in ("none", "familiar"):
        a = np.array(miss[kind])
        print(f"(b) first race, match minus bar, searches that accept {'nothing' if kind == 'none' else 'as familiar'}: "
              f"n {len(a)}, quantiles 5/25/50/75/95: " + " ".join(f"{v:+.3f}" for v in np.quantile(a, [.05, .25, .5, .75, .95])))
    n2 = sum(second.values())
    print(f"(c) second race of a search that accepts nothing: n {n2}; " + "; ".join(f"{k2} {v / n2:.3f}" for k2, v in second.most_common()))
    print(f"    its winner is in use {np.mean(sec_in_use):.3f}; its match minus its bar, quantiles 5/50/95: "
          + " ".join(f"{v:+.3f}" for v in np.quantile(sec_margin, [.05, .5, .95])))
    qf = np.array(q_first)
    print(f"    quench on the first winner {qf[:, 0].mean():.3f}; mean quench on the other registers {qf[:, 1].mean():.3f}")
    for kind in ("none", "familiar"):
        a = np.array(lit[kind])
        print(f"(d) searches that accept {'nothing' if kind == 'none' else 'as familiar'}: previous winner's amplitude on entry "
              f"{np.nanmean(a[:, 0]):.4f} (all registers {np.nanmean(a[:, 1]):.4f}); after the gap {np.nanmean(a[:, 2]):.4f} "
              f"(all registers {np.nanmean(a[:, 3]):.4f}); previous winner is this first race's winner {a[:, 4].mean():.3f}")


if __name__ == "__main__":
    main()
