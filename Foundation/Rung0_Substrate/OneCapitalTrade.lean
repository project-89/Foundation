/-
Rung 0 (mathematics; the general form of the self-writing ring's trade, review d1243 `review_ring.md` §3.4) — ONE
CAPITAL, ONE TRADE: A BOND WHOSE WRITE CLIMBS ITS CAPITAL b(u, K) IN THE STRENGTH K AND WHOSE PULL IS f = −∂b/∂u HAS,
AT ITS SETTLED STRENGTH K*(u), A REDUCED CAPITAL c(u) = b(u, K*(u)) WITH c' = ∂b/∂u (THE ENVELOPE). SO THE SETTLED
PULL IS −c'(ψ) AND THE POWER PER BOND IS p = c'(ψ)². THE BOND'S SECOND-ORDER FORM, MAXIMISED OVER THE STRENGTH, IS
c''(ψ) x² (A SCHUR COMPLEMENT), SO THE FORM IS NEGATIVE IFF c''(ψ) < 0. ALONG SETTLED STATES dp/dc = 2 c''. ON A
STRETCH WHERE c'' < 0 AND c' KEEPS ONE SIGN, MORE STORED CAPITAL MEANS LESS POWER; p IS STATIONARY WHERE c'' = 0.

WHY. `SelfWritingRing` proved, for the Hebbian bond `b = K cos u − K²/(2r)`, that across settled states the capital
per bond `c` and the power per bond `p` obey `p = 2c(r − 2c)`, so on the stable branch they trade (`settled_trade`,
`trade_antitone`). The review of that file (d1243, `review_ring.md` §3.4) derived on paper, and checked numerically
on one non-Hebbian bond, that the trade does not come from the Hebbian law: it comes from the write and the pull
being two slopes of ONE function. This file states that relation for a general bond capital and proves it, and it
marks two places where the general statement is weaker than "every stable settled state" (`one_sign_needed`,
`stretch_needed`).

THE MODEL. One bond. Its capital is a function `b : ℝ × ℝ → ℝ` of (lag `u`, strength `K`). Where `b` is
differentiable its slope is `grad2 (bu q) (bK q)`, so `bu = ∂b/∂u` and `bK = ∂b/∂K` (`partial_lag`,
`partial_strength`). The write climbs `b` in `K` (in the ring: `K̇ = η ∂b/∂K`), the pull is `f = −∂b/∂u`, the
settled strength `K*(u)` is where the write rests (`∂b/∂K = 0`, e.g. a maximiser over `K`), and the reduced capital
is `c(u) = b(u, K*(u))`. Statements (2) and (4) are about any `c : ℝ → ℝ` with the stated derivatives; the envelope
lemma (1) and the curvature lemma (3) link that `c` to `b`. The power per bond `p = c'²` is the squared settled pull.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* (1) THE ENVELOPE. `partial_lag`, `partial_strength`: the two parts of the slope are the slopes of the two slices.
  `rest_of_max`: a strength that maximises `b(u, ·)` has `∂b/∂K = 0`. `settled_is_sup`: it gives
  `c(u) = ⨆ K, b(u, K)`. `envelope`: if `b` is (Fréchet) differentiable at `(ψ, K*(ψ))` with `∂b/∂K = 0` there, `K*`
  is differentiable at `ψ` and `c = b(·, K*(·))` near `ψ`, then `c'(ψ) = ∂b/∂u(ψ, K*(ψ))`. `envelope_of_max`: the
  same with the rest condition supplied by maximality. `settled_pull_power`: the settled pull `−∂b/∂u` is `−c'(ψ)`
  and its square, the power per bond, is `c'(ψ)²`.
* (2) THE SLOPE OF THE TRADE. `power_slope`: `d(c'²)/dψ = 2 c'(ψ) c''(ψ)`. `trade_slope_of_chain` (no division): if
  near `ψ` the power is a function `G` of the capital (`c'² = G ∘ c`), `G` is differentiable at `c(ψ)` and
  `c'(ψ) ≠ 0`, then `G'(c(ψ)) = 2 c''(ψ)`. `trade_slope`: when `c` has slope `c'` near `ψ`, `c'` is differentiable at
  `ψ` and `c'(ψ) ≠ 0`, such a `G` EXISTS (from the local inverse of `c`) and `G'(c(ψ)) = 2 c''(ψ)`.
* (3) THE STABILITY SIGN PER BOND. `bondQuad A B D x y = A x² + 2Bxy + Dy²`, `schur A B D = A − B²/D`.
  `bondQuad_complete`, `bondQuad_le_schur`, `bondQuad_best`, `bondQuad_isGreatest`: for `D < 0` the maximum over `y`
  is `(A − B²/D) x²`, reached at `y = −(B/D) x`. `bondQuad_neg_iff`: for `D < 0` the form is negative at every
  nonzero `(x, y)` iff `A − B²/D < 0`. `bondQuad_pos_witness`: if `A − B²/D > 0` it is positive at `(1, −B/D)`.
  `hess2_diag`: `bondQuad` is the diagonal of the bilinear map `hess2` built from the slopes of `∂b/∂u` and `∂b/∂K`.
  `reduced_curvature` (`_of_max`): if `b` has slopes `(bu, bK)` near the settled point, `bu` and `bK` have slopes
  `(A, B)` and `(B', D)` AT it, `D ≠ 0`, `K*` is differentiable near `ψ`, the write rests along the branch (or `K*`
  maximises) and `c = b(·, K*(·))` near `ψ`, then the mixed slopes agree (`B' = B`, from Mathlib's
  `second_derivative_symmetric_of_eventually`), `c'(u) = ∂b/∂u(u, K*(u))` near `ψ`, and `c''(ψ) = A − B²/D`.
  `form_neg_iff_curvature`: under the same hypotheses with `D < 0`, `hess2 A B B D` is the slope of `b`'s slope at
  the settled point, and its diagonal is negative at every nonzero change iff `c''(ψ) < 0`.
* (4) THE TRADE. `trade`: on a convex set `I` where `c` has slope `c'`, `c'` has slope `c''`, `c'' < 0` and `c'`
  keeps one sign, for `ψ₁, ψ₂ ∈ I`: `c ψ₁ < c ψ₂ → c'(ψ₂)² < c'(ψ₁)²`. `trade_iff`: the two orders are exactly
  reversed. `one_sign_of_ne_zero`, `trade_of_ne_zero`: on a convex set a continuous nonvanishing `c'` keeps one sign,
  so "nonzero" suffices. `no_corise`: there capital and power never rise together. `power_stationary_at_edge`:
  `d(c'²)/dψ = 0` where `c'' = 0`. THE LIMITS, as counterexamples: `one_sign_needed` (`c = −x²/2 − x³`: `c'' < 0` on
  `(−1/6, 1)`, `c'` changes sign at `0`, and capital and power both rise from `−3/20` to `2/25`); `stretch_needed`
  (`c'' = −(x² − 1)(x² − 4)`: two stable states `9/10` and `21/10` on different stretches, `c' > 0` at both, an
  unstable stretch between, and capital and power both rise).
* (5) THE HEBBIAN INSTANCE. `c(ψ) = (r/2) cos² ψ`: `hebb_deriv` (`c' = −r cos ψ sin ψ`), `hebb_deriv2`
  (`c'' = −r cos 2ψ`), `hebb_power` (`p = c'² = (r cos ψ sin ψ)² = 2c(r − 2c)`: the statement of
  `SelfWritingRing.settled_trade`, restated, not imported), `hebb_trade_slope` (`2c'' = 2r − 8c`, the slope of
  `2c(r − 2c)` in `c`), `hebb_bondQuad` and `hebb_schur` (the Hebbian form `−r cos²ψ x² − 2 sin ψ x y − y²/r` is
  `bondQuad` with Schur complement `−r cos 2ψ = c''`), `hebb_reduced` (for `r > 0` every hypothesis of
  `reduced_curvature_of_max` holds for `b = K cos u − K²/(2r)`, `K* = r cos u`, and it returns `c' = −r cos ψ sin ψ`
  and `c'' = −r cos 2ψ`), `hebb_trade` (`0 < ψ < π/4`: `c ψ₁ < c ψ₂ → p ψ₂ < p ψ₁`, from `trade`), `hebb_edge`
  (`c''(π/4) = 0` and `p` is stationary there).

SCOPE (what is NOT shown). Mathematics about one bond and its reduced capital. No dynamics: no trajectory, rate or
basin; nothing here says that a ring reaches, holds or leaves a settled state. No ring-level stability theorem: the
sign of each bond's second-order form is shown, but not the ring's form on deviations that keep the winding, and no
Lyapunov or LaSalle argument; "stable" below means "every bond's form negative", which is the per-bond condition
only. Uniform settled states only: every bond sits at the same lag `ψ` at its own settled strength; mixed rest
states are not covered. Separable bonds only: the ring's capital is taken to be a sum of independent bond capitals
`b(u_i, K_i)`; bonds coupled through a shared resource are outside it. `K*` is ASSUMED differentiable (no
implicit-function theorem derives it from `∂²b/∂K² ≠ 0`); `b` is assumed differentiable near the settled point and
`∂b/∂u`, `∂b/∂K` differentiable at it. "Power" is the squared settled pull, a name for the flow's size, not a
thermodynamic work rate. That the ring's write and pull are `K̇ = η ∂b/∂K` and `f = −∂b/∂u` for one `b` is the
setting, not a theorem. The trade is shown on ONE connected stretch of settled states on which `c'' < 0` and the
flow keeps its direction; across a flowless state or across separate stable stretches it can fail
(`one_sign_needed`, `stretch_needed`). For the Hebbian bond the global statement holds by its symmetry
(`SelfWritingRing.trade_antitone`), not by this file. No literature was searched and no novelty is claimed: the
envelope theorem, Schur complements and local inverses are standard. THE CONSEQUENCE DRAWN FROM IT IS A READING: a
system whose write and pull come from one function cannot have stored order and flow rise together along a
connected stretch of its stable settled states. To make them rise together the one-capital structure has to be
broken (a write that climbs a different function from the one whose lag slope sets the pull, bonds that are not
separable, or targets that are not settled states); this file does not show that any such change succeeds.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.OneCapitalTrade

open Foundation.Meta Filter Topology

/-! ## (3, algebra) The bond's second-order form and its Schur complement -/

/-- The second-order form of one bond's capital, for a change `x` of the lag and `y` of the strength:
`A x² + 2 B x y + D y²`. -/
def bondQuad (A B D x y : ℝ) : ℝ := A * x ^ 2 + 2 * B * x * y + D * y ^ 2

/-- What is left of the lag curvature once the strength is chosen best: `A − B²/D`. -/
noncomputable def schur (A B D : ℝ) : ℝ := A - B ^ 2 / D

/-- Completing the square: `Q = D (y + (B/D) x)² + (A − B²/D) x²`. -/
theorem bondQuad_complete {A B D : ℝ} (hD : D ≠ 0) (x y : ℝ) :
    bondQuad A B D x y = D * (y + B / D * x) ^ 2 + schur A B D * x ^ 2 := by
  unfold bondQuad schur
  field_simp
  ring

/-- For `D < 0` no strength change does better than `(A − B²/D) x²`. -/
theorem bondQuad_le_schur {A B D : ℝ} (hD : D < 0) (x y : ℝ) :
    bondQuad A B D x y ≤ schur A B D * x ^ 2 := by
  rw [bondQuad_complete hD.ne]
  have h : D * (y + B / D * x) ^ 2 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hD.le (sq_nonneg _)
  linarith

/-- The best strength change `y = −(B/D) x` reaches `(A − B²/D) x²`. -/
theorem bondQuad_best {A B D : ℝ} (hD : D ≠ 0) (x : ℝ) :
    bondQuad A B D x (-(B / D * x)) = schur A B D * x ^ 2 := by
  rw [bondQuad_complete hD]
  ring

/-- THE MAXIMUM OVER THE STRENGTH: for `D < 0`, `max_y Q(x, y) = (A − B²/D) x²`. -/
theorem bondQuad_isGreatest {A B D : ℝ} (hD : D < 0) (x : ℝ) :
    IsGreatest (Set.range (bondQuad A B D x)) (schur A B D * x ^ 2) :=
  ⟨⟨_, bondQuad_best hD.ne x⟩, by rintro _ ⟨y, rfl⟩; exact bondQuad_le_schur hD x y⟩

/-- THE SIGN RULE PER BOND: for `D < 0` the form is negative for every nonzero change iff `A − B²/D < 0`. -/
theorem bondQuad_neg_iff {A B D : ℝ} (hD : D < 0) :
    (∀ x y : ℝ, (x ≠ 0 ∨ y ≠ 0) → bondQuad A B D x y < 0) ↔ schur A B D < 0 := by
  constructor
  · intro h
    have h1 := h 1 (-(B / D * 1)) (Or.inl one_ne_zero)
    rw [bondQuad_best hD.ne] at h1
    simpa using h1
  · intro hs x y hxy
    rw [bondQuad_complete hD.ne]
    by_cases hx : x = 0
    · subst hx
      have hy : y ≠ 0 := hxy.resolve_left (fun h => h rfl)
      have hy2 : 0 < y ^ 2 := by positivity
      have : D * y ^ 2 < 0 := mul_neg_of_neg_of_pos hD hy2
      simpa using this
    · have hx2 : 0 < x ^ 2 := by positivity
      have h1 : D * (y + B / D * x) ^ 2 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hD.le (sq_nonneg _)
      have h2 : schur A B D * x ^ 2 < 0 := mul_neg_of_neg_of_pos hs hx2
      linarith

/-- Past the edge: if `A − B²/D > 0` the form is positive at `(1, −B/D)`. -/
theorem bondQuad_pos_witness {A B D : ℝ} (hD : D ≠ 0) (hs : 0 < schur A B D) :
    0 < bondQuad A B D 1 (-(B / D * 1)) := by
  rw [bondQuad_best hD]
  simpa using hs

/-! ## (1) The envelope -/

/-- The linear map `(x, y) ↦ a x + b y` on the plane of (lag, strength): a slope with lag part `a`, strength part
`b`. -/
noncomputable def grad2 (a b : ℝ) : ℝ × ℝ →L[ℝ] ℝ :=
  a • ContinuousLinearMap.fst ℝ ℝ ℝ + b • ContinuousLinearMap.snd ℝ ℝ ℝ

@[simp] theorem grad2_apply (a b : ℝ) (v : ℝ × ℝ) : grad2 a b v = a * v.1 + b * v.2 := by
  simp [grad2]

/-- The lag part of the slope is the slope of the lag slice: `∂b/∂u`. -/
theorem partial_lag {b : ℝ × ℝ → ℝ} {a d u K : ℝ} (h : HasFDerivAt b (grad2 a d) (u, K)) :
    HasDerivAt (fun v => b (v, K)) a u := by
  have hp : HasDerivAt (fun v : ℝ => (v, K)) ((1 : ℝ), (0 : ℝ)) u :=
    (hasDerivAt_id' u).prodMk (hasDerivAt_const u K)
  have h2 : HasDerivAt (fun v => b (v, K)) (grad2 a d ((1 : ℝ), (0 : ℝ))) u := h.comp_hasDerivAt u hp
  rw [grad2_apply] at h2
  simpa using h2

/-- The strength part of the slope is the slope of the strength slice: `∂b/∂K`. -/
theorem partial_strength {b : ℝ × ℝ → ℝ} {a d u K : ℝ} (h : HasFDerivAt b (grad2 a d) (u, K)) :
    HasDerivAt (fun L => b (u, L)) d K := by
  have hp : HasDerivAt (fun L : ℝ => (u, L)) ((0 : ℝ), (1 : ℝ)) K :=
    (hasDerivAt_const K u).prodMk (hasDerivAt_id' K)
  have h2 : HasDerivAt (fun L => b (u, L)) (grad2 a d ((0 : ℝ), (1 : ℝ))) K := h.comp_hasDerivAt K hp
  rw [grad2_apply] at h2
  simpa using h2

/-- The write rests at a best strength: if `K*` maximises `b(u, ·)` then `∂b/∂K = 0` there. -/
theorem rest_of_max {b : ℝ × ℝ → ℝ} {u Ks a d : ℝ} (h : HasFDerivAt b (grad2 a d) (u, Ks))
    (hmax : ∀ K, b (u, K) ≤ b (u, Ks)) : d = 0 := by
  have hlm : IsLocalMax (fun L => b (u, L)) Ks := Filter.Eventually.of_forall hmax
  exact hlm.hasDerivAt_eq_zero (partial_strength h)

/-- At a best strength the bond's settled capital is the supremum over strengths: `c(u) = ⨆ K, b(u, K)`. -/
theorem settled_is_sup {b : ℝ × ℝ → ℝ} {u Ks : ℝ} (hmax : ∀ K, b (u, K) ≤ b (u, Ks)) :
    (⨆ K, b (u, K)) = b (u, Ks) :=
  le_antisymm (ciSup_le hmax) (le_ciSup ⟨b (u, Ks), by rintro _ ⟨K, rfl⟩; exact hmax K⟩ Ks)

/-- THE ENVELOPE: where the write rests (`∂b/∂K = 0`) the settled capital `c(u) = b(u, K*(u))` has slope
`∂b/∂u`; the strength's own change does not enter. -/
theorem envelope {b : ℝ × ℝ → ℝ} {Ks c : ℝ → ℝ} {ψ k bu bK : ℝ}
    (hb : HasFDerivAt b (grad2 bu bK) (ψ, Ks ψ)) (hrest : bK = 0) (hK : HasDerivAt Ks k ψ)
    (hc : c =ᶠ[𝓝 ψ] fun u => b (u, Ks u)) : HasDerivAt c bu ψ := by
  have hp : HasDerivAt (fun u => (u, Ks u)) ((1 : ℝ), k) ψ := (hasDerivAt_id' ψ).prodMk hK
  have h : HasDerivAt (fun u => b (u, Ks u)) (grad2 bu bK ((1 : ℝ), k)) ψ := hb.comp_hasDerivAt ψ hp
  have e : grad2 bu bK ((1 : ℝ), k) = bu := by simp [hrest]
  rw [e] at h
  exact h.congr_of_eventuallyEq hc

/-- The envelope at a maximising strength. -/
theorem envelope_of_max {b : ℝ × ℝ → ℝ} {Ks c : ℝ → ℝ} {ψ k bu bK : ℝ}
    (hb : HasFDerivAt b (grad2 bu bK) (ψ, Ks ψ)) (hmax : ∀ K, b (ψ, K) ≤ b (ψ, Ks ψ))
    (hK : HasDerivAt Ks k ψ) (hc : c =ᶠ[𝓝 ψ] fun u => b (u, Ks u)) : HasDerivAt c bu ψ :=
  envelope hb (rest_of_max hb hmax) hK hc

/-- THE SETTLED PULL AND POWER: with `f = −∂b/∂u` at the settled point, `f = −c'(ψ)` and `f² = c'(ψ)²`. -/
theorem settled_pull_power {b : ℝ × ℝ → ℝ} {Ks c : ℝ → ℝ} {ψ k bu bK : ℝ}
    (hb : HasFDerivAt b (grad2 bu bK) (ψ, Ks ψ)) (hrest : bK = 0) (hK : HasDerivAt Ks k ψ)
    (hc : c =ᶠ[𝓝 ψ] fun u => b (u, Ks u)) :
    -bu = -deriv c ψ ∧ (-bu) ^ 2 = deriv c ψ ^ 2 := by
  have h := (envelope hb hrest hK hc).deriv
  rw [h]
  exact ⟨rfl, by ring⟩

/-! ## (3, link) The reduced curvature is the Schur complement of the bond's second derivative -/

/-- The second derivative of `b` assembled from the slopes of `∂b/∂u` (lag part `A`, strength part `B`) and of
`∂b/∂K` (lag part `B'`, strength part `D`): `v ↦ (w ↦ (A v₁ + B v₂) w₁ + (B' v₁ + D v₂) w₂)`. -/
noncomputable def hess2 (A B B' D : ℝ) : ℝ × ℝ →L[ℝ] ℝ × ℝ →L[ℝ] ℝ :=
  (grad2 A B).smulRight (ContinuousLinearMap.fst ℝ ℝ ℝ) + (grad2 B' D).smulRight (ContinuousLinearMap.snd ℝ ℝ ℝ)

@[simp] theorem hess2_apply (A B B' D : ℝ) (v w : ℝ × ℝ) :
    hess2 A B B' D v w = (A * v.1 + B * v.2) * w.1 + (B' * v.1 + D * v.2) * w.2 := by
  simp [hess2]

/-- On the diagonal the second derivative is the bond's form (when the mixed parts agree). -/
theorem hess2_diag (A B D x y : ℝ) : hess2 A B B D (x, y) (x, y) = bondQuad A B D x y := by
  simp [bondQuad]
  ring

/-- THE REDUCED CURVATURE: if `b` has slopes `(bu, bK)` near the settled point, `bu` and `bK` have slopes `(A, B)`
and `(B', D)` at it, `D ≠ 0`, `K*` is differentiable near `ψ`, the write rests along the branch `u ↦ (u, K*(u))` and
`c = b(·, K*(·))` near `ψ`, then: the mixed slopes agree (`B' = B`); `c'(u) = ∂b/∂u(u, K*(u))` near `ψ`; and `c'`
has slope `A − B²/D` at `ψ`, so `c''(ψ)` is the Schur complement of the bond's second derivative. -/
theorem reduced_curvature {b bu bK : ℝ × ℝ → ℝ} {Ks c : ℝ → ℝ} {ψ A B B' D : ℝ}
    (hb : ∀ᶠ q in 𝓝 (ψ, Ks ψ), HasFDerivAt b (grad2 (bu q) (bK q)) q)
    (hbu : HasFDerivAt bu (grad2 A B) (ψ, Ks ψ)) (hbK : HasFDerivAt bK (grad2 B' D) (ψ, Ks ψ))
    (hD : D ≠ 0) (hK : ∀ᶠ u in 𝓝 ψ, DifferentiableAt ℝ Ks u)
    (hrest : ∀ᶠ u in 𝓝 ψ, bK (u, Ks u) = 0) (hc : ∀ᶠ u in 𝓝 ψ, c u = b (u, Ks u)) :
    B' = B ∧ (∀ᶠ u in 𝓝 ψ, HasDerivAt c (bu (u, Ks u)) u) ∧
      HasDerivAt (fun u => bu (u, Ks u)) (schur A B D) ψ ∧ HasDerivAt (deriv c) (schur A B D) ψ := by
  -- the mixed slopes agree (symmetry of the second derivative)
  have hgrad : HasFDerivAt (fun q => grad2 (bu q) (bK q)) (hess2 A B B' D) (ψ, Ks ψ) :=
    (hbu.smul_const (ContinuousLinearMap.fst ℝ ℝ ℝ)).add (hbK.smul_const (ContinuousLinearMap.snd ℝ ℝ ℝ))
  have hsym := second_derivative_symmetric_of_eventually hb hgrad ((1 : ℝ), (0 : ℝ)) ((0 : ℝ), (1 : ℝ))
  have hBB : B' = B := by simpa using hsym
  -- the branch
  have hKψ : HasDerivAt Ks (deriv Ks ψ) ψ := hK.self_of_nhds.hasDerivAt
  have hbr : HasDerivAt (fun u => (u, Ks u)) ((1 : ℝ), deriv Ks ψ) ψ := (hasDerivAt_id' ψ).prodMk hKψ
  have hbrc : ContinuousAt (fun u => (u, Ks u)) ψ := hbr.continuousAt
  have hb' : ∀ᶠ u in 𝓝 ψ, HasFDerivAt b (grad2 (bu (u, Ks u)) (bK (u, Ks u))) (u, Ks u) :=
    hbrc.tendsto.eventually hb
  -- the envelope near ψ
  have hc1 : ∀ᶠ u in 𝓝 ψ, HasDerivAt c (bu (u, Ks u)) u := by
    filter_upwards [hb', hK, hrest, hc.eventually_nhds] with u hbu' hKu hru hcu
    exact envelope hbu' hru hKu.hasDerivAt hcu
  -- the strength's slope along the branch, from the rest condition
  have h0 : HasDerivAt (fun u => bK (u, Ks u)) 0 ψ :=
    (hasDerivAt_const ψ (0 : ℝ)).congr_of_eventuallyEq hrest
  have h0' : HasDerivAt (fun u => bK (u, Ks u)) (B' + D * deriv Ks ψ) ψ := by
    have h : HasDerivAt (fun u => bK (u, Ks u)) (grad2 B' D ((1 : ℝ), deriv Ks ψ)) ψ :=
      hbK.comp_hasDerivAt ψ hbr
    rw [grad2_apply] at h
    simpa using h
  have hk : deriv Ks ψ = -(B / D) := by
    have e := h0'.unique h0
    rw [hBB] at e
    field_simp
    linarith
  have hcu : HasDerivAt (fun u => bu (u, Ks u)) (schur A B D) ψ := by
    have h : HasDerivAt (fun u => bu (u, Ks u)) (grad2 A B ((1 : ℝ), deriv Ks ψ)) ψ :=
      hbu.comp_hasDerivAt ψ hbr
    have e : grad2 A B ((1 : ℝ), deriv Ks ψ) = schur A B D := by
      rw [grad2_apply, hk]
      unfold schur
      field_simp
      ring
    rw [e] at h
    exact h
  refine ⟨hBB, hc1, hcu, ?_⟩
  apply hcu.congr_of_eventuallyEq
  filter_upwards [hc1] with u hu
  exact hu.deriv

/-- The reduced curvature at a maximising strength: the rest condition is supplied by maximality. -/
theorem reduced_curvature_of_max {b bu bK : ℝ × ℝ → ℝ} {Ks c : ℝ → ℝ} {ψ A B B' D : ℝ}
    (hb : ∀ᶠ q in 𝓝 (ψ, Ks ψ), HasFDerivAt b (grad2 (bu q) (bK q)) q)
    (hbu : HasFDerivAt bu (grad2 A B) (ψ, Ks ψ)) (hbK : HasFDerivAt bK (grad2 B' D) (ψ, Ks ψ))
    (hD : D ≠ 0) (hK : ∀ᶠ u in 𝓝 ψ, DifferentiableAt ℝ Ks u)
    (hmax : ∀ᶠ u in 𝓝 ψ, ∀ K, b (u, K) ≤ b (u, Ks u)) (hc : ∀ᶠ u in 𝓝 ψ, c u = b (u, Ks u)) :
    B' = B ∧ (∀ᶠ u in 𝓝 ψ, HasDerivAt c (bu (u, Ks u)) u) ∧
      HasDerivAt (fun u => bu (u, Ks u)) (schur A B D) ψ ∧ HasDerivAt (deriv c) (schur A B D) ψ := by
  have hKψ : HasDerivAt Ks (deriv Ks ψ) ψ := hK.self_of_nhds.hasDerivAt
  have hbrc : ContinuousAt (fun u => (u, Ks u)) ψ :=
    ((hasDerivAt_id' ψ).prodMk hKψ).continuousAt
  have hb' : ∀ᶠ u in 𝓝 ψ, HasFDerivAt b (grad2 (bu (u, Ks u)) (bK (u, Ks u))) (u, Ks u) :=
    hbrc.tendsto.eventually hb
  have hrest : ∀ᶠ u in 𝓝 ψ, bK (u, Ks u) = 0 := by
    filter_upwards [hb', hmax] with u h1 h2
    exact rest_of_max h1 h2
  exact reduced_curvature hb hbu hbK hD hK hrest hc

/-- THE SIGN OF THE BOND'S FORM IS THE SIGN OF c'': under the hypotheses of `reduced_curvature` with `D < 0`, the
slope of `b`'s slope at the settled point is `hess2 A B B D` (so `b`'s second-order form there is `bondQuad A B D`,
`hess2_diag`), and that form is negative for every nonzero change iff `c''(ψ) < 0`. -/
theorem form_neg_iff_curvature {b bu bK : ℝ × ℝ → ℝ} {Ks c : ℝ → ℝ} {ψ A B B' D : ℝ}
    (hb : ∀ᶠ q in 𝓝 (ψ, Ks ψ), HasFDerivAt b (grad2 (bu q) (bK q)) q)
    (hbu : HasFDerivAt bu (grad2 A B) (ψ, Ks ψ)) (hbK : HasFDerivAt bK (grad2 B' D) (ψ, Ks ψ))
    (hD : D < 0) (hK : ∀ᶠ u in 𝓝 ψ, DifferentiableAt ℝ Ks u)
    (hrest : ∀ᶠ u in 𝓝 ψ, bK (u, Ks u) = 0) (hc : ∀ᶠ u in 𝓝 ψ, c u = b (u, Ks u)) :
    HasFDerivAt (fun q => grad2 (bu q) (bK q)) (hess2 A B B D) (ψ, Ks ψ) ∧
      ((∀ x y : ℝ, (x ≠ 0 ∨ y ≠ 0) → hess2 A B B D (x, y) (x, y) < 0) ↔ deriv (deriv c) ψ < 0) := by
  obtain ⟨hBB, -, -, hc2⟩ := reduced_curvature hb hbu hbK hD.ne hK hrest hc
  rw [hBB] at hbK
  refine ⟨(hbu.smul_const (ContinuousLinearMap.fst ℝ ℝ ℝ)).add
    (hbK.smul_const (ContinuousLinearMap.snd ℝ ℝ ℝ)), ?_⟩
  simp_rw [hess2_diag]
  rw [hc2.deriv]
  exact bondQuad_neg_iff hD

/-! ## (2) The slope of the trade -/

/-- The power along settled states, `p = c'²`, has slope `2 c' c''`. -/
theorem power_slope {c' : ℝ → ℝ} {ψ c'' : ℝ} (h2 : HasDerivAt c' c'' ψ) :
    HasDerivAt (fun x => c' x ^ 2) (2 * c' ψ * c'') ψ := by
  have h := h2.fun_pow 2
  convert h using 1
  push_cast
  ring

/-- THE STABILITY EDGE: where `c'' = 0` the power is stationary. -/
theorem power_stationary_at_edge {c' : ℝ → ℝ} {ψ c'' : ℝ} (h2 : HasDerivAt c' c'' ψ) (hedge : c'' = 0) :
    HasDerivAt (fun x => c' x ^ 2) 0 ψ := by
  have h := power_slope h2
  rw [hedge, mul_zero] at h
  exact h

/-- dp/dc = 2 c'', WITHOUT DIVIDING: if along settled states near `ψ` the power is a function `G` of the capital,
`c'² = G ∘ c`, with `G` differentiable at `c(ψ)` and `c'(ψ) ≠ 0`, then `G'(c(ψ)) = 2 c''(ψ)`. -/
theorem trade_slope_of_chain {c c' G : ℝ → ℝ} {ψ c'' G' : ℝ} (h1 : HasDerivAt c (c' ψ) ψ)
    (h2 : HasDerivAt c' c'' ψ) (hG : HasDerivAt G G' (c ψ)) (hpG : ∀ᶠ x in 𝓝 ψ, c' x ^ 2 = G (c x))
    (hne : c' ψ ≠ 0) : G' = 2 * c'' := by
  have hA := power_slope h2
  have hB : HasDerivAt (fun x => c' x ^ 2) (G' * c' ψ) ψ := (hG.comp ψ h1).congr_of_eventuallyEq hpG
  have e := hA.unique hB
  have e' : G' * c' ψ = 2 * c'' * c' ψ := by linarith
  exact mul_right_cancel₀ hne e'

/-- dp/dc = 2 c'' EXISTS: where `c` has slope `c'` at every point near `ψ`, `c'` is differentiable at `ψ` and
`c'(ψ) ≠ 0`, the power is, near `ψ`, a function `G` of the capital, and `G'(c(ψ)) = 2 c''(ψ)`. (`G = c'² ∘ c⁻¹`
with `c⁻¹` the local inverse.) -/
theorem trade_slope {c c' : ℝ → ℝ} {ψ c'' : ℝ} (h1 : ∀ᶠ x in 𝓝 ψ, HasDerivAt c (c' x) x)
    (h2 : HasDerivAt c' c'' ψ) (hne : c' ψ ≠ 0) :
    ∃ G : ℝ → ℝ, (∀ᶠ x in 𝓝 ψ, c' x ^ 2 = G (c x)) ∧ HasDerivAt G (2 * c'') (c ψ) := by
  have hs : HasStrictDerivAt c (c' ψ) ψ :=
    hasStrictDerivAt_of_hasDerivAt_of_continuousAt h1 h2.continuousAt
  refine ⟨fun y => c' (hs.localInverse c (c' ψ) ψ hne y) ^ 2, ?_, ?_⟩
  · filter_upwards [hs.eventually_left_inverse hne] with x hx
    rw [hx]
  · have hL := (hs.to_localInverse hne).hasDerivAt
    have hLψ : hs.localInverse c (c' ψ) ψ hne (c ψ) = ψ := (hs.eventually_left_inverse hne).self_of_nhds
    have hp : HasDerivAt (fun x => c' x ^ 2) (2 * c' ψ * c'') (hs.localInverse c (c' ψ) ψ hne (c ψ)) := by
      rw [hLψ]
      exact power_slope h2
    have h := hp.comp (c ψ) hL
    convert h using 1
    field_simp

/-! ## (4) The trade -/

/-- A continuous function that never vanishes on a convex set keeps one sign there. -/
theorem one_sign_of_ne_zero {g : ℝ → ℝ} {I : Set ℝ} (hI : Convex ℝ I) (hg : ContinuousOn g I)
    (hne : ∀ x ∈ I, g x ≠ 0) : (∀ x ∈ I, 0 < g x) ∨ (∀ x ∈ I, g x < 0) := by
  by_contra hcon
  push Not at hcon
  obtain ⟨⟨a, ha, hga⟩, ⟨b, hb, hgb⟩⟩ := hcon
  have hga' : g a < 0 := lt_of_le_of_ne hga (hne a ha)
  have hgb' : 0 < g b := lt_of_le_of_ne hgb (hne b hb).symm
  have h0 : (0 : ℝ) ∈ Set.Icc (g a) (g b) := ⟨hga'.le, hgb'.le⟩
  obtain ⟨x, hx, hgx⟩ := hI.isPreconnected.intermediate_value ha hb hg h0
  exact hne x hx hgx

/-- THE TRADE: on a convex set where `c'' < 0` and `c'` keeps one sign, more stored capital means less power:
`c ψ₁ < c ψ₂ → c'(ψ₂)² < c'(ψ₁)²`. -/
theorem trade {c c' c'' : ℝ → ℝ} {I : Set ℝ} (hI : Convex ℝ I)
    (h1 : ∀ x ∈ I, HasDerivAt c (c' x) x) (h2 : ∀ x ∈ I, HasDerivAt c' (c'' x) x)
    (hcurv : ∀ x ∈ I, c'' x < 0) (hsign : (∀ x ∈ I, 0 < c' x) ∨ (∀ x ∈ I, c' x < 0))
    {ψ₁ ψ₂ : ℝ} (hψ₁ : ψ₁ ∈ I) (hψ₂ : ψ₂ ∈ I) (hc : c ψ₁ < c ψ₂) : c' ψ₂ ^ 2 < c' ψ₁ ^ 2 := by
  have hc'anti : StrictAntiOn c' I :=
    strictAntiOn_of_deriv_neg hI (fun x hx => (h2 x hx).continuousAt.continuousWithinAt)
      (fun x hx => by
        rw [(h2 x (interior_subset hx)).deriv]
        exact hcurv x (interior_subset hx))
  have hccont : ContinuousOn c I := fun x hx => (h1 x hx).continuousAt.continuousWithinAt
  rcases hsign with hpos | hneg
  · have hmono : StrictMonoOn c I :=
      strictMonoOn_of_deriv_pos hI hccont (fun x hx => by
        rw [(h1 x (interior_subset hx)).deriv]
        exact hpos x (interior_subset hx))
    have hlt : ψ₁ < ψ₂ := (hmono.lt_iff_lt hψ₁ hψ₂).mp hc
    have hd : c' ψ₂ < c' ψ₁ := hc'anti hψ₁ hψ₂ hlt
    have hp2 : 0 < c' ψ₂ := hpos ψ₂ hψ₂
    nlinarith
  · have hanti : StrictAntiOn c I :=
      strictAntiOn_of_deriv_neg hI hccont (fun x hx => by
        rw [(h1 x (interior_subset hx)).deriv]
        exact hneg x (interior_subset hx))
    have hlt : ψ₂ < ψ₁ := (hanti.lt_iff_gt hψ₁ hψ₂).mp hc
    have hd : c' ψ₁ < c' ψ₂ := hc'anti hψ₂ hψ₁ hlt
    have hn2 : c' ψ₂ < 0 := hneg ψ₂ hψ₂
    nlinarith

/-- The two orders are exactly reversed: `c ψ₁ < c ψ₂ ↔ c'(ψ₂)² < c'(ψ₁)²`. -/
theorem trade_iff {c c' c'' : ℝ → ℝ} {I : Set ℝ} (hI : Convex ℝ I)
    (h1 : ∀ x ∈ I, HasDerivAt c (c' x) x) (h2 : ∀ x ∈ I, HasDerivAt c' (c'' x) x)
    (hcurv : ∀ x ∈ I, c'' x < 0) (hsign : (∀ x ∈ I, 0 < c' x) ∨ (∀ x ∈ I, c' x < 0))
    {ψ₁ ψ₂ : ℝ} (hψ₁ : ψ₁ ∈ I) (hψ₂ : ψ₂ ∈ I) : c ψ₁ < c ψ₂ ↔ c' ψ₂ ^ 2 < c' ψ₁ ^ 2 := by
  refine ⟨trade hI h1 h2 hcurv hsign hψ₁ hψ₂, fun hp => ?_⟩
  rcases lt_trichotomy (c ψ₁) (c ψ₂) with h | h | h
  · exact h
  · -- equal capital: then the lags agree (c is strictly monotone), so the powers agree
    have hinj : Set.InjOn c I := by
      have hccont : ContinuousOn c I := fun x hx => (h1 x hx).continuousAt.continuousWithinAt
      rcases hsign with hpos | hneg
      · exact (strictMonoOn_of_deriv_pos hI hccont (fun x hx => by
          rw [(h1 x (interior_subset hx)).deriv]; exact hpos x (interior_subset hx))).injOn
      · exact (strictAntiOn_of_deriv_neg hI hccont (fun x hx => by
          rw [(h1 x (interior_subset hx)).deriv]; exact hneg x (interior_subset hx))).injOn
    have := hinj hψ₁ hψ₂ h
    subst this
    exact absurd hp (lt_irrefl _)
  · have := trade hI h1 h2 hcurv hsign hψ₂ hψ₁ h
    exact absurd (lt_trans hp this) (lt_irrefl _)

/-- The trade with "nonzero" in place of "one sign": on a convex set a continuous nonvanishing `c'` keeps one
sign. -/
theorem trade_of_ne_zero {c c' c'' : ℝ → ℝ} {I : Set ℝ} (hI : Convex ℝ I)
    (h1 : ∀ x ∈ I, HasDerivAt c (c' x) x) (h2 : ∀ x ∈ I, HasDerivAt c' (c'' x) x)
    (hcurv : ∀ x ∈ I, c'' x < 0) (hne : ∀ x ∈ I, c' x ≠ 0)
    {ψ₁ ψ₂ : ℝ} (hψ₁ : ψ₁ ∈ I) (hψ₂ : ψ₂ ∈ I) (hc : c ψ₁ < c ψ₂) : c' ψ₂ ^ 2 < c' ψ₁ ^ 2 :=
  trade hI h1 h2 hcurv
    (one_sign_of_ne_zero hI (fun x hx => (h2 x hx).continuousAt.continuousWithinAt) hne) hψ₁ hψ₂ hc

/-- NO CO-RISE: on such a stretch stored capital and power never rise together. -/
theorem no_corise {c c' c'' : ℝ → ℝ} {I : Set ℝ} (hI : Convex ℝ I)
    (h1 : ∀ x ∈ I, HasDerivAt c (c' x) x) (h2 : ∀ x ∈ I, HasDerivAt c' (c'' x) x)
    (hcurv : ∀ x ∈ I, c'' x < 0) (hne : ∀ x ∈ I, c' x ≠ 0)
    {ψ₁ ψ₂ : ℝ} (hψ₁ : ψ₁ ∈ I) (hψ₂ : ψ₂ ∈ I) : ¬ (c ψ₁ < c ψ₂ ∧ c' ψ₁ ^ 2 ≤ c' ψ₂ ^ 2) := by
  rintro ⟨hc, hp⟩
  have := trade_of_ne_zero hI h1 h2 hcurv hne hψ₁ hψ₂ hc
  linarith

/-- THE ONE-SIGN HYPOTHESIS CANNOT BE DROPPED: `c(x) = −x²/2 − x³` has `c'' = −1 − 6x < 0` on `(−1/6, 1)`, but `c'`
changes sign at `0`, and at `ψ₁ = −3/20`, `ψ₂ = 2/25` capital and power both rise. -/
theorem one_sign_needed :
    ∃ c c' c'' : ℝ → ℝ, ∃ ψ₁ ψ₂ : ℝ, ψ₁ ∈ Set.Ioo (-1 / 6 : ℝ) 1 ∧ ψ₂ ∈ Set.Ioo (-1 / 6 : ℝ) 1 ∧
      (∀ x, HasDerivAt c (c' x) x) ∧ (∀ x, HasDerivAt c' (c'' x) x) ∧
      (∀ x ∈ Set.Ioo (-1 / 6 : ℝ) 1, c'' x < 0) ∧ c ψ₁ < c ψ₂ ∧ c' ψ₁ ^ 2 < c' ψ₂ ^ 2 := by
  refine ⟨fun x => -(x ^ 2 / 2) - x ^ 3, fun x => -x - 3 * x ^ 2, fun x => -1 - 6 * x, -3 / 20, 2 / 25,
    ⟨by norm_num, by norm_num⟩, ⟨by norm_num, by norm_num⟩, ?_, ?_, ?_, by norm_num, by norm_num⟩
  · intro x
    have h := ((hasDerivAt_pow 2 x).div_const 2).neg.sub (hasDerivAt_pow 3 x)
    convert h using 1
    push_cast
    ring
  · intro x
    have h := (hasDerivAt_id' x).neg.sub ((hasDerivAt_pow 2 x).const_mul 3)
    convert h using 1
    push_cast
    ring
  · intro x hx
    have := hx.1
    linarith

/-- THE TRADE IS PER STRETCH: two stable settled states on DIFFERENT stretches of the stable branch, with the flow
in the same direction, can have more capital AND more power. Here `c'' = −(x² − 1)(x² − 4)` is negative at `9/10`
and at `21/10`, positive between them (at `3/2`), `c' > 0` at both, and capital and power both rise. -/
theorem stretch_needed :
    ∃ c c' c'' : ℝ → ℝ, ∃ ψ₁ ψ₂ : ℝ, (∀ x, HasDerivAt c (c' x) x) ∧ (∀ x, HasDerivAt c' (c'' x) x) ∧
      c'' ψ₁ < 0 ∧ c'' ψ₂ < 0 ∧ 0 < c'' ((ψ₁ + ψ₂) / 2) ∧ 0 < c' ψ₁ ∧ 0 < c' ψ₂ ∧
      c ψ₁ < c ψ₂ ∧ c' ψ₁ ^ 2 < c' ψ₂ ^ 2 := by
  refine ⟨fun x => 3 * x - x ^ 6 / 30 + 5 * x ^ 4 / 12 - 2 * x ^ 2,
    fun x => 3 - x ^ 5 / 5 + 5 * x ^ 3 / 3 - 4 * x, fun x => -(x ^ 4) + 5 * x ^ 2 - 4, 9 / 10, 21 / 10,
    ?_, ?_, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩
  · intro x
    have h := ((((hasDerivAt_id' x).const_mul 3).sub ((hasDerivAt_pow 6 x).div_const 30)).add
      (((hasDerivAt_pow 4 x).const_mul 5).div_const 12)).sub ((hasDerivAt_pow 2 x).const_mul 2)
    convert h using 1
    push_cast
    ring
  · intro x
    have h := (((hasDerivAt_const x (3 : ℝ)).sub ((hasDerivAt_pow 5 x).div_const 5)).add
      (((hasDerivAt_pow 3 x).const_mul 5).div_const 3)).sub ((hasDerivAt_id' x).const_mul 4)
    convert h using 1
    push_cast
    ring

/-! ## (5) The Hebbian instance: `b = K cos u − K²/(2r)`, `K* = r cos u`, `c = (r/2) cos² u` -/

/-- The Hebbian bond's settled capital: `c(ψ) = (r/2) cos² ψ`. -/
noncomputable def hebbCap (r ψ : ℝ) : ℝ := r / 2 * Real.cos ψ ^ 2

/-- Its slope: `c' = −r cos ψ sin ψ`. -/
theorem hebb_deriv (r ψ : ℝ) : HasDerivAt (hebbCap r) (-(r * Real.cos ψ * Real.sin ψ)) ψ := by
  have h := ((Real.hasDerivAt_cos ψ).fun_pow 2).const_mul (r / 2)
  unfold hebbCap
  convert h using 1
  push_cast
  ring

/-- Its curvature: `c'' = −r cos 2ψ`. -/
theorem hebb_deriv2 (r ψ : ℝ) :
    HasDerivAt (fun x => -(r * Real.cos x * Real.sin x)) (-(r * Real.cos (2 * ψ))) ψ := by
  have h := (((Real.hasDerivAt_cos ψ).const_mul r).mul (Real.hasDerivAt_sin ψ)).neg
  convert h using 1
  rw [Real.cos_two_mul]
  linear_combination (-r) * Real.sin_sq_add_cos_sq ψ

/-- THE HEBBIAN TRADE, RECOVERED: `p = c'² = (r cos ψ sin ψ)² = 2c(r − 2c)` (the statement of
`SelfWritingRing.settled_trade`, restated). -/
theorem hebb_power (r ψ : ℝ) :
    (-(r * Real.cos ψ * Real.sin ψ)) ^ 2 = 2 * hebbCap r ψ * (r - 2 * hebbCap r ψ) ∧
      (-(r * Real.cos ψ * Real.sin ψ)) ^ 2 = (r * Real.cos ψ * Real.sin ψ) ^ 2 := by
  unfold hebbCap
  constructor
  · linear_combination (r * Real.cos ψ) ^ 2 * Real.sin_sq_add_cos_sq ψ
  · ring

/-- The general slope `dp/dc = 2c''` is, for the Hebbian bond, the slope of `2c(r − 2c)` in `c`: `2r − 8c`. -/
theorem hebb_trade_slope (r ψ : ℝ) : 2 * (-(r * Real.cos (2 * ψ))) = 2 * r - 8 * hebbCap r ψ := by
  unfold hebbCap
  rw [Real.cos_two_mul]
  ring

/-- The Hebbian second-order form (`SelfWritingRing.bondForm`, restated) is `bondQuad` with `A = −r cos² ψ`,
`B = −sin ψ`, `D = −1/r`. -/
theorem hebb_bondQuad (r ψ x y : ℝ) :
    bondQuad (-(r * Real.cos ψ ^ 2)) (-Real.sin ψ) (-(1 / r)) x y
      = -(r * Real.cos ψ ^ 2) * x ^ 2 - 2 * Real.sin ψ * x * y - y ^ 2 / r := by
  unfold bondQuad
  ring

/-- Its Schur complement is the Hebbian curvature: `−r cos² ψ − sin² ψ/(−1/r) = −r cos 2ψ = c''`. -/
theorem hebb_schur {r : ℝ} (hr : r ≠ 0) (ψ : ℝ) :
    schur (-(r * Real.cos ψ ^ 2)) (-Real.sin ψ) (-(1 / r)) = -(r * Real.cos (2 * ψ)) := by
  unfold schur
  rw [Real.cos_two_mul, Real.cos_sq']
  field_simp
  ring

/-- The Hebbian bond capital on the (lag, strength) plane. -/
noncomputable def hebbBond (r : ℝ) (q : ℝ × ℝ) : ℝ := q.2 * Real.cos q.1 - q.2 ^ 2 / (2 * r)

/-- The Hebbian bond's slope: `∂b/∂u = −K sin u`, `∂b/∂K = cos u − K/r`. -/
theorem hebbBond_hasFDerivAt (r : ℝ) (q : ℝ × ℝ) :
    HasFDerivAt (hebbBond r) (grad2 (-(q.2 * Real.sin q.1)) (Real.cos q.1 - q.2 / r)) q := by
  have h1 : HasFDerivAt (fun q : ℝ × ℝ => q.2 * Real.cos q.1)
      (q.2 • (-Real.sin q.1 • ContinuousLinearMap.fst ℝ ℝ ℝ)
        + Real.cos q.1 • ContinuousLinearMap.snd ℝ ℝ ℝ) q :=
    (hasFDerivAt_snd).mul (hasFDerivAt_fst.cos)
  have h2 : HasFDerivAt (fun q : ℝ × ℝ => q.2 * q.2)
      (q.2 • ContinuousLinearMap.snd ℝ ℝ ℝ + q.2 • ContinuousLinearMap.snd ℝ ℝ ℝ) q :=
    (hasFDerivAt_snd).mul hasFDerivAt_snd
  have h3 := h2.const_mul (1 / (2 * r))
  have e : hebbBond r = fun q : ℝ × ℝ => q.2 * Real.cos q.1 - 1 / (2 * r) * (q.2 * q.2) := by
    funext q
    unfold hebbBond
    ring
  rw [e]
  convert h1.sub h3 using 1
  ext <;> simp [grad2]
  ring_nf

/-- The slope of the Hebbian bond's lag slope `∂b/∂u = −K sin u`. -/
theorem hebbBu_hasFDerivAt (q : ℝ × ℝ) :
    HasFDerivAt (fun q : ℝ × ℝ => -(q.2 * Real.sin q.1)) (grad2 (-(q.2 * Real.cos q.1)) (-Real.sin q.1)) q := by
  have h1 : HasFDerivAt (fun q : ℝ × ℝ => q.2 * Real.sin q.1)
      (q.2 • (Real.cos q.1 • ContinuousLinearMap.fst ℝ ℝ ℝ)
        + Real.sin q.1 • ContinuousLinearMap.snd ℝ ℝ ℝ) q :=
    (hasFDerivAt_snd).mul (hasFDerivAt_fst.sin)
  convert h1.neg using 1
  ext <;> simp [grad2]

/-- The slope of the Hebbian bond's strength slope `∂b/∂K = cos u − K/r`. -/
theorem hebbBK_hasFDerivAt (r : ℝ) (q : ℝ × ℝ) :
    HasFDerivAt (fun q : ℝ × ℝ => Real.cos q.1 - q.2 / r) (grad2 (-Real.sin q.1) (-(1 / r))) q := by
  have h1 : HasFDerivAt (fun q : ℝ × ℝ => Real.cos q.1) (-Real.sin q.1 • ContinuousLinearMap.fst ℝ ℝ ℝ) q :=
    hasFDerivAt_fst.cos
  have hs : HasFDerivAt (fun q : ℝ × ℝ => q.2) (ContinuousLinearMap.snd ℝ ℝ ℝ) q := hasFDerivAt_snd
  have h2 := hs.const_mul (1 / r)
  have e : (fun q : ℝ × ℝ => Real.cos q.1 - q.2 / r) = fun q : ℝ × ℝ => Real.cos q.1 - 1 / r * q.2 := by
    funext q
    ring
  rw [e]
  convert h1.sub h2 using 1
  ext <;> simp [grad2]

/-- No strength holds more than the settled one: `b(u, K) ≤ b(u, r cos u)` (for `r > 0`). -/
theorem hebbBond_le_settled {r : ℝ} (hr : 0 < r) (u K : ℝ) :
    hebbBond r (u, K) ≤ hebbBond r (u, r * Real.cos u) := by
  have e : hebbBond r (u, r * Real.cos u) - hebbBond r (u, K) = (K - r * Real.cos u) ^ 2 / (2 * r) := by
    unfold hebbBond
    field_simp
    ring
  have h : 0 ≤ (K - r * Real.cos u) ^ 2 / (2 * r) := by positivity
  linarith

/-- At the settled strength the Hebbian bond holds `c(u) = (r/2) cos² u`. -/
theorem hebbBond_settled {r : ℝ} (hr : r ≠ 0) (u : ℝ) : hebbCap r u = hebbBond r (u, r * Real.cos u) := by
  unfold hebbCap hebbBond
  field_simp
  ring

/-- THE GENERAL LEMMAS APPLY TO THE HEBBIAN BOND: with `b = K cos u − K²/(2r)`, `K* = r cos u` and `r > 0`, every
hypothesis of `reduced_curvature_of_max` holds, and it returns the envelope slope `c' = −r cos ψ sin ψ` and the
curvature `c'' = −r cos 2ψ` (the same values `hebb_deriv` and `hebb_deriv2` compute directly). -/
theorem hebb_reduced {r : ℝ} (hr : 0 < r) (ψ : ℝ) :
    HasDerivAt (hebbCap r) (-(r * Real.cos ψ * Real.sin ψ)) ψ ∧
      HasDerivAt (deriv (hebbCap r)) (-(r * Real.cos (2 * ψ))) ψ := by
  have hD : -(1 / r) ≠ 0 := by
    have : 0 < 1 / r := by positivity
    linarith
  obtain ⟨-, hc1, -, hc2⟩ := reduced_curvature_of_max (b := hebbBond r)
    (bu := fun q : ℝ × ℝ => -(q.2 * Real.sin q.1)) (bK := fun q : ℝ × ℝ => Real.cos q.1 - q.2 / r)
    (Ks := fun u => r * Real.cos u) (c := hebbCap r) (ψ := ψ)
    (A := -(r * Real.cos ψ * Real.cos ψ)) (B := -Real.sin ψ) (B' := -Real.sin ψ) (D := -(1 / r))
    (Filter.Eventually.of_forall (fun q => hebbBond_hasFDerivAt r q))
    (hebbBu_hasFDerivAt (ψ, r * Real.cos ψ)) (hebbBK_hasFDerivAt r (ψ, r * Real.cos ψ)) hD
    (Filter.Eventually.of_forall (fun u => ((Real.differentiableAt_cos).const_mul r)))
    (Filter.Eventually.of_forall (fun u K => hebbBond_le_settled hr u K))
    (Filter.Eventually.of_forall (fun u => hebbBond_settled hr.ne' u))
  refine ⟨?_, ?_⟩
  · have h := hc1.self_of_nhds
    convert h using 1
  · have e : schur (-(r * Real.cos ψ * Real.cos ψ)) (-Real.sin ψ) (-(1 / r)) = -(r * Real.cos (2 * ψ)) := by
      rw [← hebb_schur hr.ne' ψ]
      congr 1
      ring
    rw [e] at hc2
    exact hc2

/-- THE HEBBIAN TRADE FROM THE GENERAL ONE: for `r > 0` and lags `0 < ψ₁, ψ₂ < π/4` (where `c'' = −r cos 2ψ < 0`
and `c' = −r cos ψ sin ψ < 0`), more stored capital means less power. -/
theorem hebb_trade {r : ℝ} (hr : 0 < r) {ψ₁ ψ₂ : ℝ} (h₁ : ψ₁ ∈ Set.Ioo 0 (Real.pi / 4))
    (h₂ : ψ₂ ∈ Set.Ioo 0 (Real.pi / 4)) (hc : hebbCap r ψ₁ < hebbCap r ψ₂) :
    (r * Real.cos ψ₂ * Real.sin ψ₂) ^ 2 < (r * Real.cos ψ₁ * Real.sin ψ₁) ^ 2 := by
  have hcos : ∀ x ∈ Set.Ioo 0 (Real.pi / 4), 0 < Real.cos x := fun x hx =>
    Real.cos_pos_of_mem_Ioo ⟨by linarith [hx.1, Real.pi_pos], by linarith [hx.2, Real.pi_pos]⟩
  have hsin : ∀ x ∈ Set.Ioo 0 (Real.pi / 4), 0 < Real.sin x := fun x hx =>
    Real.sin_pos_of_pos_of_lt_pi hx.1 (by linarith [hx.2, Real.pi_pos])
  have hcos2 : ∀ x ∈ Set.Ioo 0 (Real.pi / 4), 0 < Real.cos (2 * x) := fun x hx =>
    Real.cos_pos_of_mem_Ioo ⟨by linarith [hx.1, Real.pi_pos], by linarith [hx.2, Real.pi_pos]⟩
  have h := trade (c := hebbCap r) (c' := fun x => -(r * Real.cos x * Real.sin x))
    (c'' := fun x => -(r * Real.cos (2 * x))) (convex_Ioo 0 (Real.pi / 4))
    (fun x _ => hebb_deriv r x) (fun x _ => hebb_deriv2 r x)
    (fun x hx => by have := mul_pos hr (hcos2 x hx); linarith)
    (Or.inr (fun x hx => by
      have := mul_pos (mul_pos hr (hcos x hx)) (hsin x hx)
      linarith)) h₁ h₂ hc
  simpa [neg_sq] using h

/-- THE HEBBIAN EDGE: at `ψ = π/4` the curvature `−r cos 2ψ` is zero and the power `(r cos ψ sin ψ)²` is
stationary. -/
theorem hebb_edge (r : ℝ) :
    -(r * Real.cos (2 * (Real.pi / 4))) = 0 ∧
      HasDerivAt (fun x => (-(r * Real.cos x * Real.sin x)) ^ 2) 0 (Real.pi / 4) := by
  have e : -(r * Real.cos (2 * (Real.pi / 4))) = 0 := by
    rw [show 2 * (Real.pi / 4) = Real.pi / 2 by ring, Real.cos_pi_div_two]
    ring
  exact ⟨e, power_stationary_at_edge (hebb_deriv2 r (Real.pi / 4)) e⟩

/-! ## Node records -/

def node_bondQuad_isGreatest : NodeMeta :=
  { decl := ``bondQuad_isGreatest, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MAXIMUM OVER THE STRENGTH: for D < 0, max_y (A x^2 + 2 B x y + D y^2) = (A - B^2/D) x^2, reached at y = -(B/D) x",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_bondQuad_neg_iff : NodeMeta :=
  { decl := ``bondQuad_neg_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "For D < 0 the form A x^2 + 2 B x y + D y^2 is negative at every nonzero (x, y) iff the Schur complement A - B^2/D is negative",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_bondQuad_pos_witness : NodeMeta :=
  { decl := ``bondQuad_pos_witness, rung := 0, kind := .proven, root := .mathematics,
    title := "If A - B^2/D > 0 the form A x^2 + 2 B x y + D y^2 is positive at (1, -B/D)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hess2_diag : NodeMeta :=
  { decl := ``hess2_diag, rung := 0, kind := .proven, root := .mathematics,
    title := "The bond's second-order form A x^2 + 2 B x y + D y^2 is the diagonal of the bilinear map built from the slopes (A, B) of db/du and (B, D) of db/dK",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_partial_lag : NodeMeta :=
  { decl := ``partial_lag, rung := 0, kind := .proven, root := .mathematics,
    title := "The lag part of the plane slope of b(u, K) is the slope of the lag slice: db/du",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_partial_strength : NodeMeta :=
  { decl := ``partial_strength, rung := 0, kind := .proven, root := .mathematics,
    title := "The strength part of the plane slope of b(u, K) is the slope of the strength slice: db/dK",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_rest_of_max : NodeMeta :=
  { decl := ``rest_of_max, rung := 0, kind := .proven, root := .mathematics,
    title := "The write rests at a best strength: if K* maximises b(u, .) and b is differentiable there, db/dK = 0 at (u, K*)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_settled_is_sup : NodeMeta :=
  { decl := ``settled_is_sup, rung := 0, kind := .proven, root := .mathematics,
    title := "At a maximising strength the settled capital is the supremum over strengths: b(u, K*) = sup_K b(u, K)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_envelope : NodeMeta :=
  { decl := ``envelope, rung := 0, kind := .proven, root := .mathematics,
    title := "THE ENVELOPE: if b is differentiable at (psi, K*(psi)) with db/dK = 0 there, K* is differentiable at psi and c = b(., K*(.)) near psi, then c'(psi) = db/du (psi, K*(psi))",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_envelope_of_max : NodeMeta :=
  { decl := ``envelope_of_max, rung := 0, kind := .proven, root := .mathematics,
    title := "The envelope at a maximising strength: c'(psi) = db/du (psi, K*(psi)) when K*(psi) maximises b(psi, .)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_settled_pull_power : NodeMeta :=
  { decl := ``settled_pull_power, rung := 0, kind := .proven, root := .mathematics,
    title := "The settled pull f = -db/du equals -c'(psi), and the power per bond f^2 equals c'(psi)^2",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_reduced_curvature : NodeMeta :=
  { decl := ``reduced_curvature, rung := 0, kind := .proven, root := .mathematics,
    title := "THE REDUCED CURVATURE: with b twice differentiable at the settled point (slopes (A, B), (B', D) of db/du, db/dK; D != 0), K* differentiable and the write at rest along the branch, B' = B, c' = db/du(., K*(.)) near psi and c''(psi) = A - B^2/D",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_reduced_curvature_of_max : NodeMeta :=
  { decl := ``reduced_curvature_of_max, rung := 0, kind := .proven, root := .mathematics,
    title := "The reduced curvature c''(psi) = A - B^2/D when K* maximises b(u, .) near psi (rest condition from maximality)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_form_neg_iff_curvature : NodeMeta :=
  { decl := ``form_neg_iff_curvature, rung := 0, kind := .proven, root := .mathematics,
    title := "THE STABILITY SIGN PER BOND: under the reduced-curvature hypotheses with D < 0, the bond's second-order form at the settled point is negative at every nonzero change iff c''(psi) < 0",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_power_slope : NodeMeta :=
  { decl := ``power_slope, rung := 0, kind := .proven, root := .mathematics,
    title := "Along settled states the power p = c'^2 has slope 2 c'(psi) c''(psi)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_power_stationary_at_edge : NodeMeta :=
  { decl := ``power_stationary_at_edge, rung := 0, kind := .proven, root := .mathematics,
    title := "THE EDGE: where c''(psi) = 0 the power p = c'^2 is stationary",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_trade_slope_of_chain : NodeMeta :=
  { decl := ``trade_slope_of_chain, rung := 0, kind := .proven, root := .mathematics,
    title := "dp/dc = 2 c'' without dividing: if c'^2 = G o c near psi, G differentiable at c(psi) and c'(psi) != 0, then G'(c(psi)) = 2 c''(psi)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_trade_slope : NodeMeta :=
  { decl := ``trade_slope, rung := 0, kind := .proven, root := .mathematics,
    title := "dp/dc = 2 c'' exists: where c has slope c' near psi, c' differentiable at psi and c'(psi) != 0, the power is locally a function G of the capital with G'(c(psi)) = 2 c''(psi)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_one_sign_of_ne_zero : NodeMeta :=
  { decl := ``one_sign_of_ne_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "A continuous function that never vanishes on a convex subset of the line keeps one sign there",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_trade : NodeMeta :=
  { decl := ``trade, rung := 0, kind := .proven, root := .mathematics,
    title := "THE TRADE: on a convex set where c'' < 0 and c' keeps one sign, c(psi1) < c(psi2) implies c'(psi2)^2 < c'(psi1)^2 (more stored capital, less power)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_trade_iff : NodeMeta :=
  { decl := ``trade_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "On a convex set where c'' < 0 and c' keeps one sign, the capital order and the power order are exactly reversed",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_trade_of_ne_zero : NodeMeta :=
  { decl := ``trade_of_ne_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "The trade with c' nonzero in place of one sign (on a convex set a continuous nonvanishing c' keeps one sign)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_no_corise : NodeMeta :=
  { decl := ``no_corise, rung := 0, kind := .proven, root := .mathematics,
    title := "On a convex set where c'' < 0 and c' != 0, stored capital and power never rise together",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_one_sign_needed : NodeMeta :=
  { decl := ``one_sign_needed, rung := 0, kind := .proven, root := .mathematics,
    title := "Counterexample: c = -x^2/2 - x^3 has c'' < 0 on (-1/6, 1) but c' changes sign, and capital and power both rise from -3/20 to 2/25",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_stretch_needed : NodeMeta :=
  { decl := ``stretch_needed, rung := 0, kind := .proven, root := .mathematics,
    title := "Counterexample: with c'' = -(x^2 - 1)(x^2 - 4), stable states 9/10 and 21/10 on different stretches (c' > 0 at both) have capital and power rising together",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_deriv : NodeMeta :=
  { decl := ``hebb_deriv, rung := 0, kind := .proven, root := .mathematics,
    title := "Hebbian reduced capital c = (r/2) cos^2(psi) has slope c' = -r cos(psi) sin(psi)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_deriv2 : NodeMeta :=
  { decl := ``hebb_deriv2, rung := 0, kind := .proven, root := .mathematics,
    title := "Hebbian reduced capital has curvature c'' = -r cos(2 psi)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_power : NodeMeta :=
  { decl := ``hebb_power, rung := 0, kind := .proven, root := .mathematics,
    title := "The Hebbian trade recovered from p = c'^2: (r cos psi sin psi)^2 = 2c(r - 2c) with c = (r/2) cos^2(psi)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_trade_slope : NodeMeta :=
  { decl := ``hebb_trade_slope, rung := 0, kind := .proven, root := .mathematics,
    title := "For the Hebbian bond the general slope dp/dc = 2c'' = -2r cos(2 psi) equals 2r - 8c, the slope of 2c(r - 2c) in c",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_bondQuad : NodeMeta :=
  { decl := ``hebb_bondQuad, rung := 0, kind := .proven, root := .mathematics,
    title := "The Hebbian second-order form -(r cos^2 psi) x^2 - 2 sin(psi) x y - y^2/r is bondQuad with A = -r cos^2 psi, B = -sin psi, D = -1/r",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_schur : NodeMeta :=
  { decl := ``hebb_schur, rung := 0, kind := .proven, root := .mathematics,
    title := "The Hebbian Schur complement is the Hebbian curvature: -r cos^2 psi - sin^2 psi/(-1/r) = -r cos(2 psi) (r != 0)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_reduced : NodeMeta :=
  { decl := ``hebb_reduced, rung := 0, kind := .proven, root := .mathematics,
    title := "The general envelope and curvature lemmas apply to b = K cos u - K^2/(2r), K* = r cos u (r > 0): c' = -r cos psi sin psi, c'' = -r cos(2 psi)",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_trade : NodeMeta :=
  { decl := ``hebb_trade, rung := 0, kind := .proven, root := .mathematics,
    title := "The Hebbian trade from the general one (r > 0, 0 < psi1, psi2 < pi/4): c(psi1) < c(psi2) implies (r cos psi2 sin psi2)^2 < (r cos psi1 sin psi1)^2",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

def node_hebb_edge : NodeMeta :=
  { decl := ``hebb_edge, rung := 0, kind := .proven, root := .mathematics,
    title := "At psi = pi/4 the Hebbian curvature -r cos(2 psi) is zero and the power is stationary",
    paper := "OneCapitalTrade.lean; v15/DESIGN.md 11.246" }

end Foundation.Rung0.OneCapitalTrade
