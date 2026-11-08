/-
Rung 0 (a substrate design, stated over its own representation) — THE DEPTH LAW OF STAGE 2: THE LMS MEAN OF A DELTA
ROW ON K CONTEXTS WHOSE READINGS SHARE A PART LEARNS THE CONTRAST BETWEEN THEM EXACTLY AT THE SLOW RATE η s²/(K − 1);
THE BAR GAIN'S PLATEAUS TURN THAT CONTRAST INTO A DRIVE GAP THAT DECIDES THE RACE; ONE SLOW BAND MORE PER FACTOR 3 OF
DEPTH KEEPS THE READING; SO, GIVEN THE MEASURED LINKS (THE SHARE, THE TRAINING EFFICIENCY, THE MATCH NOISE, THE RACE,
THE ANSWER), A TRAINING BUDGET OF ORDER D^β CERTIFIES A FIXED ACCURACY AT EVERY DEPTH.

DESIGN 11.213 (Michael, 2026-11-08): "that scaling law would close stage 2 if we can prove that it holds and we can
certify it will scale up". DESIGN 11.214 preregisters the law (studies/d1213_law/DESIGN_LAW.md section 1, as amended by
11.214) and the depth × training ladder that measures it on FCXP0K (FCX with read_pool_prior 0, each band's slow
average at a third of the band's rate, and the in-use flag read from the key traces; 128 registers). This file is the
law: Part A its exact pieces, Part B the composition and the certificate. What the ladder measures (the share s²(D),
the training efficiency ε(D), the match spread, the wrong homes n_W, q) enters only as hypotheses.

THE MODEL. K = 8 contexts and 4 answer classes; a home of one class is labelled +1 on its 2 contexts and −1 on the other
6 (family credit's labels, mean −1/2). A home's row W learns by the delta rule W ↦ W + η (y − ⟪W, a⟫) a (η = row_rate
= 1/2) on the unit onset reading a of its target's context. Over contexts drawn uniformly the row's LMS MEAN follows
W̄ ↦ W̄ + (η/K) ∑_c (y_c − ⟪W̄, a_c⟫) a_c (`meanRow`: ReadingBudget's mean model in every direction at once). The
readings a_c = √Γ e + √s₀ u_c share a part of power Γ and keep a context part of power s₀ (`twoModeReading`); for unit
readings their between-context share (info_phase.py `power_split`) is s² = ((K − 1)/K) s₀. The race reads each home's
match m through organism.py's bar gain g(m) = n + (1 + up − n) lift − (n − (1 − g)) drop (`barGain`; as built θ = w =
3/20, n = 17/20, up = g = 2/5: floor 3/5, neutral 17/20, lift 7/5, `gainAB`); a home's drive is D₀ k g(m) (D₀ = 31.5,
key match k ≈ 0.71). The slowest of B bands has rate 1/(2·3^(B−1)) per presentation and its own slow average at a
third of it (AdaptationHorizon; organism.py `_adapt_alphas` takes min(1/100, r/3), which is r/3 for B ≥ 4). Training
is P trials per (context, target), so 8P available writes per home; the organism learns at a fraction ε of the LMS
mean's rate (H2), x(D) = ε(D) η s²(D)/7.

WHAT IS PROVEN (kernel-checked; Mathlib and the canon ReadingBudget, RowAveraging, MarkingSpread, AdaptationHorizon,
RaceLead, RaceNoise; no new axiom, no sorry):
Part A, the exact laws.
* `barGain_plateaus`: the as-built gain is monotone, 7/5 for m ≥ 3/10, 17/20 for |m| ≤ 3/20 and 3/5 for m ≤ −3/10
  (`barGain_mono` for any positive ramp and non-negative steps; `gainAB_mem`: always in [3/5, 7/5]).
* `twoMode_mean` (THE TWO-MODE LAW, exact for every η): the LMS mean matches context c after k writes at
  ȳ (1 − (1 − η(Γ + s₀/K))^k) + (y_c − ȳ)(1 − (1 − η s₀/K)^k): the labels' mean is learned at the fast rate
  η(Γ + s₀/K), the contrast between contexts at the slow rate η s₀/K. `twoMode_gram`: the same law for any readings
  with Gram matrix Γ + s₀ [c = c'] (`twoModeReading_gram`: the two-mode readings have it); `twoMode_meanMatch`: the law
  as the sum of two of ReadingBudget's `meanMatch`; `twoMode_modes`: the match averaged over the contexts is the fast
  `meanMatch` and takes ReadingBudget's `matchStep`, each context's deviation from it the slow one.
* `twoMode_classes` (K = 8, labels of mean −1/2: `classMean_home`): own − other = `meanMatch (η s₀/8) 2 k` exactly; own
  ≥ −1/2 + `meanMatch (η s₀/8) (3/2) k` when r_f = 1 − η(Γ + s₀/8) ≥ 0; other = −1 + (r_f^k + r_s^k)/2, with
  r_s = 1 − η s₀/8.
  `twoMode_own`, `twoMode_oth`: the closed forms `ownMean`, `othMean`; `classMeans_learned`: −1/2 + (3/2) u + r_f^k/2
  and −(1 + u)/2 + r_f^k/2 in the learned fraction u = 1 − r_s^k.
* `lift_writes` (THE LIFT IN WRITES): for a slow rate 0 < x < 1 and a fast factor r_f ≥ 0, the right home's mean
  reaches θ ∈ (−1/2, 1) once k ≥ writesNeeded (3/2) (θ + 1/2) x (ReadingBudget's exact threshold); the lift edge takes
  log(15/7)/(−log(1 − x)) ≈ 0.762/x writes (`lift_edge_writes`). `own_tendsto_one`, `own_tendsto_one_of` (THE GAIN
  FLOOR DELAYS, IT DOES NOT CAP): the right
  home's mean tends to +1 at any share s₀ > 0 (for η(Γ + s₀/8) < 2). `othMean_le_neg_learned`: a wrong home's mean is at
  most −u (for 0 ≤ r_f ≤ 1 − x); `othMean_floor`: on the floor, gain 3/5, once r_f^k ≤ 2/5.
* `betweenShare_eq`: unit two-mode readings have between-context share s² = ((K − 1)/K) s₀, so the slow rate is
  x = η s₀/K = η s²/(K − 1) (`gram_powers`: total power Γ + s₀, mean ‖ā‖² = Γ + s₀/K, between ((K − 1)/K) s₀).
* `nlms_energy` (exact, one write): ‖W* − W'‖² = ‖W* − W‖² − 2η (e_a + v) e_a + η² (e_a + v)². `nlms_steady`: at its
  stationary point with the residual uncorrelated to the error the excess error is RowAveraging's `varFixed η J` =
  η J/(2 − η) (J/3 as built); `nlms_steady_of_ensemble` derives this from `nlms_energy` over any finite weighted
  ensemble whose error energy one write leaves unchanged and whose a-priori error is uncorrelated with the residual:
  under those two conditions RowAveraging's fixed-step noise is the delta rule's resting excess error.
* `drive_gap_of_plateaus`: a right home at the lift against a wrong home at most neutral leads by at least
  D₀ (7/5 k_lo − 17/20 k_hi); one at least neutral against a wrong home on the floor, by D₀ (17/20 k_lo − 3/5 k_hi)
  (`as_built_gaps`: 12.30075 and 5.59125 at D₀ = 31.5, k = 0.71).
* `band_reach`, `bands_for_depth` (ONE BAND PER FACTOR 3): the slowest of B bands reads a strike of at least six floors
  at every onset n < (5/4) 3^(B−1), so D back whenever D − 1 < (5/4) 3^(B−1) (`bands_as_built`: 6 bands to D = 304, 7 to
  912, 8 to 2734); `band_cap`: no readable onset beyond 2·3^(B−1) log(A/θ). `reach_of_ceil`: B ≥ 1 +
  ⌈log₃((D − 1)/(5/4))⌉ suffices (5·3^m = 4(D − 1) is impossible); `bandSchedule_reaches`: the certificate's schedule
  max(6, 1 + ⌈log₃((D − 1)/(5/4))⌉) reaches every depth. `band_reach_ratio`: at a floor of at most the fraction q of
  the strike, every onset n < (3/2)(1 − q) 3^(B−1); `bands_raised_floor`: at AdaptationHorizon's raised-floor receipt
  (a strike of at least five halves of a floor) 6 bands reach D = 219, 7 reach 657, 8 reach 1969.
* `budget_scaling`: if x(D) ≥ x₀ (D/D₀)^(−β), the least budget (`leastBudget`, the least P with writesNeeded ≤ 8P:
  `leastBudget_spec`) is at most L/(8 x₀) (D/D₀)^β + 1; `rate_power_law`: power laws for the share and the efficiency
  give β = 2(a + a_ε).
Part B, the composition (each per-link probability a given real; no probability space is built).
* `acc_ge_sum` (L4): the accuracy ∑_h P(h wins) q_h is at least q_min P(winner is right-class).
* `acc_ge` (THE COMPOSITION): with the union bound, the plateau race and L4 as inequalities on the per-link
  probabilities, P(right home below the lift) ≤ ε_R, P(a wrong home above neutral) ≤ ε_W and P(race flip | plateau
  order) ≤ ε_race give accuracy ≥ q (1 − ε_R − ε_W − ε_race).
* `liftTail_le` (THE NOISE HEADROOM): a mean match at the certified line θ_R = 3/10 + σ √(2 log(1/ε_R)) keeps the
  sub-Gaussian lift tail exp(−(μ − 3/10)²/(2σ²)) at most ε_R; `liftTail_anti`, `neutralTail_mono`, `wrong_tail_le`:
  the tails move to the certified means, and the wrong homes' union is at most n_W times one tail.
* `wrong_wins_le`: per-pair thermal race laws Φ(−fairRatio δ_w μ σ) at gaps δ_w ≥ δ_min sum to at most
  n_W Φ(−fairRatio δ_min μ σ) (`RaceNoise.ratio_mono_gap`, `RaceNoise.Phi_mono`). `winner_not_wrong` (deterministic):
  with a larger drive at all times and a fair start (`RaceLead.lead_of_common`) the right home's mean amplitude over
  any nonempty window of positive sample times beats the wrong home's, so the argmax winner is never that wrong home.
  (`drive_gap_of_plateaus`, `wrong_wins_le` and `winner_not_wrong` justify the race hypotheses of `depth_law` and
  `depth_certificate`; those theorems take the race's bound and containment as hypotheses, not from these lemmas.)
* `depth_law` (THE COMPOSED LAW): accuracy ≥ q (1 − exp(−(μ_own − 3/10)²/(2σ²)) − n_W exp(−(3/20 − μ_oth)²/(2σ²))
  − n_W Φ(−fairRatio δ_min μ σ_r)), with μ_own = −1/2 + (3/2) u, μ_oth = −1 + (r_f^(8P) + 1 − u)/2 and
  u = 1 − (1 − x)^(8P), in the regime μ_own ≥ 3/10, μ_oth ≤ 3/20 (r_f ≥ 0), under H2, H3 and the links of `acc_ge`.
* `depth_certificate` (THE CERTIFICATE, every depth D): with bands B(D) ≥ 1 + ⌈log₃((D − 1)/(5/4))⌉, a budget P(D) with
  writesNeeded (3/2) (θ_R + 1/2) x(D) ≤ 8 P(D), a fast factor 0 ≤ r_f(D) ≤ 1 − x(D), the headroom θ_R < 1, the wrong
  homes' and the race's margins and the split ε_R + ε_W + ε_race ≤ 1 − A*/q, and the per-depth links as hypotheses
  (H2: the organism's right-home mean at least `ownMean` and each wrong home's at most `othMean` at x(D); H3: the
  tails; the union bound; the plateau race; L4), the slowest band reads a strike of at least six floors D back and
  the accuracy is at least A*, at every depth. The two conclusions are independent: the band clause does not enter
  the accuracy bound, whose share s²(D) > 0 is assumed.
  `certified_budget`: the least such P(D) exists and is at most log(3/(2(1 − θ_R)))/(8 x₀) (D/D₀)^β + 1.
  `depth_certificate_asymptote`: the same accuracy bound with H2 in the form the ladder measures (the right home's
  mean rises toward its own asymptote a_R(D), the wrong homes' means stay at most −1/2): a line θ_R < a_R(D) and a
  budget writesNeeded (a_R + 1/2) (θ_R + 1/2) x(D) ≤ 8 P(D) give accuracy ≥ A* at every depth.
* As built (the design's 64-register receipts: σ = 1/5, n_W = 8): `liftLine_as_built` (θ_R < 3/4 at σ = 1/5,
  ε_R = 1/10), `wrongMargin_as_built` (8 e^(−169/32) ≤ 0.042), `race_as_built` (8 Φ(−fairRatio 12.30075 9 √(1/5)) ≤
  10⁻³); `as_built_certificate`: under the same per-depth links, A* = 0.77 at every depth for q = 0.9.

SCOPE (what is NOT shown). The LMS mean recursion is the model, as in ReadingBudget: contexts drawn independently and
uniformly, the row independent of the reading it is written with, context parts orthonormal and of equal power, no
within-context noise (the i.i.d. version with noise, `twoMode_mean_iid` in the design, is not formalized), and the row
starting empty (a sibling recruited into a family is imprinted with its first reading instead). The race reads
⟪W, a⟫ on the whole unit reading, while the row is written on its tag with the home's own bells zeroed and
renormalized (organism.py `_gain_write`), so the race's match is the row's match times the reading's norm off the
home's own bells (at most 1, close to 1 while those bells are quiet); H2 and H3 are hypotheses on the match the race
reads. `depth_certificate` and `as_built_certificate` state H2 against the two-mode closed forms, whose asymptotes are
±1 (contrast 2). The readings' measured LMS contrast saturates at C_inf 1.6-1.7, so the right home's asymptote a_R
is about +0.70 to +0.80 (−1/2 + (3/4) C_inf if the labels' mean is learned in full; +0.8 in the design's table), and
the ladder's u is measured against C_inf (judge_1214.py: u = C_org/C_inf). So in those two theorems ε must also
absorb the lower asymptote (about 0.59 of the rate-only ε at a_R = 0.8, θ_R = 0.73), and each wrong home's mean must
sit at or below `othMean` (itself at most −u), where the accuracy bound needs only −1/2. The certified line must lie
below a_R: at σ = 0.20 and ε_R = 0.10, θ_R = 0.729 leaves at most about 0.07 of headroom, and none if a_R = 0.70.
`depth_certificate_asymptote` states H2 against the measured asymptote instead. The organism's rows learn at a
fraction ε of the LMS mean's rate (H2), and ε(D), s²(D) and their exponents a, a_ε are measurements (DESIGN 11.214's
ladder); the efficiency's parts (unsure family members unwritten, labels only on rewarded trials, late births, the
training reading against the evaluation reading) are not modelled. The energy relation is exact for one write; its
stationary expectation is taken over a given finite ensemble, not derived from a process (rows are never stationary
while homes form). The tails are NOT proven. The sub-Gaussian match noise (H3; Mathlib's
`HasSubgaussianMGF.measure_ge_le`, or OrganismStatisticalTests' `identity_test_false_block_le` at k = 1, would give it
from a sub-Gaussian MGF on a probability space), the union bounds (EvidenceGatedScaling's `union_le_card_mul` on a
measure space), the multiplication rule for the race given the plateau order and the thermal race itself (RaceNoise's
continuum limit, linearized at a constant rate μ, taken as a per-pair bound) are hypotheses: inequalities on given
reals. The plateau race is deterministic per realization (`winner_not_wrong`), but the organism's keys differ between
homes, the incumbent's head start is not modelled and the many-unit race is taken as a union of pairs. q, the
probability that a right-class winner answers right, is a measured function of its answer writes (H4; G7,
`answer_ge_of_writes`, stays open). Registers enter only through n_W and ε. The as-built receipts (σ = 0.20, n_W = 8)
are the design's 64-register numbers; DESIGN 11.214 runs the ladder at 128 registers, where families are larger
(8.5 → 11.5 homes per target), and the same split certifies about 0.768 at n_W = 9 and 0.754 at n_W = 12, not 0.77.
The band reach is AdaptationHorizon's one-strike model at a strike of at least six floors. AdaptationHorizon's own
SCOPE says a band's slower average follows less of the thermal noise, so the floor rises and the slowest band's
strike-to-floor ratio falls to about 3. At its five-halves receipt the reach is 219, 657 and 1969 for 6, 7 and 8
bands (`bands_raised_floor`), against 304, 912 and 2734: still one band per factor 3, with the constant 9/10 in place
of 5/4. The certificate's band clause and `bandSchedule` use the six-floor constant. The band clause does not enter the
accuracy bound: the share s²(D) > 0 at every depth is a hypothesis (H1), and the band clause shows only that the
context's strike stays above the floor on the slowest band. The certificate is conservative (one right home,
sub-Gaussian tails); the design's empirical law needs about a third of its budget. Nothing here says that the organism
meets the hypotheses: the ladder tests that.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ReadingBudget
import Foundation.Rung0_Substrate.RowAveraging
import Foundation.Rung0_Substrate.MarkingSpread
import Foundation.Rung0_Substrate.AdaptationHorizon
import Foundation.Rung0_Substrate.RaceLead
import Foundation.Rung0_Substrate.RaceNoise

namespace Foundation.Rung0.DepthLaw

open Foundation.Meta
open Filter
open scoped Topology RealInnerProductSpace

/-! ## Part A.1 — the bar gain and its plateaus -/

/-- `np.clip(x, 0, 1)`. -/
noncomputable def clip01 (x : ℝ) : ℝ := min 1 (max 0 x)

theorem clip01_mono {x y : ℝ} (h : x ≤ y) : clip01 x ≤ clip01 y :=
  min_le_min le_rfl (max_le_max le_rfl h)

theorem clip01_nonneg (x : ℝ) : 0 ≤ clip01 x := le_min zero_le_one (le_max_left 0 x)

theorem clip01_le_one (x : ℝ) : clip01 x ≤ 1 := min_le_left _ _

theorem clip01_of_one_le {x : ℝ} (h : 1 ≤ x) : clip01 x = 1 :=
  min_eq_left (le_trans h (le_max_right 0 x))

theorem clip01_of_nonpos {x : ℝ} (h : x ≤ 0) : clip01 x = 0 := by
  unfold clip01; rw [max_eq_left h, min_eq_right zero_le_one]

/-- The bar gain, organism.py:3118-3120 (gain_rule "bar"): `g(m) = n + (1 + up - n) lift - (n - (1 - g)) drop`,
`lift = clip((m - θ)/w)`, `drop = clip((-m - θ)/w)`. -/
noncomputable def barGain (θ w n up g m : ℝ) : ℝ :=
  n + (1 + up - n) * clip01 ((m - θ) / w) - (n - (1 - g)) * clip01 ((-m - θ) / w)

/-- As built: gain_bar = gain_ramp = 3/20, gain_neutral 17/20, gain_up = context_gain = 2/5. -/
noncomputable def gainAB : ℝ → ℝ := barGain (3 / 20) (3 / 20) (17 / 20) (2 / 5) (2 / 5)

/-- The bar gain is monotone in the match whenever the ramp is positive and both steps are non-negative. -/
theorem barGain_mono {θ w n up g : ℝ} (hw : 0 < w) (hup : 0 ≤ 1 + up - n) (hg : 0 ≤ n - (1 - g)) :
    Monotone (barGain θ w n up g) := by
  intro m₁ m₂ h
  have hl : clip01 ((m₁ - θ) / w) ≤ clip01 ((m₂ - θ) / w) :=
    clip01_mono (div_le_div_of_nonneg_right (by linarith) hw.le)
  have hd : clip01 ((-m₂ - θ) / w) ≤ clip01 ((-m₁ - θ) / w) :=
    clip01_mono (div_le_div_of_nonneg_right (by linarith) hw.le)
  unfold barGain
  nlinarith [mul_le_mul_of_nonneg_left hl hup, mul_le_mul_of_nonneg_left hd hg]

/-- The as-built gain in closed form: `17/20 + (11/20) lift - (1/4) drop`. -/
theorem gainAB_eq (m : ℝ) :
    gainAB m = 17 / 20 + 11 / 20 * clip01 ((m - 3 / 20) / (3 / 20)) - 1 / 4 * clip01 ((-m - 3 / 20) / (3 / 20)) := by
  unfold gainAB barGain; norm_num

/-- **THE BAR GAIN'S PLATEAUS.** As built the gain is monotone in the match, `7/5` at and above the lift edge
`m ≥ 3/10`, `17/20` on the neutral band `|m| ≤ 3/20`, and `3/5` at and below the floor edge `m ≤ -3/10`. -/
theorem barGain_plateaus :
    Monotone gainAB ∧ (∀ m, 3 / 10 ≤ m → gainAB m = 7 / 5) ∧ (∀ m, |m| ≤ 3 / 20 → gainAB m = 17 / 20) ∧
      (∀ m, m ≤ -(3 / 10) → gainAB m = 3 / 5) := by
  refine ⟨barGain_mono (by norm_num) (by norm_num) (by norm_num), fun m hm => ?_, fun m hm => ?_, fun m hm => ?_⟩
  · rw [gainAB_eq, clip01_of_one_le (by rw [le_div_iff₀ (by norm_num)]; linarith),
      clip01_of_nonpos (by rw [div_le_iff₀ (by norm_num)]; linarith)]
    norm_num
  · obtain ⟨h1, h2⟩ := abs_le.mp hm
    rw [gainAB_eq, clip01_of_nonpos (by rw [div_le_iff₀ (by norm_num)]; linarith),
      clip01_of_nonpos (by rw [div_le_iff₀ (by norm_num)]; linarith)]
    norm_num
  · rw [gainAB_eq, clip01_of_nonpos (by rw [div_le_iff₀ (by norm_num)]; linarith),
      clip01_of_one_le (by rw [le_div_iff₀ (by norm_num)]; linarith)]
    norm_num

/-- The as-built gain lies in `[3/5, 7/5]` at every match. -/
theorem gainAB_mem (m : ℝ) : 3 / 5 ≤ gainAB m ∧ gainAB m ≤ 7 / 5 := by
  rw [gainAB_eq]
  have h1 := clip01_nonneg ((m - 3 / 20) / (3 / 20))
  have h2 := clip01_le_one ((m - 3 / 20) / (3 / 20))
  have h3 := clip01_nonneg ((-m - 3 / 20) / (3 / 20))
  have h4 := clip01_le_one ((-m - 3 / 20) / (3 / 20))
  constructor <;> linarith

/-! ## Part A.2 — the LMS mean of a delta row over K contexts, and the exact two-mode law -/

section Rows

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {K : ℕ}

/-- The LMS MEAN of a delta row whose `K` contexts are drawn uniformly (ReadingBudget's `matchStep`, every direction at
once): `W̄ ↦ W̄ + (η/K) ∑_c (y_c − ⟪W̄, a_c⟫) a_c`, from the empty row. -/
noncomputable def meanRow (η : ℝ) (a : Fin K → E) (y : Fin K → ℝ) : ℕ → E
  | 0 => 0
  | k + 1 => meanRow η a y k + (η / (K : ℝ)) • ∑ c, (y c - ⟪meanRow η a y k, a c⟫) • a c

/-- The labels' mean over the contexts, `ȳ = (∑ y)/K`. -/
noncomputable def classMean (y : Fin K → ℝ) : ℝ := (∑ c, y c) / (K : ℝ)

/-- One mean write moves the match on any `b` by `(η/K) ∑_c (y_c − m_c) ⟪a_c, b⟫`. -/
theorem meanRow_inner_succ (η : ℝ) (a : Fin K → E) (y : Fin K → ℝ) (k : ℕ) (b : E) :
    ⟪meanRow η a y (k + 1), b⟫ =
      ⟪meanRow η a y k, b⟫ + η / (K : ℝ) * ∑ c, (y c - ⟪meanRow η a y k, a c⟫) * ⟪a c, b⟫ := by
  rw [show meanRow η a y (k + 1) = meanRow η a y k + (η / (K : ℝ)) • ∑ c, (y c - ⟪meanRow η a y k, a c⟫) • a c
    from rfl, inner_add_left, real_inner_smul_left, sum_inner]
  congr 2
  exact Finset.sum_congr rfl fun c _ => real_inner_smul_left _ _ _

/-- **THE TWO-MODE LAW, AT THE LEVEL OF THE GRAM MATRIX.** If the readings overlap by `Γ` across contexts and have
squared length `Γ + s₀` (`⟪a_c, a_c'⟫ = Γ + s₀ [c = c']`), the LMS mean's match on context `c` after `k` writes is
`ȳ (1 − (1 − η(Γ + s₀/K))^k) + (y_c − ȳ)(1 − (1 − η s₀/K)^k)`, exactly, for every step `η`. -/
theorem twoMode_gram (hK : 0 < K) (η Γ s0 : ℝ) (a : Fin K → E)
    (hgram : ∀ c c', ⟪a c, a c'⟫ = Γ + if c = c' then s0 else 0) (y : Fin K → ℝ) (k : ℕ) :
    ∀ c, ⟪meanRow η a y k, a c⟫ = classMean y * (1 - (1 - η * (Γ + s0 / K)) ^ k) +
      (y c - classMean y) * (1 - (1 - η * s0 / K) ^ k) := by
  have hK' : (K : ℝ) ≠ 0 := by exact_mod_cast hK.ne'
  have hsum : ∑ c, y c = (K : ℝ) * classMean y := by unfold classMean; field_simp
  induction k with
  | zero => intro c; simp [meanRow]
  | succ k ih =>
    intro c
    set ybar := classMean y with hybar
    set pf := (1 - η * (Γ + s0 / K)) ^ k with hpf
    set ps := (1 - η * s0 / K) ^ k with hps
    rw [meanRow_inner_succ]
    simp only [ih, hgram]
    have hF : ∑ c' : Fin K, (ybar * (1 - pf) + (y c' - ybar) * (1 - ps)) = (K : ℝ) * ybar * (1 - pf) := by
      rw [Finset.sum_add_distrib]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      rw [← Finset.sum_mul, Finset.sum_sub_distrib, hsum]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      ring
    have hD : ∑ c' : Fin K, (y c' - (ybar * (1 - pf) + (y c' - ybar) * (1 - ps))) = (K : ℝ) * ybar * pf := by
      rw [Finset.sum_sub_distrib, hsum, hF]; ring
    have hite : ∑ c' : Fin K, (y c' - (ybar * (1 - pf) + (y c' - ybar) * (1 - ps))) *
        (Γ + if c' = c then s0 else 0) =
        Γ * ((K : ℝ) * ybar * pf) + s0 * (y c - (ybar * (1 - pf) + (y c - ybar) * (1 - ps))) := by
      have e : ∀ c' : Fin K, (y c' - (ybar * (1 - pf) + (y c' - ybar) * (1 - ps))) *
          (Γ + if c' = c then s0 else 0) =
          Γ * (y c' - (ybar * (1 - pf) + (y c' - ybar) * (1 - ps))) +
            if c' = c then s0 * (y c' - (ybar * (1 - pf) + (y c' - ybar) * (1 - ps))) else 0 := by
        intro c'; split_ifs <;> ring
      rw [Finset.sum_congr rfl fun c' _ => e c', Finset.sum_add_distrib, ← Finset.mul_sum, hD,
        Finset.sum_ite_eq' Finset.univ c, if_pos (Finset.mem_univ c)]
    rw [hite, pow_succ, pow_succ, ← hpf, ← hps]
    field_simp
    ring

/-- **THE TWO MODES, SEPARATELY** (the design's proof steps (iii)-(iv)). Under the Gram identity, the match averaged
over the contexts is ReadingBudget's `meanMatch` at the fast rate `η(Γ + s₀/K)` toward `ȳ`, so it takes ReadingBudget's
`matchStep` at every write; each context's deviation from that average is `meanMatch` at the slow rate `η s₀/K` toward
`y_c − ȳ`, and takes `matchStep` at the slow rate. -/
theorem twoMode_modes (hK : 0 < K) (η Γ s0 : ℝ) (a : Fin K → E)
    (hgram : ∀ c c', ⟪a c, a c'⟫ = Γ + if c = c' then s0 else 0) (y : Fin K → ℝ) (k : ℕ) :
    (1 / (K : ℝ)) * ∑ c, ⟪meanRow η a y k, a c⟫ = ReadingBudget.meanMatch (η * (Γ + s0 / K)) (classMean y) k ∧
      (∀ c, ⟪meanRow η a y k, a c⟫ - (1 / (K : ℝ)) * ∑ c', ⟪meanRow η a y k, a c'⟫ =
        ReadingBudget.meanMatch (η * s0 / K) (y c - classMean y) k) ∧
      ReadingBudget.meanMatch (η * (Γ + s0 / K)) (classMean y) (k + 1) =
        ReadingBudget.matchStep (η * (Γ + s0 / K)) (classMean y)
          (ReadingBudget.meanMatch (η * (Γ + s0 / K)) (classMean y) k) ∧
      (∀ c, ReadingBudget.meanMatch (η * s0 / K) (y c - classMean y) (k + 1) =
        ReadingBudget.matchStep (η * s0 / K) (y c - classMean y)
          (ReadingBudget.meanMatch (η * s0 / K) (y c - classMean y) k)) := by
  have hK' : (K : ℝ) ≠ 0 := by exact_mod_cast hK.ne'
  have hsum : ∑ c, y c = (K : ℝ) * classMean y := by unfold classMean; field_simp
  have hm := twoMode_gram hK η Γ s0 a hgram y k
  have havg : (1 / (K : ℝ)) * ∑ c, ⟪meanRow η a y k, a c⟫ =
      ReadingBudget.meanMatch (η * (Γ + s0 / K)) (classMean y) k := by
    simp only [hm]
    rw [Finset.sum_add_distrib]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [← Finset.sum_mul, Finset.sum_sub_distrib, hsum]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    unfold ReadingBudget.meanMatch
    field_simp
    ring
  refine ⟨havg, fun c => ?_, ReadingBudget.meanMatch_succ _ _ k, fun c => ReadingBudget.meanMatch_succ _ _ k⟩
  rw [havg, hm c]
  unfold ReadingBudget.meanMatch
  ring

/-- The two-mode readings: a part `√Γ e` shared by every context and a context part `√s₀ u_c`. -/
noncomputable def twoModeReading (Γ s0 : ℝ) (e : E) (u : Fin K → E) : Fin K → E :=
  fun c => Real.sqrt Γ • e + Real.sqrt s0 • u c

/-- The Gram identity of the two-mode readings (bilinearity): `⟪a_c, a_c'⟫ = Γ + s₀ [c = c']`. -/
theorem twoModeReading_gram {Γ s0 : ℝ} (hΓ : 0 ≤ Γ) (hs : 0 ≤ s0) (e : E) (u : Fin K → E)
    (he : ⟪e, e⟫ = 1) (heu : ∀ c, ⟪e, u c⟫ = 0) (hu : ∀ c c', ⟪u c, u c'⟫ = if c = c' then 1 else 0)
    (c c' : Fin K) : ⟪twoModeReading Γ s0 e u c, twoModeReading Γ s0 e u c'⟫ = Γ + if c = c' then s0 else 0 := by
  have hue : ∀ c, ⟪u c, e⟫ = 0 := fun c => (real_inner_comm e (u c)).trans (heu c)
  have hΓ' := Real.mul_self_sqrt hΓ
  have hs' := Real.mul_self_sqrt hs
  simp only [twoModeReading, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right, he, heu,
    hue, hu]
  split_ifs <;> simp only [mul_one, mul_zero, add_zero, zero_add] <;> linarith

/-- **THE TWO-MODE MEAN LAW (exact, every `η`).** For the readings `a_c = √Γ e + √s₀ u_c` (`e` a unit vector, the `u_c`
orthonormal and orthogonal to `e`) and labels `y`, the LMS mean of the delta row matches context `c` after `k` writes at
`ȳ (1 − (1 − η(Γ + s₀/K))^k) + (y_c − ȳ)(1 − (1 − η s₀/K)^k)`: the labels' mean is learned at the fast rate
`η(Γ + s₀/K)`, the contrast between contexts at the slow rate `η s₀/K`. -/
theorem twoMode_mean (hK : 0 < K) (η Γ s0 : ℝ) (hΓ : 0 ≤ Γ) (hs : 0 ≤ s0) (e : E) (u : Fin K → E)
    (he : ⟪e, e⟫ = 1) (heu : ∀ c, ⟪e, u c⟫ = 0) (hu : ∀ c c', ⟪u c, u c'⟫ = if c = c' then 1 else 0)
    (y : Fin K → ℝ) (c : Fin K) (k : ℕ) :
    ⟪meanRow η (twoModeReading Γ s0 e u) y k, twoModeReading Γ s0 e u c⟫ =
      classMean y * (1 - (1 - η * (Γ + s0 / K)) ^ k) + (y c - classMean y) * (1 - (1 - η * s0 / K) ^ k) :=
  twoMode_gram hK η Γ s0 _ (twoModeReading_gram hΓ hs e u he heu hu) y k c

/-- The two-mode law as two of ReadingBudget's mean matches: the mean mode at rate `η(Γ + s₀/K)` toward `ȳ`, the
contrast mode at rate `η s₀/K` toward `y_c − ȳ`. -/
theorem twoMode_meanMatch (hK : 0 < K) (η Γ s0 : ℝ) (hΓ : 0 ≤ Γ) (hs : 0 ≤ s0) (e : E) (u : Fin K → E)
    (he : ⟪e, e⟫ = 1) (heu : ∀ c, ⟪e, u c⟫ = 0) (hu : ∀ c c', ⟪u c, u c'⟫ = if c = c' then 1 else 0)
    (y : Fin K → ℝ) (c : Fin K) (k : ℕ) :
    ⟪meanRow η (twoModeReading Γ s0 e u) y k, twoModeReading Γ s0 e u c⟫ =
      ReadingBudget.meanMatch (η * (Γ + s0 / K)) (classMean y) k +
        ReadingBudget.meanMatch (η * s0 / K) (y c - classMean y) k := by
  rw [twoMode_mean hK η Γ s0 hΓ hs e u he heu hu y c k]
  unfold ReadingBudget.meanMatch; ring

end Rows

/-! ## Part A.3 — the classes at `K = 8`: the right home rises to `+1`, the gain floor delays it -/

/-- The two-mode class means at `K = 8` after `k` writes, fast factor `rf`, slow rate `x`: a home labelled `+1` on its
2 contexts and `-1` on the other 6 (`ȳ = -1/2`, so `y - ȳ = 3/2` or `-1/2`) matches its own contexts at `ownMean`. -/
noncomputable def ownMean (rf x : ℝ) (k : ℕ) : ℝ := -1 / 2 * (1 - rf ^ k) + 3 / 2 * (1 - (1 - x) ^ k)

/-- ... and each of its 6 contexts labelled `-1` at `othMean`. At a target of context `c` the right-class home (labelled
`+1` at `c`) reads `ownMean`, and every home of another class (a wrong home, labelled `-1` at `c`) reads `othMean`. -/
noncomputable def othMean (rf x : ℝ) (k : ℕ) : ℝ := -1 + (rf ^ k + (1 - x) ^ k) / 2

/-- In the learned fraction `u = 1 − (1 − x)^k`: `ownMean = -1/2 + (3/2) u + rf^k/2` and
`othMean = -(1 + u)/2 + rf^k/2`. -/
theorem classMeans_learned (rf x : ℝ) (k : ℕ) :
    ownMean rf x k = -1 / 2 + 3 / 2 * (1 - (1 - x) ^ k) + rf ^ k / 2 ∧
      othMean rf x k = -(1 + (1 - (1 - x) ^ k)) / 2 + rf ^ k / 2 := by
  unfold ownMean othMean; constructor <;> ring

/-- Labels `+1` on two of the 8 contexts and `-1` on the other six have mean `-1/2`. -/
theorem classMean_home (S : Finset (Fin 8)) (hS : S.card = 2) :
    classMean (fun c => if c ∈ S then (1 : ℝ) else -1) = -1 / 2 := by
  have e : ∀ c : Fin 8, (if c ∈ S then (1 : ℝ) else -1) = 2 * (if c ∈ S then (1 : ℝ) else 0) - 1 := by
    intro c; split_ifs <;> norm_num
  have hc : ∑ c : Fin 8, (if c ∈ S then (1 : ℝ) else 0) = 2 := by
    rw [Finset.sum_ite_mem, Finset.univ_inter, Finset.sum_const, hS]; norm_num
  unfold classMean
  rw [Finset.sum_congr rfl fun c _ => e c, Finset.sum_sub_distrib, ← Finset.mul_sum, hc]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin]
  norm_num

section ClassesRows

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The LMS mean's match on a context labelled `+1` (labels of mean `-1/2`, `K = 8`) is `ownMean` at the fast factor
`1 − η(Γ + s₀/8)` and the slow rate `η s₀/8`. -/
theorem twoMode_own (η Γ s0 : ℝ) (hΓ : 0 ≤ Γ) (hs : 0 ≤ s0) (e : E) (u : Fin 8 → E)
    (he : ⟪e, e⟫ = 1) (heu : ∀ c, ⟪e, u c⟫ = 0) (hu : ∀ c c', ⟪u c, u c'⟫ = if c = c' then 1 else 0)
    (y : Fin 8 → ℝ) (hmean : classMean y = -1 / 2) {c : Fin 8} (hc : y c = 1) (k : ℕ) :
    ⟪meanRow η (twoModeReading Γ s0 e u) y k, twoModeReading Γ s0 e u c⟫ =
      ownMean (1 - η * (Γ + s0 / 8)) (η * s0 / 8) k := by
  rw [twoMode_mean (by norm_num) η Γ s0 hΓ hs e u he heu hu y c k, hmean, hc]
  unfold ownMean; push_cast; ring

/-- ... and on a context labelled `-1` it is `othMean`. -/
theorem twoMode_oth (η Γ s0 : ℝ) (hΓ : 0 ≤ Γ) (hs : 0 ≤ s0) (e : E) (u : Fin 8 → E)
    (he : ⟪e, e⟫ = 1) (heu : ∀ c, ⟪e, u c⟫ = 0) (hu : ∀ c c', ⟪u c, u c'⟫ = if c = c' then 1 else 0)
    (y : Fin 8 → ℝ) (hmean : classMean y = -1 / 2) {c : Fin 8} (hc : y c = -1) (k : ℕ) :
    ⟪meanRow η (twoModeReading Γ s0 e u) y k, twoModeReading Γ s0 e u c⟫ =
      othMean (1 - η * (Γ + s0 / 8)) (η * s0 / 8) k := by
  rw [twoMode_mean (by norm_num) η Γ s0 hΓ hs e u he heu hu y c k, hmean, hc]
  unfold othMean; push_cast; ring

/-- **THE CLASSES (K = 8).** With labels of mean `-1/2` (`+1` on the home's 2 contexts, `-1` on the 6 others:
`classMean_home`), write `r_f = 1 − η(Γ + s₀/8)`, `r_s = 1 − η s₀/8`. The contrast own − other is exactly
ReadingBudget's `meanMatch (η s₀/8) 2 k`; for `r_f ≥ 0` the own match is at least `-1/2 + meanMatch (η s₀/8) (3/2) k`;
the other match is `-1 + (r_f^k + r_s^k)/2`. -/
theorem twoMode_classes (η Γ s0 : ℝ) (hΓ : 0 ≤ Γ) (hs : 0 ≤ s0) (e : E) (u : Fin 8 → E)
    (he : ⟪e, e⟫ = 1) (heu : ∀ c, ⟪e, u c⟫ = 0) (hu : ∀ c c', ⟪u c, u c'⟫ = if c = c' then 1 else 0)
    (y : Fin 8 → ℝ) (hmean : classMean y = -1 / 2) {cown coth : Fin 8} (hown : y cown = 1) (hoth : y coth = -1)
    (k : ℕ) :
    ⟪meanRow η (twoModeReading Γ s0 e u) y k, twoModeReading Γ s0 e u cown⟫ -
        ⟪meanRow η (twoModeReading Γ s0 e u) y k, twoModeReading Γ s0 e u coth⟫ =
        ReadingBudget.meanMatch (η * s0 / 8) 2 k ∧
      (0 ≤ 1 - η * (Γ + s0 / 8) → -1 / 2 + ReadingBudget.meanMatch (η * s0 / 8) (3 / 2) k ≤
        ⟪meanRow η (twoModeReading Γ s0 e u) y k, twoModeReading Γ s0 e u cown⟫) ∧
      ⟪meanRow η (twoModeReading Γ s0 e u) y k, twoModeReading Γ s0 e u coth⟫ =
        -1 + ((1 - η * (Γ + s0 / 8)) ^ k + (1 - η * s0 / 8) ^ k) / 2 := by
  rw [twoMode_own η Γ s0 hΓ hs e u he heu hu y hmean hown k, twoMode_oth η Γ s0 hΓ hs e u he heu hu y hmean hoth k]
  refine ⟨by unfold ownMean othMean ReadingBudget.meanMatch; ring, fun hf => ?_, by unfold othMean; ring⟩
  have := pow_nonneg hf k
  unfold ownMean ReadingBudget.meanMatch; linarith

end ClassesRows

/-- **THE LIFT IN WRITES.** For `-1/2 < θ < 1`, a slow rate `0 < x < 1` and `r_f ≥ 0`, the right home's mean match is at
least `θ` once `k ≥ writesNeeded (3/2) (θ + 1/2) x` (ReadingBudget's exact threshold for the contrast mode). At the lift
edge `θ = 3/10` that is `log(15/7)/(-log(1 − x)) ≈ 0.762/x` writes. -/
theorem lift_writes {rf x θ : ℝ} (h1 : -1 / 2 < θ) (h2 : θ < 1) (hx0 : 0 < x) (hx1 : x < 1) (hf : 0 ≤ rf) (k : ℕ)
    (hk : ReadingBudget.writesNeeded (3 / 2) (θ + 1 / 2) x ≤ k) : θ ≤ ownMean rf x k := by
  have hm := (ReadingBudget.writesNeeded_iff (by linarith) (by linarith) hx0 hx1 k).2 hk
  unfold ReadingBudget.meanMatch at hm
  have := pow_nonneg hf k
  unfold ownMean; linarith

/-- The lift edge's threshold: `writesNeeded (3/2) (3/10 + 1/2) x = log(15/7)/(-log(1 - x))`. -/
theorem lift_edge_writes (x : ℝ) :
    ReadingBudget.writesNeeded (3 / 2) (3 / 10 + 1 / 2) x = Real.log (15 / 7) / -Real.log (1 - x) := by
  unfold ReadingBudget.writesNeeded; norm_num

/-- **THE GAIN FLOOR DELAYS, IT DOES NOT CAP.** If `|r_f| < 1` and `|1 − x| < 1` the right home's mean match tends to
`+1`, at any positive share. -/
theorem own_tendsto_one {rf x : ℝ} (hf : |rf| < 1) (hs : |1 - x| < 1) :
    Tendsto (ownMean rf x) atTop (𝓝 1) := by
  have h := (((tendsto_pow_atTop_nhds_zero_of_abs_lt_one hf).const_sub 1).const_mul (-1 / 2)).add
    (((tendsto_pow_atTop_nhds_zero_of_abs_lt_one hs).const_sub 1).const_mul (3 / 2))
  rw [show (-1 / 2 : ℝ) * (1 - 0) + 3 / 2 * (1 - 0) = 1 by norm_num] at h
  exact h

/-- The as-built form of `own_tendsto_one`: with `η > 0`, `s₀ > 0`, `Γ ≥ 0` and `η(Γ + s₀/8) < 2`, the factors
`r_f = 1 − η(Γ + s₀/8)` and `r_s = 1 − η s₀/8` lie in `(-1, 1)` and the right home's mean match tends to `+1`. -/
theorem own_tendsto_one_of {η Γ s0 : ℝ} (hη : 0 < η) (hs0 : 0 < s0) (hΓ : 0 ≤ Γ) (h2 : η * (Γ + s0 / 8) < 2) :
    Tendsto (ownMean (1 - η * (Γ + s0 / 8)) (η * s0 / 8)) atTop (𝓝 1) := by
  have hx : 0 < η * s0 / 8 := by positivity
  have hxf : η * s0 / 8 ≤ η * (Γ + s0 / 8) := by nlinarith
  refine own_tendsto_one (abs_lt.2 ⟨by linarith, by linarith⟩) (abs_lt.2 ⟨by linarith, by linarith⟩)

/-- **THE WRONG HOMES SIT BELOW `-u`.** For `0 ≤ r_f ≤ 1 − x`, the other contexts' mean match is at most `-u`,
`u = 1 − (1 − x)^k` the learned fraction (the fast mode is spent at least as fast as the slow one). -/
theorem othMean_le_neg_learned {rf x : ℝ} (hf : 0 ≤ rf) (hfx : rf ≤ 1 - x) (k : ℕ) :
    othMean rf x k ≤ -(1 - (1 - x) ^ k) := by
  have := pow_le_pow_left₀ hf hfx k
  unfold othMean; linarith

/-- **THE WRONG HOMES REACH THE FLOOR** once `r_f^k ≤ 2/5` (for `0 ≤ 1 − x ≤ 1`): `othMean ≤ -3/10`, where the as-built
gain is `3/5`. -/
theorem othMean_floor {rf x : ℝ} (hx0 : 0 ≤ 1 - x) (hx1 : 1 - x ≤ 1) {k : ℕ} (hk : rf ^ k ≤ 2 / 5) :
    othMean rf x k ≤ -(3 / 10) ∧ gainAB (othMean rf x k) = 3 / 5 := by
  have h1 : (1 - x) ^ k ≤ 1 := pow_le_one₀ hx0 hx1
  have h : othMean rf x k ≤ -(3 / 10) := by unfold othMean; linarith
  exact ⟨h, barGain_plateaus.2.2.2 _ h⟩

/-! ## Part A.4 — the between-context share of the two-mode readings -/

section Share

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {K : ℕ}

/-- The mean reading over `K` equally likely contexts. -/
noncomputable def meanReading (a : Fin K → E) : E := (1 / (K : ℝ)) • ∑ c, a c

/-- The readings' mean power (info_phase.py `power_split`'s `tot`, contexts equally likely, no within-context part). -/
noncomputable def totalPower (a : Fin K → E) : ℝ := (1 / (K : ℝ)) * ∑ c, ‖a c‖ ^ 2

/-- The between-context power (`power_split`'s `between`: `∑_c n_c |mean_c − mean|²/n`, equal `n_c`). -/
noncomputable def betweenPower (a : Fin K → E) : ℝ := (1 / (K : ℝ)) * ∑ c, ‖a c - meanReading a‖ ^ 2

/-- The between-context share `s² = between/total` (map_data's s2). -/
noncomputable def betweenShare (a : Fin K → E) : ℝ := betweenPower a / totalPower a

/-- A row of the Gram matrix `Γ + s₀ [c = c']` sums to `K Γ + s₀`. -/
theorem gram_row_sum (Γ s0 : ℝ) (c : Fin K) :
    ∑ c' : Fin K, (Γ + if c = c' then s0 else 0) = (K : ℝ) * Γ + s0 := by
  rw [Finset.sum_add_distrib, Finset.sum_ite_eq Finset.univ c, if_pos (Finset.mem_univ c)]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]

/-- **THE SHARE AT THE LEVEL OF THE GRAM MATRIX.** Readings with `⟪a_c, a_c'⟫ = Γ + s₀ [c = c']` have total power
`Γ + s₀`, mean power `‖ā‖² = Γ + s₀/K` and between-context power `((K − 1)/K) s₀`. -/
theorem gram_powers (hK : 0 < K) (Γ s0 : ℝ) (a : Fin K → E)
    (hgram : ∀ c c', ⟪a c, a c'⟫ = Γ + if c = c' then s0 else 0) :
    totalPower a = Γ + s0 ∧ ‖meanReading a‖ ^ 2 = Γ + s0 / K ∧ betweenPower a = ((K : ℝ) - 1) / K * s0 := by
  have hK' : (K : ℝ) ≠ 0 := by exact_mod_cast hK.ne'
  have hself : ∀ c, ‖a c‖ ^ 2 = Γ + s0 := by
    intro c; rw [← real_inner_self_eq_norm_sq, hgram, if_pos rfl]
  have hrow : ∀ c, ⟪a c, meanReading a⟫ = Γ + s0 / K := by
    intro c
    unfold meanReading
    rw [real_inner_smul_right, inner_sum]
    simp only [hgram]
    rw [gram_row_sum]
    field_simp
  have hbar : ‖meanReading a‖ ^ 2 = Γ + s0 / K := by
    rw [← real_inner_self_eq_norm_sq]
    show ⟪(1 / (K : ℝ)) • ∑ c, a c, meanReading a⟫ = Γ + s0 / K
    rw [real_inner_smul_left, sum_inner, Finset.sum_congr rfl fun c _ => hrow c]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp
  refine ⟨?_, hbar, ?_⟩
  · unfold totalPower
    simp only [hself, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp
  · have hdiff : ∀ c, ‖a c - meanReading a‖ ^ 2 = s0 - s0 / K := by
      intro c; rw [norm_sub_sq_real, hself, hrow, hbar]; ring
    unfold betweenPower
    simp only [hdiff, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp

/-- **THE BETWEEN-CONTEXT SHARE OF THE TWO-MODE READINGS.** For unit readings `a_c = √Γ e + √s₀ u_c` (`Γ + s₀ = 1`,
`e` a unit vector, the `u_c` orthonormal and orthogonal to `e`) the between-context share is `s² = ((K − 1)/K) s₀`, so
the contrast mode's rate is `x = η s₀/K = η s²/(K − 1)` (for `K ≥ 2`). -/
theorem betweenShare_eq (hK : 2 ≤ K) {Γ s0 : ℝ} (hΓ : 0 ≤ Γ) (hs : 0 ≤ s0) (hunit : Γ + s0 = 1) (e : E)
    (u : Fin K → E) (he : ⟪e, e⟫ = 1) (heu : ∀ c, ⟪e, u c⟫ = 0)
    (hu : ∀ c c', ⟪u c, u c'⟫ = if c = c' then 1 else 0) (η : ℝ) :
    betweenShare (twoModeReading Γ s0 e u) = ((K : ℝ) - 1) / K * s0 ∧
      η * s0 / K = η * betweenShare (twoModeReading Γ s0 e u) / ((K : ℝ) - 1) := by
  have hK0 : 0 < K := by omega
  have hK1 : (1 : ℝ) < K := by exact_mod_cast hK
  obtain ⟨htot, -, hbet⟩ := gram_powers hK0 Γ s0 _ (twoModeReading_gram hΓ hs e u he heu hu)
  have hshare : betweenShare (twoModeReading Γ s0 e u) = ((K : ℝ) - 1) / K * s0 := by
    unfold betweenShare; rw [htot, hbet, hunit, div_one]
  refine ⟨hshare, ?_⟩
  rw [hshare]
  have h1 : (K : ℝ) - 1 ≠ 0 := by linarith
  have h2 : (K : ℝ) ≠ 0 := by linarith
  field_simp

end Share

/-! ## Part A.5 — the delta rule's error energy, and its resting excess error -/

section Energy

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **THE ENERGY RELATION (exact, one write).** For a unit reading `a`, any reference row `W*`, the a-priori error
`e_a = ⟪W* − W, a⟫` and the reference's residual `v = y − ⟪W*, a⟫`, one delta write `W' = W + η (y − ⟪W, a⟫) a` gives
`‖W* − W'‖² = ‖W* − W‖² − 2η (e_a + v) e_a + η² (e_a + v)²`. -/
theorem nlms_energy (W Wstar a : E) (η y : ℝ) (ha : ‖a‖ = 1) :
    ‖Wstar - MarkingSpread.deltaStep W a η y‖ ^ 2 =
      ‖Wstar - W‖ ^ 2 - 2 * η * (⟪Wstar - W, a⟫ + (y - ⟪Wstar, a⟫)) * ⟪Wstar - W, a⟫ +
        η ^ 2 * (⟪Wstar - W, a⟫ + (y - ⟪Wstar, a⟫)) ^ 2 := by
  have h1 : Wstar - MarkingSpread.deltaStep W a η y = (Wstar - W) - (η * (y - ⟪W, a⟫)) • a := by
    unfold MarkingSpread.deltaStep; abel
  have h2 : y - ⟪W, a⟫ = ⟪Wstar - W, a⟫ + (y - ⟪Wstar, a⟫) := by rw [inner_sub_left]; ring
  rw [h1, norm_sub_sq_real, real_inner_smul_right, norm_smul, mul_pow, Real.norm_eq_abs, sq_abs, ha, h2]
  ring

/-- **THE RESTING EXCESS ERROR IS ROWAVERAGING'S `varFixed`.** If the expected change of the error energy vanishes,
`0 = −2η(m + c) + η²(m + 2c + J)` (the expectation of `nlms_energy` with `m = E e_a²`, `c = E[e_a v]`,
`J = E v²`), and the a-priori error is uncorrelated with the residual (`c = 0`), then for `0 < η < 2` the excess error
is
`m = η J/(2 − η) = RowAveraging.varFixed η J`: at `η = 1/2`, `J/3`. -/
theorem nlms_steady {η m c J : ℝ} (h0 : 0 < η) (h2 : η < 2)
    (hstat : 0 = -2 * η * (m + c) + η ^ 2 * (m + 2 * c + J)) (horth : c = 0) :
    m = RowAveraging.varFixed η J := by
  subst horth
  have h : η * (m * (2 - η) - η * J) = 0 := by linarith
  rcases mul_eq_zero.mp h with h' | h'
  · exact absurd h' h0.ne'
  · unfold RowAveraging.varFixed
    rw [eq_div_iff (by linarith)]; linarith

/-- **THE STEADY STATE FROM THE ENERGY RELATION, OVER A FINITE ENSEMBLE.** For a finite ensemble of rows `W i` with unit
readings `a i`, labels `y i` and weights `p i`, if one delta write leaves the weighted error energy unchanged
(stationarity) and the weighted correlation of the a-priori error with the residual vanishes, the weighted excess error
`m = ∑ p e_a²` equals `RowAveraging.varFixed η J`, `J = ∑ p v²`. -/
theorem nlms_steady_of_ensemble {ι : Type*} (s : Finset ι) (p : ι → ℝ) (W a : ι → E) (y : ι → ℝ) (Wstar : E)
    {η : ℝ} (h0 : 0 < η) (h2 : η < 2) (ha : ∀ i ∈ s, ‖a i‖ = 1)
    (hstat : ∑ i ∈ s, p i * ‖Wstar - MarkingSpread.deltaStep (W i) (a i) η (y i)‖ ^ 2 =
      ∑ i ∈ s, p i * ‖Wstar - W i‖ ^ 2)
    (horth : ∑ i ∈ s, p i * (⟪Wstar - W i, a i⟫ * (y i - ⟪Wstar, a i⟫)) = 0) :
    ∑ i ∈ s, p i * ⟪Wstar - W i, a i⟫ ^ 2 = RowAveraging.varFixed η (∑ i ∈ s, p i * (y i - ⟪Wstar, a i⟫) ^ 2) := by
  set ea : ι → ℝ := fun i => ⟪Wstar - W i, a i⟫ with hea
  set v : ι → ℝ := fun i => y i - ⟪Wstar, a i⟫ with hv
  have key : ∀ i ∈ s, p i * ‖Wstar - MarkingSpread.deltaStep (W i) (a i) η (y i)‖ ^ 2 =
      p i * ‖Wstar - W i‖ ^ 2 + (-2 * η * (p i * ea i ^ 2 + p i * (ea i * v i)) +
        η ^ 2 * (p i * ea i ^ 2 + 2 * (p i * (ea i * v i)) + p i * v i ^ 2)) := by
    intro i hi
    rw [nlms_energy (W i) Wstar (a i) η (y i) (ha i hi)]
    simp only [hea, hv]; ring
  rw [Finset.sum_congr rfl key, Finset.sum_add_distrib] at hstat
  have hlin : ∑ i ∈ s, (-2 * η * (p i * ea i ^ 2 + p i * (ea i * v i)) +
      η ^ 2 * (p i * ea i ^ 2 + 2 * (p i * (ea i * v i)) + p i * v i ^ 2)) =
      -2 * η * (∑ i ∈ s, p i * ea i ^ 2 + ∑ i ∈ s, p i * (ea i * v i)) +
        η ^ 2 * (∑ i ∈ s, p i * ea i ^ 2 + 2 * ∑ i ∈ s, p i * (ea i * v i) + ∑ i ∈ s, p i * v i ^ 2) := by
    simp only [Finset.sum_add_distrib, ← Finset.mul_sum]
  rw [hlin] at hstat
  exact nlms_steady h0 h2 (by linarith) horth

end Energy

/-! ## Part A.6 — the drive gap a plateau step guarantees -/

/-- **THE DRIVE GAP OF THE PLATEAUS** (the quantitative form of ContextGain's two-sided floor). With drives `D₀ k g(m)`,
key matches `kr ≥ klo ≥ 0` (the right home) and `0 ≤ kw ≤ khi` (a wrong home): a right home at the lift
(`m_r ≥ 3/10`) against a wrong home at most neutral (`m_w ≤ 3/20`) leads by at least `D₀ (7/5 klo − 17/20 khi)`; a
right home at least neutral (`m_r ≥ −3/20`) against a wrong home on the floor (`m_w ≤ −3/10`), by at least
`D₀ (17/20 klo − 3/5 khi)`. -/
theorem drive_gap_of_plateaus {D0 klo khi kr kw mr mw : ℝ} (hD : 0 < D0) (hk : 0 ≤ klo) (hr : klo ≤ kr)
    (hw0 : 0 ≤ kw) (hw : kw ≤ khi) :
    (3 / 10 ≤ mr → mw ≤ 3 / 20 →
        D0 * (7 / 5 * klo - 17 / 20 * khi) ≤ D0 * kr * gainAB mr - D0 * kw * gainAB mw) ∧
      (-(3 / 20) ≤ mr → mw ≤ -(3 / 10) →
        D0 * (17 / 20 * klo - 3 / 5 * khi) ≤ D0 * kr * gainAB mr - D0 * kw * gainAB mw) := by
  obtain ⟨hmono, hlift, hneut, hfloor⟩ := barGain_plateaus
  constructor
  · intro hmr hmw
    have hgr : gainAB mr = 7 / 5 := hlift mr hmr
    have hgw : gainAB mw ≤ 17 / 20 := (hmono hmw).trans_eq (hneut _ (by rw [abs_le]; norm_num))
    have hgw0 : 0 ≤ gainAB mw := by linarith [(gainAB_mem mw).1]
    rw [hgr]
    have h1 : kw * gainAB mw ≤ khi * (17 / 20) :=
      mul_le_mul hw hgw hgw0 (by linarith)
    nlinarith
  · intro hmr hmw
    have hgr : 17 / 20 ≤ gainAB mr := (hneut _ (by rw [abs_le]; norm_num)).symm.le.trans (hmono hmr)
    have hgw : gainAB mw = 3 / 5 := hfloor mw hmw
    rw [hgw]
    have h1 : klo * (17 / 20) ≤ kr * gainAB mr := mul_le_mul hr hgr (by norm_num) (by linarith)
    nlinarith

/-- As built (`D₀ = 31.5`, equal key matches `0.71`): the lift-over-neutral step is a drive gap of
`31.5 · 0.71 · 0.55 = 12.30075`, the neutral-over-floor step `31.5 · 0.71 · 0.25 = 5.59125`. -/
theorem as_built_gaps :
    (63 / 2 : ℝ) * (7 / 5 * (71 / 100) - 17 / 20 * (71 / 100)) = 63 / 2 * (71 / 100) * (11 / 20) ∧
      (63 / 2 : ℝ) * (71 / 100) * (11 / 20) = 12.30075 ∧
      (63 / 2 : ℝ) * (17 / 20 * (71 / 100) - 3 / 5 * (71 / 100)) = 5.59125 := by
  norm_num

/-! ## Part A.7 — bands for depth: one band per factor 3 of depth -/

/-- **THE SLOWEST OF `B` BANDS REACHES EVERY ONSET BELOW `(5/4) 3^(B−1)`.** Band rates `1/(2·3^b)` (effective e-fold
`2·3^b` presentations), each band's own slow average at a third of its rate (`c = 3`), a strike of at least six floors:
AdaptationHorizon's `per_band_reach` reads it strictly above the floor at every onset `n < (5/4) 3^(B−1)`
(`B = 6`: `n ≤ 303`, `as_built_slowest_band`). -/
theorem band_reach {A θ : ℝ} (hθ : 0 < θ) (hA : 6 * θ ≤ A) (B n : ℕ) (hn : (n : ℝ) < 5 / 4 * 3 ^ (B - 1)) :
    θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (B - 1))))) ((1 / (2 * 3 ^ (B - 1))) / 3) n := by
  have hA0 : 0 < A := by linarith
  have hT : (1 : ℝ) ≤ 3 ^ (B - 1) := one_le_pow₀ (by norm_num)
  have hT0 : (0 : ℝ) < 3 ^ (B - 1) := by linarith
  have hr : (0 : ℝ) < 1 / (2 * 3 ^ (B - 1)) := by positivity
  have hrc : 1 / (2 * 3 ^ (B - 1)) ≤ (3 : ℝ) := by
    rw [div_le_iff₀ (by positivity)]; nlinarith
  have hθA : θ / A ≤ 1 / 6 := by rw [div_le_iff₀ hA0]; linarith
  refine (AdaptationHorizon.per_band_reach hθ hA0 hr (by norm_num) hrc).1 n ?_
  have e : (n : ℝ) * (1 / (2 * 3 ^ (B - 1))) * (1 + 3) = 2 * n / 3 ^ (B - 1) := by field_simp; ring
  rw [e]
  have h2 : 2 * (n : ℝ) / 3 ^ (B - 1) < 5 / 2 := by rw [div_lt_iff₀ hT0]; linarith
  linarith

/-- **BANDS FOR DEPTH.** With `B` bands as in `band_reach`, a strike `D` presentations back (read at onset `D − 1`) is
read above the floor whenever `D − 1 < (5/4) 3^(B−1)`: 6 bands to `D = 304`, 7 to `912`, 8 to `2734`. -/
theorem bands_for_depth {A θ : ℝ} (hθ : 0 < θ) (hA : 6 * θ ≤ A) {B D : ℕ}
    (hD : ((D : ℝ) - 1) < 5 / 4 * 3 ^ (B - 1)) :
    θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (B - 1))))) ((1 / (2 * 3 ^ (B - 1))) / 3) (D - 1) := by
  refine band_reach hθ hA B (D - 1) ?_
  rcases Nat.eq_zero_or_pos D with h | h
  · subst h; simp only [Nat.zero_sub, Nat.cast_zero]; positivity
  · rw [Nat.cast_sub h, Nat.cast_one]; exact hD

/-- The necessary side: a readable strike on the slowest of `B` bands has `n ≤ 2·3^(B−1) log(A/θ)` (`≤ 2·3^(B−1) log 6`
for a strike of at most six floors: 871 at `B = 6`). -/
theorem band_cap {A θ : ℝ} (hθ : 0 < θ) (hA0 : 0 < A) (B n : ℕ)
    (hread : θ ≤ AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (B - 1))))) ((1 / (2 * 3 ^ (B - 1))) / 3) n) :
    (n : ℝ) ≤ 2 * 3 ^ (B - 1) * Real.log (A / θ) := by
  have hT : (1 : ℝ) ≤ 3 ^ (B - 1) := one_le_pow₀ (by norm_num)
  have hr : (0 : ℝ) < 1 / (2 * 3 ^ (B - 1)) := by positivity
  have hrc : 1 / (2 * 3 ^ (B - 1)) ≤ (3 : ℝ) := by
    rw [div_le_iff₀ (by positivity)]; nlinarith
  have h := ((AdaptationHorizon.per_band_reach hθ hA0 hr (by norm_num) hrc).2 n hread).1
  have e : (n : ℝ) = 2 * 3 ^ (B - 1) * (1 / (2 * 3 ^ (B - 1)) * n) := by field_simp
  rw [e]
  exact mul_le_mul_of_nonneg_left h (by positivity)

/-- **ONE BAND PER FACTOR 3 SUFFICES.** If `B ≥ 1 + ⌈log₃((D − 1)/(5/4))⌉` then `D − 1 < (5/4) 3^(B−1)`: the
ceiling suffices because `5·3^m = 4(D − 1)` is impossible (odd against even). -/
theorem reach_of_ceil {B D : ℕ} (hB : 1 + ⌈Real.logb 3 (((D : ℝ) - 1) / (5 / 4))⌉₊ ≤ B) :
    ((D : ℝ) - 1) < 5 / 4 * 3 ^ (B - 1) := by
  set m := B - 1 with hm
  have hm' : ⌈Real.logb 3 (((D : ℝ) - 1) / (5 / 4))⌉₊ ≤ m := by omega
  have hpos : (0 : ℝ) < 5 / 4 * 3 ^ m := by positivity
  rcases le_or_gt D 1 with hD | hD
  · have : (D : ℝ) ≤ 1 := by exact_mod_cast hD
    linarith
  · have hD' : (2 : ℝ) ≤ D := by exact_mod_cast hD
    have hx : 0 < ((D : ℝ) - 1) / (5 / 4) := by apply div_pos <;> linarith
    have hL : Real.logb 3 (((D : ℝ) - 1) / (5 / 4)) ≤ m :=
      (Nat.le_ceil _).trans (by exact_mod_cast hm')
    have h3 : ((D : ℝ) - 1) / (5 / 4) ≤ (3 : ℝ) ^ m := by
      calc ((D : ℝ) - 1) / (5 / 4) = (3 : ℝ) ^ (Real.logb 3 (((D : ℝ) - 1) / (5 / 4))) :=
            (Real.rpow_logb (by norm_num) (by norm_num) hx).symm
        _ ≤ (3 : ℝ) ^ (m : ℝ) := Real.rpow_le_rpow_of_exponent_le (by norm_num) hL
        _ = (3 : ℝ) ^ m := Real.rpow_natCast 3 m
    have hle : (D : ℝ) - 1 ≤ 5 / 4 * 3 ^ m := by
      rw [div_le_iff₀ (by norm_num)] at h3; linarith
    have hne : (D : ℝ) - 1 ≠ 5 / 4 * 3 ^ m := by
      intro h
      have hcast : ((4 * (D - 1) : ℕ) : ℝ) = ((5 * 3 ^ m : ℕ) : ℝ) := by
        push_cast [Nat.cast_sub (by omega : 1 ≤ D)]; linarith
      have hnat : 4 * (D - 1) = 5 * 3 ^ m := by exact_mod_cast hcast
      have hodd : (5 * 3 ^ m) % 2 = 1 := by rw [Nat.mul_mod, Nat.pow_mod]; norm_num
      omega
    exact lt_of_le_of_ne hle hne

/-- The certificate's band schedule `B(D) = max(6, 1 + ⌈log₃((D − 1)/(5/4))⌉)`. -/
noncomputable def bandSchedule (D : ℕ) : ℕ := max 6 (1 + ⌈Real.logb 3 (((D : ℝ) - 1) / (5 / 4))⌉₊)

/-- **THE SCHEDULE REACHES EVERY DEPTH.** `D − 1 < (5/4) 3^(B(D)−1)` for every `D`: 6 bands to `D = 304`, then one more
per factor 3. -/
theorem bandSchedule_reaches (D : ℕ) : ((D : ℝ) - 1) < 5 / 4 * 3 ^ (bandSchedule D - 1) :=
  reach_of_ceil (le_max_right _ _)

/-- As built and beyond: 6 bands read a strike of at least six floors at every depth to 304 (`as_built_slowest_band`'s
`n ≤ 303`), 7 bands to 912, 8 bands to 2734. -/
theorem bands_as_built {A θ : ℝ} (hθ : 0 < θ) (hA : 6 * θ ≤ A) (D : ℕ) :
    (D ≤ 304 → θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (6 - 1))))) ((1 / (2 * 3 ^ (6 - 1))) / 3)
        (D - 1)) ∧
      (D ≤ 912 → θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (7 - 1))))) ((1 / (2 * 3 ^ (7 - 1))) / 3)
        (D - 1)) ∧
      (D ≤ 2734 → θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (8 - 1))))) ((1 / (2 * 3 ^ (8 - 1))) / 3)
        (D - 1)) := by
  refine ⟨fun hD => bands_for_depth hθ hA ?_, fun hD => bands_for_depth hθ hA ?_, fun hD => bands_for_depth hθ hA ?_⟩
  · have : (D : ℝ) ≤ 304 := by exact_mod_cast hD
    norm_num; linarith
  · have : (D : ℝ) ≤ 912 := by exact_mod_cast hD
    norm_num; linarith
  · have : (D : ℝ) ≤ 2734 := by exact_mod_cast hD
    norm_num; linarith

