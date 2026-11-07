/-
Rung 0 (substrate; roadmap step 2, continuous operation) — EP WHILE THE RHYTHM RUNS: A DIRECTED FIELD ε G MOVES THE
SETTLED STATE OF A BODY OF CURVATURE m BY AT MOST |ε| ‖G‖ / m; THE SYMMETRIC EP CONTRAST OF AN L-LIPSCHITZ READING THEN
ERRS BY AT MOST L |ε| g / (m β), A LEAK THAT FALLS AS 1/β LIKE THE NOISE AND MOVES THE BEST NUDGE UP; GATED OFF IT IS
ZERO; AND A PURE ROTATION NEVER SOFTENS THE CURVATURE: THE LINEAR BODY'S CONTRAST IS EXACT AT EVERY NUDGE, AND THE
ROTATION MOVES IT BY AT MOST |ε| a ‖t‖ / m², WHATEVER β.

WHY. Roadmap step 2 is continuous operation: a pacemaker (PacemakerCycle.lean: a self-sustained Stuart–Landau cycle)
paces the organism instead of the harness's episode clock. The organism learns its couplings by equilibrium propagation
(EP): two settles with the output nudged by +β and −β, and the difference of the measured correlations over 2β is the
write (organism.py `_ep_measure`). EP estimates a gradient only for a body that rolls downhill on an energy, so today the
inhibition is frozen and the context bank held during the two windows, and EPAlternation.lean proves the alternation
contract: with the directed gain set to zero in the measurement slots, the field is exactly the reciprocal gradient
flow. A pacemaker that keeps running during learning adds a directed (non-gradient) field: a rotation.
NonreciprocalFlow.lean proves a directed field has no scalar potential, so EP is no longer exact. The Lean atlas
(docs/LEAN_ATLAS_2026-11-07.md, section (f), item 9) asks for the law: EP's bias is at most a constant times the directed
gain times the residual. This file proves it, with the constants explicit, so the design can choose between gating the
rhythm off in the learn phase (EPAlternation, zero bias) and letting it run below a stated gain.

