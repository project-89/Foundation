/-
Rung 0 (substrate) — THE BAND EDGE IS THE BKT LINE (the legality band's hot edge, kernel).

THE PHYSICS (docs/EDGE_LAW_PINNING_2026-07-04.md; certs/lt03_decalibration/decalibration_cert.py
:13-16,102-107). The coherence-legality floor of the constrained unified functional is a Bessel
criterion on the von Mises order parameter: a bond is τ*-COHERENT iff its neighbour correlation
`cos ≥ τ*`, where the PLM threshold is DEFINED by identification with the imported Kosterlitz
marginality value,

    τ* := R₀(K_BKT) = R₀(2/π) = 0.30320246…          (LT-03 de-calibration; R0Interval.lean bound).

Writing β = K/D for the per-bond effective coupling (LT-18 §2.4: noise IS inverse temperature),
the "hot edge" D = D_high of the metastable band is the largest noise still meeting the floor:
R₀(K/D_high) = τ*. Because R₀ is STRICTLY MONOTONE on [0,∞) (`R0_strictMonoOn`, kernel — the order
parameter is an invertible dial), that equation has the UNIQUE solution

    K / D_high = 2/π   =   K_BKT   ⇒   D_high = π·K/2 ,   β_edge = K/D_high = 2/π  EXACTLY.

i.e. THE BAND EDGE IS THE BKT LINE in the (K, D) plane. This file kernel-certifies exactly that
biconditional via R₀ injectivity, plus the D_high = πK/2 corollary and the τ*-coherence positivity
margin that feeds the grounded-Laplacian weight hypothesis (`GroundedLaplacian.lean`: coherent bonds
have `cos ≥ R₀(2/π) > 0`, so effective weights `w_ij = K_ij cos > 0`).

HONEST SCOPE (say it plainly). K_BKT = 2/π itself is the PROGRAM'S ONE IMPORT (the Kosterlitz
vortex-marginality value); this node does NOT derive 2/π from nothing. What it establishes is the
IDENTITY that pins WHERE the band edge sits GIVEN that import: the edge is exactly β = 2/π, no free
parameter left in D_high. The identification β = K/D as the per-bond effective coupling is LT-18
(imported), and the band criterion is a GRAPH-LOCAL (per-bond von Mises) object — a graph-local
ANALOGUE of the 2D-XY BKT line, NOT the 2D-XY correspondence itself (that correspondence is not
derived here). The dynamical claim that the full-loop fixed point actually SITS on this edge is the
separate constrained-ascent statics/dynamics program (docs/EDGE_LAW_PINNING_2026-07-04.md); this file
is the STATICS anchor — the edge locus itself.

HONEST STATUS: `proven` (kernel-certified, no sorry; axiom basis = blessed three). Rides
`R0_strictMonoOn` (R0Monotone.lean) + `R0_two_div_pi_bound` (R0Interval.lean).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.R0Interval

namespace Foundation.Bessel
open Real Foundation.Meta

/-- **The legality band's hot edge is the BKT line: `R₀(K/D) = R₀(2/π) ↔ K/D = 2/π`** (kernel).
For `K, D > 0`, the band-edge criterion `R₀(K/D) = τ* := R₀(2/π)` holds iff the per-bond effective
coupling `β = K/D` equals the imported Kosterlitz value `K_BKT = 2/π`. Forward direction is R₀
injectivity on the nonnegative ray (`R0_strictMonoOn.injOn`, since both `K/D ≥ 0` and `2/π ≥ 0`);
reverse is substitution. HONEST: `2/π` is IMPORTED — this is the edge LOCUS given that import, not a
derivation of `2/π`. -/
theorem band_edge_is_KBKT {K D : ℝ} (hK : 0 < K) (hD : 0 < D) :
    R0 (K / D) = R0 (2 / π) ↔ K / D = 2 / π := by
  have hmem1 : K / D ∈ Set.Ici (0 : ℝ) := Set.mem_Ici.mpr (div_pos hK hD).le
  have hmem2 : (2 / π : ℝ) ∈ Set.Ici (0 : ℝ) :=
    Set.mem_Ici.mpr (div_pos (by norm_num) Real.pi_pos).le
  constructor
  · intro h
    exact R0_strictMonoOn.injOn hmem1 hmem2 h
  · intro h
    rw [h]

