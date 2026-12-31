/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Dispersion`
- Milestone: `CB-003` (Coupled inertial phase-plus-K cubic dispersion)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/Dispersion.lean`, sha256 `3bf2caff4671390eac9deaaf42000c8989bef13cee39a1c94ef48e3deb5418da`)
- Declarations: `9` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003. Conditional spectral calculation for one phase with inertia and one
living coupling per Laplacian mode. The cubic is an assumption of the reduction.
Neither the reduction itself nor overlap with an applied source follows here.
-/
import Mathlib.Analysis.Complex.Basic
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Dispersion
noncomputable section
open Filter Topology

/-- `l` denotes the Laplacian eigenvalue. -/
def poly (g b d l : ℝ) (z : ℂ) := (z + g) * (z^2 + ↑(l*b)) - ↑(l*d)

/-- The real equation at z = −r. -/
def rateEq (g b d l r : ℝ) : Prop := (g-r) * (r^2 + l*b) = l*d

/-- A signed quantity. Only a positive value gives an oscillatory pair. -/
def omegaSq (g b l r : ℝ) := l*b - r*(g-r) - ((g-r)/2)^2

variable {g b d l r : ℝ}

theorem relaxation (hg : 0 < g) (hd : 0 < d) (hgap : d < g*b) (hl : 0 < l) :
    ∃ r ∈ Set.Ioo 0 g, rateEq g b d l r := by
  let f := fun x : ℝ => (g-x) * (x^2 + l*b)
  have hc : Continuous f := by unfold f; fun_prop
  have lo : f g < l*d := by simpa [f] using mul_pos hl hd
  have hi : l*d < f 0 := by
    simp [f]
    linarith [mul_lt_mul_of_pos_left hgap hl]
  exact intermediate_value_Ioo' hg.le hc.continuousOn ⟨lo, hi⟩

theorem factor (hr : rateEq g b d l r) (z : ℂ) :
    poly g b d l z =
      (z + r) * ((z + ↑((g-r)/2))^2 + ↑(omegaSq g b l r)) := by
  unfold poly omegaSq
  rw [← hr]
  push_cast
  ring

theorem real_root (hr : rateEq g b d l r) : poly g b d l (-↑r) = 0 := by
  simp [factor hr]

theorem nonreal_iff (hr : rateEq g b d l r) {z : ℂ} (hi : z.im ≠ 0) :
    poly g b d l z = 0 ↔ z.re = -(g-r)/2 ∧ z.im^2 = omegaSq g b l r := by
  have hn : z + ↑r ≠ 0 := fun h => hi (by simpa using congrArg Complex.im h)
  rw [factor hr, mul_eq_zero, or_iff_right hn, Complex.ext_iff, pow_two]
  simp only [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im,
    Complex.ofReal_re, Complex.ofReal_im, Complex.zero_re, Complex.zero_im, add_zero]
  constructor
  · rintro ⟨hre, him⟩
    have hx : z.re + (g-r)/2 = 0 := by
      apply (mul_eq_zero.mp (show (z.re + (g-r)/2)*z.im = 0 by linarith)).resolve_right hi
    rw [hx] at hre
    exact ⟨by linarith, by nlinarith⟩
  · rintro ⟨hre, him⟩
    rw [hre, ← him]
    constructor <;> ring

/-- At most one conjugate pair for a *fixed* eigenvalue. -/
theorem one_pair (hg : 0 < g) (hd : 0 < d) (hgap : d < g*b) (hl : 0 < l)
    {z w : ℂ} (hz : poly g b d l z = 0) (hw : poly g b d l w = 0)
    (hzi : z.im ≠ 0) (hwi : w.im ≠ 0) :
    z.re < 0 ∧ z.re = w.re ∧ |z.im| = |w.im| := by
  obtain ⟨r, ⟨_, hrg⟩, hr⟩ := relaxation hg hd hgap hl
  obtain ⟨az, bz⟩ := (nonreal_iff hr hzi).mp hz
  obtain ⟨aw, bw⟩ := (nonreal_iff hr hwi).mp hw
  exact ⟨by linarith, az.trans aw.symm,
    (sq_eq_sq_iff_abs_eq_abs _ _).mp (bz.trans bw.symm)⟩

