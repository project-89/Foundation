import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineStuartLandau

/-!
# Rung 0 (substrate) — THE LATCH WINDOW: when a Stuart–Landau unit can hold a memory, and how deep it must be

THE PHYSICS. A hidden unit of the nursery organism obeys the spine's Stuart–Landau amplitude law with the Landau
potential `landau μ g s ρ = −(μ/2)ρ − (g/4)ρ² + (s/6)ρ³` in `ρ = a²` (`SpineStuartLandau.landau`) and radial gain
`landauGain μ g s ρ = μ + gρ − sρ²` (the radial drift is `landauGain · a`). For `μ < 0 < g, s` and
`disc = g² + 4μs > 0` the unit is bistable: quiet (`ρ = 0`) and engaged (`ρ₊`), separated by a barrier at `ρ₋`.

Scaling the potential by `k > 0` (`μ, g, s ↦ kμ, kg, ks`) moves neither state and multiplies every energy and force by
`k`: `k` is the LATCH DEPTH. Its value is not free (v15/DESIGN.md 11.13; v15/derive_latch_depth.py):
* COEXISTENCE: an engaged unit stays bistable while another module's inhibition lowers its excitability by
  `δ = 2λA` iff `k · disc > 8 s λ A`;
* ERASURE: a quench `q` removes the engaged state iff `k · disc ≤ 4 s q`;
* WRITING: the restoring force of the k-scaled unit is `k` times the unit one's, so with `F` the k = 1 force maximum below
  the barrier, a drive above `k F` cannot keep the unit quiet, and a drive at most `k F` leaves a quiet fixed point;
* HOLDING: under the Arrhenius law `τ = τ₀ exp(k ΔV₁ / T)` (a receipt: escape over the barrier at temperature `T`),
  a horizon `H` needs `k ≥ (T / ΔV₁) log (H / τ₀)`.
A window of depths exists iff the largest lower bound sits below the smallest upper bound. It needs the matched drive
to exceed the unmatched one: KEY SELECTIVITY is a precondition of any latch memory. For the W1 body (μ = −0.2, g = s = 1,
λ = 1, A = 1.447, quench 10, T = 0.05) the coexistence depth is 57.9 and the measured drives leave the window EMPTY.

WHAT IS PROVEN (kernel-checked; Mathlib + SpineStuartLandau; no axiom, no sorry):
* `landauGain_factor`: `landauGain μ g s ρ = −s (ρ − ρ₋)(ρ − ρ₊)` (s ≠ 0, disc ≥ 0).
* `roots_pos_ordered`: `0 < ρ₋ < ρ₊` in the bistable regime.
* `landau_scale`, `landauGain_scale`, `rootMinus_scale`, `rootPlus_scale`, `barrier_scale`: depth homogeneity.
* `bistable_under_shift_iff`, `coexist_iff`, `erased_iff`: the coexistence and erasure depths (discriminant algebra);
  `bistable_zeros_iff`: the same condition stated on the spine gain itself (a barrier and an engaged zero exist).
* `force_scale`, `quiet_fixed_point_exists`, `switch_forced`: the write threshold scales with `k`.
* `window_iff`, `window_needs_selectivity`: the window and its selectivity precondition.
* `arrhenius_hold_iff`: the hold depth (lifetime law as a receipt).
-/

namespace Foundation.Rung0.LatchWindow

open Foundation.Meta Foundation.Rung0.SpineStuartLandau

/-! ## The bistable unit -/

/-- `s ×` the discriminant of `landauGain μ g s ρ = 0`, a quadratic in `ρ`. -/
def disc (μ g s : ℝ) : ℝ := g ^ 2 + 4 * μ * s

/-- The barrier root `ρ₋ = (g − √disc)/(2s)`. -/
noncomputable def rootMinus (μ g s : ℝ) : ℝ := (g - Real.sqrt (disc μ g s)) / (2 * s)

/-- The engaged root `ρ₊ = (g + √disc)/(2s)`. -/
noncomputable def rootPlus (μ g s : ℝ) : ℝ := (g + Real.sqrt (disc μ g s)) / (2 * s)

theorem root_sum {μ g s : ℝ} (hs : s ≠ 0) : rootMinus μ g s + rootPlus μ g s = g / s := by
  unfold rootMinus rootPlus
  field_simp
  ring

