# Directed learning from observations and predictive grouping

Can a system change its prediction while it keeps moving? In this model it can.
Each cue activates a separate memory. A disagreement reduces the influence of
the old answer. Motion rotates the remaining error while feedback shrinks it.
The memories can trade answers after a rule change without starting over.

We first gave the learner the correct odds. We then removed that help.
With repeated observations it can discover which visible cues predict the
same outcome when the cues fall into two groups with different odds.
We then removed the cue list in a separate setting. On a repeating
stream, the learner can distinguish moments that look alike and have
the same next answer when their later futures differ. Looking beyond a single next step lets the learner price a candidate split by
its future usefulness: below a price-dependent encounter floor rare noise
cannot pay for a permanent split at centered quadratic capital, delayed
distinctions that look identical today can justify keeping two memories apart
when a differing future lag carries positive weight, and a living Bessel CLR
gate bond can ignite above cost, dissolve below cost, and cross back after a
rule change without a reset. In the `Autonomy` extension, three separate constructions advance the living
substrate: causal statistical scoring evaluates candidate splits directly on a
single noisy raw binary stream where exact consistency breaks down (producing a
shallow depth-1 greedy stopping pattern while disclosing deeper 3-bit structure
and an asymptotic balanced-parity obstruction at horizons 1 and 2); discrete
Adler phase dynamics (`Spine.canonPhaseFlow`, at fixed `Kφ` driven by an
explicit surplus-to-detuning transducer) acquire the phase gap one-way into
`Spine.clr` (with phase-slip and anti-aligned controls); and shared-cost
`Spine.clr` scarcity mediates physical winner-take-all exclusion and reversible
takeover across individually profitable candidates under an explicit Bessel
curvature margin (contrasted with exact near-tie coexistence inside the
curvature band, abundant-budget coexistence, and frozen-bond controls). The
physical witnesses consume supplied candidate-indexed observation banks rather
than raw-stream `splitScore`. Composing raw-stream discovery into competitive
physical gates, oscillator-driven candidate discovery, reciprocal bond-to-phase
feedback (`k → Kφ`), unforced synthesis of the frequency transducer, non-greedy
multi-bit noisy search, and multi-slot (`K > 1`) physical competition remain
open.

## Technical details and receipts

**PROVEN (Lean 4)** under the hypotheses below. This is a local mathematical
handoff. No execution, release or capability credit follows.

### Population model

[DirectedMultiAttractorLearning](../Foundation/Rung0_Substrate/DirectedMultiAttractorLearning.lean)
uses a single negative `SpineTriad.triEnergy` as the positive product cell.
Zero goes to the other cell. Each cell stores a contrast x, a lag coordinate y
and a common lifted phase. A supplied population contrast t encodes a binary
transition row with probabilities (1+t)/2 and (1−t)/2. These can describe forward
and backward destinations on an oriented ring. The feedback is the exact
conditional mean, without sampling noise.

For a selected cell put e = (x−t,y), w = (2+x)/16 and
g = 1−(3/4)(1−d²), where d is the regularized contradiction with κ = 1/64.
One simultaneous step gives e′ = (1−g)e + w(−y,x−t).
The skew term is orthogonal to the old error. In discrete time it still adds
w² to the squared error multiplier. The exact strict descent threshold away
from the center is w² < g(2−g). `overshoot` exhibits failure outside it.

At |t| ≤ 1/4 and ‖e‖² ≤ 9/16, the probabilities stay valid and w stays in
[1/16,3/16]. Risk is bounded by (5/8) raised to the number of visits times
initial risk. The inequality compares a state to its own target. It does
not estimate the distance between arbitrary pairs of solutions.
Each clock must diverge for both rows to learn. The time to a particular
accuracy in wall-clock steps depends on the cue schedule.

The direct two-site phase field uses strengths 1+w and 1−w. At a gap of π/2
its torques are 1+w and −1+w. The supplied detunings −1 and +1 maintain
that gap while both lifted phases advance by w, including in unselected
cells. This is a driven invariant family. There is no claim of capture
from other phase gaps. The same rate rotates the error and advances the
phases. Changing the common angle alone leaves the prediction and bond
update unchanged. For each instantaneous coupling matrix, `no_potential`
tests mixed derivatives at equal phases. At the actual quadrature gap
the cross derivatives both vanish. The updated signed component has an exact decayed
area representation in `plastic_transport`. Its innovation is supplied by
the population update. No sensing mechanism or universal CLR equivalence
is inferred. The error descent is separate from physical work or free energy.

With old risk ≤ 1/16 a switch between any two allowed laws lands in the new
disk. The new risk can jump. Thereafter the geometric bound restarts.
`alternating_witness` learns forward probabilities 5/8 and 3/8 and then the
opposite limits after any finite prefix. `immediate_reversal` compares the
first correction to an unattenuated familiarity weight. It does not prove a
long-term advantage over every fixed gain. `absent_context` exhibits starvation.

### Learning from events and discovering predictive groups

**PROVEN (Lean 4)** in `DirectedMultiAttractorLearning.Observation`. Imagine
four bells that ring before a left or right turn. The learner can tell the
bells apart. It has no list telling it which bells predict the same turn.
It keeps a record for each bell and compares their predictions. In
`parity_witness`, a stream of individual left and right turns eventually
reveals which pairs of bells behave alike.

**What the learner receives.** Each visible cue has a stream of signed
observations. At visit n it uses the first n outcomes, so its new forecast
is for a future observation. `online` shows how to update the mean with a
running count. The target a is this mean clipped to [−1/4, 1/4]. For binary
outcomes encoded as ±1, a limiting contrast t corresponds to a forward
probability (1+t)/2. Probabilities outside [3/8, 5/8] incur clipping bias.
The construction allocates a register per visible cue. Sharing changes the
forecast readout. It does not pool the histories or train unused registers.

**Why it converges.** The update uses the existing `step` with the empirical
target. `stream_bounds` keeps |x| ≤ 3/4 and |y| ≤ 11/16 for every observation
sequence from the cold start. `driven` identifies the signed plastic update
and both driven phase velocities on each visit. Directed motion continues
even at zero prediction error. These results use each cue's visit clock.
No timing hypothesis between visits is needed for the forecast limit.
The discovery theorem assumes diverging counts. A causal implementation
must supply only counts of visits already completed at the time of a forecast.

For true risk R and current clipped estimate a, `tracking` proves
R′ ≤ (4/5)R + 10(a−t)². Convergence of sample means suffices for
`consistent`. If the tail mean converges to a new admissible t, `after_switch`
gives the new limiting prediction without resetting the accumulated observations
or the dynamic state. A long history can delay that change. This gives no
uniform adaptation time or guarantee under endless drift.

**What gets discovered.** On a finite cue set the readout computes the midpoint
of the largest and smallest current predictions. The sign of the
[spine triad](../Foundation/Rung0_Substrate/SpineTriad.lean) compares two
deviations from this midpoint. If exactly two true levels occur, every score
within strictly one quarter of the gap is enough for exact grouping.
`boundary` shows a tie at equality. Neither level, the gap nor the hidden
assignment is a learner input. `discover` proves eventual recovery for every
pair and consistent within-group substitution when every visit count diverges.
`almost_sure_discovery` uses the strong law for integrable, identically
distributed, pairwise independent observations within each cue. Dependence
between cues is allowed. These are assumptions on the streams after sampling.
Arbitrary adaptive sampling need not preserve them.

