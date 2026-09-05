# Authorized main-history recovery — 2026-09-05

The user explicitly approved preserving the entire incident, validating a
recovery descendant of `d85814f6`, and one guarded non-fast-forward replacement
of canonical main from `6ca08cb2`. This is history recovery, not scientific
approval, a relaxed validator, or permission to discard concurrent work.

## Exact custody

- Expected old main: `6ca08cb2970cb1a606e1e9b1389ea058ba4cbbba`.
- Permanent annotated incident tag: `incident/cue-v14-main-history-20260905`,
  targeting that exact old main. Never merge its invalid ancestry back.
- Recovery base: `d85814f6fd8ff2324f1da9500a1d15261750db1a`.
- Recovery base tree: `5ec44ed8175c3f1f47ec308c61c284ae6eb099b2`.
- Base preserves original concurrent main `40693dbb` and cue registration
  `0f02b971` with their native immutable-object introductions.

The coordinator mistakenly reverted an integration merge to close an underscoped
lease and then reapplied it. Although bytes were restored, commit `a9e3edae`
deleted an immutable IL01 WorkSpec. Full-history validation correctly refuses
all descendants. The independent recovery assessment confirmed that ordinary
forward commits cannot repair this predicate. Source and result bytes are intact.
Strict program validation alone did not detect this causal-history error.

No invalid-ancestry handoffs are transplanted. Their exact history remains at
the permanent incident tag. This fresh document records the cause and recovery
authorization in the lawful lineage. The detailed earlier incident is retained
on preparation branch `codex/nursery-cue-v13-launch-prep-20260904` at `68e5cd1f`.

## Recovery requirements

1. Preserve the incident tag and all unrelated work; never force-push a remote.
2. Verify immutable-object introductions and causal/dependency closures, strict
   program state, and generated currentness on the exact recovery descendant.
3. Independently inspect the frozen recovery tip and its difference from both
   the recovery base and archived old main.
4. Require clean canonical main at the exact authorized old SHA and no conflicting
   sessions immediately before replacement. If it moved, refuse and reassess.
5. Detach the clean canonical worktree, replace `refs/heads/main` using Git's
   expected-old-value guard, then reattach main. Retain a recovery receipt.
6. Verify main projection after placement before registering or executing work.

No scientific source, metric, threshold, seed, result, authority implementation,
schema, packet or activation certificate is changed by recovery. No scientific
cohort has been consumed. The separate two-file publisher status repair at donor
`3af0b45b` still requires its engineering qualification, independent Review and
Decision before the scientific successor may proceed.
