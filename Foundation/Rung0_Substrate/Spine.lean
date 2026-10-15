/-
Rung 0 (substrate) — THE SPINE: the substrate laws stated over the two Primitives, with ROOTING LEMMAS.

`Primitives` defines the carriers: an `Oscillator` (a phase on S¹ = `Real.Angle`, an amplitude a ≥ 0) and a `Coupling`
K ≥ 0. The spine (`docs/COHERENCE_FIRST_FOUNDATION.md` §3) states what coupling DOES. These laws are modelling
choices, so they are DEFINITIONS here, not Lean axioms (decision 2026-10-14: no new axioms, no inconsistency risk).
The claim that a physical substrate obeys them is empirical and is flagged as such wherever it is used.

Most of the tree proves things about its own representations: real phase vectors, real coupling matrices, unit
amplitudes, a bond graph. A ROOTING LEMMA proves that such an object EQUALS a spine object specialized. Once rooted,
a theorem about the representation is a theorem about the spine law.

THE LAWS (definitions) AND THEIR ROOTS (kernel-checked; Mathlib + the existing tree):
* A_H, coupling energy `energy K s = −Σ_{ij} K_ij a_i a_j cos(φ_i − φ_j)`.
  - `energy_unit_eq_kuramoto`: at unit amplitude it IS `kuramotoEnergy` (Kuramoto.lean), the object of the
    gradient-flow, LaSalle and bounded-below theorems.
* A_φ, phase flow `phaseDrift K s k = −Σ_j (K_kj + K_jk) a_k a_j sin(φ_k − φ_j)`: gradient descent on A_H, with the
  exact a_i a_j product (spine erratum 2026-07-03).
  - `phaseDrift_unit_eq_neg_kuramotoGrad`: at unit amplitude it IS `−kuramotoGrad` (the gradient field proven in
    `kuramoto_hasGradientAt`), so A_φ is rooted as the gradient flow of A_H.
* A_φ AS THE CANON WRITES IT, `canonPhaseFlow K ω d s i = ω_i + Σ_j K_ij a_i a_j sin(φ_j − φ_i) + d_i`, with a
  possibly non-symmetric K.
  - `canonPhaseFlow_unit_eq_direct`: at unit amplitude (ω = d = 0) it IS `directPhaseComponent`, the directed
    phase field of NonreciprocalFlow.lean.
  - `canonPhaseFlow_symm_eq_half_phaseDrift`: for symmetric K it is half the gradient flow `phaseDrift` (the
    double-sum factor 2).
* A_K, plastic coupling (the CLR) `clr η λ Δφ K = η [R₀(K) cos Δφ − 2λK]`.
  - `clr_eq_clrDrift`: it IS `clrDrift η (1/λ) (cos Δφ) K` (CLR.lean).
  - `clr_is_gradient`: through `clrDrift_eq_neg_grad_vonMisesPotential`, its bulk channel is the gradient flow of
    the von Mises potential.
