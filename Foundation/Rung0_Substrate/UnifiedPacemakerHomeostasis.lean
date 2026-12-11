/-
Rung 0 (substrate) — UNIFIED PACEMAKER HOMEOSTASIS:
TRUE `d_ext`-DEPENDENT QUINTIC STUART–LANDAU HYSTERESIS & SLEEP FOLD ACCESSIBILITY,
HIGH-AROUSAL WAKE-LOCK, SCALE-INVARIANT `rhoFold` SPONTANEOUS WAKE LIVENESS WITH
MONOTONE IGNITION SEED & FINITE-TIME CROSSING, EXACT RUNTIME GATE INVARIANCE,
AND ADLER SENSORY ENTRAINMENT VS. FREE-RUNNING INTRINSIC COGITATION.

This module roots the LMBODY03 unified physical sleep/wake pacemaker homeostasis controller
directly in `Foundation.Rung0_Substrate.PacemakerCycle` (and `SpineStuartLandau.slCanonFlow`),
invoking `PacemakerCycle.quintic_bistable`, `PacemakerCycle.quintic_hysteresis`,
`PacemakerCycle.quintic_fold`, `PacemakerCycle.below_fold_rests`, `PacemakerCycle.rhoPlus_pos`,
`PacemakerCycle.radial_deriv_at_zero`, `PacemakerCycle.radial_deriv_at_plus`,
`PacemakerCycle.cycle_linearly_stable`, `PacemakerCycle.radial_attracts_plus`,
`PacemakerCycle.quintic_cycle_attracts`, `PacemakerCycle.cycle_orbit`,
`PacemakerCycle.cycle_periodic`, `PacemakerCycle.adler_locks_iff`, and
`PacemakerCycle.locked_onsets`.

WHAT IS PROVEN (7 registered Rung-0 `NodeMeta` nodes: 3 pure `spine_law_strict` `.rooted` nodes +
4 comprehensive `.mathematics` headline theorems; `0 sorry`; standard Lean foundations
`[propext, Classical.choice, Quot.sound]` only):

1. **`pacemaker_homeostasis_hysteresis_window`** (plus pure `.rooted` companion
   **`pacemaker_homeostasis_hysteresis_radial_equilibria_strict`**):
   For quintic Stuart–Landau parameters `s > 0`, `g > 0`, rested gain `μ_rested > 0`,
   sleep-pressure coupling `α_s > μ_rested + g^2 / (4 * s)`, and arousal coupling `α_d > 0`,
   with effective gain `muEff μ_rested α_s α_d p_s d_ext = μ_rested - α_s * p_s + α_d * d_ext`
   and `d_ext`-dependent thresholds:
   - `pWakeD μ_rested α_s α_d d_ext = (μ_rested + α_d * d_ext) / α_s`,
   - `pFoldD μ_rested g s α_s α_d d_ext = (μ_rested + g^2 / (4 * s) + α_d * d_ext) / α_s`,
   proves:
   - exact sleep-fold accessibility equivalence on `[0, 1]`:
     `(∃ p_s ∈ [0, 1], muEff ... p_s d_ext < muFold g s) ↔ pFoldD ... d_ext < 1 ↔ d_ext < (α_s - μ_rested - g^2 / (4 * s)) / α_d`,
   - for EVERY `0 ≤ d_ext < (α_s - μ_rested - g^2 / (4 * s)) / α_d`, `0 < pWakeD < pFoldD < 1`
     with exact `d_ext`-invariant hysteresis width `pFoldD - pWakeD = g^2 / (4 * s * α_s) > 0`,
     and across every `p_s ∈ (pWakeD, pFoldD)`, `PacemakerCycle.quintic_bistable` and
     `PacemakerCycle.quintic_hysteresis` certify simultaneous local stability of Sleep (`0`) and
     Wake (`rhoPlus`) in `slCanonFlow`,
   - high-arousal wake-lock: whenever `d_ext > (α_s - μ_rested - g^2 / (4 * s)) / α_d`,
     `∀ p_s ∈ [0, 1], muFold g s < muEff ... p_s d_ext` (intense sensory stimulation keeps the
     organism awake),
   - exact locked runtime parameter witness `(7/20, 2, 1, 7/4, 11/20)`:
     exact fold accessibility threshold `8 / 11`, width `4 / 7 > 0`, `d_ext = 0` giving
     `pWakeD = 1/5`, `pFoldD = 27/35`, `muFold = -1`, and high-arousal wake-lock for all
     `d_ext > 8 / 11` (explicitly instantiated at `d_ext = 1`).

2. **`pacemaker_homeostasis_sleep_fold_collapse`** (plus pure `.rooted` companion
   **`pacemaker_homeostasis_fold_radial_neg_strict`**):
   For arbitrary `d_ext : ℝ` and `p_s > pFoldD μ_rested g s α_s α_d d_ext`, proves
   `muEff < -g^2 / (4 * s)`, `radialRate < 0` on all `ρ > 0` (`PacemakerCycle.quintic_fold`),
   and invokes `PacemakerCycle.below_fold_rests` to prove exponential collapse
   `ρ(t) ≤ ρ(0) e^{-2γt} → 0` (and `slCanonFlow` amplitude collapse to `0`), together with the
   locked runtime `[0, 1]` collapse regime `0 ≤ d_ext < 8/11` vs. wake-lock at `d_ext = 1 > 8/11`.

3. **`pacemaker_homeostasis_spontaneous_wake_and_liveness`** (plus pure `.rooted` companion
   **`pacemaker_homeostasis_wake_cycle_orbit_strict`**):
   Defines scale-invariant fold amplitude `rhoFold g s = g / (2 * s)` and monotone ignition seed
   `ignitionSeed ρ_seed ρ = max ρ ρ_seed` (`ρ_seed > 0`, e.g., `1 / 1000`). Proves:
   - during sleep, monotone drain `p_s' = max 0 (p_s - β_drain)` reaches `0 < pWakeD` in at most
     `Nat.ceil (p₀ / β_drain)` steps (at runtime `β_drain = 7/50`: for ALL `p₀ ∈ [0, 1]`, drops
     strictly below `pWakeD ... 0 = 1/5` by step `6` and reaches `0` by step `8`),
   - for ALL `g > 0, s > 0` and `p_s < pWakeD μ_rested α_s α_d d_ext`:
     `muEff > 0`, scale-invariant separation
     `0 < (3 / 4) * rhoFold g s < 2 * rhoFold g s < rhoPlus μ_e g s`,
     rest is linearly unstable (`PacemakerCycle.radial_deriv_at_zero`, slope `2 μ_e > 0`),
     and from ANY `ρ(0) = ignitionSeed ρ_seed ρ₀ ≥ ρ_seed > 0` (including `ρ₀ = 0`),
     `PacemakerCycle.radial_attracts_plus` proves exponential attraction to `rhoPlus` AND
     **finite-time wake-threshold crossing** `∃ T ≥ 0, ∀ t ≥ T, (3 / 4) * rhoFold g s < ρ t`
     (true finite-time spontaneous wake liveness across ALL `g > 0, s > 0` — zero sleep deadlock!).

4. **`pacemaker_homeostasis_gate_bounds_and_adler_entrainment`**:
   Proves exact non-tautological runtime gate laws and `Ω > 0` Adler entrainment:
   - exact runtime `wakePressureNext` and `sleepPressureDrain` (`β = 7/50`) preserve `[0, 1]`
     forward-invariantly, `wakePressureNext` decreases by at most `1/125` and attains exact
     `p_s - 1/125` at `fload = fent = 0, sdrv = 1` on `[1/125, 1]`, and `sleepPressureDrain`
     matches `sleepDrainIter (7/50)` reaching `< pWakeD ... 0` in `≤ 6` steps and `= 0` in `≤ 8`,
   - exact runtime `reflectDrive ∈ [0, 2]` with `isSleeping = true → reflectDrive = 0`,
   - exact runtime `gSpeakDrive` (with exact logit `cc_eff = min 2 (ccoh + (3/25) * bg)`,
     `raw_logit = min 30 (max (-30) ((16/5) * (cc_eff + (13/20) * ctens - 11/20)))`,
     `amp_gate = clamp01 (rho / rhoFold g s)`, and NO outer vacuous `clamp01`) satisfies
     `gSpeakDrive ∈ [0, 1]` via `logisticSigmoid_mem_Ioo` and `clamp01_mem_Icc`, vanishes
     identically under `isSleeping = true ∨ halted = true`, and genuinely forces `¬ shouldSpeak`
     via `0 < 29/50` (NOT `Bool.noConfusion`),
   - parameterized by external drive frequency `Ω > 0` (`φ_ext(t) = Ω t`) and `d_ext`-dependent
     cycle frequency `ω_eff = omegaEff ω₀ c μ_rested g s α_s α_d p_s d_ext`,
     `PacemakerCycle.adler_locks_iff` and `PacemakerCycle.locked_onsets` prove Adler locking iff
     `|ω_eff - Ω| ≤ κ * d_ext` with drive-matched period `2π / Ω`, while silence (`d_ext = 0`)
     reverts cleanly to free-running intrinsic cogitation frequency `ω_eff₀`
     (`PacemakerCycle.cycle_orbit` and `PacemakerCycle.cycle_periodic`).

HONEST SCOPE:
- Continuous-time Stuart–Landau amplitude/phase laws come directly from `PacemakerCycle.lean`
  (isolated 1-site `slCanonFlow` and Adler phase reduction); discrete RK4 numerical quadrature
  error and external sensory stream statistics are outside this module.
- Adler entrainment in Theorem 4 formalizes periodic external forcing `φ_ext(t) = Ω t` with
  `Ω > 0`; the static-target limit `Ω = 0` (`φ_ext ≡ const`) has fixed-point condition
  `|ω_eff| ≤ κ * d_ext` (zero onset period since the drive does not cycle) and is outside
  `locked_onsets`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.PacemakerCycle

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.UnifiedPacemakerHomeostasis

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.SpineStuartLandau
open Foundation.Rung0.PacemakerCycle
open Complex Filter
open scoped Topology

/-! ============================================================================
    SECTION 1 — CORE HOMEOSTATIC PACEMAKER & EXACT RUNTIME GATE DEFINITIONS
    ============================================================================ -/

