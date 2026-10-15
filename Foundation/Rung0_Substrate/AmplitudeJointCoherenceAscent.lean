/-
Rung 0 (substrate) — AMPLITUDE JOINT COHERENCE ASCENT and the DRIVEN CAPITAL BALANCE ("first law").

WHY. `JointCoherenceAscent.lean` (LMHYP-0044) and its extensions are phase-only (`a ≡ 1`) and undriven. The nursery
organisms are amplitude–phase (Stuart–Landau) units with a Landau potential, bilinear couplings `−½ Re Σ C conj(w) w`,
and a moving clamp/nudge `H_drive = −Re Σ conj(w) u(t)` (`experiments/lm_core/nursery_gate_v0/v05/organism.py`). This
file connects the joint-ascent theory to that physics and adds the drive.

WHAT IS PROVEN HERE.
(1) `driven_joint_balance` (abstract "first law"). For ANY energy `E(x, k, t)` with joint Fréchet derivative `L` at the
    current point, the state on `ẋ_i = −∂E/∂x_i` and the couplings on `k̇_e = −m(k_e)(∂E/∂k_e + U′(k_e))` satisfy
        d/dt [E + Σ_e U(k_e)] = −D + ∂E/∂t,   D = Σ_i (∂E/∂x_i)² + Σ_e m(k_e)(∂E/∂k_e + U′(k_e))²,
    so the free capital `𝒞 = −(E + ΣU)` obeys `d𝒞/dt = D − ∂E/∂t`: relaxation (`D ≥ 0` for `m ≥ 0`) plus drive power.
    `autonomous_joint_dissipation` is the time-independent case (T1); `driven_joint_integral_balance` integrates it:
    `𝒞(b) − 𝒞(a) = ∫D − ∫∂E/∂t` (given integrability of the rate).
(2) `sl_driven_dissipation` (Stuart–Landau instance). Real coordinates `w = x + i y`, any differentiable potential
    `V(ρ)`, `ρ = x² + y²` (the Landau `−(μ/2)ρ − (g/4)ρ² + (s/6)ρ³` included), real symmetric bond couplings, and a sensory
    drive `u(t)`: `E = Σ V(ρ_i) − Σ_e k_e (x_s x_d + y_s y_d) − Σ_i (x_i ux_i + y_i uy_i)`. The exact joint identity holds,
    with the coupling observable `∂E/∂k_e = −(x_s x_d + y_s y_d) = −a_s a_d cos Δθ_e` (amplitude-weighted alignment).
(3) `sl_joint_coherence_ascent` (T1′). The AMPLITUDE-WEIGHTED bulk CLR `k̇_e = η[R₀(k_e)·a_s a_d cos Δθ_e − 2k_e/r]` is
    the same mobility form (`clrDrift_eq_mobility_form` with `c := a_s a_d cos Δθ_e`), so the undriven amplitude free
    capital `Σ_e k_e a_s a_d cos Δθ_e − Σ_i V(ρ_i) − Σ_e U_r(k_e)` is non-decreasing (positive couplings, `η ≥ 0`, `r ≠ 0`).
    With `|w| ≡ 1` it reduces to the phase-only law of `JointCoherenceAscent.lean`.
(4) `sl_driven_capital_balance` (T2, organism instance). With the drive, `d𝒞_u/dt = D + Σ_i (x_i u̇x_i + y_i u̇y_i)`,
    hence `d𝒞_u/dt ≥ Σ_i (x_i u̇x_i + y_i u̇y_i)`: beyond relaxation the capital moves only by the power the drive delivers.

HONEST SCOPE (do not round up).
- The amplitude-weighted CLR is a NEW coupling law proposed here. The Stuart–Landau seam preregistration (LMHYP-0016,
  `STUART_LANDAU_CLR_SEAM_PREREG_V1.md` §3) deliberately deferred it to "a new preregistration and theorem family"; this
  file is that theorem family as unregistered theory. It is not the canon A_K, and the nursery organisms do NOT learn by
  it: they learn couplings by EP contrast with reward. The theorems cover the organisms' STATE physics (Landau
  potential, symmetric bilinear coupling, moving clamp/nudge) and a CLR-type coupling law, not their actual learning rule.
- Instantiated: real symmetric couplings, no rotation (`ω = c = 0`) — exactly the case with a scalar potential
  (`StuartLandauNoPotential.lean`: asymmetric coupling and rotation/nonisochrony have none). Hermitian (complex)
  couplings, module inhibition `H_inh`, the triadic organ and the canon diffusive coupling are all smooth energy terms, so
  the abstract (1) covers them, but no instance is spelled out here. Langevin noise is not covered (see
  `ThermalJointCoherenceAscent.lean` for the phase-grid noise version).
- Positivity of the couplings is a hypothesis. The phase-only positivity lemma used `|c| ≤ 1`; the amplitude-weighted
  alignment is unbounded, so it does not transfer as stated (the drift is still ∝ k near 0).
