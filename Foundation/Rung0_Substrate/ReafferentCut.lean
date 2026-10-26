/-
Rung 0 (the failure write measured in the body) — WHEN THE MOUTH REPLAYS THE ACTION IT PRODUCED, w = α c, THE PRODUCT
OF THE MOUTH STATE AND THE FIELD IT SENDS BACK INTO THE REGISTER, w_k conj(h_r) / ‖w‖², IS EXACTLY THE DIRECTIONAL CUT
c_k (cᴴ A)_r, WHATEVER THE AMPLITUDE AND GLOBAL PHASE α; SUBTRACTING A FRACTION `cut` OF IT FROM THE ANSWER BLOCK SCALES
THE ACTION'S COMPONENT BY (1 − cut) AND LEAVES EVERY PATTERN ORTHOGONAL TO THE ACTION UNTOUCHED. THE FAILURE WRITE NEEDS NO
STORED COPY OF THE ACTION: THE BODY MEASURES IT.

THE MODEL: a mouth of n units and a register of m units, with the answer block A (A k r = the coupling from register
unit r to mouth unit k; the reverse coupling is its conjugate, so the full coupling is Hermitian). An action is a
unit-norm phase pattern c on the mouth (Σ |c_k|² = 1). To cut a failed action out of the answer, the organism replays it:
the mouth sits at w = α c (any amplitude and global phase α ≠ 0), and register unit r receives the field
h_r = Σ_j conj(A j r) w_j. Each coupling then changes by the local product of its two ends, w_k conj(h_r), normalized by the
mouth's power Σ |w_j|² (`reafChange`). The directional cut of the action out of the answer is c_k (cᴴ A)_r
(`dirChange`): the rank-one piece of A along c. v15/DESIGN.md 11.86 (the receipt below) checked the replay on seed 105:
the measured cut at 1.0 takes the produced action's component from 2.445 to 0.017 (computed 0.000), other components move
by at most 0.04; at 0.5 it takes it to 1.226 (computed 1.222).

WHAT IS PROVEN (kernel-checked; Mathlib only), over plain functions Fin n → ℂ and matrices with finite sums:
* `field_smul`, `power_smul`: the field is linear in the mouth state, the power scales by |α|².
* `field_eq`: during the replay of c, h_r = α conj(Σ_j conj(c_j) A j r).
* `reaf_smul`: rescaling the mouth state by any α ≠ 0 leaves the measured product unchanged.
* `reaf_phase_free`: in particular a unit phase e^{iθ} leaves it unchanged (no power hypothesis needed).
* `reafChange_unit`: for a unit-norm c, the measured product at w = c is the directional cut.
* `reaf_eq_dir` (THE HEADLINE): for w = α c, α ≠ 0, ‖c‖ = 1, the measured product equals the directional cut.
* `cut_removes`, `cut_full_removes`: A' = A − cut · dirChange scales the action's component cᴴ A' = (1 − cut) cᴴ A;
  cut = 1 removes it.
* `cut_orthogonal`: every pattern u with uᴴ c = 0 sees the same answer: uᴴ A' = uᴴ A.
* `measured_cut_removes`: the cut written from the measured product, A − cut · reafChange, scales the action's component
  by (1 − cut): the body-measured write is the directional cut.

SCOPE: one exact replay with the mouth held at α c and the field read without noise. The real replay settles only
approximately (the 0.017 residual and the ≤ 0.04 drift of other components in the receipt), the field is read through
noisy units, and the cut lives in a trace that fades; how strong a cut the organism needs and how it interacts with the
gate are questions for the experiment.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ReafferentCut

open Foundation.Meta
open scoped ComplexConjugate

variable {n m : ℕ}

/-- The field register unit `r` receives from the mouth state `w`: `h_r = Σ_j conj(A j r) w_j`. -/
noncomputable def field (A : Matrix (Fin n) (Fin m) ℂ) (w : Fin n → ℂ) (r : Fin m) : ℂ :=
  ∑ j, conj (A j r) * w j

