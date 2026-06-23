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

/-- Node records — the LaSalle invariance-principle core (Stage 2 of the ascent-law arc), Rung 0. -/
def node_lyapunov_tendsto : NodeMeta :=
  { decl := ``tendsto_lyapunov_atInf, rung := 0, kind := .proven,
    title := "Lyapunov convergence: V antitone-along-flow + bounded-below ⇒ V(ϕ t x) → inf (monotone convergence)",
    paper := "mathlib tendsto_atTop_ciInf; Theorem-L arc Stage 2 (feeds the LaSalle core)" }

def node_lasalle_core : NodeMeta :=
  { decl := ``lasalle_const_on_omegaLimit, rung := 0, kind := .proven,
    title := "LaSalle core: V continuous, V(ϕ t x)→c ⇒ V≡c on the ω-limit (descent stops on the invariant limit set)",
    paper := "mathlib Dynamics/OmegaLimit (isInvariant_omegaLimit); LaSalle absent from mathlib (upstreamable); Theorem-L arc Stage 2" }

end Foundation.Rung0
