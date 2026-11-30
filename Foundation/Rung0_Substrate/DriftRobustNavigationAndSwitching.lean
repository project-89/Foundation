/-
Rung 0 (substrate) — SLAM DRIFT DOORWAY APERTURE THRESHOLD, SPATIAL MAP TRANSFER
SCAR TRADE-OFF & RESPAWN FRAME RESET, THERMODYNAMIC LEDGER FALSIFIABILITY, AND
BIDIRECTIONAL CHIRAL RING SWITCHING
(Wave 14 Track C formalization motivated by the geometric and falsifiability mechanisms
identified in the `d428` adversarial audit: `B2` drifted doorway pinching, `B1`/`GL3`
persisted false-scar vs `Wiped` map transfer and respawn teleport frame-reset, `D5`
dynamic `ChiralRing` bidirectional sign switching vs static constant-`α₀`, and `M1`
non-tautological thermodynamic ledger falsifiability; bridging
`SpatialConductanceNavigation`, `FiberBundleCurvatureAndScaling`, `Spine`, `ChiralRing`,
`StuartLandauReciprocalCLR`, and `ChiralStrategyAndGaugeComposition`).

WHAT THIS MODULE PROVES (4 kernel-checked `NodeMeta` theorems — 3 `.rooted` coupled theorems
plus 1 cleanly factored `.mathematics` algebraic ledger theorem consumed by Theorem 4;
zero `sorry`, zero custom axioms):

1. **SLAM Drift Doorway Aperture & Universal Pinching Impossibility Theorem
   (`slam_drift_doorway_aperture_threshold`, `.rooted` via `SpatialConductanceNavigation`,
   `Coupling`, & Wave 13 Thm 4 `multiscale_conductance_doorway_nonpinching`):**
   Extends `FiberBundleCurvatureAndScaling.multiscale_conductance_doorway_nonpinching` from
   zero pose error (`ε = 0`) to bounded SLAM pose drift `|δ| ≤ ε` (`0 ≤ ε`) and wall scar cut
   radius `0 ≤ r_cut` on a 1D doorway `(a, b)` of physical width `doorwayWidth a b := b - a`:
   - **(a) Effective drifted aperture contraction:**
     - Exact bounded-drift multi-contact scar smearing unions:
       `(∃ δ_L, |δ_L| ≤ ε ∧ |y - (a + δ_L)| ≤ r_cut) ↔ a - r_cut - ε ≤ y ∧ y ≤ a + r_cut + ε`
       (and symmetrically `[b - r_cut - ε, b + r_cut + ε]` at the right wall `b`);
     - Exact guaranteed un-cut open doorway interval equivalence: `y ∈ (a, b)` escapes ALL
       bounded-drift left and right scars iff `y ∈ (a + r_cut + ε, b - r_cut - ε)`, of width
       `effectiveDoorwayWidth a b ε r_cut = doorwayWidth a b - 2 * ε - 2 * r_cut`;
     - Exact open-cell drift immunity: for any `h > 0`, every point of open cell
       `(x₀ + k*h - h/2, x₀ + k*h + h/2)` lies in `(a, b)` and escapes all bounded-drift scars
       iff `cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h k`;
     - Shifted-inflated wall boundary bounds `driftedLeft a r_cut δ_L := max a (a + δ_L + r_cut) ≤ a + r_cut + ε`
       and `b - r_cut - ε ≤ min b (b + δ_R - r_cut) =: driftedRight b r_cut δ_R` for all `|δ_L|, |δ_R| ≤ ε`,
       attained with equality at explicit opposite-sign drift `(δ_L, δ_R) = (ε, -ε)`.
   - **(b) Sharp drift-robust non-pinching grid threshold & `SpatialConductanceNavigation` bridge:**
     - **(b1)** Exact equivalence for every `h > 0` across all three quantifications (contracted
       aperture, uniform-in-drift cell existence, and adaptive-per-drift cell existence):
       each holds for all grid phases `x₀` iff `h ≤ effectiveDoorwayWidth a b ε r_cut / 2`;
     - **(b2)** Open-window & phase-universal PDE transmission: for `0 < h` and ANY window shift `k_off`
       covering a contracted-aperture fitting cell (`∃ k : Fin N, cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h (k_off + k)`),
       across ALL bounded drifts `|δ_L|, |δ_R| ≤ ε`, `rasterDoorwayCoupling` admits a unique
       equilibrium `ψ*` with `0 < ψ* (Sum.inl 1)` and, when `S (Sum.inl 1) = 0`, an open doorway
       cell `k` with `0 < bondFlux g ψ* (Sum.inl 1) (Sum.inr k)`; and when `1 ≤ N` and
       `0 < h ≤ effectiveDoorwayWidth a b ε r_cut / 2`, such a shift `k_off` exists for EVERY phase `x₀`;
     - **(b3)** Explicit coarse-grid blackout: when `effectiveDoorwayWidth a b ε r_cut / 2 < h`,
       at the explicit opposite-sign drift `(ε, -ε)` and adversarial midpoint phase `x₀ = (a + b - h) / 2`,
       `rasterDoorwayCoupling` is identically zero (`∀ u v, g u v = 0`), forcing
       `ψ* (Sum.inl 1) = 0`, `ψ* (Sum.inl 0) = S (Sum.inl 0) / κ (Sum.inl 0)`, and zero flux on all edges.
   - **(c) Universal two-pass pinching impossibility above `((b - a) - 2*r_cut) / 2 ≤ ε` (`d428 B2`):**
     `effectiveDoorwayWidth a b ε r_cut ≤ 0 ↔ (doorwayWidth a b - 2 * r_cut) / 2 ≤ ε`; whenever
     `(doorwayWidth a b - 2 * r_cut) / 2 ≤ ε`, bounded-drift scars cover all of `[a, b]`, and at
     the explicit opposite-sign drift `(ε, -ε)` (`|ε| ≤ ε, |-ε| ≤ ε`), NO grid cell fits un-cut for
     ANY `h > 0`, ANY phase `x₀`, and ANY `k : ℤ`, making `rasterDoorwayCoupling` identically zero
     and forcing `ψ* (Sum.inl 1) = 0` and zero flux on all edges at EVERY positive resolution `h > 0`.
   - **(d) Exact rigid single-offset aperture & pinching law (`δ_L = δ_R = d`):**
     Under one consistent rigid pose offset `d` applied to both walls (`δ_L = δ_R = d`),
     `driftedRight b r_cut d - driftedLeft a r_cut d = rigidDriftedWidth a b r_cut d := doorwayWidth a b - r_cut - max |d| r_cut`
     (sign-symmetric: `rigidDriftedWidth a b r_cut (-d) = rigidDriftedWidth a b r_cut d`),
     and rigid universal pinching (`driftedRight ≤ driftedLeft`) holds **if and only if**
     `doorwayWidth a b - r_cut ≤ max |d| r_cut` (making `rasterDoorwayCoupling` identically zero and
     forcing `ψ* (Sum.inl 1) = 0` for every `h > 0, x₀, k_off`), quantitatively separating single-pass
     rigid offset pinching from two-pass opposite-sign pinching!

2. **Spatial Map Transfer Scar Trade-Off & Respawn Frame-Reset Theorem
   (`spatial_map_transfer_scar_tradeoff_and_frame_reset`, `.rooted` via Theorem 1,
   `SpatialConductanceNavigation`, & `Coupling`):**
   Directly consumes **Theorem 1** (`slam_drift_doorway_aperture_threshold`):
   - **(a1) Direct Theorem 1 drift-induced false-scar bottleneck dominance (`g_scar0`, `g_true`, and `Wiped` strictly beat drifted `Intact`):**
     Given a **zero-drift scar-passable** doorway window (`∃ k : Fin N, cellFitsDoorway (a + r_cut) (b - r_cut) x₀ h (k_off + k)`,
     so BOTH the unscarred physical map `g_true` AND the zero-drift scarred map `g_scar0` ARE open —
     forcing `0 < ε` and ruling out pinching caused solely by over-inflated `r_cut`!) and supercritical
     two-pass drift `(doorwayWidth a b - 2 * r_cut) / 2 ≤ ε`:
     - For EVERY drift pair `(δ_L, δ_R)`, `rasterDoorwayCoupling ... (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R) ... ≤ g_true`;
     - At explicit opposite-sign drift `(ε, -ε)`, the persisted drifted map `g_pers` is identically zero
       (`ψ_pers (Sum.inl 1) = 0`, zero flux), whereas `g_scar0`, `g_true`, and the blank `Wiped` map
       `g_wiped := blankDoorwayCoupling N g₀` ALL maintain strictly positive `ψ (Sum.inl 1) > 0 = ψ_pers (Sum.inl 1)`
       and strictly positive goalward flux (with `g_scar0` and `g_true` guaranteeing flux specifically
       into a physically fitting cell)!
   - **(a2) General two-room false-cut dominance on arbitrary universe-0 finite graphs `{ι : Type}`:**
     For symmetric `g_pers, g_wiped : Coupling ι` that agree identically inside `A` and inside `Aᶜ`,
     if `g_pers` seals the source-free room `A` while `g_wiped` keeps an open doorway `(v_d, u_d)`
     reachable from `u_goal ∉ A` and reaching all of `A`, then `∀ u v, g_pers u v ≤ g_wiped u v`
     (proved from agreement + cut + symmetry), `∀ u ∈ A, 0 = ψ_pers u < ψ_wiped u`, `g_pers` has
     zero flux on `A`, and `g_wiped` has strictly positive cross-cut goalward flux (at `(u_d, v_d)` when unique).
   - **(a3) Drift-free dead-end scar pruning strictly improves over `Wiped` (`0 < ψ_wiped u < ψ_pers u`):**
     On any finite symmetric graph with a source-free dead-end branch `B` (`S|_B = 0`) attached to
     `Bᶜ` at a single junction `u₀ ∉ B`, pruning dead-end leakage bonds (`g_pers = 0` on `Bᶜ × B`,
     `g_pers = g_wiped` on `Bᶜ × Bᶜ`) gives `ψ_wiped x ≤ ψ_pers x` everywhere on `Bᶜ`, and whenever
     `u_goal ∉ B` (`0 < S u_goal`) reaches `u₀` in `g_pers` and `g_wiped` has an open leakage bond
     `0 < g_wiped u₀ y₀` (`y₀ ∈ B`), strictly `0 < ψ_wiped u < ψ_pers u` at EVERY corridor vertex `u`
     reachable from `u₀` in `g_pers` (with a kernel-certified 4-cycle 2-junction bypass counterexample
     in `NonVacuityExamples` proving every other hypothesis holds while `hsingle` fails!).
   - **(b) Respawn teleportation, kidnapped-robot minimax floor & same-doorway chart-reset contrast (`d428 B1`):**
     - **(b1)** In any universe-0 `[NormedAddCommGroup E]`: triangle bounds
       `‖x_end - x_start‖ - poseError x_hat_prev x_end ≤ poseError x_hat_prev x_start ≤ ‖x_end - x_start‖ + poseError x_hat_prev x_end`
       (tight at `x_hat_prev = x_end`), **kidnapped-robot minimax floor**
       `‖x₁ - x₂‖ / 2 ≤ max (poseError x_hat_blind x₁) (poseError x_hat_blind x₂)` for any estimator
       `x_hat_blind` independent of which respawn `x₁` vs `x₂` occurred, and exact `poseError x_start x_start = 0`
       under chart reset;
     - **(b2)** Rigid single-teleport blackout vs chart-reset transmission on the **SAME** doorway
       `(a, b)`, `r_cut`, `h > 0`, `x₀`, `k_off` using the signed teleport offset `d := x_hat_prev - x_start`
       (pinching depends only on `|d|`, sign-invariant by Theorem 1(d)): whenever
       `doorwayWidth a b - r_cut ≤ |x_end - x_start| - poseError x_hat_prev x_end`, Theorem 1(d) makes
       `g_unreset := rasterDoorwayCoupling N (driftedLeft a r_cut d) (driftedRight b r_cut d) x₀ h k_off g₀`
       identically zero (`ψ_unreset (Sum.inl 1) = 0`, zero flux for EVERY `h > 0`), whereas whenever
       `k_off` covers a cell fitting `[a + r_cut, b - r_cut]` (guaranteed to exist for every phase `x₀`
       when `1 ≤ N` and `0 < h ≤ (doorwayWidth a b - 2 * r_cut) / 2`), chart reset (`d = 0`) achieves
       `0 = ψ_unreset (Sum.inl 1) < ψ_reset (Sum.inl 1)` and strictly positive doorway flux!
     - **(b3)** Multi-pass opposite-sign drift-budget corollary: when two wall passes accumulate
       independent opposite-sign errors within budget `ε_unreset = poseError x_hat_prev x_start`,
       Theorem 1(c) pinches at the lower two-pass threshold `(doorwayWidth a b - 2 * r_cut) / 2 ≤ |x_end - x_start| - poseError x_hat_prev x_end`.

3. **Thermodynamic Ledger Non-Tautology & Sharp Falsifiability Characterization
   (`thermo_ledger_nontautology_and_falsifiability`, `.mathematics`):**
   Standalone pure-algebra falsifiability theorem for
   `thermoMargin W T_act I_tot I_phi C_0 n_carved := W / T_act + I_tot - (I_phi * (I_tot + Real.log n_carved) - C_0)`:
   - Exact algebraic violation equivalence:
     `thermoMargin < 0 ↔ W / T_act + (1 - I_phi) * I_tot + C_0 < I_phi * Real.log n_carved`;
   - **Sharp falsifiability iff** over admissible parameter tuples (`0 < T_act, 0 ≤ I_phi ≤ 1, 0 < n_carved`):
     `(∃ W I_tot C_0, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧ thermoMargin W T_act I_tot I_phi C_0 n_carved < 0) ↔ 0 < I_phi ∧ 1 < n_carved`
     (identifying BOTH tautology walls: `n_carved ≤ 1` — including single-floor `n_carved = 1` — AND `I_phi = 0`!),
     while strict satisfaction (`0 < thermoMargin`) is always realizable;
   - Explicit `d428` constructive witnesses at `n_carved = 6, I_phi = 1`:
     `thermoMargin 0 T_act I_tot 1 0 6 = -Real.log 6 < 0` vs `0 < thermoMargin 2 1 I_tot 1 0 6`.

4. **Bidirectional `ChiralRing` Switching vs. Static Orientation Trap & Spine-Rooted Ring Dissipation Ledger
   (`chiral_ring_bidirectional_switching_and_ledger_falsifiability`, `.rooted` via `Spine.canonPhaseFlow`,
   `ChiralRing`, `slQuarterTurn`, & Wave 12 Thm 3 `whisker_chiral_wall_following_invariance`):**
   - **(a1) Static orientation trap, fair all-target `≤ ⌊N/2⌋` upper bound, and mid-walk sign switching on `ZMod N` (`N ≥ 3`):**
     - For any fixed unit step `step ∈ {1, -1}` and start `s₀ : ZMod N`, the mirror target
       `goal := s₀ - step` is unreachable for all `t < N - 1` and hit at `t = N - 1`, whereas
       sign reversal `-step` hits `goal` in `1` step;
     - **Fair all-target upper bound:** across ALL targets `g : ZMod N`, a sign-choosing walker
       reaches every target in at most `N / 2` steps (vs worst-case `N - 1` for any fixed sign);
     - **Genuine mid-walk switching (`ringWalkSeq`):** for every `k : ℕ`, walking `+step` for `k`
       ticks and switching mid-walk to `-step` arrives at `goal = s₀ - step` at tick `2 * k + 1`
       (strictly earlier than `N - 1` whenever `2 * k + 1 < N - 1`).
   - **(a2) Direct Spine `ChiralRing` bidirectional winding-flip weld (`q ↦ -q`) & sharp circulation criterion:**
     `chiralRingCirculation m g q θ i = g * sin(lag (m + 1) q)` negates identically under `q ↦ -q`
     (while `reciprocalRingCoupling` gives `0` and stalls at `s₀`); exact non-stall equivalence
     `Real.sin (ChiralRing.lag (m + 1) q) = 0 ↔ ((m + 1 : ℤ) ∣ 2 * q)` (with `0 < q ∧ 2 * q < m + 1 ⇒ sin > 0`);
     whenever `0 < g` and `¬ ((m + 1 : ℤ) ∣ 2 * q)`, fixed winding `q` suffers the `N - 1` orientation
     trap while exogenous winding reversal `q ↦ -q` hits the mirror target in `1` step.
   - **(a3) Honest fixed-sign equivalence (`d428 D5`):**
     - Discrete `ZMod N`: any strictly one-signed signal `σ : ℕ → ℝ` induces the IDENTICAL walk as
       any static constant `α₀` of the same sign;
     - Continuous `SLPlane` straight-wall tangential dynamics: along trajectories solving `wallVelocity`
       with `∀ s ≥ 0, 0 < σ s` and `0 < α₀` (resp. `< 0` and `< 0`), BOTH tangential coordinates
       `s_σ, s_α` are strictly monotone of the same orientation on `[0, ∞)`, `s_σ` never reaches the
       opposite side of `s_σ 0` AND `s_α` never reaches the opposite side of `s_α 0`, and when
       `s_σ 0 = s_α 0`, `s_σ t = s_α (τ t)` via the strictly increasing reparametrization
       `τ(t) := (s_σ t - s_σ 0) / α₀`.
   - **(b) Spine-rooted `ChiralRing` Lyapunov dissipation ledger (consuming Theorem 3):**
     Defines `chiralRingDissipation m g φ := ((g : ℝ) / 2) * ∑ i, (sin(diff φ i) - sin(diff φ (i-1)))^2`
     and proves directly from `ChiralRing.directed_lyapunov` and `Spine.canonPhaseFlow` that along
     any trajectory of the Spine directed ring flow (`ω = 0, d = 0`), `d/dt (ringEnergy (φ t)) = -chiralRingDissipation m g (φ t) ≤ 0`.
     Evaluating `thermoMargin` at `W := chiralRingDissipation m g φ`:
     - Whenever `0 < n_carved` and (`n_carved ≤ 1` OR `I_phi = 0`) (`0 ≤ I_phi ≤ 1, 0 ≤ I_tot, 0 ≤ C_0, 0 < T_act`),
       `thermoMargin ≥ C_0 ≥ 0` identically for EVERY ring state `φ` (tautology across the entire phase space!);
     - On ANY rigidly rotating twisted state `ChiralRing.twist q θ`, `chiralRingDissipation m g (twist q θ) = 0`,
       so for every `1 < n_carved` and `0 < I_phi`, `thermoMargin` at `I_tot = 0, C_0 = 0` equals
       `-(I_phi * Real.log n_carved) < 0` (and equals `-Real.log 6 < 0` for all `I_tot` at `n_carved = 6, I_phi = 1, C_0 = 0`);
     - Conversely, for every `m ≥ 1` (`m + 1 ≥ 2`), the explicit pulse perturbation `chiralPulseState m`
       (`π/2` at site `0`, `0` elsewhere) satisfies `2 * (g : ℝ) ≤ chiralRingDissipation m g (chiralPulseState m)`,
       achieving strictly positive `0 < thermoMargin` at `T_act = 1, I_phi = 1, C_0 = 0, n_carved = 6`
       whenever `1 ≤ (g : ℝ)`!

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical models motivated by
  the `d428` adversarial audit. No formal equivalence between these Lean definitions and any Python
  script or empirical benchmark in `d428` is proved here.
- **Theorem 1 scar-smearing, shifted-wall & rigid-offset scope:** Models a 1D doorway `[a, b]`
  under bounded pose error `|δ| ≤ ε` and scar cut radius `r_cut ≥ 0`, using the full-cell-containment
  convention (`cellFitsDoorway`, `[c - h/2, c + h/2] ⊆ [a_L, b_R]`) and bipartite 2-room + `N`-cell
  `rasterDoorwayCoupling` from Wave 13 Thm 4 (not a full 2D polygon rasterizer or elastic scar-healing
  process). The narrower two-pass threshold `((b - a) - 2*r_cut)/2` requires independent opposite-sign
  drifts `(ε, -ε)` written across separate left/right wall passes (or multi-contact smearing over
  `[-ε, ε]`); a single isolated point-contact ball scar `[a + δ_L - r_cut, a + δ_L + r_cut]` with
  `δ_L > r_cut` would leave `(a, a + δ_L - r_cut)` uncovered without smearing or half-space wall
  inflation. By contrast, Part (d) proves that a single rigid offset `δ_L = δ_R = d` only narrows
  the doorway via the physical-wall caps `max a ·` / `min b ·` (mixing world and map frames), giving
  exact sign-invariant width `(b - a) - r_cut - max |d| r_cut` and pinching iff `(b - a) - r_cut ≤ max |d| r_cut`.
  In coarse-grid blackout (b3), blackout holds at the adversarial midpoint phase `(a + b - h)/2`,
  not at every grid phase; when `g ≡ 0`, `ψ*(Sum.inl 1) = 0` while `ψ*(Sum.inl 0) = S(Sum.inl 0)/κ(Sum.inl 0)`.
- **Theorem 2 map-transfer & frame-reset scope:** Compares static conductance couplings on
  `Fin 2 ⊕ Fin N` and universe-0 finite types `{ι : Type}` (no online anti-Hebbian plasticity ODEs
  or partial-cut Schur complements). In Part (a1), `blankDoorwayCoupling N g₀` connects `Sum.inl 1`
  uniformly to all `N` candidate cells (ignoring wall boundaries), so its `∃ k : Fin N` positive-flux
  guarantee is a potential-level transmission property (not restricted to a physically fitting cell),
  whereas `g_true` and `g_scar0` guarantee positive flux specifically into a physically fitting cell.
  Part (a3)'s strict corridor improvement relies BOTH on single-junction attachment `u₀ ∉ B`
  (certified necessary by the 4-cycle 2-junction bypass counterexample in `NonVacuityExamples`) AND
  on strictly positive screening `κ|_B > 0` (at `κ|_B = 0`, a source-free dead-end equilibrates to
  constant `ψ(u₀)` with zero leakage current and pruning produces no gain). Part (b1) quantifies
  over universe-0 `[NormedAddCommGroup E]` and analyzes deterministic worst-case pose error
  `‖x_hat - x‖` (not probabilistic SLAM filtering or loop-closure relocalization); the kidnapped-robot
  minimax floor in (b1) is a pure normed-space lemma sitting inside this `.rooted` theorem alongside
  the rooted conductance-transfer clauses. In Part (b2), pinching depends only on `|d|` (sign-invariant
  by Theorem 1(d), so mapping world walls by `+d` vs `-d` yields the exact same aperture width).
