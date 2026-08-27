# Governance Transaction Root Fix V1 — independent software Review

**Verdict:** `PASS`

**Review mode:** static source, Git-object, receipt, and captured-output audit only. I did not rerun
the focused tests, invoke a checker or validator, execute science, inspect scientific seeds or
results, recover an execution, or mutate `main`.

## Bound authority and custody

- Work: `lmw2-6fcdd35e71e54e61c7340263244118f6`
- WorkSpec: `48e3dfeb76dc3d6f2dd02b078c5ab50535e682a39964bf3d8ad2023e59cd54c8`,
  generation `0`; its canonical object digest recomputes exactly.
- Candidate: `4ebad383acc1339b1a9d649a2b6c776118859e03ba439e79744267bdab8c7f5e`;
  its canonical object digest recomputes exactly.
- Candidate commit/tree:
  `2200ea8d7ca21ce3930d54892bc601b0e84e8020` /
  `3cb21f580423beb61ac86e8648bd98f861062e7e`.
- Candidate has the sole parent `f9f112a047833175acb5e9114bd352899f33258d` /
  tree `5c9ab28329b3bcf9af5754ca726413a615612166`, matching its clean-main seal.
- Candidate publication commit: `4694fa2ec952032bcf8763397cfc84911e6cb64f`; it is the sole-parent
  child of the Candidate commit and introduces only the named Candidate object.
- Producer custody: actor `codex-retention-builder-v1-4`, session
  `20260827T060039Z-codex-retention-builder-v1-4-d68a0567`. This reviewer actor and session
  are distinct.
- The exact dependency Decision
  `306a635fce1447f96bdc1219f9e49baf7e87dcd85dc30740935e2541ab55e990`
  exists and is `complete` for dependency WorkSpec
  `a15094ea11e9a15dd3b60639e163422fb00e8e2c34bdb4524b083f266aa26064`.

No Review existed in this Work namespace at the reviewed publication commit.

## Four exact donor postimages

The donor commit `09bce16912c92873de3a0d5e3aa9f4f08cdfe1f6` has tree
`90e7988ce1e85b9dd50d3f13c0b059725234dd6e`. Each Candidate blob is byte-identical to
that donor's blob:

| Path | Git blob | SHA-256 | Bytes |
|---|---|---|---:|
| `experiments/lm_core/command_center/qualification_transaction.py` | `382f0ee7dcc5c7dec2543389925ae00b22c5ebf3` | `b49175503ddccc6fb471748b5899c7aeff3b22e95a5978aa3a6bb5882181dca2` | 12,513 |
| `experiments/lm_core/command_center/research_executor.py` | `32fa035aaa5b1a399a6e4b9329e3a88e505655d7` | `2a4dd1b02107fee743eb8168fe3ca229519ed5829ce00a036980bc23f6eae582` | 47,708 |
| `experiments/lm_core/tests/test_qualification_transaction.py` | `c937919b4855127eb3cd045e425889ae01b07a78` | `2767d0df1f782350d0ba8e2b0ce68e3d3ecc284b27c11de8b8e63bd3a53162b4` | 5,344 |
| `experiments/lm_core/tests/test_research_executor.py` | `d8900a6c057b9dc4cda0d4397294e6ec7fbe18e5` | `ad278241495ffbc7e90b5275dbfdd01eb1585893f421ab63048da9549ca97acc` | 24,225 |

The base and clean authority agree on both pre-existing preimages; the other two paths are absent
from both and are genuine additions. The Candidate inventory is exactly these four postimages plus
the dedicated focused operational receipt. No rename, deletion, or extra source path is present.

## Receipt and captured 53-test qualification

The immutable outer operational receipt is a single-link regular `0444` file of 5,309 bytes. Its
embedded digest recomputes exactly as
`7294149c8711360ed6e7f24f20fbaba78fdb0292922425f536b5cdd2d9adbf8d` after removing only
the self-digest field. It binds Work, WorkSpec, authority commit/tree, exact argv, environment,
run, Candidate seal, publication commit, source closure, and clean final Git status. It records
`passed`, exit `0`, no truncation, no lifecycle error, and no scientific credit.