/-- **THE REACH AT ANY STRIKE-TO-FLOOR RATIO.** If the floor is at most the fraction `q` of the strike (`θ ≤ q A`), the
slowest of `B` bands (as in `band_reach`) reads every onset `n < (3/2)(1 − q) 3^(B−1)`; six floors (`q = 1/6`) is
`band_reach`'s `(5/4) 3^(B−1)`. -/
theorem band_reach_ratio {A θ q : ℝ} (hθ : 0 < θ) (hA0 : 0 < A) (hθA : θ ≤ q * A) (B n : ℕ)
    (hn : (n : ℝ) < 3 / 2 * (1 - q) * 3 ^ (B - 1)) :
    θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (B - 1))))) ((1 / (2 * 3 ^ (B - 1))) / 3) n := by
  have hT : (1 : ℝ) ≤ 3 ^ (B - 1) := one_le_pow₀ (by norm_num)
  have hT0 : (0 : ℝ) < 3 ^ (B - 1) := by linarith
  have hr : (0 : ℝ) < 1 / (2 * 3 ^ (B - 1)) := by positivity
  have hrc : 1 / (2 * 3 ^ (B - 1)) ≤ (3 : ℝ) := by
    rw [div_le_iff₀ (by positivity)]; nlinarith
  have hθq : θ / A ≤ q := by rw [div_le_iff₀ hA0]; linarith
  refine (AdaptationHorizon.per_band_reach hθ hA0 hr (by norm_num) hrc).1 n ?_
  have e : (n : ℝ) * (1 / (2 * 3 ^ (B - 1))) * (1 + 3) = 2 * n / 3 ^ (B - 1) := by field_simp; ring
  rw [e]
  have h2 : 2 * (n : ℝ) / 3 ^ (B - 1) < 3 * (1 - q) := by rw [div_lt_iff₀ hT0]; linarith
  linarith

