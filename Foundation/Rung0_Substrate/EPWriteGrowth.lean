/-
Rung 0 (substrate) — THE ORGANISM'S EP WRITE IS A FINITE-TIME RESPONSE: ITS SIZE IS SET BY HOW FAR THE OUTPUTS MOVE
DURING THE NUDGED SETTLE, NOT BY THE EQUILIBRIUM SUSCEPTIBILITY.

`FiniteTempEP` proves the EP identity for Gibbs averages; `LangevinEstimatorRefinement` keeps the gap between a
post-burn-in Langevin mean and the Gibbs mean as a receipt. This file computes that gap for the write the nursery
learner actually makes on a register's output bonds (write__TwoSystemEP: two nudged settles of 856 steps at dt 0.01
from the free state, burn-in 600, 64 samples every 4 steps, nudge ±ν/16 on each output, temperature T = 0.05), and
finds it is not small: it sets the write.

THE MODEL. An output unit is a Stuart–Landau unit of amplitude a (≈ 1); a register's hidden units are locked to the cue
(cue drive ≈ 14 against an output back-reaction ≈ 1) at amplitude a_h (≈ 1.85, measured). With the register's output
bonds at zero the output phases start uniform, and under a constant pull F along the code the mean phasor obeys the
linear relaxation
    m'(t) = c − λ m(t),   c = F / (2a),   λ = T / a²      (rotational diffusion),
