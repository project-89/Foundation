/-
Rung 0 (a substrate design, stated over its own representation) — PHASE BELLS BESIDE THE STILL BELLS: A ROW OF BELLS
TURNED EXACTLY AT EVERY ONSET STAMPS EACH BELL WITH THE TIME SINCE ITS STRIKE (THE PHASE THE READING KEEPS IS THE
STRIKE'S, ADVANCED BY EXACTLY nθ, WHATEVER THE DECAY); A ROW LEARNED IN PHASE WITH A BELL HEARS IT, TURNED BY ψ, AT
EXACTLY cos ψ OF WHAT IT HEARD, WHERE THE STILL ROW HEARS IT IN FULL, SO THE PHASE ROW TAKES cp p₁ (1 − cos Tθ_b) FROM
THE PREVIOUS TRIAL'S CONTEXT; AND ON THE RUNS' LADDER θ_b = 3π/(4·3^b) THE TWO SLOWEST BANDS SEPARATE IT MORE AT 128
BACK THAN AT 64.

DESIGN 11.198 (PHASE BELLS BESIDE THE STILL BELLS: organism.py `phase_bells`) and 11.198 (b) (the ladder of angles and
"the mechanism in the traces"), carrying into the organism 11.197 (d) (the standalone model's best arm, d389's dK3:
phase bells beside still amplitude bells, with per-band slow averages). Companion to RecurrenceSilence (why the clock
gets a row of its own: a turn between a recurring filler's repeats breaks the ceiling's hold on its bell,
`common_rest_iff`, and makes its strength audible, `turn_unsilences`; and why, with per-band slow averages, the
previous trial's context crowds the current one, `kept_128`), PhaseRead (the complex row's read `Re(conj w · z)` and
its LMS rate) and BoundedPhaseBank (the relaxing strike). THE CROWDING: with per-band slow averages the previous
trial's context keeps most of its amplitude deviation in the slowest band one trial later (measured in the organism:
a median 0.64-0.69 in band 5, 0.27-0.31 in band 4), so in the still row it competes
with the current context. THE SEPARATION: the phase row stamps each bell with the time since its strike, so a slot's
row that learned a context's reading one trial earlier, in phase with that reading's entry, now hears that context's
phase entry turned by exactly `T θ_b`, so scaled by `cos(T θ_b)`, while the still entry keeps its full weight. MEASURED
(DESIGN 11.198 (b), saved traces of the 64-back runs, seeds 105 and 106): between consecutive evaluation targets the
previous trial's context's phase bells advanced by 0.629-0.630 rad in band 5 (`65 θ_5 = 0.630`; coherence 0.999) and
1.892-1.893 in band 4 (`65 θ_4 = 1.891`; coherence 0.995); band 3 by -0.632 and -0.542 (predicted -0.611; coherence
0.77-0.79); bands 0-2 hold no context 64 back (coherence 0.03-0.09). The reading-weighted cos of the advance was +0.808
(band 5) and -0.313 and -0.315 (band 4), where `cos(65 θ_5) = 0.8079` and `cos(65 θ_4) = -0.3145`.

THE MODEL. Each slot has, in each band `b`, a still bell (copy 0) and a phase bell (copy 1), both struck by the same
lit-gated relaxing strike while the slot is lit. At every onset (every presentation) only the phase row is multiplied by
`e^{iθ_b}`, exactly (organism.py `_gain_onset`, before that onset's reading); between onsets the slots bank's bells have
no turn of their own and only decay at their band's rate, by a real factor. So a phase bell not re-lit after its strike
is, `n` onsets after its strike value `z₀`, `evolve l θ z₀ n`: each onset gap multiplies it by the gap's real decay
`l k` and the exact turn `e^{iθ}` (`onset`); in closed form `phaseRow Λ θ n z₀ = Λ e^{inθ} z₀`, `Λ` the accumulated
decay. The reading (`_read_two_rows`) gives each row's entries as real nonnegative magnitudes from the bells' amplitude
deviations (its floor, pools and prior are not modelled), multiplies each phase-row entry by its bell's unit phasor
`phasor z = z/|z|` (1 at `z = 0`), and scales each row to unit length and both to `1/√2`. A slot's complex context row
`w` hears a reading entry `a` by `hear w a = Re(conj w · a)` (the slot's match `Re(conj(W) · a)` is the sum over the
entries). The runs' angles are `ladder b = 3π/(4·3^b)`, `b = 0..5` (DESIGN 11.198 (b), FCXP0KB): `3π/4, π/4, π/12,
π/36, π/108, π/324`. A trial of the vocabulary world at `D` back is `D + 1` presentations, so a reading one trial after
the reading a row learned on comes `T = 65` onsets later at 64 back and `T = 129` at 128 back: the previous trial's
context's phase bells have then turned by `T θ_b` against what the row learned (`stamp_later`).

WHAT IS PROVEN (kernel-checked; Mathlib only; self-contained; no new axiom, no sorry):
* `evolve_eq`: after `n` onsets the bell is `phaseRow (∏_{k<n} l k) θ n z₀`, its strike value scaled by the
  accumulated real decay and turned by exactly `nθ`.
* `norm_phasor`, `phasor_ofReal_mul`, `phasor_exp_mul`: the reading's phasor is a unit for every bell (`1` at 0); a
  positive real scale (a decay) keeps it; an exact turn of a nonzero bell turns it by the same angle.
* `phasor_phaseRow` (THE EXACT STAMP), `phasor_evolve`: for `Λ > 0` and `z₀ ≠ 0`,
  `phasor (phaseRow Λ θ n z₀) = e^{inθ} phasor z₀`: the phase the reading keeps for a bell `n` onsets after its strike
  is the strike's phase advanced by exactly `nθ`, whatever its decay; so too along `evolve` with every decay `l k > 0`.
* `stamp_later`, `stamp_later_evolve`: read `T` onsets later (`Λ, Λ' > 0`, `z₀ ≠ 0`; along `evolve`, every
  `l k > 0`), the bell carries the phasor it had, turned by exactly `Tθ`.
