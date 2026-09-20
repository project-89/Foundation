# B13 initial formal review — FATAL

## Verdict and custody

FATAL for Candidate `561a29a3c38cb6edb5f8235cf2c4a21eefccb9f0004071f2294180658e24cb2d`: the sole initial focused formal command exited 1 with unresolved proof goals and disallowed `sorryAx` dependencies. No formal qualification, experiment permission, or milestone credit follows. This is a compiler-proof failure, not evidence that the statements are mathematically false. No reviewer compiler, test, sampler, evaluation, solver or retry was run.

Work `lmw2-e7f14aea38456499f2619f8df8e4fa0f`, Spec `6b8c07e1e6e509ddb37f8a767f973952b73dd648893fa3317fdffbcf87531f8a`, authority `085a6d6351b7e984812328c79c84cc29ec93b645`, Candidate commit `6d0e87fbbce9581b2d4b6bbd2d622bf15bd454f5`, closed producer `123407e6ed70113898af8c8e757488740d263c1e`. Reviewer first fast-forwarded a clean checkout to that closed tip, then acquired both receipt and exact native Review scopes under session `20260920T221418Z-fresh-lm-core-software-referee-c9d4fb07`. This initial formal attack is distinct from completed source qualification and its preserved single source correction.

## Independently verified saved evidence

Run `20260920T221044Z-f8e4fa0f-check-rr03-b13-projected-6ab1ee77` preserves all 192 source pins (manifest SHA `718ff1ddf83c3ce3664115798c70e302fcaca98288a5f848bb21e57205f5c841`). The source remains 7115 bytes/SHA `60aee29829d7eaf554353895caede8e2b6861bbb7ec59e537dd973bd780c090d`; the registered reversible stdin identity is 10217 bytes/SHA `ed1312b112a7eae87e0e6f38147594772a484c91205328ce8d5bcdfb7f06ba0c`. Independently read source and real compiler streams contain all 35 declaration markers in exact source order and exactly 24 owned axiom reports in theorem order. Marker presence means reached, not proved.

Raw stdout is 10649 bytes/SHA `92a172ea78670e06a77c4241ab58e1a0163c4344aed499f93f75453924f42ad5`; raw stderr is 2487 bytes/SHA `c89d00b4f2a58ec1a0c57e41c7be21a65f10e02a2a3489c727b124a7debca94f`. Byte-identical copies are preserved alongside this report as `INITIAL_FORMAL_stdout.txt` and `INITIAL_FORMAL_stderr.txt`. The 2632-byte focused receipt SHA is `d4851f6358828fdb3132c9e2cdbd7729d503aa56d9df91e58b74a66de441014c`; raw native receipt is 5624 bytes/SHA `442653fa328e42b5bc6dd4033ebb4dacd0947ae88a2ac9d644aa416bad67c9f3`. Candidate inventory, receipt and stream digests agree.

Native wall time was 134.52793 seconds; internal supervised work 45.346970999846235 seconds. Native peak RSS 5603098624 bytes and cooperative internal peak 6327599104 bytes use different measurement scopes; neither is a resource failure. The authenticated inherited COW Mathlib cache reports 8113 artifacts and no-build preflight success. Compiler exit 1 was followed by reaped leader plus two separated empty group censuses; no termination signal or cleanup/lifecycle error occurred. The internal final record is `completed:false`, phase `owned_lean_audit`. The actual environment matches expected SHA `4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`.

## Fatal findings

1. `dot_update`: after unfolding, the emitted goal still contains `dot w c` on one side and its finite sum on the other. The proof script did not close the identity. This infects its downstream certificate consumers.
2. `two_state_bound`: four failed `linarith` cases retain unevaluated vector application at explicit `Fin` constructors. Arithmetic tactics cannot discharge the intended concrete coordinate inequalities until these terms are reduced.
3. `two_state_revision`: both coordinate goals likewise retain vector applications; `ring` does not close the resulting goals. There are six compiler error records across these three source declarations.
4. Exactly ten reports contain `sorryAx`: `dot_update`, `certified_target`, `certified_retention`, `strict_progress`, `truth_preserved`, `latest_truth_step`, `acquired_true`, `acquired_false`, `two_state_bound`, `two_state_revision`. These are failed elaboration placeholders and cascading dependencies, despite no authored `sorry` escape. The other fourteen allowed-axiom reports cannot qualify the frozen complete 24-theorem audit. The runtime correctly rejects on nonzero compiler exit before emitting an accepted owned-axiom summary.

## Static claim boundaries retained

The target/protection certificate-consumer statements are substantive conditional affine identities, not an existence proof for the actual Gram-Schmidt direction or whole Python refinement. Runtime separately checks actual target/protected dots. `latest_truth_step` assumes previously known protected readouts match truth; it proves one admitted step, not invariance through rejected revisions. A refused changed label can invalidate that premise. Preserving an old wrong readout does not repair it.

`gain_bound` bounds the scalar error/energy coefficient, not a complete coordinate or norm bound. Triangle headroom is sufficient, nonnecessary and conditional; actual coordinate bounds are separately checked and cancellation may make triangle premises false. Vec2 all-shared nonorthogonal witnesses do not establish the unscreened 16D SHA-family geometry, eight-key capacity or finite resource budgets. Expiry arithmetic is not whole-memory transition correctness. There is no Gibbs, EP, SH06, sampler, transformer or physical oscillator result.

The audit parser demands exactly one allowed-axiom result for each owned theorem but does not itself validate all emitted marker coverage or reject every unrelated stdout line. This saved-only review independently checked exact marker and theorem order against pinned source. No generic untrusted-output parser security claim is made. Resource observations concern cooperative process groups, not hostile containment.

## Disposition

Reject this Candidate's formal qualification and preserve the complete failure. A tightly scoped proof-only correction with unchanged definitions, hypotheses and theorem statements appears plausible; that is not a proof of repair and this Review does not authorize execution. The distinct adjudicator must decide whether to use the contract's sole corrected formal recheck and its remaining aggregate 900-second budget. No evaluation may proceed on this failed formal Candidate.
