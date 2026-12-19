# Directed learning with a supplied context

Can a system change its prediction while it keeps moving? In this model it can.
Each cue activates a separate memory. A disagreement reduces the influence of
the old answer. Motion rotates the remaining error while feedback shrinks it.
The memories can trade answers after a rule change without starting over.

The learner receives the correct long-run balance of the two outcomes each
time it visits a context. Finding that balance from individual events and
discovering which memories to use are open questions.

## Technical details and receipts

**PROVEN (Lean 4)** under the hypotheses below. This is a local mathematical
handoff. No execution, release or capability credit follows.

### Exact model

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

The next test is to replace population feedback with observed transitions
and bound the tracking error under finite windows and changing context labels.

### Kernel checks

All 118 new theorem names were queried individually with `#print axioms`.
The 116 using the full standard set depend only on `propext`, `Classical.choice`
and `Quot.sound`. `ContextReversal.symmetric_schedule` uses only `propext`.
`DirectedResponseGeometry.channel_union_iff` uses none. To repeat the audit,
import `Foundation` and query every declaration in the five namespaces above
in the [compiled registry](../generated/registry.yaml).

The full Lake build completed. Each new module and the umbrella were checked
with warnings fatal. The separate repository-wide `lake --wfail` check failed
on pre-existing warnings. Its 228 warning headers and the ordinary build's
786 panic headers match the certified base. This branch leaves the unrelated
sources unchanged.
