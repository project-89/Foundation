/-
Rung 2 (matter / 3D) — MOTHER-PRIMITIVE PHYSICS BRIDGES (Module 46).

Wires the entire Rung-2 physics tower (`CoherenceSelection`, Modules `28`, `29B`, `32`–`45`)
directly onto the exact Rung-0 Mother Primitives:
- `Foundation.Rung0.motherEnergy` (`MotherPrimitive.lean`)
- `Foundation.Rung0.Spine.{energy, unitState, phaseDrift, canonPhaseFlow, clr}` (`Spine.lean`)
- `Foundation.Rung0.SpineGauge.{twistedEnergy, twistedPhaseDrift, gaugeRotate, pureGauge, gaugeTwist, holonomy, toComplex}` (`SpineGauge.lean`)
- `Foundation.Rung0.SpineSU2.{SU2, SU2Oscillator, SU2State, su2Energy, u1Frame, gaugeTransform}` (`SpineSU2.lean`)
- `Foundation.Rung0.MotherSpine.{SU2Connection, su2Matrix, su2TwistedEnergy, u1Matrix, u1Connection}` (`MotherSpine.lean`)
- `Foundation.Rung0.SpineCoherenceGate.{clr_locked_sum, clr_locked_pos_iff}` (`SpineCoherenceGate.lean`)
- `Foundation.Rung1.K_BKT` (`Critical.lean`)

WHAT IS PROVEN (8 registered Rung-2 `.rooted` headline bridge theorems with `NodeMeta`;
completely kernel-certified with zero placeholders, zero custom postulates, zero native decision
shortcuts, zero compiler option overrides, and zero global instances; standard Lean logical
foundations `[propext, Classical.choice, Quot.sound]` only):

1. **Bridge 1 — Curved `SU(2)` Lattice Yang–Mills = `d = 2` `MotherPrimitive.motherEnergy` &
   `MotherSpine.su2TwistedEnergy` (`Mod40` ↔ `MotherPrimitive` + `MotherSpine` + `SpineSU2`):**
   Generalizes Module 40's flat `R ≡ 1` bridge to arbitrary curved `R : SU2Connection n`, bundles
   exact local `SU(2)^n` gauge invariance simultaneously across `su2TwistedEnergy`, `motherEnergy`,
   and `wilsonYMAction`, recovers `SpineSU2.su2Energy` at flat and pure-gauge connections, and
   instantiates a reciprocal curved 6-bond chair-hexagon curvature witness (`R_{ji} = R_{ij}ᴴ`,
   `W_h = -I₂ ≠ 1`, `wilsonPlaquetteEnergy = 4 > 0`).

2. **Bridge 2 — Exact Osterwalder–Schrader Reflection Positivity & Nonnegative Transfer Spectrum
   of the `MotherPrimitive.motherEnergy` Gibbs Measure (`Mod45` + `Mod40` ↔ `MotherPrimitive` +
   `Spine` + `SpineGauge` + `MotherSpine`):**
   Splits doubled `2n`-site lattices across a reflection hyperplane with **dynamical** half-space
   connections `(R_intra xp, R_intra xm)` in temporal gauge (`R_cross = 1`) and instantiates
   Module 45's `os_reflection_positivity_finite_gibbs`, `os_complex_coupling_reflection_positivity`,
   and `os_transfer_matrix_nonneg_eigenvalues` directly on `exp(-β * motherEnergy ...)` for
   arbitrary matrix dimension `d`, then specializes to:
   - `d = 1` Abelian `U(1)` (dynamical `SpineGauge.twistedEnergy` and zero-twist `Spine.energy`),
   - `d = 2` Non-Abelian `SU(2)` (`MotherSpine.su2TwistedEnergy` + intra-half `Mod40.wilsonYMAction`
     + 3 crossing `Mod40.wilsonPath` plaquette loops indexed by `Mod45.selfConjCrossingChairHex4`
     sharing the exact same dynamical doubled connection `doubleSplitSU2Conn (R xp) (R xm)`).

3. **Bridge 3 — Emergent 3D Diamond Acoustic, Zero-Kleinman & Conformal-Sakharov Metrics from
   `Spine.energy` / `MotherPrimitive.motherEnergy` (`Mod29B` + `Mod32` + `Mod37` + `Mod38` +
   `CoherenceSelection` ↔ `Spine` + `MotherPrimitive` + `Mod28`):**
   Recovers `CoherenceSelection.planeWaveEnergy` & `planeWaveCurrent`, Module 29B's
   `diamondAffineTensor` & Schur-relaxed `diamondRelaxedAcousticMetric` (and Module 28's
   `minkowskiInvMetric c_◇ 2` null cone), Module 37's `combinedDiamondMetric` on an 11-site
   `4-NN + 6-NNN` diamond star, and Module 32/38's `conformalEffectivePotential` & 1-loop
   `log det` derivative `sakharovInducedCoshAction` directly from the second directional variation
   of `Spine.energy` (`= d = 1` `motherEnergy`).

4. **Bridge 4 — Chair-Hexagon Girth-6 Flux = `SpineGauge.holonomy` & Star von Mises = `Bessel.R0`
   / `Spine.clr` (`Mod43` + `Mod42` ↔ `SpineGauge` + `Spine` + `SpineCoherenceGate` + `Rung1.K_BKT`):**
   Identifies Module 43's `walkFlux2`, `walkFlux4`, `walkFlux6`, and `chairHexFlux` directly with
   `SpineGauge.holonomy` (including gauge invariance and the Landau-gauge `π ≠ 0` witness), bridges
   `Mod42.vonMisesBondExpectation_eq_R0` (`vonMisesBondExpectation K = Bessel.R0 K`) into
   `Spine.clr` and `SpineCoherenceGate.clr_locked_pos_iff` (discharging `0 < R₀(K_BKT)` at
   `Rung1.K_BKT`), rewrites the 4-bond star `Measure.pi` exponent directly through `-Spine.energy`,
   and links Module 42's structural `alphaMap` fixed-point enclosure `137.031 < 1 / α_BKT_star < 137.033`.

5. **Bridge 5 — Repulsive-Gravity CLR Bond Energy & `SU(2)` Site Density from `Spine` & `SpineSU2`
   (`Mod34` + `Mod35` ↔ `Spine` + `SpineSU2` + `MotherPrimitive`):**
   Proves `Mod34.diamondSU2SiteRho K₀ 0 u nbrs = 8 * K₀ + SpineSU2.su2Energy ... = 8 * K₀ + motherEnergy ...`
   on a 5-site diamond star via `Quaternion.toMatrixℂ`, proves `Mod34.clrBondEnergy K` equals the
   normalized von Mises thermal expectation of a single-bond `Spine.energy` with the exact
   biconditional `Spine.clr η lam 0 K = 0 ↔ clrBondEnergy K = -(2 * lam * K^2)` for all `K : ℝ`
   (`η ≠ 0`), and chains strict joint monotonicity across `Mod34.clrBondEnergy`,
   `Mod35.besselSpectralPurity`, `Bessel.renyi2`, and `Mod35.calabreseCardySat`.

6. **Bridge 6 — Lieb–Robinson Causal Generator from Linearized Inertial Kuramoto Substrate
   (`Mod39` ↔ `Mod28` + `Spine` + `MotherPrimitive`):**
   Identifies the potential term of `Mod28.inertialKuramotoEnergy` with `(1/2) * Spine.energy`
   (`= (1/2) * motherEnergy`), proves its quadratic second variation defines the coupling Laplacian
   `L_K` matching `Mod28.linearLatticeWaveEnergy` and the `O(Δθ⁴)` proximity sandwich for symmetric
   `K`, feeds `L_K` (for any finite-range `K`, unit inertia `I ≡ 1`) directly into `Mod39.oscPhaseGen`
   and `Mod39.harmonic_lattice_second_order_lieb_robinson`, and instantiates Module 39's 4-site
   chain (`chain4Lap`) as `couplingLaplacian` of a concrete `Coupling`.

7. **Bridge 7 — Spin-1/2 Double Cover, `SL(2, ℂ)` Lorentz Lift & `ℤ₂` Center Symmetry on
   `SpineSU2.SU2Oscillator` (`Mod36` + `Mod38` + `Mod41` ↔ `SpineSU2` + `MotherSpine` +
   `MotherPrimitive`):**
   Wires `SU2Oscillator.frame` through `Quaternion.unitaryMulEquivSpecialUnitaryGroup`,
   `Mod36.quatToSO3`, `Mod36.su2PauliToSO3`, and `Mod38.sl2cToSOPlus13`, certifies continuity of
   `θ ↦ (spinRotateOsc θ o).frame` and the `2π` spinor sign-flip (`-U ≠ U`) fixing `SO(3)`,
   `SO⁺(1,3)`, `su2TwistedEnergy`, `motherEnergy`, and `su2Energy`, bridges `Mod41.su2FundWeight`
   and `Mod41.su2AdjointWeight` directly to the `SpineSU2.su2Energy`/`motherEnergy` and `oscSO3`
   Boltzmann weights, and anchors Module 41's `ℤ₂` center-symmetry half-integer-spin obstruction
   and 48-element `BinaryOctahedral` double group onto `SU2Oscillator`.

8. **Bridge 8 — Discrete `U(1)` Soliton Current & Skyrme `S²` Hopf Projection on the Mother Spine
   (`Mod33` ↔ `Spine` + `SpineGauge` + `SpineSU2` + `Mod36`):**
   Proves `Mod33.discU1BondCurrent` on polar oscillator coordinates `(Re(toComplex), Im(toComplex))`
   equals the exact bond summand of `Spine.canonPhaseFlow` (connecting to `Spine.phaseDrift` and
   `SpineGauge.twistedPhaseDrift`), defines the explicit Hopf projection `n(U) = U σ₃ Uᴴ ∈ S²`
   from `SU2Oscillator`, proves unit norm `‖n(U)‖² = 1`, exact right `U(1)`-fiber invariance under
   `SpineSU2.u1Frame α`, center invariance, direct feeding into `Mod33`'s Skyrme topological
   density and electric/magnetic Lorentz force laws, and a concrete 2-parameter `SU2Oscillator`
   surface (`spinY`/`spinX`) whose `HasDerivAt` tangent vectors generate `skyrmeRhoB = 1/(4π) > 0`.

HONEST STATUS: `proven`, all 8 nodes registered `rung := 2, kind := .proven, root := .rooted`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Upstream.QuaternionSU2
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.MotherSpine
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.SpineCoherenceGate
import Foundation.Rung0_Substrate.InertialWaveMinkowskiAndCausalContinuity
import Foundation.Rung1_EM_2D.Critical
import Foundation.Rung2_Matter_3D.Diamond
import Foundation.Rung2_Matter_3D.Dirac
import Foundation.Rung2_Matter_3D.CoherenceSelection
import Foundation.Rung2_Matter_3D.DiamondEmergentMetricAndSpin2
import Foundation.Rung2_Matter_3D.SakharovInducedConformalGravity
import Foundation.Rung2_Matter_3D.SkyrmeLorentzAndSolitons
import Foundation.Rung2_Matter_3D.RepulsiveGravitySequesteringAndHorizons
import Foundation.Rung2_Matter_3D.WeylDiamondLieAndBesselRenyiKoide
import Foundation.Rung2_Matter_3D.BellChshTsirelsonAndSpinDoubleCover
import Foundation.Rung2_Matter_3D.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
import Foundation.Rung2_Matter_3D.SakharovLogDetReggeSchlafliAndLorentzCover
import Foundation.Rung2_Matter_3D.HorizonEchoScatteringBoltzmannAndLiebRobinson
import Foundation.Rung2_Matter_3D.LatticeYangMillsOSTensorBornAndKaehler
import Foundation.Rung2_Matter_3D.CenterSymmetryChiralDomainWallAndSu4Anomaly
import Foundation.Rung2_Matter_3D.AlphaSkeletonAndHexagonLoop
import Foundation.Rung2_Matter_3D.AnomalyLedgerHoppingHexagonAndValleyObstructions
import Foundation.Rung2_Matter_3D.FourDiamondReflectionPositivityAndRepSplitUnification

namespace Foundation.Rung2.MotherPrimitivePhysicsBridges

open scoped Matrix Quaternion RealInnerProductSpace
open Foundation.Meta
open Foundation.Rung0 (Coupling Oscillator motherEnergy)
open Foundation.Rung0.Spine (State Kr energy unitState phaseDrift canonPhaseFlow clr)
open Foundation.Rung0.SpineGauge (Twist bondPhase twistedEnergy twistedPhaseDrift gaugeRotate
  pureGauge gaugeTwist holonomy toComplex)
open Foundation.Rung0.SpineSU2 (SU2 SU2Oscillator SU2State su2Energy u1Frame)
open Foundation.Rung0.MotherSpine (SU2Connection su2Matrix su2TwistedEnergy u1Matrix u1Connection)

noncomputable section

/-! ## Bridge 1: Curved `SU(2)` Lattice Yang–Mills = `d = 2` `MotherPrimitive.motherEnergy` & `MotherSpine.su2TwistedEnergy` -/

section Bridge1CurvedYangMills

/-- Amplitude-weighted edge coupling `K_e(i, j) = Kr K i j * a_i * a_j` on the complete directed
graph `Fin n × Fin n`. -/
def su2AmpEdgeWeight {n : ℕ} (K : Coupling (Fin n)) (s : SU2State n) : Fin n × Fin n → ℝ :=
  fun p => Kr K p.1 p.2 * ((s p.1).amp : ℝ) * ((s p.2).amp : ℝ)

/-- Local `SU(2)^n` gauge transformation on a curved `MotherSpine.SU2Connection n`:
`R'_ij = g_i R_ij g_j⁻¹`. -/
def su2ConnGauge {n : ℕ} (g : Fin n → SU2) (R : SU2Connection n) : SU2Connection n :=
  fun i j => g i * R i j * (g j)⁻¹

/-- Local `SU(2)^n` gauge transformation on a `SpineSU2.SU2State n`: `U'_i = g_i U_i`, amplitudes
preserved. -/
def su2StateGauge {n : ℕ} (g : Fin n → SU2) (s : SU2State n) : SU2State n :=
  fun i => ⟨g i * (s i).frame, (s i).amp⟩

/-- Pure-gauge curved connection `R_ij = g_i g_j⁻¹` on `Fin n`. -/
def su2PureGaugeConn {n : ℕ} (g : Fin n → SU2) : SU2Connection n :=
  fun i j => g i * (g j)⁻¹

/-- Concrete reciprocal curved 6-site `SU(2)` connection embedding Module 40's `hexLinkWitness`
along the 6-cycle `i → (i + 1) % 6` and its inverse `(hexLinkWitness j)⁻¹` along the reverse edge
`j + 1 → j`, so `hexCurvedConn j i = (hexCurvedConn i j)⁻¹` (Hermitian reciprocity
`(hexCurvedConn j i).1 = (hexCurvedConn i j).1ᴴ`) holds on every ordered pair `(i, j)`. -/
def hexCurvedConn : SU2Connection 6 := fun i j =>
  if j.1 = (i.1 + 1) % 6 then
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.hexLinkWitness i
  else if i.1 = (j.1 + 1) % 6 then
    (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.hexLinkWitness j)⁻¹
  else 1

/-- The 6-edge cycle on `Fin 6 × Fin 6` matching Module 40's `hexCycleSteps`. -/
def hexCompleteSteps : List ((Fin 6 × Fin 6) × Bool) :=
  [((0, 1), true), ((1, 2), true), ((2, 3), true),
   ((3, 4), true), ((4, 5), true), ((5, 0), true)]

private lemma su2_inv_eq_star_mat (g : SU2) :
    ((g⁻¹ : SU2) : Matrix (Fin 2) (Fin 2) ℂ) = ((g : Matrix (Fin 2) (Fin 2) ℂ))ᴴ := by
  have hunit : ((g : Matrix (Fin 2) (Fin 2) ℂ))ᴴ * (g : Matrix (Fin 2) (Fin 2) ℂ) = 1 :=
    Matrix.mem_unitaryGroup_iff'.mp (Matrix.mem_specialUnitaryGroup_iff.mp g.2).1
  have hinv : (g : Matrix (Fin 2) (Fin 2) ℂ) * ((g⁻¹ : SU2) : Matrix (Fin 2) (Fin 2) ℂ) = 1 :=
    congrArg Subtype.val (mul_inv_cancel g)
  calc ((g⁻¹ : SU2) : Matrix (Fin 2) (Fin 2) ℂ)
      = 1 * ((g⁻¹ : SU2) : Matrix (Fin 2) (Fin 2) ℂ) := (Matrix.one_mul _).symm
    _ = (((g : Matrix (Fin 2) (Fin 2) ℂ))ᴴ * (g : Matrix (Fin 2) (Fin 2) ℂ)) *
          ((g⁻¹ : SU2) : Matrix (Fin 2) (Fin 2) ℂ) := by rw [hunit]
    _ = ((g : Matrix (Fin 2) (Fin 2) ℂ))ᴴ *
          ((g : Matrix (Fin 2) (Fin 2) ℂ) * ((g⁻¹ : SU2) : Matrix (Fin 2) (Fin 2) ℂ)) := by
            rw [Matrix.mul_assoc]
    _ = ((g : Matrix (Fin 2) (Fin 2) ℂ))ᴴ := by rw [hinv, Matrix.mul_one]

private lemma hexCurvedConn_reciprocal (i j : Fin 6) :
    ((hexCurvedConn j i : SU2) : Matrix (Fin 2) (Fin 2) ℂ) =
      ((hexCurvedConn i j : SU2) : Matrix (Fin 2) (Fin 2) ℂ)ᴴ := by
  have h1 : hexCurvedConn j i = (hexCurvedConn i j)⁻¹ := by
    by_cases hji : i.1 = (j.1 + 1) % 6
    · have hij : ¬ j.1 = (i.1 + 1) % 6 := by omega
      unfold hexCurvedConn
      rw [if_pos hji, if_neg hij, if_pos hji, inv_inv]
    · by_cases hij : j.1 = (i.1 + 1) % 6
      · unfold hexCurvedConn
        rw [if_neg hji, if_pos hij, if_pos hij]
      · unfold hexCurvedConn
        rw [if_neg hji, if_neg hij, if_neg hij, if_neg hji, inv_one]
  rw [h1, su2_inv_eq_star_mat]

/-- **Exact Curved `SU(2)` Yang–Mills ↔ `MotherSpine` ↔ `MotherPrimitive` Identity:**
for ANY `K : Coupling (Fin n)`, ANY curved `R : SU2Connection n`, and ANY `s : SU2State n`,
Module 40's `covariantMatterEnergy` equals BOTH `MotherSpine.su2TwistedEnergy K R s` AND
`Foundation.Rung0.motherEnergy` at `d = 2`! -/
theorem curved_covariantMatterEnergy_eq_motherEnergy {n : ℕ}
    (K : Coupling (Fin n)) (R : SU2Connection n) (s : SU2State n) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.covariantMatterEnergy
        (su2AmpEdgeWeight K s) Prod.fst Prod.snd (fun p => R p.1 p.2) (fun i => (s i).frame) =
      su2TwistedEnergy K R s ∧
    su2TwistedEnergy K R s =
      motherEnergy (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i => su2Matrix (s i)) := by
  refine ⟨?_, (Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy K R s).symm⟩
  unfold Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.covariantMatterEnergy
    su2TwistedEnergy su2AmpEdgeWeight SU2Oscillator.U
  congr 1
  rw [Fintype.sum_prod_type]

/-- **Bridge 1 Headline Theorem (Module 46, `.rooted`):**
1. Exact curved-connection identity `Mod40.covariantMatterEnergy = MotherSpine.su2TwistedEnergy =
   MotherPrimitive.motherEnergy` (`d = 2`) for ALL `K`, `R`, `s`;
2. Exact local `SU(2)^n` gauge invariance simultaneously on `su2TwistedEnergy`, `motherEnergy`,
   and `Mod40.wilsonYMAction` for arbitrary closed loops on `Fin n × Fin n`;
3. Flat (`R ≡ 1`) and pure-gauge (`R_ij = g_i g_j⁻¹`) reductions directly to `SpineSU2.su2Energy`
   and `SpineSU2.gaugeTransform`;
4. Concrete reciprocal curved 6-site chair-hexagon non-Abelian witness (`hexCurvedConn`,
   satisfying `(hexCurvedConn j i).1 = (hexCurvedConn i j).1ᴴ`) with nontrivial Wilson curvature
   `W_h = -I₂ ≠ 1` and `wilsonPlaquetteEnergy = 4 > 0` directly feeding the curved
   `MotherPrimitive.motherEnergy` bridge. -/
theorem bridge1_curved_su2_yang_mills_eq_mother_primitive :
    (∀ {n : ℕ} (K : Coupling (Fin n)) (R : SU2Connection n) (s : SU2State n),
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.covariantMatterEnergy
          (su2AmpEdgeWeight K s) Prod.fst Prod.snd (fun p => R p.1 p.2) (fun i => (s i).frame) =
        su2TwistedEnergy K R s ∧
      su2TwistedEnergy K R s =
        motherEnergy (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (s i))) ∧
    (∀ {n : ℕ} {P : Type} [Fintype P] (K : Coupling (Fin n)) (β_g : ℝ)
      (g : Fin n → SU2) (R : SU2Connection n) (s : SU2State n)
      (loops : P → List ((Fin n × Fin n) × Bool)) (v₀ : P → Fin n),
      (∀ p : P, Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
          Prod.fst Prod.snd (v₀ p) (v₀ p) (loops p)) →
      su2TwistedEnergy K (su2ConnGauge g R) (su2StateGauge g s) = su2TwistedEnergy K R s ∧
      motherEnergy (Kr K)
          (fun i j => ((su2ConnGauge g R i j : SU2) : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (su2StateGauge g s i)) =
        motherEnergy (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (s i)) ∧
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonYMAction β_g
          (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.gaugeTransformLink
            Prod.fst Prod.snd g (fun p => R p.1 p.2)) loops =
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonYMAction β_g
          (fun p => R p.1 p.2) loops) ∧
    (∀ {n : ℕ} (K : Coupling (Fin n)) (g : Fin n → SU2) (s : SU2State n),
      su2TwistedEnergy K (fun _ _ => 1) s = su2Energy K s ∧
      su2TwistedEnergy K (su2PureGaugeConn g) s =
        su2Energy K (Foundation.Rung0.SpineSU2.gaugeTransform g s) ∧
      motherEnergy (Kr K) (fun i j => ((su2PureGaugeConn g i j : SU2) : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (s i)) =
        su2Energy K (Foundation.Rung0.SpineSU2.gaugeTransform g s)) ∧
    ((∀ i j : Fin 6,
        ((hexCurvedConn j i : SU2) : Matrix (Fin 2) (Fin 2) ℂ) =
          ((hexCurvedConn i j : SU2) : Matrix (Fin 2) (Fin 2) ℂ)ᴴ) ∧
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
        Prod.fst Prod.snd (0 : Fin 6) (0 : Fin 6) hexCompleteSteps ∧
      (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p : Fin 6 × Fin 6 => hexCurvedConn p.1 p.2) hexCompleteSteps).1 =
          -(1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p : Fin 6 × Fin 6 => hexCurvedConn p.1 p.2) hexCompleteSteps ≠ 1 ∧
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPlaquetteEnergy
        (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
          (fun p : Fin 6 × Fin 6 => hexCurvedConn p.1 p.2) hexCompleteSteps) = 4 ∧
      0 < Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPlaquetteEnergy
        (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
          (fun p : Fin 6 × Fin 6 => hexCurvedConn p.1 p.2) hexCompleteSteps) ∧
      ∀ (K : Coupling (Fin 6)) (s : SU2State 6),
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.covariantMatterEnergy
            (su2AmpEdgeWeight K s) Prod.fst Prod.snd
            (fun p => hexCurvedConn p.1 p.2) (fun i => (s i).frame) =
          motherEnergy (Kr K) (fun i j => (hexCurvedConn i j : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (s i))) := by
  refine ⟨fun K R s => curved_covariantMatterEnergy_eq_motherEnergy K R s, ?_, ?_, ?_⟩
  · intro n P _ K β_g g R s loops v₀ hclosed
    have hinv := Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.lattice_ym_and_matter_local_gauge_invariance
      (V := Fin n) (E := Fin n × Fin n) (P := P)
      Prod.fst Prod.snd (su2AmpEdgeWeight K s) β_g g (fun p => R p.1 p.2)
      (fun i => (s i).frame) loops v₀ hclosed
    have hamp : su2AmpEdgeWeight K (su2StateGauge g s) = su2AmpEdgeWeight K s := rfl
    have hlink : (fun p : Fin n × Fin n => su2ConnGauge g R p.1 p.2) =
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.gaugeTransformLink
          Prod.fst Prod.snd g (fun p => R p.1 p.2) := rfl
    have hsite : (fun i : Fin n => (su2StateGauge g s i).frame) =
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.gaugeTransformSite
          g (fun i => (s i).frame) := rfl
    have htw : su2TwistedEnergy K (su2ConnGauge g R) (su2StateGauge g s) =
        su2TwistedEnergy K R s := by
      rw [← (curved_covariantMatterEnergy_eq_motherEnergy K (su2ConnGauge g R) (su2StateGauge g s)).1,
        ← (curved_covariantMatterEnergy_eq_motherEnergy K R s).1, hamp, hlink, hsite]
      exact hinv.2
    refine ⟨htw, ?_, hinv.1⟩
    rw [Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy,
      Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy, htw]
  · intro n K g s
    have hflat := Foundation.Rung0.MotherSpine.su2TwistedEnergy_one_eq_su2Energy K s
    have hpure : motherEnergy (Kr K)
        (fun i j => ((su2PureGaugeConn g i j : SU2) : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i => su2Matrix (s i)) =
        su2Energy K (Foundation.Rung0.SpineSU2.gaugeTransform g s) := by
      have hconn : (fun i j => ((su2PureGaugeConn g i j : SU2) : Matrix (Fin 2) (Fin 2) ℂ)) =
          fun i j => (g i : Matrix (Fin 2) (Fin 2) ℂ) * ((g j : Matrix (Fin 2) (Fin 2) ℂ))ᴴ := by
        funext i j
        change (g i : Matrix (Fin 2) (Fin 2) ℂ) * ((g j)⁻¹ : SU2).1 = _
        rw [su2_inv_eq_star_mat (g j)]
      rw [hconn]
      exact Foundation.Rung0.SpineSU2.motherEnergy_pureGauge_eq_su2Energy K g s
    refine ⟨hflat, ?_, hpure⟩
    rw [← Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy, hpure]
  · have hvalid : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
        Prod.fst Prod.snd (0 : Fin 6) (0 : Fin 6) hexCompleteSteps := by
      refine Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons
        (v₁ := 1) rfl rfl ?_
      refine Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons
        (v₁ := 2) rfl rfl ?_
      refine Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons
        (v₁ := 3) rfl rfl ?_
      refine Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons
        (v₁ := 4) rfl rfl ?_
      refine Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons
        (v₁ := 5) rfl rfl ?_
      refine Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons
        (v₁ := 0) rfl rfl (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.nil 0)
    have hwp : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p : Fin 6 × Fin 6 => hexCurvedConn p.1 p.2) hexCompleteSteps =
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
          Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.hexLinkWitness
          Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.hexCycleSteps := by
      simp [hexCompleteSteps, Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.hexCycleSteps,
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath,
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.orientedLink, hexCurvedConn]
    have hwit := Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.chair_hexagon_nonabelian_curvature_witness
    have hE4 : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPlaquetteEnergy
        (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
          (fun p : Fin 6 × Fin 6 => hexCurvedConn p.1 p.2) hexCompleteSteps) = 4 := by
      rw [hwp]; exact hwit.2.2.2
    refine ⟨hexCurvedConn_reciprocal, hvalid, by rw [hwp]; exact hwit.2.1,
      by rw [hwp]; exact hwit.2.2.1, hE4, by rw [hE4]; norm_num, fun K s => ?_⟩
    have h1 := curved_covariantMatterEnergy_eq_motherEnergy K hexCurvedConn s
    exact h1.1.trans h1.2

end Bridge1CurvedYangMills

/-! ## Bridge 2: Exact Osterwalder–Schrader Reflection Positivity & Nonnegative Transfer Spectrum of the `MotherPrimitive.motherEnergy` Gibbs Measure -/

section Bridge2MotherOSReflectionPositivity

/-- Reflection-symmetric coupling on a doubled `2n`-site lattice `Fin (n + n)` split into
`+` (`castAdd n`) and `-` (`natAdd n`) half-spaces: identical intra-half coupling `K_intra`
and mirror cross-plane coupling `k_cross i ≥ 0` linking site `i` to its reflection partner `i`. -/
def doubleSplitCoupling {n : ℕ} (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal) :
    Coupling (Fin (n + n)) :=
  Fin.addCases
    (fun i => Fin.addCases (fun j => K_intra i j) (fun j => if i = j then k_cross i else 0))
    (fun i => Fin.addCases (fun j => if i = j then k_cross i else 0) (fun j => K_intra i j))

/-- Doubled-lattice `d × d` matrix connection on `Fin (n + n)` in temporal gauge (`R = 1`
across the reflection plane, independent dynamical half-space connections `Rp` on `+` and `Rm`
on `-`). -/
def doubleSplitConn {d n : ℕ}
    (Rp Rm : Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ) :
    Fin (n + n) → Fin (n + n) → Matrix (Fin d) (Fin d) ℂ :=
  Fin.addCases
    (fun i => Fin.addCases (fun j => Rp i j) (fun _ => 1))
    (fun i => Fin.addCases (fun _ => 1) (fun j => Rm i j))

/-- Doubled-lattice `d × d` matrix field built from half-space fields `(Up, Um)`. -/
def doubleSplitField {d n : ℕ} (Up Um : Fin n → Matrix (Fin d) (Fin d) ℂ) :
    Fin (n + n) → Matrix (Fin d) (Fin d) ℂ :=
  Fin.addCases Up Um

/-- Doubled-lattice `U(1)` twist on `Fin (n + n)` in temporal gauge (`A = 0` across plane,
dynamical half-space twists `Ap` on `+` and `Am` on `-`). -/
def doubleSplitTwist {n : ℕ} (Ap Am : Twist n) : Twist (n + n) :=
  Fin.addCases
    (fun i => Fin.addCases (fun j => Ap i j) (fun _ => 0))
    (fun i => Fin.addCases (fun _ => 0) (fun j => Am i j))

/-- Doubled-lattice `U(1)` spine state built from half-space states `(sp, sm)`. -/
def doubleSplitU1State {n : ℕ} (sp sm : State n) : State (n + n) :=
  Fin.addCases sp sm

/-- Doubled-lattice `SU(2)` connection on `Fin (n + n)` in temporal gauge (`R = 1` across plane,
dynamical half-space connections `Rp` on `+` and `Rm` on `-`). -/
def doubleSplitSU2Conn {n : ℕ} (Rp Rm : SU2Connection n) : SU2Connection (n + n) :=
  Fin.addCases
    (fun i => Fin.addCases (fun j => Rp i j) (fun _ => 1))
    (fun i => Fin.addCases (fun _ => 1) (fun j => Rm i j))

/-- Doubled-lattice `SU(2)` spine state built from half-space states `(sp, sm)`. -/
def doubleSplitSU2State {n : ℕ} (sp sm : SU2State n) : SU2State (n + n) :=
  Fin.addCases sp sm

/-- Lift an oriented half-space edge path on `Fin n` into the `+` half (`Fin.castAdd n`) of
`Fin (n + n)`. -/
def liftPosPath {n : ℕ} (path : List ((Fin n × Fin n) × Bool)) :
    List ((Fin (n + n) × Fin (n + n)) × Bool) :=
  path.map fun s => ((Fin.castAdd n s.1.1, Fin.castAdd n s.1.2), s.2)

/-- Lift the time-reversed oriented half-space edge path on `Fin n` into the `-` half
(`Fin.natAdd n`) of `Fin (n + n)`, reversing edge order and flipping each orientation bit. -/
def liftNegRevPath {n : ℕ} (path : List ((Fin n × Fin n) × Bool)) :
    List ((Fin (n + n) × Fin (n + n)) × Bool) :=
  path.reverse.map fun s => ((Fin.natAdd n s.1.1, Fin.natAdd n s.1.2), !s.2)

/-- Reflection-symmetric closed crossing plaquette loop on `Fin (n + n)` in temporal gauge:
traverses `halfPath` from `u_+` to `v_+` on `+`, crosses `v_+ → v_-` via the temporal-gauge link,
traverses the reflected reverse of `halfPath` from `v_-` to `u_-` on `-`, and crosses back
`u_- → u_+`. When `halfPath.length = 2`, this is a closed 6-bond crossing chair-hexagon loop. -/
def crossingPlaqLoop {n : ℕ} (u v : Fin n) (halfPath : List ((Fin n × Fin n) × Bool)) :
    List ((Fin (n + n) × Fin (n + n)) × Bool) :=
  liftPosPath halfPath ++
    [((Fin.castAdd n v, Fin.natAdd n v), true)] ++
    liftNegRevPath halfPath ++
    [((Fin.natAdd n u, Fin.castAdd n u), true)]

private lemma wilsonPath_append {E : Type*} (R : E → SU2)
    (l₁ l₂ : List (E × Bool)) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath R (l₁ ++ l₂) =
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath R l₁ *
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath R l₂ := by
  induction l₁ with
  | nil => simp [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath]
  | cons s rest ih =>
    simp [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath, ih, mul_assoc]

private lemma isValidPath_append {V E : Type*} (src dst : E → V)
    {v₀ v₁ v₂ : V} {l₁ l₂ : List (E × Bool)}
    (h₁ : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath src dst v₀ v₁ l₁)
    (h₂ : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath src dst v₁ v₂ l₂) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath src dst v₀ v₂ (l₁ ++ l₂) := by
  induction h₁ with
  | nil _ => exact h₂
  | cons hsrc hdst _ ih =>
    exact Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons hsrc hdst (ih h₂)

private lemma isValidPath_liftPosPath {n : ℕ} {u v : Fin n}
    {path : List ((Fin n × Fin n) × Bool)}
    (h : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
      Prod.fst Prod.snd u v path) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
      Prod.fst Prod.snd (Fin.castAdd n u) (Fin.castAdd n v) (liftPosPath path) := by
  induction h with
  | nil _ => exact Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.nil _
  | @cons v₀ v₁ v₂ s rest hsrc hdst _ ih =>
    refine Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons ?_ ?_ ih
    · rcases s with ⟨⟨a, b⟩, d⟩
      cases d <;> simp_all [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.stepSrc]
    · rcases s with ⟨⟨a, b⟩, d⟩
      cases d <;> simp_all [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.stepDst]

private lemma isValidPath_liftNegRevPath {n : ℕ} {u v : Fin n}
    {path : List ((Fin n × Fin n) × Bool)}
    (h : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
      Prod.fst Prod.snd u v path) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
      Prod.fst Prod.snd (Fin.natAdd n v) (Fin.natAdd n u) (liftNegRevPath path) := by
  induction h with
  | nil _ => exact Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.nil _
  | @cons v₀ v₁ v₂ s rest hsrc hdst _ ih =>
    have hcat : liftNegRevPath (s :: rest) =
        liftNegRevPath rest ++ [((Fin.natAdd n s.1.1, Fin.natAdd n s.1.2), !s.2)] := by
      simp [liftNegRevPath]
    rw [hcat]
    refine isValidPath_append Prod.fst Prod.snd ih ?_
    refine Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons ?_ ?_
      (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.nil _)
    · rcases s with ⟨⟨a, b⟩, d⟩
      cases d <;> simp_all [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.stepSrc,
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.stepDst]
    · rcases s with ⟨⟨a, b⟩, d⟩
      cases d <;> simp_all [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.stepSrc,
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.stepDst]

private lemma isValidPath_crossingPlaqLoop {n : ℕ} {u v : Fin n}
    {halfPath : List ((Fin n × Fin n) × Bool)}
    (h : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
      Prod.fst Prod.snd u v halfPath) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
      Prod.fst Prod.snd (Fin.castAdd n u) (Fin.castAdd n u) (crossingPlaqLoop u v halfPath) := by
  unfold crossingPlaqLoop
  have h1 := isValidPath_liftPosPath h
  have h2 : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
      Prod.fst Prod.snd (Fin.castAdd n v) (Fin.natAdd n v)
      [((Fin.castAdd n v, Fin.natAdd n v), true)] :=
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons rfl rfl
      (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.nil _)
  have h3 := isValidPath_liftNegRevPath h
  have h4 : Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
      Prod.fst Prod.snd (Fin.natAdd n u) (Fin.castAdd n u)
      [((Fin.natAdd n u, Fin.castAdd n u), true)] :=
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.cons rfl rfl
      (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath.nil _)
  exact isValidPath_append Prod.fst Prod.snd
    (isValidPath_append Prod.fst Prod.snd (isValidPath_append Prod.fst Prod.snd h1 h2) h3) h4

private lemma wilsonPath_liftPosPath {n : ℕ} (Rp Rm : SU2Connection n)
    (path : List ((Fin n × Fin n) × Bool)) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p => doubleSplitSU2Conn Rp Rm p.1 p.2) (liftPosPath path) =
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p => Rp p.1 p.2) path := by
  induction path with
  | nil => rfl
  | cons s rest ih =>
    rcases s with ⟨⟨a, b⟩, d⟩
    have hcons : liftPosPath (((a, b), d) :: rest) =
        ((Fin.castAdd n a, Fin.castAdd n b), d) :: liftPosPath rest := rfl
    rw [hcons]
    simp only [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath]
    have hstep :
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.orientedLink
            (fun p => doubleSplitSU2Conn Rp Rm p.1 p.2) (Fin.castAdd n a, Fin.castAdd n b) d =
          Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.orientedLink
            (fun p => Rp p.1 p.2) (a, b) d := by
      cases d <;>
        simp only [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.orientedLink,
          ↓reduceIte, Bool.false_eq_true, doubleSplitSU2Conn, Fin.addCases_left]
    rw [hstep, ih]

private lemma wilsonPath_liftNegRevPath {n : ℕ} (Rp Rm : SU2Connection n)
    (path : List ((Fin n × Fin n) × Bool)) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p => doubleSplitSU2Conn Rp Rm p.1 p.2) (liftNegRevPath path) =
      (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p => Rm p.1 p.2) path)⁻¹ := by
  induction path with
  | nil =>
    simp [liftNegRevPath, Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath]
  | cons s rest ih =>
    rcases s with ⟨⟨a, b⟩, d⟩
    have hcat : liftNegRevPath (((a, b), d) :: rest) =
        liftNegRevPath rest ++ [((Fin.natAdd n a, Fin.natAdd n b), !d)] := by
      simp [liftNegRevPath]
    rw [hcat, wilsonPath_append, ih]
    simp only [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath, mul_one]
    have hstep :
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.orientedLink
            (fun p => doubleSplitSU2Conn Rp Rm p.1 p.2) (Fin.natAdd n a, Fin.natAdd n b) (!d) =
          (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.orientedLink
            (fun p => Rm p.1 p.2) (a, b) d)⁻¹ := by
      cases d <;>
        simp only [Bool.not_true, Bool.not_false,
          Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.orientedLink,
          ↓reduceIte, Bool.false_eq_true, doubleSplitSU2Conn, Fin.addCases_right, inv_inv]
    rw [hstep, ← mul_inv_rev]

private lemma wilsonPath_crossingPlaqLoop {n : ℕ} (Rp Rm : SU2Connection n)
    (u v : Fin n) (halfPath : List ((Fin n × Fin n) × Bool)) :
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p => doubleSplitSU2Conn Rp Rm p.1 p.2) (crossingPlaqLoop u v halfPath) =
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
          (fun p => Rp p.1 p.2) halfPath *
        (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
          (fun p => Rm p.1 p.2) halfPath)⁻¹ := by
  unfold crossingPlaqLoop
  rw [wilsonPath_append, wilsonPath_append, wilsonPath_append,
    wilsonPath_liftPosPath, wilsonPath_liftNegRevPath]
  simp only [Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath,
    Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.orientedLink, ↓reduceIte,
    doubleSplitSU2Conn, Fin.addCases_left, Fin.addCases_right, mul_one]

private lemma crossingPlaqLoop_length {n : ℕ} (u v : Fin n)
    (halfPath : List ((Fin n × Fin n) × Bool)) :
    (crossingPlaqLoop u v halfPath).length = 2 * halfPath.length + 2 := by
  simp [crossingPlaqLoop, liftPosPath, liftNegRevPath]
  omega

private lemma re_trace_conjTranspose_mul {d : ℕ} (A B : Matrix (Fin d) (Fin d) ℂ) :
    (Matrix.trace (Aᴴ * B)).re = ∑ a : Fin d, ∑ b : Fin d, (star (A b a) * B b a).re := by
  simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.conjTranspose_apply,
    Complex.re_sum]

private lemma re_trace_conjTranspose_mul_symm {d : ℕ} (A B : Matrix (Fin d) (Fin d) ℂ) :
    (Matrix.trace (Bᴴ * A)).re = (Matrix.trace (Aᴴ * B)).re := by
  have hconj : Matrix.trace (Bᴴ * A) = star (Matrix.trace (Aᴴ * B)) := by
    rw [← Matrix.trace_conjTranspose, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  rw [hconj, RCLike.star_def, Complex.conj_re]

/-- **Exact Hyperplane Splitting Identity for `MotherPrimitive.motherEnergy` (Dynamical Gauge
Connections):** for ANY dimension `d`, ANY `n`, ANY intra-half coupling `K_intra`, ANY cross-plane
coupling `k_cross`, and ANY pair of independent half-space gauge connections `(Rp, Rm)` and matter
fields `(Up, Um)`:
`motherEnergy (doubleSplitCoupling K_intra k_cross) (doubleSplitConn Rp Rm) (doubleSplitField Up Um)`
equals `motherEnergy K_intra Rp Up + motherEnergy K_intra Rm Um -
2 * ∑ i, k_cross i * ∑ a, ∑ b, Re(star(Up i b a) * Um i b a)`. -/
theorem motherEnergy_doubleSplit {d n : ℕ}
    (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
    (Rp Rm : Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ)
    (Up Um : Fin n → Matrix (Fin d) (Fin d) ℂ) :
    motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
        (doubleSplitConn Rp Rm) (doubleSplitField Up Um) =
      motherEnergy (Kr K_intra) Rp Up +
      motherEnergy (Kr K_intra) Rm Um -
      2 * ∑ i : Fin n, (k_cross i : ℝ) *
        ∑ a : Fin d, ∑ b : Fin d, (star (Up i b a) * Um i b a).re := by
  unfold motherEnergy
  rw [Fin.sum_univ_add]
  simp_rw [Fin.sum_univ_add]
  simp only [doubleSplitCoupling, doubleSplitConn, doubleSplitField, Kr,
    Fin.addCases_left, Fin.addCases_right, Matrix.mul_one]
  have hcross1 :
      (∑ i : Fin n, ∑ j : Fin n,
          ((if i = j then k_cross i else 0 : NNReal) : ℝ) * (Matrix.trace ((Up i)ᴴ * Um j)).re) =
        ∑ i : Fin n, (k_cross i : ℝ) *
          ∑ a : Fin d, ∑ b : Fin d, (star (Up i b a) * Um i b a).re := by
    refine Finset.sum_congr rfl fun i _ => ?_
    have hinner : (∑ j : Fin n,
          ((if i = j then k_cross i else 0 : NNReal) : ℝ) * (Matrix.trace ((Up i)ᴴ * Um j)).re) =
        (k_cross i : ℝ) * (Matrix.trace ((Up i)ᴴ * Um i)).re := by
      rw [Finset.sum_eq_single i]
      · simp
      · intro j _ hji; simp [hji.symm]
      · intro hi; exact absurd (Finset.mem_univ i) hi
    rw [hinner, re_trace_conjTranspose_mul]
  have hcross2 :
      (∑ i : Fin n, ∑ j : Fin n,
          ((if i = j then k_cross i else 0 : NNReal) : ℝ) * (Matrix.trace ((Um i)ᴴ * Up j)).re) =
        ∑ i : Fin n, (k_cross i : ℝ) *
          ∑ a : Fin d, ∑ b : Fin d, (star (Up i b a) * Um i b a).re := by
    refine Finset.sum_congr rfl fun i _ => ?_
    have hinner : (∑ j : Fin n,
          ((if i = j then k_cross i else 0 : NNReal) : ℝ) * (Matrix.trace ((Um i)ᴴ * Up j)).re) =
        (k_cross i : ℝ) * (Matrix.trace ((Um i)ᴴ * Up i)).re := by
      rw [Finset.sum_eq_single i]
      · simp
      · intro j _ hji; simp [hji.symm]
      · intro hi; exact absurd (Finset.mem_univ i) hi
    rw [hinner, re_trace_conjTranspose_mul_symm, re_trace_conjTranspose_mul]
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, hcross1, hcross2]
  ring

/-- Pack a real-valued `Fin n × Fin d × Fin d` sum into a `Fin m`-indexed `osRank1Kernel` with
`m = 2 * (n * d * d)` (splitting real and imaginary parts) so Module 45's `osGibbsWeight` and
`osTransferMatrix` apply verbatim to ANY `d`-dimensional `MotherPrimitive.motherEnergy` with
**dynamical** half-space gauge connections `R_intra : Ω → Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ`! -/
def motherOSData {Ω : Type*} {d n : ℕ}
    (β : ℝ) (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
    (R_intra : Ω → Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ)
    (U : Ω → Fin n → Matrix (Fin d) (Fin d) ℂ) :
    (Ω → ℝ) × (Fin (Fintype.card (Fin n × Fin d × Fin d) + Fintype.card (Fin n × Fin d × Fin d)) → ℝ) ×
    (Fin (Fintype.card (Fin n × Fin d × Fin d) + Fintype.card (Fin n × Fin d × Fin d)) → Ω → ℝ) :=
  let e : Fin (Fintype.card (Fin n × Fin d × Fin d)) ≃ Fin n × Fin d × Fin d :=
    (Fintype.equivFin (Fin n × Fin d × Fin d)).symm
  let p : Ω → ℝ := fun x => Real.exp (-β * motherEnergy (Kr K_intra) (R_intra x) (U x))
  let c : Fin (Fintype.card (Fin n × Fin d × Fin d) + Fintype.card (Fin n × Fin d × Fin d)) → ℝ :=
    Fin.addCases (fun k => 2 * β * (k_cross (e k).1 : ℝ)) (fun k => 2 * β * (k_cross (e k).1 : ℝ))
  let A : Fin (Fintype.card (Fin n × Fin d × Fin d) + Fintype.card (Fin n × Fin d × Fin d)) → Ω → ℝ :=
    Fin.addCases
      (fun k x => (U x (e k).1 (e k).2.2 (e k).2.1).re)
      (fun k x => (U x (e k).1 (e k).2.2 (e k).2.1).im)
  (p, c, A)

private lemma motherOS_gibbsWeight_eq {Ω : Type*} {d n : ℕ}
    (β : ℝ) (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
    (R_intra : Ω → Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ)
    (U : Ω → Fin n → Matrix (Fin d) (Fin d) ℂ) (xp xm : Ω) :
    Real.exp (-β * motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
        (doubleSplitConn (R_intra xp) (R_intra xm)) (doubleSplitField (U xp) (U xm))) =
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.osGibbsWeight
        (motherOSData β K_intra k_cross R_intra U).1
        (motherOSData β K_intra k_cross R_intra U).2.1
        (motherOSData β K_intra k_cross R_intra U).2.2 (xp, xm) := by
  let e : Fin (Fintype.card (Fin n × Fin d × Fin d)) ≃ Fin n × Fin d × Fin d :=
    (Fintype.equivFin (Fin n × Fin d × Fin d)).symm
  rw [motherEnergy_doubleSplit]
  unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.osGibbsWeight
    Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.osGibbsKernel
    Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.osRank1Kernel
    motherOSData
  dsimp only
  rw [← Real.exp_add, ← Real.exp_add]
  congr 1
  rw [Fin.sum_univ_add]
  simp only [Fin.addCases_left, Fin.addCases_right]
  rw [← Finset.sum_add_distrib]
  have hsum_e :
      (∑ k : Fin (Fintype.card (Fin n × Fin d × Fin d)),
          (2 * β * (k_cross (e k).1 : ℝ) *
              ((U xp (e k).1 (e k).2.2 (e k).2.1).re * (U xm (e k).1 (e k).2.2 (e k).2.1).re) +
           2 * β * (k_cross (e k).1 : ℝ) *
              ((U xp (e k).1 (e k).2.2 (e k).2.1).im * (U xm (e k).1 (e k).2.2 (e k).2.1).im))) =
        ∑ q : Fin n × Fin d × Fin d,
          2 * β * (k_cross q.1 : ℝ) * (star (U xp q.1 q.2.2 q.2.1) * U xm q.1 q.2.2 q.2.1).re := by
    refine Fintype.sum_equiv e _ _ fun k => ?_
    simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]
    ring
  rw [hsum_e, Fintype.sum_prod_type]
  simp_rw [Fintype.sum_prod_type]
  have hfact :
      (∑ i : Fin n, ∑ a : Fin d, ∑ b : Fin d,
          2 * β * (k_cross i : ℝ) * (star (U xp i b a) * U xm i b a).re) =
        2 * β * ∑ i : Fin n, (k_cross i : ℝ) *
          ∑ a : Fin d, ∑ b : Fin d, (star (U xp i b a) * U xm i b a).re := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp_rw [mul_assoc, ← Finset.mul_sum]
  rw [hfact]
  ring

/-- **Universal `d`-Dimensional Mother-Primitive OS Reflection Positivity (Dynamical Half-Space
Gauge Connections):** holds for EVERY `d`, EVERY finite half-space `Ω`, EVERY `β ≥ 0`, and EVERY
dynamical half-space gauge+matter configuration `(R_intra, U)` in temporal gauge (`R_cross = 1`). -/
theorem motherEnergy_gibbs_os_reflection_positive {Ω : Type*} [Fintype Ω] {d n : ℕ}
    (β : ℝ) (hβ : 0 ≤ β)
    (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
    (R_intra : Ω → Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ)
    (U : Ω → Fin n → Matrix (Fin d) (Fin d) ℂ) :
    let W : Ω → Ω → ℝ := fun xp xm =>
      Real.exp (-β * motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
        (doubleSplitConn (R_intra xp) (R_intra xm)) (doubleSplitField (U xp) (U xm)));
    (∀ xp xm : Ω, 0 ≤ W xp xm) ∧
    (∀ F : Ω → ℝ, 0 ≤ ∑ xp : Ω, ∑ xm : Ω, W xp xm * F xp * F xm) ∧
    (∀ F : Ω → ℂ,
      (∑ xp : Ω, ∑ xm : Ω, (W xp xm : ℂ) * star (F xp) * F xm).im = 0 ∧
      0 ≤ (∑ xp : Ω, ∑ xm : Ω, (W xp xm : ℂ) * star (F xp) * F xm).re) := by
  let D := motherOSData β K_intra k_cross R_intra U
  have hp : ∀ x : Ω, 0 ≤ D.1 x := fun _ => (Real.exp_pos _).le
  have hc : ∀ k, 0 ≤ D.2.1 k := by
    intro k
    refine Fin.addCases (fun j => ?_) (fun j => ?_) k
    · dsimp only [D, motherOSData]; simp only [Fin.addCases_left]; positivity
    · dsimp only [D, motherOSData]; simp only [Fin.addCases_right]; positivity
  have hos := Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.os_reflection_positivity_finite_gibbs
    D.1 hp D.2.1 hc D.2.2
  dsimp only
  have hWeq : ∀ xp xm : Ω,
      Real.exp (-β * motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
        (doubleSplitConn (R_intra xp) (R_intra xm)) (doubleSplitField (U xp) (U xm))) =
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.osGibbsWeight
        D.1 D.2.1 D.2.2 (xp, xm) :=
    motherOS_gibbsWeight_eq β K_intra k_cross R_intra U
  refine ⟨fun xp xm => by rw [hWeq]; exact hos.2.1 xp xm, fun F => ?_, fun F => ?_⟩
  · simp_rw [hWeq]; exact hos.2.2.2.1 F
  · simp_rw [hWeq]; exact hos.2.2.2.2.2 F

/-- **Transfer-Matrix Spectral Nonnegativity of `MotherPrimitive.motherEnergy` (Dynamical Gauge
Connections):** on any finite `N`-state half-space `Fin N`, the transfer matrix
`T_{ij} = exp(-β * motherEnergy ...)` with dynamical `(R_intra i, R_intra j)` is symmetric,
`PosSemidef`, has all spectral eigenvalues `≥ 0`, and has zero negative eigenvalues! -/
theorem motherEnergy_transfer_matrix_posSemidef {N d n : ℕ}
    (β : ℝ) (hβ : 0 ≤ β)
    (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
    (R_intra : Fin N → Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ)
    (U : Fin N → Fin n → Matrix (Fin d) (Fin d) ℂ) :
    let T : Matrix (Fin N) (Fin N) ℝ := Matrix.of fun xp xm =>
      Real.exp (-β * motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
        (doubleSplitConn (R_intra xp) (R_intra xm)) (doubleSplitField (U xp) (U xm)));
    Tᵀ = T ∧
    ∃ hPSD : T.PosSemidef,
      (∀ i : Fin N, 0 ≤ hPSD.isHermitian.eigenvalues i) ∧
      (∀ (μ : ℝ) (v : Fin N → ℝ), v ≠ 0 → T.mulVec v = μ • v → 0 ≤ μ) := by
  let D := motherOSData β K_intra k_cross R_intra U
  have hc : ∀ k, 0 ≤ D.2.1 k := by
    intro k
    refine Fin.addCases (fun j => ?_) (fun j => ?_) k
    · dsimp only [D, motherOSData]; simp only [Fin.addCases_left]; positivity
    · dsimp only [D, motherOSData]; simp only [Fin.addCases_right]; positivity
  have hspec := Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.os_transfer_matrix_nonneg_eigenvalues.2
    D.1 D.2.1 hc D.2.2
  have hTeq :
      (Matrix.of fun xp xm =>
        Real.exp (-β * motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
          (doubleSplitConn (R_intra xp) (R_intra xm)) (doubleSplitField (U xp) (U xm)))) =
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.osTransferMatrix
        D.1 D.2.1 D.2.2 := by
    ext xp xm
    exact motherOS_gibbsWeight_eq β K_intra k_cross R_intra U xp xm
  dsimp only
  rw [hTeq]
  exact hspec

private lemma fin_add_eq {n : ℕ} (x : Fin (n + n)) :
    (∃ i : Fin n, x = Fin.castAdd n i) ∨ (∃ j : Fin n, x = Fin.natAdd n j) := by
  by_cases h : x.1 < n
  · exact Or.inl ⟨⟨x.1, h⟩, Fin.ext rfl⟩
  · exact Or.inr ⟨⟨x.1 - n, by omega⟩, Fin.ext (by simp; omega)⟩

private lemma doubleSplit_u1_eq_mother {n : ℕ}
    (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
    (Ap Am : Twist n) (sp sm : State n) :
    twistedEnergy (doubleSplitCoupling K_intra k_cross)
        (doubleSplitTwist Ap Am) (doubleSplitU1State sp sm) =
      motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
        (doubleSplitConn (u1Connection Ap) (u1Connection Am))
        (doubleSplitField (fun i => u1Matrix (sp i)) (fun i => u1Matrix (sm i))) := by
  rw [← Foundation.Rung0.MotherSpine.motherEnergy_u1_eq_twistedEnergy]
  have hconn : u1Connection (doubleSplitTwist Ap Am) =
      doubleSplitConn (u1Connection Ap) (u1Connection Am) := by
    funext a b
    rcases fin_add_eq a with ⟨i, rfl⟩ | ⟨i, rfl⟩ <;>
      rcases fin_add_eq b with ⟨j, rfl⟩ | ⟨j, rfl⟩ <;>
      simp only [u1Connection, doubleSplitTwist, doubleSplitConn, Fin.addCases_left, Fin.addCases_right]
    · ext x y; fin_cases x; fin_cases y; simp
    · ext x y; fin_cases x; fin_cases y; simp
  have hfld : (fun a => u1Matrix (doubleSplitU1State sp sm a)) =
      doubleSplitField (fun i => u1Matrix (sp i)) (fun i => u1Matrix (sm i)) := by
    funext a
    rcases fin_add_eq a with ⟨i, rfl⟩ | ⟨i, rfl⟩ <;>
      simp only [doubleSplitU1State, doubleSplitField, Fin.addCases_left, Fin.addCases_right]
  rw [hconn, hfld]

private lemma doubleSplit_su2_eq_mother {n : ℕ}
    (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
    (Rp Rm : SU2Connection n) (sp sm : SU2State n) :
    su2TwistedEnergy (doubleSplitCoupling K_intra k_cross)
        (doubleSplitSU2Conn Rp Rm) (doubleSplitSU2State sp sm) =
      motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
        (doubleSplitConn
          (fun i j => (Rp i j : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i j => (Rm i j : Matrix (Fin 2) (Fin 2) ℂ)))
        (doubleSplitField (fun i => su2Matrix (sp i)) (fun i => su2Matrix (sm i))) := by
  rw [← Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy]
  have hconn : (fun a b => ((doubleSplitSU2Conn Rp Rm a b : SU2) : Matrix (Fin 2) (Fin 2) ℂ)) =
      doubleSplitConn
        (fun i j => (Rp i j : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i j => (Rm i j : Matrix (Fin 2) (Fin 2) ℂ)) := by
    funext a b
    rcases fin_add_eq a with ⟨i, rfl⟩ | ⟨i, rfl⟩ <;>
      rcases fin_add_eq b with ⟨j, rfl⟩ | ⟨j, rfl⟩ <;>
      simp only [doubleSplitSU2Conn, doubleSplitConn, Fin.addCases_left, Fin.addCases_right] <;> rfl
  have hfld : (fun a => su2Matrix (doubleSplitSU2State sp sm a)) =
      doubleSplitField (fun i => su2Matrix (sp i)) (fun i => su2Matrix (sm i)) := by
    funext a
    rcases fin_add_eq a with ⟨i, rfl⟩ | ⟨i, rfl⟩ <;>
      simp only [doubleSplitSU2State, doubleSplitField, Fin.addCases_left, Fin.addCases_right]
  rw [hconn, hfld]

/-- **Bridge 2 Headline Theorem (Module 46, `.rooted`):**
Instantiates Module 45's exact Osterwalder–Schrader reflection positivity and transfer-matrix
spectral positivity DIRECTLY on the `MotherPrimitive.motherEnergy` Gibbs measure with **dynamical**
half-space gauge connections `(R_intra xp, R_intra xm)` in temporal gauge (`R_cross = 1`) across:
1. Universal `d`-dimensional `MotherPrimitive.motherEnergy` (real & complex OS positivity +
   `PosSemidef` transfer matrix with zero negative eigenvalues);
2. `d = 1` Abelian `U(1)` sector (dynamical `SpineGauge.twistedEnergy` and zero-twist `Spine.energy`);
3. `d = 2` Non-Abelian `SU(2)` sector coupling `MotherSpine.su2TwistedEnergy`, intra-half
   `Mod40.wilsonYMAction`, and the 3 reflection-symmetric crossing `Mod40.wilsonPath` plaquette
   loops (`crossingPlaqLoop`, indexed by `Mod45.selfConjCrossingChairHex4` with `card = 3` and
   orientation reversal under `Mod45.refl01`) to the **exact same dynamical** doubled `SU(2)`
   connection `doubleSplitSU2Conn (R xp) (R xm)`! -/
theorem bridge2_mother_primitive_os_reflection_positivity_and_transfer_spectrum :
    -- (2a) Universal d-dimensional MotherPrimitive.motherEnergy OS positivity & transfer spectrum (dynamical R_intra)
    (∀ {Ω : Type} [Fintype Ω] {d n : ℕ} (β : ℝ), 0 ≤ β →
      ∀ (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
        (R_intra : Ω → Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ)
        (U : Ω → Fin n → Matrix (Fin d) (Fin d) ℂ),
      let W : Ω → Ω → ℝ := fun xp xm =>
        Real.exp (-β * motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
          (doubleSplitConn (R_intra xp) (R_intra xm)) (doubleSplitField (U xp) (U xm)));
      (∀ xp xm : Ω, 0 ≤ W xp xm) ∧
      (∀ F : Ω → ℝ, 0 ≤ ∑ xp : Ω, ∑ xm : Ω, W xp xm * F xp * F xm) ∧
      (∀ F : Ω → ℂ,
        (∑ xp : Ω, ∑ xm : Ω, (W xp xm : ℂ) * star (F xp) * F xm).im = 0 ∧
        0 ≤ (∑ xp : Ω, ∑ xm : Ω, (W xp xm : ℂ) * star (F xp) * F xm).re)) ∧
    (∀ {N d n : ℕ} (β : ℝ), 0 ≤ β →
      ∀ (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
        (R_intra : Fin N → Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ)
        (U : Fin N → Fin n → Matrix (Fin d) (Fin d) ℂ),
      let T : Matrix (Fin N) (Fin N) ℝ := Matrix.of fun xp xm =>
        Real.exp (-β * motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
          (doubleSplitConn (R_intra xp) (R_intra xm)) (doubleSplitField (U xp) (U xm)));
      Tᵀ = T ∧
      ∃ hPSD : T.PosSemidef,
        (∀ i : Fin N, 0 ≤ hPSD.isHermitian.eigenvalues i) ∧
        (∀ (μ : ℝ) (v : Fin N → ℝ), v ≠ 0 → T.mulVec v = μ • v → 0 ≤ μ)) ∧
    -- (2b) d = 1 Abelian U(1): dynamical SpineGauge.twistedEnergy & Spine.energy OS reflection positivity
    (∀ {Ω : Type} [Fintype Ω] {n : ℕ} (β : ℝ), 0 ≤ β →
      ∀ (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
        (A_intra : Ω → Twist n) (s : Ω → State n),
      let W_tw : Ω → Ω → ℝ := fun xp xm =>
        Real.exp (-β * twistedEnergy (doubleSplitCoupling K_intra k_cross)
          (doubleSplitTwist (A_intra xp) (A_intra xm)) (doubleSplitU1State (s xp) (s xm)));
      let W_sp : Ω → Ω → ℝ := fun xp xm =>
        Real.exp (-β * energy (doubleSplitCoupling K_intra k_cross)
          (doubleSplitU1State (s xp) (s xm)));
      (∀ F : Ω → ℝ, 0 ≤ ∑ xp : Ω, ∑ xm : Ω, W_tw xp xm * F xp * F xm) ∧
      (∀ F : Ω → ℂ,
        (∑ xp : Ω, ∑ xm : Ω, (W_tw xp xm : ℂ) * star (F xp) * F xm).im = 0 ∧
        0 ≤ (∑ xp : Ω, ∑ xm : Ω, (W_tw xp xm : ℂ) * star (F xp) * F xm).re) ∧
      (∀ F : Ω → ℝ, 0 ≤ ∑ xp : Ω, ∑ xm : Ω, W_sp xp xm * F xp * F xm) ∧
      (∀ F : Ω → ℂ,
        (∑ xp : Ω, ∑ xm : Ω, (W_sp xp xm : ℂ) * star (F xp) * F xm).im = 0 ∧
        0 ≤ (∑ xp : Ω, ∑ xm : Ω, (W_sp xp xm : ℂ) * star (F xp) * F xm).re)) ∧
    -- (2c) d = 2 Non-Abelian SU(2): shared dynamical R coupling su2TwistedEnergy, intra-half wilsonYMAction,
    -- and crossing chair-hexagon Mod40.wilsonPath plaquettes (indexed by selfConjCrossingChairHex4)
    (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.selfConjCrossingChairHex4.card = 3 ∧
     (∀ t ∈ Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.selfConjCrossingChairHex4,
       (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.refl01 t.1,
        Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.refl01 t.2.1,
        Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.refl01 t.2.2) =
         (t.2.2, t.2.1, t.1)) ∧
     ∀ {Ω P_intra : Type} [Fintype Ω] [Fintype P_intra] {n : ℕ} (β β_intra β_g : ℝ),
       0 ≤ β → 0 ≤ β_g →
       ∀ (K_intra : Coupling (Fin n)) (k_cross : Fin n → NNReal)
         (R : Ω → SU2Connection n) (s : Ω → SU2State n)
         (intraPlaq : P_intra → List ((Fin n × Fin n) × Bool))
         (u v : (Fin 5 × Fin 5 × Fin 5) → Fin n)
         (halfPlaq : (Fin 5 × Fin 5 × Fin 5) → List ((Fin n × Fin n) × Bool)),
       (∀ t xp xm,
         Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
             (fun p => doubleSplitSU2Conn (R xp) (R xm) p.1 p.2)
             (crossingPlaqLoop (u t) (v t) (halfPlaq t)) =
           Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
               (fun p => R xp p.1 p.2) (halfPlaq t) *
             (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
               (fun p => R xm p.1 p.2) (halfPlaq t))⁻¹) ∧
       (∀ t,
         (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
             Prod.fst Prod.snd (u t) (v t) (halfPlaq t) →
           Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.IsValidPath
             Prod.fst Prod.snd (Fin.castAdd n (u t)) (Fin.castAdd n (u t))
             (crossingPlaqLoop (u t) (v t) (halfPlaq t))) ∧
         (crossingPlaqLoop (u t) (v t) (halfPlaq t)).length = 2 * (halfPlaq t).length + 2) ∧
       let W_ym : Ω → Ω → ℝ := fun xp xm =>
         Real.exp (-β * su2TwistedEnergy (doubleSplitCoupling K_intra k_cross)
             (doubleSplitSU2Conn (R xp) (R xm)) (doubleSplitSU2State (s xp) (s xm)) -
           Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonYMAction β_intra
             (fun p => R xp p.1 p.2) intraPlaq -
           Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonYMAction β_intra
             (fun p => R xm p.1 p.2) intraPlaq -
           β_g * ∑ t ∈ Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.selfConjCrossingChairHex4,
             Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPlaquetteEnergy
               (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
                 (fun p => doubleSplitSU2Conn (R xp) (R xm) p.1 p.2)
                 (crossingPlaqLoop (u t) (v t) (halfPlaq t))));
       (∀ xp xm : Ω, 0 ≤ W_ym xp xm) ∧
       (∀ F : Ω → ℝ, 0 ≤ ∑ xp : Ω, ∑ xm : Ω, W_ym xp xm * F xp * F xm) ∧
       (∀ F : Ω → ℂ,
         (∑ xp : Ω, ∑ xm : Ω, (W_ym xp xm : ℂ) * star (F xp) * F xm).im = 0 ∧
         0 ≤ (∑ xp : Ω, ∑ xm : Ω, (W_ym xp xm : ℂ) * star (F xp) * F xm).re)) := by
  refine ⟨fun β hβ K_intra k_cross R_intra U =>
      motherEnergy_gibbs_os_reflection_positive β hβ K_intra k_cross R_intra U,
    fun β hβ K_intra k_cross R_intra U =>
      motherEnergy_transfer_matrix_posSemidef β hβ K_intra k_cross R_intra U,
    ?_, ?_⟩
  · intro Ω _ n β hβ K_intra k_cross A_intra s
    have htw := motherEnergy_gibbs_os_reflection_positive β hβ K_intra k_cross
      (fun x => u1Connection (A_intra x)) (fun x i => u1Matrix (s x i))
    have htw_eq : ∀ xp xm : Ω,
        twistedEnergy (doubleSplitCoupling K_intra k_cross)
          (doubleSplitTwist (A_intra xp) (A_intra xm)) (doubleSplitU1State (s xp) (s xm)) =
        motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
          (doubleSplitConn (u1Connection (A_intra xp)) (u1Connection (A_intra xm)))
          (doubleSplitField (fun i => u1Matrix (s xp i)) (fun i => u1Matrix (s xm i))) :=
      fun xp xm => doubleSplit_u1_eq_mother K_intra k_cross (A_intra xp) (A_intra xm) (s xp) (s xm)
    have hsp := motherEnergy_gibbs_os_reflection_positive β hβ K_intra k_cross
      (fun _ => u1Connection (fun _ _ => 0)) (fun x i => u1Matrix (s x i))
    have hsp_eq : ∀ xp xm : Ω,
        energy (doubleSplitCoupling K_intra k_cross) (doubleSplitU1State (s xp) (s xm)) =
        motherEnergy (Kr (doubleSplitCoupling K_intra k_cross))
          (doubleSplitConn (u1Connection (fun _ _ => 0)) (u1Connection (fun _ _ => 0)))
          (doubleSplitField (fun i => u1Matrix (s xp i)) (fun i => u1Matrix (s xm i))) := by
      intro xp xm
      have h0 : doubleSplitTwist (fun _ _ : Fin n => (0 : Real.Angle))
          (fun _ _ : Fin n => (0 : Real.Angle)) = fun _ _ => 0 := by
        funext a b
        rcases fin_add_eq a with ⟨i, rfl⟩ | ⟨i, rfl⟩ <;>
          rcases fin_add_eq b with ⟨j, rfl⟩ | ⟨j, rfl⟩ <;>
          simp only [doubleSplitTwist, Fin.addCases_left, Fin.addCases_right]
      rw [← Foundation.Rung0.SpineGauge.twistedEnergy_zero, ← h0]
      exact doubleSplit_u1_eq_mother K_intra k_cross (fun _ _ => 0) (fun _ _ => 0) (s xp) (s xm)
    dsimp only
    simp_rw [htw_eq, hsp_eq]
    exact ⟨htw.2.1, htw.2.2, hsp.2.1, hsp.2.2⟩
  · have hcls := Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.chairHex4_reflection_classification
    refine ⟨hcls.2.1.2.2.1, fun t ht => (hcls.2.2.2.2.1 t ht).1, ?_⟩
    intro Ω P_intra _ _ n β β_intra β_g hβ hβg K_intra k_cross R s intraPlaq u v halfPlaq
    refine ⟨fun t xp xm => wilsonPath_crossingPlaqLoop (R xp) (R xm) (u t) (v t) (halfPlaq t),
      fun t => ⟨isValidPath_crossingPlaqLoop, crossingPlaqLoop_length (u t) (v t) (halfPlaq t)⟩, ?_⟩
    -- Define the half-plaquette holonomies H_hex directly from the shared dynamical SU(2) connection R
    -- via Mod40.wilsonPath, and pack the matter + crossing-plaquette cross-plane terms into one
    -- complex operator family for `os_complex_coupling_reflection_positivity`.
    let S_hex := Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.selfConjCrossingChairHex4
    let H_hex : (Fin 5 × Fin 5 × Fin 5) → Ω → SU2 := fun t x =>
      Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
        (fun p => R x p.1 p.2) (halfPlaq t)
    let I_mat := Fin n × Fin 2 × Fin 2
    let I_hex := S_hex × Fin 2 × Fin 2
    let m₁ := Fintype.card I_mat
    let m₂ := Fintype.card I_hex
    let e₁ : Fin m₁ ≃ I_mat := (Fintype.equivFin I_mat).symm
    let e₂ : Fin m₂ ≃ I_hex := (Fintype.equivFin I_hex).symm
    let p : Ω → ℝ := fun x =>
      Real.exp (-β * su2TwistedEnergy K_intra (R x) (s x) -
        Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonYMAction β_intra
          (fun p => R x p.1 p.2) intraPlaq -
        β_g * (S_hex.card : ℝ))
    let c : Fin (m₁ + m₂) → ℝ :=
      Fin.addCases (fun k => 2 * β * (k_cross (e₁ k).1 : ℝ)) (fun _ => β_g)
    let B : Fin (m₁ + m₂) → Ω → ℂ :=
      Fin.addCases
        (fun k x => su2Matrix (s x (e₁ k).1) (e₁ k).2.2 (e₁ k).2.1)
        (fun k x => (H_hex (e₂ k).1.1 x).1 (e₂ k).2.2 (e₂ k).2.1)
    have hp : ∀ x : Ω, 0 ≤ p x := fun _ => (Real.exp_pos _).le
    have hc : ∀ k : Fin (m₁ + m₂), 0 ≤ c k := by
      intro k
      refine Fin.addCases (fun j => ?_) (fun j => ?_) k
      · dsimp only [c]; simp only [Fin.addCases_left]; positivity
      · dsimp only [c]; simp only [Fin.addCases_right]; exact hβg
    have hos := Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.os_complex_coupling_reflection_positivity
      p hp c hc B
    have hWeq : ∀ xp xm : Ω,
        Real.exp (-β * su2TwistedEnergy (doubleSplitCoupling K_intra k_cross)
            (doubleSplitSU2Conn (R xp) (R xm)) (doubleSplitSU2State (s xp) (s xm)) -
          Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonYMAction β_intra
            (fun p => R xp p.1 p.2) intraPlaq -
          Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonYMAction β_intra
            (fun p => R xm p.1 p.2) intraPlaq -
          β_g * ∑ t ∈ S_hex,
            Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPlaquetteEnergy
              (Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
                (fun p => doubleSplitSU2Conn (R xp) (R xm) p.1 p.2)
                (crossingPlaqLoop (u t) (v t) (halfPlaq t)))) =
        p xp * p xm * Real.exp (∑ k : Fin (m₁ + m₂), c k * (star (B k xp) * B k xm).re) := by
      intro xp xm
      have hloop : ∀ t : Fin 5 × Fin 5 × Fin 5,
          Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPath
              (fun p => doubleSplitSU2Conn (R xp) (R xm) p.1 p.2)
              (crossingPlaqLoop (u t) (v t) (halfPlaq t)) =
            H_hex t xp * (H_hex t xm)⁻¹ :=
        fun t => wilsonPath_crossingPlaqLoop (R xp) (R xm) (u t) (v t) (halfPlaq t)
      simp_rw [hloop]
      rw [doubleSplit_su2_eq_mother, motherEnergy_doubleSplit,
        Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy,
        Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy]
      dsimp only [p]
      rw [← Real.exp_add, ← Real.exp_add]
      congr 1
      rw [Fin.sum_univ_add]
      simp only [c, B, Fin.addCases_left, Fin.addCases_right]
      have hmat :
          (∑ k : Fin m₁, 2 * β * (k_cross (e₁ k).1 : ℝ) *
              (star (su2Matrix (s xp (e₁ k).1) (e₁ k).2.2 (e₁ k).2.1) *
               su2Matrix (s xm (e₁ k).1) (e₁ k).2.2 (e₁ k).2.1).re) =
            2 * β * ∑ i : Fin n, (k_cross i : ℝ) *
              ∑ a : Fin 2, ∑ b : Fin 2,
                (star (su2Matrix (s xp i) b a) * su2Matrix (s xm i) b a).re := by
        rw [Fintype.sum_equiv e₁ _
          (fun q : I_mat => 2 * β * (k_cross q.1 : ℝ) *
            (star (su2Matrix (s xp q.1) q.2.2 q.2.1) * su2Matrix (s xm q.1) q.2.2 q.2.1).re)
          (fun _ => rfl)]
        rw [Fintype.sum_prod_type]
        simp_rw [Fintype.sum_prod_type]
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        simp_rw [mul_assoc, ← Finset.mul_sum]
      have hhex :
          (∑ k : Fin m₂, β_g *
              (star ((H_hex (e₂ k).1.1 xp).1 (e₂ k).2.2 (e₂ k).2.1) *
               (H_hex (e₂ k).1.1 xm).1 (e₂ k).2.2 (e₂ k).2.1).re) =
            β_g * ∑ t ∈ S_hex, ((H_hex t xp * (H_hex t xm)⁻¹).1.trace).re := by
        rw [Fintype.sum_equiv e₂ _
          (fun q : I_hex => β_g *
            (star ((H_hex q.1.1 xp).1 q.2.2 q.2.1) * (H_hex q.1.1 xm).1 q.2.2 q.2.1).re)
          (fun _ => rfl)]
        rw [Fintype.sum_prod_type]
        simp_rw [Fintype.sum_prod_type, ← Finset.mul_sum]
        congr 1
        rw [Finset.univ_eq_attach, Finset.sum_attach S_hex
          (fun t => ∑ a : Fin 2, ∑ b : Fin 2,
            (star ((H_hex t xp).1 b a) * (H_hex t xm).1 b a).re)]
        refine Finset.sum_congr rfl fun t _ => ?_
        rw [← re_trace_conjTranspose_mul]
        have htr : ((H_hex t xp * (H_hex t xm)⁻¹).1.trace).re =
            (Matrix.trace (((H_hex t xp).1)ᴴ * (H_hex t xm).1)).re := by
          change (Matrix.trace ((H_hex t xp).1 * ((H_hex t xm)⁻¹ : SU2).1)).re = _
          rw [su2_inv_eq_star_mat (H_hex t xm), Matrix.trace_mul_comm,
            re_trace_conjTranspose_mul_symm]
        rw [htr]
      have hwilson :
          (∑ t ∈ S_hex,
              Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPlaquetteEnergy
                (H_hex t xp * (H_hex t xm)⁻¹)) =
            2 * (S_hex.card : ℝ) -
              ∑ t ∈ S_hex, ((H_hex t xp * (H_hex t xm)⁻¹).1.trace).re := by
        unfold Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler.wilsonPlaquetteEnergy
        rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, mul_comm]
      rw [hmat, hhex, hwilson]
      ring
    dsimp only
    dsimp only [S_hex] at hWeq
    simp_rw [hWeq]
    exact hos

end Bridge2MotherOSReflectionPositivity

/-! ## Bridge 3: Emergent 3D Diamond Acoustic, Zero-Kleinman & Conformal-Sakharov Metrics from `Spine.energy` / `MotherPrimitive.motherEnergy` -/

section Bridge3EmergentDiamondMetrics

/-- Symmetric star coupling on `Fin (z + 1)` linking center `0` to leaf `a.succ` with per-direction
weight `w a / 2` (so the ordered double sum in `Spine.energy` assigns total weight `w a` to bond `a`). -/
def starBondCoupling {z : ℕ} (w : Fin z → NNReal) : Coupling (Fin (z + 1)) :=
  Fin.cases
    (Fin.cases 0 (fun a => w a / 2))
    (fun a => Fin.cases (w a / 2) (fun _ => 0))

/-- Plane-wave phases on a `z`-bond star `Fin (z + 1)` (`0 ↦ 0`, `a.succ ↦ ⟪q, δ a⟫`). -/
def starPlaneWavePhase {z : ℕ} (δ : Fin z → Foundation.Rung2.CoherenceSelection.E3)
    (q : Foundation.Rung2.CoherenceSelection.E3) : Fin (z + 1) → ℝ :=
  Fin.cases 0 (fun a => inner ℝ q (δ a))

/-- 5-site diamond nearest-neighbor star phase profile with wavevector `v : Fin 3 → ℝ`, internal
optical sublattice shift `ϕ : ℝ`, and amplitude parameter `t : ℝ`. -/
def diamondNNStarPhase (v : Fin 3 → ℝ) (ϕ t : ℝ) : Fin 5 → ℝ :=
  Fin.cases (t * ϕ)
    (fun a => t * ∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ)

/-- 11-site `4-NN + 6-NNN` diamond star coupling on `Fin ((4 + 6) + 1)` with uniform NN backbone
`(1/2) K_nn` and 6 FCC NNN bond weights `J : Fin 6 → NNReal`. -/
def diamondNNNNNCoupling (K_nn : NNReal) (J : Fin 6 → NNReal) : Coupling (Fin ((4 + 6) + 1)) :=
  starBondCoupling (Fin.addCases (m := 4) (n := 6) (fun _ : Fin 4 => K_nn / 2) J)

/-- 11-site `4-NN + 6-NNN` diamond star phase profile for wavevector `v : Fin 3 → ℝ`. -/
def diamondNNNNNPhase (v : Fin 3 → ℝ) (t : ℝ) : Fin ((4 + 6) + 1) → ℝ :=
  Fin.cases 0
    (Fin.addCases (m := 4) (n := 6)
      (fun a : Fin 4 =>
        t * ∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ)
      (fun m : Fin 6 =>
        t * dotProduct v (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)))

/-- Conformal-amplitude `U(1)` spine state `a_i = exp(σ_i)`, phase `θ_i`. -/
def conformalSpineState {n : ℕ} (σ θ : Fin n → ℝ) : State n :=
  fun i => ⟨(θ i : Real.Angle), ⟨Real.exp (σ i), (Real.exp_pos (σ i)).le⟩⟩

private lemma energy_starBondCoupling {z : ℕ} (w : Fin z → NNReal) (φ : Fin (z + 1) → ℝ) :
    energy (starBondCoupling w) (unitState φ) =
      - ∑ a : Fin z, (w a : ℝ) * Real.cos (φ a.succ - φ 0) := by
  unfold energy starBondCoupling unitState Kr
  rw [Fin.sum_univ_succ]
  simp_rw [Fin.sum_univ_succ]
  simp only [Fin.cases_zero, Fin.cases_succ, NNReal.coe_zero, NNReal.coe_one, NNReal.coe_div,
    NNReal.coe_ofNat, zero_mul, zero_add, add_zero, mul_one, Finset.sum_const_zero,
    ← Real.Angle.coe_sub, Real.Angle.cos_coe]
  congr 1
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [show φ 0 - φ a.succ = -(φ a.succ - φ 0) by ring, Real.cos_neg]
  ring

private lemma neg_sum_cos_first_second_deriv {ι : Type*} [Fintype ι]
    (w c : ι → ℝ) :
    (∀ t : ℝ, HasDerivAt (fun s : ℝ => - ∑ i : ι, w i * Real.cos (s * c i))
        (∑ i : ι, w i * c i * Real.sin (t * c i)) t) ∧
    HasDerivAt (fun t : ℝ => ∑ i : ι, w i * c i * Real.sin (t * c i))
      (∑ i : ι, w i * c i ^ 2) 0 := by
  constructor
  · intro t
    have hterm : ∀ i : ι, HasDerivAt (fun s : ℝ => w i * Real.cos (s * c i))
        (-(w i * c i * Real.sin (t * c i))) t := by
      intro i
      have h1 := (((hasDerivAt_id t).mul_const (c i)).cos).const_mul (w i)
      convert h1 using 1
      simp only [id_eq]; ring
    have hsum := (HasDerivAt.fun_sum (u := Finset.univ) fun i _ => hterm i).neg
    convert hsum using 1
    rw [Finset.sum_neg_distrib, neg_neg]
  · have hterm : ∀ i : ι, HasDerivAt (fun t : ℝ => w i * c i * Real.sin (t * c i))
        (w i * c i ^ 2) 0 := by
      intro i
      have h1 := (((hasDerivAt_id (0 : ℝ)).mul_const (c i)).sin).const_mul (w i * c i)
      convert h1 using 1
      simp; ring
    exact HasDerivAt.fun_sum (u := Finset.univ) fun i _ => hterm i

private lemma diamondAffineTensor_quad (K : Fin 4 → ℝ) (v : Fin 3 → ℝ) :
    dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor K *ᵥ v) =
      ∑ a : Fin 4, K a * (∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) ^ 2 := by
  simp only [Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor, dotProduct, Matrix.mulVec,
    Matrix.of_apply, Fin.sum_univ_three, Fin.sum_univ_four]
  ring

private lemma diamondRelaxed_completion_of_squares (K : Fin 4 → ℝ)
    (hS : Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode K ≠ 0)
    (v : Fin 3 → ℝ) (ϕ : ℝ) :
    (∑ a : Fin 4, K a *
        ((∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) - ϕ) ^ 2) =
      dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric K *ᵥ v) +
      Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode K *
        (ϕ - dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondDipole K) v /
          Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode K) ^ 2 := by
  have h1 :
      dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric K *ᵥ v) =
        dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor K *ᵥ v) -
        (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondDipole K) v) ^ 2 /
          Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode K := by
    simp only [Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric,
      Foundation.Rung2.DiamondEmergentMetric.diamondBondDipole,
      Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor,
      dotProduct, Matrix.mulVec, Matrix.of_apply, Fin.sum_univ_three]
    field_simp [hS]
    ring
  rw [h1, diamondAffineTensor_quad]
  simp only [Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode,
    Foundation.Rung2.DiamondEmergentMetric.diamondBondDipole, dotProduct,
    Fin.sum_univ_three, Fin.sum_univ_four] at hS ⊢
  field_simp [hS]
  ring

private lemma diamondRelaxed_uniform_quad (K₀ : ℝ) (v : Fin 3 → ℝ) :
    dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric
        (fun _ => K₀) *ᵥ v) = 4 * K₀ * dotProduct v v := by
  have hdip : ∀ μ : Fin 3,
      Foundation.Rung2.DiamondEmergentMetric.diamondBondDipole (fun _ => K₀) μ = 0 := by
    intro μ
    fin_cases μ <;>
      simp [Foundation.Rung2.DiamondEmergentMetric.diamondBondDipole,
        Foundation.Rung2.DiamondEmergentMetric.diamondBondVec, Foundation.Rung2.δ,
        Fin.sum_univ_four]
  have haff : Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor (fun _ => K₀) =
      (4 * K₀) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
    ext μ ν
    fin_cases μ <;> fin_cases ν <;>
      simp [Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor,
        Foundation.Rung2.DiamondEmergentMetric.diamondBondVec, Foundation.Rung2.δ,
        Fin.sum_univ_four] <;> ring
  have hrel : Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric (fun _ => K₀) =
      (4 * K₀) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
    ext μ ν
    simp [Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric, hdip, haff]
  rw [hrel, Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_smul, smul_eq_mul]

/-- **Bridge 3 Headline Theorem (Module 46, `.rooted`):**
Roots the entire emergent 3D diamond geometry / gravity / elasticity tower (`CoherenceSelection`,
`Mod29B`, `Mod28`, `Mod37`, `Mod32`, `Mod38`) directly in `Spine.energy` (`= d = 1`
`MotherPrimitive.motherEnergy`):
1. **(3a) `CoherenceSelection` Star Bridge:** `Spine.energy = motherEnergy = planeWaveEnergy` and
   `Spine.phaseDrift 0 = 2 * Spine.canonPhaseFlow 0 = planeWaveCurrent`;
2. **(3b) `Mod29B` & `Mod28` Emergent Diamond Acoustic Metric:** the exact 2nd variation of
   `Spine.energy` on the 5-site diamond NN star recovers `vᵀ diamondAffineTensor v` at `ϕ = 0`,
   minimizes over `ϕ` to `vᵀ diamondRelaxedAcousticMetric v`, and at uniform `K₀ > 0` defines
   `Mod28.minkowskiInvMetric (diamondAcousticPhaseSpeed I₀ K₀ a_lat) 2`'s exact null cone;
3. **(3c) `Mod37` Zero-Kleinman 6D Metric Span:** the exact 2nd variation of `Spine.energy` on the
   11-site `4-NN + 6-NNN` diamond star equals `vᵀ combinedDiamondMetric v`, realizing every
   symmetric `3 × 3` stiffness tensor in the positive FCC cone (`nnnWeightsOfSym M ≥ 0`);
4. **(3d) `Mod32` & `Mod38` Conformal-Amplitude Sakharov Gravity:** `(1/2)` of the 2nd variation of
   `Spine.energy` on conformal states `a_i = exp(σ_i)` obeys Module 32's exact conformal-potential
   substitution identity (`conformalEffectivePotential`) and directly feeds Module 38's 1-loop
   `log det` derivative `sakharovInducedCoshAction`. -/
theorem bridge3_emergent_diamond_acoustic_zero_kleinman_and_sakharov_from_spine :
    -- (3a) CoherenceSelection planeWaveEnergy & planeWaveCurrent from Spine.energy / motherEnergy
    (∀ {z : ℕ} (δ : Fin z → Foundation.Rung2.CoherenceSelection.E3) (k : NNReal)
      (q : Foundation.Rung2.CoherenceSelection.E3),
      energy (starBondCoupling (fun _ => k)) (unitState (starPlaneWavePhase δ q)) =
        Foundation.Rung2.CoherenceSelection.planeWaveEnergy δ (k : ℝ) q ∧
      motherEnergy (Kr (starBondCoupling (fun _ => k))) (u1Connection (fun _ _ => 0))
          (fun i => u1Matrix (unitState (starPlaneWavePhase δ q) i)) =
        Foundation.Rung2.CoherenceSelection.planeWaveEnergy δ (k : ℝ) q ∧
      phaseDrift (starBondCoupling (fun _ => k)) (unitState (starPlaneWavePhase δ q)) 0 =
        Foundation.Rung2.CoherenceSelection.planeWaveCurrent δ (k : ℝ) q ∧
      2 * canonPhaseFlow (starBondCoupling (fun _ => k)) 0 0
          (unitState (starPlaneWavePhase δ q)) 0 =
        Foundation.Rung2.CoherenceSelection.planeWaveCurrent δ (k : ℝ) q) ∧
    -- (3b) Mod29B affine & relaxed diamond acoustic metric + Mod28 Minkowski null cone from Spine.energy
    (∀ (K : Fin 4 → NNReal) (v : Fin 3 → ℝ) (ϕ : ℝ),
      let Kr4 : Fin 4 → ℝ := fun a => (K a : ℝ);
      let E : ℝ → ℝ := fun t => energy (starBondCoupling K) (unitState (diamondNNStarPhase v ϕ t));
      let E' : ℝ → ℝ := fun t => ∑ a : Fin 4, Kr4 a *
        ((∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) - ϕ) *
        Real.sin (t * ((∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) - ϕ));
      (∀ t : ℝ, HasDerivAt E (E' t) t) ∧
      HasDerivAt E' (∑ a : Fin 4, Kr4 a *
        ((∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) - ϕ) ^ 2) 0 ∧
      (ϕ = 0 → HasDerivAt E'
        (dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor Kr4 *ᵥ v)) 0) ∧
      (0 < Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode Kr4 →
        dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric Kr4 *ᵥ v) ≤
          ∑ a : Fin 4, Kr4 a *
            ((∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) - ϕ) ^ 2 ∧
        (ϕ = dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondDipole Kr4) v /
              Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode Kr4 →
          HasDerivAt E'
            (dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric Kr4 *ᵥ v)) 0))) ∧
    (∀ (I₀ : ℝ) (K₀ : NNReal) (a_lat ω : ℝ) (v : Fin 3 → ℝ),
      0 < I₀ → 0 < (K₀ : ℝ) → 0 < a_lat →
      let c := Foundation.Rung2.DiamondEmergentMetric.diamondAcousticPhaseSpeed I₀ (K₀ : ℝ) a_lat;
      (a_lat ^ 2 / (2 * I₀)) *
          dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric
            (fun _ => (K₀ : ℝ)) *ᵥ v) = c ^ 2 * dotProduct v v ∧
      (dotProduct ![ω, v 0, v 1, v 2]
          (Foundation.Rung0.InertialWaveMinkowski.minkowskiInvMetric c 2 *ᵥ ![ω, v 0, v 1, v 2]) = 0 ↔
        ω ^ 2 = c ^ 2 * dotProduct v v)) ∧
    -- (3c) Mod37 Zero-Kleinman 4-NN + 6-NNN combinedDiamondMetric from 11-site Spine.energy
    (∀ (K_nn : NNReal) (J : Fin 6 → NNReal) (v : Fin 3 → ℝ),
      let E : ℝ → ℝ := fun t => energy (diamondNNNNNCoupling K_nn J) (unitState (diamondNNNNNPhase v t));
      ∃ E' : ℝ → ℝ,
        (∀ t : ℝ, HasDerivAt E (E' t) t) ∧
        HasDerivAt E'
          (dotProduct v
            (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.combinedDiamondMetric
              (K_nn : ℝ) (fun m => (J m : ℝ)) *ᵥ v)) 0) ∧
    (∀ (M : Matrix (Fin 3) (Fin 3) ℝ), Mᵀ = M →
      ∀ (hpos : ∀ m : Fin 6, 0 ≤ Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.nnnWeightsOfSym M m),
      let J : Fin 6 → NNReal := fun m =>
        ⟨Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.nnnWeightsOfSym M m,
          hpos m⟩;
      ∀ v : Fin 3 → ℝ,
        ∃ E' : ℝ → ℝ,
          (∀ t : ℝ, HasDerivAt
            (fun s => energy (diamondNNNNNCoupling 0 J) (unitState (diamondNNNNNPhase v s)))
            (E' t) t) ∧
          HasDerivAt E' (dotProduct v (M *ᵥ v)) 0) ∧
    -- (3d) Mod32 + Mod38 Conformal-amplitude Spine.energy second variation & 1-loop log det Sakharov bridge
    (∀ {n : ℕ} (K : Coupling (Fin n)), (∀ i j, K i j = K j i) →
      ∀ (σ θ : Fin n → ℝ),
      let E : ℝ → ℝ := fun t => (1 / 2 : ℝ) * energy K (conformalSpineState σ (fun i => t * θ i));
      let ψ : Fin n → ℝ := fun i => Real.exp (σ i) * θ i;
      ∃ E' : ℝ → ℝ,
        (∀ t : ℝ, HasDerivAt E (E' t) t) ∧
        HasDerivAt E'
          ((1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, Kr K i j * (ψ i - ψ j) ^ 2 +
            ∑ i : Fin n,
              Foundation.Rung2.SakharovInducedConformalGravity.conformalEffectivePotential
                (Kr K) (fun k => Real.exp (σ k)) i * (ψ i) ^ 2) 0 ∧
        (∀ (A : Matrix (Fin n) (Fin n) ℝ) (S₀ : ℝ), 0 < A.det → (∀ i, A⁻¹ i i = S₀) →
          HasDerivAt
            (fun ε : ℝ => (1 / 2 : ℝ) * Real.log
              (A + ε • Matrix.diagonal
                (Foundation.Rung2.SakharovInducedConformalGravity.conformalEffectivePotential
                  (Kr K) (fun k => Real.exp (σ k)))).det)
            (Foundation.Rung2.SakharovInducedConformalGravity.sakharovInducedCoshAction
              S₀ (Kr K) σ) 0)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (3a) CoherenceSelection
    intro z δ k q
    have hE : energy (starBondCoupling (fun _ => k)) (unitState (starPlaneWavePhase δ q)) =
        Foundation.Rung2.CoherenceSelection.planeWaveEnergy δ (k : ℝ) q := by
      rw [energy_starBondCoupling]
      unfold Foundation.Rung2.CoherenceSelection.planeWaveEnergy starPlaneWavePhase
      simp only [Fin.cases_zero, Fin.cases_succ, sub_zero, ← Finset.mul_sum, neg_mul]
    have hM : motherEnergy (Kr (starBondCoupling (fun _ => k))) (u1Connection (fun _ _ => 0))
        (fun i => u1Matrix (unitState (starPlaneWavePhase δ q) i)) =
        Foundation.Rung2.CoherenceSelection.planeWaveEnergy δ (k : ℝ) q := by
      rw [Foundation.Rung0.MotherSpine.motherEnergy_u1_zero_eq_spine, hE]
    have hP : phaseDrift (starBondCoupling (fun _ => k)) (unitState (starPlaneWavePhase δ q)) 0 =
        Foundation.Rung2.CoherenceSelection.planeWaveCurrent δ (k : ℝ) q := by
      unfold phaseDrift starBondCoupling unitState starPlaneWavePhase Kr
        Foundation.Rung2.CoherenceSelection.planeWaveCurrent
      rw [Fin.sum_univ_succ]
      simp only [Fin.cases_zero, Fin.cases_succ, NNReal.coe_zero, NNReal.coe_one, NNReal.coe_div,
        NNReal.coe_ofNat, add_zero, zero_mul, zero_add, mul_one, ← Real.Angle.coe_sub,
        Real.Angle.sin_coe, zero_sub, Real.sin_neg]
      rw [Finset.mul_sum, ← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun a _ => by ring
    have hsym : ∀ i j : Fin (z + 1),
        starBondCoupling (fun _ => k) i j = starBondCoupling (fun _ => k) j i := by
      intro i j
      refine Fin.cases ?_ (fun a => ?_) i <;> refine Fin.cases ?_ (fun b => ?_) j <;>
        simp [starBondCoupling]
    have hC : 2 * canonPhaseFlow (starBondCoupling (fun _ => k)) 0 0
        (unitState (starPlaneWavePhase δ q)) 0 =
        Foundation.Rung2.CoherenceSelection.planeWaveCurrent δ (k : ℝ) q := by
      rw [Foundation.Rung0.Spine.canonPhaseFlow_symm_eq_half_phaseDrift _ hsym, hP]; ring
    exact ⟨hE, hM, hP, hC⟩
  · -- (3b) Mod29B affine & relaxed metrics
    intro K v ϕ
    dsimp only
    let Kr4 : Fin 4 → ℝ := fun a => (K a : ℝ)
    let c : Fin 4 → ℝ := fun a =>
      (∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) - ϕ
    have hE_eq : (fun t : ℝ => energy (starBondCoupling K) (unitState (diamondNNStarPhase v ϕ t))) =
        fun t : ℝ => - ∑ a : Fin 4, Kr4 a * Real.cos (t * c a) := by
      funext t
      rw [energy_starBondCoupling]
      congr 1
      refine Finset.sum_congr rfl fun a _ => ?_
      simp only [diamondNNStarPhase, Fin.cases_zero, Fin.cases_succ, Kr4, c]
      congr 2; ring
    have hd := neg_sum_cos_first_second_deriv Kr4 c
    refine ⟨fun t => by rw [hE_eq]; exact hd.1 t, hd.2, ?_, ?_⟩
    · intro hϕ0
      subst hϕ0
      have hquad : (∑ a : Fin 4, Kr4 a * c a ^ 2) =
          dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor Kr4 *ᵥ v) := by
        rw [diamondAffineTensor_quad]
        refine Finset.sum_congr rfl fun a _ => by simp [c]
      simpa only [hquad] using hd.2
    · intro hSpos
      have hS_ne : Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode Kr4 ≠ 0 := ne_of_gt hSpos
      have hcs := diamondRelaxed_completion_of_squares Kr4 hS_ne v ϕ
      refine ⟨?_, ?_⟩
      · have hsq : 0 ≤ Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode Kr4 *
            (ϕ - dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondDipole Kr4) v /
              Foundation.Rung2.DiamondEmergentMetric.diamondScalarMode Kr4) ^ 2 :=
          mul_nonneg hSpos.le (sq_nonneg _)
        linarith
      · intro hϕopt
        have hquad : (∑ a : Fin 4, Kr4 a * c a ^ 2) =
            dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric Kr4 *ᵥ v) := by
          change (∑ a : Fin 4, Kr4 a *
            ((∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) - ϕ) ^ 2) = _
          rw [hcs, hϕopt, sub_self, zero_pow two_ne_zero, mul_zero, add_zero]
        simpa only [hquad] using hd.2
  · -- (3b-ii) Uniform speed & Mod28 Minkowski null cone
    intro I₀ K₀ a_lat ω v hI hK ha
    have h29 := Foundation.Rung2.DiamondEmergentMetric.diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation.2.2.1
      I₀ (K₀ : ℝ) a_lat hI hK ha
    have hspeed : (a_lat ^ 2 / (2 * I₀)) *
        dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric
          (fun _ => (K₀ : ℝ)) *ᵥ v) =
        Foundation.Rung2.DiamondEmergentMetric.diamondAcousticPhaseSpeed I₀ (K₀ : ℝ) a_lat ^ 2 *
          dotProduct v v := by
      have hquad :
          dotProduct v (Foundation.Rung2.DiamondEmergentMetric.diamondRelaxedAcousticMetric
            (fun _ => (K₀ : ℝ)) *ᵥ v) = 4 * (K₀ : ℝ) * dotProduct v v :=
        diamondRelaxed_uniform_quad (K₀ : ℝ) v
      have hc_sq :
          Foundation.Rung2.DiamondEmergentMetric.diamondAcousticPhaseSpeed I₀ (K₀ : ℝ) a_lat ^ 2 =
            a_lat ^ 2 * (2 * (K₀ : ℝ) / I₀) := by
        unfold Foundation.Rung2.DiamondEmergentMetric.diamondAcousticPhaseSpeed
        rw [mul_pow, Real.sq_sqrt (by positivity)]
      rw [hquad, hc_sq]
      field_simp [hI.ne']
      ring
    refine ⟨hspeed, ?_⟩
    have hdot : dotProduct v v = ∑ μ : Fin 3, v μ ^ 2 := by
      simp [dotProduct, Fin.sum_univ_three, sq]
    rw [hdot]
    exact (h29.1 ω v).symm
  · -- (3c-i) Mod37 11-site NN+NNN combinedDiamondMetric
    intro K_nn J v
    let w10 : Fin (4 + 6) → ℝ := Fin.addCases (fun _ : Fin 4 => (K_nn : ℝ) / 2) (fun m : Fin 6 => (J m : ℝ))
    let c10 : Fin (4 + 6) → ℝ := Fin.addCases
      (fun a : Fin 4 => ∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ)
      (fun m : Fin 6 => dotProduct v (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m))
    have hE_eq : (fun t : ℝ => energy (diamondNNNNNCoupling K_nn J) (unitState (diamondNNNNNPhase v t))) =
        fun t : ℝ => - ∑ i : Fin (4 + 6), w10 i * Real.cos (t * c10 i) := by
      funext t
      unfold diamondNNNNNCoupling
      rw [energy_starBondCoupling]
      congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      refine Fin.addCases (fun a => ?_) (fun m => ?_) i
      · simp [w10, c10, diamondNNNNNPhase]
      · simp [w10, c10, diamondNNNNNPhase]
    have hd := neg_sum_cos_first_second_deriv w10 c10
    have hquad : (∑ i : Fin (4 + 6), w10 i * c10 i ^ 2) =
        dotProduct v
          (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.combinedDiamondMetric
            (K_nn : ℝ) (fun m => (J m : ℝ)) *ᵥ v) := by
      rw [Fin.sum_univ_add]
      simp only [w10, c10, Fin.addCases_left, Fin.addCases_right]
      have hnn : (∑ a : Fin 4, ((K_nn : ℝ) / 2) *
            (∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ) ^ 2) =
          (1 / 2 : ℝ) * dotProduct v
            (Foundation.Rung2.DiamondEmergentMetric.diamondAffineTensor (fun _ => (K_nn : ℝ)) *ᵥ v) := by
        rw [diamondAffineTensor_quad, Finset.mul_sum]
        refine Finset.sum_congr rfl fun a _ => by ring
      have hnnn : (∑ m : Fin 6, (J m : ℝ) *
            (dotProduct v (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m)) ^ 2) =
          dotProduct v
            (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.nnnMetricTensor
              (fun m => (J m : ℝ)) *ᵥ v) :=
        (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.nnnMetricTensor_quadratic
          (fun m => (J m : ℝ)) v).symm
      rw [hnn, hnnn]
      unfold Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.combinedDiamondMetric
      rw [Matrix.add_mulVec, Matrix.smul_mulVec, dotProduct_add, dotProduct_smul, smul_eq_mul]
    exact ⟨fun t => ∑ i : Fin (4 + 6), w10 i * c10 i * Real.sin (t * c10 i),
      fun t => by rw [hE_eq]; exact hd.1 t, by rw [← hquad]; exact hd.2⟩
  · -- (3c-ii) Positive-FCC-cone metric realization
    intro M hMT hpos
    dsimp only
    intro v
    let J : Fin 6 → NNReal := fun m =>
      ⟨Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.nnnWeightsOfSym M m, hpos m⟩
    have hM_eq : Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.combinedDiamondMetric
        (0 : ℝ) (fun m => (J m : ℝ)) = M := by
      rw [Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.combinedDiamondMetric_eq]
      have hnnn : Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.nnnMetricTensor
          (fun m => (J m : ℝ)) = M :=
        Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.nnnMetricTensor_nnnWeightsOfSym M hMT
      rw [hnnn]; simp
    -- Reuse the 11-site calculation with `K_nn = 0`
    let w10 : Fin (4 + 6) → ℝ := Fin.addCases (fun _ : Fin 4 => (0 : ℝ) / 2) (fun m : Fin 6 => (J m : ℝ))
    let c10 : Fin (4 + 6) → ℝ := Fin.addCases
      (fun a : Fin 4 => ∑ μ : Fin 3, Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a μ * v μ)
      (fun m : Fin 6 => dotProduct v (Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.fccVec m))
    have hE_eq : (fun s : ℝ => energy (diamondNNNNNCoupling 0 J) (unitState (diamondNNNNNPhase v s))) =
        fun s : ℝ => - ∑ i : Fin (4 + 6), w10 i * Real.cos (s * c10 i) := by
      funext s
      unfold diamondNNNNNCoupling
      rw [energy_starBondCoupling]
      congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      refine Fin.addCases (fun a => ?_) (fun m => ?_) i
      · simp [w10, c10, diamondNNNNNPhase]
      · simp [w10, c10, diamondNNNNNPhase]
    have hd := neg_sum_cos_first_second_deriv w10 c10
    have hquad : (∑ i : Fin (4 + 6), w10 i * c10 i ^ 2) = dotProduct v (M *ᵥ v) := by
      rw [← hM_eq,
        Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.combinedDiamondMetric_eq]
      simp only [mul_zero, zero_smul, zero_add,
        Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein.nnnMetricTensor_quadratic]
      rw [Fin.sum_univ_add]
      simp [w10, c10]
    exact ⟨fun t => ∑ i : Fin (4 + 6), w10 i * c10 i * Real.sin (t * c10 i),
      fun t => by rw [hE_eq]; exact hd.1 t, by rw [← hquad]; exact hd.2⟩
  · -- (3d) Mod32 + Mod38 Conformal-amplitude Sakharov bridge
    intro n K hKsym σ θ
    dsimp only
    let w : Fin n × Fin n → ℝ := fun p =>
      (1 / 2 : ℝ) * Kr K p.1 p.2 * Real.exp (σ p.1) * Real.exp (σ p.2)
    let c : Fin n × Fin n → ℝ := fun p => θ p.1 - θ p.2
    have hE_eq : (fun t : ℝ => (1 / 2 : ℝ) * energy K (conformalSpineState σ (fun i => t * θ i))) =
        fun t : ℝ => - ∑ p : Fin n × Fin n, w p * Real.cos (t * c p) := by
      funext t
      unfold energy conformalSpineState
      rw [Fintype.sum_prod_type]
      simp only [← Real.Angle.coe_sub, Real.Angle.cos_coe, mul_neg, Finset.mul_sum]
      congr 1
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      change (1 / 2 : ℝ) * (Kr K i j * Real.exp (σ i) * Real.exp (σ j) * Real.cos (t * θ i - t * θ j)) =
        w (i, j) * Real.cos (t * c (i, j))
      simp only [w, c]
      have harg : t * θ i - t * θ j = t * (θ i - θ j) := by ring
      rw [harg]
      ring
    have hd := neg_sum_cos_first_second_deriv w c
    have hKsymR : ∀ i j : Fin n, Kr K i j = Kr K j i := fun i j => by
      simp [Kr, hKsym i j]
    have hmod32 := Foundation.Rung2.SakharovInducedConformalGravity.sakharov_conformal_amplitude_graph_identity_and_cosh_action.1
      n (Kr K) (fun i => Real.exp (σ i)) θ hKsymR (fun i => Real.exp_pos (σ i))
    have hquad : (∑ p : Fin n × Fin n, w p * c p ^ 2) =
        (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n,
          Kr K i j * (Real.exp (σ i) * θ i - Real.exp (σ j) * θ j) ^ 2 +
        ∑ i : Fin n,
          Foundation.Rung2.SakharovInducedConformalGravity.conformalEffectivePotential
            (Kr K) (fun k => Real.exp (σ k)) i * (Real.exp (σ i) * θ i) ^ 2 := by
      rw [Fintype.sum_prod_type]
      have hrew : (∑ i : Fin n, ∑ j : Fin n, w (i, j) * c (i, j) ^ 2) =
          (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n,
            Kr K i j * Real.exp (σ i) * Real.exp (σ j) * (θ i - θ j) ^ 2 := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by simp only [w, c]; ring
      rw [hrew]
      simpa only [mul_assoc] using hmod32
    refine ⟨fun t => ∑ p : Fin n × Fin n, w p * c p * Real.sin (t * c p),
      fun t => by rw [hE_eq]; exact hd.1 t, by rw [← hquad]; exact hd.2, ?_⟩
    intro A S₀ hAdet hAdiag
    exact Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.sakharov_log_det_jacobi_derivative_and_vertex_transitive_bridge.2.2.2.1
      n A S₀ hAdet hAdiag (Kr K) hKsymR σ

end Bridge3EmergentDiamondMetrics

/-! ## Bridge 4: Chair-Hexagon Girth-6 Flux = `SpineGauge.holonomy` & Star von Mises = `Bessel.R0` / `Spine.clr` -/

section Bridge4HolonomyAndStarVonMises

/-- Concrete 6-site cyclic walk `0 → 1 → 2 → 3 → 4 → 5 → 0` on `Fin 6`. -/
def hexWalk6 (k : ℕ) : Fin 6 :=
  ⟨k % 6, Nat.mod_lt _ (by omega)⟩

/-- Concrete antisymmetric `SpineGauge.Twist 6` carrying the 6 oriented Peierls phases of the
diamond chair hexagon `(a, b, c)` rooted at A-site `x` (`Mod43.chairHexFlux`). -/
def chairHexTwist (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a b c : Fin 4) : Twist 6 :=
  let x₁ : Fin 3 → ℤ := fun μ => x μ + Foundation.Rung2.δ a μ - Foundation.Rung2.δ b μ
  let x₂ : Fin 3 → ℤ := fun μ => x₁ μ + Foundation.Rung2.δ c μ - Foundation.Rung2.δ a μ
  fun i j =>
    match i.1, j.1 with
    | 0, 1 => (phase x a : Real.Angle)
    | 1, 0 => -(phase x a : Real.Angle)
    | 1, 2 => -(phase x₁ b : Real.Angle)
    | 2, 1 => (phase x₁ b : Real.Angle)
    | 2, 3 => (phase x₁ c : Real.Angle)
    | 3, 2 => -(phase x₁ c : Real.Angle)
    | 3, 4 => -(phase x₂ a : Real.Angle)
    | 4, 3 => (phase x₂ a : Real.Angle)
    | 4, 5 => (phase x₂ b : Real.Angle)
    | 5, 4 => -(phase x₂ b : Real.Angle)
    | 5, 0 => -(phase x c : Real.Angle)
    | 0, 5 => (phase x c : Real.Angle)
    | _, _ => 0

private lemma chairHexTwist_antisymm (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ)
    (a b c : Fin 4) (i j : Fin 6) :
    chairHexTwist phase x a b c j i = -chairHexTwist phase x a b c i j := by
  fin_cases i <;> fin_cases j <;> simp [chairHexTwist]

private lemma chairHexTwist_holonomy_eq (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ)
    (a b c : Fin 4) :
    holonomy (chairHexTwist phase x a b c) hexWalk6 6 =
      (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.chairHexFlux
        phase x a b c : Real.Angle) := by
  unfold holonomy Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.chairHexFlux
    Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux6
    Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.diamondBondZ
  have hclose : (fun μ : Fin 3 =>
      ((x μ + Foundation.Rung2.δ a μ - Foundation.Rung2.δ b μ) +
        Foundation.Rung2.δ c μ - Foundation.Rung2.δ a μ) +
        Foundation.Rung2.δ b μ - Foundation.Rung2.δ c μ) = x := by
    funext μ; ring
  dsimp only
  rw [hclose]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, hexWalk6, chairHexTwist,
    Real.Angle.coe_add, Real.Angle.coe_sub]
  abel

/-- Nonnegative real packaging of `Foundation.Rung1.K_BKT = 2 / π` for `Spine.energy` couplings. -/
noncomputable def kBKTNN : NNReal :=
  ⟨Foundation.Rung1.K_BKT, by unfold Foundation.Rung1.K_BKT; positivity⟩

/-- **Bridge 4 Headline Theorem (Module 46, `.rooted`):**
1. **(4a) `SpineGauge.holonomy` = `Mod43` Girth-6 Peierls Fluxes:**
   - For ANY finite graph walk `v : ℕ → Fin N` with `SpineGauge.Twist N` matching the alternating
     diamond Peierls steps, `holonomy A v 2/4/6 = (walkFlux2/4/6 : Real.Angle)`, vanishing
     identically for closed 2-walks, closed 4-walks, and backtracking closed 6-walks (`κ²–κ⁵`
     gauge independence) and matching `(chairHexFlux : Real.Angle)` on chair hexagons;
   - On the concrete antisymmetric `chairHexTwist` around `hexWalk6`, `holonomy = (chairHexFlux : Real.Angle)`
     is strictly invariant under ALL local `U(1)` gauge transformations `SpineGauge.gaugeTwist χ`
     (together with `twistedEnergy` and `twistedPhaseDrift`), and at `Mod43.landauPhase (π / 4)`
     gives `holonomy = (π : Real.Angle) ≠ 0`!
2. **(4b) `Mod42.vonMisesBondExpectation = Bessel.R0` ↔ `Spine.clr` & `SpineCoherenceGate` ↔
   `Mod42.alphaMap` at `Rung1.K_BKT`:**
   - Bridges `Mod42.vonMisesBondExpectation_eq_R0` (`vonMisesBondExpectation K = Foundation.Bessel.R0 K`)
     directly into `Spine.clr` and `SpineCoherenceGate.clr_locked_pos_iff` (including the exact
     fixed-point characterization `clr η lam 0 K = 0 ↔ vonMisesBondExpectation K = 2 * lam * K`
     for `η ≠ 0`);
   - Specializes to `K = Foundation.Rung1.K_BKT`: discharges `0 < vonMisesBondExpectation K_BKT`
     directly into `SpineCoherenceGate.clr_locked_pos_iff` (requiring no Bessel positivity premise),
     rewrites the 4-bond star `Measure.pi` exponent directly through `-Spine.energy
     (starBondCoupling (fun _ : Fin 4 => kBKTNN)) (unitState (Fin.cases θ₀ φ))`, and links
     Module 42's structural `alphaMap` to `vonMisesBondExpectation K_BKT` with fixed-point
     enclosure `137.031 < 1 / α_BKT_star < 137.033`! -/
theorem bridge4_chair_hex_holonomy_and_star_von_mises_clr :
    -- (4a) General SpineGauge.holonomy ↔ Mod43 walkFlux2 / walkFlux4 / walkFlux6 / chairHexFlux
    (∀ {N : ℕ} (A : Twist N) (v : ℕ → Fin N)
      (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ)
      (a₀ b₀ a₁ b₁ a₂ b₂ : Fin 4),
      let x₁ : Fin 3 → ℤ := fun μ => x μ + Foundation.Rung2.δ a₀ μ - Foundation.Rung2.δ b₀ μ;
      let x₂ : Fin 3 → ℤ := fun μ => x₁ μ + Foundation.Rung2.δ a₁ μ - Foundation.Rung2.δ b₁ μ;
      let x₃ : Fin 3 → ℤ := fun μ => x₂ μ + Foundation.Rung2.δ a₂ μ - Foundation.Rung2.δ b₂ μ;
      A (v 0) (v 1) = (phase x a₀ : Real.Angle) →
      A (v 1) (v 2) = -(phase x₁ b₀ : Real.Angle) →
      A (v 2) (v 3) = (phase x₁ a₁ : Real.Angle) →
      A (v 3) (v 4) = -(phase x₂ b₁ : Real.Angle) →
      A (v 4) (v 5) = (phase x₂ a₂ : Real.Angle) →
      A (v 5) (v 6) = -(phase x₃ b₂ : Real.Angle) →
      holonomy A v 2 = (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux2
          phase x a₀ b₀ : Real.Angle) ∧
      holonomy A v 4 = (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux4
          phase x a₀ b₀ a₁ b₁ : Real.Angle) ∧
      holonomy A v 6 = (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux6
          phase x a₀ b₀ a₁ b₁ a₂ b₂ : Real.Angle) ∧
      ((∀ μ : Fin 3, Foundation.Rung2.δ a₀ μ - Foundation.Rung2.δ b₀ μ = 0) → holonomy A v 2 = 0) ∧
      ((∀ μ : Fin 3, Foundation.Rung2.δ a₀ μ - Foundation.Rung2.δ b₀ μ +
          Foundation.Rung2.δ a₁ μ - Foundation.Rung2.δ b₁ μ = 0) → holonomy A v 4 = 0) ∧
      ((∀ μ : Fin 3, Foundation.Rung2.δ a₀ μ - Foundation.Rung2.δ b₀ μ +
          Foundation.Rung2.δ a₁ μ - Foundation.Rung2.δ b₁ μ +
          Foundation.Rung2.δ a₂ μ - Foundation.Rung2.δ b₂ μ = 0) →
        (a₀ = b₀ ∨ b₀ = a₁ ∨ a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀) → holonomy A v 6 = 0)) ∧
    -- Concrete antisymmetric chairHexTwist + SpineGauge.gauge_invariance + Landau witness
    (∀ (phase : (Fin 3 → ℤ) → Fin 4 → ℝ) (x : Fin 3 → ℤ) (a b c : Fin 4),
      (∀ i j : Fin 6, chairHexTwist phase x a b c j i = -chairHexTwist phase x a b c i j) ∧
      holonomy (chairHexTwist phase x a b c) hexWalk6 6 =
        (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.chairHexFlux
          phase x a b c : Real.Angle) ∧
      ∀ (K : Coupling (Fin 6)) (χ : Fin 6 → Real.Angle) (s : State 6),
        twistedEnergy K (gaugeTwist χ (chairHexTwist phase x a b c)) (gaugeRotate χ s) =
          twistedEnergy K (chairHexTwist phase x a b c) s ∧
        (∀ k, twistedPhaseDrift K (gaugeTwist χ (chairHexTwist phase x a b c)) (gaugeRotate χ s) k =
          twistedPhaseDrift K (chairHexTwist phase x a b c) s k) ∧
        holonomy (gaugeTwist χ (chairHexTwist phase x a b c)) hexWalk6 6 =
          (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.chairHexFlux
            phase x a b c : Real.Angle)) ∧
    (holonomy (chairHexTwist
        (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.landauPhase (Real.pi / 4))
        (fun _ => 0) 0 1 2) hexWalk6 6 = (Real.pi : Real.Angle) ∧
      holonomy (chairHexTwist
        (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.landauPhase (Real.pi / 4))
        (fun _ => 0) 0 1 2) hexWalk6 6 ≠ 0) ∧
    -- (4b) Mod42.vonMisesBondExpectation = Bessel.R0 ↔ Spine.clr & SpineCoherenceGate & alphaMap(K_BKT)
    (∀ K : ℝ, Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation K =
      Foundation.Bessel.R0 K) ∧
    (∀ η lam Δφ K : ℝ,
      clr η lam Δφ K = η * (Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation K *
        Real.cos Δφ - 2 * lam * K)) ∧
    (∀ η lam K : ℝ, η ≠ 0 →
      (clr η lam 0 K = 0 ↔
        Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation K = 2 * lam * K)) ∧
    (∀ {ι : Type} (η lam K : ℝ) (s : Finset ι) (w ψ : ι → ℝ),
      0 < η → 0 < Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation K →
      0 < ∑ b ∈ s, w b →
      (0 < ∑ b ∈ s, w b * clr η lam
          (ψ b - (∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)).arg) K ↔
        2 * lam * K / Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation K <
          ‖∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)‖ / ∑ b ∈ s, w b)) ∧
    -- Specialization at K = Rung1.K_BKT: discharged clr_locked_pos_iff, Spine.energy star Measure.pi & alphaMap
    ((0.3032023 : ℝ) <
        Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation Foundation.Rung1.K_BKT ∧
      Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation Foundation.Rung1.K_BKT <
        0.3032026 ∧
      (∀ {ι : Type} (η lam : ℝ) (s : Finset ι) (w ψ : ι → ℝ),
        0 < η → 0 < ∑ b ∈ s, w b →
        (0 < ∑ b ∈ s, w b * clr η lam
            (ψ b - (∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)).arg)
            Foundation.Rung1.K_BKT ↔
          2 * lam * Foundation.Rung1.K_BKT /
              Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation
                Foundation.Rung1.K_BKT <
            ‖∑ b ∈ s, (w b : ℂ) * Complex.exp ((ψ b : ℂ) * Complex.I)‖ / ∑ b ∈ s, w b)) ∧
      (∀ (θ₀ : ℝ) (φ : Fin 4 → ℝ),
        -energy (starBondCoupling (fun _ : Fin 4 => kBKTNN)) (unitState (Fin.cases θ₀ φ)) =
          Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀)) ∧
      (∀ θ₀ : ℝ,
        (∫ φ : Fin 4 → ℝ,
            (Real.exp (-energy (starBondCoupling (fun _ : Fin 4 => kBKTNN))
                (unitState (Fin.cases θ₀ φ))) *
              ∏ i : Fin 4, Real.cos (φ i - θ₀))
            ∂(Foundation.Rung2.AlphaSkeletonAndHexagonLoop.starCircleMeasure 4)) /
          (∫ φ : Fin 4 → ℝ,
            Real.exp (-energy (starBondCoupling (fun _ : Fin 4 => kBKTNN))
              (unitState (Fin.cases θ₀ φ)))
            ∂(Foundation.Rung2.AlphaSkeletonAndHexagonLoop.starCircleMeasure 4)) =
          Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation
            Foundation.Rung1.K_BKT ^ 4) ∧
      (∀ α : ℝ, Foundation.Rung2.AlphaSkeletonAndHexagonLoop.alphaMap α =
        Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation Foundation.Rung1.K_BKT ^ 4 *
          (Real.pi / 4) ^ (Real.exp (-(1 / 2 : ℝ)) + α / (2 * Real.pi))) ∧
      Foundation.Rung2.AlphaSkeletonAndHexagonLoop.alphaMap
          Foundation.Rung2.AlphaSkeletonAndHexagonLoop.α_BKT_star =
        Foundation.Rung2.AlphaSkeletonAndHexagonLoop.α_BKT_star ∧
      (137.031 : ℝ) < 1 / Foundation.Rung2.AlphaSkeletonAndHexagonLoop.α_BKT_star ∧
      1 / Foundation.Rung2.AlphaSkeletonAndHexagonLoop.α_BKT_star < 137.033) := by
  refine ⟨?_, ?_, ?_,
    Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation_eq_R0,
    ?_, ?_, ?_, ?_⟩
  · intro N A v phase x a₀ b₀ a₁ b₁ a₂ b₂ x₁ x₂ x₃ h0 h1 h2 h3 h4 h5
    have hw2 : holonomy A v 2 =
        (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux2
          phase x a₀ b₀ : Real.Angle) := by
      unfold holonomy Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux2
        Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.diamondBondZ
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, h0, h1, Real.Angle.coe_sub]
      abel
    have hw4 : holonomy A v 4 =
        (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux4
          phase x a₀ b₀ a₁ b₁ : Real.Angle) := by
      unfold holonomy Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux4
        Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.diamondBondZ
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, h0, h1, h2, h3,
        Real.Angle.coe_add, Real.Angle.coe_sub]
      abel
    have hw6 : holonomy A v 6 =
        (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux6
          phase x a₀ b₀ a₁ b₁ a₂ b₂ : Real.Angle) := by
      unfold holonomy Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.walkFlux6
        Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.diamondBondZ
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, h0, h1, h2, h3, h4, h5,
        Real.Angle.coe_add, Real.Angle.coe_sub]
      abel
    refine ⟨hw2, hw4, hw6, ?_, ?_, ?_⟩
    · intro hcl
      rw [hw2, (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.closed_walk2_flux_zero
        phase x hcl).2.1, Real.Angle.coe_zero]
    · intro hcl
      rw [hw4, (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.closed_walk4_flux_zero
        phase x hcl).2.1, Real.Angle.coe_zero]
    · intro hcl hbt
      rw [hw6, Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.backtracking_closed_walk6_flux_zero
        phase x hcl hbt, Real.Angle.coe_zero]
  · intro phase x a b c
    refine ⟨chairHexTwist_antisymm phase x a b c, chairHexTwist_holonomy_eq phase x a b c, ?_⟩
    intro K χ s
    have hgi := Foundation.Rung0.SpineGauge.gauge_invariance K χ (chairHexTwist phase x a b c)
      s hexWalk6 6 rfl
    rw [chairHexTwist_holonomy_eq] at hgi
    exact hgi
  · have hpi : holonomy (chairHexTwist
        (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.landauPhase (Real.pi / 4))
        (fun _ => 0) 0 1 2) hexWalk6 6 = (Real.pi : Real.Angle) := by
      rw [chairHexTwist_holonomy_eq,
        Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.landau_chairHexFlux_witness.2.1]
    refine ⟨hpi, ?_⟩
    rw [hpi]
    intro h0
    have hcos := congrArg Real.Angle.cos h0
    simp only [Real.Angle.cos_coe, Real.cos_pi, Real.Angle.cos_zero] at hcos
    norm_num at hcos
  · intro η lam Δφ K
    rw [Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation_eq_R0]
    rfl
  · intro η lam K hη
    rw [Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation_eq_R0]
    unfold clr
    rw [Real.cos_zero, mul_one, mul_eq_zero]
    constructor
    · rintro (h | h)
      · exact absurd h hη
      · linarith
    · intro h; right; linarith
  · intro ι η lam K s w ψ hη hR hW
    rw [Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation_eq_R0] at hR ⊢
    exact Foundation.Rung0.SpineCoherenceGate.clr_locked_pos_iff η lam K s w ψ hη hR hW
  · have hK : Foundation.Rung1.K_BKT = 2 / Real.pi := rfl
    have hR0eq := Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation_eq_R0
      Foundation.Rung1.K_BKT
    have htb := Foundation.Rung2.AlphaSkeletonAndHexagonLoop.R0_two_div_pi_tight_bound
    have hαb := Foundation.Rung2.AlphaSkeletonAndHexagonLoop.inv_alpha_BKT_star_tight_bound
    have hR0_pos : 0 < Foundation.Bessel.R0 Foundation.Rung1.K_BKT := by
      rw [hK]; linarith [htb.1]
    have hstar_exp : ∀ (θ₀ : ℝ) (φ : Fin 4 → ℝ),
        -energy (starBondCoupling (fun _ : Fin 4 => kBKTNN)) (unitState (Fin.cases θ₀ φ)) =
          Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀) := by
      intro θ₀ φ
      rw [energy_starBondCoupling, neg_neg, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp only [Fin.cases_succ, Fin.cases_zero]
      rfl
    refine ⟨by rw [hR0eq, hK]; exact htb.1, by rw [hR0eq, hK]; exact htb.2,
      fun {ι} η lam s w ψ hη hW => by
        rw [hR0eq]
        exact Foundation.Rung0.SpineCoherenceGate.clr_locked_pos_iff
          η lam Foundation.Rung1.K_BKT s w ψ hη hR0_pos hW,
      hstar_exp,
      fun θ₀ => by
        simp_rw [hstar_exp θ₀]
        rw [hR0eq]
        exact Foundation.Rung2.AlphaSkeletonAndHexagonLoop.star_graph_von_mises_expectation_pi
          4 Foundation.Rung1.K_BKT θ₀,
      fun α => by
        rw [hR0eq, hK]; rfl,
      Foundation.Rung2.AlphaSkeletonAndHexagonLoop.α_BKT_star_fixedPt, hαb.1, hαb.2⟩

end Bridge4HolonomyAndStarVonMises

/-! ## Bridge 5: Repulsive-Gravity CLR Bond Energy & `SU(2)` Site Density from `Spine` & `SpineSU2` -/

section Bridge5RepulsiveGravityAndSU2Density

/-- Convert a 4-component unit vector `u : Fin 4 → ℝ` into a quaternion `ℍ`. -/
def vec4ToQuat (u : Fin 4 → ℝ) : ℍ :=
  ⟨u 0, u 1, u 2, u 3⟩

private lemma normSq_vec4ToQuat (u : Fin 4 → ℝ) :
    Quaternion.normSq (vec4ToQuat u) =
      Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u u := by
  simp [vec4ToQuat, Quaternion.normSq_def',
    Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4]
  ring

private lemma inner_vec4ToQuat (u v : Fin 4 → ℝ) :
    ⟪vec4ToQuat u, vec4ToQuat v⟫ =
      Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u v := by
  rw [Quaternion.inner_def]
  simp [vec4ToQuat, Quaternion.re_mul,
    Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4]

/-- Unit-amplitude `SU2Oscillator` constructed from `u ∈ S³` (`dot4 u u = 1`) via
`Quaternion.toMatrixℂ`. -/
def su2OscOfVec4 (u : Fin 4 → ℝ)
    (hu : Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u u = 1) :
    SU2Oscillator :=
  ⟨⟨Quaternion.toMatrixℂ (vec4ToQuat u),
    Quaternion.toMatrixℂ_mem_specialUnitaryGroup (by rw [normSq_vec4ToQuat]; exact hu)⟩, 1⟩

/-- 5-site diamond `SU(2)` star state (`0 ↦ u`, `a.succ ↦ nbrs a`) for unit vectors on `S³`. -/
def diamondSU2StarState (u : Fin 4 → ℝ) (nbrs : Fin 4 → Fin 4 → ℝ)
    (hu : Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u u = 1)
    (hn : ∀ a : Fin 4,
      Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 (nbrs a) (nbrs a) = 1) :
    SU2State 5 :=
  Fin.cases (su2OscOfVec4 u hu) (fun a => su2OscOfVec4 (nbrs a) (hn a))

/-- Single-bond symmetric coupling on `Fin 2` (`0, 1 ↦ K / 2`, `1, 0 ↦ K / 2`), giving
`Spine.energy (singleBondCoupling K) (unitState ![θ, 0]) = -K * cos θ`. -/
def singleBondCoupling (K : NNReal) : Coupling (Fin 2) :=
  starBondCoupling (fun _ : Fin 1 => K)

private lemma energy_singleBondCoupling (K : NNReal) (θ : ℝ) :
    energy (singleBondCoupling K) (unitState ![θ, 0]) = -(K : ℝ) * Real.cos θ := by
  unfold singleBondCoupling
  rw [energy_starBondCoupling]
  simp [Real.cos_neg]

/-- **Bridge 5 Headline Theorem (Module 46, `.rooted`):**
1. **(5a) `Mod34.diamondSU2SiteRho` = Shifted `SpineSU2.su2Energy` = Shifted `d = 2`
   `MotherPrimitive.motherEnergy`:**
   On the 5-site degree-4 diamond `SU(2)` star built via `Quaternion.toMatrixℂ`,
   `diamondSU2SiteRho K₀ 0 u nbrs = 8 * K₀ + SpineSU2.su2Energy ... = 8 * K₀ + motherEnergy ...`,
   certifying the exact `S³` compactness energy-density window `-8 K₀ ≤ su2Energy ≤ 8 K₀`;
2. **(5b) `Mod34.clrBondEnergy` = Thermal von Mises Expectation of Single-Bond `Spine.energy`:**
   For every `K : NNReal`, the normalized von Mises expectation of `Spine.energy (singleBondCoupling K)`
   equals `Mod34.clrBondEnergy K = -(K * Mod42.vonMisesBondExpectation K)`; moreover for every
   `K : ℝ` and `η ≠ 0`, `Spine.clr η lam 0 K = 0 ↔ clrBondEnergy K = -(2 * lam * K^2)` (exact
   biconditional including `K = 0` via `R0 0 = 0`);
3. **(5c) Joint Over-Locking Monotonicity (`Mod34` ↔ `Mod35` ↔ `Bessel`):**
   For `0 < K₁ < K₂`, `Mod34.clrBondEnergy` and `Mod35.besselSpectralPurity` strictly decrease while
   `Foundation.Bessel.renyi2` (with `besselSpectralPurity K = exp(-renyi2 K)`) and
   `Mod35.calabreseCardySat` strictly increase! -/
theorem bridge5_repulsive_gravity_clr_bond_and_su2_site_density :
    -- (5a) Mod34.diamondSU2SiteRho = 8 K₀ + SpineSU2.su2Energy = 8 K₀ + motherEnergy
    (∀ (K₀ : NNReal) (u : Fin 4 → ℝ) (nbrs : Fin 4 → Fin 4 → ℝ)
      (hu : Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u u = 1)
      (hn : ∀ a : Fin 4,
        Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 (nbrs a) (nbrs a) = 1),
      let s := diamondSU2StarState u nbrs hu hn;
      let K_star := starBondCoupling (fun _ : Fin 4 => K₀);
      Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.diamondSU2SiteRho
          (K₀ : ℝ) 0 u nbrs =
        8 * (K₀ : ℝ) + su2Energy K_star s ∧
      Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.diamondSU2SiteRho
          (K₀ : ℝ) 0 u nbrs =
        8 * (K₀ : ℝ) +
          motherEnergy (Kr K_star) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (s i)) ∧
      -(8 * (K₀ : ℝ)) ≤ su2Energy K_star s ∧ su2Energy K_star s ≤ 8 * (K₀ : ℝ)) ∧
    -- (5b) Mod34.clrBondEnergy = thermal von Mises expectation of single-bond Spine.energy
    (∀ (K : NNReal),
      (∫ θ in (0 : ℝ)..Real.pi,
          Real.exp ((K : ℝ) * Real.cos θ) *
            energy (singleBondCoupling K) (unitState ![θ, 0])) /
        (∫ θ in (0 : ℝ)..Real.pi, Real.exp ((K : ℝ) * Real.cos θ)) =
      Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy (K : ℝ)) ∧
    (∀ K : ℝ,
      Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy K =
        -(K * Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation K)) ∧
    (∀ η lam K : ℝ, η ≠ 0 →
      (clr η lam 0 K = 0 ↔
        Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy K =
          -(2 * lam * K ^ 2))) ∧
    -- (5c) Joint monotonicity across Mod34 clrBondEnergy & Mod35 Bessel purity / Rényi-2 / Calabrese-Cardy
    (∀ K : ℝ,
      Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide.besselSpectralPurity K =
        Real.exp (-Foundation.Bessel.renyi2 K)) ∧
    (∀ {K₁ K₂ : ℝ}, 0 < K₁ → K₁ < K₂ →
      Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy K₂ <
        Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy K₁ ∧
      Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide.besselSpectralPurity K₂ <
        Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide.besselSpectralPurity K₁ ∧
      Foundation.Bessel.renyi2 K₁ < Foundation.Bessel.renyi2 K₂ ∧
      Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide.calabreseCardySat K₁ <
        Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide.calabreseCardySat K₂) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro K₀ u nbrs hu hn
    dsimp only
    let s := diamondSU2StarState u nbrs hu hn
    let K_star := starBondCoupling (fun _ : Fin 4 => K₀)
    have hsu2 : su2Energy K_star s =
        - (2 * (K₀ : ℝ)) *
          ∑ a : Fin 4, Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u (nbrs a) := by
      unfold su2Energy K_star starBondCoupling s diamondSU2StarState su2OscOfVec4
        SU2Oscillator.U Kr
      rw [Fin.sum_univ_succ (n := 4)]
      simp_rw [Fin.sum_univ_succ (n := 4)]
      simp only [Fin.cases_zero, Fin.cases_succ, NNReal.coe_zero, NNReal.coe_one, NNReal.coe_div,
        NNReal.coe_ofNat, zero_mul, zero_add, add_zero, mul_one, Finset.sum_const_zero]
      rw [neg_mul, neg_inj, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Foundation.Rung0.SpineSU2.re_trace_toMatrixℂ_mul_conjTranspose,
        Foundation.Rung0.SpineSU2.re_trace_toMatrixℂ_mul_conjTranspose,
        inner_vec4ToQuat, inner_vec4ToQuat]
      have hsym : Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 (nbrs a) u =
          Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u (nbrs a) := by
        unfold Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4; ring
      rw [hsym]; ring
    have hrho : Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.diamondSU2SiteRho
        (K₀ : ℝ) 0 u nbrs = 8 * (K₀ : ℝ) + su2Energy K_star s := by
      rw [hsu2]
      unfold Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.diamondSU2SiteRho
      simp only [zero_mul, zero_add]
      have hsum : (∑ a : Fin 4, 4 * (K₀ : ℝ) *
            (1 - Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u (nbrs a))) =
          16 * (K₀ : ℝ) - 4 * (K₀ : ℝ) *
            ∑ a : Fin 4, Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.dot4 u (nbrs a) := by
        simp_rw [mul_sub, mul_one, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
          Fintype.card_fin, nsmul_eq_mul, ← Finset.mul_sum]
        ring
      rw [hsum]; ring
    have hmom : motherEnergy (Kr K_star) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i => su2Matrix (s i)) = su2Energy K_star s := by
      have h1 := Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy
        K_star (fun _ _ => (1 : SU2)) s
      rw [Foundation.Rung0.MotherSpine.su2TwistedEnergy_one_eq_su2Energy] at h1
      exact h1
    have hceil := Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.su2_diamond_energy_density_ceiling
      (K₀ := (K₀ : ℝ)) (m_pi2 := 0) K₀.2 le_rfl u nbrs hu hn
    rw [hrho] at hceil
    exact ⟨hrho, by rw [hmom]; exact hrho, by linarith [hceil.1], by linarith [hceil.2]⟩
  · intro K
    simp_rw [energy_singleBondCoupling]
    have hnum : (∫ θ in (0 : ℝ)..Real.pi,
          Real.exp ((K : ℝ) * Real.cos θ) * (-(K : ℝ) * Real.cos θ)) =
        -(K : ℝ) * ∫ θ in (0 : ℝ)..Real.pi, Real.exp ((K : ℝ) * Real.cos θ) * Real.cos θ := by
      rw [← intervalIntegral.integral_const_mul]
      refine intervalIntegral.integral_congr fun θ _ => by ring
    rw [hnum, mul_div_assoc, neg_mul]
    unfold Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy
    rw [← Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation_eq_R0]
    rfl
  · intro K
    unfold Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy
    rw [Foundation.Rung2.AlphaSkeletonAndHexagonLoop.vonMisesBondExpectation_eq_R0]
  · intro η lam K hη
    unfold clr Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy
    rw [Real.cos_zero, mul_one, mul_eq_zero]
    by_cases hK : K = 0
    · subst hK
      have hR0 : Foundation.Bessel.R0 0 = 0 := by
        unfold Foundation.Bessel.R0 Foundation.Bessel.I1
        simp [integral_cos]
      simp [hR0]
    · constructor
      · rintro (h0 | h1)
        · exact absurd h0 hη
        · have hR0 : Foundation.Bessel.R0 K = 2 * lam * K := by linarith
          rw [hR0]; ring
      · intro h
        right
        have hmul : K * (Foundation.Bessel.R0 K - 2 * lam * K) = 0 := by linear_combination -h
        exact (mul_eq_zero.mp hmul).resolve_left hK
  · intro K
    exact (Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide.bessel_renyi2_squared_kernel_integral K).2.2.1
  · intro K₁ K₂ hK₁ hlt
    have hK₂ : 0 < K₂ := lt_trans hK₁ hlt
    have hren := Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide.bessel_renyi2_monotonicity_purity_and_concavity
    have hcc := Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide.calabrese_cardy_clr_entanglement_growth
    refine ⟨Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons.clrBondEnergy_strictAntiOn
        hK₁.le hK₂.le hlt,
      hren.2.2.2.2.2.2.1 hK₁.le hK₂.le hlt,
      hren.2.2.2.2.2.1 hK₁.le hK₂.le hlt,
      hcc.2.2 hK₁ hK₂ hlt⟩

end Bridge5RepulsiveGravityAndSU2Density

/-! ## Bridge 6: Lieb–Robinson Causal Generator from Linearized Inertial Kuramoto Substrate -/

section Bridge6LiebRobinsonFromInertialSpine

/-- Weighted graph Laplacian `L_K` associated with any `Coupling (Fin n)`:
`(L_K)_{ij} = (∑_m K_{im}) δ_{ij} - K_{ij}`. -/
def couplingLaplacian {n : ℕ} (K : Coupling (Fin n)) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.of fun i j => (if i = j then ∑ m : Fin n, Kr K i m else 0) - Kr K i j

/-- Concrete 4-site 1D nearest-neighbor chain `Coupling (Fin 4)` with spring strength `k : NNReal`,
realizing Module 39's `chain4Lap` directly as `couplingLaplacian (chain4Coupling k)`. -/
def chain4Coupling (k : NNReal) : Coupling (Fin 4) := fun i j =>
  if Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson.chain4Dist i j = 1 then k else 0

private lemma quad_couplingLaplacian_eq_pair_sum {n : ℕ} (K : Coupling (Fin n))
    (hK : ∀ i j, K i j = K j i) (θ : Fin n → ℝ) :
    (1 / 4 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j - θ i) ^ 2 =
      (1 / 2 : ℝ) * dotProduct θ (couplingLaplacian K *ᵥ θ) := by
  have hdot : dotProduct θ (couplingLaplacian K *ᵥ θ) =
      ∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ i ^ 2 - θ i * θ j) := by
    simp only [dotProduct, Matrix.mulVec, couplingLaplacian, Matrix.of_apply]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [sub_mul, ite_mul, zero_mul, Finset.sum_sub_distrib, Finset.sum_ite_eq,
      Finset.mem_univ, ↓reduceIte, Finset.sum_mul]
    rw [← Finset.sum_sub_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  have hswap : (∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j ^ 2 - θ j * θ i)) =
      ∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ i ^ 2 - θ i * θ j) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by
      simp [Kr, hK j i]
  have hsum : (∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j - θ i) ^ 2) =
      2 * dotProduct θ (couplingLaplacian K *ᵥ θ) := by
    rw [hdot]
    have hadd : (∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j - θ i) ^ 2) =
        (∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ i ^ 2 - θ i * θ j)) +
        (∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j ^ 2 - θ j * θ i)) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => by ring
    rw [hadd, hswap]; ring
  linarith

private lemma couplingLaplacian_row_sum_le {n : ℕ} (K : Coupling (Fin n)) (i : Fin n) :
    ∑ j : Fin n, |couplingLaplacian K i j| ≤ 2 * ∑ m : Fin n, Kr K i m := by
  have hdiag : 0 ≤ (∑ m : Fin n, Kr K i m) - Kr K i i := by
    have hle : Kr K i i ≤ ∑ m : Fin n, Kr K i m :=
      Finset.single_le_sum (f := fun m => Kr K i m) (fun m _ => (K i m).2) (Finset.mem_univ i)
    linarith
  have hsplit : (∑ j : Fin n, |couplingLaplacian K i j|) =
      |(∑ m : Fin n, Kr K i m) - Kr K i i| +
      ∑ j ∈ Finset.univ.erase i, |-(Kr K i j)| := by
    rw [← Finset.add_sum_erase Finset.univ (fun j => |couplingLaplacian K i j|) (Finset.mem_univ i)]
    congr 1
    · simp [couplingLaplacian]
    · refine Finset.sum_congr rfl fun j hj => ?_
      have hne : i ≠ j := (Finset.mem_erase.mp hj).1.symm
      simp [couplingLaplacian, hne]
  rw [hsplit, abs_of_nonneg hdiag]
  have hoff : (∑ j ∈ Finset.univ.erase i, |-(Kr K i j)|) =
      (∑ m : Fin n, Kr K i m) - Kr K i i := by
    have h1 : (∑ j ∈ Finset.univ.erase i, |-(Kr K i j)|) =
        ∑ j ∈ Finset.univ.erase i, Kr K i j := by
      refine Finset.sum_congr rfl fun j _ => by
        rw [abs_neg, abs_of_nonneg (show 0 ≤ Kr K i j from (K i j).2)]
    rw [h1, Finset.sum_erase_eq_sub (Finset.mem_univ i)]
  rw [hoff]
  have hKii : 0 ≤ Kr K i i := (K i i).2
  linarith

private lemma cos_bounds_quartic (x : ℝ) :
    1 - x ^ 2 / 2 ≤ Real.cos x ∧ Real.cos x ≤ 1 - x ^ 2 / 2 + x ^ 4 / 24 := by
  refine ⟨Real.one_sub_sq_div_two_le_cos, ?_⟩
  have hmono : ∀ y : ℝ, 0 ≤ y → Real.cos y ≤ 1 - y ^ 2 / 2 + y ^ 4 / 24 := by
    intro y hy
    have hsin : ∀ t : ℝ, 0 ≤ t → t - t ^ 3 / 6 ≤ Real.sin t := by
      intro t ht
      have h1 : MonotoneOn (fun s => Real.sin s - (s - s ^ 3 / 6)) (Set.Ici 0) :=
        monotoneOn_of_deriv_nonneg (convex_Ici 0)
          (by fun_prop : Continuous (fun s => Real.sin s - (s - s ^ 3 / 6))).continuousOn
          (by fun_prop : Differentiable ℝ (fun s => Real.sin s - (s - s ^ 3 / 6))).differentiableOn
          (fun s _ => by
            have hd : HasDerivAt (fun u : ℝ => Real.sin u - (u - u ^ 3 / 6))
                (Real.cos s - (1 - s ^ 2 / 2)) s := by
              have hp : HasDerivAt (fun u : ℝ => u ^ 3 / 6) (s ^ 2 / 2) s := by
                convert ((hasDerivAt_pow 3 s).div_const 6) using 1; ring
              exact (Real.hasDerivAt_sin s).fun_sub ((hasDerivAt_id s).fun_sub hp)
            rw [hd.deriv]
            linarith [Real.one_sub_sq_div_two_le_cos (x := s)])
      have h0 := h1 Set.self_mem_Ici ht ht
      simp only [Real.sin_zero, zero_pow (by norm_num : 3 ≠ 0), zero_div, sub_self] at h0
      linarith
    have h2 : MonotoneOn (fun s => (1 - s ^ 2 / 2 + s ^ 4 / 24) - Real.cos s) (Set.Ici 0) :=
      monotoneOn_of_deriv_nonneg (convex_Ici 0)
        (by fun_prop : Continuous (fun s => (1 - s ^ 2 / 2 + s ^ 4 / 24) - Real.cos s)).continuousOn
        (by fun_prop : Differentiable ℝ (fun s => (1 - s ^ 2 / 2 + s ^ 4 / 24) - Real.cos s)).differentiableOn
        (fun s hs => by
          have hd : HasDerivAt (fun u : ℝ => (1 - u ^ 2 / 2 + u ^ 4 / 24) - Real.cos u)
              (Real.sin s - (s - s ^ 3 / 6)) s := by
            have hp2 : HasDerivAt (fun u : ℝ => u ^ 2 / 2) s s := by
              convert ((hasDerivAt_pow 2 s).div_const 2) using 1; ring
            have hp4 : HasDerivAt (fun u : ℝ => u ^ 4 / 24) (s ^ 3 / 6) s := by
              convert ((hasDerivAt_pow 4 s).div_const 24) using 1; ring
            convert (((hasDerivAt_const s (1 : ℝ)).fun_sub hp2).fun_add hp4).fun_sub
              (Real.hasDerivAt_cos s) using 1; ring
          rw [hd.deriv]
          have hs0 : 0 ≤ s := le_of_lt (by simpa [interior_Ici] using hs)
          linarith [hsin s hs0])
    have h0 := h2 Set.self_mem_Ici hy hy
    simp only [Real.cos_zero, zero_pow (by norm_num : 2 ≠ 0), zero_pow (by norm_num : 4 ≠ 0),
      zero_div, sub_zero, add_zero, sub_self] at h0
    linarith
  rcases le_total 0 x with hx | hx
  · exact hmono x hx
  · have h := hmono (-x) (neg_nonneg.mpr hx)
    rw [Real.cos_neg] at h
    linarith [show (-x) ^ 2 = x ^ 2 by ring, show (-x) ^ 4 = x ^ 4 by ring]

/-- **Bridge 6 Headline Theorem (Module 46, `.rooted`):**
1. **(6a) Exact Spine Anchoring & Quadratic Laplacian Expansion (`Mod28` ↔ `Spine` + `MotherPrimitive`):**
   For ANY symmetric `K : Coupling (Fin n)`:
   - `Mod28.inertialKuramotoEnergy I (Kr K) θ ω = (1/2) ∑ I_i ω_i² + (1/2) * Spine.energy K (unitState θ)`
     (`= ... + (1/2) * motherEnergy ...`);
   - `Mod28.linearLatticeWaveEnergy I (Kr K) θ ω = (1/2) ∑ I_i ω_i² + (1/2) * θᵀ (couplingLaplacian K) θ`;
   - The exact 2nd derivative of `t ↦ (1/2) * Spine.energy K (unitState (t • θ))` at `t = 0` equals
     `θᵀ (couplingLaplacian K) θ`, and the static nonlinear-to-linear energy gap satisfies the exact
     `O(Δθ⁴)` sandwich `0 ≤ (1/2) θᵀ L_K θ - (1/2)(E(θ) - E(0)) ≤ (1/48) ∑ K_{ij}(θ_j - θ_i)⁴`;
2. **(6b) Direct Feed into `Mod39.oscPhaseGen` & Lieb–Robinson Light-Cone Bound:**
   For ANY quasipseudometric `dist`, ANY finite-range `K : Coupling (Fin n)` (`1 < dist i j → K i j = 0`,
   with no symmetry hypothesis required in `(6b)`), and `ω_max > 0` with `∀ i, 2 * ∑ j, Kr K i j ≤ ω_max²`,
   `A := Mod39.oscPhaseGen ω_max (couplingLaplacian K)` generates the exact unit-inertia (`I ≡ 1`)
   linearized inertial Kuramoto ODE `θ'' = -(couplingLaplacian K) θ` AND obeys the
   system-size-independent Lieb–Robinson light-cone bound
   `|θ_i(t) - θ̃_i(t)| ≤ M₀ * exp(e * ω_max * t - d)`;
3. **(6c) Concrete 4-Site Chain Witness:** `couplingLaplacian (chain4Coupling k) = Mod39.chain4Lap k`,
   directly grounding Module 39's 4-site impulse light-cone witness on a `Coupling (Fin 4)`. -/
theorem bridge6_lieb_robinson_generator_from_linearized_inertial_spine :
    -- (6a) Exact Mod28 ↔ Spine / MotherPrimitive energy & quadratic couplingLaplacian expansion
    (∀ {n : ℕ} (I : Fin n → ℝ) (K : Coupling (Fin n)), (∀ i j, K i j = K j i) →
      ∀ (θ ω : Fin n → ℝ),
      Foundation.Rung0.InertialWaveMinkowski.inertialKuramotoEnergy I (Kr K) θ ω =
        (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) + (1 / 2 : ℝ) * energy K (unitState θ) ∧
      Foundation.Rung0.InertialWaveMinkowski.inertialKuramotoEnergy I (Kr K) θ ω =
        (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) +
        (1 / 2 : ℝ) * motherEnergy (Kr K) (u1Connection (fun _ _ => 0))
          (fun i => u1Matrix (unitState θ i)) ∧
      Foundation.Rung0.InertialWaveMinkowski.linearLatticeWaveEnergy I (Kr K) θ ω =
        (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) +
        (1 / 2 : ℝ) * dotProduct θ (couplingLaplacian K *ᵥ θ) ∧
      (∃ E' : ℝ → ℝ,
        (∀ t : ℝ, HasDerivAt (fun s => (1 / 2 : ℝ) * energy K (unitState (fun i => s * θ i))) (E' t) t) ∧
        HasDerivAt E' (dotProduct θ (couplingLaplacian K *ᵥ θ)) 0) ∧
      0 ≤ (1 / 2 : ℝ) * dotProduct θ (couplingLaplacian K *ᵥ θ) -
          (1 / 2 : ℝ) * (energy K (unitState θ) - energy K (unitState 0)) ∧
      (1 / 2 : ℝ) * dotProduct θ (couplingLaplacian K *ᵥ θ) -
          (1 / 2 : ℝ) * (energy K (unitState θ) - energy K (unitState 0)) ≤
        (1 / 48 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j - θ i) ^ 4) ∧
    -- (6b) Direct feed of couplingLaplacian K into Mod39.oscPhaseGen & Lieb-Robinson light-cone bound
    (∀ {n : ℕ} (dist : Fin n → Fin n → ℕ),
      (∀ i, dist i i = 0) →
      (∀ i m j, dist i j ≤ dist i m + dist m j) →
      ∀ (K : Coupling (Fin n)) (ω_max : ℝ),
      0 < ω_max →
      (∀ i m, 1 < dist i m → K i m = 0) →
      (∀ i : Fin n, 2 * ∑ j : Fin n, Kr K i j ≤ ω_max ^ 2) →
      let L := couplingLaplacian K;
      let A := Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson.oscPhaseGen ω_max L;
      (∀ (z₀ : Fin n ⊕ Fin n → ℝ),
        NormedSpace.exp ((0 : ℝ) • A) *ᵥ z₀ = z₀ ∧
        ∀ (t : ℝ) (i : Fin n),
          HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inl i))
            (ω_max * (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inr i)) t ∧
          HasDerivAt (fun u : ℝ => ω_max * (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inr i))
            (-((L *ᵥ (fun j => (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl j))) i)) t) ∧
      (∀ (i : Fin n) (d : ℕ) (t M₀ : ℝ) (z₀ w₀ : Fin n ⊕ Fin n → ℝ), 0 ≤ t → 0 ≤ M₀ →
        (∀ j : Fin n, dist i j < d →
          z₀ (Sum.inl j) = w₀ (Sum.inl j) ∧ z₀ (Sum.inr j) = w₀ (Sum.inr j)) →
        (∀ a : Fin n ⊕ Fin n, |z₀ a - w₀ a| ≤ M₀) →
        |(NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl i) - (NormedSpace.exp (t • A) *ᵥ w₀) (Sum.inl i)| ≤
          M₀ * Real.exp (Real.exp 1 * ω_max * t - (d : ℝ)))) ∧
    -- (6c) Concrete 4-site chain realization of Mod39.chain4Lap from chain4Coupling
    (∀ k : NNReal,
      couplingLaplacian (chain4Coupling k) =
        Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson.chain4Lap (k : ℝ)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro n I K hKsym θ ω
    have hkur : Foundation.Rung0.kuramotoEnergy (Kr K)
        (Foundation.Rung0.InertialWaveMinkowski.phaseToEuc θ) = energy K (unitState θ) := by
      have h := Foundation.Rung0.Spine.energy_unit_eq_kuramoto K
        (Foundation.Rung0.InertialWaveMinkowski.phaseToEuc θ)
      exact h.symm
    have hE1 : Foundation.Rung0.InertialWaveMinkowski.inertialKuramotoEnergy I (Kr K) θ ω =
        (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) + (1 / 2 : ℝ) * energy K (unitState θ) := by
      unfold Foundation.Rung0.InertialWaveMinkowski.inertialKuramotoEnergy
      rw [hkur]
    have hE2 : Foundation.Rung0.InertialWaveMinkowski.inertialKuramotoEnergy I (Kr K) θ ω =
        (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) +
        (1 / 2 : ℝ) * motherEnergy (Kr K) (u1Connection (fun _ _ => 0))
          (fun i => u1Matrix (unitState θ i)) := by
      rw [Foundation.Rung0.MotherSpine.motherEnergy_u1_zero_eq_spine, hE1]
    have hlin : Foundation.Rung0.InertialWaveMinkowski.linearLatticeWaveEnergy I (Kr K) θ ω =
        (1 / 2 : ℝ) * (∑ i : Fin n, I i * (ω i) ^ 2) +
        (1 / 2 : ℝ) * dotProduct θ (couplingLaplacian K *ᵥ θ) := by
      unfold Foundation.Rung0.InertialWaveMinkowski.linearLatticeWaveEnergy
      rw [quad_couplingLaplacian_eq_pair_sum K hKsym θ]
    let w : Fin n × Fin n → ℝ := fun p => (1 / 2 : ℝ) * Kr K p.1 p.2
    let c : Fin n × Fin n → ℝ := fun p => θ p.1 - θ p.2
    have hfun : (fun s : ℝ => (1 / 2 : ℝ) * energy K (unitState (fun i => s * θ i))) =
        fun s : ℝ => - ∑ p : Fin n × Fin n, w p * Real.cos (s * c p) := by
      funext s
      unfold energy unitState
      rw [Fintype.sum_prod_type]
      simp only [NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.cos_coe,
        mul_neg, Finset.mul_sum]
      congr 1
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      simp only [w, c]
      have harg : s * θ i - s * θ j = s * (θ i - θ j) := by ring
      rw [harg]
      ring
    have hd := neg_sum_cos_first_second_deriv w c
    have hquad2 : (∑ p : Fin n × Fin n, w p * c p ^ 2) =
        dotProduct θ (couplingLaplacian K *ᵥ θ) := by
      rw [Fintype.sum_prod_type]
      have h1 := quad_couplingLaplacian_eq_pair_sum K hKsym θ
      have h2 : (∑ i : Fin n, ∑ j : Fin n, w (i, j) * c (i, j) ^ 2) =
          (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j - θ i) ^ 2 := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by simp only [w, c]; ring
      linarith
    have hgap_eq :
        (1 / 2 : ℝ) * dotProduct θ (couplingLaplacian K *ᵥ θ) -
          (1 / 2 : ℝ) * (energy K (unitState θ) - energy K (unitState 0)) =
        (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n,
          Kr K i j * (Real.cos (θ j - θ i) - (1 - (θ j - θ i) ^ 2 / 2)) := by
      rw [← quad_couplingLaplacian_eq_pair_sum K hKsym θ]
      unfold energy unitState
      simp only [Pi.zero_apply, NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.cos_coe,
        sub_zero, Real.cos_zero]
      have hcos_eq : (∑ i : Fin n, ∑ j : Fin n, Kr K i j * Real.cos (θ i - θ j)) =
          ∑ i : Fin n, ∑ j : Fin n, Kr K i j * Real.cos (θ j - θ i) :=
        Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by
          rw [show θ i - θ j = -(θ j - θ i) by ring, Real.cos_neg]
      rw [hcos_eq]
      have hrhs : (∑ i : Fin n, ∑ j : Fin n,
            Kr K i j * (Real.cos (θ j - θ i) - (1 - (θ j - θ i) ^ 2 / 2))) =
          (∑ i : Fin n, ∑ j : Fin n, Kr K i j * Real.cos (θ j - θ i)) -
          (∑ i : Fin n, ∑ j : Fin n, Kr K i j) +
          (1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j - θ i) ^ 2) := by
        have h1 : (∑ i : Fin n, ∑ j : Fin n,
              Kr K i j * (Real.cos (θ j - θ i) - (1 - (θ j - θ i) ^ 2 / 2))) =
            ∑ i : Fin n, ∑ j : Fin n,
              ((Kr K i j * Real.cos (θ j - θ i) - Kr K i j) +
                (1 / 2 : ℝ) * (Kr K i j * (θ j - θ i) ^ 2)) :=
          Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
        rw [h1]
        simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
      rw [hrhs]
      ring
    have hgap_lo : 0 ≤ (1 / 2 : ℝ) * dotProduct θ (couplingLaplacian K *ᵥ θ) -
        (1 / 2 : ℝ) * (energy K (unitState θ) - energy K (unitState 0)) := by
      rw [hgap_eq]
      refine mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => ?_)
      exact mul_nonneg (K i j).2 (by linarith [(cos_bounds_quartic (θ j - θ i)).1])
    have hgap_hi : (1 / 2 : ℝ) * dotProduct θ (couplingLaplacian K *ᵥ θ) -
        (1 / 2 : ℝ) * (energy K (unitState θ) - energy K (unitState 0)) ≤
        (1 / 48 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j - θ i) ^ 4 := by
      rw [hgap_eq]
      have hterm : ∀ i j : Fin n,
          Kr K i j * (Real.cos (θ j - θ i) - (1 - (θ j - θ i) ^ 2 / 2)) ≤
            Kr K i j * ((θ j - θ i) ^ 4 / 24) := fun i j =>
        mul_le_mul_of_nonneg_left (by linarith [(cos_bounds_quartic (θ j - θ i)).2]) (K i j).2
      have hsum_le : (∑ i : Fin n, ∑ j : Fin n,
            Kr K i j * (Real.cos (θ j - θ i) - (1 - (θ j - θ i) ^ 2 / 2))) ≤
          ∑ i : Fin n, ∑ j : Fin n, Kr K i j * ((θ j - θ i) ^ 4 / 24) :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hterm i j
      have h24 : (∑ i : Fin n, ∑ j : Fin n, Kr K i j * ((θ j - θ i) ^ 4 / 24)) =
          (1 / 24 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, Kr K i j * (θ j - θ i) ^ 4 := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [h24] at hsum_le
      linarith
    exact ⟨hE1, hE2, hlin,
      ⟨fun t => ∑ p : Fin n × Fin n, w p * c p * Real.sin (t * c p),
        fun t => by rw [hfun]; exact hd.1 t, by rw [← hquad2]; exact hd.2⟩,
      hgap_lo, hgap_hi⟩
  · intro n dist hself htri K ω_max hω hloc hrow
    have hL_loc : ∀ i m : Fin n, 1 < dist i m → couplingLaplacian K i m = 0 := by
      intro i m hlt
      have hne : i ≠ m := by
        intro heq; subst heq; rw [hself i] at hlt; omega
      simp [couplingLaplacian, hne, Kr, hloc i m hlt]
    have hL_row : ∀ i : Fin n, ∑ j : Fin n, |couplingLaplacian K i j| ≤ ω_max ^ 2 := fun i =>
      le_trans (couplingLaplacian_row_sum_le K i) (hrow i)
    exact Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson.harmonic_lattice_second_order_lieb_robinson
      dist hself htri (couplingLaplacian K) ω_max hω hL_loc hL_row
  · intro k
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [couplingLaplacian, chain4Coupling,
        Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson.chain4Dist,
        Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson.chain4Lap,
        Kr, Fin.sum_univ_four] <;> ring

end Bridge6LiebRobinsonFromInertialSpine

/-! ## Bridge 7: Spin-1/2 Double Cover, `SL(2, ℂ)` Lorentz Lift & `ℤ₂` Center Symmetry on `SpineSU2.SU2Oscillator` -/

section Bridge7SpinDoubleCoverLorentzAndCenter

/-- Unit quaternion underlying a `SpineSU2.SU2Oscillator` frame via
`Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm`. -/
def oscQuat (o : SU2Oscillator) : unitary ℍ :=
  Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm o.frame

/-- Spatial `SO(3)` rotation induced by a `SpineSU2.SU2Oscillator` frame via Module 36's
Pauli-adjoint double cover `su2PauliToSO3`. -/
def oscSO3 (o : SU2Oscillator) : Matrix.specialOrthogonalGroup (Fin 3) ℝ :=
  Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2PauliToSO3 o.frame

/-- Proper orthochronous Lorentz transformation `SO⁺(1, 3)` induced by a `SpineSU2.SU2Oscillator`
frame via Module 38's `sl2cToSOPlus13 ∘ su2ToSL2C`. -/
def oscLorentz (o : SU2Oscillator) :
    Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.SOPlus13 :=
  Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.sl2cToSOPlus13
    (Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.su2ToSL2C o.frame)

/-- Left-action of Module 36's continuous `z`-axis spin-1/2 rotation path `spinZ θ` on a
`SpineSU2.SU2Oscillator`. -/
def spinRotateOsc (θ : ℝ) (o : SU2Oscillator) : SU2Oscillator :=
  ⟨Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ θ * o.frame, o.amp⟩

/-- The `2π` spinor center-flip `U ↦ (-I₂) U = -U` on a `SpineSU2.SU2Oscillator`. -/
def centerFlipOsc (o : SU2Oscillator) : SU2Oscillator :=
  spinRotateOsc (2 * Real.pi) o

/-- Global `ℤ₂` center-flip on a `SpineSU2.SU2State n`: `U_i ↦ -U_i` at every site. -/
def centerFlipState {n : ℕ} (s : SU2State n) : SU2State n :=
  fun i => centerFlipOsc (s i)

/-- The nontrivial central element `-1 ∈ unitary ℍ`. -/
def negOneUnitary : unitary ℍ :=
  ⟨-1, by rw [Unitary.mem_iff]; simp⟩

/-- Unit-amplitude `SU2Oscillator` embedded from any `u : unitary ℍ` (in particular any element of
Module 41's 48-element double group `BinaryOctahedral`). -/
def oscOfUnitary (u : unitary ℍ) : SU2Oscillator :=
  ⟨Quaternion.unitaryMulEquivSpecialUnitaryGroup u, 1⟩

private lemma spinZ_two_pi_eq_negOneUnitary :
    Quaternion.unitaryMulEquivSpecialUnitaryGroup negOneUnitary =
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (2 * Real.pi) := by
  apply Subtype.ext
  rw [Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ_double_cover_4pi_path.2.2.2.2.1]
  change Quaternion.toMatrixℂ (-1 : ℍ) = -(1 : Matrix (Fin 2) (Fin 2) ℂ)
  rw [map_neg, map_one]

private lemma negOneUnitary_mem_binaryOctahedral :
    negOneUnitary ∈ Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.BinaryOctahedral := by
  left
  refine ⟨-2, 0, 0, 0, ?_, by norm_num⟩
  change (-1 : ℍ) = Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat (-2) 0 0 0
  apply Quaternion.ext
  · simp [Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat]
  · simp [Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat]
  · simp [Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat]
  · simp [Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat]

private lemma centerFlipOsc_U (o : SU2Oscillator) : (centerFlipOsc o).U = -o.U := by
  change (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (2 * Real.pi)).1 * o.U = -o.U
  rw [Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ_double_cover_4pi_path.2.2.2.2.1,
    Matrix.neg_mul, Matrix.one_mul]

private lemma centerFlipOsc_U_ne (o : SU2Oscillator) : (centerFlipOsc o).U ≠ o.U := by
  rw [centerFlipOsc_U]
  intro h
  have hzero : o.U = 0 := by
    ext i j
    have hij := congrFun (congrFun h i) j
    simp only [Matrix.neg_apply] at hij
    have h2 : (2 : ℂ) * o.U i j = 0 := by linear_combination -hij
    exact (mul_eq_zero.mp h2).resolve_left (by norm_num)
  have hdet : o.U.det = 1 := (Matrix.mem_specialUnitaryGroup_iff.mp o.frame.2).2
  rw [hzero, Matrix.det_zero (inferInstance : Nonempty (Fin 2))] at hdet
  norm_num at hdet

private lemma motherEnergy_neg_field {d n : ℕ} (K : Fin n → Fin n → ℝ)
    (R : Fin n → Fin n → Matrix (Fin d) (Fin d) ℂ) (U : Fin n → Matrix (Fin d) (Fin d) ℂ) :
    motherEnergy K R (fun i => -U i) = motherEnergy K R U := by
  unfold motherEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [Matrix.conjTranspose_neg, Matrix.neg_mul, Matrix.mul_neg, Matrix.neg_mul, neg_neg]

private lemma su2Energy_singleBond_u1Frame (K : NNReal) (φ : ℝ) :
    su2Energy (singleBondCoupling K) ![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩] =
      -(2 * (K : ℝ) * Real.cos φ) := by
  have hneg_arg : -((φ : ℂ) * Complex.I) = ((-φ : ℝ) : ℂ) * Complex.I := by push_cast; ring
  have htr : (Matrix.trace ((u1Frame (φ : Real.Angle) : SU2) : Matrix (Fin 2) (Fin 2) ℂ)).re =
      2 * Real.cos φ := by
    rw [Foundation.Rung0.SpineSU2.u1Frame_coe φ]
    simp only [Matrix.trace, Matrix.diag, Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val',
      Matrix.cons_val_zero, Matrix.cons_val_one, hneg_arg, Complex.add_re,
      Complex.exp_ofReal_mul_I_re, Real.cos_neg]
    ring
  have htrH :
      (Matrix.trace (((u1Frame (φ : Real.Angle) : SU2) : Matrix (Fin 2) (Fin 2) ℂ))ᴴ).re =
        2 * Real.cos φ := by
    rw [Matrix.trace_conjTranspose, RCLike.star_def, Complex.conj_re, htr]
  unfold su2Energy singleBondCoupling starBondCoupling Kr SU2Oscillator.U
  rw [Fin.sum_univ_succ (n := 1)]
  simp_rw [Fin.sum_univ_succ (n := 1), Fin.sum_univ_one]
  simp only [Fin.cases_zero, Fin.cases_succ, Matrix.cons_val_zero, Matrix.cons_val_succ,
    NNReal.coe_zero, NNReal.coe_one, NNReal.coe_div, NNReal.coe_ofNat,
    zero_mul, zero_add, add_zero, mul_one, one_mul, OneMemClass.coe_one, Matrix.conjTranspose_one,
    htr, htrH]
  ring

private lemma u1Frame_eq_spinZ_neg_two (φ : ℝ) :
    u1Frame (φ : Real.Angle) =
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (-2 * φ) := by
  apply Subtype.ext
  change (u1Frame (φ : Real.Angle)).1 =
    Quaternion.toMatrixℂFun (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZQuat (-2 * φ)).1
  rw [Foundation.Rung0.SpineSU2.u1Frame_coe φ]
  have hhalf : (-2 * φ) / 2 = -φ := by ring
  have hneg_arg : -((φ : ℂ) * Complex.I) = ((-φ : ℝ) : ℂ) * Complex.I := by push_cast; ring
  ext i j
  fin_cases i <;> fin_cases j
  · change Complex.exp ((φ : ℂ) * Complex.I) =
      ⟨Real.cos (-2 * φ / 2), -Real.sin (-2 * φ / 2)⟩
    rw [hhalf, Real.cos_neg, Real.sin_neg, neg_neg]
    exact Complex.ext (Complex.exp_ofReal_mul_I_re φ) (Complex.exp_ofReal_mul_I_im φ)
  · change (0 : ℂ) = ⟨0, 0⟩; rfl
  · change (0 : ℂ) = ⟨-0, 0⟩; exact Complex.ext (by simp) rfl
  · change Complex.exp (-((φ : ℂ) * Complex.I)) =
      ⟨Real.cos (-2 * φ / 2), -(-Real.sin (-2 * φ / 2))⟩
    rw [hhalf, Real.cos_neg, Real.sin_neg, neg_neg, hneg_arg]
    exact Complex.ext (by rw [Complex.exp_ofReal_mul_I_re, Real.cos_neg])
      (by rw [Complex.exp_ofReal_mul_I_im, Real.sin_neg])

private lemma oscSO3_u1Frame_trace (φ : ℝ) :
    (oscSO3 ⟨u1Frame (φ : Real.Angle), 1⟩).1.trace = 1 + 2 * Real.cos (2 * φ) := by
  unfold oscSO3
  rw [u1Frame_eq_spinZ_neg_two φ,
    Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ_double_cover_4pi_path.2.2.1]
  simp only [Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.rotZMat,
    Matrix.trace, Matrix.diag, Fin.sum_univ_three, Matrix.of_apply, Matrix.cons_val',
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, show -2 * φ = -(2 * φ) by ring, Real.cos_neg]
  ring

/-- **Bridge 7 Headline Theorem (Module 46, `.rooted`):**
1. **(7a) Quaternion, Pauli `SO(3)` & `SL(2, ℂ) → SO⁺(1, 3)` Lift on `SpineSU2.SU2Oscillator`:**
   For EVERY `o : SU2Oscillator`, `oscSO3 o` conjugates `Mod36.quatToSO3 (oscQuat o)` by
   `swapXZMat`, acts by exact Pauli adjoint `o.U * pauliVec v * o.Uᴴ = pauliVec (oscSO3 o *ᵥ v)`,
   and embeds as the spatial block of `oscLorentz o ∈ SO⁺(1, 3)` (fixing time);
2. **(7b) Continuous `2π` Spin-1/2 Sign-Flip / `4π` Return on `SU2Oscillator`:**
   `θ ↦ (spinRotateOsc θ o).frame` is continuous, `centerFlipOsc o` negates the spinor frame
   (`-o.U ≠ o.U`) while preserving BOTH `oscSO3` and `oscLorentz`, and `4π` returns identically
   to `o`;
3. **(7c) Exact Global `ℤ₂` Center-Flip Invariance of `MotherPrimitive.motherEnergy` &
   `MotherSpine.su2TwistedEnergy`:**
   Global center flip `U_i ↦ -U_i` leaves `su2TwistedEnergy`, `d = 2` `motherEnergy`, and
   `su2Energy` strictly invariant for ALL couplings `K`, ALL curved connections `R`, and ALL states `s`;
4. **(7d) Direct Boltzmann-Weight Bridges (`SpineSU2`/`MotherPrimitive` ↔ `Mod41`), `ℤ₂`
   Center-Symmetry Obstruction & `BinaryOctahedral` Double Group (`|2O| = 48`) on `SU2Oscillator`:**
   Proves `exp(-su2Energy (singleBondCoupling K) ![⟨1,1⟩, ⟨u1Frame φ, 1⟩]) = exp(-motherEnergy ...) =
   Mod41.su2FundWeight K φ` and `exp(K * (oscSO3 ⟨u1Frame φ, 1⟩).1.trace) = Mod41.su2AdjointWeight K φ`,
   derives half-integer spin vanishing (`= 0`) for the `oscSO3` adjoint Boltzmann weight and
   strict spin propagation (`> 0` for `K > 0`) for the `su2Energy`/`motherEnergy` fundamental
   Boltzmann weights, and anchors `negOneUnitary ∈ BinaryOctahedral` (`|2O| = 48`) acting as
   `centerFlipOsc` on `oscOfUnitary u` while preserving `2O`, `oscSO3`, and `oscLorentz`! -/
theorem bridge7_spin_double_cover_lorentz_and_center_symmetry_on_spine_su2 :
    -- (7a) Exact Quaternion / Pauli SO(3) / SL(2,ℂ) Lorentz lift on SU2Oscillator
    (∀ (o : SU2Oscillator) (v : Fin 3 → ℝ),
      (oscSO3 o).1 =
        Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat *
        (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatToSO3 (oscQuat o)).1 *
        Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat ∧
      o.U * Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec v * o.Uᴴ =
        Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec ((oscSO3 o).1 *ᵥ v) ∧
      (oscLorentz o).1 0 0 = 1 ∧
      (∀ i : Fin 3, (oscLorentz o).1 0 i.succ = 0 ∧ (oscLorentz o).1 i.succ 0 = 0) ∧
      (∀ i j : Fin 3, (oscLorentz o).1 i.succ j.succ = (oscSO3 o).1 i j)) ∧
    -- (7b) Continuous spinor rotation path, 2π sign-flip (-U ≠ U) & 4π return on SU2Oscillator
    (∀ o : SU2Oscillator,
      Continuous (fun θ : ℝ => (spinRotateOsc θ o).frame) ∧
      (centerFlipOsc o).U = -o.U ∧
      (centerFlipOsc o).U ≠ o.U ∧
      oscSO3 (centerFlipOsc o) = oscSO3 o ∧
      oscLorentz (centerFlipOsc o) = oscLorentz o ∧
      spinRotateOsc (4 * Real.pi) o = o) ∧
    -- (7c) Global ℤ₂ center-flip invariance of su2TwistedEnergy, motherEnergy, and su2Energy
    (∀ {n : ℕ} (K : Coupling (Fin n)) (R : SU2Connection n) (s : SU2State n),
      (∀ i : Fin n, su2Matrix (centerFlipState s i) = -su2Matrix (s i)) ∧
      su2TwistedEnergy K R (centerFlipState s) = su2TwistedEnergy K R s ∧
      motherEnergy (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (centerFlipState s i)) =
        motherEnergy (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (s i)) ∧
      su2Energy K (centerFlipState s) = su2Energy K s) ∧
    -- (7d) Direct Rung-0 ↔ Mod41 Boltzmann-weight bridges, ℤ₂ center obstruction & BinaryOctahedral
    ((∀ (K : NNReal) (φ : ℝ),
        Real.exp (-su2Energy (singleBondCoupling K)
            ![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩]) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2FundWeight (K : ℝ) φ ∧
        Real.exp (-motherEnergy (Kr (singleBondCoupling K))
            (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩] i))) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2FundWeight (K : ℝ) φ) ∧
     (∀ (K φ : ℝ),
        Real.exp (K * (oscSO3 ⟨u1Frame (φ : Real.Angle), 1⟩).1.trace) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2AdjointWeight K φ) ∧
     (∀ (K : ℝ) (k : ℕ),
        Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2PeterWeylCoeff
          (fun φ => Real.exp (K * (oscSO3 ⟨u1Frame (φ : Real.Angle), 1⟩).1.trace))
          (2 * k + 1) = 0) ∧
     (∀ (m : ℕ) (K : NNReal), 0 < (K : ℝ) →
        0 < Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2PeterWeylCoeff
          (fun φ => Real.exp (-su2Energy (singleBondCoupling K)
            ![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩])) m ∧
        0 < Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2PeterWeylCoeff
          (fun φ => Real.exp (-motherEnergy (Kr (singleBondCoupling K))
            (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩] i)))) m) ∧
     Nat.card Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.BinaryOctahedral = 48 ∧
     negOneUnitary ∈ Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.BinaryOctahedral ∧
     ∀ u ∈ Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.BinaryOctahedral,
       negOneUnitary * u ∈ Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.BinaryOctahedral ∧
       oscOfUnitary (negOneUnitary * u) = centerFlipOsc (oscOfUnitary u) ∧
       oscSO3 (oscOfUnitary (negOneUnitary * u)) = oscSO3 (oscOfUnitary u) ∧
       oscLorentz (oscOfUnitary (negOneUnitary * u)) = oscLorentz (oscOfUnitary u)) := by
  have hpath := Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ_double_cover_4pi_path
  have h2pi_so3 :
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2PauliToSO3
        (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (2 * Real.pi)) = 1 :=
    Subtype.ext hpath.2.2.2.1
  have h2pi_lorentz :
      Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.sl2cToSOPlus13
        (Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.su2ToSL2C
          (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (2 * Real.pi))) = 1 := by
    have hker := Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.sl2c_lorentz_double_cover_kernel_and_boost_rotation_lifts.2.1.2.2.2.2.2.1
      (Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.su2ToSL2C
        (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (2 * Real.pi)))
    exact hker.mpr (Or.inr hpath.2.2.2.2.1)
  have hflip_so3 : ∀ o : SU2Oscillator, oscSO3 (centerFlipOsc o) = oscSO3 o := by
    intro o
    unfold oscSO3 centerFlipOsc spinRotateOsc
    rw [map_mul, h2pi_so3, one_mul]
  have hflip_lor : ∀ o : SU2Oscillator, oscLorentz (centerFlipOsc o) = oscLorentz o := by
    intro o
    unfold oscLorentz centerFlipOsc spinRotateOsc
    have hmul :
        Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.su2ToSL2C
          (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (2 * Real.pi) * o.frame) =
        Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.su2ToSL2C
          (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (2 * Real.pi)) *
        Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.su2ToSL2C o.frame := by
      apply Subtype.ext; rfl
    rw [hmul, map_mul, h2pi_lorentz, one_mul]
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro o v
    have hres := Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover.sl2c_restricts_to_su2PauliToSO3 o.frame
    exact ⟨rfl,
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2_pauli_adjoint_action o.frame v,
      hres.1, hres.2.1, hres.2.2⟩
  · intro o
    refine ⟨hpath.1.mul continuous_const, centerFlipOsc_U o, centerFlipOsc_U_ne o,
      hflip_so3 o, hflip_lor o, ?_⟩
    unfold spinRotateOsc
    ext : 1
    · apply Subtype.ext
      change (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.spinZ (4 * Real.pi)).1 * o.frame.1 = o.frame.1
      rw [hpath.2.2.2.2.2.2, Matrix.one_mul]
    · rfl
  · intro n K R s
    have hmat : ∀ i : Fin n, su2Matrix (centerFlipState s i) = -su2Matrix (s i) := by
      intro i
      unfold su2Matrix centerFlipState
      change (((s i).amp : ℝ) : ℂ) • (centerFlipOsc (s i)).U = _
      rw [centerFlipOsc_U, smul_neg]
    have hfn : (fun i : Fin n => su2Matrix (centerFlipState s i)) =
        fun i : Fin n => -su2Matrix (s i) := funext hmat
    have hmom :
        motherEnergy (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (centerFlipState s i)) =
          motherEnergy (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (s i)) := by
      rw [hfn]
      exact motherEnergy_neg_field (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i => su2Matrix (s i))
    have htw : su2TwistedEnergy K R (centerFlipState s) = su2TwistedEnergy K R s := by
      rw [← Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy,
        ← Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy, hmom]
    have hsu2 : su2Energy K (centerFlipState s) = su2Energy K s := by
      rw [← Foundation.Rung0.MotherSpine.su2TwistedEnergy_one_eq_su2Energy,
        ← Foundation.Rung0.MotherSpine.su2TwistedEnergy_one_eq_su2Energy,
        ← Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy,
        ← Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy, hfn]
      exact motherEnergy_neg_field (Kr K) (fun _ _ => ((1 : SU2) : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i => su2Matrix (s i))
    exact ⟨hmat, htw, hmom, hsu2⟩
  · have hfund : ∀ (K : NNReal) (φ : ℝ),
        Real.exp (-su2Energy (singleBondCoupling K)
            ![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩]) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2FundWeight (K : ℝ) φ ∧
        Real.exp (-motherEnergy (Kr (singleBondCoupling K))
            (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩] i))) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2FundWeight (K : ℝ) φ := by
      intro K φ
      have h1 : Real.exp (-su2Energy (singleBondCoupling K)
            ![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩]) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2FundWeight (K : ℝ) φ := by
        rw [su2Energy_singleBond_u1Frame, neg_neg]
        rfl
      have hmom : motherEnergy (Kr (singleBondCoupling K))
            (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩] i)) =
          su2Energy (singleBondCoupling K) ![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩] := by
        have h := Foundation.Rung0.MotherSpine.motherEnergy_su2_eq_su2TwistedEnergy
          (singleBondCoupling K) (fun _ _ => (1 : SU2)) ![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩]
        rw [Foundation.Rung0.MotherSpine.su2TwistedEnergy_one_eq_su2Energy] at h
        exact h
      exact ⟨h1, by rw [hmom]; exact h1⟩
    have hadj : ∀ (K φ : ℝ),
        Real.exp (K * (oscSO3 ⟨u1Frame (φ : Real.Angle), 1⟩).1.trace) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2AdjointWeight K φ := by
      intro K φ
      rw [oscSO3_u1Frame_trace]
      rfl
    refine ⟨hfund, hadj, ?_, ?_,
      Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.binaryOctahedral_subgroup_properties.2.1,
      negOneUnitary_mem_binaryOctahedral, ?_⟩
    · intro K k
      have hfn : (fun φ : ℝ => Real.exp (K * (oscSO3 ⟨u1Frame (φ : Real.Angle), 1⟩).1.trace)) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2AdjointWeight K :=
        funext (hadj K)
      rw [hfn]
      exact Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.center_even_kills_half_integer_spin
        (Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2AdjointWeight K)
        (Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2AdjointWeight_center_even K) k
    · intro m K hK
      have hfn1 : (fun φ : ℝ => Real.exp (-su2Energy (singleBondCoupling K)
            ![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩])) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2FundWeight (K : ℝ) :=
        funext fun φ => (hfund K φ).1
      have hfn2 : (fun φ : ℝ => Real.exp (-motherEnergy (Kr (singleBondCoupling K))
            (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
            (fun i => su2Matrix (![⟨1, 1⟩, ⟨u1Frame (φ : Real.Angle), 1⟩] i)))) =
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2FundWeight (K : ℝ) :=
        funext fun φ => (hfund K φ).2
      rw [hfn1, hfn2]
      have hpos := (Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.su2_fund_bessel_diff_and_pos
        m (K : ℝ)).2.2 hK
      exact ⟨hpos, hpos⟩
    · intro u hu
      have hmem : negOneUnitary * u ∈
          Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.BinaryOctahedral :=
        Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly.BinaryOctahedral.mul_mem
          negOneUnitary_mem_binaryOctahedral hu
      have heq : oscOfUnitary (negOneUnitary * u) = centerFlipOsc (oscOfUnitary u) := by
        unfold oscOfUnitary centerFlipOsc spinRotateOsc
        rw [map_mul, spinZ_two_pi_eq_negOneUnitary]
      refine ⟨hmem, heq, by rw [heq]; exact hflip_so3 _, by rw [heq]; exact hflip_lor _⟩

end Bridge7SpinDoubleCoverLorentzAndCenter

/-! ## Bridge 8: Discrete `U(1)` Soliton Current & Skyrme `S²` Hopf Projection on the Mother Spine -/

section Bridge8DiscreteU1CurrentAndSkyrmeHopf

/-- Real part `u_i = Re(a_i e^{iφ_i}) = a_i cos φ_i` of a `Spine.State n`. -/
def spineRe {n : ℕ} (s : State n) (i : Fin n) : ℝ :=
  (toComplex (s i)).re

/-- Imaginary part `w_i = Im(a_i e^{iφ_i}) = a_i sin φ_i` of a `Spine.State n`. -/
def spineIm {n : ℕ} (s : State n) (i : Fin n) : ℝ :=
  (toComplex (s i)).im

/-- Standard Pauli basis `(σ_x, σ_y, σ_z)` indexed by `Fin 3` from `Foundation.Rung2.Dirac`. -/
def pauliBasis : Fin 3 → Matrix (Fin 2) (Fin 2) ℂ
  | ⟨0, _⟩ => Foundation.Rung2.σx
  | ⟨1, _⟩ => Foundation.Rung2.σy
  | ⟨2, _⟩ => Foundation.Rung2.chiralΓ

/-- Explicit Hopf projection `n(U) = U σ₃ Uᴴ ∈ S² ⊂ ℝ³` on any `SpineSU2.SU2Oscillator`,
defined cleanly via Module 36's Pauli-adjoint homomorphism `su2PauliToSO3`. -/
def hopfVec (o : SU2Oscillator) : Fin 3 → ℝ :=
  (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2PauliToSO3 o.frame).1 *ᵥ ![0, 0, 1]

/-- `y`-axis `SU(2)` spin-rotation path `exp(-i (θ/2) σ_y)` built via Module 36's `quatRotJ (-θ)`. -/
def spinY (θ : ℝ) : SU2 :=
  Quaternion.unitaryMulEquivSpecialUnitaryGroup
    (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatRotJ (-θ))

/-- `x`-axis `SU(2)` spin-rotation path `exp(-i (θ/2) σ_x)` built via Module 36's `quatRotK (-θ)`. -/
def spinX (θ : ℝ) : SU2 :=
  Quaternion.unitaryMulEquivSpecialUnitaryGroup
    (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatRotK (-θ))

/-- Concrete 2-parameter `SU2Oscillator` surface `(x, y) ↦ ⟨spinY x * spinX y, 1⟩` anchored at
`⟨1, 1⟩`, generating orthogonal Hopf-projected `TS²` tangents `![1, 0, 0]` and `![0, -1, 0]` at
`(0, 0)`. -/
def skyrmeFrame2D (x y : ℝ) : SU2Oscillator :=
  ⟨spinY x * spinX y, 1⟩

private lemma spinY_zero : spinY 0 = 1 := by
  unfold spinY
  have hq : Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatRotJ (-0) = 1 := by
    apply Subtype.ext
    apply Quaternion.ext <;>
      simp [Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatRotJ]
  rw [hq, map_one]

private lemma spinX_zero : spinX 0 = 1 := by
  unfold spinX
  have hq : Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatRotK (-0) = 1 := by
    apply Subtype.ext
    apply Quaternion.ext <;>
      simp [Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatRotK]
  rw [hq, map_one]

private lemma hopfVec_skyrmeX (x : ℝ) :
    hopfVec (skyrmeFrame2D x 0) = ![Real.sin x, 0, Real.cos x] := by
  have hfr : (skyrmeFrame2D x 0).frame = spinY x := by
    simp [skyrmeFrame2D, spinX_zero]
  unfold hopfVec
  rw [hfr]
  have hso3 : (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2PauliToSO3 (spinY x)).1 =
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat *
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.rotYMat (-x) *
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat := by
    change Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat *
        (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatToSO3
          (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm (spinY x))).1 *
        Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat = _
    unfold spinY
    rw [MulEquiv.symm_apply_apply,
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatToSO3_rotJ]
  rw [hso3]
  ext μ
  fin_cases μ <;>
    simp [Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat,
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.rotYMat,
      Matrix.mulVec, Matrix.mul_apply, dotProduct, Fin.sum_univ_three,
      Real.cos_neg, Real.sin_neg]

private lemma hopfVec_skyrmeY (y : ℝ) :
    hopfVec (skyrmeFrame2D 0 y) = ![0, -Real.sin y, Real.cos y] := by
  have hfr : (skyrmeFrame2D 0 y).frame = spinX y := by
    simp [skyrmeFrame2D, spinY_zero]
  unfold hopfVec
  rw [hfr]
  have hso3 : (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2PauliToSO3 (spinX y)).1 =
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat *
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.rotZMat (-y) *
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat := by
    change Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat *
        (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatToSO3
          (Quaternion.unitaryMulEquivSpecialUnitaryGroup.symm (spinX y))).1 *
        Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat = _
    unfold spinX
    rw [MulEquiv.symm_apply_apply,
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.quatToSO3_rotK]
  rw [hso3]
  ext μ
  fin_cases μ <;>
    simp [Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.swapXZMat,
      Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.rotZMat,
      Matrix.mulVec, Matrix.mul_apply, dotProduct, Fin.sum_univ_three,
      Real.cos_neg, Real.sin_neg]

private lemma spineRe_eq (o : Oscillator) :
    (toComplex o).re = (o.amp : ℝ) * Real.Angle.cos o.phase := by
  unfold toComplex
  rw [Complex.re_ofReal_mul, Foundation.Rung0.SpineGauge.re_toCircle]

private lemma spineIm_eq (o : Oscillator) :
    (toComplex o).im = (o.amp : ℝ) * Real.Angle.sin o.phase := by
  unfold toComplex
  rw [Complex.im_ofReal_mul, Foundation.Rung0.SpineGauge.im_toCircle]

private lemma pauliVec_e2_eq_chiralΓ :
    Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec ![0, 0, 1] =
      Foundation.Rung2.chiralΓ := by
  unfold Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec
  simp

private lemma pauliVec_trace_coord (v : Fin 3 → ℝ) (μ : Fin 3) :
    (1 / 2 : ℝ) *
      (Matrix.trace (Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec v *
        pauliBasis μ)).re = v μ := by
  fin_cases μ <;>
    simp [Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec, pauliBasis,
      Foundation.Rung2.σx, Foundation.Rung2.σy, Foundation.Rung2.chiralΓ,
      Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

private lemma u1Frame_comm_chiralΓ (α : Real.Angle) :
    ((u1Frame α : SU2) : Matrix (Fin 2) (Fin 2) ℂ) * Foundation.Rung2.chiralΓ *
      (((u1Frame α : SU2) : Matrix (Fin 2) (Fin 2) ℂ))ᴴ = Foundation.Rung2.chiralΓ := by
  induction α using Real.Angle.induction_on with
  | h x =>
    rw [Foundation.Rung0.SpineSU2.u1Frame_coe x]
    have hconj1 : (starRingEnd ℂ) (Complex.exp ((x : ℂ) * Complex.I)) =
        Complex.exp (-((x : ℂ) * Complex.I)) := by
      rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I]; ring_nf
    have hconj2 : (starRingEnd ℂ) (Complex.exp (-((x : ℂ) * Complex.I))) =
        Complex.exp ((x : ℂ) * Complex.I) := by
      rw [← Complex.exp_conj, map_neg, map_mul, Complex.conj_ofReal, Complex.conj_I]; ring_nf
    have hprod1 : Complex.exp ((x : ℂ) * Complex.I) * Complex.exp (-((x : ℂ) * Complex.I)) = 1 := by
      rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
    have hprod2 : Complex.exp (-((x : ℂ) * Complex.I)) * Complex.exp ((x : ℂ) * Complex.I) = 1 := by
      rw [← Complex.exp_add, neg_add_cancel, Complex.exp_zero]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Foundation.Rung2.chiralΓ, Matrix.mul_apply, Matrix.conjTranspose_apply,
        Fin.sum_univ_two, hconj1, hconj2, hprod1, hprod2]

/-- **Bridge 8 Headline Theorem (Module 46, `.rooted`):**
1. **(8a) Discrete `U(1)` Soliton Bond Current (`Mod33`) = `Spine.canonPhaseFlow` / `SpineGauge`:**
   - For EVERY `K : Coupling (Fin n)` and EVERY `s : State n`, `Mod33.discU1BondCurrent (Kr K) (1/2)
     (spineRe s) (spineIm s) i j = Kr K i j * a_i * a_j * sin(φ_j - φ_i)` identically;
   - Summing over `j` equals `Spine.canonPhaseFlow K 0 0 s i` identically;
   - For symmetric `K`, it equals `Spine.phaseDrift K s i / 2 = SpineGauge.twistedPhaseDrift K 0 s i / 2`
     with global current cancellation `∑ i, canonPhaseFlow K 0 0 s i = 0`, and under ANY pure-gauge
     twist `pureGauge χ` matches `SpineGauge.twistedPhaseDrift K (pureGauge χ) s i / 2` via
     `gaugeRotate (-χ)`;
2. **(8b) Explicit Skyrme `S²` Hopf Projection `n(U) = U σ₃ Uᴴ` on `SpineSU2.SU2Oscillator`:**
   - Exact Pauli conjugation `o.U * chiralΓ * o.Uᴴ = Mod36.pauliVec (hopfVec o)` and exact trace
     readout `hopfVec o μ = (1/2) * Re Tr(o.U * chiralΓ * o.Uᴴ * pauliBasis μ)`;
   - Unit norm on `S²`: `Mod33.dot3 (hopfVec o) (hopfVec o) = 1`;
   - Exact right `U(1)` Hopf-fiber invariance under `o.frame ↦ o.frame * SpineSU2.u1Frame α` for
     ALL `α : Real.Angle`, AND exact `ℤ₂` center invariance `hopfVec (centerFlipOsc o) = hopfVec o`;
   - Direct feed into Module 33's Skyrme topological density `skyrmeRhoB`, `TS²` tangency collapse
     `cross3 nx ny = skyrmeQ • n`, and electric/magnetic Lorentz force laws, plus a concrete
     2-parameter `SU2Oscillator` variation witness `skyrmeFrame2D x y = ⟨spinY x * spinX y, 1⟩`
     anchored at `⟨1, 1⟩` whose `HasDerivAt` Hopf tangents are `![1, 0, 0]` and `![0, -1, 0]`,
     feeding directly into `skyrmeRhoB = 1 / (4π) > 0`! -/
theorem bridge8_discrete_u1_soliton_current_and_skyrme_hopf_projection :
    -- (8a) Mod33.discU1BondCurrent = Spine.canonPhaseFlow / SpineGauge.twistedPhaseDrift
    (∀ {n : ℕ} (K : Coupling (Fin n)) (s : State n) (i j : Fin n),
      Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
          (Kr K) (1 / 2) (spineRe s) (spineIm s) i j =
        Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) *
          Real.Angle.sin ((s j).phase - (s i).phase)) ∧
    (∀ {n : ℕ} (K : Coupling (Fin n)) (s : State n) (i : Fin n),
      (∑ j : Fin n, Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
          (Kr K) (1 / 2) (spineRe s) (spineIm s) i j) =
        canonPhaseFlow K 0 0 s i) ∧
    (∀ {n : ℕ} (K : Coupling (Fin n)), (∀ i j, K i j = K j i) →
      ∀ (s : State n) (χ : Fin n → Real.Angle),
      (∀ i : Fin n,
        (∑ j : Fin n, Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
            (Kr K) (1 / 2) (spineRe s) (spineIm s) i j) =
          phaseDrift K s i / 2 ∧
        (∑ j : Fin n, Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
            (Kr K) (1 / 2) (spineRe s) (spineIm s) i j) =
          twistedPhaseDrift K (fun _ _ => 0) s i / 2 ∧
        (∑ j : Fin n, Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
            (Kr K) (1 / 2) (spineRe (gaugeRotate (-χ) s)) (spineIm (gaugeRotate (-χ) s)) i j) =
          twistedPhaseDrift K (pureGauge χ) s i / 2) ∧
      (∑ i : Fin n, canonPhaseFlow K 0 0 s i = 0)) ∧
    -- (8b) Hopf projection n(U) = U σ₃ Uᴴ on SU2Oscillator → Mod33 Skyrme S²
    (∀ o : SU2Oscillator,
      o.U * Foundation.Rung2.chiralΓ * o.Uᴴ =
        Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec (hopfVec o) ∧
      (∀ μ : Fin 3, hopfVec o μ =
        (1 / 2 : ℝ) * (Matrix.trace (o.U * Foundation.Rung2.chiralΓ * o.Uᴴ * pauliBasis μ)).re) ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec o) (hopfVec o) = 1 ∧
      (∀ α : Real.Angle, hopfVec ⟨o.frame * u1Frame α, o.amp⟩ = hopfVec o) ∧
      hopfVec (centerFlipOsc o) = hopfVec o) ∧
    (∀ (o : SU2Oscillator) (nx ny v : Fin 3 → ℝ) (qp dAx dAy qB Bz : ℝ),
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec o) nx = 0 →
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec o) ny = 0 →
      Foundation.Rung2.SkyrmeLorentzAndSolitons.cross3 nx ny =
        Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeQ (hopfVec o) nx ny • hopfVec o ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec o)
        (Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeElectricForce qp dAx dAy (hopfVec o) nx ny) = 0 ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (-nx)
        (Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeElectricForce qp dAx dAy (hopfVec o) nx ny) =
        qp * (-dAx) * Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeRhoB (hopfVec o) nx ny ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (-ny)
        (Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeElectricForce qp dAx dAy (hopfVec o) nx ny) =
        qp * (-dAy) * Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeRhoB (hopfVec o) nx ny ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec o)
        (Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeMagneticForce qB Bz (hopfVec o) v) = 0 ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 v
        (Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeMagneticForce qB Bz (hopfVec o) v) = 0) ∧
    -- Concrete 2-parameter SU2Oscillator variation witness anchored at o₀ = ⟨1, 1⟩
    (skyrmeFrame2D 0 0 = ⟨1, 1⟩ ∧
      hopfVec (skyrmeFrame2D 0 0) = ![0, 0, 1] ∧
      (∀ x : ℝ, hopfVec (skyrmeFrame2D x 0) = ![Real.sin x, 0, Real.cos x]) ∧
      (∀ y : ℝ, hopfVec (skyrmeFrame2D 0 y) = ![0, -Real.sin y, Real.cos y]) ∧
      HasDerivAt (fun x : ℝ => hopfVec (skyrmeFrame2D x 0)) ![1, 0, 0] 0 ∧
      HasDerivAt (fun y : ℝ => hopfVec (skyrmeFrame2D 0 y)) ![0, -1, 0] 0 ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec (skyrmeFrame2D 0 0)) ![1, 0, 0] = 0 ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec (skyrmeFrame2D 0 0)) ![0, -1, 0] = 0 ∧
      Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeRhoB
        (hopfVec (skyrmeFrame2D 0 0)) ![1, 0, 0] ![0, -1, 0] = 1 / (4 * Real.pi) ∧
      0 < Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeRhoB
        (hopfVec (skyrmeFrame2D 0 0)) ![1, 0, 0] ![0, -1, 0]) := by
  have hbond : ∀ {n : ℕ} (K : Coupling (Fin n)) (s : State n) (i j : Fin n),
      Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
          (Kr K) (1 / 2) (spineRe s) (spineIm s) i j =
        Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) *
          Real.Angle.sin ((s j).phase - (s i).phase) := by
    intro n K s i j
    unfold Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent spineRe spineIm
    rw [spineRe_eq, spineRe_eq, spineIm_eq, spineIm_eq, Foundation.Rung0.SpineSU2.angle_sin_sub]
    ring
  have hsum : ∀ {n : ℕ} (K : Coupling (Fin n)) (s : State n) (i : Fin n),
      (∑ j : Fin n, Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
          (Kr K) (1 / 2) (spineRe s) (spineIm s) i j) =
        canonPhaseFlow K 0 0 s i := by
    intro n K s i
    simp_rw [hbond]
    unfold canonPhaseFlow
    simp
  have hhopf_unit : ∀ o : SU2Oscillator,
      Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec o) (hopfVec o) = 1 := by
    intro o
    let R := Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2PauliToSO3 o.frame
    have hRT : R.1ᵀ * R.1 = 1 :=
      (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp (Matrix.mem_specialOrthogonalGroup_iff.mp R.2).1
    have hdot_eq : Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3 (hopfVec o) (hopfVec o) =
        dotProduct (R.1 *ᵥ ![0, 0, 1]) (R.1 *ᵥ ![0, 0, 1]) := by
      simp [Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3, dotProduct, hopfVec, R,
        Fin.sum_univ_three]
    have hvm : (R.1 *ᵥ ![0, 0, 1]) ᵥ* R.1 = R.1ᵀ *ᵥ (R.1 *ᵥ ![0, 0, 1]) := by
      ext i
      simp [Matrix.vecMul, Matrix.mulVec, dotProduct, mul_comm]
    rw [hdot_eq, Matrix.dotProduct_mulVec, hvm, Matrix.mulVec_mulVec, hRT, Matrix.one_mulVec]
    simp [dotProduct, Fin.sum_univ_three]
  refine ⟨hbond, hsum, ?_, ?_, ?_, ?_⟩
  · intro n K hK s χ
    have hsym_curr : ∀ i j : Fin n,
        Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
          (Kr K) (1 / 2) (spineRe s) (spineIm s) i j =
        -Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
          (Kr K) (1 / 2) (spineRe s) (spineIm s) j i := fun i j =>
      Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent_antisymm
        (fun a b => by simp [Kr, hK a b]) (1 / 2) (spineRe s) (spineIm s) i j
    refine ⟨fun i => ?_, ?_⟩
    · have h1 := Foundation.Rung0.Spine.canonPhaseFlow_symm_eq_half_phaseDrift K hK s i
      have h2 := Foundation.Rung0.SpineGauge.twistedPhaseDrift_zero K s i
      have h3 := Foundation.Rung0.SpineGauge.twistedPhaseDrift_pureGauge K χ s i
      have h4 := Foundation.Rung0.Spine.canonPhaseFlow_symm_eq_half_phaseDrift K hK (gaugeRotate (-χ) s) i
      exact ⟨by rw [hsum, h1], by rw [hsum, h1, h2], by rw [hsum, h4, h3]⟩
    · simp_rw [← hsum]
      set S : ℝ := ∑ i : Fin n, ∑ j : Fin n,
        Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
          (Kr K) (1 / 2) (spineRe s) (spineIm s) i j
      have hneg : S = -S := by
        calc S = ∑ j : Fin n, ∑ i : Fin n,
              Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
                (Kr K) (1 / 2) (spineRe s) (spineIm s) i j := Finset.sum_comm
          _ = ∑ j : Fin n, ∑ i : Fin n,
              -(Foundation.Rung2.SkyrmeLorentzAndSolitons.discU1BondCurrent
                (Kr K) (1 / 2) (spineRe s) (spineIm s) j i) := by
              refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => hsym_curr i j
          _ = -S := by simp [S, Finset.sum_neg_distrib]
      linarith
  · intro o
    have hconj : o.U * Foundation.Rung2.chiralΓ * o.Uᴴ =
        Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec (hopfVec o) := by
      rw [← pauliVec_e2_eq_chiralΓ]
      exact Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2_pauli_adjoint_action
        o.frame ![0, 0, 1]
    have htr : ∀ μ : Fin 3, hopfVec o μ =
        (1 / 2 : ℝ) * (Matrix.trace (o.U * Foundation.Rung2.chiralΓ * o.Uᴴ * pauliBasis μ)).re := by
      intro μ
      rw [hconj, pauliVec_trace_coord]
    have hfib : ∀ α : Real.Angle, hopfVec ⟨o.frame * u1Frame α, o.amp⟩ = hopfVec o := by
      intro α
      let o' : SU2Oscillator := ⟨o.frame * u1Frame α, o.amp⟩
      have hconj' : o'.U * Foundation.Rung2.chiralΓ * o'.Uᴴ =
          o.U * Foundation.Rung2.chiralΓ * o.Uᴴ := by
        have ho' : o'.U = o.U * ((u1Frame α : SU2) : Matrix (Fin 2) (Fin 2) ℂ) := rfl
        rw [ho', Matrix.conjTranspose_mul]
        calc (o.U * ((u1Frame α : SU2) : Matrix (Fin 2) (Fin 2) ℂ)) *
              Foundation.Rung2.chiralΓ *
              ((((u1Frame α : SU2) : Matrix (Fin 2) (Fin 2) ℂ))ᴴ * o.Uᴴ)
            = o.U * ((((u1Frame α : SU2) : Matrix (Fin 2) (Fin 2) ℂ)) *
                Foundation.Rung2.chiralΓ *
                (((u1Frame α : SU2) : Matrix (Fin 2) (Fin 2) ℂ))ᴴ) * o.Uᴴ := by
                simp only [Matrix.mul_assoc]
          _ = o.U * Foundation.Rung2.chiralΓ * o.Uᴴ := by rw [u1Frame_comm_chiralΓ]
      ext μ
      have h1 : hopfVec o' μ =
          (1 / 2 : ℝ) * (Matrix.trace (o'.U * Foundation.Rung2.chiralΓ * o'.Uᴴ * pauliBasis μ)).re := by
        have h' : o'.U * Foundation.Rung2.chiralΓ * o'.Uᴴ =
            Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.pauliVec (hopfVec o') := by
          rw [← pauliVec_e2_eq_chiralΓ]
          exact Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover.su2_pauli_adjoint_action
            o'.frame ![0, 0, 1]
        rw [h', pauliVec_trace_coord]
      rw [h1, hconj', ← htr μ]
    have hcenter : hopfVec (centerFlipOsc o) = hopfVec o := by
      unfold hopfVec
      have hso3 := (bridge7_spin_double_cover_lorentz_and_center_symmetry_on_spine_su2.2.1 o).2.2.2.1
      unfold oscSO3 at hso3
      rw [hso3]
    exact ⟨hconj, htr, hhopf_unit o, hfib, hcenter⟩
  · intro o nx ny v qp dAx dAy qB Bz hnx hny
    exact ⟨Foundation.Rung2.SkyrmeLorentzAndSolitons.cross3_tangent_parallel_to_n
        (hhopf_unit o) hnx hny,
      Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeElectricForce_tangent qp dAx dAy (hopfVec o) nx ny,
      Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeElectricForce_proj_x qp dAx dAy (hopfVec o) nx ny,
      Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeElectricForce_proj_y qp dAx dAy (hopfVec o) nx ny,
      Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeMagneticForce_tangent qB Bz (hopfVec o) v,
      Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeMagneticForce_zero_work qB Bz (hopfVec o) v⟩
  · have hbase : skyrmeFrame2D 0 0 = ⟨1, 1⟩ := by
      simp [skyrmeFrame2D, spinY_zero, spinX_zero]
    have ho₀ : hopfVec (skyrmeFrame2D 0 0) = ![0, 0, 1] := by
      rw [hopfVec_skyrmeX]
      ext μ; fin_cases μ <;> simp
    have hdx : HasDerivAt (fun x : ℝ => hopfVec (skyrmeFrame2D x 0)) ![1, 0, 0] 0 := by
      have hfn : (fun x : ℝ => hopfVec (skyrmeFrame2D x 0)) =
          fun x => ![Real.sin x, 0, Real.cos x] := funext hopfVec_skyrmeX
      rw [hfn, hasDerivAt_pi]
      intro μ
      fin_cases μ
      · simpa using Real.hasDerivAt_sin 0
      · simpa using hasDerivAt_const (0 : ℝ) (0 : ℝ)
      · simpa using Real.hasDerivAt_cos 0
    have hdy : HasDerivAt (fun y : ℝ => hopfVec (skyrmeFrame2D 0 y)) ![0, -1, 0] 0 := by
      have hfn : (fun y : ℝ => hopfVec (skyrmeFrame2D 0 y)) =
          fun y => ![0, -Real.sin y, Real.cos y] := funext hopfVec_skyrmeY
      rw [hfn, hasDerivAt_pi]
      intro μ
      fin_cases μ
      · simpa using hasDerivAt_const (0 : ℝ) (0 : ℝ)
      · simpa using (Real.hasDerivAt_sin 0).fun_neg
      · simpa using Real.hasDerivAt_cos 0
    have hrho_val :
        Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeRhoB
          (hopfVec (skyrmeFrame2D 0 0)) ![1, 0, 0] ![0, -1, 0] = 1 / (4 * Real.pi) := by
      rw [ho₀]
      simp [Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeRhoB,
        Foundation.Rung2.SkyrmeLorentzAndSolitons.skyrmeQ,
        Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3]
    refine ⟨hbase, ho₀, hopfVec_skyrmeX, hopfVec_skyrmeY, hdx, hdy,
      by rw [ho₀]; simp [Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3],
      by rw [ho₀]; simp [Foundation.Rung2.SkyrmeLorentzAndSolitons.dot3],
      hrho_val, by rw [hrho_val]; positivity⟩

end Bridge8DiscreteU1CurrentAndSkyrmeHopf

/-! ## Registered Rung-2 `.rooted` `NodeMeta` Entries (8 Bridges) -/

section RegisteredNodes

def node_bridge1_curved_su2_yang_mills_eq_mother_primitive : NodeMeta :=
  { decl := ``bridge1_curved_su2_yang_mills_eq_mother_primitive,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.motherEnergy (MotherPrimitive.lean), Foundation.Rung0.MotherSpine.{SU2Connection, su2Matrix, su2TwistedEnergy, motherEnergy_su2_eq_su2TwistedEnergy, su2TwistedEnergy_one_eq_su2Energy} (MotherSpine.lean), Foundation.Rung0.SpineSU2.{SU2, SU2State, su2Energy, gaugeTransform, motherEnergy_pureGauge_eq_su2Energy} (SpineSU2.lean), and Mod40.{covariantMatterEnergy, wilsonYMAction, wilsonPath, wilsonPlaquetteEnergy, hexLinkWitness, lattice_ym_and_matter_local_gauge_invariance, chair_hexagon_nonabelian_curvature_witness}",
      "MODEL: arbitrary finite graphs Fin n with curved SU(2) connections R : SU2Connection n, local gauge action su2ConnGauge / su2StateGauge, and reciprocal 6-site curved connection hexCurvedConn (R_{ji} = R_{ij}ᴴ)",
      "SCOPE: proves exact curved-connection equality Mod40.covariantMatterEnergy = MotherSpine.su2TwistedEnergy = d = 2 MotherPrimitive.motherEnergy, simultaneous local SU(2)^n gauge invariance across matter and Wilson action, flat/pure-gauge reductions to SpineSU2.su2Energy, and reciprocal 6-bond chair-hexagon curvature witness (W_h = -I₂ ≠ 1, wilsonPlaquetteEnergy = 4 > 0); does NOT prove continuum Yang–Mills existence or mass gap"
    ],
    title := "BRIDGE 1 — CURVED SU(2) LATTICE YANG–MILLS = d = 2 MOTHER PRIMITIVE: proves Mod40.covariantMatterEnergy = MotherSpine.su2TwistedEnergy = MotherPrimitive.motherEnergy for arbitrary curved SU(2) connections, bundles simultaneous local SU(2)^n gauge invariance with wilsonYMAction, recovers SpineSU2.su2Energy on flat/pure-gauge slices, and grounds the reciprocal curved 6-bond chair-hexagon witness (R_{ji} = R_{ij}ᴴ, W_h = -I₂ ≠ 1, wilsonPlaquetteEnergy = 4 > 0)",
    paper := "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean (Module 46, Bridge 1)" }

def node_bridge2_mother_primitive_os_reflection_positivity_and_transfer_spectrum : NodeMeta :=
  { decl := ``bridge2_mother_primitive_os_reflection_positivity_and_transfer_spectrum,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.motherEnergy (MotherPrimitive.lean), Foundation.Rung0.Spine.energy, Foundation.Rung0.SpineGauge.twistedEnergy, Foundation.Rung0.MotherSpine.{su2TwistedEnergy, u1Connection, u1Matrix}, Mod40.{wilsonPath, wilsonPlaquetteEnergy, wilsonYMAction, IsValidPath}, and Mod45.{os_reflection_positivity_finite_gibbs, os_complex_coupling_reflection_positivity, os_transfer_matrix_nonneg_eigenvalues, selfConjCrossingChairHex4, chairHex4_reflection_classification}",
      "MODEL: finite half-space configuration type Ω (or Fin N) with dynamical half-space gauge connections (R_intra xp, R_intra xm) and matter fields (U xp, U xm) doubled across a reflection plane in temporal gauge (R_cross = 1 / A_cross = 0), with crossing Wilson loops crossingPlaqLoop built via Mod40.wilsonPath on the shared dynamical connection doubleSplitSU2Conn (R xp) (R xm)",
      "SCOPE: certifies exact real/complex Osterwalder–Schrader reflection positivity and PosSemidef transfer-matrix spectrum (all eigenvalues ≥ 0) directly for exp(-β * motherEnergy) in arbitrary matrix dimension d, specializing to d = 1 dynamical U(1) (SpineGauge.twistedEnergy & Spine.energy) and d = 2 dynamical SU(2) (MotherSpine.su2TwistedEnergy + intra-half wilsonYMAction + 3 self-conjugate crossing chair-hexagon Wilson plaquettes sharing the same dynamical R); finite configuration spaces Ω only (does NOT formalize infinite-volume continuum Haar measure or OS reconstruction)"
    ],
    title := "BRIDGE 2 — EXACT OSTERWALDER–SCHRADER REFLECTION POSITIVITY & NONNEGATIVE TRANSFER SPECTRUM OF DYNAMICAL MOTHER PRIMITIVE GIBBS MEASURES: instantiates Mod45 real/complex OS positivity and PosSemidef transfer-matrix spectrum directly on exp(-β * motherEnergy) with dynamical half-space connections for all d, specializing to d = 1 U(1) and d = 2 SU(2) with shared dynamical connections across su2TwistedEnergy, intra-half wilsonYMAction, and crossing wilsonPath chair-hexagon plaquettes",
    paper := "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean (Module 46, Bridge 2)" }

def node_bridge3_emergent_diamond_acoustic_zero_kleinman_and_sakharov_from_spine : NodeMeta :=
  { decl := ``bridge3_emergent_diamond_acoustic_zero_kleinman_and_sakharov_from_spine,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.Spine.energy, Foundation.Rung0.motherEnergy, Mod28.minkowskiInvMetric, CoherenceSelection.{planeWaveEnergy, planeWaveCurrent}, Mod29B.{diamondAffineTensor, diamondRelaxedAcousticMetric}, Mod32.conformalEffectivePotential, Mod37.combinedDiamondMetric, and Mod38.sakharovInducedCoshAction",
      "MODEL: finite bipartite diamond star couplings starBondCoupling (5-site 4-NN star and 11-site 4-NN + 6-NNN star), plane-wave / uniform-strain phase variations on Spine.unitState, and positive conformal amplitude rescaling a_i = exp(σ_i) on Spine.State",
      "SCOPE: derives CoherenceSelection plane-wave dispersion/current, Mod29B affine & Schur-relaxed acoustic tensors (and Mod28 null-cone dispersion), Mod37 Zero-Kleinman combinedDiamondMetric, and Mod32/Mod38 conformalEffectivePotential & 1-loop log-det sakharovInducedCoshAction directly from Spine.energy (= d = 1 motherEnergy); finite-star lattice elasticity & 1-loop heat-kernel algebra only (does NOT derive full nonlinear Einstein field equations or quantum gravity)"
    ],
    title := "BRIDGE 3 — EMERGENT 3D DIAMOND ACOUSTIC, ZERO-KLEINMAN & CONFORMAL-SAKHAROV METRICS FROM SPINE ENERGY: derives CoherenceSelection planeWaveEnergy/Current, Mod29B diamondAffineTensor & diamondRelaxedAcousticMetric (+ Mod28 Minkowski null cone), Mod37 combinedDiamondMetric on an 11-site NN+NNN diamond star, and Mod32/Mod38 conformalEffectivePotential & 1-loop log det sakharovInducedCoshAction directly from Spine.energy (= d = 1 motherEnergy)",
    paper := "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean (Module 46, Bridge 3)" }

def node_bridge4_chair_hex_holonomy_and_star_von_mises_clr : NodeMeta :=
  { decl := ``bridge4_chair_hex_holonomy_and_star_von_mises_clr,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung1.K_BKT = 2 / π (Critical.lean / NelsonKosterlitz.lean — NOT derived from first principles); rides Foundation.Rung0.SpineGauge.{holonomy, twistedEnergy, twistedPhaseDrift, gauge_invariance}, Foundation.Rung0.Spine.{energy, clr}, Foundation.Rung0.SpineCoherenceGate.clr_locked_pos_iff, Foundation.Bessel.R0, Mod42.{vonMisesBondExpectation, vonMisesBondExpectation_eq_R0, star_graph_von_mises_expectation_pi, alphaMap, α_BKT_star}, and Mod43.{walkFlux2, walkFlux4, walkFlux6, chairHexFlux, landauPhase}",
      "HYPOTHESIS: [H-STIFF] identifying the lattice stiffness coupling K with K_BKT = 2 / π remains an external physics hypothesis (NOT derived from first principles)",
      "MODEL: Mod42.alphaMap structural definition (l = 1 PLM freezing exponent exp(-1/2) and Schwinger placement α/(2π) are structural definitions, NOT derived from first principles); alternating diamond Peierls fluxes & antisymmetric 6-site chairHexTwist",
      "SCOPE: mathematical/algebraic bridge only — links SpineGauge.holonomy to Mod43 girth-6 fluxes (+ gauge invariance and Landau π ≠ 0 witness), bridges Mod42.vonMisesBondExpectation = Bessel.R0 into Spine.clr and SpineCoherenceGate.clr_locked_pos_iff (discharged at K_BKT), expresses the 4-bond star Measure.pi Boltzmann weight via -Spine.energy, and connects the structural alphaMap enclosure 1 / α_BKT_star ∈ (137.031, 137.033); legacy physical α = 1/137 claim is retired by EXP-LP-033/034/035"
    ],
    title := "BRIDGE 4 — CHAIR-HEXAGON GIRTH-6 FLUX = SPINEGAUGE HOLONOMY & STAR VON MISES = BESSEL R0 / SPINE CLR: identifies Mod43 walkFlux2/4/6 & chairHexFlux with SpineGauge.holonomy (+ gauge invariance & Landau π ≠ 0 witness), bridges Mod42.vonMisesBondExpectation = Bessel.R0 into Spine.clr & SpineCoherenceGate.clr_locked_pos_iff (discharged at K_BKT), rewrites the 4-bond star Measure.pi exponent via -Spine.energy, and links structural alphaMap with 137.031 < 1 / α_BKT_star < 137.033 (K_BKT imported, [H-STIFF] hypothesized, legacy physical α = 1/137 retired)",
    paper := "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean (Module 46, Bridge 4)" }

def node_bridge5_repulsive_gravity_clr_bond_and_su2_site_density : NodeMeta :=
  { decl := ``bridge5_repulsive_gravity_clr_bond_and_su2_site_density,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.Spine.{energy, clr}, Foundation.Rung0.SpineSU2.su2Energy, Foundation.Rung0.motherEnergy, Foundation.Bessel.{R0, I0_zero, I1_zero, renyi2}, Mod34.{diamondSU2SiteRho, clrBondEnergy, su2_diamond_energy_density_ceiling}, Mod35.{besselSpectralPurity, calabreseCardySat, bessel_renyi2_squared_kernel_integral}, and Mod42.vonMisesBondExpectation",
      "MODEL: 5-site degree-4 diamond SU(2) star embedded from S³ ⊂ ℝ⁴ via Quaternion.toMatrixℂ, single-bond von Mises thermal ensemble on [0, π] for Spine.energy (singleBondCoupling K), and over-locking monotone observables for K > 0",
      "SCOPE: proves Mod34.diamondSU2SiteRho K₀ 0 = 8 K₀ + SpineSU2.su2Energy = 8 K₀ + motherEnergy with exact compactness window [-8 K₀, 8 K₀], proves Mod34.clrBondEnergy equals the thermal von Mises expectation of single-bond Spine.energy with exact biconditional Spine.clr η lam 0 K = 0 ↔ clrBondEnergy K = -(2 * lam * K^2) for all K : ℝ (η ≠ 0), and links joint monotonicity across Mod34/Mod35; single-bond/single-star equilibrium identities only (does NOT formalize full many-body black-hole dynamics)"
    ],
    title := "BRIDGE 5 — REPULSIVE-GRAVITY CLR BOND ENERGY & SU(2) SITE DENSITY FROM SPINE & SPINESU2: proves Mod34.diamondSU2SiteRho K₀ 0 = 8 K₀ + SpineSU2.su2Energy = 8 K₀ + motherEnergy via Quaternion.toMatrixℂ, proves Mod34.clrBondEnergy equals the thermal von Mises expectation of single-bond Spine.energy with exact biconditional Spine.clr = 0 ↔ clrBondEnergy = -(2 lam K^2) for all K : ℝ, and links joint monotonicity to Mod35 besselSpectralPurity, renyi2, and calabreseCardySat",
    paper := "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean (Module 46, Bridge 5)" }

def node_bridge6_lieb_robinson_generator_from_linearized_inertial_spine : NodeMeta :=
  { decl := ``bridge6_lieb_robinson_generator_from_linearized_inertial_spine,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.Spine.{energy, unitState}, Foundation.Rung0.motherEnergy, Mod28.{inertialKuramotoEnergy, linearLatticeWaveEnergy}, and Mod39.{oscPhaseGen, harmonic_lattice_second_order_lieb_robinson, chain4Lap, chain4Dist}",
      "MODEL: finite-graph inertial Kuramoto oscillators on Fin n with coupling Laplacian L_K = couplingLaplacian K, arbitrary quasipseudometric dist with range-1 locality, and unit inertia I ≡ 1 in the first-order phase-space ODE generator Mod39.oscPhaseGen",
      "SCOPE: anchors Mod28 inertialKuramotoEnergy & linearLatticeWaveEnergy to Spine.energy / motherEnergy via L_K (exact 2nd derivative & O(Δθ⁴) nonlinear-to-linear gap for symmetric K), feeds L_K for any finite-range K directly into Mod39.oscPhaseGen and the system-size-independent Lieb–Robinson light-cone bound, and realizes Mod39.chain4Lap from chain4Coupling; linearized small-angle dynamics only (does NOT prove nonlinear Lieb–Robinson bounds)"
    ],
    title := "BRIDGE 6 — LIEB–ROBINSON CAUSAL GENERATOR FROM LINEARIZED INERTIAL KURAMOTO SUBSTRATE: anchors Mod28 inertialKuramotoEnergy & linearLatticeWaveEnergy directly to Spine.energy / motherEnergy via couplingLaplacian L_K (with exact O(Δθ⁴) sandwich for symmetric K), feeds L_K (unit inertia I ≡ 1, any finite-range K) into Mod39.oscPhaseGen & harmonic_lattice_second_order_lieb_robinson, and instantiates Mod39.chain4Lap from chain4Coupling",
    paper := "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean (Module 46, Bridge 6)" }

def node_bridge7_spin_double_cover_lorentz_and_center_symmetry_on_spine_su2 : NodeMeta :=
  { decl := ``bridge7_spin_double_cover_lorentz_and_center_symmetry_on_spine_su2,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Upstream.QuaternionSU2.unitaryMulEquivSpecialUnitaryGroup, Foundation.Rung0.SpineSU2.{SU2, SU2Oscillator, su2Energy, u1Frame}, Foundation.Rung0.MotherSpine.su2TwistedEnergy, Foundation.Rung0.motherEnergy, Mod36.{quatToSO3, su2PauliToSO3, spinZ, spinZ_double_cover_4pi_path, su2_pauli_adjoint_action}, Mod38.{su2ToSL2C, sl2cToSOPlus13, sl2c_restricts_to_su2PauliToSO3}, and Mod41.{su2FundWeight, su2AdjointWeight, su2PeterWeylCoeff, center_even_kills_half_integer_spin, su2_fund_bessel_diff_and_pos, BinaryOctahedral}",
      "MODEL: SU2Oscillator frames embedded into unitary ℍ, SO(3), and SO⁺(1,3); single-bond fundamental Boltzmann weight exp(-su2Energy) = exp(-motherEnergy) and adjoint SO(3) trace weight exp(K * Tr(oscSO3)) along u1Frame class angles",
      "SCOPE: certifies exact quaternion/Pauli SO(3)/SL(2,ℂ) lifts, continuity of θ ↦ (spinRotateOsc θ o).frame, 2π spinor sign-flip (-U ≠ U) & 4π return, global ℤ₂ center invariance of su2TwistedEnergy/motherEnergy/su2Energy, direct Boltzmann-weight bridges to Mod41 su2FundWeight/su2AdjointWeight with Peter–Weyl half-integer obstruction and universal spin propagation, and 48-element BinaryOctahedral action on SU2Oscillator; algebraic/representation-theoretic spin-statistics bridge only (does NOT formalize relativistic QFT spin-statistics)"
    ],
    title := "BRIDGE 7 — SPIN-1/2 DOUBLE COVER, SL(2,ℂ) LORENTZ LIFT, BOLTZMANN WEIGHTS & ℤ₂ CENTER SYMMETRY ON SPINESU2 OSCILLATORS: wires SpineSU2.SU2Oscillator through unitaryMulEquivSpecialUnitaryGroup, Mod36 quatToSO3/su2PauliToSO3, and Mod38 sl2cToSOPlus13, proves continuous 2π spinor sign-flip (-U ≠ U) preserves SO(3), SO⁺(1,3), su2TwistedEnergy, and motherEnergy, bridges su2Energy/motherEnergy & oscSO3 Boltzmann weights to Mod41 su2FundWeight/su2AdjointWeight with Peter–Weyl spin propagation/obstruction, and anchors 48-element BinaryOctahedral onto SU2Oscillator",
    paper := "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean (Module 46, Bridge 7)" }

def node_bridge8_discrete_u1_soliton_current_and_skyrme_hopf_projection : NodeMeta :=
  { decl := ``bridge8_discrete_u1_soliton_current_and_skyrme_hopf_projection,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.Spine.{canonPhaseFlow, phaseDrift, canonPhaseFlow_symm_eq_half_phaseDrift}, Foundation.Rung0.SpineGauge.{toComplex, twistedPhaseDrift, gaugeRotate, pureGauge}, Foundation.Rung0.SpineSU2.{SU2Oscillator, u1Frame}, Foundation.Rung2.{σx, σy, chiralΓ}, Mod33.{discU1BondCurrent, dot3, cross3, skyrmeQ, skyrmeRhoB, skyrmeElectricForce, skyrmeMagneticForce}, and Mod36.{su2PauliToSO3, pauliVec, quatRotJ, quatRotK}",
      "MODEL: polar U(1) oscillator coordinates (Re(toComplex), Im(toComplex)), Hopf map hopfVec o = (su2PauliToSO3 o.frame) *ᵥ ![0,0,1] corresponding to U σ₃ Uᴴ, and 2-parameter SU2Oscillator variation skyrmeFrame2D x y = ⟨spinY x * spinX y, 1⟩",
      "SCOPE: proves Mod33.discU1BondCurrent equals the exact bond summand of Spine.canonPhaseFlow (linking to phaseDrift & SpineGauge.twistedPhaseDrift with global cancellation), proves Hopf unit norm, exact right u1Frame U(1)-fiber invariance, ℤ₂ center invariance, Mod33 Skyrme tangency & Lorentz force laws, and explicit HasDerivAt tangents ![1,0,0], ![0,-1,0] along skyrmeFrame2D generating skyrmeRhoB = 1 / (4π) > 0; local differential-geometric Skyrme density bridge only (does NOT formalize global integer Hopf-degree homotopy classification π₃(S²) ≅ ℤ)"
    ],
    title := "BRIDGE 8 — DISCRETE U(1) SOLITON CURRENT & SKYRME S² HOPF PROJECTION ON THE MOTHER SPINE: proves Mod33.discU1BondCurrent on polar Spine.State equals the bond summand of Spine.canonPhaseFlow (linking to phaseDrift & SpineGauge.twistedPhaseDrift), defines Hopf projection n(U) = U σ₃ Uᴴ ∈ S² on SpineSU2.SU2Oscillator with unit norm, right u1Frame fiber invariance, center invariance, Mod33 Skyrme density & Lorentz force laws, and a 2-parameter spinY/spinX HasDerivAt witness generating skyrmeRhoB = 1/(4π) > 0",
    paper := "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean (Module 46, Bridge 8)" }

end RegisteredNodes

end

end Foundation.Rung2.MotherPrimitivePhysicsBridges
