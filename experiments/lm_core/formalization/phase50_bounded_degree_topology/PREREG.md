# Phase50: bounded-degree local learning gadgets

Frozen before new proof search, 2026-09-03. Proposed obligations are unproved
until checked. This is the original Phase50 of
RSCH-da622ed4f0e74fd717e3, not an IV-label alias.

## User direction and preserved work

The user explicitly redirected work to the proper next roadmap phase.
Base: ffdd29a2ef1b34f73f7d89c7fba7dd7c93cd2493.
Canonical main at preparation: f03e55a0035417b8f494d92c26c2c7d5e2372e9b.
The IV04/IV05 source and evidence remain preserved in ancestry. Their shared
gate was interrupted in unconsumed preflight, with no fuse, suite, attestation,
cutover or qualification. Do not relaunch that support-only gate or qualifier.
Do not rerun Phase49 V2, IV03, or the separate governance-fixture experiment.
This new Work is source authoring, not a fabricated canonical Candidate.

## Structural scope and actual dynamics

Abstract a finite sequence of simple reciprocal q-edge masks on Fin n, q >= 3.
Each mask has q distinct undirected off-diagonal edges; consecutive masks
intersect in exactly one edge and nonconsecutive masks are disjoint.
State an explicit finite graph-degree bound D and local support bound
(either separate S or a derived bound <= 2q). Degree alone is not a support
bound. Each local support has an exhibited bipartition so the quarter-grid
zero-cosine alignment set is nonempty. Empty task/budget boundaries are explicit.

These are sufficient, load-bearing structural hypotheses, not a claim of
logically necessary-and-sufficient minimality for all bounded-degree graphs.
Do not assume Gram values, selector order, replay closure, Good invariance,
scheduled-next equality, or completion as fields of the interface. Derive them
from edge incidence, first-owner initialization and the existing scalar CLR
calibration a=2, b, d=b-a>0, radius=2b/d. Existing source remains unchanged.

Set prospective task parity signs, base values a/b, local cosine levels 1/0,
and target scalar T_k=q(a+b)+(q+2)sign(k)d. Derive gain 1/[2(q+1)],
hot threshold (2q+1)d and Gram coefficients 2q/2/0. No parameter search.
Expected residual classes are active 2(q+1)d, untouched 2qd, most recently
completed 2d and earlier completed 4d in magnitude, with signed formulas
proved and strict terminal retention. The q=4 instance is gain1/10,
threshold9d and seed/tail10d/8d; old star constants are not transplanted.

Actual actuator: fold the existing selectedReciprocalCLREuler over every
selected mask edge using the observed proposed phase, eta=step=1 and the
unchanged scalar CLR radius. Prove the whole-field displacement and preservation
of all other entries; a replacement-by-scheduled-field definition is forbidden.
The comparison schedule may be defined independently, but equality to actual
execution must be a theorem conclusion. Initial physical edges are positive.
The gain is a represented update identity, not an extra actuator input.

Instantiate the unchanged generic FiniteRecordBudgetAdaptiveProcess.Law.
Decoder replays recorded actual CLR writes. Policy computes the fail-closed
unique-hot residual selector from that decoded field. The admissibility gate
requires that selection, observed selected-edge cosine levels, and a genuine
one-site cyclic nearest-neighbor proposal. Rates are the existing sparse
Kuramoto thermal rates evaluated on the decoded pre-field. No rates, policy,
gate or actuator may consult a canonical source/destination configuration
table, a future scheduled state, history-stage oracle or proof witness phases.
The prospective target scalars remain explicit co-calibrated task data; this
does not establish arbitrary-target learning.

Derive adapted replay, active current-task nonalignment and their sharp-good
closure along supported policy-driven finite paths from suitable nonaligned
roots. Derive selected-gadget ownership: accepted writes change its profile,
and unmarked supported transitions preserve exact raw history and selected profile.
The named supported sharp-good closure must apply to positive actual policyRow
kernel atoms, deriving the move/self/terminal alternatives from physical rates;
finite supported path closure is a corollary, not a substitute for that binding.
Here marked means a change in the current gadget's phase profile, NOT merely
an accepted learning record. Inside-gadget moves that fail the gate can change
phase without appending a record. An outside-support proposal is unmarked.

## Genuine non-star instantiation

Use six sites 0..5 in columns (0,1),(2,3),(4,5) and two full squares:
M0={01,02,23,13}; M1={23,24,45,35}.
Prove seven distinct physical edges, maximum degree3, each mask a four-cycle
(not a star), exact one-edge overlap, and bipartiteness. Every physical edge
belongs to a mask, initially has positive coupling, and receives a nonzero
actual CLR update when its mask fires. Cycle-closing edges are not inert padding.

At budget2 prove the two supported accepted moves on quarter-turn phase letters:
[1,0,0,0,0,1] -- (0,false) --> [0,0,0,0,0,1]
               -- (2,true) --> [0,0,1,0,0,1].
