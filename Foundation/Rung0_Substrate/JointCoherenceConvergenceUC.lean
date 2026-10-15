/-
Rung 0 (substrate) — JOINT COHERENCE CONVERGENCE, UNCONDITIONAL: the dissipation of the joint flow tends to zero.

WHAT THIS EXTENDS. `JointCoherenceConvergence.lean` proves that along the joint flow (A_φ Kuramoto phases with identical
frequencies + the spine's bulk A_K) the free coherence capital converges, the total dissipation is finite, and
`liminf D = 0`. Its step (5), `joint_dissipation_tendsto_zero`, concludes `D(t) → 0` only under an explicit hypothesis:
uniform continuity of `D` along the trajectory. This file discharges that hypothesis.

WHAT IS PROVEN HERE (`r > 0`, `η ≥ 0`, positive INITIAL couplings, a trajectory differentiable at every `t ≥ 0`).
(1) `clrDrift_nonpos_of_ge`, `coupling_le_of_initial`. Couplings are BOUNDED ABOVE: `k_e(t) ≤ max(k_e(0), r/2)` for all
    `t ≥ 0`. Above `r/2` the bulk drift `η[c·R₀(k) − 2k/r]` is `≤ 0` because `R₀ < 1` and `c ≤ 1` (barrier argument,
    `image_le_of_deriv_right_lt_deriv_boundary`).
(2) `abs_phaseGrad_le`, `abs_sub_le_of_deriv_bound`. Velocities are bounded, so every coupling and every
    `cos Δφ_e`, `sin Δφ_e` is Lipschitz on `[0,∞)` (mean value inequality).
(3) `tendsto_ratio_zero`, `ratioExt_continuousOn`. `k/R₀(k) → 2` as `k → 0⁺` (from `R₀′(0) = 1/2`,
    `hasDerivAt_R0_zero`), so `ratioExt` (= `k/R₀(k)` for `k > 0`, `2` otherwise) is continuous on `[0,∞)`.
(4) `bondTerm_eq`. For `k > 0` the per-bond dissipation `ηR₀(k)(U′(k) − c)²` equals
    `η(4/r²·k·(k/R₀(k)) − 4/r·c·k + c²R₀(k))`, which extends continuously to `k = 0`.
(5) `dissipation_uniformContinuousOn`. Hence `D(t) = F(k(t), cos Δφ(t), sin Δφ(t))` with `F` continuous on a compact
    box, so uniformly continuous there; composed with the Lipschitz trajectory, `D` is uniformly continuous on `[0,∞)`.
(6) `joint_dissipation_tendsto_zero_unconditional` (the headline). With only positive initial couplings and the
    equations of motion: `D(t) → 0`, `‖∂H/∂φ‖² → 0`, and every bond's `ηR₀(k_e)(U′(k_e) − cos Δφ_e)² → 0`. The
    trajectory approaches the joint equilibrium SET `{∂H/∂φ = 0, R₀(k_e)(U′(k_e) − cos Δφ_e)² = 0 ∀e}`.

HONEST SCOPE (do not round up).
- Convergence is to the equilibrium SET only. No convergence to a single equilibrium is claimed (that needs a
  Łojasiewicz-type argument, out of scope), and no ω-limit invariance statement is made.
- A bond whose coupling decays to 0 satisfies the bond condition trivially in the limit (its mobility `ηR₀(k)` → 0);
  the theorem does not say whether couplings converge, only that the mobility-weighted mismatch vanishes.
- Existence of a global solution is not proved; the theorems hold for any trajectory that exists and is differentiable
  (two-sided) at every `t ≥ 0`.
- Scope of the dynamics is that of `JointCoherenceAscent.lean`: phase-only units, identical frequencies,
  deterministic, bulk A_K channel only. The thermal version is not covered.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.JointCoherenceConvergence
import Foundation.Rung0_Substrate.ProjectedAscent

namespace Foundation.Rung0
open Foundation.Meta
open Filter Topology Set

namespace JointCoherenceConvergenceUC

open JointCoherenceAscent JointCoherenceConvergence

noncomputable section

variable {n m : ℕ}

/-! ### (1) Couplings are bounded above -/

/-- Above `r/2` the bulk drift is non-positive (`R₀ < 1`, `c ≤ 1`). -/
theorem clrDrift_nonpos_of_ge (η r c k : ℝ) (hη : 0 ≤ η) (hr : 0 < r) (hc : c ≤ 1) (hk : 0 < k)
    (hkr : r / 2 ≤ k) : clrDrift η r c k ≤ 0 := by
  unfold clrDrift
  have hR := R0_pos_of_pos k hk
  have hR1 := R0_lt_one k
  have h1 : c * Bessel.R0 k ≤ Bessel.R0 k := by nlinarith
  have h2 : 1 ≤ 2 * k / r := by rw [le_div_iff₀ hr]; linarith
  exact mul_nonpos_of_nonneg_of_nonpos hη (by linarith)

/-- **Coupling upper bound.** Along the joint flow with positive couplings, `k_e(t) ≤ max(k_e(0), r/2)` for `t ≥ 0`. -/
theorem coupling_le_of_initial (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (hpos : ∀ t, 0 ≤ t → ∀ e, 0 < k t e)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t)
    (e : Fin m) : ∀ t, 0 ≤ t → k t e ≤ max (k 0 e) (r / 2) := by
  intro t ht
  set M := max (k 0 e) (r / 2) with hM
  have key : ∀ ε, 0 < ε → k t e ≤ M + ε + ε * t := by
    intro ε hε
    have hcont : ContinuousOn (fun s => k s e) (Icc 0 t) :=
      fun x hx => (hk x hx.1 e).continuousAt.continuousWithinAt
    have hderiv : ∀ x ∈ Ico (0 : ℝ) t, HasDerivWithinAt (fun s => k s e)
        (clrDrift η r (Real.cos (bondDiff g (φ x) e)) (k x e)) (Ici x) x :=
      fun x hx => (hk x hx.1 e).hasDerivWithinAt
    have ha : k 0 e ≤ M + ε + ε * 0 := by
      have : k 0 e ≤ M := le_max_left _ _
      linarith
    have hB : ∀ x, HasDerivAt (fun s => M + ε + ε * s) ε x := by
      intro x
      simpa using ((hasDerivAt_id x).const_mul ε).const_add (M + ε)
    have hbound : ∀ x ∈ Ico (0 : ℝ) t, k x e = M + ε + ε * x →
        clrDrift η r (Real.cos (bondDiff g (φ x) e)) (k x e) < ε := by
      intro x hx hxe
      have hMr : r / 2 ≤ M := le_max_right _ _
      have hkx : r / 2 ≤ k x e := by nlinarith [hx.1]
      have := clrDrift_nonpos_of_ge η r (Real.cos (bondDiff g (φ x) e)) (k x e) hη hr (Real.cos_le_one _)
        (hpos x hx.1 e) hkx
      linarith
    exact image_le_of_deriv_right_lt_deriv_boundary hcont hderiv ha hB hbound ⟨ht, le_rfl⟩
  refine le_of_forall_pos_le_add fun δ hδ => ?_
  have h1t : 0 < 1 + t := by linarith
  have := key (δ / (1 + t)) (div_pos hδ h1t)
  have hsplit : δ / (1 + t) + δ / (1 + t) * t = δ := by field_simp
  linarith

/-! ### (2) Bounded velocities, Lipschitz trajectories -/

theorem abs_indicator_diff_le (p q : Prop) [Decidable p] [Decidable q] :
    |(if p then (1 : ℝ) else 0) - (if q then (1 : ℝ) else 0)| ≤ 1 := by
  split_ifs <;> norm_num

/-- `|∂H/∂φ_i| ≤ Σ_e |k_e|`. -/
theorem abs_phaseGrad_le (g : BondGraph n m) (φ : Fin n → ℝ) (k : Fin m → ℝ) (i : Fin n) :
    |phaseGrad g φ k i| ≤ ∑ e, |k e| := by
  unfold phaseGrad
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun e _ => ?_)
  rw [abs_mul, abs_mul]
  have hs := Real.abs_sin_le_one (bondDiff g φ e)
  have hd := abs_indicator_diff_le (i = g.src e) (i = g.dst e)
  calc |k e| * |Real.sin (bondDiff g φ e)| *
        |(if i = g.src e then (1 : ℝ) else 0) - (if i = g.dst e then (1 : ℝ) else 0)|
      ≤ |k e| * 1 * 1 := by gcongr
    _ = |k e| := by ring

