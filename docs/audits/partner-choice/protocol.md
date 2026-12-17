---
doc_id: foundation-partner-choice-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: preregistered
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-capital-recovery-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, partner choice, noisy observation, coherence capital]
last_sync: 2026-12-16
sync_notes: Local mechanism study. No registry changes.
---

# Which partner is worth opening for?

A neighbor can move quickly yet be a poor choice once the other connections
adjust. We will nudge a shared support, watch it move through noisy readings
and project the consequences of each possible exchange. Every alternative
will inherit the disturbance. We will also measure what would have happened
if we had left the system alone.

## Technical Details & Receipts

### Scope and fixed design

Follow the [single-partner test](../capital-recovery/README.md). The
experimenter supplies a menu and a latch-opening actuator. There is one
living state at decision time. A separate, explicit calculation estimates
its future. No automatic generation of branches, spontaneous planning,
optimality over unlisted actions, biological prediction or claim about a
physical system computing these paths internally.

Use one old anchor at phase 0, a latch x, a hub π/2+y, and three competing
tips π/2+zᵢ. All tips remain linked to the hub. The action opens to **one**
tip and a shared hub contact or stays shut. The unchosen bonds continue
evolving. All 6 vertices and 8 structural edges enter the same canonical
metric on every action, with the multiplicity-weighted λK matrix, unit
amplitudes and default [canon dials](../../../experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py).
The structural graph includes dormant links. The latch and eligibility
mask are modeling assumptions.

```text
a = max(cos x,0)²    g = min(cos x,0)²    mᵢ = 1 only for the selected tip
c = (a, g sin y, g mᵢ sin zᵢ, cos(y−zᵢ))    λ = (1, .8, bᵢ, 4/3 each)
F = Σ λₑ(cₑ log I₀(Kₑ) − Kₑ²/6) − .65 sin²x − Σ pᵢ(1−cos zᵢ)
ẋ = Fₓ    ẏ = Fᵧ    żᵢ = vᵢ F_zᵢ    K̇ₑ = .5(cₑ I₁(Kₑ)/I₀(Kₑ) − Kₑ/3)
```

The [plant](../../../Tools/partner_physics.py) uses synchronous Euler steps
of .025. F is negative living contact free energy. It drives motion.
C = Iφ ρ is a separate readout. Start all displacements at 0, old and
brace K at 2.2, hub and all candidate K at seed. Impose y=.30 once and
continue for 2 units. Save all 81 frames. Holding continues from here.
A release sets only x to 7π/12, with no field reset. Each continuation
lasts 48. Include the energy jumps in the paths. Run a quiet control for
the same duration without the nudge, including all forks. The probe, the
opening work and the computational budget are externally provided. Compare
the probe's instantaneous F loss and the effects on hold and optimal choice.
No efficiency claim.

Full factorial grid with 3 strength vectors, 4 seeds, 4 families of hidden
(speed, pin) triples and all 6 permutations per family, 288 worlds.

```text
b    (1.25,2,2.75) (2.4,2.4,2.4) (2.5,3,3.5)
seed 1.05 1.35 1.65 2.05
A    (.35,.03) (.7,.05) (1.35,.12)
B    (.85,.01) (1,.065) (1.25,.025)
C    (.18,.24) (.5,.12) (1.1,.04)
D    (.75,.015) (.78,.18) (.81,.36)
```

One orbit holds b, seed and family fixed. Shuffle with PCG64 seed 37019.
No fitting, search, data-dependent arm selection, exclusion, population
inference or repeated-trial significance claims. Before locking, we checked
kinematic capital range on fabricated states and ran an off-grid derivative,
inversion, ruler, state continuity and replay [test](../../../Tools/partner_test.py).
Prior findings informed the model. No benchmark continuations were run.

### Observations and forecast

The [primary forecaster](../../../Tools/partner_forecast.py) receives only
b, seed and the in-place y,z trace. Add independent uniform sensor errors
in ±.001 radians to each post-initial coordinate, PCG64 seed 73531. Exact
and ±.01 arms are diagnostics, scaling the same draw. Initial displacement
is known. There is one realization per setting. The sensor sees all local
angles. It has no access to hidden parameters, family, permutations,
outcomes, or a reset of the physical state.

