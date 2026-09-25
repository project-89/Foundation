/-
Rung 0 (substrate) — CANDIDATE, CREDITLESS (scratchpad file; not imported by `Foundation.lean`,
not registered, no custody) — bridge F1 of the negentropy-loop design
(`scratchpad/design/NEGENTROPY_LOOP_DESIGN_DRAFT.md` §8):

  **THE COHERENCE CONTRAST IS THE EXACT GRADIENT OF KL(world ‖ model marginal)**
  on FINITE visible × hidden state spaces.

THE SETTING. A finite joint state space `V × H` (visible × hidden; e.g. a finite phase grid), a
coupling-parametrized per-state NEGATIVE energy `u K : V × H → ℝ` (the `GibbsEntropy.lean` /
`FiniteTempEP.lean` convention: Gibbs weight `exp(β·u)`, so `u = −E`), and data weights `q` on the
visible states with `∑ᵥ q v = 1`. The model's visible marginal is
  `p_K(v) = Z_clamped(v) / Z_joint`,  `Z_clamped(v) = ∑ₕ e^{β·u(v,h)}`,  `Z_joint = ∑ₓ e^{β·u x}`.
The CLAMPED average of an observable `A` at data point `v` holds the visible part at `v` and lets
the hidden part thermalize (it is the conditional Gibbs mean given `v`):
  `⟨A⟩_clamped(v) = ∑ₕ A(v,h)·e^{β·u(v,h)} / Z_clamped(v)`.
The FREE average is the ordinary joint Gibbs mean `gibbsMeanOf β u A` of `FiniteTempEP.lean`.

THE THEOREM (`crossEntropy_hasDerivAt`). For `u` differentiable in the scalar coupling `K` at
`K₀` with per-state derivative `u'`,
  `d/dK [ −∑ᵥ q v · log p_K(v) ] = −β · ( ∑ᵥ q v·⟨u'⟩_clamped(v)  −  ⟨u'⟩_free )`   at `K₀`.
No hypothesis on `β` (nothing is divided by `β`). The only hypothesis on `q` is `∑ᵥ q v = 1`.

WHAT IS PROVEN HERE (kernel-checked, no `sorry`; `#print axioms` at the end of the file):
  • `logPartition_hasDerivAt`       — `d/dK log ∑ᵢ e^{β·u(K,i)} = β·⟨u'⟩_Gibbs` (any finite ι,
                                       any β). `logPartition_hasDerivAt_via_hellmannFeynman`
                                       re-derives it, for β ≠ 0, from the library's
                                       `gibbsFree_hasDerivAt` — a convention tie, not new content.
  • `modelMarginal`                 — the visible marginal as a library
                                       `StrictProbabilityDistribution`; `log_modelMarginal`.
  • `crossEntropy_hasDerivAt`       — MAIN THEOREM (above).
  • (a) `klToMarginal_hasDerivAt`   — the same derivative for KL(q ‖ p_K) written as
          `∑ᵥ q v·(log q v − log p_K v)` (entropy of `q` is K-independent);
        `relativeEntropy_modelMarginal_hasDerivAt` — the same for the library's
          `StrictProbabilityDistribution.relativeEntropy q (modelMarginal β (u K))`;
        `excessFreeEnergy_hasDerivAt` — for β ≠ 0, the model marginal IS the library's
          `gibbsEquilibrium` of the visible free energy `F_K(v) = −β⁻¹ log Z_clamped(v)`, so by
          `freeEnergy_sub_equilibrium_eq_relativeEntropy` the excess free energy
          `F[q] − F_eq = β⁻¹·KL` has derivative `−(⟨u'⟩_clamped − ⟨u'⟩_free)` (β-free form).
  • (b) `bond_contrast_hasDerivAt`  — for `u K x = K·c x + r x`, `u' = c` and the derivative is
          `−β·(clamped coherence − free coherence)`;
        `kuramoto_bond_contrast_hasDerivAt` — the Kuramoto negative energy
          `u_κ(x) = ∑ₑ κₑ·cos(φ_src(e)(x) − φ_dst(e)(x)) + rest(x)` on an arbitrary finite edge
          set, differentiated in ONE edge coupling `κ_{e₀}`: the partial derivative of the KL is
          `−β·(⟨cos Δφ_{e₀}⟩_clamped − ⟨cos Δφ_{e₀}⟩_free)`;
        `kuramotoGrid_bond_contrast_hasDerivAt` — the same on the literal finite phase grid
          (angles `2πk/G`, `nV` visible and `nH` hidden oscillators).
  • (c) `contrastStep_descent`      — for β ≥ 0, η ≥ 0, along the ray `K₀ + t·Δ` with
          `Δ = η·(clamped − free)`, the KL has derivative `(−β·C)·(η·C) ≤ 0` at `t = 0`;
        `bond_contrastStep_descent` — the same, stated for the bond energy `K·c + r`;
        `contrastStep_strict_descent` — the SCALAR sign `(−β·C)·(η·C) < 0` when β, η > 0 and
          the contrast is nonzero (no derivative in its statement); the bundled derivative-and-
          strict-sign form is `contrastStep_strict_descent_hasDerivAt`, and
          `contrast_mul_step_eq_zero_iff` proves the slope vanishes iff the contrast does;
        `contrastStep_decay_descent` — the full treatment rule with weight decay,
          `Δ = η·(C − λ·K₀)`, is a descent direction of `KL + (β·λ/2)·K²`;
        `kuramoto_contrastRule_descent` — the SIMULTANEOUS all-edge update
          `Δκₑ = η·(C_e − λ·κₑ)` is a descent direction of `KL + (β·λ/2)·∑ₑ κₑ²`
          (a directional derivative along the whole update vector, not one bond at a time);
          `kuramoto_contrastRule_strict_descent` — the SCALAR `−βη∑ₑ(Cₑ − λκₑ)² < 0` when
          β, η > 0 and some `Cₑ ≠ λκₑ` (no derivative in its statement); bundled form
          `kuramoto_contrastRule_strict_descent_hasDerivAt`.
        In every descent statement the `≤ 0` / `< 0` conjunct is elementary algebra (a
        nonnegative multiple of a sum of squares); the content is the `HasDerivAt` conjunct.
  • EDGE CONVENTION: each edge is one independent coupling coordinate; a symmetric `K_ij` summed
    over both ordered pairs with one tied coupling doubles every derivative (see
    `kuramotoNegEnergy`).

WHAT IS NOT PROVEN (honest scope boundary):
  • FINITE STATE SPACES ONLY. `V` and `H` are `Fintype`s (a phase GRID). The continuous torus
    `T^N` with Haar/Lebesgue reference measure is bridge F2 (a weak limit or a direct Haar-integral
    proof) — not attempted here.
  • DERIVATIVES ALONG ONE DIRECTION AT A TIME. Every statement is a `HasDerivAt` of a function of
    ONE real parameter: a partial derivative in one coupling, or (for the multi-edge Kuramoto
    corollary) a directional derivative along one fixed direction. No Fréchet gradient on
    coupling space is packaged, and no statement about second order / step size.
  • FIRST ORDER ONLY. "Descent direction" means the directional derivative is `≤ 0` (strictly
    `< 0` when β, η > 0 and the contrast is nonzero). Nothing says a finite step of size η
    decreases the KL, and nothing is claimed about convergence of the learning dynamics.
  • HARD CONDITIONING ONLY. The clamped average here conditions exactly on `v`. The soft Zeeman
    clamp of the design only approximates it; its bias bound is F4, not here.
  • NOTHING ABOUT SAMPLING. The averages are exact finite sums. No Langevin dynamics, mixing
    time, equilibration, running-mean window, or finite-sample estimation error is modeled.
  • NOTHING ABOUT INFORMATION VS DISSIPATION. Predictive-information bits, entropy production and
    the η ≤ 1 learning–dissipation inequality are bridge F3, not here.

