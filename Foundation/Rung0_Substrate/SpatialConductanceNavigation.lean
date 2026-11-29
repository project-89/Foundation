/-
Rung 0 (substrate) — SPATIAL CONDUCTANCE NAVIGATION & SCREENED-POISSON STANDING-WAVE PHYSICS
(rooting the `d419` / `d420` spatial place-oscillator conductance lattice onto the canonical
`Rung0_Substrate` trunk: `Primitives.Coupling`, `Spine.energy`, `SpineDrive.clampCoupling`,
and `GroundedLaplacian`).

THE PHYSICS:
On a finite place-oscillator lattice `ι` with symmetric non-negative bond conductance
`g : Coupling ι` (`g u v = g v u`, `0 ≤ (g u v : ℝ)`), diffusivity `D > 0`, site screening
`κ : ι → ℝ` (`κ u > 0`), and non-negative target source `S : ι → ℝ`:
- The strictly convex screened-Poisson Dirichlet energy is
    `E(ψ) = (D / 4) ∑_{u,v} g_{uv} (ψ_u − ψ_v)² + (1 / 2) ∑_u κ_u ψ_u² − ∑_u S_u ψ_u`
  (matching `d419_maze_engine.py::_nb_wave_energy` and `d420_engine.py::_nb_wave_energy`,
  where each undirected bond `{u, v}` is summed once with factor `D / 2`, equal to `(D / 4)`
  over ordered pairs `(u, v)`).
- Its gradient is `(∇E(ψ))_u = (L_κ ψ)_u − S_u`, where the screened Laplacian is
    `(L_κ ψ)_u = D ∑_v g_{uv} (ψ_u − ψ_v) + κ_u ψ_u`.
- The homogeneous quadratic energy `E(ψ; S = 0)` IS the exact second-order small-angle
  expansion `(1 / 2) d²/ds²|₀` of the canonical Spine energy `Spine.energy` on the
  `SpineDrive.clampCoupling` system with inter-site coupling `(D / 2) g` and site-to-ground
  screening clamp `κ` around a synchronized reference phase `θ₀`.

WHAT THIS MODULE PROVES (kernel-checked; zero `sorry`, zero custom axioms; Mathlib +
`Primitives` + `Spine` + `SpineDrive` + `GroundedLaplacian`):
1. `screenedLaplacian_quadform_posDef` (`.rooted` via `GroundedLaplacian.grounded_quadform_posDef`):
   For symmetric `g : Coupling ι`, `D ≥ 0`, `κ > 0`, and `h ≠ 0`, `0 < ∑ u, h u * (L_κ h) u`.
2. `screenedLaplacian_bijective` (`.rooted`):
   `L_κ` is bijective on `ι → ℝ`, yielding a unique equilibrium `ψ*` with `L_κ ψ* = S`.
3. `screenedPoisson_unique_global_min` (`.rooted`):
   Exact identity `E(ψ* + h) − E(ψ*) = (1 / 2) ∑ u, h u * (L_κ h) u`, certifying `ψ*` as the
   unique strict global minimizer of `E`.
4. `m_matrix_nonneg_of_source_nonneg` & `strict_positivity_on_connected_component` (`.rooted`):
   Discrete minimum principle (`S ≥ 0 ⇒ ψ* ≥ 0`) and `Relation.ReflTransGen` propagation along
   positive-conductance bonds (`0 < S u₀` and `u` reachable from `u₀` via `g > 0` ⇒ `0 < ψ* u`).
5. `no_spurious_interior_maxima` (`.rooted` — core maze-escape theorem):
   At any source-free site (`S u = 0`) with `0 < ψ u`:
   (a) even off-equilibrium, whenever the local residual satisfies `|L_κ ψ u − S u| < κ u * ψ u`,
       there exists a positively bonded neighbor `v` (`0 < g u v`) with `ψ u < ψ v` strictly;
   (b) at exact equilibrium (`L_κ ψ = S`), there exists a positively bonded neighbor `v` achieving
       the quantitative ascent margin `(1 + κ u / (D * vertexDeg g u)) * ψ u ≤ ψ v` (`ψ u < ψ v`);
   (c) composing with finiteness (`exists_strictly_increasing_path_to_source`): when `S ≥ 0`, every
       site with `0 < ψ u` reaches some positive-source site `w` (`0 < S w`) along a strictly
       increasing positive-conductance bond chain.
6. `gershgorin_spectral_bound` & `explicit_euler_lyapunov_descent` (`.rooted`):
   `∑ u, h u * (L_κ h) u ≤ (2 * D * d_max + κ_max) * ∑ u, (h u)²` (on a 4-neighbor grid with
   `g ≤ 1` and zero self-loops, `d_max = 4` gives `8 D + κ_max`, certifying `dt ≤ 1.60 / (8 D + κ_max)`
   strict Lyapunov descent for simultaneous Euler updates), explicit per-step descent bound
   `E(ψ − dt • ∇E ψ) − E(ψ) ≤ −dt (1 − (dt / 2)(2 D d_max + κ_max)) ‖∇E ψ‖²`, and separate
   positivity invariance under `dt * (D * d_max + κ_max) ≤ 1`.
7. `zero_flux_and_component_decoupling_across_cut` (`.rooted`):
   Across any zero-conductance cut wall (`∀ u ∈ A, ∀ v ∉ A, g u v = 0`): cross-cut Dirichlet
   sum is `0`, `E` splits additively across `A` and `Aᶜ`, `S|_A = 0 ⇒ ψ*|_A ≡ 0` regardless of
   `S|_{Aᶜ}`, and bond-weighted flux has exact zero bleed across cut bonds.
8. `small_angle_spine_dirichlet_bridge` (`.rooted` onto `Spine.energy`, `SpineDrive.clampCoupling`,
   `GroundedLaplacian.kuramotoLine_secondDeriv`):
   At synchronized phase `θ₀`, `(1 / 2) d²/ds²|₀ Spine.energy (clampCoupling ((D/2) g) κ) (θ₀ + s ψ, θ₀)`
   equals `screenedEnergy g D κ 0 ψ = (1 / 2) ∑ u, ψ u * (L_κ ψ) u` identically, first derivative
   vanishes, and `0 ≤ E_spine(θ₀ + ψ) − E_spine(θ₀) ≤ screenedEnergy g D κ 0 ψ` globally.

SCOPE (honest; do not round up):
- Fixed conductance `g : Coupling ι`, fixed screening `κ`, and fixed source `S`. Does not
  formalize whisker raycasting, anti-Hebbian bond plasticity updates, or visit-fatigue ODEs.
- `small_angle_spine_dirichlet_bridge` roots the homogeneous (`S = 0`, `Fin n`, `NNReal` `D` and `κ`)
  quadratic form onto `Spine.energy`; Theorems 1–7 operate on the substrate `Coupling ι` carrier with
  general real `S`.
- Simultaneous explicit Euler Lyapunov descent requires `dt * (2 D d_max + κ_max) < 2`, whereas
  positivity invariance requires the separate step bound `dt * (D d_max + κ_max) ≤ 1` (which does
  not automatically follow from `dt ≤ 1.60 / (8 D + κ_max)` when `κ_max > (8 / 3) D` unless `dt_max`
  binds). Empirical finite-precision Numba runtime behavior in `d419`/`d420` is outside kernel scope.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineDrive
import Foundation.Rung0_Substrate.GroundedLaplacian

namespace Foundation.Rung0.SpatialConductanceNavigation

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.SpineDrive
open scoped BigOperators

section Lattice

variable {ι : Type*} [Fintype ι]

/-! ## Definitions over Substrate Coupling `g : Coupling ι` -/

/-- The quadratic Dirichlet bond energy `(D / 4) * ∑ u, ∑ v, g u v * (ψ u - ψ v)²`
(counting each undirected bond `{u, v}` twice in the ordered sum, matching `0.5 * D * ∑_{e} g_e (Δψ_e)²`). -/
noncomputable def dirichletEnergy (g : Coupling ι) (D : ℝ) (ψ : ι → ℝ) : ℝ :=
  (D / 4) * ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) ^ 2

/-- The strictly convex screened-Poisson Lyapunov energy on a spatial place-oscillator lattice:
`E(ψ) = (D / 4) ∑_{u,v} g_{uv} (ψ_u − ψ_v)² + (1 / 2) ∑_u κ_u ψ_u² − ∑_u S_u ψ_u`. -/
noncomputable def screenedEnergy (g : Coupling ι) (D : ℝ) (κ S ψ : ι → ℝ) : ℝ :=
  dirichletEnergy g D ψ + (1 / 2) * ∑ u : ι, κ u * (ψ u) ^ 2 - ∑ u : ι, S u * ψ u

/-- The screened graph Laplacian operator `(L_κ ψ) u = D ∑_v g_{uv} (ψ_u − ψ_v) + κ_u ψ_u`. -/
noncomputable def screenedLaplacian (g : Coupling ι) (D : ℝ) (κ ψ : ι → ℝ) (u : ι) : ℝ :=
  D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) + κ u * ψ u

/-- The Euclidean gradient of `screenedEnergy`: `(∇E(ψ))_u = (L_κ ψ)_u − S_u`. -/
noncomputable def energyGrad (g : Coupling ι) (D : ℝ) (κ S ψ : ι → ℝ) (u : ι) : ℝ :=
  screenedLaplacian g D κ ψ u - S u

/-- One explicit Euler gradient-descent step on `screenedEnergy`:
`ψ_{t+1} = ψ_t − dt • ∇E(ψ_t)`. -/
noncomputable def eulerStep (g : Coupling ι) (D : ℝ) (κ S : ι → ℝ) (dt : ℝ) (ψ : ι → ℝ) (u : ι) : ℝ :=
  ψ u - dt * energyGrad g D κ S ψ u

/-- Weighted degree of vertex `u` in conductance lattice `g`: `d_u = ∑_v g_{uv}`. -/
noncomputable def vertexDeg (g : Coupling ι) (u : ι) : ℝ :=
  ∑ v : ι, (g u v : ℝ)

/-- Positive-conductance adjacency step relation `0 < g_{uv}` (used with `Relation.ReflTransGen`). -/
def bondStep (g : Coupling ι) (u v : ι) : Prop :=
  0 < (g u v : ℝ)

/-- Bond-weighted flux / discrete gradient of a scalar potential `Φ` across ordered bond `(u, v)`. -/
noncomputable def bondFlux (g : Coupling ι) (Φ : ι → ℝ) (u v : ι) : ℝ :=
  (g u v : ℝ) * (Φ v - Φ u)