**Where the energy enters.** In `field_on_spine`, the
[Clifford Mother Primitive](../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean)
on the readout equals the unit-amplitude spine energy. The proof uses the
phase specialization and the bond graph from
[SpineCoherenceAscent](../Foundation/Rung0_Substrate/SpineCoherenceAscent.lean).
The two positive strengths are 1+x and 1+y. The prescribed phase gaps are
arccos(a) and π/2. Their common angle follows the driven pair. This is a
realization of the readout, with the observation setting the first gap.

With unit-centered quadratic maintenance, capital is a+a²/2−R(a)/2.
`gradient_split` derives its gradient in the live bond coordinates and
identifies the update as that gradient times the gain plus a perpendicular
component. `ascent` proves a gain of at least 3R(a)/16 at fixed a.
`capital_limit` gives the ceiling at the true fixed field.
When the reference changes from a to b the signed observation work is
(1+x)(b−a). The actual
[bulk CLR capital](../Foundation/Rung0_Substrate/JointCoherenceAscent.lean)
also subtracts the change in Bessel maintenance relative to quadratic
maintenance. `work_balance` and `stream_ascent_iff` give the exact balance
and sign criterion. `observation_dip` shows a decrease of the moving quadratic
score after opposite outcomes. No unconditional bulk ascent, physical sensing
cost, spontaneous acquisition of the phase gaps or derivation of this update
from bulk CLR is claimed.

### Forming predictive states from a single stream

**PROVEN (Lean 4)** in
[`DirectedMultiAttractorLearning.Formation`](../Foundation/Rung0_Substrate/DirectedMultiAttractorLearning.lean).
This is a separate deterministic setting. The input is a sequence of bits.
The algorithm receives no cue identities, episode boundaries, period,
target frequencies or number of classes. The clock and binary alphabet
are given. A concept here means a set of pasts with the same future
continuation. This definition concerns prediction. It carries no claim
about semantic understanding.

**What counts as a cue?** At time n try lengths d starting at zero.
Compare every pair of completed d-bit windows in the first n bits. If
identical windows ever had different next bits, reject d. Use the shortest
remaining length and look up the last d bits in that catalogue. Only
positions with an observed successor can vote. The reply set is empty or
a singleton. The learner has no directional prediction on a cold read.
The Boolean lookup defaults to false in this case, but the replay length
is zero. `live_visit` requires an outcome in the reply set before it can
be used to justify a step.
`causal` and `cell_causal` prove that replacing the entire unseen future
cannot change the catalogue size, choice of length, matches, reply or
learned state at n.

**When does experience change the catalogue?** At fixed depth, seeing
the first completed example of a history adds exactly one entry
(`new_entry`). Another example of a familiar history can instead refute
its old answer. `deepen_iff` proves that this is precisely when the depth
grows. The new windows separate both conflicting examples when both have
enough recorded past (`separated`). The catalogue is rebuilt at a depth
change, and `count_mono` proves that its cardinality is always monotone
nondecreasing even across depth increases (every prior completed `d`-word
occurs before the newest `(e-1)`-window and therefore prefixes a completed
`e`-word; formalized from the Astra R1 review observation). A late
exception after a long silence can still force the new depth all the way
to the length of that silence.

**A case where the next answer hides a distinction.** Consider repeating
`0011`. After eight bits the minimum depth is two and there are four
predictive states (`pulse_witness`). The table gives the continuations
of this particular stream.

| Recent history | Next bit | Next four bits |
| --- | --- | --- |
| `00` | `1` | `1100` |
| `01` | `1` | `1001` |
| `11` | `0` | `0011` |
| `10` | `0` | `0110` |

**What the register loses.** After 10 bits the history is `00`. After
11 bits it is `01`. Both have two completed matches followed by `1`.
`register_collision` proves that the entire rotating register agrees,
including the angle, even though the second future bit differs. The
catalogue key carries information that the register alone cannot recover.

**Why the count is exact.** For any stream with finite deterministic
order, every wrong shorter length has a finite counterexample. Hence the
minimum sufficient order eventually stabilizes. For an exactly periodic
stream of least positive period p, all phase positions have been tested at
every candidate length up to p by time 2p. From there:

- `two_laps` gives the minimum sufficient length, and `forecast` gives
  the correct next bit before it is observed.
- `predictive_iff` says that two recovered words agree exactly when
  every future bit agrees. The continuation proof iterates the
  deterministic next-bit law.
- `exact_count` gives p distinct predictive states. `minimal_machine`
  proves the lower bound for any finite autonomous deterministic state
  machine producing this orbit. It is a bound on predictive states,
  with no bound on the bits or computation needed for discovery.
- `any_size` constructs a binary stream realizing each positive finite
  count. `indistinguishable_prefix` gives two periodic completions of
  any finite silence with different next bits and different eventual
  counts. The 2p guarantee uses the actual period in the proof only.
  There is no general internal certificate that enough data have arrived.

**Connection to living coherence.** Each current history selects the
earlier matching windows. Their observed successors all have one sign
(`faithful`). Replay their signed observations through the existing
`Observation.learn` update. This permits a change of partition to use
earlier data, at a storage and replay cost. The recovered cell's sign is
correct by 2p. After m prior complete matches its risk is bounded by
(5/8)ᵐ/16 about the clipped target ±1/4. This is a sign readout. The
clipping prevents calibration to a deterministic probability of zero or one.

Once the partition is recovered, the same history returns one period
later with exactly one additional example. `return_step` proves exact
equality between replay and advancing the previous state once. This
uses a local visit clock. The intervening ticks of an inactive oscillator
in the population model are absent here. The
phase advances by at least 1/16 on that visit. `return_balance` bounds
the clamped quadratic capital gain below by 3/16 of the prior risk and
retains the signed difference in bulk maintenance. This uses the same
[Clifford Mother energy](../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean)
via `Observation.field_on_spine`, `score_identity` and `work_balance`.
The search over lengths is algorithmic. No claim is made that free
oscillator dynamics generate the search, or that a revisit resets
the oscillator to equilibrium.

**Is a split worth paying for?** For one use of each opposite target,
separate centered predictions earn 1/16 more quadratic capital than the
best shared prediction. `split_balance` charges residual errors and an
explicit extra price. `affordable` bounds the benefit after finite replay.
`break_even` proves strict advantage at the centers exactly below that
price. `bulk_price` adds the Bessel maintenance correction. This comparison
does not price search, storage, replay or detuning. It gives no immediate gain from splitting
two histories with identical next answers. The rule enforces consistency,
even when the economic test would reject a split.

**Open.** A single outlier can cause over-refinement under exact
deterministic consistency. `unbounded_silences` shows why no fixed order
suffices for arbitrarily long silences ending in pulses. The `Valuation`
section below addresses multi-step valuation, outlier suppression,
reversible noisy split/merge decisions, and a living CLR gate bond; having
the changing bonds perform the history search itself remains open.

### Valuing memories by future usefulness and living Bessel CLR gating

