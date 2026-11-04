/-
Rung 0 (a substrate design, stated over its own representation) — THE PHASE ORGAN'S READ: AN IMPULSE STRIKE GIVES A
CLEAN CLOCK WHERE A RELAXING STRIKE GIVES AN OFFSET THAT DEPENDS ON ITS STRENGTH AND DURATION; PHASE RESOLVES AGE AT A
CONSTANT ANGLE PER STEP WHERE AMPLITUDE RESOLVES IT BY 1 - e^(-r) (VANISHING IN SLOW BELLS); A QUARTER TURN PER TRIAL
PUTS THE PREVIOUS TRIAL'S ITEM IN QUADRATURE; AND A COMPLEX ROW LEARNS AT THE SAME LMS RATE AS A REAL ONE.

DESIGN 11.193 (the phase organ: an impulse strike, rotation, a complex read, complex rows). DESIGN 11.162's smoke found
the clock not clean as built: a bell pulled toward its target while it turns starts its clock at an offset set by the
strike's strength and duration. Here is why, in the model, and what an impulse, a quarter turn and a complex row change.

THE MODEL. A bell `z : ℂ` rings between strikes as `z(t) = z₀ e^{(−r + iω)t}` (`evolve`; PhaseClock's `bell`). An
IMPULSE adds the fixed phasor `g c` at once (`impulse`; `|c| = 1`, `g > 0`); `struck g r ω c t` is the bell `t` after
one impulse from rest. A RELAXING strike (the as-built soft ceiling) holds `dz/dt = (−r + iω) z + g (B v − z)` for a lit
time `L` (`|v| = 1`, `B > 0`); with `κ = g + r − iω` (`kap`), `z∞ = g B v/κ` (`zinf`), its closed form is
`z(L) = z∞ + (z₀ − z∞) e^{−κL}` (`relax`). A state's phase is its unit phasor `z/|z|` (`phasor`: the phase mod 2π;
0 at rest). A complex row `w` reads a bell by `Re (conj w · z)` (`read1`; `tuned c ω D = c e^{iωD}` is the row tuned
to age `D`) and a bank by `Re (Σₙ conj (w n) z n)` (`cread`); the complex delta rule is `w ↦ w + η (t − Re⟨w, x⟩) x`
(`cwrite`).
ReadingBudget's LMS mean step `μ ↦ μ + x (t − μ)` (`matchStep`) and `writesNeeded` are restated, at `x = η |s|²`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `evolve_add`, `evolve_evolve`: the free ring is linear in the state and composes over successive intervals.
* `impulse_clean` (THE CLEAN CLOCK; `impulse_eq` its closed form): after an impulse from rest `|z(t)| = g e^{−rt}`,
  `z(t) = |z(t)| c e^{iωt}` and `z(t)/|z(t)| = c e^{iωt}` for every `g > 0`: phase `arg c + ωt` (mod 2π), no offset.
* `relax_solves`: the closed form starts at `z₀` and solves the strike's equation. `relax_from_rest`: from rest
  `z(L) = z∞ (1 − e^{−κL})`. `kap_sq_norm`: `|κ|² = (g + r)² + ω²`.
* `relax_steady` (THE STEADY VALUE): `|z∞| = gB/|κ|`; its phase is `v conj κ/|κ|` (`arg v − arg κ`); `|z∞| < B` iff
  `r > 0` or `ω ≠ 0`. `offset_parts`: `conj κ/|κ| = (g + r + iω)/|κ|`.
* `relax_offset` (DESIGN 11.162'S FINDING, BY STRENGTH): for `ω ≠ 0` strengths `g₁ ≠ g₂` settle at different phases and
  leave the bell at different phases after every long enough lit time (so after some `L > 0`).
* `relax_whole_turn`: after a whole number of turns (`e^{iωL} = 1`, `L > 0`) the strike leaves exactly the steady
  phase `v conj κ/|κ|`, where a clean clock reads `v`.
* `relax_duration` (BY DURATION): for `ω ≠ 0` the end phase tends to `v` as `L → 0⁺` and to `v conj κ/|κ| ≠ v` as
  `L → ∞`; a short strike and one of a whole turn leave different offsets, the clock counted from the strike's end
  (the phase `z(L)/|z(L)|`) or from its onset (that phase times `conj e^{iωL}`).
* `age_resolution`: ages `t`, `t + 1` of one impulse differ in amplitude by the relative step `1 − e^{−r}`, with
  `0 < 1 − e^{−r} ≤ r` (so it vanishes with `r`), and in phase by the chord `2 |sin(ω/2)|`, whatever `t` and `r`.
  `age_resolution_design`: at the design's quarter turn per e-fold (`ω = πr/2`) the chord is at most `πr/2` and at most
  `(π/2) e^r` times the amplitude step: tying `ω` to `r` makes phase's step vanish with `r` too.
* `read_tuned`, `quadrature_previous` (THE PREVIOUS TRIAL IN QUADRATURE): the row tuned to age `D` reads an impulse
  `A c` of its item at age `τ` at weight `A e^{−rτ} cos(ω(τ − D))`; at `ωP = π/2` the occurrence `k` trials older weighs
  `A e^{−r(D + kP)} cos(kπ/2)`: `A e^{−rD}` at `k = 0`, 0 at every odd `k` (the previous trial at `k = 1`),
  `(−1)^m A e^{−r(D + 2mP)}` at `k = 2m`. `previous_invisible`: a bell struck by one item twice, a trial apart, reads
  exactly `A e^{−rD}` through the tuned row.
* `cread_realify`: a complex row is a real row on the `2N` real coordinates. `cwrite_read`, `cread_self`,
  `complex_write_step`, `complex_rule_realizes`: a complex write on `x` moves the read of `y` by
  `η (t − Re⟨w, x⟩) Re⟨x, y⟩`, so on the noiseless reading `x = s u` (`Σ|u n|² = 1`) the read follows the LMS step at
  rate `η |s|²` exactly, write after write.
* `lms_closed`, `lms_threshold`, `complex_lms` (THE SAME LMS RATE): the mean match after `k` writes is
  `t (1 − (1 − η|s|²)^k)`; `k` writes reach `θ` (`0 < θ < t`, `0 < η|s|² < 1`) iff
  `k ≥ log(t/(t − θ))/(−log(1 − η|s|²))`: ReadingBudget's law at the share `|s|²`, so reading phase costs no extra
  writes per unit share.
* `capacity_floor`, `capacity_768_72` (A REMARK): PhaseBinding's `ringing_capacity` (cited: clean recall of every
  `T`-item sequence over `V` on `N` ringing bells needs `T |V| ≤ N`) gives `T ≤ ⌊N/|V|⌋`; at `N = 768`, `|V| = 72`,
  `T ≤ 10` (`10 · 72 ≤ 768 < 11 · 72`).
