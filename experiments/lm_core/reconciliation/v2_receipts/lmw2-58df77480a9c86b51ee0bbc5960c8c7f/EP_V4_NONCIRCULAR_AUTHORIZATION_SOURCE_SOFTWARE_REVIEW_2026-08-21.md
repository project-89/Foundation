# EP V4 non-circular authorization source software review

Verdict: **PASS**

Review target:

- Work: `lmw2-58df77480a9c86b51ee0bbc5960c8c7f`
- WorkSpec: `760cadee99b0e1f0cacd7eba94049dc45632bd2925f22078082f84f8008b3b74`
- Candidate: `fbf978627b31fbaad9554abb4a35c98268a3a964b8c52ec36e2d481ed769968d`
- Candidate content commit/tree: `f7aaa395f6b3d1ccfcbdf19d8c4a331590b0706e` /
  `a3a7cc550912ab00396d3bd6828fa55b21b77e8c`
- Candidate publication: `d962e157a011673938c6afdb6156fddefe43f699`
- Producer closed tip: `c9835f1e599d7399cb35310eece7ca0e3535abc4`
- Runner-source Decision: `a78f7deac0a989c1ade45da5b63dc61f810d0933633f31499fd4db7f78cbf592`
- Lane-A formal Decision: `0d5c924097595946d741a070aad26fce3bc297094178a4be7dfbda5a57ed94de`

## Exact topology, payload, and receipt

The Candidate content commit is the sole-parent child of clean authority commit
`729031db04677427a110b9a2ae0982dd70cc7385`, tree
`f9107e5aac9c6f5e8a69a065f0f4f27b193faad7`. Candidate publication is its direct child and adds only
the immutable Candidate object. The producer-close commit is the direct child of publication and adds
only the custody handoff event. `foundationctl lm-work-object-check` passes the exact 18-object affected
closure at the closed tip; before this Review its sole blocker is `missing_review:software`.

The content commit modifies exactly four source artifacts authorized by the WorkSpec and adds one
focused operational receipt:

1. `README.md` — 7,103 bytes, SHA-256
   `8019c1a06a3cdf58070b0b594ae0dcaaba8a6a9352551162b103b755cf14d692`.
2. `common.py` — 65,984 bytes, SHA-256
   `af6edcd7d804d9d923b86265b45fc8cd4608dd0e0b64d9635bc8b34785443e04`.
3. `execution_authorization.schema.json` — 7,404 bytes, SHA-256
   `65ed231a98a0c81d5157e49eba7241cb29ceb1edd194a941689a52a52513d97e`.
4. `tests/test_v4_runner.py` — 27,257 bytes, SHA-256
   `0354b754abe7c4d77359d52044a6a82a5053f14835ddf1faf776827d2b19ccda`.

All four modes, blobs, byte counts, and SHA-256 seals match the Candidate inventory and are byte-identical
to donor commit `18def96dd5089c7759d8978519d19b54032c9bd7`, tree
`46da011a3cd1fa31135d36302ee18693a27a6473`. Their exact predecessor bytes at commit
`f9c84aba30d308daacf62d22d0c1332f6edd7a7b`, tree
`d5af2f954c275e870b6e9dab342c9e7c2a4a1708`, also match every WorkSpec preimage seal.

The fifth path is
`PROMOTE_EP_V4_NONCIRCULAR_AUTHORIZATION_SOURCE_SUCCESSOR.operational.json`: 5,590 bytes,
SHA-256 `4296922fd94eecd59d78933645e25b6c2d9621d6675f1978811f6dc665805512`.
It binds the exact WorkSpec, command, environment, authority commit/tree, producer, and exit code zero;
its stdout is 524 bytes with SHA-256
`7fde38418c218a564c5a25854cbd74ce8ca8c7341854b4d9784fa3a53ddce481`, and stderr is 3,498 bytes
with SHA-256 `eac13e56c2f587d13118fde6f60ac3de7b1aa2ed106d6ab897a395851c321f12`.

## Non-circular authority seam

The source removes both self-authentication loops rather than hiding them behind placeholder hashes.

The tracked engineering envelope is schema-closed, `credit: false`, `execution_authorized: false`, and
`scientific_seed_use_authorized: false`. It rejects top-level Candidate, Review, Decision, work, and
WorkSpec identities; binds one nonce commitment; and requires exactly three already-complete source
authorities. Two are the exact runner-source and Lane-A formal Decisions above. The third must be the
later Decision for this corrected authorization-source successor: its one granted claim must be
`two-slot-ep-v4-noncircular-authorization-source-successor-only`, its scope must cover all four corrected
paths, and its integration commit must reproduce their current bytes exactly.

A separate engineering WorkSpec later adopts one exact envelope. Runtime discovery requires a unique
Candidate inventory entry for those bytes, a complete closure-green engineering Decision, the exact
engineering claim and scope, and ancestry from Candidate to integration commit. Thus the envelope never
contains its own future Candidate, Review, or Decision.