THE MODEL. States form a real inner product space `E` (no finite dimension is used). The body's settled state under
nudge `b` is a zero of the field `F b` (`F b = ∇E + b ∇ℓ`, energy plus nudge, kept abstract: no derivative of `E` is
used). STRONG MONOTONICITY, `StrongMono m (F b)` (the energy's curvature is at least `m > 0`):
`⟪F b x − F b y, x − y⟫ ≥ m ‖x − y‖²`. The rhythm adds a directed field `ε G`: the settled state with the rhythm running
solves `F b x = ε G x` (the body's flow is `−F b + ε G`; `gainControlled_settled_iff` shows that NonreciprocalFlow's
gain-controlled phase field is of this form, with `F = ½ ∇E_K` plus the nudge, `G` its antisymmetric direct flow and `ε`
its gain). The reading is an observable `φ : E → ℝ` (a pair correlation, or a coupling's measured response) with
Lipschitz constant `L ≥ 0`. `x ε b` is the settled state under nudge `b` with the rhythm at gain `ε`, and the symmetric EP
contrast is `epContrast φ x β ε = (φ (x ε β) − φ (x ε (−β))) / (2β)`. The linear body (Part C) is `F b x = H x − f − b t`
with `H` coercive (`⟪H x, x⟫ ≥ m ‖x‖²`) and the rhythm's directed part a skew map `A` (`⟪A x, x⟫ = 0`, `‖A x‖ ≤ a ‖x‖`):
the settled state solves `(H − ε A) x = f + b t`.

WHAT IS PROVEN (kernel-checked; Mathlib + EPAlternation + NudgeNoise; no new axiom, no sorry):
Part A — the settled state shifts by at most the directed field over the curvature.
* `settle_shift` (THE SHIFT): if `F β x₀ = 0` and `F β x_ε = ε G x_ε`, then `‖x_ε − x₀‖ ≤ |ε| ‖G x_ε‖ / m`
  (`m ‖d‖² ≤ ⟪F β x_ε − F β x₀, d⟫ = ε ⟪G x_ε, d⟫ ≤ |ε| ‖G x_ε‖ ‖d‖`). `settle_shift_of_pair`: the same with strong
  monotonicity assumed only between the two states compared, so it holds on any region that contains both.
* `settle_unique`: a strongly monotone field has at most one zero (the `ε = 0` case of the same inequality).
* `settle_shift_le`: with `‖G x‖ ≤ g` for all `x`, the shift is at most `|ε| g / m`.
* `shift_sq_le_gain_mul_power` (THE ATLAS'S FORM): at the rhythm-on settled state the directed field does the power
  `⟪F β x_ε, G x_ε⟫ = ε ‖G x_ε‖²` against the body, and `‖x_ε − x₀‖² ≤ ε ⟪F β x_ε, G x_ε⟫ / m²`: the squared shift is at
  most the gain times the residual power over `m²`. `kuramoto_shift_sq_le`: in NonreciprocalFlow's own terms (free
  phase), at a zero of the gain-controlled field the residual power is `P = 2ε ‖G‖²` and the squared shift is at most
  `ε P / (2 m²)`, given curvature `m` of `½ ∇E_K` between the two settled states.
Part B — the EP contrast's bias.
* `ep_bias_le` (THE RHYTHM'S LEAK INTO EP): `|epContrast ε − epContrast 0| ≤ L |ε| g / (m β)` for `β > 0`, `‖G‖ ≤ g`.
* `ep_bias_sharp`: the bound is attained, in the plane `ℂ`, by a shear that pushes the two nudged settles apart: its
  constant cannot be improved in general.
* `ep_alternation_exact` (EPAlternation's contract, here): in a measurement slot the directed gain is
  `EPAlternationSlot.effectiveGain = 0`, the settled states are the reciprocal ones (`settle_unique`), and the contrast is
  exactly the reciprocal contrast, whatever `G`: zero bias. `epContrast_zero_eq_estSym`: with the rhythm off the contrast
  is NudgeNoise's `estSym` of the measured response. `measurement_slot_settles_reciprocal`: through EPAlternation's
  `inert_gain_flow_eq_symmetric`, in a measurement slot the scheduled phase field vanishes exactly where `∇E_K = 0`.
* `gainControlled_settled_iff`: NonreciprocalFlow's gain-controlled field, with any nudge field `ν` subtracted, vanishes
  exactly where `½ ∇E_K + ν = ε G`, `G` the antisymmetric direct flow.
* `leak_like_noise` (THE NUDGE TRADE-OFF MOVES): if the rhythm-off response is `a₀ + s b + c b² + r(b)` with
  `|r(b)| ≤ M |b|³` (NudgeNoise), the write's bias `|epContrast ε − s|` plus NudgeNoise's noise standard deviation
  `√(σ²/2)/β` (two independent windows of variance σ²) is at most `M β² + (√(σ²/2) + L |ε| g / m) / β`
  (`leakCost M (leakWeight …) β`), and so is `√(bias² + variance)`: the rhythm's leak adds to the noise's `1/β` side.
  `leak_rms_le`: for independent square-integrable windows whose means are the settled readings, the write
  `(X − Y)/(2β)` has mean-square error exactly `σ²/(2β²) + bias²`, so its root-mean-square error obeys the same bound.
* `leakCost_sub_eq`, `leakCost_optimal`, `leakCost_optimal_strict`, `exists_leak_optimal_nudge`,
  `leakCost_minimizer_iff`: for `M, w > 0` the bound `M β² + w/β` has exactly one minimizer over `β > 0`, the `β*` with
  `2 M β*³ = w` (`cost(β) − cost(β*) = M (β − β*)² (β + 2β*)/β`).
* `optimal_nudge_cube`, `optimal_nudge_grows`: the optimal nudge at gain `ε` has `2 M β*³ = √(σ²/2) + L |ε| g / m`, so
  `β*³` grows linearly in `|ε|`, and `β*` strictly when `L g > 0`. `optimal_cost_cube`: at the optimum the bound is
  `3 M β*²`, whose cube is `27 M w² / 4`: the best achievable bound grows as `w^{2/3}`.
* `gain_budget`: the leak stays below a tolerance `δ ≥ 0` whenever `|ε| ≤ δ m β / (L g)` (`leak_le_of_gain_le`).
Part C — a pure rotation: the sharper linear law.
* `rotation_keeps_coercive`: `⟪(H − ε A) x, x⟫ = ⟪H x, x⟫ ≥ m ‖x‖²` for every `ε`: a rotation never softens the
  curvature, so no smallness condition on `ε` is needed; `rotation_settle_unique`: the settled state stays unique at
  every gain.
* `rotation_shift`: `(H − ε A) x_ε = y` and `H x₀ = y` give `‖x_ε − x₀‖ ≤ |ε| a ‖y‖ / m²`, for every `ε`.
  `coercive_norm_le`: `‖x‖ ≤ ‖T x‖ / m` for a coercive `T`.
* `linear_contrast_exact`: the linear body's symmetric contrast `(x(β) − x(−β))/(2β)` is exactly the response `x_t`
  solving `(H − ε A) x_t = t`, for every `β ≠ 0` (`linear_contrast_response`): no nudge bias. `linear_contrast_bias_le`:
  the rhythm moves it by at most `|ε| a ‖t‖ / m²`, independent of `β`.
* `general_shift`, `general_contrast_bias_le` (a directed linear part that is not skew): `|ε| a < m` is then needed, and
  the shift is at most `|ε| a ‖y‖ / (m (m − |ε| a))`.

PLAIN READING (for the design). Gated off in the learn windows (EPAlternation), the rhythm costs EP nothing. Left running,
it biases each write by at most `L |ε| g / (m β)`: first order in the directed gain, inversely in the curvature and in
the nudge, and no better in general (`ep_bias_sharp`: the worst case is a rhythm that pushes the `+β` and `−β` settles
apart). A tolerance `δ` is kept by `|ε| ≤ δ m β / (L g)`. Because the leak falls as `1/β` it acts like window noise: a
running rhythm moves the best nudge up (`β*³` up by `L |ε| g / (2 m M)`), and even at the best nudge it raises the best
error bound by the factor `(1 + L |ε| g / (m √(σ²/2)))^{2/3}`: running is cheap only while the leak's weight
`L |ε| g / m` is small against the noise's `√(σ²/2)`. For a rotation that grows with the state (the
linear body) two points change. The part of the rhythm's shift common to both windows (the shift of the free state)
cancels exactly in the symmetric contrast, and what is left, at most `|ε| a ‖t‖ / m²`, does NOT fall with β: only a
smaller gain or a stiffer body reduces it, and its bound grows as `1/m²` as the body softens. And the curvature is never
softened, so the settled state stays unique at every gain. The atlas asked for "gain times residual power": the power of
the directed field against the body vanishes at the gated-off settled state (`F = 0` there), so the law is in the
residual's size, `|ε| ‖G‖ / m`, or, for the squared shift, in the power at the running state
(`shift_sq_le_gain_mul_power`). Here `M β² + w/β` (bias plus standard deviation) is minimized, not NudgeNoise's
`M² β⁴ + v/β²` (squared bias plus variance): at `ε = 0` the two optima differ by the factor `2^{−1/6}`.

SCOPE (what is NOT shown). Equilibrium EP: settled states (zeros of the field) are assumed to exist, not constructed; the
organism's write is a finite-time response (EPWriteGrowth), which is not covered. Strong monotonicity (curvature at least
`m`) is assumed: it holds near a settled state with positive-definite Hessian, not globally for the oscillator body (the
Kuramoto energy is periodic and blind to a common phase shift, so that direction must be removed first). In the phase
body the antisymmetric direct flow generally has a component along the common phase (its coordinates sum to
`Σ_{i,j} A_ij sin(φ_j − φ_i)`, which does not cancel), which `½ ∇E_K` never has; where it does, the phases drift
together and the gain-controlled field has no zero, so `kuramoto_shift_sq_le` is vacuous there, and a state drifting at
a common rate is not covered. The directed
field is a static bounded perturbation (`‖G‖ ≤ g`) or a linear rotation; a pacemaker that keeps turning is a
time-periodic drive, whose settled response is a cycle rather than a fixed point except in a frame where the drive is
static, and that is not covered. Deriving `G` and `ε` from the pacemaker's coupling into the measured units is not done.
Deterministic settles: thermal noise is NudgeNoise's and FiniteTempEP's side; `leak_like_noise` and `leak_rms_le` add
the deterministic bias to NudgeNoise's window variance (independent windows whose means are the settled readings), and
do not model noise from the rhythm itself. The bound `M β² + w/β` is a bound on the error, not the error: its optimum is
the best nudge for the bound. What the pacemaker's directed gain is in the organism is a receipt to measure.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.EPAlternation
import Foundation.Rung0_Substrate.NudgeNoise

namespace Foundation.Rung0.EPRhythmLeak

open Foundation.Meta Foundation.Rung0
open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-! ## Part A — the settled state shifts by at most the directed field over the curvature -/

/-- **STRONG MONOTONICITY** (the energy's curvature is at least `m`): `⟪f x − f y, x − y⟫ ≥ m ‖x − y‖²` for all states.
For `f = ∇E + β ∇ℓ` this is `m`-strong convexity of the nudged energy. -/
def StrongMono (m : ℝ) (f : E → E) : Prop :=
  ∀ x y : E, m * ‖x - y‖ ^ 2 ≤ ⟪f x - f y, x - y⟫_ℝ

/-- `m d² ≤ c d` with `d, c ≥ 0` and `m > 0` gives `d ≤ c / m`. -/
theorem le_div_of_mul_sq_le {m c d : ℝ} (hm : 0 < m) (hd : 0 ≤ d) (hc : 0 ≤ c) (h : m * d ^ 2 ≤ c * d) :
    d ≤ c / m := by
  rcases hd.eq_or_lt with h0 | hpos
  · rw [← h0]
    positivity
  · rw [le_div_iff₀ hm]
    nlinarith

/-- **THE SHIFT, PAIRWISE.** Strong monotonicity is used only between the two settled states compared, so the bound
holds on any region of the state space that contains both. -/
theorem settle_shift_of_pair {f G : E → E} {m ε : ℝ} {x₀ xε : E} (hm : 0 < m)
    (hf : m * ‖xε - x₀‖ ^ 2 ≤ ⟪f xε - f x₀, xε - x₀⟫_ℝ) (h0 : f x₀ = 0) (hε : f xε = ε • G xε) :
    ‖xε - x₀‖ ≤ |ε| * ‖G xε‖ / m := by
  refine le_div_of_mul_sq_le hm (norm_nonneg _) (by positivity) ?_
  calc m * ‖xε - x₀‖ ^ 2 ≤ ⟪f xε - f x₀, xε - x₀⟫_ℝ := hf
    _ = ε * ⟪G xε, xε - x₀⟫_ℝ := by rw [hε, h0, sub_zero, real_inner_smul_left]
    _ ≤ |ε * ⟪G xε, xε - x₀⟫_ℝ| := le_abs_self _
    _ = |ε| * |⟪G xε, xε - x₀⟫_ℝ| := abs_mul _ _
    _ ≤ |ε| * (‖G xε‖ * ‖xε - x₀‖) :=
        mul_le_mul_of_nonneg_left (abs_real_inner_le_norm _ _) (abs_nonneg _)
    _ = |ε| * ‖G xε‖ * ‖xε - x₀‖ := by ring

/-- **THE SHIFT.** If `F β x₀ = 0` (the body settled with the rhythm off) and `F β x_ε = ε G x_ε` (settled with the
rhythm at gain `ε`), then `‖x_ε − x₀‖ ≤ |ε| ‖G x_ε‖ / m`. -/
theorem settle_shift {F : ℝ → E → E} {G : E → E} {m β ε : ℝ} {x₀ xε : E} (hm : 0 < m)
    (hF : StrongMono m (F β)) (h0 : F β x₀ = 0) (hε : F β xε = ε • G xε) :
    ‖xε - x₀‖ ≤ |ε| * ‖G xε‖ / m :=
  settle_shift_of_pair hm (hF xε x₀) h0 hε

/-- **ONE SETTLED STATE.** A strongly monotone field has at most one zero (the `ε = 0` case of the shift). -/
theorem settle_unique {F : ℝ → E → E} {m β : ℝ} {x y : E} (hm : 0 < m) (hF : StrongMono m (F β))
    (hx : F β x = 0) (hy : F β y = 0) : x = y := by
  have h := settle_shift (G := fun _ => (0 : E)) (ε := 0) hm hF hy (by rw [hx, zero_smul])
  rw [abs_zero, zero_mul, zero_div] at h
  exact sub_eq_zero.mp (norm_le_zero_iff.mp h)

/-- **THE SHIFT, UNIFORMLY.** With `‖G x‖ ≤ g` for every state, the shift is at most `|ε| g / m`. -/
theorem settle_shift_le {F : ℝ → E → E} {G : E → E} {m β ε g : ℝ} {x₀ xε : E} (hm : 0 < m)
    (hF : StrongMono m (F β)) (hG : ∀ y, ‖G y‖ ≤ g) (h0 : F β x₀ = 0) (hε : F β xε = ε • G xε) :
    ‖xε - x₀‖ ≤ |ε| * g / m :=
  (settle_shift hm hF h0 hε).trans
    (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (hG xε) (abs_nonneg ε)) hm.le)

/-- **THE SHIFT AS GAIN TIMES RESIDUAL POWER.** At the rhythm-on settled state the directed field does the power
`⟪F β x_ε, G x_ε⟫ = ε ‖G x_ε‖²` against the body's restoring field, and the squared shift is at most the gain times
that power over `m²`. -/
theorem shift_sq_le_gain_mul_power {F : ℝ → E → E} {G : E → E} {m β ε : ℝ} {x₀ xε : E} (hm : 0 < m)
    (hF : StrongMono m (F β)) (h0 : F β x₀ = 0) (hε : F β xε = ε • G xε) :
    ⟪F β xε, G xε⟫_ℝ = ε * ‖G xε‖ ^ 2 ∧ ‖xε - x₀‖ ^ 2 ≤ ε * ⟪F β xε, G xε⟫_ℝ / m ^ 2 := by
  have hp : ⟪F β xε, G xε⟫_ℝ = ε * ‖G xε‖ ^ 2 := by
    rw [hε, real_inner_smul_left, real_inner_self_eq_norm_sq]
  refine ⟨hp, ?_⟩
  have h2 : ‖xε - x₀‖ ^ 2 ≤ (|ε| * ‖G xε‖ / m) ^ 2 :=
    pow_le_pow_left₀ (norm_nonneg _) (settle_shift hm hF h0 hε) 2
  rw [hp]
  calc ‖xε - x₀‖ ^ 2 ≤ (|ε| * ‖G xε‖ / m) ^ 2 := h2
    _ = ε * (ε * ‖G xε‖ ^ 2) / m ^ 2 := by rw [div_pow, mul_pow, sq_abs]; ring

/-! ## Part B — the EP contrast's bias -/

/-- The symmetric EP contrast of an observable `φ` along a family `s` of states indexed by the nudge:
`(φ (s β) − φ (s (−β))) / (2β)`. -/
noncomputable def contrast (φ : E → ℝ) (s : ℝ → E) (β : ℝ) : ℝ := (φ (s β) - φ (s (-β))) / (2 * β)

/-- The EP contrast with the rhythm running at gain `ε`: `x ε b` is the settled state under nudge `b` with the rhythm at
gain `ε` (`F b (x ε b) = ε • G (x ε b)`). -/
noncomputable def epContrast (φ : E → ℝ) (x : ℝ → ℝ → E) (β ε : ℝ) : ℝ := contrast φ (x ε) β

omit [NormedAddCommGroup E] [InnerProductSpace ℝ E] in
/-- With the rhythm off, the EP contrast IS NudgeNoise's symmetric estimator of the measured response `b ↦ φ (x 0 b)`. -/
theorem epContrast_zero_eq_estSym (φ : E → ℝ) (x : ℝ → ℝ → E) (β : ℝ) :
    epContrast φ x β 0 = NudgeNoise.estSym (fun b => φ (x 0 b)) β := rfl

/-- **THE RHYTHM'S LEAK INTO EP.** With the body strongly monotone (curvature `m`) under both nudges, the directed field
bounded by `g` and the reading `L`-Lipschitz, the contrast with the rhythm at gain `ε` differs from the rhythm-off
contrast by at most `L |ε| g / (m β)`. -/
theorem ep_bias_le {F : ℝ → E → E} {G : E → E} {φ : E → ℝ} {x : ℝ → ℝ → E} {m L g β ε : ℝ}
    (hm : 0 < m) (hβ : 0 < β) (hL : 0 ≤ L) (hφ : ∀ y z, |φ y - φ z| ≤ L * ‖y - z‖)
    (hG : ∀ y, ‖G y‖ ≤ g)
    (hF : ∀ b ∈ ({β, -β} : Set ℝ), StrongMono m (F b))
    (hx : ∀ b ∈ ({β, -β} : Set ℝ), F b (x ε b) = ε • G (x ε b) ∧ F b (x 0 b) = 0) :
    |epContrast φ x β ε - epContrast φ x β 0| ≤ L * |ε| * g / (m * β) := by
  have hbp : β ∈ ({β, -β} : Set ℝ) := Set.mem_insert _ _
  have hbn : -β ∈ ({β, -β} : Set ℝ) := Set.mem_insert_of_mem _ (Set.mem_singleton _)
  have hshp := settle_shift_le hm (hF β hbp) hG (hx β hbp).2 (hx β hbp).1
  have hshn := settle_shift_le hm (hF (-β) hbn) hG (hx (-β) hbn).2 (hx (-β) hbn).1
  have e : epContrast φ x β ε - epContrast φ x β 0 =
      ((φ (x ε β) - φ (x 0 β)) - (φ (x ε (-β)) - φ (x 0 (-β)))) / (2 * β) := by
    unfold epContrast contrast
    ring
  have hm0 := hm.ne'
  have hβ0 := hβ.ne'
  rw [e, abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 * β), div_le_iff₀ (by positivity)]
  calc |(φ (x ε β) - φ (x 0 β)) - (φ (x ε (-β)) - φ (x 0 (-β)))|
      ≤ |φ (x ε β) - φ (x 0 β)| + |φ (x ε (-β)) - φ (x 0 (-β))| := abs_sub _ _
    _ ≤ L * ‖x ε β - x 0 β‖ + L * ‖x ε (-β) - x 0 (-β)‖ := add_le_add (hφ _ _) (hφ _ _)
    _ ≤ L * (|ε| * g / m) + L * (|ε| * g / m) :=
        add_le_add (mul_le_mul_of_nonneg_left hshp hL) (mul_le_mul_of_nonneg_left hshn hL)
    _ = L * |ε| * g / (m * β) * (2 * β) := by
        field_simp
        ring

/-- The shear's sign: `1` on `[0, ∞)`, `−1` below (used by `ep_bias_sharp`). -/
noncomputable def shearSign (b : ℝ) : ℝ := if 0 ≤ b then 1 else -1

/-- **THE LEAK BOUND IS SHARP.** In the plane (`E = ℂ`): the body `F b z = m z − b` (curvature exactly `m`), the shear
`G z = s(Re z) g i` (it pushes up on the right half-plane and down on the left), the reading `φ z = L Im z` and the
settled states `x ε b = (b + ε s(b) g i)/m` meet every hypothesis of `ep_bias_le`, and the bias is exactly
`L |ε| g / (m β)`. -/
theorem ep_bias_sharp {m L g β ε : ℝ} (hm : 0 < m) (hβ : 0 < β) (hL : 0 ≤ L) (hg : 0 ≤ g) :
    ∃ (F : ℝ → ℂ → ℂ) (G : ℂ → ℂ) (φ : ℂ → ℝ) (x : ℝ → ℝ → ℂ),
      (∀ b, StrongMono m (F b)) ∧ (∀ y z, |φ y - φ z| ≤ L * ‖y - z‖) ∧ (∀ y, ‖G y‖ ≤ g) ∧
      (∀ e b, F b (x e b) = e • G (x e b)) ∧
      |epContrast φ x β ε - epContrast φ x β 0| = L * |ε| * g / (m * β) := by
  have hre : ∀ e b : ℝ, (m⁻¹ • ((b : ℂ) + (e * shearSign b * g) • Complex.I)).re = m⁻¹ * b := by
    intro e b
    simp
  have him : ∀ e b : ℝ, (m⁻¹ • ((b : ℂ) + (e * shearSign b * g) • Complex.I)).im = m⁻¹ * (e * shearSign b * g) := by
    intro e b
    simp
  have hsign : ∀ b : ℝ, shearSign (m⁻¹ * b) = shearSign b := by
    intro b
    unfold shearSign
    have hiff : 0 ≤ m⁻¹ * b ↔ 0 ≤ b := by
      constructor
      · intro h
        by_contra hb
        have : m⁻¹ * b < 0 := mul_neg_of_pos_of_neg (inv_pos.mpr hm) (not_le.mp hb)
        linarith
      · intro h
        positivity
    simp only [hiff]
  refine ⟨fun b z => m • z - (b : ℂ), fun z => (shearSign z.re * g) • Complex.I, fun z => L * z.im,
    fun e b => m⁻¹ • ((b : ℂ) + (e * shearSign b * g) • Complex.I), ?_, ?_, ?_, ?_, ?_⟩
  · intro b y z
    show m * ‖y - z‖ ^ 2 ≤ ⟪(m • y - (b : ℂ)) - (m • z - (b : ℂ)), y - z⟫_ℝ
    rw [sub_sub_sub_cancel_right, ← smul_sub, real_inner_smul_left, real_inner_self_eq_norm_sq]
  · intro y z
    show |L * y.im - L * z.im| ≤ L * ‖y - z‖
    rw [← mul_sub, abs_mul, abs_of_nonneg hL, ← Complex.sub_im]
    exact mul_le_mul_of_nonneg_left (Complex.abs_im_le_norm _) hL
  · intro y
    show ‖(shearSign y.re * g) • Complex.I‖ ≤ g
    rw [norm_smul, Complex.norm_I, mul_one, Real.norm_eq_abs, abs_mul, abs_of_nonneg hg]
    have h1 : |shearSign y.re| = 1 := by
      unfold shearSign
      split_ifs <;> simp
    rw [h1, one_mul]
  · intro e b
    show m • m⁻¹ • ((b : ℂ) + (e * shearSign b * g) • Complex.I) - (b : ℂ) =
      e • ((shearSign (m⁻¹ • ((b : ℂ) + (e * shearSign b * g) • Complex.I)).re * g) • Complex.I)
    rw [hre, hsign, smul_smul, mul_inv_cancel₀ hm.ne', one_smul, add_sub_cancel_left, smul_smul]
    congr 1
    ring
  · have hsp : shearSign β = 1 := if_pos hβ.le
    have hsn : shearSign (-β) = -1 := if_neg (not_le.mpr (by linarith))
    have hval : epContrast (fun z : ℂ => L * z.im)
        (fun e b => m⁻¹ • ((b : ℂ) + (e * shearSign b * g) • Complex.I)) β ε -
        epContrast (fun z : ℂ => L * z.im)
        (fun e b => m⁻¹ • ((b : ℂ) + (e * shearSign b * g) • Complex.I)) β 0 = L * ε * g / (m * β) := by
      unfold epContrast contrast
      simp only [him]
      rw [hsp, hsn]
      field_simp
      ring
    rw [hval, abs_div, abs_mul, abs_mul, abs_of_nonneg hL, abs_of_nonneg hg, abs_of_pos (mul_pos hm hβ)]

/-- **GATED OFF, EP IS EXACT** (EPAlternation's contract, in this file's terms). In an EP measurement slot the directed
gain is `effectiveGain = 0`; a body settled with the rhythm at that gain sits exactly at the reciprocal body's settled
state (a strongly monotone field has one zero), so its EP contrast IS the reciprocal contrast, whatever the rhythm's
field `G`: zero bias. -/
theorem ep_alternation_exact {F : ℝ → E → E} {G : E → E} {φ : E → ℝ} {x : ℝ → ℝ → E} {xr : ℝ → E} {m β : ℝ}
    (slot : EPAlternationSlot) (hslot : ∃ phase, slot = .measurement phase) (hm : 0 < m)
    (hF : ∀ b ∈ ({β, -β} : Set ℝ), StrongMono m (F b))
    (hx : ∀ b ∈ ({β, -β} : Set ℝ),
      F b (x slot.effectiveGain b) = slot.effectiveGain • G (x slot.effectiveGain b))
    (hxr : ∀ b ∈ ({β, -β} : Set ℝ), F b (xr b) = 0) :
    slot.effectiveGain = 0 ∧ epContrast φ x β slot.effectiveGain = contrast φ xr β := by
  obtain ⟨phase, rfl⟩ := hslot
  have hg : (EPAlternationSlot.measurement phase).effectiveGain = 0 := rfl
  refine ⟨hg, ?_⟩
  rw [hg] at hx ⊢
  have e : ∀ b ∈ ({β, -β} : Set ℝ), x 0 b = xr b := fun b hb =>
    settle_unique hm (hF b hb) (by rw [hx b hb, zero_smul]) (hxr b hb)
  unfold epContrast contrast
  rw [e β (Set.mem_insert _ _), e (-β) (Set.mem_insert_of_mem _ (Set.mem_singleton _))]

/-- **THE ORGANISM'S PHASE FIELD IS OF THIS FORM.** NonreciprocalFlow's gain-controlled field
`−½ ∇E_K + ε D_{K⁻}`, with a nudge field `ν` subtracted, vanishes exactly where `½ ∇E_K + ν = ε D_{K⁻}`: the model's
`F = ε G` with `F = ½ ∇E_K + ν` (energy gradient plus nudge), `G` the antisymmetric direct flow, `ε` the directed
gain. -/
theorem gainControlled_settled_iff {n : ℕ} (ε : ℝ) (K : Fin n → Fin n → ℝ)
    (ν : EuclideanSpace ℝ (Fin n) → EuclideanSpace ℝ (Fin n)) (ϑ : EuclideanSpace ℝ (Fin n)) :
    gainControlledNonreciprocalFlow ε K ϑ - ν ϑ = 0 ↔
      (1 / 2 : ℝ) • kuramotoGrad K ϑ + ν ϑ = ε • directNonreciprocalFlow (antisymPart K) ϑ := by
  rw [gainControlledNonreciprocalFlow, sub_eq_zero]
  constructor <;> intro h
  · rw [← h]
    module
  · rw [← h]
    module

/-- **IN A MEASUREMENT SLOT THE PHASE BODY SETTLES WHERE THE RECIPROCAL ENERGY IS STATIONARY.** With EPAlternation's
inert gain (`inert_gain_flow_eq_symmetric`), the scheduled gain-controlled field vanishes exactly where `∇E_K = 0`,
whatever gain the actuation slots carry. -/
theorem measurement_slot_settles_reciprocal {n : ℕ} (phase : EPMeasurementPhase) (K : Fin n → Fin n → ℝ)
    (ϑ : EuclideanSpace ℝ (Fin n)) :
    gainControlledNonreciprocalFlow (EPAlternationSlot.measurement phase).effectiveGain K ϑ = 0 ↔
      kuramotoGrad K ϑ = 0 := by
  have h := inert_gain_flow_eq_symmetric K ϑ
  show gainControlledNonreciprocalFlow 0 K ϑ = 0 ↔ kuramotoGrad K ϑ = 0
  rw [h.1, h.2, smul_eq_zero]
  norm_num

/-- **IN NonreciprocalFlow's TERMS: GAIN TIMES RESIDUAL POWER.** For the organism's free phase (`F = ½ ∇E_K`,
`G = D_{K⁻}`), at a zero `ϑ_ε` of the gain-controlled field the residual power is `P = 2ε ‖G‖²`, and if `½ ∇E_K` has
curvature at least `m` between `ϑ_ε` and the reciprocal settled state `ϑ₀`, then `‖ϑ_ε − ϑ₀‖² ≤ ε P / (2 m²)`. (A zero
of the gain-controlled field need not exist: a collective drift of the phases leaves it none; see SCOPE.) -/
theorem kuramoto_shift_sq_le {n : ℕ} {K : Fin n → Fin n → ℝ} {m ε : ℝ}
    {ϑ₀ ϑε : EuclideanSpace ℝ (Fin n)} (hm : 0 < m)
    (hcurv : m * ‖ϑε - ϑ₀‖ ^ 2 ≤
      ⟪(1 / 2 : ℝ) • kuramotoGrad K ϑε - (1 / 2 : ℝ) • kuramotoGrad K ϑ₀, ϑε - ϑ₀⟫_ℝ)
    (h0 : gainControlledNonreciprocalFlow 0 K ϑ₀ = 0) (hε : gainControlledNonreciprocalFlow ε K ϑε = 0) :
    nonreciprocalResidualPower K ϑε = 2 * ε * ‖directNonreciprocalFlow (antisymPart K) ϑε‖ ^ 2 ∧
      ‖ϑε - ϑ₀‖ ^ 2 ≤ ε * nonreciprocalResidualPower K ϑε / (2 * m ^ 2) := by
  have hset : ∀ (e : ℝ) (ϑ : EuclideanSpace ℝ (Fin n)), gainControlledNonreciprocalFlow e K ϑ = 0 →
      (1 / 2 : ℝ) • kuramotoGrad K ϑ = e • directNonreciprocalFlow (antisymPart K) ϑ := by
    intro e ϑ h
    have := (gainControlled_settled_iff e K (fun _ => 0) ϑ).mp (by rw [h, sub_zero])
    rwa [add_zero] at this
  have hε' := hset ε ϑε hε
  have h0' := hset 0 ϑ₀ h0
  rw [zero_smul] at h0'
  have hgrad : kuramotoGrad K ϑε = (2 * ε) • directNonreciprocalFlow (antisymPart K) ϑε := by
    calc kuramotoGrad K ϑε = (2 : ℝ) • ((1 / 2 : ℝ) • kuramotoGrad K ϑε) := by
          rw [smul_smul]
          norm_num
      _ = (2 : ℝ) • (ε • directNonreciprocalFlow (antisymPart K) ϑε) := by rw [hε']
      _ = (2 * ε) • directNonreciprocalFlow (antisymPart K) ϑε := by rw [smul_smul]
  have hP : nonreciprocalResidualPower K ϑε = 2 * ε * ‖directNonreciprocalFlow (antisymPart K) ϑε‖ ^ 2 := by
    rw [nonreciprocalResidualPower, hgrad, real_inner_smul_left, real_inner_self_eq_norm_sq]
  refine ⟨hP, ?_⟩
  have hshift := settle_shift_of_pair (f := fun ϑ => (1 / 2 : ℝ) • kuramotoGrad K ϑ)
    (G := directNonreciprocalFlow (antisymPart K)) hm hcurv h0' hε'
  have h2 := pow_le_pow_left₀ (norm_nonneg _) hshift 2
  rw [hP]
  calc ‖ϑε - ϑ₀‖ ^ 2 ≤ (|ε| * ‖directNonreciprocalFlow (antisymPart K) ϑε‖ / m) ^ 2 := h2
    _ = ε * (2 * ε * ‖directNonreciprocalFlow (antisymPart K) ϑε‖ ^ 2) / (2 * m ^ 2) := by
        rw [div_pow, mul_pow, sq_abs]
        ring

/-! ### The nudge trade-off with the rhythm running -/

/-- The weight of the `1/β` side of the write's error: the noise's `√(σ²/2)` (NudgeNoise.symNoise_eq) plus the rhythm's
leak `L |ε| g / m`. -/
noncomputable def leakWeight (σsq L g m ε : ℝ) : ℝ := Real.sqrt (σsq / 2) + L * |ε| * g / m

/-- The write's error bound at nudge `β`: the nudge bias `M β²` plus the `1/β` side `w / β`. -/
noncomputable def leakCost (M w β : ℝ) : ℝ := M * β ^ 2 + w / β

/-- **THE NUDGE TRADE-OFF MOVES.** If the rhythm-off response `b ↦ φ (x 0 b)` is `a₀ + s b + c b² + r(b)` with a cubic
remainder `|r(b)| ≤ M |b|³` (NudgeNoise), the write's bias with the rhythm at gain `ε`, plus the noise standard
deviation `√(symVar σ² β)` of two independent windows of variance `σ²`, is at most
`M β² + (√(σ²/2) + L |ε| g / m) / β`; so is `√(bias² + variance)`. The rhythm's leak adds to the `1/β` side. -/
theorem leak_like_noise {F : ℝ → E → E} {G : E → E} {φ : E → ℝ} {x : ℝ → ℝ → E} {r : ℝ → ℝ}
    {m L g β ε a0 s c M σsq : ℝ}
    (hm : 0 < m) (hβ : 0 < β) (hL : 0 ≤ L) (hσ : 0 ≤ σsq)
    (hφ : ∀ y z, |φ y - φ z| ≤ L * ‖y - z‖) (hG : ∀ y, ‖G y‖ ≤ g)
    (hF : ∀ b ∈ ({β, -β} : Set ℝ), StrongMono m (F b))
    (hx : ∀ b ∈ ({β, -β} : Set ℝ), F b (x ε b) = ε • G (x ε b) ∧ F b (x 0 b) = 0)
    (hA : ∀ b, φ (x 0 b) = a0 + s * b + c * b ^ 2 + r b) (hr : ∀ b, |r b| ≤ M * |b| ^ 3) :
    |epContrast φ x β ε - s| + Real.sqrt (NudgeNoise.symVar σsq β) ≤
        leakCost M (leakWeight σsq L g m ε) β ∧
      Real.sqrt ((epContrast φ x β ε - s) ^ 2 + NudgeNoise.symVar σsq β) ≤
        leakCost M (leakWeight σsq L g m ε) β := by
  have hleak := ep_bias_le hm hβ hL hφ hG hF hx
  have hnudge : |epContrast φ x β 0 - s| ≤ M * β ^ 2 := by
    rw [epContrast_zero_eq_estSym]
    exact NudgeNoise.estSym_bias_le (A := fun b => φ (x 0 b)) hA hr hβ
  have hsd : Real.sqrt (NudgeNoise.symVar σsq β) = Real.sqrt (σsq / 2) / β := NudgeNoise.symNoise_eq hβ
  have htri : |epContrast φ x β ε - s| ≤
      |epContrast φ x β ε - epContrast φ x β 0| + |epContrast φ x β 0 - s| := abs_sub_le _ _ _
  have e : leakCost M (leakWeight σsq L g m ε) β =
      M * β ^ 2 + L * |ε| * g / (m * β) + Real.sqrt (σsq / 2) / β := by
    unfold leakCost leakWeight
    rw [add_div, div_div]
    ring
  have hsum : |epContrast φ x β ε - s| + Real.sqrt (NudgeNoise.symVar σsq β) ≤
      leakCost M (leakWeight σsq L g m ε) β := by
    rw [hsd, e]
    linarith
  refine ⟨hsum, ?_⟩
  have hv : 0 ≤ NudgeNoise.symVar σsq β := by
    rw [NudgeNoise.symVar_eq]
    positivity
  refine le_trans ?_ hsum
  rw [Real.sqrt_le_left (by positivity)]
  have hsq := Real.sq_sqrt hv
  nlinarith [abs_nonneg (epContrast φ x β ε - s), Real.sqrt_nonneg (NudgeNoise.symVar σsq β),
    sq_abs (epContrast φ x β ε - s)]

open MeasureTheory ProbabilityTheory in
/-- **THE WRITE'S ROOT-MEAN-SQUARE ERROR.** Let the two nudged windows be independent square-integrable readings `X`
(nudge `+β`) and `Y` (nudge `−β`) whose means are the settled readings `φ (x ε (±β))` and whose variances are `σ²`.
Then the write `W = (X − Y)/(2β)` has mean-square error `E[(W − s)²] = σ²/(2β²) + (epContrast φ x β ε − s)²` (its
variance, NudgeNoise's `symVar`, plus its squared bias), and its root-mean-square error is at most
`M β² + (√(σ²/2) + L |ε| g / m) / β`. -/
theorem leak_rms_le {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ] {X Y : Ω → ℝ}
    {F : ℝ → E → E} {G : E → E} {φ : E → ℝ} {x : ℝ → ℝ → E} {r : ℝ → ℝ}
    {m L g β ε a0 s c M σsq : ℝ}
    (hm : 0 < m) (hβ : 0 < β) (hL : 0 ≤ L)
    (hφ : ∀ y z, |φ y - φ z| ≤ L * ‖y - z‖) (hG : ∀ y, ‖G y‖ ≤ g)
    (hF : ∀ b ∈ ({β, -β} : Set ℝ), StrongMono m (F b))
    (hx : ∀ b ∈ ({β, -β} : Set ℝ), F b (x ε b) = ε • G (x ε b) ∧ F b (x 0 b) = 0)
    (hA : ∀ b, φ (x 0 b) = a0 + s * b + c * b ^ 2 + r b) (hr : ∀ b, |r b| ≤ M * |b| ^ 3)
    (hX : MemLp X 2 μ) (hY : MemLp Y 2 μ) (hXY : IndepFun X Y μ)
    (hVX : variance X μ = σsq) (hVY : variance Y μ = σsq)
    (hEX : μ[X] = φ (x ε β)) (hEY : μ[Y] = φ (x ε (-β))) :
    μ[fun ω => ((X ω - Y ω) / (2 * β) - s) ^ 2] =
        NudgeNoise.symVar σsq β + (epContrast φ x β ε - s) ^ 2 ∧
      Real.sqrt (μ[fun ω => ((X ω - Y ω) / (2 * β) - s) ^ 2]) ≤
        leakCost M (leakWeight σsq L g m ε) β := by
  have hσ : 0 ≤ σsq := hVX ▸ variance_nonneg X μ
  have hW : MemLp (fun ω => (X ω - Y ω) / (2 * β)) 2 μ := by
    have := (hX.sub hY).mul_const (2 * β)⁻¹
    simpa [div_eq_mul_inv] using this
  have hEW : μ[fun ω => (X ω - Y ω) / (2 * β)] = epContrast φ x β ε := by
    rw [integral_div, integral_sub (hX.integrable one_le_two) (hY.integrable one_le_two), hEX, hEY]
    rfl
  have hVW : variance (fun ω => (X ω - Y ω) / (2 * β)) μ = NudgeNoise.symVar σsq β :=
    NudgeNoise.var_symEstimator hX hY hXY hVX hVY
  have hZ : MemLp (fun ω => (X ω - Y ω) / (2 * β) - s) 2 μ := hW.sub (memLp_const s)
  have h2 : μ[fun ω => (X ω - Y ω) / (2 * β) - s] = epContrast φ x β ε - s := by
    rw [integral_sub (hW.integrable one_le_two) (integrable_const s), hEW]
    simp
  have h1 : variance (fun ω => (X ω - Y ω) / (2 * β) - s) μ =
      μ[fun ω => ((X ω - Y ω) / (2 * β) - s) ^ 2] - (μ[fun ω => (X ω - Y ω) / (2 * β) - s]) ^ 2 :=
    variance_eq_sub hZ
  rw [variance_sub_const hW.aestronglyMeasurable, hVW, h2] at h1
  have hmse : μ[fun ω => ((X ω - Y ω) / (2 * β) - s) ^ 2] =
      NudgeNoise.symVar σsq β + (epContrast φ x β ε - s) ^ 2 := by
    linarith
  refine ⟨hmse, ?_⟩
  rw [hmse, add_comm]
  exact (leak_like_noise hm hβ hL hσ hφ hG hF hx hA hr).2

/-- **THE IDENTITY.** With `w = 2 M β*³`: `cost(β) − cost(β*) = M (β − β*)² (β + 2β*) / β`. -/
theorem leakCost_sub_eq {M w b bs : ℝ} (hb : b ≠ 0) (hw : w = 2 * M * bs ^ 3) :
    leakCost M w b - leakCost M w bs = M * (b - bs) ^ 2 * (b + 2 * bs) / b := by
  subst hw
  unfold leakCost
  field_simp
  ring

/-- The nudge `β*` with `2 M β*³ = w` minimizes `M β² + w/β` over `β > 0`. -/
theorem leakCost_optimal {M w b bs : ℝ} (hM : 0 ≤ M) (hb : 0 < b) (hbs : 0 < bs) (hw : w = 2 * M * bs ^ 3) :
    leakCost M w bs ≤ leakCost M w b := by
  have h := leakCost_sub_eq hb.ne' hw
  have hnn : 0 ≤ M * (b - bs) ^ 2 * (b + 2 * bs) / b := by positivity
  linarith

/-- For `M > 0` the optimum is strict: every other nudge costs strictly more. -/
theorem leakCost_optimal_strict {M w b bs : ℝ} (hM : 0 < M) (hb : 0 < b) (hbs : 0 < bs)
    (hw : w = 2 * M * bs ^ 3) (hne : b ≠ bs) : leakCost M w bs < leakCost M w b := by
  have h := leakCost_sub_eq hb.ne' hw
  have hd : b - bs ≠ 0 := sub_ne_zero.mpr hne
  have hpos : 0 < M * (b - bs) ^ 2 * (b + 2 * bs) / b := by positivity
  linarith

/-- For `M > 0` and `w > 0` the minimizer is the positive real `β* = (w/(2M))^{1/3}`. -/
theorem exists_leak_optimal_nudge {M w : ℝ} (hM : 0 < M) (hw : 0 < w) :
    ∃ bs > 0, 2 * M * bs ^ 3 = w ∧ ∀ b > 0, leakCost M w bs ≤ leakCost M w b := by
  have hq : 0 < w / (2 * M) := by positivity
  have hcube : ((w / (2 * M)) ^ (((3 : ℕ) : ℝ)⁻¹)) ^ 3 = w / (2 * M) :=
    Real.rpow_inv_natCast_pow hq.le (by norm_num)
  have hM0 := hM.ne'
  refine ⟨(w / (2 * M)) ^ (((3 : ℕ) : ℝ)⁻¹), Real.rpow_pos_of_pos hq _, ?_, ?_⟩
  · rw [hcube]
    field_simp
  · intro b hb
    refine leakCost_optimal hM.le hb (Real.rpow_pos_of_pos hq _) ?_
    rw [hcube]
    field_simp

/-- **THE MINIMIZER.** For `M, w > 0`, a nudge `β > 0` minimizes `M β² + w/β` over `β > 0` exactly when
`2 M β³ = w`. -/
theorem leakCost_minimizer_iff {M w b : ℝ} (hM : 0 < M) (hw : 0 < w) (hb : 0 < b) :
    (∀ β > 0, leakCost M w b ≤ leakCost M w β) ↔ 2 * M * b ^ 3 = w := by
  constructor
  · intro hmin
    obtain ⟨bs, hbs, hbs3, -⟩ := exists_leak_optimal_nudge hM hw
    by_contra hne
    have hb_ne : b ≠ bs := by
      rintro rfl
      exact hne hbs3
    have h1 := leakCost_optimal_strict hM hb hbs hbs3.symm hb_ne
    have h2 := hmin bs hbs
    linarith
  · intro h β hβ
    exact leakCost_optimal hM.le hβ hb h.symm

/-- The `1/β` weight is positive whenever the windows are noisy (`σ² > 0`). -/
theorem leakWeight_pos {σsq L g m ε : ℝ} (hσ : 0 < σsq) (hLg : 0 ≤ L * g) (hm : 0 < m) :
    0 < leakWeight σsq L g m ε := by
  unfold leakWeight
  have h1 : 0 < Real.sqrt (σsq / 2) := Real.sqrt_pos.mpr (by positivity)
  have h2 : 0 ≤ L * |ε| * g / m := by
    rw [show L * |ε| * g = |ε| * (L * g) by ring]
    exact div_nonneg (mul_nonneg (abs_nonneg ε) hLg) hm.le
  linarith

/-- **THE OPTIMAL NUDGE WITH THE RHYTHM RUNNING.** A nudge `β > 0` minimizes the bound at gain `ε` exactly when
`2 M β³ = √(σ²/2) + L |ε| g / m`: the cube of the optimal nudge grows linearly in the directed gain. -/
theorem optimal_nudge_cube {M σsq L g m ε b : ℝ} (hM : 0 < M) (hσ : 0 < σsq) (hLg : 0 ≤ L * g) (hm : 0 < m)
    (hb : 0 < b) :
    (∀ β > 0, leakCost M (leakWeight σsq L g m ε) b ≤ leakCost M (leakWeight σsq L g m ε) β) ↔
      2 * M * b ^ 3 = Real.sqrt (σsq / 2) + L * |ε| * g / m :=
  leakCost_minimizer_iff hM (leakWeight_pos hσ hLg hm) hb

/-- **THE OPTIMAL NUDGE GROWS WITH THE RHYTHM'S GAIN.** For `L g > 0`, the nudge minimizing the bound at gain `ε₁` is
strictly smaller than the one at a larger gain `|ε₂| > |ε₁|`. -/
theorem optimal_nudge_grows {M σsq L g m ε₁ ε₂ b₁ b₂ : ℝ} (hM : 0 < M) (hσ : 0 < σsq) (hm : 0 < m)
    (hLg : 0 < L * g) (hb₁ : 0 < b₁) (hb₂ : 0 < b₂)
    (h₁ : ∀ β > 0, leakCost M (leakWeight σsq L g m ε₁) b₁ ≤ leakCost M (leakWeight σsq L g m ε₁) β)
    (h₂ : ∀ β > 0, leakCost M (leakWeight σsq L g m ε₂) b₂ ≤ leakCost M (leakWeight σsq L g m ε₂) β)
    (hε : |ε₁| < |ε₂|) : b₁ < b₂ := by
  have e₁ := (optimal_nudge_cube hM hσ hLg.le hm hb₁).mp h₁
  have e₂ := (optimal_nudge_cube hM hσ hLg.le hm hb₂).mp h₂
  have hw : L * |ε₁| * g / m < L * |ε₂| * g / m := by
    apply div_lt_div_of_pos_right _ hm
    nlinarith
  have hcube : b₁ ^ 3 < b₂ ^ 3 := by nlinarith
  exact lt_of_pow_lt_pow_left₀ 3 hb₂.le hcube

/-- **THE PRICE OF RUNNING THE RHYTHM.** At the optimal nudge (`2 M β*³ = w`) the bound is `3 M β*²` and its cube is
`27 M w² / 4`: the best achievable bound grows as `w^{2/3}`. With `w₀ = √(σ²/2)` (rhythm gated off) and
`w_ε = w₀ + L |ε| g / m` (running), letting the rhythm run multiplies the best bound by `(w_ε / w₀)^{2/3}`. -/
theorem optimal_cost_cube {M w bs : ℝ} (hbs : 0 < bs) (hw : 2 * M * bs ^ 3 = w) :
    leakCost M w bs = 3 * M * bs ^ 2 ∧ leakCost M w bs ^ 3 = 27 * M * w ^ 2 / 4 := by
  have hdiv : 2 * M * bs ^ 3 / bs = 2 * M * bs ^ 2 := by
    rw [div_eq_iff hbs.ne']
    ring
  have h1 : leakCost M w bs = 3 * M * bs ^ 2 := by
    unfold leakCost
    rw [← hw, hdiv]
    ring
  refine ⟨h1, ?_⟩
  rw [h1, ← hw]
  ring

/-- The leak `L |ε| g / (m β)` is at most `δ` whenever `|ε| ≤ δ m β / (L g)`. -/
theorem leak_le_of_gain_le {L g m β ε δ : ℝ} (hm : 0 < m) (hβ : 0 < β) (hL : 0 ≤ L) (hg : 0 ≤ g) (hδ : 0 ≤ δ)
    (hε : |ε| ≤ δ * m * β / (L * g)) : L * |ε| * g / (m * β) ≤ δ := by
  rw [div_le_iff₀ (by positivity)]
  rcases (mul_nonneg hL hg).eq_or_lt with h0 | hpos
  · rw [show L * |ε| * g = |ε| * (L * g) by ring, ← h0, mul_zero]
    positivity
  · rw [le_div_iff₀ hpos] at hε
    nlinarith [abs_nonneg ε]

/-- **THE GAIN BUDGET.** The rhythm's leak into the EP contrast stays below a tolerance `δ ≥ 0` whenever
`|ε| ≤ δ m β / (L g)`. -/
theorem gain_budget {F : ℝ → E → E} {G : E → E} {φ : E → ℝ} {x : ℝ → ℝ → E} {m L g β ε δ : ℝ}
    (hm : 0 < m) (hβ : 0 < β) (hL : 0 ≤ L) (hφ : ∀ y z, |φ y - φ z| ≤ L * ‖y - z‖)
    (hG : ∀ y, ‖G y‖ ≤ g)
    (hF : ∀ b ∈ ({β, -β} : Set ℝ), StrongMono m (F b))
    (hx : ∀ b ∈ ({β, -β} : Set ℝ), F b (x ε b) = ε • G (x ε b) ∧ F b (x 0 b) = 0)
    (hδ : 0 ≤ δ) (hε : |ε| ≤ δ * m * β / (L * g)) :
    |epContrast φ x β ε - epContrast φ x β 0| ≤ δ :=
  (ep_bias_le hm hβ hL hφ hG hF hx).trans
    (leak_le_of_gain_le hm hβ hL ((norm_nonneg _).trans (hG 0)) hδ hε)

/-! ## Part C — a pure rotation: the sharper linear law -/

/-- **A ROTATION NEVER SOFTENS THE CURVATURE.** For a skew `A` (`⟪A x, x⟫ = 0`),
`⟪(H − ε A) x, x⟫ = ⟪H x, x⟫ ≥ m ‖x‖²` for every gain `ε`. -/
theorem rotation_keeps_coercive {H A : E →L[ℝ] E} {m : ℝ} (hH : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪H z, z⟫_ℝ)
    (hA : ∀ z, ⟪A z, z⟫_ℝ = 0) (ε : ℝ) (z : E) :
    ⟪(H - ε • A) z, z⟫_ℝ = ⟪H z, z⟫_ℝ ∧ m * ‖z‖ ^ 2 ≤ ⟪(H - ε • A) z, z⟫_ℝ := by
  have e : ⟪(H - ε • A) z, z⟫_ℝ = ⟪H z, z⟫_ℝ := by
    rw [ContinuousLinearMap.sub_apply, ContinuousLinearMap.smul_apply, inner_sub_left, real_inner_smul_left,
      hA, mul_zero, sub_zero]
  refine ⟨e, ?_⟩
  rw [e]
  exact hH z

/-- A coercive map is bounded below: `m ‖z‖² ≤ ⟪T z, z⟫` gives `‖z‖ ≤ ‖T z‖ / m`. -/
theorem coercive_norm_le {T : E →L[ℝ] E} {m : ℝ} (hm : 0 < m) (hT : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪T z, z⟫_ℝ) (z : E) :
    ‖z‖ ≤ ‖T z‖ / m :=
  le_div_of_mul_sq_le hm (norm_nonneg _) (norm_nonneg _) ((hT z).trans (real_inner_le_norm _ _))

/-- **ONE SETTLED STATE AT EVERY GAIN.** With a rotation running, the linear body still has at most one settled state:
`(H − ε A) u = (H − ε A) v` forces `u = v`, for every `ε`. -/
theorem rotation_settle_unique {H A : E →L[ℝ] E} {m ε : ℝ} {u v : E} (hm : 0 < m)
    (hH : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪H z, z⟫_ℝ) (hA : ∀ z, ⟪A z, z⟫_ℝ = 0)
    (huv : (H - ε • A) u = (H - ε • A) v) : u = v := by
  have h := coercive_norm_le hm (fun z => (rotation_keeps_coercive hH hA ε z).2) (u - v)
  rw [map_sub, huv, sub_self, norm_zero, zero_div] at h
  exact sub_eq_zero.mp (norm_le_zero_iff.mp h)

/-- **THE ROTATION'S SHIFT.** For a coercive `H` and a skew `A` with `‖A x‖ ≤ a ‖x‖`, the solutions of
`(H − ε A) x_ε = y` and `H x₀ = y` satisfy `‖x_ε − x₀‖ ≤ |ε| a ‖y‖ / m²`, for every gain `ε`. -/
theorem rotation_shift {H A : E →L[ℝ] E} {m a ε : ℝ} {y xε x₀ : E} (hm : 0 < m)
    (hH : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪H z, z⟫_ℝ) (hA : ∀ z, ⟪A z, z⟫_ℝ = 0) (ha : ∀ z, ‖A z‖ ≤ a * ‖z‖)
    (hε : (H - ε • A) xε = y) (h0 : H x₀ = y) :
    ‖xε - x₀‖ ≤ |ε| * a * ‖y‖ / m ^ 2 := by
  -- the body's field `z ↦ H z − y` has curvature `m`; the rhythm's field is `ε A`
  have hshift : ‖xε - x₀‖ ≤ |ε| * ‖A xε‖ / m := by
    refine settle_shift_of_pair (f := fun z => H z - y) (G := fun z => A z) hm ?_ ?_ ?_
    · show m * ‖xε - x₀‖ ^ 2 ≤ ⟪(H xε - y) - (H x₀ - y), xε - x₀⟫_ℝ
      rw [sub_sub_sub_cancel_right, ← map_sub]
      exact hH _
    · show H x₀ - y = 0
      rw [h0, sub_self]
    · show H xε - y = ε • A xε
      rw [← hε, ContinuousLinearMap.sub_apply, ContinuousLinearMap.smul_apply]
      abel
  have hT : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪(H - ε • A) z, z⟫_ℝ := fun z => (rotation_keeps_coercive hH hA ε z).2
  have hxε : ‖xε‖ ≤ ‖y‖ / m := by
    have := coercive_norm_le hm hT xε
    rwa [hε] at this
  have hAx := ha xε
  rcases le_or_gt 0 a with ha0 | ha0
  · calc ‖xε - x₀‖ ≤ |ε| * ‖A xε‖ / m := hshift
      _ ≤ |ε| * (a * (‖y‖ / m)) / m := by
          gcongr
          exact hAx.trans (mul_le_mul_of_nonneg_left hxε ha0)
      _ = |ε| * a * ‖y‖ / m ^ 2 := by ring
  · -- `a < 0` forces `x_ε = 0`, hence `y = 0` and no shift
    have hx0 : ‖xε‖ = 0 :=
      le_antisymm (by nlinarith [norm_nonneg (A xε), norm_nonneg xε]) (norm_nonneg _)
    have hy : y = 0 := by
      rw [← hε, norm_eq_zero.mp hx0, map_zero]
    have hA0 : ‖A xε‖ = 0 := le_antisymm (by rw [hx0, mul_zero] at hAx; exact hAx) (norm_nonneg _)
    rw [hA0, mul_zero, zero_div] at hshift
    rw [hy, norm_zero, mul_zero, zero_div]
    exact hshift

/-- The linear body's symmetric contrast solves the response equation: if `T (x b) = f + b t` for `b = ±β`, then
`T ((x β − x (−β)) / (2β)) = t`. -/
theorem linear_contrast_response {T : E →L[ℝ] E} {β : ℝ} {f t : E} {x : ℝ → E} (hβ : β ≠ 0)
    (hx : ∀ b ∈ ({β, -β} : Set ℝ), T (x b) = f + b • t) :
    T ((2 * β)⁻¹ • (x β - x (-β))) = t := by
  rw [map_smul, map_sub, hx β (Set.mem_insert _ _), hx (-β) (Set.mem_insert_of_mem _ (Set.mem_singleton _))]
  rw [show f + β • t - (f + (-β) • t) = (2 * β) • t by module]
  rw [smul_smul, inv_mul_cancel₀ (mul_ne_zero two_ne_zero hβ), one_smul]

/-- **THE LINEAR CONTRAST IS EXACT.** For the linear body with a rotation running, the symmetric contrast
`(x(β) − x(−β))/(2β)` is exactly the response `x_t` solving `(H − ε A) x_t = t`, for every `β ≠ 0`: no nudge bias. -/
theorem linear_contrast_exact {H A : E →L[ℝ] E} {m ε β : ℝ} {f t xt : E} {x : ℝ → E} (hm : 0 < m)
    (hH : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪H z, z⟫_ℝ) (hA : ∀ z, ⟪A z, z⟫_ℝ = 0) (hβ : β ≠ 0)
    (hx : ∀ b ∈ ({β, -β} : Set ℝ), (H - ε • A) (x b) = f + b • t) (hxt : (H - ε • A) xt = t) :
    (2 * β)⁻¹ • (x β - x (-β)) = xt :=
  rotation_settle_unique hm hH hA ((linear_contrast_response hβ hx).trans hxt.symm)

/-- **THE ROTATION'S BIAS ON THE LINEAR CONTRAST.** With the rhythm at gain `ε` the contrast moves by at most
`|ε| a ‖t‖ / m²` from the rhythm-off contrast, independent of the nudge `β`. -/
theorem linear_contrast_bias_le {H A : E →L[ℝ] E} {m a ε β : ℝ} {f t : E} {xε x₀ : ℝ → E} (hm : 0 < m)
    (hH : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪H z, z⟫_ℝ) (hA : ∀ z, ⟪A z, z⟫_ℝ = 0) (ha : ∀ z, ‖A z‖ ≤ a * ‖z‖)
    (hβ : β ≠ 0) (hxε : ∀ b ∈ ({β, -β} : Set ℝ), (H - ε • A) (xε b) = f + b • t)
    (hx₀ : ∀ b ∈ ({β, -β} : Set ℝ), H (x₀ b) = f + b • t) :
    ‖(2 * β)⁻¹ • (xε β - xε (-β)) - (2 * β)⁻¹ • (x₀ β - x₀ (-β))‖ ≤ |ε| * a * ‖t‖ / m ^ 2 :=
  rotation_shift hm hH hA ha (linear_contrast_response hβ hxε) (linear_contrast_response hβ hx₀)

/-- **A DIRECTED LINEAR PART THAT IS NOT SKEW** (optional). Then `|ε| a < m` is needed (the curvature drops to at least
`m − |ε| a`), and the shift is at most `|ε| a ‖y‖ / (m (m − |ε| a))`. -/
theorem general_shift {H A : E →L[ℝ] E} {m a ε : ℝ} {y xε x₀ : E} (hm : 0 < m)
    (hH : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪H z, z⟫_ℝ) (ha : ∀ z, ‖A z‖ ≤ a * ‖z‖) (hsmall : |ε| * a < m)
    (hε : (H - ε • A) xε = y) (h0 : H x₀ = y) :
    ‖xε - x₀‖ ≤ |ε| * a * ‖y‖ / (m * (m - |ε| * a)) := by
  have hm' : 0 < m - |ε| * a := by linarith
  have hT : ∀ z, (m - |ε| * a) * ‖z‖ ^ 2 ≤ ⟪(H - ε • A) z, z⟫_ℝ := by
    intro z
    rw [ContinuousLinearMap.sub_apply, ContinuousLinearMap.smul_apply, inner_sub_left, real_inner_smul_left]
    have h1 := hH z
    have h2 : ε * ⟪A z, z⟫_ℝ ≤ |ε| * a * ‖z‖ ^ 2 := by
      calc ε * ⟪A z, z⟫_ℝ ≤ |ε * ⟪A z, z⟫_ℝ| := le_abs_self _
        _ = |ε| * |⟪A z, z⟫_ℝ| := abs_mul _ _
        _ ≤ |ε| * (‖A z‖ * ‖z‖) := mul_le_mul_of_nonneg_left (abs_real_inner_le_norm _ _) (abs_nonneg _)
        _ ≤ |ε| * (a * ‖z‖ * ‖z‖) :=
            mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (ha z) (norm_nonneg _)) (abs_nonneg _)
        _ = |ε| * a * ‖z‖ ^ 2 := by ring
    nlinarith
  have hd : (H - ε • A) (xε - x₀) = ε • A x₀ := by
    rw [map_sub, hε, ContinuousLinearMap.sub_apply, ContinuousLinearMap.smul_apply, h0]
    abel
  have hshift := coercive_norm_le hm' hT (xε - x₀)
  rw [hd, norm_smul, Real.norm_eq_abs] at hshift
  have hx₀ : ‖x₀‖ ≤ ‖y‖ / m := by
    have := coercive_norm_le hm hH x₀
    rwa [h0] at this
  have hAx := ha x₀
  rcases le_or_gt 0 a with ha0 | ha0
  · have hm0 := hm.ne'
    have hm0' := hm'.ne'
    calc ‖xε - x₀‖ ≤ |ε| * ‖A x₀‖ / (m - |ε| * a) := hshift
      _ ≤ |ε| * (a * (‖y‖ / m)) / (m - |ε| * a) := by
          gcongr
          exact hAx.trans (mul_le_mul_of_nonneg_left hx₀ ha0)
      _ = |ε| * a * ‖y‖ / (m * (m - |ε| * a)) := by
          field_simp
  · have hx0 : ‖x₀‖ = 0 :=
      le_antisymm (by nlinarith [norm_nonneg (A x₀), norm_nonneg x₀]) (norm_nonneg _)
    have hy : y = 0 := by
      rw [← h0, norm_eq_zero.mp hx0, map_zero]
    have hA0 : ‖A x₀‖ = 0 := le_antisymm (by rw [hx0, mul_zero] at hAx; exact hAx) (norm_nonneg _)
    rw [hA0, mul_zero, zero_div] at hshift
    rw [hy, norm_zero, mul_zero, zero_div]
    exact hshift

/-- The general (not skew) directed linear part biases the linear contrast by at most `|ε| a ‖t‖ / (m (m − |ε| a))`,
again independent of `β`. -/
theorem general_contrast_bias_le {H A : E →L[ℝ] E} {m a ε β : ℝ} {f t : E} {xε x₀ : ℝ → E} (hm : 0 < m)
    (hH : ∀ z, m * ‖z‖ ^ 2 ≤ ⟪H z, z⟫_ℝ) (ha : ∀ z, ‖A z‖ ≤ a * ‖z‖) (hsmall : |ε| * a < m)
    (hβ : β ≠ 0) (hxε : ∀ b ∈ ({β, -β} : Set ℝ), (H - ε • A) (xε b) = f + b • t)
    (hx₀ : ∀ b ∈ ({β, -β} : Set ℝ), H (x₀ b) = f + b • t) :
    ‖(2 * β)⁻¹ • (xε β - xε (-β)) - (2 * β)⁻¹ • (x₀ β - x₀ (-β))‖ ≤ |ε| * a * ‖t‖ / (m * (m - |ε| * a)) :=
  general_shift hm hH ha hsmall (linear_contrast_response hβ hxε) (linear_contrast_response hβ hx₀)

/-! ## Bounded theorem-graph surface -/

def node_settle_shift : NodeMeta :=
  { decl := ``settle_shift, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SHIFT: if a field F with curvature at least m (strongly monotone) has F x0 = 0 and F x_eps = eps G x_eps, then |x_eps - x0| <= |eps| |G x_eps| / m (settle_shift_of_pair: strong monotonicity needed only between the two states)",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206; docs/LEAN_ATLAS_2026-11-07.md (f) item 9" }

def node_settle_unique : NodeMeta :=
  { decl := ``settle_unique, rung := 0, kind := .proven, root := .mathematics,
    title := "A strongly monotone field (curvature m > 0) has at most one zero: one settled state",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_settle_shift_le : NodeMeta :=
  { decl := ``settle_shift_le, rung := 0, kind := .proven, root := .mathematics,
    title := "With the directed field bounded, |G| <= g, the settled state moves by at most |eps| g / m when the directed gain goes from 0 to eps",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_shift_sq_le_gain_mul_power : NodeMeta :=
  { decl := ``shift_sq_le_gain_mul_power, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SHIFT AS GAIN TIMES RESIDUAL POWER: at the rhythm-on settled state the directed field's power against the body is <F x_eps, G x_eps> = eps |G x_eps|^2, and |x_eps - x0|^2 <= eps <F x_eps, G x_eps> / m^2",
    paper := "EPRhythmLeak.lean; docs/LEAN_ATLAS_2026-11-07.md (f) item 9" }

def node_kuramoto_shift_sq_le : NodeMeta :=
  { decl := ``kuramoto_shift_sq_le, rung := 0, kind := .proven, root := .rooted,
    title := "IN NonreciprocalFlow's TERMS: at a zero of the gain-controlled phase field (gain eps, free phase) the residual power is P = 2 eps |G|^2, and with curvature m of (1/2) grad E_K between the two settled states the squared shift is at most eps P / (2 m^2)",
    paper := "EPRhythmLeak.lean; NonreciprocalFlow.lean (gainControlledNonreciprocalFlow, nonreciprocalResidualPower); docs/LEAN_ATLAS_2026-11-07.md (f) item 9" }

def node_gainControlled_settled_iff : NodeMeta :=
  { decl := ``gainControlled_settled_iff, rung := 0, kind := .proven, root := .rooted,
    title := "NonreciprocalFlow's gain-controlled phase field minus a nudge field nu vanishes exactly where (1/2) grad E_K + nu = eps D_{K antisym}: the organism's phase body is an instance of F = eps G, with the directed gain as eps",
    paper := "EPRhythmLeak.lean; NonreciprocalFlow.lean (gainControlledNonreciprocalFlow)" }

def node_measurement_slot_settles_reciprocal : NodeMeta :=
  { decl := ``measurement_slot_settles_reciprocal, rung := 0, kind := .proven, root := .rooted,
    title := "In an EP measurement slot (EPAlternation: effective gain 0) the scheduled gain-controlled phase field vanishes exactly where grad E_K = 0, whatever gain the actuation slots carry",
    paper := "EPRhythmLeak.lean; EPAlternation.lean (inert_gain_flow_eq_symmetric)" }

def node_ep_bias_le : NodeMeta :=
  { decl := ``ep_bias_le, rung := 0, kind := .proven, root := .unrooted,
    imports := ["modelling correspondence: under each nudge +beta, -beta the organism's settled state is the zero of a field F b with curvature at least m (strong monotonicity; holds near a settled state with positive-definite Hessian once the common-phase direction is removed, not globally for the oscillator body)",
                "modelling correspondence: the pacemaker running during the learn windows acts as a static directed field eps G with |G| <= g (in a frame where it is static); G and eps are not derived from the pacemaker's coupling here, and the pacemaker's directed gain in the organism is a receipt to measure",
                "modelling correspondence: the EP reading (a pair correlation or a coupling's measured response) is an L-Lipschitz function of the settled state"],
    title := "THE RHYTHM'S LEAK INTO EP: the symmetric EP contrast (phi(x(beta)) - phi(x(-beta)))/(2 beta) with a directed field of gain eps and size g running differs from the gated-off contrast by at most L |eps| g / (m beta)",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206 (11.205 step 6); docs/LEAN_ATLAS_2026-11-07.md (f) item 9" }

def node_ep_bias_sharp : NodeMeta :=
  { decl := ``ep_bias_sharp, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LEAK BOUND IS SHARP: in the plane, the body F b z = m z - b, a shear of size g that pushes the two nudged settles apart and the reading L Im z meet every hypothesis of ep_bias_le with bias exactly L |eps| g / (m beta)",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_ep_alternation_exact : NodeMeta :=
  { decl := ``ep_alternation_exact, rung := 0, kind := .proven, root := .unrooted,
    imports := ["modelling correspondence: under each nudge +beta, -beta the organism's settled state is the zero of a field F b with curvature at least m (strong monotonicity; holds near a settled state with positive-definite Hessian once the common-phase direction is removed, not globally for the oscillator body)"],
    title := "GATED OFF, EP IS EXACT: in an EP measurement slot (EPAlternation: effective directed gain 0) the settled states are the reciprocal ones and the EP contrast is exactly the reciprocal contrast, whatever the rhythm's field: zero bias",
    paper := "EPRhythmLeak.lean; EPAlternation.lean (EPAlternationSlot.effectiveGain, alternation_no_leak)" }

def node_leak_like_noise : NodeMeta :=
  { decl := ``leak_like_noise, rung := 0, kind := .proven, root := .unrooted,
    imports := ["modelling correspondence: under each nudge +beta, -beta the organism's settled state is the zero of a field F b with curvature at least m (strong monotonicity; holds near a settled state with positive-definite Hessian once the common-phase direction is removed, not globally for the oscillator body)",
                "modelling correspondence: the pacemaker running during the learn windows acts as a static directed field eps G with |G| <= g (in a frame where it is static); G and eps are not derived from the pacemaker's coupling here, and the pacemaker's directed gain in the organism is a receipt to measure",
                "modelling correspondence: the EP reading is an L-Lipschitz function of the settled state, and the gated-off response b -> phi(x0(b)) has a cubic remainder |r(b)| <= M |b|^3 (NudgeNoise)",
                "receipt: DESIGN 11.83, scratchpad night/snr_probe.py: write noise norm 4.90/2.43/1.22/0.62/0.34 at nudge 1/2/4/8/16 (seed 309): the 1/beta noise law"],
    title := "THE NUDGE TRADE-OFF MOVES: with the rhythm running at gain eps, the EP write's bias plus its noise standard deviation (two independent windows of variance sigma^2) is at most M beta^2 + (sqrt(sigma^2/2) + L |eps| g / m)/beta: the leak adds to the noise's 1/beta side",
    paper := "EPRhythmLeak.lean; NudgeNoise.lean; v15/DESIGN.md 11.83 and 11.206" }

def node_leak_rms_le : NodeMeta :=
  { decl := ``leak_rms_le, rung := 0, kind := .proven, root := .unrooted,
    imports := ["modelling correspondence: under each nudge +beta, -beta the organism's settled state is the zero of a field F b with curvature at least m (strong monotonicity; holds near a settled state with positive-definite Hessian once the common-phase direction is removed, not globally for the oscillator body)",
                "modelling correspondence: the pacemaker running during the learn windows acts as a static directed field eps G with |G| <= g (in a frame where it is static); G and eps are not derived from the pacemaker's coupling here, and the pacemaker's directed gain in the organism is a receipt to measure",
                "modelling correspondence: the EP reading is an L-Lipschitz function of the settled state, and the gated-off response b -> phi(x0(b)) has a cubic remainder |r(b)| <= M |b|^3 (NudgeNoise)",
                "modelling correspondence: the two nudged windows are independent square-integrable time averages whose means are the settled readings and whose variances are sigma^2"],
    title := "THE WRITE'S RMS ERROR WITH THE RHYTHM RUNNING: the write (X - Y)/(2 beta) has mean-square error sigma^2/(2 beta^2) + bias^2, and its root-mean-square error is at most M beta^2 + (sqrt(sigma^2/2) + L |eps| g / m)/beta",
    paper := "EPRhythmLeak.lean; NudgeNoise.lean (var_symEstimator); v15/DESIGN.md 11.206" }

def node_leakCost_minimizer_iff : NodeMeta :=
  { decl := ``leakCost_minimizer_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "For M, w > 0 a nudge beta > 0 minimizes M beta^2 + w/beta over beta > 0 exactly when 2 M beta^3 = w (cost(beta) - cost(beta*) = M (beta - beta*)^2 (beta + 2 beta*)/beta): one finite optimum",
    paper := "EPRhythmLeak.lean; NudgeNoise.lean (the squared form)" }

def node_optimal_nudge_grows : NodeMeta :=
  { decl := ``optimal_nudge_grows, rung := 0, kind := .proven, root := .unrooted,
    imports := ["modelling correspondence: the nudge is chosen to minimize the error bound of leak_like_noise, M beta^2 + (sqrt(sigma^2/2) + L |eps| g / m)/beta (a bound, not the measured error)"],
    title := "THE OPTIMAL NUDGE GROWS WITH THE RHYTHM: the minimizer of the bound has 2 M beta*^3 = sqrt(sigma^2/2) + L |eps| g / m (optimal_nudge_cube), so for L g > 0 it grows strictly with the directed gain |eps|",
    paper := "EPRhythmLeak.lean; NudgeNoise.lean; v15/DESIGN.md 11.206" }

def node_optimal_cost_cube : NodeMeta :=
  { decl := ``optimal_cost_cube, rung := 0, kind := .proven, root := .mathematics,
    title := "At the optimal nudge (2 M beta*^3 = w) the bound M beta^2 + w/beta equals 3 M beta*^2, whose cube is 27 M w^2 / 4: the best achievable bound grows as w^(2/3), so a running rhythm costs the factor (w_eps/w_0)^(2/3)",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_gain_budget : NodeMeta :=
  { decl := ``gain_budget, rung := 0, kind := .proven, root := .unrooted,
    imports := ["modelling correspondence: under each nudge +beta, -beta the organism's settled state is the zero of a field F b with curvature at least m (strong monotonicity; holds near a settled state with positive-definite Hessian once the common-phase direction is removed, not globally for the oscillator body)",
                "modelling correspondence: the pacemaker running during the learn windows acts as a static directed field eps G with |G| <= g (in a frame where it is static); G and eps are not derived from the pacemaker's coupling here, and the pacemaker's directed gain in the organism is a receipt to measure",
                "modelling correspondence: the EP reading is an L-Lipschitz function of the settled state"],
    title := "THE GAIN BUDGET: the rhythm's leak into the EP contrast stays below a tolerance delta whenever the directed gain obeys |eps| <= delta m beta / (L g)",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206 (11.205 step 6); docs/LEAN_ATLAS_2026-11-07.md (f) item 9" }

def node_rotation_keeps_coercive : NodeMeta :=
  { decl := ``rotation_keeps_coercive, rung := 0, kind := .proven, root := .mathematics,
    title := "A ROTATION NEVER SOFTENS THE CURVATURE: for skew A (<A x, x> = 0), <(H - eps A) x, x> = <H x, x> >= m |x|^2 for every eps",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_rotation_shift : NodeMeta :=
  { decl := ``rotation_shift, rung := 0, kind := .proven, root := .mathematics,
    title := "THE ROTATION'S SHIFT: for H coercive (m) and A skew with |A x| <= a |x|, solutions of (H - eps A) x_eps = y and H x0 = y satisfy |x_eps - x0| <= |eps| a |y| / m^2 for every eps, with no smallness condition",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_rotation_settle_unique : NodeMeta :=
  { decl := ``rotation_settle_unique, rung := 0, kind := .proven, root := .mathematics,
    title := "With a rotation running at any gain eps, a coercive linear body still has at most one settled state: (H - eps A) u = (H - eps A) v forces u = v",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_linear_contrast_exact : NodeMeta :=
  { decl := ``linear_contrast_exact, rung := 0, kind := .proven, root := .unrooted,
    imports := ["modelling correspondence: near its settled state the body is linear, F b x = H x - f - b t with H coercive (curvature m), and the running rhythm's directed part is a linear rotation eps A (skew, |A x| <= a |x|)"],
    title := "THE LINEAR CONTRAST IS EXACT: for the linear body with a rotation running, the symmetric contrast (x(beta) - x(-beta))/(2 beta) is exactly the response solving (H - eps A) x_t = t, for every beta != 0",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_linear_contrast_bias_le : NodeMeta :=
  { decl := ``linear_contrast_bias_le, rung := 0, kind := .proven, root := .unrooted,
    imports := ["modelling correspondence: near its settled state the body is linear, F b x = H x - f - b t with H coercive (curvature m), and the running rhythm's directed part is a linear rotation eps A (skew, |A x| <= a |x|)"],
    title := "THE ROTATION'S BIAS ON THE LINEAR CONTRAST: a rotation at gain eps moves the linear body's symmetric EP contrast by at most |eps| a |t| / m^2, independent of the nudge beta",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

def node_general_shift : NodeMeta :=
  { decl := ``general_shift, rung := 0, kind := .proven, root := .mathematics,
    title := "A directed linear part that is not skew needs |eps| a < m: then solutions of (H - eps A) x_eps = y and H x0 = y satisfy |x_eps - x0| <= |eps| a |y| / (m (m - |eps| a))",
    paper := "EPRhythmLeak.lean; v15/DESIGN.md 11.206" }

end Foundation.Rung0.EPRhythmLeak
