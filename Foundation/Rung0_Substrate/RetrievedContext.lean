/-
Rung 0 (why a slow bank should listen to what was recognized, not to the raw senses) — A SLOW UNIT THAT HOLDS A KEY
THROUGH j SHARED FILLERS KEEPS THE KEY'S SIGNAL a^(2j) D BUT GATHERS THE PRESENTATION NOISE OF EVERY FILLER; IF ITS INPUT
IS CLEAN ONLY THE THERMAL FLOOR T REMAINS, AND A UNIT THAT DOES NOT FORGET (a = 1) THEN HOLDS THE KEY AT D/T FOREVER; IF ITS
INPUT IS NOISY ITS SIGNAL-TO-NOISE FALLS AS D/(T + j σ²) ≤ D/(j σ²): NOISE ACCUMULATES LINEARLY IN A UNIT THAT DOES NOT
FORGET. LESS PRESENTATION NOISE IS ALWAYS BETTER, SO A BANK DRIVEN BY THE RECOGNIZED ITEM BEATS ONE DRIVEN BY THE SENSES.

THE MODEL: one slow bank unit with per-item retention a (0 < a ≤ 1). Each presentation deposits its item's vector and,
when the unit is driven by the raw senses, a presentation-noise term of variance σ², independent across presentations;
thermal noise adds a stationary variance T > 0. A key (X or Y, deposit difference Δ, |Δ|² = D > 0) is followed by j
shared fillers. At lag j the key's signal is a^j Δ (power a^(2j) D) and the noise variance is T + σ² Σ_{i<j} a^(2i): each
filler adds its own presentation noise, faded by retention. We leave out the key's own presentation noise (a further
σ² a^(2j)): it only lowers the noisy signal-to-noise further, so every comparison below holds with it too.

The receipt (v15/DESIGN.md 11.85): a senses-driven bank with noisy presentations (concentration 4, a third of the units
masked) decoded the key at 0.91 at lag 1, 0.67 at 16, 0.65 at 32; with clean presentations (d307b) 1.00 to lag 12 and
0.94 at 32; driven by the hidden units, i.e. by the recognized item, with the same noisy presentations (d307c) 0.97 at 16
and 0.90 at 32. The recognized item is the cleaned-up input: recognition strips the presentation noise before it reaches
the slow bank. This is the canon analogue of Howard and Kahana's temporal context model (2002), in which the slowly
drifting context is driven not by the raw input but by the retrieved item representations.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `snr_clean`: with clean input (σ² = 0) the signal-to-noise is a^(2j) D / T: the thermal limit only;
  `snr_clean_slow`: for a = 1 it is D/T at every lag: a clean unit that does not forget does not lose the key.
* `snr_antitone_in_noise`: the signal-to-noise falls as the presentation noise grows (σ² ≥ 0).
* `snr_noisy_le_clean`: noisy input never beats clean input.
* `recognized_beats_senses`: a drive with less presentation noise (the recognized item) gives at least the
  signal-to-noise of a noisier one (the raw senses).
* `snr_slow_unit`: for a = 1 the signal-to-noise is D/(T + j σ²); `snr_slow_unit_inv_lag`: it is at most D/(j σ²) for
  j ≥ 1 (it falls as 1/j); `snr_slow_unit_strictAnti`: it falls strictly with every filler.
* `noise_sum_le`, `snr_forgetting_ge`: a unit that forgets (a < 1) caps the accumulated noise at σ²/(1 − a²), so its
  signal-to-noise is at least a^(2j) D / (T + σ²/(1 − a²)): forgetting trades the 1/j noise build-up for a fading signal.

SCOPE: one linear unit, Gaussian-style variances that add, and a single key followed by fillers. Decoding accuracy is a
monotone function of this signal-to-noise only for a fixed decoder and pooling; how much presentation noise the hidden
units actually strip, and the bank's many units and rates, are left to the experiment (d307-d307c).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.RetrievedContext

open Foundation.Meta

/-- The signal-to-noise of a key `j` fillers back in a unit of retention `a`: signal `a^(2j) D` over thermal variance
`T` plus the presentation noise `σ²` of each filler, faded by retention. -/
noncomputable def snr (D a σsq T : ℝ) (j : ℕ) : ℝ :=
  a ^ (2 * j) * D / (T + σsq * ∑ i ∈ Finset.range j, a ^ (2 * i))

/-- The accumulated retention weights are nonnegative (for any real `a`). -/
theorem retention_sum_nonneg (a : ℝ) (j : ℕ) : 0 ≤ ∑ i ∈ Finset.range j, a ^ (2 * i) :=
  Finset.sum_nonneg (fun i _ => by rw [pow_mul]; positivity)