/-- Mean value inequality on `[0,∞)`: a velocity bound `C` gives `|f t − f s| ≤ C|t − s|`. -/
theorem abs_sub_le_of_deriv_bound (f f' : ℝ → ℝ) (C : ℝ) (hf : ∀ t, 0 ≤ t → HasDerivAt f (f' t) t)
    (hb : ∀ t, 0 ≤ t → |f' t| ≤ C) {s t : ℝ} (hs : 0 ≤ s) (ht : 0 ≤ t) :
    |f t - f s| ≤ C * |t - s| := by
  have := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le (f := f) (f' := f') (s := Ici 0) (x := s) (y := t)
    (C := C) (fun x hx => (hf x hx).hasDerivWithinAt) (fun x hx => by rw [Real.norm_eq_abs]; exact hb x hx)
    (convex_Ici 0) hs ht
  simpa [Real.norm_eq_abs] using this

/-- The bulk drift is bounded by `η(1 + 2M/r)` on `0 < k ≤ M`, `|c| ≤ 1`. -/
theorem abs_clrDrift_le (η r c k M : ℝ) (hη : 0 ≤ η) (hr : 0 < r) (hc : |c| ≤ 1) (hk : 0 < k) (hkM : k ≤ M) :
    |clrDrift η r c k| ≤ η * (1 + 2 * M / r) := by
  unfold clrDrift
  have hR := R0_pos_of_pos k hk
  have hR1 := R0_lt_one k
  have hcR : |c * Bessel.R0 k| ≤ 1 := by
    rw [abs_mul, abs_of_pos hR]; nlinarith [abs_nonneg c]
  have hkr : |2 * k / r| ≤ 2 * M / r := by
    rw [abs_of_pos (by positivity)]; gcongr
  rw [abs_mul, abs_of_nonneg hη]
  gcongr
  calc |c * Bessel.R0 k - 2 * k / r| ≤ |c * Bessel.R0 k| + |2 * k / r| := abs_sub _ _
    _ ≤ 1 + 2 * M / r := by linarith

/-! ### (3) `k/R₀(k)` extends continuously to `k = 0` -/

/-- `k / R₀(k)` for `k > 0`, extended by its limit `2` elsewhere. -/
def ratioExt (k : ℝ) : ℝ := if 0 < k then k / Bessel.R0 k else 2

/-- `k/R₀(k) → 2` as `k → 0⁺` (`R₀(0) = 0`, `R₀′(0) = 1/2`). -/
theorem tendsto_ratio_zero : Tendsto (fun k => k / Bessel.R0 k) (𝓝[>] 0) (𝓝 2) := by
  have h := hasDerivAt_iff_tendsto_slope.mp hasDerivAt_R0_zero
  have h' : Tendsto (slope Bessel.R0 0) (𝓝[>] 0) (𝓝 (1 / 2)) :=
    h.mono_left (nhdsWithin_mono _ fun x hx => ne_of_gt hx)
  have h'' : Tendsto (fun k => Bessel.R0 k / k) (𝓝[>] 0) (𝓝 (1 / 2)) := by
    refine h'.congr' (Eventually.of_forall fun k => ?_)
    rw [slope_def_field, R0_zero]
    simp
  have hinv := h''.inv₀ (by norm_num : (1 / 2 : ℝ) ≠ 0)
  have h2 : ((1 : ℝ) / 2)⁻¹ = 2 := by norm_num
  rw [h2] at hinv
  exact hinv.congr' (Eventually.of_forall fun k => by simp [inv_div])

theorem ratioExt_continuousOn : ContinuousOn ratioExt (Ici 0) := by
  intro x hx
  rcases (mem_Ici.mp hx).eq_or_lt with h0 | hpos
  · subst h0
    rw [← Ioi_insert, continuousWithinAt_insert_self, ContinuousWithinAt]
    have h0v : ratioExt 0 = 2 := by simp [ratioExt]
    rw [h0v]
    refine tendsto_ratio_zero.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with k hk
    simp [ratioExt, mem_Ioi.mp hk]
  · have hc : ContinuousAt (fun k => k / Bessel.R0 k) x :=
      continuousAt_id.div Bessel.continuous_R0.continuousAt (R0_pos_of_pos x hpos).ne'
    have heq : (fun k => k / Bessel.R0 k) =ᶠ[𝓝 x] ratioExt := by
      filter_upwards [Ioi_mem_nhds hpos] with k hk
      simp [ratioExt, mem_Ioi.mp hk]
    exact (hc.congr heq).continuousWithinAt

/-! ### (4) The per-bond dissipation in a form continuous at `k = 0` -/

/-- The per-bond dissipation as a function of `(k, cos Δφ, sin Δφ)`, continuous on `k ≥ 0`. -/
def bondTerm (η r : ℝ) (p : ℝ × ℝ × ℝ) : ℝ :=
  η * (4 / r ^ 2 * p.1 * ratioExt p.1 - 4 / r * p.2.1 * p.1 + p.2.1 ^ 2 * Bessel.R0 p.1)

theorem bondTerm_eq (η r c k sn : ℝ) (hr : 0 < r) (hk : 0 < k) :
    clrMobility η k * (clrCostSlope r k - c) ^ 2 = bondTerm η r (k, c, sn) := by
  have hR := (R0_pos_of_pos k hk).ne'
  have hr' := hr.ne'
  unfold clrMobility clrCostSlope bondTerm ratioExt
  simp only [hk, if_true]
  field_simp
  ring

theorem bondTerm_continuousOn (η r : ℝ) : ContinuousOn (bondTerm η r) {p : ℝ × ℝ × ℝ | 0 ≤ p.1} := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ × ℝ => ratioExt p.1) {p : ℝ × ℝ × ℝ | 0 ≤ p.1} :=
    ratioExt_continuousOn.comp continuous_fst.continuousOn fun p hp => hp
  have hR : Continuous fun p : ℝ × ℝ × ℝ => Bessel.R0 p.1 := Bessel.continuous_R0.comp continuous_fst
  unfold bondTerm
  refine continuousOn_const.mul ?_
  refine ((((continuousOn_const.mul continuous_fst.continuousOn).mul h1).sub ?_).add ?_)
  · exact ((continuousOn_const.mul (continuous_fst.comp continuous_snd).continuousOn).mul
      continuous_fst.continuousOn)
  · exact ((continuous_fst.comp continuous_snd).pow 2).continuousOn.mul hR.continuousOn

