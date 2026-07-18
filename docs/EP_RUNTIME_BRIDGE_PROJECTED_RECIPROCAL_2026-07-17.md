# Projected Reciprocal Update: One Honest Transaction Carrier

Date: 2026-07-17  
Lane: Living Mind / BODY → LEARNING substrate bridge  
Object: one isolated projected `K_fast` write, not a learner or mind

## 1. Repository state before this slice

The machine-readable architecture is
`program/architecture/living_mind.json`, version
`3.5.1-scout-profile-semantic-seal`. It contains 18 named organs and 77 named
interfaces. The organs are WORLD, BODY, LEARNING, EAR, BINDING, RETENTION,
SEPARATION, MOUTH, WIRE, N2, TEMPORAL, ARCHIVE, HOMEOSTAT, THOUGHT, AGENCY,
LANGUAGE, PI, and ANALOG.

That is an inventory, not a demonstrated living system. All 54 experiment rungs are
still explicitly `open`. In particular:

- LEARNING-1 asks for the exact finite-temperature Gibbs identity and deterministic
  gradcheck;
- LEARNING-2 asks whether finite-depth engine updates match centered gradients while
  forbidden channels are off;
- LEARNING-3 asks for continual acquisition with retained old competence and growing
  capacity.

The existing Foundation theorem establishes the finite-Gibbs derivative identity. The
finite-Gibbs executable reference checks one concrete carrier. Neither closes even
LEARNING-1 in the architecture registry, and neither identifies the deterministic
zero-temperature runtime settler with the finite-temperature Gibbs object.

Language remains a removable dynamical interface (`LANGUAGE` is
`blocked-on-organs`), not a presumed state space of intelligence. This slice contains
no language input, language output, semantic score, agency decision, world loop, or
mind-level observable.

## 2. Why this narrow slice

The next uncertainty below LEARNING-2 is not another learning curve. It is whether the
smallest proposed parameter write has a coherent state transition at all.

The production path stores a physical coupling as

```text
K_total = K_slow + K_fast
```

and an EP window proposes a local fast-field delta. Before asking whether the measured
contrast is a correct finite-depth gradient, the writer must answer more primitive
questions:

1. Which scalar is projected: `K_fast` or `K_total`?
2. Are both directed halves one bond or two independent writes?
3. What premises make reciprocity survive a rail?
4. Does invalid arithmetic reject the transaction or silently skip one edge?
5. Which blocks may change, and what receipt exposes the write set?

The selected slice therefore supports LEARNING-2 without closing it. It defines and
tests one Foundation-owned standalone transaction candidate. It does not modify or link
the production Rust engine.

## 3. Exact mathematical contract

For a directed half-edge `e`, with inverse temperature `beta > 0`, learning rate
`eta > 0`, and ordered rails `lower < upper`, define

```text
gradient(e) = (cosMinus(e) - cosPlus(e)) / (2 beta)
delta(e)    = -eta gradient(e)
rawFast(e)  = K_fast(e) + delta(e)
rawTotal(e) = K_slow(e) + rawFast(e)
projected(e)= max lower (min upper rawTotal(e))
K_fast'(e)  = projected(e) - K_slow(e)       if active(e)
              K_fast(e)                       otherwise.
```

The bounded object is the reconstructed physical total, not the stored fast residual.
This differs from the earlier finite-Gibbs scalar example, which projects a scalar `K`
directly.

`Foundation/Rung0_Substrate/ProjectedReciprocalUpdate.lean` encodes this source-order
contract over exact reals. Its state requires:

- a total, involutive, fixed-point-free reverse map;
- reverse-closed activity;
- exact componentwise reciprocity of `K_slow`, `K_fast`, `cosMinus`, and `cosPlus`;
- an opaque frozen payload representing every non-writable block.

Lean proves:

- an active reconstructed total equals `projected(e)` and lies within both rails;
- an inactive fast residual is unchanged;
- the output fast residual remains reciprocal;
- frozen payload, topology, activity, slow field, and both measurements are carried
  exactly, so only the fast field is replaced.

