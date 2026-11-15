/-
Rung 0 (exact Gibbs averages of a finite state set; the key-write lever) — THE MASKED WRITE. APPLY THE LEARNING WRITE
ONLY TO A FIXED CLASS S OF THE COUPLINGS. THE MASKED STEP IS THE GRADIENT OF THE SAME OBJECTIVE WITH THE OTHER COUPLINGS
HELD AS PARAMETERS; ITS SLOPE IS Σ_{b∈S} g_b² ≥ 0, ZERO EXACTLY WHEN THE WRITE VANISHES ON S. FiniteNudge's ASCENT
LAWS SURVIVE: THE SAME CAPITAL RISES, AT η Σ_{b∈S} write_b², NO FASTER THAN UNDER THE FULL WRITE. ONE CONCLUSION DOES
NOT SURVIVE: GROWING ONLY THE MASKED BONDS IN PROPORTION CAN RAISE THE ENTROPY.

The organism's learning write is a contrast (equilibrium-propagation) step on the couplings. The key-write lever
(DESIGN 11.233) applies that step only to a subset S of the couplings: a fixed class of bonds, chosen by the bond's type
(every bond but the key rows), the same for every memory. FiniteNudge (DESIGN 11.241) proves that the centred finite-
nudge write is the exact slope of one capital C_n, so that C_n rises at η Σ_b write_b² along the write. This file asks
what of that survives restriction to S.

WHAT IS PROVEN (kernel-checked; Mathlib and the canon FiniteNudge, FiniteTempEP, GibbsEntropy; no new axiom, no
sorry). `mask S g` is g on S and zero elsewhere (P_S g).
(a) THE ELEMENTARY FACT, on `ι → ℝ` with ι finite.
* `inner_mask`, `sum_sq_mask`: ⟨g, P_S g⟩ = Σ_{i∈S} g_i² = ‖P_S g‖² (sums of coordinates).
* `inner_mask_nonneg`, `inner_mask_eq_zero_iff`: it is ≥ 0, and = 0 exactly when g vanishes on S.
* `restricted_hasFDerivAt` (THE MASKED STEP IS THE RESTRICTED GRADIENT): if F has derivative F' at x, the restricted
  objective y ↦ F(y on S, x off S) (`embed`: the couplings outside S held at x as parameters) has derivative F' ∘ P_S
  at x. `restricted_partial`: its partial derivative in coordinate i is (P_S g)_i, g_i = F'(e_i) the partial
  derivatives of F. `clm_apply_eq_sum`, `masked_step_slope`: F'(P_S g) = Σ_{i∈S} g_i², the first-order change of F
  along the masked step.
(b) ASCENT FOR A SMALL MASKED STEP.
* `masked_ascent`: if F(x + v) ≥ F(x) + ⟨g, v⟩ − (L/2)‖v‖² for every v supported on S (a quadratic lower bound with
  constant L, needed only along S), then F(x + η P_S g) ≥ F(x) + η (1 − ηL/2) Σ_{i∈S} g_i² for every real η.
* `masked_ascent_nonneg`, `masked_ascent_strict`: for 0 ≤ η and ηL ≤ 2 the step does not lower F; for 0 < η, ηL < 2
  and g not zero on S it raises F strictly.
(c) FiniteNudge'S CONCLUSIONS UNDER THE MASK (bonds `B`, mask `S : Finset B`).
* `masked_path_hasDerivAt` (THE MASKED WRITE IS THE EXACT SLOPE OF THE CAPITAL IN THE MASKED BONDS): along any path
  that moves only the bonds in S, dC_n/dt = Σ_{b∈S} K'_b write_b, at any size of nudge.
* `masked_nudge_ascent` (THE MASKED ASCENT): if K'_b = η (P_S write)_b then dC_n/dt = η Σ_{b∈S} write_b².
  `masked_nudge_ascent_gains`: the same with a gain g_b on each bond: Σ_{b∈S} g_b write_b².
* `masked_rate_nonneg`, `masked_rate_eq_zero_iff`: the rate is ≥ 0 for η ≥ 0; for η > 0 it is 0 exactly when the
  write vanishes on S (the masked flow can stop where the full write does not vanish off S).
* `full_rate_split`, `masked_rate_le_full`: the full rate is the masked rate plus η Σ_{b∉S} write_b²; so at the same η
  the masked write climbs C_n no faster than the full write.
* `masked_one_ascent`: the one capital (Hebbian term plus μ times the reward term) rises at η Σ_{b∈S} oneWrite_b².
* `masked_write_tendsto`, `masked_reward_ascent`: as the nudge vanishes the masked write tends to the masked
  covariance rule, and the masked limit write climbs the limit capital ⟨R⟩ − cost at η Σ_{b∈S} (β Cov(a_b, R) − K_b/r)².
* `masked_write_eq_centeredEPContrast`: on S the masked write is the canon's centred contrast less the decay; off S it
  is zero.
