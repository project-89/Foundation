/-
Rung 0 (substrate) — PAS INSTRUMENT INSTANTIATION, single-band branch.

SOURCE CUSTODY. This file formalizes the real-valued algebra of the exact canonical MINE
implementation `compute_I_phase` at:

  repository root commit: 8815f291814c23ed45103d26e5bf891e0461b5bc
  canonical ref/commit:   refs/heads/main @ a6cdaa1f1bcdd1a4594b67ca41963e502e216a7c
  canonical tree:         b053198410cb3dbfbd9b5aa1e549811dede225f6
  path: 06_intelligence/coherence_lattice/coherence_lattice/metrics/canon_metrics.py
  blob: 5a5297e4f3c4ae2fbb17df6a27a6ce17e8a03e3b
  bytes / SHA-256: 19577 / d8866e4620ebb6bf6f553c6988695e0cb1bd735aa20647e16ccd5ce3bf51ce88

The consumed source branches and constants are not rounded away:

* `soft_activation(a,tau) = a^2 / (a^2 + tau^2 + 1e-12)`;
* the optional active mask restricts both the phasor numerator and weight denominator;
* the single-band branch returns
  `abs(sum_i w_i * exp(I*theta_i)) / (sum_i w_i + 1e-12)`;
* the multi-band branch computes that quantity per row, then takes the UNWEIGHTED row mean.

Only the single-band branch is connected to one Kuramoto energy below. The theorem chooses and
states the rank-one coupling `K_ij = w_i*w_j`; it includes every ordered pair and the diagonal,
exactly as `kuramotoEnergy` does. The imported code does not construct this coupling. Therefore this
node is an instrument-to-primitive algebraic bridge, not evidence that a deployed coupling has this
form, not a float64 bit-level theorem, and not a capital-ascent or Living Mind capability result.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0

open Foundation.Meta

noncomputable section

/-- Exact real counterpart of the source literal `1e-12`. -/
def pasInstrumentEpsilon : ℝ := 1 / (10 : ℝ) ^ 12

/-- Exact-real counterpart of `soft_activation`; its regularizer is explicit. -/
def pasSoftActivation (eps tau amplitude : ℝ) : ℝ :=
  amplitude ^ 2 / (amplitude ^ 2 + tau ^ 2 + eps)

/-- The optional source mask, represented without reindexing: excluded sites have zero weight and
the source's `active_mask is None` branch is represented by `Finset.univ`. -/
def pasActiveWeight {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ)
    (active : Finset (Fin n)) (i : Fin n) : ℝ :=
  if i ∈ active then pasSoftActivation eps tau (amplitude i) else 0

/-- The source's single-band weighted complex phasor numerator. -/
def pasWeightedPhasor {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ)
    (active : Finset (Fin n)) (phase : EuclideanSpace ℝ (Fin n)) : ℂ :=
  ∑ i : Fin n, (pasActiveWeight eps tau amplitude active i : ℂ) *
    Complex.exp ((phase i : ℂ) * Complex.I)

/-- The source's single-band PAS branch, including the denominator regularizer. -/
def pasSingleBand {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ)
    (active : Finset (Fin n)) (phase : EuclideanSpace ℝ (Fin n)) : ℝ :=
  ‖pasWeightedPhasor eps tau amplitude active phase‖ /
    ((∑ i : Fin n, pasActiveWeight eps tau amplitude active i) + eps)

/-- The unweighted mean used by the source's multi-band branch. This deliberately does not collapse
the row-wise normalizations into one global denominator or one global Kuramoto energy. -/
def pasMultiBand {bands n : ℕ} [NeZero bands] (eps tau : ℝ)
    (amplitude : Fin bands → Fin n → ℝ) (active : Finset (Fin n))
    (phase : Fin bands → EuclideanSpace ℝ (Fin n)) : ℝ :=
  (∑ band : Fin bands, pasSingleBand eps tau (amplitude band) active (phase band)) /
    (bands : ℝ)

/-- The theorem-chosen rank-one ordered-pair coupling. The amplitude dependence is load-bearing. -/
def pasRankOneCoupling {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ)
    (active : Finset (Fin n)) (i j : Fin n) : ℝ :=
  pasActiveWeight eps tau amplitude active i * pasActiveWeight eps tau amplitude active j

