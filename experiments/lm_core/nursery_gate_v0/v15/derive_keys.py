#!/usr/bin/env python3
"""HOW SHARP ARE THE KEYS? The standing arm's keys against the W1 cue format's information floor (DESIGN 11.37; the
decision rule declared there before the numbers; held-out seeds 201-208; no learning outcome).

The canon (v08/DESIGN.md A1-A2): with one presentation, kappa 4 and 1/3 of 16 sites masked, the best-matching CLEAN
key (the direction a CRM key converges to) is wrong only 0.15-0.31% of the time, but any absolute familiar/new
threshold costs about 3.4% at best (theta ~0.60); pooling two presentations would allow theta 0.70 at ~0.25%. Key
direction cannot beat that floor: it is set by the cue's information. Whether the standing arm's keys sit AT the floor
is what this measures.

PART 1 (the floor): for random 16-site cue codes, IDEAL keys (the clean code's conjugate), and presentations drawn as
World1.present (von Mises kappa 4, 5 of 16 masked):
- own match and the best match among the other 11 cues' keys, per presentation;
- the ranking error (another key matches better), and the least total error of one absolute threshold theta (own below
  theta, or another key at or above it), for one presentation and for two pooled (the two presentations' masked phasors
  summed before matching).
PART 2 (the standing arm): FEMSG replayed on held-out seeds 201-208 through A and B training (the retain suite's own
streams). Then, for every carved register:
- its key's overlap with each of the 12 cues' clean codes: the best cue, the overlap, and the second best (a CO-TENANT
  key holds two cues);
- for every cue, 400 fresh presentations matched against all carved registers' ACTUAL keys and against IDEAL keys for
  the same register-to-cue assignment: own p05/p50, best-other p99, ranking error, and the threshold error at the
  mature bar V_OWN 0.583.
usage: derive_keys.py [--part 1|2] [--workers 8]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402

OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d254_keys")
N_SITES, KAPPA, MASKED = 16, 4.0, 5
V_OWN = 0.583


def draw(code, rng, n):
    noisy = code[None, :] + rng.vonmises(0.0, KAPPA, size=(n, N_SITES))
    mask = np.ones((n, N_SITES), dtype=bool)
    for row in range(n):
        mask[row, rng.choice(N_SITES, size=MASKED, replace=False)] = False
    return np.where(mask, np.exp(1j * noisy), 0.0)


def match(K, u):
    """key_match: mean over the key's rows of |K_r . u| / (|K_r| |u|); K (rows, 16), u (n, 16) -> (n,)."""
    num = np.abs(u @ K.T)
    den = np.linalg.norm(K, axis=1)[None, :] * np.linalg.norm(u, axis=1)[:, None] + 1e-12
    return (num / den).mean(axis=1)


def best_threshold(own, other):
    thetas = np.linspace(0.3, 0.9, 121)
    err = [float(np.mean(own < t) + np.mean(other >= t)) / 2 for t in thetas]
    i = int(np.argmin(err))
    return round(float(thetas[i]), 3), round(err[i], 4)


def part1(n_cues=12, n_worlds=200, n_pres=40):
    rng = np.random.default_rng(254)
    out = {}
    for pooled in (1, 2):
        own_all, oth_all, rank = [], [], []
        for _ in range(n_worlds):
            codes = rng.uniform(-np.pi, np.pi, (n_cues, N_SITES))
            keys = np.exp(-1j * codes)[:, None, :]                        # ideal one-row keys, conj of the code
            for c in range(n_cues):
                u = sum(draw(codes[c], rng, n_pres) for _ in range(pooled))
                m = np.stack([match(keys[k], u) for k in range(n_cues)], axis=1)
                own, others = m[:, c], np.delete(m, c, axis=1).max(axis=1)
                own_all.append(own)
                oth_all.append(others)
                rank.append(others > own)
        own, oth, rank = np.concatenate(own_all), np.concatenate(oth_all), np.concatenate(rank)
        theta, err = best_threshold(own, oth)
        out[str(pooled)] = {"own_p05": round(float(np.quantile(own, 0.05)), 3), "own_p50": round(float(np.median(own)), 3),
                            "other_best_p95": round(float(np.quantile(oth, 0.95)), 3),
                            "other_best_p99": round(float(np.quantile(oth, 0.99)), 3),
                            "ranking_error": round(float(rank.mean()), 4), "best_theta": theta, "threshold_error": err}
        print(f"part 1, {pooled} presentation(s), {n_cues} cues, ideal keys: {out[str(pooled)]}")
    return out


