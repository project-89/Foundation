# Foundation control plane release referee — 2026-07-11

**Reviewed commit:** `c589918b40a867ccd33b3aa55e23876295b2fa6a`  
**Verdict:** **FATAL**  
**Scope:** local workflow release correctness only.

The exact HEAD was clean. Strict validation, deterministic rendering, and all
19 Python tests passed. The supplied exact-commit full-gate transcript ended
`ALL GATES PASS`; this referee did not rerun Lean.

One blocking lifecycle defect remained. `record-referee` correctly rejected a
dirty candidate when it created review evidence, but `transition` later checked
only `reviewed_commit == HEAD`. The same referee session could therefore record
a clean PASS, introduce a new uncommitted change inside its lease, and transition
while HEAD remained unchanged. Those changed bytes could then be committed with
the report, events, and packet even though they were never reviewed.

Required repair: immediately before every evidence-gated transition, recompute
working-tree changes and allow only the exact bound report plus event files
owned by that same session. Any other staged, unstaged, untracked, deleted,
renamed, or mode-changed path requires a new review. Add a regression that
records PASS first, then changes the candidate, then proves promotion is refused.

The referee otherwise confirmed the session/role/lease model, latest-review
selection, Git-blob artifact identity, lifecycle gate roles and exact receipt
sets, immutable legacy records, append-only event history, typed prerequisite
outcomes, in-memory prospective transition validation, and provider-neutral
handoff/message functions.

This report does not assess any scientific claim.
