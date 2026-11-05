/-
Rung 0 (a substrate design, stated over its own representation) — WHY THE PHASE ORGAN FAILED, AND WHAT A RELAXING
STRIKE AND A FASTER CLOCK DO TO ITS BELLS: AN ADDITIVE BELL PILES UP LINEARLY IN ITS ALIGNED STRIKES, WITH NO CEILING;
A RELAXING BELL UNDER THE SAME PRESENTATION-LOCKED CLOCK IS A SUPERPOSITION OF EVERY PAST STRIKE AT EXACTLY ITS OWN
PHASE PLUS THE CLOCK'S TURN SINCE, WITH REAL NONNEGATIVE WEIGHTS SUMMING TO AT MOST 1, SO IT STAYS UNDER ITS CEILING
UNDER ANY GATE AND ANY CLOCK AND DIFFERS FROM THE ADDITIVE BELL ONLY THROUGH ITS OWN REPEATED STRIKES; A CLOCK OF ρ
QUARTER TURNS PER E-FOLD ON A RATIO-ρ LADDER (ρ ≤ 3) GIVES EVERY TRIAL LENGTH A BAND WHERE A TUNED LINEAR ROW NEVER
READS THE PREVIOUS TRIAL POSITIVELY, WHILE THE SAME TURN SHRINKS THE AMPLITUDE OF A BELL THAT HOLDS BOTH OCCURRENCES.

