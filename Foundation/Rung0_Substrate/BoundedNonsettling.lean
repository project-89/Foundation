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

/-! ### A protected scalar that load-bearingly selects the positive-control current. -/

/-- Positive-control orbit whose angular velocity is selected by a supplied protected scalar.

The value `m` is supplied, not learned or retrieved. This construction is not an oscillator-lattice
realization and makes no useful-computation or energetic-sufficiency claim. -/
noncomputable def memoryConditionedOrbit (ω : ℝ → ℝ) (m t : ℝ) : (ℝ × ℝ) × ℝ :=
  (rotationOrbit (ω m * t), m)

/-- Autonomous product current: the protected coordinate selects angular speed and itself has
zero velocity. -/
def memoryConditionedDrive (ω : ℝ → ℝ) (state : (ℝ × ℝ) × ℝ) :
    (ℝ × ℝ) × ℝ :=
  ((ω state.2) • rotationDrive state.1, 0)

/-- The memory-conditioned orbit solves its declared autonomous product ODE exactly. -/
theorem memoryConditionedOrbit_hasDerivAt (ω : ℝ → ℝ) (m t : ℝ) :
    HasDerivAt (fun s : ℝ => memoryConditionedOrbit ω m s)
      (memoryConditionedDrive ω (memoryConditionedOrbit ω m t)) t := by
  change HasDerivAt (fun s : ℝ => (rotationOrbit (ω m * s), m))
    ((ω m) • rotationDrive (rotationOrbit (ω m * t)), 0) t
  have hphase : HasDerivAt (fun s : ℝ => rotationOrbit (ω m * s))
      ((ω m) • rotationDrive (rotationOrbit (ω m * t))) t := by
    have hinner : HasDerivAt (fun s : ℝ => ω m * s) (ω m) t :=
      hasDerivAt_const_mul (ω m)
    exact (rotationOrbit_hasDerivAt (ω m * t)).scomp t hinner
  exact hphase.prodMk (hasDerivAt_const t m)

/-- The phase component stays exactly on the unit circle. -/
theorem memoryConditionedOrbit_unit (ω : ℝ → ℝ) (m t : ℝ) :
    (memoryConditionedOrbit ω m t).1.1 ^ 2 +
      (memoryConditionedOrbit ω m t).1.2 ^ 2 = 1 := by
  exact rotationOrbit_unit (ω m * t)

/-- The supplied protected coordinate is invariant along the explicit orbit. -/
theorem memoryConditionedOrbit_memory (ω : ℝ → ℝ) (m t : ℝ) :
    (memoryConditionedOrbit ω m t).2 = m := rfl

/-- Along the explicit orbit, the full vector field vanishes exactly when the supplied protected
scalar selects zero angular frequency. -/
theorem memoryConditionedDrive_orbit_eq_zero_iff (ω : ℝ → ℝ) (m t : ℝ) :
    memoryConditionedDrive ω (memoryConditionedOrbit ω m t) = 0 ↔ ω m = 0 := by
  constructor
  · intro h
    have hphase : (ω m) • rotationDrive (rotationOrbit (ω m * t)) = 0 :=
      congrArg Prod.fst h
    rcases smul_eq_zero.mp hphase with hfreq | hdrive
    · exact hfreq
    · exact False.elim (rotationDrive_rotationOrbit_ne_zero (ω m * t) hdrive)
  · intro hfreq
    simp [memoryConditionedDrive, memoryConditionedOrbit, hfreq]

/-- Exact scoped non-settling criterion: the declared drive is nonzero along this orbit iff the
supplied protected scalar selects nonzero angular frequency. -/
theorem memoryConditionedDrive_orbit_ne_zero_iff (ω : ℝ → ℝ) (m t : ℝ) :
    memoryConditionedDrive ω (memoryConditionedOrbit ω m t) ≠ 0 ↔ ω m ≠ 0 := by
  exact not_congr (memoryConditionedDrive_orbit_eq_zero_iff ω m t)

/-- At the common phase state `(1,0)`, unequal selected frequencies give unequal phase
velocities. Thus the supplied protected coordinate is load-bearing for this declared vector
field, rather than a decorative constant tag. -/
theorem memoryConditionedDrive_depends_on_memory (ω : ℝ → ℝ) (m₁ m₂ : ℝ)
    (hω : ω m₁ ≠ ω m₂) :
    (memoryConditionedDrive ω ((1, 0), m₁)).1 ≠
      (memoryConditionedDrive ω ((1, 0), m₂)).1 := by
  intro h
  have hsnd := congrArg Prod.snd h
  simp [memoryConditionedDrive, rotationDrive] at hsnd
  exact hω hsnd

