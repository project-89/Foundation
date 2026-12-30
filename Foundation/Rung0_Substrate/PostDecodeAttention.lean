/-
# Bounding one pruned attention read after decoding

PROVEN (Lean 4). Fix the decoded rows and scores and retain a nonempty subset.
The change in the renormalized readout is controlled by the *total* omitted
mass. A single small logit would not suffice. The proof works in any real
normed space, in particular with the Euclidean norm on a value head.

For the standard omitted-mass estimate see Lemma 9 of Stanford MS&E 319,
https://web.stanford.edu/class/msande319/lectures/lecture-5-notes.pdf .
Here we also derive a sufficient test from a retained hot subset, a cover
of skipped rows and bounds on decoded key norms and decay. See
`certified_readout` for the composition with Module 20 and
`SignedRampEnvelope.signed_row_norm_le` for one possible source of row bounds.

HARD BOUNDARY (do not round up)
* Both readouts use the same already-decoded data. A bound on the original
  keys need not hold after decoding. No comparison to an uncompressed model.
* Exact real arithmetic. A runtime must justify its bounds, mask, score scale,
  coverage of skipped rows and dense recomputation separately. No claim about
  floating-point reductions, a cache implementation, latency or later tokens.
* This is a static readout. There are no plastic couplings or ascent claims.
-/
import Foundation.Rung0_Substrate.RingBufferRoPEKVShareLaws

namespace Foundation.Rung0.PostDecodeAttention

open Finset Foundation.Meta
open scoped InnerProductSpace

noncomputable section

variable {ι E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Unnormalized mass. Scores can already include a common shift. -/
def mass (s : ι → ℝ) (A : Finset ι) : ℝ := ∑ i ∈ A, Real.exp (s i)

/-- Softmax read on exactly the rows in `A`, renormalized on those rows. -/
def readout (s : ι → ℝ) (v : ι → E) (A : Finset ι) : E :=
  (mass s A)⁻¹ • ∑ i ∈ A, Real.exp (s i) • v i

/-- The dense case is the existing ring-buffer readout, with Euclidean values. -/
theorem readout_univ {L D : ℕ} (s : Fin L → ℝ) (v : Fin L → EuclideanSpace ℝ (Fin D)) :
    (readout s v univ).ofLp =
      RingBufferRoPEKVShare.softmaxAttn s (fun i => (v i).ofLp) := by
  funext d
  let p : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] ℝ := EuclideanSpace.projₗ d
  change p (readout s v univ) = _
  rw [readout, map_smul, map_sum]
  simp only [map_smul, smul_eq_mul, mass, RingBufferRoPEKVShare.softmaxAttn, div_eq_inv_mul]
  rfl

private theorem mass_pos (s : ι → ℝ) {A : Finset ι} (ha : A.Nonempty) : 0 < mass s A :=
  sum_pos (fun _ _ => Real.exp_pos _) ha

