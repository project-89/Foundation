---
doc_id: foundation-contact-projection-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: preregistered
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-port-return-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, projection, contact exchange, coherence capital]
last_sync: 2026-12-16
sync_notes: Local synthetic study. No changes to the registry.
---

# Should a settled contact let go?

A neighboring patch might turn into a new partner if the old contact opens.
The same release could also leave the patch stranded. We want to know whether
a brief observation can support a useful forecast of **both** possible futures.

We will compare the cost of letting go with the gains from a later replacement.
We will allow the existing arrangement to keep improving during that time.
We will ask separately whether overall alignment and connection strength also
improve. These questions can give different answers.

## Technical Details & Receipts

### What this tests

The [last study](../port-return/README.md) tested softness. This constructed
mechanism forces a choice across a barrier. It supplies the alternatives, prior
calibration, model family, clock and actuator. It tests whether an explicit
projection can be useful. It cannot establish endogenous branching, biochemical
kinetics, autonomous escape, global optimality or a protein-folding capability.
No learned parameters, neural nets, native structures, goal contacts from data,
pre-run sweeps or rule-specific calibration sets. Run the entire fixed factorial
grid once and replay it. No statistical population or independent-trial claims.

### Plant and capital

Use [Module 99](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L425)
on a fixed set of potential contacts. Define a held anchor O, a latch X at angle
x, and a receiving patch Y,Z at angles π/2+y and π/2+z. The old O–X and the
new X–Y and X–Z contacts have mutually exclusive geometric gates. The brace
Y–Z transmits a local rotation. This special geometry is a model choice.

```text
a = max(cos x, 0)²                  g = min(cos x, 0)²
c = (a, g sin y, g sin z, cos(y−z))   λ = (1, .75 b, .25 b, 4)
F = Σ λᵢ[cᵢ log I₀(Kᵢ) − Kᵢ²/6] − .65 sin²x − p(1−cos z)
(ẋ, ẏ, ż) = (Fₓ, Fᵧ, v F_z)          K̇ᵢ = .5[cᵢ I₁(Kᵢ)/I₀(Kᵢ) − Kᵢ/3]
```

F is the **negative living contact free energy**, the primary mechanistic
utility. This choice requires log I₀ in the geometric force. Multiplicities
λ enter the force and cost. Bond mobility in gradient coordinates is .5/λ.
The continuous unforced identity is
`dF/dt = Fₓ² + Fᵧ² + v F_z² + Σ2λᵢ K̇ᵢ²`. Check the discrete steps separately.
Retain positive dormant bonds. Exact zero could never regrow under this law.

Initial x=y=z=0, K=(2.2,seed,seed,2.2). Keep this state or impose a single
rotation of X to 7π/12 with all other state unchanged. Every continuous path
to the receiving side crosses a=0. At the jump endpoint both new alignments
are zero. The loss in F is log I₀(2.2)+.65 sin²(7π/12), identical in the
two worlds. The gate closes on the old bond and opens on the receiving pair.
The latch potential actively favors the new orientation after crossing.
The new partners must still turn and develop coupling. The jump is supplied.
Its negative change is included exactly once in the full trajectory. Neither
the work to operate a real actuator nor the computation cost is modeled.

Full grid b∈{1.5,2.25,3}, seed∈{.8,1.4,2}, p∈{.03,.12,.36}, v∈{.01,1,.04,.4}.
Pair (.01,1) and (.04,.4) at fixed other quantities. Shuffle with PCG64 seed
14219. All 108 worlds run both actions with synchronous Euler step .025, common
old state, to time 48. Decision horizon 24. Compare R=release minus H=hold
at equal times. Record all integer snapshots. Independently integrate again
and halve the step for a sensitivity check without redefining any labels.

### Separate canonical readout

Evaluate the existing [canonical metric](../../../experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py)
with default dials at times 0, 2, 24, 48. Use the 4 physical phases above,
unit amplitudes, a symmetric matrix with strengths λK and fixed positive
structural edges, including dormant contacts. A pin is external. This is a
declared mapping to the canon. The phase origin of each site and counting
dormant contacts matter. Save C=Iφ·ρ, Iφ, ρ, K̄, feedback bandwidth and
nested depth. Report whether release beats contemporaneous hold and,
separately, its pre-jump value. No assumption that C and F agree or that C
ascends under these dynamics. Grade the projected product on its own choices.

