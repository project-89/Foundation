/-
Rung 0 (substrate) — the LaSalle invariance principle (core). Stage 2 of the genuine ascent-law arc.

Built on mathlib's ω-limit machinery (`Dynamics/OmegaLimit`) — LaSalle/Lyapunov are ABSENT from
mathlib, so this is an upstreamable contribution. The mathematical core: a continuous Lyapunov
function `V` that is non-increasing along a trajectory and bounded below CONVERGES to some `c`, and
`V` is CONSTANT (`= c`) on the ω-limit set. Since the ω-limit set is also INVARIANT
(`isInvariant_omegaLimit`), the trajectory converges to an invariant subset of the level set
`{V = c}` — the LaSalle conclusion (descent has stopped on the limit set).

For the coherence gradient flow (`Ascent.lean`: `V̇ = −‖∇H‖²`), constancy of `V` on the invariant
ω-limit forces `V̇ = 0` there, i.e. `∇H = 0`: the limit set consists of CRITICAL POINTS = phase-locked
modes. That last step (constant-on-invariant ⇒ `∇H=0`, using the flow's differentiability) is Stage 3.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Ascent

namespace Foundation.Rung0
open Foundation.Meta Filter Topology

variable {α : Type*} [TopologicalSpace α]

/-- A continuous `V` non-increasing along the trajectory `t ↦ ϕ t x` and bounded below converges to
its infimum along the trajectory (monotone/antitone convergence). This produces the constant `c` the
LaSalle core consumes. -/
theorem tendsto_lyapunov_atInf {α : Type*} (ϕ : ℝ → α → α) (V : α → ℝ) (x : α)
    (hanti : Antitone fun t => V (ϕ t x))
    (hbdd : BddBelow (Set.range fun t => V (ϕ t x))) :
    Tendsto (fun t => V (ϕ t x)) atTop (𝓝 (⨅ t, V (ϕ t x))) :=
  tendsto_atTop_ciInf hanti hbdd

/-- **LaSalle invariance principle (core).** If `V` is continuous and `V(ϕ t x) → c` as `t → ∞`, then
`V` is constant `= c` on the ω-limit set: `ω(x) ⊆ {y | V y = c}`. Together with `isInvariant_omegaLimit`
(mathlib), `ω(x)` is an INVARIANT subset of that level set — the LaSalle conclusion. -/
theorem lasalle_const_on_omegaLimit (ϕ : ℝ → α → α) (V : α → ℝ) (hV : Continuous V) (x : α) {c : ℝ}
    (hc : Tendsto (fun t => V (ϕ t x)) atTop (𝓝 c)) :
    ∀ y ∈ omegaLimit atTop ϕ {x}, V y = c := by
  intro y hy
  -- `y` is a map-cluster-point of the trajectory `t ↦ ϕ t x`.
  have hmcp : MapClusterPt y atTop fun t => ϕ t x := by
    rw [mapClusterPt_iff_frequently]
    intro n hn
    refine ((mem_omegaLimit_iff_frequently₂ atTop ϕ {x} y).1 hy n hn).mono fun t ht => ?_
    simpa only [Set.image_singleton, Set.singleton_inter_nonempty] using ht
  -- push it through the continuous `V`: `V y` is a cluster value of `V(ϕ t x)`.
  have hVcp : MapClusterPt (V y) atTop fun t => V (ϕ t x) :=
    MapClusterPt.continuousAt_comp hV.continuousAt hmcp
  -- but `V(ϕ t x) → c`; a cluster value of a convergent net is the limit (T2).
  by_contra hne
  obtain ⟨U, W, hUo, hWo, hVyU, hcW, hUW⟩ := t2_separation hne
  have hfreq : ∃ᶠ t in atTop, V (ϕ t x) ∈ U :=
    hVcp.frequently (eventually_of_mem (hUo.mem_nhds hVyU) fun _ h => h)
  have hev : ∀ᶠ t in atTop, V (ϕ t x) ∈ W :=
    hc.eventually (eventually_of_mem (hWo.mem_nhds hcW) fun _ h => h)
  obtain ⟨t, htU, htW⟩ := (hfreq.and_eventually hev).exists
  exact Set.disjoint_left.mp hUW htU htW

set_option maxHeartbeats 400000 in
/-- **Stage 3 — LaSalle for gradient flows ⇒ convergence to phase-locked modes.** Let `ϕ` be a
genuine flow (mathlib `Flow ℝ β`) on a real Hilbert space that is the gradient flow of `H`
(initial velocity `−∇H`, with `∇H = g`); `H` continuous and `H(ϕ t x) → c`. Then every ω-limit
point of `x` is a CRITICAL POINT: `g y = 0`.

This closes the genuine ascent law. The ω-limit is INVARIANT — derived here from the `Flow`
structure via mathlib's `Flow.isInvariant_omegaLimit` (NB: this needs `ϕ : Flow`, not a bare
function — ω-limit invariance genuinely requires the flow composition law). On the invariant ω-limit
`H ≡ c` (Stage 2), so the trajectory through `y` has `d/dt H(ϕ s y) = 0`; but the gradient-flow rate
(Stage 1, `Ascent.lean`) gives `d/dt H(ϕ s y) = −‖g y‖²`. Uniqueness of the derivative forces
`‖g y‖² = 0`, i.e. `g y = 0`. So the limit set IS the phase-locked modes (`∇H = 0`) — the program's
central claim, kernel-certified, replacing the circular canon Theorem 7.1, with NO assumed
invariance/identity (both come free from `Flow`). (The `I_φ ↔ −H` capital restatement is editorial;
packaging the coherence gradient flow as a concrete `Flow` is a separate construction.) -/
theorem lasalle_gradientFlow_omegaLimit_subset_critical
    {β : Type*} [NormedAddCommGroup β] [InnerProductSpace ℝ β] [CompleteSpace β]
    (ϕ : Flow ℝ β) (H : β → ℝ) (g : β → β) (hH : Continuous H) (x : β) {c : ℝ}
    (hc : Tendsto (fun t => H (ϕ t x)) atTop (𝓝 c))
    (hgrad : ∀ z, HasGradientAt H (g z) z)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(g z)) 0) :
    ∀ y ∈ omegaLimit atTop ϕ {x}, g y = 0 := by
  intro y hy
  have hconst : ∀ z ∈ omegaLimit atTop ϕ {x}, H z = c :=
    lasalle_const_on_omegaLimit ϕ H hH x hc
  -- ω-limit invariance — FREE from the `Flow` structure (no assumed hypothesis)
  have hInvar : IsInvariant ϕ (omegaLimit atTop ϕ {x}) :=
    Flow.isInvariant_omegaLimit atTop ϕ {x}
      (fun t => tendsto_atTop_add_const_left atTop t tendsto_id)
  -- `H ≡ c` along the trajectory through `y` (invariance + Stage-2 constancy)
  have hcst : (fun s => H (ϕ s y)) = fun _ => c :=
    funext fun s => hconst (ϕ s y) (hInvar s hy)
  -- the constant trajectory has derivative `0` …
  have hzero : deriv (fun s => H (ϕ s y)) 0 = 0 := by rw [hcst]; exact deriv_const 0 c
  -- … but the gradient-flow rate (Stage 1) makes that derivative `−‖g y‖²` (using `ϕ 0 y = y`).
  have hrate : deriv (fun s => H (ϕ s y)) 0 = -‖g y‖ ^ 2 :=
    (gradientFlow_hasDerivAt (H := H) (φ := fun s => ϕ s y) (g := g y) (t := 0)
      (by simpa only [Flow.map_zero, id_eq] using hgrad y) (hflow y)).deriv
  have hsq : ‖g y‖ ^ 2 = 0 := by rw [hrate] at hzero; linarith
  exact norm_eq_zero.mp ((pow_eq_zero_iff (by norm_num : (2 : ℕ) ≠ 0)).mp hsq)

