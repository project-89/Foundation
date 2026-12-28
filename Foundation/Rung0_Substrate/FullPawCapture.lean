import Foundation.Rung0_Substrate.PawPhaseCapture

/-!
# Temporary protection with four free paw phases

All four phase and strength increments are evaluated at the old state.
Use the real lift, step 1/16, weight mobility prefactor 1/8192 and r=8.
The same parameters apply to direct CLR, projection alone and projected
support. The first crossing uses the pendant relative to the core mean,
but every force uses the actual endpoints. The continuous balance is
separate from Euler and gives no credit for a change of objective.
-/

namespace Foundation.Rung0.FullPawCapture

open Foundation.Meta Foundation.Bessel JointCoherenceAscent Real Filter Set Topology
open PawConnectivityThreshold (Core scores)
open PawFiedlerRedistribution (V graph)
open MetricPawAscent (mean project total_zero projected_work pairing)

noncomputable section

structure Body where
  q : Core
  b : ℝ
  x : V

variable {s : Body} {k d : ℝ}

/-- Only the weight coordinates of the earlier spectral chart are used. -/
def chart (s : Body) : PawPhaseCapture.State := ⟨s.q,s.b,0⟩
def K (s : Body) := PawPhaseCapture.K (chart s)
def total (s : Body) := ∑ i, K s i
def M (s : Body) : V := fun i => R0 (K s i)
def torque (s : Body) : V := fun i => -phaseGrad graph s.x (K s) i
def move (s : Body) : V := fun i => s.x i + torque s i/16
def center (x : V) := (∑ i, x i)/4
def lag (x : V) := x 3-(x 0+x 1+x 2)/3
def angle (s : Body) := s.x 3-s.x 2
def G (μ : ℝ) (s : Body) : V := fun i =>
  cos (bondDiff graph s.x i) - clrCostSlope 8 (K s i) + μ*scores s.q s.b i
def field (μ : ℝ) (s : Body) := project (M s) (G μ s)
def localDrift (s : Body) : V := fun i => Spine.clr 1 (8:ℝ)⁻¹ (bondDiff graph s.x i) (K s i)
def shifted (s : Body) (c : ℝ) : Body := {s with x := fun i => s.x i+c}

theorem covariance (s : Body) (c μ : ℝ) :
    torque (shifted s c) = torque s ∧ field μ (shifted s c) = field μ s ∧
    localDrift (shifted s c) = localDrift s ∧ move (shifted s c) = fun i => move s i+c := by
  have e (i) : bondDiff graph (shifted s c).x i = bondDiff graph s.x i := by
    simp [shifted,bondDiff]
  have a : torque (shifted s c) = torque s := by
    funext i
    simp only [torque,phaseGrad,e]
    rfl
  refine ⟨a,?_,?_,?_⟩
  · have z : G μ (shifted s c) = G μ s := by
      funext i; rw [G,G,e]; rfl
    rw [field,field,z]; rfl
  · funext i; rw [localDrift,localDrift,e]; rfl
  · funext i
    rw [move,a,move]
    change s.x i+c+_ = _
    ring

theorem zero_torque (s : Body) : ∑ i, torque s i = 0 := by
  have a := sum_mul_phaseGrad graph s.x (fun _ => 1) (K s)
  simp at a
  simp [torque,Finset.sum_neg_distrib,a]

theorem mean_preserved (s : Body) : center (move s) = center s.x := by
  simp only [center,move,Finset.sum_add_distrib,← Finset.sum_div,zero_torque,zero_div,add_zero]

/-- Full pairwise torques, including the reaction on the hub. -/
theorem equations (s : Body) :
    torque s =
    ![s.q.a*sin (s.x 1-s.x 0)+s.q.u*sin (s.x 2-s.x 0),
      s.q.a*sin (s.x 0-s.x 1)+s.q.v*sin (s.x 2-s.x 1),
      s.q.u*sin (s.x 0-s.x 2)+s.q.v*sin (s.x 1-s.x 2)+s.b*sin (angle s),
      s.b*sin (s.x 2-s.x 3)] := by
  have e (x y : ℝ) : sin (y-x) = -sin (x-y) := by rw [← sin_neg,neg_sub]
  funext i
  fin_cases i <;>
    simp [torque,phaseGrad,K,chart,PawPhaseCapture.K,Fin.sum_univ_four,bondDiff,graph,
      Matrix.cons_val_two,Matrix.cons_val_three,angle,e (s.x 0) (s.x 1),e (s.x 0) (s.x 2),
      e (s.x 1) (s.x 2),e (s.x 2) (s.x 3)] <;> ring

theorem recoil (s : Body) :
    lag (move s) = lag s.x-s.b*sin (angle s)/12 := by
  have a := zero_torque s
  rw [Fin.sum_univ_four] at a
  have b : torque s 3 = -(s.b*sin (angle s)) := by
    rw [equations]
    change s.b*sin (s.x 2-s.x 3) = _
    rw [angle,← neg_sub (s.x 3) (s.x 2),sin_neg,mul_neg]
  unfold lag move
  linarith only [a,b]

private lemma kpos (hb : 0 < s.b) (i : Fin 4) : 0 < K s i := by
  fin_cases i <;> first | exact s.q.ha | exact s.q.hu | exact s.q.hv | exact hb

private lemma mp (hb : 0 < s.b) (i : Fin 4) : 0 < M s i :=
  (R0_pos_lt_self _ (kpos hb i)).1

theorem native (hb : 0 < s.b) (i : Fin 4) : localDrift s i = M s i*G 0 s i := by
  have a := mp hb i
  unfold M at a
  unfold localDrift Spine.clr M G clrCostSlope
  field_simp
  ring

theorem budget (hb : 0 < s.b) (μ : ℝ) : ∑ i, field μ s i = 0 :=
  total_zero (mp hb) _

/-! ## Differential with the independently moving core -/

def capital (μ : ℝ) (s : Body) :=
  freeCapital graph 8 s.x (K s) + μ*PawPhaseCapture.gap (chart s)
def power (μ : ℝ) (s : Body) :=
  (∑ i, torque s i ^ 2) + (∑ i, M s i*(G μ s i-mean (M s) (G μ s))^2)/8192

variable {p : ℝ → Body} {τ : ℝ} {μ : ℝ}
def PhaseLaw (p : ℝ → Body) (τ : ℝ) :=
  ∀ i, HasDerivAt (fun t => (p t).x i) (torque (p τ) i) τ
def Rate (p : ℝ → Body) (v : V) (τ : ℝ) :=
  ∀ i, HasDerivAt (fun t => K (p t) i) (v i) τ

