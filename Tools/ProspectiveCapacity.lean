/-
Universal Prospective Capacity & Recovery-Speed Laws for bulk CliffordCLR.

All recent single-latch studies (partner-choice through viable-alternatives) specialized
bulk CLR to `η = 1/2`, `r = 6`, `M = 2`, where `4/r = 2/3` forces single-threaded dynamics.
Here we lift both `InactiveLinkBudget.lean` and `SharedContact.lean` to arbitrary
`η > 0`, `r > 0`, budget `B > 0`, and `M ≥ 1` competing links, proving the exact
two-sided phase-transition thresholds directly from `Foundation.Rung0_Substrate.SettledLattice`:

1. **General Recovery-Speed Asymmetry (`r = 8` flip):**
   - `idle_log_rate`: at `c = 0`, `K̇/K = -2η/r`.
   - `active_log_rate_lt`: at `c ≤ 1`, `K̇/K < η(1/2 - 2/r)`.
   - `recovery_budget_general`: over idle duration `a` followed by active duration `≤ b` (`r ≥ 4`),
     `K(T) ≤ K(0) * exp(-(2η/r)a + η(1/2 - 2/r)b)`.
   - `strict_loss_within_ratio`: for `a > 0`, `r > 4`, `(r - 4)(T - a) ≤ 4a`, strictly `K(T) < K(0)`.
   - `growth_bound_beats_decay_iff`: the active log-growth ceiling strictly exceeds idle decay
     magnitude IFF `r > 8`.
   - `active_growth_beats_idle_near_zero`: sharp converse — whenever `r > 8` and `8/r < c`
     (in particular `c = 1`), there is a nonempty band `(0, δ)` where instantaneous active
     log-growth STRICTLY exceeds `2η/r`.

2. **Multi-Pathway Prospective Capacity Law (`4M < B * r`, unit budget `M < r/4`):**
   - `shared_response_fin`, `shared_log_product_rate_lt`: for `M ≥ 1` links sharing budget
     `∑ g_i ≤ B` (`B > 0`, `c_i ≤ g_i`, `0 ≤ g_i`),
     `∑ (fundedDrift / K_i) < η(B/2 - 2M/r) + ∑ P_i / (2 E_i)`.
   - `shared_product_endpoint`, `shared_product_unfunded`: integrating over `(0, T)` gives
     `∏ K_i(T) < (∏ K_i(0)) * exp(η(B/2 - 2M/r)T)` when unfunded.
     For `r ≤ 4M/B` (unit budget `r ≤ 4M`), the product strictly decays over every `T > 0`.
   - `shared_required_draw`: below/at capacity (`r ≤ 4M/B`), holding storage `E_i = b_i K_i²/r ≥ f`
     without product loss over `[0, T]` strictly requires external work
     `W(T) - W(0) > 2ηf(2M/r - B/2)T`.
   - `simultaneous_equilibria_iff`: `M ≥ 1` branches sharing budget `B > 0` admit simultaneous
     strictly positive resting couplings `K_i* > 0` (with zero external power) **IF AND ONLY IF**
     `4M < B * r` (for unit budget `B = 1`: `r > 4M`).

3. **Dominant Bridge + Whisper-Quiet Self-Sustaining Probes (`r > 4M`):**
   - `whisper_probe_exists`: for any `r > 0`, any probe share cap `B_p > 4/r`, and any target
     coupling cap `ε > 0`, there exist `c_p ∈ (4/r, B_p)` and `K_p ∈ (0, ε)` with
     `clrDrift η r c_p K_p = 0`.
   - `dominant_plus_whisper_probes`: whenever `M ≥ 2` and `r > 4M`, for ANY dominant share
     `c_dom ∈ (4/r, 1 - 4(M-1)/r)` and ANY probe coupling cap `ε > 0`, a hub can sustain
     1 heavy dominant equilibrium `K_dom* > 0` and `M - 1` strictly positive self-sustaining
     probes `0 < K_probe* < ε` strictly inside unit total budget (`c_dom + (M-1)c_probe < 1`)
     with ZERO external standby power.

HONEST SCOPE:
- Continuous-time bulk CLR (`Foundation.Rung0.clrDrift`) on individual and budget-coupled bonds.
- Does not certify numerical integrators, phase-wave propagation, or whole-graph Coherence Capital.
-/
import Foundation.Rung0_Substrate.SettledLattice

set_option autoImplicit false
noncomputable section
namespace ProspectiveCapacity

open Foundation Foundation.Rung0 Set Filter Topology

/-! ## Section 1: General Recovery-Speed Asymmetry (`r = 8` threshold) -/

section RecoveryAsymmetry

variable {η r c k a b l u T : ℝ} {K C : ℝ → ℝ}

/-- Idle logarithmic decay rate of bulk CLR is `-2η/r`. -/
theorem idle_log_rate (hr : r ≠ 0) (hk : k ≠ 0) :
    clrDrift η r 0 k / k = -(2 * η / r) := by
  unfold clrDrift
  field_simp [hr, hk]
  ring

/-- Active logarithmic growth rate is strictly below `η(1/2 - 2/r)` for `η > 0`, `k > 0`, `c ≤ 1`. -/
theorem active_log_rate_lt (hη : 0 < η) (hk : 0 < k) (hc : c ≤ 1) :
    clrDrift η r c k / k < η * (1 / 2 - 2 / r) := by
  have hRpos := JointCoherenceConvergence.R0_pos_of_pos k hk
  have hRlt := SettledLattice.R0_lt_half hk
  have hcR : c * Bessel.R0 k ≤ Bessel.R0 k := mul_le_of_le_one_left hRpos.le hc
  have hdrift : clrDrift η r c k < η * (1 / 2 - 2 / r) * k := by
    unfold clrDrift
    have hinner : c * Bessel.R0 k - 2 * k / r < (1 / 2 - 2 / r) * k := by
      have : 2 * k / r = (2 / r) * k := by ring
      linarith
    have := mul_lt_mul_of_pos_left hinner hη
    linarith
  exact (div_lt_iff₀ hk).mpr hdrift

/-- A positive continuous CLR trajectory on `[l, u]`. -/
structure Window (η r : ℝ) (K C : ℝ → ℝ) (l u : ℝ) : Prop where
  cont : ContinuousOn K (Icc l u)
  pos : ∀ t ∈ Icc l u, 0 < K t
  flow : ∀ t ∈ Ioo l u, HasDerivAt K (clrDrift η r (C t) (K t)) t