PRIOR ART (the content is classical; only the kernel check against Foundation's conventions is
new). This is the Boltzmann-machine learning rule — log-likelihood gradient = clamped minus free
correlation — of Ackley, Hinton & Sejnowski, "A learning algorithm for Boltzmann machines",
Cognitive Science 9 (1985) 147–169, specialized to units whose states are phases and whose
pairwise statistic is `cos Δφ`, i.e. the directional-unit Boltzmann machine of Zemel, Williams &
Mozer ("Directional-unit Boltzmann machines", NIPS 5, 1992/1993; "Lending direction to neural
networks", Neural Networks 8 (1995) 503–512) — more precisely its REAL-weight (zero phase-lag)
special case: DUBM weights are complex, i.e. `cos(φᵢ − φⱼ − θᵢⱼ)` couplings, which this file does
not treat. (Referee 2026-09-22 checked the three bibliographic entries online: CogSci 9(1)
147–169; NIPS 5 (1992) pp. 172–179; Neural Networks 8(4) 503–512.) The weight-decay form is
standard L2 regularization.

NUMERICAL COMPANION: `scratchpad/design/contrast_check.py` (2 visible + 1 hidden oscillator,
64³ grid) checks the Kuramoto instance of the main theorem by finite differences. It is LITERALLY
an instance of `kuramotoGrid_bond_contrast_hasDerivAt` (G = 64, nV = 2, nH = 1, three edges
v1v2 / v1h / v2h, `rest ≡ 0`, β = 1.3, `q` = normalized grid masses): a finite-grid sum, not a
continuous-torus integral, so it says nothing about F2. The referee script
`scratchpad/negentropy_loop/lean/numeric_instance.py` evaluates these Lean definitions literally
and compares every claimed derivative with central differences and complex-step derivatives.

HONEST STATUS: candidate `proven` content (kernel-checked in this file), creditless, outside the
repository. It depends on `FiniteTempEP.gibbsMeanOf`, `HellmannFeynman.gibbsFree_hasDerivAt`
(convention tie only), and `FiniteNonequilibriumFreeEnergy` / `FiniteMarkovThermodynamics`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Rung0_Substrate.HellmannFeynman
import Foundation.Rung0_Substrate.FiniteNonequilibriumFreeEnergy

namespace Foundation.Rung0
namespace CoherenceContrastKL

open Foundation.Meta
open FiniteMarkovThermodynamics
open scoped BigOperators

/-! ### 1. The log-partition kernel (any finite ensemble, any β) -/

section LogPartition

variable {ι : Type*} [Fintype ι] [Nonempty ι]

/-- **Log-partition derivative (finite ensemble, no hypothesis on β).** For a `K`-parametrized
negative energy `u : ℝ → ι → ℝ` with per-state derivatives `u'` at `K₀`,
  `d/dK log ∑ᵢ e^{β·u(K,i)} = β·⟨u'⟩_{β,u(K₀)}`.
This is the Hellmann–Feynman kernel `gibbsFree_hasDerivAt` multiplied through by `−β`, proved
directly so that `β = 0` is included. -/
theorem logPartition_hasDerivAt (β : ℝ) (u : ℝ → ι → ℝ) (u' : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => Real.log (∑ i, Real.exp (β * u K i)))
      (β * gibbsMeanOf β (u K₀) u') K₀ := by
  have hZpos : 0 < ∑ i, Real.exp (β * u K₀ i) :=
    Finset.sum_pos (fun i _ => Real.exp_pos _) Finset.univ_nonempty
  -- chain rule per state: d/dK e^{β·u(K,i)} = e^{β·u(K₀,i)}·(β·u′ᵢ)
  have hterm : ∀ i, HasDerivAt (fun K => Real.exp (β * u K i))
      (Real.exp (β * u K₀ i) * (β * u' i)) K₀ := fun i => ((hu i).const_mul β).exp
  have hsum : HasDerivAt (fun K => ∑ i, Real.exp (β * u K i))
      (∑ i, Real.exp (β * u K₀ i) * (β * u' i)) K₀ :=
    HasDerivAt.fun_sum (fun i _ => hterm i)
  refine (hsum.log hZpos.ne').congr_deriv ?_
  have hswap : (∑ i, Real.exp (β * u K₀ i) * (β * u' i))
      = β * ∑ i, u' i * Real.exp (β * u K₀ i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [hswap]
  simp only [gibbsMeanOf]
  ring

/-- **Convention tie to the library's Hellmann–Feynman kernel.** For `β ≠ 0` the log-partition
derivative is recovered from `gibbsFree_hasDerivAt` (`F = −β⁻¹ log Z`, `dF/dK = −⟨u'⟩`) by
multiplying by `−β`. Same statement as `logPartition_hasDerivAt`; this proof exists only to
certify that the two files use the same sign and weight conventions. -/
theorem logPartition_hasDerivAt_via_hellmannFeynman (β : ℝ) (hβ : β ≠ 0) (u : ℝ → ι → ℝ)
    (u' : ι → ℝ) (K₀ : ℝ) (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => Real.log (∑ i, Real.exp (β * u K i)))
      (β * gibbsMeanOf β (u K₀) u') K₀ := by
  have h := (gibbsFree_hasDerivAt β hβ u u' K₀ hu).const_mul (-β)
  convert h using 1
  · funext K
    field_simp
  · simp only [gibbsMeanOf]
    ring

end LogPartition

/-! ### 2. Visible × hidden: clamped (conditioned) and free ensembles -/

section VisibleHidden

variable {V H : Type*} [Fintype V] [Fintype H]

/-- Clamped partition function: visible state held at `v`, hidden states summed,
`Z_clamped(v) = ∑ₕ e^{β·w(v,h)}`. -/
noncomputable def clampedZ (β : ℝ) (w : V × H → ℝ) (v : V) : ℝ :=
  ∑ h, Real.exp (β * w (v, h))

/-- Joint (free) partition function `Z_joint = ∑ₓ e^{β·w x}` over `V × H`. -/
noncomputable def jointZ (β : ℝ) (w : V × H → ℝ) : ℝ :=
  ∑ x, Real.exp (β * w x)

/-- Log of the model's visible marginal probability, `log p(v) = log Z_clamped(v) − log Z_joint`. -/
noncomputable def logMarginal (β : ℝ) (w : V × H → ℝ) (v : V) : ℝ :=
  Real.log (clampedZ β w v) - Real.log (jointZ β w)

/-- Clamped average of `A` at data point `v`: visible held at `v`, hidden thermalized — the
conditional Gibbs mean `⟨A⟩(· | v)`. -/
noncomputable def clampedMean (β : ℝ) (w A : V × H → ℝ) (v : V) : ℝ :=
  (∑ h, A (v, h) * Real.exp (β * w (v, h))) / clampedZ β w v

/-- Cross-entropy of data weights `q` against the model marginal, `−∑ᵥ q v·log p(v)`. -/
noncomputable def crossEntropy (β : ℝ) (w : V × H → ℝ) (q : V → ℝ) : ℝ :=
  -∑ v, q v * logMarginal β w v

/-- KL(q ‖ model marginal), written pointwise as `∑ᵥ q v·(log q v − log p(v))`. -/
noncomputable def klToMarginal (β : ℝ) (w : V × H → ℝ) (q : V → ℝ) : ℝ :=
  ∑ v, q v * (Real.log (q v) - logMarginal β w v)

/-- Data-averaged clamped mean of an observable `A`: `∑ᵥ q v·⟨A⟩_clamped(v)`. For the bond
statistic `A = cos Δφ` this is the CLAMPED COHERENCE. -/
noncomputable def clampedCoherence (β : ℝ) (w : V × H → ℝ) (q : V → ℝ) (A : V × H → ℝ) : ℝ :=
  ∑ v, q v * clampedMean β w A v

/-- Free (joint Gibbs) mean of an observable `A`, `gibbsMeanOf β w A`. For `A = cos Δφ` this is
the FREE COHERENCE. -/
noncomputable def freeCoherence (β : ℝ) (w : V × H → ℝ) (A : V × H → ℝ) : ℝ :=
  gibbsMeanOf β w A

/-- The coherence contrast `clamped − free` of an observable. -/
noncomputable def coherenceContrast (β : ℝ) (w : V × H → ℝ) (q : V → ℝ) (A : V × H → ℝ) : ℝ :=
  clampedCoherence β w q A - freeCoherence β w A

omit [Fintype V] in
/-- Convention tie: the clamped mean IS `FiniteTempEP.gibbsMeanOf` on the hidden fiber over `v`. -/
theorem clampedMean_eq_gibbsMeanOf (β : ℝ) (w A : V × H → ℝ) (v : V) :
    clampedMean β w A v = gibbsMeanOf β (fun h => w (v, h)) (fun h => A (v, h)) := rfl

/-- Convention tie: the joint partition function IS `GibbsEntropy.gibbsZ`. -/
theorem jointZ_eq_gibbsZ (β : ℝ) (w : V × H → ℝ) : jointZ β w = gibbsZ w β := rfl

/-- Marginalization: the joint partition function is the sum of the clamped ones. -/
theorem jointZ_eq_sum_clampedZ (β : ℝ) (w : V × H → ℝ) :
    jointZ β w = ∑ v, clampedZ β w v := by
  unfold jointZ clampedZ
  exact Fintype.sum_prod_type _

omit [Fintype V] in
theorem clampedZ_pos [Nonempty H] (β : ℝ) (w : V × H → ℝ) (v : V) : 0 < clampedZ β w v :=
  Finset.sum_pos (fun _ _ => Real.exp_pos _) Finset.univ_nonempty

theorem jointZ_pos [Nonempty V] [Nonempty H] (β : ℝ) (w : V × H → ℝ) : 0 < jointZ β w :=
  Finset.sum_pos (fun _ _ => Real.exp_pos _) Finset.univ_nonempty

/-- The model's visible marginal `p(v) = Z_clamped(v)/Z_joint` as a library
`StrictProbabilityDistribution` (full support, normalized). -/
noncomputable def modelMarginal [Nonempty V] [Nonempty H] (β : ℝ) (w : V × H → ℝ) :
    StrictProbabilityDistribution V where
  probability v := clampedZ β w v / jointZ β w
  positive v := div_pos (clampedZ_pos β w v) (jointZ_pos β w)
  total := by
    rw [← Finset.sum_div, ← jointZ_eq_sum_clampedZ]
    exact div_self (jointZ_pos β w).ne'

theorem log_modelMarginal [Nonempty V] [Nonempty H] (β : ℝ) (w : V × H → ℝ) (v : V) :
    Real.log ((modelMarginal β w).probability v) = logMarginal β w v :=
  Real.log_div (clampedZ_pos β w v).ne' (jointZ_pos β w).ne'

omit [Fintype V] in
/-- Clamped log-partition derivative: `d/dK log Z_clamped(v) = β·⟨u'⟩_clamped(v)`. -/
theorem logClampedZ_hasDerivAt [Nonempty H] (β : ℝ) (u : ℝ → V × H → ℝ) (u' : V × H → ℝ)
    (K₀ : ℝ) (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) (v : V) :
    HasDerivAt (fun K => Real.log (clampedZ β (u K) v))
      (β * clampedMean β (u K₀) u' v) K₀ :=
  logPartition_hasDerivAt β (fun K h => u K (v, h)) (fun h => u' (v, h)) K₀ (fun h => hu (v, h))

/-- Joint log-partition derivative: `d/dK log Z_joint = β·⟨u'⟩_free`. -/
theorem logJointZ_hasDerivAt [Nonempty V] [Nonempty H] (β : ℝ) (u : ℝ → V × H → ℝ)
    (u' : V × H → ℝ) (K₀ : ℝ) (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) :
    HasDerivAt (fun K => Real.log (jointZ β (u K))) (β * gibbsMeanOf β (u K₀) u') K₀ :=
  logPartition_hasDerivAt β u u' K₀ hu

/-- Per-datum score: `d/dK log p_K(v) = β·(⟨u'⟩_clamped(v) − ⟨u'⟩_free)`. -/
theorem logMarginal_hasDerivAt [Nonempty V] [Nonempty H] (β : ℝ) (u : ℝ → V × H → ℝ)
    (u' : V × H → ℝ) (K₀ : ℝ) (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) (v : V) :
    HasDerivAt (fun K => logMarginal β (u K) v)
      (β * clampedMean β (u K₀) u' v - β * gibbsMeanOf β (u K₀) u') K₀ :=
  (logClampedZ_hasDerivAt β u u' K₀ hu v).sub (logJointZ_hasDerivAt β u u' K₀ hu)

/-! ### 3. MAIN THEOREM -/

/-- **F1 — THE COHERENCE CONTRAST IS THE EXACT CROSS-ENTROPY GRADIENT (finite state spaces).**
For data weights `q` with `∑ᵥ q v = 1` and a negative energy `u` differentiable in the scalar
coupling `K` at `K₀` with per-state derivative `u'`,
  `d/dK [−∑ᵥ q v·log p_K(v)] = −β·(∑ᵥ q v·⟨u'⟩_clamped(v) − ⟨u'⟩_free)`,
where the clamped average conditions on `v` (visible held at the data, hidden thermalized).
No hypothesis on `β`. This is the Boltzmann-machine rule (Ackley–Hinton–Sejnowski 1985). -/
theorem crossEntropy_hasDerivAt [Nonempty V] [Nonempty H] (β : ℝ) (u : ℝ → V × H → ℝ)
    (u' : V × H → ℝ) (K₀ : ℝ) (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀)
    (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun K => crossEntropy β (u K) q)
      (-β * ((∑ v, q v * clampedMean β (u K₀) u' v) - gibbsMeanOf β (u K₀) u')) K₀ := by
  have hsum := (HasDerivAt.fun_sum (u := Finset.univ)
    (fun v _ => (logMarginal_hasDerivAt β u u' K₀ hu v).const_mul (q v))).neg
  refine hsum.congr_deriv ?_
  set fr := gibbsMeanOf β (u K₀) u'
  have e : (∑ v, q v * (β * clampedMean β (u K₀) u' v - β * fr))
      = β * (∑ v, q v * clampedMean β (u K₀) u' v) - β * fr * (∑ v, q v) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun v _ => by ring
  rw [e, hq]
  ring

/-- The main theorem restated with the named contrast: `d/dK CE = −β·coherenceContrast`. -/
theorem crossEntropy_hasDerivAt_contrast [Nonempty V] [Nonempty H] (β : ℝ) (u : ℝ → V × H → ℝ)
    (u' : V × H → ℝ) (K₀ : ℝ) (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀)
    (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun K => crossEntropy β (u K) q)
      (-β * coherenceContrast β (u K₀) q u') K₀ :=
  crossEntropy_hasDerivAt β u u' K₀ hu q hq

/-! ### 4. Corollary (a): KL versions -/

/-- `KL(q ‖ p) = ∑ q log q + CE(q, p)`: the entropy term does not depend on the model. -/
theorem klToMarginal_eq (β : ℝ) (w : V × H → ℝ) (q : V → ℝ) :
    klToMarginal β w q = (∑ v, q v * Real.log (q v)) + crossEntropy β w q := by
  unfold klToMarginal crossEntropy
  rw [← sub_eq_add_neg, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun v _ => by ring

/-- **(a) KL form.** `d/dK KL(q ‖ p_K) = −β·(∑ᵥ q v·⟨u'⟩_clamped(v) − ⟨u'⟩_free)`, for any
weights `q` with `∑ᵥ q v = 1` (positivity of `q` is not needed for the derivative). -/
theorem klToMarginal_hasDerivAt [Nonempty V] [Nonempty H] (β : ℝ) (u : ℝ → V × H → ℝ)
    (u' : V × H → ℝ) (K₀ : ℝ) (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀)
    (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun K => klToMarginal β (u K) q)
      (-β * ((∑ v, q v * clampedMean β (u K₀) u' v) - gibbsMeanOf β (u K₀) u')) K₀ := by
  have hfun : (fun K => klToMarginal β (u K) q)
      = fun K => (∑ v, q v * Real.log (q v)) + crossEntropy β (u K) q := by
    funext K
    exact klToMarginal_eq β (u K) q
  rw [hfun]
  exact (crossEntropy_hasDerivAt β u u' K₀ hu q hq).const_add _

/-- (a) restated with the named contrast: `d/dK KL = −β·coherenceContrast`. -/
theorem klToMarginal_hasDerivAt_contrast [Nonempty V] [Nonempty H] (β : ℝ)
    (u : ℝ → V × H → ℝ) (u' : V × H → ℝ) (K₀ : ℝ)
    (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun K => klToMarginal β (u K) q) (-β * coherenceContrast β (u K₀) q u') K₀ :=
  klToMarginal_hasDerivAt β u u' K₀ hu q hq

/-- The library's relative entropy against the model marginal is `klToMarginal`. -/
theorem relativeEntropy_modelMarginal_eq [Nonempty V] [Nonempty H] (β : ℝ) (w : V × H → ℝ)
    (q : StrictProbabilityDistribution V) :
    q.relativeEntropy (modelMarginal β w) = klToMarginal β w q.probability := by
  unfold StrictProbabilityDistribution.relativeEntropy klToMarginal
  refine Finset.sum_congr rfl fun v _ => ?_
  rw [Real.log_div (q.positive v).ne' ((modelMarginal β w).positive v).ne', log_modelMarginal]

/-- **(a) Library-KL form.** For a strictly positive data distribution `q`,
`d/dK D(q ‖ modelMarginal β (u K)) = −β·(∑ᵥ q v·⟨u'⟩_clamped(v) − ⟨u'⟩_free)`, with `D` the
library's `StrictProbabilityDistribution.relativeEntropy`. -/
theorem relativeEntropy_modelMarginal_hasDerivAt [Nonempty V] [Nonempty H] (β : ℝ)
    (u : ℝ → V × H → ℝ) (u' : V × H → ℝ) (K₀ : ℝ)
    (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) (q : StrictProbabilityDistribution V) :
    HasDerivAt (fun K => q.relativeEntropy (modelMarginal β (u K)))
      (-β * ((∑ v, q.probability v * clampedMean β (u K₀) u' v)
        - gibbsMeanOf β (u K₀) u')) K₀ := by
  have hfun : (fun K => q.relativeEntropy (modelMarginal β (u K)))
      = fun K => klToMarginal β (u K) q.probability := by
    funext K
    exact relativeEntropy_modelMarginal_eq β (u K) q
  rw [hfun]
  exact klToMarginal_hasDerivAt β u u' K₀ hu q.probability q.total

/-- Effective visible free energy `F(v) = −β⁻¹·log Z_clamped(v)` (hidden states integrated out). -/
noncomputable def visibleFreeEnergy (β : ℝ) (w : V × H → ℝ) (v : V) : ℝ :=
  -(1 / β) * Real.log (clampedZ β w v)

/-- For `β ≠ 0` the model marginal IS the library's `gibbsEquilibrium` of the visible free
energy (probabilities agree pointwise). -/
theorem gibbsEquilibrium_visibleFreeEnergy_probability [Nonempty V] [Nonempty H] (β : ℝ)
    (hβ : β ≠ 0) (w : V × H → ℝ) (v : V) :
    (FiniteNonequilibriumFreeEnergy.gibbsEquilibrium β (visibleFreeEnergy β w)).probability v
      = (modelMarginal β w).probability v := by
  have hexp : ∀ v, Real.exp (-β * visibleFreeEnergy β w v) = clampedZ β w v := by
    intro v
    have harg : -β * visibleFreeEnergy β w v = Real.log (clampedZ β w v) := by
      unfold visibleFreeEnergy
      field_simp
    rw [harg, Real.exp_log (clampedZ_pos β w v)]
  show Real.exp (-β * visibleFreeEnergy β w v) /
      FiniteNonequilibriumFreeEnergy.gibbsPartition β (visibleFreeEnergy β w)
    = clampedZ β w v / jointZ β w
  simp only [FiniteNonequilibriumFreeEnergy.gibbsPartition, hexp, jointZ_eq_sum_clampedZ]

/-- For `β ≠ 0`, the library's thermodynamic negentropy of `q` in the visible free-energy
landscape equals `D(q ‖ modelMarginal)`. -/
theorem thermodynamicNegentropy_visible_eq [Nonempty V] [Nonempty H] (β : ℝ) (hβ : β ≠ 0)
    (w : V × H → ℝ) (q : StrictProbabilityDistribution V) :
    FiniteNonequilibriumFreeEnergy.thermodynamicNegentropy β (visibleFreeEnergy β w) q
      = q.relativeEntropy (modelMarginal β w) := by
  unfold FiniteNonequilibriumFreeEnergy.thermodynamicNegentropy
    StrictProbabilityDistribution.relativeEntropy
  simp only [gibbsEquilibrium_visibleFreeEnergy_probability β hβ w]

/-- **(a) Excess-free-energy form (β ≠ 0).** The excess nonequilibrium free energy of the data
distribution `q` in the model's visible free-energy landscape, `F[q] − F_eq = β⁻¹·D(q ‖ p_K)`
(library identity `freeEnergy_sub_equilibrium_eq_relativeEntropy`), has K-derivative
  `−(∑ᵥ q v·⟨u'⟩_clamped(v) − ⟨u'⟩_free)`
— the Hellmann–Feynman shape, with the clamped ensemble in place of a single Gibbs state. -/
theorem excessFreeEnergy_hasDerivAt [Nonempty V] [Nonempty H] (β : ℝ) (hβ : β ≠ 0)
    (u : ℝ → V × H → ℝ) (u' : V × H → ℝ) (K₀ : ℝ)
    (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) (q : StrictProbabilityDistribution V) :
    HasDerivAt (fun K =>
        FiniteNonequilibriumFreeEnergy.nonequilibriumFreeEnergy β (visibleFreeEnergy β (u K)) q
          - FiniteNonequilibriumFreeEnergy.equilibriumFreeEnergy β (visibleFreeEnergy β (u K)))
      (-((∑ v, q.probability v * clampedMean β (u K₀) u' v) - gibbsMeanOf β (u K₀) u')) K₀ := by
  have hfun : (fun K =>
        FiniteNonequilibriumFreeEnergy.nonequilibriumFreeEnergy β (visibleFreeEnergy β (u K)) q
          - FiniteNonequilibriumFreeEnergy.equilibriumFreeEnergy β (visibleFreeEnergy β (u K)))
      = fun K => (1 / β) * q.relativeEntropy (modelMarginal β (u K)) := by
    funext K
    rw [FiniteNonequilibriumFreeEnergy.freeEnergy_sub_equilibrium_eq_relativeEntropy β hβ,
      thermodynamicNegentropy_visible_eq β hβ]
  rw [hfun]
  convert (relativeEntropy_modelMarginal_hasDerivAt β u u' K₀ hu q).const_mul (1 / β) using 1
  field_simp

/-! ### 5. Corollary (b): the bond / Kuramoto instance -/

/-- **(b) Bond instance.** If the negative energy is affine in one coupling,
`u K x = K·c x + r x` (Kuramoto bond: `c = cos(φᵢ − φⱼ)`, `r` = the rest of the energy), then
`u' = c` and the KL derivative is `−β·(clamped coherence − free coherence)`. -/
theorem bond_contrast_hasDerivAt [Nonempty V] [Nonempty H] (β : ℝ) (c r : V × H → ℝ) (K₀ : ℝ)
    (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun K => klToMarginal β (fun x => K * c x + r x) q)
      (-β * (clampedCoherence β (fun x => K₀ * c x + r x) q c
        - freeCoherence β (fun x => K₀ * c x + r x) c)) K₀ :=
  klToMarginal_hasDerivAt β (fun K x => K * c x + r x) c K₀
    (fun x => (hasDerivAt_mul_const (c x)).add_const (r x)) q hq

section Kuramoto

variable {ι E : Type*} [Fintype E]

/-- Bond coherence `cos(φᵢ − φⱼ)` of the joint state `x`, for a phase readout
`phase x i ∈ ℝ` of oscillator `i`. -/
noncomputable def bondCoherence (phase : V × H → ι → ℝ) (i j : ι) (x : V × H) : ℝ :=
  Real.cos (phase x i - phase x j)

/-- Kuramoto NEGATIVE energy on a finite edge set `E` with endpoints `src`, `dst`:
`u_κ(x) = ∑ₑ κₑ·cos(φ_src(e) − φ_dst(e)) + rest(x)`, i.e. `E = −∑ₑ κₑ cos Δφₑ − rest`.
`rest` is any κ-independent term (Zeeman fields, second harmonic, ...).

EDGE CONVENTION (load-bearing for the factor in every derivative below): each edge `e` carries
its OWN independent coupling coordinate `κₑ`. A physical bond `{i, j}` should be ONE edge. If a
symmetric `K_ij = K_ji` is instead summed over BOTH ordered pairs `(i,j)` and `(j,i)` with a single
tied coupling, then `∂KL/∂K_ij = −2β·(clamped − free)` — twice the single-edge value (cos is even,
so both orientations contribute equally; referee `numeric_instance.py` T5 measures the ratio 2).
The rule's descent DIRECTION is unchanged by that convention; only the effective step size is. -/
noncomputable def kuramotoNegEnergy (phase : V × H → ι → ℝ) (src dst : E → ι)
    (rest : V × H → ℝ) (κ : E → ℝ) (x : V × H) : ℝ :=
  ∑ e, κ e * bondCoherence phase (src e) (dst e) x + rest x

omit [Fintype V] [Fintype H] in
/-- Changing one edge coupling: `u_{κ[e₀ ↦ K]} = K·cos Δφ_{e₀} + (K-independent rest)`. -/
theorem kuramotoNegEnergy_update [DecidableEq E] (phase : V × H → ι → ℝ) (src dst : E → ι)
    (rest : V × H → ℝ) (κ : E → ℝ) (e₀ : E) (K : ℝ) (x : V × H) :
    kuramotoNegEnergy phase src dst rest (Function.update κ e₀ K) x
      = K * bondCoherence phase (src e₀) (dst e₀) x
        + ((∑ e ∈ Finset.univ.erase e₀, κ e * bondCoherence phase (src e) (dst e) x)
          + rest x) := by
  unfold kuramotoNegEnergy
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ e₀), Function.update_self]
  have hrest : (∑ e ∈ Finset.univ.erase e₀,
        Function.update κ e₀ K e * bondCoherence phase (src e) (dst e) x)
      = ∑ e ∈ Finset.univ.erase e₀, κ e * bondCoherence phase (src e) (dst e) x :=
    Finset.sum_congr rfl fun e he => by
      rw [Function.update_of_ne (Finset.ne_of_mem_erase he)]
  rw [hrest]
  ring

/-- **(b) Kuramoto instance, one edge.** The partial derivative of `KL(q ‖ p_κ)` in the single
edge coupling `κ_{e₀}` is `−β·(⟨cos Δφ_{e₀}⟩_clamped − ⟨cos Δφ_{e₀}⟩_free)`. -/
theorem kuramoto_bond_contrast_hasDerivAt [DecidableEq E] [Nonempty V] [Nonempty H] (β : ℝ)
    (phase : V × H → ι → ℝ) (src dst : E → ι) (rest : V × H → ℝ) (κ : E → ℝ) (e₀ : E)
    (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt
      (fun K => klToMarginal β (kuramotoNegEnergy phase src dst rest (Function.update κ e₀ K)) q)
      (-β * (clampedCoherence β (kuramotoNegEnergy phase src dst rest κ) q
                (bondCoherence phase (src e₀) (dst e₀))
              - freeCoherence β (kuramotoNegEnergy phase src dst rest κ)
                (bondCoherence phase (src e₀) (dst e₀)))) (κ e₀) := by
  have hu : ∀ x, HasDerivAt
      (fun K => kuramotoNegEnergy phase src dst rest (Function.update κ e₀ K) x)
      (bondCoherence phase (src e₀) (dst e₀) x) (κ e₀) := by
    intro x
    simp only [kuramotoNegEnergy_update]
    exact (hasDerivAt_mul_const _).add_const _
  have h := klToMarginal_hasDerivAt β
    (fun K => kuramotoNegEnergy phase src dst rest (Function.update κ e₀ K))
    (bondCoherence phase (src e₀) (dst e₀)) (κ e₀) hu q hq
  simp only [Function.update_eq_self] at h
  exact h

/-- Grid angle `2πk/G` of grid point `k : Fin G`. -/
noncomputable def gridAngle (G : ℕ) (k : Fin G) : ℝ :=
  2 * Real.pi * (k : ℝ) / G

/-- Phase readout on the finite phase grid: `nV` visible and `nH` hidden oscillators, each at a
grid angle; oscillators are indexed by `Fin nV ⊕ Fin nH`. -/
noncomputable def gridPhase (G nV nH : ℕ) (x : (Fin nV → Fin G) × (Fin nH → Fin G)) :
    Fin nV ⊕ Fin nH → ℝ :=
  Sum.elim (fun i => gridAngle G (x.1 i)) (fun j => gridAngle G (x.2 j))

/-- **(b) Kuramoto instance on the literal finite phase grid.** Visible states
`Fin nV → Fin G`, hidden states `Fin nH → Fin G` (`G ≥ 1` grid points per oscillator), any
finite edge set on the `nV + nH` oscillators:
`∂_{κ_{e₀}} KL(q ‖ p_κ) = −β·(⟨cos Δφ_{e₀}⟩_clamped − ⟨cos Δφ_{e₀}⟩_free)`. -/
theorem kuramotoGrid_bond_contrast_hasDerivAt [DecidableEq E] (G nV nH : ℕ) [NeZero G] (β : ℝ)
    (src dst : E → Fin nV ⊕ Fin nH) (rest : (Fin nV → Fin G) × (Fin nH → Fin G) → ℝ)
    (κ : E → ℝ) (e₀ : E) (q : (Fin nV → Fin G) → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt
      (fun K => klToMarginal β
        (kuramotoNegEnergy (gridPhase G nV nH) src dst rest (Function.update κ e₀ K)) q)
      (-β * (clampedCoherence β (kuramotoNegEnergy (gridPhase G nV nH) src dst rest κ) q
                (bondCoherence (gridPhase G nV nH) (src e₀) (dst e₀))
              - freeCoherence β (kuramotoNegEnergy (gridPhase G nV nH) src dst rest κ)
                (bondCoherence (gridPhase G nV nH) (src e₀) (dst e₀)))) (κ e₀) :=
  kuramoto_bond_contrast_hasDerivAt β (gridPhase G nV nH) src dst rest κ e₀ q hq

end Kuramoto

/-! ### 6. Corollary (c): the contrast step is a descent direction (one coupling) -/

/-- Scalar sign lemma: `(−β·C)·(η·C) ≤ 0` for `β, η ≥ 0`. -/
theorem contrast_mul_step_nonpos (β η C : ℝ) (hβ : 0 ≤ β) (hη : 0 ≤ η) :
    (-β * C) * (η * C) ≤ 0 := by
  have h := mul_nonneg (mul_nonneg hβ hη) (mul_self_nonneg C)
  nlinarith [h]

/-- Strict scalar sign lemma: `(−β·C)·(η·C) < 0` for `β, η > 0` and `C ≠ 0`. -/
theorem contrast_mul_step_neg (β η C : ℝ) (hβ : 0 < β) (hη : 0 < η) (hC : C ≠ 0) :
    (-β * C) * (η * C) < 0 := by
  have h := mul_pos (mul_pos hβ hη) (mul_self_pos.mpr hC)
  nlinarith [h]

/-- **(c) Descent.** For `β ≥ 0`, `η ≥ 0`, along the ray `K₀ + t·Δ` with the contrast step
`Δ = η·C`, `C = ∑ᵥ q v·⟨u'⟩_clamped(v) − ⟨u'⟩_free`, the KL has derivative
`(−β·C)·(η·C) ≤ 0` at `t = 0`: the contrast step is a (first-order) descent direction.
HONEST NOTE: the sign conjunct is elementary algebra (`−βη·C² ≤ 0`); all of the content is in the
`HasDerivAt` conjunct, i.e. in the main theorem plus the chain rule along the ray. -/
theorem contrastStep_descent [Nonempty V] [Nonempty H] (β η : ℝ) (hβ : 0 ≤ β) (hη : 0 ≤ η)
    (u : ℝ → V × H → ℝ) (u' : V × H → ℝ) (K₀ : ℝ)
    (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun t => klToMarginal β (u (K₀ + t * (η * coherenceContrast β (u K₀) q u'))) q)
        ((-β * coherenceContrast β (u K₀) q u') * (η * coherenceContrast β (u K₀) q u')) 0
      ∧ (-β * coherenceContrast β (u K₀) q u') * (η * coherenceContrast β (u K₀) q u') ≤ 0 := by
  set C := coherenceContrast β (u K₀) q u'
  refine ⟨?_, contrast_mul_step_nonpos β η C hβ hη⟩
  have hK : HasDerivAt (fun K => klToMarginal β (u K) q) (-β * C) (K₀ + 0 * (η * C)) := by
    rw [zero_mul, add_zero]
    exact klToMarginal_hasDerivAt β u u' K₀ hu q hq
  have hg : HasDerivAt (fun t : ℝ => K₀ + t * (η * C)) (η * C) 0 :=
    (hasDerivAt_mul_const (η * C)).const_add K₀
  exact hK.comp (0 : ℝ) hg

/-- **(c) Descent, bond form.** For the bond energy `u K x = K·c x + r x`, the step
`Δ = η·(clamped coherence − free coherence)` satisfies `derivative·Δ ≤ 0` (β, η ≥ 0), and the KL
along the ray `K₀ + t·Δ` has exactly that derivative at `t = 0`. -/
theorem bond_contrastStep_descent [Nonempty V] [Nonempty H] (β η : ℝ) (hβ : 0 ≤ β)
    (hη : 0 ≤ η) (c r : V × H → ℝ) (K₀ : ℝ) (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun t => klToMarginal β (fun x =>
        (K₀ + t * (η * (clampedCoherence β (fun x => K₀ * c x + r x) q c
          - freeCoherence β (fun x => K₀ * c x + r x) c))) * c x + r x) q)
      ((-β * (clampedCoherence β (fun x => K₀ * c x + r x) q c
          - freeCoherence β (fun x => K₀ * c x + r x) c))
        * (η * (clampedCoherence β (fun x => K₀ * c x + r x) q c
          - freeCoherence β (fun x => K₀ * c x + r x) c))) 0
    ∧ (-β * (clampedCoherence β (fun x => K₀ * c x + r x) q c
          - freeCoherence β (fun x => K₀ * c x + r x) c))
        * (η * (clampedCoherence β (fun x => K₀ * c x + r x) q c
          - freeCoherence β (fun x => K₀ * c x + r x) c)) ≤ 0 :=
  contrastStep_descent β η hβ hη (fun K x => K * c x + r x) c K₀
    (fun x => (hasDerivAt_mul_const (c x)).add_const (r x)) q hq

/-- **(c) Strict descent — scalar sign part.** If `β > 0`, `η > 0` and the contrast `C` is
nonzero, the number `(−β·C)·(η·C)` is strictly negative. This statement contains NO derivative:
it is the sign lemma only. The derivative statement it is meant to pair with is
`contrastStep_descent`; the bundled form (derivative AND strict sign) is
`contrastStep_strict_descent_hasDerivAt` below. -/
theorem contrastStep_strict_descent (β η : ℝ) (hβ : 0 < β) (hη : 0 < η) [Nonempty V]
    [Nonempty H] (u : ℝ → V × H → ℝ) (u' : V × H → ℝ) (K₀ : ℝ) (q : V → ℝ)
    (hC : coherenceContrast β (u K₀) q u' ≠ 0) :
    (-β * coherenceContrast β (u K₀) q u') * (η * coherenceContrast β (u K₀) q u') < 0 :=
  contrast_mul_step_neg β η _ hβ hη hC

/-- **(c) Strict descent, bundled (referee addition).** For `β, η > 0` and a nonzero contrast,
the KL along the contrast-step ray `K₀ + t·η·C` HAS derivative `(−β·C)·(η·C)` at `t = 0`, and
that derivative is strictly negative. -/
theorem contrastStep_strict_descent_hasDerivAt [Nonempty V] [Nonempty H] (β η : ℝ) (hβ : 0 < β)
    (hη : 0 < η) (u : ℝ → V × H → ℝ) (u' : V × H → ℝ) (K₀ : ℝ)
    (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) (q : V → ℝ) (hq : ∑ v, q v = 1)
    (hC : coherenceContrast β (u K₀) q u' ≠ 0) :
    HasDerivAt (fun t => klToMarginal β (u (K₀ + t * (η * coherenceContrast β (u K₀) q u'))) q)
        ((-β * coherenceContrast β (u K₀) q u') * (η * coherenceContrast β (u K₀) q u')) 0
      ∧ (-β * coherenceContrast β (u K₀) q u') * (η * coherenceContrast β (u K₀) q u') < 0 :=
  ⟨(contrastStep_descent β η hβ.le hη.le u u' K₀ hu q hq).1,
    contrast_mul_step_neg β η _ hβ hη hC⟩

/-- **Fixed points = stationary points (referee addition).** For `β, η > 0` the slope of the KL
along the contrast step vanishes iff the contrast vanishes. (This is the claim the original
`contrastStep_strict_descent` docstring made in words; it is now proved.) -/
theorem contrast_mul_step_eq_zero_iff (β η C : ℝ) (hβ : 0 < β) (hη : 0 < η) :
    (-β * C) * (η * C) = 0 ↔ C = 0 := by
  constructor
  · intro h
    by_contra hC
    exact (contrast_mul_step_neg β η C hβ hη hC).ne h
  · intro h
    rw [h]
    ring

/-- **(c) Descent with weight decay (the full A1 rule, one coupling).** The update
`Δ = η·(C − λ·K₀)` is a descent direction of the regularized objective
`KL(q ‖ p_K) + (β·λ/2)·K²`: its derivative along the ray at `t = 0` is
`(−β·(C − λK₀))·(η·(C − λK₀)) ≤ 0` for `β, η ≥ 0` (any `λ`). -/
theorem contrastStep_decay_descent [Nonempty V] [Nonempty H] (β η lam : ℝ) (hβ : 0 ≤ β)
    (hη : 0 ≤ η) (u : ℝ → V × H → ℝ) (u' : V × H → ℝ) (K₀ : ℝ)
    (hu : ∀ x, HasDerivAt (fun K => u K x) (u' x) K₀) (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun t =>
        klToMarginal β (u (K₀ + t * (η * (coherenceContrast β (u K₀) q u' - lam * K₀)))) q
          + β * lam / 2 * ((K₀ + t * (η * (coherenceContrast β (u K₀) q u' - lam * K₀)))
            * (K₀ + t * (η * (coherenceContrast β (u K₀) q u' - lam * K₀)))))
        ((-β * (coherenceContrast β (u K₀) q u' - lam * K₀))
          * (η * (coherenceContrast β (u K₀) q u' - lam * K₀))) 0
      ∧ (-β * (coherenceContrast β (u K₀) q u' - lam * K₀))
          * (η * (coherenceContrast β (u K₀) q u' - lam * K₀)) ≤ 0 := by
  set C := coherenceContrast β (u K₀) q u' with hC
  set D := η * (C - lam * K₀) with hD
  refine ⟨?_, contrast_mul_step_nonpos β η (C - lam * K₀) hβ hη⟩
  have hsq : HasDerivAt (fun K : ℝ => β * lam / 2 * (K * K))
      (β * lam / 2 * (1 * K₀ + K₀ * 1)) K₀ :=
    ((hasDerivAt_id' K₀).mul (hasDerivAt_id' K₀)).const_mul (β * lam / 2)
  have hobj : HasDerivAt (fun K => klToMarginal β (u K) q + β * lam / 2 * (K * K))
      (-β * (C - lam * K₀)) (K₀ + 0 * D) := by
    rw [zero_mul, add_zero]
    refine ((klToMarginal_hasDerivAt β u u' K₀ hu q hq).add hsq).congr_deriv ?_
    rw [hC]
    simp only [coherenceContrast, clampedCoherence, freeCoherence]
    ring
  have hg : HasDerivAt (fun t : ℝ => K₀ + t * D) D 0 :=
    (hasDerivAt_mul_const D).const_add K₀
  exact hobj.comp (0 : ℝ) hg

/-! ### 7. The simultaneous all-edge A1 rule (Kuramoto; directional derivative) -/

section KuramotoAllEdges

variable {ι E : Type*} [Fintype E]

/-- Linearity of the Gibbs mean in the observable (finite linear combinations). -/
theorem gibbsMeanOf_linComb {S : Type*} [Fintype S] (β : ℝ) (w : S → ℝ) (d : E → ℝ)
    (c : E → S → ℝ) :
    gibbsMeanOf β w (fun x => ∑ e, d e * c e x) = ∑ e, d e * gibbsMeanOf β w (c e) := by
  simp only [gibbsMeanOf]
  have hnum : (∑ x, (∑ e, d e * c e x) * Real.exp (β * w x))
      = ∑ e, d e * ∑ x, c e x * Real.exp (β * w x) := by
    simp_rw [Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun e _ => Finset.sum_congr rfl fun x _ => by ring
  rw [hnum, Finset.sum_div]
  exact Finset.sum_congr rfl fun e _ => by ring

/-- Linearity of the coherence contrast in the observable. -/
theorem coherenceContrast_linComb (β : ℝ) (w : V × H → ℝ) (q : V → ℝ) (d : E → ℝ)
    (c : E → V × H → ℝ) :
    coherenceContrast β w q (fun x => ∑ e, d e * c e x)
      = ∑ e, d e * coherenceContrast β w q (c e) := by
  have hcl : ∀ v, clampedMean β w (fun x => ∑ e, d e * c e x) v
      = ∑ e, d e * clampedMean β w (c e) v := fun v =>
    gibbsMeanOf_linComb β (fun h => w (v, h)) d (fun e h => c e (v, h))
  unfold coherenceContrast clampedCoherence freeCoherence
  rw [gibbsMeanOf_linComb]
  simp only [hcl, Finset.mul_sum]
  rw [Finset.sum_comm, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [mul_sub, Finset.mul_sum]
  congr 1
  exact Finset.sum_congr rfl fun v _ => by ring

omit [Fintype V] [Fintype H] in
/-- Directional derivative of the Kuramoto negative energy along a coupling direction `d`. -/
theorem kuramotoNegEnergy_directional (phase : V × H → ι → ℝ) (src dst : E → ι)
    (rest : V × H → ℝ) (κ d : E → ℝ) (t₀ : ℝ) (x : V × H) :
    HasDerivAt (fun t => kuramotoNegEnergy phase src dst rest (fun e => κ e + t * d e) x)
      (∑ e, d e * bondCoherence phase (src e) (dst e) x) t₀ :=
  (HasDerivAt.fun_sum (u := Finset.univ)
    (A := fun e t => (κ e + t * d e) * bondCoherence phase (src e) (dst e) x)
    (fun e _ => ((hasDerivAt_mul_const (d e)).const_add (κ e)).mul_const _)).add_const (rest x)

/-- The coherence contrast of edge `e` at couplings `κ`:
`Cₑ = ⟨cos Δφₑ⟩_clamped − ⟨cos Δφₑ⟩_free`. -/
noncomputable def edgeContrast (β : ℝ) (phase : V × H → ι → ℝ) (src dst : E → ι)
    (rest : V × H → ℝ) (κ : E → ℝ) (q : V → ℝ) (e : E) : ℝ :=
  coherenceContrast β (kuramotoNegEnergy phase src dst rest κ) q
    (bondCoherence phase (src e) (dst e))

/-- The A1 treatment rule with weight decay, all edges at once: `Δκₑ = η·(Cₑ − λ·κₑ)`. -/
noncomputable def contrastRuleStep (β η lam : ℝ) (phase : V × H → ι → ℝ) (src dst : E → ι)
    (rest : V × H → ℝ) (κ : E → ℝ) (q : V → ℝ) (e : E) : ℝ :=
  η * (edgeContrast β phase src dst rest κ q e - lam * κ e)

/-- Regularized objective at couplings `κ'`: `KL(q ‖ p_{κ'}) + (β·λ/2)·∑ₑ κ'ₑ²`. -/
noncomputable def regularizedKL (β lam : ℝ) (phase : V × H → ι → ℝ) (src dst : E → ι)
    (rest : V × H → ℝ) (q : V → ℝ) (κ' : E → ℝ) : ℝ :=
  klToMarginal β (kuramotoNegEnergy phase src dst rest κ') q + β * lam / 2 * ∑ e, κ' e * κ' e

/-- Directional derivative of the regularized KL along ANY coupling direction `d`:
`∑ₑ dₑ·(−β·(Cₑ − λκₑ))` — the contrast (minus decay) is, edge by edge, `−β⁻¹×` the gradient. -/
theorem regularizedKL_directional [Nonempty V] [Nonempty H] (β lam : ℝ)
    (phase : V × H → ι → ℝ) (src dst : E → ι) (rest : V × H → ℝ) (κ d : E → ℝ)
    (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun t => regularizedKL β lam phase src dst rest q (fun e => κ e + t * d e))
      (∑ e, d e * (-β * (edgeContrast β phase src dst rest κ q e - lam * κ e))) 0 := by
  have hKL := klToMarginal_hasDerivAt_contrast β
    (fun t => kuramotoNegEnergy phase src dst rest (fun e => κ e + t * d e))
    (fun x => ∑ e, d e * bondCoherence phase (src e) (dst e) x) 0
    (fun x => kuramotoNegEnergy_directional phase src dst rest κ d 0 x) q hq
  have hw : kuramotoNegEnergy phase src dst rest (fun e => κ e + (0:ℝ) * d e)
      = kuramotoNegEnergy phase src dst rest κ := by
    congr 1
    funext e
    ring
  rw [hw, coherenceContrast_linComb] at hKL
  have hreg : HasDerivAt (fun t : ℝ => β * lam / 2 * ∑ e, (κ e + t * d e) * (κ e + t * d e))
      (β * lam / 2 * ∑ e, (d e * (κ e + 0 * d e) + (κ e + 0 * d e) * d e)) 0 :=
    (HasDerivAt.fun_sum (u := Finset.univ)
      (A := fun e t => (κ e + t * d e) * (κ e + t * d e))
      (fun e _ => ((hasDerivAt_mul_const (d e)).const_add (κ e)).mul
        ((hasDerivAt_mul_const (d e)).const_add (κ e)))).const_mul (β * lam / 2)
  refine (hKL.add hreg).congr_deriv ?_
  simp only [edgeContrast, zero_mul, add_zero]
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun e _ => by ring

/-- **(c) The simultaneous all-edge A1 rule is a descent direction.** For the Kuramoto negative
energy, move ALL edge couplings at once by the treatment rule `Δκₑ = η·(Cₑ − λ·κₑ)`
(`Cₑ` = the edge's coherence contrast at `κ`). Along the ray `κ + t·Δκ` the regularized
objective `KL(q ‖ p_κ) + (β·λ/2)·∑ₑ κₑ²` has derivative `−β·η·∑ₑ (Cₑ − λκₑ)² ≤ 0` at `t = 0`
(for `β, η ≥ 0`). First order only: nothing here bounds a finite step. -/
theorem kuramoto_contrastRule_descent [Nonempty V] [Nonempty H] (β η lam : ℝ) (hβ : 0 ≤ β)
    (hη : 0 ≤ η) (phase : V × H → ι → ℝ) (src dst : E → ι) (rest : V × H → ℝ) (κ : E → ℝ)
    (q : V → ℝ) (hq : ∑ v, q v = 1) :
    HasDerivAt (fun t => regularizedKL β lam phase src dst rest q
        (fun e => κ e + t * contrastRuleStep β η lam phase src dst rest κ q e))
      (-(β * η) * ∑ e, (edgeContrast β phase src dst rest κ q e - lam * κ e) ^ 2) 0
    ∧ -(β * η) * ∑ e, (edgeContrast β phase src dst rest κ q e - lam * κ e) ^ 2 ≤ 0 := by
  refine ⟨(regularizedKL_directional β lam phase src dst rest κ
      (contrastRuleStep β η lam phase src dst rest κ q) q hq).congr_deriv ?_, ?_⟩
  · rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun e _ => by unfold contrastRuleStep; ring
  · have hs : 0 ≤ ∑ e, (edgeContrast β phase src dst rest κ q e - lam * κ e) ^ 2 :=
      Finset.sum_nonneg fun e _ => sq_nonneg _
    have hbe : 0 ≤ β * η := mul_nonneg hβ hη
    nlinarith [mul_nonneg hbe hs]

/-- **(c) Strict all-edge descent — scalar sign part.** If `β > 0`, `η > 0` and some edge has
`Cₑ ≠ λ·κₑ`, the number `−βη·∑ₑ (Cₑ − λκₑ)²` is strictly negative. This statement contains NO
derivative; that it IS the directional derivative of the regularized KL along the A1 update is
`kuramoto_contrastRule_descent`. The bundled form is
`kuramoto_contrastRule_strict_descent_hasDerivAt` below. -/
theorem kuramoto_contrastRule_strict_descent (β η lam : ℝ) (hβ : 0 < β) (hη : 0 < η)
    [Nonempty V] [Nonempty H] (phase : V × H → ι → ℝ) (src dst : E → ι)
    (rest : V × H → ℝ) (κ : E → ℝ) (q : V → ℝ)
    (hne : ∃ e, edgeContrast β phase src dst rest κ q e - lam * κ e ≠ 0) :
    -(β * η) * ∑ e, (edgeContrast β phase src dst rest κ q e - lam * κ e) ^ 2 < 0 := by
  obtain ⟨e₁, he₁⟩ := hne
  have hs : 0 < ∑ e, (edgeContrast β phase src dst rest κ q e - lam * κ e) ^ 2 :=
    Finset.sum_pos' (fun e _ => sq_nonneg _) ⟨e₁, Finset.mem_univ e₁,
      lt_of_le_of_ne (sq_nonneg _) (Ne.symm (pow_ne_zero 2 he₁))⟩
  have hbe : 0 < β * η := mul_pos hβ hη
  nlinarith [mul_pos hbe hs]

/-- **(c) Strict all-edge descent, bundled (referee addition).** For `β, η > 0` and some edge
with `Cₑ ≠ λ·κₑ`, the regularized KL along the simultaneous A1 update ray `κ + t·Δκ` HAS
derivative `−βη·∑ₑ (Cₑ − λκₑ)²` at `t = 0`, and that derivative is strictly negative. -/
theorem kuramoto_contrastRule_strict_descent_hasDerivAt [Nonempty V] [Nonempty H] (β η lam : ℝ)
    (hβ : 0 < β) (hη : 0 < η) (phase : V × H → ι → ℝ) (src dst : E → ι) (rest : V × H → ℝ)
    (κ : E → ℝ) (q : V → ℝ) (hq : ∑ v, q v = 1)
    (hne : ∃ e, edgeContrast β phase src dst rest κ q e - lam * κ e ≠ 0) :
    HasDerivAt (fun t => regularizedKL β lam phase src dst rest q
        (fun e => κ e + t * contrastRuleStep β η lam phase src dst rest κ q e))
      (-(β * η) * ∑ e, (edgeContrast β phase src dst rest κ q e - lam * κ e) ^ 2) 0
    ∧ -(β * η) * ∑ e, (edgeContrast β phase src dst rest κ q e - lam * κ e) ^ 2 < 0 :=
  ⟨(kuramoto_contrastRule_descent β η lam hβ.le hη.le phase src dst rest κ q hq).1,
    kuramoto_contrastRule_strict_descent β η lam hβ hη phase src dst rest κ q hne⟩

end KuramotoAllEdges

end VisibleHidden

/-! ### Node records (CANDIDATE — scratchpad file, uncredited, not registered) -/

/-- F1 main theorem. -/
def node_crossEntropy_hasDerivAt : NodeMeta :=
  { decl := ``crossEntropy_hasDerivAt, rung := 0, kind := .proven,
    title := "CANDIDATE F1 (uncredited): d/dK[−∑q log p_K(v)] = −β(∑q⟨∂_K u⟩_clamped − ⟨∂_K u⟩_free) — coherence contrast = exact cross-entropy gradient, finite visible×hidden spaces, clamp = exact conditioning",
    paper := "scratchpad/design/NEGENTROPY_LOOP_DESIGN_DRAFT.md §8 F1; Ackley–Hinton–Sejnowski 1985; Zemel–Williams–Mozer 1992/1995 (directional units)" }

/-- (a) KL form, library relative entropy. -/
def node_relativeEntropy_modelMarginal : NodeMeta :=
  { decl := ``relativeEntropy_modelMarginal_hasDerivAt, rung := 0, kind := .proven,
    title := "CANDIDATE F1(a) (uncredited): same derivative for StrictProbabilityDistribution.relativeEntropy q (modelMarginal β (u K))",
    paper := "scratchpad/design/NEGENTROPY_LOOP_DESIGN_DRAFT.md §8 F1" }

/-- (a) Excess-free-energy form. -/
def node_excessFreeEnergy : NodeMeta :=
  { decl := ``excessFreeEnergy_hasDerivAt, rung := 0, kind := .proven,
    title := "CANDIDATE F1(a') (uncredited): d/dK (F[q] − F_eq) in the visible free-energy landscape = −(clamped − free), via freeEnergy_sub_equilibrium_eq_relativeEntropy (β ≠ 0)",
    paper := "scratchpad/design/NEGENTROPY_LOOP_DESIGN_DRAFT.md §2, §8; FiniteNonequilibriumFreeEnergy.lean" }

/-- (b) Kuramoto single-edge instance on the phase grid. -/
def node_kuramotoGrid_bond_contrast : NodeMeta :=
  { decl := ``kuramotoGrid_bond_contrast_hasDerivAt, rung := 0, kind := .proven,
    title := "CANDIDATE F1(b) (uncredited): on the finite phase grid, ∂_{κ_e} KL = −β(⟨cos Δφ_e⟩_clamped − ⟨cos Δφ_e⟩_free)",
    paper := "scratchpad/design/contrast_check.py (numerical companion)" }

/-- (c) All-edge A1 rule with decay is a descent direction. -/
def node_kuramoto_contrastRule_descent : NodeMeta :=
  { decl := ``kuramoto_contrastRule_descent, rung := 0, kind := .proven,
    title := "CANDIDATE F1(c) (uncredited): the simultaneous A1 update Δκ_e = η(C_e − λκ_e) has directional derivative −βη∑(C_e − λκ_e)² ≤ 0 on KL + (βλ/2)∑κ² — first order only",
    paper := "scratchpad/design/NEGENTROPY_LOOP_DESIGN_DRAFT.md §2 (rule A1)" }

/-! ### Non-vacuity witnesses (referee addition)

The hypotheses of the grid corollary are dischargeable at a concrete instance with the exact
shape of `contrast_check.py` (G = 64, 2 visible + 1 hidden oscillator, edges v1v2 / v1h / v2h,
`rest ≡ 0`, β = 13/10), with uniform data weights. -/

/-- Uniform data weights on a nonempty finite type sum to one (discharges `hq`). -/
theorem uniform_sum_eq_one {S : Type*} [Fintype S] [Nonempty S] :
    ∑ _s : S, (1 / (Fintype.card S : ℝ)) = 1 := by
  have h : (Fintype.card S : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  exact mul_one_div_cancel h

example (κ : Fin 3 → ℝ) (e₀ : Fin 3) :=
  kuramotoGrid_bond_contrast_hasDerivAt 64 2 1 (13 / 10 : ℝ)
    (![Sum.inl 0, Sum.inl 0, Sum.inl 1] : Fin 3 → Fin 2 ⊕ Fin 1)
    (![Sum.inl 1, Sum.inr 0, Sum.inr 0] : Fin 3 → Fin 2 ⊕ Fin 1)
    (fun _ => 0) κ e₀ (fun _ => 1 / (Fintype.card (Fin 2 → Fin 64) : ℝ)) uniform_sum_eq_one

end CoherenceContrastKL
end Foundation.Rung0

/-! ### Axiom audit (every theorem in the file; referee extended from 17 to all) -/
#print axioms Foundation.Rung0.CoherenceContrastKL.logPartition_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.logPartition_hasDerivAt_via_hellmannFeynman
#print axioms Foundation.Rung0.CoherenceContrastKL.clampedMean_eq_gibbsMeanOf
#print axioms Foundation.Rung0.CoherenceContrastKL.jointZ_eq_gibbsZ
#print axioms Foundation.Rung0.CoherenceContrastKL.jointZ_eq_sum_clampedZ
#print axioms Foundation.Rung0.CoherenceContrastKL.clampedZ_pos
#print axioms Foundation.Rung0.CoherenceContrastKL.jointZ_pos
#print axioms Foundation.Rung0.CoherenceContrastKL.log_modelMarginal
#print axioms Foundation.Rung0.CoherenceContrastKL.logClampedZ_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.logJointZ_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.logMarginal_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.crossEntropy_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.crossEntropy_hasDerivAt_contrast
#print axioms Foundation.Rung0.CoherenceContrastKL.klToMarginal_eq
#print axioms Foundation.Rung0.CoherenceContrastKL.klToMarginal_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.klToMarginal_hasDerivAt_contrast
#print axioms Foundation.Rung0.CoherenceContrastKL.relativeEntropy_modelMarginal_eq
#print axioms Foundation.Rung0.CoherenceContrastKL.relativeEntropy_modelMarginal_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.gibbsEquilibrium_visibleFreeEnergy_probability
#print axioms Foundation.Rung0.CoherenceContrastKL.thermodynamicNegentropy_visible_eq
#print axioms Foundation.Rung0.CoherenceContrastKL.excessFreeEnergy_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.bond_contrast_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.kuramotoNegEnergy_update
#print axioms Foundation.Rung0.CoherenceContrastKL.kuramoto_bond_contrast_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.kuramotoGrid_bond_contrast_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.contrast_mul_step_nonpos
#print axioms Foundation.Rung0.CoherenceContrastKL.contrast_mul_step_neg
#print axioms Foundation.Rung0.CoherenceContrastKL.contrastStep_descent
#print axioms Foundation.Rung0.CoherenceContrastKL.bond_contrastStep_descent
#print axioms Foundation.Rung0.CoherenceContrastKL.contrastStep_strict_descent
#print axioms Foundation.Rung0.CoherenceContrastKL.contrastStep_strict_descent_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.contrast_mul_step_eq_zero_iff
#print axioms Foundation.Rung0.CoherenceContrastKL.contrastStep_decay_descent
#print axioms Foundation.Rung0.CoherenceContrastKL.gibbsMeanOf_linComb
#print axioms Foundation.Rung0.CoherenceContrastKL.coherenceContrast_linComb
#print axioms Foundation.Rung0.CoherenceContrastKL.kuramotoNegEnergy_directional
#print axioms Foundation.Rung0.CoherenceContrastKL.regularizedKL_directional
#print axioms Foundation.Rung0.CoherenceContrastKL.kuramoto_contrastRule_descent
#print axioms Foundation.Rung0.CoherenceContrastKL.kuramoto_contrastRule_strict_descent
#print axioms Foundation.Rung0.CoherenceContrastKL.kuramoto_contrastRule_strict_descent_hasDerivAt
#print axioms Foundation.Rung0.CoherenceContrastKL.uniform_sum_eq_one
