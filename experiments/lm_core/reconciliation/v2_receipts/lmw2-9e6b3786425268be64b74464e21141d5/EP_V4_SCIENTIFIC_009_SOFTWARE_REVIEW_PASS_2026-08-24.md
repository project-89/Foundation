# EP V4 scientific 009: independent software Review

Verdict: **PASS**

Review kind: `software`

Target: Candidate `56e766e7a88c34adec374d5cf0a6c205d89377b03527e370fc79b68770ca39e6` for Work `lmw2-9e6b3786425268be64b74464e21141d5`, WorkSpec `171d647ebfa3f249cb19e22147ec6073dad472de0a61bdae3ff1d1488d575f1b`, generation 0.

This is a hard-redacted, static, P0-only software Review. The task evidence opened was the augmented redacted review bundle with SHA-256 `ad4417e4c543c70d1d21420993822d8a1f7171a0358502698ef862e58754d329`, plus safe schemas/templates and prior sealed qualification reports and digests. I did not open or print the WorkSpec scope, read paths, write paths, nonce-derived basenames, command arguments, environment, receipt bytes, stdout bytes, stderr bytes, or manifest command. I did not access a nonce reveal. I ran no test, runner, validator, strict check, render, plan, readiness command, publisher-result command, recovery command, or scientific execution.

## Exact lineage and Candidate boundary

- Authority commit/tree: `7cda9bcb6899252c67256acc43181b51876e468e` / `4abd47075dd0a0e3225f66d11726e66adbde9cf1`.
- Candidate commit/tree encoded by the Candidate: `e9200746765a17249813df4ca497045022c0cd17` / `e676adbc2d9dad493e6a8bd5698fcd2abc321865`.
- Closed producer tip/tree: `7c65ade52d4a8873620f9f088fe1da5593423cc4` / `0754986e43d965d9589b87bc57d265bf76f3ebef`.
- Manifest SHA-256: `9e6b3786425268be64b74464e21141d5167d229f55ee48e75aa75ce1810cc27c`.
- Candidate changed-path cardinality and focused-receipt cardinality predicates are both true. The sealed software predicate independently states that the Candidate inventory is exact.
- The actual-executor-environment identity matches the registered environment contract. The environment contract is represented only by SHA-256 `bbffd2cef61e980b5975706b86feb774afb0f84720da1f3c009cb961d8c396f4`; no environment value was opened.

## Frozen source, runtime, and launcher coherence

The supplied software seals match the prior qualified authority chain:

- common source `c4196de84a4884c079e1bb838c9900cf8925976137440a858c6198c5aa784242`;
- model source `4ce222b0de3da5d84d612b6f0fd41a80c0a174f4836c5c06af18e57de86fb50a`;
- runner source `ed1c939f7dc6bc2438577d33d80a1fefd8d8b313250be870dc01927b5d1ccc4b`;
- validator source `f50a172b4a325566638db070cbcf1bb90f662505452a9121e3c5c612a06e5595`;
- freeze checker `f3bdc6d915bf2887d910101d294c175347341db244345fcc8ba903e90cec6abd`;
- authorization schema `65ed231a98a0c81d5157e49eba7241cb29ceb1edd194a941689a52a52513d97e`;
- launcher `1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`.

The common-source seal is the exact source-attestation generation-1 postimage. The model, runner, validator, freeze-checker, authorization-schema, and launcher seals are unchanged from the prior sealed EP V4 qualification evidence. Qualification evidence was reused, and the bundle states that qualification tests were not rerun and that no scientific command was invoked during this Review.

The frozen protocol bindings are unchanged: freeze artifact `53a4f73c3dc5acbdd248be981d0ac9ec8274e0771c72cac4da8209f1fcbc4d7e`, preregistration artifact `dbd1fd540b82713f59fc0a3b49ebb4017364ab7cc54240838faaa0d2710a15ae`, seed manifest `b824ff567100f4bb357c3b88c3c184fb7f62eca4d950bd9b0c10107b52ab7af3`, runtime lock `5b3bc030f9324578bdec68908e193a32bd654680e3b016b0b20837257282705f`, statistics contract `d0d8024edd4e8bcc16ca9e9e6c6674d042b404da813e4671b904e9634e591472`, and seed contract `79fe65c99fe571086d1c5e52e251c7aebef4f1a08798245ab5723b9b65d0f202`. Exact seed-manifest cardinality, exact unit corpus, exact finite label domain, symmetric all-member selection, deterministic first-true terminal ordering, and strongest-null downgrade closure predicates are all true. The claim ceiling is exactly rung zero, sealed by `7dbf2af1c1c9ed8d718a2062e68755a840cdbafd2912ddf8159fc1783119e35a`.

