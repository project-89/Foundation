# Detached-checkout fixture repair — independent software PASS

Date: 2026-09-03. Packet: `OPS-DETACHED-FIXTURE-REPAIR`.
Reviewer: `fresh-fixture-referee`, separate agent context from the repair
author/builder. Verdict: **PASS, narrowly for the fixture-source repair**.
This is not integration approval, a Foundation Decision, or scientific credit.

## Exact source and archival identities

- Reviewed source: `02b13ec76e59defc138997ef04401afb9315175a`.
- Source tree: `80b7564eff54c20bff6fb7b6a632d21e685b9432`.
- Base main: `478efcfebb39fc03faae171d8f2c07e5f0e87f9b`.
- Reviewed file: `tests/test_foundationctl_integration.py`.
- Exact file blob: `ebe8ca080b574d9448b4570c1374d61bd8d36ae1`.
- Archive parent: handoff-only descendant
  `f9ef6310d4a600f9d22ad50d9d455db3d560ab14`; its test blob is identical.
- Archive branch: `codex/detached-fixture-review-archive-20260903`.

The source verdict above concerns the pinned source commit, not this later
report-only commit. The canonical software/PASS referee event binds the exact
clean committed report HEAD as its `reviewed_commit`. That archival binding
does not relabel the source candidate, certify a final rollup, or imply a gate
ran on this report commit. Event and non-rendering handoff commits follow it.

## Concrete adversarial review

The patch replaces one lifecycle setup call at line 1401 with
`checkout_fixture_branch`. The helper at lines 35–38 runs
`git checkout -B <test-local-branch> HEAD`; the added tests at lines 41–96
cover attached and genuinely detached clones. No production controller changed.

The independent reviewer executed four real-Git counterchecks in disposable
temporary repositories using the helper loaded from the exact source commit:

1. An attached source clone.
2. A genuinely detached candidate with no named source head pointing at it.
3. An attached clone already using the intended target branch name.
4. A detached clone whose pre-existing clone-local target branch points at a
   different commit.

Every case preserved the exact candidate HEAD and tree, staged and unstaged
tracked overlays, an untracked overlay, and the source repository's refs,
HEAD attachment, and clean status. A second helper invocation also preserved
those invariants. Both detached cases independently reproduced the old
`git branch -M codex/integration-a` exit 128 and the error
`cannot rename the current branch while not on any` before the repaired helper
succeeded. These were genuinely detached clones, not merely checkouts of a
named tip which clone might reattach.

An independent AST comparison removed only the added helper/test class and
reversed the single lifecycle call replacement; the resulting complete module
AST equaled the base module AST. All original lifecycle assertions and other
test behavior remain unchanged. This guards against weakening the test while
repairing its setup.

No blocking defect was found. The material boundary is that `checkout -B`
intentionally resets a disposable clone-local target to the current HEAD;
it is not a general-purpose source-branch preservation command. Source refs
remain untouched, and the actual fixture supplies the fixed test-local name.

## Developer attempts and verification boundary

The owner reports an initial combined developer run of three tests taking
32.387 seconds: the two small Git regressions passed, but the lifecycle test
refused session start because the precommit fixture overlay was dirty. That
failed setup attempt is preserved; it is not a newly established controller
defect and is not counted as a clean lifecycle PASS.

After committing the repair at the exact source above, the owner reports a
separate focused clean lifecycle run: one test, 179.479 seconds, PASS with no
test failures. This update arrived before this report was committed. It is
explicitly owner-supplied evidence, not independently executed by this referee.
The independent source verdict was reached while that run was still pending.

The reviewer did not run the expensive lifecycle test, full CI, Lean, a
nursery census, readiness, or any fused review. The independent work was the
four bounded Git counterchecks and static source comparison described above.
Creating this report is archival work, not a new review round.

## Disposition

The narrow repair is PASS. The old nursery gate remains RED and immutable;
neither this repair nor this report changes its fuse, attestation, or refusal.
Final rollup custody, exact green readiness, and any separately authorized
single-use integration gate remain distinct obligations. No adoption,
qualification, runtime result, proof claim, or scientific credit follows here.
Only this report and its canonical referee/handoff events belong to this
archive; existing reports, source, packet fields, generated projections, and
main are unchanged by the reviewer.
