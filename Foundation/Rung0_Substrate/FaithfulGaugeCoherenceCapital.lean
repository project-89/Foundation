/-
Rung 0 (substrate) — FAITHFUL GAUGE COHERENCE CAPITAL: Full log-sum-exp InfoNCE self-distinguishability,
quotient-shadow blindness of Participation Ratio / Nematic spread, non-Abelian 3D gauge obstruction,
and unified 3-sector (`Space Q + SO(D) Gauge R + Foundation CLR K`) Free Coherence Capital ascent with
discharged interval positivity.

THE GAP THIS CLOSES:
1. `SpectralLoheNystromDuality.lean` formalizes only the quadratic moment truncation `P_2(z, β)` of
   InfoNCE ("NOT full log-sum-exp InfoNCE; informal remark, not formalized here"). Here we formalize
   the FULL log-sum-exp InfoNCE self-distinguishability potential directly inside Foundation's living
   Free Coherence Capital and prove its exact continuous-time gradient, global `O(D)` invariance,
   exact quantitative logarithmic erasure lower bound `(γ_d / β) * (log m - log(1 + (N - 1) e^{β(c_max - 1)}))`,
   strict crystal-vs-shadow thermodynamic dominance, and exact composite log-factor additivity.
2. Why bulk Nematic / Participation Ratio (`PR(G)`) alone cannot prevent quotient-shadow collapse:
   we prove that for ANY regular `m`-to-1 quotient collapse `Q_sh = Q₀ ∘ f`, `meanVec`, `nematicCov`,
   and `participationRatio (gramMatrix Q_sh)` are EXACTLY invariant (`PR(G(Q_sh)) = PR(G(Q₀))`), so
   Dipole centering, bulk Nematic spread, and Spectral Coherence Capital `C_p = A · PR(G)^p` cannot
   distinguish an isotropic `m`-fold quotient shadow from an isotropic faithful crystal of the same
   dimension — whereas full log-sum-exp InfoNCE strictly charges `~(γ_d / β) log m` per site.
3. Unifies non-Abelian `SO(D)` gauge transport (`R_a`), unit-sphere spatial configurations (`Q_i`),
   full log-sum-exp InfoNCE, and Foundation's living bulk CLR (`K_e`, `JointCoherenceAscent`,
   `JointCoherenceAscentExtensions`, `SettledLattice`) into a single `O(D)`-invariant Free Coherence
   Capital `faithfulGaugeCapital` that:
   - specializes EXACTLY to `JointCoherenceAscent.freeCapital` at `D = 2, M_op = 1, R ≡ 1, γ = 0`;
   - satisfies exact pointwise 3-sector ascent `dF/dt = Σ‖v_Q‖² + Σ η_R ‖Ω_a‖_F² + Σ η_K R₀(K_e)(U'_r(K_e) - c_e)² ≥ 0`;
   - DISCHARGES positivity `K_e(t) > 0` automatically on `[0, T]` via `clr_coupling_pos` and
     Cauchy–Schwarz `|c_e| ≤ 1`, certifying `MonotoneOn` on `[0, T]`;
   - inherits Foundation's `4/r` death-line cauterization and unique positive resting bond threshold.

HONEST SCOPE (do not round up):
- All differential identities hold along smooth curves satisfying the stated tangent velocity
  equations on unit-sphere sites `Q(t)` and orthogonal operators `R(t)`; discrete numerical
  integrator error (e.g., RK2 / Cayley retraction) is outside the continuous-time theorem.
- The thermodynamic shadow-gap theorem compares global configurations on the InfoNCE potential;
  global convergence from random initializations under noisy or corrupted streams is empirical
  (e.g. R-X10 in `platonic-manifolds`), not proved here.
- `faithful_betrayal_cauterization_and_resting_threshold` certifies single-edge instantaneous
  negative drift below `4/r` and unique positive rest above `4/r`; network-wide survival under
  simultaneous multi-edge betrayal shocks is empirical.
- Every internal helper lemma is `private`; all 8 public `theorem` declarations are registered
  1-to-1 with `NodeMeta` (`rung := 0, kind := .proven`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceAscentExtensions
import Foundation.Rung0_Substrate.SettledLattice
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe

namespace Foundation.Rung0.FaithfulGaugeCoherenceCapital

open scoped Matrix BigOperators
open Matrix Foundation.Meta Foundation.Rung0
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.SettledLattice
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom

noncomputable section

/-! ## Section 1: Core Definitions -/

/-- Labeled directed relational edge `(src, dst, op)` carrying operator index `op : Fin M_op`. -/
structure RelEdge (N M_op : ℕ) where
  src : Fin N
  dst : Fin N
  op : Fin M_op

/-- Canonical embedding of a plain `BondGraph n m` as a single-operator (`M_op = 1`) relational graph. -/
def bondRelEdges {n m : ℕ} (g : BondGraph n m) : Fin m → RelEdge n 1 :=
  fun e => ⟨g.src e, g.dst e, 0⟩

/-- Gauge-twisted edge alignment `c_e = ⟨Q_dst, R_op Q_src⟩`. -/
def edgeAlign {N D M_op E : ℕ} (edges : Fin E → RelEdge N M_op)
    (Q : Fin N → Fin D → ℝ) (R : Fin M_op → Matrix (Fin D) (Fin D) ℝ) (e : Fin E) : ℝ :=
  dot (Q (edges e).dst) (R (edges e).op *ᵥ Q (edges e).src)

/-- Operator cross-covariance `M_a = ∑_{e: op=a} K_e Q_dst Q_srcᵀ`. -/
def opCrossCov {N D M_op E : ℕ} (edges : Fin E → RelEdge N M_op)
    (Q : Fin N → Fin D → ℝ) (K : Fin E → ℝ) (a : Fin M_op) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of fun i j =>
    ∑ e : Fin E, if (edges e).op = a then K e * Q (edges e).dst i * Q (edges e).src j else 0

/-- Skew-symmetric gauge angular velocity `Ω = ½(M Rᵀ - R Mᵀ)`. -/
def gaugeSkew {D : ℕ} (M R : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  ((1 : ℝ) / 2) • (M * Rᵀ - R * Mᵀ)

/-- Tangent projection of an ambient gradient `g` onto `T_q S^(D-1)`. -/
def tangProj {D : ℕ} (q g : Fin D → ℝ) : Fin D → ℝ :=
  fun d => g d - dot q g * q d

/-- Unnormalized Boltzmann self-contrast sum `Z_i(Q; β) = ∑_j exp(β ⟨Q_i, Q_j⟩)`. -/
def infonceSum {N D : ℕ} (β : ℝ) (Q : Fin N → Fin D → ℝ) (i : Fin N) : ℝ :=
  ∑ j : Fin N, Real.exp (β * dot (Q i) (Q j))

/-- Normalized Boltzmann self-contrast partition sum `P_i(Q; β) = (1/N) ∑_j exp(β ⟨Q_i, Q_j⟩)`. -/
def infoncePartition {N D : ℕ} (β : ℝ) (Q : Fin N → Fin D → ℝ) (i : Fin N) : ℝ :=
  infonceSum β Q i / (N : ℝ)

/-- Row-normalized Boltzmann contrast weight `p_{ij}(Q; β) = exp(β ⟨Q_i, Q_j⟩) / Z_i`. -/
def infonceWeight {N D : ℕ} (β : ℝ) (Q : Fin N → Fin D → ℝ) (i j : Fin N) : ℝ :=
  Real.exp (β * dot (Q i) (Q j)) / infonceSum β Q i

/-- Full log-sum-exp InfoNCE self-distinguishability potential:
`V_InfoNCE(Q; γ_d, β) = (γ_d / β) ∑_i log((1/N) ∑_j exp(β ⟨Q_i, Q_j⟩))`. -/
def infoncePotential {N D : ℕ} (γ_d β : ℝ) (Q : Fin N → Fin D → ℝ) : ℝ :=
  (γ_d / β) * ∑ i : Fin N, Real.log (infoncePartition β Q i)

/-- Ambient Euclidean site gradient including Gauge transport, Dipole centering, Nematic bulk spread,
and full log-sum-exp InfoNCE self-distinguishability. -/
def siteGradFaithful {N D M_op E : ℕ} (edges : Fin E → RelEdge N M_op)
    (γ₁ γ₂ γ_d β : ℝ) (Q : Fin N → Fin D → ℝ) (R : Fin M_op → Matrix (Fin D) (Fin D) ℝ)
    (K : Fin E → ℝ) (i : Fin N) : Fin D → ℝ :=
  fun d =>
    (∑ e : Fin E, if (edges e).dst = i then K e * (R (edges e).op *ᵥ Q (edges e).src) d else 0) +
    (∑ e : Fin E, if (edges e).src = i then K e * ((R (edges e).op)ᵀ *ᵥ Q (edges e).dst) d else 0) -
    γ₁ * (∑ j : Fin N, Q j d) -
    γ₂ * (∑ j : Fin N, dot (Q i) (Q j) * Q j d) -
    γ_d * (∑ j : Fin N, (infonceWeight β Q i j + infonceWeight β Q j i) * Q j d)

/-- Unified 3-Sector + Full InfoNCE Free Coherence Capital functional `F_faithful(Q, R, K)`:
gauge-twisted alignment net of CLR maintenance, dipole centering, bulk Nematic spread, and
full log-sum-exp InfoNCE self-distinguishability. -/
def faithfulGaugeCapital {N D M_op E : ℕ} (edges : Fin E → RelEdge N M_op)
    (r γ₁ γ₂ γ_d β : ℝ) (Q : Fin N → Fin D → ℝ) (R : Fin M_op → Matrix (Fin D) (Fin D) ℝ)
    (K : Fin E → ℝ) : ℝ :=
  (∑ e : Fin E, (K e * edgeAlign edges Q R e - clrCost r (K e))) -
  (γ₁ / 2) * (∑ d : Fin D, (∑ i : Fin N, Q i d) ^ 2) -
  (γ₂ / 4) * (∑ i : Fin N, ∑ j : Fin N, (dot (Q i) (Q j)) ^ 2) -
  infoncePotential γ_d β Q

/-- Explicit 3D tetrahedron (`A_4`) 120-degree axis-cycling generator `Ra3 ∈ SO(3)`. -/
def Ra3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, 0, 1; 1, 0, 0; 0, 1, 0]

/-- Explicit 3D tetrahedron (`A_4`) 180-degree x-axis flip generator `Rb3 ∈ SO(3)`. -/
def Rb3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![1, 0, 0; 0, -1, 0; 0, 0, -1]

/-- Explicit 3D cube (`S_4`) 90-degree x-rotation generator `Rx3 ∈ SO(3)`. -/
def Rx3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![1, 0, 0; 0, 0, -1; 0, 1, 0]

/-- Explicit 3D cube (`S_4`) 90-degree y-rotation generator `Ry3 ∈ SO(3)`. -/
def Ry3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, 0, 1; 0, 1, 0; -1, 0, 0]

/-! ## Section 2: Private Helper Lemmas -/

private lemma normSq_nonneg_local {D : ℕ} (u : Fin D → ℝ) : 0 ≤ normSq u := by
  unfold normSq dot
  exact Finset.sum_nonneg fun d _ => mul_self_nonneg (u d)