/-- Fold bifurcation gain `μ_fold = -g^2 / (4 * s)` of the quintic Stuart–Landau pacemaker. -/
noncomputable def muFold (g s : ℝ) : ℝ := -(g ^ 2 / (4 * s))

/-- Scale-invariant fold amplitude `ρ_fold = g / (2 * s)` (meeting point of `rhoMinus = rhoPlus`
at the saddle-node fold `μ = muFold g s`; equals `1` for locked runtime `(g = 2, s = 1)`). -/
noncomputable def rhoFold (g s : ℝ) : ℝ := g / (2 * s)

/-- Effective linear gain `μ_eff(p_s, d_ext) = μ_rested - α_s * p_s + α_d * d_ext`. -/
def muEff (μ_rested α_s α_d p_s d_ext : ℝ) : ℝ :=
  μ_rested - α_s * p_s + α_d * d_ext

/-- `d_ext`-dependent wake ignition sleep-pressure threshold
`pWakeD μ_rested α_s α_d d_ext = (μ_rested + α_d * d_ext) / α_s`
(where `muEff μ_rested α_s α_d (pWakeD ...) d_ext = 0`). -/
noncomputable def pWakeD (μ_rested α_s α_d d_ext : ℝ) : ℝ :=
  (μ_rested + α_d * d_ext) / α_s

/-- `d_ext`-dependent sleep fold-collapse sleep-pressure threshold
`pFoldD μ_rested g s α_s α_d d_ext = (μ_rested + g^2 / (4 * s) + α_d * d_ext) / α_s`
(where `muEff μ_rested α_s α_d (pFoldD ...) d_ext = muFold g s`). -/
noncomputable def pFoldD (μ_rested g s α_s α_d d_ext : ℝ) : ℝ :=
  (μ_rested + g ^ 2 / (4 * s) + α_d * d_ext) / α_s

/-- `d_ext`-dependent intrinsic Stuart–Landau limit-cycle frequency
`ω_eff = ω₀ - c * rhoPlus (muEff μ_rested α_s α_d p_s d_ext) g s`. -/
noncomputable def omegaEff (ω₀ c μ_rested g s α_s α_d p_s d_ext : ℝ) : ℝ :=
  ω₀ - c * rhoPlus (muEff μ_rested α_s α_d p_s d_ext) g s

/-- Monotone positive ignition seed `ignitionSeed ρ_seed ρ = max ρ ρ_seed` (`ρ_seed > 0`,
e.g., `1 / 1000`), preventing zero-amplitude sleep deadlock without introducing any
non-monotone discontinuity. -/
def ignitionSeed (ρ_seed ρ : ℝ) : ℝ := max ρ ρ_seed

/-- Single-step monotone sleep-pressure drain during sleep: `p_s' = max 0 (p_s - β_drain)`. -/
def sleepDrainStep (β_drain p_s : ℝ) : ℝ := max 0 (p_s - β_drain)

/-- `n`-step iterated sleep-pressure drain during sleep. -/
def sleepDrainIter (β_drain p_s : ℝ) : ℕ → ℝ
  | 0 => p_s
  | n + 1 => sleepDrainStep β_drain (sleepDrainIter β_drain p_s n)

/-- Compact unit-interval clamp `clamp01 x = max 0 (min 1 x) ∈ [0, 1]`. -/
def clamp01 (x : ℝ) : ℝ := max 0 (min 1 x)

/-- Exact runtime wake sleep-pressure step matching `step_unified_pacemaker_homeostasis`:
`clamp01 (p_s + 0.045 * fload + 0.025 * fent + 0.015 * (1 - clamp01 sdrv) - 0.008 * clamp01 sdrv)`. -/
noncomputable def wakePressureNext (p_s fload fent sdrv : ℝ) : ℝ :=
  let d := clamp01 sdrv
  clamp01 (p_s + (9 / 200 : ℝ) * fload + (1 / 40 : ℝ) * fent +
    (3 / 200 : ℝ) * (1 - d) - (1 / 125 : ℝ) * d)

/-- Exact runtime sleep pressure drain step (`β_drain = 0.14 = 7 / 50`). -/
noncomputable def sleepPressureDrain (p_s : ℝ) : ℝ := clamp01 (p_s - 7 / 50)

/-- Unified runtime sleep-pressure transition step (sleep drain vs. wake pressure update). -/
noncomputable def runtimeSleepPressureStep (isSleeping : Bool) (p_s fload fent sdrv : ℝ) : ℝ :=
  if isSleeping then sleepPressureDrain p_s
  else wakePressureNext p_s fload fent sdrv

/-- `t`-step iterated exact runtime sleep-pressure rollout. -/
noncomputable def runtimeSleepPressureRollout (p₀ : ℝ) (isSleeping : ℕ → Bool)
    (fload fent sdrv : ℕ → ℝ) : ℕ → ℝ
  | 0 => p₀
  | t + 1 => runtimeSleepPressureStep (isSleeping t)
      (runtimeSleepPressureRollout p₀ isSleeping fload fent sdrv t)
      (fload t) (fent t) (sdrv t)

/-- Exact runtime reflection drive matching `step_unified_pacemaker_homeostasis`:
`0` when sleeping, otherwise `clamp_{[0, 2]} (0.55 * surp + 0.45 * lfrust + 0.35 * max (cv - 0.40) 0)`. -/
noncomputable def reflectDrive (isSleeping : Bool) (surp lfrust cv : ℝ) : ℝ :=
  if isSleeping then 0
  else max 0 (min 2 ((11 / 20 : ℝ) * surp + (9 / 20 : ℝ) * lfrust +
    (7 / 20 : ℝ) * max (cv - 2 / 5) 0))

/-- Standard smooth logistic sigmoid `σ(x) = 1 / (1 + exp(-x)) ∈ (0, 1)`. -/
noncomputable def logisticSigmoid (x : ℝ) : ℝ := 1 / (1 + Real.exp (-x))

/-- Exact runtime speech-drive gate `g_speak_drive` (scale-invariant via `rhoFold g s`,
with NO outer vacuous `clamp01` so `[0, 1]` membership genuinely relies on
`logisticSigmoid ∈ (0, 1)` and `amp_gate ∈ [0, 1]`). -/
noncomputable def gSpeakDrive (isSleeping stewardshipHalted : Bool)
    (ccoh bg ctens rho g s : ℝ) : ℝ :=
  if isSleeping ∨ stewardshipHalted then 0
  else
    let cc_eff := min 2 (ccoh + (3 / 25 : ℝ) * bg)
    let raw_logit := min 30 (max (-30) ((16 / 5 : ℝ) * (cc_eff + (13 / 20 : ℝ) * ctens - 11 / 20)))
    let amp_gate := clamp01 (rho / rhoFold g s)
    logisticSigmoid raw_logit * amp_gate

/-- Non-tautological speech emission predicate: cooldown `0` and `gSpeakDrive ≥ 29 / 50`.
Silencing under `isSleeping = true ∨ stewardshipHalted = true` is NOT encoded as a redundant
Boolean conjunct here, so `¬ shouldSpeak` is proved genuinely from `gSpeakDrive = 0 < 29 / 50`. -/
def shouldSpeak (isSleeping stewardshipHalted : Bool) (cooldown : ℕ)
    (ccoh bg ctens rho g s : ℝ) : Prop :=
  cooldown = 0 ∧ (29 / 50 : ℝ) ≤ gSpeakDrive isSleeping stewardshipHalted ccoh bg ctens rho g s

/-! ============================================================================
    SECTION 2 — TRUE `d_ext`-DEPENDENT HYSTERESIS WINDOW, FOLD ACCESSIBILITY,
    HIGH-AROUSAL WAKE-LOCK & RUNTIME WITNESS
    ============================================================================ -/

section HysteresisWindow

lemma alpha_s_pos {μ_rested g s α_s : ℝ} (hs : 0 < s) (hμ : 0 < μ_rested)
    (hαs : μ_rested + g ^ 2 / (4 * s) < α_s) : 0 < α_s := by
  have h1 : 0 ≤ g ^ 2 / (4 * s) := div_nonneg (sq_nonneg g) (by linarith)
  linarith

