/-
Rung 0 (substrate) — DETERMINISTIC INTERFERENCE IN A FINITE LINEAR ADDRESS BANK.

For arbitrary (possibly overlapping) cues, addressed-bank readout is exactly multiplication by the
cue Gram matrix.  At a unit query cue this splits into the requested payload plus an explicit
off-address crosstalk sum.  A one-coordinate payload update has an exact collateral effect determined
by the corresponding Gram entry, and finite amplitude/coherence hypotheses bound the crosstalk.

SCOPE (do not round up).  These are deterministic finite-sum identities and inequalities for the
linear `addressedBank` / `priorReadout` model.  They do not prove a noisy associative-memory capacity,
random-code concentration, cue learning, nonlinear settling, consolidation, or a Nursery capability.
The hostile controls expose collision at identical unit cues, zero crosstalk under orthonormal cues,
and no effect from a zero-amplitude coordinate write.  An overcapacity theorem for unit cues is left
for a later node; the existing `orthonormal_address_capacity_le_finrank` only bounds exactly
orthonormal families.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AddressedBank
import Foundation.Rung0_Substrate.SelectiveMemoryUpdate
import Foundation.Rung0_Substrate.RetentionPlasticity

namespace Foundation.Rung0

open Foundation.Meta

section Interference

variable {ι V : Type*} [Fintype ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The off-address part of the Gram readout at `query`. -/
noncomputable def addressedBankCrosstalk [DecidableEq ι]
    (cue : ι → V) (payload : ι → ℝ) (query : ι) : ℝ :=
  ∑ i ∈ (Finset.univ.erase query), payload i * inner ℝ (cue i) (cue query)

/-- **Exact Gram readout.** Arbitrary finite cues are read through their Gram matrix. -/
theorem addressedBank_readout_eq_gram (cue : ι → V) (payload : ι → ℝ) (query : ι) :
    priorReadout (addressedBank cue payload) (cue query) =
      ∑ i, payload i * inner ℝ (cue i) (cue query) := by
  simp [priorReadout, addressedBank, sum_inner, real_inner_smul_left]

/-- At a unit cue, the Gram readout is the requested payload plus explicit off-address crosstalk. -/
theorem addressedBank_readout_eq_payload_add_crosstalk [DecidableEq ι]
    (cue : ι → V) (payload : ι → ℝ) (query : ι)
    (hunit : inner ℝ (cue query) (cue query) = 1) :
    priorReadout (addressedBank cue payload) (cue query) =
      payload query + addressedBankCrosstalk cue payload query := by
  unfold addressedBankCrosstalk
  rw [addressedBank_readout_eq_gram]
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ query)]
  rw [hunit]
  ring

/-- **Exact collateral delta.** A coordinate update changes every query readout by the payload delta
times the target/query Gram entry.  No orthogonality or unit-norm hypothesis is used. -/
theorem addressedBank_update_readout_delta [DecidableEq ι]
    (cue : ι → V) (payload : ι → ℝ) (target query : ι) (newValue : ℝ) :
    priorReadout (addressedBank cue (Function.update payload target newValue)) (cue query) -
        priorReadout (addressedBank cue payload) (cue query) =
      (newValue - payload target) * inner ℝ (cue target) (cue query) := by
  classical
  have hbank :
      addressedBank cue (Function.update payload target newValue) =
        addressedBank cue payload + (newValue - payload target) • cue target := by
    unfold addressedBank
    rw [← Finset.sum_erase_add _ _ (Finset.mem_univ target)]
    rw [← Finset.sum_erase_add _ _ (Finset.mem_univ target)]
    simp only [Function.update_self]
    have herase :
        ∑ x ∈ Finset.univ.erase target,
            Function.update payload target newValue x • cue x =
          ∑ x ∈ Finset.univ.erase target, payload x • cue x := by
      refine Finset.sum_congr rfl (fun i hi => ?_)
      rw [Function.update_of_ne (Finset.ne_of_mem_erase hi)]
    rw [herase]
    module
  unfold priorReadout
  rw [hbank, inner_add_left, real_inner_smul_left]
  ring

