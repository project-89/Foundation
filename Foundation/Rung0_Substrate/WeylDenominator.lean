/-
Rung 0 (substrate) — LT-62 (Weyl-denominator bifurcation origin), the ABELIAN boundary-maximum half:
the one part of the paper that genuinely rides `turan`, made UNCONDITIONAL.

Design: docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md §3; docs/REGISTER_TRIAGE_2026-07-08.md row #4.
Source: papers/current/lattice_theory/weyl_denominator_bifurcation_origin.md Thm 3.1.

THE DICHOTOMY (the paper's thesis). The CLR dressed-coupling ratio `g_G(K) = R_G(K)/K` has an INTERIOR
maximum iff the group `G` is non-abelian (non-trivial Weyl group ⇒ bistability). Two halves:
  • Thm 3.1 (ABELIAN, S¹): `g_{S¹}(K) = R₀(K)/K` (kernel `R0 = I₁/I₀`, the von-Mises pure-Bessel ratio)
    is strictly DECREASING on (0,∞) — a BOUNDARY maximum at K→0⁺, NO interior extremum, no bistability.
  • Thm 3.2/4.1 (NON-ABELIAN, SO(3)): `g_{SO(3)}` uses Bessel-DIFFERENCE ratios
    `a_l = e^K[I_l(2K) − I_{l+1}(2K)]` and DOES have an interior max (K ≈ 0.97) → bistability.

WHAT `turan` BUYS (verified). The kernel's `R0` IS the abelian `R^{S¹}`, and `R0_div_id_strictAntiOn`
(ProjectedAscent.lean:332) proves `StrictAntiOn (R₀/K) (0,∞)` GIVEN the sharp inequality `hsharp`, which
`scha_sharp` (BesselTuran.lean:316, riding `turan`) discharges. So the kernel already carries LT-62 Thm
3.1's mathematical content; this file just NAMES it as an unconditional LT-62 node.

HONEST SCOPE (what this node does NOT cover). The SO(3) interior-maximum half (Thm 3.2/4.1 — the paper's
actual point) rides NOTHING currently in the kernel: it needs the Bessel-difference family
`a_l = e^K[I_l(2K) − I_{l+1}(2K)]` and the sign change of `d/dK(a₁/(K a₀))`. `turan` (`I₀I₂ < I₁²`, the
SAME-argument von-Mises ratio) does NOT transfer to the `2K`-argument difference ratio — it is MED-HARD,
re-costed, and NOT claimed here.

ANTI-CIRCULARITY: no hypothesis binder at all (the theorem is unconditional); the conclusion names only
`R₀` (a function) — no derived VALUE (R₀-literal, 2/π, α, K_BKT) appears anywhere. Clean.

HONEST STATUS: `proven` (kernel-certified, no sorry; basis = the blessed three). Unconditional via
`scha_sharp`; the non-abelian SO(3) interior-max half stays OPEN (Bessel-difference infrastructure).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.BesselTuran

namespace Foundation.Rung0
open Foundation.Meta Foundation.Bessel

/-- **LT-62 Thm 3.1 — the abelian boundary maximum (UNCONDITIONAL).** The abelian CLR dressed-coupling
ratio `g_{S¹}(K) = R₀(K)/K` (kernel `R0 = I₁/I₀`, the von-Mises pure-Bessel ratio) is strictly DECREASING
on `(0,∞)`: it has NO interior maximum, only the boundary maximum at `K → 0⁺` — the S¹ side of the
Weyl-denominator dichotomy, with no bistability. Previously `hsharp`-conditional
(`R0_div_id_strictAntiOn`); made UNCONDITIONAL here by discharging `hsharp` with `scha_sharp` (which rides
`turan`). The non-abelian SO(3) interior maximum (Thm 3.2) is NOT covered — it needs Bessel-difference
ratios `a_l = e^K[I_l(2K) − I_{l+1}(2K)]` outside the kernel. -/
theorem gS1_strictAnti : StrictAntiOn (fun K => R0 K / K) (Set.Ioi (0:ℝ)) :=
  R0_div_id_strictAntiOn scha_sharp

/-! ### Node record — LT-62 abelian boundary max, Rung 0. -/

/-- LT-62 Thm 3.1 (abelian S¹ boundary max), unconditional via `scha_sharp`. -/
def node_gS1_strictAnti : NodeMeta :=
  { decl := ``gS1_strictAnti, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-62 Thm 3.1 ABELIAN BOUNDARY MAX (unconditional): g_{S¹}(K)=R₀(K)/K strictly DECREASING on (0,∞) — no interior max, boundary max at K→0⁺, no bistability (the S¹ side of the Weyl-denominator dichotomy). Made unconditional by discharging hsharp with scha_sharp (rides turan). The non-abelian SO(3) interior-max half (Bessel-DIFFERENCE ratios) is NOT covered — MED-HARD, open",
    paper := "papers/current/lattice_theory/weyl_denominator_bifurcation_origin.md Thm 3.1; docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md §3; instantiates R0_div_id_strictAntiOn scha_sharp; LT-62" }

end Foundation.Rung0
