/-
Rung 0 (substrate) — THE EVIDENCE GATE AS THE NURSERY ORGANISM RUNS IT (learners_v011_dev → v013_dev).

`EvidenceGatedRevision` proves the ideal reset-CUSUM: constant increment `inc = log(1/ε)` with the failure rate ε
KNOWN, a success resets, opening at `h = log(1/α)`. `EvidenceGatedScaling` adds a leak with a CONSTANT factor λ. The
organism departs from both in four places (Lean↔sim audit, 2026-10-14). This file proves what survives each departure.
It is self-contained (Mathlib only) and restates the run counter.

WHAT IS PROVEN (kernel-checked; Mathlib only):
1. VARIABLE LEAK. Between routed presentations the organism decays its statistic by λ_i = exp(-Δt_i/τ), with the
   REAL interval Δt_i, so λ varies.
   * `vstat_le_run`: for any leak factors in [0,1], the statistic never exceeds `inc ·` (trailing failure run).
   * `vopens_needs_run`: the gate opens only after at least `k = ⌈h/inc⌉₊` consecutive remembered-action failures.
     The ideal gate's per-window safety bound (ε^k ≤ α) therefore applies verbatim.
   * `vstat_fail_run_ge`, `veventually_opens`: if every leak factor is ≥ λ₀ < 1 and h < inc/(1-λ₀), a long enough
     run of failures opens it (liveness).
   * `tau_design_rule`: with λ_i = exp(-Δt_i/τ), Δt_i ≤ D, inc ≥ log 2 and h = log(1/α) > log 2, liveness holds as
     soon as τ > D · C_τ with C_τ = 1/(-log(1 - log 2 / log(1/α))). D is the LONGEST interval in the run; the
     organism uses the mean interval (see SCOPE).
2. ESTIMATED FAILURE RATE.
   * `safety_under_overestimate`: if the rate used is an OVERestimate (ε ≤ ε̂ < 1), k from ε̂ keeps ε^k ≤ α.
   * `floor_forces_kmin`: the organism floors ε̂ at α^{1/K}; then k ≥ K. No fewer than K_MIN failures can open a
     memory.
3. OTHER-ACTION EVIDENCE (V010z4). In a world with one rewarded action per stimulus, a reward for b ≠ a means the
   remembered action a would have failed (`other_reward_implies_fail`). For a STABLE memory (rule = a) such an
   observation is impossible (`stable_no_other_reward`), so the added evidence rule cannot cause a false opening of
   a stable memory.

SCOPE (do not round up):
- Safety is per window and assumes the memory's own presentations fail independently at rate ε ≤ ε̂. The organism's
  Laplace estimate (fails+1)/(trials+streak+2) is not proven to overestimate ε. A confidence-bound estimate would be
  needed for that.
- Presentations of a DIFFERENT stimulus routed to the memory (misroutes) are outside this model (D63/D74).
- The organism sets τ from the MEAN interval of the memory (C_τ · iv). `tau_design_rule` needs the MAXIMUM interval
  in the failure run. Liveness is guaranteed only when no interval in the run exceeds iv.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.OrganismEvidenceGate

/-! ## 1. The variable-leak gate -/

/-- One routed observation `(λ, fail)`: a failure decays the statistic by λ then adds `inc`; a success resets. -/
def vstep (inc : ℝ) (S : ℝ) (o : ℝ × Bool) : ℝ := if o.2 then o.1 * S + inc else 0

/-- The organism's gate statistic after a sequence of routed observations (oldest first). -/
def vstat (inc : ℝ) (xs : List (ℝ × Bool)) : ℝ := xs.foldl (vstep inc) 0

/-- One step of the trailing-failure run counter. -/
def runStep (n : ℕ) (fail : Bool) : ℕ := if fail then n + 1 else 0

/-- Length of the trailing run of failures. -/
def run (bs : List Bool) : ℕ := bs.foldl runStep 0

theorem foldl_vstep_le (inc : ℝ) (hinc : 0 ≤ inc) :
    ∀ (xs : List (ℝ × Bool)) (S : ℝ) (n : ℕ), (∀ o ∈ xs, 0 ≤ o.1 ∧ o.1 ≤ 1) → 0 ≤ S → S ≤ inc * n →
      0 ≤ xs.foldl (vstep inc) S ∧ xs.foldl (vstep inc) S ≤ inc * (((xs.map Prod.snd).foldl runStep n : ℕ) : ℝ)
  | [], S, n, _, hS0, hSn => by simpa using And.intro hS0 hSn
  | o :: xs, S, n, hlam, hS0, hSn => by
      have hlo := hlam o (by simp)
      have hlxs : ∀ o' ∈ xs, 0 ≤ o'.1 ∧ o'.1 ≤ 1 := fun o' h => hlam o' (by simp [h])
      rcases o with ⟨l, b⟩
      cases b
      · have h := foldl_vstep_le inc hinc xs 0 0 hlxs le_rfl (by simp)
        simpa [List.foldl_cons, vstep, runStep] using h
      · have hS' : 0 ≤ l * S + inc := add_nonneg (mul_nonneg hlo.1 hS0) hinc
        have hS'n : l * S + inc ≤ inc * ((n + 1 : ℕ) : ℝ) := by
          have : l * S ≤ S := mul_le_of_le_one_left hS0 hlo.2
          push_cast; nlinarith
        have h := foldl_vstep_le inc hinc xs (l * S + inc) (n + 1) hlxs hS' hS'n
        simpa [List.foldl_cons, vstep, runStep] using h

/-- For any leak factors in [0,1] the organism's statistic is at most `inc ·` the trailing failure run. -/
theorem vstat_le_run (inc : ℝ) (hinc : 0 ≤ inc) (xs : List (ℝ × Bool)) (hlam : ∀ o ∈ xs, 0 ≤ o.1 ∧ o.1 ≤ 1) :
    vstat inc xs ≤ inc * (run (xs.map Prod.snd) : ℝ) := by
  have h := (foldl_vstep_le inc hinc xs 0 0 hlam le_rfl (by simp)).2
  simpa [vstat, run] using h

/-- SAFETY INHERITED: the organism's gate opens only after at least `⌈h/inc⌉₊` consecutive remembered-action
failures, the same run the ideal gate needs. -/
theorem vopens_needs_run (inc h : ℝ) (hinc : 0 < inc) (xs : List (ℝ × Bool))
    (hlam : ∀ o ∈ xs, 0 ≤ o.1 ∧ o.1 ≤ 1) (hopen : h ≤ vstat inc xs) :
    ⌈h / inc⌉₊ ≤ run (xs.map Prod.snd) := by
  have h1 := vstat_le_run inc hinc.le xs hlam
  rw [Nat.ceil_le, div_le_iff₀ hinc]
  linarith [mul_comm inc (run (xs.map Prod.snd) : ℝ)]

/-- A run of failures with leak factors ≥ λ₀ ≥ 0, started at `A ≥ 0`, ends at least at
`λ₀^r · A + inc · Σ_{i<r} λ₀^i`. -/
theorem fold_fail_ge (inc l0 : ℝ) (hinc : 0 ≤ inc) (hl0 : 0 ≤ l0) :
    ∀ (ms : List ℝ) (A : ℝ), (∀ m ∈ ms, l0 ≤ m) → 0 ≤ A →
      l0 ^ ms.length * A + inc * ∑ i ∈ Finset.range ms.length, l0 ^ i
        ≤ (ms.map (fun m => (m, true))).foldl (vstep inc) A
  | [], A, _, _ => by simp
  | m :: ms, A, hm, hA => by
      have hmm : l0 ≤ m := hm m (by simp)
      have hms : ∀ m' ∈ ms, l0 ≤ m' := fun m' h => hm m' (by simp [h])
      have hA' : 0 ≤ m * A + inc := add_nonneg (mul_nonneg (hl0.trans hmm) hA) hinc
      have ih := fold_fail_ge inc l0 hinc hl0 ms (m * A + inc) hms hA'
      simp only [List.map_cons, List.foldl_cons, vstep, if_true, List.length_cons]
      have hp : 0 ≤ l0 ^ ms.length := pow_nonneg hl0 _
      have e : l0 ^ (ms.length + 1) * A + inc * ∑ i ∈ Finset.range (ms.length + 1), l0 ^ i
          = l0 ^ ms.length * (l0 * A) + inc * l0 ^ ms.length + inc * ∑ i ∈ Finset.range ms.length, l0 ^ i := by
        rw [Finset.sum_range_succ, pow_succ]; ring
      have h1 : l0 ^ ms.length * (l0 * A) ≤ l0 ^ ms.length * (m * A) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hmm hA) hp
      have e2 : l0 ^ ms.length * (m * A + inc) = l0 ^ ms.length * (m * A) + inc * l0 ^ ms.length := by ring
      rw [e]; linarith

/-- After `r` consecutive failures, each with leak factor ≥ λ₀ ≥ 0, from a nonnegative start, the statistic is at
least `inc · Σ_{i<r} λ₀^i`. -/
theorem vstat_fail_run_ge (inc l0 : ℝ) (hinc : 0 ≤ inc) (hl0 : 0 ≤ l0) (ls : List ℝ) (S : ℝ)
    (hl : ∀ l ∈ ls, l0 ≤ l) (hS : 0 ≤ S) :
    inc * ∑ i ∈ Finset.range ls.length, l0 ^ i ≤ (ls.map (fun l => (l, true))).foldl (vstep inc) S := by
  have h := fold_fail_ge inc l0 hinc hl0 ls S hl hS
  have hpS : 0 ≤ l0 ^ ls.length * S := mul_nonneg (pow_nonneg hl0 _) hS
  linarith

/-- LIVENESS under a variable leak: if every leak factor in a run of failures is at least λ₀ ∈ [0,1) and
`h < inc/(1-λ₀)`, some run length opens the gate. -/
theorem veventually_opens (inc h l0 : ℝ) (hinc : 0 < inc) (hl0 : 0 ≤ l0) (hl1 : l0 < 1)
    (hh : h < inc / (1 - l0)) :
    ∃ r : ℕ, ∀ ls : List ℝ, ls.length = r → (∀ l ∈ ls, l0 ≤ l) →
      h ≤ (ls.map (fun l => (l, true))).foldl (vstep inc) 0 := by
  have h1l : 0 < 1 - l0 := by linarith
  have hgap : 0 < 1 - h * (1 - l0) / inc := by
    rw [lt_div_iff₀ h1l] at hh
    rw [sub_pos, div_lt_one hinc]; linarith
  obtain ⟨r, hr⟩ := exists_pow_lt_of_lt_one hgap hl1
  refine ⟨r, fun ls hlen hl => ?_⟩
  have hge := vstat_fail_run_ge inc l0 hinc.le hl0 ls 0 hl le_rfl
  rw [hlen] at hge
  have hgs : ∑ i ∈ Finset.range r, l0 ^ i = (1 - l0 ^ r) / (1 - l0) := by
    rw [geom_sum_eq hl1.ne, div_eq_div_iff (by linarith) h1l.ne'] ; ring
  rw [hgs] at hge
  have : h ≤ inc * ((1 - l0 ^ r) / (1 - l0)) := by
    rw [mul_div_assoc', le_div_iff₀ h1l]
    have := hr
    have e : h * (1 - l0) = inc * (h * (1 - l0) / inc) := by field_simp
    nlinarith
  linarith

/-- THE τ DESIGN RULE. Leak factors λ_i = exp(-Δt_i/τ) with every interval Δt_i ≤ D give λ_i ≥ exp(-D/τ). With
increment `inc ≥ log 2` and threshold `h = log(1/α) > log 2`, liveness holds as soon as `τ > D · C_τ`,
`C_τ = 1/(-log(1 - log 2 / h))`. -/
theorem tau_design_rule {D τ h inc : ℝ} (hD : 0 < D) (hτ : 0 < τ) (hinc : Real.log 2 ≤ inc)
    (hh : Real.log 2 < h) (hrule : D * (1 / (-Real.log (1 - Real.log 2 / h))) < τ) :
    h < inc / (1 - Real.exp (-D / τ)) := by
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hh0 : 0 < h := hl2.trans hh
  have hq : Real.log 2 / h < 1 := by rw [div_lt_one hh0]; exact hh
  have hq0 : 0 < Real.log 2 / h := div_pos hl2 hh0
  have h1q : 0 < 1 - Real.log 2 / h := by linarith
  have hL : Real.log (1 - Real.log 2 / h) < 0 := Real.log_neg h1q (by linarith)
  have hc : 0 < -Real.log (1 - Real.log 2 / h) := by linarith
  -- τ > D / c  ⇔  D/τ < c  ⇔  exp(-D/τ) > exp(-c) = 1 - log2/h
  have hDt : D / τ < -Real.log (1 - Real.log 2 / h) := by
    rw [one_div, ← div_eq_mul_inv] at hrule
    rw [div_lt_iff₀ hτ]; rw [div_lt_iff₀ hc] at hrule; linarith
  have hexp : 1 - Real.log 2 / h < Real.exp (-D / τ) := by
    have := Real.exp_lt_exp.mpr (show -(-Real.log (1 - Real.log 2 / h)) < -D / τ by rw [neg_div]; linarith)
    rwa [neg_neg, Real.exp_log h1q] at this
  have hden : 0 < 1 - Real.exp (-D / τ) := by
    have hneg : -D / τ < 0 := div_neg_of_neg_of_pos (by linarith) hτ
    have : Real.exp (-D / τ) < 1 := by
      have := Real.exp_lt_exp.mpr hneg; rwa [Real.exp_zero] at this
    linarith
  have hsmall : 1 - Real.exp (-D / τ) < Real.log 2 / h := by linarith
  rw [lt_div_iff₀ hden]
  calc h * (1 - Real.exp (-D / τ)) < h * (Real.log 2 / h) := mul_lt_mul_of_pos_left hsmall hh0
    _ = Real.log 2 := by field_simp
    _ ≤ inc := hinc

/-! ## 2. The estimated failure rate -/

theorem pow_le_alpha {ε α : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) (hα : 0 < α) (k : ℕ)
    (hk : Real.log (1 / α) / Real.log (1 / ε) ≤ k) : ε ^ k ≤ α := by
  have hlogε : Real.log ε < 0 := Real.log_neg hε0 hε1
  have hL : 0 < Real.log (1 / ε) := by rw [one_div, Real.log_inv]; linarith
  have h1 : Real.log (1 / α) ≤ k * Real.log (1 / ε) := by rwa [div_le_iff₀ hL] at hk
  rw [one_div, Real.log_inv, one_div, Real.log_inv] at h1
  have h2 : Real.log (ε ^ k) ≤ Real.log α := by rw [Real.log_pow]; linarith
  exact (Real.log_le_log_iff (pow_pos hε0 k) hα).mp h2

/-- SAFETY UNDER AN OVERESTIMATE: if the organism's rate is an overestimate of the memory's true failure rate,
`k` computed from it keeps the true window-opening probability `ε^k` at most α. -/
theorem safety_under_overestimate {ε εh α : ℝ} (hε0 : 0 < ε) (hεε : ε ≤ εh) (hεh1 : εh < 1) (hα : 0 < α) (k : ℕ)
    (hk : Real.log (1 / α) / Real.log (1 / εh) ≤ k) : ε ^ k ≤ α :=
  (pow_le_pow_left₀ hε0.le hεε k).trans (pow_le_alpha (hε0.trans_le hεε) hεh1 hα k hk)

/-- THE FLOOR FORCES K_MIN: with ε̂ ≥ α^{1/K} (the organism's `max(eps, ALPHA ** (1/K_MIN))`), the required run
`log(1/α)/log(1/ε̂)` is at least K. -/
theorem floor_forces_kmin {α εh : ℝ} (K : ℕ) (hK : 0 < K) (hα0 : 0 < α)
    (hfloor : α ^ (1 / (K : ℝ)) ≤ εh) (hεh1 : εh < 1) :
    (K : ℝ) ≤ Real.log (1 / α) / Real.log (1 / εh) := by
  have hKr : (0 : ℝ) < K := by exact_mod_cast hK
  have hεh0 : 0 < εh := (Real.rpow_pos_of_pos hα0 _).trans_le hfloor
  have hLe : 0 < Real.log (1 / εh) := by
    rw [one_div, Real.log_inv]; linarith [Real.log_neg hεh0 hεh1]
  rw [le_div_iff₀ hLe]
  have h1 : Real.log (α ^ (1 / (K : ℝ))) ≤ Real.log εh := Real.log_le_log (Real.rpow_pos_of_pos hα0 _) hfloor
  rw [Real.log_rpow hα0] at h1
  rw [one_div, Real.log_inv, one_div, Real.log_inv]
  have : (1 / (K : ℝ)) * Real.log α * K = Real.log α := by field_simp
  nlinarith

/-! ## 3. Other-action evidence -/

/-- In a world with one rewarded action `r` per stimulus, a reward for `b ≠ a` means the remembered action `a`
would have failed. -/
theorem other_reward_implies_fail {A : Type*} {a b r : A} (hba : b ≠ a) (hrew : b = r) : a ≠ r := by
  intro h; exact hba (hrew.trans h.symm)

/-- A STABLE memory (its rule is still `a`) can never see a reward for another action: the added evidence rule
cannot cause a false opening of a stable memory. -/
theorem stable_no_other_reward {A : Type*} {a b r : A} (hstable : r = a) (hba : b ≠ a) : ¬ (b = r) := by
  intro h; exact hba (h.trans hstable)


/-! ## Registered nodes (rooting program 2026-10-14) -/

open Foundation.Meta in
section RegisteredNodes

def node_vopens_needs_run : Foundation.Meta.NodeMeta :=
  { decl := ``vopens_needs_run, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: leak factors in [0,1] (λ_i = exp(−Δt_i/τ))"],
    title := "The organism's VARIABLE-leak gate opens only after ⌈h/inc⌉ consecutive failures: the ideal per-window safety applies verbatim",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_veventually_opens : Foundation.Meta.NodeMeta :=
  { decl := ``veventually_opens, rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "Variable-leak liveness: every leak factor ≥ λ₀ < 1 and h < inc/(1−λ₀) ⇒ a long enough failure run opens the gate",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_tau_design_rule : Foundation.Meta.NodeMeta :=
  { decl := ``tau_design_rule, rung := 0, kind := .proven, root := .controller,
    imports := ["SCOPE: needs the MAXIMUM interval D in the run; the organism uses the MEAN interval (C_τ · iv)"],
    title := "τ design rule: τ > D·C_τ, C_τ = 1/(−log(1 − log2/log(1/α))), gives liveness for inc ≥ log 2",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_safety_under_overestimate : Foundation.Meta.NodeMeta :=
  { decl := ``safety_under_overestimate, rung := 0, kind := .proven, root := .controller,
    imports := ["ASSUMPTION: the organism's ε̂ OVERestimates the true failure rate (not proven for its Laplace estimate)"],
    title := "Safety under an overestimate: ε ≤ ε̂ ⇒ ε^k ≤ α with k computed from ε̂",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_floor_forces_kmin : Foundation.Meta.NodeMeta :=
  { decl := ``floor_forces_kmin, rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "The floor ε̂ ≥ α^{1/K} forces at least K failures before any reopen (no single observation)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_stable_no_other_reward : Foundation.Meta.NodeMeta :=
  { decl := ``stable_no_other_reward, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: one rewarded action per stimulus"],
    title := "A stable memory never sees a reward for another action: the other-action evidence rule cannot cause a false opening",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

end RegisteredNodes

end Foundation.Rung0.OrganismEvidenceGate
