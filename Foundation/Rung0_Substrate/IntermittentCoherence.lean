import Foundation.Rung0_Substrate.TwoHopChannelIsolation

/-!
# Intermittent drive in the discrete living CLR law

All results use the existing rational bistable_n3 update. Alignment is an
external nonnegative schedule, and the bond evolves even during a complete
interruption. Ignition means a first passage to at least 4/5. It need not
persist. Retention concerns a scalar bond, with no claim about recall,
a continuous-time limit, or how a runtime generates its schedule.
-/

namespace Foundation.Rung0.IntermittentCoherence

open Foundation.Meta Foundation.Rung0.CrystallizedL2WitnessLattice Foundation.Rung0.TwoHop
open Filter Topology

noncomputable section

variable {η r seed : ℝ} {c : ℕ → ℝ} {cap : Option ℝ}

/-- Conservative multiplier before ignition. It can be below one or even zero. -/
def gain (η r a : ℝ) : ℝ := 1 - 2 * η / r + η * a / 2

private lemma decay_bounds (hη : 0 < η) (hr : 2 * η ≤ r) :
    0 ≤ 1 - 2 * η / r ∧ 1 - 2 * η / r < 1 := by
  have h : 0 < r := by linarith
  exact ⟨sub_nonneg.mpr ((div_le_one h).mpr hr), sub_lt_self _ (by positivity)⟩

private lemma gain_lower (hη : 0 < η) {a k : ℝ} (ha : 0 ≤ a)
    (hk : 0 ≤ k) (hb : k ≤ 4 / 5) :
    gain η r a * k ≤ clrStepGww η r a k := by
  have hR : k / 2 ≤ R_gww k := by
    unfold R_gww
    rw [div_le_div_iff₀ (by norm_num : (0 : ℝ) < 2) (R_gww_den_pos hk)]
    linarith [mul_nonneg (pow_nonneg hk 3) (show 0 ≤ 27 - 17 * k by linarith)]
  calc
    _ = k + η * (a * (k / 2) - 2 * k / r) := by unfold gain; ring
    _ ≤ clrStepGww η r a k := by
      unfold clrStepGww
      gcongr

/-- A finite certificate using only the observed prefix. A cap exactly at
the target suffices. The product need only reach the target once. -/
theorem ignition_by (hη : 0 < η) (hr : 2 * η ≤ r) (hs : 0 < seed)
    (hb : ∀ b ∈ cap, 4 / 5 ≤ b) (n : ℕ) (hc : ∀ t < n, 0 ≤ c t)
    (hbudget : 4 / 5 ≤ (∏ t ∈ Finset.range n, gain η r (c t)) * seed) :
    ∃ t ≤ n, 4 / 5 ≤ trajectory η r c cap seed t := by
  by_contra! h
  have lower (i : ℕ) (hi : i ≤ n) :
      0 ≤ trajectory η r c cap seed i ∧
      (∏ t ∈ Finset.range i, gain η r (c t)) * seed ≤ trajectory η r c cap seed i := by
    induction i with
    | zero => simpa [trajectory] using hs.le
    | succ i ih =>
      have hil := Nat.le_of_succ_le hi
      obtain ⟨hk, hp⟩ := ih hil
      have ha := hc i hi
      have hg : 0 ≤ gain η r (c i) :=
        add_nonneg (decay_bounds hη hr).1 (by positivity)
      have step := gain_lower (r := r) hη ha hk (h i hil).le
      have raw := (mul_le_mul_of_nonneg_left hp hg).trans step
      have hnext := h (i+1) hi
      rw [trajectory] at hnext
      rw [trajectory, Finset.prod_range_succ, mul_comm _ (gain _ _ _), mul_assoc]
      have hn := (mul_nonneg hg hk).trans step
      cases cap with
      | none => exact ⟨hn, raw⟩
      | some b =>
        have hcap := hb b rfl
        have hlt := (min_lt_iff.mp hnext).resolve_left (not_lt.mpr hcap)
        exact ⟨le_min (by linarith) hn, le_min (raw.trans (hlt.le.trans hcap)) raw⟩
  exact (h n le_rfl).not_ge (hbudget.trans (lower n le_rfl).2)

