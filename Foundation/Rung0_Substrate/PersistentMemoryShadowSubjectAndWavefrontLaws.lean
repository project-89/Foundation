/-
Rung 0 (substrate) — PERSISTENT MEMORY SEAM-HALO SHADOW ELIMINATION,
SUBJECT-ISOLATED REVISION COMPLETENESS, COHERENCE-CLAMPED WAVEFRONT RELAY,
AND UNCONDITIONAL LIVING CLR CAVITY BIFURCATION (`v1.5.2`).

Formally proves ALL THREE live empirical failure modes uncovered during the `v1.5.1`
Tesla T4 confirmation run (`16K dev`, `16K conf`, `65K conf`) and ALL THREE pure-geometry
recovery laws of `v1.5.2`, directly coupled to the unconditional living `CLR` cavity
bifurcation `c* = 4 / r` via `Foundation.Rung0.clrDrift` and `Foundation.Bessel.scha_sharp`:

  1. **Failure Theorem 1 (`seam_halo_shadow_injection_and_q3_margin_collapse_failure`):**
     - (a) Injecting a seam-halo shadow block `b_sh` (whose own core contains zero rare
           entity matches, borrowing matches strictly via its halo into `b*`) with `Q3`
           score `s_sh ∈ ((1 - μ) * s*, s*]` collapses the observed normalized `Q3` margin
           `q3Margin s* (max s_sh s_sib)` strictly below `μ`, forcing false abstention
           even when the true deduplicated margin `q3Margin s* s_sib ≥ μ`.
     - (b) Whenever `s_sh > s*`, the shadow strictly outranks the true contradicted owner `b*`
           (cooling the wrong neighbor while leaving `b*` uncooled).
     - (c) When injecting an adjacent shadow clips `b*`'s seam halo and removes positive score
           mass `h ∈ (0, s*)`, `b*`'s score drops strictly (`s* - h < s*`) and its margin
           against any positive sibling `s_sib ∈ (0, s*)` drops strictly
           (`q3Margin (s* - h) s_sib < q3Margin s* s_sib`).

  2. **Failure Theorem 2 (`trailing_value_echo_and_partial_entity_hijack_failure`):**
     - (a) **Trailing New-Value Echo:** On a partitioned revision `P = P_subj ∪ P_val`
           (`Disjoint P_subj P_val`), any unpartitioned purity matcher (`PassesPurityLaw R P τ`)
           accepts a literary passage `b_lit` that shares zero subject tokens
           (`R b_lit ∩ P_subj = ∅`) and matches only `P_val` (when not twin-template subsumed),
           falsely cooling an innocent passage echoing the newly asserted value.
     - (b) **Partial-Entity Sub-Span Hijack:** On a compound subject span `E = E_pref ∪ E_ext`
           (`Disjoint E_pref E_ext`, both nonempty, with unmatched high-surprisal continuation
           tokens `∀ t ∈ E_ext, τ_ext ≤ h t`), an unguarded existential matcher
           (`PassesPurityLaw R E τ`) accepts a distinct partial-prefix passage `c` matching
           only `E_pref` (`R c ∩ E_ext = ∅`) identically to a complete subject match.

  3. **Failure Theorem 3 (`unclamped_focus_spillover_and_template_capture_failure`):**
     - (a) **Unclamped Focus-Window Spillover:** Around a `Q2` peak `p ∈ [s_b, e_b)` inside a
           coherence-snapped block span `[s_b, e_b)`, whenever `p < s_b + L` the unclamped left
           endpoint `p - L` strictly crosses `s_b` (`p - L < s_b`), importing `s_b - (p - L) > 0`
           foreign tokens from the preceding prose block (and symmetrically `(p + R) - e_b > 0`
           foreign tokens on the right whenever `e_b < p + R`).
     - (b) **Twin-Template `Q2` Capture & Provenance Severance:** When a twin-template peer
           scores `s_tpl > 0` and the true outgoing entity bridge scores
           `s_ent ∈ ((1 - μ_wide) * s_tpl, (1 - μ_tight) * s_tpl]` (`0 < μ_tight < μ_wide < 1`),
           the `Q2` margin satisfies `μ_tight ≤ q3Margin s_tpl s_ent < μ_wide`: a tight
           single-branch gate (`< μ_tight`) drops `b_ent` and severs cold-block provenance
           (`b_ent ∉ S_prov → S_prov ∩ {b_ent} = ∅`).

  4. **Success Theorem 4 (`core_owned_shadow_free_subject_isolated_wavefront_recovery_law`):**
     - (a) **Core-Ownership Shadow Elimination:** Requiring core ownership
           `IsCoreOwned R_core P b := (R_core b ∩ P).Nonempty` rejects every pure halo shadow
           (`R_core b_sh ∩ P = ∅`), preserves every genuine core/seam owner, and restores the
           exact deduplicated `Q3` margin `q3Margin s* s_sib ≥ μ` and strict owner ranking
           `s_sib < s*`.
     - (b) **Antecedent-Subject Partition & Contiguous Subject-Span Completeness:**
           `PassesSubjectIsolatedLaw` requires core-owned match to `P_subj`, `PassesPurityLaw`
           on `P_subj ∪ P_val`, and contiguous boundary completeness (`∀ t ∈ adjUnmatched c, h t < τ_ext`).
           Strictly rejects BOTH trailing new-value echoes AND partial-entity hijacks while
           strictly accepting genuine complete-subject contradictions.
     - (c) **Coherence-Clamped Focus Window & Unconditional Living-CLR Cavity Bifurcation (`c* = 4/r`):**
           - Clamped window `[max s_b (p - L), min e_b (p + R))` stays strictly inside `[s_b, e_b)`
             (`0` foreign spillover tokens) and contains `p`.
           - Under widened living-CLR branching (`< μ_wide`), BOTH `b_tpl` and `b_ent` enter
             the resonant cavity.
           - Proves unconditionally from `Bessel.scha_sharp` + `hasDerivAt_R0_zero` that
             `∀ K > 0, Bessel.R0 K / K < 1 / 2` (`R0_div_id_lt_half`), yielding the exact
             living `CLR` cavity bifurcation at `c* = 4 / r`:
               * **Sub-critical contraction (`0 ≤ c_dead`, `c_dead * r ≤ 4`):** `clrDrift η r c_dead K < 0`
                 for EVERY `K > 0`, and `0 < clrEulerStep η r c_dead dt K < K` (dead-end twin
                 templates melt strictly toward 0);
               * **Super-critical cavity lock (`4 < c_lock * r`):** unique positive equilibrium
                 `K* > 0` with `clrDrift η r c_lock K* = 0`, and `clrDrift η r c_lock K > 0`
                 (`K < clrEulerStep η r c_lock dt K`) for every `0 < K < K*` (locking the
                 answer-bearing bridge `b_ent` into provenance, followed by strict `c = 0`
                 cooling upon revision and `0` drift on rejected echoes/hijacks).

  5. **Concrete Non-Vacuity Witness (`persistent_memory_v152_concrete_nonvacuity_witness`):**
     - Kernel-checks all empirical `v1.5.2` regimes with literal runtime parameters (`μ = 12/100`,
       `s_sh = 95/100`, `s_sib = 4/5`, `Orkney -> Cadiz`, `Shetland Radio Mast` `965/100 ≥ 75/10`
       vs `Bellweather` `' has'` `485/100 < 75/10`, clamped span `[2916, 2948)` around `p = 2921`,
       twin-template `4` vs entity bridge `5/2`, and literal runtime `CLR` `η = 65/100, r = 692/100`
       with sub-critical `c_dead = 1/2` vs super-critical `c_lock = 1`).

