/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SteadyGradient`
- Milestone: `CB-003Z` (Zero-support trickle, shock invariance & parity skew)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/SteadyGradient.lean`, sha256 `774eb55b9751ecdbab9602f8cfd046f42a118a684f9d16e196dea4e17d4f50a8`)
- Declarations: `13` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003Z. Steady zero-support trickle persistence, shock invariance, and parity-decoupled skew gradient.

This file proves eight formal identities for CB-003Z:
1. Reflection involution, orthogonal even/odd decomposition, and Pythagorean norm splitting.
2. Exact parity-reset storage gain (including active/inactive sector preservation).
3. Reset reflection equivariance J(R_+(L)) = R_-(J L) and equal-storage sign reversal.
4. Orthogonal even/odd travel splitting and mixed radius/additive cross-term storage identity.
5. Lag-preserving wall shock invariance of spring storage and exact source-potential jump
   (vanishing identically at j = 0, equaling 0.4 j for a -0.02 kick under full load).
6. Finite variable-load source telescope with a shock boundary.
7. Conditional fixed-point realization of constant-storage trickle under linear reset dynamics.
8. Conditional parity separation and batch scaling (even scales with c = j_b / j̄, odd unscaled).

All linear-response fixed-point and parity-separation statements are conditional on the
linearized model; none proves nonlinear stochastic stability or passive unpowered autonomy.
-/
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.SteadyGradient
open Finset
set_option autoImplicit false
noncomputable section

/-- Inner product on Fin n → ℝ. -/
def vdot {n : ℕ} (u v : Fin n → ℝ) : ℝ := ∑ i : Fin n, u i * v i

/-- Squared Euclidean norm on Fin n → ℝ. -/
def normSq {n : ℕ} (u : Fin n → ℝ) : ℝ := vdot u u

/-- Mirror-even part under an involution rev. -/
def evenPart {n : ℕ} (rev : Fin n → Fin n) (v : Fin n → ℝ) : Fin n → ℝ :=
  fun i => (v i + v (rev i)) / 2

/-- Mirror-odd part under an involution rev. -/
def oddPart {n : ℕ} (rev : Fin n → Fin n) (v : Fin n → ℝ) : Fin n → ℝ :=
  fun i => (v i - v (rev i)) / 2

lemma sum_involution {n : ℕ} (rev : Fin n → Fin n) (hinv : ∀ i, rev (rev i) = i)
    (f : Fin n → ℝ) : (∑ i : Fin n, f (rev i)) = ∑ i : Fin n, f i := by
  refine Fintype.sum_equiv ⟨rev, rev, hinv, hinv⟩ _ _ ?_
  intro i
  rfl

lemma vdot_even_odd_zero {n : ℕ} (rev : Fin n → Fin n) (hinv : ∀ i, rev (rev i) = i)
    (e o : Fin n → ℝ) (he : ∀ i, e (rev i) = e i) (ho : ∀ i, o (rev i) = -o i) :
    vdot e o = 0 := by
  have h1 : vdot e o = -vdot e o := by
    unfold vdot
    calc
      ∑ i : Fin n, e i * o i
          = ∑ i : Fin n, e (rev i) * o (rev i) := (sum_involution rev hinv (fun i => e i * o i)).symm
      _ = ∑ i : Fin n, e i * (-o i) := sum_congr rfl fun i _ => by rw [he i, ho i]
      _ = ∑ i : Fin n, -(e i * o i) := sum_congr rfl fun i _ => by ring
      _ = -(∑ i : Fin n, e i * o i) := sum_neg_distrib (f := fun i => e i * o i)
  linarith

lemma normSq_add {n : ℕ} (u v : Fin n → ℝ) :
    normSq (fun i => u i + v i) = normSq u + 2 * vdot u v + normSq v := by
  unfold normSq vdot
  have h1 : (∑ i : Fin n, (u i + v i) * (u i + v i)) =
      (∑ i : Fin n, (u i * u i + 2 * (u i * v i) + v i * v i)) :=
    sum_congr rfl fun i _ => by ring
  rw [h1, sum_add_distrib, sum_add_distrib, ← mul_sum]

lemma normSq_smul {n : ℕ} (c : ℝ) (u : Fin n → ℝ) :
    normSq (fun i => c * u i) = c ^ 2 * normSq u := by
  unfold normSq vdot
  rw [mul_sum]
  exact sum_congr rfl fun i _ => by ring

