# Directed learning from observations and predictive grouping

Can a system change its prediction while it keeps moving? In this model it can.
Each cue activates a separate memory. A disagreement reduces the influence of
the old answer. Motion rotates the remaining error while feedback shrinks it.
The memories can trade answers after a rule change without starting over.

We first gave the learner the correct odds. We then removed that help.
With repeated observations it can discover which visible cues predict the
same outcome when the cues fall into two groups with different odds.
The next question is what happens when those odds coincide.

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
from other phase gaps. The updated signed component has an exact decayed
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

**Remaining frontier.** Can a learner find the visible cues and the number
of groups for itself, or use past events to distinguish histories with the
same one-step prediction? Identical observations cannot force incompatible
answers from a deterministic decoder (`aliased`). A useful next test is
whether a longer history separates such cases.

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

The full Lake build completed. Each new module and the umbrella were checked
with warnings fatal. The separate repository-wide `lake --wfail` check failed
on pre-existing warnings. Its 228 warning headers and the ordinary build's
786 panic headers match the certified base. This branch leaves the unrelated
sources unchanged.