* A_a, amplitude reinforcement: two forms.
  - The ORIGINAL law `ȧ_i = γ (r_i ā − a_i)`. `original_A_a_mean_drift`: its mean drift is exactly γ ā (⟨r⟩ − 1).
    `original_A_a_collapses`: with local coherences r_i ≤ 1 that drift is ≤ 0, so the mean amplitude cannot grow.
    This is the documented collapse (spine status note 2026-07-03), now kernel-checked.
  - The LICENSED law `ȧ = γ (r − a)` (Fisher form; the engine's law), defined as `ampDrift`. `ampDrift_fixed_point`:
    a = r is its unique fixed point.
* A_bound, finite capacity `withinCapacity E s ↔ Σ a_i² ≤ E` (a predicate).

NOT FORMALIZED (honest):
- Axiom G (multiplicity through self-interference). Its graph-half is Conjecture S, OPEN, with its local form refuted
  (spine §5). It has no definition here.
- The local coherence r_i is an input in [0, 1] to A_a; its definition from the field is not stated here.
- Noise, drive and intrinsic frequencies in A_φ (ω_i + d_i + ξ_i) are omitted; this is the deterministic gradient
  part only.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.NonreciprocalFlow
import Foundation.Rung0_Substrate.CLR

namespace Foundation.Rung0.Spine

open Foundation.Rung0 Foundation.Meta

variable {n : ℕ}

/-- A multiplicity θ = (φ⃗, a⃗): one oscillator per site. -/
abbrev State (n : ℕ) := Fin n → Oscillator

/-- The coupling as real numbers. -/
def Kr (K : Coupling (Fin n)) : Fin n → Fin n → ℝ := fun i j => (K i j : ℝ)

/-! ## A_H — coupling energy -/

/-- **A_H.** `H(θ) = −Σ_{ij} K_ij a_i a_j cos(φ_i − φ_j)`. -/
noncomputable def energy (K : Coupling (Fin n)) (s : State n) : ℝ :=
  - ∑ i, ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.cos ((s i).phase - (s j).phase)

/-- Real phases at unit amplitude, as a spine state. -/
noncomputable def unitState (φ : Fin n → ℝ) : State n := fun i => ⟨(φ i : Real.Angle), 1⟩

/-- **ROOTING A_H.** At unit amplitude the spine energy IS `kuramotoEnergy`. -/
theorem energy_unit_eq_kuramoto (K : Coupling (Fin n)) (φ : EuclideanSpace ℝ (Fin n)) :
    energy K (unitState (fun i => φ i)) = kuramotoEnergy (Kr K) φ := by
  unfold energy kuramotoEnergy unitState
  congr 1
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
  rw [← Real.Angle.coe_sub, Real.Angle.cos_coe]
  simp

/-! ## A_φ — phase flow -/

/-- **A_φ.** The deterministic phase flow: gradient descent on A_H with the exact `a_i a_j` product. -/
noncomputable def phaseDrift (K : Coupling (Fin n)) (s : State n) (k : Fin n) : ℝ :=
  - ∑ j, (Kr K k j + Kr K j k) * ((s k).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.sin ((s k).phase - (s j).phase)

/-- **ROOTING A_φ.** At unit amplitude the spine phase flow IS `−kuramotoGrad`, the gradient of the energy (proven
in `kuramoto_hasGradientAt`). -/
theorem phaseDrift_unit_eq_neg_kuramotoGrad (K : Coupling (Fin n)) (φ : EuclideanSpace ℝ (Fin n)) (k : Fin n) :
    phaseDrift K (unitState (fun i => φ i)) k = -(kuramotoGrad (Kr K) φ k) := by
  rw [kuramotoGrad_apply_eq_direct_pair_sum]
  unfold phaseDrift unitState
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← Real.Angle.coe_sub, Real.Angle.sin_coe]
  simp

/-- A_φ is the gradient flow of A_H (unit amplitude): the energy has gradient `−phaseDrift`. -/
theorem phaseDrift_is_gradient_flow (K : Coupling (Fin n)) (φ : EuclideanSpace ℝ (Fin n)) :
    HasGradientAt (kuramotoEnergy (Kr K)) (kuramotoGrad (Kr K) φ) φ :=
  kuramoto_hasGradientAt (Kr K) φ

/-- **A_φ AS THE CANON WRITES IT** (COHERENCE_FIRST_FOUNDATION §3):
`φ̇_i = ω_i + Σ_j K_ij a_i a_j sin(φ_j − φ_i) + d_i (+ ξ_i)`, with the intrinsic frequency `ω` and the drive `d` as
inputs. The noise `ξ_i` is not stated here. `K` need not be symmetric: the directed (nonreciprocal) part is part of
the law. -/
noncomputable def canonPhaseFlow (K : Coupling (Fin n)) (ω d : Fin n → ℝ) (s : State n) (i : Fin n) : ℝ :=
  ω i + ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.sin ((s j).phase - (s i).phase) + d i

/-- **ROOTING THE DIRECTED FLOW.** At unit amplitude, with no intrinsic frequency or drive, canon A_φ IS
`directPhaseComponent` (NonreciprocalFlow.lean), the directly postulated directed phase field. -/
theorem canonPhaseFlow_unit_eq_direct (K : Coupling (Fin n)) (φ : EuclideanSpace ℝ (Fin n)) (i : Fin n) :
    canonPhaseFlow K 0 0 (unitState (fun i => φ i)) i = directPhaseComponent (Kr K) i φ := by
  unfold canonPhaseFlow unitState directPhaseComponent
  simp only [Pi.zero_apply, zero_add, add_zero, NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.sin_coe]

/-- For a SYMMETRIC coupling, canon A_φ (no ω, no d) is half the gradient flow `phaseDrift`: the gradient of the
double-sum A_H counts each bond twice. This is the factor-2 convention `K_Lean = K_runtime/2` of
`EngineRuntimeBridge`. -/
theorem canonPhaseFlow_symm_eq_half_phaseDrift (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i)
    (s : State n) (i : Fin n) :
    canonPhaseFlow K 0 0 s i = phaseDrift K s i / 2 := by
  unfold canonPhaseFlow phaseDrift Kr
  simp only [Pi.zero_apply, zero_add, add_zero]
  rw [neg_div, Finset.sum_div, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [hK j i, show (s j).phase - (s i).phase = -((s i).phase - (s j).phase) by abel, Real.Angle.sin_neg]
  ring

/-! ## A_K — plastic coupling (the CLR) -/

/-- **A_K.** `K̇ = η [R₀(K) cos Δφ − 2λK]`. -/
noncomputable def clr (η lam Δφ K : ℝ) : ℝ := η * (Bessel.R0 K * Real.cos Δφ - 2 * lam * K)

/-- **ROOTING A_K.** The spine CLR IS `clrDrift` with coupling cost `r = 1/λ` and alignment `c = cos Δφ`. -/
theorem clr_eq_clrDrift (η lam Δφ K : ℝ) :
    clr η lam Δφ K = clrDrift η (1 / lam) (Real.cos Δφ) K := by
  unfold clr clrDrift
  field_simp

/-- A_K's bulk channel is a gradient flow: the drift is `−∇_K` of the von Mises potential. -/
theorem clr_is_gradient (η lam Δφ K : ℝ) :
    HasDerivAt (vonMisesPotential η (1 / lam) (Real.cos Δφ)) (-(clr η lam Δφ K)) K := by
  rw [clr_eq_clrDrift η lam Δφ K]
  exact clrDrift_eq_neg_grad_vonMisesPotential η (1 / lam) (Real.cos Δφ) K

/-! ## A_a — amplitude reinforcement -/

/-- The ORIGINAL A_a: `ȧ_i = γ (r_i ā − a_i)` with ā the mean amplitude and r_i the local coherence. -/
noncomputable def originalAmpDrift (γ : ℝ) (r a : Fin n → ℝ) (i : Fin n) : ℝ :=
  γ * (r i * ((∑ j, a j) / n) - a i)

/-- The mean drift of the original A_a is exactly `γ ā (⟨r⟩ − 1)`. -/
theorem original_A_a_mean_drift (hn : 0 < n) (γ : ℝ) (r a : Fin n → ℝ) :
    (∑ i, originalAmpDrift γ r a i) / n = γ * ((∑ j, a j) / n) * ((∑ i, r i) / n - 1) := by
  have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  unfold originalAmpDrift
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, ← Finset.sum_mul]
  field_simp

/-- **THE COLLAPSE.** With local coherences `r_i ≤ 1`, nonnegative amplitudes and `γ ≥ 0`, the original A_a can only
lower the mean amplitude (no heterogeneous growth). -/
theorem original_A_a_collapses (hn : 0 < n) {γ : ℝ} (hγ : 0 ≤ γ) (r a : Fin n → ℝ) (hr : ∀ i, r i ≤ 1)
    (ha : ∀ i, 0 ≤ a i) : (∑ i, originalAmpDrift γ r a i) / n ≤ 0 := by
  rw [original_A_a_mean_drift hn]
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hbar : 0 ≤ (∑ j, a j) / n := div_nonneg (Finset.sum_nonneg (fun j _ => ha j)) hn'.le
  have hrbar : (∑ i, r i) / n - 1 ≤ 0 := by
    have : ∑ i, r i ≤ ∑ _i : Fin n, (1 : ℝ) := Finset.sum_le_sum (fun i _ => hr i)
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one] at this
    rw [sub_nonpos, div_le_one hn']; exact this
  exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg hγ hbar) hrbar