### What the predictor can see

Use a prior calibration on a separate fresh copy with y=.2 and x=z=0, held
geometry, same initial bonds. Supply b, seed and only the 4 local y samples
at steps 0..3. Hold action and release action both restart without calibration
motion. No speed, pin, world index feature, future response or score is used.
A passive trace at exact rest would reveal neither unknown. This deliberately
grants an active probe and exact knowledge of the calibration law.

Infer z at steps 0..2 from `y_i−y_{i+1}=h·4 log I₀(K_D,i) sin(y_i−z_i)`
on the principal branch, updating the brace D from that gap. Infer speed
from the first z increment and pin from the next. Clip estimates to
[.001,1.5] and [0,2], respectively. Test an independent precision arm with
local readings rounded to 6 decimal places. Report maximum parameter errors.

Project both actions on a reduced model with dt=.1. Keep x=0 in hold.
For release prescribe the unloaded torsion solution
`x=π+atan(tan(7π/12)exp(−1.3t))`, omitting contact feedback on the latch.
Replace brace cosine with `1−(y−z)²/2`, and sine with y−z in its force.
Retain the nonlinear pin and other contacts. Use the corresponding approximate
F and projected C at 24. Forecast release iff its advantage exceeds 1e−9.
No oracle supplied turn beyond the initial manipulation. Fixed inputs,
clock and projection budget across feedback arms. Store both projected states
at t=0,1,2,4,8,12,16,24 before generating the plant continuations.

Controls include projected K fixed at its start, K following the hold schedule
even during release, rounded observation, blind support (p=.12,v=.2), early
scores (jump and t=2), unconditional actions, and input substitution. Swap
only the last 2 local readings across a matched pair. The sham swaps the
first 2 identical readings. This tests the programmed information channel,
not spontaneous use. Give two restricted predictors the best hindsight
choice per group under actual total regret. One knows b,seed,p but lacks
v. The other knows p,v but lacks b,seed. These generous bounds include any
rule depending only on those inputs. They cannot exclude simpler heuristics
combining both. No sweep for any arm. Every selector is graded on the same
live outcomes. Restricting predictors to a shorter horizon is an information
ablation. No runtime advantage is claimed.

### Locked decisions

Use lower mean regret, the forgone advantage from choosing the worse action.
Gaps up to 1e−9 count as ties for accuracy and default to keep in forecasts.
Require a strict 1e−9 improvement in regret. Treat the following gates separately.

- **Contrast.** At least 8 matched pairs have opposite strict F winners at
  24 and at least 8 profitable releases exhibit an actual exchange.
  Exchange requires old gate <.01 and old K below a quarter of its starting
  strength, main replacement alignment >2/3 (weak-bond ignition at r=6),
  and main K above its prior integer-sample minimum by >1e−9.
- **Projection.** At least 8 opposite pairs, both actions correct in ≥75%
  of those pairs, ≥81/108 overall, less F regret than both hindsight bounds,
  jump, t=2 and swapped readings. Record depth outcomes without reselecting.
- **Feedback.** Less F regret than frozen and hold-schedule projections.
- **Precision.** Rounded forecast beats the same regret controls as projection.
- **Canonical.** At least 8 strict wins in each direction for C, and lower
  product regret than both restricted hindsight bounds and both constant
  actions. Also report the intersection of F wins, C wins and C growth from
  the pre-jump level. Joint growth has no automatic pass from either gate.

Persistence at 48 is a diagnostic. Require exchange and positive F advantage
at both times for a persistent exchange. Report wrong releases, missed gains,
per-step domain and ascent, time-step sensitivity and all failed gates. No
exclusion of nongrowing contacts, near ties or unfavorable worlds.

The [driver](../../../Tools/recombination_study.py) checks clean Git state,
records pre-run source hashes, seals readings and choices before physical
execution, and checks all summaries against raw paths. Re-run at the lock
and compare deterministic bytes. This is a local numerical experiment only.

### Pre-run review

Read-only R1 found no blocking issue and stressed that simpler rules using
all inputs remain possible. A separate off-grid finite-difference test found
a sign error in the post-release latch torque before the grid was run. We
corrected it and retained the [gradient test](../../../Tools/recombination_gradient_test.py).
The maximum derivative error fell to 3.31e−10. Targeted R2 confirmed the
corrected torque, mobility factors and independent replay formula by inspection.
