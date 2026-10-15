"""Structure-specific capital (SSC), implementation of record.

At an organism checkpoint, for every set-A cue c and every outcome o: settle from a random start with the CLEAN cue
code soft-clamped on P (canon EAR clamp) and the output slot L driven toward outcome code o with nudge = 16 x clamp
(the same per-unit strength as the cue clamp), for the organism's query_steps. E(c, o) = mean of the organism's OWN
energy function (v0.3: Hermitian XY energy, organism.energy; v0.5: Stuart-Landau energy with potentials, drive
excluded) over REPS settles.
    SSC = mean_c [ mean_{o != rule(c)} E(c, o) - E(c, rule(c)) ]
i.e. how much lower the couplings place the world-consistent joint configuration (cue, correct consequence) than the
inconsistent ones. It is zero for couplings that encode nothing about the consequence structure, and it does not
reward cue structure alone (the failure mode of QC-1's I_E). Common random numbers: the start states and the
dynamics noise come from one stream per (version, seed), identical at every checkpoint, so checkpoint-to-checkpoint
differences reflect only the couplings. SSC_norm = SSC / (sum of |C| over the coupling mask / 2), reported."""
import numpy as np

REPS = 8
NUDGE_PER_CLAMP = 16.0


def _contrast(E, who, world, cues, n_out):
    Ec = {}
    for k, e in zip(who, E):
        Ec.setdefault(k, []).append(float(e))
    gaps = [np.mean([np.mean(Ec[(c, o)]) for o in range(n_out) if o != world.rule[c]]) - np.mean(Ec[(c, world.rule[c])])
            for c in cues]
    return float(np.mean(gaps))


def _batch(world):
    cues = world.cues("A"); n_out = world.outcome_codes.shape[0]
    who = [(c, o) for c in cues for o in range(n_out) for _ in range(REPS)]
    cue = np.array([world.cue_codes[c] for c, _ in who]); tgt = np.array([world.outcome_codes[o] for _, o in who])
    return cues, n_out, who, cue, tgt


def ssc_v03(org, world, seed, om):
    rng = np.random.default_rng([seed, 61])
    cues, n_out, who, cue, tgt = _batch(world)
    th0 = rng.uniform(-np.pi, np.pi, (len(who), org.N))
    th, _ = om.langevin(th0, org.C, rng, org.phys.query_steps, org.phys, cue=cue, cue_mask=np.ones_like(cue, dtype=bool),
                        target=tgt, nudge=NUDGE_PER_CLAMP * org.phys.clamp_strength)
    s = _contrast(om.energy(th, org.C), who, world, cues, n_out)
    mass = float(np.abs(org.C)[org.mask].sum() / 2)
    return {"SSC": s, "SSC_norm": s / max(mass, 1e-12), "coupling_mass": mass}


def ssc_v05(org, world, seed, om):
    rng = np.random.default_rng([seed, 62])
    cues, n_out, who, cue, tgt = _batch(world)
    w0 = om.init_state(rng, len(who), org.N)
    w, _ = om.langevin(w0, org, rng, org.phys.query_steps, cue=cue, cue_mask=np.ones_like(cue, dtype=bool), target=tgt,
                       nudge=NUDGE_PER_CLAMP * org.phys.clamp_strength)
    b = org.body; mu, g, s_ = om.mu_g_vectors(b)
    s = _contrast(om.energy(w, org.C, mu, g, s_, b.lam, b.module_index(), b.modules), who, world, cues, n_out)
    mass = float(np.abs(org.C)[org.mask].sum() / 2)
    return {"SSC": s, "SSC_norm": s / max(mass, 1e-12), "coupling_mass": mass}
