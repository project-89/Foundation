/-
Rung 0 (mathematics, used by the organism's controller) — IDENTITY BY COHERENCE: A MERGE IS A COHERENT UNION, THE
COHERENCE DEFICIT ADDS OVER A MERGE, AND THE SPLIT BUDGET BELONGS TO THE WORLD.

THE ORGANISM PIECE (v15/DESIGN.md 10, 10.9–10.11). "Identity is maintained by coherence: split a register whose own
hearings are not one tune, merge registers whose combined hearings are one tune." A register's hearings are unit
vectors u_i; their resultant Σ u_i measures how much they are one tune. For n hearings of ONE stimulus whose distinct
pairs overlap ρ, the resultant's squared norm is the pure level n(1 + (n − 1)ρ) (`PrototypeCentroidLaw.norm_sq_sum`).
d219 merges two registers when their resultants' normalized inner product (the centroid overlap) reaches the tier
(1 + ρ₀)/2 · same(n₁, n₂) (`DuplicateHygiene`, applied to hearings instead of keys).

WHAT IS PROVEN (kernel-checked; Mathlib + IdentitySpending):
* `norm_sq_resultant_union`: for disjoint populations, ‖Σ_{S∪T}‖² = ‖Σ_S‖² + ‖Σ_T‖² + 2⟪Σ_S, Σ_T⟫.
* `union_level_iff_overlap`: the union reaches a resultant level θ iff the centroid overlap reaches
  (θ − ‖Σ_S‖² − ‖Σ_T‖²)/(2‖Σ_S‖‖Σ_T‖). A threshold on the centroid overlap IS a threshold on the union's coherence,
  but the level it certifies depends on the parts' own resultants.
* `union_deficit`: THE DEFICIT ADDS. With deficit(P) = ‖Σ_P‖² − pure level(|P|):
  deficit(S ∪ T) = deficit(S) + deficit(T) + 2(⟪Σ_S, Σ_T⟫ − |S||T|ρ).
  A cross-overlap rule controls only the last term; an impure part's own deficit passes straight into the union.
* `union_pure_iff_cross`: if both parts sit at the pure level, the union sits at the pure level iff the cross inner
  product is the same-stimulus value |S||T|ρ. Only then is "centroid overlap at same" the same as "one tune".
* `norm_sq_resultant_equiOn`, `inner_resultant_const`, `cotenant_norm_sq`, `cotenant_cross`: the co-tenant block
  model (a register holding |A| hearings of one stimulus and |B| of another at cross overlap x, against a pure register
  T of the second stimulus), exactly.
* `lopsided_cotenant_passes_tier`: AT THE MODEL'S EXPECTED VALUES (ρ = 1/2, code overlap 2/3 so x = 1/3, |A| = 8,
  |B| = 24, |T| = 32), the co-tenant's centroid overlap with T clears d219's tier (19/20)·same(32, 32), while the union
  falls below the pure level for 64 hearings. The cross-overlap merge accepts an impure union: a lopsided co-tenant
  merges into the pure register of its majority stimulus (the minority stimulus can lose its register).
* `worldLevel_hasSum`, `familywise_world_le`: the per-world split budget. The k-th purity look at the r-th register
  life gets b·w(r)·w(k), w the Basel weights (`IdentitySpending.runWeight`); the levels over every look of every
  register life sum to exactly b, so the world's false-split risk is at most b (d217 spent α_late per register:
  about 0.5–0.7 expected false splits per world, P(at least one) about 0.4–0.5).

SCOPE (do not round up):
- Expected values in the equicorrelated (block) model, as `PrototypeCentroidLaw` and `DuplicateHygiene`; sampling
  spread is not modelled. The block Gram matrix is realized by u_i = √ρ s_(stimulus of i) + √(1 − ρ) e_i with
  orthonormal e_i and ⟪s_α, s_β⟫ = x/ρ (not constructed here).
- The organism takes the modulus of complex overlaps; this file works with real inner products.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.IdentitySpending

namespace Foundation.Rung0.CoherencePartition

open Finset RealInnerProductSpace Foundation.Meta Foundation.Rung0.IdentitySpending

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {ι : Type*} [DecidableEq ι]

/-- The resultant of a population of hearings. -/
def resultant (u : ι → E) (S : Finset ι) : E := ∑ i ∈ S, u i

/-- The pure level: the squared resultant of n hearings of one stimulus whose distinct pairs overlap ρ. -/
def pureLevel (ρ : ℝ) (n : ℕ) : ℝ := n * (1 + ((n : ℝ) - 1) * ρ)

/-- The same-stimulus centroid overlap of two pure populations of sizes n₁, n₂ (the L1 law's key-to-key form). -/
noncomputable def sameOverlap (ρ : ℝ) (n₁ n₂ : ℕ) : ℝ :=
  (n₁ : ℝ) * n₂ * ρ / Real.sqrt (pureLevel ρ n₁ * pureLevel ρ n₂)

/-! ## The union identity and its two readings -/

/-- **THE UNION IDENTITY.** -/
theorem norm_sq_resultant_union (u : ι → E) {S T : Finset ι} (h : Disjoint S T) :
    ‖resultant u (S ∪ T)‖ ^ 2 =
      ‖resultant u S‖ ^ 2 + ‖resultant u T‖ ^ 2 + 2 * ⟪resultant u S, resultant u T⟫ := by
  unfold resultant
  rw [Finset.sum_union h, norm_add_sq_real]
  ring

/-- **A CENTROID-OVERLAP THRESHOLD IS A UNION-COHERENCE THRESHOLD**, at a level that depends on the parts. -/
theorem union_level_iff_overlap (u : ι → E) {S T : Finset ι} (h : Disjoint S T)
    (ha : 0 < ‖resultant u S‖) (hb : 0 < ‖resultant u T‖) (θ : ℝ) :
    θ ≤ ‖resultant u (S ∪ T)‖ ^ 2 ↔
      (θ - ‖resultant u S‖ ^ 2 - ‖resultant u T‖ ^ 2) / (2 * (‖resultant u S‖ * ‖resultant u T‖)) ≤
        ⟪resultant u S, resultant u T⟫ / (‖resultant u S‖ * ‖resultant u T‖) := by
  rw [norm_sq_resultant_union u h]
  set a := ‖resultant u S‖
  set b := ‖resultant u T‖
  set x := ⟪resultant u S, resultant u T⟫
  have hab : 0 < a * b := mul_pos ha hb
  rw [div_le_div_iff₀ (by positivity) hab]
  constructor
  · intro h1
    have h2 : θ - a ^ 2 - b ^ 2 ≤ 2 * x := by linarith
    nlinarith [mul_le_mul_of_nonneg_right h2 hab.le]
  · intro h1
    have h3 : θ - a ^ 2 - b ^ 2 - 2 * x ≤ 0 := by
      by_contra hc
      push Not at hc
      nlinarith [mul_pos hc hab]
    linarith

/-- **THE DEFICIT ADDS OVER A MERGE.** -/
theorem union_deficit (u : ι → E) {S T : Finset ι} (h : Disjoint S T) (ρ : ℝ) :
    ‖resultant u (S ∪ T)‖ ^ 2 - pureLevel ρ (S ∪ T).card =
      (‖resultant u S‖ ^ 2 - pureLevel ρ S.card) + (‖resultant u T‖ ^ 2 - pureLevel ρ T.card) +
        2 * (⟪resultant u S, resultant u T⟫ - S.card * T.card * ρ) := by
  rw [norm_sq_resultant_union u h, Finset.card_union_of_disjoint h]
  unfold pureLevel
  push_cast
  ring

/-- **AT THE PURE LEVEL, MERGE = ONE TUNE.** If both parts sit at the pure level, the union does iff the cross inner
product is the same-stimulus value. -/
theorem union_pure_iff_cross (u : ι → E) {S T : Finset ι} (h : Disjoint S T) (ρ : ℝ)
    (hS : ‖resultant u S‖ ^ 2 = pureLevel ρ S.card) (hT : ‖resultant u T‖ ^ 2 = pureLevel ρ T.card) :
    ‖resultant u (S ∪ T)‖ ^ 2 = pureLevel ρ (S ∪ T).card ↔
      ⟪resultant u S, resultant u T⟫ = S.card * T.card * ρ := by
  have hd := union_deficit u h ρ
  rw [hS, hT] at hd
  constructor
  · intro h1; linarith
  · intro h1; linarith

/-! ## The co-tenant block model -/

/-- An equicorrelated population on a finset: unit hearings whose distinct pairs overlap ρ. -/
def EquiOn (u : ι → E) (A : Finset ι) (ρ : ℝ) : Prop :=
  ∀ i ∈ A, ∀ j ∈ A, ⟪u i, u j⟫ = if i = j then 1 else ρ

theorem row_sum_equiOn {u : ι → E} {A : Finset ι} {ρ : ℝ} (h : EquiOn u A ρ) {i : ι} (hi : i ∈ A) :
    ∑ j ∈ A, ⟪u i, u j⟫ = 1 + ((A.card : ℝ) - 1) * ρ := by
  rw [Finset.sum_congr rfl (fun j hj => h i hi j hj)]
  have e : ∀ j, (if i = j then (1:ℝ) else ρ) = ρ + (if i = j then 1 - ρ else 0) := by
    intro j; split_ifs <;> ring
  rw [Finset.sum_congr rfl (fun j _ => e j), Finset.sum_add_distrib, Finset.sum_ite_eq, if_pos hi]
  simp only [Finset.sum_const, nsmul_eq_mul]
  ring

/-- A pure population sits at the pure level. -/
theorem norm_sq_resultant_equiOn {u : ι → E} {A : Finset ι} {ρ : ℝ} (h : EquiOn u A ρ) :
    ‖resultant u A‖ ^ 2 = pureLevel ρ A.card := by
  unfold resultant pureLevel
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  rw [Finset.sum_congr rfl (fun i hi => (show ⟪u i, ∑ j ∈ A, u j⟫ = 1 + ((A.card : ℝ) - 1) * ρ by
    rw [inner_sum]; exact row_sum_equiOn h hi))]
  simp only [Finset.sum_const, nsmul_eq_mul]

omit [DecidableEq ι] in
/-- Two populations whose cross pairs all overlap x. -/
theorem inner_resultant_const {u : ι → E} {A B : Finset ι} {x : ℝ}
    (h : ∀ i ∈ A, ∀ j ∈ B, ⟪u i, u j⟫ = x) :
    ⟪resultant u A, resultant u B⟫ = A.card * B.card * x := by
  unfold resultant
  rw [sum_inner]
  rw [Finset.sum_congr rfl (fun i hi => by
    rw [inner_sum, Finset.sum_congr rfl (fun j hj => h i hi j hj)])]
  simp only [Finset.sum_const, nsmul_eq_mul]
  ring

/-- **A CO-TENANT REGISTER'S RESULTANT**: |A| hearings of one stimulus and |B| of another at cross overlap x. -/
theorem cotenant_norm_sq {u : ι → E} {A B : Finset ι} {ρ x : ℝ} (hAB : Disjoint A B)
    (hA : EquiOn u A ρ) (hB : EquiOn u B ρ) (hx : ∀ i ∈ A, ∀ j ∈ B, ⟪u i, u j⟫ = x) :
    ‖resultant u (A ∪ B)‖ ^ 2 = pureLevel ρ A.card + pureLevel ρ B.card + 2 * (A.card * B.card * x) := by
  rw [norm_sq_resultant_union u hAB, norm_sq_resultant_equiOn hA, norm_sq_resultant_equiOn hB,
    inner_resultant_const hx]

/-- **A CO-TENANT AGAINST A PURE REGISTER OF ITS SECOND STIMULUS.** -/
theorem cotenant_cross {u : ι → E} {A B T : Finset ι} {ρ x : ℝ} (hAB : Disjoint A B)
    (hAT : ∀ i ∈ A, ∀ j ∈ T, ⟪u i, u j⟫ = x) (hBT : ∀ i ∈ B, ∀ j ∈ T, ⟪u i, u j⟫ = ρ) :
    ⟪resultant u (A ∪ B), resultant u T⟫ = A.card * T.card * x + B.card * T.card * ρ := by
  have e : resultant u (A ∪ B) = resultant u A + resultant u B := by
    unfold resultant; rw [Finset.sum_union hAB]
  rw [e, inner_add_left, inner_resultant_const hAT, inner_resultant_const hBT]

/-- **THE CROSS-OVERLAP MERGE ACCEPTS AN IMPURE UNION** (at the co-tenant model's expected values: ρ = 1/2, code
overlap 2/3 so x = 1/3, a register of 8 + 24 hearings against a pure register of 32 hearings of its majority
stimulus). Its centroid overlap clears d219's tier (19/20)·same(32, 32), and the union falls below the pure level for
64 hearings. -/
theorem lopsided_cotenant_passes_tier {u : ι → E} {A B T : Finset ι} (hAB : Disjoint A B)
    (hST : Disjoint (A ∪ B) T)
    (hA : EquiOn u A (1 / 2)) (hB : EquiOn u B (1 / 2)) (hT : EquiOn u T (1 / 2))
    (hxAB : ∀ i ∈ A, ∀ j ∈ B, ⟪u i, u j⟫ = 1 / 3) (hxAT : ∀ i ∈ A, ∀ j ∈ T, ⟪u i, u j⟫ = 1 / 3)
    (hBT : ∀ i ∈ B, ∀ j ∈ T, ⟪u i, u j⟫ = 1 / 2)
    (hcA : A.card = 8) (hcB : B.card = 24) (hcT : T.card = 32) :
    19 / 20 * sameOverlap (1 / 2) 32 32 ≤
        ⟪resultant u (A ∪ B), resultant u T⟫ / (‖resultant u (A ∪ B)‖ * ‖resultant u T‖) ∧
      ‖resultant u ((A ∪ B) ∪ T)‖ ^ 2 < pureLevel (1 / 2) 64 := by
  have hS2 := cotenant_norm_sq hAB hA hB hxAB
  have hT2 := norm_sq_resultant_equiOn hT
  have hX := cotenant_cross (T := T) hAB hxAT hBT
  rw [hcA, hcB] at hS2
  rw [hcT] at hT2
  rw [hcA, hcB, hcT] at hX
  have eS : ‖resultant u (A ∪ B)‖ ^ 2 = 464 := by rw [hS2]; unfold pureLevel; norm_num
  have eT : ‖resultant u T‖ ^ 2 = 528 := by rw [hT2]; unfold pureLevel; norm_num
  have eX : ⟪resultant u (A ∪ B), resultant u T⟫ = 1408 / 3 := by rw [hX]; norm_num
  have nS : ‖resultant u (A ∪ B)‖ = Real.sqrt 464 := by
    rw [← eS, Real.sqrt_sq (norm_nonneg _)]
  have nT : ‖resultant u T‖ = Real.sqrt 528 := by
    rw [← eT, Real.sqrt_sq (norm_nonneg _)]
  refine ⟨?_, ?_⟩
  · -- tier: (19/20) · 512/528 ≤ (1408/3)/√(464·528)
    have hsame : sameOverlap (1 / 2) 32 32 = 512 / 528 := by
      unfold sameOverlap pureLevel
      have : Real.sqrt (((32:ℕ):ℝ) * (1 + (((32:ℕ):ℝ) - 1) * (1 / 2)) * (((32:ℕ):ℝ) * (1 + (((32:ℕ):ℝ) - 1) * (1 / 2))))
          = 528 := by
        rw [show (((32:ℕ):ℝ) * (1 + (((32:ℕ):ℝ) - 1) * (1 / 2)) * (((32:ℕ):ℝ) * (1 + (((32:ℕ):ℝ) - 1) * (1 / 2))))
          = (528:ℝ) ^ 2 by norm_num]
        exact Real.sqrt_sq (by norm_num)
      rw [this]; norm_num
    rw [hsame, eX, nS, nT, ← Real.sqrt_mul (by norm_num)]
    have hP : (0:ℝ) < Real.sqrt (464 * 528) := Real.sqrt_pos.mpr (by norm_num)
    rw [le_div_iff₀ hP]
    -- (19/20)(512/528) √244992 ≤ 1408/3  ⇐  ((19/20)(512/528))² · 244992 ≤ (1408/3)²
    have hsq : Real.sqrt (464 * 528) ≤ 1408 / 3 / (19 / 20 * (512 / 528)) := by
      rw [Real.sqrt_le_left (by norm_num)]
      norm_num
    have hpos : (0:ℝ) < 19 / 20 * (512 / 528) := by norm_num
    calc 19 / 20 * (512 / 528) * Real.sqrt (464 * 528)
        ≤ 19 / 20 * (512 / 528) * (1408 / 3 / (19 / 20 * (512 / 528))) :=
          mul_le_mul_of_nonneg_left hsq hpos.le
      _ = 1408 / 3 := by field_simp
  · -- the union is impure: 464 + 528 + 2·1408/3 < 64·(1 + 63/2)
    rw [norm_sq_resultant_union u hST, eS, eT, eX]
    unfold pureLevel
    norm_num

/-! ## The split budget belongs to the world -/

theorem runWeight_nonneg (r : ℕ) : 0 ≤ runWeight r := by
  unfold runWeight; positivity

/-- The level of the k-th purity look at the r-th register life: b·w(r)·w(k). -/
noncomputable def worldLevel (b : ℝ) (p : ℕ × ℕ) : ℝ := b * (runWeight p.1 * runWeight p.2)

/-- **THE WORLD'S LEVELS SUM TO b** (Basel twice). -/
theorem worldLevel_hasSum (b : ℝ) : HasSum (worldLevel b) b := by
  have h1 := runWeight_hasSum
  have hs : Summable fun p : ℕ × ℕ => runWeight p.1 * runWeight p.2 :=
    Summable.mul_of_nonneg h1.summable h1.summable (fun r => runWeight_nonneg r) (fun r => runWeight_nonneg r)
  have hprod : HasSum (fun p : ℕ × ℕ => runWeight p.1 * runWeight p.2) (1 * 1) := h1.mul h1 hs
  rw [mul_one] at hprod
  have := hprod.mul_left b
  rw [mul_one] at this
  exact this

/-- **THE WORLD'S FALSE-SPLIT RISK IS AT MOST b.** If the false-split probability of every look at every register
life is within its world level, the total over the world's life is at most b. -/
theorem familywise_world_le {b : ℝ} (p : ℕ × ℕ → ℝ) (hp : ∀ q, p q ≤ worldLevel b q) (hs : Summable p) :
    ∑' q, p q ≤ b := by
  have := hs.tsum_le_tsum hp (worldLevel_hasSum b).summable
  rwa [(worldLevel_hasSum b).tsum_eq] at this

/-! ## Registered nodes -/

def node_union_level_iff_overlap : NodeMeta :=
  { decl := ``union_level_iff_overlap, rung := 0, kind := .proven, root := .mathematics,
    title := "A centroid-overlap threshold between two populations is a threshold on the coherence of their union, at a level set by the parts' own resultants",
    paper := "CoherencePartition.lean; v15/DESIGN.md 10.11 (d219 merge by own population)" }

def node_union_deficit : NodeMeta :=
  { decl := ``union_deficit, rung := 0, kind := .proven, root := .mathematics,
    title := "THE COHERENCE DEFICIT ADDS OVER A MERGE: deficit(S u T) = deficit(S) + deficit(T) + 2(<S,T> - |S||T|rho)",
    paper := "CoherencePartition.lean; v15/DESIGN.md 10.11" }

def node_union_pure_iff_cross : NodeMeta :=
  { decl := ``union_pure_iff_cross, rung := 0, kind := .proven, root := .mathematics,
    title := "Parts at the pure level: their union is one tune iff their cross inner product is the same-stimulus value",
    paper := "CoherencePartition.lean" }

def node_lopsided_cotenant_passes_tier : NodeMeta :=
  { decl := ``lopsided_cotenant_passes_tier, rung := 0, kind := .proven, root := .mathematics,
    title := "At the co-tenant model's expected values a lopsided co-tenant (8 + 24) clears the merge tier against the pure register of its majority stimulus while the union is impure",
    paper := "CoherencePartition.lean; v15/DESIGN.md 10.11 (d219 world 108)" }

def node_familywise_world_le : NodeMeta :=
  { decl := ``familywise_world_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Per-world split budget: levels b w(r) w(k) over every look k of every register life r sum to b, so the world's false-split risk is at most b",
    paper := "CoherencePartition.lean; IdentitySpending.lean; v15/DESIGN.md 10.9-10.11" }

end Foundation.Rung0.CoherencePartition
