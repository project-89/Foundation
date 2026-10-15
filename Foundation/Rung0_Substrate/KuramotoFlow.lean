/-
Rung 0 (substrate) — the ANALYTIC CORE of the Kuramoto Flow construction (Stage 6 of the ascent-law
arc). `Kuramoto.lean` supplies the energy `H`, its gradient field `kuramotoGrad`, and the abstract
LaSalle capstone fired on `H` *modulo a `Flow`* (`kuramoto_lasalle` still takes `hflow`). The remaining
work is to actually BUILD that `Flow ℝ (EuclideanSpace ℝ (Fin n))` from the vector field
`φ̇ = −∇H`. mathlib has NO Flow-from-vector-field constructor, so the construction must be assembled by
hand from: (a) the field is GLOBALLY LIPSCHITZ, (b) integral curves are UNIQUE (determinism),
(c) GLOBAL EXISTENCE, (d) the group/cocycle law + joint continuity packaging into `Flow`.

WHAT LANDS HERE (kernel-clean, no `Flow` needed):
  • `kuramoto_field_lipschitz` — the Kuramoto field `−∇H` is globally Lipschitz on all of
    `EuclideanSpace ℝ (Fin n)` (∃ a constant; not sharp). This is ingredient (a) — the analytic
    hypothesis every ODE existence/uniqueness theorem in mathlib needs.
  • `kuramoto_integralCurve_unique` — DETERMINISM: any two solutions of `φ̇ = −∇H` agreeing at one
    time agree everywhere (`ODE_solution_unique_univ` fed by the Lipschitz bound). This is
    ingredient (b) — it is exactly the uniqueness half of the eventual group law of the flow.

STILL FRONTIER (Stage 6, the substantial remaining work; see STATE.md): GLOBAL EXISTENCE of the
trajectory (a global integral curve through every initial point) and assembling the genuine
`Flow ℝ (EuclideanSpace ℝ (Fin n))` structure (cocycle/group law via this uniqueness theorem + joint
continuity). With those, `kuramoto_lasalle`'s last hypothesis `hflow` is discharged and "Kuramoto
coherence dynamics converge to phase-locked modes" is fully kernel-certified end-to-end.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta

variable {n : ℕ} (K : Fin n → Fin n → ℝ)

/-- The Kuramoto velocity field driving the gradient flow: `φ̇ = −∇H`, i.e. the negated gradient.
Coordinate-wise `(φ̇)_k = ∑_j (K k j + K j k) sin(φ j − φ k)` — the Kuramoto phase dynamics. -/
noncomputable def kuramotoField (φ : EuclideanSpace ℝ (Fin n)) : EuclideanSpace ℝ (Fin n) :=
  -(kuramotoGrad K φ)

