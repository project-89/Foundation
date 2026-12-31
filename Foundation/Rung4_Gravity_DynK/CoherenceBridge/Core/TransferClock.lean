/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.TransferClock`
- Milestone: `CB-003D` (Transfer-matrix spectral clock & reciprocal identities)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/TransferClock.lean`, sha256 `82a067f4f6bc2f0fb7cccff467975557c2a40481b2466a1b245b05c98b795211`)
- Declarations: `10` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003D. Conditional scalar identities for a normalized transfer spectrum
and a reciprocal oscillator realization. The dominant eigenvalue is scaled
to one. r is a signed one-plane ratio. Ω is the proposed positive energy
per plane inferred from the pair, in dimensionless units.

Inputs include the matrix-element rules for a symmetric source and the
logarithmic divided difference. There is no operator construction, proof
of spectral support, or identification of a laboratory time here. The
oscillator equation is an additional realization assumption. Its energy
balance holds for constant Ω and L, without the work of varying them.
-/
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.TransferClock
noncomputable section

def factor (r : ℝ) := (1+r)/(1-r)

variable {r Ω : ℝ}

theorem factor_pos (hl : -1 < r) (hu : r < 1) : 0 < factor r :=
  div_pos (by linarith) (sub_pos.mpr hu)

/-- With the pair convention, finite energy excludes a zero eigenvalue.
The strict contraction then makes the energy per plane positive. -/
theorem pair_energy (hl : -1 < r) (hu : r < 1) (hpair : r^2 = Real.exp (-2*Ω)) :
    r ≠ 0 ∧ 0 < Ω := by
  have hs : Real.exp (-2*Ω) < 1 := by
    rw [← hpair]
    linarith only [mul_pos (sub_pos.mpr hu) (show 0 < 1+r by linarith)]
  constructor
  · intro h
    rw [h, zero_pow (by decide : 2 ≠ 0)] at hpair
    exact (Real.exp_pos _).ne hpair
  · linarith only [Real.exp_lt_one_iff.mp hs]