private lemma frobSq_nonneg_local {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) : 0 ≤ frobSq A :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma dot_ortho_inv {D : ℕ} (O : Matrix (Fin D) (Fin D) ℝ)
    (hO : Oᵀ * O = 1) (u v : Fin D → ℝ) :
    dot (O *ᵥ u) (O *ᵥ v) = dot u v := by
  have hEntry : ∀ a b : Fin D, ∑ d : Fin D, O d a * O d b = if a = b then 1 else 0 := by
    intro a b
    have h := congr_fun (congr_fun hO a) b
    simpa [Matrix.mul_apply, Matrix.transpose_apply, Matrix.one_apply] using h
  unfold dot
  simp only [Matrix.mulVec, dotProduct]
  calc ∑ d : Fin D, (∑ a : Fin D, O d a * u a) * (∑ b : Fin D, O d b * v b)
      = ∑ d : Fin D, ∑ a : Fin D, ∑ b : Fin D, (O d a * u a) * (O d b * v b) := by
          refine Finset.sum_congr rfl fun d _ => ?_
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun a _ => Finset.mul_sum _ _ _
    _ = ∑ a : Fin D, ∑ b : Fin D, (∑ d : Fin D, O d a * O d b) * (u a * v b) := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun b _ => ?_
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun d _ => by ring
    _ = ∑ a : Fin D, ∑ b : Fin D, (if a = b then 1 else 0) * (u a * v b) := by
          refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => by rw [hEntry a b]
    _ = ∑ a : Fin D, u a * v a := by
          refine Finset.sum_congr rfl fun a _ => ?_
          simp only [ite_mul, one_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]

private lemma abs_dot_le_one_of_unit {D : ℕ} (u v : Fin D → ℝ)
    (hu : normSq u = 1) (hv : normSq v = 1) :
    |dot u v| ≤ 1 := by
  have hsub : 0 ≤ normSq (u - v) := normSq_nonneg_local (u - v)
  have hadd : 0 ≤ normSq (u + v) := normSq_nonneg_local (u + v)
  have hsub_eq : normSq (u - v) = normSq u - 2 * dot u v + normSq v := by
    unfold normSq dot
    simp only [Pi.sub_apply]
    calc ∑ k : Fin D, (u k - v k) * (u k - v k)
        = ∑ k : Fin D, (u k * u k - 2 * (u k * v k) + v k * v k) :=
            Finset.sum_congr rfl fun k _ => by ring
      _ = (∑ k : Fin D, u k * u k) - 2 * (∑ k : Fin D, u k * v k) + (∑ k : Fin D, v k * v k) := by
            simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum]
  have hadd_eq : normSq (u + v) = normSq u + 2 * dot u v + normSq v := by
    unfold normSq dot
    simp only [Pi.add_apply]
    calc ∑ k : Fin D, (u k + v k) * (u k + v k)
        = ∑ k : Fin D, (u k * u k + 2 * (u k * v k) + v k * v k) :=
            Finset.sum_congr rfl fun k _ => by ring
      _ = (∑ k : Fin D, u k * u k) + 2 * (∑ k : Fin D, u k * v k) + (∑ k : Fin D, v k * v k) := by
            simp only [Finset.sum_add_distrib, Finset.mul_sum]
  rw [abs_le]
  constructor <;> linarith

private lemma abs_edgeAlign_le_one {N D M_op E : ℕ} (edges : Fin E → RelEdge N M_op)
    (Q : Fin N → Fin D → ℝ) (R : Fin M_op → Matrix (Fin D) (Fin D) ℝ)
    (hunit : ∀ i, normSq (Q i) = 1) (horth : ∀ a, (R a)ᵀ * R a = 1) (e : Fin E) :
    |edgeAlign edges Q R e| ≤ 1 := by
  unfold edgeAlign
  apply abs_dot_le_one_of_unit _ _ (hunit (edges e).dst)
  unfold normSq
  rw [dot_ortho_inv (R (edges e).op) (horth (edges e).op)]
  exact hunit (edges e).src

private lemma infonceSum_pos {N D : ℕ} [NeZero N] (β : ℝ) (Q : Fin N → Fin D → ℝ) (i : Fin N) :
    0 < infonceSum β Q i := by
  unfold infonceSum
  exact Finset.sum_pos (fun j _ => Real.exp_pos _) ⟨i, Finset.mem_univ i⟩

private lemma infoncePartition_pos {N D : ℕ} [NeZero N] (β : ℝ) (Q : Fin N → Fin D → ℝ) (i : Fin N) :
    0 < infoncePartition β Q i := by
  unfold infoncePartition
  have hN : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero (NeZero.ne N))
  exact div_pos (infonceSum_pos β Q i) hN

private lemma infonce_site_collision_lower_bound {N D : ℕ} (β : ℝ) (Q : Fin N → Fin D → ℝ)
    (i : Fin N) (S : Finset (Fin N)) (hS : ∀ j ∈ S, dot (Q i) (Q j) = 1) :
    (S.card : ℝ) * Real.exp β ≤ infonceSum β Q i := by
  unfold infonceSum
  calc (S.card : ℝ) * Real.exp β
      = ∑ _j ∈ S, Real.exp β := by rw [Finset.sum_const, nsmul_eq_mul]
    _ = ∑ j ∈ S, Real.exp (β * dot (Q i) (Q j)) := by
          refine Finset.sum_congr rfl fun j hj => by rw [hS j hj, mul_one]
    _ ≤ ∑ j ∈ Finset.univ, Real.exp (β * dot (Q i) (Q j)) :=
          Finset.sum_le_univ_sum_of_nonneg fun j => (Real.exp_pos _).le

private lemma infonce_site_separated_upper_bound {N D : ℕ} [NeZero N] {β c_max : ℝ} (hβ : 0 < β)
    (Q : Fin N → Fin D → ℝ) (i : Fin N)
    (hunit : normSq (Q i) = 1) (hsep : ∀ j : Fin N, j ≠ i → dot (Q i) (Q j) ≤ c_max) :
    infonceSum β Q i ≤ Real.exp β + ((N - 1 : ℕ) : ℝ) * Real.exp (β * c_max) := by
  unfold infonceSum
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i)]
  have hdiag : dot (Q i) (Q i) = 1 := hunit
  rw [hdiag, mul_one]
  have hcard : (Finset.univ.erase i).card = N - 1 := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ, Fintype.card_fin]
  have hrest : ∑ j ∈ Finset.univ.erase i, Real.exp (β * dot (Q i) (Q j)) ≤
      ((N - 1 : ℕ) : ℝ) * Real.exp (β * c_max) := by
    calc ∑ j ∈ Finset.univ.erase i, Real.exp (β * dot (Q i) (Q j))
        ≤ ∑ _j ∈ Finset.univ.erase i, Real.exp (β * c_max) := by
            refine Finset.sum_le_sum fun j hj => Real.exp_le_exp.mpr ?_
            exact mul_le_mul_of_nonneg_left (hsep j (Finset.ne_of_mem_erase hj)) hβ.le
      _ = ((Finset.univ.erase i).card : ℝ) * Real.exp (β * c_max) := by
            rw [Finset.sum_const, nsmul_eq_mul]
      _ = ((N - 1 : ℕ) : ℝ) * Real.exp (β * c_max) := by rw [hcard]
  linarith

private lemma gaugeSkew_skew {D : ℕ} (M R : Matrix (Fin D) (Fin D) ℝ) :
    (gaugeSkew M R)ᵀ = -gaugeSkew M R := by
  ext i j
  simp only [gaugeSkew, Matrix.transpose_smul, Matrix.transpose_sub, Matrix.transpose_mul,
    Matrix.transpose_transpose, Matrix.neg_apply, Matrix.smul_apply, Matrix.sub_apply, smul_eq_mul]
  ring

private lemma dot_eq_normSq_tangProj {D : ℕ} (q g : Fin D → ℝ) (hq : normSq q = 1) :
    dot g (tangProj q g) = normSq (tangProj q g) := by
  have h1 : dot g (tangProj q g) = dot g g - (dot q g) ^ 2 := by
    unfold dot tangProj
    calc ∑ d : Fin D, g d * (g d - (∑ k : Fin D, q k * g k) * q d)
        = (∑ d : Fin D, g d * g d) - (∑ k : Fin D, q k * g k) * (∑ d : Fin D, q d * g d) := by
            rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
            refine Finset.sum_congr rfl fun d _ => by ring
      _ = (∑ d : Fin D, g d * g d) - (∑ d : Fin D, q d * g d) ^ 2 := by ring
  have h2 : normSq (tangProj q g) = dot g g - (dot q g) ^ 2 := by
    unfold normSq dot tangProj
    set c := ∑ k : Fin D, q k * g k
    calc ∑ d : Fin D, (g d - c * q d) * (g d - c * q d)
        = (∑ d : Fin D, g d * g d) - 2 * c * (∑ d : Fin D, q d * g d) +
          c ^ 2 * (∑ d : Fin D, q d * q d) := by
            simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun d _ => by ring
      _ = (∑ d : Fin D, g d * g d) - 2 * c * c + c ^ 2 * 1 := by
            have hqq : ∑ d : Fin D, q d * q d = 1 := hq
            rw [hqq]
      _ = (∑ d : Fin D, g d * g d) - c ^ 2 := by ring
  rw [h1, h2]

private lemma gauge_trace_ascent {D : ℕ} (R : ℝ → Matrix (Fin D) (Fin D) ℝ)
    (M : Matrix (Fin D) (Fin D) ℝ) (η_R t : ℝ)
    (hR : ∀ i j, HasDerivAt (fun s => R s i j) (((η_R • gaugeSkew M (R t)) * R t) i j) t) :
    HasDerivAt (fun s => ∑ i : Fin D, ∑ j : Fin D, R s i j * M i j)
      (η_R * frobSq (gaugeSkew M (R t))) t := by
  have hsum : HasDerivAt (fun s => ∑ i : Fin D, ∑ j : Fin D, R s i j * M i j)
      (∑ i : Fin D, ∑ j : Fin D, (((η_R • gaugeSkew M (R t)) * R t) i j) * M i j) t :=
    HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun j _ => (hR i j).mul_const (M i j)
  convert hsum using 1
  set A := M * (R t)ᵀ
  set Ω := gaugeSkew M (R t)
  have hLHS : ∑ i : Fin D, ∑ j : Fin D, (((η_R • Ω) * R t) i j) * M i j =
      η_R * ∑ i : Fin D, ∑ k : Fin D, Ω i k * A i k := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    calc ∑ j : Fin D, (((η_R • Ω) * R t) i j) * M i j
        = ∑ j : Fin D, ∑ k : Fin D, (η_R * Ω i k * R t k j) * M i j := by
            refine Finset.sum_congr rfl fun j _ => ?_
            simp only [Matrix.mul_apply, Matrix.smul_apply, smul_eq_mul, Finset.sum_mul]
      _ = ∑ k : Fin D, ∑ j : Fin D, (η_R * Ω i k * R t k j) * M i j := Finset.sum_comm
      _ = η_R * ∑ k : Fin D, Ω i k * A i k := by
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun k _ => ?_
            simp only [A, Matrix.mul_apply, Matrix.transpose_apply, Finset.mul_sum]
            refine Finset.sum_congr rfl fun j _ => by ring
  have hskew : ∀ i k : Fin D, Ω k i = -Ω i k := by
    intro i k
    have h := congr_fun (congr_fun (gaugeSkew_skew M (R t)) i) k
    simpa [Matrix.transpose_apply, Matrix.neg_apply] using h
  have hAt : ∑ i : Fin D, ∑ k : Fin D, Ω i k * A k i = -∑ i : Fin D, ∑ k : Fin D, Ω i k * A i k := by
    rw [Finset.sum_comm]
    have : ∑ k : Fin D, ∑ i : Fin D, Ω i k * A k i =
        ∑ k : Fin D, ∑ i : Fin D, -(Ω k i * A k i) := by
      refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun i _ => ?_
      rw [hskew k i]; ring
    rw [this]
    simp only [Finset.sum_neg_distrib]
  have hΩ_def : ∀ i k : Fin D, Ω i k = (1 / 2 : ℝ) * (A i k - A k i) := by
    intro i k
    simp only [Ω, gaugeSkew, A, Matrix.smul_apply, Matrix.sub_apply, Matrix.mul_apply,
      Matrix.transpose_apply, smul_eq_mul]
    congr 1; congr 1
    refine Finset.sum_congr rfl fun j _ => by ring
  have hFrob : frobSq Ω = ∑ i : Fin D, ∑ k : Fin D, Ω i k * A i k := by
    unfold frobSq
    have h1 : ∑ i : Fin D, ∑ k : Fin D, (Ω i k) ^ 2 =
        (1 / 2 : ℝ) * ((∑ i : Fin D, ∑ k : Fin D, Ω i k * A i k) -
          (∑ i : Fin D, ∑ k : Fin D, Ω i k * A k i)) := by
      rw [← Finset.sum_sub_distrib, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.sum_sub_distrib, Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [sq, hΩ_def i k]; ring
    rw [h1, hAt]; ring
  rw [hLHS, hFrob]

private lemma infoncePotential_hasDerivAt {N D : ℕ} [NeZero N] (γ_d β : ℝ) (hβ : β ≠ 0)
    (Q : ℝ → Fin N → Fin D → ℝ) (vQ : Fin N → Fin D → ℝ) (t : ℝ)
    (hQ : ∀ i d, HasDerivAt (fun s => Q s i d) (vQ i d) t) :
    HasDerivAt (fun s => infoncePotential γ_d β (Q s))
      (∑ i : Fin N, ∑ d : Fin D,
        γ_d * (∑ j : Fin N, (infonceWeight β (Q t) i j + infonceWeight β (Q t) j i) * Q t j d) * vQ i d) t := by
  have hN_pos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero (NeZero.ne N))
  have hdot : ∀ i j : Fin N,
      HasDerivAt (fun s => dot (Q s i) (Q s j))
        (∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d)) t :=
    fun i j => HasDerivAt.fun_sum fun d _ => (hQ i d).mul (hQ j d)
  have hexp : ∀ i j : Fin N,
      HasDerivAt (fun s => Real.exp (β * dot (Q s i) (Q s j)))
        (Real.exp (β * dot (Q t i) (Q t j)) * (β * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d))) t :=
    fun i j => ((hdot i j).const_mul β).exp
  have hpart : ∀ i : Fin N,
      HasDerivAt (fun s => infoncePartition β (Q s) i)
        ((∑ j : Fin N, Real.exp (β * dot (Q t i) (Q t j)) *
          (β * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d))) / (N : ℝ)) t :=
    fun i => (HasDerivAt.fun_sum (u := Finset.univ) fun j _ => hexp i j).div_const (N : ℝ)
  have hlog : ∀ i : Fin N,
      HasDerivAt (fun s => Real.log (infoncePartition β (Q s) i))
        (β * ∑ j : Fin N, infonceWeight β (Q t) i j *
          ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d)) t := by
    intro i
    have h := (hpart i).log (infoncePartition_pos β (Q t) i).ne'
    convert h using 1
    unfold infoncePartition infonceWeight
    have hNne : (N : ℝ) ≠ 0 := hN_pos.ne'
    rw [div_div_div_cancel_right₀ hNne]
    unfold infonceSum
    rw [Finset.sum_div, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  have htot := (HasDerivAt.fun_sum (u := Finset.univ) fun i _ => hlog i).const_mul (γ_d / β)
  convert htot using 1
  symm
  calc (γ_d / β) * ∑ i : Fin N, β * ∑ j : Fin N, infonceWeight β (Q t) i j *
          ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d)
      = γ_d * ∑ i : Fin N, ∑ j : Fin N, infonceWeight β (Q t) i j *
          ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d) := by
            rw [← Finset.mul_sum]
            have hbc : (γ_d / β) * β = γ_d := div_mul_cancel₀ γ_d hβ
            rw [← mul_assoc, hbc]
    _ = γ_d * ((∑ i : Fin N, ∑ j : Fin N, ∑ d : Fin D, infonceWeight β (Q t) i j * Q t j d * vQ i d) +
               (∑ i : Fin N, ∑ j : Fin N, ∑ d : Fin D, infonceWeight β (Q t) i j * Q t i d * vQ j d)) := by
            congr 1
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Finset.mul_sum, ← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun d _ => by ring
    _ = γ_d * ((∑ i : Fin N, ∑ j : Fin N, ∑ d : Fin D, infonceWeight β (Q t) i j * Q t j d * vQ i d) +
               (∑ i : Fin N, ∑ j : Fin N, ∑ d : Fin D, infonceWeight β (Q t) j i * Q t j d * vQ i d)) := by
            congr 2
            rw [Finset.sum_comm]
    _ = ∑ i : Fin N, ∑ d : Fin D,
          γ_d * (∑ j : Fin N, (infonceWeight β (Q t) i j + infonceWeight β (Q t) j i) * Q t j d) * vQ i d := by
            rw [← Finset.sum_add_distrib, Finset.mul_sum]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [← Finset.sum_add_distrib]
            have hmerge :
                ∑ j : Fin N, ((∑ d : Fin D, infonceWeight β (Q t) i j * Q t j d * vQ i d) +
                              (∑ d : Fin D, infonceWeight β (Q t) j i * Q t j d * vQ i d)) =
                ∑ j : Fin N, ∑ d : Fin D,
                  (infonceWeight β (Q t) i j + infonceWeight β (Q t) j i) * Q t j d * vQ i d := by
              refine Finset.sum_congr rfl fun j _ => ?_
              rw [← Finset.sum_add_distrib]
              refine Finset.sum_congr rfl fun d _ => by ring
            rw [hmerge, Finset.sum_comm, Finset.mul_sum]
            refine Finset.sum_congr rfl fun d _ => ?_
            simp only [Finset.mul_sum, Finset.sum_mul]
            refine Finset.sum_congr rfl fun j _ => by ring

private lemma sum_comp_regular_quotient {N K m : ℕ} (f : Fin N → Fin K)
    (hf : ∀ k : Fin K, (Finset.univ.filter (fun i : Fin N => f i = k)).card = m)
    (g : Fin K → ℝ) :
    ∑ i : Fin N, g (f i) = (m : ℝ) * ∑ k : Fin K, g k := by
  have hpart : ∑ i : Fin N, g (f i) =
      ∑ k : Fin K, ∑ i ∈ Finset.univ.filter (fun i : Fin N => f i = k), g (f i) := by
    simpa using (Finset.sum_fiberwise_of_maps_to (s := Finset.univ) (t := Finset.univ)
      (g := f) (fun _ _ => Finset.mem_univ _) (fun i => g (f i))).symm
  rw [hpart, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hconst : ∑ i ∈ Finset.univ.filter (fun i : Fin N => f i = k), g (f i) =
      ∑ _i ∈ Finset.univ.filter (fun i : Fin N => f i = k), g k :=
    Finset.sum_congr rfl fun i hi => by rw [(Finset.mem_filter.mp hi).2]
  rw [hconst, Finset.sum_const, hf k, nsmul_eq_mul]

private lemma card_regular_quotient {N K m : ℕ} (f : Fin N → Fin K)
    (hf : ∀ k : Fin K, (Finset.univ.filter (fun i : Fin N => f i = k)).card = m) :
    N = m * K := by
  have h := Finset.card_eq_sum_card_fiberwise (s := Finset.univ) (t := Finset.univ)
    (f := f) (fun _ _ => Finset.mem_univ _)
  simp only [Finset.card_univ, Fintype.card_fin] at h
  have hsum : ∑ k : Fin K, (Finset.univ.filter (fun i : Fin N => f i = k)).card = K * m := by
    calc ∑ k : Fin K, (Finset.univ.filter (fun i : Fin N => f i = k)).card
        = ∑ _k : Fin K, m := Finset.sum_congr rfl fun k _ => hf k
      _ = K * m := by simp
  rw [h, hsum, mul_comm]

/-! ## Section 3: Headline Theorems (Registered 1-to-1 with `NodeMeta`) -/

/-- **THEOREM 1 — SIMULTANEOUS GLOBAL `O(D)` GAUGE INVARIANCE.**
For any orthogonal transformation `Oᵀ * O = 1`, rotating all sites `Q_i ↦ O Q_i` and conjugating
all gauge operators `R_a ↦ O R_a Oᵀ` preserves every edge alignment, the full log-sum-exp InfoNCE
potential, and the complete unified Free Coherence Capital `faithfulGaugeCapital` exactly. -/
theorem faithfulGaugeCapital_ortho_inv {N D M_op E : ℕ} (edges : Fin E → RelEdge N M_op)
    (r γ₁ γ₂ γ_d β : ℝ) (O : Matrix (Fin D) (Fin D) ℝ) (hO : Oᵀ * O = 1)
    (Q : Fin N → Fin D → ℝ) (R : Fin M_op → Matrix (Fin D) (Fin D) ℝ) (K : Fin E → ℝ) :
    (∀ e : Fin E, edgeAlign edges (fun i => O *ᵥ Q i) (fun a => O * R a * Oᵀ) e =
      edgeAlign edges Q R e) ∧
    (infoncePotential γ_d β (fun i => O *ᵥ Q i) = infoncePotential γ_d β Q) ∧
    (faithfulGaugeCapital edges r γ₁ γ₂ γ_d β (fun i => O *ᵥ Q i) (fun a => O * R a * Oᵀ) K =
      faithfulGaugeCapital edges r γ₁ γ₂ γ_d β Q R K) := by
  have hEdge : ∀ e : Fin E,
      edgeAlign edges (fun i => O *ᵥ Q i) (fun a => O * R a * Oᵀ) e = edgeAlign edges Q R e := by
    intro e
    unfold edgeAlign
    have hmul : (O * R (edges e).op * Oᵀ) *ᵥ (O *ᵥ Q (edges e).src) =
        O *ᵥ (R (edges e).op *ᵥ Q (edges e).src) := by
      rw [Matrix.mulVec_mulVec, Matrix.mul_assoc (O * R (edges e).op) Oᵀ O, hO, Matrix.mul_one,
        Matrix.mulVec_mulVec]
    rw [hmul, dot_ortho_inv O hO]
  have hInfo : infoncePotential γ_d β (fun i => O *ᵥ Q i) = infoncePotential γ_d β Q := by
    unfold infoncePotential infoncePartition infonceSum
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    congr 2
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [dot_ortho_inv O hO]
  have hDip : ∑ d : Fin D, (∑ i : Fin N, (O *ᵥ Q i) d) ^ 2 =
      ∑ d : Fin D, (∑ i : Fin N, Q i d) ^ 2 := by
    have hsumVec : (fun d => ∑ i : Fin N, (O *ᵥ Q i) d) = O *ᵥ (fun d => ∑ i : Fin N, Q i d) := by
      ext d
      simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]
      rw [Finset.sum_comm]
    have hsq_eq : ∀ u : Fin D → ℝ, ∑ d : Fin D, (u d) ^ 2 = dot u u := by
      intro u; unfold dot; refine Finset.sum_congr rfl fun d _ => sq (u d)
    calc ∑ d : Fin D, (∑ i : Fin N, (O *ᵥ Q i) d) ^ 2
        = dot (fun d => ∑ i : Fin N, (O *ᵥ Q i) d) (fun d => ∑ i : Fin N, (O *ᵥ Q i) d) := hsq_eq _
      _ = dot (O *ᵥ (fun d => ∑ i : Fin N, Q i d)) (O *ᵥ (fun d => ∑ i : Fin N, Q i d)) := by
            rw [hsumVec]
      _ = dot (fun d => ∑ i : Fin N, Q i d) (fun d => ∑ i : Fin N, Q i d) := dot_ortho_inv O hO _ _
      _ = ∑ d : Fin D, (∑ i : Fin N, Q i d) ^ 2 := (hsq_eq _).symm
  have hNem : ∑ i : Fin N, ∑ j : Fin N, (dot (O *ᵥ Q i) (O *ᵥ Q j)) ^ 2 =
      ∑ i : Fin N, ∑ j : Fin N, (dot (Q i) (Q j)) ^ 2 := by
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [dot_ortho_inv O hO]
  refine ⟨hEdge, hInfo, ?_⟩
  unfold faithfulGaugeCapital
  simp_rw [hEdge]
  rw [hDip, hNem, hInfo]

/-- **THEOREM 2 — EXACT `U(1)` SPECIALIZATION TO FOUNDATION'S `JointCoherenceAscent.freeCapital`.**
On any `BondGraph n m`, setting `D = 2`, `M_op = 1`, trivial gauge `R ≡ 1`, circle embedding
`Q i = ![cos (φ i), sin (φ i)]`, and `γ₁ = γ₂ = γ_d = 0` recovers `cos Δφ_e` on every edge and
reduces `faithfulGaugeCapital` identically to `JointCoherenceAscent.freeCapital`. -/
theorem faithfulGaugeCapital_u1_eq_freeCapital {n m : ℕ} (g : BondGraph n m) (r β : ℝ)
    (φ : Fin n → ℝ) (k : Fin m → ℝ) :
    let Q : Fin n → Fin 2 → ℝ := fun i => ![Real.cos (φ i), Real.sin (φ i)]
    let R : Fin 1 → Matrix (Fin 2) (Fin 2) ℝ := fun _ => 1
    (∀ e : Fin m, edgeAlign (bondRelEdges g) Q R e = Real.cos (bondDiff g φ e)) ∧
    faithfulGaugeCapital (bondRelEdges g) r 0 0 0 β Q R k = freeCapital g r φ k := by
  intro Q R
  have hAlign : ∀ e : Fin m, edgeAlign (bondRelEdges g) Q R e = Real.cos (bondDiff g φ e) := by
    intro e
    simp only [edgeAlign, bondRelEdges, R, Matrix.one_mulVec, dot, Q, Fin.sum_univ_two,
      Matrix.cons_val_zero, Matrix.cons_val_one, bondDiff, Real.cos_sub]
    ring
  refine ⟨hAlign, ?_⟩
  unfold faithfulGaugeCapital freeCapital infoncePotential
  simp_rw [hAlign]
  rw [Finset.sum_sub_distrib]
  ring

/-- **THEOREM 3 — NEMATIC / PARTICIPATION-RATIO DUALITY AND EXACT QUOTIENT-SHADOW BLINDNESS.**
Connects the bulk Nematic term in `faithfulGaugeCapital` to `SpectralLoheNystrom.participationRatio`
and proves why bulk second-moment / `PR(G)` penalties cannot prevent quotient-shadow collapse:
1. On any nonempty unit-sphere ensemble `Q`, `∑ i, ∑ j, ⟨Q_i, Q_j⟩² = ‖G(Q)‖_F² = N² / PR(G(Q))`.
2. For ANY regular `m`-to-1 quotient collapse `Q_sh = Q₀ ∘ f` (`0 < m`, `0 < K`, unit-sphere `Q₀`),
   `N = m * K`, `meanVec Q_sh = meanVec Q₀`, `nematicCov Q_sh = nematicCov Q₀`, and
   `participationRatio (gramMatrix Q_sh) = participationRatio (gramMatrix Q₀)` — so Dipole,
   Nematic, `PR(G)`, and Spectral Coherence Capital `C_p` are 100% blind to `m`-fold shadow folding!
3. Even at the single-pair level, quartic Nematic cannot distinguish collision (`v = u`) from
   antipodal opposition (`v = -u`), whereas Boltzmann InfoNCE separates them strictly for all `β > 0`. -/
