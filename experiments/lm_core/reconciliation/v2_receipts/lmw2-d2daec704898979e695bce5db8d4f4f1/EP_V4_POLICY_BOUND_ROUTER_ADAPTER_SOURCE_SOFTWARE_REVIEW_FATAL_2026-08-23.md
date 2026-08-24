# EP V4 policy-bound router adapter source — independent software Review

Date: 2026-08-23 (America/Vancouver)  
Verdict: **FATAL**  
Punches: one P0

- Work: `lmw2-d2daec704898979e695bce5db8d4f4f1`
- WorkSpec: `05223e14226b54b8c9e108d26a77fbdea60f58fecc4343458334af34429700b0`
- Candidate: `30731d8190a2ff324ce2600473c4aa4046301311e5ca14111ffb233302e895aa`
- Candidate commit/tree: `887de9dae82c81e43bac9cef47ac978e9e743da3` / `88876e20810f2bd6f4043dbad0c91205d7375b12`
- Producer tip: `710fb05d8841ddadd1f5408741050aa84f7ead29`
- Focused receipt: `5f1571952350416a96938fee38eb9f3d3df3f14ed9572d7c7132106d30b58ea4`
- Reviewer: `fresh-lm-core-software-referee`, v2 role `software_reviewer`

## P0 ruling

The Candidate cannot execute its intended authorization path. In `experiments/lm_core/two_slot_delay_covariance_v4/common.py`, `_discover_engineering_authority()` calls:

```python
checked = _check_work_via_foundationctl(work_id, object_sha=decision_sha)
```

before the same function assigns `decision_sha` from the returned projection. Because assignment later in the function makes `decision_sha` local, Python deterministically raises `UnboundLocalError` at this call. The engineering Decision cannot be discovered, `validate_authorization()` cannot complete, and the adapter therefore cannot lawfully unblock EP V4 readiness or science.

The focused mocked-router test exercises `_check_work_via_foundationctl()` directly. It never traverses `_discover_engineering_authority()`, so its sealed PASS does not resist this failure.

Punch `UNBOUND_DECISION_SHA_BEFORE_ROUTER_LOOKUP` (P0): first perform an untargeted policy-bound Work check to discover the active Decision, validate that digest, and only then use the digest for targeted closure checks; extend the focused static test so the discovery path cannot regress.

## Static custody boundary

The Candidate otherwise changes only the focused operational receipt plus the two declared implementation/test files. It does not modify the spent scientific `_005` failure scar or widen the WorkSpec's rung-0, source-only claim. No legacy handoff is emitted.

This Review inspected only Git-sealed bytes and object metadata at the exact producer tip. It did not rerun the command, test, validator, strict check, render, readiness, publisher, seed traversal, RNG, lease, output, RunReceipt, or science. It did not locate, read, print, hash, copy, or otherwise access any private nonce reveal.
