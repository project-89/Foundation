#!/usr/bin/env python3
"""§10 Growth of expansion units (theory scratch 2026-09-29; creditless). Canon context: GROWTH_DIFFERENTIATION_PREREG
(2026-07-08) -> GROWTH-HELPS-BUT-DOF-ONLY, relabelled GROWTH-HELPS(coarse)/PLACEMENT-UNRESOLVED (ERRATA 2026-07-09:
the eigvec ruler was quantised at 0.0625; the finer cos ruler had placement ahead 3/3 seeds). Same discipline here:
collision-spawn vs UNIFORM matched-count growth, scored on a HELD-OUT family the spawn rule never saw; finer rulers
(identity over 32 cued recalls per family, distinctive recall, continuous code overlap) and 8 seeds with paired signs.

QUESTION (before running): does demand-driven growth of DG units separate held-out similar items better than the same
number of uniformly placed units? PREDICTION: in-sample (family A, which drove the spawns) spawn > uniform. Held-out
family B: spawn > uniform_sparse ONLY in the LAWFUL world (items of every family differ on the same feature sites V, so
units grown on A's collisions sit on the axes that also separate B); in the STRUCTURED world (each item re-draws random
sites) spawn ~ uniform on B. FALSIFIERS: lawful held-out spawn <= uniform_sparse (placement does not generalise even
with lawful axes); in-sample spawn <= uniform_sparse (placement useless even where it was grown).

Encoder: starts M0 = 128 random rows, k = round(0.1 M). Family A (8 items) is presented for 3 passes as noisy
observations (von Mises kappa 4). Spawn rule (organism-legit: own archive only): at each presentation, encode the
observation; if its code overlaps the code of the latest archived observation of another A item above THETA_COLL, spawn
G_SPAWN rows on the NEW item's distinctive support (sites whose observed phase differs from the collider's by > pi/3):
each row takes up to 8 of those sites with weights conj(e^{i obs})/sqrt(#sites) (it 'couples to one member's support',
canon §2b). Budget: M <= 256. Controls, same count at the same moments (asserted): uniform_sparse (8 random sites,
random phases, same norm) and uniform_dense (Gaussian rows continuing the seed stream). fixed128: no growth.
Scoring: hebbcov store of the clean codes with the final encoder; family A (in-sample) and a held-out family B."""
import json, os
from multiprocessing import Pool
import numpy as np
from sep_lib import N, Code, random_rows, family, evaluate, hebb, mean_overlap

M0, FRAC, G_SPAWN, M_MAX, THETA_COLL, KAPPA, PASSES = 128, 0.1, 8, 256, 0.15, 4.0, 3
SEEDS = [int(s) for s in os.environ.get("SEEDS", "7171,7172,7173,7174,7175,7176,7177,7178").split(",")]


def kof(M):
    return int(round(FRAC * M))


def ovl(a, b):
    return abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b))


def grow_spawn(W, pats, rng):
    last, schedule = {}, []
    for p in range(PASSES):
        for n, phi in enumerate(pats):
            obs = phi + rng.vonmises(0.0, KAPPA, N)
            code = Code(W, kof(W.shape[0])); c = code.encode(obs)
            others = [(j, o) for j, o in last.items() if j != n]
            if others and W.shape[0] + G_SPAWN <= M_MAX:
                ovs = [ovl(c, code.encode(o)) for _, o in others]
                if max(ovs) > THETA_COLL:
                    o_col = others[int(np.argmax(ovs))][1]
                    D = np.where(np.abs(np.angle(np.exp(1j * (obs - o_col)))) > np.pi / 3)[0]
                    rows = []
                    for _ in range(G_SPAWN):
                        sub = rng.choice(D, size=min(8, len(D)), replace=False)
                        r = np.zeros(N, complex); r[sub] = np.exp(-1j * obs[sub]) / np.sqrt(len(sub)); rows.append(r)
                    W = np.vstack([W, rows]); schedule.append(G_SPAWN)
            last[n] = obs
    return W, schedule


