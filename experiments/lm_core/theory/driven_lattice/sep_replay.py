#!/usr/bin/env python3
"""§9 Replay without an oracle (theory scratch 2026-09-29; creditless).
QUESTION (before running): §6-7's rehearsal replayed the TRUE earlier patterns (an oracle). What can the organism do
with only its own resources? The world is noisy: every presentation is an observation obs = phi + von Mises(kappa)
jitter per site; the free phase starts from a cue of obs (30% of sites randomized) and the nudge target is code(obs).
Arms (replay source for earlier items; one replay episode per new-item episode, cost counted):
  seq              no replay
  oracle           clean earlier patterns (upper bound; unavailable to an organism)
  archive_literal  a random stored noisy observation from an earlier block (the organism's literal archive)
  archive_proto    circular mean of an earlier block's stored observations (prototype; block = temporal contiguity)
  generative       no archive: at the start of each block, settle R random inputs through the store, keep the
                   high-recurrent-energy settled states (e >= 0.5 e_max, deduplicated), and replay them as their own
                   targets from a 30%-phase-scrambled start (pseudo-rehearsal / dreaming). No truth is used; the
                   fraction of dreams that match a real item is logged as a diagnostic only.
  unlearn          [AMENDMENT before the full run, disclosed] Crick-Mitchison reverse learning: settle a random input
                   through the store and apply ONLY the anti-Hebbian term to the state it falls into (C -= eta z z^H).
                   Added because the smoke run (seed 7171, dg256) showed the generative arm's dreams were 0% genuine
                   yet identity rose (0.69 structured); EP's negative term unlearns the fall state, so this arm
                   separates unlearning from replay. Diagnostic check (not scored): EP-learned stores are SHALLOW
                   (mean field on a stored item's active units 0.26-0.28 vs 1.0-1.8 for hebbcov), and random-start
                   settles reach a stored item 0-3/24 times even at 4x sleep gain, vs 10-24/24 for a hebbcov store.
PREDICTION: oracle >= archive_proto > archive_literal > seq on identity; generative helps over seq on unrelated items
(distinct attractors) but less on the structured family (dreams are prototype mixtures). DG code > dense256 in every arm.
FALSIFIERS: archive_proto no better than seq (own-data replay useless); generative no better than seq on unrelated items.
Codes: dg256 (k=26), dense256. 8-item families, 4 seeds."""
import json, os
from multiprocessing import Pool
import numpy as np
from sep_lib import N, S, BETA, CMAX, Code, random_rows, family, evaluate, ep_step, cue, settle

KAPPA, R_DREAM, MAXEP = float(os.environ.get("KAPPA", "4")), 24, 400
SEEDS = [int(s) for s in os.environ.get("SEEDS", "7171,7172,7173,7174").split(",")]


def observe(phi, rng):
    return phi + rng.vonmises(0.0, KAPPA, N)


def dream_pool(C, code, rng):
    zs = []
    for _ in range(R_DREAM):
        z = settle(code.encode(rng.uniform(-np.pi, np.pi, N)), C, code.k, rng, 2 * S)
        zs.append(np.abs(z) * np.exp(1j * np.angle(z)))
    e = np.array([np.real(np.vdot(z, C @ z)) / max(np.vdot(z, z).real, 1e-12) for z in zs])
    keep = [z for z, ei in sorted(zip(zs, e), key=lambda t: -t[1]) if e.max() > 0 and ei >= 0.5 * e.max()]
    pool = []
    for z in keep:
        if all(abs(np.vdot(z, q)) / (np.linalg.norm(z) * np.linalg.norm(q)) < 0.9 for q in pool):
            pool.append(z)
    return pool


def scramble(z, rng):
    th = np.angle(z).copy(); m = rng.random(len(z)) < 0.3
    th[m] = rng.uniform(-np.pi, np.pi, m.sum())
    return np.abs(z) * np.exp(1j * th)


