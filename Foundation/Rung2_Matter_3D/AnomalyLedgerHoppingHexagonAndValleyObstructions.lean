/-
Rung 2 (matter / 3D) — GENERATION-UNIVERSAL AXIAL ANOMALY LEDGER & SM DYNKIN UNIVERSALITY,
GAUGED `U(1)_{B-L}` 15-VS-16 WEYL ANOMALY (`ν_R` NECESSITY) & EXACT `su(3)` CENTRALIZER IN
`su(4)` / `sl(4, ℂ)` (`su(2)_L` OBSTRUCTION), 3D DIAMOND GIRTH-6 HOPPING-EXPANSION GAUGE
INDEPENDENCE THROUGH `κ⁵` & CHAIR-HEXAGON FLUX AT `κ⁶`, `X`-VALLEY `D_{2d}` UNIAXIAL VELOCITY
ANISOTROPY & EXACT CIRCULANT `C₃` CKM NO-GO, AND ROUTE D′ `N₅`-CANCELLATION, KAPLAN TUNNELING
SCALING, SM SUPERTRACE & SCHA LAMBERT SPINODAL BOUND (Module 43).

Directly builds on:
- `Foundation.Rung2.δ` (`Diamond.lean`: exact tetrahedral bond vectors);
- `Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly` (Module 41: directly reuses
  `dft3Matrix`, `omega3`, `jarlskog`, `dft3_unitary_and_nonzero_jarlskog`, and complements
  Module 41's SM chiral anomaly and `SU(4) → SU(3)_c × U(1)_{B-L}` branching theorems);
- `Foundation.Rung2.AlphaSkeletonAndHexagonLoop` (Module 42: `diamondBondR`,
  `diamond_no_closed_walk_odd`, `diamond_no_closed_walk_3`, `diamond_no_closed_walk_5`,
  `diamond_no_closed_walk_2`, `diamond_no_closed_walk_4`, `diamond_closed_walk_6_classification`,
  `orientedChairHexagons`, `unorientedChairHexagons`).

HONEST EPISTEMIC SCOPE (100% explicit — no overclaiming):
- Every theorem below is an exact algebraic, combinatorial, Lie-algebraic, or real-analytic theorem
  about the stated mathematical structures (`root := .mathematics`).
- Part 1 proves exact rational identities for the 3-generation axial anomaly sums `qcdAnomaly` and
  `emAnomaly` and for 1-generation SM gauge Dynkin indices (and their GUT-normalized ratio
  `3/5 * sumY2_1gen = 2`). It does NOT derive 1-loop QFT anomaly diagrams or vacuum polarization
  integrals from a continuum/lattice path integral.
- Part 2 proves exact 15-vs-16 `B - L` anomaly arithmetic (`bl_linear_15 = bl_cubic_15 = -1 ≠ 0`,
  unique cancellation at `qν = 1`) and the exact matrix centralizer of block-diagonal `su(3)` in
  `sl(4, ℂ)` (`ℂ · genBL`) and `su(4)` (`i ℝ · genBL`), yielding an exact algebraic obstruction to
  embedding any non-Abelian Lie subalgebra (in particular `su(2)_L`) in that centralizer. It does
  NOT prove dynamical gauge symmetry breaking or rule out independent electroweak sectors outside
  `su(4)`.
- Part 3 proves on 3D diamond (`Foundation.Rung2.δ`) with arbitrary `U(1)` bond Peierls phases
  `phase : (Fin 3 → ℤ) → Fin 4 → ℝ` that: (a) odd closed walks of lengths 1, 3, 5 do not exist,
  (b) ALL closed 2-walks and 4-walks have identically zero Peierls flux (for EVERY `phase`),
  (c) ALL backtracking closed 6-walks also have zero flux, while the 24 non-backtracking closed
  6-walks are chair hexagons pairing into 12 gauge-invariant `2 cos Φ` terms, with an explicit
  Landau-gauge witness achieving `Φ = π` and `cos Φ = -1 < 1`. It does NOT construct the full
  interacting functional determinant `-ln det(1 - κ H[U])` on an infinite Hilbert space.
- Part 4 proves (a) the exact 2-dimensional uniaxial subspace of `D_{2d}`-invariant `3 × 3` real
  symmetric tensors (`diag(v_⊥, v_⊥, v_∥)`) showing isotropy is codimension-1, and (b) exact
  simultaneous diagonalization of all `C₃`-circulant `3 × 3` complex matrices by `dft3Matrix`,
  giving trivial CKM `dft3Matrixᴴ * dft3Matrix = 1` and basis-independent vanishing
  `[M_u M_uᴴ, M_d M_dᴴ] = 0` (`det = 0`) for any two `C₃`-circulant mass matrices. It does NOT
  compute measured CKM mixing angles or dynamical `C₃`-breaking Yukawa textures.
- Part 5 proves exact algebraic consequences of the stated Route D′ and Kaplan scaling hypotheses,
  combinatorial SM real-DOF supertrace arithmetic (`28 - 90 = -62`, `28 - 96 = -68` vs `4 - 4 = 0`),
  and the exact real-analytic spinodal bound `u exp(-u) ≤ exp(-1)` with unique maximizer `u = 1`
  and nonexistence of solutions for `c > exp(-1)`. The Route D′ and Kaplan scaling equations are
  taken as explicit hypotheses, NOT derived from 5D lattice dynamics.

WHAT IS PROVEN (5 parts, 5 registered Rung-2 `NodeMeta` records; `0 sorry`, `0 axiom`,
`0 native_decide`, `0` global instances; strictly standard Lean axioms
`[propext, Classical.choice, Quot.sound]`; all `root := .mathematics`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.Diamond
import Foundation.Rung2_Matter_3D.CenterSymmetryChiralDomainWallAndSu4Anomaly
import Foundation.Rung2_Matter_3D.AlphaSkeletonAndHexagonLoop

namespace Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions

open Foundation.Meta
open Foundation.Rung2
open Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly
open Foundation.Rung2.AlphaSkeletonAndHexagonLoop
open scoped Matrix

/-! ## Part 1 — Generation-Universal Axial Anomaly Ledger & SM Dynkin Universality -/

section AxialAnomalyLedgerAndDynkin

/-- 3-generation QCD gluon axial anomaly coefficient `N = 3 (X_u + X_d)` for generation-universal
quark axial charges `(X_u, X_d)`. -/
def qcdAnomaly (Xu Xd : ℚ) : ℚ := 3 * (Xu + Xd)

/-- 3-generation EM photon axial anomaly coefficient `E = 6 ((4/3) X_u + (1/3) X_d + X_e)` for
generation-universal fermion axial charges `(X_u, X_d, X_e)`. -/
def emAnomaly (Xu Xd Xe : ℚ) : ℚ :=
  6 * ((4 / 3 : ℚ) * Xu + (1 / 3 : ℚ) * Xd + Xe)

/-- **Unique maximal EM anomaly (`E = 16`) forces nonzero QCD anomaly (`N = 6`):**
for unit axial signs `Xu, Xd, Xe ∈ {-1, 1}`, `emAnomaly Xu Xd Xe = 16` holds iff
`Xu = 1 ∧ Xd = 1 ∧ Xe = 1`, which forces `qcdAnomaly Xu Xd = 6 ≠ 0` (and `E / N = 8 / 3`). -/
theorem emAnomaly_eq_16_iff_all_one {Xu Xd Xe : ℚ}
    (hu : Xu ∈ ({-1, 1} : Set ℚ)) (hd : Xd ∈ ({-1, 1} : Set ℚ))
    (he : Xe ∈ ({-1, 1} : Set ℚ)) :
    (emAnomaly Xu Xd Xe = 16 ↔ Xu = 1 ∧ Xd = 1 ∧ Xe = 1) ∧
    (emAnomaly Xu Xd Xe = 16 → qcdAnomaly Xu Xd = 6 ∧ qcdAnomaly Xu Xd ≠ 0) := by
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hu hd he
  constructor
  · constructor
    · intro h
      rcases hu with rfl | rfl <;> rcases hd with rfl | rfl <;> rcases he with rfl | rfl <;>
        (unfold emAnomaly at h; norm_num at h)
      exact ⟨rfl, rfl, rfl⟩
    · rintro ⟨rfl, rfl, rfl⟩
      unfold emAnomaly
      norm_num
  · intro h
    have hall : Xu = 1 ∧ Xd = 1 ∧ Xe = 1 := by
      rcases hu with rfl | rfl <;> rcases hd with rfl | rfl <;> rcases he with rfl | rfl <;>
        (unfold emAnomaly at h; norm_num at h)
      exact ⟨rfl, rfl, rfl⟩
    rcases hall with ⟨rfl, rfl, rfl⟩
    unfold qcdAnomaly
    norm_num

/-- **Exact QCD anomaly cancellation condition:** `qcdAnomaly Xu Xd = 0 ↔ Xd = -Xu`. -/
theorem qcdAnomaly_eq_zero_iff (Xu Xd : ℚ) :
    qcdAnomaly Xu Xd = 0 ↔ Xd = -Xu := by
  unfold qcdAnomaly
  constructor <;> intro h <;> linarith

/-- **Complete QCD-anomaly-free EM anomaly spectrum for unit axial signs:**
when `Xu, Xd, Xe ∈ {-1, 1}` and `qcdAnomaly Xu Xd = 0`, the ONLY possible values of
`emAnomaly Xu Xd Xe` are `12, 0, -12` (all three realized, e.g. at `(1,-1,1)`, `(1,-1,-1)`,
and `(-1,1,-1)`), and `emAnomaly Xu Xd Xe = 12 ↔ Xu = 1 ∧ Xd = -1 ∧ Xe = 1`. -/
theorem qcd_anomaly_free_em_values {Xu Xd Xe : ℚ}
    (hu : Xu ∈ ({-1, 1} : Set ℚ)) (hd : Xd ∈ ({-1, 1} : Set ℚ))
    (he : Xe ∈ ({-1, 1} : Set ℚ)) (hqcd : qcdAnomaly Xu Xd = 0) :
    (emAnomaly Xu Xd Xe = 12 ∨ emAnomaly Xu Xd Xe = 0 ∨ emAnomaly Xu Xd Xe = -12) ∧
    (emAnomaly Xu Xd Xe = 12 ↔ Xu = 1 ∧ Xd = -1 ∧ Xe = 1) ∧
    (qcdAnomaly 1 (-1) = 0 ∧ emAnomaly 1 (-1) (-1) = 0) ∧
    (qcdAnomaly (-1) 1 = 0 ∧ emAnomaly (-1) 1 (-1) = -12) := by
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hu hd he
  refine ⟨?_, ?_, ⟨by unfold qcdAnomaly; norm_num, by unfold emAnomaly; norm_num⟩,
    ⟨by unfold qcdAnomaly; norm_num, by unfold emAnomaly; norm_num⟩⟩
  · rcases hu with rfl | rfl <;> rcases hd with rfl | rfl <;> rcases he with rfl | rfl <;>
      (unfold qcdAnomaly at hqcd; norm_num at hqcd) <;> (unfold emAnomaly; norm_num)
  · constructor
    · intro h
      rcases hu with rfl | rfl <;> rcases hd with rfl | rfl <;> rcases he with rfl | rfl <;>
        (unfold qcdAnomaly at hqcd; norm_num at hqcd) <;>
        (unfold emAnomaly at h; norm_num at h)
      exact ⟨rfl, rfl, rfl⟩
    · rintro ⟨rfl, rfl, rfl⟩
      unfold emAnomaly
      norm_num

/-- **Lepton-only axial charge assignment (`X_u = X_d = 0, X_e = 1`):**
vanishing QCD anomaly `N = 0` and EM anomaly `E = 6`. -/
theorem lepton_only_em_anomaly :
    qcdAnomaly 0 0 = 0 ∧ emAnomaly 0 0 1 = 6 := by
  unfold qcdAnomaly emAnomaly
  norm_num

/-- 1-generation SM `SU(3)_c` Weyl Dynkin index sum (`Q_L: 2·(1/2)`, `u_R^c: 1/2`, `d_R^c: 1/2`,
leptons `0`). -/
def sumT3_1gen : ℚ := 2 * (1 / 2) + 1 * (1 / 2) + 1 * (1 / 2) + 0 + 0

/-- 1-generation SM `SU(2)_L` Weyl Dynkin index sum (`Q_L: 3·(1/2)`, `L_L: 1·(1/2)`,
singlets `0`). -/
def sumT2_1gen : ℚ := 3 * (1 / 2) + 0 + 0 + 1 * (1 / 2) + 0

/-- 1-generation SM `U(1)_Y` Weyl hypercharge-squared sum `∑ d_3 d_2 Y²` over
`(Q_L, u_R^c, d_R^c, L_L, e_R^c)` with canonical hypercharges `(1/6, -2/3, 1/3, -1/2, 1)`. -/
def sumY2_1gen : ℚ :=
  6 * (1 / 6 : ℚ) ^ 2 + 3 * (-2 / 3 : ℚ) ^ 2 + 3 * (1 / 3 : ℚ) ^ 2 +
  2 * (-1 / 2 : ℚ) ^ 2 + 1 * (1 : ℚ) ^ 2

/-- 1-generation SM `SU(3)_c` Weyl Dynkin sum including a sterile right-handed neutrino `ν_R^c ~ (1,1)_0`. -/
def sumT3_1gen_with_nuR : ℚ := sumT3_1gen + 0

/-- 1-generation SM `SU(2)_L` Weyl Dynkin sum including `ν_R^c ~ (1,1)_0`. -/
def sumT2_1gen_with_nuR : ℚ := sumT2_1gen + 0

/-- 1-generation SM `U(1)_Y` Weyl hypercharge-squared sum including `ν_R^c ~ (1,1)_0` (`Y = 0`). -/
def sumY2_1gen_with_nuR : ℚ := sumY2_1gen + 1 * (0 : ℚ) ^ 2

/-- **1-Generation SM Dynkin Universality (Route D′ GUT-free coupling equality):**
for 1 SM generation (`Q_L, u_R^c, d_R^c, L_L, e_R^c`), both without and with a sterile `ν_R^c ~ (1,1)_0`,
all three gauge Dynkin sums equal `2` in GUT hypercharge normalization `(3 / 5) * sumY2_1gen = 2`
(with `sumY2_1gen = 10 / 3` and tree-level weak mixing ratio `(3/5) / (1 + 3/5) = 3/8`). -/
theorem sm_one_gen_dynkin_universality :
    sumT3_1gen = 2 ∧
    sumT2_1gen = 2 ∧
    sumY2_1gen = 10 / 3 ∧
    (3 / 5 : ℚ) * sumY2_1gen = 2 ∧
    sumT3_1gen_with_nuR = 2 ∧
    sumT2_1gen_with_nuR = 2 ∧
    (3 / 5 : ℚ) * sumY2_1gen_with_nuR = 2 ∧
    ((3 / 5 : ℚ) / (1 + 3 / 5) = 3 / 8) := by
  unfold sumT3_1gen_with_nuR sumT2_1gen_with_nuR sumY2_1gen_with_nuR sumT3_1gen sumT2_1gen sumY2_1gen
  norm_num

/-- **Headline Theorem 1 (Part 1 — Axial Anomaly Ledger & SM Dynkin Universality):** -/
theorem axial_anomaly_ledger_and_dynkin_universality :
    (∀ Xu Xd Xe : ℚ, Xu ∈ ({-1, 1} : Set ℚ) → Xd ∈ ({-1, 1} : Set ℚ) → Xe ∈ ({-1, 1} : Set ℚ) →
      (emAnomaly Xu Xd Xe = 16 ↔ Xu = 1 ∧ Xd = 1 ∧ Xe = 1) ∧
      (emAnomaly Xu Xd Xe = 16 → qcdAnomaly Xu Xd = 6 ∧ qcdAnomaly Xu Xd ≠ 0)) ∧
    (∀ Xu Xd : ℚ, qcdAnomaly Xu Xd = 0 ↔ Xd = -Xu) ∧
    (∀ Xu Xd Xe : ℚ, Xu ∈ ({-1, 1} : Set ℚ) → Xd ∈ ({-1, 1} : Set ℚ) → Xe ∈ ({-1, 1} : Set ℚ) →
      qcdAnomaly Xu Xd = 0 →
      (emAnomaly Xu Xd Xe = 12 ∨ emAnomaly Xu Xd Xe = 0 ∨ emAnomaly Xu Xd Xe = -12) ∧
      (emAnomaly Xu Xd Xe = 12 ↔ Xu = 1 ∧ Xd = -1 ∧ Xe = 1) ∧
      (qcdAnomaly 1 (-1) = 0 ∧ emAnomaly 1 (-1) (-1) = 0) ∧
      (qcdAnomaly (-1) 1 = 0 ∧ emAnomaly (-1) 1 (-1) = -12)) ∧
    (qcdAnomaly 0 0 = 0 ∧ emAnomaly 0 0 1 = 6) ∧
    (sumT3_1gen = 2 ∧ sumT2_1gen = 2 ∧ sumY2_1gen = 10 / 3 ∧ (3 / 5 : ℚ) * sumY2_1gen = 2 ∧
     sumT3_1gen_with_nuR = 2 ∧ sumT2_1gen_with_nuR = 2 ∧ (3 / 5 : ℚ) * sumY2_1gen_with_nuR = 2 ∧
     (3 / 5 : ℚ) / (1 + 3 / 5) = 3 / 8) :=
  ⟨fun _ _ _ hu hd he => emAnomaly_eq_16_iff_all_one hu hd he,
   qcdAnomaly_eq_zero_iff,
   fun _ _ _ hu hd he hq => qcd_anomaly_free_em_values hu hd he hq,
   lepton_only_em_anomaly,
   sm_one_gen_dynkin_universality⟩

end AxialAnomalyLedgerAndDynkin

/-! ## Part 2 — Gauged `U(1)_{B-L}` 15-vs-16 Weyl Anomaly (`ν_R` Necessity) & Exact `su(3)` Centralizer in `su(4)` -/

section BLAnomalyAndSu3Centralizer

/-- Linear `[grav]² U(1)_{B-L}` anomaly sum on 15 left-handed Weyl fermions per generation:
`6 × (1/3) + 3 × (-1/3) + 3 × (-1/3) + 2 × (-1) + 1 × (+1)`. -/
def bl_linear_15 : ℚ :=
  6 * (1 / 3 : ℚ) + 3 * (-1 / 3 : ℚ) + 3 * (-1 / 3 : ℚ) + 2 * (-1 : ℚ) + 1 * (1 : ℚ)

/-- Cubic `[U(1)_{B-L}]³` anomaly sum on 15 left-handed Weyl fermions per generation:
`6 × (1/3)³ + 3 × (-1/3)³ + 3 × (-1/3)³ + 2 × (-1)³ + 1 × (+1)³`. -/
def bl_cubic_15 : ℚ :=
  6 * (1 / 3 : ℚ) ^ 3 + 3 * (-1 / 3 : ℚ) ^ 3 + 3 * (-1 / 3 : ℚ) ^ 3 +
  2 * (-1 : ℚ) ^ 3 + 1 * (1 : ℚ) ^ 3

/-- Linear `[grav]² U(1)_{B-L}` anomaly sum with a 16th Weyl fermion `ν_R^c` of `B - L` charge `qν`. -/
def bl_linear_16 (qν : ℚ) : ℚ := bl_linear_15 + qν

/-- Cubic `[U(1)_{B-L}]³` anomaly sum with a 16th Weyl fermion `ν_R^c` of `B - L` charge `qν`. -/
def bl_cubic_16 (qν : ℚ) : ℚ := bl_cubic_15 + qν ^ 3

/-- **Gauged `U(1)_{B-L}` 15-vs-16 Weyl Anomaly & Unique `ν_R^c` Necessity:**
1. On 15 Weyl fermions per generation, BOTH linear and cubic `B - L` anomalies are `-1 ≠ 0`
   (while the mixed `[SU(3)]²(B-L)`, `[SU(2)]²(B-L)`, `Y²(B-L)`, and `Y(B-L)²` sums already vanish);
2. Adding a 16th Weyl fermion `ν_R^c` with rational charge `qν : ℚ`, linear cancellation holds iff
   `qν = 1`, AND cubic cancellation holds iff `qν = 1`! -/
theorem bl_anomaly_15_nonzero_and_nuR_uniqueness :
    bl_linear_15 = -1 ∧ bl_linear_15 ≠ 0 ∧
    bl_cubic_15 = -1 ∧ bl_cubic_15 ≠ 0 ∧
    (2 * (1 / 3 : ℚ) + (-1 / 3) + (-1 / 3) = 0 ∧
     3 * (1 / 3 : ℚ) + 1 * (-1) = 0 ∧
     6 * (1 / 6 : ℚ) ^ 2 * (1 / 3) + 3 * (-2 / 3) ^ 2 * (-1 / 3) +
       3 * (1 / 3) ^ 2 * (-1 / 3) + 2 * (-1 / 2) ^ 2 * (-1) + 1 * 1 ^ 2 * 1 = 0 ∧
     6 * (1 / 6 : ℚ) * (1 / 3) ^ 2 + 3 * (-2 / 3) * (-1 / 3) ^ 2 +
       3 * (1 / 3) * (-1 / 3) ^ 2 + 2 * (-1 / 2) * (-1) ^ 2 + 1 * 1 * 1 ^ 2 = 0) ∧
    (∀ qν : ℚ, bl_linear_16 qν = 0 ↔ qν = 1) ∧
    (∀ qν : ℚ, bl_cubic_16 qν = 0 ↔ qν = 1) := by
  refine ⟨by unfold bl_linear_15; norm_num, by unfold bl_linear_15; norm_num,
    by unfold bl_cubic_15; norm_num, by unfold bl_cubic_15; norm_num,
    ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩, ?_, ?_⟩
  · intro qν
    unfold bl_linear_16 bl_linear_15
    constructor <;> intro h <;> linarith
  · intro qν
    unfold bl_cubic_16 bl_cubic_15
    constructor
    · intro h
      have hfact : (qν - 1) * (qν ^ 2 + qν + 1) = 0 := by linarith
      have hpos : (0 : ℚ) < qν ^ 2 + qν + 1 := by nlinarith [sq_nonneg (qν + 1 / 2)]
      rcases mul_eq_zero.mp hfact with h1 | h2
      · linarith
      · linarith
    · rintro rfl
      norm_num

/-- Skew-Hermitian traceless Lie algebra `su(4) ⊂ M₄(ℂ)`. -/
def IsInSU4 (X : Matrix (Fin 4) (Fin 4) ℂ) : Prop :=
  Xᴴ = -X ∧ Matrix.trace X = 0

/-- Block-diagonal `su(3) ⊂ su(4)` subalgebra: traceless skew-Hermitian `4 × 4` matrices whose
4th row and 4th column vanish identically. -/
def IsBlockSU3 (X : Matrix (Fin 4) (Fin 4) ℂ) : Prop :=
  IsInSU4 X ∧ ∀ i : Fin 4, X i 3 = 0 ∧ X 3 i = 0

/-- Canonical traceless `U(1)_{B-L}` generator `genBL = diag(1, 1, 1, -3) ∈ sl(4, ℂ)`
(matching `3 × tetrahedralBLCharge` up to index permutation `0 ↔ 3`: `1, 1, 1, -3`, with
`i · genBL ∈ su(4)`). -/
def genBL : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.diagonal ![(1 : ℂ), 1, 1, -3]

/-- Explicit 8-element skew-Hermitian generating basis of block-diagonal `su(3) ⊂ su(4)`:
`i(E₀₀-E₁₁)`, `i(E₁₁-E₂₂)`, `E₀₁-E₁₀`, `i(E₀₁+E₁₀)`, `E₀₂-E₂₀`, `i(E₀₂+E₂₀)`, `E₁₂-E₂₁`, `i(E₁₂+E₂₁)`. -/
def su3Basis : Fin 8 → Matrix (Fin 4) (Fin 4) ℂ
  | 0 => Matrix.diagonal ![Complex.I, -Complex.I, 0, 0]
  | 1 => Matrix.diagonal ![0, Complex.I, -Complex.I, 0]
  | 2 => !![0, 1, 0, 0; -1, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, 0]
  | 3 => !![0, Complex.I, 0, 0; Complex.I, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, 0]
  | 4 => !![0, 0, 1, 0; 0, 0, 0, 0; -1, 0, 0, 0; 0, 0, 0, 0]
  | 5 => !![0, 0, Complex.I, 0; 0, 0, 0, 0; Complex.I, 0, 0, 0; 0, 0, 0, 0]
  | 6 => !![0, 0, 0, 0; 0, 0, 1, 0; 0, -1, 0, 0; 0, 0, 0, 0]
  | 7 => !![0, 0, 0, 0; 0, 0, Complex.I, 0; 0, Complex.I, 0, 0; 0, 0, 0, 0]

/-- Every one of the 8 explicit basis matrices `su3Basis k` lies in block-diagonal `su(3) ⊂ su(4)`. -/
theorem su3Basis_mem_blockSU3 (k : Fin 8) : IsBlockSU3 (su3Basis k) := by
  fin_cases k <;> refine ⟨⟨?_, ?_⟩, ?_⟩
  all_goals
    try (ext i j; fin_cases i <;> fin_cases j <;> simp [su3Basis, Matrix.conjTranspose_apply])
    try (simp [su3Basis, Matrix.trace, Fin.sum_univ_four])
    try (intro i; fin_cases i <;> simp)

/-- `genBL` is traceless (`trace genBL = 0`), Hermitian (`genBLᴴ = genBL`), `i • genBL ∈ su(4)`,
and `genBL` commutes with EVERY block-diagonal `4 × 4` matrix whose 4th row and column vanish. -/
theorem genBL_properties :
    Matrix.trace genBL = 0 ∧
    genBLᴴ = genBL ∧
    IsInSU4 (Complex.I • genBL) ∧
    (∀ X : Matrix (Fin 4) (Fin 4) ℂ, (∀ i : Fin 4, X i 3 = 0 ∧ X 3 i = 0) →
      genBL * X = X * genBL) := by
  have htr : Matrix.trace genBL = 0 := by
    simp [genBL, Matrix.trace, Fin.sum_univ_four]; ring
  have hherm : genBLᴴ = genBL := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [genBL, Matrix.conjTranspose_apply]
  have hsu4 : IsInSU4 (Complex.I • genBL) := by
    refine ⟨?_, ?_⟩
    · rw [Matrix.conjTranspose_smul, hherm]
      ext i j; simp
    · rw [Matrix.trace_smul, htr, smul_zero]
  refine ⟨htr, hherm, hsu4, ?_⟩
  intro X hX
  ext i j
  simp only [genBL, Matrix.diagonal_mul, Matrix.mul_diagonal]
  fin_cases i <;> fin_cases j <;> simp [hX]

/-- **Exact Centralizer of `su(3)` in `sl(4, ℂ)`:**
a traceless complex `4 × 4` matrix `M` commutes with all block-diagonal `su(3)` matrices
(equivalently, with the 8 basis generators `su3Basis k`) **iff** `∃ c : ℂ, M = c • genBL`. -/
theorem su3_centralizer_in_sl4_eq_span_genBL (M : Matrix (Fin 4) (Fin 4) ℂ)
    (htr : Matrix.trace M = 0) :
    (∀ X : Matrix (Fin 4) (Fin 4) ℂ, IsBlockSU3 X → M * X = X * M) ↔
      ∃ c : ℂ, M = c • genBL := by
  constructor
  · intro hcomm
    have h0 := hcomm (su3Basis 0) (su3Basis_mem_blockSU3 0)
    have h1 := hcomm (su3Basis 1) (su3Basis_mem_blockSU3 1)
    have h2 := hcomm (su3Basis 2) (su3Basis_mem_blockSU3 2)
    have h4 := hcomm (su3Basis 4) (su3Basis_mem_blockSU3 4)
    have hI : Complex.I ≠ 0 := Complex.I_ne_zero
    have h2I : (2 : ℂ) * Complex.I ≠ 0 := mul_ne_zero (by norm_num) hI
    -- Helper to read entries of `M * B = B * M`
    have he0 : ∀ i j : Fin 4, (M * su3Basis 0) i j = (su3Basis 0 * M) i j := fun i j =>
      congrFun (congrFun h0 i) j
    have he1 : ∀ i j : Fin 4, (M * su3Basis 1) i j = (su3Basis 1 * M) i j := fun i j =>
      congrFun (congrFun h1 i) j
    -- Off-diagonal vanishing from diagonal Cartan generators `su3Basis 0` and `su3Basis 1`:
    have hm01 : M 0 1 = 0 := by
      have h := he0 0 1
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul, Matrix.cons_val_zero,
        Matrix.cons_val_one] at h
      have h' : (2 * Complex.I) * M 0 1 = 0 := by linear_combination -h
      exact (mul_eq_zero.mp h').resolve_left h2I
    have hm10 : M 1 0 = 0 := by
      have h := he0 1 0
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul, Matrix.cons_val_zero,
        Matrix.cons_val_one] at h
      have h' : (2 * Complex.I) * M 1 0 = 0 := by linear_combination h
      exact (mul_eq_zero.mp h').resolve_left h2I
    have hm02 : M 0 2 = 0 := by
      have h := he0 0 2
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 0 2 = 0 := by simpa using h.symm
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm20 : M 2 0 = 0 := by
      have h := he0 2 0
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 2 0 = 0 := by
        simp only [Matrix.cons_val_zero, Matrix.cons_val_two, Matrix.tail_cons,
          Matrix.head_cons, zero_mul] at h
        linear_combination h
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm03 : M 0 3 = 0 := by
      have h := he0 0 3
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 0 3 = 0 := by simpa using h.symm
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm30 : M 3 0 = 0 := by
      have h := he0 3 0
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 3 0 = 0 := by
        have hs : M 3 0 * Complex.I = 0 := by simpa using h
        linear_combination hs
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm12 : M 1 2 = 0 := by
      have h := he0 1 2
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 1 2 = 0 := by
        have hs : 0 = -Complex.I * M 1 2 := by simpa using h
        linear_combination hs
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm21 : M 2 1 = 0 := by
      have h := he0 2 1
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 2 1 = 0 := by
        have hs : M 2 1 * -Complex.I = 0 := by simpa using h
        linear_combination -hs
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm13 : M 1 3 = 0 := by
      have h := he0 1 3
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 1 3 = 0 := by
        have hs : 0 = -Complex.I * M 1 3 := by simpa using h
        linear_combination hs
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm31 : M 3 1 = 0 := by
      have h := he0 3 1
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 3 1 = 0 := by
        have hs : M 3 1 * -Complex.I = 0 := by simpa using h
        linear_combination -hs
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm23 : M 2 3 = 0 := by
      have h := he1 2 3
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 2 3 = 0 := by
        have hs : 0 = -Complex.I * M 2 3 := by simpa using h
        linear_combination hs
      exact (mul_eq_zero.mp h').resolve_left hI
    have hm32 : M 3 2 = 0 := by
      have h := he1 3 2
      simp only [su3Basis, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have h' : Complex.I * M 3 2 = 0 := by
        have hs : M 3 2 * -Complex.I = 0 := by simpa using h
        linear_combination -hs
      exact (mul_eq_zero.mp h').resolve_left hI
    -- Diagonal equalities `M 0 0 = M 1 1 = M 2 2` from root generators `su3Basis 2` and `su3Basis 4`:
    have hd01 : M 0 0 = M 1 1 := by
      have h := congrFun (congrFun h2 0) 1
      simpa [su3Basis, Matrix.mul_apply, Fin.sum_univ_four] using h
    have hd02 : M 0 0 = M 2 2 := by
      have h := congrFun (congrFun h4 0) 2
      simpa [su3Basis, Matrix.mul_apply, Fin.sum_univ_four] using h
    -- Tracelessness forces `M 3 3 = -3 * M 0 0`:
    have hd3 : M 3 3 = -3 * M 0 0 := by
      have htr' : M 0 0 + M 1 1 + M 2 2 + M 3 3 = 0 := by
        simpa [Matrix.trace, Fin.sum_univ_four] using htr
      linear_combination htr' + hd01 + hd02
    refine ⟨M 0 0, ?_⟩
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [genBL, hm01, hm10, hm02, hm20, hm03, hm30, hm12, hm21, hm13, hm31, hm23, hm32,
        ← hd01, ← hd02, hd3]
    ring
  · rintro ⟨c, rfl⟩ X hX
    rw [Matrix.smul_mul, Matrix.mul_smul, genBL_properties.2.2.2 X hX.2]

/-- **Exact Centralizer of `su(3)` in `su(4)` (`su3_centralizer_in_su4_eq_u1_BL`):**
1. In `sl(4, ℂ)`, every traceless matrix commuting with block-diagonal `su(3)` equals `c • genBL`
   for some `c : ℂ` (and conversely);
2. In the compact real form `su(4)` (`Mᴴ = -M ∧ trace M = 0`), a matrix commutes with all
   block-diagonal `su(3)` matrices **iff** `∃ t : ℝ, M = ((t : ℂ) * Complex.I) • genBL` — proving
   the centralizer is strictly the 1-dimensional Abelian algebra `u(1)_{B-L} = i ℝ · genBL`! -/
theorem su3_centralizer_in_su4_eq_u1_BL (M : Matrix (Fin 4) (Fin 4) ℂ) (hsu4 : IsInSU4 M) :
    (∀ X : Matrix (Fin 4) (Fin 4) ℂ, IsBlockSU3 X → M * X = X * M) ↔
      ∃ t : ℝ, M = ((t : ℂ) * Complex.I) • genBL := by
  rw [su3_centralizer_in_sl4_eq_span_genBL M hsu4.2]
  constructor
  · rintro ⟨c, rfl⟩
    have h00 : star c = -c := by
      have h := congrFun (congrFun hsu4.1 0) 0
      simpa [genBL, Matrix.conjTranspose_apply] using h
    have hre : c.re = 0 := by
      have h := congrArg Complex.re h00
      simp only [Complex.star_def, Complex.conj_re, Complex.neg_re] at h
      linarith
    refine ⟨c.im, ?_⟩
    congr 1
    apply Complex.ext <;> simp [hre]
  · rintro ⟨t, rfl⟩
    exact ⟨(t : ℂ) * Complex.I, rfl⟩

/-- **Exact Non-Abelian `su(2)_L` Obstruction Corollary (`no_su2_in_su3_centralizer_of_su4`):**
any two traceless matrices `T₁, T₂` in the centralizer of block-diagonal `su(3)` inside `sl(4, ℂ)`
(hence also inside `su(4)`) strictly commute (`T₁ * T₂ - T₂ * T₁ = 0`). Consequently, NO
non-Abelian Lie algebra — and explicitly NO `su(2)` triple `(T₁, T₂, T₃)` satisfying either
`[T₁, T₂] = T₃ ≠ 0` or `[T₁, T₂] = i T₃ ≠ 0` — can embed in the centralizer of `su(3)` in `su(4)`! -/
theorem no_su2_in_su3_centralizer_of_su4 :
    (∀ c₁ c₂ : ℂ, (c₁ • genBL) * (c₂ • genBL) = (c₂ • genBL) * (c₁ • genBL)) ∧
    (∀ T₁ T₂ : Matrix (Fin 4) (Fin 4) ℂ,
      Matrix.trace T₁ = 0 → Matrix.trace T₂ = 0 →
      (∀ X, IsBlockSU3 X → T₁ * X = X * T₁) →
      (∀ X, IsBlockSU3 X → T₂ * X = X * T₂) →
      T₁ * T₂ - T₂ * T₁ = 0) ∧
    (∀ T₁ T₂ T₃ : Matrix (Fin 4) (Fin 4) ℂ,
      Matrix.trace T₁ = 0 → Matrix.trace T₂ = 0 →
      (∀ X, IsBlockSU3 X → T₁ * X = X * T₁) →
      (∀ X, IsBlockSU3 X → T₂ * X = X * T₂) →
      T₃ ≠ 0 →
      T₁ * T₂ - T₂ * T₁ ≠ T₃ ∧ T₁ * T₂ - T₂ * T₁ ≠ Complex.I • T₃) := by
  have hcomm_c : ∀ c₁ c₂ : ℂ, (c₁ • genBL) * (c₂ • genBL) = (c₂ • genBL) * (c₁ • genBL) := by
    intro c₁ c₂
    rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_smul, smul_smul, smul_smul,
      mul_comm c₁ c₂]
  have hzero : ∀ T₁ T₂ : Matrix (Fin 4) (Fin 4) ℂ,
      Matrix.trace T₁ = 0 → Matrix.trace T₂ = 0 →
      (∀ X, IsBlockSU3 X → T₁ * X = X * T₁) →
      (∀ X, IsBlockSU3 X → T₂ * X = X * T₂) →
      T₁ * T₂ - T₂ * T₁ = 0 := by
    intro T₁ T₂ htr1 htr2 hc1 hc2
    obtain ⟨c₁, rfl⟩ := (su3_centralizer_in_sl4_eq_span_genBL T₁ htr1).mp hc1
    obtain ⟨c₂, rfl⟩ := (su3_centralizer_in_sl4_eq_span_genBL T₂ htr2).mp hc2
    rw [hcomm_c c₁ c₂, sub_self]
  refine ⟨hcomm_c, hzero, ?_⟩
  intro T₁ T₂ T₃ htr1 htr2 hc1 hc2 hne
  have hz := hzero T₁ T₂ htr1 htr2 hc1 hc2
  rw [hz]
  refine ⟨hne.symm, ?_⟩
  intro hI
  have h0 : Complex.I • T₃ = 0 := hI.symm
  have hT3 : T₃ = 0 := by
    rcases smul_eq_zero.mp h0 with hbad | hok
    · exact absurd hbad Complex.I_ne_zero
    · exact hok
  exact hne hT3

/-- **Headline Theorem 2 (Part 2 — Gauged `B - L` 15-vs-16 `ν_R` Necessity & `su(3)` Centralizer Obstruction):** -/
theorem gauged_bl_nuR_necessity_and_su3_centralizer_obstruction :
    (bl_linear_15 = -1 ∧ bl_linear_15 ≠ 0 ∧ bl_cubic_15 = -1 ∧ bl_cubic_15 ≠ 0 ∧
     (∀ qν : ℚ, bl_linear_16 qν = 0 ↔ qν = 1) ∧
     (∀ qν : ℚ, bl_cubic_16 qν = 0 ↔ qν = 1)) ∧
    (∀ k : Fin 8, IsBlockSU3 (su3Basis k)) ∧
    (Matrix.trace genBL = 0 ∧ IsInSU4 (Complex.I • genBL) ∧
     ∀ X, (∀ i : Fin 4, X i 3 = 0 ∧ X 3 i = 0) → genBL * X = X * genBL) ∧
    (∀ M : Matrix (Fin 4) (Fin 4) ℂ, Matrix.trace M = 0 →
      ((∀ X, IsBlockSU3 X → M * X = X * M) ↔ ∃ c : ℂ, M = c • genBL)) ∧
    (∀ M : Matrix (Fin 4) (Fin 4) ℂ, IsInSU4 M →
      ((∀ X, IsBlockSU3 X → M * X = X * M) ↔ ∃ t : ℝ, M = ((t : ℂ) * Complex.I) • genBL)) ∧
    (∀ T₁ T₂ T₃ : Matrix (Fin 4) (Fin 4) ℂ,
      Matrix.trace T₁ = 0 → Matrix.trace T₂ = 0 →
      (∀ X, IsBlockSU3 X → T₁ * X = X * T₁) →
      (∀ X, IsBlockSU3 X → T₂ * X = X * T₂) →
      T₃ ≠ 0 →
      T₁ * T₂ - T₂ * T₁ = 0 ∧ T₁ * T₂ - T₂ * T₁ ≠ T₃ ∧ T₁ * T₂ - T₂ * T₁ ≠ Complex.I • T₃) := by
  refine ⟨⟨bl_anomaly_15_nonzero_and_nuR_uniqueness.1, bl_anomaly_15_nonzero_and_nuR_uniqueness.2.1,
      bl_anomaly_15_nonzero_and_nuR_uniqueness.2.2.1, bl_anomaly_15_nonzero_and_nuR_uniqueness.2.2.2.1,
      bl_anomaly_15_nonzero_and_nuR_uniqueness.2.2.2.2.2.1,
      bl_anomaly_15_nonzero_and_nuR_uniqueness.2.2.2.2.2.2⟩,
    su3Basis_mem_blockSU3,
    ⟨genBL_properties.1, genBL_properties.2.2.1, genBL_properties.2.2.2⟩,
    su3_centralizer_in_sl4_eq_span_genBL,
    su3_centralizer_in_su4_eq_u1_BL,
    fun T₁ T₂ T₃ h1 h2 hc1 hc2 hne =>
      ⟨no_su2_in_su3_centralizer_of_su4.2.1 T₁ T₂ h1 h2 hc1 hc2,
       (no_su2_in_su3_centralizer_of_su4.2.2 T₁ T₂ T₃ h1 h2 hc1 hc2 hne).1,
       (no_su2_in_su3_centralizer_of_su4.2.2 T₁ T₂ T₃ h1 h2 hc1 hc2 hne).2⟩⟩

end BLAnomalyAndSu3Centralizer

/-! ## Part 3 — Exact Girth-6 Hopping-Expansion Theorem: Gauge Independence Through `κ⁵` & Chair Hexagon at `κ⁶` -/

section Girth6HoppingExpansion

/-- Integer tetrahedral diamond bond vector `diamondBondZ a μ = Foundation.Rung2.δ a μ`. -/
abbrev diamondBondZ (a : Fin 4) (μ : Fin 3) : ℤ := Foundation.Rung2.δ a μ

/-- Signed Peierls gauge flux accumulated along an `A`-rooted 2-step diamond walk `(a, b)` starting
at A-site `x`: `x →[+a] x + δ_a →[-b] x + δ_a - δ_b`. -/
def walkFlux2 (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a b : Fin 4) : ℝ :=
  let x₁ : Fin 3 → ℤ := fun μ => x μ + diamondBondZ a μ - diamondBondZ b μ
  phase x a - phase x₁ b

/-- Signed Peierls gauge flux accumulated along an `A`-rooted 4-step diamond walk `(a₀, b₀, a₁, b₁)`
starting at A-site `x`. -/
def walkFlux4 (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a₀ b₀ a₁ b₁ : Fin 4) : ℝ :=
  let x₁ : Fin 3 → ℤ := fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ
  let x₂ : Fin 3 → ℤ := fun μ => x₁ μ + diamondBondZ a₁ μ - diamondBondZ b₁ μ
  phase x a₀ - phase x₁ b₀ + phase x₁ a₁ - phase x₂ b₁

/-- Signed Peierls gauge flux accumulated along an `A`-rooted 6-step diamond walk
`(a₀, b₀, a₁, b₁, a₂, b₂)` starting at A-site `x`. -/
def walkFlux6 (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ)
    (a₀ b₀ a₁ b₁ a₂ b₂ : Fin 4) : ℝ :=
  let x₁ : Fin 3 → ℤ := fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ
  let x₂ : Fin 3 → ℤ := fun μ => x₁ μ + diamondBondZ a₁ μ - diamondBondZ b₁ μ
  let x₃ : Fin 3 → ℤ := fun μ => x₂ μ + diamondBondZ a₂ μ - diamondBondZ b₂ μ
  phase x a₀ - phase x₁ b₀ + phase x₁ a₁ - phase x₂ b₁ + phase x₂ a₂ - phase x₃ b₂

/-- Signed Peierls gauge flux around the chair hexagon `(a, b, c, a, b, c)` rooted at A-site `x`. -/
def chairHexFlux (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a b c : Fin 4) : ℝ :=
  walkFlux6 phase x a b c a b c

/-- Helper: integer closure implies real closure (bridging `diamondBondZ` and Module 42's `diamondBondR`). -/
private lemma closed2_Z_to_eq {a b : Fin 4}
    (h : ∀ μ : Fin 3, diamondBondZ a μ - diamondBondZ b μ = 0) : a = b :=
  diamond_no_closed_walk_2 fun μ => by
    unfold diamondBondR
    exact_mod_cast h μ

/-- **Exact Length-2 Hopping Gauge Independence (`κ²`):**
every closed 2-walk `(a, b)` on 3D diamond satisfies `a = b`, `walkFlux2 phase x a b = 0`, and
`exp(i · walkFlux2 phase x a b) = 1` for EVERY `U(1)` gauge configuration `phase`! -/
theorem closed_walk2_flux_zero (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ)
    {a b : Fin 4} (hclosed : ∀ μ : Fin 3, diamondBondZ a μ - diamondBondZ b μ = 0) :
    a = b ∧ walkFlux2 phase x a b = 0 ∧
    Complex.exp (Complex.I * (walkFlux2 phase x a b : ℂ)) = 1 := by
  have hab : a = b := closed2_Z_to_eq hclosed
  subst hab
  have h0 : walkFlux2 phase x a a = 0 := by
    unfold walkFlux2
    have hx : (fun μ => x μ + diamondBondZ a μ - diamondBondZ a μ) = x := by
      funext μ; ring
    rw [hx, sub_self]
  exact ⟨rfl, h0, by simp [h0]⟩

/-- **Exact Closed 4-Walk Dichotomy on 3D Diamond (composing Module 42's `diamond_no_closed_walk_4`):**
every closed 4-walk `(a₀, b₀, a₁, b₁)` satisfies `(a₀ = b₀ ∧ a₁ = b₁) ∨ (a₀ = b₁ ∧ a₁ = b₀)`. -/
theorem closed_walk4_dichotomy {a₀ b₀ a₁ b₁ : Fin 4}
    (hclosed : ∀ μ : Fin 3,
      diamondBondZ a₀ μ - diamondBondZ b₀ μ + diamondBondZ a₁ μ - diamondBondZ b₁ μ = 0) :
    (a₀ = b₀ ∧ a₁ = b₁) ∨ (a₀ = b₁ ∧ a₁ = b₀) := by
  by_cases h0 : a₀ = b₀
  · subst h0
    left
    refine ⟨rfl, closed2_Z_to_eq fun μ => by linarith [hclosed μ]⟩
  · by_cases h1 : b₀ = a₁
    · subst h1
      right
      refine ⟨closed2_Z_to_eq fun μ => by linarith [hclosed μ], rfl⟩
    · by_cases h2 : a₁ = b₁
      · subst h2
        left
        refine ⟨closed2_Z_to_eq fun μ => by linarith [hclosed μ], rfl⟩
      · by_cases h3 : b₁ = a₀
        · subst h3
          right
          refine ⟨rfl, closed2_Z_to_eq fun μ => by linarith [hclosed μ]⟩
        · exfalso
          exact diamond_no_closed_walk_4
            (fun μ => by unfold diamondBondR; exact_mod_cast hclosed μ)
            h0 h1 h2 h3

/-- **Exact Length-4 Hopping Gauge Independence (`κ⁴`):**
every closed 4-walk `(a₀, b₀, a₁, b₁)` on 3D diamond has identically vanishing Peierls flux
`walkFlux4 phase x a₀ b₀ a₁ b₁ = 0` and unit holonomy `exp(i · walkFlux4 ...) = 1` for EVERY
`U(1)` gauge configuration `phase`! Combined with nonexistence of odd walks of lengths 1, 3, 5,
this proves `Tr(H[U]ⁿ)` is strictly gauge-field independent for ALL `n ≤ 5`! -/
theorem closed_walk4_flux_zero (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ)
    {a₀ b₀ a₁ b₁ : Fin 4}
    (hclosed : ∀ μ : Fin 3,
      diamondBondZ a₀ μ - diamondBondZ b₀ μ + diamondBondZ a₁ μ - diamondBondZ b₁ μ = 0) :
    ((a₀ = b₀ ∧ a₁ = b₁) ∨ (a₀ = b₁ ∧ a₁ = b₀)) ∧
    walkFlux4 phase x a₀ b₀ a₁ b₁ = 0 ∧
    Complex.exp (Complex.I * (walkFlux4 phase x a₀ b₀ a₁ b₁ : ℂ)) = 1 := by
  have hdich := closed_walk4_dichotomy hclosed
  have hflux : walkFlux4 phase x a₀ b₀ a₁ b₁ = 0 := by
    rcases hdich with ⟨ha0b0, ha1b1⟩ | ⟨ha0b1, ha1b0⟩
    · subst ha0b0; subst ha1b1
      unfold walkFlux4
      dsimp only
      have hx1 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ a₀ μ) = x := by
        funext μ; ring
      have hx2 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ a₀ μ +
          diamondBondZ a₁ μ - diamondBondZ a₁ μ) = x := by
        funext μ; ring
      rw [hx1, hx2]; ring
    · subst ha0b1; subst ha1b0
      unfold walkFlux4
      dsimp only
      have hx2 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ a₁ μ +
          diamondBondZ a₁ μ - diamondBondZ a₀ μ) = x := by
        funext μ; ring
      rw [hx2]; ring
  exact ⟨hdich, hflux, by simp [hflux]⟩

/-- **Every backtracking closed 6-walk ALSO has identically zero Peierls flux:**
if a closed 6-walk `(a₀, b₀, a₁, b₁, a₂, b₂)` contains ANY backtracking step (`a₀ = b₀ ∨ b₀ = a₁ ∨
a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀`), then `walkFlux6 phase x a₀ b₀ a₁ b₁ a₂ b₂ = 0` for EVERY
gauge configuration `phase`! Thus ONLY the 24 non-backtracking chair hexagons carry flux at `κ⁶`. -/
theorem backtracking_closed_walk6_flux_zero (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ)
    {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 4}
    (hclosed : ∀ μ : Fin 3,
      diamondBondZ a₀ μ - diamondBondZ b₀ μ + diamondBondZ a₁ μ -
        diamondBondZ b₁ μ + diamondBondZ a₂ μ - diamondBondZ b₂ μ = 0)
    (hbt : a₀ = b₀ ∨ b₀ = a₁ ∨ a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀) :
    walkFlux6 phase x a₀ b₀ a₁ b₁ a₂ b₂ = 0 := by
  rcases hbt with rfl | rfl | rfl | rfl | rfl | rfl
  · -- a₀ = b₀: reduces to closed 4-walk (a₁, b₁, a₂, b₂) at x
    have h4 := (closed_walk4_flux_zero phase x (a₀ := a₁) (b₀ := b₁) (a₁ := a₂) (b₁ := b₂)
      (fun μ => by linarith [hclosed μ])).2.1
    unfold walkFlux6
    unfold walkFlux4 at h4
    dsimp only at h4 ⊢
    have hx1 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ a₀ μ) = x := by funext μ; ring
    have hx2 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ a₀ μ +
        diamondBondZ a₁ μ - diamondBondZ b₁ μ) =
        (fun μ => x μ + diamondBondZ a₁ μ - diamondBondZ b₁ μ) := by funext μ; ring
    have hx3 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ a₀ μ +
        diamondBondZ a₁ μ - diamondBondZ b₁ μ + diamondBondZ a₂ μ - diamondBondZ b₂ μ) =
        (fun μ => x μ + diamondBondZ a₁ μ - diamondBondZ b₁ μ +
        diamondBondZ a₂ μ - diamondBondZ b₂ μ) := by funext μ; ring
    rw [hx1, hx2, hx3]
    linarith
  · -- b₀ = a₁: reduces to closed 4-walk (a₀, b₁, a₂, b₂) at x
    have h4 := (closed_walk4_flux_zero phase x (a₀ := a₀) (b₀ := b₁) (a₁ := a₂) (b₁ := b₂)
      (fun μ => by linarith [hclosed μ])).2.1
    unfold walkFlux6
    unfold walkFlux4 at h4
    dsimp only at h4 ⊢
    have hx2 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ +
        diamondBondZ b₀ μ - diamondBondZ b₁ μ) =
        (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₁ μ) := by funext μ; ring
    have hx3 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ +
        diamondBondZ b₀ μ - diamondBondZ b₁ μ + diamondBondZ a₂ μ - diamondBondZ b₂ μ) =
        (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₁ μ +
        diamondBondZ a₂ μ - diamondBondZ b₂ μ) := by funext μ; ring
    rw [hx2, hx3]
    linarith
  · -- a₁ = b₁: reduces to closed 4-walk (a₀, b₀, a₂, b₂) at x
    have h4 := (closed_walk4_flux_zero phase x (a₀ := a₀) (b₀ := b₀) (a₁ := a₂) (b₁ := b₂)
      (fun μ => by linarith [hclosed μ])).2.1
    unfold walkFlux6
    unfold walkFlux4 at h4
    dsimp only at h4 ⊢
    have hx2 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ +
        diamondBondZ a₁ μ - diamondBondZ a₁ μ) =
        (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ) := by funext μ; ring
    have hx3 : (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ +
        diamondBondZ a₁ μ - diamondBondZ a₁ μ + diamondBondZ a₂ μ - diamondBondZ b₂ μ) =
        (fun μ => x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ +
        diamondBondZ a₂ μ - diamondBondZ b₂ μ) := by funext μ; ring
    rw [hx2, hx3]
    linarith
  · -- b₁ = a₂: reduces to closed 4-walk (a₀, b₀, a₁, b₂) at x
    have h4 := (closed_walk4_flux_zero phase x (a₀ := a₀) (b₀ := b₀) (a₁ := a₁) (b₁ := b₂)
      (fun μ => by linarith [hclosed μ])).2.1
    unfold walkFlux6
    unfold walkFlux4 at h4
    dsimp only at h4 ⊢
    have hx3 : (fun μ => ((x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ) +
        diamondBondZ a₁ μ - diamondBondZ b₁ μ) + diamondBondZ b₁ μ - diamondBondZ b₂ μ) =
        (fun μ => (x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ) +
        diamondBondZ a₁ μ - diamondBondZ b₂ μ) := by funext μ; ring
    rw [hx3]
    linarith
  · -- a₂ = b₂: reduces to closed 4-walk (a₀, b₀, a₁, b₁) at x
    have h4 := (closed_walk4_flux_zero phase x (a₀ := a₀) (b₀ := b₀) (a₁ := a₁) (b₁ := b₁)
      (fun μ => by linarith [hclosed μ])).2.1
    unfold walkFlux6
    unfold walkFlux4 at h4
    dsimp only at h4 ⊢
    have hx3 : (fun μ => ((x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ) +
        diamondBondZ a₁ μ - diamondBondZ b₁ μ) + diamondBondZ a₂ μ - diamondBondZ a₂ μ) =
        (fun μ => (x μ + diamondBondZ a₀ μ - diamondBondZ b₀ μ) +
        diamondBondZ a₁ μ - diamondBondZ b₁ μ) := by funext μ; ring
    rw [hx3]
    linarith
  · -- b₂ = a₀: closure forces x₃ = x and remaining 4-walk (a₁, b₁, a₂, b₀) is closed
    have h4d := closed_walk4_dichotomy (a₀ := a₁) (b₀ := b₁) (a₁ := a₂) (b₁ := b₀)
      (fun μ => by linarith [hclosed μ])
    unfold walkFlux6
    dsimp only
    have hx3 : (fun μ => ((x μ + diamondBondZ b₂ μ - diamondBondZ b₀ μ) +
        diamondBondZ a₁ μ - diamondBondZ b₁ μ) + diamondBondZ a₂ μ - diamondBondZ b₂ μ) = x := by
      funext μ; linarith [hclosed μ]
    rw [hx3]
    rcases h4d with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · have hx2 : (fun μ => (x μ + diamondBondZ b₂ μ - diamondBondZ a₂ μ) +
          diamondBondZ a₁ μ - diamondBondZ a₁ μ) =
          (fun μ => x μ + diamondBondZ b₂ μ - diamondBondZ a₂ μ) := by funext μ; ring
      rw [hx2]; ring
    · ring

