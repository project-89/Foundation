# Formalize the reciprocal gradient/current decomposition of Stuart–Landau networks and the fixed-amplitude CLR reduction seam

Status: **PRIVATE FOUNDATION PROOF PREREGISTRATION; NOT A RESULT.**

This specification is private to the access-controlled Foundation repository. It freezes the
theorem boundary before proof search. It establishes no patent priority or filing date,
inventorship, ownership, empirical result, experiment authorization, public-disclosure
authorization, theorem proof, architecture promotion, capability claim, or credit. The repository
timestamp is provenance only. Human review and, where relevant, counsel determine IP, ownership,
filing, collaboration, and publication decisions.

## 1. Exact model and conventions

Work with a finite site type `Fin n` and Cartesian states `z i : ℝ × ℝ`. Define

`J (x,y) = (-y,x)`, `normSq (x,y) = x²+y²`, and

`slFlow μ ω c K z i
  = (μ i - normSq (z i)) • z i
    + (ω i - c i * normSq (z i)) • J (z i)
    + ∑ j, K i j • (z j - z i)`.

This is the real-coordinate form of

`ż_i = (μ_i + ı ω_i)z_i - (1 + ı c_i)|z_i|²z_i
        + ∑_j K_ij(z_j-z_i)`.

The sign of `J`, the orientation `K i j` = influence `j → i`, the ordered finite sum, and all
factor conventions are frozen. Diagonal terms vanish mechanically because `z i-z i=0`; no theorem
may hide a different self-coupling convention.

Define `K⁺ = symPart K` and `K⁻ = antisymPart K` with the existing Foundation conventions. The
reciprocal Cartesian potential is

`V_SL μ K z
  = ∑_i (normSq (z i)² / 4 - μ i * normSq (z i) / 2)
    + (1/4) * ∑_i ∑_j K i j * normSq (z i-z j)`.

The ordered double sum and coefficient `1/4` are load-bearing: differentiating produces the
symmetric coupling `K⁺`, exactly once.

## 2. Lane A — reciprocal gradient/current seam (`LMFORMAL-0020`)

Prove, without `sorry` and within the blessed axiom ceiling:

1. The radial-plus-symmetric-coupling field is the negative Euclidean gradient of `V_SL`:

   `-∇ V_SL(z) i
      = (μ i-normSq(z i)) • z i + ∑_j K⁺ i j • (z j-z i)`.

2. The exact full field splits as

   `slFlow μ ω c K z
      = -∇ V_SL μ K z + rotationResidual ω c z
        + directedDiffusiveResidual K⁻ z`,

   where the rotational residual is exactly
   `(ω i-c i*normSq(z i)) • J(z i)` and the directed residual is exactly
   `∑_j K⁻ i j • (z j-z i)`.

3. If `K` is symmetric and `ω=c=0`, both residuals vanish and the declared system is precisely
   Euclidean gradient flow. This is a pointwise vector-field identity; it is not a convergence or
   stability theorem.

4. Fixed finite witnesses make each residual nonvacuous: one asymmetric two-site coupling, one
   nonzero constant intrinsic rotation, and one nonzero nonisochronicity at a nonzero state.

Hostile mutations must fail for: reversing `J`; reversing the edge orientation; omitting the
incoming coupling contribution; replacing `1/4` by `1/2`; placing `K⁻` inside the scalar potential;
or claiming residual zero without symmetry and `ω=c=0`.

## 3. Normalized CLR observable and reduction seam

The first lane chooses **normalized phase alignment**, not amplitude-weighted coherence.

For nonzero `u,v : ℝ²`, define

`normalizedAlignment u v = inner u v / (‖u‖ * ‖v‖)`.

For `u=r_i(cos φ_i,sin φ_i)` and `v=r_j(cos φ_j,sin φ_j)` with `r_i>0`, `r_j>0`, prove

`normalizedAlignment u v = cos(φ_i-φ_j)`.

Instantiate the existing theorem
`Foundation.Rung0.clrDrift_eq_neg_grad_vonMisesPotential` with
`c = normalizedAlignment u v`. Prove the fixed-amplitude/unit-circle reduction is definitionally or
by a named equality exactly the existing phase-only CLR drift and potential, with the existing
`eta`, cost parameter, `I0`, and `R0` conventions unchanged.

The nonzero-amplitude premises are mandatory. No division-by-zero convention may be smuggled in.
The normalized observable is scale-invariant and deliberately does **not** make CLR amplitude-aware
away from the phase slice.

Define the contrast

`amplitudeWeightedCoherence u v = inner u v`.

