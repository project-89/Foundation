import Foundation.Rung0_Substrate.FiedlerEdgeIntegrity
import Foundation.Rung0_Substrate.UniversalCoherenceProduction
import Foundation.Rung0_Substrate.DirectionalCapture

/-!
# Fiedler redistribution on a paw

The edge order is 12,13,23,34. The two hub edges have equal weights
but are counted separately in every budget and derivative. On the
weak-bridge sector the symmetric eigenvalue is simple. The continuous
law accounts for the mixed terms of bulk CLR and centered transfer.
The discrete comparison uses a stationary phase configuration of the
oscillators, with antipodal opposition on the pendant edge.
-/

namespace Foundation.Rung0.PawFiedlerRedistribution

open Foundation.Meta Foundation.Bessel JointCoherenceAscent DirectionalCapture
open Real Filter Set Topology

noncomputable section

abbrev V := Fin 4 → ℝ
def graph : BondGraph 4 4 := ⟨![0,0,1,2],![1,2,2,3]⟩

structure Paw where
  a : ℝ
  c : ℝ
  b : ℝ

def edges (p : Paw) : V := ![p.a,p.c,p.c,p.b]
def adj (p : Paw) : Fin 4 → V :=
  ![![0,p.a,p.c,0],![p.a,0,p.c,0],![p.c,p.c,0,p.b],![0,0,p.b,0]]

structure Weak (p : Paw) : Prop where
  back : 0 < p.a
  bridge : 0 < p.b
  weak : p.b < p.c

variable {p : Paw}

private lemma Weak.hub (h : Weak p) : 0 < p.c := h.bridge.trans h.weak

def disc (p : Paw) := (3*p.c-2*p.b)^2 + 8*p.b*p.c
def gap (p : Paw) := (3*p.c+2*p.b-√(disc p))/2
def tilt (p : Paw) := gap p / p.c
def raw (t : ℝ) : V := ![1,1,1-t,t-3]
def mass (t : ℝ) := 12-8*t+2*t^2
def mode (p : Paw) : V := fun i => raw (tilt p) i / √(mass (tilt p))

private lemma mpos (t : ℝ) : 0 < mass t := by unfold mass; nlinarith [sq_nonneg (t-2)]
private lemma dpos (h : Weak p) : 0 < disc p := by
  have := h.hub
  have := h.bridge
  unfold disc
  positivity

theorem characteristic (h : Weak p) :
    gap p * (3*p.c+2*p.b-gap p) = 4*p.b*p.c := by
  have e := sq_sqrt (dpos h).le
  unfold gap
  unfold disc at *
  linear_combination -e/4

/-- The symmetric lower root is separated from the back-edge mode. -/
theorem spectral_bounds (h : Weak p) :
    0 < gap p ∧ gap p < p.c ∧ p.b ≤ gap p ∧ gap p ≤ 2*p.b := by
  have r := sq_sqrt (dpos h).le
  have s := sqrt_pos.mpr (dpos h)
  have z := h.bridge
  have u := h.weak
  have v := h.hub
  have a : 0 < gap p := by
    unfold gap
    unfold disc at *
    nlinarith
  have b : gap p < p.c := by
    unfold gap
    unfold disc at *
    nlinarith
  have eq := characteristic h
  refine ⟨a,b,?_,?_⟩
  · by_contra! bad
    nlinarith [mul_pos (sub_pos.mpr bad) (show 0 < 3*p.c+p.b-gap p by linarith)]
  · by_contra! bad
    nlinarith [mul_pos (sub_pos.mpr bad) (show 0 < 3*p.c-gap p by linarith)]

private lemma angle (h : Weak p) : 0 < tilt p ∧ tilt p < 1 :=
  ⟨div_pos (spectral_bounds h).1 h.hub,(div_lt_one h.hub).mpr (spectral_bounds h).2.1⟩

private lemma scale (h : Weak p) : p.c * tilt p = gap p := mul_div_cancel₀ _ h.hub.ne'

private lemma root (h : Weak p) :
    p.b*(4-2*tilt p) = gap p*(3-tilt p) := by
  apply mul_left_cancel₀ h.hub.ne'
  linear_combination (gap p-2*p.b)*scale h - characteristic h

private lemma rows (p : Paw) (v : V) :
    weightedLaplacianApply (adj p) v =
      ![p.a*(v 0-v 1)+p.c*(v 0-v 2),p.a*(v 1-v 0)+p.c*(v 1-v 2),
        p.c*(v 2-v 0)+p.c*(v 2-v 1)+p.b*(v 2-v 3),p.b*(v 3-v 2)] := by
  funext i
  fin_cases i <;> simp [weightedLaplacianApply,adj,Fin.sum_univ_four,Matrix.cons_val_two,
    Matrix.cons_val_three]

theorem antisymmetric (p : Paw) :
    IsLaplacianEigenpair (adj p) (2*p.a+p.c) ![1,-1,0,0] := by
  intro i
  rw [rows]
  fin_cases i <;> simp [Matrix.cons_val_two,Matrix.cons_val_three] <;> ring

private lemma symm_pair (h : Weak p) :
    IsLaplacianEigenpair (adj p) (gap p) (raw (tilt p)) := by
  intro i
  rw [rows]
  fin_cases i <;> simp [raw,Matrix.cons_val_two,Matrix.cons_val_three] <;>
    linarith only [scale h,root h]

private lemma shape {v : V} {z : ℝ} (h : Weak p)
    (pair : IsLaplacianEigenpair (adj p) z v) (hz : 0 < z) (low : z < 2*p.a+p.c) :
    v 1 = v 0 ∧ v 2 = (1-z/p.c)*v 0 ∧ v 3 = (z/p.c-3)*v 0 := by
  have e := pair
  unfold IsLaplacianEigenpair at e
  simp only [rows] at e
  have e0 := e 0
  have e1 := e 1
  have e2 := e 2
  have e3 := e 3
  simp [Matrix.cons_val_two,Matrix.cons_val_three] at e0 e1 e2 e3
  have s : v 0 + v 1 + v 2 + v 3 = 0 := by
    apply mul_left_cancel₀ hz.ne'
    linear_combination -e0-e1-e2-e3
  have d : v 1 = v 0 := by
    apply mul_left_cancel₀ (sub_pos.mpr low).ne'
    linear_combination e1-e0
  have y : v 2 = (1-z/p.c)*v 0 := by
    rw [d] at e0
    have c := h.hub
    field_simp
    linarith
  exact ⟨d,y,by linarith⟩

private lemma least (h : Weak p) (z : ℝ) (v : V)
    (pair : IsLaplacianEigenpair (adj p) z v) (hv : v ≠ 0) (hz : 0 < z) : gap p ≤ z := by
  by_contra! lt
  have c := h.hub
  have u := (spectral_bounds h).2.1
  obtain ⟨x,y,w⟩ := shape h pair hz (by linarith [h.back])
  have nz : v 0 ≠ 0 := by
    intro bad
    apply hv
    funext i
    fin_cases i
    · exact bad
    · exact x.trans bad
    · rw [show (⟨2,by decide⟩ : Fin 4) = 2 by rfl,y,bad,mul_zero];rfl
    · rw [show (⟨3,by decide⟩ : Fin 4) = 3 by rfl,w,bad,mul_zero];rfl
  have e := pair 3
  rw [rows] at e
  change p.b*(v 3-v 2) = z*v 3 at e
  rw [w,y] at e
  have zroot : z*(3*p.c+2*p.b-z) = 4*p.b*p.c := by
    field_simp at e
    linarith
  have prod := mul_pos (sub_pos.mpr lt) (show 0 < 3*p.c+2*p.b-gap p-z by linarith [h.bridge])
  linarith [characteristic h]

/-- Verification against the repository's least-positive, normalized,
simple-eigenpair predicate. Neither ordering nor simplicity is assumed. -/
theorem simple_fiedler (h : Weak p) :
    IsSimpleFiedlerEigenpair (adj p) (gap p) (mode p) := by
  have m := sqrt_pos.mpr (mpos (tilt p))
  refine ⟨?_,?_,?_,(spectral_bounds h).1,?_,?_,least h,?_⟩
  · intro i j
    fin_cases i <;> fin_cases j <;> rfl
  · intro i j
    fin_cases i <;> fin_cases j <;>
      first | exact le_rfl | exact h.back.le | exact h.hub.le | exact h.bridge.le
  · intro i
    calc
      _ = weightedLaplacianApply (adj p) (raw (tilt p)) i / √(mass (tilt p)) := by
        unfold weightedLaplacianApply mode
        rw [Finset.sum_div]
        exact Finset.sum_congr rfl fun j _ => by ring
      _ = _ := by rw [symm_pair h i,mode,mul_div_assoc]
  · simp [Fin.sum_univ_four,mode,raw,Matrix.cons_val_two,Matrix.cons_val_three]
    ring
  · rw [Fin.sum_univ_four]
    simp only [mode,div_pow,sq_sqrt (mpos _).le]
    have e : ∀ t, raw t 0 ^2 + raw t 1 ^2 + raw t 2 ^2 + raw t 3 ^2 = mass t := by
      intro t
      simp [raw,mass,Matrix.cons_val_two,Matrix.cons_val_three]
      ring
    rw [← add_div,← add_div,← add_div,e,div_self (mpos _).ne']
  · intro v pair
    obtain ⟨x,y,z⟩ := shape h pair (spectral_bounds h).1 (by linarith [h.back,(spectral_bounds h).2.1])
    refine ⟨v 0 * √(mass (tilt p)),?_⟩
    have eq : v = fun i => v 0 * raw (tilt p) i := by
      funext i
      fin_cases i
      · exact (mul_one _).symm
      · exact x.trans (mul_one _).symm
      · exact y.trans (mul_comm _ _)
      · exact z.trans (mul_comm _ _)
    funext i
    rw [Pi.smul_apply,smul_eq_mul,mode,congrFun eq i]
    field_simp

def hub (t : ℝ) := t^2 / mass t
def pendant (t : ℝ) := (4-2*t)^2 / mass t
def avg (t : ℝ) := (2*hub t+pendant t)/4
def gradient (p : Paw) : V := ![0,hub (tilt p),hub (tilt p),pendant (tilt p)]

/-- The normalization is part of the sensitivity, including the two
separate hub edges. These are also the slopes for simple edge branches. -/
theorem sensitivity (p : Paw) (i : Fin 4) :
    gradient p i = (bondDiff graph (mode p) i)^2 := by
  have a (x y t : ℝ) : (x/√(mass t)-y/√(mass t))^2 = (x-y)^2/mass t := by
    rw [← sub_div,div_pow,sq_sqrt (mpos _).le]
  rw [bondDiff,mode,mode,a]
  fin_cases i <;> simp [graph,raw,gradient,hub,pendant,Matrix.cons_val_two,Matrix.cons_val_three]
  ring

/-- Even when perturbing one hub alone would break the symmetry,
any normalized differentiable eigenbranch through this simple root
has the stated individual slope. -/
theorem edge_derivative (h : Weak p) (i : Fin 4)
    (branch : DifferentiableEdgeEigenbranchAt (adj p) (graph.src i) (graph.dst i))
    (atGap : branch.lambda 0 = gap p) (unit : (∑ j, (branch.v 0 j)^2) = 1) :
    branch.lambdaDot = gradient p i := by
  have distinct : graph.src i ≠ graph.dst i := by fin_cases i <;> decide
  rw [sensitivity]
  exact simpleFiedlerEdgeEigenbranch_derivative _ _ _ distinct _ _ (simple_fiedler h)
    branch atGap unit

theorem dominant (h : Weak p) :
    gradient p 0 = 0 ∧ gradient p 1 = gradient p 2 ∧
    0 < hub (tilt p) ∧ 2*hub (tilt p) < pendant (tilt p) := by
  obtain ⟨l,u⟩ := angle h
  refine ⟨rfl,rfl,div_pos (by positivity) (mpos _),?_⟩
  unfold hub pendant
  rw [← mul_div_assoc,div_lt_div_iff_of_pos_right (mpos _)]
  nlinarith

def transfer (μ : ℝ) (p : Paw) (i : Fin 4) := μ * fiedlerCentered (gradient p) i

theorem neutral (μ : ℝ) (p : Paw) : ∑ i, transfer μ p i = 0 := by
  unfold transfer
  rw [← Finset.mul_sum,fiedler_sum_zero (by decide),mul_zero]

theorem structural_gain (μ : ℝ) (p : Paw) :
    ∑ i, gradient p i * transfer μ p i =
    μ * ∑ i, (fiedlerCentered (gradient p) i)^2 := by
  rw [← UniversalCoherence.fiedlerCentered_pairing_eq_sum_sq (by decide),Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by unfold transfer;ring

theorem transfer_formula (μ : ℝ) (p : Paw) :
    let t := tilt p
    transfer μ p = ![-μ*avg t,μ*(hub t-avg t),μ*(hub t-avg t),μ*(pendant t-avg t)] := by
  intro t
  have e : (∑ i, gradient p i) / ((4:ℕ):ℝ) = avg t := by
    simp [gradient,Fin.sum_univ_four,Matrix.cons_val_two,Matrix.cons_val_three,avg,t]
    ring
  funext i
  rw [transfer,fiedlerCentered,e]
  fin_cases i <;> simp [gradient,t]

/-- For every weak bridge the back and both hub edges donate. -/
theorem signs (h : Weak p) :
    let t := tilt p
    0 < avg t ∧ 0 < avg t - hub t ∧ 0 < pendant t - avg t := by
  obtain ⟨_,_,a,b⟩ := dominant h
  simp only [avg]
  exact ⟨by linarith,by linarith,by linarith⟩

/-! ## Exact eigenvalue derivative along moving paw weights -/

private lemma differentiate_root (h : Weak p) (u v w : ℝ)
    (e : (3*p.c+2*p.b-2*gap p)*u = (4*p.b-3*gap p)*v+(4*p.c-2*gap p)*w) :
    u = 2*hub (tilt p)*v + pendant (tilt p)*w := by
  let t := tilt p
  have z : 2*(2-t)*(3*p.c+2*p.b-2*gap p) = p.c*mass t := by
    unfold mass t
    linear_combination 2*root h + (2-2*tilt p)*scale h
  have x : 2*(2-t)*(4*p.b-3*gap p) = 2*p.c*t^2 := by
    unfold t
    linear_combination 4*root h - 2*tilt p*scale h
  have y : 2*(2-t)*(4*p.c-2*gap p) = p.c*(4-2*t)^2 := by
    unfold t
    linear_combination (8-4*tilt p)*scale h
  have m := mpos t
  apply mul_left_cancel₀ (mul_pos h.hub m).ne'
  change p.c*mass t*u = p.c*mass t*(2*hub t*v+pendant t*w)
  rw [← z, mul_assoc, e, mul_add, ← mul_assoc, x, ← mul_assoc, y,z]
  unfold hub pendant
  field_simp

variable {P : ℝ → Paw} {s : ℝ} {v : V}

def WeightRate (P : ℝ → Paw) (v : V) (s : ℝ) :=
  ∀ i, HasDerivAt (fun t => edges (P t) i) (v i) s

/-- No eigenvector derivative assumption. Differentiate the explicit
simple root and recover both copies of the normalized hub slope. -/
theorem hellmann_feynman (h : Weak (P s)) (vel : WeightRate P v s) :
    HasDerivAt (fun t => gap (P t)) (∑ i, gradient (P s) i * v i) s := by
  have dc : HasDerivAt (fun t => (P t).c) (v 1) s := vel 1
  have db : HasDerivAt (fun t => (P t).b) (v 3) s := vel 3
  have eq : v 2 = v 1 := HasDerivAt.unique (f := fun t => (P t).c) (vel 2) dc
  have dd := ((((dc.const_mul 3).sub (db.const_mul 2)).pow 2).add ((db.const_mul 8).mul dc))
  have ds := dd.sqrt (dpos h).ne'
  have d := (((dc.const_mul 3).add (db.const_mul 2)).sub ds).div_const 2
  refine d.congr_deriv ?_
  have form : (∑ i, gradient (P s) i * v i) =
      2*hub (tilt (P s))*v 1 + pendant (tilt (P s))*v 3 := by
    simp [Fin.sum_univ_four,gradient,Matrix.cons_val_two,Matrix.cons_val_three,eq]
    ring
  rw [form]
  apply differentiate_root h
  have ne := (sqrt_pos.mpr (dpos h)).ne'
  simp only [Pi.sub_apply,Pi.add_apply,Pi.mul_apply]
  unfold gap
  change (3*(P s).c+2*(P s).b-2*((3*(P s).c+2*(P s).b-√(disc (P s)))/2)) *
      ((3*v 1+2*v 3-(2*(3*(P s).c-2*(P s).b)^1*(3*v 1-2*v 3) +
        (8*v 3*(P s).c+8*(P s).b*v 1))/(2*√(disc (P s))))/2) = _
  field_simp
  ring

/-! ## Joint capital and the two mixed terms -/

def bulk (η r : ℝ) (φ : V) (p : Paw) (i : Fin 4) :=
  Spine.clr η r⁻¹ (bondDiff graph φ i) (edges p i)
def force (r : ℝ) (φ : V) (p : Paw) (i : Fin 4) :=
  cos (bondDiff graph φ i) - clrCostSlope r (edges p i)
def velocity (η r μ : ℝ) (φ : V) (p : Paw) (i : Fin 4) :=
  bulk η r φ p i + transfer μ p i
def joint (r μ : ℝ) (φ : V) (p : Paw) :=
  freeCapital graph r φ (edges p) + μ*gap p
def rate (η r μ : ℝ) (φ : V) (p : Paw) :=
  (∑ j, phaseGrad graph φ (edges p) j ^ 2) +
  ∑ i, (force r φ p i + μ*gradient p i)*velocity η r μ φ p i

theorem budget (η r μ : ℝ) (φ : V) (p : Paw) :
    ∑ i, velocity η r μ φ p i = ∑ i, bulk η r φ p i := by
  simp only [velocity,Finset.sum_add_distrib,neutral,add_zero]

/-- Along a symmetry-preserving solution. The phase gradient uses
all four oscillators. Both hub velocities must really agree. -/
theorem joint_rate (η r μ : ℝ) (φ : ℝ → V) (h : Weak (P s))
    (phase : ∀ j, HasDerivAt (fun t => φ t j) (-phaseGrad graph (φ s) (edges (P s)) j) s)
    (vel : WeightRate P (velocity η r μ (φ s) (P s)) s) :
    HasDerivAt (fun t => joint r μ (φ t) (P t)) (rate η r μ (φ s) (P s)) s := by
  let p := P s
  let x := φ s
  let v := velocity η r μ x p
  let w : V := fun i => -phaseGrad graph x (edges p) i
  let k := fun t => edges (P t)
  have pos (i : Fin 4) : 0 < k s i := by
    fin_cases i <;> first | exact h.back | exact h.hub | exact h.bridge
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
  unfold rate
  rw [show (∑ j, phaseGrad graph (φ s) (edges (P s)) j ^ 2) =
      -∑ i, edges p i * sin (bondDiff graph x i) * (w (graph.src i)-w (graph.dst i))
      by rw [eq,neg_neg],← Finset.sum_neg_distrib,Finset.mul_sum,← Finset.sum_sub_distrib,
      ← Finset.sum_add_distrib,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [force,p,x,k]
  ring

def internal (η r μ : ℝ) (φ : V) (p : Paw) :=
  (∑ j, phaseGrad graph φ (edges p) j ^ 2) +
  (∑ i, clrMobility η (edges p i) * force r φ p i ^ 2) +
  μ^2 * ∑ i, (fiedlerCentered (gradient p) i)^2

def mixed (η r μ : ℝ) (φ : V) (p : Paw) :=
  ∑ i, (force r φ p i * transfer μ p i + μ*gradient p i * bulk η r φ p i)

private lemma positive (h : Weak p) (i : Fin 4) : 0 < edges p i := by
  fin_cases i <;> first | exact h.back | exact h.hub | exact h.bridge

/-- Centering only guarantees the structural square. The mixed work
between the two channels has to be included in an ascent test. -/
theorem rate_split {η r : ℝ} (hη : 0 ≤ η) (hr : 0 < r) (μ : ℝ) (φ : V) (h : Weak p) :
    rate η r μ φ p = internal η r μ φ p + mixed η r μ φ p ∧
    0 ≤ internal η r μ φ p := by
  have f (i) : bulk η r φ p i = clrMobility η (edges p i)*force r φ p i := by
    rw [bulk,Spine.clr_eq_clrDrift,one_div,inv_inv,
      clrDrift_eq_mobility_form _ _ _ _ (positive h i) hr.ne']
    unfold force
    ring
  constructor
  · have e : μ^2 * ∑ i, (fiedlerCentered (gradient p) i)^2 =
        μ * ∑ i, gradient p i*transfer μ p i := by rw [structural_gain]; ring
    unfold rate internal mixed
    rw [e,Finset.mul_sum,add_assoc,add_assoc]
    apply congrArg (fun z : ℝ => (∑ j, phaseGrad graph φ (edges p) j ^ 2) + z)
    rw [← Finset.sum_add_distrib,← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [velocity,f]
    ring
  · refine add_nonneg (add_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)
      (Finset.sum_nonneg fun i _ => mul_nonneg (clrMobility_nonneg _ _ hη (positive h i))
        (sq_nonneg _))) (mul_nonneg (sq_nonneg _) (Finset.sum_nonneg fun _ _ => sq_nonneg _))

/-! ## Fully specified comparison under a stationary antipodal load -/

def loadPhase : V := ![0,0,0,π]

/-- No phase clamping is needed. The antipodal load is an exact
stationary phase configuration, without a claim of phase stability. -/
theorem phase_stationary (p : Paw) (i : Fin 4) :
    phaseGrad graph loadPhase (edges p) i = 0 := by
  have z (e) : sin (bondDiff graph loadPhase e) = 0 := by
    fin_cases e <;> simp [bondDiff,graph,loadPhase,Matrix.cons_val_two,Matrix.cons_val_three]
  simp [phaseGrad,z]

def donor (k : ℝ) := 3*k/4+R0 k
def alone (b : ℝ) := 3*b/4-R0 b
def step (μ : ℝ) (p : Paw) : Paw :=
  let t := tilt p
  ⟨donor p.a-μ*avg t,donor p.c-μ*(avg t-hub t),alone p.b+μ*(pendant t-avg t)⟩

/-- Exactly simultaneous Euler with unit step, η=1, r=8.
No normalization, floor, clipping, or hidden forcing. -/
theorem euler (μ : ℝ) (p : Paw) (i : Fin 4) :
    edges (step μ p) i = edges p i + velocity 1 8 μ loadPhase p i := by
  rw [velocity,transfer_formula]
  fin_cases i <;>
    simp [step,edges,donor,alone,bulk,Spine.clr,bondDiff,loadPhase,graph,
      Matrix.cons_val_two,Matrix.cons_val_three] <;> ring

structure Box (p : Paw) : Prop where
  back : p.a ∈ Str
  hubs : p.c ∈ Str
  bridge : p.b ∈ Ioc (0:ℝ) 1

private lemma Box.weak (h : Box p) : Weak p :=
  ⟨by linarith [h.back.1],h.bridge.1,by linarith [h.bridge.2,h.hubs.1]⟩

private lemma small_tilt (h : Box p) : tilt p ≤ 1/2 := by
  by_contra! bad
  have a := (angle h.weak).2
  have x : 3/2 < gap p := by nlinarith [h.hubs.1,scale h.weak]
  have y := mul_le_mul_of_nonneg_right h.bridge.2 (by linarith : 0 ≤ 4-2*tilt p)
  nlinarith [root h.weak]

theorem transfer_bounds (h : Box p) :
    let t := tilt p
    avg t ∈ Icc (1/4:ℝ) (1/2) ∧ pendant t ∈ Icc (1:ℝ) 2 ∧
    pendant t - avg t ∈ Icc (1/2:ℝ) 2 := by
  intro t
  have a : 0 < t := (angle h.weak).1
  have b : t ≤ 1/2 := small_tilt h
  have c : pendant t ∈ Icc (1:ℝ) 2 := by
    rw [pendant,mem_Icc,le_div_iff₀ (mpos _),div_le_iff₀ (mpos _)]
    unfold mass
    constructor <;> nlinarith
  have m : avg t ∈ Icc (1/4:ℝ) (1/2) := by
    rw [avg,hub,pendant,← mul_div_assoc,← add_div,mem_Icc]
    have d := mpos t
    constructor <;> field_simp <;> unfold mass <;> nlinarith
  exact ⟨m,c,⟨by linarith [m.2,c.1],by linarith [m.1,c.2]⟩⟩

private lemma oppose {b : ℝ} (hb : 0 < b) : b/4 ≤ alone b ∧ alone b ≤ 3*b/4 := by
  unfold alone
  exact ⟨by linarith [SettledLattice.R0_lt_half hb],by linarith [(R0_pos_lt_self _ hb).1]⟩

variable {μ : ℝ}

private lemma keep {k d : ℝ} (hk : k ∈ Str) (hd : d ∈ Icc (0:ℝ) (1/2))
    (hμ : μ ∈ Icc (0:ℝ) (1/10)) : donor k-μ*d ∈ Str := by
  obtain ⟨r,u,_⟩ := strong_bounds hk
  unfold donor
  exact ⟨by linarith [hk.1,mul_le_mul hμ.2 hd.2 hd.1 (by norm_num)],
    by linarith [hk.2,mul_nonneg hμ.1 hd.1]⟩

/-- A sufficient all-time operating interval, including pure bulk
as the matched zero-transfer control. -/
theorem invariant (h : Box p) (hμ : μ ∈ Icc (0:ℝ) (1/10)) :
    Box (step μ p) ∧ μ/2 ≤ (step μ p).b := by
  obtain ⟨m,_,b⟩ := transfer_bounds h
  have a := (dominant h.weak).2.2.1
  have c := (signs h.weak).2.1
  have s := oppose h.bridge.1
  have l := mul_le_mul_of_nonneg_left b.1 hμ.1
  have u := mul_le_mul hμ.2 b.2 (by linarith [b.1]) (by norm_num)
  refine ⟨⟨keep h.back ⟨by linarith [m.1],m.2⟩ hμ,
    keep h.hubs ⟨c.le,by linarith [m.2]⟩ hμ,?_⟩,?_⟩
  · simp only [step,mem_Ioc]
    exact ⟨by linarith [h.bridge.1,hμ.1,s.1],by linarith [s.2,h.bridge.2]⟩
  · simp only [step]
    linarith [s.1,h.bridge.1]

def run (μ : ℝ) (p : Paw) : ℕ → Paw
  | 0 => p
  | n+1 => step μ (run μ p n)

theorem persistent (h : Box p) (hμ : μ ∈ Icc (0:ℝ) (1/10)) (n : ℕ) :
    Box (run μ p n) ∧ min p.b (μ/2) ≤ (run μ p n).b ∧
    min p.b (μ/2) ≤ gap (run μ p n) := by
  induction n with
  | zero =>
    exact ⟨h,min_le_left _ _,(min_le_left _ _).trans (spectral_bounds h.weak).2.2.1⟩
  | succ n ih =>
    obtain ⟨m,b⟩ := invariant ih.1 hμ
    have lo := (min_le_right p.b _).trans b
    exact ⟨m,lo,lo.trans (spectral_bounds m.weak).2.2.1⟩

/-- Pure bulk retains the clique but loses both the pendant strength
and the actual algebraic connectivity, starting in the same box. -/
theorem starvation (h : Box p) :
    (∀ n, Box (run 0 p n) ∧ (run 0 p n).b ≤ (3/4)^n * p.b) ∧
    Tendsto (fun n => (run 0 p n).b) atTop (𝓝 0) ∧
    Tendsto (fun n => gap (run 0 p n)) atTop (𝓝 0) := by
  have m (n : ℕ) := (persistent h (μ := 0) (by norm_num) n).1
  have b (n : ℕ) : (run 0 p n).b ≤ (3/4)^n * p.b := by
    induction n with
    | zero => simp [run]
    | succ n ih =>
      simp only [run,step,zero_mul,add_zero,pow_succ']
      linarith only [ih,(oppose (m n).bridge.1).2]
  have lim : Tendsto (fun n => (run 0 p n).b) atTop (𝓝 0) :=
    squeeze_zero (fun n => (m n).bridge.1.le) b (by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
        (show (0:ℝ) ≤ 3/4 by norm_num) (by norm_num)).mul_const p.b)
  exact ⟨fun n => ⟨m n,b n⟩,lim,
    squeeze_zero (fun n => (spectral_bounds (m n).weak).1.le)
      (fun n => (spectral_bounds (m n).weak).2.2.2) (by simpa using lim.const_mul 2)⟩

def seed : Paw := ⟨3,3,1⟩

/-- A matched all-step witness. All weights evolve by the two channels
and the same antipodal load. -/
theorem comparison :
    Tendsto (fun n => (run 0 seed n).b) atTop (𝓝 0) ∧
    Tendsto (fun n => gap (run 0 seed n)) atTop (𝓝 0) ∧
    ∀ n, (run 0 seed n).a ∈ Str ∧ (run 0 seed n).c ∈ Str ∧
      (run (1/10) seed n).a ∈ Str ∧ (run (1/10) seed n).c ∈ Str ∧
      1/20 ≤ (run (1/10) seed n).b ∧ 1/20 ≤ gap (run (1/10) seed n) := by
  have h : Box seed := by constructor <;> norm_num [Str,seed]
  obtain ⟨f,u,v⟩ := starvation h
  refine ⟨u,v,fun n => ?_⟩
  obtain ⟨m,b,g⟩ := persistent h (μ := 1/10) (by norm_num) n
  rw [show min seed.b (1/10/2) = 1/20 by norm_num [seed]] at b g
  exact ⟨(f n).1.back,(f n).1.hubs,m.back,m.hubs,b,g⟩

def ceiling (p : Paw) :=
  min (donor p.a / avg (tilt p)) (donor p.c / (avg (tilt p) - hub (tilt p)))

/-- Sharp one-step positivity test at the present weights. Equality
already loses a donor. This differs from an invariant interval. -/
theorem safe_iff (h : Weak p) (hμ : 0 ≤ μ) :
    (0 < (step μ p).a ∧ 0 < (step μ p).c ∧ 0 < (step μ p).b) ↔ μ < ceiling p := by
  obtain ⟨a,c,b⟩ := signs h
  have pos : 0 < alone p.b := by linarith [(oppose h.bridge).1,h.bridge]
  simp only [step,ceiling,lt_min_iff,lt_div_iff₀ a,lt_div_iff₀ c,sub_pos]
  simp [add_pos_of_pos_of_nonneg pos (mul_nonneg hμ b.le)]

/-- Exact donor exhaustion, for every weak-bridge state. -/
theorem exhausted (h : Weak p) :
    (step μ p).a ≤ 0 ↔ donor p.a / avg (tilt p) ≤ μ := by
  rw [div_le_iff₀ (signs h).1,step,sub_nonpos]

theorem excessive : (step 16 seed).a < 0 := by
  have h : Box seed := by constructor <;> norm_num [seed,Str]
  have a := (transfer_bounds h).1.1
  change 3*3/4+R0 3 - 16*avg (tilt seed) < 0
  linarith [R0_lt_one 3]

/-! ## An obstruction to universal joint ascent -/

private lemma settled : ∃ k ∈ Str, R0 k = k/4 := by
  let f := fun k => R0 k - k/4
  have c : Continuous f := continuous_R0.sub (continuous_id.div_const 4)
  have a : 0 ≤ f 3 := by
    unfold f
    linarith [(strong_bounds (k := 3) (by norm_num [Str])).1]
  have b : f 4 ≤ 0 := by unfold f; linarith [R0_lt_one 4]
  obtain ⟨x,m,e⟩ := intermediate_value_Icc' (by norm_num : (3:ℝ) ≤ 4) c.continuousOn ⟨b,a⟩
  exact ⟨x,m,sub_eq_zero.mp e⟩

/-- A positive, symmetric, phase-stationary state at the very same
redistribution rate as the rescue example. The bridge is gaining
strength, yet the combined capital has strictly negative rate. -/
theorem adverse_work :
    ∃ p, Box p ∧ 0 < velocity 1 8 (1/10) loadPhase p 3 ∧ rate 1 8 (1/10) loadPhase p < 0 := by
  obtain ⟨k,hk,f⟩ := settled
  let p : Paw := ⟨k,k,1/100⟩
  let t := tilt p
  have h : Box p := ⟨hk,hk,by norm_num [p]⟩
  have kp : 0 < k := by linarith [hk.1]
  have b : 0 < p.b := h.bridge.1
  have e : p.b = 1/100 := rfl
  obtain ⟨_,w,d⟩ := transfer_bounds h
  have inc : 0 < velocity 1 8 (1/10) loadPhase p 3 := by
    have u := congrArg (fun z : ℝ => z) (euler (1/10) p 3)
    change alone p.b+1/10*(pendant t-avg t) = p.b + velocity 1 8 (1/10) loadPhase p 3 at u
    have dlo : 1/2 ≤ pendant t - avg t := d.1
    linarith only [dlo,(oppose b).1,u,e]
  have slope : clrCostSlope 8 k = 1 := by
    rw [clrCostSlope,f]
    field_simp
    norm_num
  have donorForce (i : Fin 4) (hi : i ≠ 3) : force 8 loadPhase p i = 0 := by
    fin_cases i
    · change cos (0-0) - clrCostSlope 8 k = 0
      rw [sub_zero,cos_zero,slope,sub_self]
    · change cos (0-0) - clrCostSlope 8 k = 0
      rw [sub_zero,cos_zero,slope,sub_self]
    · change cos (0-0) - clrCostSlope 8 k = 0
      rw [sub_zero,cos_zero,slope,sub_self]
    · exact (hi rfl).elim
  have drain (i : Fin 4) (hi : i = 1 ∨ i = 2) : velocity 1 8 (1/10) loadPhase p i ≤ 0 := by
    have z : donor k = k := by rw [donor,f];ring
    have lo : 0 < avg t-hub t := (signs h.weak).2.1
    have a : (step (1/10) p).c ≤ p.c := by
      change donor k-1/10*(avg t-hub t) ≤ k
      linarith
    have u := euler (1/10) p i
    rcases hi with rfl | rfl <;>
      change (step (1/10) p).c = p.c + _ at u <;> linarith
  have bad : force 8 loadPhase p 3 + 1/10*gradient p 3 < 0 := by
    have m : 0 < clrCostSlope 8 p.b := div_pos (by positivity)
      (mul_pos (by norm_num) (R0_pos_lt_self _ b).1)
    change cos (0-π) - clrCostSlope 8 p.b + 1/10*pendant (tilt p) < 0
    rw [zero_sub,cos_neg,cos_pi]
    linarith [w.2]
  have mid (i : Fin 4) (hi : i = 1 ∨ i = 2) :
      (force 8 loadPhase p i + 1/10*gradient p i)*velocity 1 8 (1/10) loadPhase p i ≤ 0 := by
    apply mul_nonpos_of_nonneg_of_nonpos _ (drain i hi)
    have u : gradient p i = hub t := by rcases hi with rfl|rfl <;> rfl
    rw [donorForce i (by rcases hi with rfl|rfl <;> decide),u]
    have r : 0 < hub t := (dominant h.weak).2.2.1
    positivity
  refine ⟨p,h,inc,?_⟩
  simp only [rate,phase_stationary,sq,zero_mul,Finset.sum_const_zero,zero_add,Fin.sum_univ_four]
  rw [donorForce 0 (by decide),show gradient p 0 = 0 by rfl,mul_zero,add_zero,zero_mul]
  linarith only [mid 1 (.inl rfl),mid 2 (.inr rfl),mul_neg_of_neg_of_pos bad inc]

end

def node_characteristic : NodeMeta :=
  { decl := ``characteristic, rung := 0, kind := .proven, root := .mathematics,
    title := "The symmetric paw root solves the nonzero quadratic factor",
    paper := "PawFiedlerRedistribution.lean" }

def node_spectral_bounds : NodeMeta :=
  { decl := ``spectral_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "A weak bridge bounds algebraic connectivity above and below and separates the back mode",
    paper := "PawFiedlerRedistribution.lean" }

def node_antisymmetric : NodeMeta :=
  { decl := ``antisymmetric, rung := 0, kind := .proven, root := .mathematics,
    title := "The antisymmetric clique eigenvalue is twice the back weight plus the hub weight",
    paper := "PawFiedlerRedistribution.lean" }

def node_simple_fiedler : NodeMeta :=
  { decl := ``simple_fiedler, rung := 0, kind := .proven, root := .mathematics,
    title := "The normalized symmetric mode is the simple least positive eigenpair of the weak-bridge paw",
    paper := "PawFiedlerRedistribution.lean" }

def node_sensitivity : NodeMeta :=
  { decl := ``sensitivity, rung := 0, kind := .proven, root := .mathematics,
    title := "Every paw sensitivity is a squared endpoint difference of the normalized mode",
    paper := "PawFiedlerRedistribution.lean" }

def node_edge_derivative : NodeMeta :=
  { decl := ``edge_derivative, rung := 0, kind := .proven, root := .mathematics,
    title := "Individual edge perturbations have the explicit slope along normalized differentiable branches",
    paper := "PawFiedlerRedistribution.lean" }

def node_dominant : NodeMeta :=
  { decl := ``dominant, rung := 0, kind := .proven, root := .mathematics,
    title := "The back edge has zero sensitivity and the bridge exceeds both hub sensitivities combined",
    paper := "PawFiedlerRedistribution.lean" }

def node_neutral : NodeMeta :=
  { decl := ``neutral, rung := 0, kind := .proven, root := .mathematics,
    title := "Mean centering the four actual edges redistributes strength with zero total",
    paper := "PawFiedlerRedistribution.lean" }

def node_structural_gain : NodeMeta :=
  { decl := ``structural_gain, rung := 0, kind := .proven, root := .mathematics,
    title := "Structural work alone pairs with the squared norm of the centered sensitivity",
    paper := "PawFiedlerRedistribution.lean" }

def node_transfer_formula : NodeMeta :=
  { decl := ``transfer_formula, rung := 0, kind := .proven, root := .mathematics,
    title := "The four transfer rates count each hub edge separately",
    paper := "PawFiedlerRedistribution.lean" }

def node_signs : NodeMeta :=
  { decl := ``signs, rung := 0, kind := .proven, root := .mathematics,
    title := "Both hubs and the back edge donate to the weak bridge",
    paper := "PawFiedlerRedistribution.lean" }

def node_hellmann_feynman : NodeMeta :=
  { decl := ``hellmann_feynman, rung := 0, kind := .proven, root := .mathematics,
    title := "The moving symmetric Fiedler root has the exact four-edge Hellmann–Feynman derivative",
    paper := "PawFiedlerRedistribution.lean" }

def node_budget : NodeMeta :=
  { decl := ``budget, rung := 0, kind := .proven, root := .spine,
    title := "Total weight velocity equals the bulk CLR total at the current state",
    paper := "PawFiedlerRedistribution.lean" }

def node_joint_rate : NodeMeta :=
  { decl := ``joint_rate, rung := 0, kind := .proven, root := .spine,
    title := "Free coherence capital plus weighted algebraic connectivity has an exact two-channel rate",
    paper := "PawFiedlerRedistribution.lean" }

def node_rate_split : NodeMeta :=
  { decl := ``rate_split, rung := 0, kind := .proven, root := .spine,
    title := "The rate splits into nonnegative internal production and two signed mixed terms",
    paper := "PawFiedlerRedistribution.lean" }

def node_phase_stationary : NodeMeta :=
  { decl := ``phase_stationary, rung := 0, kind := .proven, root := .mathematics,
    title := "An antipodal pendant and aligned clique have stationary phase at every weight",
    paper := "PawFiedlerRedistribution.lean" }

def node_euler : NodeMeta :=
  { decl := ``euler, rung := 0, kind := .proven, root := .spine,
    title := "The comparison update is the exact unclipped simultaneous Euler step",
    paper := "PawFiedlerRedistribution.lean" }

def node_transfer_bounds : NodeMeta :=
  { decl := ``transfer_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "The strong clique region bounds donor and bridge transfer coefficients",
    paper := "PawFiedlerRedistribution.lean" }

def node_invariant : NodeMeta :=
  { decl := ``invariant, rung := 0, kind := .proven, root := .mathematics,
    title := "A sufficient gain interval preserves the strong clique and gives a bridge floor",
    paper := "PawFiedlerRedistribution.lean" }

def node_persistent : NodeMeta :=
  { decl := ``persistent, rung := 0, kind := .proven, root := .mathematics,
    title := "Every iterate retains a positive bridge and spectral floor under positive safe gain",
    paper := "PawFiedlerRedistribution.lean" }

def node_starvation : NodeMeta :=
  { decl := ``starvation, rung := 0, kind := .proven, root := .mathematics,
    title := "Bulk alone keeps the clique strong while the bridge and algebraic connectivity vanish",
    paper := "PawFiedlerRedistribution.lean" }

def node_comparison : NodeMeta :=
  { decl := ``comparison, rung := 0, kind := .proven, root := .mathematics,
    title := "At identical initial weights redistribution rescues the pendant throughout the trajectory",
    paper := "PawFiedlerRedistribution.lean" }

def node_safe_iff : NodeMeta :=
  { decl := ``safe_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The current donor budgets give an exact one-step positivity test",
    paper := "PawFiedlerRedistribution.lean" }

def node_exhausted : NodeMeta :=
  { decl := ``exhausted, rung := 0, kind := .proven, root := .mathematics,
    title := "The back edge is exhausted precisely when transfer consumes its post-bulk weight",
    paper := "PawFiedlerRedistribution.lean" }

def node_excessive : NodeMeta :=
  { decl := ``excessive, rung := 0, kind := .proven, root := .mathematics,
    title := "Excess transfer sends the back edge below zero at the matched seed",
    paper := "PawFiedlerRedistribution.lean" }

def node_adverse_work : NodeMeta :=
  { decl := ``adverse_work, rung := 0, kind := .proven, root := .spine,
    title := "The bridge can gain strength while combined capital falls even at the safe gain",
    paper := "PawFiedlerRedistribution.lean" }

end Foundation.Rung0.PawFiedlerRedistribution