/-- **THE REACH AT THE RAISED FLOOR.** AdaptationHorizon's SCOPE: a band's own slower average follows less of the
thermal noise, so the floor kept at three thermal spreads rises and the slowest band's strike-to-floor ratio falls from
about 6 to about 3; its receipt takes a strike of five halves of a floor (`as_built_slowest_band`: every onset
`n ≤ 218`). At `A ≥ (5/2) θ` the slowest band reads every onset `n < (9/10) 3^(B−1)`: 6 bands to `D = 219`, 7 to
`657`, 8 to `1969` (at six floors, `bands_as_built`: 304, 912, 2734). -/
theorem bands_raised_floor {A θ : ℝ} (hθ : 0 < θ) (hA : 5 / 2 * θ ≤ A) (D : ℕ) :
    (D ≤ 219 → θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (6 - 1))))) ((1 / (2 * 3 ^ (6 - 1))) / 3)
        (D - 1)) ∧
      (D ≤ 657 → θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (7 - 1))))) ((1 / (2 * 3 ^ (7 - 1))) / 3)
        (D - 1)) ∧
      (D ≤ 1969 → θ < AdaptationHorizon.dev A (Real.exp (-(1 / (2 * 3 ^ (8 - 1))))) ((1 / (2 * 3 ^ (8 - 1))) / 3)
        (D - 1)) := by
  have hA0 : 0 < A := by linarith
  have hθA : θ ≤ 2 / 5 * A := by linarith
  refine ⟨fun hD => band_reach_ratio hθ hA0 hθA 6 (D - 1) ?_, fun hD => band_reach_ratio hθ hA0 hθA 7 (D - 1) ?_,
    fun hD => band_reach_ratio hθ hA0 hθA 8 (D - 1) ?_⟩
  · have h : ((D - 1 : ℕ) : ℝ) ≤ 218 := by exact_mod_cast (show D - 1 ≤ 218 by omega)
    norm_num; linarith
  · have h : ((D - 1 : ℕ) : ℝ) ≤ 656 := by exact_mod_cast (show D - 1 ≤ 656 by omega)
    norm_num; linarith
  · have h : ((D - 1 : ℕ) : ℝ) ≤ 1968 := by exact_mod_cast (show D - 1 ≤ 1968 by omega)
    norm_num; linarith

