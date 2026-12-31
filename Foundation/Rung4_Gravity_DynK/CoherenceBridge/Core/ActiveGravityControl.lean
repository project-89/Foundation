/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.ActiveGravityControl`
- Milestone: `CB-009` (Active cooling anti-bowl, Carnot monopole & pacing)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/ActiveGravityControl.lean`, sha256 `54db2ac043514cbface16b256673d36ed7c56f636caed032518667e18138587f`)
- Declarations: `20` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-009 Formal Companion: Monotone SU(2) Living Stiffness Ordering Under Alignment
Enhancement, Conditional Clausius/Carnot Excess-Work & Monopole Bridge, Exact
Finite-Space Jeffreys/Symmetric-KL Drive-Response Identity, Cauchy-Schwarz L1-vs-L2
Pacing Leverage, and Odd Dipole Antisymmetry + Strict-Concavity Monopole Deficit.

Compiled against pinned Foundation (`wt-foundation-rung31`, commit
`cd8487526ee0ac60e77533ac01219138a964fdd0`) with `-DwarningAsError=true`.

Scope disclosure: every theorem below states the exact hypotheses it consumes.
  - Section 1 proves monotone stiffness ordering of the settled single-bond SU(2)
    CLR fixed point directly from `R_SU2_div_id_strictAntiOn`.
  - Section 2 proves the Clausius/Carnot excess-work inequality conditional on
    genuine heat and temperature hypotheses, and the closed-system monopole excess
    conditional on an explicit linear monopole bridge.
  - Section 3 proves the exact fixed-K equilibrium Jeffreys / symmetric KL identity
    `θ * (E_x[S] - E_0[S]) = D_KL(p_x ‖ p_0) + D_KL(p_0 ‖ p_x) ≥ 0`, establishing
    why `drive_response_proxy` measures equilibrium distribution shift rather than
    continuing non-equilibrium entropy production.
  - Section 4 proves Cauchy-Schwarz L1-vs-L2 impulse leverage for finite control
    schedules without claiming deflection amplification absent a linear response law.
  - Section 5 proves linear odd dipole antisymmetry, strict-concavity positivity of
    symmetric stiffness deficits, and quadratic scaling under an explicit uniform
    curvature bound.
-/
import Mathlib
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.ActiveGravityControl

open Real Finset
open Foundation.Bessel Foundation.Rung0 Foundation.Rung0.CliffordMotherPrimitive

/-! ## 1. Monotone `SU(2)` Living Stiffness Ordering (`r = 6`) -/

/-- Alignment-coupled 3D cubic (`r = 6`) `SU(2)` CliffordCLR bond drift:
`su2CubicDrift η c K = η * (c * R_SU2 K - K / 3)`. -/
noncomputable def su2CubicDrift (η c K : ℝ) : ℝ :=
  η * (c * R_SU2 K - K / 3)

/-- **Positive Stiffening Drift Under Alignment Increase:** if `K₀ > 0` is an equilibrium
at alignment `c₀` and local alignment increases to `c₁ > c₀`, then `su2CubicDrift η c₁ K₀ > 0`. -/
theorem su2CubicDrift_pos_of_gt_eq {η c₀ c₁ K₀ : ℝ}
    (hη : 0 < η) (hK₀ : 0 < K₀) (heq : su2CubicDrift η c₀ K₀ = 0) (hc : c₀ < c₁) :
    0 < su2CubicDrift η c₁ K₀ := by
  unfold su2CubicDrift at heq ⊢
  have hzero : c₀ * R_SU2 K₀ - K₀ / 3 = 0 := (mul_eq_zero.mp heq).resolve_left hη.ne'
  have hRpos : 0 < R_SU2 K₀ := R_SU2_pos hK₀
  have hgt : c₀ * R_SU2 K₀ < c₁ * R_SU2 K₀ := mul_lt_mul_of_pos_right hc hRpos
  have hsub : 0 < c₁ * R_SU2 K₀ - K₀ / 3 := by linarith
  exact mul_pos hη hsub

