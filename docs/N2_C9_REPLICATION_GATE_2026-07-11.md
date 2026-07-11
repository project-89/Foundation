# N2 C9 replication and continuation gate — 2026-07-11

**Status:** proved source-identity correction inside the quarantined
`LM-N2-C9-THEORY` scout. No continuation, sweep, census, feasibility test, or
production/full-N1 packet is authorized by this note.

## What the executable scaffold actually builds

This note binds the theory to the committed N2 source layout, without importing
the old vehicle's basin claims.

- `experiments/ep_kuramoto/binding_by_relaxation.py:135-136` fixes
  `M_VALUES = 5` and `B_BAND = 3`.
- `site_map_for` at `binding_by_relaxation.py:412-423` assigns variable `k` to
  torus row `k`, columns `0,1,2`. For the C9 object the ten variables are
  `E,V1,...,V9`, so their bands occupy exactly 30 sites of the `L=10`, 100-site
  torus.
- `build_scaffold` at `binding_by_relaxation.py:442-456` first imports the torus
  bond list, then executes `for m in range(B_BAND)` at lines 450-454 for every
  constraint. Each abstract C9 constraint is therefore copied independently
  onto scalar channels `m=0,1,2`; there is no constraint edge between channels.
- `edge_memory_v2.py:160-169` constructs the periodic torus by adding only the
  right and down neighbor of every site. Thus each undirected nearest-neighbor
  torus edge is present once. The comment at `n2_steering.py:499-502` saying
  each undirected bond appears twice is stale and must not be used in energy or
  Hessian normalization.
- At the zero-medium endpoint, `K_int=0`, those once-only torus bonds remain in
  the arrays but have weight zero (`binding_by_relaxation.py:445-449`). The only
  nonzero edges are the three replicated constraint copies. Consequently the
  three scalar C9 systems are independent at that endpoint.

This is source identity, not a new empirical model and not permission to run
the old rig.

## Formal branch count

`Foundation/Rung0_Substrate/CycleWinding.lean` already proved that the scalar
anchored C9(w=2) constraint subsystem has the exact strict branch list
`q in {-1,0,1,2}`. The new declarations formalize the source-faithful
three-channel product:

- `c9ReplicatedStrictBranches_card`: `4^3 = 64` independent scalar branch
  assignments;
- `c9ReplicatedDiagonal_card`: exactly 4 assignments have the same `q` in all
  three channels;
- `c9ReplicatedOffDiagonal_card`: the other 60 assignments are off diagonal.

Therefore a continuation design that initializes only the four synchronized
triples is not complete even for the zero-medium constraint endpoint. The
64-count is also not a 64-basin claim: it proves neither survival at positive
medium nor decoder separation, occupancy, a full-energy strict minimum, or an
escape barrier.

## Exact 10-by-10 coordinate partition

The flattened coordinate is `10*row + column`. Lean checks a disjoint partition
with full coverage:

| class | exact coordinates | cardinality |
|---|---|---:|
| hard-clamped entity band | row 0, columns 0..2 | 3 |
| free constraint bands | rows 1..9, columns 0..2 | 27 |
| background | every row, columns 3..9 | 70 |
| total | all `Fin 100` coordinates | 100 |

The packaged theorem is `c9CoordinatePartition_exact`. At `K_int=0` the
constraint energy contains only the first two classes, and the 70 background
coordinates occur in no nonzero bond. The theorem
`c9BackgroundBasis_mem_hessianKernel` proves the conditional matrix statement:
if the corresponding Hessian columns vanish, every background coordinate basis
vector is in its kernel. `c9ZeroMediumHessian_not_injective` then proves the
Hessian map is non-injective.

The conditional premise is deliberately visible. A production energy theorem
must derive the zero columns from its exact once-only edge list and weights; it
may not cite this matrix implication as if the physical premise had already
been checked. For the source layout above the premise is the expected direct
consequence of `K_int=0`, but the concrete full-energy Hessian is not yet in
Lean.

## Continuation no-go

The four diagonal analytic roots cannot lawfully seed a production/full-N1
continuation as presently designed:

1. The zero-medium full coordinate endpoint is singular in 70 background
   directions, so a standard nonsingular implicit-function continuation theorem
   does not start there.
2. The diagonal ansatz covers only 4 of 64 replicated constraint branches. A
   continuation that silently discards the other 60 has no completeness rule.
3. Positive medium couples the three band channels and the background. It can
   lift, merge, destroy, or create stationary roots; the endpoint count alone
   controls none of those events.
4. A high sampled chord remains only an upper bound on the minimum-energy path.
   It cannot certify the lower escape barrier required to promote distinct
   basins.

No production/full-N1 packet may open from this scout until a fresh design and
referee establish both:

- a **non-singular homotopy and completeness rule**: an exact starting object,
  an invertible free Hessian at every admitted start, branch tracking with
  certified event handling, and an explicit rule covering or lawfully
  quotienting all 64 endpoint products; and
- a **safe-direction barrier theorem**: a checked lower isolation barrier (for
  example, a validated strong-convexity enclosure plus the needed path-crossing
  statement), with decoder margins and full-energy strictness certified on the
  same roots.

Until then, C9 remains a useful analytic skeleton and a falsified continuation
design—not a feasible vehicle and not N2 steering evidence.

## Validation boundary

The Lean additions use no `sorry`, no declared axiom, no empirical artifact,
and no new transcendental approximation. They prove finite counts, a concrete
coordinate partition, and a generic zero-column kernel implication. They do not
construct a concrete full-N1 stationary point or execute any experiment.
