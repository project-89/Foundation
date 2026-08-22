# EP V4 scientific `_003` — independent software Review

Verdict: **PASS**

- Work: `lmw2-155d4326b8a5c2acb5ec4daab6ef5f19`
- WorkSpec: `ef2d26d23eed50bdc91b10e8eb3b4d7c5cc7d8c3e7c5a92361e0b93e14c8861f`
- Candidate: `7ca51c8afbfdc98d39dddc14df7c7141f5ceb653003b0324a091c7a1f9425759`
- Contract Review: `04917362bd895a5f4a861058f152d325428e3c0b976508c6a9a93c6263b33a08`
- Preregistration Review: `e34db8bc0923fcbe2395e548008208b4ae03e55e5dfb3946b30f9e45ba4252da`
- Reviewer: `fresh-lm-core-software-referee`, session `20260822T163930Z-fresh-lm-core-software-referee-1f35e74f`

## Software ruling

The exact scientific `_003` WorkSpec, Candidate, authority envelope, implementation map, runtime wrapper, environment, and launcher are coherent at the pre-execution boundary. No P0 software, custody, or evidence-integrity defect was found.

The envelope file is 6,662 bytes / `62a4adc5a3648f97c5210056262008894c7671d4ce97ac5fff84ed4cd3853f63`, identity `_003`, and byte-identical to completed Decision `4732a2816ccbfbd8df6a54b88f0addb3c9cd1cfc1560e9324919c88067fd0e06`'s integration commit. Its nine implementation bindings match exact HEAD files:

| Path suffix | Bytes | SHA-256 |
|---|---:|---|
| `README.md` | 7,103 | `8019c1a06a3cdf58070b0b594ae0dcaaba8a6a9352551162b103b755cf14d692` |
| `check_freeze.py` | 43,858 | `f3bdc6d915bf2887d910101d294c175347341db244345fcc8ba903e90cec6abd` |
| `common.py` | 65,984 | `af6edcd7d804d9d923b86265b45fc8cd4608dd0e0b64d9635bc8b34785443e04` |
| `execution_authorization.schema.json` | 7,404 | `65ed231a98a0c81d5157e49eba7241cb29ceb1edd194a941689a52a52513d97e` |
| `model.py` | 24,910 | `2d40605bc551b1b9b21b68dfe1f80eb06aa5b58c5523630773239b1a1b6ae0a8` |
| `runner.py` | 55,476 | `ed1c939f7dc6bc2438577d33d80a1fefd8d8b313250be870dc01927b5d1ccc4b` |
| `tests/__init__.py` | 60 | `b0c99f57073a097011ce9d63d650d98c48ffa7adf09d32371f60b234690743d0` |
| `tests/test_v4_runner.py` | 31,210 | `0bb5a6e83bba41752772084f9de2edc1eb1ad78d2d5633e9ead352bcc28878e7` |
| `validate_results.py` | 98,886 | `1594857be096f83d389a4f2e5c8915864e88de6fd0e31e7b8566d4d445d4d3c6` |

The repaired `model.py` and regression test are the exact postimages granted by source Decision `b7ec47c51873e6919c6ff81b9361d913640a29c26f29be1b3c28529aab617110`. The remaining implementation files are unchanged from envelope `_002`.

## Runtime and launcher

The exact wrapper is `experiments/lm_core/run_exact_python.sh`, mode `0755`, 1,433 bytes / SHA-256 `1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`. It binds CPython 3.12.11, NumPy 2.2.6, IEEE-754 binary64, PCG64, and single-threaded Python/BLAS execution; Python binary SHA-256 is `7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2`. The focused receipt binds the same canonical environment digest `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.

After masking only `_003`'s authority/display/lease/interval/envelope/output identities, the exact command's launcher skeleton is equal to scientific `_002`. The opening is well-formed and hashes to public commitment `2881d7088b19b5c9a10d727be4c9f0dd1184c2dee25815c13050c2ae3f5db43d`; lease ID and secret-derived targets agree. The opening was compared only in memory and is not reproduced here.

`validate_authorization` verifies the tracked envelope, completed authority/source closures, scientific WorkSpec, exact command/scope, opening, output absence, runtime, and finally affected-work projection. It requires `stage == execution_ready` and empty blockers. Only after it returns does `execute_scientific` run hostile static validation, validate the scientific seed plan, consume the lease, construct the append-only output store, publish execution-start, or construct `ScientificSeedBank`. `ScientificSeedBank` then enforces the repaired exact v2 lease preimage before PCG64 use.

## Honest sole readiness failure

Candidate commit/tree `b2a7a76181fc31696964d625f69096aabd3c1d36` / `657d2a4799391eff1f4beac10426d92e3c6dea08` adds exactly one receipt and no source or output path. Candidate identity, clean-parent seal, inventory, publication, and closed handoff all recompute.

The receipt is 2,896 bytes / `bac09616ff587395d822cc36f11136dbe75602a0971d90316bf325fbb4994ef1`. It binds `RUN_EP_V4_SCIENTIFIC_EXACT`, argv SHA-256 `e0518e4da192ffb619b4657c11b65999fe6e8412613e5dae0027c85b9946350b`, the exact environment, exit 2, `passed: false`, empty stdout, and stderr `62b1b8de75f2744c7247cc917003397a77f62ad7a32afa1b641dd72d04f6fdbd` / 163 bytes. That stderr seal reconstructs exactly the expected compact credit-false `scientific WorkSpec is not execution-ready` rejection.

This is an honest pre-Review readiness failure, not a scientific failure. The exact lease and output targets are absent from filesystem and Git, no execution-start or terminal corpus exists for `_003`, no RunReceipt or publisher journal exists, and PCG64 was not reached. The clean handoff at `09945c0bd694e9580406206972df816c3a36a78c` records those absences.

After the contract and preregistration Reviews, affected-closure validation passes with only the software blocker. Publication of this Review is therefore the only remaining pre-execution authority transition; the distinct executor remains responsible for the sole acknowledged scientific run, and a result Review remains mandatory afterward.

## Attack ledger

1. **Implementation binding substitution:** resisted by exact hashes and byte counts for all nine governed files, including repaired model/test postimages.
2. **Runtime or launcher drift:** resisted by wrapper mode/hash, Python/NumPy/environment identities, command digest, and masked skeleton equality to `_002`.
3. **Opening mismatch or leak:** resisted by hash-only in-memory comparison and consistent lease/output derivation; no reveal is emitted.
4. **Readiness check crosses the lease boundary:** resisted by static call order, exact rejection digest, absent lease/output, and no PCG64 construction.
5. **A hidden second readiness or scientific attempt exists:** resisted by the exact one-path Candidate, sole receipt, linear custody, and absent RunReceipt/output corpus.
6. **Consumed `_002` scar masquerades as `_003` output:** resisted by distinct paths, exact historical scar authority, and absent `_003` output.
7. **Software qualification promoted to result or capability:** resisted by mandatory separate execution/result Review and frozen claim ceiling.

Punches: none.

This Review grants pre-execution software qualification only. It does not execute the command, consume the lease, instantiate RNG, publish output, validate a result, or grant scientific/capability credit. No checker, test, seed validation, launcher, publisher, RNG, or science was rerun.