- BOUNDEDNESS FAILS WITHOUT CONFINEMENT. Numerically (`check_amplitude_joint.py`), with a quartic-only Landau potential
  (`s = 0`) the amplitude-weighted CLR runs away (Hebbian positive feedback: larger couplings raise amplitudes, which raise
  the alignment); the capital still rises monotonically, as proved, but without bound. A sextic confinement (`s > 0`, as in
  the organisms' hidden units) keeps it bounded. The convergence results of `JointCoherenceConvergence*.lean` do NOT
  transfer to amplitude units without such confinement or an amplitude normalization.
- The "first law" (1)/(4) is a power balance, not an efficiency bound: the drive power can have either sign, and no bound
  on capital gained per unit of work is claimed. It does not contradict `noInput_capitalChange_nonpositive`
  (`CoherenceCapitalThermodynamics.lean`), which bounds a negentropy-calibrated capital by an imported-resource ledger;
  `𝒞` here is minus a free energy (a relaxation Lyapunov function), so its undriven rise stores no negentropy.
- Global existence of solutions is assumed; statements are pointwise in time (and on an interval for the integral form).

PRIOR ART (`experiments/lm_core/theory/joint_ascent/PRIOR_ART_SL.md`).
- `StuartLandauReciprocalCLR.lean` (LMFORMAL-0020): exact diffusive SL potential and gradient/current split; states it
  proves "no joint state/parameter potential". `StuartLandauEnergyRate.lean` (LMFORMAL-0021): instantaneous residual
  energy rate. `StuartLandauNoPotential.lean` (LMFORMAL-0022): no-potential obstructions (above).
- `OscillatoryCoherenceCapitalGrowth.lean`: fixed-structure capital `C′ = richness·‖∇H‖²` (phase-only, no plasticity);
  `EnergyAccountedLearningStep.lean`: exact ledger accounting of externally measured step energies. The balance here is
  the continuous-time differential version for the joint state + coupling flow.
- Canon A_a (`ȧ_i = γ(r_i ā − a_i)`, `docs/COHERENCE_FIRST_FOUNDATION.md` §3) is a different, non-gradient amplitude law;
  it is not covered.
- Mathematically standard: the power balance of a (non-autonomous) gradient flow; Hebbian runaway without normalization
  (Oja-type normalization, BCM) is classical (cited from knowledge, not re-verified).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.StuartLandauReciprocalCLR

namespace Foundation.Rung0
open Foundation.Meta

namespace AmplitudeJointCoherenceAscent

open JointCoherenceAscent

noncomputable section

/-! ### 1. Abstract joint descent with an explicit drive (the "first law" of the free capital) -/

variable {N m : ℕ}

/-- The joint space: state coordinates, coupling coordinates, and time. -/
abbrev JointTime (N m : ℕ) := ((Fin N → ℝ) × (Fin m → ℝ)) × ℝ

/-- State partial `∂E/∂x_i` read off a joint derivative `L`. -/
def gradX (L : JointTime N m →L[ℝ] ℝ) (i : Fin N) : ℝ := L ((Pi.single i 1, 0), 0)

/-- Coupling partial `∂E/∂k_e`. -/
def gradK (L : JointTime N m →L[ℝ] ℝ) (e : Fin m) : ℝ := L ((0, Pi.single e 1), 0)

/-- Drive power `∂E/∂t` (explicit time dependence of the energy, e.g. a moving clamp or nudge). -/
def drivePower (L : JointTime N m →L[ℝ] ℝ) : ℝ := L ((0, 0), 1)

/-- Joint dissipation `D = Σ_i (∂E/∂x_i)² + Σ_e m(k_e)(∂E/∂k_e + U′(k_e))²`. -/
def jointDissipation (L : JointTime N m →L[ℝ] ℝ) (mob u : ℝ → ℝ) (k : Fin m → ℝ) : ℝ :=
  ∑ i, gradX L i ^ 2 + ∑ e, mob (k e) * (gradK L e + u (k e)) ^ 2

/-- A continuous linear functional on `ι → ℝ` is the sum of its partials. -/
theorem clm_pi_apply_eq_sum {ι : Type*} [Fintype ι] [DecidableEq ι] (A : (ι → ℝ) →L[ℝ] ℝ) (v : ι → ℝ) :
    A v = ∑ i, v i * A (Pi.single i 1) := by
  conv_lhs => rw [← Finset.univ_sum_single v]
  rw [map_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hs : (Pi.single i (v i) : ι → ℝ) = v i • (Pi.single i (1 : ℝ) : ι → ℝ) := by
    ext j
    by_cases hj : j = i
    · subst hj; simp
    · simp [hj]
  rw [hs, map_smul, smul_eq_mul]

/-- A continuous linear functional on the joint space splits into state, coupling and time partials. -/
theorem clm_joint_apply (L : JointTime N m →L[ℝ] ℝ) (v : Fin N → ℝ) (w : Fin m → ℝ) (τ : ℝ) :
    L ((v, w), τ) = ∑ i, v i * gradX L i + ∑ e, w e * gradK L e + τ * drivePower L := by
  have hsplit : (((v, w), τ) : JointTime N m) = ((v, 0), 0) + ((0, w), 0) + τ • ((0, 0), 1) := by
    ext <;> simp
  rw [hsplit, map_add, map_add, map_smul, smul_eq_mul]
  have hv := clm_pi_apply_eq_sum
    (L.comp ((ContinuousLinearMap.inl ℝ ((Fin N → ℝ) × (Fin m → ℝ)) ℝ).comp
      (ContinuousLinearMap.inl ℝ (Fin N → ℝ) (Fin m → ℝ)))) v
  have hw := clm_pi_apply_eq_sum
    (L.comp ((ContinuousLinearMap.inl ℝ ((Fin N → ℝ) × (Fin m → ℝ)) ℝ).comp
      (ContinuousLinearMap.inr ℝ (Fin N → ℝ) (Fin m → ℝ)))) w
  simp only [ContinuousLinearMap.coe_comp', Function.comp_apply, ContinuousLinearMap.inl_apply,
    ContinuousLinearMap.inr_apply] at hv hw
  rw [hv, hw]
  rfl

/-- **Driven joint balance.** Let the joint energy `E(x, k, t)` have joint derivative `L` at the current point, let the
state follow `ẋ_i = −∂E/∂x_i`, and let each coupling follow `k̇_e = −m(k_e)(∂E/∂k_e + U′(k_e))`. Then
`d/dt [E + Σ_e U(k_e)] = −D + ∂E/∂t` exactly: relaxation dissipates `D ≥ 0` (for `m ≥ 0`) and the drive adds its
power. -/
theorem driven_joint_balance (E : JointTime N m → ℝ) (L : JointTime N m →L[ℝ] ℝ) (U u mob : ℝ → ℝ)
    (x : ℝ → Fin N → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hE : HasFDerivAt E L ((x t, k t), t))
    (hx : ∀ i, HasDerivAt (fun s => x s i) (-(gradX L i)) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (-(mob (k t e)) * (gradK L e + u (k t e))) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e)) :
    HasDerivAt (fun s => E ((x s, k s), s) + ∑ e, U (k s e))
      (-(jointDissipation L mob u (k t)) + drivePower L) t := by
  set xd : Fin N → ℝ := fun i => -(gradX L i) with hxd
  set kd : Fin m → ℝ := fun e => -(mob (k t e)) * (gradK L e + u (k t e)) with hkd
  have hxv : HasDerivAt x xd t := hasDerivAt_pi.2 hx
  have hkv : HasDerivAt k kd t := hasDerivAt_pi.2 hk
  have hγ : HasDerivAt (fun s => ((x s, k s), s)) ((xd, kd), (1 : ℝ)) t :=
    (hxv.prodMk hkv).prodMk (hasDerivAt_id t)
  have hEγ : HasDerivAt (fun s => E ((x s, k s), s)) (L ((xd, kd), 1)) t :=
    HasFDerivAt.comp_hasDerivAt (f := fun s => ((x s, k s), s)) t hE hγ
  have hUs : HasDerivAt (fun s => ∑ e, U (k s e)) (∑ e, u (k t e) * kd e) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hU e).comp t (hk e))
    convert this using 1
    funext s
    simp
  refine (hEγ.add hUs).congr_deriv ?_
  rw [clm_joint_apply]
  unfold jointDissipation
  have hX : ∑ i, xd i * gradX L i = -∑ i, gradX L i ^ 2 := by
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => by rw [hxd]; ring
  have hK : ∑ e, kd e * gradK L e + ∑ e, u (k t e) * kd e =
      -∑ e, mob (k t e) * (gradK L e + u (k t e)) ^ 2 := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun e _ => by rw [hkd]; ring
  rw [hX]
  linarith

