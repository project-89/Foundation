/-
Rung 0 (exact Gibbs averages of a finite state set; DESIGN 11.241) — THE FINITE-NUDGE ASCENT AND ITS LEDGER. LET THE
WORLD PULL ON THE REWARD BY +n AND BY −n, AND LET EACH BOND MOVE BY THE DIFFERENCE OF ITS TWO SETTLED AGREEMENTS,
DIVIDED BY 2n, LESS A COST. AT ANY SIZE OF NUDGE n THAT WRITE IS THE EXACT SLOPE OF ONE FUNCTION OF THE BONDS,
C_n(K) = [Φ(K, +n) − Φ(K, −n)]/(2n) − Σ_b K_b²/(2r), SO ALONG THE WRITE dC_n/dt = η Σ_b (write_b)² ≥ 0. THE BRACKET
IS THE EXPECTED REWARD AVERAGED OVER EVERY PULL BETWEEN −n AND +n. AS n → 0 IT BECOMES THE EXPECTED REWARD AND THE
WRITE BECOMES THE COVARIANCE RULE. THE LEDGER: WHAT THE SETTLED STATE HOLDS RISES BY THE FREE CAPITAL GAINED PLUS
THE HEAT SENT OUT, AND ITS ENTROPY FALLS BY β TIMES THAT HEAT. WITH THE HEBBIAN TERM ADDED, ONE WRITE CLIMBS ONE CAPITAL:
C(K) = Φ(K, 0) + μ [Φ(K, +n) − Φ(K, −n)]/(2n) − Σ_b K_b²/(2r), dK_b/dt = η ∂C/∂K_b, dC/dt = η Σ_b (∂C/∂K_b)² ≥ 0.

WHY. Michael asked (2026-11-11) how the founding law I = dC/dt ≥ 0 sits in the learning rule, and whether the law
counts entropy and free energy. The canon proves the vanishing-nudge identity (`finiteTempEP`) and books a finite
nudge as an ERROR against the zero-nudge gradient (`centeredFiniteEP_decomposition` in `EngineRuntimeBridge`). This
file takes the other reading: the centred contrast at a finite nudge is the EXACT gradient of a different capital,
the reward averaged over the swing. Both readings are true. They agree as n → 0.

THE SETTING. A finite state set `ι`. Bonds `b : B` with strengths `K b` and agreements `a b i`. A reward `R i`. The
world's pull `lam`. Utility `util = Σ_b K_b a_b + lam · R`. The settled state is the Gibbs state at inverse
temperature `β`, and `Phi = (1/β) log Σ_i exp(β · util_i)` is its free capital (minus the Helmholtz free energy,
energy = −utility, temperature = 1/β).

WHAT IS PROVEN (kernel-checked; Mathlib and the canon's Gibbs files only; no new axiom, no sorry):
* `Phi_path_hasDerivAt`, `Phi_nudge_hasDerivAt` (THE TWO SLOPES): along any path of bonds and pull,
  `dΦ/dt = Σ_b K'_b ⟨a_b⟩ + lam' ⟨R⟩`. From `gibbsFree_hasDerivAt`.
* `nudgeCapital_path_hasDerivAt` (THE WRITE IS THE EXACT SLOPE): along any path of bonds,
  `dC_n/dt = Σ_b K'_b · write_b`, with `write_b = (⟨a_b⟩_{+n} − ⟨a_b⟩_{−n})/(2n) − K_b/r`. No smallness of `n`.
* `finite_nudge_ascent`, `finite_nudge_rate_nonneg`, `finite_nudge_ascent_gains` (THE LAW): if `K̇_b = η · write_b`
  then `dC_n/dt = η Σ_b write_b²`, which is never negative for `η ≥ 0`; the same with a gain on each bond.
* `write_eq_centeredEPContrast`: the write's first term has the form of the canon's `centeredEPContrast` on exact
  settled averages, with the pull toward the reward in the slot the canon calls "minus". In the canon's own use (a
  loss `L`, minus phase `u + ν L`) that slot holds the pull AWAY from the reward when `L = −R`, so the canon's
  contrast is minus this term: it estimates the slope of the expected loss, this term that of the reward.
* `bracket_eq_average_reward` (WHAT THE CAPITAL IS): `[Φ(K, n) − Φ(K, −n)]/(2n) = (1/2n) ∫_{−n}^{n} ⟨R⟩_l dl`.
  The difference `Φ(K, n) − Φ(K, −n)` is the rise in free capital (the fall in free energy) over one slow swing of
  the pull from −n to +n: on such a swing, the work the settled state does on whatever moves the pull.
* `bracket_tendsto_reward`, `write_tendsto`, `nudgeCapital_tendsto`, `rewardCapital_path_hasDerivAt` (THE LIMIT): as
  `n → 0` the bracket tends to `⟨R⟩` with the world silent, the write tends to `β Cov(a_b, R) − K_b/r`, and that
  limit is the exact slope of the limit capital `⟨R⟩ − cost`.
* `oneCapital_path_hasDerivAt`, `one_ascent`, `oneWrite_silent`, `oneCapital_silent` (ONE FUNCTION): the write
  `⟨a_b⟩₀ + μ · (⟨a_b⟩_{+n} − ⟨a_b⟩_{−n})/(2n) − K_b/r` is the exact slope of
  `Φ(K, 0) + μ [Φ(K, n) − Φ(K, −n)]/(2n) − cost`, so that capital rises at `η Σ_b write_b²`. `μ` weighs the world's
  reward against the system's own agreement; `μ = 0` is the Hebbian law on free capital.
* `mean_nudge_hasDerivAt`: the settled average of anything answers the pull at `β Cov(·, R)`.
* `Phi_eq_held_add_entropy`: `Φ = ⟨u⟩ + S/β`. Free capital is what is held plus temperature times entropy.
* `held_path_hasDerivAt`, `entropy_path_hasDerivAt` (THE LEDGER): along any slow path of the utility,
  `d⟨u⟩/dt = ⟨u'⟩ + heatOut` and `dS/dt = −β · heatOut`, with `heatOut = β Cov(u, u')`. `⟨u'⟩` is the rate of the
  free capital, so what is held rises by the free capital gained plus the heat sent out.