/-- Each disjoint block can contain losses. Any block count N with
g^N * seed ≥ 4/5 gives a deadline of width * N steps. -/
theorem block_ignition (hη : 0 < η) (hr : 2 * η ≤ r) (hs : 0 < seed)
    (hb : ∀ b ∈ cap, 4 / 5 ≤ b) (hc : ∀ t, 0 ≤ c t)
    {width : ℕ} {g : ℝ} (hg : 1 < g)
    (hblock : ∀ j : ℕ, g ≤ ∏ i ∈ Finset.range width, gain η r (c (width * j + i))) :
    (∃ N : ℕ, 4 / 5 ≤ g ^ N * seed) ∧
    ∀ N : ℕ, 4 / 5 ≤ g ^ N * seed →
      ∃ t ≤ width * N, 4 / 5 ≤ trajectory η r c cap seed t := by
  constructor
  · obtain ⟨N, hN⟩ := pow_unbounded_of_one_lt ((4/5) / seed) hg
    exact ⟨N, ((div_lt_iff₀ hs).mp hN).le⟩
  intro N hN
  apply ignition_by hη hr hs hb _ (fun t _ => hc t)
  apply hN.trans
  apply mul_le_mul_of_nonneg_right _ hs.le
  clear hN
  have hg0 : 0 ≤ g := by linarith
  induction N with
  | zero => simp
  | succ j ih =>
    rw [pow_succ, Nat.mul_succ, Finset.prod_range_add]
    exact mul_le_mul ih (hblock j) hg0 ((pow_nonneg hg0 j).trans ih)

/-- Repeat the two drives in the indicated order. -/
def alternating (a b : ℝ) (t : ℕ) : ℝ := if t % 2 = 0 then a else b

private lemma pair_sum (a b : ℝ) (t : ℕ) :
    alternating a b t + alternating a b (t+1) = a+b := by
  unfold alternating
  split_ifs <;> first | ring1 | omega

private lemma pulse_decay (hs : 0 ≤ seed) (t : ℕ) :
    0 ≤ trajectory 4 10 (alternating 0 1) none seed t ∧
    trajectory 4 10 (alternating 0 1) none seed t ≤ (4/5 : ℝ) ^ t * seed := by
  have off (k : ℝ) : clrStepGww 4 10 0 k = k / 5 := by unfold clrStepGww; ring
  have on (k : ℝ) (hk : 0 ≤ k) :
      0 ≤ clrStepGww 4 10 1 k ∧ clrStepGww 4 10 1 k ≤ 43 / 15 * k := by
    unfold clrStepGww
    constructor
    · linarith [(R_gww_bounds hk).1]
    · linarith [R_gww_le_two_thirds hk]
  induction t using Nat.twoStepInduction with
  | zero => simpa [trajectory] using hs
  | one =>
    norm_num [trajectory, capped, alternating, off]
    constructor <;> linarith
  | more t ih _ =>
    let k := trajectory 4 10 (alternating 0 1) none seed t
    have hk : 0 ≤ k := ih.1
    have bound : (43 / 75 : ℝ) * k ≤ (4/5 : ℝ) ^ (t+2) * seed := by
      rw [pow_add]
      have hu : k ≤ (4/5 : ℝ) ^ t * seed := ih.2
      linarith
    rw [trajectory, trajectory]
    simp only [capped]
    by_cases he : t % 2 = 0
    · rw [show alternating 0 1 t = 0 by simp [alternating, he],
          show alternating 0 1 (t+1) = 1 by simp [alternating, show (t+1)%2 ≠ 0 by omega],
          off]
      obtain ⟨hp, hu⟩ := on (k / 5) (by positivity)
      exact ⟨hp, hu.trans (by linarith)⟩
    · rw [show alternating 0 1 t = 1 by simp [alternating, he],
          show alternating 0 1 (t+1) = 0 by simp [alternating, show (t+1)%2 = 0 by omega],
          off]
      obtain ⟨hp, hu⟩ := on k hk
      exact ⟨div_nonneg hp (by norm_num), (div_le_iff₀ (by norm_num : (0:ℝ) < 5)).mpr
        (hu.trans (by linarith))⟩

