/-
Rung 0 (a toy model in mathematics over the phase-reduced ring; DESIGN 11.238 to 11.240) — THE SELF-WRITING RING: A
ONE-WAY RING OF PHASE UNITS WHOSE BONDS WRITE THEMSELVES BY THE HEBBIAN LAW K̇_i = η (cos u_i − K_i/r). ALONG EVERY
TRAJECTORY THE CAPITAL C = Σ (K_i cos u_i − K_i²/(2r)) RISES AT η Σ (cos u_i − K_i/r)² + ½ Σ (f_i − f_{i−1})², WITH
f_i = K_i sin u_i. THE RING HOLDS FLOWING STATES (LAG ψ, BONDS r cos ψ, EVERY UNIT TURNING AT ω + (r/2) sin 2ψ). A
FLOWING STATE IS A STRICT MAXIMUM OF THE CAPITAL TO SECOND ORDER IFF cos 2ψ > 0. ACROSS SETTLED STATES STORED CAPITAL
AND FLOW POWER TRADE: PER BOND p = 2c(r − 2c), SO ON THE STABLE BRANCH MORE STORED ORDER MEANS LESS FLOW, AND THE
POWER IS LARGEST AT THE EDGE OF STABILITY.

WHY. Michael's picture of life (2026-11-11): coupling that grows, a drive that keeps it moving, and a handedness that
holds it just past equilibrium. `ChiralRing` gives the one-way ring with a FIXED gain. `JointCoherenceAscent` gives the
ascent law for bonds that write themselves under a RECIPROCAL (gradient) phase flow. This file joins the two in the
smallest system that has all three ingredients, and asks one question that can fail: do stored order and the flow's
power rise together? The answer here is in two parts. At a fixed lag (the uniform path of one winding), as bonds
grow from zero toward their settled value, both rise (`corise`); off that path the power can fall for a while
(review, DESIGN 11.243). Across settled states they trade (`settled_trade`, `trade_antitone`).

THE MODEL. `n` units on a ring indexed by `ZMod n`, phases `φ i`, bonds `K i` (bond `i` runs from unit `i − 1` onto
unit `i`), `u_i = φ_{i−1} − φ_i` (`ChiralRing.diff`). Phases: `φ̇_i = ω + K_i sin u_i`. Bonds: `K̇_i = η (cos u_i −
K_i/r)`. The phase flow is one-way, so it is NOT the gradient of the capital in the phases.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `capital_ascent` (THE ASCENT): along any trajectory, `dC/dt = η Σ (cos u_i − K_i/r)² + ½ Σ (f_i − f_{i−1})²`. The
  second term comes from `ChiralRing.cyclic_sum_by_parts`: on a closed ring the one-way flow still climbs.
* `UniformAt`, `twist_uniform`, `halfTwist_uniform`: states whose every bond sees the lag `ψ` up to a sign `σ_i`
  (`sin u_i = σ_i sin ψ`, `cos u_i = σ_i cos ψ`). Twisted states have all signs `+1`; half-step states `φ_i = θ −
  (πj/n) val(i)` are uniform with a sign at the seam.
* `flowing_state`, `flowing_solution` (THE FLOWING STATE): with bonds `σ_i r cos ψ` the write is at rest and every
  unit turns at `ω + (r/2) sin 2ψ`; the twisted state turning at that rate solves the phase flow exactly.
* `capital_uniform`, `power_uniform`, `settled_capital`, `settled_power`, `settled_power_capital`: at a settled
  uniform state `C = (n r/2) cos²ψ`, `P = Σ f_i² = (n r²/4) sin²2ψ`, and `P = 2 r C sin²ψ`.
* `power_split`: `P = ½ Σ (f_i − f_{i−1})² + Σ f_i f_{i−1}` for any state.
* `flow_stability_budget`: `(2f/r)² + cos²2ψ = 1` with `f = (r/2) sin 2ψ`.
* `bondCapital_line_slope`, `first_order_cancels`, `bondCapital_line_deriv2`, `bondForm_eq`, `bondForm_neg_iff` (THE
  STABILITY RULE): along any line through a settled bond the capital's slope is `−f x`, which sums to zero over
  deviations that keep the winding; its second derivative is `bondForm = −(1/r)(y + r sin ψ x)² − r cos 2ψ x²`,
  negative for every nonzero deviation iff `cos 2ψ > 0` (for `r > 0`).
* `self_written_stable_of_small_winding`, `half_step_stable`: `8|q| < n` for twisted states (the fixed-gain ring
  needs only `4|q| < n`); `4|j| < n` for half-step states. `nine_units_flow`, `eight_units_edge`, `five_units_shed`,
  `five_units_half_step`: nine units hold one winding, eight sit on the edge, five shed it, and five hold a half step.
* `second_capital_ascent`, `unstable_witness`: the linearised flow climbs the second-order capital at
  `η Σ (sin ψ x_i + y_i/r)² + ½ Σ (δf_i − δf_{i−1})²`; when `cos 2ψ < 0` a deviation that keeps the winding has
  positive second-order capital.
* `capital_le_crystal`, `crystal`: `C ≤ n r/2`, reached by the state with no lag, whose power is zero.
* `power_edge`: `f² ≤ (r/2)²` with equality iff `cos 2ψ = 0`.
* `settled_trade`, `stable_iff_capital_above_quarter`, `trade_antitone` (THE TRADE): with `c = (r/2) cos²ψ` the
  capital per bond and `p = (r cos ψ sin ψ)²` the power per bond, `p = 2c(r − 2c)`; the stable branch is `c > r/4`,
  and there `p` falls as `c` rises.

SCOPE (what is NOT shown). This is a toy model in mathematics. It is not the organism and it is not a claim about
life. The write is passive: the flow does not feed it, so the loop "stored order raises captured work" is NOT closed
here, and across settled states the two trade. No noise, no amplitudes, equal natural frequencies. Not formalised:
that an odd number of negative bonds cannot be removed (the two classes of settled states); the linear rates; a
trajectory-level instability theorem (only the ascent identity and a witness); basins; where a shedding ring stops.
`power` is the squared pull summed over bonds, a name for the flow's size, not a thermodynamic work rate. Numbers for
rings of 5 to 16 at one setting are in DESIGN 11.239. No literature was searched and no novelty is claimed.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ChiralRing

