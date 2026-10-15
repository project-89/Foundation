/-
Rung 0 (substrate) — THERMAL JOINT COHERENCE ASCENT: noisy phases and the bulk CLR are one free-energy descent.

WHAT THIS EXTENDS. `JointCoherenceAscent.lean` proves the deterministic joint law: Kuramoto phases (identical
frequencies, no noise) together with the bulk A_K channel make the free coherence capital `Σ_e k_e cos Δφ_e − Σ_e U(k_e)`
non-decreasing. Its scope excluded noise. This file adds noise at temperature `T` in the finite form Foundation already
certifies: a finite phase alphabet whose configurations jump by continuous-time rates obeying detailed balance with
respect to the Gibbs law of the CURRENT couplings (`FiniteMarkovThermodynamics`, `FiniteNoisyOscillatorThermodynamics`:
the energy-biased Boltzmann rates are one realization, `boltzmannRates_realize`).

SETUP. `Ω` is a finite set of phase configurations; `c ω e` is bond `e`'s alignment in configuration `ω` (for a phase
grid, `cos Δφ_e`). The coupling-weighted alignment is `A_k(ω) = Σ_e k_e c_e(ω)`, the grid energy is `−A_k`, and the
Gibbs law at temperature `T` is `∝ exp(A_k/T)`. The phase law `q(t)` follows the master equation of rates in detailed
balance with `Gibbs_T(k(t))`; each coupling follows a mobility-weighted gradient against the ENSEMBLE alignment
`⟨c_e⟩_q = Σ_ω q_ω c_e(ω)`.

WHAT IS PROVEN HERE.
(1) `phase_capital_velocity`. Along the master equation, `Σ_ω q̇_ω (A_k(ω) − T log q_ω) = T·σ(q)` with `σ` the finite
    entropy production (≥ 0). This is the canon H-theorem re-expressed for the free capital.
(2) `thermal_joint_dissipation` (general `U`, mobility). With `k̇_e = −m_e (U′(k_e) − ⟨c_e⟩_q)`, the THERMAL FREE CAPITAL
        𝒞_T(q, k) = ⟨A_k⟩_q + T·S[q] − Σ_e U(k_e)
    has derivative exactly `T·σ(q) + Σ_e m_e (U′(k_e) − ⟨c_e⟩_q)²`. Phases and couplings move together; no adiabatic
    (fast-phase) elimination is assumed; the Gibbs law being balanced against moves with `k(t)`.
(3) `thermal_joint_coherence_ascent` (the instance). For the spine's bulk A_K driven by the ensemble alignment,
    `k̇_e = η[R₀(k_e)⟨c_e⟩ − 2k_e/r]`, with positive couplings, `η ≥ 0` and `T > 0`, 𝒞_T never decreases.
(4) `thermalCapital_eq_equilibrium_sub_negentropy` (the bridge). `𝒞_T(q,k) = T log Z_T(k) − Σ_e U(k_e) − T·D(q ‖ Gibbs_T(k))`
    exactly (`FiniteNonequilibriumFreeEnergy`), so `thermalCapital_le_equilibrium`: the thermal capital is bounded by its
    equilibrium value `T log Z_T(k) − ΣU`, with equality at the Gibbs law itself (`D = 0`, `relativeEntropy_self`). So
    `T log Z = max_q (⟨A⟩_q + T·S[q])`: the equilibrium capital is alignment plus `T` times entropy, maximized over phase
    laws (uniqueness of the maximizer is not proved here).
(5) `thermal_joint_ascent_hebbian`. The constant-mobility law `k̇_e = η(⟨c_e⟩_q − 2k_e/r)` (U = k²/r) is also an instance,
    with no positivity hypothesis. Its adiabatic single-bond continuum shadow is LT-67's "CLR descends
    V = η[−log I₀(K) + K²/r]" (T = 1, `log Z = log I₀`), and the corpus max-entropy reading "CLR ascends ψ(K) − K²/r".