/-- **Autonomous joint dissipation (T1).** For a time-independent energy `E₀(x, k)` with joint derivative `L₀`, the same
flow gives `d/dt [E₀ + ΣU] = −Σ_i (∂E₀/∂x_i)² − Σ_e m(k_e)(∂E₀/∂k_e + U′(k_e))²`. -/
theorem autonomous_joint_dissipation (E₀ : (Fin N → ℝ) × (Fin m → ℝ) → ℝ)
    (L₀ : ((Fin N → ℝ) × (Fin m → ℝ)) →L[ℝ] ℝ) (U u mob : ℝ → ℝ)
    (x : ℝ → Fin N → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hE : HasFDerivAt E₀ L₀ (x t, k t))
    (hx : ∀ i, HasDerivAt (fun s => x s i) (-(L₀ (Pi.single i 1, 0))) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (-(mob (k t e)) * (L₀ (0, Pi.single e 1) + u (k t e))) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e)) :
    HasDerivAt (fun s => E₀ (x s, k s) + ∑ e, U (k s e))
      (-(∑ i, L₀ (Pi.single i 1, 0) ^ 2) - ∑ e, mob (k t e) * (L₀ (0, Pi.single e 1) + u (k t e)) ^ 2) t := by
  set L : JointTime N m →L[ℝ] ℝ :=
    L₀.comp (ContinuousLinearMap.fst ℝ ((Fin N → ℝ) × (Fin m → ℝ)) ℝ) with hL
  have hEt : HasFDerivAt (fun q : JointTime N m => E₀ q.1) L ((x t, k t), t) :=
    hE.comp ((x t, k t), t) (hasFDerivAt_fst)
  have h := driven_joint_balance (fun q : JointTime N m => E₀ q.1) L U u mob x k t hEt hx hk hU
  have hP : drivePower L = 0 := by
    simp only [drivePower, hL, ContinuousLinearMap.coe_comp', Function.comp_apply,
      ContinuousLinearMap.coe_fst']
    rw [Prod.mk_zero_zero]
    exact map_zero L₀
  convert h using 1
  rw [hP]
  unfold jointDissipation gradX gradK
  simp [hL]
  ring

/-- **Integrated balance.** Over `[a, b]`, the change of `E + ΣU` equals `∫(−D + ∂E/∂t)`; equivalently the free capital
`𝒞 = −(E + ΣU)` changes by `∫D − ∫∂E/∂t`: dissipation-driven relaxation plus the work the drive withdraws. -/
theorem driven_joint_integral_balance (E : JointTime N m → ℝ) (Ls : ℝ → (JointTime N m →L[ℝ] ℝ))
    (U u mob : ℝ → ℝ) (x : ℝ → Fin N → ℝ) (k : ℝ → Fin m → ℝ) (a b : ℝ)
    (hE : ∀ s ∈ Set.uIcc a b, HasFDerivAt E (Ls s) ((x s, k s), s))
    (hx : ∀ s ∈ Set.uIcc a b, ∀ i, HasDerivAt (fun τ => x τ i) (-(gradX (Ls s) i)) s)
    (hk : ∀ s ∈ Set.uIcc a b, ∀ e,
      HasDerivAt (fun τ => k τ e) (-(mob (k s e)) * (gradK (Ls s) e + u (k s e))) s)
    (hU : ∀ s ∈ Set.uIcc a b, ∀ e, HasDerivAt U (u (k s e)) (k s e))
    (hint : IntervalIntegrable
      (fun s => -(jointDissipation (Ls s) mob u (k s)) + drivePower (Ls s)) MeasureTheory.volume a b) :
    (E ((x b, k b), b) + ∑ e, U (k b e)) - (E ((x a, k a), a) + ∑ e, U (k a e)) =
      ∫ s in a..b, (-(jointDissipation (Ls s) mob u (k s)) + drivePower (Ls s)) :=
  (intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun s hs => driven_joint_balance E (Ls s) U u mob x k s (hE s hs) (hx s hs) (hk s hs) (hU s hs)) hint).symm