lemma normSq_nonneg {n : ℕ} (u : Fin n → ℝ) : 0 ≤ normSq u := by
  unfold normSq vdot
  exact sum_nonneg fun i _ => mul_self_nonneg (u i)

/-- 1. Reflection involution, orthogonal even/odd decomposition, and Pythagorean norm splitting. -/
theorem reflection_involution_orthog_norm {n : ℕ} (rev : Fin n → Fin n)
    (hinv : ∀ i, rev (rev i) = i) (v : Fin n → ℝ) :
    (∀ i, evenPart rev v i + oddPart rev v i = v i) ∧
    (∀ i, evenPart rev v (rev i) = evenPart rev v i) ∧
    (∀ i, oddPart rev v (rev i) = -oddPart rev v i) ∧
    vdot (evenPart rev v) (oddPart rev v) = 0 ∧
    normSq v = normSq (evenPart rev v) + normSq (oddPart rev v) := by
  have hsum : ∀ i, evenPart rev v i + oddPart rev v i = v i := by
    intro i; unfold evenPart oddPart; ring
  have he : ∀ i, evenPart rev v (rev i) = evenPart rev v i := by
    intro i; unfold evenPart; rw [hinv i]; ring
  have ho : ∀ i, oddPart rev v (rev i) = -oddPart rev v i := by
    intro i; unfold oddPart; rw [hinv i]; ring
  have horth : vdot (evenPart rev v) (oddPart rev v) = 0 :=
    vdot_even_odd_zero rev hinv _ _ he ho
  have hnorm : normSq v = normSq (evenPart rev v) + normSq (oddPart rev v) := by
    have hv : v = fun i => evenPart rev v i + oddPart rev v i := funext fun i => (hsum i).symm
    conv_lhs => rw [hv]
    rw [normSq_add, horth]
    ring
  exact ⟨hsum, he, ho, horth, hnorm⟩

/-- Parity-decoupled reset lag: each sector resets only if active; inactive sectors stay untouched. -/
def parityResetLag {n : ℕ} (rev : Fin n → Fin n) (u v L : Fin n → ℝ)
    (actE actO : Bool) (be bo sgn : ℝ) : Fin n → ℝ :=
  fun i =>
    (if actE then Real.sqrt (normSq (evenPart rev L) + 2 * be) * u i else evenPart rev L i) +
    (if actO then sgn * Real.sqrt (normSq (oddPart rev L) + 2 * bo) * v i else oddPart rev L i)

/-- 2. Exact parity-reset storage gain, including active/inactive sector preservation. -/
theorem parity_reset_storage_gain {n : ℕ} (rev : Fin n → Fin n) (hinv : ∀ i, rev (rev i) = i)
    (u v L : Fin n → ℝ)
    (hu_e : ∀ i, u (rev i) = u i) (hv_o : ∀ i, v (rev i) = -v i)
    (hu_n : normSq u = 1) (hv_n : normSq v = 1)
    (actE actO : Bool) (be bo sgn : ℝ)
    (hbe : 0 ≤ be) (hbo : 0 ≤ bo) (hsgn : sgn ^ 2 = 1)
    (hie : actE = false → be = 0) (hio : actO = false → bo = 0) :
    (normSq (parityResetLag rev u v L actE actO be bo sgn) - normSq L) / 2 = be + bo := by
  set Le := evenPart rev L
  set Lo := oddPart rev L
  set newE : Fin n → ℝ :=
    if actE then fun i => Real.sqrt (normSq Le + 2 * be) * u i else Le
  set newO : Fin n → ℝ :=
    if actO then fun i => (sgn * Real.sqrt (normSq Lo + 2 * bo)) * v i else Lo
  have hpar : parityResetLag rev u v L actE actO be bo sgn = fun i => newE i + newO i := by
    funext i
    cases actE <;> cases actO <;> simp [parityResetLag, newE, newO, Le, Lo, mul_assoc]
  have hdec := reflection_involution_orthog_norm rev hinv L
  have hnewE_even : ∀ i, newE (rev i) = newE i := by
    intro i; cases actE with
    | false => exact hdec.2.1 i
    | true => simp [newE, hu_e i]
  have hnewO_odd : ∀ i, newO (rev i) = -newO i := by
    intro i; cases actO with
    | false => exact hdec.2.2.1 i
    | true => simp [newO, hv_o i]
  have horth : vdot newE newO = 0 := vdot_even_odd_zero rev hinv newE newO hnewE_even hnewO_odd
  have hne : normSq newE = normSq Le + 2 * be := by
    cases h : actE with
    | false =>
      have hb0 := hie h
      simp [newE, h, hb0]
    | true =>
      simp only [newE, h, ite_true]
      rw [normSq_smul, hu_n, mul_one, Real.sq_sqrt (by linarith [normSq_nonneg Le])]
  have hno : normSq newO = normSq Lo + 2 * bo := by
    cases h : actO with
    | false =>
      have hb0 := hio h
      simp [newO, h, hb0]
    | true =>
      simp only [newO, h, ite_true]
      rw [normSq_smul, hv_n, mul_one, mul_pow, hsgn, one_mul,
          Real.sq_sqrt (by linarith [normSq_nonneg Lo])]
  rw [hpar, normSq_add, horth, hne, hno, hdec.2.2.2.2]
  ring

