# Organism v0.9: design (dev log; frozen only in a pre-registration)

Inputs:
- the v0.8 dev log (`../v08/DESIGN.md`);
- driven-lattice §6–10 (branch `claude/driven-lattice`);
- the SSC Decision (main: `experiments/lm_core/ssc/`).

Dev seeds are 101–108. Registered seeds will be fresh (11–15).

## D1/D1b: a DG-like sparse expansion of the raw cue (`probe_d1_dg_addressing.py`, `probe_d1b_factor.py`) — NEGATIVE

**Method:** A2's decision model. A fixed random complex expansion 16 → M with k-winners-take-all, against raw 16-site
matching, for M ∈ {64…1024} and k/M ∈ {1/32…1}.

**Result:** the expansion WORSENS single-presentation addressing at every setting. Total error (false-familiar +
false-novel + misroute):

| Set | raw16 | best DG |
|---|---|---|
| bandit12, n = 1 | 0.035 | 0.065 (512, k = 128) |
| factor16, n = 1 | 0.12 | 0.19 |

- At W1 noise (κ 4 on every site, 1/3 masked), sparse codes split noisy copies of the same cue as readily as they
  separate different cues.
- Raw-cue addressing is already near its floor: n = 2 pooled presentations give 0.0025.
- The v0.8 addressing failure is therefore physical-key selectivity (A4) and early-sample ambiguity (A6), not cue
  overlap.
- The driven-lattice §7 gain came from a lower-noise regime (30% randomized sites, no per-site jitter).

## D3: evidence-accumulated addressing — DEPRIORITIZED

W1 presents one cue per episode in shuffled order, so pooling same-cue evidence requires the identity the organism
does not have. Pooling noisy pending entries is A6's regime, which needs 8–16 samples.

## D4: consolidate only well-sampled clusters (`n_min`) (`../v08/probe_c2_g2fix.py`, D4=1) — NEGATIVE

**Setup:** G2 suite, dev seeds 101–104, generative prototype replay. `prototype_nocc` reproduces v0.8's C5 exactly
(4/4 seeds).

| Arm | G2 held-out (mean) | Organ-only |
|---|---|---|
| prototype_nocc (n_min 1) | 0.335 | 0.368 |
| n_min 3 | 0.260 | 0.293 |
| n_min 6 | 0.182 | 0.224 |
| n_min 6 + cold commit | 0.188 | 0.234 |

- Monotone harm. The C5 suspect ("early prototypes are too noisy, so wait for well-sampled clusters") is refuted:
  early consolidation of thinly sampled clusters helps more than its noise hurts.
- The G2 gap to the oracle (0.48–0.56, C1/C4) is not cluster purity (C5), coverage history (C4), or early prototype
  fidelity (D4).

## D2: register recruitment (`learners_v09.py`, `probe_d2_recruit.py`) — running

**Setup:** a larger hidden pool (64 hidden, 32 registers).
- Dormant registers are quenched and never matched.
- grow = True activates the next dormant register when a novel cue finds no free alive register, instead of
  recycling.
- Arms: fixed16 (v0.8), fixed32 (matched maximum capacity), grow16_32.
- Suites: ladder (A12, A24) and bandit (A, B, A after B), with vote_fam evaluation.

**Smoke** (2 episodes per cue, seed 101): on A24, fixed16 recycled 18 times while grow16_32 recruited 15 registers
(31 alive) and recycled 0.