/-- **Strict Monotonicity of the Settled `SU(2)` Living Equilibrium Stiffness:**
if `0 < c₁ < c₂` and `K₁, K₂ > 0` solve `su2CubicDrift η cᵢ Kᵢ = 0`, then `K₁ < K₂`. -/
theorem su2CubicEq_strictMono {η c₁ c₂ K₁ K₂ : ℝ}
    (hη : 0 < η) (hc₁ : 0 < c₁) (hc : c₁ < c₂)
    (hK₁ : 0 < K₁) (hK₂ : 0 < K₂)
    (heq₁ : su2CubicDrift η c₁ K₁ = 0) (heq₂ : su2CubicDrift η c₂ K₂ = 0) :
    K₁ < K₂ := by
  unfold su2CubicDrift at heq₁ heq₂
  have h1 : c₁ * R_SU2 K₁ = K₁ / 3 := by
    have := (mul_eq_zero.mp heq₁).resolve_left hη.ne'
    linarith
  have h2 : c₂ * R_SU2 K₂ = K₂ / 3 := by
    have := (mul_eq_zero.mp heq₂).resolve_left hη.ne'
    linarith
  have hc₂ : 0 < c₂ := lt_trans hc₁ hc
  have hr1 : R_SU2 K₁ / K₁ = 1 / (3 * c₁) := by
    field_simp [hK₁.ne', hc₁.ne']
    linarith
  have hr2 : R_SU2 K₂ / K₂ = 1 / (3 * c₂) := by
    field_simp [hK₂.ne', hc₂.ne']
    linarith
  have hlt : R_SU2 K₂ / K₂ < R_SU2 K₁ / K₁ := by
    rw [hr1, hr2]
    have h3 : 3 * c₁ < 3 * c₂ := by linarith
    have h3pos : 0 < 3 * c₁ := by linarith
    exact one_div_lt_one_div_of_lt h3pos h3
  by_contra hle
  have hle' : K₂ ≤ K₁ := not_lt.mp hle
  rcases eq_or_lt_of_le hle' with rfl | hK2lt
  · exact lt_irrefl _ hlt
  · have hanti : R_SU2 K₁ / K₁ < R_SU2 K₂ / K₂ :=
      R_SU2_div_id_strictAntiOn hK₂ hK₁ hK2lt
    exact lt_asymm hlt hanti

/-- **Anti-Bowl Stiffening Sign (`K_eq - K_cool < 0`):** whenever local cooling raises
alignment above equilibrium (`2/3 < c_eq < c_cool`), the settled equilibrium satisfies
`K_eq - K_cool < 0` (stiffness hill / anti-bowl). -/
theorem su2CubicEq_antiBowl_of_cooling {η c_eq c_cool K_eq K_cool : ℝ}
    (hη : 0 < η) (hceq : 2 / 3 < c_eq) (hcool : c_eq < c_cool)
    (hKeq : 0 < K_eq) (hKcool : 0 < K_cool)
    (heq : su2CubicDrift η c_eq K_eq = 0) (hcool_eq : su2CubicDrift η c_cool K_cool = 0) :
    K_eq - K_cool < 0 := by
  have hcpos : 0 < c_eq := by linarith
  have hlt := su2CubicEq_strictMono hη hcpos hcool hKeq hKcool heq hcool_eq
  linarith

/-- **Complete Order Equivalence Between Alignment and Settled Stiffness:**
for positive equilibria `K₁, K₂ > 0` with `c₁, c₂ > 0`, `K₁ < K₂ ↔ c₁ < c₂`. -/
theorem su2CubicEq_order_iff {η c₁ c₂ K₁ K₂ : ℝ}
    (hη : 0 < η) (hc₁ : 0 < c₁) (hc₂ : 0 < c₂)
    (hK₁ : 0 < K₁) (hK₂ : 0 < K₂)
    (heq₁ : su2CubicDrift η c₁ K₁ = 0) (heq₂ : su2CubicDrift η c₂ K₂ = 0) :
    K₁ < K₂ ↔ c₁ < c₂ := by
  constructor
  · intro hKlt
    by_contra hge
    have hge' : c₂ ≤ c₁ := not_lt.mp hge
    rcases eq_or_lt_of_le hge' with rfl | hclt
    · have huniq := (su2CubicDrift_existsUnique_iff_aux hη hc₁ hK₁ hK₂ heq₁ heq₂)
      linarith
    · have hrev := su2CubicEq_strictMono hη hc₂ hclt hK₂ hK₁ heq₂ heq₁
      exact lt_asymm hKlt hrev
  · intro hclt
    exact su2CubicEq_strictMono hη hc₁ hclt hK₁ hK₂ heq₁ heq₂
where
  su2CubicDrift_existsUnique_iff_aux {η c K₁ K₂ : ℝ}
      (hη : 0 < η) (hc : 0 < c) (hK₁ : 0 < K₁) (hK₂ : 0 < K₂)
      (heq₁ : su2CubicDrift η c K₁ = 0) (heq₂ : su2CubicDrift η c K₂ = 0) : K₁ = K₂ := by
    unfold su2CubicDrift at heq₁ heq₂
    have h1 : c * R_SU2 K₁ = K₁ / 3 := by
      have := (mul_eq_zero.mp heq₁).resolve_left hη.ne'; linarith
    have h2 : c * R_SU2 K₂ = K₂ / 3 := by
      have := (mul_eq_zero.mp heq₂).resolve_left hη.ne'; linarith
    have hr1 : R_SU2 K₁ / K₁ = 1 / (3 * c) := by field_simp [hK₁.ne', hc.ne']; linarith
    have hr2 : R_SU2 K₂ / K₂ = 1 / (3 * c) := by field_simp [hK₂.ne', hc.ne']; linarith
    rcases lt_trichotomy K₁ K₂ with hlt | heq | hgt
    · exact absurd (hr1.trans hr2.symm) (ne_of_gt (R_SU2_div_id_strictAntiOn hK₁ hK₂ hlt))
    · exact heq
    · exact absurd (hr1.trans hr2.symm) (ne_of_lt (R_SU2_div_id_strictAntiOn hK₂ hK₁ hgt))

/-! ## 2. Conditional Clausius / Carnot Heat-Pump Lower Bound & Monopole Bridge -/

/-- **Clausius / Carnot Heat-Pump Work Lower Bound:** conditional on genuine heat flows
`Q_c > 0`, `Q_h` between reservoirs `0 < T_c < T_h` satisfying `Q_h / T_h ≥ Q_c / T_c`,
the rejected heat satisfies `Q_h ≥ (T_h / T_c) * Q_c` and excess work satisfies
`Q_h - Q_c ≥ (T_h / T_c - 1) * Q_c > 0`. -/
theorem carnot_work_lower_bound {T_c T_h Q_c Q_h : ℝ}
    (hTc : 0 < T_c) (hT : T_c < T_h) (hQc : 0 < Q_c)
    (hclausius : Q_c / T_c ≤ Q_h / T_h) :
    (T_h / T_c) * Q_c ≤ Q_h ∧
    (T_h / T_c - 1) * Q_c ≤ Q_h - Q_c ∧
    0 < (T_h / T_c - 1) * Q_c := by
  have hTh : 0 < T_h := lt_trans hTc hT
  have hQh : (T_h / T_c) * Q_c ≤ Q_h := by
    have hmul := mul_le_mul_of_nonneg_right hclausius hTh.le
    have hL : (Q_c / T_c) * T_h = (T_h / T_c) * Q_c := by ring
    have hR : (Q_h / T_h) * T_h = Q_h := div_mul_cancel₀ Q_h hTh.ne'
    linarith
  have hratio : 1 < T_h / T_c := (one_lt_div hTc).mpr hT
  refine ⟨hQh, by linarith, mul_pos (by linarith) hQc⟩

/-- **Conditional Linear-Bridge Closed-System Monopole Excess:** given an additive linear
monopole response `M_tot = M_sky + α * (Q_h - Q_c)` (`α > 0`) under the Clausius/Carnot
hypotheses above, the closed-system monopole strictly exceeds the unshielded monopole
`M_sky` by at least `α * (T_h / T_c - 1) * Q_c > 0`. -/
theorem carnot_closed_monopole_excess {T_c T_h Q_c Q_h M_sky α : ℝ}
    (hTc : 0 < T_c) (hT : T_c < T_h) (hQc : 0 < Q_c) (hα : 0 < α)
    (hclausius : Q_c / T_c ≤ Q_h / T_h) :
    M_sky + α * ((T_h / T_c - 1) * Q_c) ≤ M_sky + α * (Q_h - Q_c) ∧
    M_sky < M_sky + α * (Q_h - Q_c) := by
  obtain ⟨_, hW, hWpos⟩ := carnot_work_lower_bound hTc hT hQc hclausius
  have h1 : α * ((T_h / T_c - 1) * Q_c) ≤ α * (Q_h - Q_c) :=
    mul_le_mul_of_nonneg_left hW hα.le
  have h2 : 0 < α * ((T_h / T_c - 1) * Q_c) := mul_pos hα hWpos
  exact ⟨by linarith, by linarith⟩

/-- **Balanced Modulation Linear Monopole Conservation:** when `Q_h = Q_c`, the linear
bridge leaves total monopole identically unchanged (`M_sky + α * (Q_h - Q_c) = M_sky`). -/
theorem balanced_monopole_conservation (M_sky α Q : ℝ) :
    M_sky + α * (Q - Q) = M_sky := by ring

/-! ## 3. Exact Fixed-`K` Equilibrium Jeffreys / Symmetric KL Drive-Response Identity -/

/-- Finite-space Kullback-Leibler divergence `∑ i, p i * log (p i / q i)`. -/
noncomputable def klDiv {ι : Type*} [Fintype ι] (p q : ι → ℝ) : ℝ :=
  ∑ i, p i * Real.log (p i / q i)

/-- **Finite-Space Gibbs Inequality:** for strictly positive normalized distributions `p, q`
(`∑ p = ∑ q = 1`), `0 ≤ klDiv p q`. -/
theorem klDiv_nonneg {ι : Type*} [Fintype ι] {p q : ι → ℝ}
    (hp : ∀ i, 0 < p i) (hq : ∀ i, 0 < q i)
    (hsp : ∑ i, p i = 1) (hsq : ∑ i, q i = 1) :
    0 ≤ klDiv p q := by
  have hterm : ∀ i, p i - q i ≤ p i * Real.log (p i / q i) := by
    intro i
    have hpos : 0 < q i / p i := div_pos (hq i) (hp i)
    have hlog := Real.log_le_sub_one_of_pos hpos
    have hmul := mul_le_mul_of_nonneg_left hlog (hp i).le
    have h1 : p i * (q i / p i - 1) = q i - p i := by
      field_simp [(hp i).ne']
    have h2 : Real.log (q i / p i) = -Real.log (p i / q i) := by
      rw [Real.log_div (hq i).ne' (hp i).ne', Real.log_div (hp i).ne' (hq i).ne']
      ring
    rw [h1, h2] at hmul
    linarith
  have hsum : ∑ i, (p i - q i) ≤ ∑ i, p i * Real.log (p i / q i) :=
    Finset.sum_le_sum fun i _ => hterm i
  have hzero : ∑ i, (p i - q i) = 0 := by
    rw [Finset.sum_sub_distrib, hsp, hsq, sub_self]
  unfold klDiv
  linarith

/-- Exponentially tilted finite-space Gibbs probability distribution
`p_θ(i) = w₀(i) * exp(θ * S(i)) / Z(θ)`. -/
noncomputable def tiltedProb {ι : Type*} [Fintype ι] (w₀ S : ι → ℝ) (θ : ℝ) (i : ι) : ℝ :=
  (w₀ i * Real.exp (θ * S i)) / (∑ j, w₀ j * Real.exp (θ * S j))

theorem tiltedProb_pos {ι : Type*} [Fintype ι] [Nonempty ι] {w₀ S : ι → ℝ}
    (hw : ∀ i, 0 < w₀ i) (θ : ℝ) (i : ι) :
    0 < tiltedProb w₀ S θ i := by
  unfold tiltedProb
  have hnum : 0 < w₀ i * Real.exp (θ * S i) := mul_pos (hw i) (Real.exp_pos _)
  have hden : 0 < ∑ j, w₀ j * Real.exp (θ * S j) :=
    Finset.sum_pos (fun j _ => mul_pos (hw j) (Real.exp_pos _)) Finset.univ_nonempty
  exact div_pos hnum hden

theorem tiltedProb_sum {ι : Type*} [Fintype ι] [Nonempty ι] {w₀ S : ι → ℝ}
    (hw : ∀ i, 0 < w₀ i) (θ : ℝ) :
    ∑ i, tiltedProb w₀ S θ i = 1 := by
  unfold tiltedProb
  rw [← Finset.sum_div]
  have hden : (∑ j, w₀ j * Real.exp (θ * S j)) ≠ 0 :=
    (Finset.sum_pos (fun j _ => mul_pos (hw j) (Real.exp_pos _)) Finset.univ_nonempty).ne'
  exact div_self hden

/-- **Exact Equilibrium Jeffreys / Symmetric-KL Identity (Fixed-`K` Boltzmann Tilt):**
for `p_θ(i) ∝ w₀(i) exp(θ S(i))` and `p_0(i) ∝ w₀(i)`, the equilibrium drive-response
contrast equals the exact Jeffreys divergence:
`θ * (∑ i, p_θ(i) S(i) - ∑ i, p_0(i) S(i)) = klDiv p_θ p_0 + klDiv p_0 p_θ`. -/
theorem jeffreys_eq_drive_response {ι : Type*} [Fintype ι] [Nonempty ι] {w₀ S : ι → ℝ}
    (hw : ∀ i, 0 < w₀ i) (θ : ℝ) :
    θ * ((∑ i, tiltedProb w₀ S θ i * S i) - (∑ i, tiltedProb w₀ S 0 i * S i)) =
      klDiv (tiltedProb w₀ S θ) (tiltedProb w₀ S 0) +
      klDiv (tiltedProb w₀ S 0) (tiltedProb w₀ S θ) := by
  set p := tiltedProb w₀ S θ
  set q := tiltedProb w₀ S 0
  set Zθ : ℝ := ∑ j, w₀ j * Real.exp (θ * S j)
  set Z0 : ℝ := ∑ j, w₀ j * Real.exp (0 * S j)
  have hZθ : 0 < Zθ :=
    Finset.sum_pos (fun j _ => mul_pos (hw j) (Real.exp_pos _)) Finset.univ_nonempty
  have hZ0 : 0 < Z0 :=
    Finset.sum_pos (fun j _ => mul_pos (hw j) (Real.exp_pos _)) Finset.univ_nonempty
  have hsp : ∑ i, p i = 1 := tiltedProb_sum hw θ
  have hsq : ∑ i, q i = 1 := tiltedProb_sum hw 0
  have hlog : ∀ i, Real.log (p i / q i) = θ * S i - Real.log (Zθ / Z0) := by
    intro i
    have hdiv : p i / q i = Real.exp (θ * S i) / (Zθ / Z0) := by
      change ((w₀ i * Real.exp (θ * S i)) / Zθ) / ((w₀ i * Real.exp (0 * S i)) / Z0) = _
      have h0 : Real.exp ((0 : ℝ) * S i) = 1 := by simp
      rw [h0, mul_one]
      field_simp [(hw i).ne', hZθ.ne', hZ0.ne']
    rw [hdiv, Real.log_div (Real.exp_pos _).ne' (div_pos hZθ hZ0).ne', Real.log_exp]
  have hlog_rev : ∀ i, Real.log (q i / p i) = -(θ * S i - Real.log (Zθ / Z0)) := by
    intro i
    have hp : 0 < p i := tiltedProb_pos (S := S) hw θ i
    have hq : 0 < q i := tiltedProb_pos (S := S) hw 0 i
    rw [Real.log_div hq.ne' hp.ne', ← neg_sub, ← Real.log_div hp.ne' hq.ne', hlog i]
  unfold klDiv
  have hKL1 : ∑ i, p i * Real.log (p i / q i) =
      θ * (∑ i, p i * S i) - Real.log (Zθ / Z0) := by
    have hrew : ∀ i, p i * Real.log (p i / q i) = θ * (p i * S i) - Real.log (Zθ / Z0) * p i := by
      intro i; rw [hlog i]; ring
    simp_rw [hrew]
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hsp, mul_one]
  have hKL2 : ∑ i, q i * Real.log (q i / p i) =
      -(θ * (∑ i, q i * S i)) + Real.log (Zθ / Z0) := by
    have hrew : ∀ i, q i * Real.log (q i / p i) = -(θ * (q i * S i)) + Real.log (Zθ / Z0) * q i := by
      intro i; rw [hlog_rev i]; ring
    simp_rw [hrew]
    rw [Finset.sum_add_distrib, Finset.sum_neg_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hsq, mul_one]
  rw [hKL1, hKL2]
  ring

/-- **Non-Negativity of the Fixed-`K` Equilibrium Drive-Response Contrast:**
`0 ≤ θ * (E_θ[S] - E_0[S])` (directly from `jeffreys_eq_drive_response` + `klDiv_nonneg`). -/
theorem equilibrium_drive_response_nonneg {ι : Type*} [Fintype ι] [Nonempty ι] {w₀ S : ι → ℝ}
    (hw : ∀ i, 0 < w₀ i) (θ : ℝ) :
    0 ≤ θ * ((∑ i, tiltedProb w₀ S θ i * S i) - (∑ i, tiltedProb w₀ S 0 i * S i)) := by
  rw [jeffreys_eq_drive_response hw θ]
  exact add_nonneg
    (klDiv_nonneg (tiltedProb_pos hw θ) (tiltedProb_pos hw 0) (tiltedProb_sum hw θ) (tiltedProb_sum hw 0))
    (klDiv_nonneg (tiltedProb_pos hw 0) (tiltedProb_pos hw θ) (tiltedProb_sum hw 0) (tiltedProb_sum hw θ))

/-! ## 4. Cauchy-Schwarz `L1`-vs-`L2` Pacing Impulse Leverage -/

/-- **Cauchy-Schwarz `L1`-vs-`L2` Squared Bound:** for any `M`-epoch schedule `u : Fin M → ℝ`,
`(∑ k, |u k|)^2 ≤ M * ∑ k, (u k)^2`. -/
theorem l1_sq_le_card_mul_l2 {M : ℕ} (u : Fin M → ℝ) :
    (∑ k : Fin M, |u k|) ^ 2 ≤ (M : ℝ) * ∑ k : Fin M, (u k) ^ 2 := by
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin M))
    (fun _ => (1 : ℝ)) (fun k => |u k|)
  have h1 : ∑ _k : Fin M, (1 : ℝ) * |u _k| = ∑ k : Fin M, |u k| := by simp
  have h2 : ∑ _k : Fin M, (1 : ℝ) ^ 2 = (M : ℝ) := by simp
  have h3 : ∑ k : Fin M, |u k| ^ 2 = ∑ k : Fin M, (u k) ^ 2 := by
    refine Finset.sum_congr rfl fun k _ => sq_abs (u k)
  rw [h1, h2, h3] at hcs
  exact hcs