/-- The phasor modulus squared is the complete ordered-pair cosine sum, including diagonal pairs.
This is the load-bearing algebra behind the PAS-to-Kuramoto bridge. -/
theorem pasWeightedPhasor_norm_sq {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ)
    (active : Finset (Fin n)) (phase : EuclideanSpace ℝ (Fin n)) :
    ‖pasWeightedPhasor eps tau amplitude active phase‖ ^ 2 =
      ∑ i : Fin n, ∑ j : Fin n,
        pasRankOneCoupling eps tau amplitude active i j * Real.cos (phase i - phase j) := by
  rw [Complex.sq_norm, Complex.normSq_apply]
  have hre : (pasWeightedPhasor eps tau amplitude active phase).re =
      ∑ i : Fin n, pasActiveWeight eps tau amplitude active i * Real.cos (phase i) := by
    simp [pasWeightedPhasor, Complex.exp_mul_I, Complex.cos_ofReal_re]
  have him : (pasWeightedPhasor eps tau amplitude active phase).im =
      ∑ i : Fin n, pasActiveWeight eps tau amplitude active i * Real.sin (phase i) := by
    simp [pasWeightedPhasor, Complex.exp_mul_I, Complex.sin_ofReal_re]
  rw [hre, him]
  simp only [Finset.sum_mul, Finset.mul_sum]
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j hj
  rw [Real.cos_sub]
  simp only [pasRankOneCoupling]
  ring

/-- **PAS instrument-to-Kuramoto primitive instantiation (single-band branch).** With the exact
amplitude weights and mask from the imported formula, the squared PAS is normalized negative
Kuramoto energy for the explicitly stated rank-one coupling. The denominator remains
`sum(weights)+eps`; ordered pairs and diagonal terms remain present. -/
theorem pasSingleBand_sq_eq_neg_kuramotoEnergy {n : ℕ} (eps tau : ℝ)
    (amplitude : Fin n → ℝ) (active : Finset (Fin n))
    (phase : EuclideanSpace ℝ (Fin n)) :
    pasSingleBand eps tau amplitude active phase ^ 2 =
      -kuramotoEnergy (pasRankOneCoupling eps tau amplitude active) phase /
        ((∑ i : Fin n, pasActiveWeight eps tau amplitude active i) + eps) ^ 2 := by
  rw [pasSingleBand, div_pow, pasWeightedPhasor_norm_sq]
  simp only [kuramotoEnergy, pasRankOneCoupling]
  ring

/-- The exact deployed real-valued formula: both regularizers are instantiated to the source literal
`1e-12` through `pasInstrumentEpsilon`, rather than left as an inferred or adjustable epsilon. -/
theorem deployedPasSingleBand_sq_eq_neg_kuramotoEnergy {n : ℕ} (tau : ℝ)
    (amplitude : Fin n → ℝ) (active : Finset (Fin n))
    (phase : EuclideanSpace ℝ (Fin n)) :
    pasSingleBand pasInstrumentEpsilon tau amplitude active phase ^ 2 =
      -kuramotoEnergy
          (pasRankOneCoupling pasInstrumentEpsilon tau amplitude active) phase /
        ((∑ i : Fin n,
            pasActiveWeight pasInstrumentEpsilon tau amplitude active i) +
          pasInstrumentEpsilon) ^ 2 :=
  pasSingleBand_sq_eq_neg_kuramotoEnergy
    pasInstrumentEpsilon tau amplitude active phase

def node_pasSingleBand_sq_eq_neg_kuramotoEnergy : NodeMeta :=
  { decl := ``deployedPasSingleBand_sq_eq_neg_kuramotoEnergy, rung := 0, kind := .proven, root := .rooted,
    title := "PAS single-band instrument bridge: exact amplitude/mask weights give PAS squared = normalized negative Kuramoto energy for the stated rank-one ordered-pair coupling (epsilon and diagonal retained; no empirical or capability credit)",
    paper := "WAYFARING canon_metrics.py compute_I_phase @ a6cdaa1, blob 5a5297e4; LMFORMAL-0001" }

/-- The exact row score computed before the source takes its unweighted band mean. -/
def pasPerBandScore {bands n : ℕ} (eps tau : ℝ)
    (amplitude : Fin bands → Fin n → ℝ) (active : Finset (Fin n))
    (phase : Fin bands → EuclideanSpace ℝ (Fin n)) (band : Fin bands) : ℝ :=
  pasSingleBand eps tau (amplitude band) active (phase band)

/-- The vector of normalized negative rank-one Kuramoto energies, one entry per band.
It intentionally retains each band's own amplitude-derived denominator. -/
def pasPerBandNormalizedEnergy {bands n : ℕ} (eps tau : ℝ)
    (amplitude : Fin bands → Fin n → ℝ) (active : Finset (Fin n))
    (phase : Fin bands → EuclideanSpace ℝ (Fin n)) (band : Fin bands) : ℝ :=
  -kuramotoEnergy (pasRankOneCoupling eps tau (amplitude band) active) (phase band) /
    ((∑ i : Fin n, pasActiveWeight eps tau (amplitude band) active i) + eps) ^ 2

/-- The tempting but non-source-faithful shortcut: pool all band energies and all band denominators
before normalizing. The source does not compute this quantity. -/
def pasGlobalDenominatorCollapseSq {bands n : ℕ} (eps tau : ℝ)
    (amplitude : Fin bands → Fin n → ℝ) (active : Finset (Fin n))
    (phase : Fin bands → EuclideanSpace ℝ (Fin n)) : ℝ :=
  -(∑ band : Fin bands,
      kuramotoEnergy (pasRankOneCoupling eps tau (amplitude band) active) (phase band)) /
    (∑ band : Fin bands,
      ((∑ i : Fin n, pasActiveWeight eps tau (amplitude band) active i) + eps)) ^ 2

/-- Every coordinate of the per-band energy vector is exactly the square of that band's score. -/
theorem pasPerBandScore_sq_eq_normalizedEnergy {bands n : ℕ} (eps tau : ℝ)
    (amplitude : Fin bands → Fin n → ℝ) (active : Finset (Fin n))
    (phase : Fin bands → EuclideanSpace ℝ (Fin n)) (band : Fin bands) :
    pasPerBandScore eps tau amplitude active phase band ^ 2 =
      pasPerBandNormalizedEnergy eps tau amplitude active phase band := by
  simpa [pasPerBandScore, pasPerBandNormalizedEnergy] using
    pasSingleBand_sq_eq_neg_kuramotoEnergy
      eps tau (amplitude band) active (phase band)

/-- Exact mean-square bridge: the mean of the squared row scores is the unweighted mean of the
per-band normalized energy vector. No cross-band pooling occurs. -/
theorem pasPerBand_mean_sq_eq_mean_normalizedEnergy {bands n : ℕ} [NeZero bands]
    (eps tau : ℝ) (amplitude : Fin bands → Fin n → ℝ) (active : Finset (Fin n))
    (phase : Fin bands → EuclideanSpace ℝ (Fin n)) :
    (∑ band : Fin bands, pasPerBandScore eps tau amplitude active phase band ^ 2) /
        (bands : ℝ) =
      (∑ band : Fin bands,
        pasPerBandNormalizedEnergy eps tau amplitude active phase band) / (bands : ℝ) := by
  congr 1
  apply Finset.sum_congr rfl
  intro band _
  exact pasPerBandScore_sq_eq_normalizedEnergy eps tau amplitude active phase band

/-- RMS/mean consequence: the source's unweighted multi-band score is bounded in square by the
unweighted mean of its per-band normalized energies. This is an inequality, not an RMS
redefinition of the source statistic. -/
theorem pasMultiBand_sq_le_mean_normalizedEnergy {bands n : ℕ} [NeZero bands]
    (eps tau : ℝ) (amplitude : Fin bands → Fin n → ℝ) (active : Finset (Fin n))
    (phase : Fin bands → EuclideanSpace ℝ (Fin n)) :
    pasMultiBand eps tau amplitude active phase ^ 2 ≤
      (∑ band : Fin bands,
        pasPerBandNormalizedEnergy eps tau amplitude active phase band) / (bands : ℝ) := by
  rw [← pasPerBand_mean_sq_eq_mean_normalizedEnergy eps tau amplitude active phase]
  have hbNat : 0 < bands := Nat.pos_of_ne_zero (NeZero.ne bands)
  have hb : 0 < (bands : ℝ) := Nat.cast_pos.mpr hbNat
  have hsum :
      (∑ band : Fin bands, pasPerBandScore eps tau amplitude active phase band) ^ 2 ≤
        (bands : ℝ) *
          ∑ band : Fin bands, pasPerBandScore eps tau amplitude active phase band ^ 2 := by
    simpa using (sq_sum_le_card_mul_sum_sq
      (s := (Finset.univ : Finset (Fin bands)))
      (f := fun band => pasPerBandScore eps tau amplitude active phase band))
  simp only [pasMultiBand, pasPerBandScore]
  simp only [pasPerBandScore] at hsum
  rw [div_pow, div_le_div_iff₀ (sq_pos_of_pos hb) hb]
  nlinarith [mul_le_mul_of_nonneg_right hsum hb.le]

/-- Two-band witness: with one active unit-amplitude row and one zero-amplitude row, the source
mean is `1/6`, its square is `1/36`, and the pooled-denominator shortcut is `1/25`. -/
theorem pasTwoBand_globalDenominator_collapse_counterexample :
    let amplitude : Fin 2 → Fin 1 → ℝ := fun band _ => if band = 0 then 1 else 0
    let phase : Fin 2 → EuclideanSpace ℝ (Fin 1) := fun _ => 0
    pasMultiBand (bands := 2) (n := 1) 1 0 amplitude Finset.univ phase ^ 2 = 1 / 36 ∧
    pasGlobalDenominatorCollapseSq (bands := 2) (n := 1) 1 0 amplitude Finset.univ phase =
      1 / 25 ∧
    pasMultiBand (bands := 2) (n := 1) 1 0 amplitude Finset.univ phase ^ 2 ≠
      pasGlobalDenominatorCollapseSq (bands := 2) (n := 1) 1 0 amplitude Finset.univ phase := by
  dsimp
  norm_num [pasMultiBand, pasSingleBand, pasWeightedPhasor, pasActiveWeight,
    pasSoftActivation, pasGlobalDenominatorCollapseSq, pasRankOneCoupling,
    kuramotoEnergy, Complex.exp_zero]

/-- The same pooled-denominator substitution also fails at the exact deployed epsilon `1e-12`;
the preceding rational witness is therefore not an artifact of choosing epsilon `1`. -/
theorem deployedPasTwoBand_globalDenominator_collapse_counterexample :
    let amplitude : Fin 2 → Fin 1 → ℝ := fun band _ => if band = 0 then 1 else 0
    let phase : Fin 2 → EuclideanSpace ℝ (Fin 1) := fun _ => 0
    pasMultiBand (bands := 2) (n := 1) pasInstrumentEpsilon 0 amplitude Finset.univ phase ^ 2 ≠
      pasGlobalDenominatorCollapseSq (bands := 2) (n := 1)
        pasInstrumentEpsilon 0 amplitude Finset.univ phase := by
  dsimp
  norm_num [pasInstrumentEpsilon, pasMultiBand, pasSingleBand, pasWeightedPhasor,
    pasActiveWeight, pasSoftActivation, pasGlobalDenominatorCollapseSq,
    pasRankOneCoupling, kuramotoEnergy, Complex.exp_zero]

def node_pasPerBand_mean_sq_eq_mean_normalizedEnergy : NodeMeta :=
  { decl := ``pasPerBand_mean_sq_eq_mean_normalizedEnergy, rung := 0, kind := .proven, root := .controller,
    title := "PAS multi-band mean-square bridge: the unweighted mean of per-band score squares equals the unweighted mean of their separately normalized rank-one Kuramoto energies (no pooled denominator or cross-band energy)",
    paper := "WAYFARING canon_metrics.py compute_I_phase @ a6cdaa1, blob 5a5297e4; LMFORMAL-0009" }

def node_pasMultiBand_sq_le_mean_normalizedEnergy : NodeMeta :=
  { decl := ``pasMultiBand_sq_le_mean_normalizedEnergy, rung := 0, kind := .proven, root := .controller,
    title := "PAS multi-band Cauchy--Schwarz bridge: the square of the source-faithful unweighted mean is bounded by the mean per-band normalized energy (inequality, not an RMS identity)",
    paper := "WAYFARING canon_metrics.py compute_I_phase @ a6cdaa1, blob 5a5297e4; LMFORMAL-0009" }

def node_deployedPasTwoBand_globalDenominator_collapse_counterexample : NodeMeta :=
  { decl := ``deployedPasTwoBand_globalDenominator_collapse_counterexample,
    rung := 0, kind := .proven, root := .controller,
    title := "PAS two-band exact deployed-epsilon witness: the source's row-wise normalization cannot be replaced by the stated pooled-energy/pooled-denominator shortcut (no universal encoding impossibility claim)",
    paper := "WAYFARING canon_metrics.py compute_I_phase @ a6cdaa1, blob 5a5297e4; LMFORMAL-0009" }

end

end Foundation.Rung0
