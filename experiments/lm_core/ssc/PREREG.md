# Structure-specific capital (SSC): does a world-referenced capital track learning? (pre-registration)

**Status:** frozen before the registered run. Requested by Michael on 2026-09-30 ("yes structure specific capital
work"). This is instrument evidence, read before v0.9.

## 1. Why

The Meter v2 Decision (d6386f64) and QC-1 (Decision complete, QC1_PARTIAL) leave the program with no validated capital
readout that tracks learning:
- canon composite C tracks learning only through B_fb's periodicity channel;
- phase alignment (I_phase) moves the wrong way;
- QC-1's energy alignment I_E (0/6) and NPD (inert) do not track.

QC-1's own prior already guessed why I_E fails. The shuffled control learns the same CUES and only the wrong
CONSEQUENCES, so any capital read from cue-evoked states alone cannot separate them.

SSC measures what the couplings store about the world's consequence structure. It is grounded in proven objects:
- **Theorem L** (LMHYP-0044/45/46): the free capital Σ k cos − ΣU is a Lyapunov function of relaxation, and the
  driven balance says capital beyond relaxation is paid for by drive work. The coupling energy of a configuration is
  the phase part of that free capital.
- **Canon bond capacity** (`papers/current/lattice_theory/coupled_clr_ordering_hierarchy.md:392`): the mutual
  information between coupled phases grows with the coupling.
- **Driven-lattice §3 and §6** (branch claude/driven-lattice; scratch): a world-coupled EP channel stores the world's
  pattern in the couplings.

## 2. Instrument (`ssc.py`, implementation of record)

At a checkpoint, for each set-A cue c and each outcome o:
1. Settle REPS = 8 random starts, with the clean cue code soft-clamped on P (canon EAR clamp) and the output slot L
   driven toward outcome code o (nudge = 16 × clamp, the same per-unit strength), for query_steps.
2. E(c, o) = the mean of the organism's OWN energy: the Hermitian XY energy in v0.3; the Stuart–Landau energy with
   potentials in v0.5, drive excluded.

**SSC = mean_c [ mean_{o ≠ rule(c)} E(c, o) − E(c, rule(c)) ]**

- **Common random numbers:** one stream per (version, seed), [seed, 61] for v0.3 and [seed, 62] for v0.5, identical
  at every checkpoint. Checkpoint differences therefore reflect only the couplings. Dev confirmed that frozen
  controls read exactly constant.
- SSC_norm = SSC / (Σ|C| over the mask / 2), and coupling_mass, are reported.

## 3. Test (QC-1's frozen functions verbatim; `analyze_ssc.py`)

**Data.** QC-1's bit-exact replays, unchanged: v0.3 all 90 jobs; v0.5 the 40 oscillator jobs. SSC is added at every
capital checkpoint.

**Fidelity:** QC-1's registered-rung and capital-readout checks; INVALID on any failure.

**Contrasts:** v0.3 `pre` → `A_96` per body; v0.5 `A_0` → `A_96` per arm.
- **T1:** per learning unit (native mean dA ≥ 0.10), dSSC_native > max(shuffled, frozen) in ≥ 4/5 seeds; the version
  passes with ≥ 2/3 of learning units.
- **T2:** Spearman(dSSC, dA) ≥ 0.5 over all oscillator runs, with one-sided permutation p ≤ 0.01 (10,000
  permutations, seed 20260927).

**PRIMARY:** SSC, both versions.

**TOKEN:**

| Token | Condition |
|---|---|
| SSC_TRACKS_LEARNING | T1 and T2 pass in both versions |
| SSC_DOES_NOT_TRACK | all four fail |
| SSC_PARTIAL | otherwise |
| INVALID | fidelity failed |

**SECONDARY** (description only): SSC_norm, coupling_mass, per-unit SSC trajectories.

## 4. Predictions (stated before the run; informed by the dev runs in §5)

1. **v0.3:** T1 passes (native ≫ shuffled > frozen in every body tested in dev) and T2 passes.
2. **v0.5 T1:** passes for the one learning unit (v05-seg-crm). Dev seed 1: native +3.0, shuffled +0.4, frozen 0.
3. **v0.5 T2: uncertain, leaning fail.**
   - The Gaussian-twin arm's SSC rises strongly (dev: +5 → +22) with no accuracy gain. Its couplings store the
     association, but its dynamics do not read it out.
   - That dissociation is a property of the measure. SSC reads stored structure, not behaviour.
4. **Expected token:** SSC_PARTIAL (P ≈ 0.55) or SSC_TRACKS_LEARNING (P ≈ 0.35).
5. **coupling_mass** will not track learning the way SSC does. The modular bodies keep a coupling mass of about 200
   while SSC rises.

**What would change the reading:**
- v0.3 T1 failing would mean consequence-structure energy does not separate native from shuffled learning, despite
  dev.
- A v0.5 T2 failure driven by the Gaussian twin narrows the claim to "SSC reads stored structure; capability also
  needs readout".

## 5. Dev disclosures

- Dev jobs, all a subset of the registered population:
  - v0.3 modular-herm and flat-herm, seed 1;
  - v0.3 modular-herm and dense-herm, seed 2;
  - v0.5 v05-seg-crm and gaussian-twin, seed 1.
  - Each covers native, shuffled and frozen.
- The first dev pass used per-checkpoint noise streams and 4 repetitions, and frozen controls drifted (Stuart–Landau
  energy noise). It was changed to common random numbers and 8 repetitions before freezing.
- The nudge strength (16 × clamp) was fixed by design (the same per-unit strength as the cue clamp) and not tuned.
- No criterion was changed after any dev result.

## 6. Claim ceiling

Instrument evidence only: whether SSC co-moves with learning in two registered toy runs. It does not establish:
- that capital causes or is intelligence;
- growth, capability or physical-law claims;
- a test of LMHYP-0031's capacity statement;
- a change to any canon definition.