## Envelope and readiness coherence

The exact engineering dependency Decision is `8a3cf67c24dff331ef159dd21b92bce664aa3f8135db014718b0568a2290a6dd`. The supplied predicate states that it is COMPLETE with `credit: false`. The exact engineering envelope file is `08180185b18e176e0762069dc960f85ab91b3411b257d87efa88d5ac9e3d6681`, matching the sealed engineering-009 Review and Decision. The manifest has exactly one engineering dependency and is scientific.

The sole pre-review probe is an honest execution-readiness refusal. Its predicates are: passed false; exact readiness-refusal exit true; lease created false; output created false; RNG consumed false; RunReceipt published false. The focused receipt is represented only by SHA-256 `526ef6bf875bea1b6565d2eb9633cbe4590b91ee7fd7c110f261fd4089faf8b6`; stdout and stderr are represented only by SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` and `62b1b8de75f2744c7247cc917003397a77f62ad7a32afa1b641dd72d04f6fdbd`. No raw stream or receipt bytes were opened.

The prior scientific-008 failure is not retried. Its blocked Decision is `41ec41e6ce70d52b2c95d571c6e9395292e649cfd0aac33e3724343b0d86320a`; the exposure scar is `28f9dd13738c8e62cab2923931480b52c4d46ba6c55a9beeb20c9c5bf5e6a6b0`. The bundle states both that every prior EP V4 scar is bound by successor authority and that scientific-008 has zero retry.

## Publisher failure-injection and recovery-once coherence

The current publisher source `011c2df3fc8cabf313f3e5f274cbfb0d778f0162999c479a223085ec3960a059`, work-object source `15f7231e77e97714ba6337323ac7e5c5142ea1c6f1f42983aa8b4ad9e1f6c3f8`, and research-runtime contract `ac70852108a087ec80c4121760d5a0f4baeb576ee94eb418684429de73688b3f` match the prior qualified publisher authority-successor postimages.

The manifest requires one injected receipt-commit failure after the evidence commit, followed by one same-actor recovery only. The independent software predicates agree: injection occurs after evidence commit and recovery is same-actor and once. This preserves the scientific one-shot boundary: failure injection cannot erase evidence, cannot authorize a second scientific execution, and cannot transfer recovery custody to another actor.

## Attack ledger

1. **Source or validator substitution:** resisted by the exact source, validator, freeze-checker, and authorization-schema seals and their prior qualification bindings.
2. **Runtime or launcher drift:** resisted by the exact runtime-lock, environment-contract, launcher, and actual-environment-identity predicates.
3. **Envelope or Decision laundering:** resisted by the exact envelope-file and COMPLETE-credit-false Decision identities and exact dependency cardinality.
4. **Candidate inventory drift:** resisted by the exact changed-path, focused-receipt, and independent Candidate-inventory predicates.
5. **Readiness refusal promoted to execution:** resisted by exact refusal plus false lease, output, RNG, and RunReceipt predicates.
6. **Scientific-008 retry laundering:** resisted by the blocked Decision, exposure scar, all-scars-bound, and zero-retry predicates.
7. **Failure injection moved before evidence:** resisted by the explicit post-evidence predicate.
8. **Recovery used as a second run or actor transplant:** resisted by the manifest and software predicates requiring exactly one same-actor recovery, with no scientific rerun.
9. **Qualification rerun or hidden scientific invocation:** resisted by the false rerun and false scientific-command predicates.
10. **Secret or process transcript disclosure:** resisted by all nine redaction-contract predicates; no nonce reveal or raw process material was accessed.

## P0 disposition and ceiling

No P0 defect or scientific-invalidity condition is present in the permitted redacted evidence. All attacks above are resisted; punches are empty. PASS grants only credit-false pre-execution software qualification of this exact WorkSpec and Candidate.

This Review grants no execution readiness, execution, retry, seed use, nonce reveal, lease, output, RNG, RunReceipt, publisher result, recovery result, empirical finding, result, integration, architecture, safety, device, Nursery, Living Mind, or capability credit. Contract and preregistration Reviews remain distinct causal requirements; a distinct executor, immutable RunReceipt, independent result Review, and distinct Decision remain mandatory.
