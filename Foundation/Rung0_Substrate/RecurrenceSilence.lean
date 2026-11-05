/-
Rung 0 (a substrate design, stated over its own representation) — RECURRENCE IS SILENT ONLY IN A BELL THAT NEITHER
TURNS NOR DECAYS BETWEEN REPEATS: A RELAXING STRIKE HOLDS A RECURRING ITEM'S STILL BELL AT THE CEILING WHATEVER ITS
STRENGTH, WHERE ANY TURN OR DECAY OVER THE GAP LEAVES NO STATE AT REST UNDER TWO STRENGTHS, A TURN MAKES THE STEADY
AMPLITUDE FOLLOW THE STRENGTH, AND SO DOES DECAY AT THE MODEL'S NUMBERS; A HELD AMPLITUDE'S DEVIATION FROM THE READING'S
SLOW AVERAGE FADES EXACTLY AS (1 - α)^n, SO THE SHARED AVERAGE SETS THE DEPTH LIMIT AND A BAND'S OWN AVERAGE LIFTS IT AT
THE PRICE OF CROWDING; AND A RAW READ, WITH NO AVERAGE, HEARS EVERY LOUD RECURRING FILLER.

DESIGN 11.197 (the phase organ repaired: bounded strikes and a faster clock, tried first in a standalone model of the
slot bank, d389) and 11.197 (b) (the model's second round: the reading's horizon and the crowding), read with 11.187
(AdaptationHorizon: the reading's one shared slow average caps a strike's readable span near 179 onsets, however slow
the bell) and 11.188 (a slow average per band, and the crowding it brings). Companion to BoundedPhaseBank (the relaxing
strike under the presentation-locked clock stays under the ceiling under any gate and any clock). The model found:
(1) THE CLOCK TURNS RECURRENCE INTO NOVELTY. In the vocabulary world (16 recurring fillers, struck at the write gate's
strengths 0.4-1.0 as measured) the context's share of the deviation reading at 64 back fell from 0.121 with no clock to
0.100, 0.090, 0.077 at clock speeds k = 1, 2, 3, and to 0.009 with one quarter turn per trial (the event clock).
(2) THE READING'S SHARED SLOW AVERAGE WAS THE DEPTH LIMIT. With α = 1/100 every arm was at chance at 256 back; per-band
averages read 0.96-0.98 there, at the price of the previous trial's context crowding the current one at 64 back.
(3) A raw read of the complex state (no slow average; d387's) reaches far where items are distinct and drowns where
they recur (0.25-0.30; the context's share 0.003).

THE MODEL. One bell `z : ℂ` of a recurring item's row (`v` the slot's unit phasor, `C` the ceiling). At each repeat
the item's RELAXING strike moves the bell the fraction `a ∈ (0, 1]` of the way to the ceiling, `z ↦ (1 − a) z + a C v`
(the as-built soft ceiling: SoftCeilingBank's strike with `h g = a`, decay negligible while lit; in d389 `a = s F`, `s`
the write gate's strength and `F = 1/4` the strike fraction, so a filler's `a` lies in `[0.1, 0.25]`; `a` is called the
strike's strength below). Over the gap to the next repeat the clock turns the bell and it decays, by one complex factor
`q = l e^{iθ}` (`0 ≤ l ≤ 1`: a pure turn `e^{iθ}`, a pure decay `l`, or a still bell, `q = 1`). In d389 the gap factor
over `g` presentations in band `b` is `e^{−g/τ_b + i g ω_b}` (`τ_b = 2 · 3^b`; `ω_b = k π/(2 τ_b)` under the band clock
of speed `k`, 0 with no clock; the event clock instead turns every bell a quarter turn at each trial's start): every
band decays over a filler's gap, so no band of the model is still. One recurrence is
`recur q a C v z = q ((1 − a) z + a C v)`; its fixed point is `steady q a C v = q a C v/(1 − q (1 − a))`. The organism
reads each bell's amplitude DEVIATION from a slow average of that amplitude (organism.py `_read_bells`:
`(|z| − m)/σ`, floored, pooled per band; the floor, `σ` and the pools are not modelled): `avg α A n` is that average
for an amplitude held at `A` (measured from the level where the average had settled), from 0, moving the fraction `α`
of the way per presentation (`α = 1/100` shared by every band as built; `adapt_clock` `k` gives band `b` its own
`α_b = min(1/100, k r_b)` after a running-mean start: `1/1458` in the slowest band at `k = 1/3`, `r_b = 1/486`). The
reading at an onset comes before that onset's update (organism.py `_gain_onset`; d389 reads before the target's
onset), so a strike made `D` presentations back is read after `D − 1` updates (AdaptationHorizon's indexing): 127 at
128 back. The previous trial's context was struck one trial (`D + 1` presentations: 65 at 64 back, 129 at 128 back)
before the current one, so at the same reading it has been through that many more updates. A RAW read hears the complex
bank state `x : Fin N → ℂ` itself; the item `i`'s share of it is the power fraction `|x i|²/Σⱼ |x j|²`.

WHAT IS PROVEN (kernel-checked; Mathlib only; self-contained; no new axiom, no sorry):
* `recur_eq`, `recur_sub`, `recur_contract`: one recurrence is affine, `q (1 − a) z + q a C v`; two states one
  recurrence later differ by `q (1 − a)` times their difference, so for `‖q‖ ≤ 1`, `0 < a ≤ 1` it contracts every
  distance by exactly `‖q‖ (1 − a) < 1` (`factor_lt_one`: and then `q (1 − a) ≠ 1`).
* `steady_fixed`, `rest_unique`: if `q (1 − a) ≠ 1`, `steady q a C v` is a fixed point of the recurrence, and the
  only one.
* `recur_iterate_tendsto` (THE STEADY STATE): for `‖q‖ ≤ 1`, `0 < a ≤ 1` the `n`-th recurrence from any start `z₀`
  lies at distance exactly `(‖q‖ (1 − a))^n ‖z₀ − z*‖` from `z* = steady q a C v`, and the iterates tend to `z*`: an
  item that recurs with the same strength and gap settles at its steady state whatever its bell held before.
* `steady_no_turn` (SILENT IN A STILL BELL), `ceiling_held`: in a bell that neither turns nor decays between repeats
  (`q = 1`) the steady state is exactly the ceiling `C v` for every strength `a > 0`, and a strike of every strength
  leaves the ceiling where it is: a bell held at the ceiling stays there under any sequence of strengths, so its
  amplitude is steady and its deviation from a settled average vanishes.
* `common_rest_iff` (ONLY A STILL BELL RESTS UNDER TWO STRENGTHS), `common_rest_ceiling`: for any gap factor `q ≠ 0`
  (a turn, a decay, or both), two different strengths and `C v ≠ 0`, some state is left in place by both recurrences
  iff `q = 1`, and any such state is the ceiling `C v`: an item recurring at fluctuating strengths can rest only in a
  bell that neither turns nor decays between its repeats.
* `steady_norm_sq_turn`, `turn_denom`: under a pure turn `q = e^{iθ}` (`‖v‖ = 1`) the steady state's squared
  amplitude is `‖z*‖² = C² a²/(a² + 2 (1 − a)(1 − cos θ))`, from `‖1 − e^{iθ} (1 − a)‖² = a² + 2 (1 − a)(1 − cos θ)`.
* `turn_unsilences` (A TURN MAKES THE STRENGTH AUDIBLE): for `cos θ ≠ 1`, `C > 0`, `‖v‖ = 1` the steady amplitude is
  strictly increasing in the strength on `(0, 1]`, so two different strengths in `(0, 1]` leave two different
  amplitudes. `silent_iff`: the steady amplitude is `C` at every strength in `(0, 1]` iff `cos θ = 1` (the bell turns
  by whole turns only). `no_common_rest` (the pure-turn case of `common_rest_iff`): with such a turn no state is left in
  place by two different strengths, so a bell whose item recurs at fluctuating strengths never rests.
* `steady_decay_no_turn`, `decay_spread`, `decay_audible` (DECAY ALONE IS AUDIBLE): a pure decay `q = l`
  (`0 ≤ l ≤ 1`; `0 < a ≤ 1`, `C ≥ 0`, `‖v‖ = 1`) leaves the steady amplitude `C l a/(1 − l (1 − a)) ≤ C`, and two
  strengths' steady amplitudes differ by exactly `C l (1 − l)(a₂ − a₁)/((1 − l (1 − a₁))(1 − l (1 − a₂)))`: the factor
  `1 − l` stands against denominators `(1 − l) + l aᵢ` that are themselves small for weak strikes, so decay is weak
  only where `1 − l` is small against the strengths, not merely where `l` is near 1. For every `l ∈ [0.6, 0.97]` the
  strengths 0.1 and 0.25 (d389's filler extremes) leave steady amplitudes more than 2 apart under the ceiling 16
  (`decay_audible`; in d389 `l = e^{−g/τ_b}` is in that range in the band of 162 presentations over gaps of 5 to 82
  and in the slowest band, 486, over gaps of 15 to 248, a filler's mean gap being about 16; the reading's thermal
  spread there is about 0.1).
* `gap_denom`, `steady_norm_sq` (THE MODEL'S GAP: A TURN AND A DECAY TOGETHER): under `q = l e^{iθ}` (`l ≥ 0`,
  `‖v‖ = 1`) the steady state's squared amplitude is `C² l² a²/((1 − l (1 − a))² + 2 l (1 − a)(1 − cos θ))`: the pure
  turn (`l = 1`) and the pure decay (`θ = 0`) are its two edges, and a turn adds `2 l (1 − a)(1 − cos θ)` to what decay
  alone leaves in the denominator.
* `avg_closed`, `deviation_held` (THE AVERAGE CATCHES UP), `crowding_ratio`: the slow average of an amplitude held at
  `A` is `A (1 − (1 − α)^n)` after `n` presentations, so the deviation `A − avg` is exactly `A (1 − α)^n`: it fades
  geometrically at the average's own rate, whatever the bell (AdaptationHorizon's exact case, a permanent bell; its
  `deviation_le` bounds a decaying one by the same `(1 − α)^n`); and a deviation `P` updates older is exactly
  `(1 − α)^P` times the younger one (held amplitudes struck alike).
* `shared_horizon_128`, `slow_band_horizon_128`, `kept_128` (THE DEPTH LIMIT AND THE CROWDING): `0.99^127 < 0.28`,
  `0.99^129 < 0.28`, `0.99^65 < 0.53`, and `0.91 < (1457/1458)^127`, `0.91 < (1457/1458)^129`,
  `0.95 < (1457/1458)^65` (the last three by Bernoulli, `(1 − 1/1458)^n ≥ 1 − n/1458`); so a held context 128 back
  (read after 127 updates) keeps under 28% of its deviation with the shared average and over 91% with the slowest
  band's own, and at 64 back the previous trial's context (65 updates older) keeps under 53% of the current one's
  deviation with the shared average but over 95% with its band's own: the crowding (at 128 back, 129 updates older:
  under 28% against over 91%).
* `raw_share_le` (A RAW READ HEARS EVERY LOUD BELL): if `V` other bells (a finset `L` of indices without `i`) each
  have amplitude at least `C ≥ 0`, the item `i`'s share of the raw read is at most `‖x i‖²/(‖x i‖² + V C²)`.
  `raw_share_vocab`, `vocab_context_share`: `4²/(4² + 16 · 16²) < 0.004`, so a context at amplitude at most 4 among 16
  fillers at the ceiling 16 takes under 0.004 of the raw read.
* Helpers: `ratio_lt` (the monotonicity's algebra).

WHAT IT DOES NOT SAY. One bell per item and one map per repeat (the strike, then the gap's turn and decay), no noise in
the bells; the convergence and the steady states are for one fixed strength and gap. The vocabulary world's strengths
vary (0.4-1.0) and so do a filler's gaps; for varying strengths only the dichotomy is shown (in a still bell, `q = 1`,
the ceiling is a rest of every strength, `ceiling_held`; under every other gap factor no state rests under two
strengths, `common_rest_iff`), not the size of the amplitude fluctuation, nor the deviation the reading then hears, nor
the context shares 11.197 measured (0.121, 0.100, 0.090, 0.077, 0.009: measurements of the model, d389, not derived
here). The still bell is an idealization no band of d389 meets: its bells decay over every gap, so the fillers of its
no-clock arm do not rest either (`common_rest_iff`), and what its clocks changed is what a turn adds to decay
(`steady_norm_sq`), not sound against silence. The reading is reduced to a held amplitude's distance from its slow
average: no thermal noise, floor, `σ`, pooling or prior, and a bell that decays keeps less than `deviation_held` says
(AdaptationHorizon's `deviation_le`, cited, not restated). The 127, 65 and 129 updates are the vocabulary world's 128
back and its trial lengths at 64 and 128 back, taken as given. The raw read's bound needs every filler at
amplitude at least `C`: in d389 the fillers sit below the ceiling (a relaxing strike never passes it, and they decay
over the gap), so the 0.004 at `C = 16` is the share of the idealized state with the fillers at the ceiling, not a
bound on the share d389 measured (0.003, of a floored read pooled per band and normalized over the bands); any other
bells are dropped (they only add power). Which physical event should tick the clock so that it never turns between a
recurring item's repeats (11.197 (b)'s H4 failed with a quarter turn at each trial's start: across trials the repeats
still turn; and by `common_rest_iff` a clock that never turned between repeats would still leave the bells' decay over
the gap), and whether per-band averages help in the organism's vocabulary world, are design questions and experiments,
not theorems here. Nothing here says the organism runs this map.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.RecurrenceSilence

open Foundation.Meta
open Complex Filter
open scoped Topology

/-! ## The model -/

/-- One recurrence of an item in its bell: the relaxing strike of fraction `a` toward the ceiling `C v`
(`z ↦ (1 − a) z + a C v`), then the clock's turn and the bell's decay over the gap to the next repeat, the complex
factor `q = l e^{iθ}`. -/
noncomputable def recur (q : ℂ) (a C : ℝ) (v z : ℂ) : ℂ := q * (((1 - a : ℝ) : ℂ) * z + ((a * C : ℝ) : ℂ) * v)

/-- Its fixed point `q a C v/(1 − q (1 − a))`: the steady state of an item that recurs with the same strength and
gap. -/
noncomputable def steady (q : ℂ) (a C : ℝ) (v : ℂ) : ℂ := q * ((a * C : ℝ) : ℂ) * v / (1 - q * ((1 - a : ℝ) : ℂ))

/-- The reading's slow average of an amplitude held at `A`: it starts at 0 and moves the fraction `α` of the way to
`A` per presentation. -/
def avg (α A : ℝ) : ℕ → ℝ
  | 0 => 0
  | n + 1 => avg α A n + α * (A - avg α A n)

/-! ## Recurrence and the turn -/

/-- One recurrence is affine: the factor `q (1 − a)` times the state, plus the strike's push `q a C v`. -/
theorem recur_eq (q : ℂ) (a C : ℝ) (v z : ℂ) :
    recur q a C v z = q * ((1 - a : ℝ) : ℂ) * z + q * ((a * C : ℝ) : ℂ) * v := by
  unfold recur; ring

/-- Two states, one recurrence later, differ by `q (1 − a)` times their difference. -/
theorem recur_sub (q : ℂ) (a C : ℝ) (v z w : ℂ) :
    recur q a C v z - recur q a C v w = (q * ((1 - a : ℝ) : ℂ)) * (z - w) := by
  unfold recur; ring

/-- For a bell that does not grow between repeats (`‖q‖ ≤ 1`) and a strike of strength `0 < a ≤ 1`, the factor
`q (1 − a)` has modulus `‖q‖ (1 − a) < 1`; in particular it is not 1. -/
theorem factor_lt_one {q : ℂ} {a : ℝ} (hq : ‖q‖ ≤ 1) (ha0 : 0 < a) (ha1 : a ≤ 1) :
    ‖q * ((1 - a : ℝ) : ℂ)‖ = ‖q‖ * (1 - a) ∧ ‖q‖ * (1 - a) < 1 ∧ q * ((1 - a : ℝ) : ℂ) ≠ 1 := by
  have hp : ‖q * ((1 - a : ℝ) : ℂ)‖ = ‖q‖ * (1 - a) := by
    rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg (by linarith)]
  have hlt : ‖q‖ * (1 - a) < 1 := by
    have h := mul_le_mul_of_nonneg_right hq (show (0 : ℝ) ≤ 1 - a by linarith)
    linarith
  refine ⟨hp, hlt, fun h => ?_⟩
  rw [h, norm_one] at hp
  linarith

/-- **ONE RECURRENCE CONTRACTS.** Two states, one recurrence later, differ by `q (1 − a)` times their difference; for a
bell that does not grow between repeats (`‖q‖ ≤ 1`) and a strike of strength `0 < a ≤ 1` the recurrence shrinks every
distance by exactly the factor `‖q‖ (1 − a) < 1`. -/
theorem recur_contract {q : ℂ} {a : ℝ} (hq : ‖q‖ ≤ 1) (ha0 : 0 < a) (ha1 : a ≤ 1) (C : ℝ) (v z w : ℂ) :
    recur q a C v z - recur q a C v w = (q * ((1 - a : ℝ) : ℂ)) * (z - w) ∧
      ‖recur q a C v z - recur q a C v w‖ = ‖q‖ * (1 - a) * ‖z - w‖ ∧ ‖q‖ * (1 - a) < 1 := by
  obtain ⟨hp, hlt, -⟩ := factor_lt_one hq ha0 ha1
  exact ⟨recur_sub q a C v z w, by rw [recur_sub, norm_mul, hp], hlt⟩

/-- **THE STEADY STATE IS A FIXED POINT.** If `q (1 − a) ≠ 1`, one recurrence leaves `steady q a C v` where it was. -/
theorem steady_fixed {q : ℂ} {a : ℝ} (h : q * ((1 - a : ℝ) : ℂ) ≠ 1) (C : ℝ) (v : ℂ) :
    recur q a C v (steady q a C v) = steady q a C v := by
  have hd : 1 - q * ((1 - a : ℝ) : ℂ) ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  have hY := div_mul_cancel₀ (q * ((a * C : ℝ) : ℂ) * v) hd
  rw [recur_eq]
  unfold steady
  linear_combination -hY

/-- **ONLY ONE REST.** If `q (1 − a) ≠ 1`, a state that one recurrence leaves where it was is the steady state. -/
theorem rest_unique {q : ℂ} {a : ℝ} (h : q * ((1 - a : ℝ) : ℂ) ≠ 1) (C : ℝ) (v : ℂ) {z : ℂ}
    (hz : recur q a C v z = z) : z = steady q a C v := by
  have e := recur_sub q a C v z (steady q a C v)
  rw [hz, steady_fixed h] at e
  have h0 : (1 - q * ((1 - a : ℝ) : ℂ)) * (z - steady q a C v) = 0 := by linear_combination e
  rcases mul_eq_zero.mp h0 with h1 | h1
  · exact absurd (sub_eq_zero.mp h1).symm h
  · exact sub_eq_zero.mp h1

/-- **THE STEADY STATE.** For a bell that does not grow between repeats (`‖q‖ ≤ 1`) and a strike of strength
`0 < a ≤ 1`, the `n`-th recurrence from any start `z₀` lies at distance exactly `(‖q‖ (1 − a))^n ‖z₀ − z*‖` from the
steady state `z* = steady q a C v`, so the iterates tend to it: an item that recurs with the same strength and gap
settles at its steady state whatever its bell held before. -/
theorem recur_iterate_tendsto {q : ℂ} {a : ℝ} (hq : ‖q‖ ≤ 1) (ha0 : 0 < a) (ha1 : a ≤ 1) (C : ℝ) (v z₀ : ℂ) :
    (∀ n : ℕ, ‖(recur q a C v)^[n] z₀ - steady q a C v‖ = (‖q‖ * (1 - a)) ^ n * ‖z₀ - steady q a C v‖) ∧
      Tendsto (fun n : ℕ => (recur q a C v)^[n] z₀) atTop (𝓝 (steady q a C v)) := by
  obtain ⟨hp, hlt, hne⟩ := factor_lt_one hq ha0 ha1
  have hfix := steady_fixed hne C v
  have hit : ∀ n : ℕ, (recur q a C v)^[n] z₀ - steady q a C v
      = (q * ((1 - a : ℝ) : ℂ)) ^ n * (z₀ - steady q a C v) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have e := recur_sub q a C v ((recur q a C v)^[n] z₀) (steady q a C v)
      rw [hfix, ih] at e
      rw [Function.iterate_succ_apply', e]
      ring
  have hnorm : ∀ n : ℕ, ‖(recur q a C v)^[n] z₀ - steady q a C v‖
      = (‖q‖ * (1 - a)) ^ n * ‖z₀ - steady q a C v‖ := fun n => by
    rw [hit, norm_mul, norm_pow, hp]
  refine ⟨hnorm, ?_⟩
  have hpow : Tendsto (fun n : ℕ => (q * ((1 - a : ℝ) : ℂ)) ^ n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_norm_lt_one (by rw [hp]; exact hlt)
  have hlim := (hpow.mul_const (z₀ - steady q a C v)).const_add (steady q a C v)
  rw [zero_mul, add_zero] at hlim
  have hfun : (fun n : ℕ => (recur q a C v)^[n] z₀)
      = fun n : ℕ => steady q a C v + (q * ((1 - a : ℝ) : ℂ)) ^ n * (z₀ - steady q a C v) := by
    funext n
    rw [← hit n]
    ring
  rw [hfun]
  exact hlim

/-- **A BELL AT THE CEILING STAYS THERE.** In a bell that neither turns nor decays between repeats (`q = 1`), a strike
of every strength `a` leaves the ceiling `C v` where it is: an item held at the ceiling stays there whatever the
sequence of strengths it recurs at. -/
theorem ceiling_held (a C : ℝ) (v : ℂ) : recur 1 a C v ((C : ℂ) * v) = (C : ℂ) * v := by
  unfold recur; push_cast; ring

/-- **SILENT IN A STILL BELL.** In a bell that neither turns nor decays between repeats (`q = 1`), the steady state of
a recurring item is exactly the ceiling `C v` for every strength `a > 0`: the item sits at the ceiling whatever its
strength, so its amplitude is steady and its deviation from a settled slow average vanishes. Only `q = 1` does this
(`common_rest_iff`): a decay over the gap breaks it as a turn does. -/
theorem steady_no_turn {a : ℝ} (ha : 0 < a) (C : ℝ) (v : ℂ) : steady 1 a C v = (C : ℂ) * v := by
  have ha' : (a : ℂ) ≠ 0 := by exact_mod_cast ha.ne'
  have hd : (1 : ℂ) - 1 * ((1 - a : ℝ) : ℂ) = (a : ℂ) := by push_cast; ring
  rw [steady, hd, Complex.ofReal_mul, div_eq_iff ha']
  ring

/-- **TWO STRENGTHS SHARE ONLY THE CEILING.** For a gap factor `q ≠ 0` and two different strengths, a state left in
place by both recurrences is the ceiling `C v`. -/
theorem common_rest_ceiling {q : ℂ} (hq : q ≠ 0) {a₁ a₂ : ℝ} (hne : a₁ ≠ a₂) (C : ℝ) (v : ℂ) {z : ℂ}
    (h1 : recur q a₁ C v z = z) (h2 : recur q a₂ C v z = z) : z = (C : ℂ) * v := by
  have hd : q * ((a₂ - a₁ : ℝ) : ℂ) * (z - (C : ℂ) * v) = 0 := by
    rw [recur_eq] at h1 h2
    push_cast at h1 h2 ⊢
    linear_combination h1 - h2
  have hq' : q * ((a₂ - a₁ : ℝ) : ℂ) ≠ 0 :=
    mul_ne_zero hq (Complex.ofReal_ne_zero.mpr (sub_ne_zero.mpr (Ne.symm hne)))
  exact sub_eq_zero.mp ((mul_eq_zero.mp hd).resolve_left hq')

/-- **ONLY A STILL BELL RESTS UNDER TWO STRENGTHS.** For any gap factor `q ≠ 0` (a turn, a decay, or both), two
different strengths `a₁ ≠ a₂` and a ceiling `C v ≠ 0`, some state is left in place by both recurrences if and only if
`q = 1`: an item that recurs at fluctuating strengths can rest only in a bell that neither turns nor decays between its
repeats, and then only at the ceiling (`common_rest_ceiling`). -/
theorem common_rest_iff {q : ℂ} (hq : q ≠ 0) {a₁ a₂ : ℝ} (hne : a₁ ≠ a₂) {C : ℝ} (hC : C ≠ 0) {v : ℂ} (hv : v ≠ 0) :
    (∃ z : ℂ, recur q a₁ C v z = z ∧ recur q a₂ C v z = z) ↔ q = 1 := by
  constructor
  · rintro ⟨z, h1, h2⟩
    have hz := common_rest_ceiling hq hne C v h1 h2
    rw [hz, recur_eq] at h1
    have hCv : (C : ℂ) * v ≠ 0 := mul_ne_zero (Complex.ofReal_ne_zero.mpr hC) hv
    have h0 : (q - 1) * ((C : ℂ) * v) = 0 := by
      push_cast at h1
      linear_combination h1
    exact sub_eq_zero.mp ((mul_eq_zero.mp h0).resolve_right hCv)
  · rintro rfl
    exact ⟨(C : ℂ) * v, ceiling_held a₁ C v, ceiling_held a₂ C v⟩

/-- Under a pure turn the steady state's denominator has `‖1 − e^{iθ} (1 − a)‖² = a² + 2 (1 − a)(1 − cos θ)`. -/
theorem turn_denom (θ a : ℝ) :
    ‖1 - exp ((θ : ℂ) * I) * ((1 - a : ℝ) : ℂ)‖ ^ 2 = a ^ 2 + 2 * (1 - a) * (1 - Real.cos θ) := by
  rw [Complex.sq_norm, Complex.normSq_apply]
  simp only [Complex.sub_re, Complex.sub_im, Complex.one_re, Complex.one_im, Complex.mul_re, Complex.mul_im,
    Complex.ofReal_re, Complex.ofReal_im, Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im]
  linear_combination (1 - a) ^ 2 * Real.sin_sq_add_cos_sq θ

/-- **THE STEADY AMPLITUDE UNDER A TURN.** With a pure turn `q = e^{iθ}` between repeats (no decay) and a unit phasor
`v`, the steady state's squared amplitude is `C² a²/(a² + 2 (1 − a)(1 − cos θ))`, for every strength `a` and ceiling
`C`: `C²` at a full strike (`a = 1`) and with no turn (`cos θ = 1`); under a turn, smaller the weaker the strike
(`turn_unsilences`). With decay as well: `steady_norm_sq`. -/
theorem steady_norm_sq_turn (θ a C : ℝ) {v : ℂ} (hv : ‖v‖ = 1) :
    ‖steady (exp ((θ : ℂ) * I)) a C v‖ ^ 2 = C ^ 2 * a ^ 2 / (a ^ 2 + 2 * (1 - a) * (1 - Real.cos θ)) := by
  rw [steady, norm_div, div_pow, turn_denom, norm_mul, norm_mul, hv, Complex.norm_exp_ofReal_mul_I,
    Complex.norm_real, Real.norm_eq_abs, mul_one, one_mul, sq_abs]
  ring

/-- The monotonicity's algebra: for `0 < a₁ < a₂ ≤ 1`, `k > 0` and `C > 0`,
`C² a₁²/(a₁² + 2 (1 − a₁) k) < C² a₂²/(a₂² + 2 (1 − a₂) k)` (the difference of the cross products is
`2 C² k (a₂ − a₁)(a₁ + a₂ − a₁ a₂) > 0`). -/
theorem ratio_lt {a₁ a₂ k C : ℝ} (h1 : 0 < a₁) (h12 : a₁ < a₂) (h2 : a₂ ≤ 1) (hk : 0 < k) (hC : 0 < C) :
    C ^ 2 * a₁ ^ 2 / (a₁ ^ 2 + 2 * (1 - a₁) * k) < C ^ 2 * a₂ ^ 2 / (a₂ ^ 2 + 2 * (1 - a₂) * k) := by
  have hD1 : 0 < a₁ ^ 2 + 2 * (1 - a₁) * k := by
    have h3 := mul_nonneg (show (0 : ℝ) ≤ 1 - a₁ by linarith) hk.le
    have h4 := pow_pos h1 2
    linarith
  have hD2 : 0 < a₂ ^ 2 + 2 * (1 - a₂) * k := by
    have h3 := mul_nonneg (show (0 : ℝ) ≤ 1 - a₂ by linarith) hk.le
    have h4 := pow_pos (h1.trans h12) 2
    linarith
  rw [div_lt_div_iff₀ hD1 hD2]
  have hx : 0 < a₁ + a₂ - a₁ * a₂ := by
    have h3 := mul_nonneg (h1.trans h12).le (show (0 : ℝ) ≤ 1 - a₁ by linarith)
    linarith
  have hz : 0 < 2 * C ^ 2 * k * ((a₂ - a₁) * (a₁ + a₂ - a₁ * a₂)) :=
    mul_pos (mul_pos (mul_pos two_pos (pow_pos hC 2)) hk) (mul_pos (by linarith) hx)
  linarith

/-- **A TURN MAKES THE STRENGTH AUDIBLE.** Under a pure turn `q = e^{iθ}` between repeats with `cos θ ≠ 1` (`C > 0`,
`‖v‖ = 1`), the steady amplitude is strictly increasing in the strength on `(0, 1]`, so two different strengths in
`(0, 1]` leave two different steady amplitudes: where the strengths fluctuate, the amplitude the bell is pulled toward
fluctuates with them (and no state rests under two of them: `no_common_rest`). -/
theorem turn_unsilences {θ C : ℝ} (hθ : Real.cos θ ≠ 1) (hC : 0 < C) {v : ℂ} (hv : ‖v‖ = 1) :
    (∀ a₁ a₂ : ℝ, 0 < a₁ → a₁ < a₂ → a₂ ≤ 1 →
      ‖steady (exp ((θ : ℂ) * I)) a₁ C v‖ < ‖steady (exp ((θ : ℂ) * I)) a₂ C v‖) ∧
    (∀ a₁ a₂ : ℝ, 0 < a₁ → a₁ ≤ 1 → 0 < a₂ → a₂ ≤ 1 → a₁ ≠ a₂ →
      ‖steady (exp ((θ : ℂ) * I)) a₁ C v‖ ≠ ‖steady (exp ((θ : ℂ) * I)) a₂ C v‖) := by
  have hk : 0 < 1 - Real.cos θ := sub_pos.mpr (lt_of_le_of_ne (Real.cos_le_one θ) hθ)
  have mono : ∀ a₁ a₂ : ℝ, 0 < a₁ → a₁ < a₂ → a₂ ≤ 1 →
      ‖steady (exp ((θ : ℂ) * I)) a₁ C v‖ < ‖steady (exp ((θ : ℂ) * I)) a₂ C v‖ := by
    intro a₁ a₂ h1 h12 h2
    have h := ratio_lt h1 h12 h2 hk hC
    rw [← steady_norm_sq_turn θ a₁ C hv, ← steady_norm_sq_turn θ a₂ C hv] at h
    exact (pow_lt_pow_iff_left₀ (norm_nonneg _) (norm_nonneg _) two_ne_zero).mp h
  refine ⟨mono, fun a₁ a₂ h1 h1' h2 h2' hne => ?_⟩
  rcases lt_or_gt_of_ne hne with h | h
  · exact (mono a₁ a₂ h1 h h2').ne
  · exact (mono a₂ a₁ h2 h h1').ne'

/-- **SILENT EXACTLY WITHOUT A TURN.** For `C > 0` and `‖v‖ = 1`, the steady amplitude under the turn `e^{iθ}` is the
ceiling `C` at every strength in `(0, 1]` if and only if `cos θ = 1`, i.e. the bell turns by whole turns only between
repeats. -/
theorem silent_iff {θ C : ℝ} (hC : 0 < C) {v : ℂ} (hv : ‖v‖ = 1) :
    (∀ a : ℝ, 0 < a → a ≤ 1 → ‖steady (exp ((θ : ℂ) * I)) a C v‖ = C) ↔ Real.cos θ = 1 := by
  constructor
  · intro H
    by_contra hθ
    have h := (turn_unsilences hθ hC hv).1 (1 / 2) 1 (by norm_num) (by norm_num) le_rfl
    rw [H (1 / 2) (by norm_num) (by norm_num), H 1 one_pos le_rfl] at h
    exact lt_irrefl C h
  · intro hθ a ha _
    have h := steady_norm_sq_turn θ a C hv
    rw [hθ, sub_self, mul_zero, add_zero, mul_div_assoc, div_self (pow_ne_zero 2 ha.ne'), mul_one] at h
    exact (pow_left_inj₀ (norm_nonneg _) hC.le two_ne_zero).mp h

/-- **A TURNING BELL NEVER RESTS UNDER FLUCTUATING STRENGTHS.** Under a pure turn `e^{iθ}` with `cos θ ≠ 1` (`C > 0`,
`‖v‖ = 1`), no state is left in place by two different strengths in `(0, 1]`: where an unturned bell held at the
ceiling is a rest of every strength (`ceiling_held`), a turning one is moved by every change of strength (the
pure-turn case of `common_rest_iff`). -/
theorem no_common_rest {θ C : ℝ} (hθ : Real.cos θ ≠ 1) (hC : 0 < C) {v : ℂ} (hv : ‖v‖ = 1) {a₁ a₂ : ℝ}
    (h1 : 0 < a₁) (h1' : a₁ ≤ 1) (h2 : 0 < a₂) (h2' : a₂ ≤ 1) (hne : a₁ ≠ a₂) (z : ℂ) :
    ¬ (recur (exp ((θ : ℂ) * I)) a₁ C v z = z ∧ recur (exp ((θ : ℂ) * I)) a₂ C v z = z) := by
  rintro ⟨hz1, hz2⟩
  have hq : ‖exp ((θ : ℂ) * I)‖ ≤ 1 := (Complex.norm_exp_ofReal_mul_I θ).le
  have e1 := rest_unique (factor_lt_one hq h1 h1').2.2 C v hz1
  have e2 := rest_unique (factor_lt_one hq h2 h2').2.2 C v hz2
  exact (turn_unsilences hθ hC hv).2 a₁ a₂ h1 h1' h2 h2' hne (by rw [← e1, ← e2])

/-- **A DECAYING BELL WITHOUT A TURN.** With a pure decay `q = l` between repeats (`0 ≤ l ≤ 1`, no turn;
`0 < a ≤ 1`, `C ≥ 0`, `‖v‖ = 1`) the steady amplitude is `C l a/(1 − l (1 − a))`, at most the ceiling `C` (and `C`
itself at `l = 1`, as in `steady_no_turn`). How strongly it depends on the strength is `decay_spread`; at the model's
numbers, strongly (`decay_audible`). -/
theorem steady_decay_no_turn {l a C : ℝ} (hl0 : 0 ≤ l) (hl1 : l ≤ 1) (ha0 : 0 < a) (ha1 : a ≤ 1) (hC : 0 ≤ C)
    {v : ℂ} (hv : ‖v‖ = 1) :
    ‖steady (l : ℂ) a C v‖ = C * l * a / (1 - l * (1 - a)) ∧ C * l * a / (1 - l * (1 - a)) ≤ C := by
  have hd : 0 < 1 - l * (1 - a) := by
    have h := mul_le_of_le_one_left (show (0 : ℝ) ≤ 1 - a by linarith) hl1
    linarith
  have hnum : ‖(l : ℂ) * ((a * C : ℝ) : ℂ) * v‖ = l * (a * C) := by
    rw [norm_mul, norm_mul, hv, Complex.norm_real, Complex.norm_real, Real.norm_of_nonneg hl0,
      Real.norm_of_nonneg (mul_nonneg ha0.le hC), mul_one]
  have hden : ‖(1 : ℂ) - (l : ℂ) * ((1 - a : ℝ) : ℂ)‖ = 1 - l * (1 - a) := by
    rw [show (1 : ℂ) - (l : ℂ) * ((1 - a : ℝ) : ℂ) = ((1 - l * (1 - a) : ℝ) : ℂ) by push_cast; ring,
      Complex.norm_real, Real.norm_of_nonneg hd.le]
  rw [steady, norm_div, hnum, hden]
  refine ⟨by ring, ?_⟩
  rw [div_le_iff₀ hd]
  nlinarith [mul_nonneg hC (sub_nonneg.mpr hl1)]

/-- **HOW DECAY HEARS THE STRENGTH.** The steady amplitudes `C l a/(1 − l (1 − a))` of a pure decay
(`steady_decay_no_turn`) at two strengths `a₁`, `a₂` differ by exactly
`C l (1 − l)(a₂ − a₁)/((1 − l (1 − a₁))(1 − l (1 − a₂)))`. The difference vanishes in a bell that keeps its amplitude
over the gap (`l = 1`), but it is small only where `1 − l` is small against the strengths, not merely where `l` is
near 1: each denominator `(1 − l) + l aᵢ` is itself small for a weak strike (`decay_audible`). -/
theorem decay_spread (l a₁ a₂ C : ℝ) (hD1 : 1 - l * (1 - a₁) ≠ 0) (hD2 : 1 - l * (1 - a₂) ≠ 0) :
    C * l * a₂ / (1 - l * (1 - a₂)) - C * l * a₁ / (1 - l * (1 - a₁))
      = C * l * (1 - l) * (a₂ - a₁) / ((1 - l * (1 - a₁)) * (1 - l * (1 - a₂))) := by
  rw [div_sub_div _ _ hD2 hD1, div_eq_div_iff (mul_ne_zero hD2 hD1) (mul_ne_zero hD1 hD2)]
  ring

/-- **DECAY ALONE IS AUDIBLE AT THE MODEL'S NUMBERS.** For every decay `l ∈ [0.6, 0.97]` over the gap, a filler struck
at strength 0.25 and one struck at 0.1 (d389's filler extremes, the write gate's 1.0 and 0.4 times the strike fraction
1/4) settle at steady amplitudes more than 2 apart under the ceiling 16 (`steady_decay_no_turn`): far from silent
against the reading's thermal spread of about 0.1 there. In d389 `l = e^{−g/τ_b}` lies in that range in the band of
162 presentations over gaps of 5 to 82 and in the slowest band (486) over gaps of 15 to 248 (a filler's mean gap in
the vocabulary world is about 16). -/
theorem decay_audible {l : ℝ} (hl0 : 3 / 5 ≤ l) (hl1 : l ≤ 97 / 100) :
    2 < 16 * l * (1 / 4) / (1 - l * (1 - 1 / 4)) - 16 * l * (1 / 10) / (1 - l * (1 - 1 / 10)) := by
  have hD1 : 0 < 1 - l * (1 - 1 / 10) := by nlinarith
  have hD2 : 0 < 1 - l * (1 - 1 / 4) := by nlinarith
  rw [decay_spread l (1 / 10) (1 / 4) 16 hD1.ne' hD2.ne', lt_div_iff₀ (mul_pos hD1 hD2)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hl0) (sub_nonneg.mpr hl1)]

/-- Under the model's gap factor `q = l e^{iθ}` the steady state's denominator has
`‖1 − l e^{iθ} (1 − a)‖² = (1 − l (1 − a))² + 2 l (1 − a)(1 − cos θ)`. -/
theorem gap_denom (l θ a : ℝ) :
    ‖1 - (l : ℂ) * exp ((θ : ℂ) * I) * ((1 - a : ℝ) : ℂ)‖ ^ 2
      = (1 - l * (1 - a)) ^ 2 + 2 * l * (1 - a) * (1 - Real.cos θ) := by
  rw [Complex.sq_norm, Complex.normSq_apply]
  simp only [Complex.sub_re, Complex.sub_im, Complex.one_re, Complex.one_im, Complex.mul_re, Complex.mul_im,
    Complex.ofReal_re, Complex.ofReal_im, Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im]
  linear_combination (l * (1 - a)) ^ 2 * Real.sin_sq_add_cos_sq θ

/-- **THE MODEL'S GAP: A TURN AND A DECAY TOGETHER.** Under the gap factor `q = l e^{iθ}` (`l ≥ 0`) and a unit phasor
`v`, the steady state's squared amplitude is `C² l² a²/((1 − l (1 − a))² + 2 l (1 − a)(1 − cos θ))`, for every
strength `a` and ceiling `C`: the pure turn (`l = 1`, `steady_norm_sq_turn`) and the pure decay (`θ = 0`,
`steady_decay_no_turn`) are its two edges, and a turn adds `2 l (1 − a)(1 − cos θ)` to the denominator decay alone
leaves. -/
theorem steady_norm_sq (l θ a C : ℝ) (hl : 0 ≤ l) {v : ℂ} (hv : ‖v‖ = 1) :
    ‖steady ((l : ℂ) * exp ((θ : ℂ) * I)) a C v‖ ^ 2
      = C ^ 2 * l ^ 2 * a ^ 2 / ((1 - l * (1 - a)) ^ 2 + 2 * l * (1 - a) * (1 - Real.cos θ)) := by
  have hnum : ‖(l : ℂ) * exp ((θ : ℂ) * I) * ((a * C : ℝ) : ℂ) * v‖ = l * |a * C| := by
    rw [norm_mul, norm_mul, norm_mul, hv, Complex.norm_exp_ofReal_mul_I, Complex.norm_real, Complex.norm_real,
      Real.norm_of_nonneg hl, Real.norm_eq_abs, mul_one, mul_one]
  rw [steady, norm_div, div_pow, gap_denom, hnum, mul_pow, sq_abs]
  ring

/-! ## The reading's horizon -/

/-- The slow average of a held amplitude in closed form: `A (1 − (1 − α)^n)` after `n` presentations. -/
theorem avg_closed (α A : ℝ) (n : ℕ) : avg α A n = A * (1 - (1 - α) ^ n) := by
  induction n with
  | zero => simp [avg]
  | succ n ih => simp only [avg, ih, pow_succ]; ring

/-- **THE AVERAGE CATCHES UP.** An amplitude held at `A` deviates from its slow average by exactly `A (1 − α)^n` after
`n` presentations: the deviation fades geometrically at the average's own rate, whatever the bell (AdaptationHorizon's
exact case, a permanent bell; its `deviation_le` bounds a decaying bell by the same `(1 − α)^n`). A recurring filler
held at the ceiling of a still bell thus falls silent, and a context struck once fades from the reading on the
average's clock. -/
theorem deviation_held (α A : ℝ) (n : ℕ) : A - avg α A n = A * (1 - α) ^ n := by
  rw [avg_closed]; ring

/-- **THE OLDER STRIKE, AGAINST THE YOUNGER.** A held deviation `P` updates older is exactly `(1 − α)^P` times the
younger one: the previous trial's context, struck one trial (`P` presentations) before the current one and alike,
keeps the fraction `(1 − α)^P` of the current one's deviation at every reading. -/
theorem crowding_ratio (α A : ℝ) (n P : ℕ) : A - avg α A (n + P) = (1 - α) ^ P * (A - avg α A n) := by
  rw [deviation_held, deviation_held, pow_add]; ring

/-- **THE SHARED AVERAGE'S HORIZON** (`α = 1/100`, as built): `0.99^127 < 0.28`, `0.99^129 < 0.28` and
`0.99^65 < 0.53`. A held context 128 back, read after 127 updates, keeps under 28% of its deviation; the previous
trial's context keeps, against the current one's, under 28% at 128 back (129 updates older) and under 53% at 64 back
(65 older). -/
theorem shared_horizon_128 :
    (99 / 100 : ℝ) ^ 127 < 28 / 100 ∧ (99 / 100 : ℝ) ^ 129 < 28 / 100 ∧ (99 / 100 : ℝ) ^ 65 < 53 / 100 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- **THE SLOWEST BAND'S OWN AVERAGE** (`α = 1/1458`): `0.91 < (1457/1458)^127`, `0.91 < (1457/1458)^129` and
`0.95 < (1457/1458)^65`, by Bernoulli's `(1 − 1/1458)^n ≥ 1 − n/1458`. A held context 128 back, read after 127 updates,
keeps over 91% of its deviation: the depth limit lifts; and the previous trial's context keeps, against the current
one's, over 91% at 128 back (129 updates older) and over 95% at 64 back (65 older): it crowds the current one. -/
theorem slow_band_horizon_128 :
    (91 / 100 : ℝ) < (1457 / 1458) ^ 127 ∧ (91 / 100 : ℝ) < (1457 / 1458) ^ 129 ∧
      (95 / 100 : ℝ) < (1457 / 1458) ^ 65 := by
  have bern : ∀ n : ℕ, 1 - (n : ℝ) / 1458 ≤ (1457 / 1458 : ℝ) ^ n := fun n => by
    have h := one_add_mul_le_pow (show (-2 : ℝ) ≤ -(1 / 1458) by norm_num) n
    rw [show (1 : ℝ) + -(1 / 1458) = 1457 / 1458 by norm_num] at h
    linarith
  exact ⟨lt_of_lt_of_le (by norm_num) (bern 127), lt_of_lt_of_le (by norm_num) (bern 129),
    lt_of_lt_of_le (by norm_num) (bern 65)⟩

/-- **THE DEPTH LIMIT AND THE CROWDING, IN THE MODEL.** For a held amplitude `A > 0`: a context 128 back, read after
127 updates, keeps under `0.28 A` with the shared average (`α = 1/100`) and over `0.91 A` with the slowest band's own
(`α = 1/1458`); and at 64 back the previous trial's context, 65 updates older than the current one at any reading
(`n` updates), keeps under 0.53 of the current one's deviation with the shared average and over 0.95 with the band's
own. -/
theorem kept_128 {A : ℝ} (hA : 0 < A) (n : ℕ) :
    A - avg (1 / 100) A 127 < 28 / 100 * A ∧ 91 / 100 * A < A - avg (1 / 1458) A 127 ∧
      A - avg (1 / 100) A (n + 65) < 53 / 100 * (A - avg (1 / 100) A n) ∧
      95 / 100 * (A - avg (1 / 1458) A n) < A - avg (1 / 1458) A (n + 65) := by
  have e1 : (1 : ℝ) - 1 / 100 = 99 / 100 := by norm_num
  have e2 : (1 : ℝ) - 1 / 1458 = 1457 / 1458 := by norm_num
  obtain ⟨s1, -, s2⟩ := shared_horizon_128
  obtain ⟨b1, -, b2⟩ := slow_band_horizon_128
  have hX1 : 0 < A - avg (1 / 100) A n := by
    rw [deviation_held, e1]; exact mul_pos hA (pow_pos (by norm_num) n)
  have hX2 : 0 < A - avg (1 / 1458) A n := by
    rw [deviation_held, e2]; exact mul_pos hA (pow_pos (by norm_num) n)
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [deviation_held, e1, mul_comm A]; exact mul_lt_mul_of_pos_right s1 hA
  · rw [deviation_held, e2, mul_comm A]; exact mul_lt_mul_of_pos_right b1 hA
  · rw [crowding_ratio, e1]; exact mul_lt_mul_of_pos_right s2 hX1
  · rw [crowding_ratio, e2]; exact mul_lt_mul_of_pos_right b2 hX2

/-! ## The raw read where items recur -/

/-- **A RAW READ HEARS EVERY LOUD BELL.** In a complex bank state `x`, if `V` other bells (a finset `L` of indices not
containing `i`) each have amplitude at least `C ≥ 0`, the item `i`'s power share of the raw read is at most
`‖x i‖²/(‖x i‖² + V C²)`, whatever the remaining bells. -/
theorem raw_share_le {N V : ℕ} (x : Fin N → ℂ) (i : Fin N) (L : Finset (Fin N)) {C : ℝ} (hC : 0 ≤ C) (hi : i ∉ L)
    (hV : L.card = V) (hL : ∀ j ∈ L, C ≤ ‖x j‖) :
    ‖x i‖ ^ 2 / (∑ j, ‖x j‖ ^ 2) ≤ ‖x i‖ ^ 2 / (‖x i‖ ^ 2 + (V : ℝ) * C ^ 2) := by
  have hfill : (V : ℝ) * C ^ 2 ≤ ∑ j ∈ L, ‖x j‖ ^ 2 := by
    have h : ∑ _j ∈ L, C ^ 2 ≤ ∑ j ∈ L, ‖x j‖ ^ 2 :=
      Finset.sum_le_sum fun j hj => pow_le_pow_left₀ hC (hL j hj) 2
    rwa [Finset.sum_const, hV, nsmul_eq_mul] at h
  have hins : ∑ j ∈ insert i L, ‖x j‖ ^ 2 = ‖x i‖ ^ 2 + ∑ j ∈ L, ‖x j‖ ^ 2 := Finset.sum_insert hi
  have hsub : ‖x i‖ ^ 2 + (V : ℝ) * C ^ 2 ≤ ∑ j, ‖x j‖ ^ 2 :=
    calc ‖x i‖ ^ 2 + (V : ℝ) * C ^ 2 ≤ ‖x i‖ ^ 2 + ∑ j ∈ L, ‖x j‖ ^ 2 := by linarith
      _ = ∑ j ∈ insert i L, ‖x j‖ ^ 2 := hins.symm
      _ ≤ ∑ j, ‖x j‖ ^ 2 :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) fun j _ _ => sq_nonneg _
  rcases (sq_nonneg ‖x i‖).lt_or_eq with h | h
  · exact div_le_div_of_nonneg_left (sq_nonneg _) (add_pos_of_pos_of_nonneg h (by positivity)) hsub
  · apply le_of_eq
    rw [← h, zero_div, zero_div]

/-- The vocabulary world's numbers: `4²/(4² + 16 · 16²) < 0.004` (a context at amplitude 4 against 16 fillers at the
ceiling 16). -/
theorem raw_share_vocab : (4 : ℝ) ^ 2 / (4 ^ 2 + 16 * 16 ^ 2) < 4 / 1000 := by norm_num

/-- **THE RAW READ IN THE VOCABULARY WORLD, IDEALIZED.** A context at amplitude at most 4 among 16 fillers each at the
ceiling 16 (or above) takes under 0.004 of the raw read. In d389 the fillers sit below the ceiling, so this is the
idealized state's share, not a bound on the 0.003 that 11.197 (b) measured. -/
theorem vocab_context_share {N : ℕ} (x : Fin N → ℂ) (i : Fin N) (L : Finset (Fin N)) (hi : i ∉ L)
    (hV : L.card = 16) (hL : ∀ j ∈ L, 16 ≤ ‖x j‖) (hx : ‖x i‖ ≤ 4) :
    ‖x i‖ ^ 2 / (∑ j, ‖x j‖ ^ 2) < 4 / 1000 := by
  have h := raw_share_le x i L (by norm_num : (0 : ℝ) ≤ 16) hi hV hL
  have ht : ‖x i‖ ^ 2 ≤ 4 ^ 2 := pow_le_pow_left₀ (norm_nonneg _) hx 2
  have hmono : ‖x i‖ ^ 2 / (‖x i‖ ^ 2 + ((16 : ℕ) : ℝ) * 16 ^ 2)
      ≤ 4 ^ 2 / (4 ^ 2 + ((16 : ℕ) : ℝ) * 16 ^ 2) := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    push_cast
    nlinarith
  exact lt_of_le_of_lt (h.trans hmono) (by norm_num)

/-! ## Bounded theorem-graph surface -/

def node_recur_iterate_tendsto : NodeMeta :=
  { decl := ``recur_iterate_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "THE STEADY STATE: an item recurring in its bell with strength a in (0, 1] and gap factor q (|q| <= 1), one recurrence z -> q((1 - a) z + a C v), approaches the fixed point q a C v/(1 - q(1 - a)) from every start, its distance falling by exactly |q|(1 - a) per recurrence",
    paper := "RecurrenceSilence.lean; SoftCeilingBank, AdaptationHorizon, BoundedPhaseBank; DESIGN 11.197 (b)",
    imports := ["one recurrence as the item's relaxing strike of fraction a toward the ceiling C v, then the clock's turn and the bell's decay over the gap as one complex factor q (model; the as-built soft ceiling, SoftCeilingBank's strike, decay negligible while lit; no noise in the bells)",
      "the same strength a and the same gap at every repeat (model)"] }

def node_steady_no_turn : NodeMeta :=
  { decl := ``steady_no_turn, rung := 0, kind := .proven, root := .mathematics,
    title := "SILENT IN A STILL BELL: in a bell that neither turns nor decays between repeats (q = 1) a recurring item's steady state is exactly the ceiling C v for every strength a > 0 (and the ceiling is a rest of every strength: ceiling_held), so its amplitude is steady whatever the strengths and its deviation from a settled slow average vanishes; only q = 1 does this (common_rest_iff)",
    paper := "RecurrenceSilence.lean; SoftCeilingBank, AdaptationHorizon, BoundedPhaseBank; DESIGN 11.197 (b)",
    imports := ["one recurrence as the item's relaxing strike of fraction a toward the ceiling C v, then the gap's factor q = 1: no clock and no decay over the gap (idealization; in d389 every band decays over a filler's gap, l = e^{-g/tau_b}: common_rest_iff, decay_audible)"] }

def node_common_rest_iff : NodeMeta :=
  { decl := ``common_rest_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "ONLY A STILL BELL RESTS UNDER TWO STRENGTHS: for any gap factor q != 0 (a turn, a decay or both), two strengths a1 != a2 and C v != 0, some state is left in place by both recurrences z -> q((1 - a) z + a C v) iff q = 1, and any such state is the ceiling C v (common_rest_ceiling): an item recurring at fluctuating strengths can rest only in a bell that neither turns nor decays between its repeats",
    paper := "RecurrenceSilence.lean; SoftCeilingBank, AdaptationHorizon, BoundedPhaseBank; DESIGN 11.197 (b)",
    imports := ["one recurrence as the item's relaxing strike of fraction a toward the ceiling C v, then the clock's turn and the bell's decay over the gap as one complex factor q (model; the as-built soft ceiling, decay negligible while lit; no noise in the bells)"] }

def node_turn_unsilences : NodeMeta :=
  { decl := ``turn_unsilences, rung := 0, kind := .proven, root := .mathematics,
    title := "A TURN MAKES THE STRENGTH AUDIBLE: under a pure turn e^{i theta} between repeats with cos theta != 1 the steady amplitude C a/sqrt(a^2 + 2(1 - a)(1 - cos theta)) is strictly increasing in the strength a on (0, 1], so different strengths leave different amplitudes (silent_iff: it is C at every strength iff cos theta = 1; no_common_rest: no state rests under two strengths; with decay as well: steady_norm_sq)",
    paper := "RecurrenceSilence.lean; SoftCeilingBank, AdaptationHorizon, BoundedPhaseBank; DESIGN 11.197 (b)",
    imports := ["one recurrence as the item's relaxing strike of fraction a toward the ceiling C v, then a pure turn q = e^{i theta} over the gap (model; no decay)",
      "the slot's unit phasor |v| = 1 and a ceiling C > 0 (model)"] }

def node_deviation_held : NodeMeta :=
  { decl := ``deviation_held, rung := 0, kind := .proven, root := .mathematics,
    title := "THE AVERAGE CATCHES UP: an amplitude held at A, read against a slow average that starts at 0 and moves alpha of the way per presentation, deviates by exactly A(1 - alpha)^n after n presentations, whatever the bell (AdaptationHorizon's exact case)",
    paper := "RecurrenceSilence.lean; SoftCeilingBank, AdaptationHorizon, BoundedPhaseBank; DESIGN 11.197 (b)",
    imports := ["the reading's slow average as the per-presentation update m <- m + alpha (A - m) from 0 (model; organism.py _read_bells' floor, sigma and pools not modelled)",
      "an amplitude held at A, measured from the level where the average had settled (model; a bell that does not decay)"] }

def node_shared_horizon_128 : NodeMeta :=
  { decl := ``shared_horizon_128, rung := 0, kind := .proven, root := .mathematics,
    title := "WITH THE SHARED AVERAGE (alpha = 1/100) a held context 128 back, read after 127 updates, keeps under 28% of its deviation (0.99^127 < 0.28: the depth limit), and the previous trial's context keeps, against the current one's, under 28% at 128 back (129 updates older; 0.99^129 < 0.28) and under 53% at 64 back (65 older; 0.99^65 < 0.53) (kept_128)",
    paper := "RecurrenceSilence.lean; SoftCeilingBank, AdaptationHorizon, BoundedPhaseBank; DESIGN 11.197 (b)",
    imports := ["the shared slow average alpha = 1/100 (as built)",
      "a strike D presentations back read after D - 1 updates (the reading before its onset's update: organism.py _gain_onset, d389; AdaptationHorizon's indexing) and a trial of D + 1 presentations: 127 updates at 128 back, a trial of 129 at 128 back and of 65 at 64 back (the vocabulary world of DESIGN 11.197 (b), taken as given)"] }

def node_slow_band_horizon_128 : NodeMeta :=
  { decl := ``slow_band_horizon_128, rung := 0, kind := .proven, root := .mathematics,
    title := "WITH THE SLOWEST BAND'S OWN AVERAGE (alpha = 1/1458) a held context 128 back, read after 127 updates, keeps over 91% of its deviation ((1457/1458)^127 > 0.91: the depth limit lifts), and the previous trial's context keeps, against the current one's, over 91% at 128 back (129 updates older; (1457/1458)^129 > 0.91) and over 95% at 64 back (65 older; (1457/1458)^65 > 0.95): it crowds the current one (kept_128)",
    paper := "RecurrenceSilence.lean; SoftCeilingBank, AdaptationHorizon, BoundedPhaseBank; DESIGN 11.197 (b)",
    imports := ["the slowest band's own slow average alpha_b = min(1/100, k r_b) = 1/1458 (adapt_clock k = 1/3, r_b = 1/486; after its running-mean start)",
      "a strike D presentations back read after D - 1 updates (the reading before its onset's update: organism.py _gain_onset, d389; AdaptationHorizon's indexing) and a trial of D + 1 presentations: 127 updates at 128 back, a trial of 129 at 128 back and of 65 at 64 back (the vocabulary world of DESIGN 11.197 (b), taken as given)"] }

def node_raw_share_le : NodeMeta :=
  { decl := ``raw_share_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A RAW READ HEARS EVERY LOUD BELL: with V other bells each at amplitude at least C >= 0, an item's power share |x i|^2/sum_j |x j|^2 of the raw complex read is at most |x i|^2/(|x i|^2 + V C^2) (16 fillers at the ceiling 16 leave a context at 4 or less under 0.004: vocab_context_share, the idealized state)",
    paper := "RecurrenceSilence.lean; SoftCeilingBank, AdaptationHorizon, BoundedPhaseBank; DESIGN 11.197 (b)",
    imports := ["the raw read's share as the power fraction |x i|^2/sum_j |x j|^2 of the complex bank state (model; d387's read of the complex state, no slow average; d389's floor, per-band pools and normalization not modelled)",
      "V recurring fillers each at amplitude at least C (model; in d389 they sit below the ceiling 16, so C = 16 is the idealized state)"] }

end Foundation.Rung0.RecurrenceSilence
