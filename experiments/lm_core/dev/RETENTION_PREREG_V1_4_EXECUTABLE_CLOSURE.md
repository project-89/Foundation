# RETENTION PREREG — v1.4 EXECUTABLE CLOSURE (2026-08-09)

This document amends the unresolved execution clauses of v1, v1.1, v1.2, and
v1.3 by a new commit. It does not edit, replace, or reinterpret their preserved
bytes. The predecessor identities at the authoring base are:

| document | SHA-256 | bytes |
| --- | --- | ---: |
| `RETENTION_PREREG_V1.md` | `3ff27010cce8a23d7980f468e9bd2cbb7b2d069d01ac86277fb465d54f5b4af0` | 7002 |
| `RETENTION_PREREG_V1_1_CARRIER_AMENDMENT.md` | `2f4f1180747bc30eabca77b8aff163bfd63813a523c6c05cda238b607b1e9e9f` | 5372 |
| `RETENTION_PREREG_V1_2_EXECUTABLE_AMENDMENT.md` | `6167e895f30b56c73fdb3925c3aaf37bc5fc4a2952c6a7453bc1603e88a04095` | 6901 |
| `RETENTION_PREREG_V1_3_STATIC_AMENDMENT.md` | `c42f97c0604b6cdb8608249b99007120f2871497798a0f6edeb3e72937754639` | 5941 |

This commit must contain this file alone. No runner, implementation, fixture,
pilot, or scoring-seed execution may precede it.

## 0. Authority, custody, and ceiling

The authoring authority is Foundation commit
`3c13d210e8b7f0eecfd1400e592dd1dace81caf0`, tree
`db6924b4be045cd34eee1c0f90475cc8389270a0`. The command-center context receipt
is `cd9fafb68396d16a84d8438c0c41cf7220914bd227b32fbe61808d998322c0a1`,
execution ID `019fe8ce-3399-7e63-9f5a-3d433ba71477`, and active work-claim
receipt `20260809T232129Z-LMEXP-0001-e92bd94a` under session
`20260809T231735Z-codex-retention-builder-v1-4-5a1f8234`.

The claim receipt is ephemeral coordinator custody by current design. It does
not create a repository event or a durable `claimed` queue state, and no such
state is asserted here. The repository work item remains `ready` while the
content-bound ephemeral claim prevents duplicate active work.

The only scientific question is:

> Does one bounded, sparse, static write into reciprocal nonnegative `K` store
> six associations and support `K`-plus-cue recovery after a witnessed
> `D = 200` BODY delay?

The maximum possible result is a **development demonstration** of bounded
static associative storage. Independent validation remains `not_reviewed`,
integration remains `not_integrated`, every gate/rung credit remains false, and
the result cannot establish active working memory.

The following predecessor clauses are retired from this experiment rather than
silently inherited: the `D = {50, 200, 800}` sweep; maintenance and every
`ACTIVE_K_RETENTION` outcome; K-order contamination; the one-cell corruption
probe; SU(2), frame, sequence, or plan memory; pooled p-values, confidence
intervals, or IID claims; and exclusion of nonconverged trials. Each requires a
separate preregistration if revisited.

## 1. Frozen cohort and scoring unit

- Root seeds are exactly `1618033`, `2718281`, and `1414213`.
- `N = 24` sites and `P = 6` associations.
- Each seed has exactly 120 trials: exactly 20 trials for each class `0..5`.
- The seed, not an individual trial, is the scoring unit.
- BODY seeds `271828`, `3141593`, and `6180340`, and old seeds `1729`,
  `20260805`, and `104729`, are burned and excluded from scoring.
- No scoring root seed may be touched before the implementation bytes and exact
  command are frozen. Any premature use burns the entire three-seed cohort and
  requires a new versioned preregistration.
- There is no resampling, replacement, tuning, early stopping, or optional arm.

## 2. Frozen keyed randomness

All pseudorandom values come only from `KeyedRNGFactory` with algorithm ID
`lm-core-sha256-seedsequence-pcg64dxsm-v2`. Every stream uses arm
`retention_static_k_v1_4_common`, episode `0`, replicate `0`, and sample `0`.
The complete, disjoint key allocation is:

