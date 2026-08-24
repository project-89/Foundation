# EP V4 exact-runtime runner successor software review

Verdict: **PASS**

Review target:

- Work: `lmw2-932e54ed8357e50f44547afe454726fc`
- WorkSpec: `db853daf71f0d08572f412a1eb65c10663a55f1f9817216a43ff6947ef4fd9ac`
- Candidate: `3246b92b9c20c55d11e305831af18196e693f8991c253ef042f9711ad86e4351`
- Candidate content commit/tree: `1e8efd631f358ee2c45f0587d05585a2fab277a2` /
  `28f8da78f95ad0e2501345629bd795691efe0ab0`
- Candidate publication: `0619ef52598eb83e214e82277ec55e048e284289`
- Producer closed tip: `b720c41aca3a28e389b8d1b27501138c7a0eb15b`
- Required source/prereg Decision: `e57eeb3b78421c128afdb2af09af1263bf3b6a1ea4021248836b10e66ab246e6`

## Exact topology, payload, and custody

The Candidate content commit is the sole-parent child of clean authority commit
`6806a9c0b271015a6789984b2132d9e317d832e3`, whose tree is
`37afb8f0523d3738676c1197e31742cf465ba663`. The Candidate publication is the direct child of the
content commit and adds only the immutable Candidate object. The producer-close commit is the direct
child of publication and adds only its custody handoff event. The v2 object checker passes the ten-object
affected closure at the closed tip, with the sole blocker `missing_review:software` before this review.

The content commit adds exactly nine source artifacts authorized by the WorkSpec, plus one focused
operational receipt:

1. `README.md` — 5,491 bytes, SHA-256
   `5da90e0892a301f51081f5d213a42e1c540048b068aa85a91842062c5e69c885`.
2. `common.py` — 44,259 bytes, SHA-256
   `b5baed512ad2312845bb944da38128023e6bdabad260eddc3baeadfb6073f1bf`.
3. `execution_authorization.schema.json` — 4,078 bytes, SHA-256
   `4b21665693a033296e67ba9d1a17d38d4b3f93383cb40398bbd992a1e4af3b63`.
4. `model.py` — 25,018 bytes, SHA-256
   `63637fd85f5883a549a5457259ab7a7ea2af02afee2fe2922e7a3eb551cf787a`.
5. `requirements-science.lock` — 146 bytes, SHA-256
   `5b3bc030f9324578bdec68908e193a32bd654680e3b016b0b20837257282705f`.
6. `runner.py` — 55,138 bytes, SHA-256
   `cce066451b945463f21ef62dfef54f479083bae5618031cefb4f4af404c81bfa`.
7. `tests/__init__.py` — 60 bytes, SHA-256
   `b0c99f57073a097011ce9d63d650d98c48ffa7adf09d32371f60b234690743d0`.
8. `tests/test_v4_runner.py` — 23,315 bytes, SHA-256
   `d3cab1aff3f387cb5413ec115e6116ba70620567ad5090f3b5ad9f1746917a52`.
9. `validate_results.py` — 98,886 bytes, SHA-256
   `1594857be096f83d389a4f2e5c8915864e88de6fd0e31e7b8566d4d445d4d3c6`.

All nine modes, blobs, byte counts, and SHA-256 seals match the Candidate inventory and are
byte-identical to donor commit `04e6873f26ed0d5b95f0126e1f7e344a15cf54c4`, tree
`3631eaa774a59abba28ebddc19180813bd051602`. None existed at the Candidate parent.

The tenth path is the focused receipt
`PROMOTE_EP_V4_RUNNER_SOURCE_SOFTWARE_SUCCESSOR_EXACT_RUNTIME.operational.json`: 6,774 bytes,
SHA-256 `780e4b13de05ae1f7a65b20d884a9f5ab52e78798cabf8476fbf074ab2c22697`.
It binds the exact WorkSpec, command, environment, clean authority, producer, exit code zero,
617-byte stdout with SHA-256 `500aac658b4942008f48d41f2392af35aca16f37759487dd4898e8ce7bae0155`,
and 2,869-byte stderr with SHA-256
`e8b9c00ff3fb6a6f8737bf3633e9e430dd123d74ed3fa7d135262b3c7bea26cb`. The Candidate inventory
reproduces all ten seals and modes exactly.

## Failed predecessor and exact-runtime correction

