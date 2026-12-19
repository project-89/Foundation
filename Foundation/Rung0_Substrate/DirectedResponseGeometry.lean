import Foundation.Meta
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.Normed.Module.Ball.Pointwise
import Mathlib.Analysis.Normed.Operator.LinearIsometry
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Foundation.Rung0_Substrate.ChiralSurvival

/-! Recovery and directed observation under explicit geometric and noise assumptions.
The observations need not come from a specific implementation. -/
namespace Foundation.Rung0.DirectedResponseGeometry
open scoped RealInnerProductSpace
open Foundation.Rung0.ChiralSurvival (tangent)
noncomputable section
section Anchor
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
def unit (x : E) := ‖x‖⁻¹ • x
theorem unit_norm {v : E} (hv : 0 < ‖v‖) : ‖unit v‖ = 1 := by
  rw [unit, norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hv), inv_mul_cancel₀ hv.ne']
theorem orth {b : E} (hb : ‖b‖ = 1) (x : E) : ⟪b, tangent b x⟫ = 0 := by
  rw [tangent, inner_sub_right, real_inner_smul_right, real_inner_self_eq_norm_sq, hb]
  ring
def across (w e x : E) := x - ⟪w,x⟫ • w - ⟪e,x⟫ • e
theorem unit_scale (x : E) (c : ℝ) (pos : 0 < c) :
    unit (c • x) = unit x := by
  rw [unit,unit,norm_smul,Real.norm_eq_abs,abs_of_pos pos,smul_smul]
  rw [mul_inv_rev, mul_assoc, inv_mul_cancel₀ pos.ne', mul_one]
theorem plane_zero (w x : E) (hw : ‖w‖ = 1) (active : 0 < ‖tangent w x‖) :
    across w (unit (tangent w x)) x = 0 := by
  let e := unit (tangent w x)
  have hw' : ⟪e,w⟫ = 0 := by
    rw [real_inner_comm w e]
    change ⟪w,‖tangent w x‖⁻¹ • tangent w x⟫ = 0
    rw [real_inner_smul_right,orth hw,mul_zero]
  have mult : ‖tangent w x‖ • e = tangent w x := by
    simp only [e,unit,smul_smul,mul_inv_cancel₀ active.ne',one_smul]
  have ip : ⟪e,x⟫ = ‖tangent w x‖ := by
    calc
      _ = ⟪e,tangent w x⟫ := by rw [tangent,inner_sub_right,real_inner_smul_right,hw']; ring
      _ = _ := by
        conv => lhs; rhs; rw [← mult]
        rw [real_inner_smul_right,real_inner_self_eq_norm_sq,show ‖e‖ = 1 from unit_norm active]
        ring
  change tangent w x - ⟪e,x⟫ • e = 0
  rw [ip,mult,sub_self]
/-- A unit anchor, the known probe and its direct tangent response span
    one plane. Projecting the probe off that response leaves the anchor
    times its signed illumination. -/
theorem anchor_component {z q : E} (hz : ‖z‖ = 1) (active : 0 < ‖tangent z q‖) :
    tangent (unit (tangent z q)) q = ⟪z,q⟫ • z := by
  have h := plane_zero z q hz active
  unfold across at h
  unfold tangent at *
  exact sub_eq_zero.mp (by rw [← h]; abel)

/-- For positive illumination and nonzero tangent motion the unknown
    positive gain cancels. This includes the squared positive-part law. -/
theorem recover_anchor {z q : E} {g : ℝ} (hz : ‖z‖ = 1) (lit : 0 < ⟪z,q⟫)
    (active : 0 < ‖tangent z q‖) (gain : 0 < g) :
    unit (tangent (unit (g • tangent z q)) q) = z := by
  rw [unit_scale _ _ gain,anchor_component hz active,unit_scale _ _ lit]
  simp [unit,hz]

/-- Projection onto the lateral response erases the entire direct term
    at onset. Later nonlinear motion need not vanish. -/
theorem lateral_erases_direct {z q : E} (active : 0 < ‖tangent z q‖) (g : ℝ) :
    tangent (unit (tangent z q)) (g • tangent z q) = 0 := by
  let d := unit (tangent z q)
  have hd : ‖d‖ = 1 := unit_norm active
  have scale : g • tangent z q = (g * ‖tangent z q‖) • d := by
    simp only [d,unit,smul_smul,mul_assoc,mul_inv_cancel₀ active.ne',mul_one]
  change tangent d _ = _
  rw [scale,tangent,real_inner_smul_right,real_inner_self_eq_norm_sq,hd]
  simp

/-- If the normalized measured direction is d, the observable projection
    norm controls the conditioning of recovery. Small projected norms
    require refinement or rejection. The probe itself must be known. -/
theorem anchor_stability {z q d : E} (hz : ‖z‖ = 1) (hq : ‖q‖ = 1)
    (lit : 0 < ⟪z,q⟫) (active : 0 < ‖tangent z q‖) (hd : ‖d‖ = 1)
    (seen : 0 < ‖tangent d q‖) :
    ‖unit (tangent d q) - z‖ ≤ 4 * ‖d - unit (tangent z q)‖ / ‖tangent d q‖ := by
  let e := unit (tangent z q)
  let u := tangent d q
  let a := ⟪z,q⟫
  have he : ‖e‖ = 1 := unit_norm active
  have small : ‖u - a • z‖ ≤ 2 * ‖d - e‖ := by
    have split : u - a • z = (-⟪d,q⟫) • (d-e) + (-⟪d-e,q⟫) • e := by
      rw [show a • z = tangent e q from (anchor_component hz active).symm]
      simp only [u,tangent,inner_sub_left]
      module
    rw [split]
    apply (norm_add_le _ _).trans
    rw [norm_smul,norm_smul,Real.norm_eq_abs,Real.norm_eq_abs,abs_neg,abs_neg,he,mul_one,two_mul]
    exact add_le_add (mul_le_of_le_one_left (norm_nonneg _)
      (by simpa [hd,hq] using abs_real_inner_le_norm d q))
      (by simpa [hq] using abs_real_inner_le_norm (d-e) q)
  have ha : 0 < a := lit
  have diff := abs_norm_sub_norm_le u (a • z)
  rw [norm_smul,Real.norm_eq_abs,abs_of_pos ha,hz,mul_one,abs_sub_comm] at diff
  have hn : 0 < ‖u‖ := seen
  apply (le_div_iff₀ seen).mpr
  change ‖unit u - z‖ * ‖u‖ ≤ 4 * ‖d-e‖
  rw [mul_comm,← Real.norm_of_nonneg hn.le,← norm_smul,smul_sub,unit,smul_smul,
    mul_inv_cancel₀ hn.ne',one_smul]
  have step := norm_add_le (u - a • z) ((a - ‖u‖) • z)
  rw [norm_smul,Real.norm_eq_abs,hz,mul_one,sub_smul,sub_add_sub_cancel] at step
  linarith

end Anchor

section Probes
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

structure ProbeView (E : Type) where
  quiet : E
  driven : E → E

def ProbeView.contrast (u : ProbeView E) (q : E) := u.driven q - u.quiet

/-- Even a contact point of the two closed balls is a shared observation. -/
theorem probe_overlap {x y : E} {r s : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s) :
    (∃ z, dist z x ≤ r ∧ dist z y ≤ s) ↔ dist x y ≤ r+s := by
  constructor
  · rintro ⟨z,hx,hy⟩
    rw [dist_comm] at hx
    exact (dist_triangle x z y).trans (add_le_add hx hy)
  · intro h
    obtain ⟨z,hx,hy⟩ := exists_dist_le_le hr hs (show dist x y ≤ s+r by rwa [add_comm])
    exact ⟨z,by rwa [dist_comm],hy⟩

/-- A quiet reader can use any finite positive number of repeated measurements
    from the same snapshot. Correctness is required for every allowed trace. -/
def QuietIdentifies (x y : E) (r s : ℝ) : Prop :=
  ∃ (n : ℕ) (read : (Fin (n+1) → E) → Option Bool),
    (∀ t, (∀ i, dist (t i) x ≤ r) → read t = some true) ∧
    (∀ t, (∀ i, dist (t i) y ≤ s) → read t = some false)

/-- A repeated common observation defeats every quiet-only discriminator.
    This conclusion is about worst-case correctness, not average error. -/
theorem probe_no_decision {x y : E} {r s : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s) :
    ¬ QuietIdentifies x y r s ↔ dist x y ≤ r+s := by
  classical
  constructor
  · intro no
    by_contra h
    refine no ⟨0,fun t => if dist (t 0) x ≤ r then some true else some false,?_,?_⟩
    · exact fun t ok => if_pos (ok 0)
    · intro t ok
      exact if_neg fun near => h ((probe_overlap hr hs).mp ⟨t 0,near,ok 0⟩)
  · rintro h ⟨n,read,left,right⟩
    obtain ⟨z,hx,hy⟩ := (probe_overlap hr hs).mpr h
    have bad := (left (fun _ => z) (fun _ => hx)).symm.trans
      (right (fun _ => z) (fun _ => hy))
    contradiction

/-- Only a passive observation compatible with both histories requests
    a contrast. An observation outside both quiet balls is rejected. -/
def probeGate (x y : E) (r s : ℝ) (read : E → E → Option Bool)
    (p : E) (measure : Unit → E) : Option Bool :=
  if dist p x ≤ r then
    if dist p y ≤ s then read p (measure ()) else some true
  else if dist p y ≤ s then some false else none

def ProbeResolves (u v : ProbeView E) (q : E) (r s a b : ℝ) : Prop :=
  ¬ QuietIdentifies u.quiet v.quiet r s ∧
  ∃ read, (∀ p c, dist p u.quiet ≤ r → dist c (u.contrast q) ≤ a →
    probeGate u.quiet v.quiet r s read p (fun _ => c) = some true) ∧
    (∀ p c, dist p v.quiet ≤ s → dist c (v.contrast q) ≤ b →
    probeGate u.quiet v.quiet r s read p (fun _ => c) = some false)

/-- The quiet balls must meet and the contrast balls must be strictly
    separated. Equality of the active gap and total error is a failure.
    Necessity holds even when decoding uses the passive sample as well. -/
theorem probe_resolution_iff {u v : ProbeView E} {q : E} {r s a b : ℝ}
    (hr : 0 ≤ r) (hs : 0 ≤ s) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    ProbeResolves u v q r s a b ↔
    dist u.quiet v.quiet ≤ r+s ∧ a+b < dist (u.contrast q) (v.contrast q) := by
  classical
  rw [ProbeResolves,probe_no_decision hr hs]
  constructor
  · rintro ⟨quiet,read,left,right⟩
    refine ⟨quiet,lt_of_not_ge fun h => ?_⟩
    obtain ⟨p,hpu,hpv⟩ := (probe_overlap hr hs).mpr quiet
    obtain ⟨c,hcu,hcv⟩ := (probe_overlap ha hb).mpr h
    have bad := (left p c hpu hcu).symm.trans (right p c hpv hcv)
    contradiction
  · rintro ⟨quiet,gap⟩
    refine ⟨quiet,fun _ c =>
      if dist c (u.contrast q) ≤ a then some true
      else if dist c (v.contrast q) ≤ b then some false else none,?_,?_⟩
    · intro p c hp hc
      simp [probeGate,hp,hc]
    · intro p c hp hc
      have miss : ¬ dist c (u.contrast q) ≤ a :=
        fun hit => gap.not_ge ((probe_overlap ha hb).mp ⟨c,hit,hc⟩)
      simp [probeGate,hp,hc,miss]

variable {I : Type}
structure ProbeMenu (I E : Type) where
  left : I → E
  right : I → E
  a : I → ℝ
  b : I → ℝ

def ProbeMenu.score (m : ProbeMenu I E) (i : I) : ℝ :=
  dist (m.left i) (m.right i) - (m.a i + m.b i)

def ProbeMenu.best (m : ProbeMenu I E) (s : Finset I) (i : I) : Prop :=
  i ∈ s ∧ ∀ j ∈ s, m.score j ≤ m.score i

omit [InnerProductSpace ℝ E] in
theorem directed_exists (m : ProbeMenu I E) {s : Finset I} (hs : s.Nonempty) :
    ∃ i, m.best s i :=
  s.exists_max_image m.score hs

/-- Keeping direction IDs fixed transports the entire set of maximizers,
    including ties. An index-based tie break needs no preferred handedness. -/
theorem directed_rebase (m : ProbeMenu I E) (Q : E ≃ₗᵢ[ℝ] E) (s : Finset I) (i : I) :
    (ProbeMenu.mk (Q ∘ m.left) (Q ∘ m.right) m.a m.b).best s i ↔ m.best s i := by
  simp [ProbeMenu.best, ProbeMenu.score]

def contrastMenu (u v : ProbeView E) (q : I → E) (a b : I → ℝ) : ProbeMenu I E :=
  ⟨u.contrast ∘ q, v.contrast ∘ q, a, b⟩

/-- For an exact menu and a genuine binary overlap, *any* maximizer
    resolves if any direction can. Contact at zero score is insufficient. -/
theorem directed_resolution {u v : ProbeView E} {q : I → E} {a b : I → ℝ}
    {r t : ℝ} {s : Finset I} {i : I} (hr : 0 ≤ r) (ht : 0 ≤ t)
    (ha : ∀ j ∈ s, 0 ≤ a j) (hb : ∀ j ∈ s, 0 ≤ b j)
    (best : (contrastMenu u v q a b).best s i) :
    ProbeResolves u v (q i) r t (a i) (b i) ↔
      ∃ j ∈ s, ProbeResolves u v (q j) r t (a j) (b j) := by
  refine ⟨fun h => ⟨i,best.1,h⟩, ?_⟩
  rintro ⟨j,hj,h⟩
  obtain ⟨shared,gap⟩ := (probe_resolution_iff hr ht (ha j hj) (hb j hj)).mp h
  refine (probe_resolution_iff hr ht (ha i best.1) (hb i best.1)).mpr ⟨shared,?_⟩
  exact sub_pos.mp (lt_of_lt_of_le (sub_pos.mpr gap) (best.2 j hj))

omit [InnerProductSpace ℝ E] in
/-- Conservative cached scores subtract both template errors. This transfers
    a strictly positive margin to the true responses of a delayed return. -/
theorem directed_cache_bound (x y l w : E) {a b e f : ℝ}
    (hl : dist l x ≤ e) (hw : dist w y ≤ f) :
    dist l w - ((a + e) + (b + f)) ≤ dist x y - (a+b) := by
  have yw : dist y w ≤ f := by rwa [dist_comm]
  linarith [dist_triangle l x w, dist_triangle x y w]

/-- Choose once using the cached menu alone. Only selected-direction
    calibration is needed for soundness. With loose bounds a real separation
    can be missed, so no completeness claim is made for this selector. -/
theorem directed_certified {m : ProbeMenu I E} {s : Finset I} {i : I}
    {u v : ProbeView E} {q : I → E} {r t a b e f : ℝ}
    (best : m.best s i) (room : ∃ j ∈ s, 0 < m.score j)
    (hr : 0 ≤ r) (ht : 0 ≤ t) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (shared : dist u.quiet v.quiet ≤ r+t)
    (left : dist (m.left i) (u.contrast (q i)) ≤ e)
    (right : dist (m.right i) (v.contrast (q i)) ≤ f)
    (ea : a + e ≤ m.a i) (fb : b + f ≤ m.b i) :
    ProbeResolves u v (q i) r t a b := by
  obtain ⟨j,hj,good⟩ := room
  have pos : 0 < m.score i := good.trans_le (best.2 j hj)
  unfold ProbeMenu.score at pos
  refine (probe_resolution_iff hr ht ha hb).mpr ⟨shared,?_⟩
  linarith [directed_cache_bound _ _ _ _ (a := a) (b := b) left right]

end Probes

section Channels
variable {X : Type} {bad : Set X} {f g : X → ℝ} {a b : X} {u v : ℝ}

def excludesAll (bad : Set X) (read : X → Prop) := ∀ x ∈ bad, ¬read x
def channelHit (f : X → ℝ) (u : ℝ) (x : X) := u ≤ f x

def bothHit (f g : X → ℝ) (u v : ℝ) (x : X) := channelHit f u x ∧ channelHit g v x

def falsePeak (bad : Set X) (f : X → ℝ) (a : X) :=
  a ∈ bad ∧ ∀ x ∈ bad, f x ≤ f a

theorem channel_safe_iff (peak : falsePeak bad f a) :
    excludesAll bad (channelHit f u) ↔ f a < u :=
  ⟨fun safe => lt_of_not_ge (safe a peak.1),
   fun cut x neg hit => cut.not_ge (le_trans hit (peak.2 x neg))⟩

/-- At these cutoffs the confusion sets must have empty intersection.
    Distinct sets alone need not be disjoint. -/
theorem corroboration_iff :
    excludesAll bad (bothHit f g u v) ↔ ∀ x ∈ bad, f x < u ∨ g x < v := by
  constructor
  · intro safe x hx
    by_cases h : u ≤ f x
    · exact Or.inr (lt_of_not_ge fun k => safe x hx ⟨h,k⟩)
    · exact Or.inl (lt_of_not_ge h)
  · rintro miss x hx ⟨left,right⟩
    exact (miss x hx).elim (fun h => h.not_ge left) (fun h => h.not_ge right)

/-- Lowering both standalone thresholds is possible exactly when no
    negative attains both peaks. At the peaks each single channel fails.
    Attainment matters for the closed cutoffs used here. -/
theorem corroboration_frontier (pa : falsePeak bad f a) (pb : falsePeak bad g b) :
    (∃ u v, excludesAll bad (bothHit f g u v) ∧
      (∀ s, excludesAll bad (channelHit f s) → u < s) ∧
      (∀ t, excludesAll bad (channelHit g t) → v < t)) ↔
    ¬∃ x ∈ bad, f x = f a ∧ g x = g b := by
  constructor
  · rintro ⟨u,v,safe,belowA,belowB⟩ ⟨x,hx,left,right⟩
    have hu : u ≤ f a := le_of_not_gt fun h =>
      (lt_irrefl u) (belowA u ((channel_safe_iff pa).mpr h))
    have hv : v ≤ g b := le_of_not_gt fun h =>
      (lt_irrefl v) (belowB v ((channel_safe_iff pb).mpr h))
    exact safe x hx ⟨hu.trans left.ge,hv.trans right.ge⟩
  · intro distinct
    refine ⟨f a,g b,?_,fun _ => (channel_safe_iff pa).mp,fun _ => (channel_safe_iff pb).mp⟩
    rintro x hx ⟨left,right⟩
    exact distinct ⟨x,hx,le_antisymm (pa.2 x hx) left,le_antisymm (pb.2 x hx) right⟩

/-- In common score units the nearest approach to the false peak pair
    determines how much both thresholds can be lowered. -/
def channelDrop (f g : X → ℝ) (a b x : X) :=
  max (f a - f x) (g b - g x)

theorem both_drop_iff (f g : X → ℝ) (a b x : X) (d : ℝ) :
    bothHit f g (f a - d) (g b - d) x ↔ channelDrop f g a b x ≤ d := by
  simp only [bothHit, channelHit, channelDrop, max_le_iff]
  constructor <;> rintro ⟨h,k⟩ <;> constructor <;> linarith

/-- The finite gap is strictly positive for disjoint peak sets. A
    reduction exactly equal to the gap already admits a false match. -/
theorem corroboration_gap {s : Finset X} (pa : falsePeak (↑s) f a) (pb : falsePeak (↑s) g b)
    (separate : ¬∃ x ∈ s, f x = f a ∧ g x = g b) :
    ∃ gap : ℝ, 0 < gap ∧ ∀ d : ℝ,
      excludesAll (↑s) (bothHit f g (f a - d) (g b - d)) ↔ d < gap := by
  obtain ⟨x,hx,least⟩ := s.exists_min_image (channelDrop f g a b) ⟨a,pa.1⟩
  refine ⟨channelDrop f g a b x,?_,?_⟩
  · by_contra! h
    obtain ⟨l,r⟩ := max_le_iff.mp h
    exact separate ⟨x,hx,le_antisymm (pa.2 x hx) (sub_nonpos.mp l),
      le_antisymm (pb.2 x hx) (sub_nonpos.mp r)⟩
  · intro d
    constructor
    · intro safe
      exact lt_of_not_ge fun h => safe x hx ((both_drop_iff _ _ _ _ _ _).mpr h)
    · intro cut z hz hit
      exact cut.not_ge ((least z hz).trans ((both_drop_iff _ _ _ _ _ _).mp hit))

/-- A middle-strength positive can be accepted although every safe
    standalone threshold in either channel must refuse that same point. -/
theorem corroboration_recovery {x : X} (pa : falsePeak bad f a) (pb : falsePeak bad g b)
    (left : f x ≤ f a) (right : g x ≤ g b)
    (beats : ∀ z ∈ bad, f z < f x ∨ g z < g x) :
    excludesAll bad (bothHit f g (f x) (g x)) ∧ bothHit f g (f x) (g x) x ∧
    (∀ u, excludesAll bad (channelHit f u) → ¬ channelHit f u x) ∧
    (∀ v, excludesAll bad (channelHit g v) → ¬ channelHit g v x) := by
  exact ⟨corroboration_iff.mpr beats,⟨le_rfl,le_rfl⟩,
    fun _ safe => (left.trans_lt ((channel_safe_iff pa).mp safe)).not_ge,
    fun _ safe => (right.trans_lt ((channel_safe_iff pb).mp safe)).not_ge⟩

/-- Positive and negative instances can each move by their own channel
    error. Safety requires strict clearance, retention allows equality. -/
theorem corroboration_robust {F G : X → ℝ} {ε η : ℝ} {good : Set X}
    (df : ∀ x, |F x - f x| ≤ ε) (dg : ∀ x, |G x - g x| ≤ η)
    (reject : ∀ x ∈ bad, f x + ε < u ∨ g x + η < v)
    (retain : ∀ x ∈ good, u + ε ≤ f x ∧ v + η ≤ g x) :
    excludesAll bad (bothHit F G u v) ∧ ∀ x ∈ good, bothHit F G u v x := by
  constructor
  · apply corroboration_iff.mpr
    intro x hx
    rcases reject x hx with h|h
    · exact Or.inl (by linarith [(abs_le.mp (df x)).2])
    · exact Or.inr (by linarith [(abs_le.mp (dg x)).2])
  · intro x hx
    obtain ⟨l,r⟩ := retain x hx
    exact ⟨show u ≤ F x by linarith [(abs_le.mp (df x)).1],
      show v ≤ G x by linarith [(abs_le.mp (dg x)).1]⟩

/-- A union of routes needs its own audit. Safety of just their
    intersection does not suffice for the full proposal policy. -/
theorem channel_union_iff {p q : X → Prop} :
    excludesAll bad (fun x => p x ∨ q x) ↔ excludesAll bad p ∧ excludesAll bad q := by
  exact ⟨fun h => ⟨fun x hx a => h x hx (.inl a),fun x hx b => h x hx (.inr b)⟩,
    fun ⟨hp,hq⟩ x hx => fun h => h.elim (hp x hx) (hq x hx)⟩
/-- If both a minimum measured motion and a maximum absolute template
    error are required, fold their slacks into the support axis. -/
def supportMargin (level floor deviation radius : ℝ) :=
  min (level-floor) (radius-deviation)

theorem support_margin_iff {level floor deviation radius : ℝ} :
    0 ≤ supportMargin level floor deviation radius ↔ floor ≤ level ∧ deviation ≤ radius := by
  simp only [supportMargin,le_min_iff,sub_nonneg]

/-- A common error bound on level and deviation is enough for their
    minimum slack. No independence between these errors is needed. -/
theorem support_margin_error {x y X' Y' floor radius e : ℝ}
    (level : |X'-x| ≤ e) (deviation : |Y'-y| ≤ e) :
    |supportMargin X' floor Y' radius - supportMargin x floor y radius| ≤ e := by
  unfold supportMargin
  obtain ⟨lo,hi⟩ := abs_le.mp level
  obtain ⟨small,big⟩ := abs_le.mp deviation
  apply abs_le.mpr
  constructor
  · rw [le_sub_iff_add_le]
    apply le_min
    · linarith [min_le_left (x-floor) (radius-y)]
    · linarith [min_le_right (x-floor) (radius-y)]
  · rw [sub_le_iff_le_add,add_min]
    apply le_min
    · linarith [min_le_left (X'-floor) (radius-Y')]
    · linarith [min_le_right (X'-floor) (radius-Y')]

end Channels

/-- b is a run's innovation, measured from zero initial state. a is the
    decay over the actual duration. Composition is chronological. -/
structure DecayBlock (E : Type) where
  a : ℝ
  b : E

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]

def DecayBlock.act (A : DecayBlock E) (h : E) := A.a • h + A.b

def DecayBlock.follow (A B : DecayBlock E) : DecayBlock E :=
  ⟨B.a * A.a,B.a • A.b + B.b⟩

theorem block_compose (A B : DecayBlock E) (h : E) :
    (A.follow B).act h = B.act (A.act h) := by
  simp only [DecayBlock.follow,DecayBlock.act,mul_smul,smul_add,add_assoc]

/-- A masked interval advances the clock without injecting an observation. -/
theorem block_gap (g : ℝ) (h : E) : (DecayBlock.mk g (0 : E)).act h = g • h := by
  simp [DecayBlock.act]

/-- The update and residual check commute with a common frame change,
    including reflections. The sensor and the predicted trace must agree
    on this frame. -/
theorem block_covariant (Q : E ≃ₗᵢ[ℝ] E) (A : DecayBlock E) (h w : E) :
    let B := DecayBlock.mk A.a (Q A.b)
    B.act (Q h) = Q (A.act h) ∧ dist (B.act (Q h)) (Q w) = dist (A.act h) w := by
  dsimp only
  have eq : (DecayBlock.mk A.a (Q A.b)).act (Q h) = Q (A.act h) := by
    simp [DecayBlock.act]
  exact ⟨eq,by rw [eq,Q.dist_map]⟩

theorem block_swap (A B : DecayBlock E) (h : E) :
    B.act (A.act h) - A.act (B.act h) = (1-A.a) • B.b - (1-B.a) • A.b := by
  simp only [DecayBlock.act]
  module

/-- h is the output of any shared prefix. M can contain a masked gap,
    actual intervening blocks or identity. S is the common suffix. -/
theorem block_context (A M B S : DecayBlock E) (h : E) :
    S.act (B.act (M.act (A.act h))) - S.act (A.act (M.act (B.act h))) =
      S.a • ((1-A.a*M.a) • B.b - (1-B.a*M.a) • A.b + (B.a-A.a) • M.b) := by
  simp only [DecayBlock.act]
  module

/-- With equal decay the intervening innovation cancels. A positive
    suffix can attenuate the difference but cannot erase it exactly. -/
theorem block_equal_span {A M B S : DecayBlock E} (h : E) (equal : B.a = A.a)
    (decay : A.a * M.a < 1) (suffix : 0 < S.a) :
    dist (S.act (B.act (M.act (A.act h)))) (S.act (A.act (M.act (B.act h)))) =
      S.a * ((1-A.a*M.a) * dist B.b A.b) ∧
    (S.act (B.act (M.act (A.act h))) ≠ S.act (A.act (M.act (B.act h))) ↔ B.b ≠ A.b) := by
  have pos := sub_pos.mpr decay
  have gap : dist (S.act (B.act (M.act (A.act h)))) (S.act (A.act (M.act (B.act h)))) =
      S.a * ((1-A.a*M.a) * dist B.b A.b) := by
    rw [dist_eq_norm,block_context,equal,sub_self,zero_smul,add_zero,← smul_sub,
        norm_smul,Real.norm_eq_abs,abs_of_pos suffix,norm_smul,Real.norm_eq_abs,
        abs_of_pos pos,dist_eq_norm]
  refine ⟨gap,?_⟩
  rw [Ne,Ne,← dist_eq_zero,← dist_eq_zero (x := B.b) (y := A.b),gap]
  simp [mul_eq_zero,suffix.ne',pos.ne']

/-- A shared fixed point is a real obstruction even for different rates
    and nonzero innovations. There is no universal order oracle. -/
theorem block_collision (h x : E) (a c : ℝ) :
    let A := DecayBlock.mk a ((1-a) • x)
    let B := DecayBlock.mk c ((1-c) • x)
    B.act (A.act h) = A.act (B.act h) := by
  dsimp only
  rw [← sub_eq_zero,block_swap]
  dsimp only
  module

omit [NormedSpace ℝ E] in
/-- A single threshold retains the intact pair and rejects the switched
    observation when the true gap covers that threshold plus both errors.
    Neither measurement needs to be an exact endpoint. -/
theorem block_robust {x y p original moved : E} {ε η τ : ℝ}
    (predict : dist p x ≤ ε) (ok : dist original x ≤ η) (other : dist moved y ≤ η)
    (keep : ε + η ≤ τ) (separate : ε + τ + η < dist x y) :
    dist p original ≤ τ ∧ τ < dist p moved := by
  constructor
  · rw [dist_comm] at ok
    exact (dist_triangle _ x _).trans ((add_le_add predict ok).trans keep)
  · rw [dist_comm] at predict
    linarith [dist_triangle x p y,dist_triangle p moved y]


section Calibration
variable {X : Type} {P : Finset X} {N : Set X} {f g ε η : X → ℝ} {u v : ℝ}

/-- Largest cutoff retaining every required positive along one axis.
    The minima on the two axes may come from different visits. -/
def positiveFloor (hp : P.Nonempty) (f ε : X → ℝ) : ℝ :=
  P.inf' hp (fun x => f x - ε x)

/-- Both measured coordinates may vary at once, anywhere inside the box.
    No constraints on scores at other visits are needed for a local read. -/
def jointRobust (P : Finset X) (N : Set X) (f g ε η : X → ℝ) (u v : ℝ) : Prop :=
  (∀ x ∈ P, ∀ F G : X → ℝ, |F x - f x| ≤ ε x → |G x - g x| ≤ η x →
    bothHit F G u v x) ∧
  (∀ x ∈ N, ∀ F G : X → ℝ, |F x - f x| ≤ ε x → |G x - g x| ≤ η x →
    ¬bothHit F G u v x)

/-- Check the least favorable corners for each class. Missing a threshold
    requires a strict inequality because bothHit passes at equality. -/
theorem joint_of_corners (hp : P.Nonempty)
    (left : u ≤ positiveFloor hp f ε) (right : v ≤ positiveFloor hp g η)
    (reject : ∀ x ∈ N, f x + ε x < u ∨ g x + η x < v) :
    jointRobust P N f g ε η u v := by
  constructor
  · intro x hx F G df dg
    have a : u ≤ f x - ε x := left.trans (Finset.inf'_le _ hx)
    have b : v ≤ g x - η x := right.trans (Finset.inf'_le _ hx)
    exact ⟨show u ≤ F x by linarith [(abs_le.mp df).1],
      show v ≤ G x by linarith [(abs_le.mp dg).1]⟩
  · intro x hx F G df dg hit
    apply (corroboration_iff (f := fun z => f z + ε z)
      (g := fun z => g z + η z)).mpr reject x hx
    exact ⟨le_trans hit.1 (show F x ≤ f x + ε x by linarith [(abs_le.mp df).2]),
      le_trans hit.2 (show G x ≤ g x + η x by linarith [(abs_le.mp dg).2])⟩

/-- Per-visit box feasibility for a fixed threshold pair. Nonnegative
    radii ensure the lower and upper corners are actual possible readings. -/
theorem joint_box_iff (hp : P.Nonempty) (he : ∀ x, 0 ≤ ε x) (hh : ∀ x, 0 ≤ η x) :
    jointRobust P N f g ε η u v ↔
      u ≤ positiveFloor hp f ε ∧ v ≤ positiveFloor hp g η ∧
      ∀ x ∈ N, f x + ε x < u ∨ g x + η x < v := by
  refine ⟨fun h => ?_,fun ⟨l,r,cut⟩ => joint_of_corners hp l r cut⟩
  have keep (x : X) (hx : x ∈ P) := h.1 x hx (fun z => f z - ε z) (fun z => g z - η z)
    (by simp [abs_of_nonneg (he x)]) (by simp [abs_of_nonneg (hh x)])
  refine ⟨Finset.le_inf' hp _ (fun x hx => (keep x hx).1),
    Finset.le_inf' hp _ (fun x hx => (keep x hx).2),?_⟩
  apply (corroboration_iff (f := fun z => f z + ε z) (g := fun z => g z + η z)).mp
  intro x hx
  exact h.2 x hx _ _ (by simp [abs_of_nonneg (he x)]) (by simp [abs_of_nonneg (hh x)])

theorem joint_at_minima (hp : P.Nonempty)
    (separate : ∀ x ∈ N, f x + ε x < positiveFloor hp f ε ∨
      g x + η x < positiveFloor hp g η) :
    jointRobust P N f g ε η (positiveFloor hp f ε) (positiveFloor hp g η) :=
  joint_of_corners hp le_rfl le_rfl separate

/-- Existence of *any* safe shared pair retaining all requested visits is
    equivalent to strict exclusion of every upper corner at the two floors. -/
theorem joint_feasible_iff (hp : P.Nonempty) (he : ∀ x, 0 ≤ ε x) (hh : ∀ x, 0 ≤ η x) :
    (∃ u v, jointRobust P N f g ε η u v) ↔
      ∀ x ∈ N, f x + ε x < positiveFloor hp f ε ∨ g x + η x < positiveFloor hp g η := by
  constructor
  · rintro ⟨u,v,ok⟩ x hx
    obtain ⟨l,r,cut⟩ := (joint_box_iff hp he hh).mp ok
    exact (cut x hx).imp (fun h => h.trans_le l) (fun h => h.trans_le r)
  · exact fun separate => ⟨_,_,joint_at_minima hp separate⟩

/-- A failed calibration has a short witness. A single negative reaches
    the lower score of one required positive on the first axis and that
    of a possibly different positive on the second. Equality suffices. -/
theorem joint_obstruction_iff (hp : P.Nonempty) (he : ∀ x, 0 ≤ ε x) (hh : ∀ x, 0 ≤ η x) :
    (¬∃ u v, jointRobust P N f g ε η u v) ↔
      ∃ x ∈ N, ∃ a ∈ P, ∃ b ∈ P, f a - ε a ≤ f x + ε x ∧ g b - η b ≤ g x + η x := by
  rw [joint_feasible_iff hp he hh]
  constructor
  · intro blocked
    push Not at blocked
    obtain ⟨x,hx,l,r⟩ := blocked
    obtain ⟨a,ha,la⟩ := P.exists_min_image (fun z => f z - ε z) hp
    obtain ⟨b,hb,lb⟩ := P.exists_min_image (fun z => g z - η z) hp
    exact ⟨x,hx,a,ha,b,hb,(Finset.le_inf' hp _ la).trans l,(Finset.le_inf' hp _ lb).trans r⟩
  · rintro ⟨x,hx,a,ha,b,hb,l,r⟩ cut
    exact (cut x hx).elim
      (fun h => h.not_ge ((Finset.inf'_le _ ha).trans l))
      (fun h => h.not_ge ((Finset.inf'_le _ hb).trans r))

end Calibration

section Absolute
variable {X : Type} {P : Finset X} {N : Set X}
  {s f g δ ε η : X → ℝ} {a u v : ℝ}

def supportedHit (s f g : X → ℝ) (a u v : ℝ) (x : X) : Prop :=
  a ≤ s x ∧ bothHit f g u v x

def supportedSafe (N : Set X) (s f g δ ε η : X → ℝ) (a u v : ℝ) : Prop :=
  ∀ x ∈ N, ∀ S F G : X → ℝ,
    |S x - s x| ≤ δ x → |F x - f x| ≤ ε x → |G x - g x| ≤ η x →
    ¬ supportedHit S F G a u v x

def supportedRobust (P : Finset X) (N : Set X) (s f g δ ε η : X → ℝ)
    (a u v : ℝ) : Prop :=
  (∀ x ∈ P, ∀ S F G : X → ℝ,
    |S x - s x| ≤ δ x → |F x - f x| ≤ ε x → |G x - g x| ≤ η x →
    supportedHit S F G a u v x) ∧ supportedSafe N s f g δ ε η a u v

/-- Zero openings on the forbidden panel is equivalent to strict
    rejection of each simultaneous upper corner. Equality passes. -/
theorem supported_safe_iff (hd : ∀ x, 0 ≤ δ x)
    (he : ∀ x, 0 ≤ ε x) (hh : ∀ x, 0 ≤ η x) :
    supportedSafe N s f g δ ε η a u v ↔
      ∀ x ∈ N, s x + δ x < a ∨ f x + ε x < u ∨ g x + η x < v := by
  constructor
  · intro safe x hx
    by_cases h : a ≤ s x + δ x
    · right
      by_cases k : u ≤ f x + ε x
      · right
        exact lt_of_not_ge fun l =>
          safe x hx (fun z => s z + δ z) (fun z => f z + ε z) (fun z => g z + η z)
            (by simp [abs_of_nonneg (hd x)]) (by simp [abs_of_nonneg (he x)])
            (by simp [abs_of_nonneg (hh x)]) ⟨h,k,l⟩
      · exact Or.inl (lt_of_not_ge k)
    · exact Or.inl (lt_of_not_ge h)
  · rintro cut x hx S F G ds df dg ⟨hs,hf,hg⟩
    unfold channelHit at hf hg
    rcases cut x hx with l | m | r
    · linarith [(abs_le.mp ds).2]
    · linarith [(abs_le.mp df).2]
    · linarith [(abs_le.mp dg).2]

/-- For fixed cutoffs, retain every required case at its worst observation
    and reject every forbidden case at its best observation. -/
theorem supported_box_iff (hp : P.Nonempty) (hd : ∀ x, 0 ≤ δ x)
    (he : ∀ x, 0 ≤ ε x) (hh : ∀ x, 0 ≤ η x) :
    supportedRobust P N s f g δ ε η a u v ↔
      a ≤ positiveFloor hp s δ ∧ u ≤ positiveFloor hp f ε ∧ v ≤ positiveFloor hp g η ∧
      ∀ x ∈ N, s x + δ x < a ∨ f x + ε x < u ∨ g x + η x < v := by
  rw [supportedRobust,supported_safe_iff hd he hh]
  constructor
  · rintro ⟨keep,cut⟩
    have low (x : X) (hx : x ∈ P) := keep x hx
      (fun z => s z - δ z) (fun z => f z - ε z) (fun z => g z - η z)
      (by simp [abs_of_nonneg (hd x)]) (by simp [abs_of_nonneg (he x)])
      (by simp [abs_of_nonneg (hh x)])
    exact ⟨Finset.le_inf' hp _ (fun x hx => (low x hx).1),
      Finset.le_inf' hp _ (fun x hx => (low x hx).2.1),
      Finset.le_inf' hp _ (fun x hx => (low x hx).2.2),cut⟩
  · rintro ⟨l,m,r,cut⟩
    refine ⟨?_,cut⟩
    intro x hx S F G ds df dg
    have h : a ≤ s x - δ x := l.trans (Finset.inf'_le _ hx)
    have k : u ≤ f x - ε x := m.trans (Finset.inf'_le _ hx)
    have t : v ≤ g x - η x := r.trans (Finset.inf'_le _ hx)
    exact ⟨show a ≤ S x by linarith [(abs_le.mp ds).1],
      show u ≤ F x by linarith [(abs_le.mp df).1],
      show v ≤ G x by linarith [(abs_le.mp dg).1]⟩

/-- Existence of any shared triple retaining the required panel. -/
theorem supported_feasible_iff (hp : P.Nonempty) (hd : ∀ x, 0 ≤ δ x)
    (he : ∀ x, 0 ≤ ε x) (hh : ∀ x, 0 ≤ η x) :
    (∃ a u v, supportedRobust P N s f g δ ε η a u v) ↔
      ∀ x ∈ N, s x + δ x < positiveFloor hp s δ ∨
        f x + ε x < positiveFloor hp f ε ∨ g x + η x < positiveFloor hp g η := by
  constructor
  · rintro ⟨a,u,v,ok⟩ x hx
    obtain ⟨l,m,r,cut⟩ := (supported_box_iff hp hd he hh).mp ok
    exact (cut x hx).imp (fun h => h.trans_le l)
      (Or.imp (fun h => h.trans_le m) (fun h => h.trans_le r))
  · exact fun cut => ⟨_,_,_,(supported_box_iff hp hd he hh).mpr ⟨le_rfl,le_rfl,le_rfl,cut⟩⟩

/-- A cold trace with bounded motion cannot be rescued by high leads
    if the floor strictly exceeds its upper level. -/
theorem absolute_cold_veto {level clean floor deviation radius e : ℝ} {x : X}
    (observed : |level-clean| ≤ e) (below : clean + e < floor)
    (support : s x = supportMargin level floor deviation radius) :
    ¬ supportedHit s f g 0 u v x := by
  intro hit
  have ok := hit.1
  rw [support,support_margin_iff] at ok
  linarith [ok.1,(abs_le.mp observed).2]
end Absolute

section Recovery
variable {V : Type} [MetricSpace V] {ids : Finset ℕ} {cache : ℕ → V} {r : ℝ} {i : ℕ}
def sustainedCandidates (ids : Finset ℕ) (cache : ℕ → V) (radius : ℕ → ℝ)
    (z : V) : Finset ℕ :=
  ids.filter fun i => dist z (cache i) ≤ radius i
def recoveryNearest (ids : Finset ℕ) (cache : ℕ → V) (z : V) :=
  ids.filter fun k => ∀ j ∈ ids, j ≠ k → dist z (cache k) < dist z (cache j)

/-- A common radius can certify the strict nearest candidate even when
    the deciding reader has no access to any latent error budget. -/
theorem recovery_nearest {z : V}
    (sole : sustainedCandidates ids cache (fun _ => r) z = {i}) :
    recoveryNearest ids cache z = {i} := by
  classical
  have inside : i ∈ sustainedCandidates ids cache (fun _ => r) z := by simp [sole]
  obtain ⟨hi,near⟩ := Finset.mem_filter.mp inside
  have best (j : ℕ) (hj : j ∈ ids) (ne : j ≠ i) : dist z (cache i) < dist z (cache j) := by
    by_contra! closer
    have shared : j ∈ sustainedCandidates ids cache (fun _ => r) z :=
      Finset.mem_filter.mpr ⟨hj,closer.trans near⟩
    rw [sole] at shared
    exact ne (Finset.mem_singleton.mp shared)
  ext k
  rw [recoveryNearest,Finset.mem_filter,Finset.mem_singleton]
  constructor
  · rintro ⟨hk,win⟩
    by_contra ne
    exact (best k hk ne).not_ge (win i hi (Ne.symm ne)).le
  · rintro rfl
    exact ⟨hi,best⟩
end Recovery

section Support
/-- A candidate with no absolute support fails regardless of both relative leads.
Strict separation excludes ties even when the best score meets the floor. -/
def admissible {X : Type} (f g level : X → ℝ) (u v floor : ℝ) (x : X) :=
  bothHit f g u v x ∧ floor ≤ level x ∧ ∀ y, y ≠ x → level y < level x

theorem absolute_or_tie_veto {X : Type} (f g level : X → ℝ) (u v floor : ℝ) (x : X)
    (veto : level x < floor ∨ ∃ y, y ≠ x ∧ level x ≤ level y) :
    ¬ admissible f g level u v floor x := by
  rintro ⟨_,hit,unique⟩
  rcases veto with low | ⟨y,ne,h⟩
  · exact low.not_ge hit
  · exact (unique y ne).not_ge h

theorem supported_recovery {X : Type} {f g level : X → ℝ} {u v floor : ℝ} {x : X}
    (hits : bothHit f g u v x) (lit : floor ≤ level x)
    (gap : ∀ y, y ≠ x → level y < level x) :
    ∀ y, admissible f g level u v floor y ↔ y = x := by
  intro y
  constructor
  · intro h
    by_contra ne
    exact (gap y ne).not_ge (h.2.2 x (Ne.symm ne)).le
  · rintro rfl
    exact ⟨hits,lit,gap⟩
end Support

end

open Foundation.Meta

def node_unit_norm : NodeMeta :=
  { decl := ``unit_norm, rung := 0, kind := .proven, root := .mathematics,
    title := "A nonzero direction normalizes to unit length",
    paper := "DirectedResponseGeometry.lean" }

def node_orth : NodeMeta :=
  { decl := ``orth, rung := 0, kind := .proven, root := .mathematics,
    title := "Tangent response is orthogonal to its unit base",
    paper := "DirectedResponseGeometry.lean" }

def node_unit_scale : NodeMeta :=
  { decl := ``unit_scale, rung := 0, kind := .proven, root := .mathematics,
    title := "Positive scaling preserves the normalized direction",
    paper := "DirectedResponseGeometry.lean" }

def node_plane_zero : NodeMeta :=
  { decl := ``plane_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "The probe lies in its anchor and response plane",
    paper := "DirectedResponseGeometry.lean" }

def node_anchor_component : NodeMeta :=
  { decl := ``anchor_component, rung := 0, kind := .proven, root := .mathematics,
    title := "Removing the direct tangent response recovers the illuminated anchor component",
    paper := "DirectedResponseGeometry.lean" }

def node_recover_anchor : NodeMeta :=
  { decl := ``recover_anchor, rung := 0, kind := .proven, root := .mathematics,
    title := "A known positively illuminated probe recovers the unit anchor",
    paper := "DirectedResponseGeometry.lean" }

def node_lateral_erases_direct : NodeMeta :=
  { decl := ``lateral_erases_direct, rung := 0, kind := .proven, root := .mathematics,
    title := "Lateral projection erases the direct onset response",
    paper := "DirectedResponseGeometry.lean" }

def node_anchor_stability : NodeMeta :=
  { decl := ``anchor_stability, rung := 0, kind := .proven, root := .mathematics,
    title := "The observable projected norm bounds anchor conditioning",
    paper := "DirectedResponseGeometry.lean" }

def node_probe_overlap : NodeMeta :=
  { decl := ``probe_overlap, rung := 0, kind := .proven, root := .mathematics,
    title := "Closed observation balls overlap exactly at the combined radius",
    paper := "DirectedResponseGeometry.lean" }

def node_probe_no_decision : NodeMeta :=
  { decl := ``probe_no_decision, rung := 0, kind := .proven, root := .mathematics,
    title := "Overlapping quiet observations obstruct guaranteed identification",
    paper := "DirectedResponseGeometry.lean" }

def node_probe_resolution_iff : NodeMeta :=
  { decl := ``probe_resolution_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A contrast separates two quiet aliases exactly above the joint error",
    paper := "DirectedResponseGeometry.lean" }

def node_directed_exists : NodeMeta :=
  { decl := ``directed_exists, rung := 0, kind := .proven, root := .mathematics,
    title := "A nonempty finite probe menu admits a maximizer",
    paper := "DirectedResponseGeometry.lean" }

def node_directed_rebase : NodeMeta :=
  { decl := ``directed_rebase, rung := 0, kind := .proven, root := .mathematics,
    title := "Orthogonal rebasing preserves the full maximizer set",
    paper := "DirectedResponseGeometry.lean" }

def node_directed_resolution : NodeMeta :=
  { decl := ``directed_resolution, rung := 0, kind := .proven, root := .mathematics,
    title := "An exact maximizing probe resolves whenever any available probe does",
    paper := "DirectedResponseGeometry.lean" }

def node_directed_cache_bound : NodeMeta :=
  { decl := ``directed_cache_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Two template errors bound the lost contrast margin",
    paper := "DirectedResponseGeometry.lean" }

def node_directed_certified : NodeMeta :=
  { decl := ``directed_certified, rung := 0, kind := .proven, root := .mathematics,
    title := "A positive conservative optimum certifies separation for measured templates",
    paper := "DirectedResponseGeometry.lean" }

def node_channel_safe_iff : NodeMeta :=
  { decl := ``channel_safe_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A single channel is safe exactly above its attained false peak",
    paper := "DirectedResponseGeometry.lean" }

def node_corroboration_iff : NodeMeta :=
  { decl := ``corroboration_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Corroboration excludes precisely negatives missing at least one threshold",
    paper := "DirectedResponseGeometry.lean" }

def node_corroboration_frontier : NodeMeta :=
  { decl := ``corroboration_frontier, rung := 0, kind := .proven, root := .mathematics,
    title := "Two thresholds can both drop below their peaks exactly without a shared maximizer",
    paper := "DirectedResponseGeometry.lean" }

def node_both_drop_iff : NodeMeta :=
  { decl := ``both_drop_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A common drop is tested by the larger channel deficit",
    paper := "DirectedResponseGeometry.lean" }

def node_corroboration_gap : NodeMeta :=
  { decl := ``corroboration_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "A finite negative panel admits a joint margin under peak separation",
    paper := "DirectedResponseGeometry.lean" }

def node_corroboration_recovery : NodeMeta :=
  { decl := ``corroboration_recovery, rung := 0, kind := .proven, root := .mathematics,
    title := "Positive examples above the joint cut are recovered",
    paper := "DirectedResponseGeometry.lean" }

def node_corroboration_robust : NodeMeta :=
  { decl := ``corroboration_robust, rung := 0, kind := .proven, root := .mathematics,
    title := "Channel margins survive bounded score errors",
    paper := "DirectedResponseGeometry.lean" }

def node_channel_union_iff : NodeMeta :=
  { decl := ``channel_union_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Union safety requires both individual safety guarantees",
    paper := "DirectedResponseGeometry.lean" }

def node_support_margin_iff : NodeMeta :=
  { decl := ``support_margin_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The smaller slack combines an absolute floor and a template radius",
    paper := "DirectedResponseGeometry.lean" }

def node_support_margin_error : NodeMeta :=
  { decl := ``support_margin_error, rung := 0, kind := .proven, root := .mathematics,
    title := "A common perturbation bound controls the combined slack",
    paper := "DirectedResponseGeometry.lean" }

def node_block_compose : NodeMeta :=
  { decl := ``block_compose, rung := 0, kind := .proven, root := .mathematics,
    title := "Chronological affine blocks compose by their decay and innovation",
    paper := "DirectedResponseGeometry.lean" }

def node_block_gap : NodeMeta :=
  { decl := ``block_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "A silent interval discounts the stored state",
    paper := "DirectedResponseGeometry.lean" }

def node_block_covariant : NodeMeta :=
  { decl := ``block_covariant, rung := 0, kind := .proven, root := .mathematics,
    title := "Affine block execution commutes with orthogonal frame changes",
    paper := "DirectedResponseGeometry.lean" }

def node_block_swap : NodeMeta :=
  { decl := ``block_swap, rung := 0, kind := .proven, root := .mathematics,
    title := "Swapping adjacent blocks gives a state independent difference",
    paper := "DirectedResponseGeometry.lean" }

def node_block_context : NodeMeta :=
  { decl := ``block_context, rung := 0, kind := .proven, root := .mathematics,
    title := "An intervening block and suffix transform the swap difference exactly",
    paper := "DirectedResponseGeometry.lean" }

def node_block_equal_span : NodeMeta :=
  { decl := ``block_equal_span, rung := 0, kind := .proven, root := .mathematics,
    title := "Equal decay removes the middle innovation and exposes the suffix discount",
    paper := "DirectedResponseGeometry.lean" }

def node_block_collision : NodeMeta :=
  { decl := ``block_collision, rung := 0, kind := .proven, root := .mathematics,
    title := "A shared fixed point can hide a change of order",
    paper := "DirectedResponseGeometry.lean" }

def node_block_robust : NodeMeta :=
  { decl := ``block_robust, rung := 0, kind := .proven, root := .mathematics,
    title := "A strict prediction gap separates intact and moved observations",
    paper := "DirectedResponseGeometry.lean" }

def node_joint_of_corners : NodeMeta :=
  { decl := ``joint_of_corners, rung := 0, kind := .proven, root := .mathematics,
    title := "Worst positive and negative corners suffice for robust corroboration",
    paper := "DirectedResponseGeometry.lean" }

def node_joint_box_iff : NodeMeta :=
  { decl := ``joint_box_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Closed error boxes give necessary and sufficient threshold bounds",
    paper := "DirectedResponseGeometry.lean" }

def node_joint_at_minima : NodeMeta :=
  { decl := ``joint_at_minima, rung := 0, kind := .proven, root := .mathematics,
    title := "The two positive minima determine the largest robust thresholds",
    paper := "DirectedResponseGeometry.lean" }

def node_joint_feasible_iff : NodeMeta :=
  { decl := ``joint_feasible_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Robust threshold feasibility reduces to the positive minima",
    paper := "DirectedResponseGeometry.lean" }

def node_joint_obstruction_iff : NodeMeta :=
  { decl := ``joint_obstruction_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A dominating negative corner obstructs every pair of cutoffs",
    paper := "DirectedResponseGeometry.lean" }

def node_supported_safe_iff : NodeMeta :=
  { decl := ``supported_safe_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Worst negative corners characterize absolute support safety",
    paper := "DirectedResponseGeometry.lean" }

def node_supported_box_iff : NodeMeta :=
  { decl := ``supported_box_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Three simultaneous score errors admit an exact corner criterion",
    paper := "DirectedResponseGeometry.lean" }

def node_supported_feasible_iff : NodeMeta :=
  { decl := ``supported_feasible_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The support and channel minima decide three axis feasibility",
    paper := "DirectedResponseGeometry.lean" }

def node_absolute_cold_veto : NodeMeta :=
  { decl := ``absolute_cold_veto, rung := 0, kind := .proven, root := .mathematics,
    title := "Insufficient absolute level vetoes even high relative leads",
    paper := "DirectedResponseGeometry.lean" }

def node_recovery_nearest : NodeMeta :=
  { decl := ``recovery_nearest, rung := 0, kind := .proven, root := .mathematics,
    title := "A unique common radius hit certifies strict nearest recovery",
    paper := "DirectedResponseGeometry.lean" }

def node_absolute_or_tie_veto : NodeMeta :=
  { decl := ``absolute_or_tie_veto, rung := 0, kind := .proven, root := .mathematics,
    title := "A weak absolute level or a tied rival prevents admission",
    paper := "DirectedResponseGeometry.lean" }

def node_supported_recovery : NodeMeta :=
  { decl := ``supported_recovery, rung := 0, kind := .proven, root := .mathematics,
    title := "Corroboration and a strict supported maximum identify a unique answer",
    paper := "DirectedResponseGeometry.lean" }

end Foundation.Rung0.DirectedResponseGeometry
