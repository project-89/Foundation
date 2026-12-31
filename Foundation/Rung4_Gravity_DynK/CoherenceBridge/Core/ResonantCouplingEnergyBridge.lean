/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge`
- Milestone: `CB-016` (Resonant Q-power scaling, phased-array focusing, parametric laser threshold, Manley-Rowe conservation, pulsed CLR memory, Einstein-frame energy floor, cryogenic Carnot factor, and kinematic suppression)
- Track / Clearinghouse Tier: `Core` (Coherence Bridge Rung-4 trunk module)
- Source Provenance: `experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean` (sha256 `066dd3e786c945849a1707d25d3c84316818c428ba1f6e92620387bce2a8b356`)
- Verification: `0 sorry`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only
-/
/-
CB-016 Formal Companion: Resonant, Harmonic, & Laser-Like Coherent Amplification
on a Living Lattice + Real-World Coupling & Energy-Budget Confrontation.

Compiled with `-DwarningAsError=true` against pinned Foundation worktree
`wt-foundation-coherence-bridge-unified` (commit `91182a9608e71e4e5f6417e0141caaf6c70080bb`).
Zero `sorry`, zero custom axioms (strictly `[propext, Classical.choice, Quot.sound]`).

Scope disclosure: every theorem below states the exact mathematical hypotheses it
consumes:
  1. Exact driven damped harmonic resonator Q-factor power-reduction law, universal
     cycle-averaged power resonance peak, and N-emitter equal-per-emitter-amplitude
     phased-array scaling (proving U_coh = n * U_incoh AND P_coh = n * P_incoh with
     universal U / P = Q / ω0);
  2. Exact slow-envelope 2ω parametric / laser-like threshold (h_th = 2/Q), sub-threshold
     Lyapunov decay, above-threshold unique clamped steady state, and steady-state pump
     power balance (where nonlinear saturation loss is defined by P_sat := 2 β_sat I_ss U_ss);
  3. Exact closed unpumped three-wave Manley-Rowe action invariants and total energy
     conservation for phase-matched sum-frequency (ω1 + ω2 = ω3) and degenerate
     second-harmonic (2ω) mixing;
  4. Exact discrete-time repeated-pulse living-bond accumulation closed form, strict
     monotonicity, finite dissipation ceiling, conditional closed-loop living CLR
     susceptibility/memory-time advantage (assuming feedback rate reduction 0 < lfb < 1),
     and the exact first-order living CLR gain-bandwidth roll-off law;
  5. Exact cavity stored-energy and continuous-power consequences conditional on the
     weak-field Einstein-frame conformal-scalar gradient floor u_grad >= 3 a^2 / (8 pi G)
     (derived in `experiments/physics/bridge_audit/bridge-audit.md` §3 and passed here
     explicitly as hypothesis `hfloor`);
  6. Exact Einstein-frame scalar kinetic normalization Z >= 1/F and canonical amplitude bound;
  7. Exact cryogenic Carnot wall-plug power multiplier and net break-even Q-ratio criterion;
  8. Exact discrete traveling-wave kinematic bond-swing suppression |e^{iθ} - 1|^2 =
     4 sin^2(θ/2) <= min(θ^2, 4) (attaining 4 at odd multiples of π, explicitly verified
     at θ = π) and Tier-A defined living reciprocal-inertia wave-speed lever.

Full finite-temperature 3D Lebedev-26 SU(2) + CliffordCLR living-lattice simulations,
nonlinear real-time 3D cavity PDEs, and SI-unit hardware parameter tables are audited
numerically in `resonant_energy_engine.py` and `resonant_energy_study.py`.
-/
import Mathlib
import Foundation.Meta

noncomputable section
open Real

namespace Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge

/-! ## Section 1: Driven Damped Resonator Q-Power Reduction & Coherent Phased Arrays -/

/-- Steady-state squared displacement amplitude `A²(ω_d)` of a driven damped resonator
`ḧ + γ ḣ + ω_0² h = F cos(ω_d t)`. -/
def lorentzianAmpSq (F ω0 ωd γ : ℝ) : ℝ :=
  F ^ 2 / ((ω0 ^ 2 - ωd ^ 2) ^ 2 + (γ * ωd) ^ 2)

/-- Cycle-averaged stored harmonic energy `U = ½ ω_0² A²` (at unit effective mass). -/
def cavityStoredEnergy (ω0 ampSq : ℝ) : ℝ :=
  (1 / 2) * ω0 ^ 2 * ampSq

/-- Cycle-averaged dissipated (and steady-state input) power `P = ½ γ ω_d² A²`. -/
def cavityCyclePower (γ ωd ampSq : ℝ) : ℝ :=
  (1 / 2) * γ * ωd ^ 2 * ampSq

/-- **Theorem 1 (`CB-016` Pillar 1):**
For any driven damped cavity (`ω0 > 0`, `Q > 0`, `γ = ω0 / Q`, `F ≠ 0`):
1. On resonance (`ωd = ω0`), stored energy scales as `U_ss = F² Q² / (2 ω0²)` and
   cycle-averaged input/dissipated power satisfies exact conservation
   `P_in = P_diss = ω0 U_ss / Q` (exact `1/Q` power reduction at fixed stored energy);
2. Cycle-averaged absorbed power `P(ωd)` achieves its unique global maximum strictly at
   exact resonance `ωd = ω0` for all `ωd > 0, ωd ≠ ω0`;
3. For `n ≥ 2` emitters of equal per-emitter drive amplitude `f0 ≠ 0`, a phase-locked
   coherent array produces `n²` times single-emitter stored energy and strictly `n` times
   the incoherent sum (`U_coh = n · U_incoh > U_incoh`) while ALSO drawing `n` times the
   absorbed power (`P_coh = n · P_incoh`), preserving universal `U / P = Q / ω0` (phasing
   boosts coupling and spatial mode focus without violating energy conservation). -/
theorem driven_resonator_q_power_reduction_and_coherent_array
    (F ω0 Q f0 n : ℝ) (hω0 : 0 < ω0) (hQ : 0 < Q) (hF : F ≠ 0) (hf0 : f0 ≠ 0) (hn : 2 ≤ n) :
    let γ := ω0 / Q
    let A0sq := lorentzianAmpSq F ω0 ω0 γ
    let U0 := cavityStoredEnergy ω0 A0sq
    let P0 := cavityCyclePower γ ω0 A0sq
    let A1sq := lorentzianAmpSq f0 ω0 ω0 γ
    let U1 := cavityStoredEnergy ω0 A1sq
    let P1 := cavityCyclePower γ ω0 A1sq
    let AcohSq := lorentzianAmpSq (n * f0) ω0 ω0 γ
    let Ucoh := cavityStoredEnergy ω0 AcohSq
    let Pcoh := cavityCyclePower γ ω0 AcohSq
    let Uincoh := n * U1
    let Pincoh := n * P1
    A0sq = F ^ 2 * Q ^ 2 / ω0 ^ 4
      ∧ U0 = F ^ 2 * Q ^ 2 / (2 * ω0 ^ 2)
      ∧ P0 = ω0 * U0 / Q
      ∧ (∀ ωd : ℝ, 0 < ωd → ωd ≠ ω0 →
          cavityCyclePower γ ωd (lorentzianAmpSq F ω0 ωd γ) < P0)
      ∧ Ucoh = n ^ 2 * U1
      ∧ Ucoh = n * Uincoh
      ∧ Uincoh < Ucoh
      ∧ Pcoh = n * Pincoh
      ∧ Ucoh / Pcoh = Q / ω0
      ∧ Uincoh / Pincoh = Q / ω0 := by
  intro γ A0sq U0 P0 A1sq U1 P1 AcohSq Ucoh Pcoh Uincoh Pincoh
  have hω0_ne : ω0 ≠ 0 := ne_of_gt hω0
  have hQ_ne : Q ≠ 0 := ne_of_gt hQ
  have hγ_pos : 0 < γ := div_pos hω0 hQ
  have hA0 : A0sq = F ^ 2 * Q ^ 2 / ω0 ^ 4 := by
    simp only [A0sq, lorentzianAmpSq, γ]
    field_simp [hω0_ne, hQ_ne]
    ring
  have hU0 : U0 = F ^ 2 * Q ^ 2 / (2 * ω0 ^ 2) := by
    simp only [U0, cavityStoredEnergy, hA0]
    field_simp [hω0_ne]
  have hP0 : P0 = ω0 * U0 / Q := by
    simp only [P0, U0, cavityCyclePower, cavityStoredEnergy, γ]
    field_simp [hQ_ne]
  have hpeak : ∀ ωd : ℝ, 0 < ωd → ωd ≠ ω0 →
      cavityCyclePower γ ωd (lorentzianAmpSq F ω0 ωd γ) < P0 := by
    intro ωd hωd_pos hne
    have hsq_ne : ω0 ^ 2 - ωd ^ 2 ≠ 0 := by
      intro h0
      have hfac : (ω0 - ωd) * (ω0 + ωd) = 0 := by linarith
      rcases mul_eq_zero.mp hfac with hsub | hadd
      · exact hne (by linarith)
      · linarith
    have hdiff_pos : 0 < (ω0 ^ 2 - ωd ^ 2) ^ 2 := sq_pos_of_ne_zero hsq_ne
    have hγd_pos : 0 < (γ * ωd) ^ 2 := sq_pos_of_pos (mul_pos hγ_pos hωd_pos)
    have hden_lt : (γ * ωd) ^ 2 < (ω0 ^ 2 - ωd ^ 2) ^ 2 + (γ * ωd) ^ 2 := by linarith
    have hF2_pos : 0 < F ^ 2 := sq_pos_of_ne_zero hF
    have hP0_simp : P0 = (1 / 2) * F ^ 2 / γ := by
      simp only [P0, cavityCyclePower, A0sq, lorentzianAmpSq]
      have hγ_ne : γ ≠ 0 := ne_of_gt hγ_pos
      field_simp [hω0_ne, hγ_ne]
      ring
    have hPd_lt : cavityCyclePower γ ωd (lorentzianAmpSq F ω0 ωd γ) < (1 / 2) * F ^ 2 / γ := by
      simp only [cavityCyclePower, lorentzianAmpSq]
      have hden_pos : 0 < (ω0 ^ 2 - ωd ^ 2) ^ 2 + (γ * ωd) ^ 2 := by linarith
      have hfrac : F ^ 2 / ((ω0 ^ 2 - ωd ^ 2) ^ 2 + (γ * ωd) ^ 2) < F ^ 2 / (γ * ωd) ^ 2 :=
        div_lt_div_of_pos_left hF2_pos hγd_pos hden_lt
      have hmul_pos : 0 < (1 / 2) * γ * ωd ^ 2 := by positivity
      have hstep := mul_lt_mul_of_pos_left hfrac hmul_pos
      have hrhs : (1 / 2) * γ * ωd ^ 2 * (F ^ 2 / (γ * ωd) ^ 2) = (1 / 2) * F ^ 2 / γ := by
        have hγ_ne : γ ≠ 0 := ne_of_gt hγ_pos
        have hωd_ne : ωd ≠ 0 := ne_of_gt hωd_pos
        field_simp [hγ_ne, hωd_ne]
      linarith
    linarith
  have hU1_eq : U1 = f0 ^ 2 * Q ^ 2 / (2 * ω0 ^ 2) := by
    simp only [U1, A1sq, cavityStoredEnergy, lorentzianAmpSq, γ]
    field_simp [hω0_ne, hQ_ne]
    ring
  have hP1_eq : P1 = ω0 * U1 / Q := by
    simp only [P1, U1, cavityCyclePower, cavityStoredEnergy, γ]
    field_simp [hQ_ne]
  have hUcoh_eq : Ucoh = n ^ 2 * U1 := by
    simp only [Ucoh, AcohSq, cavityStoredEnergy, lorentzianAmpSq, γ, hU1_eq]
    field_simp [hω0_ne, hQ_ne]
    ring
  have hPcoh_eq : Pcoh = ω0 * Ucoh / Q := by
    simp only [Pcoh, Ucoh, cavityCyclePower, cavityStoredEnergy, γ]
    field_simp [hQ_ne]
  have hUcoh_incoh : Ucoh = n * Uincoh := by
    simp only [Uincoh, hUcoh_eq]
    ring
  have hPcoh_incoh : Pcoh = n * Pincoh := by
    simp only [Pincoh, hPcoh_eq, hP1_eq, hUcoh_eq]
    ring
  have hU1_pos : 0 < U1 := by
    rw [hU1_eq]
    have hf02 : 0 < f0 ^ 2 := sq_pos_of_ne_zero hf0
    positivity
  have hUincoh_pos : 0 < Uincoh := mul_pos (by linarith) hU1_pos
  have hUincoh_lt : Uincoh < Ucoh := by
    rw [hUcoh_incoh]
    nlinarith
  have hUcoh_pos : 0 < Ucoh := lt_trans hUincoh_pos hUincoh_lt
  have hPcoh_ratio : Ucoh / Pcoh = Q / ω0 := by
    rw [hPcoh_eq]
    have hUcoh_ne : Ucoh ≠ 0 := ne_of_gt hUcoh_pos
    field_simp [hω0_ne, hQ_ne, hUcoh_ne]
  have hPincoh_ratio : Uincoh / Pincoh = Q / ω0 := by
    have hPincoh_eq : Pincoh = ω0 * Uincoh / Q := by
      simp only [Pincoh, Uincoh, hP1_eq]
      ring
    rw [hPincoh_eq]
    have hUincoh_ne : Uincoh ≠ 0 := ne_of_gt hUincoh_pos
    field_simp [hω0_ne, hQ_ne, hUincoh_ne]
  exact ⟨hA0, hU0, hP0, hpeak, hUcoh_eq, hUcoh_incoh, hUincoh_lt,
         hPcoh_incoh, hPcoh_ratio, hPincoh_ratio⟩

/-! ## Section 2: Laser-Like Parametric 2ω Threshold & Gain-Clamp Conservation -/

/-- Net slow-envelope linear growth rate `g_eff = ¼ ω0 h_p - ω0 / (2 Q)` for a `2ω0`
parametric stiffness modulation of fractional depth `h_p`. -/
def paramNetGain (ω0 Q hp : ℝ) : ℝ :=
  (1 / 4) * ω0 * hp - ω0 / (2 * Q)

/-- Saturating slow-envelope parametric / laser cavity amplitude ODE right-hand side
`ȧ = g_eff a - β_sat a³`. -/
def paramAmpDeriv (ω0 Q hp βsat a : ℝ) : ℝ :=
  paramNetGain ω0 Q hp * a - βsat * a ^ 3

/-- Clamped steady-state squared amplitude `I_ss = g_eff / β_sat` above threshold. -/
def paramSteadyIntensity (ω0 Q hp βsat : ℝ) : ℝ :=
  paramNetGain ω0 Q hp / βsat

/-- **Theorem 2 (`CB-016` Pillar 2):**
For the slow-envelope `2ω0` parametric / laser cavity equation
`ȧ = (¼ ω0 h_p - ω0 / (2 Q)) a - β_sat a³` with `ω0 > 0, Q > 0, β_sat > 0`:
1. Sharp parametric threshold: `g_eff > 0 ↔ h_p > 2 / Q`;
2. Sub-threshold Lyapunov stability: if `h_p < 2 / Q`, then along any solution `a(t)` with
   `a(t) ≠ 0`, the envelope energy `½ a(t)²` decays strictly (`d/dt (½ a²) < 0`);
3. Above-threshold laser clamping: if `h_p > 2 / Q`, then `I_ss = g_eff / β_sat > 0` is the
   unique positive steady-state intensity (`∀ a > 0, ȧ = 0 ↔ a² = I_ss`);
4. Exact steady-state pump power conservation (zero free energy): linear cavity dissipation
   `P_diss = (ω0/Q) U_ss` plus nonlinear saturation loss `P_sat = 2 β_sat I_ss U_ss` equals
   exact parametric pump transfer `P_pump = (½ ω0 h_p) U_ss`, with `0 < P_diss < P_pump`. -/
theorem parametric_laser_threshold_and_gain_clamp_conservation
    (ω0 Q hp βsat : ℝ) (hω0 : 0 < ω0) (hQ : 0 < Q) (hβ : 0 < βsat) :
    (paramNetGain ω0 Q hp > 0 ↔ hp > 2 / Q)
      ∧ (hp < 2 / Q → ∀ (a : ℝ → ℝ) (t : ℝ),
          HasDerivAt a (paramAmpDeriv ω0 Q hp βsat (a t)) t → a t ≠ 0 →
          ∃ dE : ℝ, HasDerivAt (fun s => (1 / 2) * (a s) ^ 2) dE t ∧ dE < 0)
      ∧ (hp > 2 / Q →
          let Iss := paramSteadyIntensity ω0 Q hp βsat
          let Uss := (1 / 2) * ω0 ^ 2 * Iss
          let Pdiss := (ω0 / Q) * Uss
          let Psat := 2 * βsat * Iss * Uss
          let Ppump := ((1 / 2) * ω0 * hp) * Uss
          0 < Iss
            ∧ (∀ a : ℝ, 0 < a → (paramAmpDeriv ω0 Q hp βsat a = 0 ↔ a ^ 2 = Iss))
            ∧ Pdiss + Psat = Ppump
            ∧ 0 < Pdiss
            ∧ Pdiss < Ppump) := by
  have hQ_ne : Q ≠ 0 := ne_of_gt hQ
  have hβ_ne : βsat ≠ 0 := ne_of_gt hβ
  have hthresh : paramNetGain ω0 Q hp > 0 ↔ hp > 2 / Q := by
    simp only [paramNetGain]
    constructor
    · intro h
      have h1 : ω0 / (2 * Q) < (1 / 4) * ω0 * hp := by linarith
      have h2 : (1 / 4) * ω0 * (2 / Q) < (1 / 4) * ω0 * hp := by
        have heq : (1 / 4) * ω0 * (2 / Q) = ω0 / (2 * Q) := by field_simp [hQ_ne]; ring
        linarith
      exact lt_of_mul_lt_mul_left h2 (by positivity)
    · intro h
      have h1 : (1 / 4) * ω0 * (2 / Q) < (1 / 4) * ω0 * hp :=
        mul_lt_mul_of_pos_left h (by positivity)
      have heq : (1 / 4) * ω0 * (2 / Q) = ω0 / (2 * Q) := by field_simp [hQ_ne]; ring
      linarith
  have hsub : hp < 2 / Q → ∀ (a : ℝ → ℝ) (t : ℝ),
      HasDerivAt a (paramAmpDeriv ω0 Q hp βsat (a t)) t → a t ≠ 0 →
      ∃ dE : ℝ, HasDerivAt (fun s => (1 / 2) * (a s) ^ 2) dE t ∧ dE < 0 := by
    intro hlt a t ha hat_ne
    have hmul : (1 / 4) * ω0 * hp < (1 / 4) * ω0 * (2 / Q) :=
      mul_lt_mul_of_pos_left hlt (by positivity)
    have heq : (1 / 4) * ω0 * (2 / Q) = ω0 / (2 * Q) := by field_simp [hQ_ne]; ring
    have hg_neg : paramNetGain ω0 Q hp < 0 := by
      simp only [paramNetGain]
      linarith
    refine ⟨a t * paramAmpDeriv ω0 Q hp βsat (a t), ?_, ?_⟩
    · have hsq : HasDerivAt (fun s => (a s) ^ 2) (2 * a t * paramAmpDeriv ω0 Q hp βsat (a t)) t := by
        convert ha.mul ha using 1
        · funext s; simp [Pi.mul_apply, sq]
        · ring
      have hhalf := hsq.const_mul (1 / 2 : ℝ)
      convert hhalf using 1
      ring
    · simp only [paramAmpDeriv]
      have ha2_pos : 0 < (a t) ^ 2 := sq_pos_of_ne_zero hat_ne
      have ha4_pos : 0 < (a t) ^ 4 := by
        have : (a t) ^ 4 = ((a t) ^ 2) ^ 2 := by ring
        rw [this]
        exact sq_pos_of_pos ha2_pos
      have hterm1 : paramNetGain ω0 Q hp * (a t) ^ 2 < 0 :=
        mul_neg_of_neg_of_pos hg_neg ha2_pos
      have hterm2 : 0 < βsat * (a t) ^ 4 := mul_pos hβ ha4_pos
      have hrew : a t * (paramNetGain ω0 Q hp * a t - βsat * a t ^ 3) =
          paramNetGain ω0 Q hp * (a t) ^ 2 - βsat * (a t) ^ 4 := by ring
      linarith
  have habove : hp > 2 / Q →
      let Iss := paramSteadyIntensity ω0 Q hp βsat
      let Uss := (1 / 2) * ω0 ^ 2 * Iss
      let Pdiss := (ω0 / Q) * Uss
      let Psat := 2 * βsat * Iss * Uss
      let Ppump := ((1 / 2) * ω0 * hp) * Uss
      0 < Iss
        ∧ (∀ a : ℝ, 0 < a → (paramAmpDeriv ω0 Q hp βsat a = 0 ↔ a ^ 2 = Iss))
        ∧ Pdiss + Psat = Ppump
        ∧ 0 < Pdiss
        ∧ Pdiss < Ppump := by
    intro hgt Iss Uss Pdiss Psat Ppump
    have hg_pos : 0 < paramNetGain ω0 Q hp := hthresh.mpr hgt
    have hIss_pos : 0 < Iss := div_pos hg_pos hβ
    have hUss_pos : 0 < Uss := by
      simp only [Uss]
      positivity
    have hPdiss_pos : 0 < Pdiss := mul_pos (div_pos hω0 hQ) hUss_pos
    have hPsat_pos : 0 < Psat := by
      simp only [Psat]
      positivity
    have hbal : Pdiss + Psat = Ppump := by
      simp only [Pdiss, Psat, Ppump, Iss, paramSteadyIntensity, paramNetGain]
      field_simp [hQ_ne, hβ_ne]
      ring
    have huniq : ∀ a : ℝ, 0 < a → (paramAmpDeriv ω0 Q hp βsat a = 0 ↔ a ^ 2 = Iss) := by
      intro a ha_pos
      have ha_ne : a ≠ 0 := ne_of_gt ha_pos
      simp only [paramAmpDeriv, Iss, paramSteadyIntensity]
      constructor
      · intro h0
        have hfac : a * (paramNetGain ω0 Q hp - βsat * a ^ 2) = 0 := by linarith
        have hinner : paramNetGain ω0 Q hp - βsat * a ^ 2 = 0 :=
          (mul_eq_zero.mp hfac).resolve_left ha_ne
        field_simp [hβ_ne]
        linarith
      · intro ha2
        have hmul : βsat * a ^ 2 = paramNetGain ω0 Q hp := by
          rw [ha2]
          field_simp [hβ_ne]
        calc
          paramNetGain ω0 Q hp * a - βsat * a ^ 3 = (paramNetGain ω0 Q hp - βsat * a ^ 2) * a := by ring
          _ = 0 := by rw [hmul]; ring
    exact ⟨hIss_pos, huniq, hbal, hPdiss_pos, by linarith⟩
  exact ⟨hthresh, hsub, habove⟩

/-! ## Section 3: Exact Three-Wave Manley-Rowe & Second-Harmonic Conservation -/

/-- **Theorem 3 (`CB-016` Pillar 2):**
For any phase-matched three-wave harmonic interaction (`ω1 + ω2 = ω3`, `ω1, ω2, ω3 > 0`)
governed by the slow-envelope Hamiltonian ODEs
`ȧ1 = -κ a2 a3 / ω1`, `ȧ2 = -κ a1 a3 / ω2`, `ȧ3 = +κ a1 a2 / ω3`:
1. Both Manley-Rowe action invariants `ω1 a1² + ω3 a3²` and `ω2 a2² + ω3 a3²` have
   identically zero time derivative;
2. Total wave energy `ω1² a1² + ω2² a2² + ω3² a3²` is conserved identically (proving
   sum-frequency mixing strictly redistributes energy without creating net free work);
3. The degenerate second-harmonic system (`ω3 = 2 ω`, `ȧ1 = -2 κ a1 a3 / ω`,
   `ȧ3 = κ a1² / (2 ω)`) likewise conserves total wave energy `ω² a1² + (2 ω)² a3²`. -/
theorem manley_rowe_three_wave_harmonic_conservation
    (ω1 ω2 ω3 κ : ℝ) (hω1 : 0 < ω1) (hω2 : 0 < ω2) (hω3 : 0 < ω3) (hmatch : ω1 + ω2 = ω3) :
    (∀ (a1 a2 a3 : ℝ → ℝ) (t : ℝ),
      HasDerivAt a1 (-κ * a2 t * a3 t / ω1) t →
      HasDerivAt a2 (-κ * a1 t * a3 t / ω2) t →
      HasDerivAt a3 ( κ * a1 t * a2 t / ω3) t →
      HasDerivAt (fun s => ω1 * (a1 s) ^ 2 + ω3 * (a3 s) ^ 2) 0 t
        ∧ HasDerivAt (fun s => ω2 * (a2 s) ^ 2 + ω3 * (a3 s) ^ 2) 0 t
        ∧ HasDerivAt (fun s => ω1 ^ 2 * (a1 s) ^ 2 + ω2 ^ 2 * (a2 s) ^ 2 + ω3 ^ 2 * (a3 s) ^ 2) 0 t)
      ∧ (∀ (a1 a3 : ℝ → ℝ) (t : ℝ),
          HasDerivAt a1 (-2 * κ * a1 t * a3 t / ω1) t →
          HasDerivAt a3 (κ * (a1 t) ^ 2 / (2 * ω1)) t →
          HasDerivAt (fun s => ω1 ^ 2 * (a1 s) ^ 2 + (2 * ω1) ^ 2 * (a3 s) ^ 2) 0 t) := by
  have hω1_ne : ω1 ≠ 0 := ne_of_gt hω1
  have hω2_ne : ω2 ≠ 0 := ne_of_gt hω2
  have hω3_ne : ω3 ≠ 0 := ne_of_gt hω3
  constructor
  · intro a1 a2 a3 t h1 h2 h3
    have hd1 : HasDerivAt (fun s => (a1 s) ^ 2) (2 * a1 t * (-κ * a2 t * a3 t / ω1)) t := by
      convert h1.mul h1 using 1
      · funext s; simp [Pi.mul_apply, sq]
      · ring
    have hd2 : HasDerivAt (fun s => (a2 s) ^ 2) (2 * a2 t * (-κ * a1 t * a3 t / ω2)) t := by
      convert h2.mul h2 using 1
      · funext s; simp [Pi.mul_apply, sq]
      · ring
    have hd3 : HasDerivAt (fun s => (a3 s) ^ 2) (2 * a3 t * (κ * a1 t * a2 t / ω3)) t := by
      convert h3.mul h3 using 1
      · funext s; simp [Pi.mul_apply, sq]
      · ring
    refine ⟨?_, ?_, ?_⟩
    · convert (hd1.const_mul ω1).add (hd3.const_mul ω3) using 1
      field_simp [hω1_ne, hω3_ne]
      ring
    · convert (hd2.const_mul ω2).add (hd3.const_mul ω3) using 1
      field_simp [hω2_ne, hω3_ne]
      ring
    · convert ((hd1.const_mul (ω1 ^ 2)).add (hd2.const_mul (ω2 ^ 2))).add (hd3.const_mul (ω3 ^ 2)) using 1
      rw [← hmatch]
      field_simp [hω1_ne, hω2_ne, hω3_ne]
      ring
  · intro a1 a3 t h1 h3
    have hd1 : HasDerivAt (fun s => (a1 s) ^ 2) (2 * a1 t * (-2 * κ * a1 t * a3 t / ω1)) t := by
      convert h1.mul h1 using 1
      · funext s; simp [Pi.mul_apply, sq]
      · ring
    have hd3 : HasDerivAt (fun s => (a3 s) ^ 2) (2 * a3 t * (κ * (a1 t) ^ 2 / (2 * ω1))) t := by
      convert h3.mul h3 using 1
      · funext s; simp [Pi.mul_apply, sq]
      · ring
    convert (hd1.const_mul (ω1 ^ 2)).add (hd3.const_mul ((2 * ω1) ^ 2)) using 1
    field_simp [hω1_ne]
    ring

/-! ## Section 4: Living-Bond Repeated-Pulse Memory & Closed-Loop Susceptibility Advantage -/

/-- Discrete-time living-bond response after `n` identical pulses of kick `Δ1` with
inter-pulse retention factor `α = exp(-Γ_K T_rep) ∈ (0, 1)`. -/
def pulseAccum (α Δ1 : ℝ) : ℕ → ℝ
  | 0 => 0
  | n + 1 => α * pulseAccum α Δ1 n + Δ1

/-- Squared AC transfer magnitude `|H(ω)|² = χ² / (1 + (ω / Γ)²)` of a first-order
dissipative relaxation channel with DC susceptibility `χ` and relaxation rate `Γ`. -/
def firstOrderGainSq (χ Γ ω : ℝ) : ℝ :=
  χ ^ 2 / (1 + (ω / Γ) ^ 2)

/-- **Theorem 4 (`CB-016` Pillar 2):**
For a dissipative living-bond relaxation channel with inter-pulse retention `0 < α < 1`
and single-pulse kick `Δ1 > 0`:
1. Exact closed form: `x_n = Δ1 (1 - αⁿ) / (1 - α)` for every `n : ℕ`;
2. Strict monotone growth with pulse repetition (`x_n < x_{n+1}`);
3. Strict finite dissipation ceiling (`x_n < Δ1 / (1 - α)` for all `n`), proving
   repetition reduces required peak pulse amplitude while finite dissipation `Γ_K > 0`
   honestly bounds steady-state accumulation;
4. Steady-state repetition leverage `G_rep(α) = 1 / (1 - α) > 1` grows strictly as
   repetition period shrinks (`α1 < α2 → G_rep(α1) < G_rep(α2)`);
5. Assuming closed-loop living CLR feedback reduces effective restoring rate
   `Γ_live = Γ_frz (1 - lfb)` (`0 < lfb < 1`), BOTH memory time `τ_live = 1/Γ_live`
   and steady-state DC response `S̄ / Γ_live` strictly beat open-loop frozen-K by
   the exact factor `G = 1 / (1 - lfb) > 1`;
6. **Exact First-Order Living CLR Gain-Bandwidth Roll-Off Law:** under conserved
   gain-bandwidth product (`χ_live = G χ_frz`, `Γ_live = Γ_frz / G`), the squared
   dynamic ratio `R²(ω) = |H_live(ω)|² / |H_frz(ω)|²` equals `G²` at DC (`ω = 0`),
   satisfies `1 < R²(ω) < G²` for every `ω > 0`, and strictly decreases as modulation
   frequency `ω` rises (`0 ≤ ω1 < ω2 → R²(ω2) < R²(ω1)`). -/
theorem living_clr_pulse_accumulation_and_susceptibility_advantage
    (α Δ1 Γfrz lfb Sbar χfrz : ℝ)
    (hα0 : 0 < α) (hα1 : α < 1) (hΔ : 0 < Δ1)
    (hΓ : 0 < Γfrz) (hl0 : 0 < lfb) (hl1 : lfb < 1) (hS : 0 < Sbar) (hχ : 0 < χfrz) :
    (∀ n : ℕ, pulseAccum α Δ1 n = Δ1 * (1 - α ^ n) / (1 - α))
      ∧ (∀ n : ℕ, pulseAccum α Δ1 n < pulseAccum α Δ1 (n + 1))
      ∧ (∀ n : ℕ, pulseAccum α Δ1 n < Δ1 / (1 - α))
      ∧ (1 < 1 / (1 - α))
      ∧ (∀ α1 α2 : ℝ, 0 < α1 → α1 < α2 → α2 < 1 → 1 / (1 - α1) < 1 / (1 - α2))
      ∧ (let Γlive := Γfrz * (1 - lfb)
         let G := 1 / (1 - lfb)
         let χlive := G * χfrz
         0 < Γlive
           ∧ Γlive < Γfrz
           ∧ 1 / Γfrz < 1 / Γlive
           ∧ Sbar / Γlive = G * (Sbar / Γfrz)
           ∧ Sbar / Γfrz < Sbar / Γlive
           ∧ firstOrderGainSq χlive Γlive 0 / firstOrderGainSq χfrz Γfrz 0 = G ^ 2
           ∧ (∀ ω : ℝ, 0 < ω →
               1 < firstOrderGainSq χlive Γlive ω / firstOrderGainSq χfrz Γfrz ω
                 ∧ firstOrderGainSq χlive Γlive ω / firstOrderGainSq χfrz Γfrz ω < G ^ 2)
           ∧ (∀ ω1 ω2 : ℝ, 0 ≤ ω1 → ω1 < ω2 →
               firstOrderGainSq χlive Γlive ω2 / firstOrderGainSq χfrz Γfrz ω2 <
                 firstOrderGainSq χlive Γlive ω1 / firstOrderGainSq χfrz Γfrz ω1)) := by
  have h1mα : 0 < 1 - α := by linarith
  have h1mα_ne : 1 - α ≠ 0 := ne_of_gt h1mα
  have hclosed : ∀ n : ℕ, pulseAccum α Δ1 n = Δ1 * (1 - α ^ n) / (1 - α) := by
    intro n
    induction n with
    | zero =>
      simp [pulseAccum]
    | succ k ih =>
      simp only [pulseAccum, ih, pow_succ]
      field_simp [h1mα_ne]
      ring
  have hmono : ∀ n : ℕ, pulseAccum α Δ1 n < pulseAccum α Δ1 (n + 1) := by
    intro n
    rw [hclosed n, hclosed (n + 1)]
    have hαn_pos : 0 < α ^ n := pow_pos hα0 n
    have hpow_lt : α ^ (n + 1) < α ^ n := by
      rw [pow_succ]
      nlinarith
    have hnum : Δ1 * (1 - α ^ n) < Δ1 * (1 - α ^ (n + 1)) :=
      mul_lt_mul_of_pos_left (by linarith) hΔ
    exact div_lt_div_of_pos_right hnum h1mα
  have hceil : ∀ n : ℕ, pulseAccum α Δ1 n < Δ1 / (1 - α) := by
    intro n
    rw [hclosed n]
    have hαn_pos : 0 < α ^ n := pow_pos hα0 n
    have hnum : Δ1 * (1 - α ^ n) < Δ1 := by nlinarith
    exact div_lt_div_of_pos_right hnum h1mα
  have hGgt1 : 1 < 1 / (1 - α) := by
    rw [one_lt_div h1mα]
    linarith
  have hGmono : ∀ α1 α2 : ℝ, 0 < α1 → α1 < α2 → α2 < 1 → 1 / (1 - α1) < 1 / (1 - α2) := by
    intro α1 α2 _ h12 h2
    exact one_div_lt_one_div_of_lt (by linarith) (by linarith)
  refine ⟨hclosed, hmono, hceil, hGgt1, hGmono, ?_⟩
  intro Γlive G χlive
  have h1ml : 0 < 1 - lfb := by linarith
  have h1ml_ne : 1 - lfb ≠ 0 := ne_of_gt h1ml
  have hΓ_ne : Γfrz ≠ 0 := ne_of_gt hΓ
  have hχ_ne : χfrz ≠ 0 := ne_of_gt hχ
  have hΓlive_pos : 0 < Γlive := mul_pos hΓ h1ml
  have hΓlive_ne : Γlive ≠ 0 := ne_of_gt hΓlive_pos
  have hΓlive_lt : Γlive < Γfrz := by
    simp only [Γlive]
    nlinarith
  have hG_gt1 : 1 < G := by
    simp only [G]
    rw [one_lt_div h1ml]
    linarith
  have hG2_gt1 : 1 < G ^ 2 := by nlinarith
  have hτ : 1 / Γfrz < 1 / Γlive := one_div_lt_one_div_of_lt hΓlive_pos hΓlive_lt
  have hSratio : Sbar / Γlive = G * (Sbar / Γfrz) := by
    simp only [Γlive, G]
    field_simp [hΓ_ne, h1ml_ne]
  have hSlt : Sbar / Γfrz < Sbar / Γlive :=
    div_lt_div_of_pos_left hS hΓlive_pos hΓlive_lt
  have hratio_formula : ∀ ω : ℝ,
      firstOrderGainSq χlive Γlive ω / firstOrderGainSq χfrz Γfrz ω =
        1 + (G ^ 2 - 1) / (1 + G ^ 2 * (ω / Γfrz) ^ 2) := by
    intro ω
    have hden_f : 0 < 1 + (ω / Γfrz) ^ 2 := by positivity
    have hden_l : 0 < 1 + (ω / Γlive) ^ 2 := by positivity
    have hden_g : 0 < 1 + G ^ 2 * (ω / Γfrz) ^ 2 := by positivity
    have hω_rel : ω / Γlive = G * (ω / Γfrz) := by
      simp only [Γlive, G]
      field_simp [hΓ_ne, h1ml_ne]
    simp only [firstOrderGainSq, χlive]
    rw [hω_rel]
    have h1 : 1 + (G * (ω / Γfrz)) ^ 2 = 1 + G ^ 2 * (ω / Γfrz) ^ 2 := by ring
    rw [h1]
    have hden_f_ne : 1 + (ω / Γfrz) ^ 2 ≠ 0 := ne_of_gt hden_f
    have hden_g_ne : 1 + G ^ 2 * (ω / Γfrz) ^ 2 ≠ 0 := ne_of_gt hden_g
    field_simp [hχ_ne, hden_f_ne, hden_g_ne]
    ring
  have hdc : firstOrderGainSq χlive Γlive 0 / firstOrderGainSq χfrz Γfrz 0 = G ^ 2 := by
    rw [hratio_formula 0]
    norm_num
  have hbounds : ∀ ω : ℝ, 0 < ω →
      1 < firstOrderGainSq χlive Γlive ω / firstOrderGainSq χfrz Γfrz ω
        ∧ firstOrderGainSq χlive Γlive ω / firstOrderGainSq χfrz Γfrz ω < G ^ 2 := by
    intro ω hω
    rw [hratio_formula ω]
    have hnum_pos : 0 < G ^ 2 - 1 := by linarith
    have hden_gt1 : 1 < 1 + G ^ 2 * (ω / Γfrz) ^ 2 := by
      have hterm : 0 < G ^ 2 * (ω / Γfrz) ^ 2 := by positivity
      linarith
    have hfrac_pos : 0 < (G ^ 2 - 1) / (1 + G ^ 2 * (ω / Γfrz) ^ 2) :=
      div_pos hnum_pos (by linarith)
    have hfrac_lt : (G ^ 2 - 1) / (1 + G ^ 2 * (ω / Γfrz) ^ 2) < G ^ 2 - 1 := by
      have := div_lt_div_of_pos_left hnum_pos (by norm_num : (0 : ℝ) < 1) hden_gt1
      simpa using this
    exact ⟨by linarith, by linarith⟩
  have hroll : ∀ ω1 ω2 : ℝ, 0 ≤ ω1 → ω1 < ω2 →
      firstOrderGainSq χlive Γlive ω2 / firstOrderGainSq χfrz Γfrz ω2 <
        firstOrderGainSq χlive Γlive ω1 / firstOrderGainSq χfrz Γfrz ω1 := by
    intro ω1 ω2 hω1 h12
    rw [hratio_formula ω1, hratio_formula ω2]
    have hnum_pos : 0 < G ^ 2 - 1 := by linarith
    have hq_lt : (ω1 / Γfrz) ^ 2 < (ω2 / Γfrz) ^ 2 := by
      have hq1 : 0 ≤ ω1 / Γfrz := div_nonneg hω1 (le_of_lt hΓ)
      have hq12 : ω1 / Γfrz < ω2 / Γfrz := div_lt_div_of_pos_right h12 hΓ
      nlinarith
    have hden1_pos : 0 < 1 + G ^ 2 * (ω1 / Γfrz) ^ 2 := by positivity
    have hden_lt : 1 + G ^ 2 * (ω1 / Γfrz) ^ 2 < 1 + G ^ 2 * (ω2 / Γfrz) ^ 2 := by
      have hG2_pos : 0 < G ^ 2 := by positivity
      nlinarith
    have hdiv := div_lt_div_of_pos_left hnum_pos hden1_pos hden_lt
    linarith
  exact ⟨hΓlive_pos, hΓlive_lt, hτ, hSratio, hSlt, hdc, hbounds, hroll⟩

/-! ## Section 5: Einstein-Frame Static Gradient Energy Floor & Cavity Power Scaling -/

/-- Weak-field Einstein-frame local scalar gradient energy density floor
`u_grad >= 3 a² / (8 π G)` required to sustain static conformal acceleration `a`. -/
def einsteinGradEnergyDensityFloor (a G : ℝ) : ℝ :=
  3 * a ^ 2 / (8 * Real.pi * G)

/-- Minimum stored static field energy inside mode volume `V` (independent of `Q`). -/
def cavityMinStoredEnergy (a G V : ℝ) : ℝ :=
  V * einsteinGradEnergyDensityFloor a G

/-- Minimum continuous cavity maintenance power `P_min = ω U_min / Q`. -/
def cavityMinDrivePower (a G V ω Q : ℝ) : ℝ :=
  ω * cavityMinStoredEnergy a G V / Q

/-- **Theorem 5 (`CB-016` Conditional SI Projection):**
Conditional on the weak-field Einstein-frame conformal-scalar gradient energy floor
`hfloor : u_grad ≥ 3 a² / (8 π G)` (derived in `bridge-audit.md` §3 and taken here as an
explicit hypothesis), for any `G > 0, V > 0, ω > 0, Q > 0` and nonzero `a ≠ 0`:
1. Stored energy obeys `V · u_grad ≥ U_min(a, G, V) > 0`, strictly independent of `Q`;
2. Continuous cavity drive power obeys `ω (V u_grad) / Q ≥ P_min(a, G, V, ω, Q) > 0`;
3. Increasing cavity quality factor `Q2 > Q1 > 0` reduces minimum continuous drive power
   by the exact factor `P_min(Q2) / P_min(Q1) = Q1 / Q2 < 1` while leaving `U_min` fixed. -/
theorem einstein_gradient_energy_floor_and_cavity_power_law
    (a G V ω Q u_grad : ℝ)
    (ha : a ≠ 0) (hG : 0 < G) (hV : 0 < V) (hω : 0 < ω) (hQ : 0 < Q)
    (hfloor : einsteinGradEnergyDensityFloor a G ≤ u_grad) :
    0 < cavityMinStoredEnergy a G V
      ∧ cavityMinStoredEnergy a G V ≤ V * u_grad
      ∧ 0 < cavityMinDrivePower a G V ω Q
      ∧ cavityMinDrivePower a G V ω Q ≤ ω * (V * u_grad) / Q
      ∧ (∀ Q1 Q2 : ℝ, 0 < Q1 → Q1 < Q2 →
          cavityMinDrivePower a G V ω Q2 / cavityMinDrivePower a G V ω Q1 = Q1 / Q2
            ∧ cavityMinDrivePower a G V ω Q2 < cavityMinDrivePower a G V ω Q1) := by
  have ha2 : 0 < a ^ 2 := sq_pos_of_ne_zero ha
  have hpi : 0 < Real.pi := Real.pi_pos
  have hu_pos : 0 < einsteinGradEnergyDensityFloor a G := by
    simp only [einsteinGradEnergyDensityFloor]
    positivity
  have hUmin_pos : 0 < cavityMinStoredEnergy a G V := mul_pos hV hu_pos
  have hU_le : cavityMinStoredEnergy a G V ≤ V * u_grad :=
    mul_le_mul_of_nonneg_left hfloor (le_of_lt hV)
  have hPmin_pos : 0 < cavityMinDrivePower a G V ω Q :=
    div_pos (mul_pos hω hUmin_pos) hQ
  have hP_le : cavityMinDrivePower a G V ω Q ≤ ω * (V * u_grad) / Q := by
    simp only [cavityMinDrivePower]
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hU_le (le_of_lt hω)) (le_of_lt hQ)
  have hQscale : ∀ Q1 Q2 : ℝ, 0 < Q1 → Q1 < Q2 →
      cavityMinDrivePower a G V ω Q2 / cavityMinDrivePower a G V ω Q1 = Q1 / Q2
        ∧ cavityMinDrivePower a G V ω Q2 < cavityMinDrivePower a G V ω Q1 := by
    intro Q1 Q2 hQ1 h12
    have hQ2 : 0 < Q2 := lt_trans hQ1 h12
    have hQ1_ne : Q1 ≠ 0 := ne_of_gt hQ1
    have hQ2_ne : Q2 ≠ 0 := ne_of_gt hQ2
    have hωU_pos : 0 < ω * cavityMinStoredEnergy a G V := mul_pos hω hUmin_pos
    have hωU_ne : ω * cavityMinStoredEnergy a G V ≠ 0 := ne_of_gt hωU_pos
    constructor
    · simp only [cavityMinDrivePower]
      field_simp [hQ1_ne, hQ2_ne, hωU_ne]
    · simp only [cavityMinDrivePower]
      exact div_lt_div_of_pos_left hωU_pos hQ1 h12
  exact ⟨hUmin_pos, hU_le, hPmin_pos, hP_le, hQscale⟩

/-! ## Section 6: Einstein-Frame Kinetic Normalization Lower Bound -/

/-- Exact Einstein-frame scalar kinetic normalization `Z = 1/F + (3/2) M_Pl² (F'/F)²`. -/
def einsteinKineticZ (F Fp MPl : ℝ) : ℝ :=
  1 / F + (3 / 2) * MPl ^ 2 * (Fp / F) ^ 2

/-- **Theorem 6 (`CB-016` Pillar 3):**
For any positive conformal factor `F > 0` and Planck mass `M_Pl > 0`:
1. `Z(F, F', M_Pl) ≥ 1 / F > 0`, with strict inequality `Z > 1 / F` whenever `F' ≠ 0`;
2. The canonical-to-raw amplitude suppression factor obeys `1 / √Z ≤ √F`, with strict
   suppression `1 / √Z < √F` whenever `F' ≠ 0`. -/
theorem einstein_frame_kinetic_normalization_lower_bound
    (F Fp MPl : ℝ) (hF : 0 < F) (hM : 0 < MPl) :
    1 / F ≤ einsteinKineticZ F Fp MPl
      ∧ 0 < einsteinKineticZ F Fp MPl
      ∧ 1 / Real.sqrt (einsteinKineticZ F Fp MPl) ≤ Real.sqrt F
      ∧ (Fp ≠ 0 →
          1 / F < einsteinKineticZ F Fp MPl
            ∧ 1 / Real.sqrt (einsteinKineticZ F Fp MPl) < Real.sqrt F) := by
  have h1F_pos : 0 < 1 / F := one_div_pos.mpr hF
  have hterm_nn : 0 ≤ (3 / 2) * MPl ^ 2 * (Fp / F) ^ 2 := by positivity
  have hZ_ge : 1 / F ≤ einsteinKineticZ F Fp MPl := by
    simp only [einsteinKineticZ]
    linarith
  have hZ_pos : 0 < einsteinKineticZ F Fp MPl := lt_of_lt_of_le h1F_pos hZ_ge
  have hsqrt_F_pos : 0 < Real.sqrt F := Real.sqrt_pos.mpr hF
  have hsqrt_inv : Real.sqrt (1 / F) = 1 / Real.sqrt F := by
    rw [Real.sqrt_div (by norm_num : (0 : ℝ) ≤ 1), Real.sqrt_one]
  have hamp_le : 1 / Real.sqrt (einsteinKineticZ F Fp MPl) ≤ Real.sqrt F := by
    have hs : 1 / Real.sqrt F ≤ Real.sqrt (einsteinKineticZ F Fp MPl) := by
      rw [← hsqrt_inv]
      exact Real.sqrt_le_sqrt hZ_ge
    have hinv : 1 / Real.sqrt (einsteinKineticZ F Fp MPl) ≤ 1 / (1 / Real.sqrt F) :=
      one_div_le_one_div_of_le (one_div_pos.mpr hsqrt_F_pos) hs
    simpa [one_div_one_div] using hinv
  have hstrict : Fp ≠ 0 →
      1 / F < einsteinKineticZ F Fp MPl
        ∧ 1 / Real.sqrt (einsteinKineticZ F Fp MPl) < Real.sqrt F := by
    intro hFp
    have hF_ne : F ≠ 0 := ne_of_gt hF
    have hratio_ne : Fp / F ≠ 0 := div_ne_zero hFp hF_ne
    have hterm_pos : 0 < (3 / 2) * MPl ^ 2 * (Fp / F) ^ 2 := by
      have hsq : 0 < (Fp / F) ^ 2 := sq_pos_of_ne_zero hratio_ne
      positivity
    have hZ_gt : 1 / F < einsteinKineticZ F Fp MPl := by
      simp only [einsteinKineticZ]
      linarith
    have hs_lt : 1 / Real.sqrt F < Real.sqrt (einsteinKineticZ F Fp MPl) := by
      rw [← hsqrt_inv]
      exact Real.sqrt_lt_sqrt (le_of_lt h1F_pos) hZ_gt
    have hinv_lt : 1 / Real.sqrt (einsteinKineticZ F Fp MPl) < 1 / (1 / Real.sqrt F) :=
      one_div_lt_one_div_of_lt (one_div_pos.mpr hsqrt_F_pos) hs_lt
    exact ⟨hZ_gt, by simpa [one_div_one_div] using hinv_lt⟩
  exact ⟨hZ_ge, hZ_pos, hamp_le, hstrict⟩

/-! ## Section 7: Cryogenic Carnot Wall-Plug Power Trade-Off -/

/-- Total wall-plug power multiplier `1 + (T_h - T_c) / (η_cryo T_c)` combining RF input
and cryogenic heat-rejection power at cold stage `T_c` against ambient `T_h`. -/
def cryoWallPlugFactor (Th Tc ηcryo : ℝ) : ℝ :=
  1 + (Th - Tc) / (ηcryo * Tc)

/-- Total wall-plug power required to sustain stored energy `U` at frequency `ω` and
quality factor `Q` inside a cryogenic cavity at temperature `T_c`. -/
def cavityWallPlugPower (U ω Q Th Tc ηcryo : ℝ) : ℝ :=
  (ω * U / Q) * cryoWallPlugFactor Th Tc ηcryo

/-- **Theorem 7 (`CB-016` Pillar 3):**
For any cold cavity (`0 < Tc < Th`, cryocooler Carnot fraction `0 < ηcryo ≤ 1`,
`U > 0, ω > 0, Qw > 0, Qc > 0`):
1. The wall-plug multiplier satisfies the thermodynamic Carnot floor
   `cryoWallPlugFactor Th Tc ηcryo ≥ Th / Tc` (strictly greater whenever `ηcryo < 1`);
2. A cold cavity `(Qc, Tc)` uses strictly less total wall-plug power than a room-temperature
   cavity `(Qw, Th)` at identical stored energy `U` and frequency `ω` if and only if
   `Qc / Qw > 1 + (Th - Tc) / (ηcryo * Tc)`. -/
theorem cryogenic_carnot_wallplug_power_tradeoff
    (U ω Qw Qc Th Tc ηcryo : ℝ)
    (hU : 0 < U) (hω : 0 < ω) (hQw : 0 < Qw) (hQc : 0 < Qc)
    (hTc : 0 < Tc) (hTcTh : Tc < Th) (hη0 : 0 < ηcryo) (hη1 : ηcryo ≤ 1) :
    Th / Tc ≤ cryoWallPlugFactor Th Tc ηcryo
      ∧ (ηcryo < 1 → Th / Tc < cryoWallPlugFactor Th Tc ηcryo)
      ∧ (cavityWallPlugPower U ω Qc Th Tc ηcryo < ω * U / Qw ↔
          Qc / Qw > cryoWallPlugFactor Th Tc ηcryo) := by
  have hTc_ne : Tc ≠ 0 := ne_of_gt hTc
  have hΔT : 0 < Th - Tc := by linarith
  have hηTc : 0 < ηcryo * Tc := mul_pos hη0 hTc
  have hcarnot_eq : Th / Tc = 1 + (Th - Tc) / Tc := by
    field_simp [hTc_ne]
    ring
  have hge : Th / Tc ≤ cryoWallPlugFactor Th Tc ηcryo := by
    rw [hcarnot_eq]
    simp only [cryoWallPlugFactor]
    have hden : ηcryo * Tc ≤ Tc := by nlinarith
    have hdiv : (Th - Tc) / Tc ≤ (Th - Tc) / (ηcryo * Tc) :=
      div_le_div_of_nonneg_left (le_of_lt hΔT) hηTc hden
    linarith
  have hstrict : ηcryo < 1 → Th / Tc < cryoWallPlugFactor Th Tc ηcryo := by
    intro hηlt
    rw [hcarnot_eq]
    simp only [cryoWallPlugFactor]
    have hden : ηcryo * Tc < Tc := by nlinarith
    have hdiv : (Th - Tc) / Tc < (Th - Tc) / (ηcryo * Tc) :=
      div_lt_div_of_pos_left hΔT hηTc hden
    linarith
  have hbreakeven : cavityWallPlugPower U ω Qc Th Tc ηcryo < ω * U / Qw ↔
      Qc / Qw > cryoWallPlugFactor Th Tc ηcryo := by
    have hωU : 0 < ω * U := mul_pos hω hU
    have hQc_ne : Qc ≠ 0 := ne_of_gt hQc
    have hQw_ne : Qw ≠ 0 := ne_of_gt hQw
    simp only [cavityWallPlugPower, gt_iff_lt]
    constructor
    · intro h
      have h1 : (ω * U) * (cryoWallPlugFactor Th Tc ηcryo / Qc) < (ω * U) * (1 / Qw) := by
        have hl : (ω * U / Qc) * cryoWallPlugFactor Th Tc ηcryo =
            (ω * U) * (cryoWallPlugFactor Th Tc ηcryo / Qc) := by ring
        have hr : ω * U / Qw = (ω * U) * (1 / Qw) := by ring
        linarith
      have h2 : cryoWallPlugFactor Th Tc ηcryo / Qc < 1 / Qw :=
        lt_of_mul_lt_mul_left h1 (le_of_lt hωU)
      have h3 := mul_lt_mul_of_pos_right h2 hQc
      have hl2 : cryoWallPlugFactor Th Tc ηcryo / Qc * Qc = cryoWallPlugFactor Th Tc ηcryo := by
        field_simp [hQc_ne]
      have hr2 : 1 / Qw * Qc = Qc / Qw := by ring
      linarith
    · intro h
      have h2 : cryoWallPlugFactor Th Tc ηcryo / Qc < 1 / Qw := by
        have h3 := div_lt_div_of_pos_right h hQc
        have hr2 : Qc / Qw / Qc = 1 / Qw := by field_simp [hQc_ne, hQw_ne]
        linarith
      have h1 := mul_lt_mul_of_pos_left h2 hωU
      have hl : (ω * U) * (cryoWallPlugFactor Th Tc ηcryo / Qc) =
          (ω * U / Qc) * cryoWallPlugFactor Th Tc ηcryo := by ring
      have hr : (ω * U) * (1 / Qw) = ω * U / Qw := by ring
      linarith
  exact ⟨hge, hstrict, hbreakeven⟩

/-! ## Section 8: SIM-12 Kinematic Bond-Swing Suppression & Tier-A Living Speed Lever -/

/-- Squared discrete traveling-wave bond swing `|e^{iθ} - 1|² = (1 - cos θ)² + sin² θ`. -/
def kinematicBondSwingSq (θ : ℝ) : ℝ :=
  (1 - Real.cos θ) ^ 2 + (Real.sin θ) ^ 2

/-- **Theorem 8 (`CB-016` Pillar 3):**
1. Exact discrete traveling-wave bond-swing identity: `|e^{iθ} - 1|² = 4 sin²(θ / 2)` for
   all `θ ∈ ℝ`;
2. Universal long-wavelength quadratic suppression bound: `|e^{iθ} - 1|² ≤ θ²` for all `θ`
   (formalizing SIM-12's traveling-wave kinematic suppression for `q a ≪ 1`);
3. Exact zone-edge maximum: `|e^{iθ} - 1|² ≤ 4` for all `θ`, attained at odd multiples of `π`
   (explicitly verified at `θ = π`);
4. Tier-A defined living analog speed lever (`η_c ≡ 0`): defining reciprocal-inertia speed
   `c_live := c0 (1 + δ)` vs. static inertia `c_frz := c0 √(1 + δ)` (for `c0 > 0, ω0 > 0, δ > 0`),
   relative speed shift equals `δ` exactly, resonant frequency shifts linearly as `1 + δ`,
   and `c0 < c_frz < c_live`. -/
theorem kinematic_bond_swing_suppression_and_analog_speed_lever
    (c0 ω0 δ : ℝ) (hc0 : 0 < c0) (hω0 : 0 < ω0) (hδ : 0 < δ) :
    (∀ θ : ℝ, kinematicBondSwingSq θ = 4 * (Real.sin (θ / 2)) ^ 2)
      ∧ (∀ θ : ℝ, kinematicBondSwingSq θ ≤ θ ^ 2)
      ∧ (∀ θ : ℝ, kinematicBondSwingSq θ ≤ 4)
      ∧ kinematicBondSwingSq Real.pi = 4
      ∧ (let s := 1 + δ
         let clive := c0 * s
         let cfrz := c0 * Real.sqrt s
         (clive - c0) / c0 = δ
           ∧ (ω0 * s) / ω0 = s
           ∧ c0 < cfrz
           ∧ cfrz < clive) := by
  have hid : ∀ θ : ℝ, kinematicBondSwingSq θ = 4 * (Real.sin (θ / 2)) ^ 2 := by
    intro θ
    have hcos_sq : (Real.cos θ) ^ 2 + (Real.sin θ) ^ 2 = 1 := Real.cos_sq_add_sin_sq θ
    have hhalf : Real.cos θ = 1 - 2 * (Real.sin (θ / 2)) ^ 2 := by
      have h2 := Real.cos_two_mul' (θ / 2)
      have h2eq : 2 * (θ / 2) = θ := by ring
      rw [h2eq] at h2
      have hcs := Real.cos_sq_add_sin_sq (θ / 2)
      linarith
    simp only [kinematicBondSwingSq]
    nlinarith [hcos_sq, hhalf]
  have hquad : ∀ θ : ℝ, kinematicBondSwingSq θ ≤ θ ^ 2 := by
    intro θ
    rw [hid θ]
    have habs : |Real.sin (θ / 2)| ≤ |θ / 2| := Real.abs_sin_le_abs
    have hsq : (Real.sin (θ / 2)) ^ 2 ≤ (θ / 2) ^ 2 := by
      have h1 : |Real.sin (θ / 2)| ^ 2 ≤ |θ / 2| ^ 2 :=
        sq_le_sq.mpr (by simpa [abs_abs] using habs)
      simpa [sq_abs] using h1
    linarith
  have hmax4 : ∀ θ : ℝ, kinematicBondSwingSq θ ≤ 4 := by
    intro θ
    rw [hid θ]
    have hle1 : (Real.sin (θ / 2)) ^ 2 ≤ 1 := Real.sin_sq_le_one (θ / 2)
    linarith
  have hpi : kinematicBondSwingSq Real.pi = 4 := by
    rw [hid Real.pi, Real.sin_pi_div_two]
    norm_num
  refine ⟨hid, hquad, hmax4, hpi, ?_⟩
  intro s clive cfrz
  have hc0_ne : c0 ≠ 0 := ne_of_gt hc0
  have hω0_ne : ω0 ≠ 0 := ne_of_gt hω0
  have hs_gt1 : 1 < s := by simp only [s]; linarith
  have hs_pos : 0 < s := by linarith
  have hsqrt_gt1 : 1 < Real.sqrt s := by
    rw [← Real.sqrt_one]
    exact Real.sqrt_lt_sqrt (by norm_num) hs_gt1
  have hsqrt_lt_s : Real.sqrt s < s := by
    have hsq_lt : (Real.sqrt s) ^ 2 < s ^ 2 := by
      rw [Real.sq_sqrt (le_of_lt hs_pos)]
      nlinarith
    have hsqrt_nn : 0 ≤ Real.sqrt s := Real.sqrt_nonneg s
    nlinarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp only [clive, s]
    field_simp [hc0_ne]
    ring
  · field_simp [hω0_ne]
  · simp only [cfrz]
    nlinarith
  · simp only [cfrz, clive]
    nlinarith


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_driven_resonator_q_power_reduction_and_coherent_array : NodeMeta :=
  { decl := ``driven_resonator_q_power_reduction_and_coherent_array,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: driven damped linear harmonic resonator and N-emitter array; SCOPE: 1/Q drive-power law and universal U/P=Q/omega ceiling", "PROVENANCE: lock-introduced (CB-016, sha256=066dd3e786c94584)"],
    title := "CB-016 — Resonant Q-power reduction and coherent array focusing law",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean" }

def node_parametric_laser_threshold_and_gain_clamp_conservation : NodeMeta :=
  { decl := ``parametric_laser_threshold_and_gain_clamp_conservation,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: slow-envelope 2*omega parametric oscillator with saturating clamp; SCOPE: exact h_th=2/Q threshold and power balance", "PROVENANCE: lock-introduced (CB-016, sha256=066dd3e786c94584)"],
    title := "CB-016 — Parametric 2*omega threshold h_th=2/Q and gain-clamp conservation",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean" }

def node_manley_rowe_three_wave_harmonic_conservation : NodeMeta :=
  { decl := ``manley_rowe_three_wave_harmonic_conservation,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: closed three-wave nonlinear Hamiltonian; SCOPE: exact Manley-Rowe action conservation", "PROVENANCE: lock-introduced (CB-016, sha256=066dd3e786c94584)"],
    title := "CB-016 — Exact Manley-Rowe three-wave harmonic conservation",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean" }

def node_living_clr_pulse_accumulation_and_susceptibility_advantage : NodeMeta :=
  { decl := ``living_clr_pulse_accumulation_and_susceptibility_advantage,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: linear-response pulsed CLR memory and conserved-GBW roll-off; SCOPE: cumulative pulse buildup and dynamic living susceptibility gain", "PROVENANCE: lock-introduced (CB-016, sha256=066dd3e786c94584)"],
    title := "CB-016 — Pulsed CLR accumulation and living dynamic susceptibility advantage",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean" }

def node_einstein_gradient_energy_floor_and_cavity_power_law : NodeMeta :=
  { decl := ``einstein_gradient_energy_floor_and_cavity_power_law,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: weak-field conformal-scalar Einstein-frame energy density; SCOPE: conditional Q-independent stored-energy floor 3*a^2/(8*pi*G)", "PROVENANCE: lock-introduced (CB-016, sha256=066dd3e786c94584)"],
    title := "CB-016 — Conditional Einstein-frame gradient energy floor and cavity power law",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean" }

def node_einstein_frame_kinetic_normalization_lower_bound : NodeMeta :=
  { decl := ``einstein_frame_kinetic_normalization_lower_bound,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: Brans-Dicke/Einstein-frame kinetic normalization Z; SCOPE: lower bound on Z and amplitude suppression 1/sqrt(Z)", "PROVENANCE: lock-introduced (CB-016, sha256=066dd3e786c94584)"],
    title := "CB-016 — Einstein-frame kinetic normalization lower bound",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean" }

def node_cryogenic_carnot_wallplug_power_tradeoff : NodeMeta :=
  { decl := ``cryogenic_carnot_wallplug_power_tradeoff,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: Carnot cryogenic cooling wall-plug multiplier; SCOPE: exact SRF vs room-temperature stored-energy-per-wall-watt tradeoff", "PROVENANCE: lock-introduced (CB-016, sha256=066dd3e786c94584)"],
    title := "CB-016 — Cryogenic Carnot wall-plug power tradeoff for high-Q cavities",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean" }

def node_kinematic_bond_swing_suppression_and_analog_speed_lever : NodeMeta :=
  { decl := ``kinematic_bond_swing_suppression_and_analog_speed_lever,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: discrete lattice (q*a)^2 kinematic coupling and analog carrier scaling; SCOPE: kinematic suppression and parallel analog speed lever", "PROVENANCE: lock-introduced (CB-016, sha256=066dd3e786c94584)"],
    title := "CB-016 — Kinematic (q*a)^2 suppression and analog settling speed lever",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/ResonantCouplingEnergyBridge.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge

#print axioms Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge.driven_resonator_q_power_reduction_and_coherent_array
#print axioms Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge.parametric_laser_threshold_and_gain_clamp_conservation
#print axioms Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge.manley_rowe_three_wave_harmonic_conservation
#print axioms Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge.living_clr_pulse_accumulation_and_susceptibility_advantage
#print axioms Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge.einstein_gradient_energy_floor_and_cavity_power_law
#print axioms Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge.einstein_frame_kinetic_normalization_lower_bound
#print axioms Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge.cryogenic_carnot_wallplug_power_tradeoff
#print axioms Foundation.Rung4.CoherenceBridge.Core.ResonantCouplingEnergyBridge.kinematic_bond_swing_suppression_and_analog_speed_lever