theorem oscillation_iff (hr : rateEq g b d l r) :
    (∃ z : ℂ, poly g b d l z = 0 ∧ z.im ≠ 0) ↔ 0 < omegaSq g b l r := by
  constructor
  · rintro ⟨z, hz, hi⟩
    rw [← ((nonreal_iff hr hi).mp hz).2]
    exact sq_pos_of_ne_zero hi
  · intro h
    let z : ℂ := ⟨-(g-r)/2, Real.sqrt (omegaSq g b l r)⟩
    have hi : z.im ≠ 0 := (Real.sqrt_pos.2 h).ne'
    exact ⟨z, (nonreal_iff hr hi).mpr ⟨rfl, Real.sq_sqrt h.le⟩, hi⟩

/-- The rate stays close to g uniformly over the possible choices of real root. -/
theorem rate_bound (hb : 0 < b) (hgap : d < g*b) (hl : 0 < l)
    (hrg : r < g) (hr : rateEq g b d l r) :
    g - l*d / (g - d/b)^2 ≤ r := by
  have ha : 0 < g - d/b := sub_pos.mpr ((div_lt_iff₀ hb).mpr hgap)
  have hmin : g - d/b ≤ r := by
    rw [sub_le_comm, le_div_iff₀ hb]
    apply le_of_mul_le_mul_left _ hl
    rw [← hr, ← mul_assoc, mul_comm l (g-r), mul_assoc]
    exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_left (sq_nonneg r))
      (sub_nonneg.mpr hrg.le)
  rw [sub_le_comm, le_div_iff₀ (by positivity : 0 < (g - d/b)^2), ← hr]
  apply mul_le_mul_of_nonneg_left _ (sub_nonneg.mpr hrg.le)
  exact (pow_le_pow_left₀ ha.le hmin 2).trans (le_add_of_nonneg_right (mul_pos hl hb).le)

