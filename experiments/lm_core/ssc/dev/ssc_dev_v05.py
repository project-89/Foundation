#!/usr/bin/env python3
"""DEV: SSC on QC-1's bit-exact v0.5 replay. Same definition as ssc_dev.py with the organism's own Stuart-Landau
energy (organism.energy, drive excluded) and init_state; nudge = 16 * clamp on L."""
import os, sys, json
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "nursery_gate_v0", "thesis_capital"))
import numpy as np
import replay_v05 as base
import organism as om
REPS = 8
_orig = base.measure


def ssc(org, world, seed, tag):
    rng = np.random.default_rng([seed, 62])  # common random numbers across checkpoints
    cues = world.cues("A"); nO = world.outcome_codes.shape[0]
    who = [(c, o) for c in cues for o in range(nO) for _ in range(REPS)]
    cue = np.array([world.cue_codes[c] for c, _ in who]); tgt = np.array([world.outcome_codes[o] for _, o in who])
    w0 = om.init_state(rng, len(who), org.N)
    w, _ = om.langevin(w0, org, rng, org.phys.query_steps, cue=cue, cue_mask=np.ones_like(cue, dtype=bool), target=tgt,
                       nudge=16.0 * org.phys.clamp_strength)
    b = org.body; mu, g, s = om.mu_g_vectors(b)
    E = om.energy(w, org.C, mu, g, s, b.lam, b.module_index(), b.modules)
    Ec = {}
    for k, e in zip(who, E):
        Ec.setdefault(k, []).append(e)
    gaps = [np.mean([np.mean(Ec[(c, o)]) for o in range(nO) if o != world.rule[c]]) - np.mean(Ec[(c, world.rule[c])]) for c in cues]
    Cm = np.abs(org.C)[org.mask].sum() / 2
    return {"SSC": float(np.mean(gaps)), "SSC_norm": float(np.mean(gaps) / max(Cm, 1e-12)), "coupling_mass": float(Cm)}


def measure(org, world, seed, tag):
    res = _orig(org, world, seed, tag); res["ssc"] = ssc(org, world, seed, tag); return res


base.measure = measure


def run(job):
    row, qc1, secs = base.replay_job(job)
    return {k: row[k] for k in ("arm", "role", "seed", "A_pre", "A_after_A")}, {lab: v["ssc"] for lab, v in qc1.items()}


if __name__ == "__main__":
    arms = sys.argv[1].split(","); seeds = [int(s) for s in sys.argv[2].split(",")]
    jobs = [(a, r, s) for s in seeds for a in arms for r in base.g5.ARMS[a]["roles"]]
    out = []
    with mp.get_context("spawn").Pool(min(8, len(jobs))) as pool:
        for meta, t in pool.imap_unordered(run, jobs):
            out.append((meta, t))
            print(f"{meta['arm']:15s} {meta['role']:8s} s{meta['seed']} dA {meta['A_after_A']-meta['A_pre']:+.2f} | SSC A_0 {t['A_0']['SSC']:+.3f} A_48 {t['A_48']['SSC']:+.3f} A_96 {t['A_96']['SSC']:+.3f} | norm A_96 {t['A_96']['SSC_norm']:+.4f}", flush=True)
    json.dump(out, open(os.path.join(HERE, f"ssc_dev_v05_{'_'.join(arms)}_{'_'.join(map(str, seeds))}.json"), "w"), indent=1)