/-- **Cauchy-Schwarz `L1`-vs-`L2` Leverage Bound:**
`∑ k, |u k| ≤ √M * √(∑ k, (u k)^2)`. -/
theorem l1_le_sqrt_card_mul_sqrt_l2 {M : ℕ} (u : Fin M → ℝ) :
    ∑ k : Fin M, |u k| ≤ Real.sqrt (M : ℝ) * Real.sqrt (∑ k : Fin M, (u k) ^ 2) := by
  have hsq := l1_sq_le_card_mul_l2 u
  have hL : 0 ≤ ∑ k : Fin M, |u k| := Finset.sum_nonneg fun k _ => abs_nonneg (u k)
  have hR : 0 ≤ ∑ k : Fin M, (u k) ^ 2 := Finset.sum_nonneg fun k _ => sq_nonneg (u k)
  calc ∑ k : Fin M, |u k|
      = Real.sqrt ((∑ k : Fin M, |u k|) ^ 2) := (Real.sqrt_sq hL).symm
    _ ≤ Real.sqrt ((M : ℝ) * ∑ k : Fin M, (u k) ^ 2) := Real.sqrt_le_sqrt hsq
    _ = Real.sqrt (M : ℝ) * Real.sqrt (∑ k : Fin M, (u k) ^ 2) :=
        Real.sqrt_mul (Nat.cast_nonneg M) _