private lemma differential (μ : ℝ) (hw : ∀ᶠ t in 𝓝 τ, PawPhaseCapture.Window (chart (p t)))
    (dx : PhaseLaw p τ) {v : V} (dk : Rate p v τ) :
    HasDerivAt (fun t => capital μ (p t))
      ((∑ i, torque (p τ) i^2) + pairing (G μ (p τ)) v) τ := by
  have hb : 0 < (p τ).b := hw.self_of_nhds.bridge
  have grad (i) : HasDerivAt (fun t => bondDiff graph (p t).x i)
      (torque (p τ) (graph.src i)-torque (p τ) (graph.dst i)) τ :=
    (dx (graph.src i)).sub (dx (graph.dst i))
  have a := HasDerivAt.sum (u := Finset.univ) (fun i _ => (dk i).mul (grad i).cos)
  have c := HasDerivAt.sum (u := Finset.univ) (fun i _ =>
    (clrCost_hasDerivAt 8 _ (kpos hb i)).comp τ (dk i))
  have z := PawPhaseCapture.moving_gap (p := fun t => chart (p t)) (v := v) hw dk
  have e := (a.sub c).add (z.const_mul μ)
  have eq : (∑ i, torque (p τ) i^2) =
      -∑ i, K (p τ) i * sin (bondDiff graph (p τ).x i) *
        (torque (p τ) (graph.src i)-torque (p τ) (graph.dst i)) := by
    rw [← sum_mul_phaseGrad,← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => by unfold torque; ring
  refine e.congr_deriv ?_
  unfold pairing G
  rw [eq,← Finset.sum_neg_distrib,Finset.mul_sum,← Finset.sum_sub_distrib,
    ← Finset.sum_add_distrib,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [chart]
  ring

theorem joint_ascent (hw : ∀ᶠ t in 𝓝 τ, PawPhaseCapture.Window (chart (p t)))
    (dx : PhaseLaw p τ) (dk : Rate p (fun i => field μ (p τ) i/8192) τ) :
    HasDerivAt (fun t => center (p t).x) 0 τ ∧
    HasDerivAt (fun t => total (p t)) 0 τ ∧
    HasDerivAt (fun t => capital μ (p t)) (power μ (p τ)) τ ∧
    0 ≤ deriv (fun t => capital μ (p t)) τ := by
  have hb : 0 < (p τ).b := hw.self_of_nhds.bridge
  have a := (HasDerivAt.sum (u := Finset.univ) fun i _ => dx i).div_const 4
  rw [zero_torque,zero_div] at a
  have b := HasDerivAt.sum (u := Finset.univ) fun i _ => dk i
  rw [← Finset.sum_div,budget hb,zero_div] at b
  have e := differential μ hw dx dk
  have f : pairing (G μ (p τ)) (fun i => field μ (p τ) i/8192) =
      pairing (G μ (p τ)) (field μ (p τ))/8192 := by
    rw [pairing,pairing,Finset.sum_div]
    exact Finset.sum_congr rfl fun _ _ => by ring
  rw [f,field,projected_work (mp hb)] at e
  refine ⟨a,b,e,?_⟩
  rw [e.deriv]
  exact add_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (div_nonneg (Finset.sum_nonneg fun i _ => mul_nonneg (mp hb i).le (sq_nonneg _)) (by norm_num))


/-! ## A common share of the hub at every phase update -/

def CoreBand (x : V) (l u : ℝ) :=
  x 0 ∈ Icc l u ∧ x 1 ∈ Icc l u ∧ x 2 ∈ Icc l u
def Close (x : V) (b : ℝ) := ∃ l u, CoreBand x l u ∧ u-l ≤ b
def Band (x : V) (l u : ℝ) := ∀ i, x i ∈ Icc l u

variable {l u y z : ℝ}

private lemma sine (a : 0 ≤ d) (b : d ≤ π/2) : d/2 ≤ sin d := by
  have e : 1/2 ≤ 2/π := (le_div_iff₀ pi_pos).mpr (by linarith [pi_lt_four])
  linarith [mul_le_mul_of_nonneg_right e a,mul_le_sin a b]

private lemma edge (hy : y ∈ Icc l u) (hz : z ∈ Icc l u) (span : u-l ≤ 1)
    (hk : k ∈ Icc (0:ℝ) 4) {c : ℝ} (q : c ∈ Icc (0:ℝ) (k/2)) :
    c*(z-l)-4*(y-l) ≤ k*sin (z-y) ∧ k*sin (z-y) ≤ 4*(u-y)-c*(u-z) := by
  have a : k ≤ 4 := hk.2
  have b : c ≤ 4 := by linarith [q.2]
  have left := mul_le_mul_of_nonneg_right b (sub_nonneg.mpr hy.1)
  have right := mul_le_mul_of_nonneg_right b (sub_nonneg.mpr hy.2)
  by_cases h : y ≤ z
  · have t := sine (sub_nonneg.mpr h) (by linarith [hz.2,hy.1,pi_gt_three])
    have p := mul_le_mul q.2 t (by linarith) (by linarith [hk.1])
    have m := mul_le_mul a (sin_le (sub_nonneg.mpr h))
      (by linarith) (by norm_num)
    exact ⟨by linarith,by linarith [mul_le_mul_of_nonneg_right b (sub_nonneg.mpr hz.2)]⟩
  · have t := sine (sub_nonneg.mpr (le_of_not_ge h)) (by linarith [hy.2,hz.1,pi_gt_three])
    have p := mul_le_mul q.2 t (by linarith) (by linarith [hk.1])
    have m := mul_le_mul a (sin_le (sub_nonneg.mpr (le_of_not_ge h)))
      (by linarith) (by norm_num)
    rw [← neg_sub y z,sin_neg]
    exact ⟨by linarith [mul_le_mul_of_nonneg_right b (sub_nonneg.mpr hz.1)],by linarith⟩

def L (s : Body) (l c : ℝ) := l+c*(s.x 2-l)/16
def U (s : Body) (u c : ℝ) := u-c*(u-s.x 2)/16

private lemma clique_update (b : CoreBand s.x l u) (span : u-l ≤ 1)
    (a : s.q.a ≤ 4) (x : s.q.u ≤ 4) (y : s.q.v ≤ 4)
    {c : ℝ} (hc : 0 ≤ c) (cx : c ≤ s.q.u/2) (cy : c ≤ s.q.v/2) :
    move s 0 ∈ Icc (L s l c) (U s u c) ∧ move s 1 ∈ Icc (L s l c) (U s u c) ∧
    move s 2 - s.b*sin (angle s)/16 ∈ Icc (l+8*(s.x 2-l)/16) (u-8*(u-s.x 2)/16) := by
  obtain ⟨i,j,k⟩ := b
  have zero (w : ℝ) (p : 0 < w) : (0:ℝ) ∈ Icc (0:ℝ) (w/2) := ⟨le_rfl,by linarith⟩
  have e := edge i j span ⟨s.q.ha.le,a⟩ (zero _ s.q.ha)
  have f := edge j i span ⟨s.q.ha.le,a⟩ (zero _ s.q.ha)
  have g := edge i k span ⟨s.q.hu.le,x⟩ ⟨hc,cx⟩
  have h := edge j k span ⟨s.q.hv.le,y⟩ ⟨hc,cy⟩
  have t := edge k i span ⟨s.q.hu.le,x⟩ (zero _ s.q.hu)
  have w := edge k j span ⟨s.q.hv.le,y⟩ (zero _ s.q.hv)
  simp only [move,equations,L,U,mem_Icc]
  change ( _ ≤ s.x 0 + (s.q.a*sin (s.x 1-s.x 0)+s.q.u*sin (s.x 2-s.x 0))/16 ∧
    s.x 0 + (s.q.a*sin (s.x 1-s.x 0)+s.q.u*sin (s.x 2-s.x 0))/16 ≤ _) ∧
    (_ ≤ s.x 1 + (s.q.a*sin (s.x 0-s.x 1)+s.q.v*sin (s.x 2-s.x 1))/16 ∧
    s.x 1 + (s.q.a*sin (s.x 0-s.x 1)+s.q.v*sin (s.x 2-s.x 1))/16 ≤ _) ∧
    (_ ≤ s.x 2 + (s.q.u*sin (s.x 0-s.x 2)+s.q.v*sin (s.x 1-s.x 2)+s.b*sin (angle s))/16 - _ ∧
    s.x 2 + (s.q.u*sin (s.x 0-s.x 2)+s.q.v*sin (s.x 1-s.x 2)+s.b*sin (angle s))/16 - _ ≤ _)
  refine ⟨⟨?_,?_⟩,⟨?_,?_⟩,⟨?_,?_⟩⟩
  · linarith only [e.1,g.1,i.1]
  · linarith only [e.2,g.2,i.2]
  · linarith only [f.1,h.1,j.1]
  · linarith only [f.2,h.2,j.2]
  · linarith only [t.1,w.1]
  · linarith only [t.2,w.2]

def Sound (s : Body) := ∀ i, K s i ∈ Ioc (0:ℝ) 4

private lemma narrow (b : Band s.x l u) (span : u-l ≤ 1) (h : Sound s)
    {c : ℝ} (hc : 0 ≤ c) (low : ∀ i, c ≤ K s i/2) :
    Band (move s) (L s l c) (U s u c) := by
  have d : s.b ∈ Ioc (0:ℝ) 4 := h 3
  obtain ⟨a,x,y⟩ := clique_update (s := s) ⟨b 0,b 1,b 2⟩ span
    (h 0).2 (h 1).2 (h 2).2 hc (low 1) (low 2)
  have w := edge (b 2) (b 3) span ⟨d.1.le,d.2⟩ ⟨le_rfl,half_pos d.1 |>.le⟩
  have z := edge (b 3) (b 2) span ⟨d.1.le,d.2⟩ ⟨hc,show c ≤ s.b/2 from low 3⟩
  have cp : c ≤ 4 := by linarith [show c ≤ s.b/2 from low 3,d.2]
  intro i
  fin_cases i
  · exact a
  · exact x
  · change move s 2 ∈ _
    change 0*(s.x 3-l)-4*(s.x 2-l) ≤ s.b*sin (angle s) ∧
      s.b*sin (angle s) ≤ 4*(u-s.x 2)-0*(u-s.x 3) at w
    rw [mem_Icc,L,U]
    exact ⟨by linarith only [y.1,w.1,mul_le_mul_of_nonneg_right cp (sub_nonneg.mpr (b 2).1)],
      by linarith only [y.2,w.2,mul_le_mul_of_nonneg_right cp (sub_nonneg.mpr (b 2).2)]⟩
  · change move s 3 ∈ _
    have e : move s 3 = s.x 3 + s.b*sin (s.x 2-s.x 3)/16 := by rw [move,equations]; rfl
    rw [e,mem_Icc,L,U]
    exact ⟨by linarith only [z.1,(b 3).1],by linarith only [z.2,(b 3).2]⟩


/-! ## The simultaneous step and the moving window -/

/-- None selects pure local CLR. Some μ applies full budget projection. -/
def drift (m : Option ℝ) (s : Body) : V :=
  match m with
  | none => localDrift s
  | some μ => field μ s

def trial (m : Option ℝ) (s : Body) : V := fun i => K s i+drift m s i/131072

/-- The fallback only makes the map total outside its physical domain.
All uses below prove that the candidate core stays strictly positive. -/
def step (m : Option ℝ) (s : Body) : Body :=
  let k := trial m s
  if h : 0 < k 0 ∧ 0 < k 1 ∧ 0 < k 2 then
    ⟨⟨k 0,k 1,k 2,h.1,h.2.1,h.2.2⟩,k 3,move s⟩
  else s

variable {m : Option ℝ}

private lemma accepted (h : ∀ i : Fin 4, i ≠ 3 → 0 < trial m s i) :
    K (step m s) = trial m s ∧ (step m s).x = move s ∧ (step m s).b = trial m s 3 := by
  simp only [step,dif_pos (show 0 < trial m s 0 ∧ 0 < trial m s 1 ∧ 0 < trial m s 2 from
    ⟨h 0 (by decide),h 1 (by decide),h 2 (by decide)⟩)]
  exact ⟨by funext i; fin_cases i <;> rfl,by trivial,by trivial⟩

def path (m : Option ℝ) (s : Body) : ℕ → Body
  | 0 => s
  | n+1 => step m (path m s n)

theorem fixed_budget (hb : 0 < s.b) (μ : ℝ) :
    ∑ i, trial (some μ) s i = total s := by
  simp only [trial,drift,Finset.sum_add_distrib,← Finset.sum_div,budget hb,zero_div,add_zero,total]

def lower (s : Body) := 3+lag s.x/128
def upper (s : Body) := 4-lag s.x/128

structure Window (s : Body) : Prop where
  delta : lag s.x ∈ Icc (0:ℝ) (π-1/3)
  pos : 0 < s.b
  room : s.b+lag s.x/512 ≤ 1/100
  core : ∀ i : Fin 4, i ≠ 3 → K s i ∈ Icc (lower s) (upper s)
  tight : Close s.x s.b

private lemma Window.tiny (h : Window s) : s.b ≤ 1/100 := by linarith [h.room,h.delta.1]

private lemma Window.strong (h : Window s) (i : Fin 4) (hi : i ≠ 3) :
    K s i ∈ DirectionalCapture.Str := by
  obtain ⟨a,b⟩ := h.core i hi
  unfold lower at a
  unfold upper at b
  exact ⟨by linarith [h.delta.1],by linarith [h.delta.1]⟩

private lemma Window.spectral (h : Window s) : PawPhaseCapture.Window (chart s) := by
  refine ⟨⟨le_rfl,show (0:ℝ) ≤ π-1/4 by linarith [pi_gt_three]⟩,h.pos,?_,?_⟩
  · change s.b+0/512 ≤ 1/100; linarith [h.tiny]
  · intro i hi
    change K s i ∈ Icc (3+0/256) (4-0/256)
    simpa [DirectionalCapture.Str] using h.strong i hi

private lemma lag_error (h : Window s) : lag s.x-s.b ≤ angle s ∧ angle s ≤ lag s.x+s.b := by
  obtain ⟨l,u,⟨i,j,k⟩,a⟩ := h.tight
  unfold lag angle
  constructor <;> linarith [i.1,i.2,j.1,j.2,k.1,k.2]

theorem turning (h : Window s) (active : 1/3 ≤ lag s.x) :
    1/8 ≤ sin (angle s) ∧ lag s.x-s.b/12 ≤ lag (move s) ∧
    lag (move s) ≤ lag s.x-s.b/96 := by
  have e := lag_error h
  have i : 1/4 ≤ angle s := by linarith [h.tiny,e.1]
  have j : angle s ≤ π-1/4 := by linarith [h.tiny,e.2,h.delta.2]
  have a : 1/8 ≤ sin (angle s) := by
    by_cases p : angle s ≤ π/2
    · linarith [sine (by linarith : 0 ≤ angle s) p]
    · rw [← sin_pi_sub]
      linarith [sine (d := π-angle s) (by linarith) (by linarith)]
  rw [recoil]
  exact ⟨a,by linarith [mul_le_mul_of_nonneg_left (sin_le_one (angle s)) h.pos.le],
    by linarith [mul_le_mul_of_nonneg_left a h.pos.le]⟩

theorem recoil_absorbed (h : Window s) (active : 1/3 ≤ lag s.x) :
    Close (move s) (31/32*s.b) := by
  obtain ⟨l,u,r,t⟩ := h.tight
  have a : s.q.a ∈ DirectionalCapture.Str := h.strong 0 (by decide)
  have i : s.q.u ∈ DirectionalCapture.Str := h.strong 1 (by decide)
  have j : s.q.v ∈ DirectionalCapture.Str := h.strong 2 (by decide)
  obtain ⟨x,y,z⟩ := clique_update (s := s) r (by linarith [h.tiny]) a.2 i.2 j.2
    (by norm_num : (0:ℝ) ≤ 3/2) (by linarith [i.1]) (by linarith [j.1])
  have lo := mul_le_mul_of_nonneg_left (turning h active).1 h.pos.le
  have hi := mul_le_mul_of_nonneg_left (sin_le_one (angle s)) h.pos.le
  refine ⟨L s l (3/2),U s u (3/2)+s.b/16,⟨⟨x.1,by linarith [x.2,h.pos]⟩,
    ⟨y.1,by linarith [y.2,h.pos]⟩,?_,?_⟩,?_⟩
  · unfold L; linarith only [r.2.2.1,z.1,lo,h.pos]
  · unfold U; linarith only [r.2.2.2,z.2,hi]
  · unfold L U; linarith only [t]


/-! ## The actual internal alignment losses enter the weight bounds -/

open PawPhaseCapture (base)
open PawConnectivityThreshold (costForce)
variable {x : ℝ}

private lemma small_ratio (hk : k ∈ Ioc (0:ℝ) 1) :
    3*k/8 ≤ R0 k ∧ R0 k ≤ k/2 := by
  have lo : 3/8 < R0 1 := by nlinarith [scha_sharp 1 zero_lt_one,(R0_pos_lt_self 1 zero_lt_one).1]
  have m : R0 1/1 ≤ R0 k/k := gS1_strictAnti.antitoneOn hk.1 (by norm_num) hk.2
  rw [le_div_iff₀ hk.1] at m
  exact ⟨by nlinarith [hk.1],(SettledLattice.R0_lt_half hk.1).le⟩

private lemma base_band (h : k ∈ DirectionalCapture.Str) :
    base k ∈ Icc (-1/4:ℝ) (1/4) := by
  obtain ⟨a,c,_⟩ := DirectionalCapture.strong_bounds h
  have r : 0 < 8*R0 k := by linarith
  have l : 3/4 ≤ clrCostSlope 8 k := (le_div_iff₀ r).mpr (by linarith [h.1])
  have u : clrCostSlope 8 k ≤ 5/4 := (div_le_iff₀ r).mpr (by linarith [h.2])
  rw [base,costForce,cos_zero]
  exact ⟨by linarith,by linarith⟩

private lemma base_anti {y : ℝ} (hx : 0 < x) (h : x ≤ y) : base y ≤ base x :=
  sub_le_sub_left ((SettledLattice.clrCostSlope_strictMonoOn (by norm_num : (0:ℝ) < 8)).monotoneOn
    hx (hx.trans_le h) h) _

private lemma compare {y : ℝ} (hx : 0 < x) (h : x ≤ y) :
    R0 y*(base x-base y) ≤ (y-x)/4 ∧ R0 x*(base x-base y) ≤ (y-x)/4 := by
  have hy := hx.trans_le h
  have m := R0_strictMonoOn.monotoneOn (show x ∈ Ici 0 from hx.le)
    (show y ∈ Ici 0 from hy.le) h
  have a := (R0_pos_lt_self _ hx).1
  have c := (R0_pos_lt_self _ hy).1
  have t : R0 y*(base x-base y) ≤ (y-x)/4 := by
    unfold base costForce clrCostSlope
    field_simp
    nlinarith [mul_le_mul_of_nonneg_left m hx.le]
  exact ⟨t,(mul_le_mul_of_nonneg_right m (sub_nonneg.mpr (base_anti hx h))).trans t⟩


def reward (m : Option ℝ) := m.getD 0
def price (m : Option ℝ) (s : Body) :=
  match m with
  | none => 0
  | some μ => mean (M s) (G μ s)

private lemma drift_eq (hb : 0 < s.b) (m : Option ℝ) (i : Fin 4) :
    drift m s i = M s i * (G (reward m) s i - price m s) := by
  cases m with
  | none => simp [drift,native hb,reward,price]
  | some μ => rfl

private lemma margins (h : Window s) :
    lower s ∈ DirectionalCapture.Str ∧ upper s ∈ DirectionalCapture.Str ∧
    0 ≤ base (lower s) ∧ base (upper s) ≤ 0 := by
  have a : lower s ∈ DirectionalCapture.Str := by
    unfold lower
    exact ⟨by linarith [h.delta.1],by linarith [h.delta.2,pi_lt_four]⟩
  have c : upper s ∈ DirectionalCapture.Str := by
    unfold upper
    exact ⟨by linarith [h.delta.2,pi_lt_four],by linarith [h.delta.1]⟩
  have b := (DirectionalCapture.strong_bounds a).1
  have d := (DirectionalCapture.strong_bounds c).1
  have e := R0_strictMonoOn.monotoneOn (show upper s ∈ Ici 0 from by
    change 0 ≤ upper s; linarith [c.1]) (show (4:ℝ) ∈ Ici 0 by norm_num) c.2
  have z : R0 4 ≤ 9/10 := by nlinarith [R0_deriv_pos 4 (by norm_num)]
  refine ⟨a,c,?_,?_⟩
  · rw [base,costForce,cos_zero,sub_nonneg,clrCostSlope,
      div_le_iff₀ (by linarith : 0 < 8*R0 (lower s))]
    unfold lower at b ⊢
    linarith [h.delta.2,pi_lt_four]
  · rw [base,costForce,cos_zero,sub_nonpos,clrCostSlope,
      le_div_iff₀ (by linarith : 0 < 8*R0 (upper s))]
    unfold upper at e ⊢
    linarith [h.delta.2,pi_lt_four]

private lemma core_angle (h : Window s) (i : Fin 4) (hi : i ≠ 3) :
    |bondDiff graph s.x i| ≤ s.b := by
  obtain ⟨l,u,⟨a,c,d⟩,t⟩ := h.tight
  rw [abs_le]
  fin_cases i
  · change _ ≤ s.x 0-s.x 1 ∧ s.x 0-s.x 1 ≤ _
    constructor <;> linarith [a.1,a.2,c.1,c.2]
  · change _ ≤ s.x 0-s.x 2 ∧ s.x 0-s.x 2 ≤ _
    constructor <;> linarith [a.1,a.2,d.1,d.2]
  · change _ ≤ s.x 1-s.x 2 ∧ s.x 1-s.x 2 ≤ _
    constructor <;> linarith [c.1,c.2,d.1,d.2]
  · exact (hi rfl).elim

private lemma core_force (h : Window s) (r : μ ∈ Icc (0:ℝ) 2)
    (i : Fin 4) (hi : i ≠ 3) :
    base (K s i)-s.b ≤ G μ s i ∧ G μ s i ≤ base (K s i)+2*s.b := by
  have a := abs_le.mp (core_angle h i hi)
  have g : scores s.q s.b i ∈ Icc (0:ℝ) s.b := (PawPhaseCapture.spectral_box h.spectral).1 i hi
  have e : 1-s.b ≤ cos (bondDiff graph s.x i) := by
    nlinarith [one_sub_sq_div_two_le_cos (x := bondDiff graph s.x i),h.tiny,h.pos,
      mul_nonneg (sub_nonneg.mpr a.1) (sub_nonneg.mpr a.2)]
  simp only [G,base,costForce,cos_zero]
  exact ⟨by linarith [mul_nonneg r.1 g.1],
    by linarith [cos_le_one (bondDiff graph s.x i),mul_le_mul r.2 g.2 g.1 (by norm_num)]⟩

private lemma bridge_form (s : Body) (μ : ℝ) :
    G μ s 3 = cos (angle s)-clrCostSlope 8 s.b+μ*scores s.q s.b 3 := by
  change cos (s.x 2-s.x 3)-clrCostSlope 8 s.b+_ = _
  rw [angle,← neg_sub (s.x 3) (s.x 2),cos_neg]

private lemma bcost (h : Window s) : clrCostSlope 8 s.b ∈ Icc (1/2:ℝ) (2/3) := by
  have a := small_ratio (k := s.b) ⟨h.pos,by linarith [h.tiny]⟩
  have d : 0 < 8*R0 s.b := by linarith [a.1,h.pos]
  exact ⟨(le_div_iff₀ d).mpr (by linarith [a.2]),(div_le_iff₀ d).mpr (by linarith [a.1])⟩

private lemma bridge_force (h : Window s) (r : μ ∈ Icc (0:ℝ) 2) :
    G μ s 3 ∈ Icc (-2:ℝ) (19/6) := by
  have g : scores s.q s.b 3 ∈ Icc (6/5:ℝ) (4/3) :=
    (PawPhaseCapture.spectral_box h.spectral).2
  rw [bridge_form]
  have z : 0 ≤ scores s.q s.b 3 := by linarith [g.1]
  constructor
  · linarith [(bcost h).2,neg_one_le_cos (angle s),mul_nonneg r.1 z]
  · linarith [cos_le_one (angle s),(bcost h).1,mul_le_mul r.2 g.2 z (by norm_num)]

private lemma price_band (h : Window s) (r : reward m ∈ Icc (0:ℝ) 2) :
    base (upper s)-4*s.b ≤ price m s ∧ price m s ≤ base (lower s)+4*s.b := by
  obtain ⟨a,c,d,e⟩ := margins h
  cases m with
  | none =>
    change _ ≤ (0:ℝ) ∧ (0:ℝ) ≤ _
    constructor <;> linarith [h.pos]
  | some μ =>
    change μ ∈ Icc (0:ℝ) 2 at r
    have hp := mp h.pos
    have w := bridge_force h r
    have low (i : Fin 4) (hi : i ≠ 3) :
        M s i*(base (upper s)-s.b) ≤ M s i*G μ s i := by
      apply mul_le_mul_of_nonneg_left _ (hp i).le
      linarith only [base_anti (kpos h.pos i) (h.core i hi).2,(core_force h r i hi).1]
    have high (i : Fin 4) (hi : i ≠ 3) :
        M s i*G μ s i ≤ M s i*(base (lower s)+2*s.b) := by
      apply mul_le_mul_of_nonneg_left _ (hp i).le
      linarith only [base_anti (by linarith [a.1] : 0 < lower s) (h.core i hi).1,
        (core_force h r i hi).2]
    have vol (i : Fin 4) (hi : i ≠ 3) : 4/5 < M s i :=
      (DirectionalCapture.strong_bounds (h.strong i hi)).1
    have sum : 2 ≤ ∑ i, M s i := by
      rw [Fin.sum_univ_four]
      linarith [vol 0 (by decide),vol 1 (by decide),vol 2 (by decide),hp 3]
    have z := mul_le_mul_of_nonneg_left sum h.pos.le
    have b : M s 3 ≤ s.b/2 := (SettledLattice.R0_lt_half h.pos).le
    have y := mul_le_mul_of_nonneg_left
      (show base (upper s)-s.b-G μ s 3 ≤ 3 by linarith [h.pos,w.1]) (hp 3).le
    have x := mul_le_mul_of_nonneg_left
      (show G μ s 3-(base (lower s)+2*s.b) ≤ 4 by linarith [h.pos,w.2]) (hp 3).le
    have mass : 0 < ∑ i, M s i := by linarith
    rw [price,mean,le_div_iff₀ mass,div_le_iff₀ mass,Fin.sum_univ_four,Fin.sum_univ_four]
    rw [Fin.sum_univ_four] at z
    exact ⟨by linarith only [low 0 (by decide),low 1 (by decide),low 2 (by decide),y,z,b,h.pos],
      by linarith only [high 0 (by decide),high 1 (by decide),high 2 (by decide),x,z,b,h.pos]⟩


private lemma price_range (h : Window s) (r : reward m ∈ Icc (0:ℝ) 2) :
    price m s ∈ Icc (-3/10:ℝ) (3/10) :=
  ⟨by linarith [(price_band h r).1,(base_band (margins h).2.1).1,h.tiny],
    by linarith [(price_band h r).2,(base_band (margins h).1).2,h.tiny]⟩

private lemma speed_bounds (h : Window s) (r : reward m ∈ Icc (0:ℝ) 2) :
    -2*s.b ≤ drift m s 3 ∧ drift m s 3 ≤ 2*s.b := by
  have a := bridge_force h r
  have c := price_range h r
  have l : -4 ≤ G (reward m) s 3-price m s := by linarith [a.1,c.2]
  have u : G (reward m) s 3-price m s ≤ 4 := by linarith [a.2,c.1]
  have b : M s 3 ≤ s.b/2 := (SettledLattice.R0_lt_half h.pos).le
  rw [drift_eq h.pos]
  exact ⟨by linarith [mul_le_mul_of_nonneg_left l (mp h.pos 3).le],
    by linarith [mul_le_mul_of_nonneg_left u (mp h.pos 3).le]⟩

theorem supported_growth (h : Window s) : s.b/10 ≤ drift (some 2) s 3 := by
  have g : 6/5 ≤ scores s.q s.b 3 := (PawPhaseCapture.spectral_box h.spectral).2.1
  have r : reward (some 2) ∈ Icc (0:ℝ) 2 := by norm_num [reward]
  have y : 2/5 ≤ G (reward (some 2)) s 3-price (some 2) s := by
    rw [bridge_form,show reward (some 2) = 2 by rfl]
    linarith [neg_one_le_cos (angle s),(bcost h).2,(price_range h r).2]
  have b : 3*s.b/8 ≤ M s 3 := (small_ratio (k := s.b) ⟨h.pos,by linarith [h.tiny]⟩).1
  rw [drift_eq h.pos]
  linarith only [b,h.pos,mul_le_mul_of_nonneg_left y (mp h.pos 3).le]

theorem control_drain (h : Window s) (no : reward m = 0) (far : π-5/6 ≤ lag s.x) :
    drift m s 3 ≤ -s.b/4 := by
  have r : reward m ∈ Icc (0:ℝ) 2 := by norm_num [no]
  have a : cos (angle s) ≤ -1/2 := by
    have d := one_sub_sq_div_two_le_cos (x := π-angle s)
    rw [cos_pi_sub] at d
    have x : 0 ≤ π-angle s := by linarith [h.delta.2,(lag_error h).2,h.tiny]
    have y : π-angle s ≤ 1 := by linarith [(lag_error h).1,h.tiny]
    nlinarith
  have u : G (reward m) s 3-price m s ≤ -2/3 := by
    rw [bridge_form,no]
    linarith [(price_range h r).1,(bcost h).1]
  have b : 3*s.b/8 ≤ M s 3 := (small_ratio (k := s.b) ⟨h.pos,by linarith [h.tiny]⟩).1
  rw [drift_eq h.pos]
  linarith only [b,mul_le_mul_of_nonneg_left u (mp h.pos 3).le]

private lemma donor (h : Window s) (r : reward m ∈ Icc (0:ℝ) 2) (active : 1/3 ≤ lag s.x)
    (i : Fin 4) (hi : i ≠ 3) :
    trial m s i ∈ Icc (3+lag (move s)/128) (4-lag (move s)/128) := by
  obtain ⟨a,c⟩ := h.core i hi
  have l := (compare (by linarith [(margins h).1.1] : 0 < lower s) a).1
  have u := (compare (kpos h.pos i) c).2
  have t := (turning h active).2.2
  have v := core_force h r i hi
  have w := price_band h r
  have x : base (K s i)-base (lower s)-5*s.b ≤ G (reward m) s i-price m s := by
    linarith only [v.1,w.2]
  have y : G (reward m) s i-price m s ≤ base (K s i)-base (upper s)+6*s.b := by
    linarith only [v.2,w.1]
  have z := mul_le_mul_of_nonneg_right (R0_lt_one (K s i)).le h.pos.le
  have p : 0 < R0 (K s i) := mp h.pos i
  rw [trial,drift_eq h.pos,M,mem_Icc]
  unfold lower at a l x
  unfold upper at c u y
  exact ⟨by linarith only [a,l,t,z,h.pos,mul_le_mul_of_nonneg_left x p.le],
    by linarith only [c,u,t,z,h.pos,mul_le_mul_of_nonneg_left y p.le]⟩

/-- Uniform while the core mean is still separated. The donor margin
absorbs both the spectral term and the internal phase losses. -/
theorem advance (h : Window s) (r : reward m ∈ Icc (0:ℝ) 2) (active : 1/3 ≤ lag s.x) :
    K (step m s) = trial m s ∧ (step m s).x = move s ∧
    (step m s).b = s.b+drift m s 3/131072 ∧ Window (step m s) := by
  obtain ⟨_,a,c⟩ := turning h active
  obtain ⟨x,y⟩ := speed_bounds h r
  have z : 0 ≤ lag (move s) := by linarith [h.tiny]
  have pos (i) (hi : i ≠ 3) : 0 < trial m s i := by linarith only [z,(donor h r active i hi).1]
  obtain ⟨k,e,b⟩ := accepted pos
  change (step m s).b = s.b+drift m s 3/131072 at b
  refine ⟨k,e,b,⟨?_,by linarith only [b,x,h.pos],?_,?_,?_⟩⟩
  · rw [e]; exact ⟨z,by linarith [h.pos,h.delta.2]⟩
  · rw [e]; linarith only [b,h.room,c,y,h.pos]
  · intro i hi
    rw [k,lower,upper,e]; exact donor h r active i hi
  · obtain ⟨l,u,t,f⟩ := recoil_absorbed h active
    rw [e]
    exact ⟨l,u,t,by linarith only [b,f,x,h.pos]⟩


/-! ## Full-system release -/

private lemma small_diff (b : Band s.x l u) (span : u-l ≤ 1/2) (i : Fin 4) :
    7/8 ≤ cos (bondDiff graph s.x i) := by
  have a := b (graph.src i)
  have c := b (graph.dst i)
  have x : -1/2 ≤ bondDiff graph s.x i := by unfold bondDiff; linarith [a.1,c.2]
  have y : bondDiff graph s.x i ≤ 1/2 := by unfold bondDiff; linarith [a.2,c.1]
  nlinarith [one_sub_sq_div_two_le_cos (x := bondDiff graph s.x i)]

private lemma pure_eq (s : Body) (i : Fin 4) :
    trial none s i = K s i + (R0 (K s i)*cos (bondDiff graph s.x i) - K s i/4)/131072 := by
  unfold trial
  rw [drift,localDrift,Spine.clr]
  ring

private lemma amplification (b : Band s.x l u) (span : u-l ≤ 1/2)
    (h : Sound s) (i : Fin 4) (small : K s i ≤ 1) :
    (1+1/2097152)*K s i ≤ trial none s i := by
  rw [pure_eq]
  have a := (small_ratio (k := K s i) ⟨(h i).1,small⟩).1
  have c := mul_le_mul_of_nonneg_left (small_diff b span i) (R0_pos_lt_self _ (h i).1).1.le
  linarith only [a,c,(h i).1]

private lemma pure_bound (b : Band s.x l u) (span : u-l ≤ 1/2) (h : Sound s)
    (i : Fin 4) : trial none s i ∈ Icc (min (K s i) (1/2)) 4 := by
  have a := (h i).1
  have p := (R0_pos_lt_self _ a).1
  constructor
  · by_cases hi : K s i ≤ 1
    · exact min_le_of_left_le (by linarith only [a,amplification b span h i hi])
    · apply min_le_of_right_le
      rw [pure_eq]
      linarith [mul_le_mul_of_nonneg_left (small_diff b span i) p.le]
  · rw [pure_eq]
    linarith [(h i).2,R0_lt_one (K s i),mul_le_mul_of_nonneg_left
      (cos_le_one (bondDiff graph s.x i)) p.le]

def Floor (s : Body) (w : ℝ) := ∀ i, K s i ∈ Icc w 4
def Spread (x : V) (r : ℝ) := ∃ l u, Band x l u ∧ u-l ≤ r

variable {w : ℝ}

private lemma sound (h : Floor s w) (hw : 0 < w) : Sound s :=
  fun i => ⟨hw.trans_le (h i).1,(h i).2⟩

/-- Each site retains a common share of the hub in the next phase.
The positive lower weight bound thus contracts the entire lift. -/
theorem release_step (h : Floor s w) (hw : w ∈ Ioc (0:ℝ) (1/2))
    (b : Spread s.x d) (span : d ≤ 1/2) :
    K (step none s) = trial none s ∧ (step none s).x = move s ∧
    Floor (step none s) w ∧ Spread (step none s).x ((1-w/32)*d) := by
  obtain ⟨l,u,x,r⟩ := b
  have ok := sound h hw.1
  have f (i : Fin 4) : trial none s i ∈ Icc w 4 := by
    have e := pure_bound x (r.trans span) ok i
    exact ⟨(le_min (h i).1 hw.2).trans e.1,e.2⟩
  obtain ⟨k,e,_⟩ := accepted (m := none) (s := s) fun i _ => hw.1.trans_le (f i).1
  refine ⟨k,e,fun i => by rw [k]; exact f i,?_⟩
  rw [e]
  refine ⟨L s l (w/2),U s u (w/2),narrow x (by linarith) ok (half_pos hw.1).le
    (fun i => by linarith [(h i).1]),?_⟩
  unfold L U
  linarith only [mul_le_mul_of_nonneg_left r (by linarith [hw.2] : 0 ≤ 1-w/32)]

private lemma after (h : Floor s w) (hw : w ∈ Ioc (0:ℝ) (1/2))
    (b : Spread s.x (1/2)) (n : ℕ) :
    let p := path none s n
    Floor p w ∧ center p.x = center s.x ∧ Spread p.x ((1-w/32)^n*(1/2)) ∧
    Spread p.x (1/2) := by
  induction n with
  | zero => exact ⟨h,rfl,by simpa [path] using b,b⟩
  | succ n ih =>
    have u : (1-w/32)^n*(1/2) ≤ 1/2 := by
      have t := pow_le_one₀ (by linarith [hw.2] : 0 ≤ 1-w/32) (by linarith [hw.1]) (n := n)
      linarith
    obtain ⟨_,e,f,z⟩ := release_step ih.1 hw ih.2.2.1 u
    have a : center (step none (path none s n)).x = center s.x := by
      rw [e,mean_preserved,ih.2.1]
    rw [← mul_assoc,← pow_succ'] at z
    refine ⟨f,a,z,?_⟩
    obtain ⟨l,r,x,y⟩ := z
    have t := pow_le_one₀ (by linarith [hw.2] : 0 ≤ 1-w/32) (by linarith [hw.1]) (n := n+1)
    exact ⟨l,r,x,by linarith⟩


theorem synchronization (h : Floor s w) (hw : w ∈ Ioc (0:ℝ) (1/2))
    (b : Spread s.x (1/2)) (i : Fin 4) :
    Tendsto (fun n => (path none s n).x i) atTop (𝓝 (center s.x)) := by
  have e (n : ℕ) : |(path none s n).x i-center s.x| ≤ (1-w/32)^n*(1/2) := by
    obtain ⟨_,m,⟨l,u,x,r⟩,_⟩ := after h hw b n
    rw [← m,abs_le,center,Fin.sum_univ_four]
    constructor <;> linarith only [r,(x i).1,(x i).2,(x 0).1,(x 0).2,(x 1).1,(x 1).2,
      (x 2).1,(x 2).2,(x 3).1,(x 3).2]
  rw [tendsto_iff_dist_tendsto_zero]
  simp only [Real.dist_eq]
  exact squeeze_zero (fun _ => abs_nonneg _) e (by
    simpa only [zero_mul] using (tendsto_pow_atTop_nhds_zero_of_lt_one
      (show 0 ≤ 1-w/32 by linarith [hw.2]) (by linarith [hw.1])).mul_const (1/2:ℝ))

/-- Even a tiny surviving edge eventually exceeds a fixed scale. -/
theorem lasting (h : Floor s w) (hw : w ∈ Ioc (0:ℝ) (1/2))
    (b : Spread s.x (1/2)) (i : Fin 4) :
    ∀ᶠ n in atTop, 1/2 ≤ K (path none s n) i := by
  let p := path none s
  have ok (n) := after h hw b n
  have eq (n) : K (p (n+1)) = trial none (p n) :=
    (release_step (ok n).1 hw (ok n).2.2.2 le_rfl).1
  have a (n) (small : K (p n) i ≤ 1/2) :
      K (p n) i + w/2097152 ≤ K (p (n+1)) i := by
    obtain ⟨l,u,x,r⟩ := (ok n).2.2.2
    rw [eq]
    have y : w ≤ K (p n) i := ((ok n).1 i).1
    have t : (1+1/2097152)*K (p n) i ≤ trial none (p n) i :=
      amplification (s := p n) x r (sound (ok n).1 hw.1) i (by linarith)
    linarith
  have hit : ∃ n, 1/2 ≤ K (p n) i := by
    by_contra! miss
    have f (n : ℕ) : n*(w/2097152) ≤ K (p n) i := by
      induction n with
      | zero =>
        have y : w ≤ K (p 0) i := (h i).1
        push_cast
        linarith [hw.1]
      | succ n ih => push_cast; linarith only [ih,a n (miss n).le]
    obtain ⟨n,hn⟩ := exists_nat_gt ((1/2:ℝ)/(w/2097152))
    rw [div_lt_iff₀ (by linarith [hw.1] : 0 < w/2097152)] at hn
    linarith only [f n,miss n,hn]
  obtain ⟨n,x⟩ := hit
  filter_upwards [eventually_ge_atTop n] with j hj
  change 1/2 ≤ K (p j) i
  induction j, hj using Nat.le_induction with
  | base => exact x
  | succ j _ ih =>
    obtain ⟨l,u,t,r⟩ := (ok j).2.2.2
    rw [eq]
    exact (le_min ih le_rfl).trans (pure_bound (s := p j) t r (sound (ok j).1 hw.1) i).1

/-! ## Identical starting states and the two no-reward arms -/

structure Start (s : Body) : Prop where
  angle0 : lag s.x ∈ Icc (π-1/2) (π-1/3)
  tiny : s.b ∈ Ioc (0:ℝ) (1/262144)
  core : ∀ i : Fin 4, i ≠ 3 → K s i ∈ Icc (25/8:ℝ) (31/8)
  spread : Close s.x s.b

private lemma Start.window (h : Start s) : Window s := by
  refine ⟨⟨by linarith [h.angle0.1,pi_gt_three],h.angle0.2⟩,h.tiny.1,
    by linarith [h.tiny.2,h.angle0.2,pi_lt_four],?_,h.spread⟩
  intro i hi
  unfold lower upper
  exact ⟨by linarith [(h.core i hi).1,h.angle0.2,pi_lt_four],
    by linarith [(h.core i hi).2,h.angle0.2,pi_lt_four]⟩

/-- Both no-reward arms. Phase travel is bounded even though the
core mean itself moves under the reaction to the pendant. -/
theorem trap (h : Start s) (no : reward m = 0) :
    let p := path m s
    ∀ n, Window (p n) ∧ center (p n).x = center s.x ∧
      lag s.x-lag (p n).x ≤ 65536*(s.b-(p n).b) ∧
      (p n).b ≤ (524287/524288)^n*s.b ∧
      (∑ j ∈ Finset.range n, (p j).b) ≤ 524288*(s.b-(p n).b) := by
  intro p n
  induction n with
  | zero => exact ⟨h.window,rfl,by simp [p,path],by simp [p,path],by simp [p,path]⟩
  | succ n ih =>
    obtain ⟨a,c,d,e,f⟩ := ih
    have far : π-5/6 ≤ lag (p n).x := by
      linarith only [a.pos,h.angle0.1,h.tiny.2,d,pi_gt_three]
    have active : 1/3 ≤ lag (p n).x := by linarith [pi_gt_three]
    obtain ⟨_,g,t,w⟩ := advance a (m := m) (by norm_num [no]) active
    change (p (n+1)).x = move (p n) at g
    change (p (n+1)).b = _ at t
    have decay : (p (n+1)).b ≤ 524287/524288*(p n).b := by
      linarith only [t,control_drain a no far]
    refine ⟨w,by rw [g,mean_preserved,c],?_,?_,?_⟩
    · rw [g]
      linarith only [d,decay,(turning a active).2.1,a.pos]
    · rw [pow_succ']; linarith only [e,decay]
    · rw [Finset.sum_range_succ]; linarith only [f,decay]

theorem disconnection (h : Start s) (no : reward m = 0) :
    let p := path m s
    Tendsto (fun n => (p n).b) atTop (𝓝 0) ∧
    ∀ n, π/2 < angle (p n) ∧ angle (p n) < π ∧
      K (p (n+1)) = trial m (p n) ∧ (p (n+1)).x = move (p n) := by
  intro p
  have k := trap h no
  refine ⟨squeeze_zero (fun n => (k n).1.pos.le) (fun n => (k n).2.2.2.1) ?_,fun n => ?_⟩
  · simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
      (show (0:ℝ) ≤ 524287/524288 by norm_num) (by norm_num)).mul_const s.b
  · have w : Window (p n) := (k n).1
    have t : lag s.x-lag (p n).x ≤ 65536*(s.b-(p n).b) := (k n).2.2.1
    have l : π-5/6 ≤ lag (p n).x := by linarith [w.pos,h.angle0.1,h.tiny.2]
    have x := advance w (m := m) (by norm_num [no]) (by linarith [pi_gt_three])
    exact ⟨by linarith [(lag_error w).1,w.tiny,pi_gt_three],
      by linarith [w.delta.2,(lag_error w).2,w.tiny],x.1,x.2.1⟩

theorem projected_control (h : Start s) (n : ℕ) :
    total (path (some 0) s n) = total s := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have e := (disconnection h (m := some 0) rfl).2 n
    rw [total,e.2.2.1,fixed_budget ((trap h (m := some 0) rfl n).1.pos)]
    exact ih


/-! ## Finite first crossing and permanent release -/

private lemma release_basin (h : Window s) (stop : lag s.x ≤ 1/3) :
    Spread s.x (1/2) := by
  obtain ⟨l,u,⟨a,b,c⟩,t⟩ := h.tight
  refine ⟨l,l+1/2,?_,by linarith⟩
  intro i
  have d := h.delta.1
  unfold lag at d stop
  fin_cases i
  · exact ⟨a.1,show s.x 0 ≤ l+1/2 by linarith [a.2,h.tiny]⟩
  · exact ⟨b.1,show s.x 1 ≤ l+1/2 by linarith [b.2,h.tiny]⟩
  · exact ⟨c.1,show s.x 2 ≤ l+1/2 by linarith [c.2,h.tiny]⟩
  · change s.x 3 ∈ Icc l (l+1/2)
    exact ⟨by linarith [a.1,b.1,c.1],by linarith [a.2,b.2,c.2,h.tiny]⟩

theorem crossing (h : Start s) :
    let p := path (some 2) s
    ∃ N : ℕ, lag (p N).x ≤ 1/3 ∧
      (∀ n < N, 1/3 < lag (p n).x ∧ K (p (n+1)) = trial (some 2) (p n) ∧
        (p (n+1)).x = move (p n) ∧ (p n).b < (p (n+1)).b) ∧
      ∀ n ≤ N, Window (p n) ∧ total (p n) = total s ∧ center (p n).x = center s.x ∧
        s.b ≤ (p n).b ∧ lag (p n).x ≤ lag s.x-n*(s.b/96) := by
  intro p
  have r : reward (some 2) ∈ Icc (0:ℝ) 2 := by norm_num [reward]
  have inv (n : ℕ) (pre : ∀ i < n, 1/3 < lag (p i).x) :
      Window (p n) ∧ total (p n) = total s ∧ center (p n).x = center s.x ∧
        s.b ≤ (p n).b ∧ lag (p n).x ≤ lag s.x-n*(s.b/96) := by
    induction n with
    | zero => exact ⟨h.window,rfl,rfl,le_rfl,by simp [p,path]⟩
    | succ n ih =>
      obtain ⟨a,c,d,e,f⟩ := ih fun i hi => pre i (Nat.lt_succ_of_lt hi)
      have v := (pre n (Nat.lt_succ_self _)).le
      obtain ⟨k,x,b,w⟩ := advance a r v
      change K (p (n+1)) = _ at k
      change (p (n+1)).x = _ at x
      change (p (n+1)).b = _ at b
      refine ⟨w,by rw [total,k,fixed_budget a.pos,c],by rw [x,mean_preserved,d],
        by linarith only [e,a.pos,b,supported_growth a],?_⟩
      rw [x]
      push_cast
      linarith only [(turning a v).2.2,e,f]
  have hit : ∃ n, lag (p n).x ≤ 1/3 := by
    by_contra! miss
    obtain ⟨n,hn⟩ := exists_nat_gt (lag s.x/(s.b/96))
    rw [div_lt_iff₀ (by linarith [h.tiny.1] : 0 < s.b/96)] at hn
    linarith only [hn,miss n,(inv n (fun i _ => miss i)).2.2.2.2]
  let N := Nat.find hit
  have pre (n) (hn : n < N) : 1/3 < lag (p n).x := not_le.mp (Nat.find_min hit hn)
  have ok (n) (hn : n ≤ N) := inv n fun i hi => pre i (hi.trans_le hn)
  refine ⟨N,Nat.find_spec hit,fun n hn => ?_,ok⟩
  have a := (ok n hn.le).1
  obtain ⟨k,x,b,_⟩ := advance a r (pre n hn).le
  change (p (n+1)).b = _ at b
  exact ⟨pre n hn,k,x,by linarith only [b,a.pos,supported_growth a]⟩

/-- The three arms share the same four-phase initial data. The last
arm switches off projection as well as the connectivity objective.
Every phase converges to the original mean, and the eventual bound
applies to every edge including the bridge. -/
theorem scaffolding (h : Start s) :
    Tendsto (fun n => (path none s n).b) atTop (𝓝 0) ∧
    Tendsto (fun n => (path (some 0) s n).b) atTop (𝓝 0) ∧
    ∃ N : ℕ,
      let p := path (some 2) s
      let q := path none (p N)
      (∀ n ≤ N, total (p n) = total s ∧ s.b ≤ (p n).b ∧ Close (p n).x (p n).b) ∧
      (∀ n, K (q (n+1)) = trial none (q n) ∧ (q (n+1)).x = move (q n) ∧
        s.b ≤ (q n).b ∧ 7/8 ≤ cos (angle (q n))) ∧
      (∀ i, Tendsto (fun n => (q n).x i) atTop (𝓝 (center s.x))) ∧
      (∀ i, ∀ᶠ n in atTop, 1/2 ≤ K (q n) i) := by
  obtain ⟨N,d,_,f⟩ := crossing h
  refine ⟨(disconnection h (m := none) rfl).1,(disconnection h (m := some 0) rfl).1,N,?_⟩
  intro p q
  obtain ⟨a,_,e,t,_⟩ := f N le_rfl
  have box := release_basin a d
  have y : Floor (p N) s.b := by
    intro i
    by_cases hi : i = 3
    · subst i
      exact ⟨t,show (p N).b ≤ 4 by
        have z : (p N).b ≤ 1/100 := a.tiny
        linarith⟩
    have g : K (p N) i ∈ DirectionalCapture.Str := a.strong i hi
    exact ⟨by linarith [h.tiny.2,g.1],g.2⟩
  have r : s.b ∈ Ioc (0:ℝ) (1/2) := ⟨h.tiny.1,by linarith [h.tiny.2]⟩
  refine ⟨fun n hn => ⟨(f n hn).2.1,(f n hn).2.2.2.1,(f n hn).1.tight⟩,
    fun n => ?_,fun i => ?_,lasting y r box⟩
  · obtain ⟨w,_,_,b⟩ := after y r box n
    have z := release_step w r b le_rfl
    refine ⟨z.1,z.2.1,(w 3).1,?_⟩
    obtain ⟨l,u,g,k⟩ := b
    have c := small_diff (s := q n) g k 3
    change 7/8 ≤ cos ((q n).x 2-(q n).x 3) at c
    rwa [angle,← neg_sub ((q n).x 2) ((q n).x 3),cos_neg]
  · rw [← e]
    exact synchronization y r box i

/-- All four starting phases differ, with unequal positive clique
strengths. The neighborhood also includes a perfectly aligned core. -/
def exampleStart : Body :=
  ⟨⟨10/3,13/4,7/2,by norm_num,by norm_num,by norm_num⟩,
    1/262144,![1/1048576,-1/1048576,0,π-1/3]⟩

theorem example_valid : Start exampleStart ∧ exampleStart.q.u < exampleStart.q.v := by
  refine ⟨⟨?_,?_,?_,?_⟩,by norm_num [exampleStart]⟩
  · norm_num [lag,exampleStart,Matrix.cons_val_two,Matrix.cons_val_three]
    linarith
  · norm_num [exampleStart]
  · intro i hi
    fin_cases i <;> norm_num [K,chart,PawPhaseCapture.K,exampleStart,
      Matrix.cons_val_two,Matrix.cons_val_three] at *
    exact hi rfl
  · refine ⟨-1/1048576,1/1048576,?_,?_⟩ <;>
      norm_num [CoreBand,exampleStart,Matrix.cons_val_two]

theorem all_move :
    torque exampleStart 0 < 0 ∧ 0 < torque exampleStart 1 ∧
      0 < torque exampleStart 2 ∧ torque exampleStart 3 < 0 := by
  have d : 1/3 ≤ lag exampleStart.x := by
    simp [lag,exampleStart,Matrix.cons_val_two,Matrix.cons_val_three]
    linarith [pi_gt_three]
  have t := (turning example_valid.1.window d).1
  have a : 0 < sin (1/1048576) :=
    sin_pos_of_pos_of_lt_pi (by norm_num) (by linarith [pi_gt_three])
  have b : 0 < sin (2/1048576) :=
    sin_pos_of_pos_of_lt_pi (by norm_num) (by linarith [pi_gt_three])
  have c := sin_le (by norm_num : (0:ℝ) ≤ 1/1048576)
  have e : sin ((-1:ℝ)/1048576-1/1048576) = -sin (2/1048576) := by
    rw [← sin_neg]; congr 1; ring
  have f : sin ((1:ℝ)/1048576- -1/1048576) = sin (2/1048576) := by
    congr 1; ring
  have u : sin (exampleStart.x 2-exampleStart.x 3) = -sin (angle exampleStart) := by
    rw [angle,← sin_neg,neg_sub]
  rw [equations]
  change (10/3)*sin (-1/1048576-1/1048576)+(13/4)*sin (0-1/1048576) < 0 ∧
    0 < (10/3)*sin (1/1048576- -1/1048576)+(7/2)*sin (0- -1/1048576) ∧
    0 < (13/4)*sin (1/1048576-0)+(7/2)*sin (-1/1048576-0)+
      1/262144*sin (angle exampleStart) ∧ 1/262144*sin (exampleStart.x 2-exampleStart.x 3) < 0
  rw [e,f,u]
  simp only [zero_sub,neg_div,neg_neg,sub_zero,sin_neg]
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

end

def node_covariance : NodeMeta :=
  { decl := ``covariance, rung := 0, kind := .proven, root := .spine,
    title := "Global phase translation preserves all torques and weight fields and translates the phase step",
    paper := "FullPawCapture.lean" }

def node_zero_torque : NodeMeta :=
  { decl := ``zero_torque, rung := 0, kind := .proven, root := .spine,
    title := "All four oscillator torques sum exactly to zero",
    paper := "FullPawCapture.lean" }

def node_mean_preserved : NodeMeta :=
  { decl := ``mean_preserved, rung := 0, kind := .proven, root := .spine,
    title := "The simultaneous phase update preserves the mean on the real lift",
    paper := "FullPawCapture.lean" }

def node_equations : NodeMeta :=
  { decl := ``equations, rung := 0, kind := .proven, root := .spine,
    title := "The free four-site phase gradient gives all pairwise torques including hub recoil",
    paper := "FullPawCapture.lean" }

def node_recoil : NodeMeta :=
  { decl := ``recoil, rung := 0, kind := .proven, root := .spine,
    title := "The pendant lag against the moving core mean obeys an exact recoil law",
    paper := "FullPawCapture.lean" }

def node_native : NodeMeta :=
  { decl := ``native, rung := 0, kind := .proven, root := .spine,
    title := "The direct weight field is native CLR with the actual phase difference on every edge",
    paper := "FullPawCapture.lean" }

def node_budget : NodeMeta :=
  { decl := ``budget, rung := 0, kind := .proven, root := .mathematics,
    title := "The continuous projected weight field conserves total strength",
    paper := "FullPawCapture.lean" }

def node_joint_ascent : NodeMeta :=
  { decl := ``joint_ascent, rung := 0, kind := .proven, root := .spine,
    title := "Full four-phase projected motion conserves the phase mean and total strength with exact joint ascent",
    paper := "FullPawCapture.lean" }

def node_fixed_budget : NodeMeta :=
  { decl := ``fixed_budget, rung := 0, kind := .proven, root := .spine,
    title := "Simultaneous projected weight trials retain the strength budget",
    paper := "FullPawCapture.lean" }

def node_turning : NodeMeta :=
  { decl := ``turning, rung := 0, kind := .proven, root := .spine,
    title := "The endpoint torque drives a uniform decrease of the pendant lag before capture",
    paper := "FullPawCapture.lean" }

def node_recoil_absorbed : NodeMeta :=
  { decl := ``recoil_absorbed, rung := 0, kind := .proven, root := .spine,
    title := "Core mixing absorbs hub recoil even as the bridge weight changes",
    paper := "FullPawCapture.lean" }

def node_supported_growth : NodeMeta :=
  { decl := ``supported_growth, rung := 0, kind := .proven, root := .spine,
    title := "The protected bridge grows in the moving core window with all phase losses included",
    paper := "FullPawCapture.lean" }

def node_control_drain : NodeMeta :=
  { decl := ``control_drain, rung := 0, kind := .proven, root := .spine,
    title := "Both unprotected weight laws shrink the bridge under sustained opposition",
    paper := "FullPawCapture.lean" }

def node_advance : NodeMeta :=
  { decl := ``advance, rung := 0, kind := .proven, root := .spine,
    title := "The full simultaneous update preserves the moving four-phase window until crossing",
    paper := "FullPawCapture.lean" }

def node_release_step : NodeMeta :=
  { decl := ``release_step, rung := 0, kind := .proven, root := .spine,
    title := "A positive strength floor contracts the full phase interval under unassisted CLR",
    paper := "FullPawCapture.lean" }

def node_synchronization : NodeMeta :=
  { decl := ``synchronization, rung := 0, kind := .proven, root := .spine,
    title := "Every released phase tends to the conserved mean of all four oscillators",
    paper := "FullPawCapture.lean" }

def node_lasting : NodeMeta :=
  { decl := ``lasting, rung := 0, kind := .proven, root := .spine,
    title := "Every edge eventually stays above one half after release",
    paper := "FullPawCapture.lean" }

def node_trap : NodeMeta :=
  { decl := ``trap, rung := 0, kind := .proven, root := .spine,
    title := "In both controls the bridge is summable and the moving core cannot eliminate opposition",
    paper := "FullPawCapture.lean" }

def node_disconnection : NodeMeta :=
  { decl := ``disconnection, rung := 0, kind := .proven, root := .spine,
    title := "Both controls disconnect asymptotically with the actual bridge angle still in opposition",
    paper := "FullPawCapture.lean" }

def node_projected_control : NodeMeta :=
  { decl := ``projected_control, rung := 0, kind := .proven, root := .spine,
    title := "Projection without a connectivity reward conserves strength throughout the failed control",
    paper := "FullPawCapture.lean" }

def node_crossing : NodeMeta :=
  { decl := ``crossing, rung := 0, kind := .proven, root := .spine,
    title := "The first crossing is finite with exact budget and strict bridge growth throughout support",
    paper := "FullPawCapture.lean" }

def node_scaffolding : NodeMeta :=
  { decl := ``scaffolding, rung := 0, kind := .proven, root := .spine,
    title := "Temporary projection with connectivity reward yields permanent unaided four-site synchronization",
    paper := "FullPawCapture.lean" }

def node_example_valid : NodeMeta :=
  { decl := ``example_valid, rung := 0, kind := .proven, root := .mathematics,
    title := "A dispersed initial core with unequal hub strengths satisfies the starting conditions",
    paper := "FullPawCapture.lean" }

def node_all_move : NodeMeta :=
  { decl := ``all_move, rung := 0, kind := .proven, root := .spine,
    title := "All four initial torques are nonzero in the dispersed unequal example",
    paper := "FullPawCapture.lean" }

end Foundation.Rung0.FullPawCapture
