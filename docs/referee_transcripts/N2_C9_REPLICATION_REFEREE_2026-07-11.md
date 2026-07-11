# N2 C9 replication gate — fresh theory referee — 2026-07-11

**Verdict: PASS, for the quarantined theory scout only.**

This review does not promote `LM-N2-C9-THEORY`, authorize a continuation,
declare C9 feasible, count full-N1 basins, or supply N2 steering evidence. The
packet must remain at `scout`. The production/full-N1 gate in
`docs/N2_C9_REPLICATION_GATE_2026-07-11.md` remains closed.

## Independence and exact candidate

I reviewed this in a fresh worktree and branch as packet role
`fresh-n2-theory-referee`. I did not author the Lean additions or design note,
did not reuse an author verdict, and did not run a census, relaxation,
continuation, feasibility grid, or empirical N2 sweep.

The audited integration base was
`d6148acab0ae0edccee55352a55c9488be92320c`. The immutable referee event records
the exact report-bearing reviewed commit. The existing author artifact receipt
is
`20260711T193836Z-LM-N2-C9-THEORY-artifact-48067a0ffd96`; it binds the exact Lean
bytes below to author commit `c4ad60ac42acb70eb9203e431970dac4664ee779`.
Those bytes are identical in the audited integration tree.

| Object | Git blob | SHA-256 |
|---|---|---|
| `Foundation/Rung0_Substrate/CycleWinding.lean` | `7a59bd29ef7fa510d7234f2b37e6afdcd573e62d` | `6395b9e66d82c8feba44eca423a6305d649ad64d022ed1ba5281dfd60186498b` |
| `docs/N2_C9_REPLICATION_GATE_2026-07-11.md` | `4548651d1dd4aaf76d763c9767f9972df86f52da` | `83815f0a6c97556f9ce73d869dc27b2794dfb29e91634a6c4df7fee696b2ab0f` |
| `experiments/ep_kuramoto/binding_by_relaxation.py` | `8fa3bef1cc4e35032e98fed72856066da7d61ff0` | `ac5bdac23ba1926c0d762de96b429b0ca03e43a3a30f9ad17c8dcc7e808016ce` |
| `experiments/ep_kuramoto/edge_memory_v2.py` | `01439bbb37ff81781fc659e69179c3d83263a2ac` | `3c5f4c571058ca37c4139d1f8a6dec7c5b3dbf9aaddfe717de63b322f02f3422` |
| `experiments/ep_kuramoto/n2_steering.py` | `1a782e6e100419b9cceceab66a6a3496c432fb1a` | `dfc8de9360dc891a0dd8a9ff0c82543ffe64f2f65e1acccd347f9d30850f4ab6` |
| `program/packets/LM-N2-C9-THEORY.json` | `e2330079eadaf4deea6f36796562e41ded769b2c` | `7228fd8c35149d958654506c5030dd23ef5d8df62f99552dda95482c00f9de30` |
| `program/claims/LM-N2-STEERING.json` | `ea0457cc14266b40fbd0632fa0ddf455ac334f55` | `416f6d9c980e3bb093c90d4d2d5647e7fc99030680220a6d0d512f6d2011b139` |
| `program/events/20260711T193836Z-LM-N2-C9-THEORY-artifact-48067a0ffd96.json` | `61178423a5511342b48ce50e2f7a9ffddee590eb` | `53eb4339a297ae0d7519bc284942b54ce8cf46aac9b71224a80e2adf565dfba0` |

## Findings

### F1 — the replicated finite count is correct

`C9ScalarStrictBranch` is the subtype of the already disclosed four-element
uniform analytic list. `C9ReplicatedStrictBranch := Fin 3 ->
C9ScalarStrictBranch` therefore has exactly `4^3 = 64` elements. The diagonal
filter requires every channel to equal channel zero and has four elements. Its
finset complement has 60. Lean kernel-checks all three equalities by `decide`:

- `c9ReplicatedStrictBranches_card = 64`;
- `c9ReplicatedDiagonal_card = 4`;
- `c9ReplicatedOffDiagonal_card = 60`.

An independent integer/product enumeration returned strict indices
`[-1, 0, 1, 2]`, product count 64, diagonal count 4, and off-diagonal count 60.

This is an exact count of the product of the four disclosed **uniform analytic
branches**. It is not a formal completeness theorem for every stationary root
of the concrete source energy, and it is not a 64-basin claim. That distinction
is load-bearing.

### F2 — the 10-by-10 coordinate partition is exact

The flattened `Fin 100` definitions partition by row and column exactly as the
source site map does:

- row 0, columns 0..2: 3 clamped entity-band coordinates;
- rows 1..9, columns 0..2: 27 free constraint-band coordinates;
- every row, columns 3..9: 70 background coordinates.

Lean proves each cardinality, pairwise disjointness, and union with
`Finset.univ`. Independent enumeration returned `3 + 27 + 70 = 100`, full
coverage, and no pairwise overlap.

### F3 — the committed source really has three independent constraint channels

