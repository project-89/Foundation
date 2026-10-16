# Rooting status — 2026-10-15

This supersedes the counts in `ROOTING_STATUS_2026-10-14.md`, which still holds the method, the flag meanings, the
gate and the frozen-module table.

**Decision (Michael, 2026-10-15):** "lets add those to the spine". The spine gains the four laws that the 10-14
worklist marked "decision owed". All are definitions plus rooting lemmas; there are no new axioms. Every new theorem's
axiom basis is {propext, Classical.choice, Quot.sound}.

## The four new spine laws

| module | law | headline theorems |
|---|---|---|
| `SpineNoise` | **A_φ noise.** The Langevin noise law, in four forms: finite-grid jump, single-site, diffusive cyclic grid, and the continuum generator (gradient and canon). | `jumpRate_detailedBalance`: every grid form is in detailed balance with exp(−A_H/T) at any frozen amplitudes. `eq_jumpRate_of_detailedBalance`: every rate family in detailed balance IS a spine jump rate, so the form is fully general. `probabilityCurrent_gibbs_eq_zero`: continuum detailed balance. `hasDerivAt_energy_update`: A_φ = −∂A_H at ANY frozen amplitudes (the tree had unit amplitude only). |
| `SpineStuartLandau` | **Second amplitude law.** The Stuart–Landau law, ż = (μ + g\|z\|² − s\|z\|⁴)z + coupling, with A_bound as its soft saturation. | `slLaw_is_gradient`: the SL law is the Cartesian gradient flow of A_H + Landau at genuine amplitudes. `slLaw_descent`: energy dissipation. `organism_local_drift_eq_neg_grad`: the organism's local drift (μ + g\|w\|² − s\|w\|⁴)w = −∇V. `slLaw_polar`: the polar form recovers spine A_φ divided by a². |
| `SpineSU2` | **Second primitive.** SU(2) oscillators (`SU2Oscillator` over `Matrix.specialUnitaryGroup (Fin 2) ℂ`, with amplitude), plus the energy, flow, canon flow, drive and capacity. | `su2Energy_embedState`: on the embedded U(1) sector the SU(2) energy is 2 × spine A_H (2 = tr I₂). `su2Flow_embedState`: the SU(2) flow there is spine A_φ times the circle tangent. `embedOsc_injective`: the abelian sector is a faithful copy. |
| `SpineGauge` | **Bond twists.** Twists enter as a gauge connection: `Twist`, `twistedEnergy`, `twistedPhaseDrift`, `canonTwistedFlow`, `holonomy`. | `twistedEnergy_zero`, `twistedPhaseDrift_zero`, `canonTwistedFlow_zero`: a zero twist gives back the spine. `twistedEnergy_pureGauge`: pure-gauge twists are spine A_H of a rotated state. `gauge_invariance`: energy, flow and holonomy are invariant under gauge transformation. |

`PermutationTest.lean` (flagged `mathematics`) also landed.
- `perm_pvalue_le_alpha` proves P(p ≤ α) ≤ α under exchangeability. It underwrites the v0.14 two-class identity test.
- `alpha_spending_le` and `organism_split_schedule_le` were added later the same day. They bound the organism's
  split decisions over a whole evidence run: 3 × 0.002 + 0.044 = 0.05 (v14 DESIGN D102).

**Late 10-15: identity-decision Lean (803 nodes; +8 `mathematics`, +7 `controller`).** gen_views OK; standard axioms.
- `PermutationTest` gains ATTAINABILITY. A p-value is never below its floor: 1/(m+1) for m relabelings, or
  1/#relabelings for an exact test. A look at a level below the floor never rejects.
  - `organism_early_looks_dead`: with 199 relabelings the schedule's three 0.002 looks were dead.
  - `consolidated_first_look_dead`: with C(11,3) = 165 relabelings no test reaches 0.002 at the consolidated memory's
    first look.
