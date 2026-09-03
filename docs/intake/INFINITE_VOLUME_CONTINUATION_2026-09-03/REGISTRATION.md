# IV-03 intake registration

The crosswalk and next-step scope are preserved on branch
`codex/infinite-volume-roadmap-crosswalk-20260903`. This is planning delivery,
**not adoption into main, executable Work registration, or a formal result**.

## Exact registration

- Immutable intake: [RSCH-cedfb96f93d96f6f09d6](../../../program/research_backlog/RSCH-cedfb96f93d96f6f09d6.json).
- Content digest: `cedfb96f93d96f6f09d6fa74b821872d528b0b5bf119c47e5c9ef4c629bcaa00`.
- Submitted at `2026-09-03T02:33:59.578685Z` by `foundation-intake-author`,
  provider `openai`.
- Source commit: `f874148fc1249b81ba4ab27d8596347182c6bd94`.
- Source tree: `2ee60e402c4e91bc73d430b1f06ab14cf5ed3913`.
- Status: `queued_for_scoping`; execution and credit are false. The unified
  intake projection also explicitly reports `action_authorized=false`.

The source commit contains all four planning files. The native record was
created once with `researchctl intake add` from that commit. A preceding
dry-run preview was not used as the registration identity. Suggested write
scope contains only the proposed new Lean carrier; it grants no path authority.

## Validation and bounded review

- `researchctl intake check --json`: valid, 59 projected entries, snapshot
  `c7dd257dbae5049f7a8574113e46ad895aa2f7d10e693aa308d9dcda99b50568`.
- Native registration content matches the source proposal after canonical
  array ordering; its submitted commit/tree match the committed source.
- Exactly one matching unified intake row has all three authority/credit
  flags false.
- Crosswalk criteria match the original roadmap verbatim. The six exact
  WorkSpec/Decision bindings and their dispositions were checked against
  the anchored records; all suggested read paths exist.
- All three historical intake file hashes match the crosswalk. Lean sources,
  old Work objects, packets, claims, experiments, and generated files remain
  unchanged from the `ec48c72d` baseline.
- Pre-handoff `foundationctl check --strict`: PASS, 31 claims, 20 packets,
  1786 events, 18 organs, 535 Lean nodes. `git diff --check`: PASS.

A separate read-only planning reviewer found no concrete blocking defect in
the crosswalk and scope. Its strongest attacks were the halo-endpoint leak
when `B=r` and the unchanged gate's acceptance of an already-aligned ambient
outside-core write. The proposal requires `B<r`, active source nonalignment,
and explicit controls testing removal of each premise. The reviewer also
checked selector derivation and the pointwise/aggregate and ambient/reachable
claim boundaries. This is a **planning sanity review**, not a canonical
software Review, Decision, proof check, or independent scientific replication.

## Handoff boundary

The next action is ordinary review/adoption of this planning branch, followed
by separate IV-03 scoping with a formal hypothesis, exact new-source path
authority, WorkSpec, bounded command, and appropriate review. Any required
generated-view settlement belongs at the shared integration boundary.

No Phase49 retry, Lean build, proof search, qualification, certification,
registry promotion, main update, or governance-optimization activation ran
for this planning task. The original infinite-volume milestone remains open.