theorem window_log_mvt (w : Window η r K C l u) (hlt : l < u) :
    ∃ t ∈ Ioo l u, clrDrift η r (C t) (K t) / K t =
      (Real.log (K u) - Real.log (K l)) / (u - l) :=
  exists_hasDerivAt_eq_slope (fun t => Real.log (K t))
    (fun t => clrDrift η r (C t) (K t) / K t) hlt
    (w.cont.log fun t ht => (w.pos t ht).ne')
    (fun t ht => (w.flow t ht).log (w.pos t (Ioo_subset_Icc_self ht)).ne')

theorem idle_log_change (hr : r ≠ 0) (w : Window η r K (fun _ => 0) l u) (hle : l ≤ u) :
    Real.log (K u) - Real.log (K l) = -(2 * η / r) * (u - l) := by
  rcases hle.eq_or_lt with rfl | hlt
  · simp
  obtain ⟨t, ht, hslope⟩ := window_log_mvt w hlt
  have hkp := w.pos t (Ioo_subset_Icc_self ht)
  have hrate : clrDrift η r 0 (K t) / K t = -(2 * η / r) := idle_log_rate hr hkp.ne'
  have hdiv := (div_eq_iff (sub_pos.mpr hlt).ne').mp (hslope.symm.trans hrate)
  linarith

theorem active_log_change_lt (hη : 0 < η) (w : Window η r K C l u) (hlt : l < u)
    (hc : ∀ t ∈ Ioo l u, C t ≤ 1) :
    Real.log (K u) - Real.log (K l) < η * (1 / 2 - 2 / r) * (u - l) := by
  obtain ⟨t, ht, hslope⟩ := window_log_mvt w hlt
  have hkp := w.pos t (Ioo_subset_Icc_self ht)
  have hlt_rate := active_log_rate_lt (r := r) hη hkp (hc t ht)
  rw [hslope, div_lt_iff₀ (sub_pos.mpr hlt)] at hlt_rate
  exact hlt_rate

/-- General idle-then-active budget bound for arbitrary `η > 0`, `r ≥ 4`.
Specializing `η = 1/2, r = 6` recovers `K(T) ≤ K(0) * exp(-a/6 + b/12)`. -/
theorem recovery_budget_general (hη : 0 < η) (hr4 : 4 ≤ r)
    (idle : Window η r K (fun _ => 0) 0 a) (active : Window η r K C a T)
    (ha : 0 ≤ a) (ht : a ≤ T) (hb : T - a ≤ b)
    (hc : ∀ t ∈ Ioo a T, C t ≤ 1) :
    K T ≤ K 0 * Real.exp (-(2 * η / r) * a + η * (1 / 2 - 2 / r) * b) := by
  have hr : 0 < r := by linarith
  have hi := idle_log_change hr.ne' idle ha
  have hcoef : 0 ≤ η * (1 / 2 - 2 / r) := by
    apply mul_nonneg hη.le
    rw [sub_nonneg, div_le_iff₀ hr]
    linarith
  have hg : Real.log (K T) - Real.log (K a) ≤ η * (1 / 2 - 2 / r) * (T - a) := by
    rcases ht.eq_or_lt with rfl | hlt
    · simp
    exact (active_log_change_lt hη active hlt hc).le
  have hgb : η * (1 / 2 - 2 / r) * (T - a) ≤ η * (1 / 2 - 2 / r) * b :=
    mul_le_mul_of_nonneg_left hb hcoef
  have hlog : Real.log (K T) ≤ Real.log (K 0) + (-(2 * η / r) * a + η * (1 / 2 - 2 / r) * b) := by
    linarith
  have hexp := Real.exp_le_exp.mpr hlog
  rw [Real.exp_log (active.pos T (right_mem_Icc.mpr ht)), Real.exp_add,
      Real.exp_log (idle.pos 0 (left_mem_Icc.mpr ha))] at hexp
  exact hexp

/-- Strict loss whenever `a > 0`, `r > 4`, and `(r - 4)(T - a) ≤ 4a`.
At `r = 6`, this reduces to `T - a ≤ 2a` (the `2×` recovery penalty). -/
theorem strict_loss_within_ratio (hη : 0 < η) (hr4 : 4 < r)
    (idle : Window η r K (fun _ => 0) 0 a) (active : Window η r K C a T)
    (ha : 0 < a) (ht : a ≤ T) (hc : ∀ t ∈ Ioo a T, C t ≤ 1)
    (hshort : (r - 4) * (T - a) ≤ 4 * a) :
    K T < K 0 := by
  have hr : 0 < r := by linarith
  have hi := idle_log_change hr.ne' idle ha.le
  have hlog : Real.log (K T) < Real.log (K 0) := by
    rcases ht.eq_or_lt with hEq | hlt
    · rw [← hEq]
      have hneg : 0 < (2 * η / r) * a := by positivity
      linarith
    have hg := active_log_change_lt hη active hlt hc
    have hnet : -(2 * η / r) * a + η * (1 / 2 - 2 / r) * (T - a) ≤ 0 := by
      have hfact : -(2 * η / r) * a + η * (1 / 2 - 2 / r) * (T - a) =
          (η / (2 * r)) * ((r - 4) * (T - a) - 4 * a) := by
        field_simp [hr.ne']
        ring
      rw [hfact]
      exact mul_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith)
    linarith
  have hexp := Real.exp_lt_exp.mpr hlog
  rw [Real.exp_log (active.pos T (right_mem_Icc.mpr ht)),
      Real.exp_log (idle.pos 0 (left_mem_Icc.mpr ha.le))] at hexp
  exact hexp

/-- The active log-growth ceiling strictly exceeds the idle log-decay rate IFF `r > 8`. -/
theorem growth_bound_beats_decay_iff (hη : 0 < η) (hr : 0 < r) :
    2 * η / r < η * (1 / 2 - 2 / r) ↔ 8 < r := by
  have h1 : 2 * η / r < η * (1 / 2 - 2 / r) ↔ 2 / r < 1 / 2 - 2 / r := by
    constructor
    · intro h
      have : η * (2 / r) < η * (1 / 2 - 2 / r) := by linarith [show 2 * η / r = η * (2 / r) by ring]
      exact lt_of_mul_lt_mul_left this hη.le
    · intro h
      have := mul_lt_mul_of_pos_left h hη
      linarith [show 2 * η / r = η * (2 / r) by ring]
  have h4eq : (4 : ℝ) / r = 2 / r + 2 / r := by ring
  rw [h1]
  constructor
  · intro h
    have h4 : 4 / r < 1 / 2 := by linarith
    rw [div_lt_iff₀ hr] at h4
    linarith
  · intro h
    have h4 : 4 / r < 1 / 2 := by
      rw [div_lt_iff₀ hr]
      linarith
    linarith

/-- Sharp converse at `r > 8`: whenever `c > 8/r` (in particular `c = 1` with `r > 8`),
there exists a nonempty band `(0, δ)` where instantaneous active log-growth STRICTLY exceeds
the idle decay rate `2η/r`. -/
theorem active_growth_beats_idle_near_zero (hη : 0 < η) (hr : 0 < r) (hc : 8 / r < c) :
    ∃ δ > 0, ∀ k, 0 < k → k < δ → 2 * η / r < clrDrift η r c k / k := by
  have htarget : (2 : ℝ) < c * r / 4 := by
    rw [lt_div_iff₀ (by norm_num : (0 : ℝ) < 4)]
    have := (div_lt_iff₀ hr).mp hc
    linarith
  have htend := JointCoherenceConvergenceUC.tendsto_ratio_zero
  have hev : {k : ℝ | k / Bessel.R0 k < c * r / 4} ∈ 𝓝[>] (0 : ℝ) :=
    htend (Iio_mem_nhds htarget)
  rw [Metric.mem_nhdsWithin_iff] at hev
  obtain ⟨δ, hδ, hball⟩ := hev
  refine ⟨δ, hδ, fun k hk0 hkδ => ?_⟩
  have hdist : k ∈ Metric.ball (0 : ℝ) δ := by
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_pos hk0]
    exact hkδ
  have hrat : k / Bessel.R0 k < c * r / 4 := hball ⟨hdist, mem_Ioi.mpr hk0⟩
  have hRpos := JointCoherenceConvergence.R0_pos_of_pos k hk0
  have h4k : 4 * k < c * r * Bessel.R0 k := by
    have h1 := (div_lt_iff₀ hRpos).mp hrat
    linarith
  have hdrift : (2 * η / r) * k < clrDrift η r c k := by
    unfold clrDrift
    have hinner : 4 * k / r < c * Bessel.R0 k := by
      rw [div_lt_iff₀ hr]
      linarith
    have h4eq : 4 * k / r = 2 * k / r + 2 * k / r := by ring
    have hsub : 2 * k / r < c * Bessel.R0 k - 2 * k / r := by linarith
    have hmul := mul_lt_mul_of_pos_left hsub hη
    have hlhs : (2 * η / r) * k = η * (2 * k / r) := by ring
    linarith
  exact (lt_div_iff₀ hk0).mpr hdrift

end RecoveryAsymmetry

/-! ## Section 2: Multi-Pathway Prospective Capacity Law (`4M < B * r`) -/

section MultiPathwayCapacity

def store (r b k : ℝ) := b * k ^ 2 / r

def fundedDrift (η r b c k p : ℝ) := clrDrift η r c k + r * p / (2 * b * k)

theorem funded_log_rate {η r b c k p : ℝ} (hr : r ≠ 0) (hb : b ≠ 0) (hk : k ≠ 0) :
    fundedDrift η r b c k p / k =
      η * (c * (Bessel.R0 k / k) - 2 / r) + p / (2 * store r b k) := by
  unfold fundedDrift clrDrift store
  field_simp [hr, hb, hk]

/-- For `M ≥ 1` positive links with alignments `c_i ≤ g_i`, `0 ≤ g_i`, and positive budget
`∑ g_i ≤ B`, the sum of normalized Bessel responses is strictly below `B / 2`. -/
theorem shared_response_fin {M : ℕ} (hM : 0 < M) {B : ℝ} (hB : 0 < B)
    {k c g : Fin M → ℝ}
    (hk : ∀ i, 0 < k i)
    (hg : ∀ i, 0 ≤ g i)
    (hc : ∀ i, c i ≤ g i)
    (hsum : ∑ i, g i ≤ B) :
    ∑ i, c i * (Bessel.R0 (k i) / k i) < B / 2 := by
  haveI : Nonempty (Fin M) := ⟨⟨0, hM⟩⟩
  have hpos : ∀ i, 0 < Bessel.R0 (k i) / k i := fun i =>
    div_pos (JointCoherenceConvergence.R0_pos_of_pos (k i) (hk i)) (hk i)
  have hlt : ∀ i, Bessel.R0 (k i) / k i < 1 / 2 := fun i =>
    (div_lt_iff₀ (hk i)).mpr (by linarith only [SettledLattice.R0_lt_half (hk i)])
  obtain ⟨i₀, _, hmax⟩ := Finset.exists_max_image Finset.univ (fun i => Bessel.R0 (k i) / k i)
    Finset.univ_nonempty
  set m := Bessel.R0 (k i₀) / k i₀
  have hm_pos : 0 ≤ m := (hpos i₀).le
  have hm_lt : m < 1 / 2 := hlt i₀
  have h1 : ∑ i, c i * (Bessel.R0 (k i) / k i) ≤ ∑ i, g i * m := by
    refine Finset.sum_le_sum fun i _ => ?_
    exact (mul_le_mul_of_nonneg_right (hc i) (hpos i).le).trans
      (mul_le_mul_of_nonneg_left (hmax i (Finset.mem_univ i)) (hg i))
  have h2 : ∑ i, g i * m = (∑ i, g i) * m := (Finset.sum_mul ..).symm
  have h3 : (∑ i, g i) * m ≤ B * m := mul_le_mul_of_nonneg_right hsum hm_pos
  have h4 : B * m < B / 2 := by nlinarith
  exact lt_of_le_of_lt ((h1.trans_eq h2).trans h3) h4

/-- Instantaneous log-product derivative bound for `M ≥ 1` funded links sharing budget `B > 0`. -/
theorem shared_log_product_rate_lt {M : ℕ} (hM : 0 < M) {η r B : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hB : 0 < B)
    {b k c g p : Fin M → ℝ}
    (hb : ∀ i, 0 < b i) (hk : ∀ i, 0 < k i)
    (hg : ∀ i, 0 ≤ g i) (hc : ∀ i, c i ≤ g i)
    (hsum : ∑ i, g i ≤ B) :
    ∑ i, fundedDrift η r (b i) (c i) (k i) (p i) / k i <
      η * (B / 2 - 2 * (M : ℝ) / r) + ∑ i, p i / (2 * store r (b i) (k i)) := by
  have hrew : ∀ i : Fin M,
      fundedDrift η r (b i) (c i) (k i) (p i) / k i =
        η * (c i * (Bessel.R0 (k i) / k i)) - η * (2 / r) + p i / (2 * store r (b i) (k i)) := by
    intro i
    rw [funded_log_rate hr.ne' (hb i).ne' (hk i).ne']
    ring
  simp_rw [hrew, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hsr := shared_response_fin hM hB hk hg hc hsum
  have hmul : η * (∑ i, c i * (Bessel.R0 (k i) / k i)) < η * (B / 2) :=
    mul_lt_mul_of_pos_left hsr hη
  have hconst : (M : ℝ) * (η * (2 / r)) = η * (2 * (M : ℝ) / r) := by ring
  linarith

/-- A continuously funded link obeying bulk CLR + power port on `[0, T]`. -/
structure FundedLink (η r b T : ℝ) (K C G P : ℝ → ℝ) : Prop where
  weight : 0 < b
  cont : ContinuousOn K (Icc 0 T)
  pos : ∀ t ∈ Icc 0 T, 0 < K t
  gate : ∀ t ∈ Ioo 0 T, 0 ≤ G t
  align : ∀ t ∈ Ioo 0 T, C t ≤ G t
  flow : ∀ t ∈ Ioo 0 T, HasDerivAt K (fundedDrift η r b (C t) (K t) (P t)) t

/-- Integrated log-product bound across `M ≥ 1` competing links sharing a time-varying budget `B`. -/
theorem shared_product_endpoint {M : ℕ} (hM : 0 < M) {η r B T : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hB : 0 < B) (hT : 0 < T)
    {b : Fin M → ℝ} {K C G P : Fin M → ℝ → ℝ}
    (links : ∀ i, FundedLink η r (b i) T (K i) (C i) (G i) (P i))
    (share : ∀ t ∈ Ioo 0 T, ∑ i, G i t ≤ B)
    {A R : ℝ → ℝ} (cA : ContinuousOn A (Icc 0 T))
    (dA : ∀ t ∈ Ioo 0 T, HasDerivAt A (R t) t)
    (cover : ∀ t ∈ Ioo 0 T, ∑ i, P i t / (2 * store r (b i) (K i t)) ≤ R t) :
    Real.log (∏ i, K i T) - Real.log (∏ i, K i 0) <
      A T - A 0 + η * (B / 2 - 2 * (M : ℝ) / r) * T := by
  let F := fun t => (∑ i, Real.log (K i t)) - A t
  let dF := fun t => (∑ i, fundedDrift η r (b i) (C i t) (K i t) (P i t) / K i t) - R t
  have hcont : ContinuousOn F (Icc 0 T) :=
    (continuousOn_finsetSum _ fun i _ =>
      (links i).cont.log fun t ht => ((links i).pos t ht).ne').sub cA
  have hderiv : ∀ t ∈ Ioo 0 T, HasDerivAt F (dF t) t := by
    intro t ht
    have ht' := Ioo_subset_Icc_self ht
    have hsum_d : HasDerivAt (fun y => ∑ i : Fin M, Real.log (K i y))
        (∑ i : Fin M, fundedDrift η r (b i) (C i t) (K i t) (P i t) / K i t) t :=
      HasDerivAt.fun_sum fun i _ => ((links i).flow t ht).log ((links i).pos t ht').ne'
    exact hsum_d.sub (dA t ht)
  obtain ⟨t, ht, hslope⟩ := exists_hasDerivAt_eq_slope F dF hT hcont hderiv
  have ht' := Ioo_subset_Icc_self ht
  have hrate := shared_log_product_rate_lt (p := fun i => P i t) hM hη hr hB
    (fun i => (links i).weight) (fun i => (links i).pos t ht')
    (fun i => (links i).gate t ht) (fun i => (links i).align t ht) (share t ht)
  have hbound : dF t < η * (B / 2 - 2 * (M : ℝ) / r) := by
    unfold dF
    linarith only [hrate, cover t ht]
  rw [hslope, sub_zero, div_lt_iff₀ hT] at hbound
  have hTmem : T ∈ Icc 0 T := right_mem_Icc.mpr hT.le
  have h0mem : (0 : ℝ) ∈ Icc 0 T := left_mem_Icc.mpr hT.le
  have hlogT : Real.log (∏ i, K i T) = ∑ i, Real.log (K i T) :=
    Real.log_prod fun i _ => ((links i).pos T hTmem).ne'
  have hlog0 : Real.log (∏ i, K i 0) = ∑ i, Real.log (K i 0) :=
    Real.log_prod fun i _ => ((links i).pos 0 h0mem).ne'
  rw [hlogT, hlog0]
  unfold F at hbound
  linarith

/-- Unfunded product bound for `M ≥ 1` competing branches sharing budget `B > 0`.
At `M = 2, B = 1, η = 1/2, r = 6`, recovers `SharedContact.unfunded` (`exp(-T/12)`). -/
theorem shared_product_unfunded {M : ℕ} (hM : 0 < M) {η r B T : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hB : 0 < B) (hT : 0 < T)
    {b : Fin M → ℝ} {K C G : Fin M → ℝ → ℝ}
    (links : ∀ i, FundedLink η r (b i) T (K i) (C i) (G i) (fun _ => 0))
    (share : ∀ t ∈ Ioo 0 T, ∑ i, G i t ≤ B) :
    ∏ i, K i T < (∏ i, K i 0) * Real.exp (η * (B / 2 - 2 * (M : ℝ) / r) * T) := by
  have hcov : ∀ t ∈ Ioo 0 T, ∑ i, (0 : ℝ) / (2 * store r (b i) (K i t)) ≤ 0 := by
    intro t _
    simp
  have hs := shared_product_endpoint hM hη hr hB hT links share
    (A := fun _ => 0) (R := fun _ => 0) continuousOn_const
    (fun t _ => hasDerivAt_const t 0) hcov
  have hTmem : T ∈ Icc 0 T := right_mem_Icc.mpr hT.le
  have h0mem : (0 : ℝ) ∈ Icc 0 T := left_mem_Icc.mpr hT.le
  have hprodT : 0 < ∏ i, K i T := Finset.prod_pos fun i _ => (links i).pos T hTmem
  have hprod0 : 0 < ∏ i, K i 0 := Finset.prod_pos fun i _ => (links i).pos 0 h0mem
  have hlog : Real.log (∏ i, K i T) <
      Real.log (∏ i, K i 0) + η * (B / 2 - 2 * (M : ℝ) / r) * T := by linarith
  have hexp := Real.exp_lt_exp.mpr hlog
  rw [Real.exp_log hprodT, Real.exp_add, Real.exp_log hprod0] at hexp
  exact hexp

/-- Impossibility below/at capacity (`B * r ≤ 4 * M`): unfunded product strictly shrinks! -/
theorem shared_product_strict_decay_below_capacity {M : ℕ} (hM : 0 < M) {η r B T : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hB : 0 < B) (hT : 0 < T)
    (hcap : B * r ≤ 4 * (M : ℝ))
    {b : Fin M → ℝ} {K C G : Fin M → ℝ → ℝ}
    (links : ∀ i, FundedLink η r (b i) T (K i) (C i) (G i) (fun _ => 0))
    (share : ∀ t ∈ Ioo 0 T, ∑ i, G i t ≤ B) :
    ∏ i, K i T < ∏ i, K i 0 := by
  have hunf := shared_product_unfunded hM hη hr hB hT links share
  have h0mem : (0 : ℝ) ∈ Icc 0 T := left_mem_Icc.mpr hT.le
  have hprod0 : 0 < ∏ i, K i 0 := Finset.prod_pos fun i _ => (links i).pos 0 h0mem
  have hexp_arg : η * (B / 2 - 2 * (M : ℝ) / r) * T ≤ 0 := by
    have hneg : B / 2 - 2 * (M : ℝ) / r ≤ 0 := by
      rw [sub_nonpos, div_le_div_iff₀ (by norm_num : (0 : ℝ) < 2) hr]
      linarith
    exact mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos hη.le hneg) hT.le
  have hexp_le : Real.exp (η * (B / 2 - 2 * (M : ℝ) / r) * T) ≤ 1 :=
    Real.exp_le_one_iff.mpr hexp_arg
  exact lt_of_lt_of_le hunf (mul_le_of_le_one_right hprod0.le hexp_le)

/-- General external-work lower bound to prevent product decay across `M` branches sharing budget `B`.
At `M = 2, B = 1, η = 1/2, r = 6`, reduces to `W(T) - W(0) > T * f / 6` (`SharedContact.required_draw`). -/
theorem shared_required_draw {M : ℕ} (hM : 0 < M) {η r B T f : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hB : 0 < B) (hT : 0 < T) (hf : 0 < f)
    {b : Fin M → ℝ} {K C G P : Fin M → ℝ → ℝ} {W : ℝ → ℝ}
    (links : ∀ i, FundedLink η r (b i) T (K i) (C i) (G i) (P i))
    (share : ∀ t ∈ Ioo 0 T, ∑ i, G i t ≤ B)
    (hP : ∀ i, ∀ t ∈ Ioo 0 T, 0 ≤ P i t)
    (hfloor : ∀ i, ∀ t ∈ Ioo 0 T, f ≤ store r (b i) (K i t))
    (cW : ContinuousOn W (Icc 0 T))
    (dW : ∀ t ∈ Ioo 0 T, HasDerivAt W (∑ i, P i t) t)
    (hmaint : ∏ i, K i 0 ≤ ∏ i, K i T) :
    2 * η * f * (2 * (M : ℝ) / r - B / 2) * T < W T - W 0 := by
  have hcov : ∀ t ∈ Ioo 0 T,
      ∑ i, P i t / (2 * store r (b i) (K i t)) ≤ (∑ i, P i t) / (2 * f) := by
    intro t ht
    rw [Finset.sum_div]
    refine Finset.sum_le_sum fun i _ => ?_
    exact div_le_div_of_nonneg_left (hP i t ht) (by positivity)
      (mul_le_mul_of_nonneg_left (hfloor i t ht) (by norm_num))
  have hs := shared_product_endpoint hM hη hr hB hT links share
    (cW.div_const (2 * f)) (fun t ht => (dW t ht).div_const (2 * f)) hcov
  have h0mem : (0 : ℝ) ∈ Icc 0 T := left_mem_Icc.mpr hT.le
  have hprod0 : 0 < ∏ i, K i 0 := Finset.prod_pos fun i _ => (links i).pos 0 h0mem
  have hlog_le : Real.log (∏ i, K i 0) ≤ Real.log (∏ i, K i T) :=
    Real.log_le_log hprod0 hmaint
  have hdiv : η * (2 * (M : ℝ) / r - B / 2) * T < (W T - W 0) / (2 * f) := by
    rw [sub_div]
    linarith
  rw [lt_div_iff₀ (by positivity : 0 < 2 * f)] at hdiv
  linarith

/-- **THE PROSPECTIVE CAPACITY THEOREM (Sharp Two-Sided Threshold).**
For `M ≥ 1` competing branches sharing static alignment budget `B > 0` (`∑ c_i ≤ B`, `0 ≤ c_i`),
there exist simultaneous strictly positive unfunded CLR resting couplings `K_i* > 0` on ALL `M`
branches **IF AND ONLY IF** `4 * M < B * r` (for unit budget `B = 1`: `r > 4 * M`). -/
theorem simultaneous_equilibria_iff {M : ℕ} (hM : 0 < M) {η r B : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hB : 0 < B) :
    (∃ (c k : Fin M → ℝ),
      (∀ i, 0 ≤ c i) ∧ (∑ i, c i ≤ B) ∧
      (∀ i, 0 < k i ∧ clrDrift η r (c i) (k i) = 0)) ↔
    4 * (M : ℝ) < B * r := by
  have hMpos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
  constructor
  · rintro ⟨c, k, _, hsum, hrest⟩
    have hlt : ∀ i : Fin M, 4 / r < c i := fun i =>
      SettledLattice.four_div_lt_of_rest hη hr (hrest i).1 (hrest i).2
    have hsum_lt : ∑ _i : Fin M, (4 / r) < ∑ i : Fin M, c i := by
      haveI : Nonempty (Fin M) := ⟨⟨0, hM⟩⟩
      exact Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty fun i _ => hlt i
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hsum_lt
    have hbound : (M : ℝ) * (4 / r) < B := lt_of_lt_of_le hsum_lt hsum
    have hrew : (M : ℝ) * (4 / r) = 4 * (M : ℝ) / r := by ring
    rw [hrew, div_lt_iff₀ hr] at hbound
    exact hbound
  · intro hcap
    let c0 : ℝ := B / (M : ℝ)
    have hc0_nonneg : 0 ≤ c0 := div_nonneg hB.le hMpos.le
    have hc0_gt : 4 / r < c0 := by
      unfold c0
      rw [div_lt_div_iff₀ hr hMpos]
      linarith
    obtain ⟨Kstar, ⟨hKpos, hKrest⟩, _⟩ :=
      (SettledLattice.clr_resting_existsUnique_iff hη hr).mpr hc0_gt
    refine ⟨fun _ => c0, fun _ => Kstar, fun _ => hc0_nonneg, ?_, fun _ => ⟨hKpos, hKrest⟩⟩
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    unfold c0
    rw [mul_div_cancel₀ B hMpos.ne']

end MultiPathwayCapacity

/-! ## Section 3: Dominant Bridge + Whisper-Quiet Self-Sustaining Probes (`r > 4M`) -/

section WhisperProbes

/-- For any `r > 0`, any probe share budget `B_p > 4/r`, and any coupling cap `ε > 0`,
there exists a strictly positive self-sustaining resting probe coupling `0 < k < ε`
with alignment strictly inside `(4/r, B_p)`. -/
theorem whisper_probe_exists {η r Bp ε : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hBp : 4 / r < Bp) (hε : 0 < ε) :
    ∃ c k, 4 / r < c ∧ c < Bp ∧ 0 < k ∧ k < ε ∧ clrDrift η r c k = 0 := by
  have htarget : (2 : ℝ) < r * Bp / 2 := by
    rw [lt_div_iff₀ (by norm_num : (0 : ℝ) < 2)]
    have := (div_lt_iff₀ hr).mp hBp
    linarith
  have htend := JointCoherenceConvergenceUC.tendsto_ratio_zero
  have hev : {k : ℝ | k / Bessel.R0 k < r * Bp / 2} ∈ 𝓝[>] (0 : ℝ) :=
    htend (Iio_mem_nhds htarget)
  rw [Metric.mem_nhdsWithin_iff] at hev
  obtain ⟨δ, hδ, hball⟩ := hev
  let k : ℝ := min (δ / 2) (ε / 2)
  have hk_pos : 0 < k := lt_min (half_pos hδ) (half_pos hε)
  have hk_lt_δ : k < δ := lt_of_le_of_lt (min_le_left _ _) (half_lt_self hδ)
  have hk_lt_ε : k < ε := lt_of_le_of_lt (min_le_right _ _) (half_lt_self hε)
  have hdist : k ∈ Metric.ball (0 : ℝ) δ := by
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_pos hk_pos]
    exact hk_lt_δ
  have hrat : k / Bessel.R0 k < r * Bp / 2 := hball ⟨hdist, mem_Ioi.mpr hk_pos⟩
  let c : ℝ := JointCoherenceAscent.clrCostSlope r k
  have hc_gt : 4 / r < c := SettledLattice.four_div_lt_clrCostSlope hr hk_pos
  have hc_lt : c < Bp := by
    unfold c
    rw [SettledLattice.clrCostSlope_eq_ratio]
    have hmul := mul_lt_mul_of_pos_left hrat (by positivity : 0 < 2 / r)
    have hrhs : 2 / r * (r * Bp / 2) = Bp := by field_simp [hr.ne']
    linarith
  have hrest : clrDrift η r c k = 0 :=
    (SettledLattice.clrDrift_eq_zero_iff hη.ne' hr.ne' hk_pos).mpr rfl
  exact ⟨c, k, hc_gt, hc_lt, hk_pos, hk_lt_ε, hrest⟩

/-- The feasible dominant-share window `(4/r, 1 - 4(M-1)/r)` is nonempty IFF `4M < r`. -/
theorem dominant_window_nonempty_iff {M : ℕ} (hM : 1 ≤ M) {r : ℝ} (hr : 0 < r) :
    4 / r < 1 - 4 * ((M - 1 : ℕ) : ℝ) / r ↔ 4 * (M : ℝ) < r := by
  have hcast : ((M - 1 : ℕ) : ℝ) = (M : ℝ) - 1 := by
    rw [Nat.cast_sub hM, Nat.cast_one]
  rw [hcast]
  have hsum : 4 / r + 4 * ((M : ℝ) - 1) / r = 4 * (M : ℝ) / r := by ring
  constructor
  · intro h
    have hlt : 4 * (M : ℝ) / r < 1 := by linarith
    rwa [div_lt_one hr] at hlt
  · intro h
    have hlt : 4 * (M : ℝ) / r < 1 := (div_lt_one hr).mpr h
    linarith

/-- **Dominant Bridge + Whisper-Quiet Self-Sustaining Probes.**
Whenever `M ≥ 2` and `r > 4M`, for ANY dominant alignment share
`c_dom ∈ (4/r, 1 - 4(M-1)/r)` and ANY probe coupling cap `ε > 0`, a hub can sustain:
- 1 heavy dominant bridge at its unique positive equilibrium `K_dom* > 0`, AND
- `M - 1` competing self-sustaining probe pathways at `0 < K_probe* < ε`
strictly within unit total contact budget (`c_dom + (M - 1) * c_probe < 1`) with ZERO external power. -/
theorem dominant_plus_whisper_probes {M : ℕ} (hM : 2 ≤ M) {η r c_dom ε : ℝ}
    (hη : 0 < η) (hr : 0 < r)
    (hdom_lo : 4 / r < c_dom) (hdom_hi : c_dom < 1 - 4 * ((M - 1 : ℕ) : ℝ) / r)
    (hε : 0 < ε) :
    ∃ (c_probe k_dom k_probe : ℝ),
      0 < c_probe ∧
      c_dom + ((M - 1 : ℕ) : ℝ) * c_probe < 1 ∧
      0 < k_dom ∧ clrDrift η r c_dom k_dom = 0 ∧
      0 < k_probe ∧ k_probe < ε ∧ clrDrift η r c_probe k_probe = 0 := by
  have hM1_nat : 0 < M - 1 := by omega
  have hM1 : (0 : ℝ) < ((M - 1 : ℕ) : ℝ) := Nat.cast_pos.mpr hM1_nat
  let Bp : ℝ := (1 - c_dom) / ((M - 1 : ℕ) : ℝ)
  have hBp : 4 / r < Bp := by
    unfold Bp
    rw [lt_div_iff₀ hM1]
    have hmul : 4 / r * ((M - 1 : ℕ) : ℝ) = 4 * ((M - 1 : ℕ) : ℝ) / r := by ring
    linarith
  obtain ⟨c_probe, k_probe, hcp_lo, hcp_lt, hkp_pos, hkp_lt, hkp_rest⟩ :=
    whisper_probe_exists hη hr hBp hε
  obtain ⟨k_dom, ⟨hkd_pos, hkd_rest⟩, _⟩ :=
    (SettledLattice.clr_resting_existsUnique_iff hη hr).mpr hdom_lo
  have hbudget : c_dom + ((M - 1 : ℕ) : ℝ) * c_probe < 1 := by
    have hmul : ((M - 1 : ℕ) : ℝ) * c_probe < ((M - 1 : ℕ) : ℝ) * Bp :=
      mul_lt_mul_of_pos_left hcp_lt hM1
    have hcancel : ((M - 1 : ℕ) : ℝ) * Bp = 1 - c_dom := by
      unfold Bp
      exact mul_div_cancel₀ (1 - c_dom) hM1.ne'
    linarith
  have hcp_pos : 0 < c_probe := lt_trans (by positivity) hcp_lo
  exact ⟨c_probe, k_dom, k_probe, hcp_pos, hbudget, hkd_pos, hkd_rest, hkp_pos, hkp_lt, hkp_rest⟩

end WhisperProbes

/-! ## Section 4: Variational Simplex-CLR Hub Gate Flow (Conservation & Lyapunov Descent) -/

section VariationalGate

/-- Affine contact gate on `M` branches with ambient reserve `ε` and simplex share `x`. -/
def hubGate (M : ℕ) (ε x : ℝ) : ℝ := ε / (M : ℝ) + (1 - ε) * x

/-- If `x` lies on the probability simplex (`∑ x_i = 1`), the gates conserve unit total contact. -/
theorem hubGate_sum_eq_one {M : ℕ} (hM : 0 < M) {ε : ℝ} {x : Fin M → ℝ}
    (hx : ∑ i, x i = 1) : ∑ i, hubGate M ε (x i) = 1 := by
  have hMpos : ((M : ℝ)) ≠ 0 := (Nat.cast_pos.mpr hM).ne'
  unfold hubGate
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul, ← Finset.mul_sum, hx, mul_one, mul_div_cancel₀ _ hMpos]
  ring

/-- Replicator velocity `v_i = γ * x_i * (s_i - ∑ x_j s_j)` conserves the simplex sum. -/
theorem replicator_sum_zero {M : ℕ} {γ : ℝ} {x s : Fin M → ℝ} (hx : ∑ i, x i = 1) :
    ∑ i, γ * x i * (s i - ∑ j, x j * s j) = 0 := by
  set sbar := ∑ j, x j * s j
  have hrew : ∀ i : Fin M, γ * x i * (s i - sbar) = γ * (x i * s i - x i * sbar) := fun i => by ring
  simp_rw [hrew, ← Finset.mul_sum, Finset.sum_sub_distrib, ← Finset.sum_mul, hx, one_mul]
  change γ * (sbar - sbar) = 0
  ring

/-- Replicator score inner product equals `γ` times the simplex variance of `s`. -/
theorem replicator_inner_eq_var {M : ℕ} {γ : ℝ} {x s : Fin M → ℝ} (hx : ∑ i, x i = 1) :
    ∑ i, s i * (γ * x i * (s i - ∑ j, x j * s j)) =
      γ * ∑ i, x i * (s i - ∑ j, x j * s j) ^ 2 := by
  set sbar := ∑ j, x j * s j
  have h0 : ∑ i, γ * x i * (s i - sbar) = 0 := replicator_sum_zero hx
  have hsplit : ∑ i, s i * (γ * x i * (s i - sbar)) =
      ∑ i, (s i - sbar) * (γ * x i * (s i - sbar)) +
      sbar * ∑ i, γ * x i * (s i - sbar) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => by ring
  rw [hsplit, h0, mul_zero, add_zero, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => by ring

/-- Total variational hub free energy `F(K, x) = ∑ [U_r(K_i) - g_i K_i c_i] + τ ∑ x_i log x_i`. -/
def hubFreeEnergy {M : ℕ} (r ε τ : ℝ) (c K x : Fin M → ℝ) : ℝ :=
  ∑ i, (JointCoherenceAscent.clrCost r (K i) - hubGate M ε (x i) * K i * c i +
    τ * (x i * Real.log (x i)))

/-- **Exact Variational Descent Identity for the Coupled Hub `(K, x)` Flow.**
At fixed alignments `c`, coupling bulk CLR with the simplex replicator flow on `F`
produces the exact nonpositive dissipation rate
`Ḟ = -∑ η R₀(K_i)(U_r'(K_i) - g_i c_i)² - γ ∑ x_i (s_i - s̄)² ≤ 0`. -/
theorem hubFreeEnergy_deriv_nonpos {M : ℕ} {η r ε τ γ t : ℝ}
    (hη : 0 ≤ η) (hr : 0 < r) (hγ : 0 ≤ γ)
    {c : Fin M → ℝ} {K x : Fin M → ℝ → ℝ}
    (hKpos : ∀ i, 0 < K i t) (hxpos : ∀ i, 0 < x i t)
    (hxsum : ∑ i, x i t = 1)
    (hKflow : ∀ i, HasDerivAt (K i) (clrDrift η r (hubGate M ε (x i t) * c i) (K i t)) t)
    (hxflow : ∀ i, HasDerivAt (x i)
      (γ * x i t * (((1 - ε) * K i t * c i - τ * Real.log (x i t)) -
        ∑ j, x j t * ((1 - ε) * K j t * c j - τ * Real.log (x j t)))) t) :
    HasDerivAt (fun u => hubFreeEnergy r ε τ c (fun i => K i u) (fun i => x i u))
      (-(∑ i, η * Bessel.R0 (K i t) *
          (JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) ^ 2) -
        γ * ∑ i, x i t *
          (((1 - ε) * K i t * c i - τ * Real.log (x i t)) -
            ∑ j, x j t * ((1 - ε) * K j t * c j - τ * Real.log (x j t))) ^ 2) t ∧
    (-(∑ i, η * Bessel.R0 (K i t) *
        (JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) ^ 2) -
      γ * ∑ i, x i t *
        (((1 - ε) * K i t * c i - τ * Real.log (x i t)) -
          ∑ j, x j t * ((1 - ε) * K j t * c j - τ * Real.log (x j t))) ^ 2) ≤ 0 := by
  let s : Fin M → ℝ := fun i => (1 - ε) * K i t * c i - τ * Real.log (x i t)
  let sbar : ℝ := ∑ j, x j t * s j
  let vx : Fin M → ℝ := fun i => γ * x i t * (s i - sbar)
  let vK : Fin M → ℝ := fun i => clrDrift η r (hubGate M ε (x i t) * c i) (K i t)
  have hterm : ∀ i : Fin M,
      HasDerivAt
        (fun u => JointCoherenceAscent.clrCost r (K i u) -
          hubGate M ε (x i u) * K i u * c i + τ * (x i u * Real.log (x i u)))
        ((JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) * vK i +
          (-s i + τ) * vx i) t := by
    intro i
    have hU : HasDerivAt (fun u => JointCoherenceAscent.clrCost r (K i u))
        (JointCoherenceAscent.clrCostSlope r (K i t) * vK i) t :=
      (JointCoherenceAscent.clrCost_hasDerivAt r (K i t) (hKpos i)).comp t (hKflow i)
    have hg : HasDerivAt (fun u => hubGate M ε (x i u)) ((1 - ε) * vx i) t := by
      unfold hubGate
      simpa using ((hxflow i).const_mul (1 - ε)).const_add (ε / (M : ℝ))
    have hgK : HasDerivAt (fun u => hubGate M ε (x i u) * K i u * c i)
        (((1 - ε) * vx i * K i t + hubGate M ε (x i t) * vK i) * c i) t :=
      (hg.mul (hKflow i)).mul_const (c i)
    have hxlog : HasDerivAt (fun u => x i u * Real.log (x i u))
        (vx i * Real.log (x i t) + x i t * (vx i / x i t)) t :=
      (hxflow i).mul ((hxflow i).log (hxpos i).ne')
    have hτ : HasDerivAt (fun u => τ * (x i u * Real.log (x i u)))
        (τ * (vx i * Real.log (x i t) + x i t * (vx i / x i t))) t :=
      hxlog.const_mul τ
    have hcomb := (hU.sub hgK).add hτ
    convert hcomb using 1
    have hxcancel : x i t * (vx i / x i t) = vx i := mul_div_cancel₀ (vx i) (hxpos i).ne'
    rw [hxcancel]
    simp only [s]
    ring
  have hsum_deriv : HasDerivAt
      (fun u => hubFreeEnergy r ε τ c (fun i => K i u) (fun i => x i u))
      (∑ i, ((JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) * vK i +
        (-s i + τ) * vx i)) t :=
    HasDerivAt.fun_sum fun i _ => hterm i
  have hKpart : ∀ i : Fin M,
      (JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) * vK i =
        -(η * Bessel.R0 (K i t) *
          (JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) ^ 2) := by
    intro i
    change (JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) *
      clrDrift η r (hubGate M ε (x i t) * c i) (K i t) = _
    rw [JointCoherenceAscent.clrDrift_eq_mobility_form η r (hubGate M ε (x i t) * c i)
      (K i t) (hKpos i) hr.ne']
    unfold JointCoherenceAscent.clrMobility
    ring
  have hx0 : ∑ i, vx i = 0 := replicator_sum_zero hxsum
  have hvar : ∑ i, s i * vx i = γ * ∑ i, x i t * (s i - sbar) ^ 2 :=
    replicator_inner_eq_var hxsum
  have hxpart : ∑ i, (-s i + τ) * vx i = -(γ * ∑ i, x i t * (s i - sbar) ^ 2) := by
    have hsplit : ∑ i, (-s i + τ) * vx i = -(∑ i, s i * vx i) + τ * ∑ i, vx i := by
      rw [Finset.mul_sum, ← Finset.sum_neg_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => by ring
    rw [hsplit, hvar, hx0, mul_zero, add_zero]
  have hval : ∑ i, ((JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) * vK i +
        (-s i + τ) * vx i) =
      -(∑ i, η * Bessel.R0 (K i t) *
          (JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) ^ 2) -
        γ * ∑ i, x i t * (s i - sbar) ^ 2 := by
    rw [Finset.sum_add_distrib, hxpart]
    simp_rw [hKpart, Finset.sum_neg_distrib]
    ring
  have hKnonneg : 0 ≤ ∑ i, η * Bessel.R0 (K i t) *
      (JointCoherenceAscent.clrCostSlope r (K i t) - hubGate M ε (x i t) * c i) ^ 2 :=
    Finset.sum_nonneg fun i _ =>
      mul_nonneg (mul_nonneg hη (JointCoherenceConvergence.R0_pos_of_pos (K i t) (hKpos i)).le)
        (sq_nonneg _)
  have hxnonneg : 0 ≤ γ * ∑ i, x i t * (s i - sbar) ^ 2 :=
    mul_nonneg hγ (Finset.sum_nonneg fun i _ => mul_nonneg (hxpos i).le (sq_nonneg _))
  refine ⟨?_, by linarith⟩
  rw [← hval]
  exact hsum_deriv

end VariationalGate

end ProspectiveCapacity

#print axioms ProspectiveCapacity.idle_log_rate
#print axioms ProspectiveCapacity.active_log_rate_lt
#print axioms ProspectiveCapacity.recovery_budget_general
#print axioms ProspectiveCapacity.strict_loss_within_ratio
#print axioms ProspectiveCapacity.growth_bound_beats_decay_iff
#print axioms ProspectiveCapacity.active_growth_beats_idle_near_zero
#print axioms ProspectiveCapacity.shared_response_fin
#print axioms ProspectiveCapacity.shared_log_product_rate_lt
#print axioms ProspectiveCapacity.shared_product_endpoint
#print axioms ProspectiveCapacity.shared_product_unfunded
#print axioms ProspectiveCapacity.shared_product_strict_decay_below_capacity
#print axioms ProspectiveCapacity.shared_required_draw
#print axioms ProspectiveCapacity.simultaneous_equilibria_iff
#print axioms ProspectiveCapacity.whisper_probe_exists
#print axioms ProspectiveCapacity.dominant_window_nonempty_iff
#print axioms ProspectiveCapacity.dominant_plus_whisper_probes
#print axioms ProspectiveCapacity.hubGate_sum_eq_one
#print axioms ProspectiveCapacity.replicator_sum_zero
#print axioms ProspectiveCapacity.replicator_inner_eq_var
#print axioms ProspectiveCapacity.hubFreeEnergy_deriv_nonpos
