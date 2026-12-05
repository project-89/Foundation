/-
Rung 0 (substrate) — the ONLY statement the kernel can make about the coupling-cost radius `r`.

The bulk/Shannon CLR drift is `K̇ = η[c·R₀(K) − 2K/r]` (`CLR.lean`). Setting it to zero and solving
for `r` is trivial algebra — and that triviality is the content of this module. Every `r` in the
program's record (4.199 at c = 1; 6.925 at c = 2·R₀(K_BKT); 5.905 by bisection to 16/π²; 5.893 from
the da₁ = 0 crossing; 5.885 at c = 2/3) is THIS lemma evaluated at a pair `(c, K)` that was SUPPLIED
BY HAND. No principle in the corpus selects `(c, K)`, so no value of `r` is derived here or anywhere
else in the kernel. Making that visible is the point: the r-gap is now a kernel-checkable object.

  fixed point:   c·R₀(K) = 2K/r      ⟺      clrDrift η r c K = 0   (η ≠ 0)
  solved for r:  r = 2K/(c·R₀(K))                                  (c·R₀(K) ≠ 0)

HONEST SCOPE. These are CONDITIONAL identities with `c` and `K` as free hypotheses. They do not
assert that any particular `c` is the physical alignment, that any particular `K` is occupied, or
that a fixed point exists. They contain no numerics: `K_BKT = 2/π` is an IMPORT (not a Lean
declaration), the alignment `c` is unmeasured, and the two named specializations below differ by a
factor of 1.65 in `r` purely because they assume different `c`. See
`docs/intake/KBULK_FSS_2026-09-03/R_SELECTION_AUDIT.md` §3 and §5 for the full table and for what a
selection principle would have to supply.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.CLR

namespace Foundation.Rung0.CLRFixedPointRatio
open Foundation.Meta

/-- **The bulk CLR fixed-point condition.** For a nonzero learning rate `η`, the bulk/Shannon CLR
drift vanishes exactly on the alignment-weighted Bessel balance `c·R₀(K) = 2K/r`. (Nothing here
picks `c` or `K`.) -/
theorem clrDrift_eq_zero_iff (η r c K : ℝ) (hη : η ≠ 0) :
    clrDrift η r c K = 0 ↔ c * Bessel.R0 K = 2 * K / r := by
  unfold clrDrift
  constructor
  · intro h
    rcases mul_eq_zero.mp h with h1 | h1
    · exact absurd h1 hη
    · linarith
  · intro h
    rw [h]
    ring

/-- **The whole of the kernel's knowledge about `r`.** Given an alignment `c` and a coupling `K`
sitting at the bulk fixed point, with the drive `c·R₀(K)` nondegenerate, the coupling-cost radius is
`r = 2K/(c·R₀(K))`. This is a solve-for-`r`, not a derivation of `r`: `c` and `K` are inputs. -/
theorem ratio_of_fixedPoint (r c K : ℝ) (hr : r ≠ 0) (hpos : c * Bessel.R0 K ≠ 0)
    (hFP : c * Bessel.R0 K = 2 * K / r) : r = 2 * K / (c * Bessel.R0 K) := by
  rw [eq_div_iff hpos, hFP]
  field_simp

/-- **Specialization at full alignment `c = 1`** (the LT-75 `r_BKT` route): `r = 2K/R₀(K)`. With
`K := K_BKT = 2/π` supplied by hand this is the number 4.199 on record — supplied, not derived. -/
theorem ratio_of_fixedPoint_alignment_one (r K : ℝ) (hr : r ≠ 0) (hR0 : Bessel.R0 K ≠ 0)
    (hFP : Bessel.R0 K = 2 * K / r) : r = 2 * K / Bessel.R0 K := by
  have h := ratio_of_fixedPoint r 1 K hr (by simpa using hR0) (by simpa using hFP)
  simpa using h

