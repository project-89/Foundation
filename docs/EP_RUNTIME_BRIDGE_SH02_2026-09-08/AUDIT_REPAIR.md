# One additive audit-instrument correction

Call 004 of the existing SH-02 authoring attempt timed out after its
300-second cap, with an empty raw log. Preserve that call and its receipt.
The proof source still matches successful build 003; no axiom failure or
mathematical counterexample was reported. The original frozen contract,
driver and audit remain byte-for-byte unchanged.

The original audit loads the target at elaboration and again at runtime,
and scans the full imported environment separately for each of two owners.
This is a local verification-instrument performance defect, not a new
scientific target or a change to Foundation's control plane. Apply one
bounded correction and recheck, following the Research agent guide's
local-defect rule. Independent bundle review must inspect this correction;
the author does not certify its independence or silently rewrite the scar.

`axiom_audit_single_pass.lean` imports only Lean for the executable auditor,
then imports the exact same target module at runtime. It scans the full
environment once and selects each of the same two owners by module identity.
It retains **every** original predicate: namespace membership including
private helpers, rejection of newly owned axioms, collection of transitive
axioms for every owned declaration (not just public theorems), the exact
three-axiom allowlist, and a positive theorem count for each owner. No
prefix-only prefilter, sampling, import omission, assumed proof success or
trust-level change is introduced. It additionally checks that the unchanged
SH-01 owner has its previously audited count of 304 theorem declarations.
This count includes generated helpers and is not a count of handwritten results.

The selection predicate is equivalent to the original pair of loops:
each declaration belongs to at most one of the two distinct modules, each
is checked by the same predicates, and the per-owner counts sum exactly
the same indicators. Import-time duplication and traversal order are not
mathematical or audit acceptance criteria. This is an additive instrument
amendment; call 004's frozen command remains a timeout, not a PASS.

`audit_repair.py` permits **one** corrective invocation, recorded as the
next numbered call in the existing attempt. It takes the same lock, checks
all original frozen hashes plus the current successful source/olean pair,
and shares the original begin time, 5400-second total, 48-call count,
300-second per-call cap, 2-GiB artifact cap and 20-GiB free reserve. No begin
is run, no clock/call slot is reset, and no automatic retry is allowed.
The correction files are committed before this invocation; their hashes
are recorded in `attempt/audit-repair.json` and the call receipt. If this
single correction fails, retain it and report incomplete verification.

Command: `python3 -B docs/EP_RUNTIME_BRIDGE_SH02_2026-09-08/audit_repair.py`.
