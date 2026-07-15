# N2/C9 CycleBarrier theory referee — 2026-07-14

**Verdict: PASS, narrowly, for the generic conditional path-crossing theorem.**

This PASS verifies one Lean implication and its anti-inflation bookkeeping. It does not verify a C9 or
full-N1 root, a quadratic enclosure, a positive admissible radius, 64-product continuation or
completeness, a basin, reachability, prediction, steering, or any empirical result. The packet must
remain `scout`; the reviewed artifact must remain `present` rather than being promoted manually.

## Exact review object and independence

I reviewed the integrated candidate tree at
`541745a3f2dc2b358ea950509100a52caf4816e7` (tree
`c83c5657a3d180a660c5e97818ab067093bb1199`) in a fresh worktree. I did not author the theorem,
design note, registry entry, claim, packet, or receipt. I changed no Lean theorem/source and ran no
simulation or N2 experiment.

The content-addressed review target is receipt
`20260712T200549Z-LM-N2-C9-THEORY-artifact-d466c0364a46`:

| object | bytes | SHA-256 | Git blob |
|---|---:|---|---|
| `Foundation/Rung0_Substrate/CycleBarrier.lean` | 4,677 | `860e794d476312adaf56a773dfcb773a73828905fdf117db72be7b685206caf5` | `b827cf398a26bab6fc85083cfaa5c113edc13e1f` |
| `docs/N2_STRICT_MINIMUM_SAFE_BARRIER_2026-07-12.md` | 4,076 | `a08f9bb45417c12e3d74213174f7848b6d719bfa1a0a8edfe0e1084a953c8fed` | `fc31751dd53c3e684627d992e73bb8dc858d457d` |
| `program/claims/LM-N2-STEERING.json` | 5,052 | `67b0e80ca25ee0e7d0bccc9a7e36cac06289f4b423a169e255f23ba1e58e97b7` | `bbdb13c9c03d33abaa740406afa1fba8451e7768` |
| `program/packets/LM-N2-C9-THEORY.json` | 5,994 | `ae96ddf498d775dadc1fdd7863c4c734186736449aa3a6d0503db66388680f37` | `7d974c3a097f73f1f0a342f5b46302e16c7e9483` |
| `generated/registry.yaml` | 77,648 | `57bd17d648637739786d76faf3d8b4c98951a583b3ecc7bc04166e83e9a16e48` | `26016101456d57bff00306debe5a3dc83d9f0720` |

The receipt's actor, packet, role, source commit, path, byte count, and SHA-256 agree with the packet
artifact row and current bytes. The source commit is an ancestor of the reviewed tree.

## Kernel, axiom, and registry audit

`lake build Foundation.Rung0_Substrate.CycleBarrier` completed successfully. An independent
`#print axioms` audit of all four declarations returned exactly:

```text
propext
Classical.choice
Quot.sound
```

Those are precisely the three blessed mathlib axioms in `AXIOM_ALLOWLIST.txt`. There is no `sorry`,
`admit`, or new axiom declaration; the only textual occurrence of `sorry` is the module's honest-status
comment. The generated registry has 187 nodes and identifies exactly
`Foundation.Rung0.positiveLowerEscapeBarrier_of_ballQuadraticLower` as rung 0, `proven`, no-sorry,
with the same three-axiom basis. `Foundation.lean` imports the separate module.

The prior `CycleWinding.lean` object is immutable across this change: 24,106 bytes, SHA-256
`6395b9e66d82c8feba44eca423a6305d649ad64d022ed1ba5281dfd60186498b`, Git blob
`7a59bd29ef7fa510d7234f2b37e6afdcd573e62d`, exactly matching its verified packet receipt. The new
module imports it but does not alter or silently strengthen its C9 declarations.

## Hostile proof review

### 1. Topology and endpoints

