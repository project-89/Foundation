# SH-06 executable controller and measurement port

2026-09-10. Continuation authorized by the user; a distinct next source slice,
not a retry of the closed executable-kernel attempt. Starting HEAD is
`f325d567340fe7c75373e6d18f262ca0d018ceff`. SH-06 remains incomplete.

## Exact object and obligations

Owner: `Foundation/Rung0_Substrate/ExecutableAssociationController.lean`,
namespace `Foundation.Rung0.ExecutableAssociationController`. Import the closed
executable kernel and the existing SH05 `ContinualAssociationControls`.
No inherited source, registry, umbrella, native Work or scientific status edits.

1. Define a finite measured sine port: `Fin 131073` encodes signed integers
   -65536 through 65536, divided by 65536. Decode with STRICT signed thresholds
   -16384 and +16384, abstaining between and at thresholds. For every SH05 cue
   with phase noise at most 1/16, DERIVE agreement with its physical sensor from
   absolute sine-measurement error at most 1/16. Do not assume decoded equality.
   This is an external measurement-error premise, not a certified Float.sin or
   physical sensor implementation. No class label enters the executable query.
2. Execute the sampled read through the previous kernel's actual six-word
   prediction and alignment; prove its equality to SH05's physical read on the
   stated measured/noisy port. Preserve cue polarity and untouched memory.
3. Implement safe executable copies of the EXACT SH05 grant, writeTick and
   writeSeries semantics (same Control fields, eight-write permission, cell-0
   revision, proposal saturation). Prove universal equality for tick and series,
   and measured-port grant refinement. Transfer all-path Initial preservation,
   protected cell-1 preservation, and permission consumption after eight writes.
4. Supply a sequential controller interface: query computes and latches its OWN
   prediction and decoded port; it takes no supplied prediction/outcome/target.
   Queries while a prediction is pending or revision permission is active are
   refused without changing the state. A later observe operation takes only an
   observed Boolean, consumes the pending record, and grants on mismatch at
   cell 0. An observe without a pending prediction is a no-op. Tick uses only
   current controller memory/control and the raw tape. Prove query memory
   preservation, exact own-prediction latch, refusal, one-observation consumption,
   repeated-observation no-op, and tick preservation. This is a pure sequential
   API contract, NOT unforgeable constructors, linear capabilities, OS replay
   protection, trusted sensor provenance or concurrency isolation.
5. Implement the SAME SH05 34-bit wire, with high cell-0 offset coordinate in
   base 131072 and low cell-1 offset coordinate. Use bounded logical integers,
   reject unused coordinate codes, prove universal encode/decode refinement and
   current-state restart. Restart clears pending prediction/control. Not byte
   layout, filesystem atomicity, live heap accounting or physical phase reset.

All computational definitions must be safe executable Lean, with no sorry,
new axiom, noncomputable implementation, native_decide, unsafe, extern or
implemented_by shortcut. Real-valued measurement definitions may be
noncomputable specification only, never part of executable operations.

## Frozen diagnostics and authoring budget

Before source editing, freeze check.py, axiom_audit.lean and diagnostics.lean
and obtain independent contract review (one attack plus one corrected recheck).
Use the previous bounded driver with a new owner and a symlink-only overlay
of the closed first slice's cache. Verify that inherited kernel olean against
its closed receipt hash. Inherited main/package caches remain trusted build
inputs; this is not a fresh rebuild or release certificate.

One attempt, at most 16 compiler/diagnostic/audit calls, 300 seconds per call,
3600 seconds elapsed total; 20 GiB free floor and 100 MiB new-artifact ceiling.
One Lean process at a time, no downloads or copied dependency caches. Preserve
every failure and source snapshot; do not change the frozen instrument to pass.
Audit all declarations owned by the new module, definitions included, against
only propext, Classical.choice and Quot.sound. Independent exact-source review
after passing checks; at most one attack and one corrected recheck.

Fixed diagnostics must execute threshold boundaries, measured cell-0/cell-1
reads and abstention, own-prediction latch and busy refusal, matched/absent/
other-port no-permission, mismatch permission, observation consumption, a full
two-branch accepted tick, eight-write exhaustion and protected cell, and exact
wire order/endpoints/rejections/current-memory restart. They must directly call
the previous kernel's predict and finite run (including a nonempty run), closing
the earlier diagnostic coverage omission without editing its frozen evidence.
Vectors are deterministic instrument checks, NOT a scientific cohort or PRNG
law. No performance/generalization/oscillator-advantage inference is licensed.

## Remaining hybrid boundary

This source candidate does not integrate main or close SH-06. The actual frozen
transformer checkpoint/tokenizer/adapter, model isolation, bounded heap and
latency, byte/process protocol, randomized controls and scientific experiment
remain open. Native predecessor acceptance and reviewed registration must be
resolved before scientific execution; formal source success does not invent
those Decisions. No model downloaded, benchmark launched or spending authorized
by this contract. No online transformer updates is not no substrate learning.
