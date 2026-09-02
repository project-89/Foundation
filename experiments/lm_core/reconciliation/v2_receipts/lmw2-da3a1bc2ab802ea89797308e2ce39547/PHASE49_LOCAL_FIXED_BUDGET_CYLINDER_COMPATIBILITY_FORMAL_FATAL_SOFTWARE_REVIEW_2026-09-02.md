# Phase49 local fixed-budget cylinder qualification — terminal software Review

Verdict: `FATAL`

Punches:

- `P0 DYNAMIC_META_AUDIT_ROOT_MAIN_MISSING`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260902T175516Z-fresh-lm-core-software-referee-0604e1df`

This is an independent static Review of the exact failed Candidate and its
one-run custody trail. I did not retry the command, run Lean or Lake, build the
source, alter the Candidate, publish a Decision, or mutate `main`.

## Exact target and custody

- Work: `lmw2-da3a1bc2ab802ea89797308e2ce39547`.
- WorkSpec: `cee364b1ef333b4acfb741ee879e8c1ba1f057764cc76d92e698e3cac1ab2dbb`.
  Its canonical object digest recomputes exactly. The file is mode `100644`,
  47,087 bytes / 138 LF, Git blob
  `aaaa97b598bdc6554eedc9feca0178fe7a77919d`, and raw SHA-256
  `35dac85eb7bf887bd835fb7ebc7e5a38aef766a7e22a223252d8e26e129e0f58`.
- Candidate: `e5fd9484a9584816cf0adb679fdf784f9770c6064c72defb3c2d9e92cf050ebe`.
  Its canonical object digest recomputes exactly. The file is mode `100644`,
  3,680 bytes / 69 LF, Git blob
  `2b9b656699fe00f1f67d5c8a3abcb4ff63cd9f22`, and raw SHA-256
  `7327c27fa3c75c49b4e3b174ad7596b736b6057950873101930a4a7da06c502d`.
- Author: `codex-retention-sensitivity-v12-author` /
  `20260902T172310Z-codex-retention-sensitivity-v12-author-c12abb0c`.
- Producer: `codex-retention-builder-v1-4` /
  `20260902T174022Z-codex-retention-builder-v1-4-099e24e2`.

The reviewer actor and session are distinct from both author and producer, and
the packet assigns this actor the `built_rig_referee` role. The WorkSpec permits
`software_reviewer` and requires the applicable separations. Its two dependency
Decisions are present and complete. The pre-publication software-review budget
was allowed with zero used and two remaining.

The clean Candidate authority is `main` commit
`232db51d415da8a0d86ddd29b7eb21e50efe5d20` / tree
`1e8ce5e1cd310da6cf487e920aaa66a112541a39`. Candidate commit
`81e85f3a006a0654acbbc8354f7165dce8aa723c` / tree
`576942c040899852b3e34d9857abefb7e117cb2d` has that sole parent and adds
exactly the source and focused receipt. Candidate publication
`dcb66ca71f8763d09227142629a395e60058e471` / tree
`710c943e4990d3bc30309bc62023c24ffaa0c081` has the Candidate commit as sole
parent and adds only its immutable object. Failed producer tip
`b865f0bf9de81b697f92a53f7abbb6d06b420291` / tree
`d70f6dfe2f8f64482b35cb5c2aec9c456c009b39` has the publication as sole parent
and adds only the failed handoff event. Canonical `main` remains clean at the
authority commit and tree.

## Candidate inventory and sealed failure

The Candidate inventory has exactly two rows, each independently matching its
change kind, mode, Git blob, bytes, and SHA-256:

- The added Lean source is mode `100644`, 61,845 bytes / 1,326 LF, blob
  `4a25f8912463510f612e400141dfc0b0cb77dd7b`, SHA-256
  `1f1f96e2680c94e79e708e6efd7d06e86976fc7af44ba4268a1d8a7e84364e42`.
- The added focused receipt is mode `100644`, 37,990 bytes / 61 LF, blob
  `159abab2f9d2d8925b95f896239c71142bfe510b`, SHA-256
  `1a1d6f6dda3f76a722ebd39c005d386c6fdab1e212013d0bde822af3afb3e353`.

The receipt binds the exact Work, WorkSpec, clean authority, command,
environment, and producer. Its command argv SHA-256 recomputes to
`57590ddccb71ca6d05c8e9b473c28f97c7797ad7ab49e7fbc6d5cb32a24d8f84`;
expected and actual environment both bind to
`4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`.
It records `passed=false`, `command_outcome=failed`, and exit code 1.

`researchctl status` exposes exactly one execution,
`20260902T173909Z-2ce39547-qualify-local-fixed-budg-bc2119f5`, with operational
receipt SHA-256
`0c6692dc253e1ab8719d5b041221186da20b87a4db016355b630f44bb305665a`.
Its stdout is empty. Its 732-byte stderr has SHA-256
`a7e07750bac03fe6d0b737bd607207053408fee5d8d78a5a3652cad4189da22d`
and the traceback terminates at exact concatenated runner line 122 with:

`(interpreter) unknown declaration 'main'`

The run was not timed out or signalled, and its activity and handoff cleanup
completed without lifecycle errors.

## P0 punch — `DYNAMIC_META_AUDIT_ROOT_MAIN_MISSING`

The WorkSpec's exact dynamic-audit source, SHA-256
`d662b600feb762be98360081309b16d962f53557e12d0fd655323d1f10d52819`,
opens `namespace Phase49DynamicMetaProbe`, declares `unsafe def main` inside
that namespace, and closes the namespace only after the definition. It
therefore provides `Phase49DynamicMetaProbe.main`, not the root declaration
that `lean --run` requires. The sealed interpreter error is the direct failure
of that mismatch.

The command's focused target build occurs on line 115. Its checked subprocess
returned successfully, because the runner's `run` helper raises immediately on
nonzero status and execution subsequently reached the dynamic-audit subprocess
on line 122. This supports only the narrow fact that the focused build command
returned zero in this run. Its captured output identities were never emitted.

The dynamic subprocess failed before the line-126 success sentinel and before
the line-129 result JSON. Consequently, no dynamic inventory of 153 module
constants, no classification of 128 theorem constants, no `collectAxioms`
result over that theorem set, no zero-forbidden-axiom result, and no exact
`Classical.choice` / `Quot.sound` / `propext` union result exists. The required
qualification is unsatisfied.

## Credit boundary and disposition

The Work namespace contains exactly one WorkSpec and this Candidate; the
receipt root contains exactly the one failed operational receipt. Before this
Review, `lm-work-object-check` passed structurally at `candidate_submitted`,
with clean merge state and sole blocker `missing_review:software`. That
structural pass does not reverse the sealed command failure. Strict program
checking passed with 31 claims, 20 packets, 1,776 events, 18 organs, and 535
Lean nodes.

This Candidate earns no formal qualification, dynamic-census, theorem-set,
axiom-basis, forbidden-axiom, source-activation, NodeMeta, umbrella,
integration, scientific, empirical, capability, safety, process,
projectivity, convergence, infinite-volume, thermodynamic-limit, Phase50,
Phase51, or architecture-rung credit. The source and the narrow build-return
fact remain immutable evidence, not a substitute for the missing audit.

Verdict: `FATAL`. Preserve this Candidate and failed receipt as a scar. Any
harness correction and qualification attempt requires separately governed
successor authority; this Review authorizes no retry, repair, Decision, or
integration.