/-! ### 2. The Stuart–Landau instance: amplitudes, a Landau potential, bond couplings and a sensory drive -/

variable {n : ℕ}

/-- Amplitude-weighted alignment of bond `e`: `Re(conj w_src · w_dst) = x_s x_d + y_s y_d = a_s a_d cos Δθ_e`. -/
def ampAlign (g : BondGraph n m) (x y : Fin n → ℝ) (e : Fin m) : ℝ :=
  x (g.src e) * x (g.dst e) + y (g.src e) * y (g.dst e)

/-- The planar vector `(x_i, y_i)` of site `i` in the canon's `SLPlane`. -/
noncomputable def sitePlane (x y : Fin n → ℝ) (i : Fin n) : SLPlane := WithLp.toLp 2 ![x i, y i]

/-- `ampAlign` IS the canon's `amplitudeWeightedCoherence` (`StuartLandauReciprocalCLR.lean`) of the two endpoint
carriers: this file reuses that observable rather than re-deriving it. -/
theorem ampAlign_eq_amplitudeWeightedCoherence (g : BondGraph n m) (x y : Fin n → ℝ) (e : Fin m) :
    ampAlign g x y e = amplitudeWeightedCoherence (sitePlane x y (g.src e)) (sitePlane x y (g.dst e)) := by
  simp [ampAlign, amplitudeWeightedCoherence, sitePlane, PiLp.inner_apply, Fin.sum_univ_two]
  ring

/-- The bond pull on site `i` of a coordinate field `z`: `Σ_e k_e ([i = src e] z_dst + [i = dst e] z_src)`. -/
def bondPull (g : BondGraph n m) (k : Fin m → ℝ) (z : Fin n → ℝ) (i : Fin n) : ℝ :=
  ∑ e, k e * ((if i = g.src e then z (g.dst e) else 0) + (if i = g.dst e then z (g.src e) else 0))