theorem root_prod {μ g s : ℝ} (hs : s ≠ 0) (hd : 0 ≤ disc μ g s) :
    rootMinus μ g s * rootPlus μ g s = -μ / s := by
  have hr : Real.sqrt (disc μ g s) ^ 2 = g ^ 2 + 4 * μ * s := Real.sq_sqrt hd
  have hprod : (g - Real.sqrt (disc μ g s)) * (g + Real.sqrt (disc μ g s)) = -4 * μ * s := by
    linear_combination (-1 : ℝ) * hr
  unfold rootMinus rootPlus
  rw [div_mul_div_comm, hprod]
  field_simp
  ring

/-- The gain factors through its two roots. -/
theorem landauGain_factor {μ g s : ℝ} (hs : s ≠ 0) (hd : 0 ≤ disc μ g s) (ρ : ℝ) :
    landauGain μ g s ρ = -s * (ρ - rootMinus μ g s) * (ρ - rootPlus μ g s) := by
  have e : -s * (ρ - rootMinus μ g s) * (ρ - rootPlus μ g s)
      = -s * ρ ^ 2 + s * (rootMinus μ g s + rootPlus μ g s) * ρ - s * (rootMinus μ g s * rootPlus μ g s) := by
    ring
  rw [e, root_sum hs, root_prod hs hd]
  unfold landauGain
  field_simp
  ring