/-- **The Kuramoto gradient field is globally Lipschitz.** A finite sum of `sin`-scaled fixed
basis-difference vectors; `sin` is `1`-Lipschitz and each coordinate difference is `dist`-controlled by
`PiLp.dist_apply_le`, so the whole field is Lipschitz with the explicit (non-sharp) constant
`C = ∑_{i,j} 2·|K i j|·‖eᵢ − eⱼ‖`. -/
theorem kuramotoGrad_lipschitz :
    ∃ C : NNReal, LipschitzWith C (kuramotoGrad K) := by
  -- The real, manifestly-nonneg Lipschitz constant.
  set Creal : ℝ :=
    ∑ i : Fin n, ∑ j : Fin n,
      2 * |K i j| * ‖(EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))‖
    with hCreal
  have hCreal_nonneg : 0 ≤ Creal := by
    rw [hCreal]
    refine Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ => ?_))
    positivity
  refine ⟨Creal.toNNReal, LipschitzWith.of_dist_le_mul (fun x y => ?_)⟩
  rw [Real.coe_toNNReal Creal hCreal_nonneg]
  -- Reduce dist to norm of the difference.
  rw [dist_eq_norm]
  -- Push subtraction through the double sum, then through `sub_smul`.
  have hdiff :
      kuramotoGrad K x - kuramotoGrad K y
        = ∑ i : Fin n, ∑ j : Fin n,
            ((K i j * Real.sin (x i - x j)) - (K i j * Real.sin (y i - y j)))
              • (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ)) := by
    rw [kuramotoGrad, kuramotoGrad, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [sub_smul]
  rw [hdiff]
  -- Abbreviations for the inner per-term scalar and the fixed basis-difference vector.
  set c : Fin n → Fin n → ℝ := fun i j =>
    (K i j * Real.sin (x i - x j)) - (K i j * Real.sin (y i - y j)) with hc
  set w : Fin n → Fin n → EuclideanSpace ℝ (Fin n) := fun i j =>
    EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ) with hw
  -- Step 1: ‖∑∑ c•w‖ ≤ ∑∑ ‖c•w‖  (two nested triangle inequalities).
  have step1 :
      ‖∑ i : Fin n, ∑ j : Fin n, c i j • w i j‖
        ≤ ∑ i : Fin n, ∑ j : Fin n, ‖c i j • w i j‖ := by
    refine (norm_sum_le _ _).trans ?_
    exact Finset.sum_le_sum (fun i _ => norm_sum_le _ _)
  -- Step 2: each ‖c i j • w i j‖ ≤ (2 |K i j| ‖w i j‖) * dist x y.
  have step2 : ∀ i j : Fin n,
      ‖c i j • w i j‖ ≤ (2 * |K i j| * ‖w i j‖) * dist x y := by
    intro i j
    rw [norm_smul, Real.norm_eq_abs]
    have hfactor : |c i j| = |K i j| * |Real.sin (x i - x j) - Real.sin (y i - y j)| := by
      rw [hc]; dsimp only; rw [← mul_sub, abs_mul]
    rw [hfactor]
    have hsin :
        |Real.sin (x i - x j) - Real.sin (y i - y j)| ≤ |(x i - x j) - (y i - y j)| := by
      have h := (Real.lipschitzWith_sin).dist_le_mul (x i - x j) (y i - y j)
      rwa [Real.dist_eq, Real.dist_eq, NNReal.coe_one, one_mul] at h
    have hcoord : |(x i - x j) - (y i - y j)| ≤ 2 * dist x y := by
      have hrearr : (x i - x j) - (y i - y j) = (x i - y i) - (x j - y j) := by ring
      rw [hrearr]
      have hxi : |x i - y i| ≤ dist x y := by
        have := PiLp.dist_apply_le (p := 2) x y i
        rwa [Real.dist_eq] at this
      have hxj : |x j - y j| ≤ dist x y := by
        have := PiLp.dist_apply_le (p := 2) x y j
        rwa [Real.dist_eq] at this
      calc |(x i - y i) - (x j - y j)|
          ≤ |x i - y i| + |x j - y j| := abs_sub _ _
        _ ≤ dist x y + dist x y := add_le_add hxi hxj
        _ = 2 * dist x y := by ring
    have hKsin : |K i j| * |Real.sin (x i - x j) - Real.sin (y i - y j)|
        ≤ |K i j| * (2 * dist x y) :=
      mul_le_mul_of_nonneg_left (hsin.trans hcoord) (abs_nonneg _)
    calc |K i j| * |Real.sin (x i - x j) - Real.sin (y i - y j)| * ‖w i j‖
        ≤ |K i j| * (2 * dist x y) * ‖w i j‖ :=
          mul_le_mul_of_nonneg_right hKsin (norm_nonneg _)
      _ = (2 * |K i j| * ‖w i j‖) * dist x y := by ring
  -- Step 3: sum the per-term bound and factor out dist x y.
  have step3 :
      ∑ i : Fin n, ∑ j : Fin n, ‖c i j • w i j‖ ≤ Creal * dist x y := by
    refine (Finset.sum_le_sum (fun i _ => Finset.sum_le_sum (fun j _ => step2 i j))).trans ?_
    rw [hCreal, Finset.sum_mul]
    refine Finset.sum_le_sum (fun i _ => ?_)
    rw [Finset.sum_mul]
  exact step1.trans step3

