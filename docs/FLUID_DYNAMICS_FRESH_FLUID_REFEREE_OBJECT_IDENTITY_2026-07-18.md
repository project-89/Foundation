# Fresh Fluid Referee Object-Identity Review — PHY-FLUID-MIGRATION

Date: 2026-07-18
Actor: fresh-fluid-referee
Candidate under review: 6586e72
Packet: PHY-FLUID-MIGRATION

## Verdict

PASS for the governance/object-identity repair at the finite weighted-gradient
algebra scope.

The candidate creates the distinct claim
`PHY-WEIGHTED-VORTICITY-GRADIENT`, binds `PHY-FLUID-MIGRATION.claim_ids` to that
claim, and leaves `PHY-FINITE-PACKET-BILINEAR-EXPANSION` and
`PHY-NS-PACKET-DEPLETION` as separate frontier claims outside this packet's
delivered claim list. This repairs the previous mismatch where
`Foundation/Rung0_Substrate/FluidPacket.lean` implemented weighted-gradient
algebra but the packet still named helical-packet/depletion claims.

## Claim-to-declaration identity

The claim's formalization edge names exactly:

- `Foundation.Rung0.fluidWeightedGradientDecomposition`
- `Foundation.Rung0.fluidWeightedDirectionTerm_le_gradient`

Those declarations are the finite real-inner-product identity and inequality
implemented in `Foundation/Rung0_Substrate/FluidPacket.lean`. The claim text
matches the carrier assumptions:

- finite coordinate type `J` (`[Fintype J]`);
- real inner-product space `V`;
- `domega j = (da j) • n + a • dn j`;
- unit-direction premise `inner ℝ n n = 1` for the equality;
- tangent orthogonality premise `∀ j, inner ℝ n (dn j) = 0`;
- summed identity and weighted direction-term inequality.

The claim scope explicitly excludes division by `a`, a zero-vorticity convention,
an `n = omega / |omega|` chart construction, a.e. passage, spatial integration,
PDE absorption, numerical evidence, and Navier-Stokes existence/regularity.

## Required mutation/falsifier

The claim preserves the mandatory mutation: if orthogonality is removed, take
`V = ℝ`, singleton `J`, and `a = da = n = dn = 1`. Then `domega = 2`, so the left
side is `4` while the right side is `2`. This shows the theorem must visibly
depend on `inner n (dn j) = 0`.

## P3 API notes from independent adversarial Lean review

These are nonfatal and do not block this governance repair:

1. `fluidWeightedGradientDecomposition_pointwise` only needs the local premise
   `inner ℝ n (dn j) = 0`; its API currently accepts the stronger global premise
   `∀ j, inner ℝ n (dn j) = 0`.
2. `fluidWeightedDirectionTerm_le_gradient` can be strengthened to remove `hn`.
   Orthogonality alone leaves the nonnegative term `(da j)^2 * ||n||^2`; an
   adversarial mutation deleting `hn` compiled.

Attempted falsifiers confirm the equality needs both `hn` and orthogonality, and
the inequality needs orthogonality. These API improvements should be handled in a
later cleanup patch if desired; they are not object-identity defects.

## Boundary

No event-conditioned absorption, helical packet bilinear expansion, packet
depletion, continuum zero-set theorem, a.e. chart theorem, spatial integral
identity, or Navier-Stokes regularity claim is promoted by this review.