- New module `L1Law` (the canon's L1 law, S(n) = ρ/√(ρ + (1 − ρ)/n)):
  - `sLaw_eq_moment_ratio`: S(n) is the moment ratio of a fresh observation against an n-observation memory.
  - Monotonicity and bounds: S(1) = ρ, S grows with n, S(n) ≤ √ρ.
  - The nearest-memory read: the raw read prefers the larger memory, by more than the 0.05 margin for the organism
    (`organism_raw_read_gap`, 8 vs 3 examples). The size-aware read is unbiased (`excessRead_unbiased`).
  - Context: v15/DESIGN.md sections 4–5.

## Counts (`lake exe gen_views` OK on 2026-10-15)

| flag | 10-14 (637 nodes) | 10-15 (788 nodes) |
|---|---:|---:|
| `spine` | 16 | 140 |
| `rooted` | 96 | 155 |
| `mathematics` | 207 | 251 |
| `unrooted` | 217 | 141 |
| `controller` | 62 | 62 |
| `scaffold` | 39 | 39 |
| **spine + rooted** | **112 (17.6 %)** | **295 (37.4 %)** |

- 149 new nodes come from the five new modules.
- 89 existing nodes were reflagged across 34 files:
  - noise: 16 → rooted, 21 → mathematics;
  - amplitude: 13 → rooted;
  - SU(2): 2 → rooted, 17 → mathematics, 11 stay unrooted with PARTIAL import notes;
  - gauge: 8 → rooted, 1 → mathematics.
- The gate's spine-rooted object list gained 77 objects (`Tools/GenViews.lean`).

**The gate caught two wrong reflags in this pass.** `flatHolonomy_append` (PlaquetteCurvature) and
`normalizedAlignment_unitVec` (StuartLandauReciprocalCLR) were flagged rooted, but their statements reach only
`flatHolonomy` / `normalizedAlignment` / `unitVec`. Those objects were deliberately left OFF the spine list: they are
a list sum, and a unit-slice observable. Both nodes are back to `unrooted`.

## Scope caveats (from the four independent verifiers; all PASS, minor issues only)

- **Tree objects are rooted only in their scope.** That is K ≥ 0 (Coupling is NNReal), unit amplitude where the
  tree object is unit-amplitude, and V = Landau for the SL tree objects.
  - Generic-E objects (amplitude-weighted coherence on an arbitrary inner-product space) are excluded from the spine
    list.
  - So are slice-only objects (`normalizedAlignment`, `unitVec`, `motherEnergy`, `quatEnergy`) and U(1)-image-only
    objects (`finitePathTwistSum`, `flatHolonomy`).
- **The reach check is weak for some nodes.** Before the 77 additions, 23 of 27 SU(2) nodes passed only because
  `Coupling`/`Oscillator` appear in a binder. With the additions they all reach a real law. Binder-only reach still
  satisfies the gate in general; this is item 17 of `LEAN_OUTSTANDING_2026-10-15.md`.
- **Some SL derivative statements are total-function forms.** They use the junk value at a = 0; the hypotheses fence
  it, but titles should say so.
- **`slRadial_cubic_eq_ampDrift`'s title says "positive rate".** The statement is only the identity, so positivity is
  not kernel-checked in that node.

## What is still owed

- **The organism-body legality theorem.** The smooth Landau + Hermitian pair + inhibition + triad energy must be
  bounded below, so that overdamped Langevin has a Gibbs law and EP is legal. Today that is a docstring claim in
  `w1/organism_w1.py`.
- **A settle-to-basin lemma.**
- **Continuum Langevin EP for the SL sector.**
- **The 141 remaining `unrooted` nodes.** They are directed-flow modules (rootable now), capital/realization surfaces,
  higher-rung physics, and 11 SU(2) nodes with partial imports.
- **`scaffold` (39) and `controller` (62)** are unchanged.

The ranked list is `LEAN_OUTSTANDING_2026-10-15.md`.