Prove exact decoder/history counts0,1,2, intermediate active nonalignment,
terminal final state, selector0 -> 1 -> none and residual trace
(10d,-8d) -> (2d,-10d) -> (4d,-2d).
Prove strictly positive actual normalized joint-kernel atoms AND the actual
two-step cylinder/product probability, not just positive proposal rates.
Witness phase words appear only in definitions/theorems about witnesses, not
the law. No almost-sure absorption or completion-time theorem is required.

## Mandatory controls

1. Shared-rung omission at the first write gives residuals (4d,-8d); with9d
   threshold no task is hot, so propagation halts.
2. Omit a private cycle-closing edge from the first write: the actual field
   differs from the full-mask displacement. Do NOT require or claim that this
   necessarily halts routing. This is the nondecorative-cycle control.
3. Frozen actuator: even accepted bookkeeping cannot change decoded coupling;
   it cannot reproduce the nonzero actual full-mask write.
4. Off-policy and unsupported multi-site proposals do not append accepted
   writes; self proposals preserve the exact state. Give a supported off-policy
   example and a genuinely unsupported example, not merely impossible premises.
5. Budget0 stops despite a present selector; budget2 stops after the second write.
6. At an already-aligned ambient source, a genuine outside-current-support move
   is accepted by the same local gate. This is the load-bearing counterexample
   to dropping active nonalignment, not a reachable sharp-good counterexample.
7. A global nonzero phase shift of an accepted witness pair is also accepted
   and is a distinct pair. This demonstrates that the gate accepts an alignment
   set, not a distinguished destination.
8. A triangle cannot realize cosine0 on all three edges on the quarter grid:
   an excluded odd-cycle control for the bipartite sufficient hypothesis.

## Source inventory, audit, budget and integration boundary

New source carriers only:
- Foundation/Rung0_Substrate/BoundedDegreeLearningGadgets.lean
- Foundation/Rung0_Substrate/BoundedDegreeLearningGadgetCascade.lean
- Foundation/Rung0_Substrate/BoundedDegreeLearningGadgetProcess.lean
- Foundation/Rung0_Substrate/TwoSquareLocalLearning.lean

All required theorem names and owner modules are frozen in axiom_audit.lean.
Helpers may be added within these modules; frozen obligations may not be
weakened, renamed away or dropped. One mathematical capstone theorem combines
the generic construction and this fully active non-star realization. Exactly
one NodeMeta for that capstone, rung0/kind proven, is allowed in the last
module. Add exactly its import to Foundation.lean. No other old proof source,
law, task, scalar calibration or infrastructure changes are authorized.
Generated formal registry output is produced natively only after compilation
and independent acceptance; it is not a manually authored proof claim.

One source-authoring session, maximum180 wall-clock minutes from its first
source-authoring action and maximum70 focused Lean invocations total. Each
Lake build or Lean audit is one invocation; record numbered commands, timestamps,
outputs and every failure. No hidden compiler runs, unregistered alternate
runner, silent goal weakening, target tuning, fresh retry or budget reset.
A final successful combined build-plus-audit must be inside this budget.
Stop source authoring at either bound and report every unmet obligation.

The frozen combined check builds these four modules and runs the named
all-owned-declaration axiom audit. The audit requires exact owner/theorem names,
rejects any new axiom declaration and any transitive axiom outside
propext/Classical.choice/Quot.sound. No sorry/admit, unsafe proof escape or new
axioms. Audit loader execution uses the ordinary local toolchain/cache trust
boundary, not hermetic reconstruction or byte-level olean attestation.

One independent pre-proof contract/instrument attack, then exact-source review
(one attack and at most one corrected recheck) before source adoption.
One eventual shared source-adoption gate may carry held support ancestry plus
this actual Phase50 result; never spend another gate solely for the detour.
Only after main adoption may a separately registered exact-source qualifier
run once, with an independent software Review and distinct Decision. Authoring
Work is then operationally withdrawn; do not dispatch it as qualification.
No automatic authority/claim/rung transition follows from green checks.

## Claim ceiling and failure semantics

This is a finite structural generalization with one genuine non-star instance.
It is not every bounded-degree graph, every local gadget or arbitrary targets;
not a proof of logical minimality of the sufficient hypotheses; not a new
a.s.-absorption or uniform-time theorem, strong Markov package, local-clock/Harris
construction, infinite-volume process or convergence, continuous oscillator
realization, energetic/device/runtime claim, capability, architecture,
integration or rung credit. Original Phase51 remains open. A premise-satisfying
counterexample refutes the corresponding statement; an unproved obligation,
kernel/elaboration failure, unmet control or budget exhaustion fails this
attempt, not the mathematics. Preserve the useful failed pieces without
renaming them a completed phase.