/-- Regional energy restricted to a vertex subset `B : Finset ι`. -/
noncomputable def regionEnergy (g : Coupling ι) (D : ℝ) (κ S ψ : ι → ℝ) (B : Finset ι) : ℝ :=
  (D / 4) * ∑ u ∈ B, ∑ v ∈ B, (g u v : ℝ) * (ψ u - ψ v) ^ 2
    + (1 / 2) * ∑ u ∈ B, κ u * (ψ u) ^ 2
    - ∑ u ∈ B, S u * ψ u

/-! ## Bilinear & Quadratic Form Identities -/

/-- Bilinear Dirichlet identity for symmetric conductance `g`:
`∑_u φ_u * (D ∑_v g_{uv} (ψ_u − ψ_v)) = (D / 2) ∑_{u,v} g_{uv} (φ_u − φ_v) (ψ_u − ψ_v)`. -/
theorem laplacian_bilinear_eq (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    (D : ℝ) (φ ψ : ι → ℝ) :
    (∑ u : ι, φ u * (D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v)))
      = (D / 2) * ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (φ u - φ v) * (ψ u - ψ v) := by
  have h1 : (∑ u : ι, φ u * (D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v)))
      = D * ∑ u : ι, ∑ v : ι, (g u v : ℝ) * φ u * (ψ u - ψ v) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun v _ => by ring
  have hswap : (∑ u : ι, ∑ v : ι, (g u v : ℝ) * φ u * (ψ u - ψ v))
      = ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (-φ v) * (ψ u - ψ v) := by
    conv_lhs => rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun u _ => Finset.sum_congr rfl fun v _ => ?_
    rw [hg v u]
    ring
  have hdouble : 2 * (∑ u : ι, ∑ v : ι, (g u v : ℝ) * φ u * (ψ u - ψ v))
      = ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (φ u - φ v) * (ψ u - ψ v) := by
    calc 2 * (∑ u : ι, ∑ v : ι, (g u v : ℝ) * φ u * (ψ u - ψ v))
        = (∑ u : ι, ∑ v : ι, (g u v : ℝ) * φ u * (ψ u - ψ v))
          + (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (-φ v) * (ψ u - ψ v)) := by
            rw [← hswap]; ring
      _ = ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (φ u - φ v) * (ψ u - ψ v) := by
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun u _ => ?_
            rw [← Finset.sum_add_distrib]
            exact Finset.sum_congr rfl fun v _ => by ring
  rw [h1, ← hdouble]
  ring

/-- Quadratic form identity for the screened Laplacian (symmetric `g`):
`∑_u h_u (L_κ h)_u = (D / 2) ∑_{u,v} g_{uv} (h_u − h_v)² + ∑_u κ_u h_u²`. -/
theorem screenedLaplacian_quadform_eq (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    (D : ℝ) (κ h : ι → ℝ) :
    (∑ u : ι, h u * screenedLaplacian g D κ h u)
      = (D / 2) * (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (h u - h v) ^ 2)
        + ∑ u : ι, κ u * (h u) ^ 2 := by
  have hsplit : (∑ u : ι, h u * screenedLaplacian g D κ h u)
      = (∑ u : ι, h u * (D * ∑ v : ι, (g u v : ℝ) * (h u - h v)))
        + ∑ u : ι, κ u * (h u) ^ 2 := by
    unfold screenedLaplacian
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun u _ => by ring
  rw [hsplit, laplacian_bilinear_eq g hg D h h]
  congr 1
  congr 1
  refine Finset.sum_congr rfl fun u _ => Finset.sum_congr rfl fun v _ => by ring

/-- Exact quadratic Taylor expansion of `screenedEnergy` around any field `ψ` and perturbation `δ`:
`E(ψ + δ) − E(ψ) = ∑_u δ_u (∇E(ψ))_u + (1 / 2) ∑_u δ_u (L_κ δ)_u`. -/
theorem screenedEnergy_add_eq (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    (D : ℝ) (κ S ψ δ : ι → ℝ) :
    screenedEnergy g D κ S (ψ + δ) - screenedEnergy g D κ S ψ
      = (∑ u : ι, δ u * energyGrad g D κ S ψ u)
        + (1 / 2) * ∑ u : ι, δ u * screenedLaplacian g D κ δ u := by
  have hdir : dirichletEnergy g D (ψ + δ) - dirichletEnergy g D ψ
      = (∑ u : ι, δ u * (D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v)))
        + dirichletEnergy g D δ := by
    rw [laplacian_bilinear_eq g hg D δ ψ]
    unfold dirichletEnergy
    have hdiff : (∑ u : ι, ∑ v : ι, (g u v : ℝ) * ((ψ + δ) u - (ψ + δ) v) ^ 2)
        - (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) ^ 2)
        = 2 * (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (δ u - δ v) * (ψ u - ψ v))
          + (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (δ u - δ v) ^ 2) := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun u _ => ?_
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun v _ => ?_
      simp only [Pi.add_apply]
      ring
    linear_combination (D / 4) * hdiff
  have hscr : (1 / 2 : ℝ) * (∑ u : ι, κ u * ((ψ + δ) u) ^ 2)
      - (1 / 2 : ℝ) * (∑ u : ι, κ u * (ψ u) ^ 2)
      = (∑ u : ι, δ u * (κ u * ψ u)) + (1 / 2 : ℝ) * (∑ u : ι, κ u * (δ u) ^ 2) := by
    have hdiff : (∑ u : ι, κ u * ((ψ + δ) u) ^ 2) - (∑ u : ι, κ u * (ψ u) ^ 2)
        = 2 * (∑ u : ι, δ u * (κ u * ψ u)) + (∑ u : ι, κ u * (δ u) ^ 2) := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun u _ => ?_
      simp only [Pi.add_apply]
      ring
    linarith
  have hsrc : (∑ u : ι, S u * (ψ + δ) u) - (∑ u : ι, S u * ψ u)
      = ∑ u : ι, δ u * S u := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun u _ => ?_
    simp only [Pi.add_apply]
    ring
  have hgrad : (∑ u : ι, δ u * energyGrad g D κ S ψ u)
      = (∑ u : ι, δ u * (D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v)))
        + (∑ u : ι, δ u * (κ u * ψ u))
        - (∑ u : ι, δ u * S u) := by
    unfold energyGrad screenedLaplacian
    rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun u _ => by ring
  have hquad : (1 / 2 : ℝ) * (∑ u : ι, δ u * screenedLaplacian g D κ δ u)
      = dirichletEnergy g D δ + (1 / 2 : ℝ) * ∑ u : ι, κ u * (δ u) ^ 2 := by
    rw [screenedLaplacian_quadform_eq g hg D κ δ]
    unfold dirichletEnergy
    ring
  unfold screenedEnergy
  linarith

/-! ## Theorem 1: Positive-Definiteness via `GroundedLaplacian.grounded_quadform_posDef` -/

