"""11.272 (DESIGN 11.272), THE HOLE TEST IN TWO DIMENSIONS ON FRESH SEEDS: the judge. Passive (reads the runs' JSON).
Every threshold below was fixed in the entry before any fresh-seed run; none is set here by looking at a result.

modes
  repro DEV_FOLDER      H-C1: on seeds 1 to 3 this script's arms give the 12 November reproduction's stored annihilation
                        steps exactly (uniform, holes, living at 0.1 and 0.01, floor at 0.1). Last line "H-C1 HOLDS".
  lines FOLDER          the judge on FOLDER/fresh (L 32) and FOLDER/fresh48 (L 48), seeds 11 to 18.

LINES
  HOLD     the living lattice holds its pair at least as long as the same field frozen: on at least 6 of 8 seeds the
           living arm at eta 0.01 has its pair for at least as long as the frozen arm (both to the horizon counts).
  STATIC   holes and frozen keep the pair to the horizon on at least 7 of 8 seeds each; uniform loses it before step
           3,000 on 8 of 8.
  LEAVES   in at least 43 of the 48 living runs the pair is gone within the horizon and, when the separation has
           halved, at most 3 dead bonds are within 3 units of the cores and at least (dead at start - 3) are behind
           (within 3 units of a core's start and no longer of a core).
  DRESS    in at least 43 of the 48 living runs, at the halving, the live bonds within 3 units of the cores average
           at most 0.92 of the lattice's median coupling, and the live bonds behind average at least 0.03 of the
           median more than those.
  DRAG     the medians over seeds of the lifetime at eta 0.3, 0.1, 0.03, 0.01 rise as eta falls; their least-squares
           fit tau = tau0 + c / eta has c between 215 and 305 steps; and the medians at the two rates left out of the
           fit, 0.05 and 0.02, are within 12% of the fit.
  SCALE    with c_L = (median tau at 0.03 - median tau at 0.1) / (1/0.03 - 1/0.1) and U_L the uniform lattice's median
           lifetime, both over seeds 11 to 18: (c_48 / c_32) / (U_48 / U_32) is between 0.75 and 1.35 (DressedDrag's
           size_ratio: the learning term and a bare lifetime change by the same factor with the geometry).
usage: judge_hole.py repro DEV_FOLDER | lines FOLDER"""
import glob
import json
import os
import sys

import numpy as np

VM = "/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_map"
SEEDS, HORIZON = tuple(range(11, 19)), 60000
SEEDS48 = SEEDS
FIT_RATES, OUT_RATES = (0.3, 0.1, 0.03, 0.01), (0.05, 0.02)
RATES = tuple(sorted(FIT_RATES + OUT_RATES, reverse=True))
HOLD_MIN, STATIC_MIN, UNIFORM_BY = 6, 7, 3000
RUNS_MIN = 43                                  # of the 48 living runs
DEAD_NEAR_MAX, DEAD_LEFT_SLACK = 3, 3
DRESS_NEAR_MAX, DRESS_GAP_MIN = 0.92, 0.03
C_RANGE, OUT_TOL = (215.0, 305.0), 0.12
SCALE_RANGE = (0.75, 1.35)
INF = float("inf")


def load(folder, arm, eta, seed):
    return json.load(open(os.path.join(folder, f"{arm}_eta{eta}_s{seed}.json")))


def life(j):
    return INF if j["zero_at_step"] is None else float(j["zero_at_step"])


def halving(j):
    if j["half_at_step"] is None:
        return None
    return next(r for r in j["records"] if r["step"] == j["half_at_step"])


def repro(dev):
    pairs = [("uniform", 1.0, "fixed", 1.0), ("holes", 1.0, "fixed_holes", 1.0), ("living", 0.1, "clr", 0.1),
             ("living", 0.01, "clr", 0.01), ("floor", 0.1, "clr_floor", 0.1)]
    ok, n = True, 0
    for arm, eta, old, oeta in pairs:
        for s in (1, 2, 3):
            f = os.path.join(VM, f"pair2d_{old}_L32_T0.1_eta{oeta}_s{s}.json")
            if not os.path.exists(f):
                print(f"{arm} {eta} s{s}: no stored run ({os.path.basename(f)}): skipped")
                continue
            a, b = load(dev, arm, eta, s)["zero_at_step"], json.load(open(f))["first_step_zero_vortices"]
            same = a == b or (a is not None and b is None and a > 30000)      # the stored runs ended at 30,000
            n += 1
            ok &= same
            print(f"{arm} {eta} s{s}: here {a}, stored {b}: {'same' if same else 'DIFFERENT'}")
    print("H-C1 HOLDS" if ok and n >= 12 else "H-C1 FAILS")
    return 0 if ok and n >= 12 else 1