HARD BOUNDARY (do not round up):
- Pure Rung-0 mathematics (`root := .mathematics`, `rung := 0`, zero `sorry`, zero `admit`,
  zero `native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only).
- Formalizes exact algebraic, order, Finset, interval, and modified-Bessel `clrDrift` laws
  under their stated mathematical hypotheses:
  * Theorem 2(a) & 4(b) assume an explicit antecedent-subject / trailing-value partition
    `P = P_subj ∪ P_val`; runtime identification of the trailing new-value cluster from
    token surprisal/frequency statistics on arbitrary natural-language revisions is empirical.
  * Theorem 2(b) & 4(b) model boundary completeness via a set `adjUnmatched c` and surprisal
    functional `h`; real BPE surprisal separation (`<= 6.75` vs `>= 9.65` nats) is empirical.
  * Theorem 4(c) proves exact scalar `clrDrift` contraction below `c* = 4 / r` and unique
    positive lock above `c* = 4 / r`; full multi-block LLM Q2/Q3 retrieval accuracy and GPU
    latency are established separately by audited receipts in `coherence-llm/results/`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.PersistentMemoryRevisionAndCoMentionLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.PersistentMemoryRevisionAndCoMentionLaws
open Filter Topology

noncomputable section

/-! ## Section 0 — Core Definitions -/

/-- Core-ownership predicate: block `b` genuinely owns at least one rare match to probe `P`
strictly inside its own un-haloed core token set `R_core b` (excluding pure halo shadows). -/
def IsCoreOwned {N : ℕ} {U : Type*} [DecidableEq U]
    (R_core : Fin N → Finset U) (P : Finset U) (b : Fin N) : Prop :=
  (R_core b ∩ P).Nonempty

/-- `v1.5.2` Subject-Isolated & Contiguous-Boundary-Complete acceptance predicate on a
partitioned revision `P_subj ∪ P_val`:
  1. `b` owns a nonempty core rare match inside the antecedent subject `P_subj`
     (eliminating trailing new-value literary echoes);
  2. `b` passes the Cross-Block Coupling Purity Law on the full probe `P_subj ∪ P_val`;
  3. every immediately adjacent unmatched rare/archive-absent boundary token in
     `adjUnmatched b` has unconditional surprisal strictly below `τ_ext`
     (eliminating partial-entity sub-span hijacks). -/
def PassesSubjectIsolatedLaw {N : ℕ} {U : Type*} [DecidableEq U]
    (R R_core : Fin N → Finset U)
    (P_subj P_val : Finset U)
    (adjUnmatched : Fin N → Finset U)
    (h : U → ℝ) (τ τ_ext : ℝ) (c : Fin N) : Prop :=
  IsCoreOwned R_core P_subj c ∧
  PassesPurityLaw R (P_subj ∪ P_val) τ c ∧
  ∀ t ∈ adjUnmatched c, h t < τ_ext

/-- Unclamped integer left endpoint `p - L` of a focus probe around `Q2` peak `p`. -/
def unclampedFocusLo (p L : ℤ) : ℤ := p - L

/-- Unclamped integer right endpoint `p + R` of a focus probe around `Q2` peak `p`. -/
def unclampedFocusHi (p R : ℤ) : ℤ := p + R

/-- Phase-B3 coherence-clamped left endpoint `max s_b (p - L)` (never crosses left trough `s_b`). -/
def clampedFocusLo (s_b p L : ℤ) : ℤ := max s_b (p - L)

/-- Phase-B3 coherence-clamped right endpoint `min e_b (p + R)` (never crosses right trough `e_b`). -/
def clampedFocusHi (e_b p R : ℤ) : ℤ := min e_b (p + R)

/-- Number of foreign tokens imported strictly left of coherence boundary `s_b`. -/
def leftSpillover (s_b lo : ℤ) : ℤ := max 0 (s_b - lo)

/-- Number of foreign tokens imported strictly right of coherence boundary `e_b`. -/
def rightSpillover (e_b hi : ℤ) : ℤ := max 0 (hi - e_b)

/-! ## Section 1 — Unconditional Modified-Bessel Slope Bound (`R₀(K) / K < 1 / 2`) -/

/-- For every `K > 0`, the von Mises order-parameter slope satisfies `R₀(K) / K < 1 / 2`
unconditionally (hence `R₀(K) < K / 2`). Proven from `Bessel.hasDerivAt_R0_zero`,
`Bessel.R0_zero`, and `R0_div_id_strictAntiOn Bessel.scha_sharp`. -/
theorem R0_div_id_lt_half {K : ℝ} (hK : 0 < K) : Foundation.Bessel.R0 K / K < 1 / 2 := by
  have hanti : StrictAntiOn (fun x : ℝ => Foundation.Bessel.R0 x / x) (Set.Ioi (0 : ℝ)) :=
    Foundation.Rung0.R0_div_id_strictAntiOn Foundation.Bessel.scha_sharp
  have hslope : Tendsto (slope Foundation.Bessel.R0 0) (𝓝[≠] (0 : ℝ)) (𝓝 (1 / 2 : ℝ)) :=
    hasDerivAt_iff_tendsto_slope.mp Foundation.Rung0.hasDerivAt_R0_zero
  have hlim_pos : Tendsto (fun x : ℝ => Foundation.Bessel.R0 x / x) (𝓝[>] (0 : ℝ)) (𝓝 (1 / 2 : ℝ)) := by
    have hle : (𝓝[>] (0 : ℝ)) ≤ (𝓝[≠] (0 : ℝ)) :=
      nhdsWithin_mono 0 (fun x (hx : 0 < x) => ne_of_gt hx)
    have hsub := hslope.mono_left hle
    refine hsub.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with x _
    simp [slope_def_field, Foundation.Rung0.R0_zero]
  have hhalf_lt : Foundation.Bessel.R0 K / K < Foundation.Bessel.R0 (K / 2) / (K / 2) :=
    hanti (Set.mem_Ioi.mpr (half_pos hK)) (Set.mem_Ioi.mpr hK) (half_lt_self hK)
  have hle_half : Foundation.Bessel.R0 (K / 2) / (K / 2) ≤ 1 / 2 := by
    refine ge_of_tendsto hlim_pos ?_
    filter_upwards [Ioo_mem_nhdsGT (half_pos hK)] with x hx
    exact le_of_lt (hanti (Set.mem_Ioi.mpr hx.1) (Set.mem_Ioi.mpr (half_pos hK)) hx.2)
  linarith

/-- Equivalent linear form: `Bessel.R0 K < K / 2` for every `K > 0`. -/
theorem R0_lt_half_id {K : ℝ} (hK : 0 < K) : Foundation.Bessel.R0 K < K / 2 := by
  have h := R0_div_id_lt_half hK
  rw [div_lt_iff₀ hK] at h
  linarith

/-! ## Section 2 — Failure Theorems (The Three `v1.5.1` Live Empirical Obstructions) -/

/-- **FAILURE THEOREM 1 — Seam-Halo Shadow Injection, `Q3` Self-Margin Collapse & Halo Clipping.**
Formalizes Failure Mode 1 observed on `16K dev t3/t4`, `16K conf t3/t4/t5`, and `65K conf t0..t3`:
1. **(a) Self-Margin Collapse (False Abstention):** Even when the true target `b*` (`s* > 0`)
   cleanly separates from its genuine structural sibling `b_sib` (`s_sib ≤ (1 - μ) * s*`, so
   `q3Margin s* s_sib ≥ μ > 0`), injecting a seam-halo shadow `b_sh` with score
   `s_sh ∈ ((1 - μ) * s*, s*]` elevates the runner-up to `max s_sh s_sib > (1 - μ) * s*` and
   collapses `q3Margin s* (max s_sh s_sib) < μ` strictly, forcing false abstention.
2. **(b) Shadow Mis-Selection (Wrong-Block Cooling):** Whenever `s* < s_sh`, the phantom shadow
   strictly outranks the true contradicted block `b*` (as on `65K conf t0`, cooling `368` instead
   of `693`).
3. **(c) Halo-Clipping Degradation:** When injecting adjacent shadow `b_sh` clips `b*`'s seam
   halo and removes positive score mass `h ∈ (0, s*)`, `b*`'s score drops strictly (`s* - h < s*`)
   and its margin against any positive sibling `s_sib > 0` drops strictly
   (`q3Margin (s* - h) s_sib < q3Margin s* s_sib`). -/
theorem seam_halo_shadow_injection_and_q3_margin_collapse_failure :
    -- (a) Self-margin collapse -> false abstention despite true margin >= mu
    (∀ (sStar sSib sSh μ : ℝ),
      0 < sStar → 0 < μ →
      sSib ≤ (1 - μ) * sStar →
      (1 - μ) * sStar < sSh → sSh ≤ sStar →
      μ ≤ q3Margin sStar sSib ∧
      q3Margin sStar (max sSh sSib) < μ ∧
      q3Margin sStar (max sSh sSib) < q3Margin sStar sSib)
    ∧
    -- (b) Shadow mis-selection when sSh > sStar
    (∀ (sStar sSh : ℝ), sStar < sSh → max sStar sSh = sSh ∧ sStar < max sStar sSh)
    ∧
    -- (c) Halo-clipping score and margin loss
    (∀ (sStar sSib h : ℝ),
      0 < sStar → 0 < sSib → 0 < h → h < sStar →
      sStar - h < sStar ∧
      q3Margin (sStar - h) sSib < q3Margin sStar sSib) := by
  refine ⟨?_, ?_, ?_⟩
  · intro sStar sSib sSh μ hsStar _hμ hSib hSh_lo _hSh_hi
    have hsne : sStar ≠ 0 := ne_of_gt hsStar
    have htrue : μ ≤ q3Margin sStar sSib := by
      unfold q3Margin
      rw [if_neg hsne, le_div_iff₀ hsStar]
      linarith
    have hmax_gt : (1 - μ) * sStar < max sSh sSib := lt_of_lt_of_le hSh_lo (le_max_left _ _)
    have hobs : q3Margin sStar (max sSh sSib) < μ := by
      unfold q3Margin
      rw [if_neg hsne, div_lt_iff₀ hsStar]
      linarith
    exact ⟨htrue, hobs, lt_of_lt_of_le hobs htrue⟩
  · intro sStar sSh hlt
    exact ⟨max_eq_right (le_of_lt hlt), by rw [max_eq_right (le_of_lt hlt)]; exact hlt⟩
  · intro sStar sSib h hsStar hsSib hh hlt
    have hsne : sStar ≠ 0 := ne_of_gt hsStar
    have hsub_pos : 0 < sStar - h := sub_pos.mpr hlt
    have hsub_ne : sStar - h ≠ 0 := ne_of_gt hsub_pos
    refine ⟨by linarith, ?_⟩
    unfold q3Margin
    rw [if_neg hsub_ne, if_neg hsne, div_lt_div_iff₀ hsub_pos hsStar]
    nlinarith

/-- **FAILURE THEOREM 2 — Unpartitioned Trailing New-Value Echo & Partial-Entity Sub-Span Hijack.**
Formalizes Failure Modes 2 & 3 observed on `16K dev t4` (`Orkney Tide Station → Cadiz`, `blk 311`)
and `16K dev t5` (`Shetland Radio Mast → Faro`, `blk 465`):
1. **(a) Unpartitioned Trailing New-Value Echo:** On a partitioned revision `P = P_subj ∪ P_val`
   (`Disjoint P_subj P_val`), any unpartitioned purity matcher (`PassesPurityLaw R P τ`) accepts
   a literary passage `b_lit` with ZERO subject overlap (`R b_lit ∩ P_subj = ∅`) whenever
   `(R b_lit ∩ P_val).Nonempty` and no other block is a twin-template subsumer on `P`.
2. **(b) Existential Partial-Entity Sub-Span Hijack:** On a compound entity `E = E_pref ∪ E_ext`
   (`Disjoint E_pref E_ext`), any unguarded purity matcher (`PassesPurityLaw R E τ`) accepts a
   distinct partial-prefix passage `c` with `R c ∩ E = E_pref` (`R c ∩ E_ext = ∅`) even when
   every unmatched extension token `t ∈ E_ext` carries entity-level surprisal `τ_ext ≤ h t`. -/
theorem trailing_value_echo_and_partial_entity_hijack_failure
    {N : ℕ} {U : Type*} [DecidableEq U] :
    -- (a) Literary trailing-value echo passes unpartitioned PassesPurityLaw despite zero subject match
    (∀ (R : Fin N → Finset U) (P_subj P_val : Finset U) (τ : ℝ) (b_lit : Fin N),
      R b_lit ∩ P_subj = ∅ →
      (R b_lit ∩ P_val).Nonempty →
      (∀ b : Fin N, ¬ IsTwinTemplateSubsumer R (P_subj ∪ P_val) τ b_lit b) →
      PassesPurityLaw R (P_subj ∪ P_val) τ b_lit)
    ∧
    -- (b) Partial-entity sub-span hijack passes unguarded PassesPurityLaw despite unmatched high-nll extension
    (∀ (R : Fin N → Finset U) (E_pref E_ext : Finset U) (h : U → ℝ) (τ τ_ext : ℝ) (c : Fin N),
      E_pref.Nonempty →
      E_ext.Nonempty →
      R c ∩ E_pref = E_pref →
      R c ∩ E_ext = ∅ →
      (∀ t ∈ E_ext, τ_ext ≤ h t) →
      (∀ b : Fin N, ¬ IsTwinTemplateSubsumer R (E_pref ∪ E_ext) τ c b) →
      PassesPurityLaw R (E_pref ∪ E_ext) τ c ∧ (R c ∩ E_ext = ∅)) := by
  constructor
  · intro R P_subj P_val τ b_lit _hzero hval hnosub
    refine ⟨?_, hnosub⟩
    obtain ⟨x, hx⟩ := hval
    have hx' := Finset.mem_inter.mp hx
    exact ⟨x, Finset.mem_inter.mpr ⟨hx'.1, Finset.mem_union_right P_subj hx'.2⟩⟩
  · intro R E_pref E_ext _h τ _τ_ext c hpref_ne _hext_ne hmatch_pref hmiss_ext _hnll hnosub
    refine ⟨⟨?_, hnosub⟩, hmiss_ext⟩
    obtain ⟨x, hx⟩ := hpref_ne
    have hxc : x ∈ R c := by
      have : x ∈ R c ∩ E_pref := by rwa [hmatch_pref]
      exact (Finset.mem_inter.mp this).1
    exact ⟨x, Finset.mem_inter.mpr ⟨hxc, Finset.mem_union_left E_ext hx⟩⟩

/-- **FAILURE THEOREM 3 — Unclamped Focus-Window Spillover & Twin-Template `Q2` Capture.**
Formalizes the Wave-2/3 multi-hop provenance failure uncovered on `16K dev t0` (`blk 91 → blk 90`
`'Karatáev'` spillover + twin-template `blk 331` vs entity bridge `blk 171`):
1. **(a) Unclamped Focus-Window Boundary Spillover:** For a coherence-snapped block span `[s_b, e_b)`
   and anchor `p ∈ [s_b, e_b)`:
   - whenever `p < s_b + L`, `unclampedFocusLo p L < s_b` and `0 < leftSpillover s_b (unclampedFocusLo p L)`;
   - whenever `e_b < p + R`, `e_b < unclampedFocusHi p R` and `0 < rightSpillover e_b (unclampedFocusHi p R)`.
2. **(b) Twin-Template `Q2` Capture & Provenance Severance:** Whenever a twin-template sibling
   scores `s_tpl > 0` and the true outgoing entity bridge scores
   `s_ent ∈ ((1 - μ_wide) * s_tpl, (1 - μ_tight) * s_tpl]` (`0 < μ_tight < μ_wide < 1`), the
   margin satisfies `μ_tight ≤ q3Margin s_tpl s_ent < μ_wide`: a tight single-branch cutoff
   (`< μ_tight`) excludes `b_ent` (picking only `b_tpl`), severing provenance (`b_ent ∉ S_prov →
   S_prov ∩ {b_ent} = ∅`). -/
theorem unclamped_focus_spillover_and_template_capture_failure :
    -- (a) Unclamped focus window crosses left/right coherence boundaries
    (∀ (s_b e_b p L R : ℤ),
      (p < s_b + L →
        unclampedFocusLo p L < s_b ∧
        leftSpillover s_b (unclampedFocusLo p L) = s_b - (p - L) ∧
        0 < leftSpillover s_b (unclampedFocusLo p L)) ∧
      (e_b < p + R →
        e_b < unclampedFocusHi p R ∧
        rightSpillover e_b (unclampedFocusHi p R) = (p + R) - e_b ∧
        0 < rightSpillover e_b (unclampedFocusHi p R)))
    ∧
    -- (b) Twin-template Q2 capture under tight branch cutoff & provenance severance
    (∀ (s_tpl s_ent μ_tight μ_wide : ℝ),
      0 < s_tpl → 0 < μ_tight → μ_tight < μ_wide →
      (1 - μ_wide) * s_tpl < s_ent → s_ent ≤ (1 - μ_tight) * s_tpl →
      μ_tight ≤ q3Margin s_tpl s_ent ∧ q3Margin s_tpl s_ent < μ_wide)
    ∧
    (∀ {N : ℕ} (S_prov : Finset (Fin N)) (b_ent : Fin N),
      b_ent ∉ S_prov → S_prov ∩ {b_ent} = ∅) := by
  refine ⟨?_, ?_, ?_⟩
  · intro s_b e_b p L R
    constructor
    · intro hlt
      unfold unclampedFocusLo leftSpillover
      have hpos : 0 < s_b - (p - L) := by omega
      have hmax : max 0 (s_b - (p - L)) = s_b - (p - L) := max_eq_right (le_of_lt hpos)
      exact ⟨by omega, hmax, by rw [hmax]; exact hpos⟩
    · intro hgt
      unfold unclampedFocusHi rightSpillover
      have hpos : 0 < (p + R) - e_b := by omega
      have hmax : max 0 ((p + R) - e_b) = (p + R) - e_b := max_eq_right (le_of_lt hpos)
      exact ⟨by omega, hmax, by rw [hmax]; exact hpos⟩
  · intro s_tpl s_ent μ_tight μ_wide hs _hmt _hmw hlo hhi
    have hsne : s_tpl ≠ 0 := ne_of_gt hs
    unfold q3Margin
    rw [if_neg hsne, le_div_iff₀ hs, div_lt_iff₀ hs]
    constructor <;> linarith
  · intro N S_prov b_ent hnot
    ext x
    simp only [Finset.mem_inter, Finset.mem_singleton, Finset.notMem_empty, iff_false, not_and]
    intro hx heq
    subst heq
    exact hnot hx

/-! ## Section 3 — Success Theorem (The `v1.5.2` Pure-Geometry Recovery & Living `CLR` Bifurcation Law) -/

/-- **SUCCESS THEOREM 4 — Core-Owned Shadow Elimination, Subject-Isolated Completeness,
Coherence-Clamped Focus Window & Unconditional Living `CLR` Cavity Bifurcation (`c* = 4 / r`).**
Proves ALL FOUR interlocking `v1.5.2` recovery guarantees:
- **(a) Core-Ownership Shadow Elimination:** Every pure halo shadow (`R_core b_sh ∩ P = ∅`) fails
  `IsCoreOwned`, every core/seam owner (`(R_core b ∩ P).Nonempty`) passes `IsCoreOwned`, and on
  the shadow-free pair `{b*, b_sib}` with `s_sib ≤ (1 - μ) * s*` (`μ > 0, s* > 0`), the exact
  margin `q3Margin s* s_sib ≥ μ` and strict owner ranking `s_sib < s*` are restored.
- **(b) Subject-Isolated Completeness Law:** `PassesSubjectIsolatedLaw`
  1. strictly REJECTS every trailing new-value literary echo (`R_core b_lit ∩ P_subj = ∅`);
  2. strictly REJECTS every partial-entity hijack (`∃ t ∈ adjUnmatched c, τ_ext ≤ h t`);
  3. strictly ACCEPTS every genuine complete-subject contradiction (`IsCoreOwned R_core P_subj b*`,
     `PassesPurityLaw R (P_subj ∪ P_val) τ b*`, and `∀ t ∈ adjUnmatched b*, h t < τ_ext`).
- **(c) Coherence-Clamped Focus Window & Two-Branch Cavity Entry:** For `s_b ≤ p < e_b` and
  `0 ≤ L`, `0 < R`, the clamped interval `[clampedFocusLo s_b p L, clampedFocusHi e_b p R)`
  satisfies `s_b ≤ lo ≤ p < hi ≤ e_b` with IDENTICALLY ZERO left/right spillover
  (`leftSpillover = 0 ∧ rightSpillover = 0`), while the widened branch gate `< μ_wide` admits
  the outgoing entity bridge alongside a twin-template sibling.
- **(d) Unconditional Living `CLR` Cavity Bifurcation (`c* = 4 / r`, `dK/dt ≠ 0`):**
  Directly from `Foundation.Rung0.clrDrift` and `R0_div_id_lt_half` (`Bessel.scha_sharp`):
  1. **Sub-critical dead-end contraction:** For ANY `η > 0, r > 0, K > 0`, and ANY sub-critical
     alignment `0 ≤ c_dead` with `c_dead * r ≤ 4`, `clrDrift η r c_dead K < 0` unconditionally
     (dead-end twin templates melt strictly toward `0`), and for `0 < dt` with `2 * η * dt / r < 1`,
     `0 < clrEulerStep η r c_dead dt K < K`.
  2. **Super-critical cavity lock:** For ANY `η > 0, r > 0` and ANY super-critical alignment
     `c_lock` with `4 < c_lock * r`, there exists a UNIQUE strictly positive equilibrium `K* > 0`
     with `clrDrift η r c_lock K* = 0`, AND for EVERY `0 < K < K*`, `clrDrift η r c_lock K > 0`
     and (`0 < dt`) `K < clrEulerStep η r c_lock dt K` (locking the answer-bearing bridge `b_ent`
     into provenance), while subsequent `c = 0` revision cooling yields `clrDrift η r 0 K < 0`. -/
theorem core_owned_shadow_free_subject_isolated_wavefront_recovery_law
    {N : ℕ} {U : Type*} [DecidableEq U] :
    -- (a) Core-ownership shadow elimination & Q3 margin restoration
    (∀ (R_core : Fin N → Finset U) (P : Finset U) (b_sh bStar : Fin N),
      R_core b_sh ∩ P = ∅ →
      (R_core bStar ∩ P).Nonempty →
      ¬ IsCoreOwned R_core P b_sh ∧ IsCoreOwned R_core P bStar)
    ∧
    (∀ (sStar sSib μ : ℝ),
      0 < sStar → 0 < μ → sSib ≤ (1 - μ) * sStar →
      sSib < sStar ∧ μ ≤ q3Margin sStar sSib)
    ∧
    -- (b) Subject-isolated completeness: rejects value echoes & partial hijacks, accepts complete subjects
    (∀ (R R_core : Fin N → Finset U) (P_subj P_val : Finset U)
       (adjUnmatched : Fin N → Finset U) (h : U → ℝ) (τ τ_ext : ℝ),
      (∀ b_lit : Fin N, R_core b_lit ∩ P_subj = ∅ →
        ¬ PassesSubjectIsolatedLaw R R_core P_subj P_val adjUnmatched h τ τ_ext b_lit) ∧
      (∀ c : Fin N, (∃ t ∈ adjUnmatched c, τ_ext ≤ h t) →
        ¬ PassesSubjectIsolatedLaw R R_core P_subj P_val adjUnmatched h τ τ_ext c) ∧
      (∀ bStar : Fin N,
        (R_core bStar ∩ P_subj).Nonempty →
        PassesPurityLaw R (P_subj ∪ P_val) τ bStar →
        (∀ t ∈ adjUnmatched bStar, h t < τ_ext) →
        PassesSubjectIsolatedLaw R R_core P_subj P_val adjUnmatched h τ τ_ext bStar))
    ∧
    -- (c) Coherence-clamped focus window: zero cross-boundary spillover & anchor preservation
    (∀ (s_b e_b p L R : ℤ),
      s_b ≤ p → p < e_b → 0 ≤ L → 0 < R →
      s_b ≤ clampedFocusLo s_b p L ∧
      clampedFocusLo s_b p L ≤ p ∧
      p < clampedFocusHi e_b p R ∧
      clampedFocusHi e_b p R ≤ e_b ∧
      leftSpillover s_b (clampedFocusLo s_b p L) = 0 ∧
      rightSpillover e_b (clampedFocusHi e_b p R) = 0)
    ∧
    -- (d) Unconditional Living CLR cavity bifurcation at c* = 4 / r (via Bessel.scha_sharp)
    (∀ (η r c_dead dt K : ℝ),
      0 < η → 0 < r → 0 < K → 0 ≤ c_dead → c_dead * r ≤ 4 →
      clrDrift η r c_dead K < 0 ∧
      (0 < dt → 2 * η * dt / r < 1 →
        0 < clrEulerStep η r c_dead dt K ∧ clrEulerStep η r c_dead dt K < K))
    ∧
    (∀ (η r c_lock : ℝ),
      0 < η → 0 < r → 4 < c_lock * r →
      ∃! K_star : ℝ, 0 < K_star ∧ clrDrift η r c_lock K_star = 0 ∧
        (∀ K dt : ℝ, 0 < K → K < K_star → 0 < dt →
          0 < clrDrift η r c_lock K ∧ K < clrEulerStep η r c_lock dt K)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (a1)
    intro R_core P b_sh bStar hsh hown
    unfold IsCoreOwned
    refine ⟨?_, hown⟩
    rw [hsh]
    exact Finset.not_nonempty_empty
  · -- (a2)
    intro sStar sSib μ hsStar hμ hSib
    have hsne : sStar ≠ 0 := ne_of_gt hsStar
    refine ⟨by nlinarith, ?_⟩
    unfold q3Margin
    rw [if_neg hsne, le_div_iff₀ hsStar]
    linarith
  · -- (b)
    intro R R_core P_subj P_val adjUnmatched h τ τ_ext
    refine ⟨?_, ?_, ?_⟩
    · intro b_lit hzero hpass
      have hcore := hpass.1
      unfold IsCoreOwned at hcore
      rw [hzero] at hcore
      exact Finset.not_nonempty_empty hcore
    · intro c ⟨t, ht, hge⟩ hpass
      exact not_lt_of_ge hge (hpass.2.2 t ht)
    · intro bStar hcore hpurity hbound
      exact ⟨hcore, hpurity, hbound⟩
  · -- (c)
    intro s_b e_b p L R hsp hpe hL hR
    unfold clampedFocusLo clampedFocusHi leftSpillover rightSpillover
    refine ⟨le_max_left _ _, ?_, ?_, min_le_left _ _, ?_, ?_⟩
    · exact max_le hsp (by omega)
    · exact lt_min hpe (by omega)
    · have hle : s_b - max s_b (p - L) ≤ 0 := by
        have := le_max_left s_b (p - L)
        omega
      exact max_eq_left hle
    · have hle : min e_b (p + R) - e_b ≤ 0 := by
        have := min_le_left e_b (p + R)
        omega
      exact max_eq_left hle
  · -- (d1) Sub-critical dead-end contraction: c_dead * r ≤ 4 -> clrDrift < 0 unconditionally!
    intro η r c_dead dt K hη hr hK hc0 hcr
    have hR0_pos : 0 < Foundation.Bessel.R0 K :=
      div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K)
    have hR0_lt : Foundation.Bessel.R0 K < K / 2 := R0_lt_half_id hK
    have hcR_lt : c_dead * Foundation.Bessel.R0 K < 2 * K / r := by
      by_cases hcz : c_dead = 0
      · rw [hcz, zero_mul]
        exact div_pos (mul_pos two_pos hK) hr
      · have hcpos : 0 < c_dead := lt_of_le_of_ne hc0 (Ne.symm hcz)
        have h1 : c_dead * Foundation.Bessel.R0 K < c_dead * (K / 2) :=
          mul_lt_mul_of_pos_left hR0_lt hcpos
        have h2 : c_dead * (K / 2) ≤ 2 * K / r := by
          rw [le_div_iff₀ hr]
          nlinarith
        exact lt_of_lt_of_le h1 h2
    have hdrv_neg : clrDrift η r c_dead K < 0 := by
      unfold clrDrift
      exact mul_neg_of_pos_of_neg hη (sub_neg.mpr hcR_lt)
    refine ⟨hdrv_neg, ?_⟩
    intro hdt hstep
    unfold clrEulerStep
    refine ⟨?_, by nlinarith⟩
    have hlow : -(2 * η * K / r) ≤ clrDrift η r c_dead K := by
      unfold clrDrift
      have hterm : 0 ≤ η * (c_dead * Foundation.Bessel.R0 K) :=
        mul_nonneg (le_of_lt hη) (mul_nonneg hc0 (le_of_lt hR0_pos))
      linarith [show η * (c_dead * Foundation.Bessel.R0 K - 2 * K / r) =
        η * (c_dead * Foundation.Bessel.R0 K) - 2 * η * K / r by ring]
    have hlin : K + dt * -(2 * η * K / r) = (1 - 2 * η * dt / r) * K := by ring
    have hpos_low : 0 < (1 - 2 * η * dt / r) * K := mul_pos (by linarith) hK
    have hdt_low : dt * -(2 * η * K / r) ≤ dt * clrDrift η r c_dead K :=
      mul_le_mul_of_nonneg_left hlow (le_of_lt hdt)
    linarith
  · -- (d2) Super-critical cavity lock: 4 < c_lock * r -> unique K* > 0 and positive drift on (0, K*)!
    intro η r c_lock hη hr hcr
    have hc_eff : 2 < c_lock * r / 2 := by linarith
    have hc_pos : 0 < c_lock := by nlinarith
    obtain ⟨K_star, ⟨hKs_pos, hKs_eq⟩, hKs_uniq⟩ :=
      Foundation.Bessel.scha_fixed_point_existsUnique_uncond hc_eff
    have hdrift_eq : ∀ K : ℝ, clrDrift η r c_lock K = 0 ↔ K = (c_lock * r / 2) * Foundation.Bessel.R0 K := by
      intro K
      unfold clrDrift
      have hηne : η ≠ 0 := ne_of_gt hη
      have hrne : r ≠ 0 := ne_of_gt hr
      constructor
      · intro h0
        have hsub : c_lock * Foundation.Bessel.R0 K - 2 * K / r = 0 :=
          (mul_eq_zero.mp h0).resolve_left hηne
        have h2 : 2 * K / r = c_lock * Foundation.Bessel.R0 K := by linarith
        field_simp [hrne] at h2 ⊢
        linarith
      · intro hfix
        apply mul_eq_zero_of_right
        field_simp [hrne] at hfix ⊢
        linarith
    refine ⟨K_star, ⟨hKs_pos, (hdrift_eq K_star).mpr hKs_eq, ?_⟩, ?_⟩
    · intro K dt hK hlt hdt
      have hanti : StrictAntiOn (fun x : ℝ => Foundation.Bessel.R0 x / x) (Set.Ioi (0 : ℝ)) :=
        Foundation.Rung0.R0_div_id_strictAntiOn Foundation.Bessel.scha_sharp
      have hgt : Foundation.Bessel.R0 K_star / K_star < Foundation.Bessel.R0 K / K :=
        hanti (Set.mem_Ioi.mpr hK) (Set.mem_Ioi.mpr hKs_pos) hlt
      have hval_star : Foundation.Bessel.R0 K_star / K_star = 2 / (c_lock * r) := by
        have hcr_ne : c_lock * r ≠ 0 := ne_of_gt (mul_pos hc_pos hr)
        have hKs_ne : K_star ≠ 0 := ne_of_gt hKs_pos
        rw [div_eq_div_iff hKs_ne hcr_ne]
        linarith
      rw [hval_star, div_lt_div_iff₀ (mul_pos hc_pos hr) hK] at hgt
      have hdrv_pos : 0 < clrDrift η r c_lock K := by
        unfold clrDrift
        apply mul_pos hη
        rw [sub_pos, div_lt_iff₀ hr]
        nlinarith
      exact ⟨hdrv_pos, by unfold clrEulerStep; nlinarith⟩
    · rintro K ⟨hKpos, hK0, _⟩
      exact hKs_uniq K ⟨hKpos, (hdrift_eq K).mp hK0⟩

/-! ## Section 4 — Concrete Non-Vacuity Witness (Literal `v1.5.2` Empirical Regimes) -/

/-- **THEOREM 5 — Concrete Non-Vacuity Witness for `v1.5.2` Failure & Recovery Laws.**
Kernel-checks explicit finite witnesses matching every measured `Qwen2.5-3B-Instruct` regime:
1. **Shadow Collapse vs Core-Owned Restoration (`μ = 12/100`):** `s* = 1`, `s_sib = 4/5` gives
   true margin `1/5 = 0.20 ≥ 0.12`, while shadow `s_sh = 95/100` collapses observed margin to
   `1/20 = 0.05 < 0.12`, and shadow `s_sh = 11/10 > 1` mis-selects the neighbor.
2. **Trailing Value Echo (`Orkney → Cadiz`) & Partial-Entity Hijack (`Shetland Radio Mast`):**
   - On `P_subj = {0, 1}`, `P_val = {2, 3}`, literary echo `b_lit` matching `{2, 3}` passes
     unpartitioned `PassesPurityLaw` but FAILS `PassesSubjectIsolatedLaw`;
   - On `Shetland` (`{0, 1}`) with unmatched adjacent `'Radio'` (`h = 965/100 ≥ 75/10`),
     partial hijack passes unguarded `PassesPurityLaw` but FAILS `PassesSubjectIsolatedLaw`;
   - Real complete subject (`Bellweather Observatory`, adjacent `' has'` `h = 485/100 < 75/10`)
     PASSES `PassesSubjectIsolatedLaw`.
3. **Coherence-Clamped Focus Window & Twin-Template Cavity Bifurcation (`16K dev t0`):**
   - On `[s_b, e_b) = [2916, 2948)`, anchor `p = 2921`, `L = 14`, `R = 18`:
     unclamped left `2907 < 2916` imports `9` foreign tokens (`Karatáev`), whereas clamped
     `[2916, 2939)` stays inside `[2916, 2948)` with `0` spillover;
   - Twin template `s_tpl = 4` vs entity bridge `s_ent = 5/2`: margin `3/8 = 0.375` fails tight
     `0.35` gate (`k_pick = 1`) but enters the cavity under widened `0.55` gate (`3/8 < 55/100`);
   - Literal runtime living `CLR` (`η = 65/100`, `r = 692/100`, `dt = 1`, `K = 1`):
     sub-critical dead-end `c_dead = 1/2` (`c_dead * r = 346/100 ≤ 4`) strictly contracts
     (`clrDrift < 0`, `0 < K' < 1`), while super-critical bridge `c_lock = 1` (`c_lock * r = 692/100 > 4`)
     possesses a unique positive attractor `K* > 0` with `clrDrift = 0` and positive ascent on `(0, K*)`. -/
theorem persistent_memory_v152_concrete_nonvacuity_witness :
    -- 1. Shadow collapse & mis-selection vs core-owned restoration (μ = 12/100)
    ((12 / 100 : ℝ) ≤ q3Margin 1 (4 / 5 : ℝ) ∧
     q3Margin 1 (max (95 / 100 : ℝ) (4 / 5 : ℝ)) < (12 / 100 : ℝ) ∧
     (1 : ℝ) < max (1 : ℝ) (11 / 10 : ℝ) ∧
     q3Margin (1 - 1 / 10 : ℝ) (4 / 5 : ℝ) < q3Margin 1 (4 / 5 : ℝ))
    ∧
    -- 2. Value echo & partial-entity hijack rejected vs real complete entity accepted
    (let P_subj : Finset ℕ := {0, 1}
     let P_val : Finset ℕ := {2, 3}
     let R : Fin 3 → Finset ℕ := fun b =>
       if b = 0 then {0, 1, 10}          -- real complete subject (Bellweather Observatory)
       else if b = 1 then {2, 3, 20}     -- literary trailing-value echo (Cadiz)
       else {0, 1, 30}                   -- partial-entity sub-span hijack (Shetland)
     let adj : Fin 3 → Finset ℕ := fun b =>
       if b = 0 then {40}                -- adjacent ' has' (4.85 nats)
       else if b = 1 then ∅
       else {50}                         -- adjacent unmatched ' Radio' (9.65 nats)
     let h : ℕ → ℝ := fun t => if t = 40 then (485 / 100 : ℝ) else if t = 50 then (965 / 100 : ℝ) else 0
     PassesPurityLaw R (P_subj ∪ P_val) (2 / 3 : ℝ) 1 ∧
     ¬ PassesSubjectIsolatedLaw R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ) 1 ∧
     PassesPurityLaw R (P_subj ∪ P_val) (2 / 3 : ℝ) 2 ∧
     ¬ PassesSubjectIsolatedLaw R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ) 2 ∧
     PassesSubjectIsolatedLaw R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ) 0)
    ∧
    -- 3. Clamped focus window ([2916, 2948), p=2921, L=14, R=18) & twin-template vs bridge margin
    (unclampedFocusLo 2921 14 = 2907 ∧
     leftSpillover 2916 (unclampedFocusLo 2921 14) = 9 ∧
     clampedFocusLo 2916 2921 14 = 2916 ∧
     clampedFocusHi 2948 2921 18 = 2939 ∧
     leftSpillover 2916 (clampedFocusLo 2916 2921 14) = 0 ∧
     rightSpillover 2948 (clampedFocusHi 2948 2921 18) = 0 ∧
     (35 / 100 : ℝ) ≤ q3Margin 4 (5 / 2 : ℝ) ∧
     q3Margin 4 (5 / 2 : ℝ) < (55 / 100 : ℝ))
    ∧
    -- 4. Runtime-parameter living CLR cavity bifurcation (η = 65/100, r = 692/100, c* = 4/6.92)
    (clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) (1 / 2 : ℝ) 1 < 0 ∧
     0 < clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) (1 / 2 : ℝ) 1 1 ∧
     clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) (1 / 2 : ℝ) 1 1 < 1 ∧
     ∃! K_star : ℝ, 0 < K_star ∧ clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) 1 K_star = 0 ∧
       (∀ K dt : ℝ, 0 < K → K < K_star → 0 < dt →
         0 < clrDrift (65 / 100 : ℝ) (692 / 100 : ℝ) 1 K ∧
         K < clrEulerStep (65 / 100 : ℝ) (692 / 100 : ℝ) 1 dt K)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- 1
    have h1a := seam_halo_shadow_injection_and_q3_margin_collapse_failure.1
      (1 : ℝ) (4 / 5 : ℝ) (95 / 100 : ℝ) (12 / 100 : ℝ)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    have h1b := seam_halo_shadow_injection_and_q3_margin_collapse_failure.2.1
      (1 : ℝ) (11 / 10 : ℝ) (by norm_num)
    have h1c := seam_halo_shadow_injection_and_q3_margin_collapse_failure.2.2
      (1 : ℝ) (4 / 5 : ℝ) (1 / 10 : ℝ) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    exact ⟨h1a.1, h1a.2.1, h1b.2, h1c.2⟩
  · -- 2
    let P_subj : Finset ℕ := {0, 1}
    let P_val : Finset ℕ := {2, 3}
    let R : Fin 3 → Finset ℕ := fun b =>
      if b = 0 then {0, 1, 10}
      else if b = 1 then {2, 3, 20}
      else {0, 1, 30}
    let adj : Fin 3 → Finset ℕ := fun b =>
      if b = 0 then {40}
      else if b = 1 then ∅
      else {50}
    let h : ℕ → ℝ := fun t => if t = 40 then (485 / 100 : ℝ) else if t = 50 then (965 / 100 : ℝ) else 0
    have hnosub1 : ∀ b : Fin 3, ¬ IsTwinTemplateSubsumer R (P_subj ∪ P_val) (2 / 3 : ℝ) 1 b := by
      intro b hsub
      fin_cases b
      · have h0 : R 1 ∩ (P_subj ∪ P_val) ⊆ R 0 ∩ (P_subj ∪ P_val) := hsub.2.1
        have hmem : (2 : ℕ) ∈ R 1 ∩ (P_subj ∪ P_val) := by decide
        have : (2 : ℕ) ∈ R 0 ∩ (P_subj ∪ P_val) := h0 hmem
        revert this; decide
      · exact hsub.1 rfl
      · have h2 : R 1 ∩ (P_subj ∪ P_val) ⊆ R 2 ∩ (P_subj ∪ P_val) := hsub.2.1
        have hmem : (2 : ℕ) ∈ R 1 ∩ (P_subj ∪ P_val) := by decide
        have : (2 : ℕ) ∈ R 2 ∩ (P_subj ∪ P_val) := h2 hmem
        revert this; decide
    have hpi02 : couplingPurity R (P_subj ∪ P_val) 0 2 = 1 := by
      have hin : (sharedInProbe R (P_subj ∪ P_val) 0 2).card = 2 := by decide
      have hout : (sharedOutProbe R (P_subj ∪ P_val) 0 2).card = 0 := by decide
      unfold couplingPurity; dsimp only; rw [hin, hout]; norm_num
    have hpi20 : couplingPurity R (P_subj ∪ P_val) 2 0 = 1 := by
      have hin : (sharedInProbe R (P_subj ∪ P_val) 2 0).card = 2 := by decide
      have hout : (sharedOutProbe R (P_subj ∪ P_val) 2 0).card = 0 := by decide
      unfold couplingPurity; dsimp only; rw [hin, hout]; norm_num
    have hnosub0 : ∀ b : Fin 3, ¬ IsTwinTemplateSubsumer R (P_subj ∪ P_val) (2 / 3 : ℝ) 0 b := by
      intro b hsub
      fin_cases b
      · exact hsub.1 rfl
      · have h1 : R 0 ∩ (P_subj ∪ P_val) ⊆ R 1 ∩ (P_subj ∪ P_val) := hsub.2.1
        have hmem : (0 : ℕ) ∈ R 0 ∩ (P_subj ∪ P_val) := by decide
        have : (0 : ℕ) ∈ R 1 ∩ (P_subj ∪ P_val) := h1 hmem
        revert this; decide
      · have hlt : couplingPurity R (P_subj ∪ P_val) 0 2 < 2 / 3 := hsub.2.2
        rw [hpi02] at hlt; linarith
    have hnosub2 : ∀ b : Fin 3, ¬ IsTwinTemplateSubsumer R (P_subj ∪ P_val) (2 / 3 : ℝ) 2 b := by
      intro b hsub
      fin_cases b
      · have hlt : couplingPurity R (P_subj ∪ P_val) 2 0 < 2 / 3 := hsub.2.2
        rw [hpi20] at hlt; linarith
      · have h1 : R 2 ∩ (P_subj ∪ P_val) ⊆ R 1 ∩ (P_subj ∪ P_val) := hsub.2.1
        have hmem : (0 : ℕ) ∈ R 2 ∩ (P_subj ∪ P_val) := by decide
        have : (0 : ℕ) ∈ R 1 ∩ (P_subj ∪ P_val) := h1 hmem
        revert this; decide
      · exact hsub.1 rfl
    have hp1 : PassesPurityLaw R (P_subj ∪ P_val) (2 / 3 : ℝ) 1 :=
      trailing_value_echo_and_partial_entity_hijack_failure.1 R P_subj P_val (2 / 3 : ℝ) 1
        (by decide) (by decide) hnosub1
    have hrej1 : ¬ PassesSubjectIsolatedLaw R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ) 1 :=
      (core_owned_shadow_free_subject_isolated_wavefront_recovery_law.2.2.1
        R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ)).1 1 (by decide)
    have hp2 : PassesPurityLaw R (P_subj ∪ P_val) (2 / 3 : ℝ) 2 := ⟨by decide, hnosub2⟩
    have hrej2 : ¬ PassesSubjectIsolatedLaw R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ) 2 :=
      (core_owned_shadow_free_subject_isolated_wavefront_recovery_law.2.2.1
        R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ)).2.1 2
        ⟨50, by decide, by dsimp only [h]; norm_num⟩
    have hacc0 : PassesSubjectIsolatedLaw R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ) 0 :=
      (core_owned_shadow_free_subject_isolated_wavefront_recovery_law.2.2.1
        R R P_subj P_val adj h (2 / 3 : ℝ) (75 / 10 : ℝ)).2.2 0
        (by decide) ⟨by decide, hnosub0⟩
        (fun t ht => by
          have ht40 : t = 40 := by
            have : t ∈ ({40} : Finset ℕ) := by simpa [adj] using ht
            exact Finset.mem_singleton.mp this
          subst ht40; dsimp only [h]; norm_num)
    exact ⟨hp1, hrej1, hp2, hrej2, hacc0⟩
  · -- 3
    have hcap := unclamped_focus_spillover_and_template_capture_failure.2.1
      (4 : ℝ) (5 / 2 : ℝ) (35 / 100 : ℝ) (55 / 100 : ℝ)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    refine ⟨by decide, by decide, by decide, by decide, by decide, by decide, hcap.1, hcap.2⟩
  · -- 4
    have hdead := (core_owned_shadow_free_subject_isolated_wavefront_recovery_law (N := 1) (U := ℕ)).2.2.2.2.1
      (65 / 100 : ℝ) (692 / 100 : ℝ) (1 / 2 : ℝ) 1 1
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    have hdead_step := hdead.2 (by norm_num) (by norm_num)
    have hlock := (core_owned_shadow_free_subject_isolated_wavefront_recovery_law (N := 1) (U := ℕ)).2.2.2.2.2
      (65 / 100 : ℝ) (692 / 100 : ℝ) 1
      (by norm_num) (by norm_num) (by norm_num)
    exact ⟨hdead.1, hdead_step.1, hdead_step.2, hlock⟩

