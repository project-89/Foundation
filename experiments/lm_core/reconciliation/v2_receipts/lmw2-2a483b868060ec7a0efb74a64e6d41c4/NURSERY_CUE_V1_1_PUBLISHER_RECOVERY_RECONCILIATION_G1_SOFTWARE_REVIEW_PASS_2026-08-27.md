# Nursery Cue V1.1 Publisher Recovery Reconciliation G1 — independent software Review

**Verdict:** `PASS`

**Review mode:** static source, Git-object, immutable-receipt, filesystem-seal, and captured-output
audit only. I did not rerun the command or any dynamics, invoke a checker or validator, execute or
recover science, enter the publisher recovery process, inspect scientific interpretation, or mutate
`main`.

## Generation and correction custody

- Work: `lmw2-2a483b868060ec7a0efb74a64e6d41c4`.
- Generation-1 WorkSpec:
  `7dfa1d68c397d2c17ba1852af2ec89e8b6d0f2395eb647b7ea4cd708a2e70b5d`; its canonical object
  digest recomputes exactly.
- The WorkSpec names generation `1`, predecessor WorkSpec
  `24d5002d9c86d17ee40d93a6b8c6e64987de9806908510caef845327e11756d0`, and authorizing
  corrected Decision `da487d0e33fe31789db286cbdf9f27ef3f39a57143e6a0e249c7ceed1f1ed61b`
  exactly.
- That Decision's canonical digest recomputes exactly. It denies generation-0 activation because
  the exact command exited `1` after its absolute-zero cache predicate rejected inherited
  command-center CPython residue. Its sole correction edge authorizes generation 1 to replace only
  that predicate with a pre/post cache census while preserving source, tests, recovery seals,
  actor, argv, one-entry ceiling, and every no-science/no-recovery producer prohibition.
- Candidate: `a7fcc651bbceda50e408d35c6778556f0ee57433ed81986b096d0c728c18215a`; its canonical object
  digest recomputes exactly.
- Candidate commit/tree:
  `73405543c2e9dc58f1c4f2345e4e825b14f8dbb0` /
  `35531ad7e86b6c91992ee799301bb325e5fbd50a`.
- Candidate sole parent `cf078d9ce36d94cdc34bcd4c56d8c92c850e6681` /
  tree `4cfdd445761e3f8ed07a790074304a24e56712ee` matches its clean-main seal.
- Candidate publication commit `a3d0ae28d036d98a479b2982da69d19259e7e516` /
  tree `7f0fd374286e43cabd7389822457ca5c57d6ff4d` is its sole-parent child and adds only the named
  generation-1 Candidate object.
- Producer custody closed cleanly at `5ec834049ff2dd158c67f2ac10c8f1aef9ffdf0a` /
  tree `7ea71ca21dafbcf03b78bad36ab49f774f001134`.
- Producer is actor `codex-retention-builder-v1-4`, session
  `20260827T082534Z-codex-retention-builder-v1-4-c5431852`. This reviewer actor and session are
  distinct.

No generation-1 Review existed at the reviewed Candidate publication commit. The preserved
generation-0 FATAL Review is correction history, not an applicable Review of this Candidate.

## Already-activated source and receipt-only Candidate

The exact clean WorkSpec prepublication authority
`b30545d598ebb73e307a23c9c30592b453efd989` already contains both source/test postimages from
sole-parent donor `5732282ffee0cb5791f0318bd08da9b3c8aa95e7` / tree
`c83494a4a69860a28ace17d893bf47596f938ab7`. The same identities remain at the clean Candidate
authority and Candidate commit:

| Path | Mode | Git blob | SHA-256 | Bytes |
|---|---:|---|---|---:|
| `experiments/lm_core/command_center/scientific_result_publisher.py` | `100644` | `1f28436290be404829f5860595fe0184307f7f9e` | `5c8a4411b7bb18572e38bac2bf0192a48a52b65a08b339dc4f46ca73fd3c116d` | 222,496 |
| `experiments/lm_core/tests/test_scientific_result_publisher.py` | `100644` | `4466314e0d42d812985d71476165dae96737b117` | `3f4dde3429c4e69d29b6eb004b2317cb7e2e13cc38414015843fe612b4c56e8a` | 91,925 |

