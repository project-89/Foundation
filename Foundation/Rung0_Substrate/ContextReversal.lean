import Foundation.Rung0_Substrate.ChiralSurvival
import Foundation.Rung0_Substrate.SpineTriad

/-! Exact real response laws. No quantization, scheduling policy or implementation assumptions.
The relative Gibbs weight below compares a neighbor of similarity c to a self score of one.
The unblocking inequality is a boundary on that weight, not a promise for every temperature. -/
namespace Foundation.Rung0.ContextReversal
open scoped RealInnerProductSpace
noncomputable section
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def conflict (κ : ℝ) (f s : E) :=
  max 0 (-2 * ⟪f,s⟫) / (κ + ‖f‖ ^ 2 + ‖s‖ ^ 2)

theorem conflict_bounds (κ : ℝ) (hκ : 0 < κ) (f s : E) :
    0 ≤ conflict κ f s ∧ conflict κ f s < 1 := by
  have hd : 0 < κ + ‖f‖ ^ 2 + ‖s‖ ^ 2 := by positivity
  unfold conflict
  refine ⟨div_nonneg (le_max_left _ _) hd.le, (div_lt_one hd).mpr (max_lt hd ?_)⟩
  nlinarith [norm_add_sq_real f s, sq_nonneg ‖f+s‖]

theorem conflict_isometry (Q : E ≃ₗᵢ[ℝ] E) (κ : ℝ) (f s : E) :
    conflict κ (Q f) (Q s) = conflict κ f s := by simp [conflict]

theorem conflict_agreement (κ : ℝ) (f s : E) (h : 0 ≤ ⟪f,s⟫) :
    conflict κ f s = 0 := by
  simp [conflict,h]

/-- Current cue is -a, the old trace is b. -/
def blend (a b w : ℝ) := (1-w)*(-a) + w*b

theorem familiarity_lock (a b w : ℝ) : 0 < blend a b w ↔ a < w*(a+b) := by
  unfold blend
  constructor <;> intro h <;> linarith

theorem attenuated_reversal (a b w d : ℝ) :
    blend a b (w*(1-d^2)) < 0 ↔ w*(1-d^2)*(a+b) < a := by
  unfold blend
  constructor <;> intro h <;> linarith

theorem reversal_witness :
    0 < blend 1 1 (3/4) ∧
    blend 1 1 (3/4 * (1 - conflict (1/4) (-1 : ℝ) 1 ^ 2)) < 0 := by
  norm_num [blend, conflict, Real.inner_apply]

/-- The response along a new orthogonal axis has score a, while the old
axis receives b plus a correlated leak. Both inequalities are strict. -/
theorem pooling_window {a b c β : ℝ} (hc : 0 < c)
    (lo : (1-c)*a < b) (hi : b < (1-c*Real.exp (β*(c-1)))*a) :
    a < b + max 0 c * a ∧ b + c*Real.exp (β*(c-1))*a < a := by
  rw [max_eq_right hc.le]
  constructor <;> linarith

theorem pooling_witness :
    let c : ℝ := 1/2
    let β := 2*Real.log 4
    (1-c)*1 < 3/4 ∧ 3/4 < (1-c*Real.exp (β*(c-1)))*1 := by
  dsimp
  rw [show 2*Real.log 4*(1/2-1) = -Real.log 4 by ring, Real.exp_neg,
    Real.exp_log (by norm_num)]
  norm_num

/-- An alternating included-middle term cancels collinear pairs. -/
def middle (a b c x y : E) := (⟪a,x⟫*⟪b,y⟫ - ⟪a,y⟫*⟪b,x⟫) • c