A still-later scientific WorkSpec depends only on that completed engineering Decision. It is selected by
a stable unique display ID, then validated by its content-addressed object digest; its command never embeds
its own work ID or WorkSpec digest. The checker requires `execution_ready` closure, an `experiment_heavy`
resource class, contract/prereg/software/result review policy, a separate executor, an immutable
RunReceipt, exact read/write scopes and one exact command, a nonce opening the envelope commitment, a
lease of at most 48 hours, deterministic output and `O_EXCL` lease paths, and a 16 GB ceiling. A duplicate
display ID, wrong engineering Decision, wrong scientific WorkSpec, circular envelope field, or replayed
lease fails closed.

This forms an acyclic chain:

`completed source Decisions -> engineering envelope Candidate/Decision -> scientific WorkSpec -> later RunReceipt/result review/Decision`.

The source does not create any member of the last three stages. Runtime actor authentication and the
scientific RunReceipt publisher remain explicit later obligations.

## Static and synthetic evidence boundary

The exact received command uses tracked `run_exact_python.sh`, mode `100755`, 1,433 bytes, SHA-256
`1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`. That wrapper pins CPython
3.12.11 to executable SHA-256
`7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2` and asserts NumPy 2.2.6.
The focused command independently repeats those identity checks before publication.

After no-clobber publication, the received command records only the static hostile checker and unittest
discovery. Source inspection confirms 35 named contract mutations plus one independently resealed
statistics mutation, exactly 36. The test source declares exactly 18 `test_*` methods, including four
governance attacks for circular self-reference, wrong engineering Decision, wrong scientific WorkSpec,
and lease replay. The receipt command requires checker return code zero with
`"execution_performed": false` and `"hostile_mutants": 36`, and unittest return code zero with literal
`Ran 18 tests` and terminal `OK`.

The command's exception path removes temporary files and restores all four exact predecessor byte strings
through no-clobber temporary files. On success it asserts all four postimage seals and absence of stale
temporary files. It does not instantiate a frozen scientific seed, run the model experiment, create an
authority envelope or lease, or publish a scientific result.

This Review did not rerun Python, NumPy, the checker, the tests, the scientific runner, frozen seeds,
Lean, Lake, CI, or any experiment. It audited immutable Git topology, exact source/receipt bytes and
hashes, governance objects, and source-declared gates only.

## Failed-predecessor scar

At closed predecessor tip `2f6247e4b5ccadc3d298b1bbc3692d69360bfab3`, tree
`7e5cd771f35ad73532a037a6c9e007f1e56dca2c`, Candidate
`e436057d94aa1243d28db4035bbb775830d4d5c83923263c0e905c0b40f9e16a` has exact raw bytes 2,927
and SHA-256 `9ad715e14144efb8c2aef03a80c3c0407a9747b59947c2abef7a376c4b7ae854`.
Its focused receipt is 4,370 bytes with SHA-256
`b5316b8e11c9a5ee2b1c7b541fbaee31bfa0b5dbb45be6438be36e5b97a68549`; it records
`passed: false`, exit code one, and stderr SHA-256
`49f866bc76f4937f9b4a14ce60fbf9966cd48cc3afa21b58410a20f1a9a687ea`. Its exact command used
ambient `python3`; the recorded failure is the missing-NumPy Python 3.14 runtime, with eight of fourteen
synthetic tests failing. Its Candidate contains only the failed receipt, confirming rollback of all nine
attempted source paths. The scar remains `credit: false` in the corrected schema and implementation.

## Adversarial attacks

- **CIRCULAR_ENGINEERING_AUTHORITY:** resisted by forbidden future-authority fields, exact completed
  source Decisions, unique exact-byte Candidate discovery, complete Decision closure, and ancestry checks.
- **SELF_REFERENTIAL_SCIENTIFIC_WORKSPEC:** resisted by stable-display-ID discovery followed by exact
  content-addressed validation, uniqueness, exact command/scope checks, and a dependency on the already
  completed engineering Decision.
- **SOURCE_OR_RECEIPT_SUBSTITUTION:** resisted by the sole-parent five-path inventory, four donor blob
  identities, exact preimages, and one focused receipt.
- **TEST_OR_MUTANT_INFLATION:** resisted by the 35-plus-one static mutant census, exactly 18 test
  declarations, and the receipt command's literal completion assertions.
- **LEASE_OR_PATH_REPLAY:** resisted by the committed 32-byte nonce, bounded live interval, derived
  normalized paths, initial absence checks, and no-replace `O_EXCL` consumption.
- **FAILED_PREDECESSOR_LAUNDERING:** resisted by the exact `e436057d` Candidate, `b5316b8e` failed
  receipt, closed-tip rollback witness, and an immutable credit-false scar.
- **SOURCE_CUSTODY_AS_SCIENCE:** resisted by the engineering-only Rung-0 claim, false authority flags,
  disposable/static evidence surface, absent live envelope/WorkSpec/RunReceipt/result, and explicit ceiling.

There are no punches. This PASS grants only exact custody and static/synthetic software qualification for
the four non-circular EP V4 authorization successor sources. It grants no engineering envelope, scientific
WorkSpec, execution authorization, frozen-seed use, executor identity, RunReceipt, empirical result, EP
refinement, convergence, protected-memory or rank-growth claim, physical-device applicability, Nursery
event, Living Mind capability, integration, safety, or architecture-rung credit.