**PROVEN (Lean 4)** in
[`DirectedMultiAttractorLearning.Valuation`](../Foundation/Rung0_Substrate/DirectedMultiAttractorLearning.lean).
This section extends the living readout across a finite future horizon
`H` with nonnegative horizon weights `γ : Fin H → ℝ`, connects it to a
single composite Clifford Mother bond graph, prices memory splits under
noisy streams and finite slot budgets, and couples the empirical surplus
into a living Bessel CLR gate bond (`Spine.clr`).

**Composite Clifford Mother graph and Coherence Ascent.** A horizon-`H`
bank `Fin H → State` lives on one composite `BondGraph (3*H) (2*H)` with
three oscillators and two nonnegative bonds per future lag (strictly
positive when `γ h > 0` and `S` is safe).
`bank_field_on_spine` and `bank_field_value` prove that its single
[Clifford Mother energy](../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean)
equals unit-amplitude `Spine.energy` and decomposes into
`-∑ h, γ h * (1 + (S h).x) * a h`. `bank_capital_identity` identifies
the discounted quadratic capital with minus composite spine energy less
weighted quadratic maintenance. At unit horizon weights (`γ ≡ 1`),
`bank_bulk_eq_freeCapital_unit` proves exact equality with
[JointCoherenceAscent.freeCapital](../Foundation/Rung0_Substrate/JointCoherenceAscent.lean);
for general `γ`, `bankBulk` sums the `γ`-weighted per-horizon bulk
capitals explicitly because Bessel maintenance `clrCost` is nonlinear in
bond strength. `bank_ascent` and `bank_work_balance` extend clamped
capital ascent (`≥ 3/16` of discounted risk), persistent phase rotation,
chiral updates, and the signed observation-work balance to all horizons.
As in `Observation`, the phase gaps `arccos(a h)` and `π/2` are
prescribed rather than spontaneously acquired.

**Exact multi-horizon split-value law and outlier tradeoff.** For two
candidate memories with positive weights `p, q`, admissible profiles
`tu, tv`, safe banks `Su, Sv, Ss`, and explicit slot price `c`,
`split_value_identity` proves that the net multi-horizon split benefit
equals
`sepVal γ p q tu tv = (p*q)/(2*(p+q)) * ∑ h, γ h * (tu h - tv h)^2`
plus pooled tracking error minus separate residual risk minus `c`.
Delayed divergence produces positive separation value only when at least
one differing lag carries positive weight `γ h > 0`.
`split_break_even` gives the exact iff threshold `c < sepVal` at the
rotating centers, and `bulk_split_balance` retains the exact Bessel
maintenance correction. Because the harmonic factor satisfies
`p*q/(p+q) ≤ min p q` and `|tu h - tv h| ≤ 1/2`, `rare_outlier_bound`
caps `sepVal` at `(min p q / 8) * ∑ γ`, and `outlier_unprofitable` proves
that merging strictly beats splitting below that price-dependent
frequency floor at the rotating centers in quadratic capital. This
suppresses rare noisy outliers asymptotically at centered quadratic
capital (without bounding transient live estimates, general bulk capital,
or exact-consistency catalogue refinement), while exposing the dual
tradeoff: genuinely rare true events below that floor also fail to pay
for a permanent slot under unweighted quadratic capital.

**Breaking `register_collision` and the strict horizon hierarchy.** For a
raw binary stream `x`, `lagHits x n h` keeps only completed matches whose
`(h+1)`-step outcome lies strictly before `n`, and `lagCell x n h` replays
their chronological observed signs (`lagCell_causal`; empty `lagHits`
returns the cold state). At lag `0`,
`lagCell_zero_eq_cell` matches `Formation.cell` unconditionally on every
stream and time. On any primitive `Cycle x p`, `lagEvidence_bound` gives
geometric risk contraction at every lag once `2*p ≤ n` and
`(m+1)*p + h ≤ n`, and `lagReturn_step` proves exact equality between
replay and one incremental living update at return for every lag `h`
(including `h ≥ p`) once `2*p + h ≤ n`. On `pulse = 0011...`,
`pulse_collision_resolved` proves that at `n = 10` (`00`) and `n = 11`
(`01`), lag-0 cells still collide identically and a myopic (`H = 1`)
economist scores the split at `0` (rejecting it for all `c > 0`), whereas
lag-1 cells strictly separate with opposite signs and a 2-horizon
economist with `γ 1 > 0` scores the split at `γ 1 / 32 > 0`. Conversely,
`horizon_hierarchy_obstruction` proves that NO fixed finite horizon
eliminates collisions: for every `H ≥ 1`, on `metronome (H + 2)` at
`3(H+2)` and `3(H+2) + 1`, the entire horizon-`H` living register banks
(including all `H` angles) collide identically with zero `H`-horizon
value, while horizon `H + 1` separates their `(H+1)`-th bit with opposite
signs.

**Noisy empirical valuation, tail recovery, and admissible knife-edge
boundary.** Given two supplied candidate cues with lag-indexed observation
streams and visit clocks `Nu, Nv`, `empVal` computes the separation value
from the live oscillator contrasts and empirical frequencies (no oracle
targets or true frequencies; if `Nu n + Nv n = 0` or one cue has zero
visits, Lean evaluates `empFreq = 0` or `1` and `empVal = 0`).
`empVal_tendsto` and `noisy_split_or_merge` require BOTH clocks to
diverge (`Nu, Nv → ∞`), the relative frequency `empFreq` to converge to
`p`, and all limiting means to be admissible (`|t| ≤ 1/4`).
`almost_sure_valuation` establishes almost-sure optimality under
deterministic diverging clocks with convergent `empFreq` and
pairwise-independent, identically distributed integrable observations
within each supplied `(cue, lag)` stream (allowing arbitrary cross-cue
and cross-lag dependence; adaptive closed-loop clocks and causal lag
availability of supplied streams are not proved there). Because
`Observation.after_switch` forgets finite prefixes without resetting
oscillators or accumulators, `reversible_split_merge` proves conditional
tail recovery of `empVal` after any finite prefix `(ku, kv)`.
`knife_edge_boundary` proves profile-space sensitivity within the
admissible domain: at exact equality `sepVal = c` with interior slack
(`|tu h₀| < 1/4`) on some positively weighted differing lag, arbitrarily
small admissible perturbations (`bankAdmissible tu'`) flip the discrete
threshold test in both directions (under nonnegative weights, profiles
attaining opposite admissible endpoints `±1/4` on every positively
weighted lag already reach the admissible ceiling and admit only
non-increasing admissible perturbations, whereas equal endpoints such as
`(1/4, 1/4)` vs `(-1/4, 1/4)` can still increase separation by moving
inward on a matching lag; stochastic oscillation is not claimed).

