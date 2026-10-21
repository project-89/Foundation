import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineStuartLandau

/-!
# Rung 0 (substrate) — COOPERATIVE EXCITATION: the excitation that leaves a quiet register alone

`CompetitiveLatch.excitation_widens_room` widens a latch's room for competition by adding `J` to an engaged unit's
gain, and its docstring claimed that a quiet unit's partner, being quiet, adds nothing. That holds only for the
excitation's *source* amplitude. For a LINEAR bond `J` between a register's two units, the claim fails on the quiet
side: on the in-phase manifold `w₁ = w₂` (power `ρ` each) the pair energy is twice the Landau potential with
`μ → μ + J`, at every `ρ`. So the quiet pair's in-phase fluctuation relaxes at rate `μ + J`, and linear excitation is
exactly the shift of the site parameter toward the Hopf point that `derive_latch_shape.py` showed trades quiet-side
stability for engaged depth (v15/DESIGN.md 11.18, 11.20).

The excitation that decouples the two sides must vanish with the partner's amplitude. The COOPERATIVE term
`H_c = −J |w₁|² |w₂|²` is the inhibition term between modules with the opposite sign, inside a module. On the in-phase
manifold it is a shift of the quartic coefficient, `g → g + 2J`. That leaves the quiet state's rate at `μ`, adds
`2Jρ` to an engaged unit's gain, and widens the room by `J(g + J)/s`. In neural terms it is the NMDA trick: excitation
gated by the activity of the cell it excites (Wang 1999).

* `linear_pair_energy`, `linear_quiet_rate`: linear excitation is the parameter shift `μ → μ + J`, quiet side included.
* `cooperative_pair_energy`, `cooperative_quiet_rate`, `cooperative_shifts_gain`: cooperative excitation is the gain
  shift `g → g + 2J`; the quiet rate stays `μ`; an engaged unit gains `2Jρ`.
* `cooperative_widens_room`: `(g + 2J)² + 4μs = (g² + 4μs) + 4J(g + J)`, so for `g, J ≥ 0` the discriminant (and the
  room `disc/(4s)`) grows.
* `excitation_decoupling`: for `J > 0` linear excitation moves the quiet rate toward the Hopf point, and cooperative
  excitation does not move it.

NOT PROVEN HERE (receipts, named in the nodes): that the in-phase manifold carries the relevant escape path, and the
body term itself. The organism has no cooperative term yet; it is a proposed body term (derive_filing_switch.py,
OSCILLATORY_BIOLOGY.md Lesson 5).
-/

namespace Foundation.Rung0.CooperativeExcitation

open Foundation.Meta Foundation.Rung0.SpineStuartLandau

/-- **LINEAR EXCITATION IS A PARAMETER SHIFT, QUIET SIDE INCLUDED.** Two units at power `ρ` each, aligned, with a linear
bond `J` (coupling energy `−Jρ` on the in-phase manifold): the pair energy is twice the Landau potential at `μ + J`. -/
theorem linear_pair_energy (μ g s J ρ : ℝ) :
    2 * landau μ g s ρ - J * ρ = 2 * landau (μ + J) g s ρ := by
  unfold landau
  ring

/-- The quiet pair's in-phase rate under linear excitation is `μ + J`. -/
theorem linear_quiet_rate (μ g s J : ℝ) : landauGain (μ + J) g s 0 = μ + J := by
  unfold landauGain
  ring

/-- **COOPERATIVE EXCITATION IS A GAIN SHIFT.** With the cooperative term `−J ρ₁ ρ₂` (`= −Jρ²` on the in-phase
manifold) the pair energy is twice the Landau potential with quartic coefficient `g + 2J`. -/
theorem cooperative_pair_energy (μ g s J ρ : ℝ) :
    2 * landau μ g s ρ - J * ρ ^ 2 = 2 * landau μ (g + 2 * J) s ρ := by
  unfold landau
  ring

/-- The quiet state's rate is unchanged by cooperative excitation. -/
theorem cooperative_quiet_rate (μ g s J : ℝ) : landauGain μ (g + 2 * J) s 0 = μ := by
  unfold landauGain
  ring

/-- An engaged unit (partner at the same power `ρ`) gains `2Jρ`. -/
theorem cooperative_shifts_gain (μ g s J ρ : ℝ) :
    landauGain μ (g + 2 * J) s ρ = landauGain μ g s ρ + 2 * J * ρ := by
  unfold landauGain
  ring

/-- **COOPERATIVE EXCITATION WIDENS THE ROOM.** The discriminant `g² + 4μs` (`LatchWindow.disc`) grows by `4J(g + J)`. -/
theorem cooperative_widens_room {μ g s J : ℝ} (hg : 0 ≤ g) (hJ : 0 ≤ J) :
    g ^ 2 + 4 * μ * s ≤ (g + 2 * J) ^ 2 + 4 * μ * s := by
  nlinarith [mul_nonneg hJ (add_nonneg hg hJ)]

/-- **THE DECOUPLING.** For `J > 0`, linear excitation moves the quiet in-phase rate toward the Hopf point; cooperative
excitation leaves it where it was. -/
theorem excitation_decoupling {μ g s J : ℝ} (hJ : 0 < J) :
    landauGain μ g s 0 < landauGain (μ + J) g s 0 ∧ landauGain μ (g + 2 * J) s 0 = landauGain μ g s 0 := by
  unfold landauGain
  constructor
  · linarith
  · ring

def node_linear_pair_energy : NodeMeta :=
  { decl := ``linear_pair_energy, rung := 0, kind := .proven, root := .rooted,
    title := "LINEAR EXCITATION IS A PARAMETER SHIFT: on the in-phase manifold a linear bond J makes the pair twice a Landau site at mu + J, quiet side included",
    paper := "CooperativeExcitation.lean; SpineStuartLandau.landau; v15/DESIGN.md 11.20 (corrects 11.18's last bullet)",
    imports := ["the pair aligned at equal power on the in-phase manifold (receipt)"] }

def node_excitation_decoupling : NodeMeta :=
  { decl := ``excitation_decoupling, rung := 0, kind := .proven, root := .rooted,
    title := "THE DECOUPLING: linear excitation moves a quiet register's in-phase rate toward Hopf; cooperative excitation leaves it at mu",
    paper := "CooperativeExcitation.lean; SpineStuartLandau.landauGain; derive_filing_switch.py part 1; v15/DESIGN.md 11.20" }

def node_cooperative_pair_energy : NodeMeta :=
  { decl := ``cooperative_pair_energy, rung := 0, kind := .proven, root := .mathematics,
    title := "COOPERATIVE EXCITATION IS A GAIN SHIFT: -J |w1|^2 |w2|^2 makes the in-phase pair twice a Landau site with g + 2J",
    paper := "CooperativeExcitation.lean; OSCILLATORY_BIOLOGY.md Lesson 5; v15/DESIGN.md 11.20",
    imports := ["the cooperative body term -J |w1|^2 |w2|^2 (proposed; not in the organism or the spine) (receipt)",
                "the pair aligned at equal power on the in-phase manifold (receipt)"] }

def node_cooperative_widens_room : NodeMeta :=
  { decl := ``cooperative_widens_room, rung := 0, kind := .proven, root := .mathematics,
    title := "COOPERATIVE EXCITATION WIDENS THE ROOM: the discriminant g^2 + 4 mu s grows by 4J(g + J)",
    paper := "CooperativeExcitation.lean; CompetitiveLatch.coexistence_room; v15/DESIGN.md 11.20" }

end Foundation.Rung0.CooperativeExcitation
