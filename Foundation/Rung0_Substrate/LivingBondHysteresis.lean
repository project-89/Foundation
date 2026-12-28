import Foundation.Rung0_Substrate.ReinforcementGeometry
import Foundation.Rung0_Substrate.CliffordMotherPrimitive

/-!
# The fold, basins and history dependence of a living bond

Here u = c r is effective coordination. We analyze the existing uncapped
bistable_n3 Euler map, keeping its signed alignment term. The two transitions
are a fold of nonzero equilibria and loss of attraction at zero. Neither
requires polarity-dependent permissions or an independently stored bit.

The polynomial potential below has a positive, state-dependent mobility.
It is a potential for the rational response, not a claim that this response
equals the exact SU(2) character ratio. The sharp control compares those two.
History dependence at the same input differs from history dependence at
the same complete state. No stochastic escape or physical recall is assumed.
-/

namespace Foundation.Rung0.LivingBondHysteresis

open Foundation.Meta Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.CliffordMotherPrimitive
open Real Filter Set Topology

noncomputable section

/-- Positive-strength drift has the sign of this cubic. -/
def shape (u k : ℝ) : ℝ := 10*(u-4) + (17*u-14)*k^2 - 34*k^3

def peak (u : ℝ) : ℝ := (17*u-14)/51
def margin (u : ℝ) : ℝ := 10*(u-4) + 17*(peak u)^3

private lemma peak_value (u : ℝ) : shape u (peak u) = margin u := by
  unfold shape margin peak
  ring

private lemma margin_strict : StrictMono margin := by
  intro a b h
  have hp : peak a < peak b := by unfold peak; linarith
  have hn : 0 ≤ peak b ^ 2 + peak b * peak a + peak a ^ 2 := by
    nlinarith [sq_nonneg (peak a + peak b), sq_nonneg (peak a), sq_nonneg (peak b)]
  unfold margin
  linarith [mul_nonneg (sub_nonneg.mpr hp.le) hn]

private lemma bracket : ∃ u ∈ Ioo (3178098/1000000 : ℝ) (3178099/1000000), margin u = 0 := by
  let a : ℝ := 3178098/1000000
  let b : ℝ := 3178099/1000000
  have ha : margin a < 0 := by norm_num [margin, peak, a]
  have hb : 0 < margin b := by norm_num [margin, peak, b]
  obtain ⟨u, _, hu⟩ := intermediate_value_Icc (show a ≤ b by norm_num [a,b])
    (show ContinuousOn margin (Icc a b) by unfold margin peak; fun_prop)
    (show (0:ℝ) ∈ Icc (margin a) (margin b) from ⟨ha.le,hb.le⟩)
  exact ⟨u, ⟨margin_strict.lt_iff_lt.mp (ha.trans_eq hu.symm),
    margin_strict.lt_iff_lt.mp (hu.trans_lt hb)⟩, hu⟩

def foldDrive : ℝ := Classical.choose bracket

private lemma fold_zero : margin foldDrive = 0 := (Classical.choose_spec bracket).2

private lemma fold_range : 3 < foldDrive ∧ foldDrive < 4148/1305 := by
  obtain ⟨a,b⟩ := (Classical.choose_spec bracket).1
  change 3 < Classical.choose bracket ∧ Classical.choose bracket < _
  constructor <;> linarith

private lemma peak_pos {u : ℝ} (h : foldDrive ≤ u) : 0 < peak u := by
  unfold peak
  linarith [fold_range.1]

/-- Exact algebraic fold and its double root. The earlier four-fifths
latching bound lies strictly above this fold. -/
theorem exact_fold :
    foldDrive ∈ Ioo (3178098/1000000 : ℝ) (3178099/1000000) ∧
    (∀ u, margin u = 0 ↔ u = foldDrive) ∧
    0 < peak foldDrive ∧
    ∀ k, shape foldDrive k = -17 * (k - peak foldDrive)^2 * (2*k + peak foldDrive) := by
  refine ⟨(Classical.choose_spec bracket).1, fun u =>
    ⟨fun h => margin_strict.injective (h.trans fold_zero.symm), fun h => h.symm ▸ fold_zero⟩,
    peak_pos le_rfl, fun k => ?_⟩
  have h : shape foldDrive k = margin foldDrive -
      17 * (k - peak foldDrive)^2 * (2*k + peak foldDrive) := by
    unfold shape margin peak
    ring
  rw [h, fold_zero]
  ring

private lemma below {u k : ℝ} (hu : u < foldDrive) (hk : 0 ≤ k) : shape u k < 0 := by
  have hm : shape foldDrive k ≤ 0 := by
    rw [exact_fold.2.2.2]
    exact mul_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonpos_of_nonneg (by norm_num) (sq_nonneg _))
      (by linarith [exact_fold.2.2.1])
  unfold shape at *
  linarith [mul_nonneg (sub_nonneg.mpr hu.le) (sq_nonneg k)]

private lemma shape_deriv (u k : ℝ) : HasDerivAt (shape u) (102*k*(peak u-k)) k := by
  unfold shape peak
  convert (((hasDerivAt_pow 2 k).const_mul (17*u-14)).const_add (10*(u-4))).sub
    ((hasDerivAt_pow 3 k).const_mul 34) using 1
  ring

private lemma increasing (u : ℝ) : StrictMonoOn (shape u) (Icc 0 (peak u)) := by
  apply strictMonoOn_of_deriv_pos (convex_Icc _ _) (by unfold shape; fun_prop)
  rw [interior_Icc]
  intro k hk
  rw [(shape_deriv u k).deriv]
  exact mul_pos (mul_pos (by norm_num) hk.1) (sub_pos.mpr hk.2)

