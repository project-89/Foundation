/-
Rung 2 (matter / 3D) — 4D `4-DIAMOND` ROOT-HYPERPLANE REFLECTION GEOMETRY (`Θ_{01} = swap(0, 1) ∈ S₅`,
`H₄ = Π_{01} ⊕ ℝ · u_{01}`, `finrank = 3 + 1`, EXACT `30 = 3 + (3 + 6) + 18` CHAIR-HEXAGON
REFLECTION & STRADDLING CLASSIFICATION), ABSTRACT FINITE-STATE OSTERWALDER–SCHRADER REFLECTION
POSITIVITY (REAL & COMPLEX OBSERVABLES, SELF-CONJUGATE COMPLEX COUPLINGS, NEGATIVE-COUPLING
COUNTEREXAMPLE, & NONNEGATIVE TRANSFER-MATRIX SPECTRUM), EXACT SM REPRESENTATION-SPLIT LINEAR
SYSTEM (`det = 9/5`, `w = (30.10, 22.87, 8.12)`, POSITIVE CONE & HIERARCHY), AND EXACT NON-SUSY 5D
`B`-RATIO NO-GO (`N_H ≤ 7 < 8`, MEDIANT 4D+5D RUNNING OBSTRUCTION, & 5D MSSM `5/6` CONTRAST)
(Module 45).

