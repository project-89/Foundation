# Foundation control plane candidate-integrity QA — 2026-07-11

**Reviewed commit:** `d6919be7573cacddcb43bb2a9a301efb47d4b29a`  
**Scope:** local repository lifecycle correctness only  
**Disposition:** **FATAL** — retain `OPS-CONTROL-PLANE` at `building`.

The exact commit was clean and passed strict validation, deterministic views,
16 Python tests, and the full Lean/certificate gate. The second-round repairs
were real: latest-review dominance, stale-review rejection, lease diffing,
legacy allowlists, typed prerequisites, stage artifact minimums, append-only
events, and transition-result validation all worked on their registered cases.

Fresh source review and harmless temporary-clone checks nevertheless found four
remaining candidate-identity defects:

1. **Timestamp-shaped session escape.** Event validation required a session
   only when a non-legacy event's self-reported `at` was after the old cutover.
   A new event could therefore backdate `at`, omit `session`, and pass while not
   claiming `legacy_import`.
2. **Dirty candidate review.** `record-referee` required
   `reviewed_commit == HEAD`, but a referee could make additional uncommitted
   changes inside its lease. The review would then name HEAD while the worktree
   candidate actually contained different bytes.
3. **Artifact commit self-assertion.** Frozen/verified metadata checked current
   worktree bytes and existence of the named commit, but did not prove the
   artifact path at that commit contained those same bytes. An agent could hash
   dirty bytes while naming an older commit. Artifact recording had the same
   weakness.
4. **Validate after first write.** `transition` wrote the event and packet, then
   ran strict validation and rolled back on an ordinary error. An interruption
   during that interval could persist an invalid partial transition. Artifact
   stage gates also matched broad statuses/kinds, allowing an unrelated verified
   file to satisfy a lifecycle gate.

The repair criteria are:

- every non-legacy event requires a bound session regardless of its timestamp;
- a referee candidate is clean except for the report and its own event files;
- committed Foundation artifacts are regular files whose worktree bytes,
  SHA-256, byte count, and exact Git blob at the named commit all agree;
- lifecycle artifacts carry explicit gate roles and the review receipt set is
  exactly equal to the gate's required set;
- punch closure receipts have artifact kind `punch-closure`;
- transition packet+event overrides validate entirely in memory before either
  durable file is written; an interrupted valid write must fail closed as an
  obvious orphan rather than temporarily legitimize invalid state;
- each defect has a local regression fixture.

This QA does not assess scientific claims, Architecture V3, or N2.
