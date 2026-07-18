# EP runtime bridge — projected reciprocal pair adapter v2 candidate

Date: 2026-07-18

Packet: `FND-LEAN-MIND-BRIDGES`

Status: **Foundation-owned versioned author candidate; proposed packet; fresh independent review required**

## 1. Decision boundary

This is the versioned successor required by the accepted runtime software FATAL
at event `20260718T123346Z-FND-LEAN-MIND-BRIDGES-referee-f08aa57cb44e`
(event commit `7c0b46e10ed359e42ed42ae9dde2fb2d5516d2d5`). It repairs the four
specific runtime-refinement failures without editing any v1 artifact and without
applying anything to production.

The exact-real v1 Lean theorem remains valid inside its premises. V2 does not
reinterpret that theorem as an IEEE-754 theorem. Instead, the new Lean contract
makes the visible arithmetic seam explicit, while the content-pinned Rust
candidate and machine controls test one binary32 implementation.

This candidate earns no runtime commit receipt, integration, promotion,
`BODY`/`LEARNING` rung credit, settle result, gradient result, retention result,
language result, continual-learning result, or living-mind claim.

## 2. Exact source boundary

The candidate is derived only from the clean runtime object:

- commit: `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72`
- tree: `dbb0c371259e40b00e7e48ab98c400bc6f7f0294`
- `Cargo.toml` blob/SHA-256:
  `3a2529fa90a184fb85a32d24985b06a5ffe9efa8` /
  `9d4d89cc64ac25997fa47462c58acd5b21299dc6611ebc5f6aaf6d240b57f2f2`
- `Cargo.lock` blob/SHA-256:
  `643cbba0abdaf97cd15eb0adb9d36bfcdbfc1da1` /
  `83ae7b6606a79324e7973e2b7fdda5c9da4f9021a2f0a9315d3ace0a4a7bbbdd`
- `fields.rs` blob/SHA-256:
  `514a5eedcd4de3828f1ef80b5e885c7a591224d3` /
  `64509012a9c4616d7778aa10f4fc8d8a99a3f2151cf24a6ce0c27dfd867a677d`
- `parallel.rs` blob/SHA-256:
  `ac62d4f34fec3fa35c73f3fa70432061d57e97bb` /
  `93850e14c2cb0fa3198329ced06dd3af451f56ab202a5c46d31efc48b93837ec`
- unchanged `graph.rs` blob/SHA-256:
  `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739` /
  `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06`

The unified patch is
`certs/finite_gibbs_ep/engine_projected_pair_adapter_v2/engine_projected_pair_adapter_v2.patch`,
SHA-256 `084b6648a17282e3c161a9e0d5347c49eb1dc02410529f372a8d3759c3f8c7aa`.
It has fourteen targets: the two adapter/EP files, a crate toolchain pin, the
library root, and only the no-default library sources whose ambient entropy
sites must be routed through the deterministic test seam. It does not touch
binaries, candle, or native-metal sources.

The quarantined production application worktree remains a separate negative
object at the same base, dirty only in its two v1 runtime files, with binary diff
SHA-256 `840ece853baefee75e16f0c084604f3be9a5b5e83003a39dd3e7156f5de23b22`.
A static read-only audit verified that identity; this candidate was not sourced
from those dirty bytes, and this author cycle did not write, format, reset,
build, test, or commit that worktree.

## 3. Mathematical contract

`Foundation/Rung0_Substrate/EngineProjectedPairAdapterV2.lean` introduces three
small contracts.

First, `EngineVisibleArithmetic` declares an abstract `visibleAdd` and a
representability predicate. Every `EngineProjectedPairAcceptedPlanV2` must carry
proof that the stored fast residual is reciprocal, inactive edges are unchanged,
the stored word and reconstructed visible total are representable, and the
visible total lies on the inclusive rails. The theorem
`commitEngineProjectedPairPlanV2_visible_contract` exposes exactly that
conditional contract. It deliberately does not assert that the binary32 stored
residual equals the exact-real projected residual.

Second, `EngineU64Counter` is the subtype of naturals at most
`18446744073709551615`. `engineU64SaturatingSucc` uses `min (n + 1) MAX`, and
`engineU64SaturatingSucc_boundaries` proves both `MAX-1 -> MAX` and
`MAX -> MAX`. `EngineEpCountersV2` contains the complete four-counter EP surface:
phase skips, gate skips, updates, and write rejections.

Third, `applyEngineProjectedPairEarlyExitV2` first clears every modeled current
fired bit and the last disposition, then handles disabled/inactive, cold-phase,
or coherence-gate exit. The clearing and substrate-preservation theorems hold for
all three exits.

These are total mathematical transitions. Rust evaluation order and IEEE-754
validation remain external refinement obligations checked below.

## 4. Binary32 repair

The pair transaction now rejects before planning or writing unless the stored
residual reconstructs a finite visible total satisfying both independent tests:

