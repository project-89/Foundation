/-
SH-01: one bounded local two-cell association learner.

Branch-local, unreviewed formal candidate. No NodeMeta or capability promotion.
The finite-sample headline is derived for the explicit integer sampler and
random product below. Compilation is not independent review or acceptance.
No supplied-success field, continuous-flow or hybrid-runtime claim.
-/
import Mathlib
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0.BoundedLocalAssociationLearning

open Finset
noncomputable section

abbrev Cell := Fin 2
abbrev State := Cell → ℤ
abbrev Observations := Fin 16384 → Bool

def signZ (b : Bool) : ℤ := if b then 1 else -1
def sign (b : Bool) : ℝ := if b then 1 else -1
def phase (b : Bool) : ℝ := if b then 0 else Real.pi
def decode (k : ℤ) : ℝ := (k : ℝ) / 131072
def Initial (k : State) : Prop := ∀ i, |k i| ≤ 32768
def Physical (k : State) : Prop := ∀ i, |k i| ≤ 65536

@[simp] theorem signZ_cast (b : Bool) : (signZ b : ℝ) = sign b := by
  cases b <;> norm_num [signZ, sign]
@[simp] theorem abs_signZ (b : Bool) : |signZ b| = 1 := by
  cases b <;> norm_num [signZ]
@[simp] theorem abs_sign (b : Bool) : |sign b| = 1 := by
  cases b <;> norm_num [sign]
@[simp] theorem sign_sq (b : Bool) : sign b ^ 2 = 1 := by
  cases b <;> norm_num [sign]
@[simp] theorem sign_not (b : Bool) : sign (!b) = - sign b := by
  cases b <;> norm_num [sign]

theorem cos_phase_sub (b c : Bool) :
    Real.cos (phase b - phase c) = sign b * sign c := by
  cases b <;> cases c <;> simp [phase, sign, Real.cos_neg]

def oscillator (b : Bool) : Oscillator := ⟨(phase b : Real.Angle), 1⟩

def localCoupling (d : ℝ) (p q : Fin 3) : ℝ :=
  if (p = 0 ∧ q = 2) ∨ (p = 2 ∧ q = 0) then (1/2 + d)/4
  else if (p = 1 ∧ q = 2) ∨ (p = 2 ∧ q = 1) then (1/2 - d)/4
  else 0

theorem localCoupling_symmetric (d : ℝ) (p q : Fin 3) :
    localCoupling d p q = localCoupling d q p := by
  fin_cases p <;> fin_cases q <;> simp [localCoupling]

theorem localCoupling_nonneg (d : ℝ) (hd : |d| ≤ 1/2) (p q : Fin 3) :
    0 ≤ localCoupling d p q := by
  have h := abs_le.mp hd
  unfold localCoupling
  split_ifs <;> linarith

theorem localCoupling_mass (d : ℝ) :
    ∑ p : Fin 3, ∑ q : Fin 3, localCoupling d p q = 1/2 := by
  simp [Fin.sum_univ_succ, localCoupling]
  ring

def cellPhase (c s : Bool) (p : Fin 3) : ℝ :=
  if p = 0 then phase c else if p = 1 then phase (!c) else phase s

def localPhases (c s : Bool) : EuclideanSpace ℝ (Fin 3) :=
  WithLp.toLp 2 (cellPhase c s)

theorem local_energy (d : ℝ) (c s : Bool) :
    kuramotoEnergy (localCoupling d) (localPhases c s) = -d * sign c * sign s := by
  simp [kuramotoEnergy, localPhases, cellPhase, localCoupling, Fin.sum_univ_succ,
    cos_phase_sub]
  ring

theorem decode_bound (k : ℤ) (hk : |k| ≤ 65536) : |decode k| ≤ 1/2 := by
  have h : |(k : ℝ)| ≤ 65536 := by exact_mod_cast hk
  calc |decode k| = |(k : ℝ)| / 131072 := by simp [decode, abs_div]
    _ ≤ 65536/131072 := div_le_div_of_nonneg_right h (by norm_num)
    _ = 1/2 := by norm_num

theorem decode_initial_bound (k : ℤ) (hk : |k| ≤ 32768) : |decode k| ≤ 1/4 := by
  have h : |(k : ℝ)| ≤ 32768 := by exact_mod_cast hk
  calc |decode k| = |(k : ℝ)| / 131072 := by simp [decode, abs_div]
    _ ≤ 32768/131072 := div_le_div_of_nonneg_right h (by norm_num)
    _ = 1/4 := by norm_num

def primitiveCoupling (k : State) (hk : Physical k) : Coupling (Cell × Fin 3) :=
  fun v w => if v.1 = w.1 then
    ⟨localCoupling (decode (k v.1)) v.2 w.2,
      localCoupling_nonneg _ (decode_bound _ (hk v.1)) _ _⟩ else 0

theorem primitiveCoupling_reciprocal (k : State) (hk : Physical k)
    (v w : Cell × Fin 3) : primitiveCoupling k hk v w = primitiveCoupling k hk w v := by
  apply Subtype.ext
  rcases v with ⟨i, p⟩
  rcases w with ⟨j, q⟩
  by_cases h : i = j
  · subst j
    simpa only [primitiveCoupling, ↓reduceIte] using localCoupling_symmetric (decode (k i)) p q
  · simp [primitiveCoupling, h, Ne.symm h]

theorem primitiveCoupling_cross_cell (k : State) (hk : Physical k)
    (v w : Cell × Fin 3) (h : v.1 ≠ w.1) : primitiveCoupling k hk v w = 0 := by
  simp [primitiveCoupling, h]

def total (o : Observations) : ℤ := ∑ j, signZ (o j)

theorem sign_sum_bound {n : ℕ} (o : Fin n → Bool) : |∑ j, signZ (o j)| ≤ (n : ℤ) := by
  have hl : ∑ j : Fin n, (-1 : ℤ) ≤ ∑ j : Fin n, signZ (o j) := by
    apply Finset.sum_le_sum
    intro j _
    have := (abs_le.mp (le_of_eq (abs_signZ (o j)))).1
    exact this
  have hu : ∑ j : Fin n, signZ (o j) ≤ ∑ j : Fin n, (1 : ℤ) := by
    apply Finset.sum_le_sum
    intro j _
    exact (abs_le.mp (le_of_eq (abs_signZ (o j)))).2
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    mul_neg_one, mul_one] at hl hu
  exact abs_le.mpr ⟨hl, hu⟩

theorem total_bound (o : Observations) : |total o| ≤ 16384 := sign_sum_bound o

def contrast (m p : Observations) : ℝ := (total m : ℝ)/16384 - (total p : ℝ)/16384
def write (k : State) (i : Cell) (m p : Observations) : State :=
  Function.update k i (k i - (total m - total p))

@[simp] theorem write_selected (k : State) (i : Cell) (m p : Observations) :
    write k i m p i = k i - (total m - total p) := by simp [write]

theorem write_other (k : State) (i j : Cell) (m p : Observations) (h : j ≠ i) :
    write k i m p j = k j := by simp [write, h]

theorem update_physical (k : State) (hk : Initial k) (i : Cell) (m p : Observations) :
    Physical (write k i m p) := by
  intro j
  have h0 := abs_le.mp (hk j)
  have hm := abs_le.mp (total_bound m)
  have hp := abs_le.mp (total_bound p)
  by_cases h : j = i
  · subst j
    rw [write_selected]
    apply abs_le.mpr
    omega
  · rw [write_other _ _ _ _ _ h]
    exact (hk j).trans (by norm_num)

theorem write_step (k : State) (i : Cell) (m p : Observations) :
    decode (write k i m p i) = decode (k i) - (1/8)*contrast m p := by
  simp only [write_selected, decode, contrast, Int.cast_sub]
  ring

theorem write_tick_displacement (k : State) (i : Cell) (m p : Observations) :
    |write k i m p i - k i| ≤ 32768 := by
  have hm := abs_le.mp (total_bound m)
  have hp := abs_le.mp (total_bound p)
  rw [write_selected]
  apply abs_le.mpr
  omega

theorem write_decoded_displacement (k : State) (i : Cell) (m p : Observations) :
    |decode (write k i m p i) - decode (k i)| ≤ 1/4 := by
  have h := decode_initial_bound _ (write_tick_displacement k i m p)
  simpa [decode, Int.cast_sub, sub_div] using h

theorem zero_write (k : State) (i : Cell) (o : Observations) : write k i o o = k := by
  ext j
  by_cases h : j = i
  · subst j; simp
  · exact write_other _ _ _ _ _ h

theorem local_write_ext (k l : State) (i : Cell) (m p : Observations) (h : k i = l i) :
    write k i m p i = write l i m p i := by simp [h]

theorem excessive_step_counterexample :
    let d : ℝ := (32768 - 2*((-16384)-16384) : ℤ) / 131072
    d = 3/4 ∧ localCoupling d 1 2 < 0 := by
  norm_num [localCoupling, Fin.ext_iff]

theorem fixed_resource_counts :
    2 * 16384 * 6 = (196608 : ℕ) ∧
    2 * 16384 * 6 * 17 = (3342336 : ℕ) := by norm_num

/- The ideal thermal derivative and finite-nudge direction are derived here;
   no task-improvement hypothesis is used in either theorem. -/

theorem hasDerivAt_tanh (x : ℝ) :
    HasDerivAt Real.tanh (1 - Real.tanh x ^ 2) x := by
  have h := (Real.hasDerivAt_sinh x).div (Real.hasDerivAt_cosh x)
    (ne_of_gt (Real.cosh_pos x))
  convert h using 1
  · ext y; exact Real.tanh_eq_sinh_div_cosh y
  · rw [Real.tanh_eq_sinh_div_cosh]
    field_simp

theorem tanh_derivative_norm_le (x : ℝ) : |1 - Real.tanh x ^ 2| ≤ 1 := by
  have h := Real.tanh_sq_lt_one x
  rw [abs_of_nonneg (by linarith)]
  nlinarith [sq_nonneg (Real.tanh x)]

theorem abs_tanh_le_abs (x : ℝ) : |Real.tanh x| ≤ |x| := by
  have h := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le
    (s := Set.univ) (x := (0 : ℝ)) (y := x)
    (fun z _ => (hasDerivAt_tanh z).hasDerivWithinAt)
    (fun z _ => by simpa only [Real.norm_eq_abs] using tanh_derivative_norm_le z)
    convex_univ (Set.mem_univ _) (Set.mem_univ _)
  simpa using h

theorem tanh_derivative_lower (x : ℝ) (hx : |x| ≤ 1/2) :
    1/2 ≤ 1 - Real.tanh x ^ 2 := by
  have h := abs_le.mp ((abs_tanh_le_abs x).trans hx)
  have hp : 0 ≤ (1/2 - Real.tanh x) * (Real.tanh x + 1/2) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith

theorem tanh_increase (a b : ℝ) (ha : -(1/2 : ℝ) ≤ a) (hb : b ≤ 1/2)
    (hab : a ≤ b) : (b-a)/2 ≤ Real.tanh b - Real.tanh a := by
  have hd : Differentiable ℝ Real.tanh := fun x => (hasDerivAt_tanh x).differentiableAt
  have h := (convex_Icc (-(1/2 : ℝ)) (1/2)).mul_sub_le_image_sub_of_le_deriv
    hd.continuous.continuousOn hd.differentiableOn
    (C := (1/2 : ℝ)) (fun x hx => by
      rw [(hasDerivAt_tanh x).deriv]
      have hx' : x ∈ Set.Icc (-(1/2 : ℝ)) (1/2) := interior_subset hx
      exact tanh_derivative_lower x (abs_le.mpr hx'))
    a ⟨ha, by linarith⟩ b ⟨by linarith, hb⟩ hab
  linarith

def idealContrast (d : ℝ) (tau : Bool) : ℝ :=
  Real.tanh (d-sign tau/4) - Real.tanh (d+sign tau/4)

theorem finite_nudge_alignment (d : ℝ) (hd : |d| ≤ 1/4) (tau : Bool) :
    1/4 ≤ -sign tau * idealContrast d tau := by
  have hd' := abs_le.mp hd
  have h := tanh_increase (d-1/4) (d+1/4) (by linarith) (by linarith) (by linarith)
  cases tau <;> norm_num [idealContrast, sign, sub_eq_add_neg] at * <;> linarith

theorem estimated_direction (d g : ℝ) (hd : |d| ≤ 1/4) (tau : Bool)
    (herr : |g - idealContrast d tau| ≤ 3/16 + 1/8192) :
    1/32 ≤ -sign tau * g := by
  have h := finite_nudge_alignment d hd tau
  have he := abs_le.mp herr
  cases tau <;> norm_num [sign] at * <;> linarith

def equilibriumRisk (d : ℝ) (tau : Bool) : ℝ := (1-sign tau*Real.tanh d)/2

theorem ideal_risk_improves (d d' : ℝ) (hd : |d| ≤ 1/2) (hd' : |d'| ≤ 1/2)
    (tau : Bool) (hstep : 1/256 ≤ sign tau * (d'-d)) :
    equilibriumRisk d' tau ≤ equilibriumRisk d tau - 1/1024 := by
  have hb := abs_le.mp hd
  have hb' := abs_le.mp hd'
  cases tau
  · norm_num [sign] at hstep
    have h := tanh_increase d' d hb'.1 hb.2 (by linarith)
    norm_num [equilibriumRisk, sign]
    linarith
  · norm_num [sign] at hstep
    have h := tanh_increase d d' hb.1 hb'.2 (by linarith)
    norm_num [equilibriumRisk, sign]
    linarith

theorem empirical_update_improves_equilibrium (k : State) (hk : Initial k)
    (i : Cell) (m p : Observations) (tau : Bool)
    (herr : |contrast m p - idealContrast (decode (k i)) tau| ≤ 3/16 + 1/8192) :
    equilibriumRisk (decode (write k i m p i)) tau ≤ equilibriumRisk (decode (k i)) tau - 1/1024 := by
  have hd := decode_initial_bound _ (hk i)
  have hdir := estimated_direction _ _ hd tau herr
  apply ideal_risk_improves _ _ (hd.trans (by norm_num))
    (decode_bound _ (update_physical k hk i m p i)) tau
  rw [write_step]
  nlinarith

/- The actual integer approximation to the Gibbs resampling probability. -/

def polynomialNum (a : ℤ) : ℤ :=
  ∑ j ∈ Finset.range 13, ((Nat.factorial 12 / Nat.factorial j : ℕ) : ℤ) *
    a^j * 65536^(12-j)
def polynomialDen : ℤ := (Nat.factorial 12 : ℤ) * 65536^12
def expPolynomial (z : ℝ) : ℝ := ∑ j ∈ Finset.range 13, z^j / (Nat.factorial j : ℝ)
def cutoff (a : ℤ) : ℤ := 65536 * polynomialNum a / (polynomialDen + polynomialNum a)
def samplerProbability (a : ℤ) : ℝ := (cutoff a : ℝ) / 65536
def gibbsProbability (z : ℝ) : ℝ := Real.exp z / (1 + Real.exp z)

theorem polynomialDen_pos : 0 < polynomialDen := by norm_num [polynomialDen, Nat.factorial]

theorem polynomial_identity (a : ℤ) :
    (polynomialNum a : ℝ) / (polynomialDen : ℝ) = expPolynomial ((a : ℝ)/65536) := by
  norm_num [polynomialNum, polynomialDen, expPolynomial, Finset.sum_range_succ, Nat.factorial]
  ring

theorem polynomial_error (z : ℝ) (hz : |z| ≤ 1) :
    |expPolynomial z - Real.exp z| ≤ 3 / (Nat.factorial 13 : ℝ) := by
  have h := Real.exp_bound (n := 13) hz (by norm_num)
  have hp : |z|^13 ≤ 1 := pow_le_one₀ (abs_nonneg z) hz
  change |Real.exp z - expPolynomial z| ≤ _ at h
  rw [abs_sub_comm]
  apply h.trans
  have hm := mul_le_mul_of_nonneg_right hp
    (by norm_num : (0 : ℝ) ≤ (14 / ((Nat.factorial 13 : ℝ) * 13)))
  norm_num [Nat.factorial] at hm ⊢
  linarith

theorem exp_interval (z : ℝ) (hz : |z| ≤ 1) : 1/3 < Real.exp z ∧ Real.exp z < 3 := by
  have h := abs_le.mp hz
  have hm : Real.exp 1 * Real.exp (-1) = 1 := by rw [← Real.exp_add]; norm_num
  have ht := mul_lt_mul_of_pos_right Real.exp_one_lt_three (Real.exp_pos (-1))
  rw [hm] at ht
  have hlo := Real.exp_le_exp.mpr h.1
  have hhi := Real.exp_le_exp.mpr h.2
  constructor <;> linarith [Real.exp_one_lt_three]

theorem polynomial_interval (z : ℝ) (hz : |z| ≤ 1) :
    1/4 < expPolynomial z ∧ expPolynomial z < 4 := by
  have he := exp_interval z hz
  have hp := abs_le.mp (polynomial_error z hz)
  norm_num [Nat.factorial] at hp
  constructor <;> linarith

theorem polynomialNum_pos (a : ℤ) (ha : |a| ≤ 65536) : 0 < polynomialNum a := by
  have ha' : |(a : ℝ)| ≤ 65536 := by exact_mod_cast ha
  have hz : |(a : ℝ)/65536| ≤ 1 := by rw [abs_div]; norm_num; linarith
  have hp := (polynomial_interval _ hz).1
  rw [← polynomial_identity] at hp
  have hd : (0 : ℝ) < (polynomialDen : ℝ) := by exact_mod_cast polynomialDen_pos
  have hpos : (0 : ℝ) < (polynomialNum a : ℝ) :=
    (div_pos_iff_of_pos_right hd).mp (by linarith : 0 < (polynomialNum a : ℝ)/(polynomialDen : ℝ))
  exact_mod_cast hpos

theorem ratio_lipschitz (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    |x/(1+x) - y/(1+y)| ≤ |x-y| := by
  have hdx : 0 < 1+x := by linarith
  have hdy : 0 < 1+y := by linarith
  have hid : x/(1+x) - y/(1+y) = (x-y)/((1+x)*(1+y)) := by field_simp; ring
  rw [hid, abs_div, abs_of_pos (mul_pos hdx hdy)]
  apply (div_le_iff₀ (mul_pos hdx hdy)).mpr
  have hd : 1 ≤ (1+x)*(1+y) := by nlinarith [mul_nonneg hx hy]
  nlinarith [mul_le_mul_of_nonneg_left hd (abs_nonneg (x-y))]

theorem integer_division_bounds (a b : ℤ) (hb : 0 < b) :
    ((a/b : ℤ) : ℝ) ≤ (a : ℝ)/(b : ℝ) ∧
    (a : ℝ)/(b : ℝ) < ((a/b : ℤ) : ℝ)+1 := by
  have hb' : (0 : ℝ) < (b : ℝ) := by exact_mod_cast hb
  constructor
  · apply (le_div_iff₀ hb').mpr
    exact_mod_cast Int.ediv_mul_le a (ne_of_gt hb)
  · apply (div_lt_iff₀ hb').mpr
    exact_mod_cast Int.lt_ediv_add_one_mul_self a hb

theorem ratio_polynomial_identity (a : ℤ) (ha : |a| ≤ 65536) :
    (polynomialNum a : ℝ) / ((polynomialDen : ℝ) + (polynomialNum a : ℝ)) =
    expPolynomial ((a : ℝ)/65536) / (1 + expPolynomial ((a : ℝ)/65536)) := by
  have hd : (0 : ℝ) < (polynomialDen : ℝ) := by exact_mod_cast polynomialDen_pos
  have he : (0 : ℝ) < (polynomialNum a : ℝ) := by exact_mod_cast polynomialNum_pos a ha
  rw [← polynomial_identity]
  field_simp

theorem cutoff_quantization (a : ℤ) (ha : |a| ≤ 65536) :
    |samplerProbability a - (polynomialNum a : ℝ)/((polynomialDen : ℝ)+(polynomialNum a : ℝ))| ≤ 1/65536 := by
  have hden : 0 < polynomialDen + polynomialNum a :=
    add_pos polynomialDen_pos (polynomialNum_pos a ha)
  have h := integer_division_bounds (65536 * polynomialNum a) (polynomialDen + polynomialNum a) hden
  change (cutoff a : ℝ) ≤ _ ∧ _ < (cutoff a : ℝ)+1 at h
  push_cast at h
  have heq : (65536*(polynomialNum a : ℝ))/((polynomialDen : ℝ)+(polynomialNum a : ℝ)) =
      65536*((polynomialNum a : ℝ)/((polynomialDen : ℝ)+(polynomialNum a : ℝ))) := by ring
  rw [heq] at h
  unfold samplerProbability
  apply abs_le.mpr
  constructor <;> linarith

theorem sampler_error (a : ℤ) (ha : |a| ≤ 65536) :
    |samplerProbability a - gibbsProbability ((a : ℝ)/65536)| ≤ 1/32768 := by
  have ha' : |(a : ℝ)| ≤ 65536 := by exact_mod_cast ha
  have hz : |(a : ℝ)/65536| ≤ 1 := by rw [abs_div]; norm_num; linarith
  have hp := polynomial_interval _ hz
  have hq := cutoff_quantization a ha
  rw [ratio_polynomial_identity a ha] at hq
  have hr := ratio_lipschitz (expPolynomial ((a : ℝ)/65536)) (Real.exp ((a : ℝ)/65536))
    (by linarith) (Real.exp_nonneg _)
  have herr := polynomial_error _ hz
  have ht := abs_sub_le (samplerProbability a)
    (expPolynomial ((a : ℝ)/65536)/(1+expPolynomial ((a : ℝ)/65536)))
    (gibbsProbability ((a : ℝ)/65536))
  unfold gibbsProbability at ht ⊢
  norm_num [Nat.factorial] at herr
  linarith

theorem gibbs_interval (z : ℝ) (hz : |z| ≤ 1) :
    1/4 < gibbsProbability z ∧ gibbsProbability z < 3/4 := by
  have he := exp_interval z hz
  have hd : 0 < 1+Real.exp z := by positivity
  unfold gibbsProbability
  constructor
  · apply (lt_div_iff₀ hd).mpr; linarith
  · apply (div_lt_iff₀ hd).mpr; linarith

theorem cutoff_interior (a : ℤ) (ha : |a| ≤ 65536) : 0 < cutoff a ∧ cutoff a < 65536 := by
  have ha' : |(a : ℝ)| ≤ 65536 := by exact_mod_cast ha
  have hz : |(a : ℝ)/65536| ≤ 1 := by rw [abs_div]; norm_num; linarith
  have h := gibbs_interval _ hz
  have he := abs_le.mp (sampler_error a ha)
  unfold samplerProbability at he
  have hlo : (0 : ℝ) < (cutoff a : ℝ) := by linarith
  have hhi : (cutoff a : ℝ) < (65536 : ℝ) := by linarith
  constructor
  · exact_mod_cast hlo
  · exact_mod_cast hhi

def trainingArgument (k : ℤ) (c y plus : Bool) : ℤ :=
  k * signZ c + 32768 * signZ plus * signZ y

theorem trainingArgument_identity (k : ℤ) (c y plus : Bool) :
    (trainingArgument k c y plus : ℝ)/65536 =
      2*decode k*sign c + (sign plus/2)*sign y := by
  simp only [trainingArgument, Int.cast_add, Int.cast_mul, Int.cast_ofNat, signZ_cast, decode]
  ring

theorem trainingArgument_bound (k : ℤ) (hk : |k| ≤ 32768) (c y plus : Bool) :
    |trainingArgument k c y plus| ≤ 65536 := by
  have h := abs_le.mp hk
  cases c <;> cases y <;> cases plus <;> norm_num [trainingArgument, signZ] <;>
    apply abs_le.mpr <;> omega

abbrev Innovation := Bool × Fin 65536
def resample (a : ℤ) (u : Fin 65536) : Bool := decide ((u.val : ℤ) < cutoff a)
def lazyStep (a : ℤ) (s : Bool) (w : Innovation) : Bool := if w.1 then s else resample a w.2
def replay (a : ℤ) (s : Bool) (words : List Innovation) : Bool :=
  words.foldl (lazyStep a) s
def endpoint (a : ℤ) (words : Fin 6 → Innovation) : Bool := replay a true (List.ofFn words)
def alignment (c s : Bool) : Bool := c == s

theorem alignment_sign (c s : Bool) : sign (alignment c s) = sign c * sign s := by
  cases c <;> cases s <;> norm_num [alignment, sign]

def trainingObservations (k : ℤ) (c y plus : Bool)
    (words : Fin 16384 → Fin 6 → Innovation) : Observations :=
  fun j => alignment c (endpoint (trainingArgument k c y plus) (words j))

def train (k : State) (i : Cell) (c y : Bool)
    (words : Bool → Fin 16384 → Fin 6 → Innovation) : State :=
  write k i (trainingObservations (k i) c y false (words false))
    (trainingObservations (k i) c y true (words true))

theorem train_physical_all_paths (k : State) (hk : Initial k) (i : Cell) (c y : Bool)
    (words : Bool → Fin 16384 → Fin 6 → Innovation) : Physical (train k i c y words) :=
  update_physical k hk i _ _

theorem train_other_cell (k : State) (i j : Cell) (h : j ≠ i) (c y : Bool)
    (words : Bool → Fin 16384 → Fin 6 → Innovation) : train k i c y words j = k j :=
  write_other k i j _ _ h

theorem resample_low_word (a : ℤ) (ha : |a| ≤ 65536) : resample a 0 = true := by
  have h := (cutoff_interior a ha).1
  simp [resample, h]

theorem resample_high_word (a : ℤ) (ha : |a| ≤ 65536) :
    resample a ⟨65535, by norm_num⟩ = false := by
  have h := (cutoff_interior a ha).2
  have hn : ¬ (65535 : ℤ) < cutoff a := by omega
  simp [resample, hn]

open MeasureTheory ProbabilityTheory
open scoped ENNReal

theorem uniform_fin_threshold (n : ℕ) [NeZero n] (t : ℕ) (ht : t ≤ n) :
    (PMF.uniformOfFintype (Fin n)).toMeasure {u | u.val < t} = (t : ℝ≥0∞)/(n : ℝ≥0∞) := by
  classical
  let e : {u : Fin n // u.val < t} ≃ Fin t := {
    toFun := fun u => ⟨u.val.val, u.property⟩
    invFun := fun u => ⟨⟨u.val, lt_of_lt_of_le u.isLt ht⟩, u.isLt⟩
    left_inv := by intro u; rfl
    right_inv := by intro u; rfl
  }
  have hc : Fintype.card {u : Fin n // u.val < t} = t :=
    (Fintype.card_congr e).trans (Fintype.card_fin t)
  rw [PMF.toMeasure_uniformOfFintype_apply _ (Set.toFinite _).measurableSet, Fintype.card_fin]
  exact congrArg (fun m : ℕ => (m : ℝ≥0∞)/(n : ℝ≥0∞)) hc

def resampleLaw (a : ℤ) : PMF Bool := (PMF.uniformOfFintype (Fin 65536)).map (resample a)

theorem resampleLaw_true (a : ℤ) (ha : |a| ≤ 65536) :
    (resampleLaw a true).toReal = samplerProbability a := by
  have ht := cutoff_interior a ha
  have htN : (cutoff a).toNat ≤ 65536 := by omega
  have heq : (resample a) ⁻¹' ({true} : Set Bool) = {u : Fin 65536 | u.val < (cutoff a).toNat} := by
    ext u
    simp only [Set.mem_preimage, Set.mem_singleton_iff, resample, decide_eq_true_eq, Set.mem_setOf_eq]
    omega
  have hm := PMF.toMeasure_map_apply (resample a) (PMF.uniformOfFintype (Fin 65536))
    {true} (measurable_of_finite _) (measurableSet_singleton true)
  rw [heq, uniform_fin_threshold 65536 (cutoff a).toNat htN] at hm
  rw [PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton true)] at hm
  have h := congrArg ENNReal.toReal hm
  norm_num only [ENNReal.toReal_div, ENNReal.toReal_natCast] at h
  change ((resampleLaw a) true).toReal = ((cutoff a).toNat : ℝ)/65536 at h
  have hc : ((cutoff a).toNat : ℝ) = (cutoff a : ℝ) := by
    exact_mod_cast Int.toNat_of_nonneg ht.1.le
  rw [hc] at h
  exact h

def lawMean (p : PMF Bool) : ℝ := 2*(p true).toReal-1

theorem pmf_bool_mass (p : PMF Bool) : (p false).toReal + (p true).toReal = 1 := by
  have h : p false + p true = 1 := by
    simpa [tsum_fintype, Fintype.sum_bool, add_comm] using p.tsum_coe
  have ht := congrArg ENNReal.toReal h
  simpa [ENNReal.toReal_add (p.apply_ne_top false) (p.apply_ne_top true)] using ht

theorem lawMean_integral (p : PMF Bool) : (∫ b, sign b ∂p.toMeasure) = lawMean p := by
  rw [PMF.integral_eq_sum]
  simp [sign, lawMean, smul_eq_mul]
  linarith [pmf_bool_mass p]

theorem bind_true_real (p : PMF Bool) (f : Bool → PMF Bool) :
    ((p.bind f) true).toReal =
      (p false).toReal * (f false true).toReal + (p true).toReal * (f true true).toReal := by
  rw [PMF.bind_apply, tsum_fintype, Fintype.sum_bool]
  rw [ENNReal.toReal_add]
  · simp [ENNReal.toReal_mul, add_comm]
  · exact ENNReal.mul_ne_top (p.apply_ne_top _) ((f _).apply_ne_top _)
  · exact ENNReal.mul_ne_top (p.apply_ne_top _) ((f _).apply_ne_top _)

def stepLaw (a : ℤ) (s : Bool) : PMF Bool :=
  (PMF.uniformOfFintype Bool).bind fun hold =>
    (PMF.uniformOfFintype (Fin 65536)).map fun u => lazyStep a s (hold, u)

theorem stepLaw_true (a : ℤ) (ha : |a| ≤ 65536) (s : Bool) :
    (stepLaw a s true).toReal = (if s then 1 else 0)/2 + samplerProbability a/2 := by
  rw [stepLaw, bind_true_real]
  have hm : (PMF.uniformOfFintype (Fin 65536)).map (fun _ => s) = PMF.pure s :=
    PMF.map_const _ s
  simp only [lazyStep, Bool.false_eq_true, ↓reduceIte, hm]
  change ((PMF.uniformOfFintype Bool) false).toReal * ((resampleLaw a) true).toReal +
    ((PMF.uniformOfFintype Bool) true).toReal * ((PMF.pure s) true).toReal = _
  rw [resampleLaw_true a ha]
  cases s <;> norm_num [PMF.uniformOfFintype_apply, PMF.pure_apply, Fintype.card_bool] <;> ring

def trialLaw (a : ℤ) : ℕ → PMF Bool
  | 0 => PMF.pure true
  | n+1 => (trialLaw a n).bind (stepLaw a)

theorem step_lawMean (a : ℤ) (ha : |a| ≤ 65536) (p : PMF Bool) :
    lawMean (p.bind (stepLaw a)) = lawMean p/2 + (2*samplerProbability a-1)/2 := by
  unfold lawMean
  rw [bind_true_real, stepLaw_true a ha false, stepLaw_true a ha true]
  norm_num
  have hp : (p false).toReal = 1 - (p true).toReal := by linarith [pmf_bool_mass p]
  rw [hp]
  ring

theorem trial_lawMean (a : ℤ) (ha : |a| ≤ 65536) (n : ℕ) :
    lawMean (trialLaw a n) = (1/2 : ℝ)^n + (1-(1/2 : ℝ)^n)*(2*samplerProbability a-1) := by
  induction n with
  | zero => norm_num [trialLaw, lawMean, PMF.pure_apply]
  | succ n ih => rw [trialLaw, step_lawMean a ha, ih, pow_succ]; ring

theorem six_step_mean (a : ℤ) (ha : |a| ≤ 65536) :
    (∫ s, sign s ∂(trialLaw a 6).toMeasure) =
      1/64 + (63/64)*(2*samplerProbability a-1) := by
  rw [lawMean_integral, trial_lawMean a ha]
  norm_num

theorem gibbs_mean (z : ℝ) : 2*gibbsProbability z-1 = Real.tanh (z/2) := by
  have he : Real.exp z = Real.exp (z/2) * Real.exp (z/2) := by
    rw [← Real.exp_add]; congr 1; ring
  unfold gibbsProbability
  rw [Real.tanh_eq, Real.exp_neg, he]
  have h : Real.exp (z/2) ≠ 0 := ne_of_gt (Real.exp_pos _)
  field_simp
  ring

theorem tanh_sign (b : Bool) (x : ℝ) : Real.tanh (sign b*x) = sign b*Real.tanh x := by
  cases b <;> simp [sign, Real.tanh_neg]

theorem gibbs_alignment (d : ℝ) (c y plus : Bool) :
    sign c * (2*gibbsProbability (2*d*sign c + (sign plus/2)*sign y)-1) =
      Real.tanh (d + sign plus*sign (alignment c y)/4) := by
  rw [gibbs_mean]
  have he : (2*d*sign c + (sign plus/2)*sign y)/2 =
      sign c * (d + sign plus*sign (alignment c y)/4) := by
    rw [alignment_sign]
    cases c <;> cases y <;> cases plus <;> norm_num [sign] <;> ring
  rw [he, tanh_sign]
  rw [← mul_assoc, ← pow_two, sign_sq, one_mul]

def branchMean (k : ℤ) (c y plus : Bool) : ℝ :=
  ∫ s, sign (alignment c s) ∂(trialLaw (trainingArgument k c y plus) 6).toMeasure

theorem branchMean_formula (k : ℤ) (hk : |k| ≤ 32768) (c y plus : Bool) :
    branchMean k c y plus = sign c *
      (1/64 + (63/64)*(2*samplerProbability (trainingArgument k c y plus)-1)) := by
  simp only [branchMean, alignment_sign, integral_const_mul]
  rw [six_step_mean _ (trainingArgument_bound k hk c y plus)]

theorem settling_error_bound (p q : ℝ) (hq : 0 ≤ q ∧ q ≤ 1)
    (he : |p-q| ≤ 1/32768) :
    |1/64 + (63/64)*(2*p-1) - (2*q-1)| ≤ 1/32 + 1/16384 := by
  have h := abs_le.mp he
  apply abs_le.mpr
  constructor <;> linarith

theorem branchMean_bias (k : ℤ) (hk : |k| ≤ 32768) (c y plus : Bool) :
    |branchMean k c y plus - Real.tanh (decode k + sign plus*sign (alignment c y)/4)| ≤
      1/32 + 1/16384 := by
  let a := trainingArgument k c y plus
  have ha : |a| ≤ 65536 := trainingArgument_bound k hk c y plus
  have hae : |(a : ℝ)| ≤ 65536 := by exact_mod_cast ha
  have hz : |(a : ℝ)/65536| ≤ 1 := by rw [abs_div]; norm_num; linarith
  have hq := gibbs_interval _ hz
  have hbound := settling_error_bound (samplerProbability a) (gibbsProbability ((a : ℝ)/65536))
    ⟨by linarith, by linarith⟩ (sampler_error a ha)
  rw [branchMean_formula k hk, ← gibbs_alignment (decode k) c y plus,
    ← trainingArgument_identity k c y plus]
  change |sign c * _ - sign c * _| ≤ _
  rw [← mul_sub, abs_mul, abs_sign, one_mul]
  exact hbound

theorem empirical_contrast_error (k : ℤ) (hk : |k| ≤ 32768) (c y : Bool)
    (m p : Observations)
    (hm : |(total m : ℝ)/16384 - branchMean k c y false| ≤ 1/16)
    (hp : |(total p : ℝ)/16384 - branchMean k c y true| ≤ 1/16) :
    |contrast m p - idealContrast (decode k) (alignment c y)| ≤ 3/16 + 1/8192 := by
  have bm := abs_le.mp (branchMean_bias k hk c y false)
  have bp := abs_le.mp (branchMean_bias k hk c y true)
  have hm' := abs_le.mp hm
  have hp' := abs_le.mp hp
  unfold contrast idealContrast
  cases hcy : alignment c y <;> norm_num [hcy, sign, sub_eq_add_neg] at bm bp ⊢ <;>
    apply abs_le.mpr <;> constructor <;> linarith

/- Finite independent reset trials: variance and Chebyshev are derived from
   the product law. No concentration or equilibrium sampling premise. -/

def sampleMean {Ω : Type*} {n : ℕ} (X : Ω → ℝ) (w : Fin n → Ω) : ℝ :=
  (1/(n : ℝ)) * ∑ j, X (w j)

theorem sampleMean_bounded {Ω : Type*} {n : ℕ} [NeZero n]
    (X : Ω → ℝ) (hX : ∀ x, |X x| ≤ 1) (w : Fin n → Ω) : |sampleMean X w| ≤ 1 := by
  have hn : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (Nat.pos_of_ne_zero (NeZero.ne n))
  have hl : ∑ j : Fin n, (-1 : ℝ) ≤ ∑ j : Fin n, X (w j) :=
    Finset.sum_le_sum (fun j _ => (abs_le.mp (hX (w j))).1)
  have hu : ∑ j : Fin n, X (w j) ≤ ∑ j : Fin n, (1 : ℝ) :=
    Finset.sum_le_sum (fun j _ => (abs_le.mp (hX (w j))).2)
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    mul_neg_one, mul_one] at hl hu
  have hs : |∑ j : Fin n, X (w j)| ≤ (n : ℝ) := abs_le.mpr ⟨hl, hu⟩
  rw [sampleMean, abs_mul, abs_of_pos (one_div_pos.mpr hn)]
  calc (1/(n : ℝ))*|∑ j : Fin n, X (w j)| ≤ (1/(n : ℝ))*(n : ℝ) :=
      mul_le_mul_of_nonneg_left hs (le_of_lt (one_div_pos.mpr hn))
    _ = 1 := by field_simp

theorem sampleMean_expectation {Ω : Type*} [Fintype Ω] [MeasurableSpace Ω]
    [MeasurableSingletonClass Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    {n : ℕ} [NeZero n] (X : Ω → ℝ) :
    (∫ w, sampleMean X w ∂Measure.pi (fun _ : Fin n => μ)) = ∫ x, X x ∂μ := by
  have hi (j : Fin n) :
      (∫ w : Fin n → Ω, X (w j) ∂Measure.pi (fun _ : Fin n => μ)) = ∫ x, X x ∂μ := by
    have hm := measurePreserving_eval (fun _ : Fin n => μ) j
    calc (∫ w : Fin n → Ω, X (w j) ∂Measure.pi (fun _ : Fin n => μ)) =
        ∫ x, X x ∂Measure.map (Function.eval j) (Measure.pi (fun _ : Fin n => μ)) :=
      (integral_map hm.measurable.aemeasurable
        (measurable_of_finite X).aestronglyMeasurable).symm
      _ = ∫ x, X x ∂μ := by rw [hm.map_eq]
  unfold sampleMean
  rw [integral_const_mul, integral_finsetSum _ (fun _ _ => Integrable.of_finite)]
  simp only [hi, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hn : (n : ℝ) ≠ 0 := by exact_mod_cast (NeZero.ne n)
  field_simp

theorem sampleMean_variance {Ω : Type*} [Fintype Ω] [MeasurableSpace Ω]
    [MeasurableSingletonClass Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    {n : ℕ} [NeZero n] (X : Ω → ℝ) (hX : ∀ x, |X x| ≤ 1) :
    variance (sampleMean (n := n) X) (Measure.pi (fun _ : Fin n => μ)) ≤ 1/(n : ℝ) := by
  have hmem : MemLp X 2 μ := MemLp.of_bound (measurable_of_finite X).aestronglyMeasurable 1
    (Filter.Eventually.of_forall (fun x => by simpa only [Real.norm_eq_abs] using hX x))
  have hv : variance X μ ≤ 1 := by
    have h := variance_le_sq_of_bounded (μ := μ) (X := X) (a := -1) (b := 1)
      (Filter.Eventually.of_forall (fun x => abs_le.mp (hX x)))
      (measurable_of_finite X).aemeasurable
    norm_num at h
    exact h
  have hs : variance (fun w : Fin n → Ω => ∑ j, X (w j))
      (Measure.pi (fun _ : Fin n => μ)) = ∑ _ : Fin n, variance X μ := by
    have he : (∑ j : Fin n, fun w : Fin n → Ω => X (w j)) = (fun w => ∑ j, X (w j)) := by
      funext w
      simp
    rw [← he]
    exact variance_sum_pi (μ := fun _ : Fin n => μ) (X := fun _ => X) (fun _ => hmem)
  have hb : (∑ _ : Fin n, variance X μ) ≤ (n : ℝ) := by
    calc (∑ _ : Fin n, variance X μ) ≤ ∑ _ : Fin n, (1 : ℝ) :=
        Finset.sum_le_sum (fun _ _ => hv)
      _ = n := by simp
  unfold sampleMean
  rw [variance_const_mul, hs]
  calc (1/(n : ℝ))^2 * (∑ _ : Fin n, variance X μ) ≤ (1/(n : ℝ))^2*(n : ℝ) :=
      mul_le_mul_of_nonneg_left hb (sq_nonneg _)
    _ = 1/(n : ℝ) := by field_simp

theorem sampleMean_chebyshev {Ω : Type*} [Fintype Ω] [MeasurableSpace Ω]
    [MeasurableSingletonClass Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    {n : ℕ} [NeZero n] (X : Ω → ℝ) (hX : ∀ x, |X x| ≤ 1) :
    (Measure.pi (fun _ : Fin n => μ))
      {w | (1/16 : ℝ) ≤ |sampleMean X w - ∫ x, X x ∂μ|} ≤
      ENNReal.ofReal ((1/(n : ℝ))/(1/16 : ℝ)^2) := by
  let ν := Measure.pi (fun _ : Fin n => μ)
  have hm : MemLp (sampleMean (n := n) X) 2 ν :=
    MemLp.of_bound (measurable_of_finite _).aestronglyMeasurable 1
      (Filter.Eventually.of_forall (fun w => by
        simpa only [Real.norm_eq_abs] using sampleMean_bounded X hX w))
  have h := meas_ge_le_variance_div_sq hm (c := (1/16 : ℝ)) (by norm_num)
  rw [sampleMean_expectation μ X] at h
  apply h.trans
  apply ENNReal.ofReal_le_ofReal
  exact div_le_div_of_nonneg_right (sampleMean_variance μ X hX) (sq_nonneg _)

theorem branch_sample_error_probability (k : ℤ) (c y plus : Bool) :
    (Measure.pi (fun _ : Fin 16384 => (trialLaw (trainingArgument k c y plus) 6).toMeasure))
      {w | (1/16 : ℝ) ≤ |sampleMean (fun s => sign (alignment c s)) w - branchMean k c y plus|} ≤
      (1/64 : ℝ≥0∞) := by
  have h := sampleMean_chebyshev (n := 16384)
    (trialLaw (trainingArgument k c y plus) 6).toMeasure
    (fun s => sign (alignment c s)) (fun s => le_of_eq (abs_sign _))
  norm_num only [show ((1/(16384 : ℝ))/(1/16 : ℝ)^2) = 1/64 by norm_num] at h
  have he : ENNReal.ofReal (1/64 : ℝ) = (1/64 : ℝ≥0∞) := by
    rw [ENNReal.ofReal_div_of_pos (by norm_num : (0 : ℝ) < 64)]
    norm_num
  simpa only [branchMean, he] using h

def loss (y s : Bool) : ℝ := (1-sign y*sign s)/2

theorem loss_integral (p : PMF Bool) (y : Bool) :
    (∫ s, loss y s ∂p.toMeasure) = (1-sign y*lawMean p)/2 := by
  rw [PMF.integral_eq_sum]
  cases y <;> norm_num [loss, sign, lawMean, smul_eq_mul]
  all_goals linarith [pmf_bool_mass p]

def predictionRisk (k : ℤ) (c tau : Bool) : ℝ :=
  ∫ s, loss (alignment tau c) s ∂(trialLaw (k*signZ c) 6).toMeasure

theorem freeArgument_bound (k : ℤ) (hk : |k| ≤ 65536) (c : Bool) :
    |k*signZ c| ≤ 65536 := by simpa only [abs_mul, abs_signZ, mul_one] using hk

theorem freeArgument_identity (k : ℤ) (c : Bool) :
    ((k*signZ c : ℤ) : ℝ)/65536 = 2*decode k*sign c := by
  simp only [Int.cast_mul, signZ_cast, decode]
  ring

theorem predictionRisk_formula (k : ℤ) (hk : |k| ≤ 65536) (c tau : Bool) :
    predictionRisk k c tau =
      (1-sign (alignment tau c)*(1/64+(63/64)*(2*samplerProbability (k*signZ c)-1)))/2 := by
  rw [predictionRisk, loss_integral, trial_lawMean _ (freeArgument_bound k hk c)]
  norm_num

theorem predictionRisk_reference_identity (k : ℤ) (c tau : Bool) :
    (1-sign (alignment tau c)*(1/64+(63/64)*(2*gibbsProbability (((k*signZ c : ℤ) : ℝ)/65536)-1)))/2 =
      (63/64)*equilibriumRisk (decode k) tau + (1-sign (alignment tau c))/128 := by
  rw [freeArgument_identity, gibbs_mean]
  have he : (2*decode k*sign c)/2 = sign c*decode k := by ring
  rw [he, tanh_sign, alignment_sign]
  cases c <;> cases tau <;> norm_num [equilibriumRisk, sign] <;> ring

theorem predictionRisk_refines (k : ℤ) (hk : |k| ≤ 65536) (c tau : Bool) :
    |predictionRisk k c tau -
      ((63/64)*equilibriumRisk (decode k) tau + (1-sign (alignment tau c))/128)| ≤ 1/32768 := by
  have he := sampler_error _ (freeArgument_bound k hk c)
  rw [predictionRisk_formula k hk, ← predictionRisk_reference_identity]
  have heq :
      (1-sign (alignment tau c)*(1/64+(63/64)*(2*samplerProbability (k*signZ c)-1)))/2 -
      (1-sign (alignment tau c)*(1/64+(63/64)*(2*gibbsProbability (((k*signZ c : ℤ) : ℝ)/65536)-1)))/2 =
      -(63/64)*sign (alignment tau c)*
        (samplerProbability (k*signZ c)-gibbsProbability (((k*signZ c : ℤ) : ℝ)/65536)) := by ring
  rw [heq, abs_mul, abs_mul, abs_sign, mul_one]
  norm_num only [abs_neg, abs_of_pos (by norm_num : (0 : ℝ) < 63/64)]
  calc (63/64)*|samplerProbability (k*signZ c)-gibbsProbability (((k*signZ c : ℤ) : ℝ)/65536)| ≤
      (63/64)*(1/32768) := mul_le_mul_of_nonneg_left he (by norm_num)
    _ ≤ 1/32768 := by norm_num

theorem predictionRisk_improves (k k' : ℤ) (hk : |k| ≤ 65536) (hk' : |k'| ≤ 65536)
    (tau c : Bool) (h : equilibriumRisk (decode k') tau ≤ equilibriumRisk (decode k) tau - 1/1024) :
    predictionRisk k' c tau ≤ predictionRisk k c tau - 1/2048 := by
  have hb := abs_le.mp (predictionRisk_refines k hk c tau)
  have ha := abs_le.mp (predictionRisk_refines k' hk' c tau)
  linarith

theorem finite_prediction_improves_on_good_estimate (k : State) (hk : Initial k)
    (i : Cell) (m p : Observations) (tau : Bool)
    (herr : |contrast m p - idealContrast (decode (k i)) tau| ≤ 3/16 + 1/8192) :
    ∀ c : Bool, predictionRisk (write k i m p i) c tau ≤ predictionRisk (k i) c tau - 1/2048 := by
  intro c
  exact predictionRisk_improves _ _ ((hk i).trans (by norm_num))
    (update_physical k hk i m p i) tau c
    (empirical_update_improves_equilibrium k hk i m p tau herr)

abbrev OutputBatch := Bool → Fin 16384 → Bool
def branchMeasure (k : ℤ) (c y plus : Bool) : Measure (Fin 16384 → Bool) :=
  Measure.pi (fun _ : Fin 16384 => (trialLaw (trainingArgument k c y plus) 6).toMeasure)
instance branchMeasure_probability (k : ℤ) (c y plus : Bool) :
    IsProbabilityMeasure (branchMeasure k c y plus) := by unfold branchMeasure; infer_instance
def batchMeasure (k : ℤ) (c y : Bool) : Measure OutputBatch :=
  Measure.pi (fun plus : Bool => branchMeasure k c y plus)
instance batchMeasure_probability (k : ℤ) (c y : Bool) :
    IsProbabilityMeasure (batchMeasure k c y) := by unfold batchMeasure; infer_instance

def GoodBatch (k : ℤ) (c y : Bool) (w : OutputBatch) : Prop :=
  |sampleMean (fun s => sign (alignment c s)) (w false) - branchMean k c y false| < 1/16 ∧
  |sampleMean (fun s => sign (alignment c s)) (w true) - branchMean k c y true| < 1/16

theorem batch_branch_bad_bound (k : ℤ) (c y plus : Bool) :
    batchMeasure k c y {w | (1/16 : ℝ) ≤
      |sampleMean (fun s => sign (alignment c s)) (w plus) - branchMean k c y plus|} ≤
      (1/64 : ℝ≥0∞) := by
  let S : Set (Fin 16384 → Bool) := {w | (1/16 : ℝ) ≤
    |sampleMean (fun s => sign (alignment c s)) w - branchMean k c y plus|}
  have hm := measurePreserving_eval (fun plus : Bool => branchMeasure k c y plus) plus
  have he : batchMeasure k c y ((Function.eval plus) ⁻¹' S) = branchMeasure k c y plus S := by
    rw [← hm.map_eq, Measure.map_apply hm.measurable (Set.toFinite S).measurableSet]
    rfl
  change batchMeasure k c y ((Function.eval plus) ⁻¹' S) ≤ _
  rw [he]
  exact branch_sample_error_probability k c y plus

theorem goodBatch_probability (k : ℤ) (c y : Bool) :
    (31/32 : ℝ≥0∞) ≤ batchMeasure k c y {w | GoodBatch k c y w} := by
  let G : Set OutputBatch := {w | GoodBatch k c y w}
  let μ := batchMeasure k c y
  have hbad : μ Gᶜ ≤ (1/32 : ℝ≥0∞) := by
    have he : Gᶜ =
        {w | (1/16 : ℝ) ≤ |sampleMean (fun s => sign (alignment c s)) (w false) - branchMean k c y false|} ∪
        {w | (1/16 : ℝ) ≤ |sampleMean (fun s => sign (alignment c s)) (w true) - branchMean k c y true|} := by
      ext w
      simp only [G, GoodBatch, Set.mem_compl_iff, Set.mem_setOf_eq, not_and_or, not_lt, Set.mem_union]
    rw [he]
    calc μ _ ≤ μ _ + μ _ := measure_union_le _ _
      _ ≤ (1/64 : ℝ≥0∞) + 1/64 :=
        add_le_add (batch_branch_bad_bound k c y false) (batch_branch_bad_bound k c y true)
      _ = 1/32 := by
        apply (ENNReal.toReal_eq_toReal_iff' (by finiteness) (by finiteness)).mp
        rw [ENNReal.toReal_add (by finiteness) (by finiteness)]
        norm_num
  have hsum : μ G + μ Gᶜ = 1 := by
    rw [measure_add_measure_compl (Set.toFinite G).measurableSet, measure_univ]
  have hs := congrArg ENNReal.toReal hsum
  rw [ENNReal.toReal_add (measure_ne_top μ G) (measure_ne_top μ Gᶜ)] at hs
  have hb := ENNReal.toReal_mono (by norm_num : (1/32 : ℝ≥0∞) ≠ ∞) hbad
  norm_num at hs hb
  apply (ENNReal.toReal_le_toReal (by finiteness) (measure_ne_top μ G)).mp
  norm_num
  linarith

def outputObservations (c : Bool) (w : Fin 16384 → Bool) : Observations :=
  fun j => alignment c (w j)
def trainOutputs (k : State) (i : Cell) (c : Bool) (w : OutputBatch) : State :=
  write k i (outputObservations c (w false)) (outputObservations c (w true))

theorem output_mean_identity (c : Bool) (w : Fin 16384 → Bool) :
    (total (outputObservations c w) : ℝ)/16384 = sampleMean (fun s => sign (alignment c s)) w := by
  simp only [total, outputObservations, Int.cast_sum, signZ_cast, sampleMean]
  ring

theorem target_cancels (c tau : Bool) : alignment c (alignment tau c) = tau := by
  cases c <;> cases tau <;> rfl

theorem goodBatch_prediction_improves (k : State) (hk : Initial k) (i : Cell)
    (c tau : Bool) (w : OutputBatch) (hw : GoodBatch (k i) c (alignment tau c) w) :
    ∀ e : Bool, predictionRisk (trainOutputs k i c w i) e tau ≤ predictionRisk (k i) e tau - 1/2048 := by
  have he := empirical_contrast_error (k i) (hk i) c (alignment tau c)
    (outputObservations c (w false)) (outputObservations c (w true))
    (by rw [output_mean_identity]; exact hw.1.le)
    (by rw [output_mean_identity]; exact hw.2.le)
  rw [target_cancels] at he
  exact finite_prediction_improves_on_good_estimate k hk i _ _ tau he

def bankRisk (k : State) (tau : Cell → Bool) : ℝ :=
  (∑ i : Cell, ∑ c : Bool, predictionRisk (k i) c (tau i))/4

theorem bankRisk_decrease_of_local (k l : State) (tau : Cell → Bool) (i : Cell)
    (hi : ∀ c, predictionRisk (l i) c (tau i) ≤ predictionRisk (k i) c (tau i)-1/2048)
    (hj : ∀ j, j ≠ i → l j = k j) : bankRisk l tau ≤ bankRisk k tau - 1/4096 := by
  have ht := hi true
  have hf := hi false
  fin_cases i
  · have ho := hj 1 (by decide)
    simp only [bankRisk, Fin.sum_univ_succ, Fintype.sum_bool]
    norm_num
    simp only [ho]
    norm_num at ht hf
    linarith
  · have ho := hj 0 (by decide)
    simp only [bankRisk, Fin.sum_univ_succ, Fintype.sum_bool]
    norm_num
    simp only [ho]
    norm_num at ht hf
    linarith

/-- Central finite learning statement for the explicitly generated six-step
output law. Raw-word/product replay conformance and remaining controls are
separate obligations; this declaration does not silently claim their closure. -/
theorem finite_learning_probability (k : State) (hk : Initial k) (i : Cell)
    (c : Bool) (tau : Cell → Bool) :
    (31/32 : ℝ≥0∞) ≤ batchMeasure (k i) c (alignment (tau i) c)
      {w | Physical (trainOutputs k i c w) ∧
        (∀ e : Bool, predictionRisk (trainOutputs k i c w i) e (tau i) ≤ predictionRisk (k i) e (tau i)-1/2048) ∧
        (∀ j, j ≠ i → trainOutputs k i c w j = k j) ∧
        bankRisk (trainOutputs k i c w) tau ≤ bankRisk k tau-1/4096} := by
  apply (goodBatch_probability (k i) c (alignment (tau i) c)).trans
  apply measure_mono
  intro w hw
  have hp := goodBatch_prediction_improves k hk i c (tau i) w hw
  have ho : ∀ j, j ≠ i → trainOutputs k i c w j = k j :=
    fun j hj => write_other k i j _ _ hj
  exact ⟨update_physical k hk i _ _, hp, ho, bankRisk_decrease_of_local k _ tau i hp ho⟩

/- Explicit histories of the fair bit / uniform 16-bit draws. The endpoint
   law above is derived from replay of these histories, not posited as a
   source of equilibrated samples. -/

def innovationLaw : PMF Innovation :=
  (PMF.uniformOfFintype Bool).bind fun b =>
    (PMF.uniformOfFintype (Fin 65536)).map fun u => (b,u)

def historyLaw : ℕ → PMF (List Innovation)
  | 0 => PMF.pure []
  | n+1 => (historyLaw n).bind fun ws => innovationLaw.map fun w => ws ++ [w]

theorem innovationLaw_step (a : ℤ) (s : Bool) :
    innovationLaw.map (lazyStep a s) = stepLaw a s := by
  simp [innovationLaw, stepLaw, PMF.map_bind, PMF.map_comp, Function.comp_def]

theorem replay_append_one (a : ℤ) (s : Bool) (ws : List Innovation) (w : Innovation) :
    replay a s (ws ++ [w]) = lazyStep a (replay a s ws) w := by
  simp [replay, List.foldl_append]

theorem history_replay_law (a : ℤ) (n : ℕ) :
    (historyLaw n).map (replay a true) = trialLaw a n := by
  induction n with
  | zero => simp [historyLaw, trialLaw, replay, PMF.pure_map]
  | succ n ih =>
    rw [historyLaw, PMF.map_bind]
    simp only [PMF.map_comp, Function.comp_def, replay_append_one, innovationLaw_step]
    change (historyLaw n).bind (stepLaw a ∘ replay a true) = _
    rw [← PMF.bind_map, ih]
    rfl

theorem history_length (n : ℕ) (ws : List Innovation) (hw : ws ∈ (historyLaw n).support) :
    ws.length = n := by
  induction n generalizing ws with
  | zero =>
    have he : ws = [] := by simpa [historyLaw] using hw
    simp [he]
  | succ n ih =>
    obtain ⟨old, hold, hw⟩ := (PMF.mem_support_bind_iff _ _ _).mp hw
    obtain ⟨last, _, he⟩ := (PMF.mem_support_map_iff _ _ _).mp hw
    rw [← he, List.length_append, ih old hold]
    simp

local instance : MeasurableSpace (List Innovation) := ⊤
local instance : MeasurableSingletonClass (List Innovation) := ⟨fun _ => trivial⟩

abbrev RawBranch := Fin 16384 → List Innovation
abbrev RawBatch := Bool → RawBranch
def rawBranchMeasure : Measure RawBranch :=
  Measure.pi (fun _ : Fin 16384 => (historyLaw 6).toMeasure)
instance rawBranchMeasure_probability : IsProbabilityMeasure rawBranchMeasure := by
  unfold rawBranchMeasure; infer_instance
def rawBatchMeasure : Measure RawBatch := Measure.pi (fun _ : Bool => rawBranchMeasure)
instance rawBatchMeasure_probability : IsProbabilityMeasure rawBatchMeasure := by
  unfold rawBatchMeasure; infer_instance
def rawBranchOutputs (a : ℤ) (w : RawBranch) : Fin 16384 → Bool :=
  fun j => replay a true (w j)
def rawOutputs (k : ℤ) (c y : Bool) (w : RawBatch) : OutputBatch :=
  fun plus => rawBranchOutputs (trainingArgument k c y plus) (w plus)

theorem rawBranch_map_outputs (a : ℤ) :
    rawBranchMeasure.map (rawBranchOutputs a) =
      Measure.pi (fun _ : Fin 16384 => (trialLaw a 6).toMeasure) := by
  unfold rawBranchMeasure rawBranchOutputs
  rw [Measure.pi_map_pi (fun _ => (measurable_of_countable _).aemeasurable)]
  congr 1
  funext j
  rw [PMF.toMeasure_map (replay a true) (historyLaw 6) (measurable_of_countable _), history_replay_law]

theorem rawBatch_map_outputs (k : ℤ) (c y : Bool) :
    rawBatchMeasure.map (rawOutputs k c y) = batchMeasure k c y := by
  unfold rawBatchMeasure rawOutputs batchMeasure
  rw [Measure.pi_map_pi (fun _ => (measurable_of_countable _).aemeasurable)]
  congr 1
  funext plus
  exact rawBranch_map_outputs _

def trainHistories (k : State) (i : Cell) (c y : Bool) (w : RawBatch) : State :=
  trainOutputs k i c (rawOutputs (k i) c y w)

/-- The central learning guarantee pulled back to fresh fair-bit/uniform-word
histories. Unlike an assumed equilibrium sampler, these histories explicitly
generate every one of the six finite lazy steps in every reset trial. -/
theorem raw_finite_learning_probability (k : State) (hk : Initial k) (i : Cell)
    (c : Bool) (tau : Cell → Bool) :
    (31/32 : ℝ≥0∞) ≤ rawBatchMeasure
      {w | Physical (trainHistories k i c (alignment (tau i) c) w) ∧
        (∀ e : Bool, predictionRisk (trainHistories k i c (alignment (tau i) c) w i) e (tau i) ≤
          predictionRisk (k i) e (tau i)-1/2048) ∧
        (∀ j, j ≠ i → trainHistories k i c (alignment (tau i) c) w j = k j) ∧
        bankRisk (trainHistories k i c (alignment (tau i) c) w) tau ≤ bankRisk k tau-1/4096} := by
  have h := finite_learning_probability k hk i c tau
  rw [← rawBatch_map_outputs, Measure.map_apply (measurable_of_countable _) (Set.toFinite _).measurableSet] at h
  exact h

theorem raw_history_lengths :
    rawBatchMeasure {w | ∀ plus j, (w plus j).length = 6} = 1 := by
  let S : Set (List Innovation) := {ws | ws.length = 6}
  have hs : (historyLaw 6).toMeasure S = 1 :=
    (PMF.toMeasure_apply_eq_one_iff _ (Set.to_countable S).measurableSet).mpr
      (fun ws hw => history_length 6 ws hw)
  have he : {w : RawBatch | ∀ plus j, (w plus j).length = 6} =
      Set.univ.pi (fun _ : Bool => Set.univ.pi (fun _ : Fin 16384 => S)) := by
    ext w
    simp [S, Set.mem_pi]
  rw [he]
  rw [rawBatchMeasure, Measure.pi_pi]
  simp only [rawBranchMeasure, Measure.pi_pi, hs, Finset.prod_const_one]

/- Nonvacuity and causal controls. Reversing a successful estimated update
   worsens the same actual finite-time prediction risk; this is not a claim
   about every individual binary prediction. -/

theorem no_write_risk (k : State) (i : Cell) (o : Observations) (tau : Cell → Bool) :
    bankRisk (write k i o o) tau = bankRisk k tau := by rw [zero_write]

theorem contrast_swap (m p : Observations) : contrast p m = -contrast m p := by
  unfold contrast
  ring

theorem reversed_write_worsens (k : State) (hk : Initial k) (i : Cell)
    (m p : Observations) (tau : Bool)
    (herr : |contrast m p - idealContrast (decode (k i)) tau| ≤ 3/16 + 1/8192) :
    ∀ c : Bool, predictionRisk (k i) c tau + 1/2048 ≤ predictionRisk (write k i p m i) c tau := by
  have hd := decode_initial_bound _ (hk i)
  have hd' := decode_bound _ (update_physical k hk i p m i)
  have hdir := estimated_direction _ _ hd tau herr
  have hstep : 1/256 ≤ sign tau * (decode (k i)-decode (write k i p m i)) := by
    rw [write_step, contrast_swap]
    nlinarith
  have hi := ideal_risk_improves _ _ hd' (hd.trans (by norm_num)) tau hstep
  intro c
  have h := predictionRisk_improves _ _ (update_physical k hk i p m i)
    ((hk i).trans (by norm_num)) tau c hi
  linarith

theorem wrong_teacher_swaps_arguments (k : ℤ) (c y plus : Bool) :
    trainingArgument k c (!y) plus = trainingArgument k c y (!plus) := by
  cases y <;> cases plus <;> norm_num [trainingArgument, signZ]

theorem wrong_teacher_swaps_branch_means (k : ℤ) (c y plus : Bool) :
    branchMean k c (!y) plus = branchMean k c y (!plus) := by
  simp only [branchMean, wrong_teacher_swaps_arguments]

theorem shuffled_teacher_population_contrast (k : ℤ) (c y : Bool) :
    ((branchMean k c y false - branchMean k c y true) +
      (branchMean k c (!y) false - branchMean k c (!y) true))/2 = 0 := by
  rw [wrong_teacher_swaps_branch_means, wrong_teacher_swaps_branch_means]
  norm_num

theorem zero_sampler : samplerProbability 0 = 1/2 := by
  norm_num [samplerProbability, cutoff, polynomialNum, polynomialDen,
    Finset.sum_range_succ, Nat.factorial]

theorem zero_predictionRisk (c tau : Bool) :
    predictionRisk 0 c tau = (1-sign (alignment tau c)/64)/2 := by
  rw [predictionRisk_formula 0 (by norm_num)]
  simp only [zero_mul, zero_sampler]
  ring

theorem zero_state_nonvacuity (tau : Cell → Bool) :
    Initial (fun _ => 0) ∧ bankRisk (fun _ => 0) tau = 1/2 := by
  constructor
  · intro i; norm_num
  · simp only [bankRisk, zero_predictionRisk, Fin.sum_univ_succ, Fintype.sum_bool]
    simp only [alignment_sign]
    norm_num [sign]
    ring

theorem four_independent_task_maps : Fintype.card (Cell → Bool) = 4 := by decide

def sixSite (v : Fin 6) : Cell × Fin 3 :=
  (⟨v.val/3, by have := v.isLt; omega⟩, ⟨v.val%3, Nat.mod_lt _ (by decide)⟩)
def sixPhases (c s : Cell → Bool) : EuclideanSpace ℝ (Fin 6) :=
  WithLp.toLp 2 (fun v => cellPhase (c (sixSite v).1) (s (sixSite v).1) (sixSite v).2)

theorem primitiveCoupling_coe (k : State) (hk : Physical k) (v w : Cell × Fin 3) :
    (primitiveCoupling k hk v w : ℝ) =
      if v.1 = w.1 then localCoupling (decode (k v.1)) v.2 w.2 else 0 := by
  unfold primitiveCoupling
  split_ifs <;> rfl

theorem primitiveCoupling_total_mass (k : State) (hk : Physical k) :
    (∑ v : Cell × Fin 3, ∑ w : Cell × Fin 3, (primitiveCoupling k hk v w : ℝ)) = 1 := by
  simp [Fintype.sum_prod_type, Fin.sum_univ_succ, primitiveCoupling_coe, localCoupling]
  ring

theorem six_site_energy (k : State) (hk : Physical k) (c s : Cell → Bool) :
    kuramotoEnergy (fun v w => (primitiveCoupling k hk (sixSite v) (sixSite w) : ℝ)) (sixPhases c s) =
      ∑ i : Cell, -decode (k i)*sign (c i)*sign (s i) := by
  simp [kuramotoEnergy, sixPhases, primitiveCoupling_coe, sixSite,
    Fin.sum_univ_succ, localCoupling, cellPhase, cos_phase_sub]
  ring

/- Bounds for the specified ordered integer evaluation. These are range
   proofs for this reference circuit, not a compiled-machine certificate. -/

def orderedTerm (a : ℤ) (j : ℕ) : ℤ :=
  (a^j * 65536^(12-j)) * (Nat.factorial 12 / Nat.factorial j : ℕ)
def orderedPrefix (a : ℤ) (n : ℕ) : ℤ := ∑ j ∈ Finset.range n, orderedTerm a j

theorem ordered_evaluation_exact (a : ℤ) : orderedPrefix a 13 = polynomialNum a := by
  apply Finset.sum_congr rfl
  intro j _
  unfold orderedTerm
  ring

theorem polynomialDen_size : polynomialDen < (2 : ℤ)^221 := by
  norm_num [polynomialDen, Nat.factorial]

theorem ordered_power_pair_bound (a : ℤ) (ha : |a| ≤ 65536) (j : ℕ) (hj : j ≤ 12) :
    |a^j * (65536 : ℤ)^(12-j)| ≤ (65536 : ℤ)^12 := by
  rw [abs_mul, abs_pow, abs_of_nonneg (by positivity : (0 : ℤ) ≤ 65536^(12-j))]
  calc |a|^j * (65536 : ℤ)^(12-j) ≤ 65536^j * 65536^(12-j) :=
      mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (abs_nonneg a) ha j) (by positivity)
    _ = 65536^12 := by rw [← pow_add, Nat.add_sub_of_le hj]

theorem ordered_term_bound (a : ℤ) (ha : |a| ≤ 65536) (j : ℕ) (hj : j ≤ 12) :
    |orderedTerm a j| ≤ polynomialDen := by
  have hc : (Nat.factorial 12 / Nat.factorial j : ℕ) ≤ Nat.factorial 12 := Nat.div_le_self _ _
  have hc' : ((Nat.factorial 12 / Nat.factorial j : ℕ) : ℤ) ≤ (Nat.factorial 12 : ℤ) := by exact_mod_cast hc
  rw [orderedTerm, abs_mul, abs_of_nonneg (Int.natCast_nonneg _)]
  calc |a^j*65536^(12-j)| * ((Nat.factorial 12 / Nat.factorial j : ℕ) : ℤ) ≤
      (65536 : ℤ)^12 * (Nat.factorial 12 : ℤ) :=
        mul_le_mul (ordered_power_pair_bound a ha j hj) hc' (Int.natCast_nonneg _) (by positivity)
    _ = polynomialDen := by unfold polynomialDen; ring

theorem ordered_prefix_bound (a : ℤ) (ha : |a| ≤ 65536) (n : ℕ) (hn : n ≤ 13) :
    |orderedPrefix a n| ≤ 13*polynomialDen := by
  unfold orderedPrefix
  calc |∑ j ∈ Finset.range n, orderedTerm a j| ≤ ∑ j ∈ Finset.range n, |orderedTerm a j| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _j ∈ Finset.range n, polynomialDen := by
      apply Finset.sum_le_sum
      intro j hj
      exact ordered_term_bound a ha j (by have := Finset.mem_range.mp hj; omega)
    _ = (n : ℤ)*polynomialDen := by simp
    _ ≤ 13*polynomialDen := mul_le_mul_of_nonneg_right (by exact_mod_cast hn) polynomialDen_pos.le

theorem polynomialNum_size (a : ℤ) (ha : |a| ≤ 65536) :
    0 < polynomialNum a ∧ polynomialNum a < (2 : ℤ)^223 := by
  have ha' : |(a : ℝ)| ≤ 65536 := by exact_mod_cast ha
  have hz : |(a : ℝ)/65536| ≤ 1 := by rw [abs_div]; norm_num; linarith
  have h := (polynomial_interval _ hz).2
  rw [← polynomial_identity] at h
  have hd : (0 : ℝ) < (polynomialDen : ℝ) := by exact_mod_cast polynomialDen_pos
  have hnum : polynomialNum a < 4*polynomialDen := by
    exact_mod_cast (div_lt_iff₀ hd).mp h
  constructor
  · exact polynomialNum_pos a ha
  · nlinarith [polynomialDen_size]

theorem sampler_arithmetic_ranges (a : ℤ) (ha : |a| ≤ 65536) :
    |65536*polynomialNum a| < (2 : ℤ)^240 ∧
    0 < polynomialDen + polynomialNum a ∧
    polynomialDen + polynomialNum a < (2 : ℤ)^224 ∧
    ∀ n ≤ 13, |orderedPrefix a n| < (2 : ℤ)^240 := by
  have he := polynomialNum_size a ha
  have hd := polynomialDen_size
  refine ⟨?_, add_pos polynomialDen_pos he.1, ?_, ?_⟩
  · rw [abs_of_pos (mul_pos (by norm_num) he.1)]
    nlinarith
  · nlinarith
  · intro n hn
    have h := ordered_prefix_bound a ha n hn
    nlinarith

/- The actual conditional finite-temperature EP reference. Its coherence
   is the negative of the embedded ordered-pair Kuramoto energy. -/

def conditionalCoherence (d : ℝ) (c s : Bool) : ℝ :=
  -kuramotoEnergy (localCoupling d) (localPhases c s)

theorem conditional_coherence (d : ℝ) (c s : Bool) :
    conditionalCoherence d c s = d*sign c*sign s := by
  rw [conditionalCoherence, local_energy]
  ring

theorem conditional_EP (d : ℝ) (c y : Bool) :
    HasDerivAt (fun t => gibbsMeanOf 1 (conditionalCoherence t c) (loss y))
      (-(deriv (fun lam => gibbsMeanOf 1
        (fun s => conditionalCoherence d c s - lam*loss y s)
        (fun s => sign c*sign s)) 0)) d := by
  apply finiteTempEP 1 (fun t => conditionalCoherence t c) (fun s => sign c*sign s) (loss y) d
  intro s
  simpa only [conditional_coherence, mul_assoc] using
    (hasDerivAt_mul_const (x := d) (sign c*sign s))

theorem binary_gibbs_mean (u A : Bool → ℝ) :
    gibbsMeanOf 1 u A = A false + (A true-A false)*gibbsProbability (u true-u false) := by
  have h0 := Real.exp_pos (u false)
  have h1 := Real.exp_pos (u true)
  simp only [gibbsMeanOf, Fintype.sum_bool, one_mul, gibbsProbability, Real.exp_sub]
  field_simp
  ring

theorem conditional_log_odds (d lam : ℝ) (c y : Bool) :
    (conditionalCoherence d c true-lam*loss y true) -
      (conditionalCoherence d c false-lam*loss y false) = 2*d*sign c+lam*sign y := by
  simp only [conditional_coherence, loss]
  cases c <;> cases y <;> norm_num [sign] <;> ring

theorem conditional_gibbs_probability (d lam : ℝ) (c y : Bool) :
    gibbsMeanOf 1 (fun s => conditionalCoherence d c s-lam*loss y s)
      (fun s => if s then 1 else 0) = gibbsProbability (2*d*sign c+lam*sign y) := by
  rw [binary_gibbs_mean, conditional_log_odds]
  norm_num

theorem conditional_alignment_mean (d lam : ℝ) (c y : Bool) :
    gibbsMeanOf 1 (fun s => conditionalCoherence d c s-lam*loss y s)
      (fun s => sign (alignment c s)) = Real.tanh (d+lam*sign (alignment c y)/2) := by
  rw [binary_gibbs_mean, conditional_log_odds]
  simp only [alignment_sign]
  have he : sign c*sign false + (sign c*sign true-sign c*sign false)*
      gibbsProbability (2*d*sign c+lam*sign y) =
      sign c*(2*gibbsProbability (2*d*sign c+lam*sign y)-1) := by
    cases c <;> cases y <;> norm_num [sign] <;> ring
  rw [he, gibbs_mean]
  have hz : (2*d*sign c+lam*sign y)/2 = sign c*(d+lam*(sign c*sign y)/2) := by
    cases c <;> cases y <;> norm_num [sign] <;> ring
  rw [hz, tanh_sign, ← mul_assoc, ← pow_two, sign_sq, one_mul]

theorem conditional_centered_contrast (d : ℝ) (c tau : Bool) :
    gibbsMeanOf 1 (fun s => conditionalCoherence d c s-(-1/2)*loss (alignment tau c) s)
      (fun s => sign (alignment c s)) -
    gibbsMeanOf 1 (fun s => conditionalCoherence d c s-(1/2)*loss (alignment tau c) s)
      (fun s => sign (alignment c s)) = idealContrast d tau := by
  rw [conditional_alignment_mean, conditional_alignment_mean, target_cancels]
  unfold idealContrast
  congr 2 <;> ring

/- A list trace has exactly the same law as independent step coordinates.
   This makes the whole raw law an explicit branch/trial/step product. -/

theorem map_snoc_mass (p : PMF Innovation) (old ws : List Innovation) (w : Innovation) :
    (p.map (fun t => old ++ [t])) (ws ++ [w]) = if old = ws then p w else 0 := by
  classical
  rw [PMF.map_apply]
  by_cases h : old = ws
  · subst old
    simp
  · have hn : ∀ t, ws ++ [w] ≠ old ++ [t] := by
      intro t he
      exact h ((List.append_inj' he (by simp)).1.symm)
    simp [hn, h]

theorem history_snoc_mass (n : ℕ) (ws : List Innovation) (w : Innovation) :
    historyLaw (n+1) (ws ++ [w]) = historyLaw n ws * innovationLaw w := by
  classical
  rw [historyLaw, PMF.bind_apply]
  simp only [map_snoc_mass, mul_ite, mul_zero]
  simp

theorem history_ofFn_mass (n : ℕ) (f : Fin n → Innovation) :
    historyLaw n (List.ofFn f) = ∏ j, innovationLaw (f j) := by
  induction n with
  | zero => simp [historyLaw]
  | succ n ih =>
    rw [List.ofFn_succ_last, history_snoc_mass, ih, Fin.prod_univ_castSucc]

def stepProductMeasure (n : ℕ) : Measure (Fin n → Innovation) :=
  Measure.pi (fun _ : Fin n => innovationLaw.toMeasure)
instance stepProductMeasure_probability (n : ℕ) : IsProbabilityMeasure (stepProductMeasure n) := by
  unfold stepProductMeasure; infer_instance

theorem step_product_to_history (n : ℕ) :
    (stepProductMeasure n).map List.ofFn = (historyLaw n).toMeasure := by
  apply Measure.ext_of_singleton
  intro ws
  rw [Measure.map_apply (measurable_of_finite _) (measurableSet_singleton _),
    PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)]
  by_cases h : ws.length = n
  · subst n
    have he : List.ofFn ⁻¹' ({ws} : Set (List Innovation)) = {ws.get} := by
      ext f
      simp only [Set.mem_preimage, Set.mem_singleton_iff]
      constructor
      · intro hf
        exact List.ofFn_injective (hf.trans (List.ofFn_get ws).symm)
      · intro hf
        rw [hf, List.ofFn_get]
    rw [he, stepProductMeasure, Measure.pi_singleton]
    calc
      (∏ j, innovationLaw.toMeasure {ws.get j}) = (∏ j, innovationLaw (ws.get j)) := by
        apply Finset.prod_congr rfl
        intro j _
        exact PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)
      _ = historyLaw ws.length ws := by
        simpa only [List.ofFn_get] using (history_ofFn_mass ws.length ws.get).symm
  · have he : List.ofFn ⁻¹' ({ws} : Set (List Innovation)) = (∅ : Set (Fin n → Innovation)) := by
      ext f
      simp only [Set.mem_preimage, Set.mem_singleton_iff, Set.mem_empty_iff_false, iff_false]
      intro hf
      exact h (by rw [← hf, List.length_ofFn])
    have hz : historyLaw n ws = 0 := by
      by_contra hn
      exact h (history_length n ws hn)
    rw [he, measure_empty, hz]

theorem innovation_full_support (w : Innovation) : w ∈ innovationLaw.support := by
  apply (PMF.mem_support_bind_iff _ _ _).mpr
  refine ⟨w.1, PMF.mem_support_uniformOfFintype _, ?_⟩
  exact (PMF.mem_support_map_iff _ _ _).mpr ⟨w.2, PMF.mem_support_uniformOfFintype _, rfl⟩

theorem history_full_support (ws : List Innovation) : ws ∈ (historyLaw ws.length).support := by
  induction ws using List.reverseRecOn with
  | nil => simp [historyLaw]
  | append_singleton ws w ih =>
    simp only [List.length_append, List.length_singleton]
    apply (PMF.mem_support_bind_iff _ _ _).mpr
    refine ⟨ws, ih, ?_⟩
    exact (PMF.mem_support_map_iff _ _ _).mpr ⟨w, innovation_full_support w, rfl⟩

def forcedWord (s : Bool) : Innovation := (false, if s then 0 else ⟨65535, by norm_num⟩)
def forcedHistory (s : Bool) : List Innovation := List.replicate 6 (forcedWord s)

theorem forced_lazyStep (a : ℤ) (ha : |a| ≤ 65536) (s t : Bool) :
    lazyStep a s (forcedWord t) = t := by
  cases t
  · exact resample_high_word a ha
  · exact resample_low_word a ha

theorem forced_history_endpoint (a : ℤ) (ha : |a| ≤ 65536) (t : Bool) :
    replay a true (forcedHistory t) = t := by
  simp [forcedHistory, replay, List.replicate_succ, forced_lazyStep a ha]

theorem forced_history_positive (s : Bool) : 0 < (historyLaw 6).toMeasure {forcedHistory s} := by
  rw [PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)]
  apply pos_iff_ne_zero.mpr
  have h := (PMF.mem_support_iff _ _).mp (history_full_support (forcedHistory s))
  simpa only [forcedHistory, List.length_replicate] using h

def extremeRaw (c : Bool) : RawBatch := fun plus _ => forcedHistory (alignment c plus)

theorem extreme_raw_positive (c : Bool) : 0 < rawBatchMeasure {extremeRaw c} := by
  rw [rawBatchMeasure, Measure.pi_singleton]
  apply pos_iff_ne_zero.mpr
  apply Finset.prod_ne_zero_iff.mpr
  intro plus _
  rw [rawBranchMeasure, Measure.pi_singleton]
  apply Finset.prod_ne_zero_iff.mpr
  intro j _
  exact ne_of_gt (forced_history_positive _)

theorem extreme_raw_observations (k : ℤ) (hk : |k| ≤ 32768) (c y plus : Bool) :
    outputObservations c (rawOutputs k c y (extremeRaw c) plus) = fun _ => plus := by
  ext j
  change alignment c (replay (trainingArgument k c y plus) true (forcedHistory (alignment c plus))) = plus
  rw [forced_history_endpoint _ (trainingArgument_bound k hk c y plus)]
  cases c <;> cases plus <;> rfl

theorem total_const (b : Bool) : total (fun _ => b) = 16384*signZ b := by
  simp only [total, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  norm_num

theorem extreme_counts_positive (k : ℤ) (hk : |k| ≤ 32768) (c y : Bool) :
    0 < rawBatchMeasure {w | total (outputObservations c (rawOutputs k c y w false)) = -16384 ∧
      total (outputObservations c (rawOutputs k c y w true)) = 16384} := by
  apply (extreme_raw_positive c).trans_le
  apply measure_mono
  intro w hw
  have he : w = extremeRaw c := hw
  subst w
  dsimp only [Set.mem_setOf_eq]
  rw [extreme_raw_observations k hk, extreme_raw_observations k hk]
  norm_num [total_const, signZ]

def excessiveWrite (k : State) (i : Cell) (m p : Observations) : State :=
  Function.update k i (k i-2*(total m-total p))

theorem excessive_step_positive_mass_failure :
    0 < rawBatchMeasure {w | let m := outputObservations true (rawOutputs 32768 true true w false)
                            let p := outputObservations true (rawOutputs 32768 true true w true)
                            localCoupling (decode (excessiveWrite (fun _ => 32768) 0 m p 0)) 1 2 < 0} := by
  apply (extreme_counts_positive 32768 (by norm_num) true true).trans_le
  apply measure_mono
  intro w hw
  dsimp only [Set.mem_setOf_eq] at hw
  dsimp only
  norm_num [excessiveWrite, decode, localCoupling, Fin.ext_iff, hw.1, hw.2]

theorem innovation_mass (b : Bool) (u : Fin 65536) :
    innovationLaw (b,u) =
      (PMF.uniformOfFintype Bool b) * (PMF.uniformOfFintype (Fin 65536) u) := by
  classical
  rw [innovationLaw, PMF.bind_apply]
  have he : ∀ h : Bool,
      ((PMF.uniformOfFintype (Fin 65536)).map (fun v => (h,v))) (b,u) =
      if h = b then PMF.uniformOfFintype (Fin 65536) u else 0 := by
    intro h
    rw [PMF.map_apply]
    by_cases hb : h = b
    · subst h; simp
    · simp [Prod.mk.injEq, Ne.symm hb, hb]
  simp only [he, mul_ite, mul_zero]
  simp

theorem innovation_is_product :
    innovationLaw.toMeasure =
      (PMF.uniformOfFintype Bool).toMeasure.prod (PMF.uniformOfFintype (Fin 65536)).toMeasure := by
  apply Measure.ext_of_singleton
  intro w
  rcases w with ⟨b,u⟩
  rw [PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _), innovation_mass,
    ← Set.singleton_prod_singleton, Measure.prod_prod,
    PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _),
    PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)]

abbrev TrainingWords := Bool → Fin 16384 → Fin 6 → Innovation
def trialProductMeasure : Measure (Fin 16384 → Fin 6 → Innovation) :=
  Measure.pi (fun _ : Fin 16384 => stepProductMeasure 6)
instance trialProductMeasure_probability : IsProbabilityMeasure trialProductMeasure := by
  unfold trialProductMeasure; infer_instance
def trainingMeasure : Measure TrainingWords := Measure.pi (fun _ : Bool => trialProductMeasure)
instance trainingMeasure_probability : IsProbabilityMeasure trainingMeasure := by
  unfold trainingMeasure; infer_instance
def branchHistories (w : Fin 16384 → Fin 6 → Innovation) : RawBranch := fun j => List.ofFn (w j)
def wordHistories (w : TrainingWords) : RawBatch := fun plus => branchHistories (w plus)

theorem trial_product_to_histories :
    trialProductMeasure.map (fun w j => List.ofFn (w j)) = rawBranchMeasure := by
  unfold trialProductMeasure rawBranchMeasure
  rw [Measure.pi_map_pi (fun _ => (measurable_of_finite _).aemeasurable)]
  simp only [step_product_to_history]

theorem training_product_to_histories :
    trainingMeasure.map wordHistories = rawBatchMeasure := by
  unfold trainingMeasure rawBatchMeasure wordHistories
  rw [Measure.pi_map_pi (fun _ => (measurable_of_finite _).aemeasurable)]
  congr 1
  funext plus
  exact trial_product_to_histories

theorem train_replay_conformance (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) :
    trainHistories k i c y (wordHistories w) = train k i c y w := rfl

/-- The learning headline under the literal independent branch/trial/step
   product, with each innovation the fair-hold/uniform-word product proved
   above. Both cue improvements and retention hold on one common event. -/
theorem sh01_learning_probability (k : State) (hk : Initial k) (i : Cell)
    (c : Bool) (tau : Cell → Bool) :
    (31/32 : ℝ≥0∞) ≤ trainingMeasure
      {w | Physical (train k i c (alignment (tau i) c) w) ∧
        (∀ e : Bool, predictionRisk (train k i c (alignment (tau i) c) w i) e (tau i) ≤
          predictionRisk (k i) e (tau i)-1/2048) ∧
        (∀ j, j ≠ i → train k i c (alignment (tau i) c) w j = k j) ∧
        bankRisk (train k i c (alignment (tau i) c) w) tau ≤ bankRisk k tau-1/4096} := by
  have h := raw_finite_learning_probability k hk i c tau
  rw [← training_product_to_histories,
    Measure.map_apply (measurable_of_finite _) (Set.to_countable _).measurableSet] at h
  exact h

def GoodTraining (k : ℤ) (c y : Bool) (w : TrainingWords) : Prop :=
  GoodBatch k c y (rawOutputs k c y (wordHistories w))

theorem training_product_to_outputs (k : ℤ) (c y : Bool) :
    trainingMeasure.map (fun w => rawOutputs k c y (wordHistories w)) = batchMeasure k c y := by
  change trainingMeasure.map (rawOutputs k c y ∘ wordHistories) = _
  rw [← Measure.map_map (measurable_of_countable _) (measurable_of_finite _),
    training_product_to_histories, rawBatch_map_outputs]

theorem goodTraining_probability (k : ℤ) (c y : Bool) :
    (31/32 : ℝ≥0∞) ≤ trainingMeasure {w | GoodTraining k c y w} := by
  have h := goodBatch_probability k c y
  rw [← training_product_to_outputs, Measure.map_apply (measurable_of_finite _)
    (Set.toFinite _).measurableSet] at h
  exact h

theorem goodTraining_estimator_error (k : ℤ) (hk : |k| ≤ 32768) (c tau : Bool)
    (w : TrainingWords) (hw : GoodTraining k c (alignment tau c) w) :
    |contrast (trainingObservations k c (alignment tau c) false (w false))
      (trainingObservations k c (alignment tau c) true (w true)) - idealContrast (decode k) tau| ≤
      3/16 + 1/8192 := by
  have he := empirical_contrast_error k hk c (alignment tau c)
    (outputObservations c (rawOutputs k c (alignment tau c) (wordHistories w) false))
    (outputObservations c (rawOutputs k c (alignment tau c) (wordHistories w) true))
    (by rw [output_mean_identity]; exact hw.1.le)
    (by rw [output_mean_identity]; exact hw.2.le)
  rw [target_cancels] at he
  exact he

def reversedTrain (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) : State :=
  write k i (trainingObservations (k i) c y true (w true))
    (trainingObservations (k i) c y false (w false))

theorem reversed_control_same_event (k : State) (hk : Initial k) (i : Cell)
    (c tau : Bool) (w : TrainingWords) (hw : GoodTraining (k i) c (alignment tau c) w) :
    Physical (reversedTrain k i c (alignment tau c) w) ∧
      ∀ e : Bool, predictionRisk (k i) e tau + 1/2048 ≤
        predictionRisk (reversedTrain k i c (alignment tau c) w i) e tau := by
  refine ⟨update_physical k hk i _ _, ?_⟩
  exact reversed_write_worsens k hk i _ _ tau (goodTraining_estimator_error (k i) (hk i) c tau w hw)

theorem predictionRisk_opposite_task (k : ℤ) (c tau : Bool) :
    predictionRisk k c (!tau) = 1-predictionRisk k c tau := by
  simp only [predictionRisk, loss_integral, alignment_sign, sign_not]
  ring

theorem wrong_teacher_worsens_on_good_event (k : State) (hk : Initial k) (i : Cell)
    (c tau : Bool) (w : TrainingWords) (hw : GoodTraining (k i) c (alignment (!tau) c) w) :
    ∀ e : Bool, predictionRisk (k i) e tau+1/2048 ≤
      predictionRisk (train k i c (alignment (!tau) c) w i) e tau := by
  have h := finite_prediction_improves_on_good_estimate k hk i _ _ (!tau)
    (goodTraining_estimator_error (k i) (hk i) c (!tau) w hw)
  intro e
  have he := h e
  rw [predictionRisk_opposite_task, predictionRisk_opposite_task] at he
  change 1-predictionRisk (train k i c (alignment (!tau) c) w i) e tau ≤
    1-predictionRisk (k i) e tau-1/2048 at he
  linarith

theorem physical_phase_alignment (c s : Bool) :
    Real.Angle.cos ((oscillator c).phase-(oscillator s).phase) = sign (alignment c s) := by
  rw [oscillator, oscillator, ← Real.Angle.coe_sub, Real.Angle.cos_coe, cos_phase_sub, alignment_sign]

theorem coupling_entry_displacement (d e : ℝ) (h : |e-d| ≤ 1/4) (p q : Fin 3) :
    |localCoupling e p q-localCoupling d p q| ≤ 1/16 := by
  unfold localCoupling
  split_ifs
  · have he : (1/2+e)/4-(1/2+d)/4 = (e-d)/4 := by ring
    rw [he, abs_div]
    norm_num
    linarith
  · have he : (1/2-e)/4-(1/2-d)/4 = -(e-d)/4 := by ring
    rw [he, abs_div, abs_neg]
    norm_num
    linarith
  · norm_num

theorem physical_write_entry_bound (k : State) (hk : Initial k) (i : Cell) (m p : Observations)
    (v w : Cell × Fin 3) :
    |(primitiveCoupling (write k i m p) (update_physical k hk i m p) v w : ℝ) -
      (primitiveCoupling k (fun j => (hk j).trans (by norm_num)) v w : ℝ)| ≤ 1/16 := by
  simp only [primitiveCoupling_coe]
  by_cases hc : v.1 = w.1
  · rw [if_pos hc, if_pos hc]
    by_cases hi : v.1 = i
    · rw [hi]
      exact coupling_entry_displacement _ _ (write_decoded_displacement k i m p) _ _
    · rw [write_other k i v.1 m p hi]
      norm_num
  · rw [if_neg hc, if_neg hc]
    norm_num

theorem ordered_atomic_ranges (a : ℤ) (ha : |a| ≤ 65536) (j : ℕ) (hj : j ≤ 12) :
    |a^j| < (2 : ℤ)^240 ∧
    (65536 : ℤ)^(12-j) < (2 : ℤ)^240 ∧
    |a^j*65536^(12-j)| < (2 : ℤ)^240 ∧
    ((Nat.factorial 12 / Nat.factorial j : ℕ) : ℤ) < (2 : ℤ)^240 ∧
    |orderedTerm a j| < (2 : ℤ)^240 := by
  have hpow : |a^j| ≤ (65536 : ℤ)^12 := by
    rw [abs_pow]
    exact (pow_le_pow_left₀ (abs_nonneg a) ha j).trans (pow_le_pow_right₀ (by norm_num) hj)
  have hscale : (65536 : ℤ)^(12-j) ≤ 65536^12 := pow_le_pow_right₀ (by norm_num) (Nat.sub_le _ _)
  have hp := ordered_power_pair_bound a ha j hj
  have ht := ordered_term_bound a ha j hj
  have hc : ((Nat.factorial 12 / Nat.factorial j : ℕ) : ℤ) ≤ Nat.factorial 12 := by
    exact_mod_cast Nat.div_le_self (Nat.factorial 12) (Nat.factorial j)
  have hd := polynomialDen_size
  norm_num [Nat.factorial] at hc
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num at * <;> omega

theorem magnitude240_fits_signed256 (z : ℤ) (h : |z| < (2 : ℤ)^240) :
    -(2 : ℤ)^255 < z ∧ z < (2 : ℤ)^255 := by
  have hz := abs_lt.mp h
  norm_num at hz ⊢
  omega

theorem exact_training_trace_counts (w : TrainingWords) :
    (∑ plus : Bool, ∑ j : Fin 16384, (wordHistories w plus j).length) = 196608 ∧
    (∑ plus : Bool, ∑ j : Fin 16384, (wordHistories w plus j).length*17) = 3342336 := by
  simp only [wordHistories, branchHistories, List.length_ofFn, Finset.sum_const,
    Finset.card_univ, Fintype.card_fin, Fintype.card_bool, nsmul_eq_mul]
  norm_num

theorem remaining_resource_counts :
    2*16384 = (32768 : ℕ) ∧ 196608*16 = (3145728 : ℕ) ∧ 6*17 = (102 : ℕ) := by norm_num

theorem batch_sampleMean_expectation (k : ℤ) (c y plus : Bool) :
    (∫ w, sampleMean (fun s => sign (alignment c s)) (w plus) ∂batchMeasure k c y) =
      branchMean k c y plus := by
  have hm := measurePreserving_eval (fun b : Bool => branchMeasure k c y b) plus
  calc
    (∫ w, sampleMean (fun s => sign (alignment c s)) (w plus) ∂batchMeasure k c y) =
        ∫ u, sampleMean (fun s => sign (alignment c s)) u
          ∂(batchMeasure k c y).map (Function.eval plus) :=
      (integral_map hm.measurable.aemeasurable (measurable_of_finite _).aestronglyMeasurable).symm
    _ = ∫ u, sampleMean (fun s => sign (alignment c s)) u ∂branchMeasure k c y plus := by
      rw [batchMeasure, hm.map_eq]
    _ = branchMean k c y plus := sampleMean_expectation _ _

def trainingContrast (k : ℤ) (c y : Bool) (w : TrainingWords) : ℝ :=
  contrast (trainingObservations k c y false (w false)) (trainingObservations k c y true (w true))

theorem trainingContrast_expectation (k : ℤ) (c y : Bool) :
    (∫ w, trainingContrast k c y w ∂trainingMeasure) = branchMean k c y false-branchMean k c y true := by
  let F : OutputBatch → ℝ := fun w => contrast (outputObservations c (w false)) (outputObservations c (w true))
  have hi : (∫ w, trainingContrast k c y w ∂trainingMeasure) =
      ∫ u, F u ∂batchMeasure k c y := by
    calc
      (∫ w, trainingContrast k c y w ∂trainingMeasure) =
          ∫ u, F u ∂trainingMeasure.map (fun w => rawOutputs k c y (wordHistories w)) :=
        (integral_map (μ := trainingMeasure) (φ := fun w : TrainingWords => rawOutputs k c y (wordHistories w))
          (f := F) (measurable_of_finite _).aemeasurable
          (measurable_of_finite F).aestronglyMeasurable).symm
      _ = ∫ u, F u ∂batchMeasure k c y := by rw [training_product_to_outputs]
  rw [hi]
  simp only [F, contrast, output_mean_identity]
  rw [integral_sub Integrable.of_finite Integrable.of_finite,
    batch_sampleMean_expectation, batch_sampleMean_expectation]

def shuffledContrast (k : ℤ) (c y : Bool) (r : Bool × TrainingWords) : ℝ :=
  trainingContrast k c (if r.1 then y else !y) r.2

theorem shuffled_teacher_zero_mean_contrast (k : ℤ) (c y : Bool) :
    (∫ r, shuffledContrast k c y r
      ∂(PMF.uniformOfFintype Bool).toMeasure.prod trainingMeasure) = 0 := by
  rw [integral_prod _ Integrable.of_finite]
  simp only [shuffledContrast]
  rw [PMF.integral_eq_sum]
  norm_num [PMF.uniformOfFintype_apply, smul_eq_mul]
  rw [trainingContrast_expectation, trainingContrast_expectation]
  have h := shuffled_teacher_population_contrast k c y
  linarith

theorem shuffled_teacher_zero_mean_write (k : State) (i : Cell) (c y : Bool) :
    (∫ r : Bool × TrainingWords, decode (train k i c (if r.1 then y else !y) r.2 i)-decode (k i)
      ∂(PMF.uniformOfFintype Bool).toMeasure.prod trainingMeasure) = 0 := by
  have he : (fun r : Bool × TrainingWords => decode (train k i c (if r.1 then y else !y) r.2 i)-decode (k i)) =
      (fun r => -(1/8)*shuffledContrast (k i) c y r) := by
    funext r
    simp only [train, write_step, shuffledContrast, trainingContrast]
    ring
  rw [he, integral_const_mul, shuffled_teacher_zero_mean_contrast, mul_zero]

def predict (k : ℤ) (c : Bool) (w : Fin 6 → Innovation) : Bool := endpoint (k*signZ c) w

theorem prediction_product_law (k : ℤ) (c : Bool) :
    (stepProductMeasure 6).map (predict k c) = (trialLaw (k*signZ c) 6).toMeasure := by
  change (stepProductMeasure 6).map (replay (k*signZ c) true ∘ List.ofFn) = _
  rw [← Measure.map_map (measurable_of_countable _) (measurable_of_finite _), step_product_to_history,
    PMF.toMeasure_map (replay (k*signZ c) true) (historyLaw 6) (measurable_of_countable _), history_replay_law]

theorem predictionRisk_is_actual_readout (k : ℤ) (c tau : Bool) :
    (∫ w, loss (alignment tau c) (predict k c w) ∂stepProductMeasure 6) = predictionRisk k c tau := by
  rw [← integral_map (measurable_of_finite _).aemeasurable
    (measurable_of_finite (loss (alignment tau c))).aestronglyMeasurable, prediction_product_law]
  rfl

theorem selected_update_locality (k l : State) (i : Cell) (c y : Bool) (w : TrainingWords)
    (h : k i = l i) : train k i c y w i = train l i c y w i := by
  simp only [train, write_selected, h]

theorem incident_couplings_determine_parameter (d : ℝ) :
    2*(localCoupling d 0 2-localCoupling d 1 2) = d := by
  norm_num [localCoupling, Fin.ext_iff]
  ring

def selectedFourEdges (i : Cell) (v w : Cell × Fin 3) : Prop :=
  v.1 = i ∧ w.1 = i ∧
    (((v.2 = 0 ∧ w.2 = 2) ∨ (v.2 = 2 ∧ w.2 = 0)) ∨
      ((v.2 = 1 ∧ w.2 = 2) ∨ (v.2 = 2 ∧ w.2 = 1)))

theorem physical_write_support (k : State) (hk : Initial k) (i : Cell) (m p : Observations)
    (v w : Cell × Fin 3) (h : ¬ selectedFourEdges i v w) :
    primitiveCoupling (write k i m p) (update_physical k hk i m p) v w =
      primitiveCoupling k (fun j => (hk j).trans (by norm_num)) v w := by
  apply Subtype.ext
  change (primitiveCoupling _ _ v w : ℝ) = (primitiveCoupling _ _ v w : ℝ)
  simp only [primitiveCoupling_coe]
  rcases v with ⟨j,v⟩
  rcases w with ⟨l,w⟩
  by_cases hc : j = l
  · subst l
    simp only [↓reduceIte]
    by_cases hj : j = i
    · subst j
      simp only [selectedFourEdges, true_and] at h
      have h0 := not_or.mp h
      simp only [localCoupling, if_neg h0.1, if_neg h0.2]
    · rw [write_other _ _ _ _ _ hj]
  · simp [hc]

theorem ordered_prefix_zero (a : ℤ) : orderedPrefix a 0 = 0 := by simp [orderedPrefix]
theorem ordered_prefix_next (a : ℤ) (n : ℕ) :
    orderedPrefix a (n+1) = orderedPrefix a n + orderedTerm a n := by
  exact Finset.sum_range_succ _ _

theorem physical_oscillator_amplitude (b : Bool) : (oscillator b).amp = 1 := rfl

theorem opposite_teacher_label (c tau : Bool) :
    alignment (!tau) c = !(alignment tau c) := by cases c <;> cases tau <;> rfl

theorem four_write_locations (i : Cell) :
    Fintype.card {e : (Cell × Fin 3) × (Cell × Fin 3) // selectedFourEdges i e.1 e.2} = 4 := by
  letI : DecidablePred (fun e : (Cell × Fin 3) × (Cell × Fin 3) => selectedFourEdges i e.1 e.2) :=
    fun e => by unfold selectedFourEdges; infer_instance
  rw [Fintype.card_subtype]
  fin_cases i <;> decide

#check sh01_learning_probability
#check shuffled_teacher_zero_mean_write
#check excessive_step_positive_mass_failure

end
end Foundation.Rung0.BoundedLocalAssociationLearning