/-- Squaring the transfer loses a sign that still affects the source. -/
theorem sign_ambiguity (hl : -1 < r) (hu : r < 1) (hn : r ≠ 0) :
    (-r)^2 = r^2 ∧ factor (-r) ≠ factor r := by
  refine ⟨by ring, ?_⟩
  intro h
  have he := (div_eq_div_iff (by linarith : 1 - -r ≠ 0)
    (sub_pos.mpr hu).ne').mp h
  apply hn
  linarith only [he]

/-- Assume the symmetric one-plane insertion and the product rule for
the vacuum-to-mode element of the two-plane transfer. -/
theorem pair_insertion {O dT dPair : ℝ}
    (hsource : dT = (1+r)*O/2) (hprod : dPair = dT*r + dT) :
    dPair = (1+r)^2*O/2 := by
  rw [hprod, hsource]
  ring

/-- Assume the scalar divided difference for H = -log(T²)/2. A finite
log energy excludes r = 0 even though the rational identity extends there. -/
theorem generator_entry {O dPair dH : ℝ} (hl : -1 < r) (hu : r < 1)
    (hpair : dPair = (1+r)^2*O/2) (hlog : -dH = Ω/(1-r^2)*dPair) :
    -dH = Ω/2 * factor r * O := by
  have hp : 1+r ≠ 0 := by linarith
  have hm := (sub_pos.mpr hu).ne'
  rw [hlog, hpair, factor, show 1-r^2 = (1-r)*(1+r) by ring]
  field_simp

def energy (Ω q v : ℝ) := (v*v + Ω^2*(q*q))/2
def output (Ω L q : ℝ) := Ω*L*q

theorem energy_nonneg (Ω q v : ℝ) : 0 ≤ energy Ω q v :=
  div_nonneg (add_nonneg (mul_self_nonneg v)
    (mul_nonneg (sq_nonneg Ω) (mul_self_nonneg q))) zero_le_two

/-- At one instant let v = q' and A = v'. The supplied equation of motion
gives the exact input power J times the derivative of the output. -/
theorem mode_balance {q v : ℝ → ℝ} {L J A t : ℝ}
    (hq : HasDerivAt q (v t) t) (hv : HasDerivAt v A t)
    (heq : A + Ω^2*q t = Ω*L*J) :
    HasDerivAt (fun s => output Ω L (q s)) (Ω*L*v t) t ∧
    HasDerivAt (fun s => energy Ω (q s) (v s)) (J*(Ω*L*v t)) t := by
  refine ⟨hq.const_mul (Ω*L), ?_⟩
  have hd := ((hv.mul hv).add ((hq.mul hq).const_mul (Ω^2))).div_const 2
  have hw := congrArg (fun z => z * v t) heq
  convert hd using 1
  linarith only [hw]

/-- At equilibrium the response per unit source is independent of Ω. -/
theorem static_output {q L J : ℝ} (hΩ : 0 < Ω) (heq : Ω^2*q = Ω*L*J) :
    output Ω L q = L^2*J := by
  apply mul_left_cancel₀ hΩ.ne'
  unfold output
  linarith only [congrArg (fun z => L*z) heq]

/-- A common positive lower bound on the frequencies controls the
inverse-square moment of any finite nonnegative spectral weights. -/
theorem gap_bound {ι : Type*} {I : Finset ι} {w ω : ι → ℝ} {gap : ℝ}
    (hg : 0 < gap) (hw : ∀ i ∈ I, 0 ≤ w i) (hω : ∀ i ∈ I, gap ≤ ω i) :
    (∑ i ∈ I, w i / (ω i)^2) ≤ ∑ i ∈ I, w i / gap^2 := by
  exact Finset.sum_le_sum fun i hi => div_le_div_of_nonneg_left (hw i hi)
    (pow_pos hg 2) (pow_le_pow_left₀ hg.le (hω i hi) 2)

/-- Even an exact pair ratio fixes only the product of time per plane τ
and physical frequency ω if no independent calibration is supplied. -/
theorem time_rescale {τ ω c : ℝ} (hτ : 0 < τ) (hω : 0 < ω)
    (hc : 0 < c) (hne : c ≠ 1) (hpair : r^2 = Real.exp (-2*τ*ω)) :
    0 < τ*c ∧ 0 < ω/c ∧ ω/c ≠ ω ∧ r^2 = Real.exp (-2*(τ*c)*(ω/c)) := by
  refine ⟨mul_pos hτ hc, div_pos hω hc, ?_, ?_⟩
  · intro h
    apply hne
    apply mul_left_cancel₀ hω.ne'
    rw [mul_one]
    exact ((div_eq_iff hc.ne').mp h).symm
  · rw [hpair]
    congr 1
    field_simp

#print axioms factor_pos
#print axioms pair_energy
#print axioms sign_ambiguity
#print axioms pair_insertion
#print axioms generator_entry
#print axioms energy_nonneg
#print axioms mode_balance
#print axioms static_output
#print axioms gap_bound
#print axioms time_rescale

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_sign_ambiguity : NodeMeta :=
  { decl := ``sign_ambiguity,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: Euclidean transfer-matrix clock; SCOPE: gauge-pair sign structure", "PROVENANCE: lock-introduced (CB-003D, sha256=82a067f4f6bc2f0f)"],
    title := "CB-003D [lock-introduced] — Transfer-matrix pair-insertion sign ambiguity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/TransferClock.lean" }

def node_gap_bound : NodeMeta :=
  { decl := ``gap_bound,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: finite nonnegative spectral weights with assumed frequency lower bound gap <= ω_i; SCOPE: pure algebraic upper bound on inverse-square moment", "PROVENANCE: lock-introduced (CB-003D, sha256=82a067f4f6bc2f0f)"],
    title := "CB-003D [lock-introduced] — Assumed positive spectral gap upper-bounds inverse-square frequency moment",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/TransferClock.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.TransferClock