**Living Bessel CLR memory-partition gate (`Spine.clr`).** Coupling a
surplus sequence `v - c` into physical alignment
`gateAlign r β c v = min 1 (max 0 (4/r + β*(v - c))) = cos(gateGap)`
drives a genuine `Spine.clr` bond `k' = k + Spine.clr η r⁻¹ gateGap k`.
`gate_is_spine_clr_gradient` roots its increment on `Spine.clr`, the von
Mises potential gradient, and the bulk CLR mobility gradient of
single-bond free capital. For `0 < η` and `2η < r`,
`gate_invariant_pos_bounded` keeps every positive seed `k₀ > 0` strictly
positive and bounded in `(0, max k₀ (r/2)]` for arbitrary surplus streams.
`gate_zero_and_frozen_control` proves both that `k₀ = 0` cannot self-ignite
and that the frozen-bond control (`η = 0`, `dK/dt = 0`) remains immobile
at `k₀` (strict separation from the frozen control holds for the
demonstrated non-fixed-point ignition and dissolution transitions; a
positive constant-input fixed point of `Spine.clr` coincides with its
frozen control). For `r > 4` (so `4/r ∈ (0, 1)`), `β > 0`, and `k₀ > 0`,
`gate_dissolves` proves geometric collapse to `0` whenever `v → V < c`,
`gate_ignites_and_persists` proves finite-time crossing and eternal
persistence above the explicit positive floor `gateFloor r β c V` (with no
unique-fixed-point convergence claim) whenever `v → V > c`, and
`gate_reversible_after_switch` plus `empirical_gate_reversibility` prove
conditional tail recovery when `empVal` drives `gateTraj` directly across
any finite prefix without reset. `switched_stream_gate_witness`
demonstrates actual threshold crossings in BOTH directions on spliced
deterministic floor-difference `±1` streams (`Observation.signs`, `n + 1`
clocks, exact frequency `1/2`, `γ = ![1, 1/2]`, `c = 3/256`, `η = 1, r = 8,
β = 16`): one pair dissolves from `1/2` to `< 1/100` (with `empVal < c`)
and then re-ignites upward above `1/3` after switching without reset; the
other ignites upward from `1/100` above `1/3` (with `c < empVal`) and then
dissolves to `0` after switching without reset. The surplus-to-gap
transduction map `gateGap` is prescribed; no claim is made that unforced
oscillator dynamics synthesize the comparator or transducer, or that the
gate autonomously reorganizes a memory partition.

**Finite memory budget allocation and myopic vs. horizon-2 witness.**
`budget_allocation_optimal` proves (for arbitrary additive scalar scores,
assuming non-overlapping, non-interacting candidate splits) that any
feasible subset `A*` (`A*.card ≤ K`) of strictly profitable top-value
splits that either fills the slot cap (`A*.card = K`) or includes every
profitable split (`∀ b ∉ A*, V b ≤ c`) maximizes additive net value over
all feasible subsets `A` with `A.card ≤ K`.
`physical_budget_allocation_optimal` specializes this to additive
independent candidate splits evaluated at their rotating centers in
`splitBenefit` on the composite Clifford Mother graph (under the same
feasibility and budget-saturation/all-profitable condition).
`noisy_budget_winner` proves eventual empirical ranking and profitability
of the stronger split. `myopic_vs_horizon_witness` uses deterministic
floor-difference `±1` streams (`Observation.signs`, separate supplied lag
streams on identical `n + 1` clocks giving exact empirical frequency `1/2`)
realizing Split `A` (`tuA = ![1/8, 0]`, `tvA = ![-1/8, 0]`, `V₁ = V₂ =
1/128`) and Split `B` (`tuB = ![1/4, 1/4]`, `tvB = ![1/4, -1/4]`,
`V₁ = 0`, `V₂ = 1/64` at `γ₂ = ![1, 1/2]`):
1. *Budget-1 purchase reversal at `cComp = 1/256`*: `{A}` is strictly
   profitable (`+1/256`) and uniquely optimal over all `S.card ≤ 1` under
   myopic (`H = 1`) valuation, whereas `{B}` (`+3/256`) strictly beats
   `{A}` and is uniquely optimal under 2-horizon valuation; both empirical
   1-horizon and 2-horizon living scores eventually recover those exact
   rankings and profitabilities.
2. *Independent-gate separation at `cGate = 3/256` from tiny seed
   `k₀ = 1/100`*: both myopic gates and `A`'s 2-horizon gate dissolve to
   `0`, whereas `B`'s 2-horizon living Bessel CLR gate ignites upward from
   `1/100` above `1/3 < gateFloor` forever, strictly separating from the
   frozen-bond control (`η = 0`, stuck at `1/100`). (At `cComp = 1/256`,
   `A` remains profitable on its own, so suppressing `A` under a shared
   slot cap would require a separate competitive mechanism beyond
   independent gates.)

**Open.** Local causal statistical split scoring on noisy raw streams, driven
one-way Adler phase-gap acquisition via `Spine.canonPhaseFlow`, and physical
shared-cost `Spine.clr` winner-take-all competition (under a Bessel curvature
margin) are addressed as separate constructions in the `Autonomy` section
immediately below. Oscillator-driven candidate discovery, composing raw-stream
discovery into competitive physical gates, reciprocal bond-to-phase (`k → Kφ`)
feedback, adaptive closed-loop sampling under non-i.i.d. exploration, unforced
oscillator synthesis of the frequency transducer, non-greedy multi-bit search,
multi-slot (`K > 1`) physical competition, and pricing rare catastrophic events
beyond unweighted quadratic capital remain open.

### Noisy raw-stream split scoring, driven Adler phase locking and shared-cost CLR competition

**PROVEN (Lean 4)** in
[`DirectedMultiAttractorLearning.Autonomy`](../Foundation/Rung0_Substrate/DirectedMultiAttractorLearning.lean).
This section develops three separate constructions on the living substrate
while keeping every hypothesis and boundary explicit.

**1. Causal noisy context-tree split scoring from one raw binary stream.**
`consistent_clip` extends `Observation.consistent` to arbitrary limiting
sample means `t : ℝ` (the living oscillator converges to `clip t`, matching
`t` verbatim when `|t| ≤ 1/4` and clipping stronger contrasts to `±1/4`). For
a single raw binary stream `x : Formation.Stream` and a supplied parent suffix
`(d, w)`, `occChild x n d b w h` records only completed suffix extensions
`b :: w` whose lag-`h` continuation lies strictly before `n`, `childCell`
replays their chronological signs into `Observation.learn`, and `splitScore`
evaluates the empirical separation score (zero-visit convention `p = 0`,
`splitScore = 0`; empty horizon `H = 0` gives `0`). `splitScore_causal` proves
strict causality (dependence exclusively on bits `< n`).
`raw_childCell_consistent` and `noisy_tree_consistency` prove that whenever
both child counts diverge, their empirical frequency converges to `p`, and
their raw conditional lag-`h` sign averages converge to `t₀ h` and `t₁ h`,
`splitScore` converges to `sepVal` on the clipped profiles (exact `sepVal`
when both profiles satisfy `|t| ≤ 1/4`), deciding splitting above `c` and
stopping below `c`. Three raw-stream witnesses delineate both capability and
limits:

- `noisy_stream_beats_exact_depth`: on `noisyOrder1` (the deterministic 50-bit
  periodic Euler cycle `base50` — whose one- and two-bit empirical transitions
  match an order-1 transition law with shallow contrasts `±1/5 ∈ [-1/4, 1/4]`
  and zero clipping bias on the tested depth-0 and depth-1 profiles — perturbed
  on sparse blocks `0^{k-1} 1` at `8^k` (`k ≥ 2`) of cumulative density
  `≤ (log₈ m + 1)^2 / m → 0`), exact-consistency `Formation.depth` diverges to
  `∞`, whereas causal `H = 1` `splitScore` converges to `1/50` at depth `0` and
  to `0` at both depth-1 leaves `![false]` and `![true]`, producing an eventual
  depth-1 greedy stopping pattern for every `c ∈ (0, 1/50)`. *Deeper-structure
  disclosure:* `base50` is not memoryless beyond two-bit histories — all four
  depth-2 splits retain 3-bit predictive dependence with limiting `H = 1`
  `splitScore = 3/100` (where raw contrasts exceed `1/4` and clip), which a
  depth-1 greedy stopper misses.