/-! ## Section 5 — Foundation NodeMeta Declarations (`root := .mathematics`, `rung := 0`) -/

section RegisteredNodes

def node_seam_halo_shadow_injection_and_q3_margin_collapse_failure : NodeMeta :=
  { decl := ``seam_halo_shadow_injection_and_q3_margin_collapse_failure,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAILURE THEOREM 1 (SEAM-HALO SHADOW INJECTION, Q3 SELF-MARGIN COLLAPSE & HALO CLIPPING): injecting a halo-shadow neighbor b_sh with score s_sh ∈ ((1-μ)s*, s*] collapses q3Margin strictly below μ despite true margin ≥ μ (false abstention), s_sh > s* mis-selects the neighbor, and halo clipping removing h ∈ (0, s*) strictly degrades both score and positive-sibling Q3 margin",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryShadowSubjectAndWavefrontLaws.lean (Part 1)" }

def node_trailing_value_echo_and_partial_entity_hijack_failure : NodeMeta :=
  { decl := ``trailing_value_echo_and_partial_entity_hijack_failure,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAILURE THEOREM 2 (TRAILING NEW-VALUE ECHO & PARTIAL-ENTITY SUB-SPAN HIJACK): unpartitioned PassesPurityLaw accepts literary passages matching only P_val with zero subject overlap (R b_lit ∩ P_subj = ∅), and unguarded existential purity matching accepts partial-prefix spans matching E_pref with R c ∩ E_ext = ∅ despite high-surprisal unmatched extensions",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryShadowSubjectAndWavefrontLaws.lean (Part 1)" }

