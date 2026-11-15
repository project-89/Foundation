/-
Rung 0 (a substrate design, stated over its own representation) — RIVALS OF ANOTHER KIND: A SLOT THAT IS ANOTHER
ITEM'S HOME, WITH A LOW KEY MATCH ON THIS TARGET'S CUE BUT FULL BAR GAIN 7/5. SUCH A RIVAL IS PRICED BY ITS KEY, NOT BY
ITS GAIN: THE RIGHT HOME LEADS IT BY AT LEAST D₀ (k_lo g_lo − k_cap 7/5). AS BUILT (D₀ = 31.5, k_lo = 0.71, RIGHT GAIN
AT LEAST THE NEUTRAL PLATEAU 17/20, RIVAL KEY AT MOST 7/20) THAT LEAD IS AT LEAST 3.57525, ABOVE THE 3.35475 OF
RaceOrderCertificate's `order_race_as_built`, SO THE SAME ρ ≥ 17/5 AND THE SAME FLIP BOUND 1/2500 APPLY.

RaceOrderCertificate (DESIGN 11.214) counts as rivals the target's wrong homes, whose key match is about the right
home's and whose gain sits below it on the monotone bar gain: the race is won on order in the gain. A measurement found
rivals that this count does not see: slots that are other items' homes, matching this target's cue weakly but carrying
the full bar gain 7/5 (they are on their own lift plateau). For these the gain lead is negative; what decides the race
is the key. This file prices them, and states the certificate when some slots are left out of the counted rivals.

WHAT IS PROVEN (kernel-checked; Mathlib and the canon RaceOrderCertificate, RaceNoise; no new axiom, no sorry):
* `drive_lead_of_low_key` (THE DRIVE LEAD OVER A LOW-KEY RIVAL): drives D₀ k g; right home with key k_r ≥ k_lo ≥ 0 and
  gain g_r ≥ g_lo ≥ 0; rival with key 0 ≤ k_x ≤ k_cap and gain 0 ≤ g_x ≤ 7/5; D₀ ≥ 0. The drive lead
  D₀ k_r g_r − D₀ k_x g_x is at least D₀ (k_lo g_lo − k_cap 7/5). No gain lead is assumed.
* `low_key_cap_iff` (THE THRESHOLD, AND IT IS THE LARGEST): for D₀ > 0, every configuration allowed by the hypotheses of
  `drive_lead_of_low_key` has drive lead at least D₀ k_lo γ if and only if k_cap ≤ (5/7) k_lo (g_lo − γ) (`lowKeyCap`).
  The bound of `drive_lead_of_low_key` is attained (right home at k_lo, g_lo; rival at k_cap, 7/5), so no larger cap
  works. `low_key_threshold_sharp`: past the threshold that configuration's lead is below D₀ k_lo γ.
* `lowKeyCap_as_built`: at k_lo = 0.71, γ = 3/20 the threshold is 71/200 = 0.355 on the neutral plateau (g_lo = 17/20),
  639/2800 ≈ 0.228 on the floor (g_lo = 3/5) and 71/112 ≈ 0.634 on the lift (g_lo = 7/5). The cap 7/20 = 0.35 asked
  for here is below 0.355 by 1/200.
