import Foundation.Rung0_Substrate.PawConnectivityThreshold

/-!
# Finite phase capture by temporary structural support

One relative phase, an internally aligned core, four independently
evolving weights. This is a reduced phase law, not four unconstrained
oscillators. The clock step is 1/8 and the relative weight mobility
is 1/4096 in both arms. The supported arm uses the full projected
gradient at spectral price 2. Release removes both the reward and
projection, leaving native CLR exactly. The continuous capital law is
distinct from the discrete bounds. No capital jump at release is credited.
-/

namespace Foundation.Rung0.PawPhaseCapture

open Foundation.Meta Foundation.Bessel JointCoherenceAscent Real Filter Set Topology
open PawConnectivityThreshold
open PawFiedlerRedistribution (V graph)
open MetricPawAscent (project mean total_zero projected_work pairing)

noncomputable section

structure State where
  q : Core
  b : ℝ
  d : ℝ

variable {s : State} {x k : ℝ}

def K (s : State) : V := ![s.q.a,s.q.u,s.q.v,s.b]
def total (s : State) := ∑ i, K s i
def M (s : State) := mobility (coreMob s.q) s.b
def G (s : State) := forces s.q 8 s.d 2 (coreForce s.q 8) s.b
def Vp (s : State) := live s.q true 8 s.d 2 s.b
def rotation (s : State) := -2*s.b*sin s.d
def phase (s : State) := s.d + rotation s/8
def trial (s : State) : V := fun i => K s i + Vp s i / 32768

def bulkStep (k d : ℝ) := k + Spine.clr 1 (8:ℝ)⁻¹ d k / 32768
def localStep (s : State) : V :=
  fun i => K s i + bulk s.q 8 s.d s.b i / 32768

/-- Packaging a positive core. Every use on the certified trajectories
proves the three inequalities, so the fallback is never taken there. -/
def pack (s : State) (v : V) : State :=
  if h : 0 < v 0 ∧ 0 < v 1 ∧ 0 < v 2 then
    ⟨⟨v 0,v 1,v 2,h.1,h.2.1,h.2.2⟩,v 3,phase s⟩
  else s

def protect (s : State) := pack s (trial s)
def release (s : State) := pack s (localStep s)

private lemma packed {v : V} (h : 0 < v 0 ∧ 0 < v 1 ∧ 0 < v 2) :
    K (pack s v) = v ∧ (pack s v).d = phase s ∧ (pack s v).b = v 3 := by
  rw [pack,dif_pos h]
  exact ⟨by funext i; fin_cases i <;> rfl,rfl,rfl⟩

private lemma m_eq (s : State) (i : Fin 4) : M s i = R0 (K s i) := by
  fin_cases i <;> rfl

private lemma weight_pos (hb : 0 < s.b) (i : Fin 4) : 0 < K s i := by
  fin_cases i <;> first | exact s.q.ha | exact s.q.hu | exact s.q.hv | exact hb

private lemma mpos (hb : 0 < s.b) (i : Fin 4) : 0 < M s i := by
  rw [m_eq]
  exact (R0_pos_lt_self _ (weight_pos hb i)).1

theorem projected (hb : 0 < s.b) : Vp s = project (M s) (G s) :=
  live_law s.q (by norm_num) hb true s.d 2

theorem conserved (hb : 0 < s.b) : ∑ i, trial s i = total s := by
  simp only [trial,projected hb,Finset.sum_add_distrib,← Finset.sum_div,
    total_zero (mpos hb),zero_div,add_zero,total]

private lemma small_ratio (hk : k ∈ Ioc (0:ℝ) 1) :
    3*k/8 ≤ R0 k ∧ R0 k ≤ k/2 := by
  have lo : 3/8 < R0 1 := by nlinarith [scha_sharp 1 zero_lt_one,(R0_pos_lt_self 1 zero_lt_one).1]
  have m : R0 1/1 ≤ R0 k/k := gS1_strictAnti.antitoneOn hk.1 (by norm_num) hk.2
  rw [le_div_iff₀ hk.1] at m
  exact ⟨by nlinarith [hk.1],(SettledLattice.R0_lt_half hk.1).le⟩

private lemma phase_bounds (hb : s.b ∈ Ioc (0:ℝ) 4) (hd : s.d ∈ Icc (0:ℝ) π) :
    0 ≤ phase s ∧ phase s ≤ s.d ∧ s.d-phase s ≤ s.b/4 := by
  have a := sin_nonneg_of_nonneg_of_le_pi hd.1 hd.2
  unfold phase rotation
  refine ⟨?_,?_,?_⟩
  · linarith [mul_le_mul hb.2 (sin_le hd.1) a (by norm_num)]
  · linarith [mul_nonneg hb.1.le a]
  · linarith [mul_le_mul_of_nonneg_left (sin_le_one s.d) hb.1.le]

private lemma sine_half (lo : 0 ≤ x) (hi : x ≤ π/2) : x/2 ≤ sin x := by
  have e : 1/2 ≤ 2/π := (le_div_iff₀ pi_pos).mpr (by linarith [pi_lt_four])
  linarith [mul_le_mul_of_nonneg_right e lo,mul_le_sin lo hi]

private lemma torque (hb : 0 < s.b) (lo : 1/2 ≤ s.d) (hi : s.d ≤ π-1/4) :
    phase s ≤ s.d-s.b/32 := by
  have a : 1/8 ≤ sin s.d := by
    by_cases h : s.d ≤ π/2
    · linarith [sine_half (x := s.d) (by linarith) h]
    · rw [← sin_pi_sub]
      linarith [sine_half (x := π-s.d) (by linarith) (by linarith)]
  unfold phase rotation
  linarith [mul_le_mul_of_nonneg_left a hb.le]

/-! ## One box for symmetric and asymmetric cores -/

def lower (s : State) := 3+s.d/256
def upper (s : State) := 4-s.d/256

structure Window (s : State) : Prop where
  angle : s.d ∈ Icc (0:ℝ) (π-1/4)
  bridge : 0 < s.b
  room : s.b+s.d/512 ≤ 1/100
  core : ∀ i : Fin 4, i ≠ 3 → K s i ∈ Icc (lower s) (upper s)

private lemma Window.tiny (h : Window s) : s.b ≤ 1/100 := by linarith [h.room,h.angle.1]
private lemma Window.strong (h : Window s) (i : Fin 4) (hi : i ≠ 3) :
    K s i ∈ DirectionalCapture.Str := by
  obtain ⟨a,c⟩ := h.core i hi
  unfold lower at a
  unfold upper at c
  exact ⟨by linarith [h.angle.1],by linarith [h.angle.1]⟩

private lemma Window.small (h : Window s) : Small s.q s.b := by
  have u : 3 ≤ s.q.u := (h.strong 1 (by decide)).1
  have v : 3 ≤ s.q.v := (h.strong 2 (by decide)).1
  exact ⟨h.bridge,lt_min (by linarith [h.tiny]) (by linarith [h.tiny])⟩

private lemma offsets (h : Window s) :
    let z := eigen s.q s.b
    15 ≤ det s.q z ∧ left s.q z ∈ Ioc (0:ℝ) (2*s.b) ∧
      right s.q z ∈ Ioc (0:ℝ) (2*s.b) := by
  intro z
  have a : s.q.a ∈ DirectionalCapture.Str := h.strong 0 (by decide)
  have u : s.q.u ∈ DirectionalCapture.Str := h.strong 1 (by decide)
  have v : s.q.v ∈ DirectionalCapture.Str := h.strong 2 (by decide)
  have x : 0 < z := (root_spec s.q h.small).1
  have y : z ≤ 2*s.b := (root_spec s.q h.small).2.2.1
  have d : 15 ≤ det s.q z := by
    have l : 5/2 ≤ s.q.u-z := by linarith [u.1,h.tiny]
    have r : 5/2 ≤ s.q.v-z := by linarith [v.1,h.tiny]
    unfold det
    nlinarith [a.1]
  have dp : 0 < det s.q z := by linarith
  have bound (k : ℝ) (k0 : k ∈ DirectionalCapture.Str) :
      z*(2*s.q.a+k-z)/det s.q z ∈ Ioc (0:ℝ) (2*s.b) := by
    have e : 0 < 2*s.q.a+k-z := by linarith [a.1,k0.1,h.tiny]
    refine ⟨by positivity,(div_le_iff₀ dp).mpr ?_⟩
    have m : 2*s.q.a+k-z ≤ det s.q z := by linarith [a.2,k0.2]
    exact mul_le_mul y m e.le (by linarith)
  exact ⟨d,bound _ v,bound _ u⟩

theorem spectral_box (h : Window s) :
    (∀ i : Fin 4, i ≠ 3 → scores s.q s.b i ∈ Icc (0:ℝ) s.b) ∧
    scores s.q s.b 3 ∈ Icc (6/5:ℝ) (4/3) := by
  let z := eigen s.q s.b
  obtain ⟨_,⟨l,L⟩,⟨r,R⟩⟩ := offsets h
  have a : left s.q z ∈ Ioc (0:ℝ) (2*s.b) := ⟨l,L⟩
  have c : right s.q z ∈ Ioc (0:ℝ) (2*s.b) := ⟨r,R⟩
  have e : excess s.q z ∈ Ioc (0:ℝ) (1/25) := by
    unfold excess
    exact ⟨add_pos l r,by linarith [h.tiny,a.2,c.2]⟩
  have d : 1 ≤ normSq s.q z := by
    unfold normSq
    linarith [sq_nonneg (1+left s.q z),sq_nonneg (1+right s.q z),sq_nonneg (3+excess s.q z)]
  have p : 0 < normSq s.q z := by linarith
  have t (w : ℝ) (lo : -2*s.b ≤ w) (hi : w ≤ 2*s.b) : w^2/normSq s.q z ≤ s.b := by
    rw [div_le_iff₀ p]
    nlinarith [h.tiny,h.bridge,mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr lo)]
  constructor
  · intro i hi
    refine ⟨by rw [edge_scores]; exact sq_nonneg _,?_⟩
    fin_cases i
    · exact t (left s.q z-right s.q z) (by linarith [a.1,c.2]) (by linarith [c.1,a.2])
    · exact t (left s.q z) (by linarith [a.1,h.bridge]) a.2
    · exact t (right s.q z) (by linarith [c.1,h.bridge]) c.2
    · exact (hi rfl).elim
  · refine ⟨?_,(bridge_strict s.q h.small).2.le⟩
    change 6/5 ≤ (4+excess s.q z)^2/normSq s.q z
    rw [le_div_iff₀ p]
    have m : normSq s.q z ≤ 13 := by
      unfold normSq
      nlinarith only [a.1,c.1,e.1,e.2,show left s.q z ≤ 1/50 by linarith [h.tiny,a.2],
        show right s.q z ≤ 1/50 by linarith [h.tiny,c.2]]
    nlinarith [e.1]


def base (k : ℝ) := costForce 8 0 k
def price (s : State) := mean (M s) (G s)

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

private lemma margins (h : Window s) :
    lower s ∈ DirectionalCapture.Str ∧ upper s ∈ DirectionalCapture.Str := by
  unfold lower upper DirectionalCapture.Str
  rw [mem_Icc,mem_Icc]
  refine ⟨⟨?_,?_⟩,⟨?_,?_⟩⟩ <;> linarith [h.angle.1,h.angle.2,pi_lt_four]

private lemma core_eq (s : State) (i : Fin 4) (hi : i ≠ 3) :
    G s i = base (K s i) + 2*scores s.q s.b i := by
  fin_cases i <;> first | rfl | exact (hi rfl).elim

private lemma bridge_band (h : Window s) : G s 3 ∈ Icc (7/10:ℝ) 4 := by
  have a := small_ratio (k := s.b) ⟨h.bridge,by linarith [h.tiny]⟩
  have r : 0 < 8*R0 s.b := by linarith [a.1,h.bridge]
  have l : 1/2 ≤ clrCostSlope 8 s.b := (le_div_iff₀ r).mpr (by linarith [a.2])
  have u : clrCostSlope 8 s.b ≤ 2/3 := (div_le_iff₀ r).mpr (by linarith [a.1])
  change cos s.d-clrCostSlope 8 s.b+2*scores s.q s.b 3 ∈ _
  exact ⟨by linarith [(spectral_box h).2.1,neg_one_le_cos s.d],
    by linarith [(spectral_box h).2.2,cos_le_one s.d]⟩

