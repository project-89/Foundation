# W1 development diagnostics (dev seeds 101–102 only; creditless; selects the W1 design)

These runs used dev seeds only and fed nothing into any registered result. The scripts in `scripts/` hard-code the
worktree path they ran from. Logs are in `logs/`.

## 1. W1 separates the digital baselines from their W0 performance (`w1_baseline_dev.py`)

Seeds 101 and 102, 96 episodes per cue:

| Arm | Bandit A | Bandit B | A after B | Ladder 12 | Ladder 24 | G1 held-out | G2 held-out |
|---|---|---|---|---|---|---|---|
| KV at equal bytes (77 entries) | 0.99–1.00 | 0.97–1.00 | **0.31–0.35** | 0.84–0.88 | 0.55–0.57 | 0.47–0.56 | **0.01–0.06** |
| Reservoir + REINFORCE policy | 0.83–0.94 | 0.31–0.33 | 0.33–0.72 | 0.52–0.93 | 0.62–0.70 | 0.58–0.73 | **0.00** |

G2 held-out is **below chance** (0.25) for both baselines. Section 4 derives why.

## 2. The draft's "away" nudge reinforces the failed action (pilot `p1.log`)

The draft rule was: reward sign s = ±1 multiplies one symmetric EP contrast toward the taken action's code.

On G1 and G2 (seed 101) it gave training success 0.016–0.20 and one constant action for every cue.

**Cause.**
- MOUTH is global-phase invariant.
- The sign-flipped contrast pushes every output site toward code(a) + π.
- That is the same code, rotated. So each "away" write *reinforced* the failed action.

**Fix (in `learners_w1.py`).**
- On success: the symmetric contrast toward the taken action.
- On failure: multiplicative depression of the resonant register's output bonds (the failed action's drive shrinks
  but is not rotated), and the write gate reopens.
- The triadic organ learns only on success.

## 3. The triadic organ saturates the output at the draft learning rate (`w1_triad_dbg*.py`, `iso_a/b.log`)

**Symptom.** With η_T = 0.05, one write imprints all 120 pairs coherently for the current combination. The output
drive reaches about 24, the output amplitude is pinned at `amp_max` (5.9), the 1/16 nudge can no longer move it,
and learning freezes on the first answer.

**The gradient itself is correct.** A single-episode EP triple-moment contrast aligns with the ideal structure
e^{i(code_i − θ_j − θ_k)} on the matched-quarter entries at 0.94–0.99.

**Fix.** η_T ≈ 0.05/120, i.e. 0.002.

## 4. Hebbian accumulation over a partial factor set anti-generalizes (`iso_c/d/e/f.log`, `w1_triad_an.py`)

At η_T = 0.002 the matched-quarter entries grow 4–11× faster than the rest, and training accuracy reaches 0.8–0.96.
Yet G2 held-out accuracy was 0.00–0.03, below chance.

The analytic noise-free decode of the learned T separates the two parts:

| Part of T | Train | Held-out |
|---|---|---|
| Matched-quarter entries alone | 1.0 | 1.0 |
| All other entries alone | 1.0 | 1.0 |
| The sum | 1.0 | **0.0** |

**Why.**
- An off-structure entry class with quarter offsets (d1, d2) outputs the correct code, rotated globally by
  (f1·d1 + f2·d2)·π/2.
- MOUTH ignores that rotation, so each class alone decodes correctly. Summed classes interfere with a relative
  rotation that depends on the combination.
- Over all 16 combinations, Σ e^{i(f1·d1 + f2·d2)π/2} = 0 unless d1 ≡ d2 ≡ 0 (mod 4).
- So the training-set accumulation of every off-structure class equals **minus the sum over the held-out
  complement**.
- Hebbian or lookup learning on a partial group-structured set is therefore pushed systematically *against* the
  held-out combinations. That plausibly explains the below-chance KV and reservoir G2 scores as well.

**Restricting T to cross-slot pairs (a body-plan prior) did not help.** It gave held-out 0.01–0.03 (`iso_e.log`).

**The v0.5 register addressing also struggles on factor cues** (`ceil_pair.log`). Even supervised, the pairwise
organism reached only 0.33 on the 10 G2 training combinations. Two combinations that share a half have key cosine
about 0.5 at vigilance 0.5, so they merge into one register, which is then written toward different answers.