* `low_key_as_built`: D₀ = 31.5, k_r ≥ 0.71, g_r ≥ 17/20, 0 ≤ k_x ≤ 7/20, 0 ≤ g_x ≤ 7/5: the drive lead is at least
  31.5 · 0.71 · 3/20 = 3.35475, its fair-start ratio (race rate 9, thermal spread √(1/5)) is at least 17/5, and the
  rival flips the race with probability at most 1/2500. The last bound reuses the canon `order_race_as_built` through
  the monotonicity of the ratio in the drive gap (RaceNoise's `ratio_mono_gap`) and of Φ; the exponential bound is not
  re-proven.
* `order_certificate_excluded` (THE CERTIFICATE WITH EXCLUDED SLOTS): if the right home wins whenever the gain lead holds,
  no counted rival flips the race and no excluded slot wins (P(win) ≥ P(lead) − P(counted flip) − P(excluded wins)),
  the counted flips are at most n_W φ, the chance that an excluded slot wins is at most u, and a right-class winner
  answers right with probability q ≥ 0, then the accuracy is at least q (P(lead) − n_W φ − u).
  `order_certificate_of_excluded`: the canon `order_certificate` is the case u = 0, φ = Φ(−ρ).
* `order_certificate_mixed`: with n_X low-key rivals counted alongside the n_W wrong homes, each priced at φ, the accuracy
  is at least q (P(lead and right gain ≥ 17/20) − (n_W + n_X) φ).
* `flip_sum_as_built`, `order_certificate_mixed_as_built`: as built, if every counted wrong home's drive lead is at least
  3.35475 and every low-key rival satisfies the hypotheses of `low_key_as_built`, and each counted flip is priced by
  RaceNoise's Φ(−ρ) at its own drive lead (a union bound, a hypothesis), the accuracy is at least
  q (P(lead and right gain ≥ 17/20) − (n_W + n_X)/2500).

SCOPE (what is NOT shown). As in RaceOrderCertificate: the race is RaceNoise's pairwise flip with a union over the
counted rivals (no theorem for the many-unit race), and P(lead), q, n_W, n_X and the event probabilities are
measurements (hypotheses). That a low-key rival's key match is at most 7/20 and its gain at most 7/5 is the
measurement's description, taken as hypotheses; how many such rivals there are, and how often the right home's gain
reaches the neutral plateau, are not derived. The as-built margin is thin: the cap 7/20 is 1/200 below the threshold
0.355, so a rival key of 0.36 against a right home exactly at key 0.71 on the neutral plateau already gives a drive
lead below 3.35475 (by `low_key_threshold_sharp`; the lead stays positive up to a rival key of about 0.431, arithmetic
only). A right home below the neutral plateau (gain on the drop ramp) is not covered by `low_key_as_built`; there the
threshold falls with g_lo by `lowKeyCap`. The excluded-slot term u is a hypothesis; nothing here bounds it.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.RaceOrderCertificate

namespace Foundation.Rung0.RaceLowKey

open Foundation.Meta
open Foundation.Rung0

/-- **THE DRIVE LEAD OVER A LOW-KEY RIVAL.** With drives `D₀ k g`, a right home with key `k_r ≥ k_lo ≥ 0` and gain
`g_r ≥ g_lo ≥ 0`, and a rival with key `0 ≤ k_x ≤ k_cap` and gain `0 ≤ g_x ≤ 7/5`, the drive lead is at least
`D₀ (k_lo g_lo − k_cap 7/5)`. The rival may carry the full bar gain; no gain lead is assumed. -/
theorem drive_lead_of_low_key {D0 klo kr glo gr kcap kx gx : ℝ} (hD : 0 ≤ D0) (hk : 0 ≤ klo) (hkr : klo ≤ kr)
    (hg : 0 ≤ glo) (hgr : glo ≤ gr) (hkx0 : 0 ≤ kx) (hkx : kx ≤ kcap) (hgx0 : 0 ≤ gx) (hgx : gx ≤ 7 / 5) :
    D0 * (klo * glo - kcap * (7 / 5)) ≤ D0 * kr * gr - D0 * kx * gx := by
  have h1 : klo * glo ≤ kr * gr := mul_le_mul hkr hgr hg (hk.trans hkr)
  have h2 : kx * gx ≤ kcap * (7 / 5) := mul_le_mul hkx hgx hgx0 (hkx0.trans hkx)
  calc D0 * (klo * glo - kcap * (7 / 5)) ≤ D0 * (kr * gr - kx * gx) :=
        mul_le_mul_of_nonneg_left (by linarith) hD
    _ = D0 * kr * gr - D0 * kx * gx := by ring

/-- The largest rival key cap at which a low-key rival still trails by `D₀ k_lo γ`: `(5/7) k_lo (g_lo − γ)`. -/
noncomputable def lowKeyCap (klo glo γ : ℝ) : ℝ := 5 / 7 * klo * (glo - γ)

/-- The worst-case bound of `drive_lead_of_low_key` is at least `D₀ k_lo γ` exactly when `k_cap ≤ lowKeyCap`. -/
theorem low_key_threshold_iff {D0 klo glo kcap γ : ℝ} (hD : 0 < D0) :
    D0 * (klo * γ) ≤ D0 * (klo * glo - kcap * (7 / 5)) ↔ kcap ≤ lowKeyCap klo glo γ := by
  unfold lowKeyCap
  constructor
  · intro h
    have h' := le_of_mul_le_mul_left h hD
    linarith
  · intro h
    exact mul_le_mul_of_nonneg_left (by linarith) hD.le

/-- **PAST THE THRESHOLD THE BOUND FAILS.** If `k_cap > (5/7) k_lo (g_lo − γ)`, the configuration with the right home at
`(k_lo, g_lo)` and the rival at `(k_cap, 7/5)` has drive lead below `D₀ k_lo γ`. -/
theorem low_key_threshold_sharp {D0 klo glo kcap γ : ℝ} (hD : 0 < D0) (hcap : lowKeyCap klo glo γ < kcap) :
    D0 * klo * glo - D0 * kcap * (7 / 5) < D0 * (klo * γ) := by
  unfold lowKeyCap at hcap
  have h : klo * glo - kcap * (7 / 5) < klo * γ := by linarith
  have h2 := mul_lt_mul_of_pos_left h hD
  linarith

/-- **THE THRESHOLD IS THE LARGEST CAP.** For `D₀ > 0`, `k_lo, g_lo, k_cap ≥ 0`: every right home with key at least
`k_lo` and gain at least `g_lo` leads every rival with key in `[0, k_cap]` and gain in `[0, 7/5]` by at least
`D₀ k_lo γ` if and only if `k_cap ≤ (5/7) k_lo (g_lo − γ)`. -/
theorem low_key_cap_iff {D0 klo glo kcap γ : ℝ} (hD : 0 < D0) (hk : 0 ≤ klo) (hg : 0 ≤ glo) (hcap0 : 0 ≤ kcap) :
    (∀ kr gr kx gx : ℝ, klo ≤ kr → glo ≤ gr → 0 ≤ kx → kx ≤ kcap → 0 ≤ gx → gx ≤ 7 / 5 →
        D0 * (klo * γ) ≤ D0 * kr * gr - D0 * kx * gx) ↔ kcap ≤ lowKeyCap klo glo γ := by
  constructor
  · intro h
    by_contra hc
    have hlt := low_key_threshold_sharp hD (not_le.mp hc)
    have hh := h klo glo kcap (7 / 5) le_rfl le_rfl hcap0 le_rfl (by norm_num) le_rfl
    linarith
  · intro hc kr gr kx gx hkr hgr hkx0 hkx hgx0 hgx
    exact ((low_key_threshold_iff hD).2 hc).trans
      (drive_lead_of_low_key hD.le hk hkr hg hgr hkx0 hkx hgx0 hgx)

/-- **THE THRESHOLD AS BUILT.** At `k_lo = 0.71` and the canon's gain lead `γ = 3/20`: `71/200 = 0.355` on the neutral
plateau (`g_lo = 17/20`), `639/2800` on the floor (`3/5`), `71/112` on the lift (`7/5`); the cap `7/20` is below
`0.355`. -/
theorem lowKeyCap_as_built :
    lowKeyCap (71 / 100) (17 / 20) (3 / 20) = 71 / 200 ∧ lowKeyCap (71 / 100) (3 / 5) (3 / 20) = 639 / 2800 ∧
      lowKeyCap (71 / 100) (7 / 5) (3 / 20) = 71 / 112 ∧ (7 / 20 : ℝ) < lowKeyCap (71 / 100) (17 / 20) (3 / 20) := by
  unfold lowKeyCap
  norm_num

/-- **A LOW-KEY RIVAL, AS BUILT.** `D₀ = 31.5`; right home with key at least `0.71` and gain at least `17/20` (the
neutral plateau); rival with key in `[0, 7/20]` and gain in `[0, 7/5]`. The drive lead is at least
`31.5 · 0.71 · 3/20 = 3.35475` (the lead of `order_race_as_built`), its fair-start ratio at race rate 9 and thermal
spread `√(1/5)` is at least `17/5`, and the rival flips the race with probability at most `1/2500`. -/
theorem low_key_as_built {kr gr kx gx : ℝ} (hkr : 71 / 100 ≤ kr) (hgr : 17 / 20 ≤ gr) (hkx0 : 0 ≤ kx)
    (hkx : kx ≤ 7 / 20) (hgx0 : 0 ≤ gx) (hgx : gx ≤ 7 / 5) :
    63 / 2 * (71 / 100) * (3 / 20) ≤ 63 / 2 * kr * gr - 63 / 2 * kx * gx ∧
      17 / 5 ≤ RaceNoise.fairRatio (63 / 2 * kr * gr - 63 / 2 * kx * gx) 9 (Real.sqrt (1 / 5)) ∧
      RaceNoise.Phi (-RaceNoise.fairRatio (63 / 2 * kr * gr - 63 / 2 * kx * gx) 9 (Real.sqrt (1 / 5)))
        ≤ 1 / 2500 := by
  have hs5 : 0 < Real.sqrt (1 / 5) := Real.sqrt_pos.2 (by norm_num)
  have hb := drive_lead_of_low_key (D0 := 63 / 2) (klo := 71 / 100) (glo := 17 / 20) (kcap := 7 / 20)
    (by norm_num) (by norm_num) hkr (by norm_num) hgr hkx0 hkx hgx0 hgx
  have hlead : 63 / 2 * (71 / 100) * (3 / 20) ≤ 63 / 2 * kr * gr - 63 / 2 * kx * gx := by
    have : (63 / 2 * (71 / 100) * (3 / 20) : ℝ) ≤ 63 / 2 * (71 / 100 * (17 / 20) - 7 / 20 * (7 / 5)) := by
      norm_num
    linarith
  have hmono : RaceNoise.fairRatio (63 / 2 * (71 / 100) * (3 / 20)) 9 (Real.sqrt (1 / 5))
      ≤ RaceNoise.fairRatio (63 / 2 * kr * gr - 63 / 2 * kx * gx) 9 (Real.sqrt (1 / 5)) :=
    (RaceNoise.ratio_mono_gap (μ := 9) (σ := Real.sqrt (1 / 5)) (by norm_num) hs5).monotone hlead
  have hρ0 : 17 / 5 ≤ RaceNoise.fairRatio (63 / 2 * (71 / 100) * (3 / 20)) 9 (Real.sqrt (1 / 5)) := by
    unfold RaceNoise.fairRatio
    rw [le_div_iff₀ hs5]
    exact RaceOrderCertificate.mul_sqrt_le (by norm_num) (by norm_num) (by norm_num)
  refine ⟨hlead, hρ0.trans hmono, ?_⟩
  exact (RaceNoise.Phi_mono (neg_le_neg hmono)).trans RaceOrderCertificate.order_race_as_built

/-- **THE ORDER CERTIFICATE WITH EXCLUDED SLOTS.** If the right home wins whenever the gain lead holds, no counted rival
flips the race and no excluded slot wins (`P(win) ≥ P(lead) − P(counted flip) − P(excluded wins)`), the counted flips
are at most `n_W φ`, an excluded slot wins with probability at most `u`, and a right-class winner answers right with
probability `q ≥ 0`, then the accuracy is at least `q (P(lead) − n_W φ − u)`. -/
theorem order_certificate_excluded {acc q pWin pG pF pU φ u : ℝ} {nW : ℕ} (hq : 0 ≤ q) (hacc : q * pWin ≤ acc)
    (hwin : pG - pF - pU ≤ pWin) (hF : pF ≤ nW * φ) (hU : pU ≤ u) :
    q * (pG - nW * φ - u) ≤ acc := by
  have h : pG - nW * φ - u ≤ pWin := by linarith
  exact (mul_le_mul_of_nonneg_left h hq).trans hacc

/-- The canon certificate (`RaceOrderCertificate.order_certificate`) is the case with nothing excluded: `u = 0`,
`φ = Φ(−ρ)`. -/
theorem order_certificate_of_excluded {acc q pWin pG pF ρ : ℝ} {nW : ℕ} (hq : 0 ≤ q) (hacc : q * pWin ≤ acc)
    (hwin : pG - pF ≤ pWin) (hF : pF ≤ nW * RaceNoise.Phi (-ρ)) :
    q * (pG - nW * RaceNoise.Phi (-ρ)) ≤ acc := by
  have h := order_certificate_excluded (pG := pG) (pF := pF) (pU := 0) (u := 0) hq hacc (by linarith) hF le_rfl
  simpa using h

/-- **THE MIXED CERTIFICATE.** With `n_X` low-key rivals counted beside the `n_W` wrong homes, each flip priced at
`φ`: if `P(win) ≥ P(lead and right gain ≥ 17/20) − P(wrong-home flip) − P(low-key flip)`, the accuracy is at least
`q (P(lead and right gain ≥ 17/20) − (n_W + n_X) φ)`. -/
theorem order_certificate_mixed {acc q pWin pGL pF pFX φ : ℝ} {nW nX : ℕ} (hq : 0 ≤ q) (hacc : q * pWin ≤ acc)
    (hwin : pGL - pF - pFX ≤ pWin) (hF : pF ≤ nW * φ) (hFX : pFX ≤ nX * φ) :
    q * (pGL - ((nW + nX : ℕ) : ℝ) * φ) ≤ acc := by
  have h : pGL - ((nW + nX : ℕ) : ℝ) * φ ≤ pWin := by push_cast; linarith
  exact (mul_le_mul_of_nonneg_left h hq).trans hacc

/-- As built, `n` rivals each trailing by a drive lead of at least `3.35475` flip the race with total probability (a
union bound over RaceNoise's pairwise flips) at most `n/2500`. -/
theorem flip_sum_as_built {n : ℕ} (δ : Fin n → ℝ) (hδ : ∀ i, 63 / 2 * (71 / 100) * (3 / 20) ≤ δ i) :
    ∑ i, RaceNoise.Phi (-RaceNoise.fairRatio (δ i) 9 (Real.sqrt (1 / 5))) ≤ n / 2500 := by
  have hs5 : 0 < Real.sqrt (1 / 5) := Real.sqrt_pos.2 (by norm_num)
  have hterm : ∀ i, RaceNoise.Phi (-RaceNoise.fairRatio (δ i) 9 (Real.sqrt (1 / 5))) ≤ 1 / 2500 := by
    intro i
    have hmono : RaceNoise.fairRatio (63 / 2 * (71 / 100) * (3 / 20)) 9 (Real.sqrt (1 / 5))
        ≤ RaceNoise.fairRatio (δ i) 9 (Real.sqrt (1 / 5)) :=
      (RaceNoise.ratio_mono_gap (μ := 9) (σ := Real.sqrt (1 / 5)) (by norm_num) hs5).monotone (hδ i)
    exact (RaceNoise.Phi_mono (neg_le_neg hmono)).trans RaceOrderCertificate.order_race_as_built
  calc ∑ i, RaceNoise.Phi (-RaceNoise.fairRatio (δ i) 9 (Real.sqrt (1 / 5)))
      ≤ ∑ _i : Fin n, (1 / 2500 : ℝ) := Finset.sum_le_sum (fun i _ => hterm i)
    _ = n / 2500 := by simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin]; ring

/-- **THE MIXED CERTIFICATE, AS BUILT.** Counted wrong homes with drive leads `δ_W i ≥ 3.35475`; low-key rivals `j`
with key `k_x j ∈ [0, 7/20]` and gain `g_x j ∈ [0, 7/5]` against a right home with key at least `0.71` and gain at least
`17/20`; each counted flip priced by RaceNoise's `Φ(−ρ)` at its own drive lead (race rate 9, spread `√(1/5)`). Then the
accuracy is at least `q (P(lead and right gain ≥ 17/20) − (n_W + n_X)/2500)`. -/
theorem order_certificate_mixed_as_built {acc q pWin pGL pF pFX kr gr : ℝ} {nW nX : ℕ} (δW : Fin nW → ℝ)
    (kx gx : Fin nX → ℝ) (hq : 0 ≤ q) (hacc : q * pWin ≤ acc) (hwin : pGL - pF - pFX ≤ pWin)
    (hδW : ∀ i, 63 / 2 * (71 / 100) * (3 / 20) ≤ δW i)
    (hF : pF ≤ ∑ i, RaceNoise.Phi (-RaceNoise.fairRatio (δW i) 9 (Real.sqrt (1 / 5))))
    (hkr : 71 / 100 ≤ kr) (hgr : 17 / 20 ≤ gr) (hkx0 : ∀ j, 0 ≤ kx j) (hkx : ∀ j, kx j ≤ 7 / 20)
    (hgx0 : ∀ j, 0 ≤ gx j) (hgx : ∀ j, gx j ≤ 7 / 5)
    (hFX : pFX ≤ ∑ j, RaceNoise.Phi
      (-RaceNoise.fairRatio (63 / 2 * kr * gr - 63 / 2 * kx j * gx j) 9 (Real.sqrt (1 / 5)))) :
    q * (pGL - ((nW + nX : ℕ) : ℝ) * (1 / 2500)) ≤ acc := by
  have hW := flip_sum_as_built δW hδW
  have hX := flip_sum_as_built (fun j => 63 / 2 * kr * gr - 63 / 2 * kx j * gx j)
    (fun j => (low_key_as_built hkr hgr (hkx0 j) (hkx j) (hgx0 j) (hgx j)).1)
  refine order_certificate_mixed (φ := 1 / 2500) hq hacc hwin ?_ ?_
  · calc pF ≤ _ := hF
      _ ≤ nW / 2500 := hW
      _ = nW * (1 / 2500) := by ring
  · calc pFX ≤ _ := hFX
      _ ≤ nX / 2500 := hX
      _ = nX * (1 / 2500) := by ring

/-! ## Bounded theorem-graph surface -/

def node_drive_lead_of_low_key : NodeMeta :=
  { decl := ``drive_lead_of_low_key, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DRIVE LEAD OVER A LOW-KEY RIVAL: with drives D0 k g, a right home with key >= k_lo and gain >= g_lo leads a rival with key <= k_cap and full bar gain 7/5 by at least D0 (k_lo g_lo - k_cap 7/5); no gain lead assumed",
    paper := "RaceLowKey.lean; RaceOrderCertificate.lean (drive_lead_of_gain_lead)" }

def node_low_key_cap_iff : NodeMeta :=
  { decl := ``low_key_cap_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE THRESHOLD IS THE LARGEST CAP: every allowed low-key rival trails by at least D0 k_lo gamma if and only if k_cap <= (5/7) k_lo (g_lo - gamma)",
    paper := "RaceLowKey.lean" }

def node_low_key_threshold_sharp : NodeMeta :=
  { decl := ``low_key_threshold_sharp, rung := 0, kind := .proven, root := .mathematics,
    title := "Past the threshold (5/7) k_lo (g_lo - gamma) the worst-case configuration (right home at k_lo, g_lo; rival at k_cap, 7/5) trails by less than D0 k_lo gamma",
    paper := "RaceLowKey.lean" }

def node_lowKeyCap_as_built : NodeMeta :=
  { decl := ``lowKeyCap_as_built, rung := 0, kind := .proven, root := .unrooted,
    title := "At k_lo = 0.71 and gamma = 3/20 the low-key threshold is 0.355 on the neutral plateau, 639/2800 on the floor, 71/112 on the lift; the cap 7/20 is below 0.355",
    paper := "RaceLowKey.lean",
    imports := ["receipt: key match 0.71 and gain lead 3/20 (DepthLaw's and RaceOrderCertificate's as-built constants)"] }

def node_low_key_as_built : NodeMeta :=
  { decl := ``low_key_as_built, rung := 0, kind := .proven, root := .unrooted,
    title := "As built a low-key rival (key <= 7/20, gain <= 7/5) against a right home with key >= 0.71 on or above the neutral plateau trails by a drive lead >= 3.35475, rho >= 17/5, and flips the race with probability at most 1/2500",
    paper := "RaceLowKey.lean; RaceOrderCertificate.lean (order_race_as_built)",
    imports := ["receipt: D0 = 31.5, key match 0.71, race rate 9, thermal spread sqrt(1/5) (DepthLaw's as-built constants)",
                "measurement: the low-key rivals' key match is at most 7/20 and their gain at most 7/5 (hypotheses)"] }

def node_order_certificate_excluded : NodeMeta :=
  { decl := ``order_certificate_excluded, rung := 0, kind := .proven, root := .mathematics,
    title := "THE ORDER CERTIFICATE WITH EXCLUDED SLOTS: the accuracy is at least q (P(lead) - n_W phi - u) when the counted flips are at most n_W phi and an excluded slot wins with probability at most u",
    paper := "RaceLowKey.lean; RaceOrderCertificate.lean (order_certificate)",
    imports := ["P(lead), q, n_W, phi and u measured or bounded elsewhere (hypotheses)"] }

def node_order_certificate_of_excluded : NodeMeta :=
  { decl := ``order_certificate_of_excluded, rung := 0, kind := .proven, root := .mathematics,
    title := "The canon order certificate is the excluded-slot certificate with nothing excluded (u = 0, phi = Phi(-rho))",
    paper := "RaceLowKey.lean; RaceOrderCertificate.lean" }

def node_order_certificate_mixed : NodeMeta :=
  { decl := ``order_certificate_mixed, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MIXED CERTIFICATE: with n_X low-key rivals counted beside the n_W wrong homes, the accuracy is at least q (P(lead and right gain >= 17/20) - (n_W + n_X) phi)",
    paper := "RaceLowKey.lean",
    imports := ["P(lead and right gain >= 17/20), q, n_W, n_X measured (hypotheses)"] }

def node_flip_sum_as_built : NodeMeta :=
  { decl := ``flip_sum_as_built, rung := 0, kind := .proven, root := .unrooted,
    title := "As built n rivals each trailing by a drive lead of at least 3.35475 have summed pairwise flip probability at most n/2500",
    paper := "RaceLowKey.lean; RaceOrderCertificate.lean (order_race_as_built)",
    imports := ["receipt: race rate 9, thermal spread sqrt(1/5) (DepthLaw's as-built constants)"] }

def node_order_certificate_mixed_as_built : NodeMeta :=
  { decl := ``order_certificate_mixed_as_built, rung := 0, kind := .proven, root := .unrooted,
    title := "As built, with wrong homes trailing by >= 3.35475 and low-key rivals priced by low_key_as_built, the accuracy is at least q (P(lead and right gain >= 17/20) - (n_W + n_X)/2500)",
    paper := "RaceLowKey.lean",
    imports := ["the race taken as RaceNoise's pairwise flip with a union over the counted rivals (hypothesis)",
                "receipt: D0 = 31.5, key match 0.71, race rate 9, thermal spread sqrt(1/5)",
                "measurement: low-key rivals' key match <= 7/20, gain <= 7/5 (hypotheses)"] }

end Foundation.Rung0.RaceLowKey