| object | organ | component | operation |
| --- | --- | --- | --- |
| `K0` plus the single BODY initial state | `BODY` | `C0` | the existing `derive_instance` operations `substrate_runtime_coupling` and `substrate_initial_phase` |
| 55-pair write mask | `RETENTION` | `C2` | `retention_v1_4_write_mask_55` |
| correct six-pattern bank | `WORLD` | `C2` | `retention_v1_4_correct_pattern_bank` |
| independent wrong-content bank | `WORLD` | `C2` | `retention_v1_4_wrong_pattern_bank` |
| 120 cue-index masks | `WORLD` | `C4` | `retention_v1_4_cue_masks_120` |
| balanced class schedule | `WORLD` | `C4` | `retention_v1_4_class_schedule_120` |

`K0` and the single BODY initial phase are obtained together from the existing
`u1_causal_seam.derive_instance(..., nodes=24)` call with precisely the key
coordinates in the first row. No other RNG exists in the protocol.

The correct and wrong banks are independently drawn row-major `float64`
uniformly on `[-pi, pi)`, each with shape `(6, 24)`. The write mask and all cue
masks are generated without a class or target as input. The pair universe is
the lexicographically sorted list of the 276 unordered pairs `(i,j)`, `i < j`;
the mask stream selects exactly 55 without replacement. Each cue mask is eight
distinct site indices, sorted ascending. The class schedule is a keyed
permutation of the multiset containing exactly 20 copies of every integer
`0..5`. The same 120 schedule/cue pairs are used, in the same order, by every
arm for a seed.

## 3. Frozen reciprocal nonnegative write

`K0` must be finite `float64`, symmetric, entrywise nonnegative, and exactly
zero on the diagonal before any write. On the selected 55 unordered pairs, the
correct raw Hebbian matrix is

```text
H_ij = (1/6) * sum_{p=0}^5 cos(xi[p,i] - xi[p,j]).
```

It is mirrored symmetrically, is zero on the diagonal, and is zero on every
unselected pair. `H^w` is constructed identically from the independent wrong
bank on the same mask. Define

```text
U  = H   / ||H||_F
Uw = H^w / ||H^w||_F

c(V) = min(
  0.25 * ||K0||_F,
  0.10 / max_ij |V_ij|,
  min_{i<j : V_ij < 0} K0_ij / (-V_ij)
)
```

where the last minimum is `+infinity` when its index set is empty. Then

```text
a_max = min(c(U), c(Uw))
a     = nextafter(a_max, 0.0)
K     = K0 + a * U
Kw    = K0 + a * Uw.
```

Using the common `a` makes the correct and wrong writes equal in Frobenius
norm. There is no Gaussian corruption. `K0` is the exact carrier-erasure/no-
write arm; `Kw` is the equal-dose wrong-content specificity arm.

Before any BODY step or read, the run aborts as `RUN_INVALID`, without
resampling, if either raw norm is zero or nonfinite; any input or output is
nonfinite; `a <= 0`; either write touches other than exactly 55 unordered pairs
at `|delta K_ij| > 1e-12`; symmetry, exact zero diagonal, or entrywise
nonnegativity fails; `||delta K||_F <= 0.25||K0||_F` fails; or
`max|delta K_ij| <= 0.10` fails. Both correct and wrong writes are checked
independently. All comparisons are on the computed `float64` values; no
tolerance may be added except the frozen `1e-12` touch threshold.

## 4. Witnessed BODY delay and static-carrier boundary

For each root seed there is exactly one read-parented, 200-step BODY Euler
trace under the correct `K`. Its step size is exactly

```text
h = 0.5 / u1_causal_seam.gradient_lipschitz_bound(K, 24).
```

Every step reads the exact `K` bytes and the preceding BODY phase, and the
successor is parented on both reads. `K` must remain byte-identical from its C2
seal through the C4 read. `K0` and `Kw` coexist unchanged through the same
protocol clock; redundant BODY traces are forbidden. Thus only three physical
delay trajectories are integrated in the whole cohort.