Captured stdout is 719 bytes, SHA-256
`0c17677978f1463a5728c5e0b76b8733e0379338161bf0536e4e418535c6ef4e`; it reports
`staged_transplant`, exact base and donor, the four paths, the three named test modules, cache census
`28bdac6333b48edc788f9c1d636dbbd60d793964a85c8c206ed342fa26d05822`, and `passed: true`.
Captured stderr is 643 bytes, SHA-256
`3aec64eeb4a6aa014bb49b0e1d3c462e33eb003e19c14280151bc9878d5344ca`; its three top-level
module summaries are 5, 16, and 32 tests, all `OK`, totaling exactly 53. Three preceding one-test
summaries are the intentionally nested fixture suites exercised by the five transaction tests; they
are not additional top-level registered modules or a retry.

The Candidate's committed legacy-shaped focused receipt is itself authenticated at 2,767 bytes,
SHA-256 `9ffc4eebcaef3f18aed7085a0f7681410f8f45547763d81e15c080d93216d079`, and binds the same
stdout/stderr digests, exact command, environment digest, WorkSpec, and producer custody.

## Transaction-semantics audit

The reusable transaction fails closed on malformed full commit identities; unsafe, duplicate,
unsorted, or empty path inventories; a dirty starting worktree; missing donor blobs; unchanged
base-to-donor paths; and any mixed or foreign target-path state. It accepts exactly two complete
states:

1. all requested HEAD identities equal the base preimages, in which case `git restore` stages and
   installs the exact donor postimages; or
2. all requested HEAD identities already equal the donor postimages, in which case nothing is
   staged.

Both paths require exact mode, Git-blob, byte-count, and SHA-256 agreement across donor, index, and
single-link regular worktree files. The staged set must equal the frozen inventory for transplant
mode and be empty for already-activated mode. Unstaged and untracked paths are forbidden before and
after tests; `git diff --cached --check` must pass. Named unittest modules are syntax-restricted and
each runs once under the inherited interpreter with `-I -B`; the bootstrap asserts isolated,
no-user-site, and no-bytecode flags. The exact cache census is taken before and after, including
ignored `__pycache__`, `.pyc`, and `.pyo` residue with type/link/mode/content identities. Any cache
change, postimage drift, staged-scope drift, unstaged change, or untracked path is fatal.

This closes the recurring manifest-embedded-program gap without weakening exact-byte or Git-custody
requirements.

## Generation receipt identity and historical compatibility

Future focused receipt paths are derived from the registered command id, nonnegative WorkSpec
generation, and the complete 64-hex WorkSpec digest:

`<COMMAND>.g<GENERATION>.<WORKSPEC_SHA256>.operational.json`

Exact replays resolve to the same path and retain atomic `O_EXCL | O_NOFOLLOW` creation, so evidence
cannot be replaced. A corrective generation resolves to a different path and retains the preceding
receipt bytes. Candidate schema and semantic validation remain receipt-path-shape agnostic; therefore
already sealed command-only v1 receipt paths remain valid. The present Candidate appropriately uses
that legacy bootstrap path because the pre-fix executor sealed the transaction that activates the
fix; its identity is nevertheless fully bound by the Candidate inventory and receipt hash.

## Executor no-bytecode environment

Every `foundationctl` subprocess in the executor goes through `foundation()` or
`foundation_input()`. Both now receive a copied control-plane environment with
`PYTHONDONTWRITEBYTECODE=1` and `PYTHONNOUSERSITE=1` forcibly overriding hostile inherited values.
These variables are consumed at Python interpreter startup, before repository-local control-plane
imports can seed ignored cache files. The registered child command separately retains its exact safe
environment and isolated `run_exact_python.sh` interpreter.

## Adversarial disposition

- donor, Candidate, ancestry, inventory, or publication substitution: resisted;
- mixed pre/postimage or out-of-scope Git mutation: resisted;
- cache mutation hidden by `.gitignore`: resisted;
- focused receipt collision across WorkSpec generations: resisted;
- exact-authority replay replacing existing evidence: resisted;
- historical receipt invalidation during naming cutover: resisted;
- hostile inherited bytecode or user-site settings on `foundationctl`: resisted;
- test-count, stdout/stderr, or operational-receipt fabrication: resisted;
- scientific, theorem, Nursery, Living Mind, capability, Decision, integration, or recovery credit:
  excluded.

## Punches and ceiling

Punches: none. Blockers: none.

This PASS is limited to the exact credit-false engineering Candidate and its protected activation
claim. It grants no Decision, integration, scientific, empirical, theorem, architectural, safety,
Nursery, Living Mind, or capability credit.
