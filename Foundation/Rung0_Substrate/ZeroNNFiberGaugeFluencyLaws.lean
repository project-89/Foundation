/-
Rung 0 (substrate) — MULTI-FIBER VERTICAL GAUGE CONSERVATION, PYTHAGOREAN FIBER-KL
DECOMPOSITION, LEGENDRE KL-BUDGETED COUPLING & FLUENCY PERPLEXITY CEILING LAWS (`Edge 23`).

WHAT IS PROVEN (kernel-checked; zero `sorry`, zero warnings, standard axioms
`[propext, Classical.choice, Quot.sound]` only):

Directly extends `ContinuousLanguageConservationAndEquivarianceLaws` Theorem 1 (which established
2-class `F / Fᶜ` syntax-marginal conservation and telegraphic collapse of unnormalized additive PoE
at fixed `β`) and `ZeroNNAsymmetricBrainLanguageLaws` `Edge 19` (Amari `e`-flat Gibbs tilt KL-energy
derivatives) to **arbitrary finite multi-fiber syntactic partitions `π : Fin V → Fin R`** (such as
Wave 14A's 128 spectral syntactic role classes `cid128`) and **slot-adaptive Legendre KL-budgeted
coupling `β*(κ)`**:

1. **`Edge 23a` (`multi_fiber_gauge_conservation_and_pointwise_frozen_identity`):**
   For ANY vocabulary partition `π : Fin V → Fin R`, positive simplex `p`, brain energy `E`, and
   coupling `β : ℝ`:
   - `fiberGaugeDist π p E β` is a strictly positive probability simplex on `Fin V`;
   - **Exact Multi-Fiber Marginal Conservation:** `fiberMass π (fiberGaugeDist π p E β) r = fiberMass π p r`
     simultaneously for ALL `r : Fin R` (zero eviction of closed-class OR any open syntactic role!);
   - **Full Vertical Gauge-Shift Invariance:** `fiberGaugeDist π p (fun v => E v + c (π v)) β = fiberGaugeDist π p E β`
     for ANY fiberwise gauge shift `c : Fin R → ℝ`;
   - **Pointwise Frozen/Constant-Fiber Identity:** on any fiber where `E` is constant (including
     `E ≡ 0`), `fiberGaugeDist π p E β v = p v` pointwise (strictly stronger than pairwise log-odds invariance);
   - **Within-Fiber Equal-Energy Log-Odds Invariance:** `π u = π v ∧ E u = E v → log(q u / q v) = log(p u / p v)`;
   - **Monotone Brain Semantic Lift:** exact derivative `d/dβ E_{q_β}[E] = ∑_r P_r Var_{q_β|r}(E) ≥ 0`,
     global monotonicity in `β`, and strict monotonicity (`StrictMono`) + strict semantic lift for `β > 0`
     whenever ANY fiber contains two distinct-energy tokens.

2. **`Edge 23b` (`pythagorean_multi_fiber_kl_chain_rule_and_zero_skeleton_tax`):**
   For ANY partition `π : Fin V → Fin R` and ANY positive simplex distributions `q, p` on `Fin V`:
   - **Exact Pythagorean Chain Rule:** `D_KL(q ‖ p) = fiberSkeletonKL π q p + withinFiberKL π q p`,
     with BOTH components non-negative (`0 ≤ fiberSkeletonKL π q p`, `0 ≤ withinFiberKL π q p`)
     and bounded above by `finiteKL q p`;
   - **Strict Syntactic-Skeleton Tax Law:** `fiberSkeletonKL π q p = 0 ↔ ∀ r, fiberMass π q r = fiberMass π p r`
     (so ANY distribution violating ANY syntactic fiber marginal pays strictly positive wasted cross-fiber KL tax);
   - **Zero Skeleton Tax of Fiber-Gauge Coupling:** `fiberSkeletonKL π (fiberGaugeDist π p E β) p = 0`
     and `finiteKL (fiberGaugeDist π p E β) p = withinFiberKL π (fiberGaugeDist π p E β) p`;
   - **Partition Refinement Dominance:** conserving a fine partition `π_fine` (e.g. 128 spectral
     role classes) automatically conserves every coarsening `π_coarse = f ∘ π_fine` with zero coarse
     skeleton tax.

3. **`Edge 23c` (`legendre_kl_budgeted_fiber_gauge_existence_uniqueness_optimality_and_ppl_ceiling`):**
   For ANY partition `π : Fin V → Fin R`, positive simplex `p`, and brain energy `E`:
   - **Exact Multi-Fiber KL Identity & Derivative:**
     `finiteKL (fiberGaugeDist π p E β) p = β * E_{q_β}[E] - ∑_r P_r log(Z_r(β) / P_r)`,
     `finiteKL (fiberGaugeDist π p E 0) p = 0`, and
     `HasDerivAt (fun b => finiteKL (fiberGaugeDist π p E b) p) (β * ∑_r P_r Var_{q_β|r}(E)) β`;
   - **Exact Sharp Asymptotic Ceiling & Unique Slot-Adaptive `β*(κ)`:** whenever
     `∃ u v, π u = π v ∧ E u ≠ E v`, `β ↦ D_KL(q_β ‖ p)` is strictly increasing on `[0, ∞)`, strictly
     below `κ_max := ∑_r P_r log(P_r / p(argmax_{S_r} E)) > 0`, and converges (`Tendsto`) to `κ_max`
     as `β → +∞`, so for EVERY budget `κ ∈ [0, κ_max)` there exists a **UNIQUE** `β* ≥ 0` achieving
     `D_KL(q_{β*} ‖ p) = κ` (with `0 < κ → 0 < β*`);
   - **Global Constrained Variational Optimality (on the positive simplex):** at ANY `β* ≥ 0` with
     `κ = D_KL(q_{β*} ‖ p)`, among ALL positive simplex distributions `q` conserving all `R` fiber
     marginals and obeying `D_KL(q ‖ p) ≤ κ`, `q_{β*}` **UNIQUELY MAXIMIZES** expected brain energy
     `E_q[E]` via the exact gap identity `β* (E_{q_{β*}}[E] - E_q[E]) = D_KL(q ‖ q_{β*}) + (κ - D_KL(q ‖ p)) ≥ 0`;
   - **Exact Cross-Entropy & Perplexity Ceiling:** for any `q` with `D_KL(q ‖ p) ≤ κ`,
     `CE(q, p) = H(q) + D_KL(q ‖ p) ≤ H(q) + κ` and `exp(CE(q, p)) ≤ exp(H(q)) * exp(κ)`.

4. **`Edge 23d` (`autoregressive_sequence_kl_budget_perplexity_ceiling`):**
   For any `T ≥ 1` step-indexed positive simplex distributions `q_t, p_t` with per-step KL budgets
   `D_KL(q_t ‖ p_t) ≤ κ_t`:
   - Exact additive trajectory expected cross-entropy / entropy / KL decomposition;
   - Mean expected per-step cross-entropy and geometric-mean expected perplexity ceiling
     `exp((1/T) ∑_t CE(q_t, p_t)) ≤ exp((1/T) ∑_t H(q_t)) * exp((1/T) ∑_t κ_t)`, specializing under
     a uniform per-step budget `∀ t, κ_t ≤ κ` to `≤ exp(H̄_T(q)) * exp(κ)` (with `T`-independent
     multiplicative overhead factor `exp(κ)` relative to `exp(H̄_T(q))`) and directly instantiating
     to `q_t = fiberGaugeDist π (p_t) (E_t) (β_t)`.

HARD BOUNDARY (do not round up):
- Proves pure finite-dimensional information-geometric, variational, and calculus identities
  (`root := .mathematics`, `rung := 0`). Does NOT prove software runtime conformance, nor claim that
  an empirical language engine or human brain achieves any specific external perplexity number without
  empirical measurement.
- In `Edge 23d`, `exp((1/T) ∑_t CE(q_t, p_t))` bounds the exponential of the average *expected*
  per-step cross-entropy for a fixed sequence of conditional distributions `(q_t, p_t)` — NOT the
  realized sample NLL `exp((1/T) ∑_t (-log p_t(w_t)))` of a single drawn trajectory (which carries
  sampling variance) and NOT `E[exp(NLL)]` (Jensen's inequality points the opposite direction). Under
  autoregressive decoding, prefix drift can also change the conditional distributions `(p_t, q_t)`
  and `H(q_t)` itself (which can exceed `H(p_t)` if energy flattens a sharp prior); the length-`T`
  independence applies strictly to the multiplicative overhead factor `exp(κ)` over `exp(H̄_T(q))`.
-/

import Mathlib
import Foundation.Meta

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ZeroNNFiberGaugeFluencyLaws

open Foundation.Meta
open Filter Finset
open scoped BigOperators Topology

noncomputable section

/-! ## Shared Definitions: Multi-Fiber Partition, Fiber-Gauge Distribution & Information Quantities -/

/-- Strictly positive probability simplex predicate on `Fin V`. -/
def IsPosSimplex {V : ℕ} (p : Fin V → ℝ) : Prop :=
  (∀ v : Fin V, 0 < p v) ∧ ∑ v : Fin V, p v = 1

/-- Token fiber `π⁻¹(r) ⊆ Fin V` for syntactic role `r : Fin R`. -/
def fiberSet {V R : ℕ} (π : Fin V → Fin R) (r : Fin R) : Finset (Fin V) :=
  Finset.univ.filter (fun v => π v = r)

/-- Total probability mass of fiber `r` under distribution `p`. -/
def fiberMass {V R : ℕ} (π : Fin V → Fin R) (p : Fin V → ℝ) (r : Fin R) : ℝ :=
  ∑ v ∈ fiberSet π r, p v

/-- Within-fiber Boltzmann partition function `Z_r(β) = ∑_{v ∈ π⁻¹(r)} p_v exp(β E_v)`. -/
def fiberZ {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (β : ℝ) (r : Fin R) : ℝ :=
  ∑ v ∈ fiberSet π r, p v * Real.exp (β * E v)

/-- Within-fiber conditional tilted probability `q_β(v | r) = p_v exp(β E_v) / Z_r(β)`
    for `π v = r` and `0` off-fiber (so `q_β(· | r)` is a genuine conditional PMF on `Fin V`). -/
def fiberCondProb {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (β : ℝ) (r : Fin R)
    (v : Fin V) : ℝ :=
  if π v = r then p v * Real.exp (β * E v) / fiberZ π p E β r else 0

/-- Multi-fiber vertical gauge-coupled distribution:
    `q^{fib}_β(v) = P_π(π(v)) · (p_v exp(β E_v) / Z_{π(v)}(β))`. -/
def fiberGaugeDist {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (β : ℝ) (v : Fin V) : ℝ :=
  fiberMass π p (π v) * fiberCondProb π p E β (π v) v

/-- Within-fiber conditional mean of brain energy `E`. -/
def fiberMean {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (β : ℝ) (r : Fin R) : ℝ :=
  ∑ v ∈ fiberSet π r, fiberCondProb π p E β r v * E v

/-- Within-fiber conditional variance of brain energy `E`. -/
def fiberVar {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (β : ℝ) (r : Fin R) : ℝ :=
  ∑ v ∈ fiberSet π r, fiberCondProb π p E β r v * (E v - fiberMean π p E β r) ^ 2

/-- Total expected brain energy under `fiberGaugeDist`. -/
def fiberTotalMean {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (β : ℝ) : ℝ :=
  ∑ v : Fin V, fiberGaugeDist π p E β v * E v

/-- Total fiber-weighted conditional variance `∑_r P_r Var_{q_β|r}(E)`. -/
def fiberTotalVar {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (β : ℝ) : ℝ :=
  ∑ r : Fin R, fiberMass π p r * fiberVar π p E β r

/-- Finite KL divergence `D_KL(q ‖ p) = ∑_v q_v log(q_v / p_v)`. -/
def finiteKL {V : ℕ} (q p : Fin V → ℝ) : ℝ :=
  ∑ v : Fin V, q v * Real.log (q v / p v)

/-- Cross-fiber syntactic-skeleton KL divergence `D_KL(Q_π ‖ P_π)`. -/
def fiberSkeletonKL {V R : ℕ} (π : Fin V → Fin R) (q p : Fin V → ℝ) : ℝ :=
  ∑ r : Fin R,
    if 0 < fiberMass π q r then
      fiberMass π q r * Real.log (fiberMass π q r / fiberMass π p r)
    else 0

/-- Within-fiber conditional KL divergence `∑_r Q_r D_KL(q(·|r) ‖ p(·|r))`. -/
def withinFiberKL {V R : ℕ} (π : Fin V → Fin R) (q p : Fin V → ℝ) : ℝ :=
  ∑ r : Fin R,
    if 0 < fiberMass π q r then
      fiberMass π q r *
        (∑ v ∈ fiberSet π r,
          (q v / fiberMass π q r) *
            Real.log ((q v / fiberMass π q r) / (p v / fiberMass π p r)))
    else 0

/-- Cross-entropy `CE(q, p) = -∑_v q_v log p_v`. -/
def crossEntropy {V : ℕ} (q p : Fin V → ℝ) : ℝ :=
  -(∑ v : Fin V, q v * Real.log (p v))

/-- Shannon entropy `H(q) = -∑_v q_v log q_v`. -/
def shannonEntropy {V : ℕ} (q : Fin V → ℝ) : ℝ :=
  -(∑ v : Fin V, q v * Real.log (q v))

/-- Maximum energy attained on a nonempty fiber `r` (`0` on empty fibers). -/
def fiberMaxE {V R : ℕ} (π : Fin V → Fin R) (E : Fin V → ℝ) (r : Fin R) : ℝ :=
  if h : (fiberSet π r).Nonempty then (fiberSet π r).sup' h E else 0

/-- Maximizer subset `argmax_{v ∈ π⁻¹(r)} E(v)` on fiber `r`. -/
def fiberArgmaxSet {V R : ℕ} (π : Fin V → Fin R) (E : Fin V → ℝ) (r : Fin R) : Finset (Fin V) :=
  (fiberSet π r).filter (fun v => E v = fiberMaxE π E r)

/-- Sharp asymptotic KL ceiling `κ_max = ∑_r P_r log(P_r / p(argmax_{S_r} E))` as `β → +∞`. -/
def fiberKLMax {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) : ℝ :=
  ∑ r : Fin R,
    if 0 < fiberMass π p r then
      fiberMass π p r *
        Real.log (fiberMass π p r / (∑ v ∈ fiberArgmaxSet π E r, p v))
    else 0

/-! ## Helper Lemmas (Partition Sums, Fiber Positivity, Gibbs Inequality & Calculus) -/

private lemma sum_over_fibers {V R : ℕ} (π : Fin V → Fin R) (f : Fin V → ℝ) :
    ∑ v : Fin V, f v = ∑ r : Fin R, ∑ v ∈ fiberSet π r, f v := by
  classical
  have h := Finset.sum_fiberwise_of_maps_to
    (s := (Finset.univ : Finset (Fin V))) (t := (Finset.univ : Finset (Fin R)))
    (g := π) (f := f) (fun _ _ => Finset.mem_univ _)
  exact h.symm

private lemma mem_fiberSet_self {V R : ℕ} (π : Fin V → Fin R) (v : Fin V) :
    v ∈ fiberSet π (π v) := by
  simp [fiberSet]

private lemma fiberSet_nonempty_iff_mass_pos {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (r : Fin R) :
    (fiberSet π r).Nonempty ↔ 0 < fiberMass π p r := by
  constructor
  · intro hne
    exact Finset.sum_pos (fun v _ => hp v) hne
  · intro hpos
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty] at h
    simp [fiberMass, h] at hpos

private lemma fiberMass_nonneg {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (r : Fin R) :
    0 ≤ fiberMass π p r :=
  Finset.sum_nonneg (fun v _ => (hp v).le)

private lemma fiberMass_pos_of_mem {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (v : Fin V) :
    0 < fiberMass π p (π v) :=
  (fiberSet_nonempty_iff_mass_pos π hp (π v)).mp ⟨v, mem_fiberSet_self π v⟩

private lemma fiberZ_pos_of_nonempty {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) {r : Fin R}
    (hne : (fiberSet π r).Nonempty) :
    0 < fiberZ π p E β r :=
  Finset.sum_pos (fun v _ => mul_pos (hp v) (Real.exp_pos _)) hne

private lemma fiberZ_pos_of_mass_pos {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) {r : Fin R}
    (hr : 0 < fiberMass π p r) :
    0 < fiberZ π p E β r :=
  fiberZ_pos_of_nonempty π hp E β ((fiberSet_nonempty_iff_mass_pos π hp r).mpr hr)

private lemma fiberCondProb_pos {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) {r : Fin R}
    (hr : 0 < fiberMass π p r) {v : Fin V} (hv : v ∈ fiberSet π r) :
    0 < fiberCondProb π p E β r v := by
  have hπ : π v = r := (Finset.mem_filter.mp hv).2
  simp only [fiberCondProb, hπ, ↓reduceIte]
  exact div_pos (mul_pos (hp v) (Real.exp_pos _)) (fiberZ_pos_of_mass_pos π hp E β hr)

private lemma fiberCondProb_sum_one {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) {r : Fin R}
    (hr : 0 < fiberMass π p r) :
    ∑ v ∈ fiberSet π r, fiberCondProb π p E β r v = 1 := by
  have hcongr : ∑ v ∈ fiberSet π r, fiberCondProb π p E β r v =
      ∑ v ∈ fiberSet π r, p v * Real.exp (β * E v) / fiberZ π p E β r :=
    Finset.sum_congr rfl fun v hv => by
      simp only [fiberCondProb, (Finset.mem_filter.mp hv).2, ↓reduceIte]
  rw [hcongr, ← Finset.sum_div]
  exact div_self (fiberZ_pos_of_mass_pos π hp E β hr).ne'

private lemma fiberGaugeDist_pos {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) (v : Fin V) :
    0 < fiberGaugeDist π p E β v := by
  have hm : 0 < fiberMass π p (π v) := fiberMass_pos_of_mem π hp v
  exact mul_pos hm (fiberCondProb_pos π hp E β hm (mem_fiberSet_self π v))

private lemma fiberGaugeDist_fiberMass {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) (r : Fin R) :
    fiberMass π (fiberGaugeDist π p E β) r = fiberMass π p r := by
  by_cases hr : (fiberSet π r).Nonempty
  · have hm : 0 < fiberMass π p r := (fiberSet_nonempty_iff_mass_pos π hp r).mp hr
    unfold fiberMass fiberGaugeDist
    have hcongr :
        ∑ v ∈ fiberSet π r, fiberMass π p (π v) * fiberCondProb π p E β (π v) v =
          ∑ v ∈ fiberSet π r, fiberMass π p r * fiberCondProb π p E β r v := by
      refine Finset.sum_congr rfl fun v hv => ?_
      have hπ : π v = r := (Finset.mem_filter.mp hv).2
      rw [hπ]
    rw [hcongr, ← Finset.mul_sum, fiberCondProb_sum_one π hp E β hm, mul_one]
    rfl
  · rw [Finset.not_nonempty_iff_eq_empty] at hr
    simp [fiberMass, hr]

private lemma fiberGaugeDist_sum_one {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : IsPosSimplex p) (E : Fin V → ℝ) (β : ℝ) :
    ∑ v : Fin V, fiberGaugeDist π p E β v = 1 := by
  rw [sum_over_fibers π (fiberGaugeDist π p E β)]
  have h :
      ∑ r : Fin R, ∑ v ∈ fiberSet π r, fiberGaugeDist π p E β v =
        ∑ r : Fin R, ∑ v ∈ fiberSet π r, p v := by
    refine Finset.sum_congr rfl fun r _ => ?_
    exact fiberGaugeDist_fiberMass π hp.1 E β r
  rw [h, ← sum_over_fibers π p, hp.2]

/-- Elementary Gibbs log inequality: for `a > 0, b > 0`, `a * log(a / b) ≥ a - b`,
    with equality iff `a = b`. -/
private lemma gibbs_term_ge_sub {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    a - b ≤ a * Real.log (a / b) := by
  have h1 : Real.log (b / a) ≤ b / a - 1 := by
    have h := Real.add_one_le_exp (Real.log (b / a))
    rw [Real.exp_log (div_pos hb ha)] at h
    linarith
  have hlog : Real.log (b / a) = -Real.log (a / b) := by
    rw [Real.log_div hb.ne' ha.ne', Real.log_div ha.ne' hb.ne']
    ring
  rw [hlog] at h1
  have hmul : a * (-Real.log (a / b)) ≤ a * (b / a - 1) :=
    mul_le_mul_of_nonneg_left h1 ha.le
  have hsimp : a * (b / a - 1) = b - a := by field_simp [ha.ne']
  linarith

private lemma gibbs_term_eq_sub_iff {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    a * Real.log (a / b) = a - b ↔ a = b := by
  constructor
  · intro heq
    have hlog_eq : Real.log (b / a) = b / a - 1 := by
      have hlog : Real.log (b / a) = -Real.log (a / b) := by
        rw [Real.log_div hb.ne' ha.ne', Real.log_div ha.ne' hb.ne']
        ring
      have h1 : Real.log (a / b) = (a - b) / a := by
        field_simp [ha.ne']
        linarith
      rw [hlog, h1]
      field_simp [ha.ne']
      ring
    by_contra hne
    have hba_ne : b / a ≠ 1 := by
      intro h1
      exact hne ((div_eq_one_iff_eq ha.ne').mp h1).symm
    have hstrict : b / a - 1 < Real.exp (b / a - 1) - 1 := by
      have hx : b / a - 1 ≠ 0 := sub_ne_zero.mpr hba_ne
      have hexp := Real.add_one_lt_exp hx
      linarith
    have hexp_eq : Real.exp (b / a - 1) = b / a := by
      rw [← hlog_eq, Real.exp_log (div_pos hb ha)]
    linarith
  · intro hab
    subst hab
    rw [div_self ha.ne', Real.log_one, mul_zero, sub_self]

/-- Finite KL non-negativity and strict positivity characterization on positive simplices. -/
private lemma finiteKL_nonneg_and_eq_zero_iff {V : ℕ} {q p : Fin V → ℝ}
    (hq : IsPosSimplex q) (hp : IsPosSimplex p) :
    0 ≤ finiteKL q p ∧ (finiteKL q p = 0 ↔ q = p) := by
  have hterm : ∀ v : Fin V, q v - p v ≤ q v * Real.log (q v / p v) :=
    fun v => gibbs_term_ge_sub (hq.1 v) (hp.1 v)
  have hsum_ge : ∑ v : Fin V, (q v - p v) ≤ finiteKL q p :=
    Finset.sum_le_sum (fun v _ => hterm v)
  have hsum0 : ∑ v : Fin V, (q v - p v) = 0 := by
    rw [Finset.sum_sub_distrib, hq.2, hp.2, sub_self]
  refine ⟨by linarith, ?_⟩
  constructor
  · intro hkl0
    have hall : ∀ v ∈ (Finset.univ : Finset (Fin V)),
        q v - p v = q v * Real.log (q v / p v) := by
      have hsub0 : ∑ v : Fin V, (q v * Real.log (q v / p v) - (q v - p v)) = 0 := by
        unfold finiteKL at hkl0
        rw [Finset.sum_sub_distrib]
        linarith
      have hnn : ∀ v ∈ (Finset.univ : Finset (Fin V)),
          0 ≤ q v * Real.log (q v / p v) - (q v - p v) :=
        fun v _ => sub_nonneg.mpr (hterm v)
      intro v hv
      have h0 := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp hsub0 v hv
      linarith
    funext v
    exact (gibbs_term_eq_sub_iff (hq.1 v) (hp.1 v)).mp (hall v (Finset.mem_univ v)).symm
  · intro hqp
    subst hqp
    unfold finiteKL
    refine Finset.sum_eq_zero fun v _ => ?_
    rw [div_self (hq.1 v).ne', Real.log_one, mul_zero]

private lemma fiberZ_hasDerivAt {V R : ℕ} (π : Fin V → Fin R)
    (p E : Fin V → ℝ) (r : Fin R) (β : ℝ) :
    HasDerivAt (fun b => fiberZ π p E b r)
      (∑ v ∈ fiberSet π r, p v * Real.exp (β * E v) * E v) β := by
  unfold fiberZ
  have hterm : ∀ v ∈ fiberSet π r,
      HasDerivAt (fun b => p v * Real.exp (b * E v)) (p v * Real.exp (β * E v) * E v) β := by
    intro v _
    have h1 : HasDerivAt (fun b : ℝ => b * E v) (E v) β := by
      simpa using (hasDerivAt_id β).mul_const (E v)
    have h2 : HasDerivAt (fun b : ℝ => Real.exp (b * E v)) (Real.exp (β * E v) * E v) β :=
      h1.exp
    simpa [mul_assoc] using h2.const_mul (p v)
  exact HasDerivAt.fun_sum hterm

private lemma fiberMean_hasDerivAt {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) {r : Fin R}
    (hr : 0 < fiberMass π p r) (β : ℝ) :
    HasDerivAt (fun b => fiberMean π p E b r) (fiberVar π p E β r) β := by
  have hZpos : 0 < fiberZ π p E β r := fiberZ_pos_of_mass_pos π hp E β hr
  have hZ_d := fiberZ_hasDerivAt π p E r β
  have hnum_d : HasDerivAt (fun b => ∑ v ∈ fiberSet π r, p v * Real.exp (b * E v) * E v)
      (∑ v ∈ fiberSet π r, p v * Real.exp (β * E v) * (E v) ^ 2) β := by
    refine HasDerivAt.fun_sum fun v _ => ?_
    have h1 : HasDerivAt (fun b : ℝ => b * E v) (E v) β := by
      simpa using (hasDerivAt_id β).mul_const (E v)
    have h2 : HasDerivAt (fun b : ℝ => Real.exp (b * E v)) (Real.exp (β * E v) * E v) β :=
      h1.exp
    have h3 := (h2.const_mul (p v)).mul_const (E v)
    convert h3 using 1
    ring
  have hfun_eq : (fun b => fiberMean π p E b r) =
      (fun b => (∑ v ∈ fiberSet π r, p v * Real.exp (b * E v) * E v) / fiberZ π p E b r) := by
    funext b
    unfold fiberMean
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun v hv => ?_
    simp only [fiberCondProb, (Finset.mem_filter.mp hv).2, ↓reduceIte]
    ring
  rw [hfun_eq]
  have hq := hnum_d.div hZ_d hZpos.ne'
  convert hq using 1
  have hsum1 : ∑ v ∈ fiberSet π r, fiberCondProb π p E β r v = 1 :=
    fiberCondProb_sum_one π hp E β hr
  have hvar : fiberVar π p E β r =
      (∑ v ∈ fiberSet π r, fiberCondProb π p E β r v * (E v) ^ 2) -
        (fiberMean π p E β r) ^ 2 := by
    unfold fiberVar
    have hexp :
        ∑ v ∈ fiberSet π r, fiberCondProb π p E β r v * (E v - fiberMean π p E β r) ^ 2 =
          (∑ v ∈ fiberSet π r, fiberCondProb π p E β r v * (E v) ^ 2) -
          2 * fiberMean π p E β r * (∑ v ∈ fiberSet π r, fiberCondProb π p E β r v * E v) +
          (fiberMean π p E β r) ^ 2 * (∑ v ∈ fiberSet π r, fiberCondProb π p E β r v) := by
      have hterm : ∀ v ∈ fiberSet π r,
          fiberCondProb π p E β r v * (E v - fiberMean π p E β r) ^ 2 =
            fiberCondProb π p E β r v * (E v) ^ 2 -
            2 * fiberMean π p E β r * (fiberCondProb π p E β r v * E v) +
            (fiberMean π p E β r) ^ 2 * fiberCondProb π p E β r v :=
        fun v _ => by ring
      rw [Finset.sum_congr rfl hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib,
          ← Finset.mul_sum, ← Finset.mul_sum]
    rw [hexp, hsum1]
    unfold fiberMean
    ring
  rw [hvar]
  have h1 : (∑ v ∈ fiberSet π r, p v * Real.exp (β * E v) * (E v) ^ 2) / fiberZ π p E β r =
      ∑ v ∈ fiberSet π r, fiberCondProb π p E β r v * (E v) ^ 2 := by
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun v hv => ?_
    simp only [fiberCondProb, (Finset.mem_filter.mp hv).2, ↓reduceIte]
    ring
  have h2 : (∑ v ∈ fiberSet π r, p v * Real.exp (β * E v) * E v) / fiberZ π p E β r =
      fiberMean π p E β r := by
    rw [Finset.sum_div]
    unfold fiberMean
    refine Finset.sum_congr rfl fun v hv => ?_
    simp only [fiberCondProb, (Finset.mem_filter.mp hv).2, ↓reduceIte]
    ring
  rw [← h1, ← h2]
  field_simp [hZpos.ne']

private lemma fiberTotalMean_eq_sum_fiberMean {V R : ℕ} (π : Fin V → Fin R)
    (p E : Fin V → ℝ) (β : ℝ) :
    fiberTotalMean π p E β = ∑ r : Fin R, fiberMass π p r * fiberMean π p E β r := by
  unfold fiberTotalMean
  rw [sum_over_fibers π]
  refine Finset.sum_congr rfl fun r _ => ?_
  unfold fiberMean fiberGaugeDist
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun v hv => ?_
  have hπ : π v = r := (Finset.mem_filter.mp hv).2
  rw [hπ, mul_assoc]

private lemma fiberTotalMean_hasDerivAt {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) :
    HasDerivAt (fiberTotalMean π p E) (fiberTotalVar π p E β) β := by
  have hfun : fiberTotalMean π p E =
      fun b => ∑ r : Fin R, fiberMass π p r * fiberMean π p E b r :=
    funext (fiberTotalMean_eq_sum_fiberMean π p E)
  rw [hfun]
  unfold fiberTotalVar
  refine HasDerivAt.fun_sum fun r _ => ?_
  by_cases hr : 0 < fiberMass π p r
  · exact (fiberMean_hasDerivAt π hp E hr β).const_mul (fiberMass π p r)
  · have hm0 : fiberMass π p r = 0 := le_antisymm (not_lt.mp hr) (fiberMass_nonneg π hp r)
    simp only [hm0, zero_mul]
    exact hasDerivAt_const β (0 : ℝ)

private lemma fiberVar_nonneg {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) (r : Fin R) :
    0 ≤ fiberVar π p E β r := by
  by_cases hr : 0 < fiberMass π p r
  · exact Finset.sum_nonneg fun v hv =>
      mul_nonneg (fiberCondProb_pos π hp E β hr hv).le (sq_nonneg _)
  · have hne : fiberSet π r = ∅ := by
      by_contra h
      exact hr ((fiberSet_nonempty_iff_mass_pos π hp r).mp (Finset.nonempty_iff_ne_empty.mpr h))
    simp [fiberVar, hne]

private lemma fiberTotalVar_nonneg {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) :
    0 ≤ fiberTotalVar π p E β :=
  Finset.sum_nonneg fun r _ => mul_nonneg (fiberMass_nonneg π hp r) (fiberVar_nonneg π hp E β r)

private lemma fiberTotalVar_pos_of_distinct {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ)
    (hdiff : ∃ u v : Fin V, π u = π v ∧ E u ≠ E v) :
    0 < fiberTotalVar π p E β := by
  rcases hdiff with ⟨u, v, hπuv, hEuv⟩
  set r := π u
  have hu : u ∈ fiberSet π r := mem_fiberSet_self π u
  have hv : v ∈ fiberSet π r := by simp [fiberSet, r, hπuv]
  have hr : 0 < fiberMass π p r := fiberMass_pos_of_mem π hp u
  have hvar_pos : 0 < fiberVar π p E β r := by
    have hnotboth : E u ≠ fiberMean π p E β r ∨ E v ≠ fiberMean π p E β r := by
      by_contra h
      push Not at h
      exact hEuv (h.1.trans h.2.symm)
    rcases hnotboth with hne | hne
    · have hterm_pos : 0 < fiberCondProb π p E β r u * (E u - fiberMean π p E β r) ^ 2 :=
        mul_pos (fiberCondProb_pos π hp E β hr hu) (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))
      unfold fiberVar
      exact lt_of_lt_of_le hterm_pos
        (Finset.single_le_sum
          (fun w hw => mul_nonneg (fiberCondProb_pos π hp E β hr hw).le (sq_nonneg (E w - fiberMean π p E β r))) hu)
    · have hterm_pos : 0 < fiberCondProb π p E β r v * (E v - fiberMean π p E β r) ^ 2 :=
        mul_pos (fiberCondProb_pos π hp E β hr hv) (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))
      unfold fiberVar
      exact lt_of_lt_of_le hterm_pos
        (Finset.single_le_sum
          (fun w hw => mul_nonneg (fiberCondProb_pos π hp E β hr hw).le (sq_nonneg (E w - fiberMean π p E β r))) hv)
  have hterm_r : 0 < fiberMass π p r * fiberVar π p E β r := mul_pos hr hvar_pos
  exact lt_of_lt_of_le hterm_r
    (Finset.single_le_sum
      (fun r' _ => mul_nonneg (fiberMass_nonneg π hp r') (fiberVar_nonneg π hp E β r'))
      (Finset.mem_univ r))

private lemma fiberGaugeDist_zero {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (v : Fin V) :
    fiberGaugeDist π p E 0 v = p v := by
  have hm : 0 < fiberMass π p (π v) := fiberMass_pos_of_mem π hp v
  have hZ0 : fiberZ π p E 0 (π v) = fiberMass π p (π v) := by
    simp [fiberZ, fiberMass]
  simp only [fiberGaugeDist, fiberCondProb, ↓reduceIte]
  rw [hZ0, zero_mul, Real.exp_zero, mul_one]
  field_simp [hm.ne']

/-! ## Edge 23a: Multi-Fiber Gauge Conservation & Pointwise Frozen-Fiber Identity -/

/-- **Edge 23a — Multi-Fiber Vertical Gauge Conservation, Vertical Gauge-Shift Invariance, Pointwise Constant-Fiber Identity & Monotone Semantic Lift.**
    Generalizes binary function/content conservation to an arbitrary finite `R`-fiber syntactic
    partition `π : Fin V → Fin R` (such as Wave 14A's 128 spectral syntactic role classes `cid128`):
    1. `fiberGaugeDist π p E β` is a strictly positive probability simplex on `Fin V`;
    2. All `R` syntactic fiber marginals `fiberMass π q r = fiberMass π p r` are conserved identically;
    3. Exact vertical gauge-shift invariance: `E ↦ E + c ∘ π` leaves `fiberGaugeDist` unchanged for all `c : Fin R → ℝ`;
    4. Every token in a constant/frozen fiber (`∀ u ∈ π⁻¹(π v), E u = E v`, including `E ≡ 0`)
       preserves its EXACT pointwise probability `q v = p v`;
    5. Within-fiber equal-energy pairs preserve exact pairwise log-odds;
    6. Expected brain alignment has exact derivative `∑_r P_r Var_{q_β|r}(E) ≥ 0`, is globally
       monotone in `β`, and is strictly increasing (`StrictMono`) with strict lift for `β > 0`
       whenever any fiber has distinct energies. -/
theorem multi_fiber_gauge_conservation_and_pointwise_frozen_identity
    {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ} (hp : IsPosSimplex p)
    (E : Fin V → ℝ) (β : ℝ) :
    IsPosSimplex (fiberGaugeDist π p E β) ∧
    (∀ r : Fin R, fiberMass π (fiberGaugeDist π p E β) r = fiberMass π p r) ∧
    (∀ c : Fin R → ℝ, fiberGaugeDist π p (fun v => E v + c (π v)) β = fiberGaugeDist π p E β) ∧
    (∀ v : Fin V, (∀ u ∈ fiberSet π (π v), E u = E v) → fiberGaugeDist π p E β v = p v) ∧
    (∀ u v : Fin V, π u = π v → E u = E v →
      Real.log (fiberGaugeDist π p E β u / fiberGaugeDist π p E β v) = Real.log (p u / p v)) ∧
    HasDerivAt (fiberTotalMean π p E) (fiberTotalVar π p E β) β ∧
    0 ≤ fiberTotalVar π p E β ∧
    Monotone (fiberTotalMean π p E) ∧
    ((∃ u v : Fin V, π u = π v ∧ E u ≠ E v) →
      StrictMono (fiberTotalMean π p E) ∧
      ∀ b : ℝ, 0 < b → ∑ v : Fin V, p v * E v < fiberTotalMean π p E b) := by
  have hsimp : IsPosSimplex (fiberGaugeDist π p E β) :=
    ⟨fiberGaugeDist_pos π hp.1 E β, fiberGaugeDist_sum_one π hp E β⟩
  have hmarg : ∀ r : Fin R, fiberMass π (fiberGaugeDist π p E β) r = fiberMass π p r :=
    fiberGaugeDist_fiberMass π hp.1 E β
  have hshift : ∀ c : Fin R → ℝ,
      fiberGaugeDist π p (fun v => E v + c (π v)) β = fiberGaugeDist π p E β := by
    intro c
    funext v
    set r := π v
    have hm : 0 < fiberMass π p r := fiberMass_pos_of_mem π hp.1 v
    have hZ : 0 < fiberZ π p E β r := fiberZ_pos_of_mass_pos π hp.1 E β hm
    have hexp_c : 0 < Real.exp (β * c r) := Real.exp_pos _
    have hZ_shift : fiberZ π p (fun u => E u + c (π u)) β r =
        Real.exp (β * c r) * fiberZ π p E β r := by
      unfold fiberZ
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun u hu => ?_
      have hπu : π u = r := (Finset.mem_filter.mp hu).2
      dsimp only
      rw [hπu, mul_add, Real.exp_add]
      ring
    simp only [fiberGaugeDist, fiberCondProb, ↓reduceIte]
    change fiberMass π p r * (p v * Real.exp (β * (E v + c r)) /
        fiberZ π p (fun u => E u + c (π u)) β r) =
      fiberMass π p r * (p v * Real.exp (β * E v) / fiberZ π p E β r)
    rw [hZ_shift, mul_add, Real.exp_add]
    field_simp [hexp_c.ne', hZ.ne']
  have hfrozen : ∀ v : Fin V, (∀ u ∈ fiberSet π (π v), E u = E v) → fiberGaugeDist π p E β v = p v := by
    intro v hEconst
    have hm : 0 < fiberMass π p (π v) := fiberMass_pos_of_mem π hp.1 v
    have hexp : 0 < Real.exp (β * E v) := Real.exp_pos _
    have hZ : fiberZ π p E β (π v) = fiberMass π p (π v) * Real.exp (β * E v) := by
      unfold fiberZ fiberMass
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun u hu => ?_
      rw [hEconst u hu]
    simp only [fiberGaugeDist, fiberCondProb, ↓reduceIte]
    rw [hZ]
    field_simp [hm.ne', hexp.ne']
  have hlogodds : ∀ u v : Fin V, π u = π v → E u = E v →
      Real.log (fiberGaugeDist π p E β u / fiberGaugeDist π p E β v) = Real.log (p u / p v) := by
    intro u v hπ hE
    have hm : 0 < fiberMass π p (π v) := fiberMass_pos_of_mem π hp.1 v
    have hZ : 0 < fiberZ π p E β (π v) := fiberZ_pos_of_mass_pos π hp.1 E β hm
    have hexp : 0 < Real.exp (β * E v) := Real.exp_pos _
    have hpv : 0 < p v := hp.1 v
    simp only [fiberGaugeDist, fiberCondProb, ↓reduceIte]
    rw [hπ, hE]
    congr 1
    field_simp [hm.ne', hZ.ne', hexp.ne', hpv.ne']
  have hmono : Monotone (fiberTotalMean π p E) :=
    monotone_of_deriv_nonneg
      (fun b => (fiberTotalMean_hasDerivAt π hp.1 E b).differentiableAt)
      (fun b => by
        rw [(fiberTotalMean_hasDerivAt π hp.1 E b).deriv]
        exact fiberTotalVar_nonneg π hp.1 E b)
  have hstrict : (∃ u v : Fin V, π u = π v ∧ E u ≠ E v) →
      StrictMono (fiberTotalMean π p E) ∧
      ∀ b : ℝ, 0 < b → ∑ v : Fin V, p v * E v < fiberTotalMean π p E b := by
    intro hdiff
    have hsm : StrictMono (fiberTotalMean π p E) :=
      strictMono_of_deriv_pos fun x => by
        rw [(fiberTotalMean_hasDerivAt π hp.1 E x).deriv]
        exact fiberTotalVar_pos_of_distinct π hp.1 E x hdiff
    have h0 : fiberTotalMean π p E 0 = ∑ v : Fin V, p v * E v := by
      unfold fiberTotalMean
      exact Finset.sum_congr rfl fun v _ => by rw [fiberGaugeDist_zero π hp.1 E v]
    refine ⟨hsm, fun b hb => ?_⟩
    rw [← h0]
    exact hsm hb
  exact ⟨hsimp, hmarg, hshift, hfrozen, hlogodds, fiberTotalMean_hasDerivAt π hp.1 E β,
    fiberTotalVar_nonneg π hp.1 E β, hmono, hstrict⟩

/-! ## Edge 23b: Pythagorean Multi-Fiber KL Chain Rule & Zero Skeleton Distortion -/

private lemma fiberKL_chain_rule {V R : ℕ} (π : Fin V → Fin R) {q p : Fin V → ℝ}
    (hq : IsPosSimplex q) (hp : IsPosSimplex p) :
    finiteKL q p = fiberSkeletonKL π q p + withinFiberKL π q p := by
  unfold finiteKL fiberSkeletonKL withinFiberKL
  rw [sum_over_fibers π, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun r _ => ?_
  by_cases hr : 0 < fiberMass π q r
  · have hne : (fiberSet π r).Nonempty := (fiberSet_nonempty_iff_mass_pos π hq.1 r).mpr hr
    have hpr : 0 < fiberMass π p r := (fiberSet_nonempty_iff_mass_pos π hp.1 r).mp hne
    simp only [hr, ↓reduceIte]
    rw [Finset.mul_sum]
    have hsplit :
        ∑ v ∈ fiberSet π r, q v * Real.log (q v / p v) =
          ∑ v ∈ fiberSet π r,
            (q v * Real.log (fiberMass π q r / fiberMass π p r) +
              fiberMass π q r *
                ((q v / fiberMass π q r) *
                  Real.log ((q v / fiberMass π q r) / (p v / fiberMass π p r)))) := by
      refine Finset.sum_congr rfl fun v _ => ?_
      have hqv : 0 < q v := hq.1 v
      have hpv : 0 < p v := hp.1 v
      have hratio : q v / p v =
          (fiberMass π q r / fiberMass π p r) *
            ((q v / fiberMass π q r) / (p v / fiberMass π p r)) := by
        field_simp [hr.ne', hpr.ne', hpv.ne']
      rw [hratio, Real.log_mul (div_pos hr hpr).ne'
          (div_pos (div_pos hqv hr) (div_pos hpv hpr)).ne']
      field_simp [hr.ne']
    rw [hsplit, Finset.sum_add_distrib, ← Finset.sum_mul]
    rfl
  · have hemp : fiberSet π r = ∅ := by
      by_contra h
      exact hr ((fiberSet_nonempty_iff_mass_pos π hq.1 r).mp (Finset.nonempty_iff_ne_empty.mpr h))
    simp [hr, hemp]

/-- **Edge 23b — Exact Pythagorean Multi-Fiber KL Chain Rule, Zero Syntactic-Skeleton Tax & Refinement Dominance.**
    For any partition `π : Fin V → Fin R` and any positive simplices `q, p`:
    1. Exact chain rule `D_KL(q ‖ p) = fiberSkeletonKL π q p + withinFiberKL π q p`;
    2. Both components are non-negative (`0 ≤ fiberSkeletonKL`, `0 ≤ withinFiberKL`), so
       `fiberSkeletonKL π q p ≤ finiteKL q p` and `withinFiberKL π q p ≤ finiteKL q p`;
    3. `fiberSkeletonKL π q p = 0 ↔ ∀ r, fiberMass π q r = fiberMass π p r`;
    4. For `q_β = fiberGaugeDist π p E β`, `fiberSkeletonKL π q_β p = 0` and `D_KL(q_β ‖ p) = withinFiberKL π q_β p`;
    5. Refinement dominance: conserving every fine fiber `π_fine` automatically conserves every
       coarsened partition `π_coarse = f ∘ π_fine` with zero coarse skeleton tax. -/
theorem pythagorean_multi_fiber_kl_chain_rule_and_zero_skeleton_tax
    {V R : ℕ} (π : Fin V → Fin R) {q p : Fin V → ℝ}
    (hq : IsPosSimplex q) (hp : IsPosSimplex p) (E : Fin V → ℝ) (β : ℝ) :
    finiteKL q p = fiberSkeletonKL π q p + withinFiberKL π q p ∧
    0 ≤ fiberSkeletonKL π q p ∧
    0 ≤ withinFiberKL π q p ∧
    fiberSkeletonKL π q p ≤ finiteKL q p ∧
    withinFiberKL π q p ≤ finiteKL q p ∧
    (fiberSkeletonKL π q p = 0 ↔ ∀ r : Fin R, fiberMass π q r = fiberMass π p r) ∧
    fiberSkeletonKL π (fiberGaugeDist π p E β) p = 0 ∧
    finiteKL (fiberGaugeDist π p E β) p = withinFiberKL π (fiberGaugeDist π p E β) p ∧
    (∀ (Rc : ℕ) (f : Fin R → Fin Rc),
      (∀ r : Fin R, fiberMass π q r = fiberMass π p r) →
      (∀ c : Fin Rc, fiberMass (f ∘ π) q c = fiberMass (f ∘ π) p c) ∧
      fiberSkeletonKL (f ∘ π) q p = 0) := by
  have hchain : finiteKL q p = fiberSkeletonKL π q p + withinFiberKL π q p :=
    fiberKL_chain_rule π hq hp
  have hwithin_nonneg : 0 ≤ withinFiberKL π q p := by
    unfold withinFiberKL
    refine Finset.sum_nonneg fun r _ => ?_
    by_cases hr : 0 < fiberMass π q r
    · have hne : (fiberSet π r).Nonempty := (fiberSet_nonempty_iff_mass_pos π hq.1 r).mpr hr
      have hpr : 0 < fiberMass π p r := (fiberSet_nonempty_iff_mass_pos π hp.1 r).mp hne
      simp only [hr, ↓reduceIte]
      refine mul_nonneg hr.le ?_
      have hge : ∑ v ∈ fiberSet π r, (q v / fiberMass π q r - p v / fiberMass π p r) ≤
          ∑ v ∈ fiberSet π r,
            (q v / fiberMass π q r) *
              Real.log ((q v / fiberMass π q r) / (p v / fiberMass π p r)) :=
        Finset.sum_le_sum fun v _ =>
          gibbs_term_ge_sub (div_pos (hq.1 v) hr) (div_pos (hp.1 v) hpr)
      have h0 : ∑ v ∈ fiberSet π r, (q v / fiberMass π q r - p v / fiberMass π p r) = 0 := by
        rw [Finset.sum_sub_distrib, ← Finset.sum_div, ← Finset.sum_div]
        change fiberMass π q r / fiberMass π q r - fiberMass π p r / fiberMass π p r = 0
        rw [div_self hr.ne', div_self hpr.ne', sub_self]
      linarith
    · simp only [hr, ↓reduceIte, le_refl]
  have hskel_term : ∀ r : Fin R,
      fiberMass π q r - fiberMass π p r ≤
        (if 0 < fiberMass π q r then
          fiberMass π q r * Real.log (fiberMass π q r / fiberMass π p r)
        else 0) := by
    intro r
    by_cases hr : 0 < fiberMass π q r
    · have hne : (fiberSet π r).Nonempty := (fiberSet_nonempty_iff_mass_pos π hq.1 r).mpr hr
      have hpr : 0 < fiberMass π p r := (fiberSet_nonempty_iff_mass_pos π hp.1 r).mp hne
      simp only [hr, ↓reduceIte]
      exact gibbs_term_ge_sub hr hpr
    · have hemp : fiberSet π r = ∅ := by
        by_contra h
        exact hr ((fiberSet_nonempty_iff_mass_pos π hq.1 r).mp (Finset.nonempty_iff_ne_empty.mpr h))
      simp [fiberMass, hemp]
  have hsum_mass_q : ∑ r : Fin R, fiberMass π q r = 1 := by
    unfold fiberMass
    rw [← sum_over_fibers π q, hq.2]
  have hsum_mass_p : ∑ r : Fin R, fiberMass π p r = 1 := by
    unfold fiberMass
    rw [← sum_over_fibers π p, hp.2]
  have hskel_nonneg : 0 ≤ fiberSkeletonKL π q p := by
    have hge : ∑ r : Fin R, (fiberMass π q r - fiberMass π p r) ≤ fiberSkeletonKL π q p :=
      Finset.sum_le_sum (fun r _ => hskel_term r)
    have h0 : ∑ r : Fin R, (fiberMass π q r - fiberMass π p r) = 0 := by
      rw [Finset.sum_sub_distrib, hsum_mass_q, hsum_mass_p, sub_self]
    linarith
  have hskel_zero_iff : fiberSkeletonKL π q p = 0 ↔ ∀ r : Fin R, fiberMass π q r = fiberMass π p r := by
    constructor
    · intro h0 r
      have hdiff0 : ∑ r' : Fin R,
          ((if 0 < fiberMass π q r' then
              fiberMass π q r' * Real.log (fiberMass π q r' / fiberMass π p r')
            else 0) - (fiberMass π q r' - fiberMass π p r')) = 0 := by
        rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, hsum_mass_q, hsum_mass_p, sub_self]
        unfold fiberSkeletonKL at h0
        linarith
      have hnn : ∀ r' ∈ (Finset.univ : Finset (Fin R)),
          0 ≤ (if 0 < fiberMass π q r' then
                fiberMass π q r' * Real.log (fiberMass π q r' / fiberMass π p r')
              else 0) - (fiberMass π q r' - fiberMass π p r') :=
        fun r' _ => sub_nonneg.mpr (hskel_term r')
      have hr0 := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp hdiff0 r (Finset.mem_univ r)
      by_cases hqr : 0 < fiberMass π q r
      · have hne : (fiberSet π r).Nonempty := (fiberSet_nonempty_iff_mass_pos π hq.1 r).mpr hqr
        have hpr : 0 < fiberMass π p r := (fiberSet_nonempty_iff_mass_pos π hp.1 r).mp hne
        simp only [hqr, ↓reduceIte] at hr0
        exact (gibbs_term_eq_sub_iff hqr hpr).mp (by linarith)
      · have hemp : fiberSet π r = ∅ := by
          by_contra h
          exact hqr ((fiberSet_nonempty_iff_mass_pos π hq.1 r).mp (Finset.nonempty_iff_ne_empty.mpr h))
        simp [fiberMass, hemp]
    · intro heq
      unfold fiberSkeletonKL
      refine Finset.sum_eq_zero fun r _ => ?_
      by_cases hqr : 0 < fiberMass π q r
      · rw [if_pos hqr, heq r, div_self (by rwa [← heq r] : 0 < fiberMass π p r).ne',
            Real.log_one, mul_zero]
      · rw [if_neg hqr]
  have hgauge_marg : ∀ r : Fin R, fiberMass π (fiberGaugeDist π p E β) r = fiberMass π p r :=
    fiberGaugeDist_fiberMass π hp.1 E β
  have hgauge_skel0 : fiberSkeletonKL π (fiberGaugeDist π p E β) p = 0 := by
    unfold fiberSkeletonKL
    refine Finset.sum_eq_zero fun r _ => ?_
    by_cases hqr : 0 < fiberMass π (fiberGaugeDist π p E β) r
    · rw [if_pos hqr, hgauge_marg r, div_self (by rwa [← hgauge_marg r] : 0 < fiberMass π p r).ne',
          Real.log_one, mul_zero]
    · rw [if_neg hqr]
  have hgauge_kl : finiteKL (fiberGaugeDist π p E β) p = withinFiberKL π (fiberGaugeDist π p E β) p := by
    have hq_g : IsPosSimplex (fiberGaugeDist π p E β) :=
      ⟨fiberGaugeDist_pos π hp.1 E β, fiberGaugeDist_sum_one π hp E β⟩
    rw [fiberKL_chain_rule π hq_g hp, hgauge_skel0, zero_add]
  have hrefine : ∀ (Rc : ℕ) (f : Fin R → Fin Rc),
      (∀ r : Fin R, fiberMass π q r = fiberMass π p r) →
      (∀ c : Fin Rc, fiberMass (f ∘ π) q c = fiberMass (f ∘ π) p c) ∧
      fiberSkeletonKL (f ∘ π) q p = 0 := by
    intro Rc f hfine
    have hcoarse : ∀ c : Fin Rc, fiberMass (f ∘ π) q c = fiberMass (f ∘ π) p c := by
      intro c
      have hpart : ∀ g : Fin V → ℝ,
          fiberMass (f ∘ π) g c =
            ∑ r ∈ Finset.univ.filter (fun r => f r = c), fiberMass π g r := by
        intro g
        unfold fiberMass fiberSet
        have hb : (Finset.univ.filter (fun r : Fin R => f r = c)).biUnion
            (fun r => Finset.univ.filter (fun v : Fin V => π v = r)) =
            Finset.univ.filter (fun v : Fin V => (f ∘ π) v = c) := by
          ext v
          simp only [Finset.mem_biUnion, Finset.mem_filter, Finset.mem_univ, true_and,
            Function.comp_apply]
          exact ⟨fun ⟨r, hfr, hπv⟩ => by rw [hπv, hfr], fun h => ⟨π v, h, rfl⟩⟩
        rw [← hb, Finset.sum_biUnion]
        intro r₁ _ r₂ _ hne
        simp only [Function.onFun]
        rw [Finset.disjoint_left]
        intro v hv₁ hv₂
        exact hne ((Finset.mem_filter.mp hv₁).2.symm.trans (Finset.mem_filter.mp hv₂).2)
      rw [hpart q, hpart p]
      exact Finset.sum_congr rfl fun r _ => hfine r
    refine ⟨hcoarse, ?_⟩
    unfold fiberSkeletonKL
    refine Finset.sum_eq_zero fun c _ => ?_
    by_cases hqc : 0 < fiberMass (f ∘ π) q c
    · rw [if_pos hqc, hcoarse c, div_self (by rwa [← hcoarse c] : 0 < fiberMass (f ∘ π) p c).ne',
          Real.log_one, mul_zero]
    · rw [if_neg hqc]
  exact ⟨hchain, hskel_nonneg, hwithin_nonneg, by linarith, by linarith,
    hskel_zero_iff, hgauge_skel0, hgauge_kl, hrefine⟩

/-! ## Edge 23c: Legendre KL-Budgeted Coupling `β*(κ)`, Global Variational Optimality & Perplexity Ceiling -/

private lemma fiberKL_freeEnergy_identity {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) :
    finiteKL (fiberGaugeDist π p E β) p =
      β * fiberTotalMean π p E β -
        ∑ r : Fin R,
          if 0 < fiberMass π p r then
            fiberMass π p r * Real.log (fiberZ π p E β r / fiberMass π p r)
          else 0 := by
  unfold finiteKL
  rw [sum_over_fibers π, fiberTotalMean_eq_sum_fiberMean, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun r _ => ?_
  by_cases hr : 0 < fiberMass π p r
  · have hZ : 0 < fiberZ π p E β r := fiberZ_pos_of_mass_pos π hp E β hr
    simp only [hr, ↓reduceIte]
    have hlog : ∀ v ∈ fiberSet π r,
        fiberGaugeDist π p E β v * Real.log (fiberGaugeDist π p E β v / p v) =
          β * (fiberMass π p r * (fiberCondProb π p E β r v * E v)) -
            fiberMass π p r * fiberCondProb π p E β r v *
              Real.log (fiberZ π p E β r / fiberMass π p r) := by
      intro v hv
      have hπ : π v = r := (Finset.mem_filter.mp hv).2
      have hpv : 0 < p v := hp v
      have hexp : 0 < Real.exp (β * E v) := Real.exp_pos _
      simp only [fiberGaugeDist, fiberCondProb, hπ, ↓reduceIte]
      have hratio : fiberMass π p r * (p v * Real.exp (β * E v) / fiberZ π p E β r) / p v =
          Real.exp (β * E v) / (fiberZ π p E β r / fiberMass π p r) := by
        field_simp [hpv.ne', hr.ne', hZ.ne']
      rw [hratio, Real.log_div hexp.ne' (div_pos hZ hr).ne', Real.log_exp]
      ring
    rw [Finset.sum_congr rfl hlog, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
        ← Finset.sum_mul, ← Finset.mul_sum, fiberCondProb_sum_one π hp E β hr, mul_one]
    unfold fiberMean
    ring
  · have hemp : fiberSet π r = ∅ := by
      by_contra h
      exact hr ((fiberSet_nonempty_iff_mass_pos π hp r).mp (Finset.nonempty_iff_ne_empty.mpr h))
    simp [fiberMass, hemp]

private lemma fiberKL_hasDerivAt {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) :
    HasDerivAt (fun b => finiteKL (fiberGaugeDist π p E b) p)
      (β * fiberTotalVar π p E β) β := by
  have hfun : (fun b => finiteKL (fiberGaugeDist π p E b) p) =
      fun b => b * fiberTotalMean π p E b -
        ∑ r : Fin R,
          if 0 < fiberMass π p r then
            fiberMass π p r * Real.log (fiberZ π p E b r / fiberMass π p r)
          else 0 :=
    funext (fiberKL_freeEnergy_identity π hp E)
  rw [hfun]
  have hd1 : HasDerivAt (fun b => b * fiberTotalMean π p E b)
      (1 * fiberTotalMean π p E β + β * fiberTotalVar π p E β) β :=
    (hasDerivAt_id β).mul (fiberTotalMean_hasDerivAt π hp E β)
  have hd2 : HasDerivAt
      (fun b => ∑ r : Fin R,
        if 0 < fiberMass π p r then
          fiberMass π p r * Real.log (fiberZ π p E b r / fiberMass π p r)
        else 0)
      (fiberTotalMean π p E β) β := by
    rw [fiberTotalMean_eq_sum_fiberMean]
    refine HasDerivAt.fun_sum fun r _ => ?_
    by_cases hr : 0 < fiberMass π p r
    · simp only [hr, ↓reduceIte]
      have hZ : 0 < fiberZ π p E β r := fiberZ_pos_of_mass_pos π hp E β hr
      have hdiv : HasDerivAt (fun b => fiberZ π p E b r / fiberMass π p r)
          ((∑ v ∈ fiberSet π r, p v * Real.exp (β * E v) * E v) / fiberMass π p r) β :=
        (fiberZ_hasDerivAt π p E r β).div_const (fiberMass π p r)
      have hlog := hdiv.log (div_pos hZ hr).ne'
      have hcm := hlog.const_mul (fiberMass π p r)
      convert hcm using 1
      unfold fiberMean
      have hfinal : fiberMass π p r *
          ((∑ v ∈ fiberSet π r, p v * Real.exp (β * E v) * E v) / fiberMass π p r /
            (fiberZ π p E β r / fiberMass π p r)) =
          fiberMass π p r *
            ((∑ v ∈ fiberSet π r, p v * Real.exp (β * E v) * E v) / fiberZ π p E β r) := by
        field_simp [hr.ne', hZ.ne']
      rw [hfinal, Finset.sum_div, Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun v hv => ?_
      simp only [fiberCondProb, (Finset.mem_filter.mp hv).2, ↓reduceIte]
      ring
    · have hm0 : fiberMass π p r = 0 := le_antisymm (not_lt.mp hr) (fiberMass_nonneg π hp r)
      have hconst : (fun b : ℝ =>
          if 0 < fiberMass π p r then
            fiberMass π p r * Real.log (fiberZ π p E b r / fiberMass π p r)
          else 0) = fun _ => (0 : ℝ) := by
        funext b
        exact if_neg hr
      rw [hconst, hm0, zero_mul]
      exact hasDerivAt_const β (0 : ℝ)
  convert hd1.sub hd2 using 1
  ring

private lemma fiberArgmaxSet_nonempty {V R : ℕ} (π : Fin V → Fin R)
    (E : Fin V → ℝ) {r : Fin R} (hne : (fiberSet π r).Nonempty) :
    (fiberArgmaxSet π E r).Nonempty := by
  obtain ⟨v, hv, hmax⟩ := Finset.exists_mem_eq_sup' hne E
  refine ⟨v, Finset.mem_filter.mpr ⟨hv, ?_⟩⟩
  simp [fiberMaxE, hne, hmax]

private lemma fiberArgmaxSet_mass_pos {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) {r : Fin R}
    (hr : 0 < fiberMass π p r) :
    0 < ∑ v ∈ fiberArgmaxSet π E r, p v :=
  Finset.sum_pos (fun v _ => hp v)
    (fiberArgmaxSet_nonempty π E ((fiberSet_nonempty_iff_mass_pos π hp r).mpr hr))

private lemma fiberCondProb_tendsto_argmax {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) {r : Fin R}
    (hr : 0 < fiberMass π p r) (v : Fin V) (hv : v ∈ fiberSet π r) :
    Tendsto (fun b => fiberCondProb π p E b r v) atTop
      (nhds (if v ∈ fiberArgmaxSet π E r then p v / (∑ u ∈ fiberArgmaxSet π E r, p u) else 0)) := by
  have hne : (fiberSet π r).Nonempty := (fiberSet_nonempty_iff_mass_pos π hp r).mpr hr
  set M := fiberMaxE π E r
  set A := fiberArgmaxSet π E r
  have hA_pos : 0 < ∑ u ∈ A, p u := fiberArgmaxSet_mass_pos π hp E hr
  have hEv_le : ∀ u ∈ fiberSet π r, E u ≤ M := by
    intro u hu
    simp only [M, fiberMaxE, hne, ↓reduceDIte]
    exact Finset.le_sup' E hu
  have hterm_lim : ∀ u ∈ fiberSet π r,
      Tendsto (fun b => p u * Real.exp (b * (E u - M))) atTop
        (nhds (if u ∈ A then p u else 0)) := by
    intro u hu
    by_cases huA : u ∈ A
    · have hEu : E u = M := (Finset.mem_filter.mp huA).2
      simp only [huA, ↓reduceIte, hEu, sub_self, mul_zero, Real.exp_zero, mul_one]
      exact tendsto_const_nhds
    · have hEu_ne : E u ≠ M := fun heq => huA (Finset.mem_filter.mpr ⟨hu, heq⟩)
      have hlt : E u - M < 0 := sub_neg.mpr (lt_of_le_of_ne (hEv_le u hu) hEu_ne)
      simp only [huA, ↓reduceIte]
      have hlin : Tendsto (fun b : ℝ => b * (E u - M)) atTop atBot :=
        Tendsto.atTop_mul_const_of_neg hlt tendsto_id
      simpa using (Real.tendsto_exp_atBot.comp hlin).const_mul (p u)
  have hden_lim : Tendsto (fun b => ∑ u ∈ fiberSet π r, p u * Real.exp (b * (E u - M)))
      atTop (nhds (∑ u ∈ A, p u)) := by
    have hsum := tendsto_finsetSum (fiberSet π r) (fun u hu => hterm_lim u hu)
    have hval : ∑ u ∈ fiberSet π r, (if u ∈ A then p u else 0) = ∑ u ∈ A, p u := by
      rw [← Finset.sum_filter]
      congr 1
      ext u
      simp [A, fiberArgmaxSet]
    rwa [hval] at hsum
  have hrew : ∀ b : ℝ, fiberCondProb π p E b r v =
      (p v * Real.exp (b * (E v - M))) /
        (∑ u ∈ fiberSet π r, p u * Real.exp (b * (E u - M))) := by
    intro b
    have hπv : π v = r := (Finset.mem_filter.mp hv).2
    simp only [fiberCondProb, hπv, ↓reduceIte]
    unfold fiberZ
    have hexp_pos : 0 < Real.exp (b * M) := Real.exp_pos _
    have hnum : p v * Real.exp (b * E v) = p v * Real.exp (b * (E v - M)) * Real.exp (b * M) := by
      rw [mul_assoc, ← Real.exp_add]
      congr 2; ring
    have hden : ∑ u ∈ fiberSet π r, p u * Real.exp (b * E u) =
        (∑ u ∈ fiberSet π r, p u * Real.exp (b * (E u - M))) * Real.exp (b * M) := by
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun u _ => ?_
      rw [mul_assoc, ← Real.exp_add]
      congr 2; ring
    rw [hnum, hden, mul_div_mul_right _ _ hexp_pos.ne']
  simp_rw [hrew]
  have hdiv : Tendsto (fun b => (p v * Real.exp (b * (E v - M))) /
      (∑ u ∈ fiberSet π r, p u * Real.exp (b * (E u - M))))
      atTop (nhds ((if v ∈ A then p v else 0) / (∑ u ∈ A, p u))) :=
    (hterm_lim v hv).div hden_lim hA_pos.ne'
  by_cases hvA : v ∈ A
  · simpa [hvA] using hdiv
  · simpa [hvA] using hdiv

private lemma fiberKL_tendsto_max {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : IsPosSimplex p) (E : Fin V → ℝ) :
    Tendsto (fun b => finiteKL (fiberGaugeDist π p E b) p) atTop (nhds (fiberKLMax π p E)) := by
  have hrew : ∀ b : ℝ, finiteKL (fiberGaugeDist π p E b) p =
      ∑ r : Fin R,
        if 0 < fiberMass π p r then
          fiberMass π p r *
            (∑ v ∈ fiberSet π r,
              fiberCondProb π p E b r v *
                Real.log (fiberCondProb π p E b r v / (p v / fiberMass π p r)))
        else 0 := by
    intro b
    unfold finiteKL
    rw [sum_over_fibers π]
    refine Finset.sum_congr rfl fun r _ => ?_
    by_cases hr : 0 < fiberMass π p r
    · simp only [hr, ↓reduceIte]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun v hv => ?_
      have hπ : π v = r := (Finset.mem_filter.mp hv).2
      have hpv : 0 < p v := hp.1 v
      unfold fiberGaugeDist
      rw [hπ, mul_assoc]
      congr 2
      field_simp [hr.ne', hpv.ne']
    · have hemp : fiberSet π r = ∅ := by
        by_contra h
        exact hr ((fiberSet_nonempty_iff_mass_pos π hp.1 r).mp (Finset.nonempty_iff_ne_empty.mpr h))
      simp [hr, hemp]
  simp_rw [hrew]
  unfold fiberKLMax
  refine tendsto_finsetSum Finset.univ fun r _ => ?_
  by_cases hr : 0 < fiberMass π p r
  · simp only [hr, ↓reduceIte]
    set A := fiberArgmaxSet π E r
    have hA_pos : 0 < ∑ u ∈ A, p u := fiberArgmaxSet_mass_pos π hp.1 E hr
    have hterm : ∀ v ∈ fiberSet π r,
        Tendsto (fun b => fiberCondProb π p E b r v *
            Real.log (fiberCondProb π p E b r v / (p v / fiberMass π p r)))
          atTop
          (nhds (if v ∈ A then
            (p v / (∑ u ∈ A, p u)) * Real.log (fiberMass π p r / (∑ u ∈ A, p u))
          else 0)) := by
      intro v hv
      have hq : Tendsto (fun b => fiberCondProb π p E b r v) atTop
          (nhds (if v ∈ A then p v / (∑ u ∈ A, p u) else 0)) :=
        fiberCondProb_tendsto_argmax π hp.1 E hr v hv
      have hpr_v : 0 < p v / fiberMass π p r := div_pos (hp.1 v) hr
      by_cases hvA : v ∈ A
      · simp only [hvA, ↓reduceIte] at hq ⊢
        have hlim_pos : 0 < p v / (∑ u ∈ A, p u) := div_pos (hp.1 v) hA_pos
        have hdiv := hq.div_const (p v / fiberMass π p r)
        have hlog := (Real.continuousAt_log (div_pos hlim_pos hpr_v).ne').tendsto.comp hdiv
        have hprod := hq.mul hlog
        have hsimp : (p v / (∑ u ∈ A, p u)) / (p v / fiberMass π p r) =
            fiberMass π p r / (∑ u ∈ A, p u) := by
          field_simp [(hp.1 v).ne', hr.ne', hA_pos.ne']
        simpa [hsimp] using hprod
      · simp only [hvA, ↓reduceIte] at hq ⊢
        have h1 : Tendsto (fun b => fiberCondProb π p E b r v *
            Real.log (fiberCondProb π p E b r v)) atTop (nhds 0) := by
          have hc : Continuous (fun x : ℝ => x * Real.log x) := Real.continuous_mul_log
          have hcomp : Tendsto ((fun x : ℝ => x * Real.log x) ∘
              (fun b => fiberCondProb π p E b r v)) atTop (nhds (0 * Real.log 0)) :=
            hc.continuousAt.tendsto.comp hq
          simpa only [Function.comp_def, zero_mul] using hcomp
        have h2 : Tendsto (fun b => fiberCondProb π p E b r v *
            Real.log (p v / fiberMass π p r)) atTop (nhds 0) := by
          simpa using hq.mul_const (Real.log (p v / fiberMass π p r))
        have hsub : ∀ b : ℝ,
            fiberCondProb π p E b r v *
              Real.log (fiberCondProb π p E b r v / (p v / fiberMass π p r)) =
            fiberCondProb π p E b r v * Real.log (fiberCondProb π p E b r v) -
              fiberCondProb π p E b r v * Real.log (p v / fiberMass π p r) := by
          intro b
          rw [Real.log_div (fiberCondProb_pos π hp.1 E b hr hv).ne' hpr_v.ne']
          ring
        simp_rw [hsub]
        simpa using h1.sub h2
    have hsum := tendsto_finsetSum (fiberSet π r) hterm
    have hsum_val :
        ∑ v ∈ fiberSet π r,
          (if v ∈ A then (p v / (∑ u ∈ A, p u)) * Real.log (fiberMass π p r / (∑ u ∈ A, p u)) else 0) =
        Real.log (fiberMass π p r / (∑ u ∈ A, p u)) := by
      rw [← Finset.sum_filter]
      have hfilt : (fiberSet π r).filter (fun v => v ∈ A) = A := by
        ext v
        simp [A, fiberArgmaxSet]
      rw [hfilt, ← Finset.sum_mul, ← Finset.sum_div, div_self hA_pos.ne', one_mul]
    rw [hsum_val] at hsum
    exact hsum.const_mul (fiberMass π p r)
  · simp only [hr, ↓reduceIte]
    exact tendsto_const_nhds

/-- **Edge 23c — Legendre KL-Budgeted Fiber-Gauge Coupling: Existence, Uniqueness, Global Variational Optimality & Perplexity Ceiling.**
    For any partition `π : Fin V → Fin R`, positive simplex `p`, and brain energy `E`:
    1. Exact KL–free-energy identity, zero-coupling boundary `D_KL(q_0 ‖ p) = 0`, and derivative
       `d/dβ D_KL(q_β ‖ p) = β ∑_r P_r Var_{q_β|r}(E)`;
    2. Whenever `∃ u v, π u = π v ∧ E u ≠ E v`, `β ↦ D_KL(q_β ‖ p)` is strictly increasing on `[0, ∞)`,
       strictly below `fiberKLMax π p E > 0`, and converges (`Tendsto`) to `fiberKLMax π p E` as `β → +∞`;
       for EVERY budget `κ ∈ [0, fiberKLMax π p E)` there exists a **UNIQUE** `β* ≥ 0` achieving
       `D_KL(q_{β*} ‖ p) = κ` (with `0 < κ → 0 < β*`);
    3. **Global Variational Optimality (on the positive simplex):** at ANY `β* ≥ 0` with
       `κ = D_KL(q_{β*} ‖ p)`, every positive simplex `q` conserving all `R` fiber marginals and
       obeying `D_KL(q ‖ p) ≤ κ` satisfies the exact gap identity
       `β*(E_{q_{β*}}[E] - E_q[E]) = D_KL(q ‖ q_{β*}) + (κ - D_KL(q ‖ p)) ≥ 0`, so `q_{β*}`
       uniquely maximizes expected brain energy `E_q[E]`;
    4. **Hard Cross-Entropy & Perplexity Ceiling:** for every positive simplex `q` with `D_KL(q ‖ p) ≤ κ`,
       `CE(q, p) = H(q) + D_KL(q ‖ p) ≤ H(q) + κ` and `exp(CE(q, p)) ≤ exp(H(q)) * exp(κ)`. -/
theorem legendre_kl_budgeted_fiber_gauge_existence_uniqueness_optimality_and_ppl_ceiling
    {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ} (hp : IsPosSimplex p)
    (E : Fin V → ℝ) (β : ℝ) :
    finiteKL (fiberGaugeDist π p E β) p =
      β * fiberTotalMean π p E β -
        ∑ r : Fin R,
          (if 0 < fiberMass π p r then
            fiberMass π p r * Real.log (fiberZ π p E β r / fiberMass π p r)
          else 0) ∧
    finiteKL (fiberGaugeDist π p E 0) p = 0 ∧
    HasDerivAt (fun b => finiteKL (fiberGaugeDist π p E b) p)
      (β * fiberTotalVar π p E β) β ∧
    ((∃ u v : Fin V, π u = π v ∧ E u ≠ E v) →
      StrictMonoOn (fun b => finiteKL (fiberGaugeDist π p E b) p) (Set.Ici 0) ∧
      0 < fiberKLMax π p E ∧
      (∀ b : ℝ, 0 ≤ b → finiteKL (fiberGaugeDist π p E b) p < fiberKLMax π p E) ∧
      Tendsto (fun b => finiteKL (fiberGaugeDist π p E b) p) atTop (nhds (fiberKLMax π p E)) ∧
      ∀ κ : ℝ, 0 ≤ κ → κ < fiberKLMax π p E →
        ∃! βs : ℝ, 0 ≤ βs ∧ finiteKL (fiberGaugeDist π p E βs) p = κ ∧ (0 < κ → 0 < βs)) ∧
    (∀ (βs : ℝ), 0 ≤ βs →
      ∀ (q : Fin V → ℝ), IsPosSimplex q →
        (∀ r : Fin R, fiberMass π q r = fiberMass π p r) →
        finiteKL q p ≤ finiteKL (fiberGaugeDist π p E βs) p →
        βs * (fiberTotalMean π p E βs - ∑ v : Fin V, q v * E v) =
          finiteKL q (fiberGaugeDist π p E βs) +
            (finiteKL (fiberGaugeDist π p E βs) p - finiteKL q p) ∧
        ∑ v : Fin V, q v * E v ≤ fiberTotalMean π p E βs ∧
        (∑ v : Fin V, q v * E v = fiberTotalMean π p E βs ↔
          q = fiberGaugeDist π p E βs)) ∧
    (∀ (q : Fin V → ℝ) (κ : ℝ), IsPosSimplex q → finiteKL q p ≤ κ →
      crossEntropy q p = shannonEntropy q + finiteKL q p ∧
      crossEntropy q p ≤ shannonEntropy q + κ ∧
      Real.exp (crossEntropy q p) ≤ Real.exp (shannonEntropy q) * Real.exp κ) := by
  have hkl0 : finiteKL (fiberGaugeDist π p E 0) p = 0 := by
    unfold finiteKL
    refine Finset.sum_eq_zero fun v _ => ?_
    rw [fiberGaugeDist_zero π hp.1 E v, div_self (hp.1 v).ne', Real.log_one, mul_zero]
  have hpart3 : (∃ u v : Fin V, π u = π v ∧ E u ≠ E v) →
      StrictMonoOn (fun b => finiteKL (fiberGaugeDist π p E b) p) (Set.Ici 0) ∧
      0 < fiberKLMax π p E ∧
      (∀ b : ℝ, 0 ≤ b → finiteKL (fiberGaugeDist π p E b) p < fiberKLMax π p E) ∧
      Tendsto (fun b => finiteKL (fiberGaugeDist π p E b) p) atTop (nhds (fiberKLMax π p E)) ∧
      ∀ κ : ℝ, 0 ≤ κ → κ < fiberKLMax π p E →
        ∃! βs : ℝ, 0 ≤ βs ∧ finiteKL (fiberGaugeDist π p E βs) p = κ ∧ (0 < κ → 0 < βs) := by
    intro hdiff
    set f : ℝ → ℝ := fun b => finiteKL (fiberGaugeDist π p E b) p
    have hcont : Continuous f :=
      continuous_iff_continuousAt.mpr fun x => (fiberKL_hasDerivAt π hp.1 E x).continuousAt
    have hsm : StrictMonoOn f (Set.Ici 0) := by
      refine strictMonoOn_of_deriv_pos (convex_Ici 0) hcont.continuousOn fun x hx => ?_
      have hxpos : 0 < x := by simpa [interior_Ici] using hx
      rw [(fiberKL_hasDerivAt π hp.1 E x).deriv]
      exact mul_pos hxpos (fiberTotalVar_pos_of_distinct π hp.1 E x hdiff)
    have htend : Tendsto f atTop (nhds (fiberKLMax π p E)) :=
      fiberKL_tendsto_max π hp E
    have hf0 : f 0 = 0 := hkl0
    have hlt_max : ∀ b : ℝ, 0 ≤ b → f b < fiberKLMax π p E := by
      intro b hb
      have hb1 : (0 : ℝ) ≤ b + 1 := by linarith
      have h1 : f b < f (b + 1) := hsm hb hb1 (by linarith)
      have hle : f (b + 1) ≤ fiberKLMax π p E := by
        refine ge_of_tendsto htend ?_
        filter_upwards [eventually_ge_atTop (b + 1)] with y hy
        exact hsm.monotoneOn hb1 (show (0 : ℝ) ≤ y by linarith) hy
      linarith
    have hmax_pos : 0 < fiberKLMax π p E := by
      have h := hlt_max 0 le_rfl
      rwa [hf0] at h
    refine ⟨hsm, hmax_pos, hlt_max, htend, ?_⟩
    intro κ hκ0 hκlt
    have hev : ∀ᶠ B in atTop, κ < f B :=
      htend.eventually (lt_mem_nhds hκlt)
    obtain ⟨B, hB0, hκB⟩ := (eventually_ge_atTop (0 : ℝ) |>.and hev).exists
    have hmem : κ ∈ Set.Icc (f 0) (f B) := ⟨by rwa [hf0], hκB.le⟩
    obtain ⟨βs, hβs_mem, hβs_eq⟩ := intermediate_value_Icc hB0 hcont.continuousOn hmem
    have hβs_pos : 0 < κ → 0 < βs := by
      intro hκpos
      rcases eq_or_lt_of_le hβs_mem.1 with h0 | hpos
      · exfalso
        rw [← h0, hf0] at hβs_eq
        linarith
      · exact hpos
    refine ⟨βs, ⟨hβs_mem.1, hβs_eq, hβs_pos⟩, ?_⟩
    intro β' ⟨hβ'0, hβ'eq, _⟩
    exact hsm.injOn hβ'0 hβs_mem.1 (hβ'eq.trans hβs_eq.symm)
  have hpart4 : ∀ (βs : ℝ), 0 ≤ βs →
      ∀ (q : Fin V → ℝ), IsPosSimplex q →
        (∀ r : Fin R, fiberMass π q r = fiberMass π p r) →
        finiteKL q p ≤ finiteKL (fiberGaugeDist π p E βs) p →
        βs * (fiberTotalMean π p E βs - ∑ v : Fin V, q v * E v) =
          finiteKL q (fiberGaugeDist π p E βs) +
            (finiteKL (fiberGaugeDist π p E βs) p - finiteKL q p) ∧
        ∑ v : Fin V, q v * E v ≤ fiberTotalMean π p E βs ∧
        (∑ v : Fin V, q v * E v = fiberTotalMean π p E βs ↔
          q = fiberGaugeDist π p E βs) := by
    intro βs hβs q hq hqmarg hbudget
    have hq_g : IsPosSimplex (fiberGaugeDist π p E βs) :=
      ⟨fiberGaugeDist_pos π hp.1 E βs, fiberGaugeDist_sum_one π hp E βs⟩
    have hkl_split :
        finiteKL q (fiberGaugeDist π p E βs) =
          finiteKL q p - βs * (∑ v : Fin V, q v * E v) +
            ∑ r : Fin R,
              if 0 < fiberMass π p r then
                fiberMass π p r * Real.log (fiberZ π p E βs r / fiberMass π p r)
              else 0 := by
      unfold finiteKL
      rw [sum_over_fibers π (fun v => q v * Real.log (q v / fiberGaugeDist π p E βs v)),
          sum_over_fibers π (fun v => q v * Real.log (q v / p v)),
          sum_over_fibers π (fun v => q v * E v),
          Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun r _ => ?_
      by_cases hr : 0 < fiberMass π p r
      · have hZ : 0 < fiberZ π p E βs r := fiberZ_pos_of_mass_pos π hp.1 E βs hr
        simp only [hr, ↓reduceIte]
        have hterm : ∀ v ∈ fiberSet π r,
            q v * Real.log (q v / fiberGaugeDist π p E βs v) =
              q v * Real.log (q v / p v) - βs * (q v * E v) +
                q v * Real.log (fiberZ π p E βs r / fiberMass π p r) := by
          intro v hv
          have hπ : π v = r := (Finset.mem_filter.mp hv).2
          have hqv : 0 < q v := hq.1 v
          have hpv : 0 < p v := hp.1 v
          have hexp : 0 < Real.exp (βs * E v) := Real.exp_pos _
          simp only [fiberGaugeDist, fiberCondProb, ↓reduceIte]
          rw [hπ]
          have hratio : q v / (fiberMass π p r * (p v * Real.exp (βs * E v) / fiberZ π p E βs r)) =
              (q v / p v) * ((fiberZ π p E βs r / fiberMass π p r) / Real.exp (βs * E v)) := by
            field_simp [hr.ne', hZ.ne', hpv.ne', hexp.ne']
          rw [hratio,
              Real.log_mul (div_pos hqv hpv).ne' (div_pos (div_pos hZ hr) hexp).ne',
              Real.log_div (div_pos hZ hr).ne' hexp.ne', Real.log_exp]
          ring
        rw [Finset.sum_congr rfl hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib,
            ← Finset.mul_sum, ← Finset.sum_mul]
        have hqm : ∑ v ∈ fiberSet π r, q v = fiberMass π p r := hqmarg r
        rw [hqm]
      · have hemp : fiberSet π r = ∅ := by
          by_contra h
          exact hr ((fiberSet_nonempty_iff_mass_pos π hp.1 r).mp (Finset.nonempty_iff_ne_empty.mpr h))
        simp [hr, hemp]
    have hgap :
        βs * (fiberTotalMean π p E βs - ∑ v : Fin V, q v * E v) =
          finiteKL q (fiberGaugeDist π p E βs) +
            (finiteKL (fiberGaugeDist π p E βs) p - finiteKL q p) := by
      have hid := fiberKL_freeEnergy_identity π hp.1 E βs
      linarith
    have ⟨hkl_nn, hkl_eq0⟩ := finiteKL_nonneg_and_eq_zero_iff hq hq_g
    rcases eq_or_lt_of_le hβs with rfl | hβs_pos
    · have ⟨hklp_nn, hklp_eq0⟩ := finiteKL_nonneg_and_eq_zero_iff hq hp
      have hqp : q = p := hklp_eq0.mp (le_antisymm (by linarith [hkl0]) hklp_nn)
      have hqg0 : q = fiberGaugeDist π p E 0 := by
        funext v
        rw [hqp, fiberGaugeDist_zero π hp.1 E v]
      have hmean_eq : ∑ v : Fin V, q v * E v = fiberTotalMean π p E 0 := by
        rw [hqg0]
        rfl
      exact ⟨hgap, hmean_eq.le, ⟨fun _ => hqg0, fun _ => hmean_eq⟩⟩
    · have hle : ∑ v : Fin V, q v * E v ≤ fiberTotalMean π p E βs := by
        have hprod : 0 ≤ βs * (fiberTotalMean π p E βs - ∑ v : Fin V, q v * E v) := by linarith
        have hsub : 0 ≤ fiberTotalMean π p E βs - ∑ v : Fin V, q v * E v :=
          nonneg_of_mul_nonneg_right hprod hβs_pos
        linarith
      have heq_iff : ∑ v : Fin V, q v * E v = fiberTotalMean π p E βs ↔
          q = fiberGaugeDist π p E βs := by
        constructor
        · intro heq
          have h0 : finiteKL q (fiberGaugeDist π p E βs) +
              (finiteKL (fiberGaugeDist π p E βs) p - finiteKL q p) = 0 := by
            rw [← hgap, heq, sub_self, mul_zero]
          have hklq0 : finiteKL q (fiberGaugeDist π p E βs) = 0 := by linarith
          exact hkl_eq0.mp hklq0
        · intro hqg
          subst hqg
          rfl
      exact ⟨hgap, hle, heq_iff⟩
  have hpart5 : ∀ (q : Fin V → ℝ) (κ : ℝ), IsPosSimplex q → finiteKL q p ≤ κ →
      crossEntropy q p = shannonEntropy q + finiteKL q p ∧
      crossEntropy q p ≤ shannonEntropy q + κ ∧
      Real.exp (crossEntropy q p) ≤ Real.exp (shannonEntropy q) * Real.exp κ := by
    intro q κ hq hbud
    have hce : crossEntropy q p = shannonEntropy q + finiteKL q p := by
      unfold crossEntropy shannonEntropy finiteKL
      have hterm : ∀ v : Fin V, q v * Real.log (q v / p v) =
          q v * Real.log (q v) - q v * Real.log (p v) := fun v => by
        rw [Real.log_div (hq.1 v).ne' (hp.1 v).ne']
        ring
      rw [Finset.sum_congr rfl (fun v _ => hterm v), Finset.sum_sub_distrib]
      ring
    have hle : crossEntropy q p ≤ shannonEntropy q + κ := by linarith
    have hppl : Real.exp (crossEntropy q p) ≤ Real.exp (shannonEntropy q) * Real.exp κ := by
      rw [← Real.exp_add]
      exact Real.exp_le_exp.mpr hle
    exact ⟨hce, hle, hppl⟩
  exact ⟨fiberKL_freeEnergy_identity π hp.1 E β, hkl0, fiberKL_hasDerivAt π hp.1 E β,
    hpart3, hpart4, hpart5⟩

/-! ## Edge 23d: Step-Indexed Trajectory KL-Budget Additivity & Expected Perplexity Ceiling -/

/-- **Edge 23d — Step-Indexed Sequence KL-Budget Additivity & Expected Per-Step Perplexity Ceiling.**
    Across any `T ≥ 1` step-indexed positive simplex token distributions `q_t, p_t` obeying
    per-step KL budgets `D_KL(q_t ‖ p_t) ≤ κ_t`:
    1. Exact additive trajectory expected cross-entropy decomposition
       `∑_t CE(q_t, p_t) = ∑_t H(q_t) + ∑_t D_KL(q_t ‖ p_t)`;
    2. Mean expected per-step cross-entropy and geometric-mean expected perplexity ceiling
       `exp((1/T) ∑_t CE(q_t, p_t)) ≤ exp((1/T) ∑_t H(q_t)) * exp((1/T) ∑_t κ_t)`;
    3. Under a uniform per-step KL budget `∀ t, κ_t ≤ κ`, the multiplicative overhead factor `exp(κ)`
       over `exp((1/T) ∑_t H(q_t))` is independent of trajectory length `T`;
    4. Direct fiber-gauge specialization: for any partition `π : Fin V → Fin R`, brain energy
       schedule `E_t`, and per-step couplings `β_t` satisfying `D_KL(fiberGaugeDist π (p_t) (E_t) (β_t) ‖ p_t) ≤ κ`,
       every step conserves all `R` syntactic fiber marginals and satisfies the same sequence expected-CE ceiling.

    *Scope note:* Bounds the exponential of the average *expected* per-step cross-entropy for fixed
    conditional distributions `(q_t, p_t)`, NOT realized sampled-trajectory NLL or `E[exp(NLL)]`,
    and does not preclude autoregressive prefix drift changing `H(q_t)`. -/
theorem autoregressive_sequence_kl_budget_perplexity_ceiling
    {T V : ℕ} (hT : 0 < T) (q p : Fin T → Fin V → ℝ) (κs : Fin T → ℝ)
    (hq : ∀ t : Fin T, IsPosSimplex (q t)) (hp : ∀ t : Fin T, IsPosSimplex (p t))
    (hbud : ∀ t : Fin T, finiteKL (q t) (p t) ≤ κs t) :
    (∑ t : Fin T, crossEntropy (q t) (p t)) =
      (∑ t : Fin T, shannonEntropy (q t)) + (∑ t : Fin T, finiteKL (q t) (p t)) ∧
    ((1 / (T : ℝ)) * ∑ t : Fin T, crossEntropy (q t) (p t)) ≤
      ((1 / (T : ℝ)) * ∑ t : Fin T, shannonEntropy (q t)) +
        ((1 / (T : ℝ)) * ∑ t : Fin T, κs t) ∧
    Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, crossEntropy (q t) (p t)) ≤
      Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, shannonEntropy (q t)) *
        Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, κs t) ∧
    (∀ κ : ℝ, (∀ t : Fin T, κs t ≤ κ) →
      Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, crossEntropy (q t) (p t)) ≤
        Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, shannonEntropy (q t)) * Real.exp κ) ∧
    (∀ {R : ℕ} (π : Fin V → Fin R) (Es : Fin T → Fin V → ℝ) (βs : Fin T → ℝ) (κ : ℝ),
      (∀ t : Fin T, finiteKL (fiberGaugeDist π (p t) (Es t) (βs t)) (p t) ≤ κ) →
      (∀ (t : Fin T) (r : Fin R),
        fiberMass π (fiberGaugeDist π (p t) (Es t) (βs t)) r = fiberMass π (p t) r) ∧
      Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T,
          crossEntropy (fiberGaugeDist π (p t) (Es t) (βs t)) (p t)) ≤
        Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T,
          shannonEntropy (fiberGaugeDist π (p t) (Es t) (βs t))) * Real.exp κ) := by
  have hTpos : (0 : ℝ) < (T : ℝ) := Nat.cast_pos.mpr hT
  have hstep : ∀ (a b : Fin V → ℝ), IsPosSimplex a → IsPosSimplex b →
      crossEntropy a b = shannonEntropy a + finiteKL a b := by
    intro a b ha hb
    unfold crossEntropy shannonEntropy finiteKL
    have hterm : ∀ v : Fin V, a v * Real.log (a v / b v) =
        a v * Real.log (a v) - a v * Real.log (b v) := fun v => by
      rw [Real.log_div (ha.1 v).ne' (hb.1 v).ne']
      ring
    rw [Finset.sum_congr rfl (fun v _ => hterm v), Finset.sum_sub_distrib]
    ring
  have hsum_eq : (∑ t : Fin T, crossEntropy (q t) (p t)) =
      (∑ t : Fin T, shannonEntropy (q t)) + (∑ t : Fin T, finiteKL (q t) (p t)) := by
    rw [Finset.sum_congr rfl (fun t _ => hstep (q t) (p t) (hq t) (hp t)), Finset.sum_add_distrib]
  have hsum_le : ∑ t : Fin T, finiteKL (q t) (p t) ≤ ∑ t : Fin T, κs t :=
    Finset.sum_le_sum (fun t _ => hbud t)
  have hmean_le : ((1 / (T : ℝ)) * ∑ t : Fin T, crossEntropy (q t) (p t)) ≤
      ((1 / (T : ℝ)) * ∑ t : Fin T, shannonEntropy (q t)) +
        ((1 / (T : ℝ)) * ∑ t : Fin T, κs t) := by
    rw [hsum_eq, mul_add]
    have hinv : 0 ≤ (1 : ℝ) / (T : ℝ) := by positivity
    linarith [mul_le_mul_of_nonneg_left hsum_le hinv]
  have hppl_le : Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, crossEntropy (q t) (p t)) ≤
      Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, shannonEntropy (q t)) *
        Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, κs t) := by
    rw [← Real.exp_add]
    exact Real.exp_le_exp.mpr hmean_le
  have hunif : ∀ κ : ℝ, (∀ t : Fin T, κs t ≤ κ) →
      Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, crossEntropy (q t) (p t)) ≤
        Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T, shannonEntropy (q t)) * Real.exp κ := by
    intro κ hκ
    have hsumκ : ∑ t : Fin T, κs t ≤ (T : ℝ) * κ := by
      calc ∑ t : Fin T, κs t
          ≤ ∑ _t : Fin T, κ := Finset.sum_le_sum (fun t _ => hκ t)
        _ = (T : ℝ) * κ := by simp
    have hmeanκ : (1 / (T : ℝ)) * ∑ t : Fin T, κs t ≤ κ := by
      have hinv : 0 < (1 : ℝ) / (T : ℝ) := by positivity
      calc (1 / (T : ℝ)) * ∑ t : Fin T, κs t
          ≤ (1 / (T : ℝ)) * ((T : ℝ) * κ) := mul_le_mul_of_nonneg_left hsumκ hinv.le
        _ = κ := by field_simp [hTpos.ne']
    exact le_trans hppl_le
      (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr hmeanκ) (Real.exp_pos _).le)
  have hfib_spec : ∀ {R : ℕ} (π : Fin V → Fin R) (Es : Fin T → Fin V → ℝ) (βs : Fin T → ℝ) (κ : ℝ),
      (∀ t : Fin T, finiteKL (fiberGaugeDist π (p t) (Es t) (βs t)) (p t) ≤ κ) →
      (∀ (t : Fin T) (r : Fin R),
        fiberMass π (fiberGaugeDist π (p t) (Es t) (βs t)) r = fiberMass π (p t) r) ∧
      Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T,
          crossEntropy (fiberGaugeDist π (p t) (Es t) (βs t)) (p t)) ≤
        Real.exp ((1 / (T : ℝ)) * ∑ t : Fin T,
          shannonEntropy (fiberGaugeDist π (p t) (Es t) (βs t))) * Real.exp κ := by
    intro R π Es βs κ hfbud
    refine ⟨fun t r => fiberGaugeDist_fiberMass π (hp t).1 (Es t) (βs t) r, ?_⟩
    have hqg : ∀ t : Fin T, IsPosSimplex (fiberGaugeDist π (p t) (Es t) (βs t)) := fun t =>
      ⟨fiberGaugeDist_pos π (hp t).1 (Es t) (βs t),
       fiberGaugeDist_sum_one π (hp t) (Es t) (βs t)⟩
    have hsum_ce : (∑ t : Fin T, crossEntropy (fiberGaugeDist π (p t) (Es t) (βs t)) (p t)) =
        (∑ t : Fin T, shannonEntropy (fiberGaugeDist π (p t) (Es t) (βs t))) +
          (∑ t : Fin T, finiteKL (fiberGaugeDist π (p t) (Es t) (βs t)) (p t)) := by
      rw [Finset.sum_congr rfl (fun t _ => hstep _ _ (hqg t) (hp t)), Finset.sum_add_distrib]
    have hsum_kl : ∑ t : Fin T, finiteKL (fiberGaugeDist π (p t) (Es t) (βs t)) (p t) ≤
        (T : ℝ) * κ := by
      calc ∑ t : Fin T, finiteKL (fiberGaugeDist π (p t) (Es t) (βs t)) (p t)
          ≤ ∑ _t : Fin T, κ := Finset.sum_le_sum (fun t _ => hfbud t)
        _ = (T : ℝ) * κ := by simp
    have hmean_ce : (1 / (T : ℝ)) * ∑ t : Fin T,
          crossEntropy (fiberGaugeDist π (p t) (Es t) (βs t)) (p t) ≤
        (1 / (T : ℝ)) * ∑ t : Fin T,
          shannonEntropy (fiberGaugeDist π (p t) (Es t) (βs t)) + κ := by
      rw [hsum_ce, mul_add]
      have hinv : 0 < (1 : ℝ) / (T : ℝ) := by positivity
      have hmul : (1 / (T : ℝ)) * ∑ t : Fin T,
            finiteKL (fiberGaugeDist π (p t) (Es t) (βs t)) (p t) ≤ κ := by
        calc (1 / (T : ℝ)) * ∑ t : Fin T,
              finiteKL (fiberGaugeDist π (p t) (Es t) (βs t)) (p t)
            ≤ (1 / (T : ℝ)) * ((T : ℝ) * κ) := mul_le_mul_of_nonneg_left hsum_kl hinv.le
          _ = κ := by field_simp [hTpos.ne']
      linarith
    rw [← Real.exp_add]
    exact Real.exp_le_exp.mpr hmean_ce
  exact ⟨hsum_eq, hmean_le, hppl_le, hunif, hfib_spec⟩

end

/-! ## Registered `Foundation.Meta` Nodes (`root := .mathematics`, `rung := 0`, computable) -/

section RegisteredNodes

def node_multi_fiber_gauge_conservation_and_pointwise_frozen_identity : NodeMeta :=
  { decl := ``multi_fiber_gauge_conservation_and_pointwise_frozen_identity,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 23A (MULTI-FIBER VERTICAL GAUGE CONSERVATION & SHIFT INVARIANCE): fiberGaugeDist conserves all R syntactic fiber marginals, is invariant under E + c ∘ π, fixes constant/frozen fibers pointwise, and strictly lifts brain energy",
    paper := "Zero-NN Multi-Fiber Vertical Brain Gauge & KL-Budgeted Fluency Laws (Edge 23)" }

def node_pythagorean_multi_fiber_kl_chain_rule_and_zero_skeleton_tax : NodeMeta :=
  { decl := ``pythagorean_multi_fiber_kl_chain_rule_and_zero_skeleton_tax,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 23B (PYTHAGOREAN MULTI-FIBER KL CHAIN RULE & ZERO SKELETON TAX): D_KL(q‖p) = D_KL(Q_π‖P_π) + withinFiberKL with both terms ≥ 0, zero skeleton tax iff all R marginals match, and refinement dominance",
    paper := "Zero-NN Multi-Fiber Vertical Brain Gauge & KL-Budgeted Fluency Laws (Edge 23)" }

def node_legendre_kl_budgeted_fiber_gauge_existence_uniqueness_optimality_and_ppl_ceiling : NodeMeta :=
  { decl := ``legendre_kl_budgeted_fiber_gauge_existence_uniqueness_optimality_and_ppl_ceiling,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 23C (LEGENDRE KL-BUDGETED FIBER GAUGE OPTIMALITY & PERPLEXITY CEILING): unique slot-adaptive β*(κ) on [0, κ_max) with sharp limit κ_max, global fiber-marginal & KL-constrained brain-energy optimality on the positive simplex, and exp(CE) ≤ exp(H(q)) exp(κ)",
    paper := "Zero-NN Multi-Fiber Vertical Brain Gauge & KL-Budgeted Fluency Laws (Edge 23)" }

def node_autoregressive_sequence_kl_budget_perplexity_ceiling : NodeMeta :=
  { decl := ``autoregressive_sequence_kl_budget_perplexity_ceiling,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 23D (STEP-INDEXED SEQUENCE KL-BUDGET EXPECTED PERPLEXITY CEILING): additive trajectory expected-CE decomposition, T-independent multiplicative overhead factor exp(κ) over exp(H̄_T(q)), and fiberGaugeDist specialization",
    paper := "Zero-NN Multi-Fiber Vertical Brain Gauge & KL-Budgeted Fluency Laws (Edge 23)" }

end RegisteredNodes

end Foundation.Rung0.ZeroNNFiberGaugeFluencyLaws

/-! ## Complete Axiom Verification Checks (ALL 4 Theorems Audited) -/

#print axioms Foundation.Rung0.ZeroNNFiberGaugeFluencyLaws.multi_fiber_gauge_conservation_and_pointwise_frozen_identity
#print axioms Foundation.Rung0.ZeroNNFiberGaugeFluencyLaws.pythagorean_multi_fiber_kl_chain_rule_and_zero_skeleton_tax
#print axioms Foundation.Rung0.ZeroNNFiberGaugeFluencyLaws.legendre_kl_budgeted_fiber_gauge_existence_uniqueness_optimality_and_ppl_ceiling
#print axioms Foundation.Rung0.ZeroNNFiberGaugeFluencyLaws.autoregressive_sequence_kl_budget_perplexity_ceiling