lemma fold_accessible_iff {μ_rested g s α_s α_d d_ext : ℝ} (hs : 0 < s) (hμ : 0 < μ_rested)
    (hαs : μ_rested + g ^ 2 / (4 * s) < α_s) (hαd : 0 < α_d) :
    (pFoldD μ_rested g s α_s α_d d_ext < 1 ↔
      d_ext < (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d) ∧
    ((∃ p_s ∈ Set.Icc (0 : ℝ) 1, muEff μ_rested α_s α_d p_s d_ext < muFold g s) ↔
      d_ext < (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d) := by
  have hα_pos : 0 < α_s := alpha_s_pos hs hμ hαs
  have h1 : pFoldD μ_rested g s α_s α_d d_ext < 1 ↔
      d_ext < (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d := by
    unfold pFoldD
    rw [div_lt_one hα_pos, lt_div_iff₀ hαd]
    constructor <;> intro h <;> linarith
  refine ⟨h1, ?_⟩
  rw [← h1]
  unfold pFoldD muEff muFold
  rw [div_lt_one hα_pos]
  constructor
  · rintro ⟨p_s, hp, hlt⟩
    have hmul : α_s * p_s ≤ α_s := by nlinarith [hp.2]
    linarith
  · intro hlt
    exact ⟨1, ⟨zero_le_one, le_rfl⟩, by linarith⟩

lemma thresholds_ordered_d {μ_rested g s α_s α_d d_ext : ℝ} (hs : 0 < s) (hg : 0 < g)
    (hμ : 0 < μ_rested) (hαs : μ_rested + g ^ 2 / (4 * s) < α_s) (hαd : 0 < α_d)
    (hd0 : 0 ≤ d_ext) (hd_lt : d_ext < (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d) :
    0 < pWakeD μ_rested α_s α_d d_ext ∧
    pWakeD μ_rested α_s α_d d_ext < pFoldD μ_rested g s α_s α_d d_ext ∧
    pFoldD μ_rested g s α_s α_d d_ext < 1 ∧
    pFoldD μ_rested g s α_s α_d d_ext - pWakeD μ_rested α_s α_d d_ext = g ^ 2 / (4 * s * α_s) ∧
    0 < g ^ 2 / (4 * s * α_s) := by
  have hα_pos : 0 < α_s := alpha_s_pos hs hμ hαs
  have hgap_pos : 0 < g ^ 2 / (4 * s) := div_pos (sq_pos_of_pos hg) (by linarith)
  have hfold_lt1 : pFoldD μ_rested g s α_s α_d d_ext < 1 :=
    (fold_accessible_iff hs hμ hαs hαd).1.mpr hd_lt
  unfold pWakeD pFoldD
  refine ⟨div_pos (by nlinarith) hα_pos, ?_, hfold_lt1, ?_,
    div_pos (sq_pos_of_pos hg) (by positivity)⟩
  · exact div_lt_div_of_pos_right (by linarith) hα_pos
  · field_simp [hs.ne', hα_pos.ne']
    ring

lemma high_arousal_wakelock {μ_rested g s α_s α_d d_ext : ℝ} (hs : 0 < s) (hμ : 0 < μ_rested)
    (hαs : μ_rested + g ^ 2 / (4 * s) < α_s) (hαd : 0 < α_d)
    (hd_gt : (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d < d_ext) :
    ∀ p_s ∈ Set.Icc (0 : ℝ) 1, muFold g s < muEff μ_rested α_s α_d p_s d_ext := by
  have hα_pos : 0 < α_s := alpha_s_pos hs hμ hαs
  rw [div_lt_iff₀ hαd] at hd_gt
  intro p_s hp
  have hmul : α_s * p_s ≤ α_s := by nlinarith [hp.2]
  unfold muFold muEff
  linarith

lemma muEff_in_hysteresis_window_d {μ_rested g s α_s α_d p_s d_ext : ℝ} (hs : 0 < s)
    (hμ : 0 < μ_rested) (hαs : μ_rested + g ^ 2 / (4 * s) < α_s)
    (hlo : pWakeD μ_rested α_s α_d d_ext < p_s) (hhi : p_s < pFoldD μ_rested g s α_s α_d d_ext) :
    muFold g s < muEff μ_rested α_s α_d p_s d_ext ∧ muEff μ_rested α_s α_d p_s d_ext < 0 := by
  have hα_pos : 0 < α_s := alpha_s_pos hs hμ hαs
  unfold pWakeD at hlo
  unfold pFoldD at hhi
  rw [div_lt_iff₀ hα_pos] at hlo
  rw [lt_div_iff₀ hα_pos] at hhi
  unfold muEff muFold
  constructor <;> linarith

/-- **PURE SPINE-ROOTED NODE 1 (`spine_law_strict`, `root := .rooted`):**
Inside the `d_ext`-dependent homeostatic hysteresis window
`pWakeD μ_rested α_s α_d d_ext < p_s < pFoldD μ_rested g s α_s α_d d_ext`,
the quintic Stuart–Landau radial law `PacemakerCycle.radialRate` vanishes at exactly three
equilibria: rest `0` (Sleep), barrier `rhoMinus`, and active cycle `rhoPlus` (Wake). -/
theorem pacemaker_homeostasis_hysteresis_radial_equilibria_strict
    {μ_rested g s α_s α_d p_s d_ext : ℝ} (hs : 0 < s) (hg : 0 < g) (hμ : 0 < μ_rested)
    (hαs : μ_rested + g ^ 2 / (4 * s) < α_s)
    (hlo : pWakeD μ_rested α_s α_d d_ext < p_s)
    (hhi : p_s < pFoldD μ_rested g s α_s α_d d_ext) (ρ : ℝ) :
    radialRate (muEff μ_rested α_s α_d p_s d_ext) g s ρ = 0 ↔
      ρ = 0 ∨ ρ = rhoMinus (muEff μ_rested α_s α_d p_s d_ext) g s ∨
        ρ = rhoPlus (muEff μ_rested α_s α_d p_s d_ext) g s := by
  obtain ⟨hμ_lo, hμ_hi⟩ := muEff_in_hysteresis_window_d hs hμ hαs hlo hhi
  exact (PacemakerCycle.quintic_bistable hs hg hμ_lo hμ_hi).2.1 ρ

/-- **HEADLINE THEOREM 1 — True `d_ext`-Dependent Quintic Homeostatic Hysteresis Window,
Sleep-Fold Accessibility Equivalence, High-Arousal Wake-Lock & Locked Runtime Witness:**
Proves:
- exact sleep-fold accessibility equivalence on `[0, 1]`:
  `(∃ p_s ∈ [0, 1], muEff ... p_s d_ext < muFold g s) ↔ pFoldD ... d_ext < 1 ↔ d_ext < (α_s - μ_rested - g² / (4 s)) / α_d`,
- for every `0 ≤ d_ext < (α_s - μ_rested - g² / (4 s)) / α_d`, `0 < pWakeD < pFoldD < 1` with
  exact width `pFoldD - pWakeD = g² / (4 s α_s) > 0`, and for every `p_s ∈ (pWakeD, pFoldD)`,
  `muEff ∈ (-g²/(4s), 0)` so BOTH rest (Sleep) and `rhoPlus` (Wake) are locally stable via
  `PacemakerCycle.quintic_bistable` and exhibit exact global basin separation in `slCanonFlow`
  via `PacemakerCycle.quintic_hysteresis`,
- high-arousal wake-lock: whenever `d_ext > (α_s - μ_rested - g² / (4 s)) / α_d`,
  `∀ p_s ∈ [0, 1], muFold g s < muEff ... p_s d_ext`,
- exact locked runtime witness `(μ_rested = 7/20, g = 2, s = 1, α_s = 7/4, α_d = 11/20)`:
  exact fold accessibility bound `8 / 11`, width `4 / 7 > 0`, `d_ext = 0` values
  `pWakeD = 1/5`, `pFoldD = 27/35`, `muFold = -1`, and high-arousal wake-lock for all
  `d_ext > 8 / 11` (explicitly at `d_ext = 1`). -/
theorem pacemaker_homeostasis_hysteresis_window
    {μ_rested g s α_s α_d : ℝ} (hs : 0 < s) (hg : 0 < g) (hμ : 0 < μ_rested)
    (hαs : μ_rested + g ^ 2 / (4 * s) < α_s) (hαd : 0 < α_d) :
    (∀ d_ext : ℝ,
      (pFoldD μ_rested g s α_s α_d d_ext < 1 ↔
        d_ext < (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d) ∧
      ((∃ p_s ∈ Set.Icc (0 : ℝ) 1, muEff μ_rested α_s α_d p_s d_ext < muFold g s) ↔
        d_ext < (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d)) ∧
    (∀ d_ext : ℝ, 0 ≤ d_ext → d_ext < (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d →
      (0 < pWakeD μ_rested α_s α_d d_ext ∧
        pWakeD μ_rested α_s α_d d_ext < pFoldD μ_rested g s α_s α_d d_ext ∧
        pFoldD μ_rested g s α_s α_d d_ext < 1 ∧
        pFoldD μ_rested g s α_s α_d d_ext - pWakeD μ_rested α_s α_d d_ext = g ^ 2 / (4 * s * α_s) ∧
        0 < g ^ 2 / (4 * s * α_s)) ∧
      (∀ p_s : ℝ, pWakeD μ_rested α_s α_d d_ext < p_s → p_s < pFoldD μ_rested g s α_s α_d d_ext →
        let μ_e := muEff μ_rested α_s α_d p_s d_ext
        (muFold g s < μ_e ∧ μ_e < 0) ∧
        ((0 < rhoMinus μ_e g s ∧ rhoMinus μ_e g s < rhoPlus μ_e g s) ∧
          (∀ ρ, radialRate μ_e g s ρ = 0 ↔ ρ = 0 ∨ ρ = rhoMinus μ_e g s ∨ ρ = rhoPlus μ_e g s) ∧
          (HasDerivAt (radialRate μ_e g s) (2 * μ_e) 0 ∧ 2 * μ_e < 0) ∧
          (HasDerivAt (radialRate μ_e g s) (2 * rhoMinus μ_e g s * Real.sqrt (g ^ 2 + 4 * μ_e * s))
              (rhoMinus μ_e g s) ∧
            0 < 2 * rhoMinus μ_e g s * Real.sqrt (g ^ 2 + 4 * μ_e * s)) ∧
          (HasDerivAt (radialRate μ_e g s) (-2 * rhoPlus μ_e g s * Real.sqrt (g ^ 2 + 4 * μ_e * s))
              (rhoPlus μ_e g s) ∧
            -2 * rhoPlus μ_e g s * Real.sqrt (g ^ 2 + 4 * μ_e * s) < 0)) ∧
        (∀ (ω c : ℝ) (st : ℝ → State 1),
          (∀ t, 0 ≤ t →
            HasDerivWithinAt (fun τ => cart (st τ 0))
              (slCanonFlow zeroC (fun _ => ω) (fun _ => c) (fun _ => μ_e) (fun _ => g) (fun _ => s)
                (st t) 0)
              (Set.Ici 0) t) →
          (rhoMinus μ_e g s < ((st 0 0).amp : ℝ) ^ 2 →
            Tendsto (fun t => ((st t 0).amp : ℝ)) atTop (𝓝 (Real.sqrt (rhoPlus μ_e g s)))) ∧
          (((st 0 0).amp : ℝ) ^ 2 < rhoMinus μ_e g s →
            Tendsto (fun t => ((st t 0).amp : ℝ)) atTop (𝓝 0))))) ∧
    (∀ d_ext : ℝ, (α_s - μ_rested - g ^ 2 / (4 * s)) / α_d < d_ext →
      ∀ p_s ∈ Set.Icc (0 : ℝ) 1, muFold g s < muEff μ_rested α_s α_d p_s d_ext) ∧
    (((7 / 4 - 7 / 20 - (2 : ℝ) ^ 2 / (4 * 1)) / (11 / 20) = 8 / 11) ∧
      (pWakeD (7 / 20) (7 / 4) (11 / 20) 0 = 1 / 5 ∧
        pFoldD (7 / 20) 2 1 (7 / 4) (11 / 20) 0 = 27 / 35 ∧
        muFold 2 1 = -1) ∧
      (∀ d_ext : ℝ, 0 ≤ d_ext → d_ext < 8 / 11 →
        0 < pWakeD (7 / 20) (7 / 4) (11 / 20) d_ext ∧
        pWakeD (7 / 20) (7 / 4) (11 / 20) d_ext < pFoldD (7 / 20) 2 1 (7 / 4) (11 / 20) d_ext ∧
        pFoldD (7 / 20) 2 1 (7 / 4) (11 / 20) d_ext < 1 ∧
        pFoldD (7 / 20) 2 1 (7 / 4) (11 / 20) d_ext - pWakeD (7 / 20) (7 / 4) (11 / 20) d_ext = 4 / 7) ∧
      (∀ d_ext : ℝ, 8 / 11 < d_ext →
        ∀ p_s ∈ Set.Icc (0 : ℝ) 1, muFold 2 1 < muEff (7 / 20) (7 / 4) (11 / 20) p_s d_ext) ∧
      (∀ p_s ∈ Set.Icc (0 : ℝ) 1, muFold 2 1 < muEff (7 / 20) (7 / 4) (11 / 20) p_s 1)) := by
  refine ⟨fun d_ext => fold_accessible_iff hs hμ hαs hαd,
    fun d_ext hd0 hd_lt => ⟨thresholds_ordered_d hs hg hμ hαs hαd hd0 hd_lt, fun p_s hlo hhi => ?_⟩,
    fun d_ext hd_gt => high_arousal_wakelock hs hμ hαs hαd hd_gt, ?_⟩
  · dsimp only
    obtain ⟨hμ_lo, hμ_hi⟩ := muEff_in_hysteresis_window_d hs hμ hαs hlo hhi
    refine ⟨⟨hμ_lo, hμ_hi⟩, PacemakerCycle.quintic_bistable hs hg hμ_lo hμ_hi,
      fun ω c st hw => ?_⟩
    exact PacemakerCycle.quintic_hysteresis zeroC (fun _ => ω) (fun _ => c)
      (fun _ => muEff μ_rested α_s α_d p_s d_ext) (fun _ => g) (fun _ => s) 0
      (fun _ => rfl) hs hg hμ_lo hμ_hi st hw
  · refine ⟨by norm_num, ⟨by unfold pWakeD; norm_num, by unfold pFoldD; norm_num, by unfold muFold; norm_num⟩,
      fun d_ext hd0 hd_lt => ?_, fun d_ext hd_gt => ?_, ?_⟩
    · have hrt := thresholds_ordered_d (μ_rested := 7 / 20) (g := 2) (s := 1) (α_s := 7 / 4)
        (α_d := 11 / 20) (d_ext := d_ext) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) hd0 (by linarith)
      refine ⟨hrt.1, hrt.2.1, hrt.2.2.1, ?_⟩
      rw [hrt.2.2.2.1]
      norm_num
    · exact high_arousal_wakelock (μ_rested := 7 / 20) (g := 2) (s := 1) (α_s := 7 / 4)
        (α_d := 11 / 20) (d_ext := d_ext) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by linarith)
    · exact high_arousal_wakelock (μ_rested := 7 / 20) (g := 2) (s := 1) (α_s := 7 / 4)
        (α_d := 11 / 20) (d_ext := 1) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num)

end HysteresisWindow

/-! ============================================================================
    SECTION 3 — `d_ext`-DEPENDENT SLEEP FOLD COLLAPSE (`p_s > pFoldD`)
    ============================================================================ -/

section SleepFoldCollapse

lemma muEff_lt_muFold_of_gt_pFoldD {μ_rested g s α_s α_d p_s d_ext : ℝ} (hs : 0 < s)
    (hμ : 0 < μ_rested) (hαs : μ_rested + g ^ 2 / (4 * s) < α_s)
    (hp : pFoldD μ_rested g s α_s α_d d_ext < p_s) :
    muEff μ_rested α_s α_d p_s d_ext < muFold g s := by
  have hα_pos : 0 < α_s := alpha_s_pos hs hμ hαs
  unfold pFoldD at hp
  rw [div_lt_iff₀ hα_pos] at hp
  unfold muEff muFold
  linarith

/-- **PURE SPINE-ROOTED NODE 2 (`spine_law_strict`, `root := .rooted`):**
Above the `d_ext`-dependent fold sleep-pressure threshold `p_s > pFoldD μ_rested g s α_s α_d d_ext`,
the quintic radial law `PacemakerCycle.radialRate` is strictly negative at every positive
amplitude `ρ > 0`. -/
theorem pacemaker_homeostasis_fold_radial_neg_strict
    {μ_rested g s α_s α_d p_s d_ext ρ : ℝ} (hs : 0 < s) (hμ : 0 < μ_rested)
    (hαs : μ_rested + g ^ 2 / (4 * s) < α_s)
    (hp : pFoldD μ_rested g s α_s α_d d_ext < p_s) (hρ : 0 < ρ) :
    radialRate (muEff μ_rested α_s α_d p_s d_ext) g s ρ < 0 := by
  have hlt := muEff_lt_muFold_of_gt_pFoldD hs hμ hαs hp
  exact ((PacemakerCycle.quintic_fold hs).2 hlt ρ).2 hρ

/-- **HEADLINE THEOREM 2 — `d_ext`-Dependent Sleep Fold Collapse Above `pFoldD`:**
Whenever `p_s > pFoldD μ_rested g s α_s α_d d_ext` (which is accessible inside `p_s ∈ [0, 1]` iff
`d_ext < (α_s - μ_rested - g² / (4 s)) / α_d`, concretely `d_ext < 8 / 11` at runtime):
- `muEff < -g² / (4 s)` and `radialRate < 0` for all `ρ > 0` (`PacemakerCycle.quintic_fold`),
- every nonnegative radial solution collapses exponentially to rest at rate
  `2 γ = -2 (muEff + g² / (4 s)) > 0` (`PacemakerCycle.below_fold_rests`) with `ρ(t) → 0`,
- every isolated 1-site `slCanonFlow` trajectory collapses to amplitude `0`. -/
theorem pacemaker_homeostasis_sleep_fold_collapse
    {μ_rested g s α_s α_d p_s d_ext : ℝ} (hs : 0 < s) (hμ : 0 < μ_rested)
    (hαs : μ_rested + g ^ 2 / (4 * s) < α_s)
    (hp : pFoldD μ_rested g s α_s α_d d_ext < p_s) :
    let μ_e := muEff μ_rested α_s α_d p_s d_ext
    μ_e < muFold g s ∧
    (∀ ρ : ℝ, 0 < ρ → radialRate μ_e g s ρ < 0) ∧
    (∀ ρ : ℝ → ℝ,
      (∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ_e g s (ρ t)) (Set.Ici 0) t) →
      0 ≤ ρ 0 →
      0 < -(μ_e + g ^ 2 / (4 * s)) ∧
      (∀ t, 0 ≤ t → 0 ≤ ρ t ∧
        ρ t ≤ ρ 0 * Real.exp (-(2 * (-(μ_e + g ^ 2 / (4 * s))) * t))) ∧
      Tendsto ρ atTop (𝓝 0)) ∧
    (∀ (ω c : ℝ) (st : ℝ → State 1),
      (∀ t, 0 ≤ t →
        HasDerivWithinAt (fun τ => cart (st τ 0))
          (slCanonFlow zeroC (fun _ => ω) (fun _ => c) (fun _ => μ_e) (fun _ => g) (fun _ => s)
            (st t) 0)
          (Set.Ici 0) t) →
      Tendsto (fun t => ((st t 0).amp : ℝ)) atTop (𝓝 0)) := by
  dsimp only
  set μ_e := muEff μ_rested α_s α_d p_s d_ext
  have hlt : μ_e < -(g ^ 2 / (4 * s)) := muEff_lt_muFold_of_gt_pFoldD hs hμ hαs hp
  refine ⟨hlt, fun ρ hρ => ((PacemakerCycle.quintic_fold hs).2 hlt ρ).2 hρ,
    fun ρ hρ h0 => ?_, fun ω c st hw => ?_⟩
  · obtain ⟨hγ, hbd⟩ := PacemakerCycle.below_fold_rests hs hlt hρ h0
    have hlim : Tendsto ρ atTop (𝓝 0) :=
      PacemakerCycle.tendsto_of_exp_bound (L := 0) (C := ρ 0) (c := 2 * (-(μ_e + g ^ 2 / (4 * s))))
        (by linarith) (fun t ht => by
          rw [sub_zero, abs_of_nonneg (hbd t ht).1]
          exact (hbd t ht).2)
    exact ⟨hγ, hbd, hlim⟩
  · have hρ : ∀ t, 0 ≤ t → HasDerivWithinAt (fun τ => ((st τ 0).amp : ℝ) ^ 2)
        (radialRate μ_e g s (((st t 0).amp : ℝ) ^ 2)) (Set.Ici 0) t :=
      fun t ht => PacemakerCycle.radial_law_of_flow zeroC (fun _ => ω) (fun _ => c)
        (fun _ => μ_e) (fun _ => g) (fun _ => s) 0 (fun _ => rfl) st (hw t ht)
    obtain ⟨_, hbd⟩ := PacemakerCycle.below_fold_rests hs hlt hρ (sq_nonneg _)
    have hlim_sq : Tendsto (fun t => ((st t 0).amp : ℝ) ^ 2) atTop (𝓝 0) :=
      PacemakerCycle.tendsto_of_exp_bound (L := 0) (C := ((st 0 0).amp : ℝ) ^ 2)
        (c := 2 * (-(μ_e + g ^ 2 / (4 * s)))) (by linarith) (fun t ht => by
          rw [sub_zero, abs_of_nonneg (hbd t ht).1]
          exact (hbd t ht).2)
    have hlim := hlim_sq.sqrt
    rw [Real.sqrt_zero] at hlim
    exact hlim.congr (fun t => Real.sqrt_sq (NNReal.coe_nonneg _))

end SleepFoldCollapse

/-! ============================================================================
    SECTION 4 — SCALE-INVARIANT `rhoFold` SPONTANEOUS WAKE, MONOTONE IGNITION
    SEED & FINITE-TIME CROSSING LIVENESS (ZERO SLEEP DEADLOCK)
    ============================================================================ -/

section SpontaneousWakeLiveness

lemma sleepDrainIter_eq {β_drain p₀ : ℝ} (hβ : 0 < β_drain) (hp₀ : 0 ≤ p₀) :
    ∀ n : ℕ, sleepDrainIter β_drain p₀ n = max 0 (p₀ - (n : ℝ) * β_drain)
  | 0 => by simp [sleepDrainIter, max_eq_right hp₀]
  | n + 1 => by
    rw [sleepDrainIter, sleepDrainIter_eq hβ hp₀ n]
    unfold sleepDrainStep
    push_cast
    by_cases h : p₀ - (n : ℝ) * β_drain ≤ 0
    · rw [max_eq_left h]
      have h1 : (0 : ℝ) - β_drain ≤ 0 := by linarith
      have h2 : p₀ - ((n : ℝ) + 1) * β_drain ≤ 0 := by linarith
      rw [max_eq_left h1, max_eq_left h2]
    · push Not at h
      rw [max_eq_right h.le]
      congr 1
      ring

lemma sleepDrainIter_antitone_step {β_drain p₀ : ℝ} (hβ : 0 < β_drain) (hp₀ : 0 ≤ p₀) (n : ℕ) :
    sleepDrainIter β_drain p₀ (n + 1) ≤ sleepDrainIter β_drain p₀ n := by
  rw [sleepDrainIter_eq hβ hp₀ (n + 1), sleepDrainIter_eq hβ hp₀ n]
  push_cast
  exact max_le_max le_rfl (by linarith)

lemma sleepDrainIter_zero_after_ceil {β_drain p₀ : ℝ} (hβ : 0 < β_drain) (hp₀ : 0 ≤ p₀)
    {n : ℕ} (hn : Nat.ceil (p₀ / β_drain) ≤ n) :
    sleepDrainIter β_drain p₀ n = 0 := by
  rw [sleepDrainIter_eq hβ hp₀ n]
  have h1 : p₀ / β_drain ≤ (Nat.ceil (p₀ / β_drain) : ℝ) := Nat.le_ceil _
  have h2 : (Nat.ceil (p₀ / β_drain) : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  have h3 : p₀ / β_drain ≤ (n : ℝ) := le_trans h1 h2
  have h4 : p₀ ≤ (n : ℝ) * β_drain := (div_le_iff₀ hβ).mp h3
  exact max_eq_left (by linarith)

lemma muEff_pos_of_lt_pWakeD {μ_rested g s α_s α_d p_s d_ext : ℝ} (hs : 0 < s)
    (hμ : 0 < μ_rested) (hαs : μ_rested + g ^ 2 / (4 * s) < α_s)
    (hp : p_s < pWakeD μ_rested α_s α_d d_ext) :
    0 < muEff μ_rested α_s α_d p_s d_ext := by
  have hα_pos : 0 < α_s := alpha_s_pos hs hμ hαs
  unfold pWakeD at hp
  rw [lt_div_iff₀ hα_pos] at hp
  unfold muEff
  linarith

/-- Scale-invariant separation of `rhoPlus` above `2 * rhoFold g s` and `(3 / 4) * rhoFold g s`
for ALL `g > 0, s > 0, μ > 0`. -/
lemma rhoPlus_gt_two_rhoFold {μ g s : ℝ} (hs : 0 < s) (hg : 0 < g) (hμ : 0 < μ) :
    0 < (3 / 4 : ℝ) * rhoFold g s ∧
    (3 / 4 : ℝ) * rhoFold g s < 2 * rhoFold g s ∧
    2 * rhoFold g s < rhoPlus μ g s ∧
    rhoMinus μ g s < 0 ∧
    0 < g ^ 2 + 4 * μ * s := by
  have hD : 0 < g ^ 2 + 4 * μ * s := by positivity
  have hrf_pos : 0 < rhoFold g s := div_pos hg (by linarith)
  have hlt : g < Real.sqrt (g ^ 2 + 4 * μ * s) := by
    have h1 : Real.sqrt (g ^ 2) < Real.sqrt (g ^ 2 + 4 * μ * s) :=
      Real.sqrt_lt_sqrt (sq_nonneg g) (by nlinarith)
    rwa [Real.sqrt_sq hg.le] at h1
  refine ⟨by linarith, by linarith, ?_, ?_, hD⟩
  · unfold rhoFold rhoPlus
    have hEq : 2 * (g / (2 * s)) = (2 * g) / (2 * s) := by ring
    rw [hEq]
    exact div_lt_div_of_pos_right (by linarith) (by linarith)
  · unfold rhoMinus
    exact div_neg_of_neg_of_pos (by linarith) (by linarith)

lemma ignitionSeed_monotone (ρ_seed : ℝ) : Monotone (ignitionSeed ρ_seed) := by
  intro a b hab
  exact max_le_max_right ρ_seed hab

/-- **PURE SPINE-ROOTED NODE 3 (`spine_law_strict`, `root := .rooted`):**
Whenever sleep pressure is below `pWakeD μ_rested α_s α_d d_ext` (any `d_ext : ℝ`),
`cycleOsc ω c (rhoPlus (muEff ...) g s) φ₀` is an exact `slCanonFlow` limit-cycle orbit. -/
theorem pacemaker_homeostasis_wake_cycle_orbit_strict
    {μ_rested g s α_s α_d p_s d_ext ω c φ₀ t : ℝ}
    (hs : 0 < s) (hμ : 0 < μ_rested) (hαs : μ_rested + g ^ 2 / (4 * s) < α_s)
    (hp : p_s < pWakeD μ_rested α_s α_d d_ext) :
    HasDerivAt (fun τ => cart (cycleOsc ω c (rhoPlus (muEff μ_rested α_s α_d p_s d_ext) g s) φ₀ τ))
      (slCanonFlow zeroC (fun _ => ω) (fun _ => c)
        (fun _ => muEff μ_rested α_s α_d p_s d_ext) (fun _ => g) (fun _ => s)
        (fun _ : Fin 1 => cycleOsc ω c (rhoPlus (muEff μ_rested α_s α_d p_s d_ext) g s) φ₀ t) 0) t := by
  have hμ_pos := muEff_pos_of_lt_pWakeD hs hμ hαs hp
  have hD : 0 ≤ g ^ 2 + 4 * muEff μ_rested α_s α_d p_s d_ext * s := by positivity
  exact PacemakerCycle.cycle_orbit hs hD (Or.inl hμ_pos) φ₀ t

/-- **HEADLINE THEOREM 3 — Scale-Invariant `rhoFold` Spontaneous Wake, Monotone Ignition Seed
& Finite-Time Crossing Liveness (Zero Sleep Deadlock):**
- During sleep, monotone pressure drain `p_s' = max 0 (p_s - β_drain)` (`β_drain > 0`) drops
  to `0 < pWakeD μ_rested α_s α_d d_ext` (for all `d_ext ≥ 0`) within `≤ Nat.ceil (p₀ / β_drain)`
  steps (at runtime `β_drain = 7/50`: for ALL `p₀ ∈ [0, 1]`, `< pWakeD ... 0 = 1/5` by step `6`
  and `= 0` by step `8`).
- `ignitionSeed ρ_seed ρ = max ρ ρ_seed` is monotone in `ρ` and strictly positive (`≥ ρ_seed > 0`)
  for every `ρ_seed > 0` (e.g., `1/1000`), eliminating `ρ = 0` deadlock.
- For ALL `g > 0, s > 0` and any `p_s < pWakeD μ_rested α_s α_d d_ext`, `muEff > 0` yields:
  * scale-invariant threshold separation `0 < (3/4) * rhoFold g s < 2 * rhoFold g s < rhoPlus μ_e g s`,
  * linearly unstable rest (`PacemakerCycle.radial_deriv_at_zero`, slope `2 μ_e > 0`),
  * from ANY `ρ(0) = ignitionSeed ρ_seed ρ₀ ≥ ρ_seed > 0`, exponential attraction via
    `PacemakerCycle.radial_attracts_plus` AND **finite-time wake-threshold crossing**
    `∃ T ≥ 0, ∀ t ≥ T, (3 / 4) * rhoFold g s < ρ t`,
  * and in `slCanonFlow`, amplitude convergence to `√(rhoPlus μ_e g s)` (`quintic_cycle_attracts`)
    with finite-time crossing above `(3 / 4) * rhoFold g s`. -/
theorem pacemaker_homeostasis_spontaneous_wake_and_liveness
    {μ_rested g s α_s α_d β_drain p₀ : ℝ}
    (hs : 0 < s) (hg : 0 < g) (hμ : 0 < μ_rested)
    (hαs : μ_rested + g ^ 2 / (4 * s) < α_s) (hαd : 0 ≤ α_d)
    (hβ : 0 < β_drain) (hp₀ : 0 ≤ p₀) :
    (∀ ρ_seed : ℝ, Monotone (ignitionSeed ρ_seed) ∧
      (0 < ρ_seed → ∀ ρ : ℝ, ρ_seed ≤ ignitionSeed ρ_seed ρ ∧ 0 < ignitionSeed ρ_seed ρ)) ∧
    (∀ n : ℕ, sleepDrainIter β_drain p₀ n = max 0 (p₀ - (n : ℝ) * β_drain) ∧
      sleepDrainIter β_drain p₀ (n + 1) ≤ sleepDrainIter β_drain p₀ n) ∧
    (∀ (d_ext : ℝ) (n : ℕ), 0 ≤ d_ext → Nat.ceil (p₀ / β_drain) ≤ n →
      sleepDrainIter β_drain p₀ n = 0 ∧
      sleepDrainIter β_drain p₀ n < pWakeD μ_rested α_s α_d d_ext) ∧
    (∀ p_s d_ext : ℝ, p_s < pWakeD μ_rested α_s α_d d_ext →
      let μ_e := muEff μ_rested α_s α_d p_s d_ext
      0 < μ_e ∧
      (HasDerivAt (radialRate μ_e g s) (2 * μ_e) 0 ∧ 0 < 2 * μ_e) ∧
      (0 < (3 / 4 : ℝ) * rhoFold g s ∧
        (3 / 4 : ℝ) * rhoFold g s < 2 * rhoFold g s ∧
        2 * rhoFold g s < rhoPlus μ_e g s ∧
        0 < rhoPlus μ_e g s ∧
        rhoMinus μ_e g s < 0 ∧
        HasDerivAt (radialRate μ_e g s) (-2 * rhoPlus μ_e g s * Real.sqrt (g ^ 2 + 4 * μ_e * s))
          (rhoPlus μ_e g s) ∧
        -2 * rhoPlus μ_e g s * Real.sqrt (g ^ 2 + 4 * μ_e * s) < 0) ∧
      (∀ (ρ_seed ρ₀ : ℝ) (ρ : ℝ → ℝ),
        0 < ρ_seed →
        (∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ_e g s (ρ t)) (Set.Ici 0) t) →
        ρ 0 = ignitionSeed ρ_seed ρ₀ →
        (∃ r_rate : ℝ, 0 < r_rate ∧
          ∀ t, 0 ≤ t → |ρ t - rhoPlus μ_e g s| ≤
            |ρ 0 - rhoPlus μ_e g s| * Real.exp (-(r_rate * t))) ∧
        Tendsto ρ atTop (𝓝 (rhoPlus μ_e g s)) ∧
        ∃ T : ℝ, 0 ≤ T ∧ ∀ t : ℝ, T ≤ t → (3 / 4 : ℝ) * rhoFold g s < ρ t) ∧
      (∀ (ω c : ℝ) (st : ℝ → State 1),
        (∀ t, 0 ≤ t →
          HasDerivWithinAt (fun τ => cart (st τ 0))
            (slCanonFlow zeroC (fun _ => ω) (fun _ => c) (fun _ => μ_e) (fun _ => g) (fun _ => s)
              (st t) 0)
            (Set.Ici 0) t) →
        0 < ((st 0 0).amp : ℝ) →
        Tendsto (fun t => ((st t 0).amp : ℝ)) atTop (𝓝 (Real.sqrt (rhoPlus μ_e g s))) ∧
        ∃ T : ℝ, 0 ≤ T ∧ ∀ t : ℝ, T ≤ t → (3 / 4 : ℝ) * rhoFold g s < ((st t 0).amp : ℝ) ^ 2)) ∧
    (rhoFold 2 1 = 1 ∧
      ∀ p_init ∈ Set.Icc (0 : ℝ) 1,
        sleepDrainIter (7 / 50) p_init 6 < pWakeD (7 / 20) (7 / 4) (11 / 20) 0 ∧
        sleepDrainIter (7 / 50) p_init 8 = 0) := by
  have hα_pos : 0 < α_s := alpha_s_pos hs hμ hαs
  refine ⟨fun ρ_seed => ⟨ignitionSeed_monotone ρ_seed, fun hseed ρ =>
      ⟨le_max_right ρ ρ_seed, lt_of_lt_of_le hseed (le_max_right ρ ρ_seed)⟩⟩,
    fun n => ⟨sleepDrainIter_eq hβ hp₀ n, sleepDrainIter_antitone_step hβ hp₀ n⟩,
    fun d_ext n hd hn => ?_, fun p_s d_ext hp => ?_, ?_⟩
  · have hz := sleepDrainIter_zero_after_ceil hβ hp₀ hn
    have hpw : 0 < pWakeD μ_rested α_s α_d d_ext := by
      unfold pWakeD
      exact div_pos (by nlinarith) hα_pos
    exact ⟨hz, by rw [hz]; exact hpw⟩
  · dsimp only
    set μ_e := muEff μ_rested α_s α_d p_s d_ext
    have hμ_pos : 0 < μ_e := muEff_pos_of_lt_pWakeD hs hμ hαs hp
    obtain ⟨h34_pos, h34_lt2, h2_lt_rp, hrm_neg, hD⟩ := rhoPlus_gt_two_rhoFold hs hg hμ_pos
    have hrp_pos : 0 < rhoPlus μ_e g s := PacemakerCycle.rhoPlus_pos hs (Or.inl hμ_pos)
    have h34_lt_rp : (3 / 4 : ℝ) * rhoFold g s < rhoPlus μ_e g s := lt_trans h34_lt2 h2_lt_rp
    refine ⟨hμ_pos, ⟨PacemakerCycle.radial_deriv_at_zero μ_e g s, by linarith⟩,
      ⟨h34_pos, h34_lt2, h2_lt_rp, hrp_pos, hrm_neg, PacemakerCycle.radial_deriv_at_plus hs hD.le,
        PacemakerCycle.cycle_linearly_stable hs hD (Or.inl hμ_pos)⟩,
      fun ρ_seed ρ₀ ρ hseed hρ hρ0 => ?_, fun ω c st hw h0 => ?_⟩
    · have h0_pos : 0 < ρ 0 := by
        rw [hρ0]; exact lt_of_lt_of_le hseed (le_max_right ρ₀ ρ_seed)
      have hm : rhoMinus μ_e g s < ρ 0 := lt_trans hrm_neg h0_pos
      obtain ⟨hrate, hbd⟩ := PacemakerCycle.radial_attracts_plus hs hD hrp_pos hρ h0_pos hm
      have hlim : Tendsto ρ atTop (𝓝 (rhoPlus μ_e g s)) :=
        PacemakerCycle.tendsto_of_exp_bound hrate hbd
      have hε : 0 < rhoPlus μ_e g s - (3 / 4 : ℝ) * rhoFold g s := sub_pos.mpr h34_lt_rp
      obtain ⟨T₀, hT₀⟩ := Metric.tendsto_atTop.mp hlim _ hε
      refine ⟨⟨_, hrate, hbd⟩, hlim, max 0 T₀, le_max_left 0 T₀, fun t ht => ?_⟩
      have ht' := hT₀ t (le_trans (le_max_right 0 T₀) ht)
      rw [Real.dist_eq] at ht'
      linarith [(abs_lt.mp ht').1]
    · have hm : rhoMinus μ_e g s < ((st 0 0).amp : ℝ) ^ 2 := lt_trans hrm_neg (pow_pos h0 2)
      have hcyc := PacemakerCycle.quintic_cycle_attracts zeroC (fun _ => ω) (fun _ => c)
        (fun _ => μ_e) (fun _ => g) (fun _ => s) 0 (fun _ => rfl) hs hD hrp_pos st hw h0 hm
      have hlim_sq : Tendsto (fun t => ((st t 0).amp : ℝ) ^ 2) atTop (𝓝 (rhoPlus μ_e g s)) := by
        have hsq := hcyc.2.pow 2
        rwa [Real.sq_sqrt hrp_pos.le] at hsq
      have hε : 0 < rhoPlus μ_e g s - (3 / 4 : ℝ) * rhoFold g s := sub_pos.mpr h34_lt_rp
      obtain ⟨T₀, hT₀⟩ := Metric.tendsto_atTop.mp hlim_sq _ hε
      refine ⟨hcyc.2, max 0 T₀, le_max_left 0 T₀, fun t ht => ?_⟩
      have ht' := hT₀ t (le_trans (le_max_right 0 T₀) ht)
      rw [Real.dist_eq] at ht'
      linarith [(abs_lt.mp ht').1]
  · refine ⟨by unfold rhoFold; norm_num, fun p_init hp_init => ?_⟩
    rw [sleepDrainIter_eq (by norm_num) hp_init.1 6, sleepDrainIter_eq (by norm_num) hp_init.1 8]
    unfold pWakeD
    have hp1 := hp_init.2
    constructor
    · refine max_lt (by norm_num) ?_
      linarith
    · exact max_eq_left (by linarith)

end SpontaneousWakeLiveness

/-! ============================================================================
    SECTION 5 — EXACT RUNTIME GATE INVARIANCE, NON-TAUTOLOGICAL `shouldSpeak`,
    `reflectDrive` & `Ω > 0` ADLER SENSORY ENTRAINMENT
    ============================================================================ -/

section GateBoundsAndAdler

lemma clamp01_mem_Icc (x : ℝ) : clamp01 x ∈ Set.Icc (0 : ℝ) 1 := by
  unfold clamp01
  refine ⟨le_max_left 0 (min 1 x), max_le (by norm_num) (min_le_left 1 x)⟩

lemma runtimeSleepPressureRollout_mem_Icc {p₀ : ℝ} (hp₀ : p₀ ∈ Set.Icc (0 : ℝ) 1)
    (isSleeping : ℕ → Bool) (fload fent sdrv : ℕ → ℝ) :
    ∀ t : ℕ, runtimeSleepPressureRollout p₀ isSleeping fload fent sdrv t ∈ Set.Icc (0 : ℝ) 1
  | 0 => hp₀
  | t + 1 => by
    unfold runtimeSleepPressureRollout runtimeSleepPressureStep
    split_ifs
    · exact clamp01_mem_Icc _
    · exact clamp01_mem_Icc _

lemma wakePressureNext_bounds {p_s fload fent sdrv : ℝ}
    (hp : p_s ∈ Set.Icc (0 : ℝ) 1) (hfl : 0 ≤ fload) (hfe : 0 ≤ fent) :
    wakePressureNext p_s fload fent sdrv ∈ Set.Icc (0 : ℝ) 1 ∧
    p_s - 1 / 125 ≤ wakePressureNext p_s fload fent sdrv := by
  refine ⟨clamp01_mem_Icc _, ?_⟩
  unfold wakePressureNext clamp01
  dsimp only
  have hd : max 0 (min 1 sdrv) ∈ Set.Icc (0 : ℝ) 1 := clamp01_mem_Icc sdrv
  have harg : p_s - 1 / 125 ≤
      p_s + (9 / 200 : ℝ) * fload + (1 / 40 : ℝ) * fent +
        (3 / 200 : ℝ) * (1 - max 0 (min 1 sdrv)) - (1 / 125 : ℝ) * max 0 (min 1 sdrv) := by
    nlinarith [hd.1, hd.2]
  have hle1 : p_s - 1 / 125 ≤ 1 := by linarith [hp.2]
  exact le_trans (le_min hle1 harg) (le_max_right 0 _)

lemma wakePressureNext_max_decrease_attained {p_s : ℝ} (hp : p_s ∈ Set.Icc (1 / 125 : ℝ) 1) :
    wakePressureNext p_s 0 0 1 = p_s - 1 / 125 := by
  unfold wakePressureNext clamp01
  dsimp only
  have hd : max (0 : ℝ) (min 1 1) = 1 := by norm_num
  rw [hd]
  have hsimp : p_s + (9 / 200 : ℝ) * 0 + (1 / 40 : ℝ) * 0 +
      (3 / 200 : ℝ) * (1 - 1) - (1 / 125 : ℝ) * 1 = p_s - 1 / 125 := by ring
  rw [hsimp, min_eq_right (by linarith [hp.2]), max_eq_right (by linarith [hp.1])]

lemma runtimeSleepPressureRollout_sleep_eq_drain {p₀ : ℝ} (hp₀ : p₀ ∈ Set.Icc (0 : ℝ) 1)
    (fload fent sdrv : ℕ → ℝ) :
    ∀ n : ℕ, runtimeSleepPressureRollout p₀ (fun _ => true) fload fent sdrv n =
      sleepDrainIter (7 / 50) p₀ n
  | 0 => rfl
  | n + 1 => by
    have ih := runtimeSleepPressureRollout_sleep_eq_drain hp₀ fload fent sdrv n
    have hmem : sleepDrainIter (7 / 50) p₀ n ∈ Set.Icc (0 : ℝ) 1 := by
      rw [← ih]
      exact runtimeSleepPressureRollout_mem_Icc hp₀ (fun _ => true) fload fent sdrv n
    simp only [runtimeSleepPressureRollout, runtimeSleepPressureStep, ↓reduceIte, ih,
      sleepPressureDrain, clamp01, sleepDrainIter, sleepDrainStep]
    rw [min_eq_right (by linarith [hmem.2])]

lemma reflectDrive_mem_Icc_and_sleep_zero (isSleeping : Bool) (surp lfrust cv : ℝ) :
    reflectDrive isSleeping surp lfrust cv ∈ Set.Icc (0 : ℝ) 2 ∧
    reflectDrive true surp lfrust cv = 0 := by
  refine ⟨?_, by simp [reflectDrive]⟩
  unfold reflectDrive
  split_ifs
  · exact ⟨le_rfl, by norm_num⟩
  · exact ⟨le_max_left 0 _, max_le (by norm_num) (min_le_left 2 _)⟩

lemma logisticSigmoid_mem_Ioo (x : ℝ) :
    0 < logisticSigmoid x ∧ logisticSigmoid x < 1 := by
  unfold logisticSigmoid
  have he : 0 < Real.exp (-x) := Real.exp_pos (-x)
  refine ⟨div_pos zero_lt_one (by linarith), ?_⟩
  rw [div_lt_one (by linarith)]
  linarith

/-- Non-vacuous `[0, 1]` membership of `gSpeakDrive` (NO outer `clamp01`!):
genuinely combines `logisticSigmoid_mem_Ioo` (`0 < σ < 1`) and `clamp01_mem_Icc` (`amp_gate ∈ [0, 1]`). -/
lemma gSpeakDrive_mem_Icc (isSleeping stewardshipHalted : Bool) (ccoh bg ctens rho g s : ℝ) :
    gSpeakDrive isSleeping stewardshipHalted ccoh bg ctens rho g s ∈ Set.Icc (0 : ℝ) 1 ∧
    gSpeakDrive isSleeping stewardshipHalted ccoh bg ctens rho g s < 1 := by
  unfold gSpeakDrive
  split_ifs
  · exact ⟨⟨le_rfl, zero_le_one⟩, zero_lt_one⟩
  · dsimp only
    set raw := min 30 (max (-30) ((16 / 5 : ℝ) * (min 2 (ccoh + (3 / 25 : ℝ) * bg) +
        (13 / 20 : ℝ) * ctens - 11 / 20)))
    obtain ⟨hsig0, hsig1⟩ := logisticSigmoid_mem_Ioo raw
    obtain ⟨hamp0, hamp1⟩ := clamp01_mem_Icc (rho / rhoFold g s)
    have hnn : 0 ≤ logisticSigmoid raw * clamp01 (rho / rhoFold g s) := mul_nonneg hsig0.le hamp0
    have hlt1 : logisticSigmoid raw * clamp01 (rho / rhoFold g s) < 1 := by nlinarith
    exact ⟨⟨hnn, hlt1.le⟩, hlt1⟩

lemma gSpeakDrive_silenced (isSleeping stewardshipHalted : Bool) (ccoh bg ctens rho g s : ℝ)
    (hsil : isSleeping = true ∨ stewardshipHalted = true) :
    gSpeakDrive isSleeping stewardshipHalted ccoh bg ctens rho g s = 0 := by
  unfold gSpeakDrive
  rw [if_pos hsil]

/-- **HEADLINE THEOREM 4 — Exact Runtime Gate Bounds, Non-Tautological Speech Silencing,
and `Ω > 0` Adler Sensory Entrainment vs. Free-Running Intrinsic Cogitation:**
- Exact runtime `runtimeSleepPressureRollout` preserves `[0, 1]` forward-invariantly,
  `wakePressureNext` decreases by at most `1 / 125` (attaining `p_s - 1 / 125` at
  `fload = fent = 0, sdrv = 1` on `[1/125, 1]`), and `sleepPressureDrain` reaches
  `< pWakeD (7/20) (7/4) (11/20) 0 = 1/5` by step `6` and `= 0` by step `8` from any `p₀ ∈ [0, 1]`,
- exact runtime `reflectDrive ∈ [0, 2]` with `isSleeping = true → reflectDrive = 0`,
- exact runtime `gSpeakDrive` (with NO outer `clamp01`, derived from `logisticSigmoid ∈ (0, 1)`
  and `amp_gate ∈ [0, 1]`) lies in `[0, 1)` unconditionally, vanishes whenever
  `isSleeping = true ∨ stewardshipHalted = true`, and genuinely implies `¬ shouldSpeak` via
  `0 < 29 / 50`,
- parameterized by external drive frequency `Ω > 0` (`φ_ext(t) = Ω t`) and `d_ext`-dependent
  cycle frequency `ω_eff = omegaEff ω₀ c μ_rested g s α_s α_d p_s d_ext`,
  `PacemakerCycle.adler_locks_iff` and `PacemakerCycle.locked_onsets` prove Adler locking iff
  `|ω_eff - Ω| ≤ κ * d_ext` with drive-matched onset period `2π / Ω`, while silence (`d_ext = 0`)
  reverts cleanly to free-running intrinsic frequency `ω_eff₀` (`cycle_orbit` & `cycle_periodic`). -/
theorem pacemaker_homeostasis_gate_bounds_and_adler_entrainment :
    (∀ (p₀ : ℝ) (isSl : ℕ → Bool) (fload fent sdrv : ℕ → ℝ),
      p₀ ∈ Set.Icc (0 : ℝ) 1 →
      (∀ t : ℕ, runtimeSleepPressureRollout p₀ isSl fload fent sdrv t ∈ Set.Icc (0 : ℝ) 1) ∧
      (∀ fl fe sd : ℝ, 0 ≤ fl → 0 ≤ fe →
        wakePressureNext p₀ fl fe sd ∈ Set.Icc (0 : ℝ) 1 ∧
        p₀ - 1 / 125 ≤ wakePressureNext p₀ fl fe sd) ∧
      (1 / 125 ≤ p₀ → wakePressureNext p₀ 0 0 1 = p₀ - 1 / 125) ∧
      (runtimeSleepPressureRollout p₀ (fun _ => true) fload fent sdrv 6 <
          pWakeD (7 / 20) (7 / 4) (11 / 20) 0 ∧
        runtimeSleepPressureRollout p₀ (fun _ => true) fload fent sdrv 8 = 0)) ∧
    (∀ (isSl : Bool) (surp lfrust cv : ℝ),
      reflectDrive isSl surp lfrust cv ∈ Set.Icc (0 : ℝ) 2 ∧
      reflectDrive true surp lfrust cv = 0) ∧
    (∀ (isSl halt : Bool) (cd : ℕ) (ccoh bg ctens rho g s : ℝ),
      gSpeakDrive isSl halt ccoh bg ctens rho g s ∈ Set.Icc (0 : ℝ) 1 ∧
      gSpeakDrive isSl halt ccoh bg ctens rho g s < 1 ∧
      ((isSl = true ∨ halt = true) →
        gSpeakDrive isSl halt ccoh bg ctens rho g s = 0 ∧
        ¬ shouldSpeak isSl halt cd ccoh bg ctens rho g s)) ∧
    (∀ (ω₀ c μ_rested g s α_s α_d p_s κ d_ext Ω : ℝ),
      0 < κ → 0 < d_ext → 0 < Ω →
      let ω_eff := omegaEff ω₀ c μ_rested g s α_s α_d p_s d_ext
      ((∃ ψ, adlerField (ω_eff - Ω) (κ * d_ext) ψ = 0) ↔ |ω_eff - Ω| ≤ κ * d_ext) ∧
      (∀ ψ : ℝ → ℝ, |ω_eff - Ω| ≤ κ * d_ext →
        ψ 0 = Real.arcsin ((ω_eff - Ω) / (κ * d_ext)) →
        (∀ t, 0 ≤ t → HasDerivWithinAt ψ (adlerField (ω_eff - Ω) (κ * d_ext) (ψ t)) (Set.Ici 0) t) →
        ∀ t, 0 ≤ t →
          Ω * (t + 2 * Real.pi / Ω) + ψ (t + 2 * Real.pi / Ω) = (Ω * t + ψ t) + 2 * Real.pi)) ∧
    (∀ (ω₀ c μ_rested g s α_s α_d p_s κ Ω φ₀ : ℝ),
      0 < s →
      0 ≤ g ^ 2 + 4 * muEff μ_rested α_s α_d p_s 0 * s →
      (0 < muEff μ_rested α_s α_d p_s 0 ∨ 0 < g) →
      let μ₀ := muEff μ_rested α_s α_d p_s 0
      let ω_eff₀ := omegaEff ω₀ c μ_rested g s α_s α_d p_s 0
      (∀ ψ : ℝ, adlerField (ω_eff₀ - Ω) (κ * 0) ψ = ω_eff₀ - Ω) ∧
      (∀ (ψ : ℝ → ℝ) (t : ℝ), 0 ≤ t →
        (∀ τ, 0 ≤ τ →
          HasDerivWithinAt ψ (adlerField (ω_eff₀ - Ω) (κ * 0) (ψ τ)) (Set.Ici 0) τ) →
        HasDerivWithinAt (fun τ => Ω * τ + ψ τ) ω_eff₀ (Set.Ici 0) t) ∧
      (∀ t : ℝ,
        HasDerivAt (fun τ => cart (cycleOsc ω₀ c (rhoPlus μ₀ g s) φ₀ τ))
          (slCanonFlow zeroC (fun _ => ω₀) (fun _ => c) (fun _ => μ₀) (fun _ => g) (fun _ => s)
            (fun _ : Fin 1 => cycleOsc ω₀ c (rhoPlus μ₀ g s) φ₀ t) 0) t) ∧
      (ω_eff₀ ≠ 0 →
        Function.Periodic (cycleOsc ω₀ c (rhoPlus μ₀ g s) φ₀) (2 * Real.pi / |ω_eff₀|))) := by
  refine ⟨fun p₀ isSl fload fent sdrv hp₀ => ?_,
    fun isSl surp lfrust cv => reflectDrive_mem_Icc_and_sleep_zero isSl surp lfrust cv,
    fun isSl halt cd ccoh bg ctens rho g s => ?_,
    fun ω₀ c μ_rested g s α_s α_d p_s κ d_ext Ω hκ hd hΩ => ?_,
    fun ω₀ c μ_rested g s α_s α_d p_s κ Ω φ₀ hs hD hcase => ?_⟩
  · refine ⟨runtimeSleepPressureRollout_mem_Icc hp₀ isSl fload fent sdrv,
      fun fl fe sd hfl hfe => wakePressureNext_bounds hp₀ hfl hfe,
      fun hlo => wakePressureNext_max_decrease_attained ⟨hlo, hp₀.2⟩, ?_⟩
    rw [runtimeSleepPressureRollout_sleep_eq_drain hp₀ fload fent sdrv 6,
      runtimeSleepPressureRollout_sleep_eq_drain hp₀ fload fent sdrv 8,
      sleepDrainIter_eq (by norm_num) hp₀.1 6,
      sleepDrainIter_eq (by norm_num) hp₀.1 8]
    unfold pWakeD
    have hp1 := hp₀.2
    exact ⟨max_lt (by norm_num) (by linarith), max_eq_left (by linarith)⟩
  · obtain ⟨hmem, hlt1⟩ := gSpeakDrive_mem_Icc isSl halt ccoh bg ctens rho g s
    refine ⟨hmem, hlt1, fun hsil => ?_⟩
    have hz := gSpeakDrive_silenced isSl halt ccoh bg ctens rho g s hsil
    refine ⟨hz, fun hsp => ?_⟩
    have hge : (29 / 50 : ℝ) ≤ gSpeakDrive isSl halt ccoh bg ctens rho g s := hsp.2
    linarith
  · dsimp only
    have hκeff : 0 < κ * d_ext := mul_pos hκ hd
    exact ⟨PacemakerCycle.adler_locks_iff hκeff,
      fun ψ hΔ h0 hψ t ht => PacemakerCycle.locked_onsets hκeff hΔ hΩ h0 hψ ht⟩
  · dsimp only
    refine ⟨fun ψ => by simp [adlerField], fun ψ t ht hψ => ?_,
      fun t => PacemakerCycle.cycle_orbit hs hD hcase φ₀ t,
      fun hne => PacemakerCycle.cycle_periodic hne φ₀⟩
    have hlin : HasDerivWithinAt (fun τ : ℝ => Ω * τ) Ω (Set.Ici 0) t := by
      have h := ((hasDerivAt_id' t).const_mul Ω).hasDerivWithinAt (s := Set.Ici 0)
      simpa using h
    have hsum := hlin.add (hψ t ht)
    convert hsum using 1
    simp [adlerField]

end GateBoundsAndAdler

/-! ============================================================================
    REGISTERED RUNG-0 `NodeMeta` RECORDS
    (3 PURE `spine_law_strict` `.rooted` NODES + 4 `.mathematics` HEADLINE NODES)
    ============================================================================ -/

def node_pacemaker_homeostasis_hysteresis_radial_equilibria_strict : NodeMeta :=
  { decl := ``pacemaker_homeostasis_hysteresis_radial_equilibria_strict,
    rung := 0, kind := .proven, root := .rooted,
    title := "ROOTING HOMEOSTATIC HYSTERESIS WINDOW EQUILIBRIA: for pWakeD < p_s < pFoldD (any d_ext), PacemakerCycle.radialRate vanishes at exactly 0 (Sleep), rhoMinus (barrier), and rhoPlus (Wake)",
    paper := "UnifiedPacemakerHomeostasis.lean; PacemakerCycle.lean; SpineStuartLandau.lean" }

def node_pacemaker_homeostasis_fold_radial_neg_strict : NodeMeta :=
  { decl := ``pacemaker_homeostasis_fold_radial_neg_strict,
    rung := 0, kind := .proven, root := .rooted,
    title := "ROOTING HOMEOSTATIC FOLD COLLAPSE SIGN: for p_s > pFoldD (any d_ext) and every rho > 0, PacemakerCycle.radialRate (muEff ...) g s rho < 0 strictly",
    paper := "UnifiedPacemakerHomeostasis.lean; PacemakerCycle.lean; SpineStuartLandau.lean" }

def node_pacemaker_homeostasis_wake_cycle_orbit_strict : NodeMeta :=
  { decl := ``pacemaker_homeostasis_wake_cycle_orbit_strict,
    rung := 0, kind := .proven, root := .rooted,
    title := "ROOTING HOMEOSTATIC WAKE LIMIT-CYCLE ORBIT: once sleep pressure is below pWakeD (any d_ext), cycleOsc at radius sqrt(rhoPlus) is an exact slCanonFlow limit-cycle orbit",
    paper := "UnifiedPacemakerHomeostasis.lean; PacemakerCycle.lean; SpineStuartLandau.lean" }

def node_pacemaker_homeostasis_hysteresis_window : NodeMeta :=
  { decl := ``pacemaker_homeostasis_hysteresis_window,
    rung := 0, kind := .proven, root := .mathematics,
    title := "PACEMAKER HOMEOSTASIS d_ext-DEPENDENT QUINTIC HYSTERESIS, FOLD ACCESSIBILITY & WAKE-LOCK: proves sleep-fold accessibility on [0,1] iff d_ext < (alpha_s - mu_rested - g^2/(4*s))/alpha_d (runtime 8/11), 0 < pWakeD < pFoldD < 1 with width g^2/(4*s*alpha_s) (runtime 4/7), PacemakerCycle.quintic_bistable & quintic_hysteresis on (pWakeD, pFoldD), and high-arousal wake-lock for d_ext > 8/11 (including d_ext = 1)",
    paper := "UnifiedPacemakerHomeostasis.lean; PacemakerCycle.lean" }

def node_pacemaker_homeostasis_sleep_fold_collapse : NodeMeta :=
  { decl := ``pacemaker_homeostasis_sleep_fold_collapse,
    rung := 0, kind := .proven, root := .mathematics,
    title := "PACEMAKER HOMEOSTASIS d_ext-DEPENDENT SLEEP FOLD COLLAPSE: for p_s > pFoldD (any d_ext), muEff < -g^2/(4*s), radialRate < 0 for all rho > 0, and PacemakerCycle.below_fold_rests proves exponential collapse rho(t) <= rho(0) exp(-2 gamma t) -> 0 (and slCanonFlow amplitude -> 0)",
    paper := "UnifiedPacemakerHomeostasis.lean; PacemakerCycle.lean" }

def node_pacemaker_homeostasis_spontaneous_wake_and_liveness : NodeMeta :=
  { decl := ``pacemaker_homeostasis_spontaneous_wake_and_liveness,
    rung := 0, kind := .proven, root := .mathematics,
    title := "PACEMAKER HOMEOSTASIS SCALE-INVARIANT rhoFold SPONTANEOUS WAKE & FINITE-TIME CROSSING LIVENESS: monotone sleep drain reaches 0 < pWakeD in <= ceil(p_0/beta_drain) steps (runtime beta=7/50: < 1/5 by step 6, 0 by step 8 for all p_0 in [0,1]); for all g>0, s>0 and p_s < pWakeD, rhoPlus > 2*rhoFold > (3/4)*rhoFold > 0, and from monotone ignitionSeed rho_seed rho_0 >= rho_seed > 0, PacemakerCycle.radial_attracts_plus guarantees finite-time crossing rho(t) > (3/4)*rhoFold (zero sleep deadlock)",
    paper := "UnifiedPacemakerHomeostasis.lean; PacemakerCycle.lean" }

def node_pacemaker_homeostasis_gate_bounds_and_adler_entrainment : NodeMeta :=
  { decl := ``pacemaker_homeostasis_gate_bounds_and_adler_entrainment,
    rung := 0, kind := .proven, root := .mathematics,
    title := "PACEMAKER HOMEOSTASIS EXACT RUNTIME GATES, NON-TAUTOLOGICAL SPEECH SILENCING & OMEGA > 0 ADLER ENTRAINMENT: proves [0,1] invariance and sharp -1/125 wake decrease of wakePressureNext, sleepPressureDrain <= 6/8-step reset, reflectDrive in [0,2], non-vacuous gSpeakDrive in [0,1) via logisticSigmoid_mem_Ioo forcing non-tautological not shouldSpeak from 0 < 29/50, and Omega > 0 Adler entrainment with d_ext-dependent omega_eff (PacemakerCycle.adler_locks_iff & locked_onsets) reverting at d_ext = 0 to free-running intrinsic frequency",
    paper := "UnifiedPacemakerHomeostasis.lean; PacemakerCycle.lean",
    imports := ["Adler phase reduction of a weakly forced Stuart-Landau unit (carried from PacemakerCycle.lean)"] }

end Foundation.Rung0.UnifiedPacemakerHomeostasis