/-- The mouth's power `Σ_j |w_j|²`. -/
noncomputable def power (w : Fin n → ℂ) : ℝ := ∑ j, ‖w j‖ ^ 2

/-- The directional cut of the action `c` out of the answer: `c_k (cᴴ A)_r`. -/
noncomputable def dirChange (A : Matrix (Fin n) (Fin m) ℂ) (c : Fin n → ℂ) (k : Fin n) (r : Fin m) : ℂ :=
  c k * ∑ j, conj (c j) * A j r

/-- The measured (reafferent) product: the mouth state times the conjugate of the field it sends back, over the mouth's
power: `w_k conj(h_r) / Σ_j |w_j|²`. -/
noncomputable def reafChange (A : Matrix (Fin n) (Fin m) ℂ) (w : Fin n → ℂ) (k : Fin n) (r : Fin m) : ℂ :=
  w k * conj (field A w r) / (power w : ℂ)

/-- The answer block after a cut of strength `cut` along the action `c`: `A' = A − cut · dirChange A c`. -/
noncomputable def cutAnswer (A : Matrix (Fin n) (Fin m) ℂ) (c : Fin n → ℂ) (cut : ℝ) : Matrix (Fin n) (Fin m) ℂ :=
  fun k r => A k r - (cut : ℂ) * dirChange A c k r

/-! ## The measured product is the directional cut -/

/-- The field is linear in the mouth state. -/
theorem field_smul (A : Matrix (Fin n) (Fin m) ℂ) (α : ℂ) (w : Fin n → ℂ) (r : Fin m) :
    field A (α • w) r = α * field A w r := by
  unfold field
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp only [Pi.smul_apply, smul_eq_mul]
  ring

/-- The power scales by `|α|²`. -/
theorem power_smul (α : ℂ) (w : Fin n → ℂ) : power (α • w) = ‖α‖ ^ 2 * power w := by
  unfold power
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp only [Pi.smul_apply, smul_eq_mul, norm_mul, mul_pow]

