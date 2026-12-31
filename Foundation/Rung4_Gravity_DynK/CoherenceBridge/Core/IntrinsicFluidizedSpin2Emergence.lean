/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence`
- Milestone: `CB-014B` (Intrinsic Lebedev-26 directed-bond 7-design isotropy, Schur positivity, Cauchy-breaking PPN gamma=1, solid shear mass-gap obstruction, and Maxwell viscoelastic fluidization)
- Track / Clearinghouse Tier: `Core` (Coherence Bridge Rung-4 trunk module)
- Source Provenance: `experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean` (sha256 `ca6e67ab0c41bd5f6bb3adc5289f06bb28d543b70227ba7d78a307d71f8a924c`)
- Verification: `0 sorry`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only
-/
/-
CB-014B Formal Companion: Intrinsic Microscopic Spin-2 & 1/r Emergence via
Dynamical Shear Fluidization on a Living Lebedev-26 Lattice.

Compiled with `-DwarningAsError=true` against pinned Foundation worktree
`wt-foundation-coherence-bridge-unified` (commit `91182a9608e71e4e5f6417e0141caaf6c70080bb`).
Zero `sorry`, zero custom axioms (strictly `[propext, Classical.choice, Quot.sound]`).

Scope disclosure: every theorem below states the exact mathematical hypotheses it
consumes (exact 26-bond Lebedev-26 spherical 7-design tensor polynomial identities,
finite-dimensional sum-of-squares positivity and Acoustic Schur-complement envelope
theorems, exact continuum Schur-complement spin-2/conformal spectra, exact microscopic
26-bond linearized 3D Ricci coupling and PPN-γ emergence, solid-shear mass-gap and
PPN obstructions, Maxwell viscoelastic Routh-Hurwitz stability/dissipation/gap-collapse,
unequal-shell Schur birefringence separation, and reciprocal-inertia doubling).
Finite-temperature 3D Wood S³ + CliffordCLR living baths, finite-q full-BZ spectra,
and real-time 3D inhomogeneous PCG wavepacket PDEs are audited numerically in
`intrinsic_spin2_engine.py` and `intrinsic_spin2_study.py`.
-/
import Mathlib
import Foundation.Meta

noncomputable section
open scoped BigOperators Matrix
open Real Finset

namespace Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence

/-! ## Section 1: Exact 26-Bond Directed Lebedev-26 Spherical 7-Design Tensor Isotropy -/

/-- Symmetric 3x3 tensor represented by its 6 independent real components
`(hxx, hyy, hzz, hxy, hxz, hyz)`. -/
structure Sym3 where
  hxx : ℝ
  hyy : ℝ
  hzz : ℝ
  hxy : ℝ
  hxz : ℝ
  hyz : ℝ

/-- Trace of a symmetric 3x3 tensor. -/
def Sym3.tr (h : Sym3) : ℝ := h.hxx + h.hyy + h.hzz

/-- Frobenius squared norm `Tr(h²)` of a symmetric 3x3 tensor. -/
def Sym3.trSq (h : Sym3) : ℝ :=
  h.hxx ^ 2 + h.hyy ^ 2 + h.hzz ^ 2 + 2 * (h.hxy ^ 2 + h.hxz ^ 2 + h.hyz ^ 2)

/-- Quadratic form `vᵀ h v` for a vector `v = (vx, vy, vz)`. -/
def Sym3.quad (h : Sym3) (vx vy vz : ℝ) : ℝ :=
  h.hxx * vx ^ 2 + h.hyy * vy ^ 2 + h.hzz * vz ^ 2
  + 2 * (h.hxy * vx * vy + h.hxz * vx * vz + h.hyz * vy * vz)

/-- Squared norm `‖h v‖²` of the matrix-vector product `h v`. -/
def Sym3.vecNormSq (h : Sym3) (vx vy vz : ℝ) : ℝ :=
  (h.hxx * vx + h.hxy * vy + h.hxz * vz) ^ 2
  + (h.hxy * vx + h.hyy * vy + h.hyz * vz) ^ 2
  + (h.hxz * vx + h.hyz * vy + h.hzz * vz) ^ 2

/-- Pure spatial diffeomorphism symmetric tensor `h_ij = k_i ξ_j + k_j ξ_i`. -/
def Sym3.diffGauge (kx ky kz ξx ξy ξz : ℝ) : Sym3 where
  hxx := 2 * kx * ξx
  hyy := 2 * ky * ξy
  hzz := 2 * kz * ξz
  hxy := kx * ξy + ky * ξx
  hxz := kx * ξz + kz * ξx
  hyz := ky * ξz + kz * ξy

/-- Shell-weighted 26-bond Lebedev-26 sum of a function `f(dx, dy, dz)` evaluated
explicitly on all 26 directed unit bond vectors `d̂_e ∈ S²` with exact rational weights
`w_SC = 1/21` (6 bonds), `w_FCC = 4/105` (12 bonds), `w_BCC = 9/280` (8 bonds)
and per-shell stiffness multipliers `(sSC, sFCC, sBCC)`. -/
def leb26Sum (sSC sFCC sBCC : ℝ) (f : ℝ → ℝ → ℝ → ℝ) : ℝ :=
  let r2 := Real.sqrt 2
  let r3 := Real.sqrt 3
  sSC * (1 / 21 : ℝ) *
    (f 1 0 0 + f (-1) 0 0 + f 0 1 0 + f 0 (-1) 0 + f 0 0 1 + f 0 0 (-1))
  + sFCC * (4 / 105 : ℝ) *
    (f (1 / r2) (1 / r2) 0 + f (1 / r2) (-1 / r2) 0 + f (-1 / r2) (1 / r2) 0 + f (-1 / r2) (-1 / r2) 0
     + f (1 / r2) 0 (1 / r2) + f (1 / r2) 0 (-1 / r2) + f (-1 / r2) 0 (1 / r2) + f (-1 / r2) 0 (-1 / r2)
     + f 0 (1 / r2) (1 / r2) + f 0 (1 / r2) (-1 / r2) + f 0 (-1 / r2) (1 / r2) + f 0 (-1 / r2) (-1 / r2))
  + sBCC * (9 / 280 : ℝ) *
    (f (1 / r3) (1 / r3) (1 / r3) + f (1 / r3) (1 / r3) (-1 / r3)
     + f (1 / r3) (-1 / r3) (1 / r3) + f (1 / r3) (-1 / r3) (-1 / r3)
     + f (-1 / r3) (1 / r3) (1 / r3) + f (-1 / r3) (1 / r3) (-1 / r3)
     + f (-1 / r3) (-1 / r3) (1 / r3) + f (-1 / r3) (-1 / r3) (-1 / r3))

private lemma sqrt2_p2 : Real.sqrt 2 ^ 2 = (2 : ℝ) := Real.sq_sqrt (by norm_num)
private lemma sqrt3_p2 : Real.sqrt 3 ^ 2 = (3 : ℝ) := Real.sq_sqrt (by norm_num)
private lemma sqrt2_p3 : Real.sqrt 2 ^ 3 = 2 * Real.sqrt 2 := by
  calc Real.sqrt 2 ^ 3 = Real.sqrt 2 ^ 2 * Real.sqrt 2 := by ring
    _ = 2 * Real.sqrt 2 := by rw [sqrt2_p2]
private lemma sqrt2_p4 : Real.sqrt 2 ^ 4 = (4 : ℝ) := by
  calc Real.sqrt 2 ^ 4 = (Real.sqrt 2 ^ 2) ^ 2 := by ring
    _ = 2 ^ 2 := by rw [sqrt2_p2]
    _ = 4 := by norm_num
private lemma sqrt2_p5 : Real.sqrt 2 ^ 5 = 4 * Real.sqrt 2 := by
  calc Real.sqrt 2 ^ 5 = Real.sqrt 2 ^ 4 * Real.sqrt 2 := by ring
    _ = 4 * Real.sqrt 2 := by rw [sqrt2_p4]
private lemma sqrt3_p4 : Real.sqrt 3 ^ 4 = (9 : ℝ) := by
  calc Real.sqrt 3 ^ 4 = (Real.sqrt 3 ^ 2) ^ 2 := by ring
    _ = 3 ^ 2 := by rw [sqrt3_p2]
    _ = 9 := by norm_num
private lemma sqrt2_p6 : Real.sqrt 2 ^ 6 = (8 : ℝ) := by
  calc Real.sqrt 2 ^ 6 = (Real.sqrt 2 ^ 2) ^ 3 := by ring
    _ = 2 ^ 3 := by rw [sqrt2_p2]
    _ = 8 := by norm_num
private lemma sqrt2_p7 : Real.sqrt 2 ^ 7 = 8 * Real.sqrt 2 := by
  calc Real.sqrt 2 ^ 7 = Real.sqrt 2 ^ 6 * Real.sqrt 2 := by ring
    _ = 8 * Real.sqrt 2 := by rw [sqrt2_p6]
private lemma sqrt3_p6 : Real.sqrt 3 ^ 6 = (27 : ℝ) := by
  calc Real.sqrt 3 ^ 6 = (Real.sqrt 3 ^ 2) ^ 3 := by ring
    _ = 3 ^ 3 := by rw [sqrt3_p2]
    _ = 27 := by norm_num
private lemma sqrt2_p8 : Real.sqrt 2 ^ 8 = (16 : ℝ) := by
  calc Real.sqrt 2 ^ 8 = (Real.sqrt 2 ^ 2) ^ 4 := by ring
    _ = 2 ^ 4 := by rw [sqrt2_p2]
    _ = 16 := by norm_num
private lemma sqrt2_p10 : Real.sqrt 2 ^ 10 = (32 : ℝ) := by
  calc Real.sqrt 2 ^ 10 = (Real.sqrt 2 ^ 2) ^ 5 := by ring
    _ = 2 ^ 5 := by rw [sqrt2_p2]
    _ = 32 := by norm_num
private lemma sqrt2_p12 : Real.sqrt 2 ^ 12 = (64 : ℝ) := by
  calc Real.sqrt 2 ^ 12 = (Real.sqrt 2 ^ 2) ^ 6 := by ring
    _ = 2 ^ 6 := by rw [sqrt2_p2]
    _ = 64 := by norm_num
private lemma sqrt2_ne0 : Real.sqrt 2 ≠ 0 := by positivity
private lemma sqrt3_ne0 : Real.sqrt 3 ≠ 0 := by positivity

/-- **Theorem 1 — Exact 26-Bond Directed Lebedev-26 Spherical 7-Design & Zero-Birefringence Theorem:**
Summing explicitly over all 26 directed unit bond vectors `d̂_e ∈ S²` with weights
`w_SC = 1/21`, `w_FCC = 4/105`, `w_BCC = 9/280`:
1. Weights sum to `1`;
2. Exact spherical 2-, 4-, and 6-design identities hold for ALL `k = (kx, ky, kz) ∈ ℝ³`;
3. Exact degree-4 strain-squared isotropy `∑ w_e (d̂_eᵀ h d̂_e)² = (1/15) [(Tr h)² + 2 Tr(h²)]`;
4. Exact degree-6 bond-curvature isotropy
   `∑ w_e (k·d̂_e)² (d̂_eᵀ h d̂_e)² = (1/105) [‖k‖² ((Tr h)² + 2 Tr(h²)) + 4 (Tr h)(kᵀ h k) + 8 ‖h k‖²]`;
5. Immediate corollary: for ANY transverse-traceless tensor (`Tr h = 0` and `‖h k‖² = 0`),
   the bond-curvature quadratic form equals `(2/105) ‖k‖² Tr(h²)` — completely isotropic
   with identically zero birefringence between `+` and `×` in every 3D direction. -/
theorem lebedev26_directed_bond_seven_design_isotropy :
    leb26Sum 1 1 1 (fun _ _ _ => 1) = 1 ∧
    (∀ kx ky kz : ℝ,
      leb26Sum 1 1 1 (fun x y z => (kx * x + ky * y + kz * z) ^ 2) =
        (1 / 3 : ℝ) * (kx ^ 2 + ky ^ 2 + kz ^ 2)) ∧
    (∀ kx ky kz : ℝ,
      leb26Sum 1 1 1 (fun x y z => (kx * x + ky * y + kz * z) ^ 4) =
        (1 / 5 : ℝ) * (kx ^ 2 + ky ^ 2 + kz ^ 2) ^ 2) ∧
    (∀ kx ky kz : ℝ,
      leb26Sum 1 1 1 (fun x y z => (kx * x + ky * y + kz * z) ^ 6) =
        (1 / 7 : ℝ) * (kx ^ 2 + ky ^ 2 + kz ^ 2) ^ 3) ∧
    (∀ h : Sym3,
      leb26Sum 1 1 1 (fun x y z => (h.quad x y z) ^ 2) =
        (1 / 15 : ℝ) * (h.tr ^ 2 + 2 * h.trSq)) ∧
    (∀ (h : Sym3) (kx ky kz : ℝ),
      leb26Sum 1 1 1 (fun x y z => (kx * x + ky * y + kz * z) ^ 2 * (h.quad x y z) ^ 2) =
        (1 / 105 : ℝ) *
          ((kx ^ 2 + ky ^ 2 + kz ^ 2) * (h.tr ^ 2 + 2 * h.trSq)
           + 4 * h.tr * h.quad kx ky kz
           + 8 * h.vecNormSq kx ky kz)) ∧
    (∀ (h : Sym3) (kx ky kz : ℝ),
      h.tr = 0 → h.vecNormSq kx ky kz = 0 →
      leb26Sum 1 1 1 (fun x y z => (kx * x + ky * y + kz * z) ^ 2 * (h.quad x y z) ^ 2) =
        (2 / 105 : ℝ) * (kx ^ 2 + ky ^ 2 + kz ^ 2) * h.trSq) := by
  have h4 :
      ∀ (h : Sym3) (kx ky kz : ℝ),
        leb26Sum 1 1 1 (fun x y z => (kx * x + ky * y + kz * z) ^ 2 * (h.quad x y z) ^ 2) =
          (1 / 105 : ℝ) *
            ((kx ^ 2 + ky ^ 2 + kz ^ 2) * (h.tr ^ 2 + 2 * h.trSq)
             + 4 * h.tr * h.quad kx ky kz
             + 8 * h.vecNormSq kx ky kz) := by
    intro h kx ky kz
    simp only [leb26Sum, Sym3.quad, Sym3.tr, Sym3.trSq, Sym3.vecNormSq]
    field_simp [sqrt2_ne0, sqrt3_ne0]
    ring_nf
    simp only [sqrt2_p6, sqrt3_p6]
    ring
  refine ⟨?_, ?_, ?_, ?_, ?_, h4, ?_⟩
  · unfold leb26Sum; norm_num
  · intro kx ky kz
    simp only [leb26Sum]
    field_simp [sqrt2_ne0, sqrt3_ne0]
    ring_nf
    simp only [sqrt2_p2, sqrt3_p2]
    ring
  · intro kx ky kz
    simp only [leb26Sum]
    field_simp [sqrt2_ne0, sqrt3_ne0]
    ring_nf
    simp only [sqrt2_p4, sqrt3_p4]
    ring
  · intro kx ky kz
    simp only [leb26Sum]
    field_simp [sqrt2_ne0, sqrt3_ne0]
    ring_nf
    simp only [sqrt2_p6, sqrt3_p6]
    ring
  · intro h
    simp only [leb26Sum, Sym3.quad, Sym3.tr, Sym3.trSq]
    field_simp [sqrt2_ne0, sqrt3_ne0]
    ring_nf
    simp only [sqrt2_p4, sqrt3_p4]
    ring
  · intro h kx ky kz htr hvn
    rw [h4 h kx ky kz, htr, hvn]
    ring

/-! ## Section 2: Sum-of-Squares Positivity & Acoustic Schur-Complement Envelope Theorem -/

/-- Finite-dimensional block-quadratic energy
`Q(h, u) = (1/2) (⟨h, A h⟩ + 2 ⟨h, B u⟩ + ⟨u, C u⟩)`. -/
def blockQuad {m n : ℕ}
    (A : Matrix (Fin m) (Fin m) ℝ)
    (B : Matrix (Fin m) (Fin n) ℝ)
    (C : Matrix (Fin n) (Fin n) ℝ)
    (h : Fin m → ℝ) (u : Fin n → ℝ) : ℝ :=
  (1 / 2 : ℝ) * (dotProduct h (A.mulVec h) + 2 * dotProduct h (B.mulVec u)
    + dotProduct u (C.mulVec u))

private lemma dotProduct_mulVec_transpose {m n : ℕ}
    (M : Matrix (Fin m) (Fin n) ℝ) (u : Fin m → ℝ) (v : Fin n → ℝ) :
    dotProduct u (M.mulVec v) = dotProduct (Mᵀ.mulVec u) v := by
  simp only [dotProduct, Matrix.mulVec, Matrix.transpose_apply, Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  ring

/-- **Theorem 2 — Global Sum-of-Squares Ghost-Freedom & Acoustic Schur-Complement Envelope Theorem:**
1. For ANY finite bond set `ι`, ANY nonnegative living bond stiffness field `s : ι → ℝ` (`s e ≥ 0`),
   ANY nonnegative `β_vol ≥ 0`, and ANY bond strains `dDev, dBar : ι → ℝ`, the microscopic
   bond-curvature energy `(1/2) ∑_e s e * (dDev e² + β_vol * dBar e²)` is nonnegative
   (zero ghosts on arbitrary spatially inhomogeneous living thermal backgrounds);
2. For ANY finite-dimensional symmetric block-quadratic energy `Q(h, u)` with `C` symmetric
   positive-definite (`∀ v ≠ 0, 0 < vᵀ C v`, applied on a periodic lattice to the finite-dimensional
   zero-mean vertex-displacement subspace) and inverse `Cinv` (`C * Cinv = 1, Cinvᵀ = Cinv`),
   setting `u*(h) = -Cinv (Bᵀ h)` satisfies:
   - Exact global minimization `Q(h, u*(h)) ≤ Q(h, u)` for every `u` (with strict inequality
     for every `u ≠ u*(h)`),
   - Exact Schur-complement energy identity `Q(h, u*(h)) = (1/2) hᵀ (A - B Cinv Bᵀ) h`,
   - Exact positivity transfer `(∀ h u, 0 ≤ Q(h, u)) → (∀ h, 0 ≤ hᵀ (A - B Cinv Bᵀ) h)`,
   - Exact Envelope Theorem gradient identity: for every perturbation `δh`,
     `HasDerivAt (fun t => Q(h + t • δh, u*(h + t • δh))) (⟨A h + B u*(h), δh⟩) 0`. -/
theorem deviatoric_volume_sum_of_squares_positivity_and_schur_envelope :
    (∀ {ι : Type*} (S : Finset ι) (s dDev dBar : ι → ℝ) (βvol : ℝ),
      (∀ e ∈ S, 0 ≤ s e) → 0 ≤ βvol →
      0 ≤ (1 / 2 : ℝ) * ∑ e ∈ S, s e * (dDev e ^ 2 + βvol * dBar e ^ 2)) ∧
    (∀ {m n : ℕ}
      (A : Matrix (Fin m) (Fin m) ℝ)
      (B : Matrix (Fin m) (Fin n) ℝ)
      (C Cinv : Matrix (Fin n) (Fin n) ℝ),
      A.IsSymm → C.IsSymm → Cinv.IsSymm →
      C * Cinv = 1 →
      (∀ v : Fin n → ℝ, v ≠ 0 → 0 < dotProduct v (C.mulVec v)) →
      let uStar : (Fin m → ℝ) → (Fin n → ℝ) := fun h => -(Cinv.mulVec (Bᵀ.mulVec h))
      let schur : Matrix (Fin m) (Fin m) ℝ := A - B * Cinv * Bᵀ
      (∀ h u, blockQuad A B C h (uStar h) ≤ blockQuad A B C h u ∧
        (u ≠ uStar h → blockQuad A B C h (uStar h) < blockQuad A B C h u)) ∧
      (∀ h, blockQuad A B C h (uStar h) = (1 / 2 : ℝ) * dotProduct h (schur.mulVec h)) ∧
      ((∀ h u, 0 ≤ blockQuad A B C h u) → ∀ h, 0 ≤ dotProduct h (schur.mulVec h)) ∧
      (∀ h δh,
        HasDerivAt (fun t : ℝ => blockQuad A B C (h + t • δh) (uStar (h + t • δh)))
          (dotProduct (A.mulVec h + B.mulVec (uStar h)) δh) 0)) := by
  constructor
  · intro ι S s dDev dBar βvol hs hβ
    apply mul_nonneg (by norm_num)
    apply Finset.sum_nonneg
    intro e he
    exact mul_nonneg (hs e he) (add_nonneg (sq_nonneg _) (mul_nonneg hβ (sq_nonneg _)))
  · intro m n A B C Cinv hAsym hCsym hCisym hCCinv hCpos uStar schur
    have hCu : ∀ h : Fin m → ℝ, C.mulVec (uStar h) = -(Bᵀ.mulVec h) := by
      intro h
      change C.mulVec (-(Cinv.mulVec (Bᵀ.mulVec h))) = -(Bᵀ.mulVec h)
      rw [Matrix.mulVec_neg, Matrix.mulVec_mulVec, hCCinv, Matrix.one_mulVec]
    have hQuadSplit : ∀ (h : Fin m → ℝ) (u : Fin n → ℝ),
        blockQuad A B C h u =
          blockQuad A B C h (uStar h)
          + (1 / 2 : ℝ) * dotProduct (u - uStar h) (C.mulVec (u - uStar h)) := by
      intro h u
      set w := u - uStar h
      have hu : u = uStar h + w := by ext i; simp [w]
      rw [hu]
      unfold blockQuad
      have h1 : B.mulVec (uStar h + w) = B.mulVec (uStar h) + B.mulVec w :=
        Matrix.mulVec_add B (uStar h) w
      have h2 : C.mulVec (uStar h + w) = C.mulVec (uStar h) + C.mulVec w :=
        Matrix.mulVec_add C (uStar h) w
      have hcross1 : dotProduct h (B.mulVec w) = dotProduct (Bᵀ.mulVec h) w :=
        dotProduct_mulVec_transpose B h w
      have hcross2 : dotProduct (uStar h) (C.mulVec w) = dotProduct (C.mulVec (uStar h)) w := by
        rw [dotProduct_mulVec_transpose C (uStar h) w, hCsym.eq]
      have hcross3 : dotProduct w (C.mulVec (uStar h)) = dotProduct (C.mulVec (uStar h)) w :=
        dotProduct_comm _ _
      rw [h1, h2, dotProduct_add, dotProduct_add, add_dotProduct, add_dotProduct,
        hcross1, hcross2, hcross3, hCu h]
      simp only [neg_dotProduct]
      ring
    have hSchurEq : ∀ h : Fin m → ℝ,
        blockQuad A B C h (uStar h) = (1 / 2 : ℝ) * dotProduct h (schur.mulVec h) := by
      intro h
      unfold blockQuad
      have h1 : dotProduct (uStar h) (C.mulVec (uStar h)) =
          -(dotProduct h (B.mulVec (uStar h))) := by
        rw [hCu h, dotProduct_neg, dotProduct_comm, ← dotProduct_mulVec_transpose B h (uStar h)]
      have h2 : B.mulVec (uStar h) = -((B * Cinv * Bᵀ).mulVec h) := by
        change B.mulVec (-(Cinv.mulVec (Bᵀ.mulVec h))) = _
        rw [Matrix.mulVec_neg, Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, Matrix.mul_assoc]
      have h3 : schur.mulVec h = A.mulVec h - (B * Cinv * Bᵀ).mulVec h := by
        change (A - B * Cinv * Bᵀ).mulVec h = _
        rw [Matrix.sub_mulVec]
      rw [h1, h2, h3, dotProduct_sub, dotProduct_neg]
      ring
    have hSchurSym : schur.IsSymm := by
      change (A - B * Cinv * Bᵀ)ᵀ = A - B * Cinv * Bᵀ
      rw [Matrix.transpose_sub, hAsym.eq, Matrix.transpose_mul, Matrix.transpose_mul,
        Matrix.transpose_transpose, hCisym.eq, Matrix.mul_assoc]
    refine ⟨?_, hSchurEq, ?_, ?_⟩
    · intro h u
      rw [hQuadSplit h u]
      constructor
      · by_cases hw : u - uStar h = 0
        · rw [hw, Matrix.mulVec_zero, dotProduct_zero]; linarith
        · linarith [hCpos (u - uStar h) hw]
      · intro hne
        have hw : u - uStar h ≠ 0 := sub_ne_zero.mpr hne
        linarith [hCpos (u - uStar h) hw]
    · intro hQ h
      have hnonneg := hQ h (uStar h)
      rw [hSchurEq h] at hnonneg
      linarith
    · intro h δh
      have hfun : (fun t : ℝ => blockQuad A B C (h + t • δh) (uStar (h + t • δh))) =
          (fun t : ℝ =>
            (1 / 2 : ℝ) * dotProduct h (schur.mulVec h)
            + t * dotProduct (schur.mulVec h) δh
            + (1 / 2 : ℝ) * t ^ 2 * dotProduct δh (schur.mulVec δh)) := by
        funext t
        rw [hSchurEq (h + t • δh), Matrix.mulVec_add, Matrix.mulVec_smul,
          add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
          smul_dotProduct, dotProduct_smul]
        have hsym : dotProduct h (schur.mulVec δh) = dotProduct (schur.mulVec h) δh := by
          rw [dotProduct_mulVec_transpose schur h δh, hSchurSym.eq]
        have hcomm : dotProduct δh (schur.mulVec h) = dotProduct (schur.mulVec h) δh :=
          dotProduct_comm _ _
        rw [hsym, hcomm]
        simp only [smul_eq_mul]
        ring
      have hgrad : schur.mulVec h = A.mulVec h + B.mulVec (uStar h) := by
        change (A - B * Cinv * Bᵀ).mulVec h = A.mulVec h + B.mulVec (-(Cinv.mulVec (Bᵀ.mulVec h)))
        rw [Matrix.sub_mulVec, Matrix.mulVec_neg, Matrix.mulVec_mulVec, Matrix.mulVec_mulVec,
          Matrix.mul_assoc, sub_eq_add_neg]
      rw [hfun, ← hgrad]
      have hd1 : HasDerivAt (fun _ : ℝ => (1 / 2 : ℝ) * dotProduct h (schur.mulVec h)) 0 0 :=
        hasDerivAt_const 0 _
      have hd2 : HasDerivAt (fun t : ℝ => t * dotProduct (schur.mulVec h) δh)
          (1 * dotProduct (schur.mulVec h) δh) 0 :=
        (hasDerivAt_id (0 : ℝ)).mul_const _
      have hd3 : HasDerivAt (fun t : ℝ => (1 / 2 : ℝ) * t ^ 2 * dotProduct δh (schur.mulVec δh))
          ((1 / 2 : ℝ) * (2 * (0 : ℝ)) * dotProduct δh (schur.mulVec δh)) 0 := by
        have hp : HasDerivAt (fun t : ℝ => t ^ 2) (2 * (0 : ℝ)) 0 := by
          simpa using hasDerivAt_pow 2 (0 : ℝ)
        exact (hp.const_mul (1 / 2 : ℝ)).mul_const _
      convert (hd1.add hd2).add hd3 using 1
      ring

/-! ## Section 3: Exact Continuum Schur-Complement Spectrum & Cauchy-Breaking Rational Law -/

/-- Exact continuum 26-bond deviatoric + volume-curvature energy density at axial wavevector
`k = (q, 0, 0)` (representative of ALL 3D directions by Theorem 1's exact SO(3) isotropy)
for symmetric strain `h = (hxx, hyy, hzz, hxy, hxz, hyz)` and vertex wavevector-coupled
vector `w = (wx, wy, wz) = (i q u_x, i q u_y, i q u_z)`:
`E_cont(q, β_vol; h, w) = ∑_e w_e (q d̂_x)² [ (ε_e - ε̄)² + β_vol ε̄² ]`,
where `ε_e = d̂ᵀ h d̂ - d̂_x (d̂ · w)` and `ε̄ = ∑_e w_e ε_e = (1/3) (Tr h - w_x)`. -/
def continuumBondEnergy (q βvol : ℝ) (h : Sym3) (wx wy wz : ℝ) : ℝ :=
  let εbar := (1 / 3 : ℝ) * (h.tr - wx)
  leb26Sum 1 1 1 (fun x y z =>
    let ε := h.quad x y z - x * (wx * x + wy * y + wz * z)
    (q * x) ^ 2 * ((ε - εbar) ^ 2 + βvol * εbar ^ 2))

private lemma continuumBondEnergy_eq (q βvol : ℝ) (h : Sym3) (wx wy wz : ℝ) :
    continuumBondEnergy q βvol h wx wy wz =
      q ^ 2 * (
        (1 / 105 : ℝ) * (15 * (h.hxx - wx) ^ 2 + 3 * h.hyy ^ 2 + 3 * h.hzz ^ 2
          + 6 * (h.hxx - wx) * (h.hyy + h.hzz) + 2 * h.hyy * h.hzz
          + 12 * (h.hxy - wy / 2) ^ 2 + 12 * (h.hxz - wz / 2) ^ 2 + 4 * h.hyz ^ 2)
        - (2 / 45 : ℝ) * (h.tr - wx) * (3 * (h.hxx - wx) + h.hyy + h.hzz)
        + ((1 + βvol) / 27 : ℝ) * (h.tr - wx) ^ 2) := by
  simp only [continuumBondEnergy, leb26Sum, Sym3.quad, Sym3.tr]
  field_simp [sqrt2_ne0, sqrt3_ne0]
  ring_nf
  simp only [sqrt2_p2, sqrt3_p2, sqrt2_p4, sqrt3_p4, sqrt2_p6, sqrt3_p6]
  ring

/-- Exact continuum rational conformal-to-TT eigenvalue ratio
`c_conf(β_vol) = λ_TrT(β_vol) / λ_TT = 385 β_vol / (44 + 35 β_vol)`. -/
def cConf (βvol : ℝ) : ℝ :=
  385 * βvol / (44 + 35 * βvol)

/-- **Theorem 3 — Exact Continuum Schur-Complement Spin-2 Spectrum & Cauchy-Breaking Law:**
For ANY `q ≠ 0` and ANY `βvol ≥ 0`, explicitly expanding the 26-bond Lebedev-26 deviatoric +
volume-curvature energy `continuumBondEnergy q βvol h wx wy wz` proves:
1. **Exact 3D Diffeomorphism Annihilation (Free Vertices):** for ANY pure spatial diffeomorphism
   `h = diffGauge q 0 0 ξx ξy ξz`, relaxing vertices to `w = (2 q ξx, 2 q ξy, 2 q ξz)` gives
   `continuumBondEnergy = 0` identically — whereas pinning vertices (`w = 0`) leaves strictly
   positive gauge energy for nonzero `(ξx, ξy, ξz)` (proving free vertex relaxation is essential!);
2. **Exact Isotropic, `βvol`-Independent Massless TT Eigenvalues:** on pure `TT+`
   (`hyy = 1/√2, hzz = -1/√2`) and `TT×` (`hyz = 1/√2`), `w = 0` globally minimizes the energy
   over all `(wx, wy, wz) ∈ ℝ³` with exact degenerate eigenvalues `λ_TT+ = λ_TT× = (2/105) q²`;
3. **Exact Cauchy-Breaking Conformal Eigenvalue Law:** on the normalized transverse-trace mode
   `h_TrT` (`hyy = 1/√2, hzz = 1/√2`), the unique vertex minimizer is
   `wx* = √2 * (35 βvol - 22) / (44 + 35 βvol)` (with `wy* = wz* = 0`), yielding exact
   Schur-complement energy `λ_TrT(βvol) = (2/105) q² * cConf(βvol)`, which equals:
   - `0` at pure deviatoric `βvol = 0`,
   - exact Einstein ratio `cConf(βvol) = 1` **if and only if** `βvol = 22 / 175`,
   - exact Cauchy central-spring ratio `cConf(11 / 60) = 7 / 5`! -/
theorem microscopic_schur_complement_spectrum_and_cauchy_breaking :
    (∀ q βvol ξx ξy ξz : ℝ,
      continuumBondEnergy q βvol (Sym3.diffGauge q 0 0 ξx ξy ξz)
        (2 * q * ξx) (2 * q * ξy) (2 * q * ξz) = 0) ∧
    (∀ q βvol ξx ξy ξz : ℝ, q ≠ 0 → 0 ≤ βvol → (ξx ≠ 0 ∨ ξy ≠ 0 ∨ ξz ≠ 0) →
      0 < continuumBondEnergy q βvol (Sym3.diffGauge q 0 0 ξx ξy ξz) 0 0 0) ∧
    (∀ q βvol : ℝ, 0 ≤ βvol →
      let hPlus : Sym3 := ⟨0, 1 / Real.sqrt 2, -1 / Real.sqrt 2, 0, 0, 0⟩
      let hCross : Sym3 := ⟨0, 0, 0, 0, 0, 1 / Real.sqrt 2⟩
      continuumBondEnergy q βvol hPlus 0 0 0 = (2 / 105 : ℝ) * q ^ 2 ∧
      (∀ wx wy wz : ℝ,
        continuumBondEnergy q βvol hPlus 0 0 0 ≤
          continuumBondEnergy q βvol hPlus wx wy wz) ∧
      continuumBondEnergy q βvol hCross 0 0 0 = (2 / 105 : ℝ) * q ^ 2 ∧
      (∀ wx wy wz : ℝ,
        continuumBondEnergy q βvol hCross 0 0 0 ≤
          continuumBondEnergy q βvol hCross wx wy wz)) ∧
    (∀ q βvol : ℝ, 0 ≤ βvol →
      let hTrT : Sym3 := ⟨0, 1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0, 0⟩
      let wxStar : ℝ := Real.sqrt 2 * (35 * βvol - 22) / (44 + 35 * βvol)
      continuumBondEnergy q βvol hTrT wxStar 0 0 = (2 / 105 : ℝ) * q ^ 2 * cConf βvol ∧
      (∀ wx wy wz : ℝ,
        continuumBondEnergy q βvol hTrT wxStar 0 0 ≤
          continuumBondEnergy q βvol hTrT wx wy wz)) ∧
    (cConf 0 = 0 ∧
      (∀ βvol : ℝ, 0 ≤ βvol → (cConf βvol = 1 ↔ βvol = 22 / 175)) ∧
      cConf (11 / 60) = 7 / 5) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro q βvol ξx ξy ξz
    rw [continuumBondEnergy_eq]
    simp only [Sym3.diffGauge, Sym3.tr]
    ring
  · intro q βvol ξx ξy ξz hq hβ hne
    rw [continuumBondEnergy_eq]
    have hsimp :
        q ^ 2 *
          ((1 / 105 : ℝ) *
              (15 * ((Sym3.diffGauge q 0 0 ξx ξy ξz).hxx - 0) ^ 2
                + 3 * (Sym3.diffGauge q 0 0 ξx ξy ξz).hyy ^ 2
                + 3 * (Sym3.diffGauge q 0 0 ξx ξy ξz).hzz ^ 2
                + 6 * ((Sym3.diffGauge q 0 0 ξx ξy ξz).hxx - 0) *
                    ((Sym3.diffGauge q 0 0 ξx ξy ξz).hyy + (Sym3.diffGauge q 0 0 ξx ξy ξz).hzz)
                + 2 * (Sym3.diffGauge q 0 0 ξx ξy ξz).hyy * (Sym3.diffGauge q 0 0 ξx ξy ξz).hzz
                + 12 * ((Sym3.diffGauge q 0 0 ξx ξy ξz).hxy - 0 / 2) ^ 2
                + 12 * ((Sym3.diffGauge q 0 0 ξx ξy ξz).hxz - 0 / 2) ^ 2
                + 4 * (Sym3.diffGauge q 0 0 ξx ξy ξz).hyz ^ 2)
            - (2 / 45 : ℝ) * ((Sym3.diffGauge q 0 0 ξx ξy ξz).tr - 0) *
                (3 * ((Sym3.diffGauge q 0 0 ξx ξy ξz).hxx - 0)
                  + (Sym3.diffGauge q 0 0 ξx ξy ξz).hyy + (Sym3.diffGauge q 0 0 ξx ξy ξz).hzz)
            + (1 + βvol) / 27 * ((Sym3.diffGauge q 0 0 ξx ξy ξz).tr - 0) ^ 2) =
        q ^ 4 * (((44 + 35 * βvol) / 945 : ℝ) * (2 * ξx) ^ 2
          + (4 / 35 : ℝ) * ξy ^ 2 + (4 / 35 : ℝ) * ξz ^ 2) := by
      simp only [Sym3.diffGauge, Sym3.tr]; ring
    rw [hsimp]
    have hq4 : 0 < q ^ 4 := by positivity
    apply mul_pos hq4
    have hcx : 0 < (44 + 35 * βvol) / 945 := by linarith
    rcases hne with hx | hy | hz
    · have : 0 < (2 * ξx) ^ 2 := by positivity
      nlinarith [sq_nonneg ξy, sq_nonneg ξz]
    · have : 0 < ξy ^ 2 := by positivity
      nlinarith [sq_nonneg (2 * ξx), sq_nonneg ξz]
    · have : 0 < ξz ^ 2 := by positivity
      nlinarith [sq_nonneg (2 * ξx), sq_nonneg ξy]
  · intro q βvol hβ
    have hPlusSplit : ∀ wx wy wz : ℝ,
        continuumBondEnergy q βvol ⟨0, 1 / Real.sqrt 2, -1 / Real.sqrt 2, 0, 0, 0⟩ wx wy wz =
          (2 / 105 : ℝ) * q ^ 2
          + q ^ 2 * (((44 + 35 * βvol) / 945 : ℝ) * wx ^ 2
            + (1 / 35 : ℝ) * wy ^ 2 + (1 / 35 : ℝ) * wz ^ 2) := by
      intro wx wy wz
      rw [continuumBondEnergy_eq]
      simp only [Sym3.tr]
      field_simp [sqrt2_ne0]
      ring_nf
      simp only [sqrt2_p2]
      ring
    have hCrossSplit : ∀ wx wy wz : ℝ,
        continuumBondEnergy q βvol ⟨0, 0, 0, 0, 0, 1 / Real.sqrt 2⟩ wx wy wz =
          (2 / 105 : ℝ) * q ^ 2
          + q ^ 2 * (((44 + 35 * βvol) / 945 : ℝ) * wx ^ 2
            + (1 / 35 : ℝ) * wy ^ 2 + (1 / 35 : ℝ) * wz ^ 2) := by
      intro wx wy wz
      rw [continuumBondEnergy_eq]
      simp only [Sym3.tr]
      field_simp [sqrt2_ne0]
      ring_nf
      simp only [sqrt2_p2]
      ring
    have hQuadNonneg : ∀ wx wy wz : ℝ,
        0 ≤ q ^ 2 * (((44 + 35 * βvol) / 945 : ℝ) * wx ^ 2
          + (1 / 35 : ℝ) * wy ^ 2 + (1 / 35 : ℝ) * wz ^ 2) := by
      intro wx wy wz
      apply mul_nonneg (sq_nonneg q)
      apply add_nonneg
      · apply add_nonneg
        · exact mul_nonneg (by linarith) (sq_nonneg _)
        · exact mul_nonneg (by norm_num) (sq_nonneg _)
      · exact mul_nonneg (by norm_num) (sq_nonneg _)
    refine ⟨?_, ?_, ?_, ?_⟩
    · rw [hPlusSplit]; ring
    · intro wx wy wz; rw [hPlusSplit, hPlusSplit]; linarith [hQuadNonneg wx wy wz]
    · rw [hCrossSplit]; ring
    · intro wx wy wz; rw [hCrossSplit, hCrossSplit]; linarith [hQuadNonneg wx wy wz]
  · intro q βvol hβ
    have hden : 44 + 35 * βvol ≠ 0 := by linarith
    have hden_pos : 0 < 44 + 35 * βvol := by linarith
    have hComplete : ∀ wx wy wz : ℝ,
        continuumBondEnergy q βvol ⟨0, 1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0, 0⟩ wx wy wz =
          (2 / 105 : ℝ) * q ^ 2 * cConf βvol
          + q ^ 2 * (((44 + 35 * βvol) / 945 : ℝ) *
              (wx - Real.sqrt 2 * (35 * βvol - 22) / (44 + 35 * βvol)) ^ 2
            + (1 / 35 : ℝ) * wy ^ 2 + (1 / 35 : ℝ) * wz ^ 2) := by
      intro wx wy wz
      rw [continuumBondEnergy_eq]
      simp only [Sym3.tr, cConf]
      field_simp [sqrt2_ne0, hden]
      ring_nf
      simp only [sqrt2_p2, sqrt2_p3, sqrt2_p4]
      ring
    constructor
    · rw [hComplete]; ring
    · intro wx wy wz
      rw [hComplete, hComplete]
      have hsq : 0 ≤ q ^ 2 * (((44 + 35 * βvol) / 945 : ℝ) *
          (wx - Real.sqrt 2 * (35 * βvol - 22) / (44 + 35 * βvol)) ^ 2
        + (1 / 35 : ℝ) * wy ^ 2 + (1 / 35 : ℝ) * wz ^ 2) := by
        apply mul_nonneg (sq_nonneg q)
        apply add_nonneg
        · apply add_nonneg
          · exact mul_nonneg (by positivity) (sq_nonneg _)
          · exact mul_nonneg (by norm_num) (sq_nonneg _)
        · exact mul_nonneg (by norm_num) (sq_nonneg _)
      linarith
  · refine ⟨?_, ?_, ?_⟩
    · unfold cConf; norm_num
    · intro βvol hβ
      have hden : 44 + 35 * βvol ≠ 0 := by linarith
      unfold cConf
      rw [div_eq_one_iff_eq hden]
      constructor <;> intro h <;> linarith
    · unfold cConf; norm_num

/-! ## Section 4: Microscopic 26-Bond Linearized 3D Ricci Coupling, Exact `1/r` & PPN-γ -/

/-- Exact static conformal-lapse functional after Acoustic Schur-complement elimination of `u`:
`E_static(q, c_conf, ρ; Ψ, Φ) = (8/105) q² (c_conf Ψ² - 2 Φ Ψ) + ρ Φ`. -/
def staticConformalLapseEnergy (q c_conf ρ Ψ Φ : ℝ) : ℝ :=
  (8 / 105 : ℝ) * q ^ 2 * (c_conf * Ψ ^ 2 - 2 * Φ * Ψ) + ρ * Φ

/-- **Theorem 4 — Microscopic 26-Bond Linearized 3D Ricci Identity, Conditional 2-Mode `1/r`, & PPN-γ:**
1. Summing the single microscopic linear combination `(4/5) ε̄ - ε̃_e = (9/5) ε̄ - ε_e` weighted
   by `(k · d̂_e)²` over all 26 directed Lebedev-26 bonds yields the **EXACT linearized 3D Ricci
   scalar** `-(2/15) R⁽³⁾_lin[h](k) = (2/15) (‖k‖² Tr h - kᵀ h k)` for ALL `k ∈ ℝ³` and ALL `h`;
2. It vanishes identically on EVERY pure 3D spatial diffeomorphism `h = diffGauge k ξ`;
3. Conditional on the calibrated 2-mode conformal-lapse reduction `staticConformalLapseEnergy`
   (`κ_Φ = 2/7`, verified numerically against the full 10-field lattice in `G0.7`), its exact
   partial derivatives `HasDerivAt` w.r.t. `Ψ` and `Φ` produce the 2×2 stationary system whose
   unique solution for `q ≠ 0, βvol > 0` satisfies exact `1/q²` (`1/r`!) scaling:
   `Ψ = (105 / 16) (ρ / q²)`, `Φ = (105 / 16) cConf(βvol) (ρ / q²)`,
   and exact PPN ratio `γ_PPN(βvol) = Ψ / Φ = 1 / cConf(βvol) = (44 + 35 βvol) / (385 βvol)`:
   - `γ_PPN = 5/7` at the central-spring Cauchy point `βvol = 11/60`,
   - `γ_PPN = +1` **if and only if** `βvol = 22/175`! -/
theorem microscopic_ricci_bond_coupling_exact_1overr_and_ppn_gamma :
    (∀ (h : Sym3) (kx ky kz : ℝ),
      let εbar := (1 / 3 : ℝ) * h.tr
      leb26Sum 1 1 1 (fun x y z =>
        (kx * x + ky * y + kz * z) ^ 2 * ((4 / 5 : ℝ) * εbar - (h.quad x y z - εbar))) =
      (2 / 15 : ℝ) * ((kx ^ 2 + ky ^ 2 + kz ^ 2) * h.tr - h.quad kx ky kz)) ∧
    (∀ kx ky kz ξx ξy ξz : ℝ,
      let h := Sym3.diffGauge kx ky kz ξx ξy ξz
      (kx ^ 2 + ky ^ 2 + kz ^ 2) * h.tr - h.quad kx ky kz = 0) ∧
    (∀ (q c_conf ρ Ψ Φ : ℝ),
      HasDerivAt (fun ψ : ℝ => staticConformalLapseEnergy q c_conf ρ ψ Φ)
        ((16 / 105 : ℝ) * q ^ 2 * (c_conf * Ψ - Φ)) Ψ ∧
      HasDerivAt (fun φ : ℝ => staticConformalLapseEnergy q c_conf ρ Ψ φ)
        (-(16 / 105 : ℝ) * q ^ 2 * Ψ + ρ) Φ) ∧
    (∀ (q βvol ρ Ψ Φ : ℝ), q ≠ 0 → 0 < βvol →
      (((16 / 105 : ℝ) * q ^ 2 * (cConf βvol * Ψ - Φ) = 0 ∧
        -(16 / 105 : ℝ) * q ^ 2 * Ψ + ρ = 0) ↔
       (Ψ = (105 / 16 : ℝ) * (ρ / q ^ 2) ∧
        Φ = (105 / 16 : ℝ) * cConf βvol * (ρ / q ^ 2)))) ∧
    (∀ βvol : ℝ, 0 < βvol →
      (1 / cConf βvol = (44 + 35 * βvol) / (385 * βvol)) ∧
      (1 / cConf (11 / 60) = 5 / 7) ∧
      (1 / cConf βvol = 1 ↔ βvol = 22 / 175)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro h kx ky kz
    simp only [leb26Sum, Sym3.quad, Sym3.tr]
    field_simp [sqrt2_ne0, sqrt3_ne0]
    ring_nf
    simp only [sqrt2_p2, sqrt3_p2, sqrt2_p4, sqrt3_p4]
    ring
  · intro kx ky kz ξx ξy ξz
    simp only [Sym3.diffGauge, Sym3.tr, Sym3.quad]
    ring
  · intro q c_conf ρ Ψ Φ
    constructor
    · unfold staticConformalLapseEnergy
      have hp : HasDerivAt (fun ψ : ℝ => ψ ^ 2) (2 * Ψ) Ψ := by
        simpa using hasDerivAt_pow 2 Ψ
      have h1 : HasDerivAt (fun ψ : ℝ => c_conf * ψ ^ 2 - 2 * Φ * ψ)
          (c_conf * (2 * Ψ) - 2 * Φ * 1) Ψ :=
        (hp.const_mul c_conf).sub ((hasDerivAt_id Ψ).const_mul (2 * Φ))
      have h2 := (h1.const_mul ((8 / 105 : ℝ) * q ^ 2)).add (hasDerivAt_const Ψ (ρ * Φ))
      convert h2 using 1
      ring
    · unfold staticConformalLapseEnergy
      have h1 : HasDerivAt (fun φ : ℝ => c_conf * Ψ ^ 2 - 2 * φ * Ψ)
          (0 - 2 * 1 * Ψ) Φ :=
        (hasDerivAt_const Φ (c_conf * Ψ ^ 2)).sub (((hasDerivAt_id Φ).const_mul 2).mul_const Ψ)
      have h2 := (h1.const_mul ((8 / 105 : ℝ) * q ^ 2)).add ((hasDerivAt_id Φ).const_mul ρ)
      convert h2 using 1
      ring
  · intro q βvol ρ Ψ Φ hq hβ
    have hq2 : q ^ 2 ≠ 0 := pow_ne_zero 2 hq
    constructor
    · rintro ⟨h1, h2eq⟩
      have hPsi : Ψ = (105 / 16 : ℝ) * (ρ / q ^ 2) := by
        field_simp [hq2]
        linarith
      have hPhiEq : cConf βvol * Ψ - Φ = 0 := by
        have hfac : (16 / 105 : ℝ) * q ^ 2 ≠ 0 := by positivity
        exact (mul_eq_zero.mp h1).resolve_left hfac
      have hPhi : Φ = (105 / 16 : ℝ) * cConf βvol * (ρ / q ^ 2) := by
        rw [← sub_eq_zero.mp hPhiEq, hPsi]
        ring
      exact ⟨hPsi, hPhi⟩
    · rintro ⟨hPsi, hPhi⟩
      rw [hPsi, hPhi]
      constructor
      · field_simp [hq2]; ring
      · field_simp [hq2]; ring
  · intro βvol hβ
    have hden : 44 + 35 * βvol ≠ 0 := by linarith
    have hnum : 385 * βvol ≠ 0 := by linarith
    refine ⟨?_, ?_, ?_⟩
    · unfold cConf; field_simp [hden, hnum]
    · unfold cConf; norm_num
    · unfold cConf
      rw [one_div_div, div_eq_one_iff_eq hnum]
      constructor <;> intro h <;> linarith

/-! ## Section 5: Fixed-Topology Solid Shear Mass Gap & Static PPN Obstruction -/

/-- **Theorem 5 — Fixed-Topology Solid Shear Mass Gap & Conditional Static PPN Obstruction:**
1. Bare solid shear spring `m_s² ∑_e w_e (d̂_eᵀ h d̂_e - d̂_x (d̂ · w))²` evaluated at `q → 0`
   gives exact mass gaps:
   - `λ_TT+(0) = λ_TT×(0) = (2/15) m_s²` (both pinned and vertex-relaxed),
   - `λ_TrT_pinned(0) = (4/15) m_s²` reducing via vertex relaxation `w_x* = √2 / 3` to exact
     Schur-complement gap `λ_TrT_schur(0) = (2/9) m_s²` (exact ratio `5 / 3` over TT!);
2. Taking the static 2-mode coupled conformal-lapse solid-shear stationary equations
   `(((16/105) q² + 2 M_s²) Ψ = (16/105) q² Φ, (16/105) q² Ψ = ρ)` as algebraic hypotheses
   with `M_s² > 0` proves:
   - `γ_PPN_solid(q) = Ψ / Φ = ((8/105) q²) / ((8/105) q² + M_s²) ∈ (0, 1)` (strictly `< 1`),
   - For ANY tolerance `ε > 0`, `γ_PPN_solid(q) < ε` whenever `0 < q² < (105 / 8) ε M_s²`
     (PPN-γ collapses to `0` at long distances!),
   - `Φ(q) = (105 / 16) (ρ / q²) * (1 + (105 / 8) M_s² / q²)` breaks Newtonian `1/q²` scaling. -/
theorem solid_shear_mass_gap_and_ppn_obstruction :
    (∀ ms2 : ℝ,
      let hPlus : Sym3 := ⟨0, 1 / Real.sqrt 2, -1 / Real.sqrt 2, 0, 0, 0⟩
      let hCross : Sym3 := ⟨0, 0, 0, 0, 0, 1 / Real.sqrt 2⟩
      let hTrT : Sym3 := ⟨0, 1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0, 0⟩
      ms2 * leb26Sum 1 1 1 (fun x y z => (hPlus.quad x y z) ^ 2) = (2 / 15 : ℝ) * ms2 ∧
      ms2 * leb26Sum 1 1 1 (fun x y z => (hCross.quad x y z) ^ 2) = (2 / 15 : ℝ) * ms2 ∧
      ms2 * leb26Sum 1 1 1 (fun x y z => (hTrT.quad x y z) ^ 2) = (4 / 15 : ℝ) * ms2 ∧
      (∀ wx wy wz : ℝ,
        0 ≤ ms2 →
        (2 / 9 : ℝ) * ms2 ≤
          ms2 * leb26Sum 1 1 1 (fun x y z =>
            (hTrT.quad x y z - x * (wx * x + wy * y + wz * z)) ^ 2)) ∧
      ms2 * leb26Sum 1 1 1 (fun x y z =>
        (hTrT.quad x y z - x * ((Real.sqrt 2 / 3) * x)) ^ 2) = (2 / 9 : ℝ) * ms2) ∧
    (∀ q Ms2 ρ Ψ Φ : ℝ, q ≠ 0 → 0 < Ms2 → ρ ≠ 0 →
      ((16 / 105 : ℝ) * q ^ 2 + 2 * Ms2) * Ψ = (16 / 105 : ℝ) * q ^ 2 * Φ →
      (16 / 105 : ℝ) * q ^ 2 * Ψ = ρ →
      Ψ / Φ = ((8 / 105 : ℝ) * q ^ 2) / ((8 / 105 : ℝ) * q ^ 2 + Ms2) ∧
      0 < Ψ / Φ ∧ Ψ / Φ < 1 ∧
      Φ = (105 / 16 : ℝ) * (ρ / q ^ 2) * (1 + (105 / 8 : ℝ) * (Ms2 / q ^ 2))) ∧
    (∀ Ms2 ε q : ℝ, 0 < Ms2 → 0 < ε → q ≠ 0 → q ^ 2 < (105 / 8 : ℝ) * ε * Ms2 →
      ((8 / 105 : ℝ) * q ^ 2) / ((8 / 105 : ℝ) * q ^ 2 + Ms2) < ε) := by
  have hIso := lebedev26_directed_bond_seven_design_isotropy.2.2.2.2.1
  refine ⟨?_, ?_, ?_⟩
  · intro ms2
    have hSolidTrT : ∀ wx wy wz : ℝ,
        leb26Sum 1 1 1 (fun x y z =>
          ((⟨0, 1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0, 0⟩ : Sym3).quad x y z
            - x * (wx * x + wy * y + wz * z)) ^ 2) =
        (2 / 9 : ℝ) + (1 / 5 : ℝ) * (wx - Real.sqrt 2 / 3) ^ 2
          + (1 / 15 : ℝ) * wy ^ 2 + (1 / 15 : ℝ) * wz ^ 2 := by
      intro wx wy wz
      simp only [leb26Sum, Sym3.quad]
      field_simp [sqrt2_ne0, sqrt3_ne0]
      ring_nf
      simp only [sqrt2_p2, sqrt2_p4, sqrt2_p5, sqrt2_p6, sqrt2_p7, sqrt2_p8, sqrt3_p4]
      ring
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · rw [hIso]; simp only [Sym3.tr, Sym3.trSq]; field_simp [sqrt2_ne0]; ring_nf; simp only [sqrt2_p2]; ring
    · rw [hIso]; simp only [Sym3.tr, Sym3.trSq]; field_simp [sqrt2_ne0]; ring_nf; simp only [sqrt2_p2]; ring
    · rw [hIso]; simp only [Sym3.tr, Sym3.trSq]; field_simp [sqrt2_ne0]; ring_nf; simp only [sqrt2_p2]; ring
    · intro wx wy wz hms
      rw [hSolidTrT]
      have hsq : 0 ≤ (1 / 5 : ℝ) * (wx - Real.sqrt 2 / 3) ^ 2
          + (1 / 15 : ℝ) * wy ^ 2 + (1 / 15 : ℝ) * wz ^ 2 := by positivity
      nlinarith
    · have h0 := hSolidTrT (Real.sqrt 2 / 3) 0 0
      simp only [zero_mul, add_zero] at h0
      rw [h0]
      ring
  · intro q Ms2 ρ Ψ Φ hq hMs hρ h1 h2eq
    have hq2pos : 0 < q ^ 2 := by positivity
    have hdenPos : 0 < (8 / 105 : ℝ) * q ^ 2 + Ms2 := by positivity
    have hPsiNe : Ψ ≠ 0 := by
      intro h0; rw [h0, mul_zero] at h2eq; exact hρ h2eq.symm
    have hPhiNe : Φ ≠ 0 := by
      intro h0
      rw [h0, mul_zero] at h1
      have hpos : (16 / 105 : ℝ) * q ^ 2 + 2 * Ms2 ≠ 0 := by linarith
      exact hPsiNe ((mul_eq_zero.mp h1).resolve_left hpos)
    have hrat : Ψ / Φ = ((8 / 105 : ℝ) * q ^ 2) / ((8 / 105 : ℝ) * q ^ 2 + Ms2) := by
      rw [div_eq_div_iff hPhiNe (ne_of_gt hdenPos)]
      linarith
    refine ⟨hrat, ?_, ?_, ?_⟩
    · rw [hrat]; positivity
    · rw [hrat, div_lt_one hdenPos]; linarith
    · have hq2ne : q ^ 2 ≠ 0 := ne_of_gt hq2pos
      have hPsi : Ψ = (105 / 16 : ℝ) * (ρ / q ^ 2) := by
        field_simp [hq2ne]; linarith
      rw [hPsi] at h1
      field_simp [hq2ne] at h1 ⊢
      linarith
  · intro Ms2 ε q hMs hε hq hsmall
    have hq2pos : 0 < q ^ 2 := by positivity
    have hdenPos : 0 < (8 / 105 : ℝ) * q ^ 2 + Ms2 := by positivity
    rw [div_lt_iff₀ hdenPos]
    nlinarith

/-! ## Section 6: Maxwell Viscoelastic Shear Fluidization Stability, Dissipation & Gap Collapse -/

/-- Characteristic cubic polynomial of the Maxwell viscoelastic spin-2 oscillator
`ḧ = -ω₀² h - ω_s² (h - h₀), ḣ₀ = γ_f (h - h₀)`. -/
def maxwellCharPoly (ω0 ωs γf lam : ℝ) : ℝ :=
  lam ^ 3 + γf * lam ^ 2 + (ω0 ^ 2 + ωs ^ 2) * lam + γf * ω0 ^ 2

/-- **Theorem 6 — Scalar Maxwell Viscoelastic Routh–Hurwitz Conditions, Lyapunov Dissipation & Fixed-`ω₀` Gap Collapse:**
For ANY single-mode gapless frequency `ω0 > 0`, bare solid shear gap `ωs > 0`, and remeshing rate `γf ≥ 0`:
1. **Solid limit (`γf = 0`):** `maxwellCharPoly` factors as `lam * (lam² + ω0² + ωs²)`
   (strictly gapped solid wave with `ω_solid² = ω0² + ωs² > ω0²`);
2. **Routh–Hurwitz Coefficient & Determinant Conditions (`γf > 0`):** every cubic coefficient is
   strictly positive AND the Hurwitz determinant `γf * (ω0² + ωs²) - γf * ω0² = γf * ωs² > 0`;
3. **Exact Single-Mode Viscoelastic Lyapunov Dissipation:** for ANY differentiable scalar trajectory
   `(h, v, h0)` obeying `ḣ = v`, `v̇ = -ω0² h - ωs² (h - h0)`, `ḣ0 = γf (h - h0)`, the exact total
   energy `E(t) = (1/2) (v² + ω0² h² + ωs² (h - h0)²)` satisfies `E'(t) = -γf ωs² (h - h0)² ≤ 0`;
