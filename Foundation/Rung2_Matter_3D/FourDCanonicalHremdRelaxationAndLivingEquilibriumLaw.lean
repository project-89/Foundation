import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw

/-!
# Module 118 (Rung 2.21 / Target 3C-2 — Globally Relaxed 4D CDT via Canonical Tight-`N_4`
# Shared-`K_4` `R_1`-H-REMD & 3-Arm Equilibrated Living `CliffordCLR`: `EXP-LP-118`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (Closing `EXP-LP-117`'s Global Relaxation & Causal-Feedback Barriers):**
In `EXP-LP-117 R2`, lifting `CDT_MAX_T_SLICES` and switching to total-`N_4` fixing cut between-replica
variance sharply, but two structural limitations kept global relaxation unfinished:
(i) over-soft volume fixing (`ε = 0.05 / N_4`) permitted `±15%` volume drift that weakened canonical
zero-sum stalk drainage, while pure local moves remained trapped in Warm-vs-Cold multi-droplet
hysteresis; and (ii) comparing Living `L_Align_57` only against Frozen (`dK/dt = 0`) did not
empirically isolate live geometric curvature feedback `c(G) < 1` from the uncoupled `c ≡ 1` ODE.

Module 118 and its companion experiment `EXP-LP-118` establish the exact mathematical foundations
and full empirical audit of canonical tight-`N_4` shared-`K_4` `R_1`-H-REMD global relaxation and
3-arm Living `CliffordCLR` equilibration:
1. **Part 1 (`.mathematics`):** Exact `S^1` time-translation invariance of the Fourier dipole
   amplitude `R_1(V) = ‖∑_t V(t) exp(2πi t / T)‖` (zero pinned center slice `t_0`), exact shared-`K_4`
   Hamiltonian Replica Exchange (H-REMD) Metropolis-Hastings swap detailed balance (with exact
   cancellation of `S_phys` and `K_4`), and exact unbiased physical Boltzmann marginal at `λ = 0`.
2. **Part 2 (`.mathematics`):** Canonical tight total-`N_4` volume-fixing variance suppression
   (`relVar(c_canon) / relVar(c_soft) = c_soft / c_canon`), restoring back-pressure amplification
   (`|μ_canon| / |μ_soft| = c_canon / c_soft`), asymptotic `1 / (2 c N_4) → 0` volume concentration,
   and exact zero-sum canonical stalk drainage (`ΔV_stalk = -ΔV_blob < 0`).
3. **Part 3 (`.mathematics`):** Unconditional causal 3-arm Living `CliffordCLR` Bessel root
   separation using `Foundation.Rung0.gS1_strictAnti` (`R_0(K)/K` strictly decreasing on `(0, ∞)`):
   for any non-trivial geometric curvature alignment `0 < c < 1` and `r > 0`, any positive coupled
   living root `K_liv` satisfies `K_liv < K_1` strictly below the uncoupled `c ≡ 1` root `K_1`,
   inducing strict separation in the injective CDT coupling plane `(κ_0, Δ)`, alongside the exact
   two-start Warm-vs-Cold zero-hysteresis closure inequality (`|X_W - X_C| ≤ 2 ε`).
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive bridge & non-vacuous witness
   instantiating any Rung-0 `SubstrateSpec S` (`r_4D = 5`) via Module 117 onto the explicitly
   projected conjuncts of Parts 1–3. *(Hard boundary: exact algebraic, analytic, and statistical
   equilibrium laws; realized H-REMD round-trip mixing, hysteresis collapse, 3-arm Living vs.
   uncoupled `c ≡ 1` vs. Frozen equilibration, and relaxed `a/ℓ_Pl(N_4)` scaling are audited
   empirically in `EXP-LP-118`.)*
-/

namespace Foundation.Rung2.FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
open Foundation.Rung2.LivingFluidRewiringResolutionScalingWepAndCdtFssLaw
open Foundation.Rung2.AutonomousThermalShearMeltingFluidRawHopLaw
open Foundation.Rung2.FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw

noncomputable section

/-! ##########################################################################################
    PART 1: EXACT `S^1`-INVARIANT DIPOLE `R_1` & SHARED-`K_4` H-REMD DETAILED BALANCE
    ########################################################################################## -/

section Part1S1InvariantDipoleAndHremdDetailedBalance

/-- Complex first Fourier harmonic (`k = 1`) of a discrete `T`-slice 3-volume profile
`V : Fin T → ℝ` on the periodic time circle `S^1`. -/
def s1DipoleAmplitude (T : ℕ) (V : Fin T → ℝ) : ℂ :=
  ∑ t : Fin T, (V t : ℂ) * Complex.exp (2 * ↑Real.pi * Complex.I * (t.1 : ℂ) / (T : ℂ))

/-- Translation-invariant `S^1` droplet dipole order parameter `R_1(V) = ‖Z_1(V)‖`. -/
def s1DipoleMag (T : ℕ) (V : Fin T → ℝ) : ℝ :=
  ‖s1DipoleAmplitude T V‖

