# Clean-Engine Projected Writer Rejection

Date: 2026-07-17

Lane: Living Mind / BODY → LEARNING substrate bridge

Verdict: the pinned clean `apply_dk_fast` method and its `ep_window` callsite are
**rejected as an implementation of the projected reciprocal transaction contract**.
This is a narrow source-boundary verdict, not a claim that the whole engine is broken
and not evidence of a living mind.

## 1. Ladder position

The machine-readable Living Mind inventory in this Foundation worktree still names 18
organs and 77 interfaces while all 54 experiment rungs remain open.  The names are an
architecture inventory, not demonstrated cognition.  The finite-Gibbs Lean theorem,
its executable two-state mirror, and the standalone projected reciprocal candidate
remain below LEARNING-2: none identifies the current deterministic finite-depth runtime
with the Gibbs object.

The previous slice established a conditional transaction contract: validate the whole
reverse pair, plan once, project the physical total, commit the same planned result to
both halves, and expose rejected/applied/changed disposition.  The smallest next
question was therefore binary: do the actual clean writer bytes satisfy that boundary?

They do not.  Recording that rejection removes a false bridge from the ladder instead
of building a larger experiment on it.

## 2. Exact source objects

The parent `wayfaring` repository was inspected read-only with `git show`, not through
its dirty working-tree files.  At the final source audit its moving branch pointed at
commit `c049d9f8e6f8600f42eee8b562186df57911f277`; the stable evidence identity is the
following clean Git objects and byte hashes:

| Clean source path | Git blob | SHA-256 of full blob |
|---|---|---|
| `06_intelligence/coherence_lattice/lattice_engine/src/fields.rs` | `514a5eedcd4de3828f1ef80b5e885c7a591224d3` | `64509012a9c4616d7778aa10f4fc8d8a99a3f2151cf24a6ce0c27dfd867a677d` |
| `06_intelligence/coherence_lattice/lattice_engine/src/parallel.rs` | `ac62d4f34fec3fa35c73f3fa70432061d57e97bb` | `93850e14c2cb0fa3198329ced06dd3af451f56ab202a5c46d31efc48b93837ec` |

Two minimal clean excerpts are archived in the Foundation-owned Rust harness:

- the 15-line `apply_dk_fast` method, SHA-256
  `ede73871604ff138fe4eb079189f15d38c4b06dd649cf15eaa7e66709f1621e6`;
- the seven-line `ep_window` write/telemetry callsite, SHA-256
  `1b5bf7aeaed091442afb53cf0707bbd396d923adaf34e9967bd894da3d2fa67b`.

The certificate hard-fails if either excerpt changes by one byte.  It compiles the
method in a minimal carrier.  The callsite is hash-checked provenance but is not built
as part of the parent crate.  No file in the parent repository or another worktree was
edited.

## 3. Contract mismatch at the boundary

The current method:

1. accepts a scalar call when only `dk.is_finite()` is true;
2. mutates one `k_fast[e]` in place;
3. reconstructs and clamps `k_slow[e] + k_fast[e]`;
4. stores the clamped total as a fast residual relative to `k_slow[e]`;
5. silently returns unit when the delta is non-finite.

The clean `ep_window` callsite loops over every directed edge independently.  After
each call it marks the edge fired, then unconditionally marks the window fired and
increments update telemetry.  It cannot distinguish applied, unchanged, or rejected
because the scalar method returns no disposition.

This leaves five semantic gaps below any question about gradient quality:

- no whole-pair preflight or atomic rollback;
- no componentwise reciprocity premise before a rail erases information;
- no validation of stored fields or arithmetic intermediates;
- no typed applied/skipped/rejected result for fired-mask semantics;
- no pair-owned result that prevents the two directed halves from diverging.

## 4. Kernel-checked exact-real countermodels

`Foundation/Rung0_Substrate/EngineProjectedUpdateRejection.lean` proves two concrete
counterexamples.

### Rail-hidden asymmetry

With rails `[0,10]`, equal slow components `0`, and fast components `20` and `30`, the
visible clamped totals are both `10`.  A common finite delta `-15` passed independently
through the current scalar arithmetic produces reconstructed totals `5` and `10`.

Therefore equality of already-clamped totals is insufficient to infer that a common
write preserves reciprocity.  Componentwise equality or a single pair-owned state is
required.

### Silent half-pair skip

Both halves begin at `1/2`.  One scalar call accepts `-1/8`; the reverse call silently
skips.  The final values are `3/8` and `1/2`.  Without pair-atomic preflight and
rollback, a scalar finite guard cannot support a pair-preservation theorem.

These are exact-real structural countermodels.  Lean does not model Rust binary32,
NaN, infinity, compiler optimization, or the parent runtime in this module.

## 5. Compiled binary32 witnesses

`engine_projected_update_rejection.rs` contains the exact method excerpt and a minimal
standard-library-only `CouplingField`.  Its fixed harness exposes:

| Witness | Current behavior | Required transaction behavior |
|---|---|---|
| Rail-hidden components `20/30`, common delta `-15` | pre totals `10/10`; post totals `5/10` | reject asymmetric raw pair before writing |
| Equal `0.5/0.5`, deltas `-0.125/NaN` | first commits `0.375`; reverse stays `0.5` | reject both with no partial commit |
| Stored NaN, finite zero delta | stored result remains NaN | reject non-finite pre-state |
| `f32::MAX + f32::MAX` | finite operands overflow, then infinity is silently clamped to `10` | reject non-finite intermediate |
| Non-finite delta on stored `0.25` | value stays `0.25`, unit return exposes no disposition | return a typed rejection and keep fired telemetry false |

The overflow case matters because checking only the operands is not enough: a finite
binary32 addition can produce infinity.

## 6. Deterministic certificate and negative controls

`engine_projected_update_rejection_cert.py` is Python-standard-library-only.  It:

- records both clean full-blob identities as provenance and independently hashes the
  archived method and callsite excerpts;
- compiles the same method carrier with Rust optimization levels 0 and 3;
- requires byte-identical witness output across profiles;
- checks exact raw binary32 words for all five observations;
- plants one-byte source-drift controls for both pinned excerpts and requires the hash
  gate to catch them;
- runs an independent strict pair-preflight rescue oracle, which must reject the four
  unsafe cases but accept a finite reciprocal `0.5 - 0.125` pair.

The accepting rescue case prevents an always-reject checker from passing.  There is no
RNG, learned threshold, stochastic arm selection, or post-hoc metric choice.  A passing
certificate ends with the deliberately explicit token:

```text
CURRENT-ENGINE-PROJECTED-WRITER-REJECTED-PASS
```

“PASS” means the rejection evidence reproduced; it does not mean the current writer
passed the transaction contract.

## 7. Evidence boundary

This slice establishes only that:

1. two structural countermodels are kernel checked over exact reals;
2. the exact clean scalar method reproduces corresponding binary32 failures in a
   self-contained compiled carrier;
3. the clean callsite bytes show independent directed-edge calls and unconditional
   fired/update telemetry;
4. a stricter pair boundary distinguishes all unsafe controls from one safe pair.

It does **not** establish:

- that every call to `apply_dk_fast` is unsafe or that the whole runtime is invalid;
- a full build, test, or refinement proof of `lattice_engine`;
- an IEEE-754 semantics or Rust compiler theorem inside Lean;
- correctness of the EP measurement, settling schedule, gradient, or writer exclusion;
- closure of BODY-2, LEARNING-1, LEARNING-2, or any architecture rung;
- retention, continual capacity growth, temporal credit, agency, language competence,
  consciousness, or a living mind.

Language is absent from this slice.  It remains a learnable/removable dynamical
interface, not presumed intelligence.

## 8. Next rung

The next uncertainty-reducing implementation is now sharply specified: in a separately
leased runtime worktree, introduce one isolated production adapter that performs total
preflight, verifies exact reverse-pair/component premises, plans each pair once, rejects
all non-finite intermediates, commits atomically, and returns typed
rejected/applied/changed disposition that drives fired-mask telemetry.  Archive its
exact clean bytes and require the existing positive projected-transaction battery plus
these rejection controls to run against that same object.

Only after that adapter passes should the ladder spend evidence on finite-depth settle
error, competing-writer exclusion, or continual retention.

## 9. Reproduction

From the Foundation root:

```bash
lake build Foundation.Rung0_Substrate.EngineProjectedUpdateRejection
python3 certs/finite_gibbs_ep/engine_projected_update_rejection/engine_projected_update_rejection_cert.py
```

The same commands are wired as CI gate 3.4.3 before strict program-graph validation.