The trace witnesses that BODY continues to evolve while the static carrier is
held. It cannot make `K` stronger. A positive outcome therefore means static
associative storage survived concurrent BODY evolution; it does **not** mean
active maintenance, working memory, sequence memory, or a living refresh law.

## 5. Reader and evaluator separation

A reader receives only its arm's coupling matrix, the eight cue indices and
their target phases, and frozen decoder constants. It may never receive the
root seed, class, correct or wrong pattern bank, truth, terminal evaluator,
BODY trace, RNG descriptor, stream ID, or RNG metadata. The decoder module may
not import the evaluator module.

### R-FUNCTIONAL (primary)

Initialize the eight cue sites to the supplied cue phases and clamp them for
the full read. Initialize all 16 unseen sites to exactly `0.0`. Use synchronous
Euler updates of the unseen sites only, with no phase wrapping and step size
`h = 0.5 / gradient_lipschitz_bound(K_arm, 24)`. After each applied step, stop
when the maximum absolute unseen-site update is `< 1e-10`, or after exactly
5000 applied steps, whichever occurs first. A 5000-step nonconverged trial is
retained and scored incorrect; it is never excluded.

### R-DIRECT (secondary)

For each unseen site `i`, compute only

```text
z_i = sum_{j in C} K_arm[i,j] * exp(1j * cue_j)
prediction_i = atan2(imag(z_i), real(z_i)).
```

`atan2(0.0, 0.0)` is defined to return `0.0`. This reader has no fitted state.

### Terminal evaluator

A separate WORLD evaluator receives a reader's 16 unseen predictions, the
sealed correct bank, the scheduled class, and the unseen-site mask. It computes
the mean cosine similarity on the 16 unseen sites against each of the six
correct patterns and returns the smallest-index `float64` argmax. Cue sites are
never scored. Only the terminal evaluator compares the prediction with the
scheduled truth class; no score or truth descends back into any state.

## 6. Exact arms

All five arms use all 120 identical class/cue trials for every seed:

1. correct `K`, R-FUNCTIONAL (primary);
2. correct `K`, R-DIRECT (decoder control);
3. `K0` carrier-erasure/no-write, R-FUNCTIONAL;
4. the final phase snapshot of the correct-`K` BODY trace, read directly with
   no cue or coupling read at scoring;
5. wrong-content `Kw`, R-FUNCTIONAL.

The theta-snapshot prediction is the final 24-site BODY phase restricted to
the same 16 unseen scoring sites; it is passed straight to the terminal
evaluator. It is not initialized, settled, or decoded using the cue. Only arm
1's three per-seed BODY traces are time-integrated; every other trial reads an
unchanged static object.

## 7. Seed-level deterministic gates

There are no p-values, confidence intervals, pooled-binomial tests, or IID
claims. Counts are evaluated separately for each root seed. Nonconverged
R-FUNCTIONAL trials count as incorrect. If any functional arm has at least 7
nonconverged trials for any seed, the result is inconclusive before accuracy
interpretation.

For **each** of all three seeds:

- correct-`K` R-FUNCTIONAL successes must be at least `60/120`;
- `K0` R-FUNCTIONAL successes must be at most `30/120`;
- theta-snapshot successes must be at most `30/120`;
- wrong-content `Kw` R-FUNCTIONAL successes must be at most `30/120`; and
- the absolute difference between correct-`K` functional and direct success
  counts must be at most `18/120`.

Every gate must pass on every seed. No pooled total can rescue a failed seed.

## 8. Total outcome precedence

Exactly one token is emitted, using this strict first-match precedence:

1. `RUN_INVALID` — any structural, budget, custody, regeneration, replay,
   event-grammar, nonfinite, or forgery requirement fails.
2. `READ_NOT_CARRIER_NATIVE` — `K0` or theta has more than 30 successes on any
   seed.
3. `READ_NOT_CONTENT_SPECIFIC` — wrong-content `Kw` has more than 30 successes
   on any seed.
4. `INCONCLUSIVE_NONCONVERGENCE` — any functional arm has at least 7
   nonconverged trials on any seed.
5. `DECODER_SPLIT_INCONCLUSIVE` — functional/direct counts differ by more than
   18 on any seed.
6. `K_DOES_NOT_RETAIN` — primary correct-`K` functional count is below 60 on
   any seed.