/-- **THE FIELD DURING THE REPLAY.** With the mouth at `α c`, register unit `r` receives `α conj(Σ_j conj(c_j) A j r)`. -/
theorem field_eq (A : Matrix (Fin n) (Fin m) ℂ) (α : ℂ) (c : Fin n → ℂ) (r : Fin m) :
    field A (α • c) r = α * conj (∑ j, conj (c j) * A j r) := by
  rw [field_smul]
  congr 1
  unfold field
  rw [map_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp only [map_mul, Complex.conj_conj]
  ring

/-- **AMPLITUDE AND PHASE CANCEL.** Rescaling the mouth state by any `α ≠ 0` leaves the measured product unchanged. -/
theorem reaf_smul (A : Matrix (Fin n) (Fin m) ℂ) {α : ℂ} (hα : α ≠ 0) (w : Fin n → ℂ) (k : Fin n) (r : Fin m) :
    reafChange A (α • w) k r = reafChange A w k r := by
  unfold reafChange
  rw [field_smul, power_smul]
  simp only [Pi.smul_apply, smul_eq_mul, map_mul]
  have hαα : ((‖α‖ ^ 2 : ℝ) : ℂ) = α * conj α := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have hne : α * conj α ≠ 0 := mul_ne_zero hα ((map_ne_zero _).mpr hα)
  rw [Complex.ofReal_mul, hαα]
  have e : α * w k * (conj α * conj (field A w r)) = (α * conj α) * (w k * conj (field A w r)) := by ring
  rw [e, mul_div_mul_left _ _ hne]

/-- **A GLOBAL PHASE IS INVISIBLE.** Multiplying the mouth state by `e^{iθ}` leaves the measured product unchanged. -/
theorem reaf_phase_free (A : Matrix (Fin n) (Fin m) ℂ) (θ : ℝ) (w : Fin n → ℂ) (k : Fin n) (r : Fin m) :
    reafChange A (Complex.exp (θ * Complex.I) • w) k r = reafChange A w k r :=
  reaf_smul A (Complex.exp_ne_zero _) w k r

/-- For a unit-norm action, the measured product at `w = c` is the directional cut. -/
theorem reafChange_unit (A : Matrix (Fin n) (Fin m) ℂ) {c : Fin n → ℂ} (hc : ∑ j, ‖c j‖ ^ 2 = 1)
    (k : Fin n) (r : Fin m) :
    reafChange A c k r = dirChange A c k r := by
  have hp : power c = 1 := hc
  unfold reafChange dirChange field
  rw [hp, Complex.ofReal_one, div_one, map_sum]
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp only [map_mul, Complex.conj_conj]
  ring

/-- **THE MEASURED PRODUCT IS THE DIRECTIONAL CUT.** With the mouth replaying the unit-norm action `c` at any amplitude
and global phase `α ≠ 0`, `w_k conj(h_r) / ‖w‖² = c_k (cᴴ A)_r`. -/
theorem reaf_eq_dir (A : Matrix (Fin n) (Fin m) ℂ) {α : ℂ} (hα : α ≠ 0) {c : Fin n → ℂ}
    (hc : ∑ j, ‖c j‖ ^ 2 = 1) (k : Fin n) (r : Fin m) :
    reafChange A (α • c) k r = dirChange A c k r := by
  rw [reaf_smul A hα, reafChange_unit A hc]

/-! ## What the cut does to the answer -/

/-- A unit-norm pattern has `Σ_k conj(c_k) c_k = 1`. -/
theorem sum_conj_mul_self {c : Fin n → ℂ} (hc : ∑ j, ‖c j‖ ^ 2 = 1) : ∑ k, conj (c k) * c k = 1 := by
  have e : ∀ k, conj (c k) * c k = ((‖c k‖ ^ 2 : ℝ) : ℂ) := by
    intro k
    rw [mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  simp_rw [e]
  rw [← Complex.ofReal_sum, hc, Complex.ofReal_one]

/-- **THE CUT SCALES THE ACTION'S COMPONENT BY (1 − cut).** -/
theorem cut_removes (A : Matrix (Fin n) (Fin m) ℂ) {c : Fin n → ℂ} (hc : ∑ j, ‖c j‖ ^ 2 = 1) (cut : ℝ) (r : Fin m) :
    ∑ k, conj (c k) * cutAnswer A c cut k r = (1 - (cut : ℂ)) * ∑ k, conj (c k) * A k r := by
  have h1 := sum_conj_mul_self hc
  unfold cutAnswer dirChange
  have e : ∀ k, conj (c k) * (A k r - (cut : ℂ) * (c k * ∑ j, conj (c j) * A j r))
      = conj (c k) * A k r - ((cut : ℂ) * ∑ j, conj (c j) * A j r) * (conj (c k) * c k) := by
    intro k
    ring
  simp_rw [e]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, h1]
  ring

/-- A full cut removes the action's component. -/
theorem cut_full_removes (A : Matrix (Fin n) (Fin m) ℂ) {c : Fin n → ℂ} (hc : ∑ j, ‖c j‖ ^ 2 = 1) (r : Fin m) :
    ∑ k, conj (c k) * cutAnswer A c 1 k r = 0 := by
  rw [cut_removes A hc]
  simp

/-- **PATTERNS ORTHOGONAL TO THE ACTION ARE UNTOUCHED.** -/
theorem cut_orthogonal (A : Matrix (Fin n) (Fin m) ℂ) (c : Fin n → ℂ) (cut : ℝ) {u : Fin n → ℂ}
    (hu : ∑ k, conj (u k) * c k = 0) (r : Fin m) :
    ∑ k, conj (u k) * cutAnswer A c cut k r = ∑ k, conj (u k) * A k r := by
  unfold cutAnswer dirChange
  have e : ∀ k, conj (u k) * (A k r - (cut : ℂ) * (c k * ∑ j, conj (c j) * A j r))
      = conj (u k) * A k r - ((cut : ℂ) * ∑ j, conj (c j) * A j r) * (conj (u k) * c k) := by
    intro k
    ring
  simp_rw [e]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hu, mul_zero, sub_zero]

