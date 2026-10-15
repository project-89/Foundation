/-
Rung 0 (substrate) — JOINT COHERENCE ASCENT, EXTENSIONS: positivity invariance of the bulk CLR, the structural term
in the matched metric, and a conditional simple-Fiedler instance.

Builds on `JointCoherenceAscent.lean` (LMHYP-0044), whose bytes are pinned; nothing there is edited.

WHAT IS PROVEN HERE.
(1) POSITIVITY INVARIANCE (discharges `hpos` of `joint_coherence_ascent`).
    `pos_of_linear_barrier`: if `k̇ ≥ −λ·k` wherever `k > 0` on `[0,T]` and `k(0) > 0`, then `k(t) ≥ k(0)e^{−(λ+1)t}`
    on `[0,T]` (a strict-barrier comparison; Mathlib `image_le_of_deriv_right_lt_deriv_boundary`).
    `clrDrift_ge_neg_mul`: for `|c| ≤ 1`, `η ≥ 0`, `k > 0` (any `r`), the bulk drift obeys
    `clrDrift η r c k ≥ −η(1 + 2/r)·k` (uses `0 < R₀(k) < k`, from `Bessel.R0_deriv_pos`).
    `clr_supersolution_pos` / `clr_coupling_pos`: any coupling whose velocity is at least the bulk drift (in particular
    the bulk CLR itself) starting positive stays positive on `[0,T]`, with the sharp rate
    `k(t) ≥ k(0)·e^{−η(1+2/r)t}` (sharp for the linear bound used, not for the CLR).
    `joint_coherence_ascent_on_interval`: along the joint A_φ + bulk A_K trajectory on `[0,T]` (`η ≥ 0`, `r ≠ 0`) with
    positive initial
    couplings, every coupling stays positive and the free capital `𝒞` is MONOTONE on `[0,T]` (no pointwise positivity
    hypothesis remains).
(2) STRUCTURAL TERM, abstract, in the matched metric.
    `joint_energy_rate`: for ANY coupling velocity `k̇`, `d/dt(H + ΣU) = −‖∂H/∂φ‖² + Σ_e (U′(k_e) − cos Δφ_e)·k̇_e`.
    `joint_dissipation_structural` / `joint_descent_structural`: with a structural potential `Λ` that is Fréchet
    differentiable at `k(t)` (derivative `L`, partials `∂_eΛ = L(δ_e)`), and couplings
    `k̇_e = −m_e·(U′(k_e) − cos Δφ_e − β ∂_eΛ)`,
        d/dt(H + ΣU − βΛ) = −‖∂H/∂φ‖² − Σ_e m_e (U′ − cos Δφ_e − β ∂_eΛ)² ≤ 0   (m_e ≥ 0).
    `structural_coherence_ascent` (CLR instance): the drift `clrDrift + β·ηR₀(k_e)·∂_eΛ` (the structural channel
    carrying the SAME mobility `ηR₀(k)` as the bulk channel) makes `𝒞_β = Σ k cos Δφ − ΣU + βΛ` non-decreasing.
    `structural_coupling_pos` / `structural_coherence_ascent_on_interval`: with `β ≥ 0` and `∂_eΛ ≥ 0` along the
    trajectory, positivity is invariant and `𝒞_β` is monotone on `[0,T]`.
(3) FIEDLER INSTANCE, conditional.
    `bondWeights` is the symmetric vertex weight of a bond graph; `bondWeights_edge_perturb` proves that raising bond
    `e` by `s` is EXACTLY the one-edge perturbation `L(w) + s·L_{src e, dst e}` of `FiedlerEdgeIntegrity.lean`.
    `fiedler_partial_eq_gap`: if `Λ` is Fréchet differentiable at `k`, `(Λ(k), f)` is a simple Fiedler eigenpair of the
    bond Laplacian, and bond `e` carries a supplied normalized differentiable eigenbranch whose eigenvalue agrees with
    `Λ` NEAR `s = 0` on the coordinate line `k + s·δ_e`, then `∂_eΛ = (f_{src e} − f_{dst e})²` (the in-tree conditional Hellmann–Feynman formula).
    `fiedler_coherence_ascent`: under those premises the Fiedler-sensitivity drift
    `k̇_e = clrDrift + β·ηR₀(k_e)·(f_{src e} − f_{dst e})²` makes `𝒞_β` (with `Λ = λ₂`) non-decreasing at `t`.

HONEST SCOPE (do not round up).
- Positivity uses only `R₀(k) < k`; the sharper `R₀(k) ≤ k/2` is true but not in the tree and is not needed.
  The rate constant `η(1 + 2/r)` is therefore not optimal.
- The structural result is ABSTRACT in `Λ`: it needs the Fréchet derivative of `Λ` at the current couplings as a
  hypothesis. The matched metric is load-bearing: the structural drift must carry the bulk mobility `ηR₀(k_e)`.
  A structural drift with a different edge weight is not covered and in general breaks the identity.
- The canon's structural channel is MEAN-CENTERED (`S_i = g_i − ⟨g⟩`, `fiedler_sum_zero`, budget-neutral). The
  matched-metric drift here is NOT centered. A centered (constrained) version would need the mobility-weighted mean
  `Σ m_e g_e / Σ m_e`, not the plain mean; neither is proven here.