4. **High-Remeshing-Rate (`γf → ∞`) Fixed-`ω0` Effective-Modulus & Damping Bounds:** both
   `ωs² ω0² / (γf² + ω0²)` and `ωs² γf / (2 (γf² + ω0²))` fall strictly below any `ε > 0` for
   sufficiently large `γf` (full 3D coupled `(h, u, ε^{(0)})` PDE behavior is verified in `G0.6`). -/
theorem maxwell_viscoelastic_fluidization_stability_dissipation_and_gap_collapse :
    (∀ ω0 ωs lam : ℝ,
      maxwellCharPoly ω0 ωs 0 lam = lam * (lam ^ 2 + (ω0 ^ 2 + ωs ^ 2))) ∧
    (∀ ω0 ωs γf : ℝ, 0 < ω0 → 0 < ωs → 0 < γf →
      0 < γf ∧ 0 < ω0 ^ 2 + ωs ^ 2 ∧ 0 < γf * ω0 ^ 2 ∧
      γf * (ω0 ^ 2 + ωs ^ 2) - 1 * (γf * ω0 ^ 2) = γf * ωs ^ 2 ∧
      0 < γf * ωs ^ 2) ∧
    (∀ (ω0 ωs γf t : ℝ) (h v h0 : ℝ → ℝ),
      0 ≤ γf →
      HasDerivAt h (v t) t →
      HasDerivAt v (-(ω0 ^ 2 * h t) - ωs ^ 2 * (h t - h0 t)) t →
      HasDerivAt h0 (γf * (h t - h0 t)) t →
      HasDerivAt (fun τ => (1 / 2 : ℝ) * (v τ ^ 2 + ω0 ^ 2 * h τ ^ 2 + ωs ^ 2 * (h τ - h0 τ) ^ 2))
        (-(γf * ωs ^ 2 * (h t - h0 t) ^ 2)) t ∧
      -(γf * ωs ^ 2 * (h t - h0 t) ^ 2) ≤ 0) ∧
    (∀ ω0 ωs ε : ℝ, 0 < ω0 → 0 < ωs → 0 < ε →
      ∃ γmin : ℝ, 0 < γmin ∧ ∀ γf : ℝ, γmin < γf →
        ωs ^ 2 * ω0 ^ 2 / (γf ^ 2 + ω0 ^ 2) < ε ∧
        ωs ^ 2 * γf / (2 * (γf ^ 2 + ω0 ^ 2)) < ε) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro ω0 ωs lam; unfold maxwellCharPoly; ring
  · intro ω0 ωs γf h0 hs hγ
    refine ⟨hγ, by positivity, by positivity, by ring, by positivity⟩
  · intro ω0 ωs γf t h v h0 hγ dh dv dh0
    have h1 : HasDerivAt (fun τ => v τ ^ 2)
        (2 * v t * (-(ω0 ^ 2 * h t) - ωs ^ 2 * (h t - h0 t))) t := by
      have hp := dv.mul dv
      convert hp using 1
      · funext τ; simp only [Pi.mul_apply]; ring
      · ring
    have h2 : HasDerivAt (fun τ => ω0 ^ 2 * h τ ^ 2)
        (ω0 ^ 2 * (2 * h t * v t)) t := by
      have hp := (dh.mul dh).const_mul (ω0 ^ 2)
      convert hp using 1
      · funext τ; simp only [Pi.mul_apply]; ring
      · ring
    have hdiff : HasDerivAt (fun τ => h τ - h0 τ) (v t - γf * (h t - h0 t)) t :=
      dh.sub dh0
    have h3 : HasDerivAt (fun τ => ωs ^ 2 * (h τ - h0 τ) ^ 2)
        (ωs ^ 2 * (2 * (h t - h0 t) * (v t - γf * (h t - h0 t)))) t := by
      have hp := (hdiff.mul hdiff).const_mul (ωs ^ 2)
      convert hp using 1
      · funext τ; simp only [Pi.mul_apply]; ring
      · ring
    have htot := ((h1.add h2).add h3).const_mul (1 / 2 : ℝ)
    constructor
    · convert htot using 1; ring
    · have : 0 ≤ γf * ωs ^ 2 * (h t - h0 t) ^ 2 := by positivity
      linarith
  · intro ω0 ωs ε h0 hs hε
    refine ⟨max (ωs * ω0 / Real.sqrt ε + 1) (ωs ^ 2 / (2 * ε) + 1), by positivity, ?_⟩
    intro γf hγ
    have hγ1 : ωs * ω0 / Real.sqrt ε + 1 < γf := lt_of_le_of_lt (le_max_left _ _) hγ
    have hγ2 : ωs ^ 2 / (2 * ε) + 1 < γf := lt_of_le_of_lt (le_max_right _ _) hγ
    have hγpos : 0 < γf := by
      have : 0 < ωs ^ 2 / (2 * ε) + 1 := by positivity
      linarith
    have hdenPos : 0 < γf ^ 2 + ω0 ^ 2 := by positivity
    constructor
    · rw [div_lt_iff₀ hdenPos]
      have hsr : 0 < Real.sqrt ε := Real.sqrt_pos.mpr hε
      have hlt : ωs * ω0 / Real.sqrt ε < γf := by linarith
      have hmul : ωs * ω0 < γf * Real.sqrt ε := (div_lt_iff₀ hsr).mp hlt
      have hsq : (ωs * ω0) ^ 2 < (γf * Real.sqrt ε) ^ 2 :=
        sq_lt_sq' (by nlinarith) hmul
      rw [mul_pow, mul_pow, Real.sq_sqrt (le_of_lt hε)] at hsq
      nlinarith [sq_nonneg ω0]
    · rw [div_lt_iff₀ (by positivity : 0 < 2 * (γf ^ 2 + ω0 ^ 2))]
      have hlt : ωs ^ 2 / (2 * ε) < γf := by linarith
      have hmul : ωs ^ 2 < 2 * ε * γf := by
        have := (div_lt_iff₀ (by positivity : 0 < 2 * ε)).mp hlt
        linarith
      have hmul2 : ωs ^ 2 * γf < 2 * ε * γf ^ 2 := by nlinarith
      nlinarith [sq_nonneg ω0]