## 5. Pruning the organ fixes it (`prune*.log`, `het_*.log`)

An L1 proximal step on T (soft threshold) kills the slowly growing off-structure entries. With **all** 120 pairs
(no slot prior), 96 episodes per cue:

| Pruning | G1 held-out | G2 train | G2 held-out |
|---|---|---|---|
| none | — | 0.8–0.96 | 0.00–0.03 |
| absolute λ = 1e-4 (640 episodes) | — | 0.92 | 0.47, still rising |
| absolute λ = 2e-4 | 0.92–0.94 | 0.82 | 0.52 |
| absolute λ = 4e-4 | — | 0.66 | 0.39 |
| heterosynaptic κ = 0.04 (shrink ∝ the output's mean strength) | **0.96** | 0.88 | **0.56**, still rising |

In every pruned run, the noise-free decode of the learned T gives **held-out 1.0**: the organ has learned the
addition law.

The remaining gap in the Langevin dynamics is noise:
- a third of the cue sites are masked, so a matched pair is active only (2/3)² ≈ 44% of the time;
- the drive is weak (|T| about 0.04).

**Chosen for W1:** heterosynaptic depression (scale-free, a standard synaptic-competition principle), κ_T = 0.04,
η_T = 0.002, all pairs, success-only T writes.

These isolation runs are supervised: the target was always the correct code, the organ was alone, and the hidden
registers were silenced. How the full organism does, with its register lookup pathway competing on held-out cues
and learning from reward only, is the next pilot (`p3.log`).

## 6. The full organism under reward (`p3`, `p4a/b`, `p5b` logs and result JSONs; 96 episodes per cue)

These runs put the organ in the v0.5 body (16 registers, register search), with reward-only learning:

| Run | G1 held-out | G2 train / held-out | Bandit A / B / A after B | Revision (new rule / others moved) |
|---|---|---|---|---|
| v06-bind, seed 101 (`p3`) | 0.85 | 0.32 / 0.17 | 0.93 / 0.73 / 0.56 | 0.08 / 0.01 (the organ keeps the old answer) |
| v06-bind, seed 102 (`p5b`) | 0.30 | 0.74 / **0.04** | 0.95 / 0.63 / 0.47 | 0.00 |
| v05-reward (no organ), seed 101 | **0.035** | 0.32 / 0.31 | 0.53 / 0.35 / 0.51 | — |
| v05-reward (no organ), seed 102 | 0.22 | 0.34 / 0.18 | 0.46 / 0.35 / 0.29 | — |

- **The v0.5 register lookup memorizes.** Without the organ, G1 held-out anti-generalizes to 0.035 on seed 101. With
  the organ, the register pathway still dominates the output: on seed 102, G2 training reaches 0.74 but held-out is
  0.04.
- **T depression on failure (`rho_T` 0.5, `p4a/b`) was rejected.**
  - What it bought: R5 flipped cleanly (new rule 1.0, old rule 0.0 after restore).
  - What it cost: the other rules moved 0.29–0.49; G1 fell to 0.03–0.30; A after B fell to 0.09–0.34.
  - A shared carrier cannot be depressed selectively.

## 7. The organ alone under reward (`p6`, `p7`): the W1 candidate

This is the organ with the hidden population silenced and no register search (vigilance 0). The first organ-only
attempt (`p5b`'s v06-organ row) is VOID: a vigilance-0.5 search over a single register rejected every cue after the
first carve.

| Seed | G1 held-out | G2 train / held-out | Bandit A / B / A after B | Revision |
|---|---|---|---|---|
| 101 | **0.94** | 0.88 / 0.23 | 0.97 / 0.77 / 0.29 | new 0.25, old 0.58 (fails) |
| 102 | **0.93** | 0.88 / **0.53** | 0.97 / 0.92 / 0.29 | new 0.96, others 0.02, old 0.04 (**passes**) |

At 192 episodes per cue (`p7`), G2 held-out is 0.17 on seed 101 and 0.63 on seed 102. More training does not rescue
the split that fails. The budget stays at 96 episodes per cue.
