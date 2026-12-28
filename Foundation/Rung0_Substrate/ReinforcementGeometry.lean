import Foundation.Rung0_Substrate.AutonomousReinforcement
import Foundation.Rung0_Substrate.MotherSpine

/-!
# Which quantity is constrained in a living bond?

An old bond of strength k first contributes its ordinary surviving amount m.
For a unit direction x, fit an incident vector a • y by a change (b - m) • x
in that direction. Both models minimize the same squared residual at every
step. The only difference is the feasible interval for the next strength b.

* Protecting the survivor (m ≤ b ≤ 1) permits only nonnegative additions.
* Protecting only total strength (0 ≤ b ≤ 1) permits cancellation.

The angular term is exactly the two-site U(1) mother energy difference.
The metric fit and the feasible interval are constitutive assumptions.
In particular, nonnegative physical couplings alone do not imply that
opposition withholds reinforcement. The distinction is dynamical even
with the same evolving phase field, response, cap and initial state.
-/

namespace Foundation.Rung0.ReinforcementGeometry

open Foundation.Meta Foundation.Rung0.SpineOrganismBridge
open Foundation.Rung0.AutonomousReinforcement Foundation.Rung0.CrystallizedL2WitnessLattice
open Real Filter Topology
open scoped RealInnerProductSpace Matrix

noncomputable section

section Projection
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def residual (x y : E) (a m b : ℝ) : ℝ := ‖a • y - (b - m) • x‖ ^ 2

/-- The criterion contains neither a sign convention for alignment nor a
particular optimizer. The interval is for the next total strength. -/
def Fits (x y : E) (a m lo hi b : ℝ) : Prop :=
  b ∈ Set.Icc lo hi ∧ ∀ z ∈ Set.Icc lo hi, residual x y a m b ≤ residual x y a m z

/-- Orthogonal rebasing preserves the whole optimization problem. -/
theorem fit_covariant (Q : E ≃ₗᵢ[ℝ] E) (x y : E) (a m lo hi b : ℝ) :
    Fits (Q x) (Q y) a m lo hi b ↔ Fits x y a m lo hi b := by
  simp only [Fits, residual, ← map_smul, ← map_sub, Q.norm_map]

private lemma expand {x : E} (hx : ‖x‖ = 1) (y : E) (a m b : ℝ) :
    residual x y a m b =
      ‖a • y‖ ^ 2 - 2 * (b - m) * (a * ⟪x, y⟫) + (b - m) ^ 2 := by
  rw [residual, norm_sub_sq_real, real_inner_comm, real_inner_smul_left,
    real_inner_smul_right, norm_smul (b-m), hx, mul_one, Real.norm_eq_abs, sq_abs]
  ring

/-- Sharp projection inequality, including the case of a binding cap. -/
theorem projection_gap {x : E} (hx : ‖x‖ = 1) (y : E) (a m : ℝ) {lo hi b : ℝ}
    (hb : b ∈ Set.Icc lo hi) :
    let u := min hi (max lo (m + a * ⟪x, y⟫))
    (b - u)^2 ≤ residual x y a m b - residual x y a m u := by
  let c := m + a * ⟪x, y⟫
  let u := min hi (max lo c)
  have h : 0 ≤ (b - u) * (u - c) := by
    rcases le_total c lo with small | big
    · have eu : u = lo := by rw [show u = min hi (max lo c) from rfl,
        max_eq_left small, min_eq_right (hb.1.trans hb.2)]
      rw [eu]
      exact mul_nonneg (sub_nonneg.mpr hb.1) (sub_nonneg.mpr small)
    rcases le_total hi c with high | low
    · have eu : u = hi := min_eq_left (high.trans (le_max_right _ _))
      rw [eu]
      exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr hb.2) (sub_nonpos.mpr high)
    · have eu : u = c := by simp [u, max_eq_right big, min_eq_right low]
      simp [eu]
  change (b-u)^2 ≤ residual x y a m b - residual x y a m u
  rw [expand hx, expand hx]
  unfold c at h
  linarith