/-- The LICENSED A_a (Fisher form, the engine's law): `ȧ = γ (r − a)`. -/
def ampDrift (γ r a : ℝ) : ℝ := γ * (r - a)

/-- `a = r` is the licensed law's unique fixed point (for γ ≠ 0). -/
theorem ampDrift_fixed_point {γ r a : ℝ} (hγ : γ ≠ 0) : ampDrift γ r a = 0 ↔ a = r := by
  unfold ampDrift
  constructor
  · intro h; rcases mul_eq_zero.mp h with h | h
    · exact absurd h hγ
    · linarith
  · intro h; rw [h, sub_self, mul_zero]

/-! ## A_bound — finite capacity -/

/-- **A_bound.** The multiplicity stays within capacity `E`: `Σ a_i² ≤ E`. -/
def withinCapacity (E : ℝ) (s : State n) : Prop := ∑ i, ((s i).amp : ℝ) ^ 2 ≤ E

/-- Unit amplitudes fit exactly in capacity `n`. -/
theorem unit_withinCapacity (φ : Fin n → ℝ) : withinCapacity n (unitState φ) := by
  unfold withinCapacity unitState; simp

/-! ## Registered nodes -/

def node_energy_unit_eq_kuramoto : NodeMeta :=
  { decl := ``energy_unit_eq_kuramoto, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING A_H: the spine coupling energy over the Primitives, at unit amplitude, IS kuramotoEnergy",
    paper := "COHERENCE_FIRST_FOUNDATION.md §3 A_H; Spine.lean" }

def node_phaseDrift_unit_eq_neg_kuramotoGrad : NodeMeta :=
  { decl := ``phaseDrift_unit_eq_neg_kuramotoGrad, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING A_φ: the spine phase flow (a_i a_j product form) at unit amplitude IS −kuramotoGrad, the proven gradient of A_H",
    paper := "COHERENCE_FIRST_FOUNDATION.md §3 A_φ (erratum 2026-07-03); Spine.lean" }

def node_clr_eq_clrDrift : NodeMeta :=
  { decl := ``clr_eq_clrDrift, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING A_K: the spine CLR η[R₀(K)cosΔφ − 2λK] IS clrDrift with r = 1/λ, c = cos Δφ",
    paper := "COHERENCE_FIRST_FOUNDATION.md §3 A_K; Spine.lean" }

def node_original_A_a_collapses : NodeMeta :=
  { decl := ``original_A_a_collapses, rung := 0, kind := .proven, root := .spine,
    title := "The ORIGINAL A_a (ȧ_i = γ(r_i ā − a_i)) has mean drift γā(⟨r⟩−1) ≤ 0 for r_i ≤ 1: the documented collapse, kernel-checked",
    paper := "COHERENCE_FIRST_FOUNDATION.md §3 A_a status note; T5_AMPLITUDE_PRECISION_2026-07-02.md §3" }

def node_canonPhaseFlow_unit_eq_direct : NodeMeta :=
  { decl := ``canonPhaseFlow_unit_eq_direct, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING THE DIRECTED FLOW: canon A_φ (Σ_j K_ij a_i a_j sin(φ_j − φ_i), K not necessarily symmetric) at unit amplitude IS directPhaseComponent",
    paper := "COHERENCE_FIRST_FOUNDATION.md §3 A_φ; Spine.lean; NonreciprocalFlow.lean" }

def node_canonPhaseFlow_symm_eq_half_phaseDrift : NodeMeta :=
  { decl := ``canonPhaseFlow_symm_eq_half_phaseDrift, rung := 0, kind := .proven, root := .spine,
    title := "For symmetric K, canon A_φ is half the gradient flow of the double-sum A_H (the factor-2 convention K_Lean = K_runtime/2)",
    paper := "COHERENCE_FIRST_FOUNDATION.md §3 A_φ; EngineRuntimeBridge factor-of-two audit" }

end Foundation.Rung0.Spine