/-- **Exact Orientation-Reversal Negation of Chair-Hexagon Flux:**
reversing `(a, b, c) ↔ (c, b, a)` negates the signed Peierls flux identically for EVERY gauge
configuration `phase` and EVERY base A-site `x`. -/
theorem chairHexFlux_reverse (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a b c : Fin 4) :
    chairHexFlux phase x c b a = -chairHexFlux phase x a b c := by
  unfold chairHexFlux walkFlux6
  dsimp only
  have h2ab : (fun μ => (x μ + diamondBondZ a μ - diamondBondZ b μ) +
      diamondBondZ c μ - diamondBondZ a μ) =
      (fun μ => x μ + diamondBondZ c μ - diamondBondZ b μ) := by funext μ; ring
  have h3ab : (fun μ => ((x μ + diamondBondZ a μ - diamondBondZ b μ) +
      diamondBondZ c μ - diamondBondZ a μ) + diamondBondZ b μ - diamondBondZ c μ) = x := by
    funext μ; ring
  have h2cb : (fun μ => (x μ + diamondBondZ c μ - diamondBondZ b μ) +
      diamondBondZ a μ - diamondBondZ c μ) =
      (fun μ => x μ + diamondBondZ a μ - diamondBondZ b μ) := by funext μ; ring
  have h3cb : (fun μ => ((x μ + diamondBondZ c μ - diamondBondZ b μ) +
      diamondBondZ a μ - diamondBondZ c μ) + diamondBondZ b μ - diamondBondZ a μ) = x := by
    funext μ; ring
  rw [h2ab, h3ab, h2cb, h3cb]
  ring