def node_unclamped_focus_spillover_and_template_capture_failure : NodeMeta :=
  { decl := ``unclamped_focus_spillover_and_template_capture_failure,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAILURE THEOREM 3 (UNCLAMPED FOCUS-WINDOW SPILLOVER & TWIN-TEMPLATE Q2 CAPTURE): unclamped focus probes around peak p ∈ [s_b, e_b) spill strictly across coherence boundaries whenever p < s_b + L or e_b < p + R, and tight single-branch Q2 cutoffs (< μ_tight) drop outgoing entity bridges scoring in ((1-μ_wide)s_tpl, (1-μ_tight)s_tpl], severing cold-block provenance",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryShadowSubjectAndWavefrontLaws.lean (Part 1)" }

def node_core_owned_shadow_free_subject_isolated_wavefront_recovery_law : NodeMeta :=
  { decl := ``core_owned_shadow_free_subject_isolated_wavefront_recovery_law,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUCCESS THEOREM 4 (CORE-OWNED SHADOW ELIMINATION, SUBJECT-ISOLATED COMPLETENESS, CLAMPED FOCUS & UNCONDITIONAL CLR BIFURCATION c*=4/r): core-ownership rejects halo shadows and restores Q3 margin ≥ μ; PassesSubjectIsolatedLaw rejects value echoes and partial hijacks while accepting complete subjects; clamped focus windows yield 0 cross-boundary spillover; and Bessel.scha_sharp proves R₀(K)/K < 1/2 unconditionally, giving sub-critical contraction (c·r ≤ 4 -> clrDrift < 0) vs unique super-critical cavity lock (4 < c·r -> unique K* > 0)",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryShadowSubjectAndWavefrontLaws.lean (Part 2)" }

