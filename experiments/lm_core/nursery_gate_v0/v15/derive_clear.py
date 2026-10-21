#!/usr/bin/env python3
"""THE BETWEEN-ITEM CLEAR, derived (DESIGN 11.36): how deep a broadcast quench of the free gap must be to erase both
carriers of incumbency that 11.35 measured. Part 1 from canon parameters; part 2 on held-out seeds 201-208, with the
rule for the depth declared in DESIGN 11.36 before part 2's numbers. No learning outcome.

The clear: during the 100-step free gap before every presentation, every sensory (P) and hidden (H) unit's
excitability is lowered by q; L is untouched. One broadcast signal for two whole layers, addressed to no register.

PART 1 (canon parameters, single units, Langevin at T = 0.05, dt 0.01, 400 noise draws each):
- the REGISTER carrier: a W1 register (two units, mu_h -0.2, g = s = 1) leaving a presentation engaged at the driven
  amplitude 11.35 measured (module power ~4.5, so 1.5 per unit), against a quiet register (thermal start). Reported:
  the engaged register's module power after the gap, and its ratio to the quiet one's. LatchWindow.erased_iff: any
  q > disc/(4s) = 0.05 removes the engaged state; the gap's length decides whether it is gone in time.
- the SENSORY carrier: a P unit (mu_io = 1, g = -1, s = 0: supercritical, amplitude 1) holding the previous winner's
  phase. Reported: the imprint left after the gap, E[a cos(theta - theta_0)] / a_0. Without the clear it decays only by
  phase diffusion (MemoryKernel.gaussian_phase_coherence: e^{-D t}, D = T/a^2 = 0.05, so 0.95 after 1 tu); for
  q > mu_io the unit is subcritical and its amplitude, hence its imprint, decays.
PART 2 (full dynamics; FEMSG replays on held-out seeds 201-208 with derive_race.replay): on every practice race the
old home loses as is, the least key factor f* at which it wins 2 of 3 paired draws, from AS IS, from FRESH-HP (11.35:
hidden and sensory units reset, the key decides) and with the gap cleared at each q. Also the incumbent's module power
after a cleared gap.
usage: derive_clear.py [--part 1|2] [--workers 8]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import copy  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402

import numpy as np  # noqa: E402

import derive_race as R  # noqa: E402

OUT = os.path.join(R.T.ROOT, "v09", "artifacts", "v014_dev", "d253_clear")
QS = (0.0, 0.5, 1.0, 2.0, 4.0, 8.0)
T_, DT, GAP = 0.05, 0.01, 100


def evolve(w, mu, g, s, steps, rng, inhib=None):
    scale = np.sqrt(2.0 * T_ * DT)
    for _ in range(steps):
        a2 = np.real(w * np.conj(w))
        f = (mu + g * a2 - s * a2 * a2) * w
        w = w + DT * f + scale * (rng.standard_normal(w.shape) + 1j * rng.standard_normal(w.shape))
    return w


def part1():
    rng = np.random.default_rng(253)
    n = 400
    out = {}
    for q in QS:
        eng = np.full((n, 2), 1.5 + 0j)                                  # an engaged register, two units
        quiet = 0.1 * (rng.standard_normal((n, 2)) + 1j * rng.standard_normal((n, 2)))
        e = evolve(eng, -0.2 - q, 1.0, 1.0, GAP, rng)
        z = evolve(quiet, -0.2 - q, 1.0, 1.0, GAP, rng)
        pe, pz = float(np.mean(np.sum(np.abs(e) ** 2, axis=1))), float(np.mean(np.sum(np.abs(z) ** 2, axis=1)))
        p0 = np.ones(n, dtype=complex)                                    # a P unit at amplitude 1, phase 0
        p = evolve(p0, 1.0 - q, -1.0, 0.0, GAP, rng)
        imprint = float(np.mean(np.real(p)))
        out[str(q)] = {"engaged_power": round(pe, 3), "quiet_power": round(pz, 3), "ratio": round(pe / pz, 2),
                       "sensory_imprint": round(imprint, 3)}
        print(f"part 1, q {q}: register power after the gap engaged {pe:.3f} vs quiet {pz:.3f} (x{pe / pz:.1f}); "
              f"sensory imprint {imprint:.3f}")
    return out


def cleared(q):
    def mod(s):
        mu = np.zeros(s.organism.N)
        mu[0:16] -= q
        mu[32:] -= q
        s._gap_mu = lambda mu=mu: mu
    return mod


def scan_from(snap, cue, mask, target, noises, base):
    res = {}
    for f in R.FACTORS:
        res[str(f)] = R.wins(snap, cue, mask, True, None, target, noises,
                             lambda n, f=f: R.scale(target, f, base(n)))
    return next((f for f in R.FACTORS if res[str(f)] * 3 >= 2 * len(noises)), None), res


def gap_power(snap, q):
    s = copy.deepcopy(snap)
    cleared(q)(s)
    s.sub.run(s.gap, mu_extra=s._gap_mu())
    power = np.array([float(np.sum(np.abs(s.sub.w[0, u]) ** 2)) for u in s._registers()])
    order = np.argsort(-power)
    return [round(float(power[order[0]]), 3), round(float(power[order[1]]), 3)]


def job(args):
    seed, variant = args
    snaps, actual, _, old, _, _, _ = R.replay(seed, variant)
    rows = []
    for i, (snap, cue, mask) in enumerate(snaps):
        if actual[i]["race_winner"] == old:
            continue
        rival = actual[i]["race_winner"]
        noises = [[seed, i, j] for j in range(R.DRAWS)]
        regs = snap._registers()
        row = {"episode": i + 1, "rival": rival, "km_old": round(snap.key_match(cue, mask, regs[old]), 3),
               "km_rival": round(snap.key_match(cue, mask, regs[rival]), 3)}
        row["f_as_is"], _ = scan_from(snap, cue, mask, old, noises, lambda n: None)
        row["f_fresh_hp"], _ = scan_from(snap, cue, mask, old, noises, R.fresh_hp)
        for q in QS[1:]:
            row[f"f_clear_{q}"], _ = scan_from(snap, cue, mask, old, noises, lambda n, q=q: cleared(q))
            row[f"gap_power_{q}"] = gap_power(snap, q)
        rows.append(row)
    return {"seed": seed, "variant": variant, "old": old, "rows": rows}


def part2(workers):
    jobs = [(s, "lv-resC-cal-L4-MV583-FEMSG") for s in range(201, 209)]
    with mp.get_context("spawn").Pool(min(workers, 8, len(jobs))) as pool:
        res = sorted(pool.imap_unordered(job, jobs), key=lambda r: r["seed"])
    rows = [p for r in res for p in r["rows"]]
    print(f"part 2: {len(rows)} practice races lost by the old home on held-out seeds 201-208")
    grid = lambda f: len(R.FACTORS) if f is None else R.FACTORS.index(f)
    for r in res:
        for p in r["rows"]:
            print(f"  {r['seed']} ep {p['episode']}: key old {p['km_old']} rival {p['km_rival']}; f* as-is {p['f_as_is']} "
                  f"fresh-HP {p['f_fresh_hp']} " + " ".join(f"q{q}:{p[f'f_clear_{q}']}" for q in QS[1:]) +
                  f"; gap power at q 4 {p['gap_power_4.0']}")
    summary = {}
    for q in QS[1:]:
        ok = sum(grid(p[f"f_clear_{q}"]) <= grid(p["f_fresh_hp"]) + 1 for p in rows)
        summary[str(q)] = {"within_a_step_of_fresh_hp": ok, "n": len(rows)}
        print(f"part 2, q {q}: f*(cleared) within a grid step of f*(FRESH-HP) on {ok}/{len(rows)}")
    return {"runs": res, "summary": summary}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="1")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    out = part1() if a.part == "1" else part2(a.workers)
    json.dump(out, open(os.path.join(OUT, f"derive_clear_part{a.part}.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
