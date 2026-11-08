/-
Rung 0 (a substrate design, stated over its own representation) — THE CERTIFICATE IN THE ORGANISM'S REGIME: THE RACE IS
WON BY ORDER ON THE MONOTONE BAR GAIN. A GAIN LEAD γ OF THE BEST RIGHT HOME OVER EVERY WRONG HOME IS A DRIVE LEAD OF
AT LEAST D₀ (k_lo γ − (k_hi − k_lo) 7/5); RaceNoise PRICES ITS FLIP; SO THE ACCURACY IS AT LEAST
q (P(gain lead ≥ γ) − n_W Φ(−ρ)). AS BUILT A LEAD OF 3/20 FLIPS AT MOST ONCE IN 2,500 PER WRONG HOME.

DESIGN 11.214 (2026-11-08): DepthLaw's certificate (`depth_law`, `depth_certificate_asymptote`) puts the right home on the
bar gain's LIFT plateau (match ≥ 3/10, gain 7/5) against wrong homes at most neutral. At the ladder's measured constants
it is vacuous (bound 0 against accuracies 0.71-0.83): the right home's mean match is about 0 (the NEUTRAL plateau, gain
17/20) and the wrong homes' about −0.95 (the FLOOR, gain 3/5). The organism wins on order. Measured on the tag-0 slice
(scratchpad d1214/order_cert.py): the best right home's gain leads every wrong home's by at least 3/20 at 0.54-0.99 of
the evaluation's target onsets, and q (P(gain lead ≥ 3/20) − n_W Φ(−ρ)) is within 0.01-0.03 of the measured accuracy on
four of six runs (L16 106 at P 160: 0.932 against 0.945) and below it on all six.

