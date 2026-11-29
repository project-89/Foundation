/-
Rung 0 (substrate) — PASSIVE-CARRY GEOMETRIC ERASURE, WRITE-GATED TWO-REGISTER SPECIFICATION,
AND MULTI-HOP FORWARD ELIGIBILITY / ADJOINT EQUIVALENCE WITHOUT REVERSE TRAVERSAL
(backing `THOUGHT-2`, `TEMPORAL-3`, `d410`, and `d411`).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib +
`DelayedSuccessorEligibility` + `NullBroadcast`):
1. PASSIVE-CARRY GEOMETRIC ERASURE BOUND:
   * `passiveCarry_closed_form`: for a passive state buffer `s_{k+1} = ρ * s_k + d_k`,
     `passiveCarry ρ s₀ d k = ρ ^ k * s₀ + ∑ j ∈ Finset.range k, ρ ^ (k - 1 - j) * d j`.
   * `passiveCarry_two_traj_sep_bound`: under identical distractors `d` and `0 ≤ ρ`,
     `|s_k - s'_k| = ρ ^ k * |s₀ - s₀'|` (geometrically contracting whenever `ρ < 1`).
   * `passiveCarry_distractor_bound` & `passiveCarry_constant_distractor`: for `0 ≤ ρ < 1` and
     bounded distractors `|d_j| ≤ δ`, the accumulated distractor perturbation is bounded by
     `δ * (1 - ρ ^ k) / (1 - ρ)`; the constant stream `d_j = δ` attains this exact value.
   * `passiveCarry_finite_horizon`: for any `0 ≤ ρ < 1`, initial separation `s₀' < s₀`, distractor
     bound `δ > 0`, and EACH target margin `ε > 0`, there exists a finite horizon `K : ℕ` such that
     for ALL `k ≥ K`:
     (a) under identical distractors `d`, `|passiveCarry ρ s₀ d k - passiveCarry ρ s₀' d k| < ε`;
     (b) the worst-case accumulated distractor `δ * (1 - ρ^k) / (1 - ρ)` strictly exceeds the
         surviving signal `ρ^k * (s₀ - s₀')`; and
     (c) the explicit adversarial bounded distractor pair `d ≡ -δ`, `d' ≡ +δ` (`|d|, |d'| ≤ δ`)
         strictly inverts the two trajectories
         (`passiveCarry ρ s₀ (fun _ => -δ) k < passiveCarry ρ s₀' (fun _ => δ) k`).
2. WRITE-GATED TWO-REGISTER COMMIT-SLOT SPECIFICATION & CAUSAL ABLATION (`THOUGHT-2`):
   * `gated_ctx_invariant_of_gate_false`: for a two-register state `(fast, ctx)` with write-gated
     `ctx`, `ctx` is strictly invariant across arbitrary distractor / observations-OFF sequences of
     any length `k` while `gate = false`.
   * `gated_readout_delay_invariant`: reading out `(ctx, probe)` (ctx-only readout) after any
     closed-gate delay `k` equals the delay-0 readout identically.
   * `mid_delay_causal_ablation_collapse`: for ctx-only readouts, mid-delay causal reset `ctx := 0`
     collapses any two context branches `P` and `Q` to identical post-delay outputs
     (`readout_P = readout_Q = readout 0 q`, zero mutual discrimination), while without ablation the
     initial readout margin `|readout stP.ctx q - readout stQ.ctx q|` is strictly preserved across
     arbitrary closed-gate delay.
3. MULTI-HOP FORWARD ELIGIBILITY & GENERAL LINEAR ADJOINT EQUIVALENCE (`TEMPORAL-3`):
   * `forwardElig_eq_discounted_sum`: for an `L`-hop local sensitivity sequence `g : ℕ → V` in ANY
     real vector space `V`, the forward decaying trace `e_{t+1} = γ • e_t + g_t` (`e_0 = 0`, state
     size `O(1)` in hop depth `L`) equals `∑ t ∈ Finset.range L, γ ^ (L - 1 - t) • g t`.
   * `forwardElig_terminal_credit_eq_reverse_sum` & `forwardEligScalar_terminal_credit_eq_reverse_sum`:
     multiplying terminal outcome `r_L` by `forwardElig γ g L` equals the exact discounted sum
     `∑ t ∈ Finset.range L, γ ^ (L - 1 - t) • (r_L • g t)` (scalar-`γ` discount; equals exact
     multi-hop linear credit when every hop Jacobian is `γ • I`).
   * `forwardLinTrace_eq_reverse_adjoint_sum`: **GENERAL TIME-VARYING OPERATOR EQUIVALENCE** —
     for arbitrary time-varying hop linear operators `A : ℕ → (V →ₗ[ℝ] V)`, local sensitivities
     `g : ℕ → V`, and terminal linear readout `c : V →ₗ[ℝ] ℝ`, the forward trace
     `e_{t+1} = A t (e_t) + g_t` evaluated at `c` equals the explicit reverse-time adjoint recursion
     `∑ t ∈ Finset.range L, (revAdjointSteps c A L (L - 1 - t)) (g t)`!
   * `forwardElig_matrix_entrywise`: entrywise matrix specialization for `Matrix (Fin m) (Fin n) ℝ`.
   * `forwardElig_eq_nullBroadcast_eligibility`: exact identification proving that the Foundation
     spine's leaky bond eligibility recursion `Foundation.Rung0.eligibility κ η f L` (used in
     `NullBroadcast` and `DelayedSuccessorEligibility.antisymmetric_scalar_debt`) is literally
     `forwardElig κ (fun t => (-η) • f t) L`!
4. ZERO-MEAN ALIGNMENT UNDER SHUFFLED DELAYED OUTCOME (`EP_ShufElig` CONTROL LAW):
   * `shuffled_sign_flip_zero_mean` & `shuffled_bool_uniform_zero_mean`: symmetric `+r` / `-r`
     delayed outcomes paired with a fixed trace produce identically `0` expected update.
   * `shuffled_perm_batch_expectation` & `shuffled_perm_zero_mean_of_sum_zero`: exact finite
     uniform permutation-shuffling identity over `Equiv.Perm (Fin N)` (`N ≥ 1`) — averaging
     `∑ i, r (π i) • e i` over all `N!` outcome shuffles `π` equals
     `(∑ j, r j) • ((1 / N) • ∑ i, e i)`, vanishing identically whenever `∑ j, r j = 0`.

