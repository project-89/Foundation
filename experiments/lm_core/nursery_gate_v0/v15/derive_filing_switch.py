#!/usr/bin/env python3
"""The switch for FILING, derived (d238 pre-registration, DESIGN 11.20). Held-out seeds 201-208; no learning outcome.

1. Linear excitation J between a register's two units cannot decouple the barriers (correcting 11.18's last bullet).
   On the in-phase manifold w1 = w2 = w the pair energy per unit is the Landau potential with mu -> mu + J, for the
   QUIET pair as much as the engaged one: the quiet pair's in-phase fluctuation relaxes at rate |mu + J|, so J is the
   mu shift of derive_latch_shape.py and brings back its hair trigger. Excitation that leaves the quiet state alone must
   vanish with the partner's amplitude: the cooperative term H = -J_c |w1|^2 |w2|^2 (the inhibition term with the
   opposite sign, inside a module) adds 2 J_c |w_partner|^2 to an engaged unit's site parameter (a gain shift g ->
   g + 2 J_c on the engaged in-phase manifold) and nothing to the quiet state's linearization. Shown numerically below.
2. Under the canon's key strengths the competition is not a latch race. With CRM keys (row norm 4 init_ph = 1.2) and the
   clamp (|w_P| ~ 2), own currents are several units and rival currents about one: every register is driven far above
   the W1 unit's switch-on force (h_on1 = 0.036). Inhibition between modules is then a SOFT winner-take-all: a loser
   sits at the linear response |h_r| / kappa_r, kappa_r = |mu_h| + 2 lam A_w (A_w the winner's module power), plus a
   thermal floor <|w|^2> = 2 T / kappa_r, and both reach L through the loser's output bonds: the LEAK of 11.19. Raising
   lam shrinks the leak ~ 1 / lam, while the winner's own load, 2 lam A_loser ~ h_r^2 / (lam A_w^2), shrinks too. That is
   unlike 11.18's latch trade-off, which concerned an OLDER engaged latch holding without drive.
3. Measured: on organisms trained with software filing (the hard scaffold, A6, per_cue 24) for held-out seeds 201-208,
   the competition-only read (every register excitable, fresh state, 800 steps, the d237 C read) at lam in LAMS, using
   8 noisy presentations of each A6 cue. Reported per lam: routing (winner = the cue's trained register), leak (as
   MinimalScaffold._measure_leak), winner and loser amplitudes, read accuracy (reported, not used), stiffness.
Rule (declared before the numbers): lam* = the smallest lam in LAMS whose pooled leak is at or below the hard arm's
eval leak in the d237 smoke (0.15), with routing no worse than at lam 1 by more than 0.02. If none qualifies, the
lam with the least leak among those meeting the routing condition.
First run (--keys ep, derivation_epkeys.*): hard-trained organisms have EP-written keys on W1 birth keys, which 11.18
found unselective (wrong winner 54%); routing was 0.47 at every usable lam, so that run measures the keys, not the
switch. The leak fell 0.90 -> 0.46 from lam 1 to 3-4 and never reached 0.15, and lam >= 6 broke the Euler integration
at dt 0.01 (amplitudes ran to the amp_max guard). The rule gave lam* = 4.
--keys crm (the d237 res arms' keys): organisms trained with sr-resQ-cal (W1 addressing, CRM keys, quench isolation),
A6, per_cue 24, held-out seeds 201-208, at birth key scale init_ph 0.3 (W1) and 0.03 (11.18: CRM keys on small birth
keys are near-ideal, S 0.83). A cue's register is the one its training presentations were accepted into most often. The
same rule per init_ph, plus a stiffness cap declared before these numbers: lam only where dt * kappa_loser <= 0.5.
usage: derive_filing_switch.py [--workers 2] [--keys crm|ep]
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

LAMS = (1.0, 2.0, 3.0, 4.0, 5.0, 6.0)
LEAK_TARGET = 0.15
OUT = os.path.join(ROOT, "v09", "artifacts", "v014_dev", "d238_switch")


def part1():
    """Linear J vs cooperative J_c on a two-unit W1 register at rest (no drive): relaxation of the in-phase fluctuation
    of the quiet pair (linearization), and the engaged in-phase state's site parameter."""
    mu, g, s = -0.2, 1.0, 1.0
    rows = []
    for J in (0.0, 0.05, 0.1, 0.15):
        # linear: d(w1 + w2)/dt = (mu + J)(w1 + w2) at the quiet state; engaged in-phase pair: gain mu + J
        rows.append({"kind": "linear", "J": J, "quiet_inphase_rate": mu + J, "engaged_site_param": mu + J})
    for Jc in (0.0, 0.25, 0.5, 1.0):
        rho_e = (g + 2 * Jc + math.sqrt((g + 2 * Jc) ** 2 + 4 * mu * s)) / (2 * s)   # engaged in-phase pair, per unit
        rows.append({"kind": "cooperative", "J": Jc, "quiet_inphase_rate": mu,
                     "engaged_site_param": mu + 2 * Jc * rho_e, "engaged_rho": rho_e})
    for r in rows:
        print(f"  {r['kind']:11s} J {r['J']:.2f}: quiet in-phase relaxation rate {r['quiet_inphase_rate']:+.3f}; "
              f"engaged unit's effective site parameter {r['engaged_site_param']:+.3f}")
    return rows


