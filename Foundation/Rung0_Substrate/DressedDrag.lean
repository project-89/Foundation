/-
Rung 0 (a model of a defect on a lattice whose couplings learn) — THE DRESSED DEFECT'S DRAG. A PARTICLE THAT CARRIES A
WELL WHICH RELAXES TOWARD IT AT RATE η MOVES UNDER A FORCE F AT SPEED F / (γ₀ + κ/η): THE WELL ADDS A DRAG κ/η TO THE
BARE DRAG γ₀. SO A LIFETIME THAT IS "DRAG TIMES A GEOMETRIC TIME" HAS TWO TERMS, τ = τ₀ + c/η, WITH c/τ₀ = κ/γ₀ THE
SAME FOR EVERY GEOMETRY.

DESIGN 11.271 (the hole test in two dimensions, development): on a 32 × 32 lattice a vortex pair under the plain
coupling rule annihilates at 1,450 to 1,750, 3,200 to 3,900, 9,050 to 10,450 and 25,850 to 27,650 steps at η = 0.3,
0.1, 0.03 and 0.01 (three seeds whose lifetimes had been read before). A fit τ = τ₀ + c/η gives c = 252 to 266 steps on
the three seeds. At the moment the pair's separation has halved, the cores have left their cut bonds behind and the
live couplings near the cores are lower than elsewhere. This file states the simplest mechanism with that law. It is a
model: nothing here shows that the lattice's vortex obeys it.

THE MODEL. A particle at x with bare drag γ₀ > 0 feels a force F and a spring of stiffness κ ≥ 0 toward the centre y of
its well; the well's centre relaxes toward the particle at rate η > 0:
    γ₀ x' = F − κ (x − y),      y' = η (x − y).
The lag l = x − y then obeys l' = F/γ₀ − (κ/γ₀ + η) l.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `steady_speed`: in steady motion (γ₀ v = F − κ l and v = η l) the speed is F / (γ₀ + κ/η) and the lag F / (γ₀ η + κ).
* `effDrag_ge_bare`, `effDrag_antitone`, `effDrag_lt_of_lt`: the effective drag γ₀ + κ/η is at least the bare drag and
  falls as the well relaxes faster (strictly when κ > 0).
* `lag_closed`: l(t) = l∞ + (l₀ − l∞) e^{−(κ/γ₀ + η) t} solves the lag's equation, so every start relaxes to the steady
  lag at rate κ/γ₀ + η; `lag_gap`: the distance to the steady lag at time t ≥ 0 is at most its distance at the start.
* `drag_rescales_time`: if D solves the unit-drag law D' = −Φ(D), then d(t) = D(t/γ) solves γ d' = −Φ(d). A lifetime
  under drag γ is γ times the lifetime at unit drag, for any force law Φ of the geometry.
* `lifetime_two_term` (THE TWO-TERM LAW): (γ₀ + κ/η) T = γ₀ T + κ T/η.
  `ratio_geometry_free`: (κ T)/(γ₀ T) = κ/γ₀. `size_ratio`: for two geometric times, the ratio of the learning terms
  equals the ratio of the bare terms.
* `pair_closes`, `pairTime_scale`: for two members attracting with force A/d at unit drag the separation is
  √(d₀² − 4 A t), gone at d₀²/(4A), and that time grows as the square of the starting separation.

SCOPE (what is NOT shown). The steady-speed form is used as if the force changed slowly against the lag's relaxation
(κ/γ₀ + η); no theorem here bounds the error of that. The well is one spring with one relaxation rate; the lattice's
depression of the couplings is a field. On a periodic lattice a pair half the lattice apart starts at a point of zero
net force and leaves it by noise, which `pair_closes` does not model. κ, γ₀ and the geometric time are not derived from
the coupling rule.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.DressedDrag

open Foundation.Meta

/-- The effective drag of a particle that carries a well relaxing at rate `η`: the bare drag plus `κ/η`. -/
noncomputable def effDrag (γ₀ κ η : ℝ) : ℝ := γ₀ + κ / η