/-- **CLEAN INPUT: THE THERMAL LIMIT ONLY.** -/
theorem snr_clean (D a T : ℝ) (j : ℕ) : snr D a 0 T j = a ^ (2 * j) * D / T := by
  simp [snr]

/-- **A CLEAN UNIT THAT DOES NOT FORGET HOLDS THE KEY AT EVERY LAG.** -/
theorem snr_clean_slow (D T : ℝ) (j : ℕ) : snr D 1 0 T j = D / T := by
  simp [snr]

/-- **MORE PRESENTATION NOISE, LESS SIGNAL-TO-NOISE.** -/
theorem snr_antitone_in_noise {D a T : ℝ} (hD : 0 ≤ D) (hT : 0 < T) (j : ℕ) :
    AntitoneOn (fun σsq => snr D a σsq T j) (Set.Ici 0) := by
  intro s1 hs1 s2 _ h12
  have hs1' : (0 : ℝ) ≤ s1 := hs1
  have hS := retention_sum_nonneg a j
  have hnum : 0 ≤ a ^ (2 * j) * D := by rw [pow_mul]; positivity
  simp only [snr]
  apply div_le_div_of_nonneg_left hnum (by positivity)
  have : s1 * ∑ i ∈ Finset.range j, a ^ (2 * i) ≤ s2 * ∑ i ∈ Finset.range j, a ^ (2 * i) :=
    mul_le_mul_of_nonneg_right h12 hS
  linarith

/-- **NOISY INPUT NEVER BEATS CLEAN INPUT.** -/
theorem snr_noisy_le_clean {D a σsq T : ℝ} (hD : 0 ≤ D) (hT : 0 < T) (hσ : 0 ≤ σsq) (j : ℕ) :
    snr D a σsq T j ≤ snr D a 0 T j :=
  snr_antitone_in_noise hD hT j (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr hσ) hσ

/-- **THE RECOGNIZED ITEM BEATS THE RAW SENSES.** A drive with presentation noise `σ_r² ≤ σ_s²` (the recognized item,
cleaned up by recognition) gives at least the signal-to-noise of the noisier one (the raw senses). -/
theorem recognized_beats_senses {D a T σr σs : ℝ} (hD : 0 ≤ D) (hT : 0 < T) (hr : 0 ≤ σr) (h : σr ≤ σs) (j : ℕ) :
    snr D a σs T j ≤ snr D a σr T j :=
  snr_antitone_in_noise hD hT j (Set.mem_Ici.mpr hr) (Set.mem_Ici.mpr (hr.trans h)) h

/-- A unit that does not forget (`a = 1`): signal-to-noise `D/(T + j σ²)`. -/
theorem snr_slow_unit (D σsq T : ℝ) (j : ℕ) : snr D 1 σsq T j = D / (T + j * σsq) := by
  simp only [snr, one_pow, one_mul, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one]
  ring

/-- **NOISE ACCUMULATES LINEARLY IN A UNIT THAT DOES NOT FORGET.** For `j ≥ 1` its signal-to-noise is at most
`D/(j σ²)`: it falls as `1/j`. -/
theorem snr_slow_unit_inv_lag {D σsq T : ℝ} (hD : 0 ≤ D) (hT : 0 < T) (hσ : 0 < σsq) {j : ℕ} (hj : 1 ≤ j) :
    snr D 1 σsq T j ≤ D / (j * σsq) := by
  rw [snr_slow_unit]
  have hj' : (1 : ℝ) ≤ j := by exact_mod_cast hj
  have hjσ : 0 < (j : ℝ) * σsq := by positivity
  exact div_le_div_of_nonneg_left hD hjσ (by linarith)

/-- Each further filler strictly lowers the signal-to-noise of a unit that does not forget. -/
theorem snr_slow_unit_strictAnti {D σsq T : ℝ} (hD : 0 < D) (hT : 0 < T) (hσ : 0 < σsq) (j : ℕ) :
    snr D 1 σsq T (j + 1) < snr D 1 σsq T j := by
  rw [snr_slow_unit, snr_slow_unit]
  have hj : (0 : ℝ) ≤ j := Nat.cast_nonneg j
  apply div_lt_div_of_pos_left hD (by positivity)
  push_cast
  linarith

/-- A unit that forgets caps the accumulated retention weights: `Σ_{i<j} a^(2i) ≤ 1/(1 − a²)` for `0 ≤ a < 1`. -/
theorem noise_sum_le {a : ℝ} (ha0 : 0 ≤ a) (ha1 : a < 1) (j : ℕ) :
    ∑ i ∈ Finset.range j, a ^ (2 * i) ≤ 1 / (1 - a ^ 2) := by
  have hx0 : 0 ≤ a ^ 2 := by positivity
  have hx1 : a ^ 2 < 1 := by nlinarith
  have e : ∑ i ∈ Finset.range j, a ^ (2 * i) = ∑ i ∈ Finset.range j, (a ^ 2) ^ i :=
    Finset.sum_congr rfl (fun i _ => pow_mul a 2 i)
  rw [e, geom_sum_eq hx1.ne j]
  have hd : 0 < 1 - a ^ 2 := by linarith
  have hxj : 0 ≤ (a ^ 2) ^ j := by positivity
  have e2 : ((a ^ 2) ^ j - 1) / (a ^ 2 - 1) = (1 - (a ^ 2) ^ j) / (1 - a ^ 2) := by
    rw [← neg_div_neg_eq, neg_sub, neg_sub]
  rw [e2]
  exact div_le_div_of_nonneg_right (by linarith) hd.le

