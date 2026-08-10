/-
Rung 0 (substrate) — A COMPACT AUTONOMOUS NON-SETTLING INSTRUMENT.

THE STATEMENT. The current-state vector field J(x,y)=(-y,x) has the explicit
unit-circle orbit (cos t,sin t). The orbit solves the autonomous differential
equation, stays exactly bounded, never reaches a stationary point, and can be
combined with a protected coordinate that remains unchanged.

SCOPE. This is a positive-control existence theorem for a bounded non-gradient
current with protected state. It does NOT show that the Living Mind lattice
generates this current, performs useful thought, pays the current's physical
work budget, or preserves a learned/task-relevant memory.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

/-- The planar skew current used as the bounded non-settling positive control. -/
def rotationDrive (x : ℝ × ℝ) : ℝ × ℝ := (-x.2, x.1)

/-- Its explicit unit-circle orbit. -/
noncomputable def rotationOrbit (t : ℝ) : ℝ × ℝ := (Real.cos t, Real.sin t)

/-- The explicit orbit solves `x' = rotationDrive x`. -/
theorem rotationOrbit_hasDerivAt (t : ℝ) :
    HasDerivAt rotationOrbit (rotationDrive (rotationOrbit t)) t := by
  change HasDerivAt (fun x : ℝ => (Real.cos x, Real.sin x))
    (-Real.sin t, Real.cos t) t
  exact (Real.hasDerivAt_cos t).prodMk (Real.hasDerivAt_sin t)

/-- The orbit remains on the compact unit circle exactly. -/
theorem rotationOrbit_unit (t : ℝ) :
    (rotationOrbit t).1 ^ 2 + (rotationOrbit t).2 ^ 2 = 1 := by
  simp [rotationOrbit, Real.cos_sq_add_sin_sq]

/-- The autonomous drive never vanishes along the orbit, so the orbit never
settles at a stationary point. -/
theorem rotationDrive_rotationOrbit_ne_zero (t : ℝ) :
    rotationDrive (rotationOrbit t) ≠ 0 := by
  intro h
  have h1 : (rotationDrive (rotationOrbit t)).1 = (0 : ℝ × ℝ).1 := congrArg Prod.fst h
  have h2 : (rotationDrive (rotationOrbit t)).2 = (0 : ℝ × ℝ).2 := congrArg Prod.snd h
  simp [rotationDrive, rotationOrbit] at h1 h2
  have : Real.cos t ^ 2 + Real.sin t ^ 2 = 0 := by rw [h2, h1]; norm_num
  rw [Real.cos_sq_add_sin_sq] at this
  norm_num at this

/-- Product the orbit with an arbitrary supplied protected tag. -/
noncomputable def protectedOrbit {M : Type*} (m : M) (t : ℝ) : (ℝ × ℝ) × M :=
  (rotationOrbit t, m)

/-- The protected coordinate is invariant for every time. -/
theorem protectedOrbit_memory {M : Type*} (m : M) (t : ℝ) :
    (protectedOrbit m t).2 = m := rfl

/-- Product vector field with zero velocity in a real protected coordinate. -/
def protectedDrive (state : (ℝ × ℝ) × ℝ) : (ℝ × ℝ) × ℝ :=
  (rotationDrive state.1, 0)

/-- The rotating orbit together with a protected real coordinate solves the
full product autonomous ODE, so invariance is a property of the declared
product dynamics rather than only of a projected constant tag. -/
theorem protectedOrbit_hasDerivAt (m t : ℝ) :
    HasDerivAt (fun s : ℝ => protectedOrbit m s)
      (protectedDrive (protectedOrbit m t)) t := by
  change HasDerivAt (fun s : ℝ => (rotationOrbit s, m))
    (rotationDrive (rotationOrbit t), 0) t
  exact (rotationOrbit_hasDerivAt t).prodMk (hasDerivAt_const t m)

def node_rotationOrbit_hasDerivAt : NodeMeta :=
  { decl := ``rotationOrbit_hasDerivAt, rung := 0, kind := .proven,
    title := "BOUNDED NON-SETTLING POSITIVE CONTROL: the explicit unit-circle orbit solves the autonomous skew-current ODE x'=(-y,x); instrument existence only, not a lattice/thought claim",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C" }

def node_rotationOrbit_unit : NodeMeta :=
  { decl := ``rotationOrbit_unit, rung := 0, kind := .proven,
    title := "COMPACTNESS WITNESS: the autonomous rotation orbit stays exactly on x²+y²=1",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C" }

def node_rotationDrive_rotationOrbit_ne_zero : NodeMeta :=
  { decl := ``rotationDrive_rotationOrbit_ne_zero, rung := 0, kind := .proven,
    title := "NON-SETTLING WITNESS: the skew current never vanishes on its unit-circle orbit; no useful-computation or energetic-sufficiency claim",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C" }

def node_protectedOrbit_memory : NodeMeta :=
  { decl := ``protectedOrbit_memory, rung := 0, kind := .proven,
    title := "PROTECTED PRODUCT TAG: a supplied coordinate of the explicit orbit is constant by construction; no dynamical, learned, or task-memory claim",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C" }

def node_protectedOrbit_hasDerivAt : NodeMeta :=
  { decl := ``protectedOrbit_hasDerivAt, rung := 0, kind := .proven,
    title := "PROTECTED PRODUCT DYNAMICS: rotation paired with zero coordinate velocity solves one bounded autonomous product ODE; the protected value is supplied, not learned or task-tested",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C; follow-up closing the constant-tag dynamics scope" }

end Foundation.Rung0