/-! ## Part A.8 — the budget scales as a power of the depth -/

/-- The least number of combinations `P` whose `8P` available writes reach a threshold of `w` writes: `⌈w/8⌉`. -/
noncomputable def leastBudget (w : ℝ) : ℕ := ⌈w / 8⌉₊

/-- `leastBudget w` is the least `P` with `w ≤ 8P`. -/
theorem leastBudget_spec (w : ℝ) : w ≤ 8 * (leastBudget w : ℝ) ∧ ∀ P : ℕ, w ≤ 8 * (P : ℝ) → leastBudget w ≤ P := by
  refine ⟨?_, fun P hP => Nat.ceil_le.2 (by linarith)⟩
  have := Nat.le_ceil (w / 8)
  unfold leastBudget; linarith

/-- **THE BUDGET SCALING.** If the per-write rate obeys `x(D) ≥ x₀ (D/D₀)^(−β)` (and `x(D) < 1`) for every depth
`D ≥ D₀ > 0`, the least training budget whose `8P` writes bring the right home's mean match to `θ` is at most
`L/(8 x₀) (D/D₀)^β + 1`, `L = log(t/(t − θ))`: polynomial in the depth, of exponent `β`. -/
theorem budget_scaling {t θ x0 β D0 : ℝ} {x : ℕ → ℝ} (hθ : 0 < θ) (hθt : θ < t) (hx0 : 0 < x0) (hD0 : 0 < D0)
    (hx : ∀ D : ℕ, D0 ≤ D → x0 * ((D : ℝ) / D0) ^ (-β) ≤ x D) (hx1 : ∀ D : ℕ, D0 ≤ D → x D < 1) :
    ∀ D : ℕ, D0 ≤ D → (leastBudget (ReadingBudget.writesNeeded t θ (x D)) : ℝ) ≤
      Real.log (t / (t - θ)) / (8 * x0) * ((D : ℝ) / D0) ^ β + 1 := by
  intro D hD
  have hr : 0 < (D : ℝ) / D0 := div_pos (by linarith) hD0
  have hlow : 0 < x0 * ((D : ℝ) / D0) ^ (-β) := mul_pos hx0 (Real.rpow_pos_of_pos hr _)
  have hxD : 0 < x D := lt_of_lt_of_le hlow (hx D hD)
  have hL := ReadingBudget.log_gap_pos hθ hθt
  have hW := ReadingBudget.writesNeeded_bounds hθ hθt hxD (hx1 D hD)
  have hW0 : 0 ≤ ReadingBudget.writesNeeded t θ (x D) := (ReadingBudget.writesNeeded_pos hθ hθt hxD (hx1 D hD)).le
  have h1 : ReadingBudget.writesNeeded t θ (x D) ≤ Real.log (t / (t - θ)) / (x0 * ((D : ℝ) / D0) ^ (-β)) :=
    hW.2.trans (div_le_div_of_nonneg_left hL.le hlow (hx D hD))
  have h2 : Real.log (t / (t - θ)) / (x0 * ((D : ℝ) / D0) ^ (-β)) =
      8 * (Real.log (t / (t - θ)) / (8 * x0) * ((D : ℝ) / D0) ^ β) := by
    rw [Real.rpow_neg hr.le]
    have : ((D : ℝ) / D0) ^ β ≠ 0 := (Real.rpow_pos_of_pos hr _).ne'
    field_simp
  have hceil := Nat.ceil_lt_add_one (show 0 ≤ ReadingBudget.writesNeeded t θ (x D) / 8 by positivity)
  unfold leastBudget
  linarith

