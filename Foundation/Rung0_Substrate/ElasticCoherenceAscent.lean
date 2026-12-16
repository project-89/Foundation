import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceAscentExtensions
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.LivingBondHysteresis

/-!
# Elastic coherence ascent with a working bond and a stored strength

The phase coupling is F. Subtract κ/2 (F-S)² per edge from the existing
free capital. The fast force uses the spine mobility η R₀(F), including
the elastic correction. The slow mobility is 1/τ. This is a constitutive
extension of the exact circle response, independent of rational bistability.

The continuous balance is pointwise along differentiable unit-amplitude
solutions. The finite windows below use simultaneous Euler steps of those
same two bond velocities with a prescribed alignment sequence. They do
not assume discrete capital ascent or autonomous production of a pulse.
-/

namespace Foundation.Rung0.ElasticCoherenceAscent

open Foundation.Meta Foundation.Bessel
open JointCoherenceAscent SpineCoherenceAscent
open Filter Topology Set

noncomputable section

structure Rates where
  η : ℝ
  r : ℝ
  κ : ℝ
  τ : ℝ
  drive : 0 < η
  coord : 0 < r
  spring : 0 < κ
  time : 0 < τ

def fastRate (p : Rates) (c f s : ℝ) : ℝ :=
  structuralDrift p.η p.r p.κ c f (s-f)

def slowRate (p : Rates) (f s : ℝ) : ℝ := p.κ / p.τ * (f-s)

variable {n m : ℕ}

/-- Free capital of a graph whose instantaneous spine coupling is the fast coordinate. -/
def capital (g : BondGraph n m) (p : Rates) (φ : Fin n → ℝ) (F : Fin m → NNReal)
    (S : Fin m → ℝ) : ℝ :=
  -Spine.energy (bondCoupling g F) (Spine.unitState φ) - ∑ e, clrCost p.r (F e)
    - ∑ e, p.κ/2 * ((F e : ℝ) - S e)^2

def gain (p : Rates) (c f s : ℝ) : ℝ :=
  clrMobility p.η f * (clrCostSlope p.r f - c + p.κ*(f-s))^2 +
    (p.κ*(f-s))^2 / p.τ

