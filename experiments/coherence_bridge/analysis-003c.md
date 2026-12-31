---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-analysis-003c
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
  - doc_id: coherence-bridge-result-003b
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [feedback, spectral ambiguity, susceptibility]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record separate post-lock algebra and response reconstruction.
---

# CB-003C · How far can the measured correlations take us?

## Story Emerging from the Data

The two walls give access to a channel the earlier algorithm averaged away.
The [pilot](cb-003c.md) measures that channel. Three additional calculations
explain which conclusions it can support. These are follow-ups outside the
locked decision rules. They do not alter the verdict.

## How much could the unknown cross correlation matter?

In the instantaneous wall restriction, keep variances u,v, alignment gains
p,r,q, source factors b,h and damping g,ℓ fixed. Vary the cross covariance z.
The same z changes a diagonal entry as well as the off-diagonal entries. Set

    D = b p u − g − (h q v − ℓ)
    A = (b r)² + 4 b h q p > 0
    B = D b r + 2 b h q r v
    Δ(z) = (D+b r z)² + 4 b h q z (p z+r v).

[CrossMargin.lean](CrossMargin.lean) proves

    Δ(z) = D² − B²/A + (A z+B)²/A.

The minimum over all real z is D²−B²/A and occurs at −B/A. Even allowing
unphysical z, the discriminant can become negative only if

    p D² < b r² v (D+h q v).

Thus we can test whether any change in z alone could allow complex roots.
A positive minimum rules that out at the specified coefficients. A negative
minimum still requires a realizable z with z²≤uv, and damping requires
negative trace. The separate inequality −Δ≤b h q (r v)²/p bounds four
times the squared frequency when roots are complex.

[interacting_margin.py](interacting_margin.py) computes this envelope
for each parity, each geometry and eight leave-one-out samples as well
as all eight replicas together. The resulting [table](receipts/margin-003c.json)
is a sensitivity analysis. It supplies no uncertainty interval for
unmeasured true coefficients.

## Restoring the interior in the feedback calculation

[interacting_feedback.py](interacting_feedback.py) uses all 23 couplings.
Write X for the frozen static susceptibility in K units, F for the derivative
of the CLR drift with respect to loop means, G for the diagonal restoring
rates and M=F X−G. Let j be an additive source in K units entering only
through the gauge action. Let W be two orthonormal source columns,
horizontal and vertical, on the two walls with the selected parity.

For an instantaneous gauge response the linear equations and their solution are

    δP = X (δK + W j)
    δK̇ = −G δK + F δP
    H_K(s) = Wᵀ (s I−M)⁻¹ F X W
    H_P(s) = Wᵀ X [W + (s I−M)⁻¹ F X W].

Here H_K and H_P are two-by-two wall outputs per unit source. We report
both static matrices at s=0, the bare wall response Wᵀ X W, and nonreal
eigenvalues with positive imaginary part. The parity basis reduces the
linear solve. An independent full solve and elimination in the opposite
order check the static answer. For a simple pole λ, the matrix residue is

    Wᵀ v_λ (V⁻¹ F X W)_λ,

where V holds the right eigenvectors of M and v_λ is the selected column.
Use the Frobenius norm of each residue, the basis condition number and a
resolvent check at s=0.15+0.2i. Only count a numerical complex pair above
an imaginary part of 1e−10. Cycles per decay by a factor e equal
Im λ/(−2π Re λ) for a damped pair. The [results](receipts/feedback-003c.json)
include the deletion tests. Near-degenerate eigenvectors can be sensitive
even with an accurate combined resolvent.

These are local coefficients in the model's relaxation units. Holding
a drifting input fixed would require cancelling its constant drift. The
calculation concerns the derivative at that point. It does not add a
counterforce to a sampled run. A genuinely retarded gauge response would
replace X by X(s) in both the input and denominator. The two-channel
susceptibility of the interacting physical system remains undetermined
without such a kernel and the clock that connects it to CLR time.

### Independent normalization check on the same sample

Reweight the four wall means at each frozen sweep and start by
exp(±ε n_j P_j), with ε=10⁻⁴, n_j the count of loops of source type j
and a centered exponent for numerical stability. Divide by the sum of
weights within the start, take the central difference, and multiply by
4/3 for the same four-replica sample covariance convention. The largest
absolute difference from the zero-frequency wall response to β sources
is 4.60 × 10⁻⁹. This is a numerical check using the same samples. It
does not test convergence to equilibrium.

## Exact ambiguity of the even-time continuation

The following counterexamples use exact rational arithmetic and no sampled
values. For period T and x=cosh(2E), a positive periodic spectral line of
unit midpoint weight contributes the Chebyshev sequence

    C(T/2−2j) = cosh(2jE) = T_j(x),  j=0,…,T/4.

At T=8 the entire list in order of increasing separation is (2x²−1,x,1).
Either of the following two positive measures gives exactly the same list
after summation.

| Measure | x and midpoint weight |
|---|---|
| A | (2, 10/19), (4, 10/59) |
| B | (21/20, 8000/43719), (3, 20/39) |

The lowest energy in A is about 0.6585. B contains a line at about 0.1575.
Both give (10020,1940,780)/1121. The [exact calculation](receipts/margin-003c.json)
also gives a T=16 example. At either period, use T/4+2 distinct nodes,
assign signed weights 1/Π_{j≠i}(x_i−x_j), and split them by sign. These
weights sum to zero against every polynomial through degree T/4 by
Lagrange interpolation. Multiplying both measures by the same positive
matrix preserves the ambiguity for two-channel data. The examples concern
each period separately. They do not fit the observations or require the
same thermal spectral measure at both periods. They explain why even perfect
finite samples at one period cannot uniquely recover the general spectrum.