- `pulse_horizon_escapes_depth0_trap`: on `Formation.pulse` (`0011`), a myopic
  (`H = 1`) depth-0 splitter sees `splitScore → 0`, whereas horizon `H = 2`
  (`γ₂ 1 > 0`) sees `γ₂ 1 / 32 > 0` (with lag-1 conditional means `±1` clipped
  to `±1/4`).
- `hidden_parity_greedy_obstruction`: on the deterministic 12-bit balanced
  parity cycle `xor12` (`000010110111`), BOTH `H = 1` and `H = 2` root (`d = 0`)
  `splitScore` converge to `0` (defeating eventual positive-price root splitting
  at horizons `1` and `2`), while both depth-1 splits (`![false]` and `![true]`)
  converge to `1/32 > 0` at `H = 1` (with raw conditional means `±1/3` clipped
  to `±1/4`). This obstruction is asymptotic and specific to horizons `H ∈ {1, 2}`
  (transient finite-time scores such as `n = 6` or longer temporal horizons such
  as lag index `3` / `H = 4` lie outside this claim).

**2. Driven phase-gap acquisition via `Spine.canonPhaseFlow` (`A_φ`) coupled
one-way into `Spine.clr` (`A_K`).** `adler_on_spine` roots the phase-difference
drift of two unit oscillators coupled symmetrically by `Kφ` with detuning
`![0, Δω]` directly on `Spine.canonPhaseFlow`, yielding
`Δω - 2 Kφ sin(φ₁ - φ₀)`. Mapping valuation surplus `v - c` into clamped
target alignment `dynAlign r β c v = min 1 (max (2/r) (4/r + β*(v - c))) ∈
[2/r, 1]` and frequency detuning `dynDetune Kφ r β c v = 2 Kφ √(1 - dynAlign²)`
drives discrete Adler updates `adlerStep τ Kφ Δω θ = θ + τ*(Δω - 2 Kφ sin θ)`
at fixed `Kφ`. For `r > 4`, `0 < Kφ`, `0 < τ`, and `2 Kφ τ ≤ 1`,
`adler_invariant_and_contraction` proves invariance of `[0, arccos(2/r)]` and
uniform contraction `1 - 4 Kφ τ / r` to `arccos a`, and `adler_locks` proves
that under convergent valuation `v n → V` from ANY initial angle
`θ₀ ∈ [0, arccos(2/r)]`, the angle locks to `arccos(dynAlign r β c V)` and its
cosine locks to `dynAlign r β c V`. Two explicit failure controls establish the
locking boundaries: `adler_unlocked_drift` proves monotonic phase slip to `+∞`
whenever `Kφ ≥ 0`, `τ > 0`, and `Δω > 2 Kφ`, and `adler_unstable_equilibrium`
proves that `θ_u = π - arccos a` is a fixed point with `cos θ_u = -a ≤ -2/r < 0`
that strictly drains `Spine.clr η r⁻¹ θ_u k < 0` for every `η, k > 0` even when
`a > 4/r` (without separately exporting a stability theorem).
`coupled_phase_clr_on_spine` roots the two-layer step `coupledPhaseCLRStep` on
both `Spine.canonPhaseFlow` (`A_φ`) and `Spine.clr` (`A_K`) evaluated at the
**live angle `θ`** (removing `arccos` from the bond law). `clr_cos_dynamics`
and `coupled_phase_clr_gate` prove that under `0 < η`, `4 < r`, `2η < r`,
`0 < Kφ`, `0 < τ`, `2 Kφ τ ≤ 1`, `0 < β`, `0 < k₀`, and ANY
`θ₀ ∈ [0, arccos(2/r)]`, a convergent surplus tail `v (cut + n) → V` preserves
`θ_n ∈ [0, arccos(2/r)]` and `k_n ∈ (0, max k₀ (r/2)]`, eventually persists
above `cosFloor r (dynAlign r β c V) > 0` (using half-margin `(r * aLim - 4)/2`
so strict crossing holds even when `dynAlign = 1`) for `V > c`, and converges
to `0` (via geometric decay inside the proof) for `V < c`, without reset.
*Honest scope:* `dynDetune` is an explicit surplus-to-frequency transducer and
`Kφ` is fixed (one-way phase-to-bond cascade; the evolving CLR bond does not
feed back into `A_φ`).

**3. Physical multi-gate competitive budget mediation via shared-cost
`Spine.clr`.** Across any finite candidate family `E`, coupling all candidate
memory gates through one shared maintenance rate
`sharedLambda lam₀ μ k = lam₀ + μ ∑_e k_e` defines `compStep` and `compTraj`.
`comp_is_spine_clr` roots every bond increment directly on `Spine.clr`
(`clrDrift`) at the shared maintenance cost and live angle `θ e`. For
`0 < η < 2`, `0 < lam₀ < 1/4`, `0 < μ`, nonnegative cosines `0 ≤ cos(θ n e)`,
and positive seeds summing to at most `compCap lam₀ μ = (1/2 - 2 lam₀)/(2μ)`,
`comp_invariant` proves strict positivity `0 < k n e` and global capacity
invariance `∑_e k n e ≤ compCap lam₀ μ` for all `n`.
`comp_frozen_and_zero_control` verifies frozen-bond immobility (`η = 0`) and
zero-seed non-ignition (`k₀ e = 0`). Under `0 < η ≤ 1`, `0 < lam₀ < 1/4`,
`0 < μ`, nonnegative cosines `0 ≤ cos(θ n e)` converging to limiting cosines
`c e` (`Real.cos (θ n e) → c e`), and positive seeds with `∑ k₀ ≤ compCap lam₀ μ`,
if a unique leader `eStar` is profitable at base cost (`4 lam₀ < c eStar`) AND
beats every rival modulo the strict Bessel curvature margin
`∀ e ≠ eStar, c e < c eStar * (1 - compCap^2 / 4)`, then `comp_winner_takes_all`
proves that EVERY rival `e ≠ eStar` (even if individually profitable and
initially stronger inside `compCap`) converges to `0` (via geometric ratio
contraction inside the proof), while `eStar` eventually persists inside
`[compWinFloor lam₀ μ (c eStar), compCap lam₀ μ]` (`compWinFloor = min 1
((cStar - 4 lam₀)/(1 + 16μ))`). `comp_reversible_takeover` proves post-switch
takeover after any finite prefix `cut` without reset under the same hypotheses.
Conversely, two coexistence results illustrate limits of exclusion:

- `comp_abundant_coexistence`: at zero shared scarcity (`μ = 0`, `0 < η`,
  `0 < lam₀ < 1/4`, `2 η lam₀ < 1`, nonnegative convergent cosines
  `Real.cos (θ n e) → c e`, positive seeds `k₀ e > 0`), every individually
  profitable gate (`4 lam₀ < c e`) eventually persists inside
  `[cosFloor (1 / lam₀) (c e), max (k₀ e) ((1 / lam₀) / 2)]` while subcritical
  gates (`c e < 4 lam₀`) converge to `0`.