- **Theorem 3 (`.mathematics`) & Theorem 4 (`.rooted`) scope:** `thermo_ledger_nontautology_and_falsifiability`
  is registered separately with `root := .mathematics` (pure real algebra over admissible parameter
  tuples; `n_carved ∈ (0, 1)` is an algebraic boundary rather than an integer floor count).
  In `chiral_ring_bidirectional_switching_and_ledger_falsifiability` (`root := .rooted`), Part (a)
  couples the `(m + 1)`-unit Spine `ChiralRing` (`ω = 0, d = 0`, unit amplitude) to an independent
  `ZMod N` navigation perimeter via the ternary sign readout `chiralStepSign`; because unperturbed
  `Spine.canonPhaseFlow` conserves winding number along uniformly twisted orbits (`ChiralRing.directed_wave`),
  the reversal `q ↦ -q` models an exogenous re-initialization / external phase slip rather than an
  autonomous instability of the flow. The `N - 1` vs `1` separation is target-specific (against the
  fixed walker's worst-case mirror target); across all targets, bidirectional choice upper-bounds the
  worst-case hitting time by `⌊N / 2⌋` (vs `N - 1` for fixed sign). The all-target bound and mid-walk
  schedule in (a1) and the discrete sign equivalence in (a3a) are pure discrete-walk sub-clauses paired
  with the Spine-rooted ring weld in (a2) and `SLPlane` straight-wall dynamics in (a3b). Part (a3b)'s
  `SLPlane` time reparametrization matches the tangential wall-sweep coordinate only (normal wall
  clearance is independent, and trajectories assume two-sided `HasDerivAt` on `[0, ∞)`). Part (b)
  genuinely roots `thermoMargin` in the Spine `ChiralRing` Lyapunov dissipation rate
  `chiralRingDissipation m g φ` (treating `I_tot, I_phi, C_0, T_act, n_carved` as external ledger
  parameters paired with Spine work `W`; pulse satisfaction at `T_act = 1, n_carved = 6, I_phi = 1, C_0 = 0`
  requires sufficiently strong coupling `1 ≤ g`, since sufficiently small `g > 0` still violates).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.ChiralRing
import Foundation.Rung0_Substrate.StuartLandauReciprocalCLR
import Foundation.Rung0_Substrate.SpatialConductanceNavigation
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.FiberBundleCurvatureAndScaling

namespace Foundation.Rung0.DriftRobustNavigationAndSwitching

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.SpatialConductanceNavigation
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.FiberBundleCurvatureAndScaling
open scoped BigOperators RealInnerProductSpace

/-! ============================================================================
    SECTION 1 — SLAM DRIFT DOORWAY APERTURE & UNIVERSAL PINCHING IMPOSSIBILITY
    ============================================================================ -/

section SlamDriftDoorwayAperture

/-- Physical width of a 1D doorway interval `(a, b)`: `doorwayWidth a b = b - a`. -/
def doorwayWidth (a b : ℝ) : ℝ :=
  b - a

/-- Effective left doorway boundary under left-wall pose drift `δ_L` and scar cut radius `r_cut`:
combines the physical left wall `(-∞, a]` with the shifted-inflated left wall `(-∞, a + δ_L + r_cut]`. -/
def driftedLeft (a r_cut δ_L : ℝ) : ℝ :=
  max a (a + δ_L + r_cut)

/-- Effective right doorway boundary under right-wall pose drift `δ_R` and scar cut radius `r_cut`:
combines the physical right wall `[b, ∞)` with the shifted-inflated right wall `[b + δ_R - r_cut, ∞)`. -/
def driftedRight (b r_cut δ_R : ℝ) : ℝ :=
  min b (b + δ_R - r_cut)

/-- Worst-case two-pass effective un-cut doorway width under bounded SLAM pose drift `|δ| ≤ ε`
and wall scar cut radius `r_cut`: `w_eff = (b - a) - 2 * ε - 2 * r_cut`. -/
def effectiveDoorwayWidth (a b ε r_cut : ℝ) : ℝ :=
  doorwayWidth a b - 2 * ε - 2 * r_cut

/-- Realized doorway width under a single consistent rigid pose offset `d` applied to both walls
(`δ_L = δ_R = d`) in the physical-wall-capped half-space model:
`rigidDriftedWidth a b r_cut d = (b - a) - r_cut - max |d| r_cut`. -/
def rigidDriftedWidth (a b r_cut d : ℝ) : ℝ :=
  doorwayWidth a b - r_cut - max |d| r_cut

private lemma scar_smear_union_iff (c ε r_cut y : ℝ) (hε : 0 ≤ ε) (hr : 0 ≤ r_cut) :
    (∃ δ : ℝ, |δ| ≤ ε ∧ |y - (c + δ)| ≤ r_cut) ↔
      c - r_cut - ε ≤ y ∧ y ≤ c + r_cut + ε := by
  constructor
  · rintro ⟨δ, hδ, hy⟩
    rw [abs_le] at hδ hy
    constructor <;> linarith
  · rintro ⟨hlo, hhi⟩
    refine ⟨max (-ε) (min ε (y - c)), ?_, ?_⟩
    · rw [abs_le]
      exact ⟨le_max_left _ _, max_le (by linarith) (min_le_left _ _)⟩
    · rw [abs_le]
      by_cases h1 : y - c ≤ -ε
      · have hmin : min ε (y - c) = y - c := min_eq_right (by linarith)
        have hmax : max (-ε) (min ε (y - c)) = -ε := by rw [hmin]; exact max_eq_left h1
        rw [hmax]
        constructor <;> linarith
      · by_cases h2 : ε ≤ y - c
        · have hmin : min ε (y - c) = ε := min_eq_left h2
          have hmax : max (-ε) (min ε (y - c)) = ε := by rw [hmin]; exact max_eq_right (by linarith)
          rw [hmax]
          constructor <;> linarith
        · have hmin : min ε (y - c) = y - c := min_eq_right (by linarith)
          have hmax : max (-ε) (min ε (y - c)) = y - c := by rw [hmin]; exact max_eq_right (by linarith)
          rw [hmax]
          constructor <;> linarith

private lemma rasterDoorwayCoupling_symm_local (N : ℕ) (a b x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal)
    (u v : Fin 2 ⊕ Fin N) :
    rasterDoorwayCoupling N a b x₀ h k_off g₀ u v
      = rasterDoorwayCoupling N a b x₀ h k_off g₀ v u := by
  cases u <;> cases v <;> rfl

private lemma rasterDoorwayCoupling_mono_aperture (N : ℕ) (a₁ b₁ a₂ b₂ x₀ h : ℝ) (k_off : ℤ)
    (g₀ : NNReal) (ha : a₂ ≤ a₁) (hb : b₁ ≤ b₂) (u v : Fin 2 ⊕ Fin N) :
    rasterDoorwayCoupling N a₁ b₁ x₀ h k_off g₀ u v
      ≤ rasterDoorwayCoupling N a₂ b₂ x₀ h k_off g₀ u v := by
  have himp : ∀ k : ℤ, cellFitsDoorway a₁ b₁ x₀ h k → cellFitsDoorway a₂ b₂ x₀ h k :=
    fun k hfit => ⟨le_trans ha hfit.1, le_trans hfit.2 hb⟩
  cases u with
  | inl r =>
    cases v with
    | inl r' => exact le_rfl
    | inr k =>
      dsimp only [rasterDoorwayCoupling]
      split_ifs with h1 h2
      · exact le_rfl
      · exact absurd (himp _ h1) h2
      · exact bot_le
      · exact le_rfl
  | inr k =>
    cases v with
    | inl r =>
      dsimp only [rasterDoorwayCoupling]
      split_ifs with h1 h2
      · exact le_rfl
      · exact absurd (himp _ h1) h2
      · exact bot_le
      · exact le_rfl
    | inr k' => exact le_rfl

private lemma rigid_drifted_width_eq (a b r_cut d : ℝ) (hr : 0 ≤ r_cut) :
    driftedRight b r_cut d - driftedLeft a r_cut d = rigidDriftedWidth a b r_cut d := by
  unfold driftedRight driftedLeft rigidDriftedWidth doorwayWidth
  by_cases h1 : r_cut ≤ d
  · have habs : |d| = d := abs_of_nonneg (le_trans hr h1)
    rw [habs, max_eq_left h1, max_eq_right (by linarith), min_eq_left (by linarith)]
    ring
  · by_cases h2 : d ≤ -r_cut
    · have habs : |d| = -d := abs_of_nonpos (by linarith)
      rw [habs, max_eq_left (by linarith), max_eq_left (by linarith), min_eq_right (by linarith)]
      ring
    · have habs_le : |d| ≤ r_cut := abs_le.mpr ⟨by linarith, by linarith⟩
      rw [max_eq_right habs_le, max_eq_right (by linarith), min_eq_right (by linarith)]
      ring

private lemma raster_zero_coupling_blackout (N : ℕ) (a_d b_d x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal)
    (D : ℝ) (κ S : (Fin 2 ⊕ Fin N) → ℝ)
    (hnocell : ∀ k : ℤ, ¬ cellFitsDoorway a_d b_d x₀ h k)
    (hD : 0 ≤ D) (hκ : ∀ u, 0 < κ u) (hS1 : S (Sum.inl 1) = 0) :
    let g := rasterDoorwayCoupling N a_d b_d x₀ h k_off g₀
    (∀ u v, g u v = 0) ∧
    (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
    (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
      ψ_star (Sum.inl 1) = 0 ∧
      ψ_star (Sum.inl 0) = S (Sum.inl 0) / κ (Sum.inl 0) ∧
      ∀ u v, bondFlux g ψ_star u v = 0) := by
  dsimp only
  set g := rasterDoorwayCoupling N a_d b_d x₀ h k_off g₀
  have hg_zero : ∀ u v, g u v = 0 := by
    intro u v
    cases u with
    | inl r =>
      cases v with
      | inl r' => rfl
      | inr k =>
        dsimp only [g, rasterDoorwayCoupling]
        exact if_neg (hnocell (k_off + (k : ℤ)))
    | inr k =>
      cases v with
      | inl r =>
        dsimp only [g, rasterDoorwayCoupling]
        exact if_neg (hnocell (k_off + (k : ℤ)))
      | inr k' => rfl
  have hg_symm : ∀ u v, g u v = g v u := fun u v => by rw [hg_zero u v, hg_zero v u]
  refine ⟨hg_zero, (screenedLaplacian_bijective g hg_symm hD κ hκ).2 S, fun ψ_star hsol => ?_⟩
  have hpoint : ∀ u, ψ_star u = S u / κ u := by
    intro u
    have hu := congrFun hsol u
    unfold screenedLaplacian at hu
    have hsum0 : ∑ v : Fin 2 ⊕ Fin N, (g u v : ℝ) * (ψ_star u - ψ_star v) = 0 := by
      refine Finset.sum_eq_zero fun v _ => ?_
      rw [hg_zero u v]; simp
    rw [hsum0, mul_zero, zero_add] at hu
    exact eq_div_of_mul_eq (hκ u).ne' (by linarith)
  refine ⟨by rw [hpoint (Sum.inl 1), hS1, zero_div], hpoint (Sum.inl 0), fun u v => ?_⟩
  unfold bondFlux
  rw [hg_zero u v]
  simp

private lemma raster_open_cell_transmission (N : ℕ) (a_d b_d x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal)
    (D : ℝ) (κ S : (Fin 2 ⊕ Fin N) → ℝ)
    (hopen : ∃ k : Fin N, cellFitsDoorway a_d b_d x₀ h (k_off + (k : ℤ)))
    (hg0 : 0 < (g₀ : ℝ)) (hD : 0 < D) (hκ : ∀ u, 0 < κ u)
    (hS : ∀ u, 0 ≤ S u) (hS0 : 0 < S (Sum.inl 0)) :
    let g := rasterDoorwayCoupling N a_d b_d x₀ h k_off g₀
    (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
    (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
      0 < ψ_star (Sum.inl 1) ∧
      (S (Sum.inl 1) = 0 →
        ∃ k : Fin N,
          cellFitsDoorway a_d b_d x₀ h (k_off + (k : ℤ)) ∧
          0 < bondFlux g ψ_star (Sum.inl 1) (Sum.inr k))) := by
  dsimp only
  set g := rasterDoorwayCoupling N a_d b_d x₀ h k_off g₀
  have hg : ∀ u v, g u v = g v u := rasterDoorwayCoupling_symm_local N a_d b_d x₀ h k_off g₀
  refine ⟨(screenedLaplacian_bijective g hg (le_of_lt hD) κ hκ).2 S, fun ψ_star hsol => ?_⟩
  obtain ⟨c0, hfit0⟩ := hopen
  have hg_0c : 0 < (g (Sum.inl 0) (Sum.inr c0) : ℝ) := by
    have heq : g (Sum.inl 0) (Sum.inr c0) = g₀ := by
      dsimp only [g, rasterDoorwayCoupling]; exact if_pos hfit0
    rw [heq]; exact hg0
  have hg_c1 : 0 < (g (Sum.inr c0) (Sum.inl 1) : ℝ) := by
    have heq : g (Sum.inr c0) (Sum.inl 1) = g₀ := by
      dsimp only [g, rasterDoorwayCoupling]; exact if_pos hfit0
    rw [heq]; exact hg0
  have hreach : Relation.ReflTransGen (bondStep g) (Sum.inl 0) (Sum.inl 1) :=
    Relation.ReflTransGen.tail (Relation.ReflTransGen.single hg_0c) hg_c1
  have hψ1_pos : 0 < ψ_star (Sum.inl 1) :=
    strict_positivity_on_connected_component g hg hD κ S ψ_star hκ hS hsol hS0 hreach
  refine ⟨hψ1_pos, fun hS1 => ?_⟩
  obtain ⟨⟨_, v, hgv, hψ_lt, _⟩, _, _⟩ :=
    no_spurious_interior_maxima g hD κ S ψ_star hκ hsol hS1 hψ1_pos
  cases v with
  | inl r =>
    have hzero : (g (Sum.inl 1) (Sum.inl r) : ℝ) = 0 := by
      change ((0 : NNReal) : ℝ) = 0; simp
    linarith
  | inr k =>
    have hfit_k : cellFitsDoorway a_d b_d x₀ h (k_off + (k : ℤ)) := by
      by_contra hnot
      have hzero : g (Sum.inl 1) (Sum.inr k) = 0 := by
        dsimp only [g, rasterDoorwayCoupling]; exact if_neg hnot
      rw [hzero] at hgv
      simp at hgv
    refine ⟨k, hfit_k, ?_⟩
    unfold bondFlux
    exact mul_pos hgv (sub_pos.mpr hψ_lt)

/-- **THEOREM 1 (SLAM DRIFT DOORWAY APERTURE THRESHOLD & UNIVERSAL PINCHING IMPOSSIBILITY).**
Rooted in `SpatialConductanceNavigation` (`screenedLaplacian`, `bondFlux`, `bondStep`),
`Coupling`, and Wave 13 Theorem 4 (`FiberBundleCurvatureAndScaling.multiscale_conductance_doorway_nonpinching`):
1. **(a) Effective drifted aperture contraction:** exact bounded-drift multi-contact scar unions
   `[a - r_cut - ε, a + r_cut + ε]` and `[b - r_cut - ε, b + r_cut + ε]`, guaranteed un-cut open
   interval `(a + r_cut + ε, b - r_cut - ε)` of width `effectiveDoorwayWidth a b ε r_cut = (b - a) - 2ε - 2r_cut`,
   exact open-cell drift-immunity equivalence with `cellFitsDoorway`, and shifted-inflated wall
   bounds attained at `(δ_L, δ_R) = (ε, -ε)`;
2. **(b) Sharp drift-robust non-pinching threshold & `SpatialConductanceNavigation` bridge:**
   - **(b1)** All three phase-universal un-cut cell quantifications hold iff `h ≤ effectiveDoorwayWidth a b ε r_cut / 2`;
   - **(b2)** Open-window PDE transmission (for `0 < h` and ANY `k_off` covering a contracted-aperture
     fitting cell, ALL bounded drifts `|δ_L|, |δ_R| ≤ ε` yield unique `ψ*` with `0 < ψ* (Sum.inl 1)`
     and positive doorway flux) PLUS phase-universal existence of such `k_off` whenever `1 ≤ N` and
     `0 < h ≤ w_eff / 2`;
   - **(b3)** Explicit coarse-grid blackout when `effectiveDoorwayWidth a b ε r_cut / 2 < h`: at the
     explicit opposite-sign drift `(ε, -ε)` and midpoint phase `(a + b - h) / 2`, `rasterDoorwayCoupling`
     is identically zero (`g ≡ 0`), forcing `ψ* (Sum.inl 1) = 0`, `ψ* (Sum.inl 0) = S(inl 0)/κ(inl 0)`,
     and zero flux on all edges;
3. **(c) Universal two-pass pinching impossibility above `(doorwayWidth a b - 2 * r_cut) / 2 ≤ ε` (`d428 B2`):**
   bounded-drift scars cover all of `[a, b]`, and at the explicit opposite-sign drift `(ε, -ε)`,
   NO grid cell fits for ANY `h > 0`, ANY phase `x₀`, and ANY `k : ℤ`, forcing `g ≡ 0`,
   `ψ* (Sum.inl 1) = 0`, and zero flux on all edges at every positive grid resolution `h > 0`;
4. **(d) Exact rigid single-offset aperture & pinching law (`δ_L = δ_R = d`):**
   `driftedRight b r_cut d - driftedLeft a r_cut d = rigidDriftedWidth a b r_cut d = (b - a) - r_cut - max |d| r_cut`
   (sign-invariant in `d`), and rigid universal pinching (`driftedRight ≤ driftedLeft`) holds iff
   `doorwayWidth a b - r_cut ≤ max |d| r_cut`, forcing `g ≡ 0`, `ψ* (Sum.inl 1) = 0`, and zero flux
   for every `h > 0, x₀, k_off`. -/
theorem slam_drift_doorway_aperture_threshold :
    -- (a) Effective drifted aperture contraction
    (∀ (a b ε r_cut : ℝ), 0 ≤ ε → 0 ≤ r_cut →
      (∀ y : ℝ, (∃ δ_L : ℝ, |δ_L| ≤ ε ∧ |y - (a + δ_L)| ≤ r_cut) ↔
        a - r_cut - ε ≤ y ∧ y ≤ a + r_cut + ε) ∧
      (∀ y : ℝ, (∃ δ_R : ℝ, |δ_R| ≤ ε ∧ |y - (b + δ_R)| ≤ r_cut) ↔
        b - r_cut - ε ≤ y ∧ y ≤ b + r_cut + ε) ∧
      (∀ y : ℝ, (a < y ∧ y < b ∧
        (∀ δ_L : ℝ, |δ_L| ≤ ε → ¬ |y - (a + δ_L)| ≤ r_cut) ∧
        (∀ δ_R : ℝ, |δ_R| ≤ ε → ¬ |y - (b + δ_R)| ≤ r_cut)) ↔
        a + r_cut + ε < y ∧ y < b - r_cut - ε) ∧
      (b - r_cut - ε) - (a + r_cut + ε) = effectiveDoorwayWidth a b ε r_cut ∧
      (∀ (x₀ h : ℝ) (k : ℤ), 0 < h →
        ((∀ y : ℝ, x₀ + (k : ℝ) * h - h / 2 < y → y < x₀ + (k : ℝ) * h + h / 2 →
          a < y ∧ y < b ∧
          (∀ δ_L : ℝ, |δ_L| ≤ ε → ¬ |y - (a + δ_L)| ≤ r_cut) ∧
          (∀ δ_R : ℝ, |δ_R| ≤ ε → ¬ |y - (b + δ_R)| ≤ r_cut)) ↔
          cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h k)) ∧
      (∀ δ_L δ_R : ℝ, |δ_L| ≤ ε → |δ_R| ≤ ε →
        driftedLeft a r_cut δ_L ≤ a + r_cut + ε ∧
        b - r_cut - ε ≤ driftedRight b r_cut δ_R) ∧
      driftedLeft a r_cut ε = a + r_cut + ε ∧
      driftedRight b r_cut (-ε) = b - r_cut - ε) ∧
    -- (b) Sharp drift-robust non-pinching grid threshold & SpatialConductanceNavigation bridge
    ((∀ (a b ε r_cut h : ℝ), 0 ≤ ε → 0 ≤ r_cut → 0 < h →
        ((∀ x₀ : ℝ, ∃ k : ℤ, cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h k) ↔
          h ≤ effectiveDoorwayWidth a b ε r_cut / 2) ∧
        ((∀ x₀ : ℝ, ∃ k : ℤ, ∀ δ_L δ_R : ℝ, |δ_L| ≤ ε → |δ_R| ≤ ε →
            cellFitsDoorway (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R) x₀ h k) ↔
          h ≤ effectiveDoorwayWidth a b ε r_cut / 2) ∧
        ((∀ x₀ : ℝ, ∀ δ_L δ_R : ℝ, |δ_L| ≤ ε → |δ_R| ≤ ε → ∃ k : ℤ,
            cellFitsDoorway (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R) x₀ h k) ↔
          h ≤ effectiveDoorwayWidth a b ε r_cut / 2)) ∧
     -- (b2a) Open-window drift-robust transmission for 0 < h and ANY k_off covering a contracted fitting cell
     (∀ (N : ℕ) (a b ε r_cut x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
        (κ S : (Fin 2 ⊕ Fin N) → ℝ),
        0 ≤ ε → 0 ≤ r_cut → 0 < h →
        (∃ k : Fin N, cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h (k_off + (k : ℤ))) →
        0 < (g₀ : ℝ) → 0 < D → (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) → 0 < S (Sum.inl 0) →
        ∀ δ_L δ_R : ℝ, |δ_L| ≤ ε → |δ_R| ≤ ε →
          let g := rasterDoorwayCoupling N (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R)
            x₀ h k_off g₀
          (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
          (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
            0 < ψ_star (Sum.inl 1) ∧
            (S (Sum.inl 1) = 0 →
              ∃ k : Fin N,
                cellFitsDoorway (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R)
                  x₀ h (k_off + (k : ℤ)) ∧
                0 < bondFlux g ψ_star (Sum.inl 1) (Sum.inr k)))) ∧
     -- (b2b) Phase-universal existence of an open shift k_off when 1 ≤ N and 0 < h ≤ w_eff / 2
     (∀ (N : ℕ), 1 ≤ N → ∀ (a b ε r_cut x₀ h : ℝ),
        0 ≤ ε → 0 ≤ r_cut → 0 < h → h ≤ effectiveDoorwayWidth a b ε r_cut / 2 →
        ∃ k_off : ℤ, ∃ k : Fin N,
          cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h (k_off + (k : ℤ))) ∧
     -- (b3) Explicit coarse-grid blackout at opposite-sign drift (ε, -ε) & midpoint phase (a + b - h)/2
     (∀ (N : ℕ) (a b ε r_cut h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
        (κ S : (Fin 2 ⊕ Fin N) → ℝ),
        0 ≤ ε → 0 ≤ r_cut → 0 < h → effectiveDoorwayWidth a b ε r_cut / 2 < h →
        0 ≤ D → (∀ u, 0 < κ u) → S (Sum.inl 1) = 0 →
        |ε| ≤ ε ∧ |-ε| ≤ ε ∧
        let g := rasterDoorwayCoupling N (driftedLeft a r_cut ε) (driftedRight b r_cut (-ε))
          ((a + b - h) / 2) h k_off g₀
        (∀ u v, g u v = 0) ∧
        (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
        (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
          ψ_star (Sum.inl 1) = 0 ∧
          ψ_star (Sum.inl 0) = S (Sum.inl 0) / κ (Sum.inl 0) ∧
          ∀ u v, bondFlux g ψ_star u v = 0))) ∧
    -- (c) Universal two-pass pinching impossibility at explicit opposite-sign drift (ε, -ε)
    (∀ (a b ε r_cut : ℝ), 0 ≤ ε → 0 ≤ r_cut →
      (effectiveDoorwayWidth a b ε r_cut ≤ 0 ↔ (doorwayWidth a b - 2 * r_cut) / 2 ≤ ε) ∧
      ((doorwayWidth a b - 2 * r_cut) / 2 ≤ ε →
        (∀ y : ℝ, a ≤ y → y ≤ b →
          (∃ δ_L : ℝ, |δ_L| ≤ ε ∧ |y - (a + δ_L)| ≤ r_cut) ∨
          (∃ δ_R : ℝ, |δ_R| ≤ ε ∧ |y - (b + δ_R)| ≤ r_cut)) ∧
        |ε| ≤ ε ∧ |-ε| ≤ ε ∧
        (∀ (x₀ h : ℝ) (k : ℤ), 0 < h →
          ¬ cellFitsDoorway (driftedLeft a r_cut ε) (driftedRight b r_cut (-ε)) x₀ h k) ∧
        (∀ (N : ℕ) (x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
            (κ S : (Fin 2 ⊕ Fin N) → ℝ),
            0 < h → 0 ≤ D → (∀ u, 0 < κ u) → S (Sum.inl 1) = 0 →
            let g := rasterDoorwayCoupling N (driftedLeft a r_cut ε) (driftedRight b r_cut (-ε))
              x₀ h k_off g₀
            (∀ u v, g u v = 0) ∧
            (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
            (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
              ψ_star (Sum.inl 1) = 0 ∧
              ψ_star (Sum.inl 0) = S (Sum.inl 0) / κ (Sum.inl 0) ∧
              ∀ u v, bondFlux g ψ_star u v = 0)))) ∧
    -- (d) Exact rigid single-offset aperture & pinching law (δ_L = δ_R = d)
    (∀ (a b r_cut d : ℝ), 0 ≤ r_cut →
      driftedRight b r_cut d - driftedLeft a r_cut d = rigidDriftedWidth a b r_cut d ∧
      rigidDriftedWidth a b r_cut (-d) = rigidDriftedWidth a b r_cut d ∧
      (driftedRight b r_cut d ≤ driftedLeft a r_cut d ↔
        doorwayWidth a b - r_cut ≤ max |d| r_cut) ∧
      (doorwayWidth a b - r_cut ≤ max |d| r_cut →
        (∀ (x₀ h : ℝ) (k : ℤ), 0 < h →
          ¬ cellFitsDoorway (driftedLeft a r_cut d) (driftedRight b r_cut d) x₀ h k) ∧
        (∀ (N : ℕ) (x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
            (κ S : (Fin 2 ⊕ Fin N) → ℝ),
            0 < h → 0 ≤ D → (∀ u, 0 < κ u) → S (Sum.inl 1) = 0 →
            let g := rasterDoorwayCoupling N (driftedLeft a r_cut d) (driftedRight b r_cut d)
              x₀ h k_off g₀
            (∀ u v, g u v = 0) ∧
            (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
            (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
              ψ_star (Sum.inl 1) = 0 ∧
              ψ_star (Sum.inl 0) = S (Sum.inl 0) / κ (Sum.inl 0) ∧
              ∀ u v, bondFlux g ψ_star u v = 0)))) := by
  obtain ⟨⟨h1d_thresh, _, _⟩, _⟩ := multiscale_conductance_doorway_nonpinching
  have hpart_a : ∀ (a b ε r_cut : ℝ), 0 ≤ ε → 0 ≤ r_cut →
      (∀ y : ℝ, (∃ δ_L : ℝ, |δ_L| ≤ ε ∧ |y - (a + δ_L)| ≤ r_cut) ↔
        a - r_cut - ε ≤ y ∧ y ≤ a + r_cut + ε) ∧
      (∀ y : ℝ, (∃ δ_R : ℝ, |δ_R| ≤ ε ∧ |y - (b + δ_R)| ≤ r_cut) ↔
        b - r_cut - ε ≤ y ∧ y ≤ b + r_cut + ε) ∧
      (∀ y : ℝ, (a < y ∧ y < b ∧
        (∀ δ_L : ℝ, |δ_L| ≤ ε → ¬ |y - (a + δ_L)| ≤ r_cut) ∧
        (∀ δ_R : ℝ, |δ_R| ≤ ε → ¬ |y - (b + δ_R)| ≤ r_cut)) ↔
        a + r_cut + ε < y ∧ y < b - r_cut - ε) ∧
      (b - r_cut - ε) - (a + r_cut + ε) = effectiveDoorwayWidth a b ε r_cut ∧
      (∀ (x₀ h : ℝ) (k : ℤ), 0 < h →
        ((∀ y : ℝ, x₀ + (k : ℝ) * h - h / 2 < y → y < x₀ + (k : ℝ) * h + h / 2 →
          a < y ∧ y < b ∧
          (∀ δ_L : ℝ, |δ_L| ≤ ε → ¬ |y - (a + δ_L)| ≤ r_cut) ∧
          (∀ δ_R : ℝ, |δ_R| ≤ ε → ¬ |y - (b + δ_R)| ≤ r_cut)) ↔
          cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h k)) ∧
      (∀ δ_L δ_R : ℝ, |δ_L| ≤ ε → |δ_R| ≤ ε →
        driftedLeft a r_cut δ_L ≤ a + r_cut + ε ∧
        b - r_cut - ε ≤ driftedRight b r_cut δ_R) ∧
      driftedLeft a r_cut ε = a + r_cut + ε ∧
      driftedRight b r_cut (-ε) = b - r_cut - ε := by
    intro a b ε r_cut hε hr
    have hL : ∀ y : ℝ, (∃ δ_L : ℝ, |δ_L| ≤ ε ∧ |y - (a + δ_L)| ≤ r_cut) ↔
        a - r_cut - ε ≤ y ∧ y ≤ a + r_cut + ε :=
      fun y => scar_smear_union_iff a ε r_cut y hε hr
    have hR : ∀ y : ℝ, (∃ δ_R : ℝ, |δ_R| ≤ ε ∧ |y - (b + δ_R)| ≤ r_cut) ↔
        b - r_cut - ε ≤ y ∧ y ≤ b + r_cut + ε :=
      fun y => scar_smear_union_iff b ε r_cut y hε hr
    have hopen : ∀ y : ℝ, (a < y ∧ y < b ∧
        (∀ δ_L : ℝ, |δ_L| ≤ ε → ¬ |y - (a + δ_L)| ≤ r_cut) ∧
        (∀ δ_R : ℝ, |δ_R| ≤ ε → ¬ |y - (b + δ_R)| ≤ r_cut)) ↔
        a + r_cut + ε < y ∧ y < b - r_cut - ε := by
      intro y
      constructor
      · rintro ⟨hay, hyb, hnoL, hnoR⟩
        have hnotL : ¬ (a - r_cut - ε ≤ y ∧ y ≤ a + r_cut + ε) := fun hmem => by
          obtain ⟨δ_L, hδ, hy⟩ := (hL y).mpr hmem; exact hnoL δ_L hδ hy
        have hnotR : ¬ (b - r_cut - ε ≤ y ∧ y ≤ b + r_cut + ε) := fun hmem => by
          obtain ⟨δ_R, hδ, hy⟩ := (hR y).mpr hmem; exact hnoR δ_R hδ hy
        constructor
        · by_contra hle; push Not at hle; exact hnotL ⟨by linarith, hle⟩
        · by_contra hge; push Not at hge; exact hnotR ⟨hge, by linarith⟩
      · rintro ⟨hlo, hhi⟩
        refine ⟨by linarith, by linarith, ?_, ?_⟩
        · intro δ_L hδ hy; have hmem := (hL y).mp ⟨δ_L, hδ, hy⟩; linarith [hmem.2]
        · intro δ_R hδ hy; have hmem := (hR y).mp ⟨δ_R, hδ, hy⟩; linarith [hmem.1]
    have hwidth : (b - r_cut - ε) - (a + r_cut + ε) = effectiveDoorwayWidth a b ε r_cut := by
      unfold effectiveDoorwayWidth doorwayWidth; ring
    have hcell : ∀ (x₀ h : ℝ) (k : ℤ), 0 < h →
        ((∀ y : ℝ, x₀ + (k : ℝ) * h - h / 2 < y → y < x₀ + (k : ℝ) * h + h / 2 →
          a < y ∧ y < b ∧
          (∀ δ_L : ℝ, |δ_L| ≤ ε → ¬ |y - (a + δ_L)| ≤ r_cut) ∧
          (∀ δ_R : ℝ, |δ_R| ≤ ε → ¬ |y - (b + δ_R)| ≤ r_cut)) ↔
          cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h k) := by
      intro x₀ h k hh
      set lo := x₀ + (k : ℝ) * h - h / 2 with hlo_def
      set hi := x₀ + (k : ℝ) * h + h / 2 with hhi_def
      have hlohi : lo < hi := by linarith [hlo_def, hhi_def]
      constructor
      · intro hall
        unfold cellFitsDoorway
        constructor
        · by_contra hlt
          push Not at hlt
          set y := (lo + min hi (a + r_cut + ε)) / 2 with hy_def
          have hlo_lt_m : lo < min hi (a + r_cut + ε) := lt_min hlohi hlt
          have hy1 : lo < y := by linarith [hy_def]
          have hy2 : y < hi := lt_of_lt_of_le (by linarith [hy_def]) (min_le_left _ _)
          have hy3 : y < a + r_cut + ε := lt_of_lt_of_le (by linarith [hy_def]) (min_le_right _ _)
          have hok := (hopen y).mp (hall y hy1 hy2)
          linarith [hok.1]
        · by_contra hgt
          push Not at hgt
          set y := (max lo (b - r_cut - ε) + hi) / 2 with hy_def
          have hm_lt_hi : max lo (b - r_cut - ε) < hi := max_lt hlohi hgt
          have hy1 : lo < y := lt_of_le_of_lt (le_max_left _ _) (by linarith [hy_def])
          have hy2 : y < hi := by linarith [hy_def]
          have hy3 : b - r_cut - ε < y := lt_of_le_of_lt (le_max_right _ _) (by linarith [hy_def])
          have hok := (hopen y).mp (hall y hy1 hy2)
          linarith [hok.2]
      · intro hfit y hy1 hy2
        exact (hopen y).mpr ⟨by linarith [hfit.1, hlo_def], by linarith [hfit.2, hhi_def]⟩
    have hbd : ∀ δ_L δ_R : ℝ, |δ_L| ≤ ε → |δ_R| ≤ ε →
        driftedLeft a r_cut δ_L ≤ a + r_cut + ε ∧
        b - r_cut - ε ≤ driftedRight b r_cut δ_R := by
      intro δ_L δ_R hδL hδR
      rw [abs_le] at hδL hδR
      exact ⟨max_le (by linarith) (by linarith), le_min (by linarith) (by linarith)⟩
    have hL_eq : driftedLeft a r_cut ε = a + r_cut + ε := by
      unfold driftedLeft; rw [max_eq_right (by linarith)]; ring
    have hR_eq : driftedRight b r_cut (-ε) = b - r_cut - ε := by
      unfold driftedRight; rw [min_eq_right (by linarith)]; ring
    exact ⟨hL, hR, hopen, hwidth, hcell, hbd, hL_eq, hR_eq⟩
  refine ⟨hpart_a, ⟨?_, ?_, ?_, ?_⟩, ?_, ?_⟩
  · -- (b1) Sharp drift-robust non-pinching threshold equivalences (via Wave 13 Thm 4)
    intro a b ε r_cut h hε hr hh
    obtain ⟨_, _, _, hwidth, _, hbd, hL_eq, hR_eq⟩ := hpart_a a b ε r_cut hε hr
    have hbase := (h1d_thresh (a + r_cut + ε) (b - r_cut - ε) h hh).2.1
    rw [hwidth] at hbase
    have hmono : ∀ (x₀ : ℝ) (k : ℤ),
        cellFitsDoorway (a + r_cut + ε) (b - r_cut - ε) x₀ h k →
        ∀ δ_L δ_R : ℝ, |δ_L| ≤ ε → |δ_R| ≤ ε →
          cellFitsDoorway (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R) x₀ h k := by
      intro x₀ k hfit δ_L δ_R hδL hδR
      have hlr := hbd δ_L δ_R hδL hδR
      exact ⟨le_trans hlr.1 hfit.1, le_trans hfit.2 hlr.2⟩
    have hε_abs : |ε| ≤ ε := by rw [abs_of_nonneg hε]
    have hnegε_abs : |-ε| ≤ ε := by rw [abs_neg, abs_of_nonneg hε]
    refine ⟨hbase, ⟨fun hall => ?_, fun hfine x₀ => ?_⟩, ⟨fun hall => ?_, fun hfine x₀ δ_L δ_R hδL hδR => ?_⟩⟩
    · apply hbase.mp
      intro x₀
      obtain ⟨k, hk⟩ := hall x₀
      have hwc := hk ε (-ε) hε_abs hnegε_abs
      rw [hL_eq, hR_eq] at hwc
      exact ⟨k, hwc⟩
    · obtain ⟨k, hk⟩ := hbase.mpr hfine x₀
      exact ⟨k, hmono x₀ k hk⟩
    · apply hbase.mp
      intro x₀
      obtain ⟨k, hk⟩ := hall x₀ ε (-ε) hε_abs hnegε_abs
      rw [hL_eq, hR_eq] at hk
      exact ⟨k, hk⟩
    · obtain ⟨k, hk⟩ := hbase.mpr hfine x₀
      exact ⟨k, hmono x₀ k hk δ_L δ_R hδL hδR⟩
  · -- (b2a) Open-window drift-robust transmission for 0 < h across ALL bounded drifts
    intro N a b ε r_cut x₀ h k_off g₀ D κ S hε hr _ hopen hg0 hD hκ hS hS0 δ_L δ_R hδL hδR
    obtain ⟨_, _, _, _, _, hbd, _, _⟩ := hpart_a a b ε r_cut hε hr
    have hlr := hbd δ_L δ_R hδL hδR
    obtain ⟨c0, hc0⟩ := hopen
    have hopen_d : ∃ k : Fin N,
        cellFitsDoorway (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R) x₀ h (k_off + (k : ℤ)) :=
      ⟨c0, le_trans hlr.1 hc0.1, le_trans hc0.2 hlr.2⟩
    exact raster_open_cell_transmission N (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R)
      x₀ h k_off g₀ D κ S hopen_d hg0 hD hκ hS hS0
  · -- (b2b) Phase-universal existence of an open shift k_off when 1 ≤ N and 0 < h ≤ w_eff / 2
    intro N hN a b ε r_cut x₀ h hε hr hh hfine
    obtain ⟨_, _, _, hwidth, _, _, _, _⟩ := hpart_a a b ε r_cut hε hr
    have hfine' : h ≤ ((b - r_cut - ε) - (a + r_cut + ε)) / 2 := by rw [hwidth]; exact hfine
    obtain ⟨k_open, hk_open⟩ := (h1d_thresh (a + r_cut + ε) (b - r_cut - ε) h hh).2.1.mpr hfine' x₀
    exact ⟨k_open, ⟨0, by omega⟩, by simpa using hk_open⟩
  · -- (b3) Explicit coarse-grid blackout at opposite-sign drift (ε, -ε) & midpoint phase (a + b - h)/2
    intro N a b ε r_cut h k_off g₀ D κ S hε hr hh hcoarse hD hκ hS1
    obtain ⟨_, _, _, hwidth, _, _, hL_eq, hR_eq⟩ := hpart_a a b ε r_cut hε hr
    have hε_abs : |ε| ≤ ε := by rw [abs_of_nonneg hε]
    have hnegε_abs : |-ε| ≤ ε := by rw [abs_neg, abs_of_nonneg hε]
    refine ⟨hε_abs, hnegε_abs, ?_⟩
    have hmid : (a + b - h) / 2 = ((a + r_cut + ε) + (b - r_cut - ε) - h) / 2 := by ring
    have hcoarse' : ((b - r_cut - ε) - (a + r_cut + ε)) / 2 < h := by rw [hwidth]; exact hcoarse
    have hpinch : ∀ k : ℤ, ¬ cellFitsDoorway (driftedLeft a r_cut ε) (driftedRight b r_cut (-ε))
        ((a + b - h) / 2) h k := by
      rw [hL_eq, hR_eq, hmid]
      exact (h1d_thresh (a + r_cut + ε) (b - r_cut - ε) h hh).2.2 hcoarse'
    exact raster_zero_coupling_blackout N (driftedLeft a r_cut ε) (driftedRight b r_cut (-ε))
      ((a + b - h) / 2) h k_off g₀ D κ S hpinch hD hκ hS1
  · -- (c) Universal two-pass pinching impossibility at explicit opposite-sign drift (ε, -ε)
    intro a b ε r_cut hε hr
    obtain ⟨hL, hR, _, hwidth, _, _, hL_eq, hR_eq⟩ := hpart_a a b ε r_cut hε hr
    have hiff : effectiveDoorwayWidth a b ε r_cut ≤ 0 ↔ (doorwayWidth a b - 2 * r_cut) / 2 ≤ ε := by
      unfold effectiveDoorwayWidth doorwayWidth
      constructor <;> intro h <;> linarith
    refine ⟨hiff, fun hsuper => ?_⟩
    have hweff : effectiveDoorwayWidth a b ε r_cut ≤ 0 := hiff.mpr hsuper
    have hcover : ∀ y : ℝ, a ≤ y → y ≤ b →
        (∃ δ_L : ℝ, |δ_L| ≤ ε ∧ |y - (a + δ_L)| ≤ r_cut) ∨
        (∃ δ_R : ℝ, |δ_R| ≤ ε ∧ |y - (b + δ_R)| ≤ r_cut) := by
      intro y hay hyb
      by_cases hyl : y ≤ a + r_cut + ε
      · exact Or.inl ((hL y).mpr ⟨by linarith, hyl⟩)
      · exact Or.inr ((hR y).mpr ⟨by linarith, by linarith⟩)
    have hε_abs : |ε| ≤ ε := by rw [abs_of_nonneg hε]
    have hnegε_abs : |-ε| ≤ ε := by rw [abs_neg, abs_of_nonneg hε]
    have hnocell : ∀ (x₀ h : ℝ) (k : ℤ), 0 < h →
        ¬ cellFitsDoorway (driftedLeft a r_cut ε) (driftedRight b r_cut (-ε)) x₀ h k := by
      intro x₀ h k hh hfit
      rw [hL_eq, hR_eq] at hfit
      unfold cellFitsDoorway at hfit
      linarith [hfit.1, hfit.2]
    refine ⟨hcover, hε_abs, hnegε_abs, hnocell, ?_⟩
    intro N x₀ h k_off g₀ D κ S hh hD hκ hS1
    exact raster_zero_coupling_blackout N (driftedLeft a r_cut ε) (driftedRight b r_cut (-ε))
      x₀ h k_off g₀ D κ S (fun k => hnocell x₀ h k hh) hD hκ hS1
  · -- (d) Exact rigid single-offset aperture & pinching law (δ_L = δ_R = d)
    intro a b r_cut d hr
    have hwid := rigid_drifted_width_eq a b r_cut d hr
    have hsym : rigidDriftedWidth a b r_cut (-d) = rigidDriftedWidth a b r_cut d := by
      unfold rigidDriftedWidth; rw [abs_neg]
    have hiff : driftedRight b r_cut d ≤ driftedLeft a r_cut d ↔
        doorwayWidth a b - r_cut ≤ max |d| r_cut := by
      unfold rigidDriftedWidth at hwid
      constructor <;> intro h <;> linarith
    refine ⟨hwid, hsym, hiff, fun hpinch => ?_⟩
    have hle : driftedRight b r_cut d ≤ driftedLeft a r_cut d := hiff.mpr hpinch
    have hnocell : ∀ (x₀ h : ℝ) (k : ℤ), 0 < h →
        ¬ cellFitsDoorway (driftedLeft a r_cut d) (driftedRight b r_cut d) x₀ h k := by
      intro x₀ h k hh hfit
      unfold cellFitsDoorway at hfit
      linarith [hfit.1, hfit.2]
    refine ⟨hnocell, ?_⟩
    intro N x₀ h k_off g₀ D κ S hh hD hκ hS1
    exact raster_zero_coupling_blackout N (driftedLeft a r_cut d) (driftedRight b r_cut d)
      x₀ h k_off g₀ D κ S (fun k => hnocell x₀ h k hh) hD hκ hS1

end SlamDriftDoorwayAperture

/-! ============================================================================
    SECTION 2 — SPATIAL MAP TRANSFER SCAR TRADE-OFF & RESPAWN FRAME RESET
    ============================================================================ -/

section SpatialMapTransferAndFrameReset

/-- Blank (`Wiped`) bipartite 2-room + `N`-doorway-cell conductance coupling with zero wall scars:
every candidate doorway cell `Sum.inr k` connects both rooms `Sum.inl 0` and `Sum.inl 1`
with uniform open conductance `g₀`. -/
def blankDoorwayCoupling (N : ℕ) (g₀ : NNReal) : Coupling (Fin 2 ⊕ Fin N) :=
  fun u v =>
    match u, v with
    | Sum.inl _, Sum.inr _ => g₀
    | Sum.inr _, Sum.inl _ => g₀
    | _, _ => 0

private lemma blankDoorwayCoupling_symm (N : ℕ) (g₀ : NNReal) (u v : Fin 2 ⊕ Fin N) :
    blankDoorwayCoupling N g₀ u v = blankDoorwayCoupling N g₀ v u := by
  cases u <;> cases v <;> rfl

/-- Normed pose estimation error `poseError x_hat x = ‖x_hat - x‖`. -/
noncomputable def poseError {E : Type*} [SeminormedAddCommGroup E] (x_hat x : E) : ℝ :=
  ‖x_hat - x‖

private lemma reach_pers_stays_outside_and_transfers {ι : Type*} [Fintype ι] [DecidableEq ι]
    (g_wiped g_pers : Coupling ι) (B : Finset ι)
    (hagree : ∀ x, x ∉ B → ∀ y, y ∉ B → g_pers x y = g_wiped x y)
    (hcut : ∀ x, x ∉ B → ∀ y ∈ B, g_pers x y = 0)
    {a b : ι} (ha : a ∉ B) (hreach : Relation.ReflTransGen (bondStep g_pers) a b) :
    b ∉ B ∧ Relation.ReflTransGen (bondStep g_wiped) a b := by
  induction hreach with
  | refl => exact ⟨ha, Relation.ReflTransGen.refl⟩
  | @tail x y _ hstep ih =>
    have hy_out : y ∉ B := by
      intro hy_in
      have hzero : g_pers x y = 0 := hcut x ih.1 y hy_in
      unfold bondStep at hstep
      rw [hzero] at hstep
      simp at hstep
    have hstep_w : bondStep g_wiped x y := by
      unfold bondStep at hstep ⊢
      rwa [← hagree x ih.1 y hy_out]
    exact ⟨hy_out, Relation.ReflTransGen.tail ih.2 hstep_w⟩

/-- **THEOREM 2 (SPATIAL MAP TRANSFER SCAR TRADE-OFF & RESPAWN FRAME RESET).**
Directly consumes **Theorem 1** (`slam_drift_doorway_aperture_threshold`) and roots in
`SpatialConductanceNavigation` (`screenedLaplacian`, `bondFlux`, `bondStep`,
`m_matrix_nonneg_of_source_nonneg`, `strict_positivity_on_connected_component`,
`no_spurious_interior_maxima`) and `Coupling`:
1. **(a1) Direct Theorem 1 drift-induced false-scar bottleneck dominance (`g_scar0`, `g_true`, and `Wiped` beat drifted `Intact`):**
   Given a **zero-drift scar-passable** doorway window
   (`∃ k : Fin N, cellFitsDoorway (a + r_cut) (b - r_cut) x₀ h (k_off + k)`, ruling out pinching
   caused by `r_cut` alone and forcing `0 < ε`!) and supercritical two-pass drift
   `(doorwayWidth a b - 2 * r_cut) / 2 ≤ ε`:
   - For EVERY drift pair `(δ_L, δ_R)`, `rasterDoorwayCoupling ... (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R) ... ≤ g_true`;
   - At explicit opposite-sign drift `(ε, -ε)`, `g_pers ≡ 0` (`ψ_pers (Sum.inl 1) = 0`, zero flux),
     whereas the zero-drift scarred map `g_scar0`, the unscarred physical map `g_true`, AND the
     blank `Wiped` map `g_wiped := blankDoorwayCoupling N g₀` ALL maintain `0 = ψ_pers (Sum.inl 1) < ψ (Sum.inl 1)`
     and strictly positive goalward flux (into a physically fitting cell for `g_scar0` and `g_true`);
2. **(a2) General two-room false-cut dominance on arbitrary universe-0 finite graphs `{ι : Type}`:**
   When symmetric `g_pers, g_wiped` agree inside `A` and inside `Aᶜ` and `g_pers` seals the
   source-free room `A` while `g_wiped` keeps an open doorway `(v_d, u_d)` reachable from `u_goal ∉ A`
   and reaching all of `A`, `∀ u v, g_pers u v ≤ g_wiped u v` follows directly, `∀ u ∈ A, 0 = ψ_pers u < ψ_wiped u`,
   `g_pers` has zero flux on `A`, and `g_wiped` has strictly positive cross-cut goalward flux
   (at `(u_d, v_d)` when unique);
3. **(a3) Drift-free dead-end scar pruning strictly improves over `Wiped` (`0 < ψ_wiped u < ψ_pers u`):**
   On any finite symmetric graph with a source-free dead-end branch `B` (`S|_B = 0`) attached to
   `Bᶜ` at a single junction `u₀ ∉ B`, pruning dead-end leakage bonds (`g_pers = 0` on `Bᶜ × B`,
   `g_pers = g_wiped` on `Bᶜ × Bᶜ`) yields `ψ_wiped x ≤ ψ_pers x` on `Bᶜ`, and whenever `u_goal ∉ B`
   (`0 < S u_goal`) reaches `u₀` in `g_pers` and `g_wiped` has an open leakage bond `0 < g_wiped u₀ y₀`
   (`y₀ ∈ B`), strictly `0 < ψ_wiped u < ψ_pers u` at EVERY corridor vertex `u` reachable from `u₀`
   in `g_pers`;
4. **(b) Respawn teleportation, kidnapped-robot minimax floor, & same-doorway chart-reset contrast (`d428 B1`):**
   - **(b1)** In any universe-0 `[NormedAddCommGroup E]`, unreset triangle bounds (tight at
     `x_hat_prev = x_end`), kidnapped-robot minimax floor `‖x₁ - x₂‖ / 2 ≤ max (poseError x_hat_blind x₁) (poseError x_hat_blind x₂)`
     for any estimator blind to respawn choice `x₁` vs `x₂`, and exact `poseError x_start x_start = 0`
     under chart reset;
   - **(b2)** Rigid single-teleport blackout vs chart-reset transmission on the SAME doorway
     `(a, b)`, `r_cut`, `h > 0`, `x₀`, `k_off` using signed teleport offset `d := x_hat_prev - x_start`:
     whenever `doorwayWidth a b - r_cut ≤ |x_end - x_start| - poseError x_hat_prev x_end`,
     `g_unreset := rasterDoorwayCoupling N (driftedLeft a r_cut d) (driftedRight b r_cut d) x₀ h k_off g₀`
     is identically zero (`ψ_unreset (Sum.inl 1) = 0`, zero flux for every `h > 0`), whereas whenever
     `k_off` covers a cell fitting `[a + r_cut, b - r_cut]`, chart reset (`d = 0`) achieves
     `0 = ψ_unreset (Sum.inl 1) < ψ_reset (Sum.inl 1)` and strictly positive doorway flux;
   - **(b3)** Multi-pass opposite-sign drift-budget corollary: when two wall passes realize
     `(ε_unreset, -ε_unreset)` within budget `ε_unreset = poseError x_hat_prev x_start`, blackout
     triggers at the lower two-pass threshold `(doorwayWidth a b - 2 * r_cut) / 2 ≤ |x_end - x_start| - poseError x_hat_prev x_end`. -/
theorem spatial_map_transfer_scar_tradeoff_and_frame_reset :
    -- (a1) Direct Theorem 1 drift-induced false-scar dominance (certified against g_scar0, g_true, AND g_wiped)
    ((∀ (N : ℕ) (a b ε r_cut x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
        (κ S : (Fin 2 ⊕ Fin N) → ℝ),
        0 ≤ ε → 0 ≤ r_cut → (doorwayWidth a b - 2 * r_cut) / 2 ≤ ε → 0 < h →
        (∃ k : Fin N, cellFitsDoorway (a + r_cut) (b - r_cut) x₀ h (k_off + (k : ℤ))) →
        0 < (g₀ : ℝ) → 0 < D → (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) →
        0 < S (Sum.inl 0) → S (Sum.inl 1) = 0 →
        0 < ε ∧ |ε| ≤ ε ∧ |-ε| ≤ ε ∧
        let g_pers := rasterDoorwayCoupling N (driftedLeft a r_cut ε)
          (driftedRight b r_cut (-ε)) x₀ h k_off g₀
        let g_scar0 := rasterDoorwayCoupling N (driftedLeft a r_cut 0)
          (driftedRight b r_cut 0) x₀ h k_off g₀
        let g_true := rasterDoorwayCoupling N a b x₀ h k_off g₀
        let g_wiped := blankDoorwayCoupling N g₀
        (∀ δ_L δ_R u v,
          rasterDoorwayCoupling N (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R) x₀ h k_off g₀ u v
            ≤ g_true u v) ∧
        (∀ u v, g_pers u v = 0) ∧
        (∃! ψ_pers, screenedLaplacian g_pers D κ ψ_pers = S) ∧
        (∃! ψ_scar0, screenedLaplacian g_scar0 D κ ψ_scar0 = S) ∧
        (∃! ψ_true, screenedLaplacian g_true D κ ψ_true = S) ∧
        (∃! ψ_wiped, screenedLaplacian g_wiped D κ ψ_wiped = S) ∧
        (∀ ψ_pers ψ_scar0 ψ_true ψ_wiped,
          screenedLaplacian g_pers D κ ψ_pers = S →
          screenedLaplacian g_scar0 D κ ψ_scar0 = S →
          screenedLaplacian g_true D κ ψ_true = S →
          screenedLaplacian g_wiped D κ ψ_wiped = S →
          ψ_pers (Sum.inl 1) = 0 ∧
          ψ_pers (Sum.inl 1) < ψ_scar0 (Sum.inl 1) ∧
          ψ_pers (Sum.inl 1) < ψ_true (Sum.inl 1) ∧
          ψ_pers (Sum.inl 1) < ψ_wiped (Sum.inl 1) ∧
          (∀ u v, bondFlux g_pers ψ_pers u v = 0) ∧
          (∃ k : Fin N, cellFitsDoorway (a + r_cut) (b - r_cut) x₀ h (k_off + (k : ℤ)) ∧
            0 < bondFlux g_scar0 ψ_scar0 (Sum.inl 1) (Sum.inr k)) ∧
          (∃ k : Fin N, cellFitsDoorway a b x₀ h (k_off + (k : ℤ)) ∧
            0 < bondFlux g_true ψ_true (Sum.inl 1) (Sum.inr k)) ∧
          (∃ k : Fin N, 0 < bondFlux g_wiped ψ_wiped (Sum.inl 1) (Sum.inr k)))) ∧
     -- (a2) General two-room false-cut dominance on arbitrary finite graphs (deriving g_pers ≤ g_wiped)
     (∀ {ι : Type} [Fintype ι] [DecidableEq ι]
        (g_pers g_wiped : Coupling ι),
        (∀ u v, g_pers u v = g_pers v u) → (∀ u v, g_wiped u v = g_wiped v u) →
        ∀ {D : ℝ}, 0 < D → ∀ (κ S : ι → ℝ),
        (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) →
        ∀ (A : Finset ι) (u_goal v_d u_d : ι),
        (∀ u ∈ A, ∀ v ∈ A, g_pers u v = g_wiped u v) →
        (∀ u, u ∉ A → ∀ v, v ∉ A → g_pers u v = g_wiped u v) →
        (∀ u ∈ A, S u = 0) →
        (∀ u ∈ A, ∀ v, v ∉ A → g_pers u v = 0) →
        0 < S u_goal →
        Relation.ReflTransGen (bondStep g_wiped) u_goal v_d →
        v_d ∉ A → u_d ∈ A → 0 < (g_wiped v_d u_d : ℝ) →
        (∀ u ∈ A, Relation.ReflTransGen (bondStep g_wiped) u_d u) →
        (∀ u v, g_pers u v ≤ g_wiped u v) ∧
        (∃! ψ_pers, screenedLaplacian g_pers D κ ψ_pers = S) ∧
        (∃! ψ_wiped, screenedLaplacian g_wiped D κ ψ_wiped = S) ∧
        (∀ ψ_pers ψ_wiped,
          screenedLaplacian g_pers D κ ψ_pers = S →
          screenedLaplacian g_wiped D κ ψ_wiped = S →
          (∀ u ∈ A, ψ_pers u = 0 ∧ 0 < ψ_wiped u) ∧
          (∀ u ∈ A, ∀ v, bondFlux g_pers ψ_pers u v = 0 ∧ bondFlux g_pers ψ_pers v u = 0) ∧
          (∃ u_m ∈ A, ∃ v_m, v_m ∉ A ∧ 0 < bondFlux g_wiped ψ_wiped u_m v_m) ∧
          ((∀ u ∈ A, ∀ v, v ∉ A → 0 < (g_wiped u v : ℝ) → u = u_d ∧ v = v_d) →
            0 < bondFlux g_wiped ψ_wiped u_d v_d))) ∧
     -- (a3) Drift-free dead-end scar pruning strictly improves over Wiped along the open corridor
     (∀ {ι : Type} [Fintype ι] [DecidableEq ι]
        (g_wiped g_pers : Coupling ι),
        (∀ u v, g_wiped u v = g_wiped v u) → (∀ u v, g_pers u v = g_pers v u) →
        ∀ {D : ℝ}, 0 < D → ∀ (κ S : ι → ℝ),
        (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) →
        ∀ (B : Finset ι) (u_goal u₀ y₀ : ι),
        (∀ y ∈ B, S y = 0) →
        (∀ x, x ∉ B → ∀ y, y ∉ B → g_pers x y = g_wiped x y) →
        (∀ x, x ∉ B → ∀ y ∈ B, g_pers x y = 0) →
        u₀ ∉ B →
        (∀ x, x ∉ B → ∀ y ∈ B, 0 < (g_wiped x y : ℝ) → x = u₀) →
        y₀ ∈ B → 0 < (g_wiped u₀ y₀ : ℝ) →
        u_goal ∉ B → 0 < S u_goal →
        Relation.ReflTransGen (bondStep g_pers) u_goal u₀ →
        (∃! ψ_wiped, screenedLaplacian g_wiped D κ ψ_wiped = S) ∧
        (∃! ψ_pers, screenedLaplacian g_pers D κ ψ_pers = S) ∧
        (∀ ψ_wiped ψ_pers,
          screenedLaplacian g_wiped D κ ψ_wiped = S →
          screenedLaplacian g_pers D κ ψ_pers = S →
          (∀ y ∈ B, ψ_pers y = 0 ∧ ψ_wiped y < ψ_wiped u₀) ∧
          (∀ x, x ∉ B → ψ_wiped x ≤ ψ_pers x) ∧
          (∀ u : ι, Relation.ReflTransGen (bondStep g_pers) u₀ u →
            u ∉ B ∧ 0 < ψ_wiped u ∧ ψ_wiped u < ψ_pers u)))) ∧
    -- (b) Respawn teleportation, kidnapped-robot minimax floor & same-doorway chart-reset contrast (d428 B1)
    ((∀ {E : Type} [NormedAddCommGroup E] (x_end x_start x_hat_prev : E),
        ‖x_end - x_start‖ - poseError x_hat_prev x_end ≤ poseError x_hat_prev x_start ∧
        poseError x_hat_prev x_start ≤ ‖x_end - x_start‖ + poseError x_hat_prev x_end ∧
        (poseError x_hat_prev x_end = 0 → poseError x_hat_prev x_start = ‖x_end - x_start‖) ∧
        poseError x_start x_start = 0) ∧
     (∀ {E : Type} [NormedAddCommGroup E] (x₁ x₂ x_hat_blind : E),
        ‖x₁ - x₂‖ / 2 ≤ max (poseError x_hat_blind x₁) (poseError x_hat_blind x₂) ∧
        (x₁ ≠ x₂ → 0 < max (poseError x_hat_blind x₁) (poseError x_hat_blind x₂))) ∧
     -- (b2) Rigid single-teleport blackout vs chart-reset transmission on the SAME doorway & window
     (∀ (N : ℕ) (a b r_cut x_end x_start x_hat_prev x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
        (κ S : (Fin 2 ⊕ Fin N) → ℝ),
        0 ≤ r_cut → 0 < h →
        doorwayWidth a b - r_cut ≤ |x_end - x_start| - poseError x_hat_prev x_end →
        0 < (g₀ : ℝ) → 0 < D → (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) →
        0 < S (Sum.inl 0) → S (Sum.inl 1) = 0 →
        let d := x_hat_prev - x_start
        let g_unreset := rasterDoorwayCoupling N (driftedLeft a r_cut d)
          (driftedRight b r_cut d) x₀ h k_off g₀
        let g_reset := rasterDoorwayCoupling N (driftedLeft a r_cut 0)
          (driftedRight b r_cut 0) x₀ h k_off g₀
        doorwayWidth a b - r_cut ≤ |d| ∧
        (∀ u v, g_unreset u v = 0) ∧
        (∃! ψ_unreset, screenedLaplacian g_unreset D κ ψ_unreset = S) ∧
        (∀ ψ_unreset, screenedLaplacian g_unreset D κ ψ_unreset = S →
          ψ_unreset (Sum.inl 1) = 0 ∧ ∀ u v, bondFlux g_unreset ψ_unreset u v = 0) ∧
        ((∃ k : Fin N, cellFitsDoorway (a + r_cut) (b - r_cut) x₀ h (k_off + (k : ℤ))) →
          (∃! ψ_reset, screenedLaplacian g_reset D κ ψ_reset = S) ∧
          (∀ ψ_unreset ψ_reset,
            screenedLaplacian g_unreset D κ ψ_unreset = S →
            screenedLaplacian g_reset D κ ψ_reset = S →
            0 = ψ_unreset (Sum.inl 1) ∧
            ψ_unreset (Sum.inl 1) < ψ_reset (Sum.inl 1) ∧
            ∃ k : Fin N, 0 < bondFlux g_reset ψ_reset (Sum.inl 1) (Sum.inr k)))) ∧
     -- (b3) Multi-pass opposite-sign drift-budget corollary (lower two-pass threshold)
     (∀ (a b r_cut x_end x_start x_hat_prev : ℝ), 0 ≤ r_cut →
        (doorwayWidth a b - 2 * r_cut) / 2 ≤ |x_end - x_start| - poseError x_hat_prev x_end →
        let ε_unreset := poseError x_hat_prev x_start
        (doorwayWidth a b - 2 * r_cut) / 2 ≤ ε_unreset ∧
        ∀ (N : ℕ) (x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
          (κ S : (Fin 2 ⊕ Fin N) → ℝ),
          0 < h → 0 ≤ D → (∀ u, 0 < κ u) → S (Sum.inl 1) = 0 →
          let g := rasterDoorwayCoupling N (driftedLeft a r_cut ε_unreset)
            (driftedRight b r_cut (-ε_unreset)) x₀ h k_off g₀
          (∀ u v, g u v = 0) ∧
          (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
          (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
            ψ_star (Sum.inl 1) = 0 ∧ ∀ u v, bondFlux g ψ_star u v = 0))) := by
  obtain ⟨_, ⟨_, hthm1_b2a, _, _⟩, hthm1_c, hthm1_d⟩ := slam_drift_doorway_aperture_threshold
  obtain ⟨⟨_, _, hcut_gen⟩, ⟨hopen_gen, _, _⟩⟩ := multiscale_conductance_doorway_nonpinching
  have hnorm_bounds : ∀ {E : Type} [NormedAddCommGroup E] (x_end x_start x_hat_prev : E),
      ‖x_end - x_start‖ - poseError x_hat_prev x_end ≤ poseError x_hat_prev x_start ∧
      poseError x_hat_prev x_start ≤ ‖x_end - x_start‖ + poseError x_hat_prev x_end ∧
      (poseError x_hat_prev x_end = 0 → poseError x_hat_prev x_start = ‖x_end - x_start‖) ∧
      poseError x_start x_start = 0 := by
    intro E _ x_end x_start x_hat_prev
    unfold poseError
    have htri1 : ‖x_end - x_start‖ ≤ ‖x_hat_prev - x_end‖ + ‖x_hat_prev - x_start‖ := by
      calc ‖x_end - x_start‖
          = ‖(x_end - x_hat_prev) + (x_hat_prev - x_start)‖ := by rw [sub_add_sub_cancel]
        _ ≤ ‖x_end - x_hat_prev‖ + ‖x_hat_prev - x_start‖ := norm_add_le _ _
        _ = ‖x_hat_prev - x_end‖ + ‖x_hat_prev - x_start‖ := by rw [norm_sub_rev]
    have htri2 : ‖x_hat_prev - x_start‖ ≤ ‖x_end - x_start‖ + ‖x_hat_prev - x_end‖ := by
      calc ‖x_hat_prev - x_start‖
          = ‖(x_hat_prev - x_end) + (x_end - x_start)‖ := by rw [sub_add_sub_cancel]
        _ ≤ ‖x_hat_prev - x_end‖ + ‖x_end - x_start‖ := norm_add_le _ _
        _ = ‖x_end - x_start‖ + ‖x_hat_prev - x_end‖ := add_comm _ _
    exact ⟨by linarith, htri2, fun h0 => by linarith, by simp⟩
  have hkidnap : ∀ {E : Type} [NormedAddCommGroup E] (x₁ x₂ x_hat_blind : E),
      ‖x₁ - x₂‖ / 2 ≤ max (poseError x_hat_blind x₁) (poseError x_hat_blind x₂) ∧
      (x₁ ≠ x₂ → 0 < max (poseError x_hat_blind x₁) (poseError x_hat_blind x₂)) := by
    intro E _ x₁ x₂ x_hat_blind
    unfold poseError
    have htri : ‖x₁ - x₂‖ ≤ ‖x_hat_blind - x₁‖ + ‖x_hat_blind - x₂‖ := by
      calc ‖x₁ - x₂‖
          = ‖(x₁ - x_hat_blind) + (x_hat_blind - x₂)‖ := by rw [sub_add_sub_cancel]
        _ ≤ ‖x₁ - x_hat_blind‖ + ‖x_hat_blind - x₂‖ := norm_add_le _ _
        _ = ‖x_hat_blind - x₁‖ + ‖x_hat_blind - x₂‖ := by rw [norm_sub_rev]
    have hmax_ge : ‖x₁ - x₂‖ / 2 ≤ max ‖x_hat_blind - x₁‖ ‖x_hat_blind - x₂‖ := by
      have h1 : ‖x_hat_blind - x₁‖ ≤ max ‖x_hat_blind - x₁‖ ‖x_hat_blind - x₂‖ := le_max_left _ _
      have h2 : ‖x_hat_blind - x₂‖ ≤ max ‖x_hat_blind - x₁‖ ‖x_hat_blind - x₂‖ := le_max_right _ _
      linarith
    refine ⟨hmax_ge, fun hne => ?_⟩
    have hpos : 0 < ‖x₁ - x₂‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hne)
    linarith
  refine ⟨⟨?_, ?_, ?_⟩, ⟨hnorm_bounds, hkidnap, ?_, ?_⟩⟩
  · -- (a1) Direct Theorem 1 drift-induced false-scar bottleneck dominance
    intro N a b ε r_cut x₀ h k_off g₀ D κ S hε hr hsuper hh hpass_scar hg0 hD hκ hS hS0 hS1
    obtain ⟨c0, hc0_scar⟩ := hpass_scar
    have hε_pos : 0 < ε := by
      unfold cellFitsDoorway at hc0_scar
      unfold doorwayWidth at hsuper
      linarith [hc0_scar.1, hc0_scar.2]
    obtain ⟨_, hε_abs, hnegε_abs, _, hblackout⟩ := (hthm1_c a b ε r_cut hε hr).2 hsuper
    refine ⟨hε_pos, hε_abs, hnegε_abs, ?_⟩
    dsimp only
    obtain ⟨hg_pers0, huniq_p, hsol_p_all⟩ := hblackout N x₀ h k_off g₀ D κ S hh (le_of_lt hD) hκ hS1
    have hpass_true : ∃ k : Fin N, cellFitsDoorway a b x₀ h (k_off + (k : ℤ)) :=
      ⟨c0, by linarith [hc0_scar.1], by linarith [hc0_scar.2]⟩
    have hpass_scar0 : ∃ k : Fin N,
        cellFitsDoorway (a + r_cut + 0) (b - r_cut - 0) x₀ h (k_off + (k : ℤ)) :=
      ⟨c0, by simpa using hc0_scar⟩
    obtain ⟨huniq_s0, hsol_s0_all⟩ :=
      hthm1_b2a N a b 0 r_cut x₀ h k_off g₀ D κ S le_rfl hr hh hpass_scar0
        hg0 hD hκ hS hS0 0 0 (by simp) (by simp)
    obtain ⟨huniq_t, hsol_t_all⟩ :=
      raster_open_cell_transmission N a b x₀ h k_off g₀ D κ S hpass_true hg0 hD hκ hS hS0
    set g_wiped := blankDoorwayCoupling N g₀
    have hg_w : ∀ u v, g_wiped u v = g_wiped v u := blankDoorwayCoupling_symm N g₀
    have hmono_true : ∀ δ_L δ_R u v,
        rasterDoorwayCoupling N (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R) x₀ h k_off g₀ u v
          ≤ rasterDoorwayCoupling N a b x₀ h k_off g₀ u v := fun δ_L δ_R u v =>
      rasterDoorwayCoupling_mono_aperture N (driftedLeft a r_cut δ_L) (driftedRight b r_cut δ_R)
        a b x₀ h k_off g₀ (le_max_left _ _) (min_le_left _ _) u v
    refine ⟨hmono_true, hg_pers0, huniq_p, huniq_s0, huniq_t,
      (screenedLaplacian_bijective g_wiped hg_w (le_of_lt hD) κ hκ).2 S,
      fun ψ_pers ψ_scar0 ψ_true ψ_wiped hsp hss hst hsw => ?_⟩
    obtain ⟨hψp1, _, hflux_p0⟩ := hsol_p_all ψ_pers hsp
    obtain ⟨hψs0_pos, hflux_s0⟩ := hsol_s0_all ψ_scar0 hss
    obtain ⟨ks0, hfit_ks0, hflux_ks0⟩ := hflux_s0 hS1
    have hfit_ks0' : cellFitsDoorway (a + r_cut) (b - r_cut) x₀ h (k_off + (ks0 : ℤ)) := by
      have hL0 : driftedLeft a r_cut 0 = a + r_cut := by
        unfold driftedLeft; rw [max_eq_right (by linarith)]; ring
      have hR0 : driftedRight b r_cut 0 = b - r_cut := by
        unfold driftedRight; rw [min_eq_right (by linarith)]; ring
      rwa [hL0, hR0] at hfit_ks0
    obtain ⟨hψt1_pos, hflux_t⟩ := hsol_t_all ψ_true hst
    obtain ⟨kt, hfit_kt, hflux_kt⟩ := hflux_t hS1
    have hg_0c : bondStep g_wiped (Sum.inl 0) (Sum.inr c0) := hg0
    have hg_c1 : bondStep g_wiped (Sum.inr c0) (Sum.inl 1) := hg0
    have hreach_w : Relation.ReflTransGen (bondStep g_wiped) (Sum.inl 0) (Sum.inl 1) :=
      Relation.ReflTransGen.tail (Relation.ReflTransGen.single hg_0c) hg_c1
    have hψw1_pos : 0 < ψ_wiped (Sum.inl 1) :=
      strict_positivity_on_connected_component g_wiped hg_w hD κ S ψ_wiped hκ hS hsw hS0 hreach_w
    obtain ⟨⟨_, v, hgv, hψ_lt, _⟩, _, _⟩ :=
      no_spurious_interior_maxima g_wiped hD κ S ψ_wiped hκ hsw hS1 hψw1_pos
    have hflux_w : ∃ k : Fin N, 0 < bondFlux g_wiped ψ_wiped (Sum.inl 1) (Sum.inr k) := by
      cases v with
      | inl r =>
        have hzero : (g_wiped (Sum.inl 1) (Sum.inl r) : ℝ) = 0 := by
          change ((0 : NNReal) : ℝ) = 0; simp
        linarith
      | inr k =>
        exact ⟨k, mul_pos hgv (sub_pos.mpr hψ_lt)⟩
    exact ⟨hψp1, by linarith, by linarith, by linarith, hflux_p0,
      ⟨ks0, hfit_ks0', hflux_ks0⟩, ⟨kt, hfit_kt, hflux_kt⟩, hflux_w⟩
  · -- (a2) General two-room false-cut dominance on arbitrary finite graphs (deriving g_pers ≤ g_wiped)
    intro ι _ _ g_pers g_wiped hgp hgw D hD κ S hκ hS A u_goal v_d u_d
      hagree_A hagree_Ac hSA hcut hSgoal hreach_g hv_out hu_in hbond hreach_A
    have hle_all : ∀ u v, g_pers u v ≤ g_wiped u v := by
      intro u v
      by_cases hu : u ∈ A
      · by_cases hv : v ∈ A
        · exact le_of_eq (hagree_A u hu v hv)
        · rw [hcut u hu v hv]; exact bot_le
      · by_cases hv : v ∈ A
        · rw [hgp u v, hcut v hv u hu]; exact bot_le
        · exact le_of_eq (hagree_Ac u hu v hv)
    have hpers := hcut_gen g_pers hgp (le_of_lt hD) κ S hκ A hcut hSA
    refine ⟨hle_all, hpers.1, (screenedLaplacian_bijective g_wiped hgw (le_of_lt hD) κ hκ).2 S,
      fun ψ_pers ψ_wiped hsol_p hsol_w => ?_⟩
    have hbl_p := hpers.2 ψ_pers hsol_p
    have hopen := hopen_gen g_wiped hgw hD κ S ψ_wiped hκ hS hsol_w A u_goal v_d u_d
      hSgoal hreach_g hv_out hu_in hbond
    have hpos_A : ∀ u ∈ A, 0 < ψ_wiped u := fun u hu => hopen.1 u (hreach_A u hu)
    obtain ⟨u_m, hu_m_in, hmax⟩ := Finset.exists_max_image A ψ_wiped ⟨u_d, hu_in⟩
    have hψ_m_pos : 0 < ψ_wiped u_m := hpos_A u_m hu_m_in
    obtain ⟨⟨_, v_m, hgv_m, hψ_lt, _⟩, _, _⟩ :=
      no_spurious_interior_maxima g_wiped hD κ S ψ_wiped hκ hsol_w (hSA u_m hu_m_in) hψ_m_pos
    have hv_m_out : v_m ∉ A := fun hv_in => by linarith [hmax v_m hv_in]
    have hflux_m : 0 < bondFlux g_wiped ψ_wiped u_m v_m := mul_pos hgv_m (sub_pos.mpr hψ_lt)
    exact ⟨fun u hu => ⟨hbl_p.1 u hu, hpos_A u hu⟩, hbl_p.2,
      ⟨u_m, hu_m_in, v_m, hv_m_out, hflux_m⟩, fun huniq => (hopen.2 hSA huniq).2⟩
  · -- (a3) Drift-free dead-end scar pruning strictly improves over Wiped along open corridor
    intro ι _ _ g_wiped g_pers hgw hgp D hD κ S hκ hS B u_goal u₀ y₀
      hSB hagree hcut_pers hu₀_out hsingle hy₀_in hleak hu_goal_out hSgoal hreach_g0
    refine ⟨(screenedLaplacian_bijective g_wiped hgw (le_of_lt hD) κ hκ).2 S,
      (screenedLaplacian_bijective g_pers hgp (le_of_lt hD) κ hκ).2 S,
      fun ψ_wiped ψ_pers hsol_w hsol_p => ?_⟩
    have hcut_B : ∀ y ∈ B, ∀ x, x ∉ B → g_pers y x = 0 := fun y hy x hx => by
      rw [hgp y x]; exact hcut_pers x hx y hy
    have hpers_B0 : ∀ y ∈ B, ψ_pers y = 0 :=
      (zero_flux_and_component_decoupling_across_cut g_pers hgp (le_of_lt hD) κ S ψ_pers hκ B hcut_B).2.2.1
        hsol_p hSB
    have hψw_nn : ∀ x : ι, 0 ≤ ψ_wiped x :=
      m_matrix_nonneg_of_source_nonneg g_wiped (le_of_lt hD) κ S ψ_wiped hκ hS hsol_w
    have hreach_g0_w : Relation.ReflTransGen (bondStep g_wiped) u_goal u₀ :=
      (reach_pers_stays_outside_and_transfers g_wiped g_pers B hagree hcut_pers hu_goal_out hreach_g0).2
    have hψw_u0_pos : 0 < ψ_wiped u₀ :=
      strict_positivity_on_connected_component g_wiped hgw hD κ S ψ_wiped hκ hS hsol_w hSgoal hreach_g0_w
    have hB_lt_u0 : ∀ y ∈ B, ψ_wiped y < ψ_wiped u₀ := by
      intro y hy
      obtain ⟨y_max, hy_max_in, hmax⟩ := Finset.exists_max_image B ψ_wiped ⟨y, hy⟩
      rcases (hψw_nn y_max).lt_or_eq with hpos | hzero
      · obtain ⟨⟨_, z, hgz, hlt, _⟩, _, _⟩ :=
          no_spurious_interior_maxima g_wiped hD κ S ψ_wiped hκ hsol_w (hSB y_max hy_max_in) hpos
        have hz_out : z ∉ B := fun hz_in => by linarith [hmax z hz_in]
        have hgz' : 0 < (g_wiped z y_max : ℝ) := by rwa [hgw z y_max]
        have hz_eq : z = u₀ := hsingle z hz_out y_max hy_max_in hgz'
        rw [hz_eq] at hlt
        exact lt_of_le_of_lt (hmax y hy) hlt
      · calc ψ_wiped y ≤ ψ_wiped y_max := hmax y hy
          _ = 0 := hzero.symm
          _ < ψ_wiped u₀ := hψw_u0_pos
    let δ_C : ι → ℝ := fun x => if x ∈ B then 0 else ψ_pers x - ψ_wiped x
    let S_eff : ι → ℝ := fun x =>
      if x ∈ B then 0 else D * ∑ y ∈ B, (g_wiped x y : ℝ) * (ψ_wiped x - ψ_wiped y)
    have hSeff_nn : ∀ x : ι, 0 ≤ S_eff x := by
      intro x
      dsimp only [S_eff]
      split_ifs with hx
      · exact le_rfl
      · refine mul_nonneg (le_of_lt hD) (Finset.sum_nonneg fun y hy => ?_)
        rcases (NNReal.coe_nonneg (g_wiped x y)).lt_or_eq with hpos | hzero
        · have hx_eq : x = u₀ := hsingle x hx y hy hpos
          rw [hx_eq]
          exact mul_nonneg (le_of_lt (by rwa [← hx_eq])) (le_of_lt (sub_pos.mpr (hB_lt_u0 y hy)))
        · rw [← hzero, zero_mul]
    have hsol_δ : screenedLaplacian g_pers D κ δ_C = S_eff := by
      funext x
      by_cases hx : x ∈ B
      · unfold screenedLaplacian
        have hsum0 : ∑ y : ι, (g_pers x y : ℝ) * (δ_C x - δ_C y) = 0 := by
          refine Finset.sum_eq_zero fun y _ => ?_
          by_cases hy : y ∈ B
          · simp [δ_C, hx, hy]
          · rw [hcut_B x hx y hy]; simp
        rw [hsum0]
        simp [δ_C, S_eff, hx]
      · have hp_x : screenedLaplacian g_pers D κ ψ_pers x = S x := congrFun hsol_p x
        have hw_x : screenedLaplacian g_wiped D κ ψ_wiped x = S x := congrFun hsol_w x
        have hsum_δ : ∑ y : ι, (g_pers x y : ℝ) * (δ_C x - δ_C y)
            = (∑ y : ι, (g_pers x y : ℝ) * (ψ_pers x - ψ_pers y))
              - (∑ y ∈ Bᶜ, (g_wiped x y : ℝ) * (ψ_wiped x - ψ_wiped y)) := by
          have h1 : ∑ y : ι, (g_pers x y : ℝ) * (δ_C x - δ_C y)
              = ∑ y ∈ Bᶜ, (g_pers x y : ℝ) * ((ψ_pers x - ψ_pers y) - (ψ_wiped x - ψ_wiped y)) := by
            rw [← Finset.sum_add_sum_compl B]
            have hB0 : ∑ y ∈ B, (g_pers x y : ℝ) * (δ_C x - δ_C y) = 0 := by
              refine Finset.sum_eq_zero fun y hy => ?_
              rw [hcut_pers x hx y hy]; simp
            rw [hB0, zero_add]
            refine Finset.sum_congr rfl fun y hy => ?_
            rw [Finset.mem_compl] at hy
            simp only [δ_C, hx, hy, ↓reduceIte]
            ring
          have h2 : ∑ y : ι, (g_pers x y : ℝ) * (ψ_pers x - ψ_pers y)
              = ∑ y ∈ Bᶜ, (g_pers x y : ℝ) * (ψ_pers x - ψ_pers y) := by
            rw [← Finset.sum_add_sum_compl B]
            have hB0 : ∑ y ∈ B, (g_pers x y : ℝ) * (ψ_pers x - ψ_pers y) = 0 := by
              refine Finset.sum_eq_zero fun y hy => ?_
              rw [hcut_pers x hx y hy]; simp
            rw [hB0, zero_add]
          rw [h1, h2]
          have h3 : ∑ y ∈ Bᶜ, (g_pers x y : ℝ) * ((ψ_pers x - ψ_pers y) - (ψ_wiped x - ψ_wiped y))
              = (∑ y ∈ Bᶜ, (g_pers x y : ℝ) * (ψ_pers x - ψ_pers y))
                - (∑ y ∈ Bᶜ, (g_pers x y : ℝ) * (ψ_wiped x - ψ_wiped y)) := by
            rw [← Finset.sum_sub_distrib]
            exact Finset.sum_congr rfl fun y _ => by ring
          rw [h3]
          congr 1
          refine Finset.sum_congr rfl fun y hy => ?_
          rw [Finset.mem_compl] at hy
          rw [hagree x hx y hy]
        have hsum_w : ∑ y : ι, (g_wiped x y : ℝ) * (ψ_wiped x - ψ_wiped y)
            = (∑ y ∈ B, (g_wiped x y : ℝ) * (ψ_wiped x - ψ_wiped y))
              + (∑ y ∈ Bᶜ, (g_wiped x y : ℝ) * (ψ_wiped x - ψ_wiped y)) :=
          (Finset.sum_add_sum_compl B _).symm
        unfold screenedLaplacian at hp_x hw_x ⊢
        rw [hsum_δ]
        simp only [δ_C, S_eff, hx, ↓reduceIte]
        rw [hsum_w] at hw_x
        linarith
    have hδ_nn : ∀ x : ι, 0 ≤ δ_C x :=
      m_matrix_nonneg_of_source_nonneg g_pers (le_of_lt hD) κ S_eff δ_C hκ hSeff_nn hsol_δ
    have hSeff_u0_pos : 0 < S_eff u₀ := by
      simp only [S_eff, hu₀_out, ↓reduceIte]
      refine mul_pos hD ?_
      have hterm_pos : 0 < (g_wiped u₀ y₀ : ℝ) * (ψ_wiped u₀ - ψ_wiped y₀) :=
        mul_pos hleak (sub_pos.mpr (hB_lt_u0 y₀ hy₀_in))
      have hsum_ge : (g_wiped u₀ y₀ : ℝ) * (ψ_wiped u₀ - ψ_wiped y₀)
          ≤ ∑ y ∈ B, (g_wiped u₀ y : ℝ) * (ψ_wiped u₀ - ψ_wiped y) :=
        Finset.single_le_sum
          (fun y hy => mul_nonneg (NNReal.coe_nonneg _) (le_of_lt (sub_pos.mpr (hB_lt_u0 y hy))))
          hy₀_in
      linarith
    refine ⟨fun y hy => ⟨hpers_B0 y hy, hB_lt_u0 y hy⟩, fun x hx => ?_, fun u hreach_u => ?_⟩
    · have := hδ_nn x
      simp only [δ_C, hx, ↓reduceIte] at this
      linarith
    · have htr := reach_pers_stays_outside_and_transfers g_wiped g_pers B hagree hcut_pers hu₀_out hreach_u
      have hψw_u_pos : 0 < ψ_wiped u :=
        strict_positivity_on_connected_component g_wiped hgw hD κ S ψ_wiped hκ hS hsol_w hSgoal
          (Relation.ReflTransGen.trans hreach_g0_w htr.2)
      have hδ_u_pos : 0 < δ_C u :=
        strict_positivity_on_connected_component g_pers hgp hD κ S_eff δ_C hκ hSeff_nn hsol_δ
          hSeff_u0_pos hreach_u
      simp only [δ_C, htr.1, ↓reduceIte] at hδ_u_pos
      exact ⟨htr.1, hψw_u_pos, by linarith⟩
  · -- (b2) Rigid single-teleport blackout vs chart-reset transmission on the SAME doorway & window
    intro N a b r_cut x_end x_start x_hat_prev x₀ h k_off g₀ D κ S
      hr hh htele hg0 hD hκ hS hS0 hS1
    dsimp only
    set d := x_hat_prev - x_start
    have hlb : |x_end - x_start| - poseError x_hat_prev x_end ≤ |d| := by
      simpa [poseError, Real.norm_eq_abs, d] using (hnorm_bounds x_end x_start x_hat_prev).1
    have hd_ge : doorwayWidth a b - r_cut ≤ |d| := le_trans htele hlb
    have hmax_ge : doorwayWidth a b - r_cut ≤ max |d| r_cut := le_trans hd_ge (le_max_left _ _)
    obtain ⟨_, hblack_rigid⟩ := (hthm1_d a b r_cut d hr).2.2.2 hmax_ge
    obtain ⟨hg_un0, huniq_un, hsol_un_all⟩ :=
      hblack_rigid N x₀ h k_off g₀ D κ S hh (le_of_lt hD) hκ hS1
    refine ⟨hd_ge, hg_un0, huniq_un, fun ψ_un hsu =>
        ⟨(hsol_un_all ψ_un hsu).1, (hsol_un_all ψ_un hsu).2.2⟩,
      fun hopen_reset => ?_⟩
    have hopen_zero : ∃ k : Fin N,
        cellFitsDoorway (a + r_cut + 0) (b - r_cut - 0) x₀ h (k_off + (k : ℤ)) := by
      simpa using hopen_reset
    have hreset := hthm1_b2a N a b 0 r_cut x₀ h k_off g₀ D κ S le_rfl hr hh hopen_zero
      hg0 hD hκ hS hS0 0 0 (by simp) (by simp)
    refine ⟨hreset.1, fun ψ_un ψ_res hsu hsr => ?_⟩
    have hψun0 := (hsol_un_all ψ_un hsu).1
    have hres_pos := hreset.2 ψ_res hsr
    obtain ⟨k, _, hflux⟩ := hres_pos.2 hS1
    exact ⟨hψun0.symm, by linarith [hψun0, hres_pos.1], ⟨k, hflux⟩⟩
  · -- (b3) Multi-pass opposite-sign drift-budget corollary
    intro a b r_cut x_end x_start x_hat_prev hr htele
    dsimp only
    set ε_unreset := poseError x_hat_prev x_start
    have hlb : |x_end - x_start| - poseError x_hat_prev x_end ≤ ε_unreset := by
      simpa [Real.norm_eq_abs] using (hnorm_bounds x_end x_start x_hat_prev).1
    have hsuper : (doorwayWidth a b - 2 * r_cut) / 2 ≤ ε_unreset := le_trans htele hlb
    have hε_nn : 0 ≤ ε_unreset := norm_nonneg _
    obtain ⟨_, _, _, _, hblackout⟩ := (hthm1_c a b ε_unreset r_cut hε_nn hr).2 hsuper
    refine ⟨hsuper, fun N x₀ h k_off g₀ D κ S hh hD hκ hS1 => ?_⟩
    obtain ⟨hg0, huniq, hsol_all⟩ := hblackout N x₀ h k_off g₀ D κ S hh hD hκ hS1
    exact ⟨hg0, huniq, fun ψ_star hsol => ⟨(hsol_all ψ_star hsol).1, (hsol_all ψ_star hsol).2.2⟩⟩

end SpatialMapTransferAndFrameReset

/-! ============================================================================
    SECTION 3 — THERMODYNAMIC LEDGER NON-TAUTOLOGY & SHARP FALSIFIABILITY
    ============================================================================ -/

section ThermoLedgerFalsifiability

/-- Calibrated per-tick thermodynamic ledger margin (`d428 M1`):
`W / T_act + I_tot - (I_phi * (I_tot + Real.log n_carved) - C_0)`. -/
noncomputable def thermoMargin (W T_act I_tot I_phi C_0 n_carved : ℝ) : ℝ :=
  W / T_act + I_tot - (I_phi * (I_tot + Real.log n_carved) - C_0)

private lemma log_six_lt_two : Real.log 6 < 2 := by
  rw [Real.log_lt_iff_lt_exp (by norm_num : (0 : ℝ) < 6)]
  have he1 : (2.7 : ℝ) < Real.exp 1 := lt_trans (by norm_num) Real.exp_one_gt_d9
  have he2 : Real.exp 2 = Real.exp 1 * Real.exp 1 := by
    rw [← Real.exp_add]; norm_num
  rw [he2]
  nlinarith

/-- **THEOREM 3 (THERMODYNAMIC LEDGER NON-TAUTOLOGY & SHARP FALSIFIABILITY CHARACTERIZATION).**
Pure real-algebra characterization (`.mathematics`) of the `d428 M1` thermodynamic ledger
`thermoMargin W T_act I_tot I_phi C_0 n_carved`:
1. Exact violation equivalence: `thermoMargin < 0 ↔ W / T_act + (1 - I_phi) * I_tot + C_0 < I_phi * Real.log n_carved`;
2. **Tautology regimes (`n_carved ≤ 1` OR `I_phi = 0`):** for all admissible parameter tuples
   (`0 ≤ W, 0 < T_act, 0 ≤ I_tot, 0 ≤ I_phi ≤ 1, 0 ≤ C_0, 0 < n_carved`), if `n_carved ≤ 1`
   (in particular single-floor `n_carved = 1`) OR `I_phi = 0`, then `C_0 ≤ thermoMargin` and
   `0 ≤ thermoMargin` identically (zero violations are algebraically forced);
3. **Sharp falsifiability iff:** for every `0 < T_act`, `0 ≤ I_phi ≤ 1`, and `0 < n_carved`,
   `(∃ W I_tot C_0, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧ thermoMargin W T_act I_tot I_phi C_0 n_carved < 0) ↔ 0 < I_phi ∧ 1 < n_carved`,
   while strict satisfaction (`0 < thermoMargin`) is always achievable;
4. **Constructive `d428` witnesses at `n_carved = 6, I_phi = 1`:**
   `thermoMargin 0 T_act I_tot 1 0 6 = -Real.log 6 < 0` vs `0 < thermoMargin 2 1 I_tot 1 0 6`. -/
theorem thermo_ledger_nontautology_and_falsifiability :
    -- (1) Exact algebraic violation equivalence
    (∀ (W T_act I_tot I_phi C_0 n_carved : ℝ),
      thermoMargin W T_act I_tot I_phi C_0 n_carved < 0 ↔
        W / T_act + (1 - I_phi) * I_tot + C_0 < I_phi * Real.log n_carved) ∧
    -- (2) Tautology regimes (n_carved = 1, 0 < n_carved ≤ 1, and I_phi = 0)
    (∀ (W T_act I_tot I_phi C_0 : ℝ),
      0 ≤ W → 0 < T_act → 0 ≤ I_tot → 0 ≤ I_phi → I_phi ≤ 1 → 0 ≤ C_0 →
      thermoMargin W T_act I_tot I_phi C_0 1 = W / T_act + (1 - I_phi) * I_tot + C_0 ∧
      C_0 ≤ thermoMargin W T_act I_tot I_phi C_0 1 ∧
      0 ≤ thermoMargin W T_act I_tot I_phi C_0 1 ∧
      (∀ n_carved : ℝ, 0 < n_carved → (n_carved ≤ 1 ∨ I_phi = 0) →
        C_0 ≤ thermoMargin W T_act I_tot I_phi C_0 n_carved ∧
        0 ≤ thermoMargin W T_act I_tot I_phi C_0 n_carved)) ∧
    -- (3) Sharp falsifiability iff & unconditional satisfiability
    (∀ (T_act I_phi n_carved : ℝ),
      0 < T_act → 0 ≤ I_phi → I_phi ≤ 1 → 0 < n_carved →
      ((∃ W I_tot C_0 : ℝ, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧
          thermoMargin W T_act I_tot I_phi C_0 n_carved < 0) ↔
        0 < I_phi ∧ 1 < n_carved) ∧
      (∃ W I_tot C_0 : ℝ, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧
        0 < thermoMargin W T_act I_tot I_phi C_0 n_carved)) ∧
    -- (4) Constructive d428 witnesses at n_carved = 6, I_phi = 1
    (∀ (T_act I_tot : ℝ), 0 < T_act →
      thermoMargin 0 T_act I_tot 1 0 6 = -Real.log 6 ∧
      thermoMargin 0 T_act I_tot 1 0 6 < 0 ∧
      0 < thermoMargin 2 1 I_tot 1 0 6) := by
  have htaut : ∀ (W T_act I_tot I_phi C_0 : ℝ),
      0 ≤ W → 0 < T_act → 0 ≤ I_tot → 0 ≤ I_phi → I_phi ≤ 1 → 0 ≤ C_0 →
      thermoMargin W T_act I_tot I_phi C_0 1 = W / T_act + (1 - I_phi) * I_tot + C_0 ∧
      C_0 ≤ thermoMargin W T_act I_tot I_phi C_0 1 ∧
      0 ≤ thermoMargin W T_act I_tot I_phi C_0 1 ∧
      (∀ n_carved : ℝ, 0 < n_carved → (n_carved ≤ 1 ∨ I_phi = 0) →
        C_0 ≤ thermoMargin W T_act I_tot I_phi C_0 n_carved ∧
        0 ≤ thermoMargin W T_act I_tot I_phi C_0 n_carved) := by
    intro W T_act I_tot I_phi C_0 hW hT hI hIp_nn hIp_le1 hC0
    have hWT : 0 ≤ W / T_act := div_nonneg hW (le_of_lt hT)
    have h1I : 0 ≤ (1 - I_phi) * I_tot := mul_nonneg (by linarith) hI
    have heq1 : thermoMargin W T_act I_tot I_phi C_0 1 = W / T_act + (1 - I_phi) * I_tot + C_0 := by
      unfold thermoMargin; rw [Real.log_one]; ring
    refine ⟨heq1, by linarith, by linarith, fun n_carved hn_pos hcase => ?_⟩
    have hprod_np : I_phi * Real.log n_carved ≤ 0 := by
      rcases hcase with hle1 | h0
      · exact mul_nonpos_of_nonneg_of_nonpos hIp_nn (Real.log_nonpos (le_of_lt hn_pos) hle1)
      · rw [h0, zero_mul]
    have hexp : thermoMargin W T_act I_tot I_phi C_0 n_carved
        = W / T_act + (1 - I_phi) * I_tot + C_0 - I_phi * Real.log n_carved := by
      unfold thermoMargin; ring
    exact ⟨by linarith, by linarith⟩
  refine ⟨?_, htaut, ?_, ?_⟩
  · intro W T_act I_tot I_phi C_0 n_carved
    unfold thermoMargin
    constructor <;> intro h <;> linarith
  · intro T_act I_phi n_carved hT hIp_nn hIp_le1 hn_pos
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · rintro ⟨W, I_tot, C_0, hW, hI, hC0, hlt⟩
      by_contra hnot
      have hcase : n_carved ≤ 1 ∨ I_phi = 0 := by
        by_cases hIp0 : I_phi = 0
        · exact Or.inr hIp0
        · left
          have hIp_pos : 0 < I_phi := lt_of_le_of_ne hIp_nn (Ne.symm hIp0)
          by_contra hn1
          push Not at hn1
          exact hnot ⟨hIp_pos, hn1⟩
      have hnn := ((htaut W T_act I_tot I_phi C_0 hW hT hI hIp_nn hIp_le1 hC0).2.2.2 n_carved hn_pos hcase).2
      linarith
    · rintro ⟨hIp_pos, hn1⟩
      refine ⟨0, 0, 0, le_rfl, le_rfl, le_rfl, ?_⟩
      unfold thermoMargin
      have hlog_pos : 0 < Real.log n_carved := Real.log_pos hn1
      have hprod_pos : 0 < I_phi * Real.log n_carved := mul_pos hIp_pos hlog_pos
      simp only [zero_div, zero_add, sub_zero]
      linarith
    · refine ⟨T_act * (max (I_phi * Real.log n_carved) 0 + 1), 0, 0,
        mul_nonneg (le_of_lt hT) (by linarith [le_max_right (I_phi * Real.log n_carved) 0]),
        le_rfl, le_rfl, ?_⟩
      unfold thermoMargin
      rw [mul_div_cancel_left₀ _ hT.ne']
      linarith [le_max_left (I_phi * Real.log n_carved) 0]
  · intro T_act I_tot hT
    have heq : thermoMargin 0 T_act I_tot 1 0 6 = -Real.log 6 := by
      unfold thermoMargin; rw [zero_div]; ring
    have hlog6_pos : 0 < Real.log 6 := Real.log_pos (by norm_num)
    have hsat : 0 < thermoMargin 2 1 I_tot 1 0 6 := by
      unfold thermoMargin; linarith [log_six_lt_two]
    exact ⟨heq, by linarith, hsat⟩

end ThermoLedgerFalsifiability

/-! ============================================================================
    SECTION 4 — BIDIRECTIONAL CHIRAL RING SWITCHING & SPINE DISSIPATION LEDGER
    ============================================================================ -/

section ChiralSwitchingAndLedgerFalsifiability

/-- Ternary step-sign readout of a real chiral circulation signal `ω`:
`+1` for `ω > 0`, `-1` for `ω < 0`, and `0` (stall) for `ω = 0`. -/
noncomputable def chiralStepSign (ω : ℝ) : ℤ :=
  if 0 < ω then 1 else if ω < 0 then -1 else 0

/-- Constant-step periodic walk on the `N`-cell perimeter `ZMod N`. -/
def ringWalk (N : ℕ) (s₀ : ZMod N) (step : ℤ) (t : ℕ) : ZMod N :=
  s₀ + (t : ZMod N) * (step : ZMod N)

/-- Step-by-step walk on `ZMod N` driven by a time-varying step sequence `steps : ℕ → ℤ`. -/
def ringWalkSeq (N : ℕ) (s₀ : ZMod N) (steps : ℕ → ℤ) : ℕ → ZMod N
  | 0 => s₀
  | t + 1 => ringWalkSeq N s₀ steps t + (steps t : ZMod N)

/-- Mid-walk sign-switching schedule: moves by `+step` for `k` ticks, then switches to `-step`. -/
def midWalkSwitchSeq (step : ℤ) (k : ℕ) (t : ℕ) : ℤ :=
  if t < k then step else -step

/-- Canonical `Spine.canonPhaseFlow` circulation of the `(m + 1)`-unit directed `ChiralRing`
in uniformly twisted unit-amplitude state `twist q θ` at zero natural frequency (`ω = 0, d = 0`). -/
noncomputable def chiralRingCirculation (m : ℕ) (g : NNReal) (q : ℤ) (θ : ℝ) (i : Fin (m + 1)) : ℝ :=
  Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0
    (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i

/-- Exact Lyapunov dissipation rate `-d/dt (ChiralRing.ringEnergy)` of the `(m + 1)`-unit Spine
directed `ChiralRing` (`chiralRingCoupling m g`, `ω = 0, d = 0`) at phase field `φ`. -/
noncomputable def chiralRingDissipation (m : ℕ) (g : NNReal) (φ : ZMod (m + 1) → ℝ) : ℝ :=
  ((g : ℝ) / 2) * ∑ i : ZMod (m + 1),
    (Real.sin (ChiralRing.diff φ i) - Real.sin (ChiralRing.diff φ (i - 1))) ^ 2

/-- Non-rigid pulse phase state on `ZMod (m + 1)` (`π/2` at site `0`, `0` elsewhere) exhibiting
strictly positive `ChiralRing` Lyapunov dissipation `≥ 2 * g` for every `m ≥ 1` and `g > 0`. -/
noncomputable def chiralPulseState (m : ℕ) (i : ZMod (m + 1)) : ℝ :=
  if i = 0 then Real.pi / 2 else 0

private lemma ringWalkSeq_const (N : ℕ) (s₀ : ZMod N) (c : ℤ) (t : ℕ) :
    ringWalkSeq N s₀ (fun _ => c) t = ringWalk N s₀ c t := by
  induction t with
  | zero => simp [ringWalkSeq, ringWalk]
  | succ t ih =>
    simp only [ringWalkSeq, ih, ringWalk, Nat.cast_add, Nat.cast_one]
    ring

private lemma ringWalkSeq_midWalkSwitch_prefix (N : ℕ) (s₀ : ZMod N) (step : ℤ) (k : ℕ) :
    ∀ t : ℕ, t ≤ k → ringWalkSeq N s₀ (midWalkSwitchSeq step k) t = ringWalk N s₀ step t := by
  intro t ht
  induction t with
  | zero => simp [ringWalkSeq, ringWalk]
  | succ t ih =>
    have ht_lt : t < k := by omega
    simp only [ringWalkSeq, ih (by omega), midWalkSwitchSeq, ht_lt, ↓reduceIte,
      ringWalk, Nat.cast_add, Nat.cast_one]
    ring

private lemma ringWalkSeq_midWalkSwitch_suffix (N : ℕ) (s₀ : ZMod N) (step : ℤ) (k : ℕ) :
    ∀ j : ℕ, ringWalkSeq N s₀ (midWalkSwitchSeq step k) (k + j)
      = ringWalk N s₀ step k - (j : ZMod N) * (step : ZMod N) := by
  intro j
  induction j with
  | zero =>
    simpa using ringWalkSeq_midWalkSwitch_prefix N s₀ step k k le_rfl
  | succ j ih =>
    have hnot : ¬ (k + j < k) := by omega
    calc ringWalkSeq N s₀ (midWalkSwitchSeq step k) (k + (j + 1))
        = ringWalkSeq N s₀ (midWalkSwitchSeq step k) (k + j)
            + (midWalkSwitchSeq step k (k + j) : ZMod N) := rfl
      _ = (ringWalk N s₀ step k - (j : ZMod N) * (step : ZMod N)) + ((-step : ℤ) : ZMod N) := by
            rw [ih]; simp [midWalkSwitchSeq, hnot]
      _ = ringWalk N s₀ step k - ((j + 1 : ℕ) : ZMod N) * (step : ZMod N) := by
            push_cast; ring

private lemma chiralStepSign_neg (ω : ℝ) : chiralStepSign (-ω) = -(chiralStepSign ω) := by
  unfold chiralStepSign
  rcases lt_trichotomy ω 0 with hneg | rfl | hpos
  · have hpos' : 0 < -ω := neg_pos.mpr hneg
    have hnot : ¬ (0 < ω) := not_lt.mpr (le_of_lt hneg)
    simp [hpos', hneg, hnot]
  · simp
  · have hneg' : -ω < 0 := neg_lt_zero.mpr hpos
    have hnot' : ¬ (0 < -ω) := not_lt.mpr (le_of_lt hneg')
    simp [hpos, hneg', hnot']

private lemma chiralStepSign_pos {ω : ℝ} (hω : 0 < ω) : chiralStepSign ω = 1 := by
  unfold chiralStepSign; simp [hω]

private lemma chiralStepSign_neg_of_lt {ω : ℝ} (hω : ω < 0) : chiralStepSign ω = -1 := by
  unfold chiralStepSign
  have hnot : ¬ (0 < ω) := not_lt.mpr (le_of_lt hω)
  simp [hω, hnot]

private lemma orientation_trap_ring_separation (N : ℕ) (hN : 3 ≤ N) (s₀ : ZMod N)
    (step : ℤ) (hstep : step = 1 ∨ step = -1) :
    let goal : ZMod N := s₀ - (step : ZMod N)
    (∀ t : ℕ, t < N - 1 → ringWalk N s₀ step t ≠ goal) ∧
    ringWalk N s₀ step (N - 1) = goal ∧
    ringWalk N s₀ (-step) 1 = goal ∧
    (∀ g : ZMod N, ∃ s : ℤ, (s = 1 ∨ s = -1) ∧ ∃ t : ℕ, t ≤ N / 2 ∧ ringWalk N s₀ s t = g) ∧
    (∀ k : ℕ, ringWalkSeq N s₀ (midWalkSwitchSeq step k) (2 * k + 1) = goal) := by
  dsimp only
  haveI : NeZero N := ⟨by omega⟩
  have hstep_sq : (step : ZMod N) * (step : ZMod N) = 1 := by
    rcases hstep with rfl | rfl <;> simp
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro t ht heq
    unfold ringWalk at heq
    have hmul0 : (((t + 1 : ℕ) : ZMod N)) * (step : ZMod N) = 0 := by
      push_cast
      calc ((t : ZMod N) + 1) * (step : ZMod N)
          = (s₀ + (t : ZMod N) * (step : ZMod N)) - (s₀ - (step : ZMod N)) := by ring
        _ = 0 := sub_eq_zero.mpr heq
    have hcast0 : ((t + 1 : ℕ) : ZMod N) = 0 := by
      calc ((t + 1 : ℕ) : ZMod N)
          = ((t + 1 : ℕ) : ZMod N) * ((step : ZMod N) * (step : ZMod N)) := by
              rw [hstep_sq, mul_one]
        _ = (((t + 1 : ℕ) : ZMod N) * (step : ZMod N)) * (step : ZMod N) := by ring
        _ = 0 := by rw [hmul0, zero_mul]
    have hdvd : N ∣ t + 1 := (ZMod.natCast_eq_zero_iff (t + 1) N).mp hcast0
    have hle : N ≤ t + 1 := Nat.le_of_dvd (Nat.succ_pos t) hdvd
    omega
  · unfold ringWalk
    have hN0 : ((N : ℕ) : ZMod N) = 0 := ZMod.natCast_self N
    have hcast : ((N - 1 : ℕ) : ZMod N) = -1 := by
      have hadd : ((N - 1 : ℕ) : ZMod N) + 1 = 0 := by
        have hnat : (N - 1) + 1 = N := by omega
        calc ((N - 1 : ℕ) : ZMod N) + 1
            = (((N - 1) + 1 : ℕ) : ZMod N) := by push_cast; rfl
          _ = ((N : ℕ) : ZMod N) := by rw [hnat]
          _ = 0 := hN0
      calc ((N - 1 : ℕ) : ZMod N) = ((N - 1 : ℕ) : ZMod N) + 1 - 1 := by ring
        _ = 0 - 1 := by rw [hadd]
        _ = -1 := by ring
    rw [hcast]; ring
  · unfold ringWalk
    simp only [Nat.cast_one, Int.cast_neg, one_mul]
    ring
  · intro g
    set d : ℕ := (g - s₀).val
    have hd_lt : d < N := ZMod.val_lt (g - s₀)
    have hd_cast : (d : ZMod N) = g - s₀ := ZMod.natCast_zmod_val (g - s₀)
    by_cases hle : d ≤ N / 2
    · refine ⟨1, Or.inl rfl, d, hle, ?_⟩
      unfold ringWalk
      rw [hd_cast]
      simp
    · refine ⟨-1, Or.inr rfl, N - d, by omega, ?_⟩
      unfold ringWalk
      have hsub_cast : ((N - d : ℕ) : ZMod N) = -(d : ZMod N) := by
        have hadd : ((N - d : ℕ) : ZMod N) + (d : ZMod N) = 0 := by
          have hnat : (N - d) + d = N := by omega
          calc ((N - d : ℕ) : ZMod N) + (d : ZMod N)
              = (((N - d) + d : ℕ) : ZMod N) := by push_cast; rfl
            _ = ((N : ℕ) : ZMod N) := by rw [hnat]
            _ = 0 := ZMod.natCast_self N
        calc ((N - d : ℕ) : ZMod N)
            = ((N - d : ℕ) : ZMod N) + (d : ZMod N) - (d : ZMod N) := by ring
          _ = 0 - (d : ZMod N) := by rw [hadd]
          _ = -(d : ZMod N) := by ring
      rw [hsub_cast, hd_cast]
      simp
  · intro k
    have hidx : 2 * k + 1 = k + (k + 1) := by omega
    rw [hidx, ringWalkSeq_midWalkSwitch_suffix]
    unfold ringWalk
    push_cast
    ring

private lemma sin_lag_eq_zero_iff (m : ℕ) (q : ℤ) :
    Real.sin (ChiralRing.lag (m + 1) q) = 0 ↔ ((m + 1 : ℤ) ∣ 2 * q) := by
  rw [Real.sin_eq_zero_iff]
  unfold ChiralRing.lag
  have hm_ne : ((m + 1 : ℕ) : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero m)
  have hpi_ne : Real.pi ≠ 0 := Real.pi_ne_zero
  constructor
  · rintro ⟨k, hk⟩
    refine ⟨k, ?_⟩
    have hmul : (k : ℝ) * Real.pi * ((m + 1 : ℕ) : ℝ) = 2 * Real.pi * (q : ℝ) := by
      have h1 := congrArg (· * ((m + 1 : ℕ) : ℝ)) hk
      rwa [div_mul_cancel₀ _ hm_ne] at h1
    have hcancel : (k : ℝ) * ((m + 1 : ℕ) : ℝ) = 2 * (q : ℝ) := by
      apply mul_right_cancel₀ hpi_ne
      linarith
    apply Int.cast_injective (α := ℝ)
    push_cast at hcancel ⊢
    linarith
  · rintro ⟨k, hk⟩
    refine ⟨k, ?_⟩
    have hreal : (2 * (q : ℝ)) = ((m + 1 : ℕ) : ℝ) * (k : ℝ) := by
      have h := congrArg (fun z : ℤ => (z : ℝ)) hk
      push_cast at h ⊢
      exact h
    field_simp [hm_ne]
    linarith

private lemma sin_lag_pos_of_small_pos_winding (m : ℕ) (q : ℤ)
    (hq_pos : 0 < q) (hq_lt : 2 * q < (m + 1 : ℤ)) :
    0 < Real.sin (ChiralRing.lag (m + 1) q) := by
  unfold ChiralRing.lag
  have hm_pos : (0 : ℝ) < (m + 1 : ℕ) := by positivity
  have hqR_pos : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hq_pos
  have hqR_lt : 2 * (q : ℝ) < ((m + 1 : ℕ) : ℝ) := by exact_mod_cast hq_lt
  have hlo : 0 < 2 * Real.pi * (q : ℝ) / ((m + 1 : ℕ) : ℝ) :=
    div_pos (mul_pos (mul_pos (by norm_num) Real.pi_pos) hqR_pos) hm_pos
  have hhi : 2 * Real.pi * (q : ℝ) / ((m + 1 : ℕ) : ℝ) < Real.pi := by
    rw [div_lt_iff₀ hm_pos]
    nlinarith [Real.pi_pos]
  exact Real.sin_pos_of_pos_of_lt_pi hlo hhi

private lemma chiralRingDissipation_nonneg (m : ℕ) (g : NNReal) (φ : ZMod (m + 1) → ℝ) :
    0 ≤ chiralRingDissipation m g φ := by
  unfold chiralRingDissipation
  exact mul_nonneg (div_nonneg (NNReal.coe_nonneg g) (by norm_num))
    (Finset.sum_nonneg fun _ _ => sq_nonneg _)

private lemma chiralRingDissipation_twist_eq_zero (m : ℕ) (g : NNReal) (q : ℤ) (θ : ℝ) :
    chiralRingDissipation m g (ChiralRing.twist (n := m + 1) q θ) = 0 := by
  unfold chiralRingDissipation
  have hsum0 : ∑ i : ZMod (m + 1),
      (Real.sin (ChiralRing.diff (ChiralRing.twist (n := m + 1) q θ) i)
        - Real.sin (ChiralRing.diff (ChiralRing.twist (n := m + 1) q θ) (i - 1))) ^ 2 = 0 := by
    refine Finset.sum_eq_zero fun i _ => ?_
    unfold ChiralRing.diff
    rw [ChiralRing.twist_pred (n := m + 1) q θ i, ChiralRing.twist_pred (n := m + 1) q θ (i - 1)]
    ring
  rw [hsum0, mul_zero]

private lemma chiralRingDissipation_pulse_ge (m : ℕ) (hm : 1 ≤ m) (g : NNReal) :
    2 * (g : ℝ) ≤ chiralRingDissipation m g (chiralPulseState m) := by
  unfold chiralRingDissipation
  have h1_ne_0 : (1 : ZMod (m + 1)) ≠ 0 := by
    intro h
    have hdvd : m + 1 ∣ 1 := (ZMod.natCast_eq_zero_iff 1 (m + 1)).mp (by simpa using h)
    have hle : m + 1 ≤ 1 := Nat.le_of_dvd (by norm_num) hdvd
    omega
  have hneg1_ne_0 : (-1 : ZMod (m + 1)) ≠ 0 := by
    intro h
    apply h1_ne_0
    have := congrArg Neg.neg h
    simpa using this
  have hdiff0 : ChiralRing.diff (chiralPulseState m) 0 = -(Real.pi / 2) := by
    unfold ChiralRing.diff chiralPulseState
    have h01 : (0 : ZMod (m + 1)) - 1 = -1 := by ring
    rw [h01, if_neg hneg1_ne_0, if_pos rfl]
    ring
  have hdiff1 : ChiralRing.diff (chiralPulseState m) 1 = Real.pi / 2 := by
    unfold ChiralRing.diff chiralPulseState
    have h11 : (1 : ZMod (m + 1)) - 1 = 0 := by ring
    rw [h11, if_pos rfl, if_neg h1_ne_0]
    ring
  have hterm1 :
      (Real.sin (ChiralRing.diff (chiralPulseState m) 1)
        - Real.sin (ChiralRing.diff (chiralPulseState m) ((1 : ZMod (m + 1)) - 1))) ^ 2 = 4 := by
    have h11 : (1 : ZMod (m + 1)) - 1 = 0 := by ring
    rw [h11, hdiff1, hdiff0, Real.sin_neg, Real.sin_pi_div_two]
    ring
  have hsum_ge : (4 : ℝ) ≤ ∑ i : ZMod (m + 1),
      (Real.sin (ChiralRing.diff (chiralPulseState m) i)
        - Real.sin (ChiralRing.diff (chiralPulseState m) (i - 1))) ^ 2 := by
    rw [← hterm1]
    exact Finset.single_le_sum
      (f := fun i : ZMod (m + 1) =>
        (Real.sin (ChiralRing.diff (chiralPulseState m) i)
          - Real.sin (ChiralRing.diff (chiralPulseState m) (i - 1))) ^ 2)
      (fun _ _ => sq_nonneg _) (Finset.mem_univ (1 : ZMod (m + 1)))
  have hg2_nn : (0 : ℝ) ≤ (g : ℝ) / 2 := div_nonneg (NNReal.coe_nonneg g) (by norm_num)
  have hmul := mul_le_mul_of_nonneg_left hsum_ge hg2_nn
  linarith

/-- **THEOREM 4 (BIDIRECTIONAL `ChiralRing` SWITCHING VS. STATIC ORIENTATION TRAP & SPINE DISSIPATION LEDGER).**
Rooted in `Spine.canonPhaseFlow`, `ChiralRing`, `slQuarterTurn`, Wave 12 Theorem 3
(`ChiralStrategyAndGaugeComposition.whisker_chiral_wall_following_invariance`), and consuming
Theorem 3 (`thermo_ledger_nontautology_and_falsifiability`):
1. **(a1) Static orientation trap, fair all-target `≤ ⌊N/2⌋` upper bound, & mid-walk switching on `ZMod N` (`3 ≤ N`):**
   Every fixed unit step `step ∈ {1, -1}` fails to reach its mirror target `goal = s₀ - step` for
   all `t < N - 1` and hits at `t = N - 1`, whereas `-step` hits in `1` step; across ALL targets
   `g : ZMod N`, bidirectional sign choice hits in `≤ N / 2` steps; and for every `k : ℕ`,
   `midWalkSwitchSeq step k` arrives at `goal` at tick `2 * k + 1`;
2. **(a2) Direct Spine `ChiralRing` bidirectional winding-flip weld (`q ↦ -q`) & sharp circulation iff:**
   `chiralRingCirculation m g q θ i = g * sin(lag (m + 1) q)` negates under `q ↦ -q` (while
   `reciprocalRingCoupling` yields `0` and stalls at `s₀`); exact non-stall criterion
   `sin(lag (m + 1) q) = 0 ↔ ((m + 1 : ℤ) ∣ 2 * q)` (with `0 < q ∧ 2 * q < m + 1 ⇒ sin > 0`);
   whenever `0 < g` and `¬ ((m + 1 : ℤ) ∣ 2 * q)`, fixed winding `q` suffers the `N - 1` orientation
   trap while exogenous winding reversal `q ↦ -q` hits `goal` in `1` step;
3. **(a3) Honest fixed-sign equivalence (`d428 D5`):**
   - Discrete `ZMod N`: any strictly one-signed signal `σ : ℕ → ℝ` induces the IDENTICAL walk as
     any static constant `α₀` of the same sign;
   - Continuous `SLPlane` straight-wall tangential dynamics: along trajectories solving `wallVelocity`
     with `∀ s ≥ 0, 0 < σ s` and `0 < α₀` (resp. `< 0` and `< 0`), BOTH tangential coordinates `s_σ, s_α`
     are strictly monotone on `[0, ∞)`, `s_σ` never reaches the opposite side of `s_σ 0` AND `s_α`
     never reaches the opposite side of `s_α 0`, and when `s_σ 0 = s_α 0`, `s_σ t = s_α (τ t)` via
     the strictly increasing time reparametrization `τ(t) := (s_σ t - s_σ 0) / α₀`;
4. **(b) Spine-rooted `ChiralRing` Lyapunov dissipation ledger (consuming Theorem 3):**
   Along any trajectory solving `Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0 (Spine.unitState (φ t))`,
   `HasDerivAt (fun s => ChiralRing.ringEnergy (φ s)) (-(chiralRingDissipation m g (φ t))) t` with
   `0 ≤ chiralRingDissipation m g φ`. Evaluating `thermoMargin` at Spine work `W := chiralRingDissipation m g φ`:
   - Whenever `0 < n_carved` and (`n_carved ≤ 1` OR `I_phi = 0`) (`0 ≤ I_phi ≤ 1, 0 ≤ I_tot, 0 ≤ C_0, 0 < T_act`),
     `thermoMargin ≥ C_0 ≥ 0` identically for EVERY ring state `φ`;
   - On EVERY rigidly rotating twisted state `ChiralRing.twist q θ`, `chiralRingDissipation = 0`,
     yielding strict violation `thermoMargin = -(I_phi * Real.log n_carved) < 0` whenever `0 < I_phi, 1 < n_carved`
     (and `-Real.log 6 < 0` for all `I_tot` at `n_carved = 6, I_phi = 1, C_0 = 0`);
   - Conversely, for every `1 ≤ m`, the non-rigid state `chiralPulseState m` dissipates
     `2 * (g : ℝ) ≤ chiralRingDissipation m g (chiralPulseState m)`, achieving strictly positive
     `0 < thermoMargin` at `T_act = 1, I_phi = 1, C_0 = 0, n_carved = 6` whenever `1 ≤ (g : ℝ)`! -/
theorem chiral_ring_bidirectional_switching_and_ledger_falsifiability :
    -- (a1) Exact ZMod N orientation trap, fair all-target ≤ N/2 bound, and mid-walk switching
    ((∀ (N : ℕ), 3 ≤ N → ∀ (s₀ : ZMod N) (step : ℤ), (step = 1 ∨ step = -1) →
        let goal : ZMod N := s₀ - (step : ZMod N)
        (∀ t : ℕ, t < N - 1 → ringWalk N s₀ step t ≠ goal) ∧
        ringWalk N s₀ step (N - 1) = goal ∧
        ringWalk N s₀ (-step) 1 = goal ∧
        (∀ g : ZMod N, ∃ s : ℤ, (s = 1 ∨ s = -1) ∧ ∃ t : ℕ, t ≤ N / 2 ∧ ringWalk N s₀ s t = g) ∧
        (∀ k : ℕ, ringWalkSeq N s₀ (midWalkSwitchSeq step k) (2 * k + 1) = goal)) ∧
     -- (a2) Direct Spine ChiralRing bidirectional winding-flip weld & sharp non-stall iff
     (∀ (m : ℕ) (g : NNReal) (q : ℤ) (θ : ℝ) (i : Fin (m + 1)),
        chiralRingCirculation m g q θ i = (g : ℝ) * Real.sin (ChiralRing.lag (m + 1) q) ∧
        chiralRingCirculation m g (-q) θ i = -(chiralRingCirculation m g q θ i) ∧
        Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0
          (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i = 0 ∧
        (∀ (N : ℕ) (s₀ : ZMod N) (t : ℕ),
          ringWalk N s₀
            (chiralStepSign (Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0
              (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i)) t = s₀) ∧
        (Real.sin (ChiralRing.lag (m + 1) q) = 0 ↔ ((m + 1 : ℤ) ∣ 2 * q)) ∧
        (0 < q → 2 * q < (m + 1 : ℤ) → 0 < Real.sin (ChiralRing.lag (m + 1) q)) ∧
        (0 < (g : ℝ) → ¬ ((m + 1 : ℤ) ∣ 2 * q) →
          let step_pos := chiralStepSign (chiralRingCirculation m g q θ i)
          let step_neg := chiralStepSign (chiralRingCirculation m g (-q) θ i)
          (step_pos = 1 ∨ step_pos = -1) ∧
          step_neg = -step_pos ∧
          ∀ (N : ℕ), 3 ≤ N → ∀ (s₀ : ZMod N),
            let goal : ZMod N := s₀ - (step_pos : ZMod N)
            (∀ t : ℕ, t < N - 1 → ringWalk N s₀ step_pos t ≠ goal) ∧
            ringWalk N s₀ step_pos (N - 1) = goal ∧
            ringWalk N s₀ step_neg 1 = goal)) ∧
     -- (a3) Honest fixed-sign equivalence (discrete ZMod N & continuous SLPlane tangential dynamics)
     ((∀ (N : ℕ) (s₀ : ZMod N) (σ : ℕ → ℝ) (α₀ : ℝ),
        (((∀ t, 0 < σ t) ∧ 0 < α₀) ∨ ((∀ t, σ t < 0) ∧ α₀ < 0)) →
        (∀ t : ℕ, chiralStepSign (σ t) = chiralStepSign α₀) ∧
        (∀ t : ℕ, ringWalkSeq N s₀ (fun k => chiralStepSign (σ k)) t
          = ringWalk N s₀ (chiralStepSign α₀) t)) ∧
      (∀ (p_wall n : SLPlane), inner ℝ n n = 1 →
        ∀ (f_σ f_α : ℝ → ℝ) (σ : ℝ → ℝ) (α₀ : ℝ) (p_σ p_α : ℝ → SLPlane),
          let s_σ : ℝ → ℝ := fun t => inner ℝ (p_σ t - p_wall) (slQuarterTurn n)
          let s_α : ℝ → ℝ := fun t => inner ℝ (p_α t - p_wall) (slQuarterTurn n)
          (∀ s : ℝ, 0 ≤ s → HasDerivAt p_σ (wallVelocity f_σ n (σ s) (inner ℝ (p_σ s - p_wall) n)) s) →
          (∀ s : ℝ, 0 ≤ s → HasDerivAt p_α (wallVelocity f_α n α₀ (inner ℝ (p_α s - p_wall) n)) s) →
          (∀ t : ℝ, 0 ≤ t → s_α t = s_α 0 + α₀ * t) ∧
          ((∀ s : ℝ, 0 ≤ s → 0 < σ s) → 0 < α₀ →
            StrictMonoOn s_σ (Set.Ici 0) ∧
            StrictMonoOn s_α (Set.Ici 0) ∧
            (∀ s_target : ℝ, s_target < s_σ 0 → ∀ t : ℝ, 0 ≤ t → s_σ t ≠ s_target) ∧
            (∀ s_target : ℝ, s_target < s_α 0 → ∀ t : ℝ, 0 ≤ t → s_α t ≠ s_target) ∧
            (s_σ 0 = s_α 0 →
              let τ : ℝ → ℝ := fun t => (s_σ t - s_σ 0) / α₀
              τ 0 = 0 ∧ StrictMonoOn τ (Set.Ici 0) ∧ ∀ t : ℝ, 0 ≤ t → s_σ t = s_α (τ t))) ∧
          ((∀ s : ℝ, 0 ≤ s → σ s < 0) → α₀ < 0 →
            StrictAntiOn s_σ (Set.Ici 0) ∧
            StrictAntiOn s_α (Set.Ici 0) ∧
            (∀ s_target : ℝ, s_σ 0 < s_target → ∀ t : ℝ, 0 ≤ t → s_σ t ≠ s_target) ∧
            (∀ s_target : ℝ, s_α 0 < s_target → ∀ t : ℝ, 0 ≤ t → s_α t ≠ s_target) ∧
            (s_σ 0 = s_α 0 →
              let τ : ℝ → ℝ := fun t => (s_σ t - s_σ 0) / α₀
              τ 0 = 0 ∧ StrictMonoOn τ (Set.Ici 0) ∧ ∀ t : ℝ, 0 ≤ t → s_σ t = s_α (τ t)))))) ∧
    -- (b) Spine-rooted ChiralRing Lyapunov dissipation ledger (consuming Theorem 3)
    ((∀ (m : ℕ) (g : NNReal) (φ : ℝ → ZMod (m + 1) → ℝ) (t : ℝ),
        (∀ i : Fin (m + 1), HasDerivAt (fun s => φ s i)
          (Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0 (Spine.unitState (φ t)) i) t) →
        HasDerivAt (fun s => ChiralRing.ringEnergy (φ s)) (-(chiralRingDissipation m g (φ t))) t) ∧
     (∀ (m : ℕ) (g : NNReal) (φ : ZMod (m + 1) → ℝ) (T_act I_tot I_phi C_0 n_carved : ℝ),
        0 < T_act → 0 ≤ I_tot → 0 ≤ I_phi → I_phi ≤ 1 → 0 ≤ C_0 → 0 < n_carved →
        0 ≤ chiralRingDissipation m g φ ∧
        ((n_carved ≤ 1 ∨ I_phi = 0) →
          C_0 ≤ thermoMargin (chiralRingDissipation m g φ) T_act I_tot I_phi C_0 n_carved ∧
          0 ≤ thermoMargin (chiralRingDissipation m g φ) T_act I_tot I_phi C_0 n_carved)) ∧
     (∀ (m : ℕ) (g : NNReal) (q : ℤ) (θ T_act I_phi n_carved : ℝ),
        0 < T_act → 0 < I_phi → 1 < n_carved →
        chiralRingDissipation m g (ChiralRing.twist (n := m + 1) q θ) = 0 ∧
        thermoMargin (chiralRingDissipation m g (ChiralRing.twist (n := m + 1) q θ))
          T_act 0 I_phi 0 n_carved = -(I_phi * Real.log n_carved) ∧
        thermoMargin (chiralRingDissipation m g (ChiralRing.twist (n := m + 1) q θ))
          T_act 0 I_phi 0 n_carved < 0 ∧
        (∀ I_tot : ℝ,
          thermoMargin (chiralRingDissipation m g (ChiralRing.twist (n := m + 1) q θ))
            T_act I_tot 1 0 6 = -Real.log 6 ∧
          thermoMargin (chiralRingDissipation m g (ChiralRing.twist (n := m + 1) q θ))
            T_act I_tot 1 0 6 < 0)) ∧
     (∀ (m : ℕ), 1 ≤ m → ∀ (g : NNReal) (I_tot : ℝ),
        2 * (g : ℝ) ≤ chiralRingDissipation m g (chiralPulseState m) ∧
        (1 ≤ (g : ℝ) →
          0 < thermoMargin (chiralRingDissipation m g (chiralPulseState m)) 1 I_tot 1 0 6))) := by
  have hunit : inner ℝ (unitVec 0) (unitVec 0) = 1 := by
    rw [PiLp.inner_apply, Fin.sum_univ_two]; simp [unitVec]
  obtain ⟨⟨_, _, _, _, _, _, hring_gen, hring_tw⟩, _, _⟩ :=
    whisker_chiral_wall_following_invariance 0 (unitVec 0) hunit
  obtain ⟨_, hledger_taut, _, hledger_w6⟩ := thermo_ledger_nontautology_and_falsifiability
  refine ⟨⟨orientation_trap_ring_separation, ?_, ⟨?_, ?_⟩⟩, ⟨?_, ?_, ?_, ?_⟩⟩
  · -- (a2) Direct Spine ChiralRing bidirectional winding-flip weld
    intro m g q θ i
    obtain ⟨hcirc, hneg, hrec⟩ := hring_tw m g q θ i
    refine ⟨hcirc, hneg, hrec, ?_, sin_lag_eq_zero_iff m q, sin_lag_pos_of_small_pos_winding m q, ?_⟩
    · intro N s₀ t
      rw [hrec]
      simp [chiralStepSign, ringWalk]
    · intro hg hndvd
      dsimp only
      have hsin : Real.sin (ChiralRing.lag (m + 1) q) ≠ 0 :=
        mt (sin_lag_eq_zero_iff m q).mp hndvd
      have hne0 : chiralRingCirculation m g q θ i ≠ 0 := by
        unfold chiralRingCirculation
        rw [hcirc]; exact mul_ne_zero hg.ne' hsin
      have hstep_pm : chiralStepSign (chiralRingCirculation m g q θ i) = 1 ∨
          chiralStepSign (chiralRingCirculation m g q θ i) = -1 := by
        rcases lt_or_gt_of_ne hne0 with hlt | hgt
        · exact Or.inr (chiralStepSign_neg_of_lt hlt)
        · exact Or.inl (chiralStepSign_pos hgt)
      have hflip : chiralStepSign (chiralRingCirculation m g (-q) θ i)
          = -(chiralStepSign (chiralRingCirculation m g q θ i)) := by
        unfold chiralRingCirculation
        rw [hneg, chiralStepSign_neg]
      refine ⟨hstep_pm, hflip, fun N hN s₀ => ?_⟩
      obtain ⟨hno, hhit, hrev, _, _⟩ := orientation_trap_ring_separation N hN s₀
        (chiralStepSign (chiralRingCirculation m g q θ i)) hstep_pm
      rw [hflip]
      exact ⟨hno, hhit, hrev⟩
  · -- (a3a) Discrete fixed-sign walk equivalence
    intro N s₀ σ α₀ hsame
    have hsign : ∀ t : ℕ, chiralStepSign (σ t) = chiralStepSign α₀ := by
      intro t
      rcases hsame with ⟨hσ, hα⟩ | ⟨hσ, hα⟩
      · rw [chiralStepSign_pos (hσ t), chiralStepSign_pos hα]
      · rw [chiralStepSign_neg_of_lt (hσ t), chiralStepSign_neg_of_lt hα]
    refine ⟨hsign, fun t => ?_⟩
    have hfun : (fun k => chiralStepSign (σ k)) = (fun _ => chiralStepSign α₀) := funext hsign
    rw [hfun, ringWalkSeq_const]
  · -- (a3b) Continuous SLPlane straight-wall fixed-sign tangential equivalence
    intro p_wall n hn f_σ f_α σ α₀ p_σ p_α
    dsimp only
    set s_σ : ℝ → ℝ := fun t => inner ℝ (p_σ t - p_wall) (slQuarterTurn n)
    set s_α : ℝ → ℝ := fun t => inner ℝ (p_α t - p_wall) (slQuarterTurn n)
    intro hp_σ hp_α
    obtain ⟨_, ⟨hproj, _⟩, _⟩ := whisker_chiral_wall_following_invariance p_wall n hn
    have hds_σ : ∀ s : ℝ, 0 ≤ s → HasDerivAt s_σ (σ s) s := by
      intro s hs
      have hsub : HasDerivAt (fun u => p_σ u - p_wall)
          (wallVelocity f_σ n (σ s) (inner ℝ (p_σ s - p_wall) n)) s := (hp_σ s hs).sub_const p_wall
      have h1 : HasDerivAt s_σ
          (inner ℝ (wallVelocity f_σ n (σ s) (inner ℝ (p_σ s - p_wall) n)) (slQuarterTurn n)) s := by
        simpa [s_σ] using hsub.inner ℝ (hasDerivAt_const s (slQuarterTurn n))
      rwa [(hproj f_σ (σ s) _).1] at h1
    have hds_α : ∀ s : ℝ, 0 ≤ s → HasDerivAt s_α α₀ s := by
      intro s hs
      have hsub : HasDerivAt (fun u => p_α u - p_wall)
          (wallVelocity f_α n α₀ (inner ℝ (p_α s - p_wall) n)) s := (hp_α s hs).sub_const p_wall
      have h1 : HasDerivAt s_α
          (inner ℝ (wallVelocity f_α n α₀ (inner ℝ (p_α s - p_wall) n)) (slQuarterTurn n)) s := by
        simpa [s_α] using hsub.inner ℝ (hasDerivAt_const s (slQuarterTurn n))
      rwa [(hproj f_α α₀ _).1] at h1
    have hs_α_eq : ∀ t : ℝ, 0 ≤ t → s_α t = s_α 0 + α₀ * t := by
      intro t ht
      have hzero : ∀ s : ℝ, 0 ≤ s → HasDerivAt (fun u => s_α u - α₀ * u) 0 s := by
        intro s hs
        have hlin : HasDerivAt (fun u => α₀ * u) α₀ s := by
          simpa using (hasDerivAt_id s).const_mul α₀
        simpa using (hds_α s hs).fun_sub hlin
      have hconst : s_α t - α₀ * t = s_α 0 - α₀ * 0 := by
        rcases eq_or_lt_of_le ht with rfl | hpos
        · rfl
        · have hcont : ContinuousOn (fun u => s_α u - α₀ * u) (Set.Icc 0 t) :=
            fun x hx => (hzero x hx.1).continuousAt.continuousWithinAt
          have hdiff : ∀ x ∈ Set.Ioo 0 t, HasDerivAt (fun u => s_α u - α₀ * u) 0 x :=
            fun x hx => hzero x (le_of_lt hx.1)
          obtain ⟨_, _, hc⟩ := exists_hasDerivAt_eq_slope (fun u => s_α u - α₀ * u) (fun _ => 0)
            hpos hcont hdiff
          have ht_ne : t - 0 ≠ 0 := by linarith
          have hnum : (s_α t - α₀ * t) - (s_α 0 - α₀ * 0) = 0 :=
            (div_eq_zero_iff.mp hc.symm).resolve_right ht_ne
          linarith
      simp only [mul_zero, sub_zero] at hconst
      linarith
    have hcont_σ : ContinuousOn s_σ (Set.Ici 0) :=
      fun x hx => (hds_σ x hx).continuousAt.continuousWithinAt
    refine ⟨hs_α_eq, ?_, ?_⟩
    · intro hσ_pos hα_pos
      have hmono_σ : StrictMonoOn s_σ (Set.Ici 0) :=
        strictMonoOn_of_deriv_pos (convex_Ici 0) hcont_σ fun x hx => by
          rw [(hds_σ x (interior_subset hx)).deriv]
          exact hσ_pos x (interior_subset hx)
      have hmono_α : StrictMonoOn s_α (Set.Ici 0) := fun t₁ ht₁ t₂ ht₂ hlt => by
        rw [hs_α_eq t₁ ht₁, hs_α_eq t₂ ht₂]; nlinarith
      refine ⟨hmono_σ, hmono_α, fun s_target hlt t ht => ?_, fun s_target hlt t ht => ?_, fun hinit => ?_⟩
      · have hge : s_σ 0 ≤ s_σ t := by
          rcases ht.lt_or_eq with hpos | rfl
          · exact le_of_lt (hmono_σ Set.self_mem_Ici ht hpos)
          · exact le_rfl
        linarith
      · have hge : s_α 0 ≤ s_α t := by rw [hs_α_eq t ht]; nlinarith
        linarith
      · change s_σ 0 = s_α 0 at hinit
        refine ⟨by simp, fun t₁ ht₁ t₂ ht₂ hlt => ?_, fun t ht => ?_⟩
        · exact div_lt_div_of_pos_right (sub_lt_sub_right (hmono_σ ht₁ ht₂ hlt) _) hα_pos
        · change s_σ t = s_α ((s_σ t - s_σ 0) / α₀)
          have hτ_nn : 0 ≤ (s_σ t - s_σ 0) / α₀ := by
            have hge : s_σ 0 ≤ s_σ t := by
              rcases ht.lt_or_eq with hpos | rfl
              · exact le_of_lt (hmono_σ Set.self_mem_Ici ht hpos)
              · exact le_rfl
            exact div_nonneg (sub_nonneg.mpr hge) (le_of_lt hα_pos)
          rw [hs_α_eq _ hτ_nn, ← hinit, mul_div_cancel₀ _ hα_pos.ne']
          ring
    · intro hσ_neg hα_neg
      have hanti_σ : StrictAntiOn s_σ (Set.Ici 0) :=
        strictAntiOn_of_deriv_neg (convex_Ici 0) hcont_σ fun x hx => by
          rw [(hds_σ x (interior_subset hx)).deriv]
          exact hσ_neg x (interior_subset hx)
      have hanti_α : StrictAntiOn s_α (Set.Ici 0) := fun t₁ ht₁ t₂ ht₂ hlt => by
        rw [hs_α_eq t₁ ht₁, hs_α_eq t₂ ht₂]; nlinarith
      refine ⟨hanti_σ, hanti_α, fun s_target hgt t ht => ?_, fun s_target hgt t ht => ?_, fun hinit => ?_⟩
      · have hle : s_σ t ≤ s_σ 0 := by
          rcases ht.lt_or_eq with hpos | rfl
          · exact le_of_lt (hanti_σ Set.self_mem_Ici ht hpos)
          · exact le_rfl
        linarith
      · have hle : s_α t ≤ s_α 0 := by rw [hs_α_eq t ht]; nlinarith
        linarith
      · change s_σ 0 = s_α 0 at hinit
        refine ⟨by simp, fun t₁ ht₁ t₂ ht₂ hlt => ?_, fun t ht => ?_⟩
        · have hsub_lt : s_σ t₂ - s_σ 0 < s_σ t₁ - s_σ 0 :=
            sub_lt_sub_right (hanti_σ ht₁ ht₂ hlt) _
          have hpos : 0 < -α₀ := neg_pos.mpr hα_neg
          change (s_σ t₁ - s_σ 0) / α₀ < (s_σ t₂ - s_σ 0) / α₀
          have heq1 : (s_σ t₁ - s_σ 0) / α₀ = (-(s_σ t₁ - s_σ 0)) / (-α₀) := by rw [neg_div_neg_eq]
          have heq2 : (s_σ t₂ - s_σ 0) / α₀ = (-(s_σ t₂ - s_σ 0)) / (-α₀) := by rw [neg_div_neg_eq]
          rw [heq1, heq2]
          exact div_lt_div_of_pos_right (by linarith) hpos
        · change s_σ t = s_α ((s_σ t - s_σ 0) / α₀)
          have hτ_nn : 0 ≤ (s_σ t - s_σ 0) / α₀ := by
            have hle : s_σ t ≤ s_σ 0 := by
              rcases ht.lt_or_eq with hpos | rfl
              · exact le_of_lt (hanti_σ Set.self_mem_Ici ht hpos)
              · exact le_rfl
            exact div_nonneg_of_nonpos (sub_nonpos.mpr hle) (le_of_lt hα_neg)
          rw [hs_α_eq _ hτ_nn, ← hinit, mul_div_cancel₀ _ hα_neg.ne]
          ring
  · -- (b1) Spine canonPhaseFlow → ChiralRing.directed_lyapunov dissipation identity
    intro m g φ t hφ
    have hdir : ∀ i : ZMod (m + 1),
        HasDerivAt (fun s => φ s i) (ChiralRing.directed 0 (g : ℝ) (φ t) i) t := by
      intro i
      let fi : Fin (m + 1) := i
      have h1 := hφ fi
      rw [(hring_gen m g (φ t) fi).1] at h1
      exact h1
    have hlyap := ChiralRing.directed_lyapunov (n := m + 1) 0 (g : ℝ) φ t hdir
    unfold chiralRingDissipation
    convert hlyap using 1
    ring
  · -- (b2) Non-negative Spine dissipation & tautology across all ring states when n_carved ≤ 1 ∨ I_phi = 0
    intro m g φ T_act I_tot I_phi C_0 n_carved hT hI hIp_nn hIp_le1 hC0 hn_pos
    have hdiss_nn := chiralRingDissipation_nonneg m g φ
    refine ⟨hdiss_nn, fun hcase => ?_⟩
    exact (hledger_taut (chiralRingDissipation m g φ) T_act I_tot I_phi C_0
      hdiss_nn hT hI hIp_nn hIp_le1 hC0).2.2.2 n_carved hn_pos hcase
  · -- (b3) Rigidly rotating twisted state has zero Spine dissipation → multi-floor violation
    intro m g q θ T_act I_phi n_carved hT hIp_pos hn1
    have h0 := chiralRingDissipation_twist_eq_zero m g q θ
    have hlog_pos : 0 < Real.log n_carved := Real.log_pos hn1
    have hprod_pos : 0 < I_phi * Real.log n_carved := mul_pos hIp_pos hlog_pos
    have hval : thermoMargin (chiralRingDissipation m g (ChiralRing.twist (n := m + 1) q θ))
        T_act 0 I_phi 0 n_carved = -(I_phi * Real.log n_carved) := by
      rw [h0]; unfold thermoMargin; simp only [zero_div, zero_add, sub_zero]; ring
    refine ⟨h0, hval, by linarith, fun I_tot => ?_⟩
    rw [h0]
    have hw6 := hledger_w6 T_act I_tot hT
    exact ⟨hw6.1, hw6.2.1⟩
  · -- (b4) Non-rigid pulse state has dissipation ≥ 2*g → positive ledger margin at g ≥ 1
    intro m hm g I_tot
    have hge := chiralRingDissipation_pulse_ge m hm g
    refine ⟨hge, fun hg1 => ?_⟩
    have hw6 := (hledger_w6 1 I_tot (by norm_num)).2.2
    unfold thermoMargin at hw6 ⊢
    linarith

end ChiralSwitchingAndLedgerFalsifiability

/-! ============================================================================
    CONCRETE NON-VACUITY & FALSIFIABILITY WITNESSES (ALL 4 THEOREMS)
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity & sharpness witness for **Theorem 1** (`slam_drift_doorway_aperture_threshold`):
exercises EVERY substantive clause on doorway `[0, 4]` with scar cut radius `r_cut = 1/2`:
- **(a)** bounded-drift scar-smearing union (`y = 1` covered for `ε = 1/2`) AND open-cell
  drift-immunity equivalence on cell `(1, 3)` (`x₀ = 2, h = 1, k = 0`);
- **(b1)/(b2)** sharp threshold `h = 1 ≤ w_eff/2 = 1` and open-window transmission across ALL
  bounded drifts `|δ_L|, |δ_R| ≤ 1/2`;
- **(b3)** coarse-grid blackout at explicit drift `(1/2, -1/2)` and `h = 3/2 > 1` (`g ≡ 0`, `ψ*(inl 1) = 0`);
- **(c)** supercritical two-pass universal pinching at `ε = 3/2`: complete scar coverage of `[0, 4]`
  and `g ≡ 0`, `ψ*(inl 1) = 0` even at `h = 1/1000`;
- **(d)** rigid single-offset width sharpness: `d = 2` gives `rigidDriftedWidth 0 4 (1/2) 2 = 3/2 > 0`
  (NO rigid pinch, even though `2 ≥ 3/2`!), whereas `d = 4 ≥ 7/2` gives `rigidDriftedWidth = -1/2 ≤ 0`
  and universal rigid blackout `g ≡ 0`, `ψ*(inl 1) = 0` even at `h = 1/1000`! -/
example :
    let S_bip : (Fin 2 ⊕ Fin 2) → ℝ := fun u => match u with | Sum.inl 0 => 2 | _ => 0
    -- (a) Scar-smearing union & open-cell drift-immunity iff
    (∃ δ_L : ℝ, |δ_L| ≤ 1 / 2 ∧ |(1 : ℝ) - (0 + δ_L)| ≤ 1 / 2) ∧
    (∀ y : ℝ, (2 : ℝ) + (0 : ℤ) * 1 - 1 / 2 < y → y < (2 : ℝ) + (0 : ℤ) * 1 + 1 / 2 →
      0 < y ∧ y < 4 ∧
      (∀ δ_L : ℝ, |δ_L| ≤ 1 / 2 → ¬ |y - (0 + δ_L)| ≤ 1 / 2) ∧
      (∀ δ_R : ℝ, |δ_R| ≤ 1 / 2 → ¬ |y - (4 + δ_R)| ≤ 1 / 2)) ∧
    -- (b1) Phase-universal cell existence at threshold h = 1 ≤ w_eff/2 = 1
    (∀ x₀ : ℝ, ∃ k : ℤ, cellFitsDoorway (0 + 1 / 2 + 1 / 2) (4 - 1 / 2 - 1 / 2) x₀ 1 k) ∧
    -- (b2) Drift-safe transmission (ε = 1/2, h = 1 ≤ w_eff/2 = 1) across ALL bounded drifts
    (∃ k_off : ℤ, ∀ δ_L δ_R : ℝ, |δ_L| ≤ 1 / 2 → |δ_R| ≤ 1 / 2 →
      let g := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) δ_L)
        (driftedRight 4 (1 / 2) δ_R) (1 / 3) 1 k_off 1
      ∀ ψ_star, screenedLaplacian g 1 (fun _ => 1) ψ_star = S_bip →
        0 < ψ_star (Sum.inl 1) ∧
        ∃ k : Fin 2, 0 < bondFlux g ψ_star (Sum.inl 1) (Sum.inr k)) ∧
    -- (b3) Coarse-grid blackout at explicit drift (1/2, -1/2) & h = 3/2 > 1
    (let g := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) (1 / 2))
       (driftedRight 4 (1 / 2) (-(1 / 2))) ((0 + 4 - (3 / 2 : ℝ)) / 2) (3 / 2) 0 1
     (∀ u v, g u v = 0) ∧
     ∀ ψ_star, screenedLaplacian g 1 (fun _ => 1) ψ_star = S_bip →
       ψ_star (Sum.inl 1) = 0 ∧ ψ_star (Sum.inl 0) = 2) ∧
    -- (c) Supercritical two-pass pinching at ε = 3/2: scar coverage of midpoint y = 2 & blackout at h = 1/1000
    ((∃ δ_L : ℝ, |δ_L| ≤ 3 / 2 ∧ |(2 : ℝ) - (0 + δ_L)| ≤ 1 / 2) ∨
     (∃ δ_R : ℝ, |δ_R| ≤ 3 / 2 ∧ |(2 : ℝ) - (4 + δ_R)| ≤ 1 / 2)) ∧
    (let g := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) (3 / 2))
       (driftedRight 4 (1 / 2) (-(3 / 2))) 2 (1 / 1000) 0 1
     (∀ u v, g u v = 0) ∧
     ∀ ψ_star, screenedLaplacian g 1 (fun _ => 1) ψ_star = S_bip →
       ψ_star (Sum.inl 1) = 0 ∧ ∀ u v, bondFlux g ψ_star u v = 0) ∧
    -- (d) Rigid single-offset sharpness: d = 2 does NOT pinch (width 3/2 > 0), d = 4 DOES pinch (g ≡ 0)
    driftedRight 4 (1 / 2) 2 - driftedLeft 0 (1 / 2) 2 = 3 / 2 ∧
    (let g := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) 4)
       (driftedRight 4 (1 / 2) 4) 2 (1 / 1000) 0 1
     (∀ u v, g u v = 0) ∧
     ∀ ψ_star, screenedLaplacian g 1 (fun _ => 1) ψ_star = S_bip → ψ_star (Sum.inl 1) = 0) := by
  dsimp only
  set S_bip : (Fin 2 ⊕ Fin 2) → ℝ := fun u => match u with | Sum.inl 0 => 2 | _ => 0
  have hS_nn : ∀ u, 0 ≤ S_bip u := fun u => by
    rcases u with r | k
    · fin_cases r <;> simp [S_bip]
    · simp [S_bip]
  obtain ⟨hpa, ⟨hb1, hb2a, hb2b, hb3⟩, hc, hd⟩ := slam_drift_doorway_aperture_threshold
  have hpa_inst := hpa 0 4 (1 / 2) (1 / 2) (by norm_num) (by norm_num)
  have hsmear1 : ∃ δ_L : ℝ, |δ_L| ≤ 1 / 2 ∧ |(1 : ℝ) - (0 + δ_L)| ≤ 1 / 2 :=
    (hpa_inst.1 1).mpr (by norm_num)
  have hopen_cell := (hpa_inst.2.2.2.2.1 2 1 0 (by norm_num)).mpr
    (by unfold cellFitsDoorway; norm_num)
  have hthresh1 : ∀ x₀ : ℝ, ∃ k : ℤ, cellFitsDoorway (0 + 1 / 2 + 1 / 2) (4 - 1 / 2 - 1 / 2) x₀ 1 k :=
    (hb1 0 4 (1 / 2) (1 / 2) 1 (by norm_num) (by norm_num) (by norm_num)).1.mpr
      (by unfold effectiveDoorwayWidth doorwayWidth; norm_num)
  obtain ⟨k_off, hk_win⟩ := hb2b 2 (by omega) 0 4 (1 / 2) (1 / 2) (1 / 3) 1
    (by norm_num) (by norm_num) (by norm_num) (by unfold effectiveDoorwayWidth doorwayWidth; norm_num)
  have hsafe := hb2a 2 0 4 (1 / 2) (1 / 2) (1 / 3) 1 k_off 1 1 (fun _ => 1) S_bip
    (by norm_num) (by norm_num) (by norm_num) hk_win (by norm_num) (by norm_num)
    (fun _ => by norm_num) hS_nn (by simp [S_bip])
  obtain ⟨_, _, hcg0, _, hc_sol⟩ := hb3 2 0 4 (1 / 2) (1 / 2) (3 / 2) 0 1 1 (fun _ => 1) S_bip
    (by norm_num) (by norm_num) (by norm_num) (by unfold effectiveDoorwayWidth doorwayWidth; norm_num)
    (by norm_num) (fun _ => by norm_num) rfl
  obtain ⟨hcov, _, _, _, hsup⟩ :=
    (hc 0 4 (3 / 2) (1 / 2) (by norm_num) (by norm_num)).2 (by unfold doorwayWidth; norm_num)
  obtain ⟨hsg0, _, hs_sol⟩ := hsup 2 2 (1 / 1000) 0 1 1 (fun _ => 1) S_bip
    (by norm_num) (by norm_num) (fun _ => by norm_num) rfl
  have hrig2 : driftedRight 4 (1 / 2) 2 - driftedLeft 0 (1 / 2) 2 = 3 / 2 := by
    rw [(hd 0 4 (1 / 2) 2 (by norm_num)).1]
    unfold rigidDriftedWidth doorwayWidth
    norm_num
  obtain ⟨_, hrig4⟩ := (hd 0 4 (1 / 2) 4 (by norm_num)).2.2.2 (by unfold doorwayWidth; norm_num)
  obtain ⟨hrg0, _, hr_sol⟩ := hrig4 2 2 (1 / 1000) 0 1 1 (fun _ => 1) S_bip
    (by norm_num) (by norm_num) (fun _ => by norm_num) rfl
  refine ⟨hsmear1, hopen_cell, hthresh1, ⟨k_off, fun δ_L δ_R hL hR ψ hsol => ?_⟩,
    ⟨hcg0, fun ψ hsol => ⟨(hc_sol ψ hsol).1, by simpa [S_bip] using (hc_sol ψ hsol).2.1⟩⟩,
    hcov 2 (by norm_num) (by norm_num),
    ⟨hsg0, fun ψ hsol => ⟨(hs_sol ψ hsol).1, (hs_sol ψ hsol).2.2⟩⟩,
    hrig2, ⟨hrg0, fun ψ hsol => (hr_sol ψ hsol).1⟩⟩
  have hres := (hsafe δ_L δ_R hL hR).2 ψ hsol
  obtain ⟨k, _, hflux⟩ := hres.2 rfl
  exact ⟨hres.1, ⟨k, hflux⟩⟩

/-- Non-vacuity & sharpness witness for **Theorem 2** (`spatial_map_transfer_scar_tradeoff_and_frame_reset`):
exercises ALL parts (`a1`, `a2`, `a3`, `b1`, `b2`, `b3`) AND formally certifies the 4-cycle
2-junction bypass counterexample:
- **(a1)** drift-induced false-scar bottleneck dominance on a zero-drift scar-passable doorway `[0, 4]`
  (`r_cut = 1/2, h = 1/2, x₀ = 2, k_off = 0`): drifted `g_pers ≡ 0` loses strictly to `g_scar0`,
  `g_true`, AND `g_wiped`;
- **(a2)** general 3-vertex two-room false-cut dominance (`A = {2}`, proving `g_cut3 ≤ g_open3`,
  `ψ_p 2 = 0 < ψ_w 2`, and positive doorway flux);
- **(a3)** 4-vertex single-junction dead-end pruning dominance (`ψ_wiped4 = ![6/5, 2/5, 1/5, 1/5]` vs
  `ψ_pers4 = ![5/4, 1/2, 1/4, 0]`);
- **(a3) KERNEL-CERTIFIED FALSIFIER (4-cycle 2-junction bypass):** on `0-1-2-3-0` (`B = {3}`),
  Lean verifies EVERY OTHER `(a3)` hypothesis (`S|_B = 0`, agreement on `Bᶜ`, cut on `Bᶜ × B`,
  positive leakage bond `(0, 3)`, `u_goal = 0` reaching junction `0`) AND that `hsingle` fails
  (both `0 ∉ B` and `2 ∉ B` connect positively to `3 ∈ B`), while `ψ_pers4 2 = 1/4 < 4/15 = ψ_cycle4 2`!
- **(b1)/(b2)/(b3)** unreset triangle bounds & kidnapped-robot minimax floor (`5/2 ≤ max e₁ e₂`),
  same-doorway rigid single-teleport blackout (`d = 4 ≥ 7/2`, `g_unreset ≡ 0`) vs chart-reset open
  transmission (`d = 0`), AND multi-pass opposite-sign drift-budget blackout at `d = 2 ≥ 3/2`! -/
example :
    let S_bip : (Fin 2 ⊕ Fin 2) → ℝ := fun u => match u with | Sum.inl 0 => 2 | _ => 0
    let g_open3 : Coupling (Fin 3) := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then 1 else 0
    let g_cut3 : Coupling (Fin 3) := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) then 1 else 0
    let S3 : Fin 3 → ℝ := ![2, 0, 0]
    let g_wiped4 : Coupling (Fin 4) := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
         (i = 1 ∧ j = 3) ∨ (i = 3 ∧ j = 1) then 1 else 0
    let g_pers4 : Coupling (Fin 4) := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then 1 else 0
    let g_cycle4 : Coupling (Fin 4) := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
         (i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2) ∨ (i = 3 ∧ j = 0) ∨ (i = 0 ∧ j = 3) then 1 else 0
    let S4 : Fin 4 → ℝ := ![2, 0, 0, 0]
    let ψ_wiped4 : Fin 4 → ℝ := ![6 / 5, 2 / 5, 1 / 5, 1 / 5]
    let ψ_pers4 : Fin 4 → ℝ := ![5 / 4, 1 / 2, 1 / 4, 0]
    let ψ_cycle4 : Fin 4 → ℝ := ![14 / 15, 2 / 5, 4 / 15, 2 / 5]
    let B3 : Finset (Fin 4) := {(3 : Fin 4)}
    -- (a1) g_scar0, g_true, and Wiped all strictly beat drifted false-scar g_pers on scar-passable doorway [0, 4]
    (let g_p := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) (3 / 2))
       (driftedRight 4 (1 / 2) (-(3 / 2))) 2 (1 / 2) 0 1
     let g_s0 := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) 0)
       (driftedRight 4 (1 / 2) 0) 2 (1 / 2) 0 1
     let g_t := rasterDoorwayCoupling 2 0 4 2 (1 / 2) 0 1
     let g_w := blankDoorwayCoupling 2 1
     ∀ ψ_p ψ_s0 ψ_t ψ_w,
       screenedLaplacian g_p 1 (fun _ => 1) ψ_p = S_bip →
       screenedLaplacian g_s0 1 (fun _ => 1) ψ_s0 = S_bip →
       screenedLaplacian g_t 1 (fun _ => 1) ψ_t = S_bip →
       screenedLaplacian g_w 1 (fun _ => 1) ψ_w = S_bip →
       ψ_p (Sum.inl 1) = 0 ∧ ψ_p (Sum.inl 1) < ψ_s0 (Sum.inl 1) ∧
       ψ_p (Sum.inl 1) < ψ_t (Sum.inl 1) ∧ ψ_p (Sum.inl 1) < ψ_w (Sum.inl 1)) ∧
    -- (a2) General two-room false-cut dominance on Fin 3 (including derived g_cut3 ≤ g_open3)
    ((∀ u v, g_cut3 u v ≤ g_open3 u v) ∧
     ∀ ψ_p ψ_w, screenedLaplacian g_cut3 1 (fun _ => 1) ψ_p = S3 →
       screenedLaplacian g_open3 1 (fun _ => 1) ψ_w = S3 →
       ψ_p 2 = 0 ∧ 0 < ψ_w 2 ∧ 0 < bondFlux g_open3 ψ_w 2 1) ∧
    -- (a3) Single-junction dead-end pruning strictly beats Wiped on corridor {0, 1, 2}
    (screenedLaplacian g_wiped4 1 (fun _ => 1) ψ_wiped4 = S4 ∧
     0 < ψ_wiped4 0 ∧ ψ_wiped4 0 < ψ_pers4 0 ∧
     0 < ψ_wiped4 1 ∧ ψ_wiped4 1 < ψ_pers4 1 ∧
     0 < ψ_wiped4 2 ∧ ψ_wiped4 2 < ψ_pers4 2) ∧
    -- (a3) Kernel-certified falsifier: every non-single-junction hypothesis of (a3) holds on 4-cycle,
    --      hsingle fails (both 0 and 2 attach to B3 = {3}), and pruning strictly lowers ψ at vertex 2!
    ((∀ y ∈ B3, S4 y = 0) ∧
     (∀ x, x ∉ B3 → ∀ y, y ∉ B3 → g_pers4 x y = g_cycle4 x y) ∧
     (∀ x, x ∉ B3 → ∀ y ∈ B3, g_pers4 x y = 0) ∧
     (0 : Fin 4) ∉ B3 ∧ (2 : Fin 4) ∉ B3 ∧
     0 < (g_cycle4 0 3 : ℝ) ∧ 0 < (g_cycle4 2 3 : ℝ) ∧
     screenedLaplacian g_cycle4 1 (fun _ => 1) ψ_cycle4 = S4 ∧
     screenedLaplacian g_pers4 1 (fun _ => 1) ψ_pers4 = S4 ∧
     ψ_pers4 2 < ψ_cycle4 2) ∧
    -- (b1) Unreset triangle bounds & kidnapped-robot minimax floor (respawn 0 vs 5)
    (|(5 : ℝ) - 0| - poseError (4 : ℝ) 5 ≤ poseError (4 : ℝ) 0 ∧
     poseError (4 : ℝ) 0 ≤ |(5 : ℝ) - 0| + poseError (4 : ℝ) 5 ∧
     poseError (5 : ℝ) 0 = 5 ∧ poseError (0 : ℝ) 0 = 0 ∧
     ∀ x_hat_blind : ℝ, (5 / 2 : ℝ) ≤ max (poseError x_hat_blind 5) (poseError x_hat_blind 0)) ∧
    -- (b2) SAME doorway (0, 4, r_cut = 1/2, h = 1, x₀ = 2, k_off = 0): rigid teleport d = 4 blackout vs chart reset d = 0
    (let g_un := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) ((4 : ℝ) - 0))
       (driftedRight 4 (1 / 2) ((4 : ℝ) - 0)) 2 1 0 1
     let g_re := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) 0)
       (driftedRight 4 (1 / 2) 0) 2 1 0 1
     ∀ ψ_un ψ_re, screenedLaplacian g_un 1 (fun _ => 1) ψ_un = S_bip →
       screenedLaplacian g_re 1 (fun _ => 1) ψ_re = S_bip →
       0 = ψ_un (Sum.inl 1) ∧ ψ_un (Sum.inl 1) < ψ_re (Sum.inl 1) ∧
       ∃ k : Fin 2, 0 < bondFlux g_re ψ_re (Sum.inl 1) (Sum.inr k)) ∧
    -- (b3) Multi-pass opposite-sign drift-budget corollary at smaller teleport d = 2 ≥ 3/2
    (let ε2 := poseError (2 : ℝ) 0
     let g_mp := rasterDoorwayCoupling 2 (driftedLeft 0 (1 / 2) ε2)
       (driftedRight 4 (1 / 2) (-ε2)) 2 (1 / 10) 0 1
     (∀ u v, g_mp u v = 0) ∧
     ∀ ψ_star, screenedLaplacian g_mp 1 (fun _ => 1) ψ_star = S_bip → ψ_star (Sum.inl 1) = 0) := by
  dsimp only
  set S_bip : (Fin 2 ⊕ Fin 2) → ℝ := fun u => match u with | Sum.inl 0 => 2 | _ => 0
  set g_open3 : Coupling (Fin 3) := fun i j =>
    if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then 1 else 0
  set g_cut3 : Coupling (Fin 3) := fun i j =>
    if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) then 1 else 0
  set S3 : Fin 3 → ℝ := ![2, 0, 0]
  set g_wiped4 : Coupling (Fin 4) := fun i j =>
    if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
       (i = 1 ∧ j = 3) ∨ (i = 3 ∧ j = 1) then 1 else 0
  set g_pers4 : Coupling (Fin 4) := fun i j =>
    if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then 1 else 0
  set g_cycle4 : Coupling (Fin 4) := fun i j =>
    if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
       (i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2) ∨ (i = 3 ∧ j = 0) ∨ (i = 0 ∧ j = 3) then 1 else 0
  set S4 : Fin 4 → ℝ := ![2, 0, 0, 0]
  set ψ_wiped4 : Fin 4 → ℝ := ![6 / 5, 2 / 5, 1 / 5, 1 / 5]
  set ψ_pers4 : Fin 4 → ℝ := ![5 / 4, 1 / 2, 1 / 4, 0]
  set ψ_cycle4 : Fin 4 → ℝ := ![14 / 15, 2 / 5, 4 / 15, 2 / 5]
  set B3 : Finset (Fin 4) := {(3 : Fin 4)}
  have hSbip_nn : ∀ u, 0 ≤ S_bip u := fun u => by
    rcases u with r | k
    · fin_cases r <;> simp [S_bip]
    · simp [S_bip]
  obtain ⟨⟨ha1_thm, ha2_thm, ha3_thm⟩, ⟨hnb_thm, hkid_thm, hb2_thm, hb3_thm⟩⟩ :=
    spatial_map_transfer_scar_tradeoff_and_frame_reset
  have hpass_a1 : ∃ k : Fin 2, cellFitsDoorway (0 + 1 / 2) (4 - 1 / 2) 2 (1 / 2) (0 + (k : ℤ)) :=
    ⟨0, by unfold cellFitsDoorway; norm_num⟩
  obtain ⟨_, _, _, _, _, _, _, _, _, ha1_all⟩ := ha1_thm 2 0 4 (3 / 2) (1 / 2) 2 (1 / 2) 0 1 1
    (fun _ => 1) S_bip (by norm_num) (by norm_num) (by unfold doorwayWidth; norm_num) (by norm_num)
    hpass_a1 (by norm_num) (by norm_num) (fun _ => by norm_num) hSbip_nn (by simp [S_bip]) rfl
  obtain ⟨ha2_le, _, _, ha2_all⟩ := ha2_thm g_cut3 g_open3
    (fun u v => by fin_cases u <;> fin_cases v <;> simp [g_cut3])
    (fun u v => by fin_cases u <;> fin_cases v <;> simp [g_open3])
    (by norm_num : (0 : ℝ) < 1) (fun _ => 1) S3 (fun _ => by norm_num)
    (fun u => by fin_cases u <;> simp [S3]) ({(2 : Fin 3)} : Finset (Fin 3)) 0 1 2
    (fun u hu v hv => by
      rw [Finset.mem_singleton] at hu hv; subst hu; subst hv; simp [g_cut3, g_open3])
    (fun u hu v hv => by
      fin_cases u <;> fin_cases v <;> simp [g_cut3, g_open3] at hu hv ⊢)
    (fun u hu => by rw [Finset.mem_singleton] at hu; subst hu; simp [S3])
    (fun u hu v hv => by
      rw [Finset.mem_singleton] at hu; subst hu
      fin_cases v <;> simp [g_cut3] at hv ⊢)
    (by simp [S3]) (Relation.ReflTransGen.single (by simp [bondStep, g_open3]))
    (by decide) (Finset.mem_singleton_self _) (by simp [g_open3])
    (fun u hu => by rw [Finset.mem_singleton] at hu; subst hu; exact Relation.ReflTransGen.refl)
  have hsol_w4 : screenedLaplacian g_wiped4 1 (fun _ => 1) ψ_wiped4 = S4 := by
    funext i; fin_cases i <;>
      simp [screenedLaplacian, g_wiped4, ψ_wiped4, S4, Fin.sum_univ_four] <;> norm_num
  have hsol_p4 : screenedLaplacian g_pers4 1 (fun _ => 1) ψ_pers4 = S4 := by
    funext i; fin_cases i <;>
      simp [screenedLaplacian, g_pers4, ψ_pers4, S4, Fin.sum_univ_four] <;> norm_num
  have hsol_c4 : screenedLaplacian g_cycle4 1 (fun _ => 1) ψ_cycle4 = S4 := by
    funext i; fin_cases i <;>
      simp [screenedLaplacian, g_cycle4, ψ_cycle4, S4, Fin.sum_univ_four] <;> norm_num
  have ha3_res := (ha3_thm g_wiped4 g_pers4
    (fun u v => by fin_cases u <;> fin_cases v <;> simp [g_wiped4])
    (fun u v => by fin_cases u <;> fin_cases v <;> simp [g_pers4])
    (by norm_num : (0 : ℝ) < 1) (fun _ => 1) S4 (fun _ => by norm_num)
    (fun u => by fin_cases u <;> simp [S4]) B3 0 1 3
    (fun y hy => by rw [Finset.mem_singleton] at hy; subst hy; simp [S4])
    (fun x hx y hy => by fin_cases x <;> fin_cases y <;> simp [B3, g_pers4, g_wiped4] at hx hy ⊢)
    (fun x hx y hy => by
      rw [Finset.mem_singleton] at hy; subst hy; fin_cases x <;> simp [B3, g_pers4] at hx ⊢)
    (by decide)
    (fun x hx y hy hpos => by
      rw [Finset.mem_singleton] at hy; subst hy; fin_cases x <;> simp [B3, g_wiped4] at hx hpos ⊢)
    (Finset.mem_singleton_self _) (by simp [g_wiped4]) (by decide) (by simp [S4])
    (Relation.ReflTransGen.single (by simp [bondStep, g_pers4]))).2.2 ψ_wiped4 ψ_pers4 hsol_w4 hsol_p4
  have h0_imp := ha3_res.2.2 0 (Relation.ReflTransGen.single (by simp [bondStep, g_pers4]))
  have h1_imp := ha3_res.2.2 1 Relation.ReflTransGen.refl
  have h2_imp := ha3_res.2.2 2 (Relation.ReflTransGen.single (by simp [bondStep, g_pers4]))
  have hnb4 := hnb_thm (5 : ℝ) (0 : ℝ) (4 : ℝ)
  have hnb5 := hnb_thm (5 : ℝ) (0 : ℝ) (5 : ℝ)
  have hb2_res := (hb2_thm 2 0 4 (1 / 2) 4 0 4 2 1 0 1 1 (fun _ => 1) S_bip
    (by norm_num) (by norm_num) (by unfold doorwayWidth poseError; norm_num)
    (by norm_num) (by norm_num) (fun _ => by norm_num) hSbip_nn (by simp [S_bip]) rfl).2.2.2.2
    ⟨0, by unfold cellFitsDoorway; norm_num⟩
  obtain ⟨_, hb3_bl⟩ := hb3_thm 0 4 (1 / 2) 2 0 2 (by norm_num)
    (by unfold doorwayWidth poseError; norm_num)
  obtain ⟨hmp0, _, hmp_sol⟩ := hb3_bl 2 2 (1 / 10) 0 1 1 (fun _ => 1) S_bip
    (by norm_num) (by norm_num) (fun _ => by norm_num) rfl
  refine ⟨fun ψ_p ψ_s0 ψ_t ψ_w hsp hss hst hsw => ?_,
    ⟨ha2_le, fun ψ_p ψ_w hsp hsw => ?_⟩,
    ⟨hsol_w4, h0_imp.2.1, h0_imp.2.2, h1_imp.2.1, h1_imp.2.2, h2_imp.2.1, h2_imp.2.2⟩,
    ⟨fun y hy => by rw [Finset.mem_singleton] at hy; subst hy; simp [S4],
     fun x hx y hy => by fin_cases x <;> fin_cases y <;> simp [B3] at hx hy ⊢,
     fun x hx y hy => by
       rw [Finset.mem_singleton] at hy; subst hy; fin_cases x <;> simp [B3] at hx ⊢,
     by decide, by decide, by simp, by simp,
     hsol_c4, hsol_p4, by simp [ψ_pers4, ψ_cycle4]; norm_num⟩,
    ⟨by simpa [Real.norm_eq_abs] using hnb4.1,
     by simpa [Real.norm_eq_abs] using hnb4.2.1,
     by simpa [Real.norm_eq_abs] using hnb5.2.2.1 (by simp [poseError]),
     hnb5.2.2.2,
     fun x_hat_blind => by
       have hk := (hkid_thm (5 : ℝ) (0 : ℝ) x_hat_blind).1
       simpa [Real.norm_eq_abs] using hk⟩,
    hb2_res.2,
    ⟨hmp0, fun ψ hsol => (hmp_sol ψ hsol).1⟩⟩
  · have h := ha1_all ψ_p ψ_s0 ψ_t ψ_w hsp hss hst hsw
    exact ⟨h.1, h.2.1, h.2.2.1, h.2.2.2.1⟩
  · have h := ha2_all ψ_p ψ_w hsp hsw
    have h2 := h.1 2 (Finset.mem_singleton_self _)
    have huniq_flux := h.2.2.2 fun u hu v hv hgv => by
      rw [Finset.mem_singleton] at hu; subst hu
      fin_cases v
      · simp [g_open3] at hgv
      · exact ⟨rfl, rfl⟩
      · exact absurd (Finset.mem_singleton_self _) hv
    exact ⟨h2.1, h2.2, huniq_flux⟩

/-- Non-vacuity & sharpness witness for **Theorem 3** (`thermo_ledger_nontautology_and_falsifiability`, `.mathematics`):
exercises BOTH tautology boundaries (`n_carved = 1` AND `I_phi = 0` even at `n_carved = 6`),
the sharp interior threshold `n_carved = 3/2 ∈ (1, 2)` (already falsifiable!), AND the constructive
`d428` `n_carved = 6, I_phi = 1` violating (`-Real.log 6 < 0`) vs satisfying (`2 - Real.log 6 > 0`) witnesses. -/
example :
    -- Tautology at n_carved = 1
    (¬ ∃ W I_tot C_0 : ℝ, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧ thermoMargin W 1 I_tot 1 C_0 1 < 0) ∧
    -- Tautology at I_phi = 0 even when n_carved = 6
    (¬ ∃ W I_tot C_0 : ℝ, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧ thermoMargin W 1 I_tot 0 C_0 6 < 0) ∧
    -- Sharp falsifiability already at n_carved = 3/2 ∈ (1, 2)
    (∃ W I_tot C_0 : ℝ, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧ thermoMargin W 1 I_tot (1 / 2) C_0 (3 / 2) < 0) ∧
    -- Constructive d428 n_carved = 6 violating vs satisfying witnesses
    thermoMargin 0 1 10 1 0 6 = -Real.log 6 ∧
    thermoMargin 0 1 10 1 0 6 < 0 ∧
    0 < thermoMargin 2 1 10 1 0 6 := by
  obtain ⟨_, _, hiff, hw6⟩ := thermo_ledger_nontautology_and_falsifiability
  have hn1 : ¬ ∃ W I_tot C_0 : ℝ, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧ thermoMargin W 1 I_tot 1 C_0 1 < 0 := by
    rw [(hiff 1 1 1 (by norm_num) (by norm_num) (by norm_num) (by norm_num)).1]; norm_num
  have hi0 : ¬ ∃ W I_tot C_0 : ℝ, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧ thermoMargin W 1 I_tot 0 C_0 6 < 0 := by
    rw [(hiff 1 0 6 (by norm_num) (by norm_num) (by norm_num) (by norm_num)).1]; norm_num
  have h32 : ∃ W I_tot C_0 : ℝ, 0 ≤ W ∧ 0 ≤ I_tot ∧ 0 ≤ C_0 ∧ thermoMargin W 1 I_tot (1 / 2) C_0 (3 / 2) < 0 :=
    (hiff 1 (1 / 2) (3 / 2) (by norm_num) (by norm_num) (by norm_num) (by norm_num)).1.mpr (by norm_num)
  obtain ⟨heq, hlt, hpos⟩ := hw6 1 10 (by norm_num)
  exact ⟨hn1, hi0, h32, heq, hlt, hpos⟩

/-- Non-vacuity & sharpness witness for **Theorem 4**
(`chiral_ring_bidirectional_switching_and_ledger_falsifiability`, `.rooted`):
exercises EVERY substantive branch:
- **Spine 5-unit `ChiralRing` (`m = 4, g = 1, q = 1`) on `ZMod 10`:** fixed winding `+1` requires
  `9` steps to reach mirror target `9 = 0 - 1`, winding `-1` reaches `9` in `1` step, fair all-target
  upper bound `≤ 5` holds for EVERY target `g : ZMod 10`, genuine mid-walk switching (`k = 2`)
  arrives at `9` at tick `5 < 9`, and `reciprocalRingCoupling` stalls at `0` for all `t`;
- **Fixed-sign discrete & continuous `SLPlane` equivalence (`d428 D5`):** BOTH positive (`σ(t) = 1 + t, α₀ = 2`)
  AND negative (`σ(t) = -(1 + t), α₀ = -2`) branches verified in BOTH discrete (`ZMod 10`) AND continuous
  (`SLPlane`) settings, including tangential reparametrization AND opposite-side unreachability!
- **Spine-rooted `ChiralRing` Lyapunov dissipation identity & ledger:** exercises `(b1)` directly
  on the exact 5-unit travelling wave (`HasDerivAt ringEnergy (-chiralRingDissipation) t`),
  single-floor tautology across all ring states, zero dissipation on `twist 1 0` violating
  `thermoMargin < 0` at `n_carved = 6, I_phi = 1`, and strictly positive dissipation `≥ 2` on
  `chiralPulseState 4` satisfying `0 < thermoMargin` at `g = 1`! -/
example :
    let step_pos := chiralStepSign (chiralRingCirculation 4 1 1 0 0)
    let step_neg := chiralStepSign (chiralRingCirculation 4 1 (-1) 0 0)
    let goal : ZMod 10 := (0 : ZMod 10) - (step_pos : ZMod 10)
    let n0 : SLPlane := unitVec 0
    let p_pos : ℝ → SLPlane := fun t => (1 : ℝ) • n0 + (t + t ^ 2 / 2) • slQuarterTurn n0
    let p_αp : ℝ → SLPlane := fun t => (1 : ℝ) • n0 + (2 * t) • slQuarterTurn n0
    let p_neg : ℝ → SLPlane := fun t => (1 : ℝ) • n0 + (-(t + t ^ 2 / 2)) • slQuarterTurn n0
    let p_αn : ℝ → SLPlane := fun t => (1 : ℝ) • n0 + ((-2) * t) • slQuarterTurn n0
    let φ_wave : ℝ → ZMod 5 → ℝ := fun s => ChiralRing.twist (n := 5) 1 (Real.sin (ChiralRing.lag 5 1) * s)
    -- Spine ChiralRing orientation trap (9 vs 1), all-target ≤ 5, mid-walk switch (k=2 -> step 5), reciprocal stall
    step_pos = 1 ∧ step_neg = -1 ∧
    (∀ t : ℕ, t < 9 → ringWalk 10 0 step_pos t ≠ goal) ∧
    ringWalk 10 0 step_pos 9 = goal ∧
    ringWalk 10 0 step_neg 1 = goal ∧
    (∀ g : ZMod 10, ∃ s : ℤ, (s = 1 ∨ s = -1) ∧ ∃ t : ℕ, t ≤ 5 ∧ ringWalk 10 0 s t = g) ∧
    ringWalkSeq 10 0 (midWalkSwitchSeq step_pos 2) 5 = goal ∧
    (∀ t : ℕ, ringWalk 10 0
      (chiralStepSign (Spine.canonPhaseFlow (reciprocalRingCoupling 4 1) 0 0
        (Spine.unitState (ChiralRing.twist (n := 5) 1 0)) 0)) t = 0) ∧
    -- Discrete fixed-sign equivalence (BOTH positive and negative branches)
    (∀ t : ℕ, ringWalkSeq 10 0 (fun k => chiralStepSign (1 + (k : ℝ))) t
      = ringWalk 10 0 (chiralStepSign 2) t) ∧
    (∀ t : ℕ, ringWalkSeq 10 0 (fun k => chiralStepSign (-(1 + (k : ℝ)))) t
      = ringWalk 10 0 (chiralStepSign (-2)) t) ∧
    -- Continuous SLPlane positive & negative fixed-sign tangential reparametrizations & unreachability
    (∀ t : ℝ, 0 ≤ t →
      inner ℝ (p_pos t) (slQuarterTurn n0)
        = inner ℝ (p_αp ((inner ℝ (p_pos t) (slQuarterTurn n0)) / 2)) (slQuarterTurn n0)) ∧
    (∀ t : ℝ, 0 ≤ t → inner ℝ (p_pos t) (slQuarterTurn n0) ≠ -1) ∧
    (∀ t : ℝ, 0 ≤ t →
      inner ℝ (p_neg t) (slQuarterTurn n0)
        = inner ℝ (p_αn ((inner ℝ (p_neg t) (slQuarterTurn n0)) / (-2))) (slQuarterTurn n0)) ∧
    (∀ t : ℝ, 0 ≤ t → inner ℝ (p_neg t) (slQuarterTurn n0) ≠ 1) ∧
    -- Spine-rooted ChiralRing Lyapunov dissipation derivative identity (b1) + ledger separation (b2-b4)
    HasDerivAt (fun s => ChiralRing.ringEnergy (φ_wave s)) (-(chiralRingDissipation 4 1 (φ_wave 0))) 0 ∧
    0 ≤ thermoMargin (chiralRingDissipation 4 1 (ChiralRing.twist (n := 5) 1 0)) 1 10 1 0 1 ∧
    thermoMargin (chiralRingDissipation 4 1 (ChiralRing.twist (n := 5) 1 0)) 1 10 1 0 6 = -Real.log 6 ∧
    thermoMargin (chiralRingDissipation 4 1 (ChiralRing.twist (n := 5) 1 0)) 1 10 1 0 6 < 0 ∧
    0 < thermoMargin (chiralRingDissipation 4 1 (chiralPulseState 4)) 1 10 1 0 6 := by
  dsimp only
  obtain ⟨⟨ha1, ha2, ⟨ha3a, ha3b⟩⟩, ⟨hb1, hb2, hb3, hb4⟩⟩ :=
    chiral_ring_bidirectional_switching_and_ledger_falsifiability
  obtain ⟨hcirc, _, _, hrec_stall, _, hsin_pos_fn, hswitch_fn⟩ := ha2 4 1 1 0 0
  have hsin_pos : 0 < Real.sin (ChiralRing.lag 5 1) := hsin_pos_fn (by norm_num) (by norm_num)
  have hcirc_pos : 0 < chiralRingCirculation 4 1 1 0 0 := by rw [hcirc]; simpa using hsin_pos
  have hstep_pos : chiralStepSign (chiralRingCirculation 4 1 1 0 0) = 1 :=
    chiralStepSign_pos hcirc_pos
  obtain ⟨hpm, hflip, htrap_fn⟩ := hswitch_fn (by norm_num) (by omega)
  have hstep_neg : chiralStepSign (chiralRingCirculation 4 1 (-1) 0 0) = -1 := by
    rw [hflip, hstep_pos]
  obtain ⟨hno9, hhit9, hhit1⟩ := htrap_fn 10 (by omega) 0
  obtain ⟨_, _, _, hfair10, hmid10⟩ := ha1 10 (by omega) 0
    (chiralStepSign (chiralRingCirculation 4 1 1 0 0)) hpm
  have hdisc_pos := (ha3a 10 0 (fun k => 1 + (k : ℝ)) 2
    (Or.inl ⟨fun k => by positivity, by norm_num⟩)).2
  have hdisc_neg := (ha3a 10 0 (fun k => -(1 + (k : ℝ))) (-2)
    (Or.inr ⟨fun k => by linarith [Nat.cast_nonneg (α := ℝ) k], by norm_num⟩)).2
  set n0 : SLPlane := unitVec 0
  have hn0 : inner ℝ n0 n0 = 1 := by
    rw [PiLp.inner_apply, Fin.sum_univ_two]; simp [n0, unitVec]
  set p_pos : ℝ → SLPlane := fun t => (1 : ℝ) • n0 + (t + t ^ 2 / 2) • slQuarterTurn n0
  set p_αp : ℝ → SLPlane := fun t => (1 : ℝ) • n0 + (2 * t) • slQuarterTurn n0
  set p_neg : ℝ → SLPlane := fun t => (1 : ℝ) • n0 + (-(t + t ^ 2 / 2)) • slQuarterTurn n0
  set p_αn : ℝ → SLPlane := fun t => (1 : ℝ) • n0 + ((-2) * t) • slQuarterTurn n0
  have hp_pos_d : ∀ s : ℝ, 0 ≤ s →
      HasDerivAt p_pos (wallVelocity (fun _ => 0) n0 (1 + s) (inner ℝ (p_pos s - 0) n0)) s := by
    intro s _
    have hd_t : HasDerivAt (fun t : ℝ => t + t ^ 2 / 2) (1 + s) s := by
      have h1 : HasDerivAt (fun t : ℝ => t) 1 s := hasDerivAt_id s
      have h2 : HasDerivAt (fun t : ℝ => t ^ 2 / 2) (2 * s ^ (2 - 1) / 2) s :=
        (hasDerivAt_pow 2 s).div_const 2
      convert h1.add h2 using 1; ring
    have hfull : HasDerivAt p_pos (0 + (1 + s) • slQuarterTurn n0) s :=
      (hasDerivAt_const s ((1 : ℝ) • n0)).add (hd_t.smul_const (slQuarterTurn n0))
    simpa [wallVelocity] using hfull
  have hp_αp_d : ∀ s : ℝ, 0 ≤ s →
      HasDerivAt p_αp (wallVelocity (fun _ => 0) n0 2 (inner ℝ (p_αp s - 0) n0)) s := by
    intro s _
    have hd_t : HasDerivAt (fun t : ℝ => 2 * t) 2 s := by simpa using (hasDerivAt_id s).const_mul (2 : ℝ)
    have hfull : HasDerivAt p_αp (0 + (2 : ℝ) • slQuarterTurn n0) s :=
      (hasDerivAt_const s ((1 : ℝ) • n0)).add (hd_t.smul_const (slQuarterTurn n0))
    simpa [wallVelocity] using hfull
  have hp_neg_d : ∀ s : ℝ, 0 ≤ s →
      HasDerivAt p_neg (wallVelocity (fun _ => 0) n0 (-(1 + s)) (inner ℝ (p_neg s - 0) n0)) s := by
    intro s _
    have hd_t : HasDerivAt (fun t : ℝ => -(t + t ^ 2 / 2)) (-(1 + s)) s := by
      have h1 : HasDerivAt (fun t : ℝ => t) 1 s := hasDerivAt_id s
      have h2 : HasDerivAt (fun t : ℝ => t ^ 2 / 2) (2 * s ^ (2 - 1) / 2) s :=
        (hasDerivAt_pow 2 s).div_const 2
      convert (h1.add h2).neg using 1; ring
    have hfull : HasDerivAt p_neg (0 + (-(1 + s)) • slQuarterTurn n0) s :=
      (hasDerivAt_const s ((1 : ℝ) • n0)).add (hd_t.smul_const (slQuarterTurn n0))
    simpa [wallVelocity] using hfull
  have hp_αn_d : ∀ s : ℝ, 0 ≤ s →
      HasDerivAt p_αn (wallVelocity (fun _ => 0) n0 (-2) (inner ℝ (p_αn s - 0) n0)) s := by
    intro s _
    have hd_t : HasDerivAt (fun t : ℝ => (-2) * t) (-2) s := by
      simpa using (hasDerivAt_id s).const_mul (-2 : ℝ)
    have hfull : HasDerivAt p_αn (0 + (-2 : ℝ) • slQuarterTurn n0) s :=
      (hasDerivAt_const s ((1 : ℝ) • n0)).add (hd_t.smul_const (slQuarterTurn n0))
    simpa [wallVelocity] using hfull
  have horth : inner ℝ n0 (slQuarterTurn n0) = 0 :=
    (whisker_chiral_wall_following_invariance 0 n0 hn0).1.1
  have hs_pos0 : inner ℝ (p_pos 0 - 0) (slQuarterTurn n0) = 0 := by simp [p_pos, horth]
  have hs_αp0 : inner ℝ (p_αp 0 - 0) (slQuarterTurn n0) = 0 := by simp [p_αp, horth]
  have hs_neg0 : inner ℝ (p_neg 0 - 0) (slQuarterTurn n0) = 0 := by simp [p_neg, horth]
  have hs_αn0 : inner ℝ (p_αn 0 - 0) (slQuarterTurn n0) = 0 := by simp [p_αn, horth]
  have hcont_pos := (ha3b 0 n0 hn0 (fun _ => 0) (fun _ => 0) (fun s => 1 + s) 2 p_pos p_αp
    hp_pos_d hp_αp_d).2.1 (fun s hs => by linarith) (by norm_num)
  have hcont_neg := (ha3b 0 n0 hn0 (fun _ => 0) (fun _ => 0) (fun s => -(1 + s)) (-2) p_neg p_αn
    hp_neg_d hp_αn_d).2.2 (fun s hs => by linarith) (by norm_num)
  have hrep_pos := hcont_pos.2.2.2.2 (by dsimp only; rw [hs_pos0, hs_αp0])
  have hunr_pos := hcont_pos.2.2.1 (-1) (by dsimp only; rw [hs_pos0]; norm_num)
  have hrep_neg := hcont_neg.2.2.2.2 (by dsimp only; rw [hs_neg0, hs_αn0])
  have hunr_neg := hcont_neg.2.2.1 1 (by dsimp only; rw [hs_neg0]; norm_num)
  set φ_wave : ℝ → ZMod 5 → ℝ := fun s => ChiralRing.twist (n := 5) 1 (Real.sin (ChiralRing.lag 5 1) * s)
  have hwave_lyap : HasDerivAt (fun s => ChiralRing.ringEnergy (φ_wave s))
      (-(chiralRingDissipation 4 1 (φ_wave 0))) 0 := by
    apply hb1 4 1 φ_wave 0
    intro i
    have hdir := ChiralRing.directed_wave (n := 5) 0 1 1 0 (i : ZMod 5)
    obtain ⟨⟨_, _, _, _, _, _, hring_gen, _⟩, _, _⟩ :=
      whisker_chiral_wall_following_invariance 0 n0 hn0
    rw [(hring_gen 4 1 (φ_wave 0) i).1]
    simpa [φ_wave] using hdir
  have htaut_ring := ((hb2 4 1 (ChiralRing.twist (n := 5) 1 0) 1 10 1 0 1
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)).2
    (Or.inl le_rfl)).2
  have htw_viol := (hb3 4 1 1 0 1 1 6 (by norm_num) (by norm_num) (by norm_num)).2.2.2 10
  have hpulse_sat := (hb4 4 (by omega) 1 10).2 (by norm_num)
  refine ⟨hstep_pos, hstep_neg, hno9, hhit9, hhit1, hfair10, hmid10 2, hrec_stall 10 0,
    hdisc_pos, hdisc_neg,
    fun t ht => ?_, fun t ht => ?_, fun t ht => ?_, fun t ht => ?_,
    hwave_lyap, htaut_ring, htw_viol.1, htw_viol.2, hpulse_sat⟩
  · have h := hrep_pos.2.2 t ht; dsimp only at h; rw [hs_pos0, sub_zero] at h
    simpa [p_pos, p_αp, sub_zero] using h
  · have h := hunr_pos t ht; dsimp only at h; simpa [p_pos, sub_zero] using h
  · have h := hrep_neg.2.2 t ht; dsimp only at h; rw [hs_neg0, sub_zero] at h
    simpa [p_neg, p_αn, sub_zero] using h
  · have h := hunr_neg t ht; dsimp only at h; simpa [p_neg, sub_zero] using h

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_slam_drift_doorway_aperture_threshold : NodeMeta :=
  { decl := ``slam_drift_doorway_aperture_threshold, rung := 0, kind := .proven,
    root := .rooted,
    title := "SLAM DRIFT DOORWAY APERTURE THRESHOLD & UNIVERSAL PINCHING IMPOSSIBILITY (SPATIAL CONDUCTANCE ROOTING): bounded SLAM pose drift |delta| <= eps and scar radius r_cut smear wall scars across [a - r_cut - eps, a + r_cut + eps] and [b - r_cut - eps, b + r_cut + eps], contracting the un-cut doorway to (a + r_cut + eps, b - r_cut - eps) of width w_eff = (b - a) - 2*eps - 2*r_cut; for h > 0, phase-universal un-cut cell existence holds iff h <= w_eff/2, yielding positive psi*(inl 1) and doorway flux across all bounded drifts for any window shift k_off covering a contracted fitting cell (with phase-universal existence of such k_off when h <= w_eff/2 and 1 <= N), while h > w_eff/2 causes g = 0 blackout (psi*(inl 1) = 0, zero flux) at explicit opposite-sign drift (eps, -eps) and adversarial midpoint phase (a + b - h)/2; above two-pass threshold eps >= ((b - a) - 2*r_cut)/2, scars cover [a, b] and (eps, -eps) forces g = 0 and psi*(inl 1) = 0 at every h > 0 and phase x0; for a single rigid offset d, driftedRight - driftedLeft = (b - a) - r_cut - max(|d|, r_cut) (sign-invariant in d), pinching iff (b - a) - r_cut <= max(|d|, r_cut)",
    paper := "DriftRobustNavigationAndSwitching.lean; FiberBundleCurvatureAndScaling.lean; SpatialConductanceNavigation.lean" }