SCOPE (honest; do not round up):
- Pure real analysis, linear algebra, and finite combinatorics over `ℝ`-vector spaces and
  two-register state specifications.
- Part 2 certifies the algebraic specification of an externally write-gated two-register state
  machine with a ctx-only readout (`fast` is not reset by `ablateCtx` and is not read by `readout`);
  it does NOT prove that any particular physical/dynamical network realizes this specification, nor
  does it model geometric orthogonality beyond register separation.
- In Part 3, scalar-`γ` `forwardElig` matches exact multi-hop credit only for `γ • I` hop
  Jacobians; general time-varying linear hop Jacobians `A_t` are handled by
  `forwardLinTrace_eq_reverse_adjoint_sum` (whose forward state size is `O(1)` in hop depth `L`
  but scales with `dim V`).
- Does NOT formalize empirical `d410`/`d411` simulation accuracy curves.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DelayedSuccessorEligibility

namespace Foundation.Rung0.WorkingContextDelayedCredit

open Foundation.Meta
open scoped BigOperators

/-! ## Part 1: Passive-Carry Geometric Erasure Bound -/

/-- One step of a passive carry buffer `s_{k+1} = ρ * s_k + d_k`. -/
def passiveStep (ρ s d : ℝ) : ℝ := ρ * s + d

/-- `k`-step evolution of a passive carry buffer starting at `s₀` under distractor
sequence `d : ℕ → ℝ`. -/
def passiveCarry (ρ s₀ : ℝ) (d : ℕ → ℝ) : ℕ → ℝ
  | 0 => s₀
  | k + 1 => passiveStep ρ (passiveCarry ρ s₀ d k) (d k)

/-- **EXACT CLOSED-FORM PASSIVE-CARRY DECOMPOSITION:**
after `k` steps, the buffer equals `ρ^k * s₀` plus the accumulated discounted distractor sum
`∑_{j=0}^{k-1} ρ^{k-1-j} * d_j`. -/
theorem passiveCarry_closed_form (ρ s₀ : ℝ) (d : ℕ → ℝ) (k : ℕ) :
    passiveCarry ρ s₀ d k =
      ρ ^ k * s₀ + ∑ j ∈ Finset.range k, ρ ^ (k - 1 - j) * d j := by
  induction k with
  | zero => simp [passiveCarry]
  | succ k ih =>
    rw [passiveCarry, passiveStep, ih, Finset.sum_range_succ]
    have hpow : ρ * (ρ ^ k * s₀) = ρ ^ (k + 1) * s₀ := by
      rw [pow_succ]; ring
    have hsum : ρ * ∑ j ∈ Finset.range k, ρ ^ (k - 1 - j) * d j =
        ∑ j ∈ Finset.range k, ρ ^ (k - j) * d j := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j hj => ?_
      have hjk : j < k := Finset.mem_range.mp hj
      have hexp : k - j = (k - 1 - j) + 1 := by omega
      rw [hexp, pow_succ]
      ring
    simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul]
    rw [mul_add, hpow, hsum, add_assoc]

/-- Exact difference of two passive-carry trajectories under identical distractors `d`:
`s_k - s'_k = ρ^k * (s₀ - s₀')`. -/
theorem passiveCarry_two_traj_diff (ρ s₀ s₀' : ℝ) (d : ℕ → ℝ) (k : ℕ) :
    passiveCarry ρ s₀ d k - passiveCarry ρ s₀' d k = ρ ^ k * (s₀ - s₀') := by
  rw [passiveCarry_closed_form, passiveCarry_closed_form]
  ring