/-- **THE EXPONENT FROM ITS PARTS: `β = 2(a + a_ε)`.** If the share obeys `s²(D) ≥ s₀ (D/D₀)^(−2a)` (H1) and the
efficiency `ε(D) ≥ ε₀ (D/D₀)^(−2a_ε)` (H2-weak), the rate `x(D) = ε(D) η s²(D)/7` obeys
`x(D) ≥ (ε₀ η s₀/7) (D/D₀)^(−2(a + a_ε))`. -/
theorem rate_power_law {η s0 ε0 a aε D0 : ℝ} {s2 ε : ℕ → ℝ} (hη : 0 ≤ η) (hs0 : 0 ≤ s0) (hε0 : 0 ≤ ε0)
    (hD0 : 0 < D0) (hs : ∀ D : ℕ, D0 ≤ D → s0 * ((D : ℝ) / D0) ^ (-(2 * a)) ≤ s2 D)
    (he : ∀ D : ℕ, D0 ≤ D → ε0 * ((D : ℝ) / D0) ^ (-(2 * aε)) ≤ ε D) :
    ∀ D : ℕ, D0 ≤ D → ε0 * η * s0 / 7 * ((D : ℝ) / D0) ^ (-(2 * (a + aε))) ≤ ε D * η * s2 D / 7 := by
  intro D hD
  have hr : 0 < (D : ℝ) / D0 := div_pos (by linarith) hD0
  have hsplit : ((D : ℝ) / D0) ^ (-(2 * (a + aε))) = ((D : ℝ) / D0) ^ (-(2 * a)) * ((D : ℝ) / D0) ^ (-(2 * aε)) := by
    rw [← Real.rpow_add hr]; ring_nf
  have ha0 : 0 ≤ ((D : ℝ) / D0) ^ (-(2 * a)) := (Real.rpow_pos_of_pos hr _).le
  have hb0 : 0 ≤ ((D : ℝ) / D0) ^ (-(2 * aε)) := (Real.rpow_pos_of_pos hr _).le
  have hS := hs D hD
  have hE := he D hD
  rw [hsplit]
  have hprod : (s0 * ((D : ℝ) / D0) ^ (-(2 * a))) * (ε0 * ((D : ℝ) / D0) ^ (-(2 * aε))) ≤ s2 D * ε D :=
    mul_le_mul hS hE (mul_nonneg hε0 hb0) ((mul_nonneg hs0 ha0).trans hS)
  have : ε0 * η * s0 / 7 * (((D : ℝ) / D0) ^ (-(2 * a)) * ((D : ℝ) / D0) ^ (-(2 * aε))) =
      η / 7 * ((s0 * ((D : ℝ) / D0) ^ (-(2 * a))) * (ε0 * ((D : ℝ) / D0) ^ (-(2 * aε)))) := by ring
  rw [this, show ε D * η * s2 D / 7 = η / 7 * (s2 D * ε D) by ring]
  exact mul_le_mul_of_nonneg_left hprod (by positivity)

/-! ## Part B — the composition: from the rows to the answer (the per-link probabilities as given reals)

