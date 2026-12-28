import Foundation.Rung0_Substrate.PawFiedlerRedistribution

/-!
# Mobility, ascent, and the price of bridge rescue

The flat structural channel conserves its own budget. Projecting the
entire joint gradient instead conserves the total strength, including
bulk. These are different laws. All derivatives of the spectral term
are taken on the simple symmetric paw branch. Euler results below are
about strength and connectivity, not finite-step monotonicity of capital.
-/

namespace Foundation.Rung0.MetricPawAscent

open Foundation.Meta Foundation.Bessel JointCoherenceAscent DirectionalCapture
open PawFiedlerRedistribution Real Filter Set Topology

noncomputable section

variable {p : Paw} {η r μ ε : ℝ}

private lemma sector (h : Box p) : Weak p :=
  ⟨by linarith [h.back.1],h.bridge.1,by linarith [h.bridge.2,h.hubs.1]⟩

private lemma pos (h : Weak p) (i : Fin 4) : 0 < edges p i := by
  fin_cases i <;> first | exact h.back | exact h.bridge.trans h.weak | exact h.bridge

/-! ## Original rule: a pointwise necessary and sufficient test -/

/-- Structural transfer must cover the bulk deficit, and the signed
mixed work must fit inside the nonnegative production budget. -/
theorem flat_iff (h : Weak p) (hη : 0 ≤ η) (hr : 0 < r) (μ : ℝ) (φ : V) :
    (0 < velocity η r μ φ p 3 ∧ 0 ≤ rate η r μ φ p) ↔
    -bulk η r φ p 3 / (pendant (tilt p)-avg (tilt p)) < μ ∧
      -internal η r μ φ p ≤ mixed η r μ φ p := by
  rw [(rate_split hη hr μ φ h).1,velocity,transfer_formula,
    div_lt_iff₀ (signs h).2.2]
  change (0 < bulk η r φ p 3 + μ*(pendant (tilt p)-avg (tilt p)) ∧ _) ↔ _
  constructor <;> rintro ⟨a,b⟩ <;> constructor <;> linarith

/-- The two cross terms are the bulk force acting on transfer and
the spectral gradient acting on bulk. -/
theorem flat_cross (η r μ : ℝ) (φ : V) (p : Paw) :
    mixed η r μ φ p = μ * ∑ i, (force r φ p i*fiedlerCentered (gradient p) i +
      gradient p i*bulk η r φ p i) := by
  rw [mixed,Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by unfold transfer; ring

/-! ## Geometry on the four distinct edges -/

def jointForce (r μ : ℝ) (φ : V) (p : Paw) : V :=
  fun i => force r φ p i + μ*gradient p i

def weights (η ε : ℝ) (p : Paw) : V := fun i => η*(R0 (edges p i)+ε)
def mean (m G : V) := (∑ i, m i * G i) / ∑ i, m i
def direct (m G : V) : V := fun i => m i * G i
def project (m G : V) : V := fun i => m i * (G i-mean m G)
def pairing (G v : V) : ℝ := ∑ i, G i * v i

variable {m G : V}

theorem metric_positive (h : Weak p) (hη : 0 < η) (he : 0 ≤ ε) (i : Fin 4) :
    0 < weights η ε p i :=
  mul_pos hη (add_pos_of_pos_of_nonneg (R0_pos_lt_self _ (pos h i)).1 he)

private lemma mass_pos (hm : ∀ i, 0 < m i) : 0 < ∑ i, m i :=
  Finset.sum_pos (fun i _ => hm i) Finset.univ_nonempty

theorem total_zero (hm : ∀ i, 0 < m i) (G : V) : ∑ i, project m G i = 0 := by
  simp only [project,mul_sub,Finset.sum_sub_distrib,← Finset.sum_mul]
  rw [mean,mul_div_cancel₀ _ (mass_pos hm).ne',sub_self]

/-- Orthogonality in the inverse-mobility inner product. -/
theorem orthogonal (hm : ∀ i, 0 < m i) (G v : V) (hv : ∑ i, v i = 0) :
    ∑ i, (direct m G i - project m G i)*v i/m i = 0 := by
  rw [show (0:ℝ) = mean m G * ∑ i, v i by rw [hv,mul_zero],Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold direct project
  rw [div_eq_iff (hm i).ne']
  ring

theorem projected_work (hm : ∀ i, 0 < m i) (G : V) :
    pairing G (project m G) = ∑ i, m i*(G i-mean m G)^2 := by
  calc
    _ = pairing G (project m G) - mean m G * ∑ i, project m G i := by rw [total_zero hm]; ring
    _ = _ := by
      rw [pairing,Finset.mul_sum,← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => by unfold project; ring

theorem direct_work (m G : V) : pairing G (direct m G) = ∑ i, m i*(G i)^2 :=
  Finset.sum_congr rfl fun i _ => by unfold direct; ring

theorem rescue_tests (hm : ∀ i, 0 < m i) (G : V) :
    (0 < project m G 3 ↔ mean m G < G 3) ∧
    (0 < direct m G 3 ↔ 0 < G 3) := by
  simp only [project,direct,mul_pos_iff_of_pos_left (hm 3),sub_pos,and_self]

theorem strict_work (hm : ∀ i, 0 < m i) (G : V) (i : Fin 4)
    (hne : G i ≠ mean m G) : 0 < pairing G (project m G) := by
  rw [projected_work hm]
  exact Finset.sum_pos' (fun j _ => mul_nonneg (hm j).le (sq_nonneg _))
    ⟨i,Finset.mem_univ _,mul_pos (hm i) (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))⟩

/-! ## The continuous differential, for arbitrary compatible weight velocity -/

def phasePower (φ : V) (p : Paw) := ∑ i, phaseGrad graph φ (edges p) i ^ 2

def PhaseLaw (φ : ℝ → V) (p : Paw) (s : ℝ) :=
  ∀ j, HasDerivAt (fun t => φ t j) (-phaseGrad graph (φ s) (edges p) j) s

variable {P : ℝ → Paw} {φ : ℝ → V} {s : ℝ}

theorem differential (r μ : ℝ) (v : V) (h : Weak (P s))
    (phase : PhaseLaw φ (P s) s) (vel : WeightRate P v s) :
    HasDerivAt (fun t => joint r μ (φ t) (P t))
      (phasePower (φ s) (P s) + pairing (jointForce r μ (φ s) (P s)) v) s := by
  let p := P s
  let x := φ s
  let w : V := fun i => -phaseGrad graph x (edges p) i
  let k := fun t => edges (P t)
  have pos (i : Fin 4) : 0 < k s i := by
    fin_cases i <;> first | exact h.back | exact h.bridge.trans h.weak | exact h.bridge
  have grad (i) : HasDerivAt (fun t => bondDiff graph (φ t) i)
      (w (graph.src i)-w (graph.dst i)) s :=
    (phase (graph.src i)).sub (phase (graph.dst i))
  have a := HasDerivAt.sum (u := Finset.univ) (fun i _ => (vel i).mul (grad i).cos)
  have b := HasDerivAt.sum (u := Finset.univ) (fun i _ =>
    (clrCost_hasDerivAt r _ (pos i)).comp s (vel i))
  have d := (a.sub b).add ((hellmann_feynman h vel).const_mul μ)
  have sw := sum_mul_phaseGrad graph x w (edges p)
  have eq : (∑ i, edges p i * sin (bondDiff graph x i) * (w (graph.src i)-w (graph.dst i))) =
      -∑ j, phaseGrad graph x (edges p) j ^ 2 := by
    rw [← sw,← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun j _ => by unfold w;ring
  refine d.congr_deriv ?_
  unfold phasePower pairing jointForce
  rw [show (∑ j, phaseGrad graph (φ s) (edges (P s)) j ^ 2) =
      -∑ i, edges p i * sin (bondDiff graph x i) * (w (graph.src i)-w (graph.dst i))
      by rw [eq,neg_neg],← Finset.sum_neg_distrib,Finset.mul_sum,← Finset.sum_sub_distrib,
      ← Finset.sum_add_distrib,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [force,p,x,k]
  ring

/-- Projecting the entire gradient gives an exact budget constraint
and ascent for every positive metric, including regularized mobility. -/
theorem projected_ascent (h : Weak (P s)) (phase : PhaseLaw φ (P s) s)
    (hm : ∀ i, 0 < m i) (vel : WeightRate P (project m (jointForce r μ (φ s) (P s))) s) :
    let G := jointForce r μ (φ s) (P s)
    HasDerivAt (fun t => ∑ i, edges (P t) i) 0 s ∧
    HasDerivAt (fun t => joint r μ (φ t) (P t))
      (phasePower (φ s) (P s) + ∑ i, m i*(G i-mean m G)^2) s ∧
    0 ≤ deriv (fun t => joint r μ (φ t) (P t)) s := by
  intro G
  have d := differential r μ _ h phase vel
  rw [projected_work hm] at d
  refine ⟨?_,d,?_⟩
  · have a := HasDerivAt.sum (u := Finset.univ) (fun i _ => vel i)
    rw [total_zero hm] at a
    exact a
  · rw [d.deriv]
    exact add_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)
      (Finset.sum_nonneg fun i _ => mul_nonneg (hm i).le (sq_nonneg _))

theorem direct_ascent (h : Weak (P s)) (phase : PhaseLaw φ (P s) s)
    (hm : ∀ i, 0 < m i) (vel : WeightRate P (direct m (jointForce r μ (φ s) (P s))) s) :
    HasDerivAt (fun t => joint r μ (φ t) (P t))
      (phasePower (φ s) (P s) + ∑ i, m i*(jointForce r μ (φ s) (P s) i)^2) s ∧
    0 ≤ deriv (fun t => joint r μ (φ t) (P t)) s := by
  have d := differential r μ _ h phase vel
  rw [direct_work] at d
  refine ⟨d,?_⟩
  rw [d.deriv]
  exact add_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (Finset.sum_nonneg fun i _ => mul_nonneg (hm i).le (sq_nonneg _))

/-- The unregularized direct law retains the exact CLR bulk. -/
theorem direct_clr (h : Weak p) (hr : 0 < r) (η μ : ℝ) (x : V) (i : Fin 4) :
    direct (weights η 0 p) (jointForce r μ x p) i =
      bulk η r x p i + clrMobility η (edges p i)*μ*gradient p i := by
  rw [direct,weights,jointForce,bulk,Spine.clr_eq_clrDrift,one_div,inv_inv,
    clrDrift_eq_mobility_form _ _ _ _ (pos h i) hr.ne']
  unfold force clrMobility
  ring

def constrained (η r μ : ℝ) (x : V) (p : Paw) : V := fun i =>
  bulk η r x p i + clrMobility η (edges p i)*μ*gradient p i -
    weights η 0 p i * mean (weights η 0 p) (jointForce r μ x p)

theorem projected_clr (h : Weak p) (hr : 0 < r) (η μ : ℝ) (x : V) :
    constrained η r μ x p = project (weights η 0 p) (jointForce r μ x p) := by
  funext i
  rw [constrained,← direct_clr h hr,direct,project,mul_sub]

theorem clr_budget_power (h : Weak p) (hr : 0 < r) (hη : 0 < η) (μ : ℝ) (x : V) :
    let m := weights η 0 p
    let G := jointForce r μ x p
    (∑ i, constrained η r μ x p i) = 0 ∧
    pairing G (constrained η r μ x p) = ∑ i, m i*(G i-mean m G)^2 := by
  intro m G
  rw [projected_clr h hr]
  have hm := metric_positive h hη le_rfl
  exact ⟨total_zero hm G,projected_work hm G⟩

/-! ## The antipodal load. A larger region allows the donors to rebalance. -/

structure Region (p : Paw) : Prop where
  back : p.a ∈ Icc (2:ℝ) 6
  hubs : p.c ∈ Icc (2:ℝ) 6
  bridge : p.b ∈ Ioc (0:ℝ) 1

private lemma wide (h : Box p) : Region p :=
  ⟨⟨by linarith [h.back.1],by linarith [h.back.2]⟩,
   ⟨by linarith [h.hubs.1],by linarith [h.hubs.2]⟩,h.bridge⟩

private lemma weak (h : Region p) : Weak p :=
  ⟨by linarith [h.back.1],h.bridge.1,by linarith [h.bridge.2,h.hubs.1]⟩

abbrev Low := Icc (0:ℝ) (1/10)
def load (μ : ℝ) (p : Paw) := jointForce 8 μ loadPhase p
def localForce (k d : ℝ) := 1-clrCostSlope 8 k+d

private lemma form (μ : ℝ) (p : Paw) :
    load μ p 0 = localForce p.a 0 ∧
    load μ p 1 = localForce p.c (μ*hub (tilt p)) ∧
    load μ p 2 = load μ p 1 ∧
    load μ p 3 = -1-clrCostSlope 8 p.b+μ*pendant (tilt p) := by
  simp [load,jointForce,force,bondDiff,graph,loadPhase,edges,PawFiedlerRedistribution.gradient,localForce,
    Matrix.cons_val_two,Matrix.cons_val_three]

private lemma small_ratio {b : ℝ} (hb : b ∈ Ioc (0:ℝ) 1) :
    3*b/8 ≤ R0 b ∧ R0 b ≤ b/2 := by
  have lo : 3/8 < R0 1 := by nlinarith [scha_sharp 1 zero_lt_one,(R0_pos_lt_self 1 zero_lt_one).1]
  have m : R0 1/1 ≤ R0 b/b := gS1_strictAnti.antitoneOn hb.1 (by norm_num) hb.2
  rw [le_div_iff₀ hb.1] at m
  exact ⟨by nlinarith [hb.1],(SettledLattice.R0_lt_half hb.1).le⟩

private lemma large_ratio {k : ℝ} (hk : k ∈ Icc (2:ℝ) 6) : 2/3 ≤ R0 k := by
  have e := ratio_barrier (k := 2) (by norm_num)
  norm_num [num,den] at e
  have m := R0_strictMonoOn.monotoneOn (show (2:ℝ) ∈ Ici 0 by norm_num)
    (show k ∈ Ici 0 from by change 0 ≤ k; linarith [hk.1]) hk.1
  linarith

private lemma spectral (h : Weak p) :
    hub (tilt p) ∈ Icc (0:ℝ) (1/6) ∧ pendant (tilt p) ∈ Icc (0:ℝ) (4/3) := by
  have cp := h.bridge.trans h.weak
  have a : 0 < tilt p := div_pos (spectral_bounds h).1 cp
  have b : tilt p < 1 := (div_lt_one cp).mpr (spectral_bounds h).2.1
  have c : 0 < mass (tilt p) := by unfold mass; nlinarith
  refine ⟨⟨(dominant h).2.2.1.le,?_⟩,⟨div_nonneg (sq_nonneg _) c.le,?_⟩⟩
  · rw [hub,div_le_iff₀ c]; unfold mass; nlinarith
  · rw [pendant,div_le_iff₀ c]; unfold mass; nlinarith

private lemma local_lower {k d : ℝ} (hk : k ∈ Icc (2:ℝ) 6) (hd : 0 ≤ d) :
    -5/4 ≤ localForce k d := by
  have a := large_ratio hk
  have b : clrCostSlope 8 k ≤ 9/4 :=
    (div_le_iff₀ (by linarith : 0 < 8*R0 k)).mpr (by linarith [hk.2])
  unfold localForce
  linarith

private lemma cost {b : ℝ} (hb : b ∈ Ioc (0:ℝ) 1) :
    clrCostSlope 8 b ∈ Icc (1/2:ℝ) (2/3) := by
  have u := small_ratio hb
  have d : 0 < 8*R0 b := by linarith [u.1,hb.1]
  rw [clrCostSlope,mem_Icc,le_div_iff₀ d,div_le_iff₀ d]
  constructor <;> linarith [u.1,u.2]

theorem force_gap (h : Region p) (l : μ ∈ Low) :
    load μ p 3 ∈ Icc (-5/3:ℝ) (-13/10) ∧
    ∀ i : Fin 4, i ≠ 3 → -5/4 ≤ load μ p i := by
  obtain ⟨a,c,e,b⟩ := form μ p
  obtain ⟨u,w⟩ := spectral (weak h)
  constructor
  · rw [b,mem_Icc]
    constructor
    · linarith [(cost h.bridge).2,mul_nonneg l.1 w.1]
    · linarith [(cost h.bridge).1,mul_le_mul l.2 w.2 w.1 (by norm_num)]
  · intro i hi
    have mid := local_lower h.hubs (mul_nonneg l.1 u.1)
    fin_cases i
    · change -5/4 ≤ load μ p 0; rw [a]; exact local_lower h.back le_rfl
    · change -5/4 ≤ load μ p 1; rw [c]; exact mid
    · change -5/4 ≤ load μ p 2; rw [e,c]; exact mid
    · exact (hi rfl).elim

/-- The bridge force is separated even from the weighted mean.
A common nonnegative mobility floor cannot reverse this ordering. -/
theorem mean_gap (h : Region p) (l : μ ∈ Low) (he : 0 ≤ ε) :
    load μ p 3 + 1/40 ≤ mean (weights 1 ε p) (load μ p) := by
  let m := weights 1 ε p
  let g := load μ p
  have hm := metric_positive (weak h) zero_lt_one he
  have h3 : m 3 ≤ m 0 := by
    change 1*(R0 p.b+ε) ≤ 1*(R0 p.a+ε)
    linarith [large_ratio h.back,(small_ratio h.bridge).2,h.bridge.2]
  have q (i : Fin 4) (hi : i ≠ 3) : m i*(g 3+1/20) ≤ m i*g i :=
    mul_le_mul_of_nonneg_left (by
      unfold g; linarith only [(force_gap h l).1.2,(force_gap h l).2 i hi]) (hm i).le
  change g 3 + 1/40 ≤ mean m g
  rw [mean,le_div_iff₀ (mass_pos hm),Fin.sum_univ_four,Fin.sum_univ_four]
  have x : 0 < m 1 := hm 1
  have y : 0 < m 2 := hm 2
  linarith only [q 0 (by decide),q 1 (by decide),q 2 (by decide),x,y,h3]


def center (pr : Bool) (ε μ : ℝ) (p : Paw) :=
  if pr then mean (weights 1 ε p) (load μ p) else 0

def drift (pr : Bool) (ε μ : ℝ) (p : Paw) : V := fun i =>
  weights 1 ε p i * (load μ p i - center pr ε μ p)

theorem alternatives (ε μ : ℝ) (p : Paw) :
    drift true ε μ p = project (weights 1 ε p) (load μ p) ∧
    drift false ε μ p = direct (weights 1 ε p) (load μ p) := by
  exact ⟨rfl,by funext i; change _ * (_ - (0:ℝ)) = _; rw [sub_zero]; rfl⟩

/-- Strict positive edge work can accompany strict bridge loss. -/
theorem sacrifice (h : Region p) (l : μ ∈ Low) (he : 0 ≤ ε) (pr : Bool) :
    drift pr ε μ p 3 ≤ -p.b/128-ε/40 ∧
    0 < pairing (load μ p) (drift pr ε μ p) := by
  have hm := metric_positive (weak h) zero_lt_one he
  have u := (force_gap h l).1.2
  have g := mean_gap h l he
  constructor
  · have q : load μ p 3 - center pr ε μ p ≤ -1/40 := by
      cases pr <;> simp only [center,Bool.false_eq_true,↓reduceIte] <;> linarith
    have d := mul_le_mul_of_nonneg_left q (hm 3).le
    change 1*(R0 p.b+ε)*_ ≤ 1*(R0 p.b+ε)*_ at d
    change 1*(R0 p.b+ε)*_ ≤ _
    linarith only [d,(small_ratio h.bridge).1,h.bridge.1]
  · cases pr
    · rw [(alternatives ε μ p).2,direct_work]
      exact Finset.sum_pos' (fun j _ => mul_nonneg (hm j).le (sq_nonneg _))
        ⟨3,Finset.mem_univ _,mul_pos (hm 3) (sq_pos_of_ne_zero (by linarith))⟩
    · rw [(alternatives ε μ p).1]
      exact strict_work hm _ 3 (by linarith)

/-- Specialize at every settled clique used by the flat counterexample.
The redundant edge has zero raw joint force and moves only if projected. -/
theorem settled_comparison {k : ℝ} (hk : k ∈ Str) (eq : R0 k = k/4)
    (he : 0 ≤ ε) (pr : Bool) :
    let q : Paw := ⟨k,k,1/100⟩
    load (1/10) q 0 = 0 ∧
    0 < velocity 1 8 (1/10) loadPhase q 3 ∧
    drift pr ε (1/10) q 3 ≤ -1/12800-ε/40 ∧
    0 < pairing (load (1/10) q) (drift pr ε (1/10) q) := by
  intro q
  have h : Box q := ⟨hk,hk,by norm_num [q]⟩
  have hp : 0 < k := by linarith [hk.1]
  have d := sacrifice (wide h) (μ := 1/10) (by norm_num [Low]) he pr
  refine ⟨?_,?_,by linarith only [d.1,show q.b = 1/100 by rfl],d.2⟩
  · rw [(form _ _).1,localForce,clrCostSlope,show q.a = k by rfl,eq]
    field_simp
    ring
  · have e := euler (1/10) q 3
    change 3*q.b/4-R0 q.b+1/10*(pendant (tilt q)-avg (tilt q)) =
      q.b + velocity 1 8 (1/10) loadPhase q 3 at e
    linarith only [e,(transfer_bounds h).2.2.1,(small_ratio h.bridge).2,show q.b = 1/100 by rfl]

theorem opposite_signs :
    ∃ p, Box p ∧ 0 < velocity 1 8 (1/10) loadPhase p 3 ∧ rate 1 8 (1/10) loadPhase p < 0 ∧
      ∀ ε : ℝ, 0 ≤ ε → ∀ pr, drift pr ε (1/10) p 3 < 0 ∧
        0 < pairing (load (1/10) p) (drift pr ε (1/10) p) := by
  obtain ⟨p,h,a,b⟩ := adverse_work
  refine ⟨p,h,a,b,fun ε he pr => ?_⟩
  have d := sacrifice (wide h) (μ := 1/10) (by norm_num [Low]) he pr
  exact ⟨by linarith [d.1,h.bridge.1],d.2⟩


/-! ## Unit-step Euler at the original gains -/

def advance (pr : Bool) (μ : ℝ) (p : Paw) : Paw :=
  let v := drift pr 0 μ p
  ⟨p.a+v 0,p.c+v 1,p.b+v 3⟩

theorem simultaneous (pr : Bool) (μ : ℝ) (p : Paw) (i : Fin 4) :
    edges (advance pr μ p) i = edges p i + drift pr 0 μ p i := by
  fin_cases i <;> rfl

def total (p : Paw) := p.a+2*p.c+p.b

theorem conserved (h : Weak p) (μ : ℝ) : total (advance true μ p) = total p := by
  have d := total_zero (metric_positive h zero_lt_one le_rfl) (load μ p)
  rw [← (alternatives 0 μ p).1,Fin.sum_univ_four,
    show drift true 0 μ p 2 = drift true 0 μ p 1 from rfl] at d
  simp only [total,advance]
  linarith only [d]

private lemma cancel {k : ℝ} (hk : 0 < k) (z : ℝ) :
    R0 k * (z-clrCostSlope 8 k) = R0 k*z-k/4 := by
  have x := (R0_pos_lt_self _ hk).1
  unfold clrCostSlope
  field_simp
  ring

private lemma donor_step {k d z : ℝ} (hk : 0 < k) :
    k + 1*(R0 k+0)*(localForce k d-z) = 3*k/4+R0 k*(1+d-z) := by
  rw [localForce,add_zero,one_mul,show 1-clrCostSlope 8 k+d-z =
    1+d-z-clrCostSlope 8 k by ring,cancel hk]
  ring

private lemma bridge_step (h : Weak p) (pr : Bool) (μ : ℝ) :
    (advance pr μ p).b =
      3*p.b/4 + R0 p.b*(-1+μ*pendant (tilt p)-center pr 0 μ p) := by
  change p.b + 1*(R0 p.b+0)*(load μ p 3-_) = _
  rw [(form _ _).2.2.2,add_zero,one_mul,show -1-clrCostSlope 8 p.b+μ*pendant (tilt p)-
      center pr 0 μ p = -1+μ*pendant (tilt p)-center pr 0 μ p-clrCostSlope 8 p.b by ring,
    cancel h.bridge]
  ring

private lemma mean_upper (h : Region p) (l : μ ∈ Low) (tot : total p = 10) :
    mean (weights 1 0 p) (load μ p) ≤ 1/5 := by
  have w := weak h
  have cp := w.bridge.trans w.weak
  have hm := metric_positive w zero_lt_one le_rfl
  obtain ⟨u,v⟩ := spectral w
  have y : R0 p.c*(1+μ*hub (tilt p)-1/5) ≤ 49/60 := by
    have e := mul_nonneg l.1 u.1
    have a := mul_le_mul l.2 u.2 u.1 (by norm_num)
    nlinarith only [e,a,mul_le_mul_of_nonneg_right (R0_lt_one p.c).le
      (show 0 ≤ 1+μ*hub (tilt p)-1/5 by linarith)]
  have z : R0 p.b*(-1+μ*pendant (tilt p)-1/5) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (R0_pos_lt_self _ w.bridge).1.le
      (by linarith [mul_le_mul l.2 v.2 v.1 (by norm_num)])
  rw [mean,div_le_iff₀ (mass_pos hm),Fin.sum_univ_four,Fin.sum_univ_four]
  obtain ⟨a,c,e,b⟩ := form μ p
  rw [a,e,c,b]
  simp only [weights,show edges p 0 = p.a by rfl,show edges p 1 = p.c by rfl,
    show edges p 2 = p.c by rfl,show edges p 3 = p.b by rfl,add_zero,one_mul,localForce]
  unfold total at tot
  linarith only [tot,y,z,R0_lt_one p.a,cancel w.back 1,cancel cp 1,cancel w.bridge (-1)]

structure Safe (pr : Bool) (p : Paw) : Prop extends Region p where
  budget : pr = true → total p = 10

private lemma donor_band {k d z : ℝ} (hk : k ∈ Icc (2:ℝ) 6)
    (hd : d ∈ Icc (0:ℝ) (1/60)) (hz : z ≤ 1/5) :
    2 ≤ k+1*(R0 k+0)*(localForce k d-z) ∧
    (z = 0 → k+1*(R0 k+0)*(localForce k d-z) ≤ 6) := by
  rw [donor_step (by linarith [hk.1] : 0 < k)]
  constructor
  · have e : 4/5 ≤ 1+d-z := by linarith [hd.1]
    linarith [hk.1,mul_le_mul (large_ratio hk) e (by norm_num) (by linarith [large_ratio hk])]
  · rintro rfl
    linarith [hk.2,mul_le_mul (R0_lt_one k).le (show 1+d-0 ≤ 61/60 by linarith [hd.2])
      (by linarith [hd.1]) (by norm_num)]


theorem safe_step {pr : Bool} (h : Safe pr p) (l : μ ∈ Low) :
    Safe pr (advance pr μ p) ∧ (advance pr μ p).b ≤ 127/128*p.b := by
  let q := advance pr μ p
  let z := center pr 0 μ p
  have w := weak h.toRegion
  have hz : z ≤ 1/5 := by
    by_cases f : pr = true
    · simpa [z,center,f] using mean_upper h.toRegion l (h.budget f)
    · norm_num [z,center,f]
  have up : q.b ≤ 127/128*p.b := by
    change p.b + drift pr 0 μ p 3 ≤ _
    linarith only [(sacrifice h.toRegion l le_rfl pr).1]
  have lo : 0 < q.b := by
    change 0 < p.b+1*(R0 p.b+0)*(load μ p 3-z)
    rw [add_zero,one_mul]
    have e : -(5/3+1/5) ≤ load μ p 3-z := by linarith [(force_gap h.toRegion l).1.1]
    linarith [w.bridge,(small_ratio h.bridge).2,
      mul_le_mul_of_nonneg_left e (R0_pos_lt_self _ w.bridge).1.le]
  have keep (f : pr = true) : total q = 10 := by
    unfold q
    rw [f,conserved w,h.budget f]
  have u := (spectral w).1
  have a : 2 ≤ q.a ∧ (z = 0 → q.a ≤ 6) := by
    change 2 ≤ p.a + 1*(R0 p.a+0)*(load μ p 0-z) ∧
      (z = 0 → p.a + 1*(R0 p.a+0)*(load μ p 0-z) ≤ 6)
    rw [(form _ _).1]
    exact donor_band h.back (by norm_num) hz
  have c : 2 ≤ q.c ∧ (z = 0 → q.c ≤ 6) := by
    change 2 ≤ p.c + 1*(R0 p.c+0)*(load μ p 1-z) ∧
      (z = 0 → p.c + 1*(R0 p.c+0)*(load μ p 1-z) ≤ 6)
    rw [(form _ _).2.1]
    exact donor_band h.hubs ⟨mul_nonneg l.1 u.1,
      by linarith [mul_le_mul l.2 u.2 u.1 (by norm_num)]⟩ hz
  have caps : q.a ≤ 6 ∧ q.c ≤ 6 := by
    by_cases f : pr = true
    · have t := keep f
      unfold total at t
      constructor <;> linarith only [t,a.1,c.1,lo]
    · have eq : z = 0 := by simp [z,center,f]
      exact ⟨a.2 eq,c.2 eq⟩
  exact ⟨⟨⟨⟨a.1,caps.1⟩,⟨c.1,caps.2⟩,⟨lo,by change q.b ≤ 1; linarith [h.bridge.2]⟩⟩,
    keep⟩,up⟩

def orbit (pr : Bool) (μ : ℝ) (p : Paw) : ℕ → Paw
  | 0 => p
  | n+1 => advance pr μ (orbit pr μ p n)

/-- With the original low gains both unregularized metrics disconnect
asymptotically, without any edge becoming nonpositive in finite time. -/
theorem metric_drain {pr : Bool} (h : Safe pr p) (l : μ ∈ Low) :
    let q := orbit pr μ p
    (∀ n, Safe pr (q n) ∧ (q n).b ≤ (127/128)^n * p.b) ∧
    Tendsto (fun n => (q n).b) atTop (𝓝 0) ∧ Tendsto (fun n => gap (q n)) atTop (𝓝 0) := by
  intro q
  have b (n : ℕ) : Safe pr (q n) ∧ (q n).b ≤ (127/128)^n * p.b := by
    induction n with
    | zero => exact ⟨h,by simp [q,orbit]⟩
    | succ n ih =>
      obtain ⟨a,d⟩ := safe_step ih.1 l
      exact ⟨a,d.trans (by rw [pow_succ']; linarith only [ih.2])⟩
  have w (n) := weak (b n).1.toRegion
  have lim : Tendsto (fun n => (q n).b) atTop (𝓝 0) :=
    squeeze_zero (fun n => (w n).bridge.le) (fun n => (b n).2) (by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
        (show (0:ℝ) ≤ 127/128 by norm_num) (by norm_num)).mul_const p.b)
  exact ⟨b,lim,squeeze_zero (fun n => (spectral_bounds (w n)).1.le)
      (fun n => (spectral_bounds (w n)).2.2.2) (by simpa using lim.const_mul 2)⟩

theorem matched (l : μ ∈ Ioc (0:ℝ) (1/10)) (pr : Bool) :
    (∀ n, μ/2 ≤ (run μ seed n).b ∧ μ/2 ≤ gap (run μ seed n)) ∧
    Tendsto (fun n => (orbit pr μ seed n).b) atTop (𝓝 0) ∧
    Tendsto (fun n => gap (orbit pr μ seed n)) atTop (𝓝 0) := by
  have h : Box seed := by constructor <;> norm_num [seed,Str]
  refine ⟨fun n => ?_,(metric_drain (pr := pr)
    ⟨wide h,fun _ => by norm_num [total,seed]⟩ ⟨l.1.le,l.2⟩).2⟩
  have e := (persistent h ⟨l.1.le,l.2⟩ n).2
  rwa [min_eq_right (by change μ/2 ≤ 1; linarith [l.2])] at e


/-! ## Changing the objective, rather than only the mobility -/

/-- Bounded effective force gives vanishing speed on an unregularized
weak edge. Positive regularization supplies speed only with positive drive. -/
theorem speed (h : Weak p) (hη : 0 < η) (ε : ℝ) {D L : ℝ} (bound : |D| ≤ L) :
    |weights η 0 p 3 * D| ≤ η*(p.b/2)*L ∧
    (0 < D → η*ε*D ≤ weights η ε p 3 * D) := by
  have z := metric_positive h hη le_rfl 3
  rw [abs_mul,abs_of_pos z]
  constructor
  · refine mul_le_mul ?_ bound (abs_nonneg _) (by have := h.bridge; positivity)
    change η*(R0 p.b+0) ≤ _
    rw [add_zero]
    exact mul_le_mul_of_nonneg_left (SettledLattice.R0_lt_half h.bridge).le hη.le
  · intro d
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
      (le_add_of_nonneg_left (R0_pos_lt_self _ h.bridge).1.le) hη.le) d.le

private lemma t_bound (h : Box p) :
    0 < tilt p ∧ tilt p ≤ 2/3 ∧ tilt p*p.c = gap p := by
  have cp : 0 < p.c := by linarith [h.hubs.1]
  obtain ⟨a,_,_,b⟩ := spectral_bounds (sector h)
  exact ⟨div_pos a cp,(div_le_iff₀ cp).mpr (by linarith [h.bridge.2,h.hubs.1]),
    div_mul_cancel₀ _ cp.ne'⟩

private lemma strong_step {k d : ℝ} (hk : k ∈ Str) (hd : d ∈ Icc (0:ℝ) (1/12)) :
    k+1*(R0 k+0)*(localForce k d-0) ∈ Str := by
  have k0 : 0 < k := by linarith [hk.1]
  rw [donor_step k0]
  have s := (strong_bounds (k := 4) (by norm_num [Str])).2.2.1
  unfold susceptibility at s
  have m := R0_strictMonoOn.monotoneOn (show k ∈ Ici 0 from k0.le)
    (show (4:ℝ) ∈ Ici 0 by norm_num) hk.2
  have upper : R0 k ≤ 9/10 := by nlinarith
  have a := (strong_bounds hk).1
  exact ⟨by linarith [hk.1,mul_nonneg (by linarith : 0 ≤ R0 k) hd.1],
    by linarith [hk.2,mul_le_mul upper hd.2 hd.1 (by norm_num)]⟩

private lemma tiny_gain (h : Box p) (tiny : p.b ≤ 1/100) :
    p.b < (advance false (6/5) p).b := by
  have a := t_bound h
  have t : tilt p ≤ 1/100 := by
    nlinarith [a.1,a.2.2,h.hubs.1,(spectral_bounds (sector h)).2.2.2]
  have m : 0 < mass (tilt p) := by unfold mass; nlinarith
  have w : 13/10 ≤ pendant (tilt p) := by
    rw [pendant,le_div_iff₀ m]; unfold mass; nlinarith
  have b := h.bridge.1
  have x := (R0_pos_lt_self _ b).1
  have z : R0 p.b ^ 2 ≤ 1/100 := by nlinarith [(small_ratio h.bridge).2]
  have y : 49*p.b/100 ≤ R0 p.b := by
    nlinarith [scha_sharp _ b,mul_le_mul_of_nonneg_left z b.le]
  rw [bridge_step (sector h)]
  change p.b < 3*p.b/4 + R0 p.b*(-1+6/5*pendant (tilt p)-0)
  linarith only [mul_le_mul_of_nonneg_left w x.le,b,y]

/-- At a different spectral price the direct law has an invariant
positive floor. This law allows total weight to vary. -/
theorem high_step (h : Box p) :
    Box (advance false (6/5) p) ∧ min p.b (1/200) ≤ (advance false (6/5) p).b := by
  have w := sector h
  obtain ⟨a,t,e⟩ := t_bound h
  have m : 0 < mass (tilt p) := by unfold mass; nlinarith
  have u : 6/5*hub (tilt p) ≤ 1/12 := by
    rw [hub,← mul_div_assoc,div_le_iff₀ m]; unfold mass; nlinarith
  have x := (R0_pos_lt_self _ w.bridge).1
  have y := (small_ratio h.bridge).2
  have z := (transfer_bounds h).2.1.1
  have d : (advance false (6/5) p).b =
      3*p.b/4+R0 p.b*(-1+6/5*pendant (tilt p)-0) := bridge_step w false _
  have lo : 3*p.b/4 ≤ (advance false (6/5) p).b := by
    rw [d]; exact le_add_of_nonneg_right (mul_nonneg x.le (by linarith))
  refine ⟨⟨?_,?_,⟨by linarith [w.bridge],?_⟩⟩,?_⟩
  · change p.a + 1*(R0 p.a+0)*(load (6/5) p 0-0) ∈ Str
    rw [(form _ _).1]
    exact strong_step h.back (by norm_num)
  · change p.c + 1*(R0 p.c+0)*(load (6/5) p 1-0) ∈ Str
    rw [(form _ _).2.1]
    exact strong_step h.hubs ⟨mul_nonneg (by norm_num) (dominant w).2.2.1.le,u⟩
  · rw [d]
    by_cases small : p.b ≤ 4/5
    · linarith only [small,y,mul_le_mul_of_nonneg_left (spectral w).2.2 x.le]
    · have r : 1/5 ≤ tilt p := by nlinarith [h.hubs.2,(spectral_bounds w).2.2.1]
      have v : pendant (tilt p) ≤ 5/4 := by
        rw [pendant,div_le_iff₀ m]; unfold mass; nlinarith
      linarith only [h.bridge.2,y,mul_le_mul_of_nonneg_left v x.le]
  · by_cases tiny : p.b ≤ 1/100
    · exact min_le_of_left_le (tiny_gain h tiny).le
    · exact min_le_of_right_le (by linarith)

theorem high_survival (h : Box p) (n : ℕ) :
    let q := orbit false (6/5) p n
    Box q ∧ min p.b (1/200) ≤ q.b ∧ min p.b (1/200) ≤ gap q := by
  induction n with
  | zero =>
    exact ⟨h,min_le_left _ _,(min_le_left _ _).trans (spectral_bounds (sector h)).2.2.1⟩
  | succ n ih =>
    obtain ⟨a,b⟩ := high_step ih.1
    have lo := (le_min ih.2.1 (min_le_right _ _)).trans b
    exact ⟨a,lo,lo.trans (spectral_bounds (sector a)).2.2.1⟩


/-! ## The same higher price with a fixed total budget -/

structure Balanced (p : Paw) : Prop where
  base : 2 ≤ p.a
  ordered : p.a ≤ p.c
  hubs : p.c ∈ Str
  bridge : p.b ∈ Ioc (0:ℝ) 1
  budget : total p = 10

private lemma sectorB (h : Balanced p) : Weak p :=
  ⟨by linarith [h.base],h.bridge.1,by linarith [h.bridge.2,h.hubs.1]⟩

private lemma geometry (h : Balanced p) :
    0 < tilt p ∧ tilt p ≤ 1/2 ∧ tilt p*p.c = gap p ∧ 6*p.b/5 ≤ gap p := by
  have w := sectorB h
  have cp := w.bridge.trans w.weak
  have t : 0 < tilt p := div_pos (spectral_bounds w).1 cp
  have u : tilt p < 1 := (div_lt_one cp).mpr (spectral_bounds w).2.1
  have e : tilt p*p.c = gap p := div_mul_cancel₀ _ cp.ne'
  have r : p.b*(4-2*tilt p) = gap p*(3-tilt p) := by
    apply mul_left_cancel₀ cp.ne'
    linear_combination (gap p-2*p.b)*e - PawFiedlerRedistribution.characteristic w
  have x : tilt p ≤ 1/2 := by
    by_contra! bad
    have a : 3/2 < gap p := by nlinarith [h.hubs.1]
    have y := mul_le_mul_of_nonneg_right h.bridge.2 (by linarith : 0 ≤ 4-2*tilt p)
    nlinarith
  refine ⟨t,x,e,?_⟩
  apply le_of_mul_le_mul_right _ (show 0 < 3-tilt p by linarith)
  nlinarith [w.bridge]

private lemma prices (h : Balanced p) :
    69/100 ≤ R0 p.a ∧ R0 p.a ≤ 87/100 ∧ 4/5 ≤ R0 p.c ∧ R0 p.c ≤ 89/100 ∧
    0 ≤ hub (tilt p) ∧ hub (tilt p) ≤ 1/32 ∧
    21/20 ≤ pendant (tilt p) ∧ pendant (tilt p) ≤ 4/3 := by
  have w := sectorB h
  have cp := w.bridge.trans w.weak
  have e := ratio_barrier (k := 2) (by norm_num)
  norm_num [num,den] at e
  have t := h.budget
  unfold total at t
  have la := R0_strictMonoOn.monotoneOn (show (2:ℝ) ∈ Ici 0 by norm_num)
    (show p.a ∈ Ici 0 from w.back.le) h.base
  have ua := R0_strictMonoOn.monotoneOn (show p.a ∈ Ici 0 from w.back.le)
    (show (10/3:ℝ) ∈ Ici 0 by norm_num) (by linarith [w.bridge,h.ordered])
  have uc := R0_strictMonoOn.monotoneOn (show p.c ∈ Ici 0 from cp.le)
    (show (4:ℝ) ∈ Ici 0 by norm_num) h.hubs.2
  obtain ⟨a,b,_⟩ := geometry h
  have m : 0 < mass (tilt p) := by unfold mass; nlinarith
  refine ⟨by linarith,by nlinarith [R0_deriv_pos (10/3) (by norm_num)],
    (strong_bounds h.hubs).1.le,by nlinarith [R0_deriv_pos 4 (by norm_num)],
    (spectral w).1.1,?_,?_,(spectral w).2.2⟩
  · rw [hub,div_le_iff₀ m]; unfold mass; nlinarith
  · rw [pendant,le_div_iff₀ m]; unfold mass; nlinarith [sq_nonneg (tilt p-1/2)]

def price (p : Paw) := center true 0 (6/5) p
def volume (p : Paw) := R0 p.a+2*R0 p.c+R0 p.b

private lemma accounting (h : Balanced p) :
    price p * volume p =
      R0 p.a + 2*R0 p.c + 12/5*(R0 p.c*hub (tilt p)) +
        R0 p.b*(-1+6/5*pendant (tilt p))-5/2 := by
  have w := sectorB h
  have cp := w.bridge.trans w.weak
  have hm := metric_positive w zero_lt_one le_rfl
  have d : volume p = ∑ i, weights 1 0 p i := by
    rw [Fin.sum_univ_four]
    change R0 p.a+2*R0 p.c+R0 p.b =
      1*(R0 p.a+0)+1*(R0 p.c+0)+1*(R0 p.c+0)+1*(R0 p.b+0)
    ring
  change mean (weights 1 0 p) (load (6/5) p) * _ = _
  rw [d,mean,div_mul_cancel₀ _ (mass_pos hm).ne',Fin.sum_univ_four]
  obtain ⟨a,c,e,b⟩ := form (6/5) p
  rw [a,e,c,b]
  simp only [weights,show edges p 0 = p.a by rfl,show edges p 1 = p.c by rfl,
    show edges p 2 = p.c by rfl,show edges p 3 = p.b by rfl,add_zero,one_mul,localForce]
  have t := h.budget
  unfold total at t
  linarith only [t,cancel w.back 1,cancel cp 1,cancel w.bridge (-1)]


private lemma price_band (h : Balanced p) :
    price p ∈ Icc (-11/100:ℝ) (1/4) ∧
    (9/10 ≤ p.b → -3/50 ≤ price p) ∧ (p.b ≤ 1/100 → price p ≤ 7/100) := by
  obtain ⟨a,A,c,C,u,U,v,V⟩ := prices h
  obtain ⟨b,B⟩ := small_ratio h.bridge
  have x := (R0_pos_lt_self _ h.bridge.1).1
  have y : 229/100 ≤ volume p := by unfold volume; linarith
  have z : 0 < volume p := by linarith
  have low := mul_nonneg (by linarith : 0 ≤ R0 p.c) u
  have high := mul_le_mul C U u (by norm_num)
  have lo := mul_le_mul_of_nonneg_left v x.le
  have hi := mul_le_mul_of_nonneg_left V x.le
  have e := accounting h
  refine ⟨⟨?_,?_⟩,?_,?_⟩
  · apply le_of_mul_le_mul_right _ z
    linarith only [a,c,x,y,low,lo,e]
  · apply le_of_mul_le_mul_right _ z
    linarith only [A,C,B,h.bridge.2,y,high,hi,e]
  · intro big
    apply le_of_mul_le_mul_right _ z
    linarith only [a,c,b,big,y,low,lo,e]
  · intro small
    obtain ⟨r,_,f,_⟩ := geometry h
    have s : tilt p ≤ 1/100 := by
      nlinarith [h.hubs.1,(spectral_bounds (sectorB h)).2.2.2]
    have m : 0 < mass (tilt p) := by unfold mass; nlinarith
    have q : hub (tilt p) ≤ 1/10000 := by
      rw [hub,div_le_iff₀ m]; unfold mass; nlinarith
    apply le_of_mul_le_mul_right _ z
    linarith only [A,C,B,small,y,mul_le_mul C q u (by norm_num),hi,e]

private lemma bridge_budget (h : Balanced p) :
    let q := advance true (6/5) p
    q.b ∈ Ioc (0:ℝ) 1 ∧ min p.b (1/200) ≤ q.b ∧ (p.b ≤ 1/100 → p.b < q.b) := by
  intro q
  have w := sectorB h
  obtain ⟨t,u,f,g⟩ := geometry h
  obtain ⟨_,_,_,_,_,_,v,V⟩ := prices h
  obtain ⟨z,l,r⟩ := price_band h
  have m : 0 < mass (tilt p) := by unfold mass; nlinarith
  have x := (R0_pos_lt_self _ w.bridge).1
  have y := (small_ratio h.bridge).2
  have d : q.b = 3*p.b/4+R0 p.b*(-1+6/5*pendant (tilt p)-price p) := bridge_step w true _
  have lo : 3*p.b/4 ≤ q.b := by
    rw [d]; exact le_add_of_nonneg_right (mul_nonneg x.le (by linarith [z.2]))
  have tiny (s : p.b ≤ 1/100) : p.b < q.b := by
    have a : tilt p ≤ 1/100 := by nlinarith [h.hubs.1,(spectral_bounds w).2.2.2]
    have b : 53/40 ≤ pendant (tilt p) := by
      rw [pendant,le_div_iff₀ m]; unfold mass; nlinarith
    have c : R0 p.b ^ 2 ≤ 1/100 := by nlinarith
    have k : 49*p.b/100 ≤ R0 p.b := by
      nlinarith [scha_sharp _ w.bridge,mul_le_mul_of_nonneg_left c w.bridge.le]
    have i := mul_le_mul_of_nonneg_left (show 13/25 ≤ -1+6/5*pendant (tilt p)-price p
      by linarith [r s]) x.le
    linarith only [i,k,d,w.bridge]
  refine ⟨⟨by linarith [w.bridge],?_⟩,?_,tiny⟩
  · suffices bound : R0 p.b*(-1+6/5*pendant (tilt p)-price p) ≤ 1-3*p.b/4 by linarith
    by_cases s : p.b ≤ 4/5
    · have a : -1+6/5*pendant (tilt p)-price p ≤ 71/100 := by linarith [z.1]
      linarith only [mul_le_mul_of_nonneg_left a x.le,y,s]
    by_cases j : p.b ≤ 9/10
    · have a : 1/5 ≤ tilt p := by nlinarith [h.hubs.2]
      have b : pendant (tilt p) ≤ 5/4 := by
        rw [pendant,div_le_iff₀ m]; unfold mass; nlinarith
      have k : -1+6/5*pendant (tilt p)-price p ≤ 61/100 := by linarith [z.1]
      linarith only [mul_le_mul_of_nonneg_left k x.le,y,j]
    · have a : 27/100 ≤ tilt p := by nlinarith [h.hubs.2]
      have b : pendant (tilt p) ≤ 6/5 := by
        rw [pendant,div_le_iff₀ m]; unfold mass; nlinarith
      have k : -1+6/5*pendant (tilt p)-price p ≤ 1/2 := by linarith [l (by linarith)]
      linarith only [mul_le_mul_of_nonneg_left k x.le,y,h.bridge.2]
  · by_cases s : p.b ≤ 1/100
    · exact min_le_of_left_le (tiny s).le
    · exact min_le_of_right_le (by linarith)

theorem balanced_step (h : Balanced p) :
    let q := advance true (6/5) p
    Balanced q ∧ min p.b (1/200) ≤ q.b ∧ (p.b ≤ 1/100 → p.b < q.b) := by
  intro q
  have w := sectorB h
  have cp := w.bridge.trans w.weak
  obtain ⟨b,lo,tiny⟩ := bridge_budget h
  have tot : total q = 10 := (conserved w _).trans h.budget
  have a : q.a = 3*p.a/4+R0 p.a*(1+0-price p) := by
    change p.a+1*(R0 p.a+0)*(load (6/5) p 0-price p) = _
    rw [(form _ _).1,donor_step w.back]
  have c : q.c = 3*p.c/4+R0 p.c*(1+6/5*hub (tilt p)-price p) := by
    change p.c+1*(R0 p.c+0)*(load (6/5) p 1-price p) = _
    rw [(form _ _).2.1,donor_step cp]
  have z := (price_band h).1.2
  have base : 2 ≤ q.a := by
    rw [a]
    linarith only [h.base,mul_le_mul (prices h).1
      (show 3/4 ≤ 1+0-price p by linarith) (by norm_num) (by linarith [(prices h).1])]
  have ord : q.a ≤ q.c := by
    have mono := R0_strictMonoOn.monotoneOn (show p.a ∈ Ici 0 from w.back.le)
      (show p.c ∈ Ici 0 from cp.le) h.ordered
    linarith only [a,c,h.ordered,mul_le_mul_of_nonneg_right mono
      (show 0 ≤ 1-price p by linarith),mul_nonneg (R0_pos_lt_self _ cp).1.le (spectral w).1.1]
  have eq : q.a+2*q.c+q.b = 10 := tot
  have bound : q.b ∈ Ioc (0:ℝ) 1 := b
  exact ⟨⟨base,ord,⟨by linarith [bound.2],by linarith [bound.1]⟩,b,tot⟩,lo,tiny⟩

/-- At the matched seed, the higher price protects all edges and the
spectral gap for all time while the total remains exactly ten. -/
theorem budget_survival (n : ℕ) :
    let q := orbit true (6/5) seed n
    Balanced q ∧ 1/200 ≤ q.b ∧ 1/200 ≤ gap q := by
  induction n with
  | zero =>
    have h : Balanced seed := by constructor <;> norm_num [seed,Str,total]
    have a : 1/200 ≤ seed.b := by norm_num [seed]
    exact ⟨h,a,a.trans (spectral_bounds (sectorB h)).2.2.1⟩
  | succ n ih =>
    obtain ⟨h,b,_⟩ := balanced_step ih.1
    have e := (le_min ih.2.1 le_rfl).trans b
    exact ⟨h,e,e.trans (spectral_bounds (sectorB h)).2.2.1⟩


/-- The original coexistence test is nonvacuous even under the same
antipodal load, bulk gain and cost. An overbuilt clique can pay for
a sufficiently small flat transfer. This statement is instantaneous. -/
theorem flat_positive :
    let p : Paw := ⟨4,4,1/1000⟩
    0 < velocity 1 8 (1/200) loadPhase p 3 ∧ 0 < rate 1 8 (1/200) loadPhase p := by
  intro p
  let v := velocity 1 8 (1/200) loadPhase p
  let g := load (1/200) p
  have h : Box p := by constructor <;> norm_num [p,Str]
  have w := sector h
  have u := (spectral w).1
  have e : p.b = 1/1000 := rfl
  have bv : v 3 = -p.b/4-R0 p.b+1/200*(pendant (tilt p)-avg (tilt p)) := by
    have a := euler (1/200) p 3
    change 3*p.b/4-R0 p.b+1/200*(pendant (tilt p)-avg (tilt p)) = p.b+v 3 at a
    linarith only [a]
  have inc : 0 < v 3 := by
    linarith only [bv,e,(small_ratio h.bridge).2,(transfer_bounds h).2.2.1]
  have small : v 3 ≤ 1/100 := by
    linarith only [bv,e,(small_ratio h.bridge).1,(transfer_bounds h).2.2.2]
  have b := (force_gap (wide h) (μ := 1/200) (by norm_num [Low])).1.1
  have loss : -1/60 ≤ g 3 * v 3 := by
    have m : -5/3 ≤ g 3 := b
    linarith only [mul_le_mul_of_nonneg_right m inc.le,small]
  have d := R0_deriv_pos 4 (by norm_num)
  have x : R0 4 ≤ 9/10 := by nlinarith
  have y : 10/9 ≤ clrCostSlope 8 4 := by
    have a := (R0_pos_lt_self 4 (by norm_num)).1
    rw [clrCostSlope,le_div_iff₀ (by positivity)]
    linarith
  have ga : g 0 ≤ -1/10 := by
    unfold g
    rw [(form _ _).1,localForce,show p.a = 4 by rfl]
    linarith
  have gc : g 1 ≤ -1/10 := by
    unfold g
    rw [(form _ _).2.1,localForce,show p.c = 4 by rfl]
    linarith [u.2]
  have va : v 0 ≤ -1/10 := by
    have a := euler (1/200) p 0
    change 3*4/4+R0 4-1/200*avg (tilt p) = 4+v 0 at a
    linarith only [a,x,(signs w).1]
  have vc : v 1 ≤ -1/10 := by
    have a := euler (1/200) p 1
    change 3*4/4+R0 4-1/200*(avg (tilt p)-hub (tilt p)) = 4+v 1 at a
    linarith only [a,x,(signs w).2.1]
  have pay {a c : ℝ} (ha : a ≤ -1/10) (hc : c ≤ -1/10) : 1/100 ≤ a*c := by
    nlinarith
  refine ⟨inc,?_⟩
  simp only [rate,phase_stationary,sq,zero_mul,Finset.sum_const_zero,zero_add,Fin.sum_univ_four]
  change 0 < g 0*v 0 + g 1*v 1 + g 1*v 1 + g 3*v 3
  linarith only [pay ga va,pay gc vc,loss]

end

def node_flat_iff : NodeMeta :=
  { decl := ``flat_iff, rung := 0, kind := .proven, root := .spine,
    title := "The flat rule protects the bridge with nonnegative capital rate exactly under two work inequalities",
    paper := "MetricPawAscent.lean" }

def node_flat_cross : NodeMeta :=
  { decl := ``flat_cross, rung := 0, kind := .proven, root := .spine,
    title := "Flat transfer and CLR bulk contribute two signed cross terms",
    paper := "MetricPawAscent.lean" }

def node_metric_positive : NodeMeta :=
  { decl := ``metric_positive, rung := 0, kind := .proven, root := .mathematics,
    title := "Regularized Bessel mobility is positive on every positive paw edge",
    paper := "MetricPawAscent.lean" }

def node_total_zero : NodeMeta :=
  { decl := ``total_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "Mobility centering conserves the full strength budget",
    paper := "MetricPawAscent.lean" }

def node_orthogonal : NodeMeta :=
  { decl := ``orthogonal, rung := 0, kind := .proven, root := .mathematics,
    title := "The removed component is orthogonal to budget-neutral motion in the inverse mobility metric",
    paper := "MetricPawAscent.lean" }

def node_projected_work : NodeMeta :=
  { decl := ``projected_work, rung := 0, kind := .proven, root := .mathematics,
    title := "Projected edge work equals the weighted variance of the joint force",
    paper := "MetricPawAscent.lean" }

def node_direct_work : NodeMeta :=
  { decl := ``direct_work, rung := 0, kind := .proven, root := .mathematics,
    title := "Direct edge work equals the weighted sum of squared joint forces",
    paper := "MetricPawAscent.lean" }

def node_rescue_tests : NodeMeta :=
  { decl := ``rescue_tests, rung := 0, kind := .proven, root := .mathematics,
    title := "Projected rescue requires beating the weighted mean and direct rescue requires positive force",
    paper := "MetricPawAscent.lean" }

def node_strict_work : NodeMeta :=
  { decl := ``strict_work, rung := 0, kind := .proven, root := .mathematics,
    title := "A single off-mean force makes projected edge work strictly positive",
    paper := "MetricPawAscent.lean" }

def node_differential : NodeMeta :=
  { decl := ``differential, rung := 0, kind := .proven, root := .spine,
    title := "The simple paw joint capital derivative pairs the full gradient with compatible edge velocities",
    paper := "MetricPawAscent.lean" }

def node_projected_ascent : NodeMeta :=
  { decl := ``projected_ascent, rung := 0, kind := .proven, root := .spine,
    title := "Full projection conserves total strength and gives a nonnegative continuous joint capital rate",
    paper := "MetricPawAscent.lean" }

def node_direct_ascent : NodeMeta :=
  { decl := ``direct_ascent, rung := 0, kind := .proven, root := .spine,
    title := "Direct mobility ascent has a nonnegative continuous joint capital rate",
    paper := "MetricPawAscent.lean" }

def node_direct_clr : NodeMeta :=
  { decl := ``direct_clr, rung := 0, kind := .proven, root := .spine,
    title := "Direct unregularized ascent adds the mobility-scaled spectral force to exact CLR",
    paper := "MetricPawAscent.lean" }

def node_projected_clr : NodeMeta :=
  { decl := ``projected_clr, rung := 0, kind := .proven, root := .spine,
    title := "Constrained CLR equals full mobility projection on positive edges",
    paper := "MetricPawAscent.lean" }

def node_clr_budget_power : NodeMeta :=
  { decl := ``clr_budget_power, rung := 0, kind := .proven, root := .spine,
    title := "Constrained CLR has zero total drift and exact weighted square production",
    paper := "MetricPawAscent.lean" }

def node_force_gap : NodeMeta :=
  { decl := ``force_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "The opposed bridge falls below every donor force in the low-gain region",
    paper := "MetricPawAscent.lean" }

def node_mean_gap : NodeMeta :=
  { decl := ``mean_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "Every nonnegative common mobility floor preserves a strict bridge deficit against the mean",
    paper := "MetricPawAscent.lean" }

def node_alternatives : NodeMeta :=
  { decl := ``alternatives, rung := 0, kind := .proven, root := .mathematics,
    title := "The two Euler drifts implement the projected and direct laws",
    paper := "MetricPawAscent.lean" }

def node_sacrifice : NodeMeta :=
  { decl := ``sacrifice, rung := 0, kind := .proven, root := .mathematics,
    title := "Both metric laws gain edge capital while sacrificing the bridge throughout the low-gain region",
    paper := "MetricPawAscent.lean" }

def node_settled_comparison : NodeMeta :=
  { decl := ``settled_comparison, rung := 0, kind := .proven, root := .spine,
    title := "Both metric laws reverse bridge growth at the settled clique counterexample",
    paper := "MetricPawAscent.lean" }

def node_opposite_signs : NodeMeta :=
  { decl := ``opposite_signs, rung := 0, kind := .proven, root := .spine,
    title := "Flat and metric laws can have opposite signs for both bridge drift and edge work",
    paper := "MetricPawAscent.lean" }

def node_simultaneous : NodeMeta :=
  { decl := ``simultaneous, rung := 0, kind := .proven, root := .mathematics,
    title := "Every edge takes its own simultaneous unit Euler step",
    paper := "MetricPawAscent.lean" }

def node_conserved : NodeMeta :=
  { decl := ``conserved, rung := 0, kind := .proven, root := .mathematics,
    title := "Projected Euler preserves the total strength exactly",
    paper := "MetricPawAscent.lean" }

def node_safe_step : NodeMeta :=
  { decl := ``safe_step, rung := 0, kind := .proven, root := .mathematics,
    title := "Low-gain Euler keeps donors strong while contracting the opposed bridge",
    paper := "MetricPawAscent.lean" }

def node_metric_drain : NodeMeta :=
  { decl := ``metric_drain, rung := 0, kind := .proven, root := .mathematics,
    title := "Low-gain metric Euler sends bridge and spectral gap to zero without finite disconnection",
    paper := "MetricPawAscent.lean" }

def node_matched : NodeMeta :=
  { decl := ``matched, rung := 0, kind := .proven, root := .mathematics,
    title := "At the matched seed flat transfer maintains a floor while both metric laws drain",
    paper := "MetricPawAscent.lean" }

def node_speed : NodeMeta :=
  { decl := ``speed, rung := 0, kind := .proven, root := .mathematics,
    title := "Bessel mobility limits speed near zero and a mobility floor accelerates positive drive",
    paper := "MetricPawAscent.lean" }

def node_high_step : NodeMeta :=
  { decl := ``high_step, rung := 0, kind := .proven, root := .mathematics,
    title := "A larger spectral price gives a direct Euler invariant bridge floor",
    paper := "MetricPawAscent.lean" }

def node_high_survival : NodeMeta :=
  { decl := ``high_survival, rung := 0, kind := .proven, root := .mathematics,
    title := "Direct Euler preserves a positive bridge and connectivity floor at the higher price",
    paper := "MetricPawAscent.lean" }

def node_balanced_step : NodeMeta :=
  { decl := ``balanced_step, rung := 0, kind := .proven, root := .mathematics,
    title := "The higher price preserves the projected donor region and grows sufficiently small bridges",
    paper := "MetricPawAscent.lean" }

def node_budget_survival : NodeMeta :=
  { decl := ``budget_survival, rung := 0, kind := .proven, root := .mathematics,
    title := "At fixed total strength the higher price preserves the bridge and spectral gap indefinitely",
    paper := "MetricPawAscent.lean" }

def node_flat_positive : NodeMeta :=
  { decl := ``flat_positive, rung := 0, kind := .proven, root := .spine,
    title := "An overbuilt clique permits bridge growth and positive joint rate under the original flat transfer",
    paper := "MetricPawAscent.lean" }

end Foundation.Rung0.MetricPawAscent
