# Runtime built-rig referee — projected reciprocal pair adapter

Date: 2026-07-18

Packet: `FND-LEAN-MIND-BRIDGES`

Actor: `fresh-runtime-built-referee`

Role: `built_rig_referee`

Review kind: software / built-rig boundary

Verdict: **FATAL**

## 1. Decision

The exact two-file runtime candidate is **FATAL for a runtime commit, runtime
artifact receipt, integration, promotion, `BODY` rung credit, or `LEARNING` rung
credit**. It must remain uncommitted and quarantined. This review authorizes no
repair, patch application, formatter run, test run, Cargo invocation, CI run,
runtime execution, artifact rotation, lifecycle transition, or scientific
experiment.

The fatal boundary is narrow and important. The exact-real Lean transition and
its theorems remain valid under their stated premises. In particular,
`applyEngineProjectedPairAdapter_accept_total_bounds` proves the rail property of
`applyProjectedReciprocalUpdate` after an explicitly accepted mathematical
preflight. The Lean module itself says that `EngineProjectedPairPreflight.accept`
is an input and that Lean does not prove the Rust binary32 validator. The failure
is therefore in the proposed **binary32/runtime refinement**, not in the exact-real
theorem inside its premises.

No living-mind, language, continual-learning, finite-settle, or gradient claim is
reviewed or earned here.

## 2. Exact reviewed identities

### Foundation lineage

- Review worktree: `/Users/parzival/.codex/worktrees/7804/foundation`
- Branch before this report: `codex/living-mind-grounded-operator`
- Clean handoff HEAD before this report:
  `a151d97afa3d21cfb2c48ef47edbe266ead7f9e8`
- Clean handoff tree:
  `96ab209ada59c2666c61afc37c737394617ec9cd`
- Formal/candidate core commit:
  `01328e2300bb48bd9650985fdff994c10da0c9cd`
- Formal/candidate core tree:
  `2589e8a63d1686cea1bb7e06e29c30fb80c82a48`
- Candidate-receipt commit:
  `43ff8775da99adcaf3218a994bb3f9e61a5f7685`
- Candidate-receipt tree:
  `d77983df33d375fc564b528cc25230681dca7084`
- Recovery census commit inspected as a separately diverged corroborating
  object: `075cd9c4a9fae4faa8a718d34c8386bea06fec63`
- Recovery census tree:
  `b79f23fa878edabadd05b4e0fec14e627a1415c8`
- The recovery commit and `a151d97...` are on divergent descendants of merge
  base `b2d48aef5e0dc446ec3be7eda0d1db7cf7bb3431`; no ancestry or integration is
  inferred from inspecting that object.

The official referee event must review the immutable commit containing this
report. That exact post-report HEAD is recorded by the event; this report is not
to be edited after its commit.

### Six candidate artifact receipts

All six receipts bind commit
`01328e2300bb48bd9650985fdff994c10da0c9cd`:

1. Lean adapter contract:
   `20260718T074955Z-FND-LEAN-MIND-BRIDGES-artifact-e83197be10fe`
2. Apply-ready runtime patch:
   `20260718T075105Z-FND-LEAN-MIND-BRIDGES-artifact-16c5c01045eb`
3. Rust candidate harness:
   `20260718T075148Z-FND-LEAN-MIND-BRIDGES-artifact-013461c3ff48`
4. Machine candidate certificate:
   `20260718T075230Z-FND-LEAN-MIND-BRIDGES-artifact-49106ee78385`
5. Validation record:
   `20260718T075313Z-FND-LEAN-MIND-BRIDGES-artifact-5c9f28b6c403`
6. Candidate design:
   `20260718T075356Z-FND-LEAN-MIND-BRIDGES-artifact-6d432b18cebb`

The reviewed patch SHA-256 is
`0d3d43794c4311ba5e84393ba185a495f46b5349383ddd070d9054272eb292a1`.

### Exact production application object

- Runtime worktree:
  `/Users/parzival/workspace/oneirocom/project89/wt-runtime-pair-adapter-integration`
- Runtime branch: `codex/runtime-pair-adapter-integration`
- HEAD/base commit:
  `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72`
- Base tree:
  `dbb0c371259e40b00e7e48ab98c400bc6f7f0294`
- Dirty paths, exactly:
  `06_intelligence/coherence_lattice/lattice_engine/src/fields.rs` and
  `06_intelligence/coherence_lattice/lattice_engine/src/parallel.rs`
- Binary diff SHA-256:
  `840ece853baefee75e16f0c084604f3be9a5b5e83003a39dd3e7156f5de23b22`
- Derived `fields.rs` SHA-256:
  `15a576015c1a81e599c4c6c05e5b7e85617d44477251cd0bbc173c2fa72c5e1e`
- Derived `parallel.rs` SHA-256:
  `a2298732c3a304a015128c660f12403de265587ffe0d9678a71f834eacb90edc`
- Unchanged `graph.rs` SHA-256:
  `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06`

The application object has no runtime commit, runtime tree, or runtime artifact
receipt. Static inspection did not change it.

## 3. Independent review method

This was a fresh static review. I inspected the committed Foundation contract,
candidate design, validation record, receipt events, the exact dirty runtime
source and binary diff, the unchanged graph source identity, and the separate
recovery object. I used only read-only Git, hashing, and text inspection. I did
not execute the candidate or its counterexamples and did not run tests, Cargo,
CI, a formatter, patch application, or runtime code.

A review that finds nothing is a failed review. Four fatal findings survived
source-level challenge; none was refuted.

## 4. Fatal findings

### F1 — accepted binary32 residual can violate the visible rail

`CouplingField::apply_projected_reciprocal_batch` checks that the projected
total, stored residual, and reconstructed visible total are finite. It does not
check that the visible total reconstructed from the stored residual is still in
`[k_min, k_max]`, nor that it equals the projected total after binary32
rounding.

Use one reciprocal pair with equal words on both halves:

```text
k_min = 0.5
k_max = 1.0
slow  = 1e30f32
fast  = -1e30f32
delta = 0.0f32
```

The candidate computes:

```text
updated_fast      = -1e30
raw_total         = 0.0
projected_total   = 0.5
planned_fast      = 0.5 - 1e30 = -1e30  (0.5 is lost to binary32 rounding)
visible_post_total = 1e30 + (-1e30) = 0.0
```

Every tested intermediate is finite. `planned_fast` has the same binary32 word
as the old `fast`, so the transaction returns `AppliedUnchanged`. Yet the
actually visible stored total is `0.0`, outside the promised rail `[0.5, 1.0]`.
This directly breaks the refinement needed to use the exact-real accepted-total
theorem as a statement about all accepted runtime values.

### F2 — `ep_window` early exits retain stale per-edge fired state

At entry, `ep_window` clears `ep_fired_this_step` and
`ep_last_write_disposition`, but does not clear `ep_fired_edge`. The per-edge
mask is cleared only inside `ep_commit_projected_deltas`. Therefore all earlier
returns—disabled/inactive target, cold-phase failure, and coherence-gate
failure—can retain `true` bits from an earlier applied window.

The source comment says the mask is cleared at the top of `ep_window` on
non-fire; the code does not implement that contract. The current CLR skip also
checks the aggregate `ep_fired_this_step`, so this report does not claim that
the stale bits alone presently skip CLR after an early return. The fatal point
is the state/telemetry contract itself: a supposedly current per-edge mask can
describe a previous transaction.

### F3 — bounded telemetry arithmetic is partial and can fail after mutation

The candidate uses unchecked `u64` increments:

```text
ep_updates += 1
ep_write_rejections += 1
ep_skips_phase += 1
ep_skips_gate += 1
```

Most seriously, `ep_updates += 1` occurs after
`apply_projected_reciprocal_batch` has committed the substrate and after the
fired disposition/masks have been set. At `u64::MAX`, overflow checking can
panic after those mutations; without overflow checking the count can wrap to
zero. The rejection and skip counters have the same panic-or-wrap totality
defect around their own outcomes. This is not a faithful refinement of the
Lean state's unbounded natural counters, and the applied transition is not
failure-atomic at counter exhaustion.

### F4 — the full-library observation is not deterministic green evidence

The candidate validation JSON contains a summary saying one clean-archive full
library invocation passed 432/432. The separate recovery commit records a later
431/432 full-library observation in
`test_alpha_inter_bypassed_in_noise_phase`, followed by an isolated retry and a
second 432/432 full run. Neither lineage contains an immutable raw runtime run
log for that sequence; only prose/JSON summaries survive.

The failing inherited test constructs `HighPerfLattice::new_cubic(3)`, which
calls `from_graph`; `from_graph` initializes phases with
`rand::thread_rng()`. Thus the full-suite observation is not a deterministic
green gate on the reviewed object. The portable pair-adapter harness's
byte-identical opt0/opt3 result and mutation kills remain useful within their
narrow scope; they do not repair the nondeterministic full-crate evidence.

## 5. Additional open runtime assumptions

The four findings above are already fatal. Static review also preserves these
unclosed boundaries rather than upgrading them by implication:

- reverse-map endpoint correctness is not established merely by involution;
- the active edge prefix must be proved reverse-closed in the production graph;
- later or competing writers must be excluded across the complete scheduler
  window;
- the repository pins `Cargo.lock` but not the Rust toolchain;
- the inherited repository-wide formatter gate is red;
- no finite-settle parity, per-sign gradient error, retention, continual
  learning, language use, or complete-mind behavior has been demonstrated.

## 6. Required new versioned author amendment

The current candidate must not be edited in place or promoted. A fresh author
must produce a versioned successor amendment (for example,
`ENGINE-PROJECTED-PAIR-ADAPTER-V2`) with new immutable source identities, patch
hash, candidate commit/tree, receipt cohort, and independent reviews. At
minimum it must:

1. specify and enforce a binary32 postcondition on the actually reconstructed
   stored total; unrepresentable residuals such as the `1e30/-1e30` case must
   reject before any write, or the representation must change under a newly
   proved refinement contract;
2. clear the current per-edge fired mask before every `ep_window` early exit and
   add negative controls for each exit path after a prior successful fire;
3. define bounded-counter exhaustion semantics and preflight any fallible
   counter transition before substrate mutation, with debug/release controls at
   `u64::MAX` and a corresponding Lean/runtime counter relation;
4. replace or seed the inherited nondeterministic test path, pin the toolchain,
   and commit content-addressed raw logs for the exact focused and full runtime
   runs;
5. add direct negative controls for all three runtime defects above and retain
   the existing late-invalid rollback, reciprocity, mutation, and current-writer
   controls;
6. return through fresh author/referee and builder/built-rig-referee boundaries
   before any runtime commit receipt, integration, lifecycle promotion, rung
   credit, settle experiment, or learning claim.

Until that amendment is committed and independently reviewed, the next legal
action is authoring only. The quarantined runtime bytes are negative evidence,
not a production candidate.