* `hear_turn`, `hear_ofReal`: a row weight `w` hears an entry turned by `ψ` as
  `cos ψ · hear w a − sin ψ · Im(conj w · a)`; it hears a real (still-row) entry `s` as `Re w · s`.
* `hear_turn_aligned` (A LEARNED ROW HEARS A TURNED BELL AT cos ψ), `aligned_real_mul`, `hear_self`,
  `hear_sum_turn_aligned`: a weight in phase with the entry it learned on (`Im(conj w · a) = 0`; so is every
  `w = c a` with `c` real) hears that entry turned by `ψ` at exactly `cos ψ` times what it hears unturned;
  `hear (c a) a = c |a|²`; and, each band in phase, `∑_b hear (w b) (e^{iψ_b} a b) = ∑_b cos ψ_b · hear (w b) (a b)`.
* `phase_row_power`, `two_rows_half` (NEITHER ROW DROWNS THE OTHER): keeping each bell's phase changes no row's power
  (`∑ |m i · phasor (z i)|² = ∑ m i²`); two rows of unit length, each scaled by `1/√2`, carry `1/2` of the power each
  and `1` together.
* `separation` (THE PHASE ROW SEPARATES THE PREVIOUS TRIAL'S CONTEXT), `conj_unit_mul`: a slot with real still weight
  `cs` (no loss: `hear_ofReal`) and phase weight `cp u` (`|u| = 1`, the phasor the row learned;
  `conj (c u) · p u = c p`, so it is in phase with the entry `p u`) hears a bell whose later still and phase magnitudes
  are `s₁`, `p₁` and whose phasor has turned by `ψ` since at exactly `cs s₁ + cp p₁ cos ψ`: the still part keeps its
  full weight, the phase part is scaled by `cos ψ` (`ψ = T θ_b` for the previous trial's context, by `stamp_later`).
* `separation_gain`, `no_separation_iff`: against the same bell unturned, the turn takes exactly `cp p₁ (1 − cos ψ)`
  from the match; for `cp p₁ ≥ 0` this lies in `[0, 2 cp p₁]` and is `2 cp p₁` where `cos ψ = −1`; for `cp p₁ > 0` it
  is 0 iff `cos ψ = 1` iff `ψ = 2πk` for an integer `k`.
* `ladder_values`, `cos_five_pi_div_twelve`, `ladder_wraps`: the ladder is `3π/4, π/4, π/12, π/36, π/108, π/324`;
  `cos(5π/12) = (√6 − √2)/4`; where the turn wraps to a known angle, exactly: `cos(65 θ_0) = cos(129 θ_0) = −√2/2`,
  `cos(65 θ_1) = cos(129 θ_1) = √2/2`, `cos(129 θ_2) = −√2/2`, `cos(65 θ_2) = −(√6 − √2)/4`,
  `cos(129 θ_3) = (√6 − √2)/4`.
* `mirrors`: `cos(129 θ_5) = −cos(65 θ_4)` (`43π/108 + 65π/108 = π`) and `cos(129 θ_4) = −cos(65 θ_3)`
  (`43π/36 + 65π/36 = 3π`).
* `pi_bounds`, `slow_bounds`: `3.1415 < π < 3.1416` (Mathlib's); `4/5 < cos(65 θ_5)`; `−8/25 < cos(65 θ_4) < −31/100`;
  `31/100 < cos(129 θ_5) < 8/25`; `cos(129 θ_4) < −81/100` (values 0.8079, −0.3145, 0.3145, −0.8192), from
  `1 − x²/2 ≤ cos x`, `sin x ≤ x` and `x − x³/4 < sin x`.
* `more_separation_128` (MORE SEPARATION AT 128 BACK): `cos(129 θ_5) < cos(65 θ_5)`, `cos(129 θ_4) < cos(65 θ_4)`,
  `6/25 < (cos(65 θ_5) + cos(65 θ_4))/2` and `(cos(129 θ_5) + cos(129 θ_4))/2 < −6/25`: in the two slowest bands (which
  hold the context at 64 back) the phase row's factor on the previous trial's context falls from about +0.81 and −0.31
  at 64 back to about +0.31 and −0.82 at 128 back, and their mean from above +0.24 to below −0.24.
* Helpers: `phasor_of_ne`, `phasor_zero` (the phasor's two cases).

WHAT IT DOES NOT SAY. Noise: each bell's thermal noise jitters its phase (the measured coherence 0.995-0.999 in bands
4-5 at 64 back says it is small there; 0.77-0.79 in band 3); not modelled, so the stamp is exact only in a noiseless
bell. The reading's floor, pools, prior and whole-vector normalization only scale magnitudes; they are not modelled
beyond the two-row split, and the magnitudes `s₁`, `p₁` the later reading gives a bell are taken as given (how much
deviation the previous trial's context keeps is the crowding, measured, with RecurrenceSilence's `kept_128` for held
amplitudes; a slot's still and phase bells need not hold equal amplitudes, since a relaxing strike from a turned state
lands elsewhere than from a still one). Learning: that a learned row is in phase with the entry it learned on is a
hypothesis (PhaseRead's complex delta rule drives rows toward their training readings; other contexts and fillers in
the row are not modelled). What limits accuracy: the separation is one term of a slot's match; the still row's
crowding, the fillers and the other contexts remain; the phase row's own cost (a turned recurring filler is audible:
RecurrenceSilence) is not bounded here, and neither is any accuracy at 64 or 128 back: `more_separation_128` compares
the factors `cos(T θ_b)` only. Strikes: only the bell between its strike and its next strike (not re-lit in between)
is modelled. The ladder's factors are exact functions of `T` and `θ_b`; the measured advances and reading-weighted
cosines of 11.198 (b) agree with them in bands 4 and 5 but are measurements, not derived here; the trial lengths 65
and 129 are the vocabulary world's, taken as given. The onset map and the reading are read off organism.py (the
snapshot in run-e937b5083), not checked against a run here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PhaseBellSeparation

open Foundation.Meta
open Complex ComplexConjugate

/-! ## The model -/

/-- One onset gap of a phase-row bell: its real decay `l` over the gap and the onset's exact turn by `θ`,
`z ↦ l e^{iθ} z`. -/
noncomputable def onset (l θ : ℝ) (z : ℂ) : ℂ := (l : ℂ) * exp ((θ : ℂ) * I) * z

/-- The bell after `n` onsets from its strike value `z₀`, with decay `l k` over the `k`-th gap (the bell not re-lit in
between). -/
noncomputable def evolve (l : ℕ → ℝ) (θ : ℝ) (z₀ : ℂ) : ℕ → ℂ
  | 0 => z₀
  | n + 1 => onset (l n) θ (evolve l θ z₀ n)

/-- Closed form: the strike value `z₀` scaled by the accumulated real decay `Λ` and turned by `n` exact turns,
`Λ e^{inθ} z₀`. -/
noncomputable def phaseRow (Λ θ : ℝ) (n : ℕ) (z₀ : ℂ) : ℂ := (Λ : ℂ) * exp ((((n : ℝ) * θ : ℝ) : ℂ) * I) * z₀

/-- The unit phasor the reading keeps for a bell: `z/|z|`, and `1` at `z = 0` (organism.py `_read_two_rows`). -/
noncomputable def phasor (z : ℂ) : ℂ := if z = 0 then 1 else z / (‖z‖ : ℂ)

/-- How a row weight `w` hears a reading entry `a`: `Re(conj w · a)` (one entry's term of the slot's match
`Re(conj(W) · a)`). -/
noncomputable def hear (w a : ℂ) : ℝ := (conj w * a).re

/-- The runs' ladder of phase-row angles, `θ_b = 3π/(4·3^b)` radians per onset (DESIGN 11.198 (b)). -/
noncomputable def ladder (b : ℕ) : ℝ := 3 * Real.pi / (4 * 3 ^ b)

/-! ## The stamp -/

/-- **THE BELL IN CLOSED FORM.** After `n` onsets from its strike value `z₀` the phase bell is its strike value scaled
by the accumulated real decay `∏_{k<n} l k` and turned by exactly `nθ`. -/
theorem evolve_eq (l : ℕ → ℝ) (θ : ℝ) (z₀ : ℂ) (n : ℕ) :
    evolve l θ z₀ n = phaseRow (∏ k ∈ Finset.range n, l k) θ n z₀ := by
  induction n with
  | zero => simp [evolve, phaseRow]
  | succ n ih =>
    have he : exp (((((n + 1 : ℕ) : ℝ) * θ : ℝ) : ℂ) * I)
        = exp ((((n : ℝ) * θ : ℝ) : ℂ) * I) * exp ((θ : ℂ) * I) := by
      rw [← Complex.exp_add]; congr 1; push_cast; ring
    rw [show evolve l θ z₀ (n + 1) = onset (l n) θ (evolve l θ z₀ n) from rfl, ih, onset, phaseRow, phaseRow,
      Finset.prod_range_succ, he]
    push_cast
    ring

/-- The phasor of a nonzero bell is `z/|z|`. -/
theorem phasor_of_ne {z : ℂ} (hz : z ≠ 0) : phasor z = z / (‖z‖ : ℂ) := if_neg hz

/-- The phasor of a bell at rest is `1`. -/
theorem phasor_zero : phasor 0 = 1 := if_pos rfl

/-- **THE PHASOR IS A UNIT.** `‖phasor z‖ = 1` for every bell: `z/|z|` for `z ≠ 0`, and `1` at `z = 0`. -/
theorem norm_phasor (z : ℂ) : ‖phasor z‖ = 1 := by
  by_cases hz : z = 0
  · rw [hz, phasor_zero, norm_one]
  · rw [phasor_of_ne hz, norm_div, Complex.norm_real, norm_norm, div_self (norm_ne_zero_iff.mpr hz)]

/-- A positive real scale (a decay) keeps the phasor. -/
theorem phasor_ofReal_mul {c : ℝ} (hc : 0 < c) (z : ℂ) : phasor ((c : ℂ) * z) = phasor z := by
  by_cases hz : z = 0
  · rw [hz, mul_zero]
  · have hc' : (c : ℂ) ≠ 0 := by exact_mod_cast hc.ne'
    rw [phasor_of_ne (mul_ne_zero hc' hz), phasor_of_ne hz, norm_mul, Complex.norm_real, Real.norm_of_nonneg hc.le,
      Complex.ofReal_mul]
    exact mul_div_mul_left z _ hc'

/-- An exact turn of a nonzero bell turns its phasor by the same angle: `phasor (e^{iφ} z) = e^{iφ} phasor z`. -/
theorem phasor_exp_mul (φ : ℝ) {z : ℂ} (hz : z ≠ 0) :
    phasor (exp ((φ : ℂ) * I) * z) = exp ((φ : ℂ) * I) * phasor z := by
  rw [phasor_of_ne (mul_ne_zero (Complex.exp_ne_zero _) hz), phasor_of_ne hz, norm_mul,
    Complex.norm_exp_ofReal_mul_I, one_mul, mul_div_assoc]

/-- **THE EXACT STAMP.** For an accumulated decay `Λ > 0` and a strike value `z₀ ≠ 0`, the phasor the reading keeps for
the bell `n` onsets after its strike is the strike's phasor turned by exactly `nθ`:
`phasor (phaseRow Λ θ n z₀) = e^{inθ} phasor z₀`, whatever the decay. -/
theorem phasor_phaseRow {Λ : ℝ} (hΛ : 0 < Λ) (θ : ℝ) (n : ℕ) {z₀ : ℂ} (hz : z₀ ≠ 0) :
    phasor (phaseRow Λ θ n z₀) = exp ((((n : ℝ) * θ : ℝ) : ℂ) * I) * phasor z₀ := by
  rw [phaseRow, mul_assoc, phasor_ofReal_mul hΛ, phasor_exp_mul _ hz]

/-- The stamp along the bell's own evolution: with every gap's decay `l k > 0` and `z₀ ≠ 0`, the phasor `n` onsets
after the strike is `e^{inθ} phasor z₀`. -/
theorem phasor_evolve {l : ℕ → ℝ} (hl : ∀ k, 0 < l k) (θ : ℝ) (n : ℕ) {z₀ : ℂ} (hz : z₀ ≠ 0) :
    phasor (evolve l θ z₀ n) = exp ((((n : ℝ) * θ : ℝ) : ℂ) * I) * phasor z₀ := by
  rw [evolve_eq]
  exact phasor_phaseRow (Finset.prod_pos fun k _ => hl k) θ n hz

/-- **READ T ONSETS LATER.** For accumulated decays `Λ, Λ' > 0` and `z₀ ≠ 0`, the bell read `T` onsets later carries
the phasor it had, turned by exactly `Tθ`: `phasor (phaseRow Λ' θ (n + T) z₀) = e^{iTθ} phasor (phaseRow Λ θ n z₀)`. -/
theorem stamp_later {Λ Λ' : ℝ} (hΛ : 0 < Λ) (hΛ' : 0 < Λ') (θ : ℝ) (n T : ℕ) {z₀ : ℂ} (hz : z₀ ≠ 0) :
    phasor (phaseRow Λ' θ (n + T) z₀) = exp ((((T : ℝ) * θ : ℝ) : ℂ) * I) * phasor (phaseRow Λ θ n z₀) := by
  rw [phasor_phaseRow hΛ' θ (n + T) hz, phasor_phaseRow hΛ θ n hz, ← mul_assoc, ← Complex.exp_add]
  congr 2
  push_cast
  ring

/-- The same along the bell's own evolution (every gap's decay `l k > 0`, `z₀ ≠ 0`):
`phasor (evolve l θ z₀ (n + T)) = e^{iTθ} phasor (evolve l θ z₀ n)`. -/
theorem stamp_later_evolve {l : ℕ → ℝ} (hl : ∀ k, 0 < l k) (θ : ℝ) (n T : ℕ) {z₀ : ℂ} (hz : z₀ ≠ 0) :
    phasor (evolve l θ z₀ (n + T)) = exp ((((T : ℝ) * θ : ℝ) : ℂ) * I) * phasor (evolve l θ z₀ n) := by
  rw [evolve_eq, evolve_eq]
  exact stamp_later (Finset.prod_pos fun k _ => hl k) (Finset.prod_pos fun k _ => hl k) θ n T hz

/-! ## Hearing a turned bell -/

/-- **HEARING A TURNED ENTRY.** A row weight `w` hears an entry `a` turned by `ψ` as
`cos ψ · hear w a − sin ψ · Im(conj w · a)`. -/
theorem hear_turn (w a : ℂ) (ψ : ℝ) :
    hear w (exp ((ψ : ℂ) * I) * a) = Real.cos ψ * hear w a - Real.sin ψ * (conj w * a).im := by
  unfold hear
  rw [show conj w * (exp ((ψ : ℂ) * I) * a) = exp ((ψ : ℂ) * I) * (conj w * a) by ring, Complex.mul_re,
    Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im]

/-- **A LEARNED ROW HEARS A TURNED BELL AT cos ψ.** If the row's weight `w` is in phase with the entry `a` it learned
on (`Im(conj w · a) = 0`; so is every `w = c a` with `c` real, `aligned_real_mul`), it hears that entry turned by `ψ` at
exactly `cos ψ` times what it hears unturned. -/
theorem hear_turn_aligned {w a : ℂ} (h : (conj w * a).im = 0) (ψ : ℝ) :
    hear w (exp ((ψ : ℂ) * I) * a) = Real.cos ψ * hear w a := by
  rw [hear_turn, h, mul_zero, sub_zero]

/-- A weight that is a real multiple of the entry is in phase with it: `Im(conj (c a) · a) = 0`. -/
theorem aligned_real_mul (c : ℝ) (a : ℂ) : (conj ((c : ℂ) * a) * a).im = 0 := by
  rw [map_mul, Complex.conj_ofReal, mul_assoc, Complex.conj_mul', ← Complex.ofReal_pow, ← Complex.ofReal_mul,
    Complex.ofReal_im]

/-- A row learned as `c a` hears its entry `a` at `c |a|²`. -/
theorem hear_self (c : ℝ) (a : ℂ) : hear ((c : ℂ) * a) a = c * ‖a‖ ^ 2 := by
  rw [hear, map_mul, Complex.conj_ofReal, mul_assoc, Complex.conj_mul', ← Complex.ofReal_pow, ← Complex.ofReal_mul,
    Complex.ofReal_re]

/-- A still-row entry is real, so a row weight hears it through its real part, `hear w s = Re w · s`: the real still
weight `cs` of `separation` loses nothing. -/
theorem hear_ofReal (w : ℂ) (s : ℝ) : hear w (s : ℂ) = w.re * s := by
  rw [hear, Complex.mul_re, Complex.conj_re, Complex.conj_im, Complex.ofReal_re, Complex.ofReal_im]
  ring

/-- **SUMMED OVER BANDS.** With each band's weight in phase with its entry, a row hears the entries turned by `ψ b` in
band `b` at `∑_b cos ψ_b · hear (w b) (a b)`. -/
theorem hear_sum_turn_aligned {B : ℕ} (w a : Fin B → ℂ) (ψ : Fin B → ℝ) (h : ∀ b, (conj (w b) * a b).im = 0) :
    ∑ b, hear (w b) (exp ((ψ b : ℂ) * I) * a b) = ∑ b, Real.cos (ψ b) * hear (w b) (a b) :=
  Finset.sum_congr rfl fun b _ => hear_turn_aligned (h b) (ψ b)

/-! ## The two rows -/

/-- Keeping each bell's phase changes no row's power: magnitudes `m i` times unit phasors have the power `∑ m i²`. -/
theorem phase_row_power {N : ℕ} (m : Fin N → ℝ) (z : Fin N → ℂ) :
    ∑ i, ‖(m i : ℂ) * phasor (z i)‖ ^ 2 = ∑ i, m i ^ 2 :=
  Finset.sum_congr rfl fun i _ => by
    rw [norm_mul, norm_phasor, mul_one, Complex.norm_real, Real.norm_eq_abs, sq_abs]

/-- **NEITHER ROW DROWNS THE OTHER.** Two rows of unit length (`∑ |u i|² = 1`, `∑ |v i|² = 1`), each scaled by `1/√2`,
carry half the reading's power each, and together all of it. -/
theorem two_rows_half {N : ℕ} (u v : Fin N → ℂ) (hu : ∑ i, ‖u i‖ ^ 2 = 1) (hv : ∑ i, ‖v i‖ ^ 2 = 1) :
    ∑ i, ‖u i / ((√2 : ℝ) : ℂ)‖ ^ 2 = 1 / 2 ∧ ∑ i, ‖v i / ((√2 : ℝ) : ℂ)‖ ^ 2 = 1 / 2 ∧
      ∑ i, ‖u i / ((√2 : ℝ) : ℂ)‖ ^ 2 + ∑ i, ‖v i / ((√2 : ℝ) : ℂ)‖ ^ 2 = 1 := by
  have half : ∀ x : Fin N → ℂ, ∑ i, ‖x i‖ ^ 2 = 1 → ∑ i, ‖x i / ((√2 : ℝ) : ℂ)‖ ^ 2 = 1 / 2 := by
    intro x hx
    have e : ∀ i, ‖x i / ((√2 : ℝ) : ℂ)‖ ^ 2 = ‖x i‖ ^ 2 / 2 := fun i => by
      rw [norm_div, Complex.norm_real, Real.norm_of_nonneg (Real.sqrt_nonneg 2), div_pow,
        Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    simp only [e]
    rw [← Finset.sum_div, hx]
  refine ⟨half u hu, half v hv, ?_⟩
  rw [half u hu, half v hv]
  norm_num

/-- A weight `c u` and an entry `p u` on the same unit phasor (`|u| = 1`; `c`, `p` real) meet in phase:
`conj (c u) · p u = c p`. -/
theorem conj_unit_mul (c p : ℝ) {u : ℂ} (hu : ‖u‖ = 1) :
    conj ((c : ℂ) * u) * ((p : ℂ) * u) = ((c * p : ℝ) : ℂ) := by
  have hu2 : conj u * u = 1 := by rw [Complex.conj_mul', hu]; norm_num
  rw [map_mul, Complex.conj_ofReal]
  push_cast
  linear_combination ((c : ℂ) * (p : ℂ)) * hu2

/-- **THE PHASE ROW SEPARATES THE PREVIOUS TRIAL'S CONTEXT.** A slot whose row holds the real still weight `cs` (a
complex one is heard through its real part: `hear_ofReal`) and the phase weight `cp u` (`|u| = 1`: the phasor of the
bell when the row learned it) hears the bell, read later with still magnitude `s₁` and phase magnitude `p₁` and its
phasor turned by `ψ` since, at exactly `cs s₁ + cp p₁ cos ψ`: the still part keeps its full weight, the phase part is
scaled by `cos ψ`. For the previous trial's context read one trial later, `ψ = T θ_b` (`stamp_later`). -/
theorem separation (cs cp s₁ p₁ ψ : ℝ) {u : ℂ} (hu : ‖u‖ = 1) :
    hear (cs : ℂ) (s₁ : ℂ) + hear ((cp : ℂ) * u) ((p₁ : ℂ) * (exp ((ψ : ℂ) * I) * u))
      = cs * s₁ + cp * p₁ * Real.cos ψ := by
  have hal : (conj ((cp : ℂ) * u) * ((p₁ : ℂ) * u)).im = 0 := by
    rw [conj_unit_mul cp p₁ hu, Complex.ofReal_im]
  have hph : hear ((cp : ℂ) * u) ((p₁ : ℂ) * u) = cp * p₁ := by
    rw [hear, conj_unit_mul cp p₁ hu, Complex.ofReal_re]
  have hst : hear (cs : ℂ) (s₁ : ℂ) = cs * s₁ := by
    rw [hear, Complex.conj_ofReal, ← Complex.ofReal_mul, Complex.ofReal_re]
  rw [show (p₁ : ℂ) * (exp ((ψ : ℂ) * I) * u) = exp ((ψ : ℂ) * I) * ((p₁ : ℂ) * u) by ring,
    hear_turn_aligned hal ψ, hph, hst]
  ring

/-- **WHAT THE TURN TAKES.** Against the same bell unturned (`ψ = 0`: the phase entry `p₁ u`), the turn by `ψ` takes
exactly `cp p₁ (1 − cos ψ)` from the slot's match; for `cp p₁ ≥ 0` this lies between 0 and `2 cp p₁`, and it is
`2 cp p₁` where `cos ψ = −1`. -/
theorem separation_gain (cs cp s₁ p₁ ψ : ℝ) {u : ℂ} (hu : ‖u‖ = 1) :
    (hear (cs : ℂ) (s₁ : ℂ) + hear ((cp : ℂ) * u) ((p₁ : ℂ) * u))
        - (hear (cs : ℂ) (s₁ : ℂ) + hear ((cp : ℂ) * u) ((p₁ : ℂ) * (exp ((ψ : ℂ) * I) * u)))
      = cp * p₁ * (1 - Real.cos ψ) ∧
      (0 ≤ cp * p₁ → 0 ≤ cp * p₁ * (1 - Real.cos ψ) ∧ cp * p₁ * (1 - Real.cos ψ) ≤ 2 * (cp * p₁)) ∧
      (Real.cos ψ = -1 → cp * p₁ * (1 - Real.cos ψ) = 2 * (cp * p₁)) := by
  have h0 := separation cs cp s₁ p₁ 0 hu
  rw [Complex.ofReal_zero, zero_mul, Complex.exp_zero, one_mul, Real.cos_zero] at h0
  rw [h0, separation cs cp s₁ p₁ ψ hu]
  refine ⟨by ring, fun hc => ⟨mul_nonneg hc (by linarith [Real.cos_le_one ψ]), ?_⟩, fun h => by rw [h]; ring⟩
  have h1 := mul_nonneg hc (show 0 ≤ 1 + Real.cos ψ by linarith [Real.neg_one_le_cos ψ])
  linarith

/-- **NO SEPARATION EXACTLY AT WHOLE TURNS.** For `cp p₁ > 0` the turn takes nothing (`cp p₁ (1 − cos ψ) = 0`) iff
`cos ψ = 1`, iff `ψ` is a whole number of turns, `ψ = 2πk` for an integer `k`. -/
theorem no_separation_iff {cp p₁ : ℝ} (h : 0 < cp * p₁) (ψ : ℝ) :
    (cp * p₁ * (1 - Real.cos ψ) = 0 ↔ Real.cos ψ = 1) ∧ (Real.cos ψ = 1 ↔ ∃ k : ℤ, ψ = 2 * Real.pi * k) := by
  refine ⟨⟨fun h0 => ?_, fun h1 => by rw [h1, sub_self, mul_zero]⟩, ?_⟩
  · have h2 := (mul_eq_zero.mp h0).resolve_left h.ne'
    linarith
  · rw [Real.cos_eq_one_iff]
    constructor
    · rintro ⟨k, hk⟩
      exact ⟨k, by rw [← hk]; ring⟩
    · rintro ⟨k, hk⟩
      exact ⟨k, by rw [hk]; ring⟩

/-! ## The organism's ladder -/

/-- The ladder's six angles: `3π/4, π/4, π/12, π/36, π/108, π/324`. -/
theorem ladder_values :
    ladder 0 = 3 * Real.pi / 4 ∧ ladder 1 = Real.pi / 4 ∧ ladder 2 = Real.pi / 12 ∧ ladder 3 = Real.pi / 36 ∧
      ladder 4 = Real.pi / 108 ∧ ladder 5 = Real.pi / 324 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> (unfold ladder; ring)

/-- `cos(5π/12) = (√6 − √2)/4`, from `5π/12 = π/4 + π/6`. -/
theorem cos_five_pi_div_twelve : Real.cos (5 * Real.pi / 12) = (√6 - √2) / 4 := by
  have h6 : √6 = √2 * √3 := by
    rw [← Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  rw [show 5 * Real.pi / 12 = Real.pi / 4 + Real.pi / 6 by ring, Real.cos_add, Real.cos_pi_div_four,
    Real.sin_pi_div_four, Real.cos_pi_div_six, Real.sin_pi_div_six, h6]
  ring

/-- **WHERE THE LADDER WRAPS TO A KNOWN ANGLE.** `65 · 3π/4 = 48π + 3π/4` and `129 · 3π/4 = 96π + 3π/4`;
`65π/4 = 16π + π/4` and `129π/4 = 32π + π/4`; `129π/12 = 10π + 3π/4`; `65π/12 = 4π + π + 5π/12`;
`129π/36 = 4π − 5π/12`. -/
theorem ladder_wraps :
    Real.cos (65 * ladder 0) = -(√2 / 2) ∧ Real.cos (129 * ladder 0) = -(√2 / 2) ∧
      Real.cos (65 * ladder 1) = √2 / 2 ∧ Real.cos (129 * ladder 1) = √2 / 2 ∧
      Real.cos (129 * ladder 2) = -(√2 / 2) ∧ Real.cos (65 * ladder 2) = -((√6 - √2) / 4) ∧
      Real.cos (129 * ladder 3) = (√6 - √2) / 4 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [show 65 * ladder 0 = (Real.pi - Real.pi / 4) + ((24 : ℕ) : ℝ) * (2 * Real.pi) by
        unfold ladder; push_cast; ring, Real.cos_add_nat_mul_two_pi, Real.cos_pi_sub, Real.cos_pi_div_four]
  · rw [show 129 * ladder 0 = (Real.pi - Real.pi / 4) + ((48 : ℕ) : ℝ) * (2 * Real.pi) by
        unfold ladder; push_cast; ring, Real.cos_add_nat_mul_two_pi, Real.cos_pi_sub, Real.cos_pi_div_four]
  · rw [show 65 * ladder 1 = Real.pi / 4 + ((8 : ℕ) : ℝ) * (2 * Real.pi) by
        unfold ladder; push_cast; ring, Real.cos_add_nat_mul_two_pi, Real.cos_pi_div_four]
  · rw [show 129 * ladder 1 = Real.pi / 4 + ((16 : ℕ) : ℝ) * (2 * Real.pi) by
        unfold ladder; push_cast; ring, Real.cos_add_nat_mul_two_pi, Real.cos_pi_div_four]
  · rw [show 129 * ladder 2 = (Real.pi - Real.pi / 4) + ((5 : ℕ) : ℝ) * (2 * Real.pi) by
        unfold ladder; push_cast; ring, Real.cos_add_nat_mul_two_pi, Real.cos_pi_sub, Real.cos_pi_div_four]
  · rw [show 65 * ladder 2 = (5 * Real.pi / 12 + Real.pi) + ((2 : ℕ) : ℝ) * (2 * Real.pi) by
        unfold ladder; push_cast; ring, Real.cos_add_nat_mul_two_pi, Real.cos_add_pi, cos_five_pi_div_twelve]
  · rw [show 129 * ladder 3 = -(5 * Real.pi / 12) + ((2 : ℕ) : ℝ) * (2 * Real.pi) by
        unfold ladder; push_cast; ring, Real.cos_add_nat_mul_two_pi, Real.cos_neg, cos_five_pi_div_twelve]

/-- **MIRRORS.** `cos(129 θ_5) = −cos(65 θ_4)` (`43π/108 + 65π/108 = π`; both `sin(11π/108)` up to sign) and
`cos(129 θ_4) = −cos(65 θ_3)` (`43π/36 + 65π/36 = 3π`). -/
theorem mirrors :
    Real.cos (129 * ladder 5) = -Real.cos (65 * ladder 4) ∧
      Real.cos (129 * ladder 4) = -Real.cos (65 * ladder 3) := by
  refine ⟨?_, ?_⟩
  · rw [show 129 * ladder 5 = Real.pi - 65 * ladder 4 by unfold ladder; ring, Real.cos_pi_sub]
  · rw [show 129 * ladder 4 = (Real.pi - 65 * ladder 3) + ((1 : ℕ) : ℝ) * (2 * Real.pi) by
        unfold ladder; push_cast; ring, Real.cos_add_nat_mul_two_pi, Real.cos_pi_sub]

/-- Mathlib's `3.1415 < π < 3.1416`, as fractions. -/
theorem pi_bounds : (31415 : ℝ) / 10000 < Real.pi ∧ Real.pi < 31416 / 10000 := by
  have h1 := Real.pi_gt_d4
  have h2 := Real.pi_lt_d4
  norm_num at h1 h2 ⊢
  exact ⟨by linarith, by linarith⟩

/-- **THE TWO SLOWEST BANDS, BOUNDED.** `4/5 < cos(65 θ_5)`; `−8/25 < cos(65 θ_4) < −31/100`;
`31/100 < cos(129 θ_5) < 8/25`; `cos(129 θ_4) < −81/100` (values 0.8079, −0.3145, 0.3145, −0.8192): from
`1 − x²/2 ≤ cos x` at `65 θ_5 = 65π/324` and at `7π/36` (`129 θ_4 = π + 7π/36`), and `sin x ≤ x`,
`x − x³/4 < sin x` at `11π/108` (`65 θ_4 = π/2 + 11π/108`; `mirrors`). -/
theorem slow_bounds :
    4 / 5 < Real.cos (65 * ladder 5) ∧
      (-8 / 25 < Real.cos (65 * ladder 4) ∧ Real.cos (65 * ladder 4) < -31 / 100) ∧
      (31 / 100 < Real.cos (129 * ladder 5) ∧ Real.cos (129 * ladder 5) < 8 / 25) ∧
      Real.cos (129 * ladder 4) < -81 / 100 := by
  obtain ⟨hπ1, hπ2⟩ := pi_bounds
  have hπ0 := Real.pi_pos
  have hsq : Real.pi ^ 2 < (31416 / 10000) ^ 2 := pow_lt_pow_left₀ hπ2 hπ0.le two_ne_zero
  have e4 : Real.cos (65 * ladder 4) = -Real.sin (11 * Real.pi / 108) := by
    rw [show 65 * ladder 4 = 11 * Real.pi / 108 + Real.pi / 2 by unfold ladder; ring, Real.cos_add_pi_div_two]
  have hy0 : 3199 / 10000 < 11 * Real.pi / 108 := by linarith
  have hy1 : 11 * Real.pi / 108 < 8 / 25 := by linarith
  have hs_up : Real.sin (11 * Real.pi / 108) < 8 / 25 :=
    (Real.sin_le (x := 11 * Real.pi / 108) (by positivity)).trans_lt hy1
  have hs_lo : 31 / 100 < Real.sin (11 * Real.pi / 108) := by
    have h := Real.sin_gt_sub_cube (x := 11 * Real.pi / 108) (by positivity) (by linarith)
    have hc : (11 * Real.pi / 108) ^ 3 < (8 / 25) ^ 3 := pow_lt_pow_left₀ hy1 (by positivity) (by norm_num)
    linarith
  obtain ⟨m1, -⟩ := mirrors
  refine ⟨?_, ⟨by rw [e4]; linarith, by rw [e4]; linarith⟩, ⟨by rw [m1, e4]; linarith, by rw [m1, e4]; linarith⟩, ?_⟩
  · rw [show 65 * ladder 5 = 65 * Real.pi / 324 by unfold ladder; ring]
    have h := Real.one_sub_sq_div_two_le_cos (x := 65 * Real.pi / 324)
    linarith
  · rw [show 129 * ladder 4 = 7 * Real.pi / 36 + Real.pi by unfold ladder; ring, Real.cos_add_pi]
    have h := Real.one_sub_sq_div_two_le_cos (x := 7 * Real.pi / 36)
    linarith

/-- **MORE SEPARATION AT 128 BACK.** In the two slowest bands (which hold the context at 64 back) the phase row's factor
`cos(T θ_b)` on the previous trial's context is lower at 128 back (`T = 129`) than at 64 back (`T = 65`), band by band,
and the two bands' mean factor falls from above `6/25` to below `−6/25` (about +0.81 and −0.31 at 64 back, +0.31 and
−0.82 at 128 back). -/
theorem more_separation_128 :
    Real.cos (129 * ladder 5) < Real.cos (65 * ladder 5) ∧ Real.cos (129 * ladder 4) < Real.cos (65 * ladder 4) ∧
      6 / 25 < (Real.cos (65 * ladder 5) + Real.cos (65 * ladder 4)) / 2 ∧
      (Real.cos (129 * ladder 5) + Real.cos (129 * ladder 4)) / 2 < -6 / 25 := by
  obtain ⟨h5, ⟨h4, -⟩, ⟨-, h5'⟩, h4'⟩ := slow_bounds
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

/-! ## Bounded theorem-graph surface -/

def node_phasor_phaseRow : NodeMeta :=
  { decl := ``phasor_phaseRow, rung := 0, kind := .proven, root := .mathematics,
    title := "THE EXACT STAMP: a phase-row bell turned by exactly theta at every onset and decaying by a real factor between onsets is Lambda e^{i n theta} z0 n onsets after its strike value z0 (evolve_eq), so for Lambda > 0 and z0 != 0 the unit phasor the reading keeps, z/|z|, is the strike's phasor advanced by exactly n theta, whatever the decay (phasor_evolve; read T onsets later it has turned by exactly T theta: stamp_later)",
    paper := "PhaseBellSeparation.lean; PhaseRead, RecurrenceSilence, BoundedPhaseBank; DESIGN 11.198 (b)",
    imports := ["the phase bell between its strike and its next strike (not re-lit in between): multiplied by e^{i theta_b} exactly at every onset and by a positive real decay between onsets (model; organism.py _gain_onset with phase_bells, DESIGN 11.198; no noise in the bells)",
      "the reading keeps each phase-row bell's unit phasor z/|z|, 1 at z = 0 (model; organism.py _read_two_rows)"] }

def node_hear_turn_aligned : NodeMeta :=
  { decl := ``hear_turn_aligned, rung := 0, kind := .proven, root := .mathematics,
    title := "A LEARNED ROW HEARS A TURNED BELL AT cos psi: a row weight w in phase with the entry a it learned on (Im(conj w a) = 0, as for every w = c a with c real) hears that entry turned by psi, Re(conj w e^{i psi} a), at exactly cos psi times Re(conj w a) (summed over bands, each in phase: hear_sum_turn_aligned; in general hear_turn adds - sin psi Im(conj w a))",
    paper := "PhaseBellSeparation.lean; PhaseRead, RecurrenceSilence, BoundedPhaseBank; DESIGN 11.198 (b)",
    imports := ["a slot's complex context row matches the reading by Re(conj w . a), entry by entry (model; organism.py _gain_onset; PhaseRead's complex row)",
      "the row's weight is in phase with the entry it learned on, Im(conj w a) = 0 (hypothesis: PhaseRead's complex delta rule drives rows toward their training readings; other contexts and fillers in the row are not modelled)"] }

def node_separation : NodeMeta :=
  { decl := ``separation, rung := 0, kind := .proven, root := .mathematics,
    title := "THE PHASE ROW SEPARATES THE PREVIOUS TRIAL'S CONTEXT: a slot whose row holds a real still weight cs and the phase weight cp u (|u| = 1, the phasor the row learned) hears a bell, read later with still and phase magnitudes s1, p1 and its phasor turned by psi since, at exactly cs s1 + cp p1 cos psi: the still part keeps its full weight and the phase part is scaled by cos psi, psi = T theta_b for the previous trial's context (stamp_later); against the unturned bell the turn takes exactly cp p1 (1 - cos psi), between 0 and 2 cp p1 when cp p1 >= 0, and, when cp p1 > 0, nothing iff psi is a whole number of turns (separation_gain, no_separation_iff)",
    paper := "PhaseBellSeparation.lean; PhaseRead, RecurrenceSilence, BoundedPhaseBank; DESIGN 11.198 (b)",
    imports := ["the reading of one bell's two entries: a real still magnitude s1 and a real phase magnitude p1 times the bell's unit phasor (model; organism.py _read_two_rows; floor, pools, prior and normalization only scale magnitudes, not modelled; s1 and p1 taken as given)",
      "the row learned the bell's phase entry in phase: the weight cp u with cp real and u the bell's unit phasor then, beside a real still weight cs (hypothesis)",
      "the bell's phasor turned by psi since the row learned it, psi = T theta_b for a bell read T onsets later (stamp_later; no noise in the bells)"] }

def node_more_separation_128 : NodeMeta :=
  { decl := ``more_separation_128, rung := 0, kind := .proven, root := .mathematics,
    title := "MORE SEPARATION AT 128 BACK: on the runs' ladder theta_b = 3 pi/(4 3^b) the phase row's factor cos(T theta_b) on the previous trial's context is lower at 128 back (T = 129) than at 64 back (T = 65) in each of the two slowest bands, cos(129 theta_5) < cos(65 theta_5) and cos(129 theta_4) < cos(65 theta_4), and the two bands' mean factor falls from above 0.24 to below -0.24 (values about 0.81 and -0.31 at 64 back, 0.31 and -0.82 at 128 back; it rests on the bounds of slow_bounds: cos(65 theta_5) > 0.8, -0.32 < cos(65 theta_4) < -0.31, 0.31 < cos(129 theta_5) < 0.32, cos(129 theta_4) < -0.81)",
    paper := "PhaseBellSeparation.lean; PhaseRead, RecurrenceSilence, BoundedPhaseBank; DESIGN 11.198 (b)",
    imports := ["the runs' ladder of phase-row angles theta_b = 3 pi/(4 3^b), b = 0..5 (DESIGN 11.198 (b))",
      "the previous trial's context read T = D + 1 onsets after the reading the row learned on: T = 65 at 64 back and 129 at 128 back (the vocabulary world's trial of D + 1 presentations, taken as given)",
      "the factor cos(T theta_b) as the phase row's weight on the previous trial's context (separation with stamp_later), bands 4 and 5 holding the context at 64 back (measured, DESIGN 11.198 (b): phase coherence 0.995-0.999; band 3 holds it less coherently, 0.77-0.79, and is not compared here)"] }

end Foundation.Rung0.PhaseBellSeparation