The Candidate delta from its clean parent is exactly one added focused receipt:

- path:
  `experiments/lm_core/reconciliation/v2_receipts/lmw2-2a483b868060ec7a0efb74a64e6d41c4/QUALIFY_ACTIVATE_V1_1_PUBLISHER_RECOVERY_RECONCILIATION_V1_G1.g1.7dfa1d68c397d2c17ba1852af2ec89e8b6d0f2395eb647b7ea4cd708a2e70b5d.operational.json`;
- mode `100644`, blob `c7c674add410568df327afee985c22f9cee6c242`;
- SHA-256 `9f4482ecb8c273058fcd8107fef99d39b52156b65677b5b2b917adf1d86d6130`,
  2,732 bytes.

There is no transplant, source write, restore, staging, publication, recovery, corpus, lease, fence,
incident, journal, or scientific-state change in the Candidate.

## Common transaction and corrected cache boundary

The command uses the already-activated common
`experiments/lm_core/command_center/qualification_transaction.py` at mode `100644`, blob
`382f0ee7dcc5c7dec2543389925ae00b22c5ebf3`, SHA-256
`b49175503ddccc6fb471748b5899c7aeff3b22e95a5978aa3a6bb5882181dca2`, 12,513 bytes. Static
inspection establishes one bounded transaction:

1. Require isolated, no-bytecode, no-user-site Python and a clean worktree.
2. Resolve exact base, donor, HEAD, index, and single-link worktree identities for the sorted path
   set; accept either the complete base state or complete donor state, never a mixture.
3. In this run choose `already_activated`, require an empty staged set, and reject unstaged or
   untracked paths.
4. Census all named cache roots before tests. Each matching entry is ordered and binds relative
   path, kind, mode, and, for files, byte length and SHA-256; cache symlinks and unsafe types fail.
5. Run each named unittest target once through isolated `-I -B` Python.
6. Repeat the census and require exact object equality, then reauthenticate HEAD/index/worktree
   postimages and clean Git state.

The sealed cache census is
`37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570`, which is exactly the digest
of Foundation stable JSON `[]`. Thus this Candidate had no inherited cache entry in any of the
command-center, test, or V1.1 roots before or after execution. It satisfies the corrected
Decision's stricter inherited-entry allowlist vacuously and admits no CPython 3.12, other-tag,
test-root, V1.1-root, symlinked, or differently typed baseline. This PASS is for this exact empty
census and Candidate; it grants no generic qualification for a different inherited cache shape.

## Sealed PASS receipt and 47 captured executions

The immutable outer operational receipt is a single-link regular `0444` file of 5,292 bytes. After
removing only its self-digest field, its canonical digest recomputes exactly as
`cb82fad5037d98941758c9fa54098627238ea9757d85e20c8c61a68541c8c868`; its raw file SHA-256 is
`ce307356632d64237f356a0441335d88b64c71bd763495f37f3581ebf2128eba`. It binds the generation-1
WorkSpec, exact authority commit/tree, base, donor, argv, environment, producer, Candidate
commit/tree/object, publication commit, and closed source tip/tree. It records `passed`, exit `0`,
no signal, no truncation, `credit: false`, no lifecycle error, and successful activity/handoff
cleanup in 47.783510 seconds.

Captured stdout is 878 bytes, SHA-256
`a6e26a66d30fc1c89c79d312d702e11380dc2704a2cf94fe02050915f33cd779`. It records
`mode: already_activated`, the exact two paths, all four unittest targets, the empty cache-census
digest, and `passed: true`. Captured stderr is 439 bytes, SHA-256
`e9d0043c6e4e4ea3688d5a2dae8f5e7bdda96c32fbe88c647cc94cb8d5917f11`. It records:

- 37 publisher tests: `OK`;
- 8 V1.1 successor-binding tests: `OK`;
- 1 reviewed-completion-route test: `OK`;
- 1 direct V1.1 adapter-registration test: `OK`.