/-- **Strict Local `U(1)` Gauge Invariance of Chair-Hexagon Flux:**
under ANY local gauge transformation `phase'(y, d) = phase y d + χ_B(y + δ_d) - χ_A(y)`
(for arbitrary scalar fields `χ_A, χ_B : (Fin 3 → ℤ) → ℝ`), `chairHexFlux` is strictly invariant! -/
theorem chairHexFlux_gauge_invariant (phase : (Fin 3 → ℤ) → Fin 4 → ℝ)
    (χ_A χ_B : (Fin 3 → ℤ) → ℝ) (x : Fin 3 → ℤ) (a b c : Fin 4) :
    chairHexFlux (fun y d => phase y d + χ_B (fun μ => y μ + diamondBondZ d μ) - χ_A y) x a b c =
      chairHexFlux phase x a b c := by
  unfold chairHexFlux walkFlux6
  dsimp only
  have h2 : (fun μ => (x μ + diamondBondZ a μ - diamondBondZ b μ) +
      diamondBondZ c μ - diamondBondZ a μ) =
      (fun μ => x μ + diamondBondZ c μ - diamondBondZ b μ) := by funext μ; ring
  have h3 : (fun μ => ((x μ + diamondBondZ a μ - diamondBondZ b μ) +
      diamondBondZ c μ - diamondBondZ a μ) + diamondBondZ b μ - diamondBondZ c μ) = x := by
    funext μ; ring
  rw [h2, h3]
  have hb1 : (fun μ => x μ + diamondBondZ a μ - diamondBondZ b μ + diamondBondZ b μ) =
      (fun μ => x μ + diamondBondZ a μ) := by funext μ; ring
  have hb2 : (fun μ => x μ + diamondBondZ a μ - diamondBondZ b μ + diamondBondZ c μ -
      diamondBondZ a μ + diamondBondZ a μ) =
      (fun μ => x μ + diamondBondZ a μ - diamondBondZ b μ + diamondBondZ c μ) := by
    funext μ; ring
  have hb3 : (fun μ => x μ + diamondBondZ a μ - diamondBondZ b μ + diamondBondZ c μ -
      diamondBondZ a μ + diamondBondZ b μ) =
      (fun μ => x μ + diamondBondZ c μ) := by funext μ; ring
  have hb4 : (fun μ => x μ + diamondBondZ a μ - diamondBondZ b μ + diamondBondZ c μ -
      diamondBondZ a μ + diamondBondZ b μ - diamondBondZ c μ + diamondBondZ c μ) =
      (fun μ => x μ + diamondBondZ c μ) := by funext μ; ring
  rw [hb1, hb2, hb3, hb4]
  ring

