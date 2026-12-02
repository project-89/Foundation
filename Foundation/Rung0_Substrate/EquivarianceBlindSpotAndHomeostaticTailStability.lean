/-
Rung 0 (substrate) — MAJORITY-FILTER INVERSION & BIJECTIVE EQUIVARIANCE BLIND SPOT VS.
GROUNDED / CROSS-SECTOR CONSENSUS ESCAPE, AND HOMEOSTATIC `h_bar` CASCADE TAIL VS.
STORED-FLOOR-DAMPED STABILITY, MEAN-BALANCED `g1_eff` INVARIANCE & COMMON-MODE-BLIND
`loheRHS` COMPETITIVE SETTLING
(Wave 18 formalization motivated by the Stage S3 `d434` forensic discoveries `M1`, `M2` Gate #30,
and `m2` / `D6.1`, together with the exact Stage S4 cures).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted objects reached directly by theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`majority_filter_inversion_and_bijective_equivariance_blind_spot`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part (c3)–(c4): exact global continuous-time
    `S³ ⊂ ℍ ≅ SU(2)` Lohe ODE `HasDerivAt (loheTwoTargetCurve ...) (loheRHS ... (-drive)) t`
    built directly from the sector precision functions, comparing: (i) on the `K = 3` blind-spot
    ensemble `blindSpotSectors3`, the ungrounded `singleSectorTau` drive (`-1/2 < 0` initial
    true-target velocity, limit `1/√5 < 1/√2`) against grounded `unifiedSectorTau` (`+1/6 > 0`,
    limit `3/√13 > 1/√2`); and (ii) on the `K = 4` non-colluding ensemble `consensusSectors4`, the
    uniform `singleSectorTau` `0`-velocity tie against verifier-free `consensusSectorTau`
    (`+1/4 > 0`, limit `4/√17 > 1/√2`)).
  - Theorem 2 (`homeostatic_cascade_tail_vs_damped_hbar_stability`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part (c4)–(c6): exact common-mode shift
    invariance of `loheRHS` and exact global continuous-time two-oscillator competition ODE
    `HasDerivAt (twoOscCompQuat ...) (loheRHS ... (-diagDriveQuat ...)) τ` on `S³ ⊂ ℍ` for
    arbitrary real drives `h₂ < h₁` (including negative lateral-inhibition drives `g₂ ≤ 0`),
    directly instantiated on linear `(h₁, h₂)`, mean-balanced quadratic `(g1_bal, g2_bal)`, AND
    proving exact trajectory coincidence with uncompensated `(uncompG1Eff, uncompG2Eff)` because
    `S³` `loheRHS` is provably common-mode blind).
- **Upstream `.mathematics` / `.rooted` geometric & structural scaffolds consumed:**
  `MotherPrimitive.motherEnergy` (flat-ambient bilinear `procrustesBondCoupling` polarization in
  `quatBondEnergy` and `twoOscMotherEnergy`), `BridgeLohe` (`loheRHS`, `loheRHS_eq_neg_tangentProj`),
  `SpineSU2` (`qI`), `ChiralStrategyAndGaugeComposition` (`procrustesBondCoupling`, `procrustesConn`,
  `colVec`, `embedRectToComplex`, `procrustes_gauge_transport_exact_optimality_and_noncommutativity`),
  and `TimeAsDepthAndAdaptiveSettling` (`diagDriveQuat`).

WHAT THIS MODULE PROVES (2 kernel-checked `NodeMeta` theorems; both genuinely `.rooted` onto
`Foundation.Rung0.loheRHS` and coupled directly to `MotherPrimitive.motherEnergy`; zero `sorry`,
zero custom axioms, zero existential witness erasure):

1. **Majority-Filter Inversion Phase Transition, Bijective Equivariance Blind Spot & Grounded /
   Consensus Lohe Escape (`majority_filter_inversion_and_bijective_equivariance_blind_spot`,
   `.rooted` via `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`):**
   - **(a) Exact Majority-Filter Inversion Phase Transition (`d434 M1`):**
     - Defines `maj3Prob p = p^3 + 3 p^2 (1 - p)`, `maj5Prob p = p^5 + 5 p^4 (1 - p) + 10 p^3 (1 - p)^2`,
       and general `(2k+1)`-draw majority `majOddProb k p = ∑_{j=k+1}^{2k+1} C(2k+1, j) p^j (1 - p)^(2k+1-j)`.
     - Proves exact identities `maj3Prob p - p = p (1 - p) (2 p - 1)`,
       `maj5Prob p - maj3Prob p = 3 p^2 (1 - p)^2 (2 p - 1)`, and for EVERY `k : ℕ`,
       `majOddProb (k + 1) p - majOddProb k p = C(2k+1, k) p^(k+1) (1 - p)^(k+1) (2 p - 1)`,
       exact antisymmetry `majOddProb k (1 - p) = 1 - majOddProb k p`, fixed point
       `majOddProb k (1 / 2) = 1 / 2`, and `HasDerivAt maj3Prob (6 p (1 - p)) p` with explicit
       repelling slope `HasDerivAt maj3Prob (3 / 2) (1 / 2)` (`3 / 2 > 1`).
     - Proves the sharp phase transition at `p = 1 / 2`:
       - Systematic misconception bias `p ∈ (1/2, 1)`: `p < maj3Prob p < maj5Prob p` and
         `majOddProb k p < majOddProb (k + 1) p` for all `k : ℕ` (more draws strictly amplify errors
         and strictly destroy true-target retention `1 - majOddProb (k + 1) p < 1 - majOddProb k p < 1 - p`),
         with exact evaluation at `d434`'s bias `p = 4 / 5`:
         `maj3Prob (4/5) = 112/125 > 4/5`, `1 - maj3Prob (4/5) = 13/125 < 1/5`,
         `maj5Prob (4/5) = 2944/3125 > 112/125`, `1 - maj5Prob (4/5) = 181/3125 < 13/125`.
       - Minority-noise regime `p ∈ (0, 1/2)`: `maj5Prob p < maj3Prob p < p` and
         `majOddProb (k + 1) p < majOddProb k p` for all `k : ℕ` (strict noise suppression).
   - **(b) Exact Algebraic Equivariance Blind Spot (`d434 M1` Deterministic-Bijective-Wrong Converse):**
     - Defines exact pairwise cross-transition determinism `obsDeterminism`, bijectivity
       `obsBijectivity`, product precision `obsSingleSectorTau = obsDeterminism * obsBijectivity`,
       AND `d434_body.py`'s pooled quartic precision
       `pooledSingleSectorTau f r = ((detOk + bijOk) / (detTot + bijTot)) ^ 4` on uniform `r`-pass
       observation tables `mapObsTable f r` of finite maps `f : Fin n → Fin n` (`n ≥ 1, r ≥ 2`).
     - Proves the exact characterization: `sectorDeterminism f r = 1` for EVERY deterministic map `f`,
       `0 < sectorBijectivity f r ≤ 1`, `0 < pooledSingleSectorTau f r ≤ 1`,
       **`singleSectorTau f r = 1 ↔ Function.Bijective f`**, AND
       **`pooledSingleSectorTau f r = 1 ↔ Function.Bijective f`** (directly entailing a strict drop
       `< 1` in both scores for every non-bijective map, plus `obsDeterminism obs < 1` for every
       non-deterministic table exhibiting any same-source conflict).
     - Proves universally that **EVERY bijection `π : Equiv.Perm (Fin n)`** (`n ≥ 2, r ≥ 2`) satisfies
       `sectorDeterminism π r = 1`, `sectorBijectivity π r = 1`, `singleSectorTau π r = 1`, and
       `pooledSingleSectorTau π r = 1`, EVEN when `π` is a complete derangement (`∀ x, π x ≠ σ x`)
       of the true world permutation `σ` (in Part (b3), `σ` and the derangement hypothesis are
       deliberately unused in the proof because `singleSectorTau` / `pooledSingleSectorTau` are
       `σ`-independent by construction — which IS the algebraic blind spot; `n ≥ 2` ensures the
       derangement hypothesis is non-vacuous, as witnessed by `wrongBijA4`, `wrongBijB4` on `Fin 4`).
     - Instantiates concrete named `Equiv.Perm (Fin 4)` witnesses `truePerm4`, `wrongBijA4`,
       `wrongBijB4` (`wrongBijA4 ≠ wrongBijB4`, both complete derangements of `truePerm4`, colliding
       at `x = 0 ↦ 2` while taking pairwise-distinct values on `x = 1, 2, 3`), proving
       `singleSectorTau = pooledSingleSectorTau = 1` on all three (`[1, 1, 1]` blind spot), total
       true-sector share `1/3 < 2/3` total wrong-sector share, exact `x = 0` outvoting on `ℝ⁴`
       (`⟨S_blind(0), e_true⟩ = 1 < 2 = ⟨S_blind(0), e_wrong⟩`, margin `-1 < 0`), and 3-way ties
       (`1 = 1 = 1`) on `x = 1, 2, 3`.
   - **(c) Grounded Escape, Cross-Sector Consensus Scope & Converses, and `Foundation.Rung0.loheRHS` /
     `MotherPrimitive.motherEnergy` ODE Rooting:**
     - **(c1) Grounded Anchor-Residual Escape (breaks `K = 3` `blindSpotSectors3`):** Defines
       `groundingFactor lam r = 1 / (1 + lam * r^2)` and `unifiedSectorTau = singleSectorTau * groundingFactor`;
       proves that whenever `lam > 0` and `0 ≤ res_true < res_A, res_B`, `unifiedSectorTau` strictly
       separates `truePerm4` above `wrongBijA4` and `wrongBijB4`, and restores strict positive
       true-target margin whenever `τ1 + τ2 < τ0` (instantiated at `lam = 2, res = (0, 1, 1)` giving
       `[1, 1/3, 1/3]`, `w_true = 1 > 2/3 = w_wrong`).
     - **(c2) Verifier-Free Cross-Sector Consensus (`K = 4` Plurality Rescue vs. Exact Failure Converses):**
       Defines `crossSectorConsensusFactor` and `consensusSectorTau` from pairwise agreement across `K`
       sectors:
       - On `consensusSectors4 = ![truePerm4, truePerm4, wrongBijA4, wrongBijB4]` (2 agreeing true
         sectors vs. 2 distinct wrong bijections), breaks the uniform `[1, 1, 1, 1]` `x = 0` tie
         (`2 = 2`) into `[1/3, 1/3, 1/12, 1/12]` (`4×` separation, readout `2/3 > 1/6`, margin `+1/2`).
       - **Honest Failure Converse 1 (`K = 3` lone true sector):** On `blindSpotSectors3`, this
         agreement-based `consensusSectorTau` evaluates to `[0, 1/8, 1/8]` and `x = 0` readout drops
         to `0 < 1/4` (annihilating the lone true sector, whereas grounded `unifiedSectorTau` rescues
         `blindSpotSectors3` in Part (c1)).
       - **Honest Failure Converse 2 (`K = 4` colluding wrong pair):** On
         `colludingSectors4 = ![truePerm4, truePerm4, wrongBijA4, wrongBijA4]`, this agreement-based
         `consensusSectorTau` ties at `[1/3, 1/3, 1/3, 1/3]` (`x = 0` readout `2/3 = 2/3`).
     - **(c3)–(c4) Global Continuous-Time `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`
       ODE Rooting on `S³ ⊂ ℍ`:** Constructs the exact global `S³` integral curve
       `loheTwoTargetCurve q_true q_wrong w_true w_wrong` starting at the unbiased midpoint
       `q_mid = (1/√2)(q_true + q_wrong)`, proving for ALL `t : ℝ` unit norm `‖q(t)‖ = 1`, exact
       independent Lohe ODE `HasDerivAt q (loheRHS (q t) (-D)) t`, exact initial alignment velocity
       `(w_true - w_wrong) / 2`, exact `MotherPrimitive.motherEnergy` (`quatBondEnergy`) derivative
       `-(w_true - w_wrong) / 2`, and exact `t → +∞` limit `w_true / √(w_true^2 + w_wrong^2)`.
       Instantiated directly from the precision definitions on matching ensemble pairs (`qBasis 1` vs `qBasis 2`):
       - **`K = 3` `blindSpotSectors3`:** uniform `singleSectorTau` drive `(1, 2)` yields velocity
         `-1/2 < 0`, energy rate `+1/2 > 0`, limit `1/√5 < 1/√2`, reversed by grounded
         `unifiedSectorTau` `(1, 2/3)` to velocity `+1/6 > 0`, energy rate `-1/6 < 0`, limit
         `3/√13 > 1/√2`;
       - **`K = 4` `consensusSectors4`:** uniform `singleSectorTau` drive `(2, 2)` yields velocity
         `0`, energy rate `0`, limit `1/√2`, broken by verifier-free `consensusSectorTau` `(2/3, 1/6)`
         to velocity `+1/4 > 0`, energy rate `-1/4 < 0`, limit `4/√17 > 1/√2`.