/-- **THEOREM 1 (SCREENED LAPLACIAN POSITIVE-DEFINITENESS).**
For symmetric conductance `g : Coupling ι`, `D ≥ 0`, strictly positive screening `κ u > 0`,
and every nonzero perturbation `h ≠ 0`, `0 < ∑ u, h u * (L_κ h) u`.
Proved directly by invoking `Foundation.Rung0.grounded_quadform_posDef`. -/
theorem screenedLaplacian_quadform_posDef (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    {D : ℝ} (hD : 0 ≤ D) (κ : ι → ℝ) (hκ : ∀ u, 0 < κ u) (h : ι → ℝ) (hh : h ≠ 0) :
    0 < ∑ u : ι, h u * screenedLaplacian g D κ h u := by
  rw [screenedLaplacian_quadform_eq g hg D κ h]
  have hrew : (D / 2) * (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (h u - h v) ^ 2)
      = ∑ u : ι, ∑ v : ι, ((D / 2) * (g u v : ℝ)) * (h u - h v) ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun v _ => by ring
  rw [hrew]
  exact Foundation.Rung0.grounded_quadform_posDef
    (fun u v => (D / 2) * (g u v : ℝ)) κ h
    (fun u v _ => mul_nonneg (by linarith) (NNReal.coe_nonneg (g u v)))
    (fun u => le_of_lt (hκ u))
    (fun u => ⟨u, Relation.ReflTransGen.refl, hκ u⟩)
    hh

/-! ## Theorem 2: Bijectivity & Unique Equilibrium of Screened Poisson -/

/-- `screenedLaplacian g D κ` packaged as an `ℝ`-linear endomorphism of `ι → ℝ`. -/
noncomputable def screenedLaplacianLM (g : Coupling ι) (D : ℝ) (κ : ι → ℝ) :
    (ι → ℝ) →ₗ[ℝ] (ι → ℝ) where
  toFun := screenedLaplacian g D κ
  map_add' ψ₁ ψ₂ := by
    ext u
    unfold screenedLaplacian
    simp only [Pi.add_apply]
    have hsum : ∑ v : ι, (g u v : ℝ) * ((ψ₁ u + ψ₂ u) - (ψ₁ v + ψ₂ v))
        = (∑ v : ι, (g u v : ℝ) * (ψ₁ u - ψ₁ v))
          + (∑ v : ι, (g u v : ℝ) * (ψ₂ u - ψ₂ v)) := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun v _ => by ring
    rw [hsum]
    ring
  map_smul' c ψ := by
    ext u
    unfold screenedLaplacian
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    have hsum : ∑ v : ι, (g u v : ℝ) * (c * ψ u - c * ψ v)
        = c * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun v _ => by ring
    rw [hsum]
    ring

/-- **THEOREM 2 (BIJECTIVITY & UNIQUE EQUILIBRIUM).**
For symmetric conductance `g : Coupling ι`, `D ≥ 0`, and `∀ u, 0 < κ u`:
`screenedLaplacian g D κ` is bijective on `ι → ℝ`, so every source field `S : ι → ℝ`
admits a unique standing-wave equilibrium `ψ*` solving `L_κ ψ* = S`. -/
theorem screenedLaplacian_bijective (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    {D : ℝ} (hD : 0 ≤ D) (κ : ι → ℝ) (hκ : ∀ u, 0 < κ u) :
    Function.Bijective (screenedLaplacian g D κ) ∧
      ∀ S : ι → ℝ, ∃! ψ : ι → ℝ, screenedLaplacian g D κ ψ = S := by
  have hinj : Function.Injective (screenedLaplacianLM g D κ) := by
    rw [injective_iff_map_eq_zero]
    intro h hh
    by_contra hne
    have hpos := screenedLaplacian_quadform_posDef g hg hD κ hκ h hne
    have hzero : ∑ u : ι, h u * screenedLaplacian g D κ h u = 0 := by
      refine Finset.sum_eq_zero fun u _ => ?_
      have hu : screenedLaplacian g D κ h u = 0 := congrFun hh u
      rw [hu, mul_zero]
    linarith
  have hsurj : Function.Surjective (screenedLaplacianLM g D κ) :=
    LinearMap.injective_iff_surjective.mp hinj
  have hbij : Function.Bijective (screenedLaplacian g D κ) := ⟨hinj, hsurj⟩
  refine ⟨hbij, fun S => ?_⟩
  obtain ⟨ψ, hψ⟩ := hsurj S
  exact ⟨ψ, hψ, fun ψ' hψ' => hinj (hψ'.trans hψ.symm)⟩

/-! ## Theorem 3: Unique Strict Global Minimum of the Screened-Poisson Energy -/

/-- **THEOREM 3 (UNIQUE STRICT GLOBAL MINIMUM).**
At the equilibrium `L_κ ψ* = S` (symmetric `g : Coupling ι`, `D ≥ 0`, `κ > 0`):
1. Exact quadratic excess: `E(ψ* + h) − E(ψ*) = (1 / 2) ∑_u h_u (L_κ h)_u` for all `h`;
2. Strict global minimality: `E(ψ*) < E(ψ)` for every `ψ ≠ ψ*`;
3. Uniqueness: `ψ` globally minimizes `E` if and only if `ψ = ψ*`. -/
theorem screenedPoisson_unique_global_min (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    {D : ℝ} (hD : 0 ≤ D) (κ S ψ_star : ι → ℝ) (hκ : ∀ u, 0 < κ u)
    (hsol : screenedLaplacian g D κ ψ_star = S) :
    (∀ h : ι → ℝ,
      screenedEnergy g D κ S (ψ_star + h) - screenedEnergy g D κ S ψ_star
        = (1 / 2) * ∑ u : ι, h u * screenedLaplacian g D κ h u) ∧
    (∀ ψ : ι → ℝ, ψ ≠ ψ_star →
      screenedEnergy g D κ S ψ_star < screenedEnergy g D κ S ψ) ∧
    (∀ ψ : ι → ℝ, (∀ φ : ι → ℝ, screenedEnergy g D κ S ψ ≤ screenedEnergy g D κ S φ) ↔
      ψ = ψ_star) := by
  have hexact : ∀ h : ι → ℝ,
      screenedEnergy g D κ S (ψ_star + h) - screenedEnergy g D κ S ψ_star
        = (1 / 2) * ∑ u : ι, h u * screenedLaplacian g D κ h u := by
    intro h
    rw [screenedEnergy_add_eq g hg D κ S ψ_star h]
    have hgrad0 : ∑ u : ι, h u * energyGrad g D κ S ψ_star u = 0 := by
      refine Finset.sum_eq_zero fun u _ => ?_
      unfold energyGrad
      rw [congrFun hsol u, sub_self, mul_zero]
    rw [hgrad0, zero_add]
  have hstrict : ∀ ψ : ι → ℝ, ψ ≠ ψ_star →
      screenedEnergy g D κ S ψ_star < screenedEnergy g D κ S ψ := by
    intro ψ hne
    have hsub_ne : ψ - ψ_star ≠ 0 := sub_ne_zero.mpr hne
    have hpos := screenedLaplacian_quadform_posDef g hg hD κ hκ (ψ - ψ_star) hsub_ne
    have hdiff := hexact (ψ - ψ_star)
    rw [add_sub_cancel] at hdiff
    linarith
  refine ⟨hexact, hstrict, fun ψ => ⟨fun hmin => ?_, fun heq => ?_⟩⟩
  · by_contra hne
    have hlt := hstrict ψ hne
    have hle := hmin ψ_star
    linarith
  · rw [heq]
    intro φ
    by_cases hφ : φ = ψ_star
    · rw [hφ]
    · exact le_of_lt (hstrict φ hφ)

/-! ## Theorem 4: M-Matrix Non-Negativity & Strict Positivity on Connected Components -/

/-- **THEOREM 4a (M-MATRIX DISCRETE MINIMUM PRINCIPLE).**
If `D ≥ 0`, `∀ u, 0 < κ u`, `∀ u, 0 ≤ S u`, and `L_κ ψ = S`, then `∀ u, 0 ≤ ψ u`
(without even needing symmetry of `g`). -/
theorem m_matrix_nonneg_of_source_nonneg (g : Coupling ι) {D : ℝ} (hD : 0 ≤ D)
    (κ S ψ : ι → ℝ) (hκ : ∀ u, 0 < κ u) (hS : ∀ u, 0 ≤ S u)
    (hsol : screenedLaplacian g D κ ψ = S) :
    ∀ u : ι, 0 ≤ ψ u := by
  intro u
  obtain ⟨u_min, _, hmin⟩ := Finset.exists_min_image Finset.univ ψ ⟨u, Finset.mem_univ u⟩
  have hsum_le : ∑ v : ι, (g u_min v : ℝ) * (ψ u_min - ψ v) ≤ 0 := by
    refine Finset.sum_nonpos fun v _ => ?_
    have hle : ψ u_min ≤ ψ v := hmin v (Finset.mem_univ v)
    exact mul_nonpos_of_nonneg_of_nonpos (NNReal.coe_nonneg (g u_min v)) (by linarith)
  have hdiff_le : D * ∑ v : ι, (g u_min v : ℝ) * (ψ u_min - ψ v) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos hD hsum_le
  have heq : D * ∑ v : ι, (g u_min v : ℝ) * (ψ u_min - ψ v) + κ u_min * ψ u_min = S u_min :=
    congrFun hsol u_min
  have hκψ : 0 ≤ κ u_min * ψ u_min := by linarith [hS u_min]
  have hmin_nn : 0 ≤ ψ u_min := nonneg_of_mul_nonneg_right hκψ (hκ u_min)
  exact le_trans hmin_nn (hmin u (Finset.mem_univ u))

/-- **THEOREM 4b (STRICT POSITIVITY ON CONNECTED COMPONENT).**
Under symmetric conductance `g : Coupling ι`, `D > 0`, `κ > 0`, `S ≥ 0`, and `L_κ ψ = S`:
if `0 < S u₀` and site `u` is reachable from `u₀` through positive-conductance bonds
(`Relation.ReflTransGen (bondStep g) u₀ u`), then `0 < ψ u` strictly. -/
theorem strict_positivity_on_connected_component (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    {D : ℝ} (hD : 0 < D) (κ S ψ : ι → ℝ) (hκ : ∀ u, 0 < κ u) (hS : ∀ u, 0 ≤ S u)
    (hsol : screenedLaplacian g D κ ψ = S) {u₀ u : ι} (hu₀ : 0 < S u₀)
    (hreach : Relation.ReflTransGen (bondStep g) u₀ u) :
    0 < ψ u := by
  have hnn : ∀ x : ι, 0 ≤ ψ x :=
    m_matrix_nonneg_of_source_nonneg g (le_of_lt hD) κ S ψ hκ hS hsol
  induction hreach with
  | refl =>
    rcases (hnn u₀).lt_or_eq with hpos | hzero
    · exact hpos
    · exfalso
      have hsum_le : ∑ v : ι, (g u₀ v : ℝ) * (ψ u₀ - ψ v) ≤ 0 := by
        refine Finset.sum_nonpos fun v _ => ?_
        rw [← hzero, zero_sub]
        exact mul_nonpos_of_nonneg_of_nonpos (NNReal.coe_nonneg _) (neg_nonpos.mpr (hnn v))
      have heq : D * ∑ v : ι, (g u₀ v : ℝ) * (ψ u₀ - ψ v) + κ u₀ * ψ u₀ = S u₀ :=
        congrFun hsol u₀
      have hκ0 : κ u₀ * ψ u₀ = 0 := by rw [← hzero, mul_zero]
      have hle : D * ∑ v : ι, (g u₀ v : ℝ) * (ψ u₀ - ψ v) ≤ 0 :=
        mul_nonpos_of_nonneg_of_nonpos (le_of_lt hD) hsum_le
      linarith
  | @tail a b _ hab iha =>
    rcases (hnn b).lt_or_eq with hpos | hzero
    · exact hpos
    · exfalso
      have hgba : 0 < (g b a : ℝ) := by
        unfold bondStep at hab
        rwa [hg b a]
      have hterm_le : ∀ v : ι, (g b v : ℝ) * (ψ b - ψ v) ≤ 0 := by
        intro v
        rw [← hzero, zero_sub]
        exact mul_nonpos_of_nonneg_of_nonpos (NNReal.coe_nonneg _) (neg_nonpos.mpr (hnn v))
      have hterm_lt : (g b a : ℝ) * (ψ b - ψ a) < 0 := by
        rw [← hzero, zero_sub]
        exact mul_neg_of_pos_of_neg hgba (neg_lt_zero.mpr iha)
      have hsum_lt : ∑ v : ι, (g b v : ℝ) * (ψ b - ψ v) < 0 := by
        have hlt := Finset.sum_lt_sum (s := Finset.univ)
          (f := fun v => (g b v : ℝ) * (ψ b - ψ v)) (g := fun _ => (0 : ℝ))
          (fun v _ => hterm_le v) ⟨a, Finset.mem_univ a, hterm_lt⟩
        simpa using hlt
      have heq : D * ∑ v : ι, (g b v : ℝ) * (ψ b - ψ v) + κ b * ψ b = S b :=
        congrFun hsol b
      have hκ0 : κ b * ψ b = 0 := by rw [← hzero, mul_zero]
      have hneg : D * ∑ v : ι, (g b v : ℝ) * (ψ b - ψ v) < 0 := mul_neg_of_pos_of_neg hD hsum_lt
      linarith [hS b]

/-! ## Theorem 5: No Spurious Interior Maxima, Quantitative Margin, Off-Equilibrium Robustness & Monotone Source Path -/

/-- Off-equilibrium robustness: even after finitely many relaxation steps, at any source-free site
`u` (`S u = 0`) with `0 < ψ u` where the local residual satisfies `|L_κ ψ u − S u| < κ u * ψ u`,
there exists a positively bonded neighbor `v` (`0 < g u v`) with `ψ u < ψ v` strictly. -/
theorem no_spurious_interior_maxima_of_small_residual (g : Coupling ι) {D : ℝ} (hD : 0 < D)
    (κ S ψ : ι → ℝ) {u : ι} (hSu : S u = 0) (hres : |energyGrad g D κ S ψ u| < κ u * ψ u) :
    ∃ v : ι, 0 < (g u v : ℝ) ∧ ψ u < ψ v := by
  by_contra hno
  push Not at hno
  have hsum_nn : 0 ≤ ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) := by
    refine Finset.sum_nonneg fun v _ => ?_
    rcases (NNReal.coe_nonneg (g u v)).lt_or_eq with hpos | hzero
    · exact mul_nonneg (le_of_lt hpos) (by linarith [hno v hpos])
    · rw [← hzero, zero_mul]
  have hdiff_nn : 0 ≤ D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) :=
    mul_nonneg (le_of_lt hD) hsum_nn
  have hgrad_eq : energyGrad g D κ S ψ u = D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) + κ u * ψ u := by
    unfold energyGrad screenedLaplacian; rw [hSu, sub_zero]
  have hle := (abs_lt.mp hres).2
  linarith

/-- **THEOREM 5 (NO SPURIOUS INTERIOR MAXIMA, QUANTITATIVE MARGIN & MONOTONE ASCENT TO SOURCE).**
At any source-free equilibrium site `u` (`S u = 0`, `L_κ ψ = S`, `0 < ψ u`, `D > 0`, `κ > 0`):
1. Strict escape & quantitative ascent margin: `0 < vertexDeg g u` and there exists a positively
   bonded neighbor `v` (`0 < g u v`) satisfying both `ψ u < ψ v` and
   `(1 + κ u / (D * vertexDeg g u)) * ψ u ≤ ψ v`;
2. Finite-residual robustness: the strict escape `∃ v, 0 < g u v ∧ ψ u < ψ v` persists off
   equilibrium whenever `|∇E(ψ)_u| < κ u * ψ u`;
3. Strictly increasing bond path to a positive source: when `∀ x, 0 ≤ S x`, every site `u` with
   `0 < ψ u` reaches some positive-source site `w` (`0 < S w`) via a strictly increasing chain of
   positive-conductance bonds `Relation.ReflTransGen (fun a b => 0 < g a b ∧ ψ a < ψ b) u w`. -/
theorem no_spurious_interior_maxima (g : Coupling ι) {D : ℝ} (hD : 0 < D)
    (κ S ψ : ι → ℝ) (hκ : ∀ u, 0 < κ u) (hsol : screenedLaplacian g D κ ψ = S)
    {u : ι} (hSu : S u = 0) (hψu : 0 < ψ u) :
    (0 < vertexDeg g u ∧
      ∃ v : ι, 0 < (g u v : ℝ) ∧ ψ u < ψ v ∧
        (1 + κ u / (D * vertexDeg g u)) * ψ u ≤ ψ v) ∧
    (∀ ψ' : ι → ℝ, |energyGrad g D κ S ψ' u| < κ u * ψ' u →
      ∃ v : ι, 0 < (g u v : ℝ) ∧ ψ' u < ψ' v) ∧
    ((∀ x, 0 ≤ S x) →
      ∃ w : ι, 0 < S w ∧
        Relation.ReflTransGen (fun a b => 0 < (g a b : ℝ) ∧ ψ a < ψ b) u w) := by
  have hstep_base : ∀ x : ι, S x = 0 → 0 < ψ x → ∃ v : ι, 0 < (g x v : ℝ) ∧ ψ x < ψ v := by
    intro x hSx hψx
    refine no_spurious_interior_maxima_of_small_residual g hD κ S ψ hSx ?_
    unfold energyGrad
    rw [congrFun hsol x, sub_self, abs_zero]
    exact mul_pos (hκ x) hψx
  obtain ⟨v₀, hv₀_g, _⟩ := hstep_base u hSu hψu
  have hdeg_pos : 0 < vertexDeg g u := by
    unfold vertexDeg
    have hlt := Finset.sum_lt_sum (s := Finset.univ)
      (f := fun _ : ι => (0 : ℝ)) (g := fun v => (g u v : ℝ))
      (fun v _ => NNReal.coe_nonneg _) ⟨v₀, Finset.mem_univ v₀, hv₀_g⟩
    simpa using hlt
  have hmargin : ∃ v : ι, 0 < (g u v : ℝ) ∧ ψ u < ψ v ∧
      (1 + κ u / (D * vertexDeg g u)) * ψ u ≤ ψ v := by
    by_contra hno
    push Not at hno
    set M := (1 + κ u / (D * vertexDeg g u)) * ψ u with hM_def
    have hM_gt : ψ u < M := by
      have hratio_pos : 0 < κ u / (D * vertexDeg g u) := div_pos (hκ u) (mul_pos hD hdeg_pos)
      rw [hM_def]
      nlinarith
    have hlt_all : ∀ v : ι, 0 < (g u v : ℝ) → ψ v < M := by
      intro v hgv
      by_contra hge
      push Not at hge
      exact (hno v hgv (lt_of_lt_of_le hM_gt hge)).not_ge hge
    have hsum_lt : ∑ v : ι, (g u v : ℝ) * ψ v < vertexDeg g u * M := by
      unfold vertexDeg
      rw [Finset.sum_mul]
      refine Finset.sum_lt_sum (fun v _ => ?_) ⟨v₀, Finset.mem_univ v₀,
        mul_lt_mul_of_pos_left (hlt_all v₀ hv₀_g) hv₀_g⟩
      rcases (NNReal.coe_nonneg (g u v)).lt_or_eq with hpos | hzero
      · exact le_of_lt (mul_lt_mul_of_pos_left (hlt_all v hpos) hpos)
      · rw [← hzero, zero_mul, zero_mul]
    have hsum_split : ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v)
        = vertexDeg g u * ψ u - ∑ v : ι, (g u v : ℝ) * ψ v := by
      unfold vertexDeg
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun v _ => by ring
    have heq : D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) + κ u * ψ u = 0 := by
      have h := congrFun hsol u
      unfold screenedLaplacian at h
      rw [hSu] at h
      exact h
    have hDdeg : D * (vertexDeg g u * M) = (D * vertexDeg g u + κ u) * ψ u := by
      rw [hM_def]
      field_simp [hD.ne', hdeg_pos.ne']
    have hDsum_lt : D * ∑ v : ι, (g u v : ℝ) * ψ v < D * (vertexDeg g u * M) :=
      mul_lt_mul_of_pos_left hsum_lt hD
    rw [hsum_split] at heq
    linarith
  refine ⟨⟨hdeg_pos, hmargin⟩, fun ψ' hres =>
      no_spurious_interior_maxima_of_small_residual g hD κ S ψ' hSu hres, fun hS => ?_⟩
  classical
  have hpath : ∀ (k : ℕ) (x : ι),
      (Finset.univ.filter fun y : ι => ψ x < ψ y).card ≤ k →
      0 < ψ x →
      ∃ w : ι, 0 < S w ∧
        Relation.ReflTransGen (fun a b => 0 < (g a b : ℝ) ∧ ψ a < ψ b) x w := by
    intro k
    induction k with
    | zero =>
      intro x hcard hψx
      rcases (hS x).lt_or_eq with hpos | hzero
      · exact ⟨x, hpos, Relation.ReflTransGen.refl⟩
      · exfalso
        obtain ⟨v, _, hlt⟩ := hstep_base x hzero.symm hψx
        have hv_mem : v ∈ Finset.univ.filter (fun y : ι => ψ x < ψ y) :=
          Finset.mem_filter.mpr ⟨Finset.mem_univ v, hlt⟩
        have hpos_card : 0 < (Finset.univ.filter fun y : ι => ψ x < ψ y).card :=
          Finset.card_pos.mpr ⟨v, hv_mem⟩
        omega
    | succ k ih =>
      intro x hcard hψx
      rcases (hS x).lt_or_eq with hpos | hzero
      · exact ⟨x, hpos, Relation.ReflTransGen.refl⟩
      · obtain ⟨v, hgv, hlt⟩ := hstep_base x hzero.symm hψx
        have hsub : (Finset.univ.filter fun y : ι => ψ v < ψ y) ⊂
            (Finset.univ.filter fun y : ι => ψ x < ψ y) := by
          rw [Finset.ssubset_iff_subset_ne]
          refine ⟨fun y hy => ?_, fun heq => ?_⟩
          · simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hy ⊢
            exact lt_trans hlt hy
          · have hv_mem : v ∈ Finset.univ.filter (fun y : ι => ψ x < ψ y) :=
              Finset.mem_filter.mpr ⟨Finset.mem_univ v, hlt⟩
            rw [← heq, Finset.mem_filter] at hv_mem
            exact lt_irrefl _ hv_mem.2
        have hcard_lt := Finset.card_lt_card hsub
        obtain ⟨w, hSw, hchain⟩ := ih v (by omega) (lt_trans hψx hlt)
        exact ⟨w, hSw, Relation.ReflTransGen.head ⟨hgv, hlt⟩ hchain⟩
  exact hpath (Fintype.card ι) u (Finset.card_le_univ _) hψu

/-! ## Theorem 6: Gershgorin Spectral Bound & Explicit Euler Lyapunov Descent + Positivity -/

/-- **THEOREM 6a (GERSHGORIN SPECTRAL UPPER BOUND).**
For symmetric conductance `g : Coupling ι`, `D ≥ 0`, degree cap `∀ u, vertexDeg g u ≤ d_max`,
and screening cap `∀ u, κ u ≤ κ_max`:
`∑_u h_u (L_κ h)_u ≤ (2 * D * d_max + κ_max) * ∑_u h_u²`.
On a 4-neighbor grid with `g ≤ 1` (`d_max = 4`), this yields `λ_max(L_κ) ≤ 8 D + κ_max`
(`d419_maze_engine.py:293`). -/
theorem gershgorin_spectral_bound (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    {D d_max κ_max : ℝ} (hD : 0 ≤ D) (κ h : ι → ℝ)
    (hd : ∀ u, vertexDeg g u ≤ d_max) (hκ : ∀ u, κ u ≤ κ_max) :
    (∑ u : ι, h u * screenedLaplacian g D κ h u)
      ≤ (2 * D * d_max + κ_max) * ∑ u : ι, (h u) ^ 2 := by
  rw [screenedLaplacian_quadform_eq g hg D κ h]
  have hdir_le : (D / 2) * (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (h u - h v) ^ 2)
      ≤ (2 * D * d_max) * ∑ u : ι, (h u) ^ 2 := by
    have hpt : ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (h u - h v) ^ 2
        ≤ ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (2 * (h u) ^ 2 + 2 * (h v) ^ 2) := by
      refine Finset.sum_le_sum fun u _ => Finset.sum_le_sum fun v _ => ?_
      refine mul_le_mul_of_nonneg_left ?_ (NNReal.coe_nonneg (g u v))
      nlinarith [sq_nonneg (h u + h v)]
    have hsplit : ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (2 * (h u) ^ 2 + 2 * (h v) ^ 2)
        = 4 * ∑ u : ι, (h u) ^ 2 * vertexDeg g u := by
      have h1 : ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (2 * (h u) ^ 2)
          = 2 * ∑ u : ι, (h u) ^ 2 * vertexDeg g u := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun u _ => ?_
        unfold vertexDeg
        rw [Finset.mul_sum, Finset.mul_sum]
        exact Finset.sum_congr rfl fun v _ => by ring
      have h2 : ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (2 * (h v) ^ 2)
          = 2 * ∑ v : ι, (h v) ^ 2 * vertexDeg g v := by
        rw [Finset.sum_comm, Finset.mul_sum]
        refine Finset.sum_congr rfl fun v _ => ?_
        unfold vertexDeg
        rw [Finset.mul_sum, Finset.mul_sum]
        refine Finset.sum_congr rfl fun u _ => ?_
        rw [hg u v]
        ring
      have hadd : ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (2 * (h u) ^ 2 + 2 * (h v) ^ 2)
          = (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (2 * (h u) ^ 2))
            + (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (2 * (h v) ^ 2)) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun u _ => ?_
        rw [← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun v _ => by ring
      rw [hadd, h1, h2]
      ring
    have hdeg_le : ∑ u : ι, (h u) ^ 2 * vertexDeg g u ≤ d_max * ∑ u : ι, (h u) ^ 2 := by
      rw [Finset.mul_sum]
      refine Finset.sum_le_sum fun u _ => ?_
      rw [mul_comm d_max ((h u) ^ 2)]
      exact mul_le_mul_of_nonneg_left (hd u) (sq_nonneg (h u))
    have hmul : (D / 2) * (∑ u : ι, ∑ v : ι, (g u v : ℝ) * (h u - h v) ^ 2)
        ≤ (D / 2) * (4 * (d_max * ∑ u : ι, (h u) ^ 2)) :=
      mul_le_mul_of_nonneg_left (le_trans hpt (by rw [hsplit]; linarith)) (by linarith)
    linarith
  have hscr_le : ∑ u : ι, κ u * (h u) ^ 2 ≤ κ_max * ∑ u : ι, (h u) ^ 2 := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun u _ => mul_le_mul_of_nonneg_right (hκ u) (sq_nonneg (h u))
  linarith

/-- **THEOREM 6b (EXPLICIT EULER LYAPUNOV DESCENT & POSITIVITY INVARIANCE).**
For symmetric conductance `g : Coupling ι`, `D ≥ 0`, degree cap `d_max`, screening cap `κ_max`,
and step size `dt ≥ 0`:
1. Per-step Lyapunov descent bound:
   `E(ψ − dt • ∇E ψ) − E(ψ) ≤ −dt * (1 − (dt / 2) * (2 D d_max + κ_max)) * ∑_u (∇E ψ u)²`.
2. Whenever `dt * (2 D d_max + κ_max) ≤ 2`, `E(ψ − dt • ∇E ψ) ≤ E(ψ)` (and strict `<` whenever
   `0 < dt`, `dt * (2 D d_max + κ_max) < 2`, and `∇E ψ ≠ 0` — certifying `d419`'s simultaneous
   Euler CFL `dt ≤ 1.60 / (8 D + κ_max)` on 4-neighbor `g ≤ 1` no-self-loop grids).
3. Separate positivity invariance: if `S ≥ 0`, `ψ ≥ 0`, and `dt * (D * d_max + κ_max) ≤ 1`, then
   `∀ u, 0 ≤ eulerStep g D κ S dt ψ u`. -/
theorem explicit_euler_lyapunov_descent (g : Coupling ι) (hg : ∀ u v, g u v = g v u)
    {D d_max κ_max dt : ℝ} (hD : 0 ≤ D) (hdt : 0 ≤ dt)
    (κ S ψ : ι → ℝ) (hd : ∀ u, vertexDeg g u ≤ d_max) (hκ : ∀ u, κ u ≤ κ_max) :
    (screenedEnergy g D κ S (eulerStep g D κ S dt ψ) - screenedEnergy g D κ S ψ
      ≤ -dt * (1 - (dt / 2) * (2 * D * d_max + κ_max)) * ∑ u : ι, (energyGrad g D κ S ψ u) ^ 2) ∧
    (dt * (2 * D * d_max + κ_max) ≤ 2 →
      screenedEnergy g D κ S (eulerStep g D κ S dt ψ) ≤ screenedEnergy g D κ S ψ) ∧
    (0 < dt → dt * (2 * D * d_max + κ_max) < 2 → energyGrad g D κ S ψ ≠ 0 →
      screenedEnergy g D κ S (eulerStep g D κ S dt ψ) < screenedEnergy g D κ S ψ) ∧
    ((∀ u, 0 ≤ S u) → (∀ u, 0 ≤ ψ u) → dt * (D * d_max + κ_max) ≤ 1 →
      ∀ u : ι, 0 ≤ eulerStep g D κ S dt ψ u) := by
  let grad := energyGrad g D κ S ψ
  let δ : ι → ℝ := (-dt) • grad
  have hstep_eq : eulerStep g D κ S dt ψ = ψ + δ := by
    ext u; simp only [eulerStep, Pi.add_apply, Pi.smul_apply, smul_eq_mul, δ, grad]; ring
  have hquad_scale : ∑ u : ι, δ u * screenedLaplacian g D κ δ u
      = dt ^ 2 * ∑ u : ι, grad u * screenedLaplacian g D κ grad u := by
    have hL : ∀ u : ι, screenedLaplacian g D κ δ u = (-dt) * screenedLaplacian g D κ grad u := by
      intro u
      exact congrFun ((screenedLaplacianLM g D κ).map_smul (-dt) grad) u
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [hL u]
    simp only [δ, Pi.smul_apply, smul_eq_mul]
    ring
  have hlin : ∑ u : ι, δ u * grad u = -dt * ∑ u : ι, (grad u) ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun u _ => ?_
    simp only [δ, Pi.smul_apply, smul_eq_mul]
    ring
  have hbound : screenedEnergy g D κ S (eulerStep g D κ S dt ψ) - screenedEnergy g D κ S ψ
      ≤ -dt * (1 - (dt / 2) * (2 * D * d_max + κ_max)) * ∑ u : ι, (grad u) ^ 2 := by
    rw [hstep_eq, screenedEnergy_add_eq g hg D κ S ψ δ, hquad_scale]
    have hlin' : ∑ u : ι, δ u * energyGrad g D κ S ψ u = -dt * ∑ u : ι, (grad u) ^ 2 := hlin
    rw [hlin']
    have hspec := gershgorin_spectral_bound g hg hD κ grad hd hκ
    have hdt2 : 0 ≤ (1 / 2 : ℝ) * dt ^ 2 := by positivity
    have hmul := mul_le_mul_of_nonneg_left hspec hdt2
    linarith
  have hgrad_sq_nn : 0 ≤ ∑ u : ι, (grad u) ^ 2 := Finset.sum_nonneg fun u _ => sq_nonneg _
  refine ⟨hbound, fun hcfl => ?_, fun hdt_pos hcfl_lt hne => ?_, fun hS hψ hpos u => ?_⟩
  · have hcoef : 0 ≤ dt * (1 - (dt / 2) * (2 * D * d_max + κ_max)) :=
      mul_nonneg hdt (by linarith)
    have hneg : -dt * (1 - (dt / 2) * (2 * D * d_max + κ_max)) * ∑ u : ι, (grad u) ^ 2 ≤ 0 := by
      have : 0 ≤ dt * (1 - (dt / 2) * (2 * D * d_max + κ_max)) * ∑ u : ι, (grad u) ^ 2 :=
        mul_nonneg hcoef hgrad_sq_nn
      linarith
    linarith
  · have hgrad_sq_pos : 0 < ∑ u : ι, (grad u) ^ 2 := by
      obtain ⟨u₀, hu₀⟩ := Function.ne_iff.mp hne
      simp only [Pi.zero_apply] at hu₀
      have hlt := Finset.sum_lt_sum (s := Finset.univ)
        (f := fun _ : ι => (0 : ℝ)) (g := fun u => (grad u) ^ 2)
        (fun u _ => sq_nonneg _) ⟨u₀, Finset.mem_univ u₀, sq_pos_of_ne_zero hu₀⟩
      simpa using hlt
    have hcoef_pos : 0 < dt * (1 - (dt / 2) * (2 * D * d_max + κ_max)) :=
      mul_pos hdt_pos (by linarith)
    have hprod_pos : 0 < dt * (1 - (dt / 2) * (2 * D * d_max + κ_max)) * ∑ u : ι, (grad u) ^ 2 :=
      mul_pos hcoef_pos hgrad_sq_pos
    linarith
  · unfold eulerStep energyGrad screenedLaplacian
    have hsplit : ψ u - dt * (D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) + κ u * ψ u - S u)
        = (1 - dt * (D * vertexDeg g u + κ u)) * ψ u
          + dt * D * ∑ v : ι, (g u v : ℝ) * ψ v
          + dt * S u := by
      unfold vertexDeg
      have hsub : ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v)
          = (∑ v : ι, (g u v : ℝ)) * ψ u - ∑ v : ι, (g u v : ℝ) * ψ v := by
        rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun v _ => by ring
      rw [hsub]
      ring
    rw [hsplit]
    have hdiag_le : D * vertexDeg g u + κ u ≤ D * d_max + κ_max := by
      have h1 : D * vertexDeg g u ≤ D * d_max := mul_le_mul_of_nonneg_left (hd u) hD
      linarith [hκ u]
    have hcoeff_nn : 0 ≤ 1 - dt * (D * vertexDeg g u + κ u) := by
      have h1 : dt * (D * vertexDeg g u + κ u) ≤ dt * (D * d_max + κ_max) :=
        mul_le_mul_of_nonneg_left hdiag_le hdt
      linarith
    have hterm1 : 0 ≤ (1 - dt * (D * vertexDeg g u + κ u)) * ψ u :=
      mul_nonneg hcoeff_nn (hψ u)
    have hterm2 : 0 ≤ dt * D * ∑ v : ι, (g u v : ℝ) * ψ v :=
      mul_nonneg (mul_nonneg hdt hD)
        (Finset.sum_nonneg fun v _ => mul_nonneg (NNReal.coe_nonneg _) (hψ v))
    have hterm3 : 0 ≤ dt * S u := mul_nonneg hdt (hS u)
    linarith

/-! ## Theorem 7: Exact Zero Flux & Component Decoupling Across Any Cut Wall -/

/-- **THEOREM 7 (ZERO FLUX & COMPONENT DECOUPLING ACROSS A CUT WALL).**
If `A : Finset ι` is separated from `Aᶜ` by a zero-conductance cut wall
(`∀ u ∈ A, ∀ v ∉ A, g u v = 0`, symmetric `g : Coupling ι`, `D ≥ 0`, `κ > 0`):
1. Cross-cut Dirichlet sum is identically `0` in both directions;
2. `screenedEnergy` splits additively as `regionEnergy ... A + regionEnergy ... Aᶜ`;
3. Exact decoupling: if `L_κ ψ = S` and `∀ u ∈ A, S u = 0`, then `∀ u ∈ A, ψ u = 0`
   regardless of `S` on `Aᶜ`;
4. Zero bleed: for any scalar potential `Φ : ι → ℝ`, `bondFlux g Φ u v = 0` for every
   `u ∈ A, v ∉ A` (and `v ∈ Aᶜ, u ∈ A`). -/
theorem zero_flux_and_component_decoupling_across_cut [DecidableEq ι] (g : Coupling ι)
    (hg : ∀ u v, g u v = g v u) {D : ℝ} (hD : 0 ≤ D)
    (κ S ψ : ι → ℝ) (hκ : ∀ u, 0 < κ u) (A : Finset ι)
    (hcut : ∀ u ∈ A, ∀ v, v ∉ A → g u v = 0) :
    (∑ u ∈ A, ∑ v ∈ Aᶜ, (g u v : ℝ) * (ψ u - ψ v) ^ 2 = 0) ∧
    (screenedEnergy g D κ S ψ = regionEnergy g D κ S ψ A + regionEnergy g D κ S ψ Aᶜ) ∧
    (screenedLaplacian g D κ ψ = S → (∀ u ∈ A, S u = 0) → ∀ u ∈ A, ψ u = 0) ∧
    (∀ (Φ : ι → ℝ), ∀ u ∈ A, ∀ v, v ∉ A → bondFlux g Φ u v = 0 ∧ bondFlux g Φ v u = 0) := by
  have hcut' : ∀ u, u ∉ A → ∀ v ∈ A, g u v = 0 := fun u hu v hv => by
    rw [hg u v]; exact hcut v hv u hu
  have hcross1 : ∑ u ∈ A, ∑ v ∈ Aᶜ, (g u v : ℝ) * (ψ u - ψ v) ^ 2 = 0 := by
    refine Finset.sum_eq_zero fun u hu => Finset.sum_eq_zero fun v hv => ?_
    rw [Finset.mem_compl] at hv
    rw [hcut u hu v hv]
    simp
  have hcross2 : ∑ u ∈ Aᶜ, ∑ v ∈ A, (g u v : ℝ) * (ψ u - ψ v) ^ 2 = 0 := by
    refine Finset.sum_eq_zero fun u hu => Finset.sum_eq_zero fun v hv => ?_
    rw [Finset.mem_compl] at hu
    rw [hcut' u hu v hv]
    simp
  have hsplit_E : screenedEnergy g D κ S ψ
      = regionEnergy g D κ S ψ A + regionEnergy g D κ S ψ Aᶜ := by
    have hdir_split : ∑ u : ι, ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) ^ 2
        = (∑ u ∈ A, ∑ v ∈ A, (g u v : ℝ) * (ψ u - ψ v) ^ 2)
          + (∑ u ∈ Aᶜ, ∑ v ∈ Aᶜ, (g u v : ℝ) * (ψ u - ψ v) ^ 2) := by
      have houter : ∀ f : ι → ℝ, ∑ u : ι, f u = ∑ u ∈ A, f u + ∑ u ∈ Aᶜ, f u := fun f =>
        (Finset.sum_add_sum_compl A f).symm
      rw [houter]
      have hA : ∑ u ∈ A, ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) ^ 2
          = (∑ u ∈ A, ∑ v ∈ A, (g u v : ℝ) * (ψ u - ψ v) ^ 2)
            + (∑ u ∈ A, ∑ v ∈ Aᶜ, (g u v : ℝ) * (ψ u - ψ v) ^ 2) := by
        rw [← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun u _ => (Finset.sum_add_sum_compl A _).symm
      have hAc : ∑ u ∈ Aᶜ, ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) ^ 2
          = (∑ u ∈ Aᶜ, ∑ v ∈ A, (g u v : ℝ) * (ψ u - ψ v) ^ 2)
            + (∑ u ∈ Aᶜ, ∑ v ∈ Aᶜ, (g u v : ℝ) * (ψ u - ψ v) ^ 2) := by
        rw [← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun u _ => (Finset.sum_add_sum_compl A _).symm
      rw [hA, hAc, hcross1, hcross2, add_zero, zero_add]
    have hscr_split : ∑ u : ι, κ u * (ψ u) ^ 2
        = (∑ u ∈ A, κ u * (ψ u) ^ 2) + (∑ u ∈ Aᶜ, κ u * (ψ u) ^ 2) :=
      (Finset.sum_add_sum_compl A _).symm
    have hsrc_split : ∑ u : ι, S u * ψ u
        = (∑ u ∈ A, S u * ψ u) + (∑ u ∈ Aᶜ, S u * ψ u) :=
      (Finset.sum_add_sum_compl A _).symm
    unfold screenedEnergy dirichletEnergy regionEnergy
    rw [hdir_split, hscr_split, hsrc_split]
    ring
  refine ⟨hcross1, hsplit_E, fun hsol hSA => ?_, fun Φ u hu v hv => ?_⟩
  · let ψA : ι → ℝ := fun x => if x ∈ A then ψ x else 0
    have hL_zero : ∀ u ∈ A, screenedLaplacian g D κ ψA u = 0 := by
      intro u hu
      have hsum_eq : ∑ v : ι, (g u v : ℝ) * (ψA u - ψA v)
          = ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) := by
        refine Finset.sum_congr rfl fun v _ => ?_
        by_cases hv : v ∈ A
        · simp [ψA, hu, hv]
        · rw [hcut u hu v hv]; simp
      unfold screenedLaplacian
      rw [hsum_eq]
      simp only [ψA, hu, ↓reduceIte]
      have heq : D * ∑ v : ι, (g u v : ℝ) * (ψ u - ψ v) + κ u * ψ u = S u := congrFun hsol u
      rw [heq, hSA u hu]
    have hquad0 : ∑ u : ι, ψA u * screenedLaplacian g D κ ψA u = 0 := by
      refine Finset.sum_eq_zero fun u _ => ?_
      by_cases hu : u ∈ A
      · rw [hL_zero u hu, mul_zero]
      · simp [ψA, hu]
    have hψA_zero : ψA = 0 := by
      by_contra hne
      have hpos := screenedLaplacian_quadform_posDef g hg hD κ hκ ψA hne
      linarith
    intro u hu
    have := congrFun hψA_zero u
    simpa [ψA, hu] using this
  · unfold bondFlux
    rw [hcut u hu v hv, hcut' v hv u hu]
    simp

end Lattice

/-! ## Theorem 8: Small-Angle Spine Dirichlet Bridge (`Spine.energy` ↔ `screenedEnergy`) -/

section SpineBridge

variable {n : ℕ}

private lemma one_sub_cos_le_half_sq (x : ℝ) : 1 - Real.cos x ≤ x ^ 2 / 2 := by
  have h1 := Real.one_sub_sq_div_two_le_cos (x := x)
  linarith

/-- Scaled diffusive substrate coupling `(D / 2) * g` on `Fin n`. -/
noncomputable def diffusiveCoupling (g : Coupling (Fin n)) (D : NNReal) : Coupling (Fin n) :=
  fun i j => (D / 2) * g i j

/-- **THEOREM 8 (SMALL-ANGLE SPINE DIRICHLET BRIDGE).**
Connects the spatial conductance lattice directly to the canonical `Spine.energy` and
`SpineDrive.clampCoupling` on `Fin (n + n)` (place sites at phase `θ₀ + s * ψ_i` coupled by
`(D / 2) * g`, with screening sinks clamped at reference phase `θ₀` via coupling `κ_i`):
1. First-order stationarity at synchronized phase `s = 0`: `d/ds|₀ Spine.energy = 0`;
2. Exact second-order Hessian identity (via `GroundedLaplacian.kuramotoLine_secondDeriv`):
   `(1 / 2) * d²/ds²|₀ Spine.energy = screenedEnergy g D κ 0 ψ = (1 / 2) ∑_i ψ_i (L_κ ψ)_i`;
3. Global small-angle quadratic upper bound for every finite perturbation `ψ`:
   `0 ≤ E_spine(θ₀ + ψ) − E_spine(θ₀) ≤ screenedEnergy g D κ 0 ψ`. -/
theorem small_angle_spine_dirichlet_bridge (g : Coupling (Fin n)) (hg : ∀ i j, g i j = g j i)
    (D : NNReal) (κ : Fin n → NNReal) (θ₀ : ℝ) (ψ : Fin n → ℝ) :
    let K_clamp := clampCoupling (diffusiveCoupling g D) κ
    let E_line : ℝ → ℝ := fun s =>
      Spine.energy K_clamp (clampState (fun i => θ₀ + s * ψ i) (fun _ => θ₀))
    deriv E_line 0 = 0 ∧
    (1 / 2 : ℝ) * deriv (deriv E_line) 0
      = screenedEnergy g (D : ℝ) (fun i => (κ i : ℝ)) 0 ψ ∧
    (1 / 2 : ℝ) * deriv (deriv E_line) 0
      = (1 / 2 : ℝ) * ∑ i : Fin n, ψ i * screenedLaplacian g (D : ℝ) (fun i => (κ i : ℝ)) ψ i ∧
    0 ≤ E_line 1 - E_line 0 ∧
    E_line 1 - E_line 0 ≤ screenedEnergy g (D : ℝ) (fun i => (κ i : ℝ)) 0 ψ := by
  dsimp only
  let K_diff : Coupling (Fin n) := diffusiveCoupling g D
  let θ_vec : EuclideanSpace ℝ (Fin n) := WithLp.toLp 2 (fun _ : Fin n => θ₀)
  let ψ_vec : EuclideanSpace ℝ (Fin n) := WithLp.toLp 2 ψ
  have hline_eq : (fun s : ℝ =>
      Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + s * ψ i) (fun _ => θ₀)))
      = fun s : ℝ =>
          kuramotoEnergy (Kr K_diff) (θ_vec + s • ψ_vec)
          + zeemanEnergy (fun i => (κ i : ℝ)) (fun _ => θ₀) (θ_vec + s • ψ_vec) := by
    funext s
    have hθs : (fun i : Fin n => θ₀ + s * ψ i) = (fun i : Fin n => (θ_vec + s • ψ_vec) i) := by
      funext i; simp [θ_vec, ψ_vec]
    rw [hθs]
    exact SpineDrive.energy_clamp_eq_driven K_diff κ (θ_vec + s • ψ_vec) (fun _ => θ₀)
  have hzeem_eq : (fun s : ℝ =>
      zeemanEnergy (fun i => (κ i : ℝ)) (fun _ => θ₀) (θ_vec + s • ψ_vec))
      = fun s : ℝ => -∑ i : Fin n, (κ i : ℝ) * Real.cos (s * ψ i) := by
    funext s
    unfold zeemanEnergy
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    have harg : (θ_vec + s • ψ_vec) i - θ₀ = s * ψ i := by
      simp [θ_vec, ψ_vec]
    rw [harg]
  have hzeem_d1 : ∀ s : ℝ, HasDerivAt
      (fun t : ℝ => zeemanEnergy (fun i => (κ i : ℝ)) (fun _ => θ₀) (θ_vec + t • ψ_vec))
      (∑ i : Fin n, (κ i : ℝ) * ψ i * Real.sin (s * ψ i)) s := by
    intro s
    rw [hzeem_eq]
    have hbuild : HasDerivAt
        (fun t : ℝ => -∑ i : Fin n, (κ i : ℝ) * Real.cos (t * ψ i))
        (-∑ i : Fin n, (κ i : ℝ) * (-Real.sin (s * ψ i) * ψ i)) s := by
      refine HasDerivAt.neg (HasDerivAt.fun_sum fun i _ => ?_)
      exact ((hasDerivAt_mul_const (ψ i)).cos).const_mul (κ i : ℝ)
    convert hbuild using 1
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  have hzeem_d2 : HasDerivAt
      (fun s : ℝ => ∑ i : Fin n, (κ i : ℝ) * ψ i * Real.sin (s * ψ i))
      (∑ i : Fin n, (κ i : ℝ) * (ψ i) ^ 2) 0 := by
    have hbuild : HasDerivAt
        (fun s : ℝ => ∑ i : Fin n, (κ i : ℝ) * ψ i * Real.sin (s * ψ i))
        (∑ i : Fin n, (κ i : ℝ) * ψ i * (Real.cos (0 * ψ i) * ψ i)) 0 := by
      refine HasDerivAt.fun_sum fun i _ => ?_
      exact ((hasDerivAt_mul_const (ψ i)).sin).const_mul ((κ i : ℝ) * ψ i)
    convert hbuild using 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [zero_mul, Real.cos_zero]
    ring
  have hd1_all : ∀ s : ℝ, HasDerivAt
      (fun t : ℝ =>
        Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + t * ψ i) (fun _ => θ₀)))
      ((∑ i : Fin n, ∑ j : Fin n,
          Kr K_diff i j * (ψ_vec i - ψ_vec j) *
            Real.sin ((θ_vec i - θ_vec j) + s * (ψ_vec i - ψ_vec j)))
       + ∑ i : Fin n, (κ i : ℝ) * ψ i * Real.sin (s * ψ i)) s := by
    intro s
    rw [hline_eq]
    exact (Foundation.Rung0.kuramotoLine_hasDerivAt (Kr K_diff) θ_vec ψ_vec s).add (hzeem_d1 s)
  have hd1_zero : deriv (fun s : ℝ =>
      Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + s * ψ i) (fun _ => θ₀))) 0 = 0 := by
    rw [(hd1_all 0).deriv]
    have h1 : ∑ i : Fin n, ∑ j : Fin n,
        Kr K_diff i j * (ψ_vec i - ψ_vec j) *
          Real.sin ((θ_vec i - θ_vec j) + 0 * (ψ_vec i - ψ_vec j)) = 0 := by
      refine Finset.sum_eq_zero fun i _ => Finset.sum_eq_zero fun j _ => ?_
      have harg : (θ_vec i - θ_vec j) + 0 * (ψ_vec i - ψ_vec j) = 0 := by
        simp [θ_vec]
      rw [harg, Real.sin_zero, mul_zero]
    have h2 : ∑ i : Fin n, (κ i : ℝ) * ψ i * Real.sin (0 * ψ i) = 0 := by
      refine Finset.sum_eq_zero fun i _ => by rw [zero_mul, Real.sin_zero, mul_zero]
    rw [h1, h2, add_zero]
  have hd2_zero : deriv (deriv (fun s : ℝ =>
      Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + s * ψ i) (fun _ => θ₀)))) 0
      = (∑ i : Fin n, ∑ j : Fin n, (D : ℝ) / 2 * (g i j : ℝ) * (ψ i - ψ j) ^ 2)
        + ∑ i : Fin n, (κ i : ℝ) * (ψ i) ^ 2 := by
    have hderiv_fn : deriv (fun s : ℝ =>
        Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + s * ψ i) (fun _ => θ₀)))
        = fun s : ℝ =>
            (∑ i : Fin n, ∑ j : Fin n,
              Kr K_diff i j * (ψ_vec i - ψ_vec j) *
                Real.sin ((θ_vec i - θ_vec j) + s * (ψ_vec i - ψ_vec j)))
            + ∑ i : Fin n, (κ i : ℝ) * ψ i * Real.sin (s * ψ i) :=
      funext fun s => (hd1_all s).deriv
    rw [hderiv_fn]
    have hkur_d2 := Foundation.Rung0.kuramotoLine_deriv2_hasDerivAt (Kr K_diff) θ_vec ψ_vec 0
    have htot_d2 := hkur_d2.fun_add hzeem_d2
    rw [htot_d2.deriv]
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    have hcos : Real.cos ((θ_vec i - θ_vec j) + 0 * (ψ_vec i - ψ_vec j)) = 1 := by
      simp [θ_vec]
    rw [hcos, mul_one]
    simp only [Kr, K_diff, diffusiveCoupling, NNReal.coe_mul, NNReal.coe_div, NNReal.coe_ofNat, ψ_vec]
  have hE_half : (1 / 2 : ℝ) * deriv (deriv (fun s : ℝ =>
      Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + s * ψ i) (fun _ => θ₀)))) 0
      = screenedEnergy g (D : ℝ) (fun i => (κ i : ℝ)) 0 ψ := by
    rw [hd2_zero]
    unfold screenedEnergy dirichletEnergy
    have hsrc0 : ∑ i : Fin n, (0 : Fin n → ℝ) i * ψ i = 0 := by simp
    rw [hsrc0, sub_zero]
    have hfactor : ∑ i : Fin n, ∑ j : Fin n, (D : ℝ) / 2 * (g i j : ℝ) * (ψ i - ψ j) ^ 2
        = ((D : ℝ) / 2) * ∑ i : Fin n, ∑ j : Fin n, (g i j : ℝ) * (ψ i - ψ j) ^ 2 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by ring
    rw [hfactor]
    ring
  have hquad_eq : screenedEnergy g (D : ℝ) (fun i => (κ i : ℝ)) 0 ψ
      = (1 / 2 : ℝ) * ∑ i : Fin n, ψ i * screenedLaplacian g (D : ℝ) (fun i => (κ i : ℝ)) ψ i := by
    rw [screenedLaplacian_quadform_eq g hg (D : ℝ) (fun i => (κ i : ℝ)) ψ]
    unfold screenedEnergy dirichletEnergy
    simp only [Pi.zero_apply, zero_mul, Finset.sum_const_zero, sub_zero]
    ring
  have hdiff_exact :
      Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + 1 * ψ i) (fun _ => θ₀))
      - Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + 0 * ψ i) (fun _ => θ₀))
      = (∑ i : Fin n, ∑ j : Fin n, ((D : ℝ) / 2 * (g i j : ℝ)) * (1 - Real.cos (ψ i - ψ j)))
        + ∑ i : Fin n, (κ i : ℝ) * (1 - Real.cos (ψ i)) := by
    have h1 := congrFun hline_eq 1
    have h0 := congrFun hline_eq 0
    have hz1 := congrFun hzeem_eq 1
    have hz0 := congrFun hzeem_eq 0
    rw [h1, h0, hz1, hz0]
    unfold kuramotoEnergy
    have hkur_diff :
        (-∑ i : Fin n, ∑ j : Fin n, Kr K_diff i j * Real.cos ((θ_vec + (1 : ℝ) • ψ_vec) i - (θ_vec + (1 : ℝ) • ψ_vec) j))
        - (-∑ i : Fin n, ∑ j : Fin n, Kr K_diff i j * Real.cos ((θ_vec + (0 : ℝ) • ψ_vec) i - (θ_vec + (0 : ℝ) • ψ_vec) j))
        = ∑ i : Fin n, ∑ j : Fin n, ((D : ℝ) / 2 * (g i j : ℝ)) * (1 - Real.cos (ψ i - ψ j)) := by
      have hsub : (∑ i : Fin n, ∑ j : Fin n, Kr K_diff i j * Real.cos ((θ_vec + (0 : ℝ) • ψ_vec) i - (θ_vec + (0 : ℝ) • ψ_vec) j))
          - (∑ i : Fin n, ∑ j : Fin n, Kr K_diff i j * Real.cos ((θ_vec + (1 : ℝ) • ψ_vec) i - (θ_vec + (1 : ℝ) • ψ_vec) j))
          = ∑ i : Fin n, ∑ j : Fin n, ((D : ℝ) / 2 * (g i j : ℝ)) * (1 - Real.cos (ψ i - ψ j)) := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun j _ => ?_
        have ha0 : (θ_vec + (0 : ℝ) • ψ_vec) i - (θ_vec + (0 : ℝ) • ψ_vec) j = 0 := by
          simp [θ_vec]
        have ha1 : (θ_vec + (1 : ℝ) • ψ_vec) i - (θ_vec + (1 : ℝ) • ψ_vec) j = ψ i - ψ j := by
          simp [θ_vec, ψ_vec]
        rw [ha0, ha1, Real.cos_zero]
        simp only [Kr, K_diff, diffusiveCoupling, NNReal.coe_mul, NNReal.coe_div, NNReal.coe_ofNat]
        ring
      linarith
    have hzeem_diff :
        (-∑ i : Fin n, (κ i : ℝ) * Real.cos (1 * ψ i))
        - (-∑ i : Fin n, (κ i : ℝ) * Real.cos (0 * ψ i))
        = ∑ i : Fin n, (κ i : ℝ) * (1 - Real.cos (ψ i)) := by
      have hsub : (∑ i : Fin n, (κ i : ℝ) * Real.cos (0 * ψ i))
          - (∑ i : Fin n, (κ i : ℝ) * Real.cos (1 * ψ i))
          = ∑ i : Fin n, (κ i : ℝ) * (1 - Real.cos (ψ i)) := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [zero_mul, one_mul, Real.cos_zero]
        ring
      linarith
    linarith
  have hdiff_nn : 0 ≤
      Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + 1 * ψ i) (fun _ => θ₀))
      - Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + 0 * ψ i) (fun _ => θ₀)) := by
    rw [hdiff_exact]
    refine add_nonneg ?_ ?_
    · refine Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => ?_
      exact mul_nonneg (by positivity) (by linarith [Real.cos_le_one (ψ i - ψ j)])
    · refine Finset.sum_nonneg fun i _ => ?_
      exact mul_nonneg (NNReal.coe_nonneg _) (by linarith [Real.cos_le_one (ψ i)])
  have hdiff_le :
      Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + 1 * ψ i) (fun _ => θ₀))
      - Spine.energy (clampCoupling K_diff κ) (clampState (fun i => θ₀ + 0 * ψ i) (fun _ => θ₀))
      ≤ screenedEnergy g (D : ℝ) (fun i => (κ i : ℝ)) 0 ψ := by
    rw [hdiff_exact]
    have h1 : (∑ i : Fin n, ∑ j : Fin n, ((D : ℝ) / 2 * (g i j : ℝ)) * (1 - Real.cos (ψ i - ψ j)))
        ≤ dirichletEnergy g (D : ℝ) ψ := by
      unfold dirichletEnergy
      have hle : (∑ i : Fin n, ∑ j : Fin n, ((D : ℝ) / 2 * (g i j : ℝ)) * (1 - Real.cos (ψ i - ψ j)))
          ≤ ∑ i : Fin n, ∑ j : Fin n, ((D : ℝ) / 2 * (g i j : ℝ)) * ((ψ i - ψ j) ^ 2 / 2) :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ =>
          mul_le_mul_of_nonneg_left (one_sub_cos_le_half_sq (ψ i - ψ j)) (by positivity)
      have heq : (∑ i : Fin n, ∑ j : Fin n, ((D : ℝ) / 2 * (g i j : ℝ)) * ((ψ i - ψ j) ^ 2 / 2))
          = ((D : ℝ) / 4) * ∑ i : Fin n, ∑ j : Fin n, (g i j : ℝ) * (ψ i - ψ j) ^ 2 := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun j _ => by ring
      linarith
    have h2 : ∑ i : Fin n, (κ i : ℝ) * (1 - Real.cos (ψ i))
        ≤ (1 / 2 : ℝ) * ∑ i : Fin n, (κ i : ℝ) * (ψ i) ^ 2 := by
      have hle : ∑ i : Fin n, (κ i : ℝ) * (1 - Real.cos (ψ i))
          ≤ ∑ i : Fin n, (κ i : ℝ) * ((ψ i) ^ 2 / 2) :=
        Finset.sum_le_sum fun i _ =>
          mul_le_mul_of_nonneg_left (one_sub_cos_le_half_sq (ψ i)) (NNReal.coe_nonneg _)
      have heq : ∑ i : Fin n, (κ i : ℝ) * ((ψ i) ^ 2 / 2)
          = (1 / 2 : ℝ) * ∑ i : Fin n, (κ i : ℝ) * (ψ i) ^ 2 := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => by ring
      linarith
    unfold screenedEnergy
    simp only [Pi.zero_apply, zero_mul, Finset.sum_const_zero, sub_zero]
    linarith
  exact ⟨hd1_zero, hE_half, hE_half.trans hquad_eq, hdiff_nn, hdiff_le⟩

end SpineBridge

/-! ## Registered Rung-0 Spine-Rooted Nodes -/

def node_screenedLaplacian_quadform_posDef : NodeMeta :=
  { decl := ``screenedLaplacian_quadform_posDef, rung := 0, kind := .proven, root := .rooted,
    title := "SCREENED LAPLACIAN POSITIVE-DEFINITENESS: for symmetric conductance g : Coupling, D >= 0, and screening kappa > 0, the quadratic form sum h_u (L_kappa h)_u is strictly positive for every h != 0 (via GroundedLaplacian.grounded_quadform_posDef)",
    paper := "SpatialConductanceNavigation.lean; GroundedLaplacian.lean; d419_maze_engine.py" }

def node_screenedLaplacian_bijective : NodeMeta :=
  { decl := ``screenedLaplacian_bijective, rung := 0, kind := .proven, root := .rooted,
    title := "SCREENED POISSON BIJECTIVITY & UNIQUE EQUILIBRIUM: L_kappa is bijective on finite conductance lattices, guaranteeing a unique standing-wave equilibrium psi* for every source S",
    paper := "SpatialConductanceNavigation.lean; d419_maze_engine.py" }

def node_screenedPoisson_unique_global_min : NodeMeta :=
  { decl := ``screenedPoisson_unique_global_min, rung := 0, kind := .proven, root := .rooted,
    title := "UNIQUE STRICT GLOBAL MINIMUM OF SCREENED-POISSON ENERGY: exact identity E(psi* + h) - E(psi*) = (1/2) sum h_u (L_kappa h)_u certifies psi* as the unique strict global minimizer",
    paper := "SpatialConductanceNavigation.lean; d419_maze_engine.py::_nb_wave_energy" }

