/-
Rung 0 (substrate) — THE COSTS OF REMEMBERING: A NAT OF TRACE COSTS kT OF FREE ENERGY; THROUGH A PASSIVE LINEAR
MEDIUM, READING A CONTEXT D BACK NEEDS TRAINING TRIALS AT LEAST IN PROPORTION TO HEAT TIMES DEPTH OVER WRITE POWER; A
LATCH BUYS HOLDING TIME EXPONENTIAL IN ITS BARRIER OVER THE HEAT.

DESIGN 11.190: memory, the training budget, depth, heat, free energy and the number of oscillators in one account.

THE MODEL (TraceInformation's, restated below). A cue of amplitude `u` couples with strength `c` into a linear relaxation
mode of rate `γ > 0` for a time `τ` and is read `t` later. The mode's energy `E(x) = γx²/2` at temperature `T > 0`
(`k_B = 1`) gives a Gaussian Gibbs law of variance `T/γ`; the write moves the mean to `μ = u c (1 − e^{−γτ}) e^{−γt}/γ`
and leaves the variance; `traceInfo c γ τ t T = c² (1 − e^{−γτ})² e^{−2γt}/(γT)` is the Fisher information about `u`.
Independent (Hermitian) modes add, as do independent trials. `S = Σᵢ cᵢ²` is the write power and
`B(T, D, S) = 2 e T D P/(S τ²)` the budget bound for precision `P` read `D` back.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `traceInfo_le_inv_delay` (reproved), `modes_traceInfo_le`: a mode of any rate carries at most `c² τ²/(2 e T t)`, a
  medium `S τ²/(2 e T t)`, whatever its spectrum.
* `free_energy_excess`: at equal variance (equal entropy) a state of mean `μ` exceeds the mean-0 state by `ΔF = γμ²/2`.
* `free_energy_eq_T_mul_kl`: at the Gibbs variance `ΔF = T D`, `D` the relative entropy: A NAT OF TRACE COSTS `T`.
* `kl_eq_half_info`: the trace's relative entropy is `u² traceInfo/2` (so `traceFree_eq`: `ΔF = T u² traceInfo/2`).
* `info_eq_free_energy`: `traceInfo = 2ΔF/(T u²)`: THE INFORMATION IS THE TRACE'S FREE ENERGY IN THERMAL UNITS.
* `trials_info_le`, `trials_ge`: trials of at most `I₀` each carry at most `n I₀`; a decision that needs total Fisher
  information `P` (Cramér–Rao) needs at least `P/I₀` of them.
* `budget_ge`: THE BUDGET LAW: trials reading `D` back that reach information `P` number `n ≥ B(T, D, S)`, any spectra.
* `budget_double_depth`, `budget_half_heat`, `budget_power`, `budget_write_length`, `heat_depth_trade`: twice the depth
  doubles `B`; half the heat halves it; `k` times the power divides it by `k`, twice the write length by 4; half the
  heat at twice the depth leaves it unchanged.
* `budget_count`: `N` oscillators of strength at most `c₀` need `n ≥ 2 e T D P/(N c₀² τ²)`: the four levers.
* `free_energy_budget`: THE BUDGET IS A FREE-ENERGY ACCOUNT: a trial's trace holds `T u² I/2` of free energy over the
  modes, at most `u² S τ²/(4 e D)` whatever the heat (`B` is the ratio of `T u² P/2` to that: the heat prices each nat).
* `budget_tight`: THE BOUND IS TIGHT WITHIN 9/4, IN INFORMATION: modes at the rate `1/(2D)`, written for `τ ≤ D`, reach
  Fisher information `P` in every `n ≥ 9B/4` trials (each mode carries at least `4/9` of its 1/t ceiling).
* `latch_barrier_ge`: under the Arrhenius law `τ_hold = τ₀ e^{kΔV₁/T}` (LatchWindow's receipt; a definition here) a
  latch's lifetime reaches `t` iff `kΔV₁ ≥ T log(t/τ₀)`: a barrier LOGARITHMIC in the holding time.
* `trace_power_ge`: a trace keeping information `I₀` at delay `t` needs `S τ² ≥ 2 e T t I₀`: LINEAR in the delay.
* `latch_vs_trace`: `T log(t/τ₀) < S τ²/(2 e I₀ τ₀)` and `√(t/τ₀) T log(t/τ₀) < S τ²/(e I₀ τ₀)`: once `t > τ₀` the
  trace's price over the latch's (in these units) exceeds `√(t/τ₀)/2`, which grows without bound.
* `as_built_prediction`: AS BUILT (bells at `T = 1/20`), in the model (SCOPE): the bound 64 back at `T = 1/40` is 32
  back's as built; as built 64 back's is twice 32 back's (a quarter of a training at 64 back is like an eighth at 32).
* Helpers: `mul_exp_neg_le_exp_neg_one` (`x e^{−x} ≤ e^{−1}`), `two_thirds_le_one_sub_exp_neg` (`1 − e^{−x} ≥ 2x/3` on
  `[0, 1/2]`), `total_info_le` (the trials' information, cleared).

SCOPE (what is NOT shown): linear Gaussian modes with independent noise, each writing and decaying at one rate `γ`
with variance `T/γ` (ReadInNoise's additive read-in): the 1/t ceiling, so the factor `D` in `B`, is that passive
medium's law. The organism's bells are not such modes. They are heavy (variance `T` at every rate: dynamics.py,
HeavyReadIn) and struck through a lit-gated channel that moves a bell a fixed fraction of the way to its slot's state
whatever its rate (SoftCeilingBank): a bell of rate `λ` keeps a strike `D` back at a signal-to-noise ratio near
`(deposit · e^{−λD})²/T`, not of the 1/t form. As built, depth costs through the reading (floored, pooled, normalized:
ThermalReading.strike_read_le, PooledReading, AdaptationHorizon, BankReadingHorizon) and heat through the variance, so
Part D is the model's prediction, not a consequence for the as-built bells; their mode decomposition is a receipt.
Part A's closed forms (second moment `μ² + s`, entropy `log(2πe s)/2`, relative entropy `μ²/(2s)`) are definitions,
and that a linear write moves the mean, not the variance, is the model. Cramér–Rao is a hypothesis: it bounds what any
unbiased reader can reach, not the organism's learning rule (real learners need more; `budget_tight` meets the
information, which only an ideal reader turns into the precision). Trials are independent: proactive interference from
earlier trials' contexts and crowding by other items' writes (BankReadingHorizon) are not modelled. The scalings are
exact for `B`, not for the organism's training. `N` counts independent modes (one per bell in an uncoupled bank).
Depth is the read delay in the model's time unit; Part D takes `D` back as `D` presentations (`D − 1` moves its ratios
by under 2%). The Arrhenius law is LatchWindow's receipt; a latch's write, erasure and coexistence window are not
costed, and a latch keeps a discrete state where a trace keeps a graded amplitude: `latch_vs_trace` compares a barrier
energy with a write power by their growth in the delay (its constants are a choice of units; log against linear).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.MemoryBudget

open Foundation.Meta
open Finset

/-! ## TraceInformation's model, restated (as OscillatorReach restates it), its 1/t ceiling reproved -/

/-- TraceInformation's `traceInfo`: the Fisher information about a cue coupled with strength `c` into one relaxation
mode of rate `γ`, held for `τ` and read `t` later at temperature `T`. -/
noncomputable def traceInfo (c γ τ t T : ℝ) : ℝ :=
  c ^ 2 * (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) / (γ * T)

/-- `x e^{−x} ≤ e^{−1}`. -/
theorem mul_exp_neg_le_exp_neg_one (x : ℝ) : x * Real.exp (-x) ≤ Real.exp (-1) := by
  have h := Real.add_one_le_exp (x - 1)
  calc x * Real.exp (-x) ≤ Real.exp (x - 1) * Real.exp (-x) :=
        mul_le_mul_of_nonneg_right (by linarith) (Real.exp_pos _).le
    _ = Real.exp (-1) := by rw [← Real.exp_add]; ring_nf

/-- **THE 1/t CEILING** (TraceInformation's, reproved). One mode of any rate carries at most `c² τ²/(2 e T t)`: the write
deposits at most `γτ` of the full response, and `γ e^{−2γt} ≤ 1/(2 e t)` (the maximum over `γ`, at `γ = 1/(2t)`). -/
theorem traceInfo_le_inv_delay {c γ τ t T : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) :
    traceInfo c γ τ t T ≤ c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
  have h0 : 0 ≤ 1 - Real.exp (-(γ * τ)) := by
    linarith [Real.exp_le_one_iff.2 (neg_nonpos.2 (by positivity : (0 : ℝ) ≤ γ * τ))]
  have hsq : (1 - Real.exp (-(γ * τ))) ^ 2 ≤ (γ * τ) ^ 2 :=
    pow_le_pow_left₀ h0 (by linarith [Real.add_one_le_exp (-(γ * τ))]) 2
  have key : γ * Real.exp (-(2 * γ * t)) * (2 * t) ≤ Real.exp (-1) := by
    have h := mul_exp_neg_le_exp_neg_one (2 * γ * t)
    calc γ * Real.exp (-(2 * γ * t)) * (2 * t) = 2 * γ * t * Real.exp (-(2 * γ * t)) := by ring
      _ ≤ Real.exp (-1) := h
  have hE : Real.exp (-1) * Real.exp 1 = 1 := by rw [← Real.exp_add]; norm_num
  unfold traceInfo
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  calc c ^ 2 * (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) * (2 * Real.exp 1 * T * t)
      ≤ c ^ 2 * (γ * τ) ^ 2 * Real.exp (-(2 * γ * t)) * (2 * Real.exp 1 * T * t) := by gcongr
    _ = c ^ 2 * τ ^ 2 * (γ * Real.exp (-(2 * γ * t)) * (2 * t)) * Real.exp 1 * T * γ := by ring
    _ ≤ c ^ 2 * τ ^ 2 * Real.exp (-1) * Real.exp 1 * T * γ := by gcongr
    _ = c ^ 2 * τ ^ 2 * (γ * T) := by linear_combination (c ^ 2 * τ ^ 2 * T * γ) * hE

/-- **NO HERMITIAN MEDIUM BEATS 1/t** (TraceInformation's). Summed over independent modes, whatever the spectrum, the
information is at most `(Σᵢ cᵢ²) τ²/(2 e T t)`: the write power sets the ceiling. -/
theorem modes_traceInfo_le {ι : Type*} (s : Finset ι) (c γ : ι → ℝ) {τ t T : ℝ} (hγ : ∀ i ∈ s, 0 < γ i)
    (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) :
    ∑ i ∈ s, traceInfo (c i) (γ i) τ t T ≤ (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
  calc ∑ i ∈ s, traceInfo (c i) (γ i) τ t T ≤ ∑ i ∈ s, c i ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) :=
        Finset.sum_le_sum fun i hi => traceInfo_le_inv_delay (hγ i hi) hτ ht hT
    _ = (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * T * t) := by rw [Finset.sum_mul, Finset.sum_div]

/-! ## Part A — memory is free energy (the Gaussian closed forms are definitions) -/

/-- The mean energy `γ (μ² + s)/2` of the mode (`E(x) = γx²/2`) in the Gaussian state of mean `μ`, variance `s`. -/
noncomputable def meanEnergy (γ μ s : ℝ) : ℝ := γ * (μ ^ 2 + s) / 2

/-- The entropy `log(2πe s)/2` of a Gaussian state of variance `s` (free of the mean). -/
noncomputable def gaussEntropy (s : ℝ) : ℝ := Real.log (2 * Real.pi * Real.exp 1 * s) / 2

/-- The free energy `F = ⟨E⟩ − T S` of the Gaussian state of mean `μ`, variance `s`, at temperature `T`. -/
noncomputable def freeEnergy (γ T μ s : ℝ) : ℝ := meanEnergy γ μ s - T * gaussEntropy s

/-- The relative entropy `μ²/(2s)` of the Gaussian of mean `μ` from the one of mean 0, both of variance `s`. -/
noncomputable def gaussKL (μ s : ℝ) : ℝ := μ ^ 2 / (2 * s)

/-- The trace's mean at the read: a cue `u` coupled with `c` for `τ` into the mode of rate `γ`, read `t` later. -/
noncomputable def traceMean (u c γ τ t : ℝ) : ℝ := u * c * (1 - Real.exp (-(γ * τ))) * Real.exp (-(γ * t)) / γ

/-- The written trace's excess free energy `ΔF` over equilibrium at the read, both at the Gibbs variance `T/γ`. -/
noncomputable def traceFree (u c γ τ t T : ℝ) : ℝ :=
  freeEnergy γ T (traceMean u c γ τ t) (T / γ) - freeEnergy γ T 0 (T / γ)

/-- **THE EXCESS FREE ENERGY.** At equal variance (equal entropy) the mean `μ` costs `γ μ²/2` over the mean 0. -/
theorem free_energy_excess (γ T μ s : ℝ) : freeEnergy γ T μ s - freeEnergy γ T 0 s = γ * μ ^ 2 / 2 := by
  unfold freeEnergy meanEnergy; ring

/-- **A NAT OF TRACE COSTS T OF FREE ENERGY.** At the Gibbs variance `T/γ`, `ΔF = T D`, `D` the relative entropy. -/
theorem free_energy_eq_T_mul_kl {γ T : ℝ} (hγ : 0 < γ) (hT : 0 < T) (μ : ℝ) :
    freeEnergy γ T μ (T / γ) - freeEnergy γ T 0 (T / γ) = T * gaussKL μ (T / γ) := by
  rw [free_energy_excess]; unfold gaussKL; field_simp

/-- **THE TRACE'S RELATIVE ENTROPY IS HALF ITS INFORMATION** times the cue's power: `D = u² traceInfo/2`. -/
theorem kl_eq_half_info {γ T : ℝ} (hγ : 0 < γ) (hT : 0 < T) (u c τ t : ℝ) :
    gaussKL (traceMean u c γ τ t) (T / γ) = u ^ 2 * traceInfo c γ τ t T / 2 := by
  have he : Real.exp (-(2 * γ * t)) = Real.exp (-(γ * t)) ^ 2 := by rw [sq, ← Real.exp_add]; congr 1; ring
  unfold gaussKL traceMean traceInfo
  rw [he]
  field_simp

/-- `ΔF = T u² traceInfo/2`. -/
theorem traceFree_eq {γ T : ℝ} (hγ : 0 < γ) (hT : 0 < T) (u c τ t : ℝ) :
    traceFree u c γ τ t T = T * u ^ 2 * traceInfo c γ τ t T / 2 := by
  unfold traceFree; rw [free_energy_eq_T_mul_kl hγ hT, kl_eq_half_info hγ hT]; ring

/-- **THE INFORMATION IS THE FREE ENERGY IN THERMAL UNITS.** For `u ≠ 0`, `traceInfo = 2ΔF/(T u²)`: at equal free
energy, more heat is less information. -/
theorem info_eq_free_energy {γ T u : ℝ} (hγ : 0 < γ) (hT : 0 < T) (hu : u ≠ 0) (c τ t : ℝ) :
    traceInfo c γ τ t T = 2 * traceFree u c γ τ t T / (T * u ^ 2) := by
  rw [traceFree_eq hγ hT]; field_simp

/-! ## Part B — the training budget -/

/-- **INFORMATION ADDS OVER TRIALS.** Independent trials carrying at most `I₀` each carry at most `n I₀` together. -/
theorem trials_info_le {κ : Type*} (R : Finset κ) (I : κ → ℝ) {I₀ : ℝ} (hI : ∀ j ∈ R, I j ≤ I₀) :
    ∑ j ∈ R, I j ≤ R.card * I₀ := by
  have h := Finset.sum_le_sum hI
  rwa [Finset.sum_const, nsmul_eq_mul] at h

/-- **THE TRIALS A DECISION NEEDS.** A decision that needs precision `P` (by Cramér–Rao, total Fisher information at
least `P`) from trials of at most `I₀ > 0` each needs at least `P/I₀` trials. -/
theorem trials_ge {κ : Type*} (R : Finset κ) (I : κ → ℝ) {I₀ P : ℝ} (hI₀ : 0 < I₀) (hI : ∀ j ∈ R, I j ≤ I₀)
    (hP : P ≤ ∑ j ∈ R, I j) : P / I₀ ≤ R.card := by
  rw [div_le_iff₀ hI₀]; exact hP.trans (trials_info_le R I hI)

/-- The budget bound `B(T, D, S) = 2 e T D P/(S τ²)` (precision `P`, write length `τ`). -/
noncomputable def budget (T D S P τ : ℝ) : ℝ := 2 * Real.exp 1 * T * D * P / (S * τ ^ 2)

/-- The trials' total information read `D` back, times `2 e T D`, is at most `n S τ²`, whatever the spectra. -/
theorem total_info_le {κ ι : Type*} (R : Finset κ) (s : Finset ι) (c : ι → ℝ) (γ : κ → ι → ℝ) {τ D T : ℝ}
    (hγ : ∀ j ∈ R, ∀ i ∈ s, 0 < γ j i) (hτ : 0 ≤ τ) (hD : 0 < D) (hT : 0 < T) :
    (∑ j ∈ R, ∑ i ∈ s, traceInfo (c i) (γ j i) τ D T) * (2 * Real.exp 1 * T * D)
      ≤ R.card * ((∑ i ∈ s, c i ^ 2) * τ ^ 2) := by
  have h := trials_info_le R (fun j => ∑ i ∈ s, traceInfo (c i) (γ j i) τ D T)
    fun j hj => modes_traceInfo_le s c (γ j) (hγ j hj) hτ hD hT
  rwa [mul_div_assoc', le_div_iff₀ (by positivity)] at h

/-- **THE BUDGET LAW.** Trials that read a cue `D` back through a medium of write power `S = Σᵢ cᵢ²`, written for `τ`
(any spectrum on any trial), reach total information `P` only if they number at least `B(T, D, S) = 2 e T D P/(S τ²)`. -/
theorem budget_ge {κ ι : Type*} (R : Finset κ) (s : Finset ι) (c : ι → ℝ) (γ : κ → ι → ℝ) {τ D T P : ℝ}
    (hγ : ∀ j ∈ R, ∀ i ∈ s, 0 < γ j i) (hτ : 0 ≤ τ) (hD : 0 < D) (hT : 0 < T)
    (hP : P ≤ ∑ j ∈ R, ∑ i ∈ s, traceInfo (c i) (γ j i) τ D T) :
    budget T D (∑ i ∈ s, c i ^ 2) P τ ≤ R.card := by
  have h := total_info_le R s c γ hγ hτ hD hT
  have hP' := mul_le_mul_of_nonneg_right hP (by positivity : (0 : ℝ) ≤ 2 * Real.exp 1 * T * D)
  unfold budget
  exact div_le_of_le_mul₀ (by positivity) (Nat.cast_nonneg _) (by linarith)

/-- Twice the depth, twice the bound. -/
theorem budget_double_depth (T D S P τ : ℝ) : budget T (2 * D) S P τ = 2 * budget T D S P τ := by unfold budget; ring

/-- Half the heat, half the bound. -/
theorem budget_half_heat (T D S P τ : ℝ) : budget (T / 2) D S P τ = budget T D S P τ / 2 := by unfold budget; ring

/-- `k` times the write power, `1/k` of the bound. -/
theorem budget_power (T D S P τ k : ℝ) : budget T D (k * S) P τ = budget T D S P τ / k := by unfold budget; ring

/-- Twice the write length, a quarter of the bound (`budget_tight` attains it within 9/4 for writes up to `D`). -/
theorem budget_write_length (T D S P τ : ℝ) : budget T D S P (2 * τ) = budget T D S P τ / 4 := by unfold budget; ring

/-- **HEAT BUYS DEPTH.** Half the heat reads twice as far back at the same bound. -/
theorem heat_depth_trade (T D S P τ : ℝ) : budget (T / 2) (2 * D) S P τ = budget T D S P τ := by unfold budget; ring

/-- **THE FOUR LEVERS.** With `N` modes (oscillators), each of write strength at most `c₀`, the trials number at least
`2 e T D P/(N c₀² τ²)`: the heat, the depth, the oscillators and the strike strength (and the write length) set it. -/
theorem budget_count {κ ι : Type*} (R : Finset κ) (s : Finset ι) (c : ι → ℝ) (γ : κ → ι → ℝ) {c₀ τ D T P : ℝ}
    (hγ : ∀ j ∈ R, ∀ i ∈ s, 0 < γ j i) (hc : ∀ i ∈ s, c i ^ 2 ≤ c₀ ^ 2) (hτ : 0 ≤ τ) (hD : 0 < D) (hT : 0 < T)
    (hP : P ≤ ∑ j ∈ R, ∑ i ∈ s, traceInfo (c i) (γ j i) τ D T) :
    budget T D (s.card * c₀ ^ 2) P τ ≤ R.card := by
  have h := total_info_le R s c γ hγ hτ hD hT
  have hP' := mul_le_mul_of_nonneg_right hP (by positivity : (0 : ℝ) ≤ 2 * Real.exp 1 * T * D)
  have hsq : ∑ i ∈ s, c i ^ 2 ≤ s.card * c₀ ^ 2 := trials_info_le s _ hc
  have hS := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hsq (sq_nonneg τ)) (Nat.cast_nonneg R.card)
  unfold budget
  exact div_le_of_le_mul₀ (by positivity) (Nat.cast_nonneg _) (by linarith)

/-- **THE BUDGET IS A FREE-ENERGY ACCOUNT.** At the read `D` back a trial's trace of a cue `u` holds, over the
independent modes, the excess free energy `T u² I/2` (`I` its information), and at most `u² S τ²/(4 e D)`: whatever the
heat, falling with the depth. (Summed over trials, information `P` is `T u² P/2` of it; `B` is the ratio.) -/
theorem free_energy_budget {ι : Type*} (s : Finset ι) (c γ : ι → ℝ) {u τ D T : ℝ} (hγ : ∀ i ∈ s, 0 < γ i)
    (hτ : 0 ≤ τ) (hD : 0 < D) (hT : 0 < T) :
    ∑ i ∈ s, traceFree u (c i) (γ i) τ D T = T * u ^ 2 * (∑ i ∈ s, traceInfo (c i) (γ i) τ D T) / 2 ∧
      ∑ i ∈ s, traceFree u (c i) (γ i) τ D T ≤ u ^ 2 * (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (4 * Real.exp 1 * D) := by
  have hsum : ∑ i ∈ s, traceFree u (c i) (γ i) τ D T = T * u ^ 2 * (∑ i ∈ s, traceInfo (c i) (γ i) τ D T) / 2 := by
    rw [Finset.sum_congr rfl fun i hi => traceFree_eq (hγ i hi) hT u (c i) τ D, ← Finset.sum_div, ← Finset.mul_sum]
  refine ⟨hsum, ?_⟩
  rw [hsum]
  have h := mul_le_mul_of_nonneg_left (modes_traceInfo_le s c γ hγ hτ hD hT) (by positivity : (0 : ℝ) ≤ T * u ^ 2)
  calc T * u ^ 2 * (∑ i ∈ s, traceInfo (c i) (γ i) τ D T) / 2
      ≤ T * u ^ 2 * ((∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * T * D)) / 2 := by linarith
    _ = u ^ 2 * (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (4 * Real.exp 1 * D) := by field_simp; ring

/-- `1 − e^{−x} ≥ 2x/3` for `0 ≤ x ≤ 1/2` (from `e^x ≥ 1 + x`). -/
theorem two_thirds_le_one_sub_exp_neg {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x ≤ 1 / 2) : 2 * x / 3 ≤ 1 - Real.exp (-x) := by
  have hE := mul_le_mul_of_nonneg_left (Real.add_one_le_exp x) (Real.exp_pos (-x)).le
  rw [← Real.exp_add, neg_add_cancel, Real.exp_zero] at hE
  nlinarith [mul_nonneg hx0 (by linarith : (0 : ℝ) ≤ 1 / 2 - x), Real.exp_pos (-x)]

/-- **THE BOUND IS TIGHT WITHIN 9/4, IN INFORMATION.** Modes at the rate `1/(2D)`, written for `τ ≤ D`, give `n` trials
the total information `P` once `n ≥ 9B/4` (each mode carries at least `4/9` of its 1/t ceiling): the best medium needs
between `B` and `9B/4` trials, so for an ideal reader the levers move the cost itself; a real learner needs more. -/
theorem budget_tight {ι : Type*} (s : Finset ι) (c : ι → ℝ) {τ D T P : ℝ} (n : ℕ) (hτ : 0 < τ) (hτD : τ ≤ D)
    (hT : 0 < T) (hS : 0 < ∑ i ∈ s, c i ^ 2) (hn : 9 / 4 * budget T D (∑ i ∈ s, c i ^ 2) P τ ≤ n) :
    P ≤ n * ∑ i ∈ s, traceInfo (c i) (1 / (2 * D)) τ D T := by
  have hD : 0 < D := hτ.trans_le hτD
  have hx1 : 1 / (2 * D) * τ ≤ 1 / 2 := by
    rw [div_mul_eq_mul_div, one_mul, div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
  have hlow := two_thirds_le_one_sub_exp_neg (by positivity) hx1
  have h2D : 2 * (1 / (2 * D)) * D = 1 := by field_simp
  have hsum : 2 * (∑ i ∈ s, c i ^ 2) * τ ^ 2 * Real.exp (-1) / (9 * D * T)
      ≤ ∑ i ∈ s, traceInfo (c i) (1 / (2 * D)) τ D T := by
    rw [Finset.mul_sum, Finset.sum_mul, Finset.sum_mul, Finset.sum_div]
    refine Finset.sum_le_sum fun i _ => ?_
    unfold traceInfo
    rw [h2D, div_le_div_iff₀ (by positivity) (by positivity)]
    calc 2 * c i ^ 2 * τ ^ 2 * Real.exp (-1) * (1 / (2 * D) * T)
        = c i ^ 2 * (2 * (1 / (2 * D) * τ) / 3) ^ 2 * Real.exp (-1) * (9 * D * T) := by field_simp; ring
      _ ≤ c i ^ 2 * (1 - Real.exp (-(1 / (2 * D) * τ))) ^ 2 * Real.exp (-1) * (9 * D * T) := by gcongr
  have key : 9 / 4 * budget T D (∑ i ∈ s, c i ^ 2) P τ *
      (2 * (∑ i ∈ s, c i ^ 2) * τ ^ 2 * Real.exp (-1) / (9 * D * T)) = P := by
    unfold budget; rw [Real.exp_neg]; field_simp; ring
  calc P = _ := key.symm
    _ ≤ n * (2 * (∑ i ∈ s, c i ^ 2) * τ ^ 2 * Real.exp (-1) / (9 * D * T)) :=
        mul_le_mul_of_nonneg_right hn (by positivity)
    _ ≤ n * ∑ i ∈ s, traceInfo (c i) (1 / (2 * D)) τ D T := mul_le_mul_of_nonneg_left hsum (Nat.cast_nonneg n)

/-! ## Part C — the latch's price -/

/-- The Arrhenius holding time `τ₀ e^{kΔV₁/T}` of a latch of depth `k` (barrier `kΔV₁`, attempt time `τ₀`) at
temperature `T`: LatchWindow's `arrheniusLifetime`, the escape law a receipt. -/
noncomputable def holdTime (τ₀ ΔV₁ T k : ℝ) : ℝ := τ₀ * Real.exp (k * ΔV₁ / T)

/-- **THE LATCH'S PRICE IS LOGARITHMIC.** A latch's Arrhenius lifetime reaches `t` exactly when its barrier is
`kΔV₁ ≥ T log(t/τ₀)` (nonnegative once `t ≥ τ₀`): holding for `t` needs that barrier, and that barrier suffices. -/
theorem latch_barrier_ge {τ₀ ΔV₁ T k t : ℝ} (hτ₀ : 0 < τ₀) (hT : 0 < T) (ht : 0 < t) :
    t ≤ holdTime τ₀ ΔV₁ T k ↔ T * Real.log (t / τ₀) ≤ k * ΔV₁ := by
  unfold holdTime
  rw [← div_le_iff₀' hτ₀, ← Real.log_le_iff_le_exp (div_pos ht hτ₀), le_div_iff₀ hT]
  constructor <;> intro h <;> linarith

/-- **THE TRACE'S PRICE IS LINEAR.** Keeping information `I₀` at delay `t` needs write power `S τ² ≥ 2 e T t I₀`. -/
theorem trace_power_ge {ι : Type*} (s : Finset ι) (c γ : ι → ℝ) {τ t T I₀ : ℝ} (hγ : ∀ i ∈ s, 0 < γ i) (hτ : 0 ≤ τ)
    (ht : 0 < t) (hT : 0 < T) (hread : I₀ ≤ ∑ i ∈ s, traceInfo (c i) (γ i) τ t T) :
    2 * Real.exp 1 * T * t * I₀ ≤ (∑ i ∈ s, c i ^ 2) * τ ^ 2 := by
  have h := hread.trans (modes_traceInfo_le s c γ hγ hτ ht hT)
  rw [le_div_iff₀ (by positivity)] at h
  linarith

/-- **THE LATCH'S PRICE GROWS SLOWER.** Against any medium that keeps `I₀ > 0` at delay `t`, the least barrier
`T log(t/τ₀)` that holds a latch for `t` is below the trace's write power in the unit `2 e I₀ τ₀` and, times `√(t/τ₀)`,
below it in the unit `e I₀ τ₀`: past `τ₀` the ratio exceeds `√(t/τ₀)/2` (the units are a choice, the growth not). -/
theorem latch_vs_trace {ι : Type*} (s : Finset ι) (c γ : ι → ℝ) {τ₀ τ t T I₀ : ℝ} (hγ : ∀ i ∈ s, 0 < γ i)
    (hτ : 0 ≤ τ) (hτ₀ : 0 < τ₀) (ht : 0 < t) (hT : 0 < T) (hI₀ : 0 < I₀)
    (hread : I₀ ≤ ∑ i ∈ s, traceInfo (c i) (γ i) τ t T) :
    T * Real.log (t / τ₀) < (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * I₀ * τ₀) ∧
      Real.sqrt (t / τ₀) * (T * Real.log (t / τ₀)) < (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (Real.exp 1 * I₀ * τ₀) := by
  have hW := trace_power_ge s c γ hγ hτ ht hT hread
  obtain ⟨x, hx, rfl⟩ : ∃ x, 0 < x ∧ t = x * τ₀ := ⟨t / τ₀, div_pos ht hτ₀, (div_mul_cancel₀ t hτ₀.ne').symm⟩
  have hs : 0 < Real.sqrt x := Real.sqrt_pos.2 hx
  have hlog2 : Real.log x < 2 * Real.sqrt x := by
    have h := Real.log_le_sub_one_of_pos hs
    rw [Real.log_sqrt hx.le] at h
    linarith
  rw [mul_div_cancel_right₀ x hτ₀.ne']
  constructor
  · rw [lt_div_iff₀ (by positivity)]
    linarith [mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left (show Real.log x < x by
      linarith [Real.log_le_sub_one_of_pos hx]) hT) (show 0 < 2 * Real.exp 1 * I₀ * τ₀ by positivity)]
  · rw [lt_div_iff₀ (by positivity)]
    have h1 := mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left hlog2 hT) hs)
      (show 0 < Real.exp 1 * I₀ * τ₀ by positivity)
    rw [show Real.sqrt x * (T * (2 * Real.sqrt x)) * (Real.exp 1 * I₀ * τ₀)
      = 2 * Real.exp 1 * T * (Real.sqrt x * Real.sqrt x * τ₀) * I₀ by ring, Real.mul_self_sqrt hx.le] at h1
    linarith

/-! ## Part D — as built, and the prediction -/

/-- **AS BUILT, AND THE PREDICTION.** Bells at `T = 1/20`, depth in presentations of any length `p` (any `S`, `P`, `τ`):
the bound 64 back at half the heat (`T = 1/40`) is the bound 32 back as built; as built the bound 64 back is twice 32
back's, so a quarter of a training `n` at 64 back stands to its bound as an eighth stands to 32 back's. This is the
model's bound; the as-built bells are heavy and gate-struck (SCOPE), so the organism's training is the experiment. -/
theorem as_built_prediction (p S P τ n : ℝ) :
    budget (1 / 40) (64 * p) S P τ = budget (1 / 20) (32 * p) S P τ ∧
      budget (1 / 20) (64 * p) S P τ = 2 * budget (1 / 20) (32 * p) S P τ ∧
      n / 4 / budget (1 / 20) (64 * p) S P τ = n / 8 / budget (1 / 20) (32 * p) S P τ := by
  have h2 : budget (1 / 20) (64 * p) S P τ = 2 * budget (1 / 20) (32 * p) S P τ := by unfold budget; ring
  refine ⟨by unfold budget; ring, h2, ?_⟩
  rw [h2]
  ring

/-! ## Bounded theorem-graph surface -/

def node_info_eq_free_energy : NodeMeta :=
  { decl := ``info_eq_free_energy, rung := 0, kind := .proven, root := .mathematics,
    title := "MEMORY IS FREE ENERGY: a linear mode's Fisher information about a cue u is 2 dF/(T u^2), dF = T D the trace's excess free energy over equilibrium (a nat of trace costs T)",
    paper := "MemoryBudget.lean; TraceInformation, OscillatorReach, LatchWindow; DESIGN 11.190",
    imports := ["Gaussian closed forms of the mode's mean energy, entropy and relative entropy (definitions)",
      "the written state Gaussian at the Gibbs variance T/gamma, the linear write moving only the mean (model)"] }

def node_budget_count : NodeMeta :=
  { decl := ``budget_count, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BUDGET LAW IN ITS LEVERS: trials reading a cue D back through N passive linear modes of strength at most c0 reach Fisher information P only if they number at least 2 e T D P/(N c0^2 tau^2), whatever the spectrum",
    paper := "MemoryBudget.lean; TraceInformation, OscillatorReach, LatchWindow; DESIGN 11.190",
    imports := ["Cramer-Rao: precision P needs total Fisher information >= P (hypothesis)",
      "independent trials and Hermitian modes, so Fisher information adds (receipt)"] }

def node_budget_tight : NodeMeta :=
  { decl := ``budget_tight, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BUDGET LAW IS TIGHT WITHIN 9/4: modes at rate 1/(2D), written for tau <= D, reach Fisher information P in every n >= (9/4) 2 e T D P/(S tau^2) trials",
    paper := "MemoryBudget.lean; TraceInformation, OscillatorReach, LatchWindow; DESIGN 11.190" }

def node_latch_vs_trace : NodeMeta :=
  { decl := ``latch_vs_trace, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LATCH'S PRICE GROWS SLOWER: an Arrhenius latch holds for t at barrier T log(t/tau0), below a passive trace's write power S tau^2 >= 2 e T t I0 in the unit 2 e I0 tau0, their ratio above sqrt(t/tau0)/2 once t > tau0",
    paper := "MemoryBudget.lean; TraceInformation, OscillatorReach, LatchWindow; DESIGN 11.190",
    imports := ["Arrhenius/Kramers escape law for the latch lifetime (receipt, LatchWindow)",
      "independent passive linear modes of variance T/gamma for the trace (TraceInformation's model)"] }

def node_as_built_prediction : NodeMeta :=
  { decl := ``as_built_prediction, rung := 0, kind := .proven, root := .mathematics,
    title := "As built (bells at T = 1/20) the budget bound 64 back at T = 1/40 equals 32 back's at T = 1/20, and 64 back's at T = 1/20 is twice 32 back's (the passive model's prediction, to be tested)",
    paper := "MemoryBudget.lean; TraceInformation, OscillatorReach, LatchWindow; DESIGN 11.190",
    imports := ["the bells' temperature TEMP = 0.05 (body.py; substrate.bank_temperature as built)",
      "the passive linear mode as the bells' model (correspondence NOT met: the as-built bells are heavy and gate-struck)"] }

end Foundation.Rung0.MemoryBudget
