# EP V4 scientific 009 preregistration recovery review

Verdict: **PASS**

Review kind: `prereg`

Target Candidate: `56e766e7a88c34adec374d5cf0a6c205d89377b03527e370fc79b68770ca39e6`

Target WorkSpec: `171d647ebfa3f249cb19e22147ec6073dad472de0a61bdae3ff1d1488d575f1b`

## Review boundary

This is a fresh, independent, static preregistration review. It uses the augmented redacted review bundle, content digests, boolean predicates, and safe schema/template structure only. It does not inspect or reproduce raw scope, read paths, write paths, nonce-derived basenames, command arguments, environment, receipt bytes, standard output, or standard error. It does not access the private nonce.

No test, runner, validator, strict check, renderer, plan, readiness probe, publisher-result path, or scientific computation was executed. The review grants no execution, result, empirical, architecture, device, Nursery, or capability credit. Its only question is whether the frozen scientific preregistration and its pre-execution custody boundary resist P0 and scientific-invalidity attacks.

## Frozen identity and lineage

The redacted bundle binds one scientific manifest, `9e6b3786425268be64b74464e21141d5167d229f55ee48e75aa75ce1810cc27c`, to exactly one engineering dependency Decision, `8a3cf67c24dff331ef159dd21b92bce664aa3f8135db014718b0568a2290a6dd`, and one engineering envelope file, `08180185b18e176e0762069dc960f85ab91b3411b257d87efa88d5ac9e3d6681`. Dependency cardinality is asserted exact and the experiment class is asserted scientific.

The reviewed producer tip and tree are exact, and the fresh review branch begins at that producer boundary. The Candidate generation matches the WorkSpec generation. The Candidate's changed-path cardinality and receipt cardinality are asserted exact. The producer actor and producer session are distinct from this reviewer actor and reviewer session.

The prior scientific-008 failure remains a scar, not a reusable launch. Its blocked Decision `41ec41e6ce70d52b2c95d571c6e9395292e649cfd0aac33e3724343b0d86320a` and exposure scar `28f9dd13738c8e62cab2923931480b52c4d46ba6c55a9beeb20c9c5bf5e6a6b0` are bound through successor authority. The zero-retry predicate for scientific-008 is true.

## Adversarial preregistration attacks

### 1. Frozen label domain or terminal-order drift

Attack: enlarge, rename, reorder, or select the terminal label domain after results are visible; alternatively permit a later true terminal to displace the first true terminal.

Result: resisted. The finite label domain is asserted exact. The frozen label order is bound by `6bc6f9c158f65d116a5351716444e90e61a52a9caa838ce2e43cbd685bea7be6`; terminal priority is bound by `fcbfd8c753842a224467b5c5f1b9236ca1c78eb0df9c1b14b054b71b79c4ff77`; deterministic first-true terminal ordering is asserted. The freeze artifact is bound by `53a4f73c3dc5acbdd248be981d0ac9ec8274e0771c72cac4da8209f1fcbc4d7e`, and the preregistration artifact by `dbd1fd540b82713f59fc0a3b49ebb4017364ab7cc54240838faaa0d2710a15ae`.

### 2. Strongest-null downgrade or selective-family escape

Attack: weaken the null after observing data, allow a strongest-null failure to fall through to a favorable weaker label, or select only favorable members from a frozen comparison family.

Result: resisted. Strongest-null downgrade closure is asserted. All members are required symmetrically for selection. The deterministic first-true order prevents post-result terminal shopping. The statistics contract is bound by `d0d8024edd4e8bcc16ca9e9e6c6674d042b404da813e4671b904e9634e591472`, and the validator source by `f50a172b4a325566638db070cbcf1bb90f662505452a9121e3c5c612a06e5595`.

### 3. Seed, unit-corpus, runtime, or environment substitution

Attack: alter seed population or cardinality, drop inconvenient units, change runtime behavior, or alter the environment after preregistration.

Result: resisted. Seed-manifest cardinality and unit-corpus exactness are asserted. The seed manifest is bound by `b824ff567100f4bb357c3b88c3c184fb7f62eca4d950bd9b0c10107b52ab7af3`, the seed contract by `79fe65c99fe571086d1c5e52e251c7aebf4f1a08798245ab5723b9b65d0f202`, the runtime lock by `5b3bc030f9324578bdec68908e193a32bd654680e3b016b0b20837257282705f`, and the environment contract by `bbffd2cef61e980b5975706b86feb774afb0f84720da1f3c009cb961d8c396f4`.

### 4. Claim-ceiling inflation

Attack: interpret a favorable terminal as proof above the declared empirical rung or as architecture, device, Nursery, or general capability evidence.

Result: resisted. The claim ceiling is asserted to be exactly rung 0 and is bound by `7dbf2af1c1c9ed8d718a2062e68755a840cdbafd2912ddf8159fc1783119e35a`. This preregistration Review does not enlarge that ceiling.

### 5. Publisher-failure laundering or repeated recovery

Attack: treat publication failure as permission to rerun science, to switch publisher custody, or to recover repeatedly until a favorable receipt appears.

Result: resisted. The manifest asserts exactly one injected post-evidence receipt-commit failure and exactly one same-actor recovery. That recovery is publication repair only; it cannot create new scientific evidence, consume a new seed, or rerun the scientific command.

### 6. Scar erasure or stale-authority resurrection

Attack: detach the new execution from the blocked scientific-008 Decision and exposure scar, or reuse scientific-008 under a new label.

Result: resisted. Both scar identities are frozen above, all prior EP V4 scars are asserted bound by successor authority, and zero retry of scientific-008 is asserted. The fresh engineering Decision and envelope identities supply the scientific-009 dependency boundary.

### 7. Readiness refusal promoted into science

Attack: represent a pre-review readiness rejection as a successful qualification, execution, result, or partial scientific attempt.

Result: resisted. The readiness predicate says the probe did not pass and exited with the exact readiness refusal. Its receipt is bound by `526ef6bf875bea1b6565d2eb9633cbe4590b91ee7fd7c110f261fd4089faf8b6`; its empty-output digest is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; and its rejection-channel digest is `62b1b8de75f2744c7247cc917003397a77f62ad7a32afa1b641dd72d04f6fdbd`. Lease creation, output creation, RNG consumption, and RunReceipt publication are all false.

### 8. Redaction bypass

Attack: reconstruct secret-bearing execution material from review evidence or smuggle it into the authoritative Review.

Result: resisted. The bundle asserts redaction of raw scope, path lists, nonce-derived basenames, command arguments, environment, receipt bytes, and process streams. This report contains only public object identities, safe artifact digests, and boolean predicates.

## Disposition

No P0 defect or scientific invalidity was found within the preregistration boundary. The frozen label/order logic, strongest-null downgrade, seed and unit corpus, runtime and environment locks, rung-0 ceiling, one-shot recovery rule, scar chain, fresh dependency authority, and honest pre-review readiness refusal are mutually coherent and digest-bound.

PASS is narrow: this Review is one required preregistration gate. It does not make the work execution-ready by itself and supplies no result or empirical credit.