/-- **The Kuramoto velocity field `φ̇ = −∇H` is globally Lipschitz.** (Negation is an isometry, so the
Lipschitz constant of `Kuramoto`'s gradient carries over unchanged.) This is the analytic core of the
Flow construction: every ODE existence/uniqueness theorem in mathlib needs exactly this hypothesis. -/
theorem kuramoto_field_lipschitz :
    ∃ C : NNReal, LipschitzWith C (kuramotoField K) := by
  obtain ⟨C, hC⟩ := kuramotoGrad_lipschitz K
  refine ⟨C, LipschitzWith.of_dist_le_mul (fun x y => ?_)⟩
  have h := hC.dist_le_mul x y
  -- dist (-(grad x)) (-(grad y)) = dist (grad x) (grad y)
  simpa only [kuramotoField, dist_neg_neg] using h

/-- **Kuramoto integral curves are UNIQUE (deterministic dynamics).** Any two solutions of the
autonomous ODE `φ̇ = −∇H = kuramotoField` that agree at a single time `t₀` agree for all time. Proof:
`ODE_solution_unique_univ` with the time-independent field `v := fun _ => kuramotoField K` on
`s := fun _ => univ`, whose Lipschitz hypothesis is supplied by `kuramoto_field_lipschitz`. This is the
determinism half of the eventual flow group law (Stage 6). -/
theorem kuramoto_integralCurve_unique
    (γ₁ γ₂ : ℝ → EuclideanSpace ℝ (Fin n)) (t₀ : ℝ)
    (h1 : ∀ t, HasDerivAt γ₁ (kuramotoField K (γ₁ t)) t)
    (h2 : ∀ t, HasDerivAt γ₂ (kuramotoField K (γ₂ t)) t)
    (heq : γ₁ t₀ = γ₂ t₀) : γ₁ = γ₂ := by
  obtain ⟨C, hC⟩ := kuramoto_field_lipschitz K
  exact ODE_solution_unique_univ
    (v := fun _ : ℝ => kuramotoField K) (s := fun _ => Set.univ)
    (t₀ := t₀)
    (fun _ => hC.lipschitzOnWith)
    (fun t => ⟨h1 t, Set.mem_univ _⟩)
    (fun t => ⟨h2 t, Set.mem_univ _⟩)
    heq

/-- Node records — the analytic core of the Kuramoto Flow construction (Stage 6), Rung 0. -/
def node_kuramoto_field_lipschitz : NodeMeta :=
  { decl := ``kuramoto_field_lipschitz, rung := 0, kind := .proven, root := .rooted,
    title := "Kuramoto velocity field φ̇=−∇H is GLOBALLY Lipschitz on EuclideanSpace ℝ (Fin n) (∃ constant; sin 1-Lipschitz + PiLp coordinate dist) — ingredient (a) of the Flow construction",
    paper := "corpus LT-02 …pure_math.md (Kuramoto dynamics); Ascent-law arc Stage 6 (Flow construction, analytic core)" }

def node_kuramoto_integralCurve_unique : NodeMeta :=
  { decl := ``kuramoto_integralCurve_unique, rung := 0, kind := .proven, root := .rooted,
    title := "Kuramoto integral curves are UNIQUE (deterministic dynamics): two solutions of φ̇=−∇H agreeing at one time agree everywhere (ODE_solution_unique_univ) — ingredient (b), the determinism half of the flow group law",
    paper := "corpus LT-02 …pure_math.md (Kuramoto dynamics); Ascent-law arc Stage 6; mathlib ODE_solution_unique_univ" }

end Foundation.Rung0