No probability space is built here. Each per-link probability at a depth is a given real; the links between them (the
union bound, the plateau race, the answer) and the tails (sub-Gaussian match noise, the linearized thermal race) enter
as plain inequalities on those reals, named in each theorem. What is proven is everything else: the composition, the
monotonicity that moves each tail to its certified mean, and the certificate's arithmetic at every depth. -/

/-- **THE ANSWER LINK (L4, definitional).** With win probabilities `p h ≥ 0` over the homes `H` and probabilities
`q h ≥ 0` that a winning home answers right, the accuracy `∑ p h q h` is at least `q_min · P(winner ∈ R)` for any set
`R ⊆ H` (the right-class homes) on which every `q h ≥ q_min`. -/
theorem acc_ge_sum {ι : Type*} (H R : Finset ι) (hRH : R ⊆ H) (p q : ι → ℝ) (hp : ∀ h ∈ H, 0 ≤ p h)
    (hq : ∀ h ∈ H, 0 ≤ q h) {qmin : ℝ} (hqR : ∀ h ∈ R, qmin ≤ q h) :
    qmin * ∑ h ∈ R, p h ≤ ∑ h ∈ H, p h * q h := by
  rw [Finset.mul_sum]
  calc ∑ h ∈ R, qmin * p h ≤ ∑ h ∈ R, p h * q h :=
        Finset.sum_le_sum fun h hh => by nlinarith [mul_nonneg (hp h (hRH hh)) (sub_nonneg.2 (hqR h hh))]
    _ ≤ ∑ h ∈ H, p h * q h :=
        Finset.sum_le_sum_of_subset_of_nonneg hRH fun h hh _ => mul_nonneg (hp h hh) (hq h hh)

/-- **THE COMPOSITION (the union bound, in plain reals).** Let `p_R` be the probability that the right home's onset
match is below the lift edge, `p_W` that some wrong home's is above neutral, `p_F ∈ [0, 1]` the probability of a race
flip given the plateau order, `p_O` the probability of the plateau order and `p_win` that the winner is a right-class
home. If the plateau order fails only when one of the first two events occurs (`1 − p_R − p_W ≤ p_O`, the union bound),
the winner is right-class whenever the order holds and the race does not flip (`p_O (1 − p_F) ≤ p_win`), and the
accuracy is at least `q p_win` (L4), then `p_R ≤ ε_R`, `p_W ≤ ε_W`, `p_F ≤ ε_race` give
`accuracy ≥ q (1 − ε_R − ε_W − ε_race)`. -/
theorem acc_ge {acc q pWin pOrder pR pW pF εR εW εrace : ℝ} (hq : 0 ≤ q) (hacc : q * pWin ≤ acc)
    (hwin : pOrder * (1 - pF) ≤ pWin) (horder : 1 - pR - pW ≤ pOrder)
    (hR0 : 0 ≤ pR) (hW0 : 0 ≤ pW) (hF0 : 0 ≤ pF) (hF1 : pF ≤ 1)
    (hR : pR ≤ εR) (hW : pW ≤ εW) (hF : pF ≤ εrace) :
    q * (1 - εR - εW - εrace) ≤ acc := by
  have h1 : (1 - pR - pW) * (1 - pF) ≤ pOrder * (1 - pF) := mul_le_mul_of_nonneg_right horder (by linarith)
  have h2 : 1 - pR - pW - pF ≤ (1 - pR - pW) * (1 - pF) := by
    nlinarith [mul_nonneg (add_nonneg hR0 hW0) hF0]
  have h3 : 1 - εR - εW - εrace ≤ pWin := by linarith
  exact (mul_le_mul_of_nonneg_left h3 hq).trans hacc

/-- The sub-Gaussian lower-tail bound for a right home whose onset match has mean `μ ≥ 3/10` and variance proxy `σ²`:
`P(match < 3/10) ≤ exp(−(μ − 3/10)²/(2σ²))` (Mathlib's `HasSubgaussianMGF.measure_ge_le`; here a definition). -/
noncomputable def liftTail (σ μ : ℝ) : ℝ := Real.exp (-(μ - 3 / 10) ^ 2 / (2 * σ ^ 2))

/-- ... and the upper-tail bound for a wrong home whose match has mean `μ ≤ 3/20`: `P(match > 3/20)`. -/
noncomputable def neutralTail (σ μ : ℝ) : ℝ := Real.exp (-(3 / 20 - μ) ^ 2 / (2 * σ ^ 2))

/-- The certified lift line `θ_R = 3/10 + σ √(2 log(1/ε_R))`: a mean match there keeps the lift's tail at `ε_R`. -/
noncomputable def liftLine (σ εR : ℝ) : ℝ := 3 / 10 + σ * Real.sqrt (2 * Real.log (1 / εR))

theorem liftLine_ge {σ εR : ℝ} (hσ : 0 ≤ σ) : 3 / 10 ≤ liftLine σ εR := by
  unfold liftLine
  have := mul_nonneg hσ (Real.sqrt_nonneg (2 * Real.log (1 / εR)))
  linarith

/-- The lift's tail falls as the mean rises above the lift edge. -/
theorem liftTail_anti {σ μ₁ μ₂ : ℝ} (h1 : 3 / 10 ≤ μ₁) (h12 : μ₁ ≤ μ₂) : liftTail σ μ₂ ≤ liftTail σ μ₁ := by
  unfold liftTail
  apply Real.exp_le_exp.2
  apply div_le_div_of_nonneg_right _ (by positivity)
  have : (μ₁ - 3 / 10) ^ 2 ≤ (μ₂ - 3 / 10) ^ 2 := pow_le_pow_left₀ (by linarith) (by linarith) 2
  linarith

/-- The neutral tail rises with the mean below neutral. -/
theorem neutralTail_mono {σ μ₁ μ₂ : ℝ} (h12 : μ₁ ≤ μ₂) (h2 : μ₂ ≤ 3 / 20) : neutralTail σ μ₁ ≤ neutralTail σ μ₂ := by
  unfold neutralTail
  apply Real.exp_le_exp.2
  apply div_le_div_of_nonneg_right _ (by positivity)
  have : (3 / 20 - μ₂) ^ 2 ≤ (3 / 20 - μ₁) ^ 2 := pow_le_pow_left₀ (by linarith) (by linarith) 2
  linarith

/-- **THE NOISE HEADROOM.** A mean match at or above the certified line `θ_R` keeps the lift's tail at most `ε_R`
(`0 < ε_R ≤ 1`, `σ > 0`). -/
theorem liftTail_le {σ εR μ : ℝ} (hσ : 0 < σ) (hε0 : 0 < εR) (hε1 : εR ≤ 1) (hμ : liftLine σ εR ≤ μ) :
    liftTail σ μ ≤ εR := by
  have hL : 0 ≤ Real.log (1 / εR) := Real.log_nonneg (by rw [le_div_iff₀ hε0]; linarith)
  have hs : 0 ≤ σ * Real.sqrt (2 * Real.log (1 / εR)) := mul_nonneg hσ.le (Real.sqrt_nonneg _)
  have hsq : (σ * Real.sqrt (2 * Real.log (1 / εR))) ^ 2 = σ ^ 2 * (2 * Real.log (1 / εR)) := by
    rw [mul_pow, Real.sq_sqrt (by positivity)]
  have hge : σ ^ 2 * (2 * Real.log (1 / εR)) ≤ (μ - 3 / 10) ^ 2 := by
    rw [← hsq]; unfold liftLine at hμ; exact pow_le_pow_left₀ hs (by linarith) 2
  have hσ2 : 0 < 2 * σ ^ 2 := by positivity
  have hexp : -(μ - 3 / 10) ^ 2 / (2 * σ ^ 2) ≤ -Real.log (1 / εR) := by
    rw [div_le_iff₀ hσ2]; nlinarith
  unfold liftTail
  calc Real.exp (-(μ - 3 / 10) ^ 2 / (2 * σ ^ 2)) ≤ Real.exp (-Real.log (1 / εR)) := Real.exp_le_exp.2 hexp
    _ = εR := by rw [one_div, Real.log_inv, neg_neg, Real.exp_log hε0]

/-- **THE WRONG HOMES' UNION.** `n_W` wrong homes whose means are at most `μ ≤ 3/20` have neutral tails summing to at
most `n_W` times the tail at `μ`. -/
theorem wrong_tail_le {nW : ℕ} {σ μ : ℝ} (m : Fin nW → ℝ) (hm : ∀ w, m w ≤ μ) (hμ : μ ≤ 3 / 20) :
    ∑ w, neutralTail σ (m w) ≤ nW * neutralTail σ μ := by
  have h := Finset.sum_le_card_nsmul Finset.univ (fun w => neutralTail σ (m w)) (neutralTail σ μ)
    (fun w _ => neutralTail_mono (hm w) hμ)
  simpa [Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] using h

/-- **THE RACE'S UNION BOUND (thermal, linearized).** If each wrong home's flip probability given the plateau order is
at most RaceNoise's two-racer law `Φ(−fairRatio δ_w μ σ)` (its continuum limit, taken as the hypothesis) at a drive gap
`δ_w ≥ δ_min` (`drive_gap_of_plateaus`), and the race flips only if some wrong home wins its pair (`p_F ≤ ∑ flip`), then
`p_F ≤ n_W Φ(−fairRatio δ_min μ σ)`: the odds improve with the gap (`RaceNoise.ratio_mono_gap`,
`RaceNoise.Phi_mono`). -/
theorem wrong_wins_le {nW : ℕ} {μ σ δmin pF : ℝ} (hμ : 0 < μ) (hσ : 0 < σ) (flip δ : Fin nW → ℝ)
    (hlaw : ∀ w, flip w ≤ RaceNoise.Phi (-RaceNoise.fairRatio (δ w) μ σ)) (hgap : ∀ w, δmin ≤ δ w)
    (hunion : pF ≤ ∑ w, flip w) :
    pF ≤ nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μ σ) := by
  have hpair : ∀ w, flip w ≤ RaceNoise.Phi (-RaceNoise.fairRatio δmin μ σ) := fun w =>
    (hlaw w).trans (RaceNoise.Phi_mono (neg_le_neg ((RaceNoise.ratio_mono_gap hμ hσ).monotone (hgap w))))
  have h := Finset.sum_le_card_nsmul Finset.univ flip (RaceNoise.Phi (-RaceNoise.fairRatio δmin μ σ))
    (fun w _ => hpair w)
  simp only [Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h
  linarith

/-- **THE PLATEAU RACE IS WON BY THE RIGHT HOME (deterministic).** If the right home's amplitude `r` and a wrong home's
`w` obey one law `G` with a common signal `S` and the right home's drive is strictly larger at every time, from a fair
start (RaceLead's `lead_of_common`), then over any nonempty window of positive sample times the right home's mean
amplitude exceeds the wrong home's, so the argmax winner (organism.py `_winner`: the largest mean amplitude over the
recorded samples) is never that wrong home. -/
theorem winner_not_wrong {σ : Type*} {G : ℝ → σ → ℝ} {S : ℝ → σ} {hr hw r w : ℝ → ℝ}
    (hdr : ∀ t, 0 ≤ t → HasDerivWithinAt r (G (r t) (S t) + hr t) (Set.Ici 0) t)
    (hdw : ∀ t, 0 ≤ t → HasDerivWithinAt w (G (w t) (S t) + hw t) (Set.Ici 0) t)
    (h0 : w 0 ≤ r 0) (hh : ∀ t, 0 ≤ t → hw t < hr t) (T : Finset ℝ) (hT : T.Nonempty) (hpos : ∀ t ∈ T, 0 < t) :
    (∑ t ∈ T, w t) / T.card < (∑ t ∈ T, r t) / T.card := by
  have lead := RaceLead.lead_of_common hdr hdw h0 hh
  have hsum : ∑ t ∈ T, w t < ∑ t ∈ T, r t := Finset.sum_lt_sum_of_nonempty hT fun t ht => lead t (hpos t ht)
  have hc : (0 : ℝ) < T.card := by exact_mod_cast hT.card_pos
  exact div_lt_div_of_pos_right hsum hc

/-- The learned fraction after `k` writes at rate `x`: `u = 1 − (1 − x)^k`. -/
noncomputable def learned (x : ℝ) (k : ℕ) : ℝ := 1 - (1 - x) ^ k

/-- **THE COMPOSED DEPTH LAW.** At one depth, with `P` combinations of training (`8P` available writes per home), slow
rate `x` (`x = ε η s²/(K − 1)`, H2), fast factor `r_f ≥ 0`, learned fraction `u = 1 − (1 − x)^(8P)`, the design's means
`μ_own = −1/2 + (3/2) u` and `μ_oth = −1 + (r_f^(8P) + 1 − u)/2` (`othMean`), in the regime `μ_own ≥ 3/10`,
`μ_oth ≤ 3/20`. The hypotheses: the organism's right-home mean is at least the two-mode `ownMean` and every wrong home's
at most `othMean` (H2); each per-link probability is at most its tail at the home's own mean (H3: sub-Gaussian match
noise, the union over wrong homes, the linearized thermal race at the plateau gap `δ_min`); the union bound, the
plateau race and L4 as in `acc_ge`. Then
`accuracy ≥ q (1 − exp(−(μ_own − 3/10)²/(2σ²)) − n_W exp(−(3/20 − μ_oth)²/(2σ²)) − n_W Φ(−fairRatio δ_min μ σ_r))`. -/
theorem depth_law {acc q pWin pOrder pR pW pF σ rf x mR δmin μr σr : ℝ} {nW P : ℕ} {mW : Fin nW → ℝ}
    (hq : 0 ≤ q) (hf : 0 ≤ rf)
    (hown : 3 / 10 ≤ -1 / 2 + 3 / 2 * learned x (8 * P)) (hoth : othMean rf x (8 * P) ≤ 3 / 20)
    (hmR : ownMean rf x (8 * P) ≤ mR) (hmW : ∀ w, mW w ≤ othMean rf x (8 * P))
    (hR : pR ≤ liftTail σ mR) (hW : pW ≤ ∑ w, neutralTail σ (mW w))
    (hF : pF ≤ nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μr σr))
    (hR0 : 0 ≤ pR) (hW0 : 0 ≤ pW) (hF0 : 0 ≤ pF) (hF1 : pF ≤ 1)
    (horder : 1 - pR - pW ≤ pOrder) (hwin : pOrder * (1 - pF) ≤ pWin) (hacc : q * pWin ≤ acc) :
    q * (1 - liftTail σ (-1 / 2 + 3 / 2 * learned x (8 * P)) - nW * neutralTail σ (othMean rf x (8 * P)) -
        nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μr σr)) ≤ acc := by
  have hownM : -1 / 2 + 3 / 2 * learned x (8 * P) ≤ ownMean rf x (8 * P) := by
    have := pow_nonneg hf (8 * P)
    unfold ownMean learned; linarith
  have hRt : pR ≤ liftTail σ (-1 / 2 + 3 / 2 * learned x (8 * P)) :=
    hR.trans (liftTail_anti hown (hownM.trans hmR))
  have hWt : pW ≤ nW * neutralTail σ (othMean rf x (8 * P)) := hW.trans (wrong_tail_le mW hmW hoth)
  exact acc_ge hq hacc hwin horder hR0 hW0 hF0 hF1 hRt hWt hF

