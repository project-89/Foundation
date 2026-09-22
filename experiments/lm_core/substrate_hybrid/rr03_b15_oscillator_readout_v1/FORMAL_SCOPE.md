# B15 focused real bridge

After accepted qualification Decision7a90b242, before any Lean invocation.
Exactly 18 owned theorems in PhaseReadoutBridge.lean: nonnegative rails and
signed difference; two cue sine identities; per-coordinate and summed clamped
drift; unit cue magnitude and bounded16-coordinate score; principal arctan
branch, positive cosine, zero drift, inverse decoder; actual real derivative
and its negative equilibrium value; generic and concrete error composition;
positive and negative bit preservation.

The model is one free output against frozen ideal real cue rails and a zero
anchor. Three output bits use this same scalar result separately. The real
equilibrium is never supplied to the runtime. Negative linearization is a
local derivative condition, not a global nonlinear/finite-step stability proof.
No Euler convergence, f32 wrapping/trigonometric-library refinement, automatic
numerical accuracy, hardware, plasticity or transformer theorem is asserted.

The error composition consumes TWO explicit runtime/learner premises: exact
learned score is within1/4 of the requested signed bit and measured phase
readout differs from that exact score by at most1/64. Their sum17/64 remains
below the distance to the1/2 decision boundary. Qualification supplies only
16 planted numerical banks; the future full learned-state toy must establish
its own complete corpus premises/outcomes. No expired or refused association
inherits a premise, and no unknown input acquires an answer from this theorem.

One Mathlib-only, no-build focused compilation; complete owned axiom inventory
and reversible declaration markers; only propext/Classical.choice/Quot.sound.
No registry/NodeMeta edit or formal-credit promotion. Native900s/internal870s
initial, total900s across at most one explicitly adjudicated correction; Lean
memory16384MiB/one thread, cooperative24GiB RSS,5GiB free,16MiB streams.
No standalone compiler probes, cache rebuild/download, fullCI, fixture rerun,
owner evaluation or learned-state query. Preserve failure and no automatic retry.
