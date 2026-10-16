/-
Rung 0 (mathematics, used by the organism's controller) — THE L1 LAW: HOW WELL A STIMULUS MATCHES A MEMORY OF n EXAMPLES.

The nursery organism stores a memory's stimulus as the normalized sum `c = Σ u_i / |Σ u_i|` of n unit observations
`u_i` (`unit_obs`: masked phasors). Two observations of the same stimulus overlap on average `ρ = f R²` (f the fraction of
sites both see, R the mean resultant length of the phase noise). The canon's L1 law gives the expected match of a FRESH
observation of the same stimulus with such a memory:
    S(n) = ρ / √(1/n + (1 − 1/n) ρ) = ρ / √(ρ + (1 − ρ)/n)
(`learners_v010_dev.S_law`; `theta_join(n)` is the midpoint of the other-cue tail and S(n)).

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `sLaw_eq_moment_ratio`: S(n) is the second-moment ratio `n ρ / √(n + n (n − 1) ρ)`, i.e. E⟨Σ u_i, u⟩ / √E|Σ u_i|² when
  every distinct pair overlaps ρ on average and |u_i| = 1. (This is the law's derivation; that the expected match is
  this ratio of moments is the law's approximation, not proven here.)
* `sLaw_one`: S(1) = ρ.  `sLaw_le_sqrt`: S(n) ≤ √ρ (the n → ∞ value).  `sLaw_mono`, `sLaw_strictMono`: S grows with n
  (strictly when ρ < 1). A memory built from more examples matches its own stimulus better.
* `rawRead_prefers_larger`: the nearest-memory read used through v0.15 d117 (the slow store answers iff
  m_slow > m_register + margin) sends the SAME stimulus to the slow store whenever S(n_slow) − S(n_register) > margin,
  at the expected matches. `organism_raw_read_gap`: for the organism's ρ = 0.497 and n = 8 vs 3 that gap exceeds the
  0.05 margin (d117 seed 104: the revised register was right, the reads came from the slow store).
* `excessRead_unbiased`: the size-aware read (v0.15 READ_EXCESS: compare m − S(n)) never sends the same stimulus to
  the slow store at the expected matches, for any sizes and any margin ≥ 0.
* `excessRead_nearCopy`: if the slow memory's stimulus falls short of its expected match by more than the register's
  stimulus does, plus the margin, the size-aware read answers from the slow store (a near-copy's original keeps its
  memory).

SCOPE: the matches are taken at their expected values; the sampling noise around them (which READ_MARGIN absorbs) is
not modelled here. f in the code is 2/3 (`F_OBS`); the W1 world shows 11 of 16 sites, f = 11/16 (a 3 % difference).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.L1Law

/-- **THE L1 LAW.** Expected match of a fresh observation with a memory of `n` observations of the same stimulus, when
two observations overlap `ρ` on average. -/
noncomputable def sLaw (ρ : ℝ) (n : ℕ) : ℝ := ρ / Real.sqrt (ρ + (1 - ρ) / n)

/-- The canon form `1/n + (1 − 1/n) ρ` equals `ρ + (1 − ρ)/n`. -/
theorem canon_form (ρ : ℝ) (n : ℕ) : 1 / (n : ℝ) + (1 - 1 / n) * ρ = ρ + (1 - ρ) / n := by
  ring

/-- **S(n) IS THE SECOND-MOMENT RATIO.** `n ρ / √(n + n (n − 1) ρ) = S(n)`: E⟨Σ u_i, u⟩ = n ρ and E|Σ u_i|² =
n + n (n − 1) ρ for unit observations whose distinct pairs overlap ρ on average. -/
theorem sLaw_eq_moment_ratio (ρ : ℝ) (n : ℕ) (hn : 1 ≤ n) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) :
    ((n : ℝ) * ρ) / Real.sqrt (n + n * (n - 1) * ρ) = sLaw ρ n := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hX : 0 ≤ ρ + (1 - ρ) / n := by
    have : 0 ≤ (1 - ρ) / n := div_nonneg (by linarith) hn'.le
    linarith
  have hsplit : (n : ℝ) + n * (n - 1) * ρ = (n : ℝ) ^ 2 * (ρ + (1 - ρ) / n) := by
    field_simp
    ring
  rw [hsplit, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hn'.le, sLaw]
  have hs : 0 ≤ Real.sqrt (ρ + (1 - ρ) / n) := Real.sqrt_nonneg _
  rcases eq_or_lt_of_le hs with h | h
  · rw [← h]; simp
  · field_simp

/-- `S(1) = ρ`: a memory of one observation matches a fresh one as two observations overlap. -/
theorem sLaw_one (ρ : ℝ) : sLaw ρ 1 = ρ := by
  simp [sLaw]

/-- The variance term `ρ + (1 − ρ)/n` is at least `ρ` and at most 1 (for `0 ≤ ρ ≤ 1`, `n ≥ 1`). -/
theorem sLaw_den_bounds (ρ : ℝ) (n : ℕ) (hn : 1 ≤ n) (hρ1 : ρ ≤ 1) :
    ρ ≤ ρ + (1 - ρ) / n ∧ ρ + (1 - ρ) / n ≤ 1 := by
  have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hpos : (0 : ℝ) < n := by linarith
  constructor
  · have : 0 ≤ (1 - ρ) / n := div_nonneg (by linarith) hpos.le
    linarith
  · have : (1 - ρ) / n ≤ 1 - ρ := div_le_self (by linarith) hn'
    linarith

/-- `S(n) ≤ √ρ`, the value of a memory with infinitely many observations. -/
theorem sLaw_le_sqrt (ρ : ℝ) (n : ℕ) (hn : 1 ≤ n) (hρ0 : 0 < ρ) (hρ1 : ρ ≤ 1) : sLaw ρ n ≤ Real.sqrt ρ := by
  have hd := (sLaw_den_bounds ρ n hn hρ1).1
  have hsq : Real.sqrt ρ ≤ Real.sqrt (ρ + (1 - ρ) / n) := Real.sqrt_le_sqrt hd
  have hsp : 0 < Real.sqrt ρ := Real.sqrt_pos.mpr hρ0
  unfold sLaw
  rw [div_le_iff₀ (lt_of_lt_of_le hsp hsq)]
  calc ρ = Real.sqrt ρ * Real.sqrt ρ := (Real.mul_self_sqrt hρ0.le).symm
    _ ≤ Real.sqrt ρ * Real.sqrt (ρ + (1 - ρ) / n) := by gcongr

/-- **A LARGER MEMORY MATCHES ITS OWN STIMULUS AT LEAST AS WELL.** `n ≤ n' → S(n) ≤ S(n')`. -/
theorem sLaw_mono (ρ : ℝ) {n n' : ℕ} (hn : 1 ≤ n) (hnn : n ≤ n') (hρ0 : 0 < ρ) (hρ1 : ρ ≤ 1) :
    sLaw ρ n ≤ sLaw ρ n' := by
  have h1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have h2 : (n : ℝ) ≤ n' := by exact_mod_cast hnn
  have hden : (1 - ρ) / (n' : ℝ) ≤ (1 - ρ) / n :=
    div_le_div_of_nonneg_left (by linarith) (by linarith) h2
  have hpos' : 0 < Real.sqrt (ρ + (1 - ρ) / n') := by
    apply Real.sqrt_pos.mpr
    have : 0 ≤ (1 - ρ) / (n' : ℝ) := div_nonneg (by linarith) (by linarith)
    linarith
  unfold sLaw
  apply div_le_div_of_nonneg_left hρ0.le hpos'
  exact Real.sqrt_le_sqrt (by linarith)

/-- Strictly, when observations are noisy (`ρ < 1`): `n < n' → S(n) < S(n')`. -/
theorem sLaw_strictMono (ρ : ℝ) {n n' : ℕ} (hn : 1 ≤ n) (hnn : n < n') (hρ0 : 0 < ρ) (hρ1 : ρ < 1) :
    sLaw ρ n < sLaw ρ n' := by
  have h1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have h2 : (n : ℝ) < n' := by exact_mod_cast hnn
  have hden : (1 - ρ) / (n' : ℝ) < (1 - ρ) / n :=
    div_lt_div_of_pos_left (by linarith) (by linarith) h2
  have hpos' : 0 < Real.sqrt (ρ + (1 - ρ) / n') := by
    apply Real.sqrt_pos.mpr
    have : 0 ≤ (1 - ρ) / (n' : ℝ) := div_nonneg (by linarith) (by linarith)
    linarith
  unfold sLaw
  apply div_lt_div_of_pos_left hρ0 hpos'
  exact Real.sqrt_lt_sqrt (by positivity) (by linarith)

/-! ## The nearest-memory read -/

/-- The read used through v0.15 d117: the slow store answers iff its match beats the register's by the margin. -/
def rawRead (margin mSlow mReg : ℝ) : Prop := mSlow > mReg + margin

/-- The size-aware read (v0.15 `READ_EXCESS`): each match is taken relative to the memory's expected self-match. -/
def excessRead (S : ℕ → ℝ) (margin mSlow mReg : ℝ) (nSlow nReg : ℕ) : Prop :=
  mSlow - S nSlow > mReg - S nReg + margin

/-- **THE RAW READ PREFERS THE LARGER MEMORY.** At the expected matches of the SAME stimulus, the raw read answers from
the slow store whenever the expected-match gap exceeds the margin. -/
theorem rawRead_prefers_larger (S : ℕ → ℝ) {margin : ℝ} {nSlow nReg : ℕ} (hgap : S nReg + margin < S nSlow) :
    rawRead margin (S nSlow) (S nReg) := by
  unfold rawRead
  linarith

/-- **THE ORGANISM'S GAP.** For `ρ = 0.497` (`S_law(1)` in the code: f = 2/3, R = I₁(4)/I₀(4)), a consolidated memory of
8 examples and a young register of 3: `S(8) − S(3) > 0.05 = READ_MARGIN`. -/
theorem organism_raw_read_gap : sLaw 0.497 3 + 0.05 < sLaw 0.497 8 := by
  unfold sLaw
  have e3 : (0.497 : ℝ) + (1 - 0.497) / ((3 : ℕ) : ℝ) = 1994 / 3000 := by norm_num
  have e8 : (0.497 : ℝ) + (1 - 0.497) / ((8 : ℕ) : ℝ) = 559875 / 1000000 := by norm_num
  rw [e3, e8]
  have h3 : (0.8152 : ℝ) < Real.sqrt (1994 / 3000) := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  have h8 : Real.sqrt (559875 / 1000000) < (0.7483 : ℝ) := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hp8 : 0 < Real.sqrt (559875 / 1000000) := Real.sqrt_pos.mpr (by norm_num)
  have a3 : (0.497 : ℝ) / Real.sqrt (1994 / 3000) < 0.497 / 0.8152 :=
    div_lt_div_of_pos_left (by norm_num) (by norm_num) h3
  have a8 : (0.497 : ℝ) / 0.7483 < 0.497 / Real.sqrt (559875 / 1000000) :=
    div_lt_div_of_pos_left (by norm_num) hp8 h8
  have : (0.497 : ℝ) / 0.8152 + 0.05 < 0.497 / 0.7483 := by norm_num
  linarith

/-- **THE SIZE-AWARE READ IS UNBIASED.** At the expected matches of the same stimulus it never answers from the slow
store, for any memory sizes and any margin ≥ 0: the register (the newer memory) answers. -/
theorem excessRead_unbiased (S : ℕ → ℝ) {margin : ℝ} (hm : 0 ≤ margin) (nSlow nReg : ℕ) :
    ¬ excessRead S margin (S nSlow) (S nReg) nSlow nReg := by
  unfold excessRead
  simp only [sub_self]
  linarith

/-- **A NEAR-COPY'S ORIGINAL KEEPS ITS MEMORY.** If the stimulus falls short of the register's expected match by `δReg`
and of the slow memory's by `δSlow`, the size-aware read answers from the slow store iff `δReg > δSlow + margin`. -/
theorem excessRead_nearCopy (S : ℕ → ℝ) (margin δSlow δReg : ℝ) (nSlow nReg : ℕ) :
    excessRead S margin (S nSlow - δSlow) (S nReg - δReg) nSlow nReg ↔ δSlow + margin < δReg := by
  unfold excessRead
  constructor <;> intro h <;> linarith

/-! ## Registered nodes -/

open Foundation.Meta in
def node_sLaw_eq_moment_ratio : NodeMeta :=
  { decl := ``sLaw_eq_moment_ratio, rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: the expected match is approximated by the ratio of the first and second moments (the L1 law's approximation)"],
    title := "THE L1 LAW: S(n) = rho / sqrt(rho + (1 - rho)/n) is the moment ratio n rho / sqrt(n + n(n-1) rho) of a fresh observation against an n-observation memory",
    paper := "L1Law.lean; learners_v010_dev.S_law, theta_join" }

open Foundation.Meta in
def node_sLaw_one : NodeMeta :=
  { decl := ``sLaw_one, rung := 0, kind := .proven, root := .mathematics,
    title := "S(1) = rho: a one-observation memory matches a fresh observation as two observations overlap",
    paper := "L1Law.lean" }

open Foundation.Meta in
def node_sLaw_le_sqrt : NodeMeta :=
  { decl := ``sLaw_le_sqrt, rung := 0, kind := .proven, root := .mathematics,
    title := "S(n) <= sqrt(rho), the infinite-memory value",
    paper := "L1Law.lean" }

open Foundation.Meta in
def node_sLaw_mono : NodeMeta :=
  { decl := ``sLaw_mono, rung := 0, kind := .proven, root := .mathematics,
    title := "A LARGER MEMORY MATCHES ITS OWN STIMULUS AT LEAST AS WELL: n <= n' implies S(n) <= S(n')",
    paper := "L1Law.lean" }

open Foundation.Meta in
def node_sLaw_strictMono : NodeMeta :=
  { decl := ``sLaw_strictMono, rung := 0, kind := .proven, root := .mathematics,
    title := "With noisy observations (rho < 1) S(n) is strictly increasing in n",
    paper := "L1Law.lean" }

open Foundation.Meta in
def node_rawRead_prefers_larger : NodeMeta :=
  { decl := ``rawRead_prefers_larger, rung := 0, kind := .proven, root := .controller,
    title := "THE RAW NEAREST-MEMORY READ PREFERS THE LARGER MEMORY: at expected matches of the same stimulus it answers from the slow store whenever S(n_slow) - S(n_reg) exceeds the margin",
    paper := "L1Law.lean; learners_v014_dev.V014q3.respond (READ_MARGIN 0.05); v15/DESIGN.md section 4 (d117)" }

open Foundation.Meta in
def node_organism_raw_read_gap : NodeMeta :=
  { decl := ``organism_raw_read_gap, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: rho = 0.497 is S_law(1) as computed by the nursery code (F_OBS = 2/3, R = I1(4)/I0(4))"],
    title := "For the organism (rho = 0.497) a consolidated memory of 8 examples beats a register of 3 by more than the 0.05 read margin on the same stimulus",
    paper := "L1Law.lean; v15/DESIGN.md section 4 (d117 seed 104)" }

open Foundation.Meta in
def node_excessRead_unbiased : NodeMeta :=
  { decl := ``excessRead_unbiased, rung := 0, kind := .proven, root := .controller,
    title := "THE SIZE-AWARE READ IS UNBIASED: comparing m - S(n), the same stimulus at expected matches is never sent to the slow store, for any sizes",
    paper := "L1Law.lean; v15 learner READ_EXCESS" }

open Foundation.Meta in
def node_excessRead_nearCopy : NodeMeta :=
  { decl := ``excessRead_nearCopy, rung := 0, kind := .proven, root := .controller,
    title := "Under the size-aware read the slow store answers iff the stimulus falls short of the register's expected match by more than of its own, plus the margin",
    paper := "L1Law.lean; v15 learner READ_EXCESS" }

end Foundation.Rung0.L1Law