These are conditional exact-real theorems. Exact input reciprocity is deliberately
stronger than approximate equality of clamped totals.

## 4. Audited production gaps

The runtime was inspected read-only. The clean source object audited by the independent
formal/runtime review was commit
`16f469589c46948ab15b5cee2a02616f8dd93a09` in the parent `wayfaring` repository:

| File | Git blob | SHA-256 of clean blob bytes |
|---|---|---|
| `lattice_engine/src/fields.rs` | `514a5eedcd4de3828f1ef80b5e885c7a591224d3` | `64509012a9c4616d7778aa10f4fc8d8a99a3f2151cf24a6ce0c27dfd867a677d` |
| `lattice_engine/src/parallel.rs` | `ac62d4f34fec3fa35c73f3fa70432061d57e97bb` | `93850e14c2cb0fa3198329ced06dd3af451f56ab202a5c46d31efc48b93837ec` |
| `lattice_engine/src/graph.rs` | `2f2f3010a0837edf1df23d2ded9bb70e7f7ab739` | `1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06` |

The live parent checkout already had unrelated local modifications, so no working-tree
runtime bytes are evidence here and no parent file was edited.

The audit found these hidden assumptions and missing observables in the current path:

- EP scalar configuration is not validated as finite, positive, and ordered at the
  transaction boundary.
- `apply_dk_fast` checks only whether `dk` is finite. It does not expose a typed
  applied/skipped/rejected disposition or validate all intermediate and post values.
- A skipped non-finite delta can still be followed by fired-edge and update telemetry,
  confusing an attempted write with an applied write and suppressing another writer.
- Reverse-map holes use a sentinel. The current guard can skip missing or inactive
  reverse entries instead of rejecting an incomplete pair map.
- The reciprocity guard is debug-only, approximate, and fail-open for NaN comparisons.
- It checks clamped effective totals rather than exact raw components. Rail saturation
  can hide asymmetric `K_slow`/`K_fast` decompositions.
- Directed halves are updated independently; there is no whole-transaction preflight
  followed by an atomic pair commit.
- Independently recomputed reverse observables are presumed equal without a bit-level
  receipt.
- A full `step()` is too broad a write-set boundary because later CLR/Shannon phases may
  write the same fast field.

A source-level falsifier for the clamped-total guard is:

```text
bounds=[0,10]
slow(e)=slow(reverse(e))=0
fast(e)=20, fast(reverse(e))=30
clamped totals before update: 10 and 10
common delta=-15
clamped totals after update: 5 and 10
```

The precondition appears reciprocal only after information-destroying projection, and
the common update breaks it. Componentwise reciprocity or a single pair-owned state is
therefore a necessary premise for this contract.

## 5. Standalone binary32 candidate

`certs/finite_gibbs_ep/projected_reciprocal_update/projected_reciprocal_update.rs`
is a one-file, standard-library-only Rust program compiled directly with `rustc`. It is
Foundation-owned reference code, not a copy or build of `lattice_engine`.

Its strict token protocol carries:

- raw binary32 words for beta, eta, rails, slow/fast fields, and both measurements;
- node endpoints, a total reverse map, and an active flag per directed half-edge;
- five opaque SHA-256 witnesses for frozen overlay, successor, natural-frequency,
  target/clamp, and readout blocks.

Before producing any output it validates:

- finite positive beta and eta, finite ordered rails, and finite `2*beta`;
- exact token count and canonical raw-word/hash syntax;
- finite fields and measurements in `[-1,1]`;
- in-range non-self endpoints, no duplicate ordered edge, and in-range non-self reverse;
- reverse involution, endpoint reversal, active closure, and exact raw-bit reciprocity
  for slow, fast, and both measurements;
- finite gradient, delta, both additions, projection, residual, and visible post-total.