namespace Foundation.Rung0.SelfWritingRing

open Foundation.Meta Finset
open Foundation.Rung0.ChiralRing

variable {n : ℕ} [NeZero n]

/-- The pull along bond `i` (from unit `i − 1` onto unit `i`): `f_i = K_i sin u_i`. -/
noncomputable def flow (K φ : ZMod n → ℝ) (i : ZMod n) : ℝ := K i * Real.sin (diff φ i)

/-- The write's rate on bond `i` per unit of `η`: agreement less the marginal holding cost, `cos u_i − K_i / r`. -/
noncomputable def writeGap (r : ℝ) (K φ : ZMod n → ℝ) (i : ZMod n) : ℝ := Real.cos (diff φ i) - K i / r

/-- The ring's free capital: strength times agreement less the holding cost, `Σ (K_i cos u_i − K_i² / (2r))`. -/
noncomputable def capital (r : ℝ) (K φ : ZMod n → ℝ) : ℝ :=
  ∑ i, (K i * Real.cos (diff φ i) - K i ^ 2 / (2 * r))

/-- The power drawn in the frame that turns at the natural frequency: `Σ f_i²`. -/
noncomputable def power (K φ : ZMod n → ℝ) : ℝ := ∑ i, flow K φ i ^ 2

/-- THE ASCENT ON A ONE-WAY RING: with each unit pulled by its predecessor alone, `φ̇_i = ω + K_i sin u_i`, and
each bond written by its own agreement, `K̇_i = η (cos u_i − K_i / r)`, the capital rises at
`η Σ (cos u_i − K_i / r)² + ½ Σ (f_i − f_{i−1})²`. The phase flow is not a gradient flow, and the capital rises
all the same. -/
theorem capital_ascent (ω η r : ℝ) (φ K : ℝ → ZMod n → ℝ) (t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (ω + flow (K t) (φ t) i) t)
    (hK : ∀ i, HasDerivAt (fun s => K s i) (η * writeGap r (K t) (φ t) i) t) :
    HasDerivAt (fun s => capital r (K s) (φ s))
      (η * ∑ i, writeGap r (K t) (φ t) i ^ 2
        + 1 / 2 * ∑ i, (flow (K t) (φ t) i - flow (K t) (φ t) (i - 1)) ^ 2) t := by
  have hu : ∀ i, HasDerivAt (fun s => diff (φ s) i)
      (flow (K t) (φ t) (i - 1) - flow (K t) (φ t) i) t := by
    intro i
    have h := (hφ (i - 1)).sub (hφ i)
    convert h using 1
    ring
  have hterm : ∀ i ∈ (Finset.univ : Finset (ZMod n)),
      HasDerivAt (fun s => K s i * Real.cos (diff (φ s) i) - K s i ^ 2 / (2 * r))
        (η * writeGap r (K t) (φ t) i ^ 2
          - flow (K t) (φ t) i * (flow (K t) (φ t) (i - 1) - flow (K t) (φ t) i)) t := by
    intro i _
    have h1 := (hK i).mul (hu i).cos
    have h2 := ((hK i).fun_pow 2).div_const (2 * r)
    convert h1.sub h2 using 1
    unfold writeGap flow
    by_cases hr : r = 0
    · subst hr; simp; ring
    · field_simp
      ring
  unfold capital
  convert HasDerivAt.fun_sum hterm using 1
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, cyclic_sum_by_parts (flow (K t) (φ t))]
  ring

/-- A state is uniform at lag `ψ` up to signs when every difference has the lag's sine and cosine times a sign
`σ_i = ±1`. With every sign `+1` it is a twisted state; a bond with sign `−1` sits half a turn away. -/
def UniformAt (σ : ZMod n → ℝ) (ψ : ℝ) (φ : ZMod n → ℝ) : Prop :=
  ∀ i, σ i ^ 2 = 1 ∧ Real.sin (diff φ i) = σ i * Real.sin ψ ∧ Real.cos (diff φ i) = σ i * Real.cos ψ

