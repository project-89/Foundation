/-
Rung 0 (a substrate design, stated over its own representation) — ONLY ENERGY ABOVE THE THERMAL FLOOR SHOULD ACT: A
NORMALIZED READING OF MANY QUIET BELLS DROWNS ITS FEW STRUCK ONES, AND A FLOOR AT σ√(2 ln(N/δ)) RESTORES THEM AT ANY N.

The organism's bank (DESIGN 11.149-11.150) is read at each cue's onset as every bell's envelope relative to its slow
average, normalized over the whole bank, through per-rate weights equal to the bells' loss channels (fast loud, slow
soft). 11.149's trace at DEPTH 16 with the write gate: the context home's own bells hold 3.5% of the reading's power and
the two fastest bands, which hold only thermal noise, 89%. This file states why such a reading cannot scale, and what a
floor buys.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `share_le_of`: THE STRUCK BELLS' SHARE. With the struck bells' power at most `P` and the quiet bells' at least `Q > 0`,
  the struck bells hold at most `P/(P + Q)` of the reading's power.
* `share_bound_tendsto_zero`: with the quiet bells' power growing with their number (`n q²`), that bound goes to 0: in a
  normalized reading, MORE QUIET BELLS DROWN THE SAME STRIKES (a million-bell bank read this way hears nothing).
* `floor_quiet_silent`, `floor_share_one`: a floor `θ ≥ 0` that every quiet bell stays under, with one struck bell
  above it, leaves the struck bells ALL of the floored reading's power, whatever the number of quiet bells.
* `false_pass_le`: a union bound: if each quiet bell passes the floor with probability at most `p`, some quiet bell
  passes with probability at most `N p`, `N` the number of quiet bells (any dependence between them).
* `universal_floor`, `false_pass_le_delta`: with a Gaussian-type tail `p = exp(−θ²/(2σ²))` per quiet bell, the floor
  `θ = σ √(2 ln(N/δ))` makes any false pass at most `δ`: the floor needs to grow only as `√(ln N)` (2.9 σ for the 64
  bells of a band at δ = 1, 4.3 σ for 384 bells at δ = 0.1, 5.8 σ for a million at δ = 0.01).
* `mul_exp_neg_le`, `strike_read_le`: THE LOSS-WEIGHTED READING HEARS A STRIKE `D` BACK AT MOST `A/(e D)`: a bell of rate
  `γ` read through a weight `w ≤ γ` hears a strike of amplitude `A` made `D` presentations ago at `w A e^{−γD} ≤ A/(eD)`,
  in every band (the 1/t law of TraceInformation, seen from the reader).
* `strike_share_le`: so with `k` struck bells and the quiet bells' power at least `P₀ > 0` (the fast bands' thermal
  noise, which does not depend on `D`), the strikes' share is at most `k A²/(e² D² P₀)`: IT FALLS AS 1/D².

SCOPE (what is NOT shown): which bells are struck (the write gate, GatedWriteReading); that the organism's quiet bells
have Gaussian-type tails (assumed in `false_pass_le_delta`: each bell's amplitude deviation under Langevin noise);
learning (RowAveraging: a fixed-step row cannot learn a small share); the share here is of the reading's power, the
rows' input; whether a floored reading makes the rows learn (DESIGN 11.150 tests it).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ThermalReading

open Foundation.Meta
open Finset Filter Topology

/-! ## The share of a reading -/

/-- The power of a reading `a` on a set `s` of bells. -/
def power {ι : Type*} (s : Finset ι) (a : ι → ℝ) : ℝ := ∑ i ∈ s, a i ^ 2

theorem power_nonneg {ι : Type*} (s : Finset ι) (a : ι → ℝ) : 0 ≤ power s a :=
  Finset.sum_nonneg (fun i _ => sq_nonneg (a i))

/-- The struck bells' share of the reading's power: struck bells `s`, quiet bells `q`. -/
noncomputable def share {ι : Type*} (s q : Finset ι) (a : ι → ℝ) : ℝ := power s a / (power s a + power q a)

/-- **THE STRUCK BELLS' SHARE.** With the struck bells' power at most `P` and the quiet bells' at least `Q > 0`, the
struck bells hold at most `P/(P + Q)` of the reading's power. -/
theorem share_le_of {ι : Type*} {s q : Finset ι} {a : ι → ℝ} {P Q : ℝ} (hP : power s a ≤ P) (hQ0 : 0 < Q)
    (hQ : Q ≤ power q a) : share s q a ≤ P / (P + Q) := by
  unfold share
  have hs := power_nonneg s a
  have hP0 : 0 ≤ P := hs.trans hP
  have hd1 : 0 < power s a + power q a := by linarith
  have hd2 : 0 < P + Q := by linarith
  rw [div_le_div_iff₀ hd1 hd2]
  have h1 : power s a * Q ≤ P * Q := mul_le_mul_of_nonneg_right hP hQ0.le
  have h2 : P * Q ≤ P * power q a := mul_le_mul_of_nonneg_left hQ hP0
  nlinarith

/-- **MORE QUIET BELLS DROWN THE SAME STRIKES.** With the struck bells' power fixed at `P` and `n` quiet bells of
power `q2 > 0` each on average, the bound `P/(P + n q2)` on the strikes' share goes to 0 as `n` grows. -/
theorem share_bound_tendsto_zero {P q2 : ℝ} (hP : 0 ≤ P) (hq : 0 < q2) :
    Tendsto (fun n : ℕ => P / (P + n * q2)) atTop (𝓝 0) := by
  have hlim : Tendsto (fun n : ℕ => (P / q2) / (n : ℝ)) atTop (𝓝 0) :=
    tendsto_const_div_atTop_nhds_zero_nat (P / q2)
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hlim
  · exact Eventually.of_forall (fun n => div_nonneg hP (by positivity))
  · filter_upwards [eventually_ge_atTop 1] with n hn
    have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
    have hnq : 0 < (n : ℝ) * q2 := by positivity
    have hd : 0 < P + n * q2 := by linarith
    rw [div_div, div_le_div_iff₀ hd (by positivity)]
    nlinarith

/-! ## A floor -/

/-- The floored reading: a bell is read only above the floor `θ`, at its value; else 0. -/
noncomputable def floorRead {ι : Type*} (θ : ℝ) (a : ι → ℝ) : ι → ℝ := fun i => if θ < a i then a i else 0

/-- A floor that every quiet bell stays under silences them all. -/
theorem floor_quiet_silent {ι : Type*} {q : Finset ι} {a : ι → ℝ} {θ : ℝ} (hq : ∀ i ∈ q, a i ≤ θ) :
    power q (floorRead θ a) = 0 := by
  unfold power floorRead
  apply Finset.sum_eq_zero
  intro i hi
  rw [if_neg (not_lt.2 (hq i hi))]
  ring

/-- **THE FLOORED READING IS ALL SIGNAL.** With a floor `θ ≥ 0` that every quiet bell stays under and one struck bell
above it, the struck bells hold all of the floored reading's power, whatever the number of quiet bells. -/
theorem floor_share_one {ι : Type*} {s q : Finset ι} {a : ι → ℝ} {θ : ℝ} (hθ : 0 ≤ θ) (hq : ∀ i ∈ q, a i ≤ θ)
    (hs : ∃ i ∈ s, θ < a i) : share s q (floorRead θ a) = 1 := by
  unfold share
  rw [floor_quiet_silent hq, add_zero]
  obtain ⟨i, hi, hia⟩ := hs
  have hpos : 0 < power s (floorRead θ a) := by
    have hterm : 0 < floorRead θ a i ^ 2 := by
      unfold floorRead
      rw [if_pos hia]
      have : 0 < a i := lt_of_le_of_lt hθ hia
      positivity
    have hle : floorRead θ a i ^ 2 ≤ power s (floorRead θ a) :=
      Finset.single_le_sum (f := fun j => floorRead θ a j ^ 2) (fun j _ => sq_nonneg _) hi
    linarith
  exact div_self hpos.ne'

/-! ## The universal floor -/

/-- **A UNION BOUND.** If each quiet bell passes the floor with probability at most `p`, some quiet bell passes with
probability at most `N p` (`N` the number of quiet bells), whatever the dependence between them. -/
theorem false_pass_le {Ω : Type*} [MeasurableSpace Ω] (μ : MeasureTheory.Measure Ω) {ι : Type*} (q : Finset ι)
    (X : ι → Ω → ℝ) {θ p : ℝ} (htail : ∀ i ∈ q, μ {ω | θ < X i ω} ≤ ENNReal.ofReal p) :
    μ {ω | ∃ i ∈ q, θ < X i ω} ≤ ENNReal.ofReal (q.card * p) := by
  have hset : {ω | ∃ i ∈ q, θ < X i ω} = ⋃ i ∈ q, {ω | θ < X i ω} := by
    ext ω
    simp
  rw [hset]
  calc μ (⋃ i ∈ q, {ω | θ < X i ω}) ≤ ∑ i ∈ q, μ {ω | θ < X i ω} := MeasureTheory.measure_biUnion_finset_le q _
    _ ≤ ∑ _i ∈ q, ENNReal.ofReal p := Finset.sum_le_sum htail
    _ = ENNReal.ofReal (q.card * p) := by
        rw [Finset.sum_const, nsmul_eq_mul, ENNReal.ofReal_mul (Nat.cast_nonneg _), ENNReal.ofReal_natCast]

/-- The universal floor's arithmetic: `N exp(−θ²/(2σ²)) = δ` at `θ = σ √(2 ln(N/δ))` (for `0 < δ ≤ N`). -/
theorem universal_floor {N δ σ : ℝ} (hN : 0 < N) (hδ : 0 < δ) (hNδ : δ ≤ N) (hσ : 0 < σ) :
    N * Real.exp (-((σ * Real.sqrt (2 * Real.log (N / δ))) ^ 2 / (2 * σ ^ 2))) = δ := by
  have hr : 1 ≤ N / δ := by rw [le_div_iff₀ hδ]; linarith
  have hL : 0 ≤ Real.log (N / δ) := Real.log_nonneg hr
  have hsq : (σ * Real.sqrt (2 * Real.log (N / δ))) ^ 2 = σ ^ 2 * (2 * Real.log (N / δ)) := by
    rw [mul_pow, Real.sq_sqrt (by linarith)]
  have hσ2 : (0 : ℝ) < 2 * σ ^ 2 := by positivity
  have hexp : -((σ * Real.sqrt (2 * Real.log (N / δ))) ^ 2 / (2 * σ ^ 2)) = -Real.log (N / δ) := by
    rw [hsq]
    field_simp
  rw [hexp, Real.exp_neg, Real.exp_log (by positivity)]
  field_simp

/-- **THE UNIVERSAL FLOOR.** With `N ≥ 1` quiet bells, each passing a floor `θ` with probability at most
`exp(−θ²/(2σ²))` (a Gaussian-type tail), the floor `θ = σ √(2 ln(N/δ))` lets some quiet bell pass with probability at
most `δ`. -/
theorem false_pass_le_delta {Ω : Type*} [MeasurableSpace Ω] (μ : MeasureTheory.Measure Ω) {ι : Type*} (q : Finset ι)
    (X : ι → Ω → ℝ) {δ σ : ℝ} (hq : 0 < q.card) (hδ : 0 < δ) (hδN : δ ≤ q.card) (hσ : 0 < σ)
    (htail : ∀ i ∈ q, μ {ω | σ * Real.sqrt (2 * Real.log (q.card / δ)) < X i ω}
      ≤ ENNReal.ofReal (Real.exp (-((σ * Real.sqrt (2 * Real.log (q.card / δ))) ^ 2 / (2 * σ ^ 2))))) :
    μ {ω | ∃ i ∈ q, σ * Real.sqrt (2 * Real.log (q.card / δ)) < X i ω} ≤ ENNReal.ofReal δ := by
  have h := false_pass_le μ q X htail
  rwa [universal_floor (by exact_mod_cast hq) hδ hδN hσ] at h

/-! ## The loss-weighted reading -/

theorem mul_exp_neg_le (x : ℝ) : x * Real.exp (-x) ≤ Real.exp (-1) := by
  have h := Real.add_one_le_exp (x - 1)
  have hx : x ≤ Real.exp (x - 1) := by linarith
  calc x * Real.exp (-x) ≤ Real.exp (x - 1) * Real.exp (-x) :=
        mul_le_mul_of_nonneg_right hx (Real.exp_pos _).le
    _ = Real.exp (-1) := by rw [← Real.exp_add]; ring_nf

/-- **THE LOSS-WEIGHTED READING HEARS A STRIKE `D` BACK AT MOST `A/(e D)`.** A bell of rate `γ > 0` read through a
weight `w ≤ γ` (the loss channel, fast loud and slow soft) hears a strike of amplitude `A ≥ 0` made `D > 0`
presentations ago at `w A e^{−γD} ≤ A/(e D)`, whatever the band. -/
theorem strike_read_le {w γ A D : ℝ} (hγ : 0 < γ) (hw : w ≤ γ) (hA : 0 ≤ A) (hD : 0 < D) :
    w * A * Real.exp (-(γ * D)) ≤ A / (Real.exp 1 * D) := by
  have he : 0 < Real.exp (-(γ * D)) := Real.exp_pos _
  have h1 : w * A * Real.exp (-(γ * D)) ≤ γ * A * Real.exp (-(γ * D)) := by
    have := mul_le_mul_of_nonneg_right hw (mul_nonneg hA he.le)
    nlinarith
  have h2 : γ * D * Real.exp (-(γ * D)) ≤ Real.exp (-1) := mul_exp_neg_le (γ * D)
  have h3 : γ * A * Real.exp (-(γ * D)) = A / D * (γ * D * Real.exp (-(γ * D))) := by
    field_simp
  have h4 : A / D * (γ * D * Real.exp (-(γ * D))) ≤ A / D * Real.exp (-1) :=
    mul_le_mul_of_nonneg_left h2 (div_nonneg hA hD.le)
  have h5 : A / D * Real.exp (-1) = A / (Real.exp 1 * D) := by
    rw [Real.exp_neg]
    field_simp
  linarith

/-- **SO THE STRIKES' SHARE FALLS AS 1/D².** With `k` struck bells, each heard at most `A/(e D)`, and the quiet bells'
power at least `P₀ > 0` (the fast bands' thermal noise, independent of `D`), the strikes hold at most
`k A²/(e² D² P₀)` of the reading's power. -/
theorem strike_share_le {ι : Type*} {s q : Finset ι} {a : ι → ℝ} {A D P₀ : ℝ} (hD : 0 < D)
    (hP₀ : 0 < P₀) (hs : ∀ i ∈ s, |a i| ≤ A / (Real.exp 1 * D)) (hq : P₀ ≤ power q a) :
    share s q a ≤ s.card * A ^ 2 / (Real.exp 1 ^ 2 * D ^ 2 * P₀) := by
  have he : 0 < Real.exp 1 * D := by positivity
  have hP : power s a ≤ s.card * (A / (Real.exp 1 * D)) ^ 2 := by
    unfold power
    calc ∑ i ∈ s, a i ^ 2 ≤ ∑ _i ∈ s, (A / (Real.exp 1 * D)) ^ 2 := by
          apply Finset.sum_le_sum
          intro i hi
          have h := hs i hi
          have : a i ^ 2 = |a i| ^ 2 := (sq_abs (a i)).symm
          rw [this]
          exact pow_le_pow_left₀ (abs_nonneg _) h 2
      _ = s.card * (A / (Real.exp 1 * D)) ^ 2 := by rw [Finset.sum_const, nsmul_eq_mul]
  have hb := share_le_of hP hP₀ hq
  have hPP : 0 ≤ (s.card : ℝ) * (A / (Real.exp 1 * D)) ^ 2 := by positivity
  have hle : (s.card : ℝ) * (A / (Real.exp 1 * D)) ^ 2 / ((s.card : ℝ) * (A / (Real.exp 1 * D)) ^ 2 + P₀)
      ≤ (s.card : ℝ) * (A / (Real.exp 1 * D)) ^ 2 / P₀ :=
    div_le_div_of_nonneg_left hPP hP₀ (by linarith)
  have heq : (s.card : ℝ) * (A / (Real.exp 1 * D)) ^ 2 / P₀ = s.card * A ^ 2 / (Real.exp 1 ^ 2 * D ^ 2 * P₀) := by
    field_simp
  linarith

/-! ## Bounded theorem-graph surface -/

def node_share_bound_tendsto_zero : NodeMeta :=
  { decl := ``share_bound_tendsto_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "In a normalized reading, more quiet bells drown the same strikes: the strikes' share bound P/(P + n q^2) goes to 0 as the number n of quiet bells grows",
    paper := "ThermalReading.lean; DESIGN 11.149-11.150" }

def node_floor_share_one : NodeMeta :=
  { decl := ``floor_share_one, rung := 0, kind := .proven, root := .mathematics,
    title := "A floor that every quiet bell stays under, with one struck bell above it, leaves the struck bells all of the floored reading's power, whatever the number of quiet bells",
    paper := "ThermalReading.lean; DESIGN 11.150" }

def node_false_pass_le_delta : NodeMeta :=
  { decl := ``false_pass_le_delta, rung := 0, kind := .proven, root := .mathematics,
    title := "The universal floor: with Gaussian-type tails, a floor at sigma sqrt(2 ln(N/delta)) lets some of N quiet bells pass with probability at most delta: the floor grows only as sqrt(ln N)",
    paper := "ThermalReading.lean; DESIGN 11.150" }

def node_strike_share_le : NodeMeta :=
  { decl := ``strike_share_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Read through the bells' loss channels, a strike D presentations back is heard at most A/(e D) in every band, so against a fixed thermal floor P0 its share is at most k A^2/(e^2 D^2 P0): it falls as 1/D^2",
    paper := "ThermalReading.lean; DESIGN 11.149-11.150" }


end Foundation.Rung0.ThermalReading