/-- **The hot-edge noise is `D_high = π·K/2`** (kernel corollary). At the band edge
`R₀(K/D) = R₀(2/π)` the coupling-to-noise ratio is pinned to `K_BKT = 2/π`, so the largest
band-legal noise is `D = π·K/2`. This is the exact form of LT-03's "D_high = πK/2" (K = 2 ⇒ D = π,
the decalibration cert's `3.18 ≈ π` retro-explained). -/
theorem band_edge_D_high {K D : ℝ} (hK : 0 < K) (hD : 0 < D)
    (h : R0 (K / D) = R0 (2 / π)) : D = π * K / 2 := by
  have hbeta : K / D = 2 / π := (band_edge_is_KBKT hK hD).mp h
  rw [div_eq_div_iff hD.ne' Real.pi_ne_zero] at hbeta
  -- hbeta : K * π = 2 * D
  linarith [mul_comm K π]

/-- **τ*-coherence positivity margin: a τ*-coherent bond has strictly positive alignment.**
If `cos ≥ τ* := R₀(2/π)` then `cos > 0`, because the kernel value bound gives `R₀(2/π) > 0.3031 > 0`
(`R0_two_div_pi_bound`). This is the margin that discharges the grounded-Laplacian weight hypothesis
(`GroundedLaplacian.lean`: `w_ij = K_ij cos > 0` on positive couplings) directly from the band edge —
the edge doesn't just pin the ratio, it guarantees the sign that makes the clamped Hessian PD. -/
theorem tau_star_coherent_pos {c : ℝ} (hc : R0 (2 / π) ≤ c) : 0 < c := by
  have hlo := R0_two_div_pi_bound.1
  linarith

/-! ### Node records (band-edge = BKT line; Rung 0) -/

/-- The edge identity: the legality band's hot edge is the BKT line, `R₀(K/D)=τ* ↔ β=K_BKT`. -/
def node_band_edge_is_KBKT : NodeMeta :=
  { decl := ``band_edge_is_KBKT, rung := 0, kind := .proven, root := .mathematics,
    title := "the legality band's hot edge IS the BKT line: R₀(K/D)=τ* ↔ β=K/D=K_BKT=2/π (kernel, via R₀ strict-mono injectivity on [0,∞)) — 2/π stays IMPORTED; this pins WHERE the edge sits (the edge locus), not 2/π itself; graph-local per-bond analogue of the 2D-XY BKT line",
    paper := "foundation/docs/EDGE_LAW_PINNING_2026-07-04.md §1-2; certs/lt03_decalibration/decalibration_cert.py:13-16,102-107; rides R0Monotone.R0_strictMonoOn" }

/-- The D_high corollary: at the edge, D_high = πK/2 (β = 2/π exactly). -/
def node_band_edge_D_high : NodeMeta :=
  { decl := ``band_edge_D_high, rung := 0, kind := .proven, root := .mathematics,
    title := "band-edge noise D_high = π·K/2 (kernel corollary): the hot edge pins K/D = 2/π so the largest band-legal noise is πK/2 (K=2 ⇒ D=π) — LT-03's D_high form, β_edge = 2/π exactly",
    paper := "foundation/docs/EDGE_LAW_PINNING_2026-07-04.md §1; LT03_DECALIBRATION_2026-06-24.md:13,23-26" }

/-- The τ*-coherence positivity margin feeding the grounded-Laplacian weight hypothesis. -/
def node_tau_star_coherent_pos : NodeMeta :=
  { decl := ``tau_star_coherent_pos, rung := 0, kind := .proven, root := .mathematics,
    title := "τ*-coherent bond ⇒ cos > 0: R₀(2/π) > 0.3031 > 0 (rides R0Interval kernel bound), so band-edge coherence forces positive effective weights w_ij = K_ij cos — discharges the GroundedLaplacian PD-Hessian sign hypothesis from the edge",
    paper := "foundation/docs/EDGE_LAW_PINNING_2026-07-04.md §2(e); ties GroundedLaplacian.lean weight hypothesis; rides R0Interval.R0_two_div_pi_bound" }

end Foundation.Bessel
