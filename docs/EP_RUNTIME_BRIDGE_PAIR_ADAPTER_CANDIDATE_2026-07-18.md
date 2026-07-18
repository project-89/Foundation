# Pair-Atomic Projected Writer: Apply-Ready Candidate, Not Integration

Date: 2026-07-18

Lane: Living Mind / BODY → LEARNING substrate bridge

Verdict: one content-pinned patch against an exact clean runtime tree now supplies a
pair-atomic projected `K_fast` write boundary, typed disposition, and disposition-driven
EP telemetry.  It passes a clean-archive library suite and a standalone mutation
certificate.  The patch is **not applied to the production runtime**, has no runtime
commit or promotion receipt, and closes no Living Mind architecture rung.

## 1. Ladder position

The machine-readable architecture remains an inventory of 18 named organs and 77
interfaces.  All 54 experimental rungs remain explicitly open.  Named organs are not
evidence of a living system, and language remains a removable interface a dynamical
system may learn to use rather than a presumed seat of intelligence.

The preceding rung pinned and rejected the clean scalar `apply_dk_fast`/`ep_window`
boundary.  It showed that rail-clamped equality can conceal asymmetric components,
that independent half-edge calls can partially commit, and that the old unit return
cannot make fired/update telemetry honest.

The smallest uncertainty-reducing response was therefore not a larger learning task.
It was a narrow same-source candidate that reverses those exact structural failures:

1. validate the complete active reverse-pair batch before the first write;
2. plan each pair once and commit the same binary32 word to both halves;
3. reject asymmetric components and non-finite inputs/intermediates with a typed reason;
4. distinguish rejected, applied-unchanged, and applied-changed;
5. derive fired masks and update/rejection counters from that disposition;
6. test the patch in a temporary clean archive without touching a production worktree.

This remains below LEARNING-2.  It says nothing yet about whether the measured
finite-depth contrast is a good gradient.

## 2. Exact formal boundary

`Foundation/Rung0_Substrate/EngineProjectedPairAdapter.lean` wraps the existing
exact-real `ProjectedReciprocalUpdate` in a small transition system.

Preflight has exactly two forms:

```text
reject(reason)
accept
```

Rejection:

```text
substrate'       = substrate
fired'(e)        = false
updates'         = updates
rejections'      = rejections + 1
lastDisposition' = rejected(reason)
```

Acceptance:

```text
substrate'       = applyProjectedReciprocalUpdate(config, substrate)
fired'(e)        = active(e)
updates'         = updates + 1
rejections'      = rejections
lastDisposition' = appliedChanged    iff some fast value differs
                   appliedUnchanged  otherwise
```

Lean proves rejection atomicity and telemetry, the accepted write set, reciprocal pair
preservation, rail bounds, and the extensional truth condition for
`appliedChanged`.  The accepted write set carries frozen payload, topology, activity,
slow field, and both measurement fields exactly; only the fast residual is replaced.

The preflight verdict is intentionally an input to this exact-real state machine.  Lean
does not pretend that it has proved Rust binary32 classification, source compilation,
or scheduler exclusion.  Those are separate evidence layers below.

## 3. Runtime base and candidate identity

The candidate was built from a clean `git archive` of the parent `wayfaring` runtime,
never from its dirty working-tree bytes.

| Object | Identity |
|---|---|
| clean runtime commit | `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72` |
| clean runtime tree | `dbb0c371259e40b00e7e48ab98c400bc6f7f0294` |
| `src/fields.rs` Git blob | `514a5eedcd4de3828f1ef80b5e885c7a591224d3` |
| `src/fields.rs` base SHA-256 | `64509012a9c4616d7778aa10f4fc8d8a99a3f2151cf24a6ce0c27dfd867a677d` |
| `src/parallel.rs` Git blob | `ac62d4f34fec3fa35c73f3fa70432061d57e97bb` |
| `src/parallel.rs` base SHA-256 | `93850e14c2cb0fa3198329ced06dd3af451f56ab202a5c46d31efc48b93837ec` |
| `src/graph.rs` Git blob | `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739` |
| `src/graph.rs` base SHA-256 | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` |
| unified patch SHA-256 | `0d3d43794c4311ba5e84393ba185a495f46b5349383ddd070d9054272eb292a1` |
| derived `src/fields.rs` SHA-256 | `15a576015c1a81e599c4c6c05e5b7e85617d44477251cd0bbc173c2fa72c5e1e` |
| derived `src/parallel.rs` SHA-256 | `a2298732c3a304a015128c660f12403de265587ffe0d9678a71f834eacb90edc` |

`engine_projected_pair_adapter.patch` changes only `src/fields.rs` and
`src/parallel.rs`: 352 insertions and 11 deletions.  `git apply --check` succeeds
against the clean archive.  There is deliberately no candidate runtime commit or Git
tree: creating or promoting one belongs to a separately leased runtime worktree and an
independent integration decision.  The stable candidate identity here is the base
tree plus the patch hash and the two derived full-source hashes.

## 4. Candidate implementation

### Coupling transaction

The patch adds `CouplingField::apply_projected_reciprocal_batch`.  Before any write it
checks:

- non-empty batch and all slice/field shapes;
- finite ordered total-coupling rails;
- in-range, non-self, involutive reverse ownership over the complete active prefix;
- finite slow, fast, and proposed delta inputs;
- exact raw-word equality of slow, fast, and delta across each reverse pair;
- finite `fast + delta`, `slow + updatedFast`, projected total, stored residual, and
  visible post-total.

It plans each undirected pair once.  Only after every pair validates does it store the
same `planned_fast` word into both directed halves.  It returns one of:

```text
Rejected(reason)
AppliedUnchanged { pairs }
AppliedChanged { pairs, changed_pairs }
```

The rejection reasons are `EmptyBatch`, `Shape`, `Bounds`, `ReverseMap`,
`NonFiniteInput`, `SlowAsymmetry`, `FastAsymmetry`, `DeltaAsymmetry`, and
`NonFiniteIntermediate`.  Exact bit equality deliberately rejects `+0.0/-0.0` delta
asymmetry instead of silently weakening the pair premise.

### EP callsite and telemetry

The patch replaces the independent scalar write loop with
`ep_commit_projected_deltas`.  That helper builds the reverse map, invokes the batch
transaction once, and then derives telemetry from its typed result:

- rejected: all active fired flags remain false, updates do not increment, rejection
  count increments;
- applied unchanged or changed: all active flags become true and updates increments;
- the last disposition is exposed separately; `None` means the current step never
  reached the write boundary.

The old `apply_dk_fast(e, dk)` call is removed only from this EP callsite.  Other
writers are not silently redirected by the candidate.

## 5. Clean-archive and portable checks

The patch was applied only in a temporary clean archive.  With Rust 1.90.0
(`1159e78c4747b02ef996e55082b704c09b970588`, LLVM 20.1.8) and Cargo 1.90.0:

| Check | Result |
|---|---|
| `git apply --check …/engine_projected_pair_adapter.patch` against clean base | pass |
| `cargo test --locked --no-default-features --lib projected_pair -- --nocapture` | 5 passed, 0 failed |
| `cargo test --locked --no-default-features --lib` | 432 passed, 0 failed, 0 ignored; 14 existing warnings |
| `lake env lean Foundation/Rung0_Substrate/EngineProjectedPairAdapter.lean` | pass |
| portable opt0/opt3 candidate witness | byte-identical pass |
| ten source mutants at both opt0 and opt3 | all killed |

The portable certificate compiles a standard-library-only harness whose marked
transaction method, disposition enums, and EP helper are byte-cross-checked against
the unified patch additions.  Its fixed witness covers:

- a safe two-pair changed commit and exact reciprocal result words;
- a safe applied-but-unchanged transaction, preventing an always-change oracle;
- rail-hidden fast asymmetry;
- slow and delta asymmetry, including signed-zero asymmetry;
- a valid first pair followed by a late invalid second pair, proving no early commit;
- stored NaN and finite-operand overflow;
- missing reverse, shape, and bounds rejection;
- rejected telemetry followed by a safe applied transaction.

The ten killed mutants disable each component guard, disable projection or overflow
checking, commit early, commit only one half, treat invocation as fired, lie about the
changed disposition, or disable finite-input preflight.  Both compiler profiles must
produce a changed witness for every mutant.

## 6. Preserved formatting failure

`cargo fmt --all -- --check` is not green on the exact clean base: it exits 1 and emits
2,796 `Diff in` sections (2,265,926 output bytes, SHA-256
`58c5a924fc1f02913e65af3b96f8962dcd624bcffd0dfe84f22cb4d4621274c7`).
The candidate archive also exits 1 with 2,807 sections (2,258,250 bytes, SHA-256
`a4b23db0dcfe0d3c93921a2b62a9877b1d29369b4adcf4fa011dcd0a2494ae93`).

The failure is preserved rather than erased by reformatting thousands of unrelated
clean-base lines.  The candidate therefore passes compile/test/conformance checks but
does **not** claim a green repository-wide formatting gate.  An integrator must decide
whether to accept existing style, format only reviewed candidate hunks, or schedule a
separate base-wide formatting change.  This is a known handoff item, not hidden polish.

## 7. Remaining assumptions and gaps

This candidate still assumes or leaves open:

- `build_reverse_edge_map` correctly derives endpoint-reversed pairs; the transaction
  rechecks range/involution/ownership but not graph endpoints itself;
- the engine's active prefix is the intended complete transaction domain;
- no competing EP/CLR/homeostatic/overlay writer mutates `K_fast` across the isolated
  window;
- update telemetry counts an applied transaction, including a valid unchanged one;
  changed pair counts live in the typed disposition;
- the clean-archive full-suite result is a recorded local observation, not replayed by
  the portable certificate without the parent crate;
- the repository pins `Cargo.lock` but not a Rust toolchain file;
- no Rust-to-Lean refinement theorem proves the validator implements the exact-real
  preflight premise for all binary32 inputs.

Most importantly, the candidate validates the write boundary, not the learning
signal.  It does not establish correct free/nudged measurement, settle completion,
finite-depth error, frozen forbidden channels, retention, capacity growth, temporal
credit, agency, language competence, consciousness, or a living mind.

## 8. Next legal action

An authorized runtime owner may, in a separately leased clean runtime worktree:

1. require the exact base commit/tree and three source-object identities above;
2. run `git apply --check`, apply the content-pinned patch, and confirm the two derived
   full-source hashes;
3. rerun the focused and full no-default-feature library suites plus the portable
   certificate and current-writer rejection controls;
4. resolve the known formatting gate explicitly;
5. obtain independent runtime review and commit/receipt that same object;
6. only then call it production integration.

After same-object integration, the next scientific rung is typed settle-exit evidence:
freeze competing writers, label tolerance/plateau/max-depth exits, and measure the
per-sign finite-depth contrast error against the already proved derivative object.
Continual retention and language remain later rungs.

## 9. Foundation reproduction

From the Foundation root:

```bash
lake build Foundation.Rung0_Substrate.EngineProjectedPairAdapter
python3 certs/finite_gibbs_ep/engine_projected_pair_adapter/engine_projected_pair_adapter_cert.py
```

These commands are wired as CI gate 3.4.4.  A passing token is
`ENGINE-PROJECTED-PAIR-ADAPTER-CANDIDATE-PASS`; “candidate” and “not production
integration” are part of the evidence boundary, not decorative caveats.