/-- Circular time-slice translation of a `T`-slice profile by `s` steps on `S^1`. -/
def shiftProfile (T : ℕ) (hT : 0 < T) (s : ℕ) (V : Fin T → ℝ) : Fin T → ℝ :=
  fun t => V ⟨(t.1 + s) % T, Nat.mod_lt _ hT⟩

/-- Tilted H-REMD action `S_λ(G) = S_phys(G) - λ R_1(G)` for auxiliary dipole coupling `λ`. -/
def hremdTiltedAction (S_phys lam R1 : ℝ) : ℝ :=
  S_phys - lam * R1

/-- Unnormalized two-replica joint Boltzmann weight `exp(-S_a) * exp(-S_b)`. -/
def hremdJointWeight (Sa Sb : ℝ) : ℝ :=
  Real.exp (-Sa) * Real.exp (-Sb)

/-- Exact shared-`K_4` H-REMD swap action difference
`ΔS_swap = -(λ_b - λ_a) * (R1_a - R1_b)` (independent of `S_phys` and `K_4`). -/
def hremdSwapDeltaS (lam_a lam_b R1_a R1_b : ℝ) : ℝ :=
  -((lam_b - lam_a) * (R1_a - R1_b))

private lemma exp_shift_phase_factor (T : ℕ) (hT : 0 < T) (s : ℕ) (t : Fin T) :
    Complex.exp (2 * ↑Real.pi * Complex.I * (t.1 : ℂ) / (T : ℂ)) =
      Complex.exp (-(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ))) *
        Complex.exp (2 * ↑Real.pi * Complex.I * (((t.1 + s) % T : ℕ) : ℂ) / (T : ℂ)) := by
  have hTne : (T : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hT)
  set q : ℕ := (t.1 + s) / T
  set r : ℕ := (t.1 + s) % T
  have hdiv : (t.1 + s : ℕ) = T * q + r := (Nat.div_add_mod (t.1 + s) T).symm
  have hdivC : (t.1 : ℂ) + (s : ℂ) = (T : ℂ) * (q : ℂ) + (r : ℂ) := by
    exact_mod_cast hdiv
  have hmod : (r : ℂ) = (t.1 : ℂ) + (s : ℂ) - (T : ℂ) * (q : ℂ) := by
    linear_combination -hdivC
  have hexp_eq :
      2 * ↑Real.pi * Complex.I * (t.1 : ℂ) / (T : ℂ) =
        (-(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ)) +
          2 * ↑Real.pi * Complex.I * (r : ℂ) / (T : ℂ)) +
          ((q : ℤ) : ℂ) * (2 * ↑Real.pi * Complex.I) := by
    rw [hmod]
    simp only [Int.cast_natCast]
    field_simp [hTne]
    ring
  rw [hexp_eq, Complex.exp_add, Complex.exp_int_mul_two_pi_mul_I, mul_one, Complex.exp_add]

private lemma norm_exp_neg_phase (T : ℕ) (s : ℕ) :
    ‖Complex.exp (-(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ)))‖ = 1 := by
  have hrew :
      -(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ)) =
        ((-(2 * Real.pi * (s : ℝ) / (T : ℝ)) : ℝ) : ℂ) * Complex.I := by
    push_cast
    ring
  rw [hrew, Complex.norm_exp_ofReal_mul_I]

