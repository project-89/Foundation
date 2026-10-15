/-
Rung 0 (substrate) — INTAKE CANDIDATE #2: DATA/CONTROL SEPARATION.

THE STATEMENT. Cancellation.lean is a SEPARATION theorem. The antisymmetric part of a coupling WEIGHT
is inert (frozen `kuramotoEnergy_antisym_eq_zero`), but an antisymmetric TWIST inside the cosine is
ACTIVE: with a symmetric weight `J` and an antisymmetric twist `Δ`, the twisted-bond energy
    `H_twist(J,Δ,φ) = − ∑_{i,j} J_{ij} cos(φ_i − φ_j − Δ_{ij})`
is reciprocal (EP-legal) yet genuinely depends on `Δ` — depositing directed content on the current
channel `sin(φ_i−φ_j)` that a directed scalar WEIGHT provably cannot reach. Data/operations (the
connection) live in-energy; control (routing) must be a non-gradient overlay.

WHY / LOAD-BEARING STEP. `twistedTwist_active` — the EXISTENCE of a (symmetric-J, antisymmetric-Δ,
configuration) triple on which the twisted energy differs from its untwisted value. The reciprocity /
EP-legality (`twistedBondEnergy_summand_symm`) is the TRIVIALITY TRAP: it is true and important context
(the twist is legal), but proving only it would silently omit "…and ACTIVE", which is the entire
reconciliation. The inert-WEIGHT leg is CITED from the frozen Cancellation kernel
(`twistedWeight_inert` uses `kuramotoEnergy_antisym_eq_zero`), not re-derived.

