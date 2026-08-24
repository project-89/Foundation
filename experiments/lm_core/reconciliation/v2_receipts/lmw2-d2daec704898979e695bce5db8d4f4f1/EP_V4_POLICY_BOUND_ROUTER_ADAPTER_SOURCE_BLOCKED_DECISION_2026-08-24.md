# EP V4 policy-bound router adapter source — terminal Decision

Date: 2026-08-24 (America/Vancouver)  
Disposition: **BLOCKED**  
Credit: **false**

- Work: `lmw2-d2daec704898979e695bce5db8d4f4f1`
- WorkSpec: `05223e14226b54b8c9e108d26a77fbdea60f58fecc4343458334af34429700b0`
- Candidate: `30731d8190a2ff324ce2600473c4aa4046301311e5ca14111ffb233302e895aa`
- FATAL software Review: `e67c1debc374ac049013d6272e24f3882e99c8a81a9b5c50f33931a7d00e1b36`
- Decision maker: `fresh-lm-core-evidence-adjudicator`, v2 role `decision_maker`

## Ruling

The Candidate is terminally blocked. The independent software Review demonstrated the P0 punch `UNBOUND_DECISION_SHA_BEFORE_ROUTER_LOOKUP`: `_discover_engineering_authority()` supplies local `decision_sha` to `_check_work_via_foundationctl()` before assigning that local. Python therefore raises `UnboundLocalError` before the engineering Decision can be discovered, so the Candidate cannot perform the policy-bound authorization repair it claims.

The focused receipt does not cure the defect. Its mocked-router test exercises the adapter directly and never traverses the failed discovery path. A sealed green test at that narrower seam cannot outweigh a deterministic P0 in the production authorization path.

## Terminal boundary

This Decision denies the WorkSpec's sole rung-0 claim and grants no capability, execution, scientific, empirical, integration, or architectural credit. Integration commit and tree are null. No correction edge, successor generation, supersession edge, or retry is authorized.

The exact Work, WorkSpec, Candidate, receipt, FATAL Review, and P0 punch are retained as an immutable failure scar. The exact Candidate and exact Work must not be retried, amended, re-reviewed toward completion, integrated, or used to resume spent scientific successor `_005`. Any future repair requires independently authorized fresh Work and a fresh Candidate; it may cite this scar but cannot overwrite or rehabilitate it.

## Static custody boundary

This adjudication consumed only the Git-sealed WorkSpec, Candidate, operational receipt identity, and FATAL Review at review tip `16106ad19082eac308aca13c069944fcf8380df2` / tree `bbbc730ded47ad2c0967dbf86fef43d5d22c806d`. It did not run a test, command, validator, strict check, renderer, readiness helper, publisher, seed traversal, RNG, lease, output, RunReceipt, or science. It did not access any private nonce reveal and emitted no legacy handoff.
