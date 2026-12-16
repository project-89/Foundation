import Foundation.Rung0_Substrate.MetricPawAscent

/-!
# A local connectivity threshold on a paw with unequal hub links

Edge order 12,13,23,34. Consider a fixed positive core and let the
bridge approach zero through positive values. This is a family of
instantaneous states of the living laws, not a frozen-core trajectory.
The endpoint is singular for the cost slope and the Fiedler mode.
Every limit below is one-sided. Local growth does not by itself imply
persistence along a moving core.
-/

namespace Foundation.Rung0.PawConnectivityThreshold

open Foundation.Meta Foundation.Bessel JointCoherenceAscent Real Filter Set Topology
open PawFiedlerRedistribution (V graph)
open MetricPawAscent (direct project mean)

noncomputable section

structure Core where
  a : ℝ
  u : ℝ
  v : ℝ
  ha : 0 < a
  hu : 0 < u
  hv : 0 < v

variable (q : Core) {b z : ℝ}

def net (b : ℝ) : Fin 4 → V :=
  ![![0,q.a,q.u,0],![q.a,0,q.v,0],![q.u,q.v,0,b],![0,0,b,0]]

def Small (b : ℝ) := 0 < b ∧ 2*b < min q.u q.v
def det (z : ℝ) := q.a*((q.u-z)+(q.v-z)) + (q.u-z)*(q.v-z)
def left (z : ℝ) := z*(2*q.a+q.v-z)/det q z
def right (z : ℝ) := z*(2*q.a+q.u-z)/det q z
def excess (z : ℝ) := left q z + right q z
def vec (z : ℝ) : V := ![1+left q z,1+right q z,1,-(3+excess q z)]
def equation (b z : ℝ) := z*(3+excess q z) - b*(4+excess q z)

private lemma positive (h : z < min q.u q.v) : 0 < det q z := by
  have a := q.ha
  have u := sub_pos.mpr (lt_min_iff.mp h).1
  have v := sub_pos.mpr (lt_min_iff.mp h).2
  unfold det
  positivity

private lemma offsets (h : z < min q.u q.v) (hz : 0 < z) :
    0 < left q z ∧ 0 < right q z ∧ 0 < excess q z := by
  have a := q.ha
  have x : 0 < left q z := div_pos (mul_pos hz (by linarith [(lt_min_iff.mp h).2])) (positive q h)
  have y : 0 < right q z := div_pos (mul_pos hz (by linarith [(lt_min_iff.mp h).1])) (positive q h)
  exact ⟨x,y,add_pos x y⟩

private lemma existence (h : Small q b) :
    ∃ z ∈ Icc b (2*b), equation q b z = 0 := by
  have d (x) (hx : x ∈ Icc b (2*b)) := (positive q (hx.2.trans_lt h.2)).ne'
  have c : ContinuousOn (equation q b) (Icc b (2*b)) := by
    unfold equation excess left right
    have cd : ContinuousOn (det q) (Icc b (2*b)) := by unfold det; fun_prop
    have l : ContinuousOn (fun x => x*(2*q.a+q.v-x)/det q x) (Icc b (2*b)) :=
      ContinuousOn.div (by fun_prop) cd d
    have r : ContinuousOn (fun x => x*(2*q.a+q.u-x)/det q x) (Icc b (2*b)) :=
      ContinuousOn.div (by fun_prop) cd d
    exact (continuousOn_id.mul (continuousOn_const.add (l.add r))).sub
      (continuousOn_const.mul (continuousOn_const.add (l.add r)))
  have hb := h.1
  apply intermediate_value_Icc (by linarith : b ≤ 2*b) c
  unfold equation
  exact ⟨by linarith,by nlinarith [(offsets q h.2 (by linarith)).2.2]⟩

open scoped Classical in
def eigen (b : ℝ) := if h : Small q b then (existence q h).choose else 0

theorem root_spec (h : Small q b) :
    0 < eigen q b ∧ eigen q b < min q.u q.v ∧
    eigen q b ≤ 2*b ∧ equation q b (eigen q b) = 0 := by
  rw [eigen,dif_pos h]
  obtain ⟨⟨a,c⟩,e⟩ := (existence q h).choose_spec
  exact ⟨h.1.trans_le a,c.trans_lt h.2,c,e⟩

private lemma rows (b : ℝ) (x : V) :
    weightedLaplacianApply (net q b) x =
      ![q.a*(x 0-x 1)+q.u*(x 0-x 2),q.a*(x 1-x 0)+q.v*(x 1-x 2),
        q.u*(x 2-x 0)+q.v*(x 2-x 1)+b*(x 2-x 3),b*(x 3-x 2)] := by
  funext i
  fin_cases i <;>
    simp [weightedLaplacianApply,net,Fin.sum_univ_four,Matrix.cons_val_two,Matrix.cons_val_three]

private lemma pair (h : Small q b) :
    IsLaplacianEigenpair (net q b) (eigen q b) (vec q (eigen q b)) := by
  let z := eigen q b
  have d : 0 < det q z := positive q (root_spec q h).2.1
  have e : equation q b z = 0 := (root_spec q h).2.2.2
  unfold equation at e
  have f : q.a*(left q z-right q z)+q.u*left q z = z*(1+left q z) := by
    unfold left right
    field_simp
    unfold det
    ring
  have g : q.a*(right q z-left q z)+q.v*right q z = z*(1+right q z) := by
    unfold left right
    field_simp
    unfold det
    ring
  change IsLaplacianEigenpair (net q b) z (vec q z)
  intro i
  rw [rows]
  unfold excess at e
  fin_cases i <;> simp [vec,excess,Matrix.cons_val_two,Matrix.cons_val_three] <;>
    linarith only [e,f,g]

/-- Eliminate the first two rows. Below the hub scale the third
coordinate determines every component, including its sign. -/
private lemma shape {x : V} (p : IsLaplacianEigenpair (net q b) z x)
    (hz : 0 < z) (lt : z < min q.u q.v) :
    x = x 2 • vec q z := by
  unfold IsLaplacianEigenpair at p
  simp only [rows] at p
  have e := p 0
  have f := p 1
  have g := p 2
  have k := p 3
  simp [Matrix.cons_val_two,Matrix.cons_val_three] at e f g k
  have s : x 0 + x 1 + x 2 + x 3 = 0 := by
    apply mul_left_cancel₀ hz.ne'
    linear_combination -e-f-g-k
  have d := positive q lt
  have a : x 0 = x 2 * (1+left q z) := by
    unfold left
    field_simp
    unfold det
    linear_combination (q.a+q.v-z)*e + q.a*f
  have c : x 1 = x 2 * (1+right q z) := by
    unfold right
    field_simp
    unfold det
    linear_combination q.a*e + (q.a+q.u-z)*f
  funext i
  fin_cases i <;> simp [vec,excess,Matrix.cons_val_two,Matrix.cons_val_three] <;>
    linarith only [s,a,c]

private lemma least (h : Small q b) (r : ℝ) (x : V)
    (p : IsLaplacianEigenpair (net q b) r x) (ne : x ≠ 0) (hr : 0 < r) : eigen q b ≤ r := by
  by_contra! bad
  let z := eigen q b
  let y := vec q z
  have k : IsLaplacianEigenpair (net q b) z y := pair q h
  have lt := bad.trans (root_spec q h).2.1
  have eq := shape q p hr lt
  have nz : x 2 ≠ 0 := by
    intro e
    apply ne
    rw [eq,e,zero_smul]
  have ortho : x 0*y 0+x 1*y 1+x 2*y 2+x 3*y 3 = 0 := by
    apply mul_left_cancel₀ (show z-r ≠ 0 from (sub_pos.mpr bad).ne')
    unfold IsLaplacianEigenpair at p k
    simp only [rows] at p k
    have p0 := p 0
    have p1 := p 1
    have p2 := p 2
    have p3 := p 3
    have k0 := k 0
    have k1 := k 1
    have k2 := k 2
    have k3 := k 3
    simp [Matrix.cons_val_two,Matrix.cons_val_three] at p0 p1 p2 p3 k0 k1 k2 k3
    linear_combination y 0*p0+y 1*p1+y 2*p2+y 3*p3-x 0*k0-x 1*k1-x 2*k2-x 3*k3
  have a : 0 < (1+left q r)*(1+left q z)+(1+right q r)*(1+right q z)+1+
      (3+excess q r)*(3+excess q z) := by
    obtain ⟨i,j,l⟩ := offsets q lt hr
    obtain ⟨m,n,o⟩ := offsets q (z := z) (root_spec q h).2.1 (root_spec q h).1
    positivity
  apply (mul_ne_zero nz a.ne')
  rw [eq] at ortho
  simp [y,vec,Matrix.cons_val_two,Matrix.cons_val_three] at ortho
  linarith only [ortho]

def normSq (z : ℝ) := (1+left q z)^2+(1+right q z)^2+1+(3+excess q z)^2
def unit (b : ℝ) : V := fun i => vec q (eigen q b) i / √(normSq q (eigen q b))

private lemma norm_pos (z : ℝ) : 0 < normSq q z := by unfold normSq; positivity

theorem simple (h : Small q b) :
    IsSimpleFiedlerEigenpair (net q b) (eigen q b) (unit q b) := by
  have s := root_spec q h
  have m := sqrt_pos.mpr (norm_pos q (eigen q b))
  refine ⟨?_,?_,?_,s.1,?_,?_,least q h,?_⟩
  · intro i j
    fin_cases i <;> fin_cases j <;> rfl
  · intro i j
    fin_cases i <;> fin_cases j <;>
      first | exact le_rfl | exact q.ha.le | exact q.hu.le | exact q.hv.le | exact h.1.le
  · intro i
    calc
      _ = weightedLaplacianApply (net q b) (vec q (eigen q b)) i / √(normSq q (eigen q b)) := by
        unfold weightedLaplacianApply unit
        rw [Finset.sum_div]
        exact Finset.sum_congr rfl fun j _ => by ring
      _ = _ := by rw [pair q h i,unit,mul_div_assoc]
  · simp [Fin.sum_univ_four,unit,vec,excess,Matrix.cons_val_two,Matrix.cons_val_three]
    ring
  · rw [Fin.sum_univ_four]
    simp only [unit,div_pow,sq_sqrt (norm_pos _ _).le]
    rw [← add_div,← add_div,← add_div,← div_self (norm_pos q (eigen q b)).ne']
    congr 1
    simp [vec,normSq,Matrix.cons_val_two,Matrix.cons_val_three]
    ring
  · intro x p
    refine ⟨x 2 * √(normSq q (eigen q b)),?_⟩
    funext i
    rw [Pi.smul_apply,smul_eq_mul,unit,congrFun (shape q p s.1 s.2.1) i,Pi.smul_apply,smul_eq_mul]
    field_simp


/-! ## Actual normalized edge sensitivities -/

def scores (b : ℝ) : V :=
  let z := eigen q b
  fun i => ![(left q z-right q z)^2,(left q z)^2,(right q z)^2,
    (4+excess q z)^2] i / normSq q z

theorem edge_scores (b : ℝ) (i : Fin 4) :
    scores q b i = (bondDiff graph (unit q b) i)^2 := by
  rw [bondDiff,unit,unit,← sub_div,div_pow,sq_sqrt (norm_pos _ _).le]
  fin_cases i <;> simp [scores,vec,graph,Matrix.cons_val_two,Matrix.cons_val_three]
  ring

theorem derivative (h : Small q b) (i : Fin 4)
    (branch : DifferentiableEdgeEigenbranchAt (net q b) (graph.src i) (graph.dst i))
    (atGap : branch.lambda 0 = eigen q b) (normalized : (∑ j, (branch.v 0 j)^2) = 1) :
    branch.lambdaDot = scores q b i := by
  have distinct : graph.src i ≠ graph.dst i := by fin_cases i <;> decide
  rw [edge_scores]
  exact simpleFiedlerEdgeEigenbranch_derivative _ _ _ distinct _ _ (simple q h)
    branch atGap normalized

theorem back_exact (b : ℝ) :
    scores q b 0 = (eigen q b*(q.v-q.u)/det q (eigen q b))^2 / normSq q (eigen q b) := by
  change (left q _-right q _)^2 / _ = _
  unfold left right
  ring

theorem back_active (h : Small q b) : 0 < scores q b 0 ↔ q.u ≠ q.v := by
  obtain ⟨x,y,_⟩ := root_spec q h
  rw [back_exact,div_pos_iff_of_pos_right (norm_pos _ _),sq_pos_iff]
  simp [x.ne',(positive q y).ne',sub_ne_zero,ne_comm]

/-- The weaker hub has greater sensitivity. At equal mobility and
equal bulk force this means the stronger hub donates more. -/
theorem hub_order (h : Small q b) : scores q b 2 < scores q b 1 ↔ q.u < q.v := by
  let z := eigen q b
  obtain ⟨x,y,_⟩ := root_spec q h
  obtain ⟨l,r,_⟩ := offsets q y x
  change right q z ^ 2 / normSq q z < left q z ^ 2 / normSq q z ↔ _
  rw [div_lt_div_iff_of_pos_right (norm_pos _ _),sq_lt_sq₀ r.le l.le,right,left,
    div_lt_div_iff_of_pos_right (positive q y),mul_lt_mul_iff_right₀ x]
  exact ⟨fun e => by linarith,fun e => by linarith⟩

/-- For the flat centered channel the largest donor need not be the
back edge. This criterion compares it with the stronger hub v. -/
theorem donor_switch (h : Small q b) (order : q.u < q.v) :
    scores q b 2 < scores q b 0 ↔ 2*q.a+2*q.u-eigen q b < q.v := by
  let z := eigen q b
  obtain ⟨x,y,_⟩ := root_spec q h
  have d := positive q y
  have t := div_pos (mul_pos x (sub_pos.mpr order)) d
  rw [back_exact]
  change right q z ^ 2 / normSq q z < _ / _ ↔ _
  rw [div_lt_div_iff_of_pos_right (norm_pos _ _),sq_lt_sq₀ (offsets q y x).2.1.le t.le,
    right,div_lt_div_iff_of_pos_right d,mul_lt_mul_iff_right₀ x]
  constructor <;> intro e <;> linarith

def loss (z : ℝ) :=
  (8*excess q z + 4*left q z^2 + 4*right q z^2 + excess q z^2)/(3*normSq q z)

theorem bridge_deficit (b : ℝ) : 4/3 - scores q b 3 = loss q (eigen q b) := by
  let z := eigen q b
  change 4/3 - (4+excess q z)^2 / normSq q z = loss q z
  have d := norm_pos q z
  unfold loss
  field_simp
  unfold normSq excess
  ring

theorem bridge_strict (h : Small q b) : scores q b 3 ∈ Ioo (0:ℝ) (4/3) := by
  obtain ⟨x,y,_⟩ := root_spec q h
  have t := (offsets q y x).2.2
  have d := norm_pos q (eigen q b)
  constructor
  · change 0 < (4+excess q (eigen q b))^2 / normSq q (eigen q b)
    positivity
  · rw [← sub_pos,bridge_deficit]
    unfold loss
    positivity

/-! ## Limits and the first correction -/

private lemma nearby : ∀ᶠ b in 𝓝[>] (0:ℝ), Small q b := by
  filter_upwards [Ioo_mem_nhdsGT (half_pos (lt_min q.hu q.hv))] with b hb
  exact ⟨hb.1,by linarith [hb.2]⟩

private lemma vanish : Tendsto (eigen q) (𝓝[>] 0) (𝓝 0) := by
  have a : Tendsto (fun b : ℝ => 2*b) (𝓝[>] 0) (𝓝 0) := by
    simpa using (show Tendsto (fun b : ℝ => b) (𝓝[>] 0) (𝓝 0) from nhdsWithin_le_nhds).const_mul 2
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le'
    tendsto_const_nhds a ((nearby q).mono fun _ h => (root_spec q h).1.le)
      ((nearby q).mono fun _ h => (root_spec q h).2.2.1)

private lemma regular : ContinuousAt (left q) 0 ∧ ContinuousAt (right q) 0 ∧
    ContinuousAt (excess q) 0 ∧ ContinuousAt (normSq q) 0 := by
  have n := (positive q (lt_min q.hu q.hv)).ne'
  have d : ContinuousAt (det q) 0 := by unfold det; fun_prop
  have l : ContinuousAt (left q) 0 := by unfold left; exact ContinuousAt.div (by fun_prop) d n
  have r : ContinuousAt (right q) 0 := by unfold right; exact ContinuousAt.div (by fun_prop) d n
  have t : ContinuousAt (excess q) 0 := l.add r
  exact ⟨l,r,t,by unfold normSq; fun_prop⟩

theorem limits :
    Tendsto (fun b => scores q b 0) (𝓝[>] 0) (𝓝 0) ∧
    Tendsto (fun b => scores q b 1) (𝓝[>] 0) (𝓝 0) ∧
    Tendsto (fun b => scores q b 2) (𝓝[>] 0) (𝓝 0) ∧
    Tendsto (fun b => scores q b 3) (𝓝[>] 0) (𝓝 (4/3)) := by
  obtain ⟨l,r,t,m⟩ := regular q
  have d := (norm_pos q 0).ne'
  have a := (((l.sub r).pow 2).div m d).tendsto.comp (vanish q)
  have c := ((l.pow 2).div m d).tendsto.comp (vanish q)
  have e := ((r.pow 2).div m d).tendsto.comp (vanish q)
  have f := (((continuousAt_const (y := (4:ℝ)) |>.add t).pow 2).div m d).tendsto.comp (vanish q)
  norm_num [left,right,normSq,excess] at a c e f
  exact ⟨a,c,e,f⟩


/-- Linear loss of bridge sensitivity per unit bridge strength. -/
def penalty := (8/27)*(4*q.a+q.u+q.v)/det q 0

private def L (z : ℝ) := (2*q.a+q.v-z)/det q z
private def R (z : ℝ) := (2*q.a+q.u-z)/det q z

private def correction (z : ℝ) :=
  ((4+excess q z)/(3+excess q z)) *
    (8*(L q z+R q z)+4*L q z*left q z+4*R q z*right q z+
      (L q z+R q z)*excess q z)/(3*normSq q z)

private lemma factor (h : Small q b) :
    (4/3-scores q b 3)/b = correction q (eigen q b) := by
  let z := eigen q b
  have e : equation q b z = 0 := (root_spec q h).2.2.2
  have t : 0 < excess q z := (offsets q (root_spec q h).2.1 (root_spec q h).1).2.2
  have r : (4+excess q z)/(3+excess q z)*b = z := by
    rw [div_mul_eq_mul_div,div_eq_iff (by positivity)]
    unfold equation at e
    linarith
  rw [bridge_deficit,div_eq_iff h.1.ne']
  change loss q z = correction q z*b
  unfold correction loss
  rw [div_mul_eq_mul_div,mul_right_comm _ _ b,r]
  have a : left q z = z*L q z := by unfold left L; ring
  have c : right q z = z*R q z := by unfold right R; ring
  unfold excess
  rw [a,c]
  ring

theorem first_order :
    Tendsto (fun b => (4/3-scores q b 3)/b) (𝓝[>] 0) (𝓝 (penalty q)) := by
  obtain ⟨l,r,t,m⟩ := regular q
  have n := (positive q (lt_min q.hu q.hv)).ne'
  have d : ContinuousAt (det q) 0 := by unfold det; fun_prop
  have a : ContinuousAt (L q) 0 := by unfold L; exact ContinuousAt.div (by fun_prop) d n
  have c : ContinuousAt (R q) 0 := by unfold R; exact ContinuousAt.div (by fun_prop) d n
  have h : 3+excess q 0 ≠ 0 := by norm_num [excess,left,right]
  have k := (mul_pos (show (0:ℝ) < 3 by norm_num) (norm_pos q 0)).ne'
  have f : ContinuousAt (correction q) 0 := by unfold correction; fun_prop (disch := assumption)
  have e : correction q 0 = penalty q := by
    unfold correction penalty normSq excess left right L R
    ring
  rw [← e]
  exact (f.tendsto.comp (vanish q)).congr' ((nearby q).mono fun _ hb => (factor q hb).symm)

def even : Core :=
  ⟨q.a,(q.u+q.v)/2,(q.u+q.v)/2,q.ha,half_pos (add_pos q.hu q.hv),half_pos (add_pos q.hu q.hv)⟩

/-- Holding a and the sum of the hub weights fixed, imbalance strictly
increases the first correction. The leading limit itself is unchanged. -/
theorem asymmetry (hne : q.u ≠ q.v) : penalty (even q) < penalty q := by
  have d := positive q (lt_min q.hu q.hv)
  have k := positive (even q) (lt_min (even q).hu (even q).hv)
  have u : det q 0 < det (even q) 0 := by
    unfold det even
    dsimp
    nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr hne)]
  have e : 4*(even q).a+(even q).u+(even q).v = 4*q.a+q.u+q.v := by simp [even]; ring
  have x := q.ha
  have y := q.hu
  have z := q.hv
  rw [penalty,penalty,e]
  exact div_lt_div_of_pos_left (by positivity) d u

theorem finite_asymmetry (hne : q.u ≠ q.v) :
    ∀ᶠ b in 𝓝[>] (0:ℝ), scores q b 3 < scores (even q) b 3 := by
  filter_upwards [(first_order (even q)).eventually_lt (first_order q) (asymmetry q hne),
    nearby q] with b e hb
  linarith only [(div_lt_div_iff_of_pos_right hb.1).mp e]


/-! ## The singular CLR endpoint and the exact finite bridge test -/

def costForce (r δ b : ℝ) := cos δ - clrCostSlope r b
def critical (r δ ρ : ℝ) := 3/4*(4/r-cos δ+ρ)

variable {r : ℝ}

theorem cost_limit (hr : 0 < r) :
    Tendsto (clrCostSlope r) (𝓝[>] 0) (𝓝 (4/r)) := by
  have e : Tendsto (fun x : ℝ => R0 x / x) (𝓝[>] 0) (𝓝 (1/2)) := by
    have d := (hasDerivAt_iff_tendsto_slope.mp hasDerivAt_R0_zero).mono_left (nhdsGT_le_nhdsNE 0)
    refine d.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with x _
    rw [slope_def_field,R0_zero,sub_zero,sub_zero]
  have k := (tendsto_const_nhds (x := (2:ℝ))).div (e.const_mul r) (by positivity)
  rw [show 2/(r*(1/2)) = 4/r by ring] at k
  refine k.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with x hx
  have xp : 0 < x := hx
  have u := (R0_pos_lt_self _ xp).1
  change 2/(r*(R0 x/x)) = 2*x/(r*R0 x)
  field_simp

theorem cost_strict (hr : 0 < r) (hb : 0 < b) : 4/r < clrCostSlope r b := by
  have a := (R0_pos_lt_self _ hb).1
  rw [clrCostSlope,div_lt_div_iff₀ hr (by positivity)]
  nlinarith [mul_lt_mul_of_pos_left (SettledLattice.R0_lt_half hb) hr]

theorem benchmark : critical 8 π 0 = 9/8 := by norm_num [critical]

/-- Donor bulk forces can differ. The bridge sees their mobility-weighted
average only under projection. The bridge itself is excluded from it. -/
def donorMean (m x : V) := (m 0*x 0+m 1*x 1+m 2*x 2)/(m 0+m 1+m 2)
def offset (pr : Bool) (m x : V) := if pr then donorMean m x else 0
def effective (pr : Bool) (m : V) (b : ℝ) := scores q b 3-offset pr m (scores q b)
def mobility (m : V) (b : ℝ) : V := ![m 0,m 1,m 2,R0 b]
def forces (r δ μ : ℝ) (F : V) (b : ℝ) : V := fun i =>
  ![F 0,F 1,F 2,costForce r δ b] i + μ*scores q b i
def law (pr : Bool) (m G : V) := if pr then project m G else direct m G
def speed (pr : Bool) (m F : V) (r δ μ b : ℝ) :=
  law pr (mobility m b) (forces q r δ μ F b) 3

def Donors (m : V) := 0 < m 0 ∧ 0 < m 1 ∧ 0 < m 2
variable {m : V}

private lemma denom (hm : Donors m) : 0 < m 0+m 1+m 2 :=
  add_pos (add_pos hm.1 hm.2.1) hm.2.2

def scale (pr : Bool) (m : V) (b : ℝ) :=
  if pr then R0 b*((m 0+m 1+m 2)/(m 0+m 1+m 2+R0 b)) else R0 b

private lemma scale_pos (hm : Donors m) (hb : 0 < b) (pr : Bool) : 0 < scale pr m b := by
  have a := (R0_pos_lt_self _ hb).1
  have c := denom hm
  unfold scale
  split <;> positivity

theorem reduction (hm : Donors m) (hb : 0 < b) (pr : Bool) (F : V) (r δ μ : ℝ) :
    speed q pr m F r δ μ b = scale pr m b *
      (costForce r δ b - offset pr m F + μ*effective q pr m b) := by
  cases pr
  · change R0 b * (costForce r δ b + μ*scores q b 3) =
      R0 b * (costForce r δ b - 0 + μ*(scores q b 3-0))
    ring
  · have a := (R0_pos_lt_self _ hb).1
    have c := denom hm
    have d := add_pos c a
    change project (mobility m b) (forces q r δ μ F b) 3 =
      R0 b*((m 0+m 1+m 2)/(m 0+m 1+m 2+R0 b)) *
        (costForce r δ b-donorMean m F+μ*(scores q b 3-donorMean m (scores q b)))
    rw [project,mean,Fin.sum_univ_four,Fin.sum_univ_four]
    simp [mobility,forces,donorMean,Matrix.cons_val_two,Matrix.cons_val_three]
    field_simp
    ring


private lemma score_order (h : Small q b) (i : Fin 4) (hi : i ≠ 3) :
    0 ≤ scores q b i ∧ scores q b i < scores q b 3 := by
  let z := eigen q b
  obtain ⟨a,c,_⟩ := root_spec q h
  obtain ⟨x,y,_⟩ := offsets q (z := z) c a
  have d := norm_pos q z
  constructor
  · rw [edge_scores]; exact sq_nonneg _
  · fin_cases i
    · change (left q z-right q z)^2/normSq q z < (4+excess q z)^2/normSq q z
      rw [div_lt_div_iff_of_pos_right d,excess]; nlinarith
    · change left q z^2/normSq q z < (4+excess q z)^2/normSq q z
      rw [div_lt_div_iff_of_pos_right d,excess]; nlinarith
    · change right q z^2/normSq q z < (4+excess q z)^2/normSq q z
      rw [div_lt_div_iff_of_pos_right d,excess]; nlinarith
    · exact (hi rfl).elim

theorem bandwidth (h : Small q b) (hm : Donors m) (pr : Bool) :
    0 < effective q pr m b ∧ effective q pr m b ≤ scores q b 3 ∧ scores q b 3 < 4/3 := by
  have a := score_order q h 0 (by decide)
  have c := score_order q h 1 (by decide)
  have d := score_order q h 2 (by decide)
  have s := bridge_strict q h
  cases pr
  · exact ⟨by simpa [effective,offset] using s.1,by simp [effective,offset],s.2⟩
  · have e : 0 ≤ donorMean m (scores q b) :=
      div_nonneg (add_nonneg (add_nonneg (mul_nonneg hm.1.le a.1)
        (mul_nonneg hm.2.1.le c.1)) (mul_nonneg hm.2.2.le d.1)) (denom hm).le
    refine ⟨sub_pos.mpr ?_,sub_le_self _ e,s.2⟩
    change donorMean m (scores q b) < scores q b 3
    rw [donorMean,div_lt_iff₀ (denom hm)]
    linarith only [mul_lt_mul_of_pos_left a.2 hm.1,mul_lt_mul_of_pos_left c.2 hm.2.1,
      mul_lt_mul_of_pos_left d.2 hm.2.2]

def boundary (pr : Bool) (m F : V) (r δ b : ℝ) :=
  (offset pr m F - costForce r δ b)/effective q pr m b

private lemma scale_neg {x y : ℝ} (hx : 0 < x) : x*y < 0 ↔ y < 0 := by
  calc
    _ ↔ x*y < x*0 := by rw [mul_zero]
    _ ↔ _ := mul_lt_mul_iff_right₀ hx

theorem exact_test (h : Small q b) (hm : Donors m) (pr : Bool) (F : V) (r δ μ : ℝ) :
    (0 < speed q pr m F r δ μ b ↔ boundary q pr m F r δ b < μ) ∧
    (speed q pr m F r δ μ b < 0 ↔ μ < boundary q pr m F r δ b) := by
  have t := (bandwidth q h hm pr).1
  rw [reduction q hm h.1, mul_pos_iff_of_pos_left (scale_pos hm h.1 pr),
    scale_neg (scale_pos hm h.1 pr),boundary,div_lt_iff₀ t,lt_div_iff₀ t]
  constructor <;> constructor <;> intro e <;> linarith

theorem effective_limit (m : V) (pr : Bool) :
    Tendsto (effective q pr m) (𝓝[>] 0) (𝓝 (4/3)) := by
  obtain ⟨a,c,d,e⟩ := limits q
  cases pr
  · simpa [show effective q false m = (fun b => scores q b 3) by funext b; simp [effective,offset]] using e
  · have k := (((a.const_mul (m 0)).add (c.const_mul (m 1))).add
        (d.const_mul (m 2))).div_const (m 0+m 1+m 2)
    simpa using! e.sub k

theorem boundary_limit (m : V) (hr : 0 < r) (pr : Bool) (F : V) (δ : ℝ) :
    Tendsto (boundary q pr m F r δ) (𝓝[>] 0) (𝓝 (critical r δ (offset pr m F))) := by
  have k := (tendsto_const_nhds (x := offset pr m F)).sub
    ((tendsto_const_nhds (x := cos δ)).sub (cost_limit hr))
  have u := k.div (effective_limit q m pr) (by norm_num)
  rw [show critical r δ (offset pr m F) = (offset pr m F-(cos δ-4/r))/(4/3)
    by unfold critical; ring]
  exact u

/-- Both strict sides, including an unsettled core. Projection sees the
residual donor mean. The direct law never sees it. -/
theorem transition (hm : Donors m) (hr : 0 < r) (pr : Bool) (F : V) (δ μ : ℝ) :
    (μ < critical r δ (offset pr m F) → ∃ B > (0:ℝ), ∀ b ∈ Ioc (0:ℝ) B,
      speed q pr m F r δ μ b < 0) ∧
    (critical r δ (offset pr m F) < μ → ∃ B > (0:ℝ), ∀ b ∈ Ioc (0:ℝ) B,
      0 < speed q pr m F r δ μ b) := by
  have k := boundary_limit q m hr pr F δ
  constructor
  · intro below
    have e : ∀ᶠ b in 𝓝[>] (0:ℝ), speed q pr m F r δ μ b < 0 := by
      filter_upwards [nearby q,k.eventually_const_lt below] with b h x
      exact (exact_test q h hm pr F r δ μ).2.mpr x
    obtain ⟨B,hB,u⟩ := mem_nhdsGT_iff_exists_Ioc_subset.mp e
    exact ⟨B,hB,fun _ hb => u hb⟩
  · intro above
    have e : ∀ᶠ b in 𝓝[>] (0:ℝ), 0 < speed q pr m F r δ μ b := by
      filter_upwards [nearby q,k.eventually_lt_const above] with b h x
      exact (exact_test q h hm pr F r δ μ).1.mpr x
    obtain ⟨B,hB,u⟩ := mem_nhdsGT_iff_exists_Ioc_subset.mp e
    exact ⟨B,hB,fun _ hb => u hb⟩


/-- At a nonnegative critical price equality still means strict decay
at every positive bridge in the sector. Both finite corrections hurt. -/
theorem equality_decays (h : Small q b) (hm : Donors m) (hr : 0 < r)
    (pr : Bool) (F : V) (δ μ : ℝ) (nonneg : 0 ≤ μ)
    (low : μ ≤ critical r δ (offset pr m F)) :
    speed q pr m F r δ μ b < 0 := by
  obtain ⟨_,a,c⟩ := bandwidth q h hm pr
  rw [reduction q hm h.1,scale_neg (scale_pos hm h.1 pr)]
  unfold critical at low
  unfold costForce
  linarith only [cost_strict hr h.1,low,mul_le_mul_of_nonneg_left (a.trans c.le) nonneg]

theorem settled (hm : Donors m) (F : V) (zero : donorMean m F = 0)
    (pr : Bool) {μ : ℝ} (nonneg : 0 ≤ μ) :
    (μ ≤ 9/8 → ∀ b, Small q b → speed q pr m F 8 π μ b < 0) ∧
    (9/8 < μ → ∃ B > (0:ℝ), ∀ b ∈ Ioc (0:ℝ) B, 0 < speed q pr m F 8 π μ b) := by
  have e : critical 8 π (offset pr m F) = 9/8 := by
    simpa [offset,zero] using benchmark
  constructor
  · intro l b h
    exact equality_decays q h hm (by norm_num) pr F π μ nonneg (l.trans e.ge)
  · exact fun a => (transition q hm (by norm_num : (0:ℝ) < 8) pr F π μ).2 (e.trans_lt a)

/-! ## The donor correction is smaller than the first bridge correction -/

private lemma score_small (h : Small q b) (i : Fin 4) (hi : i ≠ 3) :
    scores q b i ≤ (4/3-scores q b 3)*excess q (eigen q b) := by
  let z := eigen q b
  obtain ⟨a,c,_⟩ := root_spec q h
  obtain ⟨x,y,t⟩ := offsets q (z := z) c a
  have d := norm_pos q z
  have k : scores q b i ≤ excess q z ^ 2 / normSq q z := by
    fin_cases i
    · change (left q z-right q z)^2 / normSq q z ≤ _
      rw [div_le_div_iff_of_pos_right d,excess]; nlinarith
    · change left q z^2 / normSq q z ≤ _
      rw [div_le_div_iff_of_pos_right d,excess]; nlinarith
    · change right q z^2 / normSq q z ≤ _
      rw [div_le_div_iff_of_pos_right d,excess]; nlinarith
    · exact (hi rfl).elim
  have u : excess q z / normSq q z ≤ 4/3-scores q b 3 := by
    rw [bridge_deficit]
    change _ ≤ loss q z
    unfold loss
    field_simp
    nlinarith [sq_nonneg (left q z),sq_nonneg (right q z)]
  exact k.trans (by rw [sq,mul_div_right_comm]; exact mul_le_mul_of_nonneg_right u t.le)

theorem donor_order (i : Fin 4) (hi : i ≠ 3) :
    Tendsto (fun b => scores q b i/b) (𝓝[>] 0) (𝓝 0) := by
  have t : Tendsto (fun b => excess q (eigen q b)) (𝓝[>] 0) (𝓝 0) := by
    have e := (regular q).2.2.1.tendsto.comp (vanish q)
    simpa [excess,left,right] using! e
  have lim := (first_order q).mul t
  rw [mul_zero] at lim
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds lim ?_ ?_
  · filter_upwards [nearby q] with b h
    exact div_nonneg (score_order q h i hi).1 h.1.le
  · filter_upwards [nearby q] with b h
    rw [div_mul_eq_mul_div]
    exact div_le_div_of_nonneg_right (score_small q h i hi) h.1.le

theorem effective_correction (pr : Bool) (m : V) :
    Tendsto (fun b => (4/3-effective q pr m b)/b) (𝓝[>] 0) (𝓝 (penalty q)) := by
  cases pr
  · simpa [effective,offset] using first_order q
  · have a := (donor_order q 0 (by decide)).const_mul (m 0)
    have c := (donor_order q 1 (by decide)).const_mul (m 1)
    have d := (donor_order q 2 (by decide)).const_mul (m 2)
    have l := (first_order q).add (((a.add c).add d).div_const (m 0+m 1+m 2))
    simp only [mul_zero,add_zero,zero_div] at l
    refine l.congr' (Eventually.of_forall fun b => ?_)
    change _ = (4/3-(scores q b 3 - donorMean m (scores q b)))/b
    unfold donorMean
    ring

/-- Compare arbitrary fixed donor mobilities at equal residual force.
Different residuals would already shift the leading threshold. -/
theorem finite_price (hne : q.u ≠ q.v) (hm : Donors m) (n : V)
    (pr : Bool) (F H : V) (matched : offset pr m F = offset pr n H)
    (hr : 0 < r) (δ : ℝ) (costly : 0 ≤ critical r δ (offset pr m F)) :
    ∀ᶠ b in 𝓝[>] (0:ℝ), boundary (even q) pr n H r δ b < boundary q pr m F r δ b := by
  filter_upwards [(effective_correction (even q) pr n).eventually_lt
    (effective_correction q pr m) (asymmetry q hne),nearby q] with b e h
  have a : effective q pr m b < effective (even q) pr n b := by
    linarith only [(div_lt_div_iff_of_pos_right h.1).mp e]
  rw [boundary,boundary,← matched]
  apply div_lt_div_of_pos_left _ (bandwidth q h hm pr).1 a
  unfold critical at costly
  unfold costForce
  linarith [cost_strict hr h.1]


/-! ## Physical specialization. Aligned core and arbitrary pendant phase.
Unit mobility prefactor, unregularized. Only the three donor entries
of the input vectors are read. -/

def coreMob : V := ![R0 q.a,R0 q.u,R0 q.v,0]
def coreForce (r : ℝ) : V := ![costForce r 0 q.a,costForce r 0 q.u,costForce r 0 q.v,0]
def residual (r : ℝ) := donorMean (coreMob q) (coreForce q r)
def bulk (r δ b : ℝ) : V :=
  ![Spine.clr 1 r⁻¹ 0 q.a,Spine.clr 1 r⁻¹ 0 q.u,Spine.clr 1 r⁻¹ 0 q.v,Spine.clr 1 r⁻¹ δ b]

def live (pr : Bool) (r δ μ b : ℝ) : V :=
  let M := mobility (coreMob q) b
  let G := forces q r δ μ (coreForce q r) b
  fun i => bulk q r δ b i + M i * (μ*scores q b i - if pr then mean M G else 0)

private lemma donors : Donors (coreMob q) :=
  ⟨(R0_pos_lt_self _ q.ha).1,(R0_pos_lt_self _ q.hu).1,(R0_pos_lt_self _ q.hv).1⟩

private lemma raw_clr (hr : 0 < r) {k : ℝ} (hk : 0 < k) (δ : ℝ) :
    Spine.clr 1 r⁻¹ δ k = R0 k * costForce r δ k := by
  have d := (R0_pos_lt_self _ hk).1
  unfold Spine.clr costForce clrCostSlope
  field_simp

theorem live_law (hr : 0 < r) (hb : 0 < b) (pr : Bool) (δ μ : ℝ) :
    live q pr r δ μ b =
      law pr (mobility (coreMob q) b) (forces q r δ μ (coreForce q r) b) := by
  let M := mobility (coreMob q) b
  let G := forces q r δ μ (coreForce q r) b
  have a (i : Fin 4) : bulk q r δ b i = M i*(G i-μ*scores q b i) := by
    unfold G forces
    rw [add_sub_cancel_right]
    fin_cases i
    · exact raw_clr hr q.ha 0
    · exact raw_clr hr q.hu 0
    · exact raw_clr hr q.hv 0
    · exact raw_clr hr hb δ
  funext i
  change bulk q r δ b i + M i*(μ*scores q b i - if pr then mean M G else 0) = law pr M G i
  rw [a]
  cases pr
  · change _ + _ * (_ - (0:ℝ)) = M i*G i
    ring
  · change _ + _ * (_ - mean M G) = M i*(G i-mean M G)
    ring

theorem live_threshold (hr : 0 < r) (pr : Bool) (δ μ : ℝ) :
    let c := critical r δ (if pr then residual q r else 0)
    (μ < c → ∀ᶠ b in 𝓝[>] (0:ℝ), live q pr r δ μ b 3 < 0) ∧
    (c < μ → ∀ᶠ b in 𝓝[>] (0:ℝ), 0 < live q pr r δ μ b 3) := by
  intro c
  have a := transition q (donors q) hr pr (coreForce q r) δ μ
  constructor
  · intro l
    obtain ⟨B,u,k⟩ := a.1 l
    filter_upwards [Ioc_mem_nhdsGT u] with b h
    rw [live_law q hr h.1]
    exact k b h
  · intro l
    obtain ⟨B,u,k⟩ := a.2 l
    filter_upwards [Ioc_mem_nhdsGT u] with b h
    rw [live_law q hr h.1]
    exact k b h

theorem live_benchmark (zero : residual q 8 = 0) (pr : Bool) {μ : ℝ} (nonneg : 0 ≤ μ) :
    (μ ≤ 9/8 → ∀ b, Small q b → live q pr 8 π μ b 3 < 0) ∧
    (9/8 < μ → ∀ᶠ b in 𝓝[>] (0:ℝ), 0 < live q pr 8 π μ b 3) := by
  constructor
  · intro low b h
    rw [live_law q (by norm_num) h.1]
    exact (settled q (donors q) (coreForce q 8) zero pr nonneg).1 low b h
  · have e : critical 8 π (if pr then residual q 8 else 0) = 9/8 := by
      rw [zero,ite_self,benchmark]
    exact fun high => (live_threshold q (by norm_num : (0:ℝ) < 8) pr π μ).2 (e.trans_lt high)

theorem residual_formula (hr : 0 < r) :
    residual q r = (Spine.clr 1 r⁻¹ 0 q.a + Spine.clr 1 r⁻¹ 0 q.u +
      Spine.clr 1 r⁻¹ 0 q.v)/(R0 q.a+R0 q.u+R0 q.v) := by
  rw [raw_clr hr q.ha,raw_clr hr q.hu,raw_clr hr q.hv]
  rfl


/-- For a common cost and aligned core, individual CLR rest actually
forces equal strengths. Mean rest is a strictly weaker condition. -/
theorem individual_rest (r : ℝ)
    (u : Spine.clr 1 r⁻¹ 0 q.u = 0) (v : Spine.clr 1 r⁻¹ 0 q.v = 0) : q.u = q.v := by
  have eq {k : ℝ} (hk : 0 < k) (h : Spine.clr 1 r⁻¹ 0 k = 0) : R0 k/k = 2/r := by
    simp [Spine.clr] at h
    rw [div_eq_iff hk.ne']
    rw [div_eq_mul_inv]
    linarith
  have a := eq q.hu u
  have b := eq q.hv v
  rcases lt_trichotomy q.u q.v with l|l|l
  · have e : R0 q.v/q.v < R0 q.u/q.u := gS1_strictAnti q.hu q.hv l
    linarith
  · exact l
  · have e : R0 q.u/q.u < R0 q.v/q.v := gS1_strictAnti q.hv q.hu l
    linarith

/-- An actual uneven positive core at zero residual, with one hub
growing and the other shrinking under native CLR. -/
theorem uneven_witness :
    ∃ q : Core, q.u = 3 ∧ q.v = 4 ∧ residual q 8 = 0 ∧
      0 < Spine.clr 1 (8:ℝ)⁻¹ 0 q.u ∧ Spine.clr 1 (8:ℝ)⁻¹ 0 q.v < 0 := by
  let f := fun k => R0 k-k/4
  have a := DirectionalCapture.ratio_barrier (k := 2) (by norm_num)
  norm_num [DirectionalCapture.num,DirectionalCapture.den] at a
  have c := (DirectionalCapture.strong_bounds (k := 3)
    (by norm_num [DirectionalCapture.Str])).1
  have d := (DirectionalCapture.strong_bounds (k := 4)
    (by norm_num [DirectionalCapture.Str])).1
  have u : R0 3 ≤ 9/10 := by nlinarith [R0_deriv_pos 3 (by norm_num)]
  have v : R0 4 ≤ 9/10 := by nlinarith [R0_deriv_pos 4 (by norm_num)]
  have lo : 0 ≤ f 2+f 3+f 4 := by unfold f; linarith
  have hi : f 4+f 3+f 4 ≤ 0 := by unfold f; linarith
  have ct : Continuous f := continuous_R0.sub (continuous_id.div_const 4)
  have g : Continuous (fun k => f k+f 3+f 4) := (ct.add continuous_const).add continuous_const
  obtain ⟨k,hk,e⟩ := intermediate_value_Icc' (by norm_num : (2:ℝ) ≤ 4) g.continuousOn ⟨hi,lo⟩
  let q : Core := ⟨k,3,4,by linarith [hk.1],by norm_num,by norm_num⟩
  have rule (x : ℝ) : Spine.clr 1 (8:ℝ)⁻¹ 0 x = f x := by simp [Spine.clr,f]; ring
  refine ⟨q,rfl,rfl,?_,?_,?_⟩
  · rw [residual_formula q (by norm_num),rule,rule,rule]
    change (f k+f 3+f 4)/_ = 0
    change f k+f 3+f 4 = 0 at e
    rw [e,zero_div]
  · rw [rule]; change 0 < R0 3-3/4; linarith
  · rw [rule]; change R0 4-4/4 < 0; linarith

/-- At equal residuals, for each sufficiently small positive b there
is a common spectral price with opposite native CLR bridge motions.
The price can depend on b. For direct ascent matching is automatic. -/
theorem separating_price (hne : q.u ≠ q.v) (pr : Bool)
    (eq : (if pr then residual q 8 else 0) = (if pr then residual (even q) 8 else 0))
    (nonneg : 0 ≤ critical 8 π (if pr then residual q 8 else 0)) :
    ∀ᶠ b in 𝓝[>] (0:ℝ), ∃ μ > (0:ℝ),
      live q pr 8 π μ b 3 < 0 ∧ 0 < live (even q) pr 8 π μ b 3 := by
  let H := coreForce (even q) 8
  let F := coreForce q 8
  let m := coreMob q
  let n := coreMob (even q)
  have price := finite_price q hne (donors q) n pr F H eq (by norm_num : (0:ℝ) < 8) π nonneg
  filter_upwards [nearby q,nearby (even q),price] with b h k p
  obtain ⟨μ,a,c⟩ := exists_between p
  have o : 0 < boundary (even q) pr n H 8 π b := by
    apply div_pos _ (bandwidth (even q) k (donors (even q)) pr).1
    have x : 0 ≤ critical 8 π (offset pr n H) := by
      rw [eq] at nonneg
      exact nonneg
    unfold critical at x
    unfold costForce
    linarith [cost_strict (by norm_num : (0:ℝ) < 8) h.1]
  refine ⟨μ,o.trans a,?_,?_⟩
  · rw [live_law q (by norm_num) h.1]
    exact (exact_test q h (donors q) pr F 8 π μ).2.mpr c
  · rw [live_law (even q) (by norm_num) h.1]
    exact (exact_test (even q) k (donors (even q)) pr H 8 π μ).1.mpr a

/-- Exact antipodal data have no spontaneous phase torque, even
when the bridge survives. Alignment would change the local threshold. -/
theorem antipodal (b : ℝ) :
    (∀ i, phaseGrad graph PawFiedlerRedistribution.loadPhase ![q.a,q.u,q.v,b] i = 0) ∧
    critical 8 0 0 = -3/8 := by
  have z (e) : sin (bondDiff graph PawFiedlerRedistribution.loadPhase e) = 0 := by
    fin_cases e <;> simp [bondDiff,graph,PawFiedlerRedistribution.loadPhase,
      Matrix.cons_val_two,Matrix.cons_val_three]
  exact ⟨fun _ => by simp [phaseGrad,z],by norm_num [critical]⟩


private lemma mean_limit (hm : Donors m) (F : V) (hr : 0 < r) (δ μ : ℝ) :
    Tendsto (fun b => mean (mobility m b) (forces q r δ μ F b))
      (𝓝[>] 0) (𝓝 (donorMean m F)) := by
  obtain ⟨a,c,d,e⟩ := limits q
  have k : Tendsto R0 (𝓝[>] 0) (𝓝 0) := by
    simpa only [R0_zero] using (continuous_R0.tendsto 0).mono_left
      (show 𝓝[>] (0:ℝ) ≤ 𝓝 0 from nhdsWithin_le_nhds)
  have x := (tendsto_const_nhds (x := F 0) |>.add (a.const_mul μ)).const_mul (m 0)
  have y := (tendsto_const_nhds (x := F 1) |>.add (c.const_mul μ)).const_mul (m 1)
  have z := (tendsto_const_nhds (x := F 2) |>.add (d.const_mul μ)).const_mul (m 2)
  have t := k.mul (((tendsto_const_nhds (x := cos δ)).sub (cost_limit hr)).add (e.const_mul μ))
  have den := (tendsto_const_nhds (x := m 0+m 1+m 2)).add k
  have u := (((x.add y).add z).add t).div den (by simpa only [add_zero] using (denom hm).ne')
  simp only [mul_zero,zero_mul,add_zero] at u
  simp only [mean,Fin.sum_univ_four]
  exact u

/-- In the uneven witness the heavier hub alone pays. This compares
actual projected velocities, which also depend on the native CLR flow. -/
theorem sole_donor :
    ∃ q : Core, q.u = 3 ∧ q.v = 4 ∧ residual q 8 = 0 ∧
      ∀ᶠ b in 𝓝[>] (0:ℝ),
        let v := live q true 8 π (6/5) b
        0 < v 0 ∧ 0 < v 1 ∧ v 2 < 0 ∧ 0 < v 3 := by
  obtain ⟨p,i,j,e,u,v⟩ := uneven_witness
  have hr : (0:ℝ) < 8 := by norm_num
  have x : 0 < Spine.clr 1 (8:ℝ)⁻¹ 0 p.a := by
    have a : R0 3 < 17/20 := by nlinarith [R0_deriv_pos 3 (by norm_num)]
    have c : R0 4 < 9/10 := by nlinarith [R0_deriv_pos 4 (by norm_num)]
    have m : 0 < R0 p.a+R0 p.u+R0 p.v := denom (donors p)
    have s := e
    rw [residual_formula p hr,div_eq_zero_iff] at s
    have z := s.resolve_right m.ne'
    rw [i,j] at z
    simp only [Spine.clr,cos_zero] at z ⊢
    linarith
  have t := mean_limit p (donors p) (coreForce p 8) hr π (6/5)
  change Tendsto _ _ (𝓝 (residual p 8)) at t
  rw [e] at t
  have vel (k : Fin 4) (hk : k ≠ 3) :
      Tendsto (fun b => live p true 8 π (6/5) b k) (𝓝[>] 0) (𝓝 (bulk p 8 π 0 k)) := by
    have y : Tendsto (fun b => scores p b k) (𝓝[>] 0) (𝓝 0) := by
      obtain ⟨g,h,l,_⟩ := limits p
      fin_cases k
      · exact g
      · exact h
      · exact l
      · exact (hk rfl).elim
    have a := (tendsto_const_nhds (x := bulk p 8 π 0 k)).add
      (((y.const_mul (6/5)).sub t).const_mul (coreMob p k))
    simp only [mul_zero,sub_zero,add_zero] at a
    refine a.congr' (Eventually.of_forall fun b => ?_)
    fin_cases k
    · rfl
    · rfl
    · rfl
    · exact (hk rfl).elim
  refine ⟨p,i,j,e,?_⟩
  filter_upwards [(vel 0 (by decide)).eventually_const_lt x,
    (vel 1 (by decide)).eventually_const_lt u,(vel 2 (by decide)).eventually_lt_const v,
    (live_benchmark p e true (μ := 6/5) (by norm_num)).2 (by norm_num)] with b A B C D
  exact ⟨A,B,C,D⟩

end

def node_root_spec : NodeMeta :=
  { decl := ``root_spec, rung := 0, kind := .proven, root := .mathematics,
    title := "The unequal paw has a positive secular root below both hub strengths for small bridges",
    paper := "PawConnectivityThreshold.lean" }

def node_simple : NodeMeta :=
  { decl := ``simple, rung := 0, kind := .proven, root := .mathematics,
    title := "The constructed mode is simple and least positive for every positive core in the weak bridge sector",
    paper := "PawConnectivityThreshold.lean" }

def node_edge_scores : NodeMeta :=
  { decl := ``edge_scores, rung := 0, kind := .proven, root := .mathematics,
    title := "Normalized endpoint differences give the four unequal paw scores",
    paper := "PawConnectivityThreshold.lean" }

def node_derivative : NodeMeta :=
  { decl := ``derivative, rung := 0, kind := .proven, root := .mathematics,
    title := "Differentiable normalized edge branches have the stated sensitivities",
    paper := "PawConnectivityThreshold.lean" }

def node_back_exact : NodeMeta :=
  { decl := ``back_exact, rung := 0, kind := .proven, root := .mathematics,
    title := "The back edge sensitivity factors through the squared hub difference",
    paper := "PawConnectivityThreshold.lean" }

def node_back_active : NodeMeta :=
  { decl := ``back_active, rung := 0, kind := .proven, root := .mathematics,
    title := "The back edge is active exactly for unequal hubs",
    paper := "PawConnectivityThreshold.lean" }

def node_hub_order : NodeMeta :=
  { decl := ``hub_order, rung := 0, kind := .proven, root := .mathematics,
    title := "The weaker hub has the greater spectral sensitivity",
    paper := "PawConnectivityThreshold.lean" }

def node_donor_switch : NodeMeta :=
  { decl := ``donor_switch, rung := 0, kind := .proven, root := .mathematics,
    title := "The stronger hub overtakes the back edge as flat donor at an exact inequality",
    paper := "PawConnectivityThreshold.lean" }

def node_bridge_deficit : NodeMeta :=
  { decl := ``bridge_deficit, rung := 0, kind := .proven, root := .mathematics,
    title := "Bridge sensitivity falls below its limit by an explicit normalized correction",
    paper := "PawConnectivityThreshold.lean" }

def node_bridge_strict : NodeMeta :=
  { decl := ``bridge_strict, rung := 0, kind := .proven, root := .mathematics,
    title := "The weak bridge sensitivity is strictly between zero and four thirds",
    paper := "PawConnectivityThreshold.lean" }

def node_limits : NodeMeta :=
  { decl := ``limits, rung := 0, kind := .proven, root := .mathematics,
    title := "All three core sensitivities vanish and the bridge score tends to four thirds",
    paper := "PawConnectivityThreshold.lean" }

def node_first_order : NodeMeta :=
  { decl := ``first_order, rung := 0, kind := .proven, root := .mathematics,
    title := "The linear bridge sensitivity loss depends explicitly on the core weights",
    paper := "PawConnectivityThreshold.lean" }

def node_asymmetry : NodeMeta :=
  { decl := ``asymmetry, rung := 0, kind := .proven, root := .mathematics,
    title := "At fixed back weight and hub sum imbalance increases the first correction",
    paper := "PawConnectivityThreshold.lean" }

def node_finite_asymmetry : NodeMeta :=
  { decl := ``finite_asymmetry, rung := 0, kind := .proven, root := .mathematics,
    title := "For sufficiently weak positive bridges unequal hubs reduce bridge sensitivity",
    paper := "PawConnectivityThreshold.lean" }

def node_cost_limit : NodeMeta :=
  { decl := ``cost_limit, rung := 0, kind := .proven, root := .mathematics,
    title := "The right limit of the CLR cost slope is four over coordination",
    paper := "PawConnectivityThreshold.lean" }

def node_cost_strict : NodeMeta :=
  { decl := ``cost_strict, rung := 0, kind := .proven, root := .mathematics,
    title := "The cost slope strictly exceeds its endpoint limit at every positive strength",
    paper := "PawConnectivityThreshold.lean" }

def node_benchmark : NodeMeta :=
  { decl := ``benchmark, rung := 0, kind := .proven, root := .mathematics,
    title := "Antipodal opposition at coordination eight gives a zero-residual threshold of nine eighths",
    paper := "PawConnectivityThreshold.lean" }

def node_reduction : NodeMeta :=
  { decl := ``reduction, rung := 0, kind := .proven, root := .mathematics,
    title := "The projected sign compares the bridge against the donor mean alone",
    paper := "PawConnectivityThreshold.lean" }

def node_bandwidth : NodeMeta :=
  { decl := ``bandwidth, rung := 0, kind := .proven, root := .mathematics,
    title := "Effective connectivity sensitivity is positive and at most the bridge score",
    paper := "PawConnectivityThreshold.lean" }

def node_exact_test : NodeMeta :=
  { decl := ``exact_test, rung := 0, kind := .proven, root := .mathematics,
    title := "Both metric laws have an exact state-dependent bridge growth and decay test",
    paper := "PawConnectivityThreshold.lean" }

def node_effective_limit : NodeMeta :=
  { decl := ``effective_limit, rung := 0, kind := .proven, root := .mathematics,
    title := "Direct and projected effective scores share the same four-thirds limit",
    paper := "PawConnectivityThreshold.lean" }

def node_boundary_limit : NodeMeta :=
  { decl := ``boundary_limit, rung := 0, kind := .proven, root := .mathematics,
    title := "The limiting price includes the projected donor residual",
    paper := "PawConnectivityThreshold.lean" }

def node_transition : NodeMeta :=
  { decl := ``transition, rung := 0, kind := .proven, root := .mathematics,
    title := "Both strict sides of the critical price hold on positive bridge neighborhoods",
    paper := "PawConnectivityThreshold.lean" }

def node_equality_decays : NodeMeta :=
  { decl := ``equality_decays, rung := 0, kind := .proven, root := .mathematics,
    title := "At a nonnegative critical price every positive weak bridge still decays",
    paper := "PawConnectivityThreshold.lean" }

def node_settled : NodeMeta :=
  { decl := ``settled, rung := 0, kind := .proven, root := .mathematics,
    title := "Zero mean donor force gives a sharp nine-eighths sign transition for both laws",
    paper := "PawConnectivityThreshold.lean" }

def node_donor_order : NodeMeta :=
  { decl := ``donor_order, rung := 0, kind := .proven, root := .mathematics,
    title := "All donor scores vanish faster than bridge strength",
    paper := "PawConnectivityThreshold.lean" }

def node_effective_correction : NodeMeta :=
  { decl := ``effective_correction, rung := 0, kind := .proven, root := .mathematics,
    title := "Full projection preserves the leading bridge sensitivity correction",
    paper := "PawConnectivityThreshold.lean" }

def node_finite_price : NodeMeta :=
  { decl := ``finite_price, rung := 0, kind := .proven, root := .mathematics,
    title := "Unequal hubs raise the finite bridge price at equal residual for sufficiently small bridges",
    paper := "PawConnectivityThreshold.lean" }

def node_live_law : NodeMeta :=
  { decl := ``live_law, rung := 0, kind := .proven, root := .spine,
    title := "The live native CLR velocity coincides with the chosen metric law",
    paper := "PawConnectivityThreshold.lean" }

def node_live_threshold : NodeMeta :=
  { decl := ``live_threshold, rung := 0, kind := .proven, root := .spine,
    title := "The native CLR threshold shifts with donor residual only under projection",
    paper := "PawConnectivityThreshold.lean" }

def node_live_benchmark : NodeMeta :=
  { decl := ``live_benchmark, rung := 0, kind := .proven, root := .spine,
    title := "Native direct and projected CLR have the sharp nine-eighths threshold at mean rest",
    paper := "PawConnectivityThreshold.lean" }

def node_residual_formula : NodeMeta :=
  { decl := ``residual_formula, rung := 0, kind := .proven, root := .spine,
    title := "The residual is total donor CLR drift divided by total donor mobility",
    paper := "PawConnectivityThreshold.lean" }

def node_individual_rest : NodeMeta :=
  { decl := ``individual_rest, rung := 0, kind := .proven, root := .spine,
    title := "Individual aligned CLR rest at common cost forces equal hub strengths",
    paper := "PawConnectivityThreshold.lean" }

def node_uneven_witness : NodeMeta :=
  { decl := ``uneven_witness, rung := 0, kind := .proven, root := .spine,
    title := "Unequal hubs can have zero aggregate CLR drift while moving in opposite directions",
    paper := "PawConnectivityThreshold.lean" }

def node_separating_price : NodeMeta :=
  { decl := ``separating_price, rung := 0, kind := .proven, root := .spine,
    title := "A finite spectral price separates balanced and uneven bridge motion at matched residual",
    paper := "PawConnectivityThreshold.lean" }

def node_antipodal : NodeMeta :=
  { decl := ``antipodal, rung := 0, kind := .proven, root := .spine,
    title := "Antipodal phases have zero torque even on the unequal paw and alignment lowers the threshold",
    paper := "PawConnectivityThreshold.lean" }

def node_sole_donor : NodeMeta :=
  { decl := ``sole_donor, rung := 0, kind := .proven, root := .spine,
    title := "An unequal zero-residual core can supply projected bridge growth from the heavier hub alone",
    paper := "PawConnectivityThreshold.lean" }

end Foundation.Rung0.PawConnectivityThreshold