/-- 3. Reset reflection equivariance J(R_+(L)) = R_-(J L) and equal-storage sign reversal. -/
theorem reset_reflection_equivariance {n : ℕ} (rev : Fin n → Fin n) (hinv : ∀ i, rev (rev i) = i)
    (u v L : Fin n → ℝ)
    (hu_e : ∀ i, u (rev i) = u i) (hv_o : ∀ i, v (rev i) = -v i)
    (actE actO : Bool) (be bo sgn : ℝ) :
    (fun i => parityResetLag rev u v L actE actO be bo sgn (rev i)) =
      parityResetLag rev u v (fun i => L (rev i)) actE actO be bo (-sgn) := by
  have he_eq : evenPart rev (fun i => L (rev i)) = evenPart rev L := by
    funext i; unfold evenPart; dsimp only; rw [hinv i]; ring
  have ho_eq : oddPart rev (fun i => L (rev i)) = fun i => -oddPart rev L i := by
    funext i; unfold oddPart; dsimp only; rw [hinv i]; ring
  have hno_eq : normSq (oddPart rev (fun i => L (rev i))) = normSq (oddPart rev L) := by
    rw [ho_eq]
    unfold normSq vdot
    exact sum_congr rfl fun i _ => by ring
  funext i
  unfold parityResetLag
  rw [he_eq, hno_eq, hu_e i, hv_o i]
  cases actE <;> cases actO <;> simp [evenPart, oddPart, hinv i] <;> ring

/-- 4. Orthogonal travel splitting and mixed radius/additive cross-term storage identity. -/
theorem mixed_radius_additive_travel_split {n : ℕ} (rev : Fin n → Fin n)
    (hinv : ∀ i, rev (rev i) = i) (Le Lo dE dO : Fin n → ℝ)
    (hLe : ∀ i, Le (rev i) = Le i) (hLo : ∀ i, Lo (rev i) = -Lo i)
    (hdE : ∀ i, dE (rev i) = dE i) (hdO : ∀ i, dO (rev i) = -dO i) :
    vdot dE dO = 0 ∧
    normSq (fun i => dE i + dO i) = normSq dE + normSq dO ∧
    (normSq (fun i => (Le i + dE i) + (Lo i + dO i)) - normSq (fun i => Le i + Lo i)) / 2 =
      (vdot Le dE + normSq dE / 2) + (vdot Lo dO + normSq dO / 2) := by
  have hdo : vdot dE dO = 0 := vdot_even_odd_zero rev hinv dE dO hdE hdO
  have hlo : vdot Le Lo = 0 := vdot_even_odd_zero rev hinv Le Lo hLe hLo
  have hsum_e : ∀ i, (fun k => Le k + dE k) (rev i) = (fun k => Le k + dE k) i := by
    intro i; dsimp only; rw [hLe i, hdE i]
  have hsum_o : ∀ i, (fun k => Lo k + dO k) (rev i) = -(fun k => Lo k + dO k) i := by
    intro i; dsimp only; rw [hLo i, hdO i]; ring
  have hsum_orth : vdot (fun k => Le k + dE k) (fun k => Lo k + dO k) = 0 :=
    vdot_even_odd_zero rev hinv _ _ hsum_e hsum_o
  refine ⟨hdo, ?_, ?_⟩
  · rw [normSq_add, hdo]; ring
  · have h1 := normSq_add (fun k => Le k + dE k) (fun k => Lo k + dO k)
    have h2 := normSq_add Le Lo
    have h3 := normSq_add Le dE
    have h4 := normSq_add Lo dO
    rw [h1, hsum_orth, h2, hlo, h3, h4]
    ring

