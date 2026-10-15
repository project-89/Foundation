/-
Rung 0 (substrate) — the concrete Kuramoto/XY coherence energy. Stage 5 of the ascent-law arc:
INSTANTIATE the abstract gradient-flow law on the ACTUAL physical energy.

The abstract arc (Ascent.lean + LaSalle.lean) proves "gradient flow ⇒ ω-limit ⊆ {∇H=0}" for ANY
Lyapunov `H` on a real Hilbert space. This file supplies the specific `H` the program is about: the
frozen-amplitude (a≡1) Kuramoto/XY energy on a finite weighted graph,
  `H(φ) = − ∑_{i,j} K i j · cos(φ i − φ j)`     (corpus LT-02, file 02 `…pure_math.md:61`),
whose autonomous gradient flow `φ̇ = −∇H` is exactly the Kuramoto phase dynamics
`φ̇_i = ∑_j K i j sin(φ_j − φ_i)` (verified sign, corpus `…pure_math.md:65,109`).

WHAT LANDS HERE (kernel-clean, no Flow needed): `kuramoto_continuous` and `kuramoto_bddBelow`. The
latter is load-bearing for the HARDENED capstone (`…_of_bddBelow`): it shows the one hypothesis that
capstone still takes — `H` bounded below along the trajectory — is GLOBALLY automatic for the Kuramoto
energy (`H ≥ −∑|K i j|`), so convergence is genuinely derived, nothing about the dynamics assumed.

STILL FRONTIER (Stage 6, the substantial remaining work; see STATE.md): (i) `kuramoto_hasGradientAt`
with the transparent coordinate field `(∇H)_k = ∑_j (K k j + K j k) sin(φ k − φ j)` — `HasFDerivAt`
combinators + the `toDual`/`proj` Riesz identification; (ii) packaging the autonomous Kuramoto flow as
a concrete `Flow ℝ (EuclideanSpace ℝ (Fin n))` — mathlib has NO Flow-from-vector-field constructor
(group law via `ODE_solution_unique_univ`, global existence, joint continuity all to be assembled).
Only with (i)+(ii) does the LaSalle capstone fire on the real system end-to-end.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.LaSalle

namespace Foundation.Rung0
open Foundation.Meta Filter Topology

variable {n : ℕ} (K : Fin n → Fin n → ℝ)

/-- The frozen-amplitude Kuramoto/XY coherence energy on a finite graph with couplings `K`:
`H(φ) = − ∑_{i,j} K i j · cos(φ i − φ j)` (corpus LT-02 `…pure_math.md:61`, a≡1). The arrow the program
ascends is `−H` (coherence); the substrate descends `H`. -/
noncomputable def kuramotoEnergy (φ : EuclideanSpace ℝ (Fin n)) : ℝ :=
  - ∑ i : Fin n, ∑ j : Fin n, K i j * Real.cos (φ i - φ j)

/-- The Kuramoto energy is continuous (finite sum of `cos` of continuous coordinate differences).
Discharges the capstone's `hH`. -/
theorem kuramoto_continuous : Continuous (kuramotoEnergy K) := by
  unfold kuramotoEnergy
  refine (continuous_finset_sum _ (fun i _ => continuous_finset_sum _ (fun j _ => ?_))).neg
  exact continuous_const.mul
    (Real.continuous_cos.comp ((EuclideanSpace.proj i).continuous.sub (EuclideanSpace.proj j).continuous))

/-- **The Kuramoto energy is bounded below**, globally: `H(φ) ≥ −∑_{i,j} |K i j|` (from `cos ≤ 1` and
`K i j · cos ≤ |K i j|`). This is the hypothesis `hbdd` of the HARDENED capstone
`lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow` — so for the real coherence energy that
capstone's convergence is DERIVED, not assumed: nothing about the dynamics is taken on faith. -/
theorem kuramoto_bddBelow : BddBelow (Set.range (kuramotoEnergy K)) := by
  refine ⟨- ∑ i : Fin n, ∑ j : Fin n, |K i j|, ?_⟩
  rintro _ ⟨φ, rfl⟩
  show - ∑ i : Fin n, ∑ j : Fin n, |K i j| ≤ kuramotoEnergy K φ
  rw [kuramotoEnergy, neg_le_neg_iff]
  refine Finset.sum_le_sum (fun i _ => Finset.sum_le_sum (fun j _ => ?_))
  calc K i j * Real.cos (φ i - φ j)
      ≤ |K i j * Real.cos (φ i - φ j)| := le_abs_self _
    _ = |K i j| * |Real.cos (φ i - φ j)| := abs_mul _ _
    _ ≤ |K i j| * 1 := by
        exact mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (abs_nonneg _)
    _ = |K i j| := mul_one _

