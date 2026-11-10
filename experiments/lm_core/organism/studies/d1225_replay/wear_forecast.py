"""11.225 follow-up: FROM THE WEAR LAW TO THE SHARE OF SEARCHES THAT ACCEPT NOTHING, with no saved organism.
A filler cue played k times a trial is heard 16 k times per unit of the per-combination count P. Its key's trace
takes in U of the presentations that pass its bar; its clean match follows the wear law c(n) = 1 / sqrt(1 + A0 / n
+ RHO n); a presentation fails its bar with chance f(c) = Phi((BAR - m0 c) / sqrt(s0^2 + kap (1 - c^2))), with m0,
s0, kap fitted on the filler pairs of the twenty saved organisms at 16 to 32 back (noisy_keys.py's outputs).
The forecast share over a stretch is the mean over P of sum_q k_q f(c(n_q(P))) / (depth + 1).
usage: wear_forecast.py OUT_DIR RUNS_DIR SNAPSHOT_STUDIES   (prints the check on the twenty, then the 64-back forecast,
which uses the world generator only: no 64-back run output is opened)"""
import json
import math
import os
import sys

import numpy as np

A0, RHO, U, BAR, COMBOS = 1.01, 2.572e-5, 0.95, 0.583, 16
SEEN = ["HZ32_105_t3", "HZ32_106_t3"] + [f"L32_{s}_t{t}" for s in (105, 106) for t in range(3)]
NEW = [f"L{d}_{s}_t{t}" for d in (16, 24) for s in (105, 106) for t in range(3)]


def phi(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def clean_of(n):
    return 1.0 / math.sqrt(1.0 + A0 / max(n, 1.0) + RHO * n)


def forecast(fillers, depth, marks, fit):
    """marks: rising list of P; returns the forecast share on each stretch (0 to marks[0], marks[0] to marks[1], ...)."""
    m0, s0, kap = fit
    plays = {}
    for q in fillers:
        plays[q] = plays.get(q, 0) + 1
    n = {q: 0.0 for q in plays}
    out, acc, cnt, j = [], 0.0, 0, 0
    for P in range(1, marks[-1] + 1):
        share = 0.0
        for q, k in plays.items():
            c = clean_of(n[q]) if n[q] >= 8 else 1.0
            f = phi((BAR - m0 * c) / math.sqrt(s0 ** 2 + kap * (1 - c ** 2))) if n[q] >= 8 else 0.0
            share += k * f
            n[q] += COMBOS * k * U * (1.0 - f)
        acc += share / (depth + 1)
        cnt += 1
        if P == marks[j]:
            out.append(acc / cnt)
            acc, cnt, j = 0.0, 0, j + 1
    return out, n, plays


def main():
    d, runs, studies = sys.argv[1:4]
    pairs = []
    for nme in SEEN + NEW:
        r = json.load(open(f"{d}/P_{nme}.json"))
        pairs += [v for v in r["pairs"] if v["cue"] >= r["K"] + 2 and v["mature"] and v["n"] >= 50]
    c = np.array([v["clean"] for v in pairs]); mu = np.array([v["noisy_mean"] for v in pairs])
    sd = np.array([v["noisy_sd"] for v in pairs]); fl = np.array([v["fail"] for v in pairs])
    m0 = float((c * mu).sum() / (c * c).sum())
    X = np.stack([np.ones_like(c), 1 - c ** 2], axis=1)
    (s02, kap), *_ = np.linalg.lstsq(X, sd ** 2, rcond=None)
    fit = (m0, math.sqrt(max(s02, 0.0)), float(kap))
    pf = np.array([phi((BAR - m0 * x) / math.sqrt(fit[1] ** 2 + fit[2] * (1 - x ** 2))) for x in c])
    print(f"fit on {len(pairs)} mature filler pairs: noisy mean = {m0:.4f} x clean (largest miss {np.abs(mu - m0 * c).max():.4f});"
          f" noisy sd^2 = {fit[1]:.4f}^2 + {fit[2]:.5f} (1 - clean^2); fail from the fit against the pair's own:"
          f" correlation {np.corrcoef(pf, fl)[0, 1]:.3f}, median |miss| {np.median(np.abs(pf - fl)):.4f}, largest {np.abs(pf - fl).max():.3f}")
    print("check on the twenty (forecast from the filler sequence alone against the run's own counters):")
    rows = []
    for nme in SEEN + NEW:
        r = json.load(open(f"{d}/P_{nme}.json"))
        cks = json.load(open(f"{runs}/{nme}.json.law.json"))["checkpoints"]
        marks = sorted(int(x["P"]) for x in cks)
        st = {int(x["P"]): x["stats"] for x in cks}
        depth = len(r["fillers"]) + 1
        fc, n_end, plays = forecast(r["fillers"], depth, marks, fit)
        prev = None
        line = []
        for P, f in zip(marks, fc):
            na = st[P]["no_accept"] - (st[prev]["no_accept"] if prev is not None else 0)
            se = st[P]["searches"] - (st[prev]["searches"] if prev is not None else 0)
            meas = na / max(se, 1)
            rows.append((nme, depth, prev or 0, P, f, meas))
            line.append(f"{prev or 0}-{P}: {f:.4f} / {meas:.4f}")
            prev = P
        print(f"   {nme} (depth {depth}, most plays {max(plays.values())}): " + "; ".join(line))
    big = [(f, m) for _, _, _, _, f, m in rows if m >= 0.01]
    ra = np.array([f / m for f, m in big])
    print(f"   stretches with a measured share of at least 0.01: {len(big)}; forecast / measured median {np.median(ra):.3f},"
          f" quartiles {np.percentile(ra, 25):.3f}, {np.percentile(ra, 75):.3f}, range {ra.min():.3f}-{ra.max():.3f};"
          f" correlation of the logs {np.corrcoef(np.log([f for f, _ in big]), np.log([m for _, m in big]))[0, 1]:.3f}")
    small = [(f, m) for _, _, _, _, f, m in rows if m < 0.01]
    print(f"   stretches with a measured share under 0.01: {len(small)}; forecast there: median {np.median([f for f, _ in small]):.4f},"
          f" most {max(f for f, _ in small):.4f}")
    json.dump({"fit": fit, "rows": rows}, open(f"{d}/forecast_check.json", "w"), indent=1)
    if len(sys.argv) > 4 and sys.argv[4] == "check":
        return
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp
    print("forecast for 64 back (K 8, P 120, marks 48, 96, 120; from the world generator alone):")
    res = {}
    for seed in (105, 106, 1301, 1302, 1303, 1304, 1305, 1306, 1307, 1308):
        _, fillers = rp.hw.make_history_world(seed, 8, 64, 2, width=64)
        fillers = [int(x) for x in fillers]
        fc, n_end, plays = forecast(fillers, 64, [48, 96, 120], fit)
        ks = sorted(plays.values(), reverse=True)
        top = max(n_end.values())
        res[seed] = {"plays": ks, "forecast": fc, "n_end_max": top, "clean_end_min": clean_of(top)}
        print(f"   seed {seed}: {len(fillers)} fillers over {len(plays)} cues, plays per trial {ks};"
              f" forecast 0-48 {fc[0]:.4f}, 48-96 {fc[1]:.4f}, 96-120 {fc[2]:.4f};"
              f" the busiest key at the end: n {top:.0f}, clean {clean_of(top):.3f}")
    json.dump(res, open(f"{d}/forecast_64.json", "w"), indent=1)


if __name__ == "__main__":
    main()
