# Living Mind V3 architecture declaration referee — 2026-07-11

**Scientific declaration candidate core:** `c62bb4611f9c0b0e7fb88a49ab8d9b87352a0460`

**Durable review binding:** `d26b2ba0253a99cdffeecb664152bfd1cac9d8e1`

**Verdict:** **PASS — internal declaration consistency only.**

The control-plane review command requires the exact current HEAD. I therefore
bound this durable review to clean HEAD `d26b2ba`, after confirming that the
declaration-bearing files are byte-unchanged from candidate core `c62bb46`:
`foundationctl`, `program/architecture/living_mind.json`,
`program/schema/architecture.schema.json`, and
`tests/test_foundationctl.py` have no diff. The intervening commits add two
handoff events, update their generated event counts, and repair an unrelated
coordination integration fixture in `tests/test_foundationctl_integration.py`.

The declaration is internally closed in the narrow sense reviewed here:

- All 54 current experiment rungs are `open`, `synthesis_only`, and carry no
  closure receipts. The complete rung registry matches the reviewed seal
  `da44b8edd3aae55a05572dda5f117c8eb6e0e64eb18443b82894c8c2caef86b1`.
- The preregistered terminal-closure table is deliberately empty. Therefore no
  current rung may become `complete`, `void`, or `referee_blocked`; a future
  terminal declaration first requires a code-reviewed contract binding its
  exact non-synthesis packet/work kind, predicate hash, claim evidence or
  formalization, artifact kind, Git blob/event, and verification command.
  Unrelated Lean files, `STATE.md`, and synthesis-packet labels cannot close a
  rung.
- The autonomous nonlinguistic profile producer-closes every required active
  input. `LANGUAGE`, `EAR.teacher_geometry`, `MOUTH.language_render`,
  `LEARNING.task_nudge`, EX-TEACHER, EX-NUDGE, and EX-ARCHIVE-DATA are explicitly
  disabled. Removing the task-nudge port disablement makes it live and orphaned,
  and the mutation gate rejects it.
- `PI.validated_workload` is classified as language-bearing.
- Every exogenous record declares `counts_as_autonomy_evidence: false`; allowed
  operational exogenous inputs cannot be credited as autonomy evidence.
- The selected Agency-to-Mouth decision is a tagged
  Listen/Think/Replay/Learn/Speak/Act union, and `Act` carries `action_id` plus a
  typed action payload through the sole world-action route.

Validation on the bound clean HEAD:

- `./foundationctl check --strict` — PASS: 26 claims, 9 packets, 34 events,
  18 organs, and 166 Lean nodes.
- `python3 -m unittest -v tests.test_foundationctl.ProgramValidationTests.test_architecture_referee_mutations_fail_closed`
  — PASS.

This PASS certifies only that the declared architecture is typed,
producer-closed under its stated ablation, dependency-consistent, sealed against
unreviewed rung relabeling, and mutation-resistant on the tested declaration
surfaces. It establishes **no scientific capability**: no learner, agency,
autonomy, language, continual operation, deployment, thermodynamic advantage,
resource advantage, or substrate-transfer claim is promoted. `LM-ARCH-V3` must
remain `scout`; each first rung closure requires its own dedicated preregistered
non-synthesis packet and evidence lifecycle.