/-- **THE DEPTH CERTIFICATE (every depth `D`).** Schedules: `B(D)` bands with `B(D) ≥ 1 + ⌈log₃((D − 1)/(5/4))⌉`; a
training budget `P(D)` whose `8P(D)` writes reach the certified lift line, `writesNeeded (3/2) (θ_R + 1/2) x(D) ≤ 8P(D)`
at the rate `x(D) = ε(D) η s²(D)/7` (`0 < x(D) < 1`, a fast factor `0 ≤ r_f(D) ≤ 1 − x(D)`); the noise headroom
`θ_R = 3/10 + σ √(2 log(1/ε_R)) < 1`; the wrong homes' margin `n_W exp(−(3/20 + 1/2)²/(2σ²)) ≤ ε_W`; the race's
`n_W Φ(−fairRatio δ_min μ_r σ_r) ≤ ε_race`; and the split `ε_R + ε_W + ε_race ≤ 1 − A*/q`. Per-depth links as in
`depth_law` (H2: the organism's right-home mean is at least the two-mode `ownMean` and each wrong home's at most
`othMean`, at `x(D)`; H3: the tails; the union bound; the plateau race; L4). Then at EVERY depth `D` the slowest band
reads a strike of at least six floors `D` back above the floor, and the accuracy is at least `A*`. The two conclusions
are independent: the band clause does not enter the accuracy bound. (The right home reaches `θ_R` by `lift_writes`;
the wrong homes then sit below `−(2θ_R + 1)/3 ≤ −8/15` by `othMean_le_neg_learned`, so their margin to neutral is at
least `13/20`.) -/
theorem depth_certificate {Astar q σ εR εW εrace η δmin μr σr Ab θb : ℝ} {nW : ℕ}
    (s2 ε rf : ℕ → ℝ) (P B : ℕ → ℕ) (acc pWin pOrder pR pW pF mR : ℕ → ℝ) (mW : ℕ → Fin nW → ℝ)
    (hq : 0 < q) (hσ : 0 < σ) (hεR0 : 0 < εR) (hεR1 : εR ≤ 1) (hθb : 0 < θb) (hAb : 6 * θb ≤ Ab)
    (hB : ∀ D : ℕ, 1 + ⌈Real.logb 3 (((D : ℝ) - 1) / (5 / 4))⌉₊ ≤ B D)
    (hhead : liftLine σ εR < 1)
    (hx : ∀ D, 0 < ε D * η * s2 D / 7 ∧ ε D * η * s2 D / 7 < 1)
    (hfast : ∀ D, 0 ≤ rf D ∧ rf D ≤ 1 - ε D * η * s2 D / 7)
    (hP : ∀ D, ReadingBudget.writesNeeded (3 / 2) (liftLine σ εR + 1 / 2) (ε D * η * s2 D / 7) ≤ 8 * P D)
    (hW : nW * neutralTail σ (-1 / 2) ≤ εW)
    (hrace : nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μr σr) ≤ εrace)
    (hsplit : εR + εW + εrace ≤ 1 - Astar / q)
    (hmR : ∀ D, ownMean (rf D) (ε D * η * s2 D / 7) (8 * P D) ≤ mR D)
    (hmW : ∀ D w, mW D w ≤ othMean (rf D) (ε D * η * s2 D / 7) (8 * P D))
    (htR : ∀ D, 3 / 10 ≤ mR D → pR D ≤ liftTail σ (mR D))
    (htW : ∀ D, (∀ w, mW D w ≤ 3 / 20) → pW D ≤ ∑ w, neutralTail σ (mW D w))
    (htF : ∀ D, pF D ≤ nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μr σr))
    (hprob : ∀ D, 0 ≤ pR D ∧ 0 ≤ pW D ∧ 0 ≤ pF D ∧ pF D ≤ 1)
    (horder : ∀ D, 1 - pR D - pW D ≤ pOrder D) (hwin : ∀ D, pOrder D * (1 - pF D) ≤ pWin D)
    (hacc : ∀ D, q * pWin D ≤ acc D) :
    ∀ D : ℕ, θb < AdaptationHorizon.dev Ab (Real.exp (-(1 / (2 * 3 ^ (B D - 1))))) ((1 / (2 * 3 ^ (B D - 1))) / 3)
        (D - 1) ∧ Astar ≤ acc D := by
  intro D
  refine ⟨bands_for_depth hθb hAb (reach_of_ceil (hB D)), ?_⟩
  obtain ⟨hx0, hx1⟩ := hx D
  obtain ⟨hf0, hfx⟩ := hfast D
  obtain ⟨hR0, hW0, hF0, hF1⟩ := hprob D
  have hθR : 3 / 10 ≤ liftLine σ εR := liftLine_ge hσ.le
  have hk : ReadingBudget.writesNeeded (3 / 2) (liftLine σ εR + 1 / 2) (ε D * η * s2 D / 7) ≤
      ((8 * P D : ℕ) : ℝ) := by push_cast; exact hP D
  -- the right home reaches the certified line
  have hown : liftLine σ εR ≤ ownMean (rf D) (ε D * η * s2 D / 7) (8 * P D) :=
    lift_writes (by linarith) hhead hx0 hx1 hf0 (8 * P D) hk
  have hpR : pR D ≤ εR :=
    (htR D (by linarith [hmR D])).trans (liftTail_le hσ hεR0 hεR1 (hown.trans (hmR D)))
  -- the wrong homes then sit below -1/2
  have hu : (2 * liftLine σ εR + 1) / 3 ≤ learned (ε D * η * s2 D / 7) (8 * P D) := by
    have hm := (ReadingBudget.writesNeeded_iff (by linarith) (by linarith) hx0 hx1 (8 * P D)).2 hk
    unfold ReadingBudget.meanMatch at hm; unfold learned; linarith
  have hoth : othMean (rf D) (ε D * η * s2 D / 7) (8 * P D) ≤ -1 / 2 := by
    have := othMean_le_neg_learned hf0 hfx (8 * P D)
    unfold learned at hu; linarith
  have hpW : pW D ≤ εW :=
    (htW D fun w => by linarith [hmW D w]).trans
      ((wrong_tail_le (mW D) (fun w => (hmW D w).trans hoth) (by norm_num)).trans hW)
  have hpF : pF D ≤ εrace := (htF D).trans hrace
  have hA := acc_ge hq.le (hacc D) (hwin D) (horder D) hR0 hW0 hF0 hF1 hpR hpW hpF
  have h1 : Astar / q ≤ 1 - εR - εW - εrace := by linarith
  rw [div_le_iff₀ hq] at h1
  linarith

/-- **THE CERTIFICATE AT THE MEASURED ASYMPTOTE.** `depth_certificate`'s H2 bounds the organism's class means by the
two-mode closed forms, whose asymptotes are `±1` (contrast 2). The readings' own LMS contrast saturates lower
(`C_inf` 1.6-1.7 measured, so a right-home asymptote of about `+0.70` to `+0.80`), and the ladder measures the learned
fraction against that asymptote. Here H2 takes that form: the right home's mean rises from `−1/2` toward its own
asymptote `a_R(D)`, `m_R(D) ≥ −1/2 + (a_R(D) + 1/2) u(D)` with `u(D) = 1 − (1 − x(D))^(8P(D))`, and every wrong home's
mean is at most `−1/2`. With a line below the asymptote, `θ_R < a_R(D)`, and a budget
`writesNeeded (a_R(D) + 1/2) (θ_R + 1/2) x(D) ≤ 8P(D)`, the other hypotheses of `depth_certificate` give accuracy at
least `A*` at every depth. At `a_R = 1` the budget is `depth_certificate`'s; a lower asymptote raises it, by
`log((a_R + 1/2)/(a_R − θ_R)) / log(3/(2(1 − θ_R)))` (at `θ_R = 0.73`: about 1.7 at `a_R = 0.8`, 1.9 at `0.775`, 2.4
at `0.75`). -/
theorem depth_certificate_asymptote {Astar q σ εR εW εrace δmin μr σr : ℝ} {nW : ℕ}
    (x aR : ℕ → ℝ) (P : ℕ → ℕ) (acc pWin pOrder pR pW pF mR : ℕ → ℝ) (mW : ℕ → Fin nW → ℝ)
    (hq : 0 < q) (hσ : 0 < σ) (hεR0 : 0 < εR) (hεR1 : εR ≤ 1)
    (hx : ∀ D, 0 < x D ∧ x D < 1) (hhead : ∀ D, liftLine σ εR < aR D)
    (hP : ∀ D, ReadingBudget.writesNeeded (aR D + 1 / 2) (liftLine σ εR + 1 / 2) (x D) ≤ 8 * P D)
    (hW : nW * neutralTail σ (-1 / 2) ≤ εW)
    (hrace : nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μr σr) ≤ εrace)
    (hsplit : εR + εW + εrace ≤ 1 - Astar / q)
    (hmR : ∀ D, -1 / 2 + (aR D + 1 / 2) * learned (x D) (8 * P D) ≤ mR D)
    (hmW : ∀ D w, mW D w ≤ -1 / 2)
    (htR : ∀ D, 3 / 10 ≤ mR D → pR D ≤ liftTail σ (mR D))
    (htW : ∀ D, (∀ w, mW D w ≤ 3 / 20) → pW D ≤ ∑ w, neutralTail σ (mW D w))
    (htF : ∀ D, pF D ≤ nW * RaceNoise.Phi (-RaceNoise.fairRatio δmin μr σr))
    (hprob : ∀ D, 0 ≤ pR D ∧ 0 ≤ pW D ∧ 0 ≤ pF D ∧ pF D ≤ 1)
    (horder : ∀ D, 1 - pR D - pW D ≤ pOrder D) (hwin : ∀ D, pOrder D * (1 - pF D) ≤ pWin D)
    (hacc : ∀ D, q * pWin D ≤ acc D) :
    ∀ D : ℕ, Astar ≤ acc D := by
  intro D
  obtain ⟨hx0, hx1⟩ := hx D
  obtain ⟨hR0, hW0, hF0, hF1⟩ := hprob D
  have hθR : 3 / 10 ≤ liftLine σ εR := liftLine_ge hσ.le
  have hk : ReadingBudget.writesNeeded (aR D + 1 / 2) (liftLine σ εR + 1 / 2) (x D) ≤ ((8 * P D : ℕ) : ℝ) := by
    push_cast; exact hP D
  -- the right home reaches the certified line below its asymptote
  have hm := (ReadingBudget.writesNeeded_iff (by linarith) (by linarith [hhead D]) hx0 hx1 (8 * P D)).2 hk
  unfold ReadingBudget.meanMatch at hm
  have hown : liftLine σ εR ≤ mR D := by
    have := hmR D
    unfold learned at this
    linarith
  have hpR : pR D ≤ εR := (htR D (by linarith)).trans (liftTail_le hσ hεR0 hεR1 hown)
  have hpW : pW D ≤ εW :=
    (htW D fun w => by linarith [hmW D w]).trans ((wrong_tail_le (mW D) (hmW D) (by norm_num)).trans hW)
  have hpF : pF D ≤ εrace := (htF D).trans hrace
  have hA := acc_ge hq.le (hacc D) (hwin D) (horder D) hR0 hW0 hF0 hF1 hpR hpW hpF
  have h1 : Astar / q ≤ 1 - εR - εW - εrace := by linarith
  rw [div_le_iff₀ hq] at h1
  linarith

/-- **THE CERTIFIED BUDGET EXISTS AND SCALES AS `D^β`.** The least schedule `P(D) = ⌈writesNeeded (3/2) (θ_R + 1/2)
x(D)/8⌉` meets the certificate's training hypothesis at every depth, and if the rate obeys `x(D) ≥ x₀ (D/D₀)^(−β)`
(`x(D) < 1`) it is at most `L/(8 x₀) (D/D₀)^β + 1` with `L = log(3/(2(1 − θ_R)))`. -/
theorem certified_budget {σ εR x0 β D0 : ℝ} {x : ℕ → ℝ} (hσ : 0 ≤ σ) (hhead : liftLine σ εR < 1)
    (hx0 : 0 < x0) (hD0 : 0 < D0) (hx : ∀ D : ℕ, D0 ≤ D → x0 * ((D : ℝ) / D0) ^ (-β) ≤ x D)
    (hx1 : ∀ D : ℕ, D0 ≤ D → x D < 1) :
    (∀ D : ℕ, ReadingBudget.writesNeeded (3 / 2) (liftLine σ εR + 1 / 2) (x D) ≤
        8 * (leastBudget (ReadingBudget.writesNeeded (3 / 2) (liftLine σ εR + 1 / 2) (x D)) : ℝ)) ∧
      ∀ D : ℕ, D0 ≤ D → (leastBudget (ReadingBudget.writesNeeded (3 / 2) (liftLine σ εR + 1 / 2) (x D)) : ℝ) ≤
        Real.log (3 / (2 * (1 - liftLine σ εR))) / (8 * x0) * ((D : ℝ) / D0) ^ β + 1 := by
  have hθR : 3 / 10 ≤ liftLine σ εR := liftLine_ge hσ
  refine ⟨fun D => (leastBudget_spec _).1, fun D hD => ?_⟩
  have h := budget_scaling (t := 3 / 2) (θ := liftLine σ εR + 1 / 2) (by linarith) (by linarith) hx0 hD0 hx hx1 D hD
  have e : (3 / 2 : ℝ) / (3 / 2 - (liftLine σ εR + 1 / 2)) = 3 / (2 * (1 - liftLine σ εR)) := by
    rw [div_eq_div_iff (by linarith) (by linarith)]; ring
  rwa [e] at h

/-! ## Part B′ — as built: the certificate's numbers -/