private lemma s1DipoleAmplitude_shift (T : ℕ) (hT : 0 < T) (s : ℕ) (V : Fin T → ℝ) :
    s1DipoleAmplitude T (shiftProfile T hT s V) =
      Complex.exp (-(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ))) * s1DipoleAmplitude T V := by
  haveI : NeZero T := ⟨Nat.ne_of_gt hT⟩
  let sFin : Fin T := ⟨s % T, Nat.mod_lt s hT⟩
  unfold s1DipoleAmplitude shiftProfile
  rw [Finset.mul_sum]
  have hterm :
      ∀ t : Fin T,
        (V ⟨(t.1 + s) % T, Nat.mod_lt _ hT⟩ : ℂ) *
            Complex.exp (2 * ↑Real.pi * Complex.I * (t.1 : ℂ) / (T : ℂ)) =
          Complex.exp (-(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ))) *
            ((V ⟨(t.1 + s) % T, Nat.mod_lt _ hT⟩ : ℂ) *
              Complex.exp (2 * ↑Real.pi * Complex.I * (((t.1 + s) % T : ℕ) : ℂ) / (T : ℂ))) := by
    intro t
    rw [exp_shift_phase_factor T hT s t]
    ring
  have hfin : ∀ t : Fin T, (⟨(t.1 + s) % T, Nat.mod_lt _ hT⟩ : Fin T) = t + sFin := by
    intro t
    apply Fin.ext
    change (t.1 + s) % T = (t.1 + s % T) % T
    exact (Nat.add_mod_mod t.1 s T).symm
  calc
    ∑ t : Fin T, (V ⟨(t.1 + s) % T, Nat.mod_lt _ hT⟩ : ℂ) *
        Complex.exp (2 * ↑Real.pi * Complex.I * (t.1 : ℂ) / (T : ℂ))
      = ∑ t : Fin T, Complex.exp (-(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ))) *
          ((V ⟨(t.1 + s) % T, Nat.mod_lt _ hT⟩ : ℂ) *
            Complex.exp (2 * ↑Real.pi * Complex.I * (((t.1 + s) % T : ℕ) : ℂ) / (T : ℂ))) := by
          refine Finset.sum_congr rfl ?_
          intro t _
          exact hterm t
    _ = ∑ t : Fin T, Complex.exp (-(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ))) *
          ((V (t + sFin) : ℂ) *
            Complex.exp (2 * ↑Real.pi * Complex.I * ((t + sFin).1 : ℂ) / (T : ℂ))) := by
          refine Finset.sum_congr rfl ?_
          intro t _
          have hv : ((t.1 + s) % T : ℕ) = (t + sFin).1 := congrArg Fin.val (hfin t)
          rw [hfin t, hv]
    _ = ∑ u : Fin T, Complex.exp (-(2 * ↑Real.pi * Complex.I * (s : ℂ) / (T : ℂ))) *
          ((V u : ℂ) * Complex.exp (2 * ↑Real.pi * Complex.I * (u.1 : ℂ) / (T : ℂ))) := by
          exact Fintype.sum_equiv (Equiv.addRight sFin) _ _ (fun _ => rfl)

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Exact `S^1` Time-Translation Invariance:** For every `T > 0`, integer slice shift `s`,
  and spatial volume profile `V : Fin T → ℝ`, `s1DipoleMag T (shiftProfile T hT s V) = s1DipoleMag T V`
  (zero pinned center slice `t_0`);
- **(1B) Exact Shared-`K_4` H-REMD Swap Action Cancellation & Detailed Balance:** For any physical
  actions `S_a, S_b`, auxiliary couplings `λ_a, λ_b`, and dipole magnitudes `R1_a, R1_b`:
  - `(hremdTiltedAction S_b λ_a R1_b + hremdTiltedAction S_a λ_b R1_a) - (hremdTiltedAction S_a λ_a R1_a + hremdTiltedAction S_b λ_b R1_b) = hremdSwapDeltaS λ_a λ_b R1_a R1_b`
    (independent of `S_a`, `S_b`, and shared `K_4`), and
  - exact Metropolis-Hastings swap detailed balance holds identically:
    `π(a, b) * min 1 (exp (-ΔS_swap)) = π(b, a) * min 1 (exp (ΔS_swap))`;
- **(1C) Exact Unbiased Physical Marginal at `λ = 0`:** Setting `λ = 0` recovers the exact
  unbiased physical action `S_phys` and Boltzmann weight `exp (-S_phys)` identically. -/