/-- In the twisted state each difference's cosine is the lag's (the seam at `i = 0` included). -/
theorem twist_pred_cos (q : ℤ) (θ : ℝ) (i : ZMod n) :
    Real.cos (diff (twist q θ) i) = Real.cos (lag n q) := by
  obtain ⟨k, hk⟩ := val_sub_one i
  have hk' : ((i.val : ℝ) - ((i - 1).val : ℝ)) = 1 + (n : ℝ) * (k : ℝ) := by exact_mod_cast hk
  have hn : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  have : diff (twist q θ) i = lag n q + ((q * k : ℤ) : ℝ) * (2 * Real.pi) := by
    unfold diff twist lag
    have e : θ - 2 * Real.pi * q / n * ((i - 1).val : ℝ) - (θ - 2 * Real.pi * q / n * (i.val : ℝ))
        = 2 * Real.pi * q / n * ((i.val : ℝ) - ((i - 1).val : ℝ)) := by ring
    rw [e, hk']
    push_cast
    field_simp
  rw [this, Real.cos_add_int_mul_two_pi]

/-- The twisted state of winding `q` is uniform at the lag `2πq/n` with every sign `+1`. -/
theorem twist_uniform (q : ℤ) (θ : ℝ) : UniformAt (fun _ => 1) (lag n q) (twist (n := n) q θ) :=
  fun i => ⟨one_pow 2, by rw [one_mul]; exact twist_pred q θ i, by rw [one_mul]; exact twist_pred_cos q θ i⟩

omit [NeZero n] in
/-- THE FLOWING STATE: at a uniform lag `ψ` with every bond at `± r cos ψ` (its own sign) the write is at rest and
every unit turns at `ω + (r/2) sin 2ψ`. -/
theorem flowing_state {r : ℝ} (hr : r ≠ 0) (ω ψ : ℝ) {σ φ : ZMod n → ℝ} (h : UniformAt σ ψ φ) (i : ZMod n) :
    writeGap r (fun i => σ i * (r * Real.cos ψ)) φ i = 0 ∧
      ω + flow (fun i => σ i * (r * Real.cos ψ)) φ i = ω + r / 2 * Real.sin (2 * ψ) := by
  obtain ⟨h1, h2, h3⟩ := h i
  constructor
  · unfold writeGap
    rw [h3]
    field_simp
    ring
  · unfold flow
    rw [h2, Real.sin_two_mul]
    linear_combination (r * Real.cos ψ * Real.sin ψ) * h1

/-- The flowing state is an exact solution: the twisted state turning at `ω + (r/2) sin 2ψ` obeys the phase law
with the bonds held at `r cos ψ` (where the write is at rest, `flowing_state`). -/
theorem flowing_solution (ω r : ℝ) (q : ℤ) (θ t : ℝ) (i : ZMod n) :
    HasDerivAt (fun s => twist q (θ + (ω + r / 2 * Real.sin (2 * lag n q)) * s) i)
      (ω + flow (fun _ => r * Real.cos (lag n q))
        (twist q (θ + (ω + r / 2 * Real.sin (2 * lag n q)) * t)) i) t := by
  have e : flow (fun _ => r * Real.cos (lag n q)) (twist q (θ + (ω + r / 2 * Real.sin (2 * lag n q)) * t)) i
      = r / 2 * Real.sin (2 * lag n q) := by
    unfold flow
    rw [show diff (twist q (θ + (ω + r / 2 * Real.sin (2 * lag n q)) * t)) i
      = twist q (θ + (ω + r / 2 * Real.sin (2 * lag n q)) * t) (i - 1)
        - twist q (θ + (ω + r / 2 * Real.sin (2 * lag n q)) * t) i from rfl, twist_pred, Real.sin_two_mul]
    ring
  rw [e]
  unfold twist
  have h := (((hasDerivAt_id t).const_mul (ω + r / 2 * Real.sin (2 * lag n q))).const_add θ).sub_const
    (lag n q * (i.val : ℝ))
  simpa using h

/-- Capital of a uniform state with bonds of one size `K` (each with its sign): `n (K cos ψ − K² / (2r))`. -/
theorem capital_uniform (r K ψ : ℝ) {σ φ : ZMod n → ℝ} (h : UniformAt σ ψ φ) :
    capital r (fun i => σ i * K) φ = n * (K * Real.cos ψ - K ^ 2 / (2 * r)) := by
  have e : ∀ i, σ i * K * Real.cos (diff φ i) - (σ i * K) ^ 2 / (2 * r)
      = K * Real.cos ψ - K ^ 2 / (2 * r) := by
    intro i
    obtain ⟨h1, -, h3⟩ := h i
    rw [h3]
    linear_combination (K * Real.cos ψ - K ^ 2 / (2 * r)) * h1
  exact (Finset.sum_congr rfl (fun i _ => e i)).trans
    (by rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul])

/-- Power drawn by a uniform state with bonds of one size `K`: `n (K sin ψ)²`. -/
theorem power_uniform (K ψ : ℝ) {σ φ : ZMod n → ℝ} (h : UniformAt σ ψ φ) :
    power (fun i => σ i * K) φ = n * (K * Real.sin ψ) ^ 2 := by
  have e : ∀ i, (σ i * K * Real.sin (diff φ i)) ^ 2 = (K * Real.sin ψ) ^ 2 := by
    intro i
    obtain ⟨h1, h2, -⟩ := h i
    rw [h2]
    linear_combination (K * Real.sin ψ) ^ 2 * (σ i ^ 2 + 1) * h1
  exact (Finset.sum_congr rfl (fun i _ => e i)).trans
    (by rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul])

/-- The settled flowing state stores `(n r / 2) cos² ψ`. -/
theorem settled_capital {r : ℝ} (hr : r ≠ 0) (ψ : ℝ) {σ φ : ZMod n → ℝ} (h : UniformAt σ ψ φ) :
    capital r (fun i => σ i * (r * Real.cos ψ)) φ = n * r / 2 * Real.cos ψ ^ 2 := by
  rw [capital_uniform r _ ψ h]
  field_simp
  ring

/-- The settled flowing state draws `(n r² / 4) sin² 2ψ`. -/
theorem settled_power (r ψ : ℝ) {σ φ : ZMod n → ℝ} (h : UniformAt σ ψ φ) :
    power (fun i => σ i * (r * Real.cos ψ)) φ = n * r ^ 2 / 4 * Real.sin (2 * ψ) ^ 2 := by
  rw [power_uniform _ ψ h, Real.sin_two_mul]
  ring

/-- STORED ORDER AND POWER IN ONE STATE: `P = 2 r C sin² ψ`. -/
theorem settled_power_capital {r : ℝ} (hr : r ≠ 0) (ψ : ℝ) {σ φ : ZMod n → ℝ} (h : UniformAt σ ψ φ) :
    power (fun i => σ i * (r * Real.cos ψ)) φ
      = 2 * r * capital r (fun i => σ i * (r * Real.cos ψ)) φ * Real.sin ψ ^ 2 := by
  rw [settled_capital hr ψ h, power_uniform _ ψ h]
  ring

/-- WHAT THE POWER IS MADE OF: `Σ f_i² = ½ Σ (f_i − f_{i−1})² + Σ f_i f_{i−1}`. The first part is the phase share
of the capital's rise (`capital_ascent`); the second is drawn even at rest in the turning frame. -/
theorem power_split (K φ : ZMod n → ℝ) :
    power K φ = 1 / 2 * ∑ i, (flow K φ i - flow K φ (i - 1)) ^ 2 + ∑ i, flow K φ i * flow K φ (i - 1) := by
  unfold power
  have e : ∀ i, (flow K φ i - flow K φ (i - 1)) ^ 2
      = flow K φ i ^ 2 + flow K φ (i - 1) ^ 2 - 2 * (flow K φ i * flow K φ (i - 1)) := fun i => by ring
  simp_rw [e]
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, sum_shift (fun i => flow K φ i ^ 2), ← Finset.mul_sum]
  ring

omit [NeZero n] in
/-- THE BUDGET: with `f = (r/2) sin 2ψ` the flow per bond, `(2f/r)² + cos² 2ψ = 1`. -/
theorem flow_stability_budget {r : ℝ} (hr : r ≠ 0) (ψ : ℝ) :
    (2 * (r / 2 * Real.sin (2 * ψ)) / r) ^ 2 + Real.cos (2 * ψ) ^ 2 = 1 := by
  have e : 2 * (r / 2 * Real.sin (2 * ψ)) / r = Real.sin (2 * ψ) := by field_simp
  rw [e]
  exact Real.sin_sq_add_cos_sq _

/-- The capital of one bond of strength `K` at difference `u`: `K cos u − K² / (2r)`. -/
noncomputable def bondCapital (r K u : ℝ) : ℝ := K * Real.cos u - K ^ 2 / (2 * r)

/-- The ring's capital is the sum of its bonds' capitals. -/
theorem capital_eq_sum_bondCapital (r : ℝ) (K φ : ZMod n → ℝ) :
    capital r K φ = ∑ i, bondCapital r (K i) (diff φ i) := rfl

/-- The second-order form of one bond's capital at the flowing state, for a change `x` of its lag and `y` of its
strength: `−(r cos² ψ) x² − 2 (sin ψ) x y − y² / r`. -/
noncomputable def bondForm (r ψ x y : ℝ) : ℝ :=
  -(r * Real.cos ψ ^ 2) * x ^ 2 - 2 * Real.sin ψ * x * y - y ^ 2 / r

/-- One bond's capital along the line `(ψ + s x, r cos ψ + s y)`: its slope at every `s`. -/
theorem bondCapital_line_deriv (r ψ x y s : ℝ) :
    HasDerivAt (fun s => bondCapital r (r * Real.cos ψ + s * y) (ψ + s * x))
      (y * Real.cos (ψ + s * x) - (r * Real.cos ψ + s * y) * (Real.sin (ψ + s * x) * x)
        - (r * Real.cos ψ + s * y) * y / r) s := by
  have hK : HasDerivAt (fun s : ℝ => r * Real.cos ψ + s * y) y s := by
    simpa using ((hasDerivAt_id s).mul_const y).const_add (r * Real.cos ψ)
  have hu : HasDerivAt (fun s : ℝ => ψ + s * x) x s := by
    simpa using ((hasDerivAt_id s).mul_const x).const_add ψ
  have h1 := hK.mul hu.cos
  have h2 := (hK.fun_pow 2).div_const (2 * r)
  unfold bondCapital
  convert h1.sub h2 using 1
  by_cases hr : r = 0
  · subst hr; simp; ring
  · field_simp
    ring

/-- At the flowing state the slope is minus the flow times the change of lag: `−(r/2) sin 2ψ · x`. The strength's
change does not enter (the write is at rest there). -/
theorem bondCapital_line_slope {r : ℝ} (hr : r ≠ 0) (ψ x y : ℝ) :
    y * Real.cos (ψ + 0 * x) - (r * Real.cos ψ + 0 * y) * (Real.sin (ψ + 0 * x) * x)
      - (r * Real.cos ψ + 0 * y) * y / r = -(r / 2 * Real.sin (2 * ψ)) * x := by
  simp only [zero_mul, add_zero]
  rw [Real.sin_two_mul]
  field_simp
  ring

/-- Around the ring the first order cancels: the lags' changes sum to zero (`diff_sum_zero`), and every bond has
the same flow. -/
theorem first_order_cancels (f : ℝ) (x : ZMod n → ℝ) (hx : ∑ i, x i = 0) : ∑ i, -f * x i = 0 := by
  rw [← Finset.mul_sum, hx, mul_zero]

/-- The slope's own slope at the flowing state is the second-order form. -/
theorem bondCapital_line_deriv2 {r : ℝ} (hr : r ≠ 0) (ψ x y : ℝ) :
    HasDerivAt (fun s : ℝ => y * Real.cos (ψ + s * x) - (r * Real.cos ψ + s * y) * (Real.sin (ψ + s * x) * x)
        - (r * Real.cos ψ + s * y) * y / r) (bondForm r ψ x y) 0 := by
  have hK : HasDerivAt (fun s : ℝ => r * Real.cos ψ + s * y) y 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).mul_const y).const_add (r * Real.cos ψ)
  have hu : HasDerivAt (fun s : ℝ => ψ + s * x) x 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).mul_const x).const_add ψ
  have h := ((hu.cos.const_mul y).sub (hK.mul (hu.sin.mul_const x))).sub ((hK.mul_const y).div_const r)
  convert h using 1
  unfold bondForm
  simp only [zero_mul, add_zero]
  field_simp
  ring

/-- The second-order form as a square and a remainder: `−(1/r) (y + r sin ψ · x)² − r cos 2ψ · x²`. -/
theorem bondForm_eq {r : ℝ} (hr : r ≠ 0) (ψ x y : ℝ) :
    bondForm r ψ x y = -(1 / r) * (y + r * Real.sin ψ * x) ^ 2 - r * Real.cos (2 * ψ) * x ^ 2 := by
  have h2 : Real.cos (2 * ψ) = Real.cos ψ ^ 2 - Real.sin ψ ^ 2 := by
    rw [Real.cos_two_mul]
    linarith [Real.sin_sq_add_cos_sq ψ]
  unfold bondForm
  rw [h2]
  field_simp
  ring

