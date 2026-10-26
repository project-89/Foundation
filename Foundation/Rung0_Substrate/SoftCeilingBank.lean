/-
Rung 0 (a substrate design, stated over its own representation) — A BELL JOINED TO ITS MEMORY SLOT BY A LIT-GATED
CHANNEL NEVER GROWS PAST ITS CEILING, NEVER PINS (EVERY STRIKE MOVES IT A FIXED FRACTION OF THE WAY TO THE SLOT'S
STATE), AND HEARS NOTHING FROM A QUIET SLOT; AN UNGATED READ-IN FILLS A BELL WITH A SLOT'S WHISPER IN PROPORTION TO THE
BELL'S TIMESCALE, SO THE SLOWEST BELLS ARE THE MOST CONTAMINATED.

The organism's slow bank (v15/DESIGN.md 11.94-11.96; organism.py, bank_source "slots"; dynamics.py) gives each memory
slot its own row of bells, one per log-spaced rate. One Euler step of one bell `z` (rate `lam`, step `h`) is

    z' = z + h (g (v - z) - lam z),        g = c * max(A - theta, 0),

where `v` is the slot's phase at the ceiling's amplitude (`‖v‖ = B`), `A` the slot's power and `theta` the lit threshold
(the test lateral inhibition and the Hebbian trace use). The channel's flow is proportional to the difference between
the slot's state and the bell's (a conductance: heat between two bodies, a capacitor charging toward its supply,
Grossberg's shunting equation), so a loud bell takes a small strike. d315 (11.94) found the two faults this removes:
quiet slots answer every cue weakly but coherently (mean |h| 0.059 against 2.27 lit; coherence 0.56) and filled the
slowest bells of rows whose slot never lit to 9.5 (noise 0.3); and recurring cues pinned their slow bells at a hard cap
of 16, so those bells stopped recording.

WHAT IS PROVEN (kernel-checked; Mathlib only; self-contained):
* `step_eq`: one step is the convex-like mix `(1 - h g - h lam) z + (h g) v`.
* `step_norm_le`, `orbit_norm_le` (THE SOFT CEILING): with `h g ≥ 0`, `h lam ≥ 0`, `h (g + lam) ≤ 1` and targets inside the
  ball of radius `B`, a bell that starts inside it stays inside it forever, whatever the gates and the targets' phases.
  No cap is needed.
* `strike_sub_target`, `strike_fixed_iff` (STRIKES NEVER PIN): during a strike (decay negligible) the bell's distance to
  the slot's state shrinks by exactly `1 - h g`, and a strike leaves the bell where it was only if the bell is already
  at the slot's state. A hard cap, by contrast, holds a bell at the cap whatever the new input.
* `strikes_from_rest`, `strikes_from_rest_norm` (THE FREQUENCY CODE): `n` strikes toward the same state from rest leave the
  bell at `(1 - (1 - h g)^n)` of the way: compressive in the number of strikes, never saturated.
* `quiet_slot_only_decays` (THE GATE): a slot whose power is at or below the threshold puts nothing into its bells; they
  only decay.
* `whisper_fill`, `whisper_fill_norm`, `whisper_fill_tendsto` (WHY THE GATE MUST BE STRICT): an ungated additive read-in
  of a coherent whisper `ε u` (`‖u‖ = 1`) fills a bell of rate `lam` to `(1 - (1 - h lam)^n) ε / lam`, tending to
  `ε / lam = ε τ`: in proportion to the bell's timescale. The longer the reach, the more a whisper fills the slowest
  bells, so a bank built for long reach needs a read-in that is exactly zero below threshold.
* `channel_variance_fixed`, `channel_variance_excess_le` (THE CHANNEL'S NOISE): with the channel's extra damping `κ` comes
  noise of variance `2 T κ h` per step (fluctuation-dissipation); the variance recursion's fixed point is `2 T / (2 - h κ)`,
  above the bath's `T` by at most `T h κ` (the Euler step's error), so opening the channel does not heat the bell.

SCOPE: one bell, Euler steps, deterministic targets for the ceiling and the strikes (the noise enters only through the
variance recursion). Whether quiet slots ever cross the threshold by noise, how the readout pools bells, and what the
compressed frequency code costs the recency code of the slow bells are left to the experiments (d317, DESIGN 11.96).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SoftCeilingBank

open Foundation.Meta Filter Topology

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- One Euler step of a bell `z` with rate `lam`, channel conductance `g` and target `v` (the slot's phase at the
ceiling): `z + h (g (v - z) - lam z)`. -/
def step (h g lam : ℝ) (v z : V) : V := z + h • (g • (v - z) - lam • z)

/-- **THE STEP AS A MIX.** -/
theorem step_eq (h g lam : ℝ) (v z : V) :
    step h g lam v z = (1 - h * g - h * lam) • z + (h * g) • v := by
  unfold step
  simp only [smul_sub, smul_smul, sub_smul, one_smul]
  abel

/-- **THE SOFT CEILING (one step).** -/
theorem step_norm_le {B h g lam : ℝ} (hg : 0 ≤ h * g) (hl : 0 ≤ h * lam) (hsum : h * g + h * lam ≤ 1)
    {v z : V} (hv : ‖v‖ ≤ B) (hz : ‖z‖ ≤ B) : ‖step h g lam v z‖ ≤ B := by
  have hB : 0 ≤ B := le_trans (norm_nonneg z) hz
  have h1 : 0 ≤ 1 - h * g - h * lam := by linarith
  rw [step_eq]
  calc ‖(1 - h * g - h * lam) • z + (h * g) • v‖
      ≤ ‖(1 - h * g - h * lam) • z‖ + ‖(h * g) • v‖ := norm_add_le _ _
    _ = (1 - h * g - h * lam) * ‖z‖ + (h * g) * ‖v‖ := by
        rw [norm_smul, norm_smul, Real.norm_of_nonneg h1, Real.norm_of_nonneg hg]
    _ ≤ (1 - h * g - h * lam) * B + (h * g) * B :=
        add_le_add (mul_le_mul_of_nonneg_left hz h1) (mul_le_mul_of_nonneg_left hv hg)
    _ ≤ B := by nlinarith [mul_nonneg hl hB]

/-- A bell's path under gates `g n` and targets `v n`. -/
def orbit (h lam : ℝ) (g : ℕ → ℝ) (v : ℕ → V) (z₀ : V) : ℕ → V
  | 0 => z₀
  | n + 1 => step h (g n) lam (v n) (orbit h lam g v z₀ n)

/-- **THE SOFT CEILING (forever).** Whatever the gates and the targets' phases, a bell that starts inside the ball of
radius `B` stays inside it. -/
theorem orbit_norm_le {B h lam : ℝ} {g : ℕ → ℝ} {v : ℕ → V} {z₀ : V} (hg : ∀ n, 0 ≤ h * g n) (hl : 0 ≤ h * lam)
    (hsum : ∀ n, h * g n + h * lam ≤ 1) (hv : ∀ n, ‖v n‖ ≤ B) (hz : ‖z₀‖ ≤ B) :
    ∀ n, ‖orbit h lam g v z₀ n‖ ≤ B := by
  intro n
  induction n with
  | zero => exact hz
  | succ n ih => exact step_norm_le (hg n) hl (hsum n) (hv n) ih

/-- **A STRIKE CLOSES A FIXED FRACTION OF THE GAP.** With the decay negligible during the strike, the bell's distance
to the slot's state is multiplied by `1 - h g`. -/
theorem strike_sub_target (h g : ℝ) (v z : V) : step h g 0 v z - v = (1 - h * g) • (z - v) := by
  rw [step_eq, mul_zero, sub_zero, smul_sub, sub_smul, sub_smul, one_smul, one_smul]
  abel

/-- **STRIKES NEVER PIN.** A strike with `h g ≠ 0` leaves the bell where it was only if it is already at the slot's
state. -/
theorem strike_fixed_iff {h g : ℝ} (hne : h * g ≠ 0) (v z : V) : step h g 0 v z = z ↔ z = v := by
  have hs : step h g 0 v z = z + (h * g) • (v - z) := by
    unfold step
    rw [zero_smul, sub_zero, smul_smul]
  rw [hs]
  constructor
  · intro H
    have H2 : (h * g) • (v - z) = 0 := by
      have := congrArg (fun x => x - z) H
      simpa using this
    rcases smul_eq_zero.mp H2 with h0 | h1
    · exact absurd h0 hne
    · exact (sub_eq_zero.mp h1).symm
  · rintro rfl
    simp

/-- A strike on a bell already along the slot's state stays along it: `s v ↦ (s + h g (1 - s)) v`. -/
theorem strike_scalar (h g s : ℝ) (v : V) : step h g 0 v (s • v) = (s + h * g * (1 - s)) • v := by
  unfold step
  module

/-- **THE FREQUENCY CODE.** `n` strikes toward the same state from rest. -/
theorem strikes_from_rest (h g : ℝ) (v : V) (n : ℕ) :
    (step h g 0 v)^[n] 0 = (1 - (1 - h * g) ^ n) • v := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih, strike_scalar]
    congr 1
    ring