/-- Pairing each oriented chair hexagon `(a, b, c)` with its opposite orientation `(c, b, a)` yields
the real gauge-invariant cosine `2 * cos (chairHexFlux phase x a b c)`. -/
theorem chairHex_pair_exp_eq_two_cos (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ)
    (a b c : Fin 4) :
    Complex.exp (Complex.I * (chairHexFlux phase x a b c : ℂ)) +
      Complex.exp (Complex.I * (chairHexFlux phase x c b a : ℂ)) =
      ((2 * Real.cos (chairHexFlux phase x a b c) : ℝ) : ℂ) := by
  rw [chairHexFlux_reverse phase x a b c, Complex.ofReal_neg]
  set θ : ℝ := chairHexFlux phase x a b c
  have h1 : Complex.I * (θ : ℂ) = (θ : ℂ) * Complex.I := mul_comm _ _
  have h2 : Complex.I * (-(θ : ℂ)) = (-(θ : ℂ)) * Complex.I := mul_comm _ _
  rw [h1, h2, Complex.exp_mul_I, Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg]
  push_cast
  ring

/-- **Exact 24-to-12 Oriented/Unoriented Chair-Hexagon Hopping Trace Identity at `κ⁶`:**
summing `exp(i · chairHexFlux)` over all `24` oriented chair hexagons `orientedChairHexagons`
equals the real, strictly gauge-invariant sum of `2 * cos(chairHexFlux)` over the `12` unoriented
chair hexagons `unorientedChairHexagons`! -/
theorem oriented_chair_hex_sum_eq_two_cos (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) :
    (∑ t ∈ orientedChairHexagons,
      Complex.exp (Complex.I * (chairHexFlux phase x t.1 t.2.1 t.2.2 : ℂ))) =
    ∑ t ∈ unorientedChairHexagons,
      ((2 * Real.cos (chairHexFlux phase x t.1 t.2.1 t.2.2) : ℝ) : ℂ) := by
  let rev : Fin 4 × Fin 4 × Fin 4 → Fin 4 × Fin 4 × Fin 4 := fun t => (t.2.2, t.2.1, t.1)
  have hrev_inj : Function.Injective rev := by
    rintro ⟨a₁, b₁, c₁⟩ ⟨a₂, b₂, c₂⟩ h
    simp only [rev, Prod.mk.injEq] at h
    rcases h with ⟨rfl, rfl, rfl⟩
    rfl
  have hdisj : Disjoint unorientedChairHexagons (unorientedChairHexagons.image rev) := by
    rw [Finset.disjoint_left]
    intro t ht1 ht2
    rw [Finset.mem_image] at ht2
    rcases ht2 with ⟨s, hs, rfl⟩
    have h1 := (Finset.mem_filter.mp ht1).2
    have h2 := (Finset.mem_filter.mp hs).2
    exact (lt_asymm h2.1) h1.1
  have hunion : orientedChairHexagons =
      unorientedChairHexagons ∪ unorientedChairHexagons.image rev := by
    ext ⟨a, b, c⟩
    simp only [orientedChairHexagons, unorientedChairHexagons, Finset.mem_union,
      Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
    constructor
    · rintro ⟨hab, hbc, hca⟩
      rcases lt_or_gt_of_ne hca.symm with hlt | hgt
      · exact Or.inl ⟨hlt, hab.symm, hbc⟩
      · exact Or.inr ⟨(c, b, a), ⟨hgt, hbc, hab.symm⟩, rfl⟩
    · rintro (⟨hlt, hba, hbc⟩ | ⟨⟨a', b', c'⟩, ⟨hlt, hba', hbc'⟩, hEq⟩)
      · exact ⟨hba.symm, hbc, ne_of_gt hlt⟩
      · simp only [rev, Prod.mk.injEq] at hEq
        rcases hEq with ⟨rfl, rfl, rfl⟩
        exact ⟨hbc'.symm, hba', ne_of_lt hlt⟩
  rw [hunion, Finset.sum_union hdisj, Finset.sum_image (fun _ _ _ _ h => hrev_inj h),
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun t _ => ?_
  simpa only [rev] using chairHex_pair_exp_eq_two_cos phase x t.1 t.2.1 t.2.2

/-- Uniform-`B_z` Landau-gauge Peierls phase `A(x, a) = B · (x_0 + δ_{a,0} / 2) · δ_{a,1}` on the
3D diamond lattice. -/
noncomputable def landauPhase (B : ℝ) (x : Fin 3 → ℤ) (a : Fin 4) : ℝ :=
  B * ((x 0 : ℝ) + (diamondBondZ a 0 : ℝ) / 2) * (diamondBondZ a 1 : ℝ)

/-- **Explicit Non-Vacuity Landau-Gauge Witness at `κ⁶`:**
for EVERY magnetic field `B : ℝ` and EVERY base A-site `x`, the `(0, 1, 2)` chair hexagon encloses
exact projected `xy`-area `4`, giving `chairHexFlux (landauPhase B) x 0 1 2 = 4 * B` (translation
invariant in `x`). At `B = π / 4`, `chairHexFlux = π ≠ 0` and `cos(chairHexFlux) = -1 < 1`! -/
theorem landau_chairHexFlux_witness :
    (∀ (B : ℝ) (x : Fin 3 → ℤ), chairHexFlux (landauPhase B) x 0 1 2 = 4 * B) ∧
    chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2 = Real.pi ∧
    chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2 ≠ 0 ∧
    Real.cos (chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2) = -1 ∧
    Real.cos (chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2) < 1 := by
  have hgen : ∀ (B : ℝ) (x : Fin 3 → ℤ), chairHexFlux (landauPhase B) x 0 1 2 = 4 * B := by
    intro B x
    unfold chairHexFlux walkFlux6 landauPhase diamondBondZ
    simp only [δ, Matrix.cons_val_zero, Matrix.cons_val_one]
    push_cast
    ring
  have hpi : chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2 = Real.pi := by
    rw [hgen]; ring
  refine ⟨hgen, hpi, ?_, ?_, ?_⟩
  · rw [hpi]; exact Real.pi_ne_zero
  · rw [hpi, Real.cos_pi]
  · rw [hpi, Real.cos_pi]; norm_num

/-- **Exact Length-6 Non-Backtracking Chair-Hexagon Flux Theorem (`closed_walk6_flux_chair_hexagon`):**
combines Module 42's `diamond_closed_walk_6_classification` with `chairHexFlux_reverse`,
`chairHexFlux_gauge_invariant`, `chairHex_pair_exp_eq_two_cos`, `oriented_chair_hex_sum_eq_two_cos`,
and the explicit Landau-gauge non-vacuity witness! -/
theorem closed_walk6_flux_chair_hexagon (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) :
    (∀ {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 4},
      (∀ μ : Fin 3,
        diamondBondZ a₀ μ - diamondBondZ b₀ μ + diamondBondZ a₁ μ -
          diamondBondZ b₁ μ + diamondBondZ a₂ μ - diamondBondZ b₂ μ = 0) →
      a₀ ≠ b₀ → b₀ ≠ a₁ → a₁ ≠ b₁ → b₁ ≠ a₂ → a₂ ≠ b₂ → b₂ ≠ a₀ →
      a₀ ≠ b₀ ∧ b₀ ≠ a₁ ∧ a₁ ≠ a₀ ∧
      walkFlux6 phase x a₀ b₀ a₁ b₁ a₂ b₂ = chairHexFlux phase x a₀ b₀ a₁) ∧
    (∀ a b c : Fin 4, chairHexFlux phase x c b a = -chairHexFlux phase x a b c) ∧
    (∀ a b c : Fin 4,
      Complex.exp (Complex.I * (chairHexFlux phase x a b c : ℂ)) +
        Complex.exp (Complex.I * (chairHexFlux phase x c b a : ℂ)) =
        ((2 * Real.cos (chairHexFlux phase x a b c) : ℝ) : ℂ)) ∧
    ((∑ t ∈ orientedChairHexagons,
        Complex.exp (Complex.I * (chairHexFlux phase x t.1 t.2.1 t.2.2 : ℂ))) =
      ∑ t ∈ unorientedChairHexagons,
        ((2 * Real.cos (chairHexFlux phase x t.1 t.2.1 t.2.2) : ℝ) : ℂ)) ∧
    (∀ (χ_A χ_B : (Fin 3 → ℤ) → ℝ) (a b c : Fin 4),
      chairHexFlux (fun y d => phase y d + χ_B (fun μ => y μ + diamondBondZ d μ) - χ_A y) x a b c =
        chairHexFlux phase x a b c) ∧
    (chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2 ≠ 0 ∧
      Real.cos (chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2) < 1) := by
  refine ⟨?_, chairHexFlux_reverse phase x, chairHex_pair_exp_eq_two_cos phase x,
    oriented_chair_hex_sum_eq_two_cos phase x,
    fun χ_A χ_B a b c => chairHexFlux_gauge_invariant phase χ_A χ_B x a b c,
    ⟨landau_chairHexFlux_witness.2.2.1, landau_chairHexFlux_witness.2.2.2.2⟩⟩
  intro a₀ b₀ a₁ b₁ a₂ b₂ hcl h0 h1 h2 h3 h4 h5
  have hcls := diamond_closed_walk_6_classification
    (fun μ => by unfold diamondBondR; exact_mod_cast hcl μ) h0 h1 h2 h3 h4 h5
  rcases hcls with ⟨hab, hbc, hca, hb1, ha2, hb2⟩
  subst hb1; subst ha2; subst hb2
  exact ⟨hab, hbc, hca, rfl⟩

/-- **Headline Theorem 3 (Part 3 — Exact Girth-6 Hopping-Expansion Gauge Independence Through `κ⁵` & Chair-Hexagon Flux at `κ⁶`):** -/
theorem diamond_girth6_hopping_expansion_and_chair_hexagon_flux :
    -- Odd orders κ¹, κ³, κ⁵: no closed walks exist on 3D diamond
    ((∀ a : Fin 4, ¬ (∀ μ : Fin 3, diamondBondR a μ = 0)) ∧
     (∀ a b c : Fin 4, ¬ (∀ μ : Fin 3, diamondBondR a μ - diamondBondR b μ + diamondBondR c μ = 0)) ∧
     (∀ a b c d e : Fin 4, ¬ (∀ μ : Fin 3,
       diamondBondR a μ - diamondBondR b μ + diamondBondR c μ -
         diamondBondR d μ + diamondBondR e μ = 0))) ∧
    -- Order κ²: all closed 2-walks have zero flux & unit holonomy for every gauge field
    (∀ (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a b : Fin 4),
      (∀ μ : Fin 3, diamondBondZ a μ - diamondBondZ b μ = 0) →
      a = b ∧ walkFlux2 phase x a b = 0 ∧
      Complex.exp (Complex.I * (walkFlux2 phase x a b : ℂ)) = 1) ∧
    -- Order κ⁴: all closed 4-walks have zero flux & unit holonomy for every gauge field
    (∀ (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a₀ b₀ a₁ b₁ : Fin 4),
      (∀ μ : Fin 3, diamondBondZ a₀ μ - diamondBondZ b₀ μ + diamondBondZ a₁ μ - diamondBondZ b₁ μ = 0) →
      ((a₀ = b₀ ∧ a₁ = b₁) ∨ (a₀ = b₁ ∧ a₁ = b₀)) ∧
      walkFlux4 phase x a₀ b₀ a₁ b₁ = 0 ∧
      Complex.exp (Complex.I * (walkFlux4 phase x a₀ b₀ a₁ b₁ : ℂ)) = 1) ∧
    -- Order κ⁶: backtracking closed 6-walks vanish; non-backtracking = 24 chair hexagons pairing to 12 · 2 cos Φ
    (∀ (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a₀ b₀ a₁ b₁ a₂ b₂ : Fin 4),
      (∀ μ : Fin 3,
        diamondBondZ a₀ μ - diamondBondZ b₀ μ + diamondBondZ a₁ μ -
          diamondBondZ b₁ μ + diamondBondZ a₂ μ - diamondBondZ b₂ μ = 0) →
      (a₀ = b₀ ∨ b₀ = a₁ ∨ a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀) →
      walkFlux6 phase x a₀ b₀ a₁ b₁ a₂ b₂ = 0) ∧
    (∀ (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ),
      (∀ {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 4},
        (∀ μ : Fin 3,
          diamondBondZ a₀ μ - diamondBondZ b₀ μ + diamondBondZ a₁ μ -
            diamondBondZ b₁ μ + diamondBondZ a₂ μ - diamondBondZ b₂ μ = 0) →
        a₀ ≠ b₀ → b₀ ≠ a₁ → a₁ ≠ b₁ → b₁ ≠ a₂ → a₂ ≠ b₂ → b₂ ≠ a₀ →
        a₀ ≠ b₀ ∧ b₀ ≠ a₁ ∧ a₁ ≠ a₀ ∧
        walkFlux6 phase x a₀ b₀ a₁ b₁ a₂ b₂ = chairHexFlux phase x a₀ b₀ a₁) ∧
      (∀ a b c : Fin 4, chairHexFlux phase x c b a = -chairHexFlux phase x a b c) ∧
      ((∑ t ∈ orientedChairHexagons,
          Complex.exp (Complex.I * (chairHexFlux phase x t.1 t.2.1 t.2.2 : ℂ))) =
        ∑ t ∈ unorientedChairHexagons,
          ((2 * Real.cos (chairHexFlux phase x t.1 t.2.1 t.2.2) : ℝ) : ℂ)) ∧
      (∀ (χ_A χ_B : (Fin 3 → ℤ) → ℝ) (a b c : Fin 4),
        chairHexFlux (fun y d => phase y d + χ_B (fun μ => y μ + diamondBondZ d μ) - χ_A y) x a b c =
          chairHexFlux phase x a b c)) ∧
    -- Explicit Landau-gauge witness proving κ⁶ is genuinely flux-sensitive
    ((∀ (B : ℝ) (x : Fin 3 → ℤ), chairHexFlux (landauPhase B) x 0 1 2 = 4 * B) ∧
     chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2 ≠ 0 ∧
     Real.cos (chairHexFlux (landauPhase (Real.pi / 4)) (fun _ => 0) 0 1 2) < 1) :=
  ⟨⟨diamond_no_closed_walk_odd, diamond_no_closed_walk_3, diamond_no_closed_walk_5⟩,
   fun phase x _ _ h => closed_walk2_flux_zero phase x h,
   fun phase x _ _ _ _ h => closed_walk4_flux_zero phase x h,
   fun phase x _ _ _ _ _ _ h hbt => backtracking_closed_walk6_flux_zero phase x h hbt,
   fun phase x =>
     let h := closed_walk6_flux_chair_hexagon phase x
     ⟨h.1, h.2.1, h.2.2.2.1, h.2.2.2.2.1⟩,
   ⟨landau_chairHexFlux_witness.1, landau_chairHexFlux_witness.2.2.1,
    landau_chairHexFlux_witness.2.2.2.2⟩⟩

end Girth6HoppingExpansion

/-! ## Part 4 — `X`-Valley `D_{2d}` Little-Group Anisotropy & Exact Circulant `C₃` CKM No-Go -/

section XValleyD2dAndCirculantCKM

/-- `D_{2d}` generator `C_{2x} = diag(1, -1, -1) ∈ O(3)` (also in `T_d` fixing the `X_z` valley). -/
def d2dC2x : Matrix (Fin 3) (Fin 3) ℝ := !![1, 0, 0; 0, -1, 0; 0, 0, -1]

/-- `D_{2d}` generator `C_{2y} = diag(-1, 1, -1) ∈ O(3)` (also in `T_d` fixing the `X_z` valley). -/
def d2dC2y : Matrix (Fin 3) (Fin 3) ℝ := !![-1, 0, 0; 0, 1, 0; 0, 0, -1]

/-- `D_{2d}` improper 4-fold rotoinversion `S_{4z} : (x, y, z) ↦ (y, -x, -z) ∈ O(3)`
(in `T_d`, acting as a 4-cycle on the 4 tetrahedral bonds and sending `X_z ↦ -X_z ≡ X_z`). -/
def d2dS4z : Matrix (Fin 3) (Fin 3) ℝ := !![0, 1, 0; -1, 0, 0; 0, 0, -1]

/-- Transverse uniaxial basis matrix `diag(1, 1, 0)`. -/
def uniaxialPerp : Matrix (Fin 3) (Fin 3) ℝ := Matrix.diagonal ![1, 1, 0]

/-- Longitudinal uniaxial basis matrix `diag(0, 0, 1)`. -/
def uniaxialPar : Matrix (Fin 3) (Fin 3) ℝ := Matrix.diagonal ![0, 0, 1]

/-- The three `D_{2d}` generators are orthogonal (`M * Mᵀ = 1`), satisfy the full `D_{2d}` group
presentation relations `S_{4z}² = C_{2z} = C_{2x} C_{2y}`, `C_{2x} S_{4z} C_{2x} = S_{4z}ᵀ`, and
`S_{4z}⁴ = 1`, and have determinants `det C_{2x} = 1, det C_{2y} = 1, det S_{4z} = -1`. -/
theorem d2d_generators_orthogonal_and_relations :
    d2dC2x * d2dC2xᵀ = 1 ∧ d2dC2y * d2dC2yᵀ = 1 ∧ d2dS4z * d2dS4zᵀ = 1 ∧
    d2dS4z * d2dS4z = d2dC2x * d2dC2y ∧
    d2dC2x * d2dS4z * d2dC2x = d2dS4zᵀ ∧
    d2dS4z ^ 4 = 1 ∧
    d2dC2x.det = 1 ∧ d2dC2y.det = 1 ∧ d2dS4z.det = -1 := by
  have hsq : d2dS4z * d2dS4z = !![-1, 0, 0; 0, -1, 0; 0, 0, 1] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [d2dS4z, Matrix.mul_apply, Fin.sum_univ_three]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · ext i j; fin_cases i <;> fin_cases j <;> simp [d2dC2x, Matrix.mul_apply, Fin.sum_univ_three]
  · ext i j; fin_cases i <;> fin_cases j <;> simp [d2dC2y, Matrix.mul_apply, Fin.sum_univ_three]
  · ext i j; fin_cases i <;> fin_cases j <;> simp [d2dS4z, Matrix.mul_apply, Fin.sum_univ_three]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [d2dS4z, d2dC2x, d2dC2y, Matrix.mul_apply, Fin.sum_univ_three]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [d2dS4z, d2dC2x, Matrix.mul_apply, Fin.sum_univ_three]
  · rw [show d2dS4z ^ 4 = (d2dS4z * d2dS4z) * (d2dS4z * d2dS4z) by
        simp only [pow_succ, pow_zero, one_mul, Matrix.mul_assoc], hsq]
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_three]
  · simp [d2dC2x, Matrix.det_fin_three]
  · simp [d2dC2y, Matrix.det_fin_three]
  · simp [d2dS4z, Matrix.det_fin_three]

/-- Submodule of `D_{2d}`-invariant `3 × 3` real matrices (all of which are automatically symmetric). -/
def d2dInvariantSubmodule : Submodule ℝ (Matrix (Fin 3) (Fin 3) ℝ) where
  carrier := {V | V * d2dC2x = d2dC2x * V ∧ V * d2dC2y = d2dC2y * V ∧ V * d2dS4z = d2dS4z * V}
  add_mem' := by
    rintro U V ⟨hUx, hUy, hUs⟩ ⟨hVx, hVy, hVs⟩
    refine ⟨?_, ?_, ?_⟩ <;> simp [add_mul, mul_add, hUx, hUy, hUs, hVx, hVy, hVs]
  zero_mem' := by simp
  smul_mem' := by
    rintro c V ⟨hVx, hVy, hVs⟩
    refine ⟨?_, ?_, ?_⟩ <;> simp [hVx, hVy, hVs]

/-- **Exact `X_z`-Valley `D_{2d}` Uniaxial Characterization (`d2d_invariant_sym3_iff_uniaxial`):**
1. ANY `3 × 3` real matrix `V` (symmetric or not — symmetry follows automatically from diagonality!)
   commutes with `C_{2x}, C_{2y}, S_{4z}` **iff**
   `∃ v_perp v_par : ℝ, V = Matrix.diagonal ![v_perp, v_perp, v_par]` (with symmetric tensors as an
   immediate specialization);
2. The `D_{2d}`-invariant subspace is spanned by the linearly independent pair
   `![uniaxialPerp, uniaxialPar]` and has exact `ℝ`-dimension `Module.finrank = 2`!
3. Isotropy (`V = c • 1`) is a strict codimension-1 condition (`v_perp = v_par`), witnessed by the
   anisotropic `D_{2d}`-invariant tensor `Matrix.diagonal ![1, 1, 2]`. -/
theorem d2d_invariant_sym3_iff_uniaxial :
    (∀ V : Matrix (Fin 3) (Fin 3) ℝ,
      (V * d2dC2x = d2dC2x * V ∧ V * d2dC2y = d2dC2y * V ∧ V * d2dS4z = d2dS4z * V) ↔
        ∃ v_perp v_par : ℝ, V = Matrix.diagonal ![v_perp, v_perp, v_par]) ∧
    LinearIndependent ℝ ![uniaxialPerp, uniaxialPar] ∧
    Module.finrank ℝ d2dInvariantSubmodule = 2 ∧
    (Matrix.diagonal ![(1 : ℝ), 1, 2] ∈ d2dInvariantSubmodule ∧
      ∀ c : ℝ, Matrix.diagonal ![(1 : ℝ), 1, 2] ≠ c • (1 : Matrix (Fin 3) (Fin 3) ℝ)) := by
  have hchar : ∀ V : Matrix (Fin 3) (Fin 3) ℝ,
      (V * d2dC2x = d2dC2x * V ∧ V * d2dC2y = d2dC2y * V ∧ V * d2dS4z = d2dS4z * V) ↔
        ∃ v_perp v_par : ℝ, V = Matrix.diagonal ![v_perp, v_perp, v_par] := by
    intro V
    constructor
    · rintro ⟨hx, hy, hs⟩
      have h01 : V 0 1 = 0 := by
        have h := congrFun (congrFun hx 0) 1
        simp [d2dC2x, Matrix.mul_apply, Fin.sum_univ_three] at h; linarith
      have h10 : V 1 0 = 0 := by
        have h := congrFun (congrFun hx 1) 0
        simp [d2dC2x, Matrix.mul_apply, Fin.sum_univ_three] at h; linarith
      have h02 : V 0 2 = 0 := by
        have h := congrFun (congrFun hx 0) 2
        simp [d2dC2x, Matrix.mul_apply, Fin.sum_univ_three] at h; linarith
      have h20 : V 2 0 = 0 := by
        have h := congrFun (congrFun hx 2) 0
        simp [d2dC2x, Matrix.mul_apply, Fin.sum_univ_three] at h; linarith
      have h12 : V 1 2 = 0 := by
        have h := congrFun (congrFun hy 1) 2
        simp [d2dC2y, Matrix.mul_apply, Fin.sum_univ_three] at h; linarith
      have h21 : V 2 1 = 0 := by
        have h := congrFun (congrFun hy 2) 1
        simp [d2dC2y, Matrix.mul_apply, Fin.sum_univ_three] at h; linarith
      have h0011 : V 0 0 = V 1 1 := by
        have h := congrFun (congrFun hs 0) 1
        simpa [d2dS4z, Matrix.mul_apply, Fin.sum_univ_three] using h
      refine ⟨V 0 0, V 2 2, ?_⟩
      ext i j
      fin_cases i <;> fin_cases j <;> simp [h01, h10, h02, h20, h12, h21, h0011]
    · rintro ⟨vp, vl, rfl⟩
      refine ⟨?_, ?_, ?_⟩ <;>
        (ext i j; fin_cases i <;> fin_cases j <;>
          simp [d2dC2x, d2dC2y, d2dS4z, Matrix.mul_apply, Fin.sum_univ_three])
  have hli : LinearIndependent ℝ ![uniaxialPerp, uniaxialPar] := by
    rw [Fintype.linearIndependent_iff]
    intro g hg i
    have h00 := congrFun (congrFun hg 0) 0
    have h22 := congrFun (congrFun hg 2) 2
    simp only [Fin.sum_univ_two, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul,
      Matrix.zero_apply, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
      uniaxialPerp, uniaxialPar, Matrix.diagonal_apply_eq, Matrix.cons_val_two,
      Matrix.tail_cons] at h00 h22
    fin_cases i <;> dsimp <;> linarith
  have hspan : d2dInvariantSubmodule = Submodule.span ℝ (Set.range ![uniaxialPerp, uniaxialPar]) := by
    ext V
    change (V * d2dC2x = d2dC2x * V ∧ V * d2dC2y = d2dC2y * V ∧ V * d2dS4z = d2dS4z * V) ↔ _
    rw [hchar V, Submodule.mem_span_range_iff_exists_fun]
    constructor
    · rintro ⟨vp, vl, rfl⟩
      refine ⟨![vp, vl], ?_⟩
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [Fin.sum_univ_two, uniaxialPerp, uniaxialPar]
    · rintro ⟨c, rfl⟩
      refine ⟨c 0, c 1, ?_⟩
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [Fin.sum_univ_two, uniaxialPerp, uniaxialPar]
  have hdim : Module.finrank ℝ d2dInvariantSubmodule = 2 := by
    rw [hspan, finrank_span_eq_card hli, Fintype.card_fin]
  have hwit_mem : Matrix.diagonal ![(1 : ℝ), 1, 2] ∈ d2dInvariantSubmodule :=
    (hchar _).mpr ⟨1, 2, rfl⟩
  have hwit_not_iso : ∀ c : ℝ,
      Matrix.diagonal ![(1 : ℝ), 1, 2] ≠ c • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
    intro c hc
    have h00 := congrFun (congrFun hc 0) 0
    have h22 := congrFun (congrFun hc 2) 2
    simp only [Matrix.diagonal_apply_eq, Matrix.cons_val_zero, Matrix.cons_val_two,
      Matrix.tail_cons, Matrix.head_cons, Matrix.smul_apply, Matrix.one_apply_eq,
      smul_eq_mul, mul_one] at h00 h22
    linarith
  exact ⟨hchar, hli, hdim, hwit_mem, hwit_not_iso⟩

/-- Cyclic `C₃` permutation matrix `P_C3 : Matrix (Fin 3) (Fin 3) ℂ` sending `e₀ ↦ e₁ ↦ e₂ ↦ e₀`. -/
def P_C3 : Matrix (Fin 3) (Fin 3) ℂ :=
  !![0, 0, 1;
     1, 0, 0;
     0, 1, 0]

/-- Predicate for a `3 × 3` complex `C₃`-circulant matrix (`P_C3 * M = M * P_C3`). -/
def IsC3Circulant (M : Matrix (Fin 3) (Fin 3) ℂ) : Prop :=
  P_C3 * M = M * P_C3

/-- `P_C3` has exact order 3 (`P_C3 ^ 3 = 1`) and is unitary (`P_C3ᴴ = P_C3 ^ 2`). -/
lemma P_C3_pow_three_and_adjoint :
    P_C3 ^ 3 = 1 ∧ P_C3ᴴ = P_C3 ^ 2 := by
  have hsq : P_C3 ^ 2 = !![0, 1, 0; 0, 0, 1; 1, 0, 0] := by
    rw [sq]
    ext i j; fin_cases i <;> fin_cases j <;> simp [P_C3, Matrix.mul_apply, Fin.sum_univ_three]
  refine ⟨?_, ?_⟩
  · rw [pow_succ, hsq]
    ext i j; fin_cases i <;> fin_cases j <;> simp [P_C3, Matrix.mul_apply, Fin.sum_univ_three]
  · rw [hsq]
    ext i j; fin_cases i <;> fin_cases j <;> simp [P_C3, Matrix.conjTranspose_apply]

/-- **Polynomial Characterization of `C₃`-Circulant Matrices:**
`IsC3Circulant M ↔ ∃ a b c : ℂ, M = a • 1 + b • P_C3 + c • P_C3 ^ 2`. -/
theorem isC3Circulant_iff_poly (M : Matrix (Fin 3) (Fin 3) ℂ) :
    IsC3Circulant M ↔ ∃ a b c : ℂ, M = a • 1 + b • P_C3 + c • P_C3 ^ 2 := by
  have hsq : P_C3 ^ 2 = !![0, 1, 0; 0, 0, 1; 1, 0, 0] := by
    rw [sq]
    ext i j; fin_cases i <;> fin_cases j <;> simp [P_C3, Matrix.mul_apply, Fin.sum_univ_three]
  constructor
  · intro h
    have he : ∀ i j : Fin 3, (P_C3 * M) i j = (M * P_C3) i j := fun i j =>
      congrFun (congrFun h i) j
    have h11 : M 1 1 = M 0 0 := by
      have h' := he 1 0; simpa [P_C3, Matrix.mul_apply, Fin.sum_univ_three] using h'.symm
    have h22 : M 2 2 = M 0 0 := by
      have h' := he 0 2; simpa [P_C3, Matrix.mul_apply, Fin.sum_univ_three] using h'
    have h02 : M 0 2 = M 1 0 := by
      have h' := he 1 2; simpa [P_C3, Matrix.mul_apply, Fin.sum_univ_three] using h'
    have h21 : M 2 1 = M 1 0 := by
      have h' := he 2 0; simpa [P_C3, Matrix.mul_apply, Fin.sum_univ_three] using h'.symm
    have h01 : M 0 1 = M 2 0 := by
      have h' := he 0 0; simpa [P_C3, Matrix.mul_apply, Fin.sum_univ_three] using h'.symm
    have h12 : M 1 2 = M 2 0 := by
      have h' := he 2 2; simpa [P_C3, Matrix.mul_apply, Fin.sum_univ_three] using h'
    refine ⟨M 0 0, M 1 0, M 2 0, ?_⟩
    rw [hsq]
    ext i j
    fin_cases i <;> fin_cases j <;> simp [P_C3, h11, h22, h02, h21, h01, h12]
  · rintro ⟨a, b, c, rfl⟩
    unfold IsC3Circulant
    rw [mul_add, mul_add, add_mul, add_mul, Matrix.mul_smul, Matrix.mul_smul, Matrix.mul_smul,
      Matrix.smul_mul, Matrix.smul_mul, Matrix.smul_mul, mul_one, one_mul,
      show P_C3 * P_C3 ^ 2 = P_C3 ^ 2 * P_C3 by rw [sq]; noncomm_ring]

/-- `dft3Matrix` (from Module 41) exactly diagonalizes `P_C3`:
`dft3Matrixᴴ * P_C3 * dft3Matrix = diag(1, ω², ω)`. -/
theorem dft3_diagonalizes_P_C3 :
    dft3Matrixᴴ * dft3Matrix = 1 ∧
    dft3Matrixᴴ * P_C3 * dft3Matrix = Matrix.diagonal ![1, omega3 * omega3, omega3] := by
  have hunitL : dft3Matrixᴴ * dft3Matrix = 1 :=
    Matrix.mem_unitaryGroup_iff'.mp dft3_unitary_and_nonzero_jarlskog.1
  have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hω_sq : omega3 * omega3 = ⟨-(1 / 2 : ℝ), -(Real.sqrt 3 / 2)⟩ := by
    apply Complex.ext <;> simp [omega3] <;> nlinarith [hsq3]
  have hω_cube : omega3 * (omega3 * omega3) = 1 := by
    rw [hω_sq]; apply Complex.ext <;> simp [omega3] <;> nlinarith [hsq3]
  have hω4 : omega3 * omega3 * (omega3 * omega3) = omega3 := by
    calc omega3 * omega3 * (omega3 * omega3) = (omega3 * (omega3 * omega3)) * omega3 := by ring
      _ = omega3 := by rw [hω_cube, one_mul]
  have hmul : P_C3 * dft3Matrix = dft3Matrix * Matrix.diagonal ![1, omega3 * omega3, omega3] := by
    unfold dft3Matrix
    rw [Matrix.mul_smul, Matrix.smul_mul]
    congr 1
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [P_C3, Matrix.mul_apply, Fin.sum_univ_three, hω_cube, hω4]
    linear_combination -hω_cube
  have hdiag : dft3Matrixᴴ * P_C3 * dft3Matrix = Matrix.diagonal ![1, omega3 * omega3, omega3] := by
    calc dft3Matrixᴴ * P_C3 * dft3Matrix
        = dft3Matrixᴴ * (P_C3 * dft3Matrix) := by rw [Matrix.mul_assoc]
      _ = dft3Matrixᴴ * (dft3Matrix * Matrix.diagonal ![1, omega3 * omega3, omega3]) := by rw [hmul]
      _ = (dft3Matrixᴴ * dft3Matrix) * Matrix.diagonal ![1, omega3 * omega3, omega3] := by
            rw [Matrix.mul_assoc]
      _ = Matrix.diagonal ![1, omega3 * omega3, omega3] := by rw [hunitL, one_mul]
  exact ⟨hunitL, hdiag⟩

/-- Conjugate transpose preserves `C₃`-circulance (`IsC3Circulant M → IsC3Circulant Mᴴ`). -/
lemma isC3Circulant_conjTranspose {M : Matrix (Fin 3) (Fin 3) ℂ} (hM : IsC3Circulant M) :
    IsC3Circulant Mᴴ := by
  unfold IsC3Circulant at hM ⊢
  have h := congrArg Matrix.conjTranspose hM
  rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, P_C3_pow_three_and_adjoint.2] at h
  calc P_C3 * Mᴴ
      = P_C3 * Mᴴ * (P_C3 ^ 2 * P_C3) := by
          rw [show P_C3 ^ 2 * P_C3 = P_C3 ^ 3 by rw [← pow_succ], P_C3_pow_three_and_adjoint.1, mul_one]
    _ = P_C3 * (Mᴴ * P_C3 ^ 2) * P_C3 := by simp [Matrix.mul_assoc]
    _ = P_C3 * (P_C3 ^ 2 * Mᴴ) * P_C3 := by rw [← h]
    _ = (P_C3 * P_C3 ^ 2) * Mᴴ * P_C3 := by simp [Matrix.mul_assoc]
    _ = Mᴴ * P_C3 := by
          rw [show P_C3 * P_C3 ^ 2 = P_C3 ^ 3 by rw [← pow_succ'], P_C3_pow_three_and_adjoint.1, one_mul]

/-- Product of two `C₃`-circulant matrices is `C₃`-circulant and they commute. -/
lemma isC3Circulant_mul_and_comm {M₁ M₂ : Matrix (Fin 3) (Fin 3) ℂ}
    (h1 : IsC3Circulant M₁) (h2 : IsC3Circulant M₂) :
    IsC3Circulant (M₁ * M₂) ∧ M₁ * M₂ = M₂ * M₁ := by
  have hmul : IsC3Circulant (M₁ * M₂) := by
    unfold IsC3Circulant at h1 h2 ⊢
    calc P_C3 * (M₁ * M₂) = (P_C3 * M₁) * M₂ := by rw [Matrix.mul_assoc]
      _ = (M₁ * P_C3) * M₂ := by rw [h1]
      _ = M₁ * (P_C3 * M₂) := by rw [Matrix.mul_assoc]
      _ = M₁ * (M₂ * P_C3) := by rw [h2]
      _ = (M₁ * M₂) * P_C3 := by rw [Matrix.mul_assoc]
  obtain ⟨a₁, b₁, c₁, rfl⟩ := (isC3Circulant_iff_poly M₁).mp h1
  obtain ⟨a₂, b₂, c₂, rfl⟩ := (isC3Circulant_iff_poly M₂).mp h2
  have hcomm : (a₁ • (1 : Matrix (Fin 3) (Fin 3) ℂ) + b₁ • P_C3 + c₁ • P_C3 ^ 2) *
      (a₂ • 1 + b₂ • P_C3 + c₂ • P_C3 ^ 2) =
      (a₂ • 1 + b₂ • P_C3 + c₂ • P_C3 ^ 2) *
      (a₁ • 1 + b₁ • P_C3 + c₁ • P_C3 ^ 2) := by
    have hP12 : P_C3 * P_C3 ^ 2 = P_C3 ^ 2 * P_C3 := by rw [sq]; noncomm_ring
    simp only [add_mul, mul_add, Matrix.smul_mul, Matrix.mul_smul, smul_smul, one_mul, mul_one,
      hP12]
    rw [mul_comm a₂ a₁, mul_comm b₂ a₁, mul_comm c₂ a₁, mul_comm a₂ b₁, mul_comm b₂ b₁,
      mul_comm c₂ b₁, mul_comm a₂ c₁, mul_comm b₂ c₁, mul_comm c₂ c₁]
    abel
  exact ⟨hmul, hcomm⟩

/-- **Exact Circulant `C₃` Simultaneous Diagonalization & CKM / Jarlskog No-Go
(`circulant_C3_simultaneous_diag_and_ckm_trivial`):**
1. Every `C₃`-circulant matrix `M` is diagonalized by the SAME fixed unitary `dft3Matrix`
   (`dft3Matrixᴴ * M * dft3Matrix` is diagonal, with all off-diagonal entries `= 0`);
2. Consequently, taking `U_u = U_d = dft3Matrix`, the CKM matrix is `dft3Matrixᴴ * dft3Matrix = 1`
   with all off-diagonal entries `= 0` and Jarlskog invariant `jarlskog (by omega) (dft3Matrixᴴ * dft3Matrix) = 0`;
3. Basis-independently, ANY two `C₃`-circulant mass matrices `M_u, M_d` commute (`M_u * M_d = M_d * M_u`),
   their Hermitian squares commute (`[M_u M_uᴴ, M_d M_dᴴ] = 0`), and Jarlskog's CP-violation
   determinant vanishes identically (`det [M_u M_uᴴ, M_d M_dᴴ] = 0`)! -/
theorem circulant_C3_simultaneous_diag_and_ckm_trivial :
    (∀ M : Matrix (Fin 3) (Fin 3) ℂ, IsC3Circulant M →
      ∃ d : Fin 3 → ℂ, dft3Matrixᴴ * M * dft3Matrix = Matrix.diagonal d ∧
        ∀ i j : Fin 3, i ≠ j → (dft3Matrixᴴ * M * dft3Matrix) i j = 0) ∧
    (dft3Matrixᴴ * dft3Matrix = 1 ∧
     (∀ i j : Fin 3, i ≠ j → (dft3Matrixᴴ * dft3Matrix) i j = 0) ∧
     jarlskog (by omega) (dft3Matrixᴴ * dft3Matrix) = 0) ∧
    (∀ M_u M_d : Matrix (Fin 3) (Fin 3) ℂ, IsC3Circulant M_u → IsC3Circulant M_d →
      M_u * M_d = M_d * M_u ∧
      (M_u * M_uᴴ) * (M_d * M_dᴴ) - (M_d * M_dᴴ) * (M_u * M_uᴴ) = 0 ∧
      Matrix.det ((M_u * M_uᴴ) * (M_d * M_dᴴ) - (M_d * M_dᴴ) * (M_u * M_uᴴ)) = 0) := by
  have hunitL := dft3_diagonalizes_P_C3.1
  have hdiagP := dft3_diagonalizes_P_C3.2
  have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hω_sq : omega3 * omega3 = ⟨-(1 / 2 : ℝ), -(Real.sqrt 3 / 2)⟩ := by
    apply Complex.ext <;> simp [omega3] <;> nlinarith [hsq3]
  have hω_cube : omega3 * (omega3 * omega3) = 1 := by
    rw [hω_sq]; apply Complex.ext <;> simp [omega3] <;> nlinarith [hsq3]
  have hω4 : omega3 * omega3 * (omega3 * omega3) = omega3 := by
    calc omega3 * omega3 * (omega3 * omega3) = (omega3 * (omega3 * omega3)) * omega3 := by ring
      _ = omega3 := by rw [hω_cube, one_mul]
  have hunitR : dft3Matrix * dft3Matrixᴴ = 1 :=
    Matrix.mem_unitaryGroup_iff.mp dft3_unitary_and_nonzero_jarlskog.1
  have hdiagP2 : dft3Matrixᴴ * P_C3 ^ 2 * dft3Matrix =
      Matrix.diagonal ![1, omega3, omega3 * omega3] := by
    calc dft3Matrixᴴ * P_C3 ^ 2 * dft3Matrix
        = dft3Matrixᴴ * P_C3 * (1 : Matrix (Fin 3) (Fin 3) ℂ) * P_C3 * dft3Matrix := by
            rw [sq]; simp [Matrix.mul_assoc]
      _ = dft3Matrixᴴ * P_C3 * (dft3Matrix * dft3Matrixᴴ) * P_C3 * dft3Matrix := by
            rw [hunitR]
      _ = (dft3Matrixᴴ * P_C3 * dft3Matrix) * (dft3Matrixᴴ * P_C3 * dft3Matrix) := by
            simp [Matrix.mul_assoc]
      _ = Matrix.diagonal ![1, omega3 * omega3, omega3] *
            Matrix.diagonal ![1, omega3 * omega3, omega3] := by rw [hdiagP]
      _ = Matrix.diagonal ![1, omega3, omega3 * omega3] := by
            rw [Matrix.diagonal_mul_diagonal]
            congr 1; funext i; fin_cases i <;> simp [hω4]
  refine ⟨?_, ?_, ?_⟩
  · intro M hM
    obtain ⟨a, b, c, rfl⟩ := (isC3Circulant_iff_poly M).mp hM
    let d : Fin 3 → ℂ :=
      ![a + b + c,
        a + b * (omega3 * omega3) + c * omega3,
        a + b * omega3 + c * (omega3 * omega3)]
    have hEq : dft3Matrixᴴ * (a • 1 + b • P_C3 + c • P_C3 ^ 2) * dft3Matrix =
        Matrix.diagonal d := by
      have hlin : dft3Matrixᴴ * (a • 1 + b • P_C3 + c • P_C3 ^ 2) * dft3Matrix =
          a • (dft3Matrixᴴ * dft3Matrix) + b • (dft3Matrixᴴ * P_C3 * dft3Matrix) +
            c • (dft3Matrixᴴ * P_C3 ^ 2 * dft3Matrix) := by
        simp only [mul_add, add_mul, Matrix.mul_smul, Matrix.smul_mul, mul_one]
      rw [hlin, hunitL, hdiagP, hdiagP2]
      ext i j
      fin_cases i <;> fin_cases j <;> simp [d]
    refine ⟨d, hEq, fun i j hij => ?_⟩
    rw [hEq, Matrix.diagonal_apply_ne _ hij]
  · refine ⟨hunitL, fun i j hij => by rw [hunitL, Matrix.one_apply_ne hij], ?_⟩
    rw [hunitL]
    unfold jarlskog
    simp
  · intro M_u M_d hu hd
    have hcomm := (isC3Circulant_mul_and_comm hu hd).2
    have hHu : IsC3Circulant (M_u * M_uᴴ) :=
      (isC3Circulant_mul_and_comm hu (isC3Circulant_conjTranspose hu)).1
    have hHd : IsC3Circulant (M_d * M_dᴴ) :=
      (isC3Circulant_mul_and_comm hd (isC3Circulant_conjTranspose hd)).1
    have hHcomm : (M_u * M_uᴴ) * (M_d * M_dᴴ) = (M_d * M_dᴴ) * (M_u * M_uᴴ) :=
      (isC3Circulant_mul_and_comm hHu hHd).2
    have hsub : (M_u * M_uᴴ) * (M_d * M_dᴴ) - (M_d * M_dᴴ) * (M_u * M_uᴴ) = 0 :=
      sub_eq_zero.mpr hHcomm
    exact ⟨hcomm, hsub, by rw [hsub, Matrix.det_zero (show Nonempty (Fin 3) from ⟨0⟩)]⟩

/-- **Headline Theorem 4 (Part 4 — `X`-Valley `D_{2d}` Uniaxial Velocity Anisotropy & Exact Circulant `C₃` CKM No-Go):** -/
theorem x_valley_d2d_anisotropy_and_circulant_C3_ckm_nogo :
    (d2dC2x * d2dC2xᵀ = 1 ∧ d2dC2y * d2dC2yᵀ = 1 ∧ d2dS4z * d2dS4zᵀ = 1 ∧
     d2dS4z * d2dS4z = d2dC2x * d2dC2y ∧
     d2dC2x * d2dS4z * d2dC2x = d2dS4zᵀ ∧
     d2dS4z ^ 4 = 1 ∧
     d2dC2x.det = 1 ∧ d2dC2y.det = 1 ∧ d2dS4z.det = -1) ∧
    ((∀ V : Matrix (Fin 3) (Fin 3) ℝ,
      (V * d2dC2x = d2dC2x * V ∧ V * d2dC2y = d2dC2y * V ∧ V * d2dS4z = d2dS4z * V) ↔
        ∃ v_perp v_par : ℝ, V = Matrix.diagonal ![v_perp, v_perp, v_par]) ∧
     LinearIndependent ℝ ![uniaxialPerp, uniaxialPar] ∧
     Module.finrank ℝ d2dInvariantSubmodule = 2 ∧
     (Matrix.diagonal ![(1 : ℝ), 1, 2] ∈ d2dInvariantSubmodule ∧
       ∀ c : ℝ, Matrix.diagonal ![(1 : ℝ), 1, 2] ≠ c • (1 : Matrix (Fin 3) (Fin 3) ℝ))) ∧
    ((∀ M : Matrix (Fin 3) (Fin 3) ℂ, IsC3Circulant M →
      ∃ d : Fin 3 → ℂ, dft3Matrixᴴ * M * dft3Matrix = Matrix.diagonal d ∧
        ∀ i j : Fin 3, i ≠ j → (dft3Matrixᴴ * M * dft3Matrix) i j = 0) ∧
     (dft3Matrixᴴ * dft3Matrix = 1 ∧
      (∀ i j : Fin 3, i ≠ j → (dft3Matrixᴴ * dft3Matrix) i j = 0) ∧
      jarlskog (by omega) (dft3Matrixᴴ * dft3Matrix) = 0) ∧
     (∀ M_u M_d : Matrix (Fin 3) (Fin 3) ℂ, IsC3Circulant M_u → IsC3Circulant M_d →
       M_u * M_d = M_d * M_u ∧
       (M_u * M_uᴴ) * (M_d * M_dᴴ) - (M_d * M_dᴴ) * (M_u * M_uᴴ) = 0 ∧
       Matrix.det ((M_u * M_uᴴ) * (M_d * M_dᴴ) - (M_d * M_dᴴ) * (M_u * M_uᴴ)) = 0)) :=
  ⟨d2d_generators_orthogonal_and_relations,
   d2d_invariant_sym3_iff_uniaxial,
   circulant_C3_simultaneous_diag_and_ckm_trivial⟩

end XValleyD2dAndCirculantCKM

/-! ## Part 5 — Route D′ `N₅`-Cancellation, Tunneling Scaling Law, SM Supertrace & SCHA Spinodal -/

section RouteDPrimeSupertraceAndSpinodal

/-- **Route D′ `N₅`-Cancellation Identity:**
under the induced-gauge hypothesis `1 / α = (16 / (3 π)) c_F N₅` and induced-gravity hypothesis
`M_Pl² a² = (4 / π) c_R N₅` (with `N₅ > 0, c_F > 0`, which automatically implies `α > 0`), the
product `M_Pl² a² α` cancels BOTH `N₅` and `π` identically: `M_Pl² a² α = (3 / 4) (c_R / c_F)`. -/
theorem route_dprime_N5_cancellation {α N_5 c_F c_R M_Pl_sq a_sq : ℝ}
    (hN : 0 < N_5) (hcF : 0 < c_F)
    (hα : 1 / α = (16 / (3 * Real.pi)) * c_F * N_5)
    (hM : M_Pl_sq * a_sq = (4 / Real.pi) * c_R * N_5) :
    M_Pl_sq * a_sq * α = (3 / 4 : ℝ) * (c_R / c_F) := by
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hNne : N_5 ≠ 0 := ne_of_gt hN
  have hcFne : c_F ≠ 0 := ne_of_gt hcF
  have hinv_pos : 0 < 1 / α := by
    rw [hα]
    have hpi_pos : 0 < Real.pi := Real.pi_pos
    positivity
  have hαpos : 0 < α := one_div_pos.mp hinv_pos
  have hαne : α ≠ 0 := ne_of_gt hαpos
  have hα_val : α = (3 * Real.pi) / (16 * c_F * N_5) := by
    have h1 : 1 = α * ((16 / (3 * Real.pi)) * c_F * N_5) := by
      have := congrArg (fun t => α * t) hα
      field_simp [hαne] at this ⊢
      linarith
    field_simp [hpi, hcFne, hNne] at h1 ⊢
    linarith
  rw [hM, hα_val]
  field_simp [hpi, hcFne, hNne]
  ring

/-- **Kaplan Tunneling `exp(-c / α)` Scaling Law:**
given `m_ratio = exp(-γ N₅)` and `1 / α = κ N₅` (`κ > 0, α > 0`), eliminating `N₅` gives
`m_ratio = exp(-(γ / κ) / α)`. -/
theorem kaplan_tunneling_alpha_law {m_ratio γ κ α N_5 : ℝ}
    (hκ : 0 < κ) (hαpos : 0 < α)
    (hm : m_ratio = Real.exp (-γ * N_5))
    (hα : 1 / α = κ * N_5) :
    m_ratio = Real.exp (-(γ / κ) / α) := by
  have hκne : κ ≠ 0 := ne_of_gt hκ
  have hαne : α ≠ 0 := ne_of_gt hαpos
  have hN : N_5 = 1 / (κ * α) := by
    field_simp [hκne, hαne] at hα ⊢
    linarith
  rw [hm, hN]
  congr 1
  field_simp [hκne, hαne]

/-- **SM On-Shell Real-DOF Supertrace Non-Cancellation (`sm_actual_supertrace_nonzero`):**
with 28 bosonic on-shell real DOF (`16` gluons + `9` massive `W±, Z` + `2` photon + `1` Higgs,
equivalently unbroken `16 + 8 + 4 = 28`), the SM supertrace `N_B - N_F` is `-62 ≠ 0` for 15
Weyl/gen (`90` fermionic real DOF) and `-68 ≠ 0` for 16 Weyl/gen with `3 ν_R` (`96` fermionic
real DOF), sharply contrasting with the toy 4-boson vs 1-Dirac-fermion cancellation `4 - 4 = 0`. -/
theorem sm_actual_supertrace_nonzero :
    ((16 : ℤ) + 9 + 2 + 1 = 28) ∧
    ((16 : ℤ) + 8 + 4 = 28) ∧
    ((28 : ℤ) - 90 = -62 ∧ (28 : ℤ) - 90 ≠ 0) ∧
    ((28 : ℤ) - 96 = -68 ∧ (28 : ℤ) - 96 ≠ 0) ∧
    ((4 : ℤ) - 4 = 0) := by
  norm_num

/-- Self-consistent harmonic approximation (SCHA) Lambert spinodal function `g(u) = u exp(-u)`. -/
noncomputable def schaSpinodal (u : ℝ) : ℝ := u * Real.exp (-u)

/-- **Global SCHA Lambert Spinodal Maximum (`u exp(-u) ≤ e⁻¹`, unique equality at `u = 1`):**
holds for ALL real `u` (hence on `[0, ∞)`), with strict inequality `u exp(-u) < e⁻¹` for all
`u ≠ 1`, `exp(-u/2) = 1 / √e` at the spinodal `u = 1`, and NO solution `g(u) = c` for any
`c > e⁻¹`! -/
theorem scha_lambert_spinodal_max :
    (∀ u : ℝ, 0 ≤ u → schaSpinodal u ≤ Real.exp (-1)) ∧
    (∀ u : ℝ, 0 ≤ u → (schaSpinodal u = Real.exp (-1) ↔ u = 1)) ∧
    (∀ u : ℝ, u ≠ 1 → schaSpinodal u < Real.exp (-1)) ∧
    (Real.exp (-(1 : ℝ) / 2) = 1 / Real.sqrt (Real.exp 1)) ∧
    (∀ c : ℝ, Real.exp (-1) < c → ∀ u : ℝ, 0 ≤ u → schaSpinodal u ≠ c) ∧
    (∀ u : ℝ, schaSpinodal u ≤ Real.exp (-1) ∧ (schaSpinodal u = Real.exp (-1) ↔ u = 1)) := by
  have hstrict : ∀ u : ℝ, u ≠ 1 → schaSpinodal u < Real.exp (-1) := by
    intro u hne
    have hsub_ne : u - 1 ≠ 0 := sub_ne_zero.mpr hne
    have hlt : u < Real.exp (u - 1) := by
      have h := Real.add_one_lt_exp hsub_ne
      linarith
    have hexp_pos : 0 < Real.exp (-u) := Real.exp_pos (-u)
    have hprod : Real.exp (u - 1) * Real.exp (-u) = Real.exp (-1) := by
      rw [← Real.exp_add]; congr 1; ring
    unfold schaSpinodal
    calc u * Real.exp (-u) < Real.exp (u - 1) * Real.exp (-u) :=
          mul_lt_mul_of_pos_right hlt hexp_pos
      _ = Real.exp (-1) := hprod
  have hall : ∀ u : ℝ, schaSpinodal u ≤ Real.exp (-1) ∧
      (schaSpinodal u = Real.exp (-1) ↔ u = 1) := by
    intro u
    by_cases h1 : u = 1
    · subst h1
      unfold schaSpinodal
      simp
    · have hlt := hstrict u h1
      exact ⟨hlt.le, ⟨fun heq => absurd heq (ne_of_lt hlt), fun hu => absurd hu h1⟩⟩
  have hsqrt : Real.exp (-(1 : ℝ) / 2) = 1 / Real.sqrt (Real.exp 1) := by
    have hsq : Real.sqrt (Real.exp 1) = Real.exp (1 / 2 : ℝ) := by
      rw [show Real.exp 1 = (Real.exp (1 / 2 : ℝ)) ^ 2 by rw [sq, ← Real.exp_add]; norm_num,
        Real.sqrt_sq (Real.exp_pos _).le]
    rw [hsq, one_div, ← Real.exp_neg]
    congr 1; ring
  refine ⟨fun u _ => (hall u).1, fun u _ => (hall u).2, hstrict, hsqrt, ?_, hall⟩
  intro c hc u _ hEq
  linarith [(hall u).1]

/-- **Headline Theorem 5 (Part 5 — Route D′ `N₅`-Cancellation, Kaplan Tunneling Scaling, SM Supertrace & SCHA Spinodal):** -/
theorem route_dprime_scaling_sm_supertrace_and_scha_spinodal :
    (∀ {α N_5 c_F c_R M_Pl_sq a_sq : ℝ}, 0 < N_5 → 0 < c_F →
      1 / α = (16 / (3 * Real.pi)) * c_F * N_5 →
      M_Pl_sq * a_sq = (4 / Real.pi) * c_R * N_5 →
      M_Pl_sq * a_sq * α = (3 / 4 : ℝ) * (c_R / c_F)) ∧
    (∀ {m_ratio γ κ α N_5 : ℝ}, 0 < κ → 0 < α →
      m_ratio = Real.exp (-γ * N_5) → 1 / α = κ * N_5 →
      m_ratio = Real.exp (-(γ / κ) / α)) ∧
    (((28 : ℤ) - 90 = -62 ∧ (28 : ℤ) - 90 ≠ 0) ∧
     ((28 : ℤ) - 96 = -68 ∧ (28 : ℤ) - 96 ≠ 0) ∧
     ((4 : ℤ) - 4 = 0)) ∧
    ((∀ u : ℝ, 0 ≤ u → schaSpinodal u ≤ Real.exp (-1)) ∧
     (∀ u : ℝ, 0 ≤ u → (schaSpinodal u = Real.exp (-1) ↔ u = 1)) ∧
     (∀ u : ℝ, u ≠ 1 → schaSpinodal u < Real.exp (-1)) ∧
     (Real.exp (-(1 : ℝ) / 2) = 1 / Real.sqrt (Real.exp 1)) ∧
     (∀ c : ℝ, Real.exp (-1) < c → ∀ u : ℝ, 0 ≤ u → schaSpinodal u ≠ c)) :=
  ⟨fun hN hcF hα hM => route_dprime_N5_cancellation hN hcF hα hM,
   fun hκ hαp hm hα => kaplan_tunneling_alpha_law hκ hαp hm hα,
   ⟨sm_actual_supertrace_nonzero.2.2.1, sm_actual_supertrace_nonzero.2.2.2.1,
    sm_actual_supertrace_nonzero.2.2.2.2⟩,
   ⟨scha_lambert_spinodal_max.1, scha_lambert_spinodal_max.2.1,
    scha_lambert_spinodal_max.2.2.1, scha_lambert_spinodal_max.2.2.2.1,
    scha_lambert_spinodal_max.2.2.2.2.1⟩⟩

end RouteDPrimeSupertraceAndSpinodal

/-! ## Registered Rung-2 NodeMeta Entries (1-for-1 with the 5 Headline Theorems) -/

section RegisteredNodes

def node_axial_anomaly_ledger_and_dynkin_universality : NodeMeta :=
  { decl := ``axial_anomaly_ledger_and_dynkin_universality,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 3-generation generation-universal axial anomaly sums qcdAnomaly Xu Xd = 3(Xu + Xd) and emAnomaly Xu Xd Xe = 6((4/3)Xu + (1/3)Xd + Xe) over ℚ; 1-generation SM Weyl gauge Dynkin sums sumT3_1gen, sumT2_1gen, sumY2_1gen (and sterile ν_R^c extensions)",
      "SCOPE: proves for unit signs Xu, Xd, Xe ∈ {-1, 1} that emAnomaly = 16 ↔ (1, 1, 1) forcing qcdAnomaly = 6 ≠ 0; proves qcdAnomaly = 0 ↔ Xd = -Xu and complete realized QCD-anomaly-free EM spectrum {-12, 0, 12} with E = 12 ↔ (1, -1, 1) and explicit witnesses for 0 at (1, -1, -1) and -12 at (-1, 1, -1); proves lepton-only (0, 0, 1) gives (N, E) = (0, 6); proves exact 1-gen SM Dynkin universality sumT3_1gen = sumT2_1gen = (3/5) sumY2_1gen = 2 (both with and without sterile ν_R^c) and (3/5)/(1 + 3/5) = 3/8; does NOT derive QFT 1-loop diagrams or continuum RG running"
    ],
    title := "GENERATION-UNIVERSAL AXIAL ANOMALY LEDGER (E = 16 FORCES N = 6; QCD-FREE SPECTRUM {-12, 0, 12}) & 1-GENERATION SM DYNKIN UNIVERSALITY (T₃ = T₂ = (3/5) Y² = 2)",
    paper := "Foundation/Rung2_Matter_3D/AnomalyLedgerHoppingHexagonAndValleyObstructions.lean (Module 43, Part 1)" }

def node_gauged_bl_nuR_necessity_and_su3_centralizer_obstruction : NodeMeta :=
  { decl := ``gauged_bl_nuR_necessity_and_su3_centralizer_obstruction,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 1-generation 15-vs-16 Weyl B-L linear/cubic anomaly sums bl_linear_15, bl_cubic_15, bl_linear_16, bl_cubic_16 over ℚ; block-diagonal su(3) subalgebra IsBlockSU3 (with explicit 8-element skew-Hermitian basis su3Basis) inside sl(4, ℂ) and su(4) = IsInSU4; canonical U(1)_{B-L} generator genBL = diag(1, 1, 1, -3)",
      "SCOPE: proves bl_linear_15 = bl_cubic_15 = -1 ≠ 0 and unique cancellation bl_linear_16 qν = 0 ↔ qν = 1 and bl_cubic_16 qν = 0 ↔ qν = 1; proves all 8 su3Basis matrices lie in IsBlockSU3; proves exact centralizer of block-diagonal su(3) is ℂ·genBL in sl(4, ℂ) and iℝ·genBL in su(4); deduces exact non-Abelian su(2)_L obstruction (every two centralizer elements commute, ruling out [T₁, T₂] = T₃ ≠ 0 and [T₁, T₂] = i T₃ ≠ 0); does NOT rule out electroweak gauge sectors external to su(4)"
    ],
    title := "GAUGED U(1)_{B-L} 15-VS-16 WEYL ANOMALY (UNIQUE ν_R^c NECESSITY) & EXACT su(3) CENTRALIZER IN su(4) (= u(1)_{B-L}, NON-ABELIAN su(2)_L OBSTRUCTION)",
    paper := "Foundation/Rung2_Matter_3D/AnomalyLedgerHoppingHexagonAndValleyObstructions.lean (Module 43, Part 2)" }

def node_diamond_girth6_hopping_expansion_and_chair_hexagon_flux : NodeMeta :=
  { decl := ``diamond_girth6_hopping_expansion_and_chair_hexagon_flux,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 3D diamond lattice bonds diamondBondZ = Foundation.Rung2.δ with arbitrary U(1) Peierls bond phases phase : (Fin 3 → ℤ) → Fin 4 → ℝ; closed A-rooted walk fluxes walkFlux2, walkFlux4, walkFlux6, chairHexFlux; uniform-B Landau-gauge witness landauPhase; rides Module 42 walk-closure and chair-hexagon classification lemmas",
      "SCOPE: proves odd closed walks of lengths 1, 3, 5 do not exist; proves ALL closed 2-walks and 4-walks have identically zero Peierls flux and unit holonomy for EVERY gauge field (gauge independence through κ⁵); proves ALL backtracking closed 6-walks also have zero flux; proves non-backtracking closed 6-walks are chair hexagons with exact reversal negation, strict local U(1) gauge invariance, exact 24-to-12 pairing ∑_{24} exp(i Φ) = ∑_{12} 2 cos Φ, and explicit Landau-gauge witness chairHexFlux (landauPhase B) x 0 1 2 = 4 B (≠ 0 and cos < 1 at B = π/4); does NOT construct the infinite-volume functional determinant -ln det(1 - κ H[U])"
    ],
    title := "EXACT 3D DIAMOND GIRTH-6 HOPPING-EXPANSION THEOREM: GAUGE INDEPENDENCE THROUGH κ⁵, BACKTRACKING-6 VANISHING & GAUGE-INVARIANT CHAIR-HEXAGON 2 cos Φ FLUX AT κ⁶",
    paper := "Foundation/Rung2_Matter_3D/AnomalyLedgerHoppingHexagonAndValleyObstructions.lean (Module 43, Part 3)" }

