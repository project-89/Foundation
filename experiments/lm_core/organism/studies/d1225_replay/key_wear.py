"""11.225 follow-up: THE ANATOMY OF A WORN KEY (passive: no dynamics is run, nothing is written to the run's folder).
For one trained organism (RUN.final.pkl) and its training trace, every home that won at least MIN_WINS presentations
gets one row:
  own     the cue it won most often (training trace)        wins   how many presentations it won
  n_eff   filing.effective_count: the size of its key's trace in hearings (what the key itself has taken in)
  clean   its key's match with its own clean, fully visible cue (keys.key_match's formula, both hidden units' mean)
  r       (1 - clean^2) / clean^2: the key's power off its cue over its power along it
  A       the evenness of the key's sizes over the 64 sensory units, mean|x| / rms|x| (1 when all sizes are equal)
  Phi     the agreement of the key's phases with the cue's, |sum x_j conj(c_j)| / sum|x_j| (1 when all phases agree)
          (clean = A * Phi exactly, per hidden unit)
  span    the share of the key's off-cue power that lies inside the span of the other cues' patterns
          (a random direction gives (cues - 1) / (width - 1))
  rows    how alike the home's two key rows are, |<x1, x2>| / (|x1| |x2|)
usage: key_wear.py RUN_DIR NAME SNAPSHOT_STUDIES OUT_JSON [MIN_WINS=50]"""
import json
import os
import pickle
import sys

import numpy as np


def main():
    run_dir, name, studies, out = sys.argv[1:5]
    min_wins = int(sys.argv[5]) if len(sys.argv) > 5 else 50
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp
    hw = rp.hw
    r = json.load(open(f"{run_dir}/{name}.json"))
    seed, K, depth = int(r["seed"]), int(r["K"]), int(r["depth"])
    world, _ = hw.make_history_world(seed, K, depth, 2, width=64)
    ev = pickle.load(open(f"{run_dir}/{name}.final.pkl", "rb"))
    body, filing = ev.body, ev.filing
    W = body.width
    p = np.asarray(np.load(f"{run_dir}/{name}.json.trace.npz", allow_pickle=True)["pres"])
    pats = np.exp(1j * np.asarray(world.cue_codes))                          # (cues, W) clean, fully visible
    n_cues = pats.shape[0]
    tab = np.zeros((body.registers, n_cues), int)
    np.add.at(tab, (p[:, 3], p[:, 2]), 1)
    fillers = [int(x) for x in r["fillers"]]
    rows = []
    for h in np.flatnonzero(tab.sum(axis=1) >= min_wins):
        q = int(tab[h].argmax())
        x = body.C[np.ix_(body.register_units(int(h)), np.arange(W))]        # (2, W): the home's key rows
        c = np.conj(pats[q])                                                 # the key that is the cue: x_j ~ conj(c_j)
        size = np.abs(x)
        A = size.mean(axis=1) / np.sqrt((size ** 2).mean(axis=1))
        Phi = np.abs(x @ pats[q]) / size.sum(axis=1)
        clean = np.abs(x @ pats[q]) / (np.linalg.norm(x, axis=1) * np.sqrt(W))
        others = np.conj(np.delete(pats, q, axis=0)).T                       # (W, cues - 1)
        span = []
        for u in range(x.shape[0]):
            along = (np.vdot(c, x[u]) / W) * c
            off = x[u] - along
            basis = others - np.outer(c, (np.conj(c) @ others) / W)          # the other cues with the own cue removed
            qm, _ = np.linalg.qr(basis)
            span.append(float(np.linalg.norm(np.conj(qm).T @ off) ** 2 / max(np.linalg.norm(off) ** 2, 1e-300)))
        alike = float(np.abs(np.vdot(x[0], x[1])) / (np.linalg.norm(x[0]) * np.linalg.norm(x[1])))
        cm = float(clean.mean())
        role = "context" if q < K else ("target" if q < K + 2 else "filler")
        rows.append({"home": int(h), "own": q, "role": role, "wins": int(tab[h].sum()), "own_wins": int(tab[h, q]),
                     "plays_per_trial": fillers.count(q) if role == "filler" else 1,
                     "n_eff": float(filing.effective_count(int(h))), "in_use": bool(filing.in_use[int(h)]),
                     "mature": bool(filing.is_mature(int(h))), "bar": float(filing.acceptance_bar(int(h))),
                     "clean": cm, "r": (1 - cm ** 2) / cm ** 2, "A": float(A.mean()), "Phi": float(Phi.mean()),
                     "span": float(np.mean(span)), "rows": alike})
    json.dump({"name": name, "seed": seed, "K": K, "depth": depth, "cues": int(n_cues), "width": int(W),
               "span_chance": (n_cues - 1) / (W - 1), "homes": rows}, open(out, "w"), indent=1)
    print(name, "homes", len(rows))


if __name__ == "__main__":
    main()