def node_m_matrix_nonneg_of_source_nonneg : NodeMeta :=
  { decl := ``m_matrix_nonneg_of_source_nonneg, rung := 0, kind := .proven, root := .rooted,
    title := "M-MATRIX DISCRETE MINIMUM PRINCIPLE: on any nonnegative conductance lattice with D >= 0 and kappa > 0, nonnegative source S >= 0 forces equilibrium psi* >= 0 everywhere",
    paper := "SpatialConductanceNavigation.lean; d419_maze_engine.py" }

def node_strict_positivity_on_connected_component : NodeMeta :=
  { decl := ``strict_positivity_on_connected_component, rung := 0, kind := .proven, root := .rooted,
    title := "STRICT POSITIVITY ON CONNECTED COMPONENT: if S u0 > 0 and site u is reachable from u0 along positive-conductance bonds (ReflTransGen), then psi* u > 0 strictly",
    paper := "SpatialConductanceNavigation.lean; d419_maze_engine.py" }

def node_no_spurious_interior_maxima : NodeMeta :=
  { decl := ``no_spurious_interior_maxima, rung := 0, kind := .proven, root := .rooted,
    title := "NO SPURIOUS INTERIOR MAXIMA & MONOTONE SOURCE PATH: at a source-free site (S u = 0, psi u > 0), equilibrium guarantees a positively bonded neighbor v with (1 + kappa_u/(D deg_u)) psi_u <= psi_v, small residuals |grad E_u| < kappa_u psi_u preserve strict escape, and S >= 0 guarantees a strictly increasing bond path to a positive source",
    paper := "SpatialConductanceNavigation.lean; d419_maze_engine.py" }