/-- STEADY MOTION: with `γ₀ v = F − κ l` (the particle) and `v = η l` (the well keeps the lag `l`), the speed is
`F / (γ₀ + κ/η)` and the lag `F / (γ₀ η + κ)`. -/
theorem steady_speed {γ₀ κ η F v l : ℝ} (hη : 0 < η) (hγ : 0 < γ₀) (hκ : 0 ≤ κ)
    (hp : γ₀ * v = F - κ * l) (hd : v = η * l) :
    v = F / effDrag γ₀ κ η ∧ l = F / (γ₀ * η + κ) := by
  have hden : 0 < γ₀ * η + κ := by positivity
  have h2 : l * (γ₀ * η + κ) = F := by
    rw [hd] at hp
    calc l * (γ₀ * η + κ) = γ₀ * (η * l) + κ * l := by ring
      _ = F := by linarith
  have hl : l = F / (γ₀ * η + κ) := by
    rw [eq_div_iff hden.ne']
    exact h2
  refine ⟨?_, hl⟩
  have he : effDrag γ₀ κ η = (γ₀ * η + κ) / η := by
    unfold effDrag
    field_simp
  rw [he, hd, hl]
  field_simp

/-- The well never lowers the drag. -/
theorem effDrag_ge_bare {γ₀ κ η : ℝ} (hη : 0 < η) (hκ : 0 ≤ κ) : γ₀ ≤ effDrag γ₀ κ η := by
  unfold effDrag
  have := div_nonneg hκ hη.le
  linarith

/-- A faster well drags less. -/
theorem effDrag_antitone {γ₀ κ η₁ η₂ : ℝ} (hκ : 0 ≤ κ) (h1 : 0 < η₁) (h12 : η₁ ≤ η₂) :
    effDrag γ₀ κ η₂ ≤ effDrag γ₀ κ η₁ := by
  unfold effDrag
  have := div_le_div_of_nonneg_left hκ h1 h12
  linarith

/-- Strictly, when the well has any stiffness. -/
theorem effDrag_lt_of_lt {γ₀ κ η₁ η₂ : ℝ} (hκ : 0 < κ) (h1 : 0 < η₁) (h12 : η₁ < η₂) :
    effDrag γ₀ κ η₂ < effDrag γ₀ κ η₁ := by
  unfold effDrag
  have := div_lt_div_of_pos_left hκ h1 h12
  linarith

/-- THE LAG RELAXES TO ITS STEADY VALUE: `l(t) = l∞ + (l₀ − l∞) e^{−(κ/γ₀ + η) t}`, `l∞ = F / (γ₀ η + κ)`, solves
`l' = F/γ₀ − (κ/γ₀ + η) l`. -/
theorem lag_closed {γ₀ κ η F l₀ : ℝ} (hγ : 0 < γ₀) (hη : 0 < η) (hκ : 0 ≤ κ) (t : ℝ) :
    HasDerivAt (fun s => F / (γ₀ * η + κ) + (l₀ - F / (γ₀ * η + κ)) * Real.exp (-(κ / γ₀ + η) * s))
      (F / γ₀ - (κ / γ₀ + η) *
        (F / (γ₀ * η + κ) + (l₀ - F / (γ₀ * η + κ)) * Real.exp (-(κ / γ₀ + η) * t))) t := by
  have hden : 0 < γ₀ * η + κ := by positivity
  have hγ' : γ₀ ≠ 0 := hγ.ne'
  have hden' : γ₀ * η + κ ≠ 0 := hden.ne'
  have h1 : HasDerivAt (fun s : ℝ => -(κ / γ₀ + η) * s) (-(κ / γ₀ + η)) t := by
    simpa using (hasDerivAt_id t).const_mul (-(κ / γ₀ + η))
  have h2 := (h1.exp).const_mul (l₀ - F / (γ₀ * η + κ))
  have h3 := h2.const_add (F / (γ₀ * η + κ))
  convert h3 using 1
  field_simp
  ring

/-- The distance to the steady lag never grows. -/
theorem lag_gap {γ₀ κ η F l₀ t : ℝ} (hγ : 0 < γ₀) (hη : 0 < η) (hκ : 0 ≤ κ) (ht : 0 ≤ t) :
    |(F / (γ₀ * η + κ) + (l₀ - F / (γ₀ * η + κ)) * Real.exp (-(κ / γ₀ + η) * t)) - F / (γ₀ * η + κ)|
      ≤ |l₀ - F / (γ₀ * η + κ)| := by
  have hrate : 0 ≤ κ / γ₀ + η := by positivity
  have hexp : Real.exp (-(κ / γ₀ + η) * t) ≤ 1 := by
    rw [Real.exp_le_one_iff]
    nlinarith
  have hpos : 0 ≤ Real.exp (-(κ / γ₀ + η) * t) := (Real.exp_pos _).le
  have : (F / (γ₀ * η + κ) + (l₀ - F / (γ₀ * η + κ)) * Real.exp (-(κ / γ₀ + η) * t)) - F / (γ₀ * η + κ)
      = (l₀ - F / (γ₀ * η + κ)) * Real.exp (-(κ / γ₀ + η) * t) := by ring
  rw [this, abs_mul, abs_of_nonneg hpos]
  exact mul_le_of_le_one_right (abs_nonneg _) hexp

/-- A LIFETIME IS THE DRAG TIMES A GEOMETRIC TIME: if `D` solves the unit-drag law `D' = −Φ(D)`, then `d(t) = D(t/γ)`
solves `γ d' = −Φ(d)` (stated as `d' = −Φ(d)/γ`). -/
theorem drag_rescales_time {Φ D : ℝ → ℝ} {γ t : ℝ}
    (hD : HasDerivAt D (-(Φ (D (t / γ)))) (t / γ)) :
    HasDerivAt (fun s => D (s / γ)) (-(Φ (D (t / γ))) / γ) t := by
  have h1 : HasDerivAt (fun s : ℝ => s / γ) (1 / γ) t := by
    simpa using (hasDerivAt_id t).div_const γ
  have h2 := hD.comp t h1
  convert h2 using 1
  ring

/-- THE TWO-TERM LAW: a lifetime `(γ₀ + κ/η) T` is `τ₀ + c/η` with `τ₀ = γ₀ T` and `c = κ T`. -/
theorem lifetime_two_term (γ₀ κ η T : ℝ) : effDrag γ₀ κ η * T = γ₀ * T + κ * T / η := by
  unfold effDrag
  ring

/-- The ratio of the learning term to the bare term does not depend on the geometry. -/
theorem ratio_geometry_free {γ₀ κ T : ℝ} (hγ : γ₀ ≠ 0) (hT : T ≠ 0) : (κ * T) / (γ₀ * T) = κ / γ₀ := by
  field_simp

/-- Between two geometries the learning terms and the bare terms change by the same factor. -/
theorem size_ratio {γ₀ κ T₁ T₂ : ℝ} (hγ : γ₀ ≠ 0) (hκ : κ ≠ 0) (hT : T₁ ≠ 0) :
    (κ * T₂) / (κ * T₁) = (γ₀ * T₂) / (γ₀ * T₁) := by
  field_simp

/-- The time for a pair attracting with force `A/d` to close from `d₀` at unit drag. -/
noncomputable def pairTime (d₀ A : ℝ) : ℝ := d₀ ^ 2 / (4 * A)

/-- AN ATTRACTING PAIR AT UNIT DRAG: `D(t) = √(d₀² − 4 A t)` solves `D' = −2A/D` while the separation is positive
(each member moves at speed `A/D`). -/
theorem pair_closes {d₀ A t : ℝ} (hpos : 0 < d₀ ^ 2 - 4 * A * t) :
    HasDerivAt (fun s => Real.sqrt (d₀ ^ 2 - 4 * A * s)) (-(2 * A) / Real.sqrt (d₀ ^ 2 - 4 * A * t)) t := by
  have h1 : HasDerivAt (fun s : ℝ => d₀ ^ 2 - 4 * A * s) (-(4 * A)) t := by
    have := ((hasDerivAt_id t).const_mul (4 * A)).const_sub (d₀ ^ 2)
    simpa using this
  have h2 := h1.sqrt hpos.ne'
  convert h2 using 1
  have hs : 0 < Real.sqrt (d₀ ^ 2 - 4 * A * t) := Real.sqrt_pos.mpr hpos
  field_simp
  ring

/-- The pair's separation is zero at `pairTime d₀ A`. -/
theorem pair_gone {d₀ A : ℝ} (hA : A ≠ 0) : Real.sqrt (d₀ ^ 2 - 4 * A * pairTime d₀ A) = 0 := by
  unfold pairTime
  have : d₀ ^ 2 - 4 * A * (d₀ ^ 2 / (4 * A)) = 0 := by
    field_simp
    ring
  rw [this, Real.sqrt_zero]

/-- The closing time grows as the square of the starting separation. -/
theorem pairTime_scale (k d₀ A : ℝ) : pairTime (k * d₀) A = k ^ 2 * pairTime d₀ A := by
  unfold pairTime
  ring

def node_steady_speed : NodeMeta :=
  { decl := ``steady_speed, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model: a particle with bare drag, a spring to its well, the well relaxing toward the particle at rate eta (not derived from the coupling rule)"],
    title := "A particle that carries a relaxing well moves under a force F at speed F / (gamma_0 + kappa/eta): the well adds a drag kappa/eta",
    paper := "DressedDrag.lean; v15/DESIGN.md 11.271" }

def node_effDrag_antitone : NodeMeta :=
  { decl := ``effDrag_antitone, rung := 0, kind := .proven, root := .mathematics,
    title := "The effective drag gamma_0 + kappa/eta falls as the well relaxes faster",
    paper := "DressedDrag.lean" }

def node_lag_closed : NodeMeta :=
  { decl := ``lag_closed, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model of steady_speed"],
    title := "The lag between particle and well relaxes to its steady value F / (gamma_0 eta + kappa) at rate kappa/gamma_0 + eta",
    paper := "DressedDrag.lean" }

def node_drag_rescales_time : NodeMeta :=
  { decl := ``drag_rescales_time, rung := 0, kind := .proven, root := .mathematics,
    title := "Under drag gamma the motion is the unit-drag motion run gamma times slower, for any force law of the geometry",
    paper := "DressedDrag.lean" }

def node_lifetime_two_term : NodeMeta :=
  { decl := ``lifetime_two_term, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the steady-speed form used while the force changes slowly (no error bound here)",
                "open: whether a vortex on a lattice whose couplings learn obeys the model (DESIGN 11.271: development on three seeds)"],
    title := "THE TWO-TERM LAW: a lifetime (gamma_0 + kappa/eta) T is tau_0 + c/eta with tau_0 = gamma_0 T and c = kappa T",
    paper := "DressedDrag.lean; v15/DESIGN.md 11.271" }

def node_size_ratio : NodeMeta :=
  { decl := ``size_ratio, rung := 0, kind := .proven, root := .mathematics,
    title := "Between two geometries the learning term and the bare term of the lifetime change by the same factor",
    paper := "DressedDrag.lean" }

def node_pair_closes : NodeMeta :=
  { decl := ``pair_closes, rung := 0, kind := .proven, root := .mathematics,
    imports := ["an attraction A/d between two members in the open plane (a periodic lattice has image forces, not modelled)"],
    title := "A pair attracting with force A/d at unit drag has separation sqrt(d_0^2 - 4 A t), gone at d_0^2/(4A)",
    paper := "DressedDrag.lean" }

end Foundation.Rung0.DressedDrag
