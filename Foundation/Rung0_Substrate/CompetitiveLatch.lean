import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.LatchWindow

/-!
# Rung 0 (substrate) — THE COMPETITIVE LATCH: inhibition as a shift of the site parameter

`LatchWindow` derives the latch depth `k` from absolute thresholds: a register must switch on for its own cue and must
refuse every other cue at the same threshold, which needs key selectivity the W1 cues cannot give (v15/DESIGN.md 11.13).
Competition changes the requirement: the register that switches on first loads its rivals through the inhibition
between modules, and a loaded rival needs a larger drive. This file proves the facts that derivation rests on
(derive_latch_competition.py, derive_latch_shape.py; v15/DESIGN.md 11.18).

* `load_is_parameter_shift`: a depth-`k` site under an inhibitory load `δ` is `k` times a depth-1 site with parameter
  `μ − δ/k`. Everything about loading depends on `δ/k` alone.
* `force_load_mono`, `quiet_persists_under_more_load`: INHIBITION CAN ONLY PREVENT A SWITCH. A larger load gives a
  larger restoring force at every amplitude, so a drive that leaves a quiet balance point at one load leaves one at
  every larger load: a rival that does not switch on unloaded does not switch on under the winner's load.
* `coexistence_room`: an engaged latch survives the load (both zeros of the loaded gain exist) iff
  `δ/k < disc(μ, g, s)/(4s)`: the room a site has for competition is set by its distance from the fold
  (`disc = 0`). The W1 hidden unit (`μ = −0.2`, `g = s = 1`) has `disc/(4s) = 0.05`, little room.
* `excitation_widens_room`: excitation `J` between a register's aligned engaged units adds `J` to the gain of an
  engaged unit, and widens the room by `J` per unit of depth: `4 s δ < k · disc(μ + J, g, s) ↔ δ/k < disc(μ, g, s)/(4s) + J`.
  CORRECTION (2026-10-20, `CooperativeExcitation`): for a LINEAR bond the quiet side is not spared. A quiet pair's
  in-phase fluctuation also relaxes at `μ + J` (`linear_pair_energy`), so a linear `J` is the parameter shift toward the
  Hopf point. Only an amplitude-gated (cooperative) excitation leaves the quiet state alone (`excitation_decoupling`).

NOT PROVEN HERE (receipts, named in the nodes): the race (the register with the largest current switches on first),
and the per-presentation currents (measured: derive_latch_competition.py).
-/

namespace Foundation.Rung0.CompetitiveLatch

open Foundation.Meta Foundation.Rung0.SpineStuartLandau Foundation.Rung0.LatchWindow

/-- **LOAD IS A SHIFT OF THE SITE PARAMETER.** A depth-`k` site under load `δ` is `k` times a depth-1 site with
parameter `μ − δ/k`. -/
theorem load_is_parameter_shift {k : ℝ} (hk : k ≠ 0) (μ g s δ ρ : ℝ) :
    landauGain (k * μ - δ) (k * g) (k * s) ρ = k * landauGain (μ - δ / k) g s ρ := by
  unfold landauGain
  field_simp

/-- A larger load (a smaller site parameter) gives a larger restoring force at every amplitude `a ≥ 0`. -/
theorem force_load_mono {μ₁ μ₂ : ℝ} (h : μ₁ ≤ μ₂) (g s : ℝ) {a : ℝ} (ha : 0 ≤ a) :
    force μ₂ g s a ≤ force μ₁ g s a := by
  unfold force landauGain
  nlinarith [mul_nonneg (sub_nonneg.2 h) ha]

/-- **INHIBITION CAN ONLY PREVENT A SWITCH.** If a drive `h` stays below the depth-`k` force somewhere on the quiet side at
site parameter `μ₂`, the quiet balance point persists at every smaller (more loaded) parameter `μ₁ ≤ μ₂`. -/
theorem quiet_persists_under_more_load {k μ₁ μ₂ g s aStar h : ℝ} (hk : 0 ≤ k) (hμ : μ₁ ≤ μ₂) (ha : 0 ≤ aStar)
    (h0 : 0 ≤ h) (hh : h ≤ k * force μ₂ g s aStar) :
    ∃ a ∈ Set.Icc 0 aStar, force (k * μ₁) (k * g) (k * s) a = h :=
  quiet_fixed_point_exists ha h0 (hh.trans (mul_le_mul_of_nonneg_left (force_load_mono hμ g s ha) hk))