/-- Wall source potential U(j, X) = -10 j X, switch work, motion transfer, and shock jump. -/
def sourcePotential (j X : ℝ) : ℝ := -10 * j * X
def switchWork (jPrev jCur X : ℝ) : ℝ := -10 * X * (jCur - jPrev)
def motionTransfer (jCur XBefore XAfter : ℝ) : ℝ := 10 * jCur * (XAfter - XBefore)
def shockSourceJump (j dX : ℝ) : ℝ := -10 * j * dX

/-- 5. Lag-preserving wall shock invariance of spring storage and exact source-potential jump. -/
theorem lag_preserving_shock_invariance {n : ℕ} (K S δ : Fin n → ℝ) (j X dX : ℝ) :
    normSq (fun i => (K i + δ i) - (S i + δ i)) / 2 = normSq (fun i => K i - S i) / 2 ∧
    sourcePotential j (X + dX) - sourcePotential j X = shockSourceJump j dX ∧
    shockSourceJump 0 dX = 0 ∧
    shockSourceJump j (-0.04) = 0.4 * j := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · have h : (fun i => (K i + δ i) - (S i + δ i)) = fun i => K i - S i := funext fun i => by ring
    rw [h]
  · unfold sourcePotential shockSourceJump; ring
  · unfold shockSourceJump; ring
  · unfold shockSourceJump; ring