2. **Homeostatic `h_bar` Cascade Tail vs. Stored-Floor-Damped Stability, Mean-Balanced `g1_eff`
   Invariance & Common-Mode-Blind `loheRHS` Competitive Settling
   (`homeostatic_cascade_tail_vs_damped_hbar_stability`,
   `.rooted` via `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`):**
   - **(a) Exact `UnconditionalBgHbar` Hub Re-Recruitment Cascade & Pigeonhole Starvation
     (`d434 M2` Gate #30):**
     - Formalizes post-EMA upper-capped `uncondBgHbarStep`, `uncondBgHbarTraj`, `hubPhase1Margin`,
       and the exact Phase-1 miss recruitment counters `hubDupRecruitStep`, `hubReRecruitCount`,
       and `totalHubDupRecruits`.
     - Proves the unconditional lower bound `min hMax (bg_lo - (1 - alpha)^t * max 0 (bg_lo - h0)) ≤ hBar t`
       for every stream `∀ t, bg_lo ≤ bg t`, exact monotone constant-stream closed form
       `bg_c - (1 - alpha)^t * (bg_c - h0)`, and explicit closed-form finite threshold
       `cascadeExceedStep h0 h_hub bg_lo alpha : ℕ` (ZERO `∃`) after which `hBar t > h_hub`,
       `hubPhase1Margin h_hub (hBar t) < 0`, and `hubDupRecruitStep h_hub (hBar t) = 1` permanently.
     - Proves the exact Tight-Capacity Pigeonhole Starvation Law for `M = nHub + nRare`:
       `freeSlotsAfterHubs = nRare - kDup`, `tightRareStarved = min nRare kDup`, strict
       combinatorial impossibility `¬ Function.Injective f` for EVERY map
       `f : Fin nRare → Fin (freeSlotsAfterHubs (nHub + nRare) nHub kDup)` when `0 < kDup` and
       `0 < nRare`, and explicit seed `43428` instantiation (`M = 64, nHub = 16, nRare = 48, kDup = 7`
       → `23` hub slots → `41` free slots → exact `7` starved rares vs `0` at `kDup = 0`).
   - **(b) Stored-Floor-Damped `h_bar` Stability Law (Hard-Capped & Kernel-Verified `C¹`-Smooth
     Barrier Stage `S4` Cures):**
     - Formalizes BOTH hard-capped `dampedSafeBgHbarTraj` (`hCap = min hMax (hFloor - deltaSafe)`)
       AND globally `C¹`-smooth (piecewise `C^∞`) Michaelis-Menten headroom-damped
       `smoothDampedBgHbarTraj` (no hard upper `min` clamp), kernel-proving global `C¹`
       regularity in `bg` (`∀ x : ℝ, HasDerivAt (fun bg => smoothDampedBgHbarStep hBar alpha bg hCap)
       (smoothDampedBgHbarDeriv hBar alpha x hCap) x`, `Continuous (smoothDampedBgHbarDeriv ...)`,
       and matching join derivative `smoothDampedBgHbarDeriv hBar alpha hBar hCap = alpha`).
     - Proves unconditionally for ALL `t : ℕ` and ALL arbitrary background streams `bg : ℕ → ℝ`:
       1. **Formally coupled zero hub re-recruitment & zero rare starvation:**
          `dampedSafeBgHbarTraj ... t ≤ hCap` (so `hubPhase1Margin ≥ deltaSafe > 0`) and
          `smoothDampedBgHbarTraj ... t < hCap` (so `hubPhase1Margin > deltaSafe > 0` and
          `0 < hubPhase1Margin`), which formally implies for EVERY hub bank `h_hubs : Fin nHub → ℝ`
          with `∀ i, hFloor ≤ h_hubs i` and EVERY horizon `T : ℕ`:
          `hubReRecruitCount h_hubs (traj t) = 0`, `totalHubDupRecruits h_hubs traj T = 0`, and
          `tightRareStarved (nHub + nRare) nHub nRare (totalHubDupRecruits h_hubs traj T) = 0`.
       2. **Lower-floor invariance:** For BOTH updates, for every `hMin : ℝ`,
          `(∀ t, hMin ≤ bg t) → ∀ t, min h0 hMin ≤ traj t` (preserving novelty rejection against
          bounded-below streams).
       3. **Monotone novel-cue separation preservation:** For any constant novel-cue drive
          `h0 < bg_novel < hCap`, BOTH trajectories ascend monotonically toward `bg_novel` while
          staying `≤ bg_novel < hCap` and satisfy `Tendsto ... atTop (nhds bg_novel)` (with exact
          geometric contraction bound for the `C¹`-smooth barrier update).
   - **(c) Mean-Balanced `g1_eff` Invariance & Common-Mode-Blind `loheRHS` Settling (`d434 m2` / `D6.1`):**
     - Formalizes `effWinningDrive`, `effRivalDrive`, `balancedBgEnergy`, `balancedRegEnergy`,
       `balancedG1Eff`, `balancedG2Eff`, `uncompG1Eff`, and `uncompG2Eff`.
     - Proves exact `g1_eff` invariance `balancedG1Eff ... h1 h2' - balancedG1Eff ... h1 h2 = 0`
       (with explicit nonnegative `(2 + n_bg)`-register realization summing to `E_tot`) vs. exact
       uncompensated drift `-(beta / M) * (h2'^2 - h2^2)` (instantiated at `d434`'s
       `mu = 3/5, beta = 14, M = 64`).
     - Directly couples into **`Foundation.Rung0.loheRHS`** and **`MotherPrimitive.motherEnergy`**:
       - Proves exact common-mode shift invariance of `loheRHS` under `s ↦ s - c • 1`;
       - Proves for **arbitrary real drives `h₂ < h₁`** (NO positivity restriction on `h₂`, so
         negative lateral-inhibition drives `balancedG2Eff ≤ 0` are covered universally!) that
         `twoOscCompQuat p₀ h₁ h₂` solves `HasDerivAt ... (loheRHS ... (-diagDriveQuat ...)) τ` on
         `S³ ⊂ ℍ`, with separation velocity scaling linearly in `Δ = h₁ - h₂ > 0`, exact
         `twoOscMotherEnergy` dissipation `-Δ^2 * p₁ * p₂ = -‖loheRHS‖^2 < 0`, and exact settling
         horizon `twoOscSettleTime Δ ε`;
       - For `0 ≤ h₂' < h₂ < h₁` (explicitly including `d434 D6.1`'s zero-rival control `h₂' = 0`),
         directly instantiates `twoOscCompQuat` / `HasDerivAt ... (loheRHS ...)` on linear
         `(h₁, h₂), (h₁, h₂')` AND mean-balanced quadratic effective drives `(g1_h, g2_h), (g1_e, g2_e)`
         (with `g1_e = g1_h` and strict gap-monotonic settling
         `twoOscSettleTime (g1_e - g2_e) ε < twoOscSettleTime (g1_h - g2_h) ε`), AND explicitly
         proves **exact common-mode blindness of `S³` `loheRHS`**:
         `uncompG1Eff - uncompG2Eff = g1_bal - g2_bal` and
         `twoOscCompQuat (1/2) uncompG1Eff uncompG2Eff τ = twoOscCompQuat (1/2) g1_bal g2_bal τ`
         for all `τ : ℝ` — establishing that `d434 D6.1`'s `g1_eff`-drift confound provably cannot
         affect relative `loheRHS` competition on `S³` and lives strictly in absolute-drive
         amplitude dynamics.

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical laws motivated by the
  Stage S3 `d434` forensic discoveries (`M1`, `M2`, `m2`) and Stage S4 design cures. No formal
  equivalence between these Lean definitions and any Python script or empirical benchmark is proved here.
- **Theorem 1 scope:**
  - Part (a) analyzes i.i.d. Bernoulli draw majority probabilities `majOddProb k p` (empirical `d434`
    transition filtering additionally requires `min_pair_support ≥ 2` and finite-sample group sizes).
  - Part (b) formalizes exact pairwise determinism/bijectivity ratios (`singleSectorTau = D * B` AND
    `d434_body.py`'s pooled quartic `pooledSingleSectorTau = ((detOk + bijOk)/(detTot + bijTot))^4`)
    without empirical-Bayes Beta shrinkage or floor clamping (`prior_strength`, `min_tau`). In
    Part (b3), `σ` and `(∀ x, π x ≠ σ x)` are deliberately unused in the proof because `τ` is
    `σ`-independent by construction (which is the algebraic blind spot itself). On
    `blindSpotSectors3`, `wrongBijA4` and `wrongBijB4` collide at `x = 0 ↦ 2` (outvoting `1 < 2`)
    and take pairwise-distinct values on `x = 1, 2, 3` (3-way `1 = 1 = 1` ties).
  - Part (c2) explicitly proves BOTH the `K = 4` non-colluding plurality rescue (`consensusSectors4`:
    uniform `0`-velocity tie `2 = 2` → consensus `+1/4` velocity `2/3 > 1/6`) AND its exact failure
    converses: this agreement-based `consensusSectorTau` cannot rescue the lone-true-sector
    ensemble `blindSpotSectors3` (`[0, 1/8, 1/8]`, readout `0 < 1/4`) and ties `[1/3, 1/3, 1/3, 1/3]`
    on colluding wrong pairs (`colludingSectors4`), whereas grounded `unifiedSectorTau` rescues
    `blindSpotSectors3` in Part (c1). (No impossibility theorem across all conceivable verifier-free
    scoring rules is claimed here.)
  - Part (c3)–(c4) analyzes the exact constant-drive `S³ ⊂ ℍ` Lohe gradient flow between two
    orthogonal unit targets starting at the unbiased midpoint `q_mid` (coupled multi-site stochastic
    oscillator ensembles are outside Part (c3)–(c4)).
- **Theorem 2 scope:**
  - Part (a) analyzes deterministic scalar EMA dynamics `uncondBgHbarTraj` applying `min hMax`
    post-EMA (without a built-in `h_bar_min` clamp, matching `d434_body.py`'s pre-EMA
    `[h_bar_min, h_bar_max]` target clamp identically whenever `h0 ≤ hMax` and
    `bg t ∈ [h_bar_min, hMax]`), paired with deterministic Phase-1 miss recruitment counters and
    register-count pigeonhole starvation (stochastic seed variation across RNG streams is outside
    Part (a)).
  - Part (b) proves unconditional upper-safety, formally coupled `totalHubDupRecruits = 0 →
    tightRareStarved = 0`, exact lower-floor invariance
    `(∀ t, hMin ≤ bg t) → ∀ t, min h0 hMin ≤ traj t` for both hard-capped `dampedSafeBgHbarTraj`
    and `smoothDampedBgHbarTraj`, AND kernel-verified global `C¹` differentiability of
    `bg ↦ smoothDampedBgHbarStep hBar alpha bg hCap` for every `hBar < hCap` (`HasDerivAt`
    everywhere with continuous derivative `smoothDampedBgHbarDeriv`, value `alpha` at `bg = hBar`;
    piecewise `C^∞` with second-derivative jump `-2*alpha/(hCap - hBar)` at `bg = hBar` holds by
    construction and is not kernel-checked), assuming a valid stored-hub floor `hFloor` and
    bounded-below background streams `bg t ≥ hMin` for novelty preservation (online estimation of
    `hFloor` from noisy memory keys is outside Part (b)).
  - Part (c) proves exact `g1_eff` invariance for squared-activation mean balancing and directly
    couples linear, mean-balanced quadratic, and uncompensated quadratic two-competitor drives into
    continuous-time `S³ ⊂ ℍ` `loheRHS` competition. Crucially, the `S³` `loheRHS` projection cannot
    see common-mode shifts: mean-balancing is a common-mode shift, so balanced and uncompensated
    drives produce identical `S³` `loheRHS` trajectories (proved explicitly in Part (c6)). Thus
    Part (c) certifies `Δg1_eff = 0`, gap-monotone `loheRHS` settling, and that `d434 D6.1`'s
    `g1_eff`-drift confound provably cannot enter relative `loheRHS` competition; any dynamical
    benefit of mean-balancing can only live in absolute-drive (Stuart–Landau amplitude) dynamics,
    which Part (c) does not model.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.EquivarianceBlindSpotAndHomeostaticTailStability

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.TimeAsDepthAndAdaptiveSettling
open Filter Finset Matrix
open scoped BigOperators Matrix RealInnerProductSpace Quaternion Topology

/-! ============================================================================
    SECTION 0 — SHARED QUATERNION & `MotherPrimitive` CORE DEFINITIONS & HELPERS
    ============================================================================ -/

section SharedHelpers

/-- Coordinate vector `Fin 4 → ℝ` of a quaternion `q : ℍ`. -/
def quatCoords (q : ℍ) : Fin 4 → ℝ :=
  ![q.re, q.imI, q.imJ, q.imK]

/-- Orthonormal quaternion basis `qBasis 0 = 1`, `qBasis 1 = i`, `qBasis 2 = j`, `qBasis 3 = k`. -/
def qBasis : Fin 4 → ℍ
  | ⟨0, _⟩ => ⟨1, 0, 0, 0⟩
  | ⟨1, _⟩ => ⟨0, 1, 0, 0⟩
  | ⟨2, _⟩ => ⟨0, 0, 1, 0⟩
  | ⟨3, _⟩ => ⟨0, 0, 0, 1⟩

/-- Standard Euclidean basis vector `e_y : Fin 4 → ℝ`. -/
def stdBasis4 (y : Fin 4) : Fin 4 → ℝ :=
  fun i => if i = y then 1 else 0

/-- Flat-ambient `MotherPrimitive.motherEnergy` bond energy between two quaternions `q, p : ℍ`,
equal to `-⟪q, p⟫` identically via `procrustesBondCoupling` and identity connection `procrustesConn 1`. -/
noncomputable def quatBondEnergy (q p : ℍ) : ℝ :=
  motherEnergy (Spine.Kr procrustesBondCoupling)
    (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
    ![embedRectToComplex (colVec (quatCoords q)), embedRectToComplex (colVec (quatCoords p))]

/-- Flat-ambient `MotherPrimitive.motherEnergy` quadratic competition energy for two diagonal drives
`(s₁, s₂)` on `S³ ⊂ ℍ`, equal to `-(1/2) * (s₁ * q.re^2 + s₂ * q.imI^2)` identically. -/
noncomputable def twoOscMotherEnergy (s₁ s₂ : ℝ) (q : ℍ) : ℝ :=
  (1 / 2 : ℝ) * motherEnergy (Spine.Kr procrustesBondCoupling)
    (procrustesConn (N := 1) (Matrix.diagonal ![s₁, s₂, 0, 0]))
    ![embedRectToComplex (colVec (quatCoords q)), embedRectToComplex (colVec (quatCoords q))]

private lemma trace_colVec_eq_dot_local {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Mᵀ * (colVec v * (colVec u)ᵀ)) = dotProduct v (M *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun b _ => by ring

private lemma motherEnergy_colVec_eq_local {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M)
        ![embedRectToComplex (colVec v), embedRectToComplex (colVec u)]
      = -dotProduct v (M *ᵥ u) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (colVec u) (colVec v)).1 M
  rw [hm.2, trace_colVec_eq_dot_local]

private lemma dotProduct_quatCoords_eq_inner (q p : ℍ) :
    dotProduct (quatCoords q) (quatCoords p) = inner ℝ q p := by
  simp [quatCoords, dotProduct, Fin.sum_univ_four, Quaternion.inner_def]

private lemma quatBondEnergy_eq_neg_inner (q p : ℍ) :
    quatBondEnergy q p = -inner ℝ q p := by
  unfold quatBondEnergy
  rw [motherEnergy_colVec_eq_local (quatCoords p) (quatCoords q) 1, Matrix.one_mulVec,
    dotProduct_quatCoords_eq_inner]

private lemma twoOscMotherEnergy_eq (s₁ s₂ : ℝ) (q : ℍ) :
    twoOscMotherEnergy s₁ s₂ q = -(1 / 2 : ℝ) * (s₁ * q.re ^ 2 + s₂ * q.imI ^ 2) := by
  unfold twoOscMotherEnergy
  rw [motherEnergy_colVec_eq_local (quatCoords q) (quatCoords q) (Matrix.diagonal ![s₁, s₂, 0, 0])]
  simp [quatCoords, dotProduct, Matrix.mulVec_diagonal, Fin.sum_univ_four]
  ring

private lemma norm_qBasis (i : Fin 4) : ‖qBasis i‖ = 1 := by
  have hsq : ‖qBasis i‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
    fin_cases i <;> simp [qBasis]
  nlinarith [norm_nonneg (qBasis i)]

private lemma inner_qBasis (i j : Fin 4) :
    inner ℝ (qBasis i) (qBasis j) = if i = j then 1 else 0 := by
  rw [Quaternion.inner_def]
  fin_cases i <;> fin_cases j <;> simp [qBasis]

private lemma loheRHS_neg_drive {q d : ℍ} (hq : ‖q‖ = 1) :
    loheRHS q (-d) = d - (inner ℝ d q) • q := by
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
  rw [loheRHS_eq_neg_tangentProj hqq]
  unfold tangentProj
  rw [inner_neg_left, neg_smul, sub_neg_eq_add, neg_add, neg_neg, ← sub_eq_add_neg]

end SharedHelpers

/-! ============================================================================
    SECTION 1 — THEOREM 1: MAJORITY-FILTER INVERSION PHASE TRANSITION, BIJECTIVE
    EQUIVARIANCE BLIND SPOT & GROUNDED / CONSENSUS LOHE ESCAPE
    ============================================================================ -/

section EquivarianceBlindSpot

/-! ### Part (a) Definitions — Exact Majority-Filter Polynomials -/

/-- Exact 3-draw i.i.d. majority probability `p^3 + 3 p^2 (1 - p)`. -/
def maj3Prob (p : ℝ) : ℝ :=
  p ^ 3 + 3 * p ^ 2 * (1 - p)

/-- Exact 5-draw i.i.d. majority probability `p^5 + 5 p^4 (1 - p) + 10 p^3 (1 - p)^2`. -/
def maj5Prob (p : ℝ) : ℝ :=
  p ^ 5 + 5 * p ^ 4 * (1 - p) + 10 * p ^ 3 * (1 - p) ^ 2

/-- Single binomial term `C(n, j) p^j (1 - p)^(n - j)`. -/
def binomTerm (n j : ℕ) (p : ℝ) : ℝ :=
  (Nat.choose n j : ℝ) * p ^ j * (1 - p) ^ (n - j)

/-- General `(2k + 1)`-draw i.i.d. majority probability
`∑_{j = k + 1}^{2k + 1} C(2k + 1, j) p^j (1 - p)^(2k + 1 - j)`. -/
def majOddProb (k : ℕ) (p : ℝ) : ℝ :=
  ∑ j ∈ Finset.Icc (k + 1) (2 * k + 1), binomTerm (2 * k + 1) j p

/-! ### Part (b) Definitions — Pairwise Cross-Transition Equivariance Precision -/

/-- Total distinct ordered same-source observation pairs in a finite transition table `obs`. -/
def detTot {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ} (obs : ι → Fin n × Fin n) : ℕ :=
  ((Finset.univ ×ˢ Finset.univ).filter fun p : ι × ι =>
    p.1 ≠ p.2 ∧ (obs p.1).1 = (obs p.2).1).card

/-- Agreeing distinct ordered same-source observation pairs in `obs`. -/
def detOk {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ} (obs : ι → Fin n × Fin n) : ℕ :=
  ((Finset.univ ×ˢ Finset.univ).filter fun p : ι × ι =>
    p.1 ≠ p.2 ∧ (obs p.1).1 = (obs p.2).1 ∧ (obs p.1).2 = (obs p.2).2).card

/-- Total distinct ordered same-destination observation pairs in `obs`. -/
def bijTot {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ} (obs : ι → Fin n × Fin n) : ℕ :=
  ((Finset.univ ×ˢ Finset.univ).filter fun p : ι × ι =>
    p.1 ≠ p.2 ∧ (obs p.1).2 = (obs p.2).2).card

/-- Agreeing distinct ordered same-destination observation pairs in `obs`. -/
def bijOk {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ} (obs : ι → Fin n × Fin n) : ℕ :=
  ((Finset.univ ×ˢ Finset.univ).filter fun p : ι × ι =>
    p.1 ≠ p.2 ∧ (obs p.1).2 = (obs p.2).2 ∧ (obs p.1).1 = (obs p.2).1).card

/-- Pairwise single-sector functional determinism `D(obs) = detOk / detTot`. -/
noncomputable def obsDeterminism {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ}
    (obs : ι → Fin n × Fin n) : ℝ :=
  (detOk obs : ℝ) / (detTot obs : ℝ)

/-- Pairwise single-sector bijectivity/injectivity `B(obs) = bijOk / bijTot`. -/
noncomputable def obsBijectivity {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ}
    (obs : ι → Fin n × Fin n) : ℝ :=
  (bijOk obs : ℝ) / (bijTot obs : ℝ)

/-- Single-sector verifier-free algebraic equivariance precision `τ(obs) = D(obs) * B(obs)`. -/
noncomputable def obsSingleSectorTau {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ}
    (obs : ι → Fin n × Fin n) : ℝ :=
  obsDeterminism obs * obsBijectivity obs

/-- Pooled single-sector algebraic consistency score `(detOk + bijOk) / (detTot + bijTot)`
(matching `d434_body.py`'s `raw_alg`). -/
noncomputable def obsPooledAlgScore {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ}
    (obs : ι → Fin n × Fin n) : ℝ :=
  ((detOk obs + bijOk obs : ℕ) : ℝ) / ((detTot obs + bijTot obs : ℕ) : ℝ)

/-- Uniform `r`-pass observation table generated by a deterministic finite map `f : Fin n → Fin n`. -/
def mapObsTable {n : ℕ} (f : Fin n → Fin n) (r : ℕ) : Fin n × Fin r → Fin n × Fin n :=
  fun p => (p.1, f p.1)

/-- Single-sector determinism of a deterministic finite map `f : Fin n → Fin n` over `r` passes. -/
noncomputable def sectorDeterminism {n : ℕ} (f : Fin n → Fin n) (r : ℕ) : ℝ :=
  obsDeterminism (mapObsTable f r)

/-- Single-sector bijectivity of a deterministic finite map `f : Fin n → Fin n` over `r` passes. -/
noncomputable def sectorBijectivity {n : ℕ} (f : Fin n → Fin n) (r : ℕ) : ℝ :=
  obsBijectivity (mapObsTable f r)

/-- Single-sector verifier-free equivariance precision `D * B` of `f : Fin n → Fin n` over `r` passes. -/
noncomputable def singleSectorTau {n : ℕ} (f : Fin n → Fin n) (r : ℕ) : ℝ :=
  obsSingleSectorTau (mapObsTable f r)

/-- Quartic pooled single-sector equivariance precision `((detOk + bijOk) / (detTot + bijTot)) ^ 4`
(matching `d434_body.py`'s `power = 4` unshrunk estimator). -/
noncomputable def pooledSingleSectorTau {n : ℕ} (f : Fin n → Fin n) (r : ℕ) : ℝ :=
  (obsPooledAlgScore (mapObsTable f r)) ^ 4

/-- Concrete `Fin 4` true world permutation: 4-cycle `0 ↦ 1, 1 ↦ 2, 2 ↦ 3, 3 ↦ 0`. -/
def truePerm4 : Equiv.Perm (Fin 4) :=
  { toFun := fun x => x + 1
    invFun := fun x => x - 1
    left_inv := fun x => by simp
    right_inv := fun x => by simp }

/-- Concrete `Fin 4` wrong bijection A: `0 ↦ 2, 1 ↦ 3, 2 ↦ 0, 3 ↦ 1` (complete derangement of
`truePerm4`). -/
def wrongBijA4 : Equiv.Perm (Fin 4) :=
  { toFun := fun x => x + 2
    invFun := fun x => x + 2
    left_inv := fun x => by fin_cases x <;> decide
    right_inv := fun x => by fin_cases x <;> decide }

/-- Concrete `Fin 4` wrong bijection B: `0 ↦ 2, 1 ↦ 0, 2 ↦ 1, 3 ↦ 3` (distinct from `wrongBijA4`,
complete derangement of `truePerm4`, colliding with `wrongBijA4` at `x = 0 ↦ 2`). -/
def wrongBijB4 : Equiv.Perm (Fin 4) :=
  { toFun := fun
      | ⟨0, _⟩ => ⟨2, by decide⟩
      | ⟨1, _⟩ => ⟨0, by decide⟩
      | ⟨2, _⟩ => ⟨1, by decide⟩
      | ⟨3, _⟩ => ⟨3, by decide⟩
    invFun := fun
      | ⟨0, _⟩ => ⟨1, by decide⟩
      | ⟨1, _⟩ => ⟨2, by decide⟩
      | ⟨2, _⟩ => ⟨0, by decide⟩
      | ⟨3, _⟩ => ⟨3, by decide⟩
    left_inv := fun x => by fin_cases x <;> decide
    right_inv := fun x => by fin_cases x <;> decide }

/-- Precision-weighted multi-sector readout vector on `ℝ⁴` for `K` permutation sectors at source `x`. -/
def multiSectorSuperpos4 {K : ℕ} (πs : Fin K → Equiv.Perm (Fin 4)) (τ : Fin K → ℝ)
    (x : Fin 4) : Fin 4 → ℝ :=
  fun i => ∑ s : Fin K, τ s * stdBasis4 (πs s x) i

/-- The 3-sector blind-spot ensemble `![truePerm4, wrongBijA4, wrongBijB4]`. -/
def blindSpotSectors3 : Fin 3 → Equiv.Perm (Fin 4) :=
  ![truePerm4, wrongBijA4, wrongBijB4]

/-! ### Part (c) Definitions — Grounded Anchor Precision, Cross-Sector Consensus & Exact `S³` Lohe ODE -/

/-- Smooth rational anchor-residual grounding factor `g(λ, r) = 1 / (1 + λ r^2) ∈ (0, 1]`. -/
noncomputable def groundingFactor (lam res : ℝ) : ℝ :=
  1 / (1 + lam * res ^ 2)

/-- Unified sector precision `τ_uni = τ_single * g(λ, r)` combining algebraic equivariance with
grounded anchor-residual coherence. -/
noncomputable def unifiedSectorTau {n : ℕ} (f : Fin n → Fin n) (r_obs : ℕ)
    (lam res : ℝ) : ℝ :=
  singleSectorTau f r_obs * groundingFactor lam res

/-- Pairwise cross-sector agreement count for sector `s` against all distinct sectors `s' ≠ s`
across all `x : Fin n`. -/
def crossSectorAgreementCount {K n : ℕ} (πs : Fin K → Equiv.Perm (Fin n)) (s : Fin K) : ℕ :=
  ((Finset.univ ×ˢ Finset.univ).filter fun p : Fin K × Fin n =>
    p.1 ≠ s ∧ πs p.1 p.2 = πs s p.2).card

/-- Verifier-free cross-sector consensus factor: mean pairwise agreement rate with other sectors. -/
noncomputable def crossSectorConsensusFactor {K n : ℕ} (πs : Fin K → Equiv.Perm (Fin n))
    (s : Fin K) : ℝ :=
  (crossSectorAgreementCount πs s : ℝ) / (((K - 1) * n : ℕ) : ℝ)

/-- Verifier-free consensus-unified sector precision `τ_cons = τ_single * consensusFactor`. -/
noncomputable def consensusSectorTau {K n : ℕ} (πs : Fin K → Equiv.Perm (Fin n))
    (r_obs : ℕ) (s : Fin K) : ℝ :=
  singleSectorTau (πs s) r_obs * crossSectorConsensusFactor πs s

/-- 4-sector consensus ensemble `![truePerm4, truePerm4, wrongBijA4, wrongBijB4]` (two agreeing
true sectors vs. two distinct wrong bijections). -/
def consensusSectors4 : Fin 4 → Equiv.Perm (Fin 4) :=
  ![truePerm4, truePerm4, wrongBijA4, wrongBijB4]

/-- 4-sector colluding-wrong ensemble `![truePerm4, truePerm4, wrongBijA4, wrongBijA4]` (two
agreeing true sectors vs. two identical colluding wrong bijections — exact symmetry converse for
verifier-free cross-sector consensus). -/
def colludingSectors4 : Fin 4 → Equiv.Perm (Fin 4) :=
  ![truePerm4, truePerm4, wrongBijA4, wrongBijA4]

/-- Denominator `((1 + c₀)/2) exp(R t) + ((1 - c₀)/2) exp(-R t)` of the exact constant-drive
`S³ ⊂ ℍ` Lohe integral curve. -/
noncomputable def loheDenom (c₀ R t : ℝ) : ℝ :=
  ((1 + c₀) / 2) * Real.exp (R * t) + ((1 - c₀) / 2) * Real.exp (-(R * t))

/-- Exact parallel-to-drive coordinate of the constant-drive `S³ ⊂ ℍ` Lohe integral curve. -/
noncomputable def loheUCoeff (c₀ R t : ℝ) : ℝ :=
  (((1 + c₀) / 2) * Real.exp (R * t) - ((1 - c₀) / 2) * Real.exp (-(R * t))) / loheDenom c₀ R t

/-- Exact orthogonal-to-drive coordinate of the constant-drive `S³ ⊂ ℍ` Lohe integral curve. -/
noncomputable def loheVCoeff (c₀ s₀ R t : ℝ) : ℝ :=
  s₀ / loheDenom c₀ R t

/-- Exact global continuous-time `S³ ⊂ ℍ` solution of `q̇ = loheRHS q (-(R • u))` starting at
`c₀ • u + s₀ • v` (`‖u‖ = ‖v‖ = 1, ⟪u, v⟫ = 0, c₀^2 + s₀^2 = 1`). -/
noncomputable def constDriveLoheCurve (u v : ℍ) (c₀ s₀ R t : ℝ) : ℍ :=
  loheUCoeff c₀ R t • u + loheVCoeff c₀ s₀ R t • v

/-- Symmetric unbiased midpoint `(1/√2) q_true + (1/√2) q_wrong` on `S³ ⊂ ℍ`. -/
noncomputable def unbiasedMidQuat (q_true q_wrong : ℍ) : ℍ :=
  (1 / Real.sqrt 2) • q_true + (1 / Real.sqrt 2) • q_wrong

/-- Two-target linear superposition drive `w_true • q_true + w_wrong • q_wrong` on `ℍ`. -/
noncomputable def twoTargetDrive (q_true q_wrong : ℍ) (w_true w_wrong : ℝ) : ℍ :=
  w_true • q_true + w_wrong • q_wrong

/-- Exact global continuous-time `S³ ⊂ ℍ` Lohe ODE curve driven by `twoTargetDrive q_true q_wrong w_true w_wrong`
starting from the unbiased midpoint `unbiasedMidQuat q_true q_wrong`. -/
noncomputable def loheTwoTargetCurve (q_true q_wrong : ℍ) (w_true w_wrong t : ℝ) : ℍ :=
  let R := Real.sqrt (w_true ^ 2 + w_wrong ^ 2)
  let u := (w_true / R) • q_true + (w_wrong / R) • q_wrong
  let v := (w_wrong / R) • q_true - (w_true / R) • q_wrong
  let c₀ := (w_true + w_wrong) / (Real.sqrt 2 * R)
  let s₀ := (w_wrong - w_true) / (Real.sqrt 2 * R)
  constDriveLoheCurve u v c₀ s₀ R t

/-! ### Private Lemmas for Theorem 1 -/

private lemma maj3Prob_sub_self (p : ℝ) :
    maj3Prob p - p = p * (1 - p) * (2 * p - 1) := by
  unfold maj3Prob; ring

private lemma maj5Prob_sub_maj3Prob (p : ℝ) :
    maj5Prob p - maj3Prob p = 3 * p ^ 2 * (1 - p) ^ 2 * (2 * p - 1) := by
  unfold maj5Prob maj3Prob; ring

private lemma maj3Prob_hasDerivAt (p : ℝ) :
    HasDerivAt maj3Prob (6 * p * (1 - p)) p := by
  unfold maj3Prob
  have h1 : HasDerivAt (fun x : ℝ => x ^ 3) (3 * p ^ 2) p := by
    simpa using (hasDerivAt_pow 3 p)
  have h2 : HasDerivAt (fun x : ℝ => 3 * x ^ 2 * (1 - x))
      (3 * (2 * p) * (1 - p) + 3 * p ^ 2 * (-1)) p := by
    have ha : HasDerivAt (fun x : ℝ => 3 * x ^ 2) (3 * (2 * p)) p := by
      simpa [mul_assoc] using (hasDerivAt_pow 2 p).const_mul (3 : ℝ)
    have hb : HasDerivAt (fun x : ℝ => 1 - x) (-1) p := by
      have hsub := (hasDerivAt_const p (1 : ℝ)).sub (hasDerivAt_id p)
      simpa [Pi.sub_def] using hsub
    exact ha.mul hb
  convert h1.add h2 using 1
  ring

private lemma majOddProb_zero (p : ℝ) : majOddProb 0 p = p := by
  unfold majOddProb binomTerm
  simp

private lemma majOddProb_one (p : ℝ) : majOddProb 1 p = maj3Prob p := by
  unfold majOddProb binomTerm maj3Prob
  rw [show Finset.Icc (1 + 1) (2 * 1 + 1) = ({2, 3} : Finset ℕ) by decide]
  rw [Finset.sum_pair (by decide : (2 : ℕ) ≠ 3)]
  norm_num [Nat.choose]
  ring

private lemma majOddProb_two (p : ℝ) : majOddProb 2 p = maj5Prob p := by
  unfold majOddProb binomTerm maj5Prob
  rw [show Finset.Icc (2 + 1) (2 * 2 + 1) = ({3, 4, 5} : Finset ℕ) by decide]
  rw [Finset.sum_insert (by decide), Finset.sum_pair (by decide : (4 : ℕ) ≠ 5)]
  norm_num [Nat.choose]
  ring

private lemma binomTerm_two_step (n j : ℕ) (hj : 2 ≤ j) (hj_le : j ≤ n + 2) (p : ℝ) :
    binomTerm (n + 2) j p =
      (1 - p) ^ 2 * (if j ≤ n then binomTerm n j p else 0) +
      2 * p * (1 - p) * (if j - 1 ≤ n then binomTerm n (j - 1) p else 0) +
      p ^ 2 * binomTerm n (j - 2) p := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hj
  have h1 : Nat.choose (n + 2) (2 + m) =
      Nat.choose n (2 + m) + 2 * Nat.choose n (1 + m) + Nat.choose n m := by
    have ha : Nat.choose (n + 2) (2 + m) = Nat.choose (n + 1) (1 + m) + Nat.choose (n + 1) (2 + m) := by
      simpa [Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using Nat.choose_succ_succ (n + 1) (1 + m)
    have hb : Nat.choose (n + 1) (1 + m) = Nat.choose n m + Nat.choose n (1 + m) := by
      simpa [Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using Nat.choose_succ_succ n m
    have hc : Nat.choose (n + 1) (2 + m) = Nat.choose n (1 + m) + Nat.choose n (2 + m) := by
      simpa [Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using Nat.choose_succ_succ n (1 + m)
    omega
  have hsub2 : 2 + m - 2 = m := by omega
  have hsub1 : 2 + m - 1 = 1 + m := by omega
  rw [hsub2, hsub1]
  unfold binomTerm
  rw [h1]
  push_cast
  have hpow_m : n + 2 - (2 + m) = n - m := by omega
  have hp2 : p ^ (2 + m) = p ^ 2 * p ^ m := by rw [pow_add]
  have hp1 : p ^ (2 + m) = p * p ^ (1 + m) := by
    rw [show 2 + m = 1 + (1 + m) by omega, pow_add, pow_one]
  split_ifs with hA hB
  · have hqA : n + 2 - (2 + m) = (n - (2 + m)) + 2 := by omega
    have hqB : n + 2 - (2 + m) = (n - (1 + m)) + 1 := by omega
    have eA : (1 - p) ^ (n + 2 - (2 + m)) = (1 - p) ^ 2 * (1 - p) ^ (n - (2 + m)) := by
      rw [hqA, pow_add]; ring
    have eB : (1 - p) ^ (n + 2 - (2 + m)) = (1 - p) * (1 - p) ^ (n - (1 + m)) := by
      rw [hqB, pow_add, pow_one]; ring
    rw [add_mul, add_mul, add_mul, add_mul]
    rw [eA]
    have t2 : 2 * (Nat.choose n (1 + m) : ℝ) * p ^ (2 + m) * (1 - p) ^ (n + 2 - (2 + m))
        = 2 * p * (1 - p) * ((Nat.choose n (1 + m) : ℝ) * p ^ (1 + m) * (1 - p) ^ (n - (1 + m))) := by
      rw [hp1, eB]; ring
    have t3 : (Nat.choose n m : ℝ) * p ^ (2 + m) * (1 - p) ^ (n + 2 - (2 + m))
        = p ^ 2 * ((Nat.choose n m : ℝ) * p ^ m * (1 - p) ^ (n - m)) := by
      rw [hp2, hpow_m]; ring
    rw [← eA, t2, t3, eA]
    ring
  · exfalso; omega
  · have hcA : Nat.choose n (2 + m) = 0 := Nat.choose_eq_zero_of_lt (by omega)
    have hqB : n + 2 - (2 + m) = (n - (1 + m)) + 1 := by omega
    have eB : (1 - p) ^ (n + 2 - (2 + m)) = (1 - p) * (1 - p) ^ (n - (1 + m)) := by
      rw [hqB, pow_add, pow_one]; ring
    rw [hcA]; simp only [Nat.cast_zero, zero_add, mul_zero]
    rw [add_mul, add_mul]
    have t2 : 2 * (Nat.choose n (1 + m) : ℝ) * p ^ (2 + m) * (1 - p) ^ (n + 2 - (2 + m))
        = 2 * p * (1 - p) * ((Nat.choose n (1 + m) : ℝ) * p ^ (1 + m) * (1 - p) ^ (n - (1 + m))) := by
      rw [hp1, eB]; ring
    have t3 : (Nat.choose n m : ℝ) * p ^ (2 + m) * (1 - p) ^ (n + 2 - (2 + m))
        = p ^ 2 * ((Nat.choose n m : ℝ) * p ^ m * (1 - p) ^ (n - m)) := by
      rw [hp2, hpow_m]; ring
    rw [t2, t3]
  · have hcA : Nat.choose n (2 + m) = 0 := Nat.choose_eq_zero_of_lt (by omega)
    have hcB : Nat.choose n (1 + m) = 0 := Nat.choose_eq_zero_of_lt (by omega)
    rw [hcA, hcB]; simp only [Nat.cast_zero, mul_zero, add_zero, zero_add]
    rw [hp2, hpow_m]; ring

private lemma majOddProb_step (k : ℕ) (p : ℝ) :
    majOddProb (k + 1) p - majOddProb k p =
      (Nat.choose (2 * k + 1) k : ℝ) * p ^ (k + 1) * (1 - p) ^ (k + 1) * (2 * p - 1) := by
  have h2k3 : 2 * (k + 1) + 1 = (2 * k + 1) + 2 := by omega
  have hsum_step : majOddProb (k + 1) p =
      (1 - p) ^ 2 * (∑ j ∈ Finset.Icc (k + 2) (2 * k + 3),
        if j ≤ 2 * k + 1 then binomTerm (2 * k + 1) j p else 0) +
      2 * p * (1 - p) * (∑ j ∈ Finset.Icc (k + 2) (2 * k + 3),
        if j - 1 ≤ 2 * k + 1 then binomTerm (2 * k + 1) (j - 1) p else 0) +
      p ^ 2 * (∑ j ∈ Finset.Icc (k + 2) (2 * k + 3), binomTerm (2 * k + 1) (j - 2) p) := by
    unfold majOddProb
    rw [h2k3]
    have hrew : ∀ j ∈ Finset.Icc (k + 1 + 1) ((2 * k + 1) + 2),
        binomTerm ((2 * k + 1) + 2) j p =
          (1 - p) ^ 2 * (if j ≤ 2 * k + 1 then binomTerm (2 * k + 1) j p else 0) +
          2 * p * (1 - p) * (if j - 1 ≤ 2 * k + 1 then binomTerm (2 * k + 1) (j - 1) p else 0) +
          p ^ 2 * binomTerm (2 * k + 1) (j - 2) p := by
      intro j hj
      rw [Finset.mem_Icc] at hj
      exact binomTerm_two_step (2 * k + 1) j (by omega) (by omega) p
    rw [Finset.sum_congr rfl hrew, Finset.sum_add_distrib, Finset.sum_add_distrib,
      ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum]
  have hS1 : (∑ j ∈ Finset.Icc (k + 2) (2 * k + 3),
      if j ≤ 2 * k + 1 then binomTerm (2 * k + 1) j p else 0)
      = majOddProb k p - binomTerm (2 * k + 1) (k + 1) p := by
    rw [← Finset.sum_filter]
    have hf : (Finset.Icc (k + 2) (2 * k + 3)).filter (fun j => j ≤ 2 * k + 1)
        = Finset.Icc (k + 2) (2 * k + 1) := by
      ext j; simp only [Finset.mem_filter, Finset.mem_Icc]; omega
    rw [hf]
    unfold majOddProb
    have hsplit : Finset.Icc (k + 1) (2 * k + 1) =
        insert (k + 1) (Finset.Icc (k + 2) (2 * k + 1)) := by
      ext j; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
    have hnotmem : k + 1 ∉ Finset.Icc (k + 2) (2 * k + 1) := by simp
    rw [hsplit, Finset.sum_insert hnotmem]
    ring
  have hS2 : (∑ j ∈ Finset.Icc (k + 2) (2 * k + 3),
      if j - 1 ≤ 2 * k + 1 then binomTerm (2 * k + 1) (j - 1) p else 0)
      = majOddProb k p := by
    rw [← Finset.sum_filter]
    have hf : (Finset.Icc (k + 2) (2 * k + 3)).filter (fun j => j - 1 ≤ 2 * k + 1)
        = Finset.Icc (k + 2) (2 * k + 2) := by
      ext j; simp only [Finset.mem_filter, Finset.mem_Icc]; omega
    rw [hf]
    unfold majOddProb
    refine Finset.sum_bij (fun j _ => j - 1) ?_ ?_ ?_ ?_
    · intro j hj; simp only [Finset.mem_Icc] at hj ⊢; omega
    · intro a ha b hb hab; simp only [Finset.mem_Icc] at ha hb; omega
    · intro i hi
      refine ⟨i + 1, ?_, by omega⟩
      simp only [Finset.mem_Icc] at hi ⊢; omega
    · intro j _; rfl
  have hS3 : (∑ j ∈ Finset.Icc (k + 2) (2 * k + 3), binomTerm (2 * k + 1) (j - 2) p)
      = majOddProb k p + binomTerm (2 * k + 1) k p := by
    have hbij : (∑ j ∈ Finset.Icc (k + 2) (2 * k + 3), binomTerm (2 * k + 1) (j - 2) p)
        = ∑ i ∈ Finset.Icc k (2 * k + 1), binomTerm (2 * k + 1) i p := by
      refine Finset.sum_bij (fun j _ => j - 2) ?_ ?_ ?_ ?_
      · intro j hj; simp only [Finset.mem_Icc] at hj ⊢; omega
      · intro a ha b hb hab; simp only [Finset.mem_Icc] at ha hb; omega
      · intro i hi
        refine ⟨i + 2, ?_, by omega⟩
        simp only [Finset.mem_Icc] at hi ⊢; omega
      · intro j _; rfl
    rw [hbij]
    unfold majOddProb
    have hsplit : Finset.Icc k (2 * k + 1) =
        insert k (Finset.Icc (k + 1) (2 * k + 1)) := by
      ext j; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
    have hnotmem : k ∉ Finset.Icc (k + 1) (2 * k + 1) := by simp
    rw [hsplit, Finset.sum_insert hnotmem]
    ring
  rw [hsum_step, hS1, hS2, hS3]
  have hsym : Nat.choose (2 * k + 1) (k + 1) = Nat.choose (2 * k + 1) k := by
    have h := Nat.choose_symm (show k ≤ 2 * k + 1 by omega)
    rw [show 2 * k + 1 - k = k + 1 by omega] at h
    exact h
  unfold binomTerm
  rw [hsym, show 2 * k + 1 - (k + 1) = k by omega, show 2 * k + 1 - k = k + 1 by omega]
  ring

private lemma majOddProb_symm (k : ℕ) (p : ℝ) :
    majOddProb k (1 - p) = 1 - majOddProb k p := by
  have htot : ∑ j ∈ Finset.range (2 * k + 2), binomTerm (2 * k + 1) j p = 1 := by
    have h := add_pow p (1 - p) (2 * k + 1)
    have hlhs : (p + (1 - p)) ^ (2 * k + 1) = 1 := by ring_nf
    rw [hlhs] at h
    rw [show 2 * k + 2 = (2 * k + 1) + 1 by omega, h]
    refine Finset.sum_congr rfl fun j _ => ?_
    unfold binomTerm; ring
  have hsplit : Finset.range (2 * k + 2) =
      Finset.Icc 0 k ∪ Finset.Icc (k + 1) (2 * k + 1) := by
    ext j; simp only [Finset.mem_range, Finset.mem_union, Finset.mem_Icc]; omega
  have hdisj : Disjoint (Finset.Icc 0 k) (Finset.Icc (k + 1) (2 * k + 1)) := by
    rw [Finset.disjoint_left]
    intro j h1 h2
    simp only [Finset.mem_Icc] at h1 h2
    omega
  rw [hsplit, Finset.sum_union hdisj] at htot
  have hlow : ∑ j ∈ Finset.Icc 0 k, binomTerm (2 * k + 1) j p = majOddProb k (1 - p) := by
    unfold majOddProb
    refine Finset.sum_bij (fun j _ => 2 * k + 1 - j) ?_ ?_ ?_ ?_
    · intro j hj; simp only [Finset.mem_Icc] at hj ⊢; omega
    · intro a ha b hb hab; simp only [Finset.mem_Icc] at ha hb; omega
    · intro i hi
      refine ⟨2 * k + 1 - i, ?_, by simp only [Finset.mem_Icc] at hi; omega⟩
      simp only [Finset.mem_Icc] at hi ⊢; omega
    · intro j hj
      simp only [Finset.mem_Icc] at hj
      unfold binomTerm
      rw [Nat.choose_symm (show j ≤ 2 * k + 1 by omega),
        show 2 * k + 1 - (2 * k + 1 - j) = j by omega,
        show 1 - (1 - p) = p by ring]
      ring
  change (∑ j ∈ Finset.Icc 0 k, binomTerm (2 * k + 1) j p) + majOddProb k p = 1 at htot
  rw [hlow] at htot
  linarith

private lemma majOddProb_half (k : ℕ) : majOddProb k (1 / 2) = 1 / 2 := by
  have h := majOddProb_symm k (1 / 2)
  have hhalf : (1 : ℝ) - 1 / 2 = 1 / 2 := by norm_num
  rw [hhalf] at h
  linarith

private lemma mapObsTable_detOk_eq_detTot {n : ℕ} (f : Fin n → Fin n) (r : ℕ) :
    detOk (mapObsTable f r) = detTot (mapObsTable f r) := by
  unfold detOk detTot
  congr 1
  ext ⟨⟨x₁, k₁⟩, ⟨x₂, k₂⟩⟩
  simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and, mapObsTable]
  constructor
  · rintro ⟨hne, hx, _⟩; exact ⟨hne, hx⟩
  · rintro ⟨hne, hx⟩; exact ⟨hne, hx, congrArg f hx⟩

private lemma mapObsTable_detTot_eq {n : ℕ} (f : Fin n → Fin n) (r : ℕ) :
    detTot (mapObsTable f r) = n * (r * (r - 1)) := by
  unfold detTot
  let S := (Finset.univ ×ˢ Finset.univ).filter fun p : (Fin n × Fin r) × (Fin n × Fin r) =>
    p.1 ≠ p.2 ∧ (mapObsTable f r p.1).1 = (mapObsTable f r p.2).1
  let T := (Finset.univ : Finset (Fin n)) ×ˢ
    ((Finset.univ ×ˢ Finset.univ).filter fun q : Fin r × Fin r => q.1 ≠ q.2)
  have hcard_bij : S.card = T.card := by
    refine Finset.card_bij (fun p _ => (p.1.1, (p.1.2, p.2.2))) ?_ ?_ ?_
    · intro ⟨⟨x₁, k₁⟩, ⟨x₂, k₂⟩⟩ hp
      simp only [S, Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and,
        mapObsTable] at hp
      obtain ⟨hne, hx⟩ := hp
      have hk : k₁ ≠ k₂ := by
        intro heq; apply hne; ext
        · exact congrArg Fin.val hx
        · exact congrArg Fin.val heq
      simp only [T, Finset.mem_product, Finset.mem_univ, true_and, Finset.mem_filter]
      exact hk
    · intro ⟨⟨x₁, k₁⟩, ⟨x₂, k₂⟩⟩ hp ⟨⟨y₁, l₁⟩, ⟨y₂, l₂⟩⟩ hq heq
      simp only [S, Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and,
        mapObsTable] at hp hq
      simp only [Prod.mk.injEq] at heq
      obtain ⟨hx1, hk1, hk2⟩ := heq
      subst hx1; subst hk1; subst hk2
      rw [← hp.2, ← hq.2]
    · intro ⟨x, ⟨k₁, k₂⟩⟩ ht
      simp only [T, Finset.mem_product, Finset.mem_univ, true_and, Finset.mem_filter] at ht
      refine ⟨((x, k₁), (x, k₂)), ?_, rfl⟩
      simp only [S, Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and,
        mapObsTable]
      refine ⟨?_, trivial⟩
      intro heq
      exact ht (congrArg Prod.snd heq)
  change S.card = n * (r * (r - 1))
  rw [hcard_bij]
  simp only [T, Finset.card_product, Finset.card_univ, Fintype.card_fin]
  congr 1
  have hdiag : ((Finset.univ ×ˢ Finset.univ).filter fun q : Fin r × Fin r => q.1 = q.2).card
      + ((Finset.univ ×ˢ Finset.univ).filter fun q : Fin r × Fin r => q.1 ≠ q.2).card
      = r * r := by
    have h := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ ×ˢ Finset.univ : Finset (Fin r × Fin r))) (p := fun q => q.1 = q.2)
    simpa [Finset.card_product, Finset.card_univ, Fintype.card_fin, ne_eq] using h
  have heq_card : ((Finset.univ ×ˢ Finset.univ).filter fun q : Fin r × Fin r => q.1 = q.2).card = r := by
    have hbij : ((Finset.univ ×ˢ Finset.univ).filter fun q : Fin r × Fin r => q.1 = q.2).card =
        (Finset.univ : Finset (Fin r)).card := by
      refine Finset.card_bij (fun q _ => q.1) ?_ ?_ ?_
      · intro q _; exact Finset.mem_univ _
      · intro a ha b hb hab
        simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and] at ha hb
        ext
        · exact congrArg Fin.val hab
        · rw [← ha, ← hb]; exact congrArg Fin.val hab
      · intro x _
        exact ⟨(x, x), by simp, rfl⟩
    rw [hbij, Finset.card_univ, Fintype.card_fin]
  rw [heq_card] at hdiag
  cases r with
  | zero => simp
  | succ m =>
    have hmul : (m + 1) * (m + 1) = (m + 1) * m + (m + 1) := by ring
    rw [hmul] at hdiag
    simp only [Nat.add_sub_cancel]
    omega

private lemma mapObsTable_bijOk_eq_detOk {n : ℕ} (f : Fin n → Fin n) (r : ℕ) :
    bijOk (mapObsTable f r) = detOk (mapObsTable f r) := by
  unfold bijOk detOk
  congr 1
  ext ⟨⟨x₁, k₁⟩, ⟨x₂, k₂⟩⟩
  simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and, mapObsTable]
  tauto

private lemma mapObsTable_bijOk_le_bijTot {n : ℕ} (f : Fin n → Fin n) (r : ℕ) :
    bijOk (mapObsTable f r) ≤ bijTot (mapObsTable f r) := by
  unfold bijOk bijTot
  refine Finset.card_le_card ?_
  intro p hp
  simp only [Finset.mem_filter] at hp ⊢
  exact ⟨hp.1, hp.2.1, hp.2.2.1⟩

private lemma mapObsTable_bijOk_eq_bijTot_iff {n : ℕ} (f : Fin n → Fin n) {r : ℕ} (hr : 1 ≤ r) :
    bijOk (mapObsTable f r) = bijTot (mapObsTable f r) ↔ Function.Bijective f := by
  rw [Finite.injective_iff_bijective.symm]
  constructor
  · intro hcard x₁ x₂ hf
    by_contra hne
    have hlt : bijOk (mapObsTable f r) < bijTot (mapObsTable f r) := by
      unfold bijOk bijTot
      refine Finset.card_lt_card ?_
      rw [Finset.ssubset_iff_subset_ne]
      refine ⟨fun p hp => by simp only [Finset.mem_filter] at hp ⊢; exact ⟨hp.1, hp.2.1, hp.2.2.1⟩, ?_⟩
      intro heq
      let k0 : Fin r := ⟨0, by omega⟩
      have hmem : ((x₁, k0), (x₂, k0)) ∈
          ((Finset.univ ×ˢ Finset.univ).filter fun p : (Fin n × Fin r) × (Fin n × Fin r) =>
            p.1 ≠ p.2 ∧ (mapObsTable f r p.1).2 = (mapObsTable f r p.2).2) := by
        simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and, mapObsTable]
        exact ⟨fun h => hne (congrArg Prod.fst h), hf⟩
      rw [← heq] at hmem
      simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and, mapObsTable] at hmem
      exact hne hmem.2.2
    omega
  · intro hinj
    unfold bijOk bijTot
    congr 1
    ext ⟨⟨x₁, k₁⟩, ⟨x₂, k₂⟩⟩
    simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and, mapObsTable]
    constructor
    · rintro ⟨hne, hf, _⟩; exact ⟨hne, hf⟩
    · rintro ⟨hne, hf⟩; exact ⟨hne, hf, hinj hf⟩

private lemma obsDeterminism_lt_one_of_conflict {ι : Type*} [Fintype ι] [DecidableEq ι] {n : ℕ}
    (obs : ι → Fin n × Fin n) {i j : ι}
    (hsrc : (obs i).1 = (obs j).1) (hdst : (obs i).2 ≠ (obs j).2) :
    obsDeterminism obs < 1 := by
  have hij : i ≠ j := fun h => hdst (by rw [h])
  have hlt : detOk obs < detTot obs := by
    unfold detOk detTot
    refine Finset.card_lt_card ?_
    rw [Finset.ssubset_iff_subset_ne]
    refine ⟨fun p hp => by simp only [Finset.mem_filter] at hp ⊢; exact ⟨hp.1, hp.2.1, hp.2.2.1⟩, ?_⟩
    intro heq
    have hmem : (i, j) ∈ (Finset.univ ×ˢ Finset.univ).filter (fun p : ι × ι =>
        p.1 ≠ p.2 ∧ (obs p.1).1 = (obs p.2).1) := by
      simp [hij, hsrc]
    rw [← heq] at hmem
    simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and] at hmem
    exact hdst hmem.2.2
  have hpos : (0 : ℝ) < (detTot obs : ℝ) := Nat.cast_pos.mpr (Nat.lt_of_le_of_lt (Nat.zero_le _) hlt)
  unfold obsDeterminism
  rw [div_lt_one hpos]
  exact Nat.cast_lt.mpr hlt

private lemma singleSectorTau_char {n : ℕ} (f : Fin n → Fin n) {r : ℕ} (hn : 1 ≤ n) (hr : 2 ≤ r) :
    sectorDeterminism f r = 1 ∧
    0 < sectorBijectivity f r ∧
    sectorBijectivity f r ≤ 1 ∧
    singleSectorTau f r = sectorBijectivity f r ∧
    (singleSectorTau f r = 1 ↔ Function.Bijective f) ∧
    (pooledSingleSectorTau f r = 1 ↔ Function.Bijective f) ∧
    0 < pooledSingleSectorTau f r ∧
    pooledSingleSectorTau f r ≤ 1 := by
  have hdet_tot : detTot (mapObsTable f r) = n * (r * (r - 1)) := mapObsTable_detTot_eq f r
  have hdet_pos_nat : 0 < detTot (mapObsTable f r) := by
    rw [hdet_tot]
    exact Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))
  have hdet_ok : detOk (mapObsTable f r) = detTot (mapObsTable f r) := mapObsTable_detOk_eq_detTot f r
  have hD : sectorDeterminism f r = 1 := by
    unfold sectorDeterminism obsDeterminism
    rw [hdet_ok]
    exact div_self (Nat.cast_ne_zero.mpr hdet_pos_nat.ne')
  have hbij_ok : bijOk (mapObsTable f r) = detTot (mapObsTable f r) := by
    rw [mapObsTable_bijOk_eq_detOk, hdet_ok]
  have hbij_le : bijOk (mapObsTable f r) ≤ bijTot (mapObsTable f r) := mapObsTable_bijOk_le_bijTot f r
  have hbij_tot_pos : 0 < bijTot (mapObsTable f r) := lt_of_lt_of_le (by omega) hbij_le
  have hB_pos : 0 < sectorBijectivity f r := by
    unfold sectorBijectivity obsBijectivity
    exact div_pos (Nat.cast_pos.mpr (by omega)) (Nat.cast_pos.mpr hbij_tot_pos)
  have hB_le : sectorBijectivity f r ≤ 1 := by
    unfold sectorBijectivity obsBijectivity
    rw [div_le_one (Nat.cast_pos.mpr hbij_tot_pos)]
    exact Nat.cast_le.mpr hbij_le
  have htau : singleSectorTau f r = sectorBijectivity f r := by
    unfold singleSectorTau obsSingleSectorTau
    change sectorDeterminism f r * sectorBijectivity f r = sectorBijectivity f r
    rw [hD, one_mul]
  have hiff : singleSectorTau f r = 1 ↔ Function.Bijective f := by
    rw [htau]
    unfold sectorBijectivity obsBijectivity
    rw [div_eq_one_iff_eq (Nat.cast_ne_zero.mpr hbij_tot_pos.ne'), Nat.cast_inj]
    exact mapObsTable_bijOk_eq_bijTot_iff f (by omega)
  have hpool_iff : pooledSingleSectorTau f r = 1 ↔ Function.Bijective f := by
    unfold pooledSingleSectorTau obsPooledAlgScore
    set q : ℝ := ((detOk (mapObsTable f r) + bijOk (mapObsTable f r) : ℕ) : ℝ) /
      ((detTot (mapObsTable f r) + bijTot (mapObsTable f r) : ℕ) : ℝ)
    have hden_pos_nat : 0 < detTot (mapObsTable f r) + bijTot (mapObsTable f r) := by omega
    have hnum_pos_nat : 0 < detOk (mapObsTable f r) + bijOk (mapObsTable f r) := by omega
    have hnum_le_den : detOk (mapObsTable f r) + bijOk (mapObsTable f r) ≤
        detTot (mapObsTable f r) + bijTot (mapObsTable f r) := by omega
    have hq_pos : 0 < q :=
      div_pos (Nat.cast_pos.mpr hnum_pos_nat) (Nat.cast_pos.mpr hden_pos_nat)
    have hq_le : q ≤ 1 := by
      rw [div_le_one (Nat.cast_pos.mpr hden_pos_nat)]
      exact Nat.cast_le.mpr hnum_le_den
    have hpow_iff : q ^ 4 = 1 ↔ q = 1 := by
      constructor
      · intro h4
        rcases lt_or_eq_of_le hq_le with hlt | heq
        · exfalso
          have hlt4 : q ^ 4 < 1 := pow_lt_one₀ (le_of_lt hq_pos) hlt (by norm_num)
          linarith
        · exact heq
      · intro h1; rw [h1]; norm_num
    rw [hpow_iff]
    change ((detOk (mapObsTable f r) + bijOk (mapObsTable f r) : ℕ) : ℝ) /
      ((detTot (mapObsTable f r) + bijTot (mapObsTable f r) : ℕ) : ℝ) = 1 ↔ Function.Bijective f
    rw [div_eq_one_iff_eq (Nat.cast_ne_zero.mpr hden_pos_nat.ne'), Nat.cast_inj]
    rw [← mapObsTable_bijOk_eq_bijTot_iff (r := r) f (by omega)]
    omega
  have hpool_pos : 0 < pooledSingleSectorTau f r := by
    unfold pooledSingleSectorTau obsPooledAlgScore
    have hden_pos_nat : 0 < detTot (mapObsTable f r) + bijTot (mapObsTable f r) := by omega
    have hnum_pos_nat : 0 < detOk (mapObsTable f r) + bijOk (mapObsTable f r) := by omega
    exact pow_pos (div_pos (Nat.cast_pos.mpr hnum_pos_nat) (Nat.cast_pos.mpr hden_pos_nat)) 4
  have hpool_le : pooledSingleSectorTau f r ≤ 1 := by
    unfold pooledSingleSectorTau obsPooledAlgScore
    have hden_pos_nat : 0 < detTot (mapObsTable f r) + bijTot (mapObsTable f r) := by omega
    have hnum_le_den : detOk (mapObsTable f r) + bijOk (mapObsTable f r) ≤
        detTot (mapObsTable f r) + bijTot (mapObsTable f r) := by omega
    have hq_nn : 0 ≤ ((detOk (mapObsTable f r) + bijOk (mapObsTable f r) : ℕ) : ℝ) /
        ((detTot (mapObsTable f r) + bijTot (mapObsTable f r) : ℕ) : ℝ) := by positivity
    have hq_le : ((detOk (mapObsTable f r) + bijOk (mapObsTable f r) : ℕ) : ℝ) /
        ((detTot (mapObsTable f r) + bijTot (mapObsTable f r) : ℕ) : ℝ) ≤ 1 := by
      rw [div_le_one (Nat.cast_pos.mpr hden_pos_nat)]
      exact Nat.cast_le.mpr hnum_le_den
    exact pow_le_one₀ hq_nn hq_le
  exact ⟨hD, hB_pos, hB_le, htau, hiff, hpool_iff, hpool_pos, hpool_le⟩

private lemma loheDenom_pos {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    0 < loheDenom c₀ R t := by
  have hc_lo : -1 ≤ c₀ := by nlinarith
  have hc_hi : c₀ ≤ 1 := by nlinarith
  unfold loheDenom
  have ha : 0 ≤ (1 + c₀) / 2 := by linarith
  have hb : 0 ≤ (1 - c₀) / 2 := by linarith
  have he1 : 0 < Real.exp (R * t) := Real.exp_pos _
  have he2 : 0 < Real.exp (-(R * t)) := Real.exp_pos _
  rcases lt_or_eq_of_le ha with ha_pos | ha_zero
  · linarith [mul_pos ha_pos he1, mul_nonneg hb (le_of_lt he2)]
  · have hb_pos : 0 < (1 - c₀) / 2 := by linarith
    linarith [mul_nonneg ha (le_of_lt he1), mul_pos hb_pos he2]

private lemma loheCoeff_sq_sum {c₀ s₀ : ℝ} (hcs : c₀ ^ 2 + s₀ ^ 2 = 1) (R t : ℝ) :
    (loheUCoeff c₀ R t) ^ 2 + (loheVCoeff c₀ s₀ R t) ^ 2 = 1 := by
  have hden_pos : 0 < loheDenom c₀ R t := loheDenom_pos (by nlinarith [sq_nonneg s₀]) R t
  have hden_ne : loheDenom c₀ R t ≠ 0 := hden_pos.ne'
  unfold loheUCoeff loheVCoeff
  rw [div_pow, div_pow, ← add_div, div_eq_one_iff_eq (pow_ne_zero 2 hden_ne)]
  unfold loheDenom
  have hexp : Real.exp (R * t) * Real.exp (-(R * t)) = 1 := by
    rw [← Real.exp_add]; simp
  rw [show s₀ ^ 2 = 1 - c₀ ^ 2 by linarith]
  linear_combination -(1 - c₀ ^ 2) * hexp

private lemma loheUCoeff_hasDerivAt {c₀ s₀ : ℝ} (hcs : c₀ ^ 2 + s₀ ^ 2 = 1) (R t : ℝ) :
    HasDerivAt (loheUCoeff c₀ R) (R * (loheVCoeff c₀ s₀ R t) ^ 2) t := by
  have hden_pos : 0 < loheDenom c₀ R t := loheDenom_pos (by nlinarith [sq_nonneg s₀]) R t
  have hden_ne : loheDenom c₀ R t ≠ 0 := hden_pos.ne'
  have hA : HasDerivAt (fun x : ℝ => ((1 + c₀) / 2) * Real.exp (R * x))
      (((1 + c₀) / 2) * (Real.exp (R * t) * R)) t := by
    have hmul : HasDerivAt (fun x : ℝ => R * x) R t := by
      simpa using (hasDerivAt_id t).const_mul R
    exact (hmul.exp).const_mul ((1 + c₀) / 2)
  have hB : HasDerivAt (fun x : ℝ => ((1 - c₀) / 2) * Real.exp (-(R * x)))
      (((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R))) t := by
    have hmul : HasDerivAt (fun x : ℝ => -(R * x)) (-R) t := by
      have h := ((hasDerivAt_id t).const_mul R).neg
      simpa [Pi.neg_def] using h
    exact (hmul.exp).const_mul ((1 - c₀) / 2)
  have hnum := hA.sub hB
  have hden := hA.add hB
  have hdiv : HasDerivAt (loheUCoeff c₀ R)
      (((((1 + c₀) / 2) * (Real.exp (R * t) * R) - ((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R))) *
          loheDenom c₀ R t -
        (((1 + c₀) / 2) * Real.exp (R * t) - ((1 - c₀) / 2) * Real.exp (-(R * t))) *
          (((1 + c₀) / 2) * (Real.exp (R * t) * R) + ((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R)))) /
        (loheDenom c₀ R t) ^ 2) t := hnum.div hden hden_ne
  convert hdiv using 1
  have hE : Real.exp (R * t) ≠ 0 := (Real.exp_pos _).ne'
  unfold loheVCoeff loheDenom at *
  rw [Real.exp_neg] at hden_ne ⊢
  field_simp [hden_ne, hE]
  rw [show s₀ ^ 2 = 1 - c₀ ^ 2 by linarith]
  ring

private lemma loheVCoeff_hasDerivAt {c₀ s₀ : ℝ} (hcs : c₀ ^ 2 + s₀ ^ 2 = 1) (R t : ℝ) :
    HasDerivAt (loheVCoeff c₀ s₀ R) (-R * loheUCoeff c₀ R t * loheVCoeff c₀ s₀ R t) t := by
  have hden_pos : 0 < loheDenom c₀ R t := loheDenom_pos (by nlinarith [sq_nonneg s₀]) R t
  have hden_ne : loheDenom c₀ R t ≠ 0 := hden_pos.ne'
  have hA : HasDerivAt (fun x : ℝ => ((1 + c₀) / 2) * Real.exp (R * x))
      (((1 + c₀) / 2) * (Real.exp (R * t) * R)) t := by
    have hmul : HasDerivAt (fun x : ℝ => R * x) R t := by
      simpa using (hasDerivAt_id t).const_mul R
    exact (hmul.exp).const_mul ((1 + c₀) / 2)
  have hB : HasDerivAt (fun x : ℝ => ((1 - c₀) / 2) * Real.exp (-(R * x)))
      (((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R))) t := by
    have hmul : HasDerivAt (fun x : ℝ => -(R * x)) (-R) t := by
      have h := ((hasDerivAt_id t).const_mul R).neg
      simpa [Pi.neg_def] using h
    exact (hmul.exp).const_mul ((1 - c₀) / 2)
  have hden := hA.add hB
  have hdiv : HasDerivAt (loheVCoeff c₀ s₀ R)
      ((0 * loheDenom c₀ R t -
        s₀ * (((1 + c₀) / 2) * (Real.exp (R * t) * R) + ((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R)))) /
        (loheDenom c₀ R t) ^ 2) t := (hasDerivAt_const t s₀).div hden hden_ne
  convert hdiv using 1
  unfold loheUCoeff loheVCoeff loheDenom at *
  field_simp [hden_ne]
  ring

private lemma constDriveLoheCurve_properties {u v : ℍ} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (huv : inner ℝ u v = 0) {c₀ s₀ : ℝ} (hcs : c₀ ^ 2 + s₀ ^ 2 = 1) (R : ℝ) :
    constDriveLoheCurve u v c₀ s₀ R 0 = c₀ • u + s₀ • v ∧
    (∀ t : ℝ, ‖constDriveLoheCurve u v c₀ s₀ R t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt (constDriveLoheCurve u v c₀ s₀ R)
      (loheRHS (constDriveLoheCurve u v c₀ s₀ R t) (-(R • u))) t) := by
  have huu : inner ℝ u u = 1 := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  have hvv : inner ℝ v v = 1 := by rw [real_inner_self_eq_norm_sq, hv]; norm_num
  have hvu : inner ℝ v u = 0 := by rw [real_inner_comm, huv]
  have h0 : constDriveLoheCurve u v c₀ s₀ R 0 = c₀ • u + s₀ • v := by
    unfold constDriveLoheCurve loheUCoeff loheVCoeff loheDenom
    simp only [mul_zero, neg_zero, Real.exp_zero, mul_one]
    have h1 : (1 + c₀) / 2 + (1 - c₀) / 2 = 1 := by ring
    have h2 : (1 + c₀) / 2 - (1 - c₀) / 2 = c₀ := by ring
    rw [h1, h2, div_one, div_one]
  have hnorm : ∀ t : ℝ, ‖constDriveLoheCurve u v c₀ s₀ R t‖ = 1 := fun t => by
    have hsq : ‖constDriveLoheCurve u v c₀ s₀ R t‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      unfold constDriveLoheCurve
      rw [inner_add_left, inner_add_right, inner_add_right,
        real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
        real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
        huu, hvv, huv, hvu]
      have hc := loheCoeff_sq_sum hcs R t
      nlinarith
    nlinarith [norm_nonneg (constDriveLoheCurve u v c₀ s₀ R t)]
  have hderiv : ∀ t : ℝ, HasDerivAt (constDriveLoheCurve u v c₀ s₀ R)
      (loheRHS (constDriveLoheCurve u v c₀ s₀ R t) (-(R • u))) t := fun t => by
    have hd := ((loheUCoeff_hasDerivAt hcs R t).smul_const u).add
      ((loheVCoeff_hasDerivAt hcs R t).smul_const v)
    have hrhs : loheRHS (constDriveLoheCurve u v c₀ s₀ R t) (-(R • u)) =
        (R * (loheVCoeff c₀ s₀ R t) ^ 2) • u +
          (-R * loheUCoeff c₀ R t * loheVCoeff c₀ s₀ R t) • v := by
      rw [loheRHS_neg_drive (hnorm t)]
      set uc := loheUCoeff c₀ R t
      set vc := loheVCoeff c₀ s₀ R t
      have hiu : inner ℝ (R • u) (uc • u + vc • v) = R * uc := by
        rw [real_inner_smul_left, inner_add_right, real_inner_smul_right, real_inner_smul_right,
          huu, huv]
        ring
      change R • u - inner ℝ (R • u) (uc • u + vc • v) • (uc • u + vc • v) =
        (R * vc ^ 2) • u + (-R * uc * vc) • v
      rw [hiu, smul_add, smul_smul, smul_smul, sub_add_eq_sub_sub, ← sub_smul,
        sub_eq_add_neg, ← neg_smul]
      have hsq : 1 - uc ^ 2 = vc ^ 2 := by
        have h := loheCoeff_sq_sum hcs R t; linarith
      rw [show R - R * uc * uc = R * (1 - uc ^ 2) by ring, hsq,
        show -(R * uc * vc) = -R * uc * vc by ring]
    rw [hrhs]
    exact hd
  exact ⟨h0, hnorm, hderiv⟩

private lemma loheTwoTargetCurve_properties {q_true q_wrong : ℍ}
    (ht : ‖q_true‖ = 1) (hw : ‖q_wrong‖ = 1) (htw : inner ℝ q_true q_wrong = 0)
    {w_true w_wrong : ℝ} (hwt : 0 < w_true) (hww : 0 < w_wrong) :
    let q := loheTwoTargetCurve q_true q_wrong w_true w_wrong
    let D := twoTargetDrive q_true q_wrong w_true w_wrong
    q 0 = unbiasedMidQuat q_true q_wrong ∧
    (∀ t : ℝ, ‖q t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
    HasDerivAt (fun t => inner ℝ (q t) q_true) ((w_true - w_wrong) / 2) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q t) q_true) (-((w_true - w_wrong) / 2)) 0 ∧
    Tendsto (fun t => inner ℝ (q t) q_true) atTop
      (nhds (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2))) := by
  dsimp only
  set R := Real.sqrt (w_true ^ 2 + w_wrong ^ 2)
  have hR2 : R ^ 2 = w_true ^ 2 + w_wrong ^ 2 :=
    Real.sq_sqrt (by positivity)
  have hRpos : 0 < R := Real.sqrt_pos.mpr (by positivity)
  have hRne : R ≠ 0 := hRpos.ne'
  set u := (w_true / R) • q_true + (w_wrong / R) • q_wrong
  set v := (w_wrong / R) • q_true - (w_true / R) • q_wrong
  set c₀ := (w_true + w_wrong) / (Real.sqrt 2 * R)
  set s₀ := (w_wrong - w_true) / (Real.sqrt 2 * R)
  have htt : inner ℝ q_true q_true = 1 := by rw [real_inner_self_eq_norm_sq, ht]; norm_num
  have hww_in : inner ℝ q_wrong q_wrong = 1 := by rw [real_inner_self_eq_norm_sq, hw]; norm_num
  have hwt_in : inner ℝ q_wrong q_true = 0 := by rw [real_inner_comm, htw]
  have hu : ‖u‖ = 1 := by
    have hsq : ‖u‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [u, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
        htt, hww_in, htw, hwt_in]
      field_simp [hRne]
      nlinarith [hR2]
    nlinarith [norm_nonneg u]
  have hv : ‖v‖ = 1 := by
    have hsq : ‖v‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [v, inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
        htt, hww_in, htw, hwt_in]
      field_simp [hRne]
      nlinarith [hR2]
    nlinarith [norm_nonneg v]
  have huv : inner ℝ u v = 0 := by
    simp only [u, v, inner_add_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
      htt, hww_in, htw, hwt_in]
    ring
  have hcs : c₀ ^ 2 + s₀ ^ 2 = 1 := by
    have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have h2ne : Real.sqrt 2 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    simp only [c₀, s₀]
    field_simp [h2ne, hRne]
    nlinarith [hR2, h2]
  have hRu : R • u = twoTargetDrive q_true q_wrong w_true w_wrong := by
    simp only [u, twoTargetDrive, smul_add, smul_smul]
    rw [mul_div_cancel₀ _ hRne, mul_div_cancel₀ _ hRne]
  have hbase := constDriveLoheCurve_properties hu hv huv hcs R
  have hq0 : loheTwoTargetCurve q_true q_wrong w_true w_wrong 0 = unbiasedMidQuat q_true q_wrong := by
    change constDriveLoheCurve u v c₀ s₀ R 0 = unbiasedMidQuat q_true q_wrong
    rw [hbase.1]
    have h2ne : Real.sqrt 2 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    simp only [u, v, c₀, s₀, unbiasedMidQuat, smul_add, smul_sub, smul_smul]
    have hc1 : (w_true + w_wrong) / (Real.sqrt 2 * R) * (w_true / R) +
        (w_wrong - w_true) / (Real.sqrt 2 * R) * (w_wrong / R) = 1 / Real.sqrt 2 := by
      field_simp [h2ne, hRne]; nlinarith [hR2]
    have hc2 : (w_true + w_wrong) / (Real.sqrt 2 * R) * (w_wrong / R) -
        (w_wrong - w_true) / (Real.sqrt 2 * R) * (w_true / R) = 1 / Real.sqrt 2 := by
      field_simp [h2ne, hRne]; nlinarith [hR2]
    rw [show ((w_true + w_wrong) / (Real.sqrt 2 * R) * (w_true / R)) • q_true +
          ((w_true + w_wrong) / (Real.sqrt 2 * R) * (w_wrong / R)) • q_wrong +
          (((w_wrong - w_true) / (Real.sqrt 2 * R) * (w_wrong / R)) • q_true -
            ((w_wrong - w_true) / (Real.sqrt 2 * R) * (w_true / R)) • q_wrong) =
        ((w_true + w_wrong) / (Real.sqrt 2 * R) * (w_true / R) +
          (w_wrong - w_true) / (Real.sqrt 2 * R) * (w_wrong / R)) • q_true +
        ((w_true + w_wrong) / (Real.sqrt 2 * R) * (w_wrong / R) -
          (w_wrong - w_true) / (Real.sqrt 2 * R) * (w_true / R)) • q_wrong by
          module]
    rw [hc1, hc2]
  have hode : ∀ t : ℝ, HasDerivAt (loheTwoTargetCurve q_true q_wrong w_true w_wrong)
      (loheRHS (loheTwoTargetCurve q_true q_wrong w_true w_wrong t)
        (-twoTargetDrive q_true q_wrong w_true w_wrong)) t := fun t => by
    rw [← hRu]
    exact hbase.2.2 t
  have hvel0 : HasDerivAt (fun t => inner ℝ (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true)
      ((w_true - w_wrong) / 2) 0 := by
    have hd := (hode 0).inner ℝ (hasDerivAt_const (0 : ℝ) q_true)
    simp only [inner_zero_right] at hd
    convert hd using 1
    rw [zero_add, hq0, loheRHS_neg_drive (by rw [← hq0]; exact hbase.2.1 0)]
    have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have h2ne : Real.sqrt 2 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    simp only [twoTargetDrive, unbiasedMidQuat, inner_sub_left, inner_add_left, inner_add_right,
      real_inner_smul_left, real_inner_smul_right, htt, hww_in, htw, hwt_in]
    field_simp [h2ne]
    nlinarith [h2]
  have henergy0 : HasDerivAt (fun t => quatBondEnergy (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true)
      (-((w_true - w_wrong) / 2)) 0 := by
    have hfun : (fun t => quatBondEnergy (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true) =
        fun t => -inner ℝ (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true :=
      funext fun t => quatBondEnergy_eq_neg_inner _ _
    rw [hfun]
    exact hvel0.neg
  have hlim : Tendsto (fun t => inner ℝ (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true)
      atTop (nhds (w_true / R)) := by
    have hin_eq : ∀ t : ℝ, inner ℝ (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true =
        loheUCoeff c₀ R t * (w_true / R) + loheVCoeff c₀ s₀ R t * (w_wrong / R) := fun t => by
      change inner ℝ (loheUCoeff c₀ R t • u + loheVCoeff c₀ s₀ R t • v) q_true = _
      simp only [u, v, inner_add_left, inner_sub_left, real_inner_smul_left, htt, hwt_in]
      ring
    simp_rw [hin_eq]
    have hc_pos : 0 < (1 + c₀) / 2 := by
      have hc0_pos : 0 < c₀ := div_pos (by linarith) (mul_pos (Real.sqrt_pos.mpr (by norm_num)) hRpos)
      linarith
    have hexp_neg : Tendsto (fun t : ℝ => Real.exp (-(R * t))) atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp
        (Filter.tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop hRpos))
    have hexp_neg2 : Tendsto (fun t : ℝ => Real.exp (-(2 * R * t))) atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp
        (Filter.tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop (by positivity : 0 < 2 * R)))
    have hu_rew : loheUCoeff c₀ R = fun t : ℝ =>
        ((1 + c₀) / 2 - ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) /
        ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) := funext fun t => by
      unfold loheUCoeff loheDenom
      have he_ne : Real.exp (R * t) ≠ 0 := (Real.exp_pos _).ne'
      have he2 : Real.exp (-(R * t)) = Real.exp (R * t) * Real.exp (-(2 * R * t)) := by
        rw [← Real.exp_add]; congr 1; ring
      rw [he2]
      field_simp [he_ne]
    have hv_rew : loheVCoeff c₀ s₀ R = fun t : ℝ =>
        (s₀ * Real.exp (-(R * t))) /
        ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) := funext fun t => by
      unfold loheVCoeff loheDenom
      have he_ne : Real.exp (R * t) ≠ 0 := (Real.exp_pos _).ne'
      rw [Real.exp_neg, show -(2 * R * t) = -(R * t) + -(R * t) by ring, Real.exp_add, Real.exp_neg]
      field_simp [he_ne]
    have hden_lim : Tendsto (fun t : ℝ => (1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t)))
        atTop (nhds ((1 + c₀) / 2)) := by
      simpa using (tendsto_const_nhds.add (hexp_neg2.const_mul ((1 - c₀) / 2)))
    have hnum_u_lim : Tendsto (fun t : ℝ => (1 + c₀) / 2 - ((1 - c₀) / 2) * Real.exp (-(2 * R * t)))
        atTop (nhds ((1 + c₀) / 2)) := by
      simpa using (tendsto_const_nhds.sub (hexp_neg2.const_mul ((1 - c₀) / 2)))
    have hu_lim : Tendsto (loheUCoeff c₀ R) atTop (nhds 1) := by
      rw [hu_rew]
      simpa [Pi.div_def, div_self hc_pos.ne'] using hnum_u_lim.div hden_lim hc_pos.ne'
    have hv_lim : Tendsto (loheVCoeff c₀ s₀ R) atTop (nhds 0) := by
      rw [hv_rew]
      simpa [Pi.div_def] using ((hexp_neg.const_mul s₀).div hden_lim hc_pos.ne')
    simpa using (hu_lim.mul_const (w_true / R)).add (hv_lim.mul_const (w_wrong / R))
  exact ⟨hq0, hbase.2.1, hode, hvel0, henergy0, hlim⟩

private lemma dotProduct_multiSectorSuperpos4 {K : ℕ} (πs : Fin K → Equiv.Perm (Fin 4))
    (τ : Fin K → ℝ) (x y : Fin 4) :
    dotProduct (multiSectorSuperpos4 πs τ x) (stdBasis4 y) =
      ∑ s : Fin K, if πs s x = y then τ s else 0 := by
  unfold dotProduct multiSectorSuperpos4 stdBasis4
  rw [Finset.sum_eq_single y]
  · simp only [↓reduceIte, mul_one]
    refine Finset.sum_congr rfl fun s _ => ?_
    by_cases h : πs s x = y
    · simp [h]
    · have h' : y ≠ πs s x := Ne.symm h
      simp [h, h']
  · intro i _ hi; simp [hi]
  · intro hy; exact absurd (Finset.mem_univ y) hy

private lemma consensus_escape_and_failure_converses :
    let τ_cons : Fin 4 → ℝ := fun s => consensusSectorTau consensusSectors4 2 s
    let τ_unif4 : Fin 4 → ℝ := fun s => singleSectorTau (consensusSectors4 s) 2
    let S_unif4 := multiSectorSuperpos4 consensusSectors4 τ_unif4 0
    let S_cons4 := multiSectorSuperpos4 consensusSectors4 τ_cons 0
    let τ_cons3 : Fin 3 → ℝ := fun s => consensusSectorTau blindSpotSectors3 2 s
    let S_cons3 := multiSectorSuperpos4 blindSpotSectors3 τ_cons3 0
    let τ_coll4 : Fin 4 → ℝ := fun s => consensusSectorTau colludingSectors4 2 s
    let S_coll4 := multiSectorSuperpos4 colludingSectors4 τ_coll4 0
    τ_unif4 0 = 1 ∧ τ_unif4 1 = 1 ∧ τ_unif4 2 = 1 ∧ τ_unif4 3 = 1 ∧
    dotProduct S_unif4 (stdBasis4 (truePerm4 0)) = 2 ∧
    dotProduct S_unif4 (stdBasis4 (wrongBijA4 0)) = 2 ∧
    τ_cons 0 = 1 / 3 ∧ τ_cons 1 = 1 / 3 ∧ τ_cons 2 = 1 / 12 ∧ τ_cons 3 = 1 / 12 ∧
    τ_cons 2 < τ_cons 0 ∧
    dotProduct S_cons4 (stdBasis4 (truePerm4 0)) = 2 / 3 ∧
    dotProduct S_cons4 (stdBasis4 (wrongBijA4 0)) = 1 / 6 ∧
    dotProduct S_cons4 (stdBasis4 (truePerm4 0)) - dotProduct S_cons4 (stdBasis4 (wrongBijA4 0)) = 1 / 2 ∧
    τ_cons3 0 = 0 ∧ τ_cons3 1 = 1 / 8 ∧ τ_cons3 2 = 1 / 8 ∧
    dotProduct S_cons3 (stdBasis4 (truePerm4 0)) = 0 ∧
    dotProduct S_cons3 (stdBasis4 (wrongBijA4 0)) = 1 / 4 ∧
    τ_coll4 0 = 1 / 3 ∧ τ_coll4 1 = 1 / 3 ∧ τ_coll4 2 = 1 / 3 ∧ τ_coll4 3 = 1 / 3 ∧
    dotProduct S_coll4 (stdBasis4 (truePerm4 0)) = 2 / 3 ∧
    dotProduct S_coll4 (stdBasis4 (wrongBijA4 0)) = 2 / 3 := by
  dsimp only
  have ht0 : singleSectorTau truePerm4 2 = 1 :=
    (singleSectorTau_char truePerm4 (by omega) (by omega)).2.2.2.2.1.mpr truePerm4.bijective
  have htA : singleSectorTau wrongBijA4 2 = 1 :=
    (singleSectorTau_char wrongBijA4 (by omega) (by omega)).2.2.2.2.1.mpr wrongBijA4.bijective
  have htB : singleSectorTau wrongBijB4 2 = 1 :=
    (singleSectorTau_char wrongBijB4 (by omega) (by omega)).2.2.2.2.1.mpr wrongBijB4.bijective
  have hcons_cnt0 : crossSectorAgreementCount consensusSectors4 0 = 4 := by decide
  have hcons_cnt1 : crossSectorAgreementCount consensusSectors4 1 = 4 := by decide
  have hcons_cnt2 : crossSectorAgreementCount consensusSectors4 2 = 1 := by decide
  have hcons_cnt3 : crossSectorAgreementCount consensusSectors4 3 = 1 := by decide
  have hcons3_cnt0 : crossSectorAgreementCount blindSpotSectors3 0 = 0 := by decide
  have hcons3_cnt1 : crossSectorAgreementCount blindSpotSectors3 1 = 1 := by decide
  have hcons3_cnt2 : crossSectorAgreementCount blindSpotSectors3 2 = 1 := by decide
  have hcoll4_cnt0 : crossSectorAgreementCount colludingSectors4 0 = 4 := by decide
  have hcoll4_cnt1 : crossSectorAgreementCount colludingSectors4 1 = 4 := by decide
  have hcoll4_cnt2 : crossSectorAgreementCount colludingSectors4 2 = 4 := by decide
  have hcoll4_cnt3 : crossSectorAgreementCount colludingSectors4 3 = 4 := by decide
  have htau4_0 : singleSectorTau (consensusSectors4 0) 2 = 1 := ht0
  have htau4_1 : singleSectorTau (consensusSectors4 1) 2 = 1 := ht0
  have htau4_2 : singleSectorTau (consensusSectors4 2) 2 = 1 := htA
  have htau4_3 : singleSectorTau (consensusSectors4 3) 2 = 1 := htB
  have hct0 : consensusSectorTau consensusSectors4 2 0 = 1 / 3 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [htau4_0, hcons_cnt0]; norm_num
  have hct1 : consensusSectorTau consensusSectors4 2 1 = 1 / 3 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [htau4_1, hcons_cnt1]; norm_num
  have hct2 : consensusSectorTau consensusSectors4 2 2 = 1 / 12 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [htau4_2, hcons_cnt2]; norm_num
  have hct3 : consensusSectorTau consensusSectors4 2 3 = 1 / 12 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [htau4_3, hcons_cnt3]; norm_num
  have hc3t0 : consensusSectorTau blindSpotSectors3 2 0 = 0 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [show singleSectorTau (blindSpotSectors3 0) 2 = 1 from ht0, hcons3_cnt0]
    norm_num
  have hc3t1 : consensusSectorTau blindSpotSectors3 2 1 = 1 / 8 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [show singleSectorTau (blindSpotSectors3 1) 2 = 1 from htA, hcons3_cnt1]
    norm_num
  have hc3t2 : consensusSectorTau blindSpotSectors3 2 2 = 1 / 8 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [show singleSectorTau (blindSpotSectors3 2) 2 = 1 from htB, hcons3_cnt2]
    norm_num
  have hcl0 : consensusSectorTau colludingSectors4 2 0 = 1 / 3 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [show singleSectorTau (colludingSectors4 0) 2 = 1 from ht0, hcoll4_cnt0]
    norm_num
  have hcl1 : consensusSectorTau colludingSectors4 2 1 = 1 / 3 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [show singleSectorTau (colludingSectors4 1) 2 = 1 from ht0, hcoll4_cnt1]
    norm_num
  have hcl2 : consensusSectorTau colludingSectors4 2 2 = 1 / 3 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [show singleSectorTau (colludingSectors4 2) 2 = 1 from htA, hcoll4_cnt2]
    norm_num
  have hcl3 : consensusSectorTau colludingSectors4 2 3 = 1 / 3 := by
    unfold consensusSectorTau crossSectorConsensusFactor
    rw [show singleSectorTau (colludingSectors4 3) 2 = 1 from htA, hcoll4_cnt3]
    norm_num
  have hc4_0t : consensusSectors4 0 0 = truePerm4 0 := rfl
  have hc4_1t : consensusSectors4 1 0 = truePerm4 0 := rfl
  have hc4_2t : consensusSectors4 2 0 ≠ truePerm4 0 := by decide
  have hc4_3t : consensusSectors4 3 0 ≠ truePerm4 0 := by decide
  have hc4_0w : consensusSectors4 0 0 ≠ wrongBijA4 0 := by decide
  have hc4_1w : consensusSectors4 1 0 ≠ wrongBijA4 0 := by decide
  have hc4_2w : consensusSectors4 2 0 = wrongBijA4 0 := rfl
  have hc4_3w : consensusSectors4 3 0 = wrongBijA4 0 := by decide
  have hSu_t : dotProduct (multiSectorSuperpos4 consensusSectors4
      (fun s => singleSectorTau (consensusSectors4 s) 2) 0) (stdBasis4 (truePerm4 0)) = 2 := by
    rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_four]
    simp only [hc4_0t, hc4_1t, hc4_2t, hc4_3t, ↓reduceIte, htau4_0, htau4_1]
    norm_num
  have hSu_w : dotProduct (multiSectorSuperpos4 consensusSectors4
      (fun s => singleSectorTau (consensusSectors4 s) 2) 0) (stdBasis4 (wrongBijA4 0)) = 2 := by
    rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_four]
    simp only [hc4_0w, hc4_1w, hc4_2w, hc4_3w, ↓reduceIte, htau4_2, htau4_3]
    norm_num
  have hSc_t : dotProduct (multiSectorSuperpos4 consensusSectors4
      (fun s => consensusSectorTau consensusSectors4 2 s) 0) (stdBasis4 (truePerm4 0)) = 2 / 3 := by
    rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_four]
    simp only [hc4_0t, hc4_1t, hc4_2t, hc4_3t, ↓reduceIte, hct0, hct1]
    norm_num
  have hSc_w : dotProduct (multiSectorSuperpos4 consensusSectors4
      (fun s => consensusSectorTau consensusSectors4 2 s) 0) (stdBasis4 (wrongBijA4 0)) = 1 / 6 := by
    rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_four]
    simp only [hc4_0w, hc4_1w, hc4_2w, hc4_3w, ↓reduceIte, hct2, hct3]
    norm_num
  have hS3_t : dotProduct (multiSectorSuperpos4 blindSpotSectors3
      (fun s => consensusSectorTau blindSpotSectors3 2 s) 0) (stdBasis4 (truePerm4 0)) = 0 := by
    rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
    have h0 : blindSpotSectors3 0 0 = truePerm4 0 := rfl
    have h1 : blindSpotSectors3 1 0 ≠ truePerm4 0 := by decide
    have h2 : blindSpotSectors3 2 0 ≠ truePerm4 0 := by decide
    simp only [h0, h1, h2, ↓reduceIte, hc3t0]
    norm_num
  have hS3_w : dotProduct (multiSectorSuperpos4 blindSpotSectors3
      (fun s => consensusSectorTau blindSpotSectors3 2 s) 0) (stdBasis4 (wrongBijA4 0)) = 1 / 4 := by
    rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
    have h0 : blindSpotSectors3 0 0 ≠ wrongBijA4 0 := by decide
    have h1 : blindSpotSectors3 1 0 = wrongBijA4 0 := rfl
    have h2 : blindSpotSectors3 2 0 = wrongBijA4 0 := by decide
    simp only [h0, h1, h2, ↓reduceIte, hc3t1, hc3t2]
    norm_num
  have hcl_0t : colludingSectors4 0 0 = truePerm4 0 := rfl
  have hcl_1t : colludingSectors4 1 0 = truePerm4 0 := rfl
  have hcl_2t : colludingSectors4 2 0 ≠ truePerm4 0 := by decide
  have hcl_3t : colludingSectors4 3 0 ≠ truePerm4 0 := by decide
  have hcl_0w : colludingSectors4 0 0 ≠ wrongBijA4 0 := by decide
  have hcl_1w : colludingSectors4 1 0 ≠ wrongBijA4 0 := by decide
  have hcl_2w : colludingSectors4 2 0 = wrongBijA4 0 := rfl
  have hcl_3w : colludingSectors4 3 0 = wrongBijA4 0 := rfl
  have hScl_t : dotProduct (multiSectorSuperpos4 colludingSectors4
      (fun s => consensusSectorTau colludingSectors4 2 s) 0) (stdBasis4 (truePerm4 0)) = 2 / 3 := by
    rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_four]
    simp only [hcl_0t, hcl_1t, hcl_2t, hcl_3t, ↓reduceIte, hcl0, hcl1]
    norm_num
  have hScl_w : dotProduct (multiSectorSuperpos4 colludingSectors4
      (fun s => consensusSectorTau colludingSectors4 2 s) 0) (stdBasis4 (wrongBijA4 0)) = 2 / 3 := by
    rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_four]
    simp only [hcl_0w, hcl_1w, hcl_2w, hcl_3w, ↓reduceIte, hcl2, hcl3]
    norm_num
  exact ⟨htau4_0, htau4_1, htau4_2, htau4_3, hSu_t, hSu_w,
    hct0, hct1, hct2, hct3, by linarith, hSc_t, hSc_w, by linarith,
    hc3t0, hc3t1, hc3t2, hS3_t, hS3_w,
    hcl0, hcl1, hcl2, hcl3, hScl_t, hScl_w⟩

private lemma lohe_four_regime_escape_instantiation :
    let q_blind := loheTwoTargetCurve (qBasis 1) (qBasis 2)
      (singleSectorTau truePerm4 2)
      (singleSectorTau wrongBijA4 2 + singleSectorTau wrongBijB4 2)
    let D_blind := twoTargetDrive (qBasis 1) (qBasis 2)
      (singleSectorTau truePerm4 2)
      (singleSectorTau wrongBijA4 2 + singleSectorTau wrongBijB4 2)
    let q_ground := loheTwoTargetCurve (qBasis 1) (qBasis 2)
      (unifiedSectorTau truePerm4 2 2 0)
      (unifiedSectorTau wrongBijA4 2 2 1 + unifiedSectorTau wrongBijB4 2 2 1)
    let D_ground := twoTargetDrive (qBasis 1) (qBasis 2)
      (unifiedSectorTau truePerm4 2 2 0)
      (unifiedSectorTau wrongBijA4 2 2 1 + unifiedSectorTau wrongBijB4 2 2 1)
    let q_unif4 := loheTwoTargetCurve (qBasis 1) (qBasis 2)
      (singleSectorTau (consensusSectors4 0) 2 + singleSectorTau (consensusSectors4 1) 2)
      (singleSectorTau (consensusSectors4 2) 2 + singleSectorTau (consensusSectors4 3) 2)
    let D_unif4 := twoTargetDrive (qBasis 1) (qBasis 2)
      (singleSectorTau (consensusSectors4 0) 2 + singleSectorTau (consensusSectors4 1) 2)
      (singleSectorTau (consensusSectors4 2) 2 + singleSectorTau (consensusSectors4 3) 2)
    let q_cons := loheTwoTargetCurve (qBasis 1) (qBasis 2)
      (consensusSectorTau consensusSectors4 2 0 + consensusSectorTau consensusSectors4 2 1)
      (consensusSectorTau consensusSectors4 2 2 + consensusSectorTau consensusSectors4 2 3)
    let D_cons := twoTargetDrive (qBasis 1) (qBasis 2)
      (consensusSectorTau consensusSectors4 2 0 + consensusSectorTau consensusSectors4 2 1)
      (consensusSectorTau consensusSectors4 2 2 + consensusSectorTau consensusSectors4 2 3)
    (∀ t : ℝ, HasDerivAt q_blind (loheRHS (q_blind t) (-D_blind)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_blind t) (qBasis 1)) (-(1 / 2 : ℝ)) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_blind t) (qBasis 1)) (1 / 2 : ℝ) 0 ∧
    Tendsto (fun t => inner ℝ (q_blind t) (qBasis 1)) atTop (nhds (1 / Real.sqrt 5)) ∧
    1 / Real.sqrt 5 < 1 / Real.sqrt 2 ∧
    (∀ t : ℝ, HasDerivAt q_ground (loheRHS (q_ground t) (-D_ground)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_ground t) (qBasis 1)) (1 / 6 : ℝ) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_ground t) (qBasis 1)) (-(1 / 6 : ℝ)) 0 ∧
    Tendsto (fun t => inner ℝ (q_ground t) (qBasis 1)) atTop (nhds (3 / Real.sqrt 13)) ∧
    1 / Real.sqrt 2 < 3 / Real.sqrt 13 ∧
    (∀ t : ℝ, HasDerivAt q_unif4 (loheRHS (q_unif4 t) (-D_unif4)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_unif4 t) (qBasis 1)) 0 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_unif4 t) (qBasis 1)) 0 0 ∧
    Tendsto (fun t => inner ℝ (q_unif4 t) (qBasis 1)) atTop (nhds (1 / Real.sqrt 2)) ∧
    (∀ t : ℝ, HasDerivAt q_cons (loheRHS (q_cons t) (-D_cons)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_cons t) (qBasis 1)) (1 / 4 : ℝ) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_cons t) (qBasis 1)) (-(1 / 4 : ℝ)) 0 ∧
    Tendsto (fun t => inner ℝ (q_cons t) (qBasis 1)) atTop (nhds (4 / Real.sqrt 17)) ∧
    1 / Real.sqrt 2 < 4 / Real.sqrt 17 := by
  dsimp only
  have hqb1 : ‖qBasis 1‖ = 1 := norm_qBasis 1
  have hqb2 : ‖qBasis 2‖ = 1 := norm_qBasis 2
  have hqb12 : inner ℝ (qBasis 1) (qBasis 2) = 0 := by simpa using inner_qBasis 1 2
  have ht0 : singleSectorTau truePerm4 2 = 1 :=
    (singleSectorTau_char truePerm4 (by omega) (by omega)).2.2.2.2.1.mpr truePerm4.bijective
  have htA : singleSectorTau wrongBijA4 2 = 1 :=
    (singleSectorTau_char wrongBijA4 (by omega) (by omega)).2.2.2.2.1.mpr wrongBijA4.bijective
  have htB : singleSectorTau wrongBijB4 2 = 1 :=
    (singleSectorTau_char wrongBijB4 (by omega) (by omega)).2.2.2.2.1.mpr wrongBijB4.bijective
  have hg0 : unifiedSectorTau truePerm4 2 2 0 = 1 := by
    unfold unifiedSectorTau groundingFactor; rw [ht0]; norm_num
  have hg1 : unifiedSectorTau wrongBijA4 2 2 1 = 1 / 3 := by
    unfold unifiedSectorTau groundingFactor; rw [htA]; norm_num
  have hg2 : unifiedSectorTau wrongBijB4 2 2 1 = 1 / 3 := by
    unfold unifiedSectorTau groundingFactor; rw [htB]; norm_num
  have hcons := consensus_escape_and_failure_converses
  have htu0 : singleSectorTau (consensusSectors4 0) 2 = 1 := hcons.1
  have htu1 : singleSectorTau (consensusSectors4 1) 2 = 1 := hcons.2.1
  have htu2 : singleSectorTau (consensusSectors4 2) 2 = 1 := hcons.2.2.1
  have htu3 : singleSectorTau (consensusSectors4 3) 2 = 1 := hcons.2.2.2.1
  have hct0 : consensusSectorTau consensusSectors4 2 0 = 1 / 3 := hcons.2.2.2.2.2.2.1
  have hct1 : consensusSectorTau consensusSectors4 2 1 = 1 / 3 := hcons.2.2.2.2.2.2.2.1
  have hct2 : consensusSectorTau consensusSectors4 2 2 = 1 / 12 := hcons.2.2.2.2.2.2.2.2.1
  have hct3 : consensusSectorTau consensusSectors4 2 3 = 1 / 12 := hcons.2.2.2.2.2.2.2.2.2.1
  have hb := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := singleSectorTau truePerm4 2)
    (w_wrong := singleSectorTau wrongBijA4 2 + singleSectorTau wrongBijB4 2)
    (by rw [ht0]; norm_num) (by rw [htA, htB]; norm_num)
  have hgr := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := unifiedSectorTau truePerm4 2 2 0)
    (w_wrong := unifiedSectorTau wrongBijA4 2 2 1 + unifiedSectorTau wrongBijB4 2 2 1)
    (by rw [hg0]; norm_num) (by rw [hg1, hg2]; norm_num)
  have hu4 := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := singleSectorTau (consensusSectors4 0) 2 + singleSectorTau (consensusSectors4 1) 2)
    (w_wrong := singleSectorTau (consensusSectors4 2) 2 + singleSectorTau (consensusSectors4 3) 2)
    (by rw [htu0, htu1]; norm_num) (by rw [htu2, htu3]; norm_num)
  have hco := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := consensusSectorTau consensusSectors4 2 0 + consensusSectorTau consensusSectors4 2 1)
    (w_wrong := consensusSectorTau consensusSectors4 2 2 + consensusSectorTau consensusSectors4 2 3)
    (by rw [hct0, hct1]; norm_num) (by rw [hct2, hct3]; norm_num)
  have hlim_b : (singleSectorTau truePerm4 2) /
      Real.sqrt ((singleSectorTau truePerm4 2) ^ 2 +
        (singleSectorTau wrongBijA4 2 + singleSectorTau wrongBijB4 2) ^ 2)
      = 1 / Real.sqrt 5 := by
    rw [ht0, htA, htB]; norm_num
  have hlim_g : (unifiedSectorTau truePerm4 2 2 0) /
      Real.sqrt ((unifiedSectorTau truePerm4 2 2 0) ^ 2 +
        (unifiedSectorTau wrongBijA4 2 2 1 + unifiedSectorTau wrongBijB4 2 2 1) ^ 2)
      = 3 / Real.sqrt 13 := by
    rw [hg0, hg1, hg2, show (1 : ℝ) ^ 2 + (1 / 3 + 1 / 3) ^ 2 = 13 / 9 by norm_num,
      Real.sqrt_div (by norm_num), show Real.sqrt 9 = 3 by
        rw [show (9 : ℝ) = 3 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    have h13 : Real.sqrt 13 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [h13]
  have hlim_u4 : (singleSectorTau (consensusSectors4 0) 2 + singleSectorTau (consensusSectors4 1) 2) /
      Real.sqrt ((singleSectorTau (consensusSectors4 0) 2 + singleSectorTau (consensusSectors4 1) 2) ^ 2 +
        (singleSectorTau (consensusSectors4 2) 2 + singleSectorTau (consensusSectors4 3) 2) ^ 2)
      = 1 / Real.sqrt 2 := by
    rw [htu0, htu1, htu2, htu3, show (1 + 1 : ℝ) ^ 2 + (1 + 1) ^ 2 = 4 * 2 by norm_num,
      Real.sqrt_mul (by norm_num),
      show Real.sqrt 4 = 2 by rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    have h2 : Real.sqrt 2 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [h2]
    norm_num
  have hlim_c : (consensusSectorTau consensusSectors4 2 0 + consensusSectorTau consensusSectors4 2 1) /
      Real.sqrt ((consensusSectorTau consensusSectors4 2 0 + consensusSectorTau consensusSectors4 2 1) ^ 2 +
        (consensusSectorTau consensusSectors4 2 2 + consensusSectorTau consensusSectors4 2 3) ^ 2)
      = 4 / Real.sqrt 17 := by
    rw [hct0, hct1, hct2, hct3,
      show (1 / 3 + 1 / 3 : ℝ) ^ 2 + (1 / 12 + 1 / 12) ^ 2 = 17 / 36 by norm_num,
      Real.sqrt_div (by norm_num), show Real.sqrt 36 = 6 by
        rw [show (36 : ℝ) = 6 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    have h17 : Real.sqrt 17 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [h17]
    ring
  have hlt_5 : 1 / Real.sqrt 5 < 1 / Real.sqrt 2 :=
    one_div_lt_one_div_of_lt (Real.sqrt_pos.mpr (by norm_num))
      (Real.sqrt_lt_sqrt (by norm_num) (by norm_num))
  have hlt_13 : 1 / Real.sqrt 2 < 3 / Real.sqrt 13 := by
    rw [div_lt_div_iff₀ (Real.sqrt_pos.mpr (by norm_num)) (Real.sqrt_pos.mpr (by norm_num))]
    have hsq : (1 * Real.sqrt 13) ^ 2 < (3 * Real.sqrt 2) ^ 2 := by
      rw [one_mul, mul_pow, Real.sq_sqrt (by norm_num), Real.sq_sqrt (by norm_num)]
      norm_num
    nlinarith [Real.sqrt_nonneg 13, Real.sqrt_nonneg 2]
  have hlt_17 : 1 / Real.sqrt 2 < 4 / Real.sqrt 17 := by
    rw [div_lt_div_iff₀ (Real.sqrt_pos.mpr (by norm_num)) (Real.sqrt_pos.mpr (by norm_num))]
    have hsq : (1 * Real.sqrt 17) ^ 2 < (4 * Real.sqrt 2) ^ 2 := by
      rw [one_mul, mul_pow, Real.sq_sqrt (by norm_num), Real.sq_sqrt (by norm_num)]
      norm_num
    nlinarith [Real.sqrt_nonneg 17, Real.sqrt_nonneg 2]
  refine ⟨hb.2.2.1, ?_, ?_, ?_, hlt_5,
    hgr.2.2.1, ?_, ?_, ?_, hlt_13,
    hu4.2.2.1, ?_, ?_, ?_,
    hco.2.2.1, ?_, ?_, ?_, hlt_17⟩
  · convert hb.2.2.2.1 using 1; rw [ht0, htA, htB]; norm_num
  · convert hb.2.2.2.2.1 using 1; rw [ht0, htA, htB]; norm_num
  · rw [← hlim_b]; exact hb.2.2.2.2.2
  · convert hgr.2.2.2.1 using 1; rw [hg0, hg1, hg2]; norm_num
  · convert hgr.2.2.2.2.1 using 1; rw [hg0, hg1, hg2]; norm_num
  · rw [← hlim_g]; exact hgr.2.2.2.2.2
  · convert hu4.2.2.2.1 using 1; rw [htu0, htu1, htu2, htu3]; norm_num
  · convert hu4.2.2.2.2.1 using 1; rw [htu0, htu1, htu2, htu3]; norm_num
  · rw [← hlim_u4]; exact hu4.2.2.2.2.2
  · convert hco.2.2.2.1 using 1; rw [hct0, hct1, hct2, hct3]; norm_num
  · convert hco.2.2.2.2.1 using 1; rw [hct0, hct1, hct2, hct3]; norm_num
  · rw [← hlim_c]; exact hco.2.2.2.2.2

/-- **THEOREM 1 (MAJORITY-FILTER INVERSION PHASE TRANSITION, BIJECTIVE EQUIVARIANCE BLIND SPOT &
GROUNDED / CONSENSUS LOHE ESCAPE — ROOTED ONTO `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`).**
Formalizes the exact mathematical laws underlying Stage S3 `d434 M1` and its Stage S4 cures:
1. **(a) Exact Majority-Filter Inversion Phase Transition (`d434 M1`):**
   - Exact algebraic differences `maj3Prob p - p = p (1 - p) (2 p - 1)`,
     `maj5Prob p - maj3Prob p = 3 p^2 (1 - p)^2 (2 p - 1)`, and general `(2k+1)`-draw step
     `majOddProb (k + 1) p - majOddProb k p = C(2k+1, k) p^(k+1) (1 - p)^(k+1) (2 p - 1)`;
   - Exact symmetry `majOddProb k (1 - p) = 1 - majOddProb k p`, critical fixed point
     `majOddProb k (1/2) = 1/2`, and repelling derivative `HasDerivAt maj3Prob (6 p (1 - p)) p`
     with explicit slope `HasDerivAt maj3Prob (3/2) (1/2)` (`3/2 > 1`);
   - For every systematic misconception bias `p ∈ (1/2, 1)`: majority filtering strictly amplifies
     errors (`p < maj3Prob p < maj5Prob p` and `majOddProb k p < majOddProb (k + 1) p`) and
     strictly reduces true-target retention (`1 - majOddProb (k + 1) p < 1 - majOddProb k p < 1 - p`),
     with exact evaluation at `p = 4 / 5` (`maj3Prob (4/5) = 112/125 > 4/5`, true retention
     `1/5 -> 13/125`; `maj5Prob (4/5) = 2944/3125 > 112/125`, true retention `181/3125 < 13/125`);
   - Conversely, for every minority-noise rate `p ∈ (0, 1/2)`: strict error suppression
     (`maj5Prob p < maj3Prob p < p` and `majOddProb (k + 1) p < majOddProb k p`).
2. **(b) Exact Algebraic Equivariance Blind Spot (`d434 M1` Deterministic-Bijective-Wrong Converse):**
   - Exact characterization on `Fin n` (`n ≥ 1, r ≥ 2`): `sectorDeterminism f r = 1`,
     `0 < sectorBijectivity f r ≤ 1`, `0 < pooledSingleSectorTau f r ≤ 1`,
     `singleSectorTau f r = 1 ↔ Function.Bijective f`, AND
     `pooledSingleSectorTau f r = 1 ↔ Function.Bijective f` (covering both `D * B` and `d434_body.py`'s
     pooled quartic `((detOk + bijOk) / (detTot + bijTot)) ^ 4`, directly entailing a strict `< 1`
     drop for every non-bijective map), with `obsDeterminism obs < 1` on any non-deterministic
     same-source conflict;
   - Universally, EVERY bijection `π : Equiv.Perm (Fin n)` (`n ≥ 2, r ≥ 2`) satisfies
     `sectorDeterminism π r = 1`, `sectorBijectivity π r = 1`, `singleSectorTau π r = 1`, and
     `pooledSingleSectorTau π r = 1`, even when `π` is a complete derangement (`∀ x, π x ≠ σ x`)
     of the true world permutation `σ` (`σ` and the derangement hypothesis are deliberately unused
     in the proof because `singleSectorTau` / `pooledSingleSectorTau` are `σ`-independent by
     construction — which IS the algebraic blind spot itself; `n ≥ 2` ensures satisfiability);
   - Concrete `Fin 4` witnesses `truePerm4`, `wrongBijA4`, `wrongBijB4` (`wrongBijA4 ≠ wrongBijB4`,
     both complete derangements of `truePerm4`): all three attain `singleSectorTau = pooledSingleSectorTau = 1`
     (`[1, 1, 1]` blind spot), giving total true weight `1/3 < 2/3` total wrong weight, exact `x = 0`
     outvoting on `ℝ⁴` (`⟨S, e_true⟩ = 1 < 2 = ⟨S, e_wrong⟩`, margin `-1 < 0`), and 3-way ties
     (`1 = 1 = 1`) on `x = 1, 2, 3`.
3. **(c) Grounded Escape, Cross-Sector Consensus Scope & Converses, and `Foundation.Rung0.loheRHS` /
   `MotherPrimitive.motherEnergy` ODE Rooting:**
   - **(c1)** Anchor-residual grounding `unifiedSectorTau = singleSectorTau * groundingFactor`
     strictly breaks `[1, 1, 1]` on `blindSpotSectors3` whenever `lam > 0` and `0 ≤ res_true < res_A, res_B`,
     and restores strict positive true-target alignment margin whenever `τ1 + τ2 < τ0`
     (concrete `[1, 1/3, 1/3]` at `lam = 2, res_true = 0, res_A = res_B = 1`);
   - **(c2)** Verifier-free cross-sector consensus on
     `consensusSectors4 = ![truePerm4, truePerm4, wrongBijA4, wrongBijB4]` breaks its uniform
     `[1, 1, 1, 1]` `x = 0` tie (`2 = 2`) into `[1/3, 1/3, 1/12, 1/12]` (`4×` separation, readout
     `2/3 > 1/6`, margin `+1/2 > 0`); conversely, on `K = 3` `blindSpotSectors3` (lone true sector)
     this agreement-based `consensusSectorTau` fails at `[0, 1/8, 1/8]` (`0 < 1/4`, annihilating
     the true sector), and on `K = 4` `colludingSectors4 = ![truePerm4, truePerm4, wrongBijA4, wrongBijA4]`
     it ties at `[1/3, 1/3, 1/3, 1/3]` (`2/3 = 2/3`);
   - **(c3)–(c4)** On `S³ ⊂ ℍ ≅ SU(2)` with `q_true = qBasis 1`, `q_wrong = qBasis 2`: the exact
     global continuous-time Lohe ODE curve `loheTwoTargetCurve` solves
     `HasDerivAt q (loheRHS (q t) (-D)) t` for all `t : ℝ`. Building all four drives directly from
     the precision definitions on matching ensemble pairs:
     - `K = 3` `blindSpotSectors3`: uniform `singleSectorTau` `(1, 2)` yields velocity `-1/2 < 0`,
       energy rate `+1/2 > 0`, limit `1/√5 < 1/√2`, reversed by grounded `unifiedSectorTau`
       `(1, 2/3)` to velocity `+1/6 > 0`, energy rate `-1/6 < 0`, limit `3/√13 > 1/√2`;
     - `K = 4` `consensusSectors4`: uniform `singleSectorTau` `(2, 2)` yields velocity `0`,
       energy rate `0`, limit `1/√2`, broken by consensus `consensusSectorTau` `(2/3, 1/6)` to
       velocity `+1/4 > 0`, energy rate `-1/4 < 0`, limit `4/√17 > 1/√2`. -/
theorem majority_filter_inversion_and_bijective_equivariance_blind_spot :
    -- (a) Exact Majority-Filter Inversion Phase Transition (d434 M1)
    ((∀ p : ℝ,
        maj3Prob p - p = p * (1 - p) * (2 * p - 1) ∧
        maj5Prob p - maj3Prob p = 3 * p ^ 2 * (1 - p) ^ 2 * (2 * p - 1) ∧
        majOddProb 0 p = p ∧
        majOddProb 1 p = maj3Prob p ∧
        majOddProb 2 p = maj5Prob p ∧
        HasDerivAt maj3Prob (6 * p * (1 - p)) p) ∧
     (∀ (k : ℕ) (p : ℝ),
        majOddProb (k + 1) p - majOddProb k p =
          (Nat.choose (2 * k + 1) k : ℝ) * p ^ (k + 1) * (1 - p) ^ (k + 1) * (2 * p - 1) ∧
        majOddProb k (1 - p) = 1 - majOddProb k p ∧
        majOddProb k (1 / 2) = 1 / 2) ∧
     (∀ p : ℝ, 1 / 2 < p → p < 1 →
        p < maj3Prob p ∧ maj3Prob p < maj5Prob p ∧
        1 - maj5Prob p < 1 - maj3Prob p ∧ 1 - maj3Prob p < 1 - p ∧
        ∀ k : ℕ, majOddProb k p < majOddProb (k + 1) p ∧
          1 - majOddProb (k + 1) p < 1 - majOddProb k p) ∧
     (∀ p : ℝ, 0 < p → p < 1 / 2 →
        maj5Prob p < maj3Prob p ∧ maj3Prob p < p ∧
        1 - p < 1 - maj3Prob p ∧ 1 - maj3Prob p < 1 - maj5Prob p ∧
        ∀ k : ℕ, majOddProb (k + 1) p < majOddProb k p ∧
          1 - majOddProb k p < 1 - majOddProb (k + 1) p) ∧
     (HasDerivAt maj3Prob (3 / 2) (1 / 2) ∧
      (1 : ℝ) < 3 / 2 ∧
      maj3Prob (4 / 5) = 112 / 125 ∧
      (4 / 5 : ℝ) < maj3Prob (4 / 5) ∧
      1 - maj3Prob (4 / 5) = 13 / 125 ∧
      1 - maj3Prob (4 / 5) < 1 - (4 / 5 : ℝ) ∧
      maj5Prob (4 / 5) = 2944 / 3125 ∧
      maj3Prob (4 / 5) < maj5Prob (4 / 5) ∧
      1 - maj5Prob (4 / 5) = 181 / 3125 ∧
      1 - maj5Prob (4 / 5) < 1 - maj3Prob (4 / 5))) ∧
    -- (b) Exact Algebraic Equivariance Blind Spot (d434 M1 Deterministic-Bijective-Wrong Converse)
    ((∀ {n : ℕ} (f : Fin n → Fin n) (r : ℕ), 1 ≤ n → 2 ≤ r →
        sectorDeterminism f r = 1 ∧
        0 < sectorBijectivity f r ∧
        sectorBijectivity f r ≤ 1 ∧
        singleSectorTau f r = sectorBijectivity f r ∧
        (singleSectorTau f r = 1 ↔ Function.Bijective f) ∧
        (pooledSingleSectorTau f r = 1 ↔ Function.Bijective f) ∧
        0 < pooledSingleSectorTau f r ∧
        pooledSingleSectorTau f r ≤ 1) ∧
     (∀ {N n : ℕ} (obs : Fin N → Fin n × Fin n) (i j : Fin N),
        (obs i).1 = (obs j).1 → (obs i).2 ≠ (obs j).2 → obsDeterminism obs < 1) ∧
     (∀ {n : ℕ} (σ π : Equiv.Perm (Fin n)) (r : ℕ), 2 ≤ n → 2 ≤ r →
        (∀ x : Fin n, π x ≠ σ x) →
        sectorDeterminism π r = 1 ∧
        sectorBijectivity π r = 1 ∧
        singleSectorTau π r = 1 ∧
        pooledSingleSectorTau π r = 1) ∧
     (wrongBijA4 ≠ wrongBijB4 ∧
      (∀ x : Fin 4, wrongBijA4 x ≠ truePerm4 x) ∧
      (∀ x : Fin 4, wrongBijB4 x ≠ truePerm4 x) ∧
      (∀ r : ℕ, 2 ≤ r →
        singleSectorTau truePerm4 r = 1 ∧
        singleSectorTau wrongBijA4 r = 1 ∧
        singleSectorTau wrongBijB4 r = 1 ∧
        pooledSingleSectorTau truePerm4 r = 1 ∧
        pooledSingleSectorTau wrongBijA4 r = 1 ∧
        pooledSingleSectorTau wrongBijB4 r = 1) ∧
      (let τ_unif : Fin 3 → ℝ := fun s => singleSectorTau (blindSpotSectors3 s) 2
       let S0 := multiSectorSuperpos4 blindSpotSectors3 τ_unif 0
       τ_unif 0 = 1 ∧ τ_unif 1 = 1 ∧ τ_unif 2 = 1 ∧
       τ_unif 0 / (τ_unif 0 + τ_unif 1 + τ_unif 2) = 1 / 3 ∧
       (τ_unif 1 + τ_unif 2) / (τ_unif 0 + τ_unif 1 + τ_unif 2) = 2 / 3 ∧
       dotProduct S0 (stdBasis4 (truePerm4 0)) = 1 ∧
       dotProduct S0 (stdBasis4 (wrongBijA4 0)) = 2 ∧
       dotProduct S0 (stdBasis4 (truePerm4 0)) - dotProduct S0 (stdBasis4 (wrongBijA4 0)) = -1 ∧
       (∀ x : Fin 4, x ≠ 0 →
         let Sx := multiSectorSuperpos4 blindSpotSectors3 τ_unif x
         dotProduct Sx (stdBasis4 (truePerm4 x)) = 1 ∧
         dotProduct Sx (stdBasis4 (wrongBijA4 x)) = 1 ∧
         dotProduct Sx (stdBasis4 (wrongBijB4 x)) = 1)))) ∧
    -- (c) Grounded Escape, Consensus Scope & Converses, and loheRHS / MotherPrimitive ODE Rooting
    ((∀ (r_obs : ℕ) (lam res_true res_A res_B : ℝ),
        2 ≤ r_obs → 0 < lam → 0 ≤ res_true → res_true < res_A → res_true < res_B →
        let τ0 := unifiedSectorTau truePerm4 r_obs lam res_true
        let τ1 := unifiedSectorTau wrongBijA4 r_obs lam res_A
        let τ2 := unifiedSectorTau wrongBijB4 r_obs lam res_B
        let S_uni := multiSectorSuperpos4 blindSpotSectors3 ![τ0, τ1, τ2] 0
        0 < τ1 ∧ 0 < τ2 ∧ τ1 < τ0 ∧ τ2 < τ0 ∧
        (τ1 + τ2 < τ0 →
          dotProduct S_uni (stdBasis4 (wrongBijA4 0)) < dotProduct S_uni (stdBasis4 (truePerm4 0)) ∧
          0 < dotProduct S_uni (stdBasis4 (truePerm4 0)) - dotProduct S_uni (stdBasis4 (wrongBijA4 0)))) ∧
     (let τ_cons : Fin 4 → ℝ := fun s => consensusSectorTau consensusSectors4 2 s
      let τ_unif4 : Fin 4 → ℝ := fun s => singleSectorTau (consensusSectors4 s) 2
      let S_unif4 := multiSectorSuperpos4 consensusSectors4 τ_unif4 0
      let S_cons4 := multiSectorSuperpos4 consensusSectors4 τ_cons 0
      let τ_cons3 : Fin 3 → ℝ := fun s => consensusSectorTau blindSpotSectors3 2 s
      let S_cons3 := multiSectorSuperpos4 blindSpotSectors3 τ_cons3 0
      let τ_coll4 : Fin 4 → ℝ := fun s => consensusSectorTau colludingSectors4 2 s
      let S_coll4 := multiSectorSuperpos4 colludingSectors4 τ_coll4 0
      -- K = 4 non-colluding plurality rescue
      τ_unif4 0 = 1 ∧ τ_unif4 1 = 1 ∧ τ_unif4 2 = 1 ∧ τ_unif4 3 = 1 ∧
      dotProduct S_unif4 (stdBasis4 (truePerm4 0)) = 2 ∧
      dotProduct S_unif4 (stdBasis4 (wrongBijA4 0)) = 2 ∧
      τ_cons 0 = 1 / 3 ∧ τ_cons 1 = 1 / 3 ∧ τ_cons 2 = 1 / 12 ∧ τ_cons 3 = 1 / 12 ∧
      τ_cons 2 < τ_cons 0 ∧
      dotProduct S_cons4 (stdBasis4 (truePerm4 0)) = 2 / 3 ∧
      dotProduct S_cons4 (stdBasis4 (wrongBijA4 0)) = 1 / 6 ∧
      dotProduct S_cons4 (stdBasis4 (truePerm4 0)) - dotProduct S_cons4 (stdBasis4 (wrongBijA4 0)) = 1 / 2 ∧
      -- Honest failure converse 1: K = 3 blindSpotSectors3 (lone true sector annihilated)
      τ_cons3 0 = 0 ∧ τ_cons3 1 = 1 / 8 ∧ τ_cons3 2 = 1 / 8 ∧
      dotProduct S_cons3 (stdBasis4 (truePerm4 0)) = 0 ∧
      dotProduct S_cons3 (stdBasis4 (wrongBijA4 0)) = 1 / 4 ∧
      -- Honest failure converse 2: K = 4 colludingSectors4 (symmetric wrong-pair tie)
      τ_coll4 0 = 1 / 3 ∧ τ_coll4 1 = 1 / 3 ∧ τ_coll4 2 = 1 / 3 ∧ τ_coll4 3 = 1 / 3 ∧
      dotProduct S_coll4 (stdBasis4 (truePerm4 0)) = 2 / 3 ∧
      dotProduct S_coll4 (stdBasis4 (wrongBijA4 0)) = 2 / 3) ∧
     (∀ (w_true w_wrong : ℝ), 0 < w_true → 0 < w_wrong →
        let q := loheTwoTargetCurve (qBasis 1) (qBasis 2) w_true w_wrong
        let D := twoTargetDrive (qBasis 1) (qBasis 2) w_true w_wrong
        q 0 = unbiasedMidQuat (qBasis 1) (qBasis 2) ∧
        (∀ t : ℝ, ‖q t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
        HasDerivAt (fun t => inner ℝ (q t) (qBasis 1)) ((w_true - w_wrong) / 2) 0 ∧
        HasDerivAt (fun t => quatBondEnergy (q t) (qBasis 1)) (-((w_true - w_wrong) / 2)) 0 ∧
        Tendsto (fun t => inner ℝ (q t) (qBasis 1)) atTop
          (nhds (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2)))) ∧
     (let q_blind := loheTwoTargetCurve (qBasis 1) (qBasis 2)
        (singleSectorTau truePerm4 2)
        (singleSectorTau wrongBijA4 2 + singleSectorTau wrongBijB4 2)
      let D_blind := twoTargetDrive (qBasis 1) (qBasis 2)
        (singleSectorTau truePerm4 2)
        (singleSectorTau wrongBijA4 2 + singleSectorTau wrongBijB4 2)
      let q_ground := loheTwoTargetCurve (qBasis 1) (qBasis 2)
        (unifiedSectorTau truePerm4 2 2 0)
        (unifiedSectorTau wrongBijA4 2 2 1 + unifiedSectorTau wrongBijB4 2 2 1)
      let D_ground := twoTargetDrive (qBasis 1) (qBasis 2)
        (unifiedSectorTau truePerm4 2 2 0)
        (unifiedSectorTau wrongBijA4 2 2 1 + unifiedSectorTau wrongBijB4 2 2 1)
      let q_unif4 := loheTwoTargetCurve (qBasis 1) (qBasis 2)
        (singleSectorTau (consensusSectors4 0) 2 + singleSectorTau (consensusSectors4 1) 2)
        (singleSectorTau (consensusSectors4 2) 2 + singleSectorTau (consensusSectors4 3) 2)
      let D_unif4 := twoTargetDrive (qBasis 1) (qBasis 2)
        (singleSectorTau (consensusSectors4 0) 2 + singleSectorTau (consensusSectors4 1) 2)
        (singleSectorTau (consensusSectors4 2) 2 + singleSectorTau (consensusSectors4 3) 2)
      let q_cons := loheTwoTargetCurve (qBasis 1) (qBasis 2)
        (consensusSectorTau consensusSectors4 2 0 + consensusSectorTau consensusSectors4 2 1)
        (consensusSectorTau consensusSectors4 2 2 + consensusSectorTau consensusSectors4 2 3)
      let D_cons := twoTargetDrive (qBasis 1) (qBasis 2)
        (consensusSectorTau consensusSectors4 2 0 + consensusSectorTau consensusSectors4 2 1)
        (consensusSectorTau consensusSectors4 2 2 + consensusSectorTau consensusSectors4 2 3)
      -- K = 3 blindSpotSectors3: uniform (-1/2, limit 1/√5 < 1/√2) -> grounded (+1/6, limit 3/√13 > 1/√2)
      (∀ t : ℝ, HasDerivAt q_blind (loheRHS (q_blind t) (-D_blind)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_blind t) (qBasis 1)) (-(1 / 2 : ℝ)) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_blind t) (qBasis 1)) (1 / 2 : ℝ) 0 ∧
      Tendsto (fun t => inner ℝ (q_blind t) (qBasis 1)) atTop (nhds (1 / Real.sqrt 5)) ∧
      1 / Real.sqrt 5 < 1 / Real.sqrt 2 ∧
      (∀ t : ℝ, HasDerivAt q_ground (loheRHS (q_ground t) (-D_ground)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_ground t) (qBasis 1)) (1 / 6 : ℝ) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_ground t) (qBasis 1)) (-(1 / 6 : ℝ)) 0 ∧
      Tendsto (fun t => inner ℝ (q_ground t) (qBasis 1)) atTop (nhds (3 / Real.sqrt 13)) ∧
      1 / Real.sqrt 2 < 3 / Real.sqrt 13 ∧
      -- K = 4 consensusSectors4: uniform (0-velocity tie, limit 1/√2) -> consensus (+1/4, limit 4/√17 > 1/√2)
      (∀ t : ℝ, HasDerivAt q_unif4 (loheRHS (q_unif4 t) (-D_unif4)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_unif4 t) (qBasis 1)) 0 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_unif4 t) (qBasis 1)) 0 0 ∧
      Tendsto (fun t => inner ℝ (q_unif4 t) (qBasis 1)) atTop (nhds (1 / Real.sqrt 2)) ∧
      (∀ t : ℝ, HasDerivAt q_cons (loheRHS (q_cons t) (-D_cons)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_cons t) (qBasis 1)) (1 / 4 : ℝ) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_cons t) (qBasis 1)) (-(1 / 4 : ℝ)) 0 ∧
      Tendsto (fun t => inner ℝ (q_cons t) (qBasis 1)) atTop (nhds (4 / Real.sqrt 17)) ∧
      1 / Real.sqrt 2 < 4 / Real.sqrt 17)) := by
  -- Proof of Part (a)
  have hPartA :
      (∀ p : ℝ,
        maj3Prob p - p = p * (1 - p) * (2 * p - 1) ∧
        maj5Prob p - maj3Prob p = 3 * p ^ 2 * (1 - p) ^ 2 * (2 * p - 1) ∧
        majOddProb 0 p = p ∧
        majOddProb 1 p = maj3Prob p ∧
        majOddProb 2 p = maj5Prob p ∧
        HasDerivAt maj3Prob (6 * p * (1 - p)) p) ∧
      (∀ (k : ℕ) (p : ℝ),
        majOddProb (k + 1) p - majOddProb k p =
          (Nat.choose (2 * k + 1) k : ℝ) * p ^ (k + 1) * (1 - p) ^ (k + 1) * (2 * p - 1) ∧
        majOddProb k (1 - p) = 1 - majOddProb k p ∧
        majOddProb k (1 / 2) = 1 / 2) ∧
      (∀ p : ℝ, 1 / 2 < p → p < 1 →
        p < maj3Prob p ∧ maj3Prob p < maj5Prob p ∧
        1 - maj5Prob p < 1 - maj3Prob p ∧ 1 - maj3Prob p < 1 - p ∧
        ∀ k : ℕ, majOddProb k p < majOddProb (k + 1) p ∧
          1 - majOddProb (k + 1) p < 1 - majOddProb k p) ∧
      (∀ p : ℝ, 0 < p → p < 1 / 2 →
        maj5Prob p < maj3Prob p ∧ maj3Prob p < p ∧
        1 - p < 1 - maj3Prob p ∧ 1 - maj3Prob p < 1 - maj5Prob p ∧
        ∀ k : ℕ, majOddProb (k + 1) p < majOddProb k p ∧
          1 - majOddProb k p < 1 - majOddProb (k + 1) p) ∧
      (HasDerivAt maj3Prob (3 / 2) (1 / 2) ∧
        (1 : ℝ) < 3 / 2 ∧
        maj3Prob (4 / 5) = 112 / 125 ∧
        (4 / 5 : ℝ) < maj3Prob (4 / 5) ∧
        1 - maj3Prob (4 / 5) = 13 / 125 ∧
        1 - maj3Prob (4 / 5) < 1 - (4 / 5 : ℝ) ∧
        maj5Prob (4 / 5) = 2944 / 3125 ∧
        maj3Prob (4 / 5) < maj5Prob (4 / 5) ∧
        1 - maj5Prob (4 / 5) = 181 / 3125 ∧
        1 - maj5Prob (4 / 5) < 1 - maj3Prob (4 / 5)) := by
    refine ⟨fun p => ⟨maj3Prob_sub_self p, maj5Prob_sub_maj3Prob p,
        majOddProb_zero p, majOddProb_one p, majOddProb_two p, maj3Prob_hasDerivAt p⟩,
      fun k p => ⟨majOddProb_step k p, majOddProb_symm k p, majOddProb_half k⟩,
      ?_, ?_, ?_⟩
    · intro p hp1 hp2
      have hp_pos : 0 < p := by linarith
      have h1p_pos : 0 < 1 - p := by linarith
      have h2p_pos : 0 < 2 * p - 1 := by linarith
      have h3 : p < maj3Prob p := by
        have h := maj3Prob_sub_self p
        have hprod : 0 < p * (1 - p) * (2 * p - 1) := mul_pos (mul_pos hp_pos h1p_pos) h2p_pos
        linarith
      have h5 : maj3Prob p < maj5Prob p := by
        have h := maj5Prob_sub_maj3Prob p
        have hprod : 0 < 3 * p ^ 2 * (1 - p) ^ 2 * (2 * p - 1) := by positivity
        linarith
      refine ⟨h3, h5, by linarith, by linarith, fun k => ?_⟩
      have hch_pos : (0 : ℝ) < (Nat.choose (2 * k + 1) k : ℝ) :=
        Nat.cast_pos.mpr (Nat.choose_pos (by omega))
      have hstep := majOddProb_step k p
      have hprod : 0 < (Nat.choose (2 * k + 1) k : ℝ) * p ^ (k + 1) * (1 - p) ^ (k + 1) * (2 * p - 1) :=
        by positivity
      exact ⟨by linarith, by linarith⟩
    · intro p hp0 hp1
      have h1p_pos : 0 < 1 - p := by linarith
      have h2p_neg : 2 * p - 1 < 0 := by linarith
      have h3 : maj3Prob p < p := by
        have h := maj3Prob_sub_self p
        have hprod : p * (1 - p) * (2 * p - 1) < 0 :=
          mul_neg_of_pos_of_neg (mul_pos hp0 h1p_pos) h2p_neg
        linarith
      have h5 : maj5Prob p < maj3Prob p := by
        have h := maj5Prob_sub_maj3Prob p
        have hprod : 3 * p ^ 2 * (1 - p) ^ 2 * (2 * p - 1) < 0 :=
          mul_neg_of_pos_of_neg (by positivity) h2p_neg
        linarith
      refine ⟨h5, h3, by linarith, by linarith, fun k => ?_⟩
      have hch_pos : (0 : ℝ) < (Nat.choose (2 * k + 1) k : ℝ) :=
        Nat.cast_pos.mpr (Nat.choose_pos (by omega))
      have hstep := majOddProb_step k p
      have hprod : (Nat.choose (2 * k + 1) k : ℝ) * p ^ (k + 1) * (1 - p) ^ (k + 1) * (2 * p - 1) < 0 :=
        mul_neg_of_pos_of_neg (by positivity) h2p_neg
      exact ⟨by linarith, by linarith⟩
    · refine ⟨?_, by norm_num, ?_⟩
      · convert maj3Prob_hasDerivAt (1 / 2) using 1; norm_num
      · unfold maj3Prob maj5Prob; norm_num
  -- Proof of Part (b)
  have hperm_tau : ∀ {n : ℕ} (π : Equiv.Perm (Fin n)) (r : ℕ), 1 ≤ n → 2 ≤ r →
      sectorDeterminism π r = 1 ∧ sectorBijectivity π r = 1 ∧ singleSectorTau π r = 1 ∧
      pooledSingleSectorTau π r = 1 := by
    intro n π r hn hr
    have hc := singleSectorTau_char π hn hr
    have htau : singleSectorTau π r = 1 := hc.2.2.2.2.1.mpr π.bijective
    have hpool : pooledSingleSectorTau π r = 1 := hc.2.2.2.2.2.1.mpr π.bijective
    exact ⟨hc.1, by rw [← hc.2.2.2.1, htau], htau, hpool⟩
  have hAB_ne : wrongBijA4 ≠ wrongBijB4 := by
    intro h
    have h1 := congrArg (fun f : Equiv.Perm (Fin 4) => f ⟨1, by decide⟩) h
    revert h1; decide
  have hderA : ∀ x : Fin 4, wrongBijA4 x ≠ truePerm4 x := by intro x; fin_cases x <;> decide
  have hderB : ∀ x : Fin 4, wrongBijB4 x ≠ truePerm4 x := by intro x; fin_cases x <;> decide
  have htau3 : ∀ r : ℕ, 2 ≤ r →
      singleSectorTau truePerm4 r = 1 ∧
      singleSectorTau wrongBijA4 r = 1 ∧
      singleSectorTau wrongBijB4 r = 1 ∧
      pooledSingleSectorTau truePerm4 r = 1 ∧
      pooledSingleSectorTau wrongBijA4 r = 1 ∧
      pooledSingleSectorTau wrongBijB4 r = 1 := fun r hr =>
    ⟨(hperm_tau truePerm4 r (by omega) hr).2.2.1,
     (hperm_tau wrongBijA4 r (by omega) hr).2.2.1,
     (hperm_tau wrongBijB4 r (by omega) hr).2.2.1,
     (hperm_tau truePerm4 r (by omega) hr).2.2.2,
     (hperm_tau wrongBijA4 r (by omega) hr).2.2.2,
     (hperm_tau wrongBijB4 r (by omega) hr).2.2.2⟩
  have hS0_eval :
      let τ_unif : Fin 3 → ℝ := fun s => singleSectorTau (blindSpotSectors3 s) 2
      let S0 := multiSectorSuperpos4 blindSpotSectors3 τ_unif 0
      τ_unif 0 = 1 ∧ τ_unif 1 = 1 ∧ τ_unif 2 = 1 ∧
      τ_unif 0 / (τ_unif 0 + τ_unif 1 + τ_unif 2) = 1 / 3 ∧
      (τ_unif 1 + τ_unif 2) / (τ_unif 0 + τ_unif 1 + τ_unif 2) = 2 / 3 ∧
      dotProduct S0 (stdBasis4 (truePerm4 0)) = 1 ∧
      dotProduct S0 (stdBasis4 (wrongBijA4 0)) = 2 ∧
      dotProduct S0 (stdBasis4 (truePerm4 0)) - dotProduct S0 (stdBasis4 (wrongBijA4 0)) = -1 ∧
      (∀ x : Fin 4, x ≠ 0 →
        let Sx := multiSectorSuperpos4 blindSpotSectors3 τ_unif x
        dotProduct Sx (stdBasis4 (truePerm4 x)) = 1 ∧
        dotProduct Sx (stdBasis4 (wrongBijA4 x)) = 1 ∧
        dotProduct Sx (stdBasis4 (wrongBijB4 x)) = 1) := by
    dsimp only
    have ht0 : singleSectorTau (blindSpotSectors3 0) 2 = 1 := (htau3 2 (by omega)).1
    have ht1 : singleSectorTau (blindSpotSectors3 1) 2 = 1 := (htau3 2 (by omega)).2.1
    have ht2 : singleSectorTau (blindSpotSectors3 2) 2 = 1 := (htau3 2 (by omega)).2.2.1
    have hdot_t : dotProduct (multiSectorSuperpos4 blindSpotSectors3
        (fun s => singleSectorTau (blindSpotSectors3 s) 2) 0) (stdBasis4 (truePerm4 0)) = 1 := by
      rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
      have h0 : blindSpotSectors3 0 0 = truePerm4 0 := rfl
      have h1 : blindSpotSectors3 1 0 ≠ truePerm4 0 := by decide
      have h2 : blindSpotSectors3 2 0 ≠ truePerm4 0 := by decide
      simp only [h0, h1, h2, ↓reduceIte, ht0]
      norm_num
    have hdot_w : dotProduct (multiSectorSuperpos4 blindSpotSectors3
        (fun s => singleSectorTau (blindSpotSectors3 s) 2) 0) (stdBasis4 (wrongBijA4 0)) = 2 := by
      rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
      have h0 : blindSpotSectors3 0 0 ≠ wrongBijA4 0 := by decide
      have h1 : blindSpotSectors3 1 0 = wrongBijA4 0 := rfl
      have h2 : blindSpotSectors3 2 0 = wrongBijA4 0 := by decide
      simp only [h0, h1, h2, ↓reduceIte, ht1, ht2]
      norm_num
    have hties : ∀ x : Fin 4, x ≠ 0 →
        let Sx := multiSectorSuperpos4 blindSpotSectors3
          (fun s => singleSectorTau (blindSpotSectors3 s) 2) x
        dotProduct Sx (stdBasis4 (truePerm4 x)) = 1 ∧
        dotProduct Sx (stdBasis4 (wrongBijA4 x)) = 1 ∧
        dotProduct Sx (stdBasis4 (wrongBijB4 x)) = 1 := by
      intro x hx
      dsimp only
      have hne01 : blindSpotSectors3 1 x ≠ truePerm4 x := hderA x
      have hne02 : blindSpotSectors3 2 x ≠ truePerm4 x := hderB x
      have hne12 : wrongBijB4 x ≠ wrongBijA4 x := by
        fin_cases x
        · exact absurd rfl hx
        · decide
        · decide
        · decide
      refine ⟨?_, ?_, ?_⟩
      · rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
        have h0 : blindSpotSectors3 0 x = truePerm4 x := rfl
        simp only [h0, hne01, hne02, ↓reduceIte, ht0]
        norm_num
      · rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
        have h0 : blindSpotSectors3 0 x ≠ wrongBijA4 x := Ne.symm hne01
        have h1 : blindSpotSectors3 1 x = wrongBijA4 x := rfl
        have h2 : blindSpotSectors3 2 x ≠ wrongBijA4 x := hne12
        simp only [h0, h1, h2, ↓reduceIte, ht1]
        norm_num
      · rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
        have h0 : blindSpotSectors3 0 x ≠ wrongBijB4 x := Ne.symm hne02
        have h1 : blindSpotSectors3 1 x ≠ wrongBijB4 x := Ne.symm hne12
        have h2 : blindSpotSectors3 2 x = wrongBijB4 x := rfl
        simp only [h0, h1, h2, ↓reduceIte, ht2]
        norm_num
    refine ⟨ht0, ht1, ht2, ?_, ?_, hdot_t, hdot_w, by linarith, hties⟩
    · rw [ht0, ht1, ht2]; norm_num
    · rw [ht0, ht1, ht2]; norm_num
  have hPartB :
      (∀ {n : ℕ} (f : Fin n → Fin n) (r : ℕ), 1 ≤ n → 2 ≤ r →
        sectorDeterminism f r = 1 ∧ 0 < sectorBijectivity f r ∧ sectorBijectivity f r ≤ 1 ∧
        singleSectorTau f r = sectorBijectivity f r ∧
        (singleSectorTau f r = 1 ↔ Function.Bijective f) ∧
        (pooledSingleSectorTau f r = 1 ↔ Function.Bijective f) ∧
        0 < pooledSingleSectorTau f r ∧ pooledSingleSectorTau f r ≤ 1) ∧
      (∀ {N n : ℕ} (obs : Fin N → Fin n × Fin n) (i j : Fin N),
        (obs i).1 = (obs j).1 → (obs i).2 ≠ (obs j).2 → obsDeterminism obs < 1) ∧
      (∀ {n : ℕ} (σ π : Equiv.Perm (Fin n)) (r : ℕ), 2 ≤ n → 2 ≤ r →
        (∀ x : Fin n, π x ≠ σ x) →
        sectorDeterminism π r = 1 ∧ sectorBijectivity π r = 1 ∧ singleSectorTau π r = 1 ∧
        pooledSingleSectorTau π r = 1) ∧
      (wrongBijA4 ≠ wrongBijB4 ∧
        (∀ x : Fin 4, wrongBijA4 x ≠ truePerm4 x) ∧
        (∀ x : Fin 4, wrongBijB4 x ≠ truePerm4 x) ∧
        (∀ r : ℕ, 2 ≤ r →
          singleSectorTau truePerm4 r = 1 ∧ singleSectorTau wrongBijA4 r = 1 ∧
          singleSectorTau wrongBijB4 r = 1 ∧
          pooledSingleSectorTau truePerm4 r = 1 ∧ pooledSingleSectorTau wrongBijA4 r = 1 ∧
          pooledSingleSectorTau wrongBijB4 r = 1) ∧
        (let τ_unif : Fin 3 → ℝ := fun s => singleSectorTau (blindSpotSectors3 s) 2
         let S0 := multiSectorSuperpos4 blindSpotSectors3 τ_unif 0
         τ_unif 0 = 1 ∧ τ_unif 1 = 1 ∧ τ_unif 2 = 1 ∧
         τ_unif 0 / (τ_unif 0 + τ_unif 1 + τ_unif 2) = 1 / 3 ∧
         (τ_unif 1 + τ_unif 2) / (τ_unif 0 + τ_unif 1 + τ_unif 2) = 2 / 3 ∧
         dotProduct S0 (stdBasis4 (truePerm4 0)) = 1 ∧
         dotProduct S0 (stdBasis4 (wrongBijA4 0)) = 2 ∧
         dotProduct S0 (stdBasis4 (truePerm4 0)) - dotProduct S0 (stdBasis4 (wrongBijA4 0)) = -1 ∧
         (∀ x : Fin 4, x ≠ 0 →
           let Sx := multiSectorSuperpos4 blindSpotSectors3 τ_unif x
           dotProduct Sx (stdBasis4 (truePerm4 x)) = 1 ∧
           dotProduct Sx (stdBasis4 (wrongBijA4 x)) = 1 ∧
           dotProduct Sx (stdBasis4 (wrongBijB4 x)) = 1))) :=
    ⟨fun f r hn hr => singleSectorTau_char f hn hr,
     fun obs i j hsrc hdst => obsDeterminism_lt_one_of_conflict obs hsrc hdst,
     fun _ π r hn hr _ => hperm_tau π r (by omega) hr,
     ⟨hAB_ne, hderA, hderB, htau3, hS0_eval⟩⟩
  -- Proof of Part (c)
  have hPartC1 : ∀ (r_obs : ℕ) (lam res_true res_A res_B : ℝ),
      2 ≤ r_obs → 0 < lam → 0 ≤ res_true → res_true < res_A → res_true < res_B →
      let τ0 := unifiedSectorTau truePerm4 r_obs lam res_true
      let τ1 := unifiedSectorTau wrongBijA4 r_obs lam res_A
      let τ2 := unifiedSectorTau wrongBijB4 r_obs lam res_B
      let S_uni := multiSectorSuperpos4 blindSpotSectors3 ![τ0, τ1, τ2] 0
      0 < τ1 ∧ 0 < τ2 ∧ τ1 < τ0 ∧ τ2 < τ0 ∧
      (τ1 + τ2 < τ0 →
        dotProduct S_uni (stdBasis4 (wrongBijA4 0)) < dotProduct S_uni (stdBasis4 (truePerm4 0)) ∧
        0 < dotProduct S_uni (stdBasis4 (truePerm4 0)) - dotProduct S_uni (stdBasis4 (wrongBijA4 0))) := by
    intro r_obs lam res_true res_A res_B hr hlam hrt hA hB
    dsimp only
    have ht := htau3 r_obs hr
    have hτ0 : unifiedSectorTau truePerm4 r_obs lam res_true = groundingFactor lam res_true := by
      unfold unifiedSectorTau; rw [ht.1, one_mul]
    have hτ1 : unifiedSectorTau wrongBijA4 r_obs lam res_A = groundingFactor lam res_A := by
      unfold unifiedSectorTau; rw [ht.2.1, one_mul]
    have hτ2 : unifiedSectorTau wrongBijB4 r_obs lam res_B = groundingFactor lam res_B := by
      unfold unifiedSectorTau; rw [ht.2.2.1, one_mul]
    have hd0 : 0 < 1 + lam * res_true ^ 2 := by positivity
    have hd1 : 0 < 1 + lam * res_A ^ 2 := by positivity
    have hd2 : 0 < 1 + lam * res_B ^ 2 := by positivity
    have hlt1 : 1 + lam * res_true ^ 2 < 1 + lam * res_A ^ 2 := by
      have hsq : res_true ^ 2 < res_A ^ 2 := by nlinarith
      nlinarith
    have hlt2 : 1 + lam * res_true ^ 2 < 1 + lam * res_B ^ 2 := by
      have hsq : res_true ^ 2 < res_B ^ 2 := by nlinarith
      nlinarith
    have hpos1 : 0 < unifiedSectorTau wrongBijA4 r_obs lam res_A := by
      rw [hτ1]; unfold groundingFactor; exact div_pos one_pos hd1
    have hpos2 : 0 < unifiedSectorTau wrongBijB4 r_obs lam res_B := by
      rw [hτ2]; unfold groundingFactor; exact div_pos one_pos hd2
    have h1lt0 : unifiedSectorTau wrongBijA4 r_obs lam res_A <
        unifiedSectorTau truePerm4 r_obs lam res_true := by
      rw [hτ1, hτ0]; unfold groundingFactor
      exact one_div_lt_one_div_of_lt hd0 hlt1
    have h2lt0 : unifiedSectorTau wrongBijB4 r_obs lam res_B <
        unifiedSectorTau truePerm4 r_obs lam res_true := by
      rw [hτ2, hτ0]; unfold groundingFactor
      exact one_div_lt_one_div_of_lt hd0 hlt2
    refine ⟨hpos1, hpos2, h1lt0, h2lt0, fun hsum => ?_⟩
    set τ0 := unifiedSectorTau truePerm4 r_obs lam res_true
    set τ1 := unifiedSectorTau wrongBijA4 r_obs lam res_A
    set τ2 := unifiedSectorTau wrongBijB4 r_obs lam res_B
    have hdot_t : dotProduct (multiSectorSuperpos4 blindSpotSectors3 ![τ0, τ1, τ2] 0)
        (stdBasis4 (truePerm4 0)) = τ0 := by
      rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
      have h0 : blindSpotSectors3 0 0 = truePerm4 0 := rfl
      have h1 : blindSpotSectors3 1 0 ≠ truePerm4 0 := by decide
      have h2 : blindSpotSectors3 2 0 ≠ truePerm4 0 := by decide
      simp only [h0, h1, h2, ↓reduceIte, Matrix.cons_val_zero]
      ring
    have hdot_w : dotProduct (multiSectorSuperpos4 blindSpotSectors3 ![τ0, τ1, τ2] 0)
        (stdBasis4 (wrongBijA4 0)) = τ1 + τ2 := by
      rw [dotProduct_multiSectorSuperpos4, Fin.sum_univ_three]
      have h0 : blindSpotSectors3 0 0 ≠ wrongBijA4 0 := by decide
      have h1 : blindSpotSectors3 1 0 = wrongBijA4 0 := rfl
      have h2 : blindSpotSectors3 2 0 = wrongBijA4 0 := by decide
      have hv1 : (![τ0, τ1, τ2] : Fin 3 → ℝ) 1 = τ1 := rfl
      have hv2 : (![τ0, τ1, τ2] : Fin 3 → ℝ) 2 = τ2 := rfl
      simp only [h0, h1, h2, ↓reduceIte, hv1, hv2]
      ring
    rw [hdot_t, hdot_w]
    exact ⟨hsum, by linarith⟩
  have hqb1 : ‖qBasis 1‖ = 1 := norm_qBasis 1
  have hqb2 : ‖qBasis 2‖ = 1 := norm_qBasis 2
  have hqb12 : inner ℝ (qBasis 1) (qBasis 2) = 0 := by simpa using inner_qBasis 1 2
  have hPartC3 : ∀ (w_true w_wrong : ℝ), 0 < w_true → 0 < w_wrong →
      let q := loheTwoTargetCurve (qBasis 1) (qBasis 2) w_true w_wrong
      let D := twoTargetDrive (qBasis 1) (qBasis 2) w_true w_wrong
      q 0 = unbiasedMidQuat (qBasis 1) (qBasis 2) ∧
      (∀ t : ℝ, ‖q t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
      HasDerivAt (fun t => inner ℝ (q t) (qBasis 1)) ((w_true - w_wrong) / 2) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q t) (qBasis 1)) (-((w_true - w_wrong) / 2)) 0 ∧
      Tendsto (fun t => inner ℝ (q t) (qBasis 1)) atTop
        (nhds (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2))) :=
    fun _ _ hwt hww => loheTwoTargetCurve_properties hqb1 hqb2 hqb12 hwt hww
  exact ⟨hPartA, hPartB,
    ⟨hPartC1, consensus_escape_and_failure_converses, hPartC3, lohe_four_regime_escape_instantiation⟩⟩

end EquivarianceBlindSpot

/-! ============================================================================
    SECTION 2 — THEOREM 2: HOMEOSTATIC `h_bar` CASCADE TAIL VS. STORED-FLOOR-DAMPED
    STABILITY, MEAN-BALANCED `g1_eff` INVARIANCE & COMMON-MODE-BLIND `loheRHS` SETTLING
    ============================================================================ -/

section HomeostaticTailStability

/-! ### Part (a) Definitions — `UnconditionalBgHbar` Cascade & Tight-Capacity Pigeonhole Starvation -/

/-- Upper-capped unconditional background EMA update (`d434` `UnconditionalBgHbar` model):
`min hMax ((1 - alpha) * hBar + alpha * bg)`.
Applies the upper ceiling post-EMA; matches `d434_body.py`'s pre-EMA `[h_bar_min, h_bar_max]`
clamp identically whenever `h0 ≤ hMax` and `bg t ∈ [h_bar_min, hMax]` (note that streams with
`bg t > hMax` saturate strictly faster here than under pre-EMA clamping; for `uncondBgHbarTraj`,
the lower bound under `bg t ≥ bg_lo` is proved in Part `(a1)`, while lower-floor invariance
`min h0 hMin ≤ traj t` for the cured trajectories is proved in Parts `(b1)` and `(b3)`). -/
def uncondBgHbarStep (hBar alpha bg hMax : ℝ) : ℝ :=
  min hMax ((1 - alpha) * hBar + alpha * bg)

/-- Discrete trajectory of `uncondBgHbarStep` driven by a background stream `bg : ℕ → ℝ`. -/
def uncondBgHbarTraj (h0 alpha hMax : ℝ) (bg : ℕ → ℝ) : ℕ → ℝ
  | 0 => h0
  | t + 1 => uncondBgHbarStep (uncondBgHbarTraj h0 alpha hMax bg t) alpha (bg t) hMax

/-- Hub Phase-1 familiarity margin `h_hub - hBar`: positive means recognized (no spare recruitment);
negative forces duplicate spare recruitment. -/
def hubPhase1Margin (h_hub hBar : ℝ) : ℝ :=
  h_hub - hBar

/-- Step-level hub Phase-1 duplicate-recruitment indicator: returns `1` iff
`hubPhase1Margin h_hub hBar < 0` (i.e. `hBar > h_hub`, triggering duplicate spare recruitment),
and `0` whenever `0 ≤ hubPhase1Margin h_hub hBar` (recognized without recruitment). -/
noncomputable def hubDupRecruitStep (h_hub hBar : ℝ) : ℕ :=
  open Classical in
  if hubPhase1Margin h_hub hBar < 0 then 1 else 0

/-- Single-step count of stored hubs among `h_hubs : Fin nHub → ℝ` that trigger duplicate spare
recruitment under familiarity baseline `hBar`. -/
noncomputable def hubReRecruitCount {nHub : ℕ} (h_hubs : Fin nHub → ℝ) (hBar : ℝ) : ℕ :=
  ∑ i : Fin nHub, hubDupRecruitStep (h_hubs i) hBar