/-- The bell's amplitude after `n` strikes from rest: `(1 - (1 - h g)^n) ‖v‖`, for `0 ≤ h g ≤ 1`. -/
theorem strikes_from_rest_norm {h g : ℝ} (h0 : 0 ≤ h * g) (h1 : h * g ≤ 1) (v : V) (n : ℕ) :
    ‖(step h g 0 v)^[n] 0‖ = (1 - (1 - h * g) ^ n) * ‖v‖ := by
  have hq0 : 0 ≤ 1 - h * g := by linarith
  have hq1 : 1 - h * g ≤ 1 := by linarith
  have hp : (1 - h * g) ^ n ≤ 1 := pow_le_one₀ hq0 hq1
  rw [strikes_from_rest, norm_smul, Real.norm_of_nonneg (by linarith)]

/-- **THE GATE.** A slot at or below the lit threshold opens no channel: its bells only decay. -/
theorem quiet_slot_only_decays {h c A θ lam : ℝ} (hA : A ≤ θ) (v z : V) :
    step h (c * max (A - θ) 0) lam v z = (1 - h * lam) • z := by
  have : max (A - θ) 0 = 0 := max_eq_right (by linarith)
  rw [step_eq, this, mul_zero, mul_zero, zero_smul, add_zero, sub_zero]