def node_spatial_map_transfer_scar_tradeoff_and_frame_reset : NodeMeta :=
  { decl := ``spatial_map_transfer_scar_tradeoff_and_frame_reset, rung := 0, kind := .proven,
    root := .rooted,
    title := "SPATIAL MAP TRANSFER SCAR TRADE-OFF & RESPAWN FRAME RESET (THEOREM 1 + SPATIAL CONDUCTANCE ROOTING): consuming slam_drift_doorway_aperture_threshold, on a zero-drift scar-passable doorway window under supercritical two-pass drift (eps, -eps) (forcing eps > 0), the persisted false-scar map g_pers = 0 forces psi_pers(inl 1) = 0 and zero flux while zero-drift scarred g_scar0, unscarred g_true, and blank Wiped g_wiped all maintain strictly positive psi(inl 1) > 0 and goalward flux (extended to coupled two-room graphs where agreement inside A and A^c plus cut derives g_pers <= g_wiped); conversely, drift-free pruning of a single-junction source-free dead-end branch B with positive screening kappa > 0 strictly increases 0 < psi_wiped u < psi_pers u along every open corridor site reachable from the junction; across a respawn teleport x_end -> x_start, blind estimators suffer kidnapped-robot minimax floor ||x1 - x2||/2, unreset rigid offset d = x_hat_prev - x_start forces g_unreset = 0 blackout on the same doorway window whenever (b - a) - r_cut <= |x_end - x_start| - e_prev (with multi-pass opposite-sign corollary at ((b - a) - 2*r_cut)/2), whereas chart reset restores d = 0 and positive doorway transmission whenever k_off covers a cell fitting [a + r_cut, b - r_cut]",
    paper := "DriftRobustNavigationAndSwitching.lean; FiberBundleCurvatureAndScaling.lean; SpatialConductanceNavigation.lean" }