private lemma pulse_limit (hs : 0 ≤ seed) :
    Tendsto (trajectory 4 10 (alternating 0 1) none seed) atTop (𝓝 0) := by
  apply squeeze_zero (fun t => (pulse_decay hs t).1) (fun t => (pulse_decay hs t).2)
  simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : (0:ℝ) ≤ 4/5) (by norm_num)).mul_const seed

private lemma alternating_ignition (hη : 0 < η) (hr : 2 * η ≤ r) (hs : 0 < seed)
    (hb : ∀ b ∈ cap, 4 / 5 ≤ b) {a b : ℝ} (ha : 0 ≤ a) (hb' : 0 ≤ b)
    (hg : 1 < gain η r a * gain η r b) :
    ∃ t, 4 / 5 ≤ trajectory η r (alternating a b) cap seed t := by
  have h := block_ignition (width := 2) (c := alternating a b) hη hr hs hb
    (fun t => by unfold alternating; split <;> assumption) hg (by
      intro j
      simp [Finset.prod_range_succ, alternating])
  obtain ⟨N, hN⟩ := h.1
  obtain ⟨t, _, ht⟩ := h.2 N hN
  exact ⟨t, ht⟩

/-- Complete gaps can also be compatible with ignition. This is the same
zero-first cycle as in the decay example with a smaller Euler step.
The block lower bound is 0.8 × 1.3 = 1.04. -/
theorem full_gap_ignition (hs : 0 < seed) (hb : ∀ b ∈ cap, 4 / 5 ≤ b) :
    ∃ t, 4 / 5 ≤ trajectory 1 10 (alternating 0 1) cap seed t := by
  apply alternating_ignition (by norm_num) (by norm_num) hs hb (by norm_num) (by norm_num)
  norm_num [gain]

/-- Same sum on *every* adjacent pair, same seed and step size. The milder
cycle crosses even though its low drive is subcritical. The deeper cycle
stays below threshold forever and tends to zero. -/
theorem equal_mean_separation (hs : 0 < seed) (hb : seed < 4 / 5) :
    (∀ t, alternating (1/4) (3/4) t + alternating (1/4) (3/4) (t+1) =
      alternating 0 1 t + alternating 0 1 (t+1)) ∧
    (∃ t, 4 / 5 ≤ trajectory 4 10 (alternating (1/4) (3/4)) none seed t) ∧
    (∀ t, trajectory 4 10 (alternating 0 1) none seed t < 4 / 5) ∧
    Tendsto (trajectory 4 10 (alternating 0 1) none seed) atTop (𝓝 0) := by
  refine ⟨fun t => by rw [pair_sum, pair_sum]; norm_num, ?_, ?_, ?_⟩
  · apply alternating_ignition (by norm_num) (by norm_num) hs (by simp)
      (by norm_num) (by norm_num)
    norm_num [gain]
  · intro t
    have hp : (4/5 : ℝ) ^ t ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    exact lt_of_le_of_lt (pulse_decay hs.le t).2 (by nlinarith)
  · exact pulse_limit hs.le

/-- Reversing the very same pulses suffices to change first passage.
The high-first run crosses immediately and then also decays to zero. -/
theorem pulse_order :
    (∀ t, alternating 1 0 t = alternating 0 1 (t+1)) ∧
    (∀ t, trajectory 4 10 (alternating 0 1) none (1/2) t < 4 / 5) ∧
    4 / 5 < trajectory 4 10 (alternating 1 0) none (1/2) 1 ∧
    Tendsto (trajectory 4 10 (alternating 1 0) none (1/2)) atTop (𝓝 0) := by
  have shift (a b : ℝ) (t : ℕ) : alternating a b t = alternating b a (t+1) := by
    unfold alternating
    split_ifs <;> first | rfl | omega
  let x := trajectory 4 10 (alternating 1 0) none (1/2)
  have high : 4 / 5 < x 1 := by
    norm_num [x, trajectory, capped, alternating, clrStepGww, R_gww]
  refine ⟨shift 1 0, (equal_mean_separation (seed := 1/2) (by norm_num)
    (by norm_num)).2.2.1, high, ?_⟩
  have tail (t : ℕ) : x (t+1) = trajectory 4 10 (alternating 0 1) none (x 1) t := by
    induction t with
    | zero => rfl
    | succ t ih =>
      change clrStepGww 4 10 (alternating 1 0 (t+1)) (x (t+1)) =
        clrStepGww 4 10 (alternating 0 1 t) _
      rw [ih, shift 0 1 t]
  apply (tendsto_add_atTop_iff_nat 1).mp
  change Tendsto (fun t => x (t+1)) atTop (𝓝 0)
  rw [funext tail]
  exact pulse_limit (by linarith : 0 ≤ x 1)

/-- From any strength at the start of a gap, complete withdrawal realizes
the worst case among all nonnegative drives. A cap above the starting
strength cannot lower this bound. -/
theorem interruption_bound (hη : 0 < η) (hr : 2 * η ≤ r) (hs : 0 ≤ seed)
    (hb : ∀ b ∈ cap, seed ≤ b) (n : ℕ) :
    trajectory η r (fun _ => 0) cap seed n = (1 - 2 * η / r) ^ n * seed ∧
    ∀ d : ℕ → ℝ, (∀ i < n, 0 ≤ d i) →
      (1 - 2 * η / r) ^ n * seed ≤ trajectory η r d cap seed n := by
  let q := 1 - 2 * η / r
  obtain ⟨hq, hlt⟩ := decay_bounds hη hr
  have step (a k : ℝ) : clrStepGww η r a k = q * k + η * a * R_gww k := by
    unfold q clrStepGww
    ring
  induction n with
  | zero => simp [trajectory]
  | succ n ih =>
    have hmax : q ^ (n+1) * seed ≤ seed :=
      mul_le_of_le_one_left hs (pow_le_one₀ hq hlt.le)
    have unclip : capped cap (q ^ (n+1) * seed) = q ^ (n+1) * seed := by
      cases cap with
      | none => rfl
      | some b => exact min_eq_right (hmax.trans (hb b rfl))
    constructor
    · rw [trajectory, ih.1, step, mul_zero, zero_mul, add_zero, ← mul_assoc, ← pow_succ']
      exact unclip
    intro d hd
    have prev := ih.2 d (fun i hi => hd i (by omega))
    have hk := (mul_nonneg (pow_nonneg hq n) hs).trans prev
    have raw : q ^ (n+1) * seed ≤ clrStepGww η r (d n) (trajectory η r d cap seed n) := by
      rw [step, pow_succ', mul_assoc]
      exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_left prev hq)
        (mul_nonneg (mul_nonneg hη.le (hd n (by omega))) (R_gww_bounds hk).1)
    rw [trajectory]
    cases cap with
    | none => exact raw
    | some b => exact le_min (hmax.trans (hb b rfl)) raw

/-- There is a last safe length N for any positive retention level at
or below the initial strength. Equality with the level is safe. The next
step fails under complete withdrawal, including when N = 0. -/
theorem last_safe_gap (hη : 0 < η) (hr : 2 * η ≤ r) {level : ℝ}
    (hl : 0 < level) (hs : level ≤ seed) (hb : ∀ b ∈ cap, seed ≤ b) :
    ∃ N : ℕ,
      (∀ n : ℕ, n ≤ N ↔ level ≤ (1 - 2 * η / r) ^ n * seed) ∧
      (∀ d : ℕ → ℝ, (∀ i < N, 0 ≤ d i) →
        ∀ n ≤ N, level ≤ trajectory η r d cap seed n) ∧
      trajectory η r (fun _ => 0) cap seed (N+1) < level := by
  classical
  have hp := hl.trans_le hs
  obtain ⟨hq, hlt⟩ := decay_bounds hη hr
  have hex : ∃ n : ℕ, (1 - 2 * η / r) ^ n * seed < level := by
    obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one (div_pos hl hp) hlt
    exact ⟨n, (lt_div_iff₀ hp).mp hn⟩
  have first := Nat.find_spec hex
  have pos : 0 < Nat.find hex := by
    by_contra! h
    rw [Nat.eq_zero_of_le_zero h, pow_zero, one_mul] at first
    exact hs.not_gt first
  have safe (n : ℕ) : n ≤ Nat.find hex - 1 ↔ level ≤ (1 - 2 * η / r) ^ n * seed := by
    constructor
    · intro hn
      exact not_lt.mp (Nat.find_min hex (by omega : n < Nat.find hex))
    · intro hn
      by_contra! h
      have hu := mul_le_mul_of_nonneg_right
        (pow_le_pow_of_le_one hq hlt.le (by omega : Nat.find hex ≤ n)) hp.le
      exact first.not_ge (hn.trans hu)
  refine ⟨Nat.find hex - 1, safe, ?_, ?_⟩
  · intro d hd n hn
    exact ((safe n).mp hn).trans ((interruption_bound hη hr hp.le hb n).2 d
      (fun i hi => hd i (hi.trans_le hn)))
  · rw [Nat.sub_add_cancel pos, (interruption_bound hη hr hp.le hb _).1]
    exact first

end

def node_ignition_by : NodeMeta :=
  { decl := ``ignition_by, rung := 0, kind := .proven, root := .mathematics,
    title := "A finite product of pre-ignition gains certifies passage by a given deadline under nonnegative drive",
    paper := "IntermittentCoherence.lean" }

def node_block_ignition : NodeMeta :=
  { decl := ``block_ignition, rung := 0, kind := .proven, root := .mathematics,
    title := "Uniform net gain per block gives a finite ignition deadline despite intermittent losses",
    paper := "IntermittentCoherence.lean" }

def node_full_gap_ignition : NodeMeta :=
  { decl := ``full_gap_ignition, rung := 0, kind := .proven, root := .mathematics,
    title := "Alternating zero and full drive from a positive seed reaches four fifths at step size one and coordination ten",
    paper := "IntermittentCoherence.lean" }

def node_equal_mean_separation : NodeMeta :=
  { decl := ``equal_mean_separation, rung := 0, kind := .proven, root := .mathematics,
    title := "Equal support on every adjacent pair permits ignition or decay from the same subthreshold seed",
    paper := "IntermittentCoherence.lean" }

def node_pulse_order : NodeMeta :=
  { decl := ``pulse_order, rung := 0, kind := .proven, root := .mathematics,
    title := "Reversing the same alternating pulses can cause a transient threshold crossing followed by decay",
    paper := "IntermittentCoherence.lean" }

def node_interruption_bound : NodeMeta :=
  { decl := ``interruption_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Zero drive attains the sharp geometric lower bound for nonnegative interruptions",
    paper := "IntermittentCoherence.lean" }

def node_last_safe_gap : NodeMeta :=
  { decl := ``last_safe_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "A positive retention level determines an exact last safe interruption length with failure one step later under zero drive",
    paper := "IntermittentCoherence.lean" }

end Foundation.Rung0.IntermittentCoherence
