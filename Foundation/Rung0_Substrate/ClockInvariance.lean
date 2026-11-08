/-
Rung 0 (a substrate design, stated over its own representation) — WHY THE CLOCKS CHANGE NO DECISION: THE SURE LINE
TAKES TWO REWARDS WHATEVER THEIR AGES, A WINDOW IN THE SLOT'S OWN GAP SEES ONLY THE RATIO OF TWO STRETCHES, AND THE
SURPRISE LEAK IN TIME CLOSES THE EVIDENCE GATE AT DEPTH.

DESIGN 11.211 (a): cycle "clock" ages the organism's elapsed time by one uniform cycle per item (35 TU) while the
substrate, the bells and the writes run as built (a rewarded item 35 TU, a failed one 19, an evaluation 17). At 32
back on seed 105 it equals the as-built run (FCX, d385's arm) in every field but wall seconds, although every reader
of the elapsed clock sees other values (d1211/probe_clock.py). In FCX's arm the elapsed clock enters through three
mechanisms, and each turns a time into a decision through a threshold:

* first_sure (d362): a reward moves the confidence `c ↦ (1 - r) c + r` at the rate `r = CONF + (sure - CONF)(1 - ρ)`,
  `ρ ∈ [0, 1]` the slot's reward trace, which decays with the age of its last reward. With CONF = 3/10 and sure =
  PROTECT_ABOVE = 2/5 the rate lies in [3/10, 2/5]. The confidence reaches the dynamics only through `c ≥ 2/5`
  (protect "chance" cuts a failure fully or not at all; the sibling search asks for a sure slot).
* the recency window (11.103, 11.146): a reward of age `a` is recent while `a < N p`, `p` the slot's usual gap
  (CueTimeWindow).
* the surprise leak (d366): before each outcome the surprise decays by `λ = e^{-dt/τ}`, `dt` the elapsed time since the
  slot's last outcome and `τ` eight presentations (264 TU as built). A failure then sets `s ↦ (4/5) s + c` (`c` the
  confidence before it), a reward `s ↦ 0`, and the gate opens (a split or a revision) at `s ≥ 6/5`
  (ConfidenceSurpriseGate, HomeGatedFailure).

WHAT IS PROVEN (kernel-checked; Mathlib and the canon CueTimeWindow; no new axiom, no sorry):
* THE SURE LINE. `sure_rate_mem`: the first_sure rate lies in [3/10, 2/5]. `one_reward_sure_iff`: from no confidence,
  one reward makes a slot sure exactly when its trace is empty (`ρ = 0`). `two_rewards_sure`: from any `c ≥ 0`, two
  rewards at rates of at least 3/10 give at least 51/100 > 2/5, whatever the ages behind the rates.
* A STRETCH OF TIME SEEN THROUGH THE SLOT'S OWN GAP. `est_stretch_le`, `est_stretch_ge`: if the start and every gap
  are multiplied by factors in `[m, M]`, the usual gap is multiplied by a factor in `[m, M]`. `recent_robust`,
  `stale_robust`: a reward whose age is below `N p · m / M` stays recent, and one at least `N p · M / m` stays stale,
  under any such stretch of its age and gaps (CueTimeWindow's `recent_stretch` is the case `m = M`). The clock arm's
  stretches are 1 (rewarded items), 35/19 (failed) and 35/17 (evaluations): `clock_margins`.
* THE LEAK IN TIME CLOSES THE GATE. `closed_step`: with `ρ λ θ + c ≤ θ` and `c < θ`, a failure keeps `s < θ`.
  `never_opens`: through any run of failures whose leaks and confidences satisfy this, from `s₀ < θ`, the gate never
  opens. `organism_closed`: with the organism's `ρ = 4/5`, `θ = 6/5` and any confidences in `[0, 1]` (whatever the home
  gains), leaks `λ ≤ 5/24` keep the gate shut for ever. `closed_line_exact`: the line is exact: at a constant leak
  `λ > 5/24`, a slot of full confidence whose failures are foreign (its confidence kept) eventually opens.
  `leak_of_interval`: `e^{-dt/τ} ≤ 5/24` once `dt ≥ 2τ`. `depth32_closed`: as built (`τ = 264` TU) a slot's own cue
  comes once per 33-item sequence at 32 back, each training item at least 19 TU, so `dt ≥ 627 ≥ 2τ` and the gate
  cannot open.