def train_crm(sc, world, cues, per_cue, rng):
    """test_minimal_scaffold.train, recording the register each presentation was accepted into."""
    from collections import Counter
    from minimal_scaffold import episode
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    acc = {c: Counter() for c in cues}
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        truth = world.rule[c]
        episode(sc, noisy[0], mask[0], lambda a, t=truth: (float(a == t), sc.codes[t]))
        if sc._accepted:
            acc[c][sc._current_register] += 1
    return {c: (acc[c].most_common(1)[0][0] if acc[c] else -1) for c in cues}


def job(args):
    seed, keys, init_ph = args
    from minimal_scaffold import W1_BODY, MinimalScaffold
    from physical_filing import SRAddressC, SRAddressQcal
    from test_minimal_scaffold import train
    from w1.organism_w1 import L, Body, Organism, decode, init_state, langevin
    from world1 import make_bandit_world
    world = make_bandit_world(seed)
    body = {**W1_BODY, "init_ph": init_ph}
    org = Organism.grow(Body(**body), [seed, 101], [seed, 202, 0])
    if keys == "ep":
        sc = MinimalScaffold(organism=org, codes=world.action_codes, hard_gate=True)
        train(sc, world, world.cues("A"), 24, np.random.default_rng([seed, 7]))
        full = np.ones(16, dtype=bool)
        reg = {c: sc.find_or_assign_register(world.cue_codes[c], full, learn=False) for c in world.cues("A")}
    else:
        sc = SRAddressQcal(organism=org, codes=world.action_codes)
        reg = train_crm(sc, world, world.cues("A"), 24, np.random.default_rng([seed, 7]))
    C = sc.organism.C.copy()
    out = {}
    for lam in LAMS:
        o2 = Organism.grow(Body(**{**body, "lam": lam}), [seed, 101], [seed, 202, 0])
        o2.C = C.copy()
        probe = SRAddressC(organism=o2, codes=world.action_codes)
        regs = probe._registers()
        rng = np.random.default_rng([seed, 5])
        n_route = n_read = 0
        own_s = oth_s = 0.0
        a_win, a_los = [], []
        n = 0
        for c in world.cues("A"):
            x, m = world.present(c, rng, 8)
            for k in range(8):
                w, rec = langevin(init_state(rng, 1, o2.N), o2, rng, o2.phys.query_steps, x[k:k + 1], m[k:k + 1],
                                  burn_in=o2.phys.ep_burn_in, samples=o2.phys.ep_samples, stride=o2.phys.ep_stride)
                win = probe._winner(rec)
                n_route += int(win == reg[c])
                n_read += int(decode(w[:, L], world.action_codes)[0] == world.rule[c])
                s = rec.reshape(-1, o2.N)
                Lu, hid = np.arange(16, 32), np.arange(32, o2.N)
                own = s[:, regs[win]] @ C[np.ix_(Lu, regs[win])].T
                rest = s[:, hid] @ C[np.ix_(Lu, hid)].T - own
                own_s += float(np.linalg.norm(own, axis=1).mean())
                oth_s += float(np.linalg.norm(rest, axis=1).mean())
                amp = np.abs(s[:, 32:]).reshape(len(s), 16, 2).mean(axis=(0, 2))
                a_win.append(float(amp[win]))
                a_los.append(float(np.delete(amp, win).mean()))
                n += 1
        A_w = 2 * np.mean(a_win) ** 2
        out[lam] = {"routing": n_route / n, "read_acc": n_read / n, "leak": oth_s / max(own_s, 1e-12),
                    "winner_amp": float(np.mean(a_win)), "loser_amp": float(np.mean(a_los)),
                    "stiffness": o2.phys.dt * (abs(W1_BODY["mu_h"]) + 2 * lam * A_w)}
    return {"seed": seed, "keys": keys, "init_ph": init_ph, "per_lam": out,
            "registers": {int(c): int(r) for c, r in reg.items()},
            "distinct": len(set(reg.values())) == len(reg)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--keys", default="crm", choices=("crm", "ep"))
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    print("1. Linear vs cooperative excitation inside a register (W1 unit mu -0.2, g = s = 1):")
    p1 = part1()
    phs = (0.3,) if a.keys == "ep" else (0.3, 0.03)
    jobs = [(s, a.keys, ip) for ip in phs for s in range(201, 209)]
    with mp.get_context("spawn").Pool(min(a.workers, 8)) as pool:
        rows = pool.map(job, jobs)
    result = {"part1": p1, "keys": a.keys, "leak_target": LEAK_TARGET, "per_seed": rows, "by_init_ph": {}}
    for ip in phs:
        rr = [x for x in rows if x["init_ph"] == ip]
        print(f"\n3. Competition-only read, {a.keys} keys, birth keys {ip} (held-out seeds 201-208, 6 cues x 8 "
              f"presentations; registers distinct for all six cues on {sum(x['distinct'] for x in rr)}/8):")
        pooled = {}
        for lam in LAMS:
            r = [x["per_lam"][lam] for x in rr]
            pooled[lam] = {k: float(np.mean([v[k] for v in r])) for k in r[0]}
            p = pooled[lam]
            print(f"  lam {lam:5.1f}: routing {p['routing']:.3f} | leak {p['leak']:.3f} | winner amp {p['winner_amp']:.3f} "
                  f"loser amp {p['loser_amp']:.3f} | read acc {p['read_acc']:.3f} (reported only) | dt*kappa_loser "
                  f"{p['stiffness']:.2f}")
        base = pooled[LAMS[0]]["routing"]
        cap = 0.5 if a.keys == "crm" else float("inf")
        ok = [lam for lam in LAMS if pooled[lam]["routing"] >= base - 0.02 and pooled[lam]["stiffness"] <= cap]
        hit = [lam for lam in ok if pooled[lam]["leak"] <= LEAK_TARGET]
        lam_star = hit[0] if hit else min(ok, key=lambda l: pooled[l]["leak"])
        print(f"  lam* = {lam_star} ({'meets' if hit else 'does NOT meet'} the leak target {LEAK_TARGET}; routing "
              f"condition vs lam 1: {base:.3f} - 0.02; stiffness cap {cap})")
        result["by_init_ph"][str(ip)] = {"pooled": {str(k): v for k, v in pooled.items()}, "lam_star": lam_star}
    name = "derivation_epkeys.json" if a.keys == "ep" else "derivation_crmkeys.json"
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(result, f, indent=1, default=float)


if __name__ == "__main__":
    main()