def node_gershgorin_spectral_bound : NodeMeta :=
  { decl := ``gershgorin_spectral_bound, rung := 0, kind := .proven, root := .rooted,
    title := "GERSHGORIN SPECTRAL BOUND: sum h_u (L_kappa h)_u <= (2 D d_max + kappa_max) sum h_u^2 (giving lambda_max <= 8 D + kappa_max on 4-neighbor g <= 1 no-self-loop grids)",
    paper := "SpatialConductanceNavigation.lean; d419_maze_engine.py:293" }

def node_explicit_euler_lyapunov_descent : NodeMeta :=
  { decl := ``explicit_euler_lyapunov_descent, rung := 0, kind := .proven, root := .rooted,
    title := "EXPLICIT EULER LYAPUNOV DESCENT & POSITIVITY INVARIANCE: simultaneous Euler satisfies E(psi - dt grad E) - E(psi) <= -dt (1 - (dt/2)(2 D d_max + kappa_max)) ||grad E||^2 (strict descent for dt < 2/(2 D d_max + kappa_max)) and separate positivity invariance for dt(D d_max + kappa_max) <= 1",
    paper := "SpatialConductanceNavigation.lean; d419_maze_engine.py::_nb_relax_wave_field" }

def node_zero_flux_and_component_decoupling_across_cut : NodeMeta :=
  { decl := ``zero_flux_and_component_decoupling_across_cut, rung := 0, kind := .proven, root := .rooted,
    title := "ZERO FLUX & COMPONENT DECOUPLING ACROSS CUT WALL: when g u v = 0 across A / A^c, cross-cut Dirichlet sum vanishes, energy splits additively, S|_A = 0 forces psi*|_A = 0 regardless of S|_{A^c}, and bond flux has exact zero bleed",
    paper := "SpatialConductanceNavigation.lean; d420_engine.py::_nb_bond_weighted_grad" }

def node_small_angle_spine_dirichlet_bridge : NodeMeta :=
  { decl := ``small_angle_spine_dirichlet_bridge, rung := 0, kind := .proven, root := .rooted,
    title := "SMALL-ANGLE SPINE DIRICHLET BRIDGE: (1/2) d^2/ds^2|_0 Spine.energy on SpineDrive.clampCoupling((D/2) g, kappa) around synchronized phase equals screenedEnergy g D kappa 0 psi = (1/2) sum psi_i (L_kappa psi)_i, with global upper bound 0 <= E_spine(theta0 + psi) - E_spine(theta0) <= screenedEnergy",
    paper := "SpatialConductanceNavigation.lean; Spine.lean; SpineDrive.lean; GroundedLaplacian.lean" }

end Foundation.Rung0.SpatialConductanceNavigation