private lemma decreasing {u : ℝ} (hu : foldDrive ≤ u) :
    StrictAntiOn (shape u) (Ici (peak u)) := by
  apply strictAntiOn_of_deriv_neg (convex_Ici _) (by unfold shape; fun_prop)
  rw [interior_Ici]
  intro k hk
  rw [(shape_deriv u k).deriv]
  have h : peak u < k := hk
  exact mul_neg_of_pos_of_neg (by linarith [peak_pos hu]) (sub_neg.mpr h)

private lemma high_root {u : ℝ} (hu : foldDrive < u) :
    ∃ b, peak u < b ∧ shape u b = 0 := by
  have h3 : 3 < u := fold_range.1.trans hu
  have hp : peak u < u := by unfold peak; linarith
  have hhi : shape u u < 0 := by
    unfold shape
    nlinarith [sq_nonneg (u-1), pow_nonneg (show 0 ≤ u by linarith) 3]
  have hlo : 0 < shape u (peak u) := by
    rw [peak_value, ← fold_zero]
    exact margin_strict hu
  obtain ⟨b, hb, eq⟩ := intermediate_value_Icc' hp.le
    (show ContinuousOn (shape u) (Icc (peak u) u) by unfold shape; fun_prop)
    (show (0:ℝ) ∈ Icc (shape u u) (shape u (peak u)) from ⟨hhi.le,hlo.le⟩)
  exact ⟨b, lt_of_le_of_ne hb.1 (fun e => by rw [e, eq] at hlo; exact lt_irrefl _ hlo), eq⟩

/-- Complete sign diagram. The two roots are the only positive ones. -/
structure Wells (u a b : ℝ) : Prop where
  pos : 0 < a
  gap : a < b
  left : shape u a = 0
  right : shape u b = 0
  weak : ∀ k, 0 < k → k < a → shape u k < 0
  grow : ∀ k, a < k → k < b → 0 < shape u k
  tail : ∀ k, b < k → shape u k < 0

private lemma build_wells {u : ℝ} (hu : foldDrive < u) (h4 : u < 4) :
    ∃ a b, Wells u a b := by
  have hp := peak_pos hu.le
  have hlo : shape u 0 < 0 := by simp [shape]; linarith
  have hhi : 0 < shape u (peak u) := by
    rw [peak_value, ← fold_zero]
    exact margin_strict hu
  obtain ⟨a, ha, ea⟩ := intermediate_value_Icc hp.le
    (show ContinuousOn (shape u) (Icc 0 (peak u)) by unfold shape; fun_prop)
    (show (0:ℝ) ∈ Icc (shape u 0) (shape u (peak u)) from ⟨hlo.le,hhi.le⟩)
  have h0 : 0 < a := lt_of_le_of_ne ha.1 (fun e => by rw [← e] at ea; exact hlo.ne ea)
  have ham : a < peak u := lt_of_le_of_ne ha.2 (fun e => by rw [← e, ea] at hhi; exact lt_irrefl _ hhi)
  obtain ⟨b, hb, eb⟩ := high_root hu
  refine ⟨a,b,h0,ham.trans hb,ea,eb,?_,?_,?_⟩
  · intro k hk hka
    exact ((increasing u) ⟨hk.le, (hka.trans ham).le⟩ ha hka).trans_eq ea
  · intro k hak hkb
    rcases le_total k (peak u) with h | h
    · exact ea.symm.trans_lt ((increasing u) ha ⟨(h0.trans hak).le,h⟩ hak)
    · exact eb.symm.trans_lt ((decreasing hu.le) h hb.le hkb)
  · intro k h
    exact ((decreasing hu.le) hb.le (hb.trans h).le h).trans_eq eb

private lemma warm {u k : ℝ} (h4 : 4 ≤ u) (hk : 0 < k) (hm : k ≤ peak u) :
    0 < shape u k := by
  have hz : 0 ≤ shape u 0 := by simp [shape]; linarith
  exact hz.trans_lt (increasing u ⟨le_rfl, hk.le.trans hm⟩ ⟨hk.le, hm⟩ hk)

/-- Necessary and sufficient for the two attracting branches separated
by a positive repeller. Both endpoints are excluded. -/
theorem bistable_iff (u : ℝ) : (∃ a b, Wells u a b) ↔ foldDrive < u ∧ u < 4 := by
  refine ⟨?_, fun h => build_wells h.1 h.2⟩
  rintro ⟨a,b,w⟩
  have hu : foldDrive < u := by
    by_contra! bad
    have h := w.grow ((a+b)/2) (by linarith [w.gap]) (by linarith [w.gap])
    have h0 : 0 < (a+b)/2 := by linarith [w.pos, w.gap]
    rcases bad.eq_or_lt with rfl | lt
    · rw [exact_fold.2.2.2] at h
      have : 0 < 2*((a+b)/2) + peak foldDrive := by linarith [exact_fold.2.2.1]
      exact h.not_ge (mul_nonpos_of_nonpos_of_nonneg
        (mul_nonpos_of_nonpos_of_nonneg (by norm_num) (sq_nonneg _)) this.le)
    · exact h.not_ge (below lt h0.le).le
  refine ⟨hu, ?_⟩
  by_contra! h4
  have hm := peak_pos hu.le
  let k := min a (peak u) / 2
  have hk : 0 < k := half_pos (lt_min w.pos hm)
  have ha : k < a := by unfold k; linarith [min_le_left a (peak u), w.pos]
  have hl : k ≤ peak u := by unfold k; linarith [min_le_right a (peak u)]
  exact (w.weak k hk ha).not_ge (warm h4 hk hl).le