`B_BAND = 3`. `site_map_for` places the three entries of each variable band in
columns 0, 1, and 2 of its assigned row. `build_scaffold` loops over
`range(B_BAND)` and connects `si[m]` only to `sj[m]`; it creates no cross-channel
constraint edge. For C9, the zero-offset `E--V1` attachment plus nine ring edges
therefore produce 10 constraints per channel and 30 nonzero constraint bonds at
`K_int = 0`.

The deterministic source audit found all 30 nonzero bonds channel-preserving
and found no background coordinate incident to a nonzero bond.

### F4 — the torus edge normalization correction is real

`edge_memory_v2.lattice_neighbors(10)` adds the right and down neighbor of every
site. It returns 200 bonds, 200 distinct unordered pairs, and no self-loop.
Thus every undirected nearest-neighbor edge of the `10 x 10` torus occurs once.
At `K_int = 0`, `build_scaffold` retains those array entries with weight exactly
zero.

The statement in `n2_steering.py:500-502` that each undirected bond occurs twice
is stale. The replication-gate note correctly rejects that comment as an energy
or Hessian normalization source.

### F5 — the kernel theorem is correct and deliberately conditional

`matrixMulVec_not_injective_of_zeroColumn` constructs a nonzero coordinate
basis vector and proves that a zero matrix column sends it to zero.
`c9BackgroundBasis_mem_hessianKernel` applies that calculation to every
background coordinate under the explicit `hflat` premise.
`c9ZeroMediumHessian_not_injective` selects background coordinate 3 and proves
non-injectivity under the same premise.

The concrete physical premise is not smuggled into Lean: no theorem derives
`hflat` from the production energy, edge arrays, or `K_int = 0`. The committed
source audit supports the premise structurally—background sites have zero
nonzero-edge incidence—but a source-to-energy-to-Hessian theorem remains open.
The design note says so explicitly.

### F6 — the NO-GO is conservative and correctly preserved

The packet and claim remain frontier/scout records. They do not cite the new
nodes as C9 feasibility or N2 evidence. The gate correctly blocks a production
continuation because:

1. the full zero-medium endpoint has 70 structurally flat background
   directions;
2. a four-diagonal initialization omits 60 disclosed off-diagonal products;
3. positive medium can lift, merge, destroy, or create roots, which the endpoint
   count does not control; and
4. a sampled high chord is an upper bound on a path's height, not the required
   lower escape barrier.

The next lawful design still needs a nonsingular starting object, checked
branch/event handling, a completeness or lawful-quotient rule covering at least
the 64 disclosed products, full-energy strict-root and decoder certificates,
and a safe-direction lower-barrier theorem on those same roots.

## Hostile scope checks and non-blocking warnings

- **R1 — do not silently upgrade 64 into a complete root inventory.** Lean
  proves the finite product of the four disclosed uniform branch indices. It
  does not construct a concrete `Fin 9` stationary point and does not classify
  every nonuniform stationary solution of the concrete source energy. Future
  preregistration must say “the 64 disclosed uniform products” unless a separate
  completeness theorem is supplied.
- **R2 — zero-medium singularity is formal only after `hflat`.** The present
  source inspection makes `hflat` compelling, but production promotion requires
  the exact energy/Hessian bridge rather than treating the generic matrix lemma
  as that bridge.
- **R3 — stale double-count comment remains in retired code.** It is identified
  and does not affect executable energy, but any later reuse must correct it or
  bind normalization directly to `lattice_neighbors` output.

These warnings do not weaken the conservative NO-GO and are not grounds to run
or promote the scout.

## Commands and results

```text
lake build Foundation.Rung0_Substrate.CycleWinding
  PASS — 8498 jobs; only the pre-existing Kuramoto deprecation warnings.

lake exe gen_views
  PASS — generated registry remains current; the six new nodes are `proven`,
  `sorry: false`, with axiom basis `[propext, Classical.choice, Quot.sound]`.

./foundationctl check --strict
  PROGRAM CHECK PASS: 26 claims, 9 packets, 95 events, 18 organs, 186 Lean nodes

./foundationctl render --check
  PROGRAM VIEWS CURRENT

git diff --check
  PASS

shasum -a 256 <the eight reviewed objects>
git ls-tree -r HEAD -- <the eight reviewed objects>
  PASS — hashes and blobs match the identity table above.
```

The independent deterministic source check was executed with the repository's
NumPy-capable Python, imported the three committed source modules, constructed
only the C9 graph at `K_int = 0`, and performed no relaxation or sampling. Its
result was:

```text
{'strict_q': [-1, 0, 1, 2], 'product': 64, 'diagonal': 4,
 'off_diagonal': 60, 'torus_edges': 200,
 'torus_unordered_unique': 200, 'torus_self_loops': 0, 'n_sites': 100,
 'constraint_edges': 30, 'clamped': 3, 'free_band': 27,
 'background': 70, 'partition_total': 100, 'pairwise_disjoint': True,
 'background_incident_nonzero': 0, 'channel_preserving': True,
 'nonzero_weights': [2.0], 'zero_torus_weights': True}
```

## Decision

PASS the exact formal/source-identity correction as a scout-level negative
gate. Keep `LM-N2-C9-THEORY` at `scout`. Do not open a production/full-N1 N2
packet until the two named obligations—nonsingular homotopy/completeness and a
safe lower-barrier theorem—receive their own preregistration and fresh review.