/-- `log 10 < 2.33` (`log 10 = 3 log 2 + log(5/4)`, `log 2 < 0.6931471808`, `log(5/4) ≤ 1/4`). -/
theorem log_ten_lt : Real.log 10 < 233 / 100 := by
  have hl2 := Real.log_two_lt_d9
  have h125 : Real.log (5 / 4 : ℝ) ≤ 5 / 4 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
  have h10 : Real.log 10 = 3 * Real.log 2 + Real.log (5 / 4) := by
    rw [show (10 : ℝ) = 2 ^ 3 * (5 / 4) by norm_num, Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
    push_cast; ring
  rw [h10]; linarith

/-- **AS BUILT, THE LIFT LINE.** At `σ = 1/5` (the measured match spread at 96 per combination) and `ε_R = 1/10`:
`θ_R = 3/10 + (1/5) √(2 log 10) < 3/4` (it is about 0.729), inside the lift's headroom. -/
theorem liftLine_as_built : liftLine (1 / 5) (1 / 10) < 3 / 4 := by
  unfold liftLine
  rw [show (1 : ℝ) / (1 / 10) = 10 by norm_num]
  have h := log_ten_lt
  have hs : Real.sqrt (2 * Real.log 10) < 9 / 4 := by
    rw [Real.sqrt_lt' (by norm_num)]; nlinarith
  linarith

/-- `e^5 > 148.4` (from `e > 2.7182818283`). -/
theorem exp_five_gt : (1484 / 10 : ℝ) < Real.exp 5 := by
  have he := Real.exp_one_gt_d9
  have h5 : Real.exp 5 = Real.exp 1 ^ 5 := by rw [← Real.exp_nat_mul]; norm_num
  rw [h5]
  have h1 : (2.7182818283 : ℝ) ^ 5 < Real.exp 1 ^ 5 := pow_lt_pow_left₀ he (by norm_num) (by norm_num)
  have h2 : (1484 / 10 : ℝ) < 2.7182818283 ^ 5 := by norm_num
  linarith

/-- **AS BUILT, THE WRONG HOMES' MARGIN.** At `σ = 1/5` and `n_W = 8` wrong homes at most at `−1/2`:
`8 exp(−(13/20)²/(2/25)) = 8 e^(−169/32) ≤ 0.042`. -/
theorem wrongMargin_as_built : ((8 : ℕ) : ℝ) * neutralTail (1 / 5) (-1 / 2) ≤ 21 / 500 := by
  unfold neutralTail
  rw [show -(3 / 20 - (-1 / 2 : ℝ)) ^ 2 / (2 * (1 / 5 : ℝ) ^ 2) = -(5 + 9 / 32) by norm_num, Real.exp_neg,
    Real.exp_add]
  have h5 := exp_five_gt
  have hq := Real.quadratic_le_exp_of_nonneg (show (0 : ℝ) ≤ 9 / 32 by norm_num)
  have hbig : (4000 / 21 : ℝ) ≤ Real.exp 5 * Real.exp (9 / 32) := by
    have h1 : (1484 / 10 : ℝ) * (1 + 9 / 32 + (9 / 32) ^ 2 / 2) ≤ Real.exp 5 * Real.exp (9 / 32) :=
      mul_le_mul h5.le hq (by norm_num) (Real.exp_pos 5).le
    have h2 : (4000 / 21 : ℝ) ≤ (1484 / 10) * (1 + 9 / 32 + (9 / 32) ^ 2 / 2) := by norm_num
    linarith
  have hinv : (Real.exp 5 * Real.exp (9 / 32))⁻¹ ≤ (4000 / 21 : ℝ)⁻¹ := inv_anti₀ (by norm_num) hbig
  norm_num at hinv ⊢
  linarith

/-- **AS BUILT, THE RACE.** With the plateau gap `δ_min = 31.5 · 0.71 · 0.55 = 12.30075` (`as_built_gaps`), the race
rate `μ = 9` and the thermal spread `√(1/5)` (RaceNoise's receipts): `8 Φ(−fairRatio δ_min 9 √(1/5)) ≤ 10⁻³` (the ratio
is at least 12, and `Φ(−12) ≤ φ(12)/12 < 1.25·10⁻⁵` by RaceNoise's Mills bound): a plateau step decides the race. -/
theorem race_as_built :
    ((8 : ℕ) : ℝ) * RaceNoise.Phi (-RaceNoise.fairRatio 12.30075 9 (Real.sqrt (1 / 5))) ≤ 1 / 1000 := by
  have hs5 : 0 < Real.sqrt (1 / 5) := Real.sqrt_pos.2 (by norm_num)
  have hsq : Real.sqrt (1 / 5) ≤ Real.sqrt (2 / 9) := Real.sqrt_le_sqrt (by norm_num)
  have hs9 : 0 ≤ Real.sqrt (2 / 9) := Real.sqrt_nonneg _
  have hρ : 12 ≤ RaceNoise.fairRatio 12.30075 9 (Real.sqrt (1 / 5)) := by
    unfold RaceNoise.fairRatio
    rw [le_div_iff₀ hs5]
    nlinarith
  have hΦ := RaceNoise.Phi_mono (neg_le_neg hρ)
  have ht := RaceNoise.Phi_neg_le_tail (show (0 : ℝ) < 12 by norm_num)
  have hexp : Real.exp (-(12 : ℝ) ^ 2 / 2) ≤ 1 / 2665 := by
    rw [show -(12 : ℝ) ^ 2 / 2 = -72 by norm_num, Real.exp_neg]
    have hq := Real.quadratic_le_exp_of_nonneg (show (0 : ℝ) ≤ 72 by norm_num)
    have hge : (2665 : ℝ) ≤ Real.exp 72 := by norm_num at hq; linarith
    have := inv_anti₀ (by norm_num : (0 : ℝ) < 2665) hge
    rw [one_div]; exact this
  have hpdf := RaceNoise.pdf_le_of hexp
  have h12 : RaceNoise.Phi (-12) ≤ 1 / 2665 / (25065 / 10000) / 12 :=
    ht.trans (div_le_div_of_nonneg_right hpdf (by norm_num))
  have hnum : (8 : ℝ) * (1 / 2665 / (25065 / 10000) / 12) ≤ 1 / 1000 := by norm_num
  push_cast
  linarith

/-- **AS BUILT, THE CERTIFICATE: ACCURACY AT LEAST 0.77 AT EVERY DEPTH.** At the as-built constants (the design's
64-register receipts: `σ = 1/5`, `ε_R = 1/10`, `n_W = 8` wrong homes, `q = 9/10`, the plateau gap `12.30075` at race
rate 9 and thermal spread `√(1/5)`; at 128 registers `n_W` is larger, SCOPE), with `ε_W = 0.042`
(`wrongMargin_as_built`) and `ε_race = 10⁻³` (`race_as_built`), `depth_certificate` certifies `A* = 0.77` at every
depth, for any band schedule meeting `reach_of_ceil`'s line and any training budget whose `8P(D)` writes reach
`θ_R < 3/4` (`liftLine_as_built`) at the rate `x(D) = ε(D) η s²(D)/7`; the least such budget scales as `D^β`
(`certified_budget`). The per-depth links (H2, H3, the union bound, the plateau race, L4) are hypotheses; H2 is the
two-mode form, with asymptote `+1` (SCOPE: at the measured asymptote, `depth_certificate_asymptote`). -/
theorem as_built_certificate {η Ab θb : ℝ} (s2 ε rf : ℕ → ℝ) (P B : ℕ → ℕ)
    (acc pWin pOrder pR pW pF mR : ℕ → ℝ) (mW : ℕ → Fin 8 → ℝ) (hθb : 0 < θb) (hAb : 6 * θb ≤ Ab)
    (hB : ∀ D : ℕ, 1 + ⌈Real.logb 3 (((D : ℝ) - 1) / (5 / 4))⌉₊ ≤ B D)
    (hx : ∀ D, 0 < ε D * η * s2 D / 7 ∧ ε D * η * s2 D / 7 < 1)
    (hfast : ∀ D, 0 ≤ rf D ∧ rf D ≤ 1 - ε D * η * s2 D / 7)
    (hP : ∀ D, ReadingBudget.writesNeeded (3 / 2) (liftLine (1 / 5) (1 / 10) + 1 / 2) (ε D * η * s2 D / 7) ≤
      8 * P D)
    (hmR : ∀ D, ownMean (rf D) (ε D * η * s2 D / 7) (8 * P D) ≤ mR D)
    (hmW : ∀ D w, mW D w ≤ othMean (rf D) (ε D * η * s2 D / 7) (8 * P D))
    (htR : ∀ D, 3 / 10 ≤ mR D → pR D ≤ liftTail (1 / 5) (mR D))
    (htW : ∀ D, (∀ w, mW D w ≤ 3 / 20) → pW D ≤ ∑ w, neutralTail (1 / 5) (mW D w))
    (htF : ∀ D, pF D ≤ ((8 : ℕ) : ℝ) * RaceNoise.Phi (-RaceNoise.fairRatio 12.30075 9 (Real.sqrt (1 / 5))))
    (hprob : ∀ D, 0 ≤ pR D ∧ 0 ≤ pW D ∧ 0 ≤ pF D ∧ pF D ≤ 1)
    (horder : ∀ D, 1 - pR D - pW D ≤ pOrder D) (hwin : ∀ D, pOrder D * (1 - pF D) ≤ pWin D)
    (hacc : ∀ D, 9 / 10 * pWin D ≤ acc D) :
    ∀ D : ℕ, θb < AdaptationHorizon.dev Ab (Real.exp (-(1 / (2 * 3 ^ (B D - 1))))) ((1 / (2 * 3 ^ (B D - 1))) / 3)
        (D - 1) ∧ 77 / 100 ≤ acc D :=
  depth_certificate (Astar := 77 / 100) (εW := 21 / 500) (εrace := 1 / 1000) s2 ε rf P B acc pWin pOrder pR pW pF
    mR mW (by norm_num) (by norm_num) (by norm_num) (by norm_num) hθb hAb hB (liftLine_as_built.trans (by norm_num))
    hx hfast hP wrongMargin_as_built race_as_built (by norm_num) hmR hmW htR htW htF hprob horder hwin hacc

/-! ## Bounded theorem-graph surface -/

def node_barGain_plateaus : NodeMeta :=
  { decl := ``barGain_plateaus, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BAR GAIN'S PLATEAUS: the as-built context gain is monotone in the row's match, 7/5 at and above the lift edge 0.30, 17/20 on the neutral band |m| <= 0.15 and 3/5 at and below the floor edge -0.30",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["receipt: organism.py gain_rule \"bar\" (3112-3127) with gain_bar = gain_ramp = 0.15, gain_neutral 0.85, gain_up = context_gain = 0.4"] }

def node_twoMode_mean : NodeMeta :=
  { decl := ``twoMode_mean, rung := 0, kind := .proven, root := .mathematics,
    title := "THE TWO-MODE LAW: on readings with a shared part (power Gamma) and orthonormal context parts (power s0), the mean of a delta row over K equally likely contexts learns the labels' mean at the fast rate eta (Gamma + s0/K) and the contrast between contexts at the slow rate eta s0/K, exactly, for every step eta",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["the least-mean-squares mean recursion over contexts drawn uniformly, the row independent of the reading it is written with (model)",
      "readings made of a shared part and orthonormal equal-power context parts, with no within-context noise (model)"] }

def node_twoMode_classes : NodeMeta :=
  { decl := ``twoMode_classes, rung := 0, kind := .proven, root := .mathematics,
    title := "THE CLASSES AT K = 8: with labels +1 on a home's 2 contexts and -1 on the other 6, the gap between the row's mean match on its own and on another context is exactly ReadingBudget's meanMatch at the slow rate eta s0/8 toward 2, and the other context's match is -1 + (r_f^k + r_s^k)/2",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["the least-mean-squares mean recursion and the two-mode readings (model)",
      "family credit's labels: +1 on the home's contexts, -1 elsewhere (organism.py 2230-2262; FamilyCredit.label_exact)"] }

def node_lift_writes : NodeMeta :=
  { decl := ``lift_writes, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LIFT IN WRITES: for a slow rate 0 < x < 1 and a fast factor r_f >= 0, the right home's two-mode mean match reaches any level theta in (-1/2, 1) once its writes reach ReadingBudget's writesNeeded (3/2) (theta + 1/2) x, log(15/7)/(-log(1 - x)) (about 0.762/x) writes for the lift edge 0.30",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214" }

def node_own_tendsto_one_of : NodeMeta :=
  { decl := ``own_tendsto_one_of, rung := 0, kind := .proven, root := .mathematics,
    title := "THE GAIN FLOOR DELAYS, IT DOES NOT CAP: with eta > 0, Gamma >= 0, s0 > 0 and eta (Gamma + s0/8) < 2, the right home's two-mode mean match tends to +1",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["the least-mean-squares mean recursion and the two-mode readings (model)"] }

def node_betweenShare_eq : NodeMeta :=
  { decl := ``betweenShare_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "For unit readings with a shared part and orthonormal context parts of power s0, the between-context power share is s^2 = ((K - 1)/K) s0, so the delta row's slow rate is eta s0/K = eta s^2/(K - 1)",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["info_phase.py power_split's between-context share, with equal context counts and no within-context part (definition)"] }

def node_nlms_steady_of_ensemble : NodeMeta :=
  { decl := ``nlms_steady_of_ensemble, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DELTA RULE'S RESTING EXCESS ERROR IS ROWAVERAGING'S FIXED-STEP NOISE: from the exact one-write energy relation, a stationary weighted ensemble whose a-priori error is uncorrelated with the residual has excess error eta J/(2 - eta), RowAveraging.varFixed",
    paper := "DepthLaw.lean; RowAveraging.lean; DESIGN 11.213-11.214",
    imports := ["stationarity of the weighted error energy under one write, and an a-priori error uncorrelated with the residual (hypotheses)"] }

def node_drive_gap_of_plateaus : NodeMeta :=
  { decl := ``drive_gap_of_plateaus, rung := 0, kind := .proven, root := .mathematics,
    title := "A PLATEAU STEP IS A DRIVE GAP: with key matches k_r >= k_lo >= 0 and 0 <= k_w <= k_hi, a right home at the lift against a wrong home at most neutral leads the race's drive by at least D0 (7/5 k_lo - 17/20 k_hi), and one at least neutral against a wrong home on the floor by at least D0 (17/20 k_lo - 3/5 k_hi)",
    paper := "DepthLaw.lean; ContextGain.lean; DESIGN 11.213-11.214",
    imports := ["the race's drive D0 k g(m) with the as-built bar gain (model)"] }

def node_bands_for_depth : NodeMeta :=
  { decl := ``bands_for_depth, rung := 0, kind := .proven, root := .mathematics,
    title := "ONE BAND PER FACTOR 3 OF DEPTH: with band rates 1/(2 3^b) and each band's slow average at a third of its rate, the slowest of B bands reads a strike of at least six floors D presentations back whenever D - 1 < (5/4) 3^(B-1): 6 bands to 304, 7 to 912, 8 to 2734",
    paper := "DepthLaw.lean; AdaptationHorizon.lean; DESIGN 11.213-11.214",
    imports := ["AdaptationHorizon's model of one strike read against a slow average, with the band rates 1/(2 3^b) and adapt_clock 1/3 (model)"] }

def node_budget_scaling : NodeMeta :=
  { decl := ``budget_scaling, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BUDGET SCALES AS A POWER OF THE DEPTH: if the per-write rate falls no faster than x0 (D/D0)^(-beta), the least training budget whose writes bring the right home's mean match to a fixed level is at most L/(8 x0) (D/D0)^beta + 1",
    paper := "DepthLaw.lean; ReadingBudget.lean; DESIGN 11.213-11.214",
    imports := ["the rate's power law x(D) >= x0 (D/D0)^(-beta), beta = 2(a + a_eps) (hypothesis; measured by DESIGN 11.214's ladder)"] }

def node_depth_law : NodeMeta :=
  { decl := ``depth_law, rung := 0, kind := .proven, root := .mathematics,
    title := "THE COMPOSED DEPTH LAW: with the class means of the two-mode law after the 8P available writes, accuracy is at least q (1 - the right home's lift tail - n_W wrong homes' neutral tails - n_W thermal race flips at the plateau gap)",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["H2: the organism's class means follow the two-mode law at the efficiency-scaled rate x = eps eta s^2/(K - 1) (hypothesis; measured)",
      "H3: sub-Gaussian match noise and RaceNoise's linearized thermal race as per-link tail bounds (hypotheses)",
      "the union bound, the plateau race's containment and the answer link L4 as inequalities on given probabilities (hypotheses)"] }

def node_depth_certificate : NodeMeta :=
  { decl := ``depth_certificate, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DEPTH CERTIFICATE: with one slow band per factor 3 of depth, a training budget whose writes bring the right home's two-mode mean match to the noise-certified line 0.30 + sigma sqrt(2 log(1/eps_R)), margins eps_R + eps_W + eps_race <= 1 - A*/q and the per-depth links as hypotheses, at every depth D the slowest band reads a strike of at least six floors D back and the accuracy is at least A*",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["H2: the organism's class means follow the two-mode law at x(D) = eps(D) eta s^2(D)/7 (hypothesis; measured)",
      "H3: sub-Gaussian match noise and the linearized thermal race as per-link tail bounds (hypotheses)",
      "the union bound, the plateau race's containment and the answer link L4 as inequalities on given probabilities (hypotheses)"] }

def node_depth_certificate_asymptote : NodeMeta :=
  { decl := ``depth_certificate_asymptote, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DEPTH CERTIFICATE AT THE MEASURED ASYMPTOTE: if the right home's mean rises from -1/2 toward its own asymptote a_R above the certified line, the wrong homes' means stay at most -1/2, and the writes reach writesNeeded (a_R + 1/2) (theta_R + 1/2) x(D), then with the margins and the per-depth links as hypotheses the accuracy is at least A* at every depth",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["H2 (measured form): the right home's mean at least -1/2 + (a_R + 1/2) u at the learned fraction u, every wrong home's at most -1/2 (hypotheses; the ladder's u is measured against the readings' own asymptote)",
      "H3: sub-Gaussian match noise and the linearized thermal race as per-link tail bounds (hypotheses)",
      "the union bound, the plateau race's containment and the answer link L4 as inequalities on given probabilities (hypotheses)"] }

def node_as_built_certificate : NodeMeta :=
  { decl := ``as_built_certificate, rung := 0, kind := .proven, root := .unrooted,
    title := "As built (match spread 0.20, eps_R = 0.10, 8 wrong homes, q = 0.9, the plateau gap 12.3 at race rate 9 and thermal variance 1/5) the depth certificate gives accuracy at least 0.77 at every depth, for a training budget whose writes reach the certified line, below 3/4, under the per-depth links",
    paper := "DepthLaw.lean; DESIGN 11.213-11.214",
    imports := ["receipt: sigma = 0.20, the measured match spread at 96 per combination; q = 0.9; n_W = 8 (studies/d1213_law/DESIGN_LAW.md 1.8; 64 registers, the ladder runs at 128)",
      "receipt: D0 = 31.5, key match 0.71, race rate 9, thermal variance 1/5 (RaceNoise, SiblingFold)",
      "H2, H3 and the composition's links as in depth_certificate (hypotheses)"] }

end Foundation.Rung0.DepthLaw
