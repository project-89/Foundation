# Deletion-first migration note

Phase 1 is additive and inert so the live v2 publisher and current scientific
Work remain byte-for-byte untouched. It establishes the replacement seam; it
does not run science or change `main` authority.

## What this seam replaces

One v3 Work file subsumes the routine authority currently spread across:

- immutable `work_spec`, `candidate`, `review`, `decision`, and grant objects;
- generation branches and separate publication commits for each transition;
- session, handoff, report, lease, and branch-topology admission gates;
- global-ref/history scans used to discover an affected Work closure;
- caller-assembled JSON and caller-computed `object_sha256` fields.

The v3 validator reads one indexed Work closure. Its signed core contains the
candidate, lane-specific reviews, decision, and capability issuance. Audit
references are carried but never dereferenced as authority.

## Safe cutover sequence

1. Finish and freeze all already-authorized v2 one-shot publications.
2. Add a fixed `legacy-v2-root.json` inventory and make v2 read-only.
3. Add the capability broker with durable `issued → reserved → spent` state;
   preflight remains pure, and reservation happens immediately before process
   entry.
4. Route new engineering Work through v3, then one non-scientific canary.
5. Route new scientific Work only after independent key custody and broker
   crash/recovery tests pass.
6. Delete v2 producers and active gates. Retain only a legacy reader for the
   frozen root and offline forensic tooling.

## Concrete deletion target after activation

Delete or demote from routine authority:

- `qualification_transaction.py`;
- the object-construction/publication portions of `work_objects.py`;
- the Candidate/Review/Decision branch choreography in
  `scientific_result_publisher.py`;
- v2 mutable session/handoff/lease gates and Git-causality/ref scans;
- per-object v2 schemas and producer routes once the legacy reader is frozen.

No deletion is performed in Phase 1 because a v2 scientific one-shot remains
live during this donor build. The cutover should remove mechanisms, not wrap
them in another compatibility layer.
