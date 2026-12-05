/-
Rung 0 (substrate) — the PROJECTED / SATURATED ASCENT reduced L2 core, and the SCHA / CLR
self-consistent fixed point (kernel).

This file lands the two genuinely-provable cores that the L2 (T-PD dynamics) scoping asked for
(`docs/RG_BRIDGE_IDENTITY_2026-07-05.md`, `docs/L1_STIFFNESS_SCOPING_2026-07-05.md`), keeping the
network-level L2 theorem HONESTLY FRONTIER.

=====================================================================================
(1)  THE 1-D REDUCED L2 THEOREM — constrained ascent presses against the wall.
=====================================================================================

`saturated_ascent_tendsto_wall`. A projected/saturated ascent `K(t)` — monotone (`K̇ ≥ 0`, the
projection never lets it fall), bounded above by the wall `w` (the projection never lets it cross),
and, BELOW the wall, following the true drive `K̇ = v(K t)` — converges to the wall,
`K(t) → w`, PROVIDED the drive is INTERIOR-FIXED-POINT-FREE: `v > 0` on `[K₀, w)` (the repel-cert
regime — the drive never stalls before the wall). Proof = extreme-value theorem (a continuous
positive drive on the compact `[K₀, L]` has a positive minimum `m`) + Lagrange MVT (so `K` grows at
least linearly, `K(t) ≥ K₀ + m·t`, contradicting boundedness unless the limit IS the wall) +
`tendsto_atTop_ciSup` (monotone-bounded ⇒ converges to the supremum).

`drive_ascent_strictMonoOn`. The companion "monotone + no interior fixed point" half: where the
drive along the trajectory is positive (`v(K t) > 0`), `K` is STRICTLY increasing — it reaches every
level below the wall (`strictMonoOn_of_deriv_pos`).

TITLE, HONESTLY: **L2 REDUCED (1-D): constrained ascent with interior-fixed-point-free drive
converges to the wall with μ>0 — the network-level L2 stays FRONTIER.** What is proven is the 1-D
reduced statement (a single scalar coupling / one saturating constraint). The invariance
hypotheses (`Monotone`, `≤ w`) ARE the projection/saturation guarantees, taken as given here; the
`≥`-timescale separation, the N-body T-PD flow, and the seven missing L2 lemmas
(`RG_BRIDGE_IDENTITY_2026-07-05.md`) are NOT closed by this file. The (iii) statics tie: at the
limit `w` the constraint is active and the KKT multiplier is `μ = v(w) > 0` — this is exactly
`edge_law_pinned` (VortexMarginality.lean), whose nonvanishing-gradient hypothesis is the repel cert
(`certs/clr_repulsion/repel_cert.py`: drift `+0.1192·η` at `2/π`, ascending toward the well
`K* = 2.7242` beyond the wall). This file supplies the DYNAMICS that presses onto that static edge.

=====================================================================================
(2)  THE SCHA / CLR SELF-CONSISTENT FIXED POINT — pinned by the dressing function R₀.
=====================================================================================

`scha_fixed_point_exists`. The CLR per-bond drift `K̇ = η[c·R₀(K) − 2K/r]` (CLR.lean `clrDrift`)
has fixed point `K = (r/2)·cos(Δφ)·R₀(K)`, i.e. `K = c·R₀(K)` with `c = (r/2)cos > 0`
(`α`-paper.tex remark ≈:779). Here R₀(K) = ⟨cos⟩_vonMises(K) is a THERMAL AVERAGE: the drive writes
the fluctuation-averaged alignment back into the coupling, so the fixed point solves a
SELF-CONSISTENT stiffness equation — SCHA-like (self-consistent harmonic approximation). We prove
that for `c > 2` a POSITIVE fixed point exists, in `(0, c)`. The mechanism is exactly the SCHA
picture: the trivial fixed point `K = 0` is UNSTABLE (`R₀(0) = 0`, `χ(0) = R₀'(0) = 1/2`, so the
loop slope at the origin is `c/2 − 1 > 0`) and the drive turns down before `c` (`R₀ < 1` gives
`g(c) = c·R₀(c) − c < 0`), so the intermediate-value theorem lands the nontrivial self-consistent
coupling. This makes "the CLR fixed-point coupling exists and is pinned by the dressing function R₀"
KERNEL mathematics.

THE CENTRAL PHYSICS CANDIDATE (stated, then bounded honestly). If R₀ absorbs the spin-wave dressing
BY CONSTRUCTION (it is the von Mises thermal average), then CLR renormalizes the SCHA-half of the
2D-XY collapse physically, and the legality BAND (`BandEdge.lean`: `R₀(K/D)=τ* ↔ K/D = 2/π`) supplies
the VORTEX-half — the `2/π` wall the SCHA-dressed ascent presses against. On this reading `2/π`
enters bulk dynamics NOT as an RG flow fixed point (the Kosterlitz-identity reading is REFUTED —
`RG_BRIDGE_IDENTITY_2026-07-05.md`: PARTIAL-CORRESPONDENCE, wrong dynamical object) but as the
CONSTRAINT BOUNDARY of the constrained ascent (`edge_law_pinned`). What is KERNEL here is only the
SCHA existence + the R₀ bounds; the identification `[EFF-K_eff] = [RENORM-Υ]/D` ([H-STIFF]) and the
uniqueness / `c ≤ 2` nonexistence (which need `R₀(K)/K` strictly decreasing, resp. `R₀(K) < K/2`,
i.e. `I₂(K) > 0`) were carried here; BOTH ARE NOW DISCHARGED downstream: uniqueness by
`BesselTuran.scha_fixed_point_existsUnique_uncond` (the Turán inequality proves [SCHA-SHARP]), and
`c ≤ 2` nonexistence / full survival iff by `SettledLattice.clr_resting_existsUnique_iff` (via
`SettledLattice.R0_lt_half`, `R₀(K) < K/2`; archived standalone Oct 19 draft preserved in
`experiments/lm_core/formalization/archive/CLRBondCollapse.lean`). `[H-STIFF]` stays carried. The
frozen-J direct check (commit 6a7c359,
`experiments/ep_kuramoto/l1_direct_check.py`) found H-STIFF VIOLATED as-frozen — this file does not
claim it.

