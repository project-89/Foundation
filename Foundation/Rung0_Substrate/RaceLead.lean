/-
Rung 0 (the race as a theorem; DESIGN 11.206) — FROM A FAIR START THE RACE PICKS THE LARGEST DRIVE. UNITS THAT SHARE
ONE LAW AND ONE INHIBITION SIGNAL CAN ONLY TIE WHERE THEIR DRIFTS AGREE, SO THE MORE STRONGLY DRIVEN UNIT LEADS AT EVERY
INSTANT AND CROSSES THE SWITCHING AMPLITUDE FIRST. BOUNDED NOISE BELOW HALF THE DRIVE MARGIN CANNOT FLIP THE RACE, AND
NOISE ABOVE HALF THE MARGIN CAN. AN INCUMBENT AHEAD BY MORE THAN Δ/μ KEEPS THE RACE AGAINST A CHALLENGER STRONGER BY Δ
WHILE ITS LEAD FEEDS ITSELF AT RATE μ.

WHY. Every file that uses the organism's recruitment race treats it as an argmax of the drives. The Lean atlas
(docs/LEAN_ATLAS_2026-11-07.md, (c) c8) says "No file proves the race itself", and CompetitiveLatch lists "the race
(the register with the largest current switches on first)" as NOT PROVEN. RaceCrossing proves how fast one unit
lights; DrivenLighting proves the steady states and `held_out_below` (a lit winner holds rivals below the switching
amplitude); SpineInhibition proves the inhibition is an energy term. This file proves the race: the lead, its
robustness to bounded noise, and incumbency (DESIGN 11.35: measured 1.33, derived 1.30-1.43). It also puts numbers on
the thin margins: SiblingFold finds same-key siblings within 1-2% of the bar.