private lemma price_band (h : Window s) :
    base (upper s) ≤ price s ∧ price s ≤ base (lower s)+4*s.b := by
  have hp := mpos h.bridge
  have d : 0 < ∑ i, M s i := Finset.sum_pos (fun i _ => hp i) Finset.univ_nonempty
  have a := base_band (margins h).1
  have c := base_band (margins h).2
  have w := bridge_band h
  have p : 0 < lower s := by linarith [(margins h).1.1]
  constructor
  · rw [price,mean,le_div_iff₀ d,Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [mul_comm]
    apply mul_le_mul_of_nonneg_left _ (hp i).le
    by_cases hi : i = 3
    · subst i; linarith [c.2,w.1]
    rw [core_eq s i hi]
    linarith [base_anti (weight_pos h.bridge i) (h.core i hi).2,((spectral_box h).1 i hi).1]
  · let y := base (lower s)+2*s.b
    have below (i : Fin 4) (hi : i ≠ 3) : M s i*G s i ≤ M s i*y := by
      apply mul_le_mul_of_nonneg_left _ (hp i).le
      rw [core_eq s i hi]
      unfold y
      linarith [base_anti p (h.core i hi).1,((spectral_box h).1 i hi).2]
    have vol (i : Fin 4) (hi : i ≠ 3) : 4/5 < M s i := by
      rw [m_eq]; exact (DirectionalCapture.strong_bounds (h.strong i hi)).1
    have sum : 2 ≤ ∑ i, M s i := by
      rw [Fin.sum_univ_four]
      linarith [vol 0 (by decide),vol 1 (by decide),vol 2 (by decide),hp 3]
    have excessWork : M s 3 * (G s 3-y) ≤ 3*s.b := by
      have b : M s 3 ≤ s.b/2 := (SettledLattice.R0_lt_half h.bridge).le
      have e : G s 3-y ≤ 5 := by unfold y; linarith [h.bridge,a.1,w.2]
      linarith [h.bridge,mul_le_mul_of_nonneg_left e (hp 3).le]
    have u : ∑ i, M s i*G s i ≤ (∑ i, M s i)*y+3*s.b := by
      rw [Fin.sum_univ_four,Fin.sum_univ_four]
      linarith only [excessWork,below 0 (by decide),below 1 (by decide),below 2 (by decide)]
    rw [price,mean,div_le_iff₀ d]
    unfold y at u
    linarith only [u,mul_le_mul_of_nonneg_left sum h.bridge.le,h.bridge]

private lemma price_range (h : Window s) : price s ∈ Icc (-1/4:ℝ) (3/10) :=
  ⟨(base_band (margins h).2).1.trans (price_band h).1,
    by linarith [(base_band (margins h).1).2,(price_band h).2,h.tiny]⟩

theorem bridge_growth (h : Window s) : s.b/10 ≤ Vp s 3 ∧ Vp s 3 ≤ 2*s.b := by
  have u := price_range h
  have w := bridge_band h
  have a := small_ratio (k := s.b) ⟨h.bridge,by linarith [h.tiny]⟩
  rw [projected h.bridge]
  change s.b/10 ≤ R0 s.b*(G s 3-price s) ∧ R0 s.b*(G s 3-price s) ≤ 2*s.b
  have l : 2/5 ≤ G s 3-price s := by linarith [u.2,w.1]
  have k : G s 3-price s ≤ 4 := by
    have z : 1/2 ≤ clrCostSlope 8 s.b :=
      (le_div_iff₀ (by linarith [a.1,h.bridge] : 0 < 8*R0 s.b)).mpr (by linarith [a.2])
    have b : G s 3 = cos s.d-clrCostSlope 8 s.b+2*scores s.q s.b 3 := rfl
    linarith [b,u.1,cos_le_one s.d,(spectral_box h).2.2]
  have r := (R0_pos_lt_self _ h.bridge).1
  exact ⟨by linarith [h.bridge,a.1,mul_le_mul_of_nonneg_left l r.le],
    by linarith [a.2,mul_le_mul_of_nonneg_left k r.le]⟩


/-- At a common imposed force, a donor moves towards the corresponding
resting strength by at most a quarter of the distance per unit time. -/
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

private lemma donor_step (h : Window s) (active : 1/2 ≤ s.d) (i : Fin 4) (hi : i ≠ 3) :
    trial s i ∈ Icc (3+phase s/256) (4-phase s/256) := by
  obtain ⟨a,c⟩ := h.core i hi
  have wp := weight_pos h.bridge i
  have r := (R0_pos_lt_self _ wp).1
  have u := R0_lt_one (K s i)
  have m := (compare (by linarith [(margins h).1.1] : 0 < lower s) a).1
  have n := (compare wp c).2
  have q := (spectral_box h).1 i hi
  have g := core_eq s i hi
  have t := torque h.bridge active h.angle.2
  have l : base (K s i)-base (lower s)-4*s.b ≤ G s i-price s := by
    linarith only [g,q.1,(price_band h).2]
  have v : G s i-price s ≤ base (K s i)-base (upper s)+2*s.b := by
    linarith only [g,q.2,(price_band h).1]
  have e : Vp s i = R0 (K s i)*(G s i-price s) := by rw [projected h.bridge,project,m_eq]; rfl
  rw [trial,e,mem_Icc]
  have z := mul_le_mul_of_nonneg_right u.le h.bridge.le
  unfold lower at a m l
  unfold upper at c n v
  exact ⟨by linarith only [t,a,m,z,mul_le_mul_of_nonneg_left l r.le],
    by linarith only [t,c,n,z,h.bridge,mul_le_mul_of_nonneg_left v r.le]⟩

/-- The phase drop pays for the change in the allowed donor and bridge
ranges. No clipping or freezing is used, including on the crossing step. -/
theorem protected_step (h : Window s) (active : 1/2 ≤ s.d) :
    K (protect s) = trial s ∧ (protect s).d = phase s ∧
    Window (protect s) ∧ total (protect s) = total s ∧
    s.b < (protect s).b ∧ (protect s).d ≤ s.d-s.b/32 := by
  have d := phase_bounds (s := s) ⟨h.bridge,by linarith [h.tiny]⟩
    ⟨h.angle.1,by linarith [h.angle.2]⟩
  have t := torque h.bridge active h.angle.2
  have p (i) (hi : i ≠ 3) : 0 < trial s i := by
    linarith only [d.1,(donor_step h active i hi).1]
  obtain ⟨k,e,b⟩ := packed (s := s) (v := trial s)
    ⟨p 0 (by decide),p 1 (by decide),p 2 (by decide)⟩
  change (protect s).b = s.b + Vp s 3 / 32768 at b
  change (protect s).d = phase s at e
  change K (protect s) = trial s at k
  have x := bridge_growth h
  refine ⟨k,e,?_,by rw [total,k,conserved h.bridge],by linarith [x.1,h.bridge],by linarith⟩
  refine ⟨⟨by linarith [d.1],by linarith [d.2.1,h.angle.2]⟩,by linarith [x.1,h.bridge],
    by linarith only [h.room,x.2,b,e,t],?_⟩
  intro i hi
  rw [k,lower,upper,e]
  exact donor_step h active i hi


/-! ## Matched control and release -/

private lemma bulk_eq (k d : ℝ) :
    bulkStep k d = k+(R0 k*cos d-k/4)/32768 := by
  unfold bulkStep Spine.clr
  ring

private lemma bulk_range (hk : k ∈ Ioc (0:ℝ) 4) (d : ℝ) :
    bulkStep k d ∈ Ioc (0:ℝ) 4 := by
  have a := (R0_pos_lt_self _ hk.1).1
  have b := SettledLattice.R0_lt_half hk.1
  rw [bulk_eq]
  exact ⟨by linarith [hk.1,mul_le_mul_of_nonneg_left (neg_one_le_cos d) a.le],
    by linarith [hk.2,R0_lt_one k,mul_le_mul_of_nonneg_left (cos_le_one d) a.le]⟩

def Sound (s : State) := ∀ i, K s i ∈ Ioc (0:ℝ) 4

private lemma Window.sound (h : Window s) : Sound s := by
  intro i
  refine ⟨weight_pos h.bridge i,?_⟩
  by_cases e : i = 3
  · subst i; change s.b ≤ 4; linarith [h.tiny]
  exact (h.strong i e).2

theorem pure_step (h : Sound s) :
    K (release s) = localStep s ∧ (release s).d = phase s ∧
    (release s).b = bulkStep s.b s.d ∧ Sound (release s) := by
  have u (i : Fin 4) : localStep s i ∈ Ioc (0:ℝ) 4 := by
    fin_cases i
    · exact bulk_range (h 0) 0
    · exact bulk_range (h 1) 0
    · exact bulk_range (h 2) 0
    · exact bulk_range (h 3) s.d
  obtain ⟨k,d,b⟩ := packed (s := s) (v := localStep s) ⟨(u 0).1,(u 1).1,(u 2).1⟩
  exact ⟨k,d,b,fun i => by rw [release,k]; exact u i⟩

def path (f : State → State) (s : State) : ℕ → State
  | 0 => s
  | n+1 => f (path f s n)

structure Start (s : State) : Prop where
  angle : s.d ∈ Icc (π-1/2) (π-1/4)
  bridge : s.b ∈ Ioc (0:ℝ) (1/65536)
  core : ∀ i : Fin 4, i ≠ 3 → K s i ∈ Icc (25/8:ℝ) (31/8)

private lemma Start.window (h : Start s) : Window s := by
  refine ⟨⟨by linarith [h.angle.1,pi_gt_three],h.angle.2⟩,h.bridge.1,
    by linarith [h.bridge.2,h.angle.2,pi_lt_four],?_⟩
  intro i hi
  unfold lower upper
  exact ⟨by linarith [(h.core i hi).1,h.angle.2,pi_lt_four],
    by linarith [(h.core i hi).2,h.angle.2,pi_lt_four]⟩

/-- Opposition makes the bridge summable. The tail of the strength
budget is enough to bound *all* subsequent phase travel. -/
theorem trap (h : Start s) :
    let p := path release s
    ∀ n, Sound (p n) ∧ (p n).d ∈ Icc (π-1) (π-1/4) ∧
      s.d-(p n).d ≤ 32768*(s.b-(p n).b) ∧ (p n).b ≤ (131071/131072)^n*s.b ∧
      (∑ j ∈ Finset.range n, (p j).b) ≤ 131072*(s.b-(p n).b) := by
  intro p n
  induction n with
  | zero =>
    refine ⟨h.window.sound,⟨?_,h.angle.2⟩,?_,?_,?_⟩
    · change π-1 ≤ s.d; linarith [h.angle.1]
    all_goals simp [p,path]
  | succ n ih =>
    obtain ⟨ok,d,travel,b,sum⟩ := ih
    have k : (p n).b ∈ Ioc (0:ℝ) 4 := ok 3
    have u := phase_bounds (s := p n) k ⟨by linarith [d.1,pi_gt_three],by linarith [d.2]⟩
    have c : cos (p n).d ≤ 0 := cos_nonpos_of_pi_div_two_le_of_le
      (by linarith [d.1,pi_gt_three]) (by linarith [d.2,pi_gt_three])
    obtain ⟨_,a,t,good⟩ := pure_step ok
    change (p (n+1)).d = phase (p n) at a
    change (p (n+1)).b = bulkStep (p n).b (p n).d at t
    rw [bulk_eq] at t
    have decay : (p (n+1)).b ≤ 131071/131072*(p n).b := by
      linarith only [t,mul_nonpos_of_nonneg_of_nonpos (R0_pos_lt_self _ k.1).1.le c]
    have cap : s.d-(p (n+1)).d ≤ 32768*(s.b-(p (n+1)).b) := by
      linarith only [a,u.2.2,decay,travel]
    have pos : 0 < (p (n+1)).b := (good 3).1
    refine ⟨good,⟨by linarith only [cap,pos,h.bridge.2,h.angle.1],
      by linarith only [a,u.2.1,d.2]⟩,cap,?_,?_⟩
    · rw [pow_succ']; linarith only [b,decay]
    · rw [Finset.sum_range_succ]; linarith only [decay,sum]

theorem disconnection (h : Start s) :
    Tendsto (fun n => (path release s n).b) atTop (𝓝 0) ∧
    ∀ n, π/2 < (path release s n).d ∧ (path release s n).d < π := by
  have a := trap h
  refine ⟨squeeze_zero (fun n => ((a n).1 3).1.le) (fun n => (a n).2.2.2.1) ?_,fun n => ?_⟩
  · simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
      (show (0:ℝ) ≤ 131071/131072 by norm_num) (by norm_num)).mul_const s.b
  · exact ⟨by linarith [(a n).2.1.1,pi_gt_three],by linarith [(a n).2.1.2]⟩

/-- A safe release angle gives margin above the weak-link threshold.
The bulk step strengthens small bonds and cannot throw large ones
through the floor. -/
theorem independent (h : Sound s) (d : s.d ∈ Icc (0:ℝ) (1/2)) :
    let p := path release s
    (∀ n, Sound (p n) ∧ min s.b (1/2) ≤ (p n).b ∧
      (p n).d ∈ Icc (0:ℝ) (1/2) ∧ 7/8 ≤ cos (p n).d) ∧
    Tendsto (fun n => (p n).d) atTop (𝓝 0) := by
  intro p
  let m := min s.b (1/2)
  have a : 0 < m := lt_min (h 3).1 (by norm_num)
  have b : m ≤ 1/2 := min_le_right _ _
  have cosine {x : ℝ} (hx : x ∈ Icc (0:ℝ) (1/2)) : 7/8 ≤ cos x := by
    nlinarith [hx.1,hx.2,one_sub_sq_div_two_le_cos (x := x)]
  have inv (n : ℕ) : Sound (p n) ∧ m ≤ (p n).b ∧ (p n).d ∈ Icc (0:ℝ) (1/2) := by
    induction n with
    | zero => exact ⟨h,min_le_left _ _,d⟩
    | succ n ih =>
      obtain ⟨ok,y,g⟩ := ih
      obtain ⟨_,e,t,w⟩ := pure_step ok
      have k : (p n).b ∈ Ioc (0:ℝ) 4 := ok 3
      have l := phase_bounds (s := p n) k ⟨g.1,by linarith [g.2,pi_gt_three]⟩
      have y1 : (p (n+1)).d = phase (p n) := e
      refine ⟨w,?_,by rw [y1]; exact ⟨l.1,l.2.1.trans g.2⟩⟩
      change (p (n+1)).b = _ at t
      rw [t,bulk_eq]
      have r := (R0_pos_lt_self _ k.1).1
      have c := mul_le_mul_of_nonneg_left (cosine g) r.le
      by_cases small : (p n).b ≤ 1
      · linarith [(small_ratio ⟨k.1,small⟩).1]
      · linarith
  have upper (n : ℕ) : (p n).d ≤ (1-m/8)^n*s.d := by
    induction n with
    | zero => simp [p,path]
    | succ n ih =>
      obtain ⟨ok,y,g⟩ := inv n
      have v : 0 < (p n).b := (ok 3).1
      have t : (p (n+1)).d = phase (p n) := (pure_step ok).2.1
      have x := sine_half g.1 (by linarith [g.2,pi_gt_three])
      rw [t,phase,rotation,pow_succ',mul_assoc]
      have i := mul_le_mul_of_nonneg_left ih (by linarith : 0 ≤ 1-m/8)
      linarith only [i,mul_le_mul y x (by linarith [g.1]) v.le]
  refine ⟨fun n => ⟨(inv n).1,(inv n).2.1,(inv n).2.2,cosine (inv n).2.2⟩,
    squeeze_zero (fun n => (inv n).2.2.1) upper ?_⟩
  simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
    (show 0 ≤ 1-m/8 by linarith) (by linarith)).mul_const s.d


/-- Use protection only until the first crossing. A uniform lower
bound on torque before the crossing gives a finite stopping time. -/
theorem crossing (h : Start s) :
    let p := path protect s
    ∃ N : ℕ, (p N).d ≤ 1/2 ∧
      (∀ n < N, 1/2 < (p n).d ∧ K (p (n+1)) = trial (p n) ∧ (p n).b < (p (n+1)).b) ∧
      ∀ n ≤ N, Window (p n) ∧ total (p n) = total s ∧ s.b ≤ (p n).b ∧
        (p n).d ≤ s.d - n*(s.b/32) := by
  intro p
  have bound (n : ℕ) (pre : ∀ i < n, 1/2 < (p i).d) :
      Window (p n) ∧ total (p n) = total s ∧ s.b ≤ (p n).b ∧
        (p n).d ≤ s.d - n*(s.b/32) := by
    induction n with
    | zero => exact ⟨h.window,rfl,le_rfl,by simp [p,path]⟩
    | succ n ih =>
      obtain ⟨a,b,c,d⟩ := ih fun i hi => pre i (Nat.lt_succ_of_lt hi)
      obtain ⟨_,_,w,z,l,t⟩ := protected_step a (pre n (Nat.lt_succ_self _)).le
      refine ⟨w,z.trans b,c.trans l.le,?_⟩
      change (p (n+1)).d ≤ _ at t
      push_cast
      linarith
  have hit : ∃ n, (p n).d ≤ 1/2 := by
    by_contra! never
    obtain ⟨n,hn⟩ := exists_nat_gt (s.d/(s.b/32))
    rw [div_lt_iff₀ (by linarith [h.bridge.1] : 0 < s.b/32)] at hn
    linarith only [hn,never n,(bound n (fun i _ => never i)).2.2.2]
  let N := Nat.find hit
  have pre (n) (hn : n < N) : 1/2 < (p n).d := not_le.mp (Nat.find_min hit hn)
  have ok (n) (hn : n ≤ N) := bound n fun i hi => pre i (hi.trans_le hn)
  refine ⟨N,Nat.find_spec hit,fun n hn => ?_,ok⟩
  have e := protected_step (ok n hn.le).1 (pre n hn).le
  exact ⟨pre n hn,e.1,e.2.2.2.2.1⟩

/-- Identical initial states and time scales. The switch is to ordinary
unprojected CLR with no spectral force or connectivity floor. -/
theorem scaffolding (h : Start s) :
    rotation s < 0 ∧ Tendsto (fun n => (path release s n).b) atTop (𝓝 0) ∧
    ∃ N : ℕ,
              let p := path protect s
              let q := path release (p N)
              (∀ n ≤ N, total (p n) = total s ∧ s.b ≤ (p n).b) ∧
              (∀ n, K (q (n+1)) = localStep (q n) ∧ s.b ≤ (q n).b ∧ 7/8 ≤ cos (q n).d) ∧
              Tendsto (fun n => (q n).d) atTop (𝓝 0) := by
  have torque0 := sin_pos_of_pos_of_lt_pi (show 0 < s.d by linarith [h.angle.1,pi_gt_three])
    (by linarith [h.angle.2])
  obtain ⟨N,d,_,w⟩ := crossing h
  obtain ⟨box,_,b,_⟩ := w N le_rfl
  obtain ⟨keep,align⟩ := independent box.sound ⟨box.angle.1,d⟩
  refine ⟨mul_neg_of_neg_of_pos (by linarith [h.bridge.1] : -2*s.b < 0) torque0,
    (disconnection h).1,N,?_⟩
  intro p q
  refine ⟨fun n hn => ⟨(w n hn).2.1,(w n hn).2.2.1⟩,fun n => ?_,align⟩
  exact ⟨(pure_step (keep n).1).1,(le_min b (by linarith [h.bridge.2])).trans (keep n).2.1,
    (keep n).2.2.2⟩

def exampleStart : State :=
  ⟨⟨10/3,13/4,7/2,by norm_num,by norm_num,by norm_num⟩,1/65536,π-1/4⟩

theorem example_valid : Start exampleStart ∧ exampleStart.q.u < exampleStart.q.v := by
  refine ⟨⟨?_,?_,?_⟩,by norm_num [exampleStart]⟩
  · simp only [exampleStart,mem_Icc]; constructor <;> linarith
  · norm_num [exampleStart]
  · intro i hi
    fin_cases i <;> norm_num [K,exampleStart,Matrix.cons_val_two,Matrix.cons_val_three] at *
    exact hi rfl


/-! ## Moving unequal hubs -/

private lemma response {x y : ℝ} (hx : x ∈ DirectionalCapture.Str)
    (hy : y ∈ DirectionalCapture.Str) (lt : x < y) :
    R0 y - R0 x ≤ 4/25*(y-x) := by
  have inc := Icc_subset_Icc hx.1 hy.2
  obtain ⟨z,hz,h⟩ := exists_hasDerivAt_eq_slope R0 DirectionalCapture.susceptibility lt
    (fun z _ => continuous_R0.continuousAt.continuousWithinAt)
    (fun z h => hasDerivAt_R0 z (by linarith [h.1,hx.1]))
  rw [← (eq_div_iff (sub_ne_zero.mpr lt.ne')).mp h]
  exact mul_le_mul_of_nonneg_right (DirectionalCapture.strong_bounds
    (inc (Ioo_subset_Icc_self hz))).2.2.2 (sub_pos.mpr lt).le

private lemma score_gap (h : Window s) (lt : s.q.u < s.q.v) :
    scores s.q s.b 1 - scores s.q s.b 2 ≤ (s.q.v-s.q.u)/100 := by
  let z := eigen s.q s.b
  let u := left s.q z
  let v := right s.q z
  have d : 15 ≤ det s.q z := (offsets h).1
  have r : 0 < det s.q z := by linarith
  have a : u ∈ Ioc (0:ℝ) (2*s.b) := (offsets h).2.1
  have c : v ∈ Ioc (0:ℝ) (2*s.b) := (offsets h).2.2
  have eq : u-v = z*(s.q.v-s.q.u)/det s.q z := by unfold u v left right; ring
  have e : u-v ≤ (s.q.v-s.q.u)/100 := by
    rw [eq,div_le_iff₀ r]
    have y : z ≤ 2*s.b := (root_spec s.q h.small).2.2.1
    nlinarith [mul_le_mul_of_nonneg_right
      (show z ≤ det s.q z/100 by linarith [h.tiny]) (sub_pos.mpr lt).le]
  have m : 1 ≤ normSq s.q z := by
    unfold normSq
    linarith [sq_nonneg (1+left s.q z),sq_nonneg (1+right s.q z),sq_nonneg (3+excess s.q z)]
  change u^2/normSq s.q z-v^2/normSq s.q z ≤ _
  rw [← sub_div,div_le_iff₀ (by linarith : 0 < normSq s.q z)]
  have f := mul_le_mul e (show u+v ≤ 1 by linarith [a.2,c.2,h.tiny])
    (by linarith [a.1,c.1]) (by linarith)
  nlinarith [mul_le_mul_of_nonneg_left m (show 0 ≤ (s.q.v-s.q.u)/100 by linarith)]

/-- The gap contracts and cannot reverse. No fixed hub sum or monotone
absolute curvature coefficient is assumed. -/
theorem hub_contraction (h : Window s) (active : 1/2 ≤ s.d) (lt : s.q.u < s.q.v) :
    let t := protect s
    0 < t.q.v-t.q.u ∧ t.q.v-t.q.u ≤ (1-1/819200)*(s.q.v-s.q.u) := by
  intro t
  have e := (protected_step h active).1
  have u : s.q.u ∈ DirectionalCapture.Str := h.strong 1 (by decide)
  have v : s.q.v ∈ DirectionalCapture.Str := h.strong 2 (by decide)
  have m := R0_strictMonoOn.monotoneOn (show s.q.u ∈ Ici 0 from s.q.hu.le)
    (show s.q.v ∈ Ici 0 from s.q.hv.le) lt.le
  have z := (R0_pos_lt_self _ s.q.hu).1
  have a := (spectral_box h).1 2 (by decide)
  have g := (hub_order s.q h.small).mpr lt
  have l : 0 ≤ 1-price s+2*scores s.q s.b 2 := by linarith [(price_range h).2,a.1]
  have k : 1-price s+2*scores s.q s.b 2 ≤ 13/10 := by linarith [(price_range h).1,a.2,h.tiny]
  have eq : t.q.v-t.q.u = s.q.v-s.q.u +
      ((R0 s.q.v-R0 s.q.u)*(1-price s+2*scores s.q s.b 2) -
      (s.q.v-s.q.u)/4 - 2*R0 s.q.u*(scores s.q s.b 1-scores s.q s.b 2))/32768 := by
    change K (protect s) 2-K (protect s) 1 = _
    rw [e]
    simp [trial,Vp,live,M,G,price,bulk,Spine.clr,mobility,coreMob,K,Matrix.cons_val_two]
    ring
  rw [eq]
  have f := mul_le_mul (response u v lt) k l (by linarith)
  have i := mul_le_mul (R0_lt_one s.q.u).le (score_gap h lt) (sub_pos.mpr g).le (by norm_num)
  exact ⟨by linarith only [i,lt,mul_nonneg (sub_nonneg.mpr m) l],
    by linarith only [f,lt,mul_pos z (sub_pos.mpr g)]⟩


/-- The asymptotic correction also depends on the changing hub sum
and back weight. This is an exact test for a decrease, independent
of which step takes one core to the other. -/
def capacity (q : Core) := (q.u+q.v) - (q.v-q.u)^2/(4*q.a+q.u+q.v)

theorem penalty_test (p q : Core) : penalty q < penalty p ↔ capacity p < capacity q := by
  have a (x : Core) : 0 < det x 0 := by
    have i := x.ha
    have j := x.hu
    have k := x.hv
    simp only [det,sub_zero]
    positivity
  have c (x : Core) : 0 < 4*x.a+x.u+x.v := by linarith [x.ha,x.hu,x.hv]
  have e (x : Core) : capacity x = 4*det x 0/(4*x.a+x.u+x.v) := by
    have := c x
    unfold capacity det
    field_simp
    ring
  rw [e p,e q,penalty,penalty,div_lt_div_iff₀ (a q) (a p),div_lt_div_iff₀ (c p) (c q)]
  constructor <;> intro h <;> linarith

/-! ## Continuous work on the same reduced model -/

def gap (s : State) := eigen s.q s.b
def mode (s : State) := PawConnectivityThreshold.unit s.q s.b
def diff (s : State) := bondDiff graph (mode s)

private lemma cross (s : State) (h : Window s) (y : V) :
    gap s * ∑ i, mode s i*y i = ∑ i, K s i * diff s i * bondDiff graph y i := by
  have v : IsLaplacianEigenpair (net s.q s.b) (gap s) (mode s) :=
    (simple s.q h.small).2.2.1
  conv_lhs =>
    rw [Finset.mul_sum]
    arg 2
    ext i
    rw [← mul_assoc,← v i]
  simp [Fin.sum_univ_four,weightedLaplacianApply,diff,bondDiff,graph,net,K,
    Matrix.cons_val_two,Matrix.cons_val_three]
  ring

/-- The exact secant law holds between any two points of the window. -/
theorem secant {t : State} (hs : Window s) (ht : Window t) :
    (gap t-gap s)*(∑ i, mode t i*mode s i) =
      ∑ i, (K t i-K s i)*diff t i*diff s i := by
  have a := cross t ht (mode s)
  have b := cross s hs (mode t)
  rw [sub_mul,a,show (∑ i, mode t i*mode s i) = ∑ i, mode s i*mode t i from
    Finset.sum_congr rfl fun _ _ => mul_comm _ _,b,← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun _ _ => by unfold diff; ring


private lemma overlap {t : State} (hs : Window s) (ht : Window t) :
    1/16 ≤ ∑ i, mode t i*mode s i := by
  have side {r : State} (h : Window r) :
      0 < mode r 0 ∧ 0 < mode r 1 ∧ 1/4 ≤ mode r 2 ∧ mode r 3 < 0 := by
    let z := eigen r.q r.b
    have a : left r.q z ∈ Ioc (0:ℝ) (2*r.b) := (offsets h).2.1
    have c : right r.q z ∈ Ioc (0:ℝ) (2*r.b) := (offsets h).2.2
    have e : excess r.q z ∈ Ioc (0:ℝ) (1/25) := by
      unfold excess
      exact ⟨add_pos a.1 c.1,by linarith [h.tiny,a.2,c.2]⟩
    have m : normSq r.q z ≤ 16 := by
      unfold normSq
      nlinarith only [a.1,c.1,e.1,e.2,show left r.q z ≤ 1/50 by linarith [h.tiny,a.2],
        show right r.q z ≤ 1/50 by linarith [h.tiny,c.2]]
    have p : 0 < normSq r.q z := by unfold normSq; positivity
    have d := sqrt_pos.mpr p
    have u : √(normSq r.q z) ≤ 4 := by nlinarith [sq_sqrt p.le]
    exact ⟨div_pos (show 0 < 1+left r.q z by linarith [a.1]) d,
      div_pos (show 0 < 1+right r.q z by linarith [c.1]) d,
      (le_div_iff₀ d).mpr (by change 1/4 * √(normSq r.q z) ≤ 1; linarith),
      div_neg_of_neg_of_pos (show -(3+excess r.q z) < 0 by linarith [e.1]) d⟩
  obtain ⟨a,b,c,d⟩ := side ht
  obtain ⟨e,f,g,k⟩ := side hs
  rw [Fin.sum_univ_four]
  linarith only [mul_pos a e,mul_pos b f,mul_le_mul c g (by norm_num) (by linarith),
    mul_pos_of_neg_of_neg d k]

private lemma gap_bound {t : State} (hs : Window s) (ht : Window t) :
    |gap t-gap s| ≤ 64 * ∑ i, |K t i-K s i| := by
  have u {r : State} (h : Window r) (i : Fin 4) : |diff r i| ≤ 2 := by
    have e : scores r.q r.b i ≤ 2 := by
      by_cases hi : i = 3
      · subst i; linarith [(spectral_box h).2.2]
      · linarith [((spectral_box h).1 i hi).2,h.tiny]
    rw [edge_scores] at e
    change diff r i ^ 2 ≤ 2 at e
    nlinarith [sq_abs (diff r i)]
  have v := overlap hs ht
  have z : |(gap t-gap s)*(∑ i, mode t i*mode s i)| ≤ 4*∑ i, |K t i-K s i| := by
    rw [secant hs ht,Finset.mul_sum]
    apply (Finset.abs_sum_le_sum_abs _ _).trans
    refine Finset.sum_le_sum fun i _ => ?_
    rw [abs_mul,abs_mul]
    have a := mul_le_mul (u ht i) (u hs i) (abs_nonneg _) (by norm_num)
    linarith only [mul_le_mul_of_nonneg_left a (abs_nonneg (K t i-K s i))]
  rw [abs_mul,abs_of_nonneg (by linarith : 0 ≤ ∑ i, mode t i*mode s i)] at z
  linarith only [z,mul_le_mul_of_nonneg_left v (abs_nonneg (gap t-gap s))]


variable {p : ℝ → State} {τ : ℝ} {v : V}

def Velocity (p : ℝ → State) (v : V) (τ : ℝ) :=
  ∀ i, HasDerivAt (fun t => K (p t) i) (v i) τ

private lemma mode_limit (hw : ∀ᶠ t in 𝓝 τ, Window (p t)) (hv : Velocity p v τ) (i : Fin 4) :
    ContinuousAt (fun t => mode (p t) i) τ := by
  have h := hw.self_of_nhds
  have w (j) := (hv j).continuousAt
  have g : ContinuousAt (fun t => gap (p t)) τ := by
    have e : ContinuousAt (fun t => 64 * ∑ j, |K (p t) j-K (p τ) j|) τ :=
      continuousAt_const.mul (show ContinuousAt (fun t => ∑ j, |K (p t) j-K (p τ) j|) τ from
        tendsto_finsetSum Finset.univ fun j _ => (((w j).sub continuousAt_const).abs).tendsto)
    have r := e.tendsto
    simp only [sub_self,abs_zero,Finset.sum_const_zero,mul_zero] at r
    rw [ContinuousAt,tendsto_iff_norm_sub_tendsto_zero]
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds r
      (Eventually.of_forall fun _ => norm_nonneg _) (hw.mono fun _ u => by
        rw [Real.norm_eq_abs]; exact gap_bound h u)
  have a : ContinuousAt (fun t => (p t).q.a) τ := w 0
  have b : ContinuousAt (fun t => (p t).q.u) τ := w 1
  have c : ContinuousAt (fun t => (p t).q.v) τ := w 2
  have d : ContinuousAt (fun t => det (p t).q (gap (p t))) τ := by unfold det; fun_prop
  have nz : det (p τ).q (gap (p τ)) ≠ 0 := by
    have x : 15 ≤ det (p τ).q (gap (p τ)) := (offsets h).1
    linarith
  have l : ContinuousAt (fun t => left (p t).q (gap (p t))) τ := by
    unfold left; exact ContinuousAt.div (by fun_prop) d nz
  have r : ContinuousAt (fun t => right (p t).q (gap (p t))) τ := by
    unfold right; exact ContinuousAt.div (by fun_prop) d nz
  have e : ContinuousAt (fun t => excess (p t).q (gap (p t))) τ := l.add r
  have m : ContinuousAt (fun t => normSq (p t).q (gap (p t))) τ := by unfold normSq; fun_prop
  have y : ContinuousAt (fun t => vec (p t).q (gap (p t)) i) τ := by
    fin_cases i
    · exact continuousAt_const.add l
    · exact continuousAt_const.add r
    · exact continuousAt_const
    · exact (continuousAt_const.add e).neg
  have mp : 0 < normSq (p τ).q (gap (p τ)) := by unfold normSq; positivity
  exact y.div m.sqrt (sqrt_pos.mpr mp).ne'

/-- Hellmann–Feynman for simultaneous motion, obtained by a secant
limit. No differentiability hypothesis on an eigenbranch is needed. -/
theorem moving_gap (hw : ∀ᶠ t in 𝓝 τ, Window (p t)) (hv : Velocity p v τ) :
    HasDerivAt (fun t => gap (p t)) (∑ i, v i * scores (p τ).q (p τ).b i) τ := by
  have h := hw.self_of_nhds
  have d (i) : ContinuousAt (fun t => diff (p t) i) τ :=
    (mode_limit hw hv (graph.src i)).sub (mode_limit hw hv (graph.dst i))
  have f : ContinuousAt (fun t => ∑ i, mode (p t) i * mode (p τ) i) τ :=
    tendsto_finsetSum Finset.univ fun i _ => ((mode_limit hw hv i).mul continuousAt_const).tendsto
  have norm : (∑ i, mode (p τ) i * mode (p τ) i) = 1 := by
    simp only [← sq]
    exact (simple (p τ).q h.small).2.2.2.2.2.1
  have a := tendsto_finsetSum Finset.univ fun i _ =>
    (((hasDerivAt_iff_tendsto_slope.mp (hv i)).mul
      ((d i).tendsto.mono_left (nhdsWithin_le_nhds (s := {τ}ᶜ)))).mul_const (diff (p τ) i))
  have z := a.div (f.tendsto.mono_left nhdsWithin_le_nhds) (by rw [norm]; norm_num)
  rw [norm,div_one] at z
  have eq : (∑ i, v i*diff (p τ) i*diff (p τ) i) =
      ∑ i, v i*scores (p τ).q (p τ).b i :=
    Finset.sum_congr rfl fun i _ => by rw [edge_scores,sq,mul_assoc]; rfl
  rw [eq] at z
  apply hasDerivAt_iff_tendsto_slope.mpr
  refine z.congr' ?_
  filter_upwards [hw.filter_mono nhdsWithin_le_nhds] with t ht
  have o := overlap h ht
  rw [Pi.div_apply,slope_def_field,div_eq_iff (by linarith : (∑ i, mode (p t) i * mode (p τ) i) ≠ 0),
    div_mul_eq_mul_div,secant h ht,Finset.sum_div]
  exact Finset.sum_congr rfl fun i _ => by rw [slope_def_field]; ring


def angles (s : State) : V := ![0,0,0,-s.d]
def capital (s : State) := freeCapital graph 8 (angles s) (K s) + 2*gap s
def power (s : State) := 2*(s.b*sin s.d)^2 +
  (∑ i, M s i*(G s i-price s)^2)/4096

private lemma reduced (s : State) :
    capital s = K s 0 + K s 1 + K s 2 + K s 3*cos s.d -
      (∑ i, clrCost 8 (K s i)) + 2*gap s := by
  simp [capital,freeCapital,Fin.sum_univ_four,bondDiff,graph,angles,Matrix.cons_val_two,
    Matrix.cons_val_three]

private lemma derivative (hw : ∀ᶠ t in 𝓝 τ, Window (p t)) (hv : Velocity p v τ)
    (hd : HasDerivAt (fun t => (p t).d) (rotation (p τ)) τ) :
    HasDerivAt (fun t => capital (p t)) (2*((p τ).b*sin (p τ).d)^2 + pairing (G (p τ)) v) τ := by
  have h := hw.self_of_nhds
  have a := (((hv 0).add (hv 1)).add (hv 2)).add ((hv 3).mul hd.cos)
  have c := HasDerivAt.sum (u := Finset.univ) fun i _ =>
    (clrCost_hasDerivAt 8 _ (weight_pos h.bridge i)).comp τ (hv i)
  have e := (a.sub c).add ((moving_gap hw hv).const_mul 2)
  simp_rw [reduced]
  refine e.congr_deriv ?_
  have b : G (p τ) 3 = cos (p τ).d-clrCostSlope 8 (K (p τ) 3)+2*scores (p τ).q (p τ).b 3 := rfl
  simp only [pairing,Fin.sum_univ_four,core_eq (p τ) 0 (by decide),core_eq (p τ) 1 (by decide),
    core_eq (p τ) 2 (by decide),b,base,costForce,cos_zero,rotation]
  simp only [show K (p τ) 3 = (p τ).b by rfl]
  ring

/-- Exact instantaneous balance for the continuous reduced system.
The two terms are phase production and the full metric variance. -/
theorem joint_ascent (hw : ∀ᶠ t in 𝓝 τ, Window (p t))
    (hv : Velocity p (fun i => Vp (p τ) i/4096) τ)
    (hd : HasDerivAt (fun t => (p t).d) (rotation (p τ)) τ) :
    HasDerivAt (fun t => total (p t)) 0 τ ∧
    HasDerivAt (fun t => capital (p t)) (power (p τ)) τ ∧
    0 ≤ deriv (fun t => capital (p t)) τ := by
  have h := hw.self_of_nhds
  have m := mpos h.bridge
  have a := HasDerivAt.sum (u := Finset.univ) fun i _ => hv i
  rw [← Finset.sum_div,projected h.bridge,total_zero m,zero_div] at a
  have e := derivative hw hv hd
  have z : pairing (G (p τ)) (fun i => Vp (p τ) i/4096) =
      pairing (G (p τ)) (Vp (p τ))/4096 := by
    rw [pairing,pairing,Finset.sum_div]
    exact Finset.sum_congr rfl fun _ _ => by ring
  rw [z,projected h.bridge,projected_work m] at e
  refine ⟨a,e,?_⟩
  rw [e.deriv]
  exact add_nonneg (by positivity) (div_nonneg
    (Finset.sum_nonneg fun i _ => mul_nonneg (m i).le (sq_nonneg _)) (by norm_num))


/-! ## A counterexample to inferring a cheaper bridge from closer hubs -/

def testState : State :=
  ⟨⟨25/8,15/4,15/4+1/1000,by norm_num,by norm_num,by norm_num⟩,1/65536,π-1/4⟩

private lemma back_gain (h : Window s) (i : Fin 4) (hi : i ≠ 3)
    (wide : 1/2 ≤ K s i-K s 0) :
    1/50-2*s.b ≤ Vp s 0 - Vp s i := by
  have a := h.strong 0 (by decide)
  have c := h.strong i hi
  have lt : K s 0 < K s i := by linarith
  have m := R0_strictMonoOn.monotoneOn (show K s 0 ∈ Ici 0 from (weight_pos h.bridge 0).le)
    (show K s i ∈ Ici 0 from (weight_pos h.bridge i).le) lt.le
  have l := price_range h
  have u := mul_le_mul (response a c lt) (show 1-price s ≤ 5/4 by linarith [l.1])
    (by linarith [l.2]) (by linarith)
  have z := mul_le_mul (R0_lt_one (K s i)).le ((spectral_box h).1 i hi).2
    ((spectral_box h).1 i hi).1 (by norm_num)
  have t := mul_nonneg (mpos h.bridge 0).le ((spectral_box h).1 0 (by decide)).1
  rw [m_eq] at t
  have form (j : Fin 4) (hj : j ≠ 3) :
      Vp s j = R0 (K s j)*(1-price s)+2*R0 (K s j)*scores s.q s.b j-K s j/4 := by
    have e : bulk s.q 8 s.d s.b j = Spine.clr 1 (8:ℝ)⁻¹ 0 (K s j) := by
      fin_cases j <;> first | rfl | exact (hj rfl).elim
    change bulk s.q 8 s.d s.b j + M s j*(2*scores s.q s.b j-price s) = _
    rw [e,m_eq,Spine.clr,cos_zero]
    ring
  rw [form 0 (by decide),form i hi]
  linarith only [u,wide,z,t]

/-- On this actual first step the heavier hub sheds weight and the
hubs converge. Nevertheless the leading finite-bridge penalty rises,
because the hub sum falls by more than the entire imbalance correction. -/
theorem penalty_rises :
    let s := testState
    let t := protect s
    Start s ∧ t.q.v < s.q.v ∧ 0 < t.q.v-t.q.u ∧ t.q.v-t.q.u < s.q.v-s.q.u ∧
      penalty s.q < penalty t.q := by
  intro s t
  have h : Start s := by
    refine ⟨?_,?_,?_⟩
    · simp only [s,testState,mem_Icc]; constructor <;> linarith
    · norm_num [s,testState]
    · intro i hi
      fin_cases i <;> norm_num [s,testState,K,Matrix.cons_val_two,Matrix.cons_val_three] at *
      exact hi rfl
  have w := h.window
  have a : 1/2 ≤ s.d := by simp only [s,testState]; linarith [pi_gt_three]
  have l : s.q.u < s.q.v := by norm_num [s,testState]
  obtain ⟨k,_,_,eq,b,_⟩ := protected_step w a
  obtain ⟨gap0,gap1⟩ := hub_contraction w a l
  have x := back_gain w 1 (by decide) (by norm_num [s,testState,K])
  have y := back_gain w 2 (by decide) (by norm_num [s,testState,K,Matrix.cons_val_two])
  have z := (bridge_growth w).2
  have tot := total_zero (mpos w.bridge) (G s)
  rw [← projected w.bridge,Fin.sum_univ_four] at tot
  have pos : 1/100 ≤ Vp s 0 := by linarith only [x,y,z,tot,show s.b = 1/65536 by rfl]
  have delta : t.q.a = s.q.a + Vp s 0/32768 := congrFun k 0
  have diff : t.q.v-t.q.u < s.q.v-s.q.u := by
    change t.q.v-t.q.u ≤ _ at gap1
    linarith
  have sum : t.q.a+t.q.u+t.q.v+t.b = s.q.a+s.q.u+s.q.v+s.b := by
    rw [total,total,Fin.sum_univ_four,Fin.sum_univ_four] at eq
    exact eq
  change s.b < t.b at b
  have lower : s.q.u+s.q.v - 1/10000000 ≤ capacity s.q := by
    norm_num [capacity,s,testState]
  have up : capacity t.q ≤ t.q.u+t.q.v := by
    unfold capacity
    exact sub_le_self _ (div_nonneg (sq_nonneg _) (by linarith [t.q.ha,t.q.hu,t.q.hv]))
  exact ⟨h,by linarith only [sum,b,delta,pos,diff],gap0,diff,
    (penalty_test t.q s.q).mpr (by linarith only [lower,up,sum,b,delta,pos])⟩


/-! ## After release the bridge grows beyond its initial scale -/

theorem lasting (h : Sound s) (d : s.d ∈ Icc (0:ℝ) (1/2)) :
    ∀ᶠ n in atTop, 1/2 ≤ (path release s n).b := by
  let p := path release s
  have keep := (independent h d).1
  have grow (n : ℕ) (small : (p n).b ≤ 1/2) :
      (1+1/524288)*(p n).b ≤ (p (n+1)).b := by
    have x : (p n).b ∈ Ioc (0:ℝ) 4 := (keep n).1 3
    have a := (small_ratio (k := (p n).b) ⟨x.1,by linarith⟩).1
    have b : 7/8 ≤ cos (p n).d := (keep n).2.2.2
    have e : (p (n+1)).b = bulkStep (p n).b (p n).d := (pure_step (keep n).1).2.2.1
    rw [e,bulk_eq]
    linarith only [a,x.1,mul_le_mul_of_nonneg_left b (R0_pos_lt_self _ x.1).1.le]
  have hit : ∃ n, 1/2 ≤ (p n).b := by
    by_contra! miss
    have increase (n : ℕ) : s.b+n*(s.b/524288) ≤ (p n).b := by
      induction n with
      | zero => simp [p,path]
      | succ n ih =>
        have x : 0 < s.b := (h 3).1
        have y : 0 ≤ (n:ℝ)*(s.b/524288) := by positivity
        push_cast
        linarith only [ih,y,grow n (miss n).le]
    obtain ⟨n,hn⟩ := exists_nat_gt ((1/2:ℝ)/(s.b/524288))
    have x : 0 < s.b := (h 3).1
    rw [div_lt_iff₀ (by positivity)] at hn
    linarith only [increase n,miss n,hn,x]
  obtain ⟨n,a⟩ := hit
  have m := (independent (keep n).1 (keep n).2.2.1).1
  filter_upwards [eventually_ge_atTop n] with i hi
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hi
  have e : p (n+j) = path release (p n) j := by
    clear hi
    induction j with
    | zero => rfl
    | succ j ih => exact congrArg release ih
  change 1/2 ≤ (p (n+j)).b
  rw [e]
  exact (le_min a le_rfl).trans (m j).2.1


/-! ## Ablation: keep the budget projection, remove only the price -/

def neutralForce (s : State) := forces s.q 8 s.d 0 (coreForce s.q 8) s.b
def neutralMean (s : State) := mean (M s) (neutralForce s)
def neutralTrial (s : State) : V := fun i =>
  K s i + live s.q true 8 s.d 0 s.b i / 32768
def neutral (s : State) := pack s (neutralTrial s)

private lemma neutral_eq (h : Window s) (i : Fin 4) :
    neutralTrial s i = K s i+R0 (K s i)*(neutralForce s i-neutralMean s)/32768 := by
  rw [neutralTrial,live_law s.q (by norm_num) h.bridge,← m_eq]
  rfl

private lemma neutral_core (s : State) (i : Fin 4) (hi : i ≠ 3) :
    neutralForce s i = base (K s i) := by
  rw [neutralForce,forces,zero_mul,add_zero]
  fin_cases i <;> first | rfl | exact (hi rfl).elim

private lemma neutral_bridge (h : Window s) (hd : π-1 ≤ s.d) :
    neutralForce s 3 ∈ Icc (-2:ℝ) (-1) := by
  have c : cos s.d ≤ -1/2 := by
    have y := one_sub_sq_div_two_le_cos (x := π-s.d)
    rw [cos_pi_sub] at y
    nlinarith [h.angle.2]
  have a := small_ratio (k := s.b) ⟨h.bridge,by linarith [h.tiny]⟩
  have r : 0 < 8*R0 s.b := by linarith [a.1,h.bridge]
  have l : 1/2 ≤ clrCostSlope 8 s.b := (le_div_iff₀ r).mpr (by linarith [a.2])
  have u : clrCostSlope 8 s.b ≤ 2/3 := (div_le_iff₀ r).mpr (by linarith [a.1])
  rw [neutralForce,forces,zero_mul,add_zero]
  change cos s.d-clrCostSlope 8 s.b ∈ _
  exact ⟨by linarith [neg_one_le_cos s.d],by linarith⟩

private lemma neutral_band (h : Window s) (hd : π-1 ≤ s.d) :
    base (upper s)-s.b ≤ neutralMean s ∧ neutralMean s ≤ base (lower s) := by
  have hp := mpos h.bridge
  have d : 0 < ∑ i, M s i := Finset.sum_pos (fun i _ => hp i) Finset.univ_nonempty
  have w := neutral_bridge h hd
  constructor
  · have low (i : Fin 4) (hi : i ≠ 3) : M s i*base (upper s) ≤ M s i*neutralForce s i := by
      rw [neutral_core s i hi]
      exact mul_le_mul_of_nonneg_left (base_anti (weight_pos h.bridge i) (h.core i hi).2) (hp i).le
    have vol (i : Fin 4) (hi : i ≠ 3) : 4/5 < M s i := by
      rw [m_eq]; exact (DirectionalCapture.strong_bounds (h.strong i hi)).1
    have sum : 2 ≤ ∑ i, M s i := by
      rw [Fin.sum_univ_four]
      linarith [vol 0 (by decide),vol 1 (by decide),vol 2 (by decide),hp 3]
    have b : M s 3 ≤ s.b/2 := (SettledLattice.R0_lt_half h.bridge).le
    have e : base (upper s)-neutralForce s 3 ≤ 3 := by
      linarith [w.1,(base_band (margins h).2).2]
    have z := mul_le_mul_of_nonneg_left sum h.bridge.le
    rw [neutralMean,mean,le_div_iff₀ d,Fin.sum_univ_four,Fin.sum_univ_four]
    rw [Fin.sum_univ_four] at z
    linarith only [low 0 (by decide),low 1 (by decide),low 2 (by decide),z,b,h.bridge,
      mul_le_mul_of_nonneg_left e (hp 3).le]
  · rw [neutralMean,mean,div_le_iff₀ d,Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [mul_comm (base _)]
    apply mul_le_mul_of_nonneg_left _ (hp i).le
    by_cases hi : i = 3
    · subst i; linarith [w.2,(base_band (margins h).1).1]
    rw [neutral_core s i hi]
    exact base_anti (by linarith [(margins h).1.1]) (h.core i hi).1

private lemma neutral_step (h : Window s) (hd : π-1 ≤ s.d) :
    Window (neutral s) ∧ total (neutral s) = total s ∧
    (neutral s).b ≤ 131071/131072*s.b ∧ s.d-(neutral s).d ≤ s.b/4 := by
  have a := neutral_band h hd
  have r := neutral_bridge h hd
  have d := phase_bounds (s := s) ⟨h.bridge,by linarith [h.tiny]⟩
    ⟨h.angle.1,by linarith [h.angle.2]⟩
  have t := torque h.bridge (by linarith [pi_gt_three]) h.angle.2
  have c (i : Fin 4) (hi : i ≠ 3) :
      neutralTrial s i ∈ Icc (3+phase s/256) (4-phase s/256) := by
    obtain ⟨x,y⟩ := h.core i hi
    have wp := weight_pos h.bridge i
    have p := (R0_pos_lt_self _ wp).1
    have m := (compare (by linarith [(margins h).1.1] : 0 < lower s) x).1
    have n := (compare wp y).2
    have u := mul_le_mul_of_nonneg_left a.2 p.le
    have v := mul_le_mul_of_nonneg_left a.1 p.le
    have z := mul_le_mul_of_nonneg_right (R0_lt_one (K s i)).le h.bridge.le
    rw [neutral_eq h,neutral_core s i hi,mem_Icc]
    unfold lower at x m u
    unfold upper at y n v
    constructor <;> linarith only [x,y,m,n,u,v,z,t,h.bridge]
  have pos (i) (hi : i ≠ 3) : 0 < neutralTrial s i := by linarith only [d.1,(c i hi).1]
  obtain ⟨k,e,f⟩ := packed (s := s) (v := neutralTrial s)
    ⟨pos 0 (by decide),pos 1 (by decide),pos 2 (by decide)⟩
  change K (neutral s) = _ at k
  change (neutral s).d = phase s at e
  change (neutral s).b = _ at f
  rw [neutral_eq h] at f
  change (neutral s).b = s.b+R0 s.b*(neutralForce s 3-neutralMean s)/32768 at f
  have x : -3 ≤ neutralForce s 3-neutralMean s := by
    linarith [r.1,a.2,(base_band (margins h).1).2]
  have y : neutralForce s 3-neutralMean s ≤ -2/3 := by
    linarith [r.2,a.1,(base_band (margins h).2).1,h.tiny]
  have z := small_ratio (k := s.b) ⟨h.bridge,by linarith [h.tiny]⟩
  have m := (R0_pos_lt_self _ h.bridge).1.le
  have b : (neutral s).b ≤ 131071/131072*s.b := by
    linarith only [f,z.1,mul_le_mul_of_nonneg_left y m]
  refine ⟨⟨⟨by linarith [d.1],by linarith [d.2.1,h.angle.2]⟩,
    by linarith only [f,z.2,mul_le_mul_of_nonneg_left x m,h.bridge],
    by linarith only [b,e,t,h.room,h.bridge],?_⟩,?_,b,by linarith only [e,d.2.2]⟩
  · intro i hi
    rw [k,lower,upper,e]; exact c i hi
  · rw [total,k]
    simp only [neutralTrial,live_law s.q (by norm_num : (0:ℝ)<8) h.bridge,Finset.sum_add_distrib,
      ← Finset.sum_div]
    change total s + (∑ i, project (M s) (neutralForce s) i)/32768 = _
    rw [total_zero (mpos h.bridge),zero_div,add_zero]

theorem projected_control (h : Start s) :
    let p := path neutral s
    (∀ n, total (p n) = total s ∧ π/2 < (p n).d) ∧
    Tendsto (fun n => (p n).b) atTop (𝓝 0) := by
  intro p
  have inv (n : ℕ) : Window (p n) ∧ total (p n) = total s ∧
      s.d-(p n).d ≤ 32768*(s.b-(p n).b) ∧ (p n).b ≤ (131071/131072)^n*s.b := by
    induction n with
    | zero => exact ⟨h.window,rfl,by simp [p,path],by simp [p,path]⟩
    | succ n ih =>
      obtain ⟨a,c,t,u⟩ := ih
      obtain ⟨w,k,b,d⟩ := neutral_step a (by linarith only [a.bridge,h.angle.1,h.bridge.2,t])
      change (p (n+1)).b ≤ _ at b
      change (p n).d-(p (n+1)).d ≤ _ at d
      exact ⟨w,k.trans c,by linarith only [t,b,d],by rw [pow_succ']; linarith only [b,u]⟩
  refine ⟨fun n => ⟨(inv n).2.1,?_⟩,squeeze_zero (fun n => (inv n).1.bridge.le)
    (fun n => (inv n).2.2.2) ?_⟩
  · linarith only [(inv n).1.bridge,(inv n).2.2.1,h.bridge.2,h.angle.1,pi_gt_three]
  · simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
      (show (0:ℝ) ≤ 131071/131072 by norm_num) (by norm_num)).mul_const s.b

end

def node_projected : NodeMeta :=
  { decl := ``projected, rung := 0, kind := .proven, root := .spine,
    title := "The supported field is the native projected CLR law",
    paper := "PawPhaseCapture.lean" }

def node_conserved : NodeMeta :=
  { decl := ``conserved, rung := 0, kind := .proven, root := .spine,
    title := "Every projected trial conserves total bond strength",
    paper := "PawPhaseCapture.lean" }

def node_spectral_box : NodeMeta :=
  { decl := ``spectral_box, rung := 0, kind := .proven, root := .mathematics,
    title := "A moving core window bounds all donor scores and the pendant sensitivity",
    paper := "PawPhaseCapture.lean" }

def node_bridge_growth : NodeMeta :=
  { decl := ``bridge_growth, rung := 0, kind := .proven, root := .spine,
    title := "The projected bridge grows throughout the capture window",
    paper := "PawPhaseCapture.lean" }

def node_protected_step : NodeMeta :=
  { decl := ``protected_step, rung := 0, kind := .proven, root := .spine,
    title := "A supported Euler step preserves the moving window and total while reducing phase separation",
    paper := "PawPhaseCapture.lean" }

def node_pure_step : NodeMeta :=
  { decl := ``pure_step, rung := 0, kind := .proven, root := .spine,
    title := "All four strengths follow pure CLR after release and retain their positive range",
    paper := "PawPhaseCapture.lean" }

def node_trap : NodeMeta :=
  { decl := ``trap, rung := 0, kind := .proven, root := .spine,
    title := "Under pure CLR cumulative bridge strength and phase travel stay bounded inside opposition",
    paper := "PawPhaseCapture.lean" }

def node_disconnection : NodeMeta :=
  { decl := ``disconnection, rung := 0, kind := .proven, root := .spine,
    title := "The unsupported positive bridge vanishes while the pendant stays in opposition",
    paper := "PawPhaseCapture.lean" }

def node_independent : NodeMeta :=
  { decl := ``independent, rung := 0, kind := .proven, root := .spine,
    title := "Inside the release basin pure CLR preserves the bridge floor and drives phase error to zero",
    paper := "PawPhaseCapture.lean" }

def node_crossing : NodeMeta :=
  { decl := ``crossing, rung := 0, kind := .proven, root := .spine,
    title := "A first finite crossing exists with positive bridge growth throughout the supported prefix",
    paper := "PawPhaseCapture.lean" }

def node_scaffolding : NodeMeta :=
  { decl := ``scaffolding, rung := 0, kind := .proven, root := .spine,
    title := "Temporary support separates capture from disconnection at matched initial torque and rates",
    paper := "PawPhaseCapture.lean" }

def node_example_valid : NodeMeta :=
  { decl := ``example_valid, rung := 0, kind := .proven, root := .mathematics,
    title := "The capture class contains an explicit unequal core with perturbed opposing phase",
    paper := "PawPhaseCapture.lean" }

def node_hub_contraction : NodeMeta :=
  { decl := ``hub_contraction, rung := 0, kind := .proven, root := .spine,
    title := "Ordered unequal hubs contract without crossing on every supported step",
    paper := "PawPhaseCapture.lean" }

def node_penalty_test : NodeMeta :=
  { decl := ``penalty_test, rung := 0, kind := .proven, root := .mathematics,
    title := "The finite bridge correction decreases exactly when the changing core capacity increases",
    paper := "PawPhaseCapture.lean" }

def node_secant : NodeMeta :=
  { decl := ``secant, rung := 0, kind := .proven, root := .mathematics,
    title := "The exact two-state Fiedler secant pairs weight changes with endpoint differences",
    paper := "PawPhaseCapture.lean" }

def node_moving_gap : NodeMeta :=
  { decl := ``moving_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "The moving unequal Fiedler root differentiates without an eigenbranch assumption",
    paper := "PawPhaseCapture.lean" }

def node_joint_ascent : NodeMeta :=
  { decl := ``joint_ascent, rung := 0, kind := .proven, root := .spine,
    title := "Continuous projected phase capture conserves strength and has nonnegative joint capital rate",
    paper := "PawPhaseCapture.lean" }

def node_penalty_rises : NodeMeta :=
  { decl := ``penalty_rises, rung := 0, kind := .proven, root := .spine,
    title := "Hub equalization and heavier hub shedding can accompany a rising bridge penalty",
    paper := "PawPhaseCapture.lean" }

def node_lasting : NodeMeta :=
  { decl := ``lasting, rung := 0, kind := .proven, root := .spine,
    title := "After release the unassisted bridge eventually stays above one half",
    paper := "PawPhaseCapture.lean" }

def node_projected_control : NodeMeta :=
  { decl := ``projected_control, rung := 0, kind := .proven, root := .spine,
    title := "Keeping projection alone preserves the budget but fails to capture the pendant",
    paper := "PawPhaseCapture.lean" }

end Foundation.Rung0.PawPhaseCapture
