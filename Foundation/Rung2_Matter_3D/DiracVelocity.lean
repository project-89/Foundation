/-
Rung 2 (matter / 3D) — the Dirac-velocity sector: two exact-algebra kernel nodes from the
physics-queue triage (docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md; docs/REGISTER_TRIAGE_2026-07-08.md
rows #3 LT-97 / adjacent LT-101). Both are the DERIVED exact-algebra CORE of their paper; the
surrounding flow / C_v = 0.297 content stays EMPIRICAL/HYPOTHESIS (carried, not claimed here).

  A1 — LT-97 Thm 3.1, the PEIERLS VELOCITY EXCLUSION (δv_D^Peierls = 0).
      `papers/current/lattice_theory/dirac_velocity_renormalization_theorem.md` Thm 3.1 (ledger 570-572,
      DERIVED). For any 2×2 matrix `M = a·I + b·σx + c·σy + e·σz`, the Peierls conjugation sum
      `σx·M·σx + σy·M·σy = 2a·I − 2e·σz` ANNIHILATES the σx and σy content exactly. Since δv_D is read
      from the σx-projection, the Peierls channel contributes ZERO to the velocity renormalization —
      contrast LT-95 F₂ (σz-projection), which IS affected. Exact 2×2 Clifford algebra; a clone-in-form
      of `pauli_anticomm_xy` / `chiral_anticomm` (Dirac.lean). HONEST NOTE: LT-97's critical velocity is
      v_D² = 1/2 (v_D = 1/√2), NOT 1/3 — triage row #3's "v_D²=1/3" label is a mis-cite of LT-101 (A2).

  A2 — LT-101 / 2026-03-11 journal, the v_D² = 1/3 NO-GO (algebraic core).
      `journal/theory/2026-03-11-vD-no-go-theorem.md`; registry LT-101. For tetrahedral hopping weights
      `w : Fin 4 → ℝ` with normalization `∑ w = 4`, the lattice Dirac velocity `v_D² = (∑ w²)/12`
      satisfies `v_D² ≥ 1/3`, equivalently the vertex contraction factor `1 − 3v_D² ≤ 0` (any anisotropy
      is diamagnetic, g < 2), with EQUALITY (the g = 2 paramagnetic threshold) IFF the weights are
      uniform. The proof is "sum of squares ≥ 0" pinned by the mean constraint `∑ w = 4` — no
      Cauchy–Schwarz needed. HONEST SCOPE: the geometric identity `v_D² = (∑ w²)/12` (from the diamond
      dot-product `δ_j·δ_k = (3δ_jk − 1)/16` at a nodal zero) is the CARRIED input (frontier link to
      Diamond.lean); THIS node is the exact no-go ON that identity — the journal's logical structure.

ANTI-CIRCULARITY (design §0, re-checked): no derived canon VALUE (R₀, 2/π, α, K_BKT) appears in any
hypothesis binder. A1's binders `a,b,c,e : ℂ` are abstract; A2's only numeric input `∑ w = 4` is a
NORMALIZATION, not an imported result; the numeric outputs `1/2`, `1/3` are CONCLUSIONS. Clean.

HONEST STATUS: `proven` (all recorded nodes kernel-certified, no sorry; basis = the blessed three).
The v_D > 0 flow, "no fixed point", and C_v = 0.297 stay EMPIRICAL/HYPOTHESIS (NOT recorded here).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.Dirac

namespace Foundation.Rung2
open Foundation.Meta Matrix

/-! ### A1 — LT-97 Thm 3.1: the Peierls Velocity Exclusion (exact 2×2 Clifford algebra). -/

/-- The third Pauli generator `σz = diag(1,-1)` (the sublattice chiral operator `chiralΓ`). -/
def σz : Matrix (Fin 2) (Fin 2) ℂ := chiralΓ

/-- **LT-97 Thm 3.1 — PEIERLS VELOCITY EXCLUSION (exact algebra).** For any 2×2 matrix
`M = a·I + b·σx + c·σy + e·σz`, the Peierls conjugation sum annihilates the σx and σy content:
`σx·M·σx + σy·M·σy = (2a)·I − (2e)·σz`. Hence the σx-projection (from which `δv_D` is read) receives
ZERO Peierls contribution: `δv_D^Peierls = 0`. Proof: reduce `M` to the explicit `!![a+e, b−cI; b+cI, a−e]`,
compute the two conjugation products entrywise, and collapse the resulting powers of `Complex.I`
(`I² = −1`, `I³ = −I`). -/
theorem peierls_exclusion (a b c e : ℂ) :
    σx * (a • (1 : Matrix (Fin 2) (Fin 2) ℂ) + b • σx + c • σy + e • σz) * σx
    + σy * (a • (1 : Matrix (Fin 2) (Fin 2) ℂ) + b • σx + c • σy + e • σz) * σy
      = (2*a) • (1 : Matrix (Fin 2) (Fin 2) ℂ) - (2*e) • σz := by
  have hI2 : Complex.I ^ 2 = -1 := Complex.I_sq
  have hI3 : Complex.I ^ 3 = -Complex.I := by rw [pow_succ, Complex.I_sq]; ring
  have hM : (a • (1 : Matrix (Fin 2) (Fin 2) ℂ) + b • σx + c • σy + e • σz)
      = !![a + e, b - c * Complex.I; b + c * Complex.I, a - e] := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [σx, σy, σz, chiralΓ, Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply] <;> ring
  rw [hM]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [σx, σy, σz, chiralΓ, Matrix.mul_apply, Matrix.sub_apply, Matrix.smul_apply,
      Matrix.one_apply, Fin.sum_univ_two] <;>
    ring_nf <;> (try simp only [hI2, hI3]) <;> ring

/-! ### A2 — LT-101: the v_D² = 1/3 no-go (algebraic core on the carried identity v_D² = (∑w²)/12). -/

/-- **v_D² ≥ 1/3 (the no-go, LT-101).** For tetrahedral hopping weights `w : Fin 4 → ℝ` normalized by
`∑ w = 4`, the lattice Dirac velocity `v_D² := (∑ w²)/12` is at least `1/3`. Pure sum-of-squares: the
mean is pinned to 1 by `∑ w = 4`, so `∑ w² = 4 + ∑ (w_j−1)² ≥ 4` ⇒ `v_D² ≥ 4/12 = 1/3`. -/
theorem vD_sq_ge_third (w : Fin 4 → ℝ) (hnorm : ∑ j, w j = 4) :
    (1 : ℝ)/3 ≤ (∑ j, (w j)^2) / 12 := by
  simp only [Fin.sum_univ_four] at hnorm ⊢
  nlinarith [sq_nonneg (w 0 - 1), sq_nonneg (w 1 - 1), sq_nonneg (w 2 - 1), sq_nonneg (w 3 - 1), hnorm]

/-- **The vertex contraction factor is non-positive: `1 − 3v_D² ≤ 0`.** Any weight configuration is
diamagnetic (`g < 2`) or borderline; the paramagnetic `g = 2` sits at the boundary `1 − 3v_D² = 0`. -/
theorem contraction_nonpos (w : Fin 4 → ℝ) (hnorm : ∑ j, w j = 4) :
    1 - 3 * ((∑ j, (w j)^2) / 12) ≤ 0 := by
  have := vD_sq_ge_third w hnorm; linarith

/-- **The paramagnetic threshold `1 − 3v_D² = 0` holds IFF the weights are uniform** (`w_j = 1` ∀j).
`1 − 3v_D² = −(∑ (w_j−1)²)/4`, so it vanishes iff every squared deviation vanishes iff every weight is
1 — the g = 2 (isotropic) point is the unique boundary case; any anisotropy strictly lowers g. -/
theorem contraction_zero_iff_uniform (w : Fin 4 → ℝ) (hnorm : ∑ j, w j = 4) :
    1 - 3 * ((∑ j, (w j)^2) / 12) = 0 ↔ ∀ j, w j = 1 := by
  have hdev : ∑ j, (w j - 1)^2 = (∑ j, (w j)^2) - 4 := by
    have h4 : (∑ j, w j) = 4 := hnorm
    simp only [Fin.sum_univ_four] at h4 ⊢
    linear_combination -2 * h4
  constructor
  · intro h
    have hsum0 : ∑ j, (w j - 1)^2 = 0 := by rw [hdev]; linarith [h]
    intro j
    have hj := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (w i - 1))).mp hsum0 j
      (Finset.mem_univ j)
    rwa [pow_eq_zero_iff (by norm_num : (2:ℕ) ≠ 0), sub_eq_zero] at hj
  · intro h
    have hall : ∑ j, (w j)^2 = 4 := by
      simp only [Fin.sum_univ_four, h 0, h 1, h 2, h 3]; norm_num
    rw [hall]; norm_num