private lemma edge_balance (p : Rates) (c f s : ℝ) (hf : 0 < f) :
    -((clrCostSlope p.r f - c) * fastRate p c f s) -
      p.κ/2 * (2*(f-s)*(fastRate p c f s - slowRate p f s)) = gain p c f s := by
  unfold fastRate slowRate gain
  rw [structuralDrift_eq_mobility_form _ _ _ _ _ _ hf p.coord.ne']
  ring

/-- Exact sum of the phase squares, mobility-weighted fast squares and slow
squares. Both coordinates move, including when alignment changes with phase. -/
theorem joint_ascent (g : BondGraph n m) (p : Rates)
    (φ : ℝ → Fin n → ℝ) (F : ℝ → Fin m → NNReal) (S : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < F t e)
    (hφ : ∀ i, HasDerivAt (fun u => φ u i)
      (Spine.phaseDrift (bondCoupling g (F t)) (Spine.unitState (φ t)) i) t)
    (hf : ∀ e, HasDerivAt (fun u => (F u e : ℝ))
      (fastRate p (Real.cos (bondDiff g (φ t) e)) (F t e) (S t e)) t)
    (hs : ∀ e, HasDerivAt (fun u => S u e) (slowRate p (F t e) (S t e)) t) :
    HasDerivAt (fun u => capital g p (φ u) (F u) (S u))
      ((∑ i, (Spine.phaseDrift (bondCoupling g (F t)) (Spine.unitState (φ t)) i)^2) +
        ∑ e, gain p (Real.cos (bondDiff g (φ t) e)) (F t e) (S t e)) t ∧
    0 ≤ deriv (fun u => capital g p (φ u) (F u) (S u)) t := by
  let k := fun u e => (F u e : ℝ)
  let c := fun e => Real.cos (bondDiff g (φ t) e)
  let v := fun e => fastRate p (c e) (k t e) (S t e)
  let w := fun e => slowRate p (k t e) (S t e)
  have hp (e) : 0 < k t e := NNReal.coe_pos.mpr (hpos e)
  have phase (i) : HasDerivAt (fun u => φ u i) (-phaseGrad g (φ t) (k t) i) t := by
    simpa only [phaseDrift_unit_eq_neg_phaseGrad] using hφ i
  have base := joint_energy_rate g φ k (clrCost p.r) (clrCostSlope p.r) v t
    phase hf (fun e => clrCost_hasDerivAt _ _ (hp e))
  have elastic : HasDerivAt (fun u => ∑ e, p.κ/2 * (k u e - S u e)^2)
      (∑ e, p.κ/2 * (2*(k t e-S t e)*(v e - w e))) t := by
    have aux := HasDerivAt.sum (u := Finset.univ) (fun e _ =>
      (((hf e).sub (hs e)).pow 2).const_mul (p.κ/2))
    convert aux using 1
    · funext u
      simp [k]
    · simp [k,v,w,c]
  have result : HasDerivAt (fun u => capital g p (φ u) (F u) (S u))
      ((∑ i, (Spine.phaseDrift (bondCoupling g (F t)) (Spine.unitState (φ t)) i)^2) +
        ∑ e, gain p (c e) (k t e) (S t e)) t := by
    have idn : (fun u => capital g p (φ u) (F u) (S u)) =
        fun u => -(energy g (φ u) (k u) + ∑ e, clrCost p.r (k u e)) -
          ∑ e, p.κ/2 * (k u e - S u e)^2 := by
      funext u
      unfold capital
      rw [energy_unit_eq_bondEnergy, neg_add]
      simp only [k, sub_eq_add_neg]
    rw [idn]
    refine (base.neg.sub elastic).congr_deriv ?_
    simp only [phaseDrift_unit_eq_neg_phaseGrad, neg_sq, neg_add, neg_neg]
    rw [add_sub_assoc, ← Finset.sum_neg_distrib, ← Finset.sum_sub_distrib]
    exact congrArg (_ + ·) (Finset.sum_congr rfl (fun e _ => edge_balance p (c e) _ _ (hp e)))
  refine ⟨result, ?_⟩
  rw [result.deriv]
  exact add_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (Finset.sum_nonneg fun e _ => add_nonneg
      (mul_nonneg (clrMobility_nonneg _ _ p.drive.le (hp e)) (sq_nonneg _))
      (div_nonneg (sq_nonneg _) p.time.le))

/-- A continuous survival floor independent of the phase history. -/
theorem backbone_floor (p : Rates) (F S : ℝ → ℝ) {T : ℝ} (hT : 0 ≤ T)
    (h0 : 0 < S 0) (hf : ∀ t ∈ Icc 0 T, 0 ≤ F t)
    (hs : ∀ t ∈ Icc 0 T, HasDerivAt S (slowRate p (F t) (S t)) t) :
    0 < S 0 * Real.exp (-(p.κ/p.τ)*T) ∧ S 0 * Real.exp (-(p.κ/p.τ)*T) ≤ S T := by
  have barrier (t) (ht : t ∈ Icc 0 T) (_ : 0 < S t) :
      -(p.κ/p.τ) * S t ≤ slowRate p (F t) (S t) := by
    unfold slowRate
    linarith [mul_nonneg (div_pos p.spring p.time).le (hf t ht)]
  have pos := pos_of_linear_barrier (p.κ/p.τ) T S (fun t => slowRate p (F t) (S t)) hs barrier h0
  exact ⟨mul_pos h0 (Real.exp_pos _), lower_bound_of_linear_barrier _ T S _ hs
    (fun t ht => (mul_pos h0 (Real.exp_pos _)).trans_le (pos t ht)) barrier T ⟨hT,le_rfl⟩⟩

/-! ## Simultaneous Euler steps of the same velocities -/

structure Bond where
  fast : ℝ
  slow : ℝ

def step (p : Rates) (h c : ℝ) (x : Bond) : Bond :=
  ⟨x.fast + h * fastRate p c x.fast x.slow, x.slow + h * slowRate p x.fast x.slow⟩

def run (p : Rates) (h : ℝ) (c : ℕ → ℝ) (x : Bond) : ℕ → Bond
  | 0 => x
  | i+1 => step p h (c i) (run p h c x i)

def leak (p : Rates) (h : ℝ) : ℝ := h*p.η*(2/p.r)
def mix (p : Rates) (h : ℝ) : ℝ := h*(p.κ/p.τ)
def pull (p : Rates) (h f : ℝ) : ℝ := h*p.η*R0 f*p.κ

variable {p : Rates} {h : ℝ} {x : Bond}

private lemma equations (p : Rates) (h c : ℝ) (x : Bond) :
    (step p h c x).fast = (1-leak p h)*x.fast + h*p.η*R0 x.fast*c +
      pull p h x.fast*(x.slow-x.fast) ∧
    (step p h c x).slow = (1-mix p h)*x.slow + mix p h*x.fast := by
  simp only [step, fastRate, slowRate, structuralDrift, clrDrift, clrMobility, leak, mix, pull]
  constructor <;> ring

private lemma pull_pos (p : Rates) (hh : 0 < h) {f : ℝ} (hf : 0 < f) : 0 < pull p h f :=
  mul_pos (mul_pos (mul_pos hh p.drive) (R0_pos_lt_self f hf).1) p.spring

/-- Equal fast state and input. The slow-state advantage is exact and
strict for any positive seed, with no constraint on the sign of input. -/
theorem matched_return (p : Rates) (hh : 0 < h) (c : ℝ) {x y : Bond}
    (hf : 0 < x.fast) (he : x.fast = y.fast) (hs : y.slow < x.slow) :
    (step p h c x).fast - (step p h c y).fast = pull p h x.fast * (x.slow-y.slow) ∧
    (step p h c y).fast < (step p h c x).fast := by
  have eq : (step p h c x).fast - (step p h c y).fast = pull p h x.fast * (x.slow-y.slow) := by
    rw [(equations p h c x).1, (equations p h c y).1, ← he]
    ring
  exact ⟨eq, sub_pos.mp (eq.symm ▸ mul_pos (pull_pos p hh hf) (sub_pos.mpr hs))⟩

/-- No revival from exactly zero by an elastic term with the spine mobility. -/
theorem zero_lock (p : Rates) (h s : ℝ) (c : ℕ → ℝ) (i : ℕ) :
    (run p h c ⟨0,s⟩ i).fast = 0 ∧ (run p h c ⟨0,s⟩ i).slow = (1-mix p h)^i * s := by
  induction i with
  | zero => simp [run]
  | succ i ih =>
    rw [run, (equations _ _ _ _).1, (equations _ _ _ _).2, ih.1, ih.2]
    simp [pull, R0_zero, pow_succ', mul_assoc]

/-! ## Survival and forgetting -/

/-- Sufficient explicit Euler bounds. No upper bound on the initial bond
or the stiffness alone is required. -/
structure Stable (p : Rates) (h : ℝ) : Prop where
  dt : 0 < h
  positive : leak p h + h*p.η ≤ 1
  ordered : leak p h + mix p h + h*p.η*p.κ ≤ 1

structure Stored (x : Bond) : Prop where
  seed : 0 < x.fast
  order : x.fast ≤ x.slow

private lemma Stable.bounds (a : Stable p h) :
    0 < leak p h ∧ leak p h < 1 ∧ 0 < mix p h ∧ mix p h < 1 := by
  have l := mul_pos (mul_pos a.dt p.drive) (div_pos (by norm_num : (0:ℝ) < 2) p.coord)
  have q := mul_pos a.dt (div_pos p.spring p.time)
  change 0 < leak p h at l
  change 0 < mix p h at q
  exact ⟨l, by linarith [a.positive, mul_pos a.dt p.drive], q,
    by linarith [a.ordered, mul_pos (mul_pos a.dt p.drive) p.spring]⟩

/-- Under any nonpositive cosine the new working bond lies below the
backbone by at least the leakage fraction of its previous stored strength.
No assumption that a strongly tethered fast coordinate always decreases. -/
theorem opposed_step (a : Stable p h) (b : Stored x) {c : ℝ} (hc : c ∈ Icc (-1:ℝ) 0) :
    Stored (step p h c x) ∧
    (1-mix p h)*x.slow < (step p h c x).slow ∧ (step p h c x).slow ≤ x.slow ∧
    leak p h*x.slow ≤ (step p h c x).slow - (step p h c x).fast := by
  obtain ⟨hl,_,hq,_⟩ := a.bounds
  have hw := mul_pos a.dt p.drive
  obtain ⟨hr,hrf⟩ := R0_pos_lt_self _ b.seed
  have hd := sub_nonneg.mpr b.order
  have hp := pull_pos p a.dt b.seed
  have hu : pull p h x.fast ≤ h*p.η*p.κ :=
    mul_le_mul_of_nonneg_right (mul_le_of_le_one_right hw.le (R0_lt_one _).le) p.spring.le
  have pos : 0 < (step p h c x).fast := by
    rw [(equations _ _ _ _).1]
    have lb := mul_le_mul_of_nonneg_left hc.1 (mul_pos hw hr).le
    linarith only [lb, mul_lt_mul_of_pos_left hrf hw, mul_nonneg hp.le hd,
      mul_le_mul_of_nonneg_right a.positive b.seed.le]
  have gap : leak p h*x.slow ≤ (step p h c x).slow - (step p h c x).fast := by
    rw [(equations _ _ _ _).1, (equations _ _ _ _).2]
    have bound : leak p h + mix p h + pull p h x.fast ≤ 1 := by linarith [a.ordered]
    linarith only [mul_le_mul_of_nonneg_right bound hd,
      mul_nonpos_of_nonneg_of_nonpos (mul_pos hw hr).le hc.2]
  refine ⟨⟨pos, sub_nonneg.mp ((mul_pos hl (b.seed.trans_le b.order)).le.trans gap)⟩, ?_, ?_, gap⟩
  · rw [(equations _ _ _ _).2]
    exact lt_add_of_pos_right _ (mul_pos hq b.seed)
  · rw [(equations _ _ _ _).2]
    linarith only [mul_nonneg hq.le hd]

def ceiling (p : Rates) (h : ℝ) : ℝ := 1 - mix p h * leak p h

private lemma ceiling_range (a : Stable p h) : 0 < ceiling p h ∧ ceiling p h < 1 := by
  obtain ⟨hl,hl',hq,hq'⟩ := a.bounds
  exact ⟨sub_pos.mpr ((mul_lt_of_lt_one_right hq hl').trans hq'),
    sub_lt_self _ (mul_pos hq hl)⟩

variable {c : ℕ → ℝ}

/-- Arbitrary finite prefixes, including time-varying opposition. After
the first step the stored strength contracts by at least q times the
leakage fraction per step, where q = h κ / τ. -/
theorem opposition_window (a : Stable p h) (b : Stored x) (N : ℕ)
    (hc : ∀ i < N, c i ∈ Icc (-1:ℝ) 0) :
    let y := run p h c x N
    Stored y ∧ (1-mix p h)^N * x.slow ≤ y.slow ∧
    y.slow ≤ ceiling p h ^ (N-1) * x.slow ∧ y.slow ≤ x.slow ∧
    (0 < N → leak p h*y.slow ≤ y.slow-y.fast) := by
  obtain ⟨hl,_,_,hq⟩ := a.bounds
  induction N with
  | zero => simp [run, b]
  | succ n ih =>
    obtain ⟨st,floor,upper,cap,gap⟩ := ih (fun i hi => hc i (Nat.lt_succ_of_lt hi))
    let z := run p h c x n
    obtain ⟨st',floor',cap',gap'⟩ := opposed_step a st (hc n (Nat.lt_succ_self _))
    simp only [run, Nat.succ_sub_one]
    refine ⟨st', ?_, ?_, cap'.trans cap, fun _ => (mul_le_mul_of_nonneg_left cap' hl.le).trans gap'⟩
    · rw [pow_succ', mul_assoc]
      exact (mul_le_mul_of_nonneg_left floor (sub_nonneg.mpr hq.le)).trans floor'.le
    by_cases hn : n = 0
    · rw [hn, pow_zero, one_mul]
      subst n
      exact cap'.trans cap
    have contract : (step p h (c n) z).slow ≤ ceiling p h * z.slow := by
      rw [(equations _ _ _ _).2, ceiling]
      have bound : leak p h * z.slow ≤ z.slow - z.fast := gap (Nat.pos_of_ne_zero hn)
      linarith only [mul_le_mul_of_nonneg_left bound a.bounds.2.2.1.le]
    calc
      _ ≤ ceiling p h * z.slow := contract
      _ ≤ ceiling p h * (ceiling p h ^ (n-1) * x.slow) :=
        mul_le_mul_of_nonneg_left upper (ceiling_range a).1.le
      _ = _ := by rw [← mul_assoc, ← pow_succ', Nat.sub_add_cancel (Nat.pos_of_ne_zero hn)]

/-- The exponential ceiling rules out permanent storage under indefinite
opposition, including the withdrawal control c = 0. -/
theorem eventual_loss (a : Stable p h) (b : Stored x) (hc : ∀ i, c i ∈ Icc (-1:ℝ) 0) :
    Tendsto (fun i => (run p h c x i).slow) atTop (𝓝 0) ∧
    Tendsto (fun i => (run p h c x i).fast) atTop (𝓝 0) := by
  have W (n : ℕ) := opposition_window a b n (fun i _ => hc i)
  have lim : Tendsto (fun i => ceiling p h ^ i * x.slow) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
      (ceiling_range a).1.le (ceiling_range a).2).mul_const x.slow
  have slow : Tendsto (fun i => (run p h c x i).slow) atTop (𝓝 0) := by
    apply (tendsto_add_atTop_iff_nat 1).mp
    exact squeeze_zero (fun i => ((W (i+1)).1.seed.trans_le (W (i+1)).1.order).le)
      (fun i => (W (i+1)).2.2.1) lim
  exact ⟨slow, squeeze_zero (fun i => (W i).1.seed.le) (fun i => (W i).1.order) slow⟩

/-- The exact alignment threshold for a rising step is shifted down by
the elastic gap. This is a local criterion, not a universal growth claim. -/
theorem growth_iff (p : Rates) (hh : 0 < h) (hf : 0 < x.fast) (u : ℝ) :
    x.fast < (step p h u x).fast ↔ clrCostSlope p.r x.fast - p.κ*(x.slow-x.fast) < u := by
  have hm : 0 < clrMobility p.η x.fast := mul_pos p.drive (R0_pos_lt_self _ hf).1
  simp only [step, fastRate, structuralDrift_eq_mobility_form _ _ _ _ _ _ hf p.coord.ne',
    lt_add_iff_pos_right, mul_pos_iff_of_pos_left hh, neg_mul, neg_pos]
  rw [← mul_zero (clrMobility p.η x.fast), mul_lt_mul_iff_right₀ hm]
  constructor <;> intro <;> linarith

/-- Compare to a fresh seed with the same fast strength and no stored
surplus. If full alignment supported the original stored level, the
fresh seed grows on return and the elastic bond grows strictly faster.
The last inequality quantifies the extra gain for any finite pause. -/
theorem recovery (a : Stable p h) (b : Stored x) {N : ℕ} (hn : 0 < N)
    (hc : ∀ i < N, c i ∈ Icc (-1:ℝ) 0)
    (support : 2/p.r ≤ R0 x.slow / x.slow) :
    let y := run p h c x N
    let fresh : Bond := ⟨y.fast,y.fast⟩
    y.fast < (step p h 1 fresh).fast ∧
    (step p h 1 fresh).fast < (step p h 1 y).fast ∧
    pull p h y.fast * (leak p h * ((1-mix p h)^N * x.slow)) ≤
      (step p h 1 y).fast - (step p h 1 fresh).fast := by
  intro y fresh
  obtain ⟨st,floor,_,cap,gap⟩ := opposition_window a b N hc
  have pos : 0 < y.fast := st.seed
  have surplus : y.fast < y.slow :=
    sub_pos.mp ((mul_pos a.bounds.1 (pos.trans_le st.order)).trans_le (gap hn))
  have strict : 2 / p.r < R0 y.fast / y.fast := support.trans_lt
    (R0_div_id_strictAntiOn scha_sharp pos (pos.trans (surplus.trans_le cap)) (surplus.trans_le cap))
  obtain ⟨eq,lt⟩ := matched_return p a.dt 1 (x := y) (y := fresh) pos rfl surplus
  refine ⟨?_, lt, ?_⟩
  · rw [(growth_iff p a.dt (x := fresh) pos 1)]
    change clrCostSlope p.r y.fast - p.κ*(y.fast-y.fast) < 1
    rw [sub_self, mul_zero, sub_zero, clrCostSlope, div_lt_one (mul_pos p.coord (R0_pos_lt_self _ pos).1)]
    linarith only [(div_lt_div_iff₀ p.coord pos).mp strict]
  · rw [eq]
    exact mul_le_mul_of_nonneg_left
      ((mul_le_mul_of_nonneg_left floor a.bounds.1.le).trans (gap hn)) (pull_pos p a.dt pos).le

/-! ## Reachability of distinct hidden histories -/

private lemma input_strict (p : Rates) (hh : 0 < h) (hf : 0 < x.fast) :
    StrictMono (fun u => (step p h u x).fast) := by
  intro u v huv
  change (step p h u x).fast < (step p h v x).fast
  rw [(equations _ _ _ _).1, (equations _ _ _ _).1]
  exact add_lt_add_left (add_lt_add_right
    (mul_lt_mul_of_pos_left huv (mul_pos (mul_pos hh p.drive) (R0_pos_lt_self _ hf).1)) _) _

/-- Two histories from the same initial bond. Both use two inputs in
[-1,0]. The second compensates for a small difference in the first so
that the observed strengths coincide exactly. The slow update still
records the difference. Every common third input separates the outputs. -/
theorem reachable_split (a : Stable p h) (b : Stored x) :
    ∃ t ∈ Ioo (-1:ℝ) 0, ∃ u ∈ Icc (-1:ℝ) 0,
      let y := step p h (-1/2) (step p h 0 x)
      let z := step p h u (step p h t x)
      0 < y.fast ∧ y.fast = z.fast ∧ z.slow < y.slow ∧
      ∀ v, (step p h v z).fast < (step p h v y).fast := by
  let B := fun t u => step p h u (step p h t x)
  let M := (B 0 (-1/2)).fast
  have st := (opposed_step a b (c := 0) (by constructor <;> norm_num)).1
  have pos : 0 < M :=
    (opposed_step a st (c := -1/2) (by constructor <;> norm_num)).1.seed
  have mono := input_strict p a.dt st.seed
  have lo : (B 0 (-1)).fast < M := mono (show (-1:ℝ) < -1/2 by norm_num)
  have hi : M < (B 0 0).fast := mono (show (-1/2:ℝ) < 0 by norm_num)
  have cont (u : ℝ) : Continuous (fun t => (B t u).fast) := by
    have hr : Continuous R0 := continuous_R0
    simp only [B, step, fastRate, slowRate, structuralDrift, clrDrift, clrMobility]
    fun_prop
  have near : ∀ᶠ t in 𝓝[<] (0:ℝ), (B t (-1)).fast < M ∧ M < (B t 0).fast := by
    apply Eventually.filter_mono nhdsWithin_le_nhds
    exact (((cont (-1)).tendsto 0).eventually (eventually_lt_nhds lo)).and
      (((cont 0).tendsto 0).eventually (eventually_gt_nhds hi))
  obtain ⟨t,⟨l,r⟩,ht⟩ := (near.and (Ioo_mem_nhdsLT (show (-1:ℝ) < 0 by norm_num))).exists
  have cu : Continuous (fun u => (B t u).fast) := by
    simp only [B, step, fastRate, structuralDrift, clrDrift, clrMobility]
    fun_prop
  obtain ⟨u,hu,eq⟩ := intermediate_value_Icc (show (-1:ℝ) ≤ 0 by norm_num)
    cu.continuousOn (show M ∈ Icc (B t (-1)).fast (B t 0).fast from ⟨l.le,r.le⟩)
  have gap : (B t u).slow < (B 0 (-1/2)).slow := by
    unfold B
    rw [(equations p h u _).2, (equations p h (-1/2) _).2]
    exact add_lt_add_right (mul_lt_mul_of_pos_left (input_strict p a.dt b.seed ht.2)
      a.bounds.2.2.1) _
  exact ⟨t,ht,u,hu,pos,eq.symm,gap,
    fun v => (matched_return p a.dt v (x := B 0 (-1/2)) (y := B t u) pos eq.symm gap).2⟩

/-- The scalar obstruction now applies to reachable histories from a
single initial state, even with a fixed common return input. -/
theorem no_scalar (a : Stable p h) (b : Stored x) (v : ℝ) :
    let H := Icc (-1:ℝ) 0 × Icc (-1:ℝ) 0
    let state := fun i : H => step p h i.2 (step p h i.1 x)
    ¬ ∃ G : ℝ → ℝ → ℝ, ∀ i : H, G (state i).fast v = (step p h v (state i)).fast := by
  intro H state fit
  obtain ⟨t,ht,u,hu,_,eq,_,split⟩ := reachable_split a b
  let i : H := (⟨0,by constructor <;> norm_num⟩,⟨-1/2,by constructor <;> norm_num⟩)
  let j : H := (⟨t,⟨ht.1.le,ht.2.le⟩⟩,⟨u,hu⟩)
  have same := (LivingBondHysteresis.scalar_rule_iff (fun z : H => (state z).fast)
    (fun _ => v) (fun z => (step p h v (state z)).fast)).mp fit
  exact (split v).ne (same i j eq rfl).symm

/-- If the initial stored pull cannot offset full opposition, the fast
strength decreases strictly at every opposed step. Without that inequality
the tether can temporarily pull a weak fast coordinate upward. -/
theorem antiphasic_yield (a : Stable p h) (b : Stored x) (weak : p.κ*x.slow ≤ 1) (i : ℕ) :
    let y := run p h (fun _ => -1) x i
    (step p h (-1) y).fast < (1-leak p h)*y.fast ∧ (1-leak p h)*y.fast < y.fast := by
  intro y
  obtain ⟨st,_,_,cap,_⟩ := opposition_window a b (c := fun _ => -1) i
    (fun _ _ => by constructor <;> norm_num)
  have pos : 0 < y.fast := st.seed
  have bound : p.κ*(y.slow-y.fast) < 1 := by
    have le : y.slow ≤ x.slow := cap
    exact (mul_lt_mul_of_pos_left ((sub_lt_self _ pos).trans_le le) p.spring).trans_le weak
  have w := mul_pos (mul_pos a.dt p.drive) (R0_pos_lt_self _ pos).1
  rw [(equations _ _ _ _).1, pull]
  constructor
  · linarith only [mul_lt_mul_of_pos_left bound w]
  · linarith only [mul_pos a.bounds.1 pos]

/-- A common regime for the return and loss results, starting from a
unit bond at the untethered full-alignment equilibrium. The slow mixing
fraction is twenty times smaller than the fast leakage fraction. -/
theorem admissible_example :
    ∃ p : Rates, Stable p (1/4) ∧ p.κ*1 ≤ 1 ∧ 2/p.r = R0 1 / 1 ∧
      20 * mix p (1/4) = leak p (1/4) := by
  have hr := (R0_pos_lt_self 1 zero_lt_one).1
  have hu := R0_lt_one 1
  let p : Rates := ⟨1,2 / R0 1,1/2,10 / R0 1,by norm_num,by positivity,by norm_num,by positivity⟩
  have r : 2/p.r = R0 1 := by simp only [p]; field_simp
  have q : p.κ/p.τ = R0 1 / 20 := by simp only [p]; field_simp; ring
  refine ⟨p,⟨by norm_num,?_,?_⟩,by norm_num [p],by rw [r, div_one],?_⟩
  · rw [leak, r]
    change 1/4*1*R0 1 + 1/4*1 ≤ 1
    linarith
  · rw [leak, mix, r, q]
    change 1/4*1*R0 1 + 1/4*(R0 1/20) + 1/4*1*(1/2) ≤ 1
    linarith
  · rw [leak, mix, r, q]
    simp only [p]
    ring

end

def node_joint_ascent : NodeMeta :=
  { decl := ``joint_ascent, rung := 0, kind := .proven, root := .spine,
    title := "Elastic free capital on the unit-amplitude spine gains the phase, fast and slow squares exactly",
    paper := "ElasticCoherenceAscent.lean" }

def node_backbone_floor : NodeMeta :=
  { decl := ``backbone_floor, rung := 0, kind := .proven, root := .mathematics,
    title := "Nonnegative working strength gives a continuous exponential floor on stored strength",
    paper := "ElasticCoherenceAscent.lean" }

def node_matched_return : NodeMeta :=
  { decl := ``matched_return, rung := 0, kind := .proven, root := .mathematics,
    title := "At matched positive strength and input the stored surplus gives an exact strict next-step gain",
    paper := "ElasticCoherenceAscent.lean" }

def node_zero_lock : NodeMeta :=
  { decl := ``zero_lock, rung := 0, kind := .proven, root := .mathematics,
    title := "Zero working strength cannot be restarted by a tether with vanishing CLR mobility",
    paper := "ElasticCoherenceAscent.lean" }

def node_opposed_step : NodeMeta :=
  { decl := ``opposed_step, rung := 0, kind := .proven, root := .mathematics,
    title := "A nonpositive input separates working and stored strengths while preserving positivity",
    paper := "ElasticCoherenceAscent.lean" }

def node_opposition_window : NodeMeta :=
  { decl := ``opposition_window, rung := 0, kind := .proven, root := .mathematics,
    title := "Finite opposition leaves explicit geometric lower and upper bounds on stored strength",
    paper := "ElasticCoherenceAscent.lean" }

def node_eventual_loss : NodeMeta :=
  { decl := ``eventual_loss, rung := 0, kind := .proven, root := .mathematics,
    title := "Both elastic coordinates vanish under indefinitely nonpositive alignment",
    paper := "ElasticCoherenceAscent.lean" }

def node_growth_iff : NodeMeta :=
  { decl := ``growth_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The stored surplus shifts the instantaneous alignment threshold for growth",
    paper := "ElasticCoherenceAscent.lean" }

def node_recovery : NodeMeta :=
  { decl := ``recovery, rung := 0, kind := .proven, root := .mathematics,
    title := "After finite opposition a supported bond grows faster on return than a matched fresh seed",
    paper := "ElasticCoherenceAscent.lean" }

def node_reachable_split : NodeMeta :=
  { decl := ``reachable_split, rung := 0, kind := .proven, root := .mathematics,
    title := "Two bounded two-step histories from one initial bond meet at equal fast strength and unequal stored strength",
    paper := "ElasticCoherenceAscent.lean" }

def node_no_scalar : NodeMeta :=
  { decl := ``no_scalar, rung := 0, kind := .proven, root := .mathematics,
    title := "No deterministic scalar rule fits even the reachable two-step histories with a common return input",
    paper := "ElasticCoherenceAscent.lean" }

def node_antiphasic_yield : NodeMeta :=
  { decl := ``antiphasic_yield, rung := 0, kind := .proven, root := .mathematics,
    title := "Full opposition beats leakage alone when initial stored pull is at most one",
    paper := "ElasticCoherenceAscent.lean" }

def node_admissible_example : NodeMeta :=
  { decl := ``admissible_example, rung := 0, kind := .proven, root := .mathematics,
    title := "The survival, yield and recovery conditions coexist at full-alignment equilibrium",
    paper := "ElasticCoherenceAscent.lean" }

end Foundation.Rung0.ElasticCoherenceAscent