Supporting kernel facts proven here (no node, reusable): `R0_zero` (R₀(0)=0), `hasDerivAt_R0_zero`
(the linear-response slope / susceptibility at zero coupling, χ(0)=R₀'(0)=1/2, via the second-moment
quotient valid at K=0), and `R0_lt_one` (coherence < 1 for every coupling).

HONEST STATUS: `proven` (all nodes kernel-certified, no sorry; axiom basis = the blessed three).
Rides `Bessel.lean` / `BesselDeriv.lean` / `R0Monotone.lean` / `R0Interval.lean` (R₀, χ, W-integrals),
`CLR.lean` (`clrDrift`), and mathlib (extreme-value theorem, Lagrange MVT, IVT, monotone convergence).
Names kept distinct: `bare K` (the scalar coupling) · `K_eff` (CLR-frozen local coupling) · `Υ`
(renormalized stiffness) are three objects (L1_STIFFNESS_SCOPING §0) — this file proves facts about
the DYNAMICAL scalar `K` and the dressing `R₀`, not the identification between them.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.R0Interval
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.VortexMarginality

namespace Foundation.Rung0
open Foundation.Meta Foundation.Bessel
open Real Filter Topology Set intervalIntegral

/-! ##########################################################################################
    PART 1 — the projected/saturated ascent reduced L2 core (real analysis, self-contained).
    ########################################################################################## -/

/-- **L2 REDUCED (1-D): constrained ascent converges to the wall.** Let `w` be the wall and `K` a
projected/saturated ascent trajectory: `Monotone` (the projection keeps `K̇ ≥ 0`), bounded above by
`w` (the projection keeps `K ≤ w`), started strictly below the wall, and BELOW the wall following the
true drive `K̇ = v(K t)`. If the drive is INTERIOR-FIXED-POINT-FREE — continuous and strictly
positive on `[K 0, w)` (the repel-cert regime, `v` never stalls before the wall) — then `K(t) → w`.

Proof: the range is bounded above so `L := ⨆ t, K t ≤ w` exists and `K → L` (`tendsto_atTop_ciSup`).
If `L < w`, then every `K t ≤ L < w`, so the drive governs at all `t ≥ 0`; the extreme-value theorem
gives a positive minimum `m := min_{[K0,L]} v > 0`, whence Lagrange's MVT forces `K T ≥ K 0 + m·T` for
every `T > 0` — unbounded, contradicting `K T ≤ L`. Hence `L = w`. -/
theorem saturated_ascent_tendsto_wall
    (v K : ℝ → ℝ) (w : ℝ)
    (hmono : Monotone K)
    (hbdd : ∀ t, K t ≤ w)
    (_hstart : K 0 < w)
    (hcont : ContinuousOn v (Set.Icc (K 0) w))
    (hpos : ∀ x ∈ Set.Ico (K 0) w, 0 < v x)
    (hode : ∀ t, 0 ≤ t → K t < w → HasDerivAt K (v (K t)) t) :
    Filter.Tendsto K Filter.atTop (𝓝 w) := by
  have hbddR : BddAbove (Set.range K) := ⟨w, by rintro _ ⟨t, rfl⟩; exact hbdd t⟩
  set L := ⨆ t, K t with hL
  have htend : Filter.Tendsto K Filter.atTop (𝓝 L) := by
    rw [hL]; exact tendsto_atTop_ciSup hmono hbddR
  have hKle : ∀ t, K t ≤ L := by rw [hL]; exact fun t => le_ciSup hbddR t
  have hLle : L ≤ w := by rw [hL]; exact ciSup_le hbdd
  have hLw : L = w := by
    rcases lt_or_eq_of_le hLle with hlt | heq
    · exfalso
      -- the drive governs everywhere (all K t ≤ L < w) and has a positive minimum on [K0, L]
      have hcompact : IsCompact (Set.Icc (K 0) L) := isCompact_Icc
      have hsub : Set.Icc (K 0) L ⊆ Set.Icc (K 0) w := Set.Icc_subset_Icc_right hLle
      have hcont' : ContinuousOn v (Set.Icc (K 0) L) := hcont.mono hsub
      have hne : (Set.Icc (K 0) L).Nonempty := Set.nonempty_Icc.mpr (hKle 0)
      obtain ⟨x₀, hx₀mem, hx₀min⟩ := hcompact.exists_isMinOn hne hcont'
      have hx₀Ico : x₀ ∈ Set.Ico (K 0) w := ⟨hx₀mem.1, lt_of_le_of_lt hx₀mem.2 hlt⟩
      have hmin : ∀ y ∈ Set.Icc (K 0) L, v x₀ ≤ v y := isMinOn_iff.mp hx₀min
      have hmpos : 0 < v x₀ := hpos x₀ hx₀Ico
      set m := v x₀ with hm
      have hmne : m ≠ 0 := hmpos.ne'
      have hKltW : ∀ t, 0 ≤ t → K t < w := fun t _ => lt_of_le_of_lt (hKle t) hlt
      have hvge : ∀ t, 0 ≤ t → m ≤ v (K t) := fun t ht => hmin (K t) ⟨hmono ht, hKle t⟩
      set T := (L - K 0) / m + 1 with hT
      have hTpos : 0 < T := by
        have h1 : 0 ≤ (L - K 0) / m := div_nonneg (by linarith [hKle 0]) hmpos.le
        rw [hT]; linarith
      have hcontK : ContinuousOn K (Set.Icc 0 T) :=
        fun t ht => (hode t ht.1 (hKltW t ht.1)).continuousAt.continuousWithinAt
      have hderivK : ∀ t ∈ Set.Ioo (0:ℝ) T, HasDerivAt K (v (K t)) t :=
        fun t ht => hode t ht.1.le (hKltW t ht.1.le)
      obtain ⟨cc, hccmem, hcceq⟩ :=
        exists_hasDerivAt_eq_slope K (fun t => v (K t)) hTpos hcontK hderivK
      have hcceq' : v (K cc) = (K T - K 0) / (T - 0) := hcceq
      have hccge : m ≤ v (K cc) := hvge cc hccmem.1.le
      rw [hcceq', sub_zero] at hccge
      have hmT : m * T ≤ K T - K 0 := (le_div_iff₀ hTpos).mp hccge
      have hTe : K 0 + m * T = L + m := by rw [hT]; field_simp; ring
      have hfin : L + m ≤ K T := by linarith [hmT, hTe]
      linarith [hKle T, hmpos, hfin]
    · exact heq
  rw [← hLw]; exact htend

/-- **Constrained ascent is STRICTLY increasing below the wall** (the "monotone + no interior fixed
point / reaches every level" half). If `K` follows the drive `K̇ = v(K t)` on `(a, b)` and the drive
is strictly positive there (`v(K t) > 0` — the interior-fixed-point-free / repel regime), then `K`
is StrictMonoOn `[a, b]`: it strictly ascends through every intermediate level. This is what makes
the ascent PRESS the wall (no plateau can stop it short). Via `strictMonoOn_of_deriv_pos`. -/
theorem drive_ascent_strictMonoOn
    (v K : ℝ → ℝ) (a b : ℝ)
    (hcont : ContinuousOn K (Set.Icc a b))
    (hderiv : ∀ t ∈ Set.Ioo a b, HasDerivAt K (v (K t)) t)
    (hpos : ∀ t ∈ Set.Ioo a b, 0 < v (K t)) :
    StrictMonoOn K (Set.Icc a b) :=
  strictMonoOn_of_deriv_pos (convex_Icc a b) hcont (fun x hx => by
    rw [interior_Icc] at hx
    rw [(hderiv x hx).deriv]
    exact hpos x hx)

/-! ##########################################################################################
    PART 2 — the SCHA / CLR self-consistent fixed point (rides the R₀ dressing-function tree).
    ########################################################################################## -/

/-- `I₁(0) = 0` (the integrand `e^{0·cosθ}·cosθ = cosθ` integrates to `sinπ − sin0 = 0`). -/
theorem I1_zero : I1 0 = 0 := by
  have h : (∫ θ in (0:ℝ)..π, Real.exp (0 * Real.cos θ) * Real.cos θ) = 0 := by
    have he : (fun θ => Real.exp (0 * Real.cos θ) * Real.cos θ) = fun θ => Real.cos θ := by
      funext θ; simp
    rw [he, integral_cos]; simp
  unfold I1; rw [h, mul_zero]

/-- `I2c(0) = 1/2` (the second cosine moment at zero coupling: `(1/π)∫₀^π cos²θ = (1/π)(π/2)`). -/
theorem I2c_zero : I2c 0 = 1 / 2 := by
  have h : (∫ θ in (0:ℝ)..π, Real.exp (0 * Real.cos θ) * Real.cos θ ^ 2) = π / 2 := by
    have he : (fun θ => Real.exp (0 * Real.cos θ) * Real.cos θ ^ 2)
        = fun θ => Real.cos θ ^ 2 := by funext θ; simp
    rw [he]; exact W2
  unfold I2c
  rw [h]
  field_simp

/-- `R₀(0) = 0` — zero coupling, zero coherence (the trivial fixed point of `K = c·R₀(K)`). -/
theorem R0_zero : R0 0 = 0 := by
  unfold R0; rw [I1_zero, I0_zero]; norm_num

/-- **The susceptibility at zero coupling: `χ(0) = R₀'(0) = 1/2`.** The linear-response slope of the
order parameter at the disordered point, via the second-moment quotient (valid at `K = 0`, unlike the
IBP form `1 − R₀² − R₀/K`): `R₀'(0) = (I2c(0)·I₀(0) − I₁(0)²)/I₀(0)² = ((1/2)·1 − 0)/1 = 1/2`. This is
what makes the trivial fixed point `K = 0` of the SCHA loop UNSTABLE precisely when `c > 2`. -/
theorem hasDerivAt_R0_zero : HasDerivAt R0 (1 / 2) 0 := by
  have hquot : HasDerivAt R0 ((I2c 0 * I0 0 - I1 0 * I1 0) / I0 0 ^ 2) 0 :=
    (hasDerivAt_I1_second_moment 0).div (hasDerivAt_I0 0) (I0_pos 0).ne'
  have hval : (I2c 0 * I0 0 - I1 0 * I1 0) / I0 0 ^ 2 = 1 / 2 := by
    rw [I2c_zero, I0_zero, I1_zero]; norm_num
  rwa [hval] at hquot

/-- **Coherence is bounded: `R₀(K) < 1` for every `K`.** `I₁ < I₀` because
`I₀ − I₁ = (1/π)∫₀^π e^{K cosθ}(1 − cosθ) dθ > 0` (the integrand is strictly positive on `(0, π)`,
where `cos θ < 1` by strict antitonicity of `cos` on `[0, π]`). This is the "eventual negativity"
ingredient of the SCHA fixed point: `R₀(c) < 1 ⇒ g(c) = c·R₀(c) − c < 0`. -/
theorem R0_lt_one (K : ℝ) : R0 K < 1 := by
  have hI0 : 0 < I0 K := I0_pos K
  have hIe : IntervalIntegrable (fun θ => Real.exp (K * Real.cos θ)) MeasureTheory.volume 0 π :=
    (by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ)).intervalIntegrable _ _
  have hIec : IntervalIntegrable (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ)
      MeasureTheory.volume 0 π :=
    (by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ).intervalIntegrable _ _
  have hpos : 0 < ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (1 - Real.cos θ) := by
    refine intervalIntegral.intervalIntegral_pos_of_pos_on
      ((by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ) * (1 - Real.cos θ)).intervalIntegrable _ _)
      (fun θ hθ => ?_) Real.pi_pos
    have hcos : Real.cos θ < 1 := by
      have h0mem : (0:ℝ) ∈ Set.Icc 0 π := ⟨le_refl 0, Real.pi_pos.le⟩
      have hθmem : θ ∈ Set.Icc 0 π := ⟨hθ.1.le, hθ.2.le⟩
      have hlt := Real.strictAntiOn_cos h0mem hθmem hθ.1
      rwa [Real.cos_zero] at hlt
    have h1c : (0:ℝ) < 1 - Real.cos θ := by linarith
    exact mul_pos (Real.exp_pos _) h1c
  have hdiff : I0 K - I1 K
      = (1 / π) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (1 - Real.cos θ) := by
    unfold I0 I1
    rw [← mul_sub, ← intervalIntegral.integral_sub hIe hIec]
    congr 1
    exact intervalIntegral.integral_congr fun θ _ => by ring
  have hlt : I1 K < I0 K := by
    have hpd : 0 < I0 K - I1 K := by rw [hdiff]; exact mul_pos (by positivity) hpos
    linarith
  unfold R0
  exact (div_lt_one hI0).mpr hlt

/-- **The SCHA / CLR self-consistent fixed point exists.** For the CLR self-consistency
`K = c·R₀(K)` with `c = (r/2)·cos(Δφ) > 2` (the CLR per-bond drift `η[c·R₀ − 2K/r]` set to zero,
`α`-paper.tex remark ≈:779; `c` = coupling gain × alignment), there is a POSITIVE fixed point
`K* ∈ (0, c)`. The dressing function `R₀` pins it: the trivial `K = 0` is unstable (`R₀(0) = 0`,
`R₀'(0) = 1/2`, loop slope `c/2 − 1 > 0`, so `g := c·R₀ − id` is positive just above `0`) and turns
down before `c` (`R₀ < 1 ⇒ g(c) < 0`); IVT lands the self-consistent coupling. HONEST: this is
EXISTENCE for `c > 2`. Uniqueness is `BesselTuran.scha_fixed_point_existsUnique_uncond`; the `c ≤ 2`
nonexistence is discharged by `SettledLattice.clr_resting_existsUnique_iff` (`SettledLattice.R0_lt_half`). -/
theorem scha_fixed_point_exists {c : ℝ} (hc : 2 < c) : ∃ K, 0 < K ∧ K = c * R0 K := by
  have hc0 : (0:ℝ) < c := by linarith
  set g : ℝ → ℝ := fun K => c * R0 K - K with hg
  have hgc : Continuous g := by
    rw [hg]; exact (continuous_const.mul continuous_R0).sub continuous_id
  have hg0 : g 0 = 0 := by rw [hg]; simp [R0_zero]
  -- derivative of the loop residual at the trivial fixed point
  have hgderiv : HasDerivAt g (c / 2 - 1) 0 := by
    have h1 : HasDerivAt (fun K => c * R0 K) (c * (1 / 2)) 0 := hasDerivAt_R0_zero.const_mul c
    have h2 := h1.sub (hasDerivAt_id (0:ℝ))
    rw [hg, show c / 2 - 1 = c * (1 / 2) - 1 from by ring]
    exact h2
  have hd : (0:ℝ) < c / 2 - 1 := by linarith
  -- positive residual just above 0 (the trivial fixed point is unstable)
  have hslope := hasDerivAt_iff_tendsto_slope.mp hgderiv
  have hev : ∀ᶠ x in 𝓝[>] (0:ℝ), 0 < g x := by
    have h1 : ∀ᶠ x in 𝓝[>] (0:ℝ), 0 < slope g 0 x :=
      (hslope.mono_left (nhdsGT_le_nhdsNE 0)).eventually_const_lt hd
    filter_upwards [h1, self_mem_nhdsWithin] with x hx hx0
    have hx0' : (0:ℝ) < x := hx0
    rw [slope_def_field, hg0, sub_zero, sub_zero] at hx
    have hmul := mul_pos hx hx0'
    rwa [div_mul_cancel₀ _ hx0'.ne'] at hmul
  have hxc : ∀ᶠ x in 𝓝[>] (0:ℝ), x < c :=
    Filter.Eventually.filter_mono nhdsWithin_le_nhds (Iio_mem_nhds hc0)
  have hfin : ∃ x, 0 < g x ∧ x < c ∧ (0:ℝ) < x := by
    have hall : ∀ᶠ x in 𝓝[>] (0:ℝ), 0 < g x ∧ x < c ∧ (0:ℝ) < x := by
      filter_upwards [hev, hxc, self_mem_nhdsWithin] with x h1 h2 h3
      exact ⟨h1, h2, h3⟩
    exact hall.exists
  obtain ⟨x₁, hgx1, hx1c, hx1pos⟩ := hfin
  -- residual turns negative at c (R₀ < 1)
  have hgcneg : g c < 0 := by
    have hh := mul_lt_mul_of_pos_left (R0_lt_one c) hc0
    rw [mul_one] at hh
    rw [hg]; show c * R0 c - c < 0
    linarith [hh]
  -- IVT on [x₁, c]: g x₁ > 0 > g c ⇒ a root K* ∈ (x₁, c)
  have hx1lec : x₁ ≤ c := le_of_lt hx1c
  have hcontOn : ContinuousOn g (Set.Icc x₁ c) := hgc.continuousOn
  have hmem : (0:ℝ) ∈ Set.Ioo (g c) (g x₁) := ⟨hgcneg, hgx1⟩
  obtain ⟨Kstar, hKmem, hgK⟩ := intermediate_value_Ioo' hx1lec hcontOn hmem
  refine ⟨Kstar, lt_trans hx1pos hKmem.1, ?_⟩
  have hgK0 : c * R0 Kstar - Kstar = 0 := by
    have hh := hgK; rw [hg] at hh; simpa using hh
  linarith [hgK0]

/-! ##########################################################################################
    PART 3 — SCHA UNIQUENESS (single-valued dressed coupling), reduced to the sharp
    susceptibility-gap inequality; carried as an explicit hypothesis.
    ##########################################################################################

The CLR dressed coupling is single-valued iff the self-consistency `K = c·R₀(K)` has AT MOST one
positive root, i.e. iff `K ↦ R₀(K)/K` is injective. The certified derivative
`R₀′ = 1 − R₀² − R₀/K` (`hasDerivAt_R0`) gives

    d/dK (R₀(K)/K) = (K·R₀′(K) − R₀(K)) / K²  =  (K(1 − R₀²) − 2R₀) / K²,

so `R₀/K` is strictly DECREASING on `(0,∞)` exactly when the **sharp susceptibility-gap inequality**

    [SCHA-SHARP]   K·(1 − R₀(K)²) < 2·R₀(K)     for all K > 0

holds. This is a genuine sharp special-function fact — equivalently the modified-Bessel Turán
inequality `I₁(K)² > I₀(K)·I₂(K)` (its `E[cos 2θ] < E[cos θ]²` form under the von Mises measure),
equivalently that `R₀(K)/K` has its supremum `1/2` at the boundary `K → 0⁺` and strictly decreases
thereafter. It is LT-61 Thm 3 (the abelian/S¹ contrast: `g_{S¹}(K)=R₀(K)/K ↓`, boundary max `1/2`)
and is numerically certified (`certs/bessel_ratios/bessel_ratios_cert.py` point 7; the gap goes as
`K³/8 + O(K⁵)` near 0 — smallest but strictly positive there — rising to `1` as `K → ∞`).

It does NOT reduce to the certified lower bound (`R0_deriv_pos`/`R0_lt_one` give only
`R₀ < K(1−R₀²)` and `R₀ < 1`), nor to any pointwise/moment inequality (it is tight at BOTH
endpoints `K→0` and `K→∞`), so it stays HONESTLY CARRIED here as the named hypothesis `hsharp`;
what is landed is the RIGOROUS REDUCTION — uniqueness / single-valuedness modulo exactly this one
inequality. -/

/-- **`R₀(K)/K` is strictly decreasing on `(0,∞)`** — GIVEN the sharp susceptibility-gap inequality
`hsharp : ∀ K>0, K(1−R₀²) < 2R₀` ([SCHA-SHARP] / LT-61 Thm 3, carried; numerically certified). The
derivative is `(K(1−R₀²) − 2R₀)/K² < 0` (via the certified `hasDerivAt_R0`), so
`strictAntiOn_of_deriv_neg` on the convex ray `(0,∞)` gives strict antitonicity — the CLR dressed
coupling dial `R₀/K` is invertible, hence the self-consistent coupling is single-valued. -/
theorem R0_div_id_strictAntiOn
    (hsharp : ∀ K : ℝ, 0 < K → K * (1 - R0 K ^ 2) < 2 * R0 K) :
    StrictAntiOn (fun K => R0 K / K) (Set.Ioi (0:ℝ)) := by
  have hcontOn : ContinuousOn (fun K => R0 K / K) (Set.Ioi (0:ℝ)) :=
    continuous_R0.continuousOn.div continuous_id'.continuousOn
      (fun x hx => (show (0:ℝ) < x from hx).ne')
  refine strictAntiOn_of_deriv_neg (convex_Ioi 0) hcontOn (fun x hx => ?_)
  rw [interior_Ioi] at hx
  have hxpos : (0:ℝ) < x := hx
  have hxne : x ≠ 0 := hxpos.ne'
  have hHD : HasDerivAt (fun K => R0 K / K) ((x * (1 - R0 x ^ 2) - 2 * R0 x) / x ^ 2) x := by
    have h := (hasDerivAt_R0 x hxne).div (hasDerivAt_id' x) hxne
    convert h using 1
    field_simp
    ring
  rw [hHD.deriv]
  apply div_neg_of_neg_of_pos
  · linarith [hsharp x hxpos]
  · exact pow_pos hxpos 2

/-- **At most one positive self-consistent coupling** — GIVEN [SCHA-SHARP] (`hsharp`, carried). Any
two positive fixed points `K₁ = c·R₀(K₁)`, `K₂ = c·R₀(K₂)` of the CLR self-consistency coincide:
both give `R₀(Kᵢ)/Kᵢ = 1/c`, and `R₀/K` is injective by `R0_div_id_strictAntiOn`. -/
theorem scha_fixed_point_unique
    (hsharp : ∀ K : ℝ, 0 < K → K * (1 - R0 K ^ 2) < 2 * R0 K)
    {c : ℝ} (hc : 2 < c)
    {K1 K2 : ℝ} (h1pos : 0 < K1) (h1 : K1 = c * R0 K1)
    (h2pos : 0 < K2) (h2 : K2 = c * R0 K2) : K1 = K2 := by
  have hc0 : (0:ℝ) < c := by linarith
  have hval : ∀ {K : ℝ}, 0 < K → K = c * R0 K → R0 K / K = 1 / c := by
    intro K hKpos hK
    have hmul : R0 K * c = K := by rw [mul_comm]; exact hK.symm
    have hR0 : R0 K = K / c := eq_div_of_mul_eq hc0.ne' hmul
    rw [hR0]; field_simp
  have e1 : R0 K1 / K1 = 1 / c := hval h1pos h1
  have e2 : R0 K2 / K2 = 1 / c := hval h2pos h2
  have heq : (fun K => R0 K / K) K1 = (fun K => R0 K / K) K2 := by
    show R0 K1 / K1 = R0 K2 / K2; rw [e1, e2]
  exact (R0_div_id_strictAntiOn hsharp).injOn h1pos h2pos heq

/-- **The CLR dressed coupling is WELL-DEFINED (single-valued)** — GIVEN [SCHA-SHARP] (`hsharp`,
carried; LT-61 Thm 3, numerically certified). For `c = (r/2)cos(Δφ) > 2` there is a UNIQUE positive
self-consistent coupling `K* = c·R₀(K*)`. Existence is `scha_fixed_point_exists` (unconditional);
uniqueness is `scha_fixed_point_unique` (`R₀/K` strictly antitone ⇒ the dial `R₀/K = 1/c` has one
preimage). This makes the CLR fixed-point coupling a single-valued function of `c` on `c > 2`. -/
theorem scha_fixed_point_existsUnique
    (hsharp : ∀ K : ℝ, 0 < K → K * (1 - R0 K ^ 2) < 2 * R0 K)
    {c : ℝ} (hc : 2 < c) : ∃! K, 0 < K ∧ K = c * R0 K := by
  obtain ⟨K0, hK0pos, hK0fix⟩ := scha_fixed_point_exists hc
  refine ⟨K0, ⟨hK0pos, hK0fix⟩, ?_⟩
  rintro K ⟨hKpos, hKfix⟩
  exact scha_fixed_point_unique hsharp hc hKpos hKfix hK0pos hK0fix

/-! ##########################################################################################
    PART 4 — the MULTI-DIM (DECOUPLED) reduced ascent, and the composed converge-and-pin.
    ##########################################################################################

The DECOUPLED (product) case of the reduced L2: each coordinate `Kᵢ` runs its own saturated ascent
against its own wall `wᵢ`, with NO cross-coupling. The product trajectory converges to the product
wall coordinatewise. HONEST: this is the decoupled case (rides the 1-D theorem componentwise via
`tendsto_pi_nhds`); the COUPLED N-body T-PD flow (where the drive on `Kᵢ` depends on the whole
vector) is NOT this and stays CARRIED FRONTIER (`RG_BRIDGE_IDENTITY_2026-07-05.md`). -/

/-- **Multi-dim DECOUPLED reduced L2: the product ascent converges to the product wall.** If each
coordinate `Kᵢ : ℝ → ℝ` is a projected/saturated ascent against its own wall `wᵢ` with
interior-fixed-point-free drive `vᵢ` (the hypotheses of `saturated_ascent_tendsto_wall`, held
COORDINATEWISE — no cross-coupling), then the product flow `t ↦ (i ↦ Kᵢ t)` converges to the product
wall `(i ↦ wᵢ)` in the product topology. Proof: `tendsto_pi_nhds` reduces convergence to the
componentwise 1-D theorem. HONEST: the DECOUPLED case only; the coupled T-PD flow is CARRIED. -/
theorem product_saturated_ascent_tendsto_wall {ι : Type*}
    (v : ι → ℝ → ℝ) (K : ι → ℝ → ℝ) (w : ι → ℝ)
    (hmono : ∀ i, Monotone (K i))
    (hbdd : ∀ i, ∀ t, K i t ≤ w i)
    (hstart : ∀ i, K i 0 < w i)
    (hcont : ∀ i, ContinuousOn (v i) (Set.Icc (K i 0) (w i)))
    (hpos : ∀ i, ∀ x ∈ Set.Ico (K i 0) (w i), 0 < v i x)
    (hode : ∀ i, ∀ t, 0 ≤ t → K i t < w i → HasDerivAt (K i) (v i (K i t)) t) :
    Filter.Tendsto (fun t => fun i => K i t) Filter.atTop (𝓝 (fun i => w i)) := by
  rw [tendsto_pi_nhds]
  intro i
  exact saturated_ascent_tendsto_wall (v i) (K i) (w i)
    (hmono i) (hbdd i) (hstart i) (hcont i) (hpos i) (hode i)

/-- **The reduced L2 chain, seamless: converges to the wall AND is pinned there with `μ > 0`.**
Composes `saturated_ascent_tendsto_wall` (DYNAMICS: `K(t) → w`) with `edge_law_pinned` (STATICS: the
active-constraint KKT multiplier at `w`). The link `hlink : deriv f w = − v w` says the ascent drive
IS the downhill objective's negative gradient (gradient ascent on `−f`), and `hg' : deriv g w = 1`
that the saturation constraint `g(K)=K−w` has unit outward slope. Then the static multiplier equals
the DYNAMICAL drive at the wall: `μ = v w = − deriv f w > 0`. One composed statement tying the L2
dynamics to the Edge-Law statics (the nonvanishing-gradient hypothesis `hf'` is the repel cert
`V′(K_BKT) = −0.1192·η ≠ 0`). -/
theorem reduced_l2_converges_and_pinned
    (v K f g : ℝ → ℝ) (w : ℝ)
    (hmono : Monotone K) (hbdd : ∀ t, K t ≤ w) (hstart : K 0 < w)
    (hcont : ContinuousOn v (Set.Icc (K 0) w))
    (hpos : ∀ x ∈ Set.Ico (K 0) w, 0 < v x)
    (hode : ∀ t, 0 ≤ t → K t < w → HasDerivAt K (v (K t)) t)
    (hf : DifferentiableAt ℝ f w) (hg : DifferentiableAt ℝ g w)
    (hmin : IsLocalMinOn f {K | g K ≤ 0} w) (hfeas : g w ≤ 0)
    (hcq : g w = 0 → deriv g w ≠ 0) (hf' : deriv f w ≠ 0)
    (hlink : deriv f w = - v w) (hg' : deriv g w = 1) :
    Filter.Tendsto K Filter.atTop (𝓝 w) ∧
      g w = 0 ∧ ∃ μ : ℝ, 0 < μ ∧ μ = v w ∧ deriv f w + μ * deriv g w = 0 := by
  refine ⟨saturated_ascent_tendsto_wall v K w hmono hbdd hstart hcont hpos hode, ?_⟩
  obtain ⟨hg0, μ, hμpos, hstat⟩ := edge_law_pinned f g w hf hg hmin hfeas hcq hf'
  have hμv : μ = v w := by
    have h := hstat; rw [hlink, hg'] at h; linarith
  exact ⟨hg0, μ, hμpos, hμv, hstat⟩

/-! ##########################################################################################
    Node records (unforgeable DAG entries) — 4 new nodes.
    ########################################################################################## -/

/-- L2 REDUCED (1-D) — the constrained-ascent convergence-to-wall theorem. -/
def node_saturated_ascent_tendsto_wall : NodeMeta :=
  { decl := ``saturated_ascent_tendsto_wall, rung := 0, kind := .proven, root := .mathematics,
    title := "L2 REDUCED (1-D): constrained ascent with interior-fixed-point-free drive converges to the wall with μ>0 — the network-level L2 stays FRONTIER (K(t)→w for a monotone, wall-bounded, drive-following trajectory whose drive v>0 on [K0,w); extreme-value theorem + Lagrange MVT + tendsto_atTop_ciSup); the invariance hypotheses ARE the projection/saturation guarantees, the N-body T-PD flow + 7 missing L2 lemmas are NOT closed here; (iii) at the wall the active-constraint multiplier μ=v(w)>0 IS edge_law_pinned, discharged by the repel cert (drift +0.1192·η at 2/π, well K*=2.7242)",
    paper := "foundation/docs/RG_BRIDGE_IDENTITY_2026-07-05.md (L2/T-PD scoping); docs/L1_STIFFNESS_SCOPING_2026-07-05.md; ties VortexMarginality.edge_law_pinned + certs/clr_repulsion/repel_cert.py" }

/-- Companion: the ascent is strictly increasing below the wall (no interior fixed point). -/
def node_drive_ascent_strictMonoOn : NodeMeta :=
  { decl := ``drive_ascent_strictMonoOn, rung := 0, kind := .proven, root := .mathematics,
    title := "constrained ascent is STRICTLY increasing below the wall: drive v(K t)>0 on (a,b) ⇒ StrictMonoOn K [a,b] (interior-fixed-point-free ⇒ reaches every intermediate level; strictMonoOn_of_deriv_pos) — the 'monotone + no interior fixed point' half of the reduced L2",
    paper := "foundation/docs/RG_BRIDGE_IDENTITY_2026-07-05.md §2 (CLR-FLOW below the edge); companion to saturated_ascent_tendsto_wall" }

/-- The SCHA / CLR self-consistent fixed point exists (pinned by the dressing function R₀). -/
def node_scha_fixed_point_exists : NodeMeta :=
  { decl := ``scha_fixed_point_exists, rung := 0, kind := .proven, root := .mathematics,
    title := "SCHA/CLR self-consistent fixed point EXISTS: c=(r/2)cos>2 ⇒ ∃ K*∈(0,c), K*=c·R₀(K*) — the CLR per-bond fixed point (clrDrift zero) pinned by the thermal-average dressing R₀ (trivial K=0 unstable: R₀(0)=0, χ(0)=R₀'(0)=1/2, loop slope c/2−1>0; R₀<1 ⇒ g(c)<0; IVT). CENTRAL PHYSICS CANDIDATE: R₀=⟨cos⟩_vonMises is a thermal average, so CLR renormalizes the SCHA-half by construction and the band supplies the vortex-half (2/π enters as the constraint boundary, NOT the Kosterlitz flow fixed point — that reading REFUTED). HONEST: existence for c>2 here; uniqueness is PROVEN (BesselTuran.scha_fixed_point_existsUnique_uncond) and c≤2-nonexistence is PROVEN (SettledLattice.clr_resting_existsUnique_iff via R0_lt_half); [H-STIFF] stays CARRIED FRONTIER",
    paper := "α-paper.tex remark ≈:779 (K_ij=(r/2)cos(Δθ)R₀(K_ij)); CLR.lean clrDrift; foundation/docs/L1_STIFFNESS_SCOPING_2026-07-05.md; RG_BRIDGE_IDENTITY_2026-07-05.md (Kosterlitz-identity REFUTED)" }

/-- Coherence bounded: R₀ < 1 (the eventual-negativity ingredient of the SCHA fixed point). -/
def node_R0_lt_one : NodeMeta :=
  { decl := ``R0_lt_one, rung := 0, kind := .proven, root := .mathematics,
    title := "coherence bounded: R₀(K) < 1 for every K (I₁ < I₀ via ∫₀^π e^{K cosθ}(1−cosθ) dθ > 0, cos θ<1 strictly on (0,π)) — the order parameter never saturates at finite coupling; the 'eventual negativity' ingredient g(c)=c·R₀(c)−c<0 of the SCHA fixed point",
    paper := "supporting fact for scha_fixed_point_exists; von Mises order parameter R₀=I₁/I₀ (Bessel.lean)" }

/-- `R₀(K)/K` strictly antitone on (0,∞) — the invertible dressed-coupling dial (modulo [SCHA-SHARP]). -/
def node_R0_div_id_strictAntiOn : NodeMeta :=
  { decl := ``R0_div_id_strictAntiOn, rung := 0, kind := .proven, root := .mathematics,
    title := "R₀(K)/K STRICTLY ANTITONE on (0,∞) — GIVEN the sharp susceptibility-gap inequality [SCHA-SHARP] K(1−R₀²)<2R₀ (carried hypothesis hsharp; = the modified-Bessel Turán inequality I₁²>I₀·I₂, = R₀/K boundary-max 1/2 strictly decreasing, LT-61 Thm 3, numerically certified certs/bessel_ratios point 7; gap ~K³/8 near 0, →1 at ∞, tight at BOTH ends so NOT reducible to R0_deriv_pos's lower bound R₀<K(1−R₀²) nor any moment inequality). Proof: d/dK(R₀/K)=(K(1−R₀²)−2R₀)/K²<0 via certified hasDerivAt_R0 + strictAntiOn_of_deriv_neg. The dressed-coupling dial R₀/K=1/c is invertible ⇒ single-valued fixed point",
    paper := "carried: [SCHA-SHARP] = LT-61 Thm 3 (abelian/S¹ g(K)=R₀/K ↓, boundary max 1/2); certs/bessel_ratios/bessel_ratios_cert.py point 7; rides hasDerivAt_R0 (BesselDeriv) + continuous_R0 (EntropySpectrum)" }

/-- The CLR dressed coupling is single-valued: unique positive SCHA fixed point (modulo [SCHA-SHARP]). -/
def node_scha_fixed_point_existsUnique : NodeMeta :=
  { decl := ``scha_fixed_point_existsUnique, rung := 0, kind := .proven, root := .mathematics,
    title := "CLR dressed coupling WELL-DEFINED (single-valued): for c=(r/2)cos>2 there is a UNIQUE positive K*=c·R₀(K*) — existence unconditional (scha_fixed_point_exists), uniqueness GIVEN [SCHA-SHARP] (hsharp: K(1−R₀²)<2R₀ ∀K>0, carried; R₀/K strictly antitone ⇒ the dial R₀/K=1/c has one preimage, R0_div_id_strictAntiOn.injOn). RIGOROUS REDUCTION: single-valuedness modulo exactly the one sharp Turán/LT-61-Thm-3 inequality (numerically certified), which stays HONESTLY CARRIED — it is tight at both K→0 and K→∞ and does not reduce to the certified lower bound",
    paper := "existence: scha_fixed_point_exists; uniqueness carried on [SCHA-SHARP]=LT-61 Thm 3 (certs/bessel_ratios point 7); makes K* a single-valued function of c on c>2" }

/-- Multi-dim DECOUPLED reduced L2: the product ascent converges to the product wall (coupled CARRIED). -/
def node_product_saturated_ascent_tendsto_wall : NodeMeta :=
  { decl := ``product_saturated_ascent_tendsto_wall, rung := 0, kind := .proven, root := .mathematics,
    title := "multi-dim DECOUPLED reduced L2: coordinatewise saturated ascents (each Kᵢ monotone, wall-bounded, drive vᵢ>0 on [Kᵢ0,wᵢ), no cross-coupling) ⇒ the product flow t↦(i↦Kᵢ t) → the product wall (i↦wᵢ) in the product topology (tendsto_pi_nhds reduces to the componentwise 1-D saturated_ascent_tendsto_wall). HONEST: the DECOUPLED/product case ONLY; the coupled N-body T-PD flow (drive on Kᵢ depends on the whole vector) is NOT this and stays CARRIED FRONTIER",
    paper := "foundation/docs/RG_BRIDGE_IDENTITY_2026-07-05.md (L2/T-PD scoping — coupled case CARRIED); rides saturated_ascent_tendsto_wall componentwise via mathlib tendsto_pi_nhds" }

/-- Composed reduced L2: converges to the wall AND pinned there with μ = v(w) = −f′(w) > 0. -/
def node_reduced_l2_converges_and_pinned : NodeMeta :=
  { decl := ``reduced_l2_converges_and_pinned, rung := 0, kind := .proven, root := .mathematics,
    title := "reduced L2 SEAMLESS (dynamics+statics in one statement): under the saturated-ascent hypotheses PLUS the Edge-Law/KKT hypotheses at the wall w, with the link deriv f w = −v w (drive = downhill objective's negative gradient) and deriv g w = 1 (unit outward constraint slope): K(t)→w AND the constraint is active (g w=0) with the KKT multiplier equal to the DYNAMICAL drive at the wall, μ = v w = −deriv f w > 0. Composes saturated_ascent_tendsto_wall (dynamics) with edge_law_pinned (statics); the nonvanishing-gradient hf' is the repel cert V′(K_BKT)=−0.1192·η≠0",
    paper := "foundation/docs/L2_PRECHECK_2026-07-05.md; EDGE_LAW_PINNING_2026-07-04.md §2,4,7; composes saturated_ascent_tendsto_wall + VortexMarginality.edge_law_pinned; certs/clr_repulsion/repel_cert.py" }

end Foundation.Rung0