HONEST SCOPE (do not round up).
- PRIOR ART. 𝒞_T is minus the nonequilibrium free energy `F(q,k) = ⟨−A_k⟩_q − T·S[q] + ΣU`, and the identity is the
  standard free-energy balance of stochastic thermodynamics with a time-dependent protocol (`dF/dt = Ẇ − T·σ`, the work
  rate `Ẇ = −Σ_e ⟨c_e⟩ k̇_e`; e.g. Esposito & Van den Broeck 2011), with the protocol chosen by a mobility-weighted
  gradient so that `Ẇ + d(ΣU)/dt ≤ 0`. Joint descent of a free energy in a distribution and in parameters is also the
  variational-EM / Boltzmann-learning structure (Neal & Hinton 1998). In-tree: the single-bond, fixed-alignment gradient
  form is `CLR.lean` (N-CLR-GRAD); the adiabatic single-bond thermal form is LT-67 and the max-entropy note (corpus,
  2026-02-17 and 2026-03-08); the passive H-theorem is `FiniteMarkovThermodynamics`. What is new here is the joint,
  non-adiabatic, any-finite-graph statement for the spine's own A_K, on the canon's own Markov kernel.
- The rise of 𝒞_T at fixed couplings is passive relaxation (`T·σ ≥ 0` is paid by the approach to Gibbs, since
  `𝒞_T = T log Z − ΣU − T·D`). It does not contradict `passive_noisyKuramoto_capitalRate_nonpositive`, which bounds a
  NEGENTROPY-calibrated capital (∝ D), the opposite sign. 𝒞_T is a relaxation Lyapunov function, not a claim that the
  system does work or grows without bound.
- Finite phase alphabet and complete-support rates (`StrictFiniteMarkovRates`). The torus diffusion limit, sparse local
  moves, the Fiedler/structural channel, amplitudes, heterogeneous frequencies and coupling-positivity invariance are not
  covered here. Temperature `T` is fixed.
- The canon composite `C = I_φ·ρ` is NOT the monotone quantity; see `JointCoherenceAscent.lean`.
- ASCENT IS NOT SURVIVAL. A non-decreasing capital is compatible with couplings decaying to zero. In the fully annealed
  single-bond continuum limit (`⟨c⟩ = R₀(k)`, drift `η(R₀² − 2k/r)`) there is no positive fixed point for
  `r < 8.2023` (`certs/annealed_extinction/annealed_extinction_cert.py`), which includes the operating `r ≈ 6.92`:
  there the capital ascends toward extinction. This file assumes no timescale separation and makes no claim about
  that regime either way.
- The finite-grid / torus-limit boundary is shared with the governed sibling program
  `docs/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-28/` (and `ContinuumThermodynamicLimitTransfer.lean`), which
  names the Fokker–Planck / diffusion limit as its own open item. Terminology: "joint" here is the continuous-time
  (phase law, couplings) flow; it is unrelated to the sealed Phase-41 discrete two-step process
  (`TargetCausalTwoStepCLRJointProcess.lean`) and to the LT-192 "Thermal CLR" stub in `docs/LT_MAP.md`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.FiniteNoisyOscillatorThermodynamics

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

namespace ThermalJointCoherenceAscent

open FiniteMarkovThermodynamics FiniteNonequilibriumFreeEnergy JointCoherenceAscent

noncomputable section

variable {Ω : Type*} [Fintype Ω] [Nonempty Ω] [DecidableEq Ω] {m : ℕ}

/-- Coupling-weighted alignment of configuration `ω`: `A_k(ω) = Σ_e k_e c_e(ω)`. -/
def alignment (c : Ω → Fin m → ℝ) (k : Fin m → ℝ) (ω : Ω) : ℝ := ∑ e, k e * c ω e

/-- The Gibbs law of the phase grid at temperature `T`: energy `−A_k` at inverse temperature `1/T`. -/
def gibbs (T : ℝ) (c : Ω → Fin m → ℝ) (k : Fin m → ℝ) : StrictProbabilityDistribution Ω :=
  gibbsEquilibrium (1 / T) (fun ω => -alignment c k ω)

/-- The grid partition function `Z_T(k) = Σ_ω exp(A_k(ω)/T)`. -/
def partition (T : ℝ) (c : Ω → Fin m → ℝ) (k : Fin m → ℝ) : ℝ :=
  gibbsPartition (1 / T) (fun ω => -alignment c k (ω : Ω))

