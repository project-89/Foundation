# EP V4 scientific `_009` — independent preregistration Review

Verdict: **PASS**

- Work: `lmw2-9e6b3786425268be64b74464e21141d5`
- WorkSpec: `171d647ebfa3f249cb19e22147ec6073dad472de0a61bdae3ff1d1488d575f1b`
- Candidate: `56e766e7a88c34adec374d5cf0a6c205d89377b03527e370fc79b68770ca39e6`
- Review context: redacted bundle SHA-256 `ad361e3e063f2d9527ac34e5bb28d05b4b7ccd4547a28a1fd60717ec49b1f3a7`
- Reviewer role: `prereg_reviewer`

## Ruling

The static, redacted evidence is sufficient for preregistration qualification. It binds an exact finite five-label domain and order, deterministic first-true terminal priority, symmetric all-members selection, and a closed strongest-null downgrade. Those predicates are true and are content-bound by label-order digest `6bc6f9c158f65d116a5351716444e90e61a52a9caa838ce2e43cbd685bea7be6`, terminal-priority digest `fcbfd8c753842a224467b5c5f1b9236ca1c78eb0df9c1b14b054b71b79c4ff77`, statistics-contract digest `d0d8024edd4e8bcc16ca9e9e6c6674d042b404da813e4671b904e9634e591472`, and validator-source digest `f50a172b4a325566638db070cbcf1bb90f662505452a9121e3c5c612a06e5595`.

The seed ceiling is equally closed. Exact-cardinality and exact-unit-corpus predicates are true. The seed contract is `79fe65c99fe571086d1c5e52e251c7aebef4f1a08798245ab5723b9b65d0f202`, the seed manifest is `b824ff567100f4bb357c3b88c3c184fb7f62eca4d950bd9b0c10107b52ab7af3`, the environment contract is `bbffd2cef61e980b5975706b86feb774afb0f84720da1f3c009cb961d8c396f4`, and the runtime lock is `5b3bc030f9324578bdec68908e193a32bd654680e3b016b0b20837257282705f`. The exact-rung-zero predicate is true under claim-ceiling digest `7dbf2af1c1c9ed8d718a2062e68755a840cdbafd2912ddf8159fc1783119e35a`.

These bindings are not invented by this Review. They resolve to freeze digest `53a4f73c3dc5acbdd248be981d0ac9ec8274e0771c72cac4da8209f1fcbc4d7e`, preregistration digest `dbd1fd540b82713f59fc0a3b49ebb4017364ab7cc54240838faaa0d2710a15ae`, prior independent preregistration report digest `287f5d343cd9f715ceeb70061f11193f90c062783bb70fc73978513b113b5de8`, and prior independent preregistration Review `89b6dbbe31b5c8aa9473fc3d617d9721c7236e3e5fa9a0af6f696e52de2ad1be`.

## Custody and recovery boundary

The manifest is content-bound by `9e6b3786425268be64b74464e21141d5167d229f55ee48e75aa75ce1810cc27c`. Its scientific-type and exact-dependency predicates are true. It binds engineering Decision `8a3cf67c24dff331ef159dd21b92bce664aa3f8135db014718b0568a2290a6dd` and envelope file digest `08180185b18e176e0762069dc960f85ab91b3411b257d87efa88d5ac9e3d6681`.

The recovery policy is frozen before output: inject exactly one post-evidence receipt-commit failure, then permit exactly one same-actor recovery without rerunning science. Both predicates are true. The prior scientific `_008` failure remains bound by blocked Decision `41ec41e6ce70d52b2c95d571c6e9395292e649cfd0aac33e3724343b0d86320a` and exposure scar `28f9dd13738c8e62cab2923931480b52c4d46ba6c55a9beeb20c9c5bf5e6a6b0`; the zero-retry and complete prior-scar-binding predicates are true. Scientific `_009` is therefore a fresh authority successor, not a relabelled retry of `_008`.

The Candidate contains exactly the expected changed-path count and exactly one focused receipt. The readiness probe is an exact refusal: exit-class predicate true, `passed` false, and lease, output, RNG use, and RunReceipt publication all false. Its receipt digest is `526ef6bf875bea1b6565d2eb9633cbe4590b91ee7fd7c110f261fd4089faf8b6`. This is honest pre-execution evidence and cannot be laundered into a scientific run or result.

## Attack ledger

1. **Terminal-label drift or post-result reordering:** resisted by the exact finite-domain predicate, exact label-order digest, deterministic first-true predicate, and terminal-priority digest.
2. **Best-arm or partial-family escape:** resisted by the symmetric all-members predicate and statistics-contract digest.
3. **Weak-null promotion:** resisted by the closed strongest-null-downgrade predicate and validator-source digest.
4. **Seed, unit, runtime, or environment drift:** resisted by the exact seed-cardinality and unit-corpus predicates plus their four content digests.
5. **Claim inflation:** resisted by the exact-rung-zero predicate and claim-ceiling digest.
6. **Recovery used as a second scientific execution:** resisted by the one injected post-evidence failure and one same-actor recovery predicates.
7. **Prior failure or exposed reveal laundered into fresh evidence:** resisted by the exact blocked-Decision and exposure-scar digests, zero-retry predicate, and successor scar binding.
8. **Readiness refusal promoted to execution or result:** resisted by the false-pass predicate and the absence predicates for lease, output, RNG, and RunReceipt.
9. **Opaque-digest certification:** resisted by requiring both explicit boolean predicates and their sealed/prior evidence digests; the initially insufficient redacted bundle was not used for publication.

Punches: none. No P0 defect or scientific invalidity is present in the augmented redacted evidence.

This Review grants preregistration qualification only. It grants no contract or software qualification, execution readiness by itself, lease, seed draw, run, recovery, RunReceipt, result, Decision, integration, empirical finding, or capability credit. No test, runner, validator, strict checker, renderer, planner, readiness command, publisher-result path, or science command was executed during this static Review.