def node_persistent_memory_v152_concrete_nonvacuity_witness : NodeMeta :=
  { decl := ``persistent_memory_v152_concrete_nonvacuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONCRETE NON-VACUITY WITNESS (v1.5.2 THEOREMS 1-4): kernel-checks μ=12/100 shadow collapse/restoration, Orkney->Cadiz value echo and Shetland Radio Mast (9.65 vs 7.5 nats) rejection vs Bellweather (4.85 nats) acceptance, [2916,2948) focus clamping (9->0 spillover) and 4 vs 5/2 twin-template margin (3/8 ∈ [0.35, 0.55)), plus literal runtime CLR bifurcation (η=0.65, r=6.92: c_dead=1/2 contraction vs c_lock=1 unique attractor)",
    paper := "Foundation/Rung0_Substrate/PersistentMemoryShadowSubjectAndWavefrontLaws.lean (Part 3)" }

end RegisteredNodes

end

end Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws

#print axioms Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws.R0_div_id_lt_half
#print axioms Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws.seam_halo_shadow_injection_and_q3_margin_collapse_failure
#print axioms Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws.trailing_value_echo_and_partial_entity_hijack_failure
#print axioms Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws.unclamped_focus_spillover_and_template_capture_failure
#print axioms Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws.core_owned_shadow_free_subject_isolated_wavefront_recovery_law
#print axioms Foundation.Rung0.PersistentMemoryShadowSubjectAndWavefrontLaws.persistent_memory_v152_concrete_nonvacuity_witness