def node_x_valley_d2d_anisotropy_and_circulant_C3_ckm_nogo : NodeMeta :=
  { decl := ``x_valley_d2d_anisotropy_and_circulant_C3_ckm_nogo,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: X_z-valley D_{2d} orthogonal generators d2dC2x, d2dC2y, d2dS4z ∈ O(3) and invariant subspace d2dInvariantSubmodule on Matrix (Fin 3) (Fin 3) ℝ; cyclic C₃ permutation P_C3 and circulant predicate IsC3Circulant on Matrix (Fin 3) (Fin 3) ℂ; rides Module 41 unitary dft3Matrix and jarlskog",
      "SCOPE: proves D_{2d} generators satisfy orthogonality, det(C_{2x}) = det(C_{2y}) = 1, det(S_{4z}) = -1, S_{4z}² = C_{2x} C_{2y}, C_{2x} S_{4z} C_{2x} = S_{4z}ᵀ, and S_{4z}⁴ = 1; proves ANY D_{2d}-invariant 3×3 real matrix (hence automatically symmetric) is exactly diag(v_⊥, v_⊥, v_∥) forming a 2-dimensional subspace (Module.finrank = 2) with anisotropic witness diag(1, 1, 2); proves every C₃-circulant matrix is diagonalized by fixed unitary dft3Matrix yielding trivial CKM dft3Matrixᴴ * dft3Matrix = 1 (jarlskog = 0), and proves basis-independently that any two C₃-circulant mass matrices commute with [M_u M_uᴴ, M_d M_dᴴ] = 0 and det = 0; does NOT derive measured CKM angles or dynamical C₃-breaking textures"
    ],
    title := "X_z-VALLEY D_{2d} UNIAXIAL VELOCITY ANISOTROPY (2D INVARIANT SUBSPACE) & EXACT CIRCULANT C₃ SIMULTANEOUS DIAGONALIZATION / CKM & JARLSKOG NO-GO",
    paper := "Foundation/Rung2_Matter_3D/AnomalyLedgerHoppingHexagonAndValleyObstructions.lean (Module 43, Part 4)" }

