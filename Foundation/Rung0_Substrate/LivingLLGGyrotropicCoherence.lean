/-
Rung 0 (substrate) — LIVING LANDAU–LIFSHITZ–GILBERT (LLG) ↔ LOHE ↔ `Spine.clr` GYROTROPIC
COHERENCE BRIDGE.

Formalizes the deterministic finite-dimensional geometric bridge between Landau–Lifshitz–Gilbert
(LLG) unit-sphere spin dynamics, Foundation's `SU(2)` / Lohe / Mother Primitive tangent-plane
coupling (`SpineSU2`, `MotherPrimitive`), and Living Lattice bond plasticity (`Spine.clr` and
profile-parametric `CLRProfile` instantiated on BOTH smooth Bessel `r0Profile` and bistable
rational `gwwProfile`), in both continuous time and structure-preserving discrete time:

6 registered Rung-0 headline theorems (all `.rooted`, `spine_law_strict`, zero `sorry`, zero
`admit`, zero `native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **`llg_gilbert_equivalence_sphere_tangency_and_su2_lohe_mother_identity`** (`.rooted`,
   `spine_law_strict`):
   - Proves exact algebraic equivalence on unit `m ∈ S² ⊂ ℝ³` (`vecNormSq m = 1`) between the
     implicit Gilbert equation `v = -γ_G (m × H) + α_G (m × v)` and the explicit Landau–Lifshitz
     equation `v = -γ (m × H) - α (m × (m × H))` with `γ = γ_G / (1 + α_G²)` and
     `α = γ_G α_G / (1 + α_G²)`.
   - Proves the exact vector triple product identity `-m × (m × H) = H - (m · H) m` and identifies
     it on pure-imaginary unit quaternions `spinQuat m ∈ S² ⊂ S³ ≅ SU(2)` with Foundation's
     `MotherPrimitive.tangentProj`, `-loheRHS`, and network-level `SpineSU2.su2Flow` (with exact
     `SpineSU2.su2Energy` rooting).
   - Proves exact sphere tangency (`m · v = 0`) for precession and damping independently, together
     with the general `S^{D-1}` skew-generator lift `v = Ω m + α (H - (m · H) m)` (`Ωᵀ = -Ω`),
     specializing identically back to `llgRHS` via `Ω = γ • crossMat3 H` at `D = 3`.

2. **`gyrotropic_living_llg_free_capital_ascent_and_zero_precession_cost`** (`.rooted`,
   `spine_law_strict`):
   - On any finite `BondGraph n m` with optional external fields `h`, unit spins `x_i ∈ S²`,
     arbitrary site gyromagnetic ratios `γ_i`, damping `α ≥ 0`, strictly positive bonds
     `k_e(t) > 0` at evaluation time `t`, and living `CLRProfile` bond updates (instantiated on
     BOTH smooth `r0Profile` / `Spine.clr` and bistable `gwwProfile` / `R_gww`), proves that
     gyrotropic precession contributes **exact zero** to the instantaneous rate of the combined
     field-inclusive free capital `s2NetworkFreeCap` (internal spin-spin interaction energy alone
     can exchange with the external-field term) and proves exact nonnegative free-capital ascent
     `dF/dt = α ∑_i ‖H_i - (m_i · H_i) m_i‖² + ∑_e η_e P.R(k_e) (m_{src e} · m_{dst e} - U'_P(k_e))² ≥ 0`,
     with strict separation over frozen-bond LLG (`η ≡ 0`) whenever any active bond is out of
     equilibrium.
   - Proves the general `S^{D-1}` lift for arbitrary field-orthogonal skew generators (`Ω_iᵀ = -Ω_i`,
     `H_i · (Ω_i m_i) = 0`), specializing identically to `s2NetworkFreeCap` at `D = 3`.

3. **`llg_two_limit_obstructions_and_balanced_chiral_circulation_witness`** (`.rooted`,
   `spine_law_strict`):
   - **Conservative-only limit (`α = 0, η = 0`):** Closed-form `HasDerivAt`-verified periodic
     Rodrigues precession orbit around any nonzero constant field `H` from any non-parallel unit
     spin `m₀`, proving unit-norm invariance, exact periodicity, identically zero free-capital rate
     (`dF/dt ≡ 0`), constant alignment `m(t) · H = m₀ · H`, and permanent non-locking
     (`∀ t, m(t) ≠ H / ‖H‖`).
   - **Overdamped-only limit (`γ = 0`):** Exact zero signed chiral circulation `H · (m × v) = 0`,
     `m × v = α (m × H)`, and exact network identification with `α • SpineSU2.su2Flow`.
   - **Balanced Living LLG (`γ ≠ 0, α > 0, η > 0`):** General chirality laws
     `H · (m × v) = γ ‖m × H‖²` and `(m × H) · v = -γ ‖m × H‖²` (each flipping sign identically
     under `γ ↦ -γ`), plus a smooth `S²`-valued curve and affine bond curve realizing the coupled
     Living LLG first derivatives at the initial instant `s = 0` (not a neighborhood ODE solution)
     on BOTH `r0Profile` (`Spine.clr`) and `gwwProfile` (`R_gww`), simultaneously achieving
     strictly positive instantaneous `deriv (s2NetworkFreeCap ...) 0 > 0` (strictly exceeding
     frozen LLG) and strictly nonzero signed chiral circulation `γ / 4 ≠ 0`.

4. **`llg_so3_equivariance_mirror_chirality_and_od_conjugated_generator_equivariance`** (`.rooted`,
   `spine_law_strict`):
   - Proves for every `Q ∈ O(3)` (`Qᵀ Q = I`) the exact axial cross-product law
     `Q (u × v) = (det Q) (Qu × Qv)`, yielding `Q (llgRHS γ α m H) = llgRHS (det Q · γ) α (Qm) (QH)`
     and `llgChiralCirc (Qm) (QH) (Qv) = det Q · llgChiralCirc m H v`: exact equivariance for
     proper rotations `R ∈ SO(3)` (`det R = +1`), mirror-chirality flip `γ ↦ -γ` for improper
     reflections `Q ∈ O(3)` (`det Q = -1`), and exact invariance of Gilbert damping, `s2NetworkFreeCap`
     (`SpineSU2.su2Energy`), and living `vecProfileClr` (`Spine.clr` at `r0Profile`) for ALL `Q ∈ O(3)`.
   - Proves full `O(D)` equivariance on `S^{D-1}` under conjugated skew generators `Ω' = Q Ω Qᵀ`
     (both `det Q = ±1`), exact invariance of `sdNetworkFreeCap`, `vecProfileClr`, and `Spine.clr`,
     and unifies the 3D reflection sign flip with `Q (γ crossMat3 H) Qᵀ = (det Q · γ) crossMat3 (QH)`.

5. **`living_llg_vs_frozen_magnet_stale_bond_trap_separation`** (`.rooted`, `spine_law_strict`):
   - Concrete 4-spin, 2-bond separation witness at supercritical maintenance capacity `r = 6 > 4`
     (`h = ![6 e_x, -6 e_x, 6 e_x, 6 e_x]`, initial `k₀ = ![12, 1]`), verified for BOTH smooth
     `r0Profile` (`Spine.clr`) and bistable `gwwProfile` (`R_gww`):
     - The supported aligned bond `(2, 3)` has strictly positive living drift at `k = 1` and stays
       strictly alive (`k_good(T) ≥ 1`) and locked at `(+e_x, +e_x)` for all `T : ℕ` (confirming a
       genuinely supercritical regime, not universal bond death).
     - Classical frozen-bond LLG (`η = 0`, `k_stale ≡ 12`) has an exact stationary equilibrium at
       the tilted trap `m₀* = (1/4, √15/4, 0), m₁* = (-1/4, √15/4, 0)` whose frozen free capital
       strictly exceeds the external-field-aligned configuration `(+e_x, -e_x)` by `+27/2` (rotating
       the common transverse component about the `x`-axis yields equally valued traps), keeping spins
       permanently stuck at `m₀* · e_x = 1/4` in both continuous-time and discrete-time frozen LLG
       for all `γ, α` and any finite sequential precession schedule `precessSched` reused at each
       iteration with alignment sweep order `[0, 1, 2, 3]`.
     - Living LLG (`η = 3`, `2 η = 6 ≤ r`) is strictly non-stationary at the trap and for **every**
       finite sequential precession schedule `precessSched` reused at each iteration (with fixed
       alignment order `[0, 1, 2, 3]`) dissolves `k_stale` to `0` by step `T = 2` and locks onto the
       exact external-field-aligned configuration `(+e_x, -e_x)` for all `T ≥ 3` while monotonically
       increasing whole-network `s2NetworkFreeCap`.

6. **`discrete_rodrigues_cayley_precession_and_alternating_llg_free_capital_ascent`** (`.rooted`,
   `spine_law_strict`):
   - Proves for each individual single-site 3D Rodrigues rotation (`singleSitePrecess3`) exact
     unit-norm preservation, exact alignment invariance with the live local field used for that
     rotation (`m' · H_i = m · H_i`), and exact **zero** whole-network free-capital change; proves
     for any complete sequential sweep (`sweepPrecess3`) exact unit-norm preservation and exact
     zero whole-network free-capital change (subsequent site rotations may change an earlier site's
     live neighbor field, so per-site alignment is preserved step-by-step rather than sweep-wide);
     and proves single-site arbitrary-dimension `S^{D-1}` Cayley precession (`cayleyStep` for any
     skew `Ω` with `Ω H_i = 0`, unconditionally invertible for all `τ ∈ ℝ`) preserves unit norm,
     local-field alignment, and whole-network `sdNetworkFreeCap`.
   - Composes 3D `[sequential Rodrigues precession] → [sequential or inertia-stabilized synchronous
     S² alignment] → [open-law CLR bond step under 2 w_e η ≤ r]` to prove arbitrary-horizon
     (`∀ T : ℕ`) monotonic whole-network `s2NetworkFreeCap` ascent on any loopless `BondGraph n m`
     from unit initial spins and nonnegative initial bonds for BOTH `r0Profile` (`Spine.clr`) and
     `gwwProfile` (`R_gww`), plus exact equatorial `S¹ ⊂ S²` coincidence with
     `FiniteStepAlternatingCoherenceAscent.networkFreeCap`.
   - Exports two explicit failure counterexamples: (a) naive explicit Euler precession strictly
     breaks `|m| = 1` (`vecNormSq mEuler = 1 + (dt · γ)² ‖m × H‖² > 1`), and (b) naive simultaneous
     Rodrigues precession of mutually coupled neighbors on a 1-bond graph (`x₀ = (1, 0, 0),
     x₁ = (3/5, 4/5, 0)`) strictly drops `s2NetworkFreeCap` by `-128/125 < 0` for every `CLRProfile`
     and `r`, whereas sequential precession preserves `s2NetworkFreeCap` identically.

HARD BOUNDARY (honest; do not round up):
- Strictly deterministic finite-dimensional algebra, ODE, and discrete-step proofs on coupled unit
  spheres (`S²`, `S^{D-1}`) and finite bond graphs (`Rung 0` only; zero `Rung 2` imports).
- ZERO claim that biological brains compute with magnetic quantum spins, ZERO claim of global
  convergence from arbitrary chaotic initial states, and ZERO claim of empirical runtime benchmarks
  without matched compiled experiments.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.SettledLattice
import Foundation.Rung0_Substrate.CrystallizedL2WitnessLattice
import Foundation.Rung0_Substrate.ContinuousThoughtAndOscillatorRoutingLaws
import Foundation.Rung0_Substrate.FiniteStepAlternatingCoherenceAscent

namespace Foundation.Rung0.LivingLLGGyrotropicCoherence

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
open Foundation.Bessel
open scoped BigOperators Matrix Quaternion RealInnerProductSpace

noncomputable section

/-! ## Section 0 — Core Definitions: 3D/S^{D-1} LLG, SU(2) Spin Rooting & Discrete Maps -/

section CoreDefinitions

/-- Standard right-handed 3D cross product `u × v` on `Fin 3 → ℝ`. -/
def cross3 (u v : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![u 1 * v 2 - u 2 * v 1, u 2 * v 0 - u 0 * v 2, u 0 * v 1 - u 1 * v 0]

/-- Skew-symmetric matrix `crossMat3 H` representing `m ↦ H × m = -m × H` in `𝔰𝔬(3)`. -/
def crossMat3 (H : Fin 3 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, -(H 2), H 1; H 2, 0, -(H 0); -(H 1), H 0, 0]

/-- Unit-sphere tangent projection `H - (m · H) m` on `Fin D → ℝ`. -/
def tangentProjVec {D : ℕ} (m H : Fin D → ℝ) : Fin D → ℝ :=
  H - dotProduct m H • m

/-- Explicit Landau–Lifshitz vector field
`v = -γ (m × H) - α (m × (m × H))` on `Fin 3 → ℝ`. -/
def llgRHS (γ α : ℝ) (m H : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (-γ) • cross3 m H - α • cross3 m (cross3 m H)

/-- General `S^{D-1}` skew-generator LLG vector field
`v = Ω m + α (H - (m · H) m)` for skew-symmetric `Ω ∈ 𝔰𝔬(D)`. -/
def skewLLGRHS {D : ℕ} (Ω : Matrix (Fin D) (Fin D) ℝ) (α : ℝ) (m H : Fin D → ℝ) : Fin D → ℝ :=
  Ω *ᵥ m + α • tangentProjVec m H

/-- Signed chiral circulation `H · (m × v)` around the local effective field `H`. -/
def llgChiralCirc (m H v : Fin 3 → ℝ) : ℝ :=
  dotProduct H (cross3 m v)

/-- Pure-imaginary quaternion embedding `v ↦ 0 + v₀ i + v₁ j + v₂ k` (`S² ↪ S³ ≅ SU(2)`). -/
def spinQuat (v : Fin 3 → ℝ) : ℍ :=
  ⟨0, v 0, v 1, v 2⟩

lemma spinQuat_norm_eq_one {v : Fin 3 → ℝ} (hv : vecNormSq v = 1) : ‖spinQuat v‖ = 1 := by
  have hnsq : Quaternion.normSq (spinQuat v) = 1 := by
    rw [Quaternion.normSq_def']
    unfold vecNormSq dotProduct at hv
    rw [Fin.sum_univ_three] at hv
    simp only [spinQuat]
    linarith
  rw [Quaternion.normSq_eq_norm_mul_self] at hnsq
  have h0 : 0 ≤ ‖spinQuat v‖ := norm_nonneg _
  change ‖spinQuat v‖ * ‖spinQuat v‖ = 1 at hnsq
  nlinarith

/-- Embed a tuple of unit `S²` spins into `SpineSU2.SU2State n` (unit amplitudes, pure-imaginary
unit quaternions). -/
def spinSU2State {n : ℕ} (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1) : SU2State n :=
  ofQuat (fun i => spinQuat (x i)) (fun i => spinQuat_norm_eq_one (hx i)) (fun _ => 1)

/-- Bond-weighted neighbor interaction field `H_bond(i) = ∑_{e : src e = i} k_e x_{dst e} +
∑_{e : dst e = i} k_e x_{src e}` on `Fin D → ℝ`. -/
def siteField {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (x : Fin n → Fin D → ℝ)
    (i : Fin n) : Fin D → ℝ :=
  ∑ e : Fin m,
    ((if g.src e = i then k e else 0) • x (g.dst e) +
     (if g.dst e = i then k e else 0) • x (g.src e))

/-- Total local effective field `H_i = siteField g k x i + h i` including external field `h i`. -/
def effField {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (h : Fin n → Fin D → ℝ)
    (x : Fin n → Fin D → ℝ) (i : Fin n) : Fin D → ℝ :=
  siteField g k x i + h i

/-- Whole-network `S²` free coherence capital directly rooted in `SpineSU2.su2Energy`:
`F_P(x, k) = -su2Energy(bondCoupling g k⁺, spinSU2State x) / 2 + ∑_i ⟨h_i, x_i⟩ - ∑_e U_{P,0}(r, k_e)`. -/
def s2NetworkFreeCap (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
    (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
    (k : Fin m → ℝ) : ℝ :=
  -(SpineSU2.su2Energy (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx)) / 2 +
    ∑ i : Fin n, dotProduct (h i) (x i) -
    ∑ e : Fin m, profileCost0 P r (k e)

/-- General `S^{D-1}` whole-network free coherence capital
`F_P^{(D)}(x, k) = ∑_e k_e ⟨x_{src e}, x_{dst e}⟩ + ∑_i ⟨h_i, x_i⟩ - ∑_e U_{P,0}(r, k_e)`. -/
def sdNetworkFreeCap (P : CLRProfile) {D n m : ℕ} (g : BondGraph n m) (r : ℝ)
    (h : Fin n → Fin D → ℝ) (x : Fin n → Fin D → ℝ) (k : Fin m → ℝ) : ℝ :=
  ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) +
    ∑ i : Fin n, dotProduct (h i) (x i) -
    ∑ e : Fin m, profileCost0 P r (k e)

/-- Geodesic bond angle `arccos(u · v)` between two unit vectors on `S^{D-1}`. -/
def vecBondAngle {D : ℕ} (u v : Fin D → ℝ) : ℝ :=
  Real.arccos (dotProduct u v)

/-- Profile-parametric living CLR bond drift on unit vectors `u, v ∈ S^{D-1}`, agreeing identically
with `Spine.clr η r⁻¹ (vecBondAngle u v) k` at `P = r0Profile`. -/
def vecProfileClr (P : CLRProfile) (η r : ℝ) {D : ℕ} (u v : Fin D → ℝ) (k : ℝ) : ℝ :=
  profileClr P η r⁻¹ (vecBondAngle u v) k

/-- Equatorial embedding `S¹ ↪ S²`: `θ ↦ (cos θ, sin θ, 0)`. -/
def eqSpin (θ : ℝ) : Fin 3 → ℝ :=
  ![Real.cos θ, Real.sin θ, 0]

/-- Unit axis `H / ‖H‖` in `ℝ³` (returning `0` when `H = 0`). -/
def unitAxis3 (H : Fin 3 → ℝ) : Fin 3 → ℝ :=
  if H = 0 then 0 else (1 / Real.sqrt (vecNormSq H)) • H

/-- Exact 3D Rodrigues rotation of `m` by angle `θ` about unit axis `n`:
`R_n(θ) m = cos θ · m + sin θ · (n × m) + (1 - cos θ) (n · m) n`. -/
def rodrigues3 (n : Fin 3 → ℝ) (θ : ℝ) (m : Fin 3 → ℝ) : Fin 3 → ℝ :=
  Real.cos θ • m + Real.sin θ • cross3 n m + ((1 - Real.cos θ) * dotProduct n m) • n

/-- Exact single-site precession of `m` around local field `H` by angle `θ` (identity if `H = 0`). -/
def rodriguesAboutField (H : Fin 3 → ℝ) (θ : ℝ) (m : Fin 3 → ℝ) : Fin 3 → ℝ :=
  if H = 0 then m else rodrigues3 (unitAxis3 H) θ m

/-- Exact `S^{D-1}` Cayley transform step `m ↦ (I - (τ/2) Ω)⁻¹ (I + (τ/2) Ω) m` for any skew
generator `Ω ∈ 𝔰𝔬(D)` and arbitrary step size `τ ∈ ℝ`. -/
def cayleyStep {D : ℕ} (Ω : Matrix (Fin D) (Fin D) ℝ) (τ : ℝ) (m : Fin D → ℝ) : Fin D → ℝ :=
  (1 - (τ / 2) • Ω)⁻¹ *ᵥ ((1 + (τ / 2) • Ω) *ᵥ m)

/-- Single-site `S²` Rodrigues precession step around the live local field `effField g k h x i`. -/
def singleSitePrecess3 {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (h : Fin n → Fin 3 → ℝ)
    (x : Fin n → Fin 3 → ℝ) (i : Fin n) (θ : ℝ) : Fin n → Fin 3 → ℝ :=
  Function.update x i (rodriguesAboutField (effField g k h x i) θ (x i))

/-- Sequential sweep of exact single-site `S²` Rodrigues precession steps along `sched`. -/
def sweepPrecess3 {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (h : Fin n → Fin 3 → ℝ) :
    List (Fin n × ℝ) → (Fin n → Fin 3 → ℝ) → (Fin n → Fin 3 → ℝ)
  | [], x => x
  | (i, θ) :: rest, x => sweepPrecess3 g k h rest (singleSitePrecess3 g k h x i θ)

/-- Unit vector maximizing `⟨m, v⟩` over `S^{D-1}` (retaining `fallback` when `v = 0`). -/
def alignVecToField {D : ℕ} (v fallback : Fin D → ℝ) : Fin D → ℝ :=
  if v = 0 then fallback else (1 / Real.sqrt (vecNormSq v)) • v

/-- Single-site `S^{D-1}` coordinate alignment step along `effField g k h x i`. -/
def singleSiteAlignVec {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (h : Fin n → Fin D → ℝ)
    (x : Fin n → Fin D → ℝ) (i : Fin n) : Fin n → Fin D → ℝ :=
  Function.update x i (alignVecToField (effField g k h x i) (x i))

/-- Sequential (Gauss–Seidel) `S^{D-1}` alignment sweep across `sites`. -/
def sweepAlignVec {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (h : Fin n → Fin D → ℝ) :
    List (Fin n) → (Fin n → Fin D → ℝ) → (Fin n → Fin D → ℝ)
  | [], x => x
  | i :: rest, x => sweepAlignVec g k h rest (singleSiteAlignVec g k h x i)

/-- Inertia-stabilized synchronous (parallel) `S^{D-1}` alignment step along
`d i • x i + effField g k h x i`. -/
def syncAlignVec {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (h : Fin n → Fin D → ℝ)
    (d : Fin n → ℝ) (x : Fin n → Fin D → ℝ) : Fin n → Fin D → ℝ :=
  fun i => alignVecToField (d i • x i + effField g k h x i) (x i)

/-- Open-law living CLR bond half-step on unit spins `x : Fin n → Fin D → ℝ`:
`k'_e = max(0, k_e + vecProfileClr P (w e * η) r (x_{src e}) (x_{dst e}) (k e))`. -/
def openLawVecBondStep (P : CLRProfile) {D n m : ℕ} (η r : ℝ) (w : Fin m → ℝ)
    (g : BondGraph n m) (x : Fin n → Fin D → ℝ) (k : Fin m → ℝ) : Fin m → ℝ :=
  fun e => max 0 (k e + vecProfileClr P (w e * η) r (x (g.src e)) (x (g.dst e)) (k e))

/-- Full 3-stage alternating Living LLG step (sequential Rodrigues precession → sequential `S²`
alignment sweep → open-law CLR bond step). -/
def alternatingLLGSweepStep (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ)
    (g : BondGraph n m) (h : Fin n → Fin 3 → ℝ)
    (precessSched : List (Fin n × ℝ)) (alignSites : List (Fin n))
    (st : (Fin n → Fin 3 → ℝ) × (Fin m → ℝ)) :
    (Fin n → Fin 3 → ℝ) × (Fin m → ℝ) :=
  let x1 := sweepPrecess3 g st.2 h precessSched st.1
  let x2 := sweepAlignVec g st.2 h alignSites x1
  (x2, openLawVecBondStep P η r w g x2 st.2)

/-- Iterated `T`-step whole-network alternating Living LLG sweep trajectory. -/
def alternatingLLGSweepTraj (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ)
    (g : BondGraph n m) (h : Fin n → Fin 3 → ℝ)
    (precessSched : List (Fin n × ℝ)) (alignSites : List (Fin n)) :
    ℕ → (Fin n → Fin 3 → ℝ) × (Fin m → ℝ) → (Fin n → Fin 3 → ℝ) × (Fin m → ℝ)
  | 0, st => st
  | T + 1, st =>
      alternatingLLGSweepStep P η r w g h precessSched alignSites
        (alternatingLLGSweepTraj P η r w g h precessSched alignSites T st)

/-- Full 3-stage alternating Living LLG step (sequential Rodrigues precession → inertia-stabilized
parallel `S²` alignment → open-law CLR bond step). -/
def alternatingLLGSyncStep (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ)
    (δ : Fin n → ℝ) (g : BondGraph n m) (h : Fin n → Fin 3 → ℝ)
    (precessSched : List (Fin n × ℝ))
    (st : (Fin n → Fin 3 → ℝ) × (Fin m → ℝ)) :
    (Fin n → Fin 3 → ℝ) × (Fin m → ℝ) :=
  let x1 := sweepPrecess3 g st.2 h precessSched st.1
  let d : Fin n → ℝ := fun i => siteDeg g st.2 i + δ i
  let x2 := syncAlignVec g st.2 h d x1
  (x2, openLawVecBondStep P η r w g x2 st.2)

/-- Iterated `T`-step whole-network inertia-stabilized synchronous alternating Living LLG trajectory. -/
def alternatingLLGSyncTraj (P : CLRProfile) {n m : ℕ} (η r : ℝ) (w : Fin m → ℝ)
    (δ : Fin n → ℝ) (g : BondGraph n m) (h : Fin n → Fin 3 → ℝ)
    (precessSched : List (Fin n × ℝ)) :
    ℕ → (Fin n → Fin 3 → ℝ) × (Fin m → ℝ) → (Fin n → Fin 3 → ℝ) × (Fin m → ℝ)
  | 0, st => st
  | T + 1, st =>
      alternatingLLGSyncStep P η r w δ g h precessSched
        (alternatingLLGSyncTraj P η r w δ g h precessSched T st)

/-- Smooth unit-sphere tangent curve `s ↦ (u + s v) / ‖u + s v‖` realizing `(u, v)` at `s = 0`
whenever `vecNormSq u = 1` and `dotProduct u v = 0`. -/
def sphereTangentCurve {D : ℕ} (u v : Fin D → ℝ) (s : ℝ) : Fin D → ℝ :=
  (1 / Real.sqrt (vecNormSq (u + s • v))) • (u + s • v)

/-- 1-site, 0-bond graph for external-field Larmor precession witness. -/
def singleSiteGraph : BondGraph 1 0 where
  src := Fin.elim0
  dst := Fin.elim0

/-- 2-site, 1-bond graph joining site `0` to site `1`. -/
def twoSiteOneBondGraph : BondGraph 2 1 where
  src := ![0]
  dst := ![1]

/-- 4-site, 2-bond graph with bond `0` joining `0 ↔ 1` (contradicted stale pair) and bond `1`
joining `2 ↔ 3` (supported aligned pair). -/
def fourSiteTwoBondGraph : BondGraph 4 2 where
  src := ![0, 2]
  dst := ![1, 3]

/-- Canonical `x`-axis unit vector `(1, 0, 0)` in `ℝ³`. -/
def eX3 : Fin 3 → ℝ := ![1, 0, 0]

/-- Canonical `y`-axis unit vector `(0, 1, 0)` in `ℝ³`. -/
def eY3 : Fin 3 → ℝ := ![0, 1, 0]

/-- Tilted stale-bond trap spin `0`: `(1/4, √15/4, 0)`. -/
def trapSpin0 : Fin 3 → ℝ := ![1 / 4, Real.sqrt 15 / 4, 0]

/-- Tilted stale-bond trap spin `1`: `(-1/4, √15/4, 0)`. -/
def trapSpin1 : Fin 3 → ℝ := ![-(1 / 4), Real.sqrt 15 / 4, 0]

/-- External field profile for the stale-bond separation witness: `![6 e_x, -6 e_x, 6 e_x, 6 e_x]`. -/
def trapExtField : Fin 4 → Fin 3 → ℝ := ![(6 : ℝ) • eX3, (-6 : ℝ) • eX3, (6 : ℝ) • eX3, (6 : ℝ) • eX3]

/-- Initial 4-spin trap configuration `![trapSpin0, trapSpin1, eX3, eX3]`. -/
def trapInitSpins : Fin 4 → Fin 3 → ℝ := ![trapSpin0, trapSpin1, eX3, eX3]

/-- External-field-aligned 4-spin configuration `![eX3, -eX3, eX3, eX3]`. -/
def trapAlignedSpins : Fin 4 → Fin 3 → ℝ := ![eX3, -eX3, eX3, eX3]

/-- Initial bond strengths `![12, 1]` (stale strong contradicted bond `12`, supported aligned bond `1`). -/
def trapInitBonds : Fin 2 → ℝ := ![12, 1]

end CoreDefinitions

/-! ## Section 1 — Private Algebraic, Quaternion, Orthogonal, Calculus & Ascent Helpers -/

section PrivateHelpers

private lemma vecNormSq_nonneg {D : ℕ} (v : Fin D → ℝ) : 0 ≤ vecNormSq v := by
  unfold vecNormSq dotProduct
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)

private lemma vecNormSq_eq_zero_iff {D : ℕ} (v : Fin D → ℝ) : vecNormSq v = 0 ↔ v = 0 := by
  constructor
  · intro hv
    unfold vecNormSq dotProduct at hv
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => mul_self_nonneg (v i))).mp hv
    funext i
    have hi := hall i (Finset.mem_univ i)
    exact mul_self_eq_zero.mp hi
  · rintro rfl
    simp [vecNormSq, dotProduct]

private lemma vecNormSq_pos_of_ne_zero {D : ℕ} {v : Fin D → ℝ} (hv : v ≠ 0) : 0 < vecNormSq v :=
  lt_of_le_of_ne (vecNormSq_nonneg v) (Ne.symm fun h => hv ((vecNormSq_eq_zero_iff v).mp h))

private lemma vecNormSq_smul {D : ℕ} (a : ℝ) (v : Fin D → ℝ) :
    vecNormSq (a • v) = a ^ 2 * vecNormSq v := by
  unfold vecNormSq dotProduct
  simp only [Pi.smul_apply, smul_eq_mul]
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun _ _ => by ring

private lemma vecNormSq_sub_eq {D : ℕ} (u v : Fin D → ℝ) :
    vecNormSq (u - v) = vecNormSq u - 2 * dotProduct u v + vecNormSq v := by
  unfold vecNormSq dotProduct
  simp only [Pi.sub_apply]
  have h : ∀ i : Fin D, (u i - v i) * (u i - v i) = u i * u i - 2 * (u i * v i) + v i * v i :=
    fun _ => by ring
  simp_rw [h, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]

private lemma vecNormSq_add_eq {D : ℕ} (u v : Fin D → ℝ) :
    vecNormSq (u + v) = vecNormSq u + 2 * dotProduct u v + vecNormSq v := by
  unfold vecNormSq dotProduct
  simp only [Pi.add_apply]
  have h : ∀ i : Fin D, (u i + v i) * (u i + v i) = u i * u i + 2 * (u i * v i) + v i * v i :=
    fun _ => by ring
  simp_rw [h, Finset.sum_add_distrib, ← Finset.mul_sum]

private lemma dotProduct_le_sqrt_mul {D : ℕ} (u v : Fin D → ℝ) :
    |dotProduct u v| ≤ Real.sqrt (vecNormSq u) * Real.sqrt (vecNormSq v) := by
  have hcs : (dotProduct u v) ^ 2 ≤ vecNormSq u * vecNormSq v := by
    unfold vecNormSq dotProduct
    simpa [pow_two] using Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin D)) u v
  have h1 : Real.sqrt ((dotProduct u v) ^ 2) ≤ Real.sqrt (vecNormSq u * vecNormSq v) :=
    Real.sqrt_le_sqrt hcs
  rw [Real.sqrt_sq_eq_abs, Real.sqrt_mul (vecNormSq_nonneg u)] at h1
  exact h1

private lemma unit_dot_mem_Icc {D : ℕ} {u v : Fin D → ℝ}
    (hu : vecNormSq u = 1) (hv : vecNormSq v = 1) :
    -1 ≤ dotProduct u v ∧ dotProduct u v ≤ 1 := by
  have h := dotProduct_le_sqrt_mul u v
  rw [hu, hv, Real.sqrt_one, mul_one] at h
  exact abs_le.mp h

private lemma unit_dot_le_norm {D : ℕ} {u : Fin D → ℝ} (hu : vecNormSq u = 1) (v : Fin D → ℝ) :
    dotProduct u v ≤ Real.sqrt (vecNormSq v) := by
  have h := dotProduct_le_sqrt_mul u v
  rw [hu, Real.sqrt_one, one_mul] at h
  exact le_trans (le_abs_self _) h

private lemma cos_vecBondAngle_eq_dot {D : ℕ} {u v : Fin D → ℝ}
    (hu : vecNormSq u = 1) (hv : vecNormSq v = 1) :
    Real.cos (vecBondAngle u v) = dotProduct u v := by
  unfold vecBondAngle
  have h := unit_dot_mem_Icc hu hv
  exact Real.cos_arccos h.1 h.2

private lemma vecProfileClr_eq_formula (P : CLRProfile) (η r : ℝ) {D : ℕ} {u v : Fin D → ℝ}
    (hu : vecNormSq u = 1) (hv : vecNormSq v = 1) (k : ℝ) :
    vecProfileClr P η r u v k = η * (P.R k * dotProduct u v - 2 * r⁻¹ * k) := by
  unfold vecProfileClr profileClr
  rw [cos_vecBondAngle_eq_dot hu hv]

private lemma vecProfileClr_r0_eq_spine_clr (η r : ℝ) {D : ℕ} (u v : Fin D → ℝ) (k : ℝ) :
    vecProfileClr r0Profile η r u v k = Spine.clr η r⁻¹ (vecBondAngle u v) k := by
  unfold vecProfileClr profileClr r0Profile Spine.clr
  rfl

private lemma eqSpin_normSq (θ : ℝ) : vecNormSq (eqSpin θ) = 1 := by
  simp only [vecNormSq, dotProduct, eqSpin, Fin.sum_univ_three, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  nlinarith [Real.cos_sq_add_sin_sq θ]

private lemma eqSpin_dot (a b : ℝ) : dotProduct (eqSpin a) (eqSpin b) = Real.cos (a - b) := by
  simp only [dotProduct, eqSpin, Fin.sum_univ_three, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Real.cos_sub]
  ring

private lemma eX3_normSq : vecNormSq eX3 = 1 := by
  simp [vecNormSq, dotProduct, eX3, Fin.sum_univ_three]

private lemma eY3_normSq : vecNormSq eY3 = 1 := by
  simp [vecNormSq, dotProduct, eY3, Fin.sum_univ_three]

private lemma neg_eX3_normSq : vecNormSq (-eX3) = 1 := by
  simp [vecNormSq, dotProduct, eX3, Fin.sum_univ_three]

private lemma trapSpin0_normSq : vecNormSq trapSpin0 = 1 := by
  simp only [vecNormSq, dotProduct, trapSpin0, Fin.sum_univ_three, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  have h15 : Real.sqrt 15 * Real.sqrt 15 = 15 := Real.mul_self_sqrt (by norm_num)
  nlinarith

private lemma trapSpin1_normSq : vecNormSq trapSpin1 = 1 := by
  simp only [vecNormSq, dotProduct, trapSpin1, Fin.sum_univ_three, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  have h15 : Real.sqrt 15 * Real.sqrt 15 = 15 := Real.mul_self_sqrt (by norm_num)
  nlinarith

/-! ### 3D Cross-Product & Skew-Generator Identities -/

private lemma cross3_self (u : Fin 3 → ℝ) : cross3 u u = 0 := by
  funext i; fin_cases i <;> simp [cross3] <;> ring

private lemma cross3_anticomm (u v : Fin 3 → ℝ) : cross3 u v = -cross3 v u := by
  funext i; fin_cases i <;> simp [cross3] <;> ring

private lemma dot_cross3_left (u v : Fin 3 → ℝ) : dotProduct u (cross3 u v) = 0 := by
  simp only [dotProduct, cross3, Fin.sum_univ_three, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  ring

private lemma dot_cross3_right (u v : Fin 3 → ℝ) : dotProduct v (cross3 u v) = 0 := by
  simp only [dotProduct, cross3, Fin.sum_univ_three, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  ring

private lemma cross3_triple (a b c : Fin 3 → ℝ) :
    cross3 a (cross3 b c) = dotProduct a c • b - dotProduct a b • c := by
  funext i
  fin_cases i <;>
    simp [dotProduct, cross3, Fin.sum_univ_three] <;>
    ring

private lemma neg_cross3_cross3_unit {m : Fin 3 → ℝ} (hm : vecNormSq m = 1) (H : Fin 3 → ℝ) :
    -cross3 m (cross3 m H) = tangentProjVec m H := by
  rw [cross3_triple]
  have hmm : dotProduct m m = 1 := hm
  rw [hmm, one_smul]
  unfold tangentProjVec
  funext i; simp only [Pi.neg_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring

private lemma cross3_lagrange (u v : Fin 3 → ℝ) :
    vecNormSq (cross3 u v) = vecNormSq u * vecNormSq v - (dotProduct u v) ^ 2 := by
  simp only [vecNormSq, dotProduct, cross3, Fin.sum_univ_three, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  ring

private lemma vecNormSq_tangentProjVec {D : ℕ} {m : Fin D → ℝ} (hm : vecNormSq m = 1)
    (H : Fin D → ℝ) :
    vecNormSq (tangentProjVec m H) = vecNormSq H - (dotProduct m H) ^ 2 := by
  unfold tangentProjVec
  rw [vecNormSq_sub_eq, dotProduct_smul, smul_eq_mul, dotProduct_comm H m,
    vecNormSq_smul, hm]
  ring

private lemma dot_tangentProjVec_self {D : ℕ} {m : Fin D → ℝ} (hm : vecNormSq m = 1)
    (H : Fin D → ℝ) :
    dotProduct m (tangentProjVec m H) = 0 := by
  unfold tangentProjVec
  rw [dotProduct_sub, dotProduct_smul, smul_eq_mul]
  have hmm : dotProduct m m = 1 := hm
  rw [hmm]; ring

private lemma dot_field_tangentProjVec {D : ℕ} {m : Fin D → ℝ} (hm : vecNormSq m = 1)
    (H : Fin D → ℝ) :
    dotProduct H (tangentProjVec m H) = vecNormSq (tangentProjVec m H) := by
  rw [vecNormSq_tangentProjVec hm H]
  unfold tangentProjVec
  rw [dotProduct_sub, dotProduct_smul, smul_eq_mul, dotProduct_comm H m]
  unfold vecNormSq; ring

private lemma cross3_smul_left (c : ℝ) (u v : Fin 3 → ℝ) :
    cross3 (c • u) v = c • cross3 u v := by
  funext i; fin_cases i <;> simp [cross3] <;> ring

private lemma cross3_smul_right (c : ℝ) (u v : Fin 3 → ℝ) :
    cross3 u (c • v) = c • cross3 u v := by
  funext i; fin_cases i <;> simp [cross3] <;> ring

private lemma cross3_add_right (u v w : Fin 3 → ℝ) :
    cross3 u (v + w) = cross3 u v + cross3 u w := by
  funext i; fin_cases i <;> simp [cross3] <;> ring

private lemma cross3_sub_right (u v w : Fin 3 → ℝ) :
    cross3 u (v - w) = cross3 u v - cross3 u w := by
  funext i; fin_cases i <;> simp [cross3] <;> ring

private lemma crossMat3_transpose (H : Fin 3 → ℝ) : (crossMat3 H)ᵀ = -crossMat3 H := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [crossMat3]

private lemma crossMat3_mulVec (H m : Fin 3 → ℝ) : crossMat3 H *ᵥ m = -cross3 m H := by
  funext i
  fin_cases i <;>
    simp [crossMat3, cross3, Matrix.mulVec, dotProduct, Fin.sum_univ_three] <;>
    ring

private lemma skew_dot_self_zero {D : ℕ} {Ω : Matrix (Fin D) (Fin D) ℝ} (hΩ : Ωᵀ = -Ω)
    (v : Fin D → ℝ) :
    dotProduct v (Ω *ᵥ v) = 0 := by
  have h1 : dotProduct v (Ω *ᵥ v) = dotProduct (Ωᵀ *ᵥ v) v := by
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
  rw [hΩ, Matrix.neg_mulVec, neg_dotProduct, dotProduct_comm (Ω *ᵥ v) v] at h1
  linarith

private lemma skewLLGRHS_three_eq_llgRHS (γ α : ℝ) {m : Fin 3 → ℝ} (hm : vecNormSq m = 1)
    (H : Fin 3 → ℝ) :
    skewLLGRHS (γ • crossMat3 H) α m H = llgRHS γ α m H := by
  unfold skewLLGRHS llgRHS
  rw [Matrix.smul_mulVec, crossMat3_mulVec, ← neg_cross3_cross3_unit hm H]
  funext i; simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Pi.neg_apply, smul_eq_mul]; ring

private lemma llgRHS_dot_self_zero (γ α : ℝ) (m H : Fin 3 → ℝ) :
    dotProduct m (llgRHS γ α m H) = 0 := by
  unfold llgRHS
  rw [dotProduct_sub, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
    dot_cross3_left, dot_cross3_left]
  ring

private lemma llgChiralCirc_llgRHS (γ α : ℝ) {m : Fin 3 → ℝ} (hm : vecNormSq m = 1)
    (H : Fin 3 → ℝ) :
    llgChiralCirc m H (llgRHS γ α m H) = γ * vecNormSq (cross3 m H) := by
  unfold llgChiralCirc llgRHS
  rw [cross3_sub_right, cross3_smul_right, cross3_smul_right]
  have htriple3 : cross3 m (cross3 m (cross3 m H)) = -cross3 m H := by
    rw [cross3_triple, dot_cross3_left, zero_smul, zero_sub]
    have hmm : dotProduct m m = 1 := hm
    rw [hmm, one_smul]
  rw [htriple3, dotProduct_sub, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
    dotProduct_neg, dot_cross3_right, neg_zero, mul_zero, sub_zero]
  have hswap : dotProduct H (cross3 m (cross3 m H)) = -vecNormSq (cross3 m H) := by
    rw [cross3_triple]
    have hmm : dotProduct m m = 1 := hm
    rw [hmm, one_smul, dotProduct_sub, dotProduct_smul, smul_eq_mul, dotProduct_comm H m,
      cross3_lagrange, hm, one_mul]
    unfold vecNormSq; ring
  rw [hswap]; ring

private lemma dot_cross3_llgRHS (γ α : ℝ) {m : Fin 3 → ℝ} (hm : vecNormSq m = 1)
    (H : Fin 3 → ℝ) :
    dotProduct (cross3 m H) (llgRHS γ α m H) = -γ * vecNormSq (cross3 m H) := by
  unfold llgRHS
  rw [dotProduct_sub, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
  have horth : dotProduct (cross3 m H) (cross3 m (cross3 m H)) = 0 := dot_cross3_right m (cross3 m H)
  have _ := hm
  rw [horth, mul_zero, sub_zero]
  unfold vecNormSq; ring

private lemma gilbert_iff_ll (γG αG : ℝ) {m : Fin 3 → ℝ} (hm : vecNormSq m = 1)
    (H v : Fin 3 → ℝ) :
    v = (-γG) • cross3 m H + αG • cross3 m v ↔
      v = llgRHS (γG / (1 + αG ^ 2)) (γG * αG / (1 + αG ^ 2)) m H := by
  have hden : (0 : ℝ) < 1 + αG ^ 2 := by positivity
  have hden_ne : 1 + αG ^ 2 ≠ 0 := hden.ne'
  constructor
  · intro hv
    have hmv : dotProduct m v = 0 := by
      rw [hv, dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
        dot_cross3_left, dot_cross3_left]
      ring
    have hmxv : cross3 m v = (-γG) • cross3 m (cross3 m H) - αG • v := by
      conv_lhs => rw [hv]
      rw [cross3_add_right, cross3_smul_right, cross3_smul_right, cross3_triple m m v, hmv,
        zero_smul, zero_sub]
      have hmm : dotProduct m m = 1 := hm
      rw [hmm, one_smul]
      funext i; simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Pi.neg_apply, smul_eq_mul]
      ring
    have hcomb : (1 + αG ^ 2) • v =
        (-γG) • cross3 m H - (γG * αG) • cross3 m (cross3 m H) := by
      have h1 : v = (-γG) • cross3 m H + αG • ((-γG) • cross3 m (cross3 m H) - αG • v) := by
        conv_lhs => rw [hv, hmxv]
      funext i
      have hi := congrFun h1 i
      simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul] at hi ⊢
      linarith
    funext i
    have hi := congrFun hcomb i
    simp only [Pi.smul_apply, Pi.sub_apply, smul_eq_mul] at hi
    unfold llgRHS
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    have hdiv : v i = ((-γG) * cross3 m H i - (γG * αG) * cross3 m (cross3 m H) i) / (1 + αG ^ 2) :=
      (eq_div_iff hden_ne).mpr (by linarith)
    rw [hdiv]; field_simp [hden_ne]
  · intro hv
    have htriple3 : cross3 m (cross3 m (cross3 m H)) = -cross3 m H := by
      rw [cross3_triple, dot_cross3_left, zero_smul, zero_sub]
      have hmm : dotProduct m m = 1 := hm
      rw [hmm, one_smul]
    have hmxv : cross3 m v =
        (-(γG / (1 + αG ^ 2))) • cross3 m (cross3 m H) +
          (γG * αG / (1 + αG ^ 2)) • cross3 m H := by
      rw [hv]; unfold llgRHS
      rw [cross3_sub_right, cross3_smul_right, cross3_smul_right, htriple3]
      funext i; simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.neg_apply, smul_eq_mul]
      ring
    rw [hmxv, hv]; unfold llgRHS
    funext i
    simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    field_simp [hden_ne]; ring

/-! ### Quaternion / `SpineSU2` Rooting Lemmas -/

private lemma inner_spinQuat (u v : Fin 3 → ℝ) : ⟪spinQuat u, spinQuat v⟫ = dotProduct u v := by
  rw [Quaternion.inner_def]
  unfold spinQuat dotProduct
  rw [Fin.sum_univ_three]
  simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star]
  ring

private lemma spinQuat_add (u v : Fin 3 → ℝ) : spinQuat (u + v) = spinQuat u + spinQuat v := by
  ext <;> simp [spinQuat]

private lemma spinQuat_sub (u v : Fin 3 → ℝ) : spinQuat (u - v) = spinQuat u - spinQuat v := by
  ext <;> simp [spinQuat]

private lemma spinQuat_smul (c : ℝ) (u : Fin 3 → ℝ) : spinQuat (c • u) = c • spinQuat u := by
  ext <;> simp [spinQuat]

private lemma spinQuat_zero : spinQuat 0 = 0 := by
  ext <;> simp [spinQuat]

private lemma spinQuat_sum {ι : Type*} (s : Finset ι) (f : ι → Fin 3 → ℝ) :
    spinQuat (∑ i ∈ s, f i) = ∑ i ∈ s, spinQuat (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [spinQuat_zero]
  | insert a s ha ih =>
      rw [Finset.sum_insert ha, Finset.sum_insert ha, spinQuat_add, ih]

private lemma spinQuat_tangentProjVec (m H : Fin 3 → ℝ) :
    spinQuat (tangentProjVec m H) = tangentProj (spinQuat m) (spinQuat H) := by
  unfold tangentProjVec tangentProj
  rw [spinQuat_sub, spinQuat_smul, inner_spinQuat, dotProduct_comm H m]

private lemma spinQuat_neg_cross3_cross3_eq_neg_loheRHS {m : Fin 3 → ℝ} (hm : vecNormSq m = 1)
    (H : Fin 3 → ℝ) :
    spinQuat (-cross3 m (cross3 m H)) = -loheRHS (spinQuat m) (spinQuat H) := by
  have hzz : ⟪spinQuat m, spinQuat m⟫ = 1 := by rw [inner_spinQuat]; exact hm
  rw [neg_cross3_cross3_unit hm H, spinQuat_tangentProjVec, loheRHS_eq_neg_tangentProj hzz, neg_neg]

private lemma su2Energy_spinSU2State_bondCoupling {n m : ℕ} (g : BondGraph n m)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) (x : Fin n → Fin 3 → ℝ)
    (hx : ∀ i, vecNormSq (x i) = 1) :
    SpineSU2.su2Energy (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) =
      -2 * ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
  unfold spinSU2State
  rw [su2Energy_ofQuat]
  unfold quatEnergy Kr bondCoupling
  simp only [NNReal.coe_one, one_smul, one_mul, NNReal.coe_sum, inner_spinQuat]
  rw [mul_neg, show -(2 : ℝ) * _ = -(2 * _) by ring, neg_inj, Finset.mul_sum]
  have hterm : ∀ (e : Fin m) (i j : Fin n),
      ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ) *
        dotProduct (x i) (x j) =
      if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0 := by
    intro e i j
    by_cases h1 : g.src e = i <;> by_cases h2 : g.dst e = j <;>
      simp [h1, h2, Real.coe_toNNReal (k e) (hk e)]
  have hsum : ∑ i : Fin n, ∑ j : Fin n,
        (∑ e : Fin m, ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ)) *
          dotProduct (x i) (x j) =
      ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
    simp_rw [Finset.sum_mul, hterm]
    calc
      ∑ i : Fin n, ∑ j : Fin n, ∑ e : Fin m,
          (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0)
        = ∑ i : Fin n, ∑ e : Fin m, ∑ j : Fin n,
          (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0) :=
            Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = ∑ e : Fin m, ∑ i : Fin n, ∑ j : Fin n,
          (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0) :=
            Finset.sum_comm
      _ = ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
            refine Finset.sum_congr rfl fun e _ => ?_
            simp [Finset.sum_ite_eq]
  rw [← Finset.mul_sum, hsum]

private lemma s2NetworkFreeCap_eq_sdNetworkFreeCap (P : CLRProfile) {n m : ℕ} (g : BondGraph n m)
    (r : ℝ) (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) :
    s2NetworkFreeCap P g r h x hx k = sdNetworkFreeCap P g r h x k := by
  unfold s2NetworkFreeCap sdNetworkFreeCap
  rw [su2Energy_spinSU2State_bondCoupling g k hk x hx]
  ring

private lemma s2NetworkFreeCap_eqSpin_eq_networkFreeCap (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (r : ℝ) (φ : Fin n → ℝ) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) :
    s2NetworkFreeCap P g r (fun _ => 0) (fun i => eqSpin (φ i)) (fun i => eqSpin_normSq (φ i)) k =
      FiniteStepAlternatingCoherenceAscent.networkFreeCap P g r φ k := by
  rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P g r _ _ _ k hk]
  unfold sdNetworkFreeCap FiniteStepAlternatingCoherenceAscent.networkFreeCap
  rw [energy_unit_eq_bondEnergy]
  unfold JointCoherenceAscent.energy bondDiff
  simp only [zero_dotProduct, Finset.sum_const_zero, add_zero, neg_neg,
    Real.coe_toNNReal _ (hk _)]
  congr 1
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [eqSpin_dot]

private lemma su2Flow_spinSU2State_eq_llgDamping {n m : ℕ} (g : BondGraph n m)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) (x : Fin n → Fin 3 → ℝ)
    (hx : ∀ i, vecNormSq (x i) = 1) (α : ℝ) (i : Fin n) :
    Quaternion.toMatrixℂ (spinQuat (llgRHS 0 α (x i) (siteField g k x i))) =
      α • SpineSU2.su2Flow (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) i := by
  unfold spinSU2State
  rw [su2Flow_ofQuat_eq_tangentProj]
  have hdrive : (2 : ℝ) • quatDrive (symAmpK (bondCoupling g (fun e => (k e).toNNReal)) (fun _ => 1))
      (fun _ _ => 1) (fun j => spinQuat (x j)) i = spinQuat (siteField g k x i) := by
    unfold quatDrive symAmpK Kr bondCoupling siteField
    simp only [NNReal.coe_one, mul_one, one_mul, NNReal.coe_sum, Finset.smul_sum, smul_smul]
    have hcoeff : ∀ j : Fin n,
        2 * ((∑ e : Fin m, ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ)) +
             (∑ e : Fin m, ((if g.src e = j ∧ g.dst e = i then (k e).toNNReal else 0 : NNReal) : ℝ))) / 2 =
        ∑ e : Fin m, ((if g.src e = i ∧ g.dst e = j then k e else 0) +
                      (if g.src e = j ∧ g.dst e = i then k e else 0)) := by
      intro j
      rw [mul_div_cancel_left₀ _ two_ne_zero, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun e _ => ?_
      split_ifs <;> simp [Real.coe_toNNReal (k e) (hk e)]
    simp_rw [show ∀ j, 2 * (((∑ e : Fin m, ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ)) +
        (∑ e : Fin m, ((if g.src e = j ∧ g.dst e = i then (k e).toNNReal else 0 : NNReal) : ℝ))) / 2) =
        2 * ((∑ e : Fin m, ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ)) +
        (∑ e : Fin m, ((if g.src e = j ∧ g.dst e = i then (k e).toNNReal else 0 : NNReal) : ℝ))) / 2 by
      intro _; ring, hcoeff]
    simp_rw [Finset.sum_smul, add_smul]
    rw [Finset.sum_comm, spinQuat_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Finset.sum_add_distrib, spinQuat_add, spinQuat_smul, spinQuat_smul]
    have h1 : ∑ j : Fin n, (if g.src e = i ∧ g.dst e = j then k e else 0) • spinQuat (x j) =
        (if g.src e = i then k e else 0) • spinQuat (x (g.dst e)) := by
      by_cases hs : g.src e = i
      · simp [hs, Finset.sum_ite_eq]
      · simp [hs]
    have h2 : ∑ j : Fin n, (if g.src e = j ∧ g.dst e = i then k e else 0) • spinQuat (x j) =
        (if g.dst e = i then k e else 0) • spinQuat (x (g.src e)) := by
      by_cases hd : g.dst e = i
      · simp [hd, Finset.sum_ite_eq]
      · simp [hd]
    rw [h1, h2]
  have htp_smul : (2 : ℝ) • tangentProj (spinQuat (x i))
      (quatDrive (symAmpK (bondCoupling g (fun e => (k e).toNNReal)) (fun _ => 1))
        (fun _ _ => 1) (fun j => spinQuat (x j)) i) =
      tangentProj (spinQuat (x i)) (spinQuat (siteField g k x i)) := by
    rw [← hdrive]
    unfold tangentProj
    rw [real_inner_smul_left, smul_sub, smul_smul]
  rw [htp_smul, ← map_smul, ← spinQuat_tangentProjVec, ← spinQuat_smul]
  congr 2
  unfold llgRHS
  rw [neg_zero, zero_smul, zero_sub, ← smul_neg, neg_cross3_cross3_unit (hx i)]

/-! ### Orthogonal Group `O(3)` / `O(D)` & Cross-Product Determinant Lemmas -/

private def colMat3 (a b c : Fin 3 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.of fun r j => ![a, b, c] j r

private lemma det_colMat3 (a b c : Fin 3 → ℝ) :
    (colMat3 a b c).det = dotProduct (cross3 a b) c := by
  rw [Matrix.det_fin_three]
  simp only [colMat3, Matrix.of_apply, dotProduct, cross3, Fin.sum_univ_three,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons]
  ring

private lemma mul_colMat3 (Q : Matrix (Fin 3) (Fin 3) ℝ) (a b c : Fin 3 → ℝ) :
    Q * colMat3 a b c = colMat3 (Q *ᵥ a) (Q *ᵥ b) (Q *ᵥ c) := by
  ext r j
  fin_cases j <;>
    simp [colMat3, Matrix.mul_apply, Matrix.mulVec, dotProduct]

private lemma orth_dot {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (u v : Fin D → ℝ) :
    dotProduct (Q *ᵥ u) (Q *ᵥ v) = dotProduct u v := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec]

private lemma orth_vecNormSq {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (u : Fin D → ℝ) :
    vecNormSq (Q *ᵥ u) = vecNormSq u :=
  orth_dot hQ u u

private lemma orth_det_sq {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1) :
    Q.det * Q.det = 1 := by
  have h := congrArg Matrix.det hQ
  rw [Matrix.det_mul, Matrix.det_transpose, Matrix.det_one] at h
  exact h

private lemma orth_cross3 {Q : Matrix (Fin 3) (Fin 3) ℝ} (hQ : Qᵀ * Q = 1)
    (u v : Fin 3 → ℝ) :
    Q *ᵥ cross3 u v = Q.det • cross3 (Q *ᵥ u) (Q *ᵥ v) := by
  have hQ' : Q * Qᵀ = 1 := mul_eq_one_comm.mp hQ
  have hdet2 : Q.det * Q.det = 1 := orth_det_sq hQ
  have hdot : ∀ w : Fin 3 → ℝ,
      dotProduct (Q *ᵥ cross3 u v) w = dotProduct (Q.det • cross3 (Q *ᵥ u) (Q *ᵥ v)) w := by
    intro w
    have h1 : dotProduct (cross3 (Q *ᵥ u) (Q *ᵥ v)) w =
        Q.det * dotProduct (Q *ᵥ cross3 u v) w := by
      have hw : Q *ᵥ (Qᵀ *ᵥ w) = w := by rw [Matrix.mulVec_mulVec, hQ', Matrix.one_mulVec]
      conv_lhs => rw [← hw]
      rw [← det_colMat3, ← mul_colMat3, Matrix.det_mul, det_colMat3,
        Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.transpose_transpose]
    rw [smul_dotProduct, smul_eq_mul, h1, ← mul_assoc, hdet2, one_mul]
  funext i
  have hi := hdot (Pi.single i 1)
  simpa [dotProduct_single] using hi

private lemma orth_crossMat3_conj {Q : Matrix (Fin 3) (Fin 3) ℝ} (hQ : Qᵀ * Q = 1)
    (γ : ℝ) (H : Fin 3 → ℝ) :
    Q * (γ • crossMat3 H) * Qᵀ = (Q.det * γ) • crossMat3 (Q *ᵥ H) := by
  have hQ' : Q * Qᵀ = 1 := mul_eq_one_comm.mp hQ
  have hmul : ∀ v : Fin 3 → ℝ,
      (Q * (γ • crossMat3 H) * Qᵀ) *ᵥ v = ((Q.det * γ) • crossMat3 (Q *ᵥ H)) *ᵥ v := by
    intro v
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.smul_mulVec, crossMat3_mulVec,
      Matrix.mulVec_smul, Matrix.mulVec_neg, orth_cross3 hQ, Matrix.mulVec_mulVec, hQ',
      Matrix.one_mulVec, Matrix.smul_mulVec, crossMat3_mulVec]
    funext i; simp only [Pi.smul_apply, Pi.neg_apply, smul_eq_mul]; ring
  ext r c
  have hc := congrFun (hmul (Pi.single c 1)) r
  simpa [Matrix.mulVec_single] using hc

private lemma orth_siteField {D n m : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ)
    (g : BondGraph n m) (k : Fin m → ℝ) (x : Fin n → Fin D → ℝ) (i : Fin n) :
    siteField g k (fun j => Q *ᵥ x j) i = Q *ᵥ siteField g k x i := by
  unfold siteField
  rw [Matrix.mulVec_sum]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul]

private lemma orth_effField {D n m : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ)
    (g : BondGraph n m) (k : Fin m → ℝ) (h : Fin n → Fin D → ℝ) (x : Fin n → Fin D → ℝ)
    (i : Fin n) :
    effField g k (fun j => Q *ᵥ h j) (fun j => Q *ᵥ x j) i = Q *ᵥ effField g k h x i := by
  unfold effField
  rw [Matrix.mulVec_add, orth_siteField]

private lemma orth_tangentProjVec {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (m H : Fin D → ℝ) :
    Q *ᵥ tangentProjVec m H = tangentProjVec (Q *ᵥ m) (Q *ᵥ H) := by
  unfold tangentProjVec
  rw [Matrix.mulVec_sub, Matrix.mulVec_smul, orth_dot hQ]

/-! ### Continuous-Time Calculus Helpers (`profileCost0` Derivative, Free-Capital Derivative, Sphere Curve) -/

private lemma profileCost0_hasDerivAt_of_r0_or_gww (P : CLRProfile)
    (hP : P = r0Profile ∨ P = gwwProfile) {r k : ℝ} (hr : 0 < r) (hk : 0 < k) :
    HasDerivAt (profileCost0 P r) (profileCostSlope P r k) k := by
  have hcons := (finite_step_whole_network_alternating_free_capital_ascent.1 P hP r hr).2.1
  have h1 : HasDerivAt (profileCost P r) (profileCostSlope P r k) k := by
    have hcont : ContinuousOn (profileCostSlope P r) (Set.Ioi (0 : ℝ)) := by
      unfold profileCostSlope
      refine ContinuousOn.div (by fun_prop) (continuousOn_const.mul (P.cont.mono Set.Ioi_subset_Ici_self)) ?_
      intro s hs
      exact mul_ne_zero hr.ne' (P.pos_on_pos hs).ne'
    have hmeas : StronglyMeasurableAtFilter (profileCostSlope P r) (nhds k) MeasureTheory.volume :=
      hcont.stronglyMeasurableAtFilter isOpen_Ioi k hk
    have hint : IntervalIntegrable (profileCostSlope P r) MeasureTheory.volume 1 k :=
      (hcont.mono fun s hs => by
        show 0 < s; rcases Set.mem_uIcc.mp hs with h | h <;> linarith).intervalIntegrable
    exact intervalIntegral.integral_hasDerivAt_right hint hmeas (hcont.continuousAt (isOpen_Ioi.mem_nhds hk))
  have heq : (fun s => profileCost0 P r s) =ᶠ[nhds k]
      (fun s => profileCost P r s + profileCost0 P r 1) := by
    filter_upwards [Ioi_mem_nhds hk] with s hs
    have hc := hcons 1 s (by norm_num) hs
    have hp1 : profileCost P r 1 = 0 := by unfold profileCost; simp
    linarith
  exact (h1.add_const (profileCost0 P r 1)).congr_of_eventuallyEq heq

private lemma dotProduct_hasDerivAt {D : ℕ} {u v : ℝ → Fin D → ℝ} {du dv : Fin D → ℝ} {t : ℝ}
    (hu : HasDerivAt u du t) (hv : HasDerivAt v dv t) :
    HasDerivAt (fun s => dotProduct (u s) (v s)) (dotProduct du (v t) + dotProduct (u t) dv) t := by
  unfold dotProduct
  have hcoord : ∀ a : Fin D, HasDerivAt (fun s => u s a * v s a)
      (du a * v t a + u t a * dv a) t := fun a =>
    ((hasDerivAt_pi.mp hu) a).mul ((hasDerivAt_pi.mp hv) a)
  have hsum := HasDerivAt.sum (u := Finset.univ) (fun a _ => hcoord a)
  rw [Finset.sum_add_distrib] at hsum
  convert hsum using 1
  funext s; simp

private lemma sdNetworkFreeCap_hasDerivAt (P : CLRProfile) (hP : P = r0Profile ∨ P = gwwProfile)
    {D n m : ℕ} (g : BondGraph n m) (r α : ℝ) (hr : 0 < r)
    (h : Fin n → Fin D → ℝ) (Ω : Fin n → Matrix (Fin D) (Fin D) ℝ)
    (η : Fin m → ℝ) (x : ℝ → Fin n → Fin D → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hx_unit : ∀ i, vecNormSq (x t i) = 1)
    (hk_pos : ∀ e, 0 < k t e)
    (hΩ_orth : ∀ i, dotProduct (effField g (k t) h (x t) i) (Ω i *ᵥ x t i) = 0)
    (hx_deriv : ∀ i, HasDerivAt (fun s => x s i)
      (skewLLGRHS (Ω i) α (x t i) (effField g (k t) h (x t) i)) t)
    (hk_deriv : ∀ e, HasDerivAt (fun s => k s e)
      (vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) :
    HasDerivAt (fun s => sdNetworkFreeCap P g r h (x s) (k s))
      (α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) +
        ∑ e : Fin m, η e * P.R (k t e) *
          (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2) t := by
  set vx : Fin n → Fin D → ℝ := fun i => skewLLGRHS (Ω i) α (x t i) (effField g (k t) h (x t) i)
  set vk : Fin m → ℝ := fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)
  have hbond : ∀ e : Fin m, HasDerivAt
      (fun s => k s e * dotProduct (x s (g.src e)) (x s (g.dst e)))
      (vk e * dotProduct (x t (g.src e)) (x t (g.dst e)) +
        k t e * (dotProduct (vx (g.src e)) (x t (g.dst e)) +
          dotProduct (x t (g.src e)) (vx (g.dst e)))) t := fun e =>
    (hk_deriv e).mul (dotProduct_hasDerivAt (hx_deriv (g.src e)) (hx_deriv (g.dst e)))
  have hsum_bond : HasDerivAt (fun s => ∑ e : Fin m, k s e * dotProduct (x s (g.src e)) (x s (g.dst e)))
      (∑ e : Fin m, (vk e * dotProduct (x t (g.src e)) (x t (g.dst e)) +
        k t e * (dotProduct (vx (g.src e)) (x t (g.dst e)) +
          dotProduct (x t (g.src e)) (vx (g.dst e))))) t := by
    have h1 := HasDerivAt.sum (u := Finset.univ) (fun e _ => hbond e)
    convert h1 using 1; funext s; simp
  have hext : ∀ i : Fin n, HasDerivAt (fun s => dotProduct (h i) (x s i))
      (dotProduct (h i) (vx i)) t := fun i => by
    have hd := dotProduct_hasDerivAt (hasDerivAt_const t (h i)) (hx_deriv i)
    simpa [zero_dotProduct] using hd
  have hsum_ext : HasDerivAt (fun s => ∑ i : Fin n, dotProduct (h i) (x s i))
      (∑ i : Fin n, dotProduct (h i) (vx i)) t := by
    have h1 := HasDerivAt.sum (u := Finset.univ) (fun i _ => hext i)
    convert h1 using 1; funext s; simp
  have hcost : ∀ e : Fin m, HasDerivAt (fun s => profileCost0 P r (k s e))
      (profileCostSlope P r (k t e) * vk e) t := fun e =>
    show HasDerivAt (profileCost0 P r ∘ fun s => k s e) (profileCostSlope P r (k t e) * vk e) t from
      (profileCost0_hasDerivAt_of_r0_or_gww P hP hr (hk_pos e)).comp t (hk_deriv e)
  have hsum_cost : HasDerivAt (fun s => ∑ e : Fin m, profileCost0 P r (k s e))
      (∑ e : Fin m, profileCostSlope P r (k t e) * vk e) t := by
    have h1 := HasDerivAt.sum (u := Finset.univ) (fun e _ => hcost e)
    convert h1 using 1; funext s; simp
  have htot := (hsum_bond.add hsum_ext).sub hsum_cost
  refine htot.congr_deriv ?_
  have hswap : ∑ e : Fin m, k t e *
      (dotProduct (vx (g.src e)) (x t (g.dst e)) + dotProduct (x t (g.src e)) (vx (g.dst e))) =
      ∑ i : Fin n, dotProduct (vx i) (siteField g (k t) (x t) i) := by
    have hrew : ∀ i : Fin n, dotProduct (vx i) (siteField g (k t) (x t) i) =
        ∑ e : Fin m,
          ((if g.src e = i then k t e * dotProduct (vx i) (x t (g.dst e)) else 0) +
           (if g.dst e = i then k t e * dotProduct (vx i) (x t (g.src e)) else 0)) := by
      intro i
      unfold siteField
      rw [dotProduct_sum]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
      split_ifs <;> ring
    simp_rw [hrew]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Finset.sum_add_distrib]
    have h1 : ∑ i : Fin n, (if g.src e = i then k t e * dotProduct (vx i) (x t (g.dst e)) else 0) =
        k t e * dotProduct (vx (g.src e)) (x t (g.dst e)) := by simp
    have h2 : ∑ i : Fin n, (if g.dst e = i then k t e * dotProduct (vx i) (x t (g.src e)) else 0) =
        k t e * dotProduct (vx (g.dst e)) (x t (g.src e)) := by simp
    rw [h1, h2, dotProduct_comm (vx (g.dst e)) (x t (g.src e))]; ring
  have hstate : ∑ i : Fin n, dotProduct (vx i) (effField g (k t) h (x t) i) =
      α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    dsimp only [vx]
    unfold skewLLGRHS
    rw [add_dotProduct, smul_dotProduct, smul_eq_mul, dotProduct_comm (Ω i *ᵥ x t i),
      hΩ_orth i, zero_add, dotProduct_comm, dot_field_tangentProjVec (hx_unit i)]
  have hbond_part : ∑ e : Fin m,
      (vk e * dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e) * vk e) =
      ∑ e : Fin m, η e * P.R (k t e) *
        (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2 := by
    refine Finset.sum_congr rfl fun e _ => ?_
    have hRne : P.R (k t e) ≠ 0 := (P.pos_on_pos (hk_pos e)).ne'
    dsimp only [vk]
    rw [vecProfileClr_eq_formula P (η e) r (hx_unit (g.src e)) (hx_unit (g.dst e)) (k t e)]
    unfold profileCostSlope
    field_simp [hr.ne', hRne]
  have hrearr :
      (∑ e : Fin m, (vk e * dotProduct (x t (g.src e)) (x t (g.dst e)) +
          k t e * (dotProduct (vx (g.src e)) (x t (g.dst e)) +
            dotProduct (x t (g.src e)) (vx (g.dst e))))) +
        ∑ i : Fin n, dotProduct (h i) (vx i) -
        ∑ e : Fin m, profileCostSlope P r (k t e) * vk e =
      (∑ i : Fin n, dotProduct (vx i) (effField g (k t) h (x t) i)) +
        ∑ e : Fin m, (vk e * dotProduct (x t (g.src e)) (x t (g.dst e)) -
          profileCostSlope P r (k t e) * vk e) := by
    rw [Finset.sum_add_distrib, hswap]
    have heff : ∑ i : Fin n, dotProduct (vx i) (effField g (k t) h (x t) i) =
        (∑ i : Fin n, dotProduct (vx i) (siteField g (k t) (x t) i)) +
          ∑ i : Fin n, dotProduct (h i) (vx i) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      unfold effField
      rw [dotProduct_add, dotProduct_comm (vx i) (h i)]
    rw [heff, Finset.sum_sub_distrib]
    ring
  rw [hrearr, hstate, hbond_part]

private lemma sphereTangentCurve_normSq {D : ℕ} {u v : Fin D → ℝ}
    (hu : vecNormSq u = 1) (huv : dotProduct u v = 0) (s : ℝ) :
    vecNormSq (sphereTangentCurve u v s) = 1 := by
  have hden : vecNormSq (u + s • v) = 1 + s ^ 2 * vecNormSq v := by
    rw [vecNormSq_add_eq, dotProduct_smul, smul_eq_mul, huv, vecNormSq_smul, hu]; ring
  have hpos : 0 < vecNormSq (u + s • v) := by
    rw [hden]; have hv := vecNormSq_nonneg v; nlinarith [sq_nonneg s]
  unfold sphereTangentCurve
  rw [vecNormSq_smul, div_pow, one_pow, Real.sq_sqrt hpos.le]
  field_simp [hpos.ne']

private lemma sphereTangentCurve_zero {D : ℕ} {u v : Fin D → ℝ} (hu : vecNormSq u = 1) :
    sphereTangentCurve u v 0 = u := by
  unfold sphereTangentCurve
  simp [hu]

private lemma sphereTangentCurve_hasDerivAt_zero {D : ℕ} {u v : Fin D → ℝ}
    (hu : vecNormSq u = 1) (huv : dotProduct u v = 0) :
    HasDerivAt (sphereTangentCurve u v) v 0 := by
  have hden : ∀ s : ℝ, vecNormSq (u + s • v) = 1 + s ^ 2 * vecNormSq v := fun s => by
    rw [vecNormSq_add_eq, dotProduct_smul, smul_eq_mul, huv, vecNormSq_smul, hu]; ring
  have hg : HasDerivAt (fun s : ℝ => 1 + s ^ 2 * vecNormSq v) 0 0 := by
    have hsq : HasDerivAt (fun s : ℝ => s ^ 2) (2 * (0 : ℝ) ^ (2 - 1)) 0 := hasDerivAt_pow 2 0
    have h1 := (hasDerivAt_const (0 : ℝ) (1 : ℝ)).add (hsq.mul_const (vecNormSq v))
    convert h1 using 1; ring
  have hsqrt : HasDerivAt (fun s : ℝ => Real.sqrt (1 + s ^ 2 * vecNormSq v)) 0 0 := by
    have h1 := hg.sqrt (by norm_num : (1 : ℝ) + 0 ^ 2 * vecNormSq v ≠ 0)
    convert h1 using 1; simp
  have hinv : HasDerivAt (fun s : ℝ => 1 / Real.sqrt (1 + s ^ 2 * vecNormSq v)) 0 0 := by
    have h1 := (hasDerivAt_const (0 : ℝ) (1 : ℝ)).div hsqrt (by norm_num)
    convert h1 using 1; simp
  rw [hasDerivAt_pi]
  intro a
  have hlin : HasDerivAt (fun s : ℝ => u a + s * v a) (v a) 0 := by
    have h1 := (hasDerivAt_const (0 : ℝ) (u a)).add ((hasDerivAt_id (0 : ℝ)).mul_const (v a))
    convert h1 using 1; ring
  have hprod := hinv.mul hlin
  have hfun : (fun s : ℝ => sphereTangentCurve u v s a) =
      fun s => (1 / Real.sqrt (1 + s ^ 2 * vecNormSq v)) * (u a + s * v a) := by
    funext s; unfold sphereTangentCurve; rw [hden s]; simp [Pi.smul_apply, smul_eq_mul]
  rw [hfun]
  convert hprod using 1; simp

/-! ### Rodrigues & Cayley Discrete Structure-Preserving Helpers -/

private lemma unitAxis3_normSq {H : Fin 3 → ℝ} (hH : H ≠ 0) : vecNormSq (unitAxis3 H) = 1 := by
  have hpos : 0 < vecNormSq H := vecNormSq_pos_of_ne_zero hH
  unfold unitAxis3
  simp only [hH, ↓reduceIte]
  rw [vecNormSq_smul, div_pow, one_pow, Real.sq_sqrt hpos.le]
  field_simp [hpos.ne']

private lemma unitAxis3_smul_norm {H : Fin 3 → ℝ} (hH : H ≠ 0) :
    Real.sqrt (vecNormSq H) • unitAxis3 H = H := by
  have hpos : 0 < Real.sqrt (vecNormSq H) := Real.sqrt_pos.mpr (vecNormSq_pos_of_ne_zero hH)
  unfold unitAxis3
  simp only [hH, ↓reduceIte, smul_smul]
  rw [mul_one_div_cancel hpos.ne', one_smul]

private lemma rodrigues3_normSq {n : Fin 3 → ℝ} (hn : vecNormSq n = 1) (θ : ℝ) (m : Fin 3 → ℝ) :
    vecNormSq (rodrigues3 n θ m) = vecNormSq m := by
  have hcs := Real.cos_sq_add_sin_sq θ
  have hlag := cross3_lagrange n m
  rw [hn, one_mul] at hlag
  have h1 := dot_cross3_left n m
  have h2 := dot_cross3_right n m
  unfold rodrigues3
  rw [vecNormSq_add_eq, vecNormSq_add_eq, vecNormSq_smul, vecNormSq_smul, vecNormSq_smul,
    dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, h2,
    add_dotProduct, smul_dotProduct, smul_dotProduct, dotProduct_smul, dotProduct_smul,
    smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, dotProduct_comm (cross3 n m) n, h1,
    dotProduct_comm m n, hn, hlag]
  linear_combination (vecNormSq m - (dotProduct n m) ^ 2) * hcs

private lemma rodrigues3_dot_axis {n : Fin 3 → ℝ} (hn : vecNormSq n = 1) (θ : ℝ) (m : Fin 3 → ℝ) :
    dotProduct (rodrigues3 n θ m) n = dotProduct m n := by
  unfold rodrigues3
  rw [add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct, smul_dotProduct,
    smul_eq_mul, smul_eq_mul, smul_eq_mul, dotProduct_comm (cross3 n m) n, dot_cross3_left]
  have hnn : dotProduct n n = 1 := hn
  rw [hnn, dotProduct_comm n m]; ring

private lemma rodriguesAboutField_normSq (H : Fin 3 → ℝ) (θ : ℝ) (m : Fin 3 → ℝ) :
    vecNormSq (rodriguesAboutField H θ m) = vecNormSq m := by
  unfold rodriguesAboutField
  split_ifs with hH
  · rfl
  · exact rodrigues3_normSq (unitAxis3_normSq hH) θ m

private lemma rodriguesAboutField_dot_field (H : Fin 3 → ℝ) (θ : ℝ) (m : Fin 3 → ℝ) :
    dotProduct (rodriguesAboutField H θ m) H = dotProduct m H := by
  unfold rodriguesAboutField
  split_ifs with hH
  · rfl
  · calc
      dotProduct (rodrigues3 (unitAxis3 H) θ m) H
        = dotProduct (rodrigues3 (unitAxis3 H) θ m) (Real.sqrt (vecNormSq H) • unitAxis3 H) := by
            rw [unitAxis3_smul_norm hH]
      _ = Real.sqrt (vecNormSq H) * dotProduct (rodrigues3 (unitAxis3 H) θ m) (unitAxis3 H) := by
            rw [dotProduct_smul, smul_eq_mul]
      _ = Real.sqrt (vecNormSq H) * dotProduct m (unitAxis3 H) := by
            rw [rodrigues3_dot_axis (unitAxis3_normSq hH) θ m]
      _ = dotProduct m (Real.sqrt (vecNormSq H) • unitAxis3 H) := by
            rw [dotProduct_smul, smul_eq_mul]
      _ = dotProduct m H := by rw [unitAxis3_smul_norm hH]

private lemma rodrigues3_hasDerivAt {n : Fin 3 → ℝ} (hn : vecNormSq n = 1) (ω : ℝ)
    (m₀ : Fin 3 → ℝ) (t : ℝ) :
    HasDerivAt (fun s => rodrigues3 n (ω * s) m₀)
      (ω • cross3 n (rodrigues3 n (ω * t) m₀)) t := by
  have hnx : cross3 n (rodrigues3 n (ω * t) m₀) =
      (-Real.sin (ω * t)) • m₀ + Real.cos (ω * t) • cross3 n m₀ +
        (Real.sin (ω * t) * dotProduct n m₀) • n := by
    unfold rodrigues3
    rw [cross3_add_right, cross3_add_right, cross3_smul_right, cross3_smul_right,
      cross3_smul_right, cross3_self, smul_zero, add_zero, cross3_triple]
    have hnn : dotProduct n n = 1 := hn
    rw [hnn, one_smul]
    funext i; simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
  rw [hnx, hasDerivAt_pi]
  intro a
  have hωt : HasDerivAt (fun s : ℝ => ω * s) ω t := by
    have h := (hasDerivAt_id t).const_mul ω
    simpa using h
  have hcos : HasDerivAt (fun s : ℝ => Real.cos (ω * s)) (-Real.sin (ω * t) * ω) t :=
    (Real.hasDerivAt_cos (ω * t)).comp t hωt
  have hsin : HasDerivAt (fun s : ℝ => Real.sin (ω * s)) (Real.cos (ω * t) * ω) t :=
    (Real.hasDerivAt_sin (ω * t)).comp t hωt
  have h1mc : HasDerivAt (fun s : ℝ => (1 - Real.cos (ω * s)) * dotProduct n m₀)
      ((0 - (-Real.sin (ω * t) * ω)) * dotProduct n m₀) t :=
    ((hasDerivAt_const t (1 : ℝ)).sub hcos).mul_const (dotProduct n m₀)
  have htot := ((hcos.mul_const (m₀ a)).add (hsin.mul_const (cross3 n m₀ a))).add (h1mc.mul_const (n a))
  have hfun : (fun s => rodrigues3 n (ω * s) m₀ a) =
      fun s => Real.cos (ω * s) * m₀ a + Real.sin (ω * s) * cross3 n m₀ a +
        (1 - Real.cos (ω * s)) * dotProduct n m₀ * n a := by
    funext s; unfold rodrigues3; simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  rw [hfun]
  refine htot.congr_deriv ?_
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring

private lemma cayley_mat_det_ne_zero {D : ℕ} {Ω : Matrix (Fin D) (Fin D) ℝ} (hΩ : Ωᵀ = -Ω)
    (τ : ℝ) :
    (1 - (τ / 2) • Ω).det ≠ 0 := by
  intro hdet
  obtain ⟨v, hv_ne, hv_eq⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hdet
  have hdot : dotProduct v ((1 - (τ / 2) • Ω) *ᵥ v) = 0 := by rw [hv_eq]; simp [dotProduct]
  rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec, dotProduct_sub, dotProduct_smul,
    smul_eq_mul, skew_dot_self_zero hΩ v, mul_zero, sub_zero] at hdot
  exact hv_ne ((vecNormSq_eq_zero_iff v).mp hdot)

private lemma cayleyStep_normSq_and_dot {D : ℕ} {Ω : Matrix (Fin D) (Fin D) ℝ} (hΩ : Ωᵀ = -Ω)
    (τ : ℝ) (m H : Fin D → ℝ) (hΩH : Ω *ᵥ H = 0) :
    vecNormSq (cayleyStep Ω τ m) = vecNormSq m ∧
      dotProduct (cayleyStep Ω τ m) H = dotProduct m H := by
  set A : Matrix (Fin D) (Fin D) ℝ := 1 - (τ / 2) • Ω
  set B : Matrix (Fin D) (Fin D) ℝ := 1 + (τ / 2) • Ω
  set u : Fin D → ℝ := cayleyStep Ω τ m
  have hAunit : IsUnit A.det := isUnit_iff_ne_zero.mpr (cayley_mat_det_ne_zero hΩ τ)
  have hAu : A *ᵥ u = B *ᵥ m := by
    change A *ᵥ (A⁻¹ *ᵥ (B *ᵥ m)) = B *ᵥ m
    rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv A hAunit, Matrix.one_mulVec]
  have hdiff : u - m = (τ / 2) • (Ω *ᵥ (u + m)) := by
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec,
      Matrix.add_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec] at hAu
    rw [Matrix.mulVec_add, smul_add]
    funext i
    have hi := congrFun hAu i
    simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at hi ⊢
    linarith
  have hnorm : vecNormSq u = vecNormSq m := by
    have h1 : dotProduct (u + m) (u - m) = vecNormSq u - vecNormSq m := by
      rw [add_dotProduct, dotProduct_sub, dotProduct_sub, dotProduct_comm m u]
      unfold vecNormSq; ring
    have h2 : dotProduct (u + m) (u - m) = 0 := by
      rw [hdiff, dotProduct_smul, smul_eq_mul, skew_dot_self_zero hΩ (u + m), mul_zero]
    linarith
  have hHdot : dotProduct u H = dotProduct m H := by
    have h1 : dotProduct (u - m) H = 0 := by
      rw [hdiff, smul_dotProduct, smul_eq_mul, dotProduct_comm (Ω *ᵥ (u + m)) H,
        Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hΩ, Matrix.neg_mulVec, hΩH,
        neg_zero, zero_dotProduct, mul_zero]
    rw [sub_dotProduct] at h1
    linarith
  exact ⟨hnorm, hHdot⟩

/-! ### Discrete `S^{D-1}` / `S²` Single-Site, Sweep, Sync & Living Bond Ascent Helpers -/

private lemma alignVecToField_normSq {D : ℕ} (v fallback : Fin D → ℝ)
    (hfb : vecNormSq fallback = 1) :
    vecNormSq (alignVecToField v fallback) = 1 := by
  unfold alignVecToField
  split_ifs with hv
  · exact hfb
  · have hpos : 0 < vecNormSq v := vecNormSq_pos_of_ne_zero hv
    rw [vecNormSq_smul, div_pow, one_pow, Real.sq_sqrt hpos.le]
    field_simp [hpos.ne']

private lemma dot_alignVecToField_eq_norm {D : ℕ} (v fallback : Fin D → ℝ) :
    dotProduct (alignVecToField v fallback) v = Real.sqrt (vecNormSq v) := by
  unfold alignVecToField
  split_ifs with hv
  · subst hv; simp [vecNormSq, dotProduct]
  · have hpos : 0 < vecNormSq v := vecNormSq_pos_of_ne_zero hv
    have hspos : 0 < Real.sqrt (vecNormSq v) := Real.sqrt_pos.mpr hpos
    rw [smul_dotProduct, smul_eq_mul]
    change 1 / Real.sqrt (vecNormSq v) * vecNormSq v = Real.sqrt (vecNormSq v)
    rw [one_div, inv_mul_eq_iff_eq_mul₀ hspos.ne', Real.mul_self_sqrt hpos.le]

private lemma singleSitePrecess3_normSq {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ)
    (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ j, vecNormSq (x j) = 1)
    (i : Fin n) (θ : ℝ) :
    ∀ j, vecNormSq (singleSitePrecess3 g k h x i θ j) = 1 := by
  intro j
  unfold singleSitePrecess3
  by_cases hj : j = i
  · subst hj
    simp only [Function.update_self]
    rw [rodriguesAboutField_normSq, hx j]
  · simp [Function.update_of_ne hj, hx j]

private lemma sweepPrecess3_normSq {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ)
    (h : Fin n → Fin 3 → ℝ) (sched : List (Fin n × ℝ)) (x : Fin n → Fin 3 → ℝ)
    (hx : ∀ j, vecNormSq (x j) = 1) :
    ∀ j, vecNormSq (sweepPrecess3 g k h sched x j) = 1 := by
  induction sched generalizing x with
  | nil => exact hx
  | cons p rest ih =>
      exact ih (singleSitePrecess3 g k h x p.1 p.2)
        (singleSitePrecess3_normSq g k h x hx p.1 p.2)

private lemma singleSiteAlignVec_normSq {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ)
    (h : Fin n → Fin D → ℝ) (x : Fin n → Fin D → ℝ) (hx : ∀ j, vecNormSq (x j) = 1)
    (i : Fin n) :
    ∀ j, vecNormSq (singleSiteAlignVec g k h x i j) = 1 := by
  intro j
  unfold singleSiteAlignVec
  by_cases hj : j = i
  · subst hj
    simp only [Function.update_self]
    exact alignVecToField_normSq _ _ (hx j)
  · simp [Function.update_of_ne hj, hx j]

private lemma sweepAlignVec_normSq {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ)
    (h : Fin n → Fin D → ℝ) (sites : List (Fin n)) (x : Fin n → Fin D → ℝ)
    (hx : ∀ j, vecNormSq (x j) = 1) :
    ∀ j, vecNormSq (sweepAlignVec g k h sites x j) = 1 := by
  induction sites generalizing x with
  | nil => exact hx
  | cons i rest ih =>
      exact ih (singleSiteAlignVec g k h x i) (singleSiteAlignVec_normSq g k h x hx i)

private lemma syncAlignVec_normSq {D n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ)
    (h : Fin n → Fin D → ℝ) (d : Fin n → ℝ) (x : Fin n → Fin D → ℝ)
    (hx : ∀ j, vecNormSq (x j) = 1) :
    ∀ j, vecNormSq (syncAlignVec g k h d x j) = 1 := fun j =>
  alignVecToField_normSq _ _ (hx j)

private lemma single_site_sdNetworkFreeCap_diff (P : CLRProfile) {D n m : ℕ}
    (g : BondGraph n m) (hloop : ∀ e : Fin m, g.src e ≠ g.dst e) (r : ℝ)
    (h : Fin n → Fin D → ℝ) (k : Fin m → ℝ) (x : Fin n → Fin D → ℝ)
    (i : Fin n) (m' : Fin D → ℝ) :
    sdNetworkFreeCap P g r h (Function.update x i m') k - sdNetworkFreeCap P g r h x k =
      dotProduct (m' - x i) (effField g k h x i) := by
  unfold sdNetworkFreeCap effField siteField
  have hbond :
      (∑ e : Fin m, k e * dotProduct (Function.update x i m' (g.src e))
        (Function.update x i m' (g.dst e))) -
      (∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e))) =
      dotProduct (m' - x i) (∑ e : Fin m,
        ((if g.src e = i then k e else 0) • x (g.dst e) +
         (if g.dst e = i then k e else 0) • x (g.src e))) := by
    rw [← Finset.sum_sub_distrib, dotProduct_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
    by_cases hsrc : g.src e = i
    · have hdst : g.dst e ≠ i := fun hEq => hloop e (hsrc.trans hEq.symm)
      simp only [hsrc, hdst, ↓reduceIte, Function.update_self, Function.update_of_ne hdst,
        zero_mul, add_zero, sub_dotProduct]
      ring
    · by_cases hdst : g.dst e = i
      · simp only [hsrc, hdst, ↓reduceIte, Function.update_self, Function.update_of_ne hsrc,
          zero_mul, zero_add]
        rw [dotProduct_comm (x (g.src e)) m', dotProduct_comm (x (g.src e)) (x i), sub_dotProduct]
        ring
      · simp [hsrc, hdst, Function.update_of_ne]
  have hext :
      (∑ j : Fin n, dotProduct (h j) (Function.update x i m' j)) -
      (∑ j : Fin n, dotProduct (h j) (x j)) =
      dotProduct (m' - x i) (h i) := by
    rw [← Finset.sum_sub_distrib]
    have hterm : ∀ j : Fin n,
        dotProduct (h j) (Function.update x i m' j) - dotProduct (h j) (x j) =
          if j = i then dotProduct (m' - x i) (h i) else 0 := by
      intro j
      by_cases hj : j = i
      · subst hj
        simp only [Function.update_self, ↓reduceIte, sub_dotProduct, dotProduct_comm (h j)]
      · simp [hj]
    simp_rw [hterm]
    simp
  rw [dotProduct_add]
  linarith

private lemma singleSitePrecess3_sdNetworkFreeCap_eq (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (hloop : ∀ e : Fin m, g.src e ≠ g.dst e) (r : ℝ)
    (h : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ) (x : Fin n → Fin 3 → ℝ)
    (i : Fin n) (θ : ℝ) :
    sdNetworkFreeCap P g r h (singleSitePrecess3 g k h x i θ) k =
      sdNetworkFreeCap P g r h x k := by
  unfold singleSitePrecess3
  have hdiff := single_site_sdNetworkFreeCap_diff P g hloop r h k x i
    (rodriguesAboutField (effField g k h x i) θ (x i))
  rw [sub_dotProduct, rodriguesAboutField_dot_field] at hdiff
  linarith

private lemma sweepPrecess3_sdNetworkFreeCap_eq (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (hloop : ∀ e : Fin m, g.src e ≠ g.dst e) (r : ℝ)
    (h : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ) (sched : List (Fin n × ℝ))
    (x : Fin n → Fin 3 → ℝ) :
    sdNetworkFreeCap P g r h (sweepPrecess3 g k h sched x) k =
      sdNetworkFreeCap P g r h x k := by
  induction sched generalizing x with
  | nil => rfl
  | cons p rest ih =>
      rw [sweepPrecess3, ih, singleSitePrecess3_sdNetworkFreeCap_eq P g hloop r h k x p.1 p.2]

private lemma singleSiteAlignVec_sdNetworkFreeCap_le (P : CLRProfile) {D n m : ℕ}
    (g : BondGraph n m) (hloop : ∀ e : Fin m, g.src e ≠ g.dst e) (r : ℝ)
    (h : Fin n → Fin D → ℝ) (k : Fin m → ℝ) (x : Fin n → Fin D → ℝ)
    (hx : ∀ j, vecNormSq (x j) = 1) (i : Fin n) :
    sdNetworkFreeCap P g r h x k ≤ sdNetworkFreeCap P g r h (singleSiteAlignVec g k h x i) k := by
  unfold singleSiteAlignVec
  have hdiff := single_site_sdNetworkFreeCap_diff P g hloop r h k x i
    (alignVecToField (effField g k h x i) (x i))
  rw [sub_dotProduct, dot_alignVecToField_eq_norm] at hdiff
  have hle := unit_dot_le_norm (hx i) (effField g k h x i)
  linarith

private lemma sweepAlignVec_sdNetworkFreeCap_le (P : CLRProfile) {D n m : ℕ}
    (g : BondGraph n m) (hloop : ∀ e : Fin m, g.src e ≠ g.dst e) (r : ℝ)
    (h : Fin n → Fin D → ℝ) (k : Fin m → ℝ) (sites : List (Fin n))
    (x : Fin n → Fin D → ℝ) (hx : ∀ j, vecNormSq (x j) = 1) :
    sdNetworkFreeCap P g r h x k ≤ sdNetworkFreeCap P g r h (sweepAlignVec g k h sites x) k := by
  induction sites generalizing x with
  | nil => exact le_rfl
  | cons i rest ih =>
      exact le_trans
        (singleSiteAlignVec_sdNetworkFreeCap_le P g hloop r h k x hx i)
        (ih (singleSiteAlignVec g k h x i) (singleSiteAlignVec_normSq g k h x hx i))

private lemma sync_sdNetworkFreeCap_quad_identity (P : CLRProfile) {D n m : ℕ}
    (g : BondGraph n m) (r : ℝ) (h : Fin n → Fin D → ℝ) (k : Fin m → ℝ)
    (d : Fin n → ℝ) (x x' : Fin n → Fin D → ℝ)
    (hx : ∀ i, vecNormSq (x i) = 1) (hx' : ∀ i, vecNormSq (x' i) = 1) :
    sdNetworkFreeCap P g r h x' k - sdNetworkFreeCap P g r h x k =
      (∑ i : Fin n, dotProduct (x' i - x i) (d i • x i + effField g k h x i)) +
      (1 / 2 : ℝ) * (∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (x' i - x i)) +
      (1 / 2 : ℝ) * (∑ e : Fin m, k e *
        vecNormSq ((x' (g.src e) - x (g.src e)) + (x' (g.dst e) - x (g.dst e)))) := by
  let δ : Fin n → Fin D → ℝ := fun i => x' i - x i
  have hδx : ∀ i : Fin n, dotProduct (δ i) (x i) = -(1 / 2 : ℝ) * vecNormSq (δ i) := by
    intro i
    have h1 := vecNormSq_sub_eq (x' i) (x i)
    have h2 : dotProduct (δ i) (x i) = dotProduct (x' i) (x i) - vecNormSq (x i) := by
      unfold δ vecNormSq; rw [sub_dotProduct]
    rw [hx i, hx' i] at h1
    rw [hx i] at h2
    linarith
  have hsum_d :
      (∑ i : Fin n, dotProduct (δ i) (d i • x i)) +
        (1 / 2 : ℝ) * (∑ i : Fin n, d i * vecNormSq (δ i)) = 0 := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [dotProduct_smul, smul_eq_mul, hδx i]; ring
  have hsum_pull :
      ∑ i : Fin n, dotProduct (δ i) (siteField g k x i) =
        ∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (x (g.dst e)) +
          dotProduct (δ (g.dst e)) (x (g.src e))) := by
    have hrew : ∀ i : Fin n, dotProduct (δ i) (siteField g k x i) =
        ∑ e : Fin m,
          ((if g.src e = i then k e * dotProduct (δ i) (x (g.dst e)) else 0) +
           (if g.dst e = i then k e * dotProduct (δ i) (x (g.src e)) else 0)) := by
      intro i
      unfold siteField
      rw [dotProduct_sum]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
      split_ifs <;> ring
    simp_rw [hrew]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Finset.sum_add_distrib]
    have h1 : ∑ i : Fin n, (if g.src e = i then k e * dotProduct (δ i) (x (g.dst e)) else 0) =
        k e * dotProduct (δ (g.src e)) (x (g.dst e)) := by simp
    have h2 : ∑ i : Fin n, (if g.dst e = i then k e * dotProduct (δ i) (x (g.src e)) else 0) =
        k e * dotProduct (δ (g.dst e)) (x (g.src e)) := by simp
    rw [h1, h2]; ring
  have hsum_deg :
      ∑ i : Fin n, siteDeg g k i * vecNormSq (δ i) =
        ∑ e : Fin m, k e * (vecNormSq (δ (g.src e)) + vecNormSq (δ (g.dst e))) := by
    have hrew : ∀ i : Fin n, siteDeg g k i * vecNormSq (δ i) =
        ∑ e : Fin m,
          ((if g.src e = i then k e * vecNormSq (δ i) else 0) +
           (if g.dst e = i then k e * vecNormSq (δ i) else 0)) := by
      intro i
      unfold siteDeg
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun e _ => ?_
      split_ifs <;> ring
    simp_rw [hrew]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Finset.sum_add_distrib]
    have h1 : ∑ i : Fin n, (if g.src e = i then k e * vecNormSq (δ i) else 0) =
        k e * vecNormSq (δ (g.src e)) := by simp
    have h2 : ∑ i : Fin n, (if g.dst e = i then k e * vecNormSq (δ i) else 0) =
        k e * vecNormSq (δ (g.dst e)) := by simp
    rw [h1, h2]; ring
  have hlhs :
      sdNetworkFreeCap P g r h x' k - sdNetworkFreeCap P g r h x k =
        (∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (x (g.dst e)) +
          dotProduct (δ (g.dst e)) (x (g.src e)) + dotProduct (δ (g.src e)) (δ (g.dst e)))) +
        ∑ i : Fin n, dotProduct (δ i) (h i) := by
    unfold sdNetworkFreeCap
    have h1 : (∑ e : Fin m, k e * dotProduct (x' (g.src e)) (x' (g.dst e))) -
        (∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e))) =
        ∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (x (g.dst e)) +
          dotProduct (δ (g.dst e)) (x (g.src e)) + dotProduct (δ (g.src e)) (δ (g.dst e))) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun e _ => ?_
      have ha : x' (g.src e) = x (g.src e) + δ (g.src e) := by simp [δ]
      have hb : x' (g.dst e) = x (g.dst e) + δ (g.dst e) := by simp [δ]
      have hexp : dotProduct (x' (g.src e)) (x' (g.dst e)) - dotProduct (x (g.src e)) (x (g.dst e)) =
          dotProduct (δ (g.src e)) (x (g.dst e)) + dotProduct (δ (g.dst e)) (x (g.src e)) +
            dotProduct (δ (g.src e)) (δ (g.dst e)) := by
        rw [ha, hb, add_dotProduct, dotProduct_add, dotProduct_add,
          dotProduct_comm (x (g.src e)) (δ (g.dst e))]
        ring
      rw [← mul_sub, hexp]
    have h2 : (∑ i : Fin n, dotProduct (h i) (x' i)) - (∑ i : Fin n, dotProduct (h i) (x i)) =
        ∑ i : Fin n, dotProduct (δ i) (h i) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [dotProduct_comm (h i) (x' i), dotProduct_comm (h i) (x i), ← sub_dotProduct]
    linarith
  have hrhs1 :
      ∑ i : Fin n, dotProduct (δ i) (d i • x i + effField g k h x i) =
        (∑ i : Fin n, dotProduct (δ i) (d i • x i)) +
        (∑ i : Fin n, dotProduct (δ i) (siteField g k x i)) +
        ∑ i : Fin n, dotProduct (δ i) (h i) := by
    unfold effField
    simp_rw [dotProduct_add, Finset.sum_add_distrib]
    ring
  have hrhs2 :
      ∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (δ i) =
        (∑ i : Fin n, d i * vecNormSq (δ i)) - ∑ i : Fin n, siteDeg g k i * vecNormSq (δ i) := by
    simp_rw [sub_mul, Finset.sum_sub_distrib]
  have hrhs3 :
      (1 / 2 : ℝ) * (∑ e : Fin m, k e * vecNormSq (δ (g.src e) + δ (g.dst e))) -
        (1 / 2 : ℝ) * (∑ e : Fin m, k e * (vecNormSq (δ (g.src e)) + vecNormSq (δ (g.dst e)))) =
      ∑ e : Fin m, k e * dotProduct (δ (g.src e)) (δ (g.dst e)) := by
    rw [← mul_sub, ← Finset.sum_sub_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [vecNormSq_add_eq]; ring
  have hcomb :
      ∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (x (g.dst e)) +
          dotProduct (δ (g.dst e)) (x (g.src e)) + dotProduct (δ (g.src e)) (δ (g.dst e))) =
      (∑ e : Fin m, k e * (dotProduct (δ (g.src e)) (x (g.dst e)) +
          dotProduct (δ (g.dst e)) (x (g.src e)))) +
      ∑ e : Fin m, k e * dotProduct (δ (g.src e)) (δ (g.dst e)) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun e _ => by ring
  change sdNetworkFreeCap P g r h x' k - sdNetworkFreeCap P g r h x k =
    (∑ i : Fin n, dotProduct (δ i) (d i • x i + effField g k h x i)) +
    (1 / 2 : ℝ) * (∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (δ i)) +
    (1 / 2 : ℝ) * (∑ e : Fin m, k e * vecNormSq (δ (g.src e) + δ (g.dst e)))
  rw [hlhs, hrhs1, hrhs2, hsum_pull, hsum_deg, hcomb, ← hrhs3]
  linarith [hsum_d]

private lemma syncAlignVec_sdNetworkFreeCap_le (P : CLRProfile) {D n m : ℕ}
    (g : BondGraph n m) (r : ℝ) (h : Fin n → Fin D → ℝ)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e)
    (d : Fin n → ℝ) (hd : ∀ i, siteDeg g k i ≤ d i)
    (x : Fin n → Fin D → ℝ) (hx : ∀ i, vecNormSq (x i) = 1) :
    sdNetworkFreeCap P g r h x k ≤ sdNetworkFreeCap P g r h (syncAlignVec g k h d x) k := by
  set x' := syncAlignVec g k h d x
  have hx' : ∀ i, vecNormSq (x' i) = 1 := syncAlignVec_normSq g k h d x hx
  have hq := sync_sdNetworkFreeCap_quad_identity P g r h k d x x' hx hx'
  have h1 : 0 ≤ ∑ i : Fin n, dotProduct (x' i - x i) (d i • x i + effField g k h x i) := by
    refine Finset.sum_nonneg fun i _ => ?_
    rw [sub_dotProduct]
    dsimp only [x', syncAlignVec]
    rw [dot_alignVecToField_eq_norm]
    have hle := unit_dot_le_norm (hx i) (d i • x i + effField g k h x i)
    linarith
  have h2 : 0 ≤ (1 / 2 : ℝ) * ∑ i : Fin n, (d i - siteDeg g k i) * vecNormSq (x' i - x i) := by
    refine mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => ?_)
    exact mul_nonneg (sub_nonneg.mpr (hd i)) (vecNormSq_nonneg _)
  have h3 : 0 ≤ (1 / 2 : ℝ) * ∑ e : Fin m, k e *
      vecNormSq ((x' (g.src e) - x (g.src e)) + (x' (g.dst e) - x (g.dst e))) := by
    refine mul_nonneg (by norm_num) (Finset.sum_nonneg fun e _ => ?_)
    exact mul_nonneg (hk e) (vecNormSq_nonneg _)
  linarith

private lemma single_vec_bond_open_law_ascent (P : CLRProfile) (hP : P = r0Profile ∨ P = gwwProfile)
    {D : ℕ} {η_e r k : ℝ} {u v : Fin D → ℝ}
    (hη : 0 ≤ η_e) (hr : 0 < r) (hcfl : 2 * η_e ≤ r) (hk : 0 ≤ k)
    (hu : vecNormSq u = 1) (hv : vecNormSq v = 1) :
    let k' := max 0 (k + vecProfileClr P η_e r u v k)
    0 ≤ k' ∧
    k * dotProduct u v - profileCost0 P r k ≤ k' * dotProduct u v - profileCost0 P r k' ∧
    (k' ≠ k → k * dotProduct u v - profileCost0 P r k < k' * dotProduct u v - profileCost0 P r k') := by
  dsimp only
  set φ : Fin 2 → ℝ := ![vecBondAngle u v, 0]
  set w1 : Fin 1 → ℝ := ![1]
  set kv : Fin 1 → ℝ := ![k]
  have hfs := (finite_step_whole_network_alternating_free_capital_ascent.1 P hP r hr).2.2
    twoSiteOneBondGraph η_e w1 φ kv hη
    (fun e => by fin_cases e; norm_num [w1])
    (fun e => by fin_cases e; simpa [w1] using hcfl)
    (fun e => by fin_cases e; simpa [kv] using hk)
  have hdiff0 : bondDiff twoSiteOneBondGraph φ 0 = vecBondAngle u v := by
    unfold bondDiff twoSiteOneBondGraph φ
    simp
  have hk'0 : openLawBondStep P η_e r w1 twoSiteOneBondGraph φ kv 0 =
      max 0 (k + vecProfileClr P η_e r u v k) := by
    unfold openLawBondStep vecProfileClr
    simp [w1, kv, hdiff0]
  have hF_eval : ∀ kv' : Fin 1 → ℝ, (∀ e, 0 ≤ kv' e) →
      FiniteStepAlternatingCoherenceAscent.networkFreeCap P twoSiteOneBondGraph r φ kv' =
        kv' 0 * dotProduct u v - profileCost0 P r (kv' 0) := by
    intro kv' hkv'
    unfold FiniteStepAlternatingCoherenceAscent.networkFreeCap
    rw [energy_unit_eq_bondEnergy]
    unfold JointCoherenceAscent.energy
    rw [Fin.sum_univ_one, Fin.sum_univ_one, neg_neg, hdiff0, cos_vecBondAngle_eq_dot hu hv]
    dsimp only
    rw [Real.coe_toNNReal (kv' 0) (hkv' 0)]
  have hk'_nn : 0 ≤ max 0 (k + vecProfileClr P η_e r u v k) := le_max_left _ _
  have hle : k * dotProduct u v - profileCost0 P r k ≤
      max 0 (k + vecProfileClr P η_e r u v k) * dotProduct u v -
        profileCost0 P r (max 0 (k + vecProfileClr P η_e r u v k)) := by
    have h2 := hfs.2.1
    rw [hF_eval kv (fun e => by fin_cases e; simpa [kv] using hk),
      hF_eval _ (fun e => (hfs.1 e).1), hk'0] at h2
    simpa [kv] using h2
  have hstrict : max 0 (k + vecProfileClr P η_e r u v k) ≠ k →
      k * dotProduct u v - profileCost0 P r k <
      max 0 (k + vecProfileClr P η_e r u v k) * dotProduct u v -
        profileCost0 P r (max 0 (k + vecProfileClr P η_e r u v k)) := by
    intro hne
    have h2 := hfs.2.2 ⟨0, by rw [hk'0]; simpa [kv] using hne⟩
    rw [hF_eval kv (fun e => by fin_cases e; simpa [kv] using hk),
      hF_eval _ (fun e => (hfs.1 e).1), hk'0] at h2
    simpa [kv] using h2
  exact ⟨hk'_nn, hle, hstrict⟩

private lemma openLawVecBondStep_sdNetworkFreeCap_ascent (P : CLRProfile)
    (hP : P = r0Profile ∨ P = gwwProfile) {D n m : ℕ}
    (g : BondGraph n m) (η r : ℝ) (w : Fin m → ℝ) (h : Fin n → Fin D → ℝ)
    (x : Fin n → Fin D → ℝ) (k : Fin m → ℝ)
    (hη : 0 ≤ η) (hr : 0 < r) (hw : ∀ e, 0 ≤ w e) (hcfl : ∀ e, 2 * (w e * η) ≤ r)
    (hx : ∀ i, vecNormSq (x i) = 1) (hk : ∀ e, 0 ≤ k e) :
    let k' := openLawVecBondStep P η r w g x k
    (∀ e : Fin m, 0 ≤ k' e) ∧
    sdNetworkFreeCap P g r h x k ≤ sdNetworkFreeCap P g r h x k' ∧
    ((∃ e : Fin m, k' e ≠ k e) → sdNetworkFreeCap P g r h x k < sdNetworkFreeCap P g r h x k') := by
  dsimp only
  set k' := openLawVecBondStep P η r w g x k
  have hk'_nn : ∀ e : Fin m, 0 ≤ k' e := fun e => le_max_left _ _
  have hper : ∀ e : Fin m,
      k e * dotProduct (x (g.src e)) (x (g.dst e)) - profileCost0 P r (k e) ≤
        k' e * dotProduct (x (g.src e)) (x (g.dst e)) - profileCost0 P r (k' e) := fun e =>
    (single_vec_bond_open_law_ascent P hP (mul_nonneg (hw e) hη) hr (hcfl e) (hk e)
      (hx (g.src e)) (hx (g.dst e))).2.1
  have hstrict_e : ∀ e : Fin m, k' e ≠ k e →
      k e * dotProduct (x (g.src e)) (x (g.dst e)) - profileCost0 P r (k e) <
        k' e * dotProduct (x (g.src e)) (x (g.dst e)) - profileCost0 P r (k' e) := fun e hne =>
    (single_vec_bond_open_law_ascent P hP (mul_nonneg (hw e) hη) hr (hcfl e) (hk e)
      (hx (g.src e)) (hx (g.dst e))).2.2 hne
  have hrew : ∀ kv : Fin m → ℝ,
      sdNetworkFreeCap P g r h x kv =
        (∑ e : Fin m, (kv e * dotProduct (x (g.src e)) (x (g.dst e)) - profileCost0 P r (kv e))) +
          ∑ i : Fin n, dotProduct (h i) (x i) := by
    intro kv; unfold sdNetworkFreeCap; rw [Finset.sum_sub_distrib]; ring
  refine ⟨hk'_nn, ?_, ?_⟩
  · rw [hrew k, hrew k']
    exact add_le_add (Finset.sum_le_sum fun e _ => hper e) le_rfl
  · rintro ⟨e0, he0⟩
    rw [hrew k, hrew k']
    exact add_lt_add_of_lt_of_le
      (Finset.sum_lt_sum (fun e _ => hper e) ⟨e0, Finset.mem_univ e0, hstrict_e e0 he0⟩) le_rfl

private lemma r0_and_gww_R_one_gt_third (P : CLRProfile) (hP : P = r0Profile ∨ P = gwwProfile) :
    (1 / 3 : ℝ) < P.R 1 := by
  rcases hP with rfl | rfl
  · change (1 / 3 : ℝ) < R0 1
    have hpos : 0 < R0 1 := r0Profile.pos_on_pos (by norm_num)
    have hsharp : (1 : ℝ) * (1 - R0 1 ^ 2) < 2 * R0 1 := scha_sharp 1 (by norm_num)
    nlinarith
  · change (1 / 3 : ℝ) < R_gww 1
    unfold R_gww
    norm_num

/-! ### Stale-Bond Trap Witness Helpers (Theorem 5) -/

private lemma trapInitSpins_normSq : ∀ i : Fin 4, vecNormSq (trapInitSpins i) = 1 := by
  intro i; fin_cases i
  · exact trapSpin0_normSq
  · exact trapSpin1_normSq
  · exact eX3_normSq
  · exact eX3_normSq

private lemma trapAlignedSpins_normSq : ∀ i : Fin 4, vecNormSq (trapAlignedSpins i) = 1 := by
  intro i; fin_cases i
  · exact eX3_normSq
  · exact neg_eX3_normSq
  · exact eX3_normSq
  · exact eX3_normSq

private lemma fourSiteTwoBondGraph_loopless :
    ∀ e : Fin 2, fourSiteTwoBondGraph.src e ≠ fourSiteTwoBondGraph.dst e := by
  intro e; fin_cases e <;> decide

private lemma effField_fourSite (k : Fin 2 → ℝ) (x : Fin 4 → Fin 3 → ℝ) :
    effField fourSiteTwoBondGraph k trapExtField x 0 = k 0 • x 1 + (6 : ℝ) • eX3 ∧
    effField fourSiteTwoBondGraph k trapExtField x 1 = k 0 • x 0 + (-6 : ℝ) • eX3 ∧
    effField fourSiteTwoBondGraph k trapExtField x 2 = k 1 • x 3 + (6 : ℝ) • eX3 ∧
    effField fourSiteTwoBondGraph k trapExtField x 3 = k 1 • x 2 + (6 : ℝ) • eX3 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  · unfold effField siteField fourSiteTwoBondGraph trapExtField
    rw [Fin.sum_univ_two]
    simp

private lemma alignVecToField_pos_smul {D : ℕ} {u : Fin D → ℝ} (hu : vecNormSq u = 1)
    {c : ℝ} (hc : 0 < c) (fb : Fin D → ℝ) :
    alignVecToField (c • u) fb = u := by
  have hu_ne : u ≠ 0 := by intro h; rw [h] at hu; simp [vecNormSq, dotProduct] at hu
  have hcu_ne : c • u ≠ 0 := smul_ne_zero hc.ne' hu_ne
  unfold alignVecToField
  simp only [hcu_ne, ↓reduceIte]
  rw [vecNormSq_smul, hu, mul_one, Real.sqrt_sq hc.le, smul_smul, one_div_mul_cancel hc.ne', one_smul]

private lemma rodriguesAboutField_pos_smul {u : Fin 3 → ℝ} (hu : vecNormSq u = 1)
    {c : ℝ} (hc : 0 < c) (θ : ℝ) :
    rodriguesAboutField (c • u) θ u = u := by
  have hu_ne : u ≠ 0 := by intro h; rw [h] at hu; simp [vecNormSq, dotProduct] at hu
  have hcu_ne : c • u ≠ 0 := smul_ne_zero hc.ne' hu_ne
  have haxis : unitAxis3 (c • u) = u := by
    unfold unitAxis3
    simp only [hcu_ne, ↓reduceIte]
    rw [vecNormSq_smul, hu, mul_one, Real.sqrt_sq hc.le, smul_smul, one_div_mul_cancel hc.ne', one_smul]
  unfold rodriguesAboutField
  simp only [hcu_ne, ↓reduceIte, haxis]
  unfold rodrigues3
  rw [cross3_self, smul_zero, add_zero]
  have huu : dotProduct u u = 1 := hu
  rw [huu, mul_one]
  funext i; simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring

private lemma trapInitSpins_effField_parallel :
    effField fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins 0 = (12 : ℝ) • trapSpin0 ∧
    effField fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins 1 = (12 : ℝ) • trapSpin1 ∧
    effField fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins 2 = (7 : ℝ) • eX3 ∧
    effField fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins 3 = (7 : ℝ) • eX3 := by
  have hf := effField_fourSite trapInitBonds trapInitSpins
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [hf.1]; funext i; match i with
    | 0 => simp [trapInitBonds, trapInitSpins, trapSpin0, trapSpin1, eX3]; norm_num
    | 1 => simp [trapInitBonds, trapInitSpins, trapSpin0, trapSpin1, eX3]
    | 2 => simp [trapInitBonds, trapInitSpins, trapSpin0, trapSpin1, eX3]
  · rw [hf.2.1]; funext i; match i with
    | 0 => simp [trapInitBonds, trapInitSpins, trapSpin0, trapSpin1, eX3]; norm_num
    | 1 => simp [trapInitBonds, trapInitSpins, trapSpin0, trapSpin1, eX3]
    | 2 => simp [trapInitBonds, trapInitSpins, trapSpin0, trapSpin1, eX3]
  · rw [hf.2.2.1]; funext i; match i with
    | 0 => simp [trapInitBonds, trapInitSpins, eX3]; norm_num
    | 1 => simp [trapInitBonds, trapInitSpins, eX3]
    | 2 => simp [trapInitBonds, trapInitSpins, eX3]
  · rw [hf.2.2.2]; funext i; match i with
    | 0 => simp [trapInitBonds, trapInitSpins, eX3]; norm_num
    | 1 => simp [trapInitBonds, trapInitSpins, eX3]
    | 2 => simp [trapInitBonds, trapInitSpins, eX3]

private lemma aligned_subpair_preserved_by_precess (k : Fin 2 → ℝ) (hk1 : 0 ≤ k 1)
    (sched : List (Fin 4 × ℝ)) (x : Fin 4 → Fin 3 → ℝ)
    (hx2 : x 2 = eX3) (hx3 : x 3 = eX3) :
    sweepPrecess3 fourSiteTwoBondGraph k trapExtField sched x 2 = eX3 ∧
    sweepPrecess3 fourSiteTwoBondGraph k trapExtField sched x 3 = eX3 := by
  induction sched generalizing x with
  | nil => exact ⟨hx2, hx3⟩
  | cons p rest ih =>
      rcases p with ⟨idx, θ⟩
      apply ih
      · unfold singleSitePrecess3
        by_cases h2 : (2 : Fin 4) = idx
        · subst h2
          simp only [Function.update_self]
          have hf := (effField_fourSite k x).2.2.1
          rw [hf, hx2, hx3, ← add_smul]
          exact rodriguesAboutField_pos_smul eX3_normSq (by linarith) θ
        · simp [Function.update_of_ne h2, hx2]
      · unfold singleSitePrecess3
        by_cases h3 : (3 : Fin 4) = idx
        · subst h3
          simp only [Function.update_self]
          have hf := (effField_fourSite k x).2.2.2
          rw [hf, hx2, hx3, ← add_smul]
          exact rodriguesAboutField_pos_smul eX3_normSq (by linarith) θ
        · simp [Function.update_of_ne h3, hx3]

private lemma full_aligned_preserved_by_precess (k : Fin 2 → ℝ) (hk0 : k 0 = 0) (hk1 : 0 ≤ k 1)
    (sched : List (Fin 4 × ℝ)) (x : Fin 4 → Fin 3 → ℝ)
    (hx0 : x 0 = eX3) (hx1 : x 1 = -eX3) (hx2 : x 2 = eX3) (hx3 : x 3 = eX3) :
    sweepPrecess3 fourSiteTwoBondGraph k trapExtField sched x = x := by
  induction sched with
  | nil => rfl
  | cons p rest ih =>
      rcases p with ⟨idx, θ⟩
      have h1 : singleSitePrecess3 fourSiteTwoBondGraph k trapExtField x idx θ = x := by
        unfold singleSitePrecess3
        funext j
        by_cases hj : j = idx
        · rw [hj]
          simp only [Function.update_self]
          have hf := effField_fourSite k x
          match idx with
          | 0 =>
              rw [hf.1, hk0, zero_smul, zero_add, hx0]
              exact rodriguesAboutField_pos_smul eX3_normSq (by norm_num) θ
          | 1 =>
              rw [hf.2.1, hk0, zero_smul, zero_add, hx1]
              have hneg : (-6 : ℝ) • eX3 = (6 : ℝ) • (-eX3) := by
                funext a; simp [Pi.smul_apply, Pi.neg_apply]
              rw [hneg]
              exact rodriguesAboutField_pos_smul neg_eX3_normSq (by norm_num) θ
          | 2 =>
              rw [hf.2.2.1, hx2, hx3, ← add_smul]
              exact rodriguesAboutField_pos_smul eX3_normSq (by linarith) θ
          | 3 =>
              rw [hf.2.2.2, hx2, hx3, ← add_smul]
              exact rodriguesAboutField_pos_smul eX3_normSq (by linarith) θ
        · simp [Function.update_of_ne hj]
      rw [sweepPrecess3, h1, ih]

private lemma decoupled_dot_neg_after_sweep {k0 : ℝ} (hk0_nn : 0 ≤ k0) (hk0_lt : k0 < 3)
    {m1 : Fin 3 → ℝ} (hm1 : vecNormSq m1 = 1) :
    let H0 : Fin 3 → ℝ := k0 • m1 + (6 : ℝ) • eX3
    let u0 : Fin 3 → ℝ := alignVecToField H0 m1
    let H1 : Fin 3 → ℝ := k0 • u0 + (-6 : ℝ) • eX3
    let u1 : Fin 3 → ℝ := alignVecToField H1 m1
    dotProduct u0 u1 < 0 := by
  dsimp only
  set H0 : Fin 3 → ℝ := k0 • m1 + (6 : ℝ) • eX3
  set u0 : Fin 3 → ℝ := alignVecToField H0 m1
  set H1 : Fin 3 → ℝ := k0 • u0 + (-6 : ℝ) • eX3
  set u1 : Fin 3 → ℝ := alignVecToField H1 m1
  have hm1_bounds : -1 ≤ m1 0 ∧ m1 0 ≤ 1 ∧ m1 1 ^ 2 + m1 2 ^ 2 ≤ 1 := by
    unfold vecNormSq dotProduct at hm1
    rw [Fin.sum_univ_three] at hm1
    have hsq0 : m1 0 ^ 2 ≤ 1 := by nlinarith [sq_nonneg (m1 1), sq_nonneg (m1 2)]
    have habs : |m1 0| ≤ 1 := by nlinarith [sq_abs (m1 0), abs_nonneg (m1 0)]
    exact ⟨(abs_le.mp habs).1, (abs_le.mp habs).2, by nlinarith [sq_nonneg (m1 0)]⟩
  have hH0_0 : 3 < H0 0 := by
    have h : H0 0 = k0 * m1 0 + 6 := by
      change (k0 • m1 + (6 : ℝ) • eX3) 0 = k0 * m1 0 + 6
      simp [eX3]
    nlinarith [hm1_bounds.1]
  have hH0_perp : H0 1 ^ 2 + H0 2 ^ 2 < 9 := by
    have h1 : H0 1 = k0 * m1 1 := by
      change (k0 • m1 + (6 : ℝ) • eX3) 1 = k0 * m1 1
      simp [eX3]
    have h2 : H0 2 = k0 * m1 2 := by
      change (k0 • m1 + (6 : ℝ) • eX3) 2 = k0 * m1 2
      simp [eX3]
    rw [h1, h2]
    have hsq : k0 ^ 2 < 9 := by nlinarith
    nlinarith [hm1_bounds.2.2, sq_nonneg (m1 1), sq_nonneg (m1 2)]
  have hH0_ne : H0 ≠ 0 := by
    intro h; rw [h] at hH0_0; simp at hH0_0; linarith
  have hu0_unit : vecNormSq u0 = 1 := alignVecToField_normSq H0 m1 hm1
  have hu0_bounds : -1 ≤ u0 0 ∧ u0 0 ≤ 1 ∧ u0 1 ^ 2 + u0 2 ^ 2 ≤ 1 := by
    unfold vecNormSq dotProduct at hu0_unit
    rw [Fin.sum_univ_three] at hu0_unit
    have hsq0 : u0 0 ^ 2 ≤ 1 := by nlinarith [sq_nonneg (u0 1), sq_nonneg (u0 2)]
    have habs : |u0 0| ≤ 1 := by nlinarith [sq_abs (u0 0), abs_nonneg (u0 0)]
    exact ⟨(abs_le.mp habs).1, (abs_le.mp habs).2, by nlinarith [sq_nonneg (u0 0)]⟩
  have hH1_0 : H1 0 < -3 := by
    have h : H1 0 = k0 * u0 0 - 6 := by
      change (k0 • u0 + (-6 : ℝ) • eX3) 0 = k0 * u0 0 - 6
      simp [eX3]; ring
    nlinarith [hu0_bounds.2.1]
  have hH1_perp : H1 1 ^ 2 + H1 2 ^ 2 < 9 := by
    have h1 : H1 1 = k0 * u0 1 := by
      change (k0 • u0 + (-6 : ℝ) • eX3) 1 = k0 * u0 1
      simp [eX3]
    have h2 : H1 2 = k0 * u0 2 := by
      change (k0 • u0 + (-6 : ℝ) • eX3) 2 = k0 * u0 2
      simp [eX3]
    rw [h1, h2]
    have hsq : k0 ^ 2 < 9 := by nlinarith
    nlinarith [hu0_bounds.2.2, sq_nonneg (u0 1), sq_nonneg (u0 2)]
  have hH1_ne : H1 ≠ 0 := by
    intro h; rw [h] at hH1_0; simp at hH1_0; linarith
  have hdotH : dotProduct H0 H1 < 0 := by
    unfold dotProduct
    rw [Fin.sum_univ_three]
    have h0prod : H0 0 * H1 0 < -9 := by nlinarith
    have hperp_sq : (H0 1 * H1 1 + H0 2 * H1 2) ^ 2 ≤
        (H0 1 ^ 2 + H0 2 ^ 2) * (H1 1 ^ 2 + H1 2 ^ 2) := by
      nlinarith [sq_nonneg (H0 1 * H1 2 - H0 2 * H1 1)]
    have hperp_lt81 : (H0 1 * H1 1 + H0 2 * H1 2) ^ 2 < 81 := by
      have hn0 : 0 ≤ H0 1 ^ 2 + H0 2 ^ 2 := by positivity
      have hn1 : 0 ≤ H1 1 ^ 2 + H1 2 ^ 2 := by positivity
      nlinarith
    have hperp_lt9 : H0 1 * H1 1 + H0 2 * H1 2 < 9 := by nlinarith
    linarith
  have hs0 : 0 < Real.sqrt (vecNormSq H0) := Real.sqrt_pos.mpr (vecNormSq_pos_of_ne_zero hH0_ne)
  have hs1 : 0 < Real.sqrt (vecNormSq H1) := Real.sqrt_pos.mpr (vecNormSq_pos_of_ne_zero hH1_ne)
  have hu0_eq : u0 = (1 / Real.sqrt (vecNormSq H0)) • H0 := by
    unfold u0 alignVecToField; simp [hH0_ne]
  have hu1_eq : u1 = (1 / Real.sqrt (vecNormSq H1)) • H1 := by
    unfold u1 alignVecToField; simp [hH1_ne]
  rw [hu0_eq, hu1_eq, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
  exact mul_neg_of_pos_of_neg (by positivity) (mul_neg_of_pos_of_neg (by positivity) hdotH)

end PrivateHelpers

/-! ## Section 2 — Headline Rung-0 Theorems (All 6 `.rooted`, `spine_law_strict`) -/

section HeadlineTheorems

/-- **Theorem 1 (`llg_gilbert_equivalence_sphere_tangency_and_su2_lohe_mother_identity`,
`root := .rooted`, `spine_law_strict`):**
Establishes the exact algebraic equivalence and geometric rooting linking Landau–Lifshitz–Gilbert
(LLG) spin dynamics to Foundation's `SU(2)` / Lohe / Mother Primitive laws:
1. **Implicit Gilbert $\iff$ Explicit Landau–Lifshitz & `MotherPrimitive`/`loheRHS` Identity:**
   For any unit spin `m ∈ S² ⊂ ℝ³` (`vecNormSq m = 1`) and field `H`,
   `v = -γ_G (m × H) + α_G (m × v)` holds iff `v = llgRHS (γ_G / (1 + α_G²)) (γ_G α_G / (1 + α_G²)) m H`;
   moreover `-m × (m × H) = tangentProjVec m H`, and under `spinQuat : S² ↪ S³ ≅ SU(2)`,
   `spinQuat (-m × (m × H)) = tangentProj (spinQuat m) (spinQuat H) = -loheRHS (spinQuat m) (spinQuat H)`.
2. **Network `SpineSU2.su2Energy` & `SpineSU2.su2Flow` Rooting + Independent Sphere Tangency:**
   On any `BondGraph n m` with nonnegative bonds `k` and unit spins `x_i ∈ S²`,
   `SpineSU2.su2Energy (bondCoupling g k⁺) (spinSU2State x) = -2 ∑_e k_e (x_{src e} · x_{dst e})`,
   pure Gilbert damping `llgRHS 0 α (x i) (siteField g k x i)` maps via `toMatrixℂ ∘ spinQuat`
   identically to `α • SpineSU2.su2Flow (bondCoupling g k⁺) (spinSU2State x) i`, and precession,
   damping, and full `llgRHS` are each independently tangent to `S²` (`x_i · v_i = 0`).
3. **General `S^{D-1}` Skew-Generator Lift (`Ωᵀ = -Ω`) & `D = 3` Specialization:**
   For any `D : ℕ` and skew-symmetric `Ω ∈ 𝔰𝔬(D)`, both `Ω m` and `tangentProjVec m H` are
   independently tangent to `S^{D-1}`, and at `D = 3`, `γ • crossMat3 H` is skew-symmetric,
   `skewLLGRHS (γ • crossMat3 H) α m H = llgRHS γ α m H`, and `skewLLGRHS 0 α` roots identically
   in `α • SpineSU2.su2Flow`. -/
theorem llg_gilbert_equivalence_sphere_tangency_and_su2_lohe_mother_identity :
    (∀ (γG αG : ℝ) (m H v : Fin 3 → ℝ), vecNormSq m = 1 →
      (v = (-γG) • cross3 m H + αG • cross3 m v ↔
        v = llgRHS (γG / (1 + αG ^ 2)) (γG * αG / (1 + αG ^ 2)) m H) ∧
      -cross3 m (cross3 m H) = tangentProjVec m H ∧
      spinQuat (-cross3 m (cross3 m H)) = tangentProj (spinQuat m) (spinQuat H) ∧
      spinQuat (-cross3 m (cross3 m H)) = -loheRHS (spinQuat m) (spinQuat H)) ∧
    (∀ {n m : ℕ} (g : BondGraph n m) (k : Fin m → ℝ) (x : Fin n → Fin 3 → ℝ)
      (hx : ∀ i, vecNormSq (x i) = 1) (γ α : ℝ) (i : Fin n),
      (∀ e, 0 ≤ k e) →
      SpineSU2.su2Energy (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) =
        -2 * ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) ∧
      Quaternion.toMatrixℂ (spinQuat (llgRHS 0 α (x i) (siteField g k x i))) =
        α • SpineSU2.su2Flow (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) i ∧
      dotProduct (x i) (cross3 (x i) (siteField g k x i)) = 0 ∧
      dotProduct (x i) (-cross3 (x i) (cross3 (x i) (siteField g k x i))) = 0 ∧
      dotProduct (x i) (llgRHS γ α (x i) (siteField g k x i)) = 0) ∧
    (∀ {D : ℕ} (Ω : Matrix (Fin D) (Fin D) ℝ) (α : ℝ) (m H : Fin D → ℝ),
      Ωᵀ = -Ω → vecNormSq m = 1 →
      dotProduct m (Ω *ᵥ m) = 0 ∧
      dotProduct m (tangentProjVec m H) = 0 ∧
      dotProduct m (skewLLGRHS Ω α m H) = 0 ∧
      (∀ (γ : ℝ) (m3 H3 : Fin 3 → ℝ), vecNormSq m3 = 1 →
        (γ • crossMat3 H3)ᵀ = -(γ • crossMat3 H3) ∧
        skewLLGRHS (γ • crossMat3 H3) α m3 H3 = llgRHS γ α m3 H3) ∧
      (∀ {n mB : ℕ} (g : BondGraph n mB) (k : Fin mB → ℝ) (x : Fin n → Fin 3 → ℝ)
        (hx : ∀ i, vecNormSq (x i) = 1) (i : Fin n), (∀ e, 0 ≤ k e) →
        Quaternion.toMatrixℂ (spinQuat (skewLLGRHS 0 α (x i) (siteField g k x i))) =
          α • SpineSU2.su2Flow (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) i)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro γG αG m H v hm
    refine ⟨gilbert_iff_ll γG αG hm H v, neg_cross3_cross3_unit hm H, ?_,
      spinQuat_neg_cross3_cross3_eq_neg_loheRHS hm H⟩
    rw [neg_cross3_cross3_unit hm H, spinQuat_tangentProjVec]
  · intro n m g k x hx γ α i hk
    refine ⟨su2Energy_spinSU2State_bondCoupling g k hk x hx,
      su2Flow_spinSU2State_eq_llgDamping g k hk x hx α i,
      dot_cross3_left _ _, ?_, llgRHS_dot_self_zero γ α _ _⟩
    rw [dotProduct_neg, dot_cross3_left, neg_zero]
  · intro D Ω α m H hΩ hm
    have h1 : dotProduct m (Ω *ᵥ m) = 0 := skew_dot_self_zero hΩ m
    have h2 : dotProduct m (tangentProjVec m H) = 0 := dot_tangentProjVec_self hm H
    refine ⟨h1, h2, ?_, ?_, ?_⟩
    · unfold skewLLGRHS
      rw [dotProduct_add, dotProduct_smul, smul_eq_mul, h1, h2, mul_zero, add_zero]
    · intro γ m3 H3 hm3
      refine ⟨?_, skewLLGRHS_three_eq_llgRHS γ α hm3 H3⟩
      rw [Matrix.transpose_smul, crossMat3_transpose, smul_neg]
    · intro n mB g k x hx i hk
      have h0 : skewLLGRHS (0 : Matrix (Fin 3) (Fin 3) ℝ) α (x i) (siteField g k x i) =
          llgRHS 0 α (x i) (siteField g k x i) := by
        have h := skewLLGRHS_three_eq_llgRHS 0 α (hx i) (siteField g k x i)
        simpa using h
      rw [h0]
      exact su2Flow_spinSU2State_eq_llgDamping g k hk x hx α i

/-- **Theorem 2 (`gyrotropic_living_llg_free_capital_ascent_and_zero_precession_cost`,
`root := .rooted`, `spine_law_strict`):**
Proves that gyrotropic precession contributes **exact zero** to the instantaneous rate of the
combined field-inclusive free capital (internal interaction energy alone can exchange with the
external-field term when `h ≠ 0`), so coupling LLG spin dynamics with living `Spine.clr` /
`CLRProfile` bond plasticity yields exact nonnegative whole-network free-capital ascent for BOTH
smooth Bessel `r0Profile` (`Spine.clr`) and bistable rational `gwwProfile` (`R_gww`), with strict
separation over frozen-bond LLG (`η ≡ 0`):
1. **`S²` Living LLG Ascent (rooted in `s2NetworkFreeCap` / `SpineSU2.su2Energy` & `Spine.clr`):**
   On any finite `BondGraph n m` with external fields `h`, arbitrary site gyromagnetic ratios `γ_i`,
   `α ≥ 0`, `r > 0`, `η_e ≥ 0`, unit spins `x(s)_i ∈ S²`, and strictly positive bonds `k(t)_e > 0`
   at evaluation time `t` (nonnegative bonds down to `0` are handled in discrete Theorem 6),
   `HasDerivAt (s2NetworkFreeCap ...) (α ∑_i ‖H_i - (x_i · H_i) x_i‖² + ∑_e η_e P.R(k_e) (c_e - U'_P(k_e))²) t`,
   independent of `γ`, nonnegative (`0 ≤ deriv`), matching `Spine.clr` verbatim at `P = r0Profile`,
   and strictly greater than frozen-bond LLG (`kFrozen` with `kFrozen'(t) = 0`) whenever any active
   bond (`η_e > 0`) is out of equilibrium.
2. **General `S^{D-1}` Field-Orthogonal Skew-Generator Lift:**
   For any `D : ℕ` and skew generators `Ω_i` satisfying `H_i · (Ω_i x_i) = 0`, proves the identical
   exact `HasDerivAt` free-capital ascent and strict frozen-bond separation on `sdNetworkFreeCap`,
   specializing identically to `s2NetworkFreeCap` at `D = 3` and `Spine.clr` at `r0Profile`. -/
theorem gyrotropic_living_llg_free_capital_ascent_and_zero_precession_cost :
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {n m : ℕ} (g : BondGraph n m) (r α : ℝ)
        (h : Fin n → Fin 3 → ℝ) (γ : Fin n → ℝ) (η : Fin m → ℝ)
        (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
        (k kFrozen : ℝ → Fin m → ℝ) (t : ℝ),
        0 < r → 0 ≤ α → (∀ e, 0 ≤ η e) → (∀ e, 0 < k t e) →
        (∀ e, kFrozen t e = k t e) →
        (∀ i, HasDerivAt (fun s => x s i)
          (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i)) t) →
        (∀ e, HasDerivAt (fun s => k s e)
          (vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) →
        (∀ e, HasDerivAt (fun s => kFrozen s e) 0 t) →
        (∀ i, dotProduct (effField g (k t) h (x t) i)
          ((-γ i) • cross3 (x t i) (effField g (k t) h (x t) i)) = 0) ∧
        (∀ e, vecProfileClr r0Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) =
          Spine.clr (η e) r⁻¹ (vecBondAngle (x t (g.src e)) (x t (g.dst e))) (k t e)) ∧
        HasDerivAt (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s))
          (α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) +
            ∑ e : Fin m, η e * P.R (k t e) *
              (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2) t ∧
        0 ≤ deriv (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s)) t ∧
        ((∃ e : Fin m, 0 < η e ∧
            vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) ≠ 0) →
          deriv (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (kFrozen s)) t <
            deriv (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s)) t)) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {D n m : ℕ} (g : BondGraph n m) (r α : ℝ)
        (h : Fin n → Fin D → ℝ) (Ω : Fin n → Matrix (Fin D) (Fin D) ℝ) (η : Fin m → ℝ)
        (x : ℝ → Fin n → Fin D → ℝ) (k kFrozen : ℝ → Fin m → ℝ) (t : ℝ),
        0 < r → 0 ≤ α → (∀ e, 0 ≤ η e) →
        (∀ i, vecNormSq (x t i) = 1) → (∀ e, 0 < k t e) → (∀ e, kFrozen t e = k t e) →
        (∀ i, (Ω i)ᵀ = -(Ω i)) →
        (∀ i, dotProduct (effField g (k t) h (x t) i) (Ω i *ᵥ x t i) = 0) →
        (∀ i, HasDerivAt (fun s => x s i)
          (skewLLGRHS (Ω i) α (x t i) (effField g (k t) h (x t) i)) t) →
        (∀ e, HasDerivAt (fun s => k s e)
          (vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) →
        (∀ e, HasDerivAt (fun s => kFrozen s e) 0 t) →
        (∀ i, dotProduct (x t i) (Ω i *ᵥ x t i) = 0) ∧
        (∀ e, vecProfileClr r0Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) =
          Spine.clr (η e) r⁻¹ (vecBondAngle (x t (g.src e)) (x t (g.dst e))) (k t e)) ∧
        HasDerivAt (fun s => sdNetworkFreeCap P g r h (x s) (k s))
          (α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) +
            ∑ e : Fin m, η e * P.R (k t e) *
              (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2) t ∧
        0 ≤ deriv (fun s => sdNetworkFreeCap P g r h (x s) (k s)) t ∧
        ((∃ e : Fin m, 0 < η e ∧
            vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) ≠ 0) →
          deriv (fun s => sdNetworkFreeCap P g r h (x s) (kFrozen s)) t <
            deriv (fun s => sdNetworkFreeCap P g r h (x s) (k s)) t) ∧
        (∀ (h3 : Fin n → Fin 3 → ℝ) (x3 : Fin n → Fin 3 → ℝ) (hx3 : ∀ i, vecNormSq (x3 i) = 1),
          s2NetworkFreeCap P g r h3 x3 hx3 (k t) = sdNetworkFreeCap P g r h3 x3 (k t))) := by
  refine ⟨?_, ?_⟩
  · intro P hP n m g r α h γ η x hx k kFrozen t hr hα hη hk_pos hkf_eq hx_d hk_d hkf_d
    set Ω : Fin n → Matrix (Fin 3) (Fin 3) ℝ := fun i => γ i • crossMat3 (effField g (k t) h (x t) i)
    have hΩ_orth : ∀ i, dotProduct (effField g (k t) h (x t) i) (Ω i *ᵥ x t i) = 0 := by
      intro i
      dsimp only [Ω]
      rw [Matrix.smul_mulVec, crossMat3_mulVec, dotProduct_smul, dotProduct_neg, smul_eq_mul,
        dot_cross3_right, neg_zero, mul_zero]
    have hx_d' : ∀ i, HasDerivAt (fun s => x s i)
        (skewLLGRHS (Ω i) α (x t i) (effField g (k t) h (x t) i)) t := by
      intro i
      rw [skewLLGRHS_three_eq_llgRHS (γ i) α (hx t i)]
      exact hx_d i
    have hsd := sdNetworkFreeCap_hasDerivAt P hP g r α hr h Ω η x k t (hx t) hk_pos hΩ_orth hx_d' hk_d
    have hkf_eq_fn : kFrozen t = k t := funext hkf_eq
    have hsd_froz : HasDerivAt (fun s => sdNetworkFreeCap P g r h (x s) (kFrozen s))
        (α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) + 0) t := by
      have h0 := sdNetworkFreeCap_hasDerivAt P hP g r α hr h Ω (fun _ => 0) x kFrozen t (hx t)
        (fun e => by rw [hkf_eq e]; exact hk_pos e)
        (fun i => by rw [hkf_eq_fn]; exact hΩ_orth i)
        (fun i => by rw [hkf_eq_fn]; exact hx_d' i)
        (fun e => by
          have hz : vecProfileClr P 0 r (x t (g.src e)) (x t (g.dst e)) (kFrozen t e) = 0 := by
            unfold vecProfileClr profileClr; ring
          rw [hz]; exact hkf_d e)
      rw [hkf_eq_fn] at h0
      convert h0 using 1
      simp
    have hk_ev : ∀ᶠ s in nhds t, ∀ e : Fin m, 0 ≤ k s e := by
      rw [Filter.eventually_all]
      intro e
      filter_upwards [(hk_d e).continuousAt.eventually (lt_mem_nhds (hk_pos e))] with s hs
      exact hs.le
    have hkf_ev : ∀ᶠ s in nhds t, ∀ e : Fin m, 0 ≤ kFrozen s e := by
      rw [Filter.eventually_all]
      intro e
      have hpos_f : 0 < kFrozen t e := by rw [hkf_eq e]; exact hk_pos e
      filter_upwards [(hkf_d e).continuousAt.eventually (lt_mem_nhds hpos_f)] with s hs
      exact hs.le
    have hs2 : HasDerivAt (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s))
        (α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) +
          ∑ e : Fin m, η e * P.R (k t e) *
            (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2) t := by
      refine hsd.congr_of_eventuallyEq ?_
      filter_upwards [hk_ev] with s hs
      exact s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h (x s) (hx s) (k s) hs
    have hs2_froz : HasDerivAt (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (kFrozen s))
        (α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) + 0) t := by
      refine hsd_froz.congr_of_eventuallyEq ?_
      filter_upwards [hkf_ev] with s hs
      exact s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h (x s) (hx s) (kFrozen s) hs
    have hterm_nn : ∀ e : Fin m, 0 ≤ η e * P.R (k t e) *
        (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2 := fun e =>
      mul_nonneg (mul_nonneg (hη e) (P.pos_on_pos (hk_pos e)).le) (sq_nonneg _)
    refine ⟨fun i => by rw [dotProduct_smul, smul_eq_mul, dot_cross3_right, mul_zero],
      fun e => vecProfileClr_r0_eq_spine_clr _ _ _ _ _, hs2, ?_, ?_⟩
    · rw [hs2.deriv]
      have h1 : 0 ≤ α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) :=
        mul_nonneg hα (Finset.sum_nonneg fun _ _ => vecNormSq_nonneg _)
      have h2 : 0 ≤ ∑ e : Fin m, η e * P.R (k t e) *
          (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2 :=
        Finset.sum_nonneg fun e _ => hterm_nn e
      linarith
    · rintro ⟨e0, hη0, hne0⟩
      rw [hs2.deriv, hs2_froz.deriv, add_zero]
      have hdiff_ne : dotProduct (x t (g.src e0)) (x t (g.dst e0)) - profileCostSlope P r (k t e0) ≠ 0 := by
        intro heq
        apply hne0
        rw [vecProfileClr_eq_formula P (η e0) r (hx t (g.src e0)) (hx t (g.dst e0)) (k t e0)]
        have hRne : P.R (k t e0) ≠ 0 := (P.pos_on_pos (hk_pos e0)).ne'
        have hce : dotProduct (x t (g.src e0)) (x t (g.dst e0)) = 2 * k t e0 / (r * P.R (k t e0)) := by
          unfold profileCostSlope at heq; linarith
        rw [hce]; field_simp [hr.ne', hRne]; ring
      have hpos0 : 0 < η e0 * P.R (k t e0) *
          (dotProduct (x t (g.src e0)) (x t (g.dst e0)) - profileCostSlope P r (k t e0)) ^ 2 :=
        mul_pos (mul_pos hη0 (P.pos_on_pos (hk_pos e0))) (sq_pos_of_ne_zero hdiff_ne)
      have hsum_pos : 0 < ∑ e : Fin m, η e * P.R (k t e) *
          (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2 :=
        Finset.sum_pos' (fun e _ => hterm_nn e) ⟨e0, Finset.mem_univ e0, hpos0⟩
      linarith
  · intro P hP D n m g r α h Ω η x k kFrozen t hr hα hη hx_unit hk_pos hkf_eq hΩ_skew hΩ_orth
      hx_d hk_d hkf_d
    have hsd := sdNetworkFreeCap_hasDerivAt P hP g r α hr h Ω η x k t hx_unit hk_pos hΩ_orth hx_d hk_d
    have hkf_eq_fn : kFrozen t = k t := funext hkf_eq
    have hsd_froz : HasDerivAt (fun s => sdNetworkFreeCap P g r h (x s) (kFrozen s))
        (α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) + 0) t := by
      have h0 := sdNetworkFreeCap_hasDerivAt P hP g r α hr h Ω (fun _ => 0) x kFrozen t hx_unit
        (fun e => by rw [hkf_eq e]; exact hk_pos e)
        (fun i => by rw [hkf_eq_fn]; exact hΩ_orth i)
        (fun i => by rw [hkf_eq_fn]; exact hx_d i)
        (fun e => by
          have hz : vecProfileClr P 0 r (x t (g.src e)) (x t (g.dst e)) (kFrozen t e) = 0 := by
            unfold vecProfileClr profileClr; ring
          rw [hz]; exact hkf_d e)
      rw [hkf_eq_fn] at h0
      convert h0 using 1; simp
    have hterm_nn : ∀ e : Fin m, 0 ≤ η e * P.R (k t e) *
        (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2 := fun e =>
      mul_nonneg (mul_nonneg (hη e) (P.pos_on_pos (hk_pos e)).le) (sq_nonneg _)
    refine ⟨fun i => skew_dot_self_zero (hΩ_skew i) (x t i),
      fun e => vecProfileClr_r0_eq_spine_clr _ _ _ _ _, hsd, ?_, ?_,
      fun h3 x3 hx3 => s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h3 x3 hx3 (k t)
        (fun e => (hk_pos e).le)⟩
    · rw [hsd.deriv]
      have h1 : 0 ≤ α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) :=
        mul_nonneg hα (Finset.sum_nonneg fun _ _ => vecNormSq_nonneg _)
      have h2 : 0 ≤ ∑ e : Fin m, η e * P.R (k t e) *
          (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2 :=
        Finset.sum_nonneg fun e _ => hterm_nn e
      linarith
    · rintro ⟨e0, hη0, hne0⟩
      rw [hsd.deriv, hsd_froz.deriv, add_zero]
      have hdiff_ne : dotProduct (x t (g.src e0)) (x t (g.dst e0)) - profileCostSlope P r (k t e0) ≠ 0 := by
        intro heq
        apply hne0
        rw [vecProfileClr_eq_formula P (η e0) r (hx_unit (g.src e0)) (hx_unit (g.dst e0)) (k t e0)]
        have hRne : P.R (k t e0) ≠ 0 := (P.pos_on_pos (hk_pos e0)).ne'
        have hce : dotProduct (x t (g.src e0)) (x t (g.dst e0)) = 2 * k t e0 / (r * P.R (k t e0)) := by
          unfold profileCostSlope at heq; linarith
        rw [hce]; field_simp [hr.ne', hRne]; ring
      have hpos0 : 0 < η e0 * P.R (k t e0) *
          (dotProduct (x t (g.src e0)) (x t (g.dst e0)) - profileCostSlope P r (k t e0)) ^ 2 :=
        mul_pos (mul_pos hη0 (P.pos_on_pos (hk_pos e0))) (sq_pos_of_ne_zero hdiff_ne)
      have hsum_pos : 0 < ∑ e : Fin m, η e * P.R (k t e) *
          (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2 :=
        Finset.sum_pos' (fun e _ => hterm_nn e) ⟨e0, Finset.mem_univ e0, hpos0⟩
      linarith

/-- **Theorem 3 (`llg_two_limit_obstructions_and_balanced_chiral_circulation_witness`,
`root := .rooted`, `spine_law_strict`):**
Separates the two degenerate single-channel limits from balanced Living LLG:
1. **Conservative-Only Limit (`α = 0, η = 0`):** Around any nonzero constant field `H` from any
   non-parallel unit spin `m₀` (`cross3 m₀ H ≠ 0`), the closed-form Rodrigues precession orbit
   `mOrb(t) = rodriguesAboutField H (γ √‖H‖² t) m₀` solves `ṁ = llgRHS γ 0 m H` (`HasDerivAt`
   for all `t ∈ ℝ`), stays on `S²`, is periodic with period `2π / (γ ‖H‖)`, keeps alignment and
   `s2NetworkFreeCap` identically constant (`dF/dt ≡ 0`), and never locks to `unitAxis3 H`.
2. **Overdamped-Only Limit (`γ = 0`):** Exact zero signed chiral circulation
   `llgChiralCirc m H (llgRHS 0 α m H) = 0`, transverse angular momentum `cross3 m v = α (m × H)`,
   and exact network identification with `α • SpineSU2.su2Flow`.
3. **Balanced Living LLG (`γ ≠ 0, α > 0, η > 0`, both `r0Profile` / `Spine.clr` & `gwwProfile`):**
   Proves the general signed chirality laws `llgChiralCirc m H (llgRHS γ α m H) = γ ‖m × H‖²` and
   `dotProduct (cross3 m H) (llgRHS γ α m H) = -γ ‖m × H‖²` (flipping sign identically under
   `γ ↦ -γ`), and constructs a smooth `S²`-valued curve and affine bond curve realizing the coupled
   Living LLG first derivatives at the initial instant `s = 0` at `(![eX3, eY3], ![1/2], r = 6)`
   (an instantaneous first-order realization, not a neighborhood ODE solution trajectory)
   simultaneously achieving strictly positive `deriv (s2NetworkFreeCap ...) 0 > 0`, strict excess
   over frozen-bond LLG, and strictly nonzero signed chiral circulation `γ / 4 ≠ 0` flipping sign
   under `γ ↦ -γ`. -/
theorem llg_two_limit_obstructions_and_balanced_chiral_circulation_witness :
    (∀ (P : CLRProfile) (γ : ℝ) (H m₀ : Fin 3 → ℝ),
      γ ≠ 0 → H ≠ 0 → (hm₀ : vecNormSq m₀ = 1) → cross3 m₀ H ≠ 0 →
      let ω : ℝ := γ * Real.sqrt (vecNormSq H)
      let mOrb : ℝ → Fin 3 → ℝ := fun t => rodriguesAboutField H (ω * t) m₀
      have hmOrb : ∀ t, vecNormSq (mOrb t) = 1 := fun t => by
        dsimp only [mOrb]; rw [rodriguesAboutField_normSq, hm₀]
      ∀ t : ℝ,
        vecNormSq (mOrb t) = 1 ∧
        HasDerivAt mOrb (llgRHS γ 0 (mOrb t) H) t ∧
        mOrb (t + 2 * Real.pi / ω) = mOrb t ∧
        dotProduct (mOrb t) H = dotProduct m₀ H ∧
        s2NetworkFreeCap P singleSiteGraph 1 ![H] (fun _ => mOrb t) (fun _ => hmOrb t) Fin.elim0 =
          dotProduct H m₀ ∧
        HasDerivAt (fun s => s2NetworkFreeCap P singleSiteGraph 1 ![H] (fun _ => mOrb s)
          (fun _ => hmOrb s) Fin.elim0) 0 t ∧
        mOrb t ≠ unitAxis3 H) ∧
    (∀ (α : ℝ) (m H : Fin 3 → ℝ), vecNormSq m = 1 →
      llgChiralCirc m H (llgRHS 0 α m H) = 0 ∧
      cross3 m (llgRHS 0 α m H) = α • cross3 m H ∧
      (∀ {n mB : ℕ} (g : BondGraph n mB) (k : Fin mB → ℝ) (x : Fin n → Fin 3 → ℝ)
        (hx : ∀ i, vecNormSq (x i) = 1) (i : Fin n), (∀ e, 0 ≤ k e) →
        Quaternion.toMatrixℂ (spinQuat (llgRHS 0 α (x i) (siteField g k x i))) =
          α • SpineSU2.su2Flow (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) i)) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ (γ α η : ℝ), γ ≠ 0 → 0 < α → 0 < η →
        (∀ (m H : Fin 3 → ℝ), vecNormSq m = 1 →
          llgChiralCirc m H (llgRHS γ α m H) = γ * vecNormSq (cross3 m H) ∧
          dotProduct (cross3 m H) (llgRHS γ α m H) = -γ * vecNormSq (cross3 m H) ∧
          llgChiralCirc m H (llgRHS (-γ) α m H) = -llgChiralCirc m H (llgRHS γ α m H)) ∧
        (let x0 : Fin 2 → Fin 3 → ℝ := ![eX3, eY3]
         let k0 : Fin 1 → ℝ := ![1 / 2]
         let H0 : Fin 3 → ℝ := effField twoSiteOneBondGraph k0 (fun _ => 0) x0 0
         let H1 : Fin 3 → ℝ := effField twoSiteOneBondGraph k0 (fun _ => 0) x0 1
         let v0 : Fin 3 → ℝ := llgRHS γ α (x0 0) H0
         let v1 : Fin 3 → ℝ := llgRHS γ α (x0 1) H1
         let xCur : ℝ → Fin 2 → Fin 3 → ℝ :=
           fun s => ![sphereTangentCurve (x0 0) v0 s, sphereTangentCurve (x0 1) v1 s]
         let kCur : ℝ → Fin 1 → ℝ :=
           fun s => ![1 / 2 + s * vecProfileClr P η 6 (x0 0) (x0 1) (1 / 2)]
         let kFroz : ℝ → Fin 1 → ℝ := fun _ => k0
         ∃ hxCur : ∀ s i, vecNormSq (xCur s i) = 1,
           xCur 0 = x0 ∧ kCur 0 = k0 ∧
           (∀ i, HasDerivAt (fun s => xCur s i)
             (llgRHS γ α (x0 i) (effField twoSiteOneBondGraph k0 (fun _ => 0) x0 i)) 0) ∧
           HasDerivAt (fun s => kCur s 0) (vecProfileClr P η 6 (x0 0) (x0 1) (1 / 2)) 0 ∧
           vecProfileClr r0Profile η 6 (x0 0) (x0 1) (1 / 2) =
             Spine.clr η 6⁻¹ (vecBondAngle (x0 0) (x0 1)) (1 / 2) ∧
           0 < deriv (fun s => s2NetworkFreeCap P twoSiteOneBondGraph 6 (fun _ => 0)
             (xCur s) (hxCur s) (kCur s)) 0 ∧
           deriv (fun s => s2NetworkFreeCap P twoSiteOneBondGraph 6 (fun _ => 0)
             (xCur s) (hxCur s) (kFroz s)) 0 <
             deriv (fun s => s2NetworkFreeCap P twoSiteOneBondGraph 6 (fun _ => 0)
               (xCur s) (hxCur s) (kCur s)) 0 ∧
           llgChiralCirc (x0 0) H0 v0 = γ / 4 ∧
           llgChiralCirc (x0 0) H0 v0 ≠ 0 ∧
           llgChiralCirc (x0 0) H0 (llgRHS (-γ) α (x0 0) H0) = -llgChiralCirc (x0 0) H0 v0)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro P γ H m₀ hγ hH hm₀ hcross ω mOrb hmOrb t
    have hHnorm_pos : 0 < Real.sqrt (vecNormSq H) := Real.sqrt_pos.mpr (vecNormSq_pos_of_ne_zero hH)
    have hω_ne : ω ≠ 0 := mul_ne_zero hγ hHnorm_pos.ne'
    have hn_unit : vecNormSq (unitAxis3 H) = 1 := unitAxis3_normSq hH
    have hmOrb_eq : ∀ s, mOrb s = rodrigues3 (unitAxis3 H) (ω * s) m₀ := fun s => by
      dsimp only [mOrb]; unfold rodriguesAboutField; simp [hH]
    have hderiv : HasDerivAt mOrb (llgRHS γ 0 (mOrb t) H) t := by
      have h1 := rodrigues3_hasDerivAt hn_unit ω m₀ t
      have hfun : mOrb = fun s => rodrigues3 (unitAxis3 H) (ω * s) m₀ := funext hmOrb_eq
      rw [hfun]
      refine h1.congr_deriv ?_
      dsimp only
      rw [← hmOrb_eq t]
      unfold llgRHS
      rw [zero_smul, sub_zero]
      have hH_cross : cross3 (mOrb t) H =
          Real.sqrt (vecNormSq H) • cross3 (mOrb t) (unitAxis3 H) := by
        calc
          cross3 (mOrb t) H = cross3 (mOrb t) (Real.sqrt (vecNormSq H) • unitAxis3 H) := by
            rw [unitAxis3_smul_norm hH]
          _ = Real.sqrt (vecNormSq H) • cross3 (mOrb t) (unitAxis3 H) := cross3_smul_right _ _ _
      rw [hH_cross, smul_smul, cross3_anticomm (mOrb t) (unitAxis3 H), smul_neg]
      dsimp only [ω]
      funext i; simp only [Pi.smul_apply, Pi.neg_apply, smul_eq_mul]; ring
    have hper : mOrb (t + 2 * Real.pi / ω) = mOrb t := by
      rw [hmOrb_eq, hmOrb_eq]
      have harg : ω * (t + 2 * Real.pi / ω) = ω * t + 2 * Real.pi := by field_simp [hω_ne]
      rw [harg]
      unfold rodrigues3
      rw [Real.cos_add_two_pi, Real.sin_add_two_pi]
    have hdot : dotProduct (mOrb t) H = dotProduct m₀ H := by
      dsimp only [mOrb]; exact rodriguesAboutField_dot_field H (ω * t) m₀
    have hcap_val : ∀ s, s2NetworkFreeCap P singleSiteGraph 1 ![H] (fun _ => mOrb s)
        (fun _ => hmOrb s) Fin.elim0 = dotProduct H m₀ := by
      intro s
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P singleSiteGraph 1 _ _ _ _ (fun e => Fin.elim0 e)]
      unfold sdNetworkFreeCap
      simp only [Finset.univ_eq_empty, Finset.sum_empty, zero_add, sub_zero, Fin.sum_univ_one,
        Matrix.cons_val_zero]
      rw [dotProduct_comm H (mOrb s), dotProduct_comm H m₀]
      exact rodriguesAboutField_dot_field H (ω * s) m₀
    have hcap_d : HasDerivAt (fun s => s2NetworkFreeCap P singleSiteGraph 1 ![H] (fun _ => mOrb s)
        (fun _ => hmOrb s) Fin.elim0) 0 t := by
      have hf : (fun s => s2NetworkFreeCap P singleSiteGraph 1 ![H] (fun _ => mOrb s)
          (fun _ => hmOrb s) Fin.elim0) = fun _ => dotProduct H m₀ := funext hcap_val
      rw [hf]; exact hasDerivAt_const t _
    have hnolock : mOrb t ≠ unitAxis3 H := by
      intro heq
      have hdot_eq : dotProduct (mOrb t) H = Real.sqrt (vecNormSq H) := by
        rw [heq]
        calc
          dotProduct (unitAxis3 H) H
            = dotProduct (unitAxis3 H) (Real.sqrt (vecNormSq H) • unitAxis3 H) := by
                rw [unitAxis3_smul_norm hH]
          _ = Real.sqrt (vecNormSq H) * vecNormSq (unitAxis3 H) := by
                rw [dotProduct_smul, smul_eq_mul]; rfl
          _ = Real.sqrt (vecNormSq H) := by rw [hn_unit, mul_one]
      have hlag := cross3_lagrange m₀ H
      rw [hm₀, one_mul] at hlag
      have hpos : 0 < vecNormSq (cross3 m₀ H) := vecNormSq_pos_of_ne_zero hcross
      have hsq_eq : (dotProduct m₀ H) ^ 2 = vecNormSq H := by
        rw [← hdot, hdot_eq, Real.sq_sqrt (vecNormSq_nonneg H)]
      linarith
    exact ⟨hmOrb t, hderiv, hper, hdot, hcap_val t, hcap_d, hnolock⟩
  · intro α m H hm
    refine ⟨?_, ?_, fun g k x hx i hk => su2Flow_spinSU2State_eq_llgDamping g k hk x hx α i⟩
    · rw [llgChiralCirc_llgRHS 0 α hm H]; ring
    · unfold llgRHS
      have htriple3 : cross3 m (cross3 m (cross3 m H)) = -cross3 m H := by
        rw [cross3_triple, dot_cross3_left, zero_smul, zero_sub]
        have hmm : dotProduct m m = 1 := hm
        rw [hmm, one_smul]
      rw [neg_zero, zero_smul, zero_sub, ← neg_smul, cross3_smul_right, htriple3]
      funext i; simp only [Pi.neg_apply, Pi.smul_apply, smul_eq_mul]; ring
  · intro P hP γ α η hγ hα hη
    refine ⟨fun m H hm => ⟨llgChiralCirc_llgRHS γ α hm H, dot_cross3_llgRHS γ α hm H, by
      rw [llgChiralCirc_llgRHS (-γ) α hm H, llgChiralCirc_llgRHS γ α hm H]; ring⟩, ?_⟩
    dsimp only
    set x0 : Fin 2 → Fin 3 → ℝ := ![eX3, eY3]
    set k0 : Fin 1 → ℝ := ![1 / 2]
    set H0 : Fin 3 → ℝ := effField twoSiteOneBondGraph k0 (fun _ => 0) x0 0
    set H1 : Fin 3 → ℝ := effField twoSiteOneBondGraph k0 (fun _ => 0) x0 1
    set v0 : Fin 3 → ℝ := llgRHS γ α (x0 0) H0
    set v1 : Fin 3 → ℝ := llgRHS γ α (x0 1) H1
    set xCur : ℝ → Fin 2 → Fin 3 → ℝ :=
      fun s => ![sphereTangentCurve (x0 0) v0 s, sphereTangentCurve (x0 1) v1 s]
    set kCur : ℝ → Fin 1 → ℝ :=
      fun s => ![1 / 2 + s * vecProfileClr P η 6 (x0 0) (x0 1) (1 / 2)]
    set kFroz : ℝ → Fin 1 → ℝ := fun _ => k0
    have hx0_unit : ∀ i : Fin 2, vecNormSq (x0 i) = 1 := by
      intro i; fin_cases i
      · exact eX3_normSq
      · exact eY3_normSq
    have hxCur : ∀ s i, vecNormSq (xCur s i) = 1 := by
      intro s i; fin_cases i
      · exact sphereTangentCurve_normSq (hx0_unit 0) (llgRHS_dot_self_zero γ α (x0 0) H0) s
      · exact sphereTangentCurve_normSq (hx0_unit 1) (llgRHS_dot_self_zero γ α (x0 1) H1) s
    have hxCur0 : xCur 0 = x0 := by
      funext i; fin_cases i
      · exact sphereTangentCurve_zero (hx0_unit 0)
      · exact sphereTangentCurve_zero (hx0_unit 1)
    have hkCur0 : kCur 0 = k0 := by
      funext e; fin_cases e; simp [kCur, k0]
    have hxCur_d : ∀ i : Fin 2, HasDerivAt (fun s => xCur s i)
        (llgRHS γ α (x0 i) (effField twoSiteOneBondGraph k0 (fun _ => 0) x0 i)) 0 := by
      intro i; fin_cases i
      · exact sphereTangentCurve_hasDerivAt_zero (hx0_unit 0) (llgRHS_dot_self_zero γ α (x0 0) H0)
      · exact sphereTangentCurve_hasDerivAt_zero (hx0_unit 1) (llgRHS_dot_self_zero γ α (x0 1) H1)
    have hkCur_d : HasDerivAt (fun s => kCur s 0) (vecProfileClr P η 6 (x0 0) (x0 1) (1 / 2)) 0 := by
      have h1 := (hasDerivAt_const (0 : ℝ) (1 / 2 : ℝ)).add
        ((hasDerivAt_id (0 : ℝ)).mul_const (vecProfileClr P η 6 (x0 0) (x0 1) (1 / 2)))
      convert h1 using 1; ring
    have hH0_eq : H0 = (1 / 2 : ℝ) • eY3 := by
      unfold H0 effField siteField twoSiteOneBondGraph k0 x0
      rw [Fin.sum_univ_one]; simp
    have hdot01 : dotProduct (x0 0) (x0 1) = 0 := by
      simp [dotProduct, x0, eX3, eY3, Fin.sum_univ_three]
    have hclr_ne : vecProfileClr P η 6 (x0 0) (x0 1) (1 / 2) ≠ 0 := by
      rw [vecProfileClr_eq_formula P η 6 (hx0_unit 0) (hx0_unit 1) (1 / 2), hdot01]
      nlinarith
    have hasc := gyrotropic_living_llg_free_capital_ascent_and_zero_precession_cost.1 P hP
      twoSiteOneBondGraph 6 α (fun _ => 0) (fun _ => γ) (fun _ => η) xCur hxCur kCur kFroz 0
      (by norm_num) hα.le (fun _ => hη.le)
      (fun e => by fin_cases e; simp [kCur])
      (fun e => by fin_cases e; simp [kFroz, k0, kCur])
      (fun i => by rw [hxCur0, hkCur0]; exact hxCur_d i)
      (fun e => by fin_cases e; rw [hxCur0, hkCur0]; exact hkCur_d)
      (fun e => by fin_cases e; exact hasDerivAt_const 0 _)
    have hsep : deriv (fun s => s2NetworkFreeCap P twoSiteOneBondGraph 6 (fun _ => 0)
        (xCur s) (hxCur s) (kFroz s)) 0 <
        deriv (fun s => s2NetworkFreeCap P twoSiteOneBondGraph 6 (fun _ => 0)
          (xCur s) (hxCur s) (kCur s)) 0 := by
      apply hasc.2.2.2.2
      refine ⟨0, hη, ?_⟩
      rw [hxCur0, hkCur0]
      exact hclr_ne
    have hfroz_nn : 0 ≤ deriv (fun s => s2NetworkFreeCap P twoSiteOneBondGraph 6 (fun _ => 0)
        (xCur s) (hxCur s) (kFroz s)) 0 := by
      have hasc_f := gyrotropic_living_llg_free_capital_ascent_and_zero_precession_cost.1 P hP
        twoSiteOneBondGraph 6 α (fun _ => 0) (fun _ => γ) (fun _ => 0) xCur hxCur kFroz kFroz 0
        (by norm_num) hα.le (fun _ => le_rfl)
        (fun e => by fin_cases e; simp [kFroz, k0])
        (fun _ => rfl)
        (fun i => by rw [hxCur0]; exact hxCur_d i)
        (fun e => by
          have hz : vecProfileClr P 0 6 (xCur 0 (twoSiteOneBondGraph.src e))
              (xCur 0 (twoSiteOneBondGraph.dst e)) (kFroz 0 e) = 0 := by
            unfold vecProfileClr profileClr; ring
          rw [hz]; exact hasDerivAt_const 0 _)
        (fun _ => hasDerivAt_const 0 _)
      exact hasc_f.2.2.2.1
    have hchir : llgChiralCirc (x0 0) H0 v0 = γ / 4 := by
      rw [llgChiralCirc_llgRHS γ α (hx0_unit 0) H0, hH0_eq]
      have hcx : vecNormSq (cross3 (x0 0) ((1 / 2 : ℝ) • eY3)) = 1 / 4 := by
        simp [vecNormSq, dotProduct, cross3, x0, eX3, eY3, Fin.sum_univ_three]
        norm_num
      rw [hcx]; ring
    refine ⟨hxCur, hxCur0, hkCur0, hxCur_d, hkCur_d, vecProfileClr_r0_eq_spine_clr _ _ _ _ _,
      lt_of_le_of_lt hfroz_nn hsep, hsep, hchir, ?_, ?_⟩
    · rw [hchir]; intro h0; apply hγ; linarith
    · rw [llgChiralCirc_llgRHS (-γ) α (hx0_unit 0) H0, llgChiralCirc_llgRHS γ α (hx0_unit 0) H0]
      ring

/-- **Theorem 4 (`llg_so3_equivariance_mirror_chirality_and_od_conjugated_generator_equivariance`,
`root := .rooted`, `spine_law_strict`):**
Establishes full orthogonal symmetry and axial chirality laws of Living LLG:
1. **`O(3)` Master Equivariance & Mirror-Chirality Law (covering both `SO(3)` `det Q = +1` and
   improper reflections `det Q = -1`):**
   For every `Q : Matrix (Fin 3) (Fin 3) ℝ` with `Qᵀ * Q = 1`:
   - `Q (u × v) = (det Q) (Qu × Qv)`,
   - `Q (llgRHS γ α m H) = llgRHS (det Q · γ) α (Qm) (QH)` (proper rotations commute identically;
     improper reflections preserve Gilbert damping and flip `γ ↦ -γ`),
   - `llgChiralCirc (Qm) (QH) (Qv) = det Q · llgChiralCirc m H v`,
   - `s2NetworkFreeCap` (rooted in `SpineSU2.su2Energy`) and living `vecProfileClr` (`Spine.clr`
     at `r0Profile`) are **identically invariant** under ALL `Q ∈ O(3)`!
2. **`O(D)` Conjugated-Generator Equivariance & 3D Hodge-Star Unification:**
   For every `D : ℕ`, `Q ∈ O(D)` (`Qᵀ * Q = 1`, both `det = ±1`), and skew generator `Ω ∈ 𝔰𝔬(D)`,
   `Ω' = Q Ω Qᵀ` is skew-symmetric, preserves field-orthogonality, satisfies
   `Q (skewLLGRHS Ω α m H) = skewLLGRHS (Q Ω Qᵀ) α (Qm) (QH)`, preserves `sdNetworkFreeCap` and
   `vecProfileClr` (`Spine.clr` at `r0Profile`), and at `D = 3` satisfies
   `Q (γ • crossMat3 H) Qᵀ = (det Q · γ) • crossMat3 (QH)`. -/
theorem llg_so3_equivariance_mirror_chirality_and_od_conjugated_generator_equivariance :
    (∀ (Q : Matrix (Fin 3) (Fin 3) ℝ) (hQ : Qᵀ * Q = 1),
      (Q.det = 1 ∨ Q.det = -1) ∧
      (∀ (u v : Fin 3 → ℝ), Q *ᵥ cross3 u v = Q.det • cross3 (Q *ᵥ u) (Q *ᵥ v)) ∧
      (∀ (γ α : ℝ) (m H : Fin 3 → ℝ),
        Q *ᵥ llgRHS γ α m H = llgRHS (Q.det * γ) α (Q *ᵥ m) (Q *ᵥ H)) ∧
      (∀ (m H v : Fin 3 → ℝ),
        llgChiralCirc (Q *ᵥ m) (Q *ᵥ H) (Q *ᵥ v) = Q.det * llgChiralCirc m H v) ∧
      (∀ (P : CLRProfile) (η r k : ℝ) (u v : Fin 3 → ℝ),
        vecProfileClr P η r (Q *ᵥ u) (Q *ᵥ v) k = vecProfileClr P η r u v k ∧
        Spine.clr η r⁻¹ (vecBondAngle (Q *ᵥ u) (Q *ᵥ v)) k = Spine.clr η r⁻¹ (vecBondAngle u v) k) ∧
      (∀ (P : CLRProfile) {n mB : ℕ} (g : BondGraph n mB) (r : ℝ)
        (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
        (k : Fin mB → ℝ), (∀ e, 0 ≤ k e) →
        s2NetworkFreeCap P g r (fun i => Q *ᵥ h i) (fun i => Q *ᵥ x i)
          (fun i => by rw [orth_vecNormSq hQ, hx i]) k =
          s2NetworkFreeCap P g r h x hx k)) ∧
    (∀ {D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ), Qᵀ * Q = 1 →
      (∀ (Ω : Matrix (Fin D) (Fin D) ℝ) (α : ℝ) (m H : Fin D → ℝ),
        Ωᵀ = -Ω →
        (Q * Ω * Qᵀ)ᵀ = -(Q * Ω * Qᵀ) ∧
        (dotProduct H (Ω *ᵥ m) = 0 → dotProduct (Q *ᵥ H) ((Q * Ω * Qᵀ) *ᵥ (Q *ᵥ m)) = 0) ∧
        Q *ᵥ skewLLGRHS Ω α m H = skewLLGRHS (Q * Ω * Qᵀ) α (Q *ᵥ m) (Q *ᵥ H)) ∧
      (∀ (P : CLRProfile) {n mB : ℕ} (g : BondGraph n mB) (r : ℝ)
        (h : Fin n → Fin D → ℝ) (x : Fin n → Fin D → ℝ) (k : Fin mB → ℝ),
        sdNetworkFreeCap P g r (fun i => Q *ᵥ h i) (fun i => Q *ᵥ x i) k =
          sdNetworkFreeCap P g r h x k) ∧
      (∀ (P : CLRProfile) (η r k : ℝ) (u v : Fin D → ℝ),
        vecProfileClr P η r (Q *ᵥ u) (Q *ᵥ v) k = vecProfileClr P η r u v k ∧
        Spine.clr η r⁻¹ (vecBondAngle (Q *ᵥ u) (Q *ᵥ v)) k = Spine.clr η r⁻¹ (vecBondAngle u v) k) ∧
      (∀ (Q3 : Matrix (Fin 3) (Fin 3) ℝ), Q3ᵀ * Q3 = 1 → ∀ (γ : ℝ) (H3 : Fin 3 → ℝ),
        Q3 * (γ • crossMat3 H3) * Q3ᵀ = (Q3.det * γ) • crossMat3 (Q3 *ᵥ H3))) := by
  refine ⟨?_, ?_⟩
  · intro Q hQ
    have hdet2 : Q.det * Q.det = 1 := orth_det_sq hQ
    have hdet_pm : Q.det = 1 ∨ Q.det = -1 := by
      have h : (Q.det - 1) * (Q.det + 1) = 0 := by linarith
      rcases mul_eq_zero.mp h with h1 | h2
      · left; linarith
      · right; linarith
    refine ⟨hdet_pm, fun u v => orth_cross3 hQ u v, ?_, ?_, ?_, ?_⟩
    · intro γ α m H
      unfold llgRHS
      rw [Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_smul, orth_cross3 hQ, orth_cross3 hQ,
        orth_cross3 hQ, cross3_smul_right, smul_smul, smul_smul, smul_smul, mul_assoc α Q.det Q.det,
        hdet2, mul_one]
      funext i; simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
    · intro m H v
      unfold llgChiralCirc
      have h1 : dotProduct (Q *ᵥ H) (Q *ᵥ cross3 m v) = dotProduct H (cross3 m v) :=
        orth_dot hQ H (cross3 m v)
      rw [orth_cross3 hQ m v, dotProduct_smul, smul_eq_mul] at h1
      have h2 := congrArg (Q.det * ·) h1
      rw [← mul_assoc, hdet2, one_mul] at h2
      exact h2
    · intro P η r k u v
      have hang : vecBondAngle (Q *ᵥ u) (Q *ᵥ v) = vecBondAngle u v := by
        unfold vecBondAngle; rw [orth_dot hQ]
      exact ⟨by unfold vecProfileClr; rw [hang], by rw [hang]⟩
    · intro P n mB g r h x hx k hk
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P g r _ _ _ k hk,
        s2NetworkFreeCap_eq_sdNetworkFreeCap P g r _ _ _ k hk]
      unfold sdNetworkFreeCap
      simp_rw [orth_dot hQ]
  · intro D Q hQ
    refine ⟨?_, ?_, ?_, fun Q3 hQ3 γ H3 => orth_crossMat3_conj hQ3 γ H3⟩
    · intro Ω α m H hΩ
      have hconj_skew : (Q * Ω * Qᵀ)ᵀ = -(Q * Ω * Qᵀ) := by
        rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose, hΩ,
          Matrix.neg_mul, Matrix.mul_neg, Matrix.mul_assoc]
      have hconj_act : (Q * Ω * Qᵀ) *ᵥ (Q *ᵥ m) = Q *ᵥ (Ω *ᵥ m) := by
        rw [Matrix.mulVec_mulVec, Matrix.mul_assoc (Q * Ω) Qᵀ Q, hQ, Matrix.mul_one,
          ← Matrix.mulVec_mulVec]
      refine ⟨hconj_skew, ?_, ?_⟩
      · intro horth
        rw [hconj_act, orth_dot hQ, horth]
      · unfold skewLLGRHS
        rw [Matrix.mulVec_add, Matrix.mulVec_smul, ← hconj_act, orth_tangentProjVec hQ]
    · intro P n mB g r h x k
      unfold sdNetworkFreeCap
      simp_rw [orth_dot hQ]
    · intro P η r k u v
      have hang : vecBondAngle (Q *ᵥ u) (Q *ᵥ v) = vecBondAngle u v := by
        unfold vecBondAngle; rw [orth_dot hQ]
      exact ⟨by unfold vecProfileClr; rw [hang], by rw [hang]⟩

/-- **Theorem 5 (`living_llg_vs_frozen_magnet_stale_bond_trap_separation`,
`root := .rooted`, `spine_law_strict`):**
Explicit finite-graph separation between classical static-coupling LLG (`η = 0`, `dK/dt = 0`) and
Living LLG (`η = 3`, `dK/dt ≠ 0` via `Spine.clr` / `CLRProfile`) at supercritical maintenance
capacity `r = 6 > 4` on `fourSiteTwoBondGraph` (`trapExtField = ![6 e_x, -6 e_x, 6 e_x, 6 e_x]`,
`trapInitBonds = ![12, 1]`, `trapInitSpins = ![trapSpin0, trapSpin1, eX3, eX3]`), verified for
BOTH smooth Bessel `r0Profile` (`Spine.clr`) AND bistable rational `gwwProfile` (`R_gww`):
1. **Supercritical Regime Non-Degeneracy (Supported Bond Thrives):**
   `0 < vecProfileClr P 3 6 eX3 eX3 1` (matching `Spine.clr` at `r0Profile`), and along the living
   trajectory `(trLiving T).2 1 ≥ 1` with `(trLiving T).1 2 = eX3` and `(trLiving T).1 3 = eX3` for
   all `T : ℕ`.
2. **Classical Frozen-Bond LLG (`η = 0`) Is Permanently Trapped:**
   - Exact continuous-time equilibrium: `∀ i γ α, llgRHS γ α (trapInitSpins i) (effField ... i) = 0`.
   - Frozen free capital at the tilted trap strictly exceeds the external-field-aligned state
     `trapAlignedSpins` by `+27 / 2` (`s2NetworkFreeCap ... trapInitSpins - s2NetworkFreeCap ... trapAlignedSpins = 27 / 2`;
     rotating the common transverse component about the `x`-axis yields equally valued traps).
   - For EVERY finite sequential precession schedule `precessSched : List (Fin 4 × ℝ)` reused at
     each iteration (with fixed alignment sweep order `alignSites = [0, 1, 2, 3]`) and `∀ T : ℕ`,
     discrete frozen LLG (`η = 0`) stays identically at `(trapInitSpins, trapInitBonds)` forever
     with `dotProduct ((trFrozen T).1 0) eX3 = 1 / 4`.
3. **Living LLG (`η = 3`, `2 η = 6 ≤ r = 6`) Escapes, Dissolves the Contradicted Bond, and Locks:**
   - Strictly negative bond drift at the trap: `vecProfileClr P 3 6 trapSpin0 trapSpin1 12 < 0`.
   - For EVERY finite sequential precession schedule `precessSched : List (Fin 4 × ℝ)` reused at
     each iteration (with `alignSites = [0, 1, 2, 3]`): whole-network `s2NetworkFreeCap` is
     monotonically non-decreasing (`∀ T`), the contradicted bond dissolves to `0` by `T = 2`
     (`(trLiving 2).2 0 = 0`), and for ALL `T ≥ 3`, `(trLiving T).2 0 = 0`, `(trLiving T).1 0 = eX3`,
     `(trLiving T).1 1 = -eX3`, `(trLiving T).1 2 = eX3`, `(trLiving T).1 3 = eX3` (achieving exact
     alignment `dotProduct ((trLiving T).1 0) eX3 = 1` and `dotProduct ((trLiving T).1 1) (-eX3) = 1`
     while keeping the supported bond alive at `1 ≤ (trLiving T).2 1`). -/
theorem living_llg_vs_frozen_magnet_stale_bond_trap_separation :
    ∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ (precessSched : List (Fin 4 × ℝ)),
        let w1 : Fin 2 → ℝ := ![1, 1]
        let alignSites : List (Fin 4) := [0, 1, 2, 3]
        let trFrozen := fun T => alternatingLLGSweepTraj P 0 6 w1 fourSiteTwoBondGraph trapExtField
          precessSched alignSites T (trapInitSpins, trapInitBonds)
        let trLiving := fun T => alternatingLLGSweepTraj P 3 6 w1 fourSiteTwoBondGraph trapExtField
          precessSched alignSites T (trapInitSpins, trapInitBonds)
        0 < vecProfileClr P 3 6 eX3 eX3 1 ∧
        vecProfileClr r0Profile 3 6 eX3 eX3 1 = Spine.clr 3 6⁻¹ (vecBondAngle eX3 eX3) 1 ∧
        vecProfileClr P 3 6 trapSpin0 trapSpin1 12 < 0 ∧
        (∀ (i : Fin 4) (γ α : ℝ),
          llgRHS γ α (trapInitSpins i)
            (effField fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins i) = 0) ∧
        s2NetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField trapInitSpins trapInitSpins_normSq
            trapInitBonds -
          s2NetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField trapAlignedSpins
            trapAlignedSpins_normSq trapInitBonds = 27 / 2 ∧
        (∀ T : ℕ, trFrozen T = (trapInitSpins, trapInitBonds) ∧
          dotProduct ((trFrozen T).1 0) eX3 = 1 / 4) ∧
        (∃ hxLiv : ∀ T i, vecNormSq ((trLiving T).1 i) = 1,
          (∀ T : ℕ,
            (∀ e : Fin 2, 0 ≤ (trLiving T).2 e) ∧
            1 ≤ (trLiving T).2 1 ∧
            (trLiving T).1 2 = eX3 ∧ (trLiving T).1 3 = eX3 ∧
            s2NetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField
              (trLiving T).1 (hxLiv T) (trLiving T).2 ≤
            s2NetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField
              (trLiving (T + 1)).1 (hxLiv (T + 1)) (trLiving (T + 1)).2) ∧
          (trLiving 2).2 0 = 0 ∧
          (∀ T : ℕ, 3 ≤ T →
            (trLiving T).2 0 = 0 ∧
            (trLiving T).1 0 = eX3 ∧ (trLiving T).1 1 = -eX3 ∧
            dotProduct ((trLiving T).1 0) eX3 = 1 ∧
            dotProduct ((trLiving T).1 1) (-eX3) = 1)) := by
  intro P hP precessSched
  dsimp only
  set w1 : Fin 2 → ℝ := ![1, 1]
  set alignSites : List (Fin 4) := [0, 1, 2, 3]
  set trFrozen := fun T => alternatingLLGSweepTraj P 0 6 w1 fourSiteTwoBondGraph trapExtField
    precessSched alignSites T (trapInitSpins, trapInitBonds)
  set trLiving := fun T => alternatingLLGSweepTraj P 3 6 w1 fourSiteTwoBondGraph trapExtField
    precessSched alignSites T (trapInitSpins, trapInitBonds)
  have hR1 : (1 / 3 : ℝ) < P.R 1 := r0_and_gww_R_one_gt_third P hP
  have hgood_pos : 0 < vecProfileClr P 3 6 eX3 eX3 1 := by
    rw [vecProfileClr_eq_formula P 3 6 eX3_normSq eX3_normSq 1]
    have hdot : dotProduct eX3 eX3 = 1 := eX3_normSq
    rw [hdot]; linarith
  have hdot_trap01 : dotProduct trapSpin0 trapSpin1 = 7 / 8 := by
    simp only [dotProduct, trapSpin0, trapSpin1, Fin.sum_univ_three, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
    have h15 : Real.sqrt 15 * Real.sqrt 15 = 15 := Real.mul_self_sqrt (by norm_num)
    nlinarith
  have hstale_neg : vecProfileClr P 3 6 trapSpin0 trapSpin1 12 < 0 := by
    rw [vecProfileClr_eq_formula P 3 6 trapSpin0_normSq trapSpin1_normSq 12, hdot_trap01]
    have hlt1 : P.R 12 < 1 := P.lt_one (by norm_num)
    have hpos : 0 < P.R 12 := P.pos_on_pos (by norm_num)
    nlinarith
  have hct_eq : ∀ (i : Fin 4) (γ α : ℝ),
      llgRHS γ α (trapInitSpins i)
        (effField fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins i) = 0 := by
    intro i γ α
    have hp := trapInitSpins_effField_parallel
    have hpar : ∀ (c : ℝ) (u : Fin 3 → ℝ), llgRHS γ α u (c • u) = 0 := fun c u => by
      have hcz : cross3 u 0 = 0 := by funext a; fin_cases a <;> simp [cross3]
      unfold llgRHS
      rw [cross3_smul_right, cross3_self, smul_zero, smul_zero, hcz, smul_zero, sub_zero]
    match i with
    | 0 => rw [hp.1]; exact hpar 12 trapSpin0
    | 1 => rw [hp.2.1]; exact hpar 12 trapSpin1
    | 2 => rw [hp.2.2.1]; exact hpar 7 eX3
    | 3 => rw [hp.2.2.2]; exact hpar 7 eX3
  have heX_dot : dotProduct eX3 eX3 = 1 := eX3_normSq
  have hcap_gap :
      s2NetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField trapInitSpins trapInitSpins_normSq
          trapInitBonds -
        s2NetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField trapAlignedSpins
          trapAlignedSpins_normSq trapInitBonds = 27 / 2 := by
    have hk_nn : ∀ e : Fin 2, 0 ≤ trapInitBonds e := fun e => by
      match e with
      | 0 => norm_num [trapInitBonds]
      | 1 => norm_num [trapInitBonds]
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ hk_nn,
      s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ hk_nn]
    unfold sdNetworkFreeCap fourSiteTwoBondGraph trapExtField trapInitBonds
      trapInitSpins trapAlignedSpins
    simp_rw [Fin.sum_univ_two, Fin.sum_univ_four]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons, hdot_trap01, heX_dot]
    have hd0 : dotProduct ((6 : ℝ) • eX3) trapSpin0 = 3 / 2 := by
      simp [dotProduct, trapSpin0, eX3, Fin.sum_univ_three]; norm_num
    have hd1 : dotProduct ((-6 : ℝ) • eX3) trapSpin1 = 3 / 2 := by
      simp [dotProduct, trapSpin1, eX3, Fin.sum_univ_three]; norm_num
    have hd2 : dotProduct ((6 : ℝ) • eX3) eX3 = 6 := by
      rw [smul_dotProduct, smul_eq_mul, heX_dot]; ring
    have hd3 : dotProduct ((-6 : ℝ) • eX3) (-eX3) = 6 := by
      rw [smul_dotProduct, dotProduct_neg, smul_eq_mul, heX_dot]; ring
    have hd4 : dotProduct eX3 (-eX3) = -1 := by
      rw [dotProduct_neg, heX_dot]
    rw [hd0, hd1, hd2, hd3, hd4]; ring
  have hstep_trap_precess :
      sweepPrecess3 fourSiteTwoBondGraph trapInitBonds trapExtField precessSched trapInitSpins =
        trapInitSpins := by
    induction precessSched with
    | nil => rfl
    | cons p rest ih =>
        rcases p with ⟨idx, θ⟩
        have h1 : singleSitePrecess3 fourSiteTwoBondGraph trapInitBonds trapExtField
            trapInitSpins idx θ = trapInitSpins := by
          unfold singleSitePrecess3
          funext j
          by_cases hj : j = idx
          · rw [hj]
            simp only [Function.update_self]
            have hp := trapInitSpins_effField_parallel
            match idx with
            | 0 => rw [hp.1]; exact rodriguesAboutField_pos_smul trapSpin0_normSq (by norm_num) θ
            | 1 => rw [hp.2.1]; exact rodriguesAboutField_pos_smul trapSpin1_normSq (by norm_num) θ
            | 2 => rw [hp.2.2.1]; exact rodriguesAboutField_pos_smul eX3_normSq (by norm_num) θ
            | 3 => rw [hp.2.2.2]; exact rodriguesAboutField_pos_smul eX3_normSq (by norm_num) θ
          · simp [Function.update_of_ne hj]
        rw [sweepPrecess3, h1, ih]
  have hstep_trap_align :
      sweepAlignVec fourSiteTwoBondGraph trapInitBonds trapExtField alignSites trapInitSpins =
        trapInitSpins := by
    have hp := trapInitSpins_effField_parallel
    have h0 : singleSiteAlignVec fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins 0 =
        trapInitSpins := by
      unfold singleSiteAlignVec
      rw [hp.1, alignVecToField_pos_smul trapSpin0_normSq (by norm_num)]
      exact Function.update_eq_self 0 trapInitSpins
    have h1 : singleSiteAlignVec fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins 1 =
        trapInitSpins := by
      unfold singleSiteAlignVec
      rw [hp.2.1, alignVecToField_pos_smul trapSpin1_normSq (by norm_num)]
      exact Function.update_eq_self 1 trapInitSpins
    have h2 : singleSiteAlignVec fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins 2 =
        trapInitSpins := by
      unfold singleSiteAlignVec
      rw [hp.2.2.1, alignVecToField_pos_smul eX3_normSq (by norm_num)]
      exact Function.update_eq_self 2 trapInitSpins
    have h3 : singleSiteAlignVec fourSiteTwoBondGraph trapInitBonds trapExtField trapInitSpins 3 =
        trapInitSpins := by
      unfold singleSiteAlignVec
      rw [hp.2.2.2, alignVecToField_pos_smul eX3_normSq (by norm_num)]
      exact Function.update_eq_self 3 trapInitSpins
    simp only [alignSites, sweepAlignVec, h0, h1, h2, h3]
  have hfroz_all : ∀ T : ℕ, trFrozen T = (trapInitSpins, trapInitBonds) := by
    intro T
    induction T with
    | zero => rfl
    | succ T ih =>
        change alternatingLLGSweepStep P 0 6 w1 fourSiteTwoBondGraph trapExtField precessSched
          alignSites (trFrozen T) = (trapInitSpins, trapInitBonds)
        rw [ih]
        dsimp only [alternatingLLGSweepStep]
        rw [hstep_trap_precess, hstep_trap_align]
        ext1
        · rfl
        · funext e
          unfold openLawVecBondStep vecProfileClr profileClr
          have hnn : 0 ≤ trapInitBonds e := by fin_cases e <;> norm_num [trapInitBonds]
          simp [max_eq_right hnn]
  have htrap0_x : dotProduct (trapInitSpins 0) eX3 = 1 / 4 := by
    simp [dotProduct, trapInitSpins, trapSpin0, eX3, Fin.sum_univ_three]
  -- Living trajectory invariants & exact dissolution / lock-on proof
  have hstep_bond_formula : ∀ (x : Fin 4 → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
      (k : Fin 2 → ℝ) (e : Fin 2),
      openLawVecBondStep P 3 6 w1 fourSiteTwoBondGraph x k e =
        max 0 (3 * P.R (k e) * dotProduct (x (fourSiteTwoBondGraph.src e))
          (x (fourSiteTwoBondGraph.dst e))) := by
    intro x hx k e
    unfold openLawVecBondStep
    have hw1 : w1 e * 3 = 3 := by fin_cases e <;> norm_num [w1]
    rw [hw1, vecProfileClr_eq_formula P 3 6 (hx _) (hx _) (k e)]
    congr 1; ring
  have hstep_liv_state : ∀ T : ℕ,
      (∀ i : Fin 4, vecNormSq ((trLiving T).1 i) = 1) ∧
      (∀ e : Fin 2, 0 ≤ (trLiving T).2 e) ∧
      1 ≤ (trLiving T).2 1 ∧
      (trLiving T).1 2 = eX3 ∧ (trLiving T).1 3 = eX3 := by
    intro T
    induction T with
    | zero =>
        refine ⟨trapInitSpins_normSq, fun e => by
            match e with
            | 0 => show (0 : ℝ) ≤ trapInitBonds 0; norm_num [trapInitBonds]
            | 1 => show (0 : ℝ) ≤ trapInitBonds 1; norm_num [trapInitBonds],
          by show (1 : ℝ) ≤ trapInitBonds 1; norm_num [trapInitBonds], rfl, rfl⟩
    | succ T ih =>
        obtain ⟨hxT, hkT_nn, hkT1, hxT2, hxT3⟩ := ih
        set xT := (trLiving T).1
        set kT := (trLiving T).2
        set x1 := sweepPrecess3 fourSiteTwoBondGraph kT trapExtField precessSched xT
        set x2 := sweepAlignVec fourSiteTwoBondGraph kT trapExtField alignSites x1
        have hx1_unit : ∀ i, vecNormSq (x1 i) = 1 := sweepPrecess3_normSq _ _ _ _ _ hxT
        have hx1_23 : x1 2 = eX3 ∧ x1 3 = eX3 :=
          aligned_subpair_preserved_by_precess kT (hkT_nn 1) precessSched xT hxT2 hxT3
        have hx2_unit : ∀ i, vecNormSq (x2 i) = 1 := sweepAlignVec_normSq _ _ _ _ _ hx1_unit
        have hx2_23 : x2 2 = eX3 ∧ x2 3 = eX3 := by
          set y0 := singleSiteAlignVec fourSiteTwoBondGraph kT trapExtField x1 0
          set y1 := singleSiteAlignVec fourSiteTwoBondGraph kT trapExtField y0 1
          set y2 := singleSiteAlignVec fourSiteTwoBondGraph kT trapExtField y1 2
          have hy0_2 : y0 2 = eX3 := by simp [y0, singleSiteAlignVec, hx1_23.1]
          have hy0_3 : y0 3 = eX3 := by simp [y0, singleSiteAlignVec, hx1_23.2]
          have hy1_2 : y1 2 = eX3 := by simp [y1, singleSiteAlignVec, hy0_2]
          have hy1_3 : y1 3 = eX3 := by simp [y1, singleSiteAlignVec, hy0_3]
          have hy2_2 : y2 2 = eX3 := by
            unfold y2 singleSiteAlignVec
            simp only [Function.update_self]
            rw [(effField_fourSite kT y1).2.2.1, hy1_3, ← add_smul]
            exact alignVecToField_pos_smul eX3_normSq (by linarith) _
          have hy2_3 : y2 3 = eX3 := by simp [y2, singleSiteAlignVec, hy1_3]
          have hy3_2 : singleSiteAlignVec fourSiteTwoBondGraph kT trapExtField y2 3 2 = eX3 := by
            simp [singleSiteAlignVec, hy2_2]
          have hy3_3 : singleSiteAlignVec fourSiteTwoBondGraph kT trapExtField y2 3 3 = eX3 := by
            unfold singleSiteAlignVec
            simp only [Function.update_self]
            rw [(effField_fourSite kT y2).2.2.2, hy2_2, ← add_smul]
            exact alignVecToField_pos_smul eX3_normSq (by linarith) _
          exact ⟨hy3_2, hy3_3⟩
        have hk'_nn : ∀ e, 0 ≤ openLawVecBondStep P 3 6 w1 fourSiteTwoBondGraph x2 kT e :=
          fun _ => le_max_left _ _
        have hk'1 : 1 ≤ openLawVecBondStep P 3 6 w1 fourSiteTwoBondGraph x2 kT 1 := by
          rw [hstep_bond_formula x2 hx2_unit kT 1]
          have hsrc : fourSiteTwoBondGraph.src 1 = 2 := rfl
          have hdst : fourSiteTwoBondGraph.dst 1 = 3 := rfl
          rw [hsrc, hdst, hx2_23.1, hx2_23.2, heX_dot, mul_one]
          have hRge : P.R 1 ≤ P.R (kT 1) := P.mono (by norm_num) hkT1
          exact le_trans (by linarith) (le_max_right _ _)
        exact ⟨hx2_unit, hk'_nn, hk'1, hx2_23.1, hx2_23.2⟩
  have hxLiv : ∀ T i, vecNormSq ((trLiving T).1 i) = 1 := fun T => (hstep_liv_state T).1
  have hmonotone : ∀ T : ℕ,
      s2NetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField
        (trLiving T).1 (hxLiv T) (trLiving T).2 ≤
      s2NetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField
        (trLiving (T + 1)).1 (hxLiv (T + 1)) (trLiving (T + 1)).2 := by
    intro T
    have hkT := (hstep_liv_state T).2.1
    have hkT1 := (hstep_liv_state (T + 1)).2.1
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ hkT,
      s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ hkT1]
    set xT := (trLiving T).1
    set kT := (trLiving T).2
    set x1 := sweepPrecess3 fourSiteTwoBondGraph kT trapExtField precessSched xT
    set x2 := sweepAlignVec fourSiteTwoBondGraph kT trapExtField alignSites x1
    have h1 := sweepPrecess3_sdNetworkFreeCap_eq P fourSiteTwoBondGraph
      fourSiteTwoBondGraph_loopless 6 trapExtField kT precessSched xT
    have h2 := sweepAlignVec_sdNetworkFreeCap_le P fourSiteTwoBondGraph
      fourSiteTwoBondGraph_loopless 6 trapExtField kT alignSites x1
      (sweepPrecess3_normSq _ _ _ _ _ (hxLiv T))
    have h3 := (openLawVecBondStep_sdNetworkFreeCap_ascent P hP fourSiteTwoBondGraph 3 6 w1
      trapExtField x2 kT (by norm_num) (by norm_num)
      (fun e => by fin_cases e <;> norm_num [w1])
      (fun e => by fin_cases e <;> norm_num [w1])
      (sweepAlignVec_normSq _ _ _ _ _ (sweepPrecess3_normSq _ _ _ _ _ (hxLiv T))) hkT).2.1
    change sdNetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField xT kT ≤
      sdNetworkFreeCap P fourSiteTwoBondGraph 6 trapExtField x2
        (openLawVecBondStep P 3 6 w1 fourSiteTwoBondGraph x2 kT)
    linarith
  -- Step T = 1: k_stale(1) < 3
  have hk1_lt3 : (trLiving 1).2 0 < 3 := by
    change openLawVecBondStep P 3 6 w1 fourSiteTwoBondGraph
      (sweepAlignVec fourSiteTwoBondGraph trapInitBonds trapExtField alignSites
        (sweepPrecess3 fourSiteTwoBondGraph trapInitBonds trapExtField precessSched trapInitSpins))
      trapInitBonds 0 < 3
    rw [hstep_trap_precess, hstep_trap_align, hstep_bond_formula trapInitSpins trapInitSpins_normSq
      trapInitBonds 0]
    have hsrc : fourSiteTwoBondGraph.src 0 = 0 := rfl
    have hdst : fourSiteTwoBondGraph.dst 0 = 1 := rfl
    rw [hsrc, hdst]
    change max 0 (3 * P.R 12 * dotProduct trapSpin0 trapSpin1) < 3
    rw [hdot_trap01]
    have hlt1 : P.R 12 < 1 := P.lt_one (by norm_num)
    exact max_lt (by norm_num) (by nlinarith)
  -- Step T = 2: k_stale(2) = 0
  have hk2_eq0 : (trLiving 2).2 0 = 0 := by
    set x1T := (trLiving 1).1
    set k1T := (trLiving 1).2
    have hx1T := hxLiv 1
    have hk1T_nn := (hstep_liv_state 1).2.1
    set z0 := sweepPrecess3 fourSiteTwoBondGraph k1T trapExtField precessSched x1T
    have hz0_unit : ∀ i, vecNormSq (z0 i) = 1 := sweepPrecess3_normSq _ _ _ _ _ hx1T
    set y0 := singleSiteAlignVec fourSiteTwoBondGraph k1T trapExtField z0 0
    set y1 := singleSiteAlignVec fourSiteTwoBondGraph k1T trapExtField y0 1
    set y2 := singleSiteAlignVec fourSiteTwoBondGraph k1T trapExtField y1 2
    set y3 := singleSiteAlignVec fourSiteTwoBondGraph k1T trapExtField y2 3
    have hy0_0 : y0 0 = alignVecToField (k1T 0 • z0 1 + (6 : ℝ) • eX3) (z0 0) := by
      unfold y0 singleSiteAlignVec
      simp only [Function.update_self]
      rw [(effField_fourSite k1T z0).1]
    have hy0_1 : y0 1 = z0 1 := by simp [y0, singleSiteAlignVec]
    have hy1_0 : y1 0 = y0 0 := by simp [y1, singleSiteAlignVec]
    have hy1_1 : y1 1 = alignVecToField (k1T 0 • y0 0 + (-6 : ℝ) • eX3) (z0 1) := by
      unfold y1 singleSiteAlignVec
      simp only [Function.update_self, hy0_1]
      rw [(effField_fourSite k1T y0).2.1]
    have hy3_0 : y3 0 = y0 0 := by simp [y3, y2, singleSiteAlignVec, hy1_0]
    have hy3_1 : y3 1 = y1 1 := by simp [y3, y2, singleSiteAlignVec]
    have hdot_neg : dotProduct (y3 0) (y3 1) < 0 := by
      have hH0_ne : k1T 0 • z0 1 + (6 : ℝ) • eX3 ≠ 0 := by
        intro h0
        have hm := unit_dot_mem_Icc (hz0_unit 1) eX3_normSq
        have hcomp : (k1T 0 • z0 1 + (6 : ℝ) • eX3) 0 = 0 := congrFun h0 0
        have hz01 : z0 1 0 = dotProduct (z0 1) eX3 := by
          simp [dotProduct, eX3, Fin.sum_univ_three]
        simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, eX3, Matrix.cons_val_zero] at hcomp
        nlinarith [hk1T_nn 0, hk1_lt3, hm.1, hz01]
      have hy0_eq : y0 0 = alignVecToField (k1T 0 • z0 1 + (6 : ℝ) • eX3) (z0 1) := by
        rw [hy0_0]; unfold alignVecToField; simp only [hH0_ne, ↓reduceIte]
      rw [hy3_0, hy3_1, hy1_1, hy0_eq]
      exact decoupled_dot_neg_after_sweep (hk1T_nn 0) hk1_lt3 (hz0_unit 1)
    have hstep2 : (trLiving 2).2 0 = openLawVecBondStep P 3 6 w1 fourSiteTwoBondGraph y3 k1T 0 := rfl
    rw [hstep2, hstep_bond_formula y3 (hxLiv 2) k1T 0]
    have hsrc : fourSiteTwoBondGraph.src 0 = 0 := rfl
    have hdst : fourSiteTwoBondGraph.dst 0 = 1 := rfl
    rw [hsrc, hdst]
    have hRnn : 0 ≤ P.R (k1T 0) := by
      rcases eq_or_lt_of_le (show 0 ≤ k1T 0 from hk1T_nn 0) with heq | hpos
      · rw [← heq, P.zero_eq]
      · exact (P.pos_on_pos hpos).le
    exact max_eq_left (mul_nonpos_of_nonneg_of_nonpos (by linarith) hdot_neg.le)
  -- Step T ≥ 3: exact alignment (+eX3, -eX3) and k_stale(T) = 0 forever!
  have hlock : ∀ T : ℕ, 3 ≤ T →
      (trLiving T).2 0 = 0 ∧ (trLiving T).1 0 = eX3 ∧ (trLiving T).1 1 = -eX3 := by
    intro T hT
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hT
    induction m with
    | zero =>
        change (trLiving 3).2 0 = 0 ∧ (trLiving 3).1 0 = eX3 ∧ (trLiving 3).1 1 = -eX3
        set x2T := (trLiving 2).1
        set k2T := (trLiving 2).2
        set z0 := sweepPrecess3 fourSiteTwoBondGraph k2T trapExtField precessSched x2T
        set y0 := singleSiteAlignVec fourSiteTwoBondGraph k2T trapExtField z0 0
        set y1 := singleSiteAlignVec fourSiteTwoBondGraph k2T trapExtField y0 1
        set y2 := singleSiteAlignVec fourSiteTwoBondGraph k2T trapExtField y1 2
        set y3 := singleSiteAlignVec fourSiteTwoBondGraph k2T trapExtField y2 3
        have hy0_0 : y0 0 = eX3 := by
          unfold y0 singleSiteAlignVec
          simp only [Function.update_self]
          rw [(effField_fourSite k2T z0).1, hk2_eq0, zero_smul, zero_add]
          exact alignVecToField_pos_smul eX3_normSq (by norm_num) _
        have hy1_1 : y1 1 = -eX3 := by
          unfold y1 singleSiteAlignVec
          simp only [Function.update_self]
          rw [(effField_fourSite k2T y0).2.1, hk2_eq0, zero_smul, zero_add]
          have hneg : (-6 : ℝ) • eX3 = (6 : ℝ) • (-eX3) := by
            funext a; simp [Pi.smul_apply, Pi.neg_apply]
          rw [hneg]
          exact alignVecToField_pos_smul neg_eX3_normSq (by norm_num) _
        have hy3_0 : y3 0 = eX3 := by simp [y3, y2, y1, singleSiteAlignVec, hy0_0]
        have hy3_1 : y3 1 = -eX3 := by simp [y3, y2, singleSiteAlignVec, hy1_1]
        have hk3_0 : (trLiving 3).2 0 = 0 := by
          change openLawVecBondStep P 3 6 w1 fourSiteTwoBondGraph y3 k2T 0 = 0
          rw [hstep_bond_formula y3 (hxLiv 3) k2T 0, hk2_eq0, P.zero_eq]
          simp
        exact ⟨hk3_0, hy3_0, hy3_1⟩
    | succ m ih =>
        obtain ⟨hkm0, hxm0, hxm1⟩ := ih (by omega)
        set xM := (trLiving (3 + m)).1
        set kM := (trLiving (3 + m)).2
        have hstM := hstep_liv_state (3 + m)
        have hpre : sweepPrecess3 fourSiteTwoBondGraph kM trapExtField precessSched xM = xM :=
          full_aligned_preserved_by_precess kM hkm0 (hstM.2.1 1) precessSched xM hxm0 hxm1
            hstM.2.2.2.1 hstM.2.2.2.2
        have hnext_eq : (trLiving (3 + (m + 1))) =
            alternatingLLGSweepStep P 3 6 w1 fourSiteTwoBondGraph trapExtField precessSched
              alignSites (xM, kM) := rfl
        set y0 := singleSiteAlignVec fourSiteTwoBondGraph kM trapExtField xM 0
        set y1 := singleSiteAlignVec fourSiteTwoBondGraph kM trapExtField y0 1
        set y2 := singleSiteAlignVec fourSiteTwoBondGraph kM trapExtField y1 2
        set y3 := singleSiteAlignVec fourSiteTwoBondGraph kM trapExtField y2 3
        have hy0_0 : y0 0 = eX3 := by
          unfold y0 singleSiteAlignVec
          simp only [Function.update_self]
          rw [(effField_fourSite kM xM).1, hkm0, zero_smul, zero_add]
          exact alignVecToField_pos_smul eX3_normSq (by norm_num) _
        have hy1_1 : y1 1 = -eX3 := by
          unfold y1 singleSiteAlignVec
          simp only [Function.update_self]
          rw [(effField_fourSite kM y0).2.1, hkm0, zero_smul, zero_add]
          have hneg : (-6 : ℝ) • eX3 = (6 : ℝ) • (-eX3) := by
            funext a; simp [Pi.smul_apply, Pi.neg_apply]
          rw [hneg]
          exact alignVecToField_pos_smul neg_eX3_normSq (by norm_num) _
        have hy3_0 : y3 0 = eX3 := by simp [y3, y2, y1, singleSiteAlignVec, hy0_0]
        have hy3_1 : y3 1 = -eX3 := by simp [y3, y2, singleSiteAlignVec, hy1_1]
        have hxnext0 : (trLiving (3 + (m + 1))).1 0 = eX3 := by
          rw [hnext_eq]; dsimp only [alternatingLLGSweepStep]; rw [hpre]; exact hy3_0
        have hxnext1 : (trLiving (3 + (m + 1))).1 1 = -eX3 := by
          rw [hnext_eq]; dsimp only [alternatingLLGSweepStep]; rw [hpre]; exact hy3_1
        have hknext0 : (trLiving (3 + (m + 1))).2 0 = 0 := by
          have hy3_unit : ∀ i, vecNormSq (y3 i) = 1 :=
            singleSiteAlignVec_normSq _ _ _ _
              (singleSiteAlignVec_normSq _ _ _ _
                (singleSiteAlignVec_normSq _ _ _ _
                  (singleSiteAlignVec_normSq _ _ _ _ (hxLiv (3 + m)) 0) 1) 2) 3
          rw [hnext_eq]; dsimp only [alternatingLLGSweepStep]; rw [hpre]
          change openLawVecBondStep P 3 6 w1 fourSiteTwoBondGraph y3 kM 0 = 0
          rw [hstep_bond_formula y3 hy3_unit kM 0, hkm0, P.zero_eq]
          simp
        exact ⟨hknext0, hxnext0, hxnext1⟩
  refine ⟨hgood_pos, vecProfileClr_r0_eq_spine_clr _ _ _ _ _, hstale_neg, hct_eq, hcap_gap,
    fun T => ⟨hfroz_all T, by
      change dotProduct ((trFrozen T).1 0) eX3 = 1 / 4
      rw [hfroz_all T]; exact htrap0_x⟩,
    ⟨hxLiv, fun T => ⟨(hstep_liv_state T).2.1, (hstep_liv_state T).2.2.1,
      (hstep_liv_state T).2.2.2.1, (hstep_liv_state T).2.2.2.2, hmonotone T⟩,
      hk2_eq0, fun T hT => ?_⟩⟩
  obtain ⟨hkT0, hxT0, hxT1⟩ := hlock T hT
  exact ⟨hkT0, hxT0, hxT1, by rw [hxT0]; exact eX3_normSq, by rw [hxT1]; exact neg_eX3_normSq⟩

/-- **Theorem 6 (`discrete_rodrigues_cayley_precession_and_alternating_llg_free_capital_ascent`,
`root := .rooted`, `spine_law_strict`):**
Closes the exact discrete-time Living LLG bridge to `FiniteStepAlternatingCoherenceAscent`:
1. **Structure-Preserving Sequential Precession (3D Rodrigues + Single-Site Arbitrary-`D` Cayley):**
   - Each individual single-site 3D Rodrigues rotation (`singleSitePrecess3`) about the live local
     field `effField g k h x i` preserves exact unit norm `vecNormSq = 1`, exact alignment with the
     field used for that rotation (`m' · H_i = m · H_i`), and exact **zero change** in whole-network
     `s2NetworkFreeCap` on any loopless `BondGraph n m`.
   - Any complete sequential sweep (`sweepPrecess3`) preserves exact unit norms and exact zero
     whole-network `s2NetworkFreeCap` change (subsequent site rotations may change an earlier site's
     live neighbor field, so per-site alignment is preserved step-by-step rather than sweep-wide).
   - For arbitrary dimension `D : ℕ`, any skew generator `Ωᵀ = -Ω` fixing `effField g k h x i`,
     and any step size `τ : ℝ`, `(I - (τ/2) Ω)` is unconditionally invertible, and the single-site
     `cayleyStep Ω τ` preserves exact unit norm, local-field alignment, and whole-network
     `sdNetworkFreeCap` (matching `s2NetworkFreeCap` at `D = 3`).
2. **Full 3-Stage Alternating 3D Living LLG Monotone Ascent (`∀ T : ℕ`, Both `r0Profile` /
   `Spine.clr` & `gwwProfile` / `R_gww`) + Equatorial `S¹ ⊂ S²` Match:**
   Composing 3D `[sweepPrecess3] → [sweepAlignVec or inertia-stabilized syncAlignVec] →
   [openLawVecBondStep under 2 w_e η ≤ r]` from unit initial spins and nonnegative initial bonds
   yields arbitrary-horizon (`∀ T : ℕ`) monotonic whole-network `s2NetworkFreeCap` ascent for BOTH
   sequential and synchronous schedules on BOTH `r0Profile` and `gwwProfile`, with exact equatorial
   coincidence `s2NetworkFreeCap P g r 0 (eqSpin ∘ φ) k = FiniteStepAlternatingCoherenceAscent.networkFreeCap P g r φ k`.
3. **Explicit Failure Counterexamples (Naive Euler & Simultaneous Coupled Precession):**
   - Naive explicit Euler precession `m + dt • ((-γ) • (m × H))` strictly breaks unit norm
     (`vecNormSq mEuler = 1 + (dt · γ)² ‖m × H‖² > 1` whenever `dt ≠ 0, γ ≠ 0, m × H ≠ 0`),
     contrasting with exact norm and `s2NetworkFreeCap` invariance under Rodrigues precession.
   - Naive simultaneous `π/2` Rodrigues precession of both neighbors on `twoSiteOneBondGraph`
     (`x₀ = ![eX3, ![3/5, 4/5, 0]]`, `k = ![1]`) strictly drops `s2NetworkFreeCap` by `-128 / 125 < 0`
     for EVERY `CLRProfile P` and `r : ℝ`, whereas sequential `sweepPrecess3` preserves
     `s2NetworkFreeCap` with exact zero change! -/
theorem discrete_rodrigues_cayley_precession_and_alternating_llg_free_capital_ascent :
    (∀ (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
      (h : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ) (x : Fin n → Fin 3 → ℝ)
      (hx : ∀ j, vecNormSq (x j) = 1) (i : Fin n) (θ : ℝ) (sched : List (Fin n × ℝ)),
      (∀ e, g.src e ≠ g.dst e) → (∀ e, 0 ≤ k e) →
      (∀ j, vecNormSq (singleSitePrecess3 g k h x i θ j) = 1) ∧
      dotProduct (rodriguesAboutField (effField g k h x i) θ (x i)) (effField g k h x i) =
        dotProduct (x i) (effField g k h x i) ∧
      s2NetworkFreeCap P g r h (singleSitePrecess3 g k h x i θ)
        (singleSitePrecess3_normSq g k h x hx i θ) k =
        s2NetworkFreeCap P g r h x hx k ∧
      s2NetworkFreeCap P g r h (sweepPrecess3 g k h sched x)
        (sweepPrecess3_normSq g k h sched x hx) k =
        s2NetworkFreeCap P g r h x hx k ∧
      (∀ {D : ℕ} (Ω : Matrix (Fin D) (Fin D) ℝ) (τ : ℝ)
        (hD : Fin n → Fin D → ℝ) (xD : Fin n → Fin D → ℝ),
        Ωᵀ = -Ω → (∀ j, vecNormSq (xD j) = 1) → Ω *ᵥ effField g k hD xD i = 0 →
        (1 - (τ / 2) • Ω).det ≠ 0 ∧
        vecNormSq (cayleyStep Ω τ (xD i)) = 1 ∧
        dotProduct (cayleyStep Ω τ (xD i)) (effField g k hD xD i) =
          dotProduct (xD i) (effField g k hD xD i) ∧
        sdNetworkFreeCap P g r hD (Function.update xD i (cayleyStep Ω τ (xD i))) k =
          sdNetworkFreeCap P g r hD xD k)) ∧
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {n m : ℕ} (g : BondGraph n m) (η r : ℝ) (w : Fin m → ℝ) (δ : Fin n → ℝ)
        (h : Fin n → Fin 3 → ℝ) (precessSched : List (Fin n × ℝ)) (alignSites : List (Fin n))
        (x₀ : Fin n → Fin 3 → ℝ) (hx₀ : ∀ i, vecNormSq (x₀ i) = 1) (k₀ : Fin m → ℝ),
        (∀ e, g.src e ≠ g.dst e) → 0 ≤ η → 0 < r →
        (∀ e, 0 ≤ w e) → (∀ e, 2 * (w e * η) ≤ r) → (∀ i, 0 ≤ δ i) → (∀ e, 0 ≤ k₀ e) →
        let trSw := fun T => alternatingLLGSweepTraj P η r w g h precessSched alignSites T (x₀, k₀)
        let trSy := fun T => alternatingLLGSyncTraj P η r w δ g h precessSched T (x₀, k₀)
        (∀ φ : Fin n → ℝ,
          s2NetworkFreeCap P g r (fun _ => 0) (fun i => eqSpin (φ i))
            (fun i => eqSpin_normSq (φ i)) k₀ =
            FiniteStepAlternatingCoherenceAscent.networkFreeCap P g r φ k₀) ∧
        (∃ hxSw : ∀ T i, vecNormSq ((trSw T).1 i) = 1,
          ∀ T : ℕ,
            (∀ e : Fin m, 0 ≤ (trSw T).2 e) ∧
            s2NetworkFreeCap P g r h x₀ hx₀ k₀ ≤
              s2NetworkFreeCap P g r h (trSw T).1 (hxSw T) (trSw T).2 ∧
            s2NetworkFreeCap P g r h (trSw T).1 (hxSw T) (trSw T).2 ≤
              s2NetworkFreeCap P g r h (trSw (T + 1)).1 (hxSw (T + 1)) (trSw (T + 1)).2) ∧
        (∃ hxSy : ∀ T i, vecNormSq ((trSy T).1 i) = 1,
          ∀ T : ℕ,
            (∀ e : Fin m, 0 ≤ (trSy T).2 e) ∧
            s2NetworkFreeCap P g r h x₀ hx₀ k₀ ≤
              s2NetworkFreeCap P g r h (trSy T).1 (hxSy T) (trSy T).2 ∧
            s2NetworkFreeCap P g r h (trSy T).1 (hxSy T) (trSy T).2 ≤
              s2NetworkFreeCap P g r h (trSy (T + 1)).1 (hxSy (T + 1)) (trSy (T + 1)).2)) ∧
    ((∀ (P : CLRProfile) (r γ dt : ℝ) (m H : Fin 3 → ℝ) (hm : vecNormSq m = 1),
      γ ≠ 0 → dt ≠ 0 → cross3 m H ≠ 0 →
      let mEuler := m + dt • ((-γ) • cross3 m H)
      let mRod := rodriguesAboutField H (γ * dt * Real.sqrt (vecNormSq H)) m
      vecNormSq mEuler = 1 + (dt * γ) ^ 2 * vecNormSq (cross3 m H) ∧
      1 < vecNormSq mEuler ∧
      vecNormSq mRod = 1 ∧
      s2NetworkFreeCap P singleSiteGraph r ![H] (fun _ => mRod)
        (fun _ => by dsimp only [mRod]; rw [rodriguesAboutField_normSq, hm]) Fin.elim0 =
        s2NetworkFreeCap P singleSiteGraph r ![H] (fun _ => m)
          (fun _ => hm) Fin.elim0) ∧
     (∀ (P : CLRProfile) (r : ℝ),
      let x0 : Fin 2 → Fin 3 → ℝ := ![eX3, ![3 / 5, 4 / 5, 0]]
      let k1 : Fin 1 → ℝ := ![1]
      let xSim : Fin 2 → Fin 3 → ℝ := fun i =>
        rodriguesAboutField (effField twoSiteOneBondGraph k1 (fun _ => 0) x0 i) (Real.pi / 2) (x0 i)
      let xSeq : Fin 2 → Fin 3 → ℝ :=
        sweepPrecess3 twoSiteOneBondGraph k1 (fun _ => 0) [(0, Real.pi / 2), (1, Real.pi / 2)] x0
      ∃ (hx0 : ∀ i, vecNormSq (x0 i) = 1) (hxSim : ∀ i, vecNormSq (xSim i) = 1)
        (hxSeq : ∀ i, vecNormSq (xSeq i) = 1),
        s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) xSim hxSim k1 -
          s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) x0 hx0 k1 = -(128 / 125) ∧
        s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) xSim hxSim k1 <
          s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) x0 hx0 k1 ∧
        s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) xSeq hxSeq k1 =
          s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) x0 hx0 k1)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro P n m g r h k x hx i θ sched hloop hk
    refine ⟨singleSitePrecess3_normSq g k h x hx i θ,
      rodriguesAboutField_dot_field (effField g k h x i) θ (x i), ?_, ?_, ?_⟩
    · rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h _ _ k hk,
        s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h _ _ k hk]
      exact singleSitePrecess3_sdNetworkFreeCap_eq P g hloop r h k x i θ
    · rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h _ _ k hk,
        s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h _ _ k hk]
      exact sweepPrecess3_sdNetworkFreeCap_eq P g hloop r h k sched x
    · intro D Ω τ hD xD hΩ hxD hΩH
      have hc := cayleyStep_normSq_and_dot hΩ τ (xD i) (effField g k hD xD i) hΩH
      refine ⟨cayley_mat_det_ne_zero hΩ τ, by rw [hc.1, hxD i], hc.2, ?_⟩
      have hdiff := single_site_sdNetworkFreeCap_diff P g hloop r hD k xD i (cayleyStep Ω τ (xD i))
      rw [sub_dotProduct, hc.2] at hdiff
      linarith
  · intro P hP n m g η r w δ h precessSched alignSites x₀ hx₀ k₀ hloop hη hr hw hcfl hδ hk₀
    dsimp only
    set trSw := fun T => alternatingLLGSweepTraj P η r w g h precessSched alignSites T (x₀, k₀)
    set trSy := fun T => alternatingLLGSyncTraj P η r w δ g h precessSched T (x₀, k₀)
    have hsw_inv : ∀ T : ℕ, (∀ i, vecNormSq ((trSw T).1 i) = 1) ∧ (∀ e, 0 ≤ (trSw T).2 e) := by
      intro T
      induction T with
      | zero => exact ⟨hx₀, hk₀⟩
      | succ T ih =>
          refine ⟨sweepAlignVec_normSq _ _ _ _ _ (sweepPrecess3_normSq _ _ _ _ _ ih.1),
            fun _ => le_max_left _ _⟩
    have hsy_inv : ∀ T : ℕ, (∀ i, vecNormSq ((trSy T).1 i) = 1) ∧ (∀ e, 0 ≤ (trSy T).2 e) := by
      intro T
      induction T with
      | zero => exact ⟨hx₀, hk₀⟩
      | succ T ih =>
          refine ⟨syncAlignVec_normSq _ _ _ _ _ (sweepPrecess3_normSq _ _ _ _ _ ih.1),
            fun _ => le_max_left _ _⟩
    have hxSw : ∀ T i, vecNormSq ((trSw T).1 i) = 1 := fun T => (hsw_inv T).1
    have hxSy : ∀ T i, vecNormSq ((trSy T).1 i) = 1 := fun T => (hsy_inv T).1
    have hsw_step : ∀ T : ℕ,
        s2NetworkFreeCap P g r h (trSw T).1 (hxSw T) (trSw T).2 ≤
          s2NetworkFreeCap P g r h (trSw (T + 1)).1 (hxSw (T + 1)) (trSw (T + 1)).2 := by
      intro T
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h _ _ _ (hsw_inv T).2,
        s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h _ _ _ (hsw_inv (T + 1)).2]
      set xT := (trSw T).1
      set kT := (trSw T).2
      set x1 := sweepPrecess3 g kT h precessSched xT
      set x2 := sweepAlignVec g kT h alignSites x1
      have h1 := sweepPrecess3_sdNetworkFreeCap_eq P g hloop r h kT precessSched xT
      have h2 := sweepAlignVec_sdNetworkFreeCap_le P g hloop r h kT alignSites x1
        (sweepPrecess3_normSq _ _ _ _ _ (hxSw T))
      have h3 := (openLawVecBondStep_sdNetworkFreeCap_ascent P hP g η r w h x2 kT hη hr hw hcfl
        (sweepAlignVec_normSq _ _ _ _ _ (sweepPrecess3_normSq _ _ _ _ _ (hxSw T)))
        (hsw_inv T).2).2.1
      change sdNetworkFreeCap P g r h xT kT ≤
        sdNetworkFreeCap P g r h x2 (openLawVecBondStep P η r w g x2 kT)
      linarith
    have hsy_step : ∀ T : ℕ,
        s2NetworkFreeCap P g r h (trSy T).1 (hxSy T) (trSy T).2 ≤
          s2NetworkFreeCap P g r h (trSy (T + 1)).1 (hxSy (T + 1)) (trSy (T + 1)).2 := by
      intro T
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h _ _ _ (hsy_inv T).2,
        s2NetworkFreeCap_eq_sdNetworkFreeCap P g r h _ _ _ (hsy_inv (T + 1)).2]
      set xT := (trSy T).1
      set kT := (trSy T).2
      set x1 := sweepPrecess3 g kT h precessSched xT
      set d : Fin n → ℝ := fun i => siteDeg g kT i + δ i
      set x2 := syncAlignVec g kT h d x1
      have h1 := sweepPrecess3_sdNetworkFreeCap_eq P g hloop r h kT precessSched xT
      have h2 := syncAlignVec_sdNetworkFreeCap_le P g r h kT (hsy_inv T).2 d
        (fun i => by dsimp only [d]; linarith [hδ i]) x1 (sweepPrecess3_normSq _ _ _ _ _ (hxSy T))
      have h3 := (openLawVecBondStep_sdNetworkFreeCap_ascent P hP g η r w h x2 kT hη hr hw hcfl
        (syncAlignVec_normSq _ _ _ _ _ (sweepPrecess3_normSq _ _ _ _ _ (hxSy T)))
        (hsy_inv T).2).2.1
      change sdNetworkFreeCap P g r h xT kT ≤
        sdNetworkFreeCap P g r h x2 (openLawVecBondStep P η r w g x2 kT)
      linarith
    have hsw_from0 : ∀ T : ℕ,
        s2NetworkFreeCap P g r h x₀ hx₀ k₀ ≤
          s2NetworkFreeCap P g r h (trSw T).1 (hxSw T) (trSw T).2 := by
      intro T
      induction T with
      | zero => exact le_rfl
      | succ T ih => exact le_trans ih (hsw_step T)
    have hsy_from0 : ∀ T : ℕ,
        s2NetworkFreeCap P g r h x₀ hx₀ k₀ ≤
          s2NetworkFreeCap P g r h (trSy T).1 (hxSy T) (trSy T).2 := by
      intro T
      induction T with
      | zero => exact le_rfl
      | succ T ih => exact le_trans ih (hsy_step T)
    exact ⟨fun φ => s2NetworkFreeCap_eqSpin_eq_networkFreeCap P g r φ k₀ hk₀,
      ⟨hxSw, fun T => ⟨(hsw_inv T).2, hsw_from0 T, hsw_step T⟩⟩,
      ⟨hxSy, fun T => ⟨(hsy_inv T).2, hsy_from0 T, hsy_step T⟩⟩⟩
  · refine ⟨?_, ?_⟩
    · intro P r γ dt m H hm hγ hdt hcross
      dsimp only
      set mEuler := m + dt • ((-γ) • cross3 m H)
      set mRod := rodriguesAboutField H (γ * dt * Real.sqrt (vecNormSq H)) m
      have heul : vecNormSq mEuler = 1 + (dt * γ) ^ 2 * vecNormSq (cross3 m H) := by
        dsimp only [mEuler]
        rw [vecNormSq_add_eq, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
          dot_cross3_left, mul_zero, mul_zero, vecNormSq_smul, vecNormSq_smul, hm]
        ring
      have hgt1 : 1 < vecNormSq mEuler := by
        rw [heul]
        have hpos1 : 0 < (dt * γ) ^ 2 := sq_pos_of_ne_zero (mul_ne_zero hdt hγ)
        have hpos2 : 0 < vecNormSq (cross3 m H) := vecNormSq_pos_of_ne_zero hcross
        nlinarith
      have hrod_unit : vecNormSq mRod = 1 := by
        dsimp only [mRod]; rw [rodriguesAboutField_normSq, hm]
      have hcap : s2NetworkFreeCap P singleSiteGraph r ![H] (fun _ => mRod)
          (fun _ => hrod_unit) Fin.elim0 =
          s2NetworkFreeCap P singleSiteGraph r ![H] (fun _ => m) (fun _ => hm) Fin.elim0 := by
        rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ (fun e => Fin.elim0 e),
          s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ (fun e => Fin.elim0 e)]
        unfold sdNetworkFreeCap
        simp only [Finset.univ_eq_empty, Finset.sum_empty, zero_add, sub_zero, Fin.sum_univ_one,
          Matrix.cons_val_zero, dotProduct_comm H mRod, dotProduct_comm H m]
        exact rodriguesAboutField_dot_field H _ m
      exact ⟨heul, hgt1, hrod_unit, hcap⟩
    · intro P r
      dsimp only
      set x0 : Fin 2 → Fin 3 → ℝ := ![eX3, ![3 / 5, 4 / 5, 0]]
      set k1 : Fin 1 → ℝ := ![1]
      set xSim : Fin 2 → Fin 3 → ℝ := fun i =>
        rodriguesAboutField (effField twoSiteOneBondGraph k1 (fun _ => 0) x0 i) (Real.pi / 2) (x0 i)
      set xSeq : Fin 2 → Fin 3 → ℝ :=
        sweepPrecess3 twoSiteOneBondGraph k1 (fun _ => 0) [(0, Real.pi / 2), (1, Real.pi / 2)] x0
      have hx0_1 : vecNormSq (![3 / 5, 4 / 5, 0] : Fin 3 → ℝ) = 1 := by
        simp [vecNormSq, dotProduct, Fin.sum_univ_three]; norm_num
      have hx0 : ∀ i : Fin 2, vecNormSq (x0 i) = 1 := by
        intro i; fin_cases i
        · exact eX3_normSq
        · exact hx0_1
      have hxSim : ∀ i : Fin 2, vecNormSq (xSim i) = 1 := fun i => by
        dsimp only [xSim]; rw [rodriguesAboutField_normSq, hx0 i]
      have hxSeq : ∀ i : Fin 2, vecNormSq (xSeq i) = 1 :=
        sweepPrecess3_normSq _ _ _ _ _ hx0
      have hk1_nn : ∀ e : Fin 1, 0 ≤ k1 e := fun e => by fin_cases e; norm_num [k1]
      have hloop2 : ∀ e : Fin 1, twoSiteOneBondGraph.src e ≠ twoSiteOneBondGraph.dst e := fun e => by
        fin_cases e; decide
      have hF0 : effField twoSiteOneBondGraph k1 (fun _ => 0) x0 0 = ![3 / 5, 4 / 5, 0] := by
        unfold effField siteField twoSiteOneBondGraph k1 x0
        rw [Fin.sum_univ_one]; simp
      have hF1 : effField twoSiteOneBondGraph k1 (fun _ => 0) x0 1 = eX3 := by
        unfold effField siteField twoSiteOneBondGraph k1 x0
        rw [Fin.sum_univ_one]; simp
      have hF0_ne : (![3 / 5, 4 / 5, 0] : Fin 3 → ℝ) ≠ 0 := by
        intro h; have := congrFun h 0; norm_num at this
      have hF1_ne : eX3 ≠ 0 := by
        intro h; have := congrFun h 0; norm_num [eX3] at this
      have hxSim0 : xSim 0 = ![9 / 25, 12 / 25, -(4 / 5)] := by
        dsimp only [xSim]
        rw [hF0]
        unfold rodriguesAboutField unitAxis3 rodrigues3
        simp only [hF0_ne, ↓reduceIte, hx0_1, Real.sqrt_one, div_one, one_smul,
          Real.cos_pi_div_two, Real.sin_pi_div_two, zero_smul, zero_add, sub_zero]
        have hdot : dotProduct (![3 / 5, 4 / 5, 0] : Fin 3 → ℝ) (x0 0) = 3 / 5 := by
          simp [dotProduct, x0, eX3, Fin.sum_univ_three]
        rw [hdot]
        funext a; match a with
        | 0 => simp [cross3, x0, eX3]; norm_num
        | 1 => simp [cross3, x0, eX3]; norm_num
        | 2 => simp [cross3, x0, eX3]
      have hxSim1 : xSim 1 = ![3 / 5, 0, 4 / 5] := by
        dsimp only [xSim]
        rw [hF1]
        unfold rodriguesAboutField unitAxis3 rodrigues3
        simp only [hF1_ne, ↓reduceIte, eX3_normSq, Real.sqrt_one, div_one, one_smul,
          Real.cos_pi_div_two, Real.sin_pi_div_two, zero_smul, zero_add, sub_zero]
        have hdot : dotProduct eX3 (x0 1) = 3 / 5 := by
          simp [dotProduct, x0, eX3, Fin.sum_univ_three]
        rw [hdot]
        funext a; match a with
        | 0 => simp [cross3, x0, eX3]
        | 1 => simp [cross3, x0, eX3]
        | 2 => simp [cross3, x0, eX3]
      have hdrop :
          s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) xSim hxSim k1 -
            s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) x0 hx0 k1 = -(128 / 125) := by
        rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ hk1_nn,
          s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ hk1_nn]
        unfold sdNetworkFreeCap twoSiteOneBondGraph k1
        simp only [Fin.sum_univ_one, Matrix.cons_val_zero, zero_dotProduct,
          Finset.sum_const_zero, add_zero, one_mul]
        have hdSim : dotProduct (xSim 0) (xSim 1) = -(53 / 125) := by
          rw [hxSim0, hxSim1]; simp [dotProduct, Fin.sum_univ_three]; norm_num
        have hd0 : dotProduct (x0 0) (x0 1) = 3 / 5 := by
          simp [dotProduct, x0, eX3, Fin.sum_univ_three]
        rw [hdSim, hd0]; ring
      have hseq_eq :
          s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) xSeq hxSeq k1 =
            s2NetworkFreeCap P twoSiteOneBondGraph r (fun _ => 0) x0 hx0 k1 := by
        rw [s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ hk1_nn,
          s2NetworkFreeCap_eq_sdNetworkFreeCap P _ _ _ _ _ _ hk1_nn]
        exact sweepPrecess3_sdNetworkFreeCap_eq P twoSiteOneBondGraph hloop2 r (fun _ => 0) k1
          [(0, Real.pi / 2), (1, Real.pi / 2)] x0
      exact ⟨hx0, hxSim, hxSeq, hdrop, by linarith, hseq_eq⟩

end HeadlineTheorems

/-! ## Section 3 — Registered `NodeMeta` Entries (1-to-1 with All 6 Public Theorems) -/

def node_llg_gilbert_equivalence_sphere_tangency_and_su2_lohe_mother_identity : NodeMeta :=
  { decl := ``llg_gilbert_equivalence_sphere_tangency_and_su2_lohe_mother_identity,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: deterministic finite-dimensional algebra on S^2 and S^{D-1} with nonnegative bonds k_e >= 0; proves exact Gilbert <-> Landau-Lifshitz equivalence, MotherPrimitive.tangentProj / -loheRHS / SpineSU2.su2Flow / SpineSU2.su2Energy rooting, independent sphere tangency, and S^{D-1} skew-generator lift; ZERO biological brain-spin claim"],
    title := "LLG GILBERT EQUIVALENCE, SPHERE TANGENCY & SU(2) LOHE MOTHER IDENTITY: proves exact equivalence between implicit Gilbert and explicit Landau-Lifshitz equations on S^2, identifies Gilbert damping identically with MotherPrimitive.tangentProj, -loheRHS, and network SpineSU2.su2Flow (with SpineSU2.su2Energy rooting), proves independent sphere tangency for precession and damping, and lifts to arbitrary S^{D-1} skew-symmetric generators specializing back to llgRHS via crossMat3 at D = 3",
    paper := "LivingLLGGyrotropicCoherence.lean; SpineSU2.lean; MotherPrimitive.lean" }

def node_gyrotropic_living_llg_free_capital_ascent_and_zero_precession_cost : NodeMeta :=
  { decl := ``gyrotropic_living_llg_free_capital_ascent_and_zero_precession_cost,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: deterministic continuous-time trajectories on any finite BondGraph n m with unit spins on S^2 (and field-orthogonal skew generators on S^{D-1}), strictly positive bonds k_e(t) > 0 at evaluation time t (nonnegative bonds down to 0 are covered in discrete Theorem 6), alpha >= 0, eta_e >= 0, r > 0, instantiated for BOTH smooth Bessel r0Profile (Spine.clr) and bistable rational gwwProfile (R_gww); with external fields h, zero precession cost applies to combined field-inclusive capital; noise and heterogeneous frequency detuning outside scope"],
    title := "GYROTROPIC LIVING LLG FREE-CAPITAL ASCENT & ZERO PRECESSION COST (BOTH R₀ AND BISTABLE R_gww): proves exact zero instantaneous field-inclusive capital cost of gyrotropic precession, exact nonnegative free-capital derivative dF/dt >= 0 on s2NetworkFreeCap (SpineSU2.su2Energy) and sdNetworkFreeCap for positive bonds k_e(t) > 0 under coupled LLG + living CLRProfile/Spine.clr plasticity (strictly exceeding frozen-bond LLG whenever any active bond is out of equilibrium), and lifts to general S^{D-1} field-orthogonal skew generators",
    paper := "LivingLLGGyrotropicCoherence.lean; JointCoherenceAscent.lean; ContinuousThoughtAndOscillatorRoutingLaws.lean" }

def node_llg_two_limit_obstructions_and_balanced_chiral_circulation_witness : NodeMeta :=
  { decl := ``llg_two_limit_obstructions_and_balanced_chiral_circulation_witness,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: deterministic single-spin global Rodrigues orbit and 2-spin 1-bond instantaneous first-derivative realization at s = 0 on S^2 (pure Rung 0, zero Rung-2 imports) for BOTH r0Profile (Spine.clr) and gwwProfile (R_gww); the balanced witness realizes coupled first derivatives at s = 0 rather than a neighborhood ODE solution, and does not claim global convergence from arbitrary chaotic initial states"],
    title := "LLG TWO-LIMIT OBSTRUCTIONS & BALANCED CHIRAL CIRCULATION WITNESS: proves (1) conservative-only limit (alpha = 0, eta = 0) admits a closed-form HasDerivAt-verified periodic Rodrigues orbit with constant alignment, dF/dt = 0 on s2NetworkFreeCap, and permanent non-locking, (2) overdamped-only limit (gamma = 0) has zero signed chiral circulation and matches alpha * SpineSU2.su2Flow, and (3) balanced Living LLG (gamma != 0, alpha > 0, eta > 0) realizes at s = 0 simultaneous instantaneous dF/dt > 0 (exceeding frozen LLG) and nonzero signed chiral circulation +gamma/4 (with (m x H) . v = -gamma ||m x H||^2) flipping sign under gamma -> -gamma",
    paper := "LivingLLGGyrotropicCoherence.lean; SpineSU2.lean; FiniteStepAlternatingCoherenceAscent.lean" }

def node_llg_so3_equivariance_mirror_chirality_and_od_conjugated_generator_equivariance : NodeMeta :=
  { decl := ``llg_so3_equivariance_mirror_chirality_and_od_conjugated_generator_equivariance,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: exact finite-dimensional orthogonal group O(3)/SO(3) and O(D) equivariance for LLG vector fields, chiral circulation, s2NetworkFreeCap (SpineSU2.su2Energy), sdNetworkFreeCap, and living vecProfileClr / Spine.clr"],
    title := "LLG SO(3) EQUIVARIANCE, MIRROR-CHIRALITY LAW & O(D) CONJUGATED-GENERATOR EQUIVARIANCE: proves Q(u x v) = det(Q)(Qu x Qv) and Q(llgRHS gamma alpha m H) = llgRHS (det(Q)*gamma) alpha (Qm) (QH) for all Q in O(3) (exact SO(3) equivariance; mirror flip gamma -> -gamma under improper reflections det Q = -1; exact O(3) invariance of damping, s2NetworkFreeCap, and Spine.clr / vecProfileClr), and proves full O(D) equivariance under conjugated skew generators Q * Omega * Q^T (with O(D) invariance of sdNetworkFreeCap, vecProfileClr, and Spine.clr) unifying 3D Hodge-star conjugation",
    paper := "LivingLLGGyrotropicCoherence.lean; SpineSU2.lean; Spine.lean" }

def node_living_llg_vs_frozen_magnet_stale_bond_trap_separation : NodeMeta :=
  { decl := ``living_llg_vs_frozen_magnet_stale_bond_trap_separation,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: explicit 4-spin 2-bond deterministic witness at supercritical r = 6 > 4 (h = ![6 e_x, -6 e_x, 6 e_x, 6 e_x], k0 = ![12, 1]) comparing frozen-bond LLG (eta = 0) against Living LLG (eta = 3, 2*eta = 6 <= r) for BOTH r0Profile (Spine.clr) and gwwProfile (R_gww) across any finite sequential precession schedule precessSched reused at each iteration with fixed alignment order [0, 1, 2, 3]; pure geometric dynamics without biological-brain claim"],
    title := "LIVING LLG VS FROZEN-MAGNET STALE-BOND TRAP SEPARATION (SUPERCRITICAL r = 6, BOTH R₀ & R_gww): proves on a 4-spin 2-bond graph where the aligned bond stays strictly alive (k_good(T) >= 1) that classical frozen-bond LLG (eta = 0, k_stale = 12) is permanently trapped at m0* = (1/4, sqrt(15)/4, 0) (exact equilibrium strictly exceeding (+e_x, -e_x) by +27/2 in frozen capital), while Living LLG (eta = 3) escapes for any reused finite precession schedule (alignment order [0, 1, 2, 3]), dissolves k_stale to 0 by T = 2, and locks onto (+e_x, -e_x) for all T >= 3 with monotone s2NetworkFreeCap ascent",
    paper := "LivingLLGGyrotropicCoherence.lean; FiniteStepAlternatingCoherenceAscent.lean; ContinuousThoughtAndOscillatorRoutingLaws.lean" }

def node_discrete_rodrigues_cayley_precession_and_alternating_llg_free_capital_ascent : NodeMeta :=
  { decl := ``discrete_rodrigues_cayley_precession_and_alternating_llg_free_capital_ascent,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: deterministic discrete-time updates on any loopless finite BondGraph n m from unit initial spins (vecNormSq (x0 i) = 1) and nonnegative initial bonds (0 <= k0 e) under 0 <= eta, 0 < r, 0 <= w_e, 2*w_e*eta <= r, 0 <= delta_i, with single-site arbitrary-D Cayley step requiring skew Omega and Omega *ᵥ effField = 0 and arbitrary-horizon alternating trajectories using 3D Rodrigues precession, instantiated for BOTH r0Profile (Spine.clr) and gwwProfile (R_gww), plus explicit counterexamples for naive Euler and simultaneous coupled precession; does not claim global optimality or empirical benchmarks"],
    title := "DISCRETE RODRIGUES/CAYLEY PRECESSION & ALTERNATING LIVING LLG FREE-CAPITAL ASCENT: proves single-site 3D Rodrigues and single-site arbitrary-D Cayley (Omega *ᵥ H = 0) preserve unit norm, per-step local-field alignment, and whole-network capital (while full sequential Rodrigues sweeps preserve unit norms and whole-network capital), proves arbitrary-horizon (∀ T) monotonic 3-stage alternating 3D Living LLG ascent (sweep and inertia-stabilized sync) for BOTH r0Profile and gwwProfile (matching FiniteStepAlternatingCoherenceAscent.networkFreeCap on equatorial S^1), and exports Euler norm-blowup and simultaneous-precession -128/125 drop counterexamples",
    paper := "LivingLLGGyrotropicCoherence.lean; FiniteStepAlternatingCoherenceAscent.lean; SpineSU2.lean" }

end

end Foundation.Rung0.LivingLLGGyrotropicCoherence