* `two_failures_leak`, `organism_two_failures_leak`: HomeGatedFailure's trial-indexed crossing needs the leak small:
  two foreign failures from `c` charge `(1 + (4/5) λ) c`, which reaches 6/5 at `c = 1` exactly when `λ ≥ 1/4`.

SCOPE (what is NOT shown): one slot; rates, gaps, ages, intervals and home gains are given, not drawn. That a slot's
outcomes at 32 back come only at its own cue's presentations is an assumption (the lit address can also bring it an
outcome of another cue, `outcome_lit_other`). That no threshold is crossed in a particular run is the experiment's
finding (DESIGN 11.211), not a theorem: the module shows where the margins are, not that a run stays inside them.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CueTimeWindow

namespace Foundation.Rung0.ClockInvariance

open Foundation.Meta Foundation.Rung0.CueTimeWindow

/-! ## The sure line (first_sure) -/

/-- The first_sure rate for a reward trace `ρ`: `CONF + (sure - CONF)(1 - ρ)` with CONF = 3/10, sure = 2/5. -/
noncomputable def sureRate (ρ : ℝ) : ℝ := 3 / 10 + (2 / 5 - 3 / 10) * (1 - ρ)

/-- A reward at rate `r`: `c ↦ (1 - r) c + r`. -/
def reward (r c : ℝ) : ℝ := (1 - r) * c + r

/-- The first_sure rate lies between CONF_RATE and the sure line. -/
theorem sure_rate_mem {ρ : ℝ} (h0 : 0 ≤ ρ) (h1 : ρ ≤ 1) : 3 / 10 ≤ sureRate ρ ∧ sureRate ρ ≤ 2 / 5 := by
  unfold sureRate; constructor <;> linarith

/-- **ONE REWARD.** From no confidence, one reward makes a slot sure exactly when its reward trace is empty. -/
theorem one_reward_sure_iff {ρ : ℝ} (h0 : 0 ≤ ρ) : 2 / 5 ≤ reward (sureRate ρ) 0 ↔ ρ = 0 := by
  unfold reward sureRate
  constructor
  · intro h; linarith
  · intro h; subst h; norm_num