def node_route_dprime_scaling_sm_supertrace_and_scha_spinodal : NodeMeta :=
  { decl := ``route_dprime_scaling_sm_supertrace_and_scha_spinodal,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: algebraic Route D′ induced-gauge/gravity hypotheses (1/α = (16/(3π)) c_F N₅, M_Pl² a² = (4/π) c_R N₅) and Kaplan tunneling hypotheses (m_ratio = exp(-γ N₅), 1/α = κ N₅); combinatorial SM real-DOF supertrace arithmetic; SCHA Lambert spinodal function schaSpinodal u = u exp(-u)",
      "SCOPE: proves exact N₅- and π-cancellation M_Pl² a² α = (3/4)(c_R / c_F) from N₅ > 0, c_F > 0 alone; proves exact Kaplan tunneling scaling m_ratio = exp(-(γ/κ)/α); proves SM real-DOF supertrace 28 - 90 = -62 ≠ 0 (15 Weyl/gen) and 28 - 96 = -68 ≠ 0 (16 Weyl/gen with 3 ν_R) vs 4 - 4 = 0; proves exact spinodal bound schaSpinodal u ≤ exp(-1) with strict inequality schaSpinodal u < exp(-1) for all u ≠ 1, unique maximizer u = 1 (where exp(-1/2) = 1 / √e), and nonexistence of solutions for c > exp(-1); scaling hypotheses are external inputs, NOT derived from 5D lattice dynamics"
    ],
    title := "ROUTE D′ N₅-CANCELLATION, KAPLAN TUNNELING exp(-(γ/κ)/α) SCALING, SM REAL-DOF SUPERTRACE (-62 / -68 ≠ 0) & EXACT SCHA LAMBERT SPINODAL BOUND (u e⁻ᵘ ≤ e⁻¹)",
    paper := "Foundation/Rung2_Matter_3D/AnomalyLedgerHoppingHexagonAndValleyObstructions.lean (Module 43, Part 5)" }

end RegisteredNodes

end Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions
