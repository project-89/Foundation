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

/-! ### Stage 4 — hardening: convergence is DERIVED, not assumed.

The capstone above takes `hc : H(ϕ t x) → c` as a hypothesis. For the genuine system that is not an
input — it follows from gradient-flow descent plus `H` bounded below. The two lemmas below close that:
`flow_gradientVelocity` propagates the Stage-1 rate identity from `t = 0` to EVERY `t` (via the flow
group law), so `gradientFlow_antitone` gives monotone descent along the whole trajectory; then bounded
below ⇒ convergent (`tendsto_lyapunov_atInf`). The strengthened capstone trades the assumed `hc` for
`BddBelow` — which the real Kuramoto energy satisfies GLOBALLY (`H ≥ −Σ|K|`), removing the last
assumed-dynamics hypothesis from "converges to phase-locked modes". -/

/-- **Flow velocity at every time** (group-law propagation). If `ϕ : Flow ℝ β` has gradient-flow
velocity `−g z` at time `0` from every basepoint `z`, then along the trajectory from `x` the velocity
at ANY time `t` is `−g (ϕ t x)`. From the flow law `ϕ s x = ϕ ((s−t)+t) x = ϕ (s−t) (ϕ t x)`: shift
the base to `ϕ t x`, chain-rule the unit-speed reparametrisation `s ↦ s − t`. This upgrades the
Stage-1 rate identity from `t = 0` to every `t` — what makes `H` antitone along the whole trajectory. -/
theorem flow_gradientVelocity {β : Type*} [NormedAddCommGroup β] [NormedSpace ℝ β]
    (ϕ : Flow ℝ β) {g : β → β}
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(g z)) 0) (x : β) (t : ℝ) :
    HasDerivAt (fun s => ϕ s x) (-(g (ϕ t x))) t := by
  have hbase : HasDerivAt (fun u => ϕ u (ϕ t x)) (-(g (ϕ t x))) (t - t) := by
    rw [sub_self]; exact hflow (ϕ t x)
  have hstep : HasDerivAt (fun s => ϕ (s - t) (ϕ t x)) (-(g (ϕ t x))) t :=
    HasDerivAt.comp_sub_const t t hbase
  have key : (fun s => ϕ s x) = fun s => ϕ (s - t) (ϕ t x) := by
    funext s
    have hst : s - t + t = s := by ring
    rw [← ϕ.map_add, hst]
  rw [key]; exact hstep

/-- **Gradient-flow descent at all times ⇒ antitone.** Along the trajectory the Lyapunov function `H`
is non-increasing on all of ℝ: the Stage-1 rate `−‖g‖² ≤ 0` now holds at every `t`
(`flow_gradientVelocity`), so `antitone_of_deriv_nonpos` applies. -/
theorem gradientFlow_antitone {β : Type*} [NormedAddCommGroup β] [InnerProductSpace ℝ β] [CompleteSpace β]
    (ϕ : Flow ℝ β) {H : β → ℝ} {g : β → β}
    (hgrad : ∀ z, HasGradientAt H (g z) z)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(g z)) 0) (x : β) :
    Antitone (fun t => H (ϕ t x)) := by
  have hderiv : ∀ t, HasDerivAt (fun s => H (ϕ s x)) (-‖g (ϕ t x)‖ ^ 2) t := fun t =>
    gradientFlow_hasDerivAt (hgrad (ϕ t x)) (flow_gradientVelocity ϕ hflow x t)
  refine antitone_of_deriv_nonpos (fun t => (hderiv t).differentiableAt) (fun t => ?_)
  rw [(hderiv t).deriv]
  exact neg_nonpos_of_nonneg (sq_nonneg _)

/-- **Strengthened ascent-law capstone — convergence DERIVED, not assumed.** Same conclusion as
`lasalle_gradientFlow_omegaLimit_subset_critical`, but `H(ϕ t x) → c` is no longer a hypothesis: it is
DERIVED from gradient-flow descent (`gradientFlow_antitone`) + `H` bounded below along the trajectory
(`tendsto_lyapunov_atInf`). For the real coherence system `H` is GLOBALLY bounded below (Kuramoto
energy `≥ −Σ|K|`), so `hbdd` is automatic — this removes the last assumed-dynamics hypothesis from the
genuine "converges to phase-locked modes" law. -/
theorem lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow
    {β : Type*} [NormedAddCommGroup β] [InnerProductSpace ℝ β] [CompleteSpace β]
    (ϕ : Flow ℝ β) (H : β → ℝ) (g : β → β) (hH : Continuous H) (x : β)
    (hgrad : ∀ z, HasGradientAt H (g z) z)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(g z)) 0)
    (hbdd : BddBelow (Set.range fun t => H (ϕ t x))) :
    ∀ y ∈ omegaLimit atTop ϕ {x}, g y = 0 := by
  have hanti : Antitone (fun t => H (ϕ t x)) := gradientFlow_antitone ϕ hgrad hflow x
  have hc : Tendsto (fun t => H (ϕ t x)) atTop (𝓝 (⨅ t, H (ϕ t x))) :=
    tendsto_lyapunov_atInf ϕ H x hanti hbdd
  exact lasalle_gradientFlow_omegaLimit_subset_critical ϕ H g hH x hc hgrad hflow

/-- Node records — the LaSalle invariance-principle core (Stage 2 of the ascent-law arc), Rung 0. -/
def node_lyapunov_tendsto : NodeMeta :=
  { decl := ``tendsto_lyapunov_atInf, rung := 0, kind := .proven, root := .mathematics,
    title := "Lyapunov convergence: V antitone-along-flow + bounded-below ⇒ V(ϕ t x) → inf (monotone convergence)",
    paper := "mathlib tendsto_atTop_ciInf; Theorem-L arc Stage 2 (feeds the LaSalle core)" }

def node_lasalle_core : NodeMeta :=
  { decl := ``lasalle_const_on_omegaLimit, rung := 0, kind := .proven, root := .mathematics,
    title := "LaSalle core: V continuous, V(ϕ t x)→c ⇒ V≡c on the ω-limit (descent stops on the invariant limit set)",
    paper := "mathlib Dynamics/OmegaLimit (isInvariant_omegaLimit); LaSalle absent from mathlib (upstreamable); Theorem-L arc Stage 2" }

def node_lasalle_critical : NodeMeta :=
  { decl := ``lasalle_gradientFlow_omegaLimit_subset_critical, rung := 0, kind := .proven, root := .mathematics,
    title := "Ascent law (capstone): gradient flow ⇒ ω-limit ⊆ {∇H=0} = phase-locked modes (the genuine 'converges to PLMs'; replaces circular canon Thm 7.1)",
    paper := "Ascent.lean (Stage 1) + LaSalle.lean (Stage 2); LT-01 Thm 7.1 (demoted, circular); Theorem-L arc Stage 3" }

/-- Node records — Stage 4 hardening (rate at all times → antitone → convergence DERIVED), Rung 0. -/
def node_flow_gradientVelocity : NodeMeta :=
  { decl := ``flow_gradientVelocity, rung := 0, kind := .proven, root := .mathematics,
    title := "Flow velocity at every time: gradient-flow Flow ⇒ d/ds ϕ s x = −g(ϕ t x) at any t (group-law propagation of the Stage-1 rate)",
    paper := "LaSalle.lean Stage 4; mathlib Dynamics/Flow (map_add) + HasDerivAt.scomp" }

def node_gradientFlow_antitone : NodeMeta :=
  { decl := ``gradientFlow_antitone, rung := 0, kind := .proven, root := .mathematics,
    title := "Gradient-flow descent at all times ⇒ Antitone (fun t => H(ϕ t x)) (the monotone Lyapunov descent feeding convergence)",
    paper := "LaSalle.lean Stage 4; mathlib antitone_of_deriv_nonpos; Ascent.lean (Stage-1 rate)" }

def node_lasalle_critical_bddBelow : NodeMeta :=
  { decl := ``lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow, rung := 0, kind := .proven, root := .mathematics,
    title := "Ascent law (hardened): gradient flow + H bounded-below ⇒ ω-limit ⊆ {∇H=0} (convergence DERIVED not assumed; hbdd is automatic for Kuramoto H ≥ −Σ|K|)",
    paper := "LaSalle.lean Stage 4; strengthens lasalle_gradientFlow_omegaLimit_subset_critical (removes assumed hc)" }

end Foundation.Rung0