theorem s1_dipole_invariance_and_shared_k4_hremd_detailed_balance_law :
    (∀ (T : ℕ) (hT : 0 < T) (s : ℕ) (V : Fin T → ℝ),
      s1DipoleMag T (shiftProfile T hT s V) = s1DipoleMag T V) ∧
    (∀ S_a S_b lam_a lam_b R1_a R1_b : ℝ,
      (hremdTiltedAction S_b lam_a R1_b + hremdTiltedAction S_a lam_b R1_a) -
          (hremdTiltedAction S_a lam_a R1_a + hremdTiltedAction S_b lam_b R1_b) =
        hremdSwapDeltaS lam_a lam_b R1_a R1_b ∧
      hremdJointWeight (hremdTiltedAction S_a lam_a R1_a) (hremdTiltedAction S_b lam_b R1_b) *
          min 1 (Real.exp (-hremdSwapDeltaS lam_a lam_b R1_a R1_b)) =
        hremdJointWeight (hremdTiltedAction S_b lam_a R1_b) (hremdTiltedAction S_a lam_b R1_a) *
          min 1 (Real.exp (hremdSwapDeltaS lam_a lam_b R1_a R1_b))) ∧
    (∀ S_phys R1 : ℝ,
      hremdTiltedAction S_phys 0 R1 = S_phys ∧
      Real.exp (-hremdTiltedAction S_phys 0 R1) = Real.exp (-S_phys)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro T hT s V
    unfold s1DipoleMag
    rw [s1DipoleAmplitude_shift T hT s V, norm_mul, norm_exp_neg_phase T s, one_mul]
  · intro S_a S_b lam_a lam_b R1_a R1_b
    have hdiff :
        (hremdTiltedAction S_b lam_a R1_b + hremdTiltedAction S_a lam_b R1_a) -
            (hremdTiltedAction S_a lam_a R1_a + hremdTiltedAction S_b lam_b R1_b) =
          hremdSwapDeltaS lam_a lam_b R1_a R1_b := by
      unfold hremdTiltedAction hremdSwapDeltaS
      ring
    refine ⟨hdiff, ?_⟩
    set dS := hremdSwapDeltaS lam_a lam_b R1_a R1_b
    unfold hremdJointWeight
    rcases le_or_gt 0 dS with hge | hlt
    · have h1 : Real.exp (-dS) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
      have h2 : 1 ≤ Real.exp dS := Real.one_le_exp hge
      rw [min_eq_right h1, min_eq_left h2, mul_one]
      rw [← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
      congr 1
      linear_combination hdiff
    · have h1 : 1 ≤ Real.exp (-dS) := Real.one_le_exp (by linarith)
      have h2 : Real.exp dS ≤ 1 := Real.exp_le_one_iff.mpr (le_of_lt hlt)
      rw [min_eq_left h1, min_eq_right h2, mul_one]
      rw [← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
      congr 1
      linear_combination hdiff
  · intro S_phys R1
    unfold hremdTiltedAction
    simp

end Part1S1InvariantDipoleAndHremdDetailedBalance

/-! ##########################################################################################
    PART 2: CANONICAL TIGHT TOTAL-`N_4` VOLUME-FIXING & ZERO-SUM STALK DRAINAGE LAW
    ########################################################################################## -/

section Part2CanonicalVolumeFixingAndZeroSumStalkDrainage

/-- Gaussian relative variance of total 4-volume `σ²(N_4) / N_4² = 1 / (2 c_vol N_4)` under
quadratic volume fixing `ε (N_4 - N_4_bar)²` with `ε = c_vol / N_4_bar`. -/
def n4RelativeVariance (c_vol N4 : ℝ) : ℝ :=
  1 / (2 * c_vol * N4)

/-- Global volume-fixing restoring back-pressure `μ_vol = ∂S / ∂N_4 = 2 (c_vol / N_4_bar) (N_4 - N_4_bar)`. -/
def n4Backpressure (c_vol N4_bar N4 : ℝ) : ℝ :=
  2 * (c_vol / N4_bar) * (N4 - N4_bar)

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly for canonical tight total-`N_4` quadratic volume fixing `ε = c_vol / N_4_bar`:
- **(2A) Strict Relative-Variance Suppression & Back-Pressure Amplification:** For `0 < c_soft < c_canon`
  and `0 < N4`:
  - `n4RelativeVariance c_canon N4 = (c_soft / c_canon) * n4RelativeVariance c_soft N4` and
    `n4RelativeVariance c_canon N4 < n4RelativeVariance c_soft N4`,
  - for any nonzero excursion `N4 ≠ N4_bar` (`0 < N4_bar`),
    `|n4Backpressure c_canon N4_bar N4| = (c_canon / c_soft) * |n4Backpressure c_soft N4_bar N4|`
    and `|n4Backpressure c_soft N4_bar N4| < |n4Backpressure c_canon N4_bar N4|`;
- **(2B) Asymptotic Canonical Concentration:** For any fixed `c_vol > 0`,
  `n4RelativeVariance c_vol N4 → 0` as `N4 → ∞`;
- **(2C) Exact Zero-Sum Canonical Stalk Drainage:** Under conserved total spatial volume
  `V_blob + V_stalk = N3_SL = V_blob' + V_stalk'`, any blob condensation `V_blob < V_blob'` forces
  exact equal-and-opposite stalk drainage `V_stalk' - V_stalk = -(V_blob' - V_blob) < 0`. -/
theorem canonical_tight_n4_fixing_backpressure_and_zero_sum_stalk_law :
    (∀ c_soft c_canon N4 : ℝ, 0 < c_soft → c_soft < c_canon → 0 < N4 →
      n4RelativeVariance c_canon N4 = (c_soft / c_canon) * n4RelativeVariance c_soft N4 ∧
      n4RelativeVariance c_canon N4 < n4RelativeVariance c_soft N4) ∧
    (∀ c_soft c_canon N4_bar N4 : ℝ, 0 < c_soft → c_soft < c_canon → 0 < N4_bar → N4 ≠ N4_bar →
      |n4Backpressure c_canon N4_bar N4| = (c_canon / c_soft) * |n4Backpressure c_soft N4_bar N4| ∧
      |n4Backpressure c_soft N4_bar N4| < |n4Backpressure c_canon N4_bar N4|) ∧
    (∀ c_vol : ℝ, 0 < c_vol →
      Filter.Tendsto (fun N4 : ℝ => n4RelativeVariance c_vol N4) Filter.atTop (nhds 0)) ∧
    (∀ V_blob V_stalk V_blob' V_stalk' N3_SL : ℝ,
      V_blob + V_stalk = N3_SL → V_blob' + V_stalk' = N3_SL → V_blob < V_blob' →
      V_stalk' - V_stalk = -(V_blob' - V_blob) ∧ V_stalk' < V_stalk) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro c_soft c_canon N4 hcs hlt hN
    have hcc : 0 < c_canon := lt_trans hcs hlt
    have heq : n4RelativeVariance c_canon N4 = (c_soft / c_canon) * n4RelativeVariance c_soft N4 := by
      unfold n4RelativeVariance
      field_simp [hcs.ne', hcc.ne', hN.ne']
    refine ⟨heq, ?_⟩
    rw [heq]
    have hpos : 0 < n4RelativeVariance c_soft N4 := by
      unfold n4RelativeVariance
      positivity
    have hrat : c_soft / c_canon < 1 := (div_lt_one hcc).mpr hlt
    nlinarith
  · intro c_soft c_canon N4_bar N4 hcs hlt hNb hne
    have hcc : 0 < c_canon := lt_trans hcs hlt
    have hbp_eq :
        n4Backpressure c_canon N4_bar N4 = (c_canon / c_soft) * n4Backpressure c_soft N4_bar N4 := by
      unfold n4Backpressure
      field_simp [hcs.ne', hNb.ne']
    have habs_eq :
        |n4Backpressure c_canon N4_bar N4| = (c_canon / c_soft) * |n4Backpressure c_soft N4_bar N4| := by
      rw [hbp_eq, abs_mul, abs_of_pos (div_pos hcc hcs)]
    refine ⟨habs_eq, ?_⟩
    rw [habs_eq]
    have hbp_pos : 0 < |n4Backpressure c_soft N4_bar N4| := by
      unfold n4Backpressure
      refine abs_pos.mpr ?_
      have h1 : (2 * (c_soft / N4_bar)) ≠ 0 := by positivity
      exact mul_ne_zero h1 (sub_ne_zero.mpr hne)
    have hrat : 1 < c_canon / c_soft := (one_lt_div hcs).mpr hlt
    nlinarith
  · intro c_vol hc
    have hinv : Filter.Tendsto (fun N4 : ℝ => N4⁻¹) Filter.atTop (nhds 0) :=
      tendsto_inv_atTop_zero
    have hmul := hinv.const_mul (1 / (2 * c_vol))
    rw [mul_zero] at hmul
    refine hmul.congr ?_
    intro N4
    unfold n4RelativeVariance
    ring
  · intro V_blob V_stalk V_blob' V_stalk' N3_SL h1 h2 hlt
    constructor <;> linarith

end Part2CanonicalVolumeFixingAndZeroSumStalkDrainage

/-! ##########################################################################################
    PART 3: UNCONDITIONAL 3-ARM LIVING `CliffordCLR` BESSEL SEPARATION & HYSTERESIS CLOSURE
    ########################################################################################## -/

section Part3CausalLivingBesselSeparationAndHysteresisClosure

/-- CDT bare gravitational coupling `κ_0(K_SL, K_TL) = 4 K_SL - K_TL`. -/
def cdtKappa0FromCouplings (K_SL K_TL : ℝ) : ℝ :=
  4 * K_SL - K_TL

/-- CDT bare anisotropy coupling `Δ(K_SL, K_TL) = (K_TL - K_SL) / 2`. -/
def cdtDeltaFromCouplings (K_SL K_TL : ℝ) : ℝ :=
  (K_TL - K_SL) / 2

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly and unconditionally (using `Foundation.Rung0.gS1_strictAnti`, discharged by
`Bessel.scha_sharp`):
- **(3A) Unconditional Coupled-vs-Uncoupled Living Bessel Root Ordering:** For any non-trivial
  geometric alignment `0 < c < 1`, coordination `r > 0`, positive coupled living root `K_liv > 0`
  satisfying `c * R0 K_liv = 2 * K_liv / r`, and positive uncoupled `c ≡ 1` root `K_1 > 0`
  satisfying `R0 K_1 = 2 * K_1 / r`, strictly `K_liv < K_1`;
- **(3B) Strict Separation in the Injective CDT Coupling Plane `(κ_0, Δ)`:** Whenever live
  curvature fluctuations satisfy `0 < c_SL < 1` and `0 < c_TL < 1`, the coupled living equilibrium
  `(κ_0^liv, Δ^liv)` is strictly distinct from the uncoupled `c ≡ 1` ODE equilibrium
  `(κ_0^(1), Δ^(1))`;
- **(3C) Two-Start Zero-Hysteresis Closure Inequality:** If Warm (`X_W`) and Cold (`X_C`)
  trajectories both lie within `ε > 0` of a shared equilibrium `X_*`, then `|X_W - X_C| ≤ 2 ε`,
  and contrapositively `2 ε < |X_W - X_C|` certifies that at least one trajectory remains more
  than `ε` away from `X_*`. -/
theorem living_3arm_causal_bessel_separation_and_hysteresis_closure_law :
    (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
      c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r →
      K_liv < K_1) ∧
    (∀ K_SL_liv K_TL_liv K_SL_1 K_TL_1 : ℝ,
      K_SL_liv < K_SL_1 → K_TL_liv < K_TL_1 →
      (cdtKappa0FromCouplings K_SL_liv K_TL_liv, cdtDeltaFromCouplings K_SL_liv K_TL_liv) ≠
        (cdtKappa0FromCouplings K_SL_1 K_TL_1, cdtDeltaFromCouplings K_SL_1 K_TL_1)) ∧
    (∀ X_W X_C X_star ε : ℝ,
      (|X_W - X_star| ≤ ε → |X_C - X_star| ≤ ε → |X_W - X_C| ≤ 2 * ε) ∧
      (2 * ε < |X_W - X_C| → ε < |X_W - X_star| ∨ ε < |X_C - X_star|)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro c r K_liv K_1 hc0 hc1 hr hKliv hK1 hrliv hr1
    have hq_liv : R0 K_liv / K_liv = 2 / (c * r) := by
      have h1 : c * (R0 K_liv / K_liv) = 2 / r := by
        calc
          c * (R0 K_liv / K_liv) = (c * R0 K_liv) / K_liv := by ring
          _ = (2 * K_liv / r) / K_liv := by rw [hrliv]
          _ = 2 / r := by field_simp [hKliv.ne', hr.ne']
      field_simp [hc0.ne', hr.ne'] at h1 ⊢
      linarith
    have hq_1 : R0 K_1 / K_1 = 2 / r := by
      calc
        R0 K_1 / K_1 = (2 * K_1 / r) / K_1 := by rw [hr1]
        _ = 2 / r := by field_simp [hK1.ne', hr.ne']
    have hq_gt : R0 K_1 / K_1 < R0 K_liv / K_liv := by
      rw [hq_liv, hq_1]
      have hcr : c * r < r := by nlinarith
      have hcr_pos : 0 < c * r := mul_pos hc0 hr
      have hinv : 1 / r < 1 / (c * r) := one_div_lt_one_div_of_lt hcr_pos hcr
      linarith [show 2 / r = 2 * (1 / r) by ring, show 2 / (c * r) = 2 * (1 / (c * r)) by ring]
    by_contra hge
    push Not at hge
    rcases eq_or_lt_of_le hge with heq | hlt
    · rw [heq] at hq_gt
      exact lt_irrefl _ hq_gt
    · have hanti := gS1_strictAnti (Set.mem_Ioi.mpr hK1) (Set.mem_Ioi.mpr hKliv) hlt
      exact lt_asymm hq_gt hanti
  · intro K_SL_liv K_TL_liv K_SL_1 K_TL_1 hSL hTL heq
    have hpair := Prod.mk.inj heq
    unfold cdtKappa0FromCouplings cdtDeltaFromCouplings at hpair
    linarith [hpair.1, hpair.2]
  · intro X_W X_C X_star ε
    refine ⟨?_, ?_⟩
    · intro hW hC
      have htri : |X_W - X_C| ≤ |X_W - X_star| + |X_star - X_C| := abs_sub_le X_W X_star X_C
      rw [abs_sub_comm X_star X_C] at htri
      linarith
    · intro hgt
      by_contra hnot
      push Not at hnot
      have htri : |X_W - X_C| ≤ |X_W - X_star| + |X_star - X_C| := abs_sub_le X_W X_star X_C
      rw [abs_sub_comm X_star X_C] at htri
      linarith

end Part3CausalLivingBesselSeparationAndHysteresisClosure

/-! ##########################################################################################
    PART 4: `.rooted` MOTHER-PRIMITIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Headline Bridge (`root := .rooted`, `eft_interface_bridged`):**
Constructively instantiates any Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_inf = S.K_4D`) via
`Module 117` Part 4A and conjoins the following explicitly projected laws:
1. Vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 = 0`), `K_inf > 0`, `F_Bessel K_inf > 0`,
   cohesive `γ_PPN = 1`, and zero-tadpole stabilized cohesive equilibrium at `(1, 0, 1)`;
2. Part 1 projected exact `S^1` dipole shift invariance (`s1DipoleMag T (shiftProfile ...) = s1DipoleMag T V`),
   exact shared-`K_4` H-REMD Metropolis swap detailed balance, and exact unbiased `λ = 0` action;
3. Part 2 projected strict canonical relative-variance suppression (`c_soft < c_canon`) and exact
   zero-sum canonical stalk drainage (`V_stalk' - V_stalk = -(V_blob' - V_blob)`);
4. Part 3 projected unconditional coupled-vs-uncoupled `CliffordCLR` Bessel root ordering
   (`0 < c < 1 ⟹ K_liv < K_1`) and two-start zero-hysteresis closure (`|X_W - X_C| ≤ 2 ε`).
*(Hard boundary: exact algebraic, analytic, and equilibrium-interface laws; empirical `EXP-LP-118`
H-REMD mixing, 3-arm Living equilibration, and relaxed `a/ℓ_Pl(N_4)` scaling are audited numerically.)* -/
theorem canonical_4d_hremd_relaxation_and_living_equilibrium_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ (T : ℕ) (hT : 0 < T) (s : ℕ) (V : Fin T → ℝ),
      s1DipoleMag T (shiftProfile T hT s V) = s1DipoleMag T V) ∧
    (∀ S_a S_b lam_a lam_b R1_a R1_b : ℝ,
      hremdJointWeight (hremdTiltedAction S_a lam_a R1_a) (hremdTiltedAction S_b lam_b R1_b) *
          min 1 (Real.exp (-hremdSwapDeltaS lam_a lam_b R1_a R1_b)) =
        hremdJointWeight (hremdTiltedAction S_b lam_a R1_b) (hremdTiltedAction S_a lam_b R1_a) *
          min 1 (Real.exp (hremdSwapDeltaS lam_a lam_b R1_a R1_b))) ∧
    (∀ S_phys R1 : ℝ, hremdTiltedAction S_phys 0 R1 = S_phys) ∧
    (∀ c_soft c_canon N4 : ℝ, 0 < c_soft → c_soft < c_canon → 0 < N4 →
      n4RelativeVariance c_canon N4 < n4RelativeVariance c_soft N4) ∧
    (∀ V_blob V_stalk V_blob' V_stalk' N3_SL : ℝ,
      V_blob + V_stalk = N3_SL → V_blob' + V_stalk' = N3_SL → V_blob < V_blob' →
      V_stalk' - V_stalk = -(V_blob' - V_blob) ∧ V_stalk' < V_stalk) ∧
    (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
      c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r →
      K_liv < K_1) ∧
    (∀ X_W X_C X_star ε : ℝ,
      |X_W - X_star| ≤ ε → |X_C - X_star| ≤ ε → |X_W - X_C| ≤ 2 * ε) := by
  have h117 := canonical_4d_cdt_continuum_fss_and_living_attractor_bridge S hr4
  dsimp only at h117 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, _⟩ := h117
  have h1 := s1_dipole_invariance_and_shared_k4_hremd_detailed_balance_law
  have h2 := canonical_tight_n4_fixing_backpressure_and_zero_sum_stalk_law
  have h3 := living_3arm_causal_bessel_separation_and_hysteresis_closure_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, h1.1, ?_, ?_, ?_, h2.2.2.2, h3.1, ?_⟩
  · intro S_a S_b lam_a lam_b R1_a R1_b
    exact (h1.2.1 S_a S_b lam_a lam_b R1_a R1_b).2
  · intro S_phys R1
    exact (h1.2.2 S_phys R1).1
  · intro c_soft c_canon N4 hcs hlt hN
    exact (h2.1 c_soft c_canon N4 hcs hlt hN).2
  · intro X_W X_C X_star ε
    exact (h3.2.2 X_W X_C X_star ε).1

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness projecting `r_4D = 5, r_5D = 7`, vacuum `CliffordCLR`
equilibrium, `K_4D > 0`, `F_Bessel K_4D > 0`, `γ_PPN = 1`, exact `S^1` dipole invariance, exact
shared-`K_4` H-REMD swap detailed balance, and unconditional `K_liv < K_1` Bessel root separation
from Part 4A on `canonicalSubstrate_exists`. -/
theorem canonical_4d_hremd_relaxation_and_living_equilibrium_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ (T : ℕ) (hT : 0 < T) (s : ℕ) (V : Fin T → ℝ),
        s1DipoleMag T (shiftProfile T hT s V) = s1DipoleMag T V) ∧
      (∀ S_a S_b lam_a lam_b R1_a R1_b : ℝ,
        hremdJointWeight (hremdTiltedAction S_a lam_a R1_a) (hremdTiltedAction S_b lam_b R1_b) *
            min 1 (Real.exp (-hremdSwapDeltaS lam_a lam_b R1_a R1_b)) =
          hremdJointWeight (hremdTiltedAction S_b lam_a R1_b) (hremdTiltedAction S_a lam_b R1_a) *
            min 1 (Real.exp (hremdSwapDeltaS lam_a lam_b R1_a R1_b))) ∧
      (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
        c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r →
        K_liv < K_1) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_4d_hremd_relaxation_and_living_equilibrium_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, hs1, hdb, _, _, _, hkliv, _⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hs1, hdb, hkliv⟩

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 118)
    ########################################################################################## -/

section RegisteredNodes

def node_s1_dipole_invariance_and_shared_k4_hremd_detailed_balance_law : NodeMeta :=
  { decl := ``s1_dipole_invariance_and_shared_k4_hremd_detailed_balance_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Complex.exp, Complex.norm_exp_ofReal_mul_I, Fintype.sum_equiv, Real.exp_add}",
      "MODEL: translation-invariant S^1 first Fourier harmonic R_1(V) = ||sum_t V(t) exp(2 pi i t / T)|| and shared-K_4 two-replica H-REMD tilted action S_phys - lam * R_1",
      "SCOPE: proves directly (1A) exact S^1 circular-shift invariance of R_1(V) (zero pinned center t_0); (1B) exact cancellation of S_phys and shared K_4 in the swap exponent Delta S_swap = -(lam_b - lam_a)(R1_a - R1_b) and exact Metropolis-Hastings swap detailed balance; and (1C) exact unbiased physical Boltzmann marginal at lam = 0. HARD BOUNDARY: exact equilibrium detailed-balance law; finite-time H-REMD round-trip mixing and hysteresis erasure are audited empirically in EXP-LP-118"
    ],
    title := "PART 1 (MOD 118) — EXACT `S^1` DIPOLE INVARIANCE & SHARED-`K_4` H-REMD DETAILED BALANCE",
    paper := "Foundation/Rung2_Matter_3D/FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.lean (Module 118, Part 1)" }