so m(t) = (c/λ)(1 − e^{−λt}) (`relax`). The symmetric EP contrast of one output bond is a_h a (m₊ − m₋)/(2ν) with
m± = ±relax, and the along-code output current (act = |c_aᴴ v|/4 over the register's two hidden units) grows by
4√2 η times the bond's growth.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `relax_zero`, `relax_hasDerivAt`: `relax` solves the relaxation from a uniform start.
* `relax_eq_eq_sub_gap`: the post-burn-in mean falls short of the equilibrium value c/λ by exactly (c/λ)e^{−λt}.
* `relax_le_drift`, `relax_le_eq`, `relax_nonneg`: relax ≤ c·t (the drift over the settle, free of T), relax ≤ c/λ,
  and relax ≥ 0 for t ≥ 0.
* `firstWrite_eq`: the first write's step in the output current, (√2/8) η a_h (1 − e^{−λt})/λ.
* `firstWrite_le_drift`: at most (√2/8) η a_h t — independent of the temperature and of ν.
* `firstWrite_le_equilibrium`, `firstWrite_lt_equilibrium`: below the equilibrium-susceptibility value
  (√2/8) η a_h/λ, strictly for t > 0; `firstWrite_equilibrium_ratio`: the ratio is exactly 1 − e^{−λt}.
* Cues sharing a register (the nudge targets absolute code phases, the read is global-phase invariant, and each cue
  drives the hidden units at its own phase): `twoCue_normSq` (|n₁ + n₂e^{iΔ}|² = n₁² + n₂² + 2n₁n₂ cos Δ),
  `twoCue_le_coherent` (sharing never beats the coherent sum), `extraWrite_lowers_iff` (one more write for cue A lowers
  cue B's drive iff 2n_A + 1 + 2n_B cos Δ < 0), `newcomer_lowers_owner` (a newcomer's first write on a 5-write register
  weakens its owner iff cos Δ < −1/10).
* The register-referenced nudge (d182b): `regref_increment` (with the target entered as a coupling from the register's
  first hidden unit, each unit's bond increment is code · e^{−iδ}, free of the cue's drive phase), against
  `absolute_increment_turns` (the absolute nudge's increment turns with the cue's phase); `crm_keeps_proportional` (why
  δ is fixed: key carving keeps a register's two key rows proportional, so each register carries one key).

RECEIPTS (d181, v15/DESIGN.md section 8.9). At η = 0.05, a_h = 1.85, T = 0.05 and the sampling window t ∈ [6, 8.56]
(mean e^{−λt} 0.694): (√2/8) η a_h · 0.306/0.05 = 0.100; measured first writes from cleared outputs on 8 registers of two
captured states 0.093–0.131 (mean 0.104; d175 live: 0.108). The equilibrium value is 0.327. A reduced simulation of one
output unit with the exact dynamics and schedule reproduces the whole measured curve (0.115 / 0.215 / 0.285 / 0.336 /
0.377 … 0.554 after 1–5 … 12 writes against measured 0.104 / 0.192 / 0.255 / 0.320 / 0.359 … 0.556): the writes slow
but do NOT saturate; 0.380 (PhysicalCommit's Psat) is the level after the five writes of a commit streak.

SCOPE: the relaxation model is the linear (small-pull, uniform-start) regime of one output unit; the later writes (the
outputs already aligned in the free state, stronger restoring pull) are covered by the reduced simulation, not by a
theorem here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.EPWriteGrowth

open Foundation.Meta

/-- **THE RELAXATION FROM A UNIFORM START.** The mean output phasor along a constant pull: `c = F/(2a)`,
`λ = T/a²`. -/
noncomputable def relax (c lam t : ℝ) : ℝ := c / lam * (1 - Real.exp (-(lam * t)))

theorem relax_zero (c lam : ℝ) : relax c lam 0 = 0 := by
  simp [relax]

/-- `relax` solves `m' = c − λ m`. -/
theorem relax_hasDerivAt (c lam t : ℝ) (hlam : lam ≠ 0) :
    HasDerivAt (relax c lam) (c - lam * relax c lam t) t := by
  have h0 : HasDerivAt (fun s => lam * s) lam t := by
    have := (hasDerivAt_id' t).const_mul lam
    rwa [mul_one] at this
  have h1 : HasDerivAt (fun s => -(lam * s)) (-lam) t := h0.neg
  have h2 : HasDerivAt (fun s => Real.exp (-(lam * s))) (Real.exp (-(lam * t)) * (-lam)) t :=
    (Real.hasDerivAt_exp _).comp t h1
  have h3 : HasDerivAt (fun s => c / lam * (1 - Real.exp (-(lam * s))))
      (c / lam * (0 - Real.exp (-(lam * t)) * (-lam))) t :=
    ((hasDerivAt_const t (1 : ℝ)).sub h2).const_mul (c / lam)
  have : c / lam * (0 - Real.exp (-(lam * t)) * (-lam)) = c - lam * relax c lam t := by
    unfold relax
    field_simp
    ring
  rw [this] at h3
  exact h3

/-- **THE BURN-IN GAP.** The post-burn-in mean is the equilibrium value `c/λ` minus `(c/λ)e^{−λt}`. -/
theorem relax_eq_eq_sub_gap (c lam t : ℝ) : relax c lam t = c / lam - c / lam * Real.exp (-(lam * t)) := by
  unfold relax
  ring

theorem relax_nonneg {c lam t : ℝ} (hc : 0 ≤ c) (hlam : 0 < lam) (ht : 0 ≤ t) : 0 ≤ relax c lam t := by
  unfold relax
  have : Real.exp (-(lam * t)) ≤ 1 := Real.exp_le_one_iff.mpr (by nlinarith)
  exact mul_nonneg (div_nonneg hc hlam.le) (by linarith)

/-- **BOUNDED BY THE DRIFT OVER THE SETTLE.** `relax c λ t ≤ c t`, whatever the temperature. -/
theorem relax_le_drift {c lam t : ℝ} (hc : 0 ≤ c) (hlam : 0 < lam) : relax c lam t ≤ c * t := by
  unfold relax
  have hx : 1 - Real.exp (-(lam * t)) ≤ lam * t := by
    have := Real.add_one_le_exp (-(lam * t))
    linarith
  calc c / lam * (1 - Real.exp (-(lam * t))) ≤ c / lam * (lam * t) :=
        mul_le_mul_of_nonneg_left hx (div_nonneg hc hlam.le)
    _ = c * t := by field_simp

/-- **BOUNDED BY THE EQUILIBRIUM VALUE.** -/
theorem relax_le_eq {c lam t : ℝ} (hc : 0 ≤ c) (hlam : 0 < lam) : relax c lam t ≤ c / lam := by
  rw [relax_eq_eq_sub_gap]
  have : 0 ≤ c / lam * Real.exp (-(lam * t)) := mul_nonneg (div_nonneg hc hlam.le) (Real.exp_pos _).le
  linarith

/-- **THE FIRST WRITE'S STEP IN THE OUTPUT CURRENT.** Two hidden units at amplitude `a_h`, outputs at amplitude `a`,
nudge `±ν/16` (pull `c = ν/(32a)`), step `4√2 η · a_h a (m₊ − m₋)/(2ν)` with `m± = ±relax`. -/
noncomputable def firstWrite (eta a_h a nu lam t : ℝ) : ℝ :=
  4 * Real.sqrt 2 * eta * (a_h * a * (relax (nu / (32 * a)) lam t - (-relax (nu / (32 * a)) lam t)) / (2 * nu))

theorem firstWrite_eq {eta a_h a nu lam t : ℝ} (ha : a ≠ 0) (hnu : nu ≠ 0) (hlam : lam ≠ 0) :
    firstWrite eta a_h a nu lam t = Real.sqrt 2 / 8 * eta * a_h * ((1 - Real.exp (-(lam * t))) / lam) := by
  unfold firstWrite relax
  field_simp
  ring

/-- **THE FIRST WRITE IS BOUNDED BY THE DRIFT, FREE OF T AND ν.** -/
theorem firstWrite_le_drift {eta a_h a nu lam t : ℝ} (heta : 0 ≤ eta) (hah : 0 ≤ a_h) (ha : 0 < a) (hnu : 0 < nu)
    (hlam : 0 < lam) : firstWrite eta a_h a nu lam t ≤ Real.sqrt 2 / 8 * eta * a_h * t := by
  rw [firstWrite_eq ha.ne' hnu.ne' hlam.ne']
  have hk : 0 ≤ Real.sqrt 2 / 8 * eta * a_h := by positivity
  have hx : (1 - Real.exp (-(lam * t))) / lam ≤ t := by
    rw [div_le_iff₀ hlam]
    have := Real.add_one_le_exp (-(lam * t))
    nlinarith
  calc Real.sqrt 2 / 8 * eta * a_h * ((1 - Real.exp (-(lam * t))) / lam)
      ≤ Real.sqrt 2 / 8 * eta * a_h * t := mul_le_mul_of_nonneg_left hx hk

/-- **THE FIRST WRITE IS BELOW THE EQUILIBRIUM-SUSCEPTIBILITY VALUE** `(√2/8) η a_h / λ`. -/
theorem firstWrite_le_equilibrium {eta a_h a nu lam t : ℝ} (heta : 0 ≤ eta) (hah : 0 ≤ a_h) (ha : 0 < a)
    (hnu : 0 < nu) (hlam : 0 < lam) : firstWrite eta a_h a nu lam t ≤ Real.sqrt 2 / 8 * eta * a_h / lam := by
  rw [firstWrite_eq ha.ne' hnu.ne' hlam.ne']
  have hk : 0 ≤ Real.sqrt 2 / 8 * eta * a_h := by positivity
  have hx : (1 - Real.exp (-(lam * t))) / lam ≤ 1 / lam := by
    apply div_le_div_of_nonneg_right _ hlam.le
    linarith [Real.exp_pos (-(lam * t))]
  calc Real.sqrt 2 / 8 * eta * a_h * ((1 - Real.exp (-(lam * t))) / lam)
      ≤ Real.sqrt 2 / 8 * eta * a_h * (1 / lam) := mul_le_mul_of_nonneg_left hx hk
    _ = Real.sqrt 2 / 8 * eta * a_h / lam := by ring

/-- Strictly below it whenever the register writes at all (`η a_h > 0`). -/
theorem firstWrite_lt_equilibrium {eta a_h a nu lam t : ℝ} (heta : 0 < eta) (hah : 0 < a_h) (ha : 0 < a)
    (hnu : 0 < nu) (hlam : 0 < lam) : firstWrite eta a_h a nu lam t < Real.sqrt 2 / 8 * eta * a_h / lam := by
  rw [firstWrite_eq ha.ne' hnu.ne' hlam.ne']
  have hk : 0 < Real.sqrt 2 / 8 * eta * a_h := by positivity
  have hx : (1 - Real.exp (-(lam * t))) / lam < 1 / lam := by
    apply div_lt_div_of_pos_right _ hlam
    linarith [Real.exp_pos (-(lam * t))]
  calc Real.sqrt 2 / 8 * eta * a_h * ((1 - Real.exp (-(lam * t))) / lam)
      < Real.sqrt 2 / 8 * eta * a_h * (1 / lam) := mul_lt_mul_of_pos_left hx hk
    _ = Real.sqrt 2 / 8 * eta * a_h / lam := by ring

/-- **THE RATIO TO EQUILIBRIUM IS `1 − e^{−λt}`.** At T = 0.05 and the organism's sampling window (mean e^{−λt}
0.694) the first write is 0.306 of the equilibrium-susceptibility value. -/
theorem firstWrite_equilibrium_ratio {eta a_h a nu lam t : ℝ} (heta : 0 < eta) (hah : 0 < a_h) (ha : 0 < a)
    (hnu : 0 < nu) (hlam : 0 < lam) :
    firstWrite eta a_h a nu lam t / (Real.sqrt 2 / 8 * eta * a_h / lam) = 1 - Real.exp (-(lam * t)) := by
  rw [firstWrite_eq ha.ne' hnu.ne' hlam.ne']
  have hk : 0 < Real.sqrt 2 / 8 * eta * a_h := by positivity
  field_simp

/-! ### Cues that share a register write interfering bonds (d181)

An engaged register's hidden units lock to the cue: their phase is `arg(K·cue)`, which differs from cue to cue
(capacity 103, register 4: cues 12 and 2 drive its hidden units 2.55 rad apart). One write for cue `k` adds to the
register's output bonds an increment along `c_a ⊗ e^{−iφ_h(k)}`, because the nudge targets the code's ABSOLUTE phases
(`langevin`'s nudge `(ν/16) e^{i code}`). The read only needs the code up to a global phase (`decode` is global-phase
invariant). Cue `c`'s drive on the outputs is then proportional to `|Σ_k n_k e^{i(φ(c) − φ(k))}|`. For two cues with
`n₁`, `n₂` writes and offset `Δ` this is `√(n₁² + n₂² + 2 n₁ n₂ cos Δ)`, and one more write for cue A lowers cue B's
drive exactly when `2 n_A + 1 + 2 n_B cos Δ < 0`. -/

/-- **THE TWO-CUE BOND.** `|n₁ + n₂ e^{iΔ}|² = n₁² + n₂² + 2 n₁ n₂ cos Δ`. -/
theorem twoCue_normSq (n1 n2 Δ : ℝ) :
    Complex.normSq ((n1 : ℂ) + (n2 : ℂ) * Complex.exp (Δ * Complex.I)) = n1 ^ 2 + n2 ^ 2 + 2 * n1 * n2 * Real.cos Δ := by
  rw [Complex.exp_mul_I]
  have hc : Complex.cos (Δ : ℂ) = (Real.cos Δ : ℂ) := (Complex.ofReal_cos Δ).symm
  have hs : Complex.sin (Δ : ℂ) = (Real.sin Δ : ℂ) := (Complex.ofReal_sin Δ).symm
  rw [hc, hs, Complex.normSq_apply]
  simp only [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.I_re, Complex.I_im]
  have h := Real.sin_sq_add_cos_sq Δ
  ring_nf
  nlinarith [h]

/-- **SHARING NEVER HELPS.** The shared bond is at most the coherent sum `n₁ + n₂` (for `n₁, n₂ ≥ 0`). -/
theorem twoCue_le_coherent {n1 n2 Δ : ℝ} (h1 : 0 ≤ n1) (h2 : 0 ≤ n2) :
    n1 ^ 2 + n2 ^ 2 + 2 * n1 * n2 * Real.cos Δ ≤ (n1 + n2) ^ 2 := by
  have := Real.cos_le_one Δ
  nlinarith [mul_nonneg h1 h2]

/-- **ONE WRITE FOR A NEWCOMER WEAKENS THE OWNER EXACTLY WHEN THE OFFSET IS OBTUSE ENOUGH.** With `nA` writes for cue A
and `nB` for cue B already on the register, one more write for A lowers B's squared drive iff
`2 nA + 1 + 2 nB cos Δ < 0`. -/
theorem extraWrite_lowers_iff (nA nB Δ : ℝ) :
    nB ^ 2 + (nA + 1) ^ 2 + 2 * (nA + 1) * nB * Real.cos Δ < nB ^ 2 + nA ^ 2 + 2 * nA * nB * Real.cos Δ ↔
      2 * nA + 1 + 2 * nB * Real.cos Δ < 0 := by
  constructor <;> intro h <;> nlinarith [h]

/-- A first write for a newcomer (`nA = 0`) on a register its owner wrote `nB = 5` times lowers the owner's drive iff
`cos Δ < −1/10`. -/
theorem newcomer_lowers_owner (Δ : ℝ) :
    (5 : ℝ) ^ 2 + (0 + 1) ^ 2 + 2 * (0 + 1) * 5 * Real.cos Δ < (5 : ℝ) ^ 2 + 0 ^ 2 + 2 * 0 * 5 * Real.cos Δ ↔
      Real.cos Δ < -1 / 10 := by
  rw [extraWrite_lowers_iff]
  constructor <;> intro h <;> linarith

/-! ### The register-referenced nudge writes every cue along one bond (d182b)

A register's two hidden units carry keys carved from the same samples, so `K₂ = e^{iδ} K₁` and any cue drives them at
phases `φ` and `φ + δ` with `δ` fixed (capacity 103, register 10: δ = −2.90 / −2.91 / −2.93 / −2.91 over four cues). The
absolute nudge writes the bond of hidden unit `h` along `code · conj(e^{iφ_h})`, which turns with the cue's `φ`. The
register-referenced nudge (the target as a temporary coupling from hidden unit 1 to the outputs) makes the nudged
outputs `code · e^{iφ}`, so the increment is `code · e^{iφ} · conj(e^{iφ_h})`: `code` for unit 1 and `code · e^{−iδ}` for
unit 2, whatever the cue. -/

/-- **THE REFERENCED INCREMENT DOES NOT DEPEND ON THE CUE.** -/
theorem regref_increment (code : ℂ) (φ δ : ℝ) :
    code * Complex.exp (φ * Complex.I) * (starRingEnd ℂ) (Complex.exp ((φ + δ : ℝ) * Complex.I)) =
      code * Complex.exp (-(δ * Complex.I)) := by
  rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I, mul_assoc, ← Complex.exp_add]
  congr 2
  push_cast
  ring

/-- **THE ABSOLUTE INCREMENT DOES.** Under the absolute nudge the increment of hidden unit 1 is `code · e^{−iφ}`: two
cues whose drive phases differ give increments that differ by the factor `e^{−i(φ₂ − φ₁)}`. -/
theorem absolute_increment_turns (code : ℂ) (φ₁ φ₂ : ℝ) :
    code * (starRingEnd ℂ) (Complex.exp (φ₂ * Complex.I)) =
      Complex.exp (-((φ₂ - φ₁ : ℝ) * Complex.I)) * (code * (starRingEnd ℂ) (Complex.exp (φ₁ * Complex.I))) := by
  rw [← Complex.exp_conj, ← Complex.exp_conj, map_mul, map_mul, Complex.conj_ofReal, Complex.conj_ofReal, Complex.conj_I]
  rw [show Complex.exp (-((φ₂ - φ₁ : ℝ) * Complex.I)) * (code * Complex.exp (φ₁ * -Complex.I)) =
      code * (Complex.exp (-((φ₂ - φ₁ : ℝ) * Complex.I)) * Complex.exp (φ₁ * -Complex.I)) by ring]
  rw [← Complex.exp_add]
  congr 2
  push_cast
  ring

/-- **PROPORTIONAL KEYS STAY PROPORTIONAL UNDER KEY CARVING.** `crm_key` replaces a register's key rows by the running
average `(n · row + sample) / (n + 1)` of hidden × cue correlation samples (then rescales each row). If the two rows
are proportional, `r₁ = c · r₂`, the two hidden units are driven at phases differing by a fixed `δ`, so every new sample
is proportional by the same factor, `s₁ = c · s₂`; then the averaged rows are proportional by `c` again. The first
carving (n = 0) makes both rows proportional to the presentation, so this is the fixed point every carved register
sits on (72 of 72 carved registers in five captures: key-row coherence 1.000). -/
theorem crm_keeps_proportional {V : Type*} [AddCommGroup V] [Module ℂ V] (c : ℂ) (n : ℝ) (r₂ s₂ : V) :
    ((n + 1 : ℂ)⁻¹) • ((n : ℂ) • (c • r₂) + c • s₂) = c • (((n + 1 : ℂ)⁻¹) • ((n : ℂ) • r₂ + s₂)) := by
  rw [smul_comm (n : ℂ) c r₂, ← smul_add, smul_comm]

def node_crm_keeps_proportional : NodeMeta :=
  { decl := ``crm_keeps_proportional, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: d181 - all 72 carved registers in five captures (capacity 103/107, bandit 102/107, similar14 107) have key-row coherence |<K1,K2>|/(|K1||K2|) = 1.000 (uncarved, at the random initial projection: 0.42); capacity 103 register 10 holds a fixed relative phase -2.90/-2.91/-2.93/-2.91 across four cues"],
    title := "The running average of key carving keeps a register's two key rows proportional by the same factor when every new sample is: proportional keys are a fixed point of crm_key (each register carries one key)",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_regref_increment : NodeMeta :=
  { decl := ``regref_increment, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: d182 - a register's two hidden units keep a fixed relative phase across cues (keys carved from the same samples; capacity 103 register 10: -2.90/-2.91/-2.93/-2.91); with the target entered as a temporary coupling from hidden unit 1 to the outputs (relnudge.langevin_regref, an exact energy gradient), single-cue growth 0.109/0.206/0.279/0.333/0.378 after 1-5 writes (absolute 0.104/0.194/0.254/0.321/0.364) and a register written by two cues (capacity 103 register 4, cues 12 and 2) 0.412 after 6 writes vs 0.271 absolute; live (d182b, V4 with the referenced nudge on every action write) capacity is not improved: -0.014 +- 0.020 over 8 seeds, registers-only 0.503 vs 0.542"],
    title := "Under the register-referenced EP nudge the bond increment of each hidden unit is code e^{i phi} conj(e^{i(phi+delta)}) = code e^{-i delta}, independent of the cue's drive phase phi",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_absolute_increment_turns : NodeMeta :=
  { decl := ``absolute_increment_turns, rung := 0, kind := .proven, root := .mathematics,
    title := "Under the absolute EP nudge the bond increment code conj(e^{i phi}) turns with the cue's drive phase: two cues' increments differ by the factor e^{-i(phi2 - phi1)}",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_twoCue_normSq : NodeMeta :=
  { decl := ``twoCue_normSq, rung := 0, kind := .proven, root := .mathematics,
    title := "The squared magnitude of n1 + n2 exp(i Delta) is n1^2 + n2^2 + 2 n1 n2 cos Delta (the output bond of a register written by two cues whose hidden phases differ by Delta)",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_twoCue_le_coherent : NodeMeta :=
  { decl := ``twoCue_le_coherent, rung := 0, kind := .proven, root := .mathematics,
    title := "A register's output bond written by two cues is at most the coherent sum of their writes",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_extraWrite_lowers_iff : NodeMeta :=
  { decl := ``extraWrite_lowers_iff, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: d181 - capacity 103 (lockstep state, clock 887): register 4, streak-committed at 0.185 along code 3 with alignment 0.80, was written by cues 12 (4 successes) and 2 (2 successes), both action 3; their hidden phases differ by 2.55 rad (|cos(Delta/2)| 0.29), cue 12's drive is aligned with the written bond (1.00) and cue 2's anti-aligned (-0.83); single-cue registers in the same state reach 0.35-0.40. The nudge targets absolute code phases (langevin: (nu/16) exp(i code)) while decode is global-phase invariant"],
    title := "With nA and nB writes for two cues on one register, one more write for cue A lowers cue B's drive exactly when 2 nA + 1 + 2 nB cos Delta < 0 (absolute-phase EP targets on a phase-invariant read)",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_newcomer_lowers_owner : NodeMeta :=
  { decl := ``newcomer_lowers_owner, rung := 0, kind := .proven, root := .mathematics,
    title := "A newcomer cue's first write on a register its owner wrote five times lowers the owner's drive exactly when the cosine of their hidden-phase offset is below -1/10",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_relax_hasDerivAt : NodeMeta :=
  { decl := ``relax_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "The mean phasor of an output unit relaxing from a uniform start under a constant pull, (c/lambda)(1 - exp(-lambda t)), solves m' = c - lambda m",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_relax_eq_eq_sub_gap : NodeMeta :=
  { decl := ``relax_eq_eq_sub_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "The post-burn-in mean of the relaxation falls short of the equilibrium value c/lambda by exactly (c/lambda) exp(-lambda t)",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_relax_le_drift : NodeMeta :=
  { decl := ``relax_le_drift, rung := 0, kind := .proven, root := .mathematics,
    title := "The relaxation from a uniform start is at most the drift c t over the settle, whatever the temperature",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_relax_le_eq : NodeMeta :=
  { decl := ``relax_le_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "The relaxation from a uniform start never exceeds its equilibrium value c/lambda",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_firstWrite_eq : NodeMeta :=
  { decl := ``firstWrite_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "The first symmetric-EP write on a register's cleared output bonds raises the along-code output current by (sqrt 2 / 8) eta a_h (1 - exp(-lambda t)) / lambda",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_firstWrite_le_drift : NodeMeta :=
  { decl := ``firstWrite_le_drift, rung := 0, kind := .proven, root := .mathematics,
    title := "The first symmetric-EP write's step in the output current is at most (sqrt 2 / 8) eta a_h t, independent of the temperature and of the nudge strength",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_firstWrite_le_equilibrium : NodeMeta :=
  { decl := ``firstWrite_le_equilibrium, rung := 0, kind := .proven, root := .mathematics,
    title := "The first symmetric-EP write's step is at most its equilibrium-susceptibility value (sqrt 2 / 8) eta a_h / lambda",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_firstWrite_lt_equilibrium : NodeMeta :=
  { decl := ``firstWrite_lt_equilibrium, rung := 0, kind := .proven, root := .mathematics,
    title := "The first symmetric-EP write's step is strictly below its equilibrium-susceptibility value whenever the register writes",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

def node_firstWrite_equilibrium_ratio : NodeMeta :=
  { decl := ``firstWrite_equilibrium_ratio, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: d181 - at eta 0.05, measured hidden amplitude a_h 1.85, T 0.05 and the settle's sampling window (burn-in 600 and 64 x 4 steps at dt 0.01; mean exp(-T t) 0.694) the first write is 0.100 against the equilibrium value 0.327; varying the burn-in (300 / 600 / 1200 steps) the measured first write is 0.070 / 0.105 / 0.167 (12 writes each) against predicted 0.062 / 0.098 / 0.156 (equilibrium: 0.327 for all); measured first writes from cleared outputs on 8 registers of two captured states (bandit 107, capacity 107) 0.093-0.131, mean 0.104 (d175 live 0.108); a reduced one-output simulation with the exact dynamics and schedule reproduces the measured curve 0.104/0.192/0.255/0.320/0.359 ... 0.556 after 1-5 ... 12 writes (8 registers) (model 0.115/0.215/0.285/0.336/0.377 ... 0.554): no saturation; 0.380 is the five-write commit level"],
    title := "The organism's first EP write on a register's output bonds is the fraction 1 - exp(-lambda t) of the equilibrium-susceptibility write: a finite-time response (0.31 at T = 0.05 and the organism's settle)",
    paper := "EPWriteGrowth.lean; v15/DESIGN.md section 8.9" }

end Foundation.Rung0.EPWriteGrowth