/-! ## Section 7: Unequal Living Shell Stiffnesses & Birefringence Separation Controls -/

/-- Exact `(1, 1, 0)` central-spring Acoustic Schur-complement `TT+` directional Rayleigh quotient
`v_+ᵀ S_central v_+` as a rational function of positive shell stiffness multipliers `(sSC, sFCC, sBCC)`. -/
def schurTTPlus110 (sSC sFCC sBCC : ℝ) : ℝ :=
  (17 * sBCC * sFCC + 45 * sBCC * sSC + 8 * sFCC ^ 2 + 50 * sFCC * sSC) /
    (210 * (8 * sBCC + 17 * sFCC + 5 * sSC))

/-- Exact `(1, 1, 0)` central-spring Acoustic Schur-complement `TT×` eigenvalue / Rayleigh quotient
`v_×ᵀ S_central v_×` as a function of `(sSC, sFCC, sBCC)`. -/
def schurTTCross110 (_sSC sFCC _sBCC : ℝ) : ℝ :=
  (2 / 105 : ℝ) * sFCC

/-- **Theorem 7 — Exact `(1, 1, 0)` Central-Spring Shell-Stiffness Schur Directional Rayleigh Quotients:**
Explicitly evaluating the 26-bond Lebedev-26 central-spring sums along `k = (1, 1, 0)/√2` with
arbitrary shell stiffness multipliers `(sSC, sFCC, sBCC)` proves:
1. Direct `A_++ = sSC/84 + sFCC/420 + sBCC/210`, `A_×× = 2 sFCC / 105`, longitudinal vertex
   coupling `Bᵀ v_+ = √2 (sBCC/105 + sFCC/420 - sSC/84)`, and longitudinal vertex block
   `C_ll = (8 sBCC + 17 sFCC + 5 sSC) / 210`, yielding the exact directional Schur Rayleigh
   quotients `schurTTPlus110` and `schurTTCross110` (note: on unequal shells, `TT+` mixes mildly
   with `TrT`; full diagonalized eigenvalues + polarization overlaps are verified in `G0.4`);