This is a genuine successor, not a relabeling of the failed predecessor. At closed predecessor tip
`2f6247e4b5ccadc3d298b1bbc3692d69360bfab3`, tree
`7e5cd771f35ad73532a037a6c9e007f1e56dca2c`, Candidate
`e436057d94aa1243d28db4035bbb775830d4d5c83923263c0e905c0b40f9e16a` has exact raw bytes
2,927 and SHA-256 `9ad715e14144efb8c2aef03a80c3c0407a9747b59947c2abef7a376c4b7ae854`.
Its sole focused receipt is 4,370 bytes with SHA-256
`b5316b8e11c9a5ee2b1c7b541fbaee31bfa0b5dbb45be6438be36e5b97a68549`; it records
`passed: false`, exit code one, and stderr SHA-256
`49f866bc76f4937f9b4a14ce60fbf9966cd48cc3afa21b58410a20f1a9a687ea`. All nine attempted source
destinations are absent at that closed tip, confirming exact rollback and zero source credit.

The successor changes only the execution runtime path around the same nine donor bytes and the same
static/synthetic qualification. Its exact command begins with
`experiments/lm_core/run_exact_python.sh`, whose tracked mode is `100755`, byte count is 1,433, and
SHA-256 is `1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`.
The wrapper itself pins CPython 3.12.11 to executable SHA-256
`7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2` and asserts NumPy 2.2.6.
The passed focused command independently repeats those interpreter, binary, wrapper, and NumPy checks
before publishing any source byte.

## Static and synthetic qualification boundary

The exact received command performs only two validation actions after no-clobber publication:

1. the frozen static checker with `--hostile-self-test`; and
2. `unittest` discovery over the disposable synthetic test directory.

The static checker source contains 35 named contract mutations plus one independently sealed
statistics mutation, for an exact hostile census of 36. `common.py` requires that exact census and
marks `scientific_seed_instantiated: false`. The test source contains exactly fourteen `test_*`
methods. They cover the 36-mutant static contract, lossless PCG64 state hashing, slot-swap involution,
one-ULP reciprocity rejection, the frozen sign-test zero convention, pre-output rejection without real
authority, fabricated-authority rejection, refusal to open a scientific seed bank without typed
authority, deterministic/disjoint synthetic custody, strict array and blob envelopes, and independent
direct replay of query, Hebbian-write, and centered-EP-write mechanics. The focused receipt is PASS and
the exact command requires both return code zero, the literal `Ran 14 tests`, and terminal `OK`.

The runner source remains fail-closed. Scientific mode requires an external content-addressed
authorization, its exact SHA-256, an absolute output directory, a complete closure-green v2 Decision
granting the one exact execution claim, exact implementation/runtime/contract seals, and a live one-shot
lease. The lease is consumed with no-replace `O_EXCL` before the output store is opened and before a
scientific PCG64 generator can be instantiated. Synthetic seeds use a visibly disposable namespace and
cannot address scientific units `1000..1023`.

The publication command itself instantiates no frozen scientific unit or scientific RNG, writes no
scientific output, and grants no execution authority. Its exception path removes only the exact sealed
temporary/published source bytes and then removes newly created empty directories; the predecessor gives
a committed witness that this rollback boundary actually left all nine source paths absent on failure.

This review did not rerun Python, NumPy, the checker, the fourteen tests, the runner, Lean, Lake, CI, a
model, a frozen seed, or an experiment. It audited immutable Git topology, exact bytes/hashes, the
WorkSpec command, the focused receipts, and source-declared gates only.

## Adversarial attacks

- **FAILED_PREDECESSOR_LAUNDERING:** resisted by the explicit `e436057d` Candidate, `b5316b8e`
  failed receipt, failed close topology, and nine-path absence witness.
- **RUNTIME_SUBSTITUTION:** resisted by the exact wrapper seal/mode, pinned CPython binary digest,
  exact interpreter version, NumPy version, and their repeated pre-publication assertions.
- **SOURCE_SUBSTITUTION_OR_EXTRA_PATH:** resisted by the sole-parent ten-path inventory, nine donor
  blob identities, and one focused receipt.
- **TEST_OR_MUTANT_INFLATION:** resisted by the static 35-plus-one mutant census, exactly fourteen
  test declarations, and the exact receipt command's literal completion assertions.
- **STATIC_TEST_AS_SCIENTIFIC_RESULT:** resisted by the disposable namespace, empty scientific-unit
  set, absent scientific output, and receipt-bounded command surface.
- **EXECUTION_AUTHORITY_SMUGGLING:** resisted by the external terminal Decision/Candidate binding,
  exact claim ID, one-shot lease, tracked authorization bytes, and repeated `credit: false` ceiling.
- **PARTIAL_PUBLICATION_OR_ROLLBACK_DRIFT:** resisted by no-clobber temporary publication, exact-seal
  rollback predicates, and the committed failed-predecessor absence witness.

There are no punches. This PASS grants only exact custody and static/synthetic software qualification
for the nine EP V4 runner sources under the pinned runtime. It grants no scientific execution
authorization, frozen-seed use, empirical result, contract/preregistration/result review, EP refinement,
convergence theorem, protected-memory or rank-growth claim, physical-device applicability, Nursery event,
Living Mind capability, integration, or architecture-rung credit.
