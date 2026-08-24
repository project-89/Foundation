# EP V4 policy-bound router adapter source successor — independent software Review

Date: 2026-08-24 (America/Vancouver)  
Verdict: **PASS**  
Punches: none

- Work: `lmw2-e2c4e2d48f3b68df9fface0dece0982f`
- WorkSpec: `1743131e4ab2592f4ef52b4678e06a6a377305bdc7632d97040b9eee44d5a9b3`
- Candidate: `e9930f1838efcb77ff9b854ca738d96396cbba58e3357977188facf4b14aec48`
- Candidate commit/tree: `f53e962fd38f0e75b7d99bdb9df19444d3eeb238` / `5d2f2272c4db6468f00592dc96b1494a0dfa4b19`
- Producer tip/tree: `93c203f31127fd670fa82bb0f8689cf9813fc06e` / `49fa1fa8370e9745b624125872aec9dc5c9aa694`
- Focused operational receipt: `97a20336808efb92b849b051569caa248b5e472702ccd53b4357d8543f7c3dae`
- Reviewer: `fresh-lm-core-software-referee`, v2 role `software_reviewer`

## Ruling

The fresh successor closes the predecessor's sole P0 without weakening the policy-bound authority path. In `_discover_engineering_authority()`, the first router projection is now `_check_work_via_foundationctl(work_id)`: it does not name the not-yet-discovered `decision_sha`. The returned launch context supplies the terminal Decision digest, that digest is syntax-checked and resolves the governed Decision object, and `_validate_engineering_authority_records()` later performs the distinct targeted check `_check_work_via_foundationctl(work_id, object_sha=decision_sha)`. Discovery therefore precedes targeting, while final closure remains bound to the exact Decision.

The adapter continues to invoke the repository-root `foundationctl lm-work-object-check --work <work_id>` command, appending `--object-sha <digest>` only for a targeted check. It rejects nonzero exit, invalid JSON, wrong work identity, and any returned object target that differs from the requested optional target. Its cache identity is `(work_id, object_sha)`, so the untargeted discovery projection `(work_id, None)` cannot alias the later Decision-targeted projection `(work_id, decision_sha)`.

The sealed test source contains two focused mocked-router tests. The direct adapter test binds the exact targeted argv and proves same-key cache reuse. The caller-path test traverses `_discover_engineering_authority()`, requires exactly one untargeted router call before Decision resolution, and requires the resolved Work, Candidate, and Decision to be handed to the later authority-record validator. The registered command also statically asserts that the production discovery function contains one `_check_work_via_foundationctl` call with only `work_id`, then records a focused receipt reporting two passing `governance_check` tests. This Review treats that receipt as sealed producer evidence and does not rerun it.

## Scope and scar custody

The Candidate's implementation delta from its clean registration parent is exactly the two declared source files:

- `experiments/lm_core/two_slot_delay_covariance_v4/common.py`
- `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py`

The only additional Candidate inventory path is the governed operational receipt. The two source files are byte-identical to donor commit `af7d80dae521102029cc8a2abf583fb9dbb56db5` / tree `fef24f16dd4ac2d5efea526f9638ac97a0a7ed57`, as preregistered. No unrelated implementation path is changed.

Blocked predecessor Work `lmw2-d2daec704898979e695bce5db8d4f4f1`, Candidate `30731d8190a2ff324ce2600473c4aa4046301311e5ca14111ffb233302e895aa`, FATAL Review `e67c1debc374ac049013d6272e24f3882e99c8a81a9b5c50f33931a7d00e1b36`, and blocked Decision `c06aad6ad8829665c601c9e3fd68e0ee29afa486aa632b5d2b7f8caab80a567d` remain byte-unchanged in the successor ancestry. The new Work cites the failure as an immutable, retry-forbidden scar; this Review does not rehabilitate or amend it.

This PASS is rung-0 software evidence only. It grants no Decision, integration, readiness, execution, scientific, empirical, architecture, capability, or credit effect.

## Static custody boundary

This Review inspected only Git-sealed source, WorkSpec, Candidate, receipt metadata, commit/tree identity, tests-as-source, and the blocked predecessor scar at the exact producer tip. It did not rerun the registered command, either mocked test, any other test, validator, strict check, renderer, readiness helper, publisher, seed traversal, RNG, lease, output, RunReceipt, or science. It did not locate, read, print, hash, copy, or otherwise access any private nonce reveal. It emits no legacy handoff.
