/-
Rung 0 (a substrate design, stated over the phase-reduced ring; DESIGN 11.205 (a) step 3; atlas (f) item 7(b)) — THE
CHIRAL RING: A RING OF PHASE UNITS EACH DRIVEN BY ITS PREDECESSOR ALONE CARRIES ITS WINDING AROUND AT g sin ψ, WITH
NO UNIT OF ITS OWN FREQUENCY; THE SAME RING DRIVEN BOTH WAYS HOLDS THE WINDING STILL. ALONG THE DIRECTED FLOW
W = −Σ cos(φ_{i−1} − φ_i) FALLS AT (g/2) Σ (sin u_i − sin u_{i−1})², SO THE RING ENDS ROTATING RIGIDLY. THE WINDING
q IS STABLE IFF g cos(2πq/n) > 0, AND CIRCULATION AND STABILITY SHARE THE GAIN: (g sin ψ)² + (g cos ψ)² = g².

WHY. DESIGN 11.205 (a): one thermal unit cannot keep the organism's phase schedule (its phase diffuses at TEMP/r²), so
the pacemaker must have mass: a locked cluster, or a ring whose wave goes round. Michael's north star names the self
as a chiral circulating loop. The atlas's new-territory item 7(b) asks whether a directed ring of phase units has a
stable travelling orbit. `CycleWinding` treats the reciprocal case (twisted states of the gradient ring, stable where
the cosine is positive). `NonreciprocalFlow` shows a directed field has no scalar potential. This file gives the
directed ring's own Lyapunov function, in the phase differences, and the twisted state's circulation.

THE MODEL. `n` units on a ring, indexed by `ZMod n` (`n ≠ 0`), with phases `φ i`. In the DIRECTED ring each unit is
driven by its predecessor only: `φ̇_i = ω + g sin(φ_{i−1} − φ_i)`. In the RECIPROCAL ring by both neighbours with the
same gain: `φ̇_i = ω + g (sin(φ_{i−1} − φ_i) + sin(φ_{i+1} − φ_i))`. The phase difference at `i` is
`u_i = φ_{i−1} − φ_i`. The twisted state with winding `q ∈ ℤ` is `φ_i = θ − ψ · val(i)`, `ψ = 2πq/n`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `twist_pred`, `twist_succ`: in the twisted state every difference has `sin u_i = sin ψ` (the seam at `i = 0` closes
  by a whole number of turns), and `sin(φ_{i+1} − φ_i) = −sin ψ`.
* `directed_twist`, `directed_wave` (THE CIRCULATION): in the directed ring every unit of the twisted state turns at
  `Ω = ω + g sin ψ`, so `φ_i(t) = θ − ψ val(i)` with `θ = Ωt` solves the flow exactly: a travelling wave.
  `directed_wave_still_frame`: with `ω = 0` the wave still turns at `g sin ψ`: circulation from chirality alone.
* `reciprocal_twist`, `reciprocal_wave` (THE STILL WINDING): in the reciprocal ring the two neighbours' pulls cancel,
  every unit turns at `ω`, and with `ω = 0` the twisted state is a fixed point: the winding is held, not carried.