/-- A smooth potential in the positive mobility representation. Its
numerical heights are specific to this choice of mobility. -/
def potential (u k : ℝ) : ℝ :=
  (20-5*u)*k^2 - ((17*u-14)/4)*k^4 + (34/5)*k^5

private lemma potential_deriv (u k : ℝ) :
    HasDerivAt (potential u) (-(k * shape u k)) k := by
  unfold potential shape
  convert (((hasDerivAt_pow 2 k).const_mul (20-5*u)).sub
    ((hasDerivAt_pow 4 k).const_mul ((17*u-14)/4))).add
    ((hasDerivAt_pow 5 k).const_mul (34/5)) using 1
  ring

/-- Exact descent direction of the original update. The denominator is
positive on the physical half-line. -/
theorem gradient_step {r k : ℝ} (hr : 0 < r) (hk : 0 ≤ k) (c η : ℝ) :
    0 < r * (20 + 7*k^2 + 17*k^3) ∧
    clrStepGww η r c k =
      k - η * deriv (potential (c*r)) k / (r * (20 + 7*k^2 + 17*k^3)) := by
  refine ⟨mul_pos hr (R_gww_den_pos hk), ?_⟩
  rw [clrStepGww, clrRateGww_poly_eq hr.ne' hk, (potential_deriv _ _).deriv]
  unfold shape
  ring

/-- Each minimum lies strictly below the separating peak. -/
theorem energy_barrier {u a b : ℝ} (w : Wells u a b) :
    StrictMonoOn (potential u) (Icc 0 a) ∧ StrictAntiOn (potential u) (Icc a b) ∧
    StrictMonoOn (potential u) (Ici b) ∧
    max (potential u 0) (potential u b) < potential u a := by
  have hc : Continuous (potential u) := by unfold potential; fun_prop
  have lo : StrictMonoOn (potential u) (Icc 0 a) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc _ _) hc.continuousOn
    rw [interior_Icc]
    intro k hk
    rw [(potential_deriv _ _).deriv]
    exact neg_pos.mpr (mul_neg_of_pos_of_neg hk.1 (w.weak k hk.1 hk.2))
  have mid : StrictAntiOn (potential u) (Icc a b) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc _ _) hc.continuousOn
    rw [interior_Icc]
    intro k hk
    rw [(potential_deriv _ _).deriv]
    exact neg_neg_of_pos (mul_pos (w.pos.trans hk.1) (w.grow k hk.1 hk.2))
  refine ⟨lo, mid, ?_, max_lt (lo (left_mem_Icc.mpr w.pos.le) (right_mem_Icc.mpr w.pos.le) w.pos)
    (mid (left_mem_Icc.mpr w.gap.le) (right_mem_Icc.mpr w.gap.le) w.gap)⟩
  apply strictMonoOn_of_deriv_pos (convex_Ici _) hc.continuousOn
  rw [interior_Ici]
  intro k hk
  rw [(potential_deriv _ _).deriv]
  exact neg_pos.mpr (mul_neg_of_pos_of_neg ((w.pos.trans w.gap).trans hk) (w.tail _ hk))

/-! ## Convergence of the actual Euler iterates -/

structure Stable (η r c : ℝ) : Prop where
  step : 0 < η
  size : 2*η ≤ r
  align : 0 ≤ c

variable {η r c a b x : ℝ}

private lemma Stable.coord (h : Stable η r c) : 0 < r := by linarith [h.step, h.size]

private lemma Stable.mono (h : Stable η r c) (hx : 0 ≤ x) (hb : x ≤ b) :
    clrStepGww η r c x ≤ clrStepGww η r c b :=
  (clrStepGww_nonneg_and_mono h.step h.coord h.size h.align).2.2 _ _ hx hb