/-- **THE BODY-MEASURED WRITE IS THE DIRECTIONAL CUT.** Subtracting `cut` times the measured product of the replay
`w = α c` from the answer scales the action's component by `(1 − cut)`. -/
theorem measured_cut_removes (A : Matrix (Fin n) (Fin m) ℂ) {α : ℂ} (hα : α ≠ 0) {c : Fin n → ℂ}
    (hc : ∑ j, ‖c j‖ ^ 2 = 1) (cut : ℝ) (r : Fin m) :
    ∑ k, conj (c k) * (A k r - (cut : ℂ) * reafChange A (α • c) k r)
      = (1 - (cut : ℂ)) * ∑ k, conj (c k) * A k r := by
  simp_rw [reaf_eq_dir A hα hc]
  exact cut_removes A hc cut r

/-! ## Bounded theorem-graph surface -/

def node_field_eq : NodeMeta :=
  { decl := ``field_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "During the replay of an action c at amplitude and phase alpha, register unit r receives alpha conj((c^H A)_r)",
    paper := "ReafferentCut.lean; v15/DESIGN.md 11.86" }

def node_reaf_eq_dir : NodeMeta :=
  { decl := ``reaf_eq_dir, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.86: replay check on seed 105 — measured cut 1.0 takes the produced action's component 2.445 -> 0.017 (computed 0.000), others move <= 0.04; cut 0.5: 2.445 -> 1.226 (computed 1.222)",
                "modelling correspondence: the replay holds the mouth at alpha c and the coupling change is the local product w_k conj(h_r) normalized by the mouth's power"],
    title := "The measured product of the replayed mouth state and its returning field, w_k conj(h_r)/|w|^2, equals the directional cut c_k (c^H A)_r whatever the amplitude and global phase",
    paper := "ReafferentCut.lean; v15/DESIGN.md 11.86" }

def node_reaf_phase_free : NodeMeta :=
  { decl := ``reaf_phase_free, rung := 0, kind := .proven, root := .mathematics,
    title := "A global phase e^(i theta) on the mouth state leaves the measured product unchanged",
    paper := "ReafferentCut.lean; v15/DESIGN.md 11.86" }

def node_cut_removes : NodeMeta :=
  { decl := ``cut_removes, rung := 0, kind := .proven, root := .mathematics,
    title := "The cut A - cut c c^H A scales the action's component c^H A by (1 - cut)",
    paper := "ReafferentCut.lean; v15/DESIGN.md 11.86" }

def node_cut_orthogonal : NodeMeta :=
  { decl := ``cut_orthogonal, rung := 0, kind := .proven, root := .mathematics,
    title := "Every pattern orthogonal to the action sees the same answer after the cut",
    paper := "ReafferentCut.lean; v15/DESIGN.md 11.86" }

def node_measured_cut_removes : NodeMeta :=
  { decl := ``measured_cut_removes, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.86: replay check on seed 105 — measured cut 1.0 takes the produced action's component 2.445 -> 0.017 (computed 0.000), others move <= 0.04; cut 0.5: 2.445 -> 1.226 (computed 1.222)"],
    title := "Subtracting cut times the body-measured product of the replay scales the produced action's component by (1 - cut): the failure write needs no stored copy of the action",
    paper := "ReafferentCut.lean; v15/DESIGN.md 11.86" }

end Foundation.Rung0.ReafferentCut