- `comp_near_tie_coexistence`: inside the excluded Bessel curvature band, even
  at positive scarcity (`lam₀ = 1/8`, `μ = 1/2`, `η = 1/2`, `compCap = 1/4`),
  strictly ranked individually profitable alignments
  `1/2 < cos(θ true) < cos(θ false) < 1` with positive seeds `k₀ = (1/10, 1/20)`
  (`∑ k₀ = 3/20 < 1/4`) form an exact stationary equilibrium (`compTraj ... n =
  k₀` for all `n`) where the weaker rival survives indefinitely.

Two concrete witnesses cover the driven one-way cascade **empirical valuation
(from supplied candidate-indexed observation banks on synchronized `n + 1`
clocks) → `dynDetune` → Adler phase acquisition (fixed `Kφ`) → competitive
`Spine.clr`** on deterministic floor-difference `±1` streams
(`Observation.signs`, `γ₂ = ![1, 1/2]`) in the exact profitable-pair regime of
`myopic_vs_horizon_witness` (`cComp = 1/256`, `V₂(A) = 1/128 → 5/8`,
`V₂(B) = 1/64 → 7/8`, `lam₀ = 1/8`, `β = 32`, `η = 1/2`, `Kφ = 1/2`, `τ = 1`).
Neither witness consumes raw-stream `splitScore` or discovers its candidate
family from a single unlabelled stream:

- `unified_autonomous_witness`: starting with incumbent `A` 10× stronger and
  aligned (`k_A(0) = 1/5`, `θ_A(0) = 0`) and challenger `B` tiny and misaligned
  below the CLR threshold (`k_B(0) = 1/50`, `θ_B(0) = arccos(1/4)`),
  `cos θ_A → 5/8` and `cos θ_B → 7/8`; under abundant budget (`μ = 0`), BOTH
  eventually persist (`k_A > 1/3`, `k_B > 2/3`); under scarce shared-cost
  `Spine.clr` (`μ = 1/2`, `compCap = 1/4`), `B` physically overtakes `A` upward
  from `1/50` into `[1/24, 1/4]` eventually while the profitable incumbent `A`
  converges from `1/5` to `0`; the frozen control (`η = 0`) stays stuck at
  `(1/5, 1/50)`.
- `comp_switched_takeover_witness`: actual two-phase switched bond dominance on
  one driven `(A_φ, A_K)` shared-cost cascade with zero reset — Phase 1
  (`n ≤ N`) starts with `B` dominant (`1/5`, `θ = 0`) and `A` tiny and
  misaligned (`1/50`, `arccos(1/4)`), `A` leads (`1/64` vs `1/128`), driving
  its phase toward `arccos(7/8)` while establishing the finite bond crossing
  `k_A(N) ≥ 1/24` and pushing `0 < k_B(N) < 1/100`; splicing the supplied
  streams at `N + 1` without resetting accumulators, phases, or bonds reverses
  leadership so `B` recovers from `< 1/100` into `[1/24, 1/4]` eventually while
  `A → 0`.

**Open.** Composing raw-stream candidate discovery (`splitScore`) directly into
competitive physical gates, oscillator-driven candidate search, reciprocal
bond-to-phase (`k → Kφ`) feedback, unforced oscillator synthesis of the
surplus-to-detuning transducer `dynDetune`, non-greedy multi-bit search over
noisy raw streams (beyond balanced-parity obstructions like `xor12` and deeper
correlations like depth-2 of `base50`), physical multi-slot (`K > 1`)
competitive equilibria and general near-tie dynamics inside the Bessel
curvature band, adaptive closed-loop sampling, and pricing rare catastrophic
events remain open.

### Stage 2 import manifest

Import the module paths below. Prepend `Foundation.Rung0.` and the final
module component to each declaration name. The frozen source revision is
`40b29adcac04aaa03b64f2ac55f2035bf9e0bc18`. The public base is
`473996dcf7bd5d5dce297b71534e5a0ba61bdc2b`. Downstream owners should prove
their representation maps, rounding bounds and observation hypotheses before
replacing any implementation-specific statement.

| Lean import | Reusable declarations | Source boundary |
|---|---|---|
| `Foundation.Rung0_Substrate.ChiralSurvival` | `chiral_skew`, `chiral_history`, `chiral_separation`, `chiral_wake`, `chiral_margin`, `chiral_collision`, `chiral_observable`, `chiral_field_margin`, `chiral_eq_lohe` | ChiralSurvival over real traces. Identity transport connects the field to the generalized directed Lohe law. |
| `Foundation.Rung0_Substrate.MaskedGateStarvation` | `lag_quadratic`, `gate_starvation`, `gate_uniform_decay`, `gate_scale_duty`, `gate_mass_obstruction`, `gate_order_obstruction`, `gate_extension_safe` | Weighted finite lag moments and thresholds. Specific time windows and old or recent span policy stay downstream. |
| `Foundation.Rung0_Substrate.DirectedResponseGeometry` | `recover_anchor`, `anchor_stability`, `probe_resolution_iff`, `directed_certified`, `corroboration_frontier`, `joint_obstruction_iff`, `supported_feasible_iff`, `absolute_cold_veto`, `absolute_or_tie_veto`, `recovery_nearest`, `supported_recovery`, `block_context`, `block_collision` | AnchorRecovery, AbsoluteSupport, DirectedProbe, CorroboratedChannels, the metric part of CorroboratedRecovery, CrossBlockOrder and their geometric prerequisites. DirectedRead depends on the event log and remains downstream. |
| `Foundation.Rung0_Substrate.ContextReversal` | `reciprocal_zero`, `symmetric_schedule`, `reversed_transport`, `two_hops_insufficient` | Generalized Circulation. The specific four-substep experiment stays downstream. |
| `Foundation.Rung0_Substrate.ContextReversal` | `familiarity_lock`, `conflict_bounds`, `conflict_isometry`, `conflict_agreement`, `attenuated_reversal`, `reversal_witness`, `pooling_window`, `pooling_witness` | Real conflict fraction and score thresholds. The reversal condition is exact in the attenuation variable. The Gibbs example assumes a relative exponential weight. |
| `Foundation.Rung0_Substrate.ContextReversal` | `conjunctive_middle`, `middle_frame_budget`, `transitive_gain`, `soft_frame`, `soft_lipschitz`, `factored_frames`, `uncancelled_key`, `coprime_stride` | Alternating paired transfers, single orthogonal path, regularized radial response, independent frames, factored sums and general stride. No claim about an archive, grid or machine representation. |
| `Foundation.Rung0_Substrate.DirectedMultiAttractorLearning` | `obstructions`, `no_potential`, `partition`, `simultaneous_flow`, `plastic_transport`, `tick_flow`, `risk_balance`, `sharp_boundary`, `rotating_attractor`, `clock_bound`, `directed_convergence`, `relearn`, `alternating_witness` | New conditional model. No automatic replacement of an experimental update. |