WHAT IS PROVEN (kernel-checked; Mathlib and the canon DepthLaw, RaceNoise, AnswerChain; no new axiom, no sorry):
* `gainAB_drop`: on the drop ramp (−3/10 ≤ m ≤ −3/20) the as-built gain is 11/10 + (5/3) m.
* `floor_lead`: a right home at or above a line ℓ on the drop ramp leads a wrong home on the floor by (5/3)(ℓ + 3/10) in
  gain (the neutral line ℓ = −3/20 gives DepthLaw's 1/4).
* `drive_lead_of_gain_lead` (THE DRIVE LEAD OF A GAIN LEAD): with drives D₀ k g(m), keys k_r ≥ k_lo ≥ 0 (right) and
  0 ≤ k_w ≤ k_hi (wrong), a gain lead γ is a drive lead of at least D₀ (k_lo γ − (k_hi − k_lo) 7/5).
* `order_certificate` (THE ORDER CERTIFICATE): if the right home wins whenever the gain lead holds and the race does not
  flip (P(win) ≥ P(lead) − P(flip)), the flips are at most n_W Φ(−ρ), and a right-class winner answers right with
  probability q ≥ 0, then the accuracy is at least q (P(lead) − n_W Φ(−ρ)).
* `order_certificate_chain`: the same with q bounded below by any q̄ ≥ 0 (AnswerChain's share, `chain_eventually_ge`)
  when P(lead) ≥ n_W Φ(−ρ).
* `order_race_as_built`: D₀ = 31.5, equal keys 0.71, race rate 9, thermal spread √(1/5): a gain lead of 3/20 is a drive
  lead of 3.35475 and ρ ≥ 17/5, so Φ(−ρ) ≤ 1/2500 per wrong home (Mathlib's exp partial sums: e^{5.78} ≥ 318).
* `measured_L16_106_P160`: at q = 0.948, P(lead ≥ 3/20) = 0.987, n_W = 16.1 the bound exceeds 0.929 (measured 0.945).

SCOPE (what is NOT shown). The race is taken as RaceNoise's pairwise flip with a union over the wrong homes (no theorem
for the many-unit race; RaceLead's deterministic order holds for one shared law). The key matches enter only through
k_lo ≤ k_r and k_w ≤ k_hi; equal keys are DepthLaw's receipt, and on the two loose runs (L24 106, L32 106) the right home
wins about 98% of onsets while the gain lead holds at only about 60%: there the race is decided by what the bound does not
see (the keys, the incumbent's head start). P(lead), q and n_W are measurements (hypotheses here). How P(lead) and q move
with depth and training is the depth law's question; this file states the certificate in the regime where the organism
actually operates.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DepthLaw
import Foundation.Rung0_Substrate.AnswerChain

namespace Foundation.Rung0.RaceOrderCertificate

open Foundation.Meta
open Foundation.Rung0.DepthLaw

/-- On the drop ramp the as-built gain is affine: `gainAB m = 11/10 + (5/3) m` for `−3/10 ≤ m ≤ −3/20`. -/
theorem gainAB_drop {m : ℝ} (h1 : -(3 / 10) ≤ m) (h2 : m ≤ -(3 / 20)) : gainAB m = 11 / 10 + 5 / 3 * m := by
  have hlift : clip01 ((m - 3 / 20) / (3 / 20)) = 0 :=
    clip01_of_nonpos (by rw [div_le_iff₀ (by norm_num)]; linarith)
  have hd0 : 0 ≤ (-m - 3 / 20) / (3 / 20) := div_nonneg (by linarith) (by norm_num)
  have hd1 : (-m - 3 / 20) / (3 / 20) ≤ 1 := by rw [div_le_one (by norm_num)]; linarith
  have hdrop : clip01 ((-m - 3 / 20) / (3 / 20)) = (-m - 3 / 20) / (3 / 20) := by
    unfold clip01; rw [max_eq_right hd0, min_eq_right hd1]
  rw [gainAB_eq, hlift, hdrop]
  ring

/-- A right home at or above a line `ℓ` on the drop ramp leads a wrong home on the floor by `(5/3)(ℓ + 3/10)` in gain. -/
theorem floor_lead {l mr mw : ℝ} (h1 : -(3 / 10) ≤ l) (h2 : l ≤ -(3 / 20)) (hr : l ≤ mr) (hw : mw ≤ -(3 / 10)) :
    5 / 3 * (l + 3 / 10) ≤ gainAB mr - gainAB mw := by
  obtain ⟨hmono, -, -, hfloor⟩ := barGain_plateaus
  have h := hmono hr
  rw [gainAB_drop h1 h2] at h
  rw [hfloor mw hw]
  linarith

/-- **THE DRIVE LEAD OF A GAIN LEAD.** With drives `D₀ k g(m)`, keys `k_r ≥ k_lo ≥ 0` (right) and `0 ≤ k_w ≤ k_hi`
(wrong, `k_lo ≤ k_hi`), gains in `[0, 7/5]` and a gain lead `g_r − g_w ≥ γ`, the drive lead is at least
`D₀ (k_lo γ − (k_hi − k_lo) 7/5)`. -/
theorem drive_lead_of_gain_lead {D0 klo khi kr kw gr gw γ : ℝ} (hD : 0 < D0) (hk : 0 ≤ klo) (hr : klo ≤ kr)
    (hkk : klo ≤ khi) (hw : kw ≤ khi) (hgr : 0 ≤ gr) (hgw : 0 ≤ gw) (hgw1 : gw ≤ 7 / 5) (hlead : γ ≤ gr - gw) :
    D0 * (klo * γ - (khi - klo) * (7 / 5)) ≤ D0 * kr * gr - D0 * kw * gw := by
  have h1 : klo * gr ≤ kr * gr := mul_le_mul_of_nonneg_right hr hgr
  have h2 : kw * gw ≤ khi * gw := mul_le_mul_of_nonneg_right hw hgw
  have h3 : (khi - klo) * gw ≤ (khi - klo) * (7 / 5) := mul_le_mul_of_nonneg_left hgw1 (by linarith)
  have h4 : klo * γ ≤ klo * (gr - gw) := mul_le_mul_of_nonneg_left hlead hk
  have key : klo * γ - (khi - klo) * (7 / 5) ≤ kr * gr - kw * gw := by nlinarith
  calc D0 * (klo * γ - (khi - klo) * (7 / 5)) ≤ D0 * (kr * gr - kw * gw) := mul_le_mul_of_nonneg_left key hD.le
    _ = D0 * kr * gr - D0 * kw * gw := by ring

/-- **THE ORDER CERTIFICATE.** If the right home wins whenever the gain lead holds and the race does not flip
(`P(win) ≥ P(lead) − P(flip)`), the flips are at most `n_W Φ(−ρ)` and a right-class winner answers right with
probability `q ≥ 0`, the accuracy is at least `q (P(lead) − n_W Φ(−ρ))`. -/
theorem order_certificate {acc q pWin pG pF ρ : ℝ} {nW : ℕ} (hq : 0 ≤ q) (hacc : q * pWin ≤ acc)
    (hwin : pG - pF ≤ pWin) (hF : pF ≤ nW * RaceNoise.Phi (-ρ)) :
    q * (pG - nW * RaceNoise.Phi (-ρ)) ≤ acc := by
  have h : pG - nW * RaceNoise.Phi (-ρ) ≤ pWin := by linarith
  exact (mul_le_mul_of_nonneg_left h hq).trans hacc

/-- The order certificate with the answer quality bounded below by any `q̄ ≥ 0` (for instance AnswerChain's
`q*(ē, w̄) − ε`), when the lead's probability covers the flips. -/
theorem order_certificate_chain {acc q qbar pWin pG pF ρ : ℝ} {nW : ℕ} (hqbar : 0 ≤ qbar) (hq : qbar ≤ q)
    (hacc : q * pWin ≤ acc) (hwin : pG - pF ≤ pWin) (hF : pF ≤ nW * RaceNoise.Phi (-ρ))
    (hcover : nW * RaceNoise.Phi (-ρ) ≤ pG) :
    qbar * (pG - nW * RaceNoise.Phi (-ρ)) ≤ acc :=
  (mul_le_mul_of_nonneg_right hq (by linarith)).trans (order_certificate (hqbar.trans hq) hacc hwin hF)

theorem mul_sqrt_le {c₁ c₂ a b : ℝ} (h1 : 0 ≤ c₁) (h2 : 0 ≤ c₂) (h : c₁ ^ 2 * a ≤ c₂ ^ 2 * b) :
    c₁ * Real.sqrt a ≤ c₂ * Real.sqrt b := by
  have e1 : c₁ * Real.sqrt a = Real.sqrt (c₁ ^ 2 * a) := by rw [Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq h1]
  have e2 : c₂ * Real.sqrt b = Real.sqrt (c₂ ^ 2 * b) := by rw [Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq h2]
  rw [e1, e2]
  exact Real.sqrt_le_sqrt h

/-- **AS BUILT, A GAIN LEAD OF 3/20 RARELY FLIPS.** `D₀ = 31.5`, equal keys `0.71`, race rate 9, thermal spread `√(1/5)`:
the drive lead is `31.5 · 0.71 · 3/20 = 3.35475`, its fair-start ratio at least `17/5`, and each wrong home flips the
race with probability at most `1/2500`. -/
theorem order_race_as_built :
    RaceNoise.Phi (-RaceNoise.fairRatio (63 / 2 * (71 / 100) * (3 / 20)) 9 (Real.sqrt (1 / 5))) ≤ 1 / 2500 := by
  have hs5 : 0 < Real.sqrt (1 / 5) := Real.sqrt_pos.2 (by norm_num)
  have hρ : 17 / 5 ≤ RaceNoise.fairRatio (63 / 2 * (71 / 100) * (3 / 20)) 9 (Real.sqrt (1 / 5)) := by
    unfold RaceNoise.fairRatio
    rw [le_div_iff₀ hs5]
    exact mul_sqrt_le (by norm_num) (by norm_num) (by norm_num)
  have hΦ := RaceNoise.Phi_mono (neg_le_neg hρ)
  have ht := RaceNoise.Phi_neg_le_tail (show (0 : ℝ) < 17 / 5 by norm_num)
  have hexp : Real.exp (-(17 / 5 : ℝ) ^ 2 / 2) ≤ 1 / 318 := by
    rw [show -(17 / 5 : ℝ) ^ 2 / 2 = -(289 / 50) by norm_num, Real.exp_neg]
    have hs := Real.sum_le_exp_of_nonneg (show (0 : ℝ) ≤ 289 / 50 by norm_num) 12
    have hge : (318 : ℝ) ≤ Real.exp (289 / 50) := by
      refine le_trans ?_ hs
      norm_num [Finset.sum_range_succ, Nat.factorial]
    have := inv_anti₀ (by norm_num : (0 : ℝ) < 318) hge
    rw [one_div]
    exact this
  have hpdf := RaceNoise.pdf_le_of hexp
  have h1 : RaceNoise.Phi (-(17 / 5)) ≤ 1 / 318 / (25065 / 10000) / (17 / 5) :=
    ht.trans (div_le_div_of_nonneg_right hpdf (by norm_num))
  have hnum : (1 / 318 / (25065 / 10000) / (17 / 5) : ℝ) ≤ 1 / 2500 := by norm_num
  linarith

/-- Measured, L16 106 tag 0 at P 160 (q = 0.948, P(lead ≥ 3/20) = 0.987, n_W = 16.1 wrong homes): with the as-built
flip bound the certificate exceeds 0.929, against a measured accuracy of 0.945. -/
theorem measured_L16_106_P160 {flip : ℝ} (hflip : flip ≤ 1 / 2500) :
    (929 / 1000 : ℝ) ≤ 948 / 1000 * (987 / 1000 - 161 / 10 * flip) := by
  nlinarith

/-! ## Bounded theorem-graph surface -/

def node_gainAB_drop : NodeMeta :=
  { decl := ``gainAB_drop, rung := 0, kind := .proven, root := .mathematics,
    title := "On the drop ramp (-3/10 <= m <= -3/20) the as-built bar gain is 11/10 + (5/3) m",
    paper := "RaceOrderCertificate.lean; DepthLaw.lean; organism.py gain_rule \"bar\"" }

def node_drive_lead_of_gain_lead : NodeMeta :=
  { decl := ``drive_lead_of_gain_lead, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DRIVE LEAD OF A GAIN LEAD: with drives D0 k g(m), a gain lead gamma of the right home over a wrong home is a drive lead of at least D0 (k_lo gamma - (k_hi - k_lo) 7/5)",
    paper := "RaceOrderCertificate.lean; DESIGN 11.214" }

def node_order_certificate : NodeMeta :=
  { decl := ``order_certificate, rung := 0, kind := .proven, root := .mathematics,
    title := "THE ORDER CERTIFICATE: the accuracy is at least q (P(gain lead >= gamma) - n_W Phi(-rho)) when the race is won on order and priced by RaceNoise",
    paper := "RaceOrderCertificate.lean; DESIGN 11.214 (the certificate in the organism's regime)",
    imports := ["the race taken as RaceNoise's pairwise flip with a union over the wrong homes (hypothesis)",
                "P(lead), q and n_W measured (hypotheses)"] }

def node_order_certificate_chain : NodeMeta :=
  { decl := ``order_certificate_chain, rung := 0, kind := .proven, root := .mathematics,
    title := "The order certificate with the answer quality bounded below by AnswerChain's share",
    paper := "RaceOrderCertificate.lean; AnswerChain.lean; DESIGN 11.214" }

def node_order_race_as_built : NodeMeta :=
  { decl := ``order_race_as_built, rung := 0, kind := .proven, root := .unrooted,
    title := "As built a gain lead of 3/20 (drive lead 3.35475 at D0 = 31.5, keys 0.71) flips the race with probability at most 1/2500 per wrong home",
    paper := "RaceOrderCertificate.lean; DepthLaw.lean (race_as_built)",
    imports := ["receipt: D0 = 31.5, key match 0.71, race rate 9, thermal spread sqrt(1/5) (DepthLaw's as-built constants)"] }

def node_measured_L16_106_P160 : NodeMeta :=
  { decl := ``measured_L16_106_P160, rung := 0, kind := .proven, root := .unrooted,
    title := "Measured on L16 106 tag 0 at P 160 the order certificate exceeds 0.929 against a measured accuracy of 0.945",
    paper := "RaceOrderCertificate.lean; DESIGN 11.214",
    imports := ["receipt: q 0.948, P(lead >= 3/20) 0.987, n_W 16.1 (scratchpad d1214/order_cert.py on runs/L16_106_t0)"] }

end Foundation.Rung0.RaceOrderCertificate