def node_canonical_tight_n4_fixing_backpressure_and_zero_sum_stalk_law : NodeMeta :=
  { decl := ``canonical_tight_n4_fixing_backpressure_and_zero_sum_stalk_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Filter.Tendsto, tendsto_inv_atTop_zero, field_simp, nlinarith}",
      "MODEL: canonical quadratic total-N_4 volume fixing eps = c_vol / N_4_bar with Gaussian relative variance 1 / (2 c_vol N_4) and restoring back-pressure mu_vol = 2 eps (N_4 - N_4_bar)",
      "SCOPE: proves directly (2A) exact relative-variance suppression c_soft / c_canon and back-pressure amplification c_canon / c_soft for 0 < c_soft < c_canon; (2B) asymptotic canonical concentration relVar -> 0 as N_4 -> infty; and (2C) exact zero-sum stalk drainage Delta V_stalk = -Delta V_blob < 0 under conserved total spatial volume. HARD BOUNDARY: exact Gaussian/conservation law; empirical stalk drainage across 8k->64k is audited in EXP-LP-118"
    ],
    title := "PART 2 (MOD 118) — CANONICAL TIGHT TOTAL-`N_4` BACK-PRESSURE & ZERO-SUM STALK DRAINAGE",
    paper := "Foundation/Rung2_Matter_3D/FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.lean (Module 118, Part 2)" }

