# EP V4 scientific `_004` — independent software Review

Verdict: **PASS**

- Work: `lmw2-c8e3b08326737a8adf42902343ebc457`
- WorkSpec: `b8d0bb0bd41b1e95fa3b1c7943b7b0048635b09899305484eb691fdee6e4a0de`
- Candidate: `28fe6bd10f415412bc253bc3127b80b35a07c4b9c1d9568afa01a6248c72c87f`
- Engineering Decision: `ab7e34210d46c3c2b4565fde91fade6826c8f65b1f8e33a1e4254cca2be24b02`
- Reviewer: `fresh-ep-v4-004-software-reviewer`, session `20260822T223833Z-fresh-ep-v4-004-software-reviewer-7c1e9b42`

## Software ruling

The exact scientific `_004` WorkSpec, Candidate, engineering envelope, repaired implementation, runtime wrapper, executor environment, launcher binding, and downstream result-publisher adapter are coherent at the pre-execution boundary. No P0 or P1 software, custody, or evidence-integrity defect was found. This PASS grants pre-execution software qualification only.

The envelope is 6,662 bytes / SHA-256 `ae824b1baa2aa46dafac32e75ad2406e39520207d083b68ae14fa3d243fe0814`, identifies `EP_V4_ENGINEERING_AUTHORITY_004`, and is byte-identical to engineering Candidate integration commit `9d2a530db02844dc36e8cb84ae9f5d845476c14e`. Its internal self-identity is `e541b7d0eaf802ed63ee837efa9bddd759574bd3d8de6f2f5b80bf3bd127e88d`. All nine implementation bindings match exact Candidate-lineage bytes:

| Path suffix | Bytes | SHA-256 |
|---|---:|---|
| `README.md` | 7,103 | `8019c1a06a3cdf58070b0b594ae0dcaaba8a6a9352551162b103b755cf14d692` |
| `check_freeze.py` | 43,858 | `f3bdc6d915bf2887d910101d294c175347341db244345fcc8ba903e90cec6abd` |
| `common.py` | 65,984 | `af6edcd7d804d9d923b86265b45fc8cd4608dd0e0b64d9635bc8b34785443e04` |
| `execution_authorization.schema.json` | 7,404 | `65ed231a98a0c81d5157e49eba7241cb29ceb1edd194a941689a52a52513d97e` |
| `model.py` | 25,449 | `4ce222b0de3da5d84d612b6f0fd41a80c0a174f4836c5c06af18e57de86fb50a` |
| `runner.py` | 55,476 | `ed1c939f7dc6bc2438577d33d80a1fefd8d8b313250be870dc01927b5d1ccc4b` |
| `tests/__init__.py` | 60 | `b0c99f57073a097011ce9d63d650d98c48ffa7adf09d32371f60b234690743d0` |
| `tests/test_v4_runner.py` | 32,598 | `4daab069f0cae0c6572eef8929f69939f912b82a8812f4181e575a92f4bf3f52` |
| `validate_results.py` | 98,928 | `f50a172b4a325566638db070cbcf1bb90f662505452a9121e3c5c612a06e5595` |

The three repaired `model.py`, regression-test, and `validate_results.py` postimages are byte-identical to source integration commit `82631ecdb8bbb9d14a56eb3f5e2448cb2fefe019`, closed by source Decision `f3797e169f584414ecbe3f08dc8889fec25afc1c3dbee928fd0cce59f7c8fd8b`. The repair converts the manifest's unsigned 63-bit seed to a decimal string only in the JCS receipt preimage, retains the integer for PCG64 construction, and makes the independent validator compute the identical receipt digest. This removes the prior inexact-JCS failure without changing seed values or the frozen scientific protocol.

The frozen protocol bindings also match exactly: freeze `53a4f73c3dc5acbdd248be981d0ac9ec8274e0771c72cac4da8209f1fcbc4d7e`, preregistration `dbd1fd540b82713f59fc0a3b49ebb4017364ab7cc54240838faaa0d2710a15ae`, 28,824-line seed manifest `b824ff567100f4bb357c3b88c3c184fb7f62eca4d950bd9b0c10107b52ab7af3`, and runtime lock `5b3bc030f9324578bdec68908e193a32bd654680e3b016b0b20837257282705f`. The envelope's three required source Decisions are present, complete, and ancestral: JCS-u63 repair `f3797e16...`, exact-runtime successor `a78f7dea...`, and two-module formal qualification `0d5c9240...`.

## Runtime, launcher, and honest readiness failure

The exact wrapper is mode `0755`, 1,433 bytes / SHA-256 `1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`. It binds CPython 3.12.11, Python binary SHA-256 `7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2`, NumPy 2.2.6, IEEE-754 binary64, PCG64, isolated Python, and single-threaded BLAS execution.

Without reproducing the private opening or secret-derived target names, the exact WorkSpec argv recomputes to SHA-256 `92ad5888d4fbf92a912041712e767a9c2c4e0a365e5a97fd9224c0c409a56501`. The receipt's public executor-variable map recomputes to the registered environment SHA-256 `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`. The opening's syntax and commitment relationship are enforced by static source; this Review neither reads nor emits the private reveal.

