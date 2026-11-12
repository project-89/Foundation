"""Worker law_data_first, part 3 (23:31 MST; POST HOC; no organism is run).
1. Bootstrap of the paired depth step c(128) - c(64) under each joint form (units = (seed, path), ladder + C64d), plus the
   measurement noise of a mean over N new paired seeds (single-run shift sd 0.200 from analysis2, so a per-seed
   difference has sd 0.283): 90% prediction intervals for the measured mean step.
2. The same for an in-domain replication on new fresh seeds (16, 32, 64 back): the steps c(32) - c(16), c(64) - c(32),
   from the free per-depth shifts of the development cells (bootstrap over runs) plus new-sample noise.
3. Closed-form wear at 128 back from the wear law (11.225) and the forecast's calibration (m0 0.7110, s0 0.0240,
   kap 0.00314, mature bar 0.583): a filler cue played k times a trial, hearings 15.2 k P (ignoring the feedback of
   failed tests and the bend above 14,000 hearings, both of which make this an overstatement).
usage: python3 -B analysis3.py > analysis3.out"""
import math
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, "/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_data_first")
import analysis as M

rng = np.random.default_rng(311)
NB = 400
SD_DIFF = 0.200 * math.sqrt(2)


def phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def main():
    rows = M.load()
    lad = lambda r: r["arm"] == "ladder"
    p4, _, _ = M.judge_fit(M.cells_of(rows, lad))
    A, k = float(p4[0]), float(p4[1])
    units = sorted(set((r["s"], r["t"]) for r in rows if r["arm"] in ("ladder", "c64d")))
    print("1. paired step c(128) - c(64), joint fit (ladder + C64d), 90% intervals")
    for form in ("F0", "F1", "F2", "F3", "F4"):
        joint = defaultdict(list)
        for r in rows:
            if r["ok"] and r["arm"] in ("ladder", "c64d"):
                joint[(r["D"], r["P"])].append(r["acc"])
        q = M.fit_form(form, joint, A, k)[0]
        d0 = float(np.atleast_1d(M.cform(form, 128.0, q))[0] - np.atleast_1d(M.cform(form, 64.0, q))[0])
        bs = []
        for _ in range(NB):
            pick = [units[i] for i in rng.integers(len(units), size=len(units))]
            cc = defaultdict(list)
            for u in pick:
                for r in rows:
                    if r["ok"] and r["arm"] in ("ladder", "c64d") and (r["s"], r["t"]) == u:
                        cc[(r["D"], r["P"])].append(r["acc"])
            qb = M.fit_form(form, cc, A, k)[0]
            bs.append(float(np.atleast_1d(M.cform(form, 128.0, qb))[0] - np.atleast_1d(M.cform(form, 64.0, qb))[0]))
        bs = np.array(bs)
        line = f"  {form}: step {d0:+.3f}, fit-only 90% [{np.percentile(bs, 5):+.3f}, {np.percentile(bs, 95):+.3f}]"
        for n in (8, 12):
            sim = bs + rng.normal(0, SD_DIFF / math.sqrt(n), size=len(bs))
            line += f"; measured mean of {n} paired seeds 90% [{np.percentile(sim, 5):+.3f}, {np.percentile(sim, 95):+.3f}]"
        print(line)

    print("\n2. in-domain replication on new fresh seeds: per-seed steps from the development cells' free shifts")
    groups = {16: lambda r: lad(r) and r["D"] == 16, 32: lambda r: lad(r) and r["D"] == 32,
              64: lambda r: r["arm"] == "c64d"}
    bsh = defaultdict(list)
    runs = {D: sorted(set(r["name"] for r in rows if f(r))) for D, f in groups.items()}
    by = {n: [r for r in rows if r["name"] == n] for D in runs for n in runs[D]}
    c0 = {D: M.free_shift(M.cells_of(rows, f), A, k) for D, f in groups.items()}
    for _ in range(NB):
        for D in groups:
            pick = [runs[D][i] for i in rng.integers(len(runs[D]), size=len(runs[D]))]
            cc = defaultdict(list)
            for n in pick:
                for r in by[n]:
                    if r["ok"]:
                        cc[(r["D"], r["P"])].append(r["acc"])
            bsh[D].append(M.free_shift(cc, A, k))
    for a, b in ((16, 32), (32, 64)):
        st = np.array(bsh[b]) - np.array(bsh[a])
        for n in (8, 12):
            sim = st + rng.normal(0, SD_DIFF / math.sqrt(n), size=len(st))
            print(f"  c({b}) - c({a}) = {c0[b] - c0[a]:+.3f}; with {n} new paired seeds, 90% "
                  f"[{np.percentile(sim, 5):+.3f}, {np.percentile(sim, 95):+.3f}]")

    print("\n3. closed-form wear at 128 back (law + forecast calibration; an overstatement above 14,000 hearings)")
    m0, s0, kap, bar, rho = 0.7110, 0.0240, 0.00314, 0.583, 2.572e-5
    for kk in (4, 8, 12, 16):
        out = []
        for P in (48, 96, 120, 160):
            n = 15.2 * kk * P
            c = 1 / math.sqrt(1 + 1.01 / n + rho * n)
            f = phi((bar - m0 * c) / math.sqrt(s0 ** 2 + kap * (1 - c * c)))
            out.append(f"P{P}: hearings {n:,.0f}, clean {c:.3f}, fails {f:.3f}")
        print(f"  cue played {kk} times a trial: " + "; ".join(out))
    print("  (32 back: 31 filler plays a trial, busiest cue 4; 64 back: 63 plays, busiest 6-9 (11.225 forecast table); "
          "128 back: 127 plays over 16 filler cues, mean 7.9 a cue)")


if __name__ == "__main__":
    main()
