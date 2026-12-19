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
the same next answer when their later futures differ. Looking beyond a
single next step then lets the learner price a candidate split by its
future usefulness: below a price-dependent encounter floor rare noise
cannot pay for a permanent split at centered quadratic capital, delayed
distinctions that look identical today can justify keeping two memories
apart when a differing future lag carries positive weight, and a living
Bessel CLR gate bond driven by the empirical surplus can ignite above
cost, dissolve below cost, and cross back in either direction after a
rule change without a reset. The open challenge is having the physical
oscillators discover candidate histories, acquire phase locking, and
reallocate memory autonomously without a supplied search, cue list, or
comparator.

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

**Open.** Unsupervised noisy history discovery without supplied cue pairs,
autonomous oscillator-driven history search, phase-gap acquisition, and
competitive multi-gate budget reallocation, adaptive closed-loop sampling
under non-i.i.d. exploration, and pricing rare catastrophic events beyond
unweighted quadratic capital remain open.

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