def node_living_3arm_causal_bessel_separation_and_hysteresis_closure_law : NodeMeta :=
  { decl := ``living_3arm_causal_bessel_separation_and_hysteresis_closure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung0.gS1_strictAnti (unconditional R0(K)/K strict antitonicity via Bessel.scha_sharp)",
      "MODEL: 3-arm Living CliffordCLR fixed point c * R0(K_liv) = 2 K_liv / r vs uncoupled c = 1 root R0(K_1) = 2 K_1 / r mapped into CDT (kappa_0, Delta), plus Warm/Cold two-start equilibrium triangle inequality",
      "SCOPE: proves directly and unconditionally (3A) strict root ordering K_liv < K_1 for any live alignment 0 < c < 1; (3B) strict separation of (kappa_0^liv, Delta^liv) from (kappa_0^(1), Delta^(1)) in the injective CDT coupling plane; and (3C) exact two-start closure |X_W - X_C| <= 2 eps (and contrapositive non-equilibration witness). HARD BOUNDARY: exact fixed-point and metric inequalities; empirical 3-arm 4D CDT relaxation is audited in EXP-LP-118"
    ],
    title := "PART 3 (MOD 118) — UNCONDITIONAL 3-ARM LIVING `CliffordCLR` SEPARATION & HYSTERESIS CLOSURE",
    paper := "Foundation/Rung2_Matter_3D/FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.lean (Module 118, Part 3)" }