theorem conjunctive_middle (a b c : E) (h : ⟪a,b⟫ = 0)
    (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (L : E →ₗ[ℝ] E) (la : L a = 0) (lb : L b = 0) :
    (∀ u v : ℝ, L (u • a + v • b) = 0) ∧ middle a b c a b = c ∧
    (∀ x, middle a b c x x = 0) := by
  have h' : ⟪b,a⟫ = 0 := by rw [real_inner_comm,h]
  simp [middle,la,lb,h,h',ha,hb]

theorem middle_frame_budget (Q : E ≃ₗᵢ[ℝ] E) (a b c x y : E) :
    middle (Q a) (Q b) (Q c) (Q x) (Q y) = Q (middle a b c x y) ∧
    middle a b c x y + middle a b c y x = 0 := by
  constructor
  · simp [middle]
  · rw [middle,middle,← add_smul,sub_add_sub_cancel,sub_self,zero_smul]

def rankWrite (v k q : E) := ⟪k,q⟫ • v

/-- A single adjacent sum is blind to the far endpoint. Composition is not. -/
theorem transitive_gain (a b c : E) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1)
    (hba : ⟪b,a⟫ = 0) (hcb : ⟪c,b⟫ = 0) :
    ⟪c,rankWrite b a a + rankWrite c b a⟫ = 0 ∧
    rankWrite c b (rankWrite b a a) = c := by
  simp [rankWrite,ha,hb,hba,hcb]

/-- Independent changes of the domain and range frames commute with the factored sum. -/
theorem factored_frames {ι : Type} [Fintype ι] (U V : E ≃ₗᵢ[ℝ] E)
    (v k : ι → E) (x : E) :
    (∑ i, rankWrite (V (v i)) (U (k i)) (U x)) = V (∑ i, rankWrite (v i) (k i) x) := by
  simp [rankWrite,map_sum]

theorem uncancelled_key (Q : E ≃ₗᵢ[ℝ] E) (x : E) (hx : ‖x‖ = 1) :
    Q x + Q (-x) = 0 ∧ max ⟪Q x,Q x⟫ ⟪Q x,Q (-x)⟫ = 1 ∧
    rankWrite x x x + rankWrite (-x) (-x) x ≠ 0 := by
  have ne : x ≠ 0 := by intro h; simp [h] at hx
  have nz : x + x ≠ 0 := by rw [← two_smul ℝ]; exact smul_ne_zero two_ne_zero ne
  simp [rankWrite,hx,nz]

/-- Regularized radial response. The denominator is bounded away from zero. -/
def soft (ε : ℝ) (x : E) := (Real.sqrt (ε^2 + ‖x‖^2))⁻¹ • x

theorem soft_frame (Q : E ≃ₗᵢ[ℝ] E) (ε : ℝ) (x : E) : soft ε (Q x) = Q (soft ε x) := by
  simp [soft]

theorem soft_lipschitz {ε : ℝ} (hε : 0 < ε) (x y : E) :
    ε * ‖soft ε x - soft ε y‖ ≤ 2 * ‖x-y‖ := by
  let a := Real.sqrt (ε^2 + ‖x‖^2)
  let b := Real.sqrt (ε^2 + ‖y‖^2)
  have ax : a^2 = ε^2 + ‖x‖^2 := Real.sq_sqrt (by positivity)
  have byy : b^2 = ε^2 + ‖y‖^2 := Real.sq_sqrt (by positivity)
  have ae : ε ≤ a := by nlinarith [show 0 ≤ a from Real.sqrt_nonneg _]
  have be : ε ≤ b := by nlinarith [show 0 ≤ b from Real.sqrt_nonneg _]
  have ap := hε.trans_le ae
  have bp := hε.trans_le be
  have xa : ‖x‖ ≤ a := by nlinarith
  have yb : ‖y‖ ≤ b := by nlinarith
  have diff : |a-b| ≤ ‖x-y‖ := by
    apply le_of_mul_le_mul_right _ (show 0 < a+b by linarith)
    rw [← abs_of_pos (show 0 < a+b by linarith),← abs_mul,
        show (a-b)*(a+b) = (‖x‖-‖y‖)*(‖x‖+‖y‖) by nlinarith,
        abs_mul,abs_of_nonneg (by positivity : 0 ≤ ‖x‖+‖y‖),abs_of_pos (by linarith : 0 < a+b)]
    exact mul_le_mul (abs_norm_sub_norm_le x y) (by linarith) (by positivity) (norm_nonneg _)
  have sy : ‖soft ε y‖ ≤ 1 := by
    change ‖b⁻¹ • y‖ ≤ 1
    rw [norm_smul,Real.norm_eq_abs,abs_of_pos (inv_pos.mpr bp), inv_mul_le_iff₀ bp,mul_one]
    exact yb
  have ea : a • soft ε x = x := smul_inv_smul₀ ap.ne' x
  have eb : b • soft ε y = y := smul_inv_smul₀ bp.ne' y
  have eq : a • (soft ε x - soft ε y) = x-y + (b-a) • soft ε y := by
    rw [smul_sub,ea,sub_smul,eb]; abel
  apply (mul_le_mul_of_nonneg_right ae (norm_nonneg _)).trans
  rw [← Real.norm_of_nonneg ap.le, ← norm_smul,eq]
  have gap := norm_add_le (x-y) ((b-a) • soft ε y)
  rw [norm_smul,Real.norm_eq_abs,abs_sub_comm] at gap
  linarith [mul_le_of_le_one_right (abs_nonneg (a-b)) sy]

theorem coprime_stride {n s : ℕ} (hn : 0 < n) (h : Nat.Coprime n s) (start : ℕ) :
    Function.Bijective (fun i : Fin n => (⟨((start+i.val)*s)%n, Nat.mod_lt _ hn⟩ : Fin n)) := by
  apply Finite.injective_iff_bijective.mp
  intro i j e
  have eq : (start+i.val)*s ≡ (start+j.val)*s [MOD n] := congrArg Fin.val e
  have m := Nat.ModEq.add_left_cancel' start (Nat.ModEq.cancel_right_of_coprime h eq)
  apply Fin.ext
  exact (Nat.mod_eq_of_lt i.isLt).symm.trans (Eq.trans m (Nat.mod_eq_of_lt j.isLt))

/-- Symmetric edges with arbitrary additive site biases have zero loop contrast. -/
def loopGap (f : Fin 3 → Fin 3 → ℝ) :=
  (f 0 1 - f 0 2) + (f 1 2 - f 1 0) + (f 2 0 - f 2 1)

theorem reciprocal_zero (k : Fin 3 → Fin 3 → ℝ) (u v : Fin 3 → ℝ)
    (sym : ∀ i j, k i j = k j i) :
    loopGap (fun i j => k i j + u i + v j) = 0 := by
  simp only [loopGap]
  rw [sym 0 1,sym 1 2,sym 2 0]
  ring

theorem symmetric_schedule {I S : Type} (step : S → S → S) (k : I → I → S)
    (xs : List (I → I → S)) (sym : ∀ i j, k i j = k j i)
    (drive : ∀ c ∈ xs, ∀ i j, c i j = c j i) :
    let out := xs.foldl (fun a f i j => step (a i j) (f i j)) k
    ∀ i j, out i j = out j i := by
  induction xs generalizing k with
  | nil => exact sym
  | cons c cs ih =>
    apply ih
    · intro i j
      simp only [sym i j, drive c (by simp) i j]
    · exact fun d hd => drive d (List.mem_cons_of_mem _ hd)

def twoHop (a b : Fin 3 → ℝ) : Fin 3 → Fin 3 → ℝ :=
  ![![0,a 2*b 1,a 0*b 1],![a 1*b 2,0,a 0*b 2],![a 1*b 0,a 2*b 0,0]]

theorem reversed_transport (a b : Fin 3 → ℝ) :
    loopGap (twoHop b a) = -loopGap (twoHop a b) := by
  simp [loopGap,twoHop]
  ring

theorem two_hops_insufficient (a b : Fin 3 → ℝ) (h : ∀ i, 0 ≤ b i) :
    let f := twoHop a b
    ¬ (f 0 2 < f 0 1 ∧ f 1 0 < f 1 2 ∧ f 2 1 < f 2 0) := by
  dsimp only; intro wins
  have u : a 0 < a 2 := lt_of_mul_lt_mul_right wins.1 (h 1)
  have v : a 1 < a 0 := lt_of_mul_lt_mul_right wins.2.1 (h 2)
  have w : a 2 < a 1 := lt_of_mul_lt_mul_right wins.2.2 (h 0)
  exact (lt_irrefl _ (u.trans (w.trans v)))

end

open Foundation.Meta

def node_conflict_bounds : NodeMeta :=
  { decl := ``conflict_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "Regularized contradiction lies between zero and one with strict upper bound",
    paper := "ContextReversal.lean" }

def node_conflict_isometry : NodeMeta :=
  { decl := ``conflict_isometry, rung := 0, kind := .proven, root := .mathematics,
    title := "Contradiction is invariant under every real linear isometry equivalence",
    paper := "ContextReversal.lean" }

def node_conflict_agreement : NodeMeta :=
  { decl := ``conflict_agreement, rung := 0, kind := .proven, root := .mathematics,
    title := "Agreement leaves the contradiction correction inactive",
    paper := "ContextReversal.lean" }

def node_familiarity_lock : NodeMeta :=
  { decl := ``familiarity_lock, rung := 0, kind := .proven, root := .mathematics,
    title := "The prior dominates exactly above the familiarity threshold",
    paper := "ContextReversal.lean" }

def node_attenuated_reversal : NodeMeta :=
  { decl := ``attenuated_reversal, rung := 0, kind := .proven, root := .mathematics,
    title := "Squared conflict attenuation gives an exact reversal threshold",
    paper := "ContextReversal.lean" }

def node_reversal_witness : NodeMeta :=
  { decl := ``reversal_witness, rung := 0, kind := .proven, root := .mathematics,
    title := "A conflict can reverse a familiar but incorrect blend",
    paper := "ContextReversal.lean" }

def node_pooling_window : NodeMeta :=
  { decl := ``pooling_window, rung := 0, kind := .proven, root := .mathematics,
    title := "A relative Gibbs weight can suppress correlated leakage below a competing score",
    paper := "ContextReversal.lean" }

def node_pooling_witness : NodeMeta :=
  { decl := ``pooling_witness, rung := 0, kind := .proven, root := .mathematics,
    title := "The pooling separation window has an explicit temperature witness",
    paper := "ContextReversal.lean" }

def node_conjunctive_middle : NodeMeta :=
  { decl := ``conjunctive_middle, rung := 0, kind := .proven, root := .mathematics,
    title := "A bilinear middle distinguishes cues annihilated by a linear operator",
    paper := "ContextReversal.lean" }

def node_middle_frame_budget : NodeMeta :=
  { decl := ``middle_frame_budget, rung := 0, kind := .proven, root := .mathematics,
    title := "The alternating middle commutes with frame changes and conserves paired transfer",
    paper := "ContextReversal.lean" }

def node_transitive_gain : NodeMeta :=
  { decl := ``transitive_gain, rung := 0, kind := .proven, root := .mathematics,
    title := "Two successive rank one writes transfer a signal absent from the single sum",
    paper := "ContextReversal.lean" }

def node_factored_frames : NodeMeta :=
  { decl := ``factored_frames, rung := 0, kind := .proven, root := .mathematics,
    title := "Independent input and output rebasing commutes with factored retrieval",
    paper := "ContextReversal.lean" }

def node_uncancelled_key : NodeMeta :=
  { decl := ``uncancelled_key, rung := 0, kind := .proven, root := .mathematics,
    title := "Opposite keys cancel as vectors while preserving a maximal match and factored response",
    paper := "ContextReversal.lean" }

def node_soft_frame : NodeMeta :=
  { decl := ``soft_frame, rung := 0, kind := .proven, root := .mathematics,
    title := "Regularized radial response commutes with every orthogonal frame",
    paper := "ContextReversal.lean" }

def node_soft_lipschitz : NodeMeta :=
  { decl := ``soft_lipschitz, rung := 0, kind := .proven, root := .mathematics,
    title := "Positive radial regularization gives a global Lipschitz bound",
    paper := "ContextReversal.lean" }

def node_coprime_stride : NodeMeta :=
  { decl := ``coprime_stride, rung := 0, kind := .proven, root := .mathematics,
    title := "Any coprime modular stride visits every residue exactly once",
    paper := "ContextReversal.lean" }

def node_reciprocal_zero : NodeMeta :=
  { decl := ``reciprocal_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "Symmetric triangle edges and site biases have zero loop contrast",
    paper := "ContextReversal.lean" }

def node_symmetric_schedule : NodeMeta :=
  { decl := ``symmetric_schedule, rung := 0, kind := .proven, root := .mathematics,
    title := "Symmetric input schedules preserve reciprocal weights",
    paper := "ContextReversal.lean" }

def node_reversed_transport : NodeMeta :=
  { decl := ``reversed_transport, rung := 0, kind := .proven, root := .mathematics,
    title := "Exchanging two reciprocal transports reverses their loop contrast",
    paper := "ContextReversal.lean" }

def node_two_hops_insufficient : NodeMeta :=
  { decl := ``two_hops_insufficient, rung := 0, kind := .proven, root := .mathematics,
    title := "Two nonnegative reciprocal hops cannot win all three cyclic comparisons",
    paper := "ContextReversal.lean" }

end Foundation.Rung0.ContextReversal