2. **Vacuum shell-normalized Lebedev-26 (`sSC = sFCC = sBCC = s ≠ 0`):** exact zero vertex
   coupling and exact zero birefringence `S_+ = S_× = (2/105) s`;
3. **Single-shell FCC (`sSC = 0, sFCC = 35/16, sBCC = 0`):** massive `17/2 = 8.5×` squared-speed
   splitting `S_+ = 1/204 ≠ 1/24 = S_×` (`97.84%` symmetric speed splitting);
4. **Dual-shell `SC+FCC` 4-design (`sSC = 7/10, sFCC = 7/4, sBCC = 0`):** `19/7×` squared-speed
   splitting `S_+ = 7/570 ≠ 1/30 = S_×` (`48.91%` symmetric speed splitting; proving 4-design is
   insufficient for spin-2 isotropy!). -/
theorem shell_stiffness_schur_birefringence_and_separation :
    (∀ sSC sFCC sBCC : ℝ,
      let k : ℝ × ℝ × ℝ := (1 / Real.sqrt 2, 1 / Real.sqrt 2, 0)
      let eP : Sym3 := ⟨-1 / (2 * Real.sqrt 2), -1 / (2 * Real.sqrt 2), 1 / Real.sqrt 2,
                        1 / (2 * Real.sqrt 2), 0, 0⟩
      let eX : Sym3 := ⟨0, 0, 0, 0, 1 / 2, -1 / 2⟩
      leb26Sum sSC sFCC sBCC (fun x y z =>
        (k.1 * x + k.2.1 * y + k.2.2 * z) ^ 2 * (eP.quad x y z) ^ 2) =
        sSC / 84 + sFCC / 420 + sBCC / 210 ∧
      leb26Sum sSC sFCC sBCC (fun x y z =>
        (k.1 * x + k.2.1 * y + k.2.2 * z) ^ 2 * (eX.quad x y z) ^ 2) =
        2 * sFCC / 105 ∧
      leb26Sum sSC sFCC sBCC (fun x y z =>
        (k.1 * x + k.2.1 * y + k.2.2 * z) ^ 3 * eP.quad x y z * (k.1 * x + k.2.1 * y)) =
        Real.sqrt 2 * (sBCC / 105 + sFCC / 420 - sSC / 84) ∧
      leb26Sum sSC sFCC sBCC (fun x y z =>
        (k.1 * x + k.2.1 * y + k.2.2 * z) ^ 6) =
        (8 * sBCC + 17 * sFCC + 5 * sSC) / 210) ∧
    (∀ sSC sFCC sBCC : ℝ, 8 * sBCC + 17 * sFCC + 5 * sSC ≠ 0 →
      (sSC / 84 + sFCC / 420 + sBCC / 210)
        - (Real.sqrt 2 * (sBCC / 105 + sFCC / 420 - sSC / 84)) ^ 2 /
          ((8 * sBCC + 17 * sFCC + 5 * sSC) / 210) =
      schurTTPlus110 sSC sFCC sBCC) ∧
    (∀ s : ℝ, s ≠ 0 →
      schurTTPlus110 s s s = (2 / 105 : ℝ) * s ∧
      schurTTCross110 s s s = (2 / 105 : ℝ) * s) ∧
    (schurTTPlus110 0 (35 / 16) 0 = 1 / 204 ∧
      schurTTCross110 0 (35 / 16) 0 = 1 / 24 ∧
      schurTTPlus110 (7 / 10) (7 / 4) 0 = 7 / 570 ∧
      schurTTCross110 (7 / 10) (7 / 4) 0 = 1 / 30) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro sSC sFCC sBCC
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp only [leb26Sum, Sym3.quad]
      field_simp [sqrt2_ne0, sqrt3_ne0]
      ring_nf
      simp only [sqrt2_p6, sqrt2_p10, sqrt3_p6]
      ring
    · simp only [leb26Sum, Sym3.quad]
      field_simp [sqrt2_ne0, sqrt3_ne0]
      ring_nf
      simp only [sqrt2_p8, sqrt3_p6]
      ring
    · simp only [leb26Sum, Sym3.quad]
      field_simp [sqrt2_ne0, sqrt3_ne0]
      ring_nf
      simp only [sqrt2_p6, sqrt2_p12, sqrt3_p6]
      ring
    · simp only [leb26Sum]
      field_simp [sqrt2_ne0, sqrt3_ne0]
      ring_nf
      simp only [sqrt2_p6, sqrt2_p12, sqrt3_p6]
      ring
  · intro sSC sFCC sBCC hden
    unfold schurTTPlus110
    rw [mul_pow, sqrt2_p2]
    set D : ℝ := 8 * sBCC + 17 * sFCC + 5 * sSC with hDdef
    have hD : D ≠ 0 := hden
    have hD210 : 210 * D ≠ 0 := mul_ne_zero (by norm_num) hD
    rw [div_div_eq_mul_div, sub_eq_iff_eq_add]
    apply mul_right_cancel₀ hD210
    have hR :
        ((17 * sBCC * sFCC + 45 * sBCC * sSC + 8 * sFCC ^ 2 + 50 * sFCC * sSC) / (210 * D) +
          2 * (sBCC / 105 + sFCC / 420 - sSC / 84) ^ 2 * 210 / D) * (210 * D) =
        (17 * sBCC * sFCC + 45 * sBCC * sSC + 8 * sFCC ^ 2 + 50 * sFCC * sSC) +
          2 * (sBCC / 105 + sFCC / 420 - sSC / 84) ^ 2 * 210 * 210 := by
      rw [add_mul, div_mul_cancel₀ _ hD210]
      congr 1
      rw [mul_comm (210 : ℝ) D, ← mul_assoc, div_mul_cancel₀ _ hD]
    rw [hR, hDdef]
    ring
  · intro s hs
    unfold schurTTPlus110 schurTTCross110
    have hden : 8 * s + 17 * s + 5 * s ≠ 0 := by
      have : 8 * s + 17 * s + 5 * s = 30 * s := by ring
      rw [this]; exact mul_ne_zero (by norm_num) hs
    constructor
    · field_simp [hden]; ring
    · ring
  · unfold schurTTPlus110 schurTTCross110
    norm_num

/-! ## Section 8: Vacuum Speed Normalization & Living Reciprocal-Inertia Doubling Bookkeeping -/

/-- **Theorem 8 — Vacuum Speed Calibration & Living Reciprocal-Inertia Weak-Field Doubling:**
1. Rescaling the microscopic Lebedev-26 bond-curvature Hamiltonian by `C_norm = 105 / 2` calibrates
   the emergent spin-2 vacuum wave speed identically to `c_gw = √(C_norm * (2/105)) = 1`;
2. On a living stiffness profile `s > 0`, reciprocal metric inertia `Z⁻¹ = s` gives local speed
   `c_live(s) = √(s * s) = s`, whereas frozen inertia `Z⁻¹ = 1` gives `c_frz(s) = √s`, with exact
   weak-field logarithmic refractive slope ratio
   `(d/ds log c_live(s))|_{s=1} = 1 = 2 * (1/2) = 2 * (d/ds log c_frz(s))|_{s=1}`
   (bookkeeping for the `2×` Einsteinian doubling tested numerically in 3D curved wavepackets). -/
theorem living_reciprocal_inertia_einstein_doubling_and_speed_calibration :
    Real.sqrt ((105 / 2 : ℝ) * (2 / 105 : ℝ)) = 1 ∧
    (∀ s : ℝ, 0 < s → Real.sqrt (s * s) = s ∧ Real.log s = 2 * Real.log (Real.sqrt s)) ∧
    HasDerivAt (fun s : ℝ => Real.log s) 1 1 ∧
    HasDerivAt (fun s : ℝ => Real.log (Real.sqrt s)) (1 / 2 : ℝ) 1 := by
  refine ⟨by norm_num, ?_, ?_, ?_⟩
  · intro s hs
    constructor
    · exact Real.sqrt_mul_self (le_of_lt hs)
    · rw [Real.log_sqrt (le_of_lt hs)]; ring
  · simpa using Real.hasDerivAt_log (by norm_num : (1 : ℝ) ≠ 0)
  · have hsqrt : HasDerivAt Real.sqrt (1 / (2 * Real.sqrt 1)) 1 :=
      Real.hasDerivAt_sqrt (by norm_num : (1 : ℝ) ≠ 0)
    have hlog : HasDerivAt Real.log (Real.sqrt 1)⁻¹ (Real.sqrt 1) :=
      Real.hasDerivAt_log (by norm_num)
    have hcomp := hlog.comp (1 : ℝ) hsqrt
    convert hcomp using 1
    norm_num


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_lebedev26_directed_bond_seven_design_isotropy : NodeMeta :=
  { decl := ``lebedev26_directed_bond_seven_design_isotropy,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: Lebedev-26 per-direction weights (1/21, 4/105, 9/280); SCOPE: exact isotropic 7-design rank-4/6 bond-spring tensor", "PROVENANCE: lock-introduced (CB-014B, sha256=ca6e67ab0c41bd5f)"],
    title := "CB-014B — Exact Lebedev-26 directed-bond 7-design isotropy",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean" }

def node_deviatoric_volume_sum_of_squares_positivity_and_schur_envelope : NodeMeta :=
  { decl := ``deviatoric_volume_sum_of_squares_positivity_and_schur_envelope,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: deviatoric + volumetric bond-spring quadratic form; SCOPE: SOS positivity and Schur-complement envelope", "PROVENANCE: lock-introduced (CB-014B, sha256=ca6e67ab0c41bd5f)"],
    title := "CB-014B — Deviatoric-volume SOS positivity and Schur-complement envelope",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean" }

def node_microscopic_schur_complement_spectrum_and_cauchy_breaking : NodeMeta :=
  { decl := ``microscopic_schur_complement_spectrum_and_cauchy_breaking,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: microscopic vertex-integrated Schur complement; SCOPE: exact O(q^2) gauge null space and Cauchy-breaking spectrum", "PROVENANCE: lock-introduced (CB-014B, sha256=ca6e67ab0c41bd5f)"],
    title := "CB-014B — Microscopic Schur-complement spectrum and Cauchy-breaking",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean" }

def node_microscopic_ricci_bond_coupling_exact_1overr_and_ppn_gamma : NodeMeta :=
  { decl := ``microscopic_ricci_bond_coupling_exact_1overr_and_ppn_gamma,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 26-bond linearized 3D Ricci identity + calibrated 2-mode conformal-lapse reduction; SCOPE: exact Fourier 1/q^2 stationary scaling (corresponding to 1/r in 3D) and PPN gamma = 5/7 -> 1 iff beta_vol = 22/175", "PROVENANCE: lock-introduced (CB-014B, sha256=ca6e67ab0c41bd5f)"],
    title := "CB-014B — Microscopic 3D Ricci identity, calibrated 2-mode 1/q^2 kernel, and PPN gamma = 1",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean" }

def node_solid_shear_mass_gap_and_ppn_obstruction : NodeMeta :=
  { decl := ``solid_shear_mass_gap_and_ppn_obstruction,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: rigid elastic solid shear springs; SCOPE: solid shear mass gap and PPN gamma obstruction", "PROVENANCE: lock-introduced (CB-014B, sha256=ca6e67ab0c41bd5f)"],
    title := "CB-014B — Rigid solid shear mass-gap and PPN obstruction",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean" }

def node_maxwell_viscoelastic_fluidization_stability_dissipation_and_gap_collapse : NodeMeta :=
  { decl := ``maxwell_viscoelastic_fluidization_stability_dissipation_and_gap_collapse,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: linear Maxwell viscoelastic shear relaxation; SCOPE: stability, positive dissipation, and continuous gap collapse", "PROVENANCE: lock-introduced (CB-014B, sha256=ca6e67ab0c41bd5f)"],
    title := "CB-014B — Maxwell viscoelastic stability, dissipation, and shear-gap collapse",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean" }

def node_shell_stiffness_schur_birefringence_and_separation : NodeMeta :=
  { decl := ``shell_stiffness_schur_birefringence_and_separation,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: multi-shell stiffness weights; SCOPE: exact algebraic separation of shell birefringence", "PROVENANCE: lock-introduced (CB-014B, sha256=ca6e67ab0c41bd5f)"],
    title := "CB-014B — Multi-shell stiffness Schur birefringence separation",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean" }

def node_living_reciprocal_inertia_einstein_doubling_and_speed_calibration : NodeMeta :=
  { decl := ``living_reciprocal_inertia_einstein_doubling_and_speed_calibration,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: reciprocal inertia Z=s optical metric; SCOPE: exact Einstein factor-of-2 light/GW doubling and speed calibration", "PROVENANCE: lock-introduced (CB-014B, sha256=ca6e67ab0c41bd5f)"],
    title := "CB-014B — Living reciprocal-inertia Einstein doubling and speed calibration",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/IntrinsicFluidizedSpin2Emergence.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence

#print axioms Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence.lebedev26_directed_bond_seven_design_isotropy
#print axioms Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence.deviatoric_volume_sum_of_squares_positivity_and_schur_envelope
#print axioms Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence.microscopic_schur_complement_spectrum_and_cauchy_breaking
#print axioms Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence.microscopic_ricci_bond_coupling_exact_1overr_and_ppn_gamma
#print axioms Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence.solid_shear_mass_gap_and_ppn_obstruction
#print axioms Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence.maxwell_viscoelastic_fluidization_stability_dissipation_and_gap_collapse
#print axioms Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence.shell_stiffness_schur_birefringence_and_separation
#print axioms Foundation.Rung4.CoherenceBridge.Core.IntrinsicFluidizedSpin2Emergence.living_reciprocal_inertia_einstein_doubling_and_speed_calibration