/-- Concrete non-vacuity witness: with the identity frequency law, supplied memories `1` and `2`
select different phase velocities at the same phase point. A constant-frequency mutation cannot
satisfy this theorem. -/
theorem memoryConditionedDrive_identity_witness :
    (memoryConditionedDrive id ((1, 0), 1)).1 ≠
      (memoryConditionedDrive id ((1, 0), 2)).1 := by
  exact memoryConditionedDrive_depends_on_memory id 1 2 (by norm_num)

def node_rotationOrbit_hasDerivAt : NodeMeta :=
  { decl := ``rotationOrbit_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "BOUNDED NON-SETTLING POSITIVE CONTROL: the explicit unit-circle orbit solves the autonomous skew-current ODE x'=(-y,x); instrument existence only, not a lattice/thought claim",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C" }

def node_rotationOrbit_unit : NodeMeta :=
  { decl := ``rotationOrbit_unit, rung := 0, kind := .proven, root := .mathematics,
    title := "COMPACTNESS WITNESS: the autonomous rotation orbit stays exactly on x²+y²=1",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C" }

def node_rotationDrive_rotationOrbit_ne_zero : NodeMeta :=
  { decl := ``rotationDrive_rotationOrbit_ne_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "NON-SETTLING WITNESS: the skew current never vanishes on its unit-circle orbit; no useful-computation or energetic-sufficiency claim",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C" }

def node_protectedOrbit_memory : NodeMeta :=
  { decl := ``protectedOrbit_memory, rung := 0, kind := .proven, root := .mathematics,
    title := "PROTECTED PRODUCT TAG: a supplied coordinate of the explicit orbit is constant by construction; no dynamical, learned, or task-memory claim",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C" }

def node_protectedOrbit_hasDerivAt : NodeMeta :=
  { decl := ``protectedOrbit_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "PROTECTED PRODUCT DYNAMICS: rotation paired with zero coordinate velocity solves one bounded autonomous product ODE; the protected value is supplied, not learned or task-tested",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-C; follow-up closing the constant-tag dynamics scope" }

def node_memoryConditionedOrbit_hasDerivAt : NodeMeta :=
  { decl := ``memoryConditionedOrbit_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "MEMORY-CONDITIONED POSITIVE CONTROL: (rotationOrbit (ω(m)t),m) solves the declared autonomous product ODE with phase velocity ω(m) rotationDrive and zero protected-coordinate velocity; supplied scalar only, not learned memory",
    paper := "LMFORMAL-0016" }

def node_memoryConditionedOrbit_unit : NodeMeta :=
  { decl := ``memoryConditionedOrbit_unit, rung := 0, kind := .proven, root := .mathematics,
    title := "MEMORY-CONDITIONED BOUND: the explicit phase component remains exactly on x²+y²=1 for every supplied frequency law, memory value, and time",
    paper := "LMFORMAL-0016" }

def node_memoryConditionedOrbit_memory : NodeMeta :=
  { decl := ``memoryConditionedOrbit_memory, rung := 0, kind := .proven, root := .mathematics,
    title := "MEMORY-CONDITIONED INVARIANT: the supplied protected scalar is constant along the explicit product orbit by construction; no write, retention, retrieval, or task-memory claim",
    paper := "LMFORMAL-0016" }

def node_memoryConditionedDrive_orbit_ne_zero_iff : NodeMeta :=
  { decl := ``memoryConditionedDrive_orbit_ne_zero_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "EXACT NON-SETTLING CRITERION: along the explicit memory-conditioned orbit the declared autonomous drive is nonzero iff ω(m)≠0; positive-control statement only",
    paper := "LMFORMAL-0016" }

def node_memoryConditionedDrive_depends_on_memory : NodeMeta :=
  { decl := ``memoryConditionedDrive_depends_on_memory, rung := 0, kind := .proven, root := .mathematics,
    title := "LOAD-BEARING CONDITIONING: at the common phase point (1,0), unequal ω(m₁) and ω(m₂) give unequal phase velocities; no learned-memory or lattice-realization claim",
    paper := "LMFORMAL-0016" }

def node_memoryConditionedDrive_identity_witness : NodeMeta :=
  { decl := ``memoryConditionedDrive_identity_witness, rung := 0, kind := .proven, root := .mathematics,
    title := "NON-VACUITY WITNESS: ω=id with supplied m=1 versus m=2 yields distinct velocities at the same phase point, so a constant-frequency mutation cannot satisfy the result",
    paper := "LMFORMAL-0016" }

end Foundation.Rung0