7. `K_RETAINS_STATIC` — all preceding conditions are false.

No other token is legal. `ACTIVE_K_RETENTION` is deliberately unexpressible.

## 9. Ownership, grants, and exact event grammar

BODY owns runtime `K`, `K0`, `Kw`, the BODY phase, and their writes. RETENTION owns
the target-independent 55-pair mask, write proposal `delta K`, decoder
identity, and reader outputs. WORLD owns and seals the correct and wrong
six-pattern banks, the class schedule, cue projections, unseen-site masks, and
terminal evaluator/score.

The only cross-organ grants are:

1. WORLD grants RETENTION one C2 read of each sealed pattern bank solely to
   construct its corresponding correct or wrong-content write proposal; each
   grant expires after that proposal.
2. RETENTION grants BODY one C2 read of the write proposal solely to construct
   and seal runtime `K`.
3. BODY grants RETENTION C4 reads of exactly one arm coupling (`K`, `K0`, or
   `Kw`) and, only for the theta control, its final phase snapshot.
4. WORLD grants RETENTION the current trial's eight cue indices/phases at C4.
5. RETENTION grants WORLD the terminal reader output; no evaluator output or
   truth is granted back.

There is no blanket cross-organ grant. In particular, the C2 bank grant is not
available to a reader, and the C4 cue grant contains no unseen coordinate.

For each seed, the append-only trace contains, in causal order:

1. WORLD writes and seals both pattern banks, the 120-class schedule, cue
   projections, and unseen masks.
2. BODY writes `K0`; RETENTION writes the target-independent pair mask.
3. RETENTION reads the correct bank and its mask, then writes `delta K`
   parented on exactly those two reads.
4. BODY reads `K0` and `delta K`, then writes and seals correct runtime `K`
   parented on exactly those reads. The wrong-content proposal and `Kw` follow
   the same parent roles but use the wrong-bank read.
5. BODY writes the single initial phase.
6. Each of exactly 200 delay steps contains one predecessor-phase read, one
   exact-`K` read, and one successor-phase write parented on exactly those two
   reads with roles `previous_state` and `coupling`.
7. At C4, a reader reads exactly its arm coupling, cue projection, and decoder
   identity and writes an output parented on exactly those reads. The theta
   control instead reads only the final BODY phase and decoder identity.
8. At terminal C5, WORLD scores an output with parents exactly the reader
   output, sealed correct truth bank, class schedule entry, and unseen mask.

Scoring is terminal. No state, reader, BODY step, or carrier write descends from
a score.

## 10. Independent replay, semantic walker, and forgeries

Every record is structurally validated and resealed before the independent
checks. Acceptance requires all unmodified controls to pass both:

- regeneration plus numeric replay from the recorded root seed and frozen
  source identities; and
- an independent semantic walker that imports neither the runner nor its
  replay/traversal helpers.

Each of the following fully resealed forgeries must first pass structural hash
validation and then fail regeneration, numeric replay, or the semantic walker:

1. altered runtime `K`;
2. altered unseen truth coordinate;
3. swapped root seed;
4. a non-Euler or Heun BODY successor;
5. a direct truth parent disguised as a coupling or cue parent;
6. a cue exposing any unseen coordinate;
7. correct/wrong arm labels swapped;
8. terminal score or prediction changed;
9. a deleted, duplicated, or reordered event/trial with the chain repaired;
10. a pair mask or `delta K` changed while still satisfying all numeric
    budgets.

The unmodified record is the mandatory passing control. Acceptance of any
forgery, or rejection of the control, yields `RUN_INVALID`.

Replay cannot distinguish a genuinely online execution from an exact offline
reenactment of the same frozen map. Session ownership, the unique process
nonce, lease ordering, and execution custody own that A6 residual; no broader
claim is made.

## 11. Build and execution stop line

After this file's one-file commit, a separate ledger record may bind it. Only a
fresh contract review may authorize implementation. The implementation and
exact command must then be frozen before any scoring seed is touched. No
parameter, threshold, stream key, arm, stopping rule, event parent, or outcome
precedence may be changed to obtain a desired result. This task creates no
runner and executes no scientific number.
