# Control-plane referee V2: committed-report receipt hardening

**Date:** 2026-07-11

**Role:** fresh built-rig/software referee

**Actor:** `fresh-control-plane-referee`

**Session:** `20260711T162132Z-fresh-control-plane-referee-ba0c706b`

**Production repair reviewed:** `4282ed8afb707741dea2b5727c493c3221793fae`

**Exact fixture candidate reviewed:** `b9be5c396820baa61a0534062ee1170b4c9bc1b6`

**Exact handoff reviewed:** `de270a7796b9a86fc28d2d01b81a8d890399dd5a`

**Prior FATAL:** `docs/referee_transcripts/CONTROL_PLANE_REFEREE_RECEIPT_HARDENING_2026-07-11.md`

**Verdict:** **PASS**

## Scope

This is the fresh rereview required by the V1 FATAL. It asks whether the durable registry—not merely the
happy-path command—now proves that a referee report is the exact Git blob named by its receipt. It also
checks that the small fixture repair did not disturb production enforcement and that the promised
integration suite is genuinely green from a clean committed tree.

No builder-owned file was changed during review. No lifecycle transition is authorized or performed.

## V1 FATAL closure

### F1.1 Strict validation now binds the report to `reviewed_commit` — CLOSED

For every enforced referee event, `validate_program` now evaluates
`committed_blob_metadata(payload.reviewed_commit, payload.report)` and fails when:

- the report is absent from that commit; or
- the committed blob SHA-256 differs from `payload.sha256`.

This closes the V1 reproducer in which an internally content-addressed PASS event named an untracked
report and nevertheless passed `check --strict`.

The focused regression constructs its forged events directly rather than going through
`record-referee`. Both polarities pass:

1. forged event + report absent from `reviewed_commit` → strict rejection;
2. forged event + dirty replacement hash differing from the committed report blob → strict rejection.

The forged events use `at = 2000-01-01T00:00:00Z`. They remain covered because
`enforcement_applies` also checks the named commit's committer time. Thus merely backdating the event does
not evade the new invariant for a new candidate tree.

### F1.2 `record-referee` emits the committed-blob hash — CLOSED

The command still refuses a worktree report whose bytes differ from current `HEAD`, then obtains the
receipt SHA from `committed_blob_metadata(reviewed_commit, report)`. It no longer re-reads mutable
worktree bytes when constructing the event. Therefore:

```text
payload.sha256 = SHA256(report blob in payload.reviewed_commit)
payload.reviewed_commit = event.commit = current candidate HEAD
```

The current-file equality check remains a refusal gate; the immutable commit blob is now the receipt's
identity source. This removes the V1 check-then-rehash race class.

### F1.3 Legitimate workflow and post-receipt drift — CLOSED

The positive path records a committed report and passes strict validation. The same test then changes only
the report's executable mode and confirms transition refusal names the report path. After restoring mode,
it changes report content and confirms strict SHA validation fails. Session-owned event files retain their
narrow exemption, so report/transition drift was hardened without disabling the intended event
transaction.

## Cutover and production-guard audit

The dedicated report-blob cutover is `2026-07-11T15:18:00Z`. I enumerated every committed referee event
and compared its payload hash with the report blob in its named commit:

- the last pre-cutover runtime review (`15:13:10Z`) predates report-first commits and lacks the report blob;
- the first post-cutover review (`15:19:19Z`) contains the report and matches its SHA-256; and
- every later referee event also contains an exact matching report blob.

The compatibility boundary therefore admits the immutable legacy events it was introduced for while
enforcing the invariant on the first compliant event onward. The check is additive: no production
candidate-integrity, receipt, role, transition, dirty-path, or append-only guard was removed or relaxed.

`foundationctl` at fixture candidate `b9be5c3` is byte-identical to production repair `4282ed8`. The final
fixture patch deletes exactly two obsolete test lines (`git add -A` and a now-empty fixture commit) and
does not touch production code.

## Test evidence

All commands below ran from the clean exact handoff tree `de270a7`, whose parent contains exact candidate
`b9be5c3`.

- Focused forged-blob + committed-report workflow pair: **PASS 2/2** (`38.350s`).
- Full `tests.test_foundationctl_integration`: **PASS 5/5** (`152.931s`).
- `python3 -m py_compile foundationctl tests/test_foundationctl.py tests/test_foundationctl_integration.py`:
  **PASS**.
- `./foundationctl check --strict`: **PASS** (`26 claims, 9 packets, 61 events, 18 organs, 180 Lean
  nodes`).
- `git diff --exit-code 4282ed8..b9be5c3 -- foundationctl`: **PASS** (no production drift).
- `git diff --check 4282ed8..de270a7`: **PASS**.

The ordinary unit module remains **18/19**, solely because generated status still records an older durable
event count (`55` versus the current count). This is deterministic integrator-render debt created by the
subsequent durable handoffs, not a failure of the receipt repair or a weakened production guard. It must be
cleared by the integrator's final render before claiming whole-repository CI green.

## Nonfatal findings and maintenance constraints

1. Treat the hard-coded `15:18Z` boundary as migration state. Moving it requires an explicit legacy-event
   migration or allowlist audit; changing it casually can either invalidate immutable history or reopen
   the pre-rule hole.
2. Keep the direct-forgery test. Testing only `record-referee` would recreate the exact blind spot that V1
   found.
3. Refresh generated program views only after this report, receipt, and handoff events are integrated, so
   the final event count is stable.

## Adjudication

**PASS.** The V1 receipt-identity FATAL is closed at both command and strict-validation layers. The forged
absent/mismatched report events fail, legitimate committed reports pass, content and mode drift fail
closed, the production repair is unchanged, and the clean integration suite is 5/5. The candidate may be
integrated subject to the ordinary final generated-view refresh and full CI. This review performs **no
lifecycle transition**.
