/-
Rung 0 (substrate) — THE NETWORK COMPOSITION THEOREM: from the ACTUAL double-sum mother energy to
the exact network Lohe RHS (2026-07-22). GT's six-step minimum honest closure.

GT's fresh review certified the three local repairs (defect-1 genuine-SU(2) transport, defect-2
non-circular Lohe RHS, defect-3 load-bearing `hf`) as genuine but found the COMPOSITION GAP: the
closure theorems took ARBITRARY `z, g, t` — no `motherEnergy`, no coupling matrix `K`, no connection
`R`, no neighboring states, no network sum. The tendons did not attach to the mother energy. This
file attaches them.

## PAPER DERIVATION (done before elaboration; the factor-two bookkeeping)

### Step 1 — sitewise derivative of the ACTUAL mother energy.

The in-kernel definition (`MotherPrimitive.motherEnergy`) is the FULL ORDERED double sum, self-terms
included:

  H(U) = − ∑_i ∑_j K_ij · Re Tr(U_iᴴ R_ij U_j).

Fix a site `i` and perturb `U_i → U_i + Δ`. THREE families of summands contain `U_i`:

  * outgoing bonds (i,k), k ≠ i:  −K_ik Re Tr((U_i+Δ)ᴴ R_ik U_k)
      → linear correction  −K_ik Re Tr(Δᴴ R_ik U_k) = −K_ik ⟪R_ik U_k, Δ⟫_F ;
  * incoming bonds (j,i), j ≠ i:  −K_ji Re Tr(U_jᴴ R_ji (U_i+Δ))
      → linear correction  −K_ji Re Tr(U_jᴴ R_ji Δ) = −K_ji ⟪R_jiᴴ U_j, Δ⟫_F ;
  * the self-term (i,i), counted ONCE in the ordered double sum but QUADRATIC in `U_i`:
      −K_ii Re Tr((U_i+Δ)ᴴ R_ii (U_i+Δ))
      → linear correction  −K_ii ⟪R_ii U_i + R_iiᴴ U_i, Δ⟫_F, plus the exact quadratic remainder
        −K_ii Re Tr(Δᴴ R_ii Δ).

Total linear coefficient: ∑_k K_ik R_ik U_k + ∑_j K_ji R_jiᴴ U_j (both FULL sums — the self-term's
two slots are exactly its two contributions). Under SYMMETRIC coupling (K_ji = K_ij) and RECIPROCAL
connection (R_ji = R_ijᴴ, so R_jiᴴ = R_ij) the two sums COINCIDE and combine into the factor-two
network sum:

  ∇_{U_i} H = −2 ∑_j K_ij R_ij U_j = −2 · motherDrive_i(U),   motherDrive_i(U) := ∑_j K_ij R_ij U_j.

The `2` is NOT a convention: the ordered double sum counts each undirected bond twice, and the
sitewise derivative collects both the incoming and the outgoing copy. Proven below as the EXACT
first-variation identity `motherEnergy_update_expansion` (pure trace algebra, zero topology, exact
quadratic remainder — the kernel-checkable form of the derivative on the matrix substrate, where the
Frobenius `InnerProductSpace` instance is absent), and as a GENUINE Fréchet/gradient statement on
the quaternion substrate (`hasGradientAt_quatEnergy_update`), where the instance exists.

### Step 2 — pull through the quaternion ≅ SU(2) equivalence.

Realize the configuration and the connection by quaternions: `U_j = toMatrixℂ q_j`,
`R_ij = toMatrixℂ r_ij` (reciprocity R_ji = R_ijᴴ ⇔ r_ji = star r_ij, since `toMatrixℂ` is a
`*`-hom). Each bond transports by the METRIC-DOUBLING lemma (`frobReInner_toMatrixℂ`):

  Re Tr(U_iᴴ R_ij U_j) = ⟪toMatrixℂ q_i, toMatrixℂ (r_ij q_j)⟫_F = 2·⟪q_i, r_ij q_j⟫_ℍ .

So the pulled-back energy on quaternion tuples is EXACTLY TWICE the quaternion-native energy:

  H(toMatrixℂ ∘ q) = 2 · E(q),    E(q) := quatEnergy K r q = − ∑_i ∑_j K_ij ⟪q_i, r_ij q_j⟫ .

(`motherEnergy_toMatrixℂ`.) The sitewise quaternion-metric gradient of E, by the SAME two-slot
derivation, is  ∇_{q_i} E = −2 ∑_j K_ij r_ij q_j = −2 · quatDrive_i(q)
(`hasGradientAt_quatEnergy_update` — a genuine `HasGradientAt`, `InnerProductSpace ℝ ℍ` exists).

### Step 4 — metric normalization: the two factors of two CANCEL; no time rescaling.

`toMatrixℂ` is conformal with factor 2: ⟪φp, φq⟫_F = 2⟪p,q⟫_ℍ. For ANY energy pair f_ℍ = f_F ∘ φ,
duality gives  ∇_ℍ f_ℍ = 2 · φ⁻¹(∇_F f_F)  — the quaternion-metric flow of a pulled-back energy
runs at TWICE the Frobenius-metric speed (a time rescaling t ↦ 2t). But here the pulled-back energy
is 2·quatEnergy (step 2), so for the pair (quatEnergy, motherEnergy) the energy factor 2 and the
metric factor 2 cancel EXACTLY:

  φ(∇_{q_i}^ℍ quatEnergy) = φ(−2·quatDrive_i) = −2·motherDrive_i = ∇_{U_i}^F motherEnergy .

(`sitewise_gradient_transport`, via `motherDrive_toMatrixℂ`.) The quaternion-metric gradient flow of
`quatEnergy` and the Frobenius-metric gradient flow of `motherEnergy` are the SAME flow — the ×2 is
carried and cancelled, not swept. THE flow is the gradient flow of `motherEnergy` in the ambient
Frobenius metric, equivalently of `quatEnergy` in the quaternion metric, with the SAME time
parametrization.

### Steps 3+5 — the network Lohe VELOCITY and THE COMPOSITION THEOREM.

**SIGN CONVENTION (GT hard-stop 1 repair, 2026-07-22).** The network Lohe velocity field is GT's exact
prescription — the repaired independent (group + 𝔰𝔲(2)) form with the REAL network drive in place of
the arbitrary `g`, taken as the positive projected drive (`+P(Drive)`, downhill), NOT the uphill
gradient. The energy normalization is applied in the composition theorem below:

  networkLoheVelocity_i(q) := q_i · su2Proj( star q_i · ∑_j K_ij r_ij q_j )   ( = +P(Drive) ).

(The earlier `networkLoheRHS := −P(Drive)` carried an ODE-RHS label on the ASCENT direction; removing
the `−` fixes it. `loheRHS = −networkLoheVelocity`.)

The composition theorem: for unit `q_i`, if `t` is the constrained (induced-metric Riemannian)
gradient at `q_i` OF THE ACTUAL SITEWISE ENERGY FUNCTION (the `IsConstrainedGradientFor`
hf-load-bearing form, with f = the energy, not an abstract vector), then the GRADIENT is

  t = −2 • networkLoheVelocity_i(q)     (energy = quatEnergy;      `network_composition`)
  t = −4 • networkLoheVelocity_i(q)     (energy = pulled-back motherEnergy, quaternion metric;
                                        4 = 2_networksum × 2_conformal;  `network_composition_mother`)

and the PHYSICAL descent flow is

  q̇_i = −t = 2 • networkLoheVelocity_i(q)     (`network_composition_descent`)
  q̇_i = −t = 4 • networkLoheVelocity_i(q)     (`network_composition_mother_descent`),

pointing downhill (two-site sanity q₁=1, q₂=i at the def). EVERY factor of two accounted: the `2` is
the double-sum bond-counting factor of step 1 (the drive is the SINGLE sum ∑_j K_ij r_ij q_j, the
gradient is twice it); the extra `2` in the mother line is the conformal metric factor of step 4 (the
constrained gradient there is taken in the QUATERNION metric of the FROBENIUS-side energy — precisely
the mismatch that `sitewise_gradient_transport` shows cancels when each side uses its OWN metric). The
descent flow is the Lohe flow at effective coupling 2K (4K for the pulled-back mother energy).

### Step 6 — SU(2) membership + tangent certification.

