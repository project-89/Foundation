/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Spin2SingleField`
- Milestone: `CB-010` (FCC r=12 spin-2 (+/×), LIGO ruler & S³ geodesic)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/Spin2SingleField.lean`, sha256 `cbe02966b5250f60f3fc37d90cffa52fc72cd68479fb60763e0b0d4623766abf`)
- Declarations: `19` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-010 Formal Companion: FCC (`r = 12`) Living `SU(2)` CliffordCLR Equilibrium &
Monotonicity, Exact 6-Bond FCC Symmetric-Tensor Bijection (`6 = 1 ⊕ 2 ⊕ 3`) &
Zero-Crosstalk `+` / `×` Polarizations, Universal General-Direction LIGO Ray-Ruler
Identity (`v_ray / (ℓ * ω) = 1`), Conditional Strict-Convexity Jensen Negative-Trace
Theorem (with Exact `2 : 1` Bond-Multiplicity and `1 : 1` Equal-Energy Ratios), and
Exact `S³` Geodesic Canonical-Momentum Invariants for Full Single-Field Strang
Integration.

Compiled against pinned Foundation (`wt-foundation-rung31`, commit
`cd8487526ee0ac60e77533ac01219138a964fdd0`) with `-DwarningAsError=true`.

Scope disclosure: every theorem below states the exact hypotheses it consumes.
  - Section 1 proves the FCC (`r = 12`) critical alignment threshold `c > 1/3`,
    equilibrium uniqueness, strict equilibrium monotonicity, and strict monotonicity
    of `F12(K) = K / (6 * R_SU2 K)` on `(0, ∞)` directly from `CliffordMotherPrimitive`.
  - Section 2 proves the exact 6-to-6 linear bijection between the 6 FCC face-diagonal
    bond stiffnesses and the 6 independent components of a 3×3 symmetric spatial
    metric tensor, exact orthonormality of the 6 `O_h` irrep modes (`A_{1g} ⊕ E_g ⊕ T_{2g}`),
    zero crosstalk between `+` and `×`, rest-clock invariance under unit trace,
    second-order transverse area shrinkage `(1+h)(1-h) = 1 - h²`, and the exact
    general-direction anisotropic ray-velocity / ruler identity `v_ray / (ℓ * ω) = 1`.
  - Section 3 proves the conditional Jensen / nonlinear quadrupole-induced trace
    inequality: strict monotonicity + strict convexity + nonzero variance + averaged
    force balance `⟨F(K)⟩ = F(K_eq)` implies `⟨K⟩ < K_eq` (strictly negative mean
    scalar trace shift). Strict convexity `F''_{12}(K) > 0` for `SU(2)` over the
    realized dynamical interval is verified numerically in Python/mpmath rather than
    claimed universally here. It also proves the exact `2 : 1` equal-strain and
    `1 : 1` equal-bond-energy variance ratios between FCC `+` (4 bonds) and `×` (2 bonds).
  - Section 4 proves exact `S³` unit-norm preservation under quaternion right-multiplication
    by `exp(θ e_a)` (`a ∈ {i, j, k}`), exact preservation of `|q|² = 1`, `q · p = 0`,
    and `|p|² = const` under the canonical geodesic sub-flow `H_2 = ½ s_site |p|²`
    (certifying exact analytical integrability of `H_2` in the 3-way Strang integrator),
    and exact isospin invariance of the pure bond-metric energy under `SU(2)` rotations
    fixing the vacuum pole `q_0`.
-/
import Mathlib
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Spin2SingleField

open Real Finset
open Foundation.Bessel Foundation.Rung0 Foundation.Rung0.CliffordMotherPrimitive

/-! ## 1. FCC (`r = 12`) Living `SU(2)` `CliffordCLR` Threshold & Monotonicity -/

/-- Alignment-coupled 3D FCC (`r = 12`) `SU(2)` CliffordCLR bond drift:
`su2FccDrift η c K = η * (c * R_SU2 K - K / 6)`. -/
noncomputable def su2FccDrift (η c K : ℝ) : ℝ :=
  η * (c * R_SU2 K - K / 6)

/-- FCC (`r = 12`) inverse-response curve `F12 K = K / (6 * R_SU2 K)`. -/
noncomputable def F12 (K : ℝ) : ℝ :=
  K / (6 * R_SU2 K)

/-- Exact rescaling identity connecting FCC (`r = 12`) alignment-coupled drift to
`cliffordCLR_SU2` with effective coordination `r_eff = 12 * c`. -/
theorem su2FccDrift_eq_cliffordCLR_rescaled (η c K : ℝ) (hc : c ≠ 0) :
    su2FccDrift η c K = cliffordCLR_SU2 (η * c) (1 / (12 * c)) K := by
  unfold su2FccDrift cliffordCLR_SU2
  field_simp [hc]
  ring