theorem nematic_participationRatio_and_quotient_blindness
    {N K D m : ℕ} (hN : 0 < N) (hK : 0 < K) (hm : 0 < m)
    (Q : Fin N → Fin D → ℝ) (hQ : ∀ i : Fin N, normSq (Q i) = 1)
    (Q₀ : Fin K → Fin D → ℝ) (hQ₀ : ∀ k : Fin K, normSq (Q₀ k) = 1)
    (f : Fin N → Fin K)
    (hf : ∀ k : Fin K, (Finset.univ.filter (fun i : Fin N => f i = k)).card = m) :
    (∑ i : Fin N, ∑ j : Fin N, (dot (Q i) (Q j)) ^ 2 = frobSq (gramMatrix Q)) ∧
    (∑ i : Fin N, ∑ j : Fin N, (dot (Q i) (Q j)) ^ 2 =
      ((N : ℝ) ^ 2) / participationRatio (gramMatrix Q)) ∧
    (N = m * K) ∧
    (meanVec (Q₀ ∘ f) = meanVec Q₀) ∧
    (nematicCov (Q₀ ∘ f) = nematicCov Q₀) ∧
    (participationRatio (gramMatrix (Q₀ ∘ f)) = participationRatio (gramMatrix Q₀)) ∧
    (∀ u : Fin D → ℝ, normSq u = 1 →
      (dot u u) ^ 2 = (dot u (-u)) ^ 2 ∧
      ∀ β : ℝ, 0 < β → Real.exp (β * dot u (-u)) < Real.exp (β * dot u u)) := by
  have hFrobEq : ∑ i : Fin N, ∑ j : Fin N, (dot (Q i) (Q j)) ^ 2 = frobSq (gramMatrix Q) := by
    unfold frobSq gramMatrix
    simp only [Matrix.of_apply]
  have hPRb := unit_sphere_participationRatio_bounds hN Q hQ
  have hFrobPos : 0 < frobSq (gramMatrix Q) := hPRb.2.2.1
  have hPReq : participationRatio (gramMatrix Q) = ((N : ℝ) ^ 2) / frobSq (gramMatrix Q) :=
    hPRb.2.2.2.2.1
  have hNpos_r : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN2ne : (N : ℝ) ^ 2 ≠ 0 := pow_ne_zero 2 hNpos_r.ne'
  have hInvPR : ∑ i : Fin N, ∑ j : Fin N, (dot (Q i) (Q j)) ^ 2 =
      ((N : ℝ) ^ 2) / participationRatio (gramMatrix Q) := by
    rw [hFrobEq, hPReq, div_div_eq_mul_div, mul_div_cancel_left₀ _ hN2ne]
  have hcard : N = m * K := card_regular_quotient f hf
  have hm_ne : (m : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hm)
  have hMean : meanVec (Q₀ ∘ f) = meanVec Q₀ := by
    ext d
    unfold meanVec
    change (∑ i : Fin N, Q₀ (f i) d) / (N : ℝ) = (∑ k : Fin K, Q₀ k d) / (K : ℝ)
    rw [sum_comp_regular_quotient f hf (fun k => Q₀ k d), hcard, Nat.cast_mul,
      mul_div_mul_left _ _ hm_ne]
  have hCov : nematicCov (Q₀ ∘ f) = nematicCov Q₀ := by
    ext d₁ d₂
    unfold nematicCov
    change (∑ i : Fin N, Q₀ (f i) d₁ * Q₀ (f i) d₂) / (N : ℝ) =
      (∑ k : Fin K, Q₀ k d₁ * Q₀ k d₂) / (K : ℝ)
    rw [sum_comp_regular_quotient f hf (fun k => Q₀ k d₁ * Q₀ k d₂), hcard, Nat.cast_mul,
      mul_div_mul_left _ _ hm_ne]
  have hQsh_unit : ∀ i : Fin N, normSq ((Q₀ ∘ f) i) = 1 := fun i => hQ₀ (f i)
  have hPR_sh : participationRatio (gramMatrix (Q₀ ∘ f)) = participationRatio (gramMatrix Q₀) := by
    have h1 := (unit_sphere_participationRatio_bounds hN (Q₀ ∘ f) hQsh_unit).2.2.2.1
    have h2 := (unit_sphere_participationRatio_bounds hK Q₀ hQ₀).2.2.2.1
    rw [h1, h2, hCov]
  refine ⟨hFrobEq, hInvPR, hcard, hMean, hCov, hPR_sh, ?_⟩
  intro u hu
  have hneg : dot u (-u) = -dot u u := by
    simp only [dot, Pi.neg_apply, mul_neg, Finset.sum_neg_distrib]
  have hu' : dot u u = 1 := hu
  refine ⟨by rw [hneg, hu']; norm_num, ?_⟩
  intro β hβ
  rw [hneg, hu']
  exact Real.exp_lt_exp.mpr (by linarith)

/-- **THEOREM 4 — FULL LOG-SUM-EXP InfoNCE SHADOW GAP & EXACT LOGARITHMIC FACTOR ERASURE LAW.**
Upgrades Foundation from quadratic-truncated InfoNCE to full log-sum-exp InfoNCE.
Given any unit-sphere `c_max`-separated faithful crystal `Q_sep` and any `m`-fold colliding
quotient shadow `Q_sh` (`0 < m`, `0 < γ_d`, `0 < β`):
1. Exact per-site collision lower bound: `β + log m - log N ≤ log P_i(Q_sh; β)`.
2. Exact per-site separated upper bound: `log P_i(Q_sep; β) ≤ β + log(1 + (N-1) e^{β(c_max-1)}) - log N`.
3. Exact per-site quantitative logarithmic erasure penalty gap (`β` and `log N` cancel identically!):
   `(γ_d / β) (log m - log(1 + (N-1) e^{β(c_max-1)})) ≤ (γ_d / β) (log P_i(Q_sh) - log P_i(Q_sep))`.
4. Global quantitative erasure gap: `N (γ_d / β) (log m - log(1 + (N-1) e^{β(c_max-1)})) ≤ V(Q_sh) - V(Q_sep)`.
5. Strict dominance: whenever `(N - 1) e^{β(c_max - 1)} < m - 1`, `V_InfoNCE(Q_sep) < V_InfoNCE(Q_sh)`.
6. Exact composite factor log-additivity: for all positive `q₁, q₂ : ℕ`,
   `(γ_d / β) log(q₁ * q₂) = (γ_d / β) log q₁ + (γ_d / β) log q₂`. -/
theorem infonce_shadow_gap_and_log_factor_erasure_law
    {N D : ℕ} [NeZero N] {γ_d β c_max : ℝ} (hγd : 0 < γ_d) (hβ : 0 < β)
    (m : ℕ) (hm : 0 < m)
    (Q_sep Q_sh : Fin N → Fin D → ℝ)
    (hunit : ∀ i : Fin N, normSq (Q_sep i) = 1)
    (hsep : ∀ i j : Fin N, j ≠ i → dot (Q_sep i) (Q_sep j) ≤ c_max)
    (hsh : ∀ i : Fin N, ∃ S : Finset (Fin N), m ≤ S.card ∧ ∀ j ∈ S, dot (Q_sh i) (Q_sh j) = 1) :
    (∀ i : Fin N, β + Real.log (m : ℝ) - Real.log (N : ℝ) ≤ Real.log (infoncePartition β Q_sh i)) ∧
    (∀ i : Fin N, Real.log (infoncePartition β Q_sep i) ≤
      β + Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1))) - Real.log (N : ℝ)) ∧
    (∀ i : Fin N, (γ_d / β) * (Real.log (m : ℝ) -
        Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)))) ≤
      (γ_d / β) * Real.log (infoncePartition β Q_sh i) -
      (γ_d / β) * Real.log (infoncePartition β Q_sep i)) ∧
    ((N : ℝ) * (γ_d / β) * (Real.log (m : ℝ) -
        Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)))) ≤
      infoncePotential γ_d β Q_sh - infoncePotential γ_d β Q_sep) ∧
    (((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)) < (m : ℝ) - 1 →
      infoncePotential γ_d β Q_sep < infoncePotential γ_d β Q_sh) ∧
    (∀ q₁ q₂ : ℕ, 0 < q₁ → 0 < q₂ →
      (γ_d / β) * Real.log ((q₁ * q₂ : ℕ) : ℝ) =
        (γ_d / β) * Real.log (q₁ : ℝ) + (γ_d / β) * Real.log (q₂ : ℝ)) := by
  have hN_pos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero (NeZero.ne N))
  have hm_pos : (0 : ℝ) < (m : ℝ) := Nat.cast_pos.mpr hm
  have hγβ_pos : 0 < γ_d / β := div_pos hγd hβ
  have h1 : ∀ i : Fin N, β + Real.log (m : ℝ) - Real.log (N : ℝ) ≤
      Real.log (infoncePartition β Q_sh i) := by
    intro i
    obtain ⟨S, hcard, hS⟩ := hsh i
    have hlo := infonce_site_collision_lower_bound β Q_sh i S hS
    have hm_le : (m : ℝ) * Real.exp β ≤ infonceSum β Q_sh i := by
      have hmc : (m : ℝ) ≤ (S.card : ℝ) := Nat.cast_le.mpr hcard
      exact (mul_le_mul_of_nonneg_right hmc (Real.exp_pos β).le).trans hlo
    have hdiv : ((m : ℝ) * Real.exp β) / (N : ℝ) ≤ infoncePartition β Q_sh i :=
      div_le_div_of_nonneg_right hm_le hN_pos.le
    have hpos_lhs : 0 < ((m : ℝ) * Real.exp β) / (N : ℝ) :=
      div_pos (mul_pos hm_pos (Real.exp_pos β)) hN_pos
    have hlog := Real.log_le_log hpos_lhs hdiv
    rw [Real.log_div (mul_pos hm_pos (Real.exp_pos β)).ne' hN_pos.ne',
      Real.log_mul hm_pos.ne' (Real.exp_pos β).ne', Real.log_exp] at hlog
    linarith
  have h2 : ∀ i : Fin N, Real.log (infoncePartition β Q_sep i) ≤
      β + Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1))) - Real.log (N : ℝ) := by
    intro i
    have hup := infonce_site_separated_upper_bound hβ Q_sep i (hunit i) (hsep i)
    have hfac : Real.exp β + ((N - 1 : ℕ) : ℝ) * Real.exp (β * c_max) =
        Real.exp β * (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1))) := by
      have hexp : Real.exp (β * c_max) = Real.exp β * Real.exp (β * (c_max - 1)) := by
        rw [← Real.exp_add]; congr 1; ring
      rw [hexp]; ring
    rw [hfac] at hup
    have hdiv : infoncePartition β Q_sep i ≤
        (Real.exp β * (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)))) / (N : ℝ) :=
      div_le_div_of_nonneg_right hup hN_pos.le
    have hbr_pos : 0 < 1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)) := by positivity
    have hlog := Real.log_le_log (infoncePartition_pos β Q_sep i) hdiv
    rw [Real.log_div (mul_pos (Real.exp_pos β) hbr_pos).ne' hN_pos.ne',
      Real.log_mul (Real.exp_pos β).ne' hbr_pos.ne', Real.log_exp] at hlog
    exact hlog
  have h3 : ∀ i : Fin N, (γ_d / β) * (Real.log (m : ℝ) -
        Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)))) ≤
      (γ_d / β) * Real.log (infoncePartition β Q_sh i) -
      (γ_d / β) * Real.log (infoncePartition β Q_sep i) := by
    intro i
    have hdiff : Real.log (m : ℝ) - Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1))) ≤
        Real.log (infoncePartition β Q_sh i) - Real.log (infoncePartition β Q_sep i) := by
      linarith [h1 i, h2 i]
    have hmul := mul_le_mul_of_nonneg_left hdiff hγβ_pos.le
    linarith
  have h4 : (N : ℝ) * (γ_d / β) * (Real.log (m : ℝ) -
        Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)))) ≤
      infoncePotential γ_d β Q_sh - infoncePotential γ_d β Q_sep := by
    have hsum := Finset.sum_le_sum (s := Finset.univ) fun i _ => h3 i
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      Finset.sum_sub_distrib, ← Finset.mul_sum] at hsum
    unfold infoncePotential
    linarith
  have h5 : ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)) < (m : ℝ) - 1 →
      infoncePotential γ_d β Q_sep < infoncePotential γ_d β Q_sh := by
    intro hgap
    have hbr_pos : 0 < 1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)) := by positivity
    have hbr_lt : 1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)) < (m : ℝ) := by linarith
    have hlog_pos : 0 < Real.log (m : ℝ) -
        Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1))) :=
      sub_pos.mpr (Real.log_lt_log hbr_pos hbr_lt)
    have hpos_gap : 0 < (N : ℝ) * (γ_d / β) * (Real.log (m : ℝ) -
        Real.log (1 + ((N - 1 : ℕ) : ℝ) * Real.exp (β * (c_max - 1)))) :=
      mul_pos (mul_pos hN_pos hγβ_pos) hlog_pos
    linarith
  have h6 : ∀ q₁ q₂ : ℕ, 0 < q₁ → 0 < q₂ →
      (γ_d / β) * Real.log ((q₁ * q₂ : ℕ) : ℝ) =
        (γ_d / β) * Real.log (q₁ : ℝ) + (γ_d / β) * Real.log (q₂ : ℝ) := by
    intro q₁ q₂ hq₁ hq₂
    have h1ne : (q₁ : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hq₁)
    have h2ne : (q₂ : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hq₂)
    rw [Nat.cast_mul, Real.log_mul h1ne h2ne, mul_add]
  exact ⟨h1, h2, h3, h4, h5, h6⟩