def job(spec):
    cname, arm, fam, seed = spec
    code = Code(random_rows(seed, 256), 26 if cname == "dg256" else 256)
    pats, dm = family(fam, seed)
    clean = [code.encode(p) for p in pats]
    C = np.zeros((256, 256), complex); archive, eps_items, dream_diag = [], [], []
    for n, phi in enumerate(pats):
        rng = np.random.default_rng([seed, 3, n]); streak, ep = 0, 0; fall_genuine = []
        pool = dream_pool(C, code, rng) if arm == "generative" and n else []
        if arm == "generative" and n:
            mx = [max(abs(np.vdot(z, c)) / (np.linalg.norm(z) * np.linalg.norm(c)) for c in clean[:n]) for z in pool]
            who = {int(np.argmax([abs(np.vdot(z, c)) for c in clean[:n]])) for z, m in zip(pool, mx) if m >= 0.7}
            dream_diag.append({"block": n, "pool": len(pool), "genuine": int(sum(m >= 0.7 for m in mx)), "items_covered": len(who)})
        while ep < MAXEP:
            obs = observe(phi, rng); archive.append((n, obs))
            C = ep_step(C, code.encode(cue(obs, rng)[0]), code.encode(obs), code, rng); ep += 1
            if n and arm != "seq":
                if arm == "oracle":
                    p = pats[rng.integers(n)]
                elif arm == "archive_literal":
                    olds = [o for b, o in archive if b < n]; p = olds[rng.integers(len(olds))]
                elif arm == "archive_proto":
                    b = rng.integers(n); p = np.angle(np.sum([np.exp(1j * o) for bb, o in archive if bb == b], 0))
                else:
                    p = None
                if p is not None:
                    C = ep_step(C, code.encode(cue(p, rng)[0]), code.encode(p), code, rng); ep += 1
                elif arm == "unlearn":
                    z = settle(code.encode(rng.uniform(-np.pi, np.pi, N)), C, code.k, rng, S)
                    fall_genuine.append(max(abs(np.vdot(z, c)) / (np.linalg.norm(z) * np.linalg.norm(c)) for c in clean[:n]) >= 0.7)
                    C = C - code.eta * np.outer(z, z.conj()) / BETA
                    C = 0.5 * (C + C.conj().T); np.fill_diagonal(C, 0)
                    mag = np.abs(C); C = np.where(mag > CMAX, C * (CMAX / np.maximum(mag, 1e-12)), C); ep += 1
                elif pool:
                    z = pool[rng.integers(len(pool))]
                    C = ep_step(C, scramble(z, rng), z, code, rng); ep += 1
            streak = streak + 1 if evaluate(C, code, n, pats, clean[:n + 1], None, rng, ncue=2)[0] >= 0.8 else 0
            if streak >= 3:
                break
        eps_items.append(ep)
        if arm == "unlearn" and n:
            dream_diag.append({"block": n, "unlearned_states": len(fall_genuine), "genuine_frac": float(np.mean(fall_genuine))})
    ev = [evaluate(C, code, j, pats, clean, dm[j] if fam == "structured" else None, np.random.default_rng([seed, 4, 7, j]))
          for j in range(len(pats))]
    return spec, {"episodes": eps_items, "completion": [round(e[0], 3) for e in ev],
                  "distinctive": [round(e[1], 3) for e in ev] if fam == "structured" else None,
                  "identity": [e[2] for e in ev], "identity_nn": [e[3] for e in ev], "dreams": dream_diag}


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    arms = os.environ.get("ARMS", "seq,oracle,archive_literal,archive_proto,generative,unlearn").split(",")
    codes = os.environ.get("CODES", "dg256,dense256").split(",")
    specs = [(c, a, f, s) for a in arms for c in codes for f in ["structured", "unrelated"] for s in SEEDS]
    print(f"{len(specs)} jobs; KAPPA={KAPPA}", flush=True)
    res = {}
    with Pool(int(os.environ.get("POOL", "4"))) as pool:
        for spec, out in pool.imap_unordered(job, specs):
            res["/".join(map(str, spec))] = out
            print(f"done {'/'.join(map(str, spec))} ({len(res)}/{len(specs)})", flush=True)
    json.dump(res, open(os.path.join(here, os.environ.get("OUT", "sep_replay.json")), "w"), indent=1)
    f = lambda v: f"{np.mean(v):.2f} [{min(v):.2f}-{max(v):.2f}]"
    print(f"\n{'code/arm/family':34s} {'identity':>18s} {'distinctive':>18s} {'completion':>18s} {'episodes':>9s}")
    for fam in ["structured", "unrelated"]:
        for c in codes:
            for a in arms:
                rs = [res[f"{c}/{a}/{fam}/{s}"] for s in SEEDS]
                dis = f([np.mean(r["distinctive"]) for r in rs]) if fam == "structured" else "-"
                print(f"{c + '/' + a + '/' + fam:34s} {f([np.mean(r['identity']) for r in rs]):>18s} {dis:>18s} "
                      f"{f([np.mean(r['completion']) for r in rs]):>18s} {np.mean([sum(r['episodes']) for r in rs]):9.0f}", flush=True)
    print("\nDream diagnostics (generative arm; truth used for logging only): mean over blocks and seeds")
    for fam in ["structured", "unrelated"]:
        for c in codes:
            if "generative" in arms:
                d = [x for s in SEEDS for x in res[f"{c}/generative/{fam}/{s}"]["dreams"]]
                print(f"  {c}/{fam}: pool {np.mean([x['pool'] for x in d]):.1f}, genuine {np.mean([x['genuine'] for x in d]):.1f}, "
                      f"items covered {np.mean([x['items_covered'] / x['block'] for x in d]):.2f} of those learned")
            if "unlearn" in arms:
                d = [x for s in SEEDS for x in res[f"{c}/unlearn/{fam}/{s}"]["dreams"]]
                print(f"  {c}/{fam} unlearn: fraction of unlearned fall states that were a real item {np.mean([x['genuine_frac'] for x in d]):.2f}")
    print("DONE", flush=True)