/-- The ungated additive read-in of a whisper `w`: `z' = z + h (w - lam z)`. -/
def leak (h lam : ℝ) (w z : V) : V := z + h • (w - lam • z)

/-- The ungated read-in on a bell already along the whisper: `s w ↦ (s + h (1 - lam s)) w`. -/
theorem leak_scalar (h lam s : ℝ) (w : V) : leak h lam w (s • w) = (s + h * (1 - lam * s)) • w := by
  unfold leak
  module

/-- **THE WHISPER'S FILL.** From rest, after `n` steps: `(1 - (1 - h lam)^n) / lam` times the whisper. -/
theorem whisper_fill {h lam : ℝ} (hl : lam ≠ 0) (w : V) (n : ℕ) :
    (leak h lam w)^[n] 0 = ((1 - (1 - h * lam) ^ n) / lam) • w := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih, leak_scalar]
    congr 1
    field_simp
    ring

/-- The whisper's fill in amplitude: `(1 - (1 - h lam)^n) ε / lam` for a whisper `ε u` with `‖u‖ = 1`. -/
theorem whisper_fill_norm {h lam ε : ℝ} (hl : 0 < lam) (hhl : 0 ≤ h * lam) (hhl1 : h * lam ≤ 1) (hε : 0 ≤ ε)
    {u : V} (hu : ‖u‖ = 1) (n : ℕ) :
    ‖(leak h lam (ε • u))^[n] 0‖ = (1 - (1 - h * lam) ^ n) * ε / lam := by
  have hq0 : 0 ≤ 1 - h * lam := by linarith
  have hp : (1 - h * lam) ^ n ≤ 1 := pow_le_one₀ hq0 (by linarith)
  rw [whisper_fill hl.ne', norm_smul, norm_smul, hu, Real.norm_of_nonneg hε,
    Real.norm_of_nonneg (div_nonneg (by linarith) hl.le)]
  ring