/-- The unique fit is the ordinary Euclidean projection onto the allowed segment. -/
theorem fit_iff {x : E} (hx : ‖x‖ = 1) (y : E) (a m : ℝ) {lo hi : ℝ}
    (hl : lo ≤ hi) (b : ℝ) :
    Fits x y a m lo hi b ↔ b = min hi (max lo (m + a * ⟪x, y⟫)) := by
  let u := min hi (max lo (m + a * ⟪x, y⟫))
  have hu : u ∈ Set.Icc lo hi := ⟨le_min hl (le_max_left _ _), min_le_left _ _⟩
  constructor
  · rintro ⟨hb, best⟩
    have h : (b-u)^2 ≤ 0 :=
      (projection_gap hx y a m hb).trans (sub_nonpos.mpr (best u hu))
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm h (sq_nonneg _)))
  · rintro rfl
    refine ⟨hu, fun z hz => ?_⟩
    exact sub_nonneg.mp ((sq_nonneg _).trans (projection_gap hx y a m hz))

end Projection

def phasor (θ : ℝ) : ℂ := Complex.exp (θ * Complex.I)

private lemma alignment (θ : ℝ) : ⟪(1:ℂ), phasor θ⟫ = cos θ := by
  rw [Complex.inner]
  simp [phasor, Complex.exp_ofReal_mul_I_re]

/-- A reciprocal pair with bond b, represented by the existing mother primitive. -/
def pairEnergy (θ b : ℝ) : ℝ :=
  let C := pairBond (b : ℂ)
  let w : Fin 2 → ℂ := ![1, phasor θ]
  motherEnergy (Spine.Kr (SpineGauge.complexCoupling C))
    (MotherSpine.u1Connection (SpineGauge.complexTwist C)) (fun i => !![w i])

private lemma pair_energy (θ b : ℝ) : pairEnergy θ b = -b * cos θ := by
  unfold pairEnergy
  dsimp only
  rw [MotherSpine.motherEnergy_u1_eq_cartesianEnergy, cartesianEnergy_pairBond]
  change -((starRingEnd ℂ) 1 * ((b:ℂ) * phasor θ)).re = _
  rw [map_one, one_mul, Complex.re_ofReal_mul, phasor, Complex.exp_ofReal_mul_I_re]
  ring

/-- Relative to doing nothing after leakage, the price of changing strength is
quadratic. The gain is precisely the scaled change in the same pair energy. -/
theorem residual_mother_identity (θ a m b : ℝ) :
    residual (1:ℂ) (phasor θ) a m b - residual (1:ℂ) (phasor θ) a m m =
      (b-m)^2 + 2*a*(pairEnergy θ b - pairEnergy θ m) := by
  rw [expand norm_one, expand norm_one, alignment, pair_energy, pair_energy]
  ring

/-- Cost of a change d relative to the survivor m. Choosing half the
squared change recovers half the relative residual above. -/
def price (θ a m : ℝ) (cost : ℝ → ℝ) (d : ℝ) : ℝ :=
  cost d + a * (pairEnergy θ (m+d) - pairEnergy θ m)

private lemma price_eq (θ a m : ℝ) (cost : ℝ → ℝ) (d : ℝ) :
    price θ a m cost d = cost d + (-a * cos θ) * d := by
  rw [price, pair_energy, pair_energy]
  ring