That is exactly **47** captured test executions. Both stream files are immutable single-link `0444`
files. The focused receipt binds the same command, environment, authority, producer, WorkSpec,
streams, `passed: true`, and exit `0`.

## Frozen scientific recovery custody

The preserved scientific run remains at source commit/tree
`607a8be21a2e7595bc7f3fd80ecbe920ad28e263` /
`bbc0f31d873cec683678727bef6288959175b0b7`. Its execution worktree has only the expected untracked
lease and result directories. The exact frozen seals all authenticate:

| Artifact | File SHA-256 | Record SHA-256 where applicable |
|---|---|---|
| runtime receipt | `60ba79ba96c27e5bf632494cfe43740b42af79a23090eccf478f0ff187410a24` | `e4bb5fd4abe356916721b54ac37d3a076a64e3e8e91ef68f11b6df28397d46f3` |
| publication fence | `85b0805933e07ec34cb42da78d121565ade48a8844c84bfcf2a7590df3c85357` | `735126f86fd00c17d4bc25601aae1b720847354663406d1456a0b82deab057f7` |
| incident | `3689403e2760c9c0515e3f6f0c97949a8bcdbfc5d4177c38209c9167382f180c` | `1be77b6b9095cba3888779dd15ca9436d5bf491b21f9f256f5e8d8aa06a36da9` |
| `COMPLETE.json` | `d00d1032df0e106133305eb1dd58924d444f0d52f6182fe580c580b5dfe98da1` | — |
| experiment journal | `f887325dc700c00af6102b002064b0552e9c0a588b02a192fc157346aaf89674` | — |
| output manifest | `80a5c893dff1653bdd0b59a5b6d6dfec0767eff94e235e2e57386e74a2aa1b9c` | — |
| result | `7b71a40e48d3cade0025823f812c36ebe9f73b20f2a8b218dd13d2bbaf53f13d` | — |
| execution lease | `c402a7faaf2a17dd8395f5ad11026b24d2347abc1ba05ff40edc09bba7d1dfcc` | — |
| stdout | `1388f3be00c488a26b008575700d7adecd9806dfb8134d36e2ed5e2661031c07` | — |
| empty stderr | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | — |

All are single-link immutable regular files. The original failed publication left exactly the
sealed `publication.lock` and incident. Publication journals `00-prepared`, `10-evidence`,
`15-receipt-plan`, `20-receipt`, and `30-sealed` are absent. Therefore no recovery process has been
entered and no publication journal boundary has been crossed.

The WorkSpec freezes recovery actor `codex-nursery-v1-1-recovery-operator` and one exact argv rooted
at `/private/tmp/foundation-npd-main.Gq79sU/worktree`: the authenticated `run_exact_python.sh`
executes one isolated CPython 3.12.11 process, imports `research_runtime` from that exact resolved
root, and calls `recover-result` once for the frozen Work/run with `--actor` equal to that actor,
`--timeout 900`, and `--json`. `research_runtime` permits only a 1–900 second phase ceiling and
selects `recover_result` once; `recover_result` calls `publish_result(..., recover=True)` once. No
retry loop, fallback actor, alternate run, publish-result path, or second entry exists in the frozen
argv. The one authorized process entry is consumed when started regardless of success or failure.

## Verdict and ceiling

There are no punches. This PASS supports only the generation-1 WorkSpec's credit-false exact-byte
publisher/test qualification, protected activation of those already-present bytes, and exactly one
later recovery-process entry under the frozen actor, argv, seals, and 900-second ceiling,
contingent on an independent COMPLETE Decision. Recovery may end only at `receipt_submitted` for
independent result Review and terminal Decision.

This Review does not enter or execute recovery and grants no retry, override, second recovery,
publish-result command, source-worktree rewrite, seed rerun, corpus/evidence replacement,
scientific interpretation, empirical finding, learned recall, capacity, generic NPD, biology,
Nursery, Living Mind, architectural, safety, integration, promotion, capability, or other credit.