def node_thermo_ledger_nontautology_and_falsifiability : NodeMeta :=
  { decl := ``thermo_ledger_nontautology_and_falsifiability, rung := 0, kind := .proven,
    root := .mathematics,
    title := "THERMODYNAMIC LEDGER NON-TAUTOLOGY & SHARP FALSIFIABILITY CHARACTERIZATION: for thermoMargin = W/T_act + I_tot - (I_phi*(I_tot + log n_carved) - C_0), violation thermoMargin < 0 holds iff W/T_act + (1 - I_phi)*I_tot + C_0 < I_phi*log n_carved; over admissible tuples (W >= 0, T_act > 0, I_tot >= 0, 0 <= I_phi <= 1, C_0 >= 0, n_carved > 0), both n_carved <= 1 (including single-floor n_carved = 1) and I_phi = 0 are algebraic non-negativity tautologies (>= C_0 >= 0), and strict violation is realizable iff 0 < I_phi and 1 < n_carved while strict satisfaction is always realizable, witnessed constructively at n_carved = 6, I_phi = 1 by -log 6 < 0 vs 2 - log 6 > 0",
    paper := "DriftRobustNavigationAndSwitching.lean" }

def node_chiral_ring_bidirectional_switching_and_ledger_falsifiability : NodeMeta :=
  { decl := ``chiral_ring_bidirectional_switching_and_ledger_falsifiability, rung := 0, kind := .proven,
    root := .rooted,
    title := "BIDIRECTIONAL CHIRAL RING SWITCHING VS STATIC ORIENTATION TRAP & SPINE DISSIPATION LEDGER (SPINE CHIRAL RING ROOTING): on ZMod N (N >= 3), any fixed unit step suffers a mirror target requiring N - 1 steps while sign reversal hits in 1 step, bidirectional choice hits every target in <= floor(N/2) steps, and mid-walk switching at tick k arrives at the mirror target at tick 2k + 1; welded to Spine.canonPhaseFlow on chiralRingCoupling (for g > 0, non-stall iff not (m+1) | 2q, antisymmetric under exogenous q -> -q, reciprocalRingCoupling stalls at 0); strictly one-signed sigma(t) matches static alpha0 identically on ZMod N and up to strictly monotone time reparametrization of the tangential wall-sweep coordinate on SLPlane straight-wall dynamics; rooting thermoMargin at the exact Spine ChiralRing Lyapunov dissipation rate W = -d/dt(ringEnergy) >= 0 reproduces the n_carved <= 1 or I_phi = 0 tautology (for 0 < n_carved, 0 <= I_phi <= 1) across all ring states while yielding multi-floor violation (-log 6 < 0) on zero-dissipation rigidly rotating twisted states and strict satisfaction (> 0) on non-rigid pulse states at T_act = 1, n_carved = 6, I_phi = 1, C_0 = 0 whenever g >= 1",
    paper := "DriftRobustNavigationAndSwitching.lean; ChiralStrategyAndGaugeComposition.lean; ChiralRing.lean; Spine.lean; StuartLandauReciprocalCLR.lean" }

end Foundation.Rung0.DriftRobustNavigationAndSwitching