/-- Under strict opposition, for any smooth-at-rest cost minimized at rest,
doing nothing is optimal iff the change set admits no cancellation.
Every smaller withdrawal must be feasible whenever a larger one is.
No convexity of the cost or assumptions on allowed positive sizes are needed. -/
theorem withholding_iff {θ a : ℝ} (m : ℝ) (ha : 0 < a) (hc : cos θ < 0)
    {cost : ℝ → ℝ} (hmin : ∀ d, cost 0 ≤ cost d) (hslope : HasDerivAt cost 0 0)
    {S : Set ℝ} (h₀ : 0 ∈ S)
    (hdiv : ∀ d ∈ S, ∀ e ∈ Set.Icc d 0, e ∈ S) :
    (0 ∈ S ∧ ∀ d ∈ S, price θ a m cost 0 ≤ price θ a m cost d) ↔ S ⊆ Set.Ici 0 := by
  let f := price θ a m cost
  have hpos : 0 < -a * cos θ := mul_pos_of_neg_of_neg (neg_neg_of_pos ha) hc
  have hright (d : ℝ) (hd : 0 ≤ d) : f 0 ≤ f d := by
    unfold f
    rw [price_eq, price_eq, mul_zero, add_zero]
    exact (hmin d).trans (le_add_of_nonneg_right (mul_nonneg hpos.le hd))
  refine ⟨?_, fun h => ⟨h₀, fun d hd => hright d (h hd)⟩⟩
  intro best d hd
  change 0 ≤ d
  by_contra! neg
  -- Small withdrawals and the unconstrained right-hand bound would
  -- give an interior minimum with strictly positive derivative.
  have localmin : IsLocalMin f 0 := by
    filter_upwards [Ioi_mem_nhds neg] with e he
    rcases le_total 0 e with h | h
    · exact hright e h
    · exact best.2 e (hdiv d hd e ⟨le_of_lt he, h⟩)
  have deriv : HasDerivAt f (-a * cos θ) 0 := by
    have he : f = fun x => cost x + (-a * cos θ) * x := funext (price_eq θ a m cost)
    rw [he]
    simpa only [mul_one, zero_add] using! hslope.add ((hasDerivAt_id' (0:ℝ)).const_mul (-a * cos θ))
  exact hpos.ne' (localmin.hasDerivAt_eq_zero deriv)

/-- Without any differentiability, a symmetric change set and even cost
give mirror-image optimal responses. Rest cannot be optimal for only
one of two exactly opposite inputs. Ties need a separate selection rule. -/
theorem symmetric_hold (θ a m : ℝ) {cost : ℝ → ℝ} (he : ∀ d, cost (-d) = cost d)
    {S : Set ℝ} (hs : ∀ d ∈ S, -d ∈ S) :
    (∀ d ∈ S, price θ a m cost 0 ≤ price θ a m cost d) ↔
      (∀ d ∈ S, price (θ+π) a m cost 0 ≤ price (θ+π) a m cost d) := by
  constructor <;> intro h d hd <;> have hh := h (-d) (hs d hd) <;>
    simp only [price_eq, cos_add_pi, he d] at hh ⊢ <;> linarith

/-- The smooth-at-rest condition matters. A unit absolute change cost
can hold the bond still with *both* signs available, even in alignment. -/
theorem absolute_cost_stalls (θ m : ℝ) {a : ℝ} (ha : a ∈ Set.Icc (0:ℝ) 1) (d : ℝ) :
    price θ a m abs 0 ≤ price θ a m abs d := by
  have h : |(-a * cos θ) * d| ≤ |d| := by
    rw [abs_mul, abs_mul, abs_neg, abs_of_nonneg ha.1]
    exact mul_le_of_le_one_left (abs_nonneg _)
      ((mul_le_of_le_one_right ha.1 (abs_cos_le_one θ)).trans ha.2)
  rw [price_eq, price_eq, mul_zero, abs_zero]
  linarith [(abs_le.mp h).1]

/-- With a floor lo below the survivor, the loss beyond leakage is the
smaller of the permitted cancellation and the opposing projection. -/
theorem opposition_loss {a θ lo m hi b : ℝ} (ha : 0 < a) (hc : cos θ < 0)
    (hl : lo ≤ m) (hu : m ≤ hi)
    (hf : Fits (1:ℂ) (phasor θ) a m lo hi b) :
    m - b = min (m - lo) (-a * cos θ) ∧ (b = m ↔ lo = m) := by
  rw [fit_iff norm_one _ _ _ (hl.trans hu), alignment] at hf
  have neg := mul_neg_of_pos_of_neg ha hc
  rw [min_eq_right (max_le (hl.trans hu) (by linarith))] at hf
  subst b
  rcases le_total (m+a*cos θ) lo with h | h
  · rw [max_eq_left h, min_eq_left (by linarith)]
    exact ⟨rfl, Iff.rfl⟩
  · rw [max_eq_right h, min_eq_right (by linarith)]
    exact ⟨by ring, by constructor <;> intro <;> linarith⟩

/-! ## Discrete living bond with a unit step and unit cap -/

/-- What remains of the old strength under ordinary leakage alone. -/
def survivor (r k : ℝ) : ℝ := (1 - 2 / r) * k

/-- The same objective in both cases. The floor function sees only the
surviving strength. Neither signed nor rectified cosine is supplied. -/
def FitStep (floor : ℝ → ℝ) (p : Params) (s next : State) : Prop :=
  next.phase = s.phase + PacemakerCycle.adlerField p.Δ (p.β * s.bond) s.phase ∧
  Fits (1 : ℂ) (phasor s.phase) (R_gww s.bond) (survivor p.r s.bond)
    (floor (survivor p.r s.bond)) 1 next.bond

variable {p : Params} {s : State}

private lemma live_bounds (hr : 6 < p.r) (hs : s.bond ∈ Set.Ioc (0:ℝ) 1) :
    0 < survivor p.r s.bond ∧ survivor p.r s.bond < s.bond ∧
      0 < survivor p.r s.bond + R_gww s.bond * cos s.phase := by
  have hr0 : 0 < p.r := by linarith
  have hq : 2 / p.r < 1 / 3 := (div_lt_iff₀ hr0).mpr (by linarith)
  have hb : 2/3 * s.bond < survivor p.r s.bond :=
    mul_lt_mul_of_pos_right (by linarith : 2/3 < 1 - 2/p.r) hs.1
  have hlo := mul_le_mul_of_nonneg_left (neg_one_le_cos s.phase) (R_gww_bounds hs.1.le).1
  exact ⟨by linarith [hs.1], mul_lt_of_lt_one_left hs.1 (sub_lt_self _ (by positivity)),
    by linarith [R_gww_le_two_thirds hs.1.le]⟩

private lemma update_eq (f : ℝ → ℝ) (p : Params) (s : State) :
    (update f p s).bond =
      min 1 (survivor p.r s.bond + R_gww s.bond * f s.phase) := by
  simp only [update, clrStepGww, survivor]
  congr 1
  ring

/-- Both rules keep the *total* bond strictly positive. At every opposed
sample the signed update takes more than leakage, while the protected
update still weakens the bond by exactly the leakage. -/
theorem positive_totals (hr : 6 < p.r) (hs : s.bond ∈ Set.Ioc (0:ℝ) 1) :
    (update cos p s).bond ∈ Set.Ioc (0:ℝ) 1 ∧ (step p s).bond ∈ Set.Ioc (0:ℝ) 1 ∧
    (cos s.phase < 0 → (update cos p s).bond < (step p s).bond ∧
      (step p s).bond = survivor p.r s.bond ∧ (step p s).bond < s.bond) := by
  obtain ⟨hm, hk, hu⟩ := live_bounds hr hs
  have ha := (R_gww_bounds hs.1.le).2.2 hs.1
  unfold step
  rw [update_eq, update_eq]
  have hd : 0 ≤ drive s.phase := le_max_left _ _
  refine ⟨⟨lt_min zero_lt_one hu, min_le_left _ _⟩,
    ⟨lt_min zero_lt_one (by positivity), min_le_left _ _⟩, fun hc => ?_⟩
  rw [drive, max_eq_left hc.le, mul_zero, add_zero, min_eq_right (hk.le.trans hs.2)]
  exact ⟨lt_of_le_of_lt (min_le_right _ _) (by linarith [mul_neg_of_pos_of_neg ha hc]), rfl, hk⟩

/-- Protecting only total strength yields the signed law. Protecting
the leaked survivor yields precisely the earlier autonomous model. -/
theorem two_floors (hr : 6 < p.r) (hs : s.bond ∈ Set.Ioc (0:ℝ) 1) (next : State) :
    (FitStep (fun _ => 0) p s next ↔ next = update cos p s) ∧
    (FitStep id p s next ↔ next = step p s) := by
  obtain ⟨_, hk, hu⟩ := live_bounds hr hs
  have he (f : ℝ → ℝ) : next = update f p s ↔
      next.phase = s.phase + PacemakerCycle.adlerField p.Δ (p.β * s.bond) s.phase ∧
      next.bond = min 1 (survivor p.r s.bond + R_gww s.bond * f s.phase) := by
    rw [← update_eq]
    cases next
    simp only [update, State.mk.injEq]
  unfold FitStep step
  rw [he, he, fit_iff norm_one _ _ _ zero_le_one, id_eq,
    fit_iff norm_one _ _ _ (hk.le.trans hs.2), alignment, max_eq_right hu.le]
  have ha := (R_gww_bounds hs.1.le).1
  rw [drive, mul_max_of_nonneg _ _ ha, mul_zero, add_max, add_zero]
  exact ⟨Iff.rfl, Iff.rfl⟩

/-- Evolution specified entirely by the common phase field and the fit. -/
def Follows (floor : ℝ → ℝ) (p : Params) (s : State) (x : ℕ → State) : Prop :=
  x 0 = s ∧ ∀ t, FitStep floor p (x t) (x (t+1))

private lemma solve {floor : ℝ → ℝ} (hs : s.bond ∈ Set.Ioc (0:ℝ) 1)
    (move : State → State) (z : ℕ → State) (hz : z 0 = s) (hzs : ∀ n, z (n+1) = move (z n))
    (live : ∀ w : State, w.bond ∈ Set.Ioc (0:ℝ) 1 → (move w).bond ∈ Set.Ioc (0:ℝ) 1)
    (law : ∀ w : State, w.bond ∈ Set.Ioc (0:ℝ) 1 → ∀ u, FitStep floor p w u ↔ u = move w) :
    (∀ n, (z n).bond ∈ Set.Ioc (0:ℝ) 1) ∧ ∀ x, Follows floor p s x ↔ x = z := by
  have bounds (n : ℕ) : (z n).bond ∈ Set.Ioc (0:ℝ) 1 := by
    induction n with
    | zero => rwa [hz]
    | succ n ih => rw [hzs]; exact live _ ih
  refine ⟨bounds, fun x => ⟨?_, ?_⟩⟩
  · intro hx
    funext n
    induction n with
    | zero => exact hx.1.trans hz.symm
    | succ n ih =>
      have h := hx.2 n
      rw [ih] at h
      exact ((law _ (bounds n) _).mp h).trans (hzs n).symm
  · rintro rfl
    exact ⟨hz, fun n => (law _ (bounds n) _).mpr (hzs n)⟩

/-- No tie-breaking or time-dependent rule is needed. Both variational
trajectories are unique and both keep the stored strength strictly positive. -/
theorem fitted_trajectories (hr : 6 < p.r) (hs : s.bond ∈ Set.Ioc (0:ℝ) 1) :
    (∀ t, (run p s t).bond ∈ Set.Ioc (0:ℝ) 1 ∧
      (signedRun p s t).bond ∈ Set.Ioc (0:ℝ) 1) ∧
    (∀ x, Follows id p s x ↔ x = run p s) ∧
    (∀ x, Follows (fun _ => 0) p s x ↔ x = signedRun p s) := by
  have a := solve (p := p) (floor := id) hs (step p) (run p s) rfl (fun _ => rfl)
    (fun _ h => (positive_totals hr h).2.1) (fun _ h u => (two_floors hr h u).2)
  have b := solve (p := p) (floor := fun _ => 0) hs (update cos p) (signedRun p s) rfl
    (fun _ => rfl) (fun _ h => (positive_totals hr h).1) (fun _ h u => (two_floors hr h u).1)
  exact ⟨fun t => ⟨a.1 t, b.1 t⟩, a.2, b.2⟩

/-- Same energy, metric, response, phase dynamics and initial conditions.
Changing only the feasible lower endpoint separates perpetual retention
from asymptotic loss in the matched positive-feedback regime. -/
theorem geometric_contrast (hr : p.r = 48) (hΔ : p.Δ = π/2)
    (hβ : p.β ∈ Set.Ioc (0:ℝ) (1/100)) (hs : s.bond ∈ Set.Ioc (0:ℝ) 1) :
    ∃ x y, Follows id p s x ∧ Follows (fun _ => 0) p s y ∧
      (∀ t, 0 < (x t).bond ∧ 0 < (y t).bond) ∧
      (∃ T, ∀ t ≥ T, 4/5 < (x t).bond) ∧ Tendsto (fun t => (y t).bond) atTop (𝓝 0) := by
  obtain ⟨pos, a, b⟩ := fitted_trajectories (p := p) (by linarith) hs
  exact ⟨run p s, signedRun p s, (a _).mpr rfl, (b _).mpr rfl,
    fun t => ⟨(pos t).1.1, (pos t).2.1⟩, signed_contrast hr hΔ hβ hs⟩

end

def node_fit_covariant : NodeMeta :=
  { decl := ``fit_covariant, rung := 0, kind := .proven, root := .mathematics,
    title := "A simultaneous orthogonal change of basis preserves the entire bond fitting problem",
    paper := "ReinforcementGeometry.lean" }

def node_projection_gap : NodeMeta :=
  { decl := ``projection_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "Departure from the projected strength costs at least the squared displacement",
    paper := "ReinforcementGeometry.lean" }

def node_fit_iff : NodeMeta :=
  { decl := ``fit_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The unique least-squares bond fit is the projection onto the feasible strength interval",
    paper := "ReinforcementGeometry.lean" }

def node_residual_mother_identity : NodeMeta :=
  { decl := ``residual_mother_identity, rung := 0, kind := .proven, root := .mathematics,
    title := "The squared error change relative to leakage decomposes into a quadratic cost and a two-site mother energy difference",
    paper := "ReinforcementGeometry.lean" }

def node_withholding_iff : NodeMeta :=
  { decl := ``withholding_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Under strict opposition and a cost minimized with zero slope at rest, withholding is optimal exactly when divisible cancellation is unavailable",
    paper := "ReinforcementGeometry.lean" }

def node_symmetric_hold : NodeMeta :=
  { decl := ``symmetric_hold, rung := 0, kind := .proven, root := .mathematics,
    title := "Symmetric changes and even costs give identical optimality of rest under opposite inputs",
    paper := "ReinforcementGeometry.lean" }

def node_absolute_cost_stalls : NodeMeta :=
  { decl := ``absolute_cost_stalls, rung := 0, kind := .proven, root := .mathematics,
    title := "A nonsmooth absolute change cost permits rest under alignment and opposition even with both signs feasible",
    paper := "ReinforcementGeometry.lean" }

def node_opposition_loss : NodeMeta :=
  { decl := ``opposition_loss, rung := 0, kind := .proven, root := .mathematics,
    title := "The additional loss under opposition is the smaller of the available withdrawal and the opposing projection",
    paper := "ReinforcementGeometry.lean" }

def node_positive_totals : NodeMeta :=
  { decl := ``positive_totals, rung := 0, kind := .proven, root := .mathematics,
    title := "The signed rule depletes a positive bond beyond leakage under opposition while both total strengths remain positive",
    paper := "ReinforcementGeometry.lean" }

def node_two_floors : NodeMeta :=
  { decl := ``two_floors, rung := 0, kind := .proven, root := .mathematics,
    title := "Protecting the leakage survivor yields rectified reinforcement while protecting total nonnegativity yields signed reinforcement",
    paper := "ReinforcementGeometry.lean" }

def node_fitted_trajectories : NodeMeta :=
  { decl := ``fitted_trajectories, rung := 0, kind := .proven, root := .mathematics,
    title := "The two feasible intervals uniquely determine the respective living trajectories with strictly positive stored strength",
    paper := "ReinforcementGeometry.lean" }

def node_geometric_contrast : NodeMeta :=
  { decl := ``geometric_contrast, rung := 0, kind := .proven, root := .mathematics,
    title := "Changing only the cancellation floor separates permanent retention from asymptotic loss under matched phase feedback",
    paper := "ReinforcementGeometry.lean" }

end Foundation.Rung0.ReinforcementGeometry