/-- THE STABILITY OF A SELF-WRITTEN FLOW: the second-order form is negative for every nonzero change iff
`cos 2ψ > 0`. A ring that writes its own bonds holds its flow up to a lag of an eighth of a turn; with the bonds
frozen the same ring holds it up to a quarter (`ChiralRing.twist_stable_of_small_winding`). -/
theorem bondForm_neg_iff {r : ℝ} (hr : 0 < r) (ψ : ℝ) :
    (∀ x y : ℝ, (x ≠ 0 ∨ y ≠ 0) → bondForm r ψ x y < 0) ↔ 0 < Real.cos (2 * ψ) := by
  constructor
  · intro h
    have h1 := h 1 (-(r * Real.sin ψ)) (Or.inl one_ne_zero)
    rw [bondForm_eq hr.ne'] at h1
    have e : -(r * Real.sin ψ) + r * Real.sin ψ * 1 = 0 := by ring
    rw [e] at h1
    nlinarith
  · intro hc x y hxy
    rw [bondForm_eq hr.ne']
    have h0 : 0 ≤ 1 / r * (y + r * Real.sin ψ * x) ^ 2 := by positivity
    by_cases hx : x = 0
    · subst hx
      have hy : y ≠ 0 := by
        rcases hxy with h | h
        · exact absurd rfl h
        · exact h
      have e : y + r * Real.sin ψ * 0 = y := by ring
      have hpos : 0 < 1 / r * y ^ 2 := by positivity
      rw [e]
      nlinarith
    · have hpos : 0 < r * Real.cos (2 * ψ) * x ^ 2 := by positivity
      linarith

omit [NeZero n] in
/-- Half steps: a lag of `πj/n` keeps `cos 2ψ > 0` when `4|j| < n`. -/
theorem half_step_stable (j : ℤ) (h : 4 * |j| < n) : 0 < Real.cos (2 * (Real.pi * j / n)) := by
  have e : 2 * (Real.pi * j / n) = lag n j := by unfold lag; ring
  rw [e]
  exact twist_stable_of_small_winding j h

omit [NeZero n] in
/-- Whole windings: the self-written flow of winding `q` is stable when `8|q| < n`. -/
theorem self_written_stable_of_small_winding (q : ℤ) (h : 8 * |q| < n) : 0 < Real.cos (2 * lag n q) := by
  have e : 2 * lag n q = lag n (2 * q) := by unfold lag; push_cast; ring
  have h2 : 4 * |2 * q| < n := by rw [abs_mul, abs_two]; linarith
  rw [e]
  exact twist_stable_of_small_winding (2 * q) h2

/-- Nine units with one winding flow and are stable under their own write. -/
theorem nine_units_flow : 0 < Real.sin (2 * lag 9 1) ∧ 0 < Real.cos (2 * lag 9 1) := by
  constructor
  · apply Real.sin_pos_of_pos_of_lt_pi
    · unfold lag; positivity
    · unfold lag; push_cast; linarith [Real.pi_pos]
  · exact self_written_stable_of_small_winding (n := 9) 1 (by norm_num)

/-- Eight units with one winding sit on the edge: `cos 2ψ = 0`. -/
theorem eight_units_edge : Real.cos (2 * lag 8 1) = 0 := by
  unfold lag
  have e : 2 * (2 * Real.pi * ((1 : ℤ) : ℝ) / ((8 : ℕ) : ℝ)) = Real.pi / 2 := by push_cast; ring
  rw [e, Real.cos_pi_div_two]

/-- Five units with one whole winding cannot hold it under their own write: `cos 2ψ < 0`. (With the bonds frozen
they can, `ChiralRing.five_units_circulate`.) -/
theorem five_units_shed : Real.cos (2 * lag 5 1) < 0 := by
  apply Real.cos_neg_of_pi_div_two_lt_of_lt
  · unfold lag; push_cast; linarith [Real.pi_pos]
  · unfold lag; push_cast; linarith [Real.pi_pos]

/-- Five units at one half step (lag `π/5`, a tenth of a turn) flow and are stable under their own write. -/
theorem five_units_half_step :
    0 < Real.sin (2 * (Real.pi * ((1 : ℤ) : ℝ) / ((5 : ℕ) : ℝ))) ∧
      0 < Real.cos (2 * (Real.pi * ((1 : ℤ) : ℝ) / ((5 : ℕ) : ℝ))) := by
  have e : 2 * (Real.pi * ((1 : ℤ) : ℝ) / ((5 : ℕ) : ℝ)) = lag 5 1 := by unfold lag; ring
  rw [e]
  exact five_units_circulate

/-- The half-step state: phases falling by `πj/n` from each unit to the next. Even `j` is the twisted state of
winding `j/2`; odd `j` closes only with a half turn at the seam. -/
noncomputable def halfTwist (j : ℤ) (θ : ℝ) (i : ZMod n) : ℝ := θ - Real.pi * j / n * (i.val : ℝ)

/-- EVERY HALF STEP HOLDS A UNIFORM STATE UP TO SIGNS: in the half-step state each difference is the lag `πj/n`
plus a whole number of half turns, and the sign of bond `i` is the cosine of that remainder. -/
theorem halfTwist_uniform (j : ℤ) (θ : ℝ) :
    UniformAt (fun i => Real.cos (diff (halfTwist (n := n) j θ) i - Real.pi * j / n)) (Real.pi * j / n)
      (halfTwist j θ) := by
  intro i
  beta_reduce
  obtain ⟨k, hk⟩ := val_sub_one i
  have hk' : ((i.val : ℝ) - ((i - 1).val : ℝ)) = 1 + (n : ℝ) * (k : ℝ) := by exact_mod_cast hk
  have hn : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  have hd : diff (halfTwist j θ) i - Real.pi * j / n = ((j * k : ℤ) : ℝ) * Real.pi := by
    unfold diff halfTwist
    have e : θ - Real.pi * j / n * ((i - 1).val : ℝ) - (θ - Real.pi * j / n * (i.val : ℝ))
        = Real.pi * j / n * ((i.val : ℝ) - ((i - 1).val : ℝ)) := by ring
    rw [e, hk']
    push_cast
    field_simp
    ring
  have hs : Real.sin (diff (halfTwist j θ) i - Real.pi * j / n) = 0 := by
    rw [hd]
    exact Real.sin_int_mul_pi _
  have hsq := Real.sin_sq_add_cos_sq (diff (halfTwist j θ) i - Real.pi * j / n)
  have hsplit : diff (halfTwist j θ) i
      = Real.pi * j / n + (diff (halfTwist j θ) i - Real.pi * j / n) := by ring
  refine ⟨?_, ?_, ?_⟩
  · rw [hs] at hsq
    simpa using hsq
  · conv_lhs => rw [hsplit]
    rw [Real.sin_add, hs]
    ring
  · conv_lhs => rw [hsplit]
    rw [Real.cos_add, hs]
    ring

/-- No bond holds more than `r / 2`: `K cos u − K² / (2r) ≤ r / 2`. -/
theorem bondCapital_le {r : ℝ} (hr : 0 < r) (K u : ℝ) : bondCapital r K u ≤ r / 2 := by
  have e : r / 2 - bondCapital r K u
      = ((K - r * Real.cos u) ^ 2 + r ^ 2 * Real.sin u ^ 2) / (2 * r) := by
    unfold bondCapital
    rw [Real.sin_sq u]
    field_simp
    ring
  have h : 0 ≤ ((K - r * Real.cos u) ^ 2 + r ^ 2 * Real.sin u ^ 2) / (2 * r) := by positivity
  linarith

/-- THE CRYSTAL HOLDS THE MOST: no state of the ring stores more than `n r / 2`. -/
theorem capital_le_crystal {r : ℝ} (hr : 0 < r) (K φ : ZMod n → ℝ) : capital r K φ ≤ n * r / 2 := by
  rw [capital_eq_sum_bondCapital]
  calc ∑ i, bondCapital r (K i) (diff φ i) ≤ ∑ _i : ZMod n, r / 2 :=
        Finset.sum_le_sum (fun i _ => bondCapital_le hr (K i) (diff φ i))
    _ = n * r / 2 := by
        rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul]
        ring

/-- The crystal (lag zero, bonds at `r`) stores `n r / 2` and draws no power. -/
theorem crystal {r : ℝ} (hr : r ≠ 0) {σ φ : ZMod n → ℝ} (h : UniformAt σ 0 φ) :
    capital r (fun i => σ i * (r * Real.cos 0)) φ = n * r / 2 ∧
      power (fun i => σ i * (r * Real.cos 0)) φ = 0 := by
  constructor
  · rw [settled_capital hr 0 h]
    simp
  · rw [settled_power r 0 h]
    simp

omit [NeZero n] in
/-- THE POWER IS LARGEST AT THE EDGE OF STABILITY: the flow per bond `(r/2) sin 2ψ` is never above `r/2` in size,
and reaches it exactly where `cos 2ψ = 0`. -/
theorem power_edge {r : ℝ} (hr : r ≠ 0) (ψ : ℝ) :
    (r / 2 * Real.sin (2 * ψ)) ^ 2 ≤ (r / 2) ^ 2 ∧
      ((r / 2 * Real.sin (2 * ψ)) ^ 2 = (r / 2) ^ 2 ↔ Real.cos (2 * ψ) = 0) := by
  have h := Real.sin_sq_add_cos_sq (2 * ψ)
  have e : (r / 2) ^ 2 - (r / 2 * Real.sin (2 * ψ)) ^ 2 = (r / 2 * Real.cos (2 * ψ)) ^ 2 := by
    linear_combination -(r / 2) ^ 2 * h
  refine ⟨by nlinarith [sq_nonneg (r / 2 * Real.cos (2 * ψ))], ?_, ?_⟩
  · intro heq
    have hz : (r / 2 * Real.cos (2 * ψ)) ^ 2 = 0 := by linarith
    rcases mul_eq_zero.mp (pow_eq_zero_iff two_ne_zero |>.mp hz) with h1 | h1
    · exact absurd (by linarith : r = 0) hr
    · exact h1
  · intro hc
    rw [hc] at e
    nlinarith

omit [NeZero n] in
/-- AT A FIXED LAG, STORED ORDER AND POWER RISE TOGETHER: for bonds of size `K₁ ≤ K₂` below the settled size
`r cos ψ`, neither the capital per bond nor the power per bond is smaller at `K₂`. This is algebra at one lag, with
no time in it. It covers the exactly uniform path of bonds growing at that lag. It is NOT a statement about every
path inside a winding class: off the uniform path the power can fall for a while (review, DESIGN 11.243). -/
theorem corise {r : ℝ} (hr : 0 < r) {ψ K₁ K₂ : ℝ} (h0 : 0 ≤ K₁) (h12 : K₁ ≤ K₂) (h2 : K₂ ≤ r * Real.cos ψ) :
    K₁ * Real.cos ψ - K₁ ^ 2 / (2 * r) ≤ K₂ * Real.cos ψ - K₂ ^ 2 / (2 * r) ∧
      (K₁ * Real.sin ψ) ^ 2 ≤ (K₂ * Real.sin ψ) ^ 2 := by
  constructor
  · have hd : (0 : ℝ) < 2 * r := by linarith
    have e : (K₂ * Real.cos ψ - K₂ ^ 2 / (2 * r)) - (K₁ * Real.cos ψ - K₁ ^ 2 / (2 * r))
        = (K₂ - K₁) * (2 * (r * Real.cos ψ) - K₁ - K₂) / (2 * r) := by
      field_simp
      ring
    have h := div_nonneg (mul_nonneg (sub_nonneg.mpr h12)
      (by linarith : (0 : ℝ) ≤ 2 * (r * Real.cos ψ) - K₁ - K₂)) hd.le
    linarith
  · have hk : K₁ ^ 2 ≤ K₂ ^ 2 := by nlinarith
    have h := mul_le_mul_of_nonneg_right hk (sq_nonneg (Real.sin ψ))
    nlinarith

/-- The pull's first-order change at the flowing state, for changes `x` of the lags and `y` of the bonds:
`r cos² ψ · x_i + sin ψ · y_i`. -/
noncomputable def linFlow (r ψ : ℝ) (x y : ZMod n → ℝ) (i : ZMod n) : ℝ :=
  r * Real.cos ψ ^ 2 * x i + Real.sin ψ * y i

/-- The write gap's first-order change at the flowing state, with its sign turned: `sin ψ · x_i + y_i / r`. -/
noncomputable def linGap (r ψ : ℝ) (x y : ZMod n → ℝ) (i : ZMod n) : ℝ := Real.sin ψ * x i + y i / r

/-- THE LINEARISED RING CLIMBS THE SECOND-ORDER CAPITAL: along the flow linearised at the flowing state,
`ẋ_i = δf_{i−1} − δf_i` and `ẏ_i = −η (sin ψ · x_i + y_i / r)`, half the sum of the bonds' second-order forms rises
at `η Σ (sin ψ · x_i + y_i / r)² + ½ Σ (δf_i − δf_{i−1})²`. Where the form is negative (`bondForm_neg_iff`) a
deviation is held in; where it is not, a deviation that starts above zero (`unstable_witness`) is never brought
back to zero. -/
theorem second_capital_ascent (η r ψ : ℝ) (x y : ℝ → ZMod n → ℝ) (t : ℝ)
    (hx : ∀ i, HasDerivAt (fun s => x s i)
      (linFlow r ψ (x t) (y t) (i - 1) - linFlow r ψ (x t) (y t) i) t)
    (hy : ∀ i, HasDerivAt (fun s => y s i) (-η * linGap r ψ (x t) (y t) i) t) :
    HasDerivAt (fun s => 1 / 2 * ∑ i, bondForm r ψ (x s i) (y s i))
      (η * ∑ i, linGap r ψ (x t) (y t) i ^ 2
        + 1 / 2 * ∑ i, (linFlow r ψ (x t) (y t) i - linFlow r ψ (x t) (y t) (i - 1)) ^ 2) t := by
  have hterm : ∀ i ∈ (Finset.univ : Finset (ZMod n)),
      HasDerivAt (fun s => -(r * Real.cos ψ ^ 2) * x s i ^ 2 - 2 * Real.sin ψ * x s i * y s i - y s i ^ 2 / r)
        (2 * (η * linGap r ψ (x t) (y t) i ^ 2
          - linFlow r ψ (x t) (y t) i * (linFlow r ψ (x t) (y t) (i - 1) - linFlow r ψ (x t) (y t) i))) t := by
    intro i _
    have h1 := ((hx i).fun_pow 2).const_mul (-(r * Real.cos ψ ^ 2))
    have h2 := ((hx i).const_mul (2 * Real.sin ψ)).mul (hy i)
    have h3 := ((hy i).fun_pow 2).div_const r
    convert (h1.sub h2).sub h3 using 1
    unfold linGap linFlow
    by_cases hr : r = 0
    · subst hr; simp; ring
    · field_simp
      ring
  unfold bondForm
  have hsum := (HasDerivAt.fun_sum hterm).const_mul (1 / 2 : ℝ)
  convert hsum using 1
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, ← Finset.mul_sum,
    cyclic_sum_by_parts (linFlow r ψ (x t) (y t))]
  ring

/-- BEYOND AN EIGHTH OF A TURN THE FLOW CAN BE CLIMBED AWAY FROM: when `cos 2ψ < 0` a ring of two or more units
has a change of lags that sums to zero (so it keeps the winding) and of bonds with second-order capital above
zero. -/
theorem unstable_witness {r : ℝ} (hr : 0 < r) {ψ : ℝ} (hc : Real.cos (2 * ψ) < 0) (hn : 2 ≤ n) :
    ∃ x y : ZMod n → ℝ, ∑ i, x i = 0 ∧ 0 < 1 / 2 * ∑ i, bondForm r ψ (x i) (y i) := by
  haveI : Fact (1 < n) := ⟨by omega⟩
  have h10 : (1 : ZMod n) ≠ 0 := one_ne_zero
  let x : ZMod n → ℝ := fun i => (if i = 0 then 1 else 0) - (if i = 1 then 1 else 0)
  have hpos : 0 < -(r * Real.cos (2 * ψ)) := by nlinarith [mul_pos hr (neg_pos.mpr hc)]
  refine ⟨x, fun i => -(r * Real.sin ψ) * x i, ?_, ?_⟩
  · simp [x, Finset.sum_sub_distrib]
  · have e : ∀ i, bondForm r ψ (x i) (-(r * Real.sin ψ) * x i) = -(r * Real.cos (2 * ψ)) * x i ^ 2 := by
      intro i
      rw [bondForm_eq hr.ne']
      ring
    simp_rw [e]
    have hx0 : x 0 = 1 := by simp [x, h10.symm]
    have hterm : 0 < -(r * Real.cos (2 * ψ)) * x 0 ^ 2 := by
      rw [hx0]
      linarith
    have hle := Finset.single_le_sum (f := fun i => -(r * Real.cos (2 * ψ)) * x i ^ 2)
      (fun i _ => mul_nonneg hpos.le (sq_nonneg (x i))) (Finset.mem_univ (0 : ZMod n))
    have hle' : -(r * Real.cos (2 * ψ)) * x 0 ^ 2 ≤ ∑ i, -(r * Real.cos (2 * ψ)) * x i ^ 2 := hle
    linarith

omit [NeZero n] in
/-- ACROSS SETTLED STATES STORED ORDER AND POWER TRADE: per bond, with `c = (r/2) cos² ψ` the capital and
`p = (r cos ψ sin ψ)²` the power, `p = 2 c (r − 2 c)`. -/
theorem settled_trade (r ψ : ℝ) :
    (r * Real.cos ψ * Real.sin ψ) ^ 2 = 2 * (r / 2 * Real.cos ψ ^ 2) * (r - 2 * (r / 2 * Real.cos ψ ^ 2)) := by
  linear_combination (r * Real.cos ψ) ^ 2 * Real.sin_sq_add_cos_sq ψ

omit [NeZero n] in
/-- The stable branch is the upper half of the capital's range: `r/4 < (r/2) cos² ψ` iff `cos 2ψ > 0`. -/
theorem stable_iff_capital_above_quarter {r : ℝ} (hr : 0 < r) (ψ : ℝ) :
    r / 4 < r / 2 * Real.cos ψ ^ 2 ↔ 0 < Real.cos (2 * ψ) := by
  rw [Real.cos_two_mul]
  constructor
  · intro h
    nlinarith
  · intro h
    nlinarith

omit [NeZero n] in
/-- On the stable branch more stored order means less power: `2 c (r − 2 c)` falls as `c` rises above `r/4`. -/
theorem trade_antitone {r c₁ c₂ : ℝ} (h1 : r / 4 ≤ c₁) (h12 : c₁ ≤ c₂) :
    2 * c₂ * (r - 2 * c₂) ≤ 2 * c₁ * (r - 2 * c₁) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h12) (by linarith : (0 : ℝ) ≤ 2 * (c₁ + c₂) - r)]