- FIEDLER PREMISES CARRIED, NOT PROVEN (the precise missing mathematics): (a) EXISTENCE of the differentiable
  normalized eigenbranch along each bond at a simple eigenvalue, and (b) FRÉCHET differentiability of `λ₂` in the
  coupling vector at a simple eigenvalue. Both follow from analytic perturbation theory / the implicit function
  theorem for simple eigenvalues of symmetric matrices, which neither Mathlib nor the tree provides
  (`FiedlerEdgeIntegrity.lean`, `ModeMap.lean`: no Weyl / min-max). (c) PERSISTENCE of simplicity along the
  trajectory, needed to use the Fiedler instance on an interval, is not addressed; the Fiedler theorem is pointwise
  in `t`. The identity `∂_eλ₂ = (f_i − f_j)²` is used only through `simpleFiedlerEdgeEigenbranch_derivative`.
  (d) SIMPLICITY IS ESSENTIAL: at a repeated eigenvalue the edge gap is not canonical
  (`FiedlerEdgeIntegrity.equalWeightK3_repeatedFiedler_edgeGap_not_unique`, proven). (e) Do not infer that the premise
  holds along real pruning trajectories: EXP-LT-218 (parent repo `journal/theory/2026-09-03-exp-lt-218-kbulk-fss-
  noconverge.md`) measured the Fiedler channel degenerating to the disconnected-graph fallback in 1249 of 1250 calls.
- `U` is not claimed convex anywhere (no result here needs it), and `r < 0` is admitted wherever only `r ≠ 0` is
  assumed; these are the two P3 documentation notes of the LMHYP-0044 review (Decision 73082ce6).
- All scope limits of `JointCoherenceAscent.lean` still apply: phase-only units, identical frequencies, deterministic
  flow, relaxation (bounded) capital, not the canon composite `C = I_φ·ρ`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.FiedlerEdgeIntegrity

namespace Foundation.Rung0
open Foundation.Meta

namespace JointCoherenceAscent

noncomputable section

variable {n m : ℕ}

/-! ### 1. Positivity invariance -/

/-- `0 < R₀(k) < k` for `k > 0` (`R₀/k < 1 − R₀² ≤ 1` by `Bessel.R0_deriv_pos`). -/
theorem R0_pos_lt_self (k : ℝ) (hk : 0 < k) : 0 < Bessel.R0 k ∧ Bessel.R0 k < k := by
  have hR : 0 < Bessel.R0 k := div_pos (Bessel.I1_pos k hk) (Bessel.I0_pos k)
  refine ⟨hR, ?_⟩
  have h := Bessel.R0_deriv_pos k hk
  have h1 : Bessel.R0 k / k < 1 := by nlinarith [sq_nonneg (Bessel.R0 k)]
  rwa [div_lt_one hk] at h1

/-- The bulk drift is bounded below linearly on positive couplings: `clrDrift η r c k ≥ −η(1 + 2/r)·k`
for `|c| ≤ 1`, `η ≥ 0`, `k > 0` (any `r`; the physical case is `r > 0`). -/
theorem clrDrift_ge_neg_mul (η r c k : ℝ) (hη : 0 ≤ η) (hc : |c| ≤ 1) (hk : 0 < k) :
    -(η * (1 + 2 / r)) * k ≤ clrDrift η r c k := by
  obtain ⟨hR0, hRk⟩ := R0_pos_lt_self k hk
  have hc1 : -1 ≤ c := by linarith [neg_abs_le c]
  have hcR : -k ≤ c * Bessel.R0 k := by nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ c + 1) hR0.le]
  have heq : -(η * (1 + 2 / r)) * k = η * (-k - 2 * k / r) := by ring
  unfold clrDrift
  rw [heq]
  exact mul_le_mul_of_nonneg_left (by linarith) hη