For observation-based learning use the same module import with namespace
`Foundation.Rung0.DirectedMultiAttractorLearning.Observation`. The entry
points are `online`, `consistent`, `after_switch`, `discover`,
`almost_sure_discovery` and `parity_witness`. Use `driven`, `field_on_spine`,
`gradient_split`, `ascent` and `stream_ascent_iff` for the physical bridges.

For raw binary histories use `Foundation.Rung0.DirectedMultiAttractorLearning.Formation`
in that same import. Start with `deepen_iff`, `causal`, `count_mono`,
`stabilize`, `two_laps`, `predictive_iff`, `minimal_machine`,
`return_step`, `return_balance` and `bulk_price`. Check
`indistinguishable_prefix` before using a stopping rule.

For multi-horizon valuation, budget allocation and living Bessel CLR gating
use `Foundation.Rung0.DirectedMultiAttractorLearning.Valuation` in that same
import. Start with `bank_field_on_spine`, `bank_capital_identity`,
`bank_bulk_eq_freeCapital_unit`, `split_value_identity`, `split_break_even`,
`rare_outlier_bound`, `pulse_collision_resolved`,
`horizon_hierarchy_obstruction`, `empVal_tendsto`, `almost_sure_valuation`,
`reversible_split_merge`, `gate_is_spine_clr_gradient`, `gate_dissolves`,
`gate_ignites_and_persists`, `empirical_gate_reversibility`,
`switched_stream_gate_witness`, `budget_allocation_optimal`,
`physical_budget_allocation_optimal` and `myopic_vs_horizon_witness`.

For noisy raw-stream split scoring, driven Adler phase locking on
`Spine.canonPhaseFlow`, and shared-cost `Spine.clr` competitive budget
mediation use `Foundation.Rung0.DirectedMultiAttractorLearning.Autonomy` in
that same import. Start with `consistent_clip`, `splitScore_causal`,
`raw_childCell_consistent`, `noisy_tree_consistency`,
`noisy_stream_beats_exact_depth`, `pulse_horizon_escapes_depth0_trap`,
`hidden_parity_greedy_obstruction`, `adler_on_spine`,
`adler_invariant_and_contraction`, `adler_locks`, `adler_unlocked_drift`,
`adler_unstable_equilibrium`, `clr_cos_dynamics`, `coupled_phase_clr_on_spine`,
`coupled_phase_clr_gate`, `comp_is_spine_clr`, `comp_invariant`,
`comp_frozen_and_zero_control`, `comp_winner_takes_all`,
`comp_reversible_takeover`, `comp_abundant_coexistence`,
`comp_near_tie_coexistence`, `unified_autonomous_witness` and
`comp_switched_takeover_witness`.

### Deduplication and limits

The import and declaration survey covered all 151 frozen Lean files. Detailed
extraction focused on the requested files and their dependencies. The survey
does not assert that every theorem in every earlier implementation has a
public equivalent. In particular, stack restoration, delivery receipts,
cold-page preservation, authority, code generation and binary layouts belong
to downstream integration.

The [existing affine obstruction](../Foundation/Rung0_Substrate/AnalyticalBasinMLPAndTriadEP.lean)
and [mixed derivative obstruction](../Foundation/Rung0_Substrate/NonreciprocalFlow.lean)
are used directly. The existing tangent projection enters through
[GeneralizedDirectedLoheField](../Foundation/Rung0_Substrate/GeneralizedDirectedLoheField.lean).
The triadic selector uses [SpineTriad](../Foundation/Rung0_Substrate/SpineTriad.lean).
Pacemaker cycle and homeostasis results concern clocks and ignition. ReafferentCut
concerns removing measured components. TransitiveTriadResidualAlgebra treats
currents. FoldCoreVirtualMemoryLaws and TraceManifoldTransferAndAnchorGeometry
give their own rebasing and radius results. These do not imply the visit-clock
learning estimate. The new directional proof uses no EP identity, cooling
schedule or assumed convergence of a non-equilibrium sampler.

### Scientific review

A fresh GPT-6.3 Astra reviewer examined all five modules and their claims at
`7d9fe99f2` against `473996dcf`. This was a read-only scientific review.
It found no blocking defect and raised three scope issues. The follow-up
adds the register collision above, requires evidence in `live_visit` and
clarifies the phase, clock and cost assumptions. The witness uses prefix
lengths 10 and 11, correcting the proposed example's indexing. The reviewer
did not run the kernel checks or certify integration.

For the `Valuation` and `Formation.count_mono` pass, two bounded read-only
GPT-6.3 Astra rounds audited the new proofs and claims:

- **Round 1 (`FATAL`):** Caught an unprofitable myopic winner in the initial
  budget witness (`c = 3/256 > 1/128`) and seed above the gate floor,
  missing budget feasibility `Astar.card ≤ K` on `budget_allocation_optimal`,
  missing composed/switched-stream reversibility witness, omitted
  statistical/gate caveats, out-of-domain perturbations in
  `knife_edge_boundary`, and a false nonmonotonicity claim on
  `Formation.count`. All six findings were repaired in Lean and docs
  (adding `Formation.count_mono`, `empirical_gate_reversibility`,
  `switched_stream_gate_witness`, `physical_budget_allocation_optimal`,
  admissible `knife_edge_boundary`, and the separated budget-1 reversal +
  upward ignition witness from seed `1/100`).
- **Round 2 (theorem bodies clean; 2 prose/comment findings + 2 P2 notes):**
  Independently confirmed all repaired Lean theorem bodies and witnesses,
  and flagged two prose/comment overstatements (omitting the budget
  saturation / all-profitable hypothesis `hfull` in the allocation summary,
  and stating the knife-edge ceiling caveat for all extreme corners rather
  than opposite endpoints on every positively weighted lag) plus two
  docstring/overview precision notes. All four prose/comment items were
  corrected before final build and inventory regeneration. Neither round
  replaced formal integration certification.

For the `Autonomy` pass, two bounded read-only GPT-6.3 Astra rounds audited the
new proofs and claims:

- **Round 1 (`FAIL (P1)` — 0 P0, 3 P1, 5 P2):** Independently confirmed all 23
  initial Lean theorem bodies and witness arithmetic (plus numerical replay of
  the two-phase dominance switch), and flagged three scope overclaims: `base50`
  retains deeper 3-bit correlations at depth 2 (`splitScore = 3/100`) so the
  noisy witness demonstrates a shallow depth-1 greedy stopping pattern rather
  than exact order-1 recovery; the competitive overview omitted the Bessel
  curvature margin and `compCap` seed bound (accompanied by an exact near-tie
  coexistence counterexample inside the curvature band); and the physical
  witnesses form a driven one-way phase-to-bond cascade over supplied
  observation banks rather than consuming raw-stream `splitScore`. All three P1
  findings and all five P2 notes were addressed, and the exact near-tie
  coexistence equilibrium was formalized as a 24th theorem
  (`comp_near_tie_coexistence`).
- **Round 2 (`PASS WITH REPAIRS` — 0 P0, 0 P1, 2 P2):** Independently verified
  all Round 1 repairs and the new `comp_near_tie_coexistence` proof, requesting
  two minor wording refinements (not claiming sharpness/necessity of the
  sufficient curvature bound from one counterexample, and retaining convergent
  nonnegative cosines, positive seeds, and leader profitability in the two
  competitive `NodeMeta` titles). Both wording refinements were applied before
  the final build and registry regeneration. Neither round replaced formal
  integration certification.