private lemma Stable.fixed (h : Stable η r c) (hx : 0 ≤ x) (eq : x = 0 ∨ shape (c*r) x = 0) :
    clrStepGww η r c x = x := by
  rcases eq with rfl | e
  · exact clrStepGww_zero _ _ _
  rw [clrStepGww, clrRateGww_poly_eq h.coord.ne' hx, mul_assoc (17:ℝ) c r]
  unfold shape at e
  rw [e, mul_zero, zero_div, mul_zero, add_zero]

private lemma Stable.up (h : Stable η r c) (hx : 0 < x) (e : 0 < shape (c*r) x) :
    x < clrStepGww η r c x := by
  rw [clrStepGww, clrRateGww_poly_eq h.coord.ne' hx.le, mul_assoc (17:ℝ) c r]
  exact lt_add_of_pos_right _ (mul_pos h.step
    (div_pos (mul_pos hx e) (mul_pos h.coord (R_gww_den_pos hx.le))))

private lemma Stable.down (h : Stable η r c) (hx : 0 < x) (e : shape (c*r) x < 0) :
    clrStepGww η r c x < x := by
  rw [clrStepGww, clrRateGww_poly_eq h.coord.ne' hx.le, mul_assoc (17:ℝ) c r]
  exact add_lt_of_neg_right _ (mul_neg_of_pos_of_neg h.step
    (div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg hx e) (mul_pos h.coord (R_gww_den_pos hx.le))))

private lemma limit_fixed {L : ℝ} (hL : 0 ≤ L)
    (lim : Tendsto (clrTrajGww η r c x) atTop (𝓝 L)) : clrStepGww η r c L = L := by
  have hc : ContinuousAt (clrStepGww η r c) L := by
    have hd := (R_gww_den_pos hL).ne'
    unfold clrStepGww R_gww
    fun_prop (disch := assumption)
  exact tendsto_nhds_unique (hc.tendsto.comp lim) ((tendsto_add_atTop_iff_nat 1).mpr lim)

private lemma Stable.nonneg (h : Stable η r c) (hx : 0 ≤ x) (n : ℕ) :
    0 ≤ clrTrajGww η r c x n := by
  induction n with
  | zero => exact hx
  | succ n ih => exact (clrStepGww_nonneg_and_mono h.step h.coord h.size h.align).1 _ ih

private lemma descend (h : Stable η r c) (ha : 0 ≤ a) (fix : clrStepGww η r c a = a)
    (hx : a ≤ x) (neg : ∀ z, a < z → z ≤ x → shape (c*r) z < 0) :
    Tendsto (clrTrajGww η r c x) atTop (𝓝 a) := by
  let f := clrTrajGww η r c x
  have lower (n : ℕ) : a ≤ f n := by
    induction n with
    | zero => exact hx
    | succ n ih => exact fix.ge.trans (h.mono ha ih)
  have dec : Antitone f := by
    apply antitone_nat_of_succ_le
    intro n
    induction n with
    | zero =>
      change clrStepGww η r c x ≤ x
      rcases hx.eq_or_lt with e | gt
      · rw [← e, fix]
      exact (h.down (ha.trans_lt gt) (neg x gt le_rfl)).le
    | succ n ih => exact h.mono (ha.trans (lower (n+1))) ih
  have lim := tendsto_atTop_ciInf dec (show BddBelow (Set.range f) from
    ⟨a, by rintro _ ⟨n,rfl⟩; exact lower n⟩)
  have lo := ge_of_tendsto lim (Eventually.of_forall lower)
  have hi : (⨅ n, f n) ≤ x := le_of_tendsto lim (Eventually.of_forall (fun n => dec (Nat.zero_le n)))
  have eq : (⨅ n, f n) = a := by
    by_contra ne
    have lt := lo.lt_of_ne (Ne.symm ne)
    exact (h.down (ha.trans_lt lt) (neg _ lt hi)).ne (limit_fixed (ha.trans lo) lim)
  rwa [eq] at lim

private lemma ascend (h : Stable η r c) (hx : 0 < x) (hb : x ≤ b) (fix : clrStepGww η r c b = b)
    (pos : ∀ z, x ≤ z → z < b → 0 < shape (c*r) z) :
    Tendsto (clrTrajGww η r c x) atTop (𝓝 b) := by
  let f := clrTrajGww η r c x
  have upper (n : ℕ) : f n ≤ b := by
    induction n with
    | zero => exact hb
    | succ n ih => exact (h.mono (h.nonneg hx.le n) ih).trans fix.le
  have inc : Monotone f := by
    apply monotone_nat_of_le_succ
    intro n
    induction n with
    | zero =>
      change x ≤ clrStepGww η r c x
      rcases hb.eq_or_lt with e | lt
      · rw [e, fix]
      exact (h.up hx (pos x le_rfl lt)).le
    | succ n ih => exact h.mono (h.nonneg hx.le n) ih
  have lim := tendsto_atTop_ciSup inc (show BddAbove (Set.range f) from
    ⟨b, by rintro _ ⟨n,rfl⟩; exact upper n⟩)
  have hi := le_of_tendsto lim (Eventually.of_forall upper)
  have lo : x ≤ ⨆ n, f n := ge_of_tendsto lim (Eventually.of_forall (fun n => inc (Nat.zero_le n)))
  have eq : (⨆ n, f n) = b := by
    by_contra ne
    exact (h.up (hx.trans_le lo) (pos _ lo (hi.lt_of_ne ne))).ne
      (limit_fixed (hx.le.trans lo) lim).symm
  rwa [eq] at lim

/-- At fixed support the repeller separates the two exact basins. -/
theorem basins (h : Stable η r c) (w : Wells (c*r) a b) :
    (∀ k, 0 ≤ k → k < a → Tendsto (clrTrajGww η r c k) atTop (𝓝 0)) ∧
    (∀ n, clrTrajGww η r c a n = a) ∧
    ∀ k, a < k → Tendsto (clrTrajGww η r c k) atTop (𝓝 b) := by
  refine ⟨fun k hk hs => descend h le_rfl (clrStepGww_zero _ _ _) hk
    (fun z hz hzk => w.weak z hz (hzk.trans_lt hs)), ?_, ?_⟩
  · intro n
    induction n with
    | zero => rfl
    | succ n ih => rw [clrTrajGww, ih, h.fixed w.pos.le (Or.inr w.left)]
  intro k hk
  have hb := (w.pos.trans w.gap).le
  have fix := h.fixed hb (Or.inr w.right)
  rcases le_total k b with hs | hs
  · exact ascend h (w.pos.trans hk) hs fix (fun z hz => w.grow z (hk.trans_le hz))
  exact descend h hb fix hs (fun z hz _ => w.tail z hz)

/-- Withdrawal below the fold suffices to dissolve every nonnegative seed. -/
theorem below_fold (h : Stable η r c) (hu : c*r < foldDrive) (hx : 0 ≤ x) :
    Tendsto (clrTrajGww η r c x) atTop (𝓝 0) :=
  descend h le_rfl (clrStepGww_zero _ _ _) hx (fun _ hz _ => below hu hz.le)

/-- The fold itself attracts only from above. -/
theorem at_fold (h : Stable η r c) (hu : c*r = foldDrive) :
    (∀ k, 0 ≤ k → k < peak foldDrive → Tendsto (clrTrajGww η r c k) atTop (𝓝 0)) ∧
    ∀ k, peak foldDrive ≤ k → Tendsto (clrTrajGww η r c k) atTop (𝓝 (peak foldDrive)) := by
  have hp := exact_fold.2.2.1
  have neg (z : ℝ) (hz : 0 < z) (hne : z ≠ peak foldDrive) : shape (c*r) z < 0 := by
    rw [hu, exact_fold.2.2.2]
    exact mul_neg_of_neg_of_pos
      (mul_neg_of_neg_of_pos (by norm_num) (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))) (by linarith)
  have fix := h.fixed hp.le (Or.inr (by rw [hu, peak_value, fold_zero]))
  exact ⟨fun _ hk hs => descend h le_rfl (clrStepGww_zero _ _ _) hk
    (fun z hz hzk => neg z hz (hzk.trans_lt hs).ne),
    fun _ hk => descend h hp.le fix hk (fun z hz _ => neg z (hp.trans hz) hz.ne')⟩

/-- Even at equality every positive seed forms a bond. Exact zero never starts. -/
theorem formation (h : Stable η r c) (h4 : 4 ≤ c*r) :
    (∀ n, clrTrajGww η r c 0 n = 0) ∧
    ∃ y, peak (c*r) < y ∧ ∀ k, 0 < k → Tendsto (clrTrajGww η r c k) atTop (𝓝 y) := by
  have hu : foldDrive < c*r := by linarith [fold_range.2]
  obtain ⟨y, hy, ey⟩ := high_root hu
  have hp := ((peak_pos hu.le).trans hy).le
  have fix := h.fixed hp (Or.inr ey)
  refine ⟨clrTrajGww_zero _ _ _, y, hy, fun k hk => ?_⟩
  rcases le_total k y with hs | hs
  · apply ascend h hk hs fix
    intro z hz hzy
    rcases le_total z (peak (c*r)) with hm | hm
    · exact warm h4 (hk.trans_le hz) hm
    exact ey.symm.trans_lt (decreasing hu.le hm hy.le hzy)
  exact descend h hp fix hs (fun _ hz _ =>
    (decreasing hu.le hy.le (hy.trans hz).le hz).trans_eq ey)

/-- Exact duration test for a pause in support. Equality lands on the
repeller. A shorter pause that leaves strength above it permits recovery. -/
theorem pause_threshold (h : Stable η r c) (w : Wells (c*r) a b) (hx : 0 ≤ x) (n : ℕ) :
    let k := clrTrajGww η r 0 x n
    k = (1 - 2*η/r)^n * x ∧
    (Tendsto (clrTrajGww η r c k) atTop (𝓝 b) ↔ a < k) ∧
    (Tendsto (clrTrajGww η r c k) atTop (𝓝 0) ↔ k < a) := by
  have eq (i : ℕ) : clrTrajGww η r 0 x i = (1 - 2*η/r)^i * x := by
    induction i with
    | zero => simp [clrTrajGww]
    | succ i ih => rw [clrTrajGww, ih, clrStepGww, pow_succ]; ring
  let k := clrTrajGww η r 0 x n
  have hk : 0 ≤ k := Stable.nonneg ⟨h.step, h.size, le_rfl⟩ hx n
  obtain ⟨lo, mid, hi⟩ := basins h w
  have midlim : Tendsto (clrTrajGww η r c a) atTop (𝓝 a) := by
    simp_rw [show clrTrajGww η r c a = fun _ => a from funext mid]
    exact tendsto_const_nhds
  refine ⟨eq n, ⟨fun lim => ?_, hi k⟩, ⟨fun lim => ?_, lo k hk⟩⟩
  · rcases lt_trichotomy k a with lt | e | gt
    · exact False.elim ((w.pos.trans w.gap).ne (tendsto_nhds_unique (lo k hk lt) lim))
    · exact False.elim (w.gap.ne (tendsto_nhds_unique midlim (e ▸ lim : Tendsto (clrTrajGww η r c a) atTop (𝓝 b))))
    exact gt
  · rcases lt_trichotomy k a with lt | e | gt
    · exact lt
    · exact False.elim (w.pos.ne (tendsto_nhds_unique (e ▸ lim : Tendsto (clrTrajGww η r c a) atTop (𝓝 0)) midlim))
    exact False.elim ((w.pos.trans w.gap).ne (tendsto_nhds_unique lim (hi k gt)))

/-- Starting from the same weak seed, a finite pulse can write a lasting
difference under the same holding drive. After any finite hold a finite
withdrawal can reset it. None of the three drives is negative. -/
theorem memory_loop (h : Stable η r c) (w : Wells (c*r) a b) (hr : 4 ≤ r)
    (hx : 0 < x) (hs : x < a) :
    Tendsto (clrTrajGww η r c x) atTop (𝓝 0) ∧
    ∃ N : ℕ, let y := clrTrajGww η r 1 x N
             a < y ∧ Tendsto (clrTrajGww η r c y) atTop (𝓝 b) ∧
             ∀ t : ℕ, ∃ M : ℕ, let z := clrTrajGww η r 0 (clrTrajGww η r c y t) M
                               z < a ∧ Tendsto (clrTrajGww η r c z) atTop (𝓝 0) := by
  obtain ⟨hu,h4⟩ := (bistable_iff _).mp ⟨a,b,w⟩
  have ha : a < peak (c*r) := by
    by_contra! bad
    have := decreasing hu.le bad (bad.trans w.gap.le) w.gap
    linarith [w.left,w.right]
  have hp : peak (c*r) < peak (1*r) := by unfold peak; linarith
  obtain ⟨v,hv,grow⟩ := (formation (η := η) (r := r) (c := 1)
    ⟨h.step,h.size,zero_le_one⟩ (by linarith)).2
  obtain ⟨N,hN⟩ := ((tendsto_order.mp (grow x hx)).1 a (ha.trans (hp.trans hv))).exists
  obtain ⟨lo,_,hi⟩ := basins h w
  refine ⟨lo x hx.le hs, N, hN, hi _ hN, fun t => ?_⟩
  have hy := h.nonneg (w.pos.trans hN).le t
  have off : Stable η r 0 := ⟨h.step,h.size,le_rfl⟩
  have reset := below_fold off (by linarith [fold_range.1]) hy
  obtain ⟨M,hM⟩ := ((tendsto_order.mp reset).2 a w.pos).exists
  exact ⟨M,hM,lo _ (off.nonneg hy M) hM⟩

/-! ## Scope of the mechanism -/

/-- The exact SU(2) character law has strictly negative drift throughout
the rational model's bistable window, including at its upper equilibrium.
Multiplying by positive alignment restores the same physical time scale. -/
theorem character_obstruction (h : Stable η r c) (w : Wells (c*r) a b) :
    (∀ k, 0 < k → cliffordCLR_SU2 (η*c) (1/(c*r)) k < 0) ∧
    (∀ k, a < k → k < b → k < clrStepGww η r c k) ∧ clrStepGww η r c b = b := by
  obtain ⟨hu,h4⟩ := (bistable_iff _).mp ⟨a,b,w⟩
  have hp : 0 < c*r := by linarith [fold_range.1]
  have hc : 0 < c := pos_of_mul_pos_left hp h.coord.le
  exact ⟨fun _ hk => cliffordCLR_SU2_neg_of_le_four (mul_pos h.step hc) hp h4.le hk,
    fun _ ha hb => h.up (w.pos.trans ha) (w.grow _ ha hb),
    h.fixed (w.pos.trans w.gap).le (Or.inr w.right)⟩

/-- At effective coordination four the two directions are opposite
on an explicit open interval of positive strengths. -/
theorem critical_split (h : Stable η r c) (hu : c*r = 4) (hx : 0 < x) (hs : x < 27/17) :
    x < clrStepGww η r c x ∧ cliffordCLR_SU2 (η*c) (1/(c*r)) x < 0 := by
  have hp : 0 < c*r := by linarith
  have hc := pos_of_mul_pos_left hp h.coord.le
  refine ⟨h.up hx ?_, cliffordCLR_SU2_neg_of_le_four (mul_pos h.step hc) hp hu.le hx⟩
  rw [hu, show shape 4 x = x^2*(54-34*x) by unfold shape; ring]
  exact mul_pos (sq_pos_of_pos hx) (by linarith)

open Foundation.Rung0.AutonomousReinforcement Foundation.Rung0.ReinforcementGeometry
open Foundation.Rung0.SpineOrganismBridge

/-- The signed autonomous step uses the very same potential at the drive
read off from the reciprocal unit pair's mother energy, then caps at one.
The convergence proofs above concern the uncapped map with constant drive. -/
theorem signed_mother_step (p : Params) (s : State) (hr : 0 < p.r) (hs : 0 ≤ s.bond) :
    (update cos p s).bond = min 1 (s.bond -
      deriv (potential (-pairEnergy s.phase 1 * p.r)) s.bond /
        (p.r * (20 + 7*s.bond^2 + 17*s.bond^3))) := by
  have law : -pairEnergy s.phase 1 = cos s.phase := by
    unfold pairEnergy
    dsimp only
    rw [MotherSpine.motherEnergy_u1_eq_cartesianEnergy, cartesianEnergy_pairBond]
    change -(-((starRingEnd ℂ) 1 * (((1:ℝ):ℂ) * phasor s.phase)).re) = _
    simp [phasor, Complex.exp_ofReal_mul_I_re]
  simp only [update, law, (gradient_step hr hs (cos s.phase) 1).2, one_mul]

/-- A sharp failure of immunity. At exact anti-phase and zero detuning the
phase remains opposed for arbitrary feedback. Every signed step removes
more than leakage alone, even from the cap, and the stored bond vanishes
in the limit while remaining positive at every finite time. -/
theorem sustained_opposition {p : Params} {s : State} (hr : 6 < p.r) (hd : p.Δ = 0)
    (hs : s.bond ∈ Ioc (0:ℝ) 1) (ha : s.phase = π) :
    (∀ n, (signedRun p s n).phase = π ∧ 0 < (signedRun p s n).bond ∧
      (signedRun p s (n+1)).bond < survivor p.r (signedRun p s n).bond) ∧
    Tendsto (fun n => (signedRun p s n).bond) atTop (𝓝 0) := by
  have phase (n : ℕ) : (signedRun p s n).phase = π := by
    induction n with
    | zero => exact ha
    | succ n ih => simp [signedRun, update, PacemakerCycle.adlerField, hd, ih]
  have bounds (n : ℕ) := ((fitted_trajectories hr hs).1 n).2
  have loss (n : ℕ) : (signedRun p s (n+1)).bond < survivor p.r (signedRun p s n).bond := by
    obtain ⟨lt, eq, _⟩ := (positive_totals hr (bounds n)).2.2 (by rw [phase, cos_pi]; norm_num)
    exact lt.trans_eq eq
  have pr : 0 < p.r := by linarith
  have hq : 0 ≤ 1 - 2/p.r := sub_nonneg.mpr ((div_le_one pr).mpr (by linarith))
  have hlt : 1 - 2/p.r < 1 := sub_lt_self _ (by positivity)
  have ub (n : ℕ) : (signedRun p s n).bond ≤ (1 - 2/p.r)^n * s.bond := by
    induction n with
    | zero => simp [signedRun]
    | succ n ih =>
      rw [pow_succ', mul_assoc]
      exact (loss n).le.trans (mul_le_mul_of_nonneg_left ih hq)
  refine ⟨fun n => ⟨phase n, (bounds n).1, loss n⟩, ?_⟩
  apply squeeze_zero (fun n => (bounds n).1.le) ub
  simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hq hlt).mul_const s.bond

/-! ## When is additional state necessary? -/

/-- A deterministic scalar rule exists exactly when histories agreeing on
current strength and input agree on the next strength. This is an information
criterion only. It promises neither regularity nor a gradient representation. -/
theorem scalar_rule_iff {H : Type*} (strength input next : H → ℝ) :
    (∃ F : ℝ → ℝ → ℝ, ∀ i, F (strength i) (input i) = next i) ↔
    ∀ i j, strength i = strength j → input i = input j → next i = next j := by
  classical
  constructor
  · rintro ⟨F,fit⟩ i j hk hc
    rw [← fit i, ← fit j, hk, hc]
  intro same
  let agrees := fun k u i => strength i = k ∧ input i = u
  let F := fun k u => if h : ∃ i, agrees k u i then next (Classical.choose h) else 0
  refine ⟨F, fun i => ?_⟩
  have h : ∃ j, agrees (strength i) (input i) j := ⟨i,rfl,rfl⟩
  simp only [F, dif_pos h]
  exact same _ _ (Classical.choose_spec h).1 (Classical.choose_spec h).2

/-- One possible extension. The second coordinate averages past inputs.
At weight one it is just a single sample of delay, with no slow relaxation. -/
def delayed (η r weight input : ℝ) (v : ℝ × ℝ) : ℝ × ℝ :=
  (clrStepGww η r v.2 v.1, (1-weight)*v.2 + weight*input)

/-- The two first samples are zero and one, from identical initial states.
At the next sample the visible strengths and inputs match exactly, yet
the outputs split. The strict step bound prevents the shared seed vanishing.
This supplies a witness of sufficiency, not a physical choice of extra state. -/
theorem delayed_split {weight : ℝ} (hη : 0 < η) (hr : 2*η < r)
    (hw : weight ∈ Ioc (0:ℝ) 1) (hx : 0 < x) (u : ℝ) :
    let v := fun i => delayed η r weight i (x,0)
    let y := fun i => (delayed η r weight u (v i)).1
    (v 0).1 = (v 1).1 ∧ (v 1).2 ∈ Ioc (0:ℝ) 1 ∧
    y 1 - y 0 = η * weight * R_gww (v 0).1 ∧ y 0 < y 1 ∧
    ¬ ∃ F : ℝ → ℝ → ℝ, ∀ i, F (v i).1 u = y i := by
  intro v y
  have eq : (v 0).1 = (v 1).1 := rfl
  have hp : 0 < r := by linarith
  have hk : 0 < (v 0).1 := by
    change 0 < clrStepGww η r 0 x
    rw [show clrStepGww η r 0 x = (1-2*η/r)*x by unfold clrStepGww; ring]
    exact mul_pos (sub_pos.mpr ((div_lt_one hp).mpr hr)) hx
  have diff : y 1 - y 0 = η * weight * R_gww (v 0).1 := by
    simp only [y, v, delayed, clrStepGww]
    ring
  have lt : y 0 < y 1 := sub_pos.mp (diff.symm ▸
    (mul_pos (mul_pos hη hw.1) ((R_gww_bounds hk.le).2.2 hk)) :
      0 < y 1 - y 0)
  refine ⟨eq, by simpa [v, delayed] using hw, diff, lt, fun fit => ?_⟩
  exact lt.ne ((scalar_rule_iff (fun i => (v i).1) (fun _ => u) y).mp fit 0 1 eq rfl)

/-- A unit-strength example entirely inside the unit cap. One missed sample
recovers, two missed samples erase, under exactly the same restored drive.
The bounding interval is invariant throughout recovery or decay. -/
theorem missed_samples :
    ∃ a b, Wells ((8/25)*10) a b ∧ 16/25 < a ∧ a < 4/5 ∧ 4/5 < b ∧ b < 1 ∧
      (∀ k ∈ Icc (0:ℝ) 1, ∀ n, clrTrajGww 1 10 (8/25) k n ∈ Icc (0:ℝ) 1) ∧
      Tendsto (clrTrajGww 1 10 (8/25) (clrTrajGww 1 10 0 1 1)) atTop (𝓝 b) ∧
      Tendsto (clrTrajGww 1 10 (8/25) (clrTrajGww 1 10 0 1 2)) atTop (𝓝 0) := by
  let u : ℝ := (8/25)*10
  have h : Stable 1 10 (8/25) := ⟨by norm_num,by norm_num,by norm_num⟩
  obtain ⟨a,b,w⟩ := (bistable_iff u).mpr
    ⟨exact_fold.1.2.trans (by norm_num [u]), by norm_num [u]⟩
  have mid : 0 < shape u (4/5) := by norm_num [shape,u]
  have lo : shape u (16/25) < 0 := by norm_num [shape,u]
  have hi : shape u 1 < 0 := by norm_num [shape,u]
  have ha : a < 4/5 := by
    rcases lt_trichotomy a (4/5) with lt | e | gt
    · exact lt
    · exact False.elim (mid.ne (by rw [← e, w.left]))
    exact False.elim (mid.not_ge (w.weak _ (by norm_num) gt).le)
  have hb : 4/5 < b := by
    rcases lt_trichotomy b (4/5) with lt | e | gt
    · exact False.elim (mid.not_ge (w.tail _ lt).le)
    · exact False.elim (mid.ne (by rw [← e, w.right]))
    exact gt
  have small : 16/25 < a := by
    by_contra! bad
    rcases bad.eq_or_lt with e | lt
    · exact lo.ne (e ▸ w.left)
    exact lo.not_ge (w.grow _ lt (by linarith)).le
  have big : b < 1 := by
    by_contra! bad
    rcases bad.eq_or_lt with e | lt
    · exact hi.ne (e.symm ▸ w.right)
    exact hi.not_ge (w.grow _ (by linarith) lt).le
  refine ⟨a,b,w,small,ha,hb,big,?_,?_,?_⟩
  · intro k hk n
    refine ⟨h.nonneg hk.1 n, ?_⟩
    induction n with
    | zero => exact hk.2
    | succ n ih => exact (h.mono (h.nonneg hk.1 n) ih).trans (h.down zero_lt_one hi).le
  · apply (pause_threshold h w zero_le_one 1).2.1.mpr
    rw [(pause_threshold h w zero_le_one 1).1]
    linarith
  · apply (pause_threshold h w zero_le_one 2).2.2.mpr
    rw [(pause_threshold h w zero_le_one 2).1]
    norm_num
    exact small

end

def node_exact_fold : NodeMeta :=
  { decl := ``exact_fold, rung := 0, kind := .proven, root := .mathematics,
    title := "The lower transition is a unique algebraic fold with a double positive root",
    paper := "LivingBondHysteresis.lean" }

def node_bistable_iff : NodeMeta :=
  { decl := ``bistable_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The rational response has two positive roots separated by growth exactly between the fold and four",
    paper := "LivingBondHysteresis.lean" }

def node_gradient_step : NodeMeta :=
  { decl := ``gradient_step, rung := 0, kind := .proven, root := .mathematics,
    title := "The uncapped living update follows a polynomial potential with positive mobility",
    paper := "LivingBondHysteresis.lean" }

def node_energy_barrier : NodeMeta :=
  { decl := ``energy_barrier, rung := 0, kind := .proven, root := .mathematics,
    title := "The repelling bond strength lies strictly higher in potential than both stable strengths",
    paper := "LivingBondHysteresis.lean" }

def node_basins : NodeMeta :=
  { decl := ``basins, rung := 0, kind := .proven, root := .mathematics,
    title := "The unstable positive equilibrium separates the exact basins of the living Euler map",
    paper := "LivingBondHysteresis.lean" }

def node_below_fold : NodeMeta :=
  { decl := ``below_fold, rung := 0, kind := .proven, root := .mathematics,
    title := "Below the fold every nonnegative bond fades at fixed nonnegative support",
    paper := "LivingBondHysteresis.lean" }

def node_at_fold : NodeMeta :=
  { decl := ``at_fold, rung := 0, kind := .proven, root := .mathematics,
    title := "At the fold the double root attracts from above while weaker bonds fade",
    paper := "LivingBondHysteresis.lean" }

def node_formation : NodeMeta :=
  { decl := ``formation, rung := 0, kind := .proven, root := .mathematics,
    title := "At and above four every positive seed forms a bond while zero remains zero",
    paper := "LivingBondHysteresis.lean" }

def node_pause_threshold : NodeMeta :=
  { decl := ``pause_threshold, rung := 0, kind := .proven, root := .mathematics,
    title := "The strength left by a pause exactly determines recovery or loss under restored support",
    paper := "LivingBondHysteresis.lean" }

def node_memory_loop : NodeMeta :=
  { decl := ``memory_loop, rung := 0, kind := .proven, root := .mathematics,
    title := "A finite pulse writes and a finite withdrawal resets memory at a common holding input",
    paper := "LivingBondHysteresis.lean" }

def node_character_obstruction : NodeMeta :=
  { decl := ``character_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "The exact SU(2) character has negative drift across the rational bistability window",
    paper := "LivingBondHysteresis.lean" }

def node_critical_split : NodeMeta :=
  { decl := ``critical_split, rung := 0, kind := .proven, root := .mathematics,
    title := "At four the rational and exact SU(2) drifts point in opposite directions for small positive bonds",
    paper := "LivingBondHysteresis.lean" }

def node_signed_mother_step : NodeMeta :=
  { decl := ``signed_mother_step, rung := 0, kind := .proven, root := .mathematics,
    title := "The signed autonomous step reads its potential drive from the reciprocal pair mother energy",
    paper := "LivingBondHysteresis.lean" }

def node_sustained_opposition : NodeMeta :=
  { decl := ``sustained_opposition, rung := 0, kind := .proven, root := .mathematics,
    title := "Persistent opposition at zero detuning erodes the signed bond faster than leakage alone",
    paper := "LivingBondHysteresis.lean" }

def node_scalar_rule_iff : NodeMeta :=
  { decl := ``scalar_rule_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A scalar update exists precisely when equal strength and input determine equal next strength",
    paper := "LivingBondHysteresis.lean" }

def node_delayed_split : NodeMeta :=
  { decl := ``delayed_split, rung := 0, kind := .proven, root := .mathematics,
    title := "One delayed sample separates histories with identical visible strength and current input",
    paper := "LivingBondHysteresis.lean" }

def node_missed_samples : NodeMeta :=
  { decl := ``missed_samples, rung := 0, kind := .proven, root := .mathematics,
    title := "A unit bond recovers after one missed sample and fades after two under identical restored support",
    paper := "LivingBondHysteresis.lean" }

end Foundation.Rung0.LivingBondHysteresis