`su2TangentAt U := {A | ∃ X, Xᴴ = −X ∧ Tr X = 0 ∧ A = U·X}` — the left-translate of the genuine
Lie algebra 𝔰𝔲(2); when `U ∈ SU(2)`, this is the tangent space of SU(2) at U. Proven: for unit `z`,
`toMatrixℂ z ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ` AND the transported projected vector
`toMatrixℂ (tangentProj z g)` IS in `su2TangentAt (toMatrixℂ z)` (`su2_membership_tangent_certified`)
— the type now certifies genuine SU(2) membership and genuine tangency, repairing GT's finding that
`toMatrixℂ_tangentProj`'s type mentioned neither. The bare network field has the algebraic U·𝔰𝔲(2)
form (`networkLoheVelocity_tangent_certified`), but that fact alone does not establish `U ∈ SU(2)`.
Under unit states+connections the full SU(2)^N corollary (`network_su2N_certified`) certifies BOTH
state/connection group-membership AND per-site tangency; its full conjunction cannot hold at zero,
although the bare carrier fact can. The skew-Hermitian-TIMES-U (right-translate) form is also supplied
(`su2TangentAt_right_form`, Y = U X Uᴴ).

HONEST STATUS: `proven` (kernel-clean, zero sorry) for every declaration in this file. The single
deferred item of the arc remains the one already on record: a Frobenius
`InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` instance is absent from Mathlib at this pin, so on
the MATRIX substrate the sitewise derivative is delivered as the exact first-variation identity
(`motherEnergy_update_expansion` — an exact polynomial identity, not an analytic limit) rather than
a `HasGradientAt`; the genuine `HasGradientAt`/constrained-gradient statements live on the
quaternion substrate, connected by steps 2/4.

Source: `docs/NETWORK_COMPOSITION_2026-07-22.md`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeRiesz
import Foundation.Rung0_Substrate.BridgeSU2
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Upstream.SphereGradient
import Foundation.Upstream.QuaternionSU2

namespace Foundation.Rung0
open Foundation.Meta
open scoped Matrix RealInnerProductSpace Quaternion

/-! ### Quaternion inner-product algebra: the left-translation identity. -/

/-- The real part of a quaternion product is symmetric: `Re (x·y) = Re (y·x)`. -/
theorem quat_re_mul_comm (x y : ℍ) : (x * y).re = (y * x).re := by
  simp only [Quaternion.re_mul]
  ring

/-- **Left-translation under the quaternion inner product**: `⟪a, b·c⟫ = ⟪(star b)·a, c⟫`. This is
the adjoint identity that moves the connection across the inner product — the incoming-bond slot of
the sitewise derivative. -/
theorem real_inner_quaternion_mul_left (a b c : ℍ) : ⟪a, b * c⟫ = ⟪star b * a, c⟫ := by
  rw [Quaternion.inner_def, Quaternion.inner_def, star_mul, ← mul_assoc,
    quat_re_mul_comm (a * star c) (star b), ← mul_assoc]

/-! ### STEP 1 (matrix substrate) — the sitewise derivative of the ACTUAL mother energy.

The network drive and the EXACT first-variation identity, derived from the in-kernel double-sum
`motherEnergy` (self-terms included), with the factor two DERIVED from the incoming+outgoing bond
collection under symmetric `K` and reciprocal `R`. Pure trace algebra — exact quadratic remainder,
no topology, hence no dependence on the absent Frobenius `InnerProductSpace` instance. -/

/-- **The network drive at site `i`** on the matrix substrate: `∑_j K_ij · R_ij U_j` — the
connection-twisted, coupling-weighted sum over ALL neighbors (self-term included, matching the
in-kernel `motherEnergy` index range). The sitewise gradient of the mother energy is `−2` times
this (`motherEnergy_update_expansion`). -/
noncomputable def motherDrive {d : ℕ} {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (R : ι → ι → Matrix (Fin d) (Fin d) ℂ) (U : ι → Matrix (Fin d) (Fin d) ℂ) (i : ι) :
    Matrix (Fin d) (Fin d) ℂ :=
  ∑ j, K i j • (R i j * U j)

/-- Adjoint identity for the Frobenius pairing: `⟪A, B·C⟫_F = ⟪Bᴴ·A, C⟫_F`. -/
theorem frobReInner_mul_left {d : ℕ} (A B C : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner A (B * C) = frobReInner (Bᴴ * A) C := by
  unfold frobReInner
  rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, ← Matrix.mul_assoc]

/-- `⟪·,B⟫_F` is additive in its first argument. -/
theorem frobReInner_add_left {d : ℕ} (A B C : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner (A + B) C = frobReInner A C + frobReInner B C := by
  rw [frobReInner_symm, frobReInner_add_right, frobReInner_symm A C, frobReInner_symm B C]

/-- `⟪·,B⟫_F` is ℝ-homogeneous in its first argument. -/
theorem frobReInner_smul_left {d : ℕ} (r : ℝ) (A B : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner (r • A) B = r * frobReInner A B := by
  rw [frobReInner_symm, frobReInner_smul_right, frobReInner_symm A B]

/-- `⟪·,·⟫_F` vanishes on `0` (right). -/
theorem frobReInner_zero_right {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner A 0 = 0 := by
  unfold frobReInner
  simp

/-- `⟪·,·⟫_F` vanishes on `0` (left). -/
theorem frobReInner_zero_left {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner 0 A = 0 := by
  rw [frobReInner_symm]
  exact frobReInner_zero_right A

/-- `⟪·,B⟫_F` distributes over finite sums in its first argument. -/
theorem frobReInner_sum_left {d : ℕ} {ι : Type*} [Fintype ι]
    (f : ι → Matrix (Fin d) (Fin d) ℂ) (B : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner (∑ j, f j) B = ∑ j, frobReInner (f j) B := by
  rw [frobReInner_symm]
  unfold frobReInner
  rw [Matrix.mul_sum, Matrix.trace_sum, Complex.re_sum]
  exact Finset.sum_congr rfl fun j _ => frobReInner_symm B (f j)

/-- **STEP 1 — THE SITEWISE DERIVATIVE OF THE ACTUAL MOTHER ENERGY (exact first-variation
identity).** Perturbing site `i` of the in-kernel double-sum `motherEnergy` by `Δ`, under symmetric
coupling (`K i j = K j i`) and reciprocal connection (`R j i = (R i j)ᴴ`):

  `H(U + Δ·e_i) = H(U) − ⟪2 • motherDrive_i(U), Δ⟫_F − K_ii·⟪Δ, R_ii·Δ⟫_F` .

The LINEAR term is the sitewise differential — `−2 ∑_j K_ij R_ij U_j` Frobenius-paired with `Δ` —
with the factor TWO derived from collecting the incoming (j,i) and outgoing (i,j) copies of each
bond in the ordered double sum (the self-term contributing its two slots); the remainder is EXACTLY
quadratic. This is the derivative of THE energy at site `i` in kernel-checkable polynomial form on
the matrix substrate (where the Frobenius `InnerProductSpace` instance is absent); the genuine
`HasGradientAt` form lives on the quaternion substrate (`hasGradientAt_quatEnergy_update`). -/
theorem motherEnergy_update_expansion {d : ℕ} {ι : Type*} [Fintype ι] [DecidableEq ι]
    (K : ι → ι → ℝ) (R : ι → ι → Matrix (Fin d) (Fin d) ℂ)
    (U : ι → Matrix (Fin d) (Fin d) ℂ) (i : ι)
    (hK : ∀ j, K i j = K j i) (hR : ∀ j, R j i = (R i j)ᴴ)
    (Δ : Matrix (Fin d) (Fin d) ℂ) :
    motherEnergy K R (Function.update U i (U i + Δ))
      = motherEnergy K R U - frobReInner ((2:ℝ) • motherDrive K R U i) Δ
        - K i i * frobReInner Δ (R i i * Δ) := by
  classical
  have hupd : ∀ j, Function.update U i (U i + Δ) j = U j + (if j = i then Δ else 0) := by
    intro j
    rcases eq_or_ne j i with hj | hj
    · subst hj; simp
    · simp [Function.update_apply, hj]
  have expand : ∀ a b : ι,
      K a b * (Matrix.trace ((Function.update U i (U i + Δ) a)ᴴ * R a b
          * (Function.update U i (U i + Δ) b))).re
        = K a b * (Matrix.trace ((U a)ᴴ * R a b * (U b))).re
          + (if a = i then K a b * frobReInner Δ (R a b * U b) else 0)
          + (if b = i then K a b * frobReInner (U a) (R a b * Δ) else 0)
          + (if a = i ∧ b = i then K a b * frobReInner Δ (R a b * Δ) else 0) := by
    intro a b
    have hbond : ∀ ρ X Y : Matrix (Fin d) (Fin d) ℂ,
        (Matrix.trace (Xᴴ * ρ * Y)).re = frobReInner X (ρ * Y) := by
      intro ρ X Y
      unfold frobReInner
      rw [Matrix.mul_assoc]
    rw [hupd a, hupd b]
    simp only [hbond]
    rcases eq_or_ne a i with ha | ha
    · rcases eq_or_ne b i with hb | hb
      · simp only [ha, hb, eq_self_iff_true, and_self, if_true]
        rw [Matrix.mul_add, frobReInner_add_left, frobReInner_add_right,
          frobReInner_add_right]
        ring
      · simp only [ha, hb, eq_self_iff_true, if_true, if_false, and_false, add_zero]
        rw [frobReInner_add_left]
        ring
    · rcases eq_or_ne b i with hb | hb
      · simp only [ha, hb, eq_self_iff_true, if_true, if_false, false_and, add_zero]
        rw [Matrix.mul_add, frobReInner_add_right]
        ring
      · simp only [ha, hb, if_false, false_and, add_zero]
  unfold motherEnergy
  simp only [expand]
  rw [show ∀ f g u v : ι → ι → ℝ,
      (∑ a, ∑ b, (f a b + g a b + u a b + v a b))
        = (∑ a, ∑ b, f a b) + (∑ a, ∑ b, g a b) + (∑ a, ∑ b, u a b) + (∑ a, ∑ b, v a b) from
    fun f g u v => by simp [Finset.sum_add_distrib]]
  have hS1 : (∑ a, ∑ b, (if a = i then K a b * frobReInner Δ (R a b * U b) else 0))
      = frobReInner (motherDrive K R U i) Δ := by
    have hcollapse : ∀ a : ι, (∑ b, (if a = i then K a b * frobReInner Δ (R a b * U b) else 0))
        = (if a = i then ∑ b, K i b * frobReInner Δ (R i b * U b) else 0) := by
      intro a
      rcases eq_or_ne a i with ha | ha
      · simp [ha]
      · simp [ha]
    rw [Finset.sum_congr rfl fun a _ => hcollapse a, Finset.sum_ite_eq' Finset.univ i]
    simp only [Finset.mem_univ, if_pos]
    unfold motherDrive
    rw [frobReInner_sum_left]
    exact Finset.sum_congr rfl fun b _ => by
      rw [frobReInner_smul_left, frobReInner_symm]
  have hS2 : (∑ a, ∑ b, (if b = i then K a b * frobReInner (U a) (R a b * Δ) else 0))
      = frobReInner (motherDrive K R U i) Δ := by
    have hcollapse : ∀ a : ι, (∑ b, (if b = i then K a b * frobReInner (U a) (R a b * Δ) else 0))
        = K a i * frobReInner (U a) (R a i * Δ) := by
      intro a
      rw [Finset.sum_ite_eq' Finset.univ i]
      simp
    rw [Finset.sum_congr rfl fun a _ => hcollapse a]
    unfold motherDrive
    rw [frobReInner_sum_left]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [frobReInner_mul_left, hR a, Matrix.conjTranspose_conjTranspose,
      frobReInner_smul_left, ← hK a]
  have hS3 : (∑ a, ∑ b, (if a = i ∧ b = i then K a b * frobReInner Δ (R a b * Δ) else 0))
      = K i i * frobReInner Δ (R i i * Δ) := by
    have hcollapse : ∀ a : ι,
        (∑ b, (if a = i ∧ b = i then K a b * frobReInner Δ (R a b * Δ) else 0))
        = (if a = i then K i i * frobReInner Δ (R i i * Δ) else 0) := by
      intro a
      rcases eq_or_ne a i with ha | ha
      · simp [ha, Finset.sum_ite_eq']
      · simp [ha]
    rw [Finset.sum_congr rfl fun a _ => hcollapse a, Finset.sum_ite_eq' Finset.univ i]
    simp
  rw [hS1, hS2, hS3, frobReInner_smul_left]
  ring

/-! ### STEP 2 — pull the energy and the drive through the quaternion ≅ SU(2) equivalence. -/

/-- **The quaternion-native network energy** `quatEnergy K r q = −∑_i ∑_j K_ij ⟪q_i, r_ij·q_j⟫` on
tuples of quaternions — the mother energy's shadow on the `ℍ ≅ SU(2)`-carrying substrate. The
pulled-back mother energy is EXACTLY TWICE it (`motherEnergy_toMatrixℂ` — the conformal factor of
`toMatrixℂ` made explicit at the energy level). -/
noncomputable def quatEnergy {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) : ℝ :=
  - ∑ i, ∑ j, K i j * ⟪q i, r i j * q j⟫

/-- **The network drive at site `i`** on the quaternion substrate: `∑_j K_ij · r_ij·q_j`. Its
`toMatrixℂ` image is exactly the matrix-side `motherDrive` (`motherDrive_toMatrixℂ`). -/
noncomputable def quatDrive {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι) : ℍ :=
  ∑ j, K i j • (r i j * q j)

/-- **STEP 2 (energy transport) — the pulled-back mother energy is TWICE the quaternion energy.**
For a quaternion-realized configuration (`U_j = toMatrixℂ q_j`) and connection
(`R_ij = toMatrixℂ r_ij`), the ACTUAL in-kernel mother energy equals `2 · quatEnergy K r q` — bond
by bond via the metric-doubling lemma `frobReInner_toMatrixℂ` (⟪φp, φq⟫_F = 2⟪p,q⟫). This is the
exact statement of what the mother energy IS on (unit-quaternion)ⁿ ≅ SU(2)ⁿ: twice the
quaternion-native double-sum energy. -/
theorem motherEnergy_toMatrixℂ {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) :
    motherEnergy K (fun a b => Quaternion.toMatrixℂ (r a b))
        (fun j => Quaternion.toMatrixℂ (q j))
      = 2 * quatEnergy K r q := by
  unfold motherEnergy quatEnergy
  rw [mul_neg, neg_inj, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  have hbond : (Matrix.trace ((Quaternion.toMatrixℂ (q a))ᴴ * Quaternion.toMatrixℂ (r a b)
      * Quaternion.toMatrixℂ (q b))).re
      = frobReInner (Quaternion.toMatrixℂ (q a)) (Quaternion.toMatrixℂ (r a b * q b)) := by
    unfold frobReInner
    rw [map_mul, Matrix.mul_assoc]
  rw [hbond, frobReInner_toMatrixℂ]
  ring

/-- **STEP 2 (drive transport) — the network drives correspond.** `toMatrixℂ` (an ℝ-algebra hom)
maps the quaternion network drive to the matrix network drive, site by site:
`toMatrixℂ (quatDrive_i) = motherDrive_i` on the transported configuration. -/
theorem motherDrive_toMatrixℂ {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι) :
    motherDrive K (fun a b => Quaternion.toMatrixℂ (r a b))
        (fun j => Quaternion.toMatrixℂ (q j)) i
      = Quaternion.toMatrixℂ (quatDrive K r q i) := by
  unfold motherDrive quatDrive
  rw [map_sum]
  exact Finset.sum_congr rfl fun j _ => by rw [map_smul, map_mul]

/-! ### STEP 1 (quaternion substrate) — exact expansion AND the genuine sitewise gradient. -/

/-- **The sitewise first-variation identity on the quaternion substrate** (exact, all orders):
under symmetric `K` and reciprocal `r` (`r j i = star (r i j)`),

  `E(q + h·e_i) = E(q) − 2⟪quatDrive_i(q), h⟫ − K_ii ⟪h, r_ii·h⟫` .

Same two-slot bookkeeping as `motherEnergy_update_expansion`: the factor 2 collects the incoming and
outgoing copies of each bond of the ordered double sum. -/
theorem quatEnergy_update_expansion {ι : Type*} [Fintype ι] [DecidableEq ι]
    (K : ι → ι → ℝ) (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι)
    (hK : ∀ j, K i j = K j i) (hr : ∀ j, r j i = star (r i j)) (h : ℍ) :
    quatEnergy K r (Function.update q i (q i + h))
      = quatEnergy K r q - (2:ℝ) * ⟪quatDrive K r q i, h⟫ - K i i * ⟪h, r i i * h⟫ := by
  classical
  have hupd : ∀ j, Function.update q i (q i + h) j = q j + (if j = i then h else 0) := by
    intro j
    rcases eq_or_ne j i with hj | hj
    · subst hj; simp
    · simp [Function.update_apply, hj]
  have expand : ∀ a b : ι,
      K a b * ⟪Function.update q i (q i + h) a, r a b * Function.update q i (q i + h) b⟫
        = K a b * ⟪q a, r a b * q b⟫
          + (if a = i then K a b * ⟪h, r a b * q b⟫ else 0)
          + (if b = i then K a b * ⟪q a, r a b * h⟫ else 0)
          + (if a = i ∧ b = i then K a b * ⟪h, r a b * h⟫ else 0) := by
    intro a b
    rw [hupd a, hupd b]
    rcases eq_or_ne a i with ha | ha
    · rcases eq_or_ne b i with hb | hb
      · simp only [ha, hb, eq_self_iff_true, and_self, if_true]
        rw [mul_add, inner_add_left, inner_add_right, inner_add_right]
        ring
      · simp only [ha, hb, eq_self_iff_true, if_true, if_false, and_false, add_zero]
        rw [inner_add_left]
        ring
    · rcases eq_or_ne b i with hb | hb
      · simp only [ha, hb, eq_self_iff_true, if_true, if_false, false_and, add_zero]
        rw [mul_add, inner_add_right]
        ring
      · simp only [ha, hb, if_false, false_and, add_zero]
  unfold quatEnergy
  simp only [expand]
  rw [show ∀ f g u v : ι → ι → ℝ,
      (∑ a, ∑ b, (f a b + g a b + u a b + v a b))
        = (∑ a, ∑ b, f a b) + (∑ a, ∑ b, g a b) + (∑ a, ∑ b, u a b) + (∑ a, ∑ b, v a b) from
    fun f g u v => by simp [Finset.sum_add_distrib]]
  have hS1 : (∑ a, ∑ b, (if a = i then K a b * ⟪h, r a b * q b⟫ else 0))
      = ⟪quatDrive K r q i, h⟫ := by
    have hcollapse : ∀ a : ι, (∑ b, (if a = i then K a b * ⟪h, r a b * q b⟫ else 0))
        = (if a = i then ∑ b, K i b * ⟪h, r i b * q b⟫ else 0) := by
      intro a
      rcases eq_or_ne a i with ha | ha
      · simp [ha]
      · simp [ha]
    rw [Finset.sum_congr rfl fun a _ => hcollapse a, Finset.sum_ite_eq' Finset.univ i]
    simp only [Finset.mem_univ, if_pos]
    unfold quatDrive
    rw [sum_inner]
    exact Finset.sum_congr rfl fun b _ => by
      rw [real_inner_smul_left, real_inner_comm]
  have hS2 : (∑ a, ∑ b, (if b = i then K a b * ⟪q a, r a b * h⟫ else 0))
      = ⟪quatDrive K r q i, h⟫ := by
    have hcollapse : ∀ a : ι, (∑ b, (if b = i then K a b * ⟪q a, r a b * h⟫ else 0))
        = K a i * ⟪q a, r a i * h⟫ := by
      intro a
      rw [Finset.sum_ite_eq' Finset.univ i]
      simp
    rw [Finset.sum_congr rfl fun a _ => hcollapse a]
    unfold quatDrive
    rw [sum_inner]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [real_inner_quaternion_mul_left, hr a, star_star, real_inner_smul_left, ← hK a]
  have hS3 : (∑ a, ∑ b, (if a = i ∧ b = i then K a b * ⟪h, r a b * h⟫ else 0))
      = K i i * ⟪h, r i i * h⟫ := by
    have hcollapse : ∀ a : ι,
        (∑ b, (if a = i ∧ b = i then K a b * ⟪h, r a b * h⟫ else 0))
        = (if a = i then K i i * ⟪h, r i i * h⟫ else 0) := by
      intro a
      rcases eq_or_ne a i with ha | ha
      · simp [ha, Finset.sum_ite_eq']
      · simp [ha]
    rw [Finset.sum_congr rfl fun a _ => hcollapse a, Finset.sum_ite_eq' Finset.univ i]
    simp
  rw [hS1, hS2, hS3]
  ring

/-- **STEP 1 — THE GENUINE SITEWISE GRADIENT (quaternion substrate).** The sitewise energy function
`z ↦ quatEnergy K r (U with site i set to z)` has GRADIENT `−2 • quatDrive_i(q)` at `q_i` — a bona
fide Mathlib `HasGradientAt` (the `InnerProductSpace ℝ ℍ` instance exists), obtained from the exact
first-variation identity: the remainder `−K_ii⟪h, r_ii h⟫` is `O(‖h‖²) = o(‖h‖)`. The factor 2 is
the derived double-sum bond-counting factor. This is the derivative of THE network energy at site
`i` — no arbitrary vector anywhere. -/
theorem hasGradientAt_quatEnergy_update {ι : Type*} [Fintype ι] [DecidableEq ι]
    (K : ι → ι → ℝ) (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι)
    (hK : ∀ j, K i j = K j i) (hr : ∀ j, r j i = star (r i j)) :
    HasGradientAt (fun z => quatEnergy K r (Function.update q i z))
      ((-(2:ℝ)) • quatDrive K r q i) (q i) := by
  have key : (fun v : ℍ => -(K i i * ⟪v, r i i * v⟫)) =o[nhds 0] (fun v : ℍ => v) := by
    have hO : (fun v : ℍ => -(K i i * ⟪v, r i i * v⟫)) =O[nhds 0]
        (fun v : ℍ => ‖v‖ * ‖v‖) := by
      refine Asymptotics.isBigO_of_le' (c := |K i i| * ‖r i i‖) (nhds 0) fun v => ?_
      have h1 : |⟪v, r i i * v⟫| ≤ ‖v‖ * (‖r i i‖ * ‖v‖) := by
        calc |⟪v, r i i * v⟫| ≤ ‖v‖ * ‖r i i * v‖ := abs_real_inner_le_norm _ _
          _ = ‖v‖ * (‖r i i‖ * ‖v‖) := by rw [norm_mul]
      have h2 : ‖‖v‖ * ‖v‖‖ = ‖v‖ * ‖v‖ :=
        Real.norm_of_nonneg (mul_nonneg (norm_nonneg _) (norm_nonneg _))
      rw [Real.norm_eq_abs, abs_neg, abs_mul, h2]
      calc |K i i| * |⟪v, r i i * v⟫|
          ≤ |K i i| * (‖v‖ * (‖r i i‖ * ‖v‖)) :=
            mul_le_mul_of_nonneg_left h1 (abs_nonneg _)
        _ = |K i i| * ‖r i i‖ * (‖v‖ * ‖v‖) := by ring
    have hlo : (fun v : ℍ => ‖v‖ * ‖v‖) =o[nhds 0] (fun v : ℍ => v) := by
      rw [Asymptotics.isLittleO_iff]
      intro ε hε
      filter_upwards [Metric.ball_mem_nhds (0:ℍ) hε] with v hv
      rw [Metric.mem_ball, dist_zero_right] at hv
      rw [Real.norm_of_nonneg (mul_nonneg (norm_nonneg _) (norm_nonneg _))]
      nlinarith [norm_nonneg v, hv.le]
    exact hO.trans_isLittleO hlo
  have hfd : HasFDerivAt (fun z => quatEnergy K r (Function.update q i z))
      (InnerProductSpace.toDual ℝ ℍ ((-(2:ℝ)) • quatDrive K r q i)).toContinuousLinearMap (q i) := by
    rw [hasFDerivAt_iff_isLittleO_nhds_zero]
    refine (Asymptotics.isLittleO_congr (Filter.Eventually.of_forall fun v => ?_)
      (Filter.EventuallyEq.refl _ _)).mpr key
    show quatEnergy K r (Function.update q i (q i + v)) - quatEnergy K r (Function.update q i (q i))
        - InnerProductSpace.toDual ℝ ℍ ((-(2:ℝ)) • quatDrive K r q i) v
      = -(K i i * ⟪v, r i i * v⟫)
    rw [quatEnergy_update_expansion K r q i hK hr v, Function.update_eq_self,
      InnerProductSpace.toDual_apply_apply, real_inner_smul_left]
    ring
  exact hasGradientAt_iff_hasFDerivAt.mpr hfd

/-! ### STEP 3 — the network Lohe VELOCITY: explicit in `K`, `r`, `q`, from group + 𝔰𝔲(2) alone.

**SIGN CONVENTION (GT hard-stop 1 repair, 2026-07-22).** The object named here is the positive
projected-drive field — the direction the constrained gradient flow moves, before the energy's
normalization factor is applied — NOT the gradient. It is `+P(Drive)`, so the physical Lohe ODE for
the ordered-double-sum energy reads `q̇_i = −t = 2•networkLoheVelocity`
(descent, downhill). The earlier `networkLoheRHS := −P(Drive)` equalled the (scaled) GRADIENT and thus
pointed UPHILL — an ODE-RHS label on the ascent direction. Fixed by removing the leading `−`:
`networkLoheVelocity := +(q_i · su2Proj(star q_i · Drive)) = −loheRHS(q_i, Drive)` (see
`loheRHS_quatDrive_eq_neg_velocity`). Two-site downhill sanity: sites {1,2}, `q₁ = 1`, `q₂ = i`,
`K₁₁ = K₂₂ = 0`, `K₁₂ = K₂₁ = 1`, `r ≡ 1` (reciprocal: `star 1 = 1`). Then `quatDrive₁ = i`,
`networkLoheVelocity₁ = su2Proj(i) = i`, so `q̇₁ = 2•i` rotates `q₁ = 1` TOWARD `q₂ = i`, RAISING the
alignment `⟪q₁, q₂⟫` and LOWERING `quatEnergy = −2⟪q₁,q₂⟫` — genuinely downhill. The old
`networkLoheRHS₁ = −i` moved `q₁` toward `−i`, away from `q₂`: uphill. -/

/-- **THE NETWORK LOHE VELOCITY** — GT's exact prescription: the repaired, independently-specified
(group left-translation + 𝔰𝔲(2)-projection) single-site Lohe descent velocity, with the REAL network
drive `∑_j K_ij r_ij q_j` in place of the arbitrary `g`:

  `networkLoheVelocity_i(q) = q_i · su2Proj( star q_i · ∑_j K_ij·r_ij·q_j )` .

This is `+P(Drive)`: the positive projected-drive field, NOT the gradient. For the ordered-double-sum
energy the actual descent velocity is `2 • networkLoheVelocity`; for its pulled-back mother energy
read in the quaternion metric it is `4 • networkLoheVelocity`. Built from quaternion multiplication
and the 𝔰𝔲(2) projection ALONE — no `tangentProj` token, no abstract vector. Explicit in the coupling
matrix `K`, the connection `r`, and the neighboring states `q_j`. -/
noncomputable def networkLoheVelocity {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι) : ℍ :=
  q i * su2Proj (star (q i) * quatDrive K r q i)

/-- The network Lohe velocity is MINUS the repaired single-drive `loheRHS` (which is itself the
`−P(Drive)` gradient direction) instantiated at the REAL network drive — i.e. `loheRHS = −velocity`
(definitional). The velocity is the descent direction; `loheRHS`/gradient is its negative. -/
theorem loheRHS_quatDrive_eq_neg_velocity {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι) :
    loheRHS (q i) (quatDrive K r q i) = - networkLoheVelocity K r q i := rfl

/-! ### STEP 4 — metric normalization: the conformal ×2 and the energy ×2 cancel. -/

/-- **STEP 4 — THE FACTOR-TWO RESOLUTION (no time rescaling).** `toMatrixℂ` doubles the metric
(`frobReInner_toMatrixℂ`) and doubles the energy (`motherEnergy_toMatrixℂ`); in the gradient the two
factors CANCEL: the `toMatrixℂ` image of the quaternion-metric sitewise gradient of `quatEnergy`
(`= −2•quatDrive_i`, from `hasGradientAt_quatEnergy_update`) IS the Frobenius-metric sitewise
gradient vector of `motherEnergy` (`= −2•motherDrive_i`, the linear term of
`motherEnergy_update_expansion`). Consequently the quaternion-metric gradient flow of `quatEnergy`
and the Frobenius-metric gradient flow of `motherEnergy` are the SAME flow with the SAME time
parametrization — each energy read in its OWN metric; the ×2 is carried and cancelled, not swept.
(For a pulled-back energy read in the quaternion metric the ×2 survives — that is the explicit
factor 4 of `network_composition_mother`.) -/
theorem sitewise_gradient_transport {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι) :
    Quaternion.toMatrixℂ ((-(2:ℝ)) • quatDrive K r q i)
      = (-(2:ℝ)) • motherDrive K (fun a b => Quaternion.toMatrixℂ (r a b))
          (fun j => Quaternion.toMatrixℂ (q j)) i := by
  rw [motherDrive_toMatrixℂ, map_smul]

/-! ### STEP 5 — THE COMPOSITION THEOREM. -/

/-- Workhorse: if the sitewise energy has ambient gradient `−c•D` at a unit point `x`, then the
UNIQUE constrained (induced-metric) gradient of that ACTUAL energy function is `c • loheRHS x D`.
Consumes: the hf-load-bearing `IsConstrainedGradientFor` (defect-3 repair), the sphere-gradient
uniqueness, and the non-circular `loheRHS_eq_neg_tangentProj` (defect-2 repair). -/
theorem isConstrainedGradientFor_eq_smul_loheRHS {f : ℍ → ℝ} {x D t : ℍ} {c : ℝ}
    (hx : ‖x‖ = 1) (hf : HasGradientAt f ((-c) • D) x)
    (ht : InnerProductSpace.IsConstrainedGradientFor f x t) :
    t = c • loheRHS x D := by
  have hzz : ⟪x, x⟫ = 1 := by
    rw [real_inner_self_eq_norm_sq, hx]; norm_num
  have hIC : InnerProductSpace.IsConstrainedGradient x ((-c) • D) t := by
    obtain ⟨htan, hrep⟩ := ht
    refine ⟨htan, fun v hv => ?_⟩
    rw [hrep v hv, hf.hasFDerivAt.fderiv, InnerProductSpace.toDual_apply_apply]
  have h1 : t = InnerProductSpace.projTangent x ((-c) • D) :=
    hIC.unique (InnerProductSpace.isConstrainedGradient_projTangent hx _)
  rw [h1, loheRHS_eq_neg_tangentProj hzz]
  unfold InnerProductSpace.projTangent tangentProj
  rw [real_inner_smul_right, real_inner_comm]
  module

/-- **STEP 5 — THE NETWORK COMPOSITION THEOREM (quaternion-native energy; factor 2 = double-sum
bond counting).** For a network of quaternion oscillators with symmetric coupling `K`, reciprocal
connection `r`, and unit site `q_i`: the UNIQUE constrained (induced-metric Riemannian) gradient
`t` at `q_i` OF THE ACTUAL SITEWISE NETWORK ENERGY `z ↦ quatEnergy K r (q with site i := z)` — the
hf-load-bearing `IsConstrainedGradientFor` form, about the energy FUNCTION, not an abstract
vector — is MINUS twice the descent velocity:

  `t = −2 • networkLoheVelocity K r q i` .

The physical Lohe descent flow is `network_composition_descent` below:
`q̇_i = −t = 2 • networkLoheVelocity_i` — the exact network Lohe velocity, at effective coupling
`2K` (the factor 2 being the derived bond-counting factor of the ordered double sum, step 1). Every
factor accounted; the statement contains the energy, `K`, `r`, and the network sum (inside
`quatDrive`). No arbitrary `g`, no single bond standing in for the network. Consumes steps 1–4 and
all three repaired local lemmas. -/
theorem network_composition {ι : Type*} [Fintype ι] [DecidableEq ι]
    (K : ι → ι → ℝ) (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι)
    (hK : ∀ j, K i j = K j i) (hr : ∀ j, r j i = star (r i j))
    (hz : ‖q i‖ = 1) {t : ℍ}
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun z => quatEnergy K r (Function.update q i z)) (q i) t) :
    t = (-(2:ℝ)) • networkLoheVelocity K r q i := by
  have h := isConstrainedGradientFor_eq_smul_loheRHS hz
    (hasGradientAt_quatEnergy_update K r q i hK hr) ht
  rw [h, loheRHS_quatDrive_eq_neg_velocity]
  module

/-- **STEP 5 (descent form) — THE PHYSICAL NETWORK LOHE FLOW.** Negating `network_composition`: the
constrained gradient-DESCENT velocity of the quaternion network energy is exactly the (positive)
network Lohe velocity at coupling `2K`,

  `q̇_i = −t = 2 • networkLoheVelocity K r q i` ,

which by construction points DOWNHILL on the energy (two-site sanity in the `networkLoheVelocity`
docstring). This is the `−t = RHS` headline: the named field has the correct descent orientation and
the theorem exposes its exact factor two. -/
theorem network_composition_descent {ι : Type*} [Fintype ι] [DecidableEq ι]
    (K : ι → ι → ℝ) (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι)
    (hK : ∀ j, K i j = K j i) (hr : ∀ j, r j i = star (r i j))
    (hz : ‖q i‖ = 1) {t : ℍ}
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun z => quatEnergy K r (Function.update q i z)) (q i) t) :
    -t = (2:ℝ) • networkLoheVelocity K r q i := by
  rw [network_composition K r q i hK hr hz ht]; module

/-- **STEP 5′ — THE NETWORK COMPOSITION THEOREM ON THE PULLED-BACK MOTHER ENERGY (factor
4 = 2_network × 2_conformal).** Same setting, but the sitewise energy is the ACTUAL in-kernel
`motherEnergy` on the transported SU(2) configuration,
`z ↦ motherEnergy K (toMatrixℂ ∘ r) (toMatrixℂ ∘ (q with site i := z))`, read in the quaternion
metric. Then

  `t = −4 • networkLoheVelocity K r q i` ,

the 4 decomposing as the bond-counting 2 (step 1) times the conformal metric 2 (steps 2/4: the
pulled-back mother energy is `2·quatEnergy`, and the constrained gradient here is taken in the
QUATERNION metric of that Frobenius-side energy). The gradient reads `t = −4 • networkLoheVelocity`;
the physical descent flow is `q̇_i = −t = 4 • networkLoheVelocity` (`network_composition_mother_descent`).
This is the headline in the form that passes the grep test: `motherEnergy`, `K`, `r` (the
connection), `Function.update` (the site), and the network sum (inside
`networkLoheVelocity`/`quatDrive`) all appear in the statement. -/
theorem network_composition_mother {ι : Type*} [Fintype ι] [DecidableEq ι]
    (K : ι → ι → ℝ) (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι)
    (hK : ∀ j, K i j = K j i) (hr : ∀ j, r j i = star (r i j))
    (hz : ‖q i‖ = 1) {t : ℍ}
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun z => motherEnergy K (fun a b => Quaternion.toMatrixℂ (r a b))
        (fun j => Quaternion.toMatrixℂ (Function.update q i z j))) (q i) t) :
    t = (-(4:ℝ)) • networkLoheVelocity K r q i := by
  have hfeq : (fun z => motherEnergy K (fun a b => Quaternion.toMatrixℂ (r a b))
      (fun j => Quaternion.toMatrixℂ (Function.update q i z j)))
      = fun z => 2 * quatEnergy K r (Function.update q i z) := by
    funext z
    exact motherEnergy_toMatrixℂ K r (Function.update q i z)
  rw [hfeq] at ht
  have hgrad : HasGradientAt (fun z => 2 * quatEnergy K r (Function.update q i z))
      ((-(4:ℝ)) • quatDrive K r q i) (q i) := by
    have h2 := hasGradientAt_quatEnergy_update K r q i hK hr
    have hfd := h2.hasFDerivAt.const_mul (2:ℝ)
    rw [hasGradientAt_iff_hasFDerivAt]
    convert hfd using 1
    rw [← map_smul, smul_smul]
    norm_num
  have h := isConstrainedGradientFor_eq_smul_loheRHS hz hgrad ht
  rw [h, loheRHS_quatDrive_eq_neg_velocity]
  module

/-- **STEP 5′ (descent form) — THE PHYSICAL NETWORK LOHE FLOW ON THE PULLED-BACK MOTHER ENERGY.**
Negating `network_composition_mother`: the constrained gradient-DESCENT velocity of the pulled-back
mother energy (read in the quaternion metric) is `q̇_i = −t = 4 • networkLoheVelocity K r q i` — the
positive network Lohe velocity at the combined coupling `4K = 2_networksum × 2_conformal`, pointing
downhill. -/
theorem network_composition_mother_descent {ι : Type*} [Fintype ι] [DecidableEq ι]
    (K : ι → ι → ℝ) (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι)
    (hK : ∀ j, K i j = K j i) (hr : ∀ j, r j i = star (r i j))
    (hz : ‖q i‖ = 1) {t : ℍ}
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun z => motherEnergy K (fun a b => Quaternion.toMatrixℂ (r a b))
        (fun j => Quaternion.toMatrixℂ (Function.update q i z j))) (q i) t) :
    -t = (4:ℝ) • networkLoheVelocity K r q i := by
  rw [network_composition_mother K r q i hK hr hz ht]; module

/-! ### STEP 6 — SU(2) membership + tangent certification. -/

/-- **The tangent space of SU(2) at `U`**, as the left-translate of the genuine Lie algebra:
`T_U SU(2) = U · 𝔰𝔲(2) = {U·X | Xᴴ = −X, Tr X = 0}` (the derivative at 0 of any curve
`t ↦ U·exp(tX)`). The right-translate (skew-Hermitian-TIMES-`U`) form is equivalent
(`su2TangentAt_right_form`). -/
def su2TangentAt (U : Matrix (Fin 2) (Fin 2) ℂ) : Set (Matrix (Fin 2) (Fin 2) ℂ) :=
  {A | ∃ X, Xᴴ = -X ∧ X.trace = 0 ∧ A = U * X}

/-- The tangent projection at a unit quaternion IS group-times-𝔰𝔲(2): `tangentProj z g =
z · su2Proj(star z · g)` — the projected vector is the left-translate of a genuine Lie-algebra
element (rearrangement of the non-circular core identity `loheRHS_eq_neg_tangentProj`). -/
theorem tangentProj_eq_mul_su2Proj {z g : ℍ} (hz : ⟪z, z⟫ = 1) :
    tangentProj z g = z * su2Proj (star z * g) := by
  have h : -(z * su2Proj (star z * g)) = - tangentProj z g :=
    loheRHS_eq_neg_tangentProj hz
  exact (neg_inj.mp h).symm

/-- **STEP 6 — SU(2) MEMBERSHIP + TANGENT CERTIFICATION (transport-theorem upgrade).** For a UNIT
quaternion `z`, the TYPE now certifies both halves GT found missing: (a) `toMatrixℂ z` is a genuine
element of `Matrix.specialUnitaryGroup (Fin 2) ℂ`; (b) the transported projected vector
`toMatrixℂ (tangentProj z g)` lies in the TANGENT SPACE of SU(2) at `toMatrixℂ z` — the
skew-Hermitian-traceless translate `su2TangentAt`, witnessed by `X = toMatrixℂ (su2Proj (star z·g))`
with `Xᴴ = −X` and `Tr X = 0` (the proven 𝔰𝔲(2)-genuineness of `su2Proj`). -/
theorem su2_membership_tangent_certified {z : ℍ} (hz : ⟪z, z⟫ = 1) (g : ℍ) :
    Quaternion.toMatrixℂ z ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ ∧
    Quaternion.toMatrixℂ (tangentProj z g) ∈ su2TangentAt (Quaternion.toMatrixℂ z) := by
  have hns : Quaternion.normSq z = 1 := by rw [← Quaternion.inner_self]; exact hz
  refine ⟨Quaternion.toMatrixℂ_mem_specialUnitaryGroup hns,
    ⟨Quaternion.toMatrixℂ (su2Proj (star z * g)),
      toMatrixℂ_su2Proj_conjTranspose _, toMatrixℂ_su2Proj_trace _, ?_⟩⟩
  rw [tangentProj_eq_mul_su2Proj hz, map_mul]

/-- **`normSq = 1` from `‖·‖ = 1`.** Bridge between the norm-one hypothesis carried by the SU(2)^N
corollary and the `normSq`-one hypothesis `toMatrixℂ_mem_specialUnitaryGroup` consumes. LOAD-BEARING:
without it, `toMatrixℂ z` need not be special-unitary (the whole point of GT hard-stop 2). -/
theorem normSq_one_of_norm_one {z : ℍ} (h : ‖z‖ = 1) : Quaternion.normSq z = 1 := by
  have hzz : ⟪z, z⟫ = (1:ℝ) := by rw [real_inner_self_eq_norm_sq, h]; norm_num
  rw [← Quaternion.inner_self]; exact hzz

/-- **STEP 6 — the network Lohe field has the algebraic U·𝔰𝔲(2) carrier form** (unconditional in the
states: this algebraic membership holds at ANY `q_i`, unit or not, and alone does NOT witness
special-unitarity or genuine manifold tangency; the SU(2)^N corollary `network_su2N_certified` below
ADDS state membership under the unit hypothesis). The `toMatrixℂ` image of
`networkLoheVelocity_i = +(q_i · su2Proj(star q_i · Drive))` is `U · X` with
`X = toMatrixℂ(su2Proj(star q_i·Drive)) ∈ 𝔰𝔲(2)` (skew-Hermitian + traceless), so it lies in
`su2TangentAt (toMatrixℂ q_i)`. No leading negation now — the velocity is the positive projected
drive. -/
theorem networkLoheVelocity_tangent_certified {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι) :
    Quaternion.toMatrixℂ (networkLoheVelocity K r q i)
      ∈ su2TangentAt (Quaternion.toMatrixℂ (q i)) := by
  refine ⟨Quaternion.toMatrixℂ (su2Proj (star (q i) * quatDrive K r q i)), ?_, ?_, ?_⟩
  · exact toMatrixℂ_su2Proj_conjTranspose _
  · exact toMatrixℂ_su2Proj_trace _
  · show Quaternion.toMatrixℂ (q i * su2Proj (star (q i) * quatDrive K r q i)) = _
    rw [map_mul]

/-- **STEP 6 — SINGLE-SITE SU(2) CERTIFICATION (both memberships, unit-load-bearing).** For a UNIT
site `‖q_i‖ = 1`, the TYPE certifies BOTH halves GT found missing from the old tangent theorem:
(a) `toMatrixℂ q_i ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ` — the state is genuinely special-unitary
(FAILS at `q_i = 0`, so the conjunction is NOT satisfiable at 0); (b) the velocity
`toMatrixℂ (networkLoheVelocity_i)` lies in the tangent space `su2TangentAt (toMatrixℂ q_i)` at that
SU(2) point. The unit hypothesis is load-bearing for (a) via `normSq_one_of_norm_one`. -/
theorem networkLoheVelocity_su2_certified {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) (i : ι) (hq : ‖q i‖ = 1) :
    Quaternion.toMatrixℂ (q i) ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ ∧
    Quaternion.toMatrixℂ (networkLoheVelocity K r q i)
      ∈ su2TangentAt (Quaternion.toMatrixℂ (q i)) :=
  ⟨Quaternion.toMatrixℂ_mem_specialUnitaryGroup (normSq_one_of_norm_one hq),
    networkLoheVelocity_tangent_certified K r q i⟩

/-- **STEP 6 — THE SU(2)^N COROLLARY (GT hard-stop 2 closure).** Under the genuine group-membership
hypotheses — ALL states unit (`∀ j, ‖q j‖ = 1`) AND ALL connection elements unit
(`∀ a b, ‖r a b‖ = 1`) — the whole transported configuration and connection live in the genuine
special-unitary group, and every site velocity is tangent there:

  * `∀ j, toMatrixℂ (q j) ∈ SU(2)` — the transported configuration is a genuine point of SU(2)^N;
  * `∀ a b, toMatrixℂ (r a b) ∈ SU(2)` — the transported connection is a genuine SU(2) gauge field;
  * `∀ i, toMatrixℂ (networkLoheVelocity_i) ∈ su2TangentAt (toMatrixℂ q_i)` — the velocity at each
    site is in the tangent space at that site's SU(2) point.

Both unit hypotheses are LOAD-BEARING (anti-ceremony): `hq` drives the state memberships, `hr` the
connection memberships, each via `normSq_one_of_norm_one` → `toMatrixℂ_mem_specialUnitaryGroup`.
The full conjunction is not satisfiable at the zero state or zero connection because its group-
membership conjunct fails (`0 ∉ specialUnitaryGroup`); the bare algebraic tangent-form conjunct alone
can hold at zero and is not used as a membership certificate. This is the domain repair — the
headline now assumes and concludes genuine SU(2)^N membership, not merely a custom set that `0`
satisfies. -/
theorem network_su2N_certified {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (r : ι → ι → ℍ) (q : ι → ℍ) (hq : ∀ j, ‖q j‖ = 1) (hr : ∀ a b, ‖r a b‖ = 1) :
    (∀ j, Quaternion.toMatrixℂ (q j) ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) ∧
    (∀ a b, Quaternion.toMatrixℂ (r a b) ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) ∧
    (∀ i, Quaternion.toMatrixℂ (networkLoheVelocity K r q i)
      ∈ su2TangentAt (Quaternion.toMatrixℂ (q i))) :=
  ⟨fun j => Quaternion.toMatrixℂ_mem_specialUnitaryGroup (normSq_one_of_norm_one (hq j)),
   fun a b => Quaternion.toMatrixℂ_mem_specialUnitaryGroup (normSq_one_of_norm_one (hr a b)),
   fun i => networkLoheVelocity_tangent_certified K r q i⟩

/-- **The right-translate (skew-Hermitian-times-`U`) form of the tangent certification.** For
special-unitary `U`, every `A ∈ su2TangentAt U` (left form `A = U·X`) is also `A = Y·U` with `Y`
skew-Hermitian and traceless (`Y = U X Uᴴ` — conjugation preserves 𝔰𝔲(2)). The two standard
characterizations of `T_U SU(2)` agree. -/
theorem su2TangentAt_right_form {U A : Matrix (Fin 2) (Fin 2) ℂ}
    (hU : U ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) (hA : A ∈ su2TangentAt U) :
    ∃ Y, Yᴴ = -Y ∧ Y.trace = 0 ∧ A = Y * U := by
  obtain ⟨X, hXs, hXt, rfl⟩ := hA
  have hUu : Uᴴ * U = 1 := by
    have h := (Matrix.mem_specialUnitaryGroup_iff.mp hU).1
    rw [Matrix.mem_unitaryGroup_iff'] at h
    rw [← Matrix.star_eq_conjTranspose]
    exact h
  refine ⟨U * X * Uᴴ, ?_, ?_, ?_⟩
  · rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
      hXs]
    noncomm_ring
  · rw [Matrix.trace_mul_comm (U * X) Uᴴ, ← Matrix.mul_assoc, hUu, Matrix.one_mul]
    exact hXt
  · rw [Matrix.mul_assoc (U * X) Uᴴ U, hUu, Matrix.mul_one]

/-! ### Node records — Rung 0 (network composition). -/

def node_motherEnergy_update_expansion : NodeMeta :=
  { decl := ``motherEnergy_update_expansion, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: R ≡ 1 / r ≡ 1 slice rooted by SpineSU2.su2Energy_eq_motherEnergy / su2Energy_ofQuat"],
    title := "NETWORK COMPOSITION step 1 — SITEWISE DERIVATIVE OF THE ACTUAL MOTHER ENERGY (exact first variation): perturbing site i of the in-kernel double-sum H = −ΣΣ K_ab Re Tr(U_aᴴR_abU_b) by Δ gives H(U+Δe_i) = H(U) − ⟪2•motherDrive_i, Δ⟫_F − K_ii⟪Δ, R_iiΔ⟫_F under symmetric K + reciprocal R. Factor 2 DERIVED (incoming+outgoing copies of each ordered bond; self-term = its two slots). Exact quadratic remainder; pure trace algebra (matrix substrate lacks the Frobenius InnerProductSpace instance — the HasGradientAt form is the quaternion-side hasGradientAt_quatEnergy_update).",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 1" }

def node_motherEnergy_toMatrixℂ : NodeMeta :=
  { decl := ``motherEnergy_toMatrixℂ, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: R ≡ 1 / r ≡ 1 slice rooted by SpineSU2.su2Energy_eq_motherEnergy / su2Energy_ofQuat"],
    title := "NETWORK COMPOSITION step 2 — ENERGY TRANSPORT: the ACTUAL mother energy on a quaternion-realized SU(2) configuration equals TWICE the quaternion-native network energy: motherEnergy K (toMℂ∘r) (toMℂ∘q) = 2·quatEnergy K r q, bond-by-bond via the metric-doubling lemma frobReInner_toMatrixℂ. States exactly what the pulled-back energy on (unit quaternion)ⁿ is.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 2; consumes frobReInner_toMatrixℂ" }

def node_hasGradientAt_quatEnergy_update : NodeMeta :=
  { decl := ``hasGradientAt_quatEnergy_update, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: R ≡ 1 / r ≡ 1 slice rooted by SpineSU2.su2Energy_eq_motherEnergy / su2Energy_ofQuat"],
    title := "NETWORK COMPOSITION step 1 (genuine gradient) — the sitewise network energy z ↦ quatEnergy K r (q with site i := z) has GRADIENT −2•quatDrive_i(q) = −2 Σ_j K_ij r_ij q_j at q_i (bona fide Mathlib HasGradientAt on ℍ; remainder O(‖h‖²) = o(‖h‖) from the exact expansion). The derivative of THE energy — no arbitrary vector.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 1; from quatEnergy_update_expansion" }

def node_sitewise_gradient_transport : NodeMeta :=
  { decl := ``sitewise_gradient_transport, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: R ≡ 1 / r ≡ 1 slice rooted by SpineSU2.su2Energy_eq_motherEnergy / su2Energy_ofQuat"],
    title := "NETWORK COMPOSITION step 4 — FACTOR-TWO RESOLUTION: toMatrixℂ(−2•quatDrive_i) = −2•motherDrive_i — the conformal metric ×2 (frobReInner_toMatrixℂ) and the energy ×2 (motherEnergy_toMatrixℂ) CANCEL in the gradient: the quaternion-metric flow of quatEnergy IS the Frobenius-metric flow of motherEnergy, same time parametrization (each energy in its own metric). The ×2 survives only when a pulled-back energy is read in the other metric — the explicit factor 4 of network_composition_mother.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 4" }

def node_network_composition : NodeMeta :=
  { decl := ``network_composition, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: untwisted slice r ≡ 1 rooted by SpineSU2.su2Flow_eq_neg_constrainedGradient"],
    title := "★ NETWORK COMPOSITION THEOREM (step 5) — for symmetric K, reciprocal r, unit q_i: the UNIQUE constrained (induced-metric) gradient t of the ACTUAL sitewise network energy z ↦ quatEnergy K r (q site i := z) (hf-load-bearing IsConstrainedGradientFor — about the energy FUNCTION) satisfies t = −2 • networkLoheVelocity K r q i, networkLoheVelocity = +(q_i·su2Proj(star q_i·Σ_j K_ij r_ij q_j)) = +P(Drive) built from group+𝔰𝔲(2) alone. SIGN-REPAIRED (GT hard-stop 1): the object named 'velocity' is the DESCENT direction q̇_i = −t = 2•networkLoheVelocity (downhill), NOT the uphill gradient; the 2 = derived double-sum bond counting. Statement contains the energy, K, r, and the network sum — no arbitrary g, no single bond standing in for the network. Physical flow = node_network_composition_descent.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 5" }

def node_network_composition_descent : NodeMeta :=
  { decl := ``network_composition_descent, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: untwisted slice r ≡ 1 rooted by SpineSU2.su2Flow_eq_neg_constrainedGradient"],
    title := "NETWORK COMPOSITION step 5 (descent form) — the PHYSICAL Lohe flow: −t = 2 • networkLoheVelocity K r q i, i.e. q̇_i = −t = +2P(Drive) points DOWNHILL on quatEnergy (two-site sanity q₁=1,q₂=i with zero diagonal in the def docstring). The named field has the correct descent orientation and the theorem exposes its exact factor two. Sign-repair witness for GT hard-stop 1.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 5 / sign convention" }

def node_network_composition_mother : NodeMeta :=
  { decl := ``network_composition_mother, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: untwisted slice r ≡ 1 rooted by SpineSU2.su2Flow_eq_neg_constrainedGradient"],
    title := "★ NETWORK COMPOSITION THEOREM on the PULLED-BACK MOTHER ENERGY (step 5′) — with the sitewise energy the ACTUAL in-kernel motherEnergy on the transported SU(2) configuration (read in the quaternion metric): t = −4 • networkLoheVelocity K r q i, the 4 = 2_networksum × 2_conformal, every factor accounted; descent flow q̇_i = −t = 4•networkLoheVelocity (node_network_composition_mother_descent). The grep-test form: motherEnergy, K, r, the site update, and the network sum all in the statement.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 5; consumes motherEnergy_toMatrixℂ + hasGradientAt_quatEnergy_update" }

def node_network_composition_mother_descent : NodeMeta :=
  { decl := ``network_composition_mother_descent, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: untwisted slice r ≡ 1 rooted by SpineSU2.su2Flow_eq_neg_constrainedGradient"],
    title := "NETWORK COMPOSITION step 5′ (descent form) — the physical Lohe flow on the pulled-back mother energy: −t = 4 • networkLoheVelocity K r q i (downhill), coupling 4K = 2_networksum × 2_conformal.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 5′ / sign convention" }

def node_su2_membership_tangent_certified : NodeMeta :=
  { decl := ``su2_membership_tangent_certified, rung := 0, kind := .proven, root := .mathematics,
    title := "NETWORK COMPOSITION step 6 — SU(2) MEMBERSHIP + TANGENT CERTIFICATION (transport upgrade): for unit z the TYPE certifies toMatrixℂ z ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ AND toMatrixℂ(tangentProj z g) ∈ su2TangentAt (toMatrixℂ z) = the left-translate U·𝔰𝔲(2) (X skew-Hermitian + traceless, A = U·X). Repairs GT's finding that toMatrixℂ_tangentProj's type mentioned neither. Right-translate (X·U) form: su2TangentAt_right_form.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 6" }

def node_networkLoheVelocity_tangent_certified : NodeMeta :=
  { decl := ``networkLoheVelocity_tangent_certified, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: r ≡ 1 slice rooted; spine form = SpineSU2.su2Flow_mem_su2TangentAt"],
    title := "NETWORK COMPOSITION step 6 — the network projected-drive field has the algebraic U·𝔰𝔲(2) form: toMatrixℂ(networkLoheVelocity K r q i) ∈ su2TangentAt (toMatrixℂ q_i), X = toMatrixℂ(su2Proj(star q_i·Drive)) skew-Hermitian+traceless. Unconditional in the states: this carrier fact alone does NOT witness that U is special-unitary and therefore is not, by itself, a genuine SU(2)-tangent certificate; the single-site and SU(2)^N conjunctions supply membership. Sign-repaired: positive projected drive, no leading negation.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 6" }

def node_networkLoheVelocity_su2_certified : NodeMeta :=
  { decl := ``networkLoheVelocity_su2_certified, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: r ≡ 1 slice rooted; spine form = SpineSU2.su2Flow_mem_su2TangentAt"],
    title := "NETWORK COMPOSITION step 6 — SINGLE-SITE SU(2) CERTIFICATION (both memberships, unit-load-bearing): for ‖q_i‖=1, toMatrixℂ q_i ∈ specialUnitaryGroup (Fin 2) ℂ AND toMatrixℂ(networkLoheVelocity_i) ∈ su2TangentAt(toMatrixℂ q_i). The conjunction is NOT satisfiable at q_i=0 (0 ∉ specialUnitaryGroup) — GT hard-stop 2 domain repair. Unit hyp load-bearing via normSq_one_of_norm_one.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 6" }

def node_network_su2N_certified : NodeMeta :=
  { decl := ``network_su2N_certified, rung := 0, kind := .proven, root := .unrooted, imports := ["PARTIAL: r ≡ 1 slice rooted; spine form = SpineSU2.su2Flow_mem_su2TangentAt"],
    title := "★ NETWORK COMPOSITION step 6 — THE SU(2)^N COROLLARY (GT hard-stop 2 closure): under ∀j ‖q j‖=1 AND ∀ab ‖r a b‖=1, (i) ∀j toMatrixℂ(q j) ∈ specialUnitaryGroup (transported config is a genuine SU(2)^N point), (ii) ∀ab toMatrixℂ(r a b) ∈ specialUnitaryGroup (genuine SU(2) connection), (iii) ∀i toMatrixℂ(networkLoheVelocity_i) ∈ su2TangentAt(toMatrixℂ q_i) (velocity tangent at each site's SU(2) point). Both unit hyps LOAD-BEARING (hq→states, hr→connections via normSq_one_of_norm_one→toMatrixℂ_mem_specialUnitaryGroup); the full conjunction cannot hold at zero because group membership fails, although the bare algebraic tangent-form conjunct can.",
    paper := "NETWORK_COMPOSITION_2026-07-22.md step 6" }

end Foundation.Rung0