/-- **THE FILL GROWS WITH THE TIMESCALE.** Over a long life the whisper fills the bell to `ε / lam = ε τ`. -/
theorem whisper_fill_tendsto {h lam ε : ℝ} (hl : 0 < lam) (hhl : 0 < h * lam) (hhl1 : h * lam ≤ 1) (hε : 0 ≤ ε)
    {u : V} (hu : ‖u‖ = 1) :
    Tendsto (fun n => ‖(leak h lam (ε • u))^[n] 0‖) atTop (𝓝 (ε / lam)) := by
  have hq0 : 0 ≤ 1 - h * lam := by linarith
  have hq1 : 1 - h * lam < 1 := by linarith
  have hpow : Tendsto (fun n : ℕ => (1 - h * lam) ^ n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hq0 hq1
  have hlim : Tendsto (fun n : ℕ => (1 - (1 - h * lam) ^ n) * ε / lam) atTop (𝓝 ((1 - 0) * ε / lam)) :=
    ((tendsto_const_nhds.sub hpow).mul tendsto_const_nhds).div_const lam
  simp only [sub_zero, one_mul] at hlim
  refine hlim.congr' (Eventually.of_forall fun n => ?_)
  exact (whisper_fill_norm hl hhl.le hhl1 hε hu n).symm

/-- **THE CHANNEL'S NOISE (fixed point).** With damping `κ` per step `h` (`x = h κ`) and noise variance `2 T x` per step,
the variance recursion `V' = (1 - x)^2 V + 2 T x` has the fixed point `2 T / (2 - x)`. -/
theorem channel_variance_fixed {T x : ℝ} (hx : x ≠ 2) :
    (1 - x) ^ 2 * (2 * T / (2 - x)) + 2 * T * x = 2 * T / (2 - x) := by
  have h2 : (2 : ℝ) - x ≠ 0 := sub_ne_zero.mpr (Ne.symm hx)
  field_simp
  ring

/-- **THE CHANNEL DOES NOT HEAT THE BELL.** For `0 ≤ x ≤ 1` the fixed point exceeds the bath's `T` by at most `T x`. -/
theorem channel_variance_excess_le {T x : ℝ} (hT : 0 ≤ T) (hx0 : 0 ≤ x) (hx1 : x ≤ 1) :
    T ≤ 2 * T / (2 - x) ∧ 2 * T / (2 - x) - T ≤ T * x := by
  have h2 : 0 < 2 - x := by linarith
  constructor
  · rw [le_div_iff₀ h2]
    nlinarith
  · rw [sub_le_iff_le_add, div_le_iff₀ h2]
    nlinarith [mul_nonneg hT hx0, mul_nonneg (mul_nonneg hT hx0) hx0]

/-! ## Bounded theorem-graph surface -/

def node_orbit_norm_le : NodeMeta :=
  { decl := ``orbit_norm_le, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: d315 (v15/DESIGN.md 11.94), recurring cues pinned the slow bells at a hard cap of 16"],
    title := "A bell joined to its slot by a channel whose flow is proportional to the difference stays inside the ceiling's ball forever, whatever the gates and phases: no cap is needed",
    paper := "SoftCeilingBank.lean; v15/DESIGN.md 11.96" }

def node_strike_fixed_iff : NodeMeta :=
  { decl := ``strike_fixed_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A strike through the channel moves a bell unless the bell is already at the slot's state: the bell never pins",
    paper := "SoftCeilingBank.lean" }

def node_strikes_from_rest_norm : NodeMeta :=
  { decl := ``strikes_from_rest_norm, rung := 0, kind := .proven, root := .mathematics,
    title := "n strikes from rest leave a bell at (1 - (1 - h g)^n) of the ceiling: a compressive, never-saturated frequency code",
    paper := "SoftCeilingBank.lean" }

def node_quiet_slot_only_decays : NodeMeta :=
  { decl := ``quiet_slot_only_decays, rung := 0, kind := .proven, root := .mathematics,
    title := "A slot at or below the lit threshold opens no channel: its bells only decay",
    paper := "SoftCeilingBank.lean" }

def node_whisper_fill_tendsto : NodeMeta :=
  { decl := ``whisper_fill_tendsto, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: d315 diagnostic (v15/DESIGN.md 11.94), quiet slots' coherent whisper filled never-lit rows' slowest bells to 9.5 (noise 0.3)"],
    title := "An ungated read-in fills a bell with a coherent whisper eps to eps / lam = eps tau: in proportion to the bell's timescale, so the slowest bells are the most contaminated",
    paper := "SoftCeilingBank.lean; v15/DESIGN.md 11.94" }

def node_channel_variance_excess_le : NodeMeta :=
  { decl := ``channel_variance_excess_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A channel's damping x per step with fluctuation-dissipation noise 2 T x keeps the bell's variance within T x of the bath's T",
    paper := "SoftCeilingBank.lean" }

end Foundation.Rung0.SoftCeilingBank