* `diff_sum_zero`: the differences of any ring state sum to zero (the winding is a whole number of turns).
* `cyclic_sum_by_parts`: for any `s`, `Σ s_i (s_{i−1} − s_i) = −½ Σ (s_i − s_{i−1})²`.
* `directed_diff`: along the directed flow `u̇_i = g (sin u_{i−1} − sin u_i)`.
* `directed_lyapunov` (THE RING'S LYAPUNOV FUNCTION): along any trajectory of the directed flow,
  `d/dt (−Σ cos u_i) = −(g/2) Σ (sin u_i − sin u_{i−1})²`. `directed_lyapunov_nonpos`: for `g ≥ 0` it never rises.
* `rigid_iff`, `stationary_iff_rigid` (WHERE IT STOPS FALLING): for `g ≠ 0` the derivative is zero iff every
  `sin u_i` is equal, and then (`rigid_rotation`) every unit turns at the same frequency `ω + g sin u`: the ring rotates
  rigidly.
* `twist_jacobian`: at the twisted state the difference flow's derivative along `δ` is `g cos ψ (δ_{i−1} − δ_i)`.
* `linear_energy_deriv`, `linear_contracts_iff` (THE STABILITY): along the linearized flow
  `δ̇_i = c (δ_{i−1} − δ_i)`, `d/dt Σ δ_i² = −c Σ (δ_i − δ_{i−1})²`; the energy never rises along any trajectory iff
  `c ≥ 0`, with `c = g cos ψ`.
* `twist_stable_of_small_winding`: `4|q| < n` gives `cos(2πq/n) > 0`.
* `circulation_stability_circle` (THE TRADE): `(g sin ψ)² + (g cos ψ)² = g²`.
* `five_units_circulate`: five units with one winding circulate (`sin(2π/5) > 0`) and are stable (`cos(2π/5) > 0`);
  `four_units_marginal`: four units with one winding have `cos(π/2) = 0`.

SCOPE (what is NOT shown): the units are phase-reduced (their amplitudes are fixed; the substrate's units are
Stuart-Landau, and their amplitude dynamics are outside the model); noise is outside the model (the ring's global phase
has mass `n`, so it diffuses at `D/n` as a locked cluster does, but its shape modes relax at only
`c (1 − cos(2π/n))` and their jitter is not bounded here); the linear statement is about the linearization, and the
nonlinear statement is the Lyapunov identity (no basin of attraction is computed); heterogeneous gains or frequencies,
couplings beyond the nearest predecessor, and the ring's use as the organism's clock are outside the model.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ChiralRing

open Foundation.Meta Finset

variable {n : ℕ} [NeZero n]

/-- The directed ring's phase field: each unit is driven by its predecessor only. -/
noncomputable def directed (ω g : ℝ) (φ : ZMod n → ℝ) (i : ZMod n) : ℝ :=
  ω + g * Real.sin (φ (i - 1) - φ i)

/-- The reciprocal ring's phase field: each unit is driven by both neighbours with the same gain. -/
noncomputable def reciprocal (ω g : ℝ) (φ : ZMod n → ℝ) (i : ZMod n) : ℝ :=
  ω + g * (Real.sin (φ (i - 1) - φ i) + Real.sin (φ (i + 1) - φ i))

/-- The phase difference at `i`: `u_i = φ_{i−1} − φ_i`. -/
def diff (φ : ZMod n → ℝ) (i : ZMod n) : ℝ := φ (i - 1) - φ i

/-- The lag of the twisted state with winding `q` on `n` units: `ψ = 2πq/n`. -/
noncomputable def lag (n : ℕ) (q : ℤ) : ℝ := 2 * Real.pi * q / n

/-- The twisted state with winding `q`: unit `i` lags the ring's origin by `ψ · val(i)`. -/
noncomputable def twist (q : ℤ) (θ : ℝ) (i : ZMod n) : ℝ := θ - lag n q * (i.val : ℝ)

/-- The directed ring's Lyapunov function, in the phase differences: `W = −Σ cos u_i`. -/
noncomputable def ringEnergy (φ : ZMod n → ℝ) : ℝ := -∑ i, Real.cos (diff φ i)

lemma val_sub_one (i : ZMod n) : ∃ k : ℤ, ((i.val : ℤ) - ((i - 1).val : ℤ)) = 1 + n * k := by
  have h : ((((i - 1).val : ℤ)) : ZMod n) = (((i.val : ℤ) - 1 : ℤ) : ZMod n) := by
    push_cast
    simp
  obtain ⟨k, hk⟩ := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ _).mp h
  exact ⟨k, by linarith⟩

lemma val_add_one (i : ZMod n) : ∃ k : ℤ, (((i + 1).val : ℤ) - (i.val : ℤ)) = 1 + n * k := by
  obtain ⟨k, hk⟩ := val_sub_one (i + 1)
  simp only [add_sub_cancel_right] at hk
  exact ⟨k, hk⟩

