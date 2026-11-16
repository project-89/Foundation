"""11.277 development: tables from the formation runs. usage: look_form.py FOLDER [A|B]"""
import glob
import json
import os
import sys

import numpy as np

D = sys.argv[1]
which = sys.argv[2] if len(sys.argv) > 2 else "AB"
runs = {os.path.basename(p)[:-5]: json.load(open(p)) for p in sorted(glob.glob(os.path.join(D, "*.json")))}
TWO_PI = 2 / np.pi


def settled(r):
    """Dead share and live coupling still moving in the last quarter of the records?"""
    rec = r["records"]
    q = rec[(3 * len(rec)) // 4:]
    return abs(q[-1]["dead_frac"] - q[0]["dead_frac"]) < 0.01 and abs(q[-1]["K_live"] - q[0]["K_live"]) < 0.02


if "A" in which:
    print("PART A, the quench from random phases (L 32). 'last quarter' = mean count over the last quarter of the run")
    print(f"{'run':38s} {'gone at':>8s} {'live-plaq':>9s} {'dead-plaq':>9s} {'dead share':>10s} {'K live':>7s} {'cos':>6s} {'settled':>7s}")
    for n, r in runs.items():
        if not n.startswith("A_"):
            continue
        lq, f = r["last_quarter"], r["final"]
        print(f"{n:38s} {str(r['first_zero_step']):>8s} {lq['v_live']:9.2f} {lq['v_dead']:9.2f} {lq['dead_frac']:10.3f} "
              f"{f['K_live']:7.3f} {f['cos_live']:6.3f} {str(settled(r)):>7s}")
    liv = [r for n, r in runs.items() if n.startswith("A_living")]
    if liv:
        ks = np.array([r["final"]["K_live"] for r in liv if r["last_quarter"]["dead_frac"] < 0.9])
        print(f"living runs still alive: {len(ks)} of {len(liv)}; final live coupling {ks.min():.3f} to {ks.max():.3f}; "
              f"within 10% of 2/pi: {int(np.sum(np.abs(ks / TWO_PI - 1) < 0.1))}; of 16/pi^2: {int(np.sum(np.abs(ks / (16 / np.pi ** 2) - 1) < 0.1))}")
if "B" in which:
    print()
    print(f"PART B, heating (L 24, second half of each run). 2/pi = {TWO_PI:.4f}")
    print(f"{'run':30s} {'T':>5s} {'K live':>7s} {'dead':>6s} {'cos':>6s} {'K/T':>6s} {'Y/T':>7s} {'windings per live plaquette':>28s} {'on dead':>8s} {'settled':>7s}")
    for n, r in sorted(runs.items(), key=lambda kv: (kv[0].split("_T")[0], kv[1]["T"], kv[1]["seed"])):
        if not n.startswith("B_"):
            continue
        h = r["half"]
        print(f"{n:30s} {r['T']:5.2f} {h['K_live']:7.3f} {h['dead_frac']:6.3f} {h['cos_live']:6.3f} {h['beta_live']:6.2f} "
              f"{h['upsilon_over_T']:7.3f} {h['v_live_per_plaquette']:28.4f} {h['v_dead']:8.2f} {str(settled(r)):>7s}")


def census(name):
    """Winding trapped round holes, from the saved final state. A hole = a connected set (4 neighbours, periodic) of
    plaquettes that touch a dead bond. Every bond on a hole's rim is live, and the sum of the plaquette windings inside
    is the winding of the live rim (interior bonds cancel), so it is a property of the living lattice alone."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import form2d
    z = np.load(os.path.join(D, name + ".npz"))
    th, Kx, Ky = z["th"], z["Kx"], z["Ky"]
    L = th.shape[0]
    w = form2d.windings(np.roll(th, -1, 1) - th, np.roll(th, -1, 0) - th)
    deadx, deady = Kx < form2d.DEAD, Ky < form2d.DEAD
    touch = deadx | np.roll(deady, -1, 1) | np.roll(deadx, -1, 0) | deady
    lab = -np.ones((L, L), int)
    nets, sizes = [], []
    for i0 in range(L):
        for j0 in range(L):
            if not touch[i0, j0] or lab[i0, j0] >= 0:
                continue
            k, stack, net, size = len(nets), [(i0, j0)], 0, 0
            lab[i0, j0] = k
            while stack:
                i, j = stack.pop()
                net += int(w[i, j])
                size += 1
                for a, b in (((i + 1) % L, j), ((i - 1) % L, j), (i, (j + 1) % L), (i, (j - 1) % L)):
                    if touch[a, b] and lab[a, b] < 0:
                        lab[a, b] = k
                        stack.append((a, b))
            nets.append(net)
            sizes.append(size)
    nets, sizes = np.array(nets, int), np.array(sizes, int)
    return dict(holes=len(nets), wound=int(np.sum(nets != 0)), abs_winding=int(np.abs(nets).sum()),
                largest_share=float(sizes.max() / (L * L)) if len(sizes) else 0.0,
                free=int(np.sum((w != 0) & ~touch)), dead_share=float((deadx.sum() + deady.sum()) / (2 * L * L)))


if "C" in which:
    print()
    print("CENSUS of the final states (winding trapped round holes the rule cut; 'free' = windings on fully live plaquettes)")
    print(f"{'run':38s} {'dead share':>10s} {'holes':>6s} {'wound holes':>11s} {'sum |winding|':>13s} {'largest hole, share of lattice':>31s} {'free':>5s}")
    for n in runs:
        if n.startswith("A_living") or n.startswith("B_living"):
            c = census(n)
            print(f"{n:38s} {c['dead_share']:10.3f} {c['holes']:6d} {c['wound']:11d} {c['abs_winding']:13d} {c['largest_share']:31.3f} {c['free']:5d}")
