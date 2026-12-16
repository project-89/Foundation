/-
Local continuous-time extension of the balanced clock calculation. At the
observation instant the first cosine and sine moments have derivatives
-q times their values. For the balanced thermal grid this uses the weak
generator equation there and q = μ times the first-mode mesh factor.
No assumption of continued cancellation, equilibrium or a frozen rim.
The exterior responds to ensemble means without an additional noise term.
-/
import Mathlib

set_option autoImplicit false
noncomputable section
namespace ContinuousRimResponse
open Real (cos sin)

def tangent (C S u : ℝ) := S * cos u - C * sin u
def radial (C S u : ℝ) := C * cos u + S * sin u

/-- Instantaneous velocity under constant exterior mobility ν. F is the
peer torque, k the current spoke strength and u the moving exterior phase. -/
def velocity (ν : ℝ) (F k u C S : ℝ → ℝ) (t : ℝ) :=
  ν * (F t + k t * tangent (C t) (S t) (u t))

/-- The angular basis rotates along with the observing node. -/
theorem tangent_slope {C S u : ℝ → ℝ} {t q du : ℝ}
    (dc : HasDerivAt C (-q * C t) t) (ds : HasDerivAt S (-q * S t) t)
    (hu : HasDerivAt u du t) :
    HasDerivAt (fun s => tangent (C s) (S s) (u s))
      (-q * tangent (C t) (S t) (u t) - du * radial (C t) (S t) (u t)) t := by
  unfold tangent radial
  convert (ds.mul hu.cos).sub (dc.mul hu.sin) using 1
  ring

/-- The derivative includes the moving peer torque, changing spoke and
rotation of the probe axis. The term in q isolates the thermal response. -/
theorem acceleration {F k u C S : ℝ → ℝ} (ν : ℝ) {t q dF dk du : ℝ}
    (hf : HasDerivAt F dF t) (hk : HasDerivAt k dk t) (hu : HasDerivAt u du t)
    (dc : HasDerivAt C (-q * C t) t) (ds : HasDerivAt S (-q * S t) t) :
    HasDerivAt (velocity ν F k u C S)
      (ν * (dF + dk * tangent (C t) (S t) (u t) - k t * du * radial (C t) (S t) (u t)
        - q * k t * tangent (C t) (S t) (u t))) t := by
  unfold velocity
  convert (hf.add (hk.mul (tangent_slope dc ds hu))).const_mul ν using 1
  ring

/-- Given the local derivatives and the recovered instantaneous mean, one
informative spoke identifies q. No finite-difference estimator is assumed. -/
theorem recover_rate {F k u C S : ℝ → ℝ} {ν t q dF dk du : ℝ}
    (hf : HasDerivAt F dF t) (hk : HasDerivAt k dk t) (hu : HasDerivAt u du t)
    (dc : HasDerivAt C (-q * C t) t) (ds : HasDerivAt S (-q * S t) t)
    (hn : ν ≠ 0) (hw : k t * tangent (C t) (S t) (u t) ≠ 0) :
    (dF + dk * tangent (C t) (S t) (u t) - k t * du * radial (C t) (S t) (u t)
      - deriv (velocity ν F k u C S) t / ν) /
        (k t * tangent (C t) (S t) (u t)) = q := by
  rw [(acceleration ν hf hk hu dc ds).deriv, mul_div_cancel_left₀ _ hn]
  apply (div_eq_iff hw).mpr
  ring

/-- Pool simultaneous observations. Only the sum of squared torque signals
must be nonzero. The acceleration has already been divided by ν. -/
theorem pooled_rate {ι : Type*} [Fintype ι] (q : ℝ)
    (k w r dF dk du normalizedAcceleration : ι → ℝ)
    (ha : ∀ i, normalizedAcceleration i =
      dF i + dk i * w i - k i * du i * r i - q * k i * w i)
    (hw : ∑ i, (k i * w i)^2 ≠ 0) :
    (∑ i, (k i * w i) *
      (dF i + dk i * w i - k i * du i * r i - normalizedAcceleration i)) /
      (∑ i, (k i * w i)^2) = q := by
  apply (div_eq_iff hw).mpr
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [ha]; ring

#print axioms tangent_slope
#print axioms acceleration
#print axioms recover_rate
#print axioms pooled_rate
end ContinuousRimResponse