THE MODEL. Units with amplitudes rᵢ(t) in the phase of their drives (as in DrivenLighting and RaceCrossing), each
obeying rᵢ' = G(rᵢ, S) + hᵢ(t), with ONE law G shared by all units and a common signal S(t) (of any type). Global
inhibition (SpineInhibition's force −2λ (Σ_{b≠a} A_b) w_k with one unit per register, κ = 2λ) is `unitLaw`:
G(r, S) = (e − κ (S − r²) + r² − r⁴) r with S = Σ r_k². The v15 organism's lit-only lateral inhibition
(organism/dynamics.py: 2λ Σ_{m'≠m} max(A_m' − LIT_THRESHOLD, 0)) is `unitLawShare` with ℓ = `litShare` (a register's
two units moving together: κ = 4λ, S = the body's total lit excess), and its feedforward inhibition is the same for
every hidden unit: both are common-signal laws. The drives may vary in time. A solution on [0, ∞) has a derivative
within [0, ∞) at every t ≥ 0: one-sided at the onset t = 0, where the cue's drive switches on, two-sided after (a
solution with `HasDerivAt` at every t ≥ 0 is one). The theorems are about any solution; that solutions exist is not
proven here.

WHAT IS PROVEN (kernel-checked; Mathlib and DrivenLighting's `phi`; no new axiom, no sorry):
Part A — the lead.
* `pos_of_deriv_pos_at_zeros` (the first-zero argument): a solution on [0, ∞) with d(0) ≥ 0 and a positive derivative
  at every zero is positive at every t > 0 (Mathlib's fencing lemma gives d ≥ 0; a zero at t > 0 would be an interior
  minimum, where the derivative vanishes). `lead_of_drift_at_ties`: so if one unit moves up strictly faster at every
  tie, a fair start becomes a strict lead at every t > 0 (no Lipschitz condition).
* `lead_of_common` (THE LEAD): r₁(0) ≥ r₂(0) and h₁(t) > h₂(t) for t ≥ 0 give r₁(t) > r₂(t) for every t > 0: at a tie
  G(r₁, S) = G(r₂, S), so the lead's derivative there is h₁ − h₂ > 0. No regularity of G or S is needed.
  `lead_pair`: the same for the exchange-symmetric pair r₁' = F(t, r₁, r₂) + h₁, r₂' = F(t, r₂, r₁) + h₂.
* `largest_leads_all` (THE RACE PICKS THE LARGEST DRIVE): of n units with one law and one signal, the one with the
  strictly largest drive at every t ≥ 0, started at or above every rival, leads every rival at every t > 0.
* `leader_lit_first`: under the lead, whenever a rival is at or above a threshold θ the leader is strictly above θ and
  already was at an earlier time: it crosses DrivenLighting's switching amplitude r_th = 0.5257 first.
Part B — noise and margins.
* `lead_robust` (NOISE BELOW HALF THE MARGIN CANNOT FLIP THE RACE): drives hᵢ + nᵢ(t) with |nᵢ| ≤ ε and h₁ − h₂ > 2ε
  keep the lead at every t > 0; `lead_robust_n` for n units. `half_margin_sharp`: the bound is sharp; the constant
  noise n₁ = −ε, n₂ = +ε with h₁ − h₂ < 2ε hands the race to the weaker unit at every t > 0, even from a tie.
* `organism_margin` (THE NUMBERS): siblings driven at 22 and 22(1 + g) keep their order under noise |n| ≤ ε < 22g/2:
  ε < 11/100 at a 1% gap, ε < 11/50 at a 2% gap (half a percent and one percent of the drive).
Part C — incumbency: the lead that feeds itself.
* `race_diff_factor` (THE ORGANISM'S RACE DIFFERENCE): for `unitLaw`, G(r₁, S) − G(r₂, S) = (r₁ − r₂) · raceRate with
    raceRate = e − κS + (1 + κ)(r₁² + r₁r₂ + r₂²) − (r₁⁴ + r₁³r₂ + r₁²r₂² + r₁r₂³ + r₂⁴)       (`raceRate_eq`)
             = ownRate − κS + κ (r₁² + r₁r₂ + r₂²),
  ownRate the chord slope of the unit's own law (e + r² − r⁴) r. Where raceRate > 0 the lead grows (winner takes all),
  where raceRate < 0 it shrinks. `raceRate_split`: with S = r₁² + r₂² + R (R the power of every other unit) the
  inhibition contributes κ (r₁r₂ − R): it feeds a lead between two racers alone, and the rest of the body's power slows
  every lead by κR. `unitLaw_hasDerivAt` (`raceRate_tie`): at a tie the rate is the law's own slope
  e − κS + 3(1 + κ)x² − 5x⁴. `unitLaw_eq_neg_phi`: at e = −1/5 the law is minus DrivenLighting's `phi` at the decay
  κ(S − r²), so its steady states are DrivenLighting's.
* Lit-only inhibition. `race_diff_share`: under a self-share ℓ the difference is
  (r₁ − r₂)(ownRate − κS) + κ (ℓ(r₁) r₁ − ℓ(r₂) r₂). `race_diff_unlit`: while both racers are at or below the switching
  amplitude, mutual inhibition adds NOTHING (the rate is ownRate − κS). `race_diff_lit`: once both are lit it adds
  κ (r₁r₂ + θ² − R) (S their lit excess plus the rest's R). `lit_feeding_nonneg`: it never works against a lead.
* Where the rate is positive, at a tie. `unlit_tie_window`: two tied units below threshold with nothing lit race at
  ownRate(−1/5) = −5 (x² − r_th⁴)(x² − (1 − r_th²)²): the lead grows exactly for r_th² < x < 1 − r_th² (0.276 to 0.724)
  and shrinks outside. `lit_tie_window` (lit-only, κ = 4λ = 16, two lit units alone): the rate
  −1/5 + 19x² − 5x⁴ + 16 r_th² is positive for r_th ≤ x ≤ 2. `global_tie_window` (global, κ = 2λ = 8, two units alone):
  the rate is ownRate + κx², here −1/5 + 11x² − 5x⁴, positive for 0.14 ≤ x ≤ 1.47 and negative for x ≤ 0.13 and
  x ≥ 1.48. `global_saturated_rate`: away from a tie it can be negative: at a lit 1.9 against a quiet 0.1, alone.
* `incumbency_margin` (THE INCUMBENT HOLDS): if d = r₁ − r₂ obeys d' ≥ μd − Δ for t ≥ 0 (μ > 0, Δ ≥ 0) and
  d(0) > Δ/μ, then d(t) ≥ Δ/μ + (d(0) − Δ/μ) e^{μt} > Δ/μ ≥ 0 for every t ≥ 0. `exp_lower_window`,
  `incumbency_window`: the comparison on any window [0, T].
* `incumbent_holds` (incumbency for the race itself): the lead obeys d' = m d + (h₁ − h₂) with m the chord slope of the
  law (`lead_law_chord`, `chord_mul`; m = raceRate for `unitLaw`, `chordRate_unitLaw`). If on [0, T] the chord slope
  stays ≥ μ > 0 while the incumbent leads and the challenger's drive exceeds the incumbent's by at most Δ ≥ 0, an
  incumbent ahead by more than Δ/μ at the onset leads on the whole window, by at least Δ/μ + (d(0) − Δ/μ) e^{μt}.
  `incumbency_of_factor` (a barrier Δ/μ + β e^{μt/2}): the slope bound is needed only where the incumbent leads.
  `organism_incumbent_holds`: the same, with the bound on raceRate.
* `challenger_overtakes` (the converse): if d' ≤ μd − Δ for t ≥ 0 (μ > 0) and 0 ≤ d(0) < Δ/μ, then
  d(t) ≤ Δ/μ − (Δ/μ − d(0)) e^{μt}, d reaches 0 by t* = (1/μ) log(Δ/(Δ − μ d(0))), and the challenger leads at every
  t > t*.

PLAIN READING. From a fair start the race picks the largest drive: units that share one law and one inhibition can only
tie where their drifts agree, and there the stronger drive pulls ahead, so the stronger unit is ahead at every instant
and lights first. A drive margin above 2ε survives any bounded noise of size ε, and a margin below 2ε does not. An
incumbent ahead by more than Δ/μ keeps the race against a challenger stronger by Δ while its lead feeds itself at rate
μ; that is why the gap must clear the body before the next race (GapClearance, `held_out_below`). Under the organism's
lit-only inhibition a tie's lead feeds itself before lighting only through the unit's own law (between 0.276 and the
switching amplitude 0.526), and once both racers are lit also through mutual inhibition, which adds κ (x² + r_th²) at
a tie (`race_diff_lit`; the rate stays positive up to amplitude 2, `lit_tie_window`).

SCOPE (what is NOT shown).
* The amplitude model in the phase of the drive, as in RaceCrossing and DrivenLighting; one unit per register (or a
  register's units moving together); the same law for every unit. A rival quenched or adapted more than the leader only
  strengthens the lead (`lead_of_drift_at_ties`); a leader quenched more is not covered.
* Common-signal inhibition only (global, lit-only, feedforward, or any all-to-all equal form); unequal pairwise
  inhibition is not covered.
* Continuous time; deterministic or bounded noise. Thermal noise is unbounded and is not covered; a Kramers-type flip
  rate is future work. For scale (arithmetic on body.py's constants, not a theorem): the thermal kick per step,
  √(2 TEMP DT) = √0.001 ≈ 0.032, is 7 to 14 times the per-step drift advantage 22 g DT = 0.0044 to 0.0022 of a 2% to
  1% gap, so nothing here shows that sibling races are noise-proof.
* Solutions are assumed, not constructed. Incumbency assumes the bound μ on the race rate along the race; that bound is
  not computed for the organism's trajectories here. Where it fails (`global_saturated_rate`: a saturated incumbent
  against a quiet challenger) the hold, where there is one, is `held_out_below`'s steady-state mechanism, not this
  file's linear one.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DrivenLighting

namespace Foundation.Rung0.RaceLead

open Foundation.Meta Set Filter
open scoped Topology

/-! ## Part A — the lead -/

/-- **A FUNCTION THAT RISES THROUGH EVERY ZERO STAYS POSITIVE (the first-zero argument).** If `d` is a solution on
`[0, ∞)` (a derivative within `[0, ∞)` at every `t ≥ 0`), starts at `d 0 ≥ 0`, and has a positive derivative at every
zero, then `d t > 0` for every `t > 0`. Mathlib's fencing lemma gives `d ≥ 0`; a zero at `t > 0` would then be an
interior minimum, where the derivative vanishes. -/
theorem pos_of_deriv_pos_at_zeros {d d' : ℝ → ℝ}
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt d (d' t) (Ici 0) t) (h0 : 0 ≤ d 0)
    (hz : ∀ t, 0 ≤ t → d t = 0 → 0 < d' t) :
    ∀ t, 0 < t → 0 < d t := by
  have hnn : ∀ t, 0 ≤ t → 0 ≤ d t := by
    intro T hT
    have key := image_le_of_deriv_right_lt_deriv_boundary' (a := 0) (b := T)
      (f := fun t => -d t) (f' := fun t => -d' t) (B := fun _ => (0 : ℝ)) (B' := fun _ => (0 : ℝ))
      (fun t ht => ((hd t ht.1).continuousWithinAt.mono Icc_subset_Ici_self).neg)
      (fun x hx => ((hd x hx.1).mono (Ici_subset_Ici.mpr hx.1)).neg)
      (show -d 0 ≤ 0 by linarith) continuousOn_const
      (fun x _ => hasDerivWithinAt_const x _ 0)
      (fun x hx hx0 => by
        have h1 : -d x = 0 := hx0
        have h2 := hz x hx.1 (by linarith)
        show -d' x < 0
        linarith)
    have h3 : -d T ≤ 0 := key (Set.mem_Icc.mpr ⟨hT, le_refl T⟩)
    linarith
  intro T hT
  rcases (hnn T hT.le).lt_or_eq with hpos | hzero
  · exact hpos
  · exfalso
    have hD : HasDerivAt d (d' T) T := (hd T hT.le).hasDerivAt (Ici_mem_nhds hT)
    have hmin : IsLocalMin d T :=
      (isMinOn_iff.mpr fun t ht => by rw [← hzero]; exact hnn t (le_of_lt ht)).isLocalMin
        (Ioi_mem_nhds hT)
    have h1 : d' T = 0 := hmin.hasDerivAt_eq_zero hD
    have h2 := hz T hT.le hzero.symm
    linarith

/-- **STRICT COMPARISON AT TIES (no Lipschitz condition).** Two solutions on `[0, ∞)` with derivatives `v₁`, `v₂`: if
the first moves up strictly faster whenever they tie, a fair start `r₂ 0 ≤ r₁ 0` becomes a strict lead at every
`t > 0`. -/
theorem lead_of_drift_at_ties {r₁ r₂ v₁ v₂ : ℝ → ℝ}
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (v₁ t) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (v₂ t) (Ici 0) t)
    (h0 : r₂ 0 ≤ r₁ 0) (htie : ∀ t, 0 ≤ t → r₁ t = r₂ t → v₂ t < v₁ t) :
    ∀ t, 0 < t → r₂ t < r₁ t := by
  have h := pos_of_deriv_pos_at_zeros (d := fun t => r₁ t - r₂ t) (d' := fun t => v₁ t - v₂ t)
    (fun t ht => (hr₁ t ht).sub (hr₂ t ht)) (show 0 ≤ r₁ 0 - r₂ 0 by linarith)
    (fun t ht hz => by
      have hz' : r₁ t - r₂ t = 0 := hz
      have := htie t ht (by linarith)
      show 0 < v₁ t - v₂ t
      linarith)
  intro t ht
  have h' : 0 < r₁ t - r₂ t := h t ht
  linarith

/-- **THE LEAD.** Two units with one law `G` and a common signal `S`, `rᵢ' = G (rᵢ) (S) + hᵢ`: if `r₁ 0 ≥ r₂ 0` and
`h₁ t > h₂ t` for every `t ≥ 0`, then `r₁ t > r₂ t` for every `t > 0`. At a tie the two drifts `G (r₁ t) (S t)` and
`G (r₂ t) (S t)` are the same number, so the lead's derivative there is `h₁ t - h₂ t > 0`. No regularity of `G` or `S`
is needed. -/
theorem lead_of_common {σ : Type*} {G : ℝ → σ → ℝ} {S : ℝ → σ} {h₁ h₂ r₁ r₂ : ℝ → ℝ}
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (G (r₁ t) (S t) + h₁ t) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (G (r₂ t) (S t) + h₂ t) (Ici 0) t)
    (h0 : r₂ 0 ≤ r₁ 0) (hh : ∀ t, 0 ≤ t → h₂ t < h₁ t) :
    ∀ t, 0 < t → r₂ t < r₁ t :=
  lead_of_drift_at_ties (v₁ := fun t => G (r₁ t) (S t) + h₁ t) (v₂ := fun t => G (r₂ t) (S t) + h₂ t)
    hr₁ hr₂ h0 (fun t ht htie => by
      show G (r₂ t) (S t) + h₂ t < G (r₁ t) (S t) + h₁ t
      rw [htie]
      linarith [hh t ht])

/-- **THE EXCHANGE-SYMMETRIC PAIR.** `r₁' = F t r₁ r₂ + h₁`, `r₂' = F t r₂ r₁ + h₂` with one `F`: at a tie the two drifts
agree, so a fair start and `h₁ > h₂` give `r₁ t > r₂ t` for every `t > 0`. -/
theorem lead_pair {F : ℝ → ℝ → ℝ → ℝ} {h₁ h₂ r₁ r₂ : ℝ → ℝ}
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (F t (r₁ t) (r₂ t) + h₁ t) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (F t (r₂ t) (r₁ t) + h₂ t) (Ici 0) t)
    (h0 : r₂ 0 ≤ r₁ 0) (hh : ∀ t, 0 ≤ t → h₂ t < h₁ t) :
    ∀ t, 0 < t → r₂ t < r₁ t :=
  lead_of_drift_at_ties (v₁ := fun t => F t (r₁ t) (r₂ t) + h₁ t) (v₂ := fun t => F t (r₂ t) (r₁ t) + h₂ t)
    hr₁ hr₂ h0 (fun t ht htie => by
      show F t (r₂ t) (r₁ t) + h₂ t < F t (r₁ t) (r₂ t) + h₁ t
      rw [htie]
      linarith [hh t ht])

/-- **THE RACE PICKS THE LARGEST DRIVE.** `n` units with one law `G` and one signal `S`: if unit `i` starts at or above
every rival and its drive is strictly the largest at every `t ≥ 0`, it leads every rival at every `t > 0`. -/
theorem largest_leads_all {σ : Type*} {n : ℕ} {G : ℝ → σ → ℝ} {S : ℝ → σ} {r h : Fin n → ℝ → ℝ}
    (hr : ∀ k t, 0 ≤ t → HasDerivWithinAt (r k) (G (r k t) (S t) + h k t) (Ici 0) t) {i : Fin n}
    (h0 : ∀ j, j ≠ i → r j 0 ≤ r i 0) (hh : ∀ j, j ≠ i → ∀ t, 0 ≤ t → h j t < h i t) :
    ∀ j, j ≠ i → ∀ t, 0 < t → r j t < r i t := fun j hj =>
  lead_of_common (hr i) (hr j) (h0 j hj) (hh j hj)

/-- **THE LEADER CROSSES FIRST.** Under the lead, whenever a rival is at or above a threshold `θ` (DrivenLighting's
switching amplitude `r_th = 0.5257`, say), the leader is strictly above `θ`, and it was already strictly above `θ` at
an earlier time. -/
theorem leader_lit_first {r₁ r₂ v₁ : ℝ → ℝ} {θ : ℝ}
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (v₁ t) (Ici 0) t)
    (hlead : ∀ t, 0 < t → r₂ t < r₁ t) {t : ℝ} (ht : 0 < t) (hθ : θ ≤ r₂ t) :
    θ < r₁ t ∧ ∃ s ∈ Ioo 0 t, θ < r₁ s := by
  have h1 : θ < r₁ t := lt_of_le_of_lt hθ (hlead t ht)
  refine ⟨h1, ?_⟩
  have hc : ContinuousAt r₁ t := ((hr₁ t ht.le).hasDerivAt (Ici_mem_nhds ht)).continuousAt
  have hev : ∀ᶠ s in 𝓝[<] t, θ < r₁ s ∧ s ∈ Ioo 0 t :=
    ((Filter.Tendsto.eventually hc (lt_mem_nhds h1)).filter_mono nhdsWithin_le_nhds).and
      (Ioo_mem_nhdsLT ht)
  obtain ⟨s, hs1, hs2⟩ := hev.exists
  exact ⟨s, hs2, hs1⟩

/-! ## Part B — noise and margins -/

/-- **NOISE BELOW HALF THE MARGIN CANNOT FLIP THE RACE.** Drives `hᵢ + nᵢ t` with constant `hᵢ` and `|nᵢ t| ≤ ε`: if
`h₁ - h₂ > 2ε` and `r₁ 0 ≥ r₂ 0`, then `r₁ t > r₂ t` for every `t > 0`. -/
theorem lead_robust {σ : Type*} {G : ℝ → σ → ℝ} {S : ℝ → σ} {n₁ n₂ r₁ r₂ : ℝ → ℝ} {h₁ h₂ ε : ℝ}
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (G (r₁ t) (S t) + (h₁ + n₁ t)) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (G (r₂ t) (S t) + (h₂ + n₂ t)) (Ici 0) t)
    (hn₁ : ∀ t, 0 ≤ t → |n₁ t| ≤ ε) (hn₂ : ∀ t, 0 ≤ t → |n₂ t| ≤ ε)
    (hgap : 2 * ε < h₁ - h₂) (h0 : r₂ 0 ≤ r₁ 0) :
    ∀ t, 0 < t → r₂ t < r₁ t :=
  lead_of_common (h₁ := fun t => h₁ + n₁ t) (h₂ := fun t => h₂ + n₂ t) hr₁ hr₂ h0 (fun t ht => by
    have a := abs_le.mp (hn₁ t ht)
    have b := abs_le.mp (hn₂ t ht)
    show h₂ + n₂ t < h₁ + n₁ t
    linarith [a.1, a.2, b.1, b.2])

/-- **NOISE BELOW HALF THE MARGIN, `n` UNITS.** If unit `i`'s drive beats every rival's by more than `2ε` and every
noise is at most `ε`, unit `i` leads every rival at every `t > 0` from a start at or above them. -/
theorem lead_robust_n {σ : Type*} {n : ℕ} {G : ℝ → σ → ℝ} {S : ℝ → σ} {r ξ : Fin n → ℝ → ℝ} {h : Fin n → ℝ}
    {ε : ℝ} (hr : ∀ k t, 0 ≤ t → HasDerivWithinAt (r k) (G (r k t) (S t) + (h k + ξ k t)) (Ici 0) t)
    (hξ : ∀ k t, 0 ≤ t → |ξ k t| ≤ ε) {i : Fin n}
    (hgap : ∀ j, j ≠ i → 2 * ε < h i - h j) (h0 : ∀ j, j ≠ i → r j 0 ≤ r i 0) :
    ∀ j, j ≠ i → ∀ t, 0 < t → r j t < r i t := fun j hj =>
  lead_robust (hr i) (hr j) (hξ i) (hξ j) (hgap j hj) (h0 j hj)

/-- **HALF THE MARGIN IS SHARP.** The constant noise `n₁ = -ε`, `n₂ = +ε` (so `|nᵢ| ≤ ε`) with `h₁ - h₂ < 2ε` hands the
race to the weaker unit: from a start with `r₁ 0 ≤ r₂ 0` (a tie included), `r₂ t > r₁ t` at every `t > 0`. -/
theorem half_margin_sharp {σ : Type*} {G : ℝ → σ → ℝ} {S : ℝ → σ} {r₁ r₂ : ℝ → ℝ} {h₁ h₂ ε : ℝ}
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (G (r₁ t) (S t) + (h₁ + -ε)) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (G (r₂ t) (S t) + (h₂ + ε)) (Ici 0) t)
    (hgap : h₁ - h₂ < 2 * ε) (h0 : r₁ 0 ≤ r₂ 0) :
    ∀ t, 0 < t → r₁ t < r₂ t :=
  lead_of_common (h₁ := fun _ => h₂ + ε) (h₂ := fun _ => h₁ + -ε) hr₂ hr₁ h0
    (fun _ _ => by show h₁ + -ε < h₂ + ε; linarith)

/-- **THE ORGANISM'S MARGIN.** Same-key siblings driven at `22` and `22 (1 + g)` (the home register's drive once the
senses are up, and a relative gap `g`) under noise `|nᵢ| ≤ ε < 22 g / 2` keep their order at every `t > 0`; the bound
is `11/100` at `g = 1/100` and `11/50` at `g = 1/50` (exact rational arithmetic). -/
theorem organism_margin {σ : Type*} {G : ℝ → σ → ℝ} {S : ℝ → σ} {n₁ n₂ r₁ r₂ : ℝ → ℝ} {g ε : ℝ}
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (G (r₁ t) (S t) + (22 * (1 + g) + n₁ t)) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (G (r₂ t) (S t) + (22 + n₂ t)) (Ici 0) t)
    (hn₁ : ∀ t, 0 ≤ t → |n₁ t| ≤ ε) (hn₂ : ∀ t, 0 ≤ t → |n₂ t| ≤ ε)
    (hε : ε < g * 22 / 2) (h0 : r₂ 0 ≤ r₁ 0) :
    (∀ t, 0 < t → r₂ t < r₁ t) ∧ (1 / 100 : ℝ) * 22 / 2 = 11 / 100 ∧ (1 / 50 : ℝ) * 22 / 2 = 11 / 50 :=
  ⟨lead_robust hr₁ hr₂ hn₁ hn₂ (by linarith) h0, by norm_num, by norm_num⟩

/-! ## Part C — incumbency: the lead that feeds itself -/

/-- The chord slope of a unit's own law `(e + r² - r⁴) r` between `r₂` and `r₁`. -/
def ownRate (e r₁ r₂ : ℝ) : ℝ :=
  e + (r₁ ^ 2 + r₁ * r₂ + r₂ ^ 2) - (r₁ ^ 4 + r₁ ^ 3 * r₂ + r₁ ^ 2 * r₂ ^ 2 + r₁ * r₂ ^ 3 + r₂ ^ 4)

/-- DrivenLighting's unit law under global inhibition from the common signal `S` (the total power `Σ r_k²`;
SpineInhibition's force `-2λ (Σ_{b≠a} A_b) w_k` with one unit per register, `κ = 2λ`):
`G r S = (e - κ (S - r²) + r² - r⁴) r`. -/
def unitLaw (e κ r S : ℝ) : ℝ := (e - κ * (S - r ^ 2) + r ^ 2 - r ^ 4) * r

/-- The race rate of the organism's law: the unit's own chord slope, minus the common decay `κ S`, plus the mutual
inhibition's `κ (r₁² + r₁ r₂ + r₂²)`. -/
def raceRate (e κ r₁ r₂ S : ℝ) : ℝ := ownRate e r₁ r₂ - κ * S + κ * (r₁ ^ 2 + r₁ * r₂ + r₂ ^ 2)

/-- **THE ORGANISM'S RACE DIFFERENCE.** `G r₁ S - G r₂ S = (r₁ - r₂) · raceRate`, with
`raceRate = e - κ S + (1 + κ)(r₁² + r₁ r₂ + r₂²) - (r₁⁴ + r₁³ r₂ + r₁² r₂² + r₁ r₂³ + r₂⁴)` (`raceRate_eq`). Where
`raceRate > 0` the lead grows (winner takes all); where `raceRate < 0` it shrinks. -/
theorem race_diff_factor (e κ r₁ r₂ S : ℝ) :
    unitLaw e κ r₁ S - unitLaw e κ r₂ S = (r₁ - r₂) * raceRate e κ r₁ r₂ S := by
  unfold unitLaw raceRate ownRate
  ring

/-- The expanded race rate. -/
theorem raceRate_eq (e κ r₁ r₂ S : ℝ) :
    raceRate e κ r₁ r₂ S = e - κ * S + (1 + κ) * (r₁ ^ 2 + r₁ * r₂ + r₂ ^ 2)
      - (r₁ ^ 4 + r₁ ^ 3 * r₂ + r₁ ^ 2 * r₂ ^ 2 + r₁ * r₂ ^ 3 + r₂ ^ 4) := by
  unfold raceRate ownRate
  ring

/-- **WHAT MUTUAL INHIBITION ADDS.** With `S = r₁² + r₂² + R` (`R` the power of every other unit), the inhibition's part
of the race rate is `κ (r₁ r₂ - R)`: between two racers alone it feeds the lead; the rest of the body's power slows
every lead by `κ R`. -/
theorem raceRate_split (e κ r₁ r₂ R : ℝ) :
    raceRate e κ r₁ r₂ (r₁ ^ 2 + r₂ ^ 2 + R) = ownRate e r₁ r₂ + κ * (r₁ * r₂ - R) := by
  unfold raceRate
  ring

/-- At a tie the race rate is `e - κ S + 3 (1 + κ) x² - 5 x⁴`. -/
theorem raceRate_tie (e κ x S : ℝ) :
    raceRate e κ x x S = e - κ * S + 3 * (1 + κ) * x ^ 2 - 5 * x ^ 4 := by
  unfold raceRate ownRate
  ring

/-- **AT A TIE THE RACE RATE IS THE LAW'S OWN SLOPE.** `d/dr G(r, S)` at `x` is `raceRate e κ x x S`: near a tie a small
lead feeds itself exactly where a single unit (with `S` held fixed) is locally unstable. -/
theorem unitLaw_hasDerivAt (e κ S x : ℝ) :
    HasDerivAt (fun r => unitLaw e κ r S) (raceRate e κ x x S) x := by
  have h1 : HasDerivAt (fun r : ℝ => r) 1 x := hasDerivAt_id' x
  have h3 : HasDerivAt (fun r : ℝ => r ^ 3) (3 * x ^ 2) x := by
    simpa using hasDerivAt_pow 3 x
  have h5 : HasDerivAt (fun r : ℝ => r ^ 5) (5 * x ^ 4) x := by
    simpa using hasDerivAt_pow 5 x
  have hsum := ((h1.const_mul (e - κ * S)).add (h3.const_mul (1 + κ))).sub h5
  have hfun : (fun r => unitLaw e κ r S) = fun r => (e - κ * S) * r + (1 + κ) * r ^ 3 - r ^ 5 := by
    funext r
    unfold unitLaw
    ring
  rw [hfun, raceRate_tie]
  convert hsum using 1
  ring

/-- **THE RACE LAW'S STEADY STATES ARE DRIVENLIGHTING'S.** At `e = -1/5` the unit law is minus DrivenLighting's steady
drive `phi` at the decay `κ (S - r²)` the unit feels from the others. -/
theorem unitLaw_eq_neg_phi (κ r S : ℝ) :
    unitLaw (-(1 / 5)) κ r S = -Foundation.Rung0.DrivenLighting.phi (κ * (S - r ^ 2)) r := by
  unfold unitLaw Foundation.Rung0.DrivenLighting.phi
  ring

/-- A unit law with a self-share `ℓ`: unit `i` feels the inhibition `κ (S - ℓ rᵢ)`, `S = Σ_k ℓ r_k`. Global inhibition
is `ℓ r = r²`; the organism's lit-only inhibition is `ℓ` = the lit excess (`litShare`). -/
def unitLawShare (e κ : ℝ) (ℓ : ℝ → ℝ) (r S : ℝ) : ℝ := (e - κ * (S - ℓ r) + r ^ 2 - r ^ 4) * r

/-- Global inhibition is the self-share `r²`. -/
theorem unitLaw_eq_share (e κ r S : ℝ) : unitLaw e κ r S = unitLawShare e κ (fun x => x ^ 2) r S := rfl

/-- **THE RACE DIFFERENCE UNDER A SELF-SHARE.** `G r₁ S - G r₂ S = (r₁ - r₂)(ownRate - κ S) + κ (ℓ r₁ · r₁ - ℓ r₂ · r₂)`:
the unit's own chord slope, the common decay, and what mutual inhibition adds. -/
theorem race_diff_share (e κ : ℝ) (ℓ : ℝ → ℝ) (r₁ r₂ S : ℝ) :
    unitLawShare e κ ℓ r₁ S - unitLawShare e κ ℓ r₂ S
      = (r₁ - r₂) * (ownRate e r₁ r₂ - κ * S) + κ * (ℓ r₁ * r₁ - ℓ r₂ * r₂) := by
  unfold unitLawShare ownRate
  ring

/-- A unit's lit excess `max(r² - θ², 0)`: lit-only inhibition counts only units above the switching amplitude `θ`
(organism/dynamics.py, with a register's two units moving together: `max(A - LIT_THRESHOLD, 0) = 2 max(r² - θ², 0)`). -/
noncomputable def litShare (θ r : ℝ) : ℝ := max (r ^ 2 - θ ^ 2) 0

/-- **BELOW THRESHOLD, LIT-ONLY INHIBITION ADDS NOTHING TO THE RACE.** For two units at or below `θ`, the race
difference under lit-only inhibition is `(r₁ - r₂)(ownRate - κ S)`: only the unit's own law and the common decay. -/
theorem race_diff_unlit {e κ θ r₁ r₂ S : ℝ} (h₁ : r₁ ^ 2 ≤ θ ^ 2) (h₂ : r₂ ^ 2 ≤ θ ^ 2) :
    unitLawShare e κ (litShare θ) r₁ S - unitLawShare e κ (litShare θ) r₂ S
      = (r₁ - r₂) * (ownRate e r₁ r₂ - κ * S) := by
  rw [race_diff_share]
  have a : litShare θ r₁ = 0 := max_eq_right (by linarith)
  have b : litShare θ r₂ = 0 := max_eq_right (by linarith)
  rw [a, b]
  ring

/-- **ONCE BOTH ARE LIT, LIT-ONLY INHIBITION FEEDS THE LEAD.** For two units at or above `θ`, with `S` their lit excess
`(r₁² - θ²) + (r₂² - θ²)` plus the rest of the body's `R`, the race difference is
`(r₁ - r₂)(ownRate + κ (r₁ r₂ + θ² - R))`. -/
theorem race_diff_lit {e κ θ r₁ r₂ R : ℝ} (h₁ : θ ^ 2 ≤ r₁ ^ 2) (h₂ : θ ^ 2 ≤ r₂ ^ 2) :
    unitLawShare e κ (litShare θ) r₁ ((r₁ ^ 2 - θ ^ 2) + (r₂ ^ 2 - θ ^ 2) + R)
      - unitLawShare e κ (litShare θ) r₂ ((r₁ ^ 2 - θ ^ 2) + (r₂ ^ 2 - θ ^ 2) + R)
      = (r₁ - r₂) * (ownRate e r₁ r₂ + κ * (r₁ * r₂ + θ ^ 2 - R)) := by
  rw [race_diff_share]
  have a : litShare θ r₁ = r₁ ^ 2 - θ ^ 2 := max_eq_left (by linarith)
  have b : litShare θ r₂ = r₂ ^ 2 - θ ^ 2 := max_eq_left (by linarith)
  rw [a, b]
  unfold ownRate
  ring

/-- **LIT-ONLY INHIBITION NEVER WORKS AGAINST A LEAD.** For `κ ≥ 0` and `0 ≤ r₂ ≤ r₁`, the mutual-inhibition term
`κ (ℓ r₁ · r₁ - ℓ r₂ · r₂)` of the lit-only law is nonnegative. -/
theorem lit_feeding_nonneg {κ θ r₁ r₂ : ℝ} (hκ : 0 ≤ κ) (h₂ : 0 ≤ r₂) (h : r₂ ≤ r₁) :
    0 ≤ κ * (litShare θ r₁ * r₁ - litShare θ r₂ * r₂) := by
  have hs : litShare θ r₂ ≤ litShare θ r₁ := max_le_max (by nlinarith) le_rfl
  have hs0 : 0 ≤ litShare θ r₂ := le_max_right _ _
  have : litShare θ r₂ * r₂ ≤ litShare θ r₁ * r₁ := mul_le_mul hs h h₂ (le_trans hs0 hs)
  exact mul_nonneg hκ (by linarith)

/-- The own rate at a tie factors over the switching amplitude: with `ρ² - ρ + 1/5 = 0` (`ρ = r_th²`),
`ownRate (-1/5) x x = -5 (x² - ρ²)(x² - (1 - ρ)²)`. -/
theorem ownRate_tie_factor {ρ : ℝ} (hρ : ρ ^ 2 - ρ + 1 / 5 = 0) (x : ℝ) :
    ownRate (-(1 / 5)) x x = -5 * (x ^ 2 - ρ ^ 2) * (x ^ 2 - (1 - ρ) ^ 2) := by
  unfold ownRate
  linear_combination (-10 * x ^ 2 - 2 + 5 * (ρ ^ 2 - ρ + 1 / 5)) * hρ

/-- **THE UNLIT TIE WINDOW.** With DrivenLighting's switching amplitude `r_th` (`r_th⁴ - r_th² + 1/5 = 0`,
`r_th² ≤ 1/2`, so `r_th = 0.5257`), two tied units below the lit threshold with nothing lit race at
`ownRate (-1/5) x x = -5 (x² - r_th⁴)(x² - (1 - r_th²)²)`: the lead grows exactly while `r_th² < x < 1 - r_th²`
(`0.276 < x < 0.724`) and shrinks below `r_th²` and above `1 - r_th²`. -/
theorem unlit_tie_window {rt x : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) (hx : 0 ≤ x) :
    ownRate (-(1 / 5)) x x = -5 * (x ^ 2 - rt ^ 4) * (x ^ 2 - (1 - rt ^ 2) ^ 2) ∧
    (rt ^ 2 < x → x < 1 - rt ^ 2 → 0 < ownRate (-(1 / 5)) x x) ∧
    (x < rt ^ 2 → ownRate (-(1 / 5)) x x < 0) ∧
    (1 - rt ^ 2 < x → ownRate (-(1 / 5)) x x < 0) := by
  have hρ4 : (rt ^ 2) ^ 2 = rt ^ 4 := by ring
  have hρ : (rt ^ 2) ^ 2 - rt ^ 2 + 1 / 5 = 0 := by rw [hρ4]; exact hrt
  have hfac := ownRate_tie_factor hρ x
  rw [hρ4] at hfac
  have hρ0 : 0 ≤ rt ^ 2 := sq_nonneg rt
  refine ⟨hfac, ?_, ?_, ?_⟩
  · intro h1 h2
    rw [hfac]
    have hA : 0 < x ^ 2 - rt ^ 4 := by
      nlinarith [mul_pos (sub_pos.2 h1) (show (0 : ℝ) < x + rt ^ 2 by linarith)]
    have hB : 0 < (1 - rt ^ 2) ^ 2 - x ^ 2 := by
      nlinarith [mul_pos (sub_pos.2 h2) (show (0 : ℝ) < x + (1 - rt ^ 2) by linarith)]
    nlinarith [mul_pos hA hB]
  · intro h1
    rw [hfac]
    have hA : 0 < rt ^ 4 - x ^ 2 := by
      nlinarith [mul_pos (sub_pos.2 h1) (show (0 : ℝ) < x + rt ^ 2 by linarith)]
    have hB : 0 < (1 - rt ^ 2) ^ 2 - x ^ 2 := by
      nlinarith [mul_pos (show (0 : ℝ) < 1 - rt ^ 2 - x by linarith)
        (show (0 : ℝ) < x + (1 - rt ^ 2) by linarith)]
    nlinarith [mul_pos hA hB]
  · intro h1
    rw [hfac]
    have hA : 0 < x ^ 2 - rt ^ 4 := by
      nlinarith [mul_pos (show (0 : ℝ) < x - rt ^ 2 by linarith) (show (0 : ℝ) < x + rt ^ 2 by linarith)]
    have hB : 0 < x ^ 2 - (1 - rt ^ 2) ^ 2 := by
      nlinarith [mul_pos (sub_pos.2 h1) (show (0 : ℝ) < x + (1 - rt ^ 2) by linarith)]
    nlinarith [mul_pos hA hB]

/-- **THE LIT TIE WINDOW AT THE ORGANISM'S NUMBERS.** Lit-only inhibition (`λ = 4`, a register's two units moving
together: `κ = 4λ = 16`), `e = -1/5`, two units tied at `x` at or above the switching amplitude and alone (`R = 0`):
`race_diff_lit`'s rate at `r₁ = r₂ = x`, `ownRate + 16 (x² + r_th²)`, is positive for `r_th ≤ x ≤ 2`. -/
theorem lit_tie_window {rt x : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt0 : 0 ≤ rt)
    (h1 : rt ≤ x) (h2 : x ≤ 2) :
    0 < ownRate (-(1 / 5)) x x + 16 * (x * x + rt ^ 2) := by
  have hlo : 69 / 250 ≤ rt ^ 2 := by
    by_contra hcon
    have hlt : rt ^ 2 < 69 / 250 := not_le.mp hcon
    have := mul_pos (sub_pos.2 hlt) (show (0 : ℝ) < 1 - 69 / 250 - rt ^ 2 by linarith)
    nlinarith
  have hy1 : rt ^ 2 ≤ x ^ 2 := by nlinarith
  have hy2 : x ^ 2 ≤ 4 := by nlinarith
  unfold ownRate
  nlinarith [mul_nonneg (sub_nonneg.2 hy1) (sub_nonneg.2 hy2),
    mul_nonneg (show (0 : ℝ) ≤ 1 + 5 * rt ^ 2 by positivity) (sub_nonneg.2 hy2)]

/-- **THE GLOBAL TIE WINDOW.** Two units tied at `x` and alone (`S = 2x²`) race at `ownRate + κ x²` under global
inhibition, so the window only widens with `κ ≥ 0`. At `λ = 4` with one unit per register (`κ = 8`) and `e = -1/5`
the rate is `-1/5 + 11 x² - 5 x⁴`: positive for `0.14 ≤ x ≤ 1.47`, negative for `0 ≤ x ≤ 0.13` and for `x ≥ 1.48`. -/
theorem global_tie_window (x : ℝ) :
    (∀ e κ : ℝ, raceRate e κ x x (2 * x ^ 2) = ownRate e x x + κ * x ^ 2) ∧
    raceRate (-(1 / 5)) 8 x x (2 * x ^ 2) = -(1 / 5) + 11 * x ^ 2 - 5 * x ^ 4 ∧
    (7 / 50 ≤ x → x ≤ 147 / 100 → 0 < raceRate (-(1 / 5)) 8 x x (2 * x ^ 2)) ∧
    (0 ≤ x → x ≤ 13 / 100 → raceRate (-(1 / 5)) 8 x x (2 * x ^ 2) < 0) ∧
    (148 / 100 ≤ x → raceRate (-(1 / 5)) 8 x x (2 * x ^ 2) < 0) := by
  have e : raceRate (-(1 / 5)) 8 x x (2 * x ^ 2) = -(1 / 5) + 11 * x ^ 2 - 5 * x ^ 4 := by
    rw [raceRate_tie]
    ring
  refine ⟨fun e κ => by unfold raceRate; ring, e, ?_, ?_, ?_⟩
  · intro h1 h2
    rw [e]
    have hy1 : (7 / 50) ^ 2 ≤ x ^ 2 := by nlinarith
    have hy2 : x ^ 2 ≤ (147 / 100) ^ 2 := by nlinarith
    nlinarith [mul_nonneg (sub_nonneg.2 hy1) (sub_nonneg.2 hy2)]
  · intro h1 h2
    rw [e]
    have hy : x ^ 2 ≤ (13 / 100) ^ 2 := by nlinarith
    have hx4 : 0 ≤ x ^ 4 := by positivity
    nlinarith
  · intro h1
    rw [e]
    have hy : (148 / 100) ^ 2 ≤ x ^ 2 := by nlinarith
    nlinarith [mul_nonneg (sub_nonneg.2 hy) (sub_nonneg.2 hy)]

/-- **AWAY FROM A TIE THE RATE CAN BE NEGATIVE.** Global inhibition at `κ = 8`, `e = -1/5`: a saturated incumbent at
`1.9` against a quiet challenger at `0.1`, alone, has a negative race rate (the quintic saturation outweighs the mutual
inhibition), so there the lead does not feed itself. -/
theorem global_saturated_rate :
    raceRate (-(1 / 5)) 8 (19 / 10) (1 / 10) ((19 / 10) ^ 2 + (1 / 10) ^ 2) < 0 := by
  unfold raceRate ownRate
  norm_num

/-- **THE EXPONENTIAL COMPARISON ON A WINDOW.** If `d' ≥ μ (d - c)` on `[0, T]`, then
`d t ≥ c + (d 0 - c) e^{μ t}` on `[0, T]` (`(d - c) e^{-μ t}` is monotone). -/
theorem exp_lower_window {d d' : ℝ → ℝ} {μ c T : ℝ}
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt d (d' t) (Ici 0) t)
    (hrate : ∀ t ∈ Icc 0 T, μ * (d t - c) ≤ d' t) :
    ∀ t ∈ Icc 0 T, c + (d 0 - c) * Real.exp (μ * t) ≤ d t := by
  have hexp : ∀ t, HasDerivAt (fun t => Real.exp (-(μ * t))) (Real.exp (-(μ * t)) * (-μ)) t := by
    intro t
    have h := ((hasDerivAt_id' t).const_mul μ).neg.exp
    rw [mul_one] at h
    exact h
  have hg : ∀ t, 0 ≤ t → HasDerivWithinAt (fun t => (d t - c) * Real.exp (-(μ * t)))
      (d' t * Real.exp (-(μ * t)) + (d t - c) * (Real.exp (-(μ * t)) * (-μ))) (Ici 0) t :=
    fun t ht => ((hd t ht).sub_const c).mul (hexp t).hasDerivWithinAt
  have hmono : MonotoneOn (fun t => (d t - c) * Real.exp (-(μ * t))) (Icc 0 T) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc 0 T)
    · exact fun t ht => ((hg t ht.1).continuousWithinAt).mono Icc_subset_Ici_self
    · intro x hx
      rw [interior_Icc] at hx
      exact ((hg x hx.1.le).hasDerivAt (Ici_mem_nhds hx.1)).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Icc] at hx
      rw [((hg x hx.1.le).hasDerivAt (Ici_mem_nhds hx.1)).deriv]
      have h1 := hrate x (Ioo_subset_Icc_self hx)
      have he := Real.exp_pos (-(μ * x))
      have e : d' x * Real.exp (-(μ * x)) + (d x - c) * (Real.exp (-(μ * x)) * (-μ))
          = (d' x - μ * (d x - c)) * Real.exp (-(μ * x)) := by ring
      rw [e]
      exact mul_nonneg (by linarith) he.le
  intro t ht
  have h := hmono ⟨le_refl 0, ht.1.trans ht.2⟩ ht ht.1
  simp only [mul_zero, neg_zero, Real.exp_zero, mul_one] at h
  have hE := Real.exp_pos (μ * t)
  have hEE : Real.exp (-(μ * t)) * Real.exp (μ * t) = 1 := by
    rw [← Real.exp_add]
    simp
  have key : (d 0 - c) * Real.exp (μ * t) ≤ d t - c := by
    calc (d 0 - c) * Real.exp (μ * t) ≤ (d t - c) * Real.exp (-(μ * t)) * Real.exp (μ * t) :=
          mul_le_mul_of_nonneg_right h hE.le
      _ = d t - c := by rw [mul_assoc, hEE, mul_one]
  linarith

/-- The incumbency comparison on a window: if `d' ≥ μ d - Δ` on `[0, T]` (`μ > 0`), then
`d t ≥ Δ/μ + (d 0 - Δ/μ) e^{μ t}` on `[0, T]`. -/
theorem incumbency_window {d d' : ℝ → ℝ} {μ Δ T : ℝ} (hμ : 0 < μ)
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt d (d' t) (Ici 0) t)
    (hrate : ∀ t ∈ Icc 0 T, μ * d t - Δ ≤ d' t) :
    ∀ t ∈ Icc 0 T, Δ / μ + (d 0 - Δ / μ) * Real.exp (μ * t) ≤ d t := by
  have hμ0 : μ ≠ 0 := hμ.ne'
  have hc : μ * (Δ / μ) = Δ := by field_simp
  refine exp_lower_window hd (fun t ht => ?_)
  have h1 := hrate t ht
  have h2 : μ * (d t - Δ / μ) = μ * d t - Δ := by rw [mul_sub, hc]
  rw [h2]
  exact h1

/-- **THE INCUMBENT HOLDS.** If the lead `d = r₁ - r₂` obeys `d' ≥ μ d - Δ` for all `t ≥ 0`, with `μ > 0` (the lead
feeds itself) and `Δ ≥ 0` (the incumbent's drive lower by at most `Δ`), and `d 0 > Δ/μ`, then
`d t ≥ Δ/μ + (d 0 - Δ/μ) e^{μ t} > Δ/μ ≥ 0` for all `t ≥ 0`: the challenger never overtakes. -/
theorem incumbency_margin {d d' : ℝ → ℝ} {μ Δ : ℝ} (hμ : 0 < μ) (hΔ : 0 ≤ Δ)
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt d (d' t) (Ici 0) t)
    (hrate : ∀ t, 0 ≤ t → μ * d t - Δ ≤ d' t) (h0 : Δ / μ < d 0) :
    ∀ t, 0 ≤ t → Δ / μ + (d 0 - Δ / μ) * Real.exp (μ * t) ≤ d t ∧ Δ / μ < d t ∧ 0 < d t := by
  intro t ht
  have h := incumbency_window (T := t) hμ hd (fun s hs => hrate s hs.1) t ⟨ht, le_rfl⟩
  have hc0 : 0 ≤ Δ / μ := div_nonneg hΔ hμ.le
  have hpos : 0 < (d 0 - Δ / μ) * Real.exp (μ * t) := mul_pos (by linarith) (Real.exp_pos _)
  exact ⟨h, by linarith, by linarith⟩

/-- **INCUMBENCY FROM THE FACTOR (a bootstrap).** If the lead obeys `d' = m d + c` with the factor `m ≥ μ > 0` wherever
the incumbent leads on `[0, T]` and `c ≥ -Δ` there (`Δ ≥ 0`), an incumbent ahead by more than `Δ/μ` at the onset
leads on the whole window, by at least `Δ/μ + (d 0 - Δ/μ) e^{μ t}`. (A barrier `Δ/μ + β e^{μ t / 2}` shows the lead
never falls to `Δ/μ`, so the factor's bound is used only where the incumbent leads.) -/
theorem incumbency_of_factor {d m c : ℝ → ℝ} {μ Δ T : ℝ} (hμ : 0 < μ) (hΔ : 0 ≤ Δ)
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt d (m t * d t + c t) (Ici 0) t)
    (hm : ∀ t ∈ Icc 0 T, 0 < d t → μ ≤ m t) (hc : ∀ t ∈ Icc 0 T, -Δ ≤ c t) (h0 : Δ / μ < d 0) :
    ∀ t ∈ Icc 0 T, Δ / μ + (d 0 - Δ / μ) * Real.exp (μ * t) ≤ d t ∧ 0 < d t := by
  have hμ0 : μ ≠ 0 := hμ.ne'
  have hμc : μ * (Δ / μ) = Δ := by field_simp
  have hc0 : 0 ≤ Δ / μ := div_nonneg hΔ hμ.le
  set β := (d 0 - Δ / μ) / 2 with hβdef
  have hβ : 0 < β := by rw [hβdef]; linarith
  have hbar : ∀ t, HasDerivAt (fun t => Δ / μ + β * Real.exp (μ / 2 * t))
      (β * (Real.exp (μ / 2 * t) * (μ / 2))) t := by
    intro t
    have h := (((hasDerivAt_id' t).const_mul (μ / 2)).exp.const_mul β).const_add (Δ / μ)
    rw [mul_one] at h
    exact h
  have hlow : ∀ t ∈ Icc 0 T, Δ / μ + β * Real.exp (μ / 2 * t) ≤ d t := by
    intro t ht
    exact image_le_of_deriv_right_lt_deriv_boundary' (a := 0) (b := T)
      (f := fun t => Δ / μ + β * Real.exp (μ / 2 * t)) (f' := fun t => β * (Real.exp (μ / 2 * t) * (μ / 2)))
      (B := d) (B' := fun t => m t * d t + c t)
      (fun s _ => (hbar s).continuousAt.continuousWithinAt)
      (fun s _ => (hbar s).hasDerivWithinAt)
      (show Δ / μ + β * Real.exp (μ / 2 * 0) ≤ d 0 by
        rw [mul_zero, Real.exp_zero, mul_one, hβdef]
        linarith)
      (fun s hs => ((hd s hs.1).continuousWithinAt).mono Icc_subset_Ici_self)
      (fun s hs => (hd s hs.1).mono (Ici_subset_Ici.mpr hs.1))
      (fun s hs hfs => by
        have hfs' : Δ / μ + β * Real.exp (μ / 2 * s) = d s := hfs
        have hE := Real.exp_pos (μ / 2 * s)
        have hβE : 0 < β * Real.exp (μ / 2 * s) := mul_pos hβ hE
        have hds : 0 < d s := by linarith
        have hms := hm s (Ico_subset_Icc_self hs) hds
        have hcs := hc s (Ico_subset_Icc_self hs)
        have h1 : μ * d s ≤ m s * d s := mul_le_mul_of_nonneg_right hms hds.le
        have h2 : μ * d s = Δ + μ * (β * Real.exp (μ / 2 * s)) := by
          rw [← hfs', mul_add, hμc]
        show β * (Real.exp (μ / 2 * s) * (μ / 2)) < m s * d s + c s
        nlinarith [mul_pos hμ hβE])
      ht
  have hgt : ∀ t ∈ Icc 0 T, Δ / μ < d t := fun t ht => by
    have h1 := hlow t ht
    have h2 := mul_pos hβ (Real.exp_pos (μ / 2 * t))
    linarith
  intro t ht
  have hw := incumbency_window (T := T) (d' := fun t => m t * d t + c t) hμ hd
    (fun s hs => by
      have hds : 0 < d s := lt_of_le_of_lt hc0 (hgt s hs)
      have h1 := hm s hs hds
      have h2 := hc s hs
      have h3 : μ * d s ≤ m s * d s := mul_le_mul_of_nonneg_right h1 hds.le
      show μ * d s - Δ ≤ m s * d s + c s
      linarith) t ht
  exact ⟨hw, lt_of_le_of_lt hc0 (hgt t ht)⟩

/-- The chord slope of a law `G · S` between `a` and `b` (`0` at `a = b`, by the convention `x / 0 = 0`). -/
noncomputable def chordRate {σ : Type*} (G : ℝ → σ → ℝ) (a b : ℝ) (s : σ) : ℝ := (G a s - G b s) / (a - b)

/-- `G a s - G b s = (a - b) · chordRate G a b s`, ties included. -/
theorem chord_mul {σ : Type*} (G : ℝ → σ → ℝ) (a b : ℝ) (s : σ) :
    G a s - G b s = (a - b) * chordRate G a b s := by
  unfold chordRate
  rcases eq_or_ne a b with h | h
  · subst h
    simp
  · have h' : a - b ≠ 0 := sub_ne_zero.mpr h
    field_simp

/-- For the organism's law the chord slope is the race rate. -/
theorem chordRate_unitLaw {e κ a b S : ℝ} (h : a ≠ b) :
    chordRate (unitLaw e κ) a b S = raceRate e κ a b S := by
  have h' : a - b ≠ 0 := sub_ne_zero.mpr h
  unfold chordRate
  rw [race_diff_factor]
  field_simp

/-- **THE LEAD'S LAW.** Two units with one law and one signal: the lead `d = r₁ - r₂` obeys
`d' = chordRate G r₁ r₂ S · d + (h₁ - h₂)`. -/
theorem lead_law_chord {σ : Type*} {G : ℝ → σ → ℝ} {S : ℝ → σ} {h₁ h₂ r₁ r₂ : ℝ → ℝ}
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (G (r₁ t) (S t) + h₁ t) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (G (r₂ t) (S t) + h₂ t) (Ici 0) t) :
    ∀ t, 0 ≤ t → HasDerivWithinAt (fun t => r₁ t - r₂ t)
      (chordRate G (r₁ t) (r₂ t) (S t) * (r₁ t - r₂ t) + (h₁ t - h₂ t)) (Ici 0) t := by
  intro t ht
  convert (hr₁ t ht).sub (hr₂ t ht) using 1
  have := chord_mul G (r₁ t) (r₂ t) (S t)
  linarith

/-- **THE INCUMBENT HOLDS THE RACE.** Two units with one law `G` and one signal `S`: if on a window `[0, T]` the chord
slope of `G` between the two amplitudes stays at least `μ > 0` while the incumbent leads, and the challenger's drive
exceeds the incumbent's by at most `Δ ≥ 0`, an incumbent ahead by more than `Δ/μ` at the onset leads on the whole
window, by at least `Δ/μ + (d 0 - Δ/μ) e^{μ t}`. -/
theorem incumbent_holds {σ : Type*} {G : ℝ → σ → ℝ} {S : ℝ → σ} {h₁ h₂ r₁ r₂ : ℝ → ℝ} {μ Δ T : ℝ}
    (hμ : 0 < μ) (hΔ : 0 ≤ Δ)
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (G (r₁ t) (S t) + h₁ t) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (G (r₂ t) (S t) + h₂ t) (Ici 0) t)
    (hrate : ∀ t ∈ Icc 0 T, r₂ t < r₁ t → μ ≤ chordRate G (r₁ t) (r₂ t) (S t))
    (hdrive : ∀ t ∈ Icc 0 T, h₂ t - h₁ t ≤ Δ) (h0 : Δ / μ < r₁ 0 - r₂ 0) :
    ∀ t ∈ Icc 0 T, Δ / μ + (r₁ 0 - r₂ 0 - Δ / μ) * Real.exp (μ * t) ≤ r₁ t - r₂ t ∧ r₂ t < r₁ t := by
  have h := incumbency_of_factor (d := fun t => r₁ t - r₂ t) (m := fun t => chordRate G (r₁ t) (r₂ t) (S t))
    (c := fun t => h₁ t - h₂ t) (T := T) hμ hΔ (lead_law_chord hr₁ hr₂)
    (fun t ht hpos => hrate t ht (by have : 0 < r₁ t - r₂ t := hpos; linarith))
    (fun t ht => by have := hdrive t ht; show -Δ ≤ h₁ t - h₂ t; linarith) h0
  intro t ht
  obtain ⟨h1, h2⟩ := h t ht
  have h2' : 0 < r₁ t - r₂ t := h2
  exact ⟨h1, by linarith⟩

/-- **THE INCUMBENT HOLDS, FOR THE ORGANISM'S LAW.** With `G = unitLaw e κ` the chord slope is `raceRate`: if the race
rate stays at least `μ > 0` on `[0, T]` while the incumbent leads, and the challenger is stronger by at most `Δ`, an
incumbent ahead by more than `Δ/μ` keeps the lead on the window. -/
theorem organism_incumbent_holds {e κ μ Δ T : ℝ} {S h₁ h₂ r₁ r₂ : ℝ → ℝ} (hμ : 0 < μ) (hΔ : 0 ≤ Δ)
    (hr₁ : ∀ t, 0 ≤ t → HasDerivWithinAt r₁ (unitLaw e κ (r₁ t) (S t) + h₁ t) (Ici 0) t)
    (hr₂ : ∀ t, 0 ≤ t → HasDerivWithinAt r₂ (unitLaw e κ (r₂ t) (S t) + h₂ t) (Ici 0) t)
    (hrate : ∀ t ∈ Icc 0 T, r₂ t < r₁ t → μ ≤ raceRate e κ (r₁ t) (r₂ t) (S t))
    (hdrive : ∀ t ∈ Icc 0 T, h₂ t - h₁ t ≤ Δ) (h0 : Δ / μ < r₁ 0 - r₂ 0) :
    ∀ t ∈ Icc 0 T, Δ / μ + (r₁ 0 - r₂ 0 - Δ / μ) * Real.exp (μ * t) ≤ r₁ t - r₂ t ∧ r₂ t < r₁ t :=
  incumbent_holds (G := unitLaw e κ) hμ hΔ hr₁ hr₂
    (fun t ht hlt => by rw [chordRate_unitLaw hlt.ne']; exact hrate t ht hlt) hdrive h0

/-- **THE CHALLENGER OVERTAKES (the converse).** If `d' ≤ μ d - Δ` for all `t ≥ 0` (`μ > 0`) and
`0 ≤ d 0 < Δ/μ`, then `d t ≤ Δ/μ - (Δ/μ - d 0) e^{μ t}`, `d` falls to `0` by the time
`t* = (1/μ) log(Δ / (Δ - μ d 0))`, and the challenger leads at every `t > t*`. -/
theorem challenger_overtakes {d d' : ℝ → ℝ} {μ Δ : ℝ} (hμ : 0 < μ)
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt d (d' t) (Ici 0) t)
    (hrate : ∀ t, 0 ≤ t → d' t ≤ μ * d t - Δ) (h0 : 0 ≤ d 0) (hlt : d 0 < Δ / μ) :
    (∀ t, 0 ≤ t → d t ≤ Δ / μ - (Δ / μ - d 0) * Real.exp (μ * t)) ∧
    (∃ τ ∈ Icc 0 ((1 / μ) * Real.log (Δ / (Δ - μ * d 0))), d τ = 0) ∧
    (∀ t, (1 / μ) * Real.log (Δ / (Δ - μ * d 0)) < t → d t < 0) := by
  have hμ0 : μ ≠ 0 := hμ.ne'
  have hc : μ * (Δ / μ) = Δ := by field_simp
  have hgap : 0 < Δ - μ * d 0 := by
    have : μ * d 0 < μ * (Δ / μ) := mul_lt_mul_of_pos_left hlt hμ
    linarith
  have hμd : 0 ≤ μ * d 0 := mul_nonneg hμ.le h0
  -- the upper bound, from the lower comparison applied to `-d`
  have hbound : ∀ t, 0 ≤ t → d t ≤ Δ / μ - (Δ / μ - d 0) * Real.exp (μ * t) := by
    intro t ht
    have h := exp_lower_window (d := fun s => -d s) (d' := fun s => -d' s) (c := -(Δ / μ)) (T := t)
      (fun s hs => (hd s hs).neg)
      (fun s hs => by
        have h1 := hrate s hs.1
        have h2 : μ * (-d s - -(Δ / μ)) = -(μ * d s) + Δ := by rw [mul_sub, mul_neg, mul_neg, hc]; ring
        show μ * (-d s - -(Δ / μ)) ≤ -d' s
        rw [h2]
        linarith) t ⟨ht, le_rfl⟩
    have h' : -(Δ / μ) + (-d 0 - -(Δ / μ)) * Real.exp (μ * t) ≤ -d t := h
    linarith
  -- the crossing time
  set X := Δ / (Δ - μ * d 0) with hX
  have hX1 : 1 ≤ X := by
    rw [hX, le_div_iff₀ hgap]
    linarith
  have hX0 : 0 < X := by linarith
  have hts0 : 0 ≤ (1 / μ) * Real.log X := mul_nonneg (by positivity) (Real.log_nonneg hX1)
  have hexp_ts : Real.exp (μ * ((1 / μ) * Real.log X)) = X := by
    rw [← mul_assoc, mul_one_div_cancel hμ0, one_mul, Real.exp_log hX0]
  have hkey : (Δ / μ - d 0) * X = Δ / μ := by
    rw [hX]
    field_simp
  have hdts : d ((1 / μ) * Real.log X) ≤ 0 := by
    have := hbound _ hts0
    rw [hexp_ts, hkey] at this
    linarith
  refine ⟨hbound, ?_, ?_⟩
  · have hcont : ContinuousOn d (Icc 0 ((1 / μ) * Real.log X)) := fun s hs =>
      ((hd s hs.1).continuousWithinAt).mono Icc_subset_Ici_self
    obtain ⟨τ, hτ, hτ0⟩ := intermediate_value_Icc' hts0 hcont ⟨hdts, h0⟩
    exact ⟨τ, hτ, hτ0⟩
  · intro t ht
    have ht0 : 0 ≤ t := le_trans hts0 ht.le
    have hmono : Real.exp (μ * ((1 / μ) * Real.log X)) < Real.exp (μ * t) :=
      Real.exp_lt_exp.mpr (mul_lt_mul_of_pos_left ht hμ)
    rw [hexp_ts] at hmono
    have hpos : 0 < Δ / μ - d 0 := by linarith
    have h1 := hbound t ht0
    have h2 : (Δ / μ - d 0) * X < (Δ / μ - d 0) * Real.exp (μ * t) := mul_lt_mul_of_pos_left hmono hpos
    rw [hkey] at h2
    linarith

/-! ## Bounded theorem-graph surface -/

def node_pos_of_deriv_pos_at_zeros : NodeMeta :=
  { decl := ``pos_of_deriv_pos_at_zeros, rung := 0, kind := .proven, root := .mathematics,
    title := "The first-zero argument: a solution on [0, inf) starting at or above 0 with a positive derivative at every zero is positive at every t > 0",
    paper := "RaceLead.lean" }

def node_lead_of_drift_at_ties : NodeMeta :=
  { decl := ``lead_of_drift_at_ties, rung := 0, kind := .proven, root := .mathematics,
    title := "Strict comparison at ties, with no Lipschitz condition: if one solution moves up strictly faster whenever the two tie, a fair start becomes a strict lead at every t > 0",
    paper := "RaceLead.lean" }

def node_lead_of_common : NodeMeta :=
  { decl := ``lead_of_common, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LEAD: two units with one law G and a common signal S, r_i' = G(r_i, S) + h_i: from r_1(0) >= r_2(0) with h_1(t) > h_2(t) for t >= 0, r_1(t) > r_2(t) at every t > 0 (no regularity of G or S needed)",
    paper := "RaceLead.lean; v15/DESIGN.md 11.206; docs/LEAN_ATLAS_2026-11-07.md (c8)" }

def node_lead_pair : NodeMeta :=
  { decl := ``lead_pair, rung := 0, kind := .proven, root := .mathematics,
    title := "The exchange-symmetric pair r_1' = F(t, r_1, r_2) + h_1, r_2' = F(t, r_2, r_1) + h_2: a fair start and h_1 > h_2 give a strict lead at every t > 0",
    paper := "RaceLead.lean" }

def node_largest_leads_all : NodeMeta :=
  { decl := ``largest_leads_all, rung := 0, kind := .proven, root := .mathematics,
    title := "THE RACE PICKS THE LARGEST DRIVE: of n units with one law and one common signal, the one with the strictly largest drive, started at or above every rival, leads every rival at every t > 0",
    paper := "RaceLead.lean; CompetitiveLatch.lean (the race, listed NOT PROVEN there); v15/DESIGN.md 11.206" }

def node_leader_lit_first : NodeMeta :=
  { decl := ``leader_lit_first, rung := 0, kind := .proven, root := .mathematics,
    title := "Under the lead, whenever a rival is at or above a threshold theta the leader is strictly above it and already was at an earlier time: the leader crosses the switching amplitude first",
    paper := "RaceLead.lean; DrivenLighting.lean (r_th)" }

def node_lead_robust : NodeMeta :=
  { decl := ``lead_robust, rung := 0, kind := .proven, root := .mathematics,
    title := "NOISE BELOW HALF THE MARGIN CANNOT FLIP THE RACE: drives h_i + n_i(t) with |n_i| <= eps and h_1 - h_2 > 2 eps keep the lead at every t > 0 from a fair start (lead_robust_n: n units)",
    paper := "RaceLead.lean" }

def node_half_margin_sharp : NodeMeta :=
  { decl := ``half_margin_sharp, rung := 0, kind := .proven, root := .mathematics,
    title := "Half the margin is sharp: the constant noise -eps, +eps with h_1 - h_2 < 2 eps hands the race to the weaker unit at every t > 0, even from a tie",
    paper := "RaceLead.lean" }

def node_organism_margin : NodeMeta :=
  { decl := ``organism_margin, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.63 (RaceCrossing), the home register's drive is about 22 once the senses are up",
                "receipt: SiblingFold.organism_ceiling, same-key siblings sit within 1-2% of the bar (bar/D in (1.01, 1.02))"],
    title := "THE ORGANISM'S MARGIN: siblings driven at 22 and 22(1 + g) keep their order under bounded noise below 22 g/2: 11/100 at a 1% gap, 11/50 at a 2% gap",
    paper := "RaceLead.lean; SiblingFold.lean; RaceCrossing.lean; v15/DESIGN.md 11.63, 11.206" }

def node_race_diff_factor : NodeMeta :=
  { decl := ``race_diff_factor, rung := 0, kind := .proven, root := .mathematics,
    title := "THE ORGANISM'S RACE DIFFERENCE: for G(r, S) = (e - kappa (S - r^2) + r^2 - r^4) r, G(r_1, S) - G(r_2, S) = (r_1 - r_2)(e - kappa S + (1 + kappa)(r_1^2 + r_1 r_2 + r_2^2) - (r_1^4 + r_1^3 r_2 + r_1^2 r_2^2 + r_1 r_2^3 + r_2^4))",
    paper := "RaceLead.lean; DrivenLighting.lean (unit law); SpineInhibition.lean (force)" }

def node_raceRate_split : NodeMeta :=
  { decl := ``raceRate_split, rung := 0, kind := .proven, root := .mathematics,
    title := "With S = r_1^2 + r_2^2 + R, global inhibition adds kappa (r_1 r_2 - R) to the race rate: it feeds a lead between two racers alone; the rest of the body's power slows every lead",
    paper := "RaceLead.lean" }

def node_unitLaw_hasDerivAt : NodeMeta :=
  { decl := ``unitLaw_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "At a tie the race rate is the unit law's own slope e - kappa S + 3(1 + kappa) x^2 - 5 x^4: near a tie a small lead feeds itself exactly where one unit alone is locally unstable",
    paper := "RaceLead.lean" }

def node_unitLaw_eq_neg_phi : NodeMeta :=
  { decl := ``unitLaw_eq_neg_phi, rung := 0, kind := .proven, root := .mathematics,
    title := "At e = -1/5 the race law under global inhibition is minus DrivenLighting's steady drive phi at the decay kappa (S - r^2): its steady states are DrivenLighting's",
    paper := "RaceLead.lean; DrivenLighting.lean (phi)" }

def node_race_diff_unlit : NodeMeta :=
  { decl := ``race_diff_unlit, rung := 0, kind := .proven, root := .mathematics,
    title := "Under lit-only inhibition two units at or below the switching amplitude race at ownRate - kappa S: mutual inhibition adds nothing to the lead until the racers are lit",
    paper := "RaceLead.lean; organism/dynamics.py (lit-only lateral inhibition)" }

def node_race_diff_lit : NodeMeta :=
  { decl := ``race_diff_lit, rung := 0, kind := .proven, root := .mathematics,
    title := "Under lit-only inhibition two lit units race at ownRate + kappa (r_1 r_2 + theta^2 - R): once lit, mutual inhibition feeds the lead (lit_feeding_nonneg: it never works against it)",
    paper := "RaceLead.lean; organism/dynamics.py (lit-only lateral inhibition)" }

def node_unlit_tie_window : NodeMeta :=
  { decl := ``unlit_tie_window, rung := 0, kind := .proven, root := .mathematics,
    title := "THE UNLIT TIE WINDOW: two tied units below the lit threshold with nothing lit race at -5 (x^2 - r_th^4)(x^2 - (1 - r_th^2)^2): the lead grows exactly for r_th^2 < x < 1 - r_th^2 (0.276 to 0.724)",
    paper := "RaceLead.lean; DrivenLighting.lean (r_th)" }

def node_lit_tie_window : NodeMeta :=
  { decl := ``lit_tie_window, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/body.py EXCITABILITY_HIDDEN = -0.2, cubic and quintic 1, UNITS_PER_REGISTER = 2; substrate.py LATERAL_STRENGTH = 4.0 and LIT_THRESHOLD = 2 x 0.526^2 (kappa = 4 lam = 16 with a register's two units moving together)"],
    title := "At the organism's lit-only inhibition (kappa = 16), two tied lit units alone race at -1/5 + 19 x^2 - 5 x^4 + 16 r_th^2 > 0 for r_th <= x <= 2: once lit, the lead feeds itself strongly",
    paper := "RaceLead.lean; organism/dynamics.py; v15/DESIGN.md 11.51" }

def node_global_tie_window : NodeMeta :=
  { decl := ``global_tie_window, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/body.py EXCITABILITY_HIDDEN = -0.2 and substrate.py LATERAL_STRENGTH = 4.0 (DESIGN 11.35: lam 4); kappa = 2 lam = 8 for one unit per register",
                "global inhibition is the spine law A_inh (w1 fast_drift); the v15 organism's lateral inhibition is lit-only (race_diff_unlit, race_diff_lit)"],
    title := "Under global inhibition two tied units alone race at ownRate + kappa x^2; at kappa = 8, e = -1/5 that is -1/5 + 11 x^2 - 5 x^4: the lead grows for 0.14 <= x <= 1.47 and shrinks for x <= 0.13 and x >= 1.48",
    paper := "RaceLead.lean; SpineInhibition.lean; v15/DESIGN.md 11.35" }

def node_global_saturated_rate : NodeMeta :=
  { decl := ``global_saturated_rate, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/body.py EXCITABILITY_HIDDEN = -0.2; substrate.py LATERAL_STRENGTH = 4.0 (kappa = 8 for one unit per register)"],
    title := "Away from a tie the race rate can be negative: under global inhibition at kappa = 8 a saturated incumbent at 1.9 against a quiet challenger at 0.1 has a negative rate, so the linear incumbency bound does not apply there",
    paper := "RaceLead.lean" }

def node_incumbency_margin : NodeMeta :=
  { decl := ``incumbency_margin, rung := 0, kind := .proven, root := .mathematics,
    title := "THE INCUMBENT HOLDS: if the lead obeys d' >= mu d - Delta (mu > 0, Delta >= 0) and d(0) > Delta/mu, then d(t) >= Delta/mu + (d(0) - Delta/mu) e^{mu t} > 0 for all t >= 0",
    paper := "RaceLead.lean; v15/DESIGN.md 11.35 (incumbency 1.33 measured, 1.30-1.43 derived)" }

def node_incumbency_of_factor : NodeMeta :=
  { decl := ``incumbency_of_factor, rung := 0, kind := .proven, root := .mathematics,
    title := "Incumbency from the factor: if d' = m d + c with m >= mu > 0 wherever d > 0 on [0, T] and c >= -Delta, then d(0) > Delta/mu keeps d >= Delta/mu + (d(0) - Delta/mu) e^{mu t} on [0, T] (barrier bootstrap)",
    paper := "RaceLead.lean" }

def node_incumbent_holds : NodeMeta :=
  { decl := ``incumbent_holds, rung := 0, kind := .proven, root := .mathematics,
    title := "THE INCUMBENT HOLDS THE RACE: with one law and one signal, if the chord slope of the law stays >= mu > 0 while the incumbent leads on [0, T] and the challenger is stronger by at most Delta, an incumbent ahead by more than Delta/mu keeps the lead on [0, T]",
    paper := "RaceLead.lean; GapClearance.lean; DrivenLighting.held_out_below" }

def node_organism_incumbent_holds : NodeMeta :=
  { decl := ``organism_incumbent_holds, rung := 0, kind := .proven, root := .mathematics,
    title := "For the organism's law under global inhibition the chord slope is raceRate: an incumbent ahead by more than Delta/mu keeps the race while raceRate >= mu > 0",
    paper := "RaceLead.lean" }

def node_challenger_overtakes : NodeMeta :=
  { decl := ``challenger_overtakes, rung := 0, kind := .proven, root := .mathematics,
    title := "THE CHALLENGER OVERTAKES: if d' <= mu d - Delta and 0 <= d(0) < Delta/mu, then d(t) <= Delta/mu - (Delta/mu - d(0)) e^{mu t}, d reaches 0 by (1/mu) log(Delta/(Delta - mu d(0))), and the challenger leads after that",
    paper := "RaceLead.lean" }

end Foundation.Rung0.RaceLead