/-- In the twisted state each difference is the lag up to whole turns (the seam at `i = 0` included). -/
theorem twist_pred (q : ℤ) (θ : ℝ) (i : ZMod n) :
    Real.sin (twist q θ (i - 1) - twist q θ i) = Real.sin (lag n q) := by
  obtain ⟨k, hk⟩ := val_sub_one i
  have hk' : ((i.val : ℝ) - ((i - 1).val : ℝ)) = 1 + (n : ℝ) * (k : ℝ) := by exact_mod_cast hk
  have hn : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  have : twist q θ (i - 1) - twist q θ i = lag n q + ((q * k : ℤ) : ℝ) * (2 * Real.pi) := by
    unfold twist lag
    have e : θ - 2 * Real.pi * q / n * ((i - 1).val : ℝ) - (θ - 2 * Real.pi * q / n * (i.val : ℝ))
        = 2 * Real.pi * q / n * ((i.val : ℝ) - ((i - 1).val : ℝ)) := by ring
    rw [e, hk']
    push_cast
    field_simp
  rw [this, Real.sin_add_int_mul_two_pi]

/-- In the twisted state the successor's difference is minus the lag (up to whole turns). -/
theorem twist_succ (q : ℤ) (θ : ℝ) (i : ZMod n) :
    Real.sin (twist q θ (i + 1) - twist q θ i) = -Real.sin (lag n q) := by
  have h := twist_pred (n := n) q θ (i + 1)
  simp only [add_sub_cancel_right] at h
  rw [← h, ← Real.sin_neg]
  ring_nf

/-- THE CIRCULATION: in the directed ring every unit of the twisted state turns at `ω + g sin ψ`. -/
theorem directed_twist (ω g : ℝ) (q : ℤ) (θ : ℝ) (i : ZMod n) :
    directed ω g (twist q θ) i = ω + g * Real.sin (lag n q) := by
  unfold directed
  rw [twist_pred]

/-- The twisted state turning at `Ω = ω + g sin ψ` is an exact solution of the directed flow: a travelling wave. -/
theorem directed_wave (ω g : ℝ) (q : ℤ) (t : ℝ) (i : ZMod n) :
    HasDerivAt (fun s => twist q ((ω + g * Real.sin (lag n q)) * s) i)
      (directed ω g (twist q ((ω + g * Real.sin (lag n q)) * t)) i) t := by
  rw [directed_twist]
  unfold twist
  have := ((hasDerivAt_id t).const_mul (ω + g * Real.sin (lag n q))).sub_const (lag n q * (i.val : ℝ))
  simpa using this

/-- With no unit of its own frequency (`ω = 0`) the directed ring's wave still turns, at `g sin ψ`: circulation from
chirality alone. -/
theorem directed_wave_still_frame (g : ℝ) (q : ℤ) (θ : ℝ) (i : ZMod n) :
    directed 0 g (twist q θ) i = g * Real.sin (lag n q) := by
  rw [directed_twist, zero_add]

/-- THE STILL WINDING: in the reciprocal ring the neighbours' pulls cancel and every unit turns at `ω`. -/
theorem reciprocal_twist (ω g : ℝ) (q : ℤ) (θ : ℝ) (i : ZMod n) :
    reciprocal ω g (twist q θ) i = ω := by
  unfold reciprocal
  rw [twist_pred, twist_succ]
  ring

/-- With `ω = 0` the reciprocal ring's twisted state is a fixed point: the winding is held, not carried. -/
theorem reciprocal_wave (g : ℝ) (q : ℤ) (θ : ℝ) (i : ZMod n) :
    reciprocal 0 g (twist q θ) i = 0 :=
  reciprocal_twist 0 g q θ i

/-- Summing over the ring is unchanged by a shift of one place. -/
lemma sum_shift (f : ZMod n → ℝ) : ∑ i, f (i - 1) = ∑ i, f i :=
  Fintype.sum_equiv (Equiv.subRight (1 : ZMod n)) (fun i => f (i - 1)) f (fun _ => rfl)

/-- The differences of any ring state sum to zero. -/
theorem diff_sum_zero (φ : ZMod n → ℝ) : ∑ i, diff φ i = 0 := by
  unfold diff
  rw [Finset.sum_sub_distrib, sum_shift φ, sub_self]

/-- Summation by parts on the ring: `Σ s_i (s_{i−1} − s_i) = −½ Σ (s_i − s_{i−1})²`. -/
theorem cyclic_sum_by_parts (s : ZMod n → ℝ) :
    ∑ i, s i * (s (i - 1) - s i) = -(1 / 2) * ∑ i, (s i - s (i - 1)) ^ 2 := by
  have e : ∀ i, s i * (s (i - 1) - s i)
      = -(1 / 2) * (s i - s (i - 1)) ^ 2 + (1 / 2) * (s (i - 1) ^ 2 - s i ^ 2) := fun i => by ring
  simp_rw [e]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, Finset.sum_sub_distrib,
    sum_shift (fun i => s i ^ 2)]
  ring

omit [NeZero n] in
/-- Along the directed flow the differences obey `u̇_i = g (sin u_{i−1} − sin u_i)`. -/
theorem directed_diff (ω g : ℝ) (φ : ZMod n → ℝ) (i : ZMod n) :
    directed ω g φ (i - 1) - directed ω g φ i = g * (Real.sin (diff φ (i - 1)) - Real.sin (diff φ i)) := by
  unfold directed diff
  ring

/-- THE RING'S LYAPUNOV FUNCTION: along any trajectory of the directed flow,
`d/dt (−Σ cos u_i) = −(g/2) Σ (sin u_i − sin u_{i−1})²`. -/
theorem directed_lyapunov (ω g : ℝ) (φ : ℝ → ZMod n → ℝ) (t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (directed ω g (φ t) i) t) :
    HasDerivAt (fun s => ringEnergy (φ s))
      (-(g / 2) * ∑ i, (Real.sin (diff (φ t) i) - Real.sin (diff (φ t) (i - 1))) ^ 2) t := by
  have hu : ∀ i, HasDerivAt (fun s => diff (φ s) i)
      (g * (Real.sin (diff (φ t) (i - 1)) - Real.sin (diff (φ t) i))) t := by
    intro i
    rw [← directed_diff ω g (φ t) i]
    exact (hφ (i - 1)).sub (hφ i)
  have hc : ∀ i ∈ (Finset.univ : Finset (ZMod n)), HasDerivAt (fun s => Real.cos (diff (φ s) i))
      (-Real.sin (diff (φ t) i) * (g * (Real.sin (diff (φ t) (i - 1)) - Real.sin (diff (φ t) i)))) t := by
    intro i _
    exact (hu i).cos
  have hsum := (HasDerivAt.fun_sum hc).neg
  unfold ringEnergy
  convert hsum using 1
  have key : ∑ i, Real.sin (diff (φ t) i) * (Real.sin (diff (φ t) (i - 1)) - Real.sin (diff (φ t) i))
      = -(1 / 2) * ∑ i, (Real.sin (diff (φ t) i) - Real.sin (diff (φ t) (i - 1))) ^ 2 :=
    cyclic_sum_by_parts (fun i => Real.sin (diff (φ t) i))
  have e : ∀ i, -(-Real.sin (diff (φ t) i) * (g * (Real.sin (diff (φ t) (i - 1)) - Real.sin (diff (φ t) i))))
      = g * (Real.sin (diff (φ t) i) * (Real.sin (diff (φ t) (i - 1)) - Real.sin (diff (φ t) i))) := fun i => by ring
  rw [← Finset.sum_neg_distrib]
  simp_rw [e]
  rw [← Finset.mul_sum, key]
  ring

/-- For `g ≥ 0` the ring's Lyapunov function never rises along the directed flow. -/
theorem directed_lyapunov_nonpos {g : ℝ} (hg : 0 ≤ g) (φ : ZMod n → ℝ) :
    -(g / 2) * ∑ i, (Real.sin (diff φ i) - Real.sin (diff φ (i - 1))) ^ 2 ≤ 0 := by
  have : 0 ≤ ∑ i, (Real.sin (diff φ i) - Real.sin (diff φ (i - 1))) ^ 2 :=
    Finset.sum_nonneg (fun i _ => sq_nonneg _)
  nlinarith

/-- A sum of squared steps around the ring is zero iff the values are all equal. -/
theorem rigid_iff (s : ZMod n → ℝ) :
    ∑ i, (s i - s (i - 1)) ^ 2 = 0 ↔ ∀ i, s i = s 0 := by
  constructor
  · intro h
    have hz := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (s i - s (i - 1)))).mp h
    have step : ∀ i, s i = s (i - 1) := fun i => by
      have := hz i (Finset.mem_univ i)
      nlinarith [sq_nonneg (s i - s (i - 1)), pow_eq_zero_iff (n := 2) (two_ne_zero) |>.mp this]
    have hk : ∀ k : ℕ, s (k : ZMod n) = s 0 := by
      intro k
      induction k with
      | zero => simp
      | succ k ih =>
        rw [step ((k + 1 : ℕ) : ZMod n)]
        push_cast
        simpa using ih
    intro i
    rw [← ZMod.natCast_zmod_val i]
    exact hk i.val
  · intro h
    refine Finset.sum_eq_zero (fun i _ => ?_)
    rw [h i, h (i - 1), sub_self]
    ring

/-- WHERE IT STOPS FALLING: for `g ≠ 0` the Lyapunov derivative is zero iff every `sin u_i` is equal. -/
theorem stationary_iff_rigid {g : ℝ} (hg : g ≠ 0) (φ : ZMod n → ℝ) :
    -(g / 2) * ∑ i, (Real.sin (diff φ i) - Real.sin (diff φ (i - 1))) ^ 2 = 0 ↔
      ∀ i, Real.sin (diff φ i) = Real.sin (diff φ 0) := by
  rw [mul_eq_zero, or_iff_right (by
    intro h
    apply hg
    linarith)]
  exact rigid_iff (fun i => Real.sin (diff φ i))

omit [NeZero n] in
/-- When every `sin u_i` equals `σ`, every unit turns at `ω + g σ`: the ring rotates rigidly. -/
theorem rigid_rotation (ω g σ : ℝ) (φ : ZMod n → ℝ) (h : ∀ i, Real.sin (diff φ i) = σ) (i : ZMod n) :
    directed ω g φ i = ω + g * σ := by
  have := h i
  unfold diff at this
  unfold directed
  rw [this]

omit [NeZero n] in
/-- At the twisted state (every difference `ψ`) the difference flow's derivative along `δ` is `g cos ψ (δ_{i−1} − δ_i)`. -/
theorem twist_jacobian (g ψ : ℝ) (δ : ZMod n → ℝ) (i : ZMod n) :
    HasDerivAt (fun ε => g * (Real.sin (ψ + ε * δ (i - 1)) - Real.sin (ψ + ε * δ i)))
      (g * Real.cos ψ * (δ (i - 1) - δ i)) 0 := by
  have h1 : HasDerivAt (fun ε => ψ + ε * δ (i - 1)) (δ (i - 1)) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).mul_const (δ (i - 1))).const_add ψ
  have h2 : HasDerivAt (fun ε => ψ + ε * δ i) (δ i) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).mul_const (δ i)).const_add ψ
  have := ((h1.sin).sub (h2.sin)).const_mul g
  convert this using 1
  simp
  ring

/-- Along the linearized flow `δ̇_i = c (δ_{i−1} − δ_i)`, `d/dt Σ δ_i² = −c Σ (δ_i − δ_{i−1})²`. -/
theorem linear_energy_deriv (c : ℝ) (δ : ℝ → ZMod n → ℝ) (t : ℝ)
    (hδ : ∀ i, HasDerivAt (fun s => δ s i) (c * (δ t (i - 1) - δ t i)) t) :
    HasDerivAt (fun s => ∑ i, δ s i ^ 2) (-c * ∑ i, (δ t i - δ t (i - 1)) ^ 2) t := by
  have hc : ∀ i ∈ (Finset.univ : Finset (ZMod n)), HasDerivAt (fun s => δ s i ^ 2)
      (2 * δ t i * (c * (δ t (i - 1) - δ t i))) t := by
    intro i _
    convert (hδ i).fun_pow 2 using 1
    norm_num
  convert HasDerivAt.fun_sum hc using 1
  have := cyclic_sum_by_parts (δ t)
  calc -c * ∑ i, (δ t i - δ t (i - 1)) ^ 2 = 2 * c * ∑ i, δ t i * (δ t (i - 1) - δ t i) := by
        rw [this]; ring
    _ = ∑ i, 2 * δ t i * (c * (δ t (i - 1) - δ t i)) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl (fun i _ => ?_)
        ring

/-- THE STABILITY: the linearized energy never rises, whatever the state, iff `c ≥ 0`. (For `c < 0` a state with two
unequal neighbours makes it rise.) -/
theorem linear_contracts_iff (c : ℝ) (hn : 2 ≤ n) :
    (∀ x : ZMod n → ℝ, -c * ∑ i, (x i - x (i - 1)) ^ 2 ≤ 0) ↔ 0 ≤ c := by
  constructor
  · intro h
    by_contra hc
    have hc : c < 0 := not_le.mp hc
    let x : ZMod n → ℝ := fun i => if i = 0 then 1 else 0
    have hpos : 0 < ∑ i, (x i - x (i - 1)) ^ 2 := by
      have h1 : (1 : ZMod n) ≠ 0 := by
        haveI : Fact (1 < n) := ⟨by omega⟩
        exact one_ne_zero
      have hterm : 0 < (x 1 - x (1 - 1)) ^ 2 := by
        simp [x, h1]
      exact lt_of_lt_of_le hterm
        (Finset.single_le_sum (f := fun i => (x i - x (i - 1)) ^ 2) (fun i _ => sq_nonneg _) (Finset.mem_univ 1))
    have := h x
    nlinarith
  · intro hc x
    have : 0 ≤ ∑ i, (x i - x (i - 1)) ^ 2 := Finset.sum_nonneg (fun i _ => sq_nonneg _)
    nlinarith

omit [NeZero n] in
/-- Small windings are stable: `4|q| < n` gives `cos(2πq/n) > 0`. -/
theorem twist_stable_of_small_winding (q : ℤ) (h : 4 * |q| < n) : 0 < Real.cos (lag n q) := by
  apply Real.cos_pos_of_mem_Ioo
  have hn : (0 : ℝ) < n := by
    have : (0 : ℤ) < n := lt_of_le_of_lt (by positivity) h
    exact_mod_cast this
  have hq : 4 * |(q : ℝ)| < n := by exact_mod_cast h
  have hpi := Real.pi_pos
  have habs : |lag n q| < Real.pi / 2 := by
    unfold lag
    rw [abs_div, abs_mul, abs_mul, abs_of_pos hn, abs_of_pos (by norm_num : (0 : ℝ) < 2), abs_of_pos hpi,
      div_lt_iff₀ hn]
    nlinarith
  constructor <;> linarith [neg_abs_le (lag n q), le_abs_self (lag n q)]

/-- THE TRADE: circulation `g sin ψ` and stability `g cos ψ` share the gain, `(g sin ψ)² + (g cos ψ)² = g²`. -/
theorem circulation_stability_circle (g ψ : ℝ) :
    (g * Real.sin ψ) ^ 2 + (g * Real.cos ψ) ^ 2 = g ^ 2 := by
  have := Real.sin_sq_add_cos_sq ψ
  nlinarith [this]

/-- Five units with one winding circulate and are stable: `sin(2π/5) > 0` and `cos(2π/5) > 0`. -/
theorem five_units_circulate : 0 < Real.sin (lag 5 1) ∧ 0 < Real.cos (lag 5 1) := by
  constructor
  · apply Real.sin_pos_of_pos_of_lt_pi
    · unfold lag; positivity
    · unfold lag; push_cast; linarith [Real.pi_pos]
  · exact twist_stable_of_small_winding (n := 5) 1 (by norm_num)

/-- Four units with one winding are marginal: `cos(2π/4) = 0`. -/
theorem four_units_marginal : Real.cos (lag 4 1) = 0 := by
  unfold lag
  have : 2 * Real.pi * ((1 : ℤ) : ℝ) / ((4 : ℕ) : ℝ) = Real.pi / 2 := by push_cast; ring
  rw [this, Real.cos_pi_div_two]

def node_directed_twist : NodeMeta :=
  { decl := ``directed_twist, rung := 0, kind := .proven, root := .unrooted,
    title := "THE CIRCULATION: in a ring of phase units each driven by its predecessor alone (phi_i' = omega + g sin(phi_(i-1) - phi_i)), every unit of the twisted state with winding q turns at omega + g sin(2 pi q/n)",
    paper := "ChiralRing.lean; v15/DESIGN.md 11.205 (a)" }

def node_directed_wave : NodeMeta :=
  { decl := ``directed_wave, rung := 0, kind := .proven, root := .unrooted,
    title := "The twisted state turning at omega + g sin(2 pi q/n) solves the directed ring's flow exactly: a travelling wave",
    paper := "ChiralRing.lean" }

def node_directed_wave_still_frame : NodeMeta :=
  { decl := ``directed_wave_still_frame, rung := 0, kind := .proven, root := .unrooted,
    title := "Circulation from chirality alone: with no unit of its own frequency the directed ring's wave still turns, at g sin(2 pi q/n)",
    paper := "ChiralRing.lean" }

def node_reciprocal_twist : NodeMeta :=
  { decl := ``reciprocal_twist, rung := 0, kind := .proven, root := .unrooted,
    title := "THE STILL WINDING: in the ring driven both ways with equal gain the neighbours' pulls on the twisted state cancel; every unit turns at omega, and the winding is held, not carried",
    paper := "ChiralRing.lean" }

def node_cyclic_sum_by_parts : NodeMeta :=
  { decl := ``cyclic_sum_by_parts, rung := 0, kind := .proven, root := .mathematics,
    title := "Summation by parts on a ring: sum_i s_i (s_(i-1) - s_i) = -(1/2) sum_i (s_i - s_(i-1))^2",
    paper := "ChiralRing.lean" }

def node_directed_lyapunov : NodeMeta :=
  { decl := ``directed_lyapunov, rung := 0, kind := .proven, root := .unrooted,
    title := "THE RING'S LYAPUNOV FUNCTION: along any trajectory of the directed ring, d/dt(-sum cos u_i) = -(g/2) sum (sin u_i - sin u_(i-1))^2, u_i = phi_(i-1) - phi_i",
    paper := "ChiralRing.lean; v15/DESIGN.md 11.205 (a)" }

def node_stationary_iff_rigid : NodeMeta :=
  { decl := ``stationary_iff_rigid, rung := 0, kind := .proven, root := .unrooted,
    title := "Where the ring's Lyapunov function stops falling (g /= 0): exactly where every sin u_i is equal, so every unit turns at the same frequency (rigid rotation)",
    paper := "ChiralRing.lean" }

def node_twist_jacobian : NodeMeta :=
  { decl := ``twist_jacobian, rung := 0, kind := .proven, root := .unrooted,
    title := "At the twisted state the directed ring's difference flow has derivative g cos(psi) (delta_(i-1) - delta_i) along delta",
    paper := "ChiralRing.lean" }

def node_linear_energy_deriv : NodeMeta :=
  { decl := ``linear_energy_deriv, rung := 0, kind := .proven, root := .mathematics,
    title := "Along delta_i' = c (delta_(i-1) - delta_i) on a ring, d/dt sum delta_i^2 = -c sum (delta_i - delta_(i-1))^2",
    paper := "ChiralRing.lean" }

def node_linear_contracts_iff : NodeMeta :=
  { decl := ``linear_contracts_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE STABILITY: on a ring of at least two units the linearized energy never rises, whatever the state, iff c = g cos(psi) >= 0",
    paper := "ChiralRing.lean; v15/DESIGN.md 11.205 (a)" }

def node_twist_stable_of_small_winding : NodeMeta :=
  { decl := ``twist_stable_of_small_winding, rung := 0, kind := .proven, root := .mathematics,
    title := "Small windings are stable: 4|q| < n gives cos(2 pi q/n) > 0",
    paper := "ChiralRing.lean" }

def node_circulation_stability_circle : NodeMeta :=
  { decl := ``circulation_stability_circle, rung := 0, kind := .proven, root := .mathematics,
    title := "THE TRADE: the ring's circulation g sin(psi) and its stability g cos(psi) share the gain: their squares sum to g^2",
    paper := "ChiralRing.lean; v15/DESIGN.md 11.205 (a)" }

def node_five_units_circulate : NodeMeta :=
  { decl := ``five_units_circulate, rung := 0, kind := .proven, root := .mathematics,
    title := "Five units with one winding circulate and are stable (sin(2 pi/5) > 0, cos(2 pi/5) > 0); four are marginal (cos(pi/2) = 0)",
    paper := "ChiralRing.lean" }

end Foundation.Rung0.ChiralRing
