# N2/C9 safe-direction barrier theorem — 2026-07-12

**Status:** kernel-checked conditional theory inside the quarantined
`LM-N2-C9-THEORY` scout. This note records no simulation, full-energy root,
C9 basin, continuation, feasibility result, steering result, scientific
verdict, packet transition, or Living Mind rung closure.

## The missing logical direction

A sampled chord or a numerically optimized path can only exhibit an **upper**
bound on the minimum escape barrier: it shows that one path reaches some
height. The registered C9 gate needs the opposite direction. Every continuous
path that escapes a neighborhood of a root must encounter a certified energy
height.

`Foundation/Rung0_Substrate/CycleBarrier.lean` now proves that direction in
three explicit layers:

1. `continuousPath_crosses_sphere`: if a continuous path starts at `x0` and
   ends at a point whose distance from `x0` is at least `r >= 0`, then some
   point on the path has distance exactly `r`. This is the intermediate-value
   theorem applied to distance along an arbitrary `Path x0 y`.
2. `lowerEscapeBarrier_of_boundary_and_path`: if every point on that sphere
   has energy gap at least `barrier`, then every such escape path contains a
   point with energy gap at least `barrier`.
3. `positiveLowerEscapeBarrier_of_ballQuadraticLower`: if `m > 0`, `r > 0`,
   and a quadratic lower enclosure

   ```text
   H(x0) + m * dist(x,x0)^2 / 2 <= H(x)
   ```

   holds on the closed radius-`r` ball, then `m*r^2/2` is strictly positive
   and every continuous path reaching radius `r` encounters at least that
   energy gap.

The third theorem is the registered proof node. The ball-local premise is
deliberate: a production certificate need not prove an unrealistic global
strong-convexity claim, but it must validate the lower enclosure everywhere in
the closed ball—not merely at sampled points.

## Exact scope of the advance

This closes the generic **path-crossing implication** that the earlier
`isolationBoundary_of_globalQuadraticLower` node explicitly left open. It does
not provide any of the root-specific witnesses needed to apply the theorem:

- no concrete C9 or full-N1 energy `H` is instantiated;
- no concrete stationary root `x0` is constructed;
- no positive curvature lower bound `m` is certified on a ball;
- no positive admissible radius `r` is certified;
- no decoder-separation or disjoint-root condition is proved;
- no endpoint outside the certified ball is supplied;
- no persistence under positive medium coupling is proved.

Accordingly, the full C9 safe-barrier obligation remains open at the witness
layer. Production work must bind `H`, `x0`, `m`, and `r` to the same validated
full-energy root that it proposes to count. The theorem forbids replacing that
work with a high chord, NEB non-discovery, or a point sample of the boundary.

## Completeness and quotient gate remain closed

This theorem does not alter the other C9 obstruction. The zero-medium scaffold
still exposes 64 products of the four disclosed uniform scalar branches, while
the former synchronized ansatz covers only four. Permuting the three band
channels would reduce product labels only if the **entire** positive-medium
energy, clamp, embedding, decoder, and wire semantics were proved equivariant
under that action. No such theorem exists, and the source embedding does not
license assuming it. Therefore no quotient count is introduced here.

A lawful successor still needs a nonsingular start or a certified singular
event rule, branch tracking with completeness over all 64 disclosed endpoint
products (or a proved semantics-preserving quotient), and concrete positive
ball enclosures on the same full-energy roots.

## Anti-inflation boundary

The new node is a theorem about all continuous paths **conditional on a lower
enclosure**. It is not empirical evidence that the enclosure holds. It cannot
be cited as C9 feasibility, multistability, basin count, reachability,
predictability, or N2 steering. The packet remains `scout`, and no continuation
or family sweep is authorized.
