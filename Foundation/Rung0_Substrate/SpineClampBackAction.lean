/-
Rung 0 (substrate) — ROOTING THE CLAMP'S BACK-ACTION BOUND ON THE SPINE (AUDIT TG10).

`ReciprocalBackAction` (nursery v0.9 C1–C4) bounds a clamped sensory phase's deviation from its cue: at a stationary
point `κ sin δ = τ` with `|τ| ≤ B` gives `|sin δ| ≤ B/κ` (`stationary_sin_le`), and pair features keep alignment
`≥ 1 − 2(B/κ)²` (`pair_fidelity_of_clamp`). Its hypotheses were stated abstractly. Here they ARE spine stationarity:
with the clamp as coupling to held oscillators (`SpineDrive.clampCoupling`, strength `h_i`), a free site is stationary
under spine A_φ exactly when the clamp torque `h_i sin(θ_i − φ_i)` balances the network torque `−kuramotoGrad_i`
(`SpineDrive.phaseDrift_clamp_free`).

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + SpineDrive + ReciprocalBackAction):
* `clamp_stationary_balance`: spine A_φ vanishes at free site i iff `h_i sin(θ_i − φ_i) = −kuramotoGrad_i`.
* `clamp_stationary_sin_le` (rooted): at a spine-stationary free site with network torque bounded by `B` and clamp
  `h_i > 0`, `|sin(θ_i − φ_i)| ≤ B / h_i`: the clamp's back-action bound on the spine's own flow.
* `clamp_pair_fidelity` (rooted): two such sites on the near-cue branch with `B ≤ h` keep pair alignment
  `cos(δ_a + δ_b) ≥ 1 − 2 (B/h)²`.

SCOPE: unit amplitudes, h ≥ 0 (SpineDrive's scope); the network torque bound `B` is supplied; the triad organ's
back-action (ReciprocalBackAction's motivating case) enters only through `B` (its energy is `SpineTriad.triEnergy`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineDrive
import Foundation.Rung0_Substrate.ReciprocalBackAction

namespace Foundation.Rung0.SpineClampBackAction

open Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.SpineDrive Foundation.Meta

variable {n : ℕ}

/-- Spine A_φ vanishes at a clamped free site iff the clamp torque balances the network torque. -/
theorem clamp_stationary_balance (K : Coupling (Fin n)) (h : Fin n → NNReal) (θ : EuclideanSpace ℝ (Fin n))
    (φ : Fin n → ℝ) (i : Fin n) :
    phaseDrift (clampCoupling K h) (clampState (fun i => θ i) φ) (Fin.castAdd n i) = 0
      ↔ (h i : ℝ) * Real.sin (θ i - φ i) = -kuramotoGrad (Kr K) θ i := by
  rw [phaseDrift_clamp_free, zeemanGrad_apply]
  constructor <;> intro hh <;> linarith

/-- **THE CLAMP'S BACK-ACTION BOUND ON THE SPINE.** At a spine-stationary clamped site whose network torque is bounded
by `B`, the phase stays within `|sin δ| ≤ B / h_i` of its cue. -/
theorem clamp_stationary_sin_le (K : Coupling (Fin n)) (h : Fin n → NNReal) (θ : EuclideanSpace ℝ (Fin n))
    (φ : Fin n → ℝ) (i : Fin n) (B : ℝ) (hh : 0 < (h i : ℝ)) (hB : |kuramotoGrad (Kr K) θ i| ≤ B)
    (hstat : phaseDrift (clampCoupling K h) (clampState (fun i => θ i) φ) (Fin.castAdd n i) = 0) :
    |Real.sin (θ i - φ i)| ≤ B / (h i : ℝ) := by
  have hb := (clamp_stationary_balance K h θ φ i).mp hstat
  exact ReciprocalBackAction.stationary_sin_le (h i) B (-kuramotoGrad (Kr K) θ i) (θ i - φ i) hh
    (by rwa [abs_neg]) hb

/-- **PAIR FIDELITY ON THE SPINE.** Two spine-stationary clamped sites (equal clamp `κ = h_a = h_b`, network torques
bounded by `B ≤ κ`, near-cue branch) keep their pair feature aligned to `1 − 2 (B/κ)²`. -/
theorem clamp_pair_fidelity (K : Coupling (Fin n)) (h : Fin n → NNReal) (θ : EuclideanSpace ℝ (Fin n))
    (φ : Fin n → ℝ) (a b : Fin n) (κ B : ℝ) (hκ : 0 < κ) (hBκ : B ≤ κ) (ha : (h a : ℝ) = κ) (hb : (h b : ℝ) = κ)
    (hBa : |kuramotoGrad (Kr K) θ a| ≤ B) (hBb : |kuramotoGrad (Kr K) θ b| ≤ B)
    (hna : |θ a - φ a| ≤ Real.pi / 2) (hnb : |θ b - φ b| ≤ Real.pi / 2)
    (hsa : phaseDrift (clampCoupling K h) (clampState (fun i => θ i) φ) (Fin.castAdd n a) = 0)
    (hsb : phaseDrift (clampCoupling K h) (clampState (fun i => θ i) φ) (Fin.castAdd n b) = 0) :
    1 - 2 * (B / κ) ^ 2 ≤ Real.cos ((θ a - φ a) + (θ b - φ b)) := by
  have hba := (clamp_stationary_balance K h θ φ a).mp hsa
  have hbb := (clamp_stationary_balance K h θ φ b).mp hsb
  rw [ha] at hba
  rw [hb] at hbb
  exact ReciprocalBackAction.pair_fidelity_of_clamp κ B _ _ _ _ hκ hBκ (by rwa [abs_neg]) (by rwa [abs_neg])
    hna hnb hba hbb

/-! ## Registered nodes -/

def node_clamp_stationary_balance : NodeMeta :=
  { decl := ``clamp_stationary_balance, rung := 0, kind := .proven, root := .rooted,
    title := "Spine A_phi vanishes at a clamped free site iff the clamp torque h sin(theta - phi) balances the network torque",
    paper := "SpineClampBackAction.lean; SpineDrive.phaseDrift_clamp_free" }

def node_clamp_stationary_sin_le : NodeMeta :=
  { decl := ``clamp_stationary_sin_le, rung := 0, kind := .proven, root := .rooted,
    title := "THE CLAMP'S BACK-ACTION BOUND ON THE SPINE: at a spine-stationary clamped site with network torque <= B, |sin(theta - phi)| <= B / h",
    paper := "SpineClampBackAction.lean; ReciprocalBackAction.stationary_sin_le; AUDIT TG10" }

def node_clamp_pair_fidelity : NodeMeta :=
  { decl := ``clamp_pair_fidelity, rung := 0, kind := .proven, root := .rooted,
    title := "Two spine-stationary clamped sites keep pair alignment >= 1 - 2 (B/kappa)^2: pair features survive back-action in proportion to clamp stiffness",
    paper := "SpineClampBackAction.lean; ReciprocalBackAction.pair_fidelity_of_clamp; v09 C1-C4 (clamp x16)" }

end Foundation.Rung0.SpineClampBackAction