/-! ## Node records -/

def node_capital_ascent : NodeMeta :=
  { decl := ``capital_ascent, rung := 0, kind := .proven, root := .unrooted,
    title := "THE ASCENT ON THE SELF-WRITING RING: along any trajectory of the one-way ring with Hebbian bonds, dC/dt = eta sum (cos u_i - K_i/r)^2 + (1/2) sum (f_i - f_(i-1))^2, C = sum (K_i cos u_i - K_i^2/(2r)), f_i = K_i sin u_i",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_flowing_state : NodeMeta :=
  { decl := ``flowing_state, rung := 0, kind := .proven, root := .unrooted,
    title := "THE FLOWING STATE: at a uniform state of lag psi with bonds sigma_i r cos(psi) the write is at rest and every unit turns at omega + (r/2) sin(2 psi)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_flowing_solution : NodeMeta :=
  { decl := ``flowing_solution, rung := 0, kind := .proven, root := .unrooted,
    title := "The twisted state turning at omega + (r/2) sin(2 psi) solves the self-writing ring's phase flow exactly with bonds r cos(psi)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_twist_uniform : NodeMeta :=
  { decl := ``twist_uniform, rung := 0, kind := .proven, root := .unrooted,
    title := "Twisted states are uniform with every sign +1: sin u_i = sin(psi), cos u_i = cos(psi)",
    paper := "SelfWritingRing.lean" }

def node_halfTwist_uniform : NodeMeta :=
  { decl := ``halfTwist_uniform, rung := 0, kind := .proven, root := .unrooted,
    title := "Half-step states phi_i = theta - (pi j/n) val(i) are uniform at lag pi j/n up to a sign on each bond",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_settled_capital : NodeMeta :=
  { decl := ``settled_capital, rung := 0, kind := .proven, root := .unrooted,
    title := "Capital of a settled uniform state: C = (n r/2) cos^2(psi)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_settled_power : NodeMeta :=
  { decl := ``settled_power, rung := 0, kind := .proven, root := .unrooted,
    title := "Power of a settled uniform state: P = sum f_i^2 = (n r^2/4) sin^2(2 psi)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_settled_power_capital : NodeMeta :=
  { decl := ``settled_power_capital, rung := 0, kind := .proven, root := .unrooted,
    title := "At a settled uniform state the power is the capital times the lag: P = 2 r C sin^2(psi)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_power_split : NodeMeta :=
  { decl := ``power_split, rung := 0, kind := .proven, root := .unrooted,
    title := "The flow's power splits into the ascent's phase term and a neighbour product: P = (1/2) sum (f_i - f_(i-1))^2 + sum f_i f_(i-1)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_flow_stability_budget : NodeMeta :=
  { decl := ``flow_stability_budget, rung := 0, kind := .proven, root := .mathematics,
    title := "The self-written ring's flow and its stability share one budget: (2f/r)^2 + cos^2(2 psi) = 1 with f = (r/2) sin(2 psi)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_bondCapital_line_slope : NodeMeta :=
  { decl := ``bondCapital_line_slope, rung := 0, kind := .proven, root := .unrooted,
    title := "Along any line through a settled bond the capital's slope is -f x with f = (r/2) sin(2 psi): it sums to zero over deviations that keep the winding",
    paper := "SelfWritingRing.lean" }

def node_bondCapital_line_deriv2 : NodeMeta :=
  { decl := ``bondCapital_line_deriv2, rung := 0, kind := .proven, root := .unrooted,
    title := "The capital's second derivative along a line through a settled bond is the bond form -(r cos^2 psi) x^2 - 2 sin(psi) x y - y^2/r",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_bondForm_neg_iff : NodeMeta :=
  { decl := ``bondForm_neg_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "THE STABILITY RULE (r > 0): the bond form is negative for every nonzero deviation iff cos(2 psi) > 0",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_self_written_stable_of_small_winding : NodeMeta :=
  { decl := ``self_written_stable_of_small_winding, rung := 0, kind := .proven, root := .mathematics,
    title := "Self-written windings need twice the room: 8|q| < n gives cos(2 * 2 pi q/n) > 0 (the fixed-gain ring needs 4|q| < n)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_half_step_stable : NodeMeta :=
  { decl := ``half_step_stable, rung := 0, kind := .proven, root := .mathematics,
    title := "Half-step states are stable for 4|j| < n: cos(2 pi j/n) > 0",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_nine_units_flow : NodeMeta :=
  { decl := ``nine_units_flow, rung := 0, kind := .proven, root := .mathematics,
    title := "Nine units hold one self-written winding (sin and cos of 2 * 2 pi/9 positive); eight sit on the edge; five shed it",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_five_units_half_step : NodeMeta :=
  { decl := ``five_units_half_step, rung := 0, kind := .proven, root := .mathematics,
    title := "Five units hold a stable flowing half step (sin and cos of 2 pi/5 positive)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_second_capital_ascent : NodeMeta :=
  { decl := ``second_capital_ascent, rung := 0, kind := .proven, root := .unrooted,
    title := "The linearised self-writing ring climbs the second-order capital: d/dt (1/2) sum Q = eta sum (sin(psi) x_i + y_i/r)^2 + (1/2) sum (df_i - df_(i-1))^2",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.240" }

def node_unstable_witness : NodeMeta :=
  { decl := ``unstable_witness, rung := 0, kind := .proven, root := .unrooted,
    title := "When cos(2 psi) < 0 a deviation that keeps the winding has positive second-order capital (r > 0, at least two units)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.240" }

def node_capital_le_crystal : NodeMeta :=
  { decl := ``capital_le_crystal, rung := 0, kind := .proven, root := .unrooted,
    title := "THE CRYSTAL BOUND (r > 0): C <= n r/2 for every state of the ring",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_crystal : NodeMeta :=
  { decl := ``crystal, rung := 0, kind := .proven, root := .unrooted,
    title := "The state with no lag reaches C = n r/2 and has zero power",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_power_edge : NodeMeta :=
  { decl := ``power_edge, rung := 0, kind := .proven, root := .mathematics,
    title := "The flow is largest at the edge of stability: f^2 <= (r/2)^2 with equality iff cos(2 psi) = 0",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_corise : NodeMeta :=
  { decl := ``corise, rung := 0, kind := .proven, root := .mathematics,
    title := "Within one lag, bonds growing from zero toward r cos(psi) raise the bond's capital and its power together (r > 0)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.238" }

def node_settled_trade : NodeMeta :=
  { decl := ``settled_trade, rung := 0, kind := .proven, root := .mathematics,
    title := "THE TRADE: per bond at a settled state, power p = (r cos psi sin psi)^2 and capital c = (r/2) cos^2(psi) obey p = 2c(r - 2c)",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.240" }

def node_stable_iff_capital_above_quarter : NodeMeta :=
  { decl := ``stable_iff_capital_above_quarter, rung := 0, kind := .proven, root := .mathematics,
    title := "The stable branch is the high-capital branch (r > 0): c > r/4 iff cos(2 psi) > 0",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.240" }

def node_trade_antitone : NodeMeta :=
  { decl := ``trade_antitone, rung := 0, kind := .proven, root := .mathematics,
    title := "On the stable branch (c >= r/4) the power 2c(r - 2c) falls as the capital rises",
    paper := "SelfWritingRing.lean; v15/DESIGN.md 11.240" }

end Foundation.Rung0.SelfWritingRing