/-- **Exact Attainment by Uniform Pacing:** for `M ≥ 1` and quadratic budget `B ≥ 0`,
the uniform schedule `u k = √(B / M)` uses exact quadratic budget `B` and achieves the
exact Cauchy-Schwarz `L1` ceiling `√M * √B`. -/
theorem uniform_schedule_attains_l1_bound {M : ℕ} (hM : 0 < M) {B : ℝ} (hB : 0 ≤ B) :
    let u : Fin M → ℝ := fun _ => Real.sqrt (B / (M : ℝ))
    (∑ k : Fin M, (u k) ^ 2 = B) ∧
    (∑ k : Fin M, |u k| = Real.sqrt (M : ℝ) * Real.sqrt B) := by
  have hMpos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
  dsimp only
  constructor
  · rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [Real.sq_sqrt (div_nonneg hB hMpos.le)]
    field_simp [hMpos.ne']
  · rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [abs_of_nonneg (Real.sqrt_nonneg _), Real.sqrt_div hB]
    have hsqM : (M : ℝ) = Real.sqrt (M : ℝ) * Real.sqrt (M : ℝ) :=
      (Real.mul_self_sqrt hMpos.le).symm
    have hrt : Real.sqrt (M : ℝ) ≠ 0 := (Real.sqrt_pos.mpr hMpos).ne'
    calc (M : ℝ) * (Real.sqrt B / Real.sqrt (M : ℝ))
        = (Real.sqrt (M : ℝ) * Real.sqrt (M : ℝ)) * (Real.sqrt B / Real.sqrt (M : ℝ)) := by
            rw [← hsqM]
      _ = Real.sqrt (M : ℝ) * Real.sqrt B := by field_simp [hrt]

/-- **Single-Burst vs Uniform-Pacing `L1` Ratio:** a single burst of quadratic budget `B ≥ 0`
has `L1 = √B`, whereas uniform `M`-epoch pacing has `L1 = √M * √B`. -/
theorem single_burst_l1_eq_sqrt_B {M : ℕ} (k₀ : Fin M) {B : ℝ} (hB : 0 ≤ B) :
    let u : Fin M → ℝ := fun k => if k = k₀ then Real.sqrt B else 0
    (∑ k : Fin M, (u k) ^ 2 = B) ∧
    (∑ k : Fin M, |u k| = Real.sqrt B) := by
  dsimp only
  constructor
  · have hfn : ∀ k : Fin M, (if k = k₀ then Real.sqrt B else 0) ^ 2 = if k = k₀ then B else 0 := by
      intro k; split_ifs <;> simp [Real.sq_sqrt hB]
    simp_rw [hfn]
    simp
  · have hfn : ∀ k : Fin M, |if k = k₀ then Real.sqrt B else 0| = if k = k₀ then Real.sqrt B else 0 := by
      intro k; split_ifs <;> simp [abs_of_nonneg (Real.sqrt_nonneg B)]
    simp_rw [hfn]
    simp

/-! ## 5. Dipole Odd Antisymmetry & Strictly Concave Positive Even Monopole Deficit -/

/-- **Linear Odd Antisymmetry of Dipole Reversal:** any linear steering functional
reverses sign exactly when the imposed dipole pattern is negated (`L (-d) = - L d`). -/
theorem linear_dipole_antisymm {V : Type*} [AddCommGroup V] [Module ℝ V]
    (L : V →ₗ[ℝ] ℝ) (d : V) :
    L (-d) = -L d :=
  L.map_neg d

/-- **Zero-Monopole Linear Vanishing:** if a finite imposed pattern satisfies `∑ e, d e = 0`,
any uniform-coefficient linear monopole response vanishes identically. -/
theorem zero_monopole_linear_vanishing {ι : Type*} [Fintype ι] (α : ℝ) (d : ι → ℝ)
    (hbal : ∑ e, d e = 0) :
    ∑ e, α * d e = 0 := by
  rw [← Finset.mul_sum, hbal, mul_zero]

/-- **Strictly Positive Even Monopole Deficit Under Strict Concavity:** if `K(β)` is strictly
concave on an interval `s` containing `β₀ - δ` and `β₀ + δ` (`δ ≠ 0`), then the symmetric
stiffness deficit `2 * K β₀ - (K (β₀ + δ) + K (β₀ - δ))` is strictly positive
(i.e., heating softens more than equal cooling stiffens). -/
theorem strictConcave_symmetric_deficit_pos {s : Set ℝ} {K : ℝ → ℝ}
    (hconc : StrictConcaveOn ℝ s K) {β₀ δ : ℝ}
    (hplus : β₀ + δ ∈ s) (hminus : β₀ - δ ∈ s) (hδ : δ ≠ 0) :
    0 < 2 * K β₀ - (K (β₀ + δ) + K (β₀ - δ)) := by
  have hne : β₀ + δ ≠ β₀ - δ := by intro h; apply hδ; linarith
  have hmid := hconc.2 hplus hminus hne (by norm_num : (0 : ℝ) < 1 / 2)
    (by norm_num : (0 : ℝ) < 1 / 2) (by norm_num : (1 / 2 : ℝ) + 1 / 2 = 1)
  have harg : (1 / 2 : ℝ) • (β₀ + δ) + (1 / 2 : ℝ) • (β₀ - δ) = β₀ := by
    simp only [smul_eq_mul]; ring
  rw [harg] at hmid
  simp only [smul_eq_mul] at hmid
  linarith

/-- **Quadratic Monopole-Deficit Lower Bound Under Uniform Negative Curvature:**
if `K` has derivative `K'` on `[β₀ - δ, β₀ + δ]` (`δ ≥ 0`) and `K'` has derivative `K'' ≤ -κ`
there, then `κ * δ^2 ≤ 2 * K β₀ - (K (β₀ + δ) + K (β₀ - δ))`. -/
theorem quadratic_deficit_lower_bound {K K' K'' : ℝ → ℝ} {β₀ δ κ : ℝ} (hδ : 0 ≤ δ)
    (hK : ∀ x ∈ Set.Icc (β₀ - δ) (β₀ + δ), HasDerivAt K (K' x) x)
    (hK' : ∀ x ∈ Set.Icc (β₀ - δ) (β₀ + δ), HasDerivAt K' (K'' x) x)
    (hcurv : ∀ x ∈ Set.Icc (β₀ - δ) (β₀ + δ), K'' x ≤ -κ) :
    κ * δ ^ 2 ≤ 2 * K β₀ - (K (β₀ + δ) + K (β₀ - δ)) := by
  -- Define g(t) = 2*K(β₀) - K(β₀ + t) - K(β₀ - t) - κ * t^2 on [0, δ].
  -- Its derivative is g'(t) = K'(β₀ - t) - K'(β₀ + t) - 2*κ*t,
  -- and g''(t) = -K''(β₀ - t) - K''(β₀ + t) - 2*κ ≥ 0, with g(0) = g'(0) = 0.
  let g : ℝ → ℝ := fun t => 2 * K β₀ - (K (β₀ + t) + K (β₀ - t)) - κ * t ^ 2
  let g' : ℝ → ℝ := fun t => K' (β₀ - t) - K' (β₀ + t) - 2 * κ * t
  have hderiv_g : ∀ t ∈ Set.Icc (0 : ℝ) δ, HasDerivAt g (g' t) t := by
    intro t ht
    have hp : β₀ + t ∈ Set.Icc (β₀ - δ) (β₀ + δ) := ⟨by linarith [ht.1, ht.2], by linarith [ht.2]⟩
    have hm : β₀ - t ∈ Set.Icc (β₀ - δ) (β₀ + δ) := ⟨by linarith [ht.2], by linarith [ht.1, ht.2]⟩
    have h1 : HasDerivAt (fun s => K (β₀ + s)) (K' (β₀ + t) * 1) t :=
      (hK (β₀ + t) hp).comp t ((hasDerivAt_id t).const_add β₀)
    have h2 : HasDerivAt (fun s => K (β₀ - s)) (K' (β₀ - t) * (-1)) t :=
      (hK (β₀ - t) hm).comp t ((hasDerivAt_id t).const_sub β₀)
    have h3 : HasDerivAt (fun s => κ * s ^ 2) (κ * (2 * t)) t := by
      have hp2 : HasDerivAt (fun s : ℝ => s ^ 2) (2 * t) t := by
        simpa using hasDerivAt_pow 2 t
      exact hp2.const_mul κ
    have hcomb := ((hasDerivAt_const t (2 * K β₀)).sub (h1.add h2)).sub h3
    convert hcomb using 1
    dsimp only [g']
    ring
  have hderiv_g' : ∀ t ∈ Set.Icc (0 : ℝ) δ,
      HasDerivAt g' (-K'' (β₀ - t) - K'' (β₀ + t) - 2 * κ) t := by
    intro t ht
    have hp : β₀ + t ∈ Set.Icc (β₀ - δ) (β₀ + δ) := ⟨by linarith [ht.1, ht.2], by linarith [ht.2]⟩
    have hm : β₀ - t ∈ Set.Icc (β₀ - δ) (β₀ + δ) := ⟨by linarith [ht.2], by linarith [ht.1, ht.2]⟩
    have h1 : HasDerivAt (fun s => K' (β₀ - s)) (K'' (β₀ - t) * (-1)) t :=
      (hK' (β₀ - t) hm).comp t ((hasDerivAt_id t).const_sub β₀)
    have h2 : HasDerivAt (fun s => K' (β₀ + s)) (K'' (β₀ + t) * 1) t :=
      (hK' (β₀ + t) hp).comp t ((hasDerivAt_id t).const_add β₀)
    have h3 : HasDerivAt (fun s => 2 * κ * s) (2 * κ * 1) t :=
      (hasDerivAt_id t).const_mul (2 * κ)
    have hcomb := (h1.sub h2).sub h3
    convert hcomb using 1
    ring
  have hmono_g' : MonotoneOn g' (Set.Icc 0 δ) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc 0 δ) ?_ ?_ ?_
    · exact fun t ht => (hderiv_g' t ht).continuousAt.continuousWithinAt
    · exact fun t ht => (hderiv_g' t (interior_subset ht)).differentiableAt.differentiableWithinAt
    · intro t ht
      have ht' : t ∈ Set.Icc 0 δ := interior_subset ht
      rw [(hderiv_g' t ht').deriv]
      have hp : β₀ + t ∈ Set.Icc (β₀ - δ) (β₀ + δ) := ⟨by linarith [ht'.1, ht'.2], by linarith [ht'.2]⟩
      have hm : β₀ - t ∈ Set.Icc (β₀ - δ) (β₀ + δ) := ⟨by linarith [ht'.2], by linarith [ht'.1, ht'.2]⟩
      linarith [hcurv (β₀ + t) hp, hcurv (β₀ - t) hm]
  have hg'_nonneg : ∀ t ∈ Set.Icc (0 : ℝ) δ, 0 ≤ g' t := by
    intro t ht
    have h0 : g' 0 = 0 := by simp [g']
    rw [← h0]
    exact hmono_g' ⟨le_rfl, hδ⟩ ht ht.1
  have hmono_g : MonotoneOn g (Set.Icc 0 δ) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc 0 δ) ?_ ?_ ?_
    · exact fun t ht => (hderiv_g t ht).continuousAt.continuousWithinAt
    · exact fun t ht => (hderiv_g t (interior_subset ht)).differentiableAt.differentiableWithinAt
    · intro t ht
      have ht' : t ∈ Set.Icc 0 δ := interior_subset ht
      rw [(hderiv_g t ht').deriv]
      exact hg'_nonneg t ht'
  have hg0 : g 0 = 0 := by
    dsimp only [g]
    rw [add_zero, sub_zero]
    ring
  have hgδ : 0 ≤ g δ := by
    rw [← hg0]
    exact hmono_g ⟨le_rfl, hδ⟩ ⟨hδ, le_rfl⟩ hδ
  dsimp only [g] at hgδ
  linarith

/-! ## Axiom Audits (`propext`, `Classical.choice`, `Quot.sound` only — ZERO `sorryAx`) -/

#print axioms su2CubicDrift_pos_of_gt_eq
#print axioms su2CubicEq_strictMono
#print axioms su2CubicEq_antiBowl_of_cooling
#print axioms su2CubicEq_order_iff
#print axioms carnot_work_lower_bound
#print axioms carnot_closed_monopole_excess
#print axioms balanced_monopole_conservation
#print axioms klDiv_nonneg
#print axioms jeffreys_eq_drive_response
#print axioms equilibrium_drive_response_nonneg
#print axioms l1_sq_le_card_mul_l2
#print axioms l1_le_sqrt_card_mul_sqrt_l2
#print axioms uniform_schedule_attains_l1_bound
#print axioms single_burst_l1_eq_sqrt_B
#print axioms linear_dipole_antisymm
#print axioms zero_monopole_linear_vanishing
#print axioms strictConcave_symmetric_deficit_pos
#print axioms quadratic_deficit_lower_bound


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_su2CubicEq_antiBowl_of_cooling : NodeMeta :=
  { decl := ``su2CubicEq_antiBowl_of_cooling,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: CliffordMotherPrimitive; SCOPE: assuming cooling raises alignment c, SU(2) living equilibrium K strictly increases (anti-bowl)", "PROVENANCE: lock-introduced (CB-009, sha256=54db2ac043514cbf)"],
    title := "CB-009 [lock-introduced] — Assuming cooling raises alignment c, SU(2) living equilibrium K strictly increases (anti-bowl)",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ActiveGravityControl.lean" }

def node_carnot_closed_monopole_excess : NodeMeta :=
  { decl := ``carnot_closed_monopole_excess,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: assumes additive positive linear heat-to-monopole law and Carnot heat rejection; SCOPE: conditional global no-free-lunch bound", "PROVENANCE: lock-introduced (CB-009, sha256=54db2ac043514cbf)"],
    title := "CB-009 [lock-introduced] — Conditional Carnot closed-box monopole excess under linear heat law",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ActiveGravityControl.lean" }

def node_klDiv_nonneg : NodeMeta :=
  { decl := ``klDiv_nonneg,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: finite probability distributions; SCOPE: pure information-theoretic inequality", "PROVENANCE: lock-introduced (CB-009, sha256=54db2ac043514cbf)"],
    title := "CB-009 [lock-introduced] — Finite-space Kullback-Leibler divergence nonnegativity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ActiveGravityControl.lean" }

def node_jeffreys_eq_drive_response : NodeMeta :=
  { decl := ``jeffreys_eq_drive_response,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: inhomogeneous Gibbs equilibrium shift (not two-reservoir NESS); SCOPE: CB-009 equilibrium proxy identity", "PROVENANCE: lock-introduced (CB-009, sha256=54db2ac043514cbf)"],
    title := "CB-009 [lock-introduced] — Equilibrium Gibbs drive-response equals Jeffreys divergence",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ActiveGravityControl.lean" }

def node_l1_le_sqrt_card_mul_sqrt_l2 : NodeMeta :=
  { decl := ``l1_le_sqrt_card_mul_sqrt_l2,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: finite pulse schedule; SCOPE: explains sqrt(N) sustained pacing leverage under quadratic budget", "PROVENANCE: lock-introduced (CB-009, sha256=54db2ac043514cbf)"],
    title := "CB-009 [lock-introduced] — Cauchy-Schwarz L1-vs-L2 pacing leverage bound",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ActiveGravityControl.lean" }

def node_strictConcave_symmetric_deficit_pos : NodeMeta :=
  { decl := ``strictConcave_symmetric_deficit_pos,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: assumes strict concavity of equilibrium response; SCOPE: explains CB-009/011 thermal concavity monopole", "PROVENANCE: lock-introduced (CB-009, sha256=54db2ac043514cbf)"],
    title := "CB-009 [lock-introduced] — Strict concavity yields strictly positive symmetric dipole monopole deficit",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ActiveGravityControl.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.ActiveGravityControl