* `entropy_bonds_hasDerivAt`: under any write at a fixed pull, `dS/dt = −β² Σ_b K'_b Cov(u, a_b)`.
* `entropy_scaling_hasDerivAt`, `entropy_scaling_nonpos` (ORDER BUILT, ENTROPY LOWERED): with the world silent,
  growing every bond in proportion (`K'_b = c K_b`, `c ≥ 0`) changes the entropy at `−c β² Var(u) ≤ 0`.

SCOPE (what is NOT shown). Exact Gibbs averages of a finite state set, with the state settled at every instant
(a quasi-static path), a fixed rule, and the cost `K²/(2r)` chosen here. The organism reads its averages over
finite windows of a driven system with amplitudes, takes finite steps, and has acceptance bars, births, races,
bells and avoidance: none of that is covered, and nothing here is measured on the organism. `heatOut` is a name
for `β Cov(u, u')` under the reading energy = −utility; no bath is modelled. The sign of the entropy rate along
the learning write itself is NOT fixed by any statement here. The ascent here is the bonds' gradient flow on
a capital built as the write's potential: in this quasi-static setting the state's own entropy production is zero.
It is not a claim that the system does work or survives (see `ThermalJointCoherenceAscent`'s header). That the free
energy difference between the two nudged phases serves as an objective at a finite nudge is, I believe, known in
the equilibrium-propagation literature. The literature was not searched. No novelty is claimed.

INDEPENDENT REVIEW (2026-11-11, DESIGN 11.243; a worker's reading, its own derivations are not in Lean). The
mathematics stands and no theorem is vacuous. Three limits on how to read it. (a) The ascent theorems are the
gradient-flow identity: they hold because each capital is built as its write's potential. The content is that the
write IS an exact gradient, and what its potential is. (b) `C_n` depends on `n`: the finite-nudge bias is moved into
the objective, `C_n = ⟨R⟩₀ − cost + β² κ₃(R) n²/6 + O(n⁴)` (`κ₃` the reward's third cumulant with the world silent),
and as `n` grows the reward part tends to `(max R + min R)/2`, which no bond can change, so the reward part of the
write fades like `1/n`. (c) "One function" is the sum of two potentials with a free weight `μ` and one cost.
Idealised versions of the program's two kinds of write climb it, with constant mobility and the cost `K²/(2r)`; the
canon's own laws are the CLR (`thermal_joint_coherence_ascent`) and the Hebbian-decay instance
`thermal_joint_ascent_hebbian`, whose cost is `k²/r`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.GibbsEntropy
import Foundation.Rung0_Substrate.HellmannFeynman
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Rung0_Substrate.EngineRuntimeBridge

namespace Foundation.Rung0.FiniteNudge

open Foundation.Meta Foundation.Rung0
open scoped BigOperators Topology

variable {ι : Type*} [Fintype ι] [Nonempty ι] {B : Type*} [Fintype B]

/-- The utility of state `i`: strength times agreement summed over the bonds, plus the world's pull `lam` times the
reward. -/
noncomputable def util (a : B → ι → ℝ) (R : ι → ℝ) (K : B → ℝ) (lam : ℝ) (i : ι) : ℝ :=
  ∑ b, K b * a b i + lam * R i

/-- THE ONE FUNCTION: `Φ(K, λ) = (1/β) log Σ_states exp(β (Σ_b K_b agree_b + λ reward))`, with `β = 1/T`. It is the
canon's Gibbs free energy (`gibbsFree_hasDerivAt`) with its sign turned. -/
noncomputable def Phi (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (K : B → ℝ) (lam : ℝ) : ℝ :=
  1 / β * Real.log (∑ i, Real.exp (β * util a R K lam i))

/-- THE SLOPES OF Φ ALONG ANY PATH: if the bonds move at `K'` and the world's pull at `lam'`, then
`dΦ/dt = Σ_b K'_b ⟨agree_b⟩ + lam' ⟨reward⟩`, the averages taken in the settled (Gibbs) state. -/
theorem Phi_path_hasDerivAt (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ)
    (K : ℝ → B → ℝ) (K' : B → ℝ) (lam : ℝ → ℝ) (lam' : ℝ) (t : ℝ)
    (hK : ∀ b, HasDerivAt (fun s => K s b) (K' b) t) (hl : HasDerivAt lam lam' t) :
    HasDerivAt (fun s => Phi β a R (K s) (lam s))
      (∑ b, K' b * gibbsMeanOf β (util a R (K t) (lam t)) (a b)
        + lam' * gibbsMeanOf β (util a R (K t) (lam t)) R) t := by
  have hu : ∀ i, HasDerivAt (fun s => util a R (K s) (lam s) i) (∑ b, K' b * a b i + lam' * R i) t := by
    intro i
    have h1 : HasDerivAt (fun s => ∑ b, K s b * a b i) (∑ b, K' b * a b i) t :=
      HasDerivAt.fun_sum (fun b _ => (hK b).mul_const (a b i))
    exact h1.add (hl.mul_const (R i))
  have h := (gibbsFree_hasDerivAt β hβ (fun s i => util a R (K s) (lam s) i)
    (fun i => ∑ b, K' b * a b i + lam' * R i) t hu).neg
  have hnum : ∑ i, (∑ b, K' b * a b i + lam' * R i) * Real.exp (β * util a R (K t) (lam t) i)
      = ∑ b, K' b * ∑ i, a b i * Real.exp (β * util a R (K t) (lam t) i)
        + lam' * ∑ i, R i * Real.exp (β * util a R (K t) (lam t) i) := by
    calc ∑ i, (∑ b, K' b * a b i + lam' * R i) * Real.exp (β * util a R (K t) (lam t) i)
        = ∑ i, (∑ b, K' b * (a b i * Real.exp (β * util a R (K t) (lam t) i))
            + lam' * (R i * Real.exp (β * util a R (K t) (lam t) i))) := by
          refine Finset.sum_congr rfl (fun i _ => ?_)
          rw [add_mul, Finset.sum_mul]
          congr 1
          · exact Finset.sum_congr rfl (fun b _ => by ring)
          · ring
      _ = ∑ i, ∑ b, K' b * (a b i * Real.exp (β * util a R (K t) (lam t) i))
            + ∑ i, lam' * (R i * Real.exp (β * util a R (K t) (lam t) i)) := Finset.sum_add_distrib
      _ = ∑ b, K' b * ∑ i, a b i * Real.exp (β * util a R (K t) (lam t) i)
            + lam' * ∑ i, R i * Real.exp (β * util a R (K t) (lam t) i) := by
          rw [Finset.sum_comm]
          simp only [Finset.mul_sum]
  convert h using 1
  · funext s
    simp only [Phi, Pi.neg_apply]
    ring
  · simp only [gibbsMeanOf]
    rw [hnum]
    simp only [neg_div, neg_neg, add_div, Finset.sum_div, mul_div_assoc]

/-- The slope in the world's pull is the expected reward: `∂Φ/∂λ = ⟨reward⟩`. -/
theorem Phi_nudge_hasDerivAt (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (K : B → ℝ) (lam : ℝ) :
    HasDerivAt (fun l => Phi β a R K l) (gibbsMeanOf β (util a R K lam) R) lam := by
  have h := Phi_path_hasDerivAt β hβ a R (fun _ => K) (fun _ => 0) (fun l => l) 1 lam
    (fun b => hasDerivAt_const lam (K b)) (hasDerivAt_id lam)
  simpa using h

/-! ## The finite-nudge capital and its write -/

/-- The bracket: how much more free capital the settled state holds when the world pulls toward the reward by `n`
than when it pulls away by `n`, for each unit of pull. -/
noncomputable def bracket (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n : ℝ) (K : B → ℝ) : ℝ :=
  (Phi β a R K n - Phi β a R K (-n)) / (2 * n)

/-- THE FINITE-NUDGE CAPITAL: the bracket less the cost of holding the bonds, `Σ_b K_b² / (2r)`. -/
noncomputable def nudgeCapital (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (K : B → ℝ) : ℝ :=
  bracket β a R n K - ∑ b, K b ^ 2 / (2 * r)

/-- THE WRITE on bond `b`: the settled agreement under the pull toward, less the settled agreement under the pull
away, over `2n`, less the decay `K_b / r`. -/
noncomputable def write (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (K : B → ℝ) (b : B) : ℝ :=
  (gibbsMeanOf β (util a R K n) (a b) - gibbsMeanOf β (util a R K (-n)) (a b)) / (2 * n) - K b / r

/-- The cost of holding the bonds, `Σ_b K_b² / (2r)`, changes at the rate `Σ_b K'_b · K_b / r` along any path. -/
theorem cost_path_hasDerivAt (r : ℝ) (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ)
    (hK : ∀ b, HasDerivAt (fun s => K s b) (K' b) t) :
    HasDerivAt (fun s => ∑ b, K s b ^ 2 / (2 * r)) (∑ b, K' b * (K t b / r)) t := by
  refine HasDerivAt.fun_sum (fun b _ => ?_)
  have h := ((hK b).fun_pow 2).div_const (2 * r)
  convert h using 1
  by_cases hr : r = 0
  · subst hr; simp
  · have h21 : (2 - 1 : ℕ) = 1 := rfl
    field_simp
    rw [h21, pow_one]
    push_cast
    ring

/-- THE WRITE IS THE EXACT SLOPE OF THE CAPITAL, AT ANY SIZE OF NUDGE: along any path of the bonds,
`d/dt C_n(K) = Σ_b K'_b · write_b`. -/
theorem nudgeCapital_path_hasDerivAt (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ)
    (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (K' b) t) :
    HasDerivAt (fun s => nudgeCapital β a R n r (K s)) (∑ b, K' b * write β a R n r (K t) b) t := by
  have hp := Phi_path_hasDerivAt β hβ a R K K' (fun _ => n) 0 t hK (hasDerivAt_const t n)
  have hm := Phi_path_hasDerivAt β hβ a R K K' (fun _ => -n) 0 t hK (hasDerivAt_const t (-n))
  have hbr := (hp.sub hm).div_const (2 * n)
  have hcost := cost_path_hasDerivAt r K K' t hK
  have h := hbr.sub hcost
  convert h using 1
  simp only [write, zero_mul, add_zero]
  rw [← Finset.sum_sub_distrib, Finset.sum_div, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun b _ => by ring)

/-- THE FINITE-NUDGE ASCENT: while the bonds follow the write at rate `η`, the capital's rate of change is
`η Σ_b write_b²`. No smallness of the nudge is assumed. -/
theorem finite_nudge_ascent (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r η : ℝ)
    (K : ℝ → B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (η * write β a R n r (K t) b) t) :
    HasDerivAt (fun s => nudgeCapital β a R n r (K s)) (η * ∑ b, write β a R n r (K t) b ^ 2) t := by
  convert nudgeCapital_path_hasDerivAt β hβ a R n r K _ t hK using 1
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl (fun b _ => by ring)

omit [Nonempty ι] in
/-- The rate is a sum of squares: with `η ≥ 0` the capital never falls. -/
theorem finite_nudge_rate_nonneg (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) {η : ℝ} (hη : 0 ≤ η) (K : B → ℝ) :
    0 ≤ η * ∑ b, write β a R n r K b ^ 2 :=
  mul_nonneg hη (Finset.sum_nonneg (fun _ _ => sq_nonneg _))

/-- The same with a gain of its own on each bond: `K'_b = g_b · write_b` gives the rate `Σ_b g_b write_b²`, which
is nonnegative when no gain is negative. -/
theorem finite_nudge_ascent_gains (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (g : B → ℝ)
    (K : ℝ → B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (g b * write β a R n r (K t) b) t) :
    HasDerivAt (fun s => nudgeCapital β a R n r (K s)) (∑ b, g b * write β a R n r (K t) b ^ 2) t := by
  convert nudgeCapital_path_hasDerivAt β hβ a R n r K _ t hK using 1
  exact Finset.sum_congr rfl (fun b _ => by ring)

omit [Nonempty ι] in
/-- The write's first term has the form of the canon's centred contrast (`EngineRuntimeBridge.lean`) on the exactly
settled averages, with the pull toward the reward in the slot the canon calls "minus" and the pull away in "plus".
In the canon's own use (`CenteredEPRefinesTwoSlotProtectedUpdate`: a loss `L`, minus phase `u + ν L`) the minus
phase is the pull away from the reward when `L = −R`, so the canon's contrast is minus this term (the slope of the
expected loss against the slope of the expected reward). True by definition under either labelling. -/
theorem write_eq_centeredEPContrast (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (K : B → ℝ) (b : B) :
    write β a R n r K b
      = centeredEPContrast n (fun b => gibbsMeanOf β (util a R K n) (a b))
          (fun b => gibbsMeanOf β (util a R K (-n)) (a b)) b - K b / r := rfl

/-! ## The vanishing nudge -/

/-- A symmetric difference quotient at zero tends to the derivative at zero. -/
theorem symm_slope_tendsto {f : ℝ → ℝ} {f' : ℝ} (hf : HasDerivAt f f' 0) :
    Filter.Tendsto (fun n => (f n - f (-n)) / (2 * n)) (𝓝[≠] (0 : ℝ)) (𝓝 f') := by
  have hneg : HasDerivAt (fun n : ℝ => f (-n)) (-f') 0 := by
    have h0 : HasDerivAt f f' (-(0 : ℝ)) := by simpa using hf
    have h := h0.comp (0 : ℝ) ((hasDerivAt_id (0 : ℝ)).neg)
    simpa [Function.comp_def] using h
  have hg : HasDerivAt (fun n => f n - f (-n)) (f' - -f') 0 := hf.sub hneg
  have hs := (hasDerivAt_iff_tendsto_slope_zero.mp hg).const_mul (1 / 2 : ℝ)
  have hlim : (1 / 2 : ℝ) * (f' - -f') = f' := by ring
  rw [hlim] at hs
  refine Filter.Tendsto.congr (fun n => ?_) hs
  simp only [zero_add, neg_zero, sub_self, sub_zero, smul_eq_mul]
  ring

/-- AS THE NUDGE VANISHES THE BRACKET BECOMES EXPECTED REWARD with the world silent. -/
theorem bracket_tendsto_reward (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (K : B → ℝ) :
    Filter.Tendsto (fun n => bracket β a R n K) (𝓝[≠] (0 : ℝ)) (𝓝 (gibbsMeanOf β (util a R K 0) R)) := by
  unfold bracket
  exact symm_slope_tendsto (Phi_nudge_hasDerivAt β hβ a R K 0)

/-- Any settled average `⟨L⟩` answers the world's pull at the rate `β · Cov(L, reward)`. -/
theorem mean_nudge_hasDerivAt (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (K : B → ℝ) (L : ι → ℝ) (lam : ℝ) :
    HasDerivAt (fun l => gibbsMeanOf β (util a R K l) L) (β * gibbsCov β (util a R K lam) L R) lam := by
  have hu : ∀ i, HasDerivAt (fun l => util a R K l i) (R i) lam := by
    intro i
    have h := ((hasDerivAt_id lam).mul_const (R i)).const_add (∑ b, K b * a b i)
    simpa [util] using h
  exact gibbsLossGrad_hasDerivAt β (fun l => util a R K l) R L lam hu

/-- THE BRACKET IS THE EXPECTED REWARD AVERAGED OVER THE SWING of the world's pull from `−n` to `n`. So the
finite-nudge capital is that average less the cost, at any size of nudge. -/
theorem bracket_eq_average_reward (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (K : B → ℝ) (n : ℝ) :
    bracket β a R n K = (∫ l in (-n)..n, gibbsMeanOf β (util a R K l) R) / (2 * n) := by
  have hc : Continuous (fun l => gibbsMeanOf β (util a R K l) R) :=
    continuous_iff_continuousAt.mpr (fun l => (mean_nudge_hasDerivAt β a R K R l).continuousAt)
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun l _ => Phi_nudge_hasDerivAt β hβ a R K l) (hc.intervalIntegrable (-n) n)
  rw [h, bracket]

/-- AS THE NUDGE VANISHES THE WRITE BECOMES THE COVARIANCE RULE: `β · Cov(agree_b, reward) − K_b / r`. -/
theorem write_tendsto (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (r : ℝ) (K : B → ℝ) (b : B) :
    Filter.Tendsto (fun n => write β a R n r K b) (𝓝[≠] (0 : ℝ))
      (𝓝 (β * gibbsCov β (util a R K 0) (a b) R - K b / r)) := by
  unfold write
  exact (symm_slope_tendsto (mean_nudge_hasDerivAt β a R K (a b) 0)).sub_const (K b / r)

omit [Nonempty ι] in
/-- The settled average is linear in what is averaged. -/
theorem gibbsMeanOf_sum (β : ℝ) (u : ι → ℝ) (c : B → ℝ) (A : B → ι → ℝ) :
    gibbsMeanOf β u (fun i => ∑ b, c b * A b i) = ∑ b, c b * gibbsMeanOf β u (A b) := by
  have h : ∀ b, c b * ((∑ i, A b i * Real.exp (β * u i)) / (∑ i, Real.exp (β * u i)))
      = (∑ i, c b * A b i * Real.exp (β * u i)) / (∑ i, Real.exp (β * u i)) := by
    intro b
    rw [← mul_div_assoc, Finset.mul_sum]
    congr 1
    exact Finset.sum_congr rfl (fun i _ => by ring)
  simp only [gibbsMeanOf, h]
  rw [← Finset.sum_div, Finset.sum_comm]
  congr 1
  exact Finset.sum_congr rfl (fun i _ => by rw [Finset.sum_mul])

omit [Nonempty ι] in
/-- The settled covariance is linear in its second place. -/
theorem gibbsCov_sum (β : ℝ) (u L : ι → ℝ) (c : B → ℝ) (A : B → ι → ℝ) :
    gibbsCov β u L (fun i => ∑ b, c b * A b i) = ∑ b, c b * gibbsCov β u L (A b) := by
  have h1 : (fun i => L i * ∑ b, c b * A b i) = fun i => ∑ b, c b * (L i * A b i) := by
    funext i
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl (fun b _ => by ring)
  simp only [gibbsCov]
  rw [h1, gibbsMeanOf_sum β u c (fun b i => L i * A b i), gibbsMeanOf_sum β u c A, Finset.mul_sum,
    ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun b _ => by ring)

omit [Fintype ι] [Nonempty ι] in
/-- The utility of each state moves with the bonds at the rate `Σ_b K'_b · agree_b`. -/
theorem util_path_hasDerivAt (a : B → ι → ℝ) (R : ι → ℝ) (lam : ℝ) (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ)
    (hK : ∀ b, HasDerivAt (fun s => K s b) (K' b) t) (i : ι) :
    HasDerivAt (fun s => util a R (K s) lam i) (∑ b, K' b * a b i) t :=
  (HasDerivAt.fun_sum (fun b _ => (hK b).mul_const (a b i))).add_const (lam * R i)

/-- The capital of the vanishing nudge: expected reward with the world silent, less the cost of the bonds. -/
noncomputable def rewardCapital (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (r : ℝ) (K : B → ℝ) : ℝ :=
  gibbsMeanOf β (util a R K 0) R - ∑ b, K b ^ 2 / (2 * r)

/-- As the nudge vanishes the finite-nudge capital becomes the capital of the vanishing nudge. -/
theorem nudgeCapital_tendsto (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (r : ℝ) (K : B → ℝ) :
    Filter.Tendsto (fun n => nudgeCapital β a R n r K) (𝓝[≠] (0 : ℝ)) (𝓝 (rewardCapital β a R r K)) := by
  unfold nudgeCapital rewardCapital
  exact (bracket_tendsto_reward β hβ a R K).sub_const _

/-- THE LIMIT OF THE WRITE IS THE SLOPE OF THE LIMIT OF THE CAPITAL: along any path of the bonds, the capital of the
vanishing nudge changes at the rate `Σ_b K'_b · (β · Cov(agree_b, reward) − K_b / r)`, and the bracket on each
bond is what `write_tendsto` gives as the write's limit. -/
theorem rewardCapital_path_hasDerivAt (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (r : ℝ)
    (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (K' b) t) :
    HasDerivAt (fun s => rewardCapital β a R r (K s))
      (∑ b, K' b * (β * gibbsCov β (util a R (K t) 0) (a b) R - K t b / r)) t := by
  have hm := gibbsLossGrad_hasDerivAt β (fun s => util a R (K s) 0) (fun i => ∑ b, K' b * a b i) R t
    (util_path_hasDerivAt a R 0 K K' t hK)
  have h := hm.sub (cost_path_hasDerivAt r K K' t hK)
  convert h using 1
  rw [gibbsCov_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun b _ => by rw [gibbsCov_symm β _ (a b) R]; ring)

/-! ## The ledger: what is held, entropy, and heat -/

/-- HEAT SENT OUT to the surroundings per unit time while the utilities move at the rates `u'` and the state stays
settled: `β · Cov(u, u')`. (Energy is minus utility and temperature is `1/β`, so heat out is `−T dS/dt`.) -/
noncomputable def heatOut (β : ℝ) (u u' : ι → ℝ) : ℝ := β * gibbsCov β u u u'

omit [Nonempty ι] in
/-- The settled covariance of the utility with itself is the canon's Gibbs variance. -/
theorem gibbsCov_self (β : ℝ) (u : ι → ℝ) : gibbsCov β u u u = gibbsVar u β := by
  have h : (∑ i, u i * u i * Real.exp (β * u i)) = ∑ i, u i ^ 2 * Real.exp (β * u i) :=
    Finset.sum_congr rfl (fun i _ => by ring)
  simp only [gibbsCov, gibbsMeanOf, gibbsVar, gibbsMean2, gibbsMean, gibbsZ]
  rw [h]
  ring

/-- WHAT IS HELD. The settled average of the utility itself, `⟨u⟩`, rises at the rate at which free capital rises,
`⟨u'⟩`, plus the heat sent out. -/
theorem held_path_hasDerivAt (β : ℝ) (u : ℝ → ι → ℝ) (u' : ι → ℝ) (t : ℝ)
    (hu : ∀ i, HasDerivAt (fun s => u s i) (u' i) t) :
    HasDerivAt (fun s => gibbsMeanOf β (u s) (u s)) (gibbsMeanOf β (u t) u' + heatOut β (u t) u') t := by
  have hexp : ∀ i, HasDerivAt (fun s => Real.exp (β * u s i)) (Real.exp (β * u t i) * (β * u' i)) t :=
    fun i => ((hu i).const_mul β).exp
  have hN : HasDerivAt (fun s => ∑ i, u s i * Real.exp (β * u s i))
      (∑ i, (u' i * Real.exp (β * u t i) + u t i * (Real.exp (β * u t i) * (β * u' i)))) t :=
    HasDerivAt.fun_sum (fun i _ => (hu i).mul (hexp i))
  have hZ : HasDerivAt (fun s => ∑ i, Real.exp (β * u s i)) (∑ i, Real.exp (β * u t i) * (β * u' i)) t :=
    HasDerivAt.fun_sum (fun i _ => hexp i)
  have hZne : (∑ i, Real.exp (β * u t i)) ≠ 0 :=
    (Finset.sum_pos (fun i _ => Real.exp_pos _) Finset.univ_nonempty).ne'
  have hN' : (∑ i, (u' i * Real.exp (β * u t i) + u t i * (Real.exp (β * u t i) * (β * u' i))))
      = (∑ i, u' i * Real.exp (β * u t i)) + β * ∑ i, u t i * u' i * Real.exp (β * u t i) := by
    rw [Finset.sum_add_distrib, Finset.mul_sum]
    congr 1
    exact Finset.sum_congr rfl (fun i _ => by ring)
  have hZ' : (∑ i, Real.exp (β * u t i) * (β * u' i)) = β * ∑ i, u' i * Real.exp (β * u t i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl (fun i _ => by ring)
  have h := hN.div hZ hZne
  rw [hN', hZ'] at h
  convert h using 1
  simp only [heatOut, gibbsCov, gibbsMeanOf]
  field_simp
  ring

/-- ENTROPY. The entropy of the settled state falls at `β` times the heat sent out. -/
theorem entropy_path_hasDerivAt (β : ℝ) (u : ℝ → ι → ℝ) (u' : ι → ℝ) (t : ℝ)
    (hu : ∀ i, HasDerivAt (fun s => u s i) (u' i) t) :
    HasDerivAt (fun s => gibbsEntropy (u s) β) (-(β * heatOut β (u t) u')) t := by
  have hexp : ∀ i, HasDerivAt (fun s => Real.exp (β * u s i)) (Real.exp (β * u t i) * (β * u' i)) t :=
    fun i => ((hu i).const_mul β).exp
  have hZ : HasDerivAt (fun s => ∑ i, Real.exp (β * u s i)) (∑ i, Real.exp (β * u t i) * (β * u' i)) t :=
    HasDerivAt.fun_sum (fun i _ => hexp i)
  have hZne : (∑ i, Real.exp (β * u t i)) ≠ 0 :=
    (Finset.sum_pos (fun i _ => Real.exp_pos _) Finset.univ_nonempty).ne'
  have hZ' : (∑ i, Real.exp (β * u t i) * (β * u' i)) = β * ∑ i, u' i * Real.exp (β * u t i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl (fun i _ => by ring)
  have h := (hZ.log hZne).sub ((held_path_hasDerivAt β u u' t hu).const_mul β)
  rw [hZ'] at h
  have hA : gibbsMeanOf β (u t) u'
      = (∑ i, u' i * Real.exp (β * u t i)) / (∑ i, Real.exp (β * u t i)) := rfl
  convert h using 1
  rw [hA]
  ring

omit [Nonempty ι] in
/-- FREE CAPITAL IS WHAT IS HELD PLUS TEMPERATURE TIMES ENTROPY: `Φ = ⟨u⟩ + S / β`. (`−Φ` is the Helmholtz free
energy of the settled state.) -/
theorem Phi_eq_held_add_entropy (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (K : B → ℝ) (lam : ℝ) :
    Phi β a R K lam
      = gibbsMeanOf β (util a R K lam) (util a R K lam) + 1 / β * gibbsEntropy (util a R K lam) β := by
  have key : ∀ L m : ℝ, 1 / β * L = m + 1 / β * (L - β * m) := by
    intro L m
    rw [mul_sub, ← mul_assoc, one_div, inv_mul_cancel₀ hβ, one_mul]
    ring
  simp only [Phi, gibbsEntropy, gibbsMean, gibbsZ, gibbsMeanOf]
  exact key _ _

/-- THE ENTROPY LEDGER OF ANY WRITE. While the bonds move at the rates `K'` under a fixed pull, the entropy of
the settled state changes at `−β² Σ_b K'_b · Cov(u, agree_b)`. Its sign is not fixed by the write. -/
theorem entropy_bonds_hasDerivAt (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (lam : ℝ)
    (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (K' b) t) :
    HasDerivAt (fun s => gibbsEntropy (util a R (K s) lam) β)
      (-(β ^ 2 * ∑ b, K' b * gibbsCov β (util a R (K t) lam) (util a R (K t) lam) (a b))) t := by
  have h := entropy_path_hasDerivAt β (fun s => util a R (K s) lam) (fun i => ∑ b, K' b * a b i) t
    (util_path_hasDerivAt a R lam K K' t hK)
  convert h using 1
  simp only [heatOut]
  rw [gibbsCov_sum]
  ring

omit [Nonempty ι] in
/-- A constant factor comes out of the settled average. -/
theorem gibbsMeanOf_const_mul (β : ℝ) (u A : ι → ℝ) (c : ℝ) :
    gibbsMeanOf β u (fun i => c * A i) = c * gibbsMeanOf β u A := by
  simp only [gibbsMeanOf]
  rw [← mul_div_assoc, Finset.mul_sum]
  congr 1
  exact Finset.sum_congr rfl (fun i _ => by ring)

omit [Nonempty ι] in
/-- A constant factor comes out of the second place of the settled covariance. -/
theorem gibbsCov_const_mul (β : ℝ) (u L A : ι → ℝ) (c : ℝ) :
    gibbsCov β u L (fun i => c * A i) = c * gibbsCov β u L A := by
  have h1 : (fun i => L i * (c * A i)) = fun i => c * (L i * A i) := by
    funext i
    ring
  simp only [gibbsCov]
  rw [h1, gibbsMeanOf_const_mul β u (fun i => L i * A i) c, gibbsMeanOf_const_mul β u A c]
  ring

/-- ORDER BUILT, ENTROPY LOWERED. With the world silent, growing every bond in proportion (`K'_b = c · K_b`)
changes the entropy of the settled state at `−c β² Var(u)`. -/
theorem entropy_scaling_hasDerivAt (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (c : ℝ)
    (K : ℝ → B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (c * K t b) t) :
    HasDerivAt (fun s => gibbsEntropy (util a R (K s) 0) β)
      (-(c * β ^ 2 * gibbsVar (util a R (K t) 0) β)) t := by
  have h := entropy_path_hasDerivAt β (fun s => util a R (K s) 0) (fun i => ∑ b, c * K t b * a b i) t
    (util_path_hasDerivAt a R 0 K (fun b => c * K t b) t hK)
  have hu' : (fun i => ∑ b, c * K t b * a b i) = fun i => c * util a R (K t) 0 i := by
    funext i
    simp only [util, zero_mul, add_zero, Finset.mul_sum]
    exact Finset.sum_congr rfl (fun b _ => by ring)
  convert h using 1
  simp only [heatOut]
  rw [hu', gibbsCov_const_mul, gibbsCov_self]
  ring

/-- That rate is never positive when the bonds grow (`c ≥ 0`): the state orders and its entropy goes out as heat. -/
theorem entropy_scaling_nonpos (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) {c : ℝ} (hc : 0 ≤ c) (K : B → ℝ) :
    -(c * β ^ 2 * gibbsVar (util a R K 0) β) ≤ 0 :=
  neg_nonpos.mpr (mul_nonneg (mul_nonneg hc (sq_nonneg β)) (gibbsVar_nonneg _ β))

/-! ## One function: the Hebbian write and the reward write together -/

/-- The bracket's slope along any path of bonds: the centred contrast of the two settled agreements. -/
theorem bracket_path_hasDerivAt (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n : ℝ)
    (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (K' b) t) :
    HasDerivAt (fun s => bracket β a R n (K s))
      (∑ b, K' b * ((gibbsMeanOf β (util a R (K t) n) (a b)
        - gibbsMeanOf β (util a R (K t) (-n)) (a b)) / (2 * n))) t := by
  have hp := Phi_path_hasDerivAt β hβ a R K K' (fun _ => n) 0 t hK (hasDerivAt_const t n)
  have hm := Phi_path_hasDerivAt β hβ a R K K' (fun _ => -n) 0 t hK (hasDerivAt_const t (-n))
  have h := (hp.sub hm).div_const (2 * n)
  convert h using 1
  simp only [zero_mul, add_zero]
  rw [← Finset.sum_sub_distrib, Finset.sum_div]
  exact Finset.sum_congr rfl (fun b _ => by ring)

/-- THE ONE CAPITAL: free capital with the world silent, plus `μ` times the reward averaged over the swing, less
the cost of the bonds. `μ` weighs the world's reward against the system's own agreement. -/
noncomputable def oneCapital (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r μ : ℝ) (K : B → ℝ) : ℝ :=
  Phi β a R K 0 + μ * bracket β a R n K - ∑ b, K b ^ 2 / (2 * r)

/-- THE ONE WRITE: the Hebbian term (settled agreement with the world silent) plus `μ` times the reward term (the
centred contrast of the two nudged agreements), less the cost's slope. -/
noncomputable def oneWrite (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r μ : ℝ) (K : B → ℝ) (b : B) : ℝ :=
  gibbsMeanOf β (util a R K 0) (a b)
    + μ * ((gibbsMeanOf β (util a R K n) (a b) - gibbsMeanOf β (util a R K (-n)) (a b)) / (2 * n))
    - K b / r

/-- The one write is the exact slope of the one capital, at any nudge and any weight. -/
theorem oneCapital_path_hasDerivAt (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r μ : ℝ)
    (K : ℝ → B → ℝ) (K' : B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (K' b) t) :
    HasDerivAt (fun s => oneCapital β a R n r μ (K s)) (∑ b, K' b * oneWrite β a R n r μ (K t) b) t := by
  have hp := Phi_path_hasDerivAt β hβ a R K K' (fun _ => 0) 0 t hK (hasDerivAt_const t 0)
  have hbr := (bracket_path_hasDerivAt β hβ a R n K K' t hK).const_mul μ
  have h := (hp.add hbr).sub (cost_path_hasDerivAt r K K' t hK)
  convert h using 1
  simp only [oneWrite, zero_mul, add_zero]
  rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun b _ => by ring)

/-- ONE FUNCTION, ONE LAW. If every bond moves at `η` times the one write, the one capital rises at
`η Σ_b (oneWrite_b)²`. With `μ = 0` this is the Hebbian law; the reward term alone is `finite_nudge_ascent`. -/
theorem one_ascent (β : ℝ) (hβ : β ≠ 0) (a : B → ι → ℝ) (R : ι → ℝ) (n r μ η : ℝ)
    (K : ℝ → B → ℝ) (t : ℝ) (hK : ∀ b, HasDerivAt (fun s => K s b) (η * oneWrite β a R n r μ (K t) b) t) :
    HasDerivAt (fun s => oneCapital β a R n r μ (K s)) (η * ∑ b, oneWrite β a R n r μ (K t) b ^ 2) t := by
  convert oneCapital_path_hasDerivAt β hβ a R n r μ K _ t hK using 1
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl (fun b _ => by ring)

omit [Nonempty ι] in
/-- With the world's weight at zero the one write is the Hebbian write: settled agreement less the cost's slope. -/
theorem oneWrite_silent (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (K : B → ℝ) (b : B) :
    oneWrite β a R n r 0 K b = gibbsMeanOf β (util a R K 0) (a b) - K b / r := by
  simp [oneWrite]

omit [Nonempty ι] in
/-- With the world's weight at zero the one capital is free capital with the world silent, less cost. -/
theorem oneCapital_silent (β : ℝ) (a : B → ι → ℝ) (R : ι → ℝ) (n r : ℝ) (K : B → ℝ) :
    oneCapital β a R n r 0 K = Phi β a R K 0 - ∑ b, K b ^ 2 / (2 * r) := by
  simp [oneCapital]

/-! ## Node records -/

def node_Phi_path_hasDerivAt : NodeMeta :=
  { decl := ``Phi_path_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SLOPES OF FREE CAPITAL: along any path of bonds and of the world's pull, dPhi/dt = sum_b K'_b <a_b> + lam' <R>, the averages taken in the settled Gibbs state",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_Phi_nudge_hasDerivAt : NodeMeta :=
  { decl := ``Phi_nudge_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "The slope of free capital in the world's pull is the expected reward",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_nudgeCapital_path_hasDerivAt : NodeMeta :=
  { decl := ``nudgeCapital_path_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "THE WRITE IS THE EXACT SLOPE AT ANY NUDGE: with C_n(K) = [Phi(K,+n) - Phi(K,-n)]/(2n) - sum K_b^2/(2r), along any path of bonds dC_n/dt = sum_b K'_b write_b, write_b = (<a_b>_(+n) - <a_b>_(-n))/(2n) - K_b/r; no smallness of n",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_finite_nudge_ascent : NodeMeta :=
  { decl := ``finite_nudge_ascent, rung := 0, kind := .proven, root := .mathematics,
    title := "THE FINITE-NUDGE ASCENT: if every bond moves at eta times its write then dC_n/dt = eta sum_b write_b^2, for exact settled averages at any size of nudge",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_finite_nudge_rate_nonneg : NodeMeta :=
  { decl := ``finite_nudge_rate_nonneg, rung := 0, kind := .proven, root := .mathematics,
    title := "The finite-nudge ascent rate eta sum_b write_b^2 is never negative for eta >= 0",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_finite_nudge_ascent_gains : NodeMeta :=
  { decl := ``finite_nudge_ascent_gains, rung := 0, kind := .proven, root := .mathematics,
    title := "The finite-nudge ascent with a gain on each bond: dC_n/dt = sum_b g_b write_b^2",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_write_eq_centeredEPContrast : NodeMeta :=
  { decl := ``write_eq_centeredEPContrast, rung := 0, kind := .proven, root := .mathematics,
    title := "The finite-nudge write is the canon's centred EP contrast on exact settled averages, less the cost's slope",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_mean_nudge_hasDerivAt : NodeMeta :=
  { decl := ``mean_nudge_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "The settled average of any observable answers the world's pull at beta times its covariance with the reward",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_bracket_eq_average_reward : NodeMeta :=
  { decl := ``bracket_eq_average_reward, rung := 0, kind := .proven, root := .mathematics,
    title := "WHAT THE FINITE-NUDGE CAPITAL IS: [Phi(K,n) - Phi(K,-n)]/(2n) equals the expected reward averaged over every pull between -n and +n",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_bracket_tendsto_reward : NodeMeta :=
  { decl := ``bracket_tendsto_reward, rung := 0, kind := .proven, root := .mathematics,
    title := "As the nudge shrinks the bracket tends to the expected reward with the world silent",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_write_tendsto : NodeMeta :=
  { decl := ``write_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "As the nudge shrinks the write tends to the covariance rule beta Cov(a_b, R) - K_b/r",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_nudgeCapital_tendsto : NodeMeta :=
  { decl := ``nudgeCapital_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "As the nudge shrinks the finite-nudge capital tends to expected reward less cost",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_rewardCapital_path_hasDerivAt : NodeMeta :=
  { decl := ``rewardCapital_path_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "The limit of the write is the exact slope of the limit capital: d/dt (<R> - cost) = sum_b K'_b (beta Cov(a_b, R) - K_b/r)",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_Phi_eq_held_add_entropy : NodeMeta :=
  { decl := ``Phi_eq_held_add_entropy, rung := 0, kind := .proven, root := .mathematics,
    title := "Free capital is what is held plus temperature times entropy: Phi = <u> + S/beta",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_held_path_hasDerivAt : NodeMeta :=
  { decl := ``held_path_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LEDGER: along any slow path of the utility, what the settled state holds rises at <u'> + beta Cov(u, u'), the free capital gained plus the heat sent out",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_entropy_path_hasDerivAt : NodeMeta :=
  { decl := ``entropy_path_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LEDGER: along any slow path of the utility the entropy of the settled state changes at -beta times the heat sent out",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_entropy_bonds_hasDerivAt : NodeMeta :=
  { decl := ``entropy_bonds_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "The entropy ledger of any write at a fixed pull: dS/dt = -beta^2 sum_b K'_b Cov(u, a_b); its sign is not fixed by the write",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_entropy_scaling_hasDerivAt : NodeMeta :=
  { decl := ``entropy_scaling_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "ORDER BUILT, ENTROPY LOWERED: with the world silent, growing every bond in proportion (K'_b = c K_b) changes the entropy at -c beta^2 Var(u)",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_entropy_scaling_nonpos : NodeMeta :=
  { decl := ``entropy_scaling_nonpos, rung := 0, kind := .proven, root := .mathematics,
    title := "The entropy rate under proportional growth of the bonds is never positive for c >= 0",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_oneCapital_path_hasDerivAt : NodeMeta :=
  { decl := ``oneCapital_path_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "ONE FUNCTION: the write <a_b>_0 + mu (<a_b>_(+n) - <a_b>_(-n))/(2n) - K_b/r is the exact slope of Phi(K,0) + mu [Phi(K,+n) - Phi(K,-n)]/(2n) - sum K_b^2/(2r), at any nudge and any weight mu",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_one_ascent : NodeMeta :=
  { decl := ``one_ascent, rung := 0, kind := .proven, root := .mathematics,
    title := "ONE FUNCTION, ONE LAW: if every bond moves at eta times the one write (Hebbian term plus mu times the reward term, less cost) the one capital rises at eta sum_b write_b^2",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_oneWrite_silent : NodeMeta :=
  { decl := ``oneWrite_silent, rung := 0, kind := .proven, root := .mathematics,
    title := "With the world's weight at zero the one write is the Hebbian write",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }

def node_oneCapital_silent : NodeMeta :=
  { decl := ``oneCapital_silent, rung := 0, kind := .proven, root := .mathematics,
    title := "With the world's weight at zero the one capital is free capital with the world silent, less cost",
    paper := "FiniteNudge.lean; v15/DESIGN.md 11.241" }
end Foundation.Rung0.FiniteNudge