/-! ### Node records — the Dirac-velocity sector, Rung 2. -/

/-- A1: LT-97 Thm 3.1 Peierls Velocity Exclusion. -/
def node_peierls_exclusion : NodeMeta :=
  { decl := ``peierls_exclusion, rung := 2, kind := .proven, root := .mathematics,
    title := "LT-97 Thm 3.1 PEIERLS VELOCITY EXCLUSION: σx·M·σx+σy·M·σy = 2a·I−2e·σz annihilates the σx/σy content of any M=a·I+b·σx+c·σy+e·σz (δv_D^Peierls=0). EXACT 2×2 Clifford algebra; the DERIVED core of LT-97 (v_D flow + C_v=0.297 stay EMP/HYP). Critical velocity v_D²=1/2 NOT 1/3 (triage row #3 mis-cite)",
    paper := "papers/current/lattice_theory/dirac_velocity_renormalization_theorem.md Thm 3.1 (ledger 570-572); docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md §1; LT-97" }

/-- A2: LT-101 the v_D²=1/3 no-go (algebraic core). -/
def node_vD_sq_ge_third : NodeMeta :=
  { decl := ``vD_sq_ge_third, rung := 2, kind := .proven, root := .mathematics,
    title := "LT-101 v_D²≥1/3 NO-GO (algebraic core): for tetrahedral weights w:Fin 4→ℝ with ∑w=4, v_D²=(∑w²)/12 ≥ 1/3 (sum-of-squares pinned by the mean). HONEST SCOPE: the identity v_D²=(∑w²)/12 is the CARRIED geometric input (diamond δ_j·δ_k=(3δ_jk−1)/16); this node is the no-go ON it",
    paper := "journal/theory/2026-03-11-vD-no-go-theorem.md; registry LT-101; docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md §2" }

/-- A2: the vertex contraction factor is non-positive (g ≤ 2, diamagnetic). -/
def node_contraction_nonpos : NodeMeta :=
  { decl := ``contraction_nonpos, rung := 2, kind := .proven, root := .mathematics,
    title := "LT-101 contraction factor 1−3v_D²≤0 (any weight config is diamagnetic g<2 or borderline; the paramagnetic g=2 sits at the boundary). Rides vD_sq_ge_third",
    paper := "journal/theory/2026-03-11-vD-no-go-theorem.md §3; docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md §2" }

/-- A2: the g=2 paramagnetic threshold holds iff the weights are uniform. -/
def node_contraction_zero_iff_uniform : NodeMeta :=
  { decl := ``contraction_zero_iff_uniform, rung := 2, kind := .proven, root := .mathematics,
    title := "LT-101 paramagnetic threshold 1−3v_D²=0 ⟺ weights uniform (w_j=1 ∀j): the g=2 isotropic point is the UNIQUE boundary case (1−3v_D²=−(∑(w_j−1)²)/4); any anisotropy strictly lowers g",
    paper := "journal/theory/2026-03-11-vD-no-go-theorem.md §3; docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md §2" }

end Foundation.Rung2