def grow_uniform(W, schedule, rng, kind, seed):
    added = 0
    for g in schedule:
        if kind == "uniform_dense":
            rows = random_rows(seed, g, offset=M0 + added)
        else:
            rows = np.zeros((g, N), complex)
            for r in rows:
                sub = rng.choice(N, size=8, replace=False); r[sub] = np.exp(1j * rng.uniform(-np.pi, np.pi, 8)) / np.sqrt(8)
        W = np.vstack([W, rows]); added += g
    return W


def score(W, pats, dm, seed, tag):
    code = Code(W, kof(W.shape[0])); codes = [code.encode(p) for p in pats]
    C = hebb(codes, code.k, True)
    ev = [evaluate(C, code, j, pats, codes, dm[j], np.random.default_rng([seed, 40 + tag, j])) for j in range(len(pats))]
    return {"identity": float(np.mean([e[2] for e in ev])), "identity_nn": float(np.mean([e[3] for e in ev])),
            "distinctive": float(np.mean([e[1] for e in ev])), "completion": float(np.mean([e[0] for e in ev])),
            "overlap": mean_overlap(codes)}


def job(spec):
    world, seed = spec
    V = None
    if world == "lawful":
        V = np.zeros(N, bool); V[np.random.default_rng([seed, 12]).choice(N, 16, replace=False)] = True
    kind = "lawful" if world == "lawful" else "structured"
    A, dmA = family(kind, seed, tag=1, V=V); B, dmB = family(kind, seed, tag=2, V=V)
    W0 = random_rows(seed, M0)
    Ws, sched = grow_spawn(W0, A, np.random.default_rng([seed, 20]))
    arms = {"fixed128": W0, "spawn": Ws,
            "uniform_sparse": grow_uniform(W0, sched, np.random.default_rng([seed, 21]), "uniform_sparse", seed),
            "uniform_dense": grow_uniform(W0, sched, np.random.default_rng([seed, 22]), "uniform_dense", seed)}
    assert arms["spawn"].shape == arms["uniform_sparse"].shape == arms["uniform_dense"].shape, "matched count violated"
    out = {"M_final": int(Ws.shape[0]), "spawn_events": len(sched)}
    for a, W in arms.items():
        out[a] = {"A_in_sample": score(W, A, dmA, seed, 1), "B_held_out": score(W, B, dmB, seed, 2)}
    return spec, out


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    specs = [(w, s) for w in ["lawful", "structured"] for s in SEEDS]
    res = {}
    with Pool(int(os.environ.get("POOL", "1"))) as pool:
        for spec, out in pool.imap_unordered(job, specs):
            res[f"{spec[0]}/{spec[1]}"] = out
            print(f"done {spec} M_final={out['M_final']}", flush=True)
    json.dump(res, open(os.path.join(here, os.environ.get("OUT", "sep_growth.json")), "w"), indent=1)
    arms = ["fixed128", "uniform_dense", "uniform_sparse", "spawn"]
    for w in ["lawful", "structured"]:
        rs = [res[f"{w}/{s}"] for s in SEEDS]
        print(f"\n== {w} world: M_final {np.mean([r['M_final'] for r in rs]):.0f} (spawn events {np.mean([r['spawn_events'] for r in rs]):.1f})")
        for split in ["A_in_sample", "B_held_out"]:
            print(f"  {split}:  " + "  ".join(f"{a}: id {np.mean([r[a][split]['identity'] for r in rs]):.2f} dist "
                                            f"{np.mean([r[a][split]['distinctive'] for r in rs]):.2f} ovl {np.mean([r[a][split]['overlap'] for r in rs]):.2f}" for a in arms))
            d = [r["spawn"][split]["identity"] - r["uniform_sparse"][split]["identity"] for r in rs]
            dd = [r["spawn"][split]["distinctive"] - r["uniform_sparse"][split]["distinctive"] for r in rs]
            print(f"    spawn - uniform_sparse: identity {np.mean(d):+.3f} (positive in {sum(x > 0 for x in d)}/{len(d)} seeds, "
                  f"zero in {sum(x == 0 for x in d)}); distinctive {np.mean(dd):+.3f} (positive {sum(x > 0 for x in dd)}/{len(dd)})")
    print("DONE", flush=True)