### Kernel checks

The initial 118 theorem names were queried individually with `#print axioms`.
The 116 using the full standard set depend only on `propext`, `Classical.choice`
and `Quot.sound`. `ContextReversal.symmetric_schedule` uses only `propext`.
`DirectedResponseGeometry.channel_union_iff` uses none. To repeat the audit,
import `Foundation` and query every declaration in the five namespaces above
in the [compiled registry](../generated/registry.yaml).

All 26 additional observation theorems were queried from the library
import. Each used only `propext`, `Classical.choice` and `Quot.sound`.
The bridge audit adds 13 strict spine laws, 2 conjunction bundles, 1
primitive mention and 10 standalone mathematical results. The compiled
registry preserves all 3,756 previous entries unchanged.

The 37 history formation theorems include `register_collision` and
the supported version of `live_visit`. A fresh `#print axioms` pass
through the aggregate import covered all 181 additions across the five
modules. Of these, 178 use the full standard set, `Formation.propagate`
uses only `propext` and `Quot.sound`, and the other two exceptions are
listed above.

The 35 additional theorems (`Formation.count_mono` plus the 34
`Valuation` theorems) were queried individually with `#print axioms`
from `import Foundation`. All 35 depend only on `propext`,
`Classical.choice` and `Quot.sound` (zero `sorry`, zero custom axioms).
`lake exe gen_views` updated the compiled registry from 3,819 to 3,854
entries (3,853 proven + 1 existing imported assumption `K_BKT`, with all
3,819 prior entries preserved verbatim, for 216 total additions across
this branch). The semantic bridge audit added 17 strict spine laws,
3 conjunction bundles, 1 primitive mention (`bank_field_value`) and
14 standalone mathematical results (0 unrooted).

The full Lake build completed. Each new module and the umbrella were checked
with warnings fatal. The separate repository-wide `lake --wfail` check failed
on pre-existing warnings. Its 228 warning headers and the ordinary build's
786 panic headers match the certified base. This branch leaves the unrelated
sources unchanged.

The 24 additional `Autonomy` theorems were checked with
`lake env lean -DwarningAsError=true`, built cleanly via `lake build Foundation`,
and queried individually with `#print axioms` from `import Foundation`. All 24
depend only on `propext`, `Classical.choice` and `Quot.sound` (zero `sorry`,
zero custom axioms, zero warnings). `lake exe gen_views` updated the compiled
registry from 3,854 to 3,878 entries (3,877 proven + 1 existing imported
assumption `K_BKT`, with all 3,854 prior entries preserved verbatim, for 240
total additions across this branch; axiom cache self-check passed; zero
cross-rung leaks; all root flags verified). The semantic bridge audit added 14
strict spine laws (3 `.spine` + 11 `.rooted`) and 10 standalone mathematical
results (0 conjunction bundles, 0 primitive-mention-only, 0 unrooted).

### Past–future Hankel realization, living arbitration and reciprocal phase–bond extensions

Two additional Rung-0 modules were added and audited on this branch prior to
formal integration review:

- **[HankelRealizationEntanglement](../Foundation/Rung0_Substrate/HankelRealizationEntanglement.lean)**
  (14 registered Rung-0 theorems: 2 `spine_law_strict` `.rooted` bridges + 12
  `.mathematics`): unifies bipartite Jordan–Wielandt `MotherPrimitive` /
  `Spine.energy` / `SpineSU2.su2Energy` specialization, `p = 1/2` self-tuning
  nematic-energy balanced realization and exact finite-rank WFA reconstruction;
  orthogonal reset obstruction, unconditional real polar factorization,
  between-mind orthogonal gauge intertwining, unconditional unitary Stinespring
  dilation of CPTP Kraus channels with Born-rule non-negativity contrasted
  against an unrestricted rank-1 linear readout; general past–future Rényi-2
  entanglement `S₂(ρ) = log PR`, `log C_p = log I_φ + p · S₂(ρ)` (for positive
  alignment), and MPS rank lower bound `1 ≤ PR ≤ rank(H_amp)` with memoryless
  purity-collapse characterization; the constructive 3-bit parity separation
  witness (including exact joint-to-conditional factorization across all 8
  triples); Schur/centralizer intertwining rigidity and universal 2-operator
  `O(r)` symmetry-breaking for all `r ≥ 2`; and single-bond living `Spine.clr`
  operator-plasticity two-path commutation contrasted with the `η = 0` frozen
  control. Audited by two read-only GPT-6.3 Astra rounds (R1: 0 P0, 3 P1
  wording/scope repairs, 5 P2 polish items; R2: **PASS**, 0 P0 / 0 P1 / 0 P2).
  All 14 theorems compiled with `-DwarningAsError=true` and depend strictly on
  `[propext, Classical.choice, Quot.sound]` (`generated/registry.yaml`:
  3,878 → 3,892 entries; +2 `spine_law_strict`, +12 `standalone_mathematics`,
  +0 `spine_conjunction_bundle`).
- **[LivingLatticeArbitrationAndReciprocalFeedback](../Foundation/Rung0_Substrate/LivingLatticeArbitrationAndReciprocalFeedback.lean)**
  (7 registered Rung-0 theorems: 3 `.mathematics` + 4 `spine_law_strict`
  `.rooted` bridges): lifts cleared-denominator prior-vs-live arbitration to
  `ℝ`, full `O(D)` (`Rᵀ R = 1`, including `det = -1`), exact Amari `e`-geodesic
  log-odds, and global quadratic-loss optimality over all `w ∈ ℝ`; wires
  normalized bond-gated arbitration (`bondGate κ k = k / (k + κ)`) to living
  `Spine.clr` habit-trap escape and reversible anti-aligned geometric
  dissolution (`θ = π`) contrasted against `η = 0`; lifts interval reciprocal
  `Spine` coherence ascent (`η ≥ 0, r ≠ 0`) with discharged positivity and
  same-state living-vs-frozen instantaneous velocity separation; closes discrete
  two-way reciprocal `Spine.canonPhaseFlow ↔ Spine.clr` locking inside the
  zero-detuning capture box with all-time (`n ≥ 2`) strict separation over both
  frozen-bond (`k → θ`) and frozen-phase (`θ → k`) controls; and generalizes
  `O(r)` two-path commutation and bond-gated arbitration to arbitrary finite
  multi-bond families `Fin E`. Audited by read-only GPT-6.3 Astra (R1: **PASS
  WITH REPAIRS**, 0 P0, 0 P1, 7 P2 wording refinements applied prior to build;
  100-digit 256-step independent trajectory check passed). All 7 theorems
  compiled with `-DwarningAsError=true` and depend strictly on
  `[propext, Classical.choice, Quot.sound]` (`generated/registry.yaml`:
  3,892 → 3,899 entries = 3,898 proven + 1 assumed `Foundation.Rung1.K_BKT`;
  +4 `spine_law_strict` to 581, +3 `standalone_mathematics` to 2,590, +0
  `spine_conjunction_bundle`; 261 total additions across this branch).

Neither read-only scientific review replaces the detached single-use integration
certification gate (`docs/REVIEW_GATE_PROTOCOL.md`).