/-- **Finite coherence/amplitude bound.** If every payload is bounded by `A` and every off-address
Gram entry at the query is bounded by `μ`, absolute crosstalk is at most the number of other
addresses times `A * μ`. -/
theorem abs_addressedBankCrosstalk_le [DecidableEq ι]
    (cue : ι → V) (payload : ι → ℝ) (query : ι) (A μ : ℝ)
    (hA : 0 ≤ A)
    (hpayload : ∀ i, |payload i| ≤ A)
    (hcoherence : ∀ i, i ≠ query → |inner ℝ (cue i) (cue query)| ≤ μ) :
    |addressedBankCrosstalk cue payload query| ≤
      ((Finset.univ.erase query).card : ℝ) * (A * μ) := by
  rw [addressedBankCrosstalk]
  calc
    |∑ i ∈ Finset.univ.erase query, payload i * inner ℝ (cue i) (cue query)|
        ≤ ∑ i ∈ Finset.univ.erase query,
            |payload i * inner ℝ (cue i) (cue query)| := by
          exact Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ Finset.univ.erase query, A * μ := by
      refine Finset.sum_le_sum (fun i hi => ?_)
      rw [abs_mul]
      exact mul_le_mul (hpayload i) (hcoherence i (Finset.ne_of_mem_erase hi))
        (abs_nonneg _) hA
    _ = ((Finset.univ.erase query).card : ℝ) * (A * μ) := by simp

/-- **Hostile control: identical unit cues collide completely.** Updating the target payload changes
an identical query cue by the entire payload delta, so the two addresses are not independent. -/
theorem identical_unit_cues_full_collision [DecidableEq ι]
    (cue : ι → V) (payload : ι → ℝ) (target query : ι) (newValue : ℝ)
    (hsame : cue target = cue query)
    (hunit : inner ℝ (cue query) (cue query) = 1) :
    priorReadout (addressedBank cue (Function.update payload target newValue)) (cue query) -
        priorReadout (addressedBank cue payload) (cue query) =
      newValue - payload target := by
  rw [addressedBank_update_readout_delta, hsame, hunit, mul_one]

/-- **Hostile control: orthonormal cues have zero off-address crosstalk.** -/
theorem orthonormal_cues_zero_crosstalk [DecidableEq ι]
    (cue : ι → V) (payload : ι → ℝ) (hcue : Orthonormal ℝ cue) (query : ι) :
    addressedBankCrosstalk cue payload query = 0 := by
  have hread := cue_conditioned_linear_addressing cue payload hcue query
  have hunit : inner ℝ (cue query) (cue query) = 1 := by
    rw [real_inner_self_eq_norm_sq, hcue.1 query]
    norm_num
  rw [addressedBank_readout_eq_payload_add_crosstalk cue payload query hunit] at hread
  linarith

/-- **Hostile control: a zero-amplitude coordinate write has no collateral effect anywhere.** -/
theorem zero_coordinate_write_no_effect [DecidableEq ι]
    (cue : ι → V) (payload : ι → ℝ) (target query : ι) :
    priorReadout (addressedBank cue (Function.update payload target (payload target))) (cue query) =
      priorReadout (addressedBank cue payload) (cue query) := by
  apply sub_eq_zero.mp
  rw [addressedBank_update_readout_delta]
  ring

end Interference

/-! ### Node records — deterministic linear interference, with scope fences. -/

def node_addressedBank_readout_eq_gram : NodeMeta :=
  { decl := ``addressedBank_readout_eq_gram, rung := 0, kind := .proven, root := .scaffold,
    title := "ADDRESSED-BANK GRAM LAW: arbitrary finite-cue readout equals payload multiplication by the cue Gram matrix; SCOPE: deterministic linear identity only — no cue learning, nonlinear settling, or noisy associative capacity",
    paper := "Nursery linear-address interference frontier; builds on AddressedBank.lean and RetentionPlasticity.lean" }

def node_addressedBank_update_readout_delta : NodeMeta :=
  { decl := ``addressedBank_update_readout_delta, rung := 0, kind := .proven, root := .scaffold,
    title := "EXACT COLLATERAL UPDATE LAW: changing one payload shifts any query by the payload delta times the target/query Gram entry; SCOPE: supplied scalar coordinate update in a finite linear bank",
    paper := "Nursery continual-update interference frontier; generalizes the orthonormal preservation result in SelectiveMemoryUpdate.lean" }

def node_abs_addressedBankCrosstalk_le : NodeMeta :=
  { decl := ``abs_addressedBankCrosstalk_le, rung := 0, kind := .proven, root := .scaffold,
    title := "FINITE CROSSTALK BOUND: bounded payload amplitudes and off-address coherence bound deterministic readout crosstalk by address count times amplitude times coherence; SCOPE: worst-case finite-sum bound, not stochastic or Shannon capacity",
    paper := "Nursery linear-address interference frontier; deterministic coherence control" }

def node_addressedBank_hostile_controls : NodeMeta :=
  { decl := ``identical_unit_cues_full_collision, rung := 0, kind := .proven, root := .scaffold,
    title := "ADDRESSED-BANK HOSTILE CONTROLS: identical unit cues suffer full collision, while companion theorems certify zero crosstalk for orthonormal cues and no effect for a zero-amplitude write; SCOPE: diagnostic linear controls",
    paper := "Nursery linear-address interference frontier; falsification controls" }

end Foundation.Rung0
