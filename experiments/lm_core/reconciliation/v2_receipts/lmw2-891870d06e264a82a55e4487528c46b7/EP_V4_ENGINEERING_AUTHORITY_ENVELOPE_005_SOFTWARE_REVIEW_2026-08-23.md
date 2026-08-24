# EP V4 engineering authority envelope `_005` — independent software Review

Date: 2026-08-23 (America/Vancouver)  
Verdict: **PASS**  
Punches: none

- Work: `lmw2-891870d06e264a82a55e4487528c46b7`
- WorkSpec: `b91ae6d36e3d5da351a044b8faaa5062c16df603fa518efc85c326fbe7ac76e6`
- Candidate: `20acf0b1dffb7c34d41bcf66f01e3e4e5046a79c05285a766329965b6761a391`
- Candidate commit/tree: `12f85798f2ab68306b827de7f7b9379a68bd6ba4` / `189a5d3b794f10cd864ea1809acc208e8485c61d`
- Publication commit: `5941f5181e860d7cb0a296358deaec7c2a76f480`
- Producer closure commit/tree: `3500f2fe5a86dd0888b7b4501dfd73000ac17bf1` / `74839587f984afc5c51d45f42b56632bcfc3b3b5`
- Producer: `codex-retention-builder-v1-4`, session `20260824T053903Z-codex-retention-builder-v1-4-3527384f`
- Reviewer: `fresh-lm-core-software-referee`, v2 role `software_reviewer`

## Ruling

The exact Candidate satisfies the rung-0, credit-false engineering claim. Relative to envelope `_004`, envelope `_005` changes only `envelope_id`, `envelope_sha256`, and the public `launch_nonce_sha256`; every other semantic field is equal. The new envelope is 6,662 bytes, file SHA-256 `9d63953087b3d6ebde01804d3e904515633fb1efd14e51f71e247216706d04a4`, Git blob `54c1492b7309fcfc1d920f4bf1c84ea00eed9f6a`, and mode `100644`. Removing only `envelope_sha256` and recomputing V4 JCS yields the embedded self-digest `08568b2b515ae6de3bdfb25befb03c5a8c32a71493834670ca13e32129ac4501`. The fresh public launch commitment is `f348d7017b3f87ac2db049387cdbce06b053acd9db549b5f4c626eee25a7d8e8`.

All frozen bytes remain bound: freeze `53a4f73c…`, preregistration `dbd1fd54…`, 28,824-row seed manifest `b824ff56…`, runtime environment `42fe4e9f…`, lock, wrapper, and all nine implementation paths match their declared SHA-256 values. The envelope remains `credit: false`, `engineering_authority_only: true`, `execution_authorized: false`, and `scientific_seed_use_authorized: false`; its one-shot policy requires a later scientific WorkSpec, separate executor, immutable RunReceipt, and contract/prereg/software/result Reviews.

No P0 evidence-integrity or scientific-validity defect was found. This Review grants no Decision, integration, scientific WorkSpec, reveal, lease, output, RNG use, execution, result, empirical finding, Living Mind rung, Nursery, device, or capability credit.

## Candidate, command, and scope

The WorkSpec and Candidate content identities recompute to their filenames. The Candidate is a sole-parent child of clean registration seal `a871bc892f91eab7b015bc5063395b79a25fc08f` / tree `df2c2c5df3c81cba2edcf7d41d30ea9cb6092677`. Its exact five-path inventory is three custody-scar files, the focused operational receipt, and the envelope replacement; every path, byte count, file SHA-256, Git blob, mode, and change kind matches the Candidate object. The command's statically decoded source imports only `base64`, `hashlib`, `json`, and `pathlib`, invokes no subprocess, NumPy, RNG, runner, validator, publisher, lease, result, or seed material, and embeds exactly four output payloads: the envelope plus `receipt.json`, `state.json`, and `scar.json`. The executor alone adds the focused receipt under the Work receipt root. This exactly fits the declared envelope/scar write scope and runtime receipt convention.

The focused receipt is 13,237 bytes / `5e5c13d41560ce283fb85a5e2f8ce3e68b027cf2af56e65657cfb9871912c832`, binds argv `73f3f9ae69f32564817d7d9681cf3beacf46bd0eaf32d62bff636364c4351604`, environment `42fe4e9f…`, exit zero, 212-byte stdout `47fb56e3…`, and empty stderr. Sealed stdout reports only the envelope file digest, custody-scar digest, PASS, and `credit:false`. The operational closure records `credit:false`, clean status, published exact Candidate, stopped activity, and no lifecycle or cleanup error.

## Preserved scars and correction custody

The `_004` coordination `receipt.json` and `state.json` are byte-identical to their archived originals: `2a5ada5b…` and `d8f67c3b…`. They bind run `20260822T230156Z-43ebc457-run-ep-v4-scientific-exa-16476b51`, semantic receipt `5d5d89e3…`, outcome `custody_error`, null session and exit code, no lease/output/RNG, credit false, and no retry authority. The `_004` Work retains only its dry Candidate and three pre-execution Reviews: no RunReceipt or Decision exists, and its preregistered lease/output nonce path is absent.

The new scar also preserves the false paused handoff `df1e2ab0…` unchanged and binds its later integrator correction `5ce56d6c…`. It names all three historically invalid `_004` review-handoff content digests `165b3600…`, `21fe4a08…`, and `cfd19ee1…`; `program/policy.json` quarantines those exact events with `preserve_bytes_deny_authority_and_operational_attribution`. The `_003` consumed failure scar remains present and read-bound, including its consumed lease, one materialized 32-byte seed blob, empty chunk index, failed receipt/state, and explicit no-complete-corpus/no-publisher/no-RunReceipt/no-credit boundary.

The `_005` pre-registration actor-role mismatch is preserved as a credit-false scar: the first builder registration request was rejected before session start, required the assigned author, did not mutate main, and left its preserved worktree clean at `4ba3cab6dbc138dcfc1728a39c29c38d680ba080` / tree `be44e4a367e97d886d2d6a63b2facb503fb5666b`. The successful registration handoff uses the packet-assigned author `codex-retention-sensitivity-v12-author`; the producer uses the packet-assigned builder. This Review uses the packet-assigned `fresh-lm-core-software-referee` and emits no legacy handoff.

## Review boundary

This was a static review of sealed evidence from the exact producer tip. It did not rerun the engineering command, tests, checker, seed traversal, runner, validator, registration, planning, readiness, publisher, or science. It did not locate, read, print, hash, copy, or otherwise access the private nonce reveal.

Attack ledger: identity substitution resisted; frozen-byte drift resisted; command/write-scope escape resisted; `_003` scar erasure resisted; `_004` custody-receipt substitution resisted; false-handoff laundering resisted; quarantined bad-role attribution resisted; `_005` author-role mismatch erasure resisted; private-reveal access resisted; engineering-to-science promotion resisted.