def node_canonical_4d_hremd_relaxation_and_living_equilibrium_bridge : NodeMeta :=
  { decl := ``canonical_4d_hremd_relaxation_and_living_equilibrium_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw.canonical_4d_cdt_continuum_fss_and_living_attractor_bridge (Module 117 Part 4A)",
      "ROOTED: Foundation.Rung0.gS1_strictAnti (WeylDenominator.lean, unconditional via Bessel.scha_sharp)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto Parts 1-3 projected laws (exact S^1 dipole invariance, shared-K_4 H-REMD detailed balance, unbiased lam = 0 marginal, canonical tight-N_4 variance suppression & zero-sum stalk drainage, unconditional K_liv < K_1 root separation, and two-start hysteresis closure). Empirical 4D CDT relaxation & continuum scaling remain audited in EXP-LP-118"
    ],
    title := "PART 4A (MOD 118) — ROOTED 4D CANONICAL H-REMD & 3-ARM LIVING EQUILIBRIUM BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.lean (Module 118, Part 4A)" }

def node_canonical_4d_hremd_relaxation_and_living_equilibrium_witness : NodeMeta :=
  { decl := ``canonical_4d_hremd_relaxation_and_living_equilibrium_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: canonical_4d_hremd_relaxation_and_living_equilibrium_bridge (Module 118 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR equilibrium, K_4D > 0, F_Bessel K_4D > 0, gamma_PPN = 1, S^1 dipole invariance, shared-K_4 H-REMD detailed balance, and unconditional K_liv < K_1 separation"
    ],
    title := "PART 4B (MOD 118) — NON-VACUOUS CANONICAL 4D H-REMD & LIVING EQUILIBRIUM WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.lean (Module 118, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw
