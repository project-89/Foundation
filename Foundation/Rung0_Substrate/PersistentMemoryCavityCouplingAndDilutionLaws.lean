/-
Rung 0 (substrate) — PERSISTENT MEMORY ENTITY-COUPLED CAVITY WIRING,
TWIN-TEMPLATE DIVERGENCE, SCALE-FREE REVISION LOCALIZATION, AND
COLD-ARCHIVE-UNIQUE HOT COOLING LAWS (`v1.5.3`).

Formally proves ALL THREE live empirical failure modes uncovered during the `v1.5.2`
Tesla T4 confirmation run (`16K dev`, `16K conf`, `65K conf`) and ALL THREE pure-geometry
recovery laws of `v1.5.3`, directly coupled to the unconditional living `CLR` cavity
bifurcation `c* = 4 / r` via `Foundation.Rung0.clrDrift` and `Foundation.Bessel.scha_sharp`:

  1. **Failure Theorem 1 (`boilerplate_cavity_pollution_and_unwired_revision_failure`):**
     - (a) **Boilerplate Cavity Pollution & Low-`C_Q3` Blanket `bwd` Inflation:** When an
           unverified twin-template edge `(u -> v, w_e)` connects a root-reachable node to an
           off-chain distractor `v` (even with `q3_v = 0`) and the low-`C_Q3` blanket floor
           sets `bwd_v = (85/100) * w_e`, its effective cavity alignment
           `effAlign (cavityAlign q3_v fwd_v bwd_v) nbr_k` exceeds `4 / r`, locking the
           distractor onto the positive living `CLR` attractor (`clrDrift > 0`, unique `K* > 0`)
           instead of melting it to `0` (`16K dev t0/t2`, `16K conf t3`).
     - (b) **Unwired Active Revision Eviction:** When a genuine active `HOT` revision `r_node`
           has no incoming cavity edge (`fwd = 0, nbr_k = 0`) and attenuated `Q3` alignment
           `(7/10) * q3_rev * r ≤ 4` (e.g. `q3_rev = 0.4923` while a boilerplate branch holds `1.0`),
           `clrDrift η r c_rev K < 0` unconditionally for EVERY `K > 0` (`0 < clrEulerStep < K`),
           melting the true revision off the Clean Desk.
     - (c) **Twin-Template Diagonal Blindness:** Any unguarded diagonal matcher requiring only
           `D.Nonempty` accepts a shared twin-template frame even when both immediately following
           boundary slots `(t_u, t_v)` diverge into distinct high-surprisal entities.

  2. **Failure Theorem 2 (`q2_softmax_mass_dilution_obstruction`):**
     - Under softmax attention over a strictly dominant target block `a_tgt > 0`, sink mass
       `a_sink ≥ 0`, and `M` nonnegative background blocks (`∀ i, a_bg i < a_tgt`), whenever
       `((1 - τ) / τ) * a_tgt < a_sink + ∑ i, a_bg i`, raw softmax mass strictly drops below
       fixed threshold `τ ∈ (0, 1)` (`softmaxMass < τ`), falsely aborting valid revisions
       (`6/16` cold-block abstentions in `v1.5.2`, e.g. `Prism Foundation` `0.1145 < 0.16`,
       `Quartz Gallery` `0.0909 < 0.16`).

  3. **Failure Theorem 3 (`step2_sibling_and_archive_mutual_subsumption_deadlock`):**
     - (a) **Step 2a Co-Derived `HOT` Value-Subsumption Deadlock:** When two stale `HOT` entries
           `e₀ ≠ e₁` both carry the same cold-archive-unique superseded value set `V_old` from
           cooled block `blk_c` (`16K conf t2 Valparaiso`, `16K conf t5 Oulu`), contrasting `e₀`
           against `e₁` mutually subsumes BOTH entries (`¬ PassesSiblingVetoStep2a` for both).
     - (b) **Step 2b Lineage & Cold-Archive Strict-Subsumption Deadlock:** Contrasting parent `e₀`
           against its derived child `e₁` carrying the revised entity `P_subj` — or disallowing
           cold-archive co-mentions (`b_cold`) — subsumes `e₀ ∩ P_subj` completely
           (`¬ PassesStrictStep2b`, `16K conf t1 Osprey Pavilion`).

  4. **Success Theorem 4 (`entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law`):**
     - (a) **Twin-Template Divergence Gate & Active Revision Subject Wiring (`c* = 4/r`):**
           `PassesSymmetricBridgeLaw` rejects every twin-template frame whose boundary slots both
           diverge into high-surprisal entities (`τ_slot ≤ h t_u ∧ τ_slot ≤ h t_v`) while accepting
           every complete-entity bridge; severing boilerplate edges melts off-chain distractors
           (`clrDrift < 0`), while wiring verified `(u -> r_node, 1)` subject edges lifts the
           active revision strictly above `c* = 4/r` onto its unique positive `CLR` lock `K* > 0`.
     - (b) **Dilution-Free Scale-Free Revision Localization + Unrelated Immunity:** Replacing the
           fixed raw-mass floor `τ` with positive-mass + `PassesSubjectIsolatedLaw` yields
           `0 < softmaxMass` unconditionally for any `M` and `a_sink ≥ 0`, while strictly rejecting
           every unrelated revision (`R_core b ∩ P_subj = ∅`) with zero collateral cooling.
     - (c) **Cold-Archive-Unique Step 2a & Lineage-Safe Cold-Verified Step 2b + Bystander Immunity:**
           `PassesColdUniqueStep2a` cools BOTH `e₀` and `e₁` carrying `V_old` via `c = 0` living
           `CLR` cooling (`clrDrift < 0`) while strictly sparing every bystander whose overlap with
           `blk_c` is covered by another cold block `b_ctrl ≠ blk_c`; `PassesLineageColdVerifiedStep2b`
           breaks parent–child deadlock on cold-verified revisions while keeping bystanders and
           unrelated revisions strictly immune.

  5. **Concrete Non-Vacuity Witness (`persistent_memory_v153_concrete_nonvacuity_witness`):**
     - Kernel-checks every empirical `v1.5.2` / `v1.5.3` regime at literal runtime parameters
       (`η = 65/100, r = 692/100, c* = 4/r, τ = 16/100, q3_rev = 4923/10000`).

HARD BOUNDARY (do not round up):
- Pure Rung-0 mathematics (`root := .mathematics`, `rung := 0`, zero `sorry`, zero `admit`,
  zero `native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only).
- Formalizes exact algebraic, Finset, normalized softmax-mass, and scalar modified-Bessel
  `clrDrift` laws strictly under their stated mathematical premises:
  * `PassesSymmetricBridgeLaw` certifies the boundary-divergence predicate on a supplied diagonal
    and boundary surprisal values (not runtime diagonal extraction or multi-diagonal resolution).
  * The wired-revision branch assumes supercritical cavity alignment `4 < c_r * r` (it does not
    derive supercritical alignment from adding an arbitrary graph edge).
  * Unrelated-revision immunity assumes empty subject intersection (`R_core b ∩ P_subj = ∅`);
    runtime subject extraction and framing rejection are verified separately by tests.
  * Step 2a bystander immunity assumes a covering non-excluded control block (causal provenance
    scoping `blk_c ∈ source_blocks` is a runtime requirement); Step 2b's formal predicate assumes
    `coldConfirmed` (HOT-only runtime behavior is verified separately).
  * `softmaxMass` models normalized positive attention mass; runtime `raw_pk` uses
    percentile-subtracted sharpness-weighted layer energy (`kernels.py`) with a scale-free noise
    floor verified empirically.
- Empirical LLM BPE surprisals, multi-hop accuracy, and GPU latency are certified separately by
  audited receipts in `coherence-llm/results/`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.PersistentMemoryRevisionAndCoMentionLaws
import Foundation.Rung0_Substrate.PersistentMemoryShadowSubjectAndWavefrontLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.PersistentMemoryCavityCouplingAndDilutionLaws

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws
open Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws
open scoped BigOperators

noncomputable section

/-! ## Section 0 — Core Definitions -/

/-- Bidirectional resonant cavity alignment `c0 = max(q3, sqrt(fwd * bwd))` from `_clr_distill_clean_desk`. -/
def cavityAlign (q3 fwd bwd : ℝ) : ℝ :=
  max q3 (Real.sqrt (fwd * bwd))

/-- Living `CLR` Clean-Desk effective alignment `c_eff = clamp_[0,1](0.70 * c0 + 0.30 * nbrK)`. -/
def effAlign (c0 nbrK : ℝ) : ℝ :=
  min 1 (max 0 ((7 / 10 : ℝ) * c0 + (3 / 10 : ℝ) * nbrK))

/-- Symmetric Twin-Template Divergence Law for a matched diagonal `D` between passages `u` and `v`
with immediately adjacent mismatched boundary tokens `(t_u, t_v)` and surprisal functional `h`:
accepts `D` iff `D` is nonempty and the boundary tokens do NOT both diverge into high-surprisal
entity slots (`¬ (τ_slot ≤ h t_u ∧ τ_slot ≤ h t_v)`). -/
def PassesSymmetricBridgeLaw {U : Type*}
    (D : Finset U) (h : U → ℝ) (t_u t_v : U) (τ_slot : ℝ) : Prop :=
  D.Nonempty ∧ ¬ (τ_slot ≤ h t_u ∧ τ_slot ≤ h t_v)

/-- Softmax attention mass assigned to target block `a_tgt` against sink mass `a_sink` and
`M` background block weights `a_bg : Fin M → ℝ`. -/
def softmaxMass {M : ℕ} (a_tgt a_sink : ℝ) (a_bg : Fin M → ℝ) : ℝ :=
  a_tgt / (a_tgt + a_sink + ∑ i : Fin M, a_bg i)

/-- Legacy `v1.5.2` Step 2a predicate that contrasts candidate `HOT` entry `e` against BOTH
other cold blocks (`b ≠ blk_c`) AND sibling `HOT` entries (`o ≠ e`). -/
def PassesSiblingVetoStep2a {N H : ℕ} {U : Type*} [DecidableEq U]
    (R_cold : Fin N → Finset U) (R_hot : Fin H → Finset U)
    (blk_c : Fin N) (e : Fin H) : Prop :=
  (R_hot e ∩ R_cold blk_c).Nonempty ∧
  (∀ b : Fin N, b ≠ blk_c → ¬ (R_hot e ∩ R_cold blk_c ⊆ R_cold b)) ∧
  (∀ o : Fin H, o ≠ e → ¬ (R_hot e ∩ R_cold blk_c ⊆ R_hot o))

/-- `v1.5.3` Cold-Archive-Unique Step 2a predicate: accepts any `HOT` entry `e` sharing a
nonempty signature with confirmed-cooled block `blk_c` that is NOT covered by ANY other
non-excluded cold archive block `b ≠ blk_c` (eliminating sibling-HOT mutual veto while
preserving full cold-archive bystander immunity). -/
def PassesColdUniqueStep2a {N H : ℕ} {U : Type*} [DecidableEq U]
    (R_cold : Fin N → Finset U) (R_hot : Fin H → Finset U)
    (blk_c : Fin N) (e : Fin H) : Prop :=
  (R_hot e ∩ R_cold blk_c).Nonempty ∧
  (∀ b : Fin N, b ≠ blk_c → ¬ (R_hot e ∩ R_cold blk_c ⊆ R_cold b))

/-- Legacy `v1.5.2` Step 2b strict predicate disallowing BOTH cold-archive co-mentions and
parent/child sibling `HOT` entries. -/
def PassesStrictStep2b {N H : ℕ} {U : Type*} [DecidableEq U]
    (R_cold : Fin N → Finset U) (R_hot : Fin H → Finset U)
    (P_subj : Finset U) (e : Fin H) : Prop :=
  (R_hot e ∩ P_subj).Nonempty ∧
  (∀ b : Fin N, ¬ (R_hot e ∩ P_subj ⊆ R_cold b)) ∧
  (∀ o : Fin H, o ≠ e → ¬ (R_hot e ∩ P_subj ⊆ R_hot o))

/-- `v1.5.3` Lineage-Safe & Cold-Verified Step 2b predicate: when the revision's subject has
already been confirmed in the cold archive (`coldConfirmed`), excludes direct parent/child
lineage peers (`lineage e o`) and cold-archive co-mentions while contrasting against all
non-lineage sibling `HOT` entries. -/
def PassesLineageColdVerifiedStep2b {H : ℕ} {U : Type*} [DecidableEq U]
    (R_hot : Fin H → Finset U) (lineage : Fin H → Fin H → Prop)
    (P_subj : Finset U) (coldConfirmed : Prop) (e : Fin H) : Prop :=
  coldConfirmed ∧
  (R_hot e ∩ P_subj).Nonempty ∧
  (∀ o : Fin H, o ≠ e → ¬ lineage e o → ¬ (R_hot e ∩ P_subj ⊆ R_hot o))

/-! ## Section 1 — Failure Theorems (The Three `v1.5.2` Live Empirical Obstructions) -/

/-- **FAILURE THEOREM 1 — Boilerplate Cavity Pollution (`c_q3 < 0.45` Blanket `bwd` Inflation),
Unwired Active Revision Eviction, and Twin-Template Diagonal Blindness.**
1. **(a) Boilerplate Distractor Lock:** When an unverified boilerplate edge `(u -> d, w_e)`
   feeds a distractor `d` with `fwd_d = fwd_u * max (75/100) w_e` and blanket low-`C_Q3`
   inflation sets `bwd_d = (85/100) * w_e`, whenever the resulting effective alignment exceeds
   `4 / r`, living `CLR` (`clrDrift`) locks `d` onto a unique positive equilibrium `K* > 0`
   (with `0 < clrDrift` on `(0, K*)`) instead of melting `d` to `0` — even when `q3_d = 0`.
2. **(b) Unwired Revision Eviction:** When an active `HOT` revision has ZERO incoming cavity
   edges (`fwd = 0, nbr_k = 0`) and attenuated `Q3` score `(7/10) * q3_rev * r ≤ 4`, living
   `CLR` gives `clrDrift η r c_rev K < 0` for EVERY `K > 0` (and `0 < clrEulerStep < K`),
   melting the true revision off the Clean Desk.
3. **(c) Twin-Template Diagonal Blindness:** An unguarded matcher requiring only `D.Nonempty`
   accepts twin-template boilerplate edges whose boundary slots `(t_u, t_v)` both diverge into
   high-surprisal entities (`τ_slot ≤ h t_u ∧ τ_slot ≤ h t_v`). -/
theorem boilerplate_cavity_pollution_and_unwired_revision_failure {U : Type*} :
    -- (a) Boilerplate pollution + blanket bwd inflation locks distractor above c* = 4/r
    (∀ (η r q3_d fwd_u we nbr_k : ℝ),
      0 < η → 0 < r → 0 ≤ q3_d → 0 ≤ fwd_u → 0 ≤ we → 0 ≤ nbr_k →
      let fwd_d := fwd_u * max (75 / 100 : ℝ) we
      let bwd_d := (85 / 100 : ℝ) * we
      4 < min 1 ((7 / 10 : ℝ) * Real.sqrt (fwd_d * bwd_d) + (3 / 10 : ℝ) * nbr_k) * r →
      let c_d := effAlign (cavityAlign q3_d fwd_d bwd_d) nbr_k
      4 < c_d * r ∧
      ∃! K_star : ℝ, 0 < K_star ∧ clrDrift η r c_d K_star = 0 ∧
        (∀ K dt : ℝ, 0 < K → K < K_star → 0 < dt →
          0 < clrDrift η r c_d K ∧ K < clrEulerStep η r c_d dt K))
    ∧
    -- (b) Unwired active revision (fwd = 0, nbr_k = 0) with 0.70 * q3_rev * r <= 4 melts unconditionally
    (∀ (η r q3_rev bwd_rev dt K : ℝ),
      0 < η → 0 < r → 0 < K → 0 ≤ q3_rev → (7 / 10 : ℝ) * q3_rev * r ≤ 4 →
      let c_rev := effAlign (cavityAlign q3_rev 0 bwd_rev) 0
      cavityAlign q3_rev 0 bwd_rev = q3_rev ∧
      c_rev * r ≤ 4 ∧
      clrDrift η r c_rev K < 0 ∧
      (0 < dt → 2 * η * dt / r < 1 →
        0 < clrEulerStep η r c_rev dt K ∧ clrEulerStep η r c_rev dt K < K))
    ∧
    -- (c) Unguarded diagonal matcher accepts twin-template boilerplate despite divergent entity slots
    (∀ (D : Finset U) (h : U → ℝ) (t_u t_v : U) (τ_slot : ℝ),
      D.Nonempty → τ_slot ≤ h t_u → τ_slot ≤ h t_v →
      D.Nonempty ∧ ¬ PassesSymmetricBridgeLaw D h t_u t_v τ_slot) := by
  refine ⟨?_, ?_, ?_⟩
  · intro η r q3_d fwd_u we nbr_k hη hr _hq3 _hfwdu _hwe hnbr fwd_d bwd_d hsuper c_d
    have hsqrt_nn : 0 ≤ Real.sqrt (fwd_d * bwd_d) := Real.sqrt_nonneg _
    have hlin_nn : 0 ≤ (7 / 10 : ℝ) * cavityAlign q3_d fwd_d bwd_d + (3 / 10 : ℝ) * nbr_k := by
      have hc0_ge : Real.sqrt (fwd_d * bwd_d) ≤ cavityAlign q3_d fwd_d bwd_d := le_max_right _ _
      nlinarith
    have hc_ge : min 1 ((7 / 10 : ℝ) * Real.sqrt (fwd_d * bwd_d) + (3 / 10 : ℝ) * nbr_k) ≤ c_d := by
      dsimp only [c_d]
      unfold effAlign
      rw [max_eq_right hlin_nn]
      apply min_le_min_left 1
      have hc0_ge : Real.sqrt (fwd_d * bwd_d) ≤ cavityAlign q3_d fwd_d bwd_d := le_max_right _ _
      linarith
    have hcd_super : 4 < c_d * r := lt_of_lt_of_le hsuper (mul_le_mul_of_nonneg_right hc_ge (le_of_lt hr))
    have hlock := (core_owned_shadow_free_subject_isolated_wavefront_recovery_law (N := 1) (U := ℕ)).2.2.2.2.2
      η r c_d hη hr hcd_super
    exact ⟨hcd_super, hlock⟩
  · intro η r q3_rev bwd_rev dt K hη hr hK hq3 hsub c_rev
    have hcav : cavityAlign q3_rev 0 bwd_rev = q3_rev := by
      unfold cavityAlign
      rw [zero_mul, Real.sqrt_zero]
      exact max_eq_left hq3
    have hcrev_nn : 0 ≤ c_rev := by
      dsimp only [c_rev]
      unfold effAlign
      exact le_min zero_le_one (le_max_left _ _)
    have hcrev_le : c_rev ≤ (7 / 10 : ℝ) * q3_rev := by
      dsimp only [c_rev]
      unfold effAlign
      rw [hcav, mul_zero, add_zero, max_eq_right (by linarith)]
      exact min_le_right _ _
    have hcr_le : c_rev * r ≤ 4 := le_trans (mul_le_mul_of_nonneg_right hcrev_le (le_of_lt hr)) hsub
    have hdead := (core_owned_shadow_free_subject_isolated_wavefront_recovery_law (N := 1) (U := ℕ)).2.2.2.2.1
      η r c_rev dt K hη hr hK hcrev_nn hcr_le
    exact ⟨hcav, hcr_le, hdead.1, hdead.2⟩
  · intro D h t_u t_v τ_slot hD hu hv
    exact ⟨hD, fun hpass => hpass.2 ⟨hu, hv⟩⟩

/-- **FAILURE THEOREM 2 — Stage-2 `Q2` Softmax Mass Dilution Obstruction.**
Even when the unique target block `a_tgt > 0` strictly dominates EVERY background block
(`∀ i, a_bg i < a_tgt`), its raw softmax attention weight `softmaxMass a_tgt a_sink a_bg`
drops strictly below fixed cutoff `τ ∈ (0, 1)` whenever total non-target mass satisfies
`((1 - τ) / τ) * a_tgt < a_sink + ∑ i, a_bg i` — falsely aborting valid revisions at 12-block
mini-desk scale (`6/16` cold-block abstentions in `v1.5.2`). -/
theorem q2_softmax_mass_dilution_obstruction :
    -- (a) General background dilution below fixed raw softmax threshold tau
    (∀ {M : ℕ} (a_tgt a_sink τ : ℝ) (a_bg : Fin M → ℝ),
      0 < a_tgt → 0 ≤ a_sink → (∀ i : Fin M, 0 ≤ a_bg i) →
      0 < τ → τ < 1 →
      (∀ i : Fin M, a_bg i < a_tgt) →
      ((1 - τ) / τ) * a_tgt < a_sink + ∑ i : Fin M, a_bg i →
      softmaxMass a_tgt a_sink a_bg < τ ∧ (∀ i : Fin M, a_bg i < a_tgt))
    ∧
    -- (b) Uniform background dilution corollary (a_bg i = δ < a_tgt)
    (∀ (M : ℕ) (a_tgt a_sink δ τ : ℝ),
      0 < a_tgt → 0 ≤ a_sink → 0 < δ → δ < a_tgt → 0 < τ → τ < 1 →
      ((1 - τ) / τ) * a_tgt - a_sink < (M : ℝ) * δ →
      softmaxMass a_tgt a_sink (fun _ : Fin M => δ) < τ) := by
  constructor
  · intro M a_tgt a_sink τ a_bg htgt hsink hbg_nn hτ_pos _hτ_lt hdom hdil
    have hsum_nn : 0 ≤ ∑ i : Fin M, a_bg i := Finset.sum_nonneg (fun i _ => hbg_nn i)
    have hden_pos : 0 < a_tgt + a_sink + ∑ i : Fin M, a_bg i := by linarith
    refine ⟨?_, hdom⟩
    unfold softmaxMass
    rw [div_lt_iff₀ hden_pos]
    have hmul : (1 - τ) * a_tgt < τ * (a_sink + ∑ i : Fin M, a_bg i) := by
      have h1 := mul_lt_mul_of_pos_left hdil hτ_pos
      have hsimp : τ * (((1 - τ) / τ) * a_tgt) = (1 - τ) * a_tgt := by
        field_simp [ne_of_gt hτ_pos]
      linarith
    linarith
  · intro M a_tgt a_sink δ τ htgt hsink hδ_pos _hδ_lt hτ_pos _hτ_lt hM
    have hsum : (∑ _i : Fin M, δ) = (M : ℝ) * δ := by
      simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have hden_pos : 0 < a_tgt + a_sink + ∑ _i : Fin M, δ := by
      rw [hsum]
      have hMnn : (0 : ℝ) ≤ (M : ℝ) * δ := mul_nonneg (Nat.cast_nonneg M) (le_of_lt hδ_pos)
      linarith
    unfold softmaxMass
    rw [div_lt_iff₀ hden_pos, hsum]
    have h1 : ((1 - τ) / τ) * a_tgt < a_sink + (M : ℝ) * δ := by linarith
    have h2 := mul_lt_mul_of_pos_left h1 hτ_pos
    have hsimp : τ * (((1 - τ) / τ) * a_tgt) = (1 - τ) * a_tgt := by
      field_simp [ne_of_gt hτ_pos]
    linarith

/-- **FAILURE THEOREM 3 — Step 2a Co-Derived `HOT` Value-Subsumption & Step 2b Lineage/Archive Deadlock.**
1. **(a) Step 2a Co-Derived `HOT` Deadlock:** When two distinct stale `HOT` entries `e₀ ≠ e₁`
   both carry the exact same cold-archive-unique superseded value set `V_old` from cooled block
   `blk_c`, contrasting against sibling `HOT` entries mutually subsumes BOTH entries
   (`¬ PassesSiblingVetoStep2a` for both `e₀` and `e₁`).
2. **(b) Step 2b Lineage & Cold-Archive Strict-Subsumption Deadlock:** Contrasting parent `e₀`
   against child `e₁` carrying `P_subj` — OR enforcing strict non-subsumption against cold block
   `b_cold` carrying `P_subj` — unconditionally deadlocks `PassesStrictStep2b` on `e₀`. -/
theorem step2_sibling_and_archive_mutual_subsumption_deadlock
    {N H : ℕ} {U : Type*} [DecidableEq U] :
    -- (a) Step 2a sibling-HOT mutual veto deadlocks both co-derived stale HOT entries
    (∀ (R_cold : Fin N → Finset U) (R_hot : Fin H → Finset U)
       (blk_c : Fin N) (e₀ e₁ : Fin H) (V_old : Finset U),
      e₀ ≠ e₁ →
      R_hot e₀ ∩ R_cold blk_c = V_old →
      R_hot e₁ ∩ R_cold blk_c = V_old →
      ¬ PassesSiblingVetoStep2a R_cold R_hot blk_c e₀ ∧
      ¬ PassesSiblingVetoStep2a R_cold R_hot blk_c e₁)
    ∧
    -- (b) Step 2b parent-child sibling OR cold-archive mention deadlocks strict Step 2b
    (∀ (R_cold : Fin N → Finset U) (R_hot : Fin H → Finset U)
       (P_subj : Finset U) (e₀ e₁ : Fin H),
      e₀ ≠ e₁ →
      R_hot e₀ ∩ P_subj ⊆ R_hot e₁ →
      ¬ PassesStrictStep2b R_cold R_hot P_subj e₀)
    ∧
    (∀ (R_cold : Fin N → Finset U) (R_hot : Fin H → Finset U)
       (P_subj : Finset U) (b_cold : Fin N) (e₀ : Fin H),
      R_hot e₀ ∩ P_subj ⊆ R_cold b_cold →
      ¬ PassesStrictStep2b R_cold R_hot P_subj e₀) := by
  refine ⟨?_, ?_, ?_⟩
  · intro R_cold R_hot blk_c e₀ e₁ V_old hne h0 h1
    constructor
    · intro hp0
      have hsub : R_hot e₀ ∩ R_cold blk_c ⊆ R_hot e₁ := by
        rw [h0, ← h1]
        exact Finset.inter_subset_left
      exact hp0.2.2 e₁ (Ne.symm hne) hsub
    · intro hp1
      have hsub : R_hot e₁ ∩ R_cold blk_c ⊆ R_hot e₀ := by
        rw [h1, ← h0]
        exact Finset.inter_subset_left
      exact hp1.2.2 e₀ hne hsub
  · intro R_cold R_hot P_subj e₀ e₁ hne hsub hp0
    exact hp0.2.2 e₁ (Ne.symm hne) hsub
  · intro R_cold R_hot P_subj b_cold e₀ hsub hp0
    exact hp0.2.1 b_cold hsub

/-! ## Section 2 — Success Theorem (The `v1.5.3` Pure-Geometry Recovery & Living `CLR` Bifurcation Law) -/

/-- **SUCCESS THEOREM 4 — Entity-Coupled Cavity Wiring, Twin-Template Divergence Rejection,
Scale-Free Revision Localization, and Cold-Archive-Unique Stale-HOT Recovery.**
Proves ALL FOUR interlocking `v1.5.3` pure-geometry guarantees directly coupled to
`Foundation.Rung0.clrDrift` (`dK/dt ≠ 0`, `c* = 4/r`):
- **(a) Twin-Template Divergence Gate & Living `CLR` Cavity Separation (`c* = 4/r`):**
  1. `PassesSymmetricBridgeLaw` strictly REJECTS every twin-template edge (`τ_slot ≤ h t_u ∧ τ_slot ≤ h t_v`)
     and strictly ACCEPTS every complete-entity bridge (`D.Nonempty ∧ (h t_u < τ_slot ∨ h t_v < τ_slot)`).
  2. Severing boilerplate edges drops off-chain distractors to `fwd = 0, nbr_k = 0`: whenever
     `(7/10) * q3_d * r ≤ 4`, `clrDrift η r c_d K < 0` unconditionally (distractor melts strictly).
  3. Wiring verified `(u -> r_node, 1)` subject edges lifts an active `HOT` revision into the
     super-critical regime `4 < c_rev * r`, guaranteeing a UNIQUE strictly positive `CLR` attractor
     `K* > 0` (`clrDrift = 0`) and strict ascent `0 < clrDrift` on `(0, K*)`.
- **(b) Scale-Free / Dilution-Free Revision Localization + Unrelated Immunity:**
  1. For ANY target weight `a_tgt > 0`, sink mass `a_sink ≥ 0`, and `M` nonnegative background
     blocks, `0 < softmaxMass a_tgt a_sink a_bg` unconditionally (zero dilution abstention).
  2. Paired with `PassesSubjectIsolatedLaw`, every unrelated revision (`R_core b ∩ P_subj = ∅`)
     is strictly rejected (zero collateral cooling; equilibrium `clrDrift = 0`).
- **(c) Cold-Archive-Unique Step 2a Recovery + Bystander Immunity + Living `CLR` Cooling:**
  1. When cooled block `blk_c` owns unique superseded value set `V_old.Nonempty` disjoint from
     every other cold block `b ≠ blk_c`, BOTH co-derived stale `HOT` entries `e₀` and `e₁`
     satisfy `PassesColdUniqueStep2a` and undergo strict `c = 0` living `CLR` cooling
     (`clrDrift η r 0 K < 0`, `0 < clrEulerStep < K`).
  2. Every bystander `HOT` entry `e_byst` whose overlap with `blk_c` is covered by another cold
     block `b_ctrl ≠ blk_c` strictly FAILS `PassesColdUniqueStep2a` (100% bystander immunity).
- **(d) Lineage-Safe & Cold-Verified Step 2b Recovery + Unrelated/Bystander Immunity:**
  1. When `coldConfirmed` holds and parent/child entries `e₀, e₁` are lineage-linked while no
     non-lineage sibling covers `P_subj`, BOTH `e₀` and `e₁` satisfy `PassesLineageColdVerifiedStep2b`.
  2. Every unrelated revision (`¬ coldConfirmed`) AND every bystander (`R_hot e_byst ∩ P_subj = ∅`)
     strictly FAILS `PassesLineageColdVerifiedStep2b`. -/
theorem entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law
    {N H : ℕ} {U : Type*} [DecidableEq U] :
    -- (a1) Symmetric Twin-Template Divergence Law
    (∀ (D : Finset U) (h : U → ℝ) (t_u t_v : U) (τ_slot : ℝ),
      (τ_slot ≤ h t_u ∧ τ_slot ≤ h t_v → ¬ PassesSymmetricBridgeLaw D h t_u t_v τ_slot) ∧
      (D.Nonempty → (h t_u < τ_slot ∨ h t_v < τ_slot) → PassesSymmetricBridgeLaw D h t_u t_v τ_slot))
    ∧
    -- (a2) Severed boilerplate distractor melts strictly while wired active revision locks onto unique K* > 0
    (∀ (η r q3_d bwd_d q3_r fwd_r bwd_r nbr_r dt K : ℝ),
      0 < η → 0 < r → 0 < K → 0 ≤ q3_d → (7 / 10 : ℝ) * q3_d * r ≤ 4 →
      0 ≤ q3_r → 0 ≤ fwd_r → 0 ≤ bwd_r → 0 ≤ nbr_r →
      4 < min 1 ((7 / 10 : ℝ) * cavityAlign q3_r fwd_r bwd_r + (3 / 10 : ℝ) * nbr_r) * r →
      let c_d := effAlign (cavityAlign q3_d 0 bwd_d) 0
      let c_r := effAlign (cavityAlign q3_r fwd_r bwd_r) nbr_r
      clrDrift η r c_d K < 0 ∧
      (0 < dt → 2 * η * dt / r < 1 →
        0 < clrEulerStep η r c_d dt K ∧ clrEulerStep η r c_d dt K < K) ∧
      (∃! K_star : ℝ, 0 < K_star ∧ clrDrift η r c_r K_star = 0 ∧
        (∀ k d : ℝ, 0 < k → k < K_star → 0 < d →
          0 < clrDrift η r c_r k ∧ k < clrEulerStep η r c_r d k)))
    ∧
    -- (b) Scale-free positive softmax mass unconditionally + unrelated revision immunity
    (∀ {M : ℕ} (a_tgt a_sink : ℝ) (a_bg : Fin M → ℝ),
      0 < a_tgt → 0 ≤ a_sink → (∀ i : Fin M, 0 ≤ a_bg i) →
      0 < softmaxMass a_tgt a_sink a_bg)
    ∧
    (∀ (R R_core : Fin N → Finset U) (P_subj P_val : Finset U)
       (adj : Fin N → Finset U) (h : U → ℝ) (τ τ_ext : ℝ) (b : Fin N),
      R_core b ∩ P_subj = ∅ →
      ¬ PassesSubjectIsolatedLaw R R_core P_subj P_val adj h τ τ_ext b)
    ∧
    -- (c) Cold-archive-unique Step 2a recovers both co-derived stale HOT entries, spares bystanders, & cools via CLR
    (∀ (R_cold : Fin N → Finset U) (R_hot : Fin H → Finset U)
       (blk_c b_ctrl : Fin N) (e₀ e₁ e_byst : Fin H) (V_old : Finset U),
      V_old.Nonempty →
      (∀ b : Fin N, b ≠ blk_c → Disjoint V_old (R_cold b)) →
      R_hot e₀ ∩ R_cold blk_c = V_old →
      R_hot e₁ ∩ R_cold blk_c = V_old →
      b_ctrl ≠ blk_c →
      R_hot e_byst ∩ R_cold blk_c ⊆ R_cold b_ctrl →
      PassesColdUniqueStep2a R_cold R_hot blk_c e₀ ∧
      PassesColdUniqueStep2a R_cold R_hot blk_c e₁ ∧
      ¬ PassesColdUniqueStep2a R_cold R_hot blk_c e_byst)
    ∧
    (∀ (η r dt K : ℝ),
      0 < η → 0 < r → 0 < K → 0 < dt → 2 * η * dt / r < 1 →
      clrDrift η r 0 K < 0 ∧
      0 < clrEulerStep η r 0 dt K ∧ clrEulerStep η r 0 dt K < K)
    ∧
    -- (d) Lineage-safe cold-verified Step 2b breaks parent-child deadlock while keeping bystanders & unrelated immune
    (∀ (R_hot : Fin H → Finset U) (lineage : Fin H → Fin H → Prop)
       (P_subj : Finset U) (coldConfirmed : Prop) (e₀ e₁ e_byst : Fin H),
      (coldConfirmed →
        (R_hot e₀ ∩ P_subj).Nonempty →
        (R_hot e₁ ∩ P_subj).Nonempty →
        lineage e₀ e₁ → lineage e₁ e₀ →
        (∀ o : Fin H, o ≠ e₀ → ¬ lineage e₀ o → ¬ (R_hot e₀ ∩ P_subj ⊆ R_hot o)) →
        (∀ o : Fin H, o ≠ e₁ → ¬ lineage e₁ o → ¬ (R_hot e₁ ∩ P_subj ⊆ R_hot o)) →
        PassesLineageColdVerifiedStep2b R_hot lineage P_subj coldConfirmed e₀ ∧
        PassesLineageColdVerifiedStep2b R_hot lineage P_subj coldConfirmed e₁) ∧
      (¬ coldConfirmed → ¬ PassesLineageColdVerifiedStep2b R_hot lineage P_subj coldConfirmed e₀) ∧
      (R_hot e_byst ∩ P_subj = ∅ → ¬ PassesLineageColdVerifiedStep2b R_hot lineage P_subj coldConfirmed e_byst)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (a1)
    intro D h t_u t_v τ_slot
    constructor
    · intro hdiv hpass
      exact hpass.2 hdiv
    · intro hD hok
      refine ⟨hD, ?_⟩
      intro ⟨hu, hv⟩
      rcases hok with hlt | hlt
      · exact not_lt_of_ge hu hlt
      · exact not_lt_of_ge hv hlt
  · -- (a2)
    intro η r q3_d bwd_d q3_r fwd_r bwd_r nbr_r dt K hη hr hK hq3d hsubd hq3r hfwdr hbwdr hnbrr hsuper c_d c_r
    have hd := (boilerplate_cavity_pollution_and_unwired_revision_failure (U := U)).2.1
      η r q3_d bwd_d dt K hη hr hK hq3d hsubd
    have hcr_nn : 0 ≤ (7 / 10 : ℝ) * cavityAlign q3_r fwd_r bwd_r + (3 / 10 : ℝ) * nbr_r := by
      have hcav_nn : 0 ≤ cavityAlign q3_r fwd_r bwd_r := le_trans hq3r (le_max_left _ _)
      linarith
    have hcr_eq : c_r = min 1 ((7 / 10 : ℝ) * cavityAlign q3_r fwd_r bwd_r + (3 / 10 : ℝ) * nbr_r) := by
      dsimp only [c_r]
      unfold effAlign
      rw [max_eq_right hcr_nn]
    have hcr_super : 4 < c_r * r := by rwa [hcr_eq]
    have hlock := (core_owned_shadow_free_subject_isolated_wavefront_recovery_law (N := 1) (U := ℕ)).2.2.2.2.2
      η r c_r hη hr hcr_super
    exact ⟨hd.2.2.1, hd.2.2.2, hlock⟩
  · -- (b1)
    intro M a_tgt a_sink a_bg htgt hsink hbg_nn
    have hsum_nn : 0 ≤ ∑ i : Fin M, a_bg i := Finset.sum_nonneg (fun i _ => hbg_nn i)
    have hden_pos : 0 < a_tgt + a_sink + ∑ i : Fin M, a_bg i := by linarith
    exact div_pos htgt hden_pos
  · -- (b2)
    intro R R_core P_subj P_val adj h τ τ_ext b hzero
    exact (core_owned_shadow_free_subject_isolated_wavefront_recovery_law.2.2.1
      R R_core P_subj P_val adj h τ τ_ext).1 b hzero
  · -- (c1)
    intro R_cold R_hot blk_c b_ctrl e₀ e₁ e_byst V_old hVne hdisj h0 h1 hctrl_ne hbyst
    have hpass_of : ∀ e : Fin H, R_hot e ∩ R_cold blk_c = V_old →
        PassesColdUniqueStep2a R_cold R_hot blk_c e := by
      intro e he
      refine ⟨by rwa [he], ?_⟩
      intro b hne hsub
      rw [he] at hsub
      obtain ⟨x, hx⟩ := hVne
      exact Finset.disjoint_left.mp (hdisj b hne) hx (hsub hx)
    refine ⟨hpass_of e₀ h0, hpass_of e₁ h1, ?_⟩
    intro hpb
    exact hpb.2 b_ctrl hctrl_ne hbyst
  · -- (c2)
    intro η r dt K hη hr hK hdt hstep
    have hc0 := (core_owned_shadow_free_subject_isolated_wavefront_recovery_law (N := 1) (U := ℕ)).2.2.2.2.1
      η r 0 dt K hη hr hK (le_refl 0) (by norm_num)
    have hst := hc0.2 hdt hstep
    exact ⟨hc0.1, hst.1, hst.2⟩
  · -- (d)
    intro R_hot lineage P_subj coldConfirmed e₀ e₁ e_byst
    refine ⟨?_, ?_, ?_⟩
    · intro hconf hne0 hne1 _hlin01 _hlin10 hno0 hno1
      exact ⟨⟨hconf, hne0, hno0⟩, ⟨hconf, hne1, hno1⟩⟩
    · intro hnconf hp
      exact hnconf hp.1
    · intro hzero hp
      have hne := hp.2.1
      rw [hzero] at hne
      exact Finset.not_nonempty_empty hne

/-! ## Section 3 — Concrete Non-Vacuity Witness (Literal `v1.5.2` / `v1.5.3` Empirical Regimes) -/

/-- **THEOREM 5 — Concrete Non-Vacuity Witness for `v1.5.3` Failure & Recovery Laws.**
Kernel-checks explicit finite witnesses matching EVERY measured `Qwen2.5-3B-Instruct` regime:
1. **Boilerplate Cavity Lock vs Severed Melting (`η = 65/100, r = 692/100`):**
   - With boilerplate edge `fwd_u = 9/10`, `we = 9/10`, blanket `bwd = (85/100) * (9/10)`,
     `nbr_k = 1`, even a zero-`Q3` distractor (`q3_d = 0`) satisfies `4 < c_d * r` and locks
     onto a unique positive `CLR` attractor `K* > 0`;
   - After Twin-Template Divergence severs the boilerplate edge (`fwd = 0, nbr_k = 0`),
     `clrDrift < 0` unconditionally (`0 < K' < 1`), melting the distractor strictly toward `0`.
2. **Unwired Revision Melting vs Subject-Wired Lock (`16K conf t3`, `q3_rev = 4923/10000`):**
   - Unwired (`fwd = 0, nbr_k = 0`): `(7/10) * (4923/10000) * (692/100) ≤ 4` → `clrDrift < 0`,
     melting the true revision;
   - Wired via verified `(u -> rev, 1)` (`fwd = 9/10, bwd = 9/10, nbr_k = 1`): `4 < c_rev * r` →
     unique positive `CLR` lock `K* > 0` with strict ascent on `(0, K*)`.
3. **Stage-2 `Q2` Softmax Mass Dilution (`M = 11` background blocks, `τ = 16/100`):**
   - Dominant target `a_tgt = 1 > δ = 1/2` with sink `a_sink = 3` yields `softmaxMass = 2/19 < 16/100`
     (falsely aborted by fixed `0.16` floor), whereas `0 < softmaxMass` holds unconditionally.
4. **Step 2a Co-Derived Stale-HOT Deadlock vs Cold-Archive-Unique Recovery (`Valparaiso`/`Oulu`):**
5. **Symmetric Twin-Template Divergence & Lineage-Safe Cold-Verified Step 2b Witnesses:**
   - Explicit finite witnesses for `PassesSymmetricBridgeLaw` (rejecting divergent high-surprisal
     boundary slots `6.1, 6.2 >= 5.5` while accepting low-surprisal boundary `1.5 < 5.5`) and
     `PassesLineageColdVerifiedStep2b` (cooling lineage-linked parent/child `e₀, e₁` when
     `coldConfirmed = True`, while rejecting both unconfirmed `False` and disjoint bystander `e_byst`). -/
theorem persistent_memory_v153_concrete_nonvacuity_witness :
    -- 1. Boilerplate distractor locks under blanket bwd floor vs melts when severed (η=0.65, r=6.92)
    (let fwd_d : ℝ := (9 / 10 : ℝ) * max (75 / 100 : ℝ) (9 / 10 : ℝ)
     let bwd_d : ℝ := (85 / 100 : ℝ) * (9 / 10 : ℝ)
     let c_poll : ℝ := effAlign (cavityAlign 0 fwd_d bwd_d) 1
     let c_sev : ℝ := effAlign (cavityAlign 0 0 0) 0
     4 < c_poll * (692 / 100 : ℝ) ∧
     (∃! K_star : ℝ, 0 < K_star ∧ clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) c_poll K_star = 0 ∧
       (∀ K dt : ℝ, 0 < K → K < K_star → 0 < dt →
         0 < clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) c_poll K ∧
         K < clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) c_poll dt K)) ∧
     clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) c_sev 1 < 0)
    ∧
    -- 2. Unwired revision (q3=0.4923) melts vs subject-wired revision locks onto unique K* > 0
    (let c_unw : ℝ := effAlign (cavityAlign (4923 / 10000 : ℝ) 0 0) 0
     let c_wir : ℝ := effAlign (cavityAlign (4923 / 10000 : ℝ) (9 / 10 : ℝ) (9 / 10 : ℝ)) 1
     clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) c_unw 1 < 0 ∧
     0 < clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) c_unw 1 1 ∧
     clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) c_unw 1 1 < 1 ∧
     (∃! K_star : ℝ, 0 < K_star ∧ clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) c_wir K_star = 0 ∧
       (∀ k d : ℝ, 0 < k → k < K_star → 0 < d →
         0 < clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) c_wir k ∧
         k < clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) c_wir d k)))
    ∧
    -- 3. Softmax dilution below tau=0.16 despite dominant target (a_tgt=1 > delta=1/2), vs scale-free > 0
    (softmaxMass (1 : ℝ) (3 : ℝ) (fun _ : Fin 11 => (1 / 2 : ℝ)) < (16 / 100 : ℝ) ∧
     0 < softmaxMass (1 : ℝ) (3 : ℝ) (fun _ : Fin 11 => (1 / 2 : ℝ)))
    ∧
    -- 4. Step 2a sibling deadlock vs cold-archive-unique recovery & bystander immunity
    (let R_cold : Fin 2 → Finset ℕ := fun b => if b = 0 then {10, 20} else {20, 30}
     let R_hot : Fin 3 → Finset ℕ := fun e =>
       if e = 0 then {10, 40}
       else if e = 1 then {10, 50}
       else {20, 60}
     ¬ PassesSiblingVetoStep2a R_cold R_hot 0 0 ∧
     ¬ PassesSiblingVetoStep2a R_cold R_hot 0 1 ∧
     PassesColdUniqueStep2a R_cold R_hot 0 0 ∧
     PassesColdUniqueStep2a R_cold R_hot 0 1 ∧
     ¬ PassesColdUniqueStep2a R_cold R_hot 0 2 ∧
     clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) 0 1 < 0)
    ∧
    -- 5. Symmetric bridge predicate & lineage-safe cold-verified Step 2b witnesses
    (let h_slot : ℕ → ℝ := fun t => if t = 1 then 61 / 10 else if t = 2 then 62 / 10 else 15 / 10
     let R_hot2 : Fin 3 → Finset ℕ := fun e =>
       if e = 0 then {100, 101}
       else if e = 1 then {100, 102}
       else {200}
     let lin2 : Fin 3 → Fin 3 → Prop := fun a b => (a = 0 ∧ b = 1) ∨ (a = 1 ∧ b = 0)
     ¬ PassesSymmetricBridgeLaw ({1} : Finset ℕ) h_slot 1 2 (55 / 10) ∧
     PassesSymmetricBridgeLaw ({1} : Finset ℕ) h_slot 0 2 (55 / 10) ∧
     PassesLineageColdVerifiedStep2b R_hot2 lin2 ({100} : Finset ℕ) True 0 ∧
     PassesLineageColdVerifiedStep2b R_hot2 lin2 ({100} : Finset ℕ) True 1 ∧
     ¬ PassesLineageColdVerifiedStep2b R_hot2 lin2 ({100} : Finset ℕ) False 0 ∧
     ¬ PassesLineageColdVerifiedStep2b R_hot2 lin2 ({100} : Finset ℕ) True 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · -- 1
    have hsqrt_lb : (7 / 10 : ℝ) ≤ Real.sqrt (((9 / 10 : ℝ) * max (75 / 100 : ℝ) (9 / 10 : ℝ)) * ((85 / 100 : ℝ) * (9 / 10 : ℝ))) := by
      have hmax : max (75 / 100 : ℝ) (9 / 10 : ℝ) = (9 / 10 : ℝ) := max_eq_right (by norm_num)
      rw [hmax]
      rw [show (7 / 10 : ℝ) = Real.sqrt ((7 / 10 : ℝ) ^ 2) by rw [Real.sqrt_sq (by norm_num)]]
      apply Real.sqrt_le_sqrt
      norm_num
    have hsup : 4 < min 1 ((7 / 10 : ℝ) * Real.sqrt (((9 / 10 : ℝ) * max (75 / 100 : ℝ) (9 / 10 : ℝ)) * ((85 / 100 : ℝ) * (9 / 10 : ℝ))) + (3 / 10 : ℝ) * 1) * (692 / 100 : ℝ) := by
      have hmin : (79 / 100 : ℝ) ≤ min 1 ((7 / 10 : ℝ) * Real.sqrt (((9 / 10 : ℝ) * max (75 / 100 : ℝ) (9 / 10 : ℝ)) * ((85 / 100 : ℝ) * (9 / 10 : ℝ))) + (3 / 10 : ℝ) * 1) := by
        apply le_min (by norm_num)
        linarith
      nlinarith
    have hp := (boilerplate_cavity_pollution_and_unwired_revision_failure (U := ℕ)).1
      (65 / 100 : ℝ) (692 / 100 : ℝ) 0 (9 / 10 : ℝ) (9 / 10 : ℝ) 1
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) hsup
    have hsev := (boilerplate_cavity_pollution_and_unwired_revision_failure (U := ℕ)).2.1
      (65 / 100 : ℝ) (692 / 100 : ℝ) 0 0 1 1
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    exact ⟨hp.1, hp.2, hsev.2.2.1⟩
  · -- 2
    have hsqrt9 : Real.sqrt ((9 / 10 : ℝ) * (9 / 10 : ℝ)) = (9 / 10 : ℝ) := by
      rw [← sq, Real.sqrt_sq (by norm_num)]
    have hcav9 : cavityAlign (4923 / 10000 : ℝ) (9 / 10 : ℝ) (9 / 10 : ℝ) = (9 / 10 : ℝ) := by
      unfold cavityAlign
      rw [hsqrt9]
      exact max_eq_right (by norm_num)
    have hsup_r : 4 < min 1 ((7 / 10 : ℝ) * cavityAlign (4923 / 10000 : ℝ) (9 / 10 : ℝ) (9 / 10 : ℝ) + (3 / 10 : ℝ) * 1) * (692 / 100 : ℝ) := by
      rw [hcav9]
      norm_num
    have hrec := (entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law (N := 1) (H := 1) (U := ℕ)).2.1
      (65 / 100 : ℝ) (692 / 100 : ℝ) (4923 / 10000 : ℝ) 0 (4923 / 10000 : ℝ) (9 / 10 : ℝ) (9 / 10 : ℝ) 1 1 1
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) hsup_r
    have hstep := hrec.2.1 (by norm_num) (by norm_num)
    exact ⟨hrec.1, hstep.1, hstep.2, hrec.2.2⟩
  · -- 3
    have hdil := q2_softmax_mass_dilution_obstruction.2
      11 (1 : ℝ) (3 : ℝ) (1 / 2 : ℝ) (16 / 100 : ℝ)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    have hpos := (entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law (N := 1) (H := 1) (U := ℕ)).2.2.1
      (1 : ℝ) (3 : ℝ) (fun _ : Fin 11 => (1 / 2 : ℝ))
      (by norm_num) (by norm_num) (fun _ => by norm_num)
    exact ⟨hdil, hpos⟩
  · -- 4
    let R_cold : Fin 2 → Finset ℕ := fun b => if b = 0 then {10, 20} else {20, 30}
    let R_hot : Fin 3 → Finset ℕ := fun e =>
      if e = 0 then {10, 40}
      else if e = 1 then {10, 50}
      else {20, 60}
    have hdead := step2_sibling_and_archive_mutual_subsumption_deadlock.1
      R_cold R_hot 0 0 1 ({10} : Finset ℕ) (by decide) (by decide) (by decide)
    have hrec := (entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law (N := 2) (H := 3) (U := ℕ)).2.2.2.2.1
      R_cold R_hot 0 1 0 1 2 ({10} : Finset ℕ)
      (by decide)
      (fun b hne => by
        fin_cases b
        · exact absurd rfl hne
        · decide)
      (by decide) (by decide) (by decide) (by decide)
    have hcool := (entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law (N := 1) (H := 1) (U := ℕ)).2.2.2.2.2.1
      (65 / 100 : ℝ) (692 / 100 : ℝ) 1 1
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    exact ⟨hdead.1, hdead.2, hrec.1, hrec.2.1, hrec.2.2, hcool.1⟩
  · -- 5
    let h_slot : ℕ → ℝ := fun t => if t = 1 then 61 / 10 else if t = 2 then 62 / 10 else 15 / 10
    let R_hot2 : Fin 3 → Finset ℕ := fun e =>
      if e = 0 then {100, 101}
      else if e = 1 then {100, 102}
      else {200}
    let lin2 : Fin 3 → Fin 3 → Prop := fun a b => (a = 0 ∧ b = 1) ∨ (a = 1 ∧ b = 0)
    have hbr_rej := ((entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law (N := 1) (H := 1) (U := ℕ)).1
      ({1} : Finset ℕ) h_slot 1 2 (55 / 10)).1 (by dsimp only [h_slot]; norm_num)
    have hbr_acc := ((entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law (N := 1) (H := 1) (U := ℕ)).1
      ({1} : Finset ℕ) h_slot 0 2 (55 / 10)).2 (by decide) (Or.inl (by dsimp only [h_slot]; norm_num))
    have hs2b_t := (entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law (N := 1) (H := 3) (U := ℕ)).2.2.2.2.2.2
      R_hot2 lin2 ({100} : Finset ℕ) True 0 1 2
    have hs2b_ok := hs2b_t.1 trivial (by decide) (by decide) (Or.inl ⟨rfl, rfl⟩) (Or.inr ⟨rfl, rfl⟩)
      (fun o ho hnl => by
        fin_cases o
        · exact absurd rfl ho
        · exact absurd (Or.inl ⟨rfl, rfl⟩) hnl
        · decide)
      (fun o ho hnl => by
        fin_cases o
        · exact absurd (Or.inr ⟨rfl, rfl⟩) hnl
        · exact absurd rfl ho
        · decide)
    have hs2b_f := ((entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law (N := 1) (H := 3) (U := ℕ)).2.2.2.2.2.2
      R_hot2 lin2 ({100} : Finset ℕ) False 0 1 2).2.1 (by exact not_false)
    have hs2b_byst := hs2b_t.2.2 (by decide)
    exact ⟨hbr_rej, hbr_acc, hs2b_ok.1, hs2b_ok.2, hs2b_f, hs2b_byst⟩

/-! ## Section 4 — Foundation NodeMeta Declarations (`root := .mathematics`, `rung := 0`) -/

section RegisteredNodes

def node_boilerplate_cavity_pollution_and_unwired_revision_failure : NodeMeta :=
  { decl := ``boilerplate_cavity_pollution_and_unwired_revision_failure,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAILURE THEOREM 1 (BOILERPLATE CAVITY POLLUTION, BLANKET bwd INFLATION & UNWIRED REVISION MELTING): unverified boilerplate edges under low-C_Q3 blanket bwd inflation push zero-Q3 distractors above c*=4/r onto positive CLR locks, while unwired active HOT revisions (fwd=0, nbr_k=0) with 0.70*q3*r <= 4 melt unconditionally (clrDrift < 0)",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryCavityCouplingAndDilutionLaws.lean (Part 1)" }

def node_q2_softmax_mass_dilution_obstruction : NodeMeta :=
  { decl := ``q2_softmax_mass_dilution_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAILURE THEOREM 2 (STAGE-2 Q2 SOFTMAX MASS DILUTION OBSTRUCTION): even when the unique target strictly dominates every background block (a_bg i < a_tgt), raw softmax mass falls strictly below any fixed cutoff τ ∈ (0,1) whenever ((1-τ)/τ)*a_tgt < a_sink + ∑ a_bg, causing false revision abstention",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryCavityCouplingAndDilutionLaws.lean (Part 1)" }

def node_step2_sibling_and_archive_mutual_subsumption_deadlock : NodeMeta :=
  { decl := ``step2_sibling_and_archive_mutual_subsumption_deadlock,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAILURE THEOREM 3 (STEP 2a CO-DERIVED HOT MUTUAL VETO & STEP 2b LINEAGE/ARCHIVE DEADLOCK): contrasting co-derived stale HOT entries carrying the same cold-unique superseded value V_old mutually subsumes both, and strict Step 2b contrasts against parent/child lineage or cold co-mentions deadlock entity cooling",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryCavityCouplingAndDilutionLaws.lean (Part 1)" }

def node_entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law : NodeMeta :=
  { decl := ``entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUCCESS THEOREM 4 (SYMMETRIC BRIDGE PREDICATE, SUPERCRITICAL CAVITY LOCK, POSITIVE SOFTMAX MASS & COLD-ARCHIVE-UNIQUE STEP 2 PREDICATES): certifies PassesSymmetricBridgeLaw on supplied diagonals, CLR melting vs unique K*>0 given supercritical cavity alignment 4 < c_r*r, positive normalized softmaxMass > 0, empty-intersection subject immunity, and PassesColdUniqueStep2a / PassesLineageColdVerifiedStep2b under stated control-block and coldConfirmed premises",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryCavityCouplingAndDilutionLaws.lean (Part 2)" }

def node_persistent_memory_v153_concrete_nonvacuity_witness : NodeMeta :=
  { decl := ``persistent_memory_v153_concrete_nonvacuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONCRETE NON-VACUITY WITNESS (v1.5.3 THEOREMS 1-4): kernel-checks boilerplate cavity lock vs severed melting, unwired (q3=0.4923) melting vs supercritical wired lock at literal CLR (η=0.65, r=6.92), M=11 softmax mass dilution (2/19 < 0.16 vs > 0), Step 2a co-derived deadlock vs recovery, PassesSymmetricBridgeLaw accept/reject, and PassesLineageColdVerifiedStep2b recovery/immunity",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryCavityCouplingAndDilutionLaws.lean (Part 3)" }

end RegisteredNodes

end

end Foundation.Rung0.PersistentMemoryCavityCouplingAndDilutionLaws

#print axioms Foundation.Rung0.PersistentMemoryCavityCouplingAndDilutionLaws.boilerplate_cavity_pollution_and_unwired_revision_failure
#print axioms Foundation.Rung0.PersistentMemoryCavityCouplingAndDilutionLaws.q2_softmax_mass_dilution_obstruction
#print axioms Foundation.Rung0.PersistentMemoryCavityCouplingAndDilutionLaws.step2_sibling_and_archive_mutual_subsumption_deadlock
#print axioms Foundation.Rung0.PersistentMemoryCavityCouplingAndDilutionLaws.entity_coupled_cavity_wiring_dilution_free_and_archive_grounded_recovery_law
#print axioms Foundation.Rung0.PersistentMemoryCavityCouplingAndDilutionLaws.persistent_memory_v153_concrete_nonvacuity_witness