/-- In the bistable regime the barrier and the engaged state are both positive, barrier first. -/
theorem roots_pos_ordered {μ g s : ℝ} (hμ : μ < 0) (hg : 0 < g) (hs : 0 < s) (hd : 0 < disc μ g s) :
    0 < rootMinus μ g s ∧ rootMinus μ g s < rootPlus μ g s := by
  have hsq : 0 < Real.sqrt (disc μ g s) := Real.sqrt_pos.mpr hd
  have hlt : Real.sqrt (disc μ g s) < g := (Real.sqrt_lt' hg).mpr (by unfold disc; nlinarith)
  constructor
  · unfold rootMinus
    apply div_pos <;> linarith
  · unfold rootMinus rootPlus
    apply div_lt_div_of_pos_right _ (by linarith)
    linarith

/-! ## Depth homogeneity -/

theorem landau_scale (k μ g s ρ : ℝ) : landau (k * μ) (k * g) (k * s) ρ = k * landau μ g s ρ := by
  unfold landau
  ring

theorem landauGain_scale (k μ g s ρ : ℝ) : landauGain (k * μ) (k * g) (k * s) ρ = k * landauGain μ g s ρ := by
  unfold landauGain
  ring

theorem disc_scale (k μ g s : ℝ) : disc (k * μ) (k * g) (k * s) = k ^ 2 * disc μ g s := by
  unfold disc
  ring

theorem sqrt_disc_scale {k : ℝ} (hk : 0 < k) (μ g s : ℝ) :
    Real.sqrt (disc (k * μ) (k * g) (k * s)) = k * Real.sqrt (disc μ g s) := by
  rw [disc_scale, Real.sqrt_mul (sq_nonneg k), Real.sqrt_sq hk.le]

theorem rootMinus_scale {k : ℝ} (hk : 0 < k) {μ g s : ℝ} (hs : s ≠ 0) :
    rootMinus (k * μ) (k * g) (k * s) = rootMinus μ g s := by
  unfold rootMinus
  rw [sqrt_disc_scale hk]
  field_simp

theorem rootPlus_scale {k : ℝ} (hk : 0 < k) {μ g s : ℝ} (hs : s ≠ 0) :
    rootPlus (k * μ) (k * g) (k * s) = rootPlus μ g s := by
  unfold rootPlus
  rw [sqrt_disc_scale hk]
  field_simp

/-- The barrier height seen from the engaged state, `ΔV = V(ρ₋) − V(ρ₊)`. -/
noncomputable def barrier (μ g s : ℝ) : ℝ := landau μ g s (rootMinus μ g s) - landau μ g s (rootPlus μ g s)

/-- Scaling the potential by `k` scales the barrier by `k`: the latch depth is the barrier's multiplier. -/
theorem barrier_scale {k : ℝ} (hk : 0 < k) {μ g s : ℝ} (hs : s ≠ 0) :
    barrier (k * μ) (k * g) (k * s) = k * barrier μ g s := by
  unfold barrier
  rw [rootMinus_scale hk hs, rootPlus_scale hk hs, landau_scale, landau_scale]
  ring

/-! ## Coexistence and erasure: bistability under an excitability shift -/

/-- A k-scaled unit whose excitability is lowered by `δ` (another module's inhibition `2λA`, or a quench) keeps two
distinct positive roots iff `k · disc > 4 s δ`. -/
theorem bistable_under_shift_iff {k s : ℝ} (hk : 0 < k) (μ g δ : ℝ) :
    0 < disc (k * μ - δ) (k * g) (k * s) ↔ 4 * s * δ < k * disc μ g s := by
  have e : disc (k * μ - δ) (k * g) (k * s) = k * (k * disc μ g s - 4 * s * δ) := by
    unfold disc
    ring
  rw [e]
  constructor
  · intro h
    have := (pos_iff_pos_of_mul_pos h).mp hk
    linarith
  · intro h
    exact mul_pos hk (by linarith)

/-- COEXISTENCE DEPTH: an engaged k-scaled unit stays bistable under another engaged module's inhibition `2λA` iff
`k · disc > 8 s λ A`. -/
theorem coexist_iff {k s : ℝ} (hk : 0 < k) (μ g lam A : ℝ) :
    0 < disc (k * μ - 2 * lam * A) (k * g) (k * s) ↔ 8 * s * lam * A < k * disc μ g s := by
  rw [bistable_under_shift_iff hk]
  constructor <;> intro h <;> linarith

/-- ERASURE DEPTH: a quench `q` leaves the k-scaled unit no engaged state (no two distinct real roots) iff
`k · disc ≤ 4 s q`. -/
theorem erased_iff {k s : ℝ} (hk : 0 < k) (μ g q : ℝ) :
    disc (k * μ - q) (k * g) (k * s) ≤ 0 ↔ k * disc μ g s ≤ 4 * s * q := by
  rw [← not_lt, bistable_under_shift_iff hk, not_lt]

/-- ROOTED BISTABILITY UNDER A SHIFT: the k-scaled spine gain with its excitability lowered by `δ ≥ 0` (another
module's inhibition `2λA`, or a quench) has two distinct positive zeros, a barrier and an engaged state, iff
`k · disc > 4 s δ`. -/
theorem bistable_zeros_iff {k μ g s δ : ℝ} (hk : 0 < k) (hμ : μ < 0) (hg : 0 < g) (hs : 0 < s) (hδ : 0 ≤ δ) :
    (∃ ρ₁ ρ₂, 0 < ρ₁ ∧ ρ₁ < ρ₂ ∧ landauGain (k * μ - δ) (k * g) (k * s) ρ₁ = 0 ∧
        landauGain (k * μ - δ) (k * g) (k * s) ρ₂ = 0) ↔ 4 * s * δ < k * disc μ g s := by
  rw [← bistable_under_shift_iff hk]
  have hs' : 0 < k * s := mul_pos hk hs
  constructor
  · rintro ⟨ρ₁, ρ₂, _, h12, z1, z2⟩
    unfold landauGain at z1 z2
    have hsum : k * g = k * s * (ρ₁ + ρ₂) := by
      have h' : (ρ₁ - ρ₂) * (k * g - k * s * (ρ₁ + ρ₂)) = 0 := by linear_combination z1 - z2
      rcases mul_eq_zero.mp h' with h | h
      · exact absurd (by linarith : ρ₁ = ρ₂) (ne_of_lt h12)
      · linarith
    have hmu : k * μ - δ = -(k * g) * ρ₁ + k * s * ρ₁ ^ 2 := by linarith
    have hdisc : disc (k * μ - δ) (k * g) (k * s) = (k * s) ^ 2 * (ρ₂ - ρ₁) ^ 2 := by
      unfold disc
      rw [hmu, hsum]
      ring
    rw [hdisc]
    exact mul_pos (pow_pos hs' 2) (pow_pos (sub_pos.mpr h12) 2)
  · intro hd
    have hμ' : k * μ - δ < 0 := by nlinarith
    obtain ⟨h1, h12⟩ := roots_pos_ordered hμ' (mul_pos hk hg) hs' hd
    refine ⟨rootMinus _ _ _, rootPlus _ _ _, h1, h12, ?_, ?_⟩
    · rw [landauGain_factor hs'.ne' hd.le]
      ring
    · rw [landauGain_factor hs'.ne' hd.le]
      ring

/-! ## Writing: the switch-on threshold scales with the depth -/

/-- The restoring force toward quiet at amplitude `a` (positive below the barrier): `−landauGain(a²) · a`. -/
noncomputable def force (μ g s a : ℝ) : ℝ := -(landauGain μ g s (a ^ 2)) * a

theorem force_scale (k μ g s a : ℝ) : force (k * μ) (k * g) (k * s) a = k * force μ g s a := by
  unfold force
  rw [landauGain_scale]
  ring

theorem force_zero (μ g s : ℝ) : force μ g s 0 = 0 := by
  unfold force
  ring

theorem force_continuous (μ g s : ℝ) : Continuous (force μ g s) := by
  unfold force landauGain
  fun_prop

/-- A drive no larger than the k-scaled force at some amplitude `a⋆` leaves a quiet fixed point at or below `a⋆`:
the drive is balanced before the unit reaches `a⋆` (intermediate value theorem). -/
theorem quiet_fixed_point_exists {k μ g s aStar h : ℝ} (ha : 0 ≤ aStar) (h0 : 0 ≤ h)
    (hh : h ≤ k * force μ g s aStar) :
    ∃ a ∈ Set.Icc 0 aStar, force (k * μ) (k * g) (k * s) a = h := by
  have hc : ContinuousOn (force (k * μ) (k * g) (k * s)) (Set.Icc 0 aStar) :=
    (force_continuous _ _ _).continuousOn
  have hivt := intermediate_value_Icc ha hc
  have hmem : h ∈ Set.Icc (force (k * μ) (k * g) (k * s) 0) (force (k * μ) (k * g) (k * s) aStar) := by
    rw [force_zero, force_scale]
    exact ⟨h0, hh⟩
  exact hivt hmem

/-- A drive above the k-scaled force at every amplitude up to the barrier has no balance point there: the unit is
forced past the barrier (written). -/
theorem switch_forced {k μ g s aB h : ℝ} (hh : ∀ a ∈ Set.Icc 0 aB, k * force μ g s a < h) :
    ∀ a ∈ Set.Icc 0 aB, force (k * μ) (k * g) (k * s) a ≠ h := by
  intro a ha heq
  have := hh a ha
  rw [force_scale] at heq
  linarith

/-! ## The window -/

/-- A depth strictly between the largest lower bound and the smallest upper bound exists iff the bounds are ordered. -/
theorem window_iff (lo₁ lo₂ hi₁ hi₂ : ℝ) :
    (∃ k, max lo₁ lo₂ < k ∧ k < min hi₁ hi₂) ↔ max lo₁ lo₂ < min hi₁ hi₂ := by
  constructor
  · rintro ⟨k, h1, h2⟩
    linarith
  · intro h
    exact ⟨(max lo₁ lo₂ + min hi₁ hi₂) / 2, by linarith, by linarith⟩

/-- KEY SELECTIVITY IS A PRECONDITION: if a depth `k` writes every matched drive (`≥ m`, above `k F`) and refuses every
unmatched drive (`≤ u`, at most `k F`), then the matched drive exceeds the unmatched one. -/
theorem window_needs_selectivity {k F m u : ℝ} (hwrite : k * F < m) (hrefuse : u ≤ k * F) : u < m := by
  linarith

/-! ## Holding: the Arrhenius depth (the lifetime law is a receipt) -/

/-- The Arrhenius lifetime of a latch of depth `k` (unit barrier `ΔV₁`, temperature `T`, attempt time `τ₀`). -/
noncomputable def arrheniusLifetime (τ₀ ΔV₁ T k : ℝ) : ℝ := τ₀ * Real.exp (k * ΔV₁ / T)

/-- HOLD DEPTH: the lifetime reaches the horizon `H` iff `k ≥ (T / ΔV₁) log (H / τ₀)`. -/
theorem arrhenius_hold_iff {τ₀ ΔV₁ T H : ℝ} (hτ : 0 < τ₀) (hV : 0 < ΔV₁) (hT : 0 < T) (hH : 0 < H) (k : ℝ) :
    H ≤ arrheniusLifetime τ₀ ΔV₁ T k ↔ T / ΔV₁ * Real.log (H / τ₀) ≤ k := by
  unfold arrheniusLifetime
  rw [← div_le_iff₀' hτ, ← Real.log_le_iff_le_exp (div_pos hH hτ), div_mul_eq_mul_div, div_le_iff₀ hV,
    le_div_iff₀ hT]
  constructor <;> intro h <;> linarith

/-! ## Registered nodes -/

def node_landauGain_factor : NodeMeta :=
  { decl := ``landauGain_factor, rung := 0, kind := .proven, root := .rooted,
    title := "The Stuart-Landau gain mu + g rho - s rho^2 factors as -s (rho - rho_minus)(rho - rho_plus)",
    paper := "LatchWindow.lean; SpineStuartLandau.landauGain; v15/DESIGN.md 11.13" }

def node_roots_pos_ordered : NodeMeta :=
  { decl := ``roots_pos_ordered, rung := 0, kind := .proven, root := .mathematics,
    title := "Bistable Stuart-Landau unit (mu < 0 < g, s; disc > 0): barrier and engaged roots satisfy 0 < rho_minus < rho_plus",
    paper := "LatchWindow.lean; v15/DESIGN.md 11.13" }

def node_barrier_scale : NodeMeta :=
  { decl := ``barrier_scale, rung := 0, kind := .proven, root := .rooted,
    title := "LATCH DEPTH: scaling the Landau potential by k keeps both states and multiplies the barrier by k",
    paper := "LatchWindow.lean; v15/DESIGN.md 11.13" }

def node_coexist_iff : NodeMeta :=
  { decl := ``coexist_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "COEXISTENCE DEPTH: an engaged k-scaled unit stays bistable under inhibition 2 lam A iff k disc > 8 s lam A (57.9 for the W1 body)",
    paper := "LatchWindow.lean; SpineInhibition; v15/DESIGN.md 11.13" }

def node_bistable_zeros_iff : NodeMeta :=
  { decl := ``bistable_zeros_iff, rung := 0, kind := .proven, root := .rooted,
    title := "ROOTED BISTABILITY: the k-scaled spine gain lowered by delta >= 0 has a barrier and an engaged zero iff k disc > 4 s delta",
    paper := "LatchWindow.lean; SpineStuartLandau.landauGain; v15/DESIGN.md 11.13" }

def node_erased_iff : NodeMeta :=
  { decl := ``erased_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "ERASURE DEPTH: a quench q removes the engaged state of a k-scaled unit iff k disc <= 4 s q (200 for quench 10)",
    paper := "LatchWindow.lean; v15/DESIGN.md 11.13" }

def node_quiet_fixed_point_exists : NodeMeta :=
  { decl := ``quiet_fixed_point_exists, rung := 0, kind := .proven, root := .rooted,
    title := "A drive at most the k-scaled restoring force at a* leaves a quiet fixed point at or below a* (no write)",
    paper := "LatchWindow.lean; v15/DESIGN.md 11.13" }

def node_switch_forced : NodeMeta :=
  { decl := ``switch_forced, rung := 0, kind := .proven, root := .rooted,
    title := "A drive above the k-scaled restoring force up to the barrier has no quiet balance point there (written)",
    paper := "LatchWindow.lean; v15/DESIGN.md 11.13" }

def node_window_iff : NodeMeta :=
  { decl := ``window_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A latch depth strictly inside the bounds exists iff the largest lower bound is below the smallest upper bound",
    paper := "LatchWindow.lean; v15/derive_latch_depth.py" }

def node_window_needs_selectivity : NodeMeta :=
  { decl := ``window_needs_selectivity, rung := 0, kind := .proven, root := .mathematics,
    title := "KEY SELECTIVITY IS A PRECONDITION: a depth that writes matched drives and refuses unmatched ones needs matched > unmatched",
    paper := "LatchWindow.lean; v15/DESIGN.md 11.13 (measured selectivity 0.96 even for ideal keys)" }

def node_arrhenius_hold_iff : NodeMeta :=
  { decl := ``arrhenius_hold_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "HOLD DEPTH: an Arrhenius latch reaches horizon H iff k >= (T / dV1) log(H / tau0)",
    paper := "LatchWindow.lean; v15/derive_latch_depth.py (measured slope 0.53, dwell >= 1000 tu at k >= 65)",
    imports := ["Arrhenius/Kramers escape law for the latch lifetime (receipt)"] }

end Foundation.Rung0.LatchWindow
