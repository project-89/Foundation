# Runtime pair adapter v3 evidence-only pre-run plan

Frozen: 2026-07-18 before any v3 runner or certificate execution.

Packet: `FND-LEAN-MIND-BRIDGES` (remains `proposed`).

Session: `20260718T152742Z-codex-runtime-author-2dc5a6de`.

## Boundary

This cycle repairs only the deterministic evidence/provenance FATAL recorded by
`20260718T145805Z-FND-LEAN-MIND-BRIDGES-referee-107706f70c3c`. It does not
change the v2 runtime patch, Lean theory, harness, certificate, validation,
runner, logs, receipts, or design. The v2 semantic repairs remain unpromoted and
earn no production, packet-transition, `BODY`, `LEARNING`, settle, gradient,
retention, language, continual-learning, or living-mind credit.

Exact immutable inputs:

- Foundation pre-run HEAD:
  `0d639fab61d2d3039fcaf16e63e32f73611e5c38`
- Foundation pre-run tree:
  `67c992e854f2e2a7d4530b5a3f8058982f9350da`
- clean runtime base commit:
  `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72`
- clean runtime base tree:
  `dbb0c371259e40b00e7e48ab98c400bc6f7f0294`
- immutable v2 patch SHA-256:
  `084b6648a17282e3c161a9e0d5347c49eb1dc02410529f372a8d3759c3f8c7aa`
- immutable v2 patch bytes: `43889`
- patched toolchain-file SHA-256:
  `9cbde07377abdce69bc9580adb0315d52e2a09d6494a2005550a7e6733d9688b`
- expected Rust/Cargo release: `1.90.0`
- expected rustc commit:
  `1159e78c4747b02ef996e55082b704c09b970588`
- expected Cargo commit:
  `840b83a10fb0e039a83f4d70ad032892c287570a`
- expected canonical 438-test inventory SHA-256:
  `f5a60ec4a5c0f2f9aa61a994f9b1f3566534bb22609ec24f66997febbfbfd621`

The dirty production application worktree remains quarantined at the same base,
dirty only in `fields.rs` and `parallel.rs`, binary diff SHA-256
`840ece853baefee75e16f0c084604f3be9a5b5e83003a39dd3e7156f5de23b22`.
It is not a runner input and must not be written, built, formatted, reset,
committed, or tested.

## Exact execution

The runner accepts exactly two positional arguments in this order:

1. `SOURCE_GIT_REPOSITORY`
2. `OUTPUT_DIRECTORY`

The only authorized heavy execution is the exact `runner_command` recorded in
`invocation.json`. It supplies these two absolute paths:

- source: `/Users/parzival/workspace/oneirocom/project89/wayfaring`
- output: `/tmp/foundation-pair-adapter-v3-evidence-official.0d639fab`

The output directory was verified absent before this plan was frozen. The
runner must create `raw/`, `runs/`, `final/inventory/`,
`final/invocation.json`, `final/toolchain.json`, and
`final/evidence_manifest.json` without manual postprocessing.

The runner reconstructs the exact clean base with `git archive`, applies only
the immutable v2 patch in a temporary crate, probes the pinned toolchain after
entering that crate, and executes:

- pair, window-state, and counter controls in debug;
- the same three controls in release;
- one no-default `--lib -- --list --format terse` inventory observation; and
- two no-default full-library runs with distinct fresh target directories.

The list observation and both full runs must independently produce the same 438
unique sorted LF-terminated names and the expected inventory hash. Raw log bytes
may differ honestly because paths and timings are preserved.

## Evidence verifier and falsifiers

The new lightweight verifier must check exact layout, relative path containment,
no symlinks, status/log hashes and byte counts, command/cwd identity, toolchain
cwd/file/channel/release/commit, nine run exits, focused test counts, three-way
inventory equality, the independent inventory pin, and the manifest exact set.

It must reject resealed direct mutants for:

1. a one-argument official runner command;
2. flat or missing `raw/`, `runs/`, or `final/inventory/` evidence;
3. missing, 431-count, duplicate, pinned-name, or cross-run-divergent inventory;
4. toolchain capture outside the reconstructed candidate crate;
5. wrong toolchain file, release, or compiler/Cargo commit; and
6. status path/hash tampering.

After Foundation receipts exist, post-receipt mode must additionally require the
runner receipt path/SHA/bytes and command to match `invocation.json` exactly.

## Commit and review order

1. Seal this plan, runner, invocation, and verifier before heavy execution.
2. Execute only the sealed runner and verifier against the clean temporary
   materialization.
3. Commit the wholly new cohort, validation, candidate report, lightweight CI
   gate, and unreceipted packet/claim entries.
4. Record new Foundation artifact events and commit those events alone.
5. Bind receipt IDs to packet artifacts in a later commit.
6. Close the author session with a separately committed handoff.
7. Request a genuinely fresh independent software referee.

No transition, production application, builder promotion, generated-view
rewrite, old-artifact rotation, or scientific execution is authorized.