def job(seed):
    variant = "lv-resC-cal-L4-MV583-FEMSG"
    world = T.make_bandit_world(seed)
    sc = T.make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    T.evaluate(sc, world, "A", 0)
    T.train(sc, world, world.cues("A"), T.CFG["per_cue"], rng)
    T.evaluate(sc, world, "A", 0)
    T.evaluate(sc, world, "B", 1)
    T.train(sc, world, world.cues("B"), T.CFG["per_cue"], rng)
    cues = list(world.cues("A")) + list(world.cues("B"))
    codes = {int(c): np.asarray(world.cue_codes[c]) for c in cues}
    regs, C = sc._registers(), sc.organism.C
    carved = [m for m in range(sc.n_registers) if sc.carved[m]]
    K = {m: C[np.ix_(regs[m], np.arange(16))] for m in carved}
    clean = {c: np.exp(1j * codes[c])[None, :] for c in cues}
    ov = {m: {c: float(match(K[m], clean[c])[0]) for c in cues} for m in carved}
    reg_rows = []
    for m in carved:
        srt = sorted(ov[m].items(), key=lambda kv: -kv[1])
        reg_rows.append({"register": m, "n_acc": int(sc.n_acc[m]), "best_cue": srt[0][0], "best": round(srt[0][1], 3),
                         "second_cue": srt[1][0], "second": round(srt[1][1], 3)})
    home = {c: max(carved, key=lambda m: ov[m][c]) for c in cues}
    prng = np.random.default_rng([seed, 254])
    cue_rows = []
    for c in cues:
        u = draw(codes[c], prng, 400)
        act = np.stack([match(K[m], u) for m in carved], axis=1)         # actual keys (K . u, as key_match)
        # ideal keys: each carved register keeps its assignment (best cue) with that cue's clean conjugate as its key
        ideal = np.stack([match(np.exp(-1j * codes[ov_best])[None, :], u)
                          for ov_best in (max(ov[m], key=ov[m].get) for m in carved)], axis=1)
        hi = carved.index(home[c])
        row = {"cue": int(c), "home": int(home[c]), "home_clean_overlap": round(ov[home[c]][c], 3)}
        for name, M in (("actual", act), ("ideal", ideal)):
            own, oth = M[:, hi], np.delete(M, hi, axis=1).max(axis=1)
            row[name] = {"own_p05": round(float(np.quantile(own, 0.05)), 3), "own_p50": round(float(np.median(own)), 3),
                         "other_p99": round(float(np.quantile(oth, 0.99)), 3),
                         "ranking_error": round(float(np.mean(oth > own)), 4),
                         "error_at_v_own": round(float(np.mean(own < V_OWN) + np.mean(oth >= V_OWN)) / 2, 4)}
        cue_rows.append(row)
    return {"seed": seed, "registers": reg_rows, "cues": cue_rows}


def part2(workers):
    with mp.get_context("spawn").Pool(min(workers, 8)) as pool:
        res = sorted(pool.imap_unordered(job, list(range(201, 209))), key=lambda r: r["seed"])
    regs = [r for x in res for r in x["registers"]]
    cues = [c for x in res for c in x["cues"]]
    cot = [r for r in regs if r["second"] >= 0.5]
    print(f"part 2: {len(regs)} carved registers; key overlap with its best cue: median "
          f"{np.median([r['best'] for r in regs]):.3f} (p10 {np.quantile([r['best'] for r in regs], 0.1):.3f}); "
          f"second-best overlap >= 0.5 (co-tenant keys): {len(cot)}")
    for name in ("actual", "ideal"):
        g = lambda k: [c[name][k] for c in cues]
        print(f"part 2, {name} keys over {len(cues)} cues: own p05 median {np.median(g('own_p05')):.3f}, own p50 median "
              f"{np.median(g('own_p50')):.3f}, other p99 median {np.median(g('other_p99')):.3f}; ranking error mean "
              f"{np.mean(g('ranking_error')):.4f}; error at V_OWN mean {np.mean(g('error_at_v_own')):.4f}")
    worst = sorted(cues, key=lambda c: -(c["actual"]["ranking_error"] - c["ideal"]["ranking_error"]))[:6]
    for c in worst:
        print(f"  largest gaps: cue {c['cue']} home {c['home']} (clean overlap {c['home_clean_overlap']}): ranking actual "
              f"{c['actual']['ranking_error']} ideal {c['ideal']['ranking_error']}")
    return {"runs": res}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="1")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    out = part1() if a.part == "1" else part2(a.workers)
    json.dump(out, open(os.path.join(OUT, f"derive_keys_part{a.part}.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
