# EP projected-pair adapter v3.3 checker-only recovery plan

Date: 2026-07-18

## Authority and lease

- Foundation recovery base: commit `019103351f9428de91476ecd273b0d3810266185`, tree `3f12c06192a6347d54c1e2a1e4dbaeac155bc2ad`.
- Active author session: `20260718T173154Z-codex-runtime-author-e99818da`.
- Packet: `FND-LEAN-MIND-BRIDGES`, which remains `proposed`.
- Write scope is confined to this new `engine_projected_pair_adapter_v3_3_checker` directory and, only after a PASS, the leased claim and packet bindings.
- V3, v3.1, and v3.2 source files, cohorts, failed logs, tracebacks, and handoffs are immutable inputs. The dirty production runtime worktree is quarantined and must not be touched.

## Recovered v3.2 boundary before writes

The inherited runner cohort is the literal path `/tmp/foundation-pair-adapter-v3-2-evidence-official.976becd`, resolving physically to `/private/tmp/foundation-pair-adapter-v3-2-evidence-official.976becd`. Its 10,292-byte manifest remains SHA-256 `7466b99635371193d381b562ad6b97965bfe1b3d7e6d6128b8398438613f73a6`, and the v3.2 cohort-digest algorithm reproduces `b251bf6a8dde2a7f3b6d1db4afcbbffb4653124ac1bb8f6109a04a3ced412737` across 35 files.

The manifest binds the runtime base and Cargo source identities, v2 patch, v3.2 runner, captured Rust/Cargo toolchain, all runner-produced files, and the canonical 438-test inventory. It contains no checker/certificate identity key or file, and does not contain the failed v3.2 checker SHA, failed stderr SHA, or Foundation v3.2 source-seal commit. Its sole `checker_rule` key specifies path-resolution behavior and carries no checker file identity. Therefore the runner evidence is intact while the failed checker identity must be bound externally by v3.3.

V3.2 source seal: commit `2c45d18d374d386d4a89d0544e9dd6ac802ed935`, tree `5a38771be5bddb5662bcaa11e4ad2f25304ad2b4`. Failed checker stderr remains 1,857 bytes at SHA-256 `42782f17b44ec613fe9c3367e8e1459992f94e29b06b3f5c2f81b71df6be939a`; its traceback is the Python 3.9 rejection of `Path.write_text(..., newline=...)`.

## Amendment contract

V3.3 is checker-only. It introduces no runner and authorizes exactly:

- zero runtime/heavy runner executions;
- two final-source pre-seal, no-cohort compatibility-control runs, one under the exact host CPython 3.9.6 and one under the pinned bundled CPython 3.12.13; and
- one sealed official v3.3 checker execution against the inherited v3.2 cohort.

The checker replaces every incompatible `Path.write_text(..., newline=...)` site with one deterministic, byte-exact LF writer. A static AST control forbids `Path.write_text`, permits one physical `Path.write_bytes` call inside that writer, and enumerates every logical content-write site. Disposable controls exercise JSON, inventory, three environment rewrites, and raw Cargo-list bytes under both interpreters without reading the official cohort or consuming the official checker budget. Two preliminary identity-probe runs exposed that Xcode CPython preserves a newline in `sys.version`; a further two runs preceded the static discovery that `checker_rule` is non-identity path metadata. Those four source versions remain preserved at the first seal. The two final-source runs occur after both corrections, for six pre-seal control executions total.

The sealed invocation must bind:

- this checker's exact SHA-256 and byte count;
- exact CPython executable, framework binary, stdlib `pathlib.py`, version, implementation, compiler, and cache-tag identities;
- the inherited literal and canonical cohort paths and resolution rule;
- v3.2 Foundation source seal, exact source files, runner, manifest, cohort digest, toolchain/inventory artifacts, and failed-checker logs;
- the exact shell command and initially absent stdout/stderr paths; and
- the zero-runner/one-checker execution budget.

## Official execution and stop rule

Before the source seal, both compatibility controls must PASS. After sealing, the author must recheck the clean Foundation identity, active lease, exact interpreter and source identities, unchanged v3.2 cohort, retained candidate CWD, absent v3.3 output logs, no relevant competing build, and unchanged production quarantine.

The sealed checker is then executed once. It verifies the official cohort before and after, runs every negative mutant only in a fresh temporary clone, and requires byte-identical before/after snapshots. If the checker exits nonzero for any reason, its logs are preserved and the cycle stops without source edits or rerun.

On PASS, only new v3.3 checker/control/log/validation/manifest artifacts may be imported and receipted. Claim registration is evidence-only; packet stage remains `proposed`. No production apply, transition, promotion, BODY/LEARNING credit, settle/science, semantic/WIRE/N2 work, language-intelligence claim, or living-mind claim is permitted.