```text
k_min <= visible_post_total <= k_max
visible_post_total.to_bits() == projected_total.to_bits()
```

The two typed reasons are `VisibleTotalOutOfRails` and
`ResidualNotRepresentable`. Direct controls include:

- the original fatal fixture: rails `[0.5, 1.0]`, `slow=1e30f32`,
  `fast=-1e30f32`, `delta=0`; it rejects with whole-field preservation;
- the same defect in the second pair after a valid first plan; the first plan is
  rolled back;
- exactly representable lower and upper rail edges; both are accepted;
- the word fixture `slow=0xbf346593`, `fast=0`, `delta=0`, where reconstructed
  `0x3f000001` stays inside the rail but differs from projected `0x3f000000`; it
  rejects as an in-rail but unfaithful residual.

The preflight still completes for every pair before the first fast-field write.

## 5. Window-state and bounded-counter repair

`ep_clear_current_fire` is called as the first state operation of `ep_window`,
before any disabled/inactive, phase, or coherence-gate return. Each negative
control first primes a successful prior fire, then takes one distinct early exit
and checks active fired bits false, aggregate false, disposition `None`, and the
substrate unchanged.

All four cumulative EP counters use `saturating_add(1)`. Both possible write
counter successors are computed before calling the substrate transaction, so no
counter arithmetic can panic or wrap after a successful mutation. Phase and gate
successors use the same total helper. Every counter is exercised at `MAX-1` and
`MAX` in debug and release. Saturation is intentionally lossy telemetry after
exhaustion; it is not an exact event cardinality claim.

## 6. Deterministic library evidence

The patch adds `rust-toolchain.toml` with Rust `1.90.0`, profile `minimal`, while
retaining `Cargo.lock` and `--locked --offline`. The inherited failing test now
calls `new_cubic_seeded(3, 0x45505632414c5048)`. That constructor initializes
phases directly from `Xoshiro256PlusPlus` and never samples ambient entropy first.

For the complete no-default `--lib` surface, every historical `thread_rng()`
callsite compiled into that surface is routed through a site-labelled macro.
Production builds retain `thread_rng`; test builds receive a fixed independent
Xoshiro stream per site. `RUST_TEST_THREADS=1` and `RAYON_NUM_THREADS=1` remove
test/scheduler concurrency from this evidence path. This does not claim that
feature-gated candle/native-metal code or binaries are deterministic.

The committed runner rematerialized the exact base, checked and applied the
exact patch, and executed:

- pair, early-exit, and counter controls in debug: three green runs;
- the same controls in release: three green runs;
- two independent full-library runs with distinct fresh target directories:
  `438 passed; 0 failed` each.

Raw stdout and stderr are committed separately under
`certs/finite_gibbs_ep/engine_projected_pair_adapter_v2/raw/`. Their byte hashes
are pinned by eight status records. Raw full-run bytes are not required to be
identical because build paths and timings are honestly preserved. The canonical
named-test inventory contains 438 unique sorted tests, SHA-256
`f5a60ec4a5c0f2f9aa61a994f9b1f3566534bb22609ec24f66997febbfbfd621`,
and matches both runs exactly.

The prior 431/432 → isolated retry → 432/432 sequence has no surviving raw log.
`historical_v1_observation.json` records the exact durable summary provenance,
sets `raw_log_present` to false, and sets the missing log hash to null. It does
not invent historical bytes.

## 7. Portable certificate and negative controls

`engine_projected_pair_adapter_v2_cert.py` cross-checks the exact typed enums,
pair method, saturating successor, clear helper, and commit helper from the Rust
harness into the patch additions. It pins the complete base/candidate source
identity set, statically audits the no-default entropy surface and toolchain,
verifies every committed run/status/log hash, and compares the two named-test
inventories.

The harness output is byte-identical in four profiles:

- opt0, overflow checks on;
- opt0, overflow checks off;
- opt3, overflow checks on;
- opt3, overflow checks off.

Seventeen dynamic source mutants die in every profile, including missing or
misdirected visible-total guards, stale mask/aggregate clearing, wrapping,
unchecked, or checked-unwrapped counters, wrong counter branches, partial and
one-sided writes, and dishonest fired/disposition paths. Three static mutants
restore the known unseeded constructor, restore ambient entropy, or float the
toolchain; all are rejected.

The machine-readable identity and result ledger is `validation.json`.

## 8. Open assumptions and next legal action

The amendment closes only the four accepted FATAL findings. It does not prove:

- that reverse-map involution implies endpoint reversal;
- that every active edge prefix is reverse-closed;
- that the complete scheduler excludes later or competing writers;
- that feature-gated or binary test surfaces are deterministic;
- allocation-failure totality;
- finite settling, per-sign finite-depth gradient accuracy, retention,
  continual learning, language use, or mind behavior.

The next legal action is a fresh independent Foundation referee review of the
immutable v2 commit and receipt cohort. No production application,
integration, transition, promotion, experiment rung, or architecture credit is
authorized by this candidate.