open InnerProductSpace in
/-- The Kuramoto gradient field, in vector (Riesz) form: a sum of scaled basis-difference vectors
`∇H(φ) = ∑_{i,j} K i j · sin(φ i − φ j) · (eᵢ − eⱼ)`. Coordinate-wise this is the physical field
`(∇H)_k = ∑_j (K k j + K j k) sin(φ k − φ j)`, so the gradient flow `φ̇ = −∇H` is the Kuramoto phase
dynamics. -/
noncomputable def kuramotoGrad (φ : EuclideanSpace ℝ (Fin n)) : EuclideanSpace ℝ (Fin n) :=
  ∑ i : Fin n, ∑ j : Fin n,
    (K i j * Real.sin (φ i - φ j)) • (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))

open InnerProductSpace in
/-- **The Kuramoto energy has gradient `kuramotoGrad` at every point.** Kernel-certified via the
`HasFDerivAt` combinator chain (coordinate fderiv `PiLp.hasFDerivAt_apply` → `.sub` → `.cos` →
`.const_smul` → `.sum`) plus the Riesz identification `toDual(eᵢ) = projᵢ`. The load-bearing
instantiation: with it, the abstract gradient-flow descent (`gradientFlow_hasDerivAt`) fires on the
ACTUAL coherence energy. -/
theorem kuramoto_hasGradientAt (φ : EuclideanSpace ℝ (Fin n)) :
    HasGradientAt (kuramotoEnergy K) (kuramotoGrad K φ) φ := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have hbuild : HasFDerivAt (kuramotoEnergy K)
      (-(∑ i : Fin n, ∑ j : Fin n,
          (K i j) • ((-Real.sin (φ i - φ j)) •
            ((EuclideanSpace.proj i : StrongDual ℝ (EuclideanSpace ℝ (Fin n))) - EuclideanSpace.proj j)))) φ := by
    apply HasFDerivAt.neg
    refine HasFDerivAt.fun_sum (fun i _ => HasFDerivAt.fun_sum (fun j _ => ?_))
    exact ((((PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := φ) (i := i))).sub
      (PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := φ) (i := j))).cos).const_smul (K i j)
  have heq : (toDual ℝ (EuclideanSpace ℝ (Fin n))) (kuramotoGrad K φ)
      = -(∑ i : Fin n, ∑ j : Fin n,
          (K i j) • ((-Real.sin (φ i - φ j)) •
            ((EuclideanSpace.proj i : StrongDual ℝ (EuclideanSpace ℝ (Fin n))) - EuclideanSpace.proj j))) := by
    ext w
    simp only [kuramotoGrad, toDual_apply_apply, sum_inner, real_inner_smul_left, inner_sub_left,
      EuclideanSpace.inner_single_left, map_one, one_mul, ContinuousLinearMap.neg_apply,
      ContinuousLinearMap.coe_sum', Finset.sum_apply, ContinuousLinearMap.smul_apply,
      ContinuousLinearMap.sub_apply, EuclideanSpace.coe_proj, smul_eq_mul]
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  rw [heq]; exact hbuild

/-- **Gradient-flow descent on the ACTUAL Kuramoto energy.** Along any trajectory following
`φ̇ = −∇H` for the real coherence energy, `dH/dt ≤ 0`. This is the abstract `gradientFlow_descent`
(Ascent.lean) fired on `kuramotoEnergy` via `kuramoto_hasGradientAt` — the genuine LT-02 Prop-3.1
descent, no longer abstract. -/
theorem kuramoto_gradientFlow_descent (traj : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htraj : HasDerivAt traj (-(kuramotoGrad K (traj t))) t) :
    deriv (fun s => kuramotoEnergy K (traj s)) t ≤ 0 :=
  gradientFlow_descent (kuramoto_hasGradientAt K (traj t)) htraj