Reconstruct each brace's coupling using observed angular gaps. Regress tip
displacement on cumulative brace torque and negative integrated sine of
tip angle through the origin, using a pseudoinverse cutoff of 1e−10.
Coefficients are v and vp. Clip v to [.05,1.8] and p to [0,.8]. This
analytic inverse uses all 80 increments for each tip. Reconstruct the
post-probe state at the known step with the inferred parameters. Project
all 4 alternatives to 48 by the same equations at twice the physical step
(.05). Forecast and world share a model family. Save states at 0, 2, 12,
24, 48 plus every decision before any physical continuation. Keep a fixed
bond projection after the same state estimate as a control. Also replace
the estimates with v=.7, p=.10 or cyclically shift the tip observations
while keeping b fixed. All physical outcomes have evolving bonds.

### Decision

Let C₀ be whole-system pre-nudge capital. Each opening receives the minimum
of four dimensionless margins at 48. Hold has score zero. Select the
largest score, giving hold and then lower indices priority within 1e−9.

```text
(C₄₈−C₀)/C₀, (C₄₈−C_hold,48)/C₀, (C₄₈−C₂₄)/C₀, (F₄₈−F_hold,48)/L
L = log I₀(2.2) + .65 sin²(7π/12)
```

L is a fixed reference loss from the preceding experiment. After the nudge
the actual opening loss may differ. A positive score tests renewed growth
and mechanical advantage. The weakest margin determines rank, so a late
rebound can beat a higher plateau. Count disagreements with the highest
endpoint C among successful options. Report the dip at 2 separately to avoid
rewarding a deeper dip. The score charges for no computational overhead.
Report mean forgone score (regret), harmful openings, profitable openings,
best choices when possible, and success with multiple positive alternatives.
A score below −1e−9 is harmful. Hold is a zero fallback on this score only.

Compare the primary with an early forecast (24 vs 12), a linear continuation
of each projected C and F from 12 and 24 to 48, predicted F alone, predicted
C alone, always stay, largest b, fastest inferred v, largest b v/(1+p).
Give the strength, speed, combined, F and C rules separate hindsight vetoes
that hold if their chosen opening does not pass. Bound all rules restricted
to b and seed by the minimum-regret single action per group chosen in
hindsight. Give another bound the unordered support family too. Use a separate
two-percentage-point buffer on each projected opening score as a sensitivity
check. It is not certified. Check the empirical error and the sufficient
top-gap test retrospectively. No arm ever uses true outcomes for forecasting.

### Gates and independent verification

Apply all gates separately. A tie in mean regret within 1e−9 fails superiority.

- Opportunity needs ≥24 worlds with positive options, ≥12 with multiple
  positive options and ≥6 orbits with no single common maximizer.
- Choice needs both world-count minima, ≥75% best decisions on each subset
  and ≤10% harmful among openings.
- Projection needs less regret than all ordinary shortcuts and both hindsight
  group bounds. Partner selection separately needs less regret than all five
  hindsight vetoes. Information needs less than both uncalibrated and shifted.
  Feedback needs less than fixed bonds.
- Exchange needs at least one positive and a physical exchange on every
  positive branch. At 48 the old gate must be <.01, old K under a quarter
  of its initial strength, selected alignment >2/3 and selected K above its
  minimum on earlier integer frames by >1e−9.

Reconstruct action counts from sealed forecasts and raw paths with the
[grader](../../../Tools/partner_grade.py). Compare both active and quiet
paths to an [independent integrator](../../../Tools/partner_replay.py) and
repeat the active run at half step. Keep original labels even if they flip.
Compare complete clean runs byte for byte.

For each pair sharing b and seed, test overlap of noise boxes at .001 and
.01 over 2, 9, 41 and 81 frames. Report the maximum two-world deterministic
minimax regret and randomized lower bound over overlapping pairs. This is an
adversarial information limit. It does not predict the frequency of errors
under the uniform sensor model. Lean statements in
[RecoveryMargin](../../../Tools/RecoveryMargin.lean) and
[NoisyPartnerChoice](../../../Tools/NoisyPartnerChoice.lean) are conditional
mathematics. No sensor-to-trajectory error certification is assumed.

Read-only R1 passed before the lock. The C-only and F-only vetoes still
use projections, testing whether combining objectives helps. The speed and
strength vetoes isolate partner choice with hindsight about abstention.
Maximum off-grid coordinate derivative discrepancy was 2.81e−10 or less.