* Helpers: `kap_ne_zero`, `zinf_ne_zero`, `exp_kap_tendsto`, `relax_tendsto` (from rest the strike settles at `z∞`, its
  phase at `v conj κ/|κ|`), `phasor_ofReal_mul` (a positive scale keeps the phase), `phasor_tendsto` (the phase is
  continuous off 0), `conj_exp_mul_I`.

SCOPE (what is NOT shown): one linear bell, or independent bells superposed by addition. No noise: the clock's blur at
heat `T` is PhaseClock's `phase_variance_le_iff` (a horizon logarithmic in the strike's energy over the heat), not
restated: with noise the clock reads age only within that horizon. The impulse is an idealization of a short
fixed-energy kick; it is clean from rest, and on a ringing bell it adds to the old state (`evolve_add`). The relaxing
strike is the as-built soft ceiling in closed form over one lit interval at constant `g`, `B`, `v` (the Euler step,
thermal floor, slow averages and the gate's lit timing are not modelled); its offsets are shown to differ and are sized
exactly only at whole turns (`relax_whole_turn`, `offset_parts`); elsewhere the offset is the phase of
`(1 − e^{−κL})/κ`, not bounded here. Age resolution compares relative amplitudes with unit phasors, not a
discrimination bound in noise, and the chord is fixed only at a fixed `ω`. The quadrature law is exact only at
`ωP = π/2` with a fixed trial length `P`; the item's other ages are read at weights `cos(ω(τ − D))` (`read_tuned`), and
other items' strikes at weights that also depend on their phase against `c`, neither bounded here; one bell puts only
the odd multiples of `P` in quadrature. With a rest in the reading, the LMS mean recursion is ReadingBudget's model (the
rest averaging out, independent of the row), and the law is about the match's mean, not its noise; exact here are the
noiseless recursion and the realification, which carry ReadingBudget's laws over; the share `|s|²` a phase read gives a
context is not computed (the probe's question, DESIGN 11.193). The capacity remark is PhaseBinding's (Fourier codes on
the Fourier clock, no decay, no noise) and only a necessary condition: 768 is not a multiple of 10, so whether ten
items over 72 words read cleanly on 768 bells is not shown. Nothing here says the organism reads this way: as built by
default bell_omega is off and the rows read amplitude, and the phase organ's options (DESIGN 11.193 (c)) are not
checked against this model.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PhaseRead

open Foundation.Meta
open Complex Filter ComplexConjugate
open scoped Topology

/-! ## The model -/

/-- The bell between strikes: `z(t) = z₀ e^{(−r + iω) t}` (PhaseClock's `bell`, from any state `z₀`). -/
noncomputable def evolve (r ω : ℝ) (z0 : ℂ) (t : ℝ) : ℂ := z0 * exp ((-(r : ℂ) + (ω : ℂ) * I) * (t : ℂ))

/-- An impulse strike: the fixed phasor `g c` added at once to the state `z`. -/
noncomputable def impulse (g : ℝ) (c z : ℂ) : ℂ := z + (g : ℂ) * c

/-- The bell `t` after one impulse `g c` from rest. -/
noncomputable def struck (g r ω : ℝ) (c : ℂ) (t : ℝ) : ℂ := evolve r ω (impulse g c 0) t

/-- The relaxing strike's complex rate `κ = g + r − iω`. -/
noncomputable def kap (r ω g : ℝ) : ℂ := (g : ℂ) + (r : ℂ) - (ω : ℂ) * I

/-- The relaxing strike's steady value `z∞ = g B v/κ`. -/
noncomputable def zinf (r ω g B : ℝ) (v : ℂ) : ℂ := (g : ℂ) * (B : ℂ) * v / kap r ω g

/-- The relaxing strike held for `L` from `z₀`, in closed form: `z∞ + (z₀ − z∞) e^{−κL}`. -/
noncomputable def relax (r ω g B : ℝ) (v z0 : ℂ) (L : ℝ) : ℂ :=
  zinf r ω g B v + (z0 - zinf r ω g B v) * exp (-kap r ω g * (L : ℂ))

/-- A state's phase as its unit phasor `z/|z|` (the phase mod 2π, with no branch cut). -/
noncomputable def phasor (z : ℂ) : ℂ := z / (‖z‖ : ℂ)

/-- A complex row's read of one bell: `Re (conj w · z)`. -/
noncomputable def read1 (w z : ℂ) : ℝ := (conj w * z).re

/-- The row tuned to age `D` of an item struck at phase `c`: `w = c e^{iωD}`. -/
noncomputable def tuned (c : ℂ) (ω D : ℝ) : ℂ := c * exp (((ω * D : ℝ) : ℂ) * I)

/-! ## The free ring and the impulse: a clean clock -/

/-- The free ring is linear in the state. -/
theorem evolve_add (r ω : ℝ) (a b : ℂ) (t : ℝ) : evolve r ω (a + b) t = evolve r ω a t + evolve r ω b t := by
  unfold evolve; ring

/-- The free ring composes: ringing for `s`, then for `t`, is ringing for `s + t`. -/
theorem evolve_evolve (r ω : ℝ) (z0 : ℂ) (s t : ℝ) :
    evolve r ω (evolve r ω z0 s) t = evolve r ω z0 (s + t) := by
  unfold evolve; rw [mul_assoc, ← exp_add]; push_cast; congr 2; ring

/-- An impulse `g c` from rest rings as `g e^{−rt} · c e^{iωt}`. -/
theorem impulse_eq (g r ω t : ℝ) (c : ℂ) :
    struck g r ω c t = ((g * Real.exp (-(r * t)) : ℝ) : ℂ) * (c * exp (((ω * t : ℝ) : ℂ) * I)) := by
  unfold struck evolve impulse
  rw [show (-(r : ℂ) + (ω : ℂ) * I) * (t : ℂ) = ((-(r * t) : ℝ) : ℂ) + ((ω * t : ℝ) : ℂ) * I by push_cast; ring,
    exp_add, ← Complex.ofReal_exp]
  push_cast; ring

/-- **THE CLEAN CLOCK.** After an impulse `g c` from rest (`g > 0`, `|c| = 1`): `|z(t)| = g e^{−rt}`,
`z(t) = |z(t)| c e^{iωt}`, and the phase `z(t)/|z(t)| = c e^{iωt}` for every strength `g`: no offset. -/
theorem impulse_clean {g : ℝ} (hg : 0 < g) {c : ℂ} (hc : ‖c‖ = 1) (r ω t : ℝ) :
    ‖struck g r ω c t‖ = g * Real.exp (-(r * t)) ∧
      struck g r ω c t = (‖struck g r ω c t‖ : ℂ) * c * exp (((ω * t : ℝ) : ℂ) * I) ∧
      phasor (struck g r ω c t) = c * exp (((ω * t : ℝ) : ℂ) * I) := by
  have hA : 0 < g * Real.exp (-(r * t)) := mul_pos hg (Real.exp_pos _)
  have hn : ‖struck g r ω c t‖ = g * Real.exp (-(r * t)) := by
    rw [impulse_eq, norm_mul, norm_mul, hc, norm_exp_ofReal_mul_I, Complex.norm_real, Real.norm_of_nonneg hA.le]
    ring
  refine ⟨hn, by rw [hn, impulse_eq]; ring, ?_⟩
  rw [phasor, hn, impulse_eq]
  exact mul_div_cancel_left₀ _ (by exact_mod_cast hA.ne')

/-! ## The relaxing strike: an offset set by its strength and its duration -/

/-- `κ ≠ 0`: its real part is `g + r > 0`. -/
theorem kap_ne_zero {r ω g : ℝ} (hr : 0 ≤ r) (hg : 0 < g) : kap r ω g ≠ 0 := fun h => by
  have h' := congrArg Complex.re h; simp [kap] at h'; linarith

/-- `|κ|² = (g + r)² + ω²`. -/
theorem kap_sq_norm (r ω g : ℝ) : ‖kap r ω g‖ ^ 2 = (g + r) ^ 2 + ω ^ 2 := by
  rw [Complex.sq_norm, show kap r ω g = ((g + r : ℝ) : ℂ) + ((-ω : ℝ) : ℂ) * I by unfold kap; push_cast; ring,
    Complex.normSq_add_mul_I]
  ring

/-- **THE CLOSED FORM SOLVES THE STRIKE.** `relax` starts at `z₀` and has derivative `(−r + iω) z + g (B v − z)` at
every lit time `s`. -/
theorem relax_solves {r ω g B : ℝ} (hr : 0 ≤ r) (hg : 0 < g) (v z0 : ℂ) (s : ℝ) :
    relax r ω g B v z0 0 = z0 ∧
      HasDerivAt (relax r ω g B v z0)
        ((-(r : ℂ) + (ω : ℂ) * I) * relax r ω g B v z0 s + (g : ℂ) * ((B : ℂ) * v - relax r ω g B v z0 s)) s := by
  have hk := kap_ne_zero (ω := ω) hr hg
  refine ⟨by simp [relax], ?_⟩
  have h1 : HasDerivAt (fun w : ℂ => -kap r ω g * w) (-kap r ω g) (s : ℂ) := by
    simpa using (hasDerivAt_id (s : ℂ)).const_mul (-kap r ω g)
  have h4 : HasDerivAt (relax r ω g B v z0)
      ((z0 - zinf r ω g B v) * (exp (-kap r ω g * (s : ℂ)) * -kap r ω g)) s :=
    (((h1.cexp).const_mul (z0 - zinf r ω g B v)).const_add (zinf r ω g B v)).comp_ofReal
  have hz : kap r ω g * zinf r ω g B v = (g : ℂ) * B * v := by unfold zinf; field_simp
  have hK : kap r ω g = (g : ℂ) + r - ω * I := rfl
  refine h4.congr_deriv ?_
  simp only [relax]
  linear_combination hz - (zinf r ω g B v + (z0 - zinf r ω g B v) * exp (-kap r ω g * (s : ℂ))) * hK

/-- From rest the strike leaves `z(L) = z∞ (1 − e^{−κL})`. -/
theorem relax_from_rest (r ω g B : ℝ) (v : ℂ) (L : ℝ) :
    relax r ω g B v 0 L = zinf r ω g B v * (1 - exp (-kap r ω g * (L : ℂ))) := by
  unfold relax; ring

/-- `z∞ ≠ 0`. -/
theorem zinf_ne_zero {r ω g B : ℝ} (hr : 0 ≤ r) (hg : 0 < g) (hB : 0 < B) {v : ℂ} (hv : ‖v‖ = 1) :
    zinf r ω g B v ≠ 0 := by
  have hv0 : v ≠ 0 := by rintro rfl; simp at hv
  exact div_ne_zero (mul_ne_zero (mul_ne_zero (by exact_mod_cast hg.ne') (by exact_mod_cast hB.ne')) hv0)
    (kap_ne_zero hr hg)

/-- A positive scale keeps the phase. -/
theorem phasor_ofReal_mul {a : ℝ} (ha : 0 < a) (z : ℂ) : phasor ((a : ℂ) * z) = phasor z := by
  rw [phasor, phasor, norm_mul, Complex.norm_real, Real.norm_of_nonneg ha.le, Complex.ofReal_mul]
  exact mul_div_mul_left z _ (by exact_mod_cast ha.ne')

/-- The phase is continuous off 0. -/
theorem phasor_tendsto {α : Type*} {l : Filter α} {f : α → ℂ} {a : ℂ} (hf : Tendsto f l (𝓝 a)) (ha : a ≠ 0) :
    Tendsto (fun x => phasor (f x)) l (𝓝 (phasor a)) :=
  hf.div hf.norm.ofReal (by exact_mod_cast norm_ne_zero_iff.mpr ha)

/-- **THE SOFT CEILING'S STEADY VALUE.** `|z∞| = g B/|κ|`; its phase is `v conj κ/|κ|`, i.e. `arg v − arg κ`; and it
lies strictly below the ceiling `B` exactly when `r > 0` or `ω ≠ 0`. -/
theorem relax_steady {r ω g B : ℝ} (hr : 0 ≤ r) (hg : 0 < g) (hB : 0 < B) {v : ℂ} (hv : ‖v‖ = 1) :
    ‖zinf r ω g B v‖ = g * B / ‖kap r ω g‖ ∧ phasor (zinf r ω g B v) = v * phasor (conj (kap r ω g)) ∧
      (‖zinf r ω g B v‖ < B ↔ 0 < r ∨ ω ≠ 0) := by
  have hk := kap_ne_zero (ω := ω) hr hg
  have hkn : 0 < ‖kap r ω g‖ := norm_pos_iff.mpr hk
  have hn : ‖zinf r ω g B v‖ = g * B / ‖kap r ω g‖ := by
    rw [zinf, norm_div, norm_mul, norm_mul, hv, Complex.norm_real, Complex.norm_real, Real.norm_of_nonneg hg.le,
      Real.norm_of_nonneg hB.le, mul_one]
  refine ⟨hn, ?_, ?_⟩
  · rw [zinf, div_eq_mul_inv, Complex.inv_def,
      show (g : ℂ) * B * v * (conj (kap r ω g) * ((Complex.normSq (kap r ω g))⁻¹ : ℝ))
        = ((g * B * (Complex.normSq (kap r ω g))⁻¹ : ℝ) : ℂ) * (v * conj (kap r ω g)) by push_cast; ring,
      phasor_ofReal_mul (mul_pos (mul_pos hg hB) (inv_pos.mpr (Complex.normSq_pos.mpr hk))), phasor, phasor,
      norm_mul, hv, one_mul, Complex.norm_conj, mul_div_assoc]
  · have e1 : g * B < B * ‖kap r ω g‖ ↔ g ^ 2 < ‖kap r ω g‖ ^ 2 := by
      rw [pow_lt_pow_iff_left₀ hg.le hkn.le two_ne_zero]; constructor <;> intro h <;> nlinarith
    rw [hn, div_lt_iff₀ hkn, e1, kap_sq_norm]
    rcases hr.lt_or_eq with h | rfl
    · exact iff_of_true (by nlinarith [sq_nonneg ω, mul_pos hg h]) (Or.inl h)
    · rw [add_zero, lt_add_iff_pos_right, lt_self_iff_false, false_or, sq_pos_iff]

/-- The offset phasor `conj κ/|κ|` has real part `(g + r)/|κ|` and imaginary part `ω/|κ|`. -/
theorem offset_parts (r ω g : ℝ) :
    (phasor (conj (kap r ω g))).re = (g + r) / ‖kap r ω g‖ ∧ (phasor (conj (kap r ω g))).im = ω / ‖kap r ω g‖ := by
  rw [phasor, Complex.norm_conj, Complex.div_ofReal_re, Complex.div_ofReal_im, Complex.conj_re, Complex.conj_im]
  constructor <;> congr 1 <;> simp [kap]

/-- `e^{−κL} → 0` as `L → ∞`: its modulus is `e^{−(g + r)L}`. -/
theorem exp_kap_tendsto {r ω g : ℝ} (hr : 0 ≤ r) (hg : 0 < g) :
    Tendsto (fun L : ℝ => exp (-kap r ω g * (L : ℂ))) atTop (𝓝 0) := by
  rw [tendsto_zero_iff_norm_tendsto_zero]
  have h : ∀ L : ℝ, ‖exp (-kap r ω g * (L : ℂ))‖ = Real.exp (-((g + r) * L)) := fun L => by
    rw [Complex.norm_exp]; congr 1; simp [kap]; ring
  simp only [h]
  exact Real.tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.const_mul_atTop (by linarith))

/-- From rest the strike settles at `z∞`, and its phase at `v conj κ/|κ|`, as the lit time grows. -/
theorem relax_tendsto {r ω g B : ℝ} (hr : 0 ≤ r) (hg : 0 < g) (hB : 0 < B) {v : ℂ} (hv : ‖v‖ = 1) :
    Tendsto (fun L : ℝ => relax r ω g B v 0 L) atTop (𝓝 (zinf r ω g B v)) ∧
      Tendsto (fun L : ℝ => phasor (relax r ω g B v 0 L)) atTop (𝓝 (v * phasor (conj (kap r ω g)))) := by
  have h1 : Tendsto (fun L : ℝ => (1 : ℂ) - exp (-kap r ω g * (L : ℂ))) atTop (𝓝 (1 - 0)) :=
    tendsto_const_nhds.sub (exp_kap_tendsto hr hg)
  have h := h1.const_mul (zinf r ω g B v)
  rw [sub_zero, mul_one] at h
  have h' : Tendsto (fun L : ℝ => relax r ω g B v 0 L) atTop (𝓝 (zinf r ω g B v)) := by
    simpa only [relax_from_rest] using h
  refine ⟨h', ?_⟩
  rw [← (relax_steady (ω := ω) hr hg hB hv).2.1]
  exact phasor_tendsto h' (zinf_ne_zero hr hg hB hv)

/-- **A RELAXING STRIKE'S CLOCK STARTS AT A STRENGTH-DEPENDENT OFFSET** (DESIGN 11.162's finding). For `ω ≠ 0`, two
strengths `g₁ ≠ g₂` settle at different phases, and for every long enough lit time the strike from rest leaves the
bell at different phases; so some lit time `L > 0` does. -/
theorem relax_offset {r ω B g₁ g₂ : ℝ} (hr : 0 ≤ r) (hω : ω ≠ 0) (hB : 0 < B) (hg₁ : 0 < g₁) (hg₂ : 0 < g₂)
    (hne : g₁ ≠ g₂) {v : ℂ} (hv : ‖v‖ = 1) :
    phasor (zinf r ω g₁ B v) ≠ phasor (zinf r ω g₂ B v) ∧
      (∀ᶠ L in atTop, phasor (relax r ω g₁ B v 0 L) ≠ phasor (relax r ω g₂ B v 0 L)) ∧
      ∃ L : ℝ, 0 < L ∧ phasor (relax r ω g₁ B v 0 L) ≠ phasor (relax r ω g₂ B v 0 L) := by
  have hstead : v * phasor (conj (kap r ω g₁)) ≠ v * phasor (conj (kap r ω g₂)) := by
    intro h
    have h' := mul_left_cancel₀ (fun h0 : v = 0 => by simp [h0] at hv) h
    have e1 := congrArg Complex.re h'
    have e2 := congrArg Complex.im h'
    rw [(offset_parts r ω g₁).1, (offset_parts r ω g₂).1] at e1
    rw [(offset_parts r ω g₁).2, (offset_parts r ω g₂).2] at e2
    have hk1 : 0 < ‖kap r ω g₁‖ := norm_pos_iff.mpr (kap_ne_zero hr hg₁)
    have hk2 : 0 < ‖kap r ω g₂‖ := norm_pos_iff.mpr (kap_ne_zero hr hg₂)
    rw [div_eq_div_iff hk1.ne' hk2.ne'] at e1 e2
    rw [mul_left_cancel₀ hω e2] at e1
    exact hne (by linarith [mul_right_cancel₀ hk1.ne' e1])
  have hev : ∀ᶠ L in atTop, phasor (relax r ω g₁ B v 0 L) ≠ phasor (relax r ω g₂ B v 0 L) :=
    (((relax_tendsto hr hg₁ hB hv).2.sub (relax_tendsto hr hg₂ hB hv).2).eventually_ne
      (sub_ne_zero.mpr hstead)).mono fun L hL => sub_ne_zero.mp hL
  obtain ⟨L, hL, hLpos⟩ := (hev.and (eventually_gt_atTop 0)).exists
  refine ⟨?_, hev, L, hLpos, hL⟩
  rw [(relax_steady (ω := ω) hr hg₁ hB hv).2.1, (relax_steady (ω := ω) hr hg₂ hB hv).2.1]
  exact hstead

/-- **AFTER WHOLE TURNS THE STRIKE LEAVES EXACTLY THE STEADY PHASE.** If the lit time `L > 0` is a whole number of
turns (`e^{iωL} = 1`), then `e^{−κL} = e^{−(g + r)L}` is real and below 1, and the strike from rest leaves the bell at
exactly `z∞`'s phase `v conj κ/|κ|`, where a clean clock (counted from the strike's onset or its end) reads `v`. -/
theorem relax_whole_turn {r ω g B L : ℝ} (hr : 0 ≤ r) (hg : 0 < g) (hB : 0 < B) {v : ℂ} (hv : ‖v‖ = 1) (hL : 0 < L)
    (hturn : exp (((ω * L : ℝ) : ℂ) * I) = 1) :
    phasor (relax r ω g B v 0 L) = v * phasor (conj (kap r ω g)) := by
  have he : exp (-kap r ω g * (L : ℂ)) = ((Real.exp (-((g + r) * L)) : ℝ) : ℂ) := by
    rw [show -kap r ω g * (L : ℂ) = ((-((g + r) * L) : ℝ) : ℂ) + ((ω * L : ℝ) : ℂ) * I by unfold kap; push_cast; ring,
      exp_add, hturn, mul_one, Complex.ofReal_exp]
  have hpos : 0 < 1 - Real.exp (-((g + r) * L)) := by
    have h := Real.exp_lt_exp.mpr (show -((g + r) * L) < 0 by linarith [mul_pos (by linarith : 0 < g + r) hL])
    rw [Real.exp_zero] at h
    linarith
  rw [relax_from_rest, he, show zinf r ω g B v * (1 - ((Real.exp (-((g + r) * L)) : ℝ) : ℂ))
      = ((1 - Real.exp (-((g + r) * L)) : ℝ) : ℂ) * zinf r ω g B v by push_cast; ring,
    phasor_ofReal_mul hpos, (relax_steady (ω := ω) hr hg hB hv).2.1]

/-- **AND BY ITS DURATION.** For `ω ≠ 0` the phase the strike from rest leaves tends to that of `v` as `L → 0⁺` (a short
strike moves the bell along `v`) and to that of `v conj κ/|κ| ≠ v` as `L → ∞`; and a short strike and one of a whole
turn (`relax_whole_turn`) leave different offsets whether the clock is counted from the strike's end (the phase
`z(L)/|z(L)|`, which a clean clock holds at `v`) or from its onset (that phase turned back by `e^{iωL}`, likewise). -/
theorem relax_duration {r ω g B : ℝ} (hr : 0 ≤ r) (hω : ω ≠ 0) (hg : 0 < g) (hB : 0 < B) {v : ℂ} (hv : ‖v‖ = 1) :
    Tendsto (fun L => phasor (relax r ω g B v 0 L)) (𝓝[>] 0) (𝓝 v) ∧
      Tendsto (fun L => phasor (relax r ω g B v 0 L)) atTop (𝓝 (v * phasor (conj (kap r ω g)))) ∧
      v ≠ v * phasor (conj (kap r ω g)) ∧
      ∃ L₁ L₂ : ℝ, 0 < L₁ ∧ 0 < L₂ ∧ phasor (relax r ω g B v 0 L₁) ≠ phasor (relax r ω g B v 0 L₂) ∧
        phasor (relax r ω g B v 0 L₁) * conj (exp (((ω * L₁ : ℝ) : ℂ) * I))
          ≠ phasor (relax r ω g B v 0 L₂) * conj (exp (((ω * L₂ : ℝ) : ℂ) * I)) := by
  have hv0 : v ≠ 0 := by rintro rfl; simp at hv
  obtain ⟨h00, hd0⟩ := relax_solves (B := B) hr hg v 0 0
  rw [h00] at hd0
  have hd : HasDerivAt (relax r ω g B v 0) (((g * B : ℝ) : ℂ) * v) 0 := hd0.congr_deriv (by push_cast; ring)
  have hshort : Tendsto (fun L => phasor (relax r ω g B v 0 L)) (𝓝[>] 0) (𝓝 v) := by
    have h := phasor_tendsto hd.tendsto_slope_zero_right (mul_ne_zero (by exact_mod_cast (mul_pos hg hB).ne') hv0)
    rw [phasor_ofReal_mul (mul_pos hg hB), show phasor v = v by rw [phasor, hv]; simp] at h
    refine h.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with L (hL : 0 < L)
    rw [zero_add, h00, sub_zero, Complex.real_smul, phasor_ofReal_mul (inv_pos.mpr hL)]
  have hlong := (relax_tendsto (ω := ω) hr hg hB hv).2
  have hneq : v ≠ v * phasor (conj (kap r ω g)) := by
    intro h
    have him := congrArg Complex.im (mul_left_cancel₀ hv0 (h.symm.trans (mul_one v).symm))
    rw [(offset_parts r ω g).2, Complex.one_im] at him
    exact (div_ne_zero hω (norm_pos_iff.mpr (kap_ne_zero hr hg)).ne') him
  refine ⟨hshort, hlong, hneq, ?_⟩
  obtain ⟨L₂, hL₂, hturn⟩ : ∃ L : ℝ, 0 < L ∧ exp (((ω * L : ℝ) : ℂ) * I) = 1 := by
    rcases hω.lt_or_gt with h | h
    · refine ⟨-(2 * Real.pi / ω), neg_pos.mpr (div_neg_of_pos_of_neg Real.two_pi_pos h), ?_⟩
      rw [show ω * -(2 * Real.pi / ω) = -(2 * Real.pi) by field_simp]
      push_cast
      rw [neg_mul, Complex.exp_neg, Complex.exp_two_pi_mul_I, inv_one]
    · refine ⟨2 * Real.pi / ω, div_pos Real.two_pi_pos h, ?_⟩
      rw [show ω * (2 * Real.pi / ω) = 2 * Real.pi by field_simp]
      push_cast
      exact Complex.exp_two_pi_mul_I
  have e1 : v ≠ phasor (relax r ω g B v 0 L₂) := by rw [relax_whole_turn hr hg hB hv hL₂ hturn]; exact hneq
  have e2 : v ≠ phasor (relax r ω g B v 0 L₂) * conj (exp (((ω * L₂ : ℝ) : ℂ) * I)) := by
    rw [hturn, map_one, mul_one]; exact e1
  have hc : Tendsto (fun L : ℝ => conj (exp (((ω * L : ℝ) : ℂ) * I))) (𝓝[>] 0) (𝓝 1) :=
    ((Complex.continuous_conj.comp (Complex.continuous_exp.comp ((Complex.continuous_ofReal.comp
      (continuous_const.mul continuous_id)).mul continuous_const))).tendsto' 0 1 (by simp)).mono_left
      nhdsWithin_le_nhds
  have hon := hshort.mul hc
  rw [mul_one] at hon
  obtain ⟨L₁, ⟨hA, hA'⟩, hL₁⟩ := (((hshort.eventually_ne e1).and (hon.eventually_ne e2)).and self_mem_nhdsWithin).exists
  exact ⟨L₁, L₂, hL₁, hL₂, hA, hA'⟩

/-! ## Age by amplitude and by phase -/

/-- **AGE BY AMPLITUDE AND BY PHASE.** For an impulse from rest (`g > 0`, `|c| = 1`, `r > 0`), ages `t` and `t + 1`
differ in amplitude by the relative step `1 − e^{−r}`, with `0 < 1 − e^{−r} ≤ r`, and in phase by the chord
`|e^{iω(t+1)} − e^{iωt}| = 2 |sin(ω/2)|`, the same at every age and every rate. -/
theorem age_resolution {g r : ℝ} (hg : 0 < g) (hr : 0 < r) {c : ℂ} (hc : ‖c‖ = 1) (ω t : ℝ) :
    (‖struck g r ω c t‖ - ‖struck g r ω c (t + 1)‖) / ‖struck g r ω c t‖ = 1 - Real.exp (-r) ∧
      0 < 1 - Real.exp (-r) ∧ 1 - Real.exp (-r) ≤ r ∧
      ‖phasor (struck g r ω c (t + 1)) - phasor (struck g r ω c t)‖ = 2 * |Real.sin (ω / 2)| := by
  obtain ⟨h1, -, p1⟩ := impulse_clean hg hc r ω t
  obtain ⟨h2, -, p2⟩ := impulse_clean hg hc r ω (t + 1)
  refine ⟨?_, ?_, by linarith [Real.add_one_le_exp (-r)], ?_⟩
  · rw [h1, h2, show -(r * (t + 1)) = -(r * t) + -r by ring, Real.exp_add, div_eq_iff (by positivity)]
    ring
  · have h := Real.exp_lt_exp.mpr (show -r < 0 by linarith)
    rw [Real.exp_zero] at h
    linarith
  · have e : c * exp (((ω * (t + 1) : ℝ) : ℂ) * I) - c * exp (((ω * t : ℝ) : ℂ) * I)
        = c * exp (((ω * t : ℝ) : ℂ) * I) * (exp (I * (ω : ℂ)) - 1) := by
      rw [show ((ω * (t + 1) : ℝ) : ℂ) * I = ((ω * t : ℝ) : ℂ) * I + I * (ω : ℂ) by push_cast; ring, exp_add]
      ring
    rw [p1, p2, e, norm_mul, norm_mul, hc, norm_exp_ofReal_mul_I, Complex.norm_exp_I_mul_ofReal_sub_one,
      Real.norm_eq_abs, abs_mul, abs_two, one_mul, one_mul]

/-- **THE DESIGN'S RULE TIES THE TWO.** At a quarter turn per e-fold (`ω = πr/2`, DESIGN 11.193's
`omega_b = pi/(2 tau_b)`, `r > 0`) the chord `2|sin(ω/2)|` is at most `πr/2` and at most `(π/2) e^r` times the amplitude
step `1 − e^{−r}`: in a slow bell phase's step vanishes too, at most about `π/2` times amplitude's. -/
theorem age_resolution_design {r ω : ℝ} (hr : 0 < r) (hω : ω = Real.pi * r / 2) :
    2 * |Real.sin (ω / 2)| ≤ Real.pi * r / 2 ∧
      2 * |Real.sin (ω / 2)| ≤ Real.pi / 2 * Real.exp r * (1 - Real.exp (-r)) := by
  have h1 : 2 * |Real.sin (ω / 2)| ≤ Real.pi * r / 2 := by
    have h := Real.abs_sin_le_abs (x := ω / 2)
    rw [abs_of_pos (show 0 < ω / 2 by rw [hω]; positivity)] at h
    rw [hω] at h ⊢
    linarith
  refine ⟨h1, h1.trans ?_⟩
  rw [mul_assoc, mul_sub, mul_one, ← Real.exp_add, add_neg_cancel, Real.exp_zero]
  nlinarith [Real.pi_pos, Real.add_one_le_exp r]

/-! ## A quarter turn per trial: the previous trial in quadrature -/

/-- `conj (e^{ix}) = e^{−ix}`. -/
theorem conj_exp_mul_I (x : ℝ) : conj (exp ((x : ℂ) * I)) = exp (((-x : ℝ) : ℂ) * I) := by
  rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I]; congr 1; push_cast; ring

/-- **THE TUNED READ.** The row tuned to age `D` (`|c| = 1`) reads an impulse `A c` of its item at age `τ` at weight
`A e^{−rτ} cos(ω(τ − D))`. -/
theorem read_tuned (A r ω D τ : ℝ) {c : ℂ} (hc : ‖c‖ = 1) :
    read1 (tuned c ω D) (struck A r ω c τ) = A * Real.exp (-(r * τ)) * Real.cos (ω * (τ - D)) := by
  have hcc : conj c * c = 1 := by rw [Complex.conj_mul', hc]; norm_num
  rw [read1, tuned, impulse_eq, map_mul, conj_exp_mul_I,
    show ∀ a e₁ e₂ : ℂ, conj c * e₁ * (a * (c * e₂)) = a * (conj c * c) * (e₁ * e₂) from fun _ _ _ => by ring,
    hcc, mul_one, ← exp_add,
    show ((-(ω * D) : ℝ) : ℂ) * I + ((ω * τ : ℝ) : ℂ) * I = ((ω * (τ - D) : ℝ) : ℂ) * I by push_cast; ring,
    Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re]

/-- **A QUARTER TURN PER TRIAL PUTS THE PREVIOUS TRIAL IN QUADRATURE.** With `ωP = π/2` (`P` the trial length), the row
tuned to age `D` reads the occurrence of its item `k` trials older at weight `A e^{−r(D + kP)} cos(kπ/2)`: `A e^{−rD}`
at `k = 0`, exactly 0 at `k = 1` (the previous trial) and at every odd `k`, `(−1)^m A e^{−r(D + 2mP)}` at `k = 2m`. -/
theorem quadrature_previous (A r ω P D : ℝ) {c : ℂ} (hc : ‖c‖ = 1) (hP : ω * P = Real.pi / 2) (k : ℕ) :
    read1 (tuned c ω D) (struck A r ω c (D + k * P)) = A * Real.exp (-(r * (D + k * P))) * Real.cos (k * Real.pi / 2) ∧
      read1 (tuned c ω D) (struck A r ω c D) = A * Real.exp (-(r * D)) ∧
      read1 (tuned c ω D) (struck A r ω c (D + P)) = 0 ∧
      (Odd k → read1 (tuned c ω D) (struck A r ω c (D + k * P)) = 0) ∧
      (∀ m : ℕ, k = 2 * m →
        read1 (tuned c ω D) (struck A r ω c (D + k * P)) = (-1) ^ m * (A * Real.exp (-(r * (D + k * P))))) := by
  have hk : ∀ j : ℕ, read1 (tuned c ω D) (struck A r ω c (D + j * P))
      = A * Real.exp (-(r * (D + j * P))) * Real.cos (j * Real.pi / 2) := fun j => by
    rw [read_tuned A r ω D _ hc, show ω * (D + j * P - D) = j * (ω * P) by ring, hP]
    congr 2; ring
  refine ⟨hk k, by simpa using hk 0, by simpa using hk 1, ?_, ?_⟩
  · rintro ⟨m, rfl⟩
    rw [hk, Real.cos_eq_zero_iff.mpr ⟨m, by push_cast; ring⟩, mul_zero]
  · rintro m rfl
    rw [hk, show ((2 * m : ℕ) : ℝ) * Real.pi / 2 = (m : ℝ) * Real.pi by push_cast; ring, Real.cos_nat_mul_pi]
    ring

/-- **THE PREVIOUS TRIAL IS INVISIBLE.** A bell struck by the impulse `A c` of an item, left to ring one trial `P`
(`ωP = π/2`), struck by the same item again and read `D` later through the row tuned to age `D`, reads exactly
`A e^{−rD}`: the earlier occurrence contributes `A e^{−r(D + P)} cos(π/2) = 0`. -/
theorem previous_invisible (A r ω P D : ℝ) {c : ℂ} (hc : ‖c‖ = 1) (hP : ω * P = Real.pi / 2) :
    read1 (tuned c ω D) (evolve r ω (impulse A c (struck A r ω c P)) D) = A * Real.exp (-(r * D)) := by
  have hsplit : evolve r ω (impulse A c (struck A r ω c P)) D = struck A r ω c (D + P) + struck A r ω c D := by
    simp only [struck]
    rw [impulse, evolve_add, evolve_evolve, add_comm P D]
    simp only [impulse, zero_add]
  obtain ⟨-, h0, h1, -, -⟩ := quadrature_previous A r ω P D hc hP 0
  rw [hsplit, read1, mul_add, Complex.add_re, ← read1, ← read1, h1, h0, zero_add]

/-! ## Complex rows: the same LMS rate -/

section ComplexRows

variable {N : ℕ}

/-- A complex row's read of a bank state: `Re (Σₙ conj (w n) z n)`. -/
noncomputable def cread (w z : Fin N → ℂ) : ℝ := (∑ n, conj (w n) * z n).re

/-- One write of the complex delta rule on the reading `x`: `w ↦ w + η (t − Re⟨w, x⟩) x`. -/
noncomputable def cwrite (η t : ℝ) (x w : Fin N → ℂ) : Fin N → ℂ :=
  fun n => w n + ((η * (t - cread w x) : ℝ) : ℂ) * x n

/-- **A COMPLEX ROW IS A REAL ROW ON 2N COORDINATES**: `Re⟨w, z⟩ = Σₙ (Re w Re z + Im w Im z)`. -/
theorem cread_realify (w z : Fin N → ℂ) : cread w z = ∑ n, ((w n).re * (z n).re + (w n).im * (z n).im) := by
  simp only [cread, Complex.re_sum, Complex.mul_re, Complex.conj_re, Complex.conj_im]
  exact Finset.sum_congr rfl fun n _ => by ring

/-- One complex write on `x` moves any read `Re⟨·, y⟩` by `η (t − Re⟨w, x⟩) Re⟨x, y⟩`. -/
theorem cwrite_read (η t : ℝ) (x w y : Fin N → ℂ) :
    cread (cwrite η t x w) y = cread w y + η * (t - cread w x) * cread x y := by
  unfold cwrite
  generalize η * (t - cread w x) = a
  simp only [cread_realify, Complex.add_re, Complex.add_im, Complex.re_ofReal_mul, Complex.im_ofReal_mul,
    Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun n _ => by ring

/-- A reading reads itself at its power `Σₙ |x n|²`. -/
theorem cread_self (x : Fin N → ℂ) : cread x x = ∑ n, ‖x n‖ ^ 2 := by
  rw [cread_realify]
  exact Finset.sum_congr rfl fun n _ => by rw [Complex.sq_norm, Complex.normSq_apply]

/-- ReadingBudget's LMS mean step, restated: `μ ↦ μ + x (t − μ)` (for a complex row, `x = η |s|²`). -/
def matchStep (x t μ : ℝ) : ℝ := μ + x * (t - μ)

/-- ReadingBudget's `writesNeeded`, restated: `log(t/(t − θ))/(−log(1 − x))`. -/
noncomputable def writesNeeded (t θ x : ℝ) : ℝ := Real.log (t / (t - θ)) / -Real.log (1 - x)

/-- **THE NOISELESS READING FOLLOWS THE LMS STEP EXACTLY.** On the reading `x = s u` (`Σₙ |u n|² = 1`), one complex
write moves the read of `x` by the LMS mean step at rate `η |s|²`. -/
theorem complex_write_step (η t : ℝ) (s : ℂ) {u : Fin N → ℂ} (hu : ∑ n, ‖u n‖ ^ 2 = 1) (w : Fin N → ℂ) :
    cread (cwrite η t (fun n => s * u n) w) (fun n => s * u n)
      = matchStep (η * ‖s‖ ^ 2) t (cread w (fun n => s * u n)) := by
  have hx : cread (fun n => s * u n) (fun n => s * u n) = ‖s‖ ^ 2 := by
    rw [cread_self]; simp only [norm_mul, mul_pow, ← Finset.mul_sum, hu, mul_one]
  rw [cwrite_read, hx, matchStep]; ring

/-- Write after write from the zero row, the read of `x = s u` is the LMS mean recursion's `k`-th term. -/
theorem complex_rule_realizes (η t : ℝ) (s : ℂ) {u : Fin N → ℂ} (hu : ∑ n, ‖u n‖ ^ 2 = 1) (k : ℕ) :
    cread ((cwrite η t (fun n => s * u n))^[k] 0) (fun n => s * u n) = (matchStep (η * ‖s‖ ^ 2) t)^[k] 0 := by
  induction k with
  | zero => simp [cread]
  | succ k ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', complex_write_step η t s hu, ih]

/-- The recursion's closed form from 0: `t (1 − (1 − x)^k)` (ReadingBudget's `meanMatch`). -/
theorem lms_closed (x t : ℝ) (k : ℕ) : (matchStep x t)^[k] 0 = t * (1 - (1 - x) ^ k) := by
  induction k with
  | zero => simp
  | succ k ih => rw [Function.iterate_succ_apply', ih, matchStep]; ring

/-- The threshold law (ReadingBudget's `writesNeeded_iff`, reproved): for `0 < θ < t`, `0 < x < 1`, `k` steps reach
`θ` iff `k ≥ writesNeeded t θ x`. -/
theorem lms_threshold {t θ x : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hx0 : 0 < x) (hx1 : x < 1) (k : ℕ) :
    θ ≤ (matchStep x t)^[k] 0 ↔ writesNeeded t θ x ≤ k := by
  have ht : 0 < t := hθ.trans hθt
  have h1 : 0 < 1 - x := by linarith
  have hlog : 0 < -Real.log (1 - x) := neg_pos.2 (Real.log_neg h1 (by linarith))
  have e1 : θ ≤ t * (1 - (1 - x) ^ k) ↔ (1 - x) ^ k ≤ (t - θ) / t := by
    rw [le_div_iff₀ ht]; constructor <;> intro h <;> linarith
  rw [lms_closed, e1, ← Real.log_le_log_iff (pow_pos h1 k) (div_pos (by linarith) ht), Real.log_pow, writesNeeded,
    div_le_iff₀ hlog, show t / (t - θ) = ((t - θ) / t)⁻¹ by rw [inv_div], Real.log_inv]
  constructor <;> intro h <;> linarith

/-- **A COMPLEX ROW LEARNS AT THE SAME LMS RATE AS A REAL ONE.** On a context of complex amplitude `s` along a unit
direction `u`, the LMS mean match after `k` consistent writes is `t (1 − (1 − η|s|²)^k)`, the complex delta rule on the
noiseless reading `s u` realizes it exactly, and `k` writes reach `θ` iff `k ≥ log(t/(t − θ))/(−log(1 − η|s|²))`. The
rate is `η` times the share `|s|²`, as for a real row (`cread_realify`): phase costs no extra writes per unit share. -/
theorem complex_lms {η t θ : ℝ} {s : ℂ} (hθ : 0 < θ) (hθt : θ < t) (h0 : 0 < η * ‖s‖ ^ 2) (h1 : η * ‖s‖ ^ 2 < 1)
    {u : Fin N → ℂ} (hu : ∑ n, ‖u n‖ ^ 2 = 1) (k : ℕ) :
    (matchStep (η * ‖s‖ ^ 2) t)^[k] 0 = t * (1 - (1 - η * ‖s‖ ^ 2) ^ k) ∧
      cread ((cwrite η t (fun n => s * u n))^[k] 0) (fun n => s * u n) = t * (1 - (1 - η * ‖s‖ ^ 2) ^ k) ∧
      (θ ≤ (matchStep (η * ‖s‖ ^ 2) t)^[k] 0 ↔ Real.log (t / (t - θ)) / -Real.log (1 - η * ‖s‖ ^ 2) ≤ k) :=
  ⟨lms_closed _ _ k, (complex_rule_realizes η t s hu k).trans (lms_closed _ _ k), lms_threshold hθ hθt h0 h1 k⟩

end ComplexRows

/-! ## A remark on capacity -/

/-- **AT MOST ⌊N/|V|⌋ ITEMS.** PhaseBinding's `ringing_capacity` (clean recall of every `T`-item sequence over `V` on a
ringing bank of `N` bells on the Fourier clock needs `T |V| ≤ N`) gives `T ≤ ⌊N/|V|⌋` (`|V| ≥ 1`). -/
theorem capacity_floor {T V N : ℕ} (hV : 0 < V) (h : T * V ≤ N) : T ≤ N / V := (Nat.le_div_iff_mul_le hV).mpr h

/-- With `N = 768` bells and `|V| = 72` items, a clean sequence holds at most 10 items (`10 · 72 ≤ 768 < 11 · 72`). -/
theorem capacity_768_72 {T : ℕ} (h : T * 72 ≤ 768) : T ≤ 10 ∧ 10 * 72 ≤ 768 ∧ 768 < 11 * 72 :=
  ⟨by simpa using capacity_floor (by norm_num) h, by norm_num, by norm_num⟩

/-! ## Bounded theorem-graph surface -/

def node_impulse_clean : NodeMeta :=
  { decl := ``impulse_clean, rung := 0, kind := .proven, root := .mathematics,
    title := "THE IMPULSE STRIKE GIVES A CLEAN CLOCK: after an impulse g c (|c| = 1) from rest a bell ringing as z0 e^{(-r + i omega) t} has z(t)/|z(t)| = c e^{i omega t} for every strength g > 0: its phase at age t is arg c + omega t, with no offset",
    paper := "PhaseRead.lean; PhaseClock, ReadingBudget; DESIGN 11.193",
    imports := ["a linear bell ringing as z0 e^{(-r + i omega) t} between strikes (model; PhaseClock's bell)",
      "the impulse strike as an instantaneous added phasor g c (idealization of a short fixed-energy kick)"] }

def node_relax_offset : NodeMeta :=
  { decl := ``relax_offset, rung := 0, kind := .proven, root := .mathematics,
    title := "A RELAXING STRIKE STARTS THE CLOCK AT A STRENGTH-DEPENDENT OFFSET: for omega != 0 the soft ceiling's steady value g B v/(g + r - i omega) has phase arg v - arg(g + r - i omega), so two strengths g1 != g2 settle at different phases and leave the bell at different phases after every long enough lit time (DESIGN 11.162's finding; by duration: relax_duration)",
    paper := "PhaseRead.lean; PhaseClock, ReadingBudget; DESIGN 11.193",
    imports := ["the as-built soft-ceiling strike as dz/dt = (-r + i omega) z + g (B v - z) over one lit interval at constant g, B, v (model; relax_solves checks the closed form)"] }

def node_age_resolution : NodeMeta :=
  { decl := ``age_resolution, rung := 0, kind := .proven, root := .mathematics,
    title := "PHASE RESOLVES AGE AT A CONSTANT ANGLE, AMPLITUDE BY 1 - e^(-r): neighbouring ages of one impulse differ in relative amplitude by 1 - e^(-r) <= r and in phase by the chord 2|sin(omega/2)| at every age and rate (at a fixed omega; at the design's quarter turn per e-fold the chord is at most (pi/2) e^r times the amplitude step: age_resolution_design)",
    paper := "PhaseRead.lean; PhaseClock, ReadingBudget; DESIGN 11.193",
    imports := ["a linear bell and an impulse strike, no noise (model; the clock's blur is PhaseClock's phase_variance_le_iff)"] }

def node_quadrature_previous : NodeMeta :=
  { decl := ``quadrature_previous, rung := 0, kind := .proven, root := .mathematics,
    title := "A QUARTER TURN PER TRIAL PUTS THE PREVIOUS TRIAL'S ITEM IN QUADRATURE: with omega P = pi/2 a row tuned to an item at age D reads its occurrence k trials older at weight A e^(-r(D + kP)) cos(k pi/2): exactly 0 for odd k (the previous trial's included), sign-alternating for even k",
    paper := "PhaseRead.lean; PhaseClock, ReadingBudget; DESIGN 11.193",
    imports := ["a fixed trial length P with omega P = pi/2 exactly (model choice)",
      "a complex row read Re(conj w z) (model; as built by default rows read amplitude and bell_omega is off)"] }

def node_complex_lms : NodeMeta :=
  { decl := ``complex_lms, rung := 0, kind := .proven, root := .mathematics,
    title := "A COMPLEX ROW LEARNS AT THE SAME LMS RATE AS A REAL ONE: the complex delta rule w <- w + eta (t - Re<w, x>) x on a context of complex amplitude s closes its mean match as t(1 - (1 - eta |s|^2)^k), reaching theta iff k >= log(t/(t - theta))/(-log(1 - eta |s|^2)) (exact on the noiseless reading)",
    paper := "PhaseRead.lean; PhaseClock, ReadingBudget; DESIGN 11.193",
    imports := ["the least-mean-squares mean recursion along the context, the rest of the reading averaging out (model; ReadingBudget's)"] }

end Foundation.Rung0.PhaseRead