/-- **FORGETTING CAPS THE NOISE.** A unit with `0 ≤ a < 1` keeps signal-to-noise at least
`a^(2j) D / (T + σ²/(1 − a²))`. -/
theorem snr_forgetting_ge {D a σsq T : ℝ} (hD : 0 ≤ D) (hT : 0 < T) (hσ : 0 ≤ σsq) (ha0 : 0 ≤ a) (ha1 : a < 1)
    (j : ℕ) :
    a ^ (2 * j) * D / (T + σsq * (1 / (1 - a ^ 2))) ≤ snr D a σsq T j := by
  unfold snr
  have hS := retention_sum_nonneg a j
  have hnum : 0 ≤ a ^ (2 * j) * D := by positivity
  apply div_le_div_of_nonneg_left hnum (by positivity)
  have := mul_le_mul_of_nonneg_left (noise_sum_le ha0 ha1 j) hσ
  linarith

/-! ## Bounded theorem-graph surface -/

def node_snr_clean : NodeMeta :=
  { decl := ``snr_clean, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.85 d307: senses-driven bank, noisy presentations (kappa 4, a third masked): key decoded 0.91 at lag 1, 0.67 at 16, 0.65 at 32; d307b clean presentations 1.00 to lag 12, 0.94 at 32; d307c bank driven by the hidden units (recognized item), noisy presentations: 0.97 at 16, 0.90 at 32"],
    title := "With clean input a slow unit's signal-to-noise for a key j fillers back is a^(2j) D / T: the thermal limit only",
    paper := "RetrievedContext.lean; v15/DESIGN.md 11.85" }

def node_snr_noisy_le_clean : NodeMeta :=
  { decl := ``snr_noisy_le_clean, rung := 0, kind := .proven, root := .mathematics,
    title := "Noisy presentations never give a slow unit more signal-to-noise than clean ones",
    paper := "RetrievedContext.lean; v15/DESIGN.md 11.85" }

def node_snr_antitone_in_noise : NodeMeta :=
  { decl := ``snr_antitone_in_noise, rung := 0, kind := .proven, root := .mathematics,
    title := "A slow unit's signal-to-noise falls as the presentation noise grows",
    paper := "RetrievedContext.lean; v15/DESIGN.md 11.85" }

def node_recognized_beats_senses : NodeMeta :=
  { decl := ``recognized_beats_senses, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.85 d307: senses-driven bank, noisy presentations (kappa 4, a third masked): key decoded 0.91 at lag 1, 0.67 at 16, 0.65 at 32; d307b clean presentations 1.00 to lag 12, 0.94 at 32; d307c bank driven by the hidden units (recognized item), noisy presentations: 0.97 at 16, 0.90 at 32",
                "modelling correspondence: recognition (the hidden units) strips presentation noise, so the recognized item is a drive with less presentation noise than the raw senses (cf. Howard and Kahana 2002, context driven by retrieved items)"],
    title := "A slow bank driven by the recognized item (less presentation noise) holds a key at least as well as one driven by the raw senses",
    paper := "RetrievedContext.lean; v15/DESIGN.md 11.85" }

def node_snr_slow_unit_inv_lag : NodeMeta :=
  { decl := ``snr_slow_unit_inv_lag, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.85 d307: senses-driven bank, noisy presentations (kappa 4, a third masked): key decoded 0.91 at lag 1, 0.67 at 16, 0.65 at 32; d307b clean presentations 1.00 to lag 12, 0.94 at 32; d307c bank driven by the hidden units (recognized item), noisy presentations: 0.97 at 16, 0.90 at 32"],
    title := "In a unit that does not forget, presentation noise accumulates linearly: its signal-to-noise D/(T + j sigma^2) is at most D/(j sigma^2)",
    paper := "RetrievedContext.lean; v15/DESIGN.md 11.85" }

def node_snr_forgetting_ge : NodeMeta :=
  { decl := ``snr_forgetting_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "A unit that forgets (a < 1) caps the accumulated presentation noise at sigma^2/(1 - a^2)",
    paper := "RetrievedContext.lean; v15/DESIGN.md 11.85" }

end Foundation.Rung0.RetrievedContext