SCOPE — what these nodes do NOT claim. Purely the scalar/abelian energy dichotomy (weight-inert vs
twist-active) and the channel decomposition. `twistedTwist_active` is stated on the SMALLEST non-vacuous
size `Fin 2` (for n ≤ 1 the antisymmetry forces Δ ≡ 0 and the statement is false/vacuous). It says
nothing about the DYNAMICS being a gradient flow of a learned Δ, nor about the non-abelian matrix bond
(candidate #5).

Source: LMH_BOND_ALGEBRA_2026-07-20.md §1.4, §4.1. Extends the VENDORED frozen
`Foundation.Rung0_Substrate.Cancellation` (canonical in foundation @ commit 17b55406b8…).
HONEST STATUS: `proven` (all recorded nodes kernel-clean, no sorry).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.Cancellation

namespace Foundation.Rung0
open Foundation.Meta

/-- The twisted-bond (frustrated-XY / lattice-gauge) energy: coupling weight `J` and bond twist `Δ`
inside the cosine, `H_twist(J,Δ,φ) = − ∑_{i,j} J_{ij} cos(φ_i − φ_j − Δ_{ij})`. At `Δ ≡ 0` this is
`kuramotoEnergy J`. -/
noncomputable def twistedBondEnergy {n : ℕ} (J Δ : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) : ℝ :=
  - ∑ i, ∑ j, J i j * Real.cos (φ i - φ j - Δ i j)

/-! ### The channel decomposition (via `Real.cos_sub`). -/

/-- **Correlation/current split.** `H_twist = − ∑ (J cosΔ) cos(φ_i−φ_j)  −  ∑ (J sinΔ) sin(φ_i−φ_j)`:
the correlation channel carries the weight `J·cosΔ`, the current channel `J·sinΔ`. -/
theorem twistedBondEnergy_channel_split {n : ℕ} (J Δ : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    twistedBondEnergy J Δ φ
      = (- ∑ i, ∑ j, (J i j * Real.cos (Δ i j)) * Real.cos (φ i - φ j))
        + (- ∑ i, ∑ j, (J i j * Real.sin (Δ i j)) * Real.sin (φ i - φ j)) := by
  unfold twistedBondEnergy
  have hsplit : (∑ i, ∑ j, J i j * Real.cos (φ i - φ j - Δ i j))
      = (∑ i, ∑ j, (J i j * Real.cos (Δ i j)) * Real.cos (φ i - φ j))
        + (∑ i, ∑ j, (J i j * Real.sin (Δ i j)) * Real.sin (φ i - φ j)) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [Real.cos_sub]; ring
  rw [hsplit, neg_add]

/-! ### LEG A — the antisymmetric WEIGHT is inert (CITES the frozen Cancellation kernel). -/

/-- At `Δ ≡ 0` the twisted energy IS the frozen Kuramoto energy. -/
theorem twistedBondEnergy_untwisted_eq_kuramoto {n : ℕ} (J : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    twistedBondEnergy J (fun _ _ => 0) φ = kuramotoEnergy J φ := by
  unfold twistedBondEnergy kuramotoEnergy
  congr 1
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
  rw [sub_zero]

/-- **LEG A (inert weight), via the frozen kernel.** An antisymmetric WEIGHT stores zero energy even in
the twisted bond at `Δ ≡ 0`: `twistedBondEnergy A 0 φ = 0`. This is NOT re-derived — it is the frozen
`kuramotoEnergy_antisym_eq_zero` (Cancellation.lean) applied through the identification above. It is the
inert half of the separation; the active half (`twistedTwist_active`) is the load-bearing one. -/
theorem twistedWeight_inert {n : ℕ} (A : Fin n → Fin n → ℝ)
    (hA : ∀ i j, A i j = - A j i) (φ : EuclideanSpace ℝ (Fin n)) :
    twistedBondEnergy A (fun _ _ => 0) φ = 0 := by
  rw [twistedBondEnergy_untwisted_eq_kuramoto]
  exact kuramotoEnergy_antisym_eq_zero A hA φ

/-! ### LEG B — the antisymmetric TWIST is EP-legal (the reciprocity TRAP) … -/

/-- **(i) EP-legality / reciprocity (the triviality trap).** For symmetric `J` and antisymmetric `Δ`
each summand is symmetric under i↔j: `J_{ij} cos(φ_i−φ_j−Δ_{ij}) = J_{ji} cos(φ_j−φ_i−Δ_{ji})`. So the
twist did NOT break reciprocity — `H_twist` is a genuine (Hessian-symmetric) energy. TRUE and important,
but this alone is NOT the node's claim: it omits activity. -/
theorem twistedBondEnergy_summand_symm {n : ℕ} (J Δ : Fin n → Fin n → ℝ)
    (hJ : ∀ i j, J i j = J j i) (hΔ : ∀ i j, Δ i j = - Δ j i)
    (φ : EuclideanSpace ℝ (Fin n)) (i j : Fin n) :
    J i j * Real.cos (φ i - φ j - Δ i j) = J j i * Real.cos (φ j - φ i - Δ j i) := by
  rw [hJ i j]
  congr 1
  rw [hΔ j i, show φ j - φ i - -Δ i j = -(φ i - φ j - Δ i j) by ring, Real.cos_neg]

/-! ### … LEG B — the antisymmetric TWIST is ACTIVE (THE LOAD-BEARING LEMMA). -/

/-- **THE LOAD-BEARING LEMMA — the twist is ACTIVE.** There is a symmetric `J`, an antisymmetric `Δ`,
and a configuration `φ` on which the twisted energy differs from its untwisted (`Δ≡0`) value. So a
RECIPROCAL energy DOES carry directed twist content — the twist reaches the current (sin) channel that a
directed WEIGHT provably cannot (`twistedWeight_inert` / `kuramotoEnergy_antisym_eq_zero`). Witness on
`Fin 2`: `J≡1`, `Δ_{ij}=(π/2)(j−i)` (so `Δ_{01}=π/2=−Δ_{10}`), `φ=(π/2,0)`; twisted energy `−4` vs
untwisted `−2`. NOT the symmetry lemma above — WITHOUT this the file would prove only EP-legality
(true but empty), missing the whole point (legal AND active). -/
theorem twistedTwist_active :
    ∃ (J Δ : Fin 2 → Fin 2 → ℝ) (φ : EuclideanSpace ℝ (Fin 2)),
      (∀ i j, J i j = J j i) ∧ (∀ i j, Δ i j = - Δ j i) ∧
      twistedBondEnergy J Δ φ ≠ twistedBondEnergy J (fun _ _ => 0) φ := by
  refine ⟨fun _ _ => 1, fun i j => (Real.pi / 2) * ((j : ℝ) - (i : ℝ)),
      (WithLp.toLp 2 (![Real.pi / 2, 0] : Fin 2 → ℝ)), ?_, ?_, ?_⟩
  · intro i j; ring
  · intro i j; ring
  · have htw : twistedBondEnergy (fun _ _ => (1 : ℝ))
        (fun i j => (Real.pi / 2) * ((j : ℝ) - (i : ℝ)))
        (WithLp.toLp 2 (![Real.pi / 2, 0] : Fin 2 → ℝ)) = -4 := by
      simp only [twistedBondEnergy, Fin.sum_univ_two,
        Matrix.cons_val_zero, Matrix.cons_val_one,
        Fin.val_zero, Fin.val_one, Nat.cast_zero, Nat.cast_one]
      -- all four cos arguments normalize to 0
      rw [show (Real.pi/2 - Real.pi/2 - Real.pi/2 * ((0:ℝ)-0)) = 0 by ring,
          show (Real.pi/2 - 0 - Real.pi/2 * ((1:ℝ)-0)) = 0 by ring,
          show ((0:ℝ) - Real.pi/2 - Real.pi/2 * ((0:ℝ)-1)) = 0 by ring,
          show ((0:ℝ) - 0 - Real.pi/2 * ((1:ℝ)-1)) = 0 by ring]
      norm_num [Real.cos_zero]
    have hun : twistedBondEnergy (fun _ _ => (1 : ℝ)) (fun _ _ => 0)
        (WithLp.toLp 2 (![Real.pi / 2, 0] : Fin 2 → ℝ)) = -2 := by
      simp only [twistedBondEnergy, Fin.sum_univ_two,
        Matrix.cons_val_zero, Matrix.cons_val_one]
      -- untwisted (Δ≡0) cos arguments: 0, π/2, -(π/2), 0
      rw [show (Real.pi/2 - Real.pi/2 - (0:ℝ)) = 0 by ring,
          show (Real.pi/2 - 0 - (0:ℝ)) = Real.pi/2 by ring,
          show ((0:ℝ) - Real.pi/2 - 0) = -(Real.pi/2) by ring,
          show ((0:ℝ) - 0 - 0) = 0 by ring]
      norm_num [Real.cos_zero, Real.cos_neg, Real.cos_pi_div_two]
    rw [htw, hun]; norm_num

/-! ### Node records — Rung 0. -/

def node_twistedBondEnergy_channel_split : NodeMeta :=
  { decl := ``twistedBondEnergy_channel_split, rung := 0, kind := .proven, root := .unrooted,
    title := "Twisted bond splits into a symmetric cos-channel weight J·cosΔ and a J·sinΔ current-channel weight (Real.cos_sub decomposition)",
    paper := "LMH_BOND_ALGEBRA_2026-07-20.md §1.4" }

def node_twistedWeight_inert : NodeMeta :=
  { decl := ``twistedWeight_inert, rung := 0, kind := .proven, root := .unrooted,
    title := "DATA/CONTROL SEPARATION (inert leg): an antisymmetric WEIGHT stores zero twisted-bond energy — cites the frozen kuramotoEnergy_antisym_eq_zero (Cancellation)",
    paper := "LMH_BOND_ALGEBRA_2026-07-20.md §1.4; instantiates frozen Cancellation" }

def node_twistedTwist_active : NodeMeta :=
  { decl := ``twistedTwist_active, rung := 0, kind := .proven, root := .unrooted,
    title := "DATA/CONTROL SEPARATION (ACTIVE leg, LOAD-BEARING): an antisymmetric TWIST is non-inert on the current channel inside a reciprocal energy — the SAME object that is inert as a WEIGHT (Cancellation)",
    paper := "LMH_BOND_ALGEBRA_2026-07-20.md §1.4, §4.1" }

end Foundation.Rung0