/-- **Specialization at the bipartite alignment `c = 2·R₀(K)`** (the LT-188 "emergent r*" route):
`r = K/R₀(K)²`. With `K := K_BKT = 2/π` supplied by hand this is the number 6.925 on record. It
differs from the `c = 1` value by the factor `1/(2·R₀(K))` and by nothing else — the alignment is
the entire difference, and no statement in the corpus fixes it. -/
theorem ratio_of_fixedPoint_alignment_twoR0 (r K : ℝ) (hr : r ≠ 0) (hR0 : Bessel.R0 K ≠ 0)
    (hFP : 2 * Bessel.R0 K * Bessel.R0 K = 2 * K / r) : r = K / Bessel.R0 K ^ 2 := by
  have hc : 2 * Bessel.R0 K * Bessel.R0 K ≠ 0 :=
    mul_ne_zero (mul_ne_zero two_ne_zero hR0) hR0
  have h := ratio_of_fixedPoint r (2 * Bessel.R0 K) K hr hc hFP
  rw [h]
  field_simp

/-! ### Node records (Rung 0). All four carry the SAME honest title on purpose: they are one
statement and three instances of it, and none of them derives a value of `r`. -/

/-- Node record (unforgeable DAG entry) — fixed-point condition. -/
def node_clr_fixedPoint_iff : NodeMeta :=
  { decl := ``clrDrift_eq_zero_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "CONDITIONAL — the only kernel statement that solves for r: given an alignment c and a coupling K at the bulk fixed point, r = 2K/(c·R0 K); every numerical r on record (4.20 at c=1, 6.92 at c=2R0, 5.9 by bisection) is this lemma with (c, K) supplied by hand; no value of r is derived here",
    paper := "docs/intake/KBULK_FSS_2026-09-03/R_SELECTION_AUDIT.md" }

/-- Node record (unforgeable DAG entry) — solve for `r`. -/
def node_clr_fixedPoint_ratio : NodeMeta :=
  { decl := ``ratio_of_fixedPoint, rung := 0, kind := .proven, root := .mathematics,
    title := "CONDITIONAL — the only kernel statement that solves for r: given an alignment c and a coupling K at the bulk fixed point, r = 2K/(c·R0 K); every numerical r on record (4.20 at c=1, 6.92 at c=2R0, 5.9 by bisection) is this lemma with (c, K) supplied by hand; no value of r is derived here",
    paper := "docs/intake/KBULK_FSS_2026-09-03/R_SELECTION_AUDIT.md" }

/-- Node record (unforgeable DAG entry) — the `c = 1` instance (LT-75 route). -/
def node_clr_fixedPoint_ratio_c_one : NodeMeta :=
  { decl := ``ratio_of_fixedPoint_alignment_one, rung := 0, kind := .proven, root := .mathematics,
    title := "CONDITIONAL — the only kernel statement that solves for r: given an alignment c and a coupling K at the bulk fixed point, r = 2K/(c·R0 K); every numerical r on record (4.20 at c=1, 6.92 at c=2R0, 5.9 by bisection) is this lemma with (c, K) supplied by hand; no value of r is derived here",
    paper := "docs/intake/KBULK_FSS_2026-09-03/R_SELECTION_AUDIT.md" }

/-- Node record (unforgeable DAG entry) — the `c = 2·R₀(K)` instance (LT-188 route). -/
def node_clr_fixedPoint_ratio_c_twoR0 : NodeMeta :=
  { decl := ``ratio_of_fixedPoint_alignment_twoR0, rung := 0, kind := .proven, root := .mathematics,
    title := "CONDITIONAL — the only kernel statement that solves for r: given an alignment c and a coupling K at the bulk fixed point, r = 2K/(c·R0 K); every numerical r on record (4.20 at c=1, 6.92 at c=2R0, 5.9 by bisection) is this lemma with (c, K) supplied by hand; no value of r is derived here",
    paper := "docs/intake/KBULK_FSS_2026-09-03/R_SELECTION_AUDIT.md" }

end Foundation.Rung0.CLRFixedPointRatio