/-- **THEOREM 5 — POINTWISE UNIFIED 3-SECTOR + FULL InfoNCE FREE COHERENCE CAPITAL ASCENT.**
Along smooth curves of unit-sphere sites `Q(t)`, gauge operators `R(t)`, and positive Foundation CLR
bonds `K(t)` driven by the coupled Space + Gauge + CLR + InfoNCE flow, the time derivative of
`faithfulGaugeCapital` equals the exact non-negative sum of squares across all three living sectors. -/
theorem faithful_gauge_clr_ascent_pointwise {N D M_op E : ℕ} [NeZero N]
    (edges : Fin E → RelEdge N M_op)
    (r η_R η_K γ₁ γ₂ γ_d β : ℝ)
    (hr : 0 < r) (hηR : 0 ≤ η_R) (hηK : 0 ≤ η_K) (hβ : β ≠ 0)
    (Q : ℝ → Fin N → Fin D → ℝ)
    (R : ℝ → Fin M_op → Matrix (Fin D) (Fin D) ℝ)
    (K : ℝ → Fin E → ℝ) (t : ℝ)
    (hunit : ∀ i, normSq (Q t i) = 1)
    (hKpos : ∀ e, 0 < K t e)
    (hQ : ∀ i d, HasDerivAt (fun s => Q s i d)
      (tangProj (Q t i) (siteGradFaithful edges γ₁ γ₂ γ_d β (Q t) (R t) (K t) i) d) t)
    (hR : ∀ a i j, HasDerivAt (fun s => R s a i j)
      (((η_R • gaugeSkew (opCrossCov edges (Q t) (K t) a) (R t a)) * R t a) i j) t)
    (hK : ∀ e, HasDerivAt (fun s => K s e)
      (clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e)) t) :
    let vQ := fun i => tangProj (Q t i) (siteGradFaithful edges γ₁ γ₂ γ_d β (Q t) (R t) (K t) i)
    let Ω := fun a => gaugeSkew (opCrossCov edges (Q t) (K t) a) (R t a)
    let Fdot :=
      (∑ i : Fin N, normSq (vQ i)) +
      (∑ a : Fin M_op, η_R * frobSq (Ω a)) +
      (∑ e : Fin E, clrMobility η_K (K t e) * (clrCostSlope r (K t e) - edgeAlign edges (Q t) (R t) e) ^ 2)
    HasDerivAt (fun s => faithfulGaugeCapital edges r γ₁ γ₂ γ_d β (Q s) (R s) (K s)) Fdot t ∧
    0 ≤ Fdot := by
  intro vQ Ω Fdot
  have hAlign : HasDerivAt (fun s => ∑ e : Fin E, K s e * edgeAlign edges (Q s) (R s) e)
      (∑ e : Fin E,
        (clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e) * edgeAlign edges (Q t) (R t) e +
         K t e * ∑ d : Fin D, ∑ l : Fin D,
           (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
            Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l +
            Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l))) t := by
    refine HasDerivAt.fun_sum fun e _ => ?_
    have hc : HasDerivAt (fun s => edgeAlign edges (Q s) (R s) e)
        (∑ d : Fin D, ∑ l : Fin D,
          (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
           Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l +
           Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l)) t := by
      have hterm : ∀ d l : Fin D,
          HasDerivAt (fun s => Q s (edges e).dst d * R s (edges e).op d l * Q s (edges e).src l)
            (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
             Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l +
             Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l) t := by
        intro d l
        have h12 := (hQ (edges e).dst d).mul (hR (edges e).op d l)
        have h123 := h12.mul (hQ (edges e).src l)
        convert h123 using 1
        simp only [Pi.mul_apply, vQ, Ω]
        ring
      have hsum_dl := HasDerivAt.fun_sum (u := Finset.univ) fun d _ =>
        HasDerivAt.fun_sum (u := Finset.univ) fun l _ => hterm d l
      convert hsum_dl using 1
      ext s
      simp only [edgeAlign, dot, Matrix.mulVec, dotProduct, Finset.mul_sum]
      refine Finset.sum_congr rfl fun d _ => Finset.sum_congr rfl fun l _ => by ring
    exact (hK e).mul hc

  have hMaint : HasDerivAt (fun s => ∑ e : Fin E, clrCost r (K s e))
      (∑ e : Fin E, clrCostSlope r (K t e) * clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e)) t :=
    HasDerivAt.fun_sum fun e _ => by
      simpa [Function.comp_def] using (clrCost_hasDerivAt r (K t e) (hKpos e)).comp t (hK e)

  have hDip : HasDerivAt (fun s => (γ₁ / 2) * ∑ d : Fin D, (∑ i : Fin N, Q s i d) ^ 2)
      (∑ i : Fin N, ∑ d : Fin D, γ₁ * (∑ j : Fin N, Q t j d) * vQ i d) t := by
    have hsum_d : ∀ d : Fin D,
        HasDerivAt (fun s => ∑ i : Fin N, Q s i d) (∑ i : Fin N, vQ i d) t :=
      fun d => HasDerivAt.fun_sum fun i _ => hQ i d
    have hsq : ∀ d : Fin D,
        HasDerivAt (fun s => (∑ i : Fin N, Q s i d) ^ 2)
          (2 * (∑ j : Fin N, Q t j d) * (∑ i : Fin N, vQ i d)) t := by
      intro d
      convert (hsum_d d).pow 2 using 1
      ring
    have htot := (HasDerivAt.fun_sum (u := Finset.univ) fun d _ => hsq d).const_mul (γ₁ / 2)
    convert htot using 1
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_congr rfl fun d _ => ?_
    simp only [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

  have hNem : HasDerivAt (fun s => (γ₂ / 4) * ∑ i : Fin N, ∑ j : Fin N, (dot (Q s i) (Q s j)) ^ 2)
      (∑ i : Fin N, ∑ d : Fin D, γ₂ * (∑ j : Fin N, dot (Q t i) (Q t j) * Q t j d) * vQ i d) t := by
    have hdot : ∀ i j : Fin N,
        HasDerivAt (fun s => dot (Q s i) (Q s j))
          (∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d)) t :=
      fun i j => HasDerivAt.fun_sum fun d _ => (hQ i d).mul (hQ j d)
    have hsq : ∀ i j : Fin N,
        HasDerivAt (fun s => (dot (Q s i) (Q s j)) ^ 2)
          (2 * dot (Q t i) (Q t j) * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d)) t := by
      intro i j
      convert (hdot i j).pow 2 using 1
      ring
    have htot := (HasDerivAt.fun_sum (u := Finset.univ) fun i _ =>
      HasDerivAt.fun_sum (u := Finset.univ) fun j _ => hsq i j).const_mul (γ₂ / 4)
    convert htot using 1
    symm
    have hsym :
        ∑ i : Fin N, ∑ j : Fin N,
          dot (Q t i) (Q t j) * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d) =
        2 * ∑ i : Fin N, ∑ d : Fin D, (∑ j : Fin N, dot (Q t i) (Q t j) * Q t j d) * vQ i d := by
      have hsplit :
          ∑ i : Fin N, ∑ j : Fin N,
            dot (Q t i) (Q t j) * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d) =
          (∑ i : Fin N, ∑ j : Fin N, ∑ d : Fin D, dot (Q t i) (Q t j) * vQ i d * Q t j d) +
          (∑ i : Fin N, ∑ j : Fin N, ∑ d : Fin D, dot (Q t i) (Q t j) * Q t i d * vQ j d) := by
        simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
          Finset.sum_congr rfl fun d _ => by ring
      have h2nd :
          ∑ i : Fin N, ∑ j : Fin N, ∑ d : Fin D, dot (Q t i) (Q t j) * Q t i d * vQ j d =
          ∑ i : Fin N, ∑ j : Fin N, ∑ d : Fin D, dot (Q t i) (Q t j) * vQ i d * Q t j d := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
          Finset.sum_congr rfl fun d _ => by rw [dot_comm (Q t j) (Q t i)]; ring
      rw [hsplit, h2nd, ← two_mul]
      congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun d _ => ?_
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun j _ => by ring
    calc (γ₂ / 4) * ∑ i : Fin N, ∑ j : Fin N,
            2 * dot (Q t i) (Q t j) * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d)
        = (γ₂ / 2) * ∑ i : Fin N, ∑ j : Fin N,
            dot (Q t i) (Q t j) * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d) := by
            have h2 : ∑ i : Fin N, ∑ j : Fin N,
                2 * dot (Q t i) (Q t j) * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d) =
              2 * ∑ i : Fin N, ∑ j : Fin N,
                dot (Q t i) (Q t j) * ∑ d : Fin D, (vQ i d * Q t j d + Q t i d * vQ j d) := by
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun i _ => ?_
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun j _ => by ring
            rw [h2]; ring
      _ = (γ₂ / 2) * (2 * ∑ i : Fin N, ∑ d : Fin D,
            (∑ j : Fin N, dot (Q t i) (Q t j) * Q t j d) * vQ i d) := by rw [hsym]
      _ = ∑ i : Fin N, ∑ d : Fin D, γ₂ * (∑ j : Fin N, dot (Q t i) (Q t j) * Q t j d) * vQ i d := by
            have hcancel : (γ₂ / 2) * (2 * ∑ i : Fin N, ∑ d : Fin D,
                (∑ j : Fin N, dot (Q t i) (Q t j) * Q t j d) * vQ i d) =
              γ₂ * ∑ i : Fin N, ∑ d : Fin D,
                (∑ j : Fin N, dot (Q t i) (Q t j) * Q t j d) * vQ i d := by ring
            rw [hcancel]
            simp only [Finset.mul_sum, Finset.sum_mul]
            refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun d _ =>
              Finset.sum_congr rfl fun j _ => by ring

  have hInfo := infoncePotential_hasDerivAt γ_d β hβ Q vQ t hQ

  have hEdgeDiff : HasDerivAt
      (fun s => ∑ e : Fin E, (K s e * edgeAlign edges (Q s) (R s) e - clrCost r (K s e)))
      ((∑ e : Fin E,
        (clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e) * edgeAlign edges (Q t) (R t) e +
         K t e * ∑ d : Fin D, ∑ l : Fin D,
           (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
            Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l +
            Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l))) -
       (∑ e : Fin E, clrCostSlope r (K t e) * clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e))) t := by
    have hsub := hAlign.sub hMaint
    convert hsub using 1
    ext s
    simp only [Pi.sub_apply, Finset.sum_sub_distrib]

  have hF := ((hEdgeDiff.sub hDip).sub hNem).sub hInfo

  have hSite_part :
      (∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
         (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
          Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l)) -
      (∑ i : Fin N, ∑ d : Fin D, γ₁ * (∑ j : Fin N, Q t j d) * vQ i d) -
      (∑ i : Fin N, ∑ d : Fin D, γ₂ * (∑ j : Fin N, dot (Q t i) (Q t j) * Q t j d) * vQ i d) -
      (∑ i : Fin N, ∑ d : Fin D,
        γ_d * (∑ j : Fin N, (infonceWeight β (Q t) i j + infonceWeight β (Q t) j i) * Q t j d) * vQ i d) =
      ∑ i : Fin N, normSq (vQ i) := by
    have hdst :
        ∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
          vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l =
        ∑ i : Fin N, ∑ d : Fin D,
          (∑ e : Fin E, if (edges e).dst = i then K t e * (R t (edges e).op *ᵥ Q t (edges e).src) d else 0) * vQ i d := by
      have h1 : ∀ e : Fin E,
          K t e * ∑ d : Fin D, ∑ l : Fin D, vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l =
          ∑ i : Fin N, ∑ d : Fin D,
            (if (edges e).dst = i then K t e * (R t (edges e).op *ᵥ Q t (edges e).src) d else 0) * vQ i d := by
        intro e
        have hite :
            ∑ i : Fin N, ∑ d : Fin D,
              (if (edges e).dst = i then K t e * (R t (edges e).op *ᵥ Q t (edges e).src) d else 0) * vQ i d =
            ∑ d : Fin D, K t e * (R t (edges e).op *ᵥ Q t (edges e).src) d * vQ (edges e).dst d := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun d _ => ?_
          simp only [ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
        rw [hite]
        simp only [Matrix.mulVec, dotProduct, Finset.mul_sum, Finset.sum_mul]
        refine Finset.sum_congr rfl fun d _ => Finset.sum_congr rfl fun l _ => by ring
      simp_rw [h1]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun d _ => by rw [Finset.sum_mul]
    have hsrc :
        ∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
          Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l =
        ∑ i : Fin N, ∑ d : Fin D,
          (∑ e : Fin E, if (edges e).src = i then K t e * ((R t (edges e).op)ᵀ *ᵥ Q t (edges e).dst) d else 0) * vQ i d := by
      have h1 : ∀ e : Fin E,
          K t e * ∑ d : Fin D, ∑ l : Fin D, Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l =
          ∑ i : Fin N, ∑ l : Fin D,
            (if (edges e).src = i then K t e * ((R t (edges e).op)ᵀ *ᵥ Q t (edges e).dst) l else 0) * vQ i l := by
        intro e
        have hite :
            ∑ i : Fin N, ∑ l : Fin D,
              (if (edges e).src = i then K t e * ((R t (edges e).op)ᵀ *ᵥ Q t (edges e).dst) l else 0) * vQ i l =
            ∑ l : Fin D, K t e * ((R t (edges e).op)ᵀ *ᵥ Q t (edges e).dst) l * vQ (edges e).src l := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun l _ => ?_
          simp only [ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
        rw [hite, Finset.sum_comm]
        simp only [Matrix.mulVec, dotProduct, Matrix.transpose_apply, Finset.mul_sum, Finset.sum_mul]
        refine Finset.sum_congr rfl fun l _ => Finset.sum_congr rfl fun d _ => by ring
      simp_rw [h1]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun d _ => by rw [Finset.sum_mul]
    have hsplit :
        ∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
          (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
           Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l) =
        (∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
          vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l) +
        (∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
          Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l) := by
      simp only [Finset.sum_add_distrib, mul_add]
    rw [hsplit, hdst, hsrc]
    calc _ = ∑ i : Fin N, dot (siteGradFaithful edges γ₁ γ₂ γ_d β (Q t) (R t) (K t) i) (vQ i) := by
            simp only [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
            refine Finset.sum_congr rfl fun i _ => ?_
            simp only [dot, siteGradFaithful]
            refine Finset.sum_congr rfl fun d _ => by ring
      _ = ∑ i : Fin N, normSq (vQ i) :=
            Finset.sum_congr rfl fun i _ =>
              dot_eq_normSq_tangProj (Q t i) (siteGradFaithful edges γ₁ γ₂ γ_d β (Q t) (R t) (K t) i) (hunit i)

  have hGauge_part :
      ∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
        Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l =
      ∑ a : Fin M_op, η_R * frobSq (Ω a) := by
    have hgroup :
        ∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
          Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l =
        ∑ a : Fin M_op, ∑ d : Fin D, ∑ l : Fin D,
          (((η_R • Ω a) * R t a) d l) * opCrossCov edges (Q t) (K t) a d l := by
      have h1 : ∀ e : Fin E,
          K t e * ∑ d : Fin D, ∑ l : Fin D,
            Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l =
          ∑ a : Fin M_op, ∑ d : Fin D, ∑ l : Fin D,
            (((η_R • Ω a) * R t a) d l) *
              (if (edges e).op = a then K t e * Q t (edges e).dst d * Q t (edges e).src l else 0) := by
        intro e
        have hite :
            ∑ a : Fin M_op, ∑ d : Fin D, ∑ l : Fin D,
              (((η_R • Ω a) * R t a) d l) *
                (if (edges e).op = a then K t e * Q t (edges e).dst d * Q t (edges e).src l else 0) =
            ∑ d : Fin D, ∑ l : Fin D,
              (((η_R • Ω (edges e).op) * R t (edges e).op) d l) *
                (K t e * Q t (edges e).dst d * Q t (edges e).src l) := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun d _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun l _ => ?_
          simp only [mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
        rw [hite]
        simp only [Finset.mul_sum]
        refine Finset.sum_congr rfl fun d _ => Finset.sum_congr rfl fun l _ => by ring
      simp_rw [h1]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun d _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun l _ => ?_
      simp only [opCrossCov, Matrix.of_apply, Finset.mul_sum]
    rw [hgroup]
    refine Finset.sum_congr rfl fun a _ => ?_
    have hgt := gauge_trace_ascent (fun s => R s a) (opCrossCov edges (Q t) (K t) a) η_R t (hR a)
    have hdir : HasDerivAt (fun s => ∑ i : Fin D, ∑ j : Fin D, R s a i j * opCrossCov edges (Q t) (K t) a i j)
        (∑ i : Fin D, ∑ j : Fin D, (((η_R • Ω a) * R t a) i j) * opCrossCov edges (Q t) (K t) a i j) t :=
      HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun j _ => (hR a i j).mul_const _
    exact hdir.unique hgt

  have hCLR_part :
      (∑ e : Fin E, clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e) * edgeAlign edges (Q t) (R t) e) -
      (∑ e : Fin E, clrCostSlope r (K t e) * clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e)) =
      ∑ e : Fin E, clrMobility η_K (K t e) * (clrCostSlope r (K t e) - edgeAlign edges (Q t) (R t) e) ^ 2 := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [clrDrift_eq_mobility_form η_K r (edgeAlign edges (Q t) (R t) e) (K t e) (hKpos e) hr.ne']
    ring

  have htotal_eq :
      ((∑ e : Fin E,
        (clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e) * edgeAlign edges (Q t) (R t) e +
         K t e * ∑ d : Fin D, ∑ l : Fin D,
           (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
            Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l +
            Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l))) -
       (∑ e : Fin E, clrCostSlope r (K t e) * clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e))) -
      (∑ i : Fin N, ∑ d : Fin D, γ₁ * (∑ j : Fin N, Q t j d) * vQ i d) -
      (∑ i : Fin N, ∑ d : Fin D, γ₂ * (∑ j : Fin N, dot (Q t i) (Q t j) * Q t j d) * vQ i d) -
      (∑ i : Fin N, ∑ d : Fin D,
        γ_d * (∑ j : Fin N, (infonceWeight β (Q t) i j + infonceWeight β (Q t) j i) * Q t j d) * vQ i d) =
      Fdot := by
    have hsplit3 :
        ∑ e : Fin E,
          (clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e) * edgeAlign edges (Q t) (R t) e +
           K t e * ∑ d : Fin D, ∑ l : Fin D,
             (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
              Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l +
              Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l)) =
        (∑ e : Fin E, clrDrift η_K r (edgeAlign edges (Q t) (R t) e) (K t e) * edgeAlign edges (Q t) (R t) e) +
        (∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
          (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
           Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l)) +
        (∑ e : Fin E, K t e * ∑ d : Fin D, ∑ l : Fin D,
          Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l) := by
      simp only [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun e _ => ?_
      have hinner :
          ∑ d : Fin D, ∑ l : Fin D,
            (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
             Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l +
             Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l) =
          (∑ d : Fin D, ∑ l : Fin D,
            (vQ (edges e).dst d * R t (edges e).op d l * Q t (edges e).src l +
             Q t (edges e).dst d * R t (edges e).op d l * vQ (edges e).src l)) +
          (∑ d : Fin D, ∑ l : Fin D,
            Q t (edges e).dst d * (((η_R • Ω (edges e).op) * R t (edges e).op) d l) * Q t (edges e).src l) := by
        simp only [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun d _ => Finset.sum_congr rfl fun l _ => by ring
      rw [hinner]; ring
    rw [hsplit3]
    linarith [hSite_part, hGauge_part, hCLR_part]

  rw [htotal_eq] at hF
  refine ⟨hF, ?_⟩
  apply add_nonneg
  · apply add_nonneg
    · exact Finset.sum_nonneg fun i _ => normSq_nonneg_local (vQ i)
    · exact Finset.sum_nonneg fun a _ => mul_nonneg hηR (frobSq_nonneg_local (Ω a))
  · exact Finset.sum_nonneg fun e _ =>
      mul_nonneg (clrMobility_nonneg η_K (K t e) hηK (hKpos e)) (sq_nonneg _)

/-- **THEOREM 6 — INTERVAL POSITIVITY INVARIANCE & MONOTONE ASCENT ON `[0, T]` (POSITIVITY DISCHARGED).**
Combines Cauchy–Schwarz (`|edgeAlign| ≤ 1` for unit-sphere `Q` and orthogonal `R`) with
`JointCoherenceAscent.clr_coupling_pos` to discharge `K t e > 0` automatically across `[0, T]` from
positive initial couplings `K 0 e > 0`, yielding both the exponential lower barrier and exact
monotonicity `MonotoneOn` of `faithfulGaugeCapital` on `[0, T]`. -/
theorem faithful_gauge_clr_ascent_on_interval {N D M_op E : ℕ} [NeZero N]
    (edges : Fin E → RelEdge N M_op)
    (r η_R η_K γ₁ γ₂ γ_d β T : ℝ)
    (hr : 0 < r) (hηR : 0 ≤ η_R) (hηK : 0 ≤ η_K) (hβ : β ≠ 0)
    (Q : ℝ → Fin N → Fin D → ℝ)
    (R : ℝ → Fin M_op → Matrix (Fin D) (Fin D) ℝ)
    (K : ℝ → Fin E → ℝ)
    (h0 : ∀ e, 0 < K 0 e)
    (hunit : ∀ s ∈ Set.Icc 0 T, ∀ i, normSq (Q s i) = 1)
    (horth : ∀ s ∈ Set.Icc 0 T, ∀ a, (R s a)ᵀ * R s a = 1)
    (hQ : ∀ s ∈ Set.Icc 0 T, ∀ i d, HasDerivAt (fun s' => Q s' i d)
      (tangProj (Q s i) (siteGradFaithful edges γ₁ γ₂ γ_d β (Q s) (R s) (K s) i) d) s)
    (hR : ∀ s ∈ Set.Icc 0 T, ∀ a i j, HasDerivAt (fun s' => R s' a i j)
      (((η_R • gaugeSkew (opCrossCov edges (Q s) (K s) a) (R s a)) * R s a) i j) s)
    (hK : ∀ s ∈ Set.Icc 0 T, ∀ e, HasDerivAt (fun s' => K s' e)
      (clrDrift η_K r (edgeAlign edges (Q s) (R s) e) (K s e)) s) :
    (∀ t ∈ Set.Icc 0 T, ∀ e,
      0 < K t e ∧ K 0 e * Real.exp (-(η_K * (1 + 2 / r)) * t) ≤ K t e) ∧
    MonotoneOn (fun s => faithfulGaugeCapital edges r γ₁ γ₂ γ_d β (Q s) (R s) (K s))
      (Set.Icc 0 T) := by
  have hpos_full : ∀ t ∈ Set.Icc 0 T, ∀ e,
      0 < K t e ∧ K 0 e * Real.exp (-(η_K * (1 + 2 / r)) * t) ≤ K t e := fun t ht e =>
    clr_coupling_pos η_K r T hηK
      (fun s => edgeAlign edges (Q s) (R s) e) (fun s => K s e)
      (fun s hs => abs_edgeAlign_le_one edges (Q s) (R s) (hunit s hs) (horth s hs) e)
      (fun s hs => hK s hs e) (h0 e) t ht
  refine ⟨hpos_full, ?_⟩
  have hasc := fun t (ht : t ∈ Set.Icc 0 T) =>
    faithful_gauge_clr_ascent_pointwise edges r η_R η_K γ₁ γ₂ γ_d β hr hηR hηK hβ Q R K t
      (hunit t ht) (fun e => (hpos_full t ht e).1) (hQ t ht) (hR t ht) (hK t ht)
  refine monotoneOn_of_deriv_nonneg (convex_Icc 0 T)
    (fun x hx => (hasc x hx).1.continuousAt.continuousWithinAt) ?_ ?_
  · rw [interior_Icc]
    exact fun x hx => (hasc x (Set.Ioo_subset_Icc_self hx)).1.differentiableAt.differentiableWithinAt
  · rw [interior_Icc]
    intro x hx
    rw [(hasc x (Set.Ioo_subset_Icc_self hx)).1.deriv]
    exact (hasc x (Set.Ioo_subset_Icc_self hx)).2

/-- **THEOREM 7 — GAUGE-TWISTED BETRAYAL CAUTERIZATION & UNIQUE RESTING BOND THRESHOLD.**
Lifts Foundation's `4/r` critical death line (`SettledLattice`) directly onto gauge-twisted edges:
if an edge's alignment falls at or below `4/r`, its instantaneous CLR drift is strictly negative at
every positive coupling `k > 0`; and a unique positive resting bond exists if and only if
`4/r < edgeAlign`. -/
theorem faithful_betrayal_cauterization_and_resting_threshold {N D M_op E : ℕ}
    (edges : Fin E → RelEdge N M_op) (Q : Fin N → Fin D → ℝ)
    (R : Fin M_op → Matrix (Fin D) (Fin D) ℝ) (e : Fin E)
    {η r : ℝ} (hη : 0 < η) (hr : 0 < r) :
    (edgeAlign edges Q R e ≤ 4 / r → ∀ k : ℝ, 0 < k →
      clrDrift η r (edgeAlign edges Q R e) k < 0) ∧
    ((∃! k : ℝ, 0 < k ∧ clrDrift η r (edgeAlign edges Q R e) k = 0) ↔
      4 / r < edgeAlign edges Q R e) :=
  ⟨fun hc _ hk => clrDrift_neg_of_le_four_div hη hr hc hk, clr_resting_existsUnique_iff hη hr⟩

/-- **THEOREM 8 — NON-ABELIAN 3D SYMMETRY COLLAPSE (`A_4`, `S_4`) & CONSTRUCTIVE `SO(3)` WITNESSES.**
Proves that any commuting representation (including planar `SO(2)`) collapses the 3D tetrahedron
group `A_4` (`b = 1`) and 3D cube group `S_4` (`g₁ g₂ = 1`), and provides explicit constructive
non-commuting `SO(3)` generators (`Ra3, Rb3` for `A_4`; `Rx3, Ry3` for `S_4`) satisfying exact
orthogonality, unit determinant, and group presentations. -/
theorem nonabelian_a4_s4_collapse_and_so3_witness :
    (∀ {G : Type*} [Group G] (a b : G),
      a ^ 3 = 1 → b ^ 2 = 1 → (a * b) ^ 3 = 1 → a * b = b * a → b = 1) ∧
    (∀ {G : Type*} [Group G] (g₁ g₂ : G),
      g₁ ^ 4 = 1 → g₂ ^ 4 = 1 → (g₁ * g₂) ^ 3 = 1 → g₁ * g₂ = g₂ * g₁ → g₁ * g₂ = 1) ∧
    (Ra3ᵀ * Ra3 = 1 ∧ Ra3.det = 1 ∧ Rb3ᵀ * Rb3 = 1 ∧ Rb3.det = 1 ∧
      Ra3 ^ 3 = 1 ∧ Rb3 ^ 2 = 1 ∧ (Ra3 * Rb3) ^ 3 = 1 ∧ Ra3 * Rb3 ≠ Rb3 * Ra3) ∧
    (Rx3ᵀ * Rx3 = 1 ∧ Rx3.det = 1 ∧ Ry3ᵀ * Ry3 = 1 ∧ Ry3.det = 1 ∧
      Rx3 ^ 4 = 1 ∧ Ry3 ^ 4 = 1 ∧ (Rx3 * Ry3) ^ 3 = 1 ∧ Rx3 * Ry3 ≠ Ry3 * Rx3) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro G _ a b ha hb hab hcomm
    have hmul : (a * b) ^ 3 = a ^ 3 * b ^ 3 := Commute.mul_pow hcomm 3
    rw [hab, ha, one_mul] at hmul
    have hb_eq : b ^ 3 = b ^ 2 * b := by rw [pow_succ]
    rw [← hmul, hb, one_mul] at hb_eq
    exact hb_eq.symm
  · intro G _ g₁ g₂ h1 h2 h12 hcomm
    have h4 : (g₁ * g₂) ^ 4 = 1 := by rw [Commute.mul_pow hcomm 4, h1, h2, one_mul]
    have hsplit : (g₁ * g₂) ^ 4 = (g₁ * g₂) ^ 3 * (g₁ * g₂) := by rw [pow_succ]
    rw [h4, h12, one_mul] at hsplit
    exact hsplit.symm
  · refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [Ra3, Matrix.mul_apply, Fin.sum_univ_three]
    · simp [Ra3, Matrix.det_fin_three]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [Rb3, Matrix.mul_apply, Fin.sum_univ_three]
    · simp [Rb3, Matrix.det_fin_three]
    · ext i j; fin_cases i <;> fin_cases j <;>
        simp [Ra3, pow_succ, pow_zero, Matrix.mul_apply, Fin.sum_univ_three]
    · ext i j; fin_cases i <;> fin_cases j <;>
        simp [Rb3, pow_succ, pow_zero, Matrix.mul_apply, Fin.sum_univ_three]
    · ext i j; fin_cases i <;> fin_cases j <;>
        simp [Ra3, Rb3, pow_succ, pow_zero, Matrix.mul_apply, Fin.sum_univ_three]
    · intro h
      have h02 := congr_fun (congr_fun h 0) 2
      simp [Ra3, Rb3, Matrix.mul_apply, Fin.sum_univ_three] at h02
      norm_num at h02
  · refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [Rx3, Matrix.mul_apply, Fin.sum_univ_three]
    · simp [Rx3, Matrix.det_fin_three]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [Ry3, Matrix.mul_apply, Fin.sum_univ_three]
    · simp [Ry3, Matrix.det_fin_three]
    · ext i j; fin_cases i <;> fin_cases j <;>
        simp [Rx3, pow_succ, pow_zero, Matrix.mul_apply, Fin.sum_univ_three]
    · ext i j; fin_cases i <;> fin_cases j <;>
        simp [Ry3, pow_succ, pow_zero, Matrix.mul_apply, Fin.sum_univ_three]
    · ext i j; fin_cases i <;> fin_cases j <;>
        simp [Rx3, Ry3, pow_succ, pow_zero, Matrix.mul_apply, Fin.sum_univ_three]
    · intro h
      have h01 := congr_fun (congr_fun h 0) 1
      simp [Rx3, Ry3, Matrix.mul_apply, Fin.sum_univ_three] at h01

/-! ## Section 4: Registered Foundation Nodes -/

section RegisteredNodes

def node_faithfulGaugeCapital_ortho_inv : NodeMeta :=
  { decl := ``faithfulGaugeCapital_ortho_inv, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SIMULTANEOUS GLOBAL O(D) GAUGE INVARIANCE OF FAITHFUL COHERENCE CAPITAL: rotating " ++
      "sites Q_i ↦ O Q_i and conjugating gauge operators R_a ↦ O R_a Oᵀ preserves edge alignments, " ++
      "full log-sum-exp InfoNCE potential, and unified faithfulGaugeCapital identically",
    paper := "Foundation/Rung0_Substrate/FaithfulGaugeCoherenceCapital.lean" }

def node_faithfulGaugeCapital_u1_eq_freeCapital : NodeMeta :=
  { decl := ``faithfulGaugeCapital_u1_eq_freeCapital, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: exact U(1) specialization at D = 2, M_op = 1, R ≡ 1, γ₁ = γ₂ = γ_d = 0 to JointCoherenceAscent.freeCapital"],
    title := "EXACT U(1) SPECIALIZATION TO FREE COHERENCE CAPITAL: at D = 2, M_op = 1, R ≡ 1, " ++
      "unit-circle phases Q_i = (cos φ_i, sin φ_i), and zero spread weights, faithfulGaugeCapital " ++
      "equals JointCoherenceAscent.freeCapital identically",
    paper := "Foundation/Rung0_Substrate/{FaithfulGaugeCoherenceCapital,JointCoherenceAscent}.lean" }

def node_nematic_participationRatio_and_quotient_blindness : NodeMeta :=
  { decl := ``nematic_participationRatio_and_quotient_blindness, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "NEMATIC/PR DUALITY AND EXACT QUOTIENT-SHADOW BLINDNESS: on unit spheres, bulk Nematic " ++
      "sum equals N² / PR(G), and every regular m-to-1 quotient collapse Q_sh = Q₀ ∘ f leaves " ++
      "meanVec, nematicCov, and participationRatio identically invariant, whereas InfoNCE strictly " ++
      "separates collisions from antipodal pairs for all β > 0",
    paper := "Foundation/Rung0_Substrate/{FaithfulGaugeCoherenceCapital,SpectralLoheNystromDuality}.lean" }

def node_infonce_shadow_gap_and_log_factor_erasure_law : NodeMeta :=
  { decl := ``infonce_shadow_gap_and_log_factor_erasure_law, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "FULL LOG-SUM-EXP InfoNCE SHADOW GAP & LOGARITHMIC FACTOR ERASURE LAW: exact per-site " ++
      "and global quantitative erasure lower bound (γ_d / β)(log m - log(1 + (N-1)e^{β(c_max-1)})), " ++
      "strict crystal-vs-shadow thermodynamic dominance above β > log((N-1)/(m-1))/(1 - c_max), " ++
      "and exact composite log-factor additivity log(q₁ q₂) = log q₁ + log q₂",
    paper := "Foundation/Rung0_Substrate/FaithfulGaugeCoherenceCapital.lean" }

def node_faithful_gauge_clr_ascent_pointwise : NodeMeta :=
  { decl := ``faithful_gauge_clr_ascent_pointwise, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: pointwise continuous-time 3-sector ascent along smooth curves satisfying the stated unit-sphere, SO(D), and positive bulk-CLR ODEs; discrete retraction error is external"],
    title := "POINTWISE 3-SECTOR + FULL InfoNCE FREE COHERENCE CAPITAL ASCENT: dF_faithful/dt " ++
      "equals Σ‖v_Q‖² + Σ η_R ‖Ω_a‖_F² + Σ η_K R₀(K_e)(U'_r(K_e) - c_e)² ≥ 0 along the coupled " ++
      "Space + SO(D) Gauge + Foundation CLR + full InfoNCE flow",
    paper := "Foundation/Rung0_Substrate/{FaithfulGaugeCoherenceCapital,JointCoherenceAscent}.lean" }

def node_faithful_gauge_clr_ascent_on_interval : NodeMeta :=
  { decl := ``faithful_gauge_clr_ascent_on_interval, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: interval [0, T] positivity invariance and MonotoneOn ascent for faithfulGaugeCapital along smooth unit-sphere + orthogonal-gauge + bulk-CLR solutions from K(0) > 0"],
    title := "INTERVAL POSITIVITY INVARIANCE & MONOTONE 3-SECTOR ASCENT ON [0, T]: discharges " ++
      "K_e(t) > 0 automatically via |c_e| ≤ 1 and clr_coupling_pos, proving exponential lower " ++
      "barrier and MonotoneOn of faithfulGaugeCapital across [0, T]",
    paper := "Foundation/Rung0_Substrate/{FaithfulGaugeCoherenceCapital,JointCoherenceAscentExtensions}.lean" }

def node_faithful_betrayal_cauterization_and_resting_threshold : NodeMeta :=
  { decl := ``faithful_betrayal_cauterization_and_resting_threshold, rung := 0, kind := .proven,
    root := .rooted,
    imports := ["SCOPE: single-edge bulk-CLR instantaneous negative drift for edgeAlign ≤ 4/r and unique positive resting bond iff 4/r < edgeAlign; multi-edge shock survival is empirical"],
    title := "GAUGE-TWISTED BETRAYAL CAUTERIZATION & 4/r RESTING THRESHOLD: edgeAlign ≤ 4/r forces " ++
      "clrDrift < 0 at every k > 0, and a unique positive resting bond exists iff 4/r < edgeAlign",
    paper := "Foundation/Rung0_Substrate/{FaithfulGaugeCoherenceCapital,SettledLattice}.lean" }

def node_nonabelian_a4_s4_collapse_and_so3_witness : NodeMeta :=
  { decl := ``nonabelian_a4_s4_collapse_and_so3_witness, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "NON-ABELIAN 3D SYMMETRY COLLAPSE (A₄, S₄) & CONSTRUCTIVE SO(3) WITNESSES: any " ++
      "commuting representation forces b = 1 (A₄) and g₁ g₂ = 1 (S₄), paired with explicit " ++
      "non-commuting SO(3) orthogonal unit-determinant generators",
    paper := "Foundation/Rung0_Substrate/FaithfulGaugeCoherenceCapital.lean" }

end RegisteredNodes

end

end Foundation.Rung0.FaithfulGaugeCoherenceCapital