/-! ### (5) Uniform continuity of the dissipation along the trajectory -/

/-- The bond state `(k_e, cos Δφ_e, sin Δφ_e)` of a configuration. -/
def state (g : BondGraph n m) (φ : Fin n → ℝ) (k : Fin m → ℝ) : Fin m → ℝ × ℝ × ℝ :=
  fun e => (k e, Real.cos (bondDiff g φ e), Real.sin (bondDiff g φ e))

/-- The dissipation as a function of the bond state. -/
def dissF (g : BondGraph n m) (η r : ℝ) (x : Fin m → ℝ × ℝ × ℝ) : ℝ :=
  ∑ i, (∑ e, (x e).1 * (x e).2.2 *
      ((if i = g.src e then (1 : ℝ) else 0) - (if i = g.dst e then (1 : ℝ) else 0))) ^ 2 +
    ∑ e, bondTerm η r (x e)

/-- The compact box `[0,B] × [−1,1] × [−1,1]` per bond. -/
def box (m : ℕ) (B : ℝ) : Set (Fin m → ℝ × ℝ × ℝ) :=
  univ.pi fun _ => Icc 0 B ×ˢ (Icc (-1 : ℝ) 1 ×ˢ Icc (-1 : ℝ) 1)

theorem isCompact_box (B : ℝ) : IsCompact (box m B) :=
  isCompact_univ_pi fun _ => isCompact_Icc.prod (isCompact_Icc.prod isCompact_Icc)