Candidate execution commit/tree `94d8f955eb7ac4fc780574ade257921355ec08f9` / `aee44fbf9bebade880e7b0885571b0ed4d741895` is the direct child of clean authority commit/tree `6f5c52f284ef7c56c5dfceda285833ef589655e2` / `e5e537aec0e603ab3d7b4afabcfb227ad6062f81`. It adds exactly one focused receipt and no source, lease, output, or result path. Candidate publication and closure then add only the content-addressed Candidate and the closing handoff.

The focused receipt is 2,896 bytes / SHA-256 `c0512233f57ce482deaade1ae726aeebb22325b5ec6409268e83a7e531c7164f`. It binds the exact argv and environment above, exit 2, `passed: false`, empty stdout, and stderr 163 bytes / `62b1b8de75f2744c7247cc917003397a77f62ad7a32afa1b641dd72d04f6fdbd`. That stderr seal reconstructs exactly the compact, credit-false `scientific WorkSpec is not execution-ready` rejection.

Static call-order audit shows `execute_scientific` calls `validate_authorization` first. The affected-work projection must be `execution_ready` with empty blockers before hostile static checks, seed-plan validation, lease consumption, output-store construction, execution-start publication, or `ScientificSeedBank` construction. The recorded rejection therefore occurs before every mutating or RNG-bearing step. The exact lease and output targets are absent from both filesystem and Git; no RunReceipt, execution-start, output corpus, or publisher journal exists for `_004`.

## Publisher compatibility and one-shot controls

The installed result publisher is 118,404 bytes / SHA-256 `011c2df3fc8cabf313f3e5f274cbfb0d778f0162999c479a223085ec3960a059`, the exact qualified publisher-source postimage. Its registered EP V4 adapter matches protocol ID `TWO_SLOT_DELAY_COVARIANCE_V4_FREEZE_53A4F73C_PREREG_DBD1FD54_MANIFEST_28824_B824FF56` and statically binds the single engineering dependency, exact launch environment keys, decision/display identities, authorization digest, secret-derived lease/output relationship, Git authority snapshot, post-execution authorization, lease interval, immutable corpus, terminal-result schemas, complete inventory, byte quota, and credit-false ceiling.

One-shot custody is layered: the WorkSpec demands a clean-main Candidate, separate executor, immutable RunReceipt, and contract/prereg/software/result Reviews; the envelope says `one_shot: true`; pre-execution authorization rejects existing lease or output; lease consumption uses exclusive creation; output construction rejects an existing directory; and the publisher uses an exclusive run fence, refuses an existing RunReceipt, and allows recovery only for the same sealed identities. The publisher cannot act on this readiness-only Candidate because there is no completed corpus or operational execution receipt.

## Findings and attack ledger

1. **F-004-SW-01 — exact source/protocol reconciliation (PASS-critical):** all nine implementation and four protocol bindings match; the JCS-u63 repair is lossless and mirrored by the validator.
2. **F-004-SW-02 — failure-before-side-effects (PASS-critical):** the sole sealed attempt rejected at readiness before lease, output, execution-start, seed-bank, PCG64, RunReceipt, or publisher state.
3. **F-004-SW-03 — publisher/one-shot compatibility (PASS-critical):** the installed EP V4 adapter accepts the governed terminal shapes and adds exclusive fencing, exact authority/corpus checks, and replay refusal.
4. **F-004-SW-04 — false paused-handoff statement (P3 historical custody scar):** `program/events/20260822T200747Z-LM-CORE-RIG-handoff-df1e2ab08a82.json` says the Work was “unregistered,” but its own commit is a child of registration-settlement commit `99c4ea3f64ed40849ebdf4c6d9c511d6f3055b7c`. The event is not authority, later custody explicitly records the discrepancy, and no Candidate identity depends on the false sentence. It is preserved byte-for-byte at 1,145 bytes / SHA-256 `055b1cbfe9300514942cd0b890a28f17dcda8101edfbbe97ae76c529d040d7ca`; rewriting history would be the larger integrity defect.

Attacks resisted: implementation or repaired-source substitution; protocol/freeze/manifest drift; runtime or launcher drift; secret-opening disclosure; readiness crossing the lease/output/RNG boundary; hidden second attempt; prior failed-scar aliasing; publisher incompatibility or replay; false handoff promoted to authority; and software qualification promoted to result or capability.

Punches: none. The P3 handoff scar is a recorded historical inconsistency, not a live defect in the WorkSpec, Candidate, execution boundary, or publisher contract.

This Review does not run a test, seed plan, runner, validator, readiness command, publisher, result check, or scientific computation. It does not consume a lease, create output, instantiate RNG, publish a RunReceipt, grant a result, or grant scientific/capability credit. A distinct executor remains responsible for the sole governed run after the required pre-execution Reviews are integrated, and a distinct result Review remains mandatory afterward.