/-- Bond `e`'s ensemble alignment under the phase law `q`: `⟨c_e⟩_q = Σ_ω q_ω c_e(ω)`. -/
def meanAlign (c : Ω → Fin m → ℝ) (q : Ω → ℝ) (e : Fin m) : ℝ := ∑ ω, q ω * c ω e

/-- Thermal free coherence capital `𝒞_T(q,k) = ⟨A_k⟩_q + T·S[q] − Σ_e U(k_e)` on a raw phase law `q`. -/
def thermalCapital (T : ℝ) (U : ℝ → ℝ) (c : Ω → Fin m → ℝ) (q : Ω → ℝ) (k : Fin m → ℝ) : ℝ :=
  ∑ ω, q ω * alignment c k ω - T * ∑ ω, q ω * Real.log (q ω) - ∑ e, U (k e)

/-- **Phase part.** For rates in detailed balance with `Gibbs_T(k)`, the master-equation velocity `v` satisfies
`Σ_ω v_ω (A_k(ω) − T log p_ω) = T·σ(p)`. -/
theorem phase_capital_velocity (T : ℝ) (hT : T ≠ 0) (c : Ω → Fin m → ℝ) (k : Fin m → ℝ)
    (rates : StrictFiniteMarkovRates Ω) (hbal : rates.DetailedBalance (gibbs T c k))
    (p : StrictProbabilityDistribution Ω) :
    ∑ ω, rates.probabilityVelocity p ω * (alignment c k ω - T * Real.log (p.probability ω)) =
      T * rates.entropyProduction p := by
  have hZ : 0 < partition T c k := gibbsPartition_positive _ _
  have hpt : ∀ ω, alignment c k ω - T * Real.log (p.probability ω) =
      -T * StrictFiniteMarkovRates.equilibriumLogDensity p (gibbs T c k) ω + T * Real.log (partition T c k) := by
    intro ω
    unfold StrictFiniteMarkovRates.equilibriumLogDensity
    rw [Real.log_div (p.positive ω).ne' ((gibbs T c k).positive ω).ne']
    change _ = -T * (Real.log (p.probability ω) -
      Real.log (Real.exp (-(1 / T) * -alignment c k ω) / partition T c k)) + T * Real.log (partition T c k)
    rw [Real.log_div (Real.exp_ne_zero _) hZ.ne', Real.log_exp]
    field_simp
    ring
  have hH := rates.relativeEntropyVelocity_eq_neg_entropyProduction p (gibbs T c k) hbal
  unfold StrictFiniteMarkovRates.relativeEntropyVelocity at hH
  calc ∑ ω, rates.probabilityVelocity p ω * (alignment c k ω - T * Real.log (p.probability ω))
      = -T * (∑ ω, rates.probabilityVelocity p ω * StrictFiniteMarkovRates.equilibriumLogDensity p (gibbs T c k) ω) +
          T * Real.log (partition T c k) * ∑ ω, rates.probabilityVelocity p ω := by
        rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun ω _ => by rw [hpt ω]; ring
    _ = T * rates.entropyProduction p := by
        rw [hH, rates.probabilityVelocity_total_zero p]
        ring

/-- **Thermal joint dissipation (general).** Phases follow the master equation of rates in detailed balance with the
Gibbs law of the current couplings; couplings follow `k̇_e = −m_e (U′(k_e) − ⟨c_e⟩_q)`. Then the thermal free capital
has derivative `T·σ(q) + Σ_e m_e (U′(k_e) − ⟨c_e⟩_q)²`. -/
theorem thermal_joint_dissipation (T : ℝ) (hT : T ≠ 0) (c : Ω → Fin m → ℝ) (U u mob : ℝ → ℝ)
    (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (-(mob (k t e)) * (u (k t e) - meanAlign c p.probability e)) t)
    (hU : ∀ e, HasDerivAt U (u (k t e)) (k t e)) :
    HasDerivAt (fun s => thermalCapital T U c (q s) (k s))
      (T * rates.entropyProduction p +
        ∑ e, mob (k t e) * (u (k t e) - meanAlign c p.probability e) ^ 2) t := by
  set v := rates.probabilityVelocity p with hv
  set kd : Fin m → ℝ := fun e => -(mob (k t e)) * (u (k t e) - meanAlign c p.probability e) with hkd
  -- alignment of each configuration moves with the couplings
  have hA : ∀ ω, HasDerivAt (fun s => alignment c (k s) ω) (∑ e, kd e * c ω e) t := by
    intro ω
    unfold alignment
    exact HasDerivAt.fun_sum (u := Finset.univ) fun e _ => (hk e).mul_const (c ω e)
  have hqA : ∀ ω, HasDerivAt (fun s => q s ω * alignment c (k s) ω)
      (v ω * alignment c (k t) ω + p.probability ω * ∑ e, kd e * c ω e) t := by
    intro ω
    have h := (hq ω).fun_mul (hA ω)
    rwa [hvalue ω] at h
  have hqlog : ∀ ω, HasDerivAt (fun s => q s ω * Real.log (q s ω))
      (v ω * (Real.log (p.probability ω) + 1)) t := by
    intro ω
    have hp : p.probability ω ≠ 0 := (p.positive ω).ne'
    have hlog := (hq ω).log (by rw [hvalue ω]; exact hp)
    have h := (hq ω).fun_mul hlog
    convert h using 1
    rw [hvalue ω]
    field_simp
  have hUk : ∀ e, HasDerivAt (fun s => U (k s e)) (u (k t e) * kd e) t :=
    fun e => (hU e).comp t (hk e)
  have hsum := ((HasDerivAt.fun_sum (u := Finset.univ) fun ω _ => hqA ω).sub
    ((HasDerivAt.fun_sum (u := Finset.univ) fun ω _ => hqlog ω).const_mul T)).sub
    (HasDerivAt.fun_sum (u := Finset.univ) fun e _ => hUk e)
  unfold thermalCapital
  convert hsum using 1
  -- the value: phase part + coupling part
  have hphase := phase_capital_velocity T hT c (k t) rates hbal p
  have hmean : ∑ ω, p.probability ω * ∑ e, kd e * c ω e = ∑ e, kd e * meanAlign c p.probability e := by
    unfold meanAlign
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun e _ => Finset.sum_congr rfl fun ω _ => by ring
  have hlog1 : ∑ ω, v ω * (Real.log (p.probability ω) + 1) = ∑ ω, v ω * Real.log (p.probability ω) := by
    simp_rw [mul_add, mul_one, Finset.sum_add_distrib]
    rw [hv, rates.probabilityVelocity_total_zero p, add_zero]
  have hsplit : ∑ ω, (v ω * alignment c (k t) ω + p.probability ω * ∑ e, kd e * c ω e) =
      ∑ ω, v ω * alignment c (k t) ω + ∑ e, kd e * meanAlign c p.probability e := by
    rw [Finset.sum_add_distrib, hmean]
  have hph : ∑ ω, v ω * alignment c (k t) ω - T * ∑ ω, v ω * Real.log (p.probability ω) =
      T * rates.entropyProduction p := by
    rw [← hphase, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun ω _ => by ring
  have hkpart : ∑ e, kd e * meanAlign c p.probability e - ∑ e, u (k t e) * kd e =
      ∑ e, mob (k t e) * (u (k t e) - meanAlign c p.probability e) ^ 2 := by
    rw [← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun e _ => by rw [hkd]; ring
  rw [hsplit, hlog1]
  linarith

/-- **THERMAL JOINT COHERENCE ASCENT.** Noisy phases (master equation in detailed balance with the Gibbs law of the
current couplings, temperature `T > 0`) and the spine's bulk A_K driven by the ensemble alignment
(`k̇_e = clrDrift η r ⟨c_e⟩_q k_e`). Along any trajectory with positive couplings, `η ≥ 0`, `r ≠ 0`, the thermal free
capital `⟨A_k⟩_q + T·S[q] − Σ_e U(k_e)` has derivative `T·σ(q) + Σ_e η R₀(k_e)(U′(k_e) − ⟨c_e⟩_q)² ≥ 0`. -/
theorem thermal_joint_coherence_ascent (η r T : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0) (hT : 0 < T)
    (c : Ω → Fin m → ℝ) (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hpos : ∀ e, 0 < k t e)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (clrDrift η r (meanAlign c p.probability e) (k t e)) t) :
    HasDerivAt (fun s => thermalCapital T (clrCost r) c (q s) (k s))
        (T * rates.entropyProduction p +
          ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - meanAlign c p.probability e) ^ 2) t ∧
      0 ≤ deriv (fun s => thermalCapital T (clrCost r) c (q s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-(clrMobility η (k t e)) * (clrCostSlope r (k t e) - meanAlign c p.probability e)) t := by
    intro e
    rw [← clrDrift_eq_mobility_form η r _ _ (hpos e) hr]
    exact hk e
  have hU : ∀ e, HasDerivAt (clrCost r) (clrCostSlope r (k t e)) (k t e) :=
    fun e => clrCost_hasDerivAt r (k t e) (hpos e)
  have hD := thermal_joint_dissipation T hT.ne' c (clrCost r) (clrCostSlope r) (clrMobility η) q k t rates p
    hbal hvalue hq hk' hU
  refine ⟨hD, ?_⟩
  rw [hD.deriv]
  have h1 : 0 ≤ T * rates.entropyProduction p := mul_nonneg hT.le (rates.entropyProduction_nonnegative p)
  have h2 : 0 ≤ ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - meanAlign c p.probability e) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg (clrMobility_nonneg η _ hη (hpos e)) (sq_nonneg _)
  linarith

/-- **Hebbian-decay instance (the LT-67 / max-entropy form).** `k̇_e = η(⟨c_e⟩_q − 2k_e/r)` is the constant-mobility case
with `U(k) = k²/r`. Along it the thermal capital has derivative `T·σ(q) + Σ_e η(2k_e/r − ⟨c_e⟩_q)² ≥ 0`; no positivity
of the couplings is needed. -/
theorem thermal_joint_ascent_hebbian (η r T : ℝ) (hη : 0 ≤ η) (hT : 0 < T)
    (c : Ω → Fin m → ℝ) (q : ℝ → Ω → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (rates : StrictFiniteMarkovRates Ω) (p : StrictProbabilityDistribution Ω)
    (hbal : rates.DetailedBalance (gibbs T c (k t)))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e) (η * (meanAlign c p.probability e - 2 * k t e / r)) t) :
    HasDerivAt (fun s => thermalCapital T (fun x => x ^ 2 / r) c (q s) (k s))
        (T * rates.entropyProduction p + ∑ e, η * (2 * k t e / r - meanAlign c p.probability e) ^ 2) t ∧
      0 ≤ deriv (fun s => thermalCapital T (fun x => x ^ 2 / r) c (q s) (k s)) t := by
  have hk' : ∀ e, HasDerivAt (fun s => k s e)
      (-((fun _ => η) (k t e)) * ((fun x => 2 * x / r) (k t e) - meanAlign c p.probability e)) t := by
    intro e
    convert hk e using 1
    ring
  have hU : ∀ e, HasDerivAt (fun x : ℝ => x ^ 2 / r) ((fun x => 2 * x / r) (k t e)) (k t e) := by
    intro e
    convert (hasDerivAt_pow 2 (k t e)).div_const r using 1
    simp
  have hD := thermal_joint_dissipation T hT.ne' c (fun x => x ^ 2 / r) (fun x => 2 * x / r) (fun _ => η)
    q k t rates p hbal hvalue hq hk' hU
  refine ⟨hD, ?_⟩
  rw [hD.deriv]
  have h1 : 0 ≤ T * rates.entropyProduction p := mul_nonneg hT.le (rates.entropyProduction_nonnegative p)
  have h2 : 0 ≤ ∑ e, η * (2 * k t e / r - meanAlign c p.probability e) ^ 2 :=
    Finset.sum_nonneg fun e _ => mul_nonneg hη (sq_nonneg _)
  linarith

omit [DecidableEq Ω] in
/-- **Bridge to the Gibbs ensemble.** `𝒞_T(p,k) = T log Z_T(k) − Σ_e U(k_e) − T·D(p ‖ Gibbs_T(k))`. -/
theorem thermalCapital_eq_equilibrium_sub_negentropy (T : ℝ) (hT : T ≠ 0) (U : ℝ → ℝ)
    (c : Ω → Fin m → ℝ) (k : Fin m → ℝ) (p : StrictProbabilityDistribution Ω) :
    thermalCapital T U c p.probability k =
      T * Real.log (partition T c k) - ∑ e, U (k e) - T * p.relativeEntropy (gibbs T c k) := by
  have h := freeEnergy_sub_equilibrium_eq_relativeEntropy (1 / T) (one_div_ne_zero hT)
    (fun ω => -alignment c k ω) p
  unfold nonequilibriumFreeEnergy equilibriumFreeEnergy thermodynamicNegentropy meanEnergy
    StrictProbabilityDistribution.mean StrictProbabilityDistribution.shannonEntropy at h
  have hinv : (1 / (1 / T)) = T := by field_simp
  rw [hinv] at h
  unfold thermalCapital partition gibbs
  simp only [mul_neg, Finset.sum_neg_distrib] at h
  linarith

omit [DecidableEq Ω] in
/-- **Gibbs variational bound.** At positive temperature the thermal capital never exceeds its equilibrium value
`T log Z_T(k) − Σ_e U(k_e)`. -/
theorem thermalCapital_le_equilibrium (T : ℝ) (hT : 0 < T) (U : ℝ → ℝ)
    (c : Ω → Fin m → ℝ) (k : Fin m → ℝ) (p : StrictProbabilityDistribution Ω) :
    thermalCapital T U c p.probability k ≤ T * Real.log (partition T c k) - ∑ e, U (k e) := by
  rw [thermalCapital_eq_equilibrium_sub_negentropy T hT.ne' U c k p]
  have hD := p.relativeEntropy_nonnegative (gibbs T c k)
  nlinarith

/-- **Realizability.** Foundation's energy-biased Boltzmann rates on the grid energy `−A_k` satisfy the detailed-balance
hypothesis of the ascent theorems at couplings `k`. -/
theorem boltzmannRates_realize (attempts : FiniteNoisyOscillatorThermodynamics.SymmetricAttemptRates Ω)
    (T : ℝ) (c : Ω → Fin m → ℝ) (k : Fin m → ℝ) :
    (attempts.boltzmannRates (1 / T) (fun ω => -alignment c k ω)).DetailedBalance (gibbs T c k) :=
  attempts.boltzmannRates_detailedBalance _ _

/-- Node records. -/
def node_thermal_joint_dissipation : NodeMeta :=
  { decl := ``thermal_joint_dissipation, rung := 0, kind := .proven, root := .mathematics,
    title := "Thermal joint dissipation: detailed-balance phase noise at the current couplings + mobility-weighted coupling gradient on ensemble alignment raise ⟨A⟩+T·S−ΣU at rate T·σ + Σ m(U′−⟨c⟩)²",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (thermal extension of JointCoherenceAscent)" }

def node_thermal_joint_coherence_ascent : NodeMeta :=
  { decl := ``thermal_joint_coherence_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "THERMAL JOINT COHERENCE ASCENT: finite noisy Kuramoto phases + bulk A_K on ⟨cos⟩ make ⟨Σk c⟩+T·S−ΣU(k) non-decreasing (no adiabatic assumption)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §4 Theorem L (scope: finite phase grid, full-support rates, bulk channel, fixed T)" }

def node_thermal_joint_ascent_hebbian : NodeMeta :=
  { decl := ``thermal_joint_ascent_hebbian, rung := 0, kind := .proven, root := .unrooted,
    title := "Thermal joint ascent, Hebbian-decay law k̇=η(⟨c⟩−2k/r): ⟨A⟩+T·S−Σk²/r non-decreasing with no positivity hypothesis (LT-67 form, non-adiabatic)",
    paper := "corpus LT-67 CLR potential theory (adiabatic single bond); this file (joint, finite grid)" }

def node_thermalCapital_equilibrium_bridge : NodeMeta :=
  { decl := ``thermalCapital_eq_equilibrium_sub_negentropy, rung := 0, kind := .proven, root := .mathematics,
    title := "Thermal capital = T log Z_T(k) − ΣU − T·D(q‖Gibbs_T(k)): free capital is equilibrium capital minus thermal negentropy",
    paper := "FiniteNonequilibriumFreeEnergy (F[p]−F_eq = T·D) specialized to the coupling-weighted alignment energy" }

end

end ThermalJointCoherenceAscent

end Foundation.Rung0