/-- Index swap: `Σ_i v_i · pull_i = Σ_e k_e (v_src z_dst + z_src v_dst)`. -/
theorem sum_mul_bondPull (g : BondGraph n m) (k : Fin m → ℝ) (z v : Fin n → ℝ) :
    ∑ i, v i * bondPull g k z i = ∑ e, k e * (v (g.src e) * z (g.dst e) + z (g.src e) * v (g.dst e)) := by
  unfold bondPull
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun e _ => ?_
  have h1 : ∑ i, v i * (k e * ((if i = g.src e then z (g.dst e) else 0) + (if i = g.dst e then z (g.src e) else 0))) =
      k e * (∑ i, (if i = g.src e then v i * z (g.dst e) else 0) +
        ∑ i, (if i = g.dst e then v i * z (g.src e) else 0)) := by
    rw [← Finset.sum_add_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    split_ifs <;> ring
  rw [h1, Finset.sum_ite_eq' Finset.univ (g.src e) (fun i => v i * z (g.dst e)),
    Finset.sum_ite_eq' Finset.univ (g.dst e) (fun i => v i * z (g.src e))]
  simp only [Finset.mem_univ, if_true]
  ring

/-- Stuart–Landau energy with a sensory drive `u = ux + i·uy` (real coordinates `w = x + i y`):
`E = Σ_i V(x_i² + y_i²) − Σ_e k_e (x_s x_d + y_s y_d) − Σ_i (x_i ux_i + y_i uy_i)`. For the nursery organisms `V` is the
Landau potential `−(μ/2)ρ − (g/4)ρ² + (s/6)ρ³` in `ρ = |w|²`, the bond term is `−½ Re Σ C conj(w) w` for real
symmetric `C`, and the drive term is `H_drive = −Re Σ conj(w) u`. -/
def slEnergy (V : ℝ → ℝ) (g : BondGraph n m) (ux uy x y : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  ∑ i, V (x i ^ 2 + y i ^ 2) - ∑ e, k e * ampAlign g x y e - ∑ i, (x i * ux i + y i * uy i)

/-- `∂E/∂x_i = 2 x_i V′(ρ_i) − pull_i(x) − ux_i` (with `V′ = v`). -/
def slGradX (v : ℝ → ℝ) (g : BondGraph n m) (ux x y : Fin n → ℝ) (k : Fin m → ℝ) (i : Fin n) : ℝ :=
  2 * x i * v (x i ^ 2 + y i ^ 2) - bondPull g k x i - ux i

/-- `∂E/∂y_i = 2 y_i V′(ρ_i) − pull_i(y) − uy_i`. -/
def slGradY (v : ℝ → ℝ) (g : BondGraph n m) (uy x y : Fin n → ℝ) (k : Fin m → ℝ) (i : Fin n) : ℝ :=
  2 * y i * v (x i ^ 2 + y i ^ 2) - bondPull g k y i - uy i

/-- **Driven Stuart–Landau joint balance.** State on the (real-coordinate Wirtinger) gradient flow `ẋ = −∂E/∂x`,
`ẏ = −∂E/∂y`; couplings on `k̇_e = −m(k_e)(U′(k_e) − a_s a_d cos Δθ_e)`; the drive `u(t)` moves with rate `u̇`. Then
`d/dt [E + ΣU] = −Σ(∂E/∂x)² − Σ(∂E/∂y)² − Σ_e m(U′ − ampAlign)² − Σ_i (x_i u̇x_i + y_i u̇y_i)` exactly. -/
theorem sl_driven_dissipation (g : BondGraph n m) (V v U u mob : ℝ → ℝ)
    (ux uy : ℝ → Fin n → ℝ) (uxd uyd : Fin n → ℝ)
    (x y : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hV : ∀ i, HasDerivAt V (v (x t i ^ 2 + y t i ^ 2)) (x t i ^ 2 + y t i ^ 2))
    (hux : ∀ i, HasDerivAt (fun s => ux s i) (uxd i) t)
    (huy : ∀ i, HasDerivAt (fun s => uy s i) (uyd i) t)
    (hx : ∀ i, HasDerivAt (fun s => x s i) (-slGradX v g (ux t) (x t) (y t) (k t) i) t)
    (hy : ∀ i, HasDerivAt (fun s => y s i) (-slGradY v g (uy t) (x t) (y t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (-(mob (k t e)) * (u (k t e) - ampAlign g (x t) (y t) e)) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e)) :
    HasDerivAt (fun s => slEnergy V g (ux s) (uy s) (x s) (y s) (k s) + ∑ e, U (k s e))
      (-(∑ i, slGradX v g (ux t) (x t) (y t) (k t) i ^ 2) - ∑ i, slGradY v g (uy t) (x t) (y t) (k t) i ^ 2
        - ∑ e, mob (k t e) * (u (k t e) - ampAlign g (x t) (y t) e) ^ 2
        - ∑ i, (x t i * uxd i + y t i * uyd i)) t := by
  set X := x t with hX
  set Y := y t with hY
  set K := k t with hK
  set xd : Fin n → ℝ := fun i => -slGradX v g (ux t) X Y K i with hxd
  set yd : Fin n → ℝ := fun i => -slGradY v g (uy t) X Y K i with hyd
  set kd : Fin m → ℝ := fun e => -(mob (K e)) * (u (K e) - ampAlign g X Y e) with hkd
  -- potential term
  have hρ : ∀ i, HasDerivAt (fun s => x s i ^ 2 + y s i ^ 2) (2 * X i * xd i + 2 * Y i * yd i) t := by
    intro i
    have := ((hx i).pow 2).add ((hy i).pow 2)
    convert this using 1
    simp only [hxd, hyd]
    push_cast
    ring
  have hVs : HasDerivAt (fun s => ∑ i, V (x s i ^ 2 + y s i ^ 2))
      (∑ i, v (X i ^ 2 + Y i ^ 2) * (2 * X i * xd i + 2 * Y i * yd i)) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => (hV i).comp t (hρ i))
    convert this using 1
    funext s
    simp
  -- bond term
  have hal : ∀ e, HasDerivAt (fun s => ampAlign g (x s) (y s) e)
      (xd (g.src e) * X (g.dst e) + X (g.src e) * xd (g.dst e) +
        (yd (g.src e) * Y (g.dst e) + Y (g.src e) * yd (g.dst e))) t := by
    intro e
    exact ((hx (g.src e)).mul (hx (g.dst e))).add ((hy (g.src e)).mul (hy (g.dst e)))
  have hBs : HasDerivAt (fun s => ∑ e, k s e * ampAlign g (x s) (y s) e)
      (∑ e, (kd e * ampAlign g X Y e + K e * (xd (g.src e) * X (g.dst e) + X (g.src e) * xd (g.dst e) +
        (yd (g.src e) * Y (g.dst e) + Y (g.src e) * yd (g.dst e))))) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hk e).mul (hal e))
    convert this using 1
    funext s
    simp
  -- drive term
  have hDs : HasDerivAt (fun s => ∑ i, (x s i * ux s i + y s i * uy s i))
      (∑ i, (xd i * ux t i + X i * uxd i + (yd i * uy t i + Y i * uyd i))) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun i _ => ((hx i).mul (hux i)).add ((hy i).mul (huy i)))
    convert this using 1
    funext s
    simp
  have hUs : HasDerivAt (fun s => ∑ e, U (k s e)) (∑ e, u (K e) * kd e) t := by
    have := HasDerivAt.sum (u := Finset.univ) (fun e _ => (hU e).comp t (hk e))
    convert this using 1
    funext s
    simp
  have hall := ((hVs.sub hBs).sub hDs).add hUs
  refine (hall.congr_deriv ?_).congr_of_eventuallyEq ?_
  · -- the algebra
    have hpx := sum_mul_bondPull g K X xd
    have hpy := sum_mul_bondPull g K Y yd
    have hgx : ∑ i, xd i * slGradX v g (ux t) X Y K i =
        ∑ i, v (X i ^ 2 + Y i ^ 2) * (2 * X i * xd i) - ∑ i, xd i * bondPull g K X i - ∑ i, xd i * ux t i := by
      rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => by unfold slGradX; ring
    have hgy : ∑ i, yd i * slGradY v g (uy t) X Y K i =
        ∑ i, v (X i ^ 2 + Y i ^ 2) * (2 * Y i * yd i) - ∑ i, yd i * bondPull g K Y i - ∑ i, yd i * uy t i := by
      rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => by unfold slGradY; ring
    have hsqx : ∑ i, xd i * slGradX v g (ux t) X Y K i = -∑ i, slGradX v g (ux t) X Y K i ^ 2 := by
      rw [← Finset.sum_neg_distrib]
      exact Finset.sum_congr rfl fun i _ => by rw [hxd]; ring
    have hsqy : ∑ i, yd i * slGradY v g (uy t) X Y K i = -∑ i, slGradY v g (uy t) X Y K i ^ 2 := by
      rw [← Finset.sum_neg_distrib]
      exact Finset.sum_congr rfl fun i _ => by rw [hyd]; ring
    have hkk : ∑ e, u (K e) * kd e - ∑ e, kd e * ampAlign g X Y e =
        -∑ e, mob (K e) * (u (K e) - ampAlign g X Y e) ^ 2 := by
      rw [← Finset.sum_sub_distrib, ← Finset.sum_neg_distrib]
      exact Finset.sum_congr rfl fun e _ => by rw [hkd]; ring
    have hV2 : ∑ i, v (X i ^ 2 + Y i ^ 2) * (2 * X i * xd i + 2 * Y i * yd i) =
        ∑ i, v (X i ^ 2 + Y i ^ 2) * (2 * X i * xd i) + ∑ i, v (X i ^ 2 + Y i ^ 2) * (2 * Y i * yd i) := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun i _ => by ring
    have hB2 : ∑ e, (kd e * ampAlign g X Y e + K e * (xd (g.src e) * X (g.dst e) + X (g.src e) * xd (g.dst e) +
          (yd (g.src e) * Y (g.dst e) + Y (g.src e) * yd (g.dst e)))) =
        ∑ e, kd e * ampAlign g X Y e + ∑ e, K e * (xd (g.src e) * X (g.dst e) + X (g.src e) * xd (g.dst e)) +
          ∑ e, K e * (yd (g.src e) * Y (g.dst e) + Y (g.src e) * yd (g.dst e)) := by
      rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun e _ => by ring
    have hD2 : ∑ i, (xd i * ux t i + X i * uxd i + (yd i * uy t i + Y i * uyd i)) =
        ∑ i, xd i * ux t i + ∑ i, yd i * uy t i + ∑ i, (X i * uxd i + Y i * uyd i) := by
      rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun i _ => by ring
    rw [hV2, hB2, hD2]
    linarith
  · exact Filter.Eventually.of_forall fun s => by simp [slEnergy]

/-- Amplitude free capital (undriven): `𝒞 = Σ_e k_e (x_s x_d + y_s y_d) − Σ_i V(ρ_i) − Σ_e U_r(k_e)`, with `U_r = clrCost r`. -/
def slFreeCapital (V : ℝ → ℝ) (g : BondGraph n m) (r : ℝ) (x y : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  ∑ e, k e * ampAlign g x y e - ∑ i, V (x i ^ 2 + y i ^ 2) - ∑ e, clrCost r (k e)

/-- **AMPLITUDE JOINT COHERENCE ASCENT (T1′).** Undriven Stuart–Landau units (any differentiable potential `V`, `V′ = v`)
on the gradient flow, with couplings on the amplitude-weighted bulk CLR `k̇_e = η[R₀(k_e)·a_s a_d cos Δθ_e − 2k_e/r]`
(positive couplings, `η ≥ 0`, `r ≠ 0`). The amplitude free capital has derivative
`Σ(∂E/∂x)² + Σ(∂E/∂y)² + Σ_e ηR₀(k_e)(U′(k_e) − a_s a_d cos Δθ_e)² ≥ 0`. -/
theorem sl_joint_coherence_ascent (g : BondGraph n m) (V v : ℝ → ℝ) (η r : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (x y : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hV : ∀ i, HasDerivAt V (v (x t i ^ 2 + y t i ^ 2)) (x t i ^ 2 + y t i ^ 2))
    (hx : ∀ i, HasDerivAt (fun s => x s i) (-slGradX v g 0 (x t) (y t) (k t) i) t)
    (hy : ∀ i, HasDerivAt (fun s => y s i) (-slGradY v g 0 (x t) (y t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (clrDrift η r (ampAlign g (x t) (y t) e) (k t e)) t) :
    HasDerivAt (fun s => slFreeCapital V g r (x s) (y s) (k s))
        (∑ i, slGradX v g 0 (x t) (y t) (k t) i ^ 2 + ∑ i, slGradY v g 0 (x t) (y t) (k t) i ^ 2 +
          ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - ampAlign g (x t) (y t) e) ^ 2) t ∧
      0 ≤ deriv (fun s => slFreeCapital V g r (x s) (y s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (clrCostSlope r (k t e) - ampAlign g (x t) (y t) e)) t := by
    intro e
    rw [← clrDrift_eq_mobility_form η r _ _ (hpos e) hr]
    exact hk e
  have hU : ∀ e, HasDerivAt (clrCost r) (clrCostSlope r (k t e)) (k t e) :=
    fun e => clrCost_hasDerivAt r (k t e) (hpos e)
  have h0 : ∀ i, HasDerivAt (fun _ : ℝ => (0 : Fin n → ℝ) i) ((0 : Fin n → ℝ) i) t :=
    fun i => hasDerivAt_const t _
  have hD := sl_driven_dissipation g V v (clrCost r) (clrCostSlope r) (clrMobility η)
    (fun _ => 0) (fun _ => 0) 0 0 x y k t hV h0 h0 hx hy hk' hU
  have hneg : HasDerivAt (fun s => slFreeCapital V g r (x s) (y s) (k s))
      (∑ i, slGradX v g 0 (x t) (y t) (k t) i ^ 2 + ∑ i, slGradY v g 0 (x t) (y t) (k t) i ^ 2 +
        ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - ampAlign g (x t) (y t) e) ^ 2) t := by
    have := hD.neg
    convert this using 1
    · funext s
      simp only [Pi.neg_apply]
      unfold slFreeCapital slEnergy
      simp
      ring
    · simp
      ring
  refine ⟨hneg, ?_⟩
  rw [hneg.deriv]
  have h1 : 0 ≤ ∑ i, slGradX v g 0 (x t) (y t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ i, slGradY v g 0 (x t) (y t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h3 : 0 ≤ ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - ampAlign g (x t) (y t) e) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

/-- Driven amplitude free capital `𝒞_u = −(E_u + Σ_e U_r(k_e))` (the drive term included in the energy). -/
def slDrivenCapital (V : ℝ → ℝ) (g : BondGraph n m) (r : ℝ) (ux uy x y : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  -(slEnergy V g ux uy x y k + ∑ e, clrCost r (k e))

/-- **DRIVEN CAPITAL BALANCE (T2, Stuart–Landau instance).** With a moving sensory drive `u(t)` (the organism's clamp /
nudge), the same flow gives `d𝒞_u/dt = D + Σ_i (x_i u̇x_i + y_i u̇y_i)` with `D ≥ 0` the joint dissipation: the capital
rises by relaxation and changes further only through the power the drive delivers; in particular
`d𝒞_u/dt ≥ Σ_i (x_i u̇x_i + y_i u̇y_i)`. -/
theorem sl_driven_capital_balance (g : BondGraph n m) (V v : ℝ → ℝ) (η r : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (ux uy : ℝ → Fin n → ℝ) (uxd uyd : Fin n → ℝ)
    (x y : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hV : ∀ i, HasDerivAt V (v (x t i ^ 2 + y t i ^ 2)) (x t i ^ 2 + y t i ^ 2))
    (hux : ∀ i, HasDerivAt (fun s => ux s i) (uxd i) t)
    (huy : ∀ i, HasDerivAt (fun s => uy s i) (uyd i) t)
    (hx : ∀ i, HasDerivAt (fun s => x s i) (-slGradX v g (ux t) (x t) (y t) (k t) i) t)
    (hy : ∀ i, HasDerivAt (fun s => y s i) (-slGradY v g (uy t) (x t) (y t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (clrDrift η r (ampAlign g (x t) (y t) e) (k t e)) t) :
    HasDerivAt (fun s => slDrivenCapital V g r (ux s) (uy s) (x s) (y s) (k s))
        (∑ i, slGradX v g (ux t) (x t) (y t) (k t) i ^ 2 + ∑ i, slGradY v g (uy t) (x t) (y t) (k t) i ^ 2 +
          ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - ampAlign g (x t) (y t) e) ^ 2 +
          ∑ i, (x t i * uxd i + y t i * uyd i)) t ∧
      ∑ i, (x t i * uxd i + y t i * uyd i) ≤ deriv (fun s => slDrivenCapital V g r (ux s) (uy s) (x s) (y s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (clrCostSlope r (k t e) - ampAlign g (x t) (y t) e)) t := by
    intro e
    rw [← clrDrift_eq_mobility_form η r _ _ (hpos e) hr]
    exact hk e
  have hU : ∀ e, HasDerivAt (clrCost r) (clrCostSlope r (k t e)) (k t e) :=
    fun e => clrCost_hasDerivAt r (k t e) (hpos e)
  have hD := sl_driven_dissipation g V v (clrCost r) (clrCostSlope r) (clrMobility η)
    ux uy uxd uyd x y k t hV hux huy hx hy hk' hU
  have hneg := hD.neg
  have hcap : HasDerivAt (fun s => slDrivenCapital V g r (ux s) (uy s) (x s) (y s) (k s))
      (∑ i, slGradX v g (ux t) (x t) (y t) (k t) i ^ 2 + ∑ i, slGradY v g (uy t) (x t) (y t) (k t) i ^ 2 +
        ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - ampAlign g (x t) (y t) e) ^ 2 +
        ∑ i, (x t i * uxd i + y t i * uyd i)) t := by
    convert hneg using 1
    ring
  refine ⟨hcap, ?_⟩
  rw [hcap.deriv]
  have h1 : 0 ≤ ∑ i, slGradX v g (ux t) (x t) (y t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h2 : 0 ≤ ∑ i, slGradY v g (uy t) (x t) (y t) (k t) i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have h3 : 0 ≤ ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - ampAlign g (x t) (y t) e) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

/-- Node records. -/
def node_driven_joint_balance : NodeMeta :=
  { decl := ``driven_joint_balance, rung := 0, kind := .proven, root := .mathematics,
    title := "Driven joint balance (first law): gradient state flow + mobility-gradient couplings give d/dt(E+ΣU) = −D + ∂E/∂t for any differentiable energy",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 (Theorem L, driven extension)" }

def node_driven_joint_integral_balance : NodeMeta :=
  { decl := ``driven_joint_integral_balance, rung := 0, kind := .proven, root := .mathematics,
    title := "Integrated capital balance: 𝒞(b) − 𝒞(a) = ∫D − ∫∂E/∂t (relaxation plus drive power)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4" }

def node_sl_joint_coherence_ascent : NodeMeta :=
  { decl := ``sl_joint_coherence_ascent, rung := 0, kind := .proven, root := .rooted, imports := ["SCOPE: rooted only for V = Landau (uniform parameters) and bond strengths k >= 0 (SpineStuartLandau)"],
    title := "AMPLITUDE JOINT COHERENCE ASCENT: Stuart–Landau units (any V) + amplitude-weighted bulk CLR make Σk a a cosΔθ − ΣV − ΣU non-decreasing",
    paper := "STUART_LANDAU_CLR_SEAM_PREREG_V1 §3 (deferred amplitude-weighted CLR); scope: real symmetric couplings, no rotation" }

def node_sl_driven_capital_balance : NodeMeta :=
  { decl := ``sl_driven_capital_balance, rung := 0, kind := .proven, root := .rooted, imports := ["SCOPE: rooted only for V = Landau (uniform parameters) and bond strengths k >= 0 (SpineStuartLandau)"],
    title := "Driven SL capital balance: with a moving clamp/nudge u(t), d𝒞/dt = D + Σ(x u̇x + y u̇y) ≥ drive power",
    paper := "nursery organism physics (v05/organism.py H_drive); scope as sl_joint_coherence_ascent" }

end

end AmplitudeJointCoherenceAscent

end Foundation.Rung0