private theorem mass_smul_readout (s : ι → ℝ) (v : ι → E) {A : Finset ι} (ha : A.Nonempty) :
    mass s A • readout s v A = ∑ i ∈ A, Real.exp (s i) • v i := by
  rw [readout, ← mul_smul, mul_inv_cancel₀ (mass_pos s ha).ne', one_smul]

private theorem weighted_norm_le (s : ι → ℝ) (v : ι → E) (A : Finset ι)
    {V : ℝ} (hv : ∀ i ∈ A, ‖v i‖ ≤ V) :
    ‖∑ i ∈ A, Real.exp (s i) • v i‖ ≤ mass s A * V := by
  rw [mass, sum_mul]
  refine (norm_sum_le _ _).trans (sum_le_sum fun i hi => ?_)
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
  exact mul_le_mul_of_nonneg_left (hv i hi) (Real.exp_pos _).le

/-- The sharp worst-case radius with a uniform post-decode value bound.
The complement can be empty. No discarded mean or division by its mass is needed. -/
theorem discarded_mass_bound [Fintype ι] [DecidableEq ι] (s : ι → ℝ) (v : ι → E)
    {K : Finset ι} (hk : K.Nonempty) {V : ℝ} (hv : ∀ i, ‖v i‖ ≤ V) :
    ‖readout s v K - readout s v univ‖ ≤
      2 * V * mass s Kᶜ / (mass s K + mass s Kᶜ) := by
  have hu := hk.mono (subset_univ K)
  have hden : mass s K + mass s Kᶜ = mass s univ := sum_add_sum_compl K _
  have hmean : ‖readout s v K‖ ≤ V := by
    apply le_of_mul_le_mul_left _ (mass_pos s hk)
    rw [← Real.norm_of_nonneg (mass_pos s hk).le, ← norm_smul, mass_smul_readout s v hk,
      Real.norm_of_nonneg (mass_pos s hk).le]
    exact weighted_norm_le s v K (fun i _ => hv i)
  have hid : mass s univ • (readout s v K - readout s v univ) =
      ∑ i ∈ Kᶜ, Real.exp (s i) • (readout s v K - v i) := by
    rw [smul_sub, mass_smul_readout s v hu, ← hden, add_smul, mass_smul_readout s v hk,
      ← sum_add_sum_compl K (fun i => Real.exp (s i) • v i)]
    simp only [smul_sub, sum_sub_distrib, ← sum_smul, mass, add_sub_add_left_eq_sub]
  rw [hden, le_div_iff₀ (mass_pos s hu), mul_comm, ← Real.norm_of_nonneg (mass_pos s hu).le,
    ← norm_smul, hid, mul_comm (2 * V)]
  apply weighted_norm_le s (fun i => readout s v K - v i)
  intro i _
  exact (norm_sub_le _ _).trans (by linarith [hv i])

private theorem rebase (s : ι → ℝ) (A : Finset ι) (m₀ m : ℝ) :
    Real.exp (m₀ - m) * mass (fun i => s i - m₀) A = mass (fun i => s i - m) A := by
  rw [mass, mul_sum, mass]
  apply sum_congr rfl
  intro i _
  rw [← Real.exp_add]
  congr 1
  ring

/-- With a new peak, add its unit contribution only when a retained row
outside the hot seed attains it. The old peak need only bound the hot scores. -/
theorem hot_seed_le [DecidableEq ι] (s : ι → ℝ) {H K : Finset ι} (hh : H ⊆ K) (m₀ m : ℝ)
    (h₀ : ∀ i ∈ H, s i ≤ m₀) (hp : m₀ < m → ∃ i ∈ K, s i = m) :
    Real.exp (m₀ - m) * mass (fun i => s i - m₀) H + (if m₀ < m then 1 else 0) ≤
      mass (fun i => s i - m) K := by
  have mono : ∀ A ⊆ K, mass (fun i => s i - m) A ≤ mass (fun i => s i - m) K :=
    fun _ ha => sum_le_sum_of_subset_of_nonneg ha (fun _ _ _ => (Real.exp_pos _).le)
  rw [rebase]
  split_ifs with h
  · obtain ⟨i, hi, hs⟩ := hp h
    have hn : i ∉ H := fun h' => by linarith [h₀ i h']
    have hi' := mono (insert i H) (insert_subset hi hh)
    simpa [mass, sum_insert hn, hs, add_comm] using hi'
  · simpa using mono H hh

/-- Charge an entire skipped block, including its cardinality. The query
is the one actually used and `B` must cover all decoded keys in the block.
A nondecreasing decay prefix lets the newest row supply `top`. -/
theorem block_mass_le {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    (A : Finset ι) (q : F) (k : ι → F) (G : ι → ℝ) (β now top m B : ℝ)
    (hk : ∀ i ∈ A, ‖k i‖ ≤ B) (hg : ∀ i ∈ A, G i ≤ top) :
    mass (fun i => β * ⟪q, k i⟫_ℝ - (now - G i) - m) A ≤
      A.card * Real.exp (|β| * ‖q‖ * B - (now - top) - m) := by
  rw [mass, ← nsmul_eq_mul]
  refine sum_le_card_nsmul _ _ _ fun i hi => Real.exp_le_exp.mpr ?_
  have hdot : β * ⟪q, k i⟫_ℝ ≤ |β| * ‖q‖ * B := by
    calc
      _ ≤ |β * ⟪q, k i⟫_ℝ| := le_abs_self _
      _ = |β| * |⟪q, k i⟫_ℝ| := abs_mul _ _
      _ ≤ |β| * (‖q‖ * B) := mul_le_mul_of_nonneg_left
        ((abs_real_inner_le_norm q (k i)).trans
          (mul_le_mul_of_nonneg_left (hk i hi) (norm_nonneg _))) (abs_nonneg _)
      _ = _ := (mul_assoc _ _ _).symm
  linarith [hg i hi]

/-- Combine local charges at different peaks. Blocks must cover all skipped
rows. Overlap is safe because all weights are nonnegative. -/
theorem covered_mass_le [DecidableEq ι] {σ : Type*}
    (s : ι → ℝ) (A : Finset ι) (blocks : Finset σ) (rows : σ → Finset ι)
    (m : ℝ) (peak U : σ → ℝ) (hcover : A ⊆ blocks.biUnion rows)
    (hcharge : ∀ b ∈ blocks, mass (fun i => s i - peak b) (rows b) ≤ U b) :
    mass (fun i => s i - m) A ≤ ∑ b ∈ blocks, Real.exp (peak b - m) * U b := by
  classical
  let f := fun i => Real.exp (s i - m)
  have subadd (T : Finset σ) : ∑ i ∈ T.biUnion rows, f i ≤ ∑ b ∈ T, ∑ i ∈ rows b, f i := by
    induction T using Finset.induction_on with
    | empty => simp
    | @insert b T hb ih =>
      rw [biUnion_insert, sum_insert hb]
      have hn : 0 ≤ ∑ i ∈ rows b ∩ T.biUnion rows, f i :=
        sum_nonneg fun _ _ => (Real.exp_pos _).le
      exact (le_add_of_nonneg_right hn).trans
        (sum_union_inter.le.trans (add_le_add_right ih _))
  refine (sum_le_sum_of_subset_of_nonneg hcover (f := f)
    (fun _ _ _ => (Real.exp_pos _).le)).trans ((subadd blocks).trans ?_)
  refine sum_le_sum fun b hb => ?_
  exact (rebase s (rows b) (peak b) m).symm.le.trans
    (mul_le_mul_of_nonneg_left (hcharge b hb) (Real.exp_pos _).le)

/-- Use the retained readout only on acceptance, otherwise recompute densely.
The test uses an upper bound `W` on discarded mass and a positive lower bound
`Z` on retained mass, both at the same score shift as `s`. -/
def guarded [Fintype ι] (s : ι → ℝ) (v : ι → E) (K : Finset ι) (Z W V ε : ℝ) : E :=
  if 2 * V * W ≤ ε * (Z + W) then readout s v K else readout s v univ

/-- End-to-end bound for the mathematical decision, including dense fallback. -/
theorem guarded_bound [Fintype ι] [DecidableEq ι] (s : ι → ℝ) (v : ι → E) (K : Finset ι)
    {Z W V ε : ℝ} (hε : 0 ≤ ε) (hv : ∀ i, ‖v i‖ ≤ V)
    (hz : 0 < Z) (hkeep : Z ≤ mass s K) (hskip : mass s Kᶜ ≤ W) :
    ‖guarded s v K Z W V ε - readout s v univ‖ ≤ ε := by
  unfold guarded
  split_ifs with h
  · have hk : K.Nonempty := by
      by_contra! hK
      simp [hK, mass] at hkeep
      exact hz.not_ge hkeep
    have hV := (norm_nonneg _).trans (hv hk.choose)
    have hn : 0 ≤ mass s Kᶜ := sum_nonneg fun _ _ => (Real.exp_pos _).le
    have hu := hn.trans hskip
    refine (discarded_mass_bound s v hk hv).trans ?_
    calc
      _ ≤ 2 * V * W / (Z + W) := by
        rw [div_le_div_iff₀ (add_pos_of_pos_of_nonneg (hz.trans_le hkeep) hn) (by positivity)]
        have hprod := mul_le_mul hskip hkeep hz.le hu
        nlinarith only [mul_le_mul_of_nonneg_left hprod hV]
      _ ≤ ε := (div_le_iff₀ (by positivity : 0 < Z + W)).mpr h
  · simpa using hε

/-- Opposing unit values at equal scores attain the factor two. The guard
accepts at equality and returns the dense output for the tighter tolerance. -/
theorem two_row_equality :
    let s : Fin 2 → ℝ := fun _ => 0
    let v : Fin 2 → ℝ := ![1, -1]
    let K : Finset (Fin 2) := {0}
    ‖readout s v K - readout s v univ‖ = 1 ∧
      2 * mass s Kᶜ / (mass s K + mass s Kᶜ) = 1 ∧
      guarded s v K 1 1 1 1 = 1 ∧ guarded s v K 1 1 1 (1/2) = 0 := by
  have hc : ({0} : Finset (Fin 2))ᶜ = {1} := by decide
  norm_num [hc, guarded, readout, mass, Fin.sum_univ_two]

/-- A complete certificate against the unshifted dense Module 20 readout.
The guard needs only hot mass and one uniform score bound per skipped block.
Neither accepted nor rejected reads assume a unit query or unit keys. -/
theorem certified_readout {L D : ℕ} {F σ : Type*}
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    (q : F) (k : Fin L → F) (v : Fin L → EuclideanSpace ℝ (Fin D))
    (G : Fin L → ℝ) (β now m₀ m V ε : ℝ) (H K : Finset (Fin L))
    (blocks : Finset σ) (rows : σ → Finset (Fin L)) (B top : σ → ℝ)
    (hh : H.Nonempty) (hsub : H ⊆ K) (hcover : Kᶜ ⊆ blocks.biUnion rows)
    (hk : ∀ b ∈ blocks, ∀ i ∈ rows b, ‖k i‖ ≤ B b)
    (hg : ∀ b ∈ blocks, ∀ i ∈ rows b, G i ≤ top b)
    (hv : ∀ i, ‖v i‖ ≤ V) (hε : 0 ≤ ε)
    (h₀ : ∀ i ∈ H, β * ⟪q, k i⟫_ℝ - (now - G i) ≤ m₀)
    (hp : m₀ < m → ∃ i ∈ K, β * ⟪q, k i⟫_ℝ - (now - G i) = m) :
    let s := fun i => β * ⟪q, k i⟫_ℝ - (now - G i)
    let Z := Real.exp (m₀ - m) * mass (fun i => s i - m₀) H + (if m₀ < m then 1 else 0)
    let W := ∑ b ∈ blocks, (rows b).card * Real.exp (|β| * ‖q‖ * B b - (now - top b) - m)
    ‖guarded (fun i => s i - m) v K Z W V ε -
      WithLp.toLp 2 (RingBufferRoPEKVShare.softmaxAttn s (fun i => (v i).ofLp))‖ ≤ ε := by
  intro s Z W
  have hd : readout (fun i => s i - m) v univ =
      WithLp.toLp 2 (RingBufferRoPEKVShare.softmaxAttn s (fun i => (v i).ofLp)) := by
    apply WithLp.ofLp_injective
    rw [readout_univ]
    exact RingBufferRoPEKVShare.softmax_attention_permutation_invariance_and_ring_readout_equiv.1
      s (fun i => (v i).ofLp) (-m)
  rw [← hd]
  refine guarded_bound _ _ _ hε hv ?_ (hot_seed_le s hsub m₀ m h₀ hp) ?_
  · exact add_pos_of_pos_of_nonneg (mul_pos (Real.exp_pos _) (mass_pos _ hh))
      (by split <;> norm_num)
  · have h := covered_mass_le s Kᶜ blocks rows m (fun _ => m)
      (fun b => (rows b).card * Real.exp (|β| * ‖q‖ * B b - (now - top b) - m))
      hcover (fun b hb => block_mass_le (rows b) q k G β now (top b) m (B b) (hk b hb) (hg b hb))
    simpa [W] using h

end

/-! ## Registry -/

def node_discarded_mass_bound : NodeMeta :=
  { decl := ``discarded_mass_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Renormalizing a nonempty retained subset changes a bounded softmax readout by at most twice the value radius times the discarded mass fraction",
    paper := "Foundation/Rung0_Substrate/PostDecodeAttention.lean" }

def node_hot_seed_le : NodeMeta :=
  { decl := ``hot_seed_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Rebased hot mass plus one for a strictly higher attained retained peak lower-bounds the retained denominator",
    paper := "Foundation/Rung0_Substrate/PostDecodeAttention.lean" }

def node_covered_mass_le : NodeMeta :=
  { decl := ``covered_mass_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Rebasing per-block exponential mass bounds gives an upper bound for any covered set, including overlapping blocks",
    paper := "Foundation/Rung0_Substrate/PostDecodeAttention.lean" }

def node_certified_readout : NodeMeta :=
  { decl := ``certified_readout, rung := 0, kind := .proven, root := .controller,
    title := "Single-head Euclidean error bound for block pruning with a retained hot seed, post-decode key and value bounds, decay envelopes and exact dense fallback",
    imports := ["SCOPE: exact arithmetic on identical decoded rows, no runtime or model quality guarantee"],
    paper := "Foundation/Rung0_Substrate/PostDecodeAttention.lean" }

#print axioms readout_univ
#print axioms discarded_mass_bound
#print axioms two_row_equality
#print axioms hot_seed_le
#print axioms block_mass_le
#print axioms covered_mass_le
#print axioms guarded_bound
#print axioms certified_readout

end Foundation.Rung0.PostDecodeAttention