/-- Node records — the LaSalle invariance-principle core (Stage 2 of the ascent-law arc), Rung 0. -/
def node_lyapunov_tendsto : NodeMeta :=
  { decl := ``tendsto_lyapunov_atInf, rung := 0, kind := .proven,
    title := "Lyapunov convergence: V antitone-along-flow + bounded-below ⇒ V(ϕ t x) → inf (monotone convergence)",
    paper := "mathlib tendsto_atTop_ciInf; Theorem-L arc Stage 2 (feeds the LaSalle core)" }

def node_lasalle_core : NodeMeta :=
  { decl := ``lasalle_const_on_omegaLimit, rung := 0, kind := .proven,
    title := "LaSalle core: V continuous, V(ϕ t x)→c ⇒ V≡c on the ω-limit (descent stops on the invariant limit set)",
    paper := "mathlib Dynamics/OmegaLimit (isInvariant_omegaLimit); LaSalle absent from mathlib (upstreamable); Theorem-L arc Stage 2" }

def node_lasalle_critical : NodeMeta :=
  { decl := ``lasalle_gradientFlow_omegaLimit_subset_critical, rung := 0, kind := .proven,
    title := "Ascent law (capstone): gradient flow ⇒ ω-limit ⊆ {∇H=0} = phase-locked modes (the genuine 'converges to PLMs'; replaces circular canon Thm 7.1)",
    paper := "Ascent.lean (Stage 1) + LaSalle.lean (Stage 2); LT-01 Thm 7.1 (demoted, circular); Theorem-L arc Stage 3" }

end Foundation.Rung0
