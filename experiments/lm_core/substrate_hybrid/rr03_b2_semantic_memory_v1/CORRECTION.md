# RR03-B2 sole generation-1 correction contract

Frozen before source repair. Authority: same Work
`lmw2-d6fd54fc16067c4c30576d1dd4f0e221`, CORRECTED/deny Decision
`8b111121838ac33d5e20d78ba541b24f0e31483bbede74c06d66516a9227326b`.
Generation 0 and its FATAL remain immutable: 12 semantic and 12 memory tests
passed; worker/mission ran 11 methods with three strong-control subtest errors.
The inherited 76 were not reached, not passed. Original donor is
`35289e304bf13dbb54ed42a76f3e26ce9bf391b8`. Original CONTRACT.md and author-only
engineering_manifest.json are unchanged historical inputs.

Only semantics.py, mission_bridge.py, test_worker_mission.py, README.md and this
additive note may differ. All other B2 and inherited sources stay byte-identical.

The planner must emit empty non-move targets, matching unchanged A Action and
B1 Mission's separately bound item/recipient. Do not normalize a malformed
returned action or change planner policy, evaluator grammar or transitions.

Before the first goal call, the bridge records the invocation with its unique
identity and full planned denominator, even with zero reached steps. Each
record has protocol status running/failed/complete, failure stage (goal/action/
feedback or none), and one exact Boolean feedback acknowledgement per reached
step. No-required-feedback is trivially acknowledged; required feedback is
pending until a correctly shaped observe response returns. Disabled writes may
acknowledge delivery without claiming learning. Failures preserve already
executed actions and world consequences and are re-raised, not converted to
success or retried. Physical delivery completion stays distinct from protocol
completion. Score reports protocol status alongside the existing physical
completion and planned/reached/valid/unexecuted counts.

Completed-run replay rejects any running/failed status, non-null failure stage,
missing/false/non-Boolean feedback acknowledgement, malformed action, or
unfinished required operation. It still checks the exact existing action and
sensed-feedback sequence and rejects resumed tails. A failure after terminal
delivery or the final planned nonterminal action cannot pass because the action
was valid. Invocation-start failures retain a zero-step failed record.

Replay is same-engine checking of a supplied log under trusted initial state
and expected outer invocation census. It cannot authenticate the omission of
an entire invocation or forged self-consistent logs/acknowledgements. The future
pilot needs independent expected-census/custody binding; this repair does not
pretend to implement hostile deletion detection.

Retain all existing fixtures. Add three test methods: direct planner-to-Action
ABI; first-goal and invalid-returned-action zero-step failure cases; and
terminal/final-slot feedback failures plus valid completion and acknowledgement/
status tampering. Necessary existing score assertions reflect explicit protocol
status. Expected census becomes 38 new methods plus 76 inherited = 114, in the
same eight ordered modules. Static AST/diff inspection only before qualification.

Publish exactly generation 1 of the same Work via the native WorkSpec publisher,
retaining identity, accepted dependencies, roles, environment and controls, with
the corrected exact donor and original twelve targets plus this note. One
registered qualification <=863s, 60s/worker, 16MiB/outer stream and 20GiB disk
floor, followed by the sole remaining independent SOFTWARE recheck and distinct
Decision. Generation 0 is never rerun; the explicit new-attempt flag applies
only to the correcting generation. No additional correction, new Work/budget
reset, source activation before acceptance, compiler/model/pilot/scientific run,
arm tuning or cache mutation. Original RR03-B formal/refinement and transformer
pilot obligations remain open.