/-- Cumulative duplicate hub recruits triggered by `h_hubs : Fin nHub → ℝ` across the first `T`
steps `t ∈ {0, ..., T - 1}` of a baseline trajectory `hBarTraj : ℕ → ℝ`. -/
noncomputable def totalHubDupRecruits {nHub : ℕ} (h_hubs : Fin nHub → ℝ)
    (hBarTraj : ℕ → ℝ) (T : ℕ) : ℕ :=
  ∑ t ∈ Finset.range T, hubReRecruitCount h_hubs (hBarTraj t)

/-- Explicit closed-form finite step bound after which `uncondBgHbarTraj` strictly exceeds `h_hub`
under any background stream with lower bound `bg_lo > h_hub` (`hMax > h_hub`, `0 < alpha ≤ 1`). -/
noncomputable def cascadeExceedStep (h0 h_hub bg_lo alpha : ℝ) : ℕ :=
  Nat.floor (Real.log (max 1 ((bg_lo - h0) / (bg_lo - h_hub))) / alpha) + 1

/-- Free register slots remaining in an `M`-register bank after `nHub` hubs plus `kDup` duplicate
hub recruits occupy `min M (nHub + kDup)` slots. -/
def freeSlotsAfterHubs (M nHub kDup : ℕ) : ℕ :=
  M - min M (nHub + kDup)

/-- Number of distinct rare concepts accommodated out of `nRare` in the remaining free slots. -/
def tightRareAccommodated (M nHub nRare kDup : ℕ) : ℕ :=
  min nRare (freeSlotsAfterHubs M nHub kDup)

/-- Number of starved rare concepts out of `nRare` in an `M`-register bank with `kDup` duplicate
hub recruits. -/
def tightRareStarved (M nHub nRare kDup : ℕ) : ℕ :=
  nRare - tightRareAccommodated M nHub nRare kDup

/-! ### Part (b) Definitions — Hard-Capped & `C¹`-Smooth Headroom-Damped Stage `S4` Cures -/

/-- Hard-capped stored-floor-safe `h_bar` update:
`min (min hMax (hFloor - deltaSafe)) ((1 - alpha) * hBar + alpha * bg)`. -/
def dampedSafeBgHbarStep (hBar alpha bg hFloor deltaSafe hMax : ℝ) : ℝ :=
  min (min hMax (hFloor - deltaSafe)) ((1 - alpha) * hBar + alpha * bg)

/-- Discrete trajectory of `dampedSafeBgHbarStep` driven by any background stream `bg : ℕ → ℝ`. -/
def dampedSafeBgHbarTraj (h0 alpha hFloor deltaSafe hMax : ℝ) (bg : ℕ → ℝ) : ℕ → ℝ
  | 0 => h0
  | t + 1 =>
    dampedSafeBgHbarStep (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t)
      alpha (bg t) hFloor deltaSafe hMax

/-- `C¹`-smooth (piecewise `C^∞`) headroom-damped barrier update (Michaelis-Menten harmonic
headroom damping, ZERO hard `min` ceiling clamp): upward innovations `bg > hBar` are `C^∞`-damped
by headroom `hCap - hBar` (right derivative `alpha` at `bg = hBar`), while downward innovations
`bg ≤ hBar` follow linear EMA relaxation (left derivative `alpha` at `bg = hBar`), yielding a
globally continuous first derivative in `bg` with a second-derivative jump `-2*alpha/(hCap - hBar)`
at `bg = hBar`. -/
noncomputable def smoothDampedBgHbarStep (hBar alpha bg hCap : ℝ) : ℝ :=
  hBar + alpha * (hCap - hBar) * max 0 (bg - hBar) / ((hCap - hBar) + max 0 (bg - hBar))
    - alpha * max 0 (hBar - bg)

/-- Exact globally continuous first derivative of `bg ↦ smoothDampedBgHbarStep hBar alpha bg hCap`
(for `hBar < hCap`): equals `alpha` for all `bg ≤ hBar` and
`alpha * (hCap - hBar)^2 / ((hCap - hBar) + (bg - hBar))^2` for all `bg > hBar`, matching at
`bg = hBar` with value `alpha`. -/
noncomputable def smoothDampedBgHbarDeriv (hBar alpha bg hCap : ℝ) : ℝ :=
  alpha * (hCap - hBar) ^ 2 / ((hCap - hBar) + max 0 (bg - hBar)) ^ 2

/-- Discrete trajectory of `smoothDampedBgHbarStep` driven by any background stream `bg : ℕ → ℝ`. -/
noncomputable def smoothDampedBgHbarTraj (h0 alpha hCap : ℝ) (bg : ℕ → ℝ) : ℕ → ℝ
  | 0 => h0
  | t + 1 =>
    smoothDampedBgHbarStep (smoothDampedBgHbarTraj h0 alpha hCap bg t) alpha (bg t) hCap

/-! ### Part (c) Definitions — Mean-Balanced `g1_eff` Invariance & Two-Oscillator `S³` Lohe ODE -/

/-- Effective winning drive `g1_eff = mu + beta * (h1^2 - (h1^2 + h2^2 + E_bg) / M)` in an
`M`-register lateral-inhibition bank (`d434 D6.1`). -/
noncomputable def effWinningDrive (mu beta : ℝ) (M : ℕ) (h1 h2 E_bg : ℝ) : ℝ :=
  mu + beta * (h1 ^ 2 - (h1 ^ 2 + h2 ^ 2 + E_bg) / (M : ℝ))

/-- Effective rival drive `g2_eff = mu + beta * (h2^2 - (h1^2 + h2^2 + E_bg) / M)`. -/
noncomputable def effRivalDrive (mu beta : ℝ) (M : ℕ) (h1 h2 E_bg : ℝ) : ℝ :=
  mu + beta * (h2 ^ 2 - (h1 ^ 2 + h2 ^ 2 + E_bg) / (M : ℝ))

/-- Mean-balanced background energy `E_tot - h1^2 - h2^2` holding total bank energy constant. -/
def balancedBgEnergy (E_tot h1 h2 : ℝ) : ℝ :=
  E_tot - h1 ^ 2 - h2 ^ 2

/-- Explicit `(2 + n_bg)`-register energy profile realizing `balancedBgEnergy` across `n_bg`
uniform non-lighting background registers. -/
noncomputable def balancedRegEnergy (E_tot : ℝ) (n_bg : ℕ) (h1 h2 : ℝ) : Fin (2 + n_bg) → ℝ :=
  fun i =>
    if i.val = 0 then h1 ^ 2
    else if i.val = 1 then h2 ^ 2
    else balancedBgEnergy E_tot h1 h2 / (n_bg : ℝ)

/-- Mean-balanced effective winning drive (`E_bg = balancedBgEnergy E_tot h1 h2`). -/
noncomputable def balancedG1Eff (mu beta E_tot : ℝ) (M : ℕ) (h1 h2 : ℝ) : ℝ :=
  effWinningDrive mu beta M h1 h2 (balancedBgEnergy E_tot h1 h2)

/-- Mean-balanced effective rival drive (`E_bg = balancedBgEnergy E_tot h1 h2`). -/
noncomputable def balancedG2Eff (mu beta E_tot : ℝ) (M : ℕ) (h1 h2 : ℝ) : ℝ :=
  effRivalDrive mu beta M h1 h2 (balancedBgEnergy E_tot h1 h2)

/-- Uncompensated effective winning drive (`E_bg = 0`, `d434` sealed baseline). -/
noncomputable def uncompG1Eff (mu beta : ℝ) (M : ℕ) (h1 h2 : ℝ) : ℝ :=
  effWinningDrive mu beta M h1 h2 0

/-- Uncompensated effective rival drive (`E_bg = 0`, `d434` sealed baseline). -/
noncomputable def uncompG2Eff (mu beta : ℝ) (M : ℕ) (h1 h2 : ℝ) : ℝ :=
  effRivalDrive mu beta M h1 h2 0

/-- Partition function `Z(τ) = p₀ exp(2 τ s₁) + (1 - p₀) exp(2 τ s₂)` for two-oscillator `S³`
competition. -/
noncomputable def twoOscPartition (p₀ s₁ s₂ τ : ℝ) : ℝ :=
  p₀ * Real.exp (2 * τ * s₁) + (1 - p₀) * Real.exp (2 * τ * s₂)

/-- Winner amplitude `a₁(τ) = √p₀ exp(τ s₁) / √Z(τ)` on `S³ ⊂ ℍ`. -/
noncomputable def twoOscAmp1 (p₀ s₁ s₂ τ : ℝ) : ℝ :=
  Real.sqrt p₀ * Real.exp (τ * s₁) / Real.sqrt (twoOscPartition p₀ s₁ s₂ τ)

/-- Rival amplitude `a₂(τ) = √(1 - p₀) exp(τ s₂) / √Z(τ)` on `S³ ⊂ ℍ`. -/
noncomputable def twoOscAmp2 (p₀ s₁ s₂ τ : ℝ) : ℝ :=
  Real.sqrt (1 - p₀) * Real.exp (τ * s₂) / Real.sqrt (twoOscPartition p₀ s₁ s₂ τ)

/-- Exact global continuous-time two-oscillator competition trajectory `⟨a₁(τ), a₂(τ), 0, 0⟩` on
`S³ ⊂ ℍ ≅ SU(2)`. -/
noncomputable def twoOscCompQuat (p₀ s₁ s₂ τ : ℝ) : ℍ :=
  ⟨twoOscAmp1 p₀ s₁ s₂ τ, twoOscAmp2 p₀ s₁ s₂ τ, 0, 0⟩

/-- Exact continuous-time settling horizon `τ_settle(Δ, ε) = log((1 - ε) / ε) / (2 Δ)` to reach
winner squared-amplitude `a₁(τ)^2 = 1 - ε` from balanced initialization `p₀ = 1/2`. -/
noncomputable def twoOscSettleTime (Δ ε : ℝ) : ℝ :=
  Real.log ((1 - ε) / ε) / (2 * Δ)

/-! ### Private Lemmas for Theorem 2 -/