Directly builds on:
- `Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions` (Module 43: `sumY2_1gen`,
  `sumT2_1gen`, `sumT3_1gen`, and `sm_one_gen_dynkin_universality` tied into Part 3's row sums);
- `Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit` (Module 44: directly reuses
  `H4Submodule`, `permMat5`, `permMat5_properties`, `permH4`, `bond4Z`, `bond4R`,
  `four_simplex_geometry_and_isotropy`, `unorientedChairHex4`, `chairHex4VertexZ`,
  `chairHex4VertexSet`, `chairHex4_reversal_same_vertex_set`, `four_diamond_chair_hexagon_combinatorics`,
  `casimirSM`, `dynkinWeyl1GenSM`, `dynkinHiggsSM`, `b1_SM`, `b2_SM`, `b3_SM`, `bKK_gauge`, and
  `sm_and_5d_kk_gauge_beta_identities`).

HONEST EPISTEMIC SCOPE (100% explicit — no overclaiming):
- Every theorem below is an exact algebraic, linear-algebraic, combinatorial, or real-analytic
  theorem about the stated mathematical structures (`root := .mathematics`).
- Part 1 proves exact reflection geometry of `Θ_{01} = permH4 (Equiv.swap 0 1)` on the 4D zero-sum
  hyperplane `H₄ ⊂ ℝ⁵` (involutivity, Euclidean orthogonality on `ℝ⁵` and `H₄`, exact orthogonal
  direct-sum decomposition `H₄ = Π_{01} ⊕ ℝ · u_{01}` with `u_{01} = bond4R 0 - bond4R 1 = (5,-5,0,0,0)`,
  `Module.finrank ℝ Π_{01} = 3`, `Module.finrank ℝ (ℝ · u_{01}) = 1`, swapping `bond4R 0 ↔ bond4R 1`
  and fixing `bond4R 2, 3, 4 ∈ Π_{01}`), and proves the exact disjoint classification of all `30`
  canonical unoriented chair hexagons `unorientedChairHex4` incident to `0 ∈ Π_{01}` under `Θ_{01}`:
  `3` strictly in-plane (`{2, 3, 4}`, pointwise fixed), `9` two-bond crossing splitting into `3`
  self-conjugate reflection-symmetric hexagons `(0, c, 1)` (where `swap(0, 1)` acts as exact
  orientation reversal `(a, b, c) ↦ (c, b, a)`) plus `6` asymmetric reflection-paired hexagons
  `(0, 1, c) ↔ (1, 0, c)` (`3` pairs with distinct 6-vertex sets), and `18` single-bond half-plane
  hexagons (`9` pairs swapping `0`-type ↔ `1`-type), together with the exact straddling equivalence:
  a chair hexagon visits both strict half-spaces `{height01Z > 0}` and `{height01Z < 0}` iff it is
  one of the `3` self-conjugate crossing hexagons. It does NOT construct an infinite-volume 4D
  lattice gauge measure or prove continuum Osterwalder–Schrader axioms on `ℝ⁴`.
- Part 2 proves for ANY finite half-space state space `Ω` (`[Fintype Ω]`) and finite Gibbs weight
  `W(x₊, x₋) = p(x₊) p(x₋) exp(∑_{k : Fin m} c_k A_k(x₊) A_k(x₋))` with `p ≥ 0` and `c_k ≥ 0`:
  (a) every integer power `(∑_k c_k A_k(x) A_k(y))^n` is positive semidefinite via Schur-product
  induction, (b) `exp(∑_k c_k A_k(x) A_k(y))` is positive semidefinite via `HasSum.nonneg`,
  (c) exact Osterwalder–Schrader reflection positivity holds for ALL real observables `F : Ω → ℝ`
  (raw and partition-normalized) and ALL complex observables `F : Ω → ℂ` (imaginary part `= 0`,
  real part `≥ 0`), plus the immediate extension to complex self-conjugate couplings
  `exp(∑_k c_k Re(B_k(x₊)^* B_k(x₋)))`, (d) an explicit sharp counterexample on `Ω = Fin 2` with
  `c = -1 < 0` yielding `2(e⁻¹ - e) < 0` (proving `c_k ≥ 0` is necessary), and (e) the exact
  transfer-matrix spectral corollary that every real symmetric PSD matrix (in particular the finite
  Gibbs transfer matrix `T_{ij} = W(i, j)` on `Fin n`) is `PosSemidef` with all spectral-theorem
  and eigenpair real eigenvalues `≥ 0` (no negative-norm ghost states). It does NOT prove infinite-
  volume thermodynamic limits, cluster decomposition, or Wick-rotated Minkowski Wightman fields.
- Part 3 constructs the exact `3 × 3` rational 1-generation SM representation-split Dynkin matrix
  `repSplitMatrix` for `(Q_L, u_R^c ⊕ d_R^c, L_L ⊕ e_R^c)` against `(U(1)_Y, SU(2)_L, SU(3)_c)`,
  verifies all 9 entries from raw SM quantum numbers and proves row sums equal Module 44's
  `dynkinWeyl1GenSM i = 2`, proves `det = 9/5 ≠ 0` with exact rational inverse `repSplitInv`,
  proves the uniform-coupling equivalence `repSplitMap wQ wud wLe = (a, a, a) ↔ wQ = wud = wLe ∧ a = 2 wQ`,
  characterizes the exact strictly-positive bulk-weight cone and hierarchy cone in `(a₁, a₂, a₃)`-space,
  and evaluates exact rational solutions at the 2-loop SM Planck inputs `(33.1867, 49.2009, 52.9689)`:
  `wQ = 5417191/180000 ≈ 30.10`, `wud = 4117211/180000 ≈ 22.87`, `wLe = 486917/60000 ≈ 8.12`, with
  `wQ > wud > wLe > 0` and `wQ / wLe > 37 / 10`. It does NOT derive dynamical bulk localization
  profiles or 2-loop Planck running values from lattice simulations.
- Part 4 proves for `nH : ℕ` bulk Higgs doublets on top of Module 44's pure-gauge 5D KK beta
  coefficients `bKK_gauge (casimirSM i) = (0, -7, -21/2)` that:
  (a) `bKK_total nH i = bKK_gauge (casimirSM i) + (1/3) nH · dynkinHiggsSM i`,
  (b) `B_KK_ratio nH = 5(21 + nH) / (2(105 - nH))` unconditionally (with strictly positive
  denominator for `nH < 105`), evaluating to `1/2` at `nH = 0` and `55/104` at `nH = 1`,
  (c) `B_KK_ratio` is strictly increasing on `nH < 105` with exact increment identity,
  (d) **Exact `EXP-LP-040` Non-SUSY 5D `B`-Ratio No-Go:** for EVERY `nH ≤ 7`,
  `B_KK_ratio nH ≤ 5/7 < 7172/10000` AND every positive 4D SM + 5D KK running mediant trajectory
  (even with arbitrary universal bulk-fermion shifts `Δb₄, Δb_KK`) stays strictly below `7172/10000`,
  while `nH = 8` crosses with `B_KK_ratio 8 = 145/194 > 7172/10000` (exact threshold `8 ≤ nH` for
  `nH < 105`), contrasted against 5D MSSM DDG (`(3/5, -3, -6)`) giving `B_KK_MSSM = 5/6 > 7172/10000`.
  It does NOT evaluate threshold corrections, 2-loop KK beta functions, or proton-decay bounds.

WHAT IS PROVEN (4 parts, 4 registered Rung-2 `NodeMeta` records; `0 sorry`, `0 axiom`,
`0 native_decide`, `0 set_option`, `0` global instances; strictly standard Lean axioms
`[propext, Classical.choice, Quot.sound]`; all `root := .mathematics`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.AnomalyLedgerHoppingHexagonAndValleyObstructions
import Foundation.Rung2_Matter_3D.FourDiamondA4Su5AndRouteDPrimeGaugeSplit

namespace Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification

open Foundation.Meta
open Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions
open Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit
open scoped Matrix

/-! ## Part 1 — Exact `4-Diamond` Root-Hyperplane Reflection `Θ_{01} = swap(0, 1) ∈ S₅` Geometry & Chair-Hexagon Classification -/

section FourDiamondReflectionGeometryAndChairHexagons

/-- Root-hyperplane transposition `swap(0, 1) ∈ S₅`. -/
def refl01 : Equiv.Perm (Fin 5) := Equiv.swap 0 1

/-- Linear reflection operator `Θ_{01} := permH4 (swap 0 1) : H₄ →ₗ[ℝ] H₄` on 4D zero-sum spacetime. -/
def theta01 : H4Submodule →ₗ[ℝ] H4Submodule := permH4 refl01

private lemma refl01_inv_eq : refl01⁻¹ = refl01 := Equiv.swap_inv 0 1

private lemma refl01_eval :
    refl01 0 = 1 ∧ refl01 1 = 0 ∧ refl01 2 = 2 ∧ refl01 3 = 3 ∧ refl01 4 = 4 := by
  decide

private lemma theta01_val_apply (v : H4Submodule) (i : Fin 5) :
    (theta01 v).1 i = v.1 (refl01 i) := by
  change (permMat5 refl01).mulVec v.1 i = v.1 (refl01 i)
  rw [(permMat5_properties refl01).1 v.1 i, refl01_inv_eq]

/-- **Exact Involutivity of `Θ_{01}` on `H₄`:** `Θ_{01} ∘ Θ_{01} = id`. -/
theorem theta01_involutive :
    theta01.comp theta01 = LinearMap.id ∧
    ∀ v : H4Submodule, theta01 (theta01 v) = v := by
  have hpt : ∀ v : H4Submodule, theta01 (theta01 v) = v := by
    intro v
    apply Subtype.ext
    funext i
    rw [theta01_val_apply, theta01_val_apply]
    simp [refl01]
  refine ⟨?_, hpt⟩
  ext v i
  exact congrFun (congrArg Subtype.val (hpt v)) i

/-- **Exact Euclidean Orthogonality of `Θ_{01}`:** preserves the standard Euclidean inner product
on all of `ℝ⁵` and hence on 4D spacetime `H₄`. -/
theorem theta01_orthogonal :
    (∀ u v : Fin 5 → ℝ,
      (∑ i : Fin 5, (permMat5 refl01).mulVec u i * (permMat5 refl01).mulVec v i) =
        ∑ i : Fin 5, u i * v i) ∧
    (∀ u v : H4Submodule,
      (∑ i : Fin 5, (theta01 u).1 i * (theta01 v).1 i) =
        ∑ i : Fin 5, u.1 i * v.1 i) := by
  have hR5 : ∀ u v : Fin 5 → ℝ,
      (∑ i : Fin 5, (permMat5 refl01).mulVec u i * (permMat5 refl01).mulVec v i) =
        ∑ i : Fin 5, u i * v i := by
    intro u v
    have hact := (permMat5_properties refl01).1
    simp_rw [hact, refl01_inv_eq]
    exact Equiv.sum_comp refl01 (fun i => u i * v i)
  refine ⟨hR5, fun u v => ?_⟩
  exact hR5 u.1 v.1

/-- Raw `ℝ⁵` vector of the Euclidean-time root axis `u_{01} = bond4R 0 - bond4R 1 = (5, -5, 0, 0, 0)`. -/
def u01Vec : Fin 5 → ℝ := fun i => bond4R 0 i - bond4R 1 i

/-- Euclidean-time root-axis vector `u_{01} = bond4R 0 - bond4R 1 ∈ H₄`. -/
def u01 : H4Submodule :=
  ⟨u01Vec, H4Submodule.sub_mem (four_simplex_geometry_and_isotropy.1 0)
    (four_simplex_geometry_and_isotropy.1 1)⟩

/-- Fixed-point 3D spatial reflection hyperplane `Π_{01} = { v ∈ H₄ | Θ_{01} v = v }`. -/
def Pi01 : Submodule ℝ H4Submodule where
  carrier := { v : H4Submodule | theta01 v = v }
  add_mem' := by
    intro u v hu hv
    show theta01 (u + v) = u + v
    rw [map_add, hu, hv]
  zero_mem' := by
    show theta01 0 = 0
    exact map_zero theta01
  smul_mem' := by
    intro c v hv
    show theta01 (c • v) = c • v
    rw [map_smul, hv]

/-- 1D Euclidean-time axis `ℝ · u_{01} ⊂ H₄` (the `-1` eigenspace of `Θ_{01}`). -/
def timeAxis01 : Submodule ℝ H4Submodule := Submodule.span ℝ {u01}

private lemma u01_eq_vec : u01.1 = ![(5 : ℝ), -5, 0, 0, 0] := by
  funext i
  fin_cases i <;> simp [u01, u01Vec, bond4R, bond4Z] <;> norm_num

private lemma mem_Pi01_iff_eq01 (v : H4Submodule) : v ∈ Pi01 ↔ v.1 0 = v.1 1 := by
  constructor
  · intro hv
    have h0 := congrFun (congrArg Subtype.val hv) 0
    rw [theta01_val_apply] at h0
    simpa [refl01] using h0.symm
  · intro h01
    apply Subtype.ext
    funext i
    rw [theta01_val_apply]
    fin_cases i
    · simpa [refl01_eval] using h01.symm
    · simpa [refl01_eval] using h01
    · simp [refl01_eval]
    · simp [refl01_eval]
    · simp [refl01_eval]

/-- Explicit linear equivalence `Π_{01} ≃ₗ[ℝ] (Fin 3 → ℝ)` sending `v ↦ (v₂, v₃, v₄)`, certifying
`Module.finrank ℝ Pi01 = 3` (exact 3D Euclidean spatial slice). -/
noncomputable def pi01EquivFin3 : Pi01 ≃ₗ[ℝ] (Fin 3 → ℝ) where
  toFun v := ![v.1.1 2, v.1.1 3, v.1.1 4]
  map_add' u v := by
    funext k; fin_cases k <;> simp
  map_smul' c v := by
    funext k; fin_cases k <;> simp
  invFun c :=
    ⟨⟨![-(c 0 + c 1 + c 2) / 2, -(c 0 + c 1 + c 2) / 2, c 0, c 1, c 2], by
      show (∑ i : Fin 5, (![-(c 0 + c 1 + c 2) / 2, -(c 0 + c 1 + c 2) / 2,
        c 0, c 1, c 2] : Fin 5 → ℝ) i) = 0
      simp [Fin.sum_univ_five]; ring⟩, by
      rw [mem_Pi01_iff_eq01]; simp⟩
  left_inv v := by
    apply Subtype.ext
    apply Subtype.ext
    have h01 : v.1.1 0 = v.1.1 1 := (mem_Pi01_iff_eq01 v.1).mp v.2
    have hsum : (∑ i : Fin 5, v.1.1 i) = 0 := v.1.2
    rw [Fin.sum_univ_five] at hsum
    funext i
    fin_cases i <;> simp <;> linarith
  right_inv c := by
    funext k; fin_cases k <;> simp

/-- **Exact Eigenspace Split `H₄ = Π_{01} ⊕ ℝ · u_{01}` (`3 + 1 = 4`) & Bond Reflection Action:**
1. `u_{01} = bond4R 0 - bond4R 1 = (5, -5, 0, 0, 0) ∈ H₄` is nonzero, has `‖u_{01}‖² = 50`, and
   satisfies `Θ_{01} u_{01} = -u_{01}` (1D Euclidean-time axis);
2. `v ∈ Π_{01} ↔ v 0 = v 1 ↔ v · u_{01} = 0`, and **`Module.finrank ℝ Pi01 = 3`** (3D space);
3. `v ∈ timeAxis01 ↔ Θ_{01} v = -v`, and **`Module.finrank ℝ timeAxis01 = 1`**;
4. Exact orthogonal direct sum `IsCompl Pi01 timeAxis01` with unique decomposition
   `v = v_s + t • u_{01}` (`v_s ∈ Π_{01}, t ∈ ℝ`);
5. On the 5 `4-diamond` bonds: `Θ_{01}` swaps `bond4R 0 ↔ bond4R 1` and fixes `bond4R 2, 3, 4 ∈ Π_{01}`. -/
theorem theta01_eigenspace_split :
    (u01.1 = ![(5 : ℝ), -5, 0, 0, 0] ∧ u01 ≠ 0 ∧ theta01 u01 = -u01 ∧
      (∑ i : Fin 5, u01.1 i * u01.1 i) = 50) ∧
    ((∀ v : H4Submodule, v ∈ Pi01 ↔ v.1 0 = v.1 1) ∧
      (∀ v : H4Submodule, v ∈ Pi01 ↔ (∑ i : Fin 5, v.1 i * u01.1 i) = 0) ∧
      Module.finrank ℝ Pi01 = 3) ∧
    ((∀ v : H4Submodule, v ∈ timeAxis01 ↔ theta01 v = -v) ∧
      Module.finrank ℝ timeAxis01 = 1) ∧
    (IsCompl Pi01 timeAxis01 ∧
      ∀ v : H4Submodule, ∃! p : Pi01 × ℝ, v = p.1.1 + p.2 • u01) ∧
    (theta01 ⟨bond4R 0, four_simplex_geometry_and_isotropy.1 0⟩ =
        ⟨bond4R 1, four_simplex_geometry_and_isotropy.1 1⟩ ∧
      theta01 ⟨bond4R 1, four_simplex_geometry_and_isotropy.1 1⟩ =
        ⟨bond4R 0, four_simplex_geometry_and_isotropy.1 0⟩ ∧
      ∀ c : Fin 5, c ≠ 0 → c ≠ 1 →
        ⟨bond4R c, four_simplex_geometry_and_isotropy.1 c⟩ ∈ Pi01) := by
  have hu_ne : u01 ≠ 0 := by
    intro h
    have h0 := congrFun (congrArg Subtype.val h) 0
    rw [u01_eq_vec] at h0
    simp at h0
  have hu_eig : theta01 u01 = -u01 := by
    apply Subtype.ext
    funext i
    rw [theta01_val_apply, Submodule.coe_neg, Pi.neg_apply, u01_eq_vec]
    fin_cases i <;> simp [refl01_eval]
  have hu_norm : (∑ i : Fin 5, u01.1 i * u01.1 i) = 50 := by
    rw [u01_eq_vec]
    simp [Fin.sum_univ_five]
    norm_num
  have hpi_orth : ∀ v : H4Submodule, v ∈ Pi01 ↔ (∑ i : Fin 5, v.1 i * u01.1 i) = 0 := by
    intro v
    rw [mem_Pi01_iff_eq01, u01_eq_vec]
    simp [Fin.sum_univ_five]
    constructor <;> intro h <;> linarith
  have hpi_dim : Module.finrank ℝ Pi01 = 3 := by
    rw [LinearEquiv.finrank_eq pi01EquivFin3, Module.finrank_fin_fun]
  have htime_iff : ∀ v : H4Submodule, v ∈ timeAxis01 ↔ theta01 v = -v := by
    intro v
    rw [timeAxis01, Submodule.mem_span_singleton]
    constructor
    · rintro ⟨t, rfl⟩
      rw [map_smul, hu_eig, smul_neg]
    · intro hv
      refine ⟨(v.1 0 - v.1 1) / 10, ?_⟩
      apply Subtype.ext
      funext i
      have hi := congrFun (congrArg Subtype.val hv) i
      rw [theta01_val_apply, Submodule.coe_neg, Pi.neg_apply] at hi
      rw [Submodule.coe_smul, Pi.smul_apply, smul_eq_mul, u01_eq_vec]
      fin_cases i <;> simp [refl01_eval] at hi ⊢ <;> linarith
  have htime_dim : Module.finrank ℝ timeAxis01 = 1 :=
    finrank_span_singleton hu_ne
  have hdecomp : ∀ v : H4Submodule, ∃! p : Pi01 × ℝ, v = p.1.1 + p.2 • u01 := by
    intro v
    let vs : H4Submodule := (1 / 2 : ℝ) • (v + theta01 v)
    have hvs_mem : vs ∈ Pi01 := by
      show theta01 vs = vs
      simp only [vs, map_smul, map_add, theta01_involutive.2 v, add_comm]
    let t : ℝ := (v.1 0 - v.1 1) / 10
    have hv_eq : v = vs + t • u01 := by
      apply Subtype.ext
      funext i
      rw [Submodule.coe_add, Pi.add_apply, Submodule.coe_smul, Pi.smul_apply, smul_eq_mul,
        Submodule.coe_smul, Pi.smul_apply, smul_eq_mul, Submodule.coe_add, Pi.add_apply,
        theta01_val_apply, u01_eq_vec]
      fin_cases i <;> simp [refl01_eval, t] <;> ring
    refine ⟨(⟨vs, hvs_mem⟩, t), hv_eq, ?_⟩
    rintro ⟨⟨w, hw⟩, s⟩ hws
    have h0 := congrFun (congrArg Subtype.val hws) 0
    have h1 := congrFun (congrArg Subtype.val hws) 1
    have hw01 : w.1 0 = w.1 1 := (mem_Pi01_iff_eq01 w).mp hw
    simp only [Submodule.coe_add, Pi.add_apply, Submodule.coe_smul, Pi.smul_apply,
      smul_eq_mul, u01_eq_vec, Matrix.cons_val_zero, Matrix.cons_val_one] at h0 h1
    have hs : s = t := by dsimp [t]; linarith
    subst hs
    have hweq : w = vs := by
      have := hws.symm.trans hv_eq
      exact add_right_cancel this
    exact Prod.ext (Subtype.ext hweq) rfl
  have hcompl : IsCompl Pi01 timeAxis01 := by
    rw [isCompl_iff]
    constructor
    · rw [disjoint_iff, Submodule.eq_bot_iff]
      intro v ⟨hv1, hv2⟩
      have h1 : theta01 v = v := hv1
      have h2 : theta01 v = -v := (htime_iff v).mp hv2
      have hneg : v = -v := h1.symm.trans h2
      apply Subtype.ext; funext i
      have hi := congrFun (congrArg Subtype.val hneg) i
      simp only [Submodule.coe_neg, Pi.neg_apply] at hi
      simp only [Submodule.coe_zero, Pi.zero_apply]
      linarith
    · rw [codisjoint_iff, Submodule.eq_top_iff']
      intro v
      obtain ⟨⟨w, t⟩, hv_eq, _⟩ := hdecomp v
      rw [hv_eq]
      exact Submodule.add_mem_sup w.2 (Submodule.mem_span_singleton.mpr ⟨t, rfl⟩)
  have hbond0 : theta01 ⟨bond4R 0, four_simplex_geometry_and_isotropy.1 0⟩ =
      ⟨bond4R 1, four_simplex_geometry_and_isotropy.1 1⟩ := by
    apply Subtype.ext; funext i
    rw [theta01_val_apply]
    fin_cases i <;> simp [refl01_eval, bond4R, bond4Z]
  have hbond1 : theta01 ⟨bond4R 1, four_simplex_geometry_and_isotropy.1 1⟩ =
      ⟨bond4R 0, four_simplex_geometry_and_isotropy.1 0⟩ := by
    rw [← hbond0, theta01_involutive.2]
  have hbond_sp : ∀ c : Fin 5, c ≠ 0 → c ≠ 1 →
      ⟨bond4R c, four_simplex_geometry_and_isotropy.1 c⟩ ∈ Pi01 := by
    intro c hc0 hc1
    rw [mem_Pi01_iff_eq01]
    fin_cases c <;> simp_all [bond4R, bond4Z]
  exact ⟨⟨u01_eq_vec, hu_ne, hu_eig, hu_norm⟩,
    ⟨mem_Pi01_iff_eq01, hpi_orth, hpi_dim⟩,
    ⟨htime_iff, htime_dim⟩,
    ⟨hcompl, hdecomp⟩,
    ⟨hbond0, hbond1, hbond_sp⟩⟩

/-! ### Exact Chair-Hexagon Classification Under `Θ_{01}` (`30 = 3 + (3 + 6) + 18`) -/

/-- Integer-lattice reflection `refl01Z x j = x (swap 0 1 j)` on `ℤ⁵`. -/
def refl01Z (x : Fin 5 → ℤ) : Fin 5 → ℤ := fun j => x (refl01 j)

/-- Signed Euclidean-time height `height01Z x = (bond4Z 0 - bond4Z 1) · x = 5 (x 0 - x 1)` in `ℤ`. -/
def height01Z (x : Fin 5 → ℤ) : ℤ :=
  ∑ j : Fin 5, (bond4Z 0 j - bond4Z 1 j) * x j

/-- Canonical action of `Θ_{01}` on unoriented chair-hexagon triples `(a, b, c)`: apply `refl01` to
each bond index and orient so the first bond `<` the third bond. -/
def refl01UnorientedHex (t : Fin 5 × Fin 5 × Fin 5) : Fin 5 × Fin 5 × Fin 5 :=
  let a' := refl01 t.1
  let b' := refl01 t.2.1
  let c' := refl01 t.2.2
  if a' < c' then (a', b', c') else (c', b', a')

/-- Helper predicate: bond `d` appears in the chair-hexagon triple `(a, b, c)`. -/
def tripleHasBond (d : Fin 5) (t : Fin 5 × Fin 5 × Fin 5) : Prop :=
  t.1 = d ∨ t.2.1 = d ∨ t.2.2 = d

local instance (d : Fin 5) (t : Fin 5 × Fin 5 × Fin 5) : Decidable (tripleHasBond d t) := by
  unfold tripleHasBond; infer_instance

/-- Case 1 (strictly in-plane spatial hexagons, `{a, b, c} = {2, 3, 4}`, `card = 3`). -/
def inPlaneChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  unorientedChairHex4.filter fun t => ¬ tripleHasBond 0 t ∧ ¬ tripleHasBond 1 t

/-- Case 2 (two-bond hexagons containing BOTH `0` and `1`, `card = 9`). -/
def crossingChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  unorientedChairHex4.filter fun t => tripleHasBond 0 t ∧ tripleHasBond 1 t

/-- Case 2a (self-conjugate reflection-symmetric crossing hexagons `(0, c, 1)`, `c ∈ {2,3,4}`, `card = 3`). -/
def selfConjCrossingChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  crossingChairHex4.filter fun t => t.1 = 0 ∧ t.2.2 = 1

/-- Case 2b (asymmetric two-bond reflection pairs `(0, 1, c) ↔ (1, 0, c)`, `card = 6`). -/
def asymCrossingChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  crossingChairHex4.filter fun t => ¬ (t.1 = 0 ∧ t.2.2 = 1)

/-- Case 3 (single-bond half-plane hexagons containing exactly one of `{0, 1}`, `card = 18`). -/
def halfPlaneChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  unorientedChairHex4.filter fun t =>
    (tripleHasBond 0 t ∧ ¬ tripleHasBond 1 t) ∨ (¬ tripleHasBond 0 t ∧ tripleHasBond 1 t)

/-- Case 3 (`0`-type half-plane hexagons: `0 ∈ {a,b,c}, 1 ∉ {a,b,c}`, `card = 9`). -/
def halfPlaneZeroChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  unorientedChairHex4.filter fun t => tripleHasBond 0 t ∧ ¬ tripleHasBond 1 t

/-- Case 3 (`1`-type half-plane hexagons: `0 ∉ {a,b,c}, 1 ∈ {a,b,c}`, `card = 9`). -/
def halfPlaneOneChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  unorientedChairHex4.filter fun t => ¬ tripleHasBond 0 t ∧ tripleHasBond 1 t

private lemma refl01Z_bond4Z (d : Fin 5) : refl01Z (bond4Z d) = bond4Z (refl01 d) := by
  funext j
  fin_cases d <;> fin_cases j <;> decide

private lemma refl01Z_chairHex4VertexZ (a b c : Fin 5) (k : Fin 6) :
    refl01Z (chairHex4VertexZ a b c k) = chairHex4VertexZ (refl01 a) (refl01 b) (refl01 c) k := by
  funext j
  have hbond : ∀ d : Fin 5, bond4Z d (refl01 j) = bond4Z (refl01 d) j := fun d =>
    congrFun (refl01Z_bond4Z d) j
  fin_cases k <;> simp [refl01Z, chairHex4VertexZ, hbond]

private lemma image_refl01Z_chairHex4VertexSet (t : Fin 5 × Fin 5 × Fin 5) :
    (chairHex4VertexSet t).image refl01Z = chairHex4VertexSet (refl01UnorientedHex t) := by
  rcases t with ⟨a, b, c⟩
  have hraw : (chairHex4VertexSet (a, b, c)).image refl01Z =
      chairHex4VertexSet (refl01 a, refl01 b, refl01 c) := by
    ext v
    simp only [chairHex4VertexSet, Finset.mem_image, Finset.mem_univ, true_and]
    constructor
    · rintro ⟨_, ⟨k, rfl⟩, rfl⟩
      exact ⟨k, (refl01Z_chairHex4VertexZ a b c k).symm⟩
    · rintro ⟨k, rfl⟩
      exact ⟨chairHex4VertexZ a b c k, ⟨k, rfl⟩, refl01Z_chairHex4VertexZ a b c k⟩
  rw [hraw]
  unfold refl01UnorientedHex
  dsimp only
  split_ifs
  · rfl
  · exact chairHex4_reversal_same_vertex_set (refl01 a) (refl01 b) (refl01 c)

private def swap01Fin5 (x : Fin 5) : Fin 5 :=
  if x = 0 then 1 else if x = 1 then 0 else x

private lemma refl01_eq_swap01Fin5 (x : Fin 5) : refl01 x = swap01Fin5 x := by
  fin_cases x <;> decide

private lemma refl01UnorientedHex_eq (t : Fin 5 × Fin 5 × Fin 5) :
    refl01UnorientedHex t =
      let a' := swap01Fin5 t.1
      let b' := swap01Fin5 t.2.1
      let c' := swap01Fin5 t.2.2
      if a' < c' then (a', b', c') else (c', b', a') := by
  simp only [refl01UnorientedHex, refl01_eq_swap01Fin5]

private lemma height01Z_eq (x : Fin 5 → ℤ) : height01Z x = 5 * (x 0 - x 1) := by
  unfold height01Z bond4Z
  simp [Fin.sum_univ_five]
  ring

private lemma inPlaneChairHex4_eq :
    inPlaneChairHex4 = {(2, 3, 4), (2, 4, 3), (3, 2, 4)} := by
  ext ⟨a, b, c⟩
  simp only [inPlaneChairHex4, unorientedChairHex4, tripleHasBond, Finset.mem_filter,
    Finset.mem_univ, true_and, Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq]
  revert a b c; decide

private lemma selfConjCrossingChairHex4_eq :
    selfConjCrossingChairHex4 = {(0, 2, 1), (0, 3, 1), (0, 4, 1)} := by
  ext ⟨a, b, c⟩
  simp only [selfConjCrossingChairHex4, crossingChairHex4, unorientedChairHex4, tripleHasBond,
    Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert, Finset.mem_singleton,
    Prod.mk.injEq]
  revert a b c; decide

private lemma asymCrossingChairHex4_eq :
    asymCrossingChairHex4 =
      {(0, 1, 2), (0, 1, 3), (0, 1, 4), (1, 0, 2), (1, 0, 3), (1, 0, 4)} := by
  ext ⟨a, b, c⟩
  simp only [asymCrossingChairHex4, crossingChairHex4, unorientedChairHex4, tripleHasBond,
    Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert, Finset.mem_singleton,
    Prod.mk.injEq]
  revert a b c; decide

private lemma halfPlaneZeroChairHex4_eq :
    halfPlaneZeroChairHex4 =
      {(0, 2, 3), (0, 2, 4), (0, 3, 2), (0, 3, 4), (0, 4, 2), (0, 4, 3),
       (2, 0, 3), (2, 0, 4), (3, 0, 4)} := by
  ext ⟨a, b, c⟩
  simp only [halfPlaneZeroChairHex4, unorientedChairHex4, tripleHasBond, Finset.mem_filter,
    Finset.mem_univ, true_and, Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq]
  revert a b c; decide

private lemma halfPlaneOneChairHex4_eq :
    halfPlaneOneChairHex4 =
      {(1, 2, 3), (1, 2, 4), (1, 3, 2), (1, 3, 4), (1, 4, 2), (1, 4, 3),
       (2, 1, 3), (2, 1, 4), (3, 1, 4)} := by
  ext ⟨a, b, c⟩
  simp only [halfPlaneOneChairHex4, unorientedChairHex4, tripleHasBond, Finset.mem_filter,
    Finset.mem_univ, true_and, Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq]
  revert a b c; decide

private lemma crossingChairHex4_eq_union :
    crossingChairHex4 = selfConjCrossingChairHex4 ∪ asymCrossingChairHex4 := by
  ext ⟨a, b, c⟩
  simp only [crossingChairHex4, selfConjCrossingChairHex4, asymCrossingChairHex4,
    unorientedChairHex4, tripleHasBond, Finset.mem_union, Finset.mem_filter,
    Finset.mem_univ, true_and]
  revert a b c; decide

private lemma halfPlaneChairHex4_eq_union :
    halfPlaneChairHex4 = halfPlaneZeroChairHex4 ∪ halfPlaneOneChairHex4 := by
  ext ⟨a, b, c⟩
  simp only [halfPlaneChairHex4, halfPlaneZeroChairHex4, halfPlaneOneChairHex4,
    unorientedChairHex4, tripleHasBond, Finset.mem_union, Finset.mem_filter,
    Finset.mem_univ, true_and]
  revert a b c; decide

private lemma unorientedChairHex4_eq_union :
    unorientedChairHex4 = inPlaneChairHex4 ∪ crossingChairHex4 ∪ halfPlaneChairHex4 := by
  ext ⟨a, b, c⟩
  simp only [inPlaneChairHex4, crossingChairHex4, halfPlaneChairHex4,
    unorientedChairHex4, tripleHasBond, Finset.mem_union, Finset.mem_filter,
    Finset.mem_univ, true_and]
  tauto

/-- **Exact `4-Diamond` Chair-Hexagon Classification Under `Θ_{01}` (`30 = 3 + (3 + 6) + 18`) &
Exact Straddling-Iff-Self-Conjugate Theorem:**
On all `30` canonical unoriented chair hexagons `unorientedChairHex4` incident to `0 ∈ Π_{01}`:
1. `refl01UnorientedHex` is an involution of `unorientedChairHex4` matching the exact 6-vertex-set
   image `(chairHex4VertexSet t).image refl01Z = chairHex4VertexSet (refl01UnorientedHex t)`;
2. Exact disjoint partition **`3 + (3 + 6) + 18 = 30`**:
   - `inPlaneChairHex4` (`card = 3`): purely spatial `{2, 3, 4}`, every vertex pointwise fixed in `Π_{01}` (`height01Z = 0`);
   - `crossingChairHex4` (`card = 9`), disjointly split into:
     - `selfConjCrossingChairHex4` (`card = 3`): `(0, c, 1)` (`c ∈ {2,3,4}`), where `refl01` acts as
       the **exact orientation reversal** `(a, b, c) ↦ (c, b, a)`, leaving `chairHex4VertexSet` invariant;
     - `asymCrossingChairHex4` (`card = 6`): `(0, 1, c) ↔ (1, 0, c)` (`3` reflection pairs with
       **distinct** 6-vertex sets `chairHex4VertexSet (refl01UnorientedHex t) ≠ chairHex4VertexSet t`);
   - `halfPlaneChairHex4` (`card = 18`): `9` `0`-type + `9` `1`-type swapped bijectively by `refl01UnorientedHex`;
3. **Exact Straddling Dichotomy:** a chair hexagon `t ∈ unorientedChairHex4` has BOTH a strictly
   positive-height vertex (`height01Z > 0`) and a strictly negative-height vertex (`height01Z < 0`)
   **IF AND ONLY IF** `t ∈ selfConjCrossingChairHex4` (all other `27` hexagons lie entirely inside
   one closed half-space `{height01Z ≥ 0}` or `{height01Z ≤ 0}`)! -/
theorem chairHex4_reflection_classification :
    (∀ t ∈ unorientedChairHex4,
      refl01UnorientedHex t ∈ unorientedChairHex4 ∧
      refl01UnorientedHex (refl01UnorientedHex t) = t ∧
      (chairHex4VertexSet t).image refl01Z = chairHex4VertexSet (refl01UnorientedHex t)) ∧
    (inPlaneChairHex4.card = 3 ∧
      crossingChairHex4.card = 9 ∧
      selfConjCrossingChairHex4.card = 3 ∧
      asymCrossingChairHex4.card = 6 ∧
      halfPlaneChairHex4.card = 18 ∧
      halfPlaneZeroChairHex4.card = 9 ∧
      halfPlaneOneChairHex4.card = 9) ∧
    (Disjoint selfConjCrossingChairHex4 asymCrossingChairHex4 ∧
      crossingChairHex4 = selfConjCrossingChairHex4 ∪ asymCrossingChairHex4 ∧
      Disjoint halfPlaneZeroChairHex4 halfPlaneOneChairHex4 ∧
      halfPlaneChairHex4 = halfPlaneZeroChairHex4 ∪ halfPlaneOneChairHex4 ∧
      Disjoint inPlaneChairHex4 crossingChairHex4 ∧
      Disjoint inPlaneChairHex4 halfPlaneChairHex4 ∧
      Disjoint crossingChairHex4 halfPlaneChairHex4 ∧
      unorientedChairHex4 = inPlaneChairHex4 ∪ crossingChairHex4 ∪ halfPlaneChairHex4) ∧
    (∀ t ∈ inPlaneChairHex4,
      refl01UnorientedHex t = t ∧
      ∀ k : Fin 6,
        refl01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) = chairHex4VertexZ t.1 t.2.1 t.2.2 k ∧
        height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) = 0) ∧
    (∀ t ∈ selfConjCrossingChairHex4,
      (refl01 t.1, refl01 t.2.1, refl01 t.2.2) = (t.2.2, t.2.1, t.1) ∧
      refl01UnorientedHex t = t ∧
      (chairHex4VertexSet t).image refl01Z = chairHex4VertexSet t) ∧
    (∀ t ∈ asymCrossingChairHex4,
      refl01UnorientedHex t ∈ asymCrossingChairHex4 ∧
      refl01UnorientedHex t ≠ t ∧
      chairHex4VertexSet (refl01UnorientedHex t) ≠ chairHex4VertexSet t) ∧
    ((∀ t ∈ halfPlaneZeroChairHex4,
        refl01UnorientedHex t ∈ halfPlaneOneChairHex4 ∧ refl01UnorientedHex t ≠ t) ∧
      (∀ t ∈ halfPlaneOneChairHex4,
        refl01UnorientedHex t ∈ halfPlaneZeroChairHex4 ∧ refl01UnorientedHex t ≠ t)) ∧
    (∀ t ∈ unorientedChairHex4,
      ((∃ k : Fin 6, 0 < height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k)) ∧
       (∃ k : Fin 6, height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) < 0)) ↔
        t ∈ selfConjCrossingChairHex4) ∧
    (∀ t ∈ unorientedChairHex4, t ∉ selfConjCrossingChairHex4 →
      (∀ k : Fin 6, 0 ≤ height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k)) ∨
      (∀ k : Fin 6, height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) ≤ 0)) := by
  have hcards : inPlaneChairHex4.card = 3 ∧
      crossingChairHex4.card = 9 ∧
      selfConjCrossingChairHex4.card = 3 ∧
      asymCrossingChairHex4.card = 6 ∧
      halfPlaneChairHex4.card = 18 ∧
      halfPlaneZeroChairHex4.card = 9 ∧
      halfPlaneOneChairHex4.card = 9 := by
    rw [inPlaneChairHex4_eq, crossingChairHex4_eq_union, selfConjCrossingChairHex4_eq,
      asymCrossingChairHex4_eq, halfPlaneChairHex4_eq_union, halfPlaneZeroChairHex4_eq,
      halfPlaneOneChairHex4_eq]
    decide
  have hpart : Disjoint selfConjCrossingChairHex4 asymCrossingChairHex4 ∧
      crossingChairHex4 = selfConjCrossingChairHex4 ∪ asymCrossingChairHex4 ∧
      Disjoint halfPlaneZeroChairHex4 halfPlaneOneChairHex4 ∧
      halfPlaneChairHex4 = halfPlaneZeroChairHex4 ∪ halfPlaneOneChairHex4 ∧
      Disjoint inPlaneChairHex4 crossingChairHex4 ∧
      Disjoint inPlaneChairHex4 halfPlaneChairHex4 ∧
      Disjoint crossingChairHex4 halfPlaneChairHex4 ∧
      unorientedChairHex4 = inPlaneChairHex4 ∪ crossingChairHex4 ∪ halfPlaneChairHex4 := by
    refine ⟨?_, crossingChairHex4_eq_union, ?_, halfPlaneChairHex4_eq_union, ?_, ?_, ?_,
      unorientedChairHex4_eq_union⟩
    · rw [selfConjCrossingChairHex4_eq, asymCrossingChairHex4_eq]; decide
    · rw [halfPlaneZeroChairHex4_eq, halfPlaneOneChairHex4_eq]; decide
    · rw [inPlaneChairHex4_eq, crossingChairHex4_eq_union, selfConjCrossingChairHex4_eq,
        asymCrossingChairHex4_eq]; decide
    · rw [inPlaneChairHex4_eq, halfPlaneChairHex4_eq_union, halfPlaneZeroChairHex4_eq,
        halfPlaneOneChairHex4_eq]; decide
    · rw [crossingChairHex4_eq_union, selfConjCrossingChairHex4_eq, asymCrossingChairHex4_eq,
        halfPlaneChairHex4_eq_union, halfPlaneZeroChairHex4_eq, halfPlaneOneChairHex4_eq]; decide
  have hequiv_mem : ∀ t ∈ unorientedChairHex4,
      refl01UnorientedHex t ∈ unorientedChairHex4 ∧
      refl01UnorientedHex (refl01UnorientedHex t) = t := by
    intro ⟨a, b, c⟩ ht
    simp only [unorientedChairHex4, Finset.mem_filter, Finset.mem_univ, true_and] at ht ⊢
    simp only [refl01UnorientedHex_eq]
    revert a b c ht; decide
  have hequiv : ∀ t ∈ unorientedChairHex4,
      refl01UnorientedHex t ∈ unorientedChairHex4 ∧
      refl01UnorientedHex (refl01UnorientedHex t) = t ∧
      (chairHex4VertexSet t).image refl01Z = chairHex4VertexSet (refl01UnorientedHex t) :=
    fun t ht => ⟨(hequiv_mem t ht).1, (hequiv_mem t ht).2, image_refl01Z_chairHex4VertexSet t⟩
  have hinplane : ∀ t ∈ inPlaneChairHex4,
      refl01UnorientedHex t = t ∧
      ∀ k : Fin 6,
        refl01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) = chairHex4VertexZ t.1 t.2.1 t.2.2 k ∧
        height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) = 0 := by
    intro t ht
    rw [inPlaneChairHex4_eq] at ht
    have hpt : ∀ s ∈ ({(2, 3, 4), (2, 4, 3), (3, 2, 4)} : Finset (Fin 5 × Fin 5 × Fin 5)),
        refl01UnorientedHex s = s ∧
        ∀ (k : Fin 6) (j : Fin 5),
          chairHex4VertexZ s.1 s.2.1 s.2.2 k (swap01Fin5 j) =
            chairHex4VertexZ s.1 s.2.1 s.2.2 k j ∧
          5 * (chairHex4VertexZ s.1 s.2.1 s.2.2 k 0 - chairHex4VertexZ s.1 s.2.1 s.2.2 k 1) = 0 := by
      intro s hs
      simp only [Finset.mem_insert, Finset.mem_singleton] at hs
      rcases hs with rfl | rfl | rfl <;> (simp only [refl01UnorientedHex_eq]; decide)
    refine ⟨(hpt t ht).1, fun k => ⟨funext fun j => ?_, ?_⟩⟩
    · unfold refl01Z
      rw [refl01_eq_swap01Fin5 j]
      exact ((hpt t ht).2 k j).1
    · rw [height01Z_eq]
      exact ((hpt t ht).2 k 0).2
  have hself_raw : ∀ t ∈ selfConjCrossingChairHex4,
      (refl01 t.1, refl01 t.2.1, refl01 t.2.2) = (t.2.2, t.2.1, t.1) ∧
      refl01UnorientedHex t = t := by
    intro t ht
    rw [selfConjCrossingChairHex4_eq] at ht
    simp only [Finset.mem_insert, Finset.mem_singleton] at ht
    rcases ht with rfl | rfl | rfl <;>
      (simp only [refl01_eq_swap01Fin5, refl01UnorientedHex_eq]; decide)
  have hself : ∀ t ∈ selfConjCrossingChairHex4,
      (refl01 t.1, refl01 t.2.1, refl01 t.2.2) = (t.2.2, t.2.1, t.1) ∧
      refl01UnorientedHex t = t ∧
      (chairHex4VertexSet t).image refl01Z = chairHex4VertexSet t := by
    intro t ht
    refine ⟨(hself_raw t ht).1, (hself_raw t ht).2, ?_⟩
    rw [image_refl01Z_chairHex4VertexSet t, (hself_raw t ht).2]
  have hasym_raw : ∀ t ∈ asymCrossingChairHex4,
      t ∈ unorientedChairHex4 ∧
      refl01UnorientedHex t ∈ asymCrossingChairHex4 ∧
      refl01UnorientedHex t ≠ t := by
    intro t ht
    have hmem : t ∈ unorientedChairHex4 :=
      (Finset.mem_filter.mp (Finset.mem_filter.mp ht).1).1
    rw [asymCrossingChairHex4_eq] at ht ⊢
    refine ⟨hmem, ?_⟩
    simp only [Finset.mem_insert, Finset.mem_singleton] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl | rfl <;>
      (simp only [refl01UnorientedHex_eq]; decide)
  have hasym : ∀ t ∈ asymCrossingChairHex4,
      refl01UnorientedHex t ∈ asymCrossingChairHex4 ∧
      refl01UnorientedHex t ≠ t ∧
      chairHex4VertexSet (refl01UnorientedHex t) ≠ chairHex4VertexSet t := by
    intro t ht
    have hr := hasym_raw t ht
    refine ⟨hr.2.1, hr.2.2, fun hset => hr.2.2 ?_⟩
    exact four_diamond_chair_hexagon_combinatorics.2.2.2
      (refl01UnorientedHex t) (hequiv_mem t hr.1).1 t hr.1 hset
  have hhalf : (∀ t ∈ halfPlaneZeroChairHex4,
        refl01UnorientedHex t ∈ halfPlaneOneChairHex4 ∧ refl01UnorientedHex t ≠ t) ∧
      (∀ t ∈ halfPlaneOneChairHex4,
        refl01UnorientedHex t ∈ halfPlaneZeroChairHex4 ∧ refl01UnorientedHex t ≠ t) := by
    rw [halfPlaneZeroChairHex4_eq, halfPlaneOneChairHex4_eq]
    constructor
    · intro t ht
      simp only [Finset.mem_insert, Finset.mem_singleton] at ht
      rcases ht with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
        (simp only [refl01UnorientedHex_eq]; decide)
    · intro t ht
      simp only [Finset.mem_insert, Finset.mem_singleton] at ht
      rcases ht with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
        (simp only [refl01UnorientedHex_eq]; decide)
  have hstraddle : ∀ t ∈ unorientedChairHex4,
      ((∃ k : Fin 6, 0 < height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k)) ∧
       (∃ k : Fin 6, height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) < 0)) ↔
        t ∈ selfConjCrossingChairHex4 := by
    intro ⟨a, b, c⟩ ht
    simp only [unorientedChairHex4, selfConjCrossingChairHex4, crossingChairHex4, tripleHasBond,
      Finset.mem_filter, Finset.mem_univ, true_and, height01Z_eq] at ht ⊢
    revert a b c ht; decide
  have honeside : ∀ t ∈ unorientedChairHex4, t ∉ selfConjCrossingChairHex4 →
      (∀ k : Fin 6, 0 ≤ height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k)) ∨
      (∀ k : Fin 6, height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) ≤ 0) := by
    intro ⟨a, b, c⟩ ht hnot
    simp only [unorientedChairHex4, selfConjCrossingChairHex4, crossingChairHex4, tripleHasBond,
      Finset.mem_filter, Finset.mem_univ, true_and, height01Z_eq] at ht hnot ⊢
    revert a b c ht hnot; decide
  exact ⟨hequiv, hcards, hpart, hinplane, hself, hasym, hhalf, hstraddle, honeside⟩

/-- **Headline Theorem 1 (Part 1 — Exact `4-Diamond` Root-Hyperplane Reflection `Θ_{01}` Geometry &
`30 = 3 + (3 + 6) + 18` Chair-Hexagon Reflection Classification):** -/
theorem four_diamond_reflection_geometry_and_chair_hexagon_classification :
    (theta01.comp theta01 = LinearMap.id ∧
      ∀ v : H4Submodule, theta01 (theta01 v) = v) ∧
    ((∀ u v : Fin 5 → ℝ,
        (∑ i : Fin 5, (permMat5 refl01).mulVec u i * (permMat5 refl01).mulVec v i) =
          ∑ i : Fin 5, u i * v i) ∧
      (∀ u v : H4Submodule,
        (∑ i : Fin 5, (theta01 u).1 i * (theta01 v).1 i) =
          ∑ i : Fin 5, u.1 i * v.1 i)) ∧
    ((u01.1 = ![(5 : ℝ), -5, 0, 0, 0] ∧ u01 ≠ 0 ∧ theta01 u01 = -u01 ∧
        (∑ i : Fin 5, u01.1 i * u01.1 i) = 50) ∧
      ((∀ v : H4Submodule, v ∈ Pi01 ↔ v.1 0 = v.1 1) ∧
        (∀ v : H4Submodule, v ∈ Pi01 ↔ (∑ i : Fin 5, v.1 i * u01.1 i) = 0) ∧
        Module.finrank ℝ Pi01 = 3) ∧
      ((∀ v : H4Submodule, v ∈ timeAxis01 ↔ theta01 v = -v) ∧
        Module.finrank ℝ timeAxis01 = 1) ∧
      (IsCompl Pi01 timeAxis01 ∧
        ∀ v : H4Submodule, ∃! p : Pi01 × ℝ, v = p.1.1 + p.2 • u01) ∧
      (theta01 ⟨bond4R 0, four_simplex_geometry_and_isotropy.1 0⟩ =
          ⟨bond4R 1, four_simplex_geometry_and_isotropy.1 1⟩ ∧
        theta01 ⟨bond4R 1, four_simplex_geometry_and_isotropy.1 1⟩ =
          ⟨bond4R 0, four_simplex_geometry_and_isotropy.1 0⟩ ∧
        ∀ c : Fin 5, c ≠ 0 → c ≠ 1 →
          ⟨bond4R c, four_simplex_geometry_and_isotropy.1 c⟩ ∈ Pi01)) ∧
    ((∀ t ∈ unorientedChairHex4,
        refl01UnorientedHex t ∈ unorientedChairHex4 ∧
        refl01UnorientedHex (refl01UnorientedHex t) = t ∧
        (chairHex4VertexSet t).image refl01Z = chairHex4VertexSet (refl01UnorientedHex t)) ∧
      (inPlaneChairHex4.card = 3 ∧
        crossingChairHex4.card = 9 ∧
        selfConjCrossingChairHex4.card = 3 ∧
        asymCrossingChairHex4.card = 6 ∧
        halfPlaneChairHex4.card = 18 ∧
        halfPlaneZeroChairHex4.card = 9 ∧
        halfPlaneOneChairHex4.card = 9) ∧
      (Disjoint selfConjCrossingChairHex4 asymCrossingChairHex4 ∧
        crossingChairHex4 = selfConjCrossingChairHex4 ∪ asymCrossingChairHex4 ∧
        Disjoint halfPlaneZeroChairHex4 halfPlaneOneChairHex4 ∧
        halfPlaneChairHex4 = halfPlaneZeroChairHex4 ∪ halfPlaneOneChairHex4 ∧
        Disjoint inPlaneChairHex4 crossingChairHex4 ∧
        Disjoint inPlaneChairHex4 halfPlaneChairHex4 ∧
        Disjoint crossingChairHex4 halfPlaneChairHex4 ∧
        unorientedChairHex4 = inPlaneChairHex4 ∪ crossingChairHex4 ∪ halfPlaneChairHex4) ∧
      (∀ t ∈ inPlaneChairHex4,
        refl01UnorientedHex t = t ∧
        ∀ k : Fin 6,
          refl01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) = chairHex4VertexZ t.1 t.2.1 t.2.2 k ∧
          height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) = 0) ∧
      (∀ t ∈ selfConjCrossingChairHex4,
        (refl01 t.1, refl01 t.2.1, refl01 t.2.2) = (t.2.2, t.2.1, t.1) ∧
        refl01UnorientedHex t = t ∧
        (chairHex4VertexSet t).image refl01Z = chairHex4VertexSet t) ∧
      (∀ t ∈ asymCrossingChairHex4,
        refl01UnorientedHex t ∈ asymCrossingChairHex4 ∧
        refl01UnorientedHex t ≠ t ∧
        chairHex4VertexSet (refl01UnorientedHex t) ≠ chairHex4VertexSet t) ∧
      ((∀ t ∈ halfPlaneZeroChairHex4,
          refl01UnorientedHex t ∈ halfPlaneOneChairHex4 ∧ refl01UnorientedHex t ≠ t) ∧
        (∀ t ∈ halfPlaneOneChairHex4,
          refl01UnorientedHex t ∈ halfPlaneZeroChairHex4 ∧ refl01UnorientedHex t ≠ t)) ∧
      (∀ t ∈ unorientedChairHex4,
        ((∃ k : Fin 6, 0 < height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k)) ∧
         (∃ k : Fin 6, height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) < 0)) ↔
          t ∈ selfConjCrossingChairHex4) ∧
      (∀ t ∈ unorientedChairHex4, t ∉ selfConjCrossingChairHex4 →
        (∀ k : Fin 6, 0 ≤ height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k)) ∨
        (∀ k : Fin 6, height01Z (chairHex4VertexZ t.1 t.2.1 t.2.2 k) ≤ 0))) :=
  ⟨theta01_involutive, theta01_orthogonal, theta01_eigenspace_split, chairHex4_reflection_classification⟩

end FourDiamondReflectionGeometryAndChairHexagons

/-! ## Part 2 — Abstract Finite-State Osterwalder–Schrader Reflection-Positivity Master Theorem -/

section OsterwalderSchraderReflectionPositivity

/-- Time-reflection involution `Θ(x₊, x₋) := (x₋, x₊)` on the doubled configuration space `Ω × Ω`. -/
def osTimeRefl {Ω : Type*} (cfg : Ω × Ω) : Ω × Ω := (cfg.2, cfg.1)

/-- Finite sum of rank-1 reflection-symmetric cross-plane interaction kernels
`K(x, y) = ∑_{k : Fin m} c_k A_k(x) A_k(y)`. -/
def osRank1Kernel {Ω : Type*} {m : ℕ} (c : Fin m → ℝ) (A : Fin m → Ω → ℝ) (x y : Ω) : ℝ :=
  ∑ k : Fin m, c k * (A k x * A k y)

/-- Finite-state reflection-symmetric Gibbs kernel
`W(x₊, x₋) = p(x₊) p(x₋) exp(∑_{k : Fin m} c_k A_k(x₊) A_k(x₋))`. -/
noncomputable def osGibbsKernel {Ω : Type*} {m : ℕ}
    (p : Ω → ℝ) (c : Fin m → ℝ) (A : Fin m → Ω → ℝ) (x y : Ω) : ℝ :=
  p x * p y * Real.exp (osRank1Kernel c A x y)

/-- Finite-state Gibbs weight on `Ω × Ω` (`osGibbsWeight p c A (x₊, x₋) = osGibbsKernel p c A x₊ x₋`). -/
noncomputable def osGibbsWeight {Ω : Type*} {m : ℕ}
    (p : Ω → ℝ) (c : Fin m → ℝ) (A : Fin m → Ω → ℝ) (cfg : Ω × Ω) : ℝ :=
  osGibbsKernel p c A cfg.1 cfg.2

/-- Transfer matrix `T_{ij} = osGibbsKernel p c A i j` on a finite `n`-state half-space `Fin n`. -/
noncomputable def osTransferMatrix {n m : ℕ}
    (p : Fin n → ℝ) (c : Fin m → ℝ) (A : Fin m → Fin n → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.of (osGibbsKernel p c A)

private lemma osRank1Kernel_symm {Ω : Type*} {m : ℕ} (c : Fin m → ℝ) (A : Fin m → Ω → ℝ)
    (x y : Ω) : osRank1Kernel c A x y = osRank1Kernel c A y x := by
  unfold osRank1Kernel
  refine Finset.sum_congr rfl fun k _ => ?_
  ring

private lemma osGibbsKernel_symm {Ω : Type*} {m : ℕ}
    (p : Ω → ℝ) (c : Fin m → ℝ) (A : Fin m → Ω → ℝ) (x y : Ω) :
    osGibbsKernel p c A x y = osGibbsKernel p c A y x := by
  unfold osGibbsKernel
  rw [osRank1Kernel_symm c A x y]
  ring

/-- **Exact Schur-Product Power Positivity Lemma (`os_rank1_sum_pow_psd`):**
for ANY finite half-space `Ω`, ANY nonnegative couplings `c_k ≥ 0`, ANY real cross-plane operators
`A_k : Ω → ℝ`, ANY integer power `n : ℕ`, and ANY real observable `f : Ω → ℝ`, the `n`-th Hadamard
power `(osRank1Kernel c A x y)^n` is positive semidefinite:
`0 ≤ ∑ x, ∑ y, f x * f y * (osRank1Kernel c A x y)^n`. -/
theorem os_rank1_sum_pow_psd {Ω : Type*} [Fintype Ω] {m : ℕ}
    (c : Fin m → ℝ) (hc : ∀ k : Fin m, 0 ≤ c k) (A : Fin m → Ω → ℝ) :
    ∀ (n : ℕ) (f : Ω → ℝ),
      0 ≤ ∑ x : Ω, ∑ y : Ω, f x * f y * (osRank1Kernel c A x y) ^ n := by
  intro n
  induction n with
  | zero =>
    intro f
    have hsq : (∑ x : Ω, ∑ y : Ω, f x * f y * (osRank1Kernel c A x y) ^ 0) =
        (∑ x : Ω, f x) ^ 2 := by
      simp only [pow_zero, mul_one, ← Finset.mul_sum, ← Finset.sum_mul, sq]
    rw [hsq]
    exact sq_nonneg _
  | succ n ih =>
    intro f
    have hsplit : (∑ x : Ω, ∑ y : Ω, f x * f y * (osRank1Kernel c A x y) ^ (n + 1)) =
        ∑ k : Fin m, c k *
          (∑ x : Ω, ∑ y : Ω, (f x * A k x) * (f y * A k y) * (osRank1Kernel c A x y) ^ n) := by
      calc (∑ x : Ω, ∑ y : Ω, f x * f y * (osRank1Kernel c A x y) ^ (n + 1))
          = ∑ x : Ω, ∑ y : Ω, ∑ k : Fin m,
              c k * ((f x * A k x) * (f y * A k y) * (osRank1Kernel c A x y) ^ n) := by
            refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
            rw [pow_succ, osRank1Kernel, Finset.mul_sum, Finset.mul_sum]
            refine Finset.sum_congr rfl fun k _ => by ring
        _ = ∑ x : Ω, ∑ k : Fin m, ∑ y : Ω,
              c k * ((f x * A k x) * (f y * A k y) * (osRank1Kernel c A x y) ^ n) := by
            refine Finset.sum_congr rfl fun x _ => Finset.sum_comm
        _ = ∑ k : Fin m, ∑ x : Ω, ∑ y : Ω,
              c k * ((f x * A k x) * (f y * A k y) * (osRank1Kernel c A x y) ^ n) :=
            Finset.sum_comm
        _ = ∑ k : Fin m, c k *
              (∑ x : Ω, ∑ y : Ω, (f x * A k x) * (f y * A k y) * (osRank1Kernel c A x y) ^ n) := by
            refine Finset.sum_congr rfl fun k _ => ?_
            simp_rw [← Finset.mul_sum]
    rw [hsplit]
    exact Finset.sum_nonneg fun k _ => mul_nonneg (hc k) (ih (fun x => f x * A k x))

/-- **Exact Exponential-Kernel Positive Semidefiniteness (`os_exp_kernel_psd`):**
under `∀ k, 0 ≤ c k`, `Real.exp (osRank1Kernel c A x y)` is positive semidefinite on `Ω`. -/
theorem os_exp_kernel_psd {Ω : Type*} [Fintype Ω] {m : ℕ}
    (c : Fin m → ℝ) (hc : ∀ k : Fin m, 0 ≤ c k) (A : Fin m → Ω → ℝ) (f : Ω → ℝ) :
    0 ≤ ∑ x : Ω, ∑ y : Ω, f x * f y * Real.exp (osRank1Kernel c A x y) := by
  have hexp_hasSum : ∀ x y : Ω,
      HasSum (fun n : ℕ => f x * f y * ((osRank1Kernel c A x y) ^ n / (n.factorial : ℝ)))
        (f x * f y * Real.exp (osRank1Kernel c A x y)) := by
    intro x y
    have hsum : Summable (fun n : ℕ => (osRank1Kernel c A x y) ^ n / (n.factorial : ℝ)) :=
      Real.summable_pow_div_factorial (osRank1Kernel c A x y)
    have hval : (∑' n : ℕ, (osRank1Kernel c A x y) ^ n / (n.factorial : ℝ)) =
        Real.exp (osRank1Kernel c A x y) := by
      rw [Real.exp_eq_exp_ℝ, NormedSpace.exp_eq_tsum_div]
    have h0 : HasSum (fun n : ℕ => (osRank1Kernel c A x y) ^ n / (n.factorial : ℝ))
        (Real.exp (osRank1Kernel c A x y)) := by
      rw [← hval]
      exact hsum.hasSum
    exact h0.mul_left (f x * f y)
  have htotal :
      HasSum (fun n : ℕ => ∑ x : Ω, ∑ y : Ω,
          f x * f y * ((osRank1Kernel c A x y) ^ n / (n.factorial : ℝ)))
        (∑ x : Ω, ∑ y : Ω, f x * f y * Real.exp (osRank1Kernel c A x y)) :=
    hasSum_sum fun x _ => hasSum_sum fun y _ => hexp_hasSum x y
  refine htotal.nonneg fun n => ?_
  have hfac : (∑ x : Ω, ∑ y : Ω,
        f x * f y * ((osRank1Kernel c A x y) ^ n / (n.factorial : ℝ))) =
      (∑ x : Ω, ∑ y : Ω, f x * f y * (osRank1Kernel c A x y) ^ n) / (n.factorial : ℝ) := by
    simp_rw [← mul_div_assoc, ← Finset.sum_div]
  rw [hfac]
  exact div_nonneg (os_rank1_sum_pow_psd c hc A n f) (Nat.cast_nonneg _)

/-- Lift real symmetry and real PSD of ANY kernel `K : Ω → Ω → ℝ` to Hermitian positivity on
complex observables `F : Ω → ℂ` (`im = 0 ∧ 0 ≤ re`). -/
private lemma complex_psd_of_real_symm_psd {Ω : Type*} [Fintype Ω] (K : Ω → Ω → ℝ)
    (hSym : ∀ x y, K x y = K y x)
    (hPSD : ∀ f : Ω → ℝ, 0 ≤ ∑ x : Ω, ∑ y : Ω, f x * f y * K x y) (F : Ω → ℂ) :
    (∑ x : Ω, ∑ y : Ω, (K x y : ℂ) * star (F x) * F y).im = 0 ∧
    0 ≤ (∑ x : Ω, ∑ y : Ω, (K x y : ℂ) * star (F x) * F y).re := by
  have him_eq : (∑ x : Ω, ∑ y : Ω, (K x y : ℂ) * star (F x) * F y).im =
      ∑ x : Ω, ∑ y : Ω, K x y * ((F x).re * (F y).im - (F x).im * (F y).re) := by
    simp only [Complex.im_sum, Complex.mul_im, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, Complex.star_def, Complex.conj_re, Complex.conj_im]
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => by ring
  have him_zero : (∑ x : Ω, ∑ y : Ω, (K x y : ℂ) * star (F x) * F y).im = 0 := by
    rw [him_eq]
    set S : ℝ := ∑ x : Ω, ∑ y : Ω, K x y * ((F x).re * (F y).im - (F x).im * (F y).re)
    have hneg : S = -S := by
      calc S = ∑ y : Ω, ∑ x : Ω, K x y * ((F x).re * (F y).im - (F x).im * (F y).re) :=
            Finset.sum_comm
        _ = ∑ y : Ω, ∑ x : Ω, -(K y x * ((F y).re * (F x).im - (F y).im * (F x).re)) := by
            refine Finset.sum_congr rfl fun y _ => Finset.sum_congr rfl fun x _ => ?_
            rw [hSym x y]; ring
        _ = -S := by simp [S, Finset.sum_neg_distrib]
    linarith
  have hre_eq : (∑ x : Ω, ∑ y : Ω, (K x y : ℂ) * star (F x) * F y).re =
      (∑ x : Ω, ∑ y : Ω, (F x).re * (F y).re * K x y) +
      (∑ x : Ω, ∑ y : Ω, (F x).im * (F y).im * K x y) := by
    simp only [Complex.re_sum, Complex.mul_re, Complex.mul_im, Complex.ofReal_re,
      Complex.ofReal_im, Complex.star_def, Complex.conj_re, Complex.conj_im]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun y _ => by ring
  have hre_nonneg : 0 ≤ (∑ x : Ω, ∑ y : Ω, (K x y : ℂ) * star (F x) * F y).re := by
    rw [hre_eq]
    exact add_nonneg (hPSD fun x => (F x).re) (hPSD fun x => (F x).im)
  exact ⟨him_zero, hre_nonneg⟩

/-- **Abstract Finite-State Osterwalder–Schrader Reflection-Positivity Master Theorem
(`os_reflection_positivity_finite_gibbs`):**
on ANY finite half-space `Ω` with nonnegative half-space weights `p : Ω → ℝ` (`0 ≤ p x`),
nonnegative cross-plane couplings `c : Fin m → ℝ` (`0 ≤ c k`), and arbitrary cross-plane operators
`A : Fin m → Ω → ℝ`:
1. `osTimeRefl` is an involution preserving `osGibbsWeight p c A`;
2. Every Gibbs weight `osGibbsWeight p c A (x₊, x₋) ≥ 0` and partition function `Z ≥ 0`;
3. **Real observables:** for EVERY `F : Ω → ℝ`, both the unnormalized OS form
   `∑ x₊, ∑ x₋, W(x₊, x₋) F(x₊) F(x₋) ≥ 0` and its `Z`-normalized expectation are `≥ 0`;
4. **Complex observables:** for EVERY `F : Ω → ℂ`, the Hermitian OS form
   `∑ x₊, ∑ x₋, W(x₊, x₋) star(F(x₊)) F(x₋)` is real (`im = 0`) and nonnegative (`0 ≤ re`)! -/
theorem os_reflection_positivity_finite_gibbs {Ω : Type*} [Fintype Ω] {m : ℕ}
    (p : Ω → ℝ) (hp : ∀ x : Ω, 0 ≤ p x)
    (c : Fin m → ℝ) (hc : ∀ k : Fin m, 0 ≤ c k)
    (A : Fin m → Ω → ℝ) :
    (∀ cfg : Ω × Ω,
      osTimeRefl (osTimeRefl cfg) = cfg ∧
      osGibbsWeight p c A (osTimeRefl cfg) = osGibbsWeight p c A cfg) ∧
    (∀ xp xm : Ω, 0 ≤ osGibbsWeight p c A (xp, xm)) ∧
    (0 ≤ ∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm)) ∧
    (∀ F : Ω → ℝ,
      0 ≤ ∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) * F xp * F xm) ∧
    (∀ F : Ω → ℝ,
      0 ≤ (∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) * F xp * F xm) /
          (∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm))) ∧
    (∀ F : Ω → ℂ,
      (∑ xp : Ω, ∑ xm : Ω,
        (osGibbsWeight p c A (xp, xm) : ℂ) * star (F xp) * F xm).im = 0 ∧
      0 ≤ (∑ xp : Ω, ∑ xm : Ω,
        (osGibbsWeight p c A (xp, xm) : ℂ) * star (F xp) * F xm).re) := by
  have hrefl : ∀ cfg : Ω × Ω,
      osTimeRefl (osTimeRefl cfg) = cfg ∧
      osGibbsWeight p c A (osTimeRefl cfg) = osGibbsWeight p c A cfg := by
    rintro ⟨xp, xm⟩
    exact ⟨rfl, osGibbsKernel_symm p c A xm xp⟩
  have hW_nonneg : ∀ xp xm : Ω, 0 ≤ osGibbsWeight p c A (xp, xm) := by
    intro xp xm
    exact mul_nonneg (mul_nonneg (hp xp) (hp xm)) (le_of_lt (Real.exp_pos _))
  have hZ_nonneg : 0 ≤ ∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) :=
    Finset.sum_nonneg fun xp _ => Finset.sum_nonneg fun xm _ => hW_nonneg xp xm
  have hreal : ∀ F : Ω → ℝ,
      0 ≤ ∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) * F xp * F xm := by
    intro F
    have hrew : (∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) * F xp * F xm) =
        ∑ xp : Ω, ∑ xm : Ω,
          (p xp * F xp) * (p xm * F xm) * Real.exp (osRank1Kernel c A xp xm) := by
      refine Finset.sum_congr rfl fun xp _ => Finset.sum_congr rfl fun xm _ => ?_
      unfold osGibbsWeight osGibbsKernel; ring
    rw [hrew]
    exact os_exp_kernel_psd c hc A (fun x => p x * F x)
  have hnorm : ∀ F : Ω → ℝ,
      0 ≤ (∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) * F xp * F xm) /
          (∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm)) :=
    fun F => div_nonneg (hreal F) hZ_nonneg
  have hcomplex : ∀ F : Ω → ℂ,
      (∑ xp : Ω, ∑ xm : Ω,
        (osGibbsWeight p c A (xp, xm) : ℂ) * star (F xp) * F xm).im = 0 ∧
      0 ≤ (∑ xp : Ω, ∑ xm : Ω,
        (osGibbsWeight p c A (xp, xm) : ℂ) * star (F xp) * F xm).re := by
    intro F
    refine complex_psd_of_real_symm_psd (osGibbsKernel p c A)
      (osGibbsKernel_symm p c A) (fun f => ?_) F
    have hrew : (∑ x : Ω, ∑ y : Ω, f x * f y * osGibbsKernel p c A x y) =
        ∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) * f xp * f xm := by
      refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
      unfold osGibbsWeight; ring
    rw [hrew]
    exact hreal f
  exact ⟨hrefl, hW_nonneg, hZ_nonneg, hreal, hnorm, hcomplex⟩

/-- **Complex Self-Conjugate Coupling Corollary (Wilson-Loop `Re(B^*(x₊) B(x₋))` Form):**
for ANY finite family of complex cross-plane operators `B : Fin m → Ω → ℂ` (e.g., gauge link
holonomies across self-conjugate reflection-symmetric plaquettes) with `c_k ≥ 0` and `p ≥ 0`,
the Gibbs weight `W_C(x₊, x₋) = p(x₊) p(x₋) exp(∑_k c_k Re(star(B_k(x₊)) B_k(x₋)))` is nonnegative
and satisfies BOTH real and complex Osterwalder–Schrader reflection positivity! -/
theorem os_complex_coupling_reflection_positivity {Ω : Type*} [Fintype Ω] {m : ℕ}
    (p : Ω → ℝ) (hp : ∀ x : Ω, 0 ≤ p x)
    (c : Fin m → ℝ) (hc : ∀ k : Fin m, 0 ≤ c k)
    (B : Fin m → Ω → ℂ) :
    let Wc : Ω → Ω → ℝ := fun xp xm =>
      p xp * p xm * Real.exp (∑ k : Fin m, c k * (star (B k xp) * B k xm).re);
    (∀ xp xm : Ω, 0 ≤ Wc xp xm) ∧
    (∀ F : Ω → ℝ, 0 ≤ ∑ xp : Ω, ∑ xm : Ω, Wc xp xm * F xp * F xm) ∧
    (∀ F : Ω → ℂ,
      (∑ xp : Ω, ∑ xm : Ω, (Wc xp xm : ℂ) * star (F xp) * F xm).im = 0 ∧
      0 ≤ (∑ xp : Ω, ∑ xm : Ω, (Wc xp xm : ℂ) * star (F xp) * F xm).re) := by
  let c2 : Fin (m + m) → ℝ := fun j =>
    if h : j.1 < m then c ⟨j.1, h⟩ else c ⟨j.1 - m, by omega⟩
  let A2 : Fin (m + m) → Ω → ℝ := fun j x =>
    if h : j.1 < m then (B ⟨j.1, h⟩ x).re else (B ⟨j.1 - m, by omega⟩ x).im
  have hc2 : ∀ j : Fin (m + m), 0 ≤ c2 j := by
    intro j
    dsimp [c2]
    split_ifs
    · exact hc _
    · exact hc _
  have hKeq : ∀ xp xm : Ω,
      (∑ k : Fin m, c k * (star (B k xp) * B k xm).re) = osRank1Kernel c2 A2 xp xm := by
    intro xp xm
    unfold osRank1Kernel
    rw [Fin.sum_univ_add]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    have hL : c2 (Fin.castAdd m k) = c k := by
      dsimp [c2]; rw [dif_pos k.2]
    have hR : c2 (Fin.natAdd m k) = c k := by
      dsimp [c2]; rw [dif_neg (by simp)]; congr 1; apply Fin.ext; simp
    have hAL : ∀ x, A2 (Fin.castAdd m k) x = (B k x).re := fun x => by
      dsimp [A2]; rw [dif_pos k.2]
    have hAR : ∀ x, A2 (Fin.natAdd m k) x = (B k x).im := fun x => by
      dsimp [A2]; rw [dif_neg (by simp)]; congr 2; apply Fin.ext; simp
    rw [hL, hR, hAL, hAL, hAR, hAR]
    simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]
    ring
  have hWeq : ∀ xp xm : Ω,
      p xp * p xm * Real.exp (∑ k : Fin m, c k * (star (B k xp) * B k xm).re) =
        osGibbsWeight p c2 A2 (xp, xm) := by
    intro xp xm
    unfold osGibbsWeight osGibbsKernel
    rw [hKeq xp xm]
  have hos := os_reflection_positivity_finite_gibbs p hp c2 hc2 A2
  dsimp only
  refine ⟨fun xp xm => by rw [hWeq]; exact hos.2.1 xp xm,
    fun F => ?_, fun F => ?_⟩
  · simp_rw [hWeq]
    exact hos.2.2.2.1 F
  · simp_rw [hWeq]
    exact hos.2.2.2.2.2 F

/-- **Sharp Negative-Coupling Counterexample (`os_neg_coupling_counterexample`):**
on `Ω = Fin 2` with `p ≡ 1`, `A 0 = 1, A 1 = -1`, and antiferromagnetic coupling `c = -1 < 0`,
the antisymmetric observable `F 0 = 1, F 1 = -1` gives
`∑ W(x₊, x₋) F(x₊) F(x₋) = 2 (e⁻¹ - e¹) < 0`, proving `c_k ≥ 0` is sharp and necessary! -/
theorem os_neg_coupling_counterexample :
    let p : Fin 2 → ℝ := fun _ => 1;
    let c : Fin 1 → ℝ := fun _ => -1;
    let A : Fin 1 → Fin 2 → ℝ := fun _ i => if i = 0 then 1 else -1;
    let F : Fin 2 → ℝ := fun i => if i = 0 then 1 else -1;
    (∑ xp : Fin 2, ∑ xm : Fin 2, osGibbsWeight p c A (xp, xm) * F xp * F xm) =
      2 * (Real.exp (-1) - Real.exp 1) ∧
    (∑ xp : Fin 2, ∑ xm : Fin 2, osGibbsWeight p c A (xp, xm) * F xp * F xm) < 0 := by
  dsimp only
  have hval :
      (∑ xp : Fin 2, ∑ xm : Fin 2,
        osGibbsWeight (fun _ : Fin 2 => (1 : ℝ)) (fun _ : Fin 1 => (-1 : ℝ))
          (fun (_ : Fin 1) (i : Fin 2) => if i = 0 then (1 : ℝ) else -1) (xp, xm) *
          (if xp = 0 then (1 : ℝ) else -1) * (if xm = 0 then (1 : ℝ) else -1)) =
      2 * (Real.exp (-1) - Real.exp 1) := by
    simp [osGibbsWeight, osGibbsKernel, osRank1Kernel, Fin.sum_univ_two]
    ring
  refine ⟨hval, ?_⟩
  rw [hval]
  have hlt : Real.exp (-1) < Real.exp 1 := Real.exp_lt_exp.mpr (by norm_num)
  linarith

/-- **Reflection-Positive Transfer-Matrix Spectral Corollary (`os_transfer_matrix_nonneg_eigenvalues`):**
1. For ANY `n : ℕ` and ANY real symmetric `n × n` matrix `M` (`Mᵀ = M`) satisfying
   `∀ v : Fin n → ℝ, 0 ≤ ∑ i, ∑ j, v i * M i j * v j`:
   - `M.IsHermitian` and `M.PosSemidef`,
   - ALL spectral-theorem eigenvalues `(hH : M.IsHermitian).eigenvalues i` are `≥ 0`,
   - EVERY real eigenpair `(μ, v)` with `v ≠ 0` and `M.mulVec v = μ • v` satisfies `0 ≤ μ` (zero
     negative-norm ghost states!);
2. Specializing to ANY finite-state Gibbs transfer matrix `T = osTransferMatrix p c A` with
   `∀ k, 0 ≤ c k`: `Tᵀ = T`, `T.PosSemidef`, all spectral eigenvalues are `≥ 0`, and every real
   eigenvalue of `T` is `≥ 0`! -/
theorem os_transfer_matrix_nonneg_eigenvalues :
    (∀ {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ), Mᵀ = M →
      (∀ v : Fin n → ℝ, 0 ≤ ∑ i : Fin n, ∑ j : Fin n, v i * M i j * v j) →
      ∃ hPSD : M.PosSemidef,
        (∀ i : Fin n, 0 ≤ hPSD.isHermitian.eigenvalues i) ∧
        (∀ (μ : ℝ) (v : Fin n → ℝ), v ≠ 0 → M.mulVec v = μ • v → 0 ≤ μ)) ∧
    (∀ {n m : ℕ} (p : Fin n → ℝ) (c : Fin m → ℝ), (∀ k : Fin m, 0 ≤ c k) →
      ∀ (A : Fin m → Fin n → ℝ),
      let T := osTransferMatrix p c A;
      Tᵀ = T ∧
      ∃ hPSD : T.PosSemidef,
        (∀ i : Fin n, 0 ≤ hPSD.isHermitian.eigenvalues i) ∧
        (∀ (μ : ℝ) (v : Fin n → ℝ), v ≠ 0 → T.mulVec v = μ • v → 0 ≤ μ)) := by
  have hgen : ∀ {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ), Mᵀ = M →
      (∀ v : Fin n → ℝ, 0 ≤ ∑ i : Fin n, ∑ j : Fin n, v i * M i j * v j) →
      ∃ hPSD : M.PosSemidef,
        (∀ i : Fin n, 0 ≤ hPSD.isHermitian.eigenvalues i) ∧
        (∀ (μ : ℝ) (v : Fin n → ℝ), v ≠ 0 → M.mulVec v = μ • v → 0 ≤ μ) := by
    intro n M hSym hQuad
    have hHerm : M.IsHermitian := by
      simpa [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial] using hSym
    have hPSD : M.PosSemidef := by
      refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm fun v => ?_
      have hrew : star v ⬝ᵥ M.mulVec v = ∑ i : Fin n, ∑ j : Fin n, v i * M i j * v j := by
        simp only [star_trivial, dotProduct, Matrix.mulVec, Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      rw [hrew]
      exact hQuad v
    refine ⟨hPSD, fun i => hPSD.eigenvalues_nonneg i, fun μ v hv hMv => ?_⟩
    have hq : 0 ≤ ∑ i : Fin n, ∑ j : Fin n, v i * M i j * v j := hQuad v
    have hq_eq : (∑ i : Fin n, ∑ j : Fin n, v i * M i j * v j) = μ * ∑ i : Fin n, v i ^ 2 := by
      have hdot : (∑ i : Fin n, ∑ j : Fin n, v i * M i j * v j) =
          ∑ i : Fin n, v i * (M.mulVec v i) := by
        refine Finset.sum_congr rfl fun i _ => ?_
        simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [hdot, hMv]
      simp only [Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => by ring
    have hnorm_pos : 0 < ∑ i : Fin n, v i ^ 2 := by
      have hex : ∃ i : Fin n, v i ≠ 0 := by
        by_contra hall
        apply hv
        funext i
        by_contra hne
        exact hall ⟨i, hne⟩
      obtain ⟨i₀, hi₀⟩ := hex
      exact Finset.sum_pos' (fun i _ => sq_nonneg (v i))
        ⟨i₀, Finset.mem_univ i₀, sq_pos_of_ne_zero hi₀⟩
    rw [hq_eq] at hq
    exact nonneg_of_mul_nonneg_left hq hnorm_pos
  refine ⟨hgen, fun p c hc A => ?_⟩
  dsimp only
  have hTsym : (osTransferMatrix p c A)ᵀ = osTransferMatrix p c A := by
    ext i j
    simp only [Matrix.transpose_apply, osTransferMatrix, Matrix.of_apply]
    exact osGibbsKernel_symm p c A j i
  have hTquad : ∀ v : Fin _ → ℝ,
      0 ≤ ∑ i, ∑ j, v i * (osTransferMatrix p c A) i j * v j := by
    intro v
    have hrew : (∑ i, ∑ j, v i * (osTransferMatrix p c A) i j * v j) =
        ∑ i, ∑ j, (p i * v i) * (p j * v j) * Real.exp (osRank1Kernel c A i j) := by
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      simp only [osTransferMatrix, Matrix.of_apply, osGibbsKernel]; ring
    rw [hrew]
    exact os_exp_kernel_psd c hc A (fun i => p i * v i)
  exact ⟨hTsym, hgen (osTransferMatrix p c A) hTsym hTquad⟩

/-- **Headline Theorem 2 (Part 2 — Abstract Finite-State Osterwalder–Schrader Reflection Positivity,
Negative-Coupling Counterexample & Nonnegative Transfer-Matrix Spectrum):** -/
theorem finite_gibbs_os_reflection_positivity_and_transfer_spectrum :
    (∀ {Ω : Type*} [Fintype Ω] {m : ℕ}
      (p : Ω → ℝ), (∀ x : Ω, 0 ≤ p x) →
      ∀ (c : Fin m → ℝ), (∀ k : Fin m, 0 ≤ c k) →
      ∀ (A : Fin m → Ω → ℝ),
      (∀ (n : ℕ) (f : Ω → ℝ),
        0 ≤ ∑ x : Ω, ∑ y : Ω, f x * f y * (osRank1Kernel c A x y) ^ n) ∧
      (∀ f : Ω → ℝ, 0 ≤ ∑ x : Ω, ∑ y : Ω, f x * f y * Real.exp (osRank1Kernel c A x y)) ∧
      (∀ cfg : Ω × Ω,
        osTimeRefl (osTimeRefl cfg) = cfg ∧
        osGibbsWeight p c A (osTimeRefl cfg) = osGibbsWeight p c A cfg) ∧
      (∀ xp xm : Ω, 0 ≤ osGibbsWeight p c A (xp, xm)) ∧
      (0 ≤ ∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm)) ∧
      (∀ F : Ω → ℝ,
        0 ≤ ∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) * F xp * F xm) ∧
      (∀ F : Ω → ℝ,
        0 ≤ (∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm) * F xp * F xm) /
            (∑ xp : Ω, ∑ xm : Ω, osGibbsWeight p c A (xp, xm))) ∧
      (∀ F : Ω → ℂ,
        (∑ xp : Ω, ∑ xm : Ω,
          (osGibbsWeight p c A (xp, xm) : ℂ) * star (F xp) * F xm).im = 0 ∧
        0 ≤ (∑ xp : Ω, ∑ xm : Ω,
          (osGibbsWeight p c A (xp, xm) : ℂ) * star (F xp) * F xm).re)) ∧
    (∀ {Ω : Type*} [Fintype Ω] {m : ℕ}
      (p : Ω → ℝ), (∀ x : Ω, 0 ≤ p x) →
      ∀ (c : Fin m → ℝ), (∀ k : Fin m, 0 ≤ c k) →
      ∀ (B : Fin m → Ω → ℂ),
      let Wc : Ω → Ω → ℝ := fun xp xm =>
        p xp * p xm * Real.exp (∑ k : Fin m, c k * (star (B k xp) * B k xm).re);
      (∀ xp xm : Ω, 0 ≤ Wc xp xm) ∧
      (∀ F : Ω → ℝ, 0 ≤ ∑ xp : Ω, ∑ xm : Ω, Wc xp xm * F xp * F xm) ∧
      (∀ F : Ω → ℂ,
        (∑ xp : Ω, ∑ xm : Ω, (Wc xp xm : ℂ) * star (F xp) * F xm).im = 0 ∧
        0 ≤ (∑ xp : Ω, ∑ xm : Ω, (Wc xp xm : ℂ) * star (F xp) * F xm).re)) ∧
    ((∑ xp : Fin 2, ∑ xm : Fin 2,
        osGibbsWeight (fun _ : Fin 2 => (1 : ℝ)) (fun _ : Fin 1 => (-1 : ℝ))
          (fun (_ : Fin 1) (i : Fin 2) => if i = 0 then (1 : ℝ) else -1) (xp, xm) *
          (if xp = 0 then (1 : ℝ) else -1) * (if xm = 0 then (1 : ℝ) else -1)) =
      2 * (Real.exp (-1) - Real.exp 1) ∧
      (∑ xp : Fin 2, ∑ xm : Fin 2,
        osGibbsWeight (fun _ : Fin 2 => (1 : ℝ)) (fun _ : Fin 1 => (-1 : ℝ))
          (fun (_ : Fin 1) (i : Fin 2) => if i = 0 then (1 : ℝ) else -1) (xp, xm) *
          (if xp = 0 then (1 : ℝ) else -1) * (if xm = 0 then (1 : ℝ) else -1)) < 0) ∧
    ((∀ {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ), Mᵀ = M →
        (∀ v : Fin n → ℝ, 0 ≤ ∑ i : Fin n, ∑ j : Fin n, v i * M i j * v j) →
        ∃ hPSD : M.PosSemidef,
          (∀ i : Fin n, 0 ≤ hPSD.isHermitian.eigenvalues i) ∧
          (∀ (μ : ℝ) (v : Fin n → ℝ), v ≠ 0 → M.mulVec v = μ • v → 0 ≤ μ)) ∧
      (∀ {n m : ℕ} (p : Fin n → ℝ) (c : Fin m → ℝ), (∀ k : Fin m, 0 ≤ c k) →
        ∀ (A : Fin m → Fin n → ℝ),
        let T := osTransferMatrix p c A;
        Tᵀ = T ∧
        ∃ hPSD : T.PosSemidef,
          (∀ i : Fin n, 0 ≤ hPSD.isHermitian.eigenvalues i) ∧
          (∀ (μ : ℝ) (v : Fin n → ℝ), v ≠ 0 → T.mulVec v = μ • v → 0 ≤ μ))) :=
  ⟨fun p hp c hc A =>
    let hos := os_reflection_positivity_finite_gibbs p hp c hc A
    ⟨os_rank1_sum_pow_psd c hc A, os_exp_kernel_psd c hc A,
      hos.1, hos.2.1, hos.2.2.1, hos.2.2.2.1, hos.2.2.2.2.1, hos.2.2.2.2.2⟩,
   fun p hp c hc B => os_complex_coupling_reflection_positivity p hp c hc B,
   os_neg_coupling_counterexample,
   os_transfer_matrix_nonneg_eigenvalues⟩

end OsterwalderSchraderReflectionPositivity

/-! ## Part 3 — Exact SM Representation-Split Route D′ Linear System (`w = (30.10, 22.87, 8.12)`) -/

section SMRepresentationSplitLinearSystem

/-- Exact 1-generation GUT-normalized SM representation-split Dynkin matrix `M_rep` over `ℚ`:
rows `(U(1)_Y, SU(2)_L, SU(3)_c)`, columns `(Q_L, u_R^c ⊕ d_R^c, L_L ⊕ e_R^c)`:
`[[1/10, 1, 9/10], [3/2, 0, 1/2], [1, 1, 0]]`. -/
def repSplitMatrix : Matrix (Fin 3) (Fin 3) ℚ :=
  !![(1 / 10 : ℚ), 1, 9 / 10;
     3 / 2, 0, 1 / 2;
     1, 1, 0]

/-- Exact rational inverse `M_rep⁻¹` over `ℚ`:
`[[-5/18, 1/2, 5/18], [5/18, -1/2, 13/18], [5/6, 1/2, -5/6]]`. -/
def repSplitInv : Matrix (Fin 3) (Fin 3) ℚ :=
  !![-(5 / 18 : ℚ), 1 / 2, 5 / 18;
     5 / 18, -(1 / 2), 13 / 18;
     5 / 6, 1 / 2, -(5 / 6)]

/-- Forward linear map `(wQ, wud, wLe) ↦ M_rep · (wQ, wud, wLe)` giving induced `(a₁, a₂, a₃)`. -/
def repSplitMap (wQ wud wLe : ℚ) : Fin 3 → ℚ :=
  repSplitMatrix.mulVec ![wQ, wud, wLe]

/-- Inverse linear map `(a₁, a₂, a₃) ↦ M_rep⁻¹ · (a₁, a₂, a₃)` solving for `(wQ, wud, wLe)`. -/
def repSplitSolve (a1 a2 a3 : ℚ) : Fin 3 → ℚ :=
  repSplitInv.mulVec ![a1, a2, a3]

/-- Exact 2-loop SM Planck-scale inverse gauge couplings `(a₁, a₂, a₃)` from `EXP-LP-040` as rationals. -/
def a1_planck : ℚ := 331867 / 10000
def a2_planck : ℚ := 492009 / 10000
def a3_planck : ℚ := 529689 / 10000

/-- **Exact SM Quantum-Number Derivation of `repSplitMatrix` & Bridge to Module 43/44 Dynkin Universality:**
1. Every entry of `repSplitMatrix` matches the exact 1-generation Weyl Dynkin contribution of
   `Q_L`, `u_R^c ⊕ d_R^c`, and `L_L ⊕ e_R^c` for `(3/5) ∑ Y²`, `∑ T₂`, and `∑ T₃`;
2. Every row sum reproduces Module 44's `dynkinWeyl1GenSM i = 2` (equivalently Module 43's
   `(3/5) * sumY2_1gen = sumT2_1gen = sumT3_1gen = 2`). -/
theorem repSplitMatrix_sm_quantum_numbers :
    (repSplitMatrix 0 0 = (3 / 5 : ℚ) * (6 * (1 / 6 : ℚ) ^ 2) ∧
      repSplitMatrix 0 1 = (3 / 5 : ℚ) * (3 * (-(2 / 3 : ℚ)) ^ 2 + 3 * (1 / 3 : ℚ) ^ 2) ∧
      repSplitMatrix 0 2 = (3 / 5 : ℚ) * (2 * (-(1 / 2 : ℚ)) ^ 2 + 1 * (1 : ℚ) ^ 2) ∧
      repSplitMatrix 1 0 = 3 * (1 / 2 : ℚ) ∧
      repSplitMatrix 1 1 = 0 ∧
      repSplitMatrix 1 2 = 1 * (1 / 2 : ℚ) ∧
      repSplitMatrix 2 0 = 2 * (1 / 2 : ℚ) ∧
      repSplitMatrix 2 1 = (1 / 2 : ℚ) + (1 / 2 : ℚ) ∧
      repSplitMatrix 2 2 = 0) ∧
    (∀ i : Fin 3, (∑ j : Fin 3, repSplitMatrix i j) = dynkinWeyl1GenSM i ∧
      (∑ j : Fin 3, repSplitMatrix i j) = 2) := by
  have hent : repSplitMatrix 0 0 = (3 / 5 : ℚ) * (6 * (1 / 6 : ℚ) ^ 2) ∧
      repSplitMatrix 0 1 = (3 / 5 : ℚ) * (3 * (-(2 / 3 : ℚ)) ^ 2 + 3 * (1 / 3 : ℚ) ^ 2) ∧
      repSplitMatrix 0 2 = (3 / 5 : ℚ) * (2 * (-(1 / 2 : ℚ)) ^ 2 + 1 * (1 : ℚ) ^ 2) ∧
      repSplitMatrix 1 0 = 3 * (1 / 2 : ℚ) ∧
      repSplitMatrix 1 1 = 0 ∧
      repSplitMatrix 1 2 = 1 * (1 / 2 : ℚ) ∧
      repSplitMatrix 2 0 = 2 * (1 / 2 : ℚ) ∧
      repSplitMatrix 2 1 = (1 / 2 : ℚ) + (1 / 2 : ℚ) ∧
      repSplitMatrix 2 2 = 0 := by
    simp [repSplitMatrix]; norm_num
  refine ⟨hent, fun i => ?_⟩
  have hdyn := sm_and_5d_kk_gauge_beta_identities.1 i
  rw [hdyn]
  fin_cases i <;> simp [repSplitMatrix, Fin.sum_univ_three] <;> norm_num

/-- **Exact Determinant, Exact Inverse, & Closed-Form Bijection (`repSplitMatrix_det`):**
1. `Matrix.det repSplitMatrix = 9 / 5 ≠ 0`;
2. `repSplitMatrix * repSplitInv = 1` and `repSplitInv * repSplitMatrix = 1`;
3. Explicit closed-form solution:
   `wQ = (-5 a₁ + 9 a₂ + 5 a₃) / 18`, `wud = (5 a₁ - 9 a₂ + 13 a₃) / 18`,
   `wLe = (5 a₁ + 3 a₂ - 5 a₃) / 6`;
4. Exact linear bijection `repSplitMap wQ wud wLe = ![a₁, a₂, a₃] ↔ ![wQ, wud, wLe] = repSplitSolve a₁ a₂ a₃`. -/
theorem repSplitMatrix_det :
    Matrix.det repSplitMatrix = (9 / 5 : ℚ) ∧
    Matrix.det repSplitMatrix ≠ 0 ∧
    repSplitMatrix * repSplitInv = 1 ∧
    repSplitInv * repSplitMatrix = 1 ∧
    (∀ a1 a2 a3 : ℚ,
      repSplitSolve a1 a2 a3 0 = (-5 * a1 + 9 * a2 + 5 * a3) / 18 ∧
      repSplitSolve a1 a2 a3 1 = (5 * a1 - 9 * a2 + 13 * a3) / 18 ∧
      repSplitSolve a1 a2 a3 2 = (5 * a1 + 3 * a2 - 5 * a3) / 6) ∧
    (∀ wQ wud wLe a1 a2 a3 : ℚ,
      repSplitMap wQ wud wLe = ![a1, a2, a3] ↔ ![wQ, wud, wLe] = repSplitSolve a1 a2 a3) := by
  have hdet : Matrix.det repSplitMatrix = (9 / 5 : ℚ) := by
    rw [Matrix.det_fin_three]
    simp [repSplitMatrix]
    norm_num
  have hmulR : repSplitMatrix * repSplitInv = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [repSplitMatrix, repSplitInv, Matrix.mul_apply, Fin.sum_univ_three] <;> norm_num
  have hmulL : repSplitInv * repSplitMatrix = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [repSplitMatrix, repSplitInv, Matrix.mul_apply, Fin.sum_univ_three] <;> norm_num
  have hsolve : ∀ a1 a2 a3 : ℚ,
      repSplitSolve a1 a2 a3 0 = (-5 * a1 + 9 * a2 + 5 * a3) / 18 ∧
      repSplitSolve a1 a2 a3 1 = (5 * a1 - 9 * a2 + 13 * a3) / 18 ∧
      repSplitSolve a1 a2 a3 2 = (5 * a1 + 3 * a2 - 5 * a3) / 6 := by
    intro a1 a2 a3
    refine ⟨?_, ?_, ?_⟩ <;>
      (simp [repSplitSolve, repSplitInv, Matrix.mulVec, dotProduct, Fin.sum_univ_three]; ring)
  have hbij : ∀ wQ wud wLe a1 a2 a3 : ℚ,
      repSplitMap wQ wud wLe = ![a1, a2, a3] ↔ ![wQ, wud, wLe] = repSplitSolve a1 a2 a3 := by
    intro wQ wud wLe a1 a2 a3
    unfold repSplitMap repSplitSolve
    constructor
    · intro h
      calc ![wQ, wud, wLe] = (1 : Matrix (Fin 3) (Fin 3) ℚ).mulVec ![wQ, wud, wLe] := by simp
        _ = (repSplitInv * repSplitMatrix).mulVec ![wQ, wud, wLe] := by rw [hmulL]
        _ = repSplitInv.mulVec (repSplitMatrix.mulVec ![wQ, wud, wLe]) := by
            rw [Matrix.mulVec_mulVec]
        _ = repSplitInv.mulVec ![a1, a2, a3] := by rw [h]
    · intro h
      calc repSplitMatrix.mulVec ![wQ, wud, wLe]
          = repSplitMatrix.mulVec (repSplitInv.mulVec ![a1, a2, a3]) := by rw [h]
        _ = (repSplitMatrix * repSplitInv).mulVec ![a1, a2, a3] := by rw [Matrix.mulVec_mulVec]
        _ = (1 : Matrix (Fin 3) (Fin 3) ℚ).mulVec ![a1, a2, a3] := by rw [hmulR]
        _ = ![a1, a2, a3] := by simp
  exact ⟨hdet, by rw [hdet]; norm_num, hmulR, hmulL, hsolve, hbij⟩

/-- **Exact Uniform-Coupling Equivalence (`repSplit_uniform_iff`):**
`repSplitMap wQ wud wLe = ![a, a, a]` holds **iff** `wQ = wud ∧ wud = wLe ∧ a = 2 * wQ`
(equivalently, induced couplings are universal across `U(1)_Y, SU(2)_L, SU(3)_c` iff the three SM
representation weights are strictly equal). -/
theorem repSplit_uniform_iff :
    (∀ wQ wud wLe a : ℚ,
      repSplitMap wQ wud wLe = ![a, a, a] ↔ wQ = wud ∧ wud = wLe ∧ a = 2 * wQ) ∧
    (∀ wQ wud wLe : ℚ,
      (∃ a : ℚ, repSplitMap wQ wud wLe = ![a, a, a]) ↔ wQ = wud ∧ wud = wLe) := by
  have h1 : ∀ wQ wud wLe a : ℚ,
      repSplitMap wQ wud wLe = ![a, a, a] ↔ wQ = wud ∧ wud = wLe ∧ a = 2 * wQ := by
    intro wQ wud wLe a
    rw [repSplitMatrix_det.2.2.2.2.2 wQ wud wLe a a a]
    have hs := repSplitMatrix_det.2.2.2.2.1 a a a
    constructor
    · intro h
      have h0 := congrFun h 0; have h1 := congrFun h 1; have h2 := congrFun h 2
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons, hs.1, hs.2.1, hs.2.2] at h0 h1 h2
      refine ⟨by linarith, by linarith, by linarith⟩
    · rintro ⟨hqu, hul, ha⟩
      funext i
      fin_cases i
      · simp [hs.1]; linarith
      · simp [hs.2.1]; linarith
      · simp [hs.2.2]; linarith
  refine ⟨h1, fun wQ wud wLe => ?_⟩
  constructor
  · rintro ⟨a, ha⟩
    have h := (h1 wQ wud wLe a).mp ha
    exact ⟨h.1, h.2.1⟩
  · rintro ⟨hqu, hul⟩
    exact ⟨2 * wQ, (h1 wQ wud wLe (2 * wQ)).mpr ⟨hqu, hul, rfl⟩⟩

/-- **Exact Positive Bulk-Weight Cone & Strict Ordering Cone (`repSplit_positive_cone`):**
for ANY target inverse couplings `(a₁, a₂, a₃) ∈ ℚ³`:
1. Strictly positive bulk weights `wQ > 0 ∧ wud > 0 ∧ wLe > 0` hold **iff**
   `5 a₁ < 9 a₂ + 5 a₃ ∧ 9 a₂ < 5 a₁ + 13 a₃ ∧ 5 a₃ < 5 a₁ + 3 a₂`;
2. Strict positive hierarchy `wQ > wud > wLe > 0` holds **iff**
   `5 a₃ < 5 a₁ + 3 a₂ ∧ 5 a₁ + 9 a₂ < 14 a₃ ∧ 5 a₁ + 4 a₃ < 9 a₂`. -/
theorem repSplit_positive_cone (a1 a2 a3 : ℚ) :
    ((0 < repSplitSolve a1 a2 a3 0 ∧ 0 < repSplitSolve a1 a2 a3 1 ∧ 0 < repSplitSolve a1 a2 a3 2) ↔
      (5 * a1 < 9 * a2 + 5 * a3 ∧ 9 * a2 < 5 * a1 + 13 * a3 ∧ 5 * a3 < 5 * a1 + 3 * a2)) ∧
    ((0 < repSplitSolve a1 a2 a3 2 ∧
      repSplitSolve a1 a2 a3 2 < repSplitSolve a1 a2 a3 1 ∧
      repSplitSolve a1 a2 a3 1 < repSplitSolve a1 a2 a3 0) ↔
      (5 * a3 < 5 * a1 + 3 * a2 ∧ 5 * a1 + 9 * a2 < 14 * a3 ∧ 5 * a1 + 4 * a3 < 9 * a2)) := by
  have hs := repSplitMatrix_det.2.2.2.2.1 a1 a2 a3
  rw [hs.1, hs.2.1, hs.2.2]
  constructor
  · constructor <;> rintro ⟨h0, h1, h2⟩ <;> exact ⟨by linarith, by linarith, by linarith⟩
  · constructor <;> rintro ⟨h0, h1, h2⟩ <;> exact ⟨by linarith, by linarith, by linarith⟩

/-- **Exact 2-Loop SM Planck Bulk-Weight Solution & Hierarchy (`repSplit_sm_planck_pos_and_ordering`):**
at `(a₁, a₂, a₃) = (331867/10000, 492009/10000, 529689/10000)`:
1. Exact rational solution: `wQ = 5417191/180000 ≈ 30.10`, `wud = 4117211/180000 ≈ 22.87`,
   `wLe = 486917/60000 ≈ 8.12`;
2. Strict ordering & positivity: `wQ > wud > wLe > 0`;
3. Exact hierarchy ratio: `wQ / wLe > 37 / 10` (and `< 371 / 100`, i.e., `≈ 3.708`);
4. Exact reconstruction: `repSplitMap wQ wud wLe = ![a1_planck, a2_planck, a3_planck]`. -/
theorem repSplit_sm_planck_pos_and_ordering :
    let w := repSplitSolve a1_planck a2_planck a3_planck
    (w 0 = 5417191 / 180000 ∧ w 1 = 4117211 / 180000 ∧ w 2 = 486917 / 60000) ∧
    (3009 / 100 < w 0 ∧ w 0 < 3010 / 100 ∧
      2287 / 100 < w 1 ∧ w 1 < 2288 / 100 ∧
      811 / 100 < w 2 ∧ w 2 < 812 / 100) ∧
    (w 0 > w 1 ∧ w 1 > w 2 ∧ w 2 > 0) ∧
    (w 0 / w 2 > 37 / 10 ∧ w 0 / w 2 < 371 / 100) ∧
    repSplitMap (w 0) (w 1) (w 2) = ![a1_planck, a2_planck, a3_planck] := by
  dsimp only
  have hs := repSplitMatrix_det.2.2.2.2.1 a1_planck a2_planck a3_planck
  have hw0 : repSplitSolve a1_planck a2_planck a3_planck 0 = 5417191 / 180000 := by
    rw [hs.1]; unfold a1_planck a2_planck a3_planck; norm_num
  have hw1 : repSplitSolve a1_planck a2_planck a3_planck 1 = 4117211 / 180000 := by
    rw [hs.2.1]; unfold a1_planck a2_planck a3_planck; norm_num
  have hw2 : repSplitSolve a1_planck a2_planck a3_planck 2 = 486917 / 60000 := by
    rw [hs.2.2]; unfold a1_planck a2_planck a3_planck; norm_num
  have hrec : repSplitMap (repSplitSolve a1_planck a2_planck a3_planck 0)
      (repSplitSolve a1_planck a2_planck a3_planck 1)
      (repSplitSolve a1_planck a2_planck a3_planck 2) = ![a1_planck, a2_planck, a3_planck] := by
    rw [repSplitMatrix_det.2.2.2.2.2]
    funext i
    fin_cases i <;> simp
  refine ⟨⟨hw0, hw1, hw2⟩, ?_, ?_, ?_, hrec⟩
  · rw [hw0, hw1, hw2]; norm_num
  · rw [hw0, hw1, hw2]; norm_num
  · rw [hw0, hw2]; norm_num

/-- **Headline Theorem 3 (Part 3 — Exact SM Representation-Split Linear System, Positive Cone &
2-Loop SM Planck Hierarchy `w = (30.10, 22.87, 8.12)`):** -/
theorem sm_rep_split_linear_system_and_planck_hierarchy :
    ((repSplitMatrix 0 0 = (3 / 5 : ℚ) * (6 * (1 / 6 : ℚ) ^ 2) ∧
        repSplitMatrix 0 1 = (3 / 5 : ℚ) * (3 * (-(2 / 3 : ℚ)) ^ 2 + 3 * (1 / 3 : ℚ) ^ 2) ∧
        repSplitMatrix 0 2 = (3 / 5 : ℚ) * (2 * (-(1 / 2 : ℚ)) ^ 2 + 1 * (1 : ℚ) ^ 2) ∧
        repSplitMatrix 1 0 = 3 * (1 / 2 : ℚ) ∧
        repSplitMatrix 1 1 = 0 ∧
        repSplitMatrix 1 2 = 1 * (1 / 2 : ℚ) ∧
        repSplitMatrix 2 0 = 2 * (1 / 2 : ℚ) ∧
        repSplitMatrix 2 1 = (1 / 2 : ℚ) + (1 / 2 : ℚ) ∧
        repSplitMatrix 2 2 = 0) ∧
      (∀ i : Fin 3, (∑ j : Fin 3, repSplitMatrix i j) = dynkinWeyl1GenSM i ∧
        (∑ j : Fin 3, repSplitMatrix i j) = 2)) ∧
    (Matrix.det repSplitMatrix = (9 / 5 : ℚ) ∧
      Matrix.det repSplitMatrix ≠ 0 ∧
      repSplitMatrix * repSplitInv = 1 ∧
      repSplitInv * repSplitMatrix = 1 ∧
      (∀ a1 a2 a3 : ℚ,
        repSplitSolve a1 a2 a3 0 = (-5 * a1 + 9 * a2 + 5 * a3) / 18 ∧
        repSplitSolve a1 a2 a3 1 = (5 * a1 - 9 * a2 + 13 * a3) / 18 ∧
        repSplitSolve a1 a2 a3 2 = (5 * a1 + 3 * a2 - 5 * a3) / 6) ∧
      (∀ wQ wud wLe a1 a2 a3 : ℚ,
        repSplitMap wQ wud wLe = ![a1, a2, a3] ↔ ![wQ, wud, wLe] = repSplitSolve a1 a2 a3)) ∧
    ((∀ wQ wud wLe a : ℚ,
        repSplitMap wQ wud wLe = ![a, a, a] ↔ wQ = wud ∧ wud = wLe ∧ a = 2 * wQ) ∧
      (∀ wQ wud wLe : ℚ,
        (∃ a : ℚ, repSplitMap wQ wud wLe = ![a, a, a]) ↔ wQ = wud ∧ wud = wLe)) ∧
    (∀ a1 a2 a3 : ℚ,
      ((0 < repSplitSolve a1 a2 a3 0 ∧ 0 < repSplitSolve a1 a2 a3 1 ∧ 0 < repSplitSolve a1 a2 a3 2) ↔
        (5 * a1 < 9 * a2 + 5 * a3 ∧ 9 * a2 < 5 * a1 + 13 * a3 ∧ 5 * a3 < 5 * a1 + 3 * a2)) ∧
      ((0 < repSplitSolve a1 a2 a3 2 ∧
        repSplitSolve a1 a2 a3 2 < repSplitSolve a1 a2 a3 1 ∧
        repSplitSolve a1 a2 a3 1 < repSplitSolve a1 a2 a3 0) ↔
        (5 * a3 < 5 * a1 + 3 * a2 ∧ 5 * a1 + 9 * a2 < 14 * a3 ∧ 5 * a1 + 4 * a3 < 9 * a2))) ∧
    (let w := repSplitSolve a1_planck a2_planck a3_planck;
      (w 0 = 5417191 / 180000 ∧ w 1 = 4117211 / 180000 ∧ w 2 = 486917 / 60000) ∧
      (3009 / 100 < w 0 ∧ w 0 < 3010 / 100 ∧
        2287 / 100 < w 1 ∧ w 1 < 2288 / 100 ∧
        811 / 100 < w 2 ∧ w 2 < 812 / 100) ∧
      (w 0 > w 1 ∧ w 1 > w 2 ∧ w 2 > 0) ∧
      (w 0 / w 2 > 37 / 10 ∧ w 0 / w 2 < 371 / 100) ∧
      repSplitMap (w 0) (w 1) (w 2) = ![a1_planck, a2_planck, a3_planck]) :=
  ⟨repSplitMatrix_sm_quantum_numbers, repSplitMatrix_det, repSplit_uniform_iff,
   repSplit_positive_cone, repSplit_sm_planck_pos_and_ordering⟩

end SMRepresentationSplitLinearSystem

/-! ## Part 4 — Exact Non-SUSY 5D `B`-Ratio No-Go & Bulk Higgs Threshold Theorem (`EXP-LP-040`) -/

section NonSusy5DBRatioNoGoAndBulkHiggsThreshold

/-- Exact 5D non-SUSY KK-level beta coefficients with `nH : ℕ` bulk complex Higgs doublets:
`(nH/10, -7 + nH/6, -21/2)`. -/
def bKK_total (nH : ℕ) : Fin 3 → ℚ
  | 0 => (nH : ℚ) / 10
  | 1 => -7 + (nH : ℚ) / 6
  | 2 => -(21 / 2)

/-- Exact 5D non-SUSY KK unification `B`-ratio `B_KK(nH) = (b₂ - b₃) / (b₁ - b₂)`. -/
def B_KK_ratio (nH : ℕ) : ℚ :=
  (bKK_total nH 1 - bKK_total nH 2) / (bKK_total nH 0 - bKK_total nH 1)

/-- 5D MSSM Dienes–Dudas–Gherghetta (DDG) KK-level beta coefficients `(3/5, -3, -6)`. -/
def bKK_MSSM : Fin 3 → ℚ := ![3 / 5, -3, -6]

/-- 5D MSSM DDG KK unification `B`-ratio `(-3 - (-6)) / (3/5 - (-3)) = 5 / 6`. -/
def B_KK_MSSM : ℚ :=
  (bKK_MSSM 1 - bKK_MSSM 2) / (bKK_MSSM 0 - bKK_MSSM 1)

/-- Observed electroweak-scale `B`-ratio benchmark `B_obs(M_Z) = 7172 / 10000` (`≈ 0.7172`). -/
def B_obs_MZ : ℚ := 7172 / 10000

/-- **Exact Bridge to Module 44's `bKK_gauge`, `casimirSM`, & `dynkinHiggsSM`:**
`bKK_total nH i = bKK_gauge (casimirSM i) + (1/3) · nH · dynkinHiggsSM i`. -/
theorem bKK_total_eq_gauge_plus_higgs (nH : ℕ) (i : Fin 3) :
    bKK_total nH i = bKK_gauge (casimirSM i) + (1 / 3 : ℚ) * (nH : ℚ) * dynkinHiggsSM i := by
  fin_cases i <;>
    simp [bKK_total, bKK_gauge, casimirSM, dynkinHiggsSM] <;> ring

/-- **Exact Closed Form & Non-Degenerate Denominator Positivity (`B_KK_ratio_closed_form`):**
1. For EVERY `nH : ℕ`, `B_KK_ratio nH = 5 * (21 + nH) / (2 * (105 - nH))`;
2. For EVERY `nH < 105`, the denominator `bKK_total nH 0 - bKK_total nH 1 = (105 - nH) / 15 > 0`. -/
theorem B_KK_ratio_closed_form :
    (∀ nH : ℕ, B_KK_ratio nH = (5 * (21 + (nH : ℚ))) / (2 * (105 - (nH : ℚ)))) ∧
    (∀ nH : ℕ, nH < 105 →
      bKK_total nH 0 - bKK_total nH 1 = (105 - (nH : ℚ)) / 15 ∧
      0 < bKK_total nH 0 - bKK_total nH 1) := by
  have hclosed : ∀ nH : ℕ, B_KK_ratio nH = (5 * (21 + (nH : ℚ))) / (2 * (105 - (nH : ℚ))) := by
    intro nH
    unfold B_KK_ratio bKK_total
    by_cases h105 : (nH : ℚ) = 105
    · rw [h105]; norm_num
    · have hd1 : (nH : ℚ) / 10 - (-7 + (nH : ℚ) / 6) ≠ 0 := by
        intro h; apply h105; linarith
      have hd2 : 2 * (105 - (nH : ℚ)) ≠ 0 := by
        intro h; apply h105; linarith
      rw [div_eq_div_iff hd1 hd2]
      ring
  refine ⟨hclosed, fun nH hn => ?_⟩
  have hq : (nH : ℚ) < 105 := by exact_mod_cast hn
  have heq : bKK_total nH 0 - bKK_total nH 1 = (105 - (nH : ℚ)) / 15 := by
    unfold bKK_total; ring
  exact ⟨heq, by rw [heq]; linarith⟩

/-- **Exact `nH = 0` (Pure Gauge) and `nH = 1` (Single Bulk SM Higgs) Values (`B_KK_ratio_zero_one`):**
`B_KK_ratio 0 = 1 / 2` and `B_KK_ratio 1 = 55 / 104`. -/
theorem B_KK_ratio_zero_one :
    B_KK_ratio 0 = 1 / 2 ∧ B_KK_ratio 1 = 55 / 104 := by
  rw [B_KK_ratio_closed_form.1 0, B_KK_ratio_closed_form.1 1]
  norm_num

/-- **Exact Increment Identity & Strict Monotonicity on `nH < 105` (`B_KK_ratio_strictMono`):**
1. For all `m, n < 105`, `B_KK_ratio n - B_KK_ratio m = 315 (n - m) / ((105 - n)(105 - m))`;
2. Consequently, `m < n → n < 105 → B_KK_ratio m < B_KK_ratio n`. -/
theorem B_KK_ratio_strictMono :
    (∀ {m n : ℕ}, m < 105 → n < 105 →
      B_KK_ratio n - B_KK_ratio m =
        (315 * ((n : ℚ) - (m : ℚ))) / ((105 - (n : ℚ)) * (105 - (m : ℚ)))) ∧
    (∀ {m n : ℕ}, m < n → n < 105 → B_KK_ratio m < B_KK_ratio n) := by
  have hdiff : ∀ {m n : ℕ}, m < 105 → n < 105 →
      B_KK_ratio n - B_KK_ratio m =
        (315 * ((n : ℚ) - (m : ℚ))) / ((105 - (n : ℚ)) * (105 - (m : ℚ))) := by
    intro m n hm hn
    rw [B_KK_ratio_closed_form.1 n, B_KK_ratio_closed_form.1 m]
    have hm' : (m : ℚ) < 105 := by exact_mod_cast hm
    have hn' : (n : ℚ) < 105 := by exact_mod_cast hn
    have hdm : (105 - (m : ℚ)) ≠ 0 := by linarith
    have hdn : (105 - (n : ℚ)) ≠ 0 := by linarith
    field_simp [hdm, hdn]
    ring
  refine ⟨hdiff, fun {m n} hmn hn => ?_⟩
  have hm : m < 105 := lt_trans hmn hn
  have hq_diff := hdiff hm hn
  have hm' : (m : ℚ) < 105 := by exact_mod_cast hm
  have hn' : (n : ℚ) < 105 := by exact_mod_cast hn
  have hmn' : (m : ℚ) < (n : ℚ) := by exact_mod_cast hmn
  have hpos : 0 < (315 * ((n : ℚ) - (m : ℚ))) / ((105 - (n : ℚ)) * (105 - (m : ℚ))) :=
    div_pos (by linarith) (mul_pos (by linarith) (by linarith))
  linarith

/-- **Exact Non-SUSY 5D `B`-Ratio No-Go, Bulk Higgs Threshold (`nH = 7` vs `8`), Mediant Running
Obstruction, & 5D MSSM Contrast (`non_susy_5d_B_ratio_nogo`):**
1. At `nH = 7`: `B_KK_ratio 7 = 5 / 7 < 7172 / 10000`, and for **EVERY `nH ≤ 7`**,
   **`B_KK_ratio nH < 7172 / 10000`**;
2. At `nH = 8`: **`B_KK_ratio 8 = 145 / 194 > 7172 / 10000`**, giving the exact threshold
   `∀ nH < 105, 7172 / 10000 < B_KK_ratio nH ↔ 8 ≤ nH`;
3. **Full 4D SM + 5D KK Trajectory Mediant No-Go:** for EVERY `nH ≤ 7`, EVERY `t, logKK ≥ 0` with
   `0 < t + logKK`, and EVERY universal bulk-fermion shifts `Δb₄, Δb_KK : ℚ`, the combined effective
   `B`-ratio remains strictly `< 7172 / 10000` (cannot unify at 1 loop!);
4. **5D MSSM DDG Contrast:** `(3/5, -3, -6)` gives **`B_KK_MSSM = 5 / 6 > 7172 / 10000`**! -/
theorem non_susy_5d_B_ratio_nogo :
    (B_KK_ratio 7 = 5 / 7 ∧ B_KK_ratio 7 < B_obs_MZ) ∧
    (∀ nH : ℕ, nH ≤ 7 → B_KK_ratio nH < B_obs_MZ) ∧
    (B_KK_ratio 8 = 145 / 194 ∧ B_obs_MZ < B_KK_ratio 8) ∧
    (∀ nH : ℕ, nH < 105 → (B_obs_MZ < B_KK_ratio nH ↔ 8 ≤ nH)) ∧
    (∀ (nH : ℕ), nH ≤ 7 → ∀ (t logKK Δb4 ΔbKK : ℚ), 0 ≤ t → 0 ≤ logKK → 0 < t + logKK →
      (((b2_SM + Δb4) - (b3_SM + Δb4)) * t +
        ((bKK_total nH 1 + ΔbKK) - (bKK_total nH 2 + ΔbKK)) * logKK) /
      (((b1_SM + Δb4) - (b2_SM + Δb4)) * t +
        ((bKK_total nH 0 + ΔbKK) - (bKK_total nH 1 + ΔbKK)) * logKK) < B_obs_MZ) ∧
    (B_KK_MSSM = 5 / 6 ∧ B_obs_MZ < B_KK_MSSM) := by
  have h7_eq : B_KK_ratio 7 = 5 / 7 := by
    rw [B_KK_ratio_closed_form.1 7]; norm_num
  have h7_lt : B_KK_ratio 7 < B_obs_MZ := by
    rw [h7_eq]; unfold B_obs_MZ; norm_num
  have hle7 : ∀ nH : ℕ, nH ≤ 7 → B_KK_ratio nH < B_obs_MZ := by
    intro nH hn
    rcases eq_or_lt_of_le hn with rfl | hlt
    · exact h7_lt
    · exact lt_trans (B_KK_ratio_strictMono.2 hlt (by omega)) h7_lt
  have h8_eq : B_KK_ratio 8 = 145 / 194 := by
    rw [B_KK_ratio_closed_form.1 8]; norm_num
  have h8_gt : B_obs_MZ < B_KK_ratio 8 := by
    rw [h8_eq]; unfold B_obs_MZ; norm_num
  have hthresh : ∀ nH : ℕ, nH < 105 → (B_obs_MZ < B_KK_ratio nH ↔ 8 ≤ nH) := by
    intro nH hn
    constructor
    · intro hgt
      by_contra hlt
      have h7 : nH ≤ 7 := by omega
      exact not_lt_of_gt hgt (hle7 nH h7)
    · intro hge
      rcases eq_or_lt_of_le hge with rfl | hgt
      · exact h8_gt
      · exact lt_trans h8_gt (B_KK_ratio_strictMono.2 hgt hn)
  have hmediant : ∀ (nH : ℕ), nH ≤ 7 → ∀ (t logKK Δb4 ΔbKK : ℚ),
      0 ≤ t → 0 ≤ logKK → 0 < t + logKK →
      (((b2_SM + Δb4) - (b3_SM + Δb4)) * t +
        ((bKK_total nH 1 + ΔbKK) - (bKK_total nH 2 + ΔbKK)) * logKK) /
      (((b1_SM + Δb4) - (b2_SM + Δb4)) * t +
        ((bKK_total nH 0 + ΔbKK) - (bKK_total nH 1 + ΔbKK)) * logKK) < B_obs_MZ := by
    intro nH hn t logKK Δb4 ΔbKK ht hlog hpos
    have hsm := sm_and_5d_kk_gauge_beta_identities.2.1
    have hb1 : b1_SM = 41 / 10 := hsm.1
    have hb2 : b2_SM = -(19 / 6) := hsm.2.1
    have hb3 : b3_SM = -7 := hsm.2.2.1
    have hcancel_num : ((b2_SM + Δb4) - (b3_SM + Δb4)) * t +
        ((bKK_total nH 1 + ΔbKK) - (bKK_total nH 2 + ΔbKK)) * logKK =
        (b2_SM - b3_SM) * t + (bKK_total nH 1 - bKK_total nH 2) * logKK := by ring
    have hcancel_den : ((b1_SM + Δb4) - (b2_SM + Δb4)) * t +
        ((bKK_total nH 0 + ΔbKK) - (bKK_total nH 1 + ΔbKK)) * logKK =
        (b1_SM - b2_SM) * t + (bKK_total nH 0 - bKK_total nH 1) * logKK := by ring
    rw [hcancel_num, hcancel_den]
    have hd4_pos : 0 < b1_SM - b2_SM := by rw [hb1, hb2]; norm_num
    have hdK_pos : 0 < bKK_total nH 0 - bKK_total nH 1 :=
      (B_KK_ratio_closed_form.2 nH (by omega)).2
    have hden_pos : 0 < (b1_SM - b2_SM) * t + (bKK_total nH 0 - bKK_total nH 1) * logKK := by
      rcases lt_or_eq_of_le ht with ht_pos | rfl
      · exact add_pos_of_pos_of_nonneg (mul_pos hd4_pos ht_pos) (mul_nonneg (le_of_lt hdK_pos) hlog)
      · have hlog_pos : 0 < logKK := by linarith
        simpa using mul_pos hdK_pos hlog_pos
    rw [div_lt_iff₀ hden_pos]
    have h4_lt : b2_SM - b3_SM < B_obs_MZ * (b1_SM - b2_SM) := by
      rw [hb1, hb2, hb3]; unfold B_obs_MZ; norm_num
    have hK_lt : bKK_total nH 1 - bKK_total nH 2 < B_obs_MZ * (bKK_total nH 0 - bKK_total nH 1) := by
      have hB := hle7 nH hn
      unfold B_KK_ratio at hB
      exact (div_lt_iff₀ hdK_pos).mp hB
    have h1 : (b2_SM - b3_SM) * t ≤ B_obs_MZ * (b1_SM - b2_SM) * t :=
      mul_le_mul_of_nonneg_right (le_of_lt h4_lt) ht
    have h2 : (bKK_total nH 1 - bKK_total nH 2) * logKK ≤
        B_obs_MZ * (bKK_total nH 0 - bKK_total nH 1) * logKK :=
      mul_le_mul_of_nonneg_right (le_of_lt hK_lt) hlog
    rcases lt_or_eq_of_le ht with ht_pos | rfl
    · have h1s : (b2_SM - b3_SM) * t < B_obs_MZ * (b1_SM - b2_SM) * t :=
        mul_lt_mul_of_pos_right h4_lt ht_pos
      linarith
    · have hlog_pos : 0 < logKK := by linarith
      have h2s : (bKK_total nH 1 - bKK_total nH 2) * logKK <
          B_obs_MZ * (bKK_total nH 0 - bKK_total nH 1) * logKK :=
        mul_lt_mul_of_pos_right hK_lt hlog_pos
      linarith
  have hmssm_eq : B_KK_MSSM = 5 / 6 := by
    unfold B_KK_MSSM bKK_MSSM; simp; norm_num
  have hmssm_gt : B_obs_MZ < B_KK_MSSM := by
    rw [hmssm_eq]; unfold B_obs_MZ; norm_num
  exact ⟨⟨h7_eq, h7_lt⟩, hle7, ⟨h8_eq, h8_gt⟩, hthresh, hmediant, ⟨hmssm_eq, hmssm_gt⟩⟩

/-- **Headline Theorem 4 (Part 4 — Exact Non-SUSY 5D `B`-Ratio No-Go (`N_H ≤ 7 < 8`), Bulk Higgs
Threshold, Mediant Running Obstruction & 5D MSSM `5/6` Contrast):** -/
theorem non_susy_5d_b_ratio_nogo_and_bulk_higgs_threshold :
    (∀ (nH : ℕ) (i : Fin 3),
      bKK_total nH i = bKK_gauge (casimirSM i) + (1 / 3 : ℚ) * (nH : ℚ) * dynkinHiggsSM i) ∧
    ((∀ nH : ℕ, B_KK_ratio nH = (5 * (21 + (nH : ℚ))) / (2 * (105 - (nH : ℚ)))) ∧
      (∀ nH : ℕ, nH < 105 →
        bKK_total nH 0 - bKK_total nH 1 = (105 - (nH : ℚ)) / 15 ∧
        0 < bKK_total nH 0 - bKK_total nH 1)) ∧
    (B_KK_ratio 0 = 1 / 2 ∧ B_KK_ratio 1 = 55 / 104) ∧
    ((∀ {m n : ℕ}, m < 105 → n < 105 →
        B_KK_ratio n - B_KK_ratio m =
          (315 * ((n : ℚ) - (m : ℚ))) / ((105 - (n : ℚ)) * (105 - (m : ℚ)))) ∧
      (∀ {m n : ℕ}, m < n → n < 105 → B_KK_ratio m < B_KK_ratio n)) ∧
    ((B_KK_ratio 7 = 5 / 7 ∧ B_KK_ratio 7 < B_obs_MZ) ∧
      (∀ nH : ℕ, nH ≤ 7 → B_KK_ratio nH < B_obs_MZ) ∧
      (B_KK_ratio 8 = 145 / 194 ∧ B_obs_MZ < B_KK_ratio 8) ∧
      (∀ nH : ℕ, nH < 105 → (B_obs_MZ < B_KK_ratio nH ↔ 8 ≤ nH)) ∧
      (∀ (nH : ℕ), nH ≤ 7 → ∀ (t logKK Δb4 ΔbKK : ℚ), 0 ≤ t → 0 ≤ logKK → 0 < t + logKK →
        (((b2_SM + Δb4) - (b3_SM + Δb4)) * t +
          ((bKK_total nH 1 + ΔbKK) - (bKK_total nH 2 + ΔbKK)) * logKK) /
        (((b1_SM + Δb4) - (b2_SM + Δb4)) * t +
          ((bKK_total nH 0 + ΔbKK) - (bKK_total nH 1 + ΔbKK)) * logKK) < B_obs_MZ) ∧
      (B_KK_MSSM = 5 / 6 ∧ B_obs_MZ < B_KK_MSSM)) :=
  ⟨bKK_total_eq_gauge_plus_higgs, B_KK_ratio_closed_form, B_KK_ratio_zero_one,
   B_KK_ratio_strictMono, non_susy_5d_B_ratio_nogo⟩

end NonSusy5DBRatioNoGoAndBulkHiggsThreshold

/-! ## Registered Rung-2 NodeMeta Entries (1-for-1 with the 4 Headline Theorems) -/

section RegisteredNodes

def node_four_diamond_reflection_geometry_and_chair_hexagon_classification : NodeMeta :=
  { decl := ``four_diamond_reflection_geometry_and_chair_hexagon_classification,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 4D zero-sum hyperplane H4Submodule ⊂ ℝ⁵, S₅ representation permH4, 4-simplex bonds bond4R/bond4Z, and 30 canonical unoriented chair hexagons unorientedChairHex4 with vertex sets chairHex4VertexSet from Module 44; root-hyperplane reflection refl01 = Equiv.swap 0 1, linear map theta01 = permH4 refl01, time axis u01 = bond4R 0 - bond4R 1 = (5,-5,0,0,0), fixed spatial hyperplane Pi01 = {v ∈ H₄ | theta01 v = v}, signed integer height height01Z, and reflection map refl01UnorientedHex",
      "SCOPE: proves theta01 is an orthogonal involution on ℝ⁵ and H₄; proves exact orthogonal direct-sum eigenspace split H₄ = Pi01 ⊕ timeAxis01 (Module.finrank ℝ Pi01 = 3, Module.finrank ℝ timeAxis01 = 1, v ∈ Pi01 ↔ v 0 = v 1 ↔ v · u01 = 0, unique decomposition v = v_s + t • u01); proves theta01 swaps bond4R 0 ↔ bond4R 1 and fixes bond4R 2, 3, 4 ∈ Pi01; proves exact equivariance of chairHex4VertexSet under refl01Z and exact disjoint partition of all 30 unorientedChairHex4 into 3 in-plane (pointwise fixed, height01Z = 0) + 9 two-bond crossing (3 self-conjugate (0,c,1) where refl01 acts as exact orientation reversal + 6 asymmetric (0,1,c)↔(1,0,c) with distinct vertex sets) + 18 single-bond half-plane (9 pairs swapping 0-type ↔ 1-type); proves a chair hexagon straddles both strict half-spaces {height01Z > 0} and {height01Z < 0} iff it lies in the 3 self-conjugate crossing hexagons (all other 27 lie in one closed half-space); does NOT construct an infinite-volume lattice gauge measure"
    ],
    title := "4D 4-DIAMOND ROOT-HYPERPLANE REFLECTION Θ_{01} = swap(0, 1) (H₄ = Π_{01} ⊕ ℝ·u_{01}, finrank = 3 + 1) & EXACT 30 = 3 + (3 + 6) + 18 CHAIR-HEXAGON REFLECTION / STRADDLING CLASSIFICATION",
    paper := "Foundation/Rung2_Matter_3D/FourDiamondReflectionPositivityAndRepSplitUnification.lean (Module 45, Part 1)" }

def node_finite_gibbs_os_reflection_positivity_and_transfer_spectrum : NodeMeta :=
  { decl := ``finite_gibbs_os_reflection_positivity_and_transfer_spectrum,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: arbitrary finite half-space configuration space Ω ([Fintype Ω]) with doubled space Ω × Ω, time-reflection involution osTimeRefl (x₊, x₋) = (x₋, x₊), rank-1 cross-plane kernel osRank1Kernel c A x y = ∑_k c_k A_k(x) A_k(y), finite Gibbs weight osGibbsWeight p c A (x₊, x₋) = p(x₊) p(x₋) exp(osRank1Kernel c A x₊ x₋), complex self-conjugate Wilson-type weight exp(∑_k c_k Re(B_k(x₊)* B_k(x₋))), and transfer matrix osTransferMatrix p c A on Fin n",
      "SCOPE: proves Schur-product power positivity 0 ≤ ∑ f_x f_y K(x, y)^n for all n : ℕ when c_k ≥ 0; proves exponential-kernel PSD via HasSum.nonneg; proves time-reflection invariance, weight & partition-function nonnegativity (using p ≥ 0), and Osterwalder–Schrader reflection positivity for all real observables (raw and Z-normalized) and all complex observables (im = 0, 0 ≤ re); extends immediately to complex self-conjugate couplings exp(∑ c_k Re(B_k* B_k)); proves sharp negative-coupling counterexample on Fin 2 with c = -1 giving 2(e⁻¹ - e) < 0; proves every real symmetric PSD matrix (and specifically every osTransferMatrix p c A with c_k ≥ 0) is PosSemidef with all spectral-theorem and eigenpair real eigenvalues ≥ 0 (zero negative-norm ghost states); does NOT construct infinite-volume thermodynamic limits or Minkowski Wightman fields"
    ],
    title := "ABSTRACT FINITE-STATE OSTERWALDER–SCHRADER REFLECTION POSITIVITY (REAL & COMPLEX OBSERVABLES, COMPLEX SELF-CONJUGATE COUPLINGS, SHARP c < 0 COUNTEREXAMPLE & NONNEGATIVE TRANSFER-MATRIX SPECTRUM)",
    paper := "Foundation/Rung2_Matter_3D/FourDiamondReflectionPositivityAndRepSplitUnification.lean (Module 45, Part 2)" }

def node_sm_rep_split_linear_system_and_planck_hierarchy : NodeMeta :=
  { decl := ``sm_rep_split_linear_system_and_planck_hierarchy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: exact 3×3 rational 1-generation SM representation-split Dynkin matrix repSplitMatrix = [[1/10, 1, 9/10], [3/2, 0, 1/2], [1, 1, 0]] for (Q_L, u_R^c ⊕ d_R^c, L_L ⊕ e_R^c) against (U(1)_Y, SU(2)_L, SU(3)_c), explicit inverse repSplitInv, linear maps repSplitMap / repSplitSolve, Module 44's dynkinWeyl1GenSM, and 2-loop SM Planck rational inputs (331867/10000, 492009/10000, 529689/10000)",
      "SCOPE: verifies all 9 entries of repSplitMatrix from raw SM quantum numbers and ties row sums directly to Module 44's dynkinWeyl1GenSM i = 2; proves Matrix.det repSplitMatrix = 9/5 ≠ 0, two-sided inverse repSplitInv, closed-form coordinate solutions, and exact linear bijection; proves uniform couplings (a, a, a) hold iff wQ = wud = wLe ∧ a = 2 wQ; characterizes the exact positive bulk-weight cone (wQ, wud, wLe > 0) and strict ordering cone (wQ > wud > wLe > 0) by linear inequalities in (a₁, a₂, a₃); proves at the 2-loop SM Planck inputs wQ = 5417191/180000 (≈ 30.10), wud = 4117211/180000 (≈ 22.87), wLe = 486917/60000 (≈ 8.12) with wQ > wud > wLe > 0, wQ / wLe > 37/10 (< 371/100), and exact reconstruction; does NOT derive bulk fermion localization profiles dynamically"
    ],
    title := "EXACT SM REPRESENTATION-SPLIT ROUTE D′ LINEAR SYSTEM (det = 9/5, EXACT INVERSE, POSITIVE CONE & 2-LOOP SM PLANCK HIERARCHY w = (30.10, 22.87, 8.12), wQ / wLe > 3.7)",
    paper := "Foundation/Rung2_Matter_3D/FourDiamondReflectionPositivityAndRepSplitUnification.lean (Module 45, Part 3)" }

def node_non_susy_5d_b_ratio_nogo_and_bulk_higgs_threshold : NodeMeta :=
  { decl := ``non_susy_5d_b_ratio_nogo_and_bulk_higgs_threshold,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 5D non-SUSY KK beta coefficients bKK_total nH = (nH/10, -7 + nH/6, -21/2) for nH : ℕ bulk Higgs doublets, Module 44's b1_SM, b2_SM, b3_SM, bKK_gauge, casimirSM, dynkinHiggsSM, ratio B_KK_ratio nH = (b₂ - b₃)/(b₁ - b₂), observed benchmark B_obs_MZ = 7172/10000, and 5D MSSM DDG beta vector bKK_MSSM = (3/5, -3, -6) with ratio B_KK_MSSM",
      "SCOPE: proves exact bridge bKK_total nH i = bKK_gauge (casimirSM i) + (1/3) nH dynkinHiggsSM i; proves unconditional closed form B_KK_ratio nH = 5(21 + nH)/(2(105 - nH)) with strictly positive denominator for nH < 105, B_KK_ratio 0 = 1/2, B_KK_ratio 1 = 55/104, exact increment identity, and strict monotonicity on nH < 105; proves EXP-LP-040's exact non-SUSY 5D B-ratio no-go: B_KK_ratio 7 = 5/7 < 7172/10000 and ∀ nH ≤ 7, B_KK_ratio nH < 7172/10000, while B_KK_ratio 8 = 145/194 > 7172/10000 (exact threshold 8 ≤ nH on nH < 105); proves every positive 4D SM + 5D KK running mediant trajectory (with arbitrary universal bulk-fermion shifts Δb₄, Δb_KK) stays strictly below 7172/10000 for all nH ≤ 7; contrasts against 5D MSSM DDG B_KK_MSSM = 5/6 > 7172/10000; does NOT compute 2-loop KK thresholds or proton-decay lifetimes"
    ],
    title := "EXACT EXP-LP-040 NON-SUSY 5D B-RATIO NO-GO (∀ nH ≤ 7, B_KK(nH) ≤ 5/7 < 0.7172 & 4D+5D MEDIANT OBSTRUCTION VS. nH = 8 THRESHOLD 145/194 & 5D MSSM 5/6)",
    paper := "Foundation/Rung2_Matter_3D/FourDiamondReflectionPositivityAndRepSplitUnification.lean (Module 45, Part 4)" }

end RegisteredNodes

end Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification
