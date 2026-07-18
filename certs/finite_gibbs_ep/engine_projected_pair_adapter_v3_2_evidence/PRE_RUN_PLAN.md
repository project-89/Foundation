# Runtime pair adapter v3.2 dual-path evidence pre-run plan

Frozen: 2026-07-18 before any v3.2 heavy runner or full certificate execution.

Packet: FND-LEAN-MIND-BRIDGES (remains proposed).

Session: 20260718T164125Z-codex-runtime-author-1f0ff882.

## Immutable lineage and boundary

V3.2 repairs only evidence-path provenance. It does not change the v2 runtime
candidate, Lean semantics, toolchain, tests, inventory, packet stage, or any
production byte. V3 and v3.1 source and output cohorts remain immutable.

- v3.1 sealed commit: 9be830e717f8954d32bf32a7d186b4adfd929e69
- v3.1 sealed tree: f77099e469804a905ccba8206f0546a1e4b8233c
- v3.1 blocked handoff event:
  20260718T163732Z-FND-LEAN-MIND-BRIDGES-handoff-4afd55b86b16
- v3.1 retained literal output:
  /tmp/foundation-pair-adapter-v3-1-evidence-official.1c410314
- v3.1 retained canonical output:
  /private/tmp/foundation-pair-adapter-v3-1-evidence-official.1c410314
- clean v3.2 descendant base commit:
  976becd50722ca658e5303ff9cc26384e9f0ca20
- clean v3.2 descendant base tree:
  7638b44ca059ae1093500519dd777c9c4cd377b9

V3.1's runner passed, but its checker correctly refused certification because
the runner silently recorded canonical `/private/tmp` as though it were the
literal `/tmp` argv. V3.2 preserves both representations and proves their
relation. It also closes the latent candidate-crate alias gap: every executed
command and every CWD record must use one physically canonical crate path.

The immutable v2 semantic repairs remain unpromoted and earn no production,
packet-transition, BODY, LEARNING, settle, gradient, retention, language,
continual-learning, or living-mind credit.

## Exact immutable inputs

- runtime base commit:
  8fead7f0ab1a9170225e3b14f7ad38b9bba31f72
- runtime base tree:
  dbb0c371259e40b00e7e48ab98c400bc6f7f0294
- v2 patch SHA-256:
  084b6648a17282e3c161a9e0d5347c49eb1dc02410529f372a8d3759c3f8c7aa
- v2 patch bytes: 43889
- Cargo.toml SHA-256:
  9d4d89cc64ac25997fa47462c58acd5b21299dc6611ebc5f6aaf6d240b57f2f2
- Cargo.lock SHA-256:
  83ae7b6606a79324e7973e2b7fdda5c9da4f9021a2f0a9315d3ace0a4a7bbbdd
- patched rust-toolchain.toml SHA-256:
  9cbde07377abdce69bc9580adb0315d52e2a09d6494a2005550a7e6733d9688b
- Rust/Cargo release: 1.90.0
- rustc commit: 1159e78c4747b02ef996e55082b704c09b970588
- Cargo commit: 840b83a10fb0e039a83f4d70ad032892c287570a
- canonical 438-test inventory SHA-256:
  f5a60ec4a5c0f2f9aa61a994f9b1f3566534bb22609ec24f66997febbfbfd621

The production application worktree remains quarantined at the same base,
dirty only in fields.rs and parallel.rs, with binary diff SHA-256
840ece853baefee75e16f0c084604f3be9a5b5e83003a39dd3e7156f5de23b22.
It is not an input and must not be written, built, formatted, reset, committed,
or tested.

## V3.2 dual-path contract

The runner captures `$0`, `$1`, and `$2` before any resolution and never
overwrites them. The sealed invocation supplies exactly two positional
arguments, both absolute:

1. `/Users/parzival/workspace/oneirocom/project89/wayfaring`
2. `/tmp/foundation-pair-adapter-v3-2-evidence-official.976becd`

The runner records separately:

- the exact literal three-string script argv;
- the literal and physical launch working directories;
- literal source and output paths;
- canonical runner, source, and output paths;
- the exact canonicalization rule object; and
- the canonical reconstructed candidate-crate path.

The rule is physical-path-v1: runner resolution uses the physical directory of
literal argv[0] relative to the launch CWD; source resolution uses Git
show-toplevel followed by physical `cd -P`/`pwd -P`; output resolution requires
an absent path, creates it, then uses physical `cd -P`/`pwd -P`. The checker
recomputes these relations with strict existence. Literal and canonical strings
are never required to be lexically equal.

Every Cargo command, toolchain capture, status record, environment record, and
manifest CWD uses the one recorded canonical candidate-crate path.

## Lightweight controls before source seal

The checker has a path-controls-only mode which performs no cohort read and
does not invoke the runner. On disposable empty paths it must show:

1. `/tmp` and `/private/tmp` spellings differ but resolve to one object;
2. the old v3.1 lexical-equality predicate is false on that valid object;
3. a genuinely different existing target is rejected;
4. a missing path is rejected under strict resolution;
5. literal-only and canonical-only alterations are rejected;
6. a coordinated move is rejected by the sealed literal/canonical pin; and
7. manifest-only provenance drift is rejected.

Only stable control IDs and error codes are recorded. Lightweight control mode
may be repeated while the source is explicitly unsealed and under audit; the
recorded result is regenerated from the final stabilized source immediately
before the v3.2 source commit is sealed. No such development probe spends the
single heavy-run or single full-checker authorization.

## Heavy execution and stop rule

The official output path was verified absent before this plan. After the new
plan, runner, invocation, checker, and control record are sealed:

1. reverify all source identities, exact literal command, base/tree, toolchain,
   output absence, competing-build state, and production quarantine;
2. execute the exact sealed runner command once;
3. execute the sealed checker once against the retained cohort;
4. if either exits nonzero, preserve the cohort and stop without edit or rerun;
5. on PASS only, register wholly new v3.2 evidence, receipts, packet bindings,
   and an author handoff for genuinely fresh independent review.

No transition, promotion, production application, formatter rewrite,
generated-view rewrite, old-artifact rotation, semantic/WIRE/N2 work,
scientific execution, or rung credit is authorized.
