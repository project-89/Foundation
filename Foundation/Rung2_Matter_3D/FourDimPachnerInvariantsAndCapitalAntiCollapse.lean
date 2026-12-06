/-
Rung 2 (matter / 3D) — EXACT 4D COMBINATORIAL PSEUDOMANIFOLDS, 5-VALENT DUAL-GRAPH &
DEHN–SOMMERVILLE INVARIANTS, ALL FIVE 4D PACHNER MOVES, EQUILATERAL 4D REGGE CURVATURE
FRUSTRATION (`θ₄ = arccos(1/4)`), COHERENCE CAPITAL & `Spine.clr` HUB-VS-POLYMER ANTI-COLLAPSE,
AND CURVED-4D `Spin(4) × U(1)` `r = 4/5` SIMPLEX-PROJECTOR FERMION ALGEBRA (Module 48).

Formalizes four substantive, non-tautological pillars of zero-free-parameter 4D living simplicial
spacetime (`EXP-LP-045` / `EXP-LP-046` mathematical core):

1. **Part 1 — Exact 4D Combinatorial Pseudomanifolds, 5-Valent Dual-Graph Theorem,
   Dehn–Sommerville Relations & ALL FIVE 4D Pachner Moves (`root := .mathematics`):**
   - `ClosedSimplicial4Manifold V`: finite vertex type `V` with `simplices : Finset (Finset V)`
     of cardinality `5` such that every 3-face `τ` (`τ.card = 4`, `∃ σ ∈ simplices, τ ⊆ σ`)
     lies in exact cardinality `2` four-simplices;
   - `dual_graph_five_regular`: EVERY 4-simplex `σ ∈ M.simplices` has exact dual degree `5`
     (`(M.dualNeighbors σ).card = 5`, via explicit bijection `σ' ↦ σ ∩ σ'` onto `σ.powersetCard 4`);
   - `dehn_sommerville_5N4_eq_2N3`: genuine `Finset.sum` double-counting proof of
     **`5 * M.simplices.card = 2 * M.faces3.card`**;
   - `triangle_incidence_sum_eq_10N4`: genuine `Finset.sum` double-counting proof (`Nat.choose 5 3 = 10`)
     of **`∑ t ∈ M.faces2, M.hingeOrder t = 10 * M.simplices.card`**;
   - Concrete canonical witness `boundarySimplex5` ($\partial \Delta^5 \cong S^4$ on `Fin 6`):
     certified `ClosedSimplicial4Manifold` with exact counts `N₀ = 6, N₁ = 15, N₂ = 20, N₃ = 15,
     N₄ = 6`, `χ = 2`, uniform `hingeOrder = 3`, and complete 5-regular dual graph `K₆`;
   - Exact `FVector4` Dehn–Sommerville algebra (`dehn_sommerville_N2_formula`:
     **`N₂ = 2 N₀ + 2 N₄ - 2 χ`**, specializing on $S^4$ to `N₂ = 2 N₀ + 2 N₄ - 4`) and ALL FIVE
     4D Pachner moves `Pachner4Move` (`m15, m51, m24, m42, m33`) + arbitrary finite move sequences
     preserving `euler4`, `ds1`, `ds2`, and `N₂ = 2 N₀ + 2 N₄ - 2 χ`, with exact inverse cancellation.
   - **HARD BOUNDARY:** Certifies exact finite 4D combinatorial pseudomanifold identities,
     Dehn–Sommerville algebra, and the five 4D Pachner `f`-vector transitions (`applyPachner`
     formalizes exact `f`-vector arithmetic transitions, NOT geometric simplicial surgery on
     `ClosedSimplicial4Manifold`); does NOT formalize PL-homeomorphism ergodicity (Pachner's
     theorem) or dynamical Monte Carlo / Metropolis Markov chains.

2. **Part 2 — Exact 4D Equilateral Simplex Dihedral Angle `θ₄ = arccos(1/4)`, Regge Curvature
   Frustration & Flat-Manifold Ratio `N₂/N₄ = 5 arccos(1/4) / π` (`root := .mathematics`):**
   - Bridged directly from `Mod47.simplexUnit4` (`u_a · u_a = 1`, `u_a · u_b = -1/4` for `a ≠ b`),
     proving interior dihedral angle `theta4 = Real.arccos (1 / 4) ∈ (0, π / 2)` with
     `Real.cos (Real.pi - theta4) = dot4 (simplexUnit4 a) (simplexUnit4 b) = -1/4`;
   - Kernel-certified strict numerical enclosure **`1.318 < theta4 ∧ theta4 < 1.319`** and
     **`4 * theta4 < 2 * Real.pi ∧ 2 * Real.pi < 5 * theta4`**;
   - Exact 4D equilateral Regge curvature frustration `no_integer_flat_equilateral_hinge4`:
     `∀ q : ℕ, reggeDeficit4 q ≠ 0`, with exact sign split `q ≤ 4 → 0 < reggeDeficit4 q`
     and `5 ≤ q → reggeDeficit4 q < 0`;
   - Exact linear EDT Regge action identity `total_regge_action_eq_linear_edt` on ANY
     `ClosedSimplicial4Manifold V`:
     `∑ t ∈ M.faces2, reggeDeficit4 (M.hingeOrder t) = 2 π N₂ - 10 θ₄ N₄`,
     average-deficit zero biconditional `avg_regge_deficit_zero_iff` (`N₂ / N₄ = 5 θ₄ / π`),
     certified enclosure **`2.097 < 5 * theta4 / Real.pi ∧ 5 * theta4 / Real.pi < 2.099`**
     (matching `EXP-LP-046`'s `2.098` flat benchmark), and strictly positive total curvature witness
     `40 π - 60 θ₄ > 0` on `boundarySimplex5` ($S^4$).
   - **HARD BOUNDARY:** Certifies exact equilateral 4-simplex dihedral geometry and linear Regge
     deficit identities; does NOT prove existence of a non-perturbative 4D continuum limit
     (`d_S → 4.00` without causal foliation remains open).

3. **Part 3 — Exact `Coherence Capital` & `Spine.clr` Hub-vs-Polymer Anti-Collapse Theorems
   (`root := .rooted` to `Capital.lean`, `Spine.lean`, `Bessel.lean`, `Mod47`):**
   - Vertex-degree participation ratio `prVert d = (∑ dᵢ)² / (N ∑ dᵢ²)`: proves exact bounds
     `1 / N ≤ prVert d ≤ 1`, exact uniformity characterization `prVert d = 1 ↔ ∀ i j, d i = d j`,
     and singular-hub collapse bound `prVert d ≤ 1 / (N f²)` (forcing logarithmic penalty
     `-Real.log (I_phi * prVert d) ≥ Real.log (N f²)` for any `I_phi ∈ (0, 1]`), with explicit
     uniform (`prVert = 1`) and singular-hub witnesses;
   - Proves `R0_lt_half` (`∀ K > 0, Foundation.Bessel.R0 K < K / 2` via `d/dK (K²/2 - F_Bessel K) =
     K R₀(K)² > 0`), yielding `clr_subcritical_melted_unique` (`r_eff ≤ 4 ⟹ ∀ K > 0, Spine.clr < 0`,
     unique non-negative equilibrium `K = 0` with `Foundation.Rung0.capital (R0 0) 0 = 0`) contrasted
     against `clr_supercritical_positive_capital` (`r_eff > 4 ⟹ ∃ K* ∈ (0, r_eff / 2)` solving
     `Spine.clr = 0` with strictly positive `Foundation.Rung0.capital (R0 K*) K* > 0`);
   - Exact Chebyshev rational evaluation `hinge_clr_separation_theorem` on the 4D Regge frustration
     profile `rEffHinge rInf q = rInf * (1 + cos(reggeDeficit4 q)) / 2` at `rInf = 67 / 10`:
     near-flat hinges `q ∈ {4, 5}` are strictly supercritical (`r_eff > 4`, ordered `K* > 0`,
     `capital > 0`), whereas polymer necks `q = 3` and crumpled spines `q ∈ {6, 7, 8}` are strictly
     subcritical (`0 < r_eff < 4`, melted `K* = 0`, `capital = 0`); accompanied by the explicit
     honest $2\pi$-periodicity counter-witness `rEffHinge_cosine_wraparound_q9`
     (`rEffHinge (67 / 10) 9 = 24187 / 4096 > 4`, quasi-period $2\pi/\theta_4 \approx 4.767$),
     showing high-order `q ≥ 9` spine suppression relies on the global hub participation-ratio
     penalty `prVert d ≤ 1 / (N f²)` (or a non-periodic deficit profile), not cosine-wrapped
     single-hinge melting alone;
   - Combined `coherence_capital_hub_collapse_and_clr_hinge_window` for extensive triangulation
     Coherence Capital `Foundation.Rung0.capital I_phi (prVert d)`.
   - **HARD BOUNDARY:** Certifies exact participation-ratio inequalities, single-hinge `Spine.clr`
     phase separation (including its exact cosine wrap-around counter-witness at `q = 9`), and
     `Capital.capital` anti-collapse bounds; does NOT prove global thermodynamic phase-diagram
     convergence or non-perturbative 4D continuum limit (`d_S → 4.00` without causal foliation
     remains open).

4. **Part 4 — Exact Curved-4D `Spin(4)` / `Spin^c(4)` + `r = 4/5` Simplex-Projector Fermion Algebra
   on Arbitrary 5-Valent Dual Graphs (`root := .rooted` via `SpineGauge` + `Mod47` Part 1):**
   - `IsSpin4Link U R`: unitary `U ∈ M₄(ℂ)` commuting with `gamma5`, orthogonal `R ∈ M₄(ℝ)`, and
     exact Clifford equivariance `∀ v, U * gammaDot v * Uᴴ = gammaDot (R.mulVec v)` (characterizing
     `Spin^c(4)` by allowing a global scalar phase `e^{i α}`, strictly generalizing `Spin(4)`,
     while the explicit witness family `spin01 θ` lies strictly in `Spin(4)`);
   - Curved simplex-projector hopping block `H_curved r e U φ = e^{i φ} (simplexHop r e * U)`:
     proves `curved_simplex_nonbacktracking_iff` (`H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) =
     (r² - 16/25) I₄`, vanishing iff `r = ±4/5`, uniquely `r = 4/5` for `r > 0` on ANY curved 4D
     link & arbitrary $U(1)$ phase!) and `curved_hopping_gamma5_hermitian` at `r = 4/5`;
   - Full curved 4D dual-graph Dirac operator `D_curved G` and `Q_curved G := Γ₅ D_curved G` on
     ANY finite symmetric graph `ι`: proves global `Γ₅`-Hermiticity (`Γ₅ Dᴴ Γ₅ = D`, `Qᴴ = Q`,
     `(Q * Q).PosSemidef`), exact local $U(1)$ gauge covariance (`D' = G D Gᴴ`, `Q' = G Q Gᴴ`,
     `det(Q' Q') = det(Q Q)`) bridged directly via `u1TwistOf` to `SpineGauge.gaugeTwist` and
     `SpineGauge.holonomy`, and exact local `Spin(4)`/`Spin^c(4)` frame-rotation covariance
     (`det(Q' Q') = det(Q Q)`);
   - Explicit non-trivial `Spin(4)` witness `spin01 θ = cos(θ/2) I₄ - sin(θ/2) γ₀ γ₁` covering
     `rot01 θ ∈ SO(4)` for ALL `θ : ℝ` with `spin01 (π/2) ≠ 1`, plus an explicit curved non-identity
     `Spin(4) × U(1)` 5-valent dual-graph witness `curvedBoundarySimplex5Witness` on `Fin 6`,
     formally proved isomorphic to `boundarySimplex5.dualAdj` ($\partial \Delta^5 \cong S^4$, $K_6$)
     with certified non-trivial triangle `Spin(4)` holonomy `U 0 1 * U 1 2 * U 2 0 = spin01 (π/2) ≠ 1`,
     non-trivial `SO(4)` holonomy `R 0 1 * R 1 2 * R 2 0 = rot01 (π/2) ≠ 1`, and non-pure-gauge
     `SpineGauge.holonomy = (1 : Real.Angle) ≠ 0` around `0 → 1 → 2 → 0` (noting honestly that
     `curvedBoundarySimplex5Witness.e` is a minimal unit-normal algebraic witness with collinear
     normals at vertex `0`, not a geometric regular-simplex facet-normal frame).
   - **HARD BOUNDARY:** Certifies exact finite-graph curved `Spin^c(4) × U(1)` Dirac operator algebra,
     `SpineGauge` twist/holonomy rooting, `r = 4/5` non-backtracking, `Γ₅`-Hermiticity, and 1-loop
     determinant gauge invariance; does NOT prove infinite-volume reflection positivity on arbitrary
     curved triangulations or continuum Einstein–Maxwell / Dirac convergence.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2` `root := .mathematics`,
`Parts 3, 4` `root := .rooted`; completely kernel-certified with zero placeholders, zero custom
axioms, zero warnings, zero compiler option overrides, and zero global instances; strictly standard
Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung2_Matter_3D.RepulsiveGravitySequesteringAndHorizons
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity

namespace Foundation.Rung2.FourDimPachnerInvariantsAndCapitalAntiCollapse

open scoped Matrix
open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung0.SpineGauge (Twist gaugeTwist holonomy)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (dot4 normSq4 normSq4_neg gammaE gamma5 gammaE_clifford_algebra gammaDot
   simplexHop simplexHop_backtrack_product_and_uniqueness simplexHop_r45_projector_properties
   simplexUnit4 simplexUnit4_geometry F_Bessel F_Bessel_eq F_Bessel_eq_capital
   clr_supercritical_ordered_equilibrium_exists)

/-! ## Part 1 — Exact 4D Combinatorial Pseudomanifolds, 5-Valent Dual-Graph Theorem,
Dehn–Sommerville Relations & ALL FIVE 4D Pachner Moves (`root := .mathematics`) -/

section Combinatorial4ManifoldsAndPachner

/-- A finite closed 4-dimensional combinatorial pseudomanifold on a finite vertex type `V`:
every top simplex has 5 vertices (`4`-simplex), and every 3-face (`card = 4`) contained in some
4-simplex lies in **exact cardinality `2`** 4-simplices. -/
structure ClosedSimplicial4Manifold (V : Type*) [Fintype V] [DecidableEq V] where
  simplices : Finset (Finset V)
  card_eq_five : ∀ σ ∈ simplices, σ.card = 5
  pseudomanifold : ∀ τ : Finset V, τ.card = 4 → (∃ σ ∈ simplices, τ ⊆ σ) →
    (simplices.filter (fun σ => τ ⊆ σ)).card = 2

namespace ClosedSimplicial4Manifold

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The finite set of 3-faces (tetrahedra, cardinality `4`) of `M`. -/
def faces3 (M : ClosedSimplicial4Manifold V) : Finset (Finset V) :=
  M.simplices.biUnion (fun σ => σ.powersetCard 4)

/-- The finite set of 2-faces (triangles / hinges, cardinality `3`) of `M`. -/
def faces2 (M : ClosedSimplicial4Manifold V) : Finset (Finset V) :=
  M.simplices.biUnion (fun σ => σ.powersetCard 3)

/-- The finite set of 1-faces (edges, cardinality `2`) of `M`. -/
def faces1 (M : ClosedSimplicial4Manifold V) : Finset (Finset V) :=
  M.simplices.biUnion (fun σ => σ.powersetCard 2)

/-- The finite set of 0-faces (active vertices, cardinality `1`) of `M`. -/
def faces0 (M : ClosedSimplicial4Manifold V) : Finset (Finset V) :=
  M.simplices.biUnion (fun σ => σ.powersetCard 1)

/-- Hinge order (number of 4-simplices incident to a triangle `t`). -/
def hingeOrder (M : ClosedSimplicial4Manifold V) (t : Finset V) : ℕ :=
  (M.simplices.filter (fun σ => t ⊆ σ)).card

/-- Dual-graph adjacency: two distinct 4-simplices sharing a 3-face (`|σ₁ ∩ σ₂| = 4`). -/
def dualAdj (M : ClosedSimplicial4Manifold V) (σ₁ σ₂ : Finset V) : Prop :=
  σ₁ ∈ M.simplices ∧ σ₂ ∈ M.simplices ∧ σ₁ ≠ σ₂ ∧ (σ₁ ∩ σ₂).card = 4

/-- Decidable dual-neighbor `Finset` of a 4-simplex `σ`. -/
def dualNeighbors (M : ClosedSimplicial4Manifold V) (σ : Finset V) : Finset (Finset V) :=
  M.simplices.filter (fun σ' => σ ≠ σ' ∧ (σ ∩ σ').card = 4)

lemma mem_dualNeighbors_iff (M : ClosedSimplicial4Manifold V) {σ σ' : Finset V}
    (hσ : σ ∈ M.simplices) :
    σ' ∈ M.dualNeighbors σ ↔ M.dualAdj σ σ' := by
  simp only [dualNeighbors, Finset.mem_filter, dualAdj]
  exact ⟨fun ⟨hσ', hne, hcard⟩ => ⟨hσ, hσ', hne, hcard⟩,
    fun ⟨_, hσ', hne, hcard⟩ => ⟨hσ', hne, hcard⟩⟩

lemma dualAdj_symm (M : ClosedSimplicial4Manifold V) {σ₁ σ₂ : Finset V}
    (h : M.dualAdj σ₁ σ₂) : M.dualAdj σ₂ σ₁ := by
  rcases h with ⟨h1, h2, hne, hcard⟩
  exact ⟨h2, h1, hne.symm, by rw [Finset.inter_comm]; exact hcard⟩

lemma mem_faces3_iff (M : ClosedSimplicial4Manifold V) {τ : Finset V} :
    τ ∈ M.faces3 ↔ τ.card = 4 ∧ ∃ σ ∈ M.simplices, τ ⊆ σ := by
  simp only [faces3, Finset.mem_biUnion, Finset.mem_powersetCard]
  constructor
  · rintro ⟨σ, hσ, hsub, hcard⟩
    exact ⟨hcard, σ, hσ, hsub⟩
  · rintro ⟨hcard, σ, hσ, hsub⟩
    exact ⟨σ, hσ, hsub, hcard⟩

lemma mem_faces2_iff (M : ClosedSimplicial4Manifold V) {t : Finset V} :
    t ∈ M.faces2 ↔ t.card = 3 ∧ ∃ σ ∈ M.simplices, t ⊆ σ := by
  simp only [faces2, Finset.mem_biUnion, Finset.mem_powersetCard]
  constructor
  · rintro ⟨σ, hσ, hsub, hcard⟩
    exact ⟨hcard, σ, hσ, hsub⟩
  · rintro ⟨hcard, σ, hσ, hsub⟩
    exact ⟨σ, hσ, hsub, hcard⟩

/-- **Exact 5-Valent Dual-Graph Theorem:**
in ANY finite closed 4D combinatorial pseudomanifold `M`, EVERY 4-simplex `σ ∈ M.simplices` has
exact dual degree `5` (`(M.dualNeighbors σ).card = 5`). -/
theorem dual_graph_five_regular (M : ClosedSimplicial4Manifold V)
    {σ : Finset V} (hσ : σ ∈ M.simplices) :
    (M.dualNeighbors σ).card = 5 := by
  have hbij : (M.dualNeighbors σ).card = (σ.powersetCard 4).card := by
    refine Finset.card_bij (fun σ' _ => σ ∩ σ') ?_ ?_ ?_
    · intro σ' hσ'
      simp only [dualNeighbors, Finset.mem_filter] at hσ'
      exact Finset.mem_powersetCard.mpr ⟨Finset.inter_subset_left, hσ'.2.2⟩
    · intro σ₁ hσ₁ σ₂ hσ₂ heq
      simp only [dualNeighbors, Finset.mem_filter] at hσ₁ hσ₂
      set τ := σ ∩ σ₁
      have hτ_card : τ.card = 4 := hσ₁.2.2
      have hτ_sub_σ : τ ⊆ σ := Finset.inter_subset_left
      have hτ_sub_1 : τ ⊆ σ₁ := Finset.inter_subset_right
      have hτ_sub_2 : τ ⊆ σ₂ := by rw [heq]; exact Finset.inter_subset_right
      have hcard2 := M.pseudomanifold τ hτ_card ⟨σ, hσ, hτ_sub_σ⟩
      by_contra h12
      have hsub3 : ({σ, σ₁, σ₂} : Finset (Finset V)) ⊆ M.simplices.filter (fun s => τ ⊆ s) := by
        intro s hs
        simp only [Finset.mem_insert, Finset.mem_singleton] at hs
        rcases hs with rfl | rfl | rfl
        · exact Finset.mem_filter.mpr ⟨hσ, hτ_sub_σ⟩
        · exact Finset.mem_filter.mpr ⟨hσ₁.1, hτ_sub_1⟩
        · exact Finset.mem_filter.mpr ⟨hσ₂.1, hτ_sub_2⟩
      have hle := Finset.card_le_card hsub3
      have hcard3 : ({σ, σ₁, σ₂} : Finset (Finset V)).card = 3 := by
        rw [Finset.card_insert_of_notMem, Finset.card_insert_of_notMem, Finset.card_singleton]
        · simp [h12]
        · simp [hσ₁.2.1, hσ₂.2.1]
      omega
    · intro τ hτ
      rcases Finset.mem_powersetCard.mp hτ with ⟨hτ_sub, hτ_card⟩
      set S := M.simplices.filter (fun s => τ ⊆ s)
      have hScard : S.card = 2 := M.pseudomanifold τ hτ_card ⟨σ, hσ, hτ_sub⟩
      have hσS : σ ∈ S := Finset.mem_filter.mpr ⟨hσ, hτ_sub⟩
      have herase_card : (S.erase σ).card = 1 := by
        rw [Finset.card_erase_of_mem hσS, hScard]
      obtain ⟨σ', hσ'⟩ := Finset.card_pos.mp (by omega : 0 < (S.erase σ).card)
      rcases Finset.mem_erase.mp hσ' with ⟨hne', hσ'S⟩
      rcases Finset.mem_filter.mp hσ'S with ⟨hσ'_mem, hτ_sub'⟩
      have hsub_inter : τ ⊆ σ ∩ σ' := Finset.subset_inter hτ_sub hτ_sub'
      have hne_inter : σ ∩ σ' ≠ σ := by
        intro hEq
        have hσ_le : σ ⊆ σ' := by
          intro v hv
          exact (Finset.mem_inter.mp (hEq.symm ▸ hv)).2
        have hEq_ss : σ = σ' :=
          Finset.eq_of_subset_of_card_le hσ_le (by rw [M.card_eq_five σ hσ, M.card_eq_five σ' hσ'_mem])
        exact hne' hEq_ss.symm
      have hlt5 : (σ ∩ σ').card < 5 := by
        have hss : σ ∩ σ' ⊂ σ := ssubset_iff_subset_ne.mpr ⟨Finset.inter_subset_left, hne_inter⟩
        have hlt := Finset.card_lt_card hss
        rw [M.card_eq_five σ hσ] at hlt
        exact hlt
      have hge4 : 4 ≤ (σ ∩ σ').card := by
        have h := Finset.card_le_card hsub_inter
        omega
      have hinter_card : (σ ∩ σ').card = 4 := by omega
      have hinter_eq : σ ∩ σ' = τ :=
        (Finset.eq_of_subset_of_card_le hsub_inter (by omega)).symm
      exact ⟨σ', Finset.mem_filter.mpr ⟨hσ'_mem, hne'.symm, hinter_card⟩, hinter_eq⟩
  rw [hbij, Finset.card_powersetCard, M.card_eq_five σ hσ]
  decide

/-- **First 4D Dehn–Sommerville Relation (`5 N₄ = 2 N₃`):**
proved by genuine `Finset.sum` double-counting over `M.simplices × M.faces3`. -/
theorem dehn_sommerville_5N4_eq_2N3 (M : ClosedSimplicial4Manifold V) :
    5 * M.simplices.card = 2 * M.faces3.card := by
  have hLHS : (∑ σ ∈ M.simplices, ∑ τ ∈ M.faces3, if τ ⊆ σ then (1 : ℕ) else 0) =
      5 * M.simplices.card := by
    have hinner : ∀ σ ∈ M.simplices,
        (∑ τ ∈ M.faces3, if τ ⊆ σ then (1 : ℕ) else 0) = 5 := by
      intro σ hσ
      rw [Finset.sum_boole, Nat.cast_id]
      have hfilt : M.faces3.filter (fun τ => τ ⊆ σ) = σ.powersetCard 4 := by
        ext τ
        simp only [Finset.mem_filter, M.mem_faces3_iff, Finset.mem_powersetCard]
        constructor
        · rintro ⟨⟨hcard, _⟩, hsub⟩; exact ⟨hsub, hcard⟩
        · rintro ⟨hsub, hcard⟩; exact ⟨⟨hcard, σ, hσ, hsub⟩, hsub⟩
      rw [hfilt, Finset.card_powersetCard, M.card_eq_five σ hσ]
      decide
    rw [Finset.sum_congr rfl hinner, Finset.sum_const, smul_eq_mul, mul_comm]
  have hRHS : (∑ τ ∈ M.faces3, ∑ σ ∈ M.simplices, if τ ⊆ σ then (1 : ℕ) else 0) =
      2 * M.faces3.card := by
    have hinner : ∀ τ ∈ M.faces3,
        (∑ σ ∈ M.simplices, if τ ⊆ σ then (1 : ℕ) else 0) = 2 := by
      intro τ hτ
      rw [Finset.sum_boole, Nat.cast_id]
      rcases M.mem_faces3_iff.mp hτ with ⟨hcard, hex⟩
      exact M.pseudomanifold τ hcard hex
    rw [Finset.sum_congr rfl hinner, Finset.sum_const, smul_eq_mul, mul_comm]
  rw [← hLHS, Finset.sum_comm, hRHS]

/-- **Exact 4D Triangle-Incidence Sum Identity (`∑_{t ∈ faces2} q_t = 10 N₄`):**
proved by genuine `Finset.sum` double-counting (`Nat.choose 5 3 = 10`). -/
theorem triangle_incidence_sum_eq_10N4 (M : ClosedSimplicial4Manifold V) :
    (∑ t ∈ M.faces2, M.hingeOrder t) = 10 * M.simplices.card := by
  have hLHS : (∑ σ ∈ M.simplices, ∑ t ∈ M.faces2, if t ⊆ σ then (1 : ℕ) else 0) =
      10 * M.simplices.card := by
    have hinner : ∀ σ ∈ M.simplices,
        (∑ t ∈ M.faces2, if t ⊆ σ then (1 : ℕ) else 0) = 10 := by
      intro σ hσ
      rw [Finset.sum_boole, Nat.cast_id]
      have hfilt : M.faces2.filter (fun t => t ⊆ σ) = σ.powersetCard 3 := by
        ext t
        simp only [Finset.mem_filter, M.mem_faces2_iff, Finset.mem_powersetCard]
        constructor
        · rintro ⟨⟨hcard, _⟩, hsub⟩; exact ⟨hsub, hcard⟩
        · rintro ⟨hsub, hcard⟩; exact ⟨⟨hcard, σ, hσ, hsub⟩, hsub⟩
      rw [hfilt, Finset.card_powersetCard, M.card_eq_five σ hσ]
      decide
    rw [Finset.sum_congr rfl hinner, Finset.sum_const, smul_eq_mul, mul_comm]
  have hRHS : (∑ t ∈ M.faces2, ∑ σ ∈ M.simplices, if t ⊆ σ then (1 : ℕ) else 0) =
      ∑ t ∈ M.faces2, M.hingeOrder t := by
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Finset.sum_boole, Nat.cast_id, hingeOrder]
  rw [← hRHS, Finset.sum_comm, hLHS]

end ClosedSimplicial4Manifold

/-! ### Canonical Concrete Witness `boundarySimplex5` ($\partial \Delta^5 \cong S^4$ on `Fin 6`) -/

private lemma powersetCard_five_fin6_eq_erase (σ : Finset (Fin 6)) :
    σ ∈ (Finset.univ : Finset (Fin 6)).powersetCard 5 ↔
      ∃ i : Fin 6, σ = Finset.univ.erase i := by
  rw [Finset.mem_powersetCard]
  constructor
  · rintro ⟨_, hcard⟩
    have hcomp : (Finset.univ \ σ).card = 1 := by
      rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, Fintype.card_fin, hcard]
    obtain ⟨i, hi⟩ := Finset.card_eq_one.mp hcomp
    refine ⟨i, ?_⟩
    ext x
    simp only [Finset.mem_erase, Finset.mem_univ, and_true]
    constructor
    · intro hx hxi
      subst hxi
      have hmem : x ∈ Finset.univ \ σ := by rw [hi]; exact Finset.mem_singleton_self x
      exact (Finset.mem_sdiff.mp hmem).2 hx
    · intro hne
      by_contra hx
      have hmem : x ∈ Finset.univ \ σ := Finset.mem_sdiff.mpr ⟨Finset.mem_univ x, hx⟩
      rw [hi, Finset.mem_singleton] at hmem
      exact hne hmem
  · rintro ⟨i, rfl⟩
    exact ⟨Finset.subset_univ _, by
      rw [Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ, Fintype.card_fin]⟩

private lemma filter_powersetCard_five_fin6_card (s : Finset (Fin 6)) :
    (((Finset.univ : Finset (Fin 6)).powersetCard 5).filter (fun σ => s ⊆ σ)).card =
      6 - s.card := by
  have hbij : (Finset.univ \ s).card =
      (((Finset.univ : Finset (Fin 6)).powersetCard 5).filter (fun σ => s ⊆ σ)).card := by
    refine Finset.card_bij (fun i _ => Finset.univ.erase i) ?_ ?_ ?_
    · intro i hi
      have hni : i ∉ s := (Finset.mem_sdiff.mp hi).2
      refine Finset.mem_filter.mpr ⟨(powersetCard_five_fin6_eq_erase _).mpr ⟨i, rfl⟩, ?_⟩
      intro x hx
      exact Finset.mem_erase.mpr ⟨fun hxi => hni (hxi ▸ hx), Finset.mem_univ x⟩
    · intro i _ j _ heq
      by_contra hne
      have hi : i ∈ Finset.univ.erase j := Finset.mem_erase.mpr ⟨hne, Finset.mem_univ i⟩
      rw [← heq] at hi
      exact (Finset.mem_erase.mp hi).1 rfl
    · intro σ hσ
      rcases Finset.mem_filter.mp hσ with ⟨hmem5, hsub⟩
      obtain ⟨i, rfl⟩ := (powersetCard_five_fin6_eq_erase σ).mp hmem5
      refine ⟨i, Finset.mem_sdiff.mpr ⟨Finset.mem_univ i, fun his => ?_⟩, rfl⟩
      exact (Finset.mem_erase.mp (hsub his)).1 rfl
  rw [← hbij, Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, Fintype.card_fin]

/-- Canonical closed 4D combinatorial 4-sphere $\partial \Delta^5 \cong S^4$ on `Fin 6`:
its six 4-simplices are `Finset.univ.erase i` for `i : Fin 6`. -/
def boundarySimplex5 : ClosedSimplicial4Manifold (Fin 6) where
  simplices := (Finset.univ : Finset (Fin 6)).powersetCard 5
  card_eq_five := fun _ hσ => (Finset.mem_powersetCard.mp hσ).2
  pseudomanifold := fun τ hcard _ => by
    rw [filter_powersetCard_five_fin6_card τ, hcard]

private lemma boundarySimplex5_biUnion_eq_powersetCard (k : ℕ) (hk : k ≤ 5) :
    boundarySimplex5.simplices.biUnion (fun σ => σ.powersetCard k) =
      (Finset.univ : Finset (Fin 6)).powersetCard k := by
  ext s
  simp only [Finset.mem_biUnion, Finset.mem_powersetCard, boundarySimplex5]
  constructor
  · rintro ⟨_, _, _, hcard⟩
    exact ⟨Finset.subset_univ s, hcard⟩
  · rintro ⟨_, hcard⟩
    have hcomp_pos : 0 < (Finset.univ \ s).card := by
      rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, Fintype.card_fin, hcard]
      omega
    obtain ⟨i, hi⟩ := Finset.card_pos.mp hcomp_pos
    have hni : i ∉ s := (Finset.mem_sdiff.mp hi).2
    refine ⟨Finset.univ.erase i,
      ⟨Finset.subset_univ _, by
        rw [Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ, Fintype.card_fin]⟩,
      ?_, hcard⟩
    intro x hx
    exact Finset.mem_erase.mpr ⟨fun hxi => hni (hxi ▸ hx), Finset.mem_univ x⟩

/-- **Exact Combinatorial Profile of $\partial \Delta^5 \cong S^4$ (`boundarySimplex5`):**
`N₀ = 6, N₁ = 15, N₂ = 20, N₃ = 15, N₄ = 6`, Euler characteristic `χ = 2`, uniform hinge order
`hingeOrder = 3`, and complete 5-regular dual graph `K₆`. -/
theorem boundarySimplex5_invariants :
    boundarySimplex5.faces0.card = 6 ∧
    boundarySimplex5.faces1.card = 15 ∧
    boundarySimplex5.faces2.card = 20 ∧
    boundarySimplex5.faces3.card = 15 ∧
    boundarySimplex5.simplices.card = 6 ∧
    ((boundarySimplex5.faces0.card : ℤ) - boundarySimplex5.faces1.card +
      boundarySimplex5.faces2.card - boundarySimplex5.faces3.card +
      boundarySimplex5.simplices.card = 2) ∧
    (∀ t ∈ boundarySimplex5.faces2, boundarySimplex5.hingeOrder t = 3) ∧
    (∀ σ₁ ∈ boundarySimplex5.simplices, ∀ σ₂ ∈ boundarySimplex5.simplices,
      σ₁ ≠ σ₂ → boundarySimplex5.dualAdj σ₁ σ₂) := by
  have h0 : boundarySimplex5.faces0.card = 6 := by
    unfold ClosedSimplicial4Manifold.faces0
    rw [boundarySimplex5_biUnion_eq_powersetCard 1 (by omega), Finset.card_powersetCard,
      Finset.card_univ, Fintype.card_fin]
    decide
  have h1 : boundarySimplex5.faces1.card = 15 := by
    unfold ClosedSimplicial4Manifold.faces1
    rw [boundarySimplex5_biUnion_eq_powersetCard 2 (by omega), Finset.card_powersetCard,
      Finset.card_univ, Fintype.card_fin]
    decide
  have h2 : boundarySimplex5.faces2.card = 20 := by
    unfold ClosedSimplicial4Manifold.faces2
    rw [boundarySimplex5_biUnion_eq_powersetCard 3 (by omega), Finset.card_powersetCard,
      Finset.card_univ, Fintype.card_fin]
    decide
  have h3 : boundarySimplex5.faces3.card = 15 := by
    unfold ClosedSimplicial4Manifold.faces3
    rw [boundarySimplex5_biUnion_eq_powersetCard 4 (by omega), Finset.card_powersetCard,
      Finset.card_univ, Fintype.card_fin]
    decide
  have h4 : boundarySimplex5.simplices.card = 6 := by
    change ((Finset.univ : Finset (Fin 6)).powersetCard 5).card = 6
    rw [Finset.card_powersetCard, Finset.card_univ, Fintype.card_fin]
    decide
  refine ⟨h0, h1, h2, h3, h4, by omega, ?_, ?_⟩
  · intro t ht
    have hcard : t.card = 3 := (boundarySimplex5.mem_faces2_iff.mp ht).1
    unfold ClosedSimplicial4Manifold.hingeOrder
    change (((Finset.univ : Finset (Fin 6)).powersetCard 5).filter (fun σ => t ⊆ σ)).card = 3
    rw [filter_powersetCard_five_fin6_card t, hcard]
  · intro σ₁ hσ₁ σ₂ hσ₂ hne
    refine ⟨hσ₁, hσ₂, hne, ?_⟩
    obtain ⟨i, rfl⟩ := (powersetCard_five_fin6_eq_erase σ₁).mp hσ₁
    obtain ⟨j, rfl⟩ := (powersetCard_five_fin6_eq_erase σ₂).mp hσ₂
    have hij : i ≠ j := fun h => hne (by rw [h])
    have hinter : Finset.univ.erase i ∩ Finset.univ.erase j = (Finset.univ.erase i).erase j := by
      ext x
      simp only [Finset.mem_inter, Finset.mem_erase, Finset.mem_univ, and_true]
      exact and_comm
    rw [hinter, Finset.card_erase_of_mem (Finset.mem_erase.mpr ⟨hij.symm, Finset.mem_univ j⟩),
      Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ, Fintype.card_fin]

/-! ### Exact 4D `f`-Vector, Dehn–Sommerville Algebra & ALL FIVE 4D Pachner Moves -/

/-- Integer `f`-vector `(N₀, N₁, N₂, N₃, N₄)` of a 4D simplicial complex. -/
structure FVector4 where
  N0 : ℤ
  N1 : ℤ
  N2 : ℤ
  N3 : ℤ
  N4 : ℤ
  deriving DecidableEq, Repr

/-- Extract the exact `FVector4` of any `ClosedSimplicial4Manifold V`. -/
def ClosedSimplicial4Manifold.fVector {V : Type*} [Fintype V] [DecidableEq V]
    (M : ClosedSimplicial4Manifold V) : FVector4 where
  N0 := M.faces0.card
  N1 := M.faces1.card
  N2 := M.faces2.card
  N3 := M.faces3.card
  N4 := M.simplices.card

/-- 4D Euler characteristic `χ = N₀ - N₁ + N₂ - N₃ + N₄`. -/
def euler4 (f : FVector4) : ℤ :=
  f.N0 - f.N1 + f.N2 - f.N3 + f.N4

/-- First 4D Dehn–Sommerville relation: `5 N₄ = 2 N₃`. -/
def ds1 (f : FVector4) : Prop :=
  5 * f.N4 = 2 * f.N3

/-- Second 4D Dehn–Sommerville relation: `2 N₁ - 3 N₂ + 4 N₃ - 5 N₄ = 0`. -/
def ds2 (f : FVector4) : Prop :=
  2 * f.N1 - 3 * f.N2 + 4 * f.N3 - 5 * f.N4 = 0

/-- Every `ClosedSimplicial4Manifold V` automatically satisfies `ds1 M.fVector`. -/
theorem ClosedSimplicial4Manifold.fVector_ds1 {V : Type*} [Fintype V] [DecidableEq V]
    (M : ClosedSimplicial4Manifold V) : ds1 M.fVector := by
  unfold ds1 ClosedSimplicial4Manifold.fVector
  dsimp only
  exact_mod_cast M.dehn_sommerville_5N4_eq_2N3

/-- **Exact 4D Dehn–Sommerville `N₂` Formula:**
for ANY `f : FVector4` satisfying `ds1 f` and `ds2 f`,
`f.N2 = 2 * f.N0 + 2 * f.N4 - 2 * euler4 f` (specializing on $S^4$, `euler4 f = 2`,
to `f.N2 = 2 * f.N0 + 2 * f.N4 - 4`). -/
theorem dehn_sommerville_N2_formula (f : FVector4) (h1 : ds1 f) (h2 : ds2 f) :
    f.N2 = 2 * f.N0 + 2 * f.N4 - 2 * euler4 f := by
  unfold ds1 at h1
  unfold ds2 at h2
  unfold euler4
  linarith

theorem dehn_sommerville_N2_S4 (f : FVector4) (h1 : ds1 f) (h2 : ds2 f) (hχ : euler4 f = 2) :
    f.N2 = 2 * f.N0 + 2 * f.N4 - 4 := by
  rw [dehn_sommerville_N2_formula f h1 h2, hχ]
  ring

/-- The five bistellar 4D Pachner moves: `(1,5)`, `(5,1)`, `(2,4)`, `(4,2)`, and `(3,3)`. -/
inductive Pachner4Move where
  | m15
  | m51
  | m24
  | m42
  | m33
  deriving DecidableEq, Repr

/-- Exact `Δf` transition vector for each of the five 4D Pachner moves. -/
def pachnerDelta : Pachner4Move → FVector4
  | .m15 => ⟨1, 5, 10, 10, 4⟩
  | .m51 => ⟨-1, -5, -10, -10, -4⟩
  | .m24 => ⟨0, 1, 4, 5, 2⟩
  | .m42 => ⟨0, -1, -4, -5, -2⟩
  | .m33 => ⟨0, 0, 0, 0, 0⟩

/-- Apply one 4D Pachner move to an `f`-vector. -/
def applyPachner (m : Pachner4Move) (f : FVector4) : FVector4 :=
  let d := pachnerDelta m
  ⟨f.N0 + d.N0, f.N1 + d.N1, f.N2 + d.N2, f.N3 + d.N3, f.N4 + d.N4⟩

/-- Apply an arbitrary finite sequence of 4D Pachner moves (left-to-right). -/
def applyPachnerSeq (ms : List Pachner4Move) (f : FVector4) : FVector4 :=
  ms.foldl (fun acc m => applyPachner m acc) f

/-- Exact inverse move involution (`m15 ↔ m51`, `m24 ↔ m42`, `m33 ↔ m33`). -/
def invPachner : Pachner4Move → Pachner4Move
  | .m15 => .m51
  | .m51 => .m15
  | .m24 => .m42
  | .m42 => .m24
  | .m33 => .m33

lemma applyPachner_preserves_euler4 (m : Pachner4Move) (f : FVector4) :
    euler4 (applyPachner m f) = euler4 f := by
  cases m <;> simp [applyPachner, pachnerDelta, euler4] <;> ring

lemma applyPachner_preserves_ds1 (m : Pachner4Move) (f : FVector4) :
    ds1 (applyPachner m f) ↔ ds1 f := by
  cases m <;> simp only [applyPachner, pachnerDelta, ds1] <;> constructor <;> intro h <;> linarith

lemma applyPachner_preserves_ds2 (m : Pachner4Move) (f : FVector4) :
    ds2 (applyPachner m f) ↔ ds2 f := by
  cases m <;> simp only [applyPachner, pachnerDelta, ds2] <;> constructor <;> intro h <;> linarith

lemma applyPachner_inv_left (m : Pachner4Move) (f : FVector4) :
    applyPachner (invPachner m) (applyPachner m f) = f := by
  cases m <;> cases f <;> simp [applyPachner, invPachner, pachnerDelta]

lemma applyPachner_inv_right (m : Pachner4Move) (f : FVector4) :
    applyPachner m (applyPachner (invPachner m) f) = f := by
  cases m <;> cases f <;> simp [applyPachner, invPachner, pachnerDelta]

/-- Arbitrary finite 4D Pachner move sequences preserve `euler4`, `ds1`, `ds2`, and the
Dehn–Sommerville `N₂` identity. -/
theorem applyPachnerSeq_preserves_invariants (ms : List Pachner4Move) (f : FVector4) :
    euler4 (applyPachnerSeq ms f) = euler4 f ∧
    (ds1 (applyPachnerSeq ms f) ↔ ds1 f) ∧
    (ds2 (applyPachnerSeq ms f) ↔ ds2 f) ∧
    (ds1 f → ds2 f →
      (applyPachnerSeq ms f).N2 =
        2 * (applyPachnerSeq ms f).N0 + 2 * (applyPachnerSeq ms f).N4 - 2 * euler4 f) := by
  induction ms generalizing f with
  | nil =>
      refine ⟨rfl, Iff.rfl, Iff.rfl, fun h1 h2 => dehn_sommerville_N2_formula f h1 h2⟩
  | cons m rest ih =>
      simp only [applyPachnerSeq, List.foldl_cons]
      obtain ⟨hχ, h1, h2, _⟩ := ih (applyPachner m f)
      have hχ' : euler4 (applyPachnerSeq rest (applyPachner m f)) = euler4 f := by
        rw [hχ, applyPachner_preserves_euler4]
      have h1' : ds1 (applyPachnerSeq rest (applyPachner m f)) ↔ ds1 f :=
        h1.trans (applyPachner_preserves_ds1 m f)
      have h2' : ds2 (applyPachnerSeq rest (applyPachner m f)) ↔ ds2 f :=
        h2.trans (applyPachner_preserves_ds2 m f)
      refine ⟨hχ', h1', h2', fun hf1 hf2 => ?_⟩
      have hN2 := dehn_sommerville_N2_formula (applyPachnerSeq rest (applyPachner m f))
        (h1'.mpr hf1) (h2'.mpr hf2)
      rw [hχ'] at hN2
      exact hN2

/-- **Part 1 Headline Theorem (Module 48, `.mathematics`):**
Exact 4D combinatorial pseudomanifold invariants (`dual_graph_five_regular`, `5 N₄ = 2 N₃`,
`∑ q_t = 10 N₄`), canonical $\partial \Delta^5 \cong S^4$ witness (`N₀=6, N₁=15, N₂=20, N₃=15, N₄=6`,
`χ=2`, `hingeOrder=3`, `K₆` dual graph, satisfying `ds1` & `ds2`), Dehn–Sommerville `N₂` identity,
and all five 4D Pachner moves + arbitrary sequences + inverse cancellation. -/
theorem four_dim_pseudomanifold_dehn_sommerville_and_pachner_invariants :
    (∀ {V : Type} [Fintype V] [DecidableEq V] (M : ClosedSimplicial4Manifold V),
      (∀ σ ∈ M.simplices, (M.dualNeighbors σ).card = 5) ∧
      5 * M.simplices.card = 2 * M.faces3.card ∧
      (∑ t ∈ M.faces2, M.hingeOrder t) = 10 * M.simplices.card ∧
      ds1 M.fVector) ∧
    (boundarySimplex5.fVector = ⟨6, 15, 20, 15, 6⟩ ∧
      euler4 boundarySimplex5.fVector = 2 ∧
      ds1 boundarySimplex5.fVector ∧
      ds2 boundarySimplex5.fVector ∧
      (∀ t ∈ boundarySimplex5.faces2, boundarySimplex5.hingeOrder t = 3) ∧
      (∀ σ₁ ∈ boundarySimplex5.simplices, ∀ σ₂ ∈ boundarySimplex5.simplices,
        σ₁ ≠ σ₂ → boundarySimplex5.dualAdj σ₁ σ₂)) ∧
    (∀ f : FVector4, ds1 f → ds2 f → f.N2 = 2 * f.N0 + 2 * f.N4 - 2 * euler4 f) ∧
    (∀ (ms : List Pachner4Move) (f : FVector4),
      euler4 (applyPachnerSeq ms f) = euler4 f ∧
      (ds1 (applyPachnerSeq ms f) ↔ ds1 f) ∧
      (ds2 (applyPachnerSeq ms f) ↔ ds2 f)) ∧
    (∀ (m : Pachner4Move) (f : FVector4),
      applyPachner (invPachner m) (applyPachner m f) = f ∧
      applyPachner m (applyPachner (invPachner m) f) = f) := by
  refine ⟨fun M => ⟨fun _ hσ => M.dual_graph_five_regular hσ, M.dehn_sommerville_5N4_eq_2N3,
      M.triangle_incidence_sum_eq_10N4, M.fVector_ds1⟩, ?_,
    fun f h1 h2 => dehn_sommerville_N2_formula f h1 h2,
    fun ms f => let h := applyPachnerSeq_preserves_invariants ms f; ⟨h.1, h.2.1, h.2.2.1⟩,
    fun m f => ⟨applyPachner_inv_left m f, applyPachner_inv_right m f⟩⟩
  obtain ⟨h0, h1, h2, h3, h4, _, hq, hk6⟩ := boundarySimplex5_invariants
  have hfv : boundarySimplex5.fVector = ⟨6, 15, 20, 15, 6⟩ := by
    unfold ClosedSimplicial4Manifold.fVector
    rw [h0, h1, h2, h3, h4]
    rfl
  refine ⟨hfv, ?_, ?_, ?_, hq, hk6⟩
  · rw [hfv]; decide
  · rw [hfv]; unfold ds1; decide
  · rw [hfv]; unfold ds2; decide

end Combinatorial4ManifoldsAndPachner

/-! ## Part 2 — Exact 4D Equilateral Simplex Dihedral Angle `θ₄ = arccos(1/4)`, Regge Curvature
Frustration & Flat-Manifold Ratio `N₂/N₄ = 5 arccos(1/4) / π` (`root := .mathematics`) -/

section Regge4DDihedralFrustration

noncomputable section

/-- Interior dihedral angle `θ₄ = arccos(1/4)` between any two distinct tetrahedral facets of a
regular Euclidean 4-simplex. -/
def theta4 : ℝ := Real.arccos (1 / 4 : ℝ)

/-- Exact 4D equilateral Regge deficit angle `ε(q) = 2π - q θ₄` around a triangle hinge of order `q`. -/
def reggeDeficit4 (q : ℕ) : ℝ := 2 * Real.pi - (q : ℝ) * theta4

/-- Elementary degree-3 lower and degree-5 upper Taylor bounds for `Real.sin` on `[0, ∞)`
proved from scratch via `monotoneOn_of_deriv_nonneg`. -/
private lemma sin_taylor_bounds_nonneg {x : ℝ} (hx : 0 ≤ x) :
    x - x ^ 3 / 6 ≤ Real.sin x ∧ Real.sin x ≤ x - x ^ 3 / 6 + x ^ 5 / 120 := by
  have h1 : ∀ t : ℝ, 0 ≤ t → Real.sin t ≤ t := by
    intro t ht
    have hmono : MonotoneOn (fun u => u - Real.sin u) (Set.Ici 0) := by
      refine monotoneOn_of_deriv_nonneg (convex_Ici 0) (by fun_prop)
        (by fun_prop) fun u _ => ?_
      have hd : HasDerivAt (fun z => z - Real.sin z) (1 - Real.cos u) u :=
        (hasDerivAt_id u).sub (Real.hasDerivAt_sin u)
      rw [hd.deriv]
      linarith [Real.cos_le_one u]
    have h := hmono Set.self_mem_Ici ht ht
    simp only [Real.sin_zero, sub_zero] at h
    linarith
  have h2 : ∀ t : ℝ, 0 ≤ t → 1 - t ^ 2 / 2 ≤ Real.cos t := by
    intro t ht
    have hmono : MonotoneOn (fun u => Real.cos u - (1 - u ^ 2 / 2)) (Set.Ici 0) := by
      refine monotoneOn_of_deriv_nonneg (convex_Ici 0) (by fun_prop)
        (by fun_prop) fun u hu => ?_
      rw [interior_Ici] at hu
      have hd : HasDerivAt (fun z => Real.cos z - (1 - z ^ 2 / 2)) (u - Real.sin u) u := by
        have hp : HasDerivAt (fun z : ℝ => 1 - z ^ 2 / 2) (-u) u := by
          convert (hasDerivAt_const u (1 : ℝ)).sub ((hasDerivAt_pow 2 u).div_const (2 : ℝ)) using 1
          ring
        convert (Real.hasDerivAt_cos u).sub hp using 1
        ring
      rw [hd.deriv]
      linarith [h1 u hu.le]
    have h := hmono Set.self_mem_Ici ht ht
    simp only [Real.cos_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_div,
      sub_zero, sub_self] at h
    linarith
  have h3 : ∀ t : ℝ, 0 ≤ t → t - t ^ 3 / 6 ≤ Real.sin t := by
    intro t ht
    have hmono : MonotoneOn (fun u => Real.sin u - (u - u ^ 3 / 6)) (Set.Ici 0) := by
      refine monotoneOn_of_deriv_nonneg (convex_Ici 0) (by fun_prop)
        (by fun_prop) fun u hu => ?_
      rw [interior_Ici] at hu
      have hd : HasDerivAt (fun z => Real.sin z - (z - z ^ 3 / 6))
          (Real.cos u - (1 - u ^ 2 / 2)) u := by
        have hp : HasDerivAt (fun z : ℝ => z - z ^ 3 / 6) (1 - u ^ 2 / 2) u := by
          convert (hasDerivAt_id u).sub ((hasDerivAt_pow 3 u).div_const (6 : ℝ)) using 1
          ring
        exact (Real.hasDerivAt_sin u).sub hp
      rw [hd.deriv]
      linarith [h2 u hu.le]
    have h := hmono Set.self_mem_Ici ht ht
    simp only [Real.sin_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_div,
      sub_self] at h
    linarith
  have h4 : ∀ t : ℝ, 0 ≤ t → Real.cos t ≤ 1 - t ^ 2 / 2 + t ^ 4 / 24 := by
    intro t ht
    have hmono : MonotoneOn (fun u => (1 - u ^ 2 / 2 + u ^ 4 / 24) - Real.cos u) (Set.Ici 0) := by
      refine monotoneOn_of_deriv_nonneg (convex_Ici 0) (by fun_prop)
        (by fun_prop) fun u hu => ?_
      rw [interior_Ici] at hu
      have hd : HasDerivAt (fun z => (1 - z ^ 2 / 2 + z ^ 4 / 24) - Real.cos z)
          (Real.sin u - (u - u ^ 3 / 6)) u := by
        have hp : HasDerivAt (fun z : ℝ => 1 - z ^ 2 / 2 + z ^ 4 / 24)
            (-u + u ^ 3 / 6) u := by
          convert ((hasDerivAt_const u (1 : ℝ)).sub ((hasDerivAt_pow 2 u).div_const (2 : ℝ))).add
            ((hasDerivAt_pow 4 u).div_const (24 : ℝ)) using 1
          ring
        convert hp.sub (Real.hasDerivAt_cos u) using 1
        ring
      rw [hd.deriv]
      linarith [h3 u hu.le]
    have h := hmono Set.self_mem_Ici ht ht
    simp only [Real.cos_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_div,
      sub_zero, add_zero, sub_self] at h
    linarith
  have h5 : ∀ t : ℝ, 0 ≤ t → Real.sin t ≤ t - t ^ 3 / 6 + t ^ 5 / 120 := by
    intro t ht
    have hmono : MonotoneOn (fun u => (u - u ^ 3 / 6 + u ^ 5 / 120) - Real.sin u) (Set.Ici 0) := by
      refine monotoneOn_of_deriv_nonneg (convex_Ici 0) (by fun_prop)
        (by fun_prop) fun u hu => ?_
      rw [interior_Ici] at hu
      have hd : HasDerivAt (fun z => (z - z ^ 3 / 6 + z ^ 5 / 120) - Real.sin z)
          ((1 - u ^ 2 / 2 + u ^ 4 / 24) - Real.cos u) u := by
        have hp : HasDerivAt (fun z : ℝ => z - z ^ 3 / 6 + z ^ 5 / 120)
            (1 - u ^ 2 / 2 + u ^ 4 / 24) u := by
          convert ((hasDerivAt_id u).sub ((hasDerivAt_pow 3 u).div_const (6 : ℝ))).add
            ((hasDerivAt_pow 5 u).div_const (120 : ℝ)) using 1
          ring
        exact hp.sub (Real.hasDerivAt_sin u)
      rw [hd.deriv]
      linarith [h4 u hu.le]
    have h := hmono Set.self_mem_Ici ht ht
    simp only [Real.sin_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_div,
      add_zero, sub_self] at h
    linarith
  exact ⟨h3 x hx, h5 x hx⟩

/-- **First-Principles 4D Regular Simplex Dihedral Angle Identity:**
directly from `Mod47.simplexUnit4` (`u_a · u_a = 1`, `u_a · u_b = -1/4` for `a ≠ b`),
the interior dihedral angle between any two distinct tetrahedral facets is `theta4 = arccos(1/4) ∈ (0, π/2)`. -/
theorem theta4_from_simplexUnit4 :
    0 < theta4 ∧
    theta4 < Real.pi / 2 ∧
    Real.cos theta4 = 1 / 4 ∧
    (∀ a b : Fin 5, a ≠ b →
      Real.cos (Real.pi - theta4) = dot4 (simplexUnit4 a) (simplexUnit4 b) ∧
      Real.arccos (-dot4 (simplexUnit4 a) (simplexUnit4 b)) = theta4) := by
  have hcos : Real.cos theta4 = 1 / 4 :=
    Real.cos_arccos (by norm_num) (by norm_num)
  have hpos : 0 < theta4 := by
    unfold theta4
    rw [← Real.arccos_one]
    exact Real.arccos_lt_arccos (by norm_num) (by norm_num) (by norm_num)
  have hlt : theta4 < Real.pi / 2 := by
    unfold theta4
    rw [← Real.arccos_zero]
    exact Real.arccos_lt_arccos (by norm_num) (by norm_num) (by norm_num)
  refine ⟨hpos, hlt, hcos, fun a b hab => ?_⟩
  have hdot : dot4 (simplexUnit4 a) (simplexUnit4 b) = -(1 / 4 : ℝ) := by
    rw [simplexUnit4_geometry.2.1 a b, if_neg hab]
  refine ⟨?_, ?_⟩
  · rw [Real.cos_pi_sub, hcos, hdot]
  · rw [hdot, neg_neg]; rfl

/-- **Kernel-Certified Tight Numerical Enclosure on `θ₄ = arccos(1/4)`:**
`1.31804 < theta4 < 1.31815` (hence `1.318 < theta4 < 1.319`),
`4 * theta4 < 2 * Real.pi < 5 * theta4`, and `2.097 < 5 * theta4 / Real.pi < 2.099`. -/
theorem theta4_numerical_enclosure :
    (1.31804 : ℝ) < theta4 ∧
    theta4 < (1.31815 : ℝ) ∧
    (1.318 : ℝ) < theta4 ∧
    theta4 < (1.319 : ℝ) ∧
    4 * theta4 < 2 * Real.pi ∧
    2 * Real.pi < 5 * theta4 ∧
    (2.097 : ℝ) < 5 * theta4 / Real.pi ∧
    5 * theta4 / Real.pi < (2.099 : ℝ) := by
  have hpi_lo : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
  have hpi_hi : Real.pi < (3.141593 : ℝ) := Real.pi_lt_d6
  have hsin_lo : Real.sin (0.25265 : ℝ) < 1 / 4 := by
    have hb := (sin_taylor_bounds_nonneg (x := (0.25265 : ℝ)) (by norm_num)).2
    linarith [show (0.25265 : ℝ) - (0.25265 : ℝ) ^ 3 / 6 + (0.25265 : ℝ) ^ 5 / 120 < 1 / 4 by norm_num]
  have hsin_hi : (1 / 4 : ℝ) < Real.sin (0.25275 : ℝ) := by
    have hb := (sin_taylor_bounds_nonneg (x := (0.25275 : ℝ)) (by norm_num)).1
    linarith [show (1 / 4 : ℝ) < (0.25275 : ℝ) - (0.25275 : ℝ) ^ 3 / 6 by norm_num]
  have harcsin_gt : (0.25265 : ℝ) < Real.arcsin (1 / 4 : ℝ) := by
    have hlt : Real.arcsin (Real.sin (0.25265 : ℝ)) < Real.arcsin (1 / 4 : ℝ) :=
      Real.arcsin_lt_arcsin (Real.neg_one_le_sin _) hsin_lo (by norm_num)
    rwa [Real.arcsin_sin (by linarith) (by linarith)] at hlt
  have harcsin_lt : Real.arcsin (1 / 4 : ℝ) < (0.25275 : ℝ) := by
    have hlt : Real.arcsin (1 / 4 : ℝ) < Real.arcsin (Real.sin (0.25275 : ℝ)) :=
      Real.arcsin_lt_arcsin (by norm_num) hsin_hi (Real.sin_le_one _)
    rwa [Real.arcsin_sin (by linarith) (by linarith)] at hlt
  have htheta_eq : theta4 = Real.pi / 2 - Real.arcsin (1 / 4 : ℝ) :=
    Real.arccos_eq_pi_div_two_sub_arcsin (1 / 4 : ℝ)
  have hth_lo : (1.31804 : ℝ) < theta4 := by linarith
  have hth_hi : theta4 < (1.31815 : ℝ) := by linarith
  have h4lt : 4 * theta4 < 2 * Real.pi := by linarith
  have h5gt : 2 * Real.pi < 5 * theta4 := by linarith
  have hrat_lo : (2.097 : ℝ) < 5 * theta4 / Real.pi := by
    rw [lt_div_iff₀ Real.pi_pos]
    nlinarith
  have hrat_hi : 5 * theta4 / Real.pi < (2.099 : ℝ) := by
    rw [div_lt_iff₀ Real.pi_pos]
    nlinarith
  exact ⟨hth_lo, hth_hi, by linarith, by linarith, h4lt, h5gt, hrat_lo, hrat_hi⟩

/-- **Exact 4D Equilateral Regge Curvature Sign Split (Positive Curvature for `q ≤ 4`):** -/
theorem reggeDeficit4_pos_of_le_four {q : ℕ} (hq : q ≤ 4) : 0 < reggeDeficit4 q := by
  unfold reggeDeficit4
  have hqR : (q : ℝ) ≤ 4 := by exact_mod_cast hq
  have hpos : 0 < theta4 := theta4_from_simplexUnit4.1
  have h4lt : 4 * theta4 < 2 * Real.pi := theta4_numerical_enclosure.2.2.2.2.1
  nlinarith

/-- **Exact 4D Equilateral Regge Curvature Sign Split (Negative Curvature for `5 ≤ q`):** -/
theorem reggeDeficit4_neg_of_ge_five {q : ℕ} (hq : 5 ≤ q) : reggeDeficit4 q < 0 := by
  unfold reggeDeficit4
  have hqR : (5 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hpos : 0 < theta4 := theta4_from_simplexUnit4.1
  have h5gt : 2 * Real.pi < 5 * theta4 := theta4_numerical_enclosure.2.2.2.2.2.1
  nlinarith

/-- **Exact 4D Equilateral Regge Curvature Frustration:**
NO integer hinge order `q : ℕ` yields zero Regge deficit (`reggeDeficit4 q ≠ 0` for ALL `q : ℕ`). -/
theorem no_integer_flat_equilateral_hinge4 (q : ℕ) : reggeDeficit4 q ≠ 0 := by
  by_cases hq : q ≤ 4
  · exact (reggeDeficit4_pos_of_le_four hq).ne'
  · exact (reggeDeficit4_neg_of_ge_five (by omega)).ne

/-- **Exact Linear EDT Regge Action Identity on ANY Closed 4D Combinatorial Pseudomanifold:**
`∑ t ∈ M.faces2, reggeDeficit4 (M.hingeOrder t) = 2 π N₂ - 10 θ₄ N₄`. -/
theorem total_regge_action_eq_linear_edt {V : Type*} [Fintype V] [DecidableEq V]
    (M : ClosedSimplicial4Manifold V) :
    (∑ t ∈ M.faces2, reggeDeficit4 (M.hingeOrder t)) =
      2 * Real.pi * (M.faces2.card : ℝ) - 10 * theta4 * (M.simplices.card : ℝ) := by
  unfold reggeDeficit4
  rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, ← Finset.sum_mul]
  have hsum : (∑ t ∈ M.faces2, (M.hingeOrder t : ℝ)) = 10 * (M.simplices.card : ℝ) := by
    exact_mod_cast M.triangle_incidence_sum_eq_10N4
  rw [hsum]
  ring

/-- **Exact Flat-Manifold Average-Deficit Zero Biconditional:**
on ANY nonempty `ClosedSimplicial4Manifold V`, the average Regge deficit vanishes iff
`N₂ / N₄ = 5 θ₄ / π` (`∈ (2.097, 2.099)`). -/
theorem avg_regge_deficit_zero_iff {V : Type*} [Fintype V] [DecidableEq V]
    (M : ClosedSimplicial4Manifold V)
    (h2 : 0 < M.faces2.card) (h4 : 0 < M.simplices.card) :
    (∑ t ∈ M.faces2, reggeDeficit4 (M.hingeOrder t)) / (M.faces2.card : ℝ) = 0 ↔
      (M.faces2.card : ℝ) / (M.simplices.card : ℝ) = 5 * theta4 / Real.pi := by
  rw [total_regge_action_eq_linear_edt M]
  have h2R : (M.faces2.card : ℝ) ≠ 0 := by exact_mod_cast h2.ne'
  have h4R : (M.simplices.card : ℝ) ≠ 0 := by exact_mod_cast h4.ne'
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  rw [div_eq_zero_iff]
  simp only [h2R, or_false]
  constructor
  · intro h
    rw [div_eq_div_iff h4R hpi]
    linarith
  · intro h
    rw [div_eq_div_iff h4R hpi] at h
    linarith

/-- **Part 2 Headline Theorem (Module 48, `.mathematics`):**
First-principles 4D regular simplex dihedral angle `theta4 = arccos(1/4)` from `Mod47.simplexUnit4`,
tight numerical enclosure (`1.318 < θ₄ < 1.319`, `4 θ₄ < 2π < 5 θ₄`), exact integer Regge frustration
(`∀ q, reggeDeficit4 q ≠ 0` with `q ≤ 4` positive vs `5 ≤ q` negative), exact linear EDT total
Regge action & zero-average-deficit ratio `N₂/N₄ = 5 θ₄ / π ∈ (2.097, 2.099)`, and concrete
strictly positive total curvature witness `40 π - 60 θ₄ > 0` on `boundarySimplex5` ($S^4$). -/
theorem four_dim_regge_dihedral_frustration_and_flat_ratio :
    (0 < theta4 ∧ theta4 < Real.pi / 2 ∧ Real.cos theta4 = 1 / 4 ∧
      (∀ a b : Fin 5, a ≠ b →
        Real.cos (Real.pi - theta4) = dot4 (simplexUnit4 a) (simplexUnit4 b))) ∧
    ((1.318 : ℝ) < theta4 ∧ theta4 < (1.319 : ℝ) ∧
      4 * theta4 < 2 * Real.pi ∧ 2 * Real.pi < 5 * theta4) ∧
    ((∀ q : ℕ, reggeDeficit4 q ≠ 0) ∧
      (∀ q : ℕ, q ≤ 4 → 0 < reggeDeficit4 q) ∧
      (∀ q : ℕ, 5 ≤ q → reggeDeficit4 q < 0)) ∧
    (∀ {V : Type} [Fintype V] [DecidableEq V] (M : ClosedSimplicial4Manifold V),
      (∑ t ∈ M.faces2, reggeDeficit4 (M.hingeOrder t)) =
        2 * Real.pi * (M.faces2.card : ℝ) - 10 * theta4 * (M.simplices.card : ℝ) ∧
      (0 < M.faces2.card → 0 < M.simplices.card →
        ((∑ t ∈ M.faces2, reggeDeficit4 (M.hingeOrder t)) / (M.faces2.card : ℝ) = 0 ↔
          (M.faces2.card : ℝ) / (M.simplices.card : ℝ) = 5 * theta4 / Real.pi))) ∧
    ((2.097 : ℝ) < 5 * theta4 / Real.pi ∧ 5 * theta4 / Real.pi < (2.099 : ℝ)) ∧
    ((∑ t ∈ boundarySimplex5.faces2, reggeDeficit4 (boundarySimplex5.hingeOrder t)) =
        40 * Real.pi - 60 * theta4 ∧
      0 < ∑ t ∈ boundarySimplex5.faces2, reggeDeficit4 (boundarySimplex5.hingeOrder t)) := by
  obtain ⟨hpos, hlt, hcos, hpair⟩ := theta4_from_simplexUnit4
  obtain ⟨_, _, h1318, h1319, h4lt, h5gt, hrat_lo, hrat_hi⟩ := theta4_numerical_enclosure
  have hs4_eq :
      (∑ t ∈ boundarySimplex5.faces2, reggeDeficit4 (boundarySimplex5.hingeOrder t)) =
        40 * Real.pi - 60 * theta4 := by
    rw [total_regge_action_eq_linear_edt boundarySimplex5,
      boundarySimplex5_invariants.2.2.1, boundarySimplex5_invariants.2.2.2.2.1]
    push_cast
    ring
  have hs4_pos : 0 < 40 * Real.pi - 60 * theta4 := by
    have hpi : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
    linarith
  refine ⟨⟨hpos, hlt, hcos, fun a b hab => (hpair a b hab).1⟩,
    ⟨h1318, h1319, h4lt, h5gt⟩,
    ⟨no_integer_flat_equilateral_hinge4, fun _ hq => reggeDeficit4_pos_of_le_four hq,
      fun _ hq => reggeDeficit4_neg_of_ge_five hq⟩,
    fun M => ⟨total_regge_action_eq_linear_edt M, fun h2 h4 => avg_regge_deficit_zero_iff M h2 h4⟩,
    ⟨hrat_lo, hrat_hi⟩,
    ⟨hs4_eq, hs4_eq ▸ hs4_pos⟩⟩

end

end Regge4DDihedralFrustration

/-! ## Part 3 — Exact `Coherence Capital` & `Spine.clr` Hub-vs-Polymer Anti-Collapse Theorems
(`root := .rooted` to `Capital.lean`, `Spine.lean`, `Bessel.lean`, `Mod47`) -/

section CoherenceCapitalAntiCollapse

noncomputable section

/-- Vertex-degree participation ratio `PR_vert(d) = (∑ dᵢ)² / (N ∑ dᵢ²)`. -/
def prVert {N : ℕ} (d : Fin N → ℝ) : ℝ :=
  (∑ i : Fin N, d i) ^ 2 / ((N : ℝ) * ∑ i : Fin N, (d i) ^ 2)

private lemma sum_sq_pos_of_sum_pos {N : ℕ} {d : Fin N → ℝ}
    (hd : ∀ i, 0 ≤ d i) (hsum : 0 < ∑ i : Fin N, d i) :
    0 < ∑ i : Fin N, (d i) ^ 2 := by
  have hex : ∃ i : Fin N, 0 < d i := by
    by_contra hno
    push Not at hno
    have hzero : (∑ i : Fin N, d i) = 0 :=
      Finset.sum_eq_zero fun i _ => le_antisymm (hno i) (hd i)
    linarith
  obtain ⟨i₀, hi₀⟩ := hex
  exact lt_of_lt_of_le (sq_pos_of_pos hi₀)
    (Finset.single_le_sum (fun i _ => sq_nonneg (d i)) (Finset.mem_univ i₀))

private lemma double_sum_sq_diff {N : ℕ} (d : Fin N → ℝ) :
    (∑ i : Fin N, ∑ j : Fin N, (d i - d j) ^ 2) =
      2 * ((N : ℝ) * (∑ i : Fin N, (d i) ^ 2) - (∑ i : Fin N, d i) ^ 2) := by
  have hexp : ∀ i : Fin N,
      (∑ j : Fin N, (d i - d j) ^ 2) =
        (N : ℝ) * (d i) ^ 2 - 2 * d i * (∑ j : Fin N, d j) + ∑ j : Fin N, (d j) ^ 2 := by
    intro i
    have h1 : (∑ j : Fin N, (d i - d j) ^ 2) =
        ∑ j : Fin N, ((d i) ^ 2 - 2 * d i * d j + (d j) ^ 2) :=
      Finset.sum_congr rfl fun j _ => by ring
    rw [h1, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul, ← Finset.mul_sum]
  simp_rw [hexp]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have h2 : (∑ i : Fin N, 2 * d i) = 2 * ∑ i : Fin N, d i := by
    rw [← Finset.mul_sum]
  rw [h2]
  ring

/-- **Exact Participation-Ratio Bounds (`1/N ≤ PR_vert(d) ≤ 1`):** -/
theorem prVert_bounds {N : ℕ} (hN : 0 < N) {d : Fin N → ℝ}
    (hd : ∀ i, 0 ≤ d i) (hsum : 0 < ∑ i : Fin N, d i) :
    1 / (N : ℝ) ≤ prVert d ∧ prVert d ≤ 1 := by
  have hNR : (0 : ℝ) < N := by exact_mod_cast hN
  have hsq_pos : 0 < ∑ i : Fin N, (d i) ^ 2 := sum_sq_pos_of_sum_pos hd hsum
  have hden_pos : 0 < (N : ℝ) * ∑ i : Fin N, (d i) ^ 2 := mul_pos hNR hsq_pos
  unfold prVert
  refine ⟨?_, ?_⟩
  · rw [div_le_div_iff₀ hNR hden_pos]
    have hle : (∑ i : Fin N, (d i) ^ 2) ≤ (∑ i : Fin N, d i) ^ 2 := by
      have hterm : ∀ i : Fin N, (d i) ^ 2 ≤ d i * ∑ j : Fin N, d j := fun i => by
        rw [sq]
        exact mul_le_mul_of_nonneg_left
          (Finset.single_le_sum (fun j _ => hd j) (Finset.mem_univ i)) (hd i)
      calc (∑ i : Fin N, (d i) ^ 2)
          ≤ ∑ i : Fin N, (d i * ∑ j : Fin N, d j) := Finset.sum_le_sum fun i _ => hterm i
        _ = (∑ i : Fin N, d i) ^ 2 := by rw [← Finset.sum_mul, sq]
    nlinarith
  · rw [div_le_one hden_pos]
    have hnn : 0 ≤ ∑ i : Fin N, ∑ j : Fin N, (d i - d j) ^ 2 :=
      Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _
    rw [double_sum_sq_diff d] at hnn
    linarith

/-- **Exact Hub-Free Uniformity Characterization (`PR_vert(d) = 1 ↔ ∀ i j, d i = d j`):** -/
theorem prVert_eq_one_iff_uniform {N : ℕ} (hN : 0 < N) {d : Fin N → ℝ}
    (hd : ∀ i, 0 ≤ d i) (hsum : 0 < ∑ i : Fin N, d i) :
    prVert d = 1 ↔ ∀ i j : Fin N, d i = d j := by
  have hNR : (0 : ℝ) < N := by exact_mod_cast hN
  have hsq_pos : 0 < ∑ i : Fin N, (d i) ^ 2 := sum_sq_pos_of_sum_pos hd hsum
  have hden_pos : 0 < (N : ℝ) * ∑ i : Fin N, (d i) ^ 2 := mul_pos hNR hsq_pos
  unfold prVert
  rw [div_eq_one_iff_eq hden_pos.ne']
  constructor
  · intro heq i j
    have hzero : (∑ a : Fin N, ∑ b : Fin N, (d a - d b) ^ 2) = 0 := by
      rw [double_sum_sq_diff d, heq, sub_self, mul_zero]
    have hi : (∑ b : Fin N, (d i - d b) ^ 2) = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg fun a _ =>
        Finset.sum_nonneg fun b _ => sq_nonneg _).mp hzero i (Finset.mem_univ i)
    have hij : (d i - d j) ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg fun b _ => sq_nonneg _).mp hi j (Finset.mem_univ j)
    linarith [sq_eq_zero_iff.mp hij]
  · intro hunif
    have hzero : (∑ a : Fin N, ∑ b : Fin N, (d a - d b) ^ 2) = 0 :=
      Finset.sum_eq_zero fun a _ => Finset.sum_eq_zero fun b _ => by rw [hunif a b, sub_self, zero_pow two_ne_zero]
    rw [double_sum_sq_diff d] at hzero
    linarith

/-- **Singular-Hub Collapse Upper Bound & Logarithmic Coherence-Capital Penalty:**
if a singular vertex `i₀` carries fraction `f = d i₀ / ∑ d > 0`, then
`prVert d ≤ 1 / (N f²)`, and for ANY `I_phi ∈ (0, 1]`,
`Real.log (N f²) ≤ -Real.log (I_phi * prVert d)`. -/
theorem prVert_singular_hub_upper_bound {N : ℕ} (hN : 0 < N) {d : Fin N → ℝ}
    (hd : ∀ i, 0 ≤ d i) (hsum : 0 < ∑ i : Fin N, d i)
    (i₀ : Fin N) (hf : 0 < d i₀ / ∑ i : Fin N, d i) :
    let f := d i₀ / ∑ i : Fin N, d i
    prVert d ≤ 1 / ((N : ℝ) * f ^ 2) ∧
    (∀ I_phi : ℝ, 0 < I_phi → I_phi ≤ 1 →
      Real.log ((N : ℝ) * f ^ 2) ≤ -Real.log (I_phi * prVert d)) := by
  dsimp only
  set f := d i₀ / ∑ i : Fin N, d i
  have hNR : (0 : ℝ) < N := by exact_mod_cast hN
  have hsq_pos : 0 < ∑ i : Fin N, (d i) ^ 2 := sum_sq_pos_of_sum_pos hd hsum
  have hden_pos : 0 < (N : ℝ) * ∑ i : Fin N, (d i) ^ 2 := mul_pos hNR hsq_pos
  have hNf2_pos : 0 < (N : ℝ) * f ^ 2 := mul_pos hNR (sq_pos_of_pos hf)
  have hdi0 : d i₀ = f * ∑ i : Fin N, d i := by
    simp only [f]
    field_simp [hsum.ne']
  have hsingle : (d i₀) ^ 2 ≤ ∑ i : Fin N, (d i) ^ 2 :=
    Finset.single_le_sum (fun i _ => sq_nonneg (d i)) (Finset.mem_univ i₀)
  have hpr_le : prVert d ≤ 1 / ((N : ℝ) * f ^ 2) := by
    unfold prVert
    rw [div_le_div_iff₀ hden_pos hNf2_pos]
    have hmul : f ^ 2 * (∑ i : Fin N, d i) ^ 2 ≤ ∑ i : Fin N, (d i) ^ 2 := by
      have hsq : (d i₀) ^ 2 = f ^ 2 * (∑ i : Fin N, d i) ^ 2 := by rw [hdi0, mul_pow]
      linarith
    nlinarith
  refine ⟨hpr_le, fun I_phi hIpos hIle => ?_⟩
  have hpr_pos : 0 < prVert d :=
    lt_of_lt_of_le (by positivity : (0 : ℝ) < 1 / (N : ℝ)) (prVert_bounds hN hd hsum).1
  have hprod_pos : 0 < I_phi * prVert d := mul_pos hIpos hpr_pos
  have hprod_le : I_phi * prVert d ≤ ((N : ℝ) * f ^ 2)⁻¹ := by
    calc I_phi * prVert d
        ≤ 1 * prVert d := mul_le_mul_of_nonneg_right hIle hpr_pos.le
      _ = prVert d := one_mul _
      _ ≤ 1 / ((N : ℝ) * f ^ 2) := hpr_le
      _ = ((N : ℝ) * f ^ 2)⁻¹ := one_div _
  have hlog := Real.log_le_log hprod_pos hprod_le
  rw [Real.log_inv] at hlog
  linarith

/-- Explicit uniform degree sequence `d ≡ 1` on `Fin N` (`prVert = 1`). -/
def uniformDeg (N : ℕ) : Fin N → ℝ := fun _ => 1

/-- Explicit singular-hub degree sequence on `Fin N` (`2 ≤ N`, vertex `0` carries fraction `f`,
remaining `N - 1` vertices share `1 - f`). -/
def hubDeg (N : ℕ) (f : ℝ) : Fin N → ℝ :=
  fun i => if i.1 = 0 then f else (1 - f) / ((N : ℝ) - 1)

theorem prVert_concrete_witnesses {N : ℕ} (hN : 2 ≤ N) {f : ℝ} (hf0 : 0 < f) (hf1 : f < 1) :
    prVert (uniformDeg N) = 1 ∧
    (∀ i : Fin N, 0 ≤ hubDeg N f i) ∧
    (∑ i : Fin N, hubDeg N f i) = 1 ∧
    hubDeg N f ⟨0, by omega⟩ / (∑ i : Fin N, hubDeg N f i) = f ∧
    prVert (hubDeg N f) ≤ 1 / ((N : ℝ) * f ^ 2) := by
  have hNpos : 0 < N := by omega
  have hNm1_pos : (0 : ℝ) < (N : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    linarith
  have hunif : prVert (uniformDeg N) = 1 :=
    (prVert_eq_one_iff_uniform hNpos (fun _ => by simp [uniformDeg])
      (by simp [uniformDeg]; exact_mod_cast hNpos)).mpr (fun _ _ => rfl)
  have hnn : ∀ i : Fin N, 0 ≤ hubDeg N f i := fun i => by
    unfold hubDeg
    split_ifs
    · exact hf0.le
    · exact div_nonneg (by linarith) hNm1_pos.le
  have hsum : (∑ i : Fin N, hubDeg N f i) = 1 := by
    let i0 : Fin N := ⟨0, hNpos⟩
    have hsplit := Finset.add_sum_erase Finset.univ (hubDeg N f) (Finset.mem_univ i0)
    have hrest : ∀ i ∈ Finset.univ.erase i0, hubDeg N f i = (1 - f) / ((N : ℝ) - 1) := by
      intro i hi
      have hne : i ≠ i0 := (Finset.mem_erase.mp hi).1
      have hval : i.1 ≠ 0 := fun h => hne (Fin.ext h)
      simp [hubDeg, hval]
    rw [Finset.sum_congr rfl hrest, Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ i0),
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hsplit
    have hcast : ((N - 1 : ℕ) : ℝ) = (N : ℝ) - 1 := by
      rw [Nat.cast_sub (by omega : 1 ≤ N), Nat.cast_one]
    rw [hcast] at hsplit
    have h0 : hubDeg N f i0 = f := by simp [hubDeg, i0]
    rw [h0] at hsplit
    rw [← hsplit]
    field_simp [hNm1_pos.ne']
    ring
  have hfrac : hubDeg N f ⟨0, by omega⟩ / (∑ i : Fin N, hubDeg N f i) = f := by
    rw [hsum, div_one]; simp [hubDeg]
  have hbound := (prVert_singular_hub_upper_bound hNpos hnn (by linarith) ⟨0, by omega⟩
    (by rw [hfrac]; exact hf0)).1
  rw [hfrac] at hbound
  exact ⟨hunif, hnn, hsum, hfrac, hbound⟩

/-! ### Exact `Spine.clr` + `Capital.capital` Subcritical vs. Supercritical Hinge Window -/

/-- **Strict Sublinear Bound on the von Mises Order Parameter (`R₀(K) < K / 2` for ALL `K > 0`):**
proved cleanly from `d/dK (K²/2 - F_Bessel K) = K R₀(K)² > 0` for all `K > 0`. -/
theorem R0_lt_half {K : ℝ} (hK : 0 < K) : Foundation.Bessel.R0 K < K / 2 := by
  let g : ℝ → ℝ := fun x => x ^ 2 / 2 - F_Bessel x
  have hg_cont : Continuous g := by
    have heq : g = fun x => x ^ 2 / 2 - x * Foundation.Bessel.R0 x := by
      funext x; simp [g, F_Bessel_eq]
    rw [heq]
    exact (by fun_prop : Continuous fun x : ℝ => x ^ 2 / 2).sub
      (continuous_id.mul Foundation.Bessel.continuous_R0)
  have hg_deriv : ∀ x : ℝ, HasDerivAt g (x * Foundation.Bessel.R0 x ^ 2) x := by
    intro x
    have h1 : HasDerivAt (fun z : ℝ => z ^ 2 / 2) x x := by
      convert (hasDerivAt_pow 2 x).div_const (2 : ℝ) using 1
      ring
    have h2 : HasDerivAt F_Bessel (x * (1 - Foundation.Bessel.R0 x ^ 2)) x := by
      unfold F_Bessel
      simpa using
        (Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy_hasDerivAt x).fun_neg
    convert h1.sub h2 using 1
    ring
  have hmono : StrictMonoOn g (Set.Ici (0 : ℝ)) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) hg_cont.continuousOn fun x hx => ?_
    rw [interior_Ici] at hx
    rw [(hg_deriv x).deriv]
    have hR0pos : 0 < Foundation.Bessel.R0 x :=
      div_pos (Foundation.Bessel.I1_pos x hx) (Foundation.Bessel.I0_pos x)
    exact mul_pos hx (sq_pos_of_pos hR0pos)
  have hg0 : g 0 = 0 := by simp [g, F_Bessel_eq]
  have hlt : 0 < g K := by
    rw [← hg0]
    exact hmono Set.self_mem_Ici hK.le hK
  simp only [g, F_Bessel_eq] at hlt
  have hmul : K * Foundation.Bessel.R0 K < K * (K / 2) := by linarith
  exact lt_of_mul_lt_mul_left hmul hK.le

/-- **Subcritical `Spine.clr` Melted-State Uniqueness (`r_eff ≤ 4`):**
for ANY `η > 0` and effective hinge gain `0 < r_eff ≤ 4`, `Spine.clr η (1 / r_eff) 0 K < 0`
for EVERY `K > 0`; hence `K = 0` is the UNIQUE non-negative equilibrium, with zero single-bond
Coherence Capital `Foundation.Rung0.capital (R0 0) 0 = 0`. -/
theorem clr_subcritical_melted_unique {η r_eff : ℝ} (hη : 0 < η)
    (hr_pos : 0 < r_eff) (hr_le : r_eff ≤ 4) :
    (∀ K : ℝ, 0 < K → clr η (1 / r_eff) 0 K < 0) ∧
    (∀ K : ℝ, 0 ≤ K → (clr η (1 / r_eff) 0 K = 0 ↔ K = 0)) ∧
    capital (Foundation.Bessel.R0 0) 0 = 0 := by
  have hneg : ∀ K : ℝ, 0 < K → clr η (1 / r_eff) 0 K < 0 := by
    intro K hK
    unfold clr
    rw [Real.cos_zero, mul_one]
    have hR0 := R0_lt_half hK
    have hdiv : K / 2 ≤ 2 * (1 / r_eff) * K := by
      have h1 : (1 / 2 : ℝ) ≤ 2 / r_eff := by
        rw [div_le_div_iff₀ (by norm_num : (0 : ℝ) < 2) hr_pos]
        linarith
      have h2 : K * (1 / 2) ≤ K * (2 / r_eff) := mul_le_mul_of_nonneg_left h1 hK.le
      linarith [show 2 * (1 / r_eff) * K = K * (2 / r_eff) by ring]
    exact mul_neg_of_pos_of_neg hη (by linarith)
  refine ⟨hneg, fun K hK => ?_, by unfold capital; ring⟩
  constructor
  · intro h0
    rcases lt_or_eq_of_le hK with hpos | rfl
    · exact absurd h0 (hneg K hpos).ne
    · rfl
  · rintro rfl
    unfold clr
    rw [clr_supercritical_ordered_equilibrium_exists.1]
    ring

/-- **Supercritical `Spine.clr` Positive Coherence Capital (`r_eff > 4`):**
for ANY `η > 0` and near-flat hinge gain `r_eff > 4`, there exists an ordered equilibrium
`K* ∈ (0, r_eff / 2)` solving `Spine.clr η (1 / r_eff) 0 K* = 0` with strictly positive
order parameter `0 < R₀(K*) < 1` AND strictly positive single-bond Coherence Capital
`0 < Foundation.Rung0.capital (R0 K*) K*`. -/
theorem clr_supercritical_positive_capital {η r_eff : ℝ} (hη : 0 < η) (hr : 4 < r_eff) :
    ∃ K_star : ℝ,
      0 < K_star ∧ K_star < r_eff / 2 ∧
      clr η (1 / r_eff) 0 K_star = 0 ∧
      0 < Foundation.Bessel.R0 K_star ∧ Foundation.Bessel.R0 K_star < 1 ∧
      capital (Foundation.Bessel.R0 K_star) K_star = 2 * K_star ^ 2 / r_eff ∧
      0 < capital (Foundation.Bessel.R0 K_star) K_star := by
  obtain ⟨K_star, hpos, hlt, hclr, _, hF_eq, hF_pos, _, hR0_pos, hR0_lt⟩ :=
    clr_supercritical_ordered_equilibrium_exists.2.2.2 r_eff η hr hη
  refine ⟨K_star, hpos, hlt, hclr, hR0_pos, hR0_lt, ?_, ?_⟩
  · rw [← F_Bessel_eq_capital K_star]; exact hF_eq
  · rw [← F_Bessel_eq_capital K_star]; exact hF_pos

/-- Effective hinge gain under the 4D Regge curvature frustration profile:
`rEffHinge rInf q = rInf * (1 + cos(reggeDeficit4 q)) / 2`. -/
def rEffHinge (rInf : ℝ) (q : ℕ) : ℝ :=
  rInf * (1 + Real.cos (reggeDeficit4 q)) / 2

private lemma cos_reggeDeficit4_eq_cos_mul (q : ℕ) :
    Real.cos (reggeDeficit4 q) = Real.cos ((q : ℝ) * theta4) := by
  unfold reggeDeficit4
  rw [show 2 * Real.pi - (q : ℝ) * theta4 = -((q : ℝ) * theta4) + 2 * Real.pi by ring,
    Real.cos_add_two_pi, Real.cos_neg]

private lemma cos_nat_mul_theta4_values :
    Real.cos (2 * theta4) = -(7 / 8 : ℝ) ∧
    Real.cos (3 * theta4) = -(11 / 16 : ℝ) ∧
    Real.cos (4 * theta4) = (17 / 32 : ℝ) ∧
    Real.cos (5 * theta4) = (61 / 64 : ℝ) ∧
    Real.cos (6 * theta4) = -(7 / 128 : ℝ) ∧
    Real.cos (7 * theta4) = -(251 / 256 : ℝ) ∧
    Real.cos (8 * theta4) = -(223 / 512 : ℝ) ∧
    Real.cos (9 * theta4) = (781 / 1024 : ℝ) := by
  have hc1 : Real.cos theta4 = 1 / 4 := theta4_from_simplexUnit4.2.2.1
  have hrec : ∀ a : ℝ, Real.cos ((a + 1) * theta4) =
      2 * Real.cos theta4 * Real.cos (a * theta4) - Real.cos ((a - 1) * theta4) := by
    intro a
    have h1 := Real.cos_add (a * theta4) theta4
    have h2 := Real.cos_sub (a * theta4) theta4
    have hsum : Real.cos (a * theta4 + theta4) + Real.cos (a * theta4 - theta4) =
        2 * Real.cos (a * theta4) * Real.cos theta4 := by linarith
    have he1 : (a + 1) * theta4 = a * theta4 + theta4 := by ring
    have he2 : (a - 1) * theta4 = a * theta4 - theta4 := by ring
    rw [he1, he2]
    linarith
  have hc2 : Real.cos (2 * theta4) = -(7 / 8 : ℝ) := by
    rw [Real.cos_two_mul, hc1]; norm_num
  have hc3 : Real.cos (3 * theta4) = -(11 / 16 : ℝ) := by
    have h := hrec 2
    norm_num at h
    rw [h, hc1, hc2]; norm_num
  have hc4 : Real.cos (4 * theta4) = (17 / 32 : ℝ) := by
    have h := hrec 3
    norm_num at h
    rw [h, hc1, hc3, hc2]; norm_num
  have hc5 : Real.cos (5 * theta4) = (61 / 64 : ℝ) := by
    have h := hrec 4
    norm_num at h
    rw [h, hc1, hc4, hc3]; norm_num
  have hc6 : Real.cos (6 * theta4) = -(7 / 128 : ℝ) := by
    have h := hrec 5
    norm_num at h
    rw [h, hc1, hc5, hc4]; norm_num
  have hc7 : Real.cos (7 * theta4) = -(251 / 256 : ℝ) := by
    have h := hrec 6
    norm_num at h
    rw [h, hc1, hc6, hc5]; norm_num
  have hc8 : Real.cos (8 * theta4) = -(223 / 512 : ℝ) := by
    have h := hrec 7
    norm_num at h
    rw [h, hc1, hc7, hc6]; norm_num
  have hc9 : Real.cos (9 * theta4) = (781 / 1024 : ℝ) := by
    have h := hrec 8
    norm_num at h
    rw [h, hc1, hc8, hc7]; norm_num
  exact ⟨hc2, hc3, hc4, hc5, hc6, hc7, hc8, hc9⟩

/-- **Exact Chebyshev Hinge-Order `Spine.clr` Separation Theorem (`r_∞ = 67/10`):**
at `rInf = 67 / 10` (`EXP-LP-045` zero-knob attractor):
- Near-flat hinges `q = 4, 5` have exact rational gains `3283/640 > 4` and `8375/1280 > 4`,
  each admitting a strictly positive ordered `Spine.clr` equilibrium `K* > 0` with
  `0 < Foundation.Rung0.capital (R0 K*) K*`;
- Polymer necks `q = 3` (`335/320 < 4`) AND crumpled spines `q = 6, 7, 8`
  (`8107/2560, 335/5120, 19363/10240 < 4`) are strictly subcritical, forcing the UNIQUE
  non-negative `Spine.clr` equilibrium `K* = 0` with `Foundation.Rung0.capital (R0 0) 0 = 0`.
  (See `rEffHinge_cosine_wraparound_q9` below for the honest $2\pi$-periodicity wrap-around
  counter-witness at `q = 9`.) -/
theorem hinge_clr_separation_theorem {η : ℝ} (hη : 0 < η) :
    (rEffHinge (67 / 10) 4 = 3283 / 640 ∧ 4 < rEffHinge (67 / 10) 4) ∧
    (rEffHinge (67 / 10) 5 = 8375 / 1280 ∧ 4 < rEffHinge (67 / 10) 5) ∧
    (rEffHinge (67 / 10) 3 = 335 / 320 ∧ 0 < rEffHinge (67 / 10) 3 ∧ rEffHinge (67 / 10) 3 < 4) ∧
    (rEffHinge (67 / 10) 6 = 8107 / 2560 ∧ 0 < rEffHinge (67 / 10) 6 ∧ rEffHinge (67 / 10) 6 < 4) ∧
    (rEffHinge (67 / 10) 7 = 335 / 5120 ∧ 0 < rEffHinge (67 / 10) 7 ∧ rEffHinge (67 / 10) 7 < 4) ∧
    (rEffHinge (67 / 10) 8 = 19363 / 10240 ∧ 0 < rEffHinge (67 / 10) 8 ∧ rEffHinge (67 / 10) 8 < 4) ∧
    (∀ q ∈ ({4, 5} : Finset ℕ),
      ∃ K_star : ℝ,
        0 < K_star ∧ K_star < rEffHinge (67 / 10) q / 2 ∧
        clr η (1 / rEffHinge (67 / 10) q) 0 K_star = 0 ∧
        0 < Foundation.Bessel.R0 K_star ∧
        0 < capital (Foundation.Bessel.R0 K_star) K_star) ∧
    (∀ q ∈ ({3, 6, 7, 8} : Finset ℕ),
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / rEffHinge (67 / 10) q) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0) := by
  obtain ⟨_, hc3, hc4, hc5, hc6, hc7, hc8, _⟩ := cos_nat_mul_theta4_values
  have hr3 : rEffHinge (67 / 10) 3 = 335 / 320 := by
    unfold rEffHinge; rw [cos_reggeDeficit4_eq_cos_mul]; norm_num [hc3]
  have hr4 : rEffHinge (67 / 10) 4 = 3283 / 640 := by
    unfold rEffHinge; rw [cos_reggeDeficit4_eq_cos_mul]; norm_num [hc4]
  have hr5 : rEffHinge (67 / 10) 5 = 8375 / 1280 := by
    unfold rEffHinge; rw [cos_reggeDeficit4_eq_cos_mul]; norm_num [hc5]
  have hr6 : rEffHinge (67 / 10) 6 = 8107 / 2560 := by
    unfold rEffHinge; rw [cos_reggeDeficit4_eq_cos_mul]; norm_num [hc6]
  have hr7 : rEffHinge (67 / 10) 7 = 335 / 5120 := by
    unfold rEffHinge; rw [cos_reggeDeficit4_eq_cos_mul]; norm_num [hc7]
  have hr8 : rEffHinge (67 / 10) 8 = 19363 / 10240 := by
    unfold rEffHinge; rw [cos_reggeDeficit4_eq_cos_mul]; norm_num [hc8]
  refine ⟨⟨hr4, by rw [hr4]; norm_num⟩, ⟨hr5, by rw [hr5]; norm_num⟩,
    ⟨hr3, by rw [hr3]; norm_num, by rw [hr3]; norm_num⟩,
    ⟨hr6, by rw [hr6]; norm_num, by rw [hr6]; norm_num⟩,
    ⟨hr7, by rw [hr7]; norm_num, by rw [hr7]; norm_num⟩,
    ⟨hr8, by rw [hr8]; norm_num, by rw [hr8]; norm_num⟩, ?_, ?_⟩
  · intro q hq
    simp only [Finset.mem_insert, Finset.mem_singleton] at hq
    have hgt : 4 < rEffHinge (67 / 10) q := by
      rcases hq with rfl | rfl
      · rw [hr4]; norm_num
      · rw [hr5]; norm_num
    obtain ⟨K_star, hpos, hlt, hclr, hR0, _, _, hcap⟩ :=
      clr_supercritical_positive_capital hη hgt
    exact ⟨K_star, hpos, hlt, hclr, hR0, hcap⟩
  · intro q hq
    simp only [Finset.mem_insert, Finset.mem_singleton] at hq
    have hbounds : 0 < rEffHinge (67 / 10) q ∧ rEffHinge (67 / 10) q ≤ 4 := by
      rcases hq with rfl | rfl | rfl | rfl
      · rw [hr3]; norm_num
      · rw [hr6]; norm_num
      · rw [hr7]; norm_num
      · rw [hr8]; norm_num
    have hsub := clr_subcritical_melted_unique hη hbounds.1 hbounds.2
    exact ⟨hsub.2.1, hsub.2.2⟩

/-- **Honest Cosine $2\pi$-Periodicity Wrap-Around Counter-Witness (`q = 9`):**
because `rEffHinge rInf q = rInf * (1 + cos(reggeDeficit4 q)) / 2` is $2\pi$-periodic in the
deficit angle `ε(q) = 2π - q θ₄` (quasi-period $2\pi / \theta_4 \approx 4.767$), high-order
crumpled spines wrap back into the supercritical band `r_eff > 4` at `q = 9`
(`rEffHinge (67 / 10) 9 = 24187 / 4096 ≈ 5.905 > 4`, and similarly `q = 10, 14, ...`).
Consequently, suppressing high-order `q ≥ 9` crumpled spines relies on the global vertex-degree
hub participation-ratio collapse bound `prVert d ≤ 1 / (N f²)` (or a non-periodic deficit profile),
NOT on cosine-wrapped single-hinge melting alone! -/
theorem rEffHinge_cosine_wraparound_q9 {η : ℝ} (hη : 0 < η) :
    rEffHinge (67 / 10) 9 = 24187 / 4096 ∧
    4 < rEffHinge (67 / 10) 9 ∧
    ∃ K_star : ℝ,
      0 < K_star ∧ K_star < rEffHinge (67 / 10) 9 / 2 ∧
      clr η (1 / rEffHinge (67 / 10) 9) 0 K_star = 0 ∧
      0 < capital (Foundation.Bessel.R0 K_star) K_star := by
  have hc9 : Real.cos (9 * theta4) = (781 / 1024 : ℝ) := cos_nat_mul_theta4_values.2.2.2.2.2.2.2
  have hr9 : rEffHinge (67 / 10) 9 = 24187 / 4096 := by
    unfold rEffHinge; rw [cos_reggeDeficit4_eq_cos_mul]; norm_num [hc9]
  have hgt : 4 < rEffHinge (67 / 10) 9 := by rw [hr9]; norm_num
  obtain ⟨K_star, hpos, hlt, hclr, _, _, _, hcap⟩ := clr_supercritical_positive_capital hη hgt
  exact ⟨hr9, hgt, K_star, hpos, hlt, hclr, hcap⟩

/-- Extensive triangulation Coherence Capital anchored directly to `Foundation.Rung0.capital`:
`C(T) = capital I_phi (prVert d) = I_phi * prVert d`. -/
def triangulationCapital (I_phi : ℝ) {N : ℕ} (d : Fin N → ℝ) : ℝ :=
  capital I_phi (prVert d)

/-- **Part 3 Headline Theorem (`coherence_capital_hub_collapse_and_clr_hinge_window`, Module 48, `.rooted`):**
Combines `prVert_bounds`, `prVert_eq_one_iff_uniform`, `prVert_singular_hub_upper_bound`,
`clr_subcritical_melted_unique`, `clr_supercritical_positive_capital`,
`hinge_clr_separation_theorem`, and the honest counter-witness `rEffHinge_cosine_wraparound_q9`
into the complete zero-free-parameter anti-collapse law:
1. **Hub-free near-flat triangulation (`q ∈ {4, 5}`, uniform degree `d ≡ 1`):** admits strictly
   positive ordered `Spine.clr` equilibrium `K* > 0` with `0 < triangulationCapital (R0 K*) (uniformDeg N) = R0 K*`;
2. **Melted polymer-neck / crumpled-spine triangulation (`q ∈ {3, 6, 7, 8}`):** unique `Spine.clr`
   equilibrium `K* = 0` forces `triangulationCapital (R0 0) d = 0` identically for ANY degree sequence `d`;
3. **Crumpled singular-hub triangulation (ANY `I_phi ∈ (0, 1]`, hub fraction `f = d i₀ / ∑ d > 0`):**
   `triangulationCapital I_phi d ≤ 1 / (N f²)` AND `-Real.log (triangulationCapital I_phi d) ≥ Real.log (N f²)`;
4. **Honest cosine-periodicity wrap-around disclosure:** `rEffHinge (67 / 10) 9 = 24187 / 4096 > 4`,
   certifying that high-order `q ≥ 9` spine suppression requires the global `prVert` hub penalty
   (or a non-periodic deficit profile). -/
theorem coherence_capital_hub_collapse_and_clr_hinge_window :
    (∀ {N : ℕ}, 0 < N → ∀ (d : Fin N → ℝ),
      (∀ i, 0 ≤ d i) → 0 < ∑ i : Fin N, d i →
      1 / (N : ℝ) ≤ prVert d ∧ prVert d ≤ 1 ∧ (prVert d = 1 ↔ ∀ i j, d i = d j)) ∧
    (∀ {N : ℕ}, 0 < N → ∀ (d : Fin N → ℝ),
      (∀ i, 0 ≤ d i) → 0 < ∑ i : Fin N, d i →
      ∀ (i₀ : Fin N), 0 < d i₀ / ∑ i : Fin N, d i →
      let f := d i₀ / ∑ i : Fin N, d i
      prVert d ≤ 1 / ((N : ℝ) * f ^ 2) ∧
      ∀ I_phi : ℝ, 0 < I_phi → I_phi ≤ 1 →
        triangulationCapital I_phi d ≤ 1 / ((N : ℝ) * f ^ 2) ∧
        Real.log ((N : ℝ) * f ^ 2) ≤ -Real.log (triangulationCapital I_phi d)) ∧
    (∀ {η : ℝ}, 0 < η →
      (∀ q ∈ ({4, 5} : Finset ℕ), ∀ {N : ℕ}, 0 < N →
        ∃ K_star : ℝ,
          0 < K_star ∧ clr η (1 / rEffHinge (67 / 10) q) 0 K_star = 0 ∧
          0 < capital (Foundation.Bessel.R0 K_star) K_star ∧
          triangulationCapital (Foundation.Bessel.R0 K_star) (uniformDeg N) =
            Foundation.Bessel.R0 K_star ∧
          0 < triangulationCapital (Foundation.Bessel.R0 K_star) (uniformDeg N)) ∧
      (∀ q ∈ ({3, 6, 7, 8} : Finset ℕ), ∀ {N : ℕ} (d : Fin N → ℝ),
        (∀ K : ℝ, 0 ≤ K → (clr η (1 / rEffHinge (67 / 10) q) 0 K = 0 ↔ K = 0)) ∧
        triangulationCapital (Foundation.Bessel.R0 0) d = 0)) ∧
    (prVert (uniformDeg 10) = 1 ∧
      prVert (hubDeg 10 (1 / 2)) ≤ 1 / ((10 : ℝ) * (1 / 2 : ℝ) ^ 2) ∧
      rEffHinge (67 / 10) 9 = 24187 / 4096 ∧
      4 < rEffHinge (67 / 10) 9) := by
  refine ⟨fun hN d hd hsum => ⟨(prVert_bounds hN hd hsum).1, (prVert_bounds hN hd hsum).2,
      prVert_eq_one_iff_uniform hN hd hsum⟩, ?_, ?_, ?_⟩
  · intro N hN d hd hsum i₀ hf
    dsimp only
    obtain ⟨hpr, hlog⟩ := prVert_singular_hub_upper_bound hN hd hsum i₀ hf
    refine ⟨hpr, fun I_phi hIpos hIle => ?_⟩
    have hpr_pos : 0 < prVert d :=
      lt_of_lt_of_le (by positivity : (0 : ℝ) < 1 / (N : ℝ)) (prVert_bounds hN hd hsum).1
    refine ⟨?_, hlog I_phi hIpos hIle⟩
    unfold triangulationCapital capital
    calc I_phi * prVert d
        ≤ 1 * prVert d := mul_le_mul_of_nonneg_right hIle hpr_pos.le
      _ = prVert d := one_mul _
      _ ≤ 1 / ((N : ℝ) * (d i₀ / ∑ i : Fin N, d i) ^ 2) := hpr
  · intro η hη
    have hsep := hinge_clr_separation_theorem hη
    refine ⟨fun q hq N hN => ?_, fun q hq N d => ?_⟩
    · obtain ⟨K_star, hpos, _, hclr, hR0, hcap⟩ := hsep.2.2.2.2.2.2.1 q hq
      have hunif : prVert (uniformDeg N) = 1 :=
        (prVert_eq_one_iff_uniform hN (fun _ => by simp [uniformDeg])
          (by simp [uniformDeg]; exact_mod_cast hN)).mpr (fun _ _ => rfl)
      refine ⟨K_star, hpos, hclr, hcap, ?_, ?_⟩
      · unfold triangulationCapital capital; rw [hunif, mul_one]
      · unfold triangulationCapital capital; rw [hunif, mul_one]; exact hR0
    · obtain ⟨huniq, _⟩ := hsep.2.2.2.2.2.2.2 q hq
      refine ⟨huniq, ?_⟩
      unfold triangulationCapital
      exact Foundation.Rung0.capital_both_required (Or.inl clr_supercritical_ordered_equilibrium_exists.1)
  · have hw := prVert_concrete_witnesses (N := 10) (by omega) (f := (1 / 2 : ℝ))
      (by norm_num) (by norm_num)
    have hq9 := rEffHinge_cosine_wraparound_q9 (η := 1) (by norm_num)
    exact ⟨hw.1, hw.2.2.2.2, hq9.1, hq9.2.1⟩

end

end CoherenceCapitalAntiCollapse

/-! ## Part 4 — Exact Curved-4D `Spin(4)` / `Spin^c(4)` + `r = 4/5` Simplex-Projector Fermion Algebra
on Arbitrary 5-Valent Dual Graphs (`root := .rooted` via `SpineGauge` + `Mod47` Part 1) -/

section Curved4DSpin4SimplexProjector

noncomputable section

open scoped Classical ComplexOrder

/-- Exact `Spin^c(4) → SO(4)` link transport predicate (allowing a global scalar `U(1)` phase
`e^{i α}`, hence strictly generalizing `Spin(4) → SO(4)`, while the explicit rotation family
`spin01 θ` below lies strictly in `Spin(4)`):
`U ∈ U(4)` commutes with `gamma5`, `R ∈ O(4)`, and `U (γ · v) Uᴴ = γ · (R v)` for ALL `v ∈ ℝ⁴`. -/
def IsSpin4Link (U : Matrix (Fin 4) (Fin 4) ℂ) (R : Matrix (Fin 4) (Fin 4) ℝ) : Prop :=
  (Uᴴ * U = 1 ∧ U * Uᴴ = 1) ∧
  (U * gamma5 = gamma5 * U) ∧
  (Rᵀ * R = 1 ∧ R * Rᵀ = 1) ∧
  (∀ v : Fin 4 → ℝ, U * gammaDot v * Uᴴ = gammaDot (R.mulVec v))

lemma IsSpin4Link_one : IsSpin4Link 1 1 := by
  refine ⟨⟨by simp, by simp⟩, by simp, ⟨by simp, by simp⟩, fun v => by simp⟩

lemma IsSpin4Link_inv {U : Matrix (Fin 4) (Fin 4) ℂ} {R : Matrix (Fin 4) (Fin 4) ℝ}
    (h : IsSpin4Link U R) : IsSpin4Link Uᴴ Rᵀ := by
  rcases h with ⟨⟨hU1, hU2⟩, hg5, ⟨hR1, hR2⟩, hequiv⟩
  have hg5H : Uᴴ * gamma5 = gamma5 * Uᴴ := by
    have hc := congrArg Matrix.conjTranspose hg5
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, gammaE_clifford_algebra.2.2.2.1] at hc
    exact hc.symm
  refine ⟨⟨by simpa using hU2, by simpa using hU1⟩, hg5H,
    ⟨by simpa using hR2, by simpa using hR1⟩, fun v => ?_⟩
  have h1 := hequiv (Rᵀ.mulVec v)
  rw [Matrix.mulVec_mulVec, hR2, Matrix.one_mulVec] at h1
  calc Uᴴ * gammaDot v * (Uᴴ)ᴴ
      = Uᴴ * (U * gammaDot (Rᵀ.mulVec v) * Uᴴ) * U := by rw [h1, Matrix.conjTranspose_conjTranspose]
    _ = (Uᴴ * U) * gammaDot (Rᵀ.mulVec v) * (Uᴴ * U) := by simp only [Matrix.mul_assoc]
    _ = gammaDot (Rᵀ.mulVec v) := by rw [hU1, Matrix.one_mul, Matrix.mul_one]

lemma IsSpin4Link_mul {U₁ U₂ : Matrix (Fin 4) (Fin 4) ℂ} {R₁ R₂ : Matrix (Fin 4) (Fin 4) ℝ}
    (h₁ : IsSpin4Link U₁ R₁) (h₂ : IsSpin4Link U₂ R₂) :
    IsSpin4Link (U₁ * U₂) (R₁ * R₂) := by
  rcases h₁ with ⟨⟨hU₁1, hU₁2⟩, hg₁, ⟨hR₁1, hR₁2⟩, heq₁⟩
  rcases h₂ with ⟨⟨hU₂1, hU₂2⟩, hg₂, ⟨hR₂1, hR₂2⟩, heq₂⟩
  refine ⟨⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, fun v => ?_⟩
  · rw [Matrix.conjTranspose_mul]
    calc U₂ᴴ * U₁ᴴ * (U₁ * U₂) = U₂ᴴ * (U₁ᴴ * U₁) * U₂ := by simp only [Matrix.mul_assoc]
      _ = 1 := by rw [hU₁1, Matrix.mul_one, hU₂1]
  · rw [Matrix.conjTranspose_mul]
    calc U₁ * U₂ * (U₂ᴴ * U₁ᴴ) = U₁ * (U₂ * U₂ᴴ) * U₁ᴴ := by simp only [Matrix.mul_assoc]
      _ = 1 := by rw [hU₂2, Matrix.mul_one, hU₁2]
  · calc U₁ * U₂ * gamma5 = U₁ * (U₂ * gamma5) := Matrix.mul_assoc _ _ _
      _ = U₁ * (gamma5 * U₂) := by rw [hg₂]
      _ = (U₁ * gamma5) * U₂ := (Matrix.mul_assoc _ _ _).symm
      _ = (gamma5 * U₁) * U₂ := by rw [hg₁]
      _ = gamma5 * (U₁ * U₂) := Matrix.mul_assoc _ _ _
  · rw [Matrix.transpose_mul]
    calc R₂ᵀ * R₁ᵀ * (R₁ * R₂) = R₂ᵀ * (R₁ᵀ * R₁) * R₂ := by simp only [Matrix.mul_assoc]
      _ = 1 := by rw [hR₁1, Matrix.mul_one, hR₂1]
  · rw [Matrix.transpose_mul]
    calc R₁ * R₂ * (R₂ᵀ * R₁ᵀ) = R₁ * (R₂ * R₂ᵀ) * R₁ᵀ := by simp only [Matrix.mul_assoc]
      _ = 1 := by rw [hR₂2, Matrix.mul_one, hR₁2]
  · rw [Matrix.conjTranspose_mul, ← Matrix.mulVec_mulVec]
    calc U₁ * U₂ * gammaDot v * (U₂ᴴ * U₁ᴴ)
        = U₁ * (U₂ * gammaDot v * U₂ᴴ) * U₁ᴴ := by simp only [Matrix.mul_assoc]
      _ = U₁ * gammaDot (R₂.mulVec v) * U₁ᴴ := by rw [heq₂]
      _ = gammaDot (R₁.mulVec (R₂.mulVec v)) := heq₁ _

lemma IsSpin4Link.simplexHop_equiv {U : Matrix (Fin 4) (Fin 4) ℂ} {R : Matrix (Fin 4) (Fin 4) ℝ}
    (h : IsSpin4Link U R) (r : ℝ) (v : Fin 4 → ℝ) :
    U * simplexHop r v * Uᴴ = simplexHop r (R.mulVec v) := by
  unfold simplexHop
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_smul, Matrix.smul_mul,
    Matrix.mul_smul, Matrix.smul_mul, h.2.2.2 v, Matrix.mul_one, h.1.2]

lemma normSq4_mulVec_of_orth {R : Matrix (Fin 4) (Fin 4) ℝ} (hR : Rᵀ * R = 1) (v : Fin 4 → ℝ) :
    normSq4 (R.mulVec v) = normSq4 v := by
  have hdot : ∀ u w : Fin 4 → ℝ, dot4 u w = dotProduct u w := fun _ _ => rfl
  unfold normSq4
  rw [hdot, hdot, Matrix.dotProduct_mulVec, ← Matrix.vecMul_transpose, Matrix.vecMul_vecMul,
    hR, Matrix.vecMul_one]

/-- Curved 4D simplex-projector hopping block with `Spin(4)` transport `U` and `U(1)` phase `φ`:
`H_curved r e U φ = e^{i φ} (simplexHop r e * U)`. -/
def H_curved (r : ℝ) (e : Fin 4 → ℝ) (U : Matrix (Fin 4) (Fin 4) ℂ) (φ : ℝ) :
    Matrix (Fin 4) (Fin 4) ℂ :=
  Complex.exp (Complex.I * (φ : ℂ)) • (simplexHop r e * U)

/-- **Exact Curved-4D Non-Backtracking Product & `r = 4/5` Uniqueness Theorem:**
on ANY curved 4D dual link with reciprocal `Spin(4)` transport `U, Uᴴ`, reciprocal face normals
`R.mulVec e_ji = -e_ij` (`‖e_ij‖² = 1`), and arbitrary `U(1)` gauge phase `φ`:
`H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) = (r² - 16/25) I₄`,
vanishing iff `r = 4/5 ∨ r = -4/5` (uniquely `r = 4/5` for `r > 0`)! -/
theorem curved_simplex_nonbacktracking_iff
    {r φ : ℝ} {e_ij e_ji : Fin 4 → ℝ}
    {U : Matrix (Fin 4) (Fin 4) ℂ} {R : Matrix (Fin 4) (Fin 4) ℝ}
    (hSpin : IsSpin4Link U R) (he : normSq4 e_ij = 1) (hrecip : R.mulVec e_ji = -e_ij) :
    H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) =
      ((r ^ 2 - 16 / 25 : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) ∧
    (H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) = 0 ↔ r = 4 / 5 ∨ r = -(4 / 5)) ∧
    (0 < r → (H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) = 0 ↔ r = 4 / 5)) := by
  have hprod : H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) =
      simplexHop r e_ij * simplexHop r (-e_ij) := by
    unfold H_curved
    rw [Matrix.smul_mul, Matrix.mul_smul, smul_smul, ← Complex.exp_add]
    have hexp0 : Complex.I * (φ : ℂ) + Complex.I * ((-φ : ℝ) : ℂ) = 0 := by push_cast; ring
    rw [hexp0, Complex.exp_zero, one_smul]
    calc (simplexHop r e_ij * U) * (simplexHop r e_ji * Uᴴ)
        = simplexHop r e_ij * (U * simplexHop r e_ji * Uᴴ) := by simp only [Matrix.mul_assoc]
      _ = simplexHop r e_ij * simplexHop r (R.mulVec e_ji) := by rw [hSpin.simplexHop_equiv]
      _ = simplexHop r e_ij * simplexHop r (-e_ij) := by rw [hrecip]
  rw [hprod]
  exact simplexHop_backtrack_product_and_uniqueness r e_ij he

/-- **Exact Curved-4D Hopping `γ₅`-Hermiticity at `r = 4/5`:**
`gamma5 * (H_curved (4/5) e_ij U φ)ᴴ * gamma5 = H_curved (4/5) e_ji Uᴴ (-φ)`. -/
theorem curved_hopping_gamma5_hermitian
    {φ : ℝ} {e_ij e_ji : Fin 4 → ℝ}
    {U : Matrix (Fin 4) (Fin 4) ℂ} {R : Matrix (Fin 4) (Fin 4) ℝ}
    (hSpin : IsSpin4Link U R) (he : normSq4 e_ij = 1) (hrecip : R.mulVec e_ji = -e_ij) :
    gamma5 * (H_curved (4 / 5) e_ij U φ)ᴴ * gamma5 = H_curved (4 / 5) e_ji Uᴴ (-φ) := by
  unfold H_curved
  rw [Matrix.conjTranspose_smul, Matrix.mul_smul, Matrix.smul_mul]
  have hexp : star (Complex.exp (Complex.I * (φ : ℂ))) =
      Complex.exp (Complex.I * ((-φ : ℝ) : ℂ)) := by
    rw [Complex.star_def, ← Complex.exp_conj]
    simp [Complex.conj_ofReal]
  rw [hexp]
  congr 1
  have hinv := IsSpin4Link_inv hSpin
  have hg5H : gamma5 * Uᴴ = Uᴴ * gamma5 := hinv.2.1.symm
  have hh5 := (simplexHop_r45_projector_properties e_ij he).2.2.2.2.2.2.2
  calc gamma5 * (simplexHop (4 / 5) e_ij * U)ᴴ * gamma5
      = gamma5 * (Uᴴ * (simplexHop (4 / 5) e_ij)ᴴ) * gamma5 := by rw [Matrix.conjTranspose_mul]
    _ = (gamma5 * Uᴴ) * (simplexHop (4 / 5) e_ij)ᴴ * gamma5 := by simp only [Matrix.mul_assoc]
    _ = Uᴴ * (gamma5 * (simplexHop (4 / 5) e_ij)ᴴ * gamma5) := by
          rw [hg5H]; simp only [Matrix.mul_assoc]
    _ = Uᴴ * simplexHop (4 / 5) (-e_ij) := by rw [hh5]
    _ = Uᴴ * simplexHop (4 / 5) (R.mulVec e_ji) := by rw [hrecip]
    _ = (Uᴴ * simplexHop (4 / 5) (R.mulVec e_ji) * U) * Uᴴ := by
          simp only [Matrix.mul_assoc, hSpin.1.2, Matrix.mul_one]
    _ = simplexHop (4 / 5) (Rᵀ.mulVec (R.mulVec e_ji)) * Uᴴ := by
          have h := hinv.simplexHop_equiv (4 / 5) (R.mulVec e_ji)
          rw [Matrix.conjTranspose_conjTranspose] at h
          rw [h]
    _ = simplexHop (4 / 5) e_ji * Uᴴ := by
          rw [Matrix.mulVec_mulVec, hSpin.2.2.1.1, Matrix.one_mulVec]

/-! ### Global Curved-4D Dual-Graph Dirac Operator `D_curved` & Gauge / Frame Covariance -/

/-- Block-matrix constructor `M_{ι × Fin 4}` from `4 × 4` spinor blocks `B i j`. -/
def blockMatrix {ι : Type*} (B : ι → ι → Matrix (Fin 4) (Fin 4) ℂ) :
    Matrix (ι × Fin 4) (ι × Fin 4) ℂ :=
  Matrix.of fun ⟨i, a⟩ ⟨j, b⟩ => B i j a b

/-- Block-diagonal matrix on `ι × Fin 4` with `4 × 4` blocks `D i`. -/
def blockDiag {ι : Type*} [DecidableEq ι] (D : ι → Matrix (Fin 4) (Fin 4) ℂ) :
    Matrix (ι × Fin 4) (ι × Fin 4) ℂ :=
  blockMatrix fun i j => if i = j then D i else 0

private lemma blockMatrix_conjTranspose {ι : Type*} (B : ι → ι → Matrix (Fin 4) (Fin 4) ℂ) :
    (blockMatrix B)ᴴ = blockMatrix fun i j => (B j i)ᴴ := by
  ext ⟨i, a⟩ ⟨j, b⟩
  simp [blockMatrix, Matrix.conjTranspose_apply]

private lemma blockDiag_mul_blockMatrix {ι : Type*} [Fintype ι] [DecidableEq ι]
    (D : ι → Matrix (Fin 4) (Fin 4) ℂ) (B : ι → ι → Matrix (Fin 4) (Fin 4) ℂ) :
    blockDiag D * blockMatrix B = blockMatrix fun i j => D i * B i j := by
  ext ⟨i, a⟩ ⟨j, b⟩
  simp only [blockDiag, blockMatrix, Matrix.mul_apply, Fintype.sum_prod_type, Matrix.of_apply]
  rw [Finset.sum_eq_single i]
  · simp
  · intro k _ hki
    simp [hki.symm]
  · intro hi; exact absurd (Finset.mem_univ i) hi

private lemma blockMatrix_mul_blockDiag {ι : Type*} [Fintype ι] [DecidableEq ι]
    (B : ι → ι → Matrix (Fin 4) (Fin 4) ℂ) (D : ι → Matrix (Fin 4) (Fin 4) ℂ) :
    blockMatrix B * blockDiag D = blockMatrix fun i j => B i j * D j := by
  ext ⟨i, a⟩ ⟨j, b⟩
  simp only [blockDiag, blockMatrix, Matrix.mul_apply, Fintype.sum_prod_type, Matrix.of_apply]
  rw [Finset.sum_eq_single j]
  · simp
  · intro k _ hkj
    simp [hkj]
  · intro hj; exact absurd (Finset.mem_univ j) hj

private lemma blockDiag_conjTranspose {ι : Type*} [DecidableEq ι]
    (D : ι → Matrix (Fin 4) (Fin 4) ℂ) :
    (blockDiag D)ᴴ = blockDiag fun i => (D i)ᴴ := by
  rw [blockDiag, blockMatrix_conjTranspose]
  ext ⟨i, a⟩ ⟨j, b⟩
  by_cases h : i = j
  · subst h; simp [blockDiag, blockMatrix]
  · simp [blockDiag, blockMatrix, h, Ne.symm h]

private lemma blockDiag_mul_blockDiag {ι : Type*} [Fintype ι] [DecidableEq ι]
    (D₁ D₂ : ι → Matrix (Fin 4) (Fin 4) ℂ) :
    blockDiag D₁ * blockDiag D₂ = blockDiag fun i => D₁ i * D₂ i := by
  change blockDiag D₁ * blockMatrix (fun i j => if i = j then D₂ i else 0) = _
  rw [blockDiag_mul_blockMatrix]
  ext ⟨i, a⟩ ⟨j, b⟩
  by_cases h : i = j
  · subst h; simp [blockDiag, blockMatrix]
  · simp [blockDiag, blockMatrix, h]

private lemma blockDiag_one {ι : Type*} [DecidableEq ι] :
    blockDiag (fun _ : ι => (1 : Matrix (Fin 4) (Fin 4) ℂ)) = 1 := by
  ext ⟨i, a⟩ ⟨j, b⟩
  by_cases h : i = j
  · subst h
    by_cases hab : a = b
    · subst hab; simp [blockDiag, blockMatrix]
    · simp [blockDiag, blockMatrix, hab]
  · simp [blockDiag, blockMatrix, h]

/-- Curved 4D dual-graph Dirac data on an arbitrary finite symmetric graph `ι`
(such as the 5-valent dual graph of any `ClosedSimplicial4Manifold V`). -/
structure CurvedDualGraphData (ι : Type*) where
  adj : ι → ι → Prop
  adj_symm : ∀ i j, adj i j → adj j i
  adj_irrefl : ∀ i, ¬ adj i i
  e : ι → ι → Fin 4 → ℝ
  U : ι → ι → Matrix (Fin 4) (Fin 4) ℂ
  R : ι → ι → Matrix (Fin 4) (Fin 4) ℝ
  φ : ι → ι → ℝ
  mass : ι → ℝ
  spin4 : ∀ i j, adj i j → IsSpin4Link (U i j) (R i j)
  e_unit : ∀ i j, adj i j → normSq4 (e i j) = 1
  U_recip : ∀ i j, adj i j → U j i = (U i j)ᴴ
  R_recip : ∀ i j, adj i j → R j i = (R i j)ᵀ
  φ_recip : ∀ i j, adj i j → φ j i = -φ i j
  e_recip : ∀ i j, adj i j → (R i j).mulVec (e j i) = -e i j

/-- Global chiral grading operator `Γ₅ = I_ι ⊗ γ₅` on `ι × Fin 4`. -/
def Gamma5_global (ι : Type*) [DecidableEq ι] : Matrix (ι × Fin 4) (ι × Fin 4) ℂ :=
  blockDiag fun _ : ι => gamma5

/-- Full curved 4D dual-graph `r = 4/5` simplex-projector Dirac operator `D_curved G`. -/
def D_curved {ι : Type*} [DecidableEq ι] (G : CurvedDualGraphData ι) :
    Matrix (ι × Fin 4) (ι × Fin 4) ℂ :=
  blockMatrix fun i j =>
    if i = j then ((G.mass i : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ)
    else if G.adj i j then H_curved (4 / 5) (G.e i j) (G.U i j) (G.φ i j)
    else 0

/-- Hermitianized operator `Q_curved G := Γ₅ * D_curved G`. -/
def Q_curved {ι : Type*} [Fintype ι] [DecidableEq ι] (G : CurvedDualGraphData ι) :
    Matrix (ι × Fin 4) (ι × Fin 4) ℂ :=
  Gamma5_global ι * D_curved G

/-- **Global `Γ₅`-Hermiticity, Hermiticity of `Q`, and Positivity of `Q²` on ANY Curved 4D Dual Graph:** -/
theorem curved_dirac_gamma5_hermitian {ι : Type*} [Fintype ι] [DecidableEq ι]
    (G : CurvedDualGraphData ι) :
    (Gamma5_global ι)ᴴ = Gamma5_global ι ∧
    Gamma5_global ι * Gamma5_global ι = 1 ∧
    Gamma5_global ι * (D_curved G)ᴴ * Gamma5_global ι = D_curved G ∧
    (Q_curved G)ᴴ = Q_curved G ∧
    (Q_curved G * Q_curved G).PosSemidef := by
  have hGH : (Gamma5_global ι)ᴴ = Gamma5_global ι := by
    unfold Gamma5_global
    rw [blockDiag_conjTranspose]
    simp only [gammaE_clifford_algebra.2.2.2.1]
  have hG2 : Gamma5_global ι * Gamma5_global ι = 1 := by
    unfold Gamma5_global
    rw [blockDiag_mul_blockDiag]
    simp only [gammaE_clifford_algebra.2.2.2.2.1, blockDiag_one]
  have hD : Gamma5_global ι * (D_curved G)ᴴ * Gamma5_global ι = D_curved G := by
    unfold Gamma5_global D_curved
    rw [blockMatrix_conjTranspose, blockDiag_mul_blockMatrix, blockMatrix_mul_blockDiag]
    congr 1
    funext i j
    by_cases hij : i = j
    · subst hij
      simp only [↓reduceIte, Matrix.conjTranspose_smul, Complex.star_def, Complex.conj_ofReal,
        Matrix.conjTranspose_one, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one,
        gammaE_clifford_algebra.2.2.2.2.1]
    · have hji : j ≠ i := Ne.symm hij
      simp only [hij, hji, ↓reduceIte]
      by_cases hadj : G.adj i j
      · have hadj' : G.adj j i := G.adj_symm i j hadj
        simp only [hadj, hadj', ↓reduceIte]
        have hstep := curved_hopping_gamma5_hermitian (φ := G.φ j i)
          (G.spin4 j i hadj') (G.e_unit j i hadj') (G.e_recip j i hadj')
        have hU : (G.U j i)ᴴ = G.U i j := by
          rw [G.U_recip i j hadj, Matrix.conjTranspose_conjTranspose]
        have hφ : -G.φ j i = G.φ i j := by
          rw [G.φ_recip i j hadj, neg_neg]
        rw [hU, hφ] at hstep
        exact hstep
      · have hnadj' : ¬ G.adj j i := fun h => hadj (G.adj_symm j i h)
        simp [hadj, hnadj']
  have hQH : (Q_curved G)ᴴ = Q_curved G := by
    unfold Q_curved
    rw [Matrix.conjTranspose_mul, hGH]
    calc (D_curved G)ᴴ * Gamma5_global ι
        = (Gamma5_global ι * Gamma5_global ι) * (D_curved G)ᴴ * Gamma5_global ι := by
            rw [hG2, Matrix.one_mul]
      _ = Gamma5_global ι * (Gamma5_global ι * (D_curved G)ᴴ * Gamma5_global ι) := by
            simp only [Matrix.mul_assoc]
      _ = Gamma5_global ι * D_curved G := by rw [hD]
  have hQ2 : (Q_curved G * Q_curved G).PosSemidef := by
    rw [show Q_curved G * Q_curved G = (Q_curved G)ᴴ * Q_curved G by rw [hQH]]
    exact Matrix.posSemidef_conjTranspose_mul_self (Q_curved G)
  exact ⟨hGH, hG2, hD, hQH, hQ2⟩

/-- Local `U(1)` gauge transformation `φ_ij ↦ φ_ij + θ_i - θ_j` on curved dual-graph data. -/
def u1GaugeTransform {ι : Type*} (G : CurvedDualGraphData ι) (θ : ι → ℝ) :
    CurvedDualGraphData ι where
  adj := G.adj
  adj_symm := G.adj_symm
  adj_irrefl := G.adj_irrefl
  e := G.e
  U := G.U
  R := G.R
  φ := fun i j => G.φ i j + θ i - θ j
  mass := G.mass
  spin4 := G.spin4
  e_unit := G.e_unit
  U_recip := G.U_recip
  R_recip := G.R_recip
  φ_recip := fun i j h => by rw [G.φ_recip i j h]; ring
  e_recip := G.e_recip

/-- Diagonal unitary `U(1)` gauge operator `diag(e^{i θ_i} I₄)` on `ι × Fin 4`. -/
def u1GaugeOp {ι : Type*} [DecidableEq ι] (θ : ι → ℝ) : Matrix (ι × Fin 4) (ι × Fin 4) ℂ :=
  blockDiag fun i => Complex.exp (Complex.I * (θ i : ℂ)) • (1 : Matrix (Fin 4) (Fin 4) ℂ)

private lemma unitary_conj_det_sq {κ : Type*} [Fintype κ] [DecidableEq κ]
    {W Q : Matrix κ κ ℂ} (hW1 : Wᴴ * W = 1) (hW2 : W * Wᴴ = 1) :
    ((W * Q * Wᴴ) * (W * Q * Wᴴ)).det = (Q * Q).det := by
  have hsq : (W * Q * Wᴴ) * (W * Q * Wᴴ) = W * (Q * Q) * Wᴴ := by
    calc (W * Q * Wᴴ) * (W * Q * Wᴴ)
        = W * Q * (Wᴴ * W) * Q * Wᴴ := by simp only [Matrix.mul_assoc]
      _ = W * (Q * Q) * Wᴴ := by rw [hW1, Matrix.mul_one]; simp only [Matrix.mul_assoc]
  rw [hsq, Matrix.det_mul, Matrix.det_mul, mul_right_comm, ← Matrix.det_mul, hW2,
    Matrix.det_one, one_mul]

/-- **Exact Local `U(1)` Gauge Covariance & 1-Loop Determinant Invariance on ANY Curved 4D Dual Graph:** -/
theorem curved_dirac_u1_gauge_covariant {ι : Type*} [Fintype ι] [DecidableEq ι]
    (G : CurvedDualGraphData ι) (θ : ι → ℝ) :
    (u1GaugeOp θ)ᴴ * u1GaugeOp θ = 1 ∧
    u1GaugeOp θ * (u1GaugeOp θ)ᴴ = 1 ∧
    u1GaugeOp θ * Gamma5_global ι = Gamma5_global ι * u1GaugeOp θ ∧
    D_curved (u1GaugeTransform G θ) = u1GaugeOp θ * D_curved G * (u1GaugeOp θ)ᴴ ∧
    Q_curved (u1GaugeTransform G θ) = u1GaugeOp θ * Q_curved G * (u1GaugeOp θ)ᴴ ∧
    (Q_curved (u1GaugeTransform G θ) * Q_curved (u1GaugeTransform G θ)).det =
      (Q_curved G * Q_curved G).det := by
  have hexp_conj : ∀ x : ℝ, star (Complex.exp (Complex.I * (x : ℂ))) =
      Complex.exp (-(Complex.I * (x : ℂ))) := fun x => by
    rw [Complex.star_def, ← Complex.exp_conj]; simp [Complex.conj_ofReal]
  have hU1 : (u1GaugeOp θ)ᴴ * u1GaugeOp θ = 1 := by
    unfold u1GaugeOp
    rw [blockDiag_conjTranspose, blockDiag_mul_blockDiag]
    convert blockDiag_one (ι := ι) using 2
    funext i
    rw [Matrix.conjTranspose_smul, Matrix.conjTranspose_one, hexp_conj, Matrix.smul_mul,
      Matrix.mul_smul, smul_smul, Matrix.one_mul, ← Complex.exp_add, neg_add_cancel,
      Complex.exp_zero, one_smul]
  have hU2 : u1GaugeOp θ * (u1GaugeOp θ)ᴴ = 1 := by
    unfold u1GaugeOp
    rw [blockDiag_conjTranspose, blockDiag_mul_blockDiag]
    convert blockDiag_one (ι := ι) using 2
    funext i
    rw [Matrix.conjTranspose_smul, Matrix.conjTranspose_one, hexp_conj, Matrix.smul_mul,
      Matrix.mul_smul, smul_smul, Matrix.one_mul, ← Complex.exp_add, add_neg_cancel,
      Complex.exp_zero, one_smul]
  have hcomm : u1GaugeOp θ * Gamma5_global ι = Gamma5_global ι * u1GaugeOp θ := by
    unfold u1GaugeOp Gamma5_global
    rw [blockDiag_mul_blockDiag, blockDiag_mul_blockDiag]
    congr 1
    funext i
    simp
  have hD : D_curved (u1GaugeTransform G θ) = u1GaugeOp θ * D_curved G * (u1GaugeOp θ)ᴴ := by
    unfold u1GaugeOp D_curved u1GaugeTransform
    rw [blockDiag_conjTranspose, blockDiag_mul_blockMatrix, blockMatrix_mul_blockDiag]
    congr 1
    funext i j
    rw [Matrix.conjTranspose_smul, Matrix.conjTranspose_one, hexp_conj]
    by_cases hij : i = j
    · subst hij
      simp only [↓reduceIte, Matrix.mul_smul, Matrix.mul_one, smul_smul]
      rw [mul_left_comm, ← Complex.exp_add, neg_add_cancel, Complex.exp_zero, mul_one]
    · simp only [hij, ↓reduceIte]
      by_cases hadj : G.adj i j
      · simp only [hadj, ↓reduceIte, H_curved, Matrix.smul_mul, Matrix.mul_smul,
          Matrix.one_mul, Matrix.mul_one, smul_smul]
        congr 1
        rw [← Complex.exp_add, ← Complex.exp_add]
        congr 1
        push_cast
        ring
      · simp [hadj]
  have hQ : Q_curved (u1GaugeTransform G θ) = u1GaugeOp θ * Q_curved G * (u1GaugeOp θ)ᴴ := by
    unfold Q_curved
    rw [hD]
    calc Gamma5_global ι * (u1GaugeOp θ * D_curved G * (u1GaugeOp θ)ᴴ)
        = (Gamma5_global ι * u1GaugeOp θ) * D_curved G * (u1GaugeOp θ)ᴴ := by
            simp only [Matrix.mul_assoc]
      _ = (u1GaugeOp θ * Gamma5_global ι) * D_curved G * (u1GaugeOp θ)ᴴ := by rw [← hcomm]
      _ = u1GaugeOp θ * (Gamma5_global ι * D_curved G) * (u1GaugeOp θ)ᴴ := by
            simp only [Matrix.mul_assoc]
  have hdet : (Q_curved (u1GaugeTransform G θ) * Q_curved (u1GaugeTransform G θ)).det =
      (Q_curved G * Q_curved G).det := by
    rw [hQ]
    exact unitary_conj_det_sq hU1 hU2
  exact ⟨hU1, hU2, hcomm, hD, hQ, hdet⟩

/-- Local `Spin(4)` frame rotation `(e_ij, U_ij, R_ij) ↦ (O_i e_ij, g_i U_ij g_jᴴ, O_i R_ij O_jᵀ)`. -/
def spin4FrameTransform {ι : Type*} (G : CurvedDualGraphData ι)
    (g : ι → Matrix (Fin 4) (Fin 4) ℂ) (O : ι → Matrix (Fin 4) (Fin 4) ℝ)
    (hg : ∀ i, IsSpin4Link (g i) (O i)) : CurvedDualGraphData ι where
  adj := G.adj
  adj_symm := G.adj_symm
  adj_irrefl := G.adj_irrefl
  e := fun i j => (O i).mulVec (G.e i j)
  U := fun i j => g i * G.U i j * (g j)ᴴ
  R := fun i j => O i * G.R i j * (O j)ᵀ
  φ := G.φ
  mass := G.mass
  spin4 := fun i j h => IsSpin4Link_mul (IsSpin4Link_mul (hg i) (G.spin4 i j h)) (IsSpin4Link_inv (hg j))
  e_unit := fun i j h => by
    rw [normSq4_mulVec_of_orth (hg i).2.2.1.1, G.e_unit i j h]
  U_recip := fun i j h => by
    rw [G.U_recip i j h, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul,
      Matrix.conjTranspose_conjTranspose, Matrix.mul_assoc]
  R_recip := fun i j h => by
    rw [G.R_recip i j h, Matrix.transpose_mul, Matrix.transpose_mul,
      Matrix.transpose_transpose, Matrix.mul_assoc]
  φ_recip := G.φ_recip
  e_recip := fun i j h => by
    calc (O i * G.R i j * (O j)ᵀ).mulVec ((O j).mulVec (G.e j i))
        = (O i * G.R i j * ((O j)ᵀ * O j)).mulVec (G.e j i) := by
            rw [Matrix.mulVec_mulVec]; simp only [Matrix.mul_assoc]
      _ = (O i).mulVec ((G.R i j).mulVec (G.e j i)) := by
            rw [(hg j).2.2.1.1, Matrix.mul_one, ← Matrix.mulVec_mulVec]
      _ = (O i).mulVec (-G.e i j) := by rw [G.e_recip i j h]
      _ = -((O i).mulVec (G.e i j)) := Matrix.mulVec_neg _ _

/-- Block-diagonal local `Spin(4)` frame-rotation operator `diag(g_i)` on `ι × Fin 4`. -/
def spin4FrameOp {ι : Type*} [DecidableEq ι] (g : ι → Matrix (Fin 4) (Fin 4) ℂ) :
    Matrix (ι × Fin 4) (ι × Fin 4) ℂ :=
  blockDiag g

/-- **Exact Local `Spin(4)` Frame-Rotation Covariance & 1-Loop Determinant Invariance:** -/
theorem curved_dirac_spin4_frame_covariant {ι : Type*} [Fintype ι] [DecidableEq ι]
    (G : CurvedDualGraphData ι)
    (g : ι → Matrix (Fin 4) (Fin 4) ℂ) (O : ι → Matrix (Fin 4) (Fin 4) ℝ)
    (hg : ∀ i, IsSpin4Link (g i) (O i)) :
    (spin4FrameOp g)ᴴ * spin4FrameOp g = 1 ∧
    spin4FrameOp g * (spin4FrameOp g)ᴴ = 1 ∧
    spin4FrameOp g * Gamma5_global ι = Gamma5_global ι * spin4FrameOp g ∧
    D_curved (spin4FrameTransform G g O hg) = spin4FrameOp g * D_curved G * (spin4FrameOp g)ᴴ ∧
    Q_curved (spin4FrameTransform G g O hg) = spin4FrameOp g * Q_curved G * (spin4FrameOp g)ᴴ ∧
    (Q_curved (spin4FrameTransform G g O hg) * Q_curved (spin4FrameTransform G g O hg)).det =
      (Q_curved G * Q_curved G).det := by
  have hU1 : (spin4FrameOp g)ᴴ * spin4FrameOp g = 1 := by
    unfold spin4FrameOp
    rw [blockDiag_conjTranspose, blockDiag_mul_blockDiag]
    convert blockDiag_one (ι := ι) using 2
    funext i; exact (hg i).1.1
  have hU2 : spin4FrameOp g * (spin4FrameOp g)ᴴ = 1 := by
    unfold spin4FrameOp
    rw [blockDiag_conjTranspose, blockDiag_mul_blockDiag]
    convert blockDiag_one (ι := ι) using 2
    funext i; exact (hg i).1.2
  have hcomm : spin4FrameOp g * Gamma5_global ι = Gamma5_global ι * spin4FrameOp g := by
    unfold spin4FrameOp Gamma5_global
    rw [blockDiag_mul_blockDiag, blockDiag_mul_blockDiag]
    congr 1; funext i; exact (hg i).2.1
  have hD : D_curved (spin4FrameTransform G g O hg) =
      spin4FrameOp g * D_curved G * (spin4FrameOp g)ᴴ := by
    unfold spin4FrameOp D_curved spin4FrameTransform
    rw [blockDiag_conjTranspose, blockDiag_mul_blockMatrix, blockMatrix_mul_blockDiag]
    congr 1
    funext i j
    by_cases hij : i = j
    · subst hij
      simp only [↓reduceIte, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, (hg i).1.2]
    · simp only [hij, ↓reduceIte]
      by_cases hadj : G.adj i j
      · simp only [hadj, ↓reduceIte, H_curved, Matrix.mul_smul, Matrix.smul_mul]
        congr 1
        rw [← (hg i).simplexHop_equiv (4 / 5) (G.e i j)]
        calc (g i * simplexHop (4 / 5) (G.e i j) * (g i)ᴴ) * (g i * G.U i j * (g j)ᴴ)
            = g i * simplexHop (4 / 5) (G.e i j) * ((g i)ᴴ * g i) * G.U i j * (g j)ᴴ := by
                simp only [Matrix.mul_assoc]
          _ = g i * (simplexHop (4 / 5) (G.e i j) * G.U i j) * (g j)ᴴ := by
                rw [(hg i).1.1, Matrix.mul_one]; simp only [Matrix.mul_assoc]
      · simp [hadj]
  have hQ : Q_curved (spin4FrameTransform G g O hg) =
      spin4FrameOp g * Q_curved G * (spin4FrameOp g)ᴴ := by
    unfold Q_curved
    rw [hD]
    calc Gamma5_global ι * (spin4FrameOp g * D_curved G * (spin4FrameOp g)ᴴ)
        = (Gamma5_global ι * spin4FrameOp g) * D_curved G * (spin4FrameOp g)ᴴ := by
            simp only [Matrix.mul_assoc]
      _ = (spin4FrameOp g * Gamma5_global ι) * D_curved G * (spin4FrameOp g)ᴴ := by rw [← hcomm]
      _ = spin4FrameOp g * (Gamma5_global ι * D_curved G) * (spin4FrameOp g)ᴴ := by
            simp only [Matrix.mul_assoc]
  have hdet : (Q_curved (spin4FrameTransform G g O hg) *
      Q_curved (spin4FrameTransform G g O hg)).det = (Q_curved G * Q_curved G).det := by
    rw [hQ]
    exact unitary_conj_det_sq hU1 hU2
  exact ⟨hU1, hU2, hcomm, hD, hQ, hdet⟩

/-! ### Concrete Non-Trivial `Spin(4)` Rotation Witness (`spin01 θ`, `rot01 θ`) & Curved $S^4$ Dual-Graph Witness -/

/-- Explicit `Spin(4)` rotation in the `(0, 1)` plane by angle `θ`:
`spin01 θ = cos(θ/2) I₄ - sin(θ/2) γ₀ γ₁`. -/
def spin01 (θ : ℝ) : Matrix (Fin 4) (Fin 4) ℂ :=
  (Real.cos (θ / 2) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) -
    (Real.sin (θ / 2) : ℂ) • (gammaE 0 * gammaE 1)

/-- Corresponding `SO(4)` rotation in the `(0, 1)` plane by angle `θ`. -/
def rot01 (θ : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![Real.cos θ, -Real.sin θ, 0, 0;
     Real.sin θ,  Real.cos θ, 0, 0;
     0,           0,          1, 0;
     0,           0,          0, 1]

/-- **Certified Non-Trivial `Spin(4)` Double-Cover Witness:**
`IsSpin4Link (spin01 θ) (rot01 θ)` holds for ALL `θ : ℝ`, AND `spin01 (π/2) ≠ 1`! -/
theorem spin01_isSpin4Link (θ : ℝ) : IsSpin4Link (spin01 θ) (rot01 θ) := by
  set c : ℂ := (Real.cos (θ / 2) : ℂ)
  set s : ℂ := (Real.sin (θ / 2) : ℂ)
  set g01 : Matrix (Fin 4) (Fin 4) ℂ := gammaE 0 * gammaE 1
  have hcs2 : c ^ 2 + s ^ 2 = 1 := by
    simp only [c, s]
    exact_mod_cast Real.cos_sq_add_sin_sq (θ / 2)
  have hc2s2 : c ^ 2 - s ^ 2 = (Real.cos θ : ℂ) := by
    have h : Real.cos θ = Real.cos (θ / 2) ^ 2 - Real.sin (θ / 2) ^ 2 := by
      have h2 := Real.cos_two_mul (θ / 2)
      rw [show 2 * (θ / 2) = θ by ring] at h2
      linarith [Real.sin_sq_add_cos_sq (θ / 2)]
    simp only [c, s, h]; push_cast; ring
  have h2cs : 2 * c * s = (Real.sin θ : ℂ) := by
    have h : Real.sin θ = 2 * Real.sin (θ / 2) * Real.cos (θ / 2) := by
      have h2 := Real.sin_two_mul (θ / 2)
      rwa [show 2 * (θ / 2) = θ by ring] at h2
    simp only [c, s, h]; push_cast; ring
  have hg_sq : ∀ μ : Fin 4, gammaE μ * gammaE μ = 1 := fun μ => by
    have h := gammaE_clifford_algebra.2.1 μ μ
    rw [if_pos rfl, ← two_smul ℂ (gammaE μ * gammaE μ)] at h
    exact smul_right_injective _ (by norm_num : (2 : ℂ) ≠ 0) h
  have hg_anti : ∀ μ ν : Fin 4, μ ≠ ν → gammaE μ * gammaE ν = -(gammaE ν * gammaE μ) :=
    fun μ ν hne => by
      have h := gammaE_clifford_algebra.2.1 μ ν
      rw [if_neg hne, zero_smul] at h
      exact eq_neg_of_add_eq_zero_left h
  have h10 : gammaE 1 * gammaE 0 = -g01 := hg_anti 1 0 (by decide)
  have hg01H : g01ᴴ = -g01 := by
    simp only [g01, Matrix.conjTranspose_mul, gammaE_clifford_algebra.1, h10]
  have hg01sq : g01 * g01 = -1 := by
    calc g01 * g01 = gammaE 0 * (gammaE 1 * gammaE 0) * gammaE 1 := by
            simp only [g01, Matrix.mul_assoc]
      _ = -(gammaE 0 * gammaE 0 * (gammaE 1 * gammaE 1)) := by
            rw [h10, Matrix.mul_neg, Matrix.neg_mul]; simp only [g01, Matrix.mul_assoc]
      _ = -1 := by rw [hg_sq 0, hg_sq 1, Matrix.one_mul]
  have hg01_g5 : g01 * gamma5 = gamma5 * g01 := by
    have h0 : gammaE 0 * gamma5 = -(gamma5 * gammaE 0) :=
      eq_neg_of_add_eq_zero_right (gammaE_clifford_algebra.2.2.2.2.2 0)
    have h1 : gammaE 1 * gamma5 = -(gamma5 * gammaE 1) :=
      eq_neg_of_add_eq_zero_right (gammaE_clifford_algebra.2.2.2.2.2 1)
    calc gammaE 0 * gammaE 1 * gamma5 = gammaE 0 * (gammaE 1 * gamma5) := Matrix.mul_assoc _ _ _
      _ = -(gammaE 0 * gamma5 * gammaE 1) := by
            rw [h1, Matrix.mul_neg, Matrix.mul_assoc]
      _ = gamma5 * (gammaE 0 * gammaE 1) := by
            rw [h0, Matrix.neg_mul, neg_neg, Matrix.mul_assoc]
  have hU_def : spin01 θ = c • 1 - s • g01 := rfl
  have hUH : (spin01 θ)ᴴ = c • 1 + s • g01 := by
    rw [hU_def, Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, Matrix.conjTranspose_smul,
      Matrix.conjTranspose_one, hg01H, smul_neg, sub_neg_eq_add]
    have hc : star c = c := Complex.conj_ofReal _
    have hs : star s = s := Complex.conj_ofReal _
    rw [hc, hs]
  have hU1 : (spin01 θ)ᴴ * spin01 θ = 1 := by
    rw [hUH, hU_def]
    calc (c • 1 + s • g01) * (c • 1 - s • g01)
        = (c ^ 2) • (1 : Matrix (Fin 4) (Fin 4) ℂ) - (s ^ 2) • (g01 * g01) := by
            simp only [Matrix.add_mul, Matrix.mul_sub, Matrix.smul_mul, Matrix.mul_smul,
              Matrix.one_mul, Matrix.mul_one]
            ext i j; simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
            ring
      _ = (c ^ 2 + s ^ 2) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
            rw [hg01sq, smul_neg, sub_neg_eq_add, add_smul]
      _ = 1 := by rw [hcs2, one_smul]
  have hU2 : spin01 θ * (spin01 θ)ᴴ = 1 := by
    rw [hUH, hU_def]
    calc (c • 1 - s • g01) * (c • 1 + s • g01)
        = (c ^ 2) • (1 : Matrix (Fin 4) (Fin 4) ℂ) - (s ^ 2) • (g01 * g01) := by
            simp only [Matrix.sub_mul, Matrix.mul_add, Matrix.smul_mul, Matrix.mul_smul,
              Matrix.one_mul, Matrix.mul_one]
            ext i j; simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
            ring
      _ = (c ^ 2 + s ^ 2) • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
            rw [hg01sq, smul_neg, sub_neg_eq_add, add_smul]
      _ = 1 := by rw [hcs2, one_smul]
  have hg5 : spin01 θ * gamma5 = gamma5 * spin01 θ := by
    rw [hU_def]
    simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.smul_mul, Matrix.mul_smul,
      Matrix.one_mul, Matrix.mul_one, hg01_g5]
  have hR1 : (rot01 θ)ᵀ * rot01 θ = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [rot01, Matrix.mul_apply, Fin.sum_univ_four] <;>
      nlinarith [Real.sin_sq_add_cos_sq θ]
  have hR2 : rot01 θ * (rot01 θ)ᵀ = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [rot01, Matrix.mul_apply, Fin.sum_univ_four] <;>
      nlinarith [Real.sin_sq_add_cos_sq θ]
  have h_g01_g0 : g01 * gammaE 0 = -gammaE 1 := by
    calc gammaE 0 * gammaE 1 * gammaE 0 = gammaE 0 * (gammaE 1 * gammaE 0) := Matrix.mul_assoc _ _ _
      _ = -(gammaE 0 * gammaE 0 * gammaE 1) := by rw [h10, Matrix.mul_neg]; simp only [g01, Matrix.mul_assoc]
      _ = -gammaE 1 := by rw [hg_sq 0, Matrix.one_mul]
  have h_g0_g01 : gammaE 0 * g01 = gammaE 1 := by
    rw [← Matrix.mul_assoc, hg_sq 0, Matrix.one_mul]
  have h_g01_g1 : g01 * gammaE 1 = gammaE 0 := by
    rw [Matrix.mul_assoc, hg_sq 1, Matrix.mul_one]
  have h_g1_g01 : gammaE 1 * g01 = -gammaE 0 := by
    rw [← Matrix.mul_assoc, h10, Matrix.neg_mul, Matrix.mul_assoc, hg_sq 1, Matrix.mul_one]
  have h_g01_comm : ∀ μ : Fin 4, μ ≠ 0 → μ ≠ 1 → g01 * gammaE μ = gammaE μ * g01 := by
    intro μ hμ0 hμ1
    calc gammaE 0 * gammaE 1 * gammaE μ = gammaE 0 * (gammaE 1 * gammaE μ) := Matrix.mul_assoc _ _ _
      _ = -(gammaE 0 * gammaE μ * gammaE 1) := by
            rw [hg_anti 1 μ hμ1.symm, Matrix.mul_neg, Matrix.mul_assoc]
      _ = gammaE μ * (gammaE 0 * gammaE 1) := by
            rw [hg_anti 0 μ hμ0.symm, Matrix.neg_mul, neg_neg, Matrix.mul_assoc]
  have hact0 : spin01 θ * gammaE 0 * (spin01 θ)ᴴ =
      (Real.cos θ : ℂ) • gammaE 0 + (Real.sin θ : ℂ) • gammaE 1 := by
    rw [hUH, hU_def]
    calc (c • 1 - s • g01) * gammaE 0 * (c • 1 + s • g01)
        = (c • gammaE 0 + s • gammaE 1) * (c • 1 + s • g01) := by
            simp only [Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, h_g01_g0, smul_neg, sub_neg_eq_add]
      _ = (c ^ 2 - s ^ 2) • gammaE 0 + (2 * c * s) • gammaE 1 := by
            simp only [Matrix.add_mul, Matrix.mul_add, Matrix.smul_mul, Matrix.mul_smul,
              Matrix.mul_one, h_g0_g01, h_g1_g01, smul_neg]
            ext i j; simp only [Matrix.add_apply, Matrix.neg_apply,
              Matrix.smul_apply, smul_eq_mul]; ring
      _ = (Real.cos θ : ℂ) • gammaE 0 + (Real.sin θ : ℂ) • gammaE 1 := by rw [hc2s2, h2cs]
  have hact1 : spin01 θ * gammaE 1 * (spin01 θ)ᴴ =
      (-(Real.sin θ : ℂ)) • gammaE 0 + (Real.cos θ : ℂ) • gammaE 1 := by
    rw [hUH, hU_def]
    calc (c • 1 - s • g01) * gammaE 1 * (c • 1 + s • g01)
        = (c • gammaE 1 - s • gammaE 0) * (c • 1 + s • g01) := by
            simp only [Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, h_g01_g1]
      _ = (-(2 * c * s)) • gammaE 0 + (c ^ 2 - s ^ 2) • gammaE 1 := by
            simp only [Matrix.sub_mul, Matrix.mul_add, Matrix.smul_mul, Matrix.mul_smul,
              Matrix.mul_one, h_g1_g01, h_g0_g01, smul_neg]
            ext i j; simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.neg_apply,
              Matrix.smul_apply, smul_eq_mul]; ring
      _ = (-(Real.sin θ : ℂ)) • gammaE 0 + (Real.cos θ : ℂ) • gammaE 1 := by rw [hc2s2, h2cs]
  have hact2 : spin01 θ * gammaE 2 * (spin01 θ)ᴴ = gammaE 2 := by
    have hUcomm2 : spin01 θ * gammaE 2 = gammaE 2 * spin01 θ := by
      rw [hU_def]; simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.smul_mul, Matrix.mul_smul,
        Matrix.one_mul, Matrix.mul_one, h_g01_comm 2 (by decide) (by decide)]
    rw [hUcomm2, Matrix.mul_assoc, hU2, Matrix.mul_one]
  have hact3 : spin01 θ * gammaE 3 * (spin01 θ)ᴴ = gammaE 3 := by
    have hUcomm3 : spin01 θ * gammaE 3 = gammaE 3 * spin01 θ := by
      rw [hU_def]; simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.smul_mul, Matrix.mul_smul,
        Matrix.one_mul, Matrix.mul_one, h_g01_comm 3 (by decide) (by decide)]
    rw [hUcomm3, Matrix.mul_assoc, hU2, Matrix.mul_one]
  refine ⟨⟨hU1, hU2⟩, hg5, ⟨hR1, hR2⟩, fun v => ?_⟩
  unfold gammaDot
  rw [Fin.sum_univ_four, Fin.sum_univ_four]
  simp only [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul,
    hact0, hact1, hact2, hact3]
  have hmv : ∀ μ : Fin 4, (rot01 θ).mulVec v μ =
      match μ with
      | 0 => Real.cos θ * v 0 - Real.sin θ * v 1
      | 1 => Real.sin θ * v 0 + Real.cos θ * v 1
      | 2 => v 2
      | 3 => v 3 := by
    intro μ; fin_cases μ <;> simp [rot01, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; ring
  rw [hmv 0, hmv 1, hmv 2, hmv 3]
  ext i j
  simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
  push_cast
  ring

theorem spin01_pi_div_two_ne_one : spin01 (Real.pi / 2) ≠ 1 := by
  intro heq
  have h00 := congrFun (congrFun heq 0) 0
  have hg01_00 : (gammaE 0 * gammaE 1) 0 0 = 0 := by
    simp [gammaE]
  have h00_val : spin01 (Real.pi / 2) 0 0 = (Real.cos (Real.pi / 4) : ℂ) := by
    simp only [spin01, Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul,
      mul_one, hg01_00, mul_zero, sub_zero]
    congr 2
    ring
  rw [h00_val, Matrix.one_apply_eq] at h00
  have hre := congrArg Complex.re h00
  simp only [Complex.ofReal_re, Complex.one_re, Real.cos_pi_div_four] at hre
  have hsq : (Real.sqrt 2 / 2) ^ 2 = (1 : ℝ) ^ 2 := by rw [hre]
  rw [div_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)] at hsq
  norm_num at hsq

/-- Concrete curved non-identity `Spin(4) × U(1)` 5-valent dual-graph witness on `Fin 6`
(formally isomorphic via `i ↦ Finset.univ.erase i` to the complete 5-regular dual graph `K₆`
of `boundarySimplex5`, $\partial \Delta^5 \cong S^4$):
every oriented edge carries non-trivial `spin01 (π/2) ≠ 1` transport and nonzero `U(1)` phase `±1`,
producing non-trivial `Spin(4)` and `SO(4)` triangle holonomies AND non-pure-gauge `SpineGauge`
triangle holonomy `= (1 : Real.Angle) ≠ 0` around `0 → 1 → 2 → 0`.
Honest modeling note: `curvedBoundarySimplex5Witness.e` is a minimal unit-normal algebraic witness
(collinear normals at vertex `0`, not a geometric regular-simplex facet-normal frame). -/
def curvedBoundarySimplex5Witness : CurvedDualGraphData (Fin 6) where
  adj := fun i j => i ≠ j
  adj_symm := fun _ _ h => h.symm
  adj_irrefl := fun _ h => h rfl
  e := fun i j => if i < j then ![1, 0, 0, 0] else -((rot01 (Real.pi / 2))ᵀ.mulVec ![1, 0, 0, 0])
  U := fun i j => if i < j then spin01 (Real.pi / 2) else (spin01 (Real.pi / 2))ᴴ
  R := fun i j => if i < j then rot01 (Real.pi / 2) else (rot01 (Real.pi / 2))ᵀ
  φ := fun i j => if i < j then 1 else -1
  mass := fun _ => 1
  spin4 := fun i j _ => by
    split_ifs
    · exact spin01_isSpin4Link (Real.pi / 2)
    · exact IsSpin4Link_inv (spin01_isSpin4Link (Real.pi / 2))
  e_unit := fun i j _ => by
    have he0 : normSq4 (![1, 0, 0, 0] : Fin 4 → ℝ) = 1 := by
      simp [normSq4, dot4, Fin.sum_univ_four]
    split_ifs
    · exact he0
    · rw [normSq4_neg, normSq4_mulVec_of_orth (IsSpin4Link_inv (spin01_isSpin4Link (Real.pi / 2))).2.2.1.1, he0]
  U_recip := fun i j hne => by
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hnot : ¬ j < i := not_lt.mpr hlt.le
      simp [hlt, hnot]
    · have hnot : ¬ i < j := not_lt.mpr hgt.le
      simp [hgt, hnot]
  R_recip := fun i j hne => by
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hnot : ¬ j < i := not_lt.mpr hlt.le
      simp [hlt, hnot]
    · have hnot : ¬ i < j := not_lt.mpr hgt.le
      simp [hgt, hnot]
  φ_recip := fun i j hne => by
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hnot : ¬ j < i := not_lt.mpr hlt.le
      simp [hlt, hnot]
    · have hnot : ¬ i < j := not_lt.mpr hgt.le
      simp [hgt, hnot]
  e_recip := fun i j hne => by
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hnot : ¬ j < i := not_lt.mpr hlt.le
      simp only [hlt, hnot, ↓reduceIte, Matrix.mulVec_neg, Matrix.mulVec_mulVec,
        (spin01_isSpin4Link (Real.pi / 2)).2.2.1.2, Matrix.one_mulVec]
    · have hnot : ¬ i < j := not_lt.mpr hgt.le
      simp [hgt, hnot]

/-- **Rooting Bridge to `Foundation.Rung0.SpineGauge`:**
extracts the Rung-0 `SpineGauge.Twist` (`U(1)` bond connection on `Fin n`) carried by any curved
dual-graph Dirac datum `G : CurvedDualGraphData (Fin n)`. -/
def u1TwistOf {n : ℕ} (G : CurvedDualGraphData (Fin n)) : Twist n :=
  fun i j => (G.φ i j : Real.Angle)

/-- **Exact `u1GaugeTransform ↔ SpineGauge.gaugeTwist` Rooting Identity:**
local `U(1)` gauge transformation of `CurvedDualGraphData (Fin n)` induces the EXACT Rung-0
`SpineGauge.gaugeTwist` on `u1TwistOf G`, preserving `SpineGauge.holonomy` on every closed walk! -/
theorem u1TwistOf_gaugeTransform {n : ℕ} (G : CurvedDualGraphData (Fin n)) (θ : Fin n → ℝ) :
    u1TwistOf (u1GaugeTransform G θ) =
      gaugeTwist (fun i => (θ i : Real.Angle)) (u1TwistOf G) ∧
    (∀ (v : ℕ → Fin n) (m : ℕ), v m = v 0 →
      holonomy (u1TwistOf (u1GaugeTransform G θ)) v m = holonomy (u1TwistOf G) v m) := by
  have htw : u1TwistOf (u1GaugeTransform G θ) =
      gaugeTwist (fun i => (θ i : Real.Angle)) (u1TwistOf G) := by
    funext i j
    simp only [u1TwistOf, u1GaugeTransform, gaugeTwist, Foundation.Rung0.SpineGauge.pureGauge,
      Real.Angle.coe_add, Real.Angle.coe_sub]
    abel
  refine ⟨htw, fun v m hclosed => ?_⟩
  rw [htw, Foundation.Rung0.SpineGauge.holonomy_gaugeTwist, hclosed, sub_self, add_zero]

/-- Closed 3-step triangle walk `0 → 1 → 2 → 0` on `Fin 6`. -/
def triWalk012 : ℕ → Fin 6
  | 0 => 0
  | 1 => 1
  | 2 => 2
  | _ => 0

/-- **Formal Dual-Graph Isomorphism to `boundarySimplex5` ($\partial \Delta^5 \cong S^4$):**
`i ↦ Finset.univ.erase i` identifies `curvedBoundarySimplex5Witness.adj` with `boundarySimplex5.dualAdj`. -/
theorem curvedBoundarySimplex5Witness_iso_boundarySimplex5 (i j : Fin 6) :
    curvedBoundarySimplex5Witness.adj i j ↔
      boundarySimplex5.dualAdj (Finset.univ.erase i) (Finset.univ.erase j) := by
  constructor
  · intro hij
    have hi : Finset.univ.erase i ∈ boundarySimplex5.simplices :=
      (powersetCard_five_fin6_eq_erase _).mpr ⟨i, rfl⟩
    have hj : Finset.univ.erase j ∈ boundarySimplex5.simplices :=
      (powersetCard_five_fin6_eq_erase _).mpr ⟨j, rfl⟩
    have hne : Finset.univ.erase i ≠ Finset.univ.erase j := by
      intro heq
      have hmem : i ∈ Finset.univ.erase j := Finset.mem_erase.mpr ⟨hij, Finset.mem_univ i⟩
      rw [← heq] at hmem
      exact (Finset.mem_erase.mp hmem).1 rfl
    exact boundarySimplex5_invariants.2.2.2.2.2.2.2 _ hi _ hj hne
  · intro hadj heq
    subst heq
    exact hadj.2.2.1 rfl

private lemma angle_one_ne_zero : ((1 : ℝ) : Real.Angle) ≠ 0 := by
  intro h0
  rw [Real.Angle.coe_eq_zero_iff] at h0
  obtain ⟨k, hk⟩ := h0
  rw [zsmul_eq_mul] at hk
  have hpi : (3 : ℝ) < Real.pi := Real.pi_gt_three
  by_cases hkle : k ≤ 0
  · have hkR : (k : ℝ) ≤ 0 := by exact_mod_cast hkle
    nlinarith
  · have hkge : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast (by omega : 1 ≤ k)
    nlinarith

/-- **Non-Flat `Spin(4)` / `SO(4)` Curvature & Non-Pure-Gauge `SpineGauge` Flux Witness on `0 → 1 → 2 → 0`:**
1. `U 0 1 * U 1 2 * U 2 0 = spin01 (π/2) ≠ 1` (genuinely non-flat `Spin(4)` loop holonomy);
2. `R 0 1 * R 1 2 * R 2 0 = rot01 (π/2) ≠ 1` (genuinely non-flat `SO(4)` frame curvature);
3. `φ 0 1 + φ 1 2 + φ 2 0 = 1` AND `SpineGauge.holonomy (u1TwistOf curvedBoundarySimplex5Witness)
   triWalk012 3 = ((1 : ℝ) : Real.Angle) ≠ 0` (genuinely non-pure-gauge `U(1)` flux!). -/
theorem curvedBoundarySimplex5Witness_holonomies :
    curvedBoundarySimplex5Witness.U 0 1 * curvedBoundarySimplex5Witness.U 1 2 *
        curvedBoundarySimplex5Witness.U 2 0 = spin01 (Real.pi / 2) ∧
    curvedBoundarySimplex5Witness.U 0 1 * curvedBoundarySimplex5Witness.U 1 2 *
        curvedBoundarySimplex5Witness.U 2 0 ≠ 1 ∧
    curvedBoundarySimplex5Witness.R 0 1 * curvedBoundarySimplex5Witness.R 1 2 *
        curvedBoundarySimplex5Witness.R 2 0 = rot01 (Real.pi / 2) ∧
    curvedBoundarySimplex5Witness.R 0 1 * curvedBoundarySimplex5Witness.R 1 2 *
        curvedBoundarySimplex5Witness.R 2 0 ≠ 1 ∧
    curvedBoundarySimplex5Witness.φ 0 1 + curvedBoundarySimplex5Witness.φ 1 2 +
        curvedBoundarySimplex5Witness.φ 2 0 = 1 ∧
    holonomy (u1TwistOf curvedBoundarySimplex5Witness) triWalk012 3 = ((1 : ℝ) : Real.Angle) ∧
    holonomy (u1TwistOf curvedBoundarySimplex5Witness) triWalk012 3 ≠ 0 := by
  have h01 : (0 : Fin 6) < 1 := by simp
  have h12 : (1 : Fin 6) < 2 := by simp [Fin.lt_def]
  have h20 : ¬ ((2 : Fin 6) < 0) := by simp
  have hU : curvedBoundarySimplex5Witness.U 0 1 * curvedBoundarySimplex5Witness.U 1 2 *
      curvedBoundarySimplex5Witness.U 2 0 = spin01 (Real.pi / 2) := by
    simp only [curvedBoundarySimplex5Witness, h01, h12, h20, ↓reduceIte, Matrix.mul_assoc,
      (spin01_isSpin4Link (Real.pi / 2)).1.2, Matrix.mul_one]
  have hR : curvedBoundarySimplex5Witness.R 0 1 * curvedBoundarySimplex5Witness.R 1 2 *
      curvedBoundarySimplex5Witness.R 2 0 = rot01 (Real.pi / 2) := by
    simp only [curvedBoundarySimplex5Witness, h01, h12, h20, ↓reduceIte, Matrix.mul_assoc,
      (spin01_isSpin4Link (Real.pi / 2)).2.2.1.2, Matrix.mul_one]
  have hRne : rot01 (Real.pi / 2) ≠ 1 := by
    intro heq
    have h00 := congrFun (congrFun heq 0) 0
    simp [rot01, Real.cos_pi_div_two] at h00
  have hφ : curvedBoundarySimplex5Witness.φ 0 1 + curvedBoundarySimplex5Witness.φ 1 2 +
      curvedBoundarySimplex5Witness.φ 2 0 = 1 := by
    simp only [curvedBoundarySimplex5Witness, h01, h12, h20, ↓reduceIte]
    norm_num
  have hhol : holonomy (u1TwistOf curvedBoundarySimplex5Witness) triWalk012 3 =
      ((1 : ℝ) : Real.Angle) := by
    unfold holonomy
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, triWalk012, u1TwistOf,
      ← Real.Angle.coe_add, hφ]
  exact ⟨hU, hU ▸ spin01_pi_div_two_ne_one, hR, hR ▸ hRne, hφ, hhol, hhol ▸ angle_one_ne_zero⟩

/-- **Part 4 Headline Theorem (Module 48, `.rooted` via `SpineGauge` + `Mod47` Part 1):**
1. Exact curved-4D `r = 4/5` non-backtracking uniqueness (`H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) =
   (r² - 16/25) I₄`) and `γ₅`-Hermiticity under arbitrary `Spin^c(4)` curvature and `U(1)` phases;
2. Global `Γ₅`-Hermiticity, `Qᴴ = Q`, `(Q * Q).PosSemidef`, exact local `U(1)` gauge covariance &
   1-loop `det(Q' Q') = det(Q Q)`, and exact local `Spin^c(4)` frame-rotation covariance on ANY finite
   symmetric dual graph `ι`, PLUS exact rooting `u1TwistOf (u1GaugeTransform G θ) =
   SpineGauge.gaugeTwist (fun i => (θ i : Real.Angle)) (u1TwistOf G)` and `SpineGauge.holonomy`
   invariance on every closed walk of `Fin n`;
3. Non-vacuous concrete `Spin(4)` rotation witness `spin01 θ` (`spin01 (π/2) ≠ 1`) AND explicit
   curved `Spin(4) × U(1)` 5-valent dual-graph witness `curvedBoundarySimplex5Witness` on `Fin 6`,
   formally isomorphic to `boundarySimplex5.dualAdj` ($\partial \Delta^5 \cong S^4$, $K_6$), with
   non-backtracking annihilation at `r = 4/5`, Hermitian `Q` with `PosSemidef` `Q²`, non-trivial
   `Spin(4)` & `SO(4)` triangle holonomies (`= spin01 (π/2) ≠ 1`, `= rot01 (π/2) ≠ 1`), and
   non-pure-gauge `SpineGauge.holonomy = (1 : Real.Angle) ≠ 0` around `0 → 1 → 2 → 0`. -/
theorem curved_4d_spin4_simplex_projector_fermion_invariants :
    (∀ (r φ : ℝ) (e_ij e_ji : Fin 4 → ℝ)
        (U : Matrix (Fin 4) (Fin 4) ℂ) (R : Matrix (Fin 4) (Fin 4) ℝ),
      IsSpin4Link U R → normSq4 e_ij = 1 → R.mulVec e_ji = -e_ij →
      H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) =
        ((r ^ 2 - 16 / 25 : ℝ) : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ) ∧
      (0 < r → (H_curved r e_ij U φ * H_curved r e_ji Uᴴ (-φ) = 0 ↔ r = 4 / 5)) ∧
      gamma5 * (H_curved (4 / 5) e_ij U φ)ᴴ * gamma5 = H_curved (4 / 5) e_ji Uᴴ (-φ)) ∧
    (∀ {ι : Type} [Fintype ι] [DecidableEq ι] (G : CurvedDualGraphData ι),
      Gamma5_global ι * (D_curved G)ᴴ * Gamma5_global ι = D_curved G ∧
      (Q_curved G)ᴴ = Q_curved G ∧
      (Q_curved G * Q_curved G).PosSemidef ∧
      (∀ θ : ι → ℝ,
        D_curved (u1GaugeTransform G θ) = u1GaugeOp θ * D_curved G * (u1GaugeOp θ)ᴴ ∧
        (Q_curved (u1GaugeTransform G θ) * Q_curved (u1GaugeTransform G θ)).det =
          (Q_curved G * Q_curved G).det) ∧
      (∀ (g : ι → Matrix (Fin 4) (Fin 4) ℂ) (O : ι → Matrix (Fin 4) (Fin 4) ℝ)
          (hg : ∀ i, IsSpin4Link (g i) (O i)),
        D_curved (spin4FrameTransform G g O hg) =
          spin4FrameOp g * D_curved G * (spin4FrameOp g)ᴴ ∧
        (Q_curved (spin4FrameTransform G g O hg) * Q_curved (spin4FrameTransform G g O hg)).det =
          (Q_curved G * Q_curved G).det)) ∧
    (∀ {n : ℕ} (G : CurvedDualGraphData (Fin n)) (θ : Fin n → ℝ),
      u1TwistOf (u1GaugeTransform G θ) =
        gaugeTwist (fun i => (θ i : Real.Angle)) (u1TwistOf G) ∧
      (∀ (v : ℕ → Fin n) (m : ℕ), v m = v 0 →
        holonomy (u1TwistOf (u1GaugeTransform G θ)) v m = holonomy (u1TwistOf G) v m)) ∧
    ((∀ θ : ℝ, IsSpin4Link (spin01 θ) (rot01 θ)) ∧
      spin01 (Real.pi / 2) ≠ 1 ∧
      (∀ i j : Fin 6, curvedBoundarySimplex5Witness.adj i j ↔
        boundarySimplex5.dualAdj (Finset.univ.erase i) (Finset.univ.erase j)) ∧
      (Q_curved curvedBoundarySimplex5Witness)ᴴ = Q_curved curvedBoundarySimplex5Witness ∧
      (Q_curved curvedBoundarySimplex5Witness * Q_curved curvedBoundarySimplex5Witness).PosSemidef ∧
      H_curved (4 / 5)
        (curvedBoundarySimplex5Witness.e 0 1)
        (curvedBoundarySimplex5Witness.U 0 1)
        (curvedBoundarySimplex5Witness.φ 0 1) *
      H_curved (4 / 5)
        (curvedBoundarySimplex5Witness.e 1 0)
        (curvedBoundarySimplex5Witness.U 1 0)
        (curvedBoundarySimplex5Witness.φ 1 0) = 0 ∧
      curvedBoundarySimplex5Witness.U 0 1 * curvedBoundarySimplex5Witness.U 1 2 *
        curvedBoundarySimplex5Witness.U 2 0 = spin01 (Real.pi / 2) ∧
      curvedBoundarySimplex5Witness.U 0 1 * curvedBoundarySimplex5Witness.U 1 2 *
        curvedBoundarySimplex5Witness.U 2 0 ≠ 1 ∧
      curvedBoundarySimplex5Witness.R 0 1 * curvedBoundarySimplex5Witness.R 1 2 *
        curvedBoundarySimplex5Witness.R 2 0 = rot01 (Real.pi / 2) ∧
      curvedBoundarySimplex5Witness.R 0 1 * curvedBoundarySimplex5Witness.R 1 2 *
        curvedBoundarySimplex5Witness.R 2 0 ≠ 1 ∧
      holonomy (u1TwistOf curvedBoundarySimplex5Witness) triWalk012 3 = ((1 : ℝ) : Real.Angle) ∧
      holonomy (u1TwistOf curvedBoundarySimplex5Witness) triWalk012 3 ≠ 0) := by
  refine ⟨fun r φ e_ij e_ji U R hS he hrec =>
    ⟨(curved_simplex_nonbacktracking_iff hS he hrec).1,
     (curved_simplex_nonbacktracking_iff hS he hrec).2.2,
     curved_hopping_gamma5_hermitian hS he hrec⟩, ?_,
    fun G θ => u1TwistOf_gaugeTransform G θ, ?_⟩
  · intro ι _ _ G
    have hG := curved_dirac_gamma5_hermitian G
    refine ⟨hG.2.2.1, hG.2.2.2.1, hG.2.2.2.2,
      fun θ => let hu := curved_dirac_u1_gauge_covariant G θ; ⟨hu.2.2.2.1, hu.2.2.2.2.2⟩,
      fun g O hg => let hs := curved_dirac_spin4_frame_covariant G g O hg; ⟨hs.2.2.2.1, hs.2.2.2.2.2⟩⟩
  · have hW := curved_dirac_gamma5_hermitian curvedBoundarySimplex5Witness
    have h01 : curvedBoundarySimplex5Witness.adj 0 1 := by
      show (0 : Fin 6) ≠ 1
      norm_num
    have hnb := (curved_simplex_nonbacktracking_iff (r := 4 / 5)
      (φ := curvedBoundarySimplex5Witness.φ 0 1)
      (curvedBoundarySimplex5Witness.spin4 0 1 h01)
      (curvedBoundarySimplex5Witness.e_unit 0 1 h01)
      (curvedBoundarySimplex5Witness.e_recip 0 1 h01)).2.1.mpr (Or.inl rfl)
    rw [← curvedBoundarySimplex5Witness.U_recip 0 1 h01,
      ← curvedBoundarySimplex5Witness.φ_recip 0 1 h01] at hnb
    obtain ⟨hU, hUne, hR, hRne, _, hhol, hholne⟩ := curvedBoundarySimplex5Witness_holonomies
    exact ⟨spin01_isSpin4Link, spin01_pi_div_two_ne_one,
      curvedBoundarySimplex5Witness_iso_boundarySimplex5,
      hW.2.2.2.1, hW.2.2.2.2, hnb, hU, hUne, hR, hRne, hhol, hholne⟩

end

end Curved4DSpin4SimplexProjector

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_four_dim_pseudomanifold_dehn_sommerville_and_pachner_invariants : NodeMeta :=
  { decl := ``four_dim_pseudomanifold_dehn_sommerville_and_pachner_invariants,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: finite closed 4D combinatorial pseudomanifold ClosedSimplicial4Manifold V (5-vertex 4-simplices, exact 2-simplex incidence on every 3-face), canonical 4-sphere witness boundarySimplex5 (∂Δ⁵ ≅ S⁴ on Fin 6), integer FVector4 with euler4 / ds1 / ds2, and all five 4D bistellar Pachner4Move f-vector transitions (m15, m51, m24, m42, m33)",
      "SCOPE: certifies exact 5-valent dual-graph regularity (dual_graph_five_regular), Dehn–Sommerville 5 N₄ = 2 N₃ and triangle-incidence sum ∑ q_t = 10 N₄ by Finset.sum double-counting, concrete ∂Δ⁵ ≅ S⁴ invariants (N₀=6, N₁=15, N₂=20, N₃=15, N₄=6, χ=2, hingeOrder=3, K₆ dual graph), exact N₂ = 2 N₀ + 2 N₄ - 2 χ, and preservation + inverse cancellation across arbitrary finite sequences of all five 4D Pachner f-vector moves. HARD BOUNDARY: finite combinatorial identities and f-vector transition arithmetic only (applyPachner does NOT formalize geometric simplicial surgery on ClosedSimplicial4Manifold, PL-homeomorphism ergodicity / Pachner's theorem, or dynamical Monte Carlo triangulation chains)"
    ],
    title := "PART 1 (MOD 48) — EXACT 4D COMBINATORIAL PSEUDOMANIFOLDS, 5-VALENT DUAL-GRAPH REGULARITY, DEHN–SOMMERVILLE RELATIONS & ALL FIVE 4D PACHNER MOVES: proves exact 5-regularity of the dual graph, 5 N₄ = 2 N₃, ∑ q_t = 10 N₄, canonical ∂Δ⁵ ≅ S⁴ witness (K₆ dual graph), N₂ = 2 N₀ + 2 N₄ - 2 χ, and invariance + invertibility across all five 4D Pachner f-vector moves",
    paper := "Foundation/Rung2_Matter_3D/FourDimPachnerInvariantsAndCapitalAntiCollapse.lean (Module 48, Part 1; EXP-LP-045/046)" }

def node_four_dim_regge_dihedral_frustration_and_flat_ratio : NodeMeta :=
  { decl := ``four_dim_regge_dihedral_frustration_and_flat_ratio,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod47.{dot4, simplexUnit4, simplexUnit4_geometry}",
      "MODEL: regular Euclidean 4-simplex interior dihedral angle theta4 = arccos(1/4) from Mod47.simplexUnit4 outward facet normals (u_a · u_b = -1/4 for a ≠ b) and equilateral 4D Regge hinge deficit reggeDeficit4 q = 2π - q θ₄",
      "SCOPE: certifies theta4 ∈ (1.318, 1.319), 4 θ₄ < 2π < 5 θ₄, exact integer Regge frustration (∀ q : ℕ, reggeDeficit4 q ≠ 0; positive curvature for q ≤ 4, negative for 5 ≤ q), exact linear EDT total Regge action ∑ ε_t = 2π N₂ - 10 θ₄ N₄ on any ClosedSimplicial4Manifold, zero-average-deficit biconditional N₂ / N₄ = 5 θ₄ / π ∈ (2.097, 2.099), and strictly positive curvature 40π - 60 θ₄ > 0 on ∂Δ⁵ ≅ S⁴. HARD BOUNDARY: exact equilateral simplex geometry and finite linear Regge identities only; non-perturbative 4D continuum limit (d_S → 4.00 without causal foliation) remains open"
    ],
    title := "PART 2 (MOD 48) — EXACT 4D EQUILATERAL SIMPLEX DIHEDRAL ANGLE θ₄ = arccos(1/4), INTEGER REGGE CURVATURE FRUSTRATION & FLAT-MANIFOLD RATIO N₂/N₄ = 5 θ₄/π ∈ (2.097, 2.099): proves θ₄ from Mod47.simplexUnit4, 4 θ₄ < 2π < 5 θ₄, ∀ q, ε(q) ≠ 0, exact linear EDT sum 2π N₂ - 10 θ₄ N₄, and positive total curvature witness on ∂Δ⁵ ≅ S⁴",
    paper := "Foundation/Rung2_Matter_3D/FourDimPachnerInvariantsAndCapitalAntiCollapse.lean (Module 48, Part 2; EXP-LP-045/046)" }

def node_coherence_capital_hub_collapse_and_clr_hinge_window : NodeMeta :=
  { decl := ``coherence_capital_hub_collapse_and_clr_hinge_window,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, capital_both_required, Spine.clr}, Foundation.Bessel.{R0, I0_pos, I1_pos, continuous_R0}, Mod34.clrBondEnergy_hasDerivAt, and Mod47.{F_Bessel, F_Bessel_eq, F_Bessel_eq_capital, clr_supercritical_ordered_equilibrium_exists}",
      "MODEL: vertex-degree participation ratio prVert d = (∑ dᵢ)² / (N ∑ dᵢ²), extensive triangulation Coherence Capital triangulationCapital I_phi d = capital I_phi (prVert d), and 4D Regge hinge gain profile rEffHinge rInf q = rInf (1 + cos(reggeDeficit4 q)) / 2 at zero-knob attractor rInf = 67/10",
      "SCOPE: proves 1/N ≤ prVert d ≤ 1, prVert d = 1 ↔ uniform degree, singular-hub collapse prVert d ≤ 1 / (N f²) forcing -log(I_phi * prVert d) ≥ log(N f²), strict sublinearity R₀(K) < K/2 (for all K > 0), subcritical Spine.clr melted-state uniqueness (r_eff ≤ 4 ⟹ K* = 0, capital = 0) vs supercritical positive capital (r_eff > 4 ⟹ ∃ K* > 0, capital > 0), exact rational Chebyshev hinge-order separation at rInf = 67/10 (near-flat q ∈ {4, 5} ordered vs polymer neck q = 3 and crumpled spines q ∈ {6, 7, 8} melted), AND honest 2π-periodicity wrap-around counter-witness rEffHinge (67 / 10) 9 = 24187 / 4096 > 4 (showing high-order q ≥ 9 spine suppression relies on the global prVert hub penalty or a non-periodic deficit profile, not cosine-wrapped single-hinge melting alone). HARD BOUNDARY: exact algebraic/single-hinge CLR and participation-ratio bounds only; does NOT prove global thermodynamic phase-diagram convergence or non-perturbative 4D continuum limit (d_S → 4.00 without causal foliation remains open)"
    ],
    title := "PART 3 (MOD 48) — EXACT COHERENCE CAPITAL & SPINE.CLR HUB-VS-POLYMER ANTI-COLLAPSE THEOREMS: proves 1/N ≤ prVert ≤ 1, singular-hub collapse ≤ 1/(N f²) with logarithmic log-penalty divergence, R₀(K) < K/2 subcritical melted uniqueness vs supercritical ordered capital > 0, exact Chebyshev rational hinge separation (q ∈ {4, 5} ordered vs q ∈ {3, 6, 7, 8} melted at r_∞ = 67/10), and honest cosine wrap-around counter-witness at q = 9 (24187/4096 > 4)",
    paper := "Foundation/Rung2_Matter_3D/FourDimPachnerInvariantsAndCapitalAntiCollapse.lean (Module 48, Part 3; EXP-LP-045/046)" }

def node_curved_4d_spin4_simplex_projector_fermion_invariants : NodeMeta :=
  { decl := ``curved_4d_spin4_simplex_projector_fermion_invariants,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.SpineGauge.{Twist, gaugeTwist, pureGauge, holonomy, holonomy_gaugeTwist}, and Mod47.{dot4, normSq4, normSq4_neg, gammaE, gamma5, gammaE_clifford_algebra, gammaDot, simplexHop, simplexHop_backtrack_product_and_uniqueness, simplexHop_r45_projector_properties}",
      "MODEL: curved 4D Spin^c(4) link transport IsSpin4Link U R (allowing a global scalar U(1) phase, strictly generalizing Spin(4), while spin01 θ lies strictly in Spin(4)), curved simplex-projector hopping block H_curved r e U φ = e^{i φ} (simplexHop r e * U), global dual-graph Dirac operator D_curved G and Hermitianized Q_curved G = Γ₅ D_curved G on arbitrary finite symmetric graphs ι, Rung-0 SpineGauge.Twist lift u1TwistOf G, explicit Spin(4) rotation witness spin01 θ / rot01 θ, and curved K₆ dual-graph witness curvedBoundarySimplex5Witness (minimal unit-normal algebraic witness with collinear normals at vertex 0, formally isomorphic to boundarySimplex5.dualAdj on ∂Δ⁵ ≅ S⁴)",
      "SCOPE: certifies exact curved-4D non-backtracking product (r² - 16/25) I₄ and r = 4/5 uniqueness + γ₅-Hermiticity on arbitrary curved Spin^c(4) × U(1) links, global Γ₅-Hermiticity, Qᴴ = Q, (Q * Q).PosSemidef, exact local U(1) gauge covariance + 1-loop det(Q' Q') = det(Q Q) rooted directly to SpineGauge.gaugeTwist and SpineGauge.holonomy invariance on Fin n, exact local Spin^c(4) frame-rotation covariance + det(Q' Q') = det(Q Q), non-trivial Spin(4) witness spin01 (π/2) ≠ 1, formal isomorphism curvedBoundarySimplex5Witness.adj ↔ boundarySimplex5.dualAdj, non-trivial triangle Spin(4) & SO(4) holonomies (= spin01 (π/2) ≠ 1, = rot01 (π/2) ≠ 1), and non-pure-gauge SpineGauge.holonomy = (1 : Real.Angle) ≠ 0 around 0 → 1 → 2 → 0. HARD BOUNDARY: exact finite-graph curved fermion operator algebra, SpineGauge twist/holonomy rooting, and 1-loop determinant gauge invariance only; does NOT prove infinite-volume reflection positivity on arbitrary curved triangulations or continuum Einstein–Maxwell / Dirac convergence"
    ],
    title := "PART 4 (MOD 48) — EXACT CURVED-4D Spin(4)/Spin^c(4) × U(1) & r = 4/5 SIMPLEX-PROJECTOR FERMION ALGEBRA ON ARBITRARY 5-VALENT DUAL GRAPHS (SPINEGAUGE-ROOTED): proves unique r = 4/5 curved non-backtracking & γ₅-Hermiticity, global Γ₅-Hermiticity & PosSemidef Q², local U(1) & Spin^c(4) frame covariance with 1-loop det(Q²)-invariance rooted to SpineGauge.{Twist, gaugeTwist, holonomy}, formal K₆ isomorphism to ∂Δ⁵ ≅ S⁴, and non-flat Spin(4)/SO(4) + non-pure-gauge SpineGauge triangle holonomies",
    paper := "Foundation/Rung2_Matter_3D/FourDimPachnerInvariantsAndCapitalAntiCollapse.lean (Module 48, Part 4; EXP-LP-045/046)" }

end RegisteredNodes

end Foundation.Rung2.FourDimPachnerInvariantsAndCapitalAntiCollapse