Prove only:

- it equals normalized alignment times `‖u‖*‖v‖` under the nonzero premises;
- it agrees with normalized alignment on the unit slice; and
- one explicit off-unit witness separates the two.

Do not substitute amplitude-weighted coherence into CLR in this lane. Such a learning law requires a
new preregistration and theorem family.

The Stuart–Landau state potential `V_SL` and the scalar per-bond von-Mises CLR potential are distinct
objects. This lane does not claim the unchanged CLR update is the coupling-parameter gradient of
`V_SL`, nor that the coupled state-plus-parameter dynamics is one joint gradient system.

## 4. Fixed-amplitude phase reduction

For a common fixed radius `r>0`, prove the tangent/phase component of reciprocal diffusive coupling
reduces to the phase-only Kuramoto form; at `r=1` it is exactly the existing convention. State
carefully that this is a vector-field restriction/projection. The slice `‖z_i‖=r` need not be
invariant under the unrestricted Stuart–Landau dynamics, and no invariant-manifold claim is allowed
without a separate proof.

Required controls:

- the unit-amplitude normalized alignment is `cos(φ_i-φ_j)`;
- symmetric `K`, `ω=0`, and `c=0` kill the declared residuals;
- deleting reciprocity or reversing a directed term breaks the gradient claim;
- zero amplitude stops the normalized-alignment theorem rather than creating a total fake phase.

## 5. Frozen successor lanes

### Lane B (`LMFORMAL-0021`) — instantaneous residual energy rate

After Lane A is complete, derive the exact pointwise and trajectory identity

`dV_SL/dt = -‖∇V_SL‖² + ⟨∇V_SL,R_rotation+R_directed⟩`

and its Cauchy–Schwarz bound. Any division-form gain threshold must expose sign and nonzero premises.
Pointwise bounds are not sustained descent, stability, or a controller.

### Lane C (`LMFORMAL-0022`) — finite no-potential boundary

After Lane A is complete, prove finite Cartesian mixed-partial/curl obstructions for:

- a two-site asymmetric diffusive coupling with unequal off-diagonal Jacobian blocks; and
- a one-site rotation `(ω-c‖z‖²)Jz` at explicit states where its curl is nonzero.

These results rule out only the named global `C²` Euclidean scalar-gradient representation. They do
not rule out Lyapunov functions, integrating factors, other metrics, local restrictions,
gradient-plus-current decompositions, boundedness, or useful computation.

## 6. Forbidden claims

This work may not claim:

- global convergence, stability, boundedness, recurrence, limit cycles, or prevention of
  synchronization collapse;
- learned resonance, specialization, improved classification, information preservation, memory,
  routing, thought, agency, or any Living Mind capability;
- empirical reproduction or identification with a collaborator implementation lacking exact bound
  equations and source bytes;
- equivalence of Stuart–Landau and CLR, or certification of unchanged CLR for every
  amplitude–phase system;
- applicability of the existing Fiedler derivative to a directed or non-Hermitian Laplacian;
- a joint state/parameter potential not actually proved;
- patentability, patent priority, inventorship, ownership, freedom to operate, or publication rights.

Fiedler and directed spectral adaptation are entirely outside this registration.

## 7. Negative-result and provenance discipline

Preserve append-only every failed statement, sign/factor defect, counterexample, FATAL review, and
superseded version. Never weaken a failed target in place.

Human provenance remains separate and does not determine legal inventorship:

- prior collaborator Stuart–Landau work: identity/date/code/result hashes to be supplied by humans;
- prior Foundation CLR/formal work: exact ancestral declarations and commits listed in the eventual
  work records;
- bridge proposal: this exact specification and registration event;
- ownership, background IP, collaboration, filing, and publication decisions: undecided.

## 8. Registration and execution gates

The private umbrella specification is registered first. A separate packet amendment must authorize
exactly these new source paths before any Lean author claims them:

- `Foundation/Rung0_Substrate/StuartLandauReciprocalCLR.lean`;
- `Foundation/Rung0_Substrate/StuartLandauEnergyRate.lean`;
- `Foundation/Rung0_Substrate/StuartLandauNoPotential.lean`.

Then register Lane A ready and Lanes B/C paused on Lane A. Each lane requires fresh formal review,
distinct adjudication, exact source sealing, direct compilation, module build, axiom audit, and hostile
mutation checks. Foundation umbrella imports and generated registry integration remain distinct later
integration work.

Registration, proof, and review remain private inside Foundation. They authorize no experiment,
external synchronization, public repository, paper, talk, preprint, public theorem registry, or
capability credit.