theorem dissipation_eq_dissF (g : BondGraph n m) (η r : ℝ) (hr : 0 < r) (φ : Fin n → ℝ) (k : Fin m → ℝ)
    (hk : ∀ e, 0 < k e) : dissipation g η r φ k = dissF g η r (state g φ k) := by
  unfold dissipation dissF state phaseGrad
  congr 1
  exact Finset.sum_congr rfl fun e _ => bondTerm_eq η r _ _ _ hr (hk e)

theorem dissF_continuousOn (g : BondGraph n m) (η r B : ℝ) : ContinuousOn (dissF g η r) (box m B) := by
  unfold dissF
  refine ContinuousOn.add ?_ ?_
  · refine Continuous.continuousOn ?_
    fun_prop
  · refine continuousOn_finsetSum _ fun e _ => ?_
    exact (bondTerm_continuousOn η r).comp (continuous_apply e).continuousOn
      fun x hx => (Set.mem_univ_pi.mp hx e).1.1

/-- **Uniform continuity of the dissipation** along any forward trajectory of the joint flow with positive initial
couplings. -/
theorem dissipation_uniformContinuousOn (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (h0 : ∀ e, 0 < k 0 e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t) :
    UniformContinuousOn (fun t => dissipation g η r (φ t) (k t)) (Ici 0) := by
  have hpos := coupling_pos_of_initial g η r hη hr φ k h0 hφ hk
  set B := ∑ e, max (k 0 e) (r / 2) with hBdef
  have hmax_nonneg : ∀ e, 0 ≤ max (k 0 e) (r / 2) := fun e => le_trans (by positivity) (le_max_right _ _)
  have hB0 : 0 ≤ B := Finset.sum_nonneg fun e _ => hmax_nonneg e
  have hkmax : ∀ t, 0 ≤ t → ∀ e, k t e ≤ max (k 0 e) (r / 2) := fun t ht e =>
    coupling_le_of_initial g η r hη hr φ k hpos hk e t ht
  have hkB : ∀ t, 0 ≤ t → ∀ e, k t e ≤ B := fun t ht e =>
    (hkmax t ht e).trans
      (Finset.single_le_sum (f := fun e => max (k 0 e) (r / 2)) (fun e _ => hmax_nonneg e) (Finset.mem_univ e))
  have hsumk : ∀ t, 0 ≤ t → ∑ e, |k t e| ≤ B := fun t ht =>
    Finset.sum_le_sum fun e _ => by rw [abs_of_pos (hpos t ht e)]; exact hkmax t ht e
  have hΔ : ∀ e, ∀ s t, 0 ≤ s → 0 ≤ t →
      |bondDiff g (φ t) e - bondDiff g (φ s) e| ≤ 2 * B * |t - s| := by
    intro e s t hs ht
    refine abs_sub_le_of_deriv_bound (fun t => bondDiff g (φ t) e)
      (fun t => -phaseGrad g (φ t) (k t) (g.src e) - -phaseGrad g (φ t) (k t) (g.dst e)) (2 * B)
      (fun t ht => ?_) (fun t ht => ?_) hs ht
    · exact (hφ t ht (g.src e)).sub (hφ t ht (g.dst e))
    · have h1 := abs_phaseGrad_le g (φ t) (k t) (g.src e)
      have h2 := abs_phaseGrad_le g (φ t) (k t) (g.dst e)
      have h3 := hsumk t ht
      have h4 := abs_sub (-phaseGrad g (φ t) (k t) (g.src e)) (-phaseGrad g (φ t) (k t) (g.dst e))
      rw [abs_neg, abs_neg] at h4
      linarith
  have hkL : ∀ e, ∀ s t, 0 ≤ s → 0 ≤ t → |k t e - k s e| ≤ η * (1 + 2 * B / r) * |t - s| :=
    fun e s t hs ht => abs_sub_le_of_deriv_bound (fun t => k t e)
      (fun t => clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) _ (fun t ht => hk t ht e)
      (fun t ht => abs_clrDrift_le η r _ _ B hη hr (Real.abs_cos_le_one _) (hpos t ht e) (hkB t ht e)) hs ht
  set L := η * (1 + 2 * B / r) + 2 * B with hLdef
  have hA : 0 ≤ η * (1 + 2 * B / r) := by positivity
  have hL : 0 ≤ L := by positivity
  have hstate : ∀ s t, 0 ≤ s → 0 ≤ t →
      dist (state g (φ t) (k t)) (state g (φ s) (k s)) ≤ L * |t - s| := by
    intro s t hs ht
    refine (dist_pi_le_iff (by positivity)).mpr fun e => ?_
    simp only [state, Prod.dist_eq, Real.dist_eq]
    have hts := abs_nonneg (t - s)
    refine max_le ?_ (max_le ?_ ?_)
    · refine (hkL e s t hs ht).trans ?_
      gcongr
      linarith
    · refine (Real.abs_cos_sub_cos_le _ _).trans ((hΔ e s t hs ht).trans ?_)
      gcongr
      linarith
    · refine (Real.abs_sin_sub_sin_le _ _).trans ((hΔ e s t hs ht).trans ?_)
      gcongr
      linarith
  have hmem : ∀ t, 0 ≤ t → state g (φ t) (k t) ∈ box m B := fun t ht =>
    Set.mem_univ_pi.mpr fun e => ⟨⟨(hpos t ht e).le, hkB t ht e⟩,
      ⟨Real.neg_one_le_cos _, Real.cos_le_one _⟩, ⟨Real.neg_one_le_sin _, Real.sin_le_one _⟩⟩
  have hFuc := (isCompact_box (m := m) B).uniformContinuousOn_of_continuous (dissF_continuousOn g η r B)
  rw [Metric.uniformContinuousOn_iff] at hFuc ⊢
  intro ε hε
  obtain ⟨δ, hδ, hF⟩ := hFuc ε hε
  refine ⟨δ / (L + 1), div_pos hδ (by linarith), fun t ht s hs hts => ?_⟩
  have ht' : 0 ≤ t := ht
  have hs' : 0 ≤ s := hs
  rw [dissipation_eq_dissF g η r hr _ _ (hpos t ht'), dissipation_eq_dissF g η r hr _ _ (hpos s hs')]
  refine hF _ (hmem t ht') _ (hmem s hs') ?_
  rw [Real.dist_eq] at hts
  have hts' : |t - s| = |s - t| := abs_sub_comm t s
  calc dist (state g (φ t) (k t)) (state g (φ s) (k s))
      = dist (state g (φ s) (k s)) (state g (φ t) (k t)) := dist_comm _ _
    _ ≤ L * |s - t| := hstate t s ht' hs'
    _ ≤ L * (δ / (L + 1)) := by rw [← hts']; gcongr
    _ < δ := by
      rw [mul_div_assoc', div_lt_iff₀ (by linarith)]
      nlinarith

/-! ### (6) The headline -/

/-- **JOINT DISSIPATION → 0 (unconditional).** Along any global forward trajectory of the joint flow (A_φ Kuramoto,
identical frequencies; bulk A_K) with positive INITIAL couplings, `r > 0`, `η ≥ 0`: the dissipation tends to zero, the
phase gradient tends to zero, and every bond's mobility-weighted mismatch `ηR₀(k_e)(U′(k_e) − cos Δφ_e)²` tends to
zero. The trajectory approaches the joint equilibrium SET; no convergence to a single equilibrium is claimed. -/
theorem joint_dissipation_tendsto_zero_unconditional (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : 0 < r)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (h0 : ∀ e, 0 < k 0 e)
    (hφ : ∀ t, 0 ≤ t → ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ t, 0 ≤ t → ∀ e,
      HasDerivAt (fun s => k s e) (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t) :
    Tendsto (fun t => dissipation g η r (φ t) (k t)) atTop (𝓝 0) ∧
      Tendsto (fun t => ∑ i, phaseGrad g (φ t) (k t) i ^ 2) atTop (𝓝 0) ∧
      ∀ e, Tendsto (fun t => clrMobility η (k t e) *
        (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) atTop (𝓝 0) :=
  joint_dissipation_tendsto_zero g η r hη hr φ k (coupling_pos_of_initial g η r hη hr φ k h0 hφ hk) hφ hk
    (dissipation_uniformContinuousOn g η r hη hr φ k h0 hφ hk)

/-- Node records. -/
def node_coupling_le_of_initial : NodeMeta :=
  { decl := ``coupling_le_of_initial, rung := 0, kind := .proven, root := .rooted,
    title := "Joint flow coupling bound: under bulk A_K with positive couplings, k_e(t) ≤ max(k_e(0), r/2) for all t ≥ 0",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (convergence of the joint form)" }

def node_joint_dissipation_tendsto_zero_unconditional : NodeMeta :=
  { decl := ``joint_dissipation_tendsto_zero_unconditional, rung := 0, kind := .proven, root := .rooted,
    title := "JOINT DISSIPATION → 0: from positive initial couplings, the joint Kuramoto + bulk A_K flow approaches its equilibrium set (‖∂H/∂φ‖ → 0, ηR₀(k)(U′−cos Δφ)² → 0); no single-equilibrium claim",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (scope: deterministic, identical ω, bulk channel, global solution assumed)" }

end

end JointCoherenceConvergenceUC

end Foundation.Rung0