For an arbitrary `Path x0 y`, the proof composes path continuity with continuity of
`t ↦ dist (gamma t) x0`. At endpoint zero this value is `0`; at endpoint one it is
`dist y x0`. The hypotheses `0 ≤ r` and `r ≤ dist y x0` put `r` between those values, so the
intermediate-value theorem supplies a point of exact radius `r`. This uses the actual `Path` endpoint
equalities; it does not assume an unproved segment or Euclidean interpolation. `PseudoMetricSpace` is
sufficient because only continuity and nonnegativity of distance are used.

### 2. Lower-bound direction versus a sampled chord

`lowerEscapeBarrier_of_boundary_and_path` assumes a lower energy bound at **every** point on the full
radius-`r` sphere. It applies that universal premise to the boundary point forced on the arbitrary
continuous path. Therefore each qualifying escape path encounters at least the stated gap. A high
sampled chord, NEB trace, or one optimized path can at most exhibit an upper bound on a minimax escape
barrier; none can establish the theorem's universal boundary premise. The new theorem has the required
safe lower-bound direction and does not launder a chord into a barrier certificate.

### 3. Ball-local quadratic premise

The specialization uses the quadratic lower enclosure only at the forced boundary point. Exact boundary
equality implies closed-ball membership, so the local hypothesis is sufficient; no global enclosure is
smuggled in. With `m > 0` and `r > 0`, Lean proves `m*r^2/2 > 0`, and the preceding arbitrary-path result
supplies a point whose energy gap is at least that amount.

This is a lower-enclosure theorem, not a proof of strong convexity, differentiability, stationarity, or
root existence. A production application must separately certify the full closed ball for the same
full-energy root it proposes to count.

### 4. Degenerate attacks

- **`r = 0`:** sphere crossing becomes the trivial start point. The quadratic bound becomes exactly
  zero. The positive capstone cannot be invoked because it requires `0 < r`; no positive barrier is
  manufactured at zero radius.
- **`m ≤ 0`:** the nonpositive quadratic lemma remains a logically valid, possibly vacuous lower bound.
  The positive capstone cannot be invoked because it requires `0 < m`; no curvature sign is inferred.
- **endpoint inside the sphere:** excluded by the explicit `r ≤ dist y x0` premise. No claim is made for
  a path that never reaches the certified radius.
- **pseudometric zero-distance aliases:** a positive-radius endpoint cannot be a zero-distance alias.
  The theorem claims only distance-sphere crossing, which is exactly the object its hypotheses define.

All four attacks fail to inflate the capstone.

## Ledger and anti-inflation audit

The claim remains `frontier`. Its scope calls the result a generic conditional implication and explicitly
says no C9 root or enclosure witness is constructed. Its next obligation still requires concrete
positive ball-enclosure witnesses on the same validated full-energy roots plus a nonsingular
completeness/event rule covering or lawfully quotienting all 64 disclosed products.

The packet remains `scout`; its objective, success criterion, and next action preserve the same limits.
The artifact is `present`, not `verified`. The design note explicitly withholds simulation, continuation,
feasibility, basin count, reachability, prediction, steering, verdict, and Living Mind rung closure.

In particular, the reviewed bytes prove none of the following:

- a concrete `Fin 9` C9 or full-N1 critical point;
- a full-energy stationary root or positive Hessian/ball enclosure;
- an endpoint outside that root's certified ball or a distinct decoded root;
- persistence at positive medium coupling;
- a nonsingular continuation, singular-event rule, or completeness across 64 endpoint products;
- four basins, reachability, predictability, a controller, or steering.

The theorem also does not define or compute a minimax barrier. It supplies the generic implication a
future concrete barrier certificate may use. This is the correct size of the advance.

## Decision

**PASS** the exact CycleBarrier artifact as a kernel-checked, conditional safe-direction theorem. Keep
`LM-N2-C9-THEORY` at `scout` and keep the artifact `present`. No status promotion, packet transition,
continuation, sweep, feasibility inference, claim promotion, or rung closure is authorized by this
review.
