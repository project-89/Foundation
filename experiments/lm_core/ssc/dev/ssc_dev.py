#!/usr/bin/env python3
"""DEV (pre-registration; creditless). Structure-specific capital (SSC) on QC-1's bit-exact v0.3 replay.
At a checkpoint with couplings C: for every set-A cue c and every outcome o, settle from random init with the CLEAN
cue soft-clamped on P (canon clamp) and the output slot L nudged hard toward outcome code o (nudge = 16 * clamp, i.e.
the same per-unit strength as the cue clamp); E(c, o) = mean energy (canon Hermitian XY, organism.energy) of the
final states. SSC = mean_c [ mean_{o != rule(c)} E(c, o) - E(c, rule(c)) ]: how much lower the couplings put the
world-consistent joint configuration than the inconsistent ones. Zero for couplings that encode nothing about the
consequence structure; it does not reward cue structure alone (QC-1's I_E failure mode)."""
import os, sys, json
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
TC = os.path.join(HERE, "..", "..", "nursery_gate_v0", "thesis_capital")
sys.path.insert(0, TC)
import numpy as np
import replay_v03 as base
g3 = base.g3
import organism as orgmod

REPS = 8
_orig = g3.measure


def ssc(org, world, seed, tag):
    rng = np.random.default_rng([seed, 61])  # common random numbers across checkpoints
    cues = world.cues("A")
    rows_c, rows_t, who = [], [], []
    for c in cues:
        for o in range(world.outcome_codes.shape[0]):
            for _ in range(REPS):
                rows_c.append(world.cue_codes[c]); rows_t.append(world.outcome_codes[o]); who.append((c, o))
    cue = np.array(rows_c); tgt = np.array(rows_t); mask = np.ones_like(cue, dtype=bool)
    th0 = rng.uniform(-np.pi, np.pi, (len(cue), org.N))
    ph = org.phys
    th, _ = orgmod.langevin(th0, org.C, rng, ph.query_steps, ph, cue=cue, cue_mask=mask, target=tgt,
                            nudge=16.0 * ph.clamp_strength)
    E = orgmod.energy(th, org.C)
    Ec = {}
    for (c, o), e in zip(who, E):
        Ec.setdefault((c, o), []).append(e)
    gaps = []
    for c in cues:
        r = world.rule[c]
        wrong = np.mean([np.mean(Ec[(c, o)]) for o in range(world.outcome_codes.shape[0]) if o != r])
        gaps.append(wrong - np.mean(Ec[(c, r)]))
    Cm = np.abs(org.C)[org.mask].sum() / 2
    return {"SSC": float(np.mean(gaps)), "SSC_norm": float(np.mean(gaps) / max(Cm, 1e-12)), "coupling_mass": float(Cm)}


def measure(org, world, seed, tag):
    res = _orig(org, world, seed, tag)
    res["ssc"] = ssc(org, world, seed, tag)
    return res


g3.measure = measure


def run(job):
    row, secs = base.replay_job(job)
    return {k: row[k] for k in ("body", "role", "seed", "A_pre", "A_after_A")}, {lab: v["ssc"] for lab, v in row["capital"].items()}


if __name__ == "__main__":
    reg = json.load(open(base.REGISTERED)); cfg = reg["config"]
    bodies = sys.argv[1].split(","); seeds = [int(s) for s in sys.argv[2].split(",")]
    jobs = [(b, r, s, cfg["eta"], cfg["episodes_per_cue"], cfg["a_only"], cfg["init_scale"]) for s in seeds for b in bodies for r in g3.ROLES]
    out = []
    with mp.get_context("spawn").Pool(min(8, len(jobs))) as pool:
        for meta, traj in pool.imap_unordered(run, jobs):
            out.append((meta, traj))
            print(f"{meta['body']:13s} {meta['role']:8s} s{meta['seed']} dA {meta['A_after_A']-meta['A_pre']:+.2f} | SSC pre {traj['pre']['SSC']:+.3f} A_32 {traj['A_32']['SSC']:+.3f} A_96 {traj['A_96']['SSC']:+.3f} | norm pre {traj['pre']['SSC_norm']:+.4f} A_96 {traj['A_96']['SSC_norm']:+.4f} | mass {traj['pre']['coupling_mass']:.1f}->{traj['A_96']['coupling_mass']:.1f}", flush=True)
    json.dump(out, open(os.path.join(HERE, f"ssc_dev_{'_'.join(bodies)}_{'_'.join(map(str,seeds))}.json"), "w"), indent=1)
