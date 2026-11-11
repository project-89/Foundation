"""11.225 part R, described without a line, second sheet (passive).
(e) THE SECOND RACE of a main search that accepts nothing: the first winner X's amplitude on entry to it, after its gap
    (if one ran), X's mean amplitude during the first and during the second race, and the best spare's (a register
    the quench leaves alone) and the best other quenched register's mean amplitude during the second race.
(f) THE COPIES THAT WOULD PASS: on those searches, the homes other than X whose own cue is the presented cue and whose
    match is at their own bar or above: how many, their bar, their match, X's match, their wins in training.
usage: replay_describe2.py RUN_DIR NAME SNAPSHOT_STUDIES D1225_DIR"""
import collections
import json
import os
import pickle
import sys

import numpy as np


def main():
    run_dir, name, studies, d = sys.argv[1:5]
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp                                   # noqa: F401 (the pickle needs the snapshot's modules)
    ev = pickle.load(open(f"{run_dir}/{name}.final.pkl", "rb"))
    filing, R = ev.filing, ev.body.registers
    bar0 = np.array([filing.acceptance_bar(h) for h in range(R)])
    in_use0 = np.array([bool(filing.in_use[h]) for h in range(R)])
    tp = np.asarray(np.load(f"{run_dir}/{name}.json.trace.npz", allow_pickle=True)["pres"])
    z = np.load(f"{d}/{name}.hooked.npz")
    pres, race, race_f, search = z["pres"], z["race"], z["race_f"], z["search"]
    amp, before, gap, match, quench = z["amp"], z["before"], z["gap"], z["match"], z["quench"]
    tab = np.zeros((R, int(max(tp[:, 2].max(), pres[:, 2].max())) + 1), int)
    np.add.at(tab, (tp[:, 3], tp[:, 2]), 1)
    own = np.where(tab.sum(1) > 0, tab.argmax(1), -1)
    first_of = {}
    for s in range(len(search)):
        first_of.setdefault(int(search[s, 0]), s)
    lo = np.concatenate([[0], search[:-1, 6]])
    e, gapran, copies, ncop = [], [], [], []
    for i in range(len(pres)):
        s = first_of[i]
        if search[s, 2] or search[s, 6] - lo[s] < 2:
            continue
        k, q = int(lo[s]), int(pres[i, 2])
        X = int(race[k, 2])
        qu = quench[k + 1]
        spare = np.flatnonzero(qu > -1e-9)
        others = np.setdiff1d(np.flatnonzero(qu < -1e-9), [X])
        e.append((before[k + 1, X], gap[k + 1, X] if race[k + 1, 4] else np.nan, amp[k, X], amp[k + 1, X],
                  amp[k + 1, spare].max() if len(spare) else np.nan, amp[k + 1, others].max() if len(others) else np.nan,
                  len(spare)))
        gapran.append(int(race[k + 1, 4]))
        hs = [h for h in np.flatnonzero(own == q) if h != X and match[k, h] >= bar0[h]]
        ncop.append(len(hs))
        for h in hs:
            copies.append((bar0[h], match[k, h], match[k, X], tab[h].sum(), tab[h, q], int(in_use0[h])))
    e = np.array(e, float)
    print(f"{name}: (e) second race of a main search that accepts nothing, n {len(e)}; a gap ran before it {np.mean(gapran):.3f}")
    print(f"    X on entry {np.nanmean(e[:, 0]):.3f}; after the gap {np.nanmean(e[:, 1]):.3f}; X's mean amplitude in the first race "
          f"{e[:, 2].mean():.3f}, in the second {e[:, 3].mean():.3f}")
    print(f"    best spare in the second race {np.nanmean(e[:, 4]):.3f} (spares {e[:, 6].mean():.1f}); best other quenched register "
          f"{np.nanmean(e[:, 5]):.3f}; X above the best spare in {np.nanmean(e[:, 3] > e[:, 4]):.3f}")
    ncop = np.array(ncop)
    print(f"(f) searches with at least one other home of the cue that would pass its own bar: {np.mean(ncop > 0):.3f} "
          f"(mean number {ncop.mean():.2f})")
    if copies:
        c = np.array(copies, float)
        print(f"    those homes: bar 0.401 in {np.mean(c[:, 0] < 0.5):.3f}, in use {c[:, 5].mean():.3f}; their match mean {c[:, 1].mean():.3f}, "
              f"X's match mean {c[:, 2].mean():.3f}; their wins in training, median {np.median(c[:, 3]):.0f} "
              f"(of the cue {np.median(c[:, 4]):.0f}); distinct homes {len(set(map(tuple, c[:, [0, 3, 4]])))}")


if __name__ == "__main__":
    main()