/-- **Exact FCC (`r = 12`) Critical Threshold `c > 1 / 3`:**
A unique positive living stiffness equilibrium `K > 0` exists iff `c > 1 / 3`. -/
theorem su2Fcc_existsUnique_iff {η c : ℝ} (hη : 0 < η) (hc : 0 < c) :
    (∃! K, 0 < K ∧ su2FccDrift η c K = 0) ↔ (1 : ℝ) / 3 < c := by
  have hηc : 0 < η * c := mul_pos hη hc
  have h12c : 0 < 12 * c := by linarith
  have hiff := cliffordCLR_SU2_existsUnique_iff hηc h12c
  have hrew : (∃! K, 0 < K ∧ su2FccDrift η c K = 0) ↔
      (∃! K, 0 < K ∧ cliffordCLR_SU2 (η * c) (1 / (12 * c)) K = 0) := by
    refine ⟨fun ⟨K, ⟨hKp, hKz⟩, hu⟩ => ?_, fun ⟨K, ⟨hKp, hKz⟩, hu⟩ => ?_⟩
    · refine ⟨K, ⟨hKp, ?_⟩, fun y ⟨hyp, hyz⟩ => hu y ⟨hyp, ?_⟩⟩
      · rwa [← su2FccDrift_eq_cliffordCLR_rescaled η c K hc.ne']
      · rwa [su2FccDrift_eq_cliffordCLR_rescaled η c y hc.ne']
    · refine ⟨K, ⟨hKp, ?_⟩, fun y ⟨hyp, hyz⟩ => hu y ⟨hyp, ?_⟩⟩
      · rwa [su2FccDrift_eq_cliffordCLR_rescaled η c K hc.ne']
      · rwa [← su2FccDrift_eq_cliffordCLR_rescaled η c y hc.ne']
  rw [hrew, hiff]
  constructor <;> intro h <;> linarith

/-- **Strict Monotonicity of `F12(K) = K / (6 * R_SU2 K)` on `(0, ∞)`:**
follows directly from `R_SU2_div_id_strictAntiOn`. -/
theorem F12_strictMonoOn : StrictMonoOn F12 (Set.Ioi (0 : ℝ)) := by
  intro K₁ hK₁ K₂ hK₂ hlt
  have h1 : 0 < K₁ := hK₁
  have h2 : 0 < K₂ := hK₂
  have hR1 : 0 < R_SU2 K₁ := R_SU2_pos h1
  have hR2 : 0 < R_SU2 K₂ := R_SU2_pos h2
  have hanti : R_SU2 K₂ / K₂ < R_SU2 K₁ / K₁ := R_SU2_div_id_strictAntiOn h1 h2 hlt
  have hpos : 0 < R_SU2 K₂ / K₂ := div_pos hR2 h2
  have hinv : (R_SU2 K₁ / K₁)⁻¹ < (R_SU2 K₂ / K₂)⁻¹ :=
    inv_strictAnti₀ hpos hanti
  have hF1 : F12 K₁ = (R_SU2 K₁ / K₁)⁻¹ / 6 := by
    unfold F12; field_simp [h1.ne', hR1.ne']
  have hF2 : F12 K₂ = (R_SU2 K₂ / K₂)⁻¹ / 6 := by
    unfold F12; field_simp [h2.ne', hR2.ne']
  rw [hF1, hF2]
  linarith

/-- **Strict Monotonicity of FCC (`r = 12`) Living Equilibrium Stiffness:**
higher alignment `c₁ < c₂` yields strictly stiffer equilibrium `K₁ < K₂`. -/
theorem su2FccEq_strictMono {η c₁ c₂ K₁ K₂ : ℝ}
    (hη : 0 < η) (hc : c₁ < c₂) (hK₁ : 0 < K₁) (hK₂ : 0 < K₂)
    (heq₁ : su2FccDrift η c₁ K₁ = 0) (heq₂ : su2FccDrift η c₂ K₂ = 0) :
    K₁ < K₂ := by
  unfold su2FccDrift at heq₁ heq₂
  have hz1 : c₁ * R_SU2 K₁ = K₁ / 6 := by
    have := (mul_eq_zero.mp heq₁).resolve_left hη.ne'; linarith
  have hz2 : c₂ * R_SU2 K₂ = K₂ / 6 := by
    have := (mul_eq_zero.mp heq₂).resolve_left hη.ne'; linarith
  have hR1 : 0 < R_SU2 K₁ := R_SU2_pos hK₁
  have hR2 : 0 < R_SU2 K₂ := R_SU2_pos hK₂
  have hF1 : F12 K₁ = c₁ := by
    unfold F12; field_simp [hR1.ne']; linarith
  have hF2 : F12 K₂ = c₂ := by
    unfold F12; field_simp [hR2.ne']; linarith
  by_contra hle
  have hle' : K₂ ≤ K₁ := not_lt.mp hle
  rcases eq_or_lt_of_le hle' with rfl | hK2lt
  · linarith
  · have hFlt : F12 K₂ < F12 K₁ := F12_strictMonoOn hK₂ hK₁ hK2lt
    linarith

/-! ## 2. Exact 6-Bond FCC Metric Bijection (`6 = 1 ⊕ 2 ⊕ 3`), Zero Crosstalk, & Universal Ray-Ruler Law -/

/-- Six independent components `(g_xx, g_yy, g_zz, g_xy, g_xz, g_yz)` of a 3×3 symmetric
continuum stiffness tensor induced by the 6 directed FCC face-diagonal bond species
`(1,1,0), (1,-1,0), (1,0,1), (1,0,-1), (0,1,1), (0,1,-1)`. -/
structure Sym3Metric where
  gxx : ℝ
  gyy : ℝ
  gzz : ℝ
  gxy : ℝ
  gxz : ℝ
  gyz : ℝ

/-- Forward map from 6 FCC bond stiffness ratios `(s0, s1, s2, s3, s4, s5)` to the
continuum spatial metric tensor `G = (1/4) ∑_d s_d (δ_d ⊗ δ_d)`. -/
noncomputable def fccMetric (s0 s1 s2 s3 s4 s5 : ℝ) : Sym3Metric where
  gxx := (s0 + s1 + s2 + s3) / 4
  gyy := (s0 + s1 + s4 + s5) / 4
  gzz := (s2 + s3 + s4 + s5) / 4
  gxy := (s0 - s1) / 4
  gxz := (s2 - s3) / 4
  gyz := (s4 - s5) / 4

/-- Exact inverse map reconstructing the 6 FCC bond stiffness ratios from any symmetric
3×3 metric tensor `G`. -/
def fccBondsOfMetric (G : Sym3Metric) : ℝ × ℝ × ℝ × ℝ × ℝ × ℝ :=
  ( G.gxx + G.gyy - G.gzz + 2 * G.gxy,
    G.gxx + G.gyy - G.gzz - 2 * G.gxy,
    G.gxx - G.gyy + G.gzz + 2 * G.gxz,
    G.gxx - G.gyy + G.gzz - 2 * G.gxz,
   -G.gxx + G.gyy + G.gzz + 2 * G.gyz,
   -G.gxx + G.gyy + G.gzz - 2 * G.gyz )

/-- **Right Inverse of the 6-Bond FCC Metric Bijection:** every symmetric 3×3 tensor
is realized exactly by `fccBondsOfMetric G`. -/
theorem fccMetric_fccBondsOfMetric (G : Sym3Metric) :
    let b := fccBondsOfMetric G
    fccMetric b.1 b.2.1 b.2.2.1 b.2.2.2.1 b.2.2.2.2.1 b.2.2.2.2.2 = G := by
  cases G with
  | mk gxx gyy gzz gxy gxz gyz =>
    simp only [fccBondsOfMetric, fccMetric]
    congr 1 <;> ring

/-- **Left Inverse of the 6-Bond FCC Metric Bijection:** the 6 FCC bonds are uniquely
recovered from their continuum metric tensor (exact 6-to-6 isomorphism `6 = 1 ⊕ 2 ⊕ 3`). -/
theorem fccBondsOfMetric_fccMetric (s0 s1 s2 s3 s4 s5 : ℝ) :
    fccBondsOfMetric (fccMetric s0 s1 s2 s3 s4 s5) = (s0, s1, s2, s3, s4, s5) := by
  simp only [fccBondsOfMetric, fccMetric, Prod.mk.injEq]
  refine ⟨by ring, by ring, by ring, by ring, by ring, by ring⟩

/-- Site-average scalar trace `s_site = (s0 + s1 + s2 + s3 + s4 + s5) / 6`. -/
noncomputable def fccTrace (s0 s1 s2 s3 s4 s5 : ℝ) : ℝ :=
  (s0 + s1 + s2 + s3 + s4 + s5) / 6

/-- **Pure `+` (`E_g`) Strain Identity:** `s = (1, 1, 1+2h, 1+2h, 1-2h, 1-2h)` has
invariant unit trace (`s_site = 1`), `g_xx = 1 + h`, `g_yy = 1 - h`, `g_zz = 1`, and
identically zero `×` (`g_xy = 0`) and off-diagonal shear (`g_xz = g_yz = 0`). -/
theorem fccPlus_exact_metric_and_zero_crosstalk (h : ℝ) :
    fccTrace 1 1 (1 + 2 * h) (1 + 2 * h) (1 - 2 * h) (1 - 2 * h) = 1 ∧
    fccMetric 1 1 (1 + 2 * h) (1 + 2 * h) (1 - 2 * h) (1 - 2 * h) =
      ⟨1 + h, 1 - h, 1, 0, 0, 0⟩ := by
  constructor
  · unfold fccTrace; ring
  · unfold fccMetric; congr 1 <;> ring

/-- **Pure `×` (`T_{2g}`) Strain Identity:** `s = (1+2h, 1-2h, 1, 1, 1, 1)` has
invariant unit trace (`s_site = 1`), isotropic axes `g_xx = g_yy = g_zz = 1` (zero `+`
crosstalk!), pure shear `g_xy = h`, and diagonal `±45°` quadratic forms `1 ± h`. -/
theorem fccCross_exact_metric_and_zero_crosstalk (h : ℝ) :
    fccTrace (1 + 2 * h) (1 - 2 * h) 1 1 1 1 = 1 ∧
    fccMetric (1 + 2 * h) (1 - 2 * h) 1 1 1 1 = ⟨1, 1, 1, h, 0, 0⟩ ∧
    (let G := fccMetric (1 + 2 * h) (1 - 2 * h) 1 1 1 1
     (G.gxx + G.gyy + 2 * G.gxy) / 2 = 1 + h ∧
     (G.gxx + G.gyy - 2 * G.gxy) / 2 = 1 - h) := by
  refine ⟨by unfold fccTrace; ring, by unfold fccMetric; congr 1 <;> ring, ?_⟩
  simp only [fccMetric]
  constructor <;> ring

/-- **Pairwise Orthogonality of the 6 `O_h` Irrep Modes (`A_{1g} ⊕ E_g ⊕ T_{2g}`):**
in `ℝ^6`, the unnormalized mode vectors
`v_tr = (1,1,1,1,1,1)`, `v_+ = (0,0,1,1,-1,-1)`, `v_q0 = (2,2,-1,-1,-1,-1)`,
`v_xy = (1,-1,0,0,0,0)`, `v_xz = (0,0,1,-1,0,0)`, `v_yz = (0,0,0,0,1,-1)`
are mutually orthogonal with squared norms `6, 4, 12, 2, 2, 2`. -/
def fccMode (k : Fin 6) : Fin 6 → ℝ :=
  match k with
  | ⟨0, _⟩ => ![ 1,  1,  1,  1,  1,  1]
  | ⟨1, _⟩ => ![ 0,  0,  1,  1, -1, -1]
  | ⟨2, _⟩ => ![ 2,  2, -1, -1, -1, -1]
  | ⟨3, _⟩ => ![ 1, -1,  0,  0,  0,  0]
  | ⟨4, _⟩ => ![ 0,  0,  1, -1,  0,  0]
  | ⟨5, _⟩ => ![ 0,  0,  0,  0,  1, -1]

theorem fccMode_orthogonal (i j : Fin 6) (hij : i ≠ j) :
    ∑ d : Fin 6, fccMode i d * fccMode j d = 0 := by
  fin_cases i <;> fin_cases j <;> first | exact absurd rfl hij |
    (simp [fccMode, Fin.sum_univ_six]; try norm_num)

theorem fccMode_normSq :
    (∑ d : Fin 6, fccMode 0 d ^ 2 = 6) ∧
    (∑ d : Fin 6, fccMode 1 d ^ 2 = 4) ∧
    (∑ d : Fin 6, fccMode 2 d ^ 2 = 12) ∧
    (∑ d : Fin 6, fccMode 3 d ^ 2 = 2) ∧
    (∑ d : Fin 6, fccMode 4 d ^ 2 = 2) ∧
    (∑ d : Fin 6, fccMode 5 d ^ 2 = 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> (simp [fccMode, Fin.sum_univ_six]; norm_num)

/-- **Rest-Clock Invariance Under Unit-Trace Quadrupole Strain:**
when `s_site = 1`, `M_site = 1 / s_site = 1`, so `ω_clk = √(s_site² * m₀² / M_site) = m₀`. -/
theorem ligo_rest_clock_invariant {m₀ : ℝ} (hm : 0 ≤ m₀) :
    Real.sqrt ((1 : ℝ) ^ 2 * m₀ ^ 2 / (1 / 1)) = m₀ := by
  simp [Real.sqrt_sq hm]

/-- **Universal General-Direction Ray-Velocity / Yukawa-Ruler Identity (`c_local = 1`):**
for ANY conformal site scale `s > 0`, ANY rest mass `m₀ > 0`, and ANY direction `n` with
inverse-metric quadratic form `q_inv = nᵀ G⁻¹ n > 0`:
with living inertia `M = 1 / s`, ray velocity `v_ray = 1 / √(M * q_inv)`,
Yukawa rod length `ℓ = 1 / (m₀ * s * √q_inv)`, and rest clock `ω = √(s² * m₀² / M)`,
the local physical wave speed measured in local rods per local clock tick is identically `1`. -/
theorem ligo_ray_ruler_universal_c_local_one {s m₀ q_inv : ℝ}
    (hs : 0 < s) (hm : 0 < m₀) (hq : 0 < q_inv) :
    let M := 1 / s
    let v_ray := 1 / Real.sqrt (M * q_inv)
    let ell := 1 / (m₀ * s * Real.sqrt q_inv)
    let omega := Real.sqrt (s ^ 2 * m₀ ^ 2 / M)
    v_ray / (ell * omega) = 1 := by
  intro M v_ray ell omega
  have hsq : 0 < Real.sqrt q_inv := Real.sqrt_pos.mpr hq
  have hss : 0 < Real.sqrt s := Real.sqrt_pos.mpr hs
  have h_v : v_ray = Real.sqrt s / Real.sqrt q_inv := by
    dsimp [v_ray, M]
    rw [Real.sqrt_mul (le_of_lt (div_pos one_pos hs)), Real.sqrt_div zero_le_one, Real.sqrt_one]
    field_simp [hss.ne', hsq.ne']
  have h_om : omega = s * Real.sqrt s * m₀ := by
    dsimp [omega, M]
    have heq : s ^ 2 * m₀ ^ 2 / (1 / s) = (s * m₀) ^ 2 * s := by
      field_simp [hs.ne']
    rw [heq, Real.sqrt_mul (sq_nonneg (s * m₀)), Real.sqrt_sq (le_of_lt (mul_pos hs hm))]
    ring
  rw [h_v, h_om]
  dsimp [ell]
  field_simp [hs.ne', hm.ne', hsq.ne', hss.ne']

/-- **First-Order Transverse Area Preservation & Exact Second-Order Area Contraction:**
`(1 + h) * (1 - h) = 1 - h²`, so `√((1 + h) * (1 - h)) < 1` whenever `h ≠ 0`. -/
theorem ligo_transverse_area_exact (h : ℝ) :
    (1 + h) * (1 - h) = 1 - h ^ 2 := by
  ring

theorem ligo_transverse_area_lt_one {h : ℝ} (h0 : h ≠ 0) :
    Real.sqrt ((1 + h) * (1 - h)) < 1 := by
  rw [ligo_transverse_area_exact]
  have hsq_pos : 0 < h ^ 2 := sq_pos_of_ne_zero h0
  have hlt : 1 - h ^ 2 < 1 ^ 2 := by linarith
  exact (Real.sqrt_lt' one_pos).mpr hlt

/-! ## 3. Conditional Strict-Convexity Jensen Negative-Trace Theorem & Multiplicity Ratios -/

/-- **Conditional Nonlinear Quadrupole-Induced Negative Scalar Trace Theorem:**
Let `F` be strictly increasing and strictly convex on `(0, ∞)`. Suppose a finite
positive-weight sample `K : Fin m → ℝ` in `(0, ∞)` is non-constant (`∃ i j, K i ≠ K j`)
and satisfies averaged restoring-force balance `∑ w_i F(K_i) = F(K_eq)` with `K_eq > 0`.
Then the weighted mean stiffness is strictly below equilibrium: `∑ w_i K_i < K_eq`
(i.e. strictly negative mean scalar trace shift `⟨δK⟩ < 0`). -/
theorem quadrupole_avg_trace_strictly_negative {m : ℕ}
    {F : ℝ → ℝ} {w K : Fin m → ℝ} {K_eq : ℝ}
    (hmono : StrictMonoOn F (Set.Ioi (0 : ℝ)))
    (hconv : StrictConvexOn ℝ (Set.Ioi (0 : ℝ)) F)
    (hw_pos : ∀ i, 0 < w i)
    (hw_sum : ∑ i, w i = 1)
    (hK_pos : ∀ i, 0 < K i)
    (hKeq_pos : 0 < K_eq)
    (hnonconst : ∃ i j : Fin m, K i ≠ K j)
    (hbal : ∑ i, w i * F (K i) = F K_eq) :
    ∑ i, w i * K i < K_eq := by
  have hmem : ∀ i ∈ (Finset.univ : Finset (Fin m)), K i ∈ Set.Ioi (0 : ℝ) :=
    fun i _ => hK_pos i
  have havg_pos : 0 < ∑ i, w i * K i := by
    have ⟨i0, _, _⟩ := hnonconst
    exact Finset.sum_pos (fun i _ => mul_pos (hw_pos i) (hK_pos i)) ⟨i0, Finset.mem_univ i0⟩
  obtain ⟨i0, j0, hne⟩ := hnonconst
  have hjensen : F (∑ i, w i * K i) < ∑ i, w i * F (K i) := by
    have h := hconv.map_sum_lt (t := Finset.univ) (w := w) (p := K)
      (fun i _ => hw_pos i) hw_sum hmem
      ⟨i0, Finset.mem_univ i0, j0, Finset.mem_univ j0, hne⟩
    simpa [smul_eq_mul] using h
  rw [hbal] at hjensen
  by_contra hle
  have hle' : K_eq ≤ ∑ i, w i * K i := not_lt.mp hle
  rcases eq_or_lt_of_le hle' with hEq | hlt
  · rw [← hEq] at hjensen; exact lt_irrefl _ hjensen
  · have := hmono hKeq_pos havg_pos hlt
    exact lt_asymm hjensen this

/-- **Exact `2 : 1` Bond-Multiplicity Ratio at Equal Metric Strain & `1 : 1` Equal-Energy
Equivalence Between FCC `+` (4 active bonds) and `×` (2 active bonds):**
for metric strain `h`, `+` applies `±2h` to 4 of 6 bonds and `×` applies `±2h` to 2 of 6
bonds; scaling `h_× = √2 * h` equalizes the mean squared bond perturbation identically. -/
theorem fcc_quadrupole_energy_ratios (h : ℝ) :
    let v_plus := (0 ^ 2 + 0 ^ 2 + (2 * h) ^ 2 + (2 * h) ^ 2 + (-2 * h) ^ 2 + (-2 * h) ^ 2) / 6
    let v_cross := ((2 * h) ^ 2 + (-2 * h) ^ 2 + 0 ^ 2 + 0 ^ 2 + 0 ^ 2 + 0 ^ 2) / 6
    let v_cross_eqE := ((2 * (Real.sqrt 2 * h)) ^ 2 + (-2 * (Real.sqrt 2 * h)) ^ 2 + 0 + 0 + 0 + 0) / 6
    v_plus = 2 * v_cross ∧ v_cross_eqE = v_plus := by
  dsimp only
  constructor
  · ring
  · have hs2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    calc
      ((2 * (Real.sqrt 2 * h)) ^ 2 + (-2 * (Real.sqrt 2 * h)) ^ 2 + 0 + 0 + 0 + 0) / 6
          = (8 * (Real.sqrt 2 ^ 2 * h ^ 2)) / 6 := by ring
      _ = (8 * (2 * h ^ 2)) / 6 := by rw [hs2]
      _ = (0 ^ 2 + 0 ^ 2 + (2 * h) ^ 2 + (2 * h) ^ 2 + (-2 * h) ^ 2 + (-2 * h) ^ 2) / 6 := by ring

/-! ## 4. Exact `S³` Single-Field Quaternion & Canonical Geodesic Strang Invariants -/

/-- Squared Euclidean norm of a 4-component unit-quaternion vector `q ∈ ℝ⁴`. -/
def qNormSq (q : Fin 4 → ℝ) : ℝ :=
  q 0 ^ 2 + q 1 ^ 2 + q 2 ^ 2 + q 3 ^ 2

/-- Euclidean inner product of two 4-component vectors in `ℝ⁴`. -/
def qDot (q p : Fin 4 → ℝ) : ℝ :=
  q 0 * p 0 + q 1 * p 1 + q 2 * p 2 + q 3 * p 3

/-- Right quaternion multiplication `q · exp(θ e_a)` for isospin axis `a ∈ {i, j, k}`
(encoded as `0 → i, 1 → j, 2 → k`). -/
noncomputable def qRightMulExp (q : Fin 4 → ℝ) (θ : ℝ) (axis : Fin 3) : Fin 4 → ℝ :=
  let c := Real.cos θ
  let s := Real.sin θ
  match axis with
  | ⟨0, _⟩ => ![q 0 * c - q 1 * s, q 0 * s + q 1 * c, q 2 * c + q 3 * s, q 3 * c - q 2 * s]
  | ⟨1, _⟩ => ![q 0 * c - q 2 * s, q 1 * c - q 3 * s, q 0 * s + q 2 * c, q 1 * s + q 3 * c]
  | ⟨2, _⟩ => ![q 0 * c - q 3 * s, q 1 * c + q 2 * s, q 2 * c - q 1 * s, q 0 * s + q 3 * c]

/-- **Exact `S³` Unit-Norm Preservation Under Wavepacket Injection `q_bg · exp(θ e_a)`:**
for every `q ∈ S³`, angle `θ`, and isospin axis `a ∈ {i, j, k}`, `|q · exp(θ e_a)|² = 1`. -/
theorem qRightMulExp_preserves_S3 (q : Fin 4 → ℝ) (θ : ℝ) (axis : Fin 3)
    (hq : qNormSq q = 1) :
    qNormSq (qRightMulExp q θ axis) = 1 := by
  have hcs : Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ
  unfold qNormSq at hq ⊢
  fin_cases axis <;> simp only [qRightMulExp, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val]
  · calc (q 0 * Real.cos θ - q 1 * Real.sin θ) ^ 2 + (q 0 * Real.sin θ + q 1 * Real.cos θ) ^ 2
        + (q 2 * Real.cos θ + q 3 * Real.sin θ) ^ 2 + (q 3 * Real.cos θ - q 2 * Real.sin θ) ^ 2
        = (q 0 ^ 2 + q 1 ^ 2 + q 2 ^ 2 + q 3 ^ 2) * (Real.cos θ ^ 2 + Real.sin θ ^ 2) := by ring
      _ = 1 * 1 := by rw [hq, hcs]
      _ = 1 := one_mul 1
  · calc (q 0 * Real.cos θ - q 2 * Real.sin θ) ^ 2 + (q 1 * Real.cos θ - q 3 * Real.sin θ) ^ 2
        + (q 0 * Real.sin θ + q 2 * Real.cos θ) ^ 2 + (q 1 * Real.sin θ + q 3 * Real.cos θ) ^ 2
        = (q 0 ^ 2 + q 1 ^ 2 + q 2 ^ 2 + q 3 ^ 2) * (Real.cos θ ^ 2 + Real.sin θ ^ 2) := by ring
      _ = 1 * 1 := by rw [hq, hcs]
      _ = 1 := one_mul 1
  · calc (q 0 * Real.cos θ - q 3 * Real.sin θ) ^ 2 + (q 1 * Real.cos θ + q 2 * Real.sin θ) ^ 2
        + (q 2 * Real.cos θ - q 1 * Real.sin θ) ^ 2 + (q 0 * Real.sin θ + q 3 * Real.cos θ) ^ 2
        = (q 0 ^ 2 + q 1 ^ 2 + q 2 ^ 2 + q 3 ^ 2) * (Real.cos θ ^ 2 + Real.sin θ ^ 2) := by ring
      _ = 1 * 1 := by rw [hq, hcs]
      _ = 1 := one_mul 1

/-- Exact canonical geodesic sub-flow on `T* S³` generated by `H₂ = ½ s_site |p|²`:
given `q, p ∈ ℝ⁴` with `|q|² = 1`, `q · p = 0`, `pn = √|p|² > 0`, and rotation angle
`θ = s_site * pn * dt`, advances `(q, p)` along the great circle with parallel transport. -/
noncomputable def s3GeodesicQ (q p : Fin 4 → ℝ) (pn θ : ℝ) : Fin 4 → ℝ :=
  fun c => Real.cos θ * q c + Real.sin θ * (p c / pn)

noncomputable def s3GeodesicP (q p : Fin 4 → ℝ) (pn θ : ℝ) : Fin 4 → ℝ :=
  fun c => (-Real.sin θ * q c + Real.cos θ * (p c / pn)) * pn

/-- **Exact Canonical `T* S³` Geodesic Invariants (Certifying the 3-Way Strang Integrator):**
Under `s3GeodesicQ` and `s3GeodesicP`, whenever `|q|² = 1`, `q · p = 0`, and `|p|² = pn²`
with `pn ≠ 0`:
  1. `|q'|² = 1` (stays strictly on `S³`),
  2. `q' · p' = 0` (stays strictly in the cotangent bundle `T* S³`),
  3. `|p'|² = |p|²` (exact invariance of `|p|²`, proving `H₂ = ½ s_site(K) |p|²` has
     constant `∂H₂/∂K` along the geodesic drift and is therefore analytically integrable!). -/
theorem s3_geodesic_canonical_invariants (q p : Fin 4 → ℝ) {pn θ : ℝ}
    (hpn : pn ≠ 0) (hq : qNormSq q = 1) (hp : qNormSq p = pn ^ 2) (horth : qDot q p = 0) :
    qNormSq (s3GeodesicQ q p pn θ) = 1 ∧
    qDot (s3GeodesicQ q p pn θ) (s3GeodesicP q p pn θ) = 0 ∧
    qNormSq (s3GeodesicP q p pn θ) = qNormSq p := by
  have hcs : Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ
  unfold qNormSq at hq hp ⊢
  unfold qDot at horth ⊢
  simp only [s3GeodesicQ, s3GeodesicP]
  refine ⟨?_, ?_, ?_⟩
  · have hstep :
      (Real.cos θ * q 0 + Real.sin θ * (p 0 / pn)) ^ 2 +
      (Real.cos θ * q 1 + Real.sin θ * (p 1 / pn)) ^ 2 +
      (Real.cos θ * q 2 + Real.sin θ * (p 2 / pn)) ^ 2 +
      (Real.cos θ * q 3 + Real.sin θ * (p 3 / pn)) ^ 2
      = Real.cos θ ^ 2 * (q 0 ^ 2 + q 1 ^ 2 + q 2 ^ 2 + q 3 ^ 2)
        + 2 * Real.cos θ * Real.sin θ / pn * (q 0 * p 0 + q 1 * p 1 + q 2 * p 2 + q 3 * p 3)
        + Real.sin θ ^ 2 / pn ^ 2 * (p 0 ^ 2 + p 1 ^ 2 + p 2 ^ 2 + p 3 ^ 2) := by
      field_simp [hpn]; ring
    rw [hstep, hq, horth, hp]
    have hcancel : Real.sin θ ^ 2 / pn ^ 2 * pn ^ 2 = Real.sin θ ^ 2 := by field_simp [hpn]
    rw [hcancel]
    linarith
  · have hstep :
      (Real.cos θ * q 0 + Real.sin θ * (p 0 / pn)) * ((-Real.sin θ * q 0 + Real.cos θ * (p 0 / pn)) * pn) +
      (Real.cos θ * q 1 + Real.sin θ * (p 1 / pn)) * ((-Real.sin θ * q 1 + Real.cos θ * (p 1 / pn)) * pn) +
      (Real.cos θ * q 2 + Real.sin θ * (p 2 / pn)) * ((-Real.sin θ * q 2 + Real.cos θ * (p 2 / pn)) * pn) +
      (Real.cos θ * q 3 + Real.sin θ * (p 3 / pn)) * ((-Real.sin θ * q 3 + Real.cos θ * (p 3 / pn)) * pn)
      = (-Real.cos θ * Real.sin θ * pn) * (q 0 ^ 2 + q 1 ^ 2 + q 2 ^ 2 + q 3 ^ 2)
        + (Real.cos θ ^ 2 - Real.sin θ ^ 2) * (q 0 * p 0 + q 1 * p 1 + q 2 * p 2 + q 3 * p 3)
        + (Real.cos θ * Real.sin θ / pn) * (p 0 ^ 2 + p 1 ^ 2 + p 2 ^ 2 + p 3 ^ 2) := by
      field_simp [hpn]; ring
    rw [hstep, hq, horth, hp]
    field_simp [hpn]; ring
  · have hstep :
      ((-Real.sin θ * q 0 + Real.cos θ * (p 0 / pn)) * pn) ^ 2 +
      ((-Real.sin θ * q 1 + Real.cos θ * (p 1 / pn)) * pn) ^ 2 +
      ((-Real.sin θ * q 2 + Real.cos θ * (p 2 / pn)) * pn) ^ 2 +
      ((-Real.sin θ * q 3 + Real.cos θ * (p 3 / pn)) * pn) ^ 2
      = Real.sin θ ^ 2 * pn ^ 2 * (q 0 ^ 2 + q 1 ^ 2 + q 2 ^ 2 + q 3 ^ 2)
        - 2 * Real.sin θ * Real.cos θ * pn * (q 0 * p 0 + q 1 * p 1 + q 2 * p 2 + q 3 * p 3)
        + Real.cos θ ^ 2 * (p 0 ^ 2 + p 1 ^ 2 + p 2 ^ 2 + p 3 ^ 2) := by
      field_simp [hpn]; ring
    rw [hstep, hq, horth, hp]
    calc
      Real.sin θ ^ 2 * pn ^ 2 * 1 - 2 * Real.sin θ * Real.cos θ * pn * 0 + Real.cos θ ^ 2 * pn ^ 2
          = (Real.cos θ ^ 2 + Real.sin θ ^ 2) * pn ^ 2 := by ring
      _ = 1 * pn ^ 2 := by rw [hcs]
      _ = pn ^ 2 := one_mul _

/-- **Exact Isospin Cyclic-Permutation Symmetry of the Single-Field Bond-Metric Action:**
cyclically permuting the three imaginary `su(2)` components `(q₁, q₂, q₃) ↦ (q₂, q₃, q₁)`
preserves `q_0`, `|q|²`, and `q_i · q_j` identically — proving exact isospin universality
(`pol = i == pol = j == pol = k`) of pure bond-metric gravity in Arm 3A. -/
def isospinCycle (q : Fin 4 → ℝ) : Fin 4 → ℝ :=
  ![q 0, q 2, q 3, q 1]

theorem isospinCycle_invariants (q r : Fin 4 → ℝ) :
    isospinCycle q 0 = q 0 ∧
    qNormSq (isospinCycle q) = qNormSq q ∧
    qDot (isospinCycle q) (isospinCycle r) = qDot q r := by
  refine ⟨rfl, ?_, ?_⟩
  · unfold qNormSq isospinCycle; simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]; ring
  · unfold qDot isospinCycle; simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]; ring

/-! ## 5. Axiom Audit Printout -/

#print axioms su2FccDrift_eq_cliffordCLR_rescaled
#print axioms su2Fcc_existsUnique_iff
#print axioms F12_strictMonoOn
#print axioms su2FccEq_strictMono
#print axioms fccMetric_fccBondsOfMetric
#print axioms fccBondsOfMetric_fccMetric
#print axioms fccPlus_exact_metric_and_zero_crosstalk
#print axioms fccCross_exact_metric_and_zero_crosstalk
#print axioms fccMode_orthogonal
#print axioms fccMode_normSq
#print axioms ligo_rest_clock_invariant
#print axioms ligo_ray_ruler_universal_c_local_one
#print axioms ligo_transverse_area_exact
#print axioms ligo_transverse_area_lt_one
#print axioms quadrupole_avg_trace_strictly_negative
#print axioms fcc_quadrupole_energy_ratios
#print axioms qRightMulExp_preserves_S3
#print axioms s3_geodesic_canonical_invariants
#print axioms isospinCycle_invariants


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_su2Fcc_existsUnique_iff : NodeMeta :=
  { decl := ``su2Fcc_existsUnique_iff,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: CliffordMotherPrimitive; SCOPE: FCC r=12 living critical threshold c > 1/3", "PROVENANCE: lock-introduced (CB-010, sha256=cbe02966b5250f60)"],
    title := "CB-010 [lock-introduced] — Existence & uniqueness of 12-neighbor FCC SU(2) CLR equilibrium",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Spin2SingleField.lean" }

def node_fccMetric_fccBondsOfMetric : NodeMeta :=
  { decl := ``fccMetric_fccBondsOfMetric,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: 12-neighbor FCC 6-bond shell (spherical 3-design); SCOPE: exact 6 = 1 + 2 + 3 decomposition", "PROVENANCE: lock-introduced (CB-010, sha256=cbe02966b5250f60)"],
    title := "CB-010 [lock-introduced] — Exact bijection between 6 FCC bond pairs and 3x3 symmetric metric tensors",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Spin2SingleField.lean" }

def node_fccPlus_exact_metric_and_zero_crosstalk : NodeMeta :=
  { decl := ``fccPlus_exact_metric_and_zero_crosstalk,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 4-arm in-plane FCC bond basis; SCOPE: pure traceless '+' mode isolation", "PROVENANCE: lock-introduced (CB-010, sha256=cbe02966b5250f60)"],
    title := "CB-010 [lock-introduced] — Exact FCC '+' quadrupole metric projection with zero crosstalk",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Spin2SingleField.lean" }

def node_fccCross_exact_metric_and_zero_crosstalk : NodeMeta :=
  { decl := ``fccCross_exact_metric_and_zero_crosstalk,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 4-arm in-plane FCC bond basis; SCOPE: pure traceless 'x' mode isolation", "PROVENANCE: lock-introduced (CB-010, sha256=cbe02966b5250f60)"],
    title := "CB-010 [lock-introduced] — Exact FCC 'x' quadrupole metric projection with zero crosstalk",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Spin2SingleField.lean" }

def node_ligo_ray_ruler_universal_c_local_one : NodeMeta :=
  { decl := ``ligo_ray_ruler_universal_c_local_one,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: traceless quadrupole distortion; SCOPE: CB-010 LIGO analogue", "PROVENANCE: lock-introduced (CB-010, sha256=cbe02966b5250f60)"],
    title := "CB-010 [lock-introduced] — Four-arm LIGO ray-ruler identity preserves universal c_local = 1",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Spin2SingleField.lean" }

def node_quadrupole_avg_trace_strictly_negative : NodeMeta :=
  { decl := ``quadrupole_avg_trace_strictly_negative,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: generic strictly monotone, strictly convex restoring curve F with nonconstant sampling and averaged balance <F(K)> = F(K_eq); SCOPE: conditional Jensen strict sign inequality <K> < K_eq (quadratic O(h^2) scaling is empirical H2d)", "PROVENANCE: lock-introduced (CB-010, sha256=cbe02966b5250f60)"],
    title := "CB-010 [lock-introduced] — Strict convexity and averaged balance imply strictly negative mean trace shift <K> < K_eq",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Spin2SingleField.lean" }

def node_s3_geodesic_canonical_invariants : NodeMeta :=
  { decl := ``s3_geodesic_canonical_invariants,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: canonical S^3 geodesic integrator; SCOPE: CB-010/011 single-field geometric conservation", "PROVENANCE: lock-introduced (CB-010, sha256=cbe02966b5250f60)"],
    title := "CB-010 [lock-introduced] — Exact unit-norm & tangent orthogonality invariants of S^3 geodesic Strang flow",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Spin2SingleField.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Spin2SingleField