/-- **EXACT TWO-TRAJECTORY SEPARATION IDENTITY UNDER IDENTICAL DISTRACTORS:**
for any `0 ≤ ρ`, `|s_k - s'_k| = ρ^k * |s₀ - s₀'|` (geometrically contracting when `ρ < 1`). -/
theorem passiveCarry_two_traj_sep_bound {ρ : ℝ} (hρ : 0 ≤ ρ)
    (s₀ s₀' : ℝ) (d : ℕ → ℝ) (k : ℕ) :
    |passiveCarry ρ s₀ d k - passiveCarry ρ s₀' d k| = ρ ^ k * |s₀ - s₀'| := by
  rw [passiveCarry_two_traj_diff, abs_mul, abs_of_nonneg (pow_nonneg hρ k)]

/-- Exact geometric sum of `ρ ^ (k - 1 - j)` over `j ∈ Finset.range k`. -/
private lemma geom_sum_reverse_index {ρ : ℝ} (hρ1 : ρ ≠ 1) (k : ℕ) :
    (∑ j ∈ Finset.range k, ρ ^ (k - 1 - j)) = (1 - ρ ^ k) / (1 - ρ) := by
  have h1 : (∑ j ∈ Finset.range k, ρ ^ (k - 1 - j)) = ∑ j ∈ Finset.range k, ρ ^ j := by
    rw [← Finset.sum_range_reflect (fun j => ρ ^ j) k]
  rw [h1]
  have hne : (1 : ℝ) - ρ ≠ 0 := sub_ne_zero.mpr (Ne.symm hρ1)
  have hmul : (∑ j ∈ Finset.range k, ρ ^ j) * (1 - ρ) = 1 - ρ ^ k := by
    have h := geom_sum_mul ρ k
    linarith
  exact eq_div_of_mul_eq hne hmul

/-- **EXACT WORST-CASE DISTRACTOR ACCUMULATION BOUND:**
for `0 ≤ ρ < 1` and bounded distractors `|d j| ≤ δ` (`j < k`), the accumulated distractor term is
bounded in magnitude by `δ * (1 - ρ^k) / (1 - ρ)`. -/
theorem passiveCarry_distractor_bound {ρ δ : ℝ} (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (d : ℕ → ℝ) (k : ℕ) (hd : ∀ j < k, |d j| ≤ δ) :
    |∑ j ∈ Finset.range k, ρ ^ (k - 1 - j) * d j| ≤ δ * (1 - ρ ^ k) / (1 - ρ) := by
  have hρ_ne : ρ ≠ 1 := ne_of_lt hρ1
  calc |∑ j ∈ Finset.range k, ρ ^ (k - 1 - j) * d j|
      ≤ ∑ j ∈ Finset.range k, |ρ ^ (k - 1 - j) * d j| := Finset.abs_sum_le_sum_abs _ _
    _ = ∑ j ∈ Finset.range k, ρ ^ (k - 1 - j) * |d j| := by
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [abs_mul, abs_of_nonneg (pow_nonneg hρ0 _)]
    _ ≤ ∑ j ∈ Finset.range k, ρ ^ (k - 1 - j) * δ := by
        refine Finset.sum_le_sum fun j hj => ?_
        exact mul_le_mul_of_nonneg_left (hd j (Finset.mem_range.mp hj)) (pow_nonneg hρ0 _)
    _ = (∑ j ∈ Finset.range k, ρ ^ (k - 1 - j)) * δ := (Finset.sum_mul _ _ _).symm
    _ = ((1 - ρ ^ k) / (1 - ρ)) * δ := by rw [geom_sum_reverse_index hρ_ne k]
    _ = δ * (1 - ρ ^ k) / (1 - ρ) := by ring

/-- **TIGHTNESS WITNESS:** the constant distractor stream `d j = δ` attains the exact accumulated
perturbation `δ * (1 - ρ^k) / (1 - ρ)` at every step `k`. -/
theorem passiveCarry_constant_distractor {ρ : ℝ} (hρ1 : ρ ≠ 1) (s₀ δ : ℝ) (k : ℕ) :
    passiveCarry ρ s₀ (fun _ => δ) k = ρ ^ k * s₀ + δ * (1 - ρ ^ k) / (1 - ρ) := by
  rw [passiveCarry_closed_form, ← Finset.sum_mul, geom_sum_reverse_index hρ1 k]
  ring

/-- **FINITE PASSIVE-CARRY HORIZON THEOREM:**
for any contraction `0 ≤ ρ < 1`, distinct initial states `s₀' < s₀`, distractor amplitude `δ > 0`,
and EACH target margin `ε > 0`, there exists a finite horizon `K : ℕ` (depending on `ε`, `ρ`,
`s₀ - s₀'`, `δ`) such that for ALL `k ≥ K`:
1. Under identical distractors `d`, the surviving signal separation drops below `ε`:
   `|passiveCarry ρ s₀ d k - passiveCarry ρ s₀' d k| < ε`;
2. The worst-case accumulated distractor `δ * (1 - ρ^k) / (1 - ρ)` strictly exceeds the surviving
   signal `ρ^k * (s₀ - s₀')`;
3. The explicit adversarial bounded distractor pair `d ≡ -δ`, `d' ≡ +δ` (`|d|, |d'| ≤ δ`) strictly
   inverts the two trajectories (`passiveCarry ρ s₀ (fun _ => -δ) k < passiveCarry ρ s₀' (fun _ => δ) k`). -/
theorem passiveCarry_finite_horizon {ρ s₀ s₀' δ ε : ℝ}
    (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) (hs : s₀' < s₀) (hδ : 0 < δ) (hε : 0 < ε) :
    ∃ K : ℕ, ∀ k ≥ K,
      (∀ d : ℕ → ℝ, |passiveCarry ρ s₀ d k - passiveCarry ρ s₀' d k| < ε) ∧
      ρ ^ k * (s₀ - s₀') < δ * (1 - ρ ^ k) / (1 - ρ) ∧
      passiveCarry ρ s₀ (fun _ => -δ) k < passiveCarry ρ s₀' (fun _ => δ) k := by
  have h1mρ : 0 < 1 - ρ := sub_pos.mpr hρ1
  have hΔ : 0 < s₀ - s₀' := sub_pos.mpr hs
  have hρ_ne : ρ ≠ 1 := ne_of_lt hρ1
  set η : ℝ := min (ε / (s₀ - s₀')) (δ / ((s₀ - s₀') * (1 - ρ) + δ))
  have hη_pos : 0 < η := by
    apply lt_min
    · exact div_pos hε hΔ
    · exact div_pos hδ (by positivity)
  obtain ⟨K, hK⟩ := exists_pow_lt_of_lt_one hη_pos hρ1
  refine ⟨K, fun k hk => ?_⟩
  have hpow_le : ρ ^ k ≤ ρ ^ K := pow_le_pow_of_le_one hρ0 (le_of_lt hρ1) hk
  have hpow_lt_η : ρ ^ k < η := lt_of_le_of_lt hpow_le hK
  have hpow_lt1 : ρ ^ k < ε / (s₀ - s₀') := lt_of_lt_of_le hpow_lt_η (min_le_left _ _)
  have hpow_lt2 : ρ ^ k < δ / ((s₀ - s₀') * (1 - ρ) + δ) :=
    lt_of_lt_of_le hpow_lt_η (min_le_right _ _)
  have hsep : ∀ d : ℕ → ℝ, |passiveCarry ρ s₀ d k - passiveCarry ρ s₀' d k| < ε := by
    intro d
    rw [passiveCarry_two_traj_sep_bound hρ0, abs_of_pos hΔ]
    exact (lt_div_iff₀ hΔ).mp hpow_lt1
  have hdom : ρ ^ k * (s₀ - s₀') < δ * (1 - ρ ^ k) / (1 - ρ) := by
    have hden_pos : 0 < (s₀ - s₀') * (1 - ρ) + δ := by positivity
    have hmul : ρ ^ k * ((s₀ - s₀') * (1 - ρ) + δ) < δ := (lt_div_iff₀ hden_pos).mp hpow_lt2
    rw [lt_div_iff₀ h1mρ]
    linarith
  have hinv : passiveCarry ρ s₀ (fun _ => -δ) k < passiveCarry ρ s₀' (fun _ => δ) k := by
    rw [passiveCarry_constant_distractor hρ_ne, passiveCarry_constant_distractor hρ_ne]
    have hdist_nn : 0 ≤ δ * (1 - ρ ^ k) / (1 - ρ) := by
      have h1 : 0 ≤ 1 - ρ ^ k := sub_nonneg.mpr (pow_le_one₀ hρ0 (le_of_lt hρ1))
      positivity
    have hneg : (-δ) * (1 - ρ ^ k) / (1 - ρ) = -(δ * (1 - ρ ^ k) / (1 - ρ)) := by ring
    rw [hneg]
    linarith
  exact ⟨hsep, hdom, hinv⟩

/-! ## Part 2: Write-Gated Two-Register Commit-Slot Specification & Causal Ablation (`THOUGHT-2`) -/

/-- Two-register working-context state separating a fast recurrent register `fast` from a
write-gated commit-slot register `ctx`. -/
structure TwoRegisterState (Fast Ctx : Type*) where
  fast : Fast
  ctx : Ctx

/-- One gated transition step: `fast` evolves freely on every input `(gate, obs)`, while `ctx` is
strictly write-gated (updated ONLY when `gate = true`; preserved identically when `gate = false`). -/
def gatedStep {Fast Ctx Obs : Type*}
    (fastUpdate : Fast → Ctx → Obs → Fast)
    (ctxWrite : Ctx → Obs → Ctx)
    (st : TwoRegisterState Fast Ctx)
    (gate : Bool) (obs : Obs) : TwoRegisterState Fast Ctx :=
  ⟨fastUpdate st.fast st.ctx obs, if gate then ctxWrite st.ctx obs else st.ctx⟩

/-- Run a two-register state over an arbitrary finite sequence of `(gate, obs)` inputs. -/
def runGated {Fast Ctx Obs : Type*}
    (fastUpdate : Fast → Ctx → Obs → Fast)
    (ctxWrite : Ctx → Obs → Ctx)
    (st : TwoRegisterState Fast Ctx) :
    List (Bool × Obs) → TwoRegisterState Fast Ctx
  | [] => st
  | (gate, obs) :: rest =>
      runGated fastUpdate ctxWrite (gatedStep fastUpdate ctxWrite st gate obs) rest

/-- Causal ablation operator resetting the working-context commit slot to `0` while leaving `fast`
untouched. -/
def ablateCtx {Fast Ctx : Type*} [Zero Ctx]
    (st : TwoRegisterState Fast Ctx) : TwoRegisterState Fast Ctx :=
  ⟨st.fast, 0⟩

/-- **STRICT INVARIANCE OF WRITE-GATED COMMIT SLOT ACROSS ARBITRARY DISTRACTOR SEQUENCES:**
while `gate = false`, `ctx` is strictly invariant across ANY sequence `seq` of ANY length `k`,
regardless of how `fastUpdate` or distractors perturb the fast register. -/
theorem gated_ctx_invariant_of_gate_false {Fast Ctx Obs : Type*}
    (fastUpdate : Fast → Ctx → Obs → Fast)
    (ctxWrite : Ctx → Obs → Ctx)
    (st : TwoRegisterState Fast Ctx)
    (seq : List (Bool × Obs))
    (hclosed : ∀ p ∈ seq, p.1 = false) :
    (runGated fastUpdate ctxWrite st seq).ctx = st.ctx := by
  induction seq generalizing st with
  | nil => rfl
  | cons p rest ih =>
    rcases p with ⟨gate, obs⟩
    have hgate : gate = false := hclosed (gate, obs) (List.mem_cons_self ..)
    have hrest : ∀ q ∈ rest, q.1 = false := fun q hq => hclosed q (List.mem_cons_of_mem _ hq)
    simp only [runGated, gatedStep, hgate, Bool.false_eq_true, ↓reduceIte]
    exact ih ⟨fastUpdate st.fast st.ctx obs, st.ctx⟩ hrest

/-- **EXACT DELAY-INVARIANCE OF CTX-ONLY READOUT:**
for any ctx-only readout map `readout : Ctx → Probe → Out` and probe `q`, reading out after any
closed-gate delay sequence `seq` of arbitrary length equals the delay-0 readout identically. -/
theorem gated_readout_delay_invariant {Fast Ctx Obs Probe Out : Type*}
    (fastUpdate : Fast → Ctx → Obs → Fast)
    (ctxWrite : Ctx → Obs → Ctx)
    (readout : Ctx → Probe → Out)
    (st : TwoRegisterState Fast Ctx)
    (seq : List (Bool × Obs))
    (hclosed : ∀ p ∈ seq, p.1 = false)
    (q : Probe) :
    readout (runGated fastUpdate ctxWrite st seq).ctx q = readout st.ctx q := by
  rw [gated_ctx_invariant_of_gate_false fastUpdate ctxWrite st seq hclosed]

/-- **MID-DELAY CAUSAL ABLATION COLLAPSE FOR CTX-ONLY READOUTS (`THOUGHT-2` SPECIFICATION):**
given two context branches `stP, stQ` evolving through a pre-ablation closed-gate delay `seq₁` and
post-ablation closed-gate delay `seq₂`:
1. WITHOUT ablation, the full delay `seq₁ ++ seq₂` preserves the exact ctx-only readout margin
   `|readout stP.ctx q - readout stQ.ctx q|`;
2. WITH mid-delay causal reset `ablateCtx` (`ctx := 0`), BOTH branches collapse to identical
   post-delay context `0` and IDENTICAL ctx-only readout `readout 0 q` (zero mutual discrimination;
   note `fast` is not reset and is not read by `readout`). -/
theorem mid_delay_causal_ablation_collapse {Fast Ctx Obs Probe : Type*} [Zero Ctx]
    (fastUpdate : Fast → Ctx → Obs → Fast)
    (ctxWrite : Ctx → Obs → Ctx)
    (readout : Ctx → Probe → ℝ)
    (stP stQ : TwoRegisterState Fast Ctx)
    (seq₁ seq₂ : List (Bool × Obs))
    (h1 : ∀ p ∈ seq₁, p.1 = false)
    (h2 : ∀ p ∈ seq₂, p.1 = false)
    (q : Probe) :
    let fullP := runGated fastUpdate ctxWrite stP (seq₁ ++ seq₂)
    let fullQ := runGated fastUpdate ctxWrite stQ (seq₁ ++ seq₂)
    let ablP := runGated fastUpdate ctxWrite (ablateCtx (runGated fastUpdate ctxWrite stP seq₁)) seq₂
    let ablQ := runGated fastUpdate ctxWrite (ablateCtx (runGated fastUpdate ctxWrite stQ seq₁)) seq₂
    |readout fullP.ctx q - readout fullQ.ctx q| = |readout stP.ctx q - readout stQ.ctx q| ∧
    ablP.ctx = 0 ∧
    ablQ.ctx = 0 ∧
    readout ablP.ctx q = readout ablQ.ctx q ∧
    |readout ablP.ctx q - readout ablQ.ctx q| = 0 := by
  have h12 : ∀ p ∈ seq₁ ++ seq₂, p.1 = false := by
    intro p hp
    rcases List.mem_append.mp hp with hp1 | hp2
    · exact h1 p hp1
    · exact h2 p hp2
  have hfullP : (runGated fastUpdate ctxWrite stP (seq₁ ++ seq₂)).ctx = stP.ctx :=
    gated_ctx_invariant_of_gate_false fastUpdate ctxWrite stP (seq₁ ++ seq₂) h12
  have hfullQ : (runGated fastUpdate ctxWrite stQ (seq₁ ++ seq₂)).ctx = stQ.ctx :=
    gated_ctx_invariant_of_gate_false fastUpdate ctxWrite stQ (seq₁ ++ seq₂) h12
  have hablP : (runGated fastUpdate ctxWrite
      (ablateCtx (runGated fastUpdate ctxWrite stP seq₁)) seq₂).ctx = 0 := by
    rw [gated_ctx_invariant_of_gate_false fastUpdate ctxWrite _ seq₂ h2]
    rfl
  have hablQ : (runGated fastUpdate ctxWrite
      (ablateCtx (runGated fastUpdate ctxWrite stQ seq₁)) seq₂).ctx = 0 := by
    rw [gated_ctx_invariant_of_gate_false fastUpdate ctxWrite _ seq₂ h2]
    rfl
  dsimp only
  rw [hfullP, hfullQ, hablP, hablQ]
  exact ⟨rfl, rfl, rfl, rfl, by simp⟩

/-! ## Part 3: Multi-Hop Forward Eligibility & General Linear Adjoint Equivalence (`TEMPORAL-3`) -/

/-- Local forward decaying eligibility trace over ANY real vector space `V` (state size `O(1)` in
hop depth `L`, zero trajectory tape): `e_0 = 0`, `e_{t+1} = γ • e_t + g_t`. -/
def forwardElig {V : Type*} [AddCommGroup V] [Module ℝ V]
    (γ : ℝ) (g : ℕ → V) : ℕ → V
  | 0 => 0
  | t + 1 => γ • forwardElig γ g t + g t

/-- **EXACT CLOSED FORM OF THE FORWARD ELIGIBILITY TRACE:**
after `L` hops, `forwardElig γ g L = ∑_{t=0}^{L-1} γ^{L-1-t} • g_t`. -/
theorem forwardElig_eq_discounted_sum {V : Type*} [AddCommGroup V] [Module ℝ V]
    (γ : ℝ) (g : ℕ → V) (L : ℕ) :
    forwardElig γ g L = ∑ t ∈ Finset.range L, γ ^ (L - 1 - t) • g t := by
  induction L with
  | zero => simp [forwardElig]
  | succ L ih =>
    rw [forwardElig, ih, Finset.sum_range_succ, Finset.smul_sum]
    have hsum : ∑ t ∈ Finset.range L, γ • (γ ^ (L - 1 - t) • g t) =
        ∑ t ∈ Finset.range L, γ ^ (L - t) • g t := by
      refine Finset.sum_congr rfl fun t ht => ?_
      have htL : t < L := Finset.mem_range.mp ht
      have hexp : L - t = (L - 1 - t) + 1 := by omega
      rw [smul_smul, hexp, pow_succ']
    simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_smul]
    rw [hsum]

/-- **MULTI-HOP FORWARD ELIGIBILITY EQUIVALENCE (SCALAR-`γ` DISCOUNT; EXACT REVERSE CREDIT FOR
`γ • I` HOP JACOBIANS):**
multiplying the terminal delayed scalar outcome `r_L : ℝ` by the forward eligibility trace
`forwardElig γ g L` equals the exact discounted sum
`∑_{t=0}^{L-1} γ^{L-1-t} • (r_L • g_t)`. (For arbitrary time-varying hop linear operators `A_t`,
see `forwardLinTrace_eq_reverse_adjoint_sum` below.) -/
theorem forwardElig_terminal_credit_eq_reverse_sum {V : Type*} [AddCommGroup V] [Module ℝ V]
    (γ rL : ℝ) (g : ℕ → V) (L : ℕ) :
    rL • forwardElig γ g L =
      ∑ t ∈ Finset.range L, γ ^ (L - 1 - t) • (rL • g t) := by
  rw [forwardElig_eq_discounted_sum, Finset.smul_sum]
  refine Finset.sum_congr rfl fun t _ => ?_
  rw [smul_smul, smul_smul, mul_comm]

/-- Scalar specialization (`V = ℝ`) of `forwardElig_terminal_credit_eq_reverse_sum`. -/
theorem forwardEligScalar_terminal_credit_eq_reverse_sum
    (γ rL : ℝ) (g : ℕ → ℝ) (L : ℕ) :
    rL * forwardElig γ g L =
      ∑ t ∈ Finset.range L, γ ^ (L - 1 - t) * (rL * g t) := by
  simpa only [smul_eq_mul] using forwardElig_terminal_credit_eq_reverse_sum γ rL g L

/-- Entrywise matrix specialization (`V = Matrix (Fin m) (Fin n) ℝ`) of the scalar-`γ` forward
eligibility identity. -/
theorem forwardElig_matrix_entrywise {m n : ℕ} (γ rL : ℝ)
    (G : ℕ → Matrix (Fin m) (Fin n) ℝ) (L : ℕ) (i : Fin m) (j : Fin n) :
    (rL • forwardElig γ G L) i j =
      ∑ t ∈ Finset.range L, γ ^ (L - 1 - t) * (rL * G t i j) := by
  rw [forwardElig_terminal_credit_eq_reverse_sum, Matrix.sum_apply]
  refine Finset.sum_congr rfl fun t _ => ?_
  simp [Matrix.smul_apply, smul_eq_mul]

/-- General time-varying linear forward trace `e_0 = 0`, `e_{t+1} = A_t (e_t) + g_t` (state size
`O(1)` in hop depth `L`, scaling with `dim V`). -/
def forwardLinTrace {V : Type*} [AddCommGroup V] [Module ℝ V]
    (A : ℕ → (V →ₗ[ℝ] V)) (g : ℕ → V) : ℕ → V
  | 0 => 0
  | t + 1 => A t (forwardLinTrace A g t) + g t

/-- Explicit reverse-time adjoint recursion starting from terminal functional `c : V →ₗ[ℝ] ℝ` at
horizon `L`: stepping backward `m` hops pulls `c` back through `A (L - 1)`, `A (L - 2)`, …,
`A (L - m)`. -/
def revAdjointSteps {V : Type*} [AddCommGroup V] [Module ℝ V]
    (c : V →ₗ[ℝ] ℝ) (A : ℕ → (V →ₗ[ℝ] V)) (L : ℕ) : ℕ → (V →ₗ[ℝ] ℝ)
  | 0 => c
  | m + 1 => (revAdjointSteps c A L m) ∘ₗ A (L - 1 - m)

private lemma revAdjointSteps_succ_horizon {V : Type*} [AddCommGroup V] [Module ℝ V]
    (c : V →ₗ[ℝ] ℝ) (A : ℕ → (V →ₗ[ℝ] V)) (L m : ℕ) :
    revAdjointSteps c A (L + 1) (m + 1) = revAdjointSteps (c ∘ₗ A L) A L m := by
  induction m with
  | zero =>
    simp [revAdjointSteps]
  | succ m ih =>
    rw [revAdjointSteps, ih, revAdjointSteps]
    have hidx : L + 1 - 1 - (m + 1) = L - 1 - m := by omega
    rw [hidx]

/-- **GENERAL TIME-VARYING LINEAR FORWARD-VS-REVERSE ADJOINT EQUIVALENCE (`TEMPORAL-3`):**
for arbitrary time-varying linear hop operators `A : ℕ → (V →ₗ[ℝ] V)`, local hop sensitivities
`g : ℕ → V`, and terminal linear readout `c : V →ₗ[ℝ] ℝ`, evaluating `c` on the forward-accumulated
trace `forwardLinTrace A g L` equals the EXACT reverse-time adjoint recursion sum
`∑_{t=0}^{L-1} (revAdjointSteps c A L (L - 1 - t)) (g t)` — without storing a trajectory tape or
performing reverse traversal! -/
theorem forwardLinTrace_eq_reverse_adjoint_sum {V : Type*} [AddCommGroup V] [Module ℝ V]
    (c : V →ₗ[ℝ] ℝ) (A : ℕ → (V →ₗ[ℝ] V)) (g : ℕ → V) (L : ℕ) :
    c (forwardLinTrace A g L) =
      ∑ t ∈ Finset.range L, (revAdjointSteps c A L (L - 1 - t)) (g t) := by
  induction L generalizing c with
  | zero => simp [forwardLinTrace]
  | succ L ih =>
    rw [forwardLinTrace, map_add, Finset.sum_range_succ]
    have hlast : revAdjointSteps c A (L + 1) (L + 1 - 1 - L) (g L) = c (g L) := by
      simp [revAdjointSteps]
    rw [hlast]
    have hfirst : c (A L (forwardLinTrace A g L)) = (c ∘ₗ A L) (forwardLinTrace A g L) := rfl
    rw [hfirst, ih (c ∘ₗ A L)]
    congr 1
    refine Finset.sum_congr rfl fun t ht => ?_
    have htL : t < L := Finset.mem_range.mp ht
    have hstep : L + 1 - 1 - t = (L - 1 - t) + 1 := by omega
    rw [hstep, revAdjointSteps_succ_horizon]

/-- Exact identification bridging `forwardElig` to the Foundation spine's leaky bond eligibility
recursion `Foundation.Rung0.eligibility κ η f L` (used in `NullBroadcast` and
`DelayedSuccessorEligibility.antisymmetric_scalar_debt`). -/
theorem forwardElig_eq_nullBroadcast_eligibility {n : ℕ} (κ η : ℝ)
    (f : ℕ → Fin n → Fin n → ℝ) (L : ℕ) :
    forwardElig κ (fun t => (-η) • f t) L = Foundation.Rung0.eligibility κ η f L := by
  induction L with
  | zero =>
    funext i j
    rfl
  | succ L ih =>
    funext i j
    change κ * (forwardElig κ (fun t => (-η) • f t) L i j) + ((-η) * f L i j) =
      κ * Foundation.Rung0.eligibility κ η f L i j + (-η) * f L i j
    rw [ih]

/-! ## Part 4: Zero-Mean Alignment Under Shuffled Delayed Outcome (`EP_ShufElig` Control Law) -/

/-- **SYMMETRIC SIGN-FLIP ZERO-MEAN ALIGNMENT:**
under equal-weight symmetric sign-flipped delayed outcomes `+r` and `-r` paired with a fixed trace
`forwardElig γ g L`, the expected multi-hop eligibility update is identically `0`. -/
theorem shuffled_sign_flip_zero_mean {V : Type*} [AddCommGroup V] [Module ℝ V]
    (γ r : ℝ) (g : ℕ → V) (L : ℕ) :
    (1 / 2 : ℝ) • ((r • forwardElig γ g L) + ((-r) • forwardElig γ g L)) = 0 := by
  rw [← add_smul, add_neg_cancel, zero_smul, smul_zero]

/-- **UNIFORM `Bool` SIGN-FLIP ZERO-MEAN ALIGNMENT:**
averaging `(if b then r else -r) • forwardElig γ g L` over `b : Bool` yields identically `0`. -/
theorem shuffled_bool_uniform_zero_mean {V : Type*} [AddCommGroup V] [Module ℝ V]
    (γ r : ℝ) (g : ℕ → V) (L : ℕ) :
    (1 / 2 : ℝ) • ∑ b : Bool, (if b then r else -r) • forwardElig γ g L = 0 := by
  simp

/-- For fixed `i, j : Fin N`, the number of permutations `π : Equiv.Perm (Fin N)` sending `i ↦ j`
is independent of `j` (all fibers are bijective via post-composition with `Equiv.swap j j'`). -/
private lemma perm_fiber_card_eq {N : ℕ} (i j₁ j₂ : Fin N) :
    (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = j₁)).card =
    (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = j₂)).card := by
  refine Finset.card_bij (fun π _ => Equiv.swap j₁ j₂ * π) ?_ ?_ ?_
  · intro π hπ
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hπ ⊢
    simp [Equiv.Perm.coe_mul, hπ]
  · intro π₁ _ π₂ _ hEq
    exact mul_left_cancel hEq
  · intro σ hσ
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hσ
    refine ⟨Equiv.swap j₁ j₂ * σ, ?_, ?_⟩
    · simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      simp [Equiv.Perm.coe_mul, hσ]
    · rw [← mul_assoc, Equiv.swap_mul_self, one_mul]

/-- Summing `r (π i)` over all `π : Equiv.Perm (Fin N)` satisfies
`N * ∑ π, r (π i) = N! * ∑ j, r j`. -/
private lemma sum_perm_apply {N : ℕ} (r : Fin N → ℝ) (i : Fin N) :
    (N : ℝ) * (∑ π : Equiv.Perm (Fin N), r (π i)) =
      (N.factorial : ℝ) * (∑ j : Fin N, r j) := by
  have hfiber : ∀ j : Fin N,
      (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = j)).card =
      (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = i)).card :=
    fun j => perm_fiber_card_eq i j i
  set c : ℕ := (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = i)).card
  have hNc : N * c = N.factorial := by
    have hsum_cards : ∑ j : Fin N,
        (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = j)).card =
        (Finset.univ : Finset (Equiv.Perm (Fin N))).card := by
      rw [← Finset.card_biUnion]
      · congr 1
        ext π
        simp
      · intro j₁ _ j₂ _ hne
        change Disjoint _ _
        rw [Finset.disjoint_left]
        intro π h1 h2
        simp only [Finset.mem_filter, Finset.mem_univ, true_and] at h1 h2
        exact hne (h1.symm.trans h2)
    have hconst : ∑ j : Fin N,
        (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = j)).card = N * c := by
      simp_rw [hfiber]
      simp [c]
    rw [hconst, Finset.card_univ, Fintype.card_perm, Fintype.card_fin] at hsum_cards
    exact hsum_cards
  have hsum_r : ∑ π : Equiv.Perm (Fin N), r (π i) = (c : ℝ) * ∑ j : Fin N, r j := by
    calc ∑ π : Equiv.Perm (Fin N), r (π i)
        = ∑ j : Fin N, ∑ π ∈ Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = j),
            r (π i) := (Finset.sum_fiberwise_of_maps_to (fun _ _ => Finset.mem_univ _) _).symm
      _ = ∑ j : Fin N, ∑ _π ∈ Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = j),
            r j := by
          refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun π hπ => ?_
          rw [(Finset.mem_filter.mp hπ).2]
      _ = ∑ j : Fin N, ((Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π i = j)).card : ℝ) * r j := by
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [Finset.sum_const, nsmul_eq_mul]
      _ = ∑ j : Fin N, (c : ℝ) * r j := by
          refine Finset.sum_congr rfl fun j _ => by rw [hfiber j]
      _ = (c : ℝ) * ∑ j : Fin N, r j := (Finset.mul_sum _ _ _).symm
  rw [hsum_r, ← mul_assoc]
  have hNcR : (N : ℝ) * (c : ℝ) = (N.factorial : ℝ) := by exact_mod_cast hNc
  rw [hNcR]

/-- **EXACT PERMUTATION-SHUFFLED ELIGIBILITY EXPECTATION (`EP_ShufElig`):**
averaging the batch eligibility update `∑ i, r (π i) • e i` uniformly over all `N!` outcome
permutations `π : Equiv.Perm (Fin N)` (`N ≥ 1`) decouples outcomes from traces:
`(1 / N!) • ∑ π, ∑ i, r (π i) • e i = (∑ j, r j) • ((1 / N) • ∑ i, e i)`. -/
theorem shuffled_perm_batch_expectation {V : Type*} [AddCommGroup V] [Module ℝ V]
    {N : ℕ} (hN : 0 < N) (r : Fin N → ℝ) (e : Fin N → V) :
    (1 / (N.factorial : ℝ)) • (∑ π : Equiv.Perm (Fin N), ∑ i : Fin N, r (π i) • e i) =
      (∑ j : Fin N, r j) • ((1 / (N : ℝ)) • ∑ i : Fin N, e i) := by
  have hNR : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hfacR : (N.factorial : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero N)
  rw [Finset.sum_comm]
  have hinner : ∀ i : Fin N,
      (∑ π : Equiv.Perm (Fin N), r (π i) • e i) =
        (((N.factorial : ℝ) / (N : ℝ)) * ∑ j : Fin N, r j) • e i := by
    intro i
    rw [← Finset.sum_smul]
    congr 1
    have h := sum_perm_apply r i
    field_simp [hNR]
    linarith
  simp_rw [hinner]
  rw [← Finset.smul_sum, smul_smul, smul_smul]
  congr 1
  field_simp [hNR, hfacR]

/-- **ZERO-MEAN ALIGNMENT UNDER SHUFFLED DELAYED OUTCOMES (`EP_ShufElig` CONTROL LAW):**
whenever a batch of delayed outcomes `r : Fin N → ℝ` (`N ≥ 1`) is zero-mean (`∑ j, r j = 0`, e.g.
balanced `+r` and `-r` or centered outcomes), the uniform permutation-shuffled eligibility update
across any multi-hop forward traces `e i = forwardElig γ (g i) L` is IDENTICALLY `0`. -/
theorem shuffled_perm_zero_mean_of_sum_zero {V : Type*} [AddCommGroup V] [Module ℝ V]
    {N : ℕ} (hN : 0 < N) (r : Fin N → ℝ) (hzero : ∑ j : Fin N, r j = 0)
    (γ : ℝ) (g : Fin N → ℕ → V) (L : ℕ) :
    (1 / (N.factorial : ℝ)) •
      (∑ π : Equiv.Perm (Fin N), ∑ i : Fin N, r (π i) • forwardElig γ (g i) L) = 0 := by
  rw [shuffled_perm_batch_expectation hN r (fun i => forwardElig γ (g i) L), hzero, zero_smul]

/-! ## Registered Rung-0 nodes -/

def node_passiveCarry_two_traj_sep_bound : NodeMeta :=
  { decl := ``passiveCarry_two_traj_sep_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "PASSIVE-CARRY TWO-TRAJECTORY SEPARATION IDENTITY: for s_{k+1} = ρ s_k + d_k (0 ≤ ρ) under identical distractors, |s_k - s'_k| = ρ^k |s_0 - s'_0| (geometrically contracting when ρ < 1)",
    paper := "WorkingContextDelayedCredit.lean; THOUGHT-2; d410" }

def node_passiveCarry_distractor_bound : NodeMeta :=
  { decl := ``passiveCarry_distractor_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "PASSIVE-CARRY DISTRACTOR ACCUMULATION BOUND: for 0 ≤ ρ < 1 and bounded distractors |d_j| ≤ δ (j < k), the accumulated perturbation is bounded in magnitude by δ (1 - ρ^k)/(1 - ρ)",
    paper := "WorkingContextDelayedCredit.lean; THOUGHT-2; d410" }

def node_passiveCarry_finite_horizon : NodeMeta :=
  { decl := ``passiveCarry_finite_horizon, rung := 0, kind := .proven, root := .mathematics,
    title := "FINITE PASSIVE-CARRY HORIZON: for 0 ≤ ρ < 1, s'_0 < s_0, δ > 0, and each ε > 0, there exists K such that for all k ≥ K: under identical distractors |s_k - s'_k| < ε, the bound δ(1 - ρ^k)/(1 - ρ) exceeds ρ^k(s_0 - s'_0), and the adversarial bounded pair d ≡ -δ, d' ≡ +δ strictly inverts the two trajectories",
    paper := "WorkingContextDelayedCredit.lean; THOUGHT-2; d410" }

def node_gated_ctx_invariant_of_gate_false : NodeMeta :=
  { decl := ``gated_ctx_invariant_of_gate_false, rung := 0, kind := .proven, root := .mathematics,
    title := "WRITE-GATED COMMIT-SLOT STRICT INVARIANCE: in a two-register state (fast, ctx), closing the context write gate (gate = false) keeps ctx strictly invariant across arbitrary distractor sequences of any length k",
    paper := "WorkingContextDelayedCredit.lean; THOUGHT-2; d410" }

def node_gated_readout_delay_invariant : NodeMeta :=
  { decl := ``gated_readout_delay_invariant, rung := 0, kind := .proven, root := .mathematics,
    title := "DELAY-INVARIANT CTX-ONLY READOUT: reading out (ctx, probe) after any closed-gate delay sequence equals the delay-0 readout identically",
    paper := "WorkingContextDelayedCredit.lean; THOUGHT-2; d410" }

def node_mid_delay_causal_ablation_collapse : NodeMeta :=
  { decl := ``mid_delay_causal_ablation_collapse, rung := 0, kind := .proven, root := .mathematics,
    title := "MID-DELAY CAUSAL ABLATION COLLAPSE (THOUGHT-2, CTX-ONLY READOUT): resetting ctx := 0 mid-delay collapses distinct branches P and Q to identical ctx-only outputs (zero mutual discrimination), whereas unablated closed-gate delay preserves the exact readout margin",
    paper := "WorkingContextDelayedCredit.lean; THOUGHT-2; d410" }

def node_forwardElig_terminal_credit_eq_reverse_sum : NodeMeta :=
  { decl := ``forwardElig_terminal_credit_eq_reverse_sum, rung := 0, kind := .proven, root := .mathematics,
    title := "SCALAR-γ FORWARD ELIGIBILITY EQUIVALENCE (EXACT CREDIT FOR γ·I HOP JACOBIANS): multiplying terminal delayed outcome r_L by the forward trace e_{t+1} = γ • e_t + g_t equals the exact discounted sum ∑_{t=0}^{L-1} γ^{L-1-t} • (r_L • g_t)",
    paper := "WorkingContextDelayedCredit.lean; TEMPORAL-3; d411" }

def node_forwardLinTrace_eq_reverse_adjoint_sum : NodeMeta :=
  { decl := ``forwardLinTrace_eq_reverse_adjoint_sum, rung := 0, kind := .proven, root := .mathematics,
    title := "GENERAL LINEAR FORWARD-VS-REVERSE ADJOINT EQUIVALENCE (TEMPORAL-3): for arbitrary time-varying hop operators A_t : V →ₗ[ℝ] V and terminal readout c : V →ₗ[ℝ] ℝ, c(forwardLinTrace A g L) equals the explicit reverse-time adjoint recursion ∑_{t=0}^{L-1} (revAdjointSteps c A L (L - 1 - t)) (g t)",
    paper := "WorkingContextDelayedCredit.lean; TEMPORAL-3; d411" }

def node_forwardElig_eq_nullBroadcast_eligibility : NodeMeta :=
  { decl := ``forwardElig_eq_nullBroadcast_eligibility, rung := 0, kind := .proven, root := .mathematics,
    title := "BRIDGE TO FOUNDATION SPINE ELIGIBILITY: the spine's leaky bond eligibility recursion Foundation.Rung0.eligibility κ η f L (NullBroadcast / DelayedSuccessorEligibility) equals forwardElig κ (fun t => (-η) • f t) L identically",
    paper := "WorkingContextDelayedCredit.lean; NullBroadcast; TEMPORAL-3; d411" }

def node_shuffled_sign_flip_zero_mean : NodeMeta :=
  { decl := ``shuffled_sign_flip_zero_mean, rung := 0, kind := .proven, root := .mathematics,
    title := "SYMMETRIC SIGN-FLIP ZERO-MEAN ELIGIBILITY ALIGNMENT: symmetric +r and -r delayed outcomes paired with a fixed forward trace produce identically zero expected multi-hop update",
    paper := "WorkingContextDelayedCredit.lean; TEMPORAL-3; EP_ShufElig; d411" }

def node_shuffled_perm_zero_mean_of_sum_zero : NodeMeta :=
  { decl := ``shuffled_perm_zero_mean_of_sum_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "SHUFFLED-OUTCOME ZERO-MEAN ALIGNMENT (EP_ShufElig): averaging ∑_i r(π i) • e_i uniformly over all N! permutations π ∈ S_N vanishes identically for any zero-mean delayed outcome batch",
    paper := "WorkingContextDelayedCredit.lean; TEMPORAL-3; EP_ShufElig; d411" }

end Foundation.Rung0.WorkingContextDelayedCredit