It plans each undirected pair once. Only after all pairs validate does it render one
complete receipt. Rejection exits nonzero, writes no stdout, and therefore cannot leak
a partial success receipt. The output distinguishes `applied` from `changed`; inactive
pairs are unchanged.

Basic f32 arithmetic is externally checked, not proved in Lean. The receipt preserves
every intermediate word because the later visible total

```text
clamp(round32(K_slow + K_fast'))
```

need not in general be the same raw word as the earlier projected intermediate after
residual subtraction and re-addition.

## 6. Deterministic conformance battery

`projected_reciprocal_update_cert.py` compiles the exact source at optimization levels
0 and 3, runs both binaries, and requires byte-identical receipts. It independently
replays the declared binary32 operation order using raw-word pack/unpack rounding.

The one fixed dyadic acceptance fixture contains four reverse pairs:

| Pair | Active | Gradient | Delta | Projected total | Stored fast |
|---|---:|---:|---:|---:|---:|
| `0↔1` | yes | `1` | `-0.125` | `0.625` interior | `0.375` (`3ec00000`) |
| `2↔3` | yes | `-2` | `+0.25` | upper rail `1` | `0.25` (`3e800000`) |
| `4↔5` | yes | `2` | `-0.25` | lower rail `0` | `-0.25` (`be800000`) |
| `6↔7` | no | hypothetical only | hypothetical only | no commit | original `0.0625` |

The passing local run on recorded Rust 1.90.0 produced identical opt0/opt3 receipts,
rejected 36 invalid inputs in both profiles with no partial stdout, and killed seven
source mutations in both profiles:

- gradient sign reversal;
- missing factor of two;
- disabled total clamp;
- storing projected total instead of the fast residual;
- one-sided reverse-half write;
- updating inactive pairs;
- changing a frozen-block receipt.

Negative inputs cover zero/negative/NaN/infinite configuration, denominator/gradient/
delta overflow, bad rails, non-finite fields, out-of-range measurements, malformed
protocol, invalid topology/reverse maps, asymmetric components, and the rail-hidden
asymmetry falsifier.

There is no RNG, runtime arm selection, or stochastic threshold. Fixture and mutation
selection happened during development without a prior preregistration receipt; this is
a deterministic software conformance battery, not an empirical discovery experiment.

## 7. Evidence boundary

This slice establishes only:

1. a kernel-checked exact-real conditional transaction contract;
2. one content-addressable standalone Rust translation candidate;
3. fixed-domain cross-language binary32 conformance with negative controls and mutation
   kills;
4. an explicit list of current production gaps.

It does **not** establish:

- conformance of current `lattice_engine` bytes;
- an IEEE-754 refinement theorem inside Lean;
- correct finite-depth settling or a small settle error;
- correspondence between deterministic T=0 measurements and the finite-Gibbs theorem;
- scheduler exclusion of overlays, homeostasis, CLR, or other competing writers;
- retention, stability-plasticity, capacity growth, temporal credit, agency, language
  competence, or a living mind;
- closure of BODY-2, LEARNING-1, LEARNING-2, or any other architecture rung.

The local Rust compiler is recorded by the certificate but the repository has no
`rust-toolchain` pin. Therefore the receipt is not claimed to be toolchain-universal.

## 8. Next uncertainty-reducing rung

The next honest rung is not a larger synthetic task. It is a clean same-object engine
adapter with an isolated transaction boundary:

1. stage full configuration, reverse-map, component-reciprocity, and finite-intermediate
   validation before any production write;
2. commit one planned word to both halves and expose typed rejected/applied/changed
   disposition plus fired-mask semantics;
3. structurally restrict the mutator to the active `K_fast` carrier;
4. freeze or separately receipt every competing writer during the EP window;
5. archive exact clean engine source bytes and run the same fixture/mutant battery
   against that object;
6. only then add settle-exit typing and per-sign finite-depth error measurements.

That would reduce the gap to LEARNING-2. It would still not make the system a continual
learner, and it would leave language exactly where it belongs: a later interface a
dynamical system may learn to use.