* `masked_entropy_bonds`: along a path moving only the bonds in S, dS/dt = −β² Σ_{b∈S} K'_b Cov(u, a_b).
* `masked_scaling_hasDerivAt` (WHAT DOES NOT CARRY OVER): growing only the masked bonds in proportion (K'_b = c K_b on
  S, 0 off S), with the world silent, changes the entropy at −c β² Cov(u, u_S), u_S = Σ_{b∈S} K_b a_b, not at
  −c β² Var(u). `masked_scaling_reversed`: when the off-mask utility is −2 u_S (so u = −u_S) the rate is +c β² Var(u).
  `masked_scaling_raises_entropy`: on two states and two bonds (agreements (1, −1) on both bonds, strengths (1, −2),
  S the first bond) the rate is strictly positive for every c > 0 and β ≠ 0. FiniteNudge's `entropy_scaling_nonpos`
  ("order built, entropy lowered") is false for masked growth.

WHAT CARRIES OVER WITHOUT A NEW STATEMENT. The capital is the same function; the mask changes only the direction of
the flow. So `bracket_eq_average_reward`, `bracket_tendsto_reward`, `nudgeCapital_tendsto` (what the capital is and its
limit), `Phi_path_hasDerivAt`, `Phi_nudge_hasDerivAt`, `mean_nudge_hasDerivAt` (slopes along any path) and the ledger
`Phi_eq_held_add_entropy`, `held_path_hasDerivAt`, `entropy_path_hasDerivAt` (any slow path of the utility, masked or
not) hold as stated.

SCOPE (what is NOT shown). Everything here is FiniteNudge's idealised setting: exact Gibbs averages of a finite state
set, a quasi-static path, constant mobility, the cost K²/(2r). The organism's masked write is a finite step on windowed
averages; (b) is the only discrete-step statement, and its smoothness constant L is a hypothesis. The mask S is fixed:
the restricted-gradient reading (a) and the path statements need S not to depend on the couplings (the instantaneous
rate identity in (c) holds for whatever S is applied at that instant, but then the flow is not the gradient flow of a
fixed restricted function). Whether the masked flow reaches the same accuracy as the full write, and what C_n's value
at the masked flow's rest points is, are not addressed. That the organism's key rows carry no useful part of the write
is a measurement (DESIGN 11.230, 11.237), not a theorem here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FiniteNudge

namespace Foundation.Rung0.MaskedWrite

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.FiniteNudge
open scoped BigOperators Topology

/-! ## (a) The elementary fact -/

section Elementary

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The masked step `P_S g`: `g` on `S`, zero elsewhere. -/
def mask (S : Finset ι) (g : ι → ℝ) : ι → ℝ := fun i => if i ∈ S then g i else 0

omit [Fintype ι] in
theorem mask_of_not_mem {S : Finset ι} {i : ι} (hi : i ∉ S) (g : ι → ℝ) : mask S g i = 0 := if_neg hi

omit [Fintype ι] in
theorem mask_of_mem {S : Finset ι} {i : ι} (hi : i ∈ S) (g : ι → ℝ) : mask S g i = g i := if_pos hi

/-- A masked vector against anything: `Σ_i (P_S f)_i g_i = Σ_{i∈S} f_i g_i`. -/
theorem sum_mask_mul (S : Finset ι) (f g : ι → ℝ) : ∑ i, mask S f i * g i = ∑ i ∈ S, f i * g i := by
  simp only [mask, ite_mul, zero_mul]
  rw [Finset.sum_ite_mem, Finset.univ_inter]

/-- **THE MASKED INNER PRODUCT.** `⟨g, P_S g⟩ = Σ_{i∈S} g_i²`. -/
theorem inner_mask (S : Finset ι) (g : ι → ℝ) : ∑ i, g i * mask S g i = ∑ i ∈ S, g i ^ 2 := by
  rw [show (∑ i, g i * mask S g i) = ∑ i, mask S g i * g i from
    Finset.sum_congr rfl (fun i _ => mul_comm _ _), sum_mask_mul]
  exact Finset.sum_congr rfl (fun i _ => (sq (g i)).symm)

/-- `‖P_S g‖² = Σ_{i∈S} g_i²`. -/
theorem sum_sq_mask (S : Finset ι) (g : ι → ℝ) : ∑ i, mask S g i ^ 2 = ∑ i ∈ S, g i ^ 2 := by
  have h : ∀ i, mask S g i ^ 2 = mask S g i * g i := by
    intro i
    unfold mask
    split_ifs <;> ring
  simp only [h]
  rw [sum_mask_mul]
  exact Finset.sum_congr rfl (fun i _ => (sq (g i)).symm)

/-- `⟨g, P_S g⟩ ≥ 0`. -/
theorem inner_mask_nonneg (S : Finset ι) (g : ι → ℝ) : 0 ≤ ∑ i, g i * mask S g i := by
  rw [inner_mask]
  exact Finset.sum_nonneg (fun i _ => sq_nonneg _)

/-- `⟨g, P_S g⟩ = 0` exactly when `g` vanishes on `S`. -/
theorem inner_mask_eq_zero_iff (S : Finset ι) (g : ι → ℝ) :
    ∑ i, g i * mask S g i = 0 ↔ ∀ i ∈ S, g i = 0 := by
  rw [inner_mask, Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg _)]
  constructor
  · intro h i hi
    exact (pow_eq_zero_iff two_ne_zero).mp (h i hi)
  · intro h i hi
    rw [h i hi]
    ring

/-- The mask as a continuous linear map on `ι → ℝ`. -/
noncomputable def maskCLM (S : Finset ι) : (ι → ℝ) →L[ℝ] (ι → ℝ) :=
  ContinuousLinearMap.pi fun i => if i ∈ S then ContinuousLinearMap.proj i else 0

omit [Fintype ι] in
theorem maskCLM_apply (S : Finset ι) (v : ι → ℝ) : maskCLM S v = mask S v := by
  funext i
  simp only [maskCLM, ContinuousLinearMap.pi_apply, mask]
  split_ifs <;> simp

/-- The couplings in `S` taken from `y`, the others held at `x`. -/
def embed (S : Finset ι) (x y : ι → ℝ) : ι → ℝ := fun i => if i ∈ S then y i else x i

omit [Fintype ι] in
theorem embed_self (S : Finset ι) (x : ι → ℝ) : embed S x x = x := by
  funext i
  simp [embed]

omit [Fintype ι] in
theorem embed_eq (S : Finset ι) (x y : ι → ℝ) : embed S x y = maskCLM S y + (x - maskCLM S x) := by
  funext i
  simp only [embed, maskCLM_apply, mask, Pi.add_apply, Pi.sub_apply]
  split_ifs <;> ring

/-- **THE MASKED STEP IS THE GRADIENT OF THE RESTRICTED OBJECTIVE.** If `F` has derivative `F'` at `x`, the objective
with the couplings outside `S` held at `x` as parameters, `y ↦ F(embed S x y)`, has derivative `F' ∘ P_S` at `x`. -/
theorem restricted_hasFDerivAt {F : (ι → ℝ) → ℝ} {F' : (ι → ℝ) →L[ℝ] ℝ} {x : ι → ℝ} (S : Finset ι)
    (hF : HasFDerivAt F F' x) : HasFDerivAt (fun y => F (embed S x y)) (F'.comp (maskCLM S)) x := by
  have he : HasFDerivAt (fun y => embed S x y) (maskCLM S) x := by
    have h := ((maskCLM S).hasFDerivAt (x := x)).add_const (x - maskCLM S x)
    convert h using 1
    funext y
    exact embed_eq S x y
  have hF' : HasFDerivAt F F' (embed S x x) := by
    rw [embed_self]
    exact hF
  exact hF'.comp x he

omit [Fintype ι] in
theorem mask_single (S : Finset ι) (i : ι) :
    mask S (Pi.single i (1 : ℝ)) = if i ∈ S then Pi.single i 1 else 0 := by
  funext j
  unfold mask
  by_cases hj : j = i
  · subst hj
    by_cases h : j ∈ S <;> simp [h]
  · have h0 : (Pi.single i (1 : ℝ) : ι → ℝ) j = 0 := Pi.single_eq_of_ne hj _
    split_ifs <;> simp [h0]

omit [Fintype ι] in
/-- The restricted objective's partial derivative in coordinate `i` is `(P_S g)_i`, with `g_j = F'(e_j)` the partial
derivatives of `F`: the masked step is its gradient, in coordinates. -/
theorem restricted_partial (F' : (ι → ℝ) →L[ℝ] ℝ) (S : Finset ι) (i : ι) :
    (F'.comp (maskCLM S)) (Pi.single i 1) = mask S (fun j => F' (Pi.single j 1)) i := by
  rw [ContinuousLinearMap.comp_apply, maskCLM_apply, mask_single]
  by_cases hi : i ∈ S
  · rw [if_pos hi, mask_of_mem hi]
  · rw [if_neg hi, mask_of_not_mem hi, map_zero]

/-- A linear functional on `ι → ℝ` in coordinates: `F' v = Σ_j v_j F'(e_j)`. -/
theorem clm_apply_eq_sum (F' : (ι → ℝ) →L[ℝ] ℝ) (v : ι → ℝ) : F' v = ∑ j, v j * F' (Pi.single j 1) := by
  conv_lhs => rw [← Finset.univ_sum_single v]
  rw [map_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  have h : Pi.single j (v j) = v j • Pi.single j (1 : ℝ) := by
    funext k
    by_cases hk : k = j
    · subst hk
      simp
    · simp [Pi.single_eq_of_ne hk]
  rw [h, map_smul, smul_eq_mul]

/-- **THE SLOPE ALONG THE MASKED STEP.** With `g_j = F'(e_j)`, `F'(P_S g) = Σ_{j∈S} g_j² ≥ 0`. -/
theorem masked_step_slope (F' : (ι → ℝ) →L[ℝ] ℝ) (S : Finset ι) :
    F' (mask S (fun j => F' (Pi.single j 1))) = ∑ j ∈ S, F' (Pi.single j 1) ^ 2 := by
  rw [clm_apply_eq_sum, sum_mask_mul]
  exact Finset.sum_congr rfl (fun j _ => (sq _).symm)

/-! ## (b) Ascent for a small masked step -/

/-- **THE MASKED ASCENT STEP.** If `F(x + v) ≥ F(x) + ⟨g, v⟩ − (L/2)‖v‖²` for every `v` supported on `S`, then
`F(x + η P_S g) ≥ F(x) + η (1 − ηL/2) Σ_{i∈S} g_i²` for every real `η`. -/
theorem masked_ascent {F : (ι → ℝ) → ℝ} {x g : ι → ℝ} {S : Finset ι} {L : ℝ}
    (hsmooth : ∀ v : ι → ℝ, (∀ i, i ∉ S → v i = 0) →
      F x + ∑ i, g i * v i - L / 2 * ∑ i, v i ^ 2 ≤ F (x + v)) (η : ℝ) :
    F x + η * (1 - η * L / 2) * ∑ i ∈ S, g i ^ 2 ≤ F (x + η • mask S g) := by
  have hsupp : ∀ i, i ∉ S → (η • mask S g) i = 0 := by
    intro i hi
    simp [mask_of_not_mem hi]
  have h := hsmooth (η • mask S g) hsupp
  have h1 : ∑ i, g i * (η • mask S g) i = η * ∑ i ∈ S, g i ^ 2 := by
    have e : ∀ i, g i * (η • mask S g) i = η * (g i * mask S g i) := fun i => by
      simp only [Pi.smul_apply, smul_eq_mul]; ring
    simp only [e]
    rw [← Finset.mul_sum, inner_mask]
  have h2 : ∑ i, (η • mask S g) i ^ 2 = η ^ 2 * ∑ i ∈ S, g i ^ 2 := by
    have e : ∀ i, (η • mask S g) i ^ 2 = η ^ 2 * mask S g i ^ 2 := fun i => by
      simp only [Pi.smul_apply, smul_eq_mul]; ring
    simp only [e]
    rw [← Finset.mul_sum, sum_sq_mask]
  rw [h1, h2] at h
  have e : F x + η * (1 - η * L / 2) * ∑ i ∈ S, g i ^ 2
      = F x + η * ∑ i ∈ S, g i ^ 2 - L / 2 * (η ^ 2 * ∑ i ∈ S, g i ^ 2) := by ring
  rw [e]
  exact h

/-- For `0 ≤ η` and `ηL ≤ 2` the masked step does not lower `F`. -/
theorem masked_ascent_nonneg {F : (ι → ℝ) → ℝ} {x g : ι → ℝ} {S : Finset ι} {L η : ℝ}
    (hsmooth : ∀ v : ι → ℝ, (∀ i, i ∉ S → v i = 0) →
      F x + ∑ i, g i * v i - L / 2 * ∑ i, v i ^ 2 ≤ F (x + v)) (hη : 0 ≤ η) (hηL : η * L ≤ 2) :
    F x ≤ F (x + η • mask S g) := by
  have h := masked_ascent hsmooth η
  have hs : 0 ≤ ∑ i ∈ S, g i ^ 2 := Finset.sum_nonneg (fun i _ => sq_nonneg _)
  have hc : 0 ≤ η * (1 - η * L / 2) := mul_nonneg hη (by linarith)
  have := mul_nonneg hc hs
  linarith

/-- For `0 < η`, `ηL < 2` and `g` not zero on `S` the masked step raises `F` strictly. -/
theorem masked_ascent_strict {F : (ι → ℝ) → ℝ} {x g : ι → ℝ} {S : Finset ι} {L η : ℝ}
    (hsmooth : ∀ v : ι → ℝ, (∀ i, i ∉ S → v i = 0) →
      F x + ∑ i, g i * v i - L / 2 * ∑ i, v i ^ 2 ≤ F (x + v)) (hη : 0 < η) (hηL : η * L < 2)
    (hg : ∃ i ∈ S, g i ≠ 0) : F x < F (x + η • mask S g) := by
  have h := masked_ascent hsmooth η
  obtain ⟨i, hi, hgi⟩ := hg
  have hs : 0 < ∑ i ∈ S, g i ^ 2 := by
    have hpos : 0 < g i ^ 2 := lt_of_le_of_ne (sq_nonneg _) (Ne.symm (pow_ne_zero 2 hgi))
    exact lt_of_lt_of_le hpos
      (Finset.single_le_sum (f := fun j => g j ^ 2) (fun j _ => sq_nonneg _) hi)
  have hc : 0 < η * (1 - η * L / 2) := mul_pos hη (by linarith)
  have := mul_pos hc hs
  linarith

end Elementary

/-! ## (c) FiniteNudge under the mask -/

section Nudge

variable {ι : Type*} [Fintype ι] [Nonempty ι] {B : Type*} [Fintype B] [DecidableEq B]

/-- **THE MASKED WRITE IS THE EXACT SLOPE IN THE MASKED BONDS.** Along any path that moves only the bonds in `S`
(velocities `P_S K'`), `dC_n/dt = Σ_{b∈S} K'_b write_b`, at any size of nudge. -/
theorem masked_path_hasDerivAt (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (S : Finset B)
    (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (mask S K' b) t) :
    HasDerivAt (fun s => nudgeCapital β a R n r (K s)) (∑ b ∈ S, K' b * write β a R n r (K t) b) t := by
  have h := nudgeCapital_path_hasDerivAt β hβ a R n r K (mask S K') t hK
  rwa [sum_mask_mul] at h

/-- `Σ_b η (P_S w)_b w_b = η Σ_{b∈S} w_b²`. -/
theorem sum_eta_mask_mul (S : Finset B) (η : ℝ) (w : B → ℝ) :
    ∑ b, η * mask S w b * w b = η * ∑ b ∈ S, w b ^ 2 := by
  calc ∑ b, η * mask S w b * w b = η * ∑ b, mask S w b * w b := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl (fun b _ => by ring)
    _ = η * ∑ b ∈ S, w b ^ 2 := by
        rw [sum_mask_mul]
        congr 1
        exact Finset.sum_congr rfl (fun b _ => (sq (w b)).symm)

/-- **THE MASKED FINITE-NUDGE ASCENT.** If every bond in `S` moves at `η` times its write and the others are held,
the capital rises at `η Σ_{b∈S} write_b²`. No smallness of the nudge is assumed. -/
theorem masked_nudge_ascent (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r η : ℝ) (S : Finset B)
    (K : ℝ → B → ℝ) (t : ℝ)
    (hK : ∀ b, HasDerivAt (fun s => K s b) (η * mask S (write β a R n r (K t)) b) t) :
    HasDerivAt (fun s => nudgeCapital β a R n r (K s)) (η * ∑ b ∈ S, write β a R n r (K t) b ^ 2) t := by
  have h := nudgeCapital_path_hasDerivAt β hβ a R n r K _ t hK
  rwa [sum_eta_mask_mul] at h

/-- The masked ascent with a gain of its own on each bond: `K'_b = g_b (P_S write)_b` gives `Σ_{b∈S} g_b write_b²`. -/
theorem masked_nudge_ascent_gains (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (g : B → ℝ)
    (S : Finset B) (K : ℝ → B → ℝ) (t : ℝ)
    (hK : ∀ b, HasDerivAt (fun s => K s b) (g b * mask S (write β a R n r (K t)) b) t) :
    HasDerivAt (fun s => nudgeCapital β a R n r (K s)) (∑ b ∈ S, g b * write β a R n r (K t) b ^ 2) t := by
  have h := nudgeCapital_path_hasDerivAt β hβ a R n r K _ t hK
  convert h using 1
  rw [← sum_mask_mul]
  exact Finset.sum_congr rfl (fun b _ => by unfold mask; split_ifs <;> ring)

omit [Fintype B] [DecidableEq B] in
/-- The masked rate is never negative for `η ≥ 0`. -/
theorem masked_rate_nonneg {η : ℝ} (hη : 0 ≤ η) (S : Finset B) (w : B → ℝ) : 0 ≤ η * ∑ b ∈ S, w b ^ 2 :=
  mul_nonneg hη (Finset.sum_nonneg (fun _ _ => sq_nonneg _))

/-- For `η > 0` the masked rate is zero exactly when the write vanishes on `S`. -/
theorem masked_rate_eq_zero_iff {η : ℝ} (hη : 0 < η) (S : Finset B) (w : B → ℝ) :
    η * ∑ b ∈ S, w b ^ 2 = 0 ↔ ∀ b ∈ S, w b = 0 := by
  rw [mul_eq_zero, or_iff_right hη.ne', ← inner_mask]
  exact inner_mask_eq_zero_iff S w

/-- The full rate is the masked rate plus the part the mask gives up, `η Σ_{b∉S} write_b²`. -/
theorem full_rate_split (η : ℝ) (S : Finset B) (w : B → ℝ) :
    η * ∑ b, w b ^ 2 = η * ∑ b ∈ S, w b ^ 2 + η * ∑ b ∈ Sᶜ, w b ^ 2 := by
  rw [← mul_add, Finset.sum_add_sum_compl]

/-- **AT THE SAME RATE CONSTANT THE MASKED WRITE CLIMBS NO FASTER.** `η Σ_{b∈S} w_b² ≤ η Σ_b w_b²` for `η ≥ 0`. -/
theorem masked_rate_le_full {η : ℝ} (hη : 0 ≤ η) (S : Finset B) (w : B → ℝ) :
    η * ∑ b ∈ S, w b ^ 2 ≤ η * ∑ b, w b ^ 2 := by
  rw [full_rate_split η S w]
  have : 0 ≤ η * ∑ b ∈ Sᶜ, w b ^ 2 := mul_nonneg hη (Finset.sum_nonneg (fun _ _ => sq_nonneg _))
  linarith

/-- **ONE FUNCTION, MASKED.** If every bond in `S` moves at `η` times the one write and the others are held, the one
capital rises at `η Σ_{b∈S} oneWrite_b²`. -/
theorem masked_one_ascent (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r μ η : ℝ) (S : Finset B)
    (K : ℝ → B → ℝ) (t : ℝ)
    (hK : ∀ b, HasDerivAt (fun s => K s b) (η * mask S (oneWrite β a R n r μ (K t)) b) t) :
    HasDerivAt (fun s => oneCapital β a R n r μ (K s)) (η * ∑ b ∈ S, oneWrite β a R n r μ (K t) b ^ 2) t := by
  have h := oneCapital_path_hasDerivAt β hβ a R n r μ K _ t hK
  rwa [sum_eta_mask_mul] at h

omit [Nonempty ι] in
/-- On `S` the masked write is the canon's centred contrast of the exact settled averages, less the decay; off `S` it
is zero. -/
theorem masked_write_eq_centeredEPContrast (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (K : B → ℝ)
    (S : Finset B) (b : B) :
    mask S (write β a R n r K) b
      = if b ∈ S then centeredEPContrast n (fun b => gibbsMeanOf β (util a R K n) (a b))
          (fun b => gibbsMeanOf β (util a R K (-n)) (a b)) b - K b / r else 0 := by
  unfold mask
  rw [write_eq_centeredEPContrast]

/-- As the nudge vanishes the masked write tends to the masked covariance rule. -/
theorem masked_write_tendsto (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (r : ℝ) (K : B → ℝ) (S : Finset B) (b : B) :
    Filter.Tendsto (fun n => mask S (write β a R n r K) b) (𝓝[≠] (0 : ℝ))
      (𝓝 (mask S (fun b => β * gibbsCov β (util a R K 0) (a b) R - K b / r) b)) := by
  by_cases hb : b ∈ S
  · simp only [mask_of_mem hb]
    exact write_tendsto β a R r K b
  · simp only [mask_of_not_mem hb]
    exact tendsto_const_nhds

/-- The masked limit write climbs the limit capital `⟨R⟩ − cost` at `η Σ_{b∈S} (β Cov(a_b, R) − K_b/r)²`. -/
theorem masked_reward_ascent (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (r η : ℝ) (S : Finset B) (K : ℝ → B → ℝ) (t : ℝ)
    (hK : ∀ b, HasDerivAt (fun s => K s b)
      (η * mask S (fun b => β * gibbsCov β (util a R (K t) 0) (a b) R - K t b / r) b) t) :
    HasDerivAt (fun s => rewardCapital β a R r (K s))
      (η * ∑ b ∈ S, (β * gibbsCov β (util a R (K t) 0) (a b) R - K t b / r) ^ 2) t := by
  have h := rewardCapital_path_hasDerivAt β a R r K _ t hK
  rwa [sum_eta_mask_mul] at h

/-- The entropy ledger of a masked write: along a path moving only the bonds in `S`,
`dS/dt = −β² Σ_{b∈S} K'_b Cov(u, a_b)`. -/
theorem masked_entropy_bonds (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (lam : ℝ) (S : Finset B)
    (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (mask S K' b) t) :
    HasDerivAt (fun s => gibbsEntropy (util a R (K s) lam) β)
      (-(β ^ 2 * ∑ b ∈ S, K' b * gibbsCov β (util a R (K t) lam) (util a R (K t) lam) (a b))) t := by
  have h := entropy_bonds_hasDerivAt β a R lam K (mask S K') t hK
  rwa [sum_mask_mul] at h

/-- The utility carried by the masked bonds: `u_S = Σ_{b∈S} K_b a_b`. -/
noncomputable def maskedUtil (S : Finset B) (a : B → ι → ℝ) (K : B → ℝ) (i : ι) : ℝ := ∑ b ∈ S, K b * a b i

/-- **MASKED GROWTH: THE ENTROPY RATE IS A COVARIANCE, NOT A VARIANCE.** With the world silent, growing only the bonds
in `S` in proportion (`K'_b = c K_b` on `S`, `0` off it) changes the entropy at `−c β² Cov(u, u_S)`. -/
theorem masked_scaling_hasDerivAt (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (c : ℝ) (S : Finset B)
    (K : ℝ → B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (c * mask S (K t) b) t) :
    HasDerivAt (fun s => gibbsEntropy (util a R (K s) 0) β)
      (-(c * β ^ 2 * gibbsCov β (util a R (K t) 0) (util a R (K t) 0) (maskedUtil S a (K t)))) t := by
  have h := entropy_path_hasDerivAt β (fun s => util a R (K s) 0) (fun i => ∑ b, c * mask S (K t) b * a b i) t
    (util_path_hasDerivAt a R 0 K (fun b => c * mask S (K t) b) t hK)
  have hu' : (fun i => ∑ b, c * mask S (K t) b * a b i) = fun i => c * maskedUtil S a (K t) i := by
    funext i
    have e : (∑ b, c * mask S (K t) b * a b i) = c * ∑ b, mask S (K t) b * a b i := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl (fun b _ => by ring)
    rw [e, sum_mask_mul]
    rfl
  convert h using 1
  simp only [heatOut]
  rw [hu', gibbsCov_const_mul]
  ring

omit [Nonempty ι] [DecidableEq B] in
/-- **THE SIGN REVERSES.** If the off-mask utility is `−2 u_S` (so `u = −u_S`), the masked-growth entropy rate is
`+c β² Var(u)`: never negative for `c ≥ 0`, against FiniteNudge's `entropy_scaling_nonpos`. -/
theorem masked_scaling_reversed (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (c : ℝ) (S : Finset B) (K : B → ℝ)
    (hopp : ∀ i, util a R K 0 i = -maskedUtil S a K i) :
    -(c * β ^ 2 * gibbsCov β (util a R K 0) (util a R K 0) (maskedUtil S a K))
      = c * β ^ 2 * gibbsVar (util a R K 0) β := by
  have hm : maskedUtil S a K = fun i => (-1) * util a R K 0 i := by
    funext i
    rw [hopp i]
    ring
  rw [hm, gibbsCov_const_mul, gibbsCov_self]
  ring

/-- On two states, a utility that takes two different values has positive Gibbs variance at every `β`. -/
theorem gibbsVar_two_pos (u : Fin 2 → ℝ) (β : ℝ) (h : u 0 ≠ u 1) : 0 < gibbsVar u β := by
  unfold gibbsVar gibbsMean2 gibbsMean gibbsZ
  simp only [Fin.sum_univ_two]
  have hx0 : 0 < Real.exp (β * u 0) := Real.exp_pos _
  have hy0 : 0 < Real.exp (β * u 1) := Real.exp_pos _
  have hxy : 0 < Real.exp (β * u 0) + Real.exp (β * u 1) := by linarith
  have e : (u 0 ^ 2 * Real.exp (β * u 0) + u 1 ^ 2 * Real.exp (β * u 1))
        / (Real.exp (β * u 0) + Real.exp (β * u 1))
      - ((u 0 * Real.exp (β * u 0) + u 1 * Real.exp (β * u 1))
        / (Real.exp (β * u 0) + Real.exp (β * u 1))) ^ 2
      = Real.exp (β * u 0) * Real.exp (β * u 1) * (u 0 - u 1) ^ 2
        / (Real.exp (β * u 0) + Real.exp (β * u 1)) ^ 2 := by
    field_simp
    ring
  rw [e]
  have hd : 0 < (u 0 - u 1) ^ 2 := lt_of_le_of_ne (sq_nonneg _) (Ne.symm (pow_ne_zero 2 (sub_ne_zero.mpr h)))
  positivity

/-- The example's agreements: both bonds agree `+1` on state 0 and `−1` on state 1. -/
def exAgree : Fin 2 → Fin 2 → ℝ := fun _ => ![1, -1]

/-- The example's strengths: `1` on the masked bond, `−2` on the other. -/
def exK : Fin 2 → ℝ := ![1, -2]

/-- **MASKED GROWTH CAN RAISE THE ENTROPY.** Two states, two bonds with agreements `(1, −1)`, strengths `(1, −2)`, the
mask the first bond, the world silent: growing the masked bond in proportion (`c > 0`) raises the entropy, at a
strictly positive rate, at every `β ≠ 0` and every reward. -/
theorem masked_scaling_raises_entropy (β c : ℝ) (hβ : β ≠ 0) (hc : 0 < c) (R : Fin 2 → ℝ) :
    0 < -(c * β ^ 2 * gibbsCov β (util exAgree R exK 0) (util exAgree R exK 0)
      (maskedUtil ({0} : Finset (Fin 2)) exAgree exK)) := by
  have hopp : ∀ i, util exAgree R exK 0 i = -maskedUtil ({0} : Finset (Fin 2)) exAgree exK i := by
    intro i
    fin_cases i <;> simp [util, maskedUtil, exAgree, exK, Fin.sum_univ_two] <;> norm_num
  rw [masked_scaling_reversed β exAgree R c {0} exK hopp]
  have hu : util exAgree R exK 0 0 ≠ util exAgree R exK 0 1 := by
    simp [util, exAgree, exK, Fin.sum_univ_two]
    norm_num
  have hv := gibbsVar_two_pos (util exAgree R exK 0) β hu
  have hb : 0 < β ^ 2 := lt_of_le_of_ne (sq_nonneg β) (Ne.symm (pow_ne_zero 2 hβ))
  positivity

end Nudge

/-! ## Bounded theorem-graph surface -/

def node_inner_mask : NodeMeta :=
  { decl := ``inner_mask, rung := 0, kind := .proven, root := .mathematics,
    title := "The masked step's inner product with the gradient: <g, P_S g> = sum over S of g_i^2",
    paper := "MaskedWrite.lean" }

def node_inner_mask_eq_zero_iff : NodeMeta :=
  { decl := ``inner_mask_eq_zero_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "<g, P_S g> = 0 exactly when g vanishes on S",
    paper := "MaskedWrite.lean" }

def node_restricted_hasFDerivAt : NodeMeta :=
  { decl := ``restricted_hasFDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MASKED STEP IS THE RESTRICTED GRADIENT: with the couplings outside S held as parameters the objective has derivative F' o P_S",
    paper := "MaskedWrite.lean" }

def node_restricted_partial : NodeMeta :=
  { decl := ``restricted_partial, rung := 0, kind := .proven, root := .mathematics,
    title := "The restricted objective's partial derivatives are the masked gradient (P_S g)_i",
    paper := "MaskedWrite.lean" }

def node_masked_step_slope : NodeMeta :=
  { decl := ``masked_step_slope, rung := 0, kind := .proven, root := .mathematics,
    title := "The first-order change of F along the masked step is the sum over S of the squared partial derivatives",
    paper := "MaskedWrite.lean" }

def node_masked_ascent : NodeMeta :=
  { decl := ``masked_ascent, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MASKED ASCENT STEP: under a quadratic lower bound with constant L along S, F(x + eta P_S g) >= F(x) + eta (1 - eta L/2) sum over S of g_i^2",
    paper := "MaskedWrite.lean",
    imports := ["the smoothness inequality with constant L along the masked directions (hypothesis)"] }

def node_masked_ascent_strict : NodeMeta :=
  { decl := ``masked_ascent_strict, rung := 0, kind := .proven, root := .mathematics,
    title := "For 0 < eta, eta L < 2 and g not zero on S a masked step raises F strictly",
    paper := "MaskedWrite.lean",
    imports := ["the smoothness inequality with constant L along the masked directions (hypothesis)"] }

def node_masked_path_hasDerivAt : NodeMeta :=
  { decl := ``masked_path_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MASKED WRITE IS THE EXACT SLOPE IN THE MASKED BONDS: along any path moving only the bonds in S, dC_n/dt = sum over S of K'_b write_b, at any nudge",
    paper := "MaskedWrite.lean; FiniteNudge.lean (nudgeCapital_path_hasDerivAt); v15/DESIGN.md 11.233, 11.241" }

def node_masked_nudge_ascent : NodeMeta :=
  { decl := ``masked_nudge_ascent, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MASKED FINITE-NUDGE ASCENT: if the bonds in S follow eta times the write and the rest are held, C_n rises at eta sum over S of write_b^2",
    paper := "MaskedWrite.lean; FiniteNudge.lean (finite_nudge_ascent); v15/DESIGN.md 11.233" }

def node_masked_rate_eq_zero_iff : NodeMeta :=
  { decl := ``masked_rate_eq_zero_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The masked ascent rate is zero exactly when the write vanishes on S: the masked flow can rest where the full write does not",
    paper := "MaskedWrite.lean" }

def node_masked_rate_le_full : NodeMeta :=
  { decl := ``masked_rate_le_full, rung := 0, kind := .proven, root := .mathematics,
    title := "At the same rate constant the masked write climbs the capital no faster than the full write; the difference is eta times the sum off S of write_b^2",
    paper := "MaskedWrite.lean" }

def node_masked_one_ascent : NodeMeta :=
  { decl := ``masked_one_ascent, rung := 0, kind := .proven, root := .mathematics,
    title := "ONE FUNCTION, MASKED: the one capital rises at eta sum over S of oneWrite_b^2 under the masked one write",
    paper := "MaskedWrite.lean; FiniteNudge.lean (one_ascent)" }

def node_masked_write_tendsto : NodeMeta :=
  { decl := ``masked_write_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "As the nudge vanishes the masked write tends to the masked covariance rule",
    paper := "MaskedWrite.lean; FiniteNudge.lean (write_tendsto)" }

def node_masked_reward_ascent : NodeMeta :=
  { decl := ``masked_reward_ascent, rung := 0, kind := .proven, root := .mathematics,
    title := "The masked limit write climbs the limit capital <R> - cost at eta sum over S of (beta Cov(a_b, R) - K_b/r)^2",
    paper := "MaskedWrite.lean; FiniteNudge.lean (rewardCapital_path_hasDerivAt)" }

def node_masked_entropy_bonds : NodeMeta :=
  { decl := ``masked_entropy_bonds, rung := 0, kind := .proven, root := .mathematics,
    title := "The entropy ledger of a masked write: dS/dt = -beta^2 sum over S of K'_b Cov(u, a_b)",
    paper := "MaskedWrite.lean; FiniteNudge.lean (entropy_bonds_hasDerivAt)" }

def node_masked_scaling_hasDerivAt : NodeMeta :=
  { decl := ``masked_scaling_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "Growing only the masked bonds in proportion changes the entropy at -c beta^2 Cov(u, u_S), not -c beta^2 Var(u)",
    paper := "MaskedWrite.lean; FiniteNudge.lean (entropy_scaling_hasDerivAt)" }

def node_masked_scaling_raises_entropy : NodeMeta :=
  { decl := ``masked_scaling_raises_entropy, rung := 0, kind := .proven, root := .mathematics,
    title := "MASKED GROWTH CAN RAISE THE ENTROPY: on two states and two bonds the masked proportional growth has a strictly positive entropy rate; FiniteNudge's entropy_scaling_nonpos does not carry over to the masked write",
    paper := "MaskedWrite.lean; FiniteNudge.lean (entropy_scaling_nonpos)" }

end Foundation.Rung0.MaskedWrite