/-- 6. Finite variable-load source telescope with a shock boundary right before step s < n.
Here XPre d is the wall sum entering update d (already shifted at d = s), XPost d is the
raw wall sum exiting update d, with XPre (d + 1) = XPost d for d + 1 ≠ s and
XPre s = XPost (s - 1) + dX (assuming s > 0 and constant load across the shock jSeq s = jSeq s). -/
theorem source_telescope_with_shock (n s : ℕ) (hs0 : 0 < s) (hsn : s < n)
    (jSeq XPre XPost : ℕ → ℝ) (dX : ℝ)
    (hcont : ∀ d, d + 1 < n → d + 1 ≠ s → XPre (d + 1) = XPost d)
    (hshock : XPre s = XPost (s - 1) + dX) :
    sourcePotential (jSeq n) (XPost (n - 1)) - sourcePotential (jSeq 0) (XPre 0) =
      (∑ d ∈ range n, switchWork (jSeq d) (jSeq (d + 1)) (XPre d))
      + shockSourceJump (jSeq s) dX
      - (∑ d ∈ range n, motionTransfer (jSeq (d + 1)) (XPre d) (XPost d)) := by
  have hstep : ∀ d : ℕ,
      sourcePotential (jSeq (d + 1)) (XPost d) - sourcePotential (jSeq d) (XPre d) =
        switchWork (jSeq d) (jSeq (d + 1)) (XPre d) -
          motionTransfer (jSeq (d + 1)) (XPre d) (XPost d) := by
    intro d; unfold sourcePotential switchWork motionTransfer; ring
  have htel : ∀ m : ℕ, m ≤ n → 0 < m →
      sourcePotential (jSeq m) (XPost (m - 1)) - sourcePotential (jSeq 0) (XPre 0) =
        (∑ d ∈ range m, switchWork (jSeq d) (jSeq (d + 1)) (XPre d))
        + (if s < m then shockSourceJump (jSeq s) dX else 0)
        - (∑ d ∈ range m, motionTransfer (jSeq (d + 1)) (XPre d) (XPost d)) := by
    intro m hm hm0
    induction m with
    | zero => omega
    | succ k ih =>
      cases k with
      | zero =>
        have hns : ¬ s < 1 := by omega
        rw [range_one, sum_singleton, sum_singleton, if_neg hns]
        have h0 := hstep 0
        linarith
      | succ k' =>
        have hih := ih (by omega) (by omega)
        have hsw : (∑ d ∈ range (k' + 2), switchWork (jSeq d) (jSeq (d + 1)) (XPre d)) =
            (∑ d ∈ range (k' + 1), switchWork (jSeq d) (jSeq (d + 1)) (XPre d))
            + switchWork (jSeq (k' + 1)) (jSeq (k' + 2)) (XPre (k' + 1)) := sum_range_succ _ _
        have hmo : (∑ d ∈ range (k' + 2), motionTransfer (jSeq (d + 1)) (XPre d) (XPost d)) =
            (∑ d ∈ range (k' + 1), motionTransfer (jSeq (d + 1)) (XPre d) (XPost d))
            + motionTransfer (jSeq (k' + 2)) (XPre (k' + 1)) (XPost (k' + 1)) := sum_range_succ _ _
        rw [hsw, hmo]
        have hk := hstep (k' + 1)
        have hsimp1 : k' + 2 - 1 = k' + 1 := by omega
        have hsimp0 : k' + 1 - 1 = k' := by omega
        rw [hsimp1]
        rw [hsimp0] at hih
        by_cases hks : k' + 1 = s
        · have hlt1 : s < k' + 2 := by omega
          have hlt0 : ¬ s < k' + 1 := by omega
          rw [if_pos hlt1]
          rw [if_neg hlt0] at hih
          have hsh : sourcePotential (jSeq (k' + 1)) (XPre (k' + 1)) -
              sourcePotential (jSeq (k' + 1)) (XPost k') = shockSourceJump (jSeq s) dX := by
            rw [hks, hshock]
            have hsub : s - 1 = k' := by omega
            rw [hsub]
            unfold sourcePotential shockSourceJump; ring
          linarith
        · have heq_if : (if s < k' + 2 then shockSourceJump (jSeq s) dX else 0) =
              (if s < k' + 1 then shockSourceJump (jSeq s) dX else 0) := by
            by_cases hs1 : s < k' + 1
            · rw [if_pos (by omega), if_pos hs1]
            · rw [if_neg (by omega), if_neg hs1]
          rw [heq_if]
          have hxc : XPre (k' + 1) = XPost k' := hcont k' (by omega) hks
          have hsp : sourcePotential (jSeq (k' + 1)) (XPre (k' + 1)) =
              sourcePotential (jSeq (k' + 1)) (XPost k') := by rw [hxc]
          linarith
  have hmain := htel n le_rfl (by omega)
  rw [if_pos hsn] at hmain
  exact hmain

/-- 7. Conditional fixed-point realization of constant-storage trickle under linear reset dynamics.
Given the linear equilibrium equation at post-reset amplitude xStar ≥ 0 and storage fuel
bStar = (xStar² - lagNormSq) / 2, the executed radius rExec = √(lagNormSq + 2 bStar) equals
xStar and feeding rExec directly into the linear reset-update map reproduces zStar identically. -/
theorem conditional_fixed_point_realization {m : ℕ}
    (T P : (Fin m → ℝ) → (Fin m → ℝ)) (e d zStar : Fin m → ℝ)
    (lagNormSq xStar bStar : ℝ)
    (hx : 0 ≤ xStar)
    (hfix : ∀ i, T (fun k => P zStar k + xStar * e k) i + d i = zStar i)
    (hfuel : bStar = (xStar ^ 2 - lagNormSq) / 2) :
    let rExec := Real.sqrt (lagNormSq + 2 * bStar)
    rExec = xStar ∧
    (∀ i, T (fun k => P zStar k + rExec * e k) i + d i = zStar i) := by
  intro rExec
  have hr : rExec = xStar := by
    dsimp only [rExec]
    have hrad : lagNormSq + 2 * bStar = xStar ^ 2 := by linarith
    rw [hrad, Real.sqrt_sq hx]
  refine ⟨hr, ?_⟩
  intro i
  rw [hr]
  exact hfix i

/-- Quadratic form uᵀ Q u for a carryover matrix Q. -/
def quadForm {m : ℕ} (Q : Fin m → Fin m → ℝ) (u : Fin m → ℝ) : ℝ :=
  ∑ a : Fin m, ∑ b : Fin m, u a * Q a b * u b

/-- 8. Conditional parity separation and batch scaling under a reflection-commuting linear map.
Assuming T is additive, homogeneous, and commutes with involution rev, then:
- T preserves mirror-even and mirror-odd parity;
- the combined scaled response T(c • zE + zO) splits linearly into even part c • T(zE)
  and odd part T(zO);
- scaling the even schedule xE by batch ratio c = j_b / j̄ scales even carryover storage
  quadratically by c² while leaving unscaled odd carryover storage invariant. -/
theorem conditional_parity_batch_scaling {n m : ℕ} (rev : Fin n → Fin n)
    (T : (Fin n → ℝ) → (Fin n → ℝ))
    (hadd : ∀ u v i, T (fun k => u k + v k) i = T u i + T v i)
    (hsmul : ∀ (a : ℝ) u i, T (fun k => a * u k) i = a * T u i)
    (hcomm : ∀ u i, T (fun k => u (rev k)) i = T u (rev i))
    (zE zO : Fin n → ℝ)
    (hzE : ∀ i, zE (rev i) = zE i) (hzO : ∀ i, zO (rev i) = -zO i)
    (Q : Fin m → Fin m → ℝ) (xE xO : Fin m → ℝ) (c : ℝ) :
    let comb : Fin n → ℝ := fun k => c * zE k + zO k
    (∀ i, T zE (rev i) = T zE i) ∧
    (∀ i, T zO (rev i) = -T zO i) ∧
    (∀ i, T comb i = c * T zE i + T zO i) ∧
    (∀ i, evenPart rev (T comb) i = c * T zE i) ∧
    (∀ i, oddPart rev (T comb) i = T zO i) ∧
    quadForm Q (fun a => c * xE a) / 2 + quadForm Q xO / 2 =
      c ^ 2 * (quadForm Q xE / 2) + quadForm Q xO / 2 := by
  intro comb
  have hTe : ∀ i, T zE (rev i) = T zE i := by
    intro i
    have h1 := (hcomm zE i).symm
    have h2 : (fun k => zE (rev k)) = zE := funext hzE
    rw [h2] at h1
    exact h1
  have hTo : ∀ i, T zO (rev i) = -T zO i := by
    intro i
    have h1 := (hcomm zO i).symm
    have h2 : (fun k => zO (rev k)) = fun k => (-1 : ℝ) * zO k :=
      funext fun k => by rw [hzO k]; ring
    rw [h2, hsmul (-1) zO i] at h1
    linarith
  have hTcomb : ∀ i, T comb i = c * T zE i + T zO i := by
    intro i
    dsimp only [comb]
    rw [hadd (fun k => c * zE k) zO i, hsmul c zE i]
  have hEvenComb : ∀ i, evenPart rev (T comb) i = c * T zE i := by
    intro i
    unfold evenPart
    rw [hTcomb i, hTcomb (rev i), hTe i, hTo i]
    ring
  have hOddComb : ∀ i, oddPart rev (T comb) i = T zO i := by
    intro i
    unfold oddPart
    rw [hTcomb i, hTcomb (rev i), hTe i, hTo i]
    ring
  have hQuad : quadForm Q (fun a => c * xE a) = c ^ 2 * quadForm Q xE := by
    unfold quadForm
    rw [mul_sum]
    refine sum_congr rfl fun a _ => ?_
    rw [mul_sum]
    exact sum_congr rfl fun b _ => by ring
  refine ⟨hTe, hTo, hTcomb, hEvenComb, hOddComb, ?_⟩
  rw [hQuad]
  ring

#print axioms reflection_involution_orthog_norm
#print axioms parity_reset_storage_gain
#print axioms reset_reflection_equivariance
#print axioms mixed_radius_additive_travel_split
#print axioms lag_preserving_shock_invariance
#print axioms source_telescope_with_shock
#print axioms conditional_fixed_point_realization
#print axioms conditional_parity_batch_scaling

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_reset_reflection_equivariance : NodeMeta :=
  { decl := ``reset_reflection_equivariance,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: antisymmetric interior pacing; SCOPE: CB-003Z reversible gradient", "PROVENANCE: lock-introduced (CB-003Z, sha256=774eb55b9751ecdb)"],
    title := "CB-003Z [lock-introduced] — Mirror-reflection equivariance of parity-decoupled skew gradient",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SteadyGradient.lean" }

def node_lag_preserving_shock_invariance : NodeMeta :=
  { decl := ``lag_preserving_shock_invariance,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: shock perturbation on trickle schedule; SCOPE: CB-003Z shock attenuation", "PROVENANCE: lock-introduced (CB-003Z, sha256=774eb55b9751ecdb)"],
    title := "CB-003Z [lock-introduced] — Lag-preserving shock invariance of steady maintenance trickle",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SteadyGradient.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.SteadyGradient