/-- **TWO REWARDS.** From any `c ≥ 0`, two rewards at rates of at least 3/10 (at most 1) leave the confidence at least
51/100, above the sure line 2/5, whatever the ages that set the rates. -/
theorem two_rewards_sure {c r₁ r₂ : ℝ} (hc : 0 ≤ c) (h₁ : 3 / 10 ≤ r₁) (h₁' : r₁ ≤ 1) (h₂ : 3 / 10 ≤ r₂)
    (h₂' : r₂ ≤ 1) : 51 / 100 ≤ reward r₂ (reward r₁ c) := by
  unfold reward
  have hx : 3 / 10 ≤ (1 - r₁) * c + r₁ := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr h₂') (sub_nonneg.mpr hx)]

/-- The organism's sure line holds after two first_sure rewards, whatever the traces. -/
theorem two_first_sure_rewards {c ρ₁ ρ₂ : ℝ} (hc : 0 ≤ c) (h₁ : 0 ≤ ρ₁) (h₁' : ρ₁ ≤ 1) (h₂ : 0 ≤ ρ₂)
    (h₂' : ρ₂ ≤ 1) : 2 / 5 < reward (sureRate ρ₂) (reward (sureRate ρ₁) c) := by
  have a := sure_rate_mem h₁ h₁'
  have b := sure_rate_mem h₂ h₂'
  have := two_rewards_sure hc a.1 (by linarith [a.2]) b.1 (by linarith [b.2])
  linarith

/-! ## A stretch of time seen through the slot's own gap -/

/-- **THE USUAL GAP UNDER A STRETCH, ABOVE.** If the start and every gap are stretched by at most `M`, so is the
usual gap. -/
theorem est_stretch_le {r p₀ p₀' M : ℝ} {gs gs' : ℕ → ℝ} (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (hp : p₀' ≤ M * p₀)
    (hg : ∀ k, gs' k ≤ M * gs k) (n : ℕ) : est r p₀' gs' n ≤ M * est r p₀ gs n := by
  induction n with
  | zero => simpa [est] using hp
  | succ n ih =>
    simp only [est]; rw [update_eq, update_eq]
    nlinarith [mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr hr1), mul_le_mul_of_nonneg_left (hg n) hr0]

/-- **... AND BELOW.** If the start and every gap are stretched by at least `m`, so is the usual gap. -/
theorem est_stretch_ge {r p₀ p₀' m : ℝ} {gs gs' : ℕ → ℝ} (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (hp : m * p₀ ≤ p₀')
    (hg : ∀ k, m * gs k ≤ gs' k) (n : ℕ) : m * est r p₀ gs n ≤ est r p₀' gs' n := by
  induction n with
  | zero => simpa [est] using hp
  | succ n ih =>
    simp only [est]; rw [update_eq, update_eq]
    nlinarith [mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr hr1), mul_le_mul_of_nonneg_left (hg n) hr0]

/-- **A RECENT REWARD STAYS RECENT** under any stretch of its age (by at most `M`) and of the gaps (by at least
`m`), if its age was below `N p · m / M`. -/
theorem recent_robust {N r p₀ p₀' a a' m M : ℝ} {gs gs' : ℕ → ℝ} (hN : 0 ≤ N) (hr0 : 0 ≤ r) (hr1 : r ≤ 1)
    (hp : m * p₀ ≤ p₀') (hg : ∀ k, m * gs k ≤ gs' k) (ha : a' ≤ M * a) (n : ℕ)
    (h : M * a < N * (m * est r p₀ gs n)) : Recent N (est r p₀' gs' n) a' := by
  unfold Recent
  have := mul_le_mul_of_nonneg_left (est_stretch_ge hr0 hr1 hp hg n) hN
  linarith

/-- **A STALE REWARD STAYS STALE** under any stretch of its age (by at least `m`) and of the gaps (by at most `M`),
if its age was at least `N p · M / m`. -/
theorem stale_robust {N r p₀ p₀' a a' m M : ℝ} {gs gs' : ℕ → ℝ} (hN : 0 ≤ N) (hr0 : 0 ≤ r) (hr1 : r ≤ 1)
    (hp : p₀' ≤ M * p₀) (hg : ∀ k, gs' k ≤ M * gs k) (ha : m * a ≤ a') (n : ℕ)
    (h : N * (M * est r p₀ gs n) ≤ m * a) : ¬ Recent N (est r p₀' gs' n) a' := by
  unfold Recent
  have := mul_le_mul_of_nonneg_left (est_stretch_le hr0 hr1 hp hg n) hN
  linarith

/-- The clock arm's stretches (35/35 for a rewarded item, 35/19 for a failed one, 35/17 for an evaluation) all lie
in `[1, 35/17]`, so a recency decision with its age below `17/35` of the window, or above `35/17` of it, is the same
on both clocks. -/
theorem clock_margins : (1 : ℝ) ≤ 35 / 35 ∧ (35 : ℝ) / 35 ≤ 35 / 17 ∧ (1 : ℝ) ≤ 35 / 19 ∧ (35 : ℝ) / 19 ≤ 35 / 17 ∧
    (1 : ℝ) ≤ 35 / 17 := by
  norm_num

/-! ## The surprise leak in time -/

/-- A run of failures: before failure `k` the surprise leaks by `lam k` (`= e^{-dt/τ}`), then charges by the
confidence going in, `c k`: `s ↦ ρ (λ s) + c`. -/
def leakRun (ρ : ℝ) (lam c : ℕ → ℝ) (s₀ : ℝ) : ℕ → ℝ
  | 0 => s₀
  | k + 1 => ρ * (lam k * leakRun ρ lam c s₀ k) + c k

/-- **ONE FAILURE KEEPS THE GATE SHUT** when `ρ λ θ + c ≤ θ` and `c < θ`. -/
theorem closed_step {ρ l c s θ : ℝ} (hρl : 0 ≤ ρ * l) (hs : s < θ) (hline : ρ * l * θ + c ≤ θ) (hc : c < θ) :
    ρ * (l * s) + c < θ := by
  rcases hρl.lt_or_eq with hpos | hzero
  · have : ρ * l * s < ρ * l * θ := mul_lt_mul_of_pos_left hs hpos
    nlinarith
  · rw [← mul_assoc, ← hzero]; linarith

/-- **THE GATE NEVER OPENS** through any run of failures whose leaks and confidences keep `ρ λ θ + c ≤ θ`, `c < θ`,
from a surprise below `θ`. -/
theorem never_opens {ρ θ s₀ : ℝ} {lam c : ℕ → ℝ} (hρl : ∀ k, 0 ≤ ρ * lam k) (hline : ∀ k, ρ * lam k * θ + c k ≤ θ)
    (hc : ∀ k, c k < θ) (hs : s₀ < θ) (k : ℕ) : leakRun ρ lam c s₀ k < θ := by
  induction k with
  | zero => simpa [leakRun] using hs
  | succ k ih => exact closed_step (hρl k) ih (hline k) (hc k)

/-- **THE ORGANISM'S CLOSED GATE.** With `ρ = 4/5`, `θ = 6/5` and confidences in `[0, 1]` (whatever the home gains made
of them), leaks of at most `5/24` keep the surprise below `6/5` for ever, from any start below it (a reward leaves 0). -/
theorem organism_closed {s₀ : ℝ} {lam c : ℕ → ℝ} (hl0 : ∀ k, 0 ≤ lam k) (hl : ∀ k, lam k ≤ 5 / 24)
    (hc : ∀ k, c k ≤ 1) (hs : s₀ < 6 / 5) (k : ℕ) : leakRun (4 / 5) lam c s₀ k < 6 / 5 := by
  refine never_opens (fun k => by nlinarith [hl0 k]) (fun k => ?_) (fun k => by linarith [hc k]) hs k
  nlinarith [hl k, hc k]

/-- A constant leak and a kept full confidence: the run times `1 - ρλ` is `1 - (ρλ)^k`. -/
theorem leakRun_const (ρ l : ℝ) (k : ℕ) :
    leakRun ρ (fun _ => l) (fun _ => 1) 0 k * (1 - ρ * l) = 1 - (ρ * l) ^ k := by
  induction k with
  | zero => simp [leakRun]
  | succ k ih =>
    simp only [leakRun]
    have : (ρ * (l * leakRun ρ (fun _ => l) (fun _ => 1) 0 k) + 1) * (1 - ρ * l)
        = ρ * l * (leakRun ρ (fun _ => l) (fun _ => 1) 0 k * (1 - ρ * l)) + (1 - ρ * l) := by ring
    rw [this, ih, pow_succ]; ring

/-- **THE LINE IS EXACT.** At a constant leak `5/24 < λ ≤ 1`, a slot of full confidence whose failures are foreign
(the confidence kept at 1) opens after enough failures, from no surprise. -/
theorem closed_line_exact {l : ℝ} (hl : 5 / 24 < l) (hl1 : l ≤ 1) :
    ∃ k, 6 / 5 ≤ leakRun (4 / 5) (fun _ => l) (fun _ => 1) 0 k := by
  set a := (4 / 5 : ℝ) * l with ha
  have ha0 : 0 < a := by rw [ha]; linarith
  have ha1 : a < 1 := by rw [ha]; linarith
  have hε : 0 < (6 * a - 1) / 5 := by rw [ha]; linarith
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one hε ha1
  refine ⟨k, ?_⟩
  have hrun := leakRun_const (4 / 5) l k
  rw [← ha] at hrun
  have h1a : 0 < 1 - a := by linarith
  by_contra hlt
  have hlt := not_le.mp hlt
  have : leakRun (4 / 5) (fun _ => l) (fun _ => 1) 0 k * (1 - a) < 6 / 5 * (1 - a) :=
    mul_lt_mul_of_pos_right hlt h1a
  nlinarith

/-- `e^{-x} ≤ 5/24` once `x ≥ 2` (`e^2 ≥ (3/2)^4 = 81/16`). -/
theorem exp_neg_le_of_two_le {x : ℝ} (hx : 2 ≤ x) : Real.exp (-x) ≤ 5 / 24 := by
  have h1 : (3 / 2 : ℝ) ≤ Real.exp (1 / 2) := by
    have := Real.add_one_le_exp (1 / 2 : ℝ); linarith
  have h2 : Real.exp 2 = Real.exp (1 / 2) ^ 4 := by
    rw [← Real.exp_nat_mul]; norm_num
  have h3 : (81 / 16 : ℝ) ≤ Real.exp 2 := by
    rw [h2]
    have h0 : (0 : ℝ) ≤ 3 / 2 := by norm_num
    calc (81 / 16 : ℝ) = (3 / 2) ^ 4 := by norm_num
      _ ≤ Real.exp (1 / 2) ^ 4 := pow_le_pow_left₀ h0 h1 4
  have h4 : Real.exp (-x) ≤ Real.exp (-2) := Real.exp_le_exp.mpr (by linarith)
  have h5 : Real.exp (-2) = (Real.exp 2)⁻¹ := Real.exp_neg 2
  have h6 : (Real.exp 2)⁻¹ ≤ (81 / 16 : ℝ)⁻¹ := inv_anti₀ (by norm_num) h3
  have h7 : (81 / 16 : ℝ)⁻¹ ≤ 5 / 24 := by norm_num
  linarith

/-- **TWO LEAK TIMES CLOSE IT.** An interval of at least `2τ` since the slot's last outcome leaves a leak
`e^{-dt/τ} ≤ 5/24`. -/
theorem leak_of_interval {dt τ : ℝ} (hτ : 0 < τ) (hdt : 2 * τ ≤ dt) : Real.exp (-(dt / τ)) ≤ 5 / 24 := by
  apply exp_neg_le_of_two_le
  rw [le_div_iff₀ hτ]; linarith

/-- **AT 32 BACK THE GATE CANNOT OPEN.** As built `τ = 8 · 33 = 264` TU. A slot's own cue comes once per sequence of
33 items, and a training item lasts at least 19 TU (35 when rewarded), so every interval between the slot's outcomes
is at least `627 ≥ 2τ` TU: every leak is at most `5/24`, and from any surprise below `6/5` no run of failures, at any
confidences in `[0, 1]`, reaches it. -/
theorem depth32_closed {s₀ : ℝ} {dt c : ℕ → ℝ} (hdt : ∀ k, 33 * 19 ≤ dt k) (hc : ∀ k, c k ≤ 1)
    (hs : s₀ < 6 / 5) (k : ℕ) :
    leakRun (4 / 5) (fun j => Real.exp (-(dt j / (8 * 33)))) c s₀ k < 6 / 5 :=
  organism_closed (fun _ => (Real.exp_pos _).le)
    (fun j => leak_of_interval (by norm_num) (by linarith [hdt j])) hc hs k

/-- **TWO FOREIGN FAILURES WITH THE LEAK.** From no surprise, two failures that keep the confidence `c` (foreign:
home gain 0), the second after a leak `λ`, charge the surprise to `(1 + ρ λ) c`. -/
theorem two_failures_leak (ρ l₀ l₁ c : ℝ) :
    leakRun ρ (fun j => if j = 0 then l₀ else l₁) (fun _ => c) 0 2 = (1 + ρ * l₁) * c := by
  simp [leakRun]; ring

/-- With the organism's `ρ = 4/5` and `θ = 6/5`, a slot of full confidence crosses at its second foreign failure
exactly when the leak between them is at least `1/4` (HomeGatedFailure's trial-indexed crossing is the case `λ = 1`). -/
theorem organism_two_failures_leak (l₀ l₁ : ℝ) :
    6 / 5 ≤ leakRun (4 / 5) (fun j => if j = 0 then l₀ else l₁) (fun _ => 1) 0 2 ↔ 1 / 4 ≤ l₁ := by
  rw [two_failures_leak]
  constructor <;> intro h <;> linarith

/-! ## Bounded theorem-graph surface -/

def node_two_first_sure_rewards : NodeMeta :=
  { decl := ``two_first_sure_rewards, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SURE LINE TAKES TWO REWARDS WHATEVER THEIR AGES: first_sure's rate lies in [3/10, 2/5], so two rewards leave a slot above the sure line 2/5 at any reward traces",
    paper := "ClockInvariance.lean; DESIGN 11.211 (d362's first_sure)" }

def node_one_reward_sure_iff : NodeMeta :=
  { decl := ``one_reward_sure_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "From no confidence one first_sure reward makes a slot sure exactly when its reward trace is empty: the trace's age moves no sure decision",
    paper := "ClockInvariance.lean; DESIGN 11.211" }

def node_recent_robust : NodeMeta :=
  { decl := ``recent_robust, rung := 0, kind := .proven, root := .mathematics,
    title := "A WINDOW IN THE SLOT'S OWN GAP SEES ONLY THE RATIO OF STRETCHES: a reward younger than N p m/M stays recent under any stretch of its age by at most M and of the gaps by at least m",
    paper := "ClockInvariance.lean; CueTimeWindow.lean; DESIGN 11.146, 11.211" }

def node_stale_robust : NodeMeta :=
  { decl := ``stale_robust, rung := 0, kind := .proven, root := .mathematics,
    title := "A reward at least N p M/m old stays stale under any stretch of its age by at least m and of the gaps by at most M",
    paper := "ClockInvariance.lean; DESIGN 11.211" }

def node_organism_closed : NodeMeta :=
  { decl := ``organism_closed, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SURPRISE LEAK IN TIME CAN CLOSE THE EVIDENCE GATE: with leaks e^{-dt/τ} of at most 5/24 between a slot's outcomes, no run of failures at any confidences in [0, 1] reaches the crossing 6/5",
    paper := "ClockInvariance.lean; DESIGN 11.211 (d366's surprise_tau)" }

def node_closed_line_exact : NodeMeta :=
  { decl := ``closed_line_exact, rung := 0, kind := .proven, root := .mathematics,
    title := "The closed-gate line 5/24 is exact: at any constant leak above it, a slot of full confidence whose failures are foreign eventually opens",
    paper := "ClockInvariance.lean; DESIGN 11.211" }

def node_depth32_closed : NodeMeta :=
  { decl := ``depth32_closed, rung := 0, kind := .proven, root := .mathematics,
    title := "AT 32 BACK THE EVIDENCE GATE CANNOT OPEN: a slot's own cue returns once per 33-item sequence, at least 627 TU, beyond twice the leak's 264 TU, so the surprise never reaches its crossing",
    paper := "ClockInvariance.lean; DESIGN 11.211 (FCX at 32 back: no gate openings)" }

def node_organism_two_failures_leak : NodeMeta :=
  { decl := ``organism_two_failures_leak, rung := 0, kind := .proven, root := .mathematics,
    title := "With the leak in time, a slot of full confidence crosses at its second foreign failure exactly when the leak between them is at least 1/4 (the trial-indexed crossing is the case of no leak)",
    paper := "ClockInvariance.lean; HomeGatedFailure.lean; DESIGN 11.114, 11.211" }

end Foundation.Rung0.ClockInvariance