def fit(rates, taus):
    A = np.vstack([np.ones(len(rates)), 1.0 / np.array(rates)]).T
    (t0, c), *_ = np.linalg.lstsq(A, np.array(taus, float), rcond=None)
    return float(t0), float(c)


def lines(root):
    fr, fr48 = os.path.join(root, "fresh"), os.path.join(root, "fresh48")
    need = [(fr, a, e, s) for s in SEEDS for a, e in [("uniform", 1.0), ("holes", 1.0), ("frozen", 1.0)]
            + [("living", e) for e in RATES]]
    need += [(fr48, a, e, s) for s in SEEDS48 for a, e in (("uniform", 1.0), ("living", 0.1), ("living", 0.03))]
    missing = [f"{os.path.basename(d)}/{a}_eta{e}_s{s}" for d, a, e, s in need
               if not os.path.exists(os.path.join(d, f"{a}_eta{e}_s{s}.json"))]
    print("11.272, the hole test in two dimensions on fresh seeds: the judge")
    if missing:
        print(f"{len(missing)} runs are missing ({missing[:4]} ...): NOT JUDGED")
        return 2
    bad = []
    for d, a, e, s in need:
        j = load(d, a, e, s)
        if (j["arm"], j["eta"], j["seed"], j["steps"], j["T"]) != (a, e, s, HORIZON, 0.1) or j["L"] != (48 if d == fr48 else 32):
            bad.append(f"{a}_eta{e}_s{s}")
    rc = os.path.join(root, "hc1.txt")
    hc1 = os.path.exists(rc) and open(rc).read().strip().splitlines()[-1] == "H-C1 HOLDS"
    print(f"CONTROLS: H-C1 {'HOLDS' if hc1 else 'FAILS or missing'}; every run records its arm, rate, seed, size, horizon: "
          f"{'yes' if not bad else 'NO ' + str(bad[:4])}")
    if not hc1 or bad:
        print("A CONTROL FAILS: no line is read")
        return 1
    res = {}
    # HOLD and STATIC
    hold = [life(load(fr, "living", 0.01, s)) >= life(load(fr, "frozen", 1.0, s)) for s in SEEDS]
    res["HOLD"] = sum(hold) >= HOLD_MIN
    print(f"HOLD: the living arm at 0.01 outlasts or matches the frozen field on {sum(hold)} of {len(SEEDS)} seeds "
          f"(asked {HOLD_MIN}): {'HOLDS' if res['HOLD'] else 'FAILS'}")
    print("   lifetimes, living at 0.01: " + ", ".join(str(load(fr, 'living', 0.01, s)['zero_at_step']) for s in SEEDS)
          + "; frozen: " + ", ".join(str(load(fr, 'frozen', 1.0, s)['zero_at_step']) for s in SEEDS))
    nh = sum(life(load(fr, "holes", 1.0, s)) == INF for s in SEEDS)
    nf = sum(life(load(fr, "frozen", 1.0, s)) == INF for s in SEEDS)
    nu = sum(life(load(fr, "uniform", 1.0, s)) < UNIFORM_BY for s in SEEDS)
    res["STATIC"] = nh >= STATIC_MIN and nf >= STATIC_MIN and nu == len(SEEDS)
    print(f"STATIC: to the horizon, holes {nh} of 8 and frozen {nf} of 8 (asked {STATIC_MIN} each); uniform gone before "
          f"{UNIFORM_BY} on {nu} of 8 (asked 8): {'HOLDS' if res['STATIC'] else 'FAILS'}")
    # LEAVES and DRESS
    leaves = dress = 0
    near_all, gap_all, tab = [], [], []
    for e in RATES:
        for s in SEEDS:
            j = load(fr, "living", e, s)
            h = halving(j)
            if h is None or "sep" not in h or life(j) == INF or h.get("live_K_now") is None or h.get("live_K_behind") is None:
                tab.append((e, s, None))
                continue
            lv = h["dead_near_now"] <= DEAD_NEAR_MAX and h["dead_behind"] >= j["dead0"] - DEAD_LEFT_SLACK
            near, behind = h["live_K_now"] / h["K_median"], h["live_K_behind"] / h["K_median"]
            dr = near <= DRESS_NEAR_MAX and behind - near >= DRESS_GAP_MIN
            leaves += lv
            dress += dr
            near_all.append(near)
            gap_all.append(behind - near)
            tab.append((e, s, (h["dead_near_now"], h["dead_behind"], j["dead0"], near, behind, lv, dr)))
    res["LEAVES"], res["DRESS"] = leaves >= RUNS_MIN, dress >= RUNS_MIN
    print(f"LEAVES: {leaves} of {len(RATES) * len(SEEDS)} living runs (asked {RUNS_MIN}): {'HOLDS' if res['LEAVES'] else 'FAILS'}")
    print(f"DRESS: {dress} of {len(RATES) * len(SEEDS)} living runs (asked {RUNS_MIN}): {'HOLDS' if res['DRESS'] else 'FAILS'}"
          + (f"; live coupling near the cores {min(near_all):.3f} to {max(near_all):.3f} of the median, behind higher by "
             f"{min(gap_all):.3f} to {max(gap_all):.3f}" if near_all else ""))
    for e, s, v in tab:
        if v is None:
            print(f"   eta {e} s{s}: no clean halving record or not gone within the horizon")
        elif not (v[5] and v[6]):
            print(f"   eta {e} s{s}: dead near the cores {v[0]}, behind {v[1]} of {v[2]}; live near {v[3]:.3f}, behind {v[4]:.3f}"
                  f"{'' if v[5] else ' (LEAVES no)'}{'' if v[6] else ' (DRESS no)'}")
    # DRAG
    med = {e: float(np.median([life(load(fr, "living", e, s)) for s in SEEDS])) for e in RATES}
    finite = all(np.isfinite(med[e]) for e in RATES)
    if finite:
        t0, c = fit(FIT_RATES, [med[e] for e in FIT_RATES])
        mono = all(med[a] < med[b] for a, b in zip(RATES[:-1], RATES[1:]))
        outs = {e: abs(med[e] - (t0 + c / e)) / (t0 + c / e) for e in OUT_RATES}
        res["DRAG"] = bool(mono and C_RANGE[0] <= c <= C_RANGE[1] and all(v <= OUT_TOL for v in outs.values()))
        print("DRAG: median lifetimes " + ", ".join(f"eta {e}: {med[e]:.0f}" for e in RATES)
              + f"; fit on {FIT_RATES}: tau0 {t0:.0f}, c {c:.1f} (asked {C_RANGE[0]:.0f} to {C_RANGE[1]:.0f}); rising as eta falls: "
              f"{'yes' if mono else 'NO'}; left out of the fit: "
              + ", ".join(f"eta {e}: {med[e]:.0f} against {t0 + c / e:.0f} ({100 * outs[e]:.1f}% off, asked {100 * OUT_TOL:.0f}%)" for e in OUT_RATES)
              + f": {'HOLDS' if res['DRAG'] else 'FAILS'}")
        per = [fit(FIT_RATES, [life(load(fr, "living", e, s)) for e in FIT_RATES]) for s in SEEDS]
        print("   seed by seed (no line): c " + ", ".join(f"{p[1]:.0f}" for p in per) + "; tau0 " + ", ".join(f"{p[0]:.0f}" for p in per))
    else:
        res["DRAG"] = False
        print("DRAG: a median lifetime is beyond the horizon: FAILS")
    # SCALE
    cs = {}
    for L, d in ((32, fr), (48, fr48)):
        a = np.median([life(load(d, "living", 0.03, s)) for s in SEEDS48])
        b = np.median([life(load(d, "living", 0.1, s)) for s in SEEDS48])
        u = np.median([life(load(d, "uniform", 1.0, s)) for s in SEEDS48])
        cs[L] = ((a - b) / (1 / 0.03 - 1 / 0.1), a, b, u)
    ok_s = all(np.isfinite(cs[L][0]) and cs[L][0] > 0 and np.isfinite(cs[L][3]) and cs[L][3] > 0 for L in cs)
    rc_, ru_ = (cs[48][0] / cs[32][0], cs[48][3] / cs[32][3]) if ok_s else (float("nan"), float("nan"))
    ratio = rc_ / ru_ if ok_s else float("nan")
    res["SCALE"] = bool(ok_s and SCALE_RANGE[0] <= ratio <= SCALE_RANGE[1])
    print(f"SCALE: c_32 {cs[32][0]:.1f}, c_48 {cs[48][0]:.1f}, ratio {rc_:.2f}; the uniform lattice's median lifetime "
          f"{cs[32][3]:.0f} and {cs[48][3]:.0f}, ratio {ru_:.2f}; ratio of the two ratios {ratio:.2f} (asked {SCALE_RANGE[0]} to "
          f"{SCALE_RANGE[1]}): {'HOLDS' if res['SCALE'] else 'FAILS'}")
    print("\nSUMMARY: " + ", ".join(f"{k} {'holds' if v else 'fails'}" for k, v in res.items()))
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "repro":
        sys.exit(repro(sys.argv[2]))
    if mode == "lines":
        sys.exit(lines(sys.argv[2].rstrip("/")))
    sys.exit(__doc__)