DESIGN 11.193 (the phase organ: additive strikes, the presentation-locked clock `phase_tick`, the complex read
`read_phase`), 11.195 (b) (why it failed at 64 back in the vocabulary world, read on the organism's traces) and
11.197 (the proposed repair: the as-built relaxing strike under the phase organ's clock, and a faster clock; judged in
a standalone model, below). Here is what went wrong and what each half of the repair does, in a model of one slot's
bell in one band.

THE MODEL. Time counts presentations. At presentation `t` a slot's bell `z : ℂ` (one band: decay factor
`l = e^{−1/τ}` and clock angle `θ` per presentation) is struck with the gate's strength `s t` (0: not struck) at the
slot's unit phasor `u t`, then left one tick, `tick l θ z = l e^{iθ} z` (`turnFactor l θ m = (l e^{iθ})^m` over `m`
ticks). As built the clock's turn comes between strikes, never during one (`phase_tick` turns every bell at each
onset); the decay, which in dynamics.py also runs while the slot is lit, is lumped into the tick. An ADDITIVE strike
(the phase organ as built, arm FCXPH: dynamics.py's lit-gated channel with `bank_add`, `dz/dt = −r z + g B v`) adds
its deposit whatever the bell holds: `addStrike a s u z = z + a s u` (`a` the full deposit). A RELAXING strike (the
soft ceiling as built for amplitude, arm FCXP0: the lit-gated channel `dz/dt = −r z + g (B v − z)`, SoftCeilingBank's
`step`) moves the bell the fraction `f s` of the way to the ceiling `B u`: `relaxStrike f B s u z = (1 − f s) z +
f s B u` (a lit time over which the channel's conductance integrates to `G` moves it `1 − e^{−G}` of the way; a full
strike's `f = 1 − e^{−G}` is about 0.25, `G` about 0.29; `B = 16`). `addRun` and `relaxRun` are the bell's path from
rest. `relaxWeight f s t n = f s_t ∏_{t<k<n} (1 − f s_k)` is the relaxing bell's weight on its strike at `t`, read at
`n`. A tuned row reads a bell linearly, `Re(conj w z)` (PhaseRead's `read1`). A band's pooled share of entry `i` is
`share x i = |x_i|²/Σ_j |x_j|²` (the reading's normalization per band). A radial law rescales a state's amplitude to
`h |z|` and keeps its direction: `radial h z = (h |z|/|z|) z` (0 at rest). The organism's `read_phase` reads each bell
through such a law (its amplitude's floored deviation from a slow average, pooled per band, times its phasor), so its
rows are linear in the reading, not in the bells.

THE MEASURED ANCHORS (11.195 (b), and 11.197's strike count, read-only on 11.195's 64-back traces in the vocabulary
world: 63 filler positions drawn from 16 recurring items; a trial is P = 65 presentations; FCXPH against FCXP0, seeds
105-106).
* PILE-UP. The write gate stays open for fillers there (a slot's resource after a filler presentation averages
  0.69-0.78). An additive filler home's slowest bell grew linearly in the strikes its item took per trial (FCXPH 106:
  18, 38, 49, 70, 84, -, 120, 135 for 1 to 8, about 16 per strike), the relaxing bank's saturated (FCXP0 106: 10.5,
  13.0, 13.6, 14.1, 14.5, -, 14.7, 15.0, under the ceiling 16). The loudest slowest bells stood at |z| 127 and 135
  (FCXP0: 15.0 and 15.1), and the context's share of the reading halved: 0.050 and 0.039 (FCXP0: 0.108 and 0.100).
* A SLOW CLOCK. The as-built angles θ_b = π/(2 τ_b) (π/(4·3^b), e-folds τ_b = 2·3^b) turn the two bands that carry
  the context at 64 back (τ 162 and 486) by 36 and 12 degrees per trial; decoding the context from the reading's
  magnitude alone (0.833, 0.880) was as good as with its phase (0.820, 0.862).
THE REPAIR IN 11.197'S MODEL (d389: d387's slot bank with the organism's reading, not the organism; vocabulary world,
seeds 101-105, means).
* THE CEILING HELD. Every relaxing and capped bell read at most 16.02 (line MB allowed 17, about four thermal spreads
  above 16), the additive ones up to 119.1; the relaxing strike alone recovered most of the additive organ's loss at
  64 back (0.915 against 0.591; the amplitude bank, FCXP0, 0.973).
* THE FASTER CLOCK COST. The faster the clock, the smaller the context's share at 64 back (0.121 with no clock, the
  amplitude bank; 0.100, 0.090, 0.077 at ρ = 1, 2, 3) and the lower the score (0.915, 0.860, 0.798 at ρ = 1, 2, 3), so
  the repair as preregistered (ρ = 3) was not built. 11.197's reading: the clock turns recurrence into novelty (a
  recurring item's turned repeats no longer hold its bell silently at the ceiling), and the reading's shared slow
  average, not the bells, limits depth there.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
What went wrong.
* `addRun_eq_sum`: the additive bell is the plain sum of its strikes, each decayed and turned by its age:
  `z_n = Σ_{t<n} a s_t (l e^{iθ})^{n−t} u_t`.
* `addRun_ge_count` (THE PILE-UP), `addRun_ge_count_rest`: if no strike's part along a unit direction `w` is negative
  and every strike in `S` has a part at least `c`, then `|z_n| ≥ |S| a c`: linear in the count of aligned strikes,
  with no ceiling. In general, if the other strikes' parts sum to at least `−E`, then `|z_n| ≥ a (|S| c − E)`: this
  covers a long-running bell, whose oldest strikes the clock has turned more than a quarter turn away.
* `addRun_constant`, `level_ge_efold`: without a clock, a strike at every presentation of constant strength `σ` and
  phase `v` fills the additive bell to `a σ l (1 − l^n)/(1 − l) · v`, which for `0 < l < 1` rises toward the level
  `a σ l/(1 − l)`; for `l = e^{−1/τ}` that level is at least `a σ (τ − 1)`: in proportion to the band's e-fold, so the
  slowest bands fill most (SoftCeilingBank's whisper law, for strikes).
* `design_interference`, `design_interference_64` (THE SLOW CLOCK): `cos(πx/2) ≥ 1 − π²x²/8`; with the as-built
  clock the bands of e-fold 162 and 486 turn by `π (65/162)/2` and `π (65/486)/2` per trial, so a tuned row reads the
  previous trial's occurrence at no less than 0.80 and 0.97 of its amplitude weight.
* `tuned_previous`: a row tuned to the current occurrence reads the previous trial's (its clock turned `θP` further)
  at `cos(θP)` (the amplitude reading is `θ = 0`: weight 1).
* `share_le_of_loud`: when the entries in `L` (not `i`) are at least `M`, the share of `i` is at most
  `|x_i|²/(|x_i|² + |L| M²)`: loud bells take the reading.
What the repair does.
* `relaxRun_eq_sum` (THE BOUNDED SUPERPOSITION): the relaxing bell under the clock is
  `z_n = Σ_{t<n} B w_t (l e^{iθ})^{n−t} u_t`, `w_t = relaxWeight f s t n`: every past strike enters at exactly its
  own phase plus the clock's turn since, scaled by a real weight.
* `relaxWeight_nonneg`, `relaxWeight_le`, `relaxWeight_sum`: for strike fractions `0 ≤ f s ≤ 1` the weights are
  nonnegative and at most the strike's own fraction `f s_t` (later own strikes only attenuate it), and they sum
  (telescoping, with no hypotheses) to `1 − ∏_{t<n} (1 − f s_t)`, which is then at most 1.
* `relaxRun_norm_le_budget`, `relaxRun_norm_le` (THE CEILING UNDER ANY GATE AND ANY CLOCK): with `0 ≤ l ≤ 1`,
  `B ≥ 0`, `0 ≤ f s ≤ 1` and phasors of modulus at most 1, `|z_n| ≤ B (1 − ∏_{t<n} (1 − f s_t)) ≤ B` for every gate
  pattern and every clock angle; with `relaxRun_eq_sum`, the pull toward the ceiling only attenuates strikes, it never
  turns or mixes their phases.
* `relaxWeight_of_quiet`, `relax_eq_add_of_once`, `relax_sub_add_norm_le` (WHERE THE TWO BANKS DIFFER): a strike with
  no own strike after it (before the reading) weighs exactly `f s_t`, as in an additive bank of deposit `a = f B`; so
  a slot struck at most once before the reading has the same bell in both banks, and in general the two differ by at
  most `B Σ_{t<n} (f s_t − w_t) l^{n−t}`, only through the slot's own repeated strikes. The context, struck about
  once per trial, keeps its latest occurrence as in the additive bank and its older ones attenuated by `1 − f s` per
  later own strike (`relaxWeight_succ`): the repair changes every bell struck more than once (the context's older
  occurrences too), and the recurring fillers' most.
* `share_ge_of_bounded`: when every other entry is at most `M` (for the bells of a relaxing bank, `M = B`), the share
  of a nonzero entry `i` is at least `|x_i|²/(|x_i|² + (N − 1) M²)`.
* `clock_rule`, `clock_rule_64` (THE FASTER CLOCK): for `1 ≤ ρ ≤ 3` and `x ∈ [1/ρ, 1]`, `cos(ρπx/2) ≤ 0`; at 64
  back (`ρ = 3`, `x = 65/162`) the band of 162 turns `3π (65/162)/2` (108 degrees) per trial, and a tuned row reads the
  previous trial's occurrence at a cosine `≤ 0`.
* `band_clock_rule`: a band of e-fold `τ` with `τ/ρ ≤ P ≤ τ`, clocked at `θ = ρπ/(2τ)`, turns its previous trial by
  `θP` with `cos(θP) ≤ 0`.
* `ladder_covers_within`, `ladder_covers`, `ladder_clock_rule_within`, `ladder_clock_rule`: on the ladder
  `τ_b = τ₀ ρ^b` (`1 < ρ`, `0 < τ₀ ≤ P`) some band has `τ_b/ρ ≤ P ≤ τ_b` (the first band with `P ≤ τ_b`, so one of
  the first `K + 1` bands when `P ≤ τ₀ ρ^K`), and for `ρ ≤ 3` the clock `θ_b = ρπ/(2 τ_b)` turns that band's
  previous trial between a quarter and three quarters of a turn: `cos(θ_b P) ≤ 0`.
* `turned_pair_sq` (WHAT THE TURN COSTS THE BELL'S AMPLITUDE): two occurrences of an item at real weights `x, y ≥ 0`
  (`x` the older, turned `φ` further) add to a bell of squared amplitude `x² + y² + 2 x y cos φ`, so the turn that puts
  the previous trial out of phase for a tuned row (`cos φ ≤ 0`) also shrinks the bell from `x + y` to at most
  `√(x² + y²)`, which a reading gated by amplitude hears. Why a turn also unsilences a recurring item's saturated bell
  (11.197's reading) is not formalized here.
* `radial_rotate`, `radial_norm`, `radial_norm_le`, `radial_phasor`, `radial_cap_norm_le`, `radial_cap_phasor`
  (THE ALTERNATIVE, A RADIAL LAW): a radial law commutes with the clock's turn, sets the amplitude to `|h |z||`, is
  bounded by any bound on `|h|`, and keeps the phase `z/|z|` wherever `h |z| > 0`; the hard cap `min(|z|, K)` stays
  within `K` and keeps the phase.
* Helpers: `turnFactor_norm`, `turnFactor_norm_le` (`|(l e^{iθ})^m| = |l|^m ≤ 1`: the clock costs no amplitude),
  `relaxWeight_succ` (a later own strike multiplies an older strike's weight by `1 − f s_n`), `relaxWeight_last`.

WHAT IT DOES NOT SAY (SCOPE). Discrete presentations: each is one strike map, then one tick. The channel's continuous
strike over the lit time (dynamics.py's Euler steps) is one map at the fraction `f s` the gate sets: the decay during
it is lumped into the tick (exact as the decay rate goes to 0, so closest in the slow bands that hold the far
context), a target that moves while the slot is lit enters as its weighted average, a phasor of modulus at most 1
(the lit time's own steps telescope as in `relaxWeight_sum`), and the gate's lit timing is not modelled. No noise: the
ceiling is exact here; with heat a bell can exceed `B` by a few thermal spreads (11.197's line MB). One bell per slot
per band, bands independent, the clock exact. A strike's fraction is written `f s` and an additive deposit `a s`;
since the gate pattern `s` is arbitrary any fractions in `[0, 1]` are covered, but the organism's map from gate
strength to fraction is not modelled; and the two banks are compared at `a = f B`, while the as-built additive strike
deposits `G B` where the relaxing one moves `1 − e^{−G}` of the way (`G` the lit time's channel integral), so each of
the phase organ's deposits is `addRun`'s at `a = f B` scaled by `G/(1 − e^{−G})` (between 1 and 1.15 for strikes up
to a full one). The superposition's weights are shown real and nonnegative, not positive: a later own strike of full
fraction `f s = 1` would erase every older one (the as-built full strike's `f` is about 0.25). Nothing about the
floor, the read prior or the pooling beyond the per-band `share`: the share results are bounds (the measured shares
are 11.195 (b)'s), and the reading's other terms (floors, slow averages) are not modelled. The read results
(`tuned_previous`, the clock rule) are for a tuned linear read of the bell; the organism's `read_phase` reads a radial
law of each bell, so a turn also reaches its reading through the bell's amplitude (`turned_pair_sq`), which is not
bounded here beyond those identities. The pile-up law is a lower bound under alignment (`addRun_ge_count_rest`: the
aligned strikes' parts less the others' negative total): that a recurring filler's recent strikes are aligned in the
slow bands, where the as-built clock turns them 12 to 36 degrees a trial, is the reading of the measured linear
growth, not proven here. `relax_eq_add_of_once` is for a slot struck at most once before the reading; for the context,
struck once per trial, `relax_sub_add_norm_le` bounds the difference, and in the slow bands it is not small (there the
relaxing bank attenuates its older occurrences, and with them the previous trial's interference). The clock rule is
about the previous trial's single occurrence at a fixed trial length `P`, through a tuned linear row; other ages,
other items' strikes, the read's nonlinearity and what the faster clock costs recurring items' bells are not bounded
(11.197's model measured that cost: above); the ladder is unbounded in `ladder_covers` and `ladder_clock_rule` (a
bank of six bands covers `P ∈ [τ₀, τ₀ ρ^5]`: the `_within` forms). The radial laws are pointwise maps: a cap applied
after additive strikes is not linear, so no superposition like `relaxRun_eq_sum` is claimed for it. Nothing here says
a repaired organism learns better: 11.197's model found that the relaxing strike helps and the faster clock hurts, and
the repair was not built.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.BoundedPhaseBank

open Foundation.Meta
open Complex ComplexConjugate Finset

/-! ## The model -/

/-- One presentation of free time: the bell decays by the real factor `l` and the clock turns it by `θ`:
`z ↦ l e^{iθ} z`. -/
noncomputable def tick (l θ : ℝ) (z : ℂ) : ℂ := ((l : ℂ) * exp ((θ : ℂ) * I)) * z

/-- The clock-and-decay factor over `m` presentations: `(l e^{iθ})^m`. -/
noncomputable def turnFactor (l θ : ℝ) (m : ℕ) : ℂ := ((l : ℂ) * exp ((θ : ℂ) * I)) ^ m

/-- An additive strike (the phase organ as built): adds `a s u` (`a` the full deposit, `s` the gate's strength, `u` the
slot's unit phasor), whatever the bell already holds. -/
noncomputable def addStrike (a s : ℝ) (u z : ℂ) : ℂ := z + ((a * s : ℝ) : ℂ) * u

/-- A relaxing strike (the soft ceiling, as built for amplitude): it moves the bell a fraction `f s` of the way to the
ceiling `B u`. -/
noncomputable def relaxStrike (f B s : ℝ) (u z : ℂ) : ℂ := ((1 - f * s : ℝ) : ℂ) * z + ((f * s * B : ℝ) : ℂ) * u

/-- A slot's additive bell from rest: at presentation `t` it is struck with strength `s t` (0: not struck) at phase
`u t`, then left one tick. -/
noncomputable def addRun (l θ a : ℝ) (s : ℕ → ℝ) (u : ℕ → ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => tick l θ (addStrike a (s n) (u n) (addRun l θ a s u n))

/-- A slot's relaxing bell from rest, under the same gate, phases and clock. -/
noncomputable def relaxRun (l θ f B : ℝ) (s : ℕ → ℝ) (u : ℕ → ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => tick l θ (relaxStrike f B (s n) (u n) (relaxRun l θ f B s u n))

/-- The relaxing bell's weight on the strike at `t`, read at `n`: its own fraction `f s_t` times what every later own
strike leaves of it, `∏_{t<k<n} (1 − f s_k)`. -/
noncomputable def relaxWeight (f : ℝ) (s : ℕ → ℝ) (t n : ℕ) : ℝ :=
  f * s t * ∏ k ∈ Finset.Ioo t n, (1 - f * s k)

/-- A band's pooled share of entry `i`: `|x_i|²/Σ_j |x_j|²` (the reading's normalization per band). -/
noncomputable def share {N : ℕ} (x : Fin N → ℂ) (i : Fin N) : ℝ := ‖x i‖ ^ 2 / ∑ j, ‖x j‖ ^ 2

/-- A radial law: rescale the amplitude to `h |z|` and keep the direction (0 at rest, since `x / 0 = 0`). -/
noncomputable def radial (h : ℝ → ℝ) (z : ℂ) : ℂ := ((h ‖z‖ / ‖z‖ : ℝ) : ℂ) * z

/-- The clock-and-decay factor has modulus `|l|^m`: the clock's turn costs no amplitude. -/
theorem turnFactor_norm (l θ : ℝ) (m : ℕ) : ‖turnFactor l θ m‖ = |l| ^ m := by
  rw [turnFactor, norm_pow, norm_mul, Complex.norm_real, Complex.norm_exp_ofReal_mul_I, mul_one, Real.norm_eq_abs]

/-- For `0 ≤ l ≤ 1` the clock-and-decay factor never amplifies: `|(l e^{iθ})^m| ≤ 1`. -/
theorem turnFactor_norm_le {l : ℝ} (hl0 : 0 ≤ l) (hl1 : l ≤ 1) (θ : ℝ) (m : ℕ) : ‖turnFactor l θ m‖ ≤ 1 := by
  rw [turnFactor_norm, abs_of_nonneg hl0]
  exact pow_le_one₀ hl0 hl1

/-! ## What went wrong: the additive bell piles up, and the as-built clock is slow -/

/-- **THE ADDITIVE BELL IS THE PLAIN SUM OF ITS STRIKES.** Each strike enters at its deposit `a s_t`, decayed and turned
by its age: `z_n = Σ_{t<n} a s_t (l e^{iθ})^{n−t} u_t`. Nothing in it depends on how loud the bell already is. -/
theorem addRun_eq_sum (l θ a : ℝ) (s : ℕ → ℝ) (u : ℕ → ℂ) (n : ℕ) :
    addRun l θ a s u n = ∑ t ∈ range n, ((a * s t : ℝ) : ℂ) * (turnFactor l θ (n - t) * u t) := by
  induction n with
  | zero => simp [addRun]
  | succ n ih =>
    rw [addRun, ih, Finset.sum_range_succ, tick, addStrike, mul_add, Finset.mul_sum]
    congr 1
    · refine Finset.sum_congr rfl fun t ht => ?_
      have htn : t < n := Finset.mem_range.mp ht
      rw [show n + 1 - t = (n - t) + 1 by omega]
      simp only [turnFactor]
      ring
    · rw [Nat.add_sub_cancel_left]
      simp only [turnFactor, pow_one]
      ring

/-- **THE PILE-UP, WITH A REMAINDER.** Read the additive bell along a unit direction `w`. If each of the strikes in `S`
has a part at least `c` along `w` and the other strikes' parts sum to at least `−E`, the bell is at least
`a (|S| c − E)`. This covers a long-running bell: the clock eventually turns its oldest strikes more than a quarter
turn away from `w`, and their (decayed) parts enter only through `E`. -/
theorem addRun_ge_count_rest {l θ a c E : ℝ} {s : ℕ → ℝ} {u : ℕ → ℂ} {n : ℕ} {w : ℂ} (hw : ‖w‖ = 1)
    (ha : 0 ≤ a) {S : Finset ℕ} (hS : S ⊆ range n)
    (hrest : -E ≤ ∑ t ∈ range n \ S, s t * (conj w * (turnFactor l θ (n - t) * u t)).re)
    (hc : ∀ t ∈ S, c ≤ s t * (conj w * (turnFactor l θ (n - t) * u t)).re) :
    a * ((S.card : ℝ) * c - E) ≤ ‖addRun l θ a s u n‖ := by
  have hread : (conj w * addRun l θ a s u n).re
      = a * ∑ t ∈ range n, s t * (conj w * (turnFactor l θ (n - t) * u t)).re := by
    rw [addRun_eq_sum, Finset.mul_sum, Finset.mul_sum, Complex.re_sum]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [show conj w * (((a * s t : ℝ) : ℂ) * (turnFactor l θ (n - t) * u t))
        = ((a * s t : ℝ) : ℂ) * (conj w * (turnFactor l θ (n - t) * u t)) by ring, Complex.re_ofReal_mul]
    ring
  have hle : (conj w * addRun l θ a s u n).re ≤ ‖addRun l θ a s u n‖ := by
    calc (conj w * addRun l θ a s u n).re ≤ ‖conj w * addRun l θ a s u n‖ := Complex.re_le_norm _
      _ = ‖addRun l θ a s u n‖ := by rw [norm_mul, Complex.norm_conj, hw, one_mul]
  have hSc : (S.card : ℝ) * c ≤ ∑ t ∈ S, s t * (conj w * (turnFactor l θ (n - t) * u t)).re := by
    calc (S.card : ℝ) * c = ∑ _t ∈ S, c := by rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ∑ t ∈ S, s t * (conj w * (turnFactor l θ (n - t) * u t)).re := Finset.sum_le_sum hc
  have hsplit := Finset.sum_sdiff hS (f := fun t => s t * (conj w * (turnFactor l θ (n - t) * u t)).re)
  have hsum : (S.card : ℝ) * c - E ≤ ∑ t ∈ range n, s t * (conj w * (turnFactor l θ (n - t) * u t)).re := by
    rw [← hsplit]
    linarith
  calc a * ((S.card : ℝ) * c - E)
      ≤ a * ∑ t ∈ range n, s t * (conj w * (turnFactor l θ (n - t) * u t)).re :=
        mul_le_mul_of_nonneg_left hsum ha
    _ = (conj w * addRun l θ a s u n).re := hread.symm
    _ ≤ ‖addRun l θ a s u n‖ := hle

/-- **THE PILE-UP.** Read the additive bell along a unit direction `w`. If no strike's part along `w` is negative and
each of the strikes in `S` has a part at least `c`, the bell is at least `|S| a c`: it grows linearly in the count of
aligned strikes, with no ceiling. A recurring item whose strikes stay nearly aligned (a slow band, where the clock turns
little between them) integrates how often it came. (The case `E = 0` of `addRun_ge_count_rest`.) -/
theorem addRun_ge_count {l θ a c : ℝ} {s : ℕ → ℝ} {u : ℕ → ℂ} {n : ℕ} {w : ℂ} (hw : ‖w‖ = 1) (ha : 0 ≤ a)
    {S : Finset ℕ} (hS : S ⊆ range n)
    (hpos : ∀ t ∈ range n, 0 ≤ s t * (conj w * (turnFactor l θ (n - t) * u t)).re)
    (hc : ∀ t ∈ S, c ≤ s t * (conj w * (turnFactor l θ (n - t) * u t)).re) :
    (S.card : ℝ) * (a * c) ≤ ‖addRun l θ a s u n‖ := by
  have hrest : -(0 : ℝ) ≤ ∑ t ∈ range n \ S, s t * (conj w * (turnFactor l θ (n - t) * u t)).re := by
    rw [neg_zero]
    exact Finset.sum_nonneg fun t ht => hpos t (Finset.mem_sdiff.mp ht).1
  calc (S.card : ℝ) * (a * c) = a * ((S.card : ℝ) * c - 0) := by ring
    _ ≤ ‖addRun l θ a s u n‖ := addRun_ge_count_rest hw ha hS hrest hc

/-- **A CONSTANT STRIKE FILLS THE ADDITIVE BELL GEOMETRICALLY.** Without the clock (`θ = 0`), a strike at every
presentation, of constant strength `σ` and phase `v`, leaves the bell at `a σ l (1 − l^n)/(1 − l) · v` after `n`
presentations (`l ≠ 1`). -/
theorem addRun_constant {l : ℝ} (hl : l ≠ 1) (a σ : ℝ) (v : ℂ) (n : ℕ) :
    addRun l 0 a (fun _ => σ) (fun _ => v) n = ((a * σ * (l * (1 - l ^ n) / (1 - l)) : ℝ) : ℂ) * v := by
  have h1 : (1 - l) ≠ 0 := sub_ne_zero.mpr (Ne.symm hl)
  induction n with
  | zero => simp [addRun]
  | succ n ih =>
    have key : a * σ * (l * (1 - l ^ (n + 1)) / (1 - l))
        = l * (a * σ * (l * (1 - l ^ n) / (1 - l)) + a * σ) := by
      field_simp
      ring
    rw [addRun, ih, tick, addStrike, key, Complex.ofReal_zero, zero_mul, Complex.exp_zero, mul_one]
    push_cast
    ring

/-- **THE LEVEL GROWS WITH THE E-FOLD.** For a band of e-fold `τ > 0` (`l = e^{−1/τ}`), the additive bell's level under
a constant strike at every presentation, `a σ l/(1 − l)`, is at least `a σ (τ − 1)` (for `a σ ≥ 0`):
`τ − 1 ≤ l/(1 − l)`. The slowest bands fill most. -/
theorem level_ge_efold {τ l : ℝ} (hτ : 0 < τ) (hl : l = Real.exp (-(1 / τ))) : τ - 1 ≤ l / (1 - l) := by
  have hinv : 0 < 1 / τ := one_div_pos.mpr hτ
  have hlt : l < 1 := by
    have h := Real.exp_lt_exp.mpr (show -(1 / τ) < 0 by linarith)
    rwa [Real.exp_zero, ← hl] at h
  have hge : -(1 / τ) + 1 ≤ l := by rw [hl]; exact Real.add_one_le_exp _
  have h3 : τ - 1 ≤ τ * l := by
    have h := mul_le_mul_of_nonneg_left hge hτ.le
    rw [mul_add, mul_neg, mul_one_div_cancel hτ.ne', mul_one] at h
    linarith
  rw [le_div_iff₀ (by linarith)]
  nlinarith

/-- **A COSINE FLOOR.** `cos(πx/2) ≥ 1 − π²x²/8` for every real `x` (from `cos y ≥ 1 − y²/2`). -/
theorem design_interference (x : ℝ) : 1 - Real.pi ^ 2 * x ^ 2 / 8 ≤ Real.cos (Real.pi * x / 2) := by
  have h := Real.one_sub_sq_div_two_le_cos (x := Real.pi * x / 2)
  calc 1 - Real.pi ^ 2 * x ^ 2 / 8 = 1 - (Real.pi * x / 2) ^ 2 / 2 := by ring
    _ ≤ Real.cos (Real.pi * x / 2) := h

/-- **THE AS-BUILT CLOCK IS TOO SLOW AT 64 BACK.** With `θ_b = π/(2 τ_b)` a trial of 65 presentations turns the bands
of e-fold 162 and 486 (the two that hold the context at 64 back) by `π (65/162)/2` and `π (65/486)/2`, so a row tuned to
the current occurrence reads the previous trial's at a cosine of at least 0.80 and 0.97 (`tuned_previous`): phase can
remove at most a fifth of the previous trial's interference there. -/
theorem design_interference_64 :
    (4 : ℝ) / 5 ≤ Real.cos (Real.pi * (65 / 162) / 2) ∧ (97 : ℝ) / 100 ≤ Real.cos (Real.pi * (65 / 486) / 2) := by
  have hpi : Real.pi < 63 / 20 := Real.pi_lt_d2.trans_eq (by norm_num)
  have hsq : Real.pi ^ 2 < (63 / 20) ^ 2 := by nlinarith [Real.pi_pos]
  constructor
  · refine le_trans ?_ (design_interference (65 / 162))
    nlinarith
  · refine le_trans ?_ (design_interference (65 / 486))
    nlinarith

/-- **THE TUNED ROW READS THE PREVIOUS TRIAL AT THE COSINE OF THE CLOCK'S TURN.** A row tuned to the current occurrence
of an item at phase `c` (`|c| = 1`), age `D`, reads the previous trial's occurrence (age `D + P`) at weight `cos(θP)`.
The amplitude reading is the case `θ = 0`: weight 1. -/
theorem tuned_previous {c : ℂ} (hc : ‖c‖ = 1) (θ D P : ℝ) :
    (conj (c * exp (((θ * D : ℝ) : ℂ) * I)) * (c * exp (((θ * (D + P) : ℝ) : ℂ) * I))).re = Real.cos (θ * P) := by
  have hcc : conj c * c = 1 := by rw [Complex.conj_mul', hc]; norm_num
  have e : conj (c * exp (((θ * D : ℝ) : ℂ) * I)) * (c * exp (((θ * (D + P) : ℝ) : ℂ) * I))
      = exp (((θ * P : ℝ) : ℂ) * I) := by
    rw [map_mul, ← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I]
    calc conj c * exp (((θ * D : ℝ) : ℂ) * -I) * (c * exp (((θ * (D + P) : ℝ) : ℂ) * I))
        = (conj c * c) * exp (((θ * D : ℝ) : ℂ) * -I + ((θ * (D + P) : ℝ) : ℂ) * I) := by
          rw [Complex.exp_add]; ring
      _ = exp (((θ * P : ℝ) : ℂ) * I) := by
          rw [hcc, one_mul]; congr 1; push_cast; ring
  rw [e, Complex.exp_ofReal_mul_I_re]

/-- **LOUD BELLS TAKE THE READING.** If the entries in `L` (which does not contain `i`) are all at least `M ≥ 0`, the
share of entry `i` is at most `|x_i|²/(|x_i|² + |L| M²)`. -/
theorem share_le_of_loud {N : ℕ} (x : Fin N → ℂ) {i : Fin N} {L : Finset (Fin N)} (hi : i ∉ L) {M : ℝ} (hM : 0 ≤ M)
    (hL : ∀ j ∈ L, M ≤ ‖x j‖) : share x i ≤ ‖x i‖ ^ 2 / (‖x i‖ ^ 2 + (L.card : ℝ) * M ^ 2) := by
  have hsum : ‖x i‖ ^ 2 + (L.card : ℝ) * M ^ 2 ≤ ∑ j, ‖x j‖ ^ 2 := by
    calc ‖x i‖ ^ 2 + (L.card : ℝ) * M ^ 2 = ‖x i‖ ^ 2 + ∑ _j ∈ L, M ^ 2 := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ‖x i‖ ^ 2 + ∑ j ∈ L, ‖x j‖ ^ 2 := by
          have h : ∑ _j ∈ L, M ^ 2 ≤ ∑ j ∈ L, ‖x j‖ ^ 2 :=
            Finset.sum_le_sum fun j hj => pow_le_pow_left₀ hM (hL j hj) 2
          linarith
      _ = ∑ j ∈ insert i L, ‖x j‖ ^ 2 := by rw [Finset.sum_insert hi]
      _ ≤ ∑ j, ‖x j‖ ^ 2 :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) fun j _ _ => sq_nonneg _
  rcases eq_or_ne ‖x i‖ 0 with h0 | h0
  · rw [share, h0]
    simp
  · have hpos : 0 < ‖x i‖ ^ 2 + (L.card : ℝ) * M ^ 2 :=
      add_pos_of_pos_of_nonneg (pow_pos (lt_of_le_of_ne (norm_nonneg _) (Ne.symm h0)) 2)
        (mul_nonneg (Nat.cast_nonneg _) (sq_nonneg _))
    exact div_le_div_of_nonneg_left (sq_nonneg _) hpos hsum

/-! ## The first half of the repair: the relaxing strike under the clock is a bounded superposition -/

/-- Read one presentation later, past presentation `n`, an older strike `t < n` keeps its weight times what the slot's
own strike at `n` leaves, `1 − f s_n` (times 1 if the slot is not struck at `n`). -/
theorem relaxWeight_succ (f : ℝ) (s : ℕ → ℝ) {t n : ℕ} (h : t < n) :
    relaxWeight f s t (n + 1) = relaxWeight f s t n * (1 - f * s n) := by
  have hI : Finset.Ioo t (n + 1) = insert n (Finset.Ioo t n) := by
    ext k
    simp only [Finset.mem_Ioo, Finset.mem_insert]
    omega
  simp only [relaxWeight]
  rw [hI, Finset.prod_insert (by simp)]
  ring

/-- The newest strike enters at its own fraction: `relaxWeight f s n (n + 1) = f s_n`. -/
theorem relaxWeight_last (f : ℝ) (s : ℕ → ℝ) (n : ℕ) : relaxWeight f s n (n + 1) = f * s n := by
  simp only [relaxWeight]
  rw [Finset.prod_eq_one (fun k hk => absurd hk (by simp only [Finset.mem_Ioo]; omega)), mul_one]

/-- **THE BOUNDED SUPERPOSITION.** A relaxing bell under the presentation-locked clock is the sum of every past strike,
each entering at exactly its own phase `u_t` turned by the clock since, `(l e^{iθ})^{n−t}`, with the REAL weight
`B w_t`, `w_t = relaxWeight f s t n`: `z_n = Σ_{t<n} B w_t (l e^{iθ})^{n−t} u_t`. The pull toward the ceiling only
rescales old strikes; it never mixes their phases. -/
theorem relaxRun_eq_sum (l θ f B : ℝ) (s : ℕ → ℝ) (u : ℕ → ℂ) (n : ℕ) :
    relaxRun l θ f B s u n
      = ∑ t ∈ range n, ((B * relaxWeight f s t n : ℝ) : ℂ) * (turnFactor l θ (n - t) * u t) := by
  induction n with
  | zero => simp [relaxRun]
  | succ n ih =>
    rw [relaxRun, ih, Finset.sum_range_succ, tick, relaxStrike, Finset.mul_sum, mul_add, Finset.mul_sum]
    congr 1
    · refine Finset.sum_congr rfl fun t ht => ?_
      have htn : t < n := Finset.mem_range.mp ht
      rw [relaxWeight_succ f s htn, show n + 1 - t = (n - t) + 1 by omega]
      simp only [turnFactor]
      push_cast
      ring
    · rw [relaxWeight_last, Nat.add_sub_cancel_left]
      simp only [turnFactor, pow_one]
      push_cast
      ring

/-- For strike fractions `0 ≤ f s ≤ 1` every weight is nonnegative. -/
theorem relaxWeight_nonneg {f : ℝ} {s : ℕ → ℝ} (hs : ∀ t, 0 ≤ f * s t ∧ f * s t ≤ 1) (t n : ℕ) :
    0 ≤ relaxWeight f s t n :=
  mul_nonneg (hs t).1 (Finset.prod_nonneg fun k _ => sub_nonneg.mpr (hs k).2)

/-- For strike fractions `0 ≤ f s ≤ 1` a strike never weighs more than its own fraction `f s_t` (the additive bank's
weight at deposit `a = f B`): later own strikes only attenuate it. -/
theorem relaxWeight_le {f : ℝ} {s : ℕ → ℝ} (hs : ∀ t, 0 ≤ f * s t ∧ f * s t ≤ 1) (t n : ℕ) :
    relaxWeight f s t n ≤ f * s t := by
  simp only [relaxWeight]
  exact mul_le_of_le_one_right (hs t).1
    (Finset.prod_le_one (fun k _ => sub_nonneg.mpr (hs k).2) fun k _ => by linarith [(hs k).1])

/-- **THE WEIGHTS' BUDGET.** The weights telescope: `Σ_{t<n} w_t = 1 − ∏_{t<n} (1 − f s_t)` (no hypotheses). For strike
fractions in `[0, 1]` the sum is at most 1. -/
theorem relaxWeight_sum (f : ℝ) (s : ℕ → ℝ) (n : ℕ) :
    ∑ t ∈ range n, relaxWeight f s t n = 1 - ∏ t ∈ range n, (1 - f * s t) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h1 : ∑ t ∈ range n, relaxWeight f s t (n + 1) = (∑ t ∈ range n, relaxWeight f s t n) * (1 - f * s n) := by
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl fun t ht => relaxWeight_succ f s (Finset.mem_range.mp ht)
    rw [Finset.sum_range_succ, h1, ih, relaxWeight_last, Finset.prod_range_succ]
    ring

/-- **THE CEILING'S BUDGET.** With `0 ≤ l ≤ 1`, `B ≥ 0`, strike fractions in `[0, 1]` and phasors of modulus at most 1,
the relaxing bell is within `B (1 − ∏_{t<n} (1 − f s_t))`, under any gate pattern and any clock angle `θ`. -/
theorem relaxRun_norm_le_budget {l θ f B : ℝ} {s : ℕ → ℝ} {u : ℕ → ℂ} (hl0 : 0 ≤ l) (hl1 : l ≤ 1) (hB : 0 ≤ B)
    (hs : ∀ t, 0 ≤ f * s t ∧ f * s t ≤ 1) (hu : ∀ t, ‖u t‖ ≤ 1) (n : ℕ) :
    ‖relaxRun l θ f B s u n‖ ≤ B * (1 - ∏ t ∈ range n, (1 - f * s t)) := by
  rw [relaxRun_eq_sum, ← relaxWeight_sum, Finset.mul_sum]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun t _ => ?_)
  have hw : 0 ≤ B * relaxWeight f s t n := mul_nonneg hB (relaxWeight_nonneg hs t n)
  rw [norm_mul, norm_mul, Complex.norm_real, Real.norm_of_nonneg hw]
  exact mul_le_of_le_one_right hw
    (mul_le_one₀ (turnFactor_norm_le hl0 hl1 θ (n - t)) (norm_nonneg _) (hu t))

/-- **THE CEILING UNDER ANY GATE AND ANY CLOCK.** With `0 ≤ l ≤ 1`, `B ≥ 0`, strike fractions `0 ≤ f s ≤ 1` and phasors
of modulus at most 1 (the slot's unit phasor, or its weighted average over a lit time in which it moves), a relaxing
bell under the presentation-locked clock never exceeds `B`, whatever the gate pattern and whatever the clock angle. No
cap is needed, and (`relaxRun_eq_sum`) the pull toward the ceiling turns no strike's phase and mixes none. -/
theorem relaxRun_norm_le {l θ f B : ℝ} {s : ℕ → ℝ} {u : ℕ → ℂ} (hl0 : 0 ≤ l) (hl1 : l ≤ 1) (hB : 0 ≤ B)
    (hs : ∀ t, 0 ≤ f * s t ∧ f * s t ≤ 1) (hu : ∀ t, ‖u t‖ ≤ 1) (n : ℕ) : ‖relaxRun l θ f B s u n‖ ≤ B := by
  refine (relaxRun_norm_le_budget hl0 hl1 hB hs hu n).trans ?_
  have hp : 0 ≤ ∏ t ∈ range n, (1 - f * s t) := Finset.prod_nonneg fun t _ => sub_nonneg.mpr (hs t).2
  nlinarith [mul_nonneg hB hp]

/-- A strike with no own strike after it (before the reading) weighs exactly its own fraction `f s_t`. -/
theorem relaxWeight_of_quiet {f : ℝ} {s : ℕ → ℝ} {t n : ℕ} (h : ∀ k ∈ Finset.Ioo t n, s k = 0) :
    relaxWeight f s t n = f * s t := by
  simp only [relaxWeight]
  rw [Finset.prod_eq_one (fun k hk => by rw [h k hk, mul_zero, sub_zero]), mul_one]

/-- **A SLOT STRUCK AT MOST ONCE IS THE SAME IN BOTH BANKS.** If the slot is struck at most once before the reading at
`n` (whatever it does after), its relaxing bell at `n` equals its additive bell with deposit `a = f B`, under any clock.
A slot struck more often differs only through its repeated strikes (`relax_sub_add_norm_le`): a context struck once per
trial keeps its latest occurrence as in the additive bank (`relaxWeight_of_quiet`), and its older ones enter the
relaxing bank attenuated by `1 − f s` per later own strike (`relaxWeight_succ`). -/
theorem relax_eq_add_of_once {l θ f B : ℝ} {s : ℕ → ℝ} (u : ℕ → ℂ) (n : ℕ)
    (hs : ∀ t₁ < n, ∀ t₂ < n, s t₁ ≠ 0 → s t₂ ≠ 0 → t₁ = t₂) :
    relaxRun l θ f B s u n = addRun l θ (f * B) s u n := by
  rw [relaxRun_eq_sum, addRun_eq_sum]
  refine Finset.sum_congr rfl fun t ht => ?_
  have htn : t < n := Finset.mem_range.mp ht
  have hw : B * relaxWeight f s t n = f * B * s t := by
    by_cases h0 : s t = 0
    · simp only [relaxWeight, h0, mul_zero, zero_mul]
    · have hq : ∀ k ∈ Finset.Ioo t n, s k = 0 := fun k hk => by
        rw [Finset.mem_Ioo] at hk
        by_contra hk0
        have e := hs t htn k hk.2 h0 hk0
        omega
      rw [relaxWeight_of_quiet hq]
      ring
  rw [hw]

/-- **WHERE THE TWO BANKS DIFFER.** With `0 ≤ l`, `B ≥ 0`, strike fractions in `[0, 1]` and phasors of modulus at most
1, the relaxing bell and the additive bell of deposit `a = f B` (the same gate, phases and clock) differ by at most
`B Σ_{t<n} (f s_t − w_t) l^{n−t}`: each strike contributes only what its later own strikes took from it
(`f s_t − w_t ≥ 0`, zero for a strike with no own strike after it), decayed by its age. -/
theorem relax_sub_add_norm_le {l θ f B : ℝ} {s : ℕ → ℝ} {u : ℕ → ℂ} (hl0 : 0 ≤ l) (hB : 0 ≤ B)
    (hs : ∀ t, 0 ≤ f * s t ∧ f * s t ≤ 1) (hu : ∀ t, ‖u t‖ ≤ 1) (n : ℕ) :
    ‖relaxRun l θ f B s u n - addRun l θ (f * B) s u n‖
      ≤ B * ∑ t ∈ range n, (f * s t - relaxWeight f s t n) * l ^ (n - t) := by
  rw [relaxRun_eq_sum, addRun_eq_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun t _ => ?_)
  have hd : 0 ≤ f * s t - relaxWeight f s t n := sub_nonneg.mpr (relaxWeight_le hs t n)
  have hl : 0 ≤ l ^ (n - t) := pow_nonneg hl0 _
  rw [← sub_mul, ← Complex.ofReal_sub, norm_mul, norm_mul, Complex.norm_real, Real.norm_eq_abs, turnFactor_norm,
    abs_of_nonneg hl0]
  have habs : |B * relaxWeight f s t n - f * B * s t| = B * (f * s t - relaxWeight f s t n) := by
    rw [show B * relaxWeight f s t n - f * B * s t = -(B * (f * s t - relaxWeight f s t n)) by ring, abs_neg,
      abs_of_nonneg (mul_nonneg hB hd)]
  rw [habs]
  calc B * (f * s t - relaxWeight f s t n) * (l ^ (n - t) * ‖u t‖)
      ≤ B * (f * s t - relaxWeight f s t n) * (l ^ (n - t) * 1) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (hu t) hl) (mul_nonneg hB hd)
    _ = B * ((f * s t - relaxWeight f s t n) * l ^ (n - t)) := by ring

/-- **THE SHARE IS BOUNDED BELOW ONCE THE OTHER BELLS ARE.** If every other entry is at most `M` (for the bells of a
relaxing bank, `M = B` by `relaxRun_norm_le`), a nonzero entry `i` keeps a share of at least
`|x_i|²/(|x_i|² + (N − 1) M²)`. -/
theorem share_ge_of_bounded {N : ℕ} (x : Fin N → ℂ) {i : Fin N} {M : ℝ} (hM : ∀ j, j ≠ i → ‖x j‖ ≤ M)
    (hi : x i ≠ 0) : ‖x i‖ ^ 2 / (‖x i‖ ^ 2 + ((N : ℝ) - 1) * M ^ 2) ≤ share x i := by
  have hxi : 0 < ‖x i‖ ^ 2 := pow_pos (norm_pos_iff.mpr hi) 2
  have hsplit : ∑ j, ‖x j‖ ^ 2 = ‖x i‖ ^ 2 + ∑ j ∈ Finset.univ.erase i, ‖x j‖ ^ 2 :=
    (Finset.add_sum_erase _ _ (Finset.mem_univ i)).symm
  have hrest : ∑ j ∈ Finset.univ.erase i, ‖x j‖ ^ 2 ≤ ((N : ℝ) - 1) * M ^ 2 := by
    have hN : 1 ≤ N := by have := i.isLt; omega
    calc ∑ j ∈ Finset.univ.erase i, ‖x j‖ ^ 2 ≤ ∑ _j ∈ Finset.univ.erase i, M ^ 2 :=
          Finset.sum_le_sum fun j hj => pow_le_pow_left₀ (norm_nonneg _) (hM j (Finset.ne_of_mem_erase hj)) 2
      _ = ((N : ℝ) - 1) * M ^ 2 := by
          rw [Finset.sum_const, nsmul_eq_mul, Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ,
            Fintype.card_fin, Nat.cast_sub hN, Nat.cast_one]
  have hS : 0 < ∑ j, ‖x j‖ ^ 2 := by
    rw [hsplit]
    exact add_pos_of_pos_of_nonneg hxi (Finset.sum_nonneg fun j _ => sq_nonneg _)
  rw [share]
  exact div_le_div_of_nonneg_left hxi.le hS (by rw [hsplit]; linarith)

/-! ## The other half of the repair: a faster clock -/

/-- **THE FASTER CLOCK'S RULE.** For `1 ≤ ρ ≤ 3` and `x ∈ [1/ρ, 1]`, `cos(ρπx/2) ≤ 0`. A band whose trial length is
the fraction `x` of its e-fold, clocked at `ρ` quarter turns per e-fold, turns its previous trial between a quarter and
three quarters of a turn: a tuned linear row (`tuned_previous`) never reads the previous trial's occurrence
positively. -/
theorem clock_rule {ρ x : ℝ} (h1 : 1 ≤ ρ) (h3 : ρ ≤ 3) (hx1 : 1 / ρ ≤ x) (hx2 : x ≤ 1) :
    Real.cos (ρ * Real.pi * x / 2) ≤ 0 := by
  have hρ : 0 < ρ := by linarith
  have hlo : 1 ≤ ρ * x := by
    rw [div_le_iff₀ hρ, mul_comm] at hx1
    exact hx1
  have hhi : ρ * x ≤ 3 := by
    have := mul_le_mul_of_nonneg_left hx2 hρ.le
    linarith
  have hπ := Real.pi_pos
  rw [show ρ * Real.pi * x / 2 = Real.pi * (ρ * x) / 2 by ring]
  apply Real.cos_nonpos_of_pi_div_two_le_of_le
  · have := mul_le_mul_of_nonneg_left hlo hπ.le
    linarith
  · have := mul_le_mul_of_nonneg_left hhi hπ.le
    linarith

/-- **AT 64 BACK.** With `ρ = 3` the band of e-fold 162 turns `3π (65/162)/2` (108 degrees) per 65-presentation trial,
and reads the previous trial's occurrence at a cosine `≤ 0` (about −0.31). -/
theorem clock_rule_64 : Real.cos (3 * Real.pi * (65 / 162) / 2) ≤ 0 :=
  clock_rule (by norm_num) le_rfl (by norm_num) (by norm_num)

/-- A band of e-fold `τ > 0` with `τ/ρ ≤ P ≤ τ`, clocked at `θ = ρπ/(2τ)` (`1 ≤ ρ ≤ 3`), turns its previous trial by
`θP` with `cos(θP) ≤ 0`. -/
theorem band_clock_rule {ρ τ P : ℝ} (hρ : 1 ≤ ρ) (hρ3 : ρ ≤ 3) (hτ : 0 < τ) (hlo : τ / ρ ≤ P) (hhi : P ≤ τ) :
    Real.cos (ρ * Real.pi / (2 * τ) * P) ≤ 0 := by
  have hρ0 : 0 < ρ := by linarith
  rw [show ρ * Real.pi / (2 * τ) * P = ρ * Real.pi * (P / τ) / 2 by ring]
  refine clock_rule hρ hρ3 ?_ ((div_le_one hτ).mpr hhi)
  rw [div_le_div_iff₀ hρ0 hτ, one_mul]
  rwa [div_le_iff₀ hρ0] at hlo

/-- **A FINITE LADDER COVERS ITS SPAN.** On the ladder `τ_b = τ₀ ρ^b` (`1 < ρ`, `0 < τ₀ ≤ P`), if `P ≤ τ₀ ρ^K` then one
of the first `K + 1` bands (the first with `P ≤ τ_b`) has `τ_b/ρ ≤ P ≤ τ_b`. -/
theorem ladder_covers_within {ρ τ₀ P : ℝ} (hρ : 1 < ρ) (hτ : 0 < τ₀) (hP : τ₀ ≤ P) {K : ℕ}
    (hK : P ≤ τ₀ * ρ ^ K) : ∃ b ≤ K, τ₀ * ρ ^ b / ρ ≤ P ∧ P ≤ τ₀ * ρ ^ b := by
  classical
  have hρ0 : 0 < ρ := by linarith
  have hex : ∃ b : ℕ, P ≤ τ₀ * ρ ^ b := ⟨K, hK⟩
  refine ⟨Nat.find hex, Nat.find_min' hex hK, ?_, Nat.find_spec hex⟩
  rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | hpos
  · rw [h0, pow_zero, mul_one]
    exact (div_le_self hτ.le hρ.le).trans hP
  · obtain ⟨b, hb⟩ : ∃ b, Nat.find hex = b + 1 := ⟨Nat.find hex - 1, by omega⟩
    have hlt : ¬ P ≤ τ₀ * ρ ^ b := Nat.find_min hex (by omega)
    rw [hb, pow_succ, ← mul_assoc, mul_div_assoc, div_self hρ0.ne', mul_one]
    exact (not_le.mp hlt).le

/-- **THE LADDER COVERS EVERY TRIAL LENGTH.** On the ladder `τ_b = τ₀ ρ^b` (`1 < ρ`, `0 < τ₀ ≤ P`) some band has
`τ_b/ρ ≤ P ≤ τ_b`, i.e. `P/τ_b ∈ [1/ρ, 1]`. -/
theorem ladder_covers {ρ τ₀ P : ℝ} (hρ : 1 < ρ) (hτ : 0 < τ₀) (hP : τ₀ ≤ P) :
    ∃ b : ℕ, τ₀ * ρ ^ b / ρ ≤ P ∧ P ≤ τ₀ * ρ ^ b := by
  obtain ⟨K, hK⟩ := pow_unbounded_of_one_lt (P / τ₀) hρ
  rw [div_lt_iff₀ hτ] at hK
  have hK' : P ≤ τ₀ * ρ ^ K := by rw [mul_comm]; exact hK.le
  obtain ⟨b, -, hb⟩ := ladder_covers_within hρ hτ hP hK'
  exact ⟨b, hb⟩

/-- The ladder's clock rule on a finite ladder: if `P ≤ τ₀ ρ^K`, one of the first `K + 1` bands turns its previous trial
out of phase, `cos(θ_b P) ≤ 0` with `θ_b = ρπ/(2 τ_b)` (`1 < ρ ≤ 3`, `0 < τ₀ ≤ P`). -/
theorem ladder_clock_rule_within {ρ τ₀ P : ℝ} (hρ : 1 < ρ) (hρ3 : ρ ≤ 3) (hτ : 0 < τ₀) (hP : τ₀ ≤ P) {K : ℕ}
    (hK : P ≤ τ₀ * ρ ^ K) : ∃ b ≤ K, Real.cos (ρ * Real.pi / (2 * (τ₀ * ρ ^ b)) * P) ≤ 0 := by
  obtain ⟨b, hbK, hlo, hhi⟩ := ladder_covers_within hρ hτ hP hK
  exact ⟨b, hbK, band_clock_rule hρ.le hρ3 (mul_pos hτ (pow_pos (by linarith) b)) hlo hhi⟩

/-- **EVERY TRIAL LENGTH HAS A BAND THAT TURNS ITS PREVIOUS TRIAL OUT OF PHASE.** On a geometric ladder
`τ_b = τ₀ ρ^b` with `1 < ρ ≤ 3`, `0 < τ₀ ≤ P`, the clock `θ_b = ρπ/(2 τ_b)` turns some band's previous trial between a
quarter and three quarters of a turn: `cos(θ_b P) ≤ 0`. -/
theorem ladder_clock_rule {ρ τ₀ P : ℝ} (hρ : 1 < ρ) (hρ3 : ρ ≤ 3) (hτ : 0 < τ₀) (hP : τ₀ ≤ P) :
    ∃ b : ℕ, Real.cos (ρ * Real.pi / (2 * (τ₀ * ρ ^ b)) * P) ≤ 0 := by
  obtain ⟨b, hlo, hhi⟩ := ladder_covers hρ hτ hP
  exact ⟨b, band_clock_rule hρ.le hρ3 (mul_pos hτ (pow_pos (by linarith) b)) hlo hhi⟩

/-! ## What the turn costs the bell's amplitude -/

/-- **TWO TURNED OCCURRENCES ADD BY THE COSINE LAW.** A bell holding an item's two occurrences at real weights `x` (the
older, turned `φ` further) and `y`, both at the item's phasor (factored out), has squared amplitude
`x² + y² + 2 x y cos φ`. For `x, y ≥ 0` the turn that puts the previous trial out of phase for a tuned row
(`cos φ ≤ 0`) also shrinks the bell, from `x + y` unturned to at most `√(x² + y²)`: a reading gated by the bell's
amplitude hears it. -/
theorem turned_pair_sq (x y φ : ℝ) :
    ‖(x : ℂ) * exp ((φ : ℂ) * I) + (y : ℂ)‖ ^ 2 = x ^ 2 + y ^ 2 + 2 * x * y * Real.cos φ := by
  rw [Complex.sq_norm, Complex.normSq_apply]
  simp only [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im, zero_mul, sub_zero, add_zero]
  linear_combination x ^ 2 * Real.sin_sq_add_cos_sq φ

/-! ## The alternative: a radial saturation law keeps the phase -/

/-- **A RADIAL LAW COMMUTES WITH THE CLOCK'S TURN.** Rescaling the amplitude and turning by `θ` can be done in either
order. -/
theorem radial_rotate (h : ℝ → ℝ) (θ : ℝ) (z : ℂ) :
    radial h (exp ((θ : ℂ) * I) * z) = exp ((θ : ℂ) * I) * radial h z := by
  have hn : ‖exp ((θ : ℂ) * I) * z‖ = ‖z‖ := by rw [norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul]
  simp only [radial]
  rw [hn]
  ring

/-- A radial law sets the amplitude of a nonzero state to `|h |z||`. -/
theorem radial_norm (h : ℝ → ℝ) {z : ℂ} (hz : z ≠ 0) : ‖radial h z‖ = |h ‖z‖| := by
  have hn : 0 < ‖z‖ := norm_pos_iff.mpr hz
  rw [radial, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_div, abs_of_pos hn, div_mul_cancel₀ _ hn.ne']

/-- A radial law whose amplitude map is bounded by `K` on `[0, ∞)` keeps every state within `K`. -/
theorem radial_norm_le {h : ℝ → ℝ} {K : ℝ} (hK : ∀ r, 0 ≤ r → |h r| ≤ K) (z : ℂ) : ‖radial h z‖ ≤ K := by
  rcases eq_or_ne z 0 with rfl | hz
  · simp only [radial, mul_zero, norm_zero]
    exact (abs_nonneg _).trans (hK 0 le_rfl)
  · rw [radial_norm h hz]
    exact hK _ (norm_nonneg _)

/-- **A RADIAL SATURATION KEEPS THE PHASE.** Where the new amplitude `h |z|` is positive, a radial law leaves the unit
phasor `z/|z|` unchanged: a hard cap or any saturating amplitude law bounds a bell without touching its phase. -/
theorem radial_phasor (h : ℝ → ℝ) {z : ℂ} (hz : z ≠ 0) (hpos : 0 < h ‖z‖) :
    radial h z / (‖radial h z‖ : ℂ) = z / (‖z‖ : ℂ) := by
  have hn : 0 < ‖z‖ := norm_pos_iff.mpr hz
  have h1 : ((h ‖z‖ : ℝ) : ℂ) ≠ 0 := by exact_mod_cast hpos.ne'
  have h2 : ((‖z‖ : ℝ) : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  rw [radial_norm h hz, abs_of_pos hpos, radial, Complex.ofReal_div]
  field_simp

/-- The hard cap `min(|z|, K)` (`K ≥ 0`) keeps every state within `K`. -/
theorem radial_cap_norm_le {K : ℝ} (hK : 0 ≤ K) (z : ℂ) : ‖radial (fun r => min r K) z‖ ≤ K :=
  radial_norm_le (fun r hr => by rw [abs_of_nonneg (le_min hr hK)]; exact min_le_right r K) z

/-- The hard cap `min(|z|, K)` (`K > 0`) keeps the phase of every nonzero state. -/
theorem radial_cap_phasor {K : ℝ} (hK : 0 < K) {z : ℂ} (hz : z ≠ 0) :
    radial (fun r => min r K) z / (‖radial (fun r => min r K) z‖ : ℂ) = z / (‖z‖ : ℂ) :=
  radial_phasor _ hz (lt_min (norm_pos_iff.mpr hz) hK)

/-! ## Bounded theorem-graph surface -/

def node_addRun_ge_count : NodeMeta :=
  { decl := ``addRun_ge_count, rung := 0, kind := .proven, root := .mathematics,
    title := "THE PILE-UP: an additive bell (the phase organ as built) is the plain sum of its strikes, so when no strike's part along a unit direction w is negative it is at least |S| a c for the |S| strikes with part at least c: it grows linearly in the count of aligned strikes, with no ceiling (addRun_ge_count_rest: at least a (|S| c - E) when the other strikes' parts sum to at least -E, as in a long-running bell whose oldest strikes the clock has turned away)",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["the bank in discrete presentations: one strike map, then one tick z -> l e^(i theta) z of decay and the presentation-locked clock (model; dynamics.py's lit-gated channel and phase_tick, the strike's lit-time decay folded into the tick)",
      "the phase organ's additive strike z -> z + a s u: a the full deposit, s the gate's strength, u the slot's unit phasor (model; DESIGN 11.193)"] }

def node_design_interference_64 : NodeMeta :=
  { decl := ``design_interference_64, rung := 0, kind := .proven, root := .mathematics,
    title := "THE AS-BUILT CLOCK IS TOO SLOW AT 64 BACK: with theta_b = pi/(2 tau_b) the bands of e-fold 162 and 486 turn pi (65/162)/2 and pi (65/486)/2 per 65-presentation trial, so a row tuned to the current occurrence reads the previous trial's at a cosine of at least 0.80 and 0.97: phase removes at most a fifth of that interference",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["the as-built clock theta_b = pi/(2 tau_b) per presentation (pi/(4 3^b), tau_b = 2 3^b) and a trial of P = 65 presentations at 64 back (model constants; DESIGN 11.195 (b))",
      "a complex row tuned to the current occurrence reads the previous trial's at the cosine of the clock's turn per trial (model: a linear read Re(conj w z) of the bell; tuned_previous, PhaseRead's read_tuned; the organism's read_phase reads a radial law of each bell instead)"] }

def node_relaxRun_eq_sum : NodeMeta :=
  { decl := ``relaxRun_eq_sum, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BOUNDED SUPERPOSITION: a relaxing bell (the soft ceiling) under the presentation-locked clock is the sum of every past strike at exactly its own phase plus the clock's turn since, B w_t (l e^(i theta))^(n - t) u_t, with real weights w_t = f s_t prod_{t<k<n} (1 - f s_k), nonnegative for strike fractions f s in [0, 1] (relaxWeight_nonneg): the pull toward the ceiling only rescales old strikes by real factors, it never turns or mixes their phases",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["the bank in discrete presentations: one strike map, then one tick z -> l e^(i theta) z of decay and the presentation-locked clock (model; dynamics.py's lit-gated channel and phase_tick, the strike's lit-time decay folded into the tick)",
      "the as-built relaxing strike z -> (1 - f s) z + f s B u, the fraction f s of the way to the ceiling B u (model; SoftCeilingBank's step)"] }

def node_relaxWeight_sum : NodeMeta :=
  { decl := ``relaxWeight_sum, rung := 0, kind := .proven, root := .mathematics,
    title := "THE WEIGHTS' BUDGET: the relaxing bell's weights on its strikes telescope to 1 - prod_{t<n} (1 - f s_t), at most 1 for strike fractions f s in [0, 1]",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["the as-built relaxing strike z -> (1 - f s) z + f s B u, the fraction f s of the way to the ceiling B u (model; SoftCeilingBank's step)"] }

def node_relaxRun_norm_le : NodeMeta :=
  { decl := ``relaxRun_norm_le, rung := 0, kind := .proven, root := .mathematics,
    title := "THE CEILING UNDER ANY GATE AND ANY CLOCK: for 0 <= l <= 1, B >= 0, strike fractions f s in [0, 1] and phasors of modulus at most 1, a relaxing bell under the presentation-locked clock stays within B (indeed within B (1 - prod (1 - f s_t))) for every gate pattern and every clock angle",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["the bank in discrete presentations: one strike map, then one tick z -> l e^(i theta) z of decay and the presentation-locked clock (model; dynamics.py's lit-gated channel and phase_tick, the strike's lit-time decay folded into the tick)",
      "the as-built relaxing strike z -> (1 - f s) z + f s B u, the fraction f s of the way to the ceiling B u (model; SoftCeilingBank's step)"] }

def node_relax_eq_add_of_once : NodeMeta :=
  { decl := ``relax_eq_add_of_once, rung := 0, kind := .proven, root := .mathematics,
    title := "A SLOT STRUCK AT MOST ONCE IS THE SAME IN BOTH BANKS: a slot struck at most once before the reading has exactly the same relaxing bell as additive bell of deposit a = f B, under any clock (strike by strike, relaxWeight_of_quiet: a strike with no own strike after it weighs f s_t in both); a slot struck more often differs only through its repeated strikes, each older strike attenuated by 1 - f s per later own strike (relax_sub_add_norm_le bounds the difference), so the repair changes the context's older occurrences too",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["the bank in discrete presentations: one strike map, then one tick z -> l e^(i theta) z of decay and the presentation-locked clock (model; dynamics.py's lit-gated channel and phase_tick, the strike's lit-time decay folded into the tick)",
      "the phase organ's additive strike z -> z + a s u: a the full deposit, s the gate's strength, u the slot's unit phasor (model; DESIGN 11.193)",
      "the as-built relaxing strike z -> (1 - f s) z + f s B u, the fraction f s of the way to the ceiling B u (model; SoftCeilingBank's step)",
      "the two banks compared at the same gate pattern with the additive deposit a = f B (model choice; as built a lit time of channel integral G deposits G B additively and moves the relaxing bell 1 - e^(-G) of the way, so each as-built additive deposit is up to 1.15 times f B)"] }

def node_clock_rule : NodeMeta :=
  { decl := ``clock_rule, rung := 0, kind := .proven, root := .mathematics,
    title := "THE FASTER CLOCK'S RULE: for 1 <= rho <= 3 and x in [1/rho, 1], cos(rho pi x/2) <= 0: a band whose trial length is the fraction x of its e-fold, clocked at rho quarter turns per e-fold, turns its previous trial between a quarter and three quarters of a turn, so a tuned linear row never reads it positively (at 64 back, rho = 3: the band of 162 turns 108 degrees per trial, clock_rule_64)",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["the clock theta_b = rho pi/(2 tau_b) per presentation, so a trial of P presentations turns band b by rho pi x/2 with x = P/tau_b (design rule; DESIGN 11.197)",
      "a complex row tuned to the current occurrence reads the previous trial's at the cosine of the clock's turn per trial (model: a linear read Re(conj w z) of the bell; tuned_previous, PhaseRead's read_tuned; the organism's read_phase reads a radial law of each bell instead)"] }

def node_ladder_clock_rule : NodeMeta :=
  { decl := ``ladder_clock_rule, rung := 0, kind := .proven, root := .mathematics,
    title := "EVERY TRIAL LENGTH HAS A BAND THAT TURNS ITS PREVIOUS TRIAL OUT OF PHASE: on a geometric ladder tau_b = tau_0 rho^b (1 < rho <= 3) clocked at theta_b = rho pi/(2 tau_b), every trial length P >= tau_0 has a band with cos(theta_b P) <= 0 (on a finite ladder, one of the first K + 1 bands when P <= tau_0 rho^K: ladder_clock_rule_within)",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["the bands' e-folds on a geometric ladder tau_b = tau_0 rho^b with the clock theta_b = rho pi/(2 tau_b) per presentation (design rule; DESIGN 11.197)",
      "a fixed trial length P (model)",
      "a complex row tuned to the current occurrence reads the previous trial's at the cosine of the clock's turn per trial (model: a linear read Re(conj w z) of the bell; tuned_previous, PhaseRead's read_tuned; the organism's read_phase reads a radial law of each bell instead)"] }

def node_radial_phasor : NodeMeta :=
  { decl := ``radial_phasor, rung := 0, kind := .proven, root := .mathematics,
    title := "A RADIAL SATURATION KEEPS THE PHASE: a law rescaling a state's amplitude to h(|z|) > 0 (a hard cap, or any saturating amplitude law) leaves its unit phasor z/|z| unchanged, and it commutes with the clock's turn (radial_rotate)",
    paper := "BoundedPhaseBank.lean; SoftCeilingBank, PhaseRead; DESIGN 11.195 (b), 11.197",
    imports := ["a radial saturation law z -> (h |z|/|z|) z applied to the bell's state: a hard cap or any saturating amplitude law (model of an alternative repair)"] }

end Foundation.Rung0.BoundedPhaseBank