private lemma uncondBgHbarTraj_lower_bound {h0 alpha hMax bg_lo : ℝ} {bg : ℕ → ℝ}
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hbg : ∀ t : ℕ, bg_lo ≤ bg t) (t : ℕ) :
    min hMax (bg_lo - (1 - alpha) ^ t * max 0 (bg_lo - h0)) ≤
      uncondBgHbarTraj h0 alpha hMax bg t := by
  induction t with
  | zero =>
    simp only [uncondBgHbarTraj, pow_zero, one_mul]
    have h1 : bg_lo - max 0 (bg_lo - h0) ≤ h0 := by
      rcases le_total 0 (bg_lo - h0) with h | h
      · rw [max_eq_right h]; linarith
      · rw [max_eq_left h]; linarith
    exact le_trans (min_le_right _ _) h1
  | succ t ih =>
    unfold uncondBgHbarTraj uncondBgHbarStep
    refine le_min ?_ ?_
    · exact min_le_left _ _
    · have h1a : 0 ≤ 1 - alpha := by linarith
      have hstep_ge : (1 - alpha) * min hMax (bg_lo - (1 - alpha) ^ t * max 0 (bg_lo - h0))
          + alpha * bg_lo ≤
          (1 - alpha) * uncondBgHbarTraj h0 alpha hMax bg t + alpha * bg t := by
        nlinarith [ih, hbg t]
      refine le_trans ?_ hstep_ge
      set u := bg_lo - (1 - alpha) ^ t * max 0 (bg_lo - h0)
      have hu_le : u ≤ bg_lo := by
        have hnn : 0 ≤ (1 - alpha) ^ t * max 0 (bg_lo - h0) :=
          mul_nonneg (pow_nonneg h1a t) (le_max_left _ _)
        linarith
      rcases le_total hMax u with hle | hle
      · rw [min_eq_left hle]
        refine le_trans (min_le_left _ _) ?_
        nlinarith [hle, hu_le]
      · rw [min_eq_right hle]
        refine le_trans (min_le_right _ _) ?_
        have hEq : (1 - alpha) * u + alpha * bg_lo =
            bg_lo - (1 - alpha) ^ (t + 1) * max 0 (bg_lo - h0) := by
          simp only [u, pow_succ']; ring
        linarith

private lemma uncondBgHbarTraj_const_eq {h0 alpha hMax bg_c : ℝ}
    (ha1 : alpha ≤ 1) (h0_le : h0 ≤ bg_c) (hbg_le : bg_c ≤ hMax) (t : ℕ) :
    uncondBgHbarTraj h0 alpha hMax (fun _ => bg_c) t = bg_c - (1 - alpha) ^ t * (bg_c - h0) := by
  induction t with
  | zero => simp [uncondBgHbarTraj]
  | succ t ih =>
    unfold uncondBgHbarTraj uncondBgHbarStep
    rw [ih]
    have h1a : 0 ≤ 1 - alpha := by linarith
    have halg : (1 - alpha) * (bg_c - (1 - alpha) ^ t * (bg_c - h0)) + alpha * bg_c =
        bg_c - (1 - alpha) ^ (t + 1) * (bg_c - h0) := by
      rw [pow_succ']; ring
    rw [halg]
    have hle : bg_c - (1 - alpha) ^ (t + 1) * (bg_c - h0) ≤ hMax := by
      have hnn : 0 ≤ (1 - alpha) ^ (t + 1) * (bg_c - h0) :=
        mul_nonneg (pow_nonneg h1a _) (by linarith)
      linarith
    exact min_eq_right hle

private lemma one_sub_pow_le_exp_neg {alpha : ℝ} (ha1 : alpha ≤ 1) (t : ℕ) :
    (1 - alpha) ^ t ≤ Real.exp (-(alpha * (t : ℝ))) := by
  have h1 : 1 - alpha ≤ Real.exp (-alpha) := by
    have h := Real.add_one_le_exp (-alpha)
    linarith
  have hpow := pow_le_pow_left₀ (by linarith) h1 t
  rw [← Real.exp_nat_mul] at hpow
  simpa [mul_comm, mul_neg, neg_mul] using hpow

private lemma uncondBgHbarTraj_exceeds_hub {h0 alpha hMax h_hub bg_lo : ℝ} {bg : ℕ → ℝ}
    (ha0 : 0 < alpha) (ha1 : alpha ≤ 1) (hhub_bg : h_hub < bg_lo) (hhub_max : h_hub < hMax)
    (hbg : ∀ t : ℕ, bg_lo ≤ bg t) {t : ℕ} (ht : cascadeExceedStep h0 h_hub bg_lo alpha ≤ t) :
    h_hub < uncondBgHbarTraj h0 alpha hMax bg t ∧
      hubPhase1Margin h_hub (uncondBgHbarTraj h0 alpha hMax bg t) < 0 := by
  have hlb := uncondBgHbarTraj_lower_bound (h0 := h0) (hMax := hMax) (le_of_lt ha0) ha1 hbg t
  have hgap : 0 < bg_lo - h_hub := by linarith
  have hinner : h_hub < bg_lo - (1 - alpha) ^ t * max 0 (bg_lo - h0) := by
    rcases le_or_gt bg_lo h0 with hle | hlt
    · have hmax0 : max 0 (bg_lo - h0) = 0 := max_eq_left (by linarith)
      rw [hmax0, mul_zero, sub_zero]
      exact hhub_bg
    · have hpos_diff : 0 < bg_lo - h0 := by linarith
      have hmax_pos : max 0 (bg_lo - h0) = bg_lo - h0 := max_eq_right (le_of_lt hpos_diff)
      rw [hmax_pos]
      have ht_gt : Real.log (max 1 ((bg_lo - h0) / (bg_lo - h_hub))) / alpha < (t : ℝ) := by
        have hfl : Real.log (max 1 ((bg_lo - h0) / (bg_lo - h_hub))) / alpha <
            (cascadeExceedStep h0 h_hub bg_lo alpha : ℝ) := by
          unfold cascadeExceedStep
          push_cast
          exact Nat.lt_floor_add_one _
        exact lt_of_lt_of_le hfl (Nat.cast_le.mpr ht)
      have hmul_gt : Real.log (max 1 ((bg_lo - h0) / (bg_lo - h_hub))) < alpha * (t : ℝ) := by
        have h := (div_lt_iff₀ ha0).mp ht_gt
        linarith
      have harg_pos : 0 < max 1 ((bg_lo - h0) / (bg_lo - h_hub)) :=
        lt_of_lt_of_le one_pos (le_max_left _ _)
      have hexp_gt : max 1 ((bg_lo - h0) / (bg_lo - h_hub)) < Real.exp (alpha * (t : ℝ)) := by
        rw [← Real.exp_log harg_pos]
        exact Real.exp_lt_exp.mpr hmul_gt
      have hratio_lt : (bg_lo - h0) / (bg_lo - h_hub) < Real.exp (alpha * (t : ℝ)) :=
        lt_of_le_of_lt (le_max_right _ _) hexp_gt
      have hexp_neg_lt : Real.exp (-(alpha * (t : ℝ))) < (bg_lo - h_hub) / (bg_lo - h0) := by
        rw [Real.exp_neg, inv_eq_one_div, div_lt_div_iff₀ (Real.exp_pos _) hpos_diff]
        have hmul := (div_lt_iff₀ hgap).mp hratio_lt
        linarith
      have hpow_lt : (1 - alpha) ^ t < (bg_lo - h_hub) / (bg_lo - h0) :=
        lt_of_le_of_lt (one_sub_pow_le_exp_neg ha1 t) hexp_neg_lt
      have hprod_lt : (1 - alpha) ^ t * (bg_lo - h0) < bg_lo - h_hub :=
        (lt_div_iff₀ hpos_diff).mp hpow_lt
      linarith
  have hgt : h_hub < uncondBgHbarTraj h0 alpha hMax bg t :=
    lt_of_lt_of_le (lt_min hhub_max hinner) hlb
  exact ⟨hgt, by unfold hubPhase1Margin; linarith⟩

private lemma hubDupRecruitStep_eq_one_of_neg {h_hub hBar : ℝ}
    (hneg : hubPhase1Margin h_hub hBar < 0) :
    hubDupRecruitStep h_hub hBar = 1 := by
  unfold hubDupRecruitStep
  exact if_pos hneg

private lemma hubDupRecruitStep_eq_zero_of_nonneg {h_hub hBar : ℝ}
    (hnn : 0 ≤ hubPhase1Margin h_hub hBar) :
    hubDupRecruitStep h_hub hBar = 0 := by
  unfold hubDupRecruitStep
  exact if_neg (not_lt_of_ge hnn)

private lemma hubReRecruitCount_eq_zero {nHub : ℕ} {h_hubs : Fin nHub → ℝ} {hBar : ℝ}
    (h : ∀ i : Fin nHub, 0 ≤ hubPhase1Margin (h_hubs i) hBar) :
    hubReRecruitCount h_hubs hBar = 0 := by
  unfold hubReRecruitCount
  exact Finset.sum_eq_zero fun i _ => hubDupRecruitStep_eq_zero_of_nonneg (h i)

private lemma totalHubDupRecruits_eq_zero {nHub : ℕ} {h_hubs : Fin nHub → ℝ}
    {hBarTraj : ℕ → ℝ} {T : ℕ}
    (h : ∀ (t : ℕ) (i : Fin nHub), 0 ≤ hubPhase1Margin (h_hubs i) (hBarTraj t)) :
    totalHubDupRecruits h_hubs hBarTraj T = 0 := by
  unfold totalHubDupRecruits
  exact Finset.sum_eq_zero fun t _ => hubReRecruitCount_eq_zero (h t)

private lemma dampedSafeBgHbarTraj_le_cap {h0 alpha hFloor deltaSafe hMax : ℝ} {bg : ℕ → ℝ}
    (h0_le : h0 ≤ min hMax (hFloor - deltaSafe)) (t : ℕ) :
    dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t ≤ min hMax (hFloor - deltaSafe) := by
  cases t with
  | zero => exact h0_le
  | succ t =>
    unfold dampedSafeBgHbarTraj dampedSafeBgHbarStep
    exact min_le_left _ _

private lemma dampedSafeBgHbarTraj_ge_floor {h0 alpha hFloor deltaSafe hMax hMin : ℝ} {bg : ℕ → ℝ}
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (h0_le : h0 ≤ min hMax (hFloor - deltaSafe))
    (hbg : ∀ t : ℕ, hMin ≤ bg t) (t : ℕ) :
    min h0 hMin ≤ dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t := by
  induction t with
  | zero => exact min_le_left _ _
  | succ t ih =>
    unfold dampedSafeBgHbarTraj dampedSafeBgHbarStep
    refine le_min (le_trans (min_le_left _ _) h0_le) ?_
    have hbg_ge : min h0 hMin ≤ bg t := le_trans (min_le_right _ _) (hbg t)
    nlinarith [ih, hbg_ge]

private lemma dampedSafeBgHbarTraj_const_novel {h0 alpha hFloor deltaSafe hMax bg_novel : ℝ}
    (ha1 : alpha ≤ 1)
    (h0_le : h0 ≤ bg_novel) (hbg_le : bg_novel ≤ min hMax (hFloor - deltaSafe)) (t : ℕ) :
    dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) t =
      bg_novel - (1 - alpha) ^ t * (bg_novel - h0) := by
  induction t with
  | zero => simp [dampedSafeBgHbarTraj]
  | succ t ih =>
    unfold dampedSafeBgHbarTraj dampedSafeBgHbarStep
    rw [ih]
    have h1a : 0 ≤ 1 - alpha := by linarith
    have halg : (1 - alpha) * (bg_novel - (1 - alpha) ^ t * (bg_novel - h0)) + alpha * bg_novel =
        bg_novel - (1 - alpha) ^ (t + 1) * (bg_novel - h0) := by
      rw [pow_succ']; ring
    rw [halg]
    have hnn : 0 ≤ (1 - alpha) ^ (t + 1) * (bg_novel - h0) :=
      mul_nonneg (pow_nonneg h1a _) (by linarith)
    exact min_eq_right (by linarith)

private lemma smoothDampedBgHbarStep_lt_cap {hBar alpha bg hCap : ℝ}
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (h_lt : hBar < hCap) :
    smoothDampedBgHbarStep hBar alpha bg hCap < hCap := by
  unfold smoothDampedBgHbarStep
  have hhead : 0 < hCap - hBar := by linarith
  rcases le_or_gt bg hBar with hle | hgt
  · have hm1 : max 0 (bg - hBar) = 0 := max_eq_left (by linarith)
    have hm2 : 0 ≤ max 0 (hBar - bg) := le_max_left _ _
    rw [hm1]
    simp only [mul_zero, zero_div, add_zero]
    nlinarith
  · have hpos : 0 < bg - hBar := by linarith
    have hm1 : max 0 (bg - hBar) = bg - hBar := max_eq_right (le_of_lt hpos)
    have hm2 : max 0 (hBar - bg) = 0 := max_eq_left (by linarith)
    rw [hm1, hm2, mul_zero, sub_zero]
    have hden : 0 < (hCap - hBar) + (bg - hBar) := by linarith
    have hfrac : alpha * (hCap - hBar) * (bg - hBar) / ((hCap - hBar) + (bg - hBar)) < hCap - hBar := by
      rw [div_lt_iff₀ hden]
      have hprod : 0 < (hCap - hBar) * (bg - hBar) := mul_pos hhead hpos
      have hsq : 0 < (hCap - hBar) ^ 2 := sq_pos_of_pos hhead
      nlinarith
    linarith

private lemma smoothDampedBgHbarTraj_lt_cap {h0 alpha hCap : ℝ} {bg : ℕ → ℝ}
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (h0_lt : h0 < hCap) (t : ℕ) :
    smoothDampedBgHbarTraj h0 alpha hCap bg t < hCap := by
  induction t with
  | zero => exact h0_lt
  | succ t ih => exact smoothDampedBgHbarStep_lt_cap ha0 ha1 ih

private lemma smoothDampedBgHbarTraj_ge_floor {h0 alpha hCap hMin : ℝ} {bg : ℕ → ℝ}
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (h0_lt : h0 < hCap)
    (hbg : ∀ t : ℕ, hMin ≤ bg t) (t : ℕ) :
    min h0 hMin ≤ smoothDampedBgHbarTraj h0 alpha hCap bg t := by
  induction t with
  | zero => exact min_le_left _ _
  | succ t ih =>
    unfold smoothDampedBgHbarTraj smoothDampedBgHbarStep
    set x := smoothDampedBgHbarTraj h0 alpha hCap bg t
    have hx_lt : x < hCap := smoothDampedBgHbarTraj_lt_cap ha0 ha1 h0_lt t
    have hhead : 0 < hCap - x := by linarith
    have hbg_ge : min h0 hMin ≤ bg t := le_trans (min_le_right _ _) (hbg t)
    rcases le_or_gt (bg t) x with hle | hgt
    · have hm1 : max 0 (bg t - x) = 0 := max_eq_left (by linarith)
      have hm2 : max 0 (x - bg t) = x - bg t := max_eq_right (by linarith)
      rw [hm1, hm2]
      simp only [mul_zero, zero_div, add_zero]
      nlinarith [ih, hbg_ge]
    · have hm1 : max 0 (bg t - x) = bg t - x := max_eq_right (by linarith)
      have hm2 : max 0 (x - bg t) = 0 := max_eq_left (by linarith)
      rw [hm1, hm2, mul_zero, sub_zero]
      have hinc : 0 ≤ alpha * (hCap - x) * (bg t - x) / ((hCap - x) + (bg t - x)) := by
        apply div_nonneg
        · exact mul_nonneg (mul_nonneg ha0 (le_of_lt hhead)) (by linarith)
        · linarith
      linarith

private lemma smoothDampedBgHbarStep_C1 {hBar alpha hCap : ℝ} (h_lt : hBar < hCap) :
    smoothDampedBgHbarDeriv hBar alpha hBar hCap = alpha ∧
    Continuous (fun bg : ℝ => smoothDampedBgHbarDeriv hBar alpha bg hCap) ∧
    (∀ bg : ℝ, HasDerivAt (fun x : ℝ => smoothDampedBgHbarStep hBar alpha x hCap)
      (smoothDampedBgHbarDeriv hBar alpha bg hCap) bg) := by
  have hH : 0 < hCap - hBar := by linarith
  have hderiv_join : smoothDampedBgHbarDeriv hBar alpha hBar hCap = alpha := by
    unfold smoothDampedBgHbarDeriv
    rw [sub_self, max_self, add_zero]
    exact mul_div_cancel_right₀ alpha (pow_ne_zero 2 hH.ne')
  have hcont : Continuous (fun bg : ℝ => smoothDampedBgHbarDeriv hBar alpha bg hCap) := by
    unfold smoothDampedBgHbarDeriv
    have hden_cont : Continuous (fun bg : ℝ => ((hCap - hBar) + max 0 (bg - hBar)) ^ 2) :=
      (continuous_const.add (continuous_const.max (continuous_id.sub continuous_const))).pow 2
    have hden_ne : ∀ bg : ℝ, ((hCap - hBar) + max 0 (bg - hBar)) ^ 2 ≠ 0 := fun bg => by
      have hm : 0 ≤ max 0 (bg - hBar) := le_max_left _ _
      exact pow_ne_zero 2 (by linarith)
    exact continuous_const.div hden_cont hden_ne
  let gL : ℝ → ℝ := fun x => hBar - alpha * (hBar - x)
  let gR : ℝ → ℝ := fun x => hBar + alpha * (hCap - hBar) * (x - hBar) / ((hCap - hBar) + (x - hBar))
  have hf_le : ∀ {x : ℝ}, x ≤ hBar → smoothDampedBgHbarStep hBar alpha x hCap = gL x := fun {x} hx => by
    unfold smoothDampedBgHbarStep
    simp only [gL, max_eq_left (by linarith : x - hBar ≤ 0), max_eq_right (by linarith : 0 ≤ hBar - x),
      mul_zero, zero_div, add_zero]
  have hf_ge : ∀ {x : ℝ}, hBar ≤ x → smoothDampedBgHbarStep hBar alpha x hCap = gR x := fun {x} hx => by
    unfold smoothDampedBgHbarStep
    simp only [gR, max_eq_right (by linarith : 0 ≤ x - hBar), max_eq_left (by linarith : hBar - x ≤ 0),
      mul_zero, sub_zero]
  have hgL_deriv : ∀ x : ℝ, HasDerivAt gL alpha x := fun x => by
    have hsub : HasDerivAt (fun y : ℝ => hBar - y) (-1) x := by
      simpa using (hasDerivAt_id x).const_sub hBar
    convert (hsub.const_mul alpha).const_sub hBar using 1
    ring
  have hgR_deriv : ∀ {x : ℝ}, hBar ≤ x →
      HasDerivAt gR (alpha * (hCap - hBar) ^ 2 / ((hCap - hBar) + (x - hBar)) ^ 2) x := fun {x} hx => by
    have hD_pos : 0 < (hCap - hBar) + (x - hBar) := by linarith
    have hnum : HasDerivAt (fun y : ℝ => alpha * (hCap - hBar) * (y - hBar))
        (alpha * (hCap - hBar)) x := by
      simpa using ((hasDerivAt_id x).sub_const hBar).const_mul (alpha * (hCap - hBar))
    have hden : HasDerivAt (fun y : ℝ => (hCap - hBar) + (y - hBar)) 1 x :=
      ((hasDerivAt_id x).sub_const hBar).const_add (hCap - hBar)
    have hdiv := hnum.div hden hD_pos.ne'
    convert hdiv.const_add hBar using 1
    field_simp [hD_pos.ne']
    ring
  have hderiv_all : ∀ bg : ℝ, HasDerivAt (fun x : ℝ => smoothDampedBgHbarStep hBar alpha x hCap)
      (smoothDampedBgHbarDeriv hBar alpha bg hCap) bg := fun bg => by
    rcases lt_trichotomy bg hBar with hlt | heq | hgt
    · have heq' : (fun x : ℝ => smoothDampedBgHbarStep hBar alpha x hCap) =ᶠ[nhds bg] gL := by
        filter_upwards [Iio_mem_nhds hlt] with y hy
        exact hf_le (le_of_lt hy)
      have hd : HasDerivAt (fun x : ℝ => smoothDampedBgHbarStep hBar alpha x hCap) alpha bg :=
        (hgL_deriv bg).congr_of_eventuallyEq heq'
      have hval : smoothDampedBgHbarDeriv hBar alpha bg hCap = alpha := by
        unfold smoothDampedBgHbarDeriv
        rw [max_eq_left (by linarith : bg - hBar ≤ 0), add_zero]
        exact mul_div_cancel_right₀ alpha (pow_ne_zero 2 hH.ne')
      rwa [hval]
    · subst heq
      have hL_w : HasDerivWithinAt (fun x : ℝ => smoothDampedBgHbarStep bg alpha x hCap)
          alpha (Set.Iic bg) bg :=
        (hgL_deriv bg).hasDerivWithinAt.congr (fun y hy => hf_le hy) (hf_le le_rfl)
      have hR_at : HasDerivAt gR alpha bg := by
        have hr := hgR_deriv (le_refl bg)
        rwa [sub_self, add_zero, mul_div_cancel_right₀ alpha (pow_ne_zero 2 hH.ne')] at hr
      have hR_w : HasDerivWithinAt (fun x : ℝ => smoothDampedBgHbarStep bg alpha x hCap)
          alpha (Set.Ici bg) bg :=
        hR_at.hasDerivWithinAt.congr (fun y hy => hf_ge hy) (hf_ge le_rfl)
      have huniv : HasDerivWithinAt (fun x : ℝ => smoothDampedBgHbarStep bg alpha x hCap)
          alpha Set.univ bg := by
        rw [← Set.Iic_union_Ici]
        exact hL_w.union hR_w
      rw [hderiv_join]
      exact hasDerivWithinAt_univ.mp huniv
    · have heq : (fun x : ℝ => smoothDampedBgHbarStep hBar alpha x hCap) =ᶠ[nhds bg] gR := by
        filter_upwards [Ioi_mem_nhds hgt] with y hy
        exact hf_ge (le_of_lt hy)
      have hd := (hgR_deriv (le_of_lt hgt)).congr_of_eventuallyEq heq
      have hval : smoothDampedBgHbarDeriv hBar alpha bg hCap =
          alpha * (hCap - hBar) ^ 2 / ((hCap - hBar) + (bg - hBar)) ^ 2 := by
        unfold smoothDampedBgHbarDeriv
        rw [max_eq_right (by linarith : 0 ≤ bg - hBar)]
      rwa [hval]
  exact ⟨hderiv_join, hcont, hderiv_all⟩

private lemma smoothDampedBgHbarTraj_novel_ascent {h0 alpha hCap bg_novel : ℝ}
    (ha0 : 0 < alpha) (ha1 : alpha ≤ 1) (h0_bg : h0 < bg_novel) (hbg_cap : bg_novel < hCap) :
    let q := 1 - alpha * (hCap - bg_novel) / (hCap - h0)
    (0 ≤ q ∧ q < 1) ∧
    (∀ t : ℕ,
      h0 ≤ smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t ∧
      smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t <
        smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) (t + 1) ∧
      smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t < bg_novel ∧
      bg_novel - smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t ≤
        q ^ t * (bg_novel - h0)) ∧
    Tendsto (smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel)) atTop (nhds bg_novel) := by
  dsimp only
  set q := 1 - alpha * (hCap - bg_novel) / (hCap - h0)
  have hgap_tot : 0 < hCap - h0 := by linarith
  have hq_lt1 : q < 1 := by
    have hpos : 0 < alpha * (hCap - bg_novel) / (hCap - h0) :=
      div_pos (mul_pos ha0 (by linarith)) hgap_tot
    linarith
  have hq_nn : 0 ≤ q := by
    have hle : alpha * (hCap - bg_novel) / (hCap - h0) ≤ 1 := by
      rw [div_le_one hgap_tot]
      nlinarith
    linarith
  have hinv : ∀ t : ℕ,
      h0 ≤ smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t ∧
      smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t < bg_novel ∧
      bg_novel - smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t ≤
        q ^ t * (bg_novel - h0) := by
    intro t
    induction t with
    | zero =>
      simp only [smoothDampedBgHbarTraj, pow_zero, one_mul]
      exact ⟨le_refl _, h0_bg, le_refl _⟩
    | succ t ih =>
      obtain ⟨hge, hlt, hcon⟩ := ih
      set x := smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t
      have hx_lt_cap : x < hCap := lt_trans hlt hbg_cap
      have hhead : 0 < hCap - x := by linarith
      have hdiff : 0 < bg_novel - x := by linarith
      have hden : 0 < (hCap - x) + (bg_novel - x) := by linarith
      have hstep_eq : smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) (t + 1) =
          x + alpha * (hCap - x) * (bg_novel - x) / ((hCap - x) + (bg_novel - x)) := by
        unfold smoothDampedBgHbarTraj smoothDampedBgHbarStep
        change x + alpha * (hCap - x) * max 0 (bg_novel - x) /
            ((hCap - x) + max 0 (bg_novel - x)) - alpha * max 0 (x - bg_novel) = _
        rw [max_eq_right (le_of_lt hdiff), max_eq_left (by linarith : x - bg_novel ≤ 0)]
        ring
      have hinc_pos : 0 < alpha * (hCap - x) * (bg_novel - x) / ((hCap - x) + (bg_novel - x)) := by
        positivity
      have hinc_lt : alpha * (hCap - x) * (bg_novel - x) / ((hCap - x) + (bg_novel - x)) < bg_novel - x := by
        rw [div_lt_iff₀ hden]
        have hprod : 0 < (hCap - x) * (bg_novel - x) := mul_pos hhead hdiff
        have hsq : 0 < (bg_novel - x) ^ 2 := sq_pos_of_pos hdiff
        nlinarith
      have hratio_ge : (hCap - bg_novel) / (hCap - h0) ≤
          (hCap - x) / ((hCap - x) + (bg_novel - x)) := by
        rw [div_le_div_iff₀ hgap_tot hden]
        have hmul : (hCap - bg_novel) * ((hCap - x) + (bg_novel - x)) ≤
            (hCap - x) * (hCap - h0) := by
          nlinarith [sq_nonneg (bg_novel - x), mul_nonneg (le_of_lt hhead) (by linarith : 0 ≤ x - h0)]
        exact hmul
      have hcon1 : bg_novel - (x + alpha * (hCap - x) * (bg_novel - x) / ((hCap - x) + (bg_novel - x)))
          ≤ q * (bg_novel - x) := by
        have hrew : bg_novel - (x + alpha * (hCap - x) * (bg_novel - x) / ((hCap - x) + (bg_novel - x)))
            = (1 - alpha * ((hCap - x) / ((hCap - x) + (bg_novel - x)))) * (bg_novel - x) := by
          field_simp [hden.ne']; ring
        rw [hrew]
        have hq_ge : 1 - alpha * ((hCap - x) / ((hCap - x) + (bg_novel - x))) ≤ q := by
          have : alpha * ((hCap - bg_novel) / (hCap - h0)) ≤
              alpha * ((hCap - x) / ((hCap - x) + (bg_novel - x))) :=
            mul_le_mul_of_nonneg_left hratio_ge (le_of_lt ha0)
          simp only [q]
          linarith [mul_div_assoc alpha (hCap - bg_novel) (hCap - h0)]
        exact mul_le_mul_of_nonneg_right hq_ge (le_of_lt hdiff)
      rw [hstep_eq]
      refine ⟨by linarith, by linarith, ?_⟩
      calc bg_novel - (x + alpha * (hCap - x) * (bg_novel - x) / ((hCap - x) + (bg_novel - x)))
          ≤ q * (bg_novel - x) := hcon1
        _ ≤ q * (q ^ t * (bg_novel - h0)) := mul_le_mul_of_nonneg_left hcon hq_nn
        _ = q ^ (t + 1) * (bg_novel - h0) := by rw [pow_succ']; ring
  have hstep_strict : ∀ t : ℕ,
      smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t <
        smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) (t + 1) := fun t => by
    obtain ⟨_, hlt, _⟩ := hinv t
    set x := smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t
    have hhead : 0 < hCap - x := by linarith
    have hdiff : 0 < bg_novel - x := by linarith
    unfold smoothDampedBgHbarTraj smoothDampedBgHbarStep
    change x < x + alpha * (hCap - x) * max 0 (bg_novel - x) /
        ((hCap - x) + max 0 (bg_novel - x)) - alpha * max 0 (x - bg_novel)
    rw [max_eq_right (le_of_lt hdiff), max_eq_left (by linarith : x - bg_novel ≤ 0), mul_zero, sub_zero]
    have hpos : 0 < alpha * (hCap - x) * (bg_novel - x) / ((hCap - x) + (bg_novel - x)) := by positivity
    linarith
  have htend : Tendsto (smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel)) atTop (nhds bg_novel) := by
    rw [tendsto_iff_norm_sub_tendsto_zero]
    refine squeeze_zero_norm' (a := fun t => q ^ t * (bg_novel - h0)) ?_ ?_
    · exact Eventually.of_forall fun t => by
        obtain ⟨_, hlt, hcon⟩ := hinv t
        rw [Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _), Real.norm_eq_abs,
          abs_of_neg (by linarith :
            smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t - bg_novel < 0)]
        linarith
    · simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hq_nn hq_lt1).mul_const (bg_novel - h0)
  exact ⟨⟨hq_nn, hq_lt1⟩, fun t => ⟨(hinv t).1, hstep_strict t, (hinv t).2.1, (hinv t).2.2⟩, htend⟩

private lemma loheRHS_diagDrive_shift_invariance (s : Fin 4 → ℝ) (c : ℝ) {q : ℍ} (hq : ‖q‖ = 1) :
    loheRHS q (-diagDriveQuat (fun i => s i - c) q) = loheRHS q (-diagDriveQuat s q) := by
  have hshift : diagDriveQuat (fun i => s i - c) q = diagDriveQuat s q - c • q := by
    ext <;> simp [diagDriveQuat] <;> ring
  rw [loheRHS_neg_drive hq, loheRHS_neg_drive hq, hshift]
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
  rw [inner_sub_left, real_inner_smul_left, hqq, mul_one, sub_smul]
  abel

private lemma twoOscPartition_pos {p₀ : ℝ} (hp0 : 0 < p₀) (hp1 : p₀ < 1) (s₁ s₂ τ : ℝ) :
    0 < twoOscPartition p₀ s₁ s₂ τ := by
  unfold twoOscPartition
  have h1 : 0 < p₀ * Real.exp (2 * τ * s₁) := mul_pos hp0 (Real.exp_pos _)
  have h2 : 0 < (1 - p₀) * Real.exp (2 * τ * s₂) := mul_pos (by linarith) (Real.exp_pos _)
  linarith

private lemma twoOscCompQuat_properties {p₀ : ℝ} (hp0 : 0 < p₀) (hp1 : p₀ < 1) (s₁ s₂ c s_bg : ℝ) :
    (∀ τ : ℝ, twoOscCompQuat p₀ (s₁ + c) (s₂ + c) τ = twoOscCompQuat p₀ s₁ s₂ τ) ∧
    (∀ τ : ℝ, ‖twoOscCompQuat p₀ s₁ s₂ τ‖ = 1) ∧
    (∀ τ : ℝ,
      loheRHS (twoOscCompQuat p₀ s₁ s₂ τ)
        (-diagDriveQuat ![s₁ - c, s₂ - c, s_bg, s_bg] (twoOscCompQuat p₀ s₁ s₂ τ)) =
      (s₁ - s₂) • ⟨twoOscAmp1 p₀ s₁ s₂ τ * (twoOscAmp2 p₀ s₁ s₂ τ) ^ 2,
        -(twoOscAmp2 p₀ s₁ s₂ τ * (twoOscAmp1 p₀ s₁ s₂ τ) ^ 2), 0, 0⟩) ∧
    (∀ τ : ℝ,
      ‖loheRHS (twoOscCompQuat p₀ s₁ s₂ τ)
        (-diagDriveQuat ![s₁ - c, s₂ - c, s_bg, s_bg] (twoOscCompQuat p₀ s₁ s₂ τ))‖ =
      |s₁ - s₂| * (twoOscAmp1 p₀ s₁ s₂ τ * twoOscAmp2 p₀ s₁ s₂ τ)) ∧
    (∀ τ : ℝ,
      HasDerivAt (twoOscCompQuat p₀ s₁ s₂)
        (loheRHS (twoOscCompQuat p₀ s₁ s₂ τ)
          (-diagDriveQuat ![s₁ - c, s₂ - c, s_bg, s_bg] (twoOscCompQuat p₀ s₁ s₂ τ))) τ) ∧
    (∀ τ : ℝ,
      HasDerivAt (fun t => (twoOscCompQuat p₀ s₁ s₂ t).re ^ 2 - (twoOscCompQuat p₀ s₁ s₂ t).imI ^ 2)
        (4 * (s₁ - s₂) * (twoOscCompQuat p₀ s₁ s₂ τ).re ^ 2 * (twoOscCompQuat p₀ s₁ s₂ τ).imI ^ 2) τ) ∧
    (∀ τ : ℝ,
      HasDerivAt (fun t => twoOscMotherEnergy s₁ s₂ (twoOscCompQuat p₀ s₁ s₂ t))
        (-((s₁ - s₂) ^ 2 * (twoOscCompQuat p₀ s₁ s₂ τ).re ^ 2 * (twoOscCompQuat p₀ s₁ s₂ τ).imI ^ 2)) τ) := by
  have hZpos : ∀ τ : ℝ, 0 < twoOscPartition p₀ s₁ s₂ τ := twoOscPartition_pos hp0 hp1 s₁ s₂
  have hsq_sum : ∀ τ : ℝ, (twoOscAmp1 p₀ s₁ s₂ τ) ^ 2 + (twoOscAmp2 p₀ s₁ s₂ τ) ^ 2 = 1 := fun τ => by
    unfold twoOscAmp1 twoOscAmp2
    have hZp := hZpos τ
    rw [div_pow, div_pow, mul_pow, mul_pow,
      Real.sq_sqrt (le_of_lt hp0), Real.sq_sqrt (by linarith : 0 ≤ 1 - p₀),
      Real.sq_sqrt (le_of_lt hZp), ← Real.exp_nat_mul, ← Real.exp_nat_mul]
    rw [show (2 : ℕ) * (τ * s₁) = 2 * τ * s₁ by push_cast; ring,
      show (2 : ℕ) * (τ * s₂) = 2 * τ * s₂ by push_cast; ring, ← add_div]
    exact div_self hZp.ne'
  have hshift : ∀ τ : ℝ, twoOscCompQuat p₀ (s₁ + c) (s₂ + c) τ = twoOscCompQuat p₀ s₁ s₂ τ := fun τ => by
    have hZshift : twoOscPartition p₀ (s₁ + c) (s₂ + c) τ =
        Real.exp (2 * τ * c) * twoOscPartition p₀ s₁ s₂ τ := by
      unfold twoOscPartition
      rw [show 2 * τ * (s₁ + c) = 2 * τ * c + 2 * τ * s₁ by ring,
        show 2 * τ * (s₂ + c) = 2 * τ * c + 2 * τ * s₂ by ring,
        Real.exp_add, Real.exp_add]
      ring
    have hsqrt_exp : Real.sqrt (Real.exp (2 * τ * c)) = Real.exp (τ * c) := by
      rw [show 2 * τ * c = (τ * c) + (τ * c) by ring, Real.exp_add,
        Real.sqrt_mul_self (le_of_lt (Real.exp_pos _))]
    ext
    · simp only [twoOscCompQuat, twoOscAmp1, hZshift,
        Real.sqrt_mul (le_of_lt (Real.exp_pos _)), hsqrt_exp]
      rw [show τ * (s₁ + c) = τ * c + τ * s₁ by ring, Real.exp_add]
      have he : Real.exp (τ * c) ≠ 0 := (Real.exp_pos _).ne'
      field_simp [he]
    · simp only [twoOscCompQuat, twoOscAmp2, hZshift,
        Real.sqrt_mul (le_of_lt (Real.exp_pos _)), hsqrt_exp]
      rw [show τ * (s₂ + c) = τ * c + τ * s₂ by ring, Real.exp_add]
      have he : Real.exp (τ * c) ≠ 0 := (Real.exp_pos _).ne'
      field_simp [he]
    · rfl
    · rfl
  have hnorm : ∀ τ : ℝ, ‖twoOscCompQuat p₀ s₁ s₂ τ‖ = 1 := fun τ => by
    have hsq : ‖twoOscCompQuat p₀ s₁ s₂ τ‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
      simp [twoOscCompQuat]
      have h := hsq_sum τ
      nlinarith
    nlinarith [norm_nonneg (twoOscCompQuat p₀ s₁ s₂ τ)]
  have hrhs_eq : ∀ τ : ℝ,
      loheRHS (twoOscCompQuat p₀ s₁ s₂ τ)
        (-diagDriveQuat ![s₁ - c, s₂ - c, s_bg, s_bg] (twoOscCompQuat p₀ s₁ s₂ τ)) =
      (s₁ - s₂) • ⟨twoOscAmp1 p₀ s₁ s₂ τ * (twoOscAmp2 p₀ s₁ s₂ τ) ^ 2,
        -(twoOscAmp2 p₀ s₁ s₂ τ * (twoOscAmp1 p₀ s₁ s₂ τ) ^ 2), 0, 0⟩ := fun τ => by
    rw [loheRHS_neg_drive (hnorm τ)]
    have hss := hsq_sum τ
    set a1 := twoOscAmp1 p₀ s₁ s₂ τ
    set a2 := twoOscAmp2 p₀ s₁ s₂ τ
    ext
    · simp [twoOscCompQuat, diagDriveQuat, Quaternion.inner_def]
      change (s₁ - c) * a1 - ((s₁ - c) * a1 * a1 + (s₂ - c) * a2 * a2) * a1 = (s₁ - s₂) * (a1 * a2 ^ 2)
      linear_combination -(s₁ - c) * a1 * hss
    · simp [twoOscCompQuat, diagDriveQuat, Quaternion.inner_def]
      change (s₂ - c) * a2 - ((s₁ - c) * a1 * a1 + (s₂ - c) * a2 * a2) * a2 = -((s₁ - s₂) * (a2 * a1 ^ 2))
      linear_combination -(s₂ - c) * a2 * hss
    · simp [twoOscCompQuat, diagDriveQuat]
    · simp [twoOscCompQuat, diagDriveQuat]
  have hrhs_norm : ∀ τ : ℝ,
      ‖loheRHS (twoOscCompQuat p₀ s₁ s₂ τ)
        (-diagDriveQuat ![s₁ - c, s₂ - c, s_bg, s_bg] (twoOscCompQuat p₀ s₁ s₂ τ))‖ =
      |s₁ - s₂| * (twoOscAmp1 p₀ s₁ s₂ τ * twoOscAmp2 p₀ s₁ s₂ τ) := fun τ => by
    rw [hrhs_eq τ, norm_smul, Real.norm_eq_abs]
    congr 1
    set a1 := twoOscAmp1 p₀ s₁ s₂ τ
    set a2 := twoOscAmp2 p₀ s₁ s₂ τ
    let w : ℍ := ⟨a1 * a2 ^ 2, -(a2 * a1 ^ 2), 0, 0⟩
    change ‖w‖ = a1 * a2
    have ha1_pos : 0 < a1 := div_pos (mul_pos (Real.sqrt_pos.mpr hp0) (Real.exp_pos _))
      (Real.sqrt_pos.mpr (hZpos τ))
    have ha2_pos : 0 < a2 := div_pos (mul_pos (Real.sqrt_pos.mpr (by linarith)) (Real.exp_pos _))
      (Real.sqrt_pos.mpr (hZpos τ))
    have hsq : ‖w‖ ^ 2 = (a1 * a2) ^ 2 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
      simp [w]
      have hss := hsq_sum τ
      linear_combination (a1 ^ 2 * a2 ^ 2) * hss
    nlinarith [norm_nonneg w, mul_pos ha1_pos ha2_pos]
  have hZ_deriv : ∀ τ : ℝ, HasDerivAt (twoOscPartition p₀ s₁ s₂)
      (2 * s₁ * (p₀ * Real.exp (2 * τ * s₁)) + 2 * s₂ * ((1 - p₀) * Real.exp (2 * τ * s₂))) τ := fun τ => by
    unfold twoOscPartition
    have h1 : HasDerivAt (fun t : ℝ => p₀ * Real.exp (2 * t * s₁))
        (p₀ * (Real.exp (2 * τ * s₁) * (2 * s₁))) τ := by
      have hm : HasDerivAt (fun t : ℝ => 2 * t * s₁) (2 * s₁) τ := by
        simpa [mul_comm, mul_assoc] using ((hasDerivAt_id τ).const_mul 2).mul_const s₁
      exact (hm.exp).const_mul p₀
    have h2 : HasDerivAt (fun t : ℝ => (1 - p₀) * Real.exp (2 * t * s₂))
        ((1 - p₀) * (Real.exp (2 * τ * s₂) * (2 * s₂))) τ := by
      have hm : HasDerivAt (fun t : ℝ => 2 * t * s₂) (2 * s₂) τ := by
        simpa [mul_comm, mul_assoc] using ((hasDerivAt_id τ).const_mul 2).mul_const s₂
      exact (hm.exp).const_mul (1 - p₀)
    convert h1.add h2 using 1
    ring
  have ha1_deriv : ∀ τ : ℝ, HasDerivAt (twoOscAmp1 p₀ s₁ s₂)
      ((s₁ - s₂) * twoOscAmp1 p₀ s₁ s₂ τ * (twoOscAmp2 p₀ s₁ s₂ τ) ^ 2) τ := fun τ => by
    have hZp := hZpos τ
    have hsqZ_pos : 0 < Real.sqrt (twoOscPartition p₀ s₁ s₂ τ) := Real.sqrt_pos.mpr hZp
    have hnum : HasDerivAt (fun t : ℝ => Real.sqrt p₀ * Real.exp (t * s₁))
        (Real.sqrt p₀ * (Real.exp (τ * s₁) * s₁)) τ := by
      have hm : HasDerivAt (fun t : ℝ => t * s₁) s₁ τ := by
        simpa using (hasDerivAt_id τ).mul_const s₁
      exact (hm.exp).const_mul (Real.sqrt p₀)
    have hden : HasDerivAt (fun t : ℝ => Real.sqrt (twoOscPartition p₀ s₁ s₂ t))
        ((2 * s₁ * (p₀ * Real.exp (2 * τ * s₁)) + 2 * s₂ * ((1 - p₀) * Real.exp (2 * τ * s₂))) /
          (2 * Real.sqrt (twoOscPartition p₀ s₁ s₂ τ))) τ :=
      (hZ_deriv τ).sqrt hZp.ne'
    have hdiv := hnum.div hden hsqZ_pos.ne'
    convert hdiv using 1
    unfold twoOscAmp1 twoOscAmp2
    have he1 : Real.exp (2 * τ * s₁) = Real.exp (τ * s₁) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have he2 : Real.exp (2 * τ * s₂) = Real.exp (τ * s₂) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have hsqZ : Real.sqrt (twoOscPartition p₀ s₁ s₂ τ) ^ 2 = twoOscPartition p₀ s₁ s₂ τ :=
      Real.sq_sqrt (le_of_lt hZp)
    have hsq1p : Real.sqrt (1 - p₀) ^ 2 = 1 - p₀ := Real.sq_sqrt (by linarith)
    have hZdef : twoOscPartition p₀ s₁ s₂ τ =
        p₀ * Real.exp (τ * s₁) ^ 2 + (1 - p₀) * Real.exp (τ * s₂) ^ 2 := by
      unfold twoOscPartition; rw [he1, he2]
    rw [he1, he2, div_pow, mul_pow, hsq1p, hsqZ]
    have hZne : twoOscPartition p₀ s₁ s₂ τ ≠ 0 := hZp.ne'
    field_simp [hsqZ_pos.ne', hZne]
    rw [hsqZ, hZdef, show τ * s₁ = s₁ * τ by ring, show τ * s₂ = s₂ * τ by ring]
    ring
  have ha2_deriv : ∀ τ : ℝ, HasDerivAt (twoOscAmp2 p₀ s₁ s₂)
      (-((s₁ - s₂) * twoOscAmp2 p₀ s₁ s₂ τ * (twoOscAmp1 p₀ s₁ s₂ τ) ^ 2)) τ := fun τ => by
    have hZp := hZpos τ
    have hsqZ_pos : 0 < Real.sqrt (twoOscPartition p₀ s₁ s₂ τ) := Real.sqrt_pos.mpr hZp
    have hnum : HasDerivAt (fun t : ℝ => Real.sqrt (1 - p₀) * Real.exp (t * s₂))
        (Real.sqrt (1 - p₀) * (Real.exp (τ * s₂) * s₂)) τ := by
      have hm : HasDerivAt (fun t : ℝ => t * s₂) s₂ τ := by
        simpa using (hasDerivAt_id τ).mul_const s₂
      exact (hm.exp).const_mul (Real.sqrt (1 - p₀))
    have hden : HasDerivAt (fun t : ℝ => Real.sqrt (twoOscPartition p₀ s₁ s₂ t))
        ((2 * s₁ * (p₀ * Real.exp (2 * τ * s₁)) + 2 * s₂ * ((1 - p₀) * Real.exp (2 * τ * s₂))) /
          (2 * Real.sqrt (twoOscPartition p₀ s₁ s₂ τ))) τ :=
      (hZ_deriv τ).sqrt hZp.ne'
    have hdiv := hnum.div hden hsqZ_pos.ne'
    convert hdiv using 1
    unfold twoOscAmp1 twoOscAmp2
    have he1 : Real.exp (2 * τ * s₁) = Real.exp (τ * s₁) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have he2 : Real.exp (2 * τ * s₂) = Real.exp (τ * s₂) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have hsqZ : Real.sqrt (twoOscPartition p₀ s₁ s₂ τ) ^ 2 = twoOscPartition p₀ s₁ s₂ τ :=
      Real.sq_sqrt (le_of_lt hZp)
    have hsqp : Real.sqrt p₀ ^ 2 = p₀ := Real.sq_sqrt (le_of_lt hp0)
    have hZdef : twoOscPartition p₀ s₁ s₂ τ =
        p₀ * Real.exp (τ * s₁) ^ 2 + (1 - p₀) * Real.exp (τ * s₂) ^ 2 := by
      unfold twoOscPartition; rw [he1, he2]
    rw [he1, he2, div_pow, mul_pow, hsqp, hsqZ]
    have hZne : twoOscPartition p₀ s₁ s₂ τ ≠ 0 := hZp.ne'
    field_simp [hsqZ_pos.ne', hZne]
    rw [hsqZ, hZdef, show τ * s₁ = s₁ * τ by ring, show τ * s₂ = s₂ * τ by ring]
    ring
  have hode : ∀ τ : ℝ, HasDerivAt (twoOscCompQuat p₀ s₁ s₂)
      (loheRHS (twoOscCompQuat p₀ s₁ s₂ τ)
        (-diagDriveQuat ![s₁ - c, s₂ - c, s_bg, s_bg] (twoOscCompQuat p₀ s₁ s₂ τ))) τ := fun τ => by
    have hsum := ((ha1_deriv τ).smul_const (1 : ℍ)).add ((ha2_deriv τ).smul_const SpineSU2.qI)
    have hfun : ((fun t : ℝ => twoOscAmp1 p₀ s₁ s₂ t • (1 : ℍ)) +
        fun t : ℝ => twoOscAmp2 p₀ s₁ s₂ t • SpineSU2.qI) = twoOscCompQuat p₀ s₁ s₂ := by
      funext t; ext <;> simp [twoOscCompQuat, SpineSU2.qI]
    rw [hfun] at hsum
    rw [hrhs_eq τ]
    convert hsum using 1
    ext <;> simp [SpineSU2.qI] <;> ring
  have hgap_deriv : ∀ τ : ℝ,
      HasDerivAt (fun t => (twoOscCompQuat p₀ s₁ s₂ t).re ^ 2 - (twoOscCompQuat p₀ s₁ s₂ t).imI ^ 2)
        (4 * (s₁ - s₂) * (twoOscCompQuat p₀ s₁ s₂ τ).re ^ 2 * (twoOscCompQuat p₀ s₁ s₂ τ).imI ^ 2) τ := fun τ => by
    have hd1 : HasDerivAt (fun t => twoOscAmp1 p₀ s₁ s₂ t ^ 2)
        (2 * twoOscAmp1 p₀ s₁ s₂ τ * ((s₁ - s₂) * twoOscAmp1 p₀ s₁ s₂ τ * (twoOscAmp2 p₀ s₁ s₂ τ) ^ 2)) τ := by
      convert (ha1_deriv τ).pow 2 using 1
      norm_num
    have hd2 : HasDerivAt (fun t => twoOscAmp2 p₀ s₁ s₂ t ^ 2)
        (2 * twoOscAmp2 p₀ s₁ s₂ τ * (-((s₁ - s₂) * twoOscAmp2 p₀ s₁ s₂ τ * (twoOscAmp1 p₀ s₁ s₂ τ) ^ 2))) τ := by
      convert (ha2_deriv τ).pow 2 using 1
      norm_num
    convert hd1.sub hd2 using 1
    simp only [twoOscCompQuat]
    ring
  have henergy_deriv : ∀ τ : ℝ,
      HasDerivAt (fun t => twoOscMotherEnergy s₁ s₂ (twoOscCompQuat p₀ s₁ s₂ t))
        (-((s₁ - s₂) ^ 2 * (twoOscCompQuat p₀ s₁ s₂ τ).re ^ 2 * (twoOscCompQuat p₀ s₁ s₂ τ).imI ^ 2)) τ := fun τ => by
    have hfun : (fun t => twoOscMotherEnergy s₁ s₂ (twoOscCompQuat p₀ s₁ s₂ t)) =
        fun t => -(1 / 2 : ℝ) * (s₁ * twoOscAmp1 p₀ s₁ s₂ t ^ 2 + s₂ * twoOscAmp2 p₀ s₁ s₂ t ^ 2) :=
      funext fun t => by rw [twoOscMotherEnergy_eq]; rfl
    rw [hfun]
    have hd1p : HasDerivAt (fun t => twoOscAmp1 p₀ s₁ s₂ t ^ 2)
        (2 * twoOscAmp1 p₀ s₁ s₂ τ * ((s₁ - s₂) * twoOscAmp1 p₀ s₁ s₂ τ * (twoOscAmp2 p₀ s₁ s₂ τ) ^ 2)) τ := by
      convert (ha1_deriv τ).pow 2 using 1
      norm_num
    have hd2p : HasDerivAt (fun t => twoOscAmp2 p₀ s₁ s₂ t ^ 2)
        (2 * twoOscAmp2 p₀ s₁ s₂ τ * (-((s₁ - s₂) * twoOscAmp2 p₀ s₁ s₂ τ * (twoOscAmp1 p₀ s₁ s₂ τ) ^ 2))) τ := by
      convert (ha2_deriv τ).pow 2 using 1
      norm_num
    have hd1 := hd1p.const_mul s₁
    have hd2 := hd2p.const_mul s₂
    convert (hd1.add hd2).const_mul (-(1 / 2 : ℝ)) using 1
    simp only [twoOscCompQuat]
    ring
  exact ⟨hshift, hnorm, hrhs_eq, hrhs_norm, hode, hgap_deriv, henergy_deriv⟩

private lemma twoOscSettleTime_exact {s₁ s₂ ε : ℝ} (hgap : 0 < s₁ - s₂)
    (hε0 : 0 < ε) (hε1 : ε < 1 / 2) :
    let Δ := s₁ - s₂
    let τ_star := twoOscSettleTime Δ ε
    0 < τ_star ∧
    (twoOscCompQuat (1 / 2) s₁ s₂ τ_star).re ^ 2 = 1 - ε ∧
    (∀ τ : ℝ, τ_star ≤ τ → 1 - ε ≤ (twoOscCompQuat (1 / 2) s₁ s₂ τ).re ^ 2) := by
  dsimp only
  have h1ε : 0 < 1 - ε := by linarith
  have hrat_gt1 : 1 < (1 - ε) / ε := by rw [one_lt_div hε0]; linarith
  have hlog_pos : 0 < Real.log ((1 - ε) / ε) := Real.log_pos hrat_gt1
  have hτ_pos : 0 < twoOscSettleTime (s₁ - s₂) ε :=
    div_pos hlog_pos (by linarith)
  have hp_formula : ∀ τ : ℝ, (twoOscCompQuat (1 / 2) s₁ s₂ τ).re ^ 2 =
      Real.exp (2 * τ * (s₁ - s₂)) / (Real.exp (2 * τ * (s₁ - s₂)) + 1) := fun τ => by
    simp only [twoOscCompQuat, twoOscAmp1]
    have hZp : 0 < twoOscPartition (1 / 2) s₁ s₂ τ := twoOscPartition_pos (by norm_num) (by norm_num) s₁ s₂ τ
    rw [div_pow, mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 1 / 2), Real.sq_sqrt (le_of_lt hZp),
      ← Real.exp_nat_mul]
    unfold twoOscPartition
    have he2 : Real.exp (2 * τ * s₁) = Real.exp (2 * τ * (s₁ - s₂)) * Real.exp (2 * τ * s₂) := by
      rw [← Real.exp_add]; congr 1; ring
    have he1 : Real.exp ((2 : ℕ) * (τ * s₁)) = Real.exp (2 * τ * s₁) := by
      congr 1; push_cast; ring
    rw [he1, he2]
    have hne : Real.exp (2 * τ * s₂) ≠ 0 := (Real.exp_pos _).ne'
    have hden_ne : Real.exp (2 * τ * (s₁ - s₂)) + 1 ≠ 0 := by positivity
    field_simp [hne, hden_ne]
    ring
  have hat_star : (twoOscCompQuat (1 / 2) s₁ s₂ (twoOscSettleTime (s₁ - s₂) ε)).re ^ 2 = 1 - ε := by
    rw [hp_formula]
    have harg : 2 * twoOscSettleTime (s₁ - s₂) ε * (s₁ - s₂) = Real.log ((1 - ε) / ε) := by
      unfold twoOscSettleTime
      field_simp [hgap.ne']
    rw [harg, Real.exp_log (div_pos h1ε hε0)]
    field_simp [hε0.ne']
    ring
  have hmono : ∀ τ : ℝ, twoOscSettleTime (s₁ - s₂) ε ≤ τ →
      1 - ε ≤ (twoOscCompQuat (1 / 2) s₁ s₂ τ).re ^ 2 := fun τ hτ => by
    rw [hp_formula]
    have hexp_ge : (1 - ε) / ε ≤ Real.exp (2 * τ * (s₁ - s₂)) := by
      have harg : Real.log ((1 - ε) / ε) ≤ 2 * τ * (s₁ - s₂) := by
        have h1 : 2 * twoOscSettleTime (s₁ - s₂) ε * (s₁ - s₂) = Real.log ((1 - ε) / ε) := by
          unfold twoOscSettleTime; field_simp [hgap.ne']
        nlinarith
      rw [← Real.exp_log (div_pos h1ε hε0)]
      exact Real.exp_le_exp.mpr harg
    have hden_pos : 0 < Real.exp (2 * τ * (s₁ - s₂)) + 1 := by positivity
    rw [le_div_iff₀ hden_pos]
    have hmul : 1 - ε ≤ ε * Real.exp (2 * τ * (s₁ - s₂)) := by
      have h := (div_le_iff₀ hε0).mp hexp_ge
      linarith
    nlinarith
  exact ⟨hτ_pos, hat_star, hmono⟩

/-- **THEOREM 2 (HOMEOSTATIC `h_bar` CASCADE TAIL VS. STORED-FLOOR-DAMPED STABILITY,
MEAN-BALANCED `g1_eff` INVARIANCE & COMMON-MODE-BLIND `loheRHS` SETTLING — ROOTED ONTO
`Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`).**
Formalizes the exact mathematical laws underlying Stage S3 `d434 M2` Gate #30, its Stage S4
stored-floor-damped cures, and Stage S3 `d434 m2` / `D6.1`:
1. **(a) Exact `UnconditionalBgHbar` Hub Re-Recruitment Cascade & Tight-Capacity Pigeonhole
   Starvation (`d434 M2` Gate #30):**
   - Unconditional lower bound `min hMax (bg_lo - (1 - alpha)^t * max 0 (bg_lo - h0)) ≤ hBar t`
     for every lower-bounded stream `∀ t, bg_lo ≤ bg t` and exact monotone constant-stream closed form;
   - Explicit closed-form finite threshold `cascadeExceedStep h0 h_hub bg_lo alpha : ℕ` (ZERO `∃`)
     after which `hBar t > h_hub`, `hubPhase1Margin h_hub (hBar t) < 0`, and the step-level duplicate
     recruitment indicator `hubDupRecruitStep h_hub (hBar t) = 1` permanently;
   - Exact Tight-Capacity Pigeonhole Starvation Law for `M = nHub + nRare`:
     `freeSlotsAfterHubs = nRare - kDup`, `tightRareStarved = min nRare kDup`, strict combinatorial
     pigeonhole obstruction `¬ Function.Injective f` for every map
     `f : Fin nRare → Fin (freeSlotsAfterHubs (nHub + nRare) nHub kDup)` when `0 < kDup, 0 < nRare`,
     and explicit seed `43428` instantiation (`64 = 16 + 48`, `kDup = 7` → `23` hub slots → `41`
     free slots → exact `7` starved rares vs `0` at `kDup = 0`).
2. **(b) Stored-Floor-Damped `h_bar` Stability Law (Hard-Capped & Kernel-Verified `C¹`-Smooth
   Barrier Stage `S4` Cures):**
   - For hard-capped `dampedSafeBgHbarTraj` (`hCap = min hMax (hFloor - deltaSafe)`): unconditional
     upper safety `hBar t ≤ hCap`, unconditional lower-floor invariance `min h0 hMin ≤ hBar t` for
     every `hMin`-lower-bounded stream `bg`, strictly positive hub margin
     `hubPhase1Margin h_hub (hBar t) ≥ deltaSafe > 0` for every hub `h_hub ≥ hFloor`, formally
     coupled to `hubDupRecruitStep = 0`, `hubReRecruitCount = 0`, `totalHubDupRecruits = 0`, and
     `tightRareStarved (nHub + nRare) nHub nRare (totalHubDupRecruits h_hubs traj T) = 0`, plus
     exact unconstrained novel-cue EMA ascent `bg_novel - (1 - alpha)^t * (bg_novel - h0)`,
     monotonicity, and `Tendsto` to `bg_novel`;
   - For globally `C¹`-smooth (piecewise `C^∞`) headroom-damped `smoothDampedBgHbarTraj` (ZERO hard
     `min` ceiling clamp): kernel-verified global `C¹` differentiability of
     `bg ↦ smoothDampedBgHbarStep hBar alpha bg hCap` on all of `ℝ` for every `hBar < hCap`
     (`HasDerivAt ... (smoothDampedBgHbarDeriv ... x) x`, `Continuous (smoothDampedBgHbarDeriv ...)`,
     join value `alpha` at `bg = hBar`), strict unconditional upper safety `hBar t < hCap` for ALL
     streams `bg : ℕ → ℝ`, unconditional lower-floor invariance `min h0 hMin ≤ hBar t` for every
     `hMin`-lower-bounded stream, strict positive hub margin `> deltaSafe > 0` formally coupled to
     `hubDupRecruitStep = 0`, `hubReRecruitCount = 0`, `totalHubDupRecruits = 0`, and
     `tightRareStarved (nHub + nRare) nHub nRare (totalHubDupRecruits h_hubs traj T) = 0`, strict
     monotone novel-cue ascent `hBar t < hBar (t + 1) < bg_novel < hCap`, exact geometric
     contraction `bg_novel - hBar t ≤ q^t * (bg_novel - h0)` (`0 ≤ q < 1`), and `Tendsto` to `bg_novel`.
3. **(c) Mean-Balanced `g1_eff` Invariance & Common-Mode-Blind `loheRHS` Settling (`d434 m2` / `D6.1`):**
   - Exact invariance `balancedG1Eff ... h1 h2' - balancedG1Eff ... h1 h2 = 0` (`Δg1_eff = 0`
     identically, realized by nonnegative `(2 + n_bg)`-register vector `balancedRegEnergy`) vs.
     exact uncompensated drift `uncompG1Eff ... h1 h2' - uncompG1Eff ... h1 h2 = -(beta / M) * (h2'^2 - h2^2)`
     (nonzero for `beta > 0, 0 ≤ h2, 0 ≤ h2', h2 ≠ h2'`, instantiated at `d434`'s `mu = 3/5, beta = 14, M = 64`);
   - Direct coupling into **`Foundation.Rung0.loheRHS`** and **`MotherPrimitive.motherEnergy`**:
     exact common-mode shift invariance of `loheRHS`, exact global continuous-time two-oscillator
     competition ODE `HasDerivAt (twoOscCompQuat p₀ h₁ h₂) (loheRHS ... (-diagDriveQuat ...)) τ`
     on `S³ ⊂ ℍ` for ALL arbitrary real drives `h₂ < h₁` (no sign restriction on `h₂`, covering
     negative lateral-inhibition drives `balancedG2Eff ≤ 0`!), strict linear scaling of separation
     velocity (`4 * Δ * p₁ * p₂`, exact `Δ` at `p₀ = 1/2, τ = 0`, and `‖loheRHS‖ = Δ * a₁ * a₂`)
     in the pure rival gap `Δ = h₁ - h₂ > 0`, exact `MotherPrimitive.motherEnergy` dissipation
     `-Δ^2 * p₁ * p₂ = -‖loheRHS‖^2 < 0`, strict settling-time monotonicity for `0 ≤ h2' < h2 < h1`
     (explicitly including `d434 D6.1`'s `h2' = 0` zero-rival control), direct instantiation of
     `twoOscCompQuat` / `HasDerivAt ... (loheRHS ...)` / exact `1 - ε` settling on the mean-balanced
     quadratic drives `(g1_h, g2_h)` and `(g1_e, g2_e)` at constant `g1_e = g1_h`, AND exact
     common-mode blindness of `S³` `loheRHS`: `uncompG1Eff - uncompG2Eff = g1_bal - g2_bal` and
     `twoOscCompQuat (1/2) uncompG1Eff uncompG2Eff τ = q_bal τ` for all `τ : ℝ` (proving that
     `d434 D6.1`'s `g1_eff`-drift confound cannot enter relative `loheRHS` competition on `S³`). -/
theorem homeostatic_cascade_tail_vs_damped_hbar_stability :
    -- (a) Exact UnconditionalBgHbar Hub Re-Recruitment Cascade & Pigeonhole Starvation (d434 M2)
    ((∀ (h0 alpha hMax h_hub bg_lo : ℝ) (bg : ℕ → ℝ),
        0 < alpha → alpha ≤ 1 → h_hub < bg_lo → h_hub < hMax →
        (∀ t : ℕ, bg_lo ≤ bg t) →
        (∀ t : ℕ, min hMax (bg_lo - (1 - alpha) ^ t * max 0 (bg_lo - h0)) ≤
          uncondBgHbarTraj h0 alpha hMax bg t) ∧
        (∀ t : ℕ, cascadeExceedStep h0 h_hub bg_lo alpha ≤ t →
          h_hub < uncondBgHbarTraj h0 alpha hMax bg t ∧
          hubPhase1Margin h_hub (uncondBgHbarTraj h0 alpha hMax bg t) < 0 ∧
          hubDupRecruitStep h_hub (uncondBgHbarTraj h0 alpha hMax bg t) = 1)) ∧
     (∀ (h0 alpha hMax bg_c : ℝ) (t : ℕ),
        0 ≤ alpha → alpha ≤ 1 → h0 ≤ bg_c → bg_c ≤ hMax →
        uncondBgHbarTraj h0 alpha hMax (fun _ => bg_c) t =
          bg_c - (1 - alpha) ^ t * (bg_c - h0) ∧
        uncondBgHbarTraj h0 alpha hMax (fun _ => bg_c) t ≤
          uncondBgHbarTraj h0 alpha hMax (fun _ => bg_c) (t + 1)) ∧
     (∀ (nHub nRare kDup : ℕ),
        freeSlotsAfterHubs (nHub + nRare) nHub kDup = nRare - kDup ∧
        tightRareAccommodated (nHub + nRare) nHub nRare kDup = nRare - kDup ∧
        tightRareStarved (nHub + nRare) nHub nRare kDup = min nRare kDup ∧
        (0 < kDup → kDup ≤ nRare →
          freeSlotsAfterHubs (nHub + nRare) nHub kDup < nRare ∧
          tightRareStarved (nHub + nRare) nHub nRare kDup = kDup) ∧
        (0 < kDup → 0 < nRare →
          ∀ f : Fin nRare → Fin (freeSlotsAfterHubs (nHub + nRare) nHub kDup),
            ¬ Function.Injective f)) ∧
     (16 + 48 = 64 ∧ 16 + 7 = 23 ∧
      freeSlotsAfterHubs 64 16 7 = 41 ∧
      tightRareAccommodated 64 16 48 7 = 41 ∧
      tightRareStarved 64 16 48 7 = 7 ∧
      freeSlotsAfterHubs 64 16 0 = 48 ∧
      tightRareAccommodated 64 16 48 0 = 48 ∧
      tightRareStarved 64 16 48 0 = 0)) ∧
    -- (b) Stored-Floor-Damped h_bar Stability Law (Hard-Capped & C¹-Smooth Barrier Stage S4 Cures)
    ((∀ (h0 alpha hFloor deltaSafe hMax : ℝ) (bg : ℕ → ℝ),
        0 ≤ alpha → alpha ≤ 1 → 0 < deltaSafe →
        h0 ≤ min hMax (hFloor - deltaSafe) →
        let traj := dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg
        (∀ t : ℕ, traj t ≤ min hMax (hFloor - deltaSafe)) ∧
        (∀ hMin : ℝ, (∀ t : ℕ, hMin ≤ bg t) → ∀ t : ℕ, min h0 hMin ≤ traj t) ∧
        (∀ (t : ℕ) (h_hub : ℝ), hFloor ≤ h_hub →
          deltaSafe ≤ hubPhase1Margin h_hub (traj t) ∧
          0 < hubPhase1Margin h_hub (traj t) ∧
          hubDupRecruitStep h_hub (traj t) = 0) ∧
        (∀ (nHub nRare T : ℕ) (h_hubs : Fin nHub → ℝ),
          (∀ i : Fin nHub, hFloor ≤ h_hubs i) →
          (∀ t : ℕ, hubReRecruitCount h_hubs (traj t) = 0) ∧
          totalHubDupRecruits h_hubs traj T = 0 ∧
          tightRareStarved (nHub + nRare) nHub nRare (totalHubDupRecruits h_hubs traj T) = 0)) ∧
     (∀ (h0 alpha hFloor deltaSafe hMax bg_novel : ℝ),
        0 < alpha → alpha ≤ 1 →
        h0 < bg_novel → bg_novel ≤ min hMax (hFloor - deltaSafe) →
        (∀ t : ℕ,
          dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) t =
            bg_novel - (1 - alpha) ^ t * (bg_novel - h0) ∧
          dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) t ≤
            dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) (t + 1) ∧
          dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) t ≤ bg_novel) ∧
        Tendsto (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel))
          atTop (nhds bg_novel)) ∧
     (∀ (h0 alpha hFloor deltaSafe hMax : ℝ) (bg : ℕ → ℝ),
        0 < alpha → alpha ≤ 1 → 0 < deltaSafe →
        let hCap := min hMax (hFloor - deltaSafe)
        h0 < hCap →
        let traj := smoothDampedBgHbarTraj h0 alpha hCap bg
        (∀ hBar : ℝ, hBar < hCap →
          smoothDampedBgHbarDeriv hBar alpha hBar hCap = alpha ∧
          Continuous (fun x : ℝ => smoothDampedBgHbarDeriv hBar alpha x hCap) ∧
          (∀ x : ℝ, HasDerivAt (fun y : ℝ => smoothDampedBgHbarStep hBar alpha y hCap)
            (smoothDampedBgHbarDeriv hBar alpha x hCap) x)) ∧
        (∀ t : ℕ, traj t < hCap) ∧
        (∀ hMin : ℝ, (∀ t : ℕ, hMin ≤ bg t) → ∀ t : ℕ, min h0 hMin ≤ traj t) ∧
        (∀ (t : ℕ) (h_hub : ℝ), hFloor ≤ h_hub →
          deltaSafe < hubPhase1Margin h_hub (traj t) ∧
          0 < hubPhase1Margin h_hub (traj t) ∧
          hubDupRecruitStep h_hub (traj t) = 0) ∧
        (∀ (nHub nRare T : ℕ) (h_hubs : Fin nHub → ℝ),
          (∀ i : Fin nHub, hFloor ≤ h_hubs i) →
          (∀ t : ℕ, hubReRecruitCount h_hubs (traj t) = 0) ∧
          totalHubDupRecruits h_hubs traj T = 0 ∧
          tightRareStarved (nHub + nRare) nHub nRare (totalHubDupRecruits h_hubs traj T) = 0) ∧
        (∀ bg_novel : ℝ, h0 < bg_novel → bg_novel < hCap →
          let q := 1 - alpha * (hCap - bg_novel) / (hCap - h0)
          0 ≤ q ∧ q < 1 ∧
          (∀ t : ℕ,
            smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t <
              smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) (t + 1) ∧
            smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t < bg_novel ∧
            bg_novel - smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t ≤
              q ^ t * (bg_novel - h0)) ∧
          Tendsto (smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel))
            atTop (nhds bg_novel)))) ∧
    -- (c) Mean-Balanced g1_eff Invariance & Common-Mode-Blind loheRHS Settling (d434 m2 / D6.1)
    ((∀ (mu beta E_tot h1 h2 h2' : ℝ) (M : ℕ),
        balancedG1Eff mu beta E_tot M h1 h2 = mu + beta * (h1 ^ 2 - E_tot / (M : ℝ)) ∧
        balancedG1Eff mu beta E_tot M h1 h2' - balancedG1Eff mu beta E_tot M h1 h2 = 0 ∧
        (M ≠ 0 →
          uncompG1Eff mu beta M h1 h2' - uncompG1Eff mu beta M h1 h2 =
            -(beta / (M : ℝ)) * (h2' ^ 2 - h2 ^ 2) ∧
          (0 < beta → 0 ≤ h2 → 0 ≤ h2' → h2 ≠ h2' →
            uncompG1Eff mu beta M h1 h2' ≠ uncompG1Eff mu beta M h1 h2))) ∧
     (∀ (mu beta E_tot h1 h2 : ℝ) (n_bg : ℕ),
        1 ≤ n_bg → h1 ^ 2 + h2 ^ 2 ≤ E_tot →
        let reg := balancedRegEnergy E_tot n_bg h1 h2
        (∀ i : Fin (2 + n_bg), 0 ≤ reg i) ∧
        (∑ i : Fin (2 + n_bg), reg i) = E_tot ∧
        mu + beta * (reg ⟨0, by omega⟩ - (∑ i : Fin (2 + n_bg), reg i) / ((2 + n_bg : ℕ) : ℝ)) =
          balancedG1Eff mu beta E_tot (2 + n_bg) h1 h2) ∧
     (balancedG1Eff (3 / 5) 14 1 64 (4 / 5) (1 / 5) =
        balancedG1Eff (3 / 5) 14 1 64 (4 / 5) (3 / 5) ∧
      uncompG1Eff (3 / 5) 14 64 (4 / 5) (3 / 5) - uncompG1Eff (3 / 5) 14 64 (4 / 5) (1 / 5) =
        -(7 / 100 : ℝ)) ∧
     (∀ (s : Fin 4 → ℝ) (c : ℝ) (q : ℍ), ‖q‖ = 1 →
        loheRHS q (-diagDriveQuat (fun i => s i - c) q) = loheRHS q (-diagDriveQuat s q)) ∧
     (∀ (p₀ h1 h2 c s_bg : ℝ), 0 < p₀ → p₀ < 1 → h2 < h1 →
        let Δ := h1 - h2
        let q := twoOscCompQuat p₀ h1 h2
        (∀ τ : ℝ, twoOscCompQuat p₀ (h1 + c) (h2 + c) τ = q τ) ∧
        (∀ τ : ℝ, ‖q τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![h1 - c, h2 - c, s_bg, s_bg] (q τ))) τ) ∧
        (∀ τ : ℝ, ‖loheRHS (q τ) (-diagDriveQuat ![h1 - c, h2 - c, s_bg, s_bg] (q τ))‖ =
          Δ * (twoOscAmp1 p₀ h1 h2 τ * twoOscAmp2 p₀ h1 h2 τ)) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => (q t).re ^ 2 - (q t).imI ^ 2)
          (4 * Δ * (q τ).re ^ 2 * (q τ).imI ^ 2) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy h1 h2 (q t))
          (-(Δ ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2)) τ ∧
          -(Δ ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2) =
            -(‖loheRHS (q τ) (-diagDriveQuat ![h1 - c, h2 - c, s_bg, s_bg] (q τ))‖ ^ 2) ∧
          -(Δ ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2) < 0)) ∧
     (∀ (h1 h2 h2' mu beta E_tot ε : ℝ) (M : ℕ),
        0 < beta → 0 ≤ h2' → h2' < h2 → h2 < h1 → 0 < ε → ε < 1 / 2 →
        let Δ_hard := h1 - h2
        let Δ_easy := h1 - h2'
        let g1_h := balancedG1Eff mu beta E_tot M h1 h2
        let g2_h := balancedG2Eff mu beta E_tot M h1 h2
        let g1_e := balancedG1Eff mu beta E_tot M h1 h2'
        let g2_e := balancedG2Eff mu beta E_tot M h1 h2'
        let q_bal_h := twoOscCompQuat (1 / 2) g1_h g2_h
        let q_bal_e := twoOscCompQuat (1 / 2) g1_e g2_e
        g1_e = g1_h ∧
        HasDerivAt (fun t => (twoOscCompQuat (1 / 2) h1 h2 t).re ^ 2 -
          (twoOscCompQuat (1 / 2) h1 h2 t).imI ^ 2) Δ_hard 0 ∧
        HasDerivAt (fun t => (twoOscCompQuat (1 / 2) h1 h2' t).re ^ 2 -
          (twoOscCompQuat (1 / 2) h1 h2' t).imI ^ 2) Δ_easy 0 ∧
        (twoOscCompQuat (1 / 2) h1 h2 (twoOscSettleTime Δ_hard ε)).re ^ 2 = 1 - ε ∧
        (twoOscCompQuat (1 / 2) h1 h2' (twoOscSettleTime Δ_easy ε)).re ^ 2 = 1 - ε ∧
        0 < twoOscSettleTime Δ_easy ε ∧
        twoOscSettleTime Δ_easy ε < twoOscSettleTime Δ_hard ε ∧
        g1_h - g2_h = beta * (h1 ^ 2 - h2 ^ 2) ∧
        g1_e - g2_e = beta * (h1 ^ 2 - h2' ^ 2) ∧
        0 < g1_h - g2_h ∧ g1_h - g2_h < g1_e - g2_e ∧
        (∀ τ : ℝ, HasDerivAt q_bal_h
          (loheRHS (q_bal_h τ) (-diagDriveQuat ![g1_h, g2_h, 0, 0] (q_bal_h τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt q_bal_e
          (loheRHS (q_bal_e τ) (-diagDriveQuat ![g1_e, g2_e, 0, 0] (q_bal_e τ))) τ) ∧
        HasDerivAt (fun t => (q_bal_h t).re ^ 2 - (q_bal_h t).imI ^ 2) (g1_h - g2_h) 0 ∧
        HasDerivAt (fun t => (q_bal_e t).re ^ 2 - (q_bal_e t).imI ^ 2) (g1_e - g2_e) 0 ∧
        (q_bal_h (twoOscSettleTime (g1_h - g2_h) ε)).re ^ 2 = 1 - ε ∧
        (q_bal_e (twoOscSettleTime (g1_e - g2_e) ε)).re ^ 2 = 1 - ε ∧
        0 < twoOscSettleTime (g1_e - g2_e) ε ∧
        twoOscSettleTime (g1_e - g2_e) ε < twoOscSettleTime (g1_h - g2_h) ε ∧
        -- Exact common-mode blindness of S³ loheRHS: balanced and uncompensated drives
        -- have identical drive gaps and generate identical S³ competition trajectories
        uncompG1Eff mu beta M h1 h2 - uncompG2Eff mu beta M h1 h2 = g1_h - g2_h ∧
        (∀ τ : ℝ, twoOscCompQuat (1 / 2)
          (uncompG1Eff mu beta M h1 h2) (uncompG2Eff mu beta M h1 h2) τ = q_bal_h τ) ∧
        uncompG1Eff mu beta M h1 h2' - uncompG2Eff mu beta M h1 h2' = g1_e - g2_e ∧
        (∀ τ : ℝ, twoOscCompQuat (1 / 2)
          (uncompG1Eff mu beta M h1 h2') (uncompG2Eff mu beta M h1 h2') τ = q_bal_e τ))) := by
  -- Proof of Part (a)
  have hPartA1 : ∀ (h0 alpha hMax h_hub bg_lo : ℝ) (bg : ℕ → ℝ),
      0 < alpha → alpha ≤ 1 → h_hub < bg_lo → h_hub < hMax →
      (∀ t : ℕ, bg_lo ≤ bg t) →
      (∀ t : ℕ, min hMax (bg_lo - (1 - alpha) ^ t * max 0 (bg_lo - h0)) ≤
        uncondBgHbarTraj h0 alpha hMax bg t) ∧
      (∀ t : ℕ, cascadeExceedStep h0 h_hub bg_lo alpha ≤ t →
        h_hub < uncondBgHbarTraj h0 alpha hMax bg t ∧
        hubPhase1Margin h_hub (uncondBgHbarTraj h0 alpha hMax bg t) < 0 ∧
        hubDupRecruitStep h_hub (uncondBgHbarTraj h0 alpha hMax bg t) = 1) := by
    intro h0 alpha hMax h_hub bg_lo bg ha0 ha1 hhb hhm hbg
    refine ⟨fun t => uncondBgHbarTraj_lower_bound (le_of_lt ha0) ha1 hbg t, fun t ht => ?_⟩
    obtain ⟨hgt, hneg⟩ := uncondBgHbarTraj_exceeds_hub ha0 ha1 hhb hhm hbg ht
    exact ⟨hgt, hneg, hubDupRecruitStep_eq_one_of_neg hneg⟩
  have hPartA2 : ∀ (h0 alpha hMax bg_c : ℝ) (t : ℕ),
      0 ≤ alpha → alpha ≤ 1 → h0 ≤ bg_c → bg_c ≤ hMax →
      uncondBgHbarTraj h0 alpha hMax (fun _ => bg_c) t = bg_c - (1 - alpha) ^ t * (bg_c - h0) ∧
      uncondBgHbarTraj h0 alpha hMax (fun _ => bg_c) t ≤
        uncondBgHbarTraj h0 alpha hMax (fun _ => bg_c) (t + 1) := by
    intro h0 alpha hMax bg_c t ha0 ha1 h0b hbm
    have ht := uncondBgHbarTraj_const_eq ha1 h0b hbm t
    have ht1 := uncondBgHbarTraj_const_eq ha1 h0b hbm (t + 1)
    refine ⟨ht, ?_⟩
    rw [ht, ht1]
    have h1a : 0 ≤ 1 - alpha := by linarith
    have hpow_le : (1 - alpha) ^ (t + 1) ≤ (1 - alpha) ^ t := by
      rw [pow_succ]
      nlinarith [pow_nonneg h1a t]
    nlinarith [h0b, hpow_le]
  have hPartA3 : ∀ (nHub nRare kDup : ℕ),
      freeSlotsAfterHubs (nHub + nRare) nHub kDup = nRare - kDup ∧
      tightRareAccommodated (nHub + nRare) nHub nRare kDup = nRare - kDup ∧
      tightRareStarved (nHub + nRare) nHub nRare kDup = min nRare kDup ∧
      (0 < kDup → kDup ≤ nRare →
        freeSlotsAfterHubs (nHub + nRare) nHub kDup < nRare ∧
        tightRareStarved (nHub + nRare) nHub nRare kDup = kDup) ∧
      (0 < kDup → 0 < nRare →
        ∀ f : Fin nRare → Fin (freeSlotsAfterHubs (nHub + nRare) nHub kDup),
          ¬ Function.Injective f) := by
    intro nHub nRare kDup
    have hf : freeSlotsAfterHubs (nHub + nRare) nHub kDup = nRare - kDup := by
      unfold freeSlotsAfterHubs; omega
    have ha : tightRareAccommodated (nHub + nRare) nHub nRare kDup = nRare - kDup := by
      unfold tightRareAccommodated; rw [hf]; omega
    have hs : tightRareStarved (nHub + nRare) nHub nRare kDup = min nRare kDup := by
      unfold tightRareStarved; rw [ha]; omega
    refine ⟨hf, ha, hs, fun hk hle => ⟨by omega, by omega⟩, fun hk hr f hinj => ?_⟩
    have hcard := Fintype.card_le_of_injective f hinj
    simp only [Fintype.card_fin] at hcard
    omega
  have hPartA4 :
      16 + 48 = 64 ∧ 16 + 7 = 23 ∧
      freeSlotsAfterHubs 64 16 7 = 41 ∧
      tightRareAccommodated 64 16 48 7 = 41 ∧
      tightRareStarved 64 16 48 7 = 7 ∧
      freeSlotsAfterHubs 64 16 0 = 48 ∧
      tightRareAccommodated 64 16 48 0 = 48 ∧
      tightRareStarved 64 16 48 0 = 0 := by
    decide
  -- Proof of Part (b)
  have hPartB1 : ∀ (h0 alpha hFloor deltaSafe hMax : ℝ) (bg : ℕ → ℝ),
      0 ≤ alpha → alpha ≤ 1 → 0 < deltaSafe →
      h0 ≤ min hMax (hFloor - deltaSafe) →
      let traj := dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg
      (∀ t : ℕ, traj t ≤ min hMax (hFloor - deltaSafe)) ∧
      (∀ hMin : ℝ, (∀ t : ℕ, hMin ≤ bg t) → ∀ t : ℕ, min h0 hMin ≤ traj t) ∧
      (∀ (t : ℕ) (h_hub : ℝ), hFloor ≤ h_hub →
        deltaSafe ≤ hubPhase1Margin h_hub (traj t) ∧
        0 < hubPhase1Margin h_hub (traj t) ∧
        hubDupRecruitStep h_hub (traj t) = 0) ∧
      (∀ (nHub nRare T : ℕ) (h_hubs : Fin nHub → ℝ),
        (∀ i : Fin nHub, hFloor ≤ h_hubs i) →
        (∀ t : ℕ, hubReRecruitCount h_hubs (traj t) = 0) ∧
        totalHubDupRecruits h_hubs traj T = 0 ∧
        tightRareStarved (nHub + nRare) nHub nRare (totalHubDupRecruits h_hubs traj T) = 0) := by
    intro h0 alpha hFloor deltaSafe hMax bg ha0 ha1 hδ h0_le
    dsimp only
    have hmargin : ∀ (t : ℕ) (h_hub : ℝ), hFloor ≤ h_hub →
        deltaSafe ≤ hubPhase1Margin h_hub (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t) ∧
        0 < hubPhase1Margin h_hub (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t) ∧
        hubDupRecruitStep h_hub (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t) = 0 := by
      intro t h_hub hh
      have hle := le_trans (dampedSafeBgHbarTraj_le_cap (alpha := alpha) (bg := bg) h0_le t)
        (min_le_right _ _)
      have hge_d : deltaSafe ≤ hubPhase1Margin h_hub
          (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t) := by
        unfold hubPhase1Margin; linarith
      have hpos : 0 < hubPhase1Margin h_hub
          (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t) := lt_of_lt_of_le hδ hge_d
      exact ⟨hge_d, hpos, hubDupRecruitStep_eq_zero_of_nonneg (le_of_lt hpos)⟩
    refine ⟨fun t => dampedSafeBgHbarTraj_le_cap h0_le t,
      fun hMin hbg t => dampedSafeBgHbarTraj_ge_floor ha0 ha1 h0_le hbg t,
      hmargin, fun nHub nRare T h_hubs hh => ?_⟩
    have hcnt : ∀ t : ℕ, hubReRecruitCount h_hubs
        (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg t) = 0 := fun t =>
      hubReRecruitCount_eq_zero fun i => le_of_lt (hmargin t (h_hubs i) (hh i)).2.1
    have htot : totalHubDupRecruits h_hubs
        (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax bg) T = 0 :=
      totalHubDupRecruits_eq_zero fun t i => le_of_lt (hmargin t (h_hubs i) (hh i)).2.1
    refine ⟨hcnt, htot, ?_⟩
    rw [htot, (hPartA3 nHub nRare 0).2.2.1]
    simp
  have hPartB2 : ∀ (h0 alpha hFloor deltaSafe hMax bg_novel : ℝ),
      0 < alpha → alpha ≤ 1 →
      h0 < bg_novel → bg_novel ≤ min hMax (hFloor - deltaSafe) →
      (∀ t : ℕ,
        dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) t =
          bg_novel - (1 - alpha) ^ t * (bg_novel - h0) ∧
        dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) t ≤
          dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) (t + 1) ∧
        dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) t ≤ bg_novel) ∧
      Tendsto (dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel))
        atTop (nhds bg_novel) := by
    intro h0 alpha hFloor deltaSafe hMax bg_novel ha0 ha1 h0b hbg_le
    have hcf : ∀ t : ℕ, dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) t =
        bg_novel - (1 - alpha) ^ t * (bg_novel - h0) :=
      fun t => dampedSafeBgHbarTraj_const_novel ha1 (le_of_lt h0b) hbg_le t
    refine ⟨fun t => ?_, ?_⟩
    · rw [hcf t, hcf (t + 1)]
      have h1a : 0 ≤ 1 - alpha := by linarith
      have hpow_le : (1 - alpha) ^ (t + 1) ≤ (1 - alpha) ^ t := by
        rw [pow_succ]
        nlinarith [pow_nonneg h1a t]
      exact ⟨rfl, by nlinarith [h0b, hpow_le], by nlinarith [h0b, pow_nonneg h1a t]⟩
    · have hfun : dampedSafeBgHbarTraj h0 alpha hFloor deltaSafe hMax (fun _ => bg_novel) =
          fun t : ℕ => bg_novel - (1 - alpha) ^ t * (bg_novel - h0) := funext hcf
      rw [hfun]
      have ht0 : Tendsto (fun t : ℕ => (1 - alpha) ^ t) atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
      simpa using tendsto_const_nhds.sub (ht0.mul_const (bg_novel - h0))
  have hPartB3 : ∀ (h0 alpha hFloor deltaSafe hMax : ℝ) (bg : ℕ → ℝ),
      0 < alpha → alpha ≤ 1 → 0 < deltaSafe →
      let hCap := min hMax (hFloor - deltaSafe)
      h0 < hCap →
      let traj := smoothDampedBgHbarTraj h0 alpha hCap bg
      (∀ hBar : ℝ, hBar < hCap →
        smoothDampedBgHbarDeriv hBar alpha hBar hCap = alpha ∧
        Continuous (fun x : ℝ => smoothDampedBgHbarDeriv hBar alpha x hCap) ∧
        (∀ x : ℝ, HasDerivAt (fun y : ℝ => smoothDampedBgHbarStep hBar alpha y hCap)
          (smoothDampedBgHbarDeriv hBar alpha x hCap) x)) ∧
      (∀ t : ℕ, traj t < hCap) ∧
      (∀ hMin : ℝ, (∀ t : ℕ, hMin ≤ bg t) → ∀ t : ℕ, min h0 hMin ≤ traj t) ∧
      (∀ (t : ℕ) (h_hub : ℝ), hFloor ≤ h_hub →
        deltaSafe < hubPhase1Margin h_hub (traj t) ∧
        0 < hubPhase1Margin h_hub (traj t) ∧
        hubDupRecruitStep h_hub (traj t) = 0) ∧
      (∀ (nHub nRare T : ℕ) (h_hubs : Fin nHub → ℝ),
        (∀ i : Fin nHub, hFloor ≤ h_hubs i) →
        (∀ t : ℕ, hubReRecruitCount h_hubs (traj t) = 0) ∧
        totalHubDupRecruits h_hubs traj T = 0 ∧
        tightRareStarved (nHub + nRare) nHub nRare (totalHubDupRecruits h_hubs traj T) = 0) ∧
      (∀ bg_novel : ℝ, h0 < bg_novel → bg_novel < hCap →
        let q := 1 - alpha * (hCap - bg_novel) / (hCap - h0)
        0 ≤ q ∧ q < 1 ∧
        (∀ t : ℕ,
          smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t <
            smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) (t + 1) ∧
          smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t < bg_novel ∧
          bg_novel - smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel) t ≤
            q ^ t * (bg_novel - h0)) ∧
        Tendsto (smoothDampedBgHbarTraj h0 alpha hCap (fun _ => bg_novel))
          atTop (nhds bg_novel)) := by
    intro h0 alpha hFloor deltaSafe hMax bg ha0 ha1 hδ
    dsimp only
    intro h0_lt
    set hCap := min hMax (hFloor - deltaSafe)
    have hmargin : ∀ (t : ℕ) (h_hub : ℝ), hFloor ≤ h_hub →
        deltaSafe < hubPhase1Margin h_hub (smoothDampedBgHbarTraj h0 alpha hCap bg t) ∧
        0 < hubPhase1Margin h_hub (smoothDampedBgHbarTraj h0 alpha hCap bg t) ∧
        hubDupRecruitStep h_hub (smoothDampedBgHbarTraj h0 alpha hCap bg t) = 0 := by
      intro t h_hub hh
      have hlt := lt_of_lt_of_le (smoothDampedBgHbarTraj_lt_cap (bg := bg) (le_of_lt ha0) ha1 h0_lt t)
        (min_le_right _ _)
      have hgt_d : deltaSafe < hubPhase1Margin h_hub (smoothDampedBgHbarTraj h0 alpha hCap bg t) := by
        unfold hubPhase1Margin; linarith
      have hpos : 0 < hubPhase1Margin h_hub (smoothDampedBgHbarTraj h0 alpha hCap bg t) :=
        lt_trans hδ hgt_d
      exact ⟨hgt_d, hpos, hubDupRecruitStep_eq_zero_of_nonneg (le_of_lt hpos)⟩
    refine ⟨fun _ hlt => smoothDampedBgHbarStep_C1 hlt,
      fun t => smoothDampedBgHbarTraj_lt_cap (le_of_lt ha0) ha1 h0_lt t,
      fun hMin hbg t => smoothDampedBgHbarTraj_ge_floor (le_of_lt ha0) ha1 h0_lt hbg t,
      hmargin, fun nHub nRare T h_hubs hh => ?_, fun bg_novel h0b hbc => ?_⟩
    · have hcnt : ∀ t : ℕ, hubReRecruitCount h_hubs
          (smoothDampedBgHbarTraj h0 alpha hCap bg t) = 0 := fun t =>
        hubReRecruitCount_eq_zero fun i => le_of_lt (hmargin t (h_hubs i) (hh i)).2.1
      have htot : totalHubDupRecruits h_hubs
          (smoothDampedBgHbarTraj h0 alpha hCap bg) T = 0 :=
        totalHubDupRecruits_eq_zero fun t i => le_of_lt (hmargin t (h_hubs i) (hh i)).2.1
      refine ⟨hcnt, htot, ?_⟩
      rw [htot, (hPartA3 nHub nRare 0).2.2.1]
      simp
    · obtain ⟨⟨hq0, hq1⟩, hsteps, htend⟩ :=
        smoothDampedBgHbarTraj_novel_ascent ha0 ha1 h0b hbc
      exact ⟨hq0, hq1, fun t => ⟨(hsteps t).2.1, (hsteps t).2.2.1, (hsteps t).2.2.2⟩, htend⟩
  -- Proof of Part (c)
  have hPartC1 : ∀ (mu beta E_tot h1 h2 h2' : ℝ) (M : ℕ),
      balancedG1Eff mu beta E_tot M h1 h2 = mu + beta * (h1 ^ 2 - E_tot / (M : ℝ)) ∧
      balancedG1Eff mu beta E_tot M h1 h2' - balancedG1Eff mu beta E_tot M h1 h2 = 0 ∧
      (M ≠ 0 →
        uncompG1Eff mu beta M h1 h2' - uncompG1Eff mu beta M h1 h2 =
          -(beta / (M : ℝ)) * (h2' ^ 2 - h2 ^ 2) ∧
        (0 < beta → 0 ≤ h2 → 0 ≤ h2' → h2 ≠ h2' →
          uncompG1Eff mu beta M h1 h2' ≠ uncompG1Eff mu beta M h1 h2)) := by
    intro mu beta E_tot h1 h2 h2' M
    have hbal : balancedG1Eff mu beta E_tot M h1 h2 = mu + beta * (h1 ^ 2 - E_tot / (M : ℝ)) := by
      unfold balancedG1Eff effWinningDrive balancedBgEnergy
      ring_nf
    have hbal' : balancedG1Eff mu beta E_tot M h1 h2' = mu + beta * (h1 ^ 2 - E_tot / (M : ℝ)) := by
      unfold balancedG1Eff effWinningDrive balancedBgEnergy
      ring_nf
    refine ⟨hbal, by rw [hbal, hbal']; ring, fun hM => ?_⟩
    have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM
    have hdiff : uncompG1Eff mu beta M h1 h2' - uncompG1Eff mu beta M h1 h2 =
        -(beta / (M : ℝ)) * (h2' ^ 2 - h2 ^ 2) := by
      unfold uncompG1Eff effWinningDrive
      field_simp [hMne]
      ring
    refine ⟨hdiff, fun hbeta h2nn h2'nn hne heq => ?_⟩
    have hzero : -(beta / (M : ℝ)) * (h2' ^ 2 - h2 ^ 2) = 0 := by rw [← hdiff, heq, sub_self]
    have hMpos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero hM)
    have hcoeff_ne : -(beta / (M : ℝ)) ≠ 0 := neg_ne_zero.mpr (div_pos hbeta hMpos).ne'
    have hsq_eq : h2' ^ 2 - h2 ^ 2 = 0 := (mul_eq_zero.mp hzero).resolve_left hcoeff_ne
    have hfact : (h2' - h2) * (h2' + h2) = 0 := by nlinarith
    rcases mul_eq_zero.mp hfact with hsub | hadd
    · exact hne (by linarith)
    · exact hne (by linarith)
  have hPartC2 : ∀ (mu beta E_tot h1 h2 : ℝ) (n_bg : ℕ),
      1 ≤ n_bg → h1 ^ 2 + h2 ^ 2 ≤ E_tot →
      let reg := balancedRegEnergy E_tot n_bg h1 h2
      (∀ i : Fin (2 + n_bg), 0 ≤ reg i) ∧
      (∑ i : Fin (2 + n_bg), reg i) = E_tot ∧
      mu + beta * (reg ⟨0, by omega⟩ - (∑ i : Fin (2 + n_bg), reg i) / ((2 + n_bg : ℕ) : ℝ)) =
        balancedG1Eff mu beta E_tot (2 + n_bg) h1 h2 := by
    intro mu beta E_tot h1 h2 n_bg hn hle
    dsimp only
    have hnbg_pos : (0 : ℝ) < (n_bg : ℝ) := Nat.cast_pos.mpr (by omega)
    have hbg_nn : 0 ≤ balancedBgEnergy E_tot h1 h2 := by unfold balancedBgEnergy; linarith
    have hreg_nn : ∀ i : Fin (2 + n_bg), 0 ≤ balancedRegEnergy E_tot n_bg h1 h2 i := fun i => by
      unfold balancedRegEnergy
      split_ifs
      · exact sq_nonneg _
      · exact sq_nonneg _
      · exact div_nonneg hbg_nn (le_of_lt hnbg_pos)
    have hsum : ∑ i : Fin (2 + n_bg), balancedRegEnergy E_tot n_bg h1 h2 i = E_tot := by
      let i0 : Fin (2 + n_bg) := ⟨0, by omega⟩
      let i1 : Fin (2 + n_bg) := ⟨1, by omega⟩
      have hi01 : i1 ≠ i0 := by intro h; have := congrArg Fin.val h; simp [i0, i1] at this
      have hmem1 : i1 ∈ (Finset.univ : Finset (Fin (2 + n_bg))).erase i0 :=
        Finset.mem_erase.mpr ⟨hi01, Finset.mem_univ i1⟩
      rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i0),
        ← Finset.add_sum_erase _ _ hmem1]
      have hval0 : balancedRegEnergy E_tot n_bg h1 h2 i0 = h1 ^ 2 := by
        simp [balancedRegEnergy, i0]
      have hval1 : balancedRegEnergy E_tot n_bg h1 h2 i1 = h2 ^ 2 := by
        simp [balancedRegEnergy, i1]
      have hrest : ∑ i ∈ (Finset.univ.erase i0).erase i1, balancedRegEnergy E_tot n_bg h1 h2 i =
          ∑ _i ∈ (Finset.univ.erase i0).erase i1, (balancedBgEnergy E_tot h1 h2 / (n_bg : ℝ)) := by
        refine Finset.sum_congr rfl fun i hi => ?_
        have hne1 : i ≠ i1 := (Finset.mem_erase.mp hi).1
        have hne0 : i ≠ i0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hi).2).1
        have hv0 : i.val ≠ 0 := fun hv => hne0 (Fin.ext hv)
        have hv1 : i.val ≠ 1 := fun hv => hne1 (Fin.ext hv)
        simp [balancedRegEnergy, hv0, hv1]
      have hcard : ((Finset.univ.erase i0).erase i1).card = n_bg := by
        rw [Finset.card_erase_of_mem hmem1, Finset.card_erase_of_mem (Finset.mem_univ i0),
          Finset.card_univ, Fintype.card_fin]
        omega
      rw [hval0, hval1, hrest, Finset.sum_const, hcard, nsmul_eq_mul,
        mul_div_cancel₀ _ hnbg_pos.ne']
      unfold balancedBgEnergy
      ring
    refine ⟨hreg_nn, hsum, ?_⟩
    rw [hsum, (hPartC1 mu beta E_tot h1 h2 h2 (2 + n_bg)).1]
    simp [balancedRegEnergy]
  have hPartC3 :
      balancedG1Eff (3 / 5) 14 1 64 (4 / 5) (1 / 5) =
        balancedG1Eff (3 / 5) 14 1 64 (4 / 5) (3 / 5) ∧
      uncompG1Eff (3 / 5) 14 64 (4 / 5) (3 / 5) - uncompG1Eff (3 / 5) 14 64 (4 / 5) (1 / 5) =
        -(7 / 100 : ℝ) := by
    unfold balancedG1Eff uncompG1Eff effWinningDrive balancedBgEnergy
    norm_num
  have hPartC4 : ∀ (s : Fin 4 → ℝ) (c : ℝ) (q : ℍ), ‖q‖ = 1 →
      loheRHS q (-diagDriveQuat (fun i => s i - c) q) = loheRHS q (-diagDriveQuat s q) :=
    fun s c _ hq => loheRHS_diagDrive_shift_invariance s c hq
  have hPartC5 : ∀ (p₀ h1 h2 c s_bg : ℝ), 0 < p₀ → p₀ < 1 → h2 < h1 →
      let Δ := h1 - h2
      let q := twoOscCompQuat p₀ h1 h2
      (∀ τ : ℝ, twoOscCompQuat p₀ (h1 + c) (h2 + c) τ = q τ) ∧
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![h1 - c, h2 - c, s_bg, s_bg] (q τ))) τ) ∧
      (∀ τ : ℝ, ‖loheRHS (q τ) (-diagDriveQuat ![h1 - c, h2 - c, s_bg, s_bg] (q τ))‖ =
        Δ * (twoOscAmp1 p₀ h1 h2 τ * twoOscAmp2 p₀ h1 h2 τ)) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => (q t).re ^ 2 - (q t).imI ^ 2)
        (4 * Δ * (q τ).re ^ 2 * (q τ).imI ^ 2) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy h1 h2 (q t))
        (-(Δ ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2)) τ ∧
        -(Δ ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2) =
          -(‖loheRHS (q τ) (-diagDriveQuat ![h1 - c, h2 - c, s_bg, s_bg] (q τ))‖ ^ 2) ∧
        -(Δ ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2) < 0) := by
    intro p₀ h1 h2 c s_bg hp0 hp1 hh12
    dsimp only
    obtain ⟨hsh, hnm, _, hrnm, hode, hgd, hed⟩ := twoOscCompQuat_properties hp0 hp1 h1 h2 c s_bg
    have hΔ_pos : 0 < h1 - h2 := by linarith
    have hrnm_pos : ∀ τ : ℝ,
        ‖loheRHS (twoOscCompQuat p₀ h1 h2 τ)
          (-diagDriveQuat ![h1 - c, h2 - c, s_bg, s_bg] (twoOscCompQuat p₀ h1 h2 τ))‖ =
        (h1 - h2) * (twoOscAmp1 p₀ h1 h2 τ * twoOscAmp2 p₀ h1 h2 τ) := fun τ => by
      rw [hrnm τ, abs_of_pos hΔ_pos]
    refine ⟨hsh, hnm, hode, hrnm_pos, hgd, fun τ => ⟨hed τ, ?_, ?_⟩⟩
    · rw [hrnm_pos τ]
      simp only [twoOscCompQuat]
      ring
    · have hZp := twoOscPartition_pos hp0 hp1 h1 h2 τ
      have ha1 : 0 < twoOscAmp1 p₀ h1 h2 τ :=
        div_pos (mul_pos (Real.sqrt_pos.mpr hp0) (Real.exp_pos _)) (Real.sqrt_pos.mpr hZp)
      have ha2 : 0 < twoOscAmp2 p₀ h1 h2 τ :=
        div_pos (mul_pos (Real.sqrt_pos.mpr (by linarith)) (Real.exp_pos _)) (Real.sqrt_pos.mpr hZp)
      simp only [twoOscCompQuat]
      have hpos : 0 < (h1 - h2) ^ 2 * twoOscAmp1 p₀ h1 h2 τ ^ 2 * twoOscAmp2 p₀ h1 h2 τ ^ 2 :=
        by positivity
      linarith
  have hPartC6 : ∀ (h1 h2 h2' mu beta E_tot ε : ℝ) (M : ℕ),
      0 < beta → 0 ≤ h2' → h2' < h2 → h2 < h1 → 0 < ε → ε < 1 / 2 →
      let Δ_hard := h1 - h2
      let Δ_easy := h1 - h2'
      let g1_h := balancedG1Eff mu beta E_tot M h1 h2
      let g2_h := balancedG2Eff mu beta E_tot M h1 h2
      let g1_e := balancedG1Eff mu beta E_tot M h1 h2'
      let g2_e := balancedG2Eff mu beta E_tot M h1 h2'
      let q_bal_h := twoOscCompQuat (1 / 2) g1_h g2_h
      let q_bal_e := twoOscCompQuat (1 / 2) g1_e g2_e
      g1_e = g1_h ∧
      HasDerivAt (fun t => (twoOscCompQuat (1 / 2) h1 h2 t).re ^ 2 -
        (twoOscCompQuat (1 / 2) h1 h2 t).imI ^ 2) Δ_hard 0 ∧
      HasDerivAt (fun t => (twoOscCompQuat (1 / 2) h1 h2' t).re ^ 2 -
        (twoOscCompQuat (1 / 2) h1 h2' t).imI ^ 2) Δ_easy 0 ∧
      (twoOscCompQuat (1 / 2) h1 h2 (twoOscSettleTime Δ_hard ε)).re ^ 2 = 1 - ε ∧
      (twoOscCompQuat (1 / 2) h1 h2' (twoOscSettleTime Δ_easy ε)).re ^ 2 = 1 - ε ∧
      0 < twoOscSettleTime Δ_easy ε ∧
      twoOscSettleTime Δ_easy ε < twoOscSettleTime Δ_hard ε ∧
      g1_h - g2_h = beta * (h1 ^ 2 - h2 ^ 2) ∧
      g1_e - g2_e = beta * (h1 ^ 2 - h2' ^ 2) ∧
      0 < g1_h - g2_h ∧ g1_h - g2_h < g1_e - g2_e ∧
      (∀ τ : ℝ, HasDerivAt q_bal_h
        (loheRHS (q_bal_h τ) (-diagDriveQuat ![g1_h, g2_h, 0, 0] (q_bal_h τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt q_bal_e
        (loheRHS (q_bal_e τ) (-diagDriveQuat ![g1_e, g2_e, 0, 0] (q_bal_e τ))) τ) ∧
      HasDerivAt (fun t => (q_bal_h t).re ^ 2 - (q_bal_h t).imI ^ 2) (g1_h - g2_h) 0 ∧
      HasDerivAt (fun t => (q_bal_e t).re ^ 2 - (q_bal_e t).imI ^ 2) (g1_e - g2_e) 0 ∧
      (q_bal_h (twoOscSettleTime (g1_h - g2_h) ε)).re ^ 2 = 1 - ε ∧
      (q_bal_e (twoOscSettleTime (g1_e - g2_e) ε)).re ^ 2 = 1 - ε ∧
      0 < twoOscSettleTime (g1_e - g2_e) ε ∧
      twoOscSettleTime (g1_e - g2_e) ε < twoOscSettleTime (g1_h - g2_h) ε ∧
      uncompG1Eff mu beta M h1 h2 - uncompG2Eff mu beta M h1 h2 = g1_h - g2_h ∧
      (∀ τ : ℝ, twoOscCompQuat (1 / 2)
        (uncompG1Eff mu beta M h1 h2) (uncompG2Eff mu beta M h1 h2) τ = q_bal_h τ) ∧
      uncompG1Eff mu beta M h1 h2' - uncompG2Eff mu beta M h1 h2' = g1_e - g2_e ∧
      (∀ τ : ℝ, twoOscCompQuat (1 / 2)
        (uncompG1Eff mu beta M h1 h2') (uncompG2Eff mu beta M h1 h2') τ = q_bal_e τ) := by
    intro h1 h2 h2' mu beta E_tot ε M hbeta hh2' hh2'2 hh21 hε0 hε1
    dsimp only
    set g1_h := balancedG1Eff mu beta E_tot M h1 h2
    set g2_h := balancedG2Eff mu beta E_tot M h1 h2
    set g1_e := balancedG1Eff mu beta E_tot M h1 h2'
    set g2_e := balancedG2Eff mu beta E_tot M h1 h2'
    have hg1_eq : g1_e = g1_h := by
      have h := (hPartC1 mu beta E_tot h1 h2 h2' M).2.1
      linarith
    have hgap_h : 0 < h1 - h2 := by linarith
    have hgap_e : 0 < h1 - h2' := by linarith
    have hderiv_h := (twoOscCompQuat_properties (p₀ := 1 / 2) (by norm_num) (by norm_num) h1 h2 0 0).2.2.2.2.2.1 0
    have hderiv_e := (twoOscCompQuat_properties (p₀ := 1 / 2) (by norm_num) (by norm_num) h1 h2' 0 0).2.2.2.2.2.1 0
    have hval0 : ∀ s₁ s₂ : ℝ,
        (twoOscCompQuat (1 / 2) s₁ s₂ 0).re ^ 2 = 1 / 2 ∧
        (twoOscCompQuat (1 / 2) s₁ s₂ 0).imI ^ 2 = 1 / 2 := fun s₁ s₂ => by
      simp only [twoOscCompQuat, twoOscAmp1, twoOscAmp2, twoOscPartition, mul_zero, zero_mul,
        Real.exp_zero, mul_one]
      have h12 : (1 / 2 : ℝ) + (1 - 1 / 2) = 1 := by norm_num
      rw [h12, Real.sqrt_one, div_one, div_one, Real.sq_sqrt (by norm_num),
        show (1 : ℝ) - 1 / 2 = 1 / 2 by norm_num, Real.sq_sqrt (by norm_num)]
      exact ⟨rfl, rfl⟩
    have hdh0 : HasDerivAt (fun t => (twoOscCompQuat (1 / 2) h1 h2 t).re ^ 2 -
        (twoOscCompQuat (1 / 2) h1 h2 t).imI ^ 2) (h1 - h2) 0 := by
      convert hderiv_h using 1
      rw [(hval0 h1 h2).1, (hval0 h1 h2).2]; ring
    have hde0 : HasDerivAt (fun t => (twoOscCompQuat (1 / 2) h1 h2' t).re ^ 2 -
        (twoOscCompQuat (1 / 2) h1 h2' t).imI ^ 2) (h1 - h2') 0 := by
      convert hderiv_e using 1
      rw [(hval0 h1 h2').1, (hval0 h1 h2').2]; ring
    have hs_h := twoOscSettleTime_exact hgap_h hε0 hε1
    have hs_e := twoOscSettleTime_exact hgap_e hε0 hε1
    have hlog_pos : 0 < Real.log ((1 - ε) / ε) :=
      Real.log_pos (by rw [one_lt_div hε0]; linarith)
    have htau_lt : twoOscSettleTime (h1 - h2') ε < twoOscSettleTime (h1 - h2) ε := by
      unfold twoOscSettleTime
      exact div_lt_div_of_pos_left hlog_pos (by linarith) (by linarith)
    have hgd_h : g1_h - g2_h = beta * (h1 ^ 2 - h2 ^ 2) := by
      simp only [g1_h, g2_h]
      unfold balancedG1Eff balancedG2Eff effWinningDrive effRivalDrive balancedBgEnergy
      ring
    have hgd_e : g1_e - g2_e = beta * (h1 ^ 2 - h2' ^ 2) := by
      simp only [g1_e, g2_e]
      unfold balancedG1Eff balancedG2Eff effWinningDrive effRivalDrive balancedBgEnergy
      ring
    have hgd_h_pos : 0 < g1_h - g2_h := by
      rw [hgd_h]
      have hsq : h2 ^ 2 < h1 ^ 2 := by nlinarith
      exact mul_pos hbeta (by linarith)
    have hgd_lt : g1_h - g2_h < g1_e - g2_e := by
      rw [hgd_h, hgd_e]
      have hsq : h2' ^ 2 < h2 ^ 2 := by nlinarith
      nlinarith
    have hgd_e_pos : 0 < g1_e - g2_e := lt_trans hgd_h_pos hgd_lt
    -- Directly instantiate Part (c5) Lohe ODE & exact settling on balanced quadratic drives
    -- (valid even when g2_h ≤ 0 or g2_e ≤ 0!)
    have hbal_h_c5 := hPartC5 (1 / 2) g1_h g2_h 0 0 (by norm_num) (by norm_num) (by linarith)
    have hbal_e_c5 := hPartC5 (1 / 2) g1_e g2_e 0 0 (by norm_num) (by norm_num) (by linarith)
    have hbal_h_ode : ∀ τ : ℝ, HasDerivAt (twoOscCompQuat (1 / 2) g1_h g2_h)
        (loheRHS (twoOscCompQuat (1 / 2) g1_h g2_h τ)
          (-diagDriveQuat ![g1_h, g2_h, 0, 0] (twoOscCompQuat (1 / 2) g1_h g2_h τ))) τ :=
      fun τ => by simpa [sub_zero] using hbal_h_c5.2.2.1 τ
    have hbal_e_ode : ∀ τ : ℝ, HasDerivAt (twoOscCompQuat (1 / 2) g1_e g2_e)
        (loheRHS (twoOscCompQuat (1 / 2) g1_e g2_e τ)
          (-diagDriveQuat ![g1_e, g2_e, 0, 0] (twoOscCompQuat (1 / 2) g1_e g2_e τ))) τ :=
      fun τ => by simpa [sub_zero] using hbal_e_c5.2.2.1 τ
    have hbal_dh0 : HasDerivAt (fun t => (twoOscCompQuat (1 / 2) g1_h g2_h t).re ^ 2 -
        (twoOscCompQuat (1 / 2) g1_h g2_h t).imI ^ 2) (g1_h - g2_h) 0 := by
      convert hbal_h_c5.2.2.2.2.1 0 using 1
      rw [(hval0 g1_h g2_h).1, (hval0 g1_h g2_h).2]; ring
    have hbal_de0 : HasDerivAt (fun t => (twoOscCompQuat (1 / 2) g1_e g2_e t).re ^ 2 -
        (twoOscCompQuat (1 / 2) g1_e g2_e t).imI ^ 2) (g1_e - g2_e) 0 := by
      convert hbal_e_c5.2.2.2.2.1 0 using 1
      rw [(hval0 g1_e g2_e).1, (hval0 g1_e g2_e).2]; ring
    have hs_gh := twoOscSettleTime_exact hgd_h_pos hε0 hε1
    have hs_ge := twoOscSettleTime_exact hgd_e_pos hε0 hε1
    have htau_g_lt : twoOscSettleTime (g1_e - g2_e) ε < twoOscSettleTime (g1_h - g2_h) ε := by
      unfold twoOscSettleTime
      exact div_lt_div_of_pos_left hlog_pos (by linarith) (by linarith)
    -- Exact common-mode blindness of S³ loheRHS: balanced vs uncompensated drives
    have hunc_gap_h : uncompG1Eff mu beta M h1 h2 - uncompG2Eff mu beta M h1 h2 = g1_h - g2_h := by
      simp only [g1_h, g2_h]
      unfold uncompG1Eff uncompG2Eff balancedG1Eff balancedG2Eff effWinningDrive effRivalDrive
        balancedBgEnergy
      ring
    have hunc_traj_h : ∀ τ : ℝ, twoOscCompQuat (1 / 2)
        (uncompG1Eff mu beta M h1 h2) (uncompG2Eff mu beta M h1 h2) τ =
        twoOscCompQuat (1 / 2) g1_h g2_h τ := fun τ => by
      set c := -(beta * (balancedBgEnergy E_tot h1 h2 / (M : ℝ)))
      have hg1_sh : g1_h = uncompG1Eff mu beta M h1 h2 + c := by
        simp only [g1_h, c]
        unfold balancedG1Eff uncompG1Eff effWinningDrive balancedBgEnergy
        ring
      have hg2_sh : g2_h = uncompG2Eff mu beta M h1 h2 + c := by
        simp only [g2_h, c]
        unfold balancedG2Eff uncompG2Eff effRivalDrive balancedBgEnergy
        ring
      rw [hg1_sh, hg2_sh]
      exact ((twoOscCompQuat_properties (p₀ := 1 / 2) (by norm_num) (by norm_num)
        (uncompG1Eff mu beta M h1 h2) (uncompG2Eff mu beta M h1 h2) c 0).1 τ).symm
    have hunc_gap_e : uncompG1Eff mu beta M h1 h2' - uncompG2Eff mu beta M h1 h2' = g1_e - g2_e := by
      simp only [g1_e, g2_e]
      unfold uncompG1Eff uncompG2Eff balancedG1Eff balancedG2Eff effWinningDrive effRivalDrive
        balancedBgEnergy
      ring
    have hunc_traj_e : ∀ τ : ℝ, twoOscCompQuat (1 / 2)
        (uncompG1Eff mu beta M h1 h2') (uncompG2Eff mu beta M h1 h2') τ =
        twoOscCompQuat (1 / 2) g1_e g2_e τ := fun τ => by
      set c := -(beta * (balancedBgEnergy E_tot h1 h2' / (M : ℝ)))
      have hg1_sh : g1_e = uncompG1Eff mu beta M h1 h2' + c := by
        simp only [g1_e, c]
        unfold balancedG1Eff uncompG1Eff effWinningDrive balancedBgEnergy
        ring
      have hg2_sh : g2_e = uncompG2Eff mu beta M h1 h2' + c := by
        simp only [g2_e, c]
        unfold balancedG2Eff uncompG2Eff effRivalDrive balancedBgEnergy
        ring
      rw [hg1_sh, hg2_sh]
      exact ((twoOscCompQuat_properties (p₀ := 1 / 2) (by norm_num) (by norm_num)
        (uncompG1Eff mu beta M h1 h2') (uncompG2Eff mu beta M h1 h2') c 0).1 τ).symm
    exact ⟨hg1_eq, hdh0, hde0, hs_h.2.1, hs_e.2.1, hs_e.1, htau_lt,
      hgd_h, hgd_e, hgd_h_pos, hgd_lt,
      hbal_h_ode, hbal_e_ode, hbal_dh0, hbal_de0, hs_gh.2.1, hs_ge.2.1, hs_ge.1, htau_g_lt,
      hunc_gap_h, hunc_traj_h, hunc_gap_e, hunc_traj_e⟩
  exact ⟨⟨hPartA1, hPartA2, hPartA3, hPartA4⟩, ⟨hPartB1, hPartB2, hPartB3⟩,
    ⟨hPartC1, hPartC2, hPartC3, hPartC4, hPartC5, hPartC6⟩⟩

end HomeostaticTailStability

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS — BOTH `.rooted`)
    ============================================================================ -/

def node_majority_filter_inversion_and_bijective_equivariance_blind_spot : NodeMeta :=
  { decl := ``majority_filter_inversion_and_bijective_equivariance_blind_spot,
    rung := 0, kind := .proven, root := .rooted,
    title := "MAJORITY-FILTER INVERSION PHASE TRANSITION, BIJECTIVE EQUIVARIANCE BLIND SPOT & GROUNDED / CONSENSUS LOHE ESCAPE (LOHERHS & MOTHERPRIMITIVE ROOTING) - proves: (a) exact odd-draw majority phase transition at p = 1/2 (maj3Prob p - p = p(1-p)(2p-1), maj5Prob p - maj3Prob p = 3p^2(1-p)^2(2p-1), general majOddProb(k+1) p - majOddProb k p = C(2k+1,k) p^(k+1)(1-p)^(k+1)(2p-1), antisymmetry, explicit repelling slope HasDerivAt maj3Prob (3/2) (1/2) with 3/2 > 1): systematic misconception bias p in (1/2, 1) strictly amplifies wrong majorities and erodes true retention (at p = 4/5: maj3Prob = 112/125 > 4/5, retention 1/5 -> 13/125; maj5Prob = 2944/3125, retention 181/3125) while minority noise p in (0, 1/2) is strictly suppressed; (b) for all n >= 1 and r >= 2, exact pairwise single-sector equivariance precision characterization singleSectorTau f r = 1 iff Bijective f AND pooledSingleSectorTau f r = 1 iff Bijective f (with 0 < singleSectorTau, pooledSingleSectorTau <= 1, matching both D*B and d434_body.py's pooled quartic), plus obsDeterminism < 1 on any same-source conflict, proving every bijection pi in Perm(Fin n) (n >= 2, r >= 2) attains D = B = tau = pooledTau = 1 even as a complete derangement of sigma, instantiated on Fin 4 derangements truePerm4, wrongBijA4, wrongBijB4 whose uniform [1,1,1] superposition gives true share 1/3 < 2/3, outvotes truth at x = 0 (1 < 2, margin -1), and 3-way ties (1 = 1 = 1) on x = 1,2,3; and (c) separate matched-baseline escapes built directly from the sector precision definitions and honest consensus failure converses coupled into Foundation.Rung0.loheRHS and MotherPrimitive quatBondEnergy: on K = 3 blindSpotSectors3, anchor-residual unifiedSectorTau ([1, 1/3, 1/3]) reverses uniform singleSectorTau Lohe drift from velocity -1/2 (energy rate +1/2, limit 1/sqrt(5) < 1/sqrt(2)) to +1/6 (energy rate -1/6, limit 3/sqrt(13) > 1/sqrt(2)), whereas agreement-based consensusSectorTau fails on K = 3 ([0, 1/8, 1/8], readout 0 < 1/4) and ties on colluding K = 4 ([1/3, 1/3, 1/3, 1/3], 2/3 = 2/3), while on non-colluding K = 4 consensusSectors4 it breaks the uniform singleSectorTau 0-velocity tie (2 = 2, limit 1/sqrt(2)) into [1/3, 1/3, 1/12, 1/12] (velocity +1/4, energy rate -1/4, limit 4/sqrt(17) > 1/sqrt(2))",
    paper := "EquivarianceBlindSpotAndHomeostaticTailStability.lean; BridgeLohe.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean; d434 Stage S3 M1" }

def node_homeostatic_cascade_tail_vs_damped_hbar_stability : NodeMeta :=
  { decl := ``homeostatic_cascade_tail_vs_damped_hbar_stability,
    rung := 0, kind := .proven, root := .rooted,
    title := "HOMEOSTATIC H_BAR CASCADE TAIL VS. STORED-FLOOR-DAMPED STABILITY, MEAN-BALANCED G1_EFF INVARIANCE & COMMON-MODE-BLIND LOHERHS SETTLING (LOHERHS & MOTHERPRIMITIVE ROOTING) - proves: (a) under upper-capped UnconditionalBgHbar with persistent background stream bg >= bg_lo > h_hub (hMax > h_hub, 0 < alpha <= 1), hBar strictly exceeds h_hub, drives hubPhase1Margin < 0, and triggers hubDupRecruitStep = 1 permanently for all t >= explicit closed-form cascadeExceedStep, while tight-capacity M = nHub + nRare banks with kDup duplicate hub recruits leave nRare - kDup free slots, starve min(nRare, kDup) rares with combinatorial pigeonhole non-injectivity, and reproduce seed 43428 (64 = 16 + 48, kDup = 7 -> 23 hub slots -> 41 free -> 7 starved vs 0 at kDup = 0); (b) both hard-capped dampedSafeBgHbarTraj (cap = min(hMax, hFloor - deltaSafe)) and headroom-damped smoothDampedBgHbarTraj, whose update map is kernel-verified globally C^1 in bg for every hBar < cap (HasDerivAt with Continuous smoothDampedBgHbarDeriv matching alpha at bg = hBar), preserve unconditional upper safety and unconditional lower-floor invariance min(h0, hMin) <= traj t for any hMin-lower-bounded stream, keep every stored hub h_hub >= hFloor at strictly positive Phase-1 margin >= deltaSafe > 0 (strictly > deltaSafe > 0 smoothly) formally coupled to hubDupRecruitStep = 0, hubReRecruitCount = 0, totalHubDupRecruits = 0, and tightRareStarved(..., totalHubDupRecruits) = 0, while preserving monotone novel-cue ascent and Tendsto convergence to any novel drive bg_novel < cap; and (c) mean-balanced background energy E_bg = E_tot - h1^2 - h2^2 (realized by nonnegative (2 + n_bg)-register vector) holds g1_eff identically invariant (Delta g1_eff = 0 vs uncompensated -(beta/M)(h2'^2 - h2^2) != 0), while on the exact global S^3 subset H two-oscillator competition ODE HasDerivAt (twoOscCompQuat p0 h1 h2) (loheRHS ... (-diagDriveQuat ...)) tau for arbitrary real h2 < h1 (including negative lateral-inhibition drives balancedG2Eff <= 0), common-mode shifts cancel identically in loheRHS, separation velocity scales linearly with pure rival gap Delta = h1 - h2 > 0, MotherPrimitive twoOscMotherEnergy dissipates at -Delta^2 p1 p2 = -||loheRHS||^2 < 0, and for all 0 <= h2' < h2 < h1 (including h2' = 0 zero-rival control) linear, mean-balanced quadratic (g1_bal, g2_bal), and uncompensated quadratic (uncompG1Eff, uncompG2Eff) drives achieve exact 1 - eps settling with strictly faster twoOscSettleTime under easier rivals and identical S^3 loheRHS trajectories between balanced and uncompensated drives (proving d434 D6.1's g1_eff-drift confound cannot affect relative S^3 loheRHS competition)",
    paper := "EquivarianceBlindSpotAndHomeostaticTailStability.lean; BridgeLohe.lean; MotherPrimitive.lean; TimeAsDepthAndAdaptiveSettling.lean; d434 Stage S3 M2 Gate #30 & m2 D6.1" }

end Foundation.Rung0.EquivarianceBlindSpotAndHomeostaticTailStability