/-- For any choice of relaxation rate, the oscillatory decay rate (g−r)/2
is asymptotic to l*d/(2*g²). The frequency squared per eigenvalue approaches
b−d/g. These are spectral limits, with no conversion to spatial units. -/
theorem acoustic_limit (hg : 0 < g) (hb : 0 < b) (hgap : d < g*b)
    {R : ℝ → ℝ} (hR : ∀ l > 0, R l < g ∧ rateEq g b d l (R l)) :
    Tendsto R (𝓝[>] 0) (𝓝 g) ∧
    Tendsto (fun l => (g - R l)/l) (𝓝[>] 0) (𝓝 (d/g^2)) ∧
    Tendsto (fun l => omegaSq g b l (R l)/l) (𝓝[>] 0) (𝓝 (b - d/g)) := by
  have ht : Tendsto (fun l : ℝ => l) (𝓝[>] 0) (𝓝 0) :=
    tendsto_nhdsWithin_of_tendsto_nhds tendsto_id
  have hp : ∀ᶠ l : ℝ in 𝓝[>] 0, 0 < l := self_mem_nhdsWithin
  have hrate : Tendsto R (𝓝[>] 0) (𝓝 g) := by
    have hlow := tendsto_const_nhds (x := g) |>.sub ((ht.mul_const d).div_const ((g-d/b)^2))
    simp only [zero_mul, zero_div, sub_zero] at hlow
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le' hlow tendsto_const_nhds
      (hp.mono fun l hl => rate_bound hb hgap hl (hR l hl).1 (hR l hl).2)
      (hp.mono fun l hl => (hR l hl).1.le)
  have hdecay : Tendsto (fun l => (g - R l)/l) (𝓝[>] 0) (𝓝 (d/g^2)) := by
    have hden := (hrate.pow 2).add (ht.mul_const b)
    simp only [zero_mul, add_zero] at hden
    refine ((tendsto_const_nhds (x := d)).div hden (by positivity)).congr' ?_
    filter_upwards [hp] with l hl
    dsimp
    rw [div_eq_div_iff (by positivity) hl.ne', mul_comm d l]
    exact (hR l hl).2.symm
  refine ⟨hrate, hdecay, ?_⟩
  have hc := ((tendsto_const_nhds (x := g)).add (hrate.const_mul 3)).div_const 4
  have hw := (tendsto_const_nhds (x := b)).sub (hc.mul hdecay)
  have he : b - (g+3*g)/4 * (d/g^2) = b - d/g := by field_simp; ring
  rw [he] at hw
  refine hw.congr' ?_
  filter_upwards [hp] with l hl
  dsimp [omegaSq]
  field_simp
  ring

/-- Every sufficiently small positive eigenvalue admits a nonreal root. -/
theorem small_modes (hg : 0 < g) (hb : 0 < b) (hd : 0 < d) (hgap : d < g*b) :
    ∀ᶠ l : ℝ in 𝓝[>] 0, ∃ z : ℂ, poly g b d l z = 0 ∧ z.im ≠ 0 := by
  have hex : ∀ l : ℝ, ∃ r : ℝ, 0 < l → r < g ∧ rateEq g b d l r := by
    intro l
    by_cases hl : 0 < l
    · obtain ⟨r, ⟨_, hrg⟩, hr⟩ := relaxation hg hd hgap hl
      exact ⟨r, fun _ => ⟨hrg, hr⟩⟩
    · exact ⟨0, fun h => (hl h).elim⟩
  choose R hR using hex
  have hw := (acoustic_limit hg hb hgap hR).2.2
  have hpos : 0 < b - d/g := sub_pos.mpr ((div_lt_iff₀ hg).mpr (by rwa [mul_comm b g]))
  have hp : ∀ᶠ l : ℝ in 𝓝[>] 0, 0 < l := self_mem_nhdsWithin
  filter_upwards [hp, hw.eventually (eventually_gt_nhds hpos)] with l hl h
  apply (oscillation_iff (hR l hl).2).mpr
  simpa using (lt_div_iff₀ hl).mp h

#print axioms relaxation
#print axioms factor
#print axioms real_root
#print axioms nonreal_iff
#print axioms one_pair
#print axioms oscillation_iff
#print axioms rate_bound
#print axioms acoustic_limit
#print axioms small_modes
end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_one_pair : NodeMeta :=
  { decl := ``one_pair,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 1-layer coupled inertial phase + first-order living K cubic; SCOPE: excludes independent second propagating scalar branch", "PROVENANCE: lock-introduced (CB-003, sha256=3bf2caff4671390e)"],
    title := "CB-003 [lock-introduced] — Coupled inertial phase-plus-K cubic has at most one acoustic pair",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Dispersion.lean" }

def node_oscillation_iff : NodeMeta :=
  { decl := ``oscillation_iff,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: coupled phase-K cubic discriminant; SCOPE: characterizes damped vs oscillatory regime", "PROVENANCE: lock-introduced (CB-003, sha256=3bf2caff4671390e)"],
    title := "CB-003 [lock-introduced] — Exact oscillation threshold for coupled phase-K dispersion",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Dispersion.lean" }

def node_acoustic_limit : NodeMeta :=
  { decl := ``acoustic_limit,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: long-wavelength phase-K limit; SCOPE: recovers acoustic branch speed", "PROVENANCE: lock-introduced (CB-003, sha256=3bf2caff4671390e)"],
    title := "CB-003 [lock-introduced] — Small-k acoustic speed limit of coupled phase-K branch",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Dispersion.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Dispersion
