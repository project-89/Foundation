---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-analysis-003e
version: 1.0.0
last_updated: 2026-12-15
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-003d
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [reciprocal tangent, static contact, wall curvature]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Separate analytical follow-ups from the locked CB-003E experiment.
---

# CB-003E · What the matched energy changes

## Story Emerging from the Data

The same change that balances the work also removes one route to an
oscillation. If the loop distribution adjusts instantly to K, the new
couplings can relax or become unstable. They cannot form a complex pair
in a single local linearization. A stable oscillation would need a further
ingredient, such as a delayed response.

These are post-lock mathematical observations. They do not change the
[experimental decision rule](cb-003e.md). A separate read-only agent
review checked the tangent argument, the wall reduction and the sign of
the contact correction.

## Why the instantaneous mechanism closes

Use the active, positive, unclipped branch. Write P̄(K) for the equilibrium
mean of the complete loop vector at any specified K, and define

    m = R/B,    M = diag(m),    D = H − S,
    r = A P̄ − d,    c = R′ r,    J = −M D + diag(c).

Products within vectors are componentwise. Here r is an alignment residual.
The degree factors are already included in d. The formula follows by
differentiating R r and using ∂(B A P̄)/∂K = S. The last term matters away
from a stationary K.

Both H and S are symmetric. Multiplying J on the left by M⁻¹ leaves
a symmetric matrix. In the inner product ⟨u,v⟩ = uᵀ M⁻¹v, the tangent
therefore satisfies ⟨u,Jv⟩=⟨Ju,v⟩. If p+iq is an eigenvector with rate
x+iy, subtracting the two mixed products gives

    y (⟨p,p⟩ + ⟨q,q⟩) = 0.

The positive mobility forces y=0. At equilibrium with D positive definite,
every rate is negative. If D ≥ δ M⁻¹ and cᵢ ≤ C, every rate satisfies
x ≤ C−δ. [ReciprocalTangent.lean](ReciprocalTangent.lean) proves these
statements for arbitrary finite dimension from the real component equations.

In [CB-003C](TwoChannel.lean) the gauge source and the living driver had
different mixing. That tangent can have a complex pair for some inputs.
The matched source makes the same combinations appear on both sides of
the susceptibility. The conclusion here concerns the instantaneous mean
law at a single K. A product of changing tangents, the finite-block Monte
Carlo algorithm and an actual dynamical gauge response are separate objects.

## What a wall-only experiment measures

Change coordinates to z=H¹ᐟ² δK and set F=H⁻¹ᐟ² S H⁻¹ᐟ². The curvature in
these coordinates is I−F. For either reflection sector, let w contain the
outer horizontal pair and the adjacent vertical pair. Let i contain the
rest. Normalizing first is important because the vertical and horizontal
costs have very different scales.

* Holding the interior fixed gives wall feedback F_ww.
* Holding the walls fixed gives interior feedback F_ii.
* Allowing the interior to relax gives effective wall feedback

      F_eff = F_ww + F_wi (I−F_ii)⁻¹ F_iw.

If b=λ_max(F)<1, the stationary interior is the unique minimizer at fixed
wall displacement. For any unit w the full displacement (w,i) has norm
at least one. Its curvature is at least 1−b, even at the minimum. Therefore

    λ_max(F_ww) ≤ λ_max(F_eff) ≤ b.

The static compliance in normalized wall units is (I−F_eff)⁻¹. Its largest
gain is 1/(1−λ_max(F_eff)). This is a response to a force conjugate to the
normalized wall coordinates. It cannot be equated to a spectral residue,
a propagation speed or the earlier response to different Wilson sources.

[stiffness_wall.py](stiffness_wall.py) computes both parities, checks the
full spectrum against the locked estimate, then verifies the inverse by
solving the uneliminated linear system. It reports the squared norm of
the wall part of the leading unit vector. This is a share of bare
stiffness in that direction. A degenerate leading space would make the
individual vector choice ambiguous.

## If the static covariance includes an instantaneous term

The all-orientation source includes loops crossing time planes. A static
derivative does not determine the frequencies or the contact contribution.
One class of contact terms does preserve the necessary 99% condition.

Suppose, as an additional assumption, that the response in K coordinates
has the form

    S(s) = C + Σⱼ Wⱼ ωⱼ²/(s²+ωⱼ²),

where C is a positive semidefinite constant, Wⱼ are positive semidefinite,
and ωⱼ≥g>0. Write S_full=S(0). For H−S_full positive definite, H−C is
positive definite as well. Absorb C into H−C and apply the
[regular-pole bound](ReciprocalGap.lean) to the remaining oscillators.
For a nonzero coupling vector k, write h=k†Hk, f=k†S_full k and c=k†Ck.

    g² (h−f) ≤ |s|² (h−c) ≤ |s|² h.

Consequently |s|≤g/10 entails f≥0.99 h+0.01 c. The original condition
survives even if the static matrix contains such a term. This extension
is an analytical corollary. Nothing in the sampling proves the assumed
decomposition, signs or a gap uniform in volume. Signed or frequency-dependent
contact terms require their own analysis.