open InnerProductSpace in
/-- **The ascent law for the real Kuramoto system — modulo only the flow construction.** Given a
genuine `Flow ϕ` that IS the Kuramoto gradient flow (`hflow`: velocity `−∇H` at every basepoint),
every ω-limit point is a critical point of the actual coherence energy: `∇H y = 0`. Everything else
the hardened capstone needs — `H` continuous, `H` has gradient `kuramotoGrad` everywhere, `H` bounded
below — is DISCHARGED here for the real energy (`kuramoto_continuous`, `kuramoto_hasGradientAt`,
`kuramoto_bddBelow`). The single remaining hypothesis `hflow` is exactly the Flow-construction frontier
(Stage 6): mathlib has no Flow-from-vector-field constructor, so packaging the Kuramoto ODE as a
`Flow ℝ (EuclideanSpace ℝ (Fin n))` (global existence + group law via `ODE_solution_unique_univ` +
joint continuity) is the named remaining work. With that one node, the genuine "Kuramoto coherence
dynamics converge to phase-locked modes" is fully kernel-certified. -/
theorem kuramoto_lasalle (ϕ : Flow ℝ (EuclideanSpace ℝ (Fin n)))
    (x : EuclideanSpace ℝ (Fin n))
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(kuramotoGrad K z)) 0) :
    ∀ y ∈ omegaLimit atTop ϕ {x}, kuramotoGrad K y = 0 :=
  lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow ϕ (kuramotoEnergy K) (kuramotoGrad K)
    (kuramoto_continuous K) x (kuramoto_hasGradientAt K) hflow
    ((kuramoto_bddBelow K).mono (Set.range_comp_subset_range (fun t => ϕ t x) (kuramotoEnergy K)))

/-- Node records — the concrete Kuramoto energy (Stage 5 of the ascent-law arc), Rung 0. -/
def node_kuramoto_hasGradientAt : NodeMeta :=
  { decl := ``kuramoto_hasGradientAt, rung := 0, kind := .proven, root := .rooted,
    title := "Kuramoto energy has gradient ∇H = ∑ K_ij sin(φ_i−φ_j)(e_i−e_j) at every point (HasFDerivAt chain + Riesz toDual(e_i)=proj_i)",
    paper := "corpus LT-02 …pure_math.md:109 (gradient sign); Ascent-law arc Stage 5/6" }

def node_kuramoto_gradientFlow_descent : NodeMeta :=
  { decl := ``kuramoto_gradientFlow_descent, rung := 0, kind := .proven, root := .rooted,
    title := "Descent on the ACTUAL Kuramoto energy: φ̇=−∇H ⇒ dH/dt≤0 (abstract gradientFlow_descent fired on kuramotoEnergy — genuine LT-02 Prop 3.1)",
    paper := "corpus LT-02 …pure_math.md:119,127; instantiates Ascent.lean gradientFlow_descent" }

def node_kuramoto_lasalle : NodeMeta :=
  { decl := ``kuramoto_lasalle, rung := 0, kind := .proven, root := .rooted,
    title := "Ascent law for the REAL Kuramoto system (modulo Flow): Kuramoto gradient flow ⇒ ω-limit ⊆ {∇H=0}; discharges hH/hgrad/hbdd, only hflow (Flow construction) frontier",
    paper := "instantiates lasalle_…_of_bddBelow on kuramotoEnergy; LT-02 Thm 6.1 (genuine, non-circular)" }

def node_kuramoto_continuous : NodeMeta :=
  { decl := ``kuramoto_continuous, rung := 0, kind := .proven, root := .rooted,
    title := "Kuramoto/XY energy H(φ) = −∑ K_ij cos(φ_i−φ_j) is continuous (discharges the capstone's hH on the real energy)",
    paper := "corpus LT-02 …pure_math.md:61 (energy); Ascent-law arc Stage 5 (Kuramoto instantiation)" }

def node_kuramoto_bddBelow : NodeMeta :=
  { decl := ``kuramoto_bddBelow, rung := 0, kind := .proven, root := .rooted,
    title := "Kuramoto energy bounded below H ≥ −∑|K_ij| (makes the hardened capstone's hbdd AUTOMATIC for the real system ⇒ convergence derived, not assumed)",
    paper := "corpus LT-02 …pure_math.md:170,575 (bounded-below invoked, not proved there); discharges lasalle_…_of_bddBelow hbdd" }

end Foundation.Rung0