/-- **Linear-barrier positivity.** If `k̇ ≥ −λ·k` wherever `k > 0` on `[0,T]` and `k 0 > 0`, then
`k t ≥ k 0 · e^{−(λ+1)t}` on `[0,T]` (strict barrier `B(s) = −k 0 · e^{−(λ+1)s}` for `−k`). -/
theorem pos_of_linear_barrier (lam T : ℝ) (k kd : ℝ → ℝ)
    (hk : ∀ s ∈ Set.Icc 0 T, HasDerivAt k (kd s) s)
    (hkd : ∀ s ∈ Set.Icc 0 T, 0 < k s → -lam * k s ≤ kd s)
    (h0 : 0 < k 0) :
    ∀ t ∈ Set.Icc 0 T, k 0 * Real.exp (-(lam + 1) * t) ≤ k t := by
  have hcont : ContinuousOn (fun s => -k s) (Set.Icc 0 T) :=
    fun s hs => (hk s hs).continuousAt.neg.continuousWithinAt
  have hf' : ∀ x ∈ Set.Ico 0 T, HasDerivWithinAt (fun s => -k s) (-kd x) (Set.Ici x) x :=
    fun x hx => (hk x (Set.Ico_subset_Icc_self hx)).neg.hasDerivWithinAt
  have hB : ∀ x, HasDerivAt (fun s => -(k 0 * Real.exp (-(lam + 1) * s)))
      ((lam + 1) * (k 0 * Real.exp (-(lam + 1) * x))) x := by
    intro x
    have h1 : HasDerivAt (fun s => -(lam + 1) * s) (-(lam + 1) * 1) x :=
      (hasDerivAt_id' x).const_mul (-(lam + 1))
    have := ((h1.exp).const_mul (k 0)).neg
    convert this using 1
    ring
  have key := image_le_of_deriv_right_lt_deriv_boundary hcont hf'
    (B := fun s => -(k 0 * Real.exp (-(lam + 1) * s))) (by simp) hB (fun x hx hfx => by
      have hkx : k x = k 0 * Real.exp (-(lam + 1) * x) := by linarith
      have hP : 0 < k 0 * Real.exp (-(lam + 1) * x) := mul_pos h0 (Real.exp_pos _)
      have hbound := hkd x (Set.Ico_subset_Icc_self hx) (hkx ▸ hP)
      rw [hkx] at hbound
      nlinarith)
  intro t ht
  have := key ht
  linarith

/-- **Sharp rate once positive.** If `k > 0` on `[0,T]` and `k̇ ≥ −λ·k` there, then `k t ≥ k 0 · e^{−λt}`
(`e^{λs}·k(s)` is non-decreasing). -/
theorem lower_bound_of_linear_barrier (lam T : ℝ) (k kd : ℝ → ℝ)
    (hk : ∀ s ∈ Set.Icc 0 T, HasDerivAt k (kd s) s)
    (hpos : ∀ s ∈ Set.Icc 0 T, 0 < k s)
    (hkd : ∀ s ∈ Set.Icc 0 T, 0 < k s → -lam * k s ≤ kd s) :
    ∀ t ∈ Set.Icc 0 T, k 0 * Real.exp (-lam * t) ≤ k t := by
  have hB : ∀ x ∈ Set.Icc 0 T, HasDerivAt (fun s => Real.exp (lam * s) * k s)
      (Real.exp (lam * x) * (lam * k x + kd x)) x := by
    intro x hx
    have h1 : HasDerivAt (fun s => lam * s) (lam * 1) x := (hasDerivAt_id' x).const_mul lam
    have := (h1.exp).mul (hk x hx)
    convert this using 1
    ring
  have key := image_le_of_deriv_right_le_deriv_boundary (f := fun _ => k 0) (f' := fun _ => 0)
    continuousOn_const (fun x _ => (hasDerivAt_const x (k 0)).hasDerivWithinAt)
    (B := fun s => Real.exp (lam * s) * k s) (B' := fun x => Real.exp (lam * x) * (lam * k x + kd x))
    (by simp) (fun x hx => (hB x hx).continuousAt.continuousWithinAt)
    (fun x hx => (hB x (Set.Ico_subset_Icc_self hx)).hasDerivWithinAt)
    (fun x hx => by
      have hx' := Set.Ico_subset_Icc_self hx
      have := hkd x hx' (hpos x hx')
      exact mul_nonneg (Real.exp_pos _).le (by linarith))
  intro t ht
  have h := key ht
  calc k 0 * Real.exp (-lam * t) ≤ (Real.exp (lam * t) * k t) * Real.exp (-lam * t) :=
        mul_le_mul_of_nonneg_right h (Real.exp_pos _).le
    _ = k t := by
        rw [mul_comm (Real.exp _) (k t), mul_assoc, ← Real.exp_add]
        simp

/-- **Positivity invariance for bulk-CLR supersolutions.** A coupling whose velocity is at least the bulk drift
wherever it is positive (`|c| ≤ 1`, `η ≥ 0`; no condition on `r`), started positive, stays positive on `[0,T]` with
`k t ≥ k 0 · e^{−η(1+2/r)t}`. -/
theorem clr_supersolution_pos (η r T : ℝ) (hη : 0 ≤ η) (c k kd : ℝ → ℝ)
    (hc : ∀ s ∈ Set.Icc 0 T, |c s| ≤ 1)
    (hk : ∀ s ∈ Set.Icc 0 T, HasDerivAt k (kd s) s)
    (hkd : ∀ s ∈ Set.Icc 0 T, 0 < k s → clrDrift η r (c s) (k s) ≤ kd s)
    (h0 : 0 < k 0) :
    ∀ t ∈ Set.Icc 0 T, 0 < k t ∧ k 0 * Real.exp (-(η * (1 + 2 / r)) * t) ≤ k t := by
  have hlin : ∀ s ∈ Set.Icc 0 T, 0 < k s → -(η * (1 + 2 / r)) * k s ≤ kd s :=
    fun s hs hks => (clrDrift_ge_neg_mul η r (c s) (k s) hη (hc s hs) hks).trans (hkd s hs hks)
  have hpos : ∀ s ∈ Set.Icc 0 T, 0 < k s := fun s hs =>
    lt_of_lt_of_le (mul_pos h0 (Real.exp_pos _)) (pos_of_linear_barrier _ T k kd hk hlin h0 s hs)
  exact fun t ht => ⟨hpos t ht, lower_bound_of_linear_barrier _ T k kd hk hpos hlin t ht⟩

/-- **Positivity invariance of the bulk CLR.** `k̇ = clrDrift η r c k` with `|c| ≤ 1`, `η ≥ 0` and
`k 0 > 0` keeps `k t > 0` on `[0,T]`, with `k t ≥ k 0 · e^{−η(1+2/r)t}`. -/
theorem clr_coupling_pos (η r T : ℝ) (hη : 0 ≤ η) (c k : ℝ → ℝ)
    (hc : ∀ s ∈ Set.Icc 0 T, |c s| ≤ 1)
    (hk : ∀ s ∈ Set.Icc 0 T, HasDerivAt k (clrDrift η r (c s) (k s)) s)
    (h0 : 0 < k 0) :
    ∀ t ∈ Set.Icc 0 T, 0 < k t ∧ k 0 * Real.exp (-(η * (1 + 2 / r)) * t) ≤ k t :=
  clr_supersolution_pos η r T hη c k _ hc hk (fun _ _ _ => le_rfl) h0

/-- **Joint coherence ascent on an interval, positivity discharged.** Along the joint A_φ + bulk A_K trajectory on
`[0,T]` with `η ≥ 0`, `r ≠ 0` and positive initial couplings, every coupling stays positive and the free coherence
capital is monotone on `[0,T]`. -/
theorem joint_coherence_ascent_on_interval (g : BondGraph n m) (η r T : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (h0 : ∀ e, 0 < k 0 e)
    (hφ : ∀ s ∈ Set.Icc 0 T, ∀ i, HasDerivAt (fun s' => φ s' i) (-phaseGrad g (φ s) (k s) i) s)
    (hk : ∀ s ∈ Set.Icc 0 T, ∀ e,
      HasDerivAt (fun s' => k s' e) (clrDrift η r (Real.cos (bondDiff g (φ s) e)) (k s e)) s) :
    (∀ t ∈ Set.Icc 0 T, ∀ e, 0 < k t e) ∧
      MonotoneOn (fun s => freeCapital g r (φ s) (k s)) (Set.Icc 0 T) := by
  have hpos : ∀ t ∈ Set.Icc 0 T, ∀ e, 0 < k t e := fun t ht e =>
    (clr_coupling_pos η r T hη (fun s => Real.cos (bondDiff g (φ s) e)) (fun s => k s e)
      (fun s _ => Real.abs_cos_le_one _) (fun s hs => hk s hs e) (h0 e) t ht).1
  refine ⟨hpos, ?_⟩
  have hasc := fun t (ht : t ∈ Set.Icc 0 T) =>
    joint_coherence_ascent g η r hη hr φ k t (hpos t ht) (hφ t ht) (hk t ht)
  refine monotoneOn_of_deriv_nonneg (convex_Icc 0 T)
    (fun x hx => (hasc x hx).1.continuousAt.continuousWithinAt) ?_ ?_
  · rw [interior_Icc]
    exact fun x hx => (hasc x (Set.Ioo_subset_Icc_self hx)).1.differentiableAt.differentiableWithinAt
  · rw [interior_Icc]
    exact fun x hx => (hasc x (Set.Ioo_subset_Icc_self hx)).2

/-! ### 2. The structural term in the matched metric -/

/-- **Energy rate for an arbitrary coupling velocity.** With the phases on the Kuramoto flow and any coupling
velocity `k̇ = kd`, `d/dt(H + ΣU) = −Σ_i (∂H/∂φ_i)² + Σ_e (U′(k_e) − cos Δφ_e)·kd_e`. -/
theorem joint_energy_rate (g : BondGraph n m) (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (U u : ℝ → ℝ) (kd : Fin m → ℝ) (t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (kd e) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e)) :
    HasDerivAt (fun s => energy g (φ s) (k s) + ∑ e, U (k s e))
      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) +
        ∑ e, (u (k t e) - Real.cos (bondDiff g (φ t) e)) * kd e) t := by
  set φd : Fin n → ℝ := fun i => -phaseGrad g (φ t) (k t) i with hφd
  have hbond : ∀ e, HasDerivAt (fun s => k s e * Real.cos (bondDiff g (φ s) e))
      (kd e * Real.cos (bondDiff g (φ t) e) +
        k t e * (-Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e)))) t := by
    intro e
    have hd : HasDerivAt (fun s => bondDiff g (φ s) e) (φd (g.src e) - φd (g.dst e)) t :=
      (hφ (g.src e)).sub (hφ (g.dst e))
    have hc : HasDerivAt (fun s => Real.cos (bondDiff g (φ s) e))
        (-Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e))) t := by
      exact (Real.hasDerivAt_cos (bondDiff g (φ t) e)).comp t hd
    exact (hk e).mul hc
  have hE : HasDerivAt (fun s => energy g (φ s) (k s))
      (-∑ e, (kd e * Real.cos (bondDiff g (φ t) e) +
        k t e * (-Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e))))) t := by
    have := (HasDerivAt.sum (u := Finset.univ) (fun e _ => hbond e)).neg
    unfold energy
    convert this using 1
    funext s
    simp
  have hUs : HasDerivAt (fun s => ∑ e, U (k s e)) (∑ e, u (k t e) * kd e) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hU e).comp t (hk e))
    convert this using 1
    funext s
    simp
  refine (hE.add hUs).congr_deriv ?_
  have hswap := sum_mul_phaseGrad g (φ t) φd (k t)
  have hphase : ∑ e, k t e * Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e)) =
      -∑ i, phaseGrad g (φ t) (k t) i ^ 2 := by
    rw [← hswap, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [hφd]; ring
  have hsplit : -∑ e, (kd e * Real.cos (bondDiff g (φ t) e) +
        k t e * (-Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e)))) +
      ∑ e, u (k t e) * kd e =
      ∑ e, (u (k t e) - Real.cos (bondDiff g (φ t) e)) * kd e +
        ∑ e, k t e * Real.sin (bondDiff g (φ t) e) * (φd (g.src e) - φd (g.dst e)) := by
    rw [← Finset.sum_neg_distrib, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    ring
  rw [hsplit, hphase]
  ring

/-- A continuous linear functional on `Fin m → ℝ` is the sum of its coordinate partials:
`L v = Σ_e v_e · L(δ_e)`. -/
theorem clm_apply_eq_sum_partials (L : (Fin m → ℝ) →L[ℝ] ℝ) (v : Fin m → ℝ) :
    L v = ∑ e, v e * L (Pi.single e 1) := by
  conv_lhs => rw [← Finset.univ_sum_single v]
  rw [map_sum]
  refine Finset.sum_congr rfl fun e _ => ?_
  have hs : (Pi.single e (v e) : Fin m → ℝ) = v e • (Pi.single e (1 : ℝ) : Fin m → ℝ) := by
    ext j
    by_cases hj : j = e
    · subst hj; simp
    · simp [hj]
  rw [hs, map_smul, smul_eq_mul]

/-- **Structural dissipation identity (matched metric).** Phases on the Kuramoto flow; couplings on
`k̇_e = −m_e (u(k_e) − cos Δφ_e − β ∂_eΛ)` where `∂_eΛ = L(δ_e)` and `Λ` is Fréchet differentiable at `k(t)` with
derivative `L`. Then `d/dt(H + ΣU − βΛ) = −‖∂H/∂φ‖² − Σ_e m_e (u(k_e) − cos Δφ_e − β ∂_eΛ)²` exactly. -/
theorem joint_dissipation_structural (g : BondGraph n m) (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (U u mob : ℝ → ℝ) (Λ : (Fin m → ℝ) → ℝ) (L : (Fin m → ℝ) →L[ℝ] ℝ) (β t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (u (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1))) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e))
    (hΛ : HasFDerivAt Λ L (k t)) :
    HasDerivAt (fun s => energy g (φ s) (k s) + ∑ e, U (k s e) - β * Λ (k s))
      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -
        ∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) ^ 2) t := by
  set kd : Fin m → ℝ := fun e =>
    -(mob (k t e)) * (u (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) with hkd
  have hE := joint_energy_rate g φ k U u kd t hφ hk hU
  have hkvec : HasDerivAt k kd t := hasDerivAt_pi.2 hk
  have hΛt : HasDerivAt (fun s => Λ (k s)) (L kd) t := hΛ.comp_hasDerivAt t hkvec
  refine (hE.sub (hΛt.const_mul β)).congr_deriv ?_
  have hmul : β * L kd = ∑ e, β * (kd e * L (Pi.single e 1)) := by
    rw [clm_apply_eq_sum_partials L kd, Finset.mul_sum]
  have hsum : ∑ e, (u (k t e) - Real.cos (bondDiff g (φ t) e)) * kd e -
      ∑ e, β * (kd e * L (Pi.single e 1)) =
      -∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) ^ 2 := by
    rw [← Finset.sum_sub_distrib, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    simp only [hkd]
    ring
  linarith [hmul, hsum]

/-- **Structural descent.** With nonnegative mobilities, `H + ΣU − βΛ` is non-increasing along the joint flow. -/
theorem joint_descent_structural (g : BondGraph n m) (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (U u mob : ℝ → ℝ) (Λ : (Fin m → ℝ) → ℝ) (L : (Fin m → ℝ) →L[ℝ] ℝ) (β t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (u (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1))) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e))
    (hΛ : HasFDerivAt Λ L (k t))
    (hmob : ∀ e, 0 ≤ mob (k t e)) :
    deriv (fun s => energy g (φ s) (k s) + ∑ e, U (k s e) - β * Λ (k s)) t ≤ 0 := by
  rw [(joint_dissipation_structural g φ k U u mob Λ L β t hφ hk hU hΛ).deriv]
  have h1 : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, mob (k t e) *
      (u (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (hmob e) (sq_nonneg _)
  linarith

/-- The structural CLR drift in the matched metric: the bulk drift plus the structural gradient carried by the SAME
mobility `ηR₀(k)`: `clrDrift η r c k + β·ηR₀(k)·dΛ`. -/
def structuralDrift (η r β c k dΛ : ℝ) : ℝ := clrDrift η r c k + β * clrMobility η k * dΛ

/-- The structural drift is the mobility-weighted gradient of `H + ΣU − βΛ`:
`structuralDrift = −ηR₀(k)·(U′(k) − c − β dΛ)` for `k > 0`, `r ≠ 0`. -/
theorem structuralDrift_eq_mobility_form (η r β c k dΛ : ℝ) (hk : 0 < k) (hr : r ≠ 0) :
    structuralDrift η r β c k dΛ = -(clrMobility η k) * (clrCostSlope r k - c - β * dΛ) := by
  unfold structuralDrift
  rw [clrDrift_eq_mobility_form η r c k hk hr]
  ring

/-- Structural coherence capital `𝒞_β = Σ_e k_e cos Δφ_e − Σ_e U(k_e) + β Λ(k)`. -/
def structuralCapital (g : BondGraph n m) (r β : ℝ) (Λ : (Fin m → ℝ) → ℝ) (φ : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  freeCapital g r φ k + β * Λ k

/-- **STRUCTURAL COHERENCE ASCENT (matched metric).** Phases on A_φ; couplings on the bulk CLR plus a structural
gradient `β ∂_eΛ` carried by the bulk mobility `ηR₀(k_e)`. Along any trajectory with positive couplings, `η ≥ 0`,
`r ≠ 0`, and `Λ` Fréchet differentiable at `k(t)`, `𝒞_β = Σ k cos Δφ − ΣU + βΛ` has derivative
`‖∂H/∂φ‖² + Σ_e ηR₀(k_e)(U′(k_e) − cos Δφ_e − β ∂_eΛ)² ≥ 0`. -/
theorem structural_coherence_ascent (g : BondGraph n m) (η r β : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (Λ : (Fin m → ℝ) → ℝ) (L : (Fin m → ℝ) →L[ℝ] ℝ)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (structuralDrift η r β (Real.cos (bondDiff g (φ t) e)) (k t e) (L (Pi.single e 1))) t)
    (hΛ : HasFDerivAt Λ L (k t)) :
    HasDerivAt (fun s => structuralCapital g r β Λ (φ s) (k s))
        (∑ i, phaseGrad g (φ t) (k t) i ^ 2 +
          ∑ e, clrMobility η (k t e) *
            (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) ^ 2) t ∧
      0 ≤ deriv (fun s => structuralCapital g r β Λ (φ s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) *
        (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1))) t := by
    intro e
    rw [← structuralDrift_eq_mobility_form η r β _ _ _ (hpos e) hr]
    exact hk e
  have hU : ∀ e, HasDerivAt (clrCost r) (clrCostSlope r (k t e)) (k t e) :=
    fun e => clrCost_hasDerivAt r (k t e) (hpos e)
  have hG := joint_dissipation_structural g φ k (clrCost r) (clrCostSlope r) (clrMobility η) Λ L β t hφ hk' hU hΛ
  have hneg : HasDerivAt (fun s => structuralCapital g r β Λ (φ s) (k s))
      (∑ i, phaseGrad g (φ t) (k t) i ^ 2 +
        ∑ e, clrMobility η (k t e) *
          (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) ^ 2) t := by
    have := hG.neg
    convert this using 1
    · funext s; simp only [Pi.neg_apply]; unfold structuralCapital freeCapital energy; ring
    · ring
  refine ⟨hneg, ?_⟩
  rw [hneg.deriv]
  have h1 : 0 ≤ ∑ i, phaseGrad g (φ t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ e, clrMobility η (k t e) *
      (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

/-- **Positivity invariance with a nonnegative structural push.** With `β ≥ 0` and `dΛ ≥ 0` wherever `k > 0` (true
for the Fiedler sensitivity `(f_i − f_j)² ≥ 0`), the structural drift is a bulk supersolution, so a positive coupling
stays positive on `[0,T]` with `k t ≥ k 0 · e^{−η(1+2/r)t}`. -/
theorem structural_coupling_pos (η r β T : ℝ) (hη : 0 ≤ η) (hβ : 0 ≤ β) (c k d : ℝ → ℝ)
    (hc : ∀ s ∈ Set.Icc 0 T, |c s| ≤ 1)
    (hd : ∀ s ∈ Set.Icc 0 T, 0 ≤ d s)
    (hk : ∀ s ∈ Set.Icc 0 T, HasDerivAt k (structuralDrift η r β (c s) (k s) (d s)) s)
    (h0 : 0 < k 0) :
    ∀ t ∈ Set.Icc 0 T, 0 < k t ∧ k 0 * Real.exp (-(η * (1 + 2 / r)) * t) ≤ k t := by
  refine clr_supersolution_pos η r T hη c k _ hc hk (fun s hs hks => ?_) h0
  unfold structuralDrift
  have := mul_nonneg (mul_nonneg hβ (clrMobility_nonneg η (k s) hη hks)) (hd s hs)
  linarith

/-- **Structural coherence ascent on an interval.** With `β ≥ 0`, `Λ` Fréchet differentiable along the trajectory
with nonnegative partials `∂_eΛ ≥ 0`, positive initial couplings, `η ≥ 0`, `r ≠ 0`: couplings stay positive and
`𝒞_β` is monotone on `[0,T]`. -/
theorem structural_coherence_ascent_on_interval (g : BondGraph n m) (η r β T : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (hβ : 0 ≤ β) (Λ : (Fin m → ℝ) → ℝ) (L : ℝ → (Fin m → ℝ) →L[ℝ] ℝ)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
    (h0 : ∀ e, 0 < k 0 e)
    (hΛ : ∀ s ∈ Set.Icc 0 T, HasFDerivAt Λ (L s) (k s))
    (hdΛ : ∀ s ∈ Set.Icc 0 T, ∀ e, 0 ≤ L s (Pi.single e 1))
    (hφ : ∀ s ∈ Set.Icc 0 T, ∀ i, HasDerivAt (fun s' => φ s' i) (-phaseGrad g (φ s) (k s) i) s)
    (hk : ∀ s ∈ Set.Icc 0 T, ∀ e, HasDerivAt (fun s' => k s' e)
      (structuralDrift η r β (Real.cos (bondDiff g (φ s) e)) (k s e) (L s (Pi.single e 1))) s) :
    (∀ t ∈ Set.Icc 0 T, ∀ e, 0 < k t e) ∧
      MonotoneOn (fun s => structuralCapital g r β Λ (φ s) (k s)) (Set.Icc 0 T) := by
  have hpos : ∀ t ∈ Set.Icc 0 T, ∀ e, 0 < k t e := fun t ht e =>
    (structural_coupling_pos η r β T hη hβ (fun s => Real.cos (bondDiff g (φ s) e)) (fun s => k s e)
      (fun s => L s (Pi.single e 1)) (fun s _ => Real.abs_cos_le_one _) (fun s hs => hdΛ s hs e)
      (fun s hs => hk s hs e) (h0 e) t ht).1
  refine ⟨hpos, ?_⟩
  have hasc := fun t (ht : t ∈ Set.Icc 0 T) =>
    structural_coherence_ascent g η r β hη hr Λ (L t) φ k t (hpos t ht) (hφ t ht) (hk t ht) (hΛ t ht)
  refine monotoneOn_of_deriv_nonneg (convex_Icc 0 T)
    (fun x hx => (hasc x hx).1.continuousAt.continuousWithinAt) ?_ ?_
  · rw [interior_Icc]
    exact fun x hx => (hasc x (Set.Ioo_subset_Icc_self hx)).1.differentiableAt.differentiableWithinAt
  · rw [interior_Icc]
    exact fun x hx => (hasc x (Set.Ioo_subset_Icc_self hx)).2

/-! ### 3. Fiedler instance (conditional on a supplied simple eigenbranch) -/

/-- Symmetric vertex weights of a bond graph at couplings `k`:
`w i j = Σ_e k_e ([src e = i ∧ dst e = j] + [src e = j ∧ dst e = i])`. -/
def bondWeights (g : BondGraph n m) (k : Fin m → ℝ) (i j : Fin n) : ℝ :=
  ∑ e, k e * ((if g.src e = i ∧ g.dst e = j then (1 : ℝ) else 0) +
    (if g.src e = j ∧ g.dst e = i then (1 : ℝ) else 0))

theorem bondWeights_symm (g : BondGraph n m) (k : Fin m → ℝ) (i j : Fin n) :
    bondWeights g k i j = bondWeights g k j i := by
  unfold bondWeights
  refine Finset.sum_congr rfl fun e _ => ?_
  ring

theorem bondWeights_nonneg (g : BondGraph n m) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) (i j : Fin n) :
    0 ≤ bondWeights g k i j :=
  Finset.sum_nonneg fun e _ => mul_nonneg (hk e) (add_nonneg (by split_ifs <;> norm_num) (by split_ifs <;> norm_num))

/-- **Raising one bond is the one-edge Laplacian perturbation.** For a bond `e` with distinct endpoints, the bond
Laplacian at couplings `k + s·δ_e` is exactly `L(w(k)) + s·L_{src e, dst e}` in `FiedlerEdgeIntegrity.lean`'s
convention. So a `DifferentiableEdgeEigenbranchAt (bondWeights g k) (src e) (dst e)` is an eigenbranch along the
coupling coordinate `k_e`. -/
theorem bondWeights_edge_perturb (g : BondGraph n m) (k : Fin m → ℝ) (e : Fin m) (hloop : g.src e ≠ g.dst e)
    (s : ℝ) (x : Fin n → ℝ) (i : Fin n) :
    weightedLaplacianApply (bondWeights g (k + s • Pi.single e 1)) x i =
      edgePerturbedLaplacianApply (bondWeights g k) (g.src e) (g.dst e) s x i := by
  have hw : ∀ j, bondWeights g (k + s • Pi.single e 1) i j = bondWeights g k i j +
      s * ((if g.src e = i ∧ g.dst e = j then (1 : ℝ) else 0) +
        (if g.src e = j ∧ g.dst e = i then (1 : ℝ) else 0)) := by
    intro j
    unfold bondWeights
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, add_mul, Finset.sum_add_distrib]
    congr 1
    rw [Finset.sum_eq_single e]
    · simp
    · intro b _ hb; simp [hb]
    · simp
  unfold edgePerturbedLaplacianApply weightedLaplacianApply
  simp_rw [hw, add_mul, Finset.sum_add_distrib]
  congr 1
  simp_rw [mul_assoc, ← Finset.mul_sum]
  congr 1
  unfold edgeLaplacianApply
  simp_rw [add_mul, Finset.sum_add_distrib, ite_mul, one_mul, zero_mul]
  by_cases ha : i = g.src e
  · subst ha
    have hb : g.dst e ≠ g.src e := Ne.symm hloop
    simp [hb]
  · by_cases hb : i = g.dst e
    · subst hb
      simp [hloop, Ne.symm hloop]
    · have ha' : g.src e ≠ i := Ne.symm ha
      have hb' : g.dst e ≠ i := Ne.symm hb
      simp [ha, hb, ha', hb']

/-- **Fiedler sensitivity as a Fréchet partial.** If `Λ` is Fréchet differentiable at `k` with derivative `L`,
`(Λ(k), f)` is a simple Fiedler eigenpair of the bond Laplacian, and bond `e` (distinct endpoints) carries a supplied
normalized differentiable eigenbranch whose eigenvalue agrees with `Λ` near `s = 0` on the coordinate line
`k + s·δ_e`, then `∂_eΛ = L(δ_e) = (f_{src e} − f_{dst e})²`. The branch and the differentiability are PREMISES. -/
theorem fiedler_partial_eq_gap (g : BondGraph n m) (Λ : (Fin m → ℝ) → ℝ) (L : (Fin m → ℝ) →L[ℝ] ℝ)
    (k : Fin m → ℝ) (e : Fin m) (hloop : g.src e ≠ g.dst e) (f : Fin n → ℝ)
    (hF : IsSimpleFiedlerEigenpair (bondWeights g k) (Λ k) f)
    (hΛ : HasFDerivAt Λ L k)
    (branch : DifferentiableEdgeEigenbranchAt (bondWeights g k) (g.src e) (g.dst e))
    (hbranch : branch.lambda =ᶠ[nhds 0] fun s => Λ (k + s • Pi.single e 1))
    (hnorm : ∑ i, (branch.v 0 i) ^ 2 = 1) :
    L (Pi.single e 1) = (f (g.src e) - f (g.dst e)) ^ 2 := by
  have hpath : HasDerivAt (fun s : ℝ => k + s • (Pi.single e 1 : Fin m → ℝ))
      ((1 : ℝ) • (Pi.single e 1 : Fin m → ℝ)) 0 :=
    ((hasDerivAt_id' (0 : ℝ)).smul_const (Pi.single e 1 : Fin m → ℝ)).const_add k
  have hΛ0 : HasFDerivAt Λ L (k + (0 : ℝ) • (Pi.single e 1 : Fin m → ℝ)) := by simpa using hΛ
  have hline : HasDerivAt (fun s : ℝ => Λ (k + s • (Pi.single e 1 : Fin m → ℝ))) (L (Pi.single e 1)) 0 := by
    have := hΛ0.comp_hasDerivAt (0 : ℝ) hpath
    rw [one_smul] at this
    exact this
  have hdot : branch.lambdaDot = L (Pi.single e 1) :=
    branch.lambda_hasDerivAt.unique (hline.congr_of_eventuallyEq hbranch)
  have hlam0 : branch.lambda 0 = Λ k := by rw [hbranch.eq_of_nhds]; simp
  rw [← hdot]
  exact simpleFiedlerEdgeEigenbranch_derivative (bondWeights g k) (g.src e) (g.dst e) hloop (Λ k) f hF
    branch hlam0 hnorm

/-- **FIEDLER COHERENCE ASCENT (conditional).** Take `Λ = λ₂` in the sense of the premises of `fiedler_partial_eq_gap`
at time `t` (simple Fiedler eigenpair `(Λ(k t), f)`, Fréchet derivative `L`, and a supplied normalized eigenbranch per
bond consistent with `Λ`). If the couplings follow the matched-metric Fiedler drift
`k̇_e = clrDrift η r (cos Δφ_e) k_e + β·ηR₀(k_e)·(f_{src e} − f_{dst e})²`, then
`𝒞_β = Σ k cos Δφ − ΣU + βλ₂` has nonnegative derivative at `t`. -/
theorem fiedler_coherence_ascent (g : BondGraph n m) (η r β : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (Λ : (Fin m → ℝ) → ℝ) (L : (Fin m → ℝ) →L[ℝ] ℝ)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hloop : ∀ e, g.src e ≠ g.dst e) (f : Fin n → ℝ)
    (hF : IsSimpleFiedlerEigenpair (bondWeights g (k t)) (Λ (k t)) f)
    (hΛ : HasFDerivAt Λ L (k t))
    (branch : ∀ e, DifferentiableEdgeEigenbranchAt (bondWeights g (k t)) (g.src e) (g.dst e))
    (hbranch : ∀ e, (branch e).lambda =ᶠ[nhds 0] fun s => Λ (k t + s • Pi.single e 1))
    (hnorm : ∀ e, ∑ i, ((branch e).v 0 i) ^ 2 = 1)
    (hpos : ∀ e, 0 < k t e)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (structuralDrift η r β (Real.cos (bondDiff g (φ t) e)) (k t e) ((f (g.src e) - f (g.dst e)) ^ 2)) t) :
    HasDerivAt (fun s => structuralCapital g r β Λ (φ s) (k s))
        (∑ i, phaseGrad g (φ t) (k t) i ^ 2 +
          ∑ e, clrMobility η (k t e) *
            (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e) - β * (f (g.src e) - f (g.dst e)) ^ 2) ^ 2) t ∧
      0 ≤ deriv (fun s => structuralCapital g r β Λ (φ s) (k s)) t := by
  have hgap : ∀ e, L (Pi.single e 1) = (f (g.src e) - f (g.dst e)) ^ 2 := fun e =>
    fiedler_partial_eq_gap g Λ L (k t) e (hloop e) f hF hΛ (branch e) (hbranch e) (hnorm e)
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (structuralDrift η r β (Real.cos (bondDiff g (φ t) e)) (k t e) (L (Pi.single e 1))) t := by
    intro e; rw [hgap e]; exact hk e
  have h := structural_coherence_ascent g η r β hη hr Λ L φ k t hpos hφ hk' hΛ
  simp only [hgap] at h
  exact h

/-! ### Node records -/

def node_clr_coupling_pos : NodeMeta :=
  { decl := ``clr_coupling_pos, rung := 0, kind := .proven, root := .rooted,
    title := "Bulk CLR positivity invariance: |c|≤1, η≥0, r>0, k(0)>0 ⇒ k(t) ≥ k(0)e^{−η(1+2/r)t} > 0 on [0,T] (discharges hpos of joint_coherence_ascent)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (joint form; positivity hypothesis)" }

def node_joint_coherence_ascent_on_interval : NodeMeta :=
  { decl := ``joint_coherence_ascent_on_interval, rung := 0, kind := .proven, root := .rooted,
    title := "Joint coherence ascent on [0,T] with positivity discharged: positive initial couplings stay positive and free capital Σk cosΔφ − ΣU(k) is monotone",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (non-circular joint form; scope: bulk channel, a≡1, deterministic)" }

def node_joint_dissipation_structural : NodeMeta :=
  { decl := ``joint_dissipation_structural, rung := 0, kind := .proven, root := .rooted,
    title := "Structural dissipation (matched metric): k̇ = −m(U′ − c − β∂Λ) gives d/dt(H + ΣU − βΛ) = −‖∂H/∂φ‖² − Σ m(U′ − c − β∂Λ)² for Fréchet-differentiable Λ",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3 (Fiedler/structural channel), §4 Theorem L" }

def node_structural_coherence_ascent : NodeMeta :=
  { decl := ``structural_coherence_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "Structural coherence ascent: bulk CLR + β·ηR₀(k)·∂Λ (same mobility) makes Σk cosΔφ − ΣU + βΛ non-decreasing (abstract Λ, positive couplings)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3–§4 (structural channel in the matched metric)" }

def node_fiedler_coherence_ascent : NodeMeta :=
  { decl := ``fiedler_coherence_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "Fiedler coherence ascent, CONDITIONAL: given a simple Fiedler pair, Fréchet-differentiable λ₂ and supplied eigenbranches, the drift CLR + β·ηR₀(k)(f_i−f_j)² ascends Σk cosΔφ − ΣU + βλ₂",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3 (Fiedler channel); FiedlerEdgeIntegrity.lean (Hellmann–Feynman); branch existence open" }

end

end JointCoherenceAscent

end Foundation.Rung0
