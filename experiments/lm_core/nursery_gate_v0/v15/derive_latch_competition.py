#!/usr/bin/env python3
"""Key selectivity, derived (the step after DESIGN 11.13). Does competition between registers open the latch window, and
which keys does that need?

1. Load is a shift of the site parameter. A depth-k latch (potential k x landau(mu, g, s)) under an inhibitory load delta
   (another engaged module: delta = 2 lam A) is k times a k = 1 unit with mu' = mu - delta / k. So everything depends on
   delta / k: the switch-on force h_on(k, delta) = k h_on1(mu - delta/k), and an older engaged latch survives (bistable)
   while disc(mu') = g^2 + 4 mu' s > 0, i.e. delta / k < disc / (4 s) (= 0.05 for the W1 unit; LatchWindow
   bistable_zeros_iff). At that limit a rival's switch-on threshold is h_on1(-g^2/(4s)) / h_on1(mu) times its unloaded
   value: the most competition can do while older memories stay latched.
2. So the competitive window: the own register switches on (q01 of its current > k h_on1, unloaded: it is the first to
   engage), a rival never does once the winner (or an older latch) holds it at the coexistence load (q99 of the largest
   rival current < k h_on1 x factor), and the race goes to the right register (own current > every rival's). Nonempty
   iff the key selectivity S = q01(own) / q99(max rival) exceeds 1 / factor.
3. Measured for four key sets on the trained organism (the d230 scaffold, A6, per_cue 24, 8 organisms; currents
   |sum_j C_hj w_j| per hidden unit (the threshold is per unit), averaged over the register's two units, sensory units
   after 300 settle steps under a W1 presentation of
   every A6 cue): W1 (birth keys 0.3), small birth keys (0.03), their learned part only (C - C_birth on the P -> H rows:
   the birth component removed), and ideal formed keys (conj(code) at each unit's trained row norm: the CRM limit, same
   strength, ideal direction); then the trained and ideal directions with every row at one common norm (norm balance:
   a register with stronger keys out-drives the right one for any cue); and the canon's own formed keys, the W1
   learner's crm_key (normalized running mean of the settled hidden-sensory correlation, row norm 4 init_ph), which the
   minimal scaffold of d230-d235 never had. For each: S, the race error P(max rival >= own), and the window.
usage: derive_latch_competition.py [--workers 2]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]

from minimal_scaffold import W1_BODY  # noqa: E402

MU, G, S = W1_BODY["mu_h"], W1_BODY["g_h"], W1_BODY["s6_h"]
OUT = os.path.join(ROOT, "v09", "artifacts", "v014_dev", "d237_competition")


def h_on1(mu, g=G, s=S, n=200001):
    """Switch-on force of a k = 1 unit with site parameter mu: the largest restoring force -(mu + g a^2 - s a^4) a on
    the quiet side of the barrier (a in [0, a_barrier]); a drive above it removes the quiet fixed point."""
    disc = g * g + 4 * mu * s
    a_b = math.sqrt((g - math.sqrt(max(disc, 0.0))) / (2 * s))
    a = np.linspace(0.0, a_b, n)
    return float(np.max(-(mu + g * a ** 2 - s * a ** 4) * a))


def barrier1(mu, g=G, s=S):
    """The k = 1 barrier seen from the engaged state, V(rho_minus) - V(rho_plus), V = landau(mu, g, s)."""
    disc = g * g + 4 * mu * s
    if disc <= 0:
        return 0.0
    r1, r2 = (g - math.sqrt(disc)) / (2 * s), (g + math.sqrt(disc)) / (2 * s)
    V = lambda r: -(mu / 2) * r - (g / 4) * r ** 2 + (s / 6) * r ** 3  # noqa: E731
    return V(r1) - V(r2)


def loaded_dwell(k, mu, T=0.05, n=2000, steps=60000, dt=0.01, seed=0):
    """Isolated latch with potential k x landau(mu, g, s) started engaged: mean time to fall quiet (below half the
    barrier amplitude), or None with the fraction still engaged at the horizon (derive_latch_depth.dwell, any mu)."""
    disc = G * G + 4 * mu * S
    ab, ae = math.sqrt((G - math.sqrt(disc)) / (2 * S)), math.sqrt((G + math.sqrt(disc)) / (2 * S))
    rng = np.random.default_rng(seed)
    w = np.full(n, ae + 0j)
    alive, t_out = np.ones(n, bool), np.full(n, np.nan)
    sc = math.sqrt(2 * T * dt)
    for i in range(steps):
        a2 = (w * w.conj()).real
        w = w + dt * k * (mu + G * a2 - S * a2 * a2) * w + sc * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        out = alive & (np.abs(w) < 0.5 * ab)
        t_out[out] = (i + 1) * dt
        alive &= ~out
    return (float(np.nanmean(t_out)) if alive.sum() == 0 else None), float(alive.mean()), steps * dt


def currents_job(job):
    """Per presentation of each trained A6 cue: the own register's current and every rival register's, for four key
    sets. Keys are the P -> H coupling rows of a register's two units."""
    seed, init_ph = job
    from minimal_scaffold import MinimalScaffold
    from test_minimal_scaffold import train
    from w1.organism_w1 import P, Body, Organism, init_state, langevin
    from world1 import make_bandit_world
    world = make_bandit_world(seed)
    org = Organism.grow(Body(**{**W1_BODY, "init_ph": init_ph}), [seed, 101], [seed, 202, 0])
    sc = MinimalScaffold(organism=org, codes=world.action_codes, hard_gate=True)
    train(sc, world, world.cues("A"), 24, np.random.default_rng([seed, 7]))
    full = np.ones(16, dtype=bool)
    A6 = world.cues("A")
    reg = {c: sc.find_or_assign_register(world.cue_codes[c], full, learn=False) for c in A6}
    size = org.body.n_hidden // org.body.modules
    units = {c: np.arange(32 + reg[c] * size, 32 + (reg[c] + 1) * size) for c in A6}
    # copies: the scaffold's hard gate zeroes the other registers' rows of the CURRENT org.C array in place during a
    # settle and then installs a copy, so a held reference to org.C would be corrupted by the CRM settles below
    C, C0 = sc.organism.C.copy(), sc.C0.copy()
    trained = {c: C[np.ix_(units[c], np.arange(16))] for c in A6}
    learned = {c: (C - C0)[np.ix_(units[c], np.arange(16))] for c in A6}
    # ideal formed keys AT THE TRAINED KEYS' STRENGTH: each unit's row is conj(exp(i code)) scaled to that unit's
    # trained row norm, so the ideal and trained sets differ only in direction
    ideal = {c: np.linalg.norm(trained[c], axis=1, keepdims=True) / 4.0
             * np.conj(np.exp(1j * world.cue_codes[c]))[None] for c in A6}
    # the same two directions with every unit's row at one common norm (the mean trained row norm): norm balance
    common = float(np.mean([np.linalg.norm(trained[c], axis=1) for c in A6]))
    trained_n = {c: trained[c] * (common / np.linalg.norm(trained[c], axis=1, keepdims=True)) for c in A6}
    ideal_n = {c: ideal[c] * (common / np.linalg.norm(ideal[c], axis=1, keepdims=True)) for c in A6}
    # the canonical W1 key writer (learners_w1.RewardSegEP.crm_key): per register, the running mean over its own cue's
    # presentations of the settled correlation w_h conj(w_P), every sample and the mean row-normalized to 4 init_ph
    # (computed on the trained organism without writing it back)
    crm, crm_rng, target = {}, np.random.default_rng([seed, 9]), 4.0 * init_ph
    for c in A6:
        rows = None
        for i in range(24):
            x, msk = world.present(c, crm_rng, 1)
            _, samples = sc._settle(reg[c], x, msk, rng=crm_rng)
            free = samples.reshape(-1, sc.organism.N)
            smp = (free[:, units[c]].T @ np.conj(free[:, 0:16])) / free.shape[0]
            smp = smp * (target / np.maximum(np.linalg.norm(smp, axis=1, keepdims=True), 1e-12))
            rows = smp if rows is None else (i * rows + smp) / (i + 1)
            rows = rows * (target / np.maximum(np.linalg.norm(rows, axis=1, keepdims=True), 1e-12))
        crm[c] = rows
    keysets = {"trained": lambda c: trained[c],
               "learned_part": lambda c: learned[c],
               "ideal": lambda c: ideal[c],
               "trained_norm": lambda c: trained_n[c],
               "ideal_norm": lambda c: ideal_n[c],
               "crm": lambda c: crm[c]}
    rng = np.random.default_rng([seed, 5])
    out = {k: {"own": [], "rival": []} for k in keysets}
    for c in A6:
        x, m = world.present(c, rng, 16)
        w, _ = langevin(init_state(rng, 16, sc.organism.N), sc.organism, rng, 300, x, m)
        wP = w[:, P]
        for name, key in keysets.items():
            # per-UNIT current magnitudes |sum_j C_hj w_j| (the switch-on threshold is per unit, as in d235), averaged
            # over the register's two units
            cur = {d: np.abs(wP @ key(d).T).mean(axis=1) for d in A6}      # (16,) per register

            out[name]["own"].extend(cur[c].tolist())
            out[name]["rival"].extend(np.max([cur[d] for d in A6 if d != c], axis=0).tolist())
    return {"seed": seed, "init_ph": init_ph, "distinct_registers": len(set(reg.values())) == len(A6), "currents": out}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    h1 = h_on1(MU)
    disc = G * G + 4 * MU * S
    load_max = disc / (4 * S)
    factor = h_on1(MU - load_max * (1 - 1e-9)) / h1
    print(f"1. W1 hidden unit (mu {MU}, g {G}, s {S}): h_on1 = {h1:.4f}; disc = {disc:.3f}; an older latch survives load "
          f"delta/k < {load_max:.3f}; at that load a rival's switch-on threshold is x{factor:.3f}")
    for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
        d = frac * load_max * (1 - 1e-9)
        print(f"   delta/k = {d:.4f}: h_on1(mu - delta/k) = {h_on1(MU - d):.4f} (x{h_on1(MU - d) / h1:.3f})")
    print(f"   => the competitive window is nonempty iff key selectivity S = q01(own)/q99(max rival) > {1 / factor:.3f}")
    jobs = [(s, ip) for ip in (0.3, 0.03) for s in range(101, 109)]
    with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
        rows = pool.map(currents_job, jobs)
    summary = []
    print("\n2. Currents over the register's two units, 8 organisms x 6 cues x 16 presentations")
    for ip in (0.3, 0.03):
        rr = [r for r in rows if r["init_ph"] == ip]
        for name in ("trained", "learned_part", "ideal", "trained_norm", "ideal_norm", "crm"):
            own = np.concatenate([r["currents"][name]["own"] for r in rr])
            riv = np.concatenate([r["currents"][name]["rival"] for r in rr])
            q01, q99 = np.percentile(own, 1), np.percentile(riv, 99)
            S_ = q01 / q99
            race = float(np.mean(riv >= own))
            lo, hi = q99 / (factor * h1), q01 / h1
            summary.append({"init_ph": ip, "keys": name, "own_median": float(np.median(own)), "own_q01": q01,
                            "rival_median": float(np.median(riv)), "rival_q99": q99, "S": S_, "race_error": race,
                            "k_lo": lo, "k_hi": hi})
            print(f"  birth {ip:<4} {name:12s} own median {np.median(own):6.3f} q01 {q01:6.3f} | max rival median "
                  f"{np.median(riv):6.3f} q99 {q99:6.3f} | S {S_:.2f} race error {race:.4f} | window {lo:.1f} < k < "
                  f"{hi:.1f}{'' if lo < hi else '  (EMPTY)'}")
        print(f"  (registers distinct for all six cues: {sum(r['distinct_registers'] for r in rr)}/{len(rr)} organisms)")
    # 4. the load trade-off: inhibition raises rivals' thresholds but also loads every engaged latch toward its fold,
    # where the barrier vanishes, so the hold needs a deeper k. Hold requirement: mean dwell >= HOLD tu by the Arrhenius
    # fit of DESIGN 11.13 (ln dwell = 1.81 + 0.53 k dV/T, isolated latch), applied at the loaded site parameter.
    T, HOLD, A_mod, MARGIN = 0.05, 100.0, 2 * (G + math.sqrt(disc)) / (2 * S), 1.05
    need = (math.log(HOLD) - 1.81) / 0.53
    print(f"\n4. Load trade-off (hold >= {HOLD:.0f} tu needs k dV/T >= {need:.2f}; engaged module A = {A_mod:.3f})")
    loads = []
    for x in np.linspace(0.0, 0.045, 19):
        f_x = h_on1(MU - x) / h1
        dV = barrier1(MU - x)
        loads.append({"load_per_k": float(x), "factor": f_x, "S_needed": 1 / f_x, "barrier": dV,
                      "k_hold": need * T / dV})
        print(f"  delta/k {x:.4f}: rivals x{f_x:.3f} (S needed {1 / f_x:.3f}); loaded barrier {dV:.5f}; "
              f"k_hold {need * T / dV:6.1f}")
    design = {}
    crm = next(s for s in summary if s["init_ph"] == 0.03 and s["keys"] == "crm")
    ok = [L for L in loads if crm["S"] * L["factor"] >= MARGIN]
    if ok:
        L = ok[0]                                  # the least load that gives the CRM keys a window >= 5% wide
        k_star = L["k_hold"]
        lo0, hi0 = crm["rival_q99"] / (L["factor"] * h1), crm["own_q01"] / h1      # window at the CRM norm 0.12
        B_star = 0.12 * k_star / math.sqrt(lo0 * hi0)                              # centre it (geometric) on k*
        lam_star = L["load_per_k"] * k_star / (2 * A_mod)
        m_dw, alive, hor = loaded_dwell(k_star, MU - L["load_per_k"])
        design = {"load_per_k": L["load_per_k"], "factor": L["factor"], "k_star": k_star, "lam_star": lam_star,
                  "key_norm_star": B_star, "window_at_B_star": [lo0 * B_star / 0.12, hi0 * B_star / 0.12],
                  "loaded_dwell_sim": m_dw, "loaded_alive_at_horizon": alive, "horizon": hor}
        print(f"  CRM keys (S {crm['S']:.2f}): least load with a >= 5% window: delta/k = {L['load_per_k']:.4f} "
              f"(rivals x{L['factor']:.3f}); k* = {k_star:.1f}; lam* = {lam_star:.3f}; CRM key norm B* = {B_star:.3f} "
              f"per unit (window {lo0 * B_star / 0.12:.1f} < k < {hi0 * B_star / 0.12:.1f})")
        print(f"  check by simulation: an isolated latch at k* under that load "
              + (f"falls quiet after {m_dw:.0f} tu on average" if m_dw is not None
                 else f"is still engaged in {alive:.0%} of {2000} copies at {hor:.0f} tu"))
    with open(os.path.join(OUT, "derivation.json"), "w") as f:
        json.dump({"h_on1": h1, "disc": disc, "load_max_per_k": load_max, "competition_factor": factor,
                   "S_needed": 1 / factor, "summary": summary, "load_tradeoff": loads, "design": design,
                   "per_organism": [{k: v for k, v in r.items() if k != "currents"} for r in rows]}, f, indent=1)


if __name__ == "__main__":
    main()