/-- **THE ROOM FOR COMPETITION.** An engaged depth-`k` latch keeps both zeros of its loaded gain iff the load per unit
of depth stays below `disc/(4s)`. -/
theorem coexistence_room {k μ g s δ : ℝ} (hk : 0 < k) (hμ : μ < 0) (hg : 0 < g) (hs : 0 < s) (hδ : 0 ≤ δ) :
    (∃ ρ₁ ρ₂, 0 < ρ₁ ∧ ρ₁ < ρ₂ ∧ landauGain (k * μ - δ) (k * g) (k * s) ρ₁ = 0 ∧
        landauGain (k * μ - δ) (k * g) (k * s) ρ₂ = 0) ↔ δ / k < disc μ g s / (4 * s) := by
  rw [bistable_zeros_iff hk hμ hg hs hδ, div_lt_div_iff₀ hk (by positivity)]
  constructor <;> intro h <;> nlinarith

/-- Excitation `J` from an aligned engaged partner adds `J` to an engaged unit's gain. -/
theorem excitation_shifts_gain (μ g s J ρ : ℝ) : landauGain (μ + J) g s ρ = landauGain μ g s ρ + J := by
  unfold landauGain
  ring

/-- **EXCITATION WIDENS THE ROOM.** With excitation `J` inside a register, an engaged latch survives load `δ` iff
`δ/k < disc/(4s) + J`. -/
theorem excitation_widens_room {k μ g s J δ : ℝ} (hk : 0 < k) (hs : 0 < s) :
    4 * s * δ < k * disc (μ + J) g s ↔ δ / k < disc μ g s / (4 * s) + J := by
  unfold disc
  rw [div_lt_iff₀ hk]
  constructor
  · intro h
    have : δ < (g ^ 2 + 4 * μ * s) / (4 * s) * k + J * k := by
      rw [div_mul_eq_mul_div, div_add' _ _ _ (by positivity), lt_div_iff₀ (by positivity)]
      nlinarith
    linarith
  · intro h
    have h2 : δ < (g ^ 2 + 4 * μ * s) / (4 * s) * k + J * k := by linarith
    rw [div_mul_eq_mul_div, div_add' _ _ _ (by positivity), lt_div_iff₀ (by positivity)] at h2
    nlinarith

def node_load_is_parameter_shift : NodeMeta :=
  { decl := ``load_is_parameter_shift, rung := 0, kind := .proven, root := .rooted,
    title := "LOAD IS A SHIFT: a depth-k Landau site under inhibitory load delta is k times a depth-1 site with parameter mu - delta/k",
    paper := "CompetitiveLatch.lean; SpineStuartLandau.landauGain; v15/DESIGN.md 11.18" }

def node_quiet_persists_under_more_load : NodeMeta :=
  { decl := ``quiet_persists_under_more_load, rung := 0, kind := .proven, root := .rooted,
    title := "INHIBITION CAN ONLY PREVENT A SWITCH: a quiet balance point for drive h persists at every larger load",
    paper := "CompetitiveLatch.lean; LatchWindow.quiet_fixed_point_exists; v15/DESIGN.md 11.18" }

def node_coexistence_room : NodeMeta :=
  { decl := ``coexistence_room, rung := 0, kind := .proven, root := .rooted,
    title := "THE ROOM FOR COMPETITION: an engaged depth-k latch survives load delta iff delta/k < disc/(4s) (W1 unit: 0.05)",
    paper := "CompetitiveLatch.lean; LatchWindow.bistable_zeros_iff; derive_latch_shape.py; v15/DESIGN.md 11.18" }

def node_excitation_widens_room : NodeMeta :=
  { decl := ``excitation_widens_room, rung := 0, kind := .proven, root := .mathematics,
    title := "EXCITATION WIDENS THE ROOM: with excitation J inside a register an engaged latch survives load delta iff delta/k < disc/(4s) + J",
    paper := "CompetitiveLatch.lean; v15/DESIGN.md 11.18",
    imports := ["an engaged register's partner aligned at equal amplitude, so the intra-register bond adds J to the gain (receipt)"] }

end Foundation.Rung0.CompetitiveLatch
