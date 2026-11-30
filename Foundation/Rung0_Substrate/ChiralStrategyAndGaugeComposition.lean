/-
Rung 0 (substrate) — CHIRAL STRATEGY, THERMODYNAMIC HABIT PRUNING, SNR-GATED ARBITRATION,
AND NON-ABELIAN PROCRUSTES / NPD GAUGE COMPOSITION
(Wave 12 formalization backing Stage 7 `d424` and Organ 4 `d425`; bridging
`BudgetRule`, `CLR`, `EmbodiedCoherenceCapital`, `SpatialConductanceNavigation`,
`ChiralRing`, `Spine`, `StuartLandauReciprocalCLR`,
`MotherPrimitive`, `PlatonicProcrustes`, `SemanticManifoldBridge`, `NestedDepth`, and `Capital`).

WHAT THIS MODULE PROVES (6 kernel-checked `NodeMeta` theorems; zero `sorry`, zero custom axioms):

1. **Thermodynamic Habit Pruning & Efficiency Selection (`thermodynamic_habit_pruning_efficiency_selection`, `.rooted` via `Foundation.Rung0.clrDrift`):**
   Two competing pathway/habit banks `C₁ : ℝ → Fin n₁ → ℝ` (shortcut, efficiency `e₁`) and
   `C₂ : ℝ → Fin n₂ → ℝ` (detour, efficiency `e₂`) with learning rate `η`, sharing ONE conserved
   `BudgetRule` sphere (`N₁(s) + N₂(s) = R²`, where `N_b(s) := bankSqCapital (C_b s) = ∑ e, C_b s e ^ 2`)
   under efficiency-weighted reinforcement `g_b(s) e = e_b * C_b s e`:
   - **(a) Equal-reward shorter-path efficiency specialization:** whenever `0 < r`, `0 < cost₁ < cost₂`,
     `e₁ = r / cost₁`, and `e₂ = r / cost₂`, strictly `0 < e₂ ∧ e₂ < e₁` (discharging the efficiency
     order hypotheses of Parts (b) and (c));
   - **(b) Pointwise Spine CLR weld, instantaneous shared-pool Lagrange price, & exact growth/drain:**
     - entrywise Spine CLR weld (unconditional in `e₁, e₂, η`; for any `t` and any bond `x` with `0 < K t x`):
       `0 < Bessel.R0 (K t x)` and setting effective alignment `c_eff x := g t x / Bessel.R0 (K t x)` gives
       `η * BudgetRule.sqDrift (g t) (K t) x = Foundation.Rung0.clrDrift η (1 / BudgetRule.sqPrice (g t) (K t)) (c_eff x) (K t x)`;
     - at any instant `t` with `0 < N₁(t)` and `0 < N₂(t)`:
       - exact norm-weighted price `λ(t) := BudgetRule.sqPrice (g t) (K t) = (e₁ * N₁(t) + e₂ * N₂(t)) / (2 * (N₁(t) + N₂(t)))`,
       - whenever `e₂ < e₁`, strict interior price bracket `e₂ / 2 < λ(t) < e₁ / 2` (and whenever `0 ≤ e₂`,
         `0 < λ(t)` and `0 < 1 / λ(t)`), and whenever `0 < η`, strictly positive exchange rate
         `rate := 2 * η * (e₁ - e₂) * N₁(t) * N₂(t) / (N₁(t) + N₂(t)) > 0`,
       - whenever `(C₁, C₂)` satisfies the coordinate shared-pool ODE at `t`, exact shared-pool derivatives:
         `d/dt (N₁ + N₂) = 0`, `d/dt N₁ = +rate`, `d/dt N₂ = -rate`.
   - **(c) Closed-form global logistic trajectory & exponential detour extinction:**
     Along any trajectory solving the coordinate shared-pool ODE for all `s ≥ 0` (two-sided `HasDerivAt`
     at `s = 0`) with `0 < N₁(s)` and `0 < N₂(s)` for all `s ≥ 0`, letting `R² := N₁(0) + N₂(0)` and
     `ρ₀ := N₂(0) / N₁(0)`:
     - exact global conservation `N₁(t) + N₂(t) = R²` for all `t ≥ 0`,
     - exact log-ratio ODE `HasDerivAt (fun u => Real.log (N₂ u / N₁ u)) (-2 * η * (e₁ - e₂)) s`,
     - exact closed-form ratio `N₂(t) / N₁(t) = ρ₀ * Real.exp (-2 * η * (e₁ - e₂) * t)` and exact
       log-ratio `Real.log (N₂(t) / N₁(t)) = Real.log ρ₀ - 2 * η * (e₁ - e₂) * t`,
     - exact closed-form individual bank squared norms
       `N₂(t) = R² * (ρ₀ * exp(-2 η (e₁ - e₂) t)) / (1 + ρ₀ * exp(-2 η (e₁ - e₂) t))` and
       `N₁(t) = R² / (1 + ρ₀ * exp(-2 η (e₁ - e₂) t))`,
     - whenever `e₂ < e₁` and `0 < η`, asymptotic detour extinction `Tendsto (fun t => N₂ t / N₁ t) atTop (nhds 0)`,
       `Tendsto N₂ atTop (nhds 0)`, and shortcut takeover `Tendsto N₁ atTop (nhds R²)`.

2. **Free-Energy / SNR-Gated Arbitration & Doorway Preservation (`free_energy_snr_arbitration_doorway_preservation`, `.rooted` via `SpatialConductanceNavigation` / `Coupling`):**
   Compares unconditional habit saturation `uncondBlend w_val v_val v_cur = w_val • v_val + (1 - w_val) • v_cur`
   against the convex SNR + novelty-gated arbitration
   `snrGatedDrive w_ψ g_nov v_ψ v_hab v_cur = w_ψ • v_ψ + ((1 - w_ψ) * (1 - g_nov)) • v_hab + ((1 - w_ψ) * g_nov) • v_cur`:
   - **(a) Unconditional habit saturation (`d423` doorway-blindness obstruction):**
     - exact doorway projection `w_val * ⟨v_val, u_door⟩ + (1 - w_val) * ⟨v_cur, u_door⟩`;
     - at saturation `w_val = 1`, `uncondBlend 1 v_val v_cur = v_val` identically (curiosity vanishes) and
       `⟨v_val, u_door⟩ ≤ 0 ⇒ ⟨v_uncond, u_door⟩ ≤ 0`;
     - near saturation (`1 - ε / ⟨v_cur, u_door⟩ ≤ w_val ≤ 1` for any `ε : ℝ`, `⟨v_cur, u_door⟩ > 0`),
       `0 ≤ (1 - w_val) ⟨v_cur, u_door⟩ ≤ ε` (and when `0 ≤ w_val` and `⟨v_val, u_door⟩ ≤ 0`,
       `⟨v_uncond, u_door⟩ ≤ ε`);
     - when habit points strictly away (`⟨v_val, u_door⟩ < 0 < ⟨v_cur, u_door⟩`), exact blindness threshold
       `w_crit = ⟨v_cur, u_door⟩ / (⟨v_cur, u_door⟩ - ⟨v_val, u_door⟩) ∈ (0, 1)` with exact equivalences
       `⟨v_uncond, u_door⟩ ≤ 0 ↔ w_crit ≤ w_val` and `⟨v_uncond, u_door⟩ < 0 ↔ w_crit < w_val`.
   - **(b) Free-energy / SNR-gated arbitration (`d424` fix) with `SpatialConductanceNavigation` rooting:**
     - exact convex partition of unity `w_ψ + (1 - w_ψ)(1 - g_nov) + (1 - w_ψ)g_nov = 1` with all
       three weights in `[0, 1]` whenever `w_ψ, g_nov ∈ [0, 1]`;
     - **(b1) Screened deep corridor & cut-room zero-flux preservation:** `snrGatedDrive 0 0 = v_hab`
       identically (`100%` habit guidance), AND on any symmetric `g : Coupling ι` (`ι : Type`) with cut `A`
       (`∀ u ∈ A, ∀ v ∉ A, g u v = 0`), `0 ≤ D`, `κ > 0`, and `∀ u ∈ A, S u = 0`, the equilibrium
       `ψ*` (`screenedLaplacian g D κ ψ* = S`) satisfies `∀ u ∈ A, ψ* u = 0`,
       `∀ u ∈ A, ∀ v, bondFlux g ψ* u v = 0`, AND for ANY flux-to-weight map `snr : ℝ → ℝ` with
       `snr 0 = 0`, `snrGatedDrive (snr (bondFlux g ψ* u v)) 0 v_ψ v_hab v_cur = v_hab`;
     - **(b2) Direct model-based shortcut dominance (`w_ψ → 1`):** `snrGatedDrive 1 g_nov = v_ψ`,
       triangle-inequality `ℓ²` deviation bound
       `euclidNorm (snrGatedDrive - v_ψ) ≤ (1 - w_ψ) * ((1 - g_nov) * euclidNorm (v_hab - v_ψ) + g_nov * euclidNorm (v_cur - v_ψ))`
       for `w_ψ ≤ 1` and `0 ≤ g_nov ≤ 1`, and positive shortcut alignment
       `0 < ⟨snrGatedDrive, u_short⟩` for every `g_nov ∈ [0, 1]` and `w_ψ ∈ (B / (⟨v_ψ, u_short⟩ + B), 1]`
       whenever `0 < ⟨v_ψ, u_short⟩` and `-⟨v_hab, u_short⟩, -⟨v_cur, u_short⟩ ≤ B` (`0 ≤ B`);
     - **(b3) High-novelty doorway preservation:** for `w_ψ < 1` and `⟨v_hab, u_door⟩ < ⟨v_cur, u_door⟩`,
       exact threshold `g_crit := (-w_ψ ⟨v_ψ, u_door⟩ - (1 - w_ψ) ⟨v_hab, u_door⟩) / ((1 - w_ψ) (⟨v_cur, u_door⟩ - ⟨v_hab, u_door⟩))`
       satisfies `0 < ⟨snrGatedDrive w_ψ g_nov, u_door⟩ ↔ g_crit < g_nov`, `0 ≤ g_crit` whenever
       `0 ≤ w_ψ`, `⟨v_ψ, u_door⟩ ≤ 0`, `⟨v_hab, u_door⟩ ≤ 0`, and `g_crit < 1` whenever
       `0 < w_ψ ⟨v_ψ, u_door⟩ + (1 - w_ψ) ⟨v_cur, u_door⟩`; and for the explicit Hill novelty gate
       `hillGate K_nov I_t = I_t / (I_t + K_nov)` (`K_nov > 0, I_t ≥ 0`), `0 ≤ hillGate < 1`,
       `hillGate K_nov 0 = 0`, and for ANY real `g_crit < 1`,
       `g_crit < hillGate K_nov I_t ↔ K_nov * g_crit / (1 - g_crit) < I_t`.

3. **Whisker Chiral Wall-Following Invariance & Spine `ChiralRing` Bridge (`whisker_chiral_wall_following_invariance`, `.rooted` via `Spine.canonPhaseFlow`, `Coupling`, `slQuarterTurn`):**
   Bridges `ChiralRing` (`directed` vs `reciprocal`) directly to `Spine.canonPhaseFlow` on
   `Fin (m + 1)` (`= ZMod (m + 1)`) at `ω = 0, d = 0` and analyzes 2D straight-wall navigation on `SLPlane`
   with inward unit normal `n` (`inner ℝ n n = 1`), tangent `J n := slQuarterTurn n`, signed wall clearance
   `dist(t) = ⟨p t - p_wall, n⟩`, tangential coordinate `s_tang(t) = ⟨p t - p_wall, slQuarterTurn n⟩`,
   and drive `wallVelocity f_rep n σ dist_val := f_rep dist_val • n + σ • slQuarterTurn n`:
   - **(a) Exact `slQuarterTurn` quarter-turn geometry & Spine ↔ `ChiralRing` circulation bridge:**
     `inner ℝ n (J n) = 0`, `inner ℝ (J n) (J n) = 1`, `J (J n) = -n`, complex `i · z` identification,
     `J (unitVec θ) = unitVec (θ + π/2)`, `-J (unitVec θ) = unitVec (θ - π/2)`;
     for ANY phase field `φ : ZMod (m + 1) → ℝ` on `Fin (m + 1)` (`g : NNReal`),
     `Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0 (Spine.unitState φ) i = ChiralRing.directed 0 g φ i`
     and `Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0 (Spine.unitState φ) i = ChiralRing.reciprocal 0 g φ i`
     (with symmetric `reciprocalRingCoupling`); specializing to uniformly twisted states `twist q θ` yields
     `g * sin (lag (m + 1) q)` (antisymmetric under `q ↦ -q`) vs `0`;
   - **(b) General velocity projections, chirality flip, & zero-chirality stall (`σ = 0`):**
     for arbitrary `f_rep, σ, dist_val`, `⟨wallVelocity f_rep n σ dist_val, J n⟩ = σ` (magnitude `|σ|`, strictly `> 0`
     when `σ ≠ 0`), flipping `σ ↦ -σ` negates tangential velocity while preserving normal velocity identically;
     at `σ = 0`, along any trajectory solving `p'(s) = wallVelocity f_rep n 0 (dist s)` for all `s ≥ 0`
     (two-sided `HasDerivAt` at `s = 0`), `s_tang t = s_tang 0` for all `t ≥ 0` (zero tangential sweep);
   - **(c) Chiral equilibrium orbit under radial restoring force `f_rep(x) = k (dist* - x)` & ring-to-orbit linkage:**
     along any trajectory solving `p'(s) = wallVelocity (fun x => k * (dist* - x)) n σ (dist s)` for all `s ≥ 0`
     (two-sided `HasDerivAt` at `s = 0`):
     - exact normal ODE `HasDerivAt dist (k * (dist* - dist s)) s` and tangential ODE `HasDerivAt s_tang σ s`;
     - exact invariant clearance manifold (`dist 0 = dist* ⇒ ∀ t ≥ 0, dist t = dist*` and `p'(t) = σ • J n`;
       when `n = unitVec θ_n`, `p'(t) = σ • unitVec (θ_n + π/2)`);
     - exact exponential clearance law `dist t - dist* = (dist 0 - dist*) * exp(-k * t)`,
       `|dist t - dist*| = |dist 0 - dist*| * exp(-k * t)`, exact constant tangential sweep
       `s_tang t = s_tang 0 + σ * t`, convergence `0 < k → Tendsto dist atTop (nhds dist*)`, and
       non-collision `0 ≤ k → 0 ≤ dist* → 0 < dist 0 → ∀ t ≥ 0, 0 < dist t`;
     - explicit Spine ring-to-orbit linkage: setting `σ := c_gain * Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0 (Spine.unitState (twist q θ)) i`
       produces strictly positive wall-sweep speed `|c_gain * g * sin(lag (m + 1) q)| > 0` whenever
       `c_gain ≠ 0`, `0 < g`, `sin(lag (m + 1) q) ≠ 0`, whereas driving `σ` by `reciprocalRingCoupling`
       yields `σ = 0` and exact tangential stall `s_tang t = s_tang 0`.

4. **Procrustes Gauge Transport Optimality on `MotherPrimitive` & Non-Commutative Role Separation (`procrustes_gauge_transport_exact_optimality_and_noncommutativity`, `.rooted` via `MotherPrimitive.motherEnergy` & `Coupling`):**
   - **(a) Exact Frobenius–MotherSpine equivalence & SVD global optimality over `O(D)`:**
     For ANY `D, N : ℕ` and context matrices `U, V : Matrix (Fin D) (Fin N) ℝ`, embedding `U, V`
     and any `R : Matrix (Fin D) (Fin D) ℝ` into `Matrix (Fin (D + N)) (Fin (D + N)) ℂ` on the symmetric
     2-site `Coupling (Fin 2)` `procrustesBondCoupling` with connection `procrustesConn R`:
     - for EVERY `R`, `procrustesConn R` is reciprocal (`R_ji = R_ijᴴ`) and
       `motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn R) ![embedRectToComplex V, embedRectToComplex U] = -Matrix.trace (Rᵀ * (V * Uᵀ))`;
     - for EVERY orthogonal `R ∈ O(D)`, `embedOrthToComplex R` is two-sided unitary (`Uᴴ U = 1 ∧ U Uᴴ = 1`) and
       `frobSq (R * U - V) = frobSq U + frobSq V - 2 * Matrix.trace (Rᵀ * (V * Uᵀ)) = frobSq U + frobSq V + 2 * motherEnergy ...`;
     - unconditional existence of real SVD `V * Uᵀ = P * diag(σ) * Qᵀ` (`P, Q ∈ O(D)`, `σ ≥ 0`) such
       that `R* := P * Qᵀ ∈ O(D)` globally maximizes `Matrix.trace (Rᵀ * (V * Uᵀ))` (attaining
       `Matrix.trace (Matrix.diagonal σ) = ∑ k, σ k`), globally minimizes `frobSq (R * U - V)`,
       and globally minimizes `motherEnergy` (attaining `-Matrix.trace (Matrix.diagonal σ) = -(∑ k, σ k)`)
       over ALL `R ∈ O(D)`.
   - **(b) Exact non-commutative `SO(D)` role separation (`D ≥ 3`) vs. abelian multi-token permutation collapse (linked directly to `MotherPrimitive.motherEnergy`):**
     - For EVERY `D ≥ 3`, the EXPLICIT proper orthogonal operators `R_subj := gaugeRot01 D` and
       `R_verb := gaugeRot12 D` (`IsOrthogonal` AND `det = 1`) and unit state `z₀ := Pi.single 0 1`
       (`euclidNorm z₀ = 1`) satisfy `(R_verb * R_subj) *ᵥ z₀ ≠ (R_subj * R_verb) *ᵥ z₀` with exact
       quantitative separation `euclidNorm ((R_verb * R_subj) *ᵥ z₀ - (R_subj * R_verb) *ᵥ z₀) = Real.sqrt 2 > 0`,
       AND on the 1-column context pair `(colVec z₀, colVec ((R_verb * R_subj) *ᵥ z₀))` produce a strictly
       positive `MotherPrimitive.motherEnergy` reversal gap (`-1` for `R_verb * R_subj` vs `0` for `R_subj * R_verb`);
     - For EVERY pairwise-commuting operator family `R : Tok → Matrix (Fin D) (Fin D) ℝ` (`Tok : Type`)
       and ANY token permutation `w₁.Perm w₂`, `relChain R w₁ = relChain R w₂` (zero vector separation AND
       identically zero `MotherPrimitive.motherEnergy` separation across ALL context pairs `U, V`),
       instantiated for all diagonal scaling families and all 2D proper rotations `rot2D θ ∈ SO(2)`
       (with kernel-checked `IsOrthogonal (rot2D θ) ∧ (rot2D θ).det = 1`), and separately for all
       `U(1)` complex phase product families (`List.prod` over `ℂ`).

5. **Recursive NPD Clause Folding & Exact Gauge Associativity (`recursive_npd_clause_folding_exact_gauge_associativity`, `.mathematics` via `SemanticManifoldBridge` & `NestedDepth`):**
   For an orthogonal operator family `R : Tok → Matrix (Fin D) (Fin D) ℝ` (`(R a)ᵀ * R a = 1`),
   concept embedding `z : C → Fin D → ℝ`, step map `step : Tok → C → C`, and center-embedded
   sequence `w = pref ++ clause ++ suff`:
   - **(a) Exact associative super-node collapse (operator-order `relChain` & chronological `relChainL`):**
     `R_super := relChain R clause` is strictly orthogonal (`IsOrthogonal R_super`),
     `relChain R (pref ++ clause ++ suff) = relChain R pref * R_super * relChain R suff` (and
     chronologically `relChainL R (pref ++ clause ++ suff) = relChainL R suff * relChainL R clause * relChainL R pref`),
     preserving the global transported state identically.
   - **(b) Hop-count compression & compressed linear error / retrieval horizon for locked super-node `R_locked ∈ O(D)`:**
     Folding `clause` into a single super-node token (`w_fold := pref.map Sum.inl ++ [Sum.inr ()] ++ suff.map Sum.inl`)
     preserves exact semantic ground truth `applyChain step_fold w_fold c = applyChain step w c`,
     compresses hop length from `pref.length + clause.length + suff.length` to `pref.length + 1 + suff.length`
     (strictly shorter whenever `2 ≤ clause.length`), and whenever `pref` and `suff` have visited
     1-hop errors `≤ ε` (`PathLocalErr`) and `R_locked` achieves clause-level error `≤ ε_super` at
     `c_mid := applyChain step suff c`:
     - folded transport error is `≤ ((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super` (in particular
       `≤ (w_fold.length : ℝ) * ε` when `ε_super ≤ ε`, and strictly `< (w.length : ℝ) * ε` when
       `ε_super ≤ ε`, `0 < ε`, and `2 ≤ clause.length`),
     - and whenever `((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super < δ / 2` under concept
       separation `δ`, folded transport uniquely retrieves `applyChain step w c` with margin
       `≥ δ - 2 * (((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super) > 0` (witnessed in
       `NonVacuityExamples` by a non-degenerate `D = 2` rational-rotation case with non-identity
       `step true = Bool.not`, non-identity `R_locked` with nonzero clause residual `√82/41 ≤ 1/4`,
       where flat transport strictly misclassifies while folded transport strictly retrieves!).
   - **(c) `NestedDepth` (NPD) coherence non-splitting & structural recursion bridge:**
     re-exports `not_splits_of_coherent` on any connected `τ`-coherent graph `(ι, adj_c, w_coh)` (`ι : Type`),
     `npd comp w.length ≤ w.length` whenever `∀ m, comp m ≤ m`, and for any schedule `comp : ℕ → ℕ`
     with `comp w.length = w_fold.length`, `2 ≤ clause.length`, and `1 ≤ pref.length + suff.length`,
     `npd comp w.length = 1 + npd comp w_fold.length` and `1 ≤ npd comp w.length`.

6. **Inference-Time Gauge Energy Relaxation, Lyapunov Descent & Coherence Capital Ascent (`inference_time_gauge_energy_relaxation_lyapunov_ascent`, `.rooted` via `Coupling`, `SpatialConductanceNavigation`, `MotherPrimitive`, `Capital`):**
   Formalizes BOTH the general multi-slot reciprocal gauge-transport network AND its exact single-slot
   (`S = 1, G = 0, R = 1`) specialization:
   - **(a) Multi-slot reciprocal gauge-transport network (`Fin S` slots in `ℝ^D`):**
     - **Exact `D = 1` Screened-Poisson bridge (unconditional in `G, κ, h1, z1`):**
       at `D = 1, R ≡ 1`, `multiGaugeEnergy` equals `SpatialConductanceNavigation.screenedEnergy G 1 κ (fun i => h1 i 0) (fun i => z1 i 0)` identically;
     - **Exact MotherSpine bridge (needs only symmetric `G` and orthogonal `R`):**
       `multiGaugeEnergy G R κ h_ext z = (1 / 2) * ∑ i, (vertexDeg G i + κ i) * dotProduct (z i) (z i) + (1 / 2) * motherEnergy (Spine.Kr G) (fun i j => (R i j).map Complex.ofReal) (fun i => slotColMatrix (z i)) - ∑ i, dotProduct (h_ext i) (z i)`;
     - For symmetric `G : Coupling (Fin S)`, reciprocal orthogonal connections `R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ`
       (`IsOrthogonal (R i j)` and `R j i = (R i j)ᵀ`), positive confinement `κ : Fin S → ℝ` (`0 < κ i ≤ κ_max`),
       degree cap `vertexDeg G i ≤ d_max`, external context drive `h_ext : Fin S → Fin D → ℝ`,
       fixed richness `ρ > 0`, and reference `E_ref`:
       - **Strict convexity & unique equilibrium:** `multiGaugeLaplacian G R κ` has strictly positive-definite
         quadratic form `0 < ∑ i, ⟨δ i, (L δ) i⟩` for `δ ≠ 0`, unique equilibrium `∃! z*, L z* = h_ext`,
         exact deficit `E(z) - E(z*) = (1 / 2) ∑ i, ⟨z i - z* i, (L (z - z*)) i⟩`, strict global minimality,
         and global capital ceiling `C(z) ≤ C(z*)` for every `z`;
       - **Gauge Gershgorin bound, discrete Euler Lyapunov descent, & Coherence Capital ascent:**
         `∑ i, ⟨δ i, (L δ) i⟩ ≤ (2 * d_max + κ_max) * ∑ i, dotProduct (δ i) (δ i)`;
         for every `dt : ℝ` and `z_next := multiGaugeEulerStep G R κ h_ext dt z`:
         `ΔC = ρ * (E(z) - E(z_next)) ≥ ρ * dt * (1 - (dt / 2) * (2 * d_max + κ_max)) * ∑ i, dotProduct (∇E z i) (∇E z i)`,
         yielding `E(z_next) ≤ E(z)` and `ΔC ≥ 0` under `0 ≤ dt` and `dt * (2 * d_max + κ_max) ≤ 2`
         (strict `<` / `>` when `0 < dt`, `dt * (2 * d_max + κ_max) < 2`, and `∇E z ≠ 0`).
   - **(b) Single-slot closed-form context-anchor equilibrium (`E_gauge(z) = (1/2) κ ‖z‖² - ∑_j w_j ⟨z, R_j z_j⟩`):**
     - **Exact specialization identity (unconditional in `κ, w, R, z_anc, z`):**
       `singleSlotGaugeEnergy κ w R z_anc z = multiGaugeEnergy (fun _ _ : Fin 1 => 0) (fun _ _ => 1) (fun _ => κ) (fun _ => ∑ j, w j • (R j *ᵥ z_anc j)) (fun _ => z)`;
     - For `κ > 0`, `ρ > 0`, arbitrary anchor matrices `R j`, weights `w j`, anchors `z_anc j`, and
       `h_anchor := ∑ j, w j • (R j *ᵥ z_anc j)`:
       - unique closed-form equilibrium `z* := (1 / κ) • h_anchor` obeying the anchor-isometry norm bound
         `euclidNorm z* ≤ (1 / κ) * ∑ j, |w j| * euclidNorm (z_anc j)` whenever `∀ j, IsOrthogonal (R j)`,
         exact quadratic identity `E_gauge(z) - E_gauge(z*) = (κ / 2) * dotProduct (z - z*) (z - z*)` (`> 0` for `z ≠ z*`),
         and global capital ceiling `C(z) ≤ C(z*)` for every `z`;
       - exact 1-step Euler contraction `z_next - z* = (1 - dt * κ) • (z - z*)` and exact energy drop
         `E_gauge(z) - E_gauge(z_next) = dt * (1 - dt * κ / 2) * dotProduct (∇E z) (∇E z)`;
       - under CFL `0 < dt < 2 / κ`: `E_gauge(z_next) ≤ E_gauge(z)` (strict `<` when `∇E z ≠ 0`) and
         exact Coherence Capital ascent `ΔC = ρ * (E_gauge(z) - E_gauge(z_next)) ≥ 0` (strict `> 0`
         when `∇E z ≠ 0`).

SCOPE (honest; do not round up):
- **Theorem 1 ODE & CLR scope:** `"thermodynamic"` is an architectural label (no temperature or
  entropy functional is formalized). Part (c) assumes differentiable trajectories `(C₁, C₂)` solving
  the shared-pool ODE for all `s ≥ 0` (using two-sided `HasDerivAt`, including at `s = 0`) with
  strictly positive bank squared norms `0 < N₁(s), N₂(s)` for all `s ≥ 0` (positivity propagation
  from `s = 0` along the coordinate ODE with time-varying price `λ(s)` is standard but not re-proved
  here; existence of a concrete global smooth solution is witnessed explicitly in `NonVacuityExamples`).
  The Spine CLR weld in Part (b) is the `BudgetRule` reparametrization `c_eff x := g t x / Bessel.R0 (K t x)`
  and holds entrywise for any real gain `g` whenever `0 < K t x`; since `0 < Bessel.R0 k < k / 2` for
  `k > 0` (upper bound not re-proved here), `|c_eff x| = |e_b| * (K t x / Bessel.R0 (K t x)) > 2 * |e_b|`
  whenever `K t x > 0` and `e_b ≠ 0`, so a cosine-bounded alignment `|c_eff x| ≤ 1` requires `|e_b| < 1 / 2`
  (in particular, the concrete witness below uses `e₁ = 2, e₂ = 1`, where `c_eff > 2`). Note also
  that `bankSqCapital` is the squared coupling norm, distinct from `Foundation.Rung0.capital`.
- **Theorem 2 abstract vector-blending scope:** `"free-energy"` and `"SNR"` are architectural labels;
  no free-energy functional or empirical signal-to-noise ratio formula is formalized. Vectors
  `v_ψ, v_hab, v_cur, u_door` are arbitrary in `Fin d → ℝ`, and `w_ψ, g_nov` are free reals (with the
  Hill gate `I_t / (I_t + K_nov)` as an explicit exemplar). The `SpatialConductanceNavigation` rooting
  in Part (b1) quantifies over universe-0 finite graphs `{ι : Type}` and certifies exact vanishing of
  `ψ*` and `bondFlux` on any zero-source cut component `A`, yielding `snrGatedDrive (snr (bondFlux g ψ* u v)) 0 = v_hab`
  for any flux-to-weight map `snr : ℝ → ℝ` satisfying `snr 0 = 0` (note `g_nov` is pinned to `0` and
  `v_ψ` is an independent vector, not derived as a discrete gradient of `ψ*`).
- **Theorem 3 straight-wall kinematics & `ChiralRing` bridge scope:** models a flat straight wall
  with constant inward unit normal `n` and linear radial restoring force `k(dist* - dist)` (no curved walls,
  corners, sensor noise, or whisker raycasting), using two-sided `HasDerivAt` at `s = 0` for trajectories
  on `[0, ∞)`. The `ChiralRing` ↔ `Spine.canonPhaseFlow` bridge holds at unit oscillator amplitudes
  (`Spine.unitState`), zero natural frequencies (`ω = 0`), and zero phase-lag offset (`d = 0`) on
  `Fin (m + 1)` with uniform directed or reciprocal coupling `g : NNReal`; linearly scaling the ring
  circulation into body tangent speed `σ = c_gain * Ω` is a modeling choice.
- **Theorem 4 Procrustes & non-commutativity scope:** Part (a)'s `IsOrthogonal R` covers all of `O(D)`
  (including improper reflections `det = -1`), matching `PlatonicProcrustes`. The `MotherPrimitive`
  identification uses rectangular padding `embedRectToComplex` into `Matrix (Fin (D + N)) (Fin (D + N)) ℂ`
  with two-sided unitary `embedOrthToComplex R` on the symmetric 2-site `Coupling (Fin 2)` bond; neither SVD
  nor the Procrustes minimizer `R*` is unique in general. Part (b1) exhibits an explicit `SO(D)` pair
  (`IsOrthogonal` AND `det = 1`) for every `D ≥ 3` (`3 ≤ D` is sharp for `SO(D)`, whereas `O(2)` is
  already non-abelian via reflections) and proves a strictly positive `+1` `MotherPrimitive.motherEnergy`
  reversal gap on the 1-column pair `(colVec z₀, colVec ((R_verb * R_subj) *ᵥ z₀))`; Part (b2)
  quantifies over universe-0 token alphabets `{Tok : Type}` and proves exact zero `MotherPrimitive.motherEnergy`
  permutation difference for every pairwise-commuting family (with a separate `List.prod` identity for
  `U(1)` phases over `ℂ`); empirical linguistic role accuracy is outside kernel scope.
- **Theorem 5 `.mathematics` scope & locked super-node premise:** carries `root := .mathematics`
  (matching `SemanticManifoldBridge` and `NestedDepth`, since neither `relChain` nor `npd` references
  a `spineRootedObjects` constant). This is a single-level clause fold (not iterated multi-level
  recursion). Exact associativity holds for the raw product `R_super = relChain R clause` (whose own
  error bound from 1-hop errors `≤ ε` is still `clause.length * ε`); hop-count / linear-error horizon
  compression to `((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super` requires the explicit premise
  that the collapsed super-node operator `R_locked` achieves clause-level error `≤ ε_super`. In Part (c),
  (c1) re-exports `not_splits_of_coherent` on an abstract graph `(ι, adj_c, w_coh)` (`ι : Type`,
  universe 0) not constructed from `clause`, and (c2) assumes an external schedule `comp : ℕ → ℕ`
  satisfying `comp w.length = w_fold.length`.
- **Theorem 6 fixed-connection relaxation & constant-`ρ` scope:** connections `R i j`, weights
  `G : Coupling (Fin S)`, screening `κ`, anchors `(w, R, z_anc)`, and richness `ρ > 0` are fixed during
  inference-time relaxation; `multiGaugeCapital` and `singleSlotGaugeCapital` are exact linear lifts
  `capital (E_ref - E(z)) ρ` of quadratic energy descent (matching `EmbodiedCoherenceCapital` Theorem 1).
  In Part (b), `IsOrthogonal (R j)` is required ONLY for the anchor-isometry norm bound on `z*`; all
  other Part (b) conclusions (specialization identity, uniqueness, quadratic deficit, contraction,
  CFL descent/ascent) hold for arbitrary anchor matrices `R j`. Continuous-time dynamics, nonlinear
  activations, and online learning of `R_j` are outside scope.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.BudgetRule
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.ChiralRing
import Foundation.Rung0_Substrate.StuartLandauReciprocalCLR
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.NestedDepth
import Foundation.Rung0_Substrate.SpatialConductanceNavigation
import Foundation.Rung0_Substrate.EmbodiedCoherenceCapital

namespace Foundation.Rung0.ChiralStrategyAndGaugeComposition

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.BudgetRule
open Foundation.Rung0.EmbodiedCoherenceCapital
open Foundation.Rung0.SpatialConductanceNavigation
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open scoped BigOperators Matrix RealInnerProductSpace

/-! ============================================================================
    SHARED CALCULUS HELPER (MEAN VALUE THEOREM ON `[0, t]`)
    ============================================================================ -/

private lemma eq_of_hasDerivAt_zero_on_Ici {f : ℝ → ℝ}
    (hf : ∀ s : ℝ, 0 ≤ s → HasDerivAt f 0 s) {t : ℝ} (ht : 0 ≤ t) :
    f t = f 0 := by
  rcases eq_or_lt_of_le ht with rfl | hpos
  · rfl
  · have hcont : ContinuousOn f (Set.Icc 0 t) :=
      fun s hs => (hf s hs.1).continuousAt.continuousWithinAt
    have hdiff : ∀ s ∈ Set.Ioo 0 t, HasDerivAt f 0 s :=
      fun s hs => hf s (le_of_lt hs.1)
    obtain ⟨c, _, hc⟩ := exists_hasDerivAt_eq_slope f (fun _ => 0) hpos hcont hdiff
    have ht_ne : t - 0 ≠ 0 := by linarith
    have hzero : f t - f 0 = 0 := by
      have h1 := (div_eq_iff ht_ne).mp hc.symm
      linarith
    linarith

/-! ============================================================================
    SECTION 1 — THERMODYNAMIC HABIT PRUNING & EFFICIENCY SELECTION
    ============================================================================ -/

section ThermodynamicHabitPruning

/-- Combined two-bank efficiency-weighted gain `Sum.elim (e₁ • C₁) (e₂ • C₂)`. -/
def efficiencyBankGain {n₁ n₂ : ℕ} (e₁ e₂ : ℝ) (C₁ : Fin n₁ → ℝ) (C₂ : Fin n₂ → ℝ) :
    Fin n₁ ⊕ Fin n₂ → ℝ :=
  Sum.elim (fun e => e₁ * C₁ e) (fun e => e₂ * C₂ e)

private lemma bankSqCapital_sum_elim_local {n₁ n₂ : ℕ} (v₁ : Fin n₁ → ℝ) (v₂ : Fin n₂ → ℝ) :
    ∑ x : Fin n₁ ⊕ Fin n₂, Sum.elim v₁ v₂ x ^ 2 = bankSqCapital v₁ + bankSqCapital v₂ := by
  rw [Fintype.sum_sum_type]
  simp [bankSqCapital]

private lemma efficiency_inner_sum {n₁ n₂ : ℕ} (e₁ e₂ : ℝ) (v₁ : Fin n₁ → ℝ) (v₂ : Fin n₂ → ℝ) :
    ∑ x : Fin n₁ ⊕ Fin n₂, efficiencyBankGain e₁ e₂ v₁ v₂ x * Sum.elim v₁ v₂ x
      = e₁ * bankSqCapital v₁ + e₂ * bankSqCapital v₂ := by
  rw [Fintype.sum_sum_type]
  simp only [efficiencyBankGain, Sum.elim_inl, Sum.elim_inr]
  have h1 : ∑ e : Fin n₁, e₁ * v₁ e * v₁ e = e₁ * bankSqCapital v₁ := by
    unfold bankSqCapital
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun e _ => by ring
  have h2 : ∑ e : Fin n₂, e₂ * v₂ e * v₂ e = e₂ * bankSqCapital v₂ := by
    unfold bankSqCapital
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun e _ => by ring
  rw [h1, h2]

private lemma efficiency_sqPrice_eq {n₁ n₂ : ℕ} (e₁ e₂ : ℝ) (v₁ : Fin n₁ → ℝ) (v₂ : Fin n₂ → ℝ) :
    BudgetRule.sqPrice (efficiencyBankGain e₁ e₂ v₁ v₂) (Sum.elim v₁ v₂)
      = (e₁ * bankSqCapital v₁ + e₂ * bankSqCapital v₂) /
        (2 * (bankSqCapital v₁ + bankSqCapital v₂)) := by
  unfold BudgetRule.sqPrice
  rw [efficiency_inner_sum, bankSqCapital_sum_elim_local]

private lemma bankSqCapital_hasDerivAt_of_efficiency_ode {n₁ n₂ : ℕ}
    (C₁ : ℝ → Fin n₁ → ℝ) (C₂ : ℝ → Fin n₂ → ℝ) (e₁ e₂ η t : ℝ)
    (hC₁ : 0 < bankSqCapital (C₁ t)) (hC₂ : 0 < bankSqCapital (C₂ t))
    (hd₁ : ∀ e : Fin n₁, HasDerivAt (fun s => C₁ s e)
      (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
        (Sum.elim (C₁ t) (C₂ t)) (Sum.inl e)) t)
    (hd₂ : ∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e)
      (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
        (Sum.elim (C₁ t) (C₂ t)) (Sum.inr e)) t) :
    let N₁ := bankSqCapital (C₁ t)
    let N₂ := bankSqCapital (C₂ t)
    let rate := 2 * η * (e₁ - e₂) * N₁ * N₂ / (N₁ + N₂)
    HasDerivAt (fun s => bankSqCapital (C₁ s) + bankSqCapital (C₂ s)) 0 t ∧
    HasDerivAt (fun s => bankSqCapital (C₁ s)) rate t ∧
    HasDerivAt (fun s => bankSqCapital (C₂ s)) (-rate) t := by
  dsimp only
  set N₁ := bankSqCapital (C₁ t)
  set N₂ := bankSqCapital (C₂ t)
  have htot_pos : 0 < N₁ + N₂ := add_pos hC₁ hC₂
  have hprice := efficiency_sqPrice_eq e₁ e₂ (C₁ t) (C₂ t)
  have hd₁_sq : ∀ e : Fin n₁, HasDerivAt (fun s => C₁ s e ^ 2)
      (2 * C₁ t e * (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
        (Sum.elim (C₁ t) (C₂ t)) (Sum.inl e))) t := by
    intro e
    have h := (hd₁ e).mul (hd₁ e)
    convert h using 1
    · funext s; simp [pow_two]
    · ring
  have hd₂_sq : ∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e ^ 2)
      (2 * C₂ t e * (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
        (Sum.elim (C₁ t) (C₂ t)) (Sum.inr e))) t := by
    intro e
    have h := (hd₂ e).mul (hd₂ e)
    convert h using 1
    · funext s; simp [pow_two]
    · ring
  have hd₁_sum : HasDerivAt (fun s => bankSqCapital (C₁ s))
      (∑ e : Fin n₁, 2 * C₁ t e * (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
        (Sum.elim (C₁ t) (C₂ t)) (Sum.inl e))) t := by
    have h := HasDerivAt.sum (u := Finset.univ) (fun e _ => hd₁_sq e)
    convert h using 1
    funext s; simp [bankSqCapital]
  have hd₂_sum : HasDerivAt (fun s => bankSqCapital (C₂ s))
      (∑ e : Fin n₂, 2 * C₂ t e * (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
        (Sum.elim (C₁ t) (C₂ t)) (Sum.inr e))) t := by
    have h := HasDerivAt.sum (u := Finset.univ) (fun e _ => hd₂_sq e)
    convert h using 1
    funext s; simp [bankSqCapital]
  have hd₁_val : (∑ e : Fin n₁, 2 * C₁ t e *
        (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
          (Sum.elim (C₁ t) (C₂ t)) (Sum.inl e)))
      = 2 * η * (e₁ - e₂) * N₁ * N₂ / (N₁ + N₂) := by
    have hterm : ∀ e : Fin n₁,
        2 * C₁ t e * (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
          (Sum.elim (C₁ t) (C₂ t)) (Sum.inl e))
        = (2 * η * (e₁ - 2 * BudgetRule.sqPrice (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
            (Sum.elim (C₁ t) (C₂ t)))) * C₁ t e ^ 2 := by
      intro e
      unfold BudgetRule.sqDrift efficiencyBankGain
      simp only [Sum.elim_inl]
      ring
    rw [Finset.sum_congr rfl fun e _ => hterm e, ← Finset.mul_sum]
    change (2 * η * (e₁ - 2 * BudgetRule.sqPrice (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
      (Sum.elim (C₁ t) (C₂ t)))) * N₁ = _
    rw [hprice]
    dsimp only [N₁, N₂] at htot_pos ⊢
    field_simp [htot_pos.ne']
    ring
  have hd₂_val : (∑ e : Fin n₂, 2 * C₂ t e *
        (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
          (Sum.elim (C₁ t) (C₂ t)) (Sum.inr e)))
      = -(2 * η * (e₁ - e₂) * N₁ * N₂ / (N₁ + N₂)) := by
    have hterm : ∀ e : Fin n₂,
        2 * C₂ t e * (η * BudgetRule.sqDrift (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
          (Sum.elim (C₁ t) (C₂ t)) (Sum.inr e))
        = (2 * η * (e₂ - 2 * BudgetRule.sqPrice (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
            (Sum.elim (C₁ t) (C₂ t)))) * C₂ t e ^ 2 := by
      intro e
      unfold BudgetRule.sqDrift efficiencyBankGain
      simp only [Sum.elim_inr]
      ring
    rw [Finset.sum_congr rfl fun e _ => hterm e, ← Finset.mul_sum]
    change (2 * η * (e₂ - 2 * BudgetRule.sqPrice (efficiencyBankGain e₁ e₂ (C₁ t) (C₂ t))
      (Sum.elim (C₁ t) (C₂ t)))) * N₂ = _
    rw [hprice]
    dsimp only [N₁, N₂] at htot_pos ⊢
    field_simp [htot_pos.ne']
    ring
  have h1 := hd₁_sum.congr_deriv hd₁_val
  have h2 := hd₂_sum.congr_deriv hd₂_val
  have hsum : HasDerivAt (fun s => bankSqCapital (C₁ s) + bankSqCapital (C₂ s)) 0 t := by
    have h := h1.add h2
    convert h using 1
    ring
  exact ⟨hsum, h1, h2⟩

/-- **THEOREM 1 (THERMODYNAMIC HABIT PRUNING & EFFICIENCY SELECTION).**
For two competing pathway/habit banks `C₁ : ℝ → Fin n₁ → ℝ` (shortcut, efficiency `e₁`) and
`C₂ : ℝ → Fin n₂ → ℝ` (detour, efficiency `e₂`) with learning rate `η`, coupled on a single shared
`BudgetRule` sphere under efficiency-weighted reinforcement `g(s) := efficiencyBankGain e₁ e₂ (C₁ s) (C₂ s)`:
1. **(a) Equal-reward shorter-path efficiency specialization:** whenever `0 < r`, `0 < cost₁ < cost₂`,
   `e₁ = r / cost₁`, and `e₂ = r / cost₂`, strictly `0 < e₂ ∧ e₂ < e₁` (discharging the efficiency
   order hypotheses of Parts (b) and (c));
2. **(b) Pointwise Spine CLR weld, instantaneous shared-pool Lagrange price, & exact growth/drain:**
   - entrywise Spine CLR weld (unconditional in `e₁, e₂, η`): for every `t` and every bond `x` with
     `0 < K t x`, `0 < Bessel.R0 (K t x)` and
     `η * sqDrift (g t) (K t) x = clrDrift η (1 / sqPrice (g t) (K t)) (g t x / Bessel.R0 (K t x)) (K t x)`;
   - at any `t` with `0 < N₁(t)` and `0 < N₂(t)`:
     - exact norm-weighted price `λ(t) = (e₁ N₁(t) + e₂ N₂(t)) / (2 (N₁(t) + N₂(t)))`;
     - whenever `e₂ < e₁`: strict bracket `e₂ / 2 < λ(t) < e₁ / 2` (and whenever `0 ≤ e₂`,
       `0 < λ(t)` and `0 < 1 / λ(t)`), and whenever `0 < η`, strictly positive exchange rate
       `rate := 2 η (e₁ - e₂) N₁(t) N₂(t) / (N₁(t) + N₂(t)) > 0`;
     - whenever `(C₁, C₂)` satisfies the coordinate shared-pool ODE at `t`, exact instantaneous
       derivatives: `d/dt (N₁ + N₂) = 0`, `d/dt N₁ = +rate`, `d/dt N₂ = -rate`;
3. **(c) Closed-form global logistic trajectory & exponential detour extinction:** whenever the
   coordinate shared-pool ODE holds for all `s ≥ 0` (two-sided `HasDerivAt` at `s = 0`) with
   `0 < N₁(s)` and `0 < N₂(s)`:
   - exact global conservation `N₁(t) + N₂(t) = N₁(0) + N₂(0)` (`t ≥ 0`);
   - exact log-ratio ODE `d/ds log(N₂ s / N₁ s) = -2 η (e₁ - e₂)`;
   - exact closed forms `N₂(t) / N₁(t) = (N₂(0) / N₁(0)) * exp(-2 η (e₁ - e₂) t)`,
     `log(N₂(t) / N₁(t)) = log(N₂(0) / N₁(0)) - 2 η (e₁ - e₂) t`,
     `N₂(t) = R² * ρ(t) / (1 + ρ(t))`, and `N₁(t) = R² / (1 + ρ(t))`;
   - whenever `e₂ < e₁` and `0 < η`: asymptotic detour extinction `N₂(t) / N₁(t) → 0`,
     `N₂(t) → 0`, and shortcut takeover `N₁(t) → N₁(0) + N₂(0)` as `t → ∞`. -/
theorem thermodynamic_habit_pruning_efficiency_selection {n₁ n₂ : ℕ}
    (C₁ : ℝ → Fin n₁ → ℝ) (C₂ : ℝ → Fin n₂ → ℝ) (e₁ e₂ η : ℝ) :
    let K : ℝ → Fin n₁ ⊕ Fin n₂ → ℝ := fun s => Sum.elim (C₁ s) (C₂ s)
    let g : ℝ → Fin n₁ ⊕ Fin n₂ → ℝ := fun s => efficiencyBankGain e₁ e₂ (C₁ s) (C₂ s)
    let N₁ : ℝ → ℝ := fun s => bankSqCapital (C₁ s)
    let N₂ : ℝ → ℝ := fun s => bankSqCapital (C₂ s)
    -- (a) Equal-reward shorter-path efficiency specialization discharging e₂ < e₁ and 0 < e₂
    (∀ r cost₁ cost₂ : ℝ, 0 < r → 0 < cost₁ → cost₁ < cost₂ →
      e₁ = r / cost₁ → e₂ = r / cost₂ → 0 < e₂ ∧ e₂ < e₁) ∧
    -- (b) Entrywise Spine CLR weld + instantaneous price bracket & growth/drain rates
    ((∀ (t : ℝ) (x : Fin n₁ ⊕ Fin n₂), 0 < K t x →
        0 < Bessel.R0 (K t x) ∧
        η * BudgetRule.sqDrift (g t) (K t) x
          = Foundation.Rung0.clrDrift η (1 / BudgetRule.sqPrice (g t) (K t))
              (g t x / Bessel.R0 (K t x)) (K t x)) ∧
     (∀ t : ℝ, 0 < N₁ t → 0 < N₂ t →
      let lam := BudgetRule.sqPrice (g t) (K t)
      let rate := 2 * η * (e₁ - e₂) * N₁ t * N₂ t / (N₁ t + N₂ t)
      lam = (e₁ * N₁ t + e₂ * N₂ t) / (2 * (N₁ t + N₂ t)) ∧
      (e₂ < e₁ →
        e₂ / 2 < lam ∧ lam < e₁ / 2 ∧
        (0 ≤ e₂ → 0 < lam ∧ 0 < 1 / lam) ∧
        (0 < η → 0 < rate)) ∧
      ((∀ e : Fin n₁, HasDerivAt (fun s => C₁ s e) (η * BudgetRule.sqDrift (g t) (K t) (Sum.inl e)) t) →
       (∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e) (η * BudgetRule.sqDrift (g t) (K t) (Sum.inr e)) t) →
        HasDerivAt (fun s => N₁ s + N₂ s) 0 t ∧
        HasDerivAt N₁ rate t ∧
        HasDerivAt N₂ (-rate) t))) ∧
    -- (c) Global closed-form logistic trajectory & exponential detour extinction
    ((∀ s : ℝ, 0 ≤ s → 0 < N₁ s ∧ 0 < N₂ s) →
     (∀ s : ℝ, 0 ≤ s →
        (∀ e : Fin n₁, HasDerivAt (fun u => C₁ u e) (η * BudgetRule.sqDrift (g s) (K s) (Sum.inl e)) s) ∧
        (∀ e : Fin n₂, HasDerivAt (fun u => C₂ u e) (η * BudgetRule.sqDrift (g s) (K s) (Sum.inr e)) s)) →
      let Rsq := N₁ 0 + N₂ 0
      let ρ₀ := N₂ 0 / N₁ 0
      let α := 2 * η * (e₁ - e₂)
      (∀ s : ℝ, 0 ≤ s → HasDerivAt (fun u => Real.log (N₂ u / N₁ u)) (-α) s) ∧
      (∀ t : ℝ, 0 ≤ t →
        let ρt := ρ₀ * Real.exp (-α * t)
        N₁ t + N₂ t = Rsq ∧
        N₂ t / N₁ t = ρt ∧
        Real.log (N₂ t / N₁ t) = Real.log ρ₀ - α * t ∧
        N₂ t = Rsq * ρt / (1 + ρt) ∧
        N₁ t = Rsq / (1 + ρt)) ∧
      (e₂ < e₁ → 0 < η →
        Filter.Tendsto (fun t => N₂ t / N₁ t) Filter.atTop (nhds 0) ∧
        Filter.Tendsto N₂ Filter.atTop (nhds 0) ∧
        Filter.Tendsto N₁ Filter.atTop (nhds Rsq))) := by
  dsimp only
  set K : ℝ → Fin n₁ ⊕ Fin n₂ → ℝ := fun s => Sum.elim (C₁ s) (C₂ s)
  set g : ℝ → Fin n₁ ⊕ Fin n₂ → ℝ := fun s => efficiencyBankGain e₁ e₂ (C₁ s) (C₂ s)
  set N₁ : ℝ → ℝ := fun s => bankSqCapital (C₁ s)
  set N₂ : ℝ → ℝ := fun s => bankSqCapital (C₂ s)
  refine ⟨?_, ⟨?_, ?_⟩, ?_⟩
  · -- (a) Equal-reward shorter-path efficiency specialization
    intro r cost₁ cost₂ hr hc₁ hlt_c he₁ he₂
    have hc₂ : 0 < cost₂ := lt_trans hc₁ hlt_c
    rw [he₁, he₂]
    exact ⟨div_pos hr hc₂, div_lt_div_of_pos_left hr hc₁ hlt_c⟩
  · -- (b1) Entrywise Spine CLR weld
    intro t x hKx
    have hR0_pos : 0 < Bessel.R0 (K t x) :=
      div_pos (Bessel.I1_pos (K t x) hKx) (Bessel.I0_pos (K t x))
    refine ⟨hR0_pos, ?_⟩
    rw [BudgetRule.clrDrift_one_div]
    unfold BudgetRule.sqDrift
    have hdiv : g t x / Bessel.R0 (K t x) * Bessel.R0 (K t x) = g t x :=
      div_mul_cancel₀ _ hR0_pos.ne'
    rw [hdiv]
  · -- (b2) Instantaneous price and growth/drain rates
    intro t hN₁ hN₂
    have htot_pos : 0 < N₁ t + N₂ t := add_pos hN₁ hN₂
    have hprice : BudgetRule.sqPrice (g t) (K t)
        = (e₁ * N₁ t + e₂ * N₂ t) / (2 * (N₁ t + N₂ t)) :=
      efficiency_sqPrice_eq e₁ e₂ (C₁ t) (C₂ t)
    refine ⟨hprice, ?_, ?_⟩
    · intro hlt
      have hlo : e₂ / 2 < BudgetRule.sqPrice (g t) (K t) := by
        rw [hprice, div_lt_div_iff₀ two_pos (by linarith)]
        nlinarith
      have hhi : BudgetRule.sqPrice (g t) (K t) < e₁ / 2 := by
        rw [hprice, div_lt_div_iff₀ (by linarith) two_pos]
        nlinarith
      refine ⟨hlo, hhi, ?_, ?_⟩
      · intro he₂
        have hlam_pos : 0 < BudgetRule.sqPrice (g t) (K t) := by linarith
        exact ⟨hlam_pos, div_pos one_pos hlam_pos⟩
      · intro hη
        have hdiff : 0 < e₁ - e₂ := sub_pos.mpr hlt
        positivity
    · intro hd₁ hd₂
      exact bankSqCapital_hasDerivAt_of_efficiency_ode C₁ C₂ e₁ e₂ η t hN₁ hN₂ hd₁ hd₂
  · -- (c) Global closed-form logistic trajectory & exponential detour extinction
    intro hpos hode
    set Rsq := N₁ 0 + N₂ 0
    set ρ₀ := N₂ 0 / N₁ 0
    set α := 2 * η * (e₁ - e₂)
    have h0pos := hpos 0 le_rfl
    have hRsq_pos : 0 < Rsq := add_pos h0pos.1 h0pos.2
    have hρ₀_pos : 0 < ρ₀ := div_pos h0pos.2 h0pos.1
    have hderiv_banks : ∀ s : ℝ, 0 ≤ s →
        HasDerivAt (fun u => N₁ u + N₂ u) 0 s ∧
        HasDerivAt N₁ (α * N₁ s * N₂ s / (N₁ s + N₂ s)) s ∧
        HasDerivAt N₂ (-(α * N₁ s * N₂ s / (N₁ s + N₂ s))) s := by
      intro s hs
      have hps := hpos s hs
      have hod := hode s hs
      simpa [α] using
        bankSqCapital_hasDerivAt_of_efficiency_ode C₁ C₂ e₁ e₂ η s hps.1 hps.2 hod.1 hod.2
    have hderiv_ratio : ∀ s : ℝ, 0 ≤ s →
        HasDerivAt (fun u => N₂ u / N₁ u) (-α * (N₂ s / N₁ s)) s := by
      intro s hs
      have hps := hpos s hs
      have hdb := hderiv_banks s hs
      have hquot := hdb.2.2.div hdb.2.1 hps.1.ne'
      refine hquot.congr_deriv ?_
      have htot_ne : (N₁ s + N₂ s) ≠ 0 := (add_pos hps.1 hps.2).ne'
      have hN₁_ne : N₁ s ≠ 0 := hps.1.ne'
      field_simp [htot_ne, hN₁_ne]
      ring
    have hderiv_log : ∀ s : ℝ, 0 ≤ s →
        HasDerivAt (fun u => Real.log (N₂ u / N₁ u)) (-α) s := by
      intro s hs
      have hps := hpos s hs
      have hrat_pos : 0 < N₂ s / N₁ s := div_pos hps.2 hps.1
      have hlog := (Real.hasDerivAt_log hrat_pos.ne').comp s (hderiv_ratio s hs)
      refine hlog.congr_deriv ?_
      have hcalc : (N₂ s / N₁ s)⁻¹ * (-α * (N₂ s / N₁ s)) = -α := by
        rw [mul_left_comm, inv_mul_cancel₀ hrat_pos.ne', mul_one]
      exact hcalc
    have hcons : ∀ t : ℝ, 0 ≤ t → N₁ t + N₂ t = Rsq := fun t ht =>
      eq_of_hasDerivAt_zero_on_Ici (fun s hs => (hderiv_banks s hs).1) ht
    have hratio_eq : ∀ t : ℝ, 0 ≤ t → N₂ t / N₁ t = ρ₀ * Real.exp (-α * t) := by
      intro t ht
      have haux_zero : ∀ s : ℝ, 0 ≤ s →
          HasDerivAt (fun u => (N₂ u / N₁ u) * Real.exp (α * u)) 0 s := by
        intro s hs
        have hexp : HasDerivAt (fun u => Real.exp (α * u)) (Real.exp (α * s) * α) s := by
          have hlin : HasDerivAt (fun u => α * u) α s := by
            simpa using (hasDerivAt_id s).const_mul α
          simpa [mul_comm] using hlin.exp
        have hprod := (hderiv_ratio s hs).mul hexp
        refine hprod.congr_deriv ?_
        ring
      have hconst := eq_of_hasDerivAt_zero_on_Ici haux_zero ht
      simp only [mul_zero, Real.exp_zero, mul_one] at hconst
      calc N₂ t / N₁ t
          = ((N₂ t / N₁ t) * Real.exp (α * t)) * Real.exp (-(α * t)) := by
              rw [mul_assoc, ← Real.exp_add, add_neg_cancel, Real.exp_zero, mul_one]
        _ = ρ₀ * Real.exp (-α * t) := by
              rw [hconst, neg_mul]
    have hclosed : ∀ t : ℝ, 0 ≤ t →
        let ρt := ρ₀ * Real.exp (-α * t)
        N₁ t + N₂ t = Rsq ∧
        N₂ t / N₁ t = ρt ∧
        Real.log (N₂ t / N₁ t) = Real.log ρ₀ - α * t ∧
        N₂ t = Rsq * ρt / (1 + ρt) ∧
        N₁ t = Rsq / (1 + ρt) := by
      intro t ht
      dsimp only
      set ρt := ρ₀ * Real.exp (-α * t)
      have hc := hcons t ht
      have hr := hratio_eq t ht
      have hpt := hpos t ht
      have hρt_pos : 0 < ρt := mul_pos hρ₀_pos (Real.exp_pos _)
      have hdenom_pos : 0 < 1 + ρt := by linarith
      have hN₂_mul : N₂ t = ρt * N₁ t := (div_eq_iff hpt.1.ne').mp hr
      have hN₁_eq : N₁ t = Rsq / (1 + ρt) := by
        rw [eq_div_iff hdenom_pos.ne']
        linarith
      have hN₂_eq : N₂ t = Rsq * ρt / (1 + ρt) := by
        rw [hN₂_mul, hN₁_eq]
        ring
      have hlog_eq : Real.log (N₂ t / N₁ t) = Real.log ρ₀ - α * t := by
        rw [hr, Real.log_mul hρ₀_pos.ne' (Real.exp_pos _).ne', Real.log_exp]
        ring
      exact ⟨hc, hr, hlog_eq, hN₂_eq, hN₁_eq⟩
    refine ⟨hderiv_log, hclosed, fun hlt hη => ?_⟩
    have hα_pos : 0 < α := mul_pos (mul_pos two_pos hη) (sub_pos.mpr hlt)
    have htend_exp : Filter.Tendsto (fun t => Real.exp (-α * t)) Filter.atTop (nhds 0) := by
      have hneg : Filter.Tendsto (fun t => -α * t) Filter.atTop Filter.atBot :=
        Filter.Tendsto.const_mul_atTop_of_neg (neg_lt_zero.mpr hα_pos) Filter.tendsto_id
      exact Real.tendsto_exp_atBot.comp hneg
    have htend_ρ : Filter.Tendsto (fun t => ρ₀ * Real.exp (-α * t)) Filter.atTop (nhds 0) := by
      simpa using htend_exp.const_mul ρ₀
    have htend_ratio : Filter.Tendsto (fun t => N₂ t / N₁ t) Filter.atTop (nhds 0) :=
      htend_ρ.congr' (Filter.eventually_atTop.mpr ⟨0, fun t ht => (hratio_eq t ht).symm⟩)
    have htend_N₂ : Filter.Tendsto N₂ Filter.atTop (nhds 0) := by
      have hlim : Filter.Tendsto (fun t => Rsq * (ρ₀ * Real.exp (-α * t)) / (1 + ρ₀ * Real.exp (-α * t)))
          Filter.atTop (nhds (Rsq * 0 / (1 + 0))) :=
        (htend_ρ.const_mul Rsq).div (htend_ρ.const_add 1) (by norm_num)
      simp only [mul_zero, add_zero, zero_div] at hlim
      exact hlim.congr' (Filter.eventually_atTop.mpr ⟨0, fun t ht => (hclosed t ht).2.2.2.1.symm⟩)
    have htend_N₁ : Filter.Tendsto N₁ Filter.atTop (nhds Rsq) := by
      have hlim : Filter.Tendsto (fun t => Rsq / (1 + ρ₀ * Real.exp (-α * t)))
          Filter.atTop (nhds (Rsq / (1 + 0))) :=
        tendsto_const_nhds.div (htend_ρ.const_add 1) (by norm_num)
      simp only [add_zero, div_one] at hlim
      exact hlim.congr' (Filter.eventually_atTop.mpr ⟨0, fun t ht => (hclosed t ht).2.2.2.2.symm⟩)
    exact ⟨htend_ratio, htend_N₂, htend_N₁⟩

end ThermodynamicHabitPruning

/-! ============================================================================
    SECTION 2 — FREE-ENERGY / SNR-GATED ARBITRATION & DOORWAY PRESERVATION
    ============================================================================ -/

section SnrArbitration

/-- Unconditional value/habit saturation blend (`d423` baseline):
`w_val • v_val + (1 - w_val) • v_cur`. -/
def uncondBlend {d : ℕ} (w_val : ℝ) (v_val v_cur : Fin d → ℝ) : Fin d → ℝ :=
  w_val • v_val + (1 - w_val) • v_cur

/-- Free-energy / SNR + novelty-gated three-way convex arbitration (`d424` fix):
`w_ψ • v_ψ + ((1 - w_ψ) * (1 - g_nov)) • v_hab + ((1 - w_ψ) * g_nov) • v_cur`. -/
def snrGatedDrive {d : ℕ} (w_ψ g_nov : ℝ) (v_ψ v_hab v_cur : Fin d → ℝ) : Fin d → ℝ :=
  w_ψ • v_ψ + ((1 - w_ψ) * (1 - g_nov)) • v_hab + ((1 - w_ψ) * g_nov) • v_cur

/-- Smooth Hill novelty gate `I_t / (I_t + K_nov)` (lies in `[0, 1)` when `K_nov > 0, I_t ≥ 0`). -/
noncomputable def hillGate (K_nov I_t : ℝ) : ℝ :=
  I_t / (I_t + K_nov)

private lemma dotProduct_uncondBlend {d : ℕ} (w_val : ℝ) (v_val v_cur u : Fin d → ℝ) :
    dotProduct (uncondBlend w_val v_val v_cur) u
      = w_val * dotProduct v_val u + (1 - w_val) * dotProduct v_cur u := by
  unfold uncondBlend
  simp [add_dotProduct, smul_dotProduct]

private lemma dotProduct_snrGatedDrive {d : ℕ} (w_ψ g_nov : ℝ)
    (v_ψ v_hab v_cur u : Fin d → ℝ) :
    dotProduct (snrGatedDrive w_ψ g_nov v_ψ v_hab v_cur) u
      = w_ψ * dotProduct v_ψ u
        + (1 - w_ψ) * (1 - g_nov) * dotProduct v_hab u
        + (1 - w_ψ) * g_nov * dotProduct v_cur u := by
  unfold snrGatedDrive
  simp [add_dotProduct, smul_dotProduct]

/-- **THEOREM 2 (FREE-ENERGY / SNR-GATED ARBITRATION & DOORWAY PRESERVATION).**
Contrasts unconditional habit saturation (`uncondBlend`) against convex SNR + novelty-gated
arbitration (`snrGatedDrive`), rooted to `SpatialConductanceNavigation` (`Coupling`,
`screenedLaplacian`, `bondFlux`):
1. **(a) Unconditional habit saturation (`d423` doorway-blindness obstruction):**
   - exact doorway projection `w_val * ⟨v_val, u_door⟩ + (1 - w_val) * ⟨v_cur, u_door⟩`;
   - at saturation `w_val = 1`, `uncondBlend 1 v_val v_cur = v_val` identically (curiosity vanishes)
     and `⟨v_val, u_door⟩ ≤ 0 ⇒ ⟨v_uncond, u_door⟩ ≤ 0`;
   - near saturation (for any `ε : ℝ`, `0 < ⟨v_cur, u_door⟩`, `1 - ε / ⟨v_cur, u_door⟩ ≤ w_val ≤ 1`),
     `0 ≤ (1 - w_val) * ⟨v_cur, u_door⟩ ≤ ε` (and whenever `0 ≤ w_val` and `⟨v_val, u_door⟩ ≤ 0`,
     `⟨v_uncond, u_door⟩ ≤ ε`);
   - when `⟨v_val, u_door⟩ < 0 < ⟨v_cur, u_door⟩`, the blindness threshold
     `w_crit := ⟨v_cur, u_door⟩ / (⟨v_cur, u_door⟩ - ⟨v_val, u_door⟩)` satisfies `0 < w_crit < 1`,
     with exact equivalences `⟨v_uncond, u_door⟩ ≤ 0 ↔ w_crit ≤ w_val` and
     `⟨v_uncond, u_door⟩ < 0 ↔ w_crit < w_val`;
2. **(b) Free-energy / SNR-gated arbitration (`d424` fix) with conductance-lattice rooting:**
   - exact convex partition of unity `w_ψ + (1 - w_ψ)(1 - g_nov) + (1 - w_ψ)g_nov = 1` with all
     weights in `[0, 1]` whenever `w_ψ, g_nov ∈ [0, 1]`;
   - **(b1) Screened deep corridor & cut-room zero-flux preservation:** `snrGatedDrive 0 0 = v_hab`,
     AND on any symmetric `g : Coupling ι` (`ι : Type`) with cut `A` (`∀ u ∈ A, ∀ v ∉ A, g u v = 0`),
     `0 ≤ D`, `κ > 0`, and `∀ u ∈ A, S u = 0`, the equilibrium `ψ*` (`screenedLaplacian g D κ ψ* = S`)
     satisfies `∀ u ∈ A, ψ* u = 0`, `∀ u ∈ A, ∀ v, bondFlux g ψ* u v = 0`, AND for any flux-to-weight
     map `snr : ℝ → ℝ` with `snr 0 = 0`,
     `snrGatedDrive (snr (bondFlux g ψ* u v)) 0 v_ψ v_hab v_cur = v_hab`;
   - **(b2) Direct model-based shortcut dominance (`w_ψ → 1`):** `snrGatedDrive 1 g_nov = v_ψ`,
     triangle-inequality `ℓ²` deviation bound
     `euclidNorm (snrGatedDrive w_ψ g_nov - v_ψ) ≤ (1 - w_ψ) * ((1 - g_nov) * euclidNorm (v_hab - v_ψ) + g_nov * euclidNorm (v_cur - v_ψ))`
     for `w_ψ ≤ 1` and `0 ≤ g_nov ≤ 1`, and whenever `0 < ⟨v_ψ, u_short⟩`, `0 ≤ B`,
     `-⟨v_hab, u_short⟩ ≤ B`, `-⟨v_cur, u_short⟩ ≤ B`, `0 ≤ g_nov ≤ 1`, and
     `B / (⟨v_ψ, u_short⟩ + B) < w_ψ ≤ 1`, strictly `0 < ⟨snrGatedDrive, u_short⟩`;
   - **(b3) High-novelty doorway preservation:** for `w_ψ < 1` and `⟨v_hab, u_door⟩ < ⟨v_cur, u_door⟩`,
     letting `g_crit := (-w_ψ * ⟨v_ψ, u_door⟩ - (1 - w_ψ) * ⟨v_hab, u_door⟩) / ((1 - w_ψ) * (⟨v_cur, u_door⟩ - ⟨v_hab, u_door⟩))`,
     exact iff `0 < ⟨snrGatedDrive w_ψ g_nov, u_door⟩ ↔ g_crit < g_nov`, `0 ≤ g_crit` whenever
     `0 ≤ w_ψ`, `⟨v_ψ, u_door⟩ ≤ 0`, `⟨v_hab, u_door⟩ ≤ 0`, and `g_crit < 1` whenever
     `0 < w_ψ * ⟨v_ψ, u_door⟩ + (1 - w_ψ) * ⟨v_cur, u_door⟩`; and for the Hill novelty gate
     `hillGate K_nov I_t = I_t / (I_t + K_nov)` (`K_nov > 0, I_t ≥ 0`):
     `0 ≤ hillGate K_nov I_t < 1`, `hillGate K_nov 0 = 0`, and for ANY real `g_crit < 1`,
     `g_crit < hillGate K_nov I_t ↔ K_nov * g_crit / (1 - g_crit) < I_t`. -/
theorem free_energy_snr_arbitration_doorway_preservation {d : ℕ}
    (v_ψ v_hab v_cur u_door : Fin d → ℝ) :
    -- (a) Unconditional habit saturation (d423 doorway blindness)
    ((∀ w_val : ℝ, ∀ v_val : Fin d → ℝ,
        dotProduct (uncondBlend w_val v_val v_cur) u_door
          = w_val * dotProduct v_val u_door + (1 - w_val) * dotProduct v_cur u_door) ∧
     (∀ v_val : Fin d → ℝ,
        uncondBlend 1 v_val v_cur = v_val ∧
        (dotProduct v_val u_door ≤ 0 →
          dotProduct (uncondBlend 1 v_val v_cur) u_door ≤ 0)) ∧
     (∀ (v_val : Fin d → ℝ) (w_val ε : ℝ),
        0 < dotProduct v_cur u_door →
        1 - ε / dotProduct v_cur u_door ≤ w_val → w_val ≤ 1 →
        0 ≤ (1 - w_val) * dotProduct v_cur u_door ∧
        (1 - w_val) * dotProduct v_cur u_door ≤ ε ∧
        (0 ≤ w_val → dotProduct v_val u_door ≤ 0 →
          dotProduct (uncondBlend w_val v_val v_cur) u_door ≤ ε)) ∧
     (∀ (v_val : Fin d → ℝ),
        dotProduct v_val u_door < 0 → 0 < dotProduct v_cur u_door →
        let w_crit := dotProduct v_cur u_door / (dotProduct v_cur u_door - dotProduct v_val u_door)
        0 < w_crit ∧ w_crit < 1 ∧
        (∀ w_val : ℝ, dotProduct (uncondBlend w_val v_val v_cur) u_door ≤ 0 ↔ w_crit ≤ w_val) ∧
        (∀ w_val : ℝ, dotProduct (uncondBlend w_val v_val v_cur) u_door < 0 ↔ w_crit < w_val))) ∧
    -- (b) Free-energy / SNR-gated arbitration (d424 fix)
    ((∀ w_ψ g_nov : ℝ,
        w_ψ + (1 - w_ψ) * (1 - g_nov) + (1 - w_ψ) * g_nov = 1 ∧
        (0 ≤ w_ψ → w_ψ ≤ 1 → 0 ≤ g_nov → g_nov ≤ 1 →
          0 ≤ (1 - w_ψ) * (1 - g_nov) ∧ (1 - w_ψ) * (1 - g_nov) ≤ 1 ∧
          0 ≤ (1 - w_ψ) * g_nov ∧ (1 - w_ψ) * g_nov ≤ 1)) ∧
     -- (b1) Screened deep corridor + SpatialConductanceNavigation cut-room zero-flux rooting
     (snrGatedDrive 0 0 v_ψ v_hab v_cur = v_hab ∧
      (∀ {ι : Type} [Fintype ι] [DecidableEq ι]
          (g : Coupling ι) (_hg : ∀ u v, g u v = g v u)
          (A : Finset ι) (_hcut : ∀ u ∈ A, ∀ v, v ∉ A → g u v = 0)
          (D : ℝ) (_hD : 0 ≤ D) (κ S ψ_star : ι → ℝ) (_hκ : ∀ u, 0 < κ u)
          (_hS : ∀ u ∈ A, S u = 0) (_hsol : screenedLaplacian g D κ ψ_star = S),
        (∀ u ∈ A, ψ_star u = 0) ∧
        (∀ u ∈ A, ∀ v : ι, bondFlux g ψ_star u v = 0) ∧
        (∀ (snr : ℝ → ℝ), snr 0 = 0 → ∀ u ∈ A, ∀ v : ι,
          snrGatedDrive (snr (bondFlux g ψ_star u v)) 0 v_ψ v_hab v_cur = v_hab))) ∧
     -- (b2) Model-based shortcut dominance as w_ψ → 1
     ((∀ g_nov : ℝ, snrGatedDrive 1 g_nov v_ψ v_hab v_cur = v_ψ) ∧
      (∀ w_ψ g_nov : ℝ, w_ψ ≤ 1 → 0 ≤ g_nov → g_nov ≤ 1 →
        euclidNorm (snrGatedDrive w_ψ g_nov v_ψ v_hab v_cur - v_ψ)
          ≤ (1 - w_ψ) * ((1 - g_nov) * euclidNorm (v_hab - v_ψ) + g_nov * euclidNorm (v_cur - v_ψ))) ∧
      (∀ (u_short : Fin d → ℝ) (B w_ψ g_nov : ℝ),
        0 < dotProduct v_ψ u_short → 0 ≤ B →
        -(dotProduct v_hab u_short) ≤ B → -(dotProduct v_cur u_short) ≤ B →
        0 ≤ g_nov → g_nov ≤ 1 →
        B / (dotProduct v_ψ u_short + B) < w_ψ → w_ψ ≤ 1 →
        0 < dotProduct (snrGatedDrive w_ψ g_nov v_ψ v_hab v_cur) u_short)) ∧
     -- (b3) High-novelty doorway preservation + Hill novelty gate
     ((∀ w_ψ : ℝ, w_ψ < 1 →
        dotProduct v_hab u_door < dotProduct v_cur u_door →
        let g_crit :=
          (-w_ψ * dotProduct v_ψ u_door - (1 - w_ψ) * dotProduct v_hab u_door) /
            ((1 - w_ψ) * (dotProduct v_cur u_door - dotProduct v_hab u_door))
        (∀ g_nov : ℝ,
          0 < dotProduct (snrGatedDrive w_ψ g_nov v_ψ v_hab v_cur) u_door ↔ g_crit < g_nov) ∧
        (0 ≤ w_ψ → dotProduct v_ψ u_door ≤ 0 → dotProduct v_hab u_door ≤ 0 → 0 ≤ g_crit) ∧
        (0 < w_ψ * dotProduct v_ψ u_door + (1 - w_ψ) * dotProduct v_cur u_door → g_crit < 1)) ∧
      (∀ K_nov I_t : ℝ, 0 < K_nov → 0 ≤ I_t →
        0 ≤ hillGate K_nov I_t ∧ hillGate K_nov I_t < 1 ∧ hillGate K_nov 0 = 0 ∧
        (∀ g_crit : ℝ, g_crit < 1 →
          (g_crit < hillGate K_nov I_t ↔ K_nov * g_crit / (1 - g_crit) < I_t))))) := by
  have hb1a : snrGatedDrive 0 0 v_ψ v_hab v_cur = v_hab := by
    unfold snrGatedDrive
    ext i; simp
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ⟨?_, ⟨hb1a, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_⟩⟩⟩
  · -- (a1)
    intro w_val v_val
    exact dotProduct_uncondBlend w_val v_val v_cur u_door
  · -- (a2)
    intro v_val
    refine ⟨by unfold uncondBlend; ext i; simp, fun hle => ?_⟩
    rw [dotProduct_uncondBlend]
    linarith
  · -- (a3)
    intro v_val w_val ε hcur hlo hhi
    have hcur_nn : 0 ≤ (1 - w_val) * dotProduct v_cur u_door :=
      mul_nonneg (by linarith) hcur.le
    have hcur_le : (1 - w_val) * dotProduct v_cur u_door ≤ ε := by
      have h1 : 1 - w_val ≤ ε / dotProduct v_cur u_door := by linarith
      have h2 := mul_le_mul_of_nonneg_right h1 hcur.le
      rwa [div_mul_cancel₀ _ hcur.ne'] at h2
    refine ⟨hcur_nn, hcur_le, fun hw0 hv_le => ?_⟩
    rw [dotProduct_uncondBlend]
    have hval_le : w_val * dotProduct v_val u_door ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hw0 hv_le
    linarith
  · -- (a4)
    intro v_val hval hcur
    dsimp only
    have hden : 0 < dotProduct v_cur u_door - dotProduct v_val u_door := by linarith
    refine ⟨div_pos hcur hden, (div_lt_one hden).mpr (by linarith), ?_, ?_⟩
    · intro w_val
      rw [dotProduct_uncondBlend, div_le_iff₀ hden]
      constructor <;> intro h <;> linarith
    · intro w_val
      rw [dotProduct_uncondBlend, div_lt_iff₀ hden]
      constructor <;> intro h <;> linarith
  · -- (b0) convex partition of unity
    intro w_ψ g_nov
    refine ⟨by ring, fun hw0 hw1 hg0 hg1 => ?_⟩
    have h1w : 0 ≤ 1 - w_ψ := by linarith
    have h1w_le : 1 - w_ψ ≤ 1 := by linarith
    have h1g : 0 ≤ 1 - g_nov := by linarith
    have h1g_le : 1 - g_nov ≤ 1 := by linarith
    exact ⟨mul_nonneg h1w h1g, by nlinarith, mul_nonneg h1w hg0, by nlinarith⟩
  · -- (b1b) SpatialConductanceNavigation cut-room zero-flux + SNR-gated drive preservation
    intro ι _ _ g hg A hcut D hD κ S ψ_star hκ hS hsol
    have hdec := zero_flux_and_component_decoupling_across_cut g hg hD κ S ψ_star hκ A hcut
    have hzeroA : ∀ u ∈ A, ψ_star u = 0 := hdec.2.2.1 hsol hS
    have hflux0 : ∀ u ∈ A, ∀ v : ι, bondFlux g ψ_star u v = 0 := by
      intro u hu v
      unfold bondFlux
      by_cases hv : v ∈ A
      · rw [hzeroA v hv, hzeroA u hu, sub_self, mul_zero]
      · rw [hcut u hu v hv]
        simp
    refine ⟨hzeroA, hflux0, fun snr hsnr0 u hu v => ?_⟩
    rw [hflux0 u hu v, hsnr0]
    exact hb1a
  · -- (b2a) w_ψ = 1 identity
    intro g_nov
    unfold snrGatedDrive
    ext i; simp
  · -- (b2b) ℓ² deviation bound
    intro w_ψ g_nov hw1 hg0 hg1
    have hdiff : snrGatedDrive w_ψ g_nov v_ψ v_hab v_cur - v_ψ
        = ((1 - w_ψ) * (1 - g_nov)) • (v_hab - v_ψ) + ((1 - w_ψ) * g_nov) • (v_cur - v_ψ) := by
      unfold snrGatedDrive
      ext i; simp; ring
    rw [hdiff]
    have htri := euclidNorm_add_le
      (((1 - w_ψ) * (1 - g_nov)) • (v_hab - v_ψ))
      (((1 - w_ψ) * g_nov) • (v_cur - v_ψ))
    rw [euclidNorm_smul, euclidNorm_smul] at htri
    have hc1 : 0 ≤ (1 - w_ψ) * (1 - g_nov) := mul_nonneg (by linarith) (by linarith)
    have hc2 : 0 ≤ (1 - w_ψ) * g_nov := mul_nonneg (by linarith) hg0
    rw [abs_of_nonneg hc1, abs_of_nonneg hc2] at htri
    linarith
  · -- (b2c) shortcut alignment > 0
    intro u_short B w_ψ g_nov hψ hB hhab hcur hg0 hg1 hw_lo hw_hi
    rw [dotProduct_snrGatedDrive]
    have h1w : 0 ≤ 1 - w_ψ := by linarith
    have h1g : 0 ≤ 1 - g_nov := by linarith
    have hcomb : -B ≤ (1 - g_nov) * dotProduct v_hab u_short + g_nov * dotProduct v_cur u_short := by
      have h1 : (1 - g_nov) * (-B) ≤ (1 - g_nov) * dotProduct v_hab u_short :=
        mul_le_mul_of_nonneg_left (by linarith) h1g
      have h2 : g_nov * (-B) ≤ g_nov * dotProduct v_cur u_short :=
        mul_le_mul_of_nonneg_left (by linarith) hg0
      linarith
    have hlower : w_ψ * dotProduct v_ψ u_short + (1 - w_ψ) * (-B)
        ≤ w_ψ * dotProduct v_ψ u_short
          + (1 - w_ψ) * (1 - g_nov) * dotProduct v_hab u_short
          + (1 - w_ψ) * g_nov * dotProduct v_cur u_short := by
      have hm := mul_le_mul_of_nonneg_left hcomb h1w
      linarith
    have hden_pos : 0 < dotProduct v_ψ u_short + B := by linarith
    have hstrict : B < w_ψ * (dotProduct v_ψ u_short + B) := (div_lt_iff₀ hden_pos).mp hw_lo
    linarith
  · -- (b3a) exact critical novelty threshold iff
    intro w_ψ hw1 hlt_door
    dsimp only
    have h1w_pos : 0 < 1 - w_ψ := sub_pos.mpr hw1
    have hdiff_pos : 0 < dotProduct v_cur u_door - dotProduct v_hab u_door := sub_pos.mpr hlt_door
    have hden_pos : 0 < (1 - w_ψ) * (dotProduct v_cur u_door - dotProduct v_hab u_door) :=
      mul_pos h1w_pos hdiff_pos
    refine ⟨fun g_nov => ?_, fun hw0 hψ_le hhab_le => ?_, fun hpos_full => ?_⟩
    · rw [dotProduct_snrGatedDrive, div_lt_iff₀ hden_pos]
      constructor <;> intro h <;> linarith
    · apply div_nonneg _ hden_pos.le
      have h1 : 0 ≤ -w_ψ * dotProduct v_ψ u_door := by nlinarith
      have h2 : 0 ≤ -(1 - w_ψ) * dotProduct v_hab u_door := by nlinarith
      linarith
    · rw [div_lt_one hden_pos]
      linarith
  · -- (b3b) Hill novelty gate
    intro K_nov I_t hK hI
    have hden : 0 < I_t + K_nov := by linarith
    refine ⟨div_nonneg hI hden.le, (div_lt_one hden).mpr (by linarith), ?_, ?_⟩
    · unfold hillGate; simp
    · intro g_crit hg1
      have h1g : 0 < 1 - g_crit := sub_pos.mpr hg1
      unfold hillGate
      rw [lt_div_iff₀ hden, div_lt_iff₀ h1g]
      constructor <;> intro h <;> linarith

end SnrArbitration

/-! ============================================================================
    SECTION 3 — WHISKER CHIRAL WALL-FOLLOWING INVARIANCE & SPINE CHIRAL RING BRIDGE
    ============================================================================ -/

section WhiskerChiralWallFollowing

/-- Directed nearest-predecessor ring coupling on `Fin (m + 1)` (`= ZMod (m + 1)`):
`K i j = if j = i - 1 then g else 0` in `ZMod (m + 1)`. -/
def chiralRingCoupling (m : ℕ) (g : NNReal) : Coupling (Fin (m + 1)) :=
  fun i j =>
    let iz : ZMod (m + 1) := i
    let jz : ZMod (m + 1) := j
    if jz = iz - 1 then g else 0

/-- Symmetric reciprocal nearest-neighbor ring coupling on `Fin (n + 1)` (`= ZMod (n + 1)`):
sums predecessor and successor couplings `(if j = i - 1 then g else 0) + (if j = i + 1 then g else 0)`. -/
def reciprocalRingCoupling (n : ℕ) (g : NNReal) : Coupling (Fin (n + 1)) :=
  fun i j =>
    let iz : ZMod (n + 1) := i
    let jz : ZMod (n + 1) := j
    (if jz = iz - 1 then g else 0) +
    (if jz = iz + 1 then g else 0)

/-- 2D straight-wall velocity combining radial clearance repulsion `f_rep d • n` and chiral
quarter-turn tangential sweep `σ • slQuarterTurn n`. -/
noncomputable def wallVelocity (f_rep : ℝ → ℝ) (n : SLPlane) (σ d_val : ℝ) : SLPlane :=
  f_rep d_val • n + σ • slQuarterTurn n

private lemma reciprocalRingCoupling_symm (n : ℕ) (g : NNReal) (i j : Fin (n + 1)) :
    reciprocalRingCoupling n g i j = reciprocalRingCoupling n g j i := by
  unfold reciprocalRingCoupling
  dsimp only
  let iz : ZMod (n + 1) := i
  let jz : ZMod (n + 1) := j
  have h1 : (jz = iz - 1) ↔ (iz = jz + 1) := by
    constructor <;> intro h
    · rw [h]; ring
    · rw [h]; ring
  have h2 : (jz = iz + 1) ↔ (iz = jz - 1) := by
    constructor <;> intro h
    · rw [h]; ring
    · rw [h]; ring
  change (if jz = iz - 1 then g else 0) + (if jz = iz + 1 then g else 0)
      = (if iz = jz - 1 then g else 0) + (if iz = jz + 1 then g else 0)
  simp only [h1, h2, add_comm]

private lemma canonPhaseFlow_chiralRing_eq_directed (n : ℕ) (g : NNReal)
    (φ : ZMod (n + 1) → ℝ) (i : Fin (n + 1)) :
    Spine.canonPhaseFlow (chiralRingCoupling n g) 0 0 (Spine.unitState φ) i
      = ChiralRing.directed 0 (g : ℝ) φ i := by
  unfold Spine.canonPhaseFlow Spine.unitState Spine.Kr chiralRingCoupling ChiralRing.directed
  simp only [Pi.zero_apply, zero_add, add_zero, NNReal.coe_one, mul_one,
    ← Real.Angle.coe_sub, Real.Angle.sin_coe]
  let iz : ZMod (n + 1) := i
  let pred_z : ZMod (n + 1) := iz - (1 : ZMod (n + 1))
  let pred : Fin (n + 1) := pred_z
  change ∑ j : Fin (n + 1), ((if (show ZMod (n + 1) from j) = pred_z then g else 0 : NNReal) : ℝ) *
      Real.sin (φ j - φ iz)
    = (g : ℝ) * Real.sin (φ pred_z - φ iz)
  rw [Finset.sum_eq_single pred]
  · simp [pred]
  · intro j _ hne
    have hne' : (show ZMod (n + 1) from j) ≠ pred_z := hne
    simp [hne']
  · intro hmem
    exact absurd (Finset.mem_univ _) hmem

private lemma canonPhaseFlow_reciprocalRing_eq_reciprocal (n : ℕ) (g : NNReal)
    (φ : ZMod (n + 1) → ℝ) (i : Fin (n + 1)) :
    Spine.canonPhaseFlow (reciprocalRingCoupling n g) 0 0 (Spine.unitState φ) i
      = ChiralRing.reciprocal 0 (g : ℝ) φ i := by
  unfold Spine.canonPhaseFlow Spine.unitState Spine.Kr reciprocalRingCoupling ChiralRing.reciprocal
  simp only [Pi.zero_apply, zero_add, add_zero, NNReal.coe_one, mul_one,
    ← Real.Angle.coe_sub, Real.Angle.sin_coe, NNReal.coe_add, add_mul, Finset.sum_add_distrib]
  let iz : ZMod (n + 1) := i
  let pred_z : ZMod (n + 1) := iz - (1 : ZMod (n + 1))
  let succ_z : ZMod (n + 1) := iz + (1 : ZMod (n + 1))
  let pred : Fin (n + 1) := pred_z
  let succ : Fin (n + 1) := succ_z
  have hpred : ∑ j : Fin (n + 1),
      ((if (show ZMod (n + 1) from j) = pred_z then g else 0 : NNReal) : ℝ) *
        Real.sin (φ j - φ iz)
      = (g : ℝ) * Real.sin (φ pred_z - φ iz) := by
    rw [Finset.sum_eq_single pred]
    · simp [pred]
    · intro j _ hne
      have hne' : (show ZMod (n + 1) from j) ≠ pred_z := hne
      simp [hne']
    · intro hmem; exact absurd (Finset.mem_univ _) hmem
  have hsucc : ∑ j : Fin (n + 1),
      ((if (show ZMod (n + 1) from j) = succ_z then g else 0 : NNReal) : ℝ) *
        Real.sin (φ j - φ iz)
      = (g : ℝ) * Real.sin (φ succ_z - φ iz) := by
    rw [Finset.sum_eq_single succ]
    · simp [succ]
    · intro j _ hne
      have hne' : (show ZMod (n + 1) from j) ≠ succ_z := hne
      simp [hne']
    · intro hmem; exact absurd (Finset.mem_univ _) hmem
  change (∑ j : Fin (n + 1),
        ((if (show ZMod (n + 1) from j) = pred_z then g else 0 : NNReal) : ℝ) *
          Real.sin (φ j - φ iz)) +
      (∑ j : Fin (n + 1),
        ((if (show ZMod (n + 1) from j) = succ_z then g else 0 : NNReal) : ℝ) *
          Real.sin (φ j - φ iz))
      = (g : ℝ) * (Real.sin (φ pred_z - φ iz) + Real.sin (φ succ_z - φ iz))
  rw [hpred, hsucc]
  ring

private lemma slQuarterTurn_orth (u : SLPlane) : inner ℝ u (slQuarterTurn u) = 0 := by
  rw [PiLp.inner_apply, Fin.sum_univ_two]
  simp [slQuarterTurn]
  ring

private lemma slQuarterTurn_inner_self (u : SLPlane) :
    inner ℝ (slQuarterTurn u) (slQuarterTurn u) = inner ℝ u u := by
  rw [PiLp.inner_apply, PiLp.inner_apply, Fin.sum_univ_two, Fin.sum_univ_two]
  simp [slQuarterTurn]
  ring

private lemma slQuarterTurn_idem_neg (u : SLPlane) : slQuarterTurn (slQuarterTurn u) = -u := by
  ext i
  fin_cases i <;> simp [slQuarterTurn]

private lemma slQuarterTurn_unitVec (θ : ℝ) :
    slQuarterTurn (unitVec θ) = unitVec (θ + Real.pi / 2) := by
  ext i
  fin_cases i <;> simp [slQuarterTurn, unitVec, Real.cos_add_pi_div_two, Real.sin_add_pi_div_two]

private lemma neg_slQuarterTurn_unitVec (θ : ℝ) :
    -(slQuarterTurn (unitVec θ)) = unitVec (θ - Real.pi / 2) := by
  ext i
  fin_cases i <;> simp [slQuarterTurn, unitVec, Real.cos_sub_pi_div_two, Real.sin_sub_pi_div_two]

private lemma hasDerivAt_inner_const_left {p : ℝ → SLPlane} {v p_wall w : SLPlane} {t : ℝ}
    (hp : HasDerivAt p v t) :
    HasDerivAt (fun s => inner ℝ (p s - p_wall) w) (inner ℝ v w) t := by
  have hsub : HasDerivAt (fun s => p s - p_wall) v t := hp.sub_const p_wall
  simpa using hsub.inner ℝ (hasDerivAt_const t w)

/-- **THEOREM 3 (WHISKER CHIRAL WALL-FOLLOWING INVARIANCE & SPINE `ChiralRing` BRIDGE).**
For a 2D straight wall with anchor `p_wall : SLPlane` and inward unit normal `n : SLPlane`
(`inner ℝ n n = 1`), tangent `J n := slQuarterTurn n`, signed wall clearance
`dist(s) := inner ℝ (p s - p_wall) n`, tangential coordinate `s_tang(s) := inner ℝ (p s - p_wall) (J n)`,
and wall drive `wallVelocity f_rep n σ dist_val = f_rep dist_val • n + σ • J n`:
1. **(a) Quarter-turn geometry & exact Spine ↔ `ChiralRing` circulation bridge (at `ω = 0, d = 0`):**
   - `inner ℝ n (J n) = 0`, `inner ℝ (J n) (J n) = 1`, `J (J n) = -n`, complex `i · z` identification,
     `J (unitVec θ) = unitVec (θ + π/2)`, and `-J (unitVec θ) = unitVec (θ - π/2)`;
   - for ANY `(m + 1)`-unit ring (`g : NNReal`) and ANY phase field `φ : ZMod (m + 1) → ℝ`:
     `Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0 (Spine.unitState φ) i = ChiralRing.directed 0 g φ i`,
     `reciprocalRingCoupling m g` is symmetric, and
     `Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0 (Spine.unitState φ) i = ChiralRing.reciprocal 0 g φ i`;
   - specializing to uniformly twisted unit-amplitude states `twist q θ`:
     directed coupling gives `g * sin(lag (m + 1) q)` (negating identically under `q ↦ -q`), while
     symmetric `reciprocalRingCoupling` gives `0`;
2. **(b) Velocity projections, chirality flip, & symmetric zero-chirality stall (`σ = 0`):**
   - for every repulsion profile `f_rep`, `σ`, and `dist_val`:
     `⟨wallVelocity f_rep n σ dist_val, J n⟩ = σ`, `|⟨wallVelocity f_rep n σ dist_val, J n⟩| = |σ|`
     (strictly `> 0` when `σ ≠ 0`), and flipping `σ ↦ -σ` negates tangential velocity while
     preserving normal velocity identically;
   - at `σ = 0`, along any trajectory solving `p'(s) = wallVelocity f_rep n 0 (dist s)` for all `s ≥ 0`
     (two-sided `HasDerivAt` at `s = 0`), `s_tang t = s_tang 0` for all `t ≥ 0` (zero tangential wall sweep);
3. **(c) Chiral equilibrium orbit under radial restoring force `f_rep(x) = k (dist* - x)` & ring-to-orbit linkage:**
   - along any trajectory solving `p'(s) = wallVelocity (fun x => k * (dist* - x)) n σ (dist s)` for all `s ≥ 0`
     (two-sided `HasDerivAt` at `s = 0`):
     - exact ODEs `HasDerivAt dist (k * (dist* - dist s)) s` and `HasDerivAt s_tang σ s`;
     - exact invariant clearance manifold (`dist 0 = dist* ⇒ ∀ t ≥ 0, dist t = dist*` and `p'(t) = σ • J n`;
       and when `n = unitVec θ_n`, `p'(t) = σ • unitVec (θ_n + π/2)`);
     - exact exponential clearance law `dist t - dist* = (dist 0 - dist*) * exp(-k * t)`,
       `|dist t - dist*| = |dist 0 - dist*| * exp(-k * t)`, exact constant tangential sweep
       `s_tang t = s_tang 0 + σ * t`, convergence (`0 < k → Tendsto dist atTop (nhds dist*)`), and
       wall non-collision (`0 ≤ k → 0 ≤ dist* → 0 < dist 0 → ∀ t ≥ 0, 0 < dist t`);
   - explicit Spine ring-to-orbit linkage: setting tangential drive
     `σ_dir := c_gain * Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0 (Spine.unitState (twist q θ)) i`
     yields sweep speed `|c_gain * g * sin(lag (m + 1) q)|` (strictly `> 0` whenever `c_gain ≠ 0`,
     `0 < g`, and `sin(lag (m + 1) q) ≠ 0`), whereas setting
     `σ_rec := c_gain * Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0 (Spine.unitState (twist q θ)) i`
     forces `σ_rec = 0`, zero tangential velocity, and exact tangential stall `s_tang t = s_tang 0`. -/
theorem whisker_chiral_wall_following_invariance
    (p_wall n : SLPlane) (hn : inner ℝ n n = 1) :
    -- (a) Quarter-turn geometry & Spine ↔ ChiralRing bridge
    (inner ℝ n (slQuarterTurn n) = 0 ∧
     inner ℝ (slQuarterTurn n) (slQuarterTurn n) = 1 ∧
     slQuarterTurn (slQuarterTurn n) = -n ∧
     (Complex.I * ((n 0 : ℂ) + (n 1 : ℂ) * Complex.I)).re = (slQuarterTurn n) 0 ∧
     (Complex.I * ((n 0 : ℂ) + (n 1 : ℂ) * Complex.I)).im = (slQuarterTurn n) 1 ∧
     (∀ θ : ℝ, slQuarterTurn (unitVec θ) = unitVec (θ + Real.pi / 2) ∧
       -(slQuarterTurn (unitVec θ)) = unitVec (θ - Real.pi / 2)) ∧
     (∀ (m : ℕ) (g : NNReal) (φ : ZMod (m + 1) → ℝ) (i : Fin (m + 1)),
       Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0 (Spine.unitState φ) i
         = ChiralRing.directed 0 (g : ℝ) φ i ∧
       (∀ a b, reciprocalRingCoupling m g a b = reciprocalRingCoupling m g b a) ∧
       Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0 (Spine.unitState φ) i
         = ChiralRing.reciprocal 0 (g : ℝ) φ i) ∧
     (∀ (m : ℕ) (g : NNReal) (q : ℤ) (θ : ℝ) (i : Fin (m + 1)),
       Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0
         (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i
         = (g : ℝ) * Real.sin (ChiralRing.lag (m + 1) q) ∧
       Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0
         (Spine.unitState (ChiralRing.twist (n := m + 1) (-q) θ)) i
         = -(Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0
             (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i) ∧
       Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0
         (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i = 0)) ∧
    -- (b) General velocity projections, chirality flip, & symmetric zero-chirality stall (σ = 0)
    ((∀ (f_rep : ℝ → ℝ) (σ dist_val : ℝ),
        inner ℝ (wallVelocity f_rep n σ dist_val) (slQuarterTurn n) = σ ∧
        |inner ℝ (wallVelocity f_rep n σ dist_val) (slQuarterTurn n)| = |σ| ∧
        (σ ≠ 0 → 0 < |σ|) ∧
        inner ℝ (wallVelocity f_rep n (-σ) dist_val) (slQuarterTurn n)
          = -(inner ℝ (wallVelocity f_rep n σ dist_val) (slQuarterTurn n)) ∧
        inner ℝ (wallVelocity f_rep n (-σ) dist_val) n
          = inner ℝ (wallVelocity f_rep n σ dist_val) n) ∧
     (∀ (f_rep : ℝ → ℝ) (p : ℝ → SLPlane),
        (∀ s : ℝ, 0 ≤ s →
          HasDerivAt p (wallVelocity f_rep n 0 (inner ℝ (p s - p_wall) n)) s) →
        ∀ t : ℝ, 0 ≤ t →
          inner ℝ (p t - p_wall) (slQuarterTurn n) = inner ℝ (p 0 - p_wall) (slQuarterTurn n))) ∧
    -- (c) Chiral equilibrium orbit & Spine ring-to-orbit linkage
    ((∀ (k dist_star σ : ℝ) (p : ℝ → SLPlane),
        let dist : ℝ → ℝ := fun s => inner ℝ (p s - p_wall) n
        let s_tang : ℝ → ℝ := fun s => inner ℝ (p s - p_wall) (slQuarterTurn n)
        let f_rep : ℝ → ℝ := fun x => k * (dist_star - x)
        (∀ s : ℝ, 0 ≤ s → HasDerivAt p (wallVelocity f_rep n σ (dist s)) s) →
        (∀ s : ℝ, 0 ≤ s → HasDerivAt dist (k * (dist_star - dist s)) s ∧ HasDerivAt s_tang σ s) ∧
        (dist 0 = dist_star → ∀ t : ℝ, 0 ≤ t →
          dist t = dist_star ∧ HasDerivAt p (σ • slQuarterTurn n) t ∧
          (∀ θ_n : ℝ, n = unitVec θ_n → HasDerivAt p (σ • unitVec (θ_n + Real.pi / 2)) t)) ∧
        (∀ t : ℝ, 0 ≤ t →
          dist t - dist_star = (dist 0 - dist_star) * Real.exp (-k * t) ∧
          |dist t - dist_star| = |dist 0 - dist_star| * Real.exp (-k * t) ∧
          s_tang t = s_tang 0 + σ * t) ∧
        (0 < k → Filter.Tendsto dist Filter.atTop (nhds dist_star)) ∧
        (0 ≤ k → 0 ≤ dist_star → 0 < dist 0 → ∀ t : ℝ, 0 ≤ t → 0 < dist t)) ∧
     (∀ (m : ℕ) (g : NNReal) (q : ℤ) (θ c_gain : ℝ) (i : Fin (m + 1)) (f_rep : ℝ → ℝ) (dist_val : ℝ),
        let σ_dir := c_gain * Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0
            (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i
        let σ_rec := c_gain * Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0
            (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i
        |inner ℝ (wallVelocity f_rep n σ_dir dist_val) (slQuarterTurn n)|
          = |c_gain * (g : ℝ) * Real.sin (ChiralRing.lag (m + 1) q)| ∧
        (c_gain ≠ 0 → 0 < (g : ℝ) → Real.sin (ChiralRing.lag (m + 1) q) ≠ 0 →
          0 < |inner ℝ (wallVelocity f_rep n σ_dir dist_val) (slQuarterTurn n)|) ∧
        σ_rec = 0 ∧
        inner ℝ (wallVelocity f_rep n σ_rec dist_val) (slQuarterTurn n) = 0 ∧
        (∀ p : ℝ → SLPlane,
          (∀ s : ℝ, 0 ≤ s →
            HasDerivAt p (wallVelocity f_rep n σ_rec (inner ℝ (p s - p_wall) n)) s) →
          ∀ t : ℝ, 0 ≤ t →
            inner ℝ (p t - p_wall) (slQuarterTurn n) = inner ℝ (p 0 - p_wall) (slQuarterTurn n)))) := by
  have horth : inner ℝ n (slQuarterTurn n) = 0 := slQuarterTurn_orth n
  have horth' : inner ℝ (slQuarterTurn n) n = 0 := by rw [real_inner_comm]; exact horth
  have hJn : inner ℝ (slQuarterTurn n) (slQuarterTurn n) = 1 := by
    rw [slQuarterTurn_inner_self, hn]
  have hvel_n : ∀ (f_rep : ℝ → ℝ) (σ dist_val : ℝ),
      inner ℝ (wallVelocity f_rep n σ dist_val) n = f_rep dist_val := by
    intro f_rep σ dist_val
    unfold wallVelocity
    rw [inner_add_left, real_inner_smul_left, real_inner_smul_left, hn, horth']
    ring
  have hvel_t : ∀ (f_rep : ℝ → ℝ) (σ dist_val : ℝ),
      inner ℝ (wallVelocity f_rep n σ dist_val) (slQuarterTurn n) = σ := by
    intro f_rep σ dist_val
    unfold wallVelocity
    rw [inner_add_left, real_inner_smul_left, real_inner_smul_left, horth, hJn]
    ring
  have hstall : ∀ (f_rep : ℝ → ℝ) (p : ℝ → SLPlane),
      (∀ s : ℝ, 0 ≤ s →
        HasDerivAt p (wallVelocity f_rep n 0 (inner ℝ (p s - p_wall) n)) s) →
      ∀ t : ℝ, 0 ≤ t →
        inner ℝ (p t - p_wall) (slQuarterTurn n) = inner ℝ (p 0 - p_wall) (slQuarterTurn n) := by
    intro f_rep p hp t ht
    have hzero : ∀ s : ℝ, 0 ≤ s → HasDerivAt (fun u => inner ℝ (p u - p_wall) (slQuarterTurn n)) 0 s := by
      intro s hs
      have h1 := hasDerivAt_inner_const_left (p_wall := p_wall) (w := slQuarterTurn n) (hp s hs)
      rwa [hvel_t f_rep 0 _] at h1
    exact eq_of_hasDerivAt_zero_on_Ici hzero ht
  refine ⟨⟨horth, hJn, slQuarterTurn_idem_neg n, ?_, ?_, ?_, ?_, ?_⟩, ⟨?_, hstall⟩, ⟨?_, ?_⟩⟩
  · -- Complex i*z re
    simp [slQuarterTurn, mul_add]
  · -- Complex i*z im
    simp [slQuarterTurn, mul_add]
  · -- unitVec ± π/2
    intro θ
    exact ⟨slQuarterTurn_unitVec θ, neg_slQuarterTurn_unitVec θ⟩
  · -- General phase-field Spine ↔ ChiralRing bridge
    intro m g φ i
    exact ⟨canonPhaseFlow_chiralRing_eq_directed m g φ i,
      reciprocalRingCoupling_symm m g,
      canonPhaseFlow_reciprocalRing_eq_reciprocal m g φ i⟩
  · -- Uniformly twisted state specialization
    intro m g q θ i
    have hdir := canonPhaseFlow_chiralRing_eq_directed m g (ChiralRing.twist (n := m + 1) q θ) i
    have htw := ChiralRing.directed_wave_still_frame (n := m + 1) (g : ℝ) q θ i
    have hdir_neg := canonPhaseFlow_chiralRing_eq_directed m g (ChiralRing.twist (n := m + 1) (-q) θ) i
    have htw_neg := ChiralRing.directed_wave_still_frame (n := m + 1) (g : ℝ) (-q) θ i
    have hlag_neg : ChiralRing.lag (m + 1) (-q) = -(ChiralRing.lag (m + 1) q) := by
      unfold ChiralRing.lag
      push_cast
      ring
    have hrec := canonPhaseFlow_reciprocalRing_eq_reciprocal m g (ChiralRing.twist (n := m + 1) q θ) i
    have hrec0 := ChiralRing.reciprocal_wave (n := m + 1) (g : ℝ) q θ i
    refine ⟨hdir.trans htw, ?_, hrec.trans hrec0⟩
    rw [hdir_neg, htw_neg, hlag_neg, Real.sin_neg, hdir, htw]
    ring
  · -- (b1) General velocity projections & chirality flip
    intro f_rep σ dist_val
    rw [hvel_t f_rep σ dist_val, hvel_t f_rep (-σ) dist_val, hvel_n f_rep (-σ) dist_val, hvel_n f_rep σ dist_val]
    exact ⟨rfl, rfl, fun hσ => abs_pos.mpr hσ, rfl, rfl⟩
  · -- (c1) Chiral equilibrium orbit
    intro k dist_star σ p
    dsimp only
    set dist : ℝ → ℝ := fun s => inner ℝ (p s - p_wall) n
    set s_tang : ℝ → ℝ := fun s => inner ℝ (p s - p_wall) (slQuarterTurn n)
    set f_rep : ℝ → ℝ := fun x => k * (dist_star - x)
    intro hp
    have hodes : ∀ s : ℝ, 0 ≤ s → HasDerivAt dist (k * (dist_star - dist s)) s ∧ HasDerivAt s_tang σ s := by
      intro s hs
      have hdn := hasDerivAt_inner_const_left (p_wall := p_wall) (w := n) (hp s hs)
      have hdt := hasDerivAt_inner_const_left (p_wall := p_wall) (w := slQuarterTurn n) (hp s hs)
      rw [hvel_n f_rep σ (dist s)] at hdn
      rw [hvel_t f_rep σ (dist s)] at hdt
      exact ⟨hdn, hdt⟩
    have hexp_sol : ∀ t : ℝ, 0 ≤ t → dist t - dist_star = (dist 0 - dist_star) * Real.exp (-k * t) := by
      intro t ht
      have haux : ∀ s : ℝ, 0 ≤ s → HasDerivAt (fun u => (dist u - dist_star) * Real.exp (k * u)) 0 s := by
        intro s hs
        have hdsub : HasDerivAt (fun u => dist u - dist_star) (k * (dist_star - dist s)) s :=
          (hodes s hs).1.sub_const dist_star
        have hexp : HasDerivAt (fun u => Real.exp (k * u)) (Real.exp (k * s) * k) s := by
          have hlin : HasDerivAt (fun u => k * u) k s := by
            simpa using (hasDerivAt_id s).const_mul k
          simpa [mul_comm] using hlin.exp
        have hprod := hdsub.mul hexp
        refine hprod.congr_deriv ?_
        ring
      have hconst := eq_of_hasDerivAt_zero_on_Ici haux ht
      simp only [mul_zero, Real.exp_zero, mul_one] at hconst
      calc dist t - dist_star
          = ((dist t - dist_star) * Real.exp (k * t)) * Real.exp (-(k * t)) := by
              rw [mul_assoc, ← Real.exp_add, add_neg_cancel, Real.exp_zero, mul_one]
        _ = (dist 0 - dist_star) * Real.exp (-k * t) := by
              rw [hconst, neg_mul]
    have hstang_sol : ∀ t : ℝ, 0 ≤ t → s_tang t = s_tang 0 + σ * t := by
      intro t ht
      have haux : ∀ s : ℝ, 0 ≤ s → HasDerivAt (fun u => s_tang u - σ * u) 0 s := by
        intro s hs
        have hlin : HasDerivAt (fun u => σ * u) σ s := by
          simpa using (hasDerivAt_id s).const_mul σ
        have hsub := (hodes s hs).2.fun_sub hlin
        simpa using hsub
      have hconst := eq_of_hasDerivAt_zero_on_Ici haux ht
      simp only [mul_zero, sub_zero] at hconst
      linarith
    refine ⟨hodes, ?_, ?_, ?_, ?_⟩
    · intro hinit t ht
      change dist 0 = dist_star at hinit
      have hdt : dist t = dist_star := by
        have h := hexp_sol t ht
        rw [hinit, sub_self, zero_mul] at h
        linarith
      have hp_inv : HasDerivAt p (σ • slQuarterTurn n) t := by
        have hp' : HasDerivAt p (wallVelocity f_rep n σ (dist t)) t := hp t ht
        rw [hdt] at hp'
        simpa [wallVelocity, f_rep] using hp'
      refine ⟨hdt, hp_inv, fun θ_n hn_eq => ?_⟩
      rwa [hn_eq, slQuarterTurn_unitVec θ_n] at hp_inv
    · intro t ht
      have hdiff := hexp_sol t ht
      have habs : |dist t - dist_star| = |dist 0 - dist_star| * Real.exp (-k * t) := by
        rw [hdiff, abs_mul, abs_of_pos (Real.exp_pos _)]
      exact ⟨hdiff, habs, hstang_sol t ht⟩
    · intro hk
      have hneg : Filter.Tendsto (fun t => -k * t) Filter.atTop Filter.atBot :=
        Filter.Tendsto.const_mul_atTop_of_neg (neg_lt_zero.mpr hk) Filter.tendsto_id
      have hexp0 : Filter.Tendsto (fun t => Real.exp (-k * t)) Filter.atTop (nhds 0) :=
        Real.tendsto_exp_atBot.comp hneg
      have hlim : Filter.Tendsto (fun t => dist_star + (dist 0 - dist_star) * Real.exp (-k * t))
          Filter.atTop (nhds (dist_star + (dist 0 - dist_star) * 0)) :=
        (hexp0.const_mul (dist 0 - dist_star)).const_add dist_star
      simp only [mul_zero, add_zero] at hlim
      exact hlim.congr' (Filter.eventually_atTop.mpr ⟨0, fun t ht => by linarith [hexp_sol t ht]⟩)
    · intro hk_nn hdist_star hd0 t ht
      change 0 < dist 0 at hd0
      change 0 < dist t
      have hdiff := hexp_sol t ht
      have he_pos : 0 < Real.exp (-k * t) := Real.exp_pos _
      have he_le1 : Real.exp (-k * t) ≤ 1 := Real.exp_le_one_iff.mpr (by nlinarith)
      have hconv : dist t = (1 - Real.exp (-k * t)) * dist_star + Real.exp (-k * t) * dist 0 := by linarith
      rw [hconv]
      have h1 : 0 ≤ (1 - Real.exp (-k * t)) * dist_star := mul_nonneg (by linarith) hdist_star
      have h2 : 0 < Real.exp (-k * t) * dist 0 := mul_pos he_pos hd0
      linarith
  · -- (c2) Explicit Spine ring-to-orbit linkage
    intro m g q θ c_gain i f_rep d_val
    dsimp only
    have hdir : Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0
          (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i
        = (g : ℝ) * Real.sin (ChiralRing.lag (m + 1) q) :=
      (canonPhaseFlow_chiralRing_eq_directed m g (ChiralRing.twist (n := m + 1) q θ) i).trans
        (ChiralRing.directed_wave_still_frame (n := m + 1) (g : ℝ) q θ i)
    have hrec : Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0
          (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i = 0 :=
      (canonPhaseFlow_reciprocalRing_eq_reciprocal m g (ChiralRing.twist (n := m + 1) q θ) i).trans
        (ChiralRing.reciprocal_wave (n := m + 1) (g : ℝ) q θ i)
    have hσ_rec : c_gain * Spine.canonPhaseFlow (reciprocalRingCoupling m g) 0 0
          (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i = 0 := by
      rw [hrec, mul_zero]
    have hspeed_eq : |inner ℝ (wallVelocity f_rep n
          (c_gain * Spine.canonPhaseFlow (chiralRingCoupling m g) 0 0
            (Spine.unitState (ChiralRing.twist (n := m + 1) q θ)) i) d_val) (slQuarterTurn n)|
        = |c_gain * (g : ℝ) * Real.sin (ChiralRing.lag (m + 1) q)| := by
      rw [hvel_t, hdir, mul_assoc]
    refine ⟨hspeed_eq, ?_, hσ_rec, ?_, ?_⟩
    · intro hc hg hsin
      rw [hspeed_eq]
      exact abs_pos.mpr (mul_ne_zero (mul_ne_zero hc hg.ne') hsin)
    · rw [hσ_rec, hvel_t]
    · intro p hp t ht
      rw [hσ_rec] at hp
      exact hstall f_rep p hp t ht

end WhiskerChiralWallFollowing

/-! ============================================================================
    SECTION 4 — PROCRUSTES GAUGE TRANSPORT OPTIMALITY & NON-COMMUTATIVITY
    ============================================================================ -/

section ProcrustesGaugeNoncommutativity

/-- Symmetric 2-site unit-total-weight `Coupling (Fin 2)` with off-diagonal weight `1/2`, so
`MotherPrimitive.motherEnergy (Spine.Kr procrustesBondCoupling) R ![V, U] = -Re Tr(Vᴴ R U)`. -/
noncomputable def procrustesBondCoupling : Coupling (Fin 2) :=
  ![![0, ⟨1 / 2, by norm_num⟩], ![⟨1 / 2, by norm_num⟩, 0]]

/-- Zero-padded complex embedding of a real rectangular matrix `X : Matrix (Fin D) (Fin N) ℝ`
into the top-right `D × N` block (`rows < D`, `cols ≥ D`) of `Matrix (Fin (D + N)) (Fin (D + N)) ℂ`. -/
def embedRectToComplex {D N : ℕ} (X : Matrix (Fin D) (Fin N) ℝ) :
    Matrix (Fin (D + N)) (Fin (D + N)) ℂ :=
  Matrix.of fun i j =>
    if hi : i.val < D then
      if hj : D ≤ j.val then (X ⟨i.val, hi⟩ ⟨j.val - D, by omega⟩ : ℂ) else 0
    else 0

/-- Block-diagonal unitary embedding `diag(R, I_N)` of `R : Matrix (Fin D) (Fin D) ℝ` into
`Matrix (Fin (D + N)) (Fin (D + N)) ℂ`. -/
def embedOrthToComplex {D N : ℕ} (R : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin (D + N)) (Fin (D + N)) ℂ :=
  Matrix.of fun i j =>
    if hi : i.val < D then
      if hj : j.val < D then (R ⟨i.val, hi⟩ ⟨j.val, hj⟩ : ℂ) else 0
    else if i = j then 1 else 0

/-- Reciprocal 2-site gauge connection carrying `embedOrthToComplex R` on `(0, 1)` and its
adjoint on `(1, 0)`. -/
noncomputable def procrustesConn {D N : ℕ} (R : Matrix (Fin D) (Fin D) ℝ) :
    Fin 2 → Fin 2 → Matrix (Fin (D + N)) (Fin (D + N)) ℂ :=
  fun i j =>
    if i = 0 ∧ j = 1 then embedOrthToComplex (N := N) R
    else if i = 1 ∧ j = 0 then (embedOrthToComplex (N := N) R)ᴴ
    else 1

/-- 2D planar rotation matrix `rot2D θ ∈ SO(2)`. -/
noncomputable def rot2D (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos θ, -Real.sin θ; Real.sin θ, Real.cos θ]

/-- Single-column `D × 1` matrix carrying a real state vector `v : Fin D → ℝ`. -/
def colVec {D : ℕ} (v : Fin D → ℝ) : Matrix (Fin D) (Fin 1) ℝ :=
  Matrix.of fun i _ => v i

/-- Elementary 90-degree rotation in the `(0, 1)` plane (proper orthogonal in `SO(D)` for `3 ≤ D`). -/
def gaugeRot01 (D : ℕ) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of fun i j =>
    if i.val = 0 ∧ j.val = 1 then -1
    else if i.val = 1 ∧ j.val = 0 then 1
    else if i.val ≥ 2 ∧ i = j then 1
    else 0

/-- Elementary 90-degree rotation in the `(1, 2)` plane (proper orthogonal in `SO(D)` for `3 ≤ D`). -/
def gaugeRot12 (D : ℕ) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of fun i j =>
    if i.val = 1 ∧ j.val = 2 then -1
    else if i.val = 2 ∧ j.val = 1 then 1
    else if (i.val = 0 ∨ i.val ≥ 3) ∧ i = j then 1
    else 0

private lemma embedOrthToComplex_conjTranspose {D N : ℕ} (R : Matrix (Fin D) (Fin D) ℝ) :
    (embedOrthToComplex (N := N) R)ᴴ = embedOrthToComplex (N := N) Rᵀ := by
  ext i j
  simp only [Matrix.conjTranspose_apply, embedOrthToComplex, Matrix.of_apply, Matrix.transpose_apply]
  by_cases hi : i.val < D <;> by_cases hj : j.val < D
  · simp [hi, hj]
  · simp [hi, hj]
    intro hji
    subst hji
    exact absurd hi hj
  · simp [hi, hj]
    intro hij
    subst hij
    exact absurd hj hi
  · simp [hi, hj, eq_comm]

private lemma procrustesConn_reciprocal {D N : ℕ} (R : Matrix (Fin D) (Fin D) ℝ)
    (i j : Fin 2) :
    procrustesConn (N := N) R j i = (procrustesConn (N := N) R i j)ᴴ := by
  fin_cases i <;> fin_cases j <;> simp [procrustesConn]

private lemma embedOrthToComplex_unitary {D N : ℕ} {R : Matrix (Fin D) (Fin D) ℝ}
    (hR : IsOrthogonal R) :
    (embedOrthToComplex (N := N) R)ᴴ * embedOrthToComplex (N := N) R = 1 ∧
    embedOrthToComplex (N := N) R * (embedOrthToComplex (N := N) R)ᴴ = 1 := by
  have hmul_orth : ∀ A B : Matrix (Fin D) (Fin D) ℝ, A * B = 1 →
      embedOrthToComplex (N := N) A * embedOrthToComplex (N := N) B = 1 := by
    intro A B hAB
    ext i j
    rw [Matrix.mul_apply, Matrix.one_apply]
    by_cases hi : i.val < D
    · by_cases hj : j.val < D
      · have hsum : (∑ k : Fin (D + N), embedOrthToComplex (N := N) A i k *
            embedOrthToComplex (N := N) B k j)
            = ∑ k : Fin D, (A ⟨i.val, hi⟩ k : ℂ) * (B k ⟨j.val, hj⟩ : ℂ) := by
          rw [Fin.sum_univ_add]
          have hright : ∑ k : Fin N, embedOrthToComplex (N := N) A i (Fin.natAdd D k) *
              embedOrthToComplex (N := N) B (Fin.natAdd D k) j = 0 := by
            refine Finset.sum_eq_zero fun k _ => ?_
            simp [embedOrthToComplex, hi]
          rw [hright, add_zero]
          refine Finset.sum_congr rfl fun k _ => ?_
          simp [embedOrthToComplex, hi, hj]
        rw [hsum]
        have hentry := congrArg (fun M : Matrix (Fin D) (Fin D) ℝ => M ⟨i.val, hi⟩ ⟨j.val, hj⟩) hAB
        simp only [Matrix.mul_apply, Matrix.one_apply] at hentry
        have hcast : (∑ k : Fin D, (A ⟨i.val, hi⟩ k : ℂ) * (B k ⟨j.val, hj⟩ : ℂ))
            = ((∑ k : Fin D, A ⟨i.val, hi⟩ k * B k ⟨j.val, hj⟩ : ℝ) : ℂ) := by
          push_cast; rfl
        rw [hcast, hentry]
        by_cases hij : i = j
        · subst hij; simp
        · have hne : (⟨i.val, hi⟩ : Fin D) ≠ ⟨j.val, hj⟩ :=
            fun h => hij (Fin.ext (congrArg (Fin.val (n := D)) h))
          simp [hij, hne]
      · have hne : i ≠ j := fun h => hj (h ▸ hi)
        rw [if_neg hne]
        refine Finset.sum_eq_zero fun k _ => ?_
        by_cases hk : k.val < D
        · simp [embedOrthToComplex, hi, hj, hk]
        · simp [embedOrthToComplex, hi, hk]
    · rw [Finset.sum_eq_single i]
      · by_cases hij : i = j
        · subst hij; simp [embedOrthToComplex, hi]
        · simp [embedOrthToComplex, hi, hij]
      · intro k _ hki
        have hne : i ≠ k := hki.symm
        simp [embedOrthToComplex, hi, hne]
      · intro hmem; exact absurd (Finset.mem_univ i) hmem
  rw [embedOrthToComplex_conjTranspose]
  exact ⟨hmul_orth Rᵀ R hR.1, hmul_orth R Rᵀ hR.2⟩

private lemma trace_embedRect_eq {D N : ℕ} (U V : Matrix (Fin D) (Fin N) ℝ)
    (R : Matrix (Fin D) (Fin D) ℝ) :
    (Matrix.trace ((embedRectToComplex V)ᴴ * embedOrthToComplex (N := N) R * embedRectToComplex U)).re
      = Matrix.trace (Rᵀ * (V * Uᵀ)) := by
  have htr_c : Matrix.trace ((embedRectToComplex V)ᴴ * embedOrthToComplex (N := N) R * embedRectToComplex U)
      = ((Matrix.trace (Rᵀ * (V * Uᵀ)) : ℝ) : ℂ) := by
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply,
      Matrix.transpose_apply]
    rw [Fin.sum_univ_add]
    have hleft_j : ∑ j : Fin D, ∑ k : Fin (D + N),
        (∑ l : Fin (D + N), star (embedRectToComplex V l (Fin.castAdd N j)) *
          embedOrthToComplex (N := N) R l k) *
        embedRectToComplex U k (Fin.castAdd N j) = 0 := by
      refine Finset.sum_eq_zero fun j _ => Finset.sum_eq_zero fun k _ => ?_
      by_cases hk : k.val < D <;> simp [embedRectToComplex, hk]
    rw [hleft_j, zero_add]
    have hright_j : (∑ j : Fin N, ∑ k : Fin (D + N),
        (∑ l : Fin (D + N), star (embedRectToComplex V l (Fin.natAdd D j)) *
          embedOrthToComplex (N := N) R l k) *
        embedRectToComplex U k (Fin.natAdd D j))
        = ∑ j : Fin N, ∑ b : Fin D, ∑ a : Fin D,
            (V a j : ℂ) * (R a b : ℂ) * (U b j : ℂ) := by
      refine Finset.sum_congr rfl fun j _ => ?_
      have hj : D ≤ (Fin.natAdd D j).val := Nat.le_add_right D j.val
      have hj_sub : (⟨(Fin.natAdd D j).val - D, by omega⟩ : Fin N) = j := by
        ext; simp
      rw [Fin.sum_univ_add]
      have hright_k : ∑ k : Fin N,
          (∑ l : Fin (D + N), star (embedRectToComplex V l (Fin.natAdd D j)) *
            embedOrthToComplex (N := N) R l (Fin.natAdd D k)) *
          embedRectToComplex U (Fin.natAdd D k) (Fin.natAdd D j) = 0 := by
        refine Finset.sum_eq_zero fun k _ => ?_
        simp [embedRectToComplex]
      rw [hright_k, add_zero]
      refine Finset.sum_congr rfl fun b _ => ?_
      have hb : (Fin.castAdd N b).val < D := b.isLt
      rw [Fin.sum_univ_add]
      have hright_l : ∑ l : Fin N, star (embedRectToComplex V (Fin.natAdd D l) (Fin.natAdd D j)) *
          embedOrthToComplex (N := N) R (Fin.natAdd D l) (Fin.castAdd N b) = 0 := by
        refine Finset.sum_eq_zero fun l _ => ?_
        simp [embedRectToComplex]
      rw [hright_l, add_zero, Finset.sum_mul]
      refine Finset.sum_congr rfl fun a _ => ?_
      have ha : (Fin.castAdd N a).val < D := a.isLt
      simp only [embedRectToComplex, embedOrthToComplex, Matrix.of_apply, dif_pos ha, dif_pos hb,
        dif_pos hj, hj_sub, RCLike.star_def, Complex.conj_ofReal]
      rfl
    rw [hright_j]
    have hrhs : ((∑ b : Fin D, ∑ a : Fin D, R a b * ∑ j : Fin N, V a j * U b j : ℝ) : ℂ)
        = ∑ j : Fin N, ∑ b : Fin D, ∑ a : Fin D, (V a j : ℂ) * (R a b : ℂ) * (U b j : ℂ) := by
      push_cast
      trans (∑ b : Fin D, ∑ j : Fin N, ∑ a : Fin D, (V a j : ℂ) * (R a b : ℂ) * (U b j : ℂ))
      · refine Finset.sum_congr rfl fun b _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun a _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by ring
      · exact Finset.sum_comm
    exact hrhs.symm
  rw [htr_c, Complex.ofReal_re]

private lemma motherEnergy_procrustes_eq {D N : ℕ} (U V : Matrix (Fin D) (Fin N) ℝ)
    (R : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) R)
      ![embedRectToComplex V, embedRectToComplex U]
      = -Matrix.trace (Rᵀ * (V * Uᵀ)) := by
  unfold motherEnergy Spine.Kr procrustesBondCoupling
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
    NNReal.coe_zero, zero_mul, zero_add, add_zero]
  have h01 : procrustesConn (N := N) R 0 1 = embedOrthToComplex (N := N) R := by
    simp [procrustesConn]
  have h10 : procrustesConn (N := N) R 1 0 = (embedOrthToComplex (N := N) R)ᴴ := by
    simp [procrustesConn]
  have hsymm := motherEnergy_bond_symm ![embedRectToComplex V, embedRectToComplex U]
    (procrustesConn (N := N) R) (procrustesConn_reciprocal (N := N) R) 0 1
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at hsymm
  rw [← hsymm, h01, trace_embedRect_eq U V R]
  change -((1 / 2 : ℝ) * Matrix.trace (Rᵀ * (V * Uᵀ)) + (1 / 2 : ℝ) * Matrix.trace (Rᵀ * (V * Uᵀ))) = _
  ring

private lemma frobSq_transpose_eq {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq Xᵀ = frobSq X := by
  unfold frobSq
  rw [Finset.sum_comm]
  rfl

private lemma frobSq_left_orth_sub {D N : ℕ} (U V : Matrix (Fin D) (Fin N) ℝ)
    {R : Matrix (Fin D) (Fin D) ℝ} (hR : IsOrthogonal R) :
    frobSq (R * U - V) = frobSq U + frobSq V - 2 * Matrix.trace (Rᵀ * (V * Uᵀ)) := by
  have htr : frobSq (R * U - V) = frobSq (Uᵀ * Rᵀ - Vᵀ) := by
    rw [← frobSq_transpose_eq (R * U - V)]
    simp [Matrix.transpose_sub, Matrix.transpose_mul]
  rw [htr, frobSq_sub_eq_add_sub_two_trace Uᵀ Vᵀ hR, frobSq_transpose_eq U, frobSq_transpose_eq V,
    Matrix.transpose_transpose]

private lemma rot2D_comm (α β : ℝ) : rot2D α * rot2D β = rot2D β * rot2D α := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [rot2D, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

private lemma rot2D_orth_det (θ : ℝ) : IsOrthogonal (rot2D θ) ∧ (rot2D θ).det = 1 := by
  constructor
  · rw [isOrthogonal_iff_transpose_mul_self]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [rot2D, Matrix.mul_apply, Fin.sum_univ_two]
    · nlinarith [Real.cos_sq_add_sin_sq θ]
    · ring
    · ring
    · nlinarith [Real.cos_sq_add_sin_sq θ]
  · rw [Matrix.det_fin_two]
    simp [rot2D]
    nlinarith [Real.cos_sq_add_sin_sq θ]

private lemma relChain_eq_of_perm {Tok : Type*} {D : ℕ}
    (R : Tok → Matrix (Fin D) (Fin D) ℝ)
    (hcomm : ∀ a b : Tok, R a * R b = R b * R a)
    {w₁ w₂ : List Tok} (hperm : w₁.Perm w₂) :
    relChain R w₁ = relChain R w₂ := by
  induction hperm with
  | nil => rfl
  | cons x _ ih => simp only [relChain, ih]
  | swap x y l => simp only [relChain, ← Matrix.mul_assoc, hcomm y x]
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

private lemma trace_colVec_eq_dotProduct {D : ℕ} (u v : Fin D → ℝ)
    (R : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Rᵀ * (colVec v * (colVec u)ᵀ)) = dotProduct v (R *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => by ring

private lemma gaugeRot01_det {D : ℕ} (hD : 3 ≤ D) : (gaugeRot01 D).det = 1 := by
  set i0 : Fin D := ⟨0, by omega⟩
  set i1 : Fin D := ⟨1, by omega⟩
  have h01 : i0 ≠ i1 := by intro h; have := congrArg Fin.val h; simp [i0, i1] at this
  set σ : Equiv.Perm (Fin D) := Equiv.swap i0 i1
  set d : Fin D → ℝ := fun j => if j = i1 then -1 else 1
  have hfac : gaugeRot01 D = (1 : Matrix (Fin D) (Fin D) ℝ).submatrix σ id * Matrix.diagonal d := by
    ext i j
    rw [Matrix.mul_diagonal, Matrix.submatrix_apply, id_eq, Matrix.one_apply]
    have hi_cases : i = i0 ∨ i = i1 ∨ 2 ≤ i.val := by
      by_cases h0 : i.val = 0
      · left; exact Fin.ext h0
      · by_cases h1 : i.val = 1
        · right; left; exact Fin.ext h1
        · right; right; omega
    rcases hi_cases with rfl | rfl | hi2
    · have hσ : σ i0 = i1 := Equiv.swap_apply_left i0 i1
      rw [hσ]
      by_cases hj : j = i1
      · subst hj; simp [gaugeRot01, i0, i1, d]
      · have hj1 : j.val ≠ 1 := fun h => hj (Fin.ext h)
        simp [gaugeRot01, i0, i1, hj1, Ne.symm hj]
    · have hσ : σ i1 = i0 := Equiv.swap_apply_right i0 i1
      rw [hσ]
      by_cases hj : j = i0
      · subst hj; simp [gaugeRot01, i0, i1, d, h01]
      · have hj0 : j.val ≠ 0 := fun h => hj (Fin.ext h)
        simp [gaugeRot01, i0, i1, hj0, Ne.symm hj]
    · have hi0 : i ≠ i0 := fun h => by subst h; simp [i0] at hi2
      have hi1 : i ≠ i1 := fun h => by subst h; simp [i1] at hi2
      have hσ : σ i = i := Equiv.swap_apply_of_ne_of_ne hi0 hi1
      rw [hσ]
      have h0' : i.val ≠ 0 := by omega
      have h1' : i.val ≠ 1 := by omega
      by_cases hij : i = j
      · subst hij; simp [gaugeRot01, hi2, h0', h1', d, hi1]
      · simp [gaugeRot01, hi2, h0', h1', hij]
  rw [hfac, Matrix.det_mul, Matrix.det_permute σ 1, Matrix.det_one, mul_one, Matrix.det_diagonal]
  have hsign : ((Equiv.Perm.sign σ : ℤ) : ℝ) = -1 := by
    rw [Equiv.Perm.sign_swap h01]
    norm_num
  have hprod : (∏ j : Fin D, d j) = -1 := by
    rw [Finset.prod_eq_single i1]
    · simp [d]
    · intro j _ hj; simp [d, hj]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  rw [hsign, hprod]
  norm_num

private lemma gaugeRot12_det {D : ℕ} (hD : 3 ≤ D) : (gaugeRot12 D).det = 1 := by
  set i1 : Fin D := ⟨1, by omega⟩
  set i2 : Fin D := ⟨2, by omega⟩
  have h12 : i1 ≠ i2 := by intro h; have := congrArg Fin.val h; simp [i1, i2] at this
  set σ : Equiv.Perm (Fin D) := Equiv.swap i1 i2
  set d : Fin D → ℝ := fun j => if j = i2 then -1 else 1
  have hfac : gaugeRot12 D = (1 : Matrix (Fin D) (Fin D) ℝ).submatrix σ id * Matrix.diagonal d := by
    ext i j
    rw [Matrix.mul_diagonal, Matrix.submatrix_apply, id_eq, Matrix.one_apply]
    have hi_cases : i = i1 ∨ i = i2 ∨ (i.val = 0 ∨ 3 ≤ i.val) := by
      by_cases h1 : i.val = 1
      · left; exact Fin.ext h1
      · by_cases h2 : i.val = 2
        · right; left; exact Fin.ext h2
        · right; right; omega
    rcases hi_cases with rfl | rfl | hirest
    · have hσ : σ i1 = i2 := Equiv.swap_apply_left i1 i2
      rw [hσ]
      by_cases hj : j = i2
      · subst hj; simp [gaugeRot12, i1, i2, d]
      · have hj2 : j.val ≠ 2 := fun h => hj (Fin.ext h)
        simp [gaugeRot12, i1, i2, hj2, Ne.symm hj]
    · have hσ : σ i2 = i1 := Equiv.swap_apply_right i1 i2
      rw [hσ]
      by_cases hj : j = i1
      · subst hj; simp [gaugeRot12, i1, i2, d, h12]
      · have hj1 : j.val ≠ 1 := fun h => hj (Fin.ext h)
        simp [gaugeRot12, i1, i2, hj1, Ne.symm hj]
    · have hi1 : i ≠ i1 := fun h => by subst h; simp [i1] at hirest
      have hi2 : i ≠ i2 := fun h => by subst h; simp [i2] at hirest
      have hσ : σ i = i := Equiv.swap_apply_of_ne_of_ne hi1 hi2
      rw [hσ]
      have h1' : i.val ≠ 1 := by omega
      have h2' : i.val ≠ 2 := by omega
      by_cases hij : i = j
      · subst hij; simp [gaugeRot12, hirest, h1', h2', d, hi2]
      · simp [gaugeRot12, hirest, h1', h2', hij]
  rw [hfac, Matrix.det_mul, Matrix.det_permute σ 1, Matrix.det_one, mul_one, Matrix.det_diagonal]
  have hsign : ((Equiv.Perm.sign σ : ℤ) : ℝ) = -1 := by
    rw [Equiv.Perm.sign_swap h12]
    norm_num
  have hprod : (∏ j : Fin D, d j) = -1 := by
    rw [Finset.prod_eq_single i2]
    · simp [d]
    · intro j _ hj; simp [d, hj]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  rw [hsign, hprod]
  norm_num

private lemma gaugeRot01_orth {D : ℕ} (hD : 3 ≤ D) : IsOrthogonal (gaugeRot01 D) := by
  rw [isOrthogonal_iff_transpose_mul_self]
  ext i j
  rw [Matrix.mul_apply, Matrix.one_apply]
  have hi_cases : i.val = 0 ∨ i.val = 1 ∨ 2 ≤ i.val := by omega
  rcases hi_cases with h0 | h1 | h2
  · rw [Finset.sum_eq_single (⟨1, by omega⟩ : Fin D)]
    · by_cases hij : i = j
      · subst hij; simp [gaugeRot01, h0]
      · have hj0 : j.val ≠ 0 := fun h => hij (Fin.ext (by omega))
        simp [gaugeRot01, h0, hij, hj0]
    · intro k _ hk
      have hk1 : k.val ≠ 1 := fun h => hk (Fin.ext h)
      have hki : ¬ (2 ≤ k.val ∧ k = i) := fun ⟨h2, heq⟩ => by subst heq; omega
      simp [gaugeRot01, h0, hk1, hki]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  · rw [Finset.sum_eq_single (⟨0, by omega⟩ : Fin D)]
    · by_cases hij : i = j
      · subst hij; simp [gaugeRot01, h1]
      · have hj1 : j.val ≠ 1 := fun h => hij (Fin.ext (by omega))
        simp [gaugeRot01, h1, hij, hj1]
    · intro k _ hk
      have hk0 : k.val ≠ 0 := fun h => hk (Fin.ext h)
      have hki : ¬ (2 ≤ k.val ∧ k = i) := fun ⟨h2, heq⟩ => by subst heq; omega
      simp [gaugeRot01, h1, hk0, hki]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  · rw [Finset.sum_eq_single i]
    · by_cases hij : i = j
      · subst hij
        have h0' : i.val ≠ 0 := by omega
        have h1' : i.val ≠ 1 := by omega
        simp [gaugeRot01, h2, h0', h1']
      · have h0' : i.val ≠ 0 := by omega
        have h1' : i.val ≠ 1 := by omega
        simp [gaugeRot01, h2, h0', h1', hij]
    · intro k _ hki
      have h0' : i.val ≠ 0 := by omega
      have h1' : i.val ≠ 1 := by omega
      have hne : k ≠ i := hki
      by_cases hk0 : k.val = 0
      · simp [gaugeRot01, h0', h1', hk0, hne]
      · by_cases hk1 : k.val = 1
        · simp [gaugeRot01, h0', h1', hk1, hne]
        · simp [gaugeRot01, h0', h1', hk0, hk1, hne]
    · intro hm; exact absurd (Finset.mem_univ _) hm

private lemma gaugeRot12_orth {D : ℕ} (hD : 3 ≤ D) : IsOrthogonal (gaugeRot12 D) := by
  rw [isOrthogonal_iff_transpose_mul_self]
  ext i j
  rw [Matrix.mul_apply, Matrix.one_apply]
  have hi_cases : i.val = 1 ∨ i.val = 2 ∨ (i.val = 0 ∨ 3 ≤ i.val) := by omega
  rcases hi_cases with h1 | h2 | hrest
  · rw [Finset.sum_eq_single (⟨2, by omega⟩ : Fin D)]
    · by_cases hij : i = j
      · subst hij; simp [gaugeRot12, h1]
      · have hj1 : j.val ≠ 1 := fun h => hij (Fin.ext (by omega))
        simp [gaugeRot12, h1, hij, hj1]
    · intro k _ hk
      have hk2 : k.val ≠ 2 := fun h => hk (Fin.ext h)
      have hki : ¬ ((k.val = 0 ∨ 3 ≤ k.val) ∧ k = i) := fun ⟨hr, heq⟩ => by subst heq; omega
      simp [gaugeRot12, h1, hk2, hki]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  · rw [Finset.sum_eq_single (⟨1, by omega⟩ : Fin D)]
    · by_cases hij : i = j
      · subst hij; simp [gaugeRot12, h2]
      · have hj2 : j.val ≠ 2 := fun h => hij (Fin.ext (by omega))
        simp [gaugeRot12, h2, hij, hj2]
    · intro k _ hk
      have hk1 : k.val ≠ 1 := fun h => hk (Fin.ext h)
      have hki : ¬ ((k.val = 0 ∨ 3 ≤ k.val) ∧ k = i) := fun ⟨hr, heq⟩ => by subst heq; omega
      simp [gaugeRot12, h2, hk1, hki]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  · rw [Finset.sum_eq_single i]
    · by_cases hij : i = j
      · subst hij
        have h1' : i.val ≠ 1 := by omega
        have h2' : i.val ≠ 2 := by omega
        simp [gaugeRot12, hrest, h1', h2']
      · have h1' : i.val ≠ 1 := by omega
        have h2' : i.val ≠ 2 := by omega
        simp [gaugeRot12, hrest, h1', h2', hij]
    · intro k _ hki
      have h1' : i.val ≠ 1 := by omega
      have h2' : i.val ≠ 2 := by omega
      have hne : k ≠ i := hki
      by_cases hk1 : k.val = 1
      · simp [gaugeRot12, h1', h2', hk1, hne]
      · by_cases hk2 : k.val = 2
        · simp [gaugeRot12, h1', h2', hk2, hne]
        · simp [gaugeRot12, h1', h2', hk1, hk2, hne]
    · intro hm; exact absurd (Finset.mem_univ _) hm

private lemma gaugeRot_noncomm_witness {D : ℕ} (hD : 3 ≤ D) :
    let e0 : Fin D → ℝ := Pi.single (⟨0, by omega⟩ : Fin D) 1
    let R_subj := gaugeRot01 D
    let R_verb := gaugeRot12 D
    IsOrthogonal R_subj ∧
    IsOrthogonal R_verb ∧
    euclidNorm e0 = 1 ∧
    (R_verb * R_subj) *ᵥ e0 ≠ (R_subj * R_verb) *ᵥ e0 ∧
    euclidNorm ((R_verb * R_subj) *ᵥ e0 - (R_subj * R_verb) *ᵥ e0) = Real.sqrt 2 ∧
    dotProduct ((R_verb * R_subj) *ᵥ e0) ((R_verb * R_subj) *ᵥ e0) = 1 ∧
    dotProduct ((R_verb * R_subj) *ᵥ e0) ((R_subj * R_verb) *ᵥ e0) = 0 := by
  dsimp only
  set i0 : Fin D := ⟨0, by omega⟩
  set i1 : Fin D := ⟨1, by omega⟩
  set i2 : Fin D := ⟨2, by omega⟩
  set e0 : Fin D → ℝ := Pi.single i0 1
  set e1 : Fin D → ℝ := Pi.single i1 1
  set e2 : Fin D → ℝ := Pi.single i2 1
  have h10 : i1 ≠ i0 := by intro h; have := congrArg Fin.val h; simp [i0, i1] at this
  have h20 : i2 ≠ i0 := by intro h; have := congrArg Fin.val h; simp [i0, i2] at this
  have h21 : i2 ≠ i1 := by intro h; have := congrArg Fin.val h; simp [i1, i2] at this
  have he0_norm : euclidNorm e0 = 1 := by
    unfold euclidNorm dotProduct
    rw [Finset.sum_eq_single i0]
    · simp [e0]
    · intro j _ hj; simp [e0, Pi.single_eq_of_ne hj]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  have hmul_single : ∀ (M : Matrix (Fin D) (Fin D) ℝ) (c : Fin D),
      M *ᵥ Pi.single c (1 : ℝ) = fun r => M r c := by
    intro M c
    ext r
    simp only [Matrix.mulVec, dotProduct]
    rw [Finset.sum_eq_single c]
    · simp
    · intro j _ hj; simp [Pi.single_eq_of_ne hj]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  have hR01_e0 : gaugeRot01 D *ᵥ e0 = e1 := by
    rw [hmul_single]
    ext r
    by_cases hr1 : r = i1
    · subst hr1; simp [gaugeRot01, i0, i1, e1]
    · have hr1v : r.val ≠ 1 := fun h => hr1 (Fin.ext h)
      have hri0 : r ≠ i0 → r.val ≠ 0 := fun h hv => h (Fin.ext hv)
      by_cases hr0 : r = i0
      · subst hr0; simp [gaugeRot01, i0, e1, h10.symm]
      · have hne0 : r.val ≠ 0 := hri0 hr0
        simp [gaugeRot01, i0, e1, hr1, hr1v, hne0, hr0]
  have hR12_e0 : gaugeRot12 D *ᵥ e0 = e0 := by
    rw [hmul_single]
    ext r
    by_cases hr0 : r = i0
    · subst hr0; simp [gaugeRot12, i0, e0]
    · simp [gaugeRot12, i0, e0, hr0]
  have hR12_e1 : gaugeRot12 D *ᵥ e1 = e2 := by
    rw [hmul_single]
    ext r
    by_cases hr2 : r = i2
    · subst hr2; simp [gaugeRot12, i1, i2, e2]
    · have hr2v : r.val ≠ 2 := fun h => hr2 (Fin.ext h)
      by_cases hr1 : r = i1
      · subst hr1; simp [gaugeRot12, i1, e2, h21.symm]
      · simp [gaugeRot12, i1, e2, hr2, hr2v, hr1]
  have hvs : (gaugeRot12 D * gaugeRot01 D) *ᵥ e0 = e2 := by
    rw [← Matrix.mulVec_mulVec, hR01_e0, hR12_e1]
  have hsv : (gaugeRot01 D * gaugeRot12 D) *ᵥ e0 = e1 := by
    rw [← Matrix.mulVec_mulVec, hR12_e0, hR01_e0]
  have hne : (gaugeRot12 D * gaugeRot01 D) *ᵥ e0 ≠ (gaugeRot01 D * gaugeRot12 D) *ᵥ e0 := by
    rw [hvs, hsv]
    intro heq
    have hval := congrFun heq i2
    simp [e2, e1, h21] at hval
  have hdist : euclidNorm ((gaugeRot12 D * gaugeRot01 D) *ᵥ e0 - (gaugeRot01 D * gaugeRot12 D) *ᵥ e0)
      = Real.sqrt 2 := by
    rw [hvs, hsv]
    unfold euclidNorm dotProduct
    congr 1
    have hsum : ∑ j : Fin D, (e2 j - e1 j) * (e2 j - e1 j) = 2 := by
      have hsplit : ∑ j : Fin D, (e2 j - e1 j) * (e2 j - e1 j)
          = ∑ j ∈ ({i2, i1} : Finset (Fin D)), (e2 j - e1 j) * (e2 j - e1 j) := by
        symm
        refine Finset.sum_subset (Finset.subset_univ _) fun j _ hj => ?_
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hj
        simp [e2, e1, Pi.single_eq_of_ne hj.1, Pi.single_eq_of_ne hj.2]
      rw [hsplit, Finset.sum_pair h21]
      simp [e2, e1, Pi.single_eq_of_ne h21, Pi.single_eq_of_ne h21.symm]
      norm_num
    exact hsum
  have he2_dot : dotProduct ((gaugeRot12 D * gaugeRot01 D) *ᵥ e0) ((gaugeRot12 D * gaugeRot01 D) *ᵥ e0) = 1 := by
    rw [hvs]
    unfold dotProduct
    rw [Finset.sum_eq_single i2]
    · simp [e2]
    · intro j _ hj; simp [e2, Pi.single_eq_of_ne hj]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  have he2_e1 : dotProduct ((gaugeRot12 D * gaugeRot01 D) *ᵥ e0) ((gaugeRot01 D * gaugeRot12 D) *ᵥ e0) = 0 := by
    rw [hvs, hsv]
    unfold dotProduct
    refine Finset.sum_eq_zero fun j _ => ?_
    by_cases hj : j = i2
    · subst hj; simp [e2, e1, Pi.single_eq_of_ne h21]
    · simp [e2, Pi.single_eq_of_ne hj]
  exact ⟨gaugeRot01_orth hD, gaugeRot12_orth hD, he0_norm, hne, hdist, he2_dot, he2_e1⟩

/-- **THEOREM 4 (PROCRUSTES GAUGE TRANSPORT OPTIMALITY ON `MotherPrimitive` & NON-COMMUTATIVE ROLE SEPARATION).**
Bridges `PlatonicProcrustes` to `MotherPrimitive.motherEnergy` (on the symmetric 2-site
`Coupling (Fin 2)` `procrustesBondCoupling`) and proves exact non-commutative `SO(D)` role
separation vs. abelian multi-token permutation collapse directly on `MotherPrimitive.motherEnergy`:
1. **(a) Exact Frobenius–MotherSpine equivalence & SVD global optimality over `O(D)`:**
   For ANY `D, N : ℕ` and context matrices `U, V : Matrix (Fin D) (Fin N) ℝ`:
   - for EVERY `R : Matrix (Fin D) (Fin D) ℝ`, `procrustesConn R` is reciprocal (`R_ji = R_ijᴴ`) and
     `motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn R) ![embedRectToComplex V, embedRectToComplex U] = -Matrix.trace (Rᵀ * (V * Uᵀ))`;
   - for EVERY orthogonal `R ∈ O(D)`, `embedOrthToComplex R` is two-sided unitary (`Uᴴ U = 1 ∧ U Uᴴ = 1`) and
     `frobSq (R * U - V) = frobSq U + frobSq V - 2 * Matrix.trace (Rᵀ * (V * Uᵀ)) = frobSq U + frobSq V + 2 * motherEnergy ...`;
   - there exist orthogonal `P, Q ∈ O(D)` and singular values `σ ≥ 0` with
     `V * Uᵀ = P * Matrix.diagonal σ * Qᵀ` such that `R* := P * Qᵀ ∈ O(D)` attains
     `Matrix.trace (R*ᵀ * (V * Uᵀ)) = Matrix.trace (Matrix.diagonal σ) = ∑ k, σ k`,
     `motherEnergy ... R* ... = -Matrix.trace (Matrix.diagonal σ) = -(∑ k, σ k)`, and globally maximizes
     `Matrix.trace (Rᵀ * (V * Uᵀ))` while minimizing BOTH `frobSq (R * U - V)` and `motherEnergy` over ALL `R ∈ O(D)`;
2. **(b) Exact non-commutative `SO(D)` role separation (`D ≥ 3`) vs. abelian multi-token permutation collapse (on `MotherPrimitive.motherEnergy`):**
   - for EVERY `D ≥ 3`, the explicit proper orthogonal operators `R_subj := gaugeRot01 D` and
     `R_verb := gaugeRot12 D` (`IsOrthogonal` AND `det = 1`) and unit state `z₀ := Pi.single 0 1`
     (`euclidNorm z₀ = 1`) satisfy `(R_verb * R_subj) *ᵥ z₀ ≠ (R_subj * R_verb) *ᵥ z₀` with exact
     quantitative separation `euclidNorm ((R_verb * R_subj) *ᵥ z₀ - (R_subj * R_verb) *ᵥ z₀) = Real.sqrt 2 > 0`,
     AND on the 1-column context pair `(U_col := colVec z₀, V_col := colVec ((R_verb * R_subj) *ᵥ z₀))`,
     `motherEnergy` is `-1` for `R_verb * R_subj` vs `0` for `R_subj * R_verb` (strict `+1` Spine energy gap!);
   - for EVERY pairwise-commuting operator family `R : Tok → Matrix (Fin D) (Fin D) ℝ` (`Tok : Type`)
     and ANY token permutation `w₁.Perm w₂`, `relChain R w₁ = relChain R w₂` (zero vector difference AND
     identically zero `MotherPrimitive.motherEnergy` difference across ALL context pairs `U, V`),
     instantiated for all diagonal scaling families and all planar proper rotations `rot2D θ ∈ SO(2)`
     (with kernel-checked `IsOrthogonal (rot2D θ) ∧ (rot2D θ).det = 1`), and separately for all
     `U(1)` complex phase product families (`List.prod` over `ℂ`). -/
theorem procrustes_gauge_transport_exact_optimality_and_noncommutativity :
    -- (a) Exact MotherSpine ↔ Frobenius Procrustes optimality over O(D)
    (∀ {D N : ℕ} (U V : Matrix (Fin D) (Fin N) ℝ),
      (∀ (R : Matrix (Fin D) (Fin D) ℝ),
        (∀ i j, procrustesConn (N := N) R j i = (procrustesConn (N := N) R i j)ᴴ) ∧
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) R)
          ![embedRectToComplex V, embedRectToComplex U] = -Matrix.trace (Rᵀ * (V * Uᵀ))) ∧
      (∀ (R : Matrix (Fin D) (Fin D) ℝ), IsOrthogonal R →
        (embedOrthToComplex (N := N) R)ᴴ * embedOrthToComplex (N := N) R = 1 ∧
        embedOrthToComplex (N := N) R * (embedOrthToComplex (N := N) R)ᴴ = 1 ∧
        frobSq (R * U - V) = frobSq U + frobSq V - 2 * Matrix.trace (Rᵀ * (V * Uᵀ)) ∧
        frobSq (R * U - V) = frobSq U + frobSq V +
          2 * motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) R)
            ![embedRectToComplex V, embedRectToComplex U]) ∧
      (∃ (P Q : Matrix (Fin D) (Fin D) ℝ) (σ : Fin D → ℝ),
        IsOrthogonal P ∧ IsOrthogonal Q ∧ (∀ k, 0 ≤ σ k) ∧
        V * Uᵀ = P * Matrix.diagonal σ * Qᵀ ∧
        let R_star := P * Qᵀ
        IsOrthogonal R_star ∧
        Matrix.trace (R_starᵀ * (V * Uᵀ)) = Matrix.trace (Matrix.diagonal σ) ∧
        Matrix.trace (Matrix.diagonal σ) = ∑ k : Fin D, σ k ∧
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) R_star)
          ![embedRectToComplex V, embedRectToComplex U] = -Matrix.trace (Matrix.diagonal σ) ∧
        (∀ R : Matrix (Fin D) (Fin D) ℝ, IsOrthogonal R →
          Matrix.trace (Rᵀ * (V * Uᵀ)) ≤ Matrix.trace (R_starᵀ * (V * Uᵀ)) ∧
          frobSq (R_star * U - V) ≤ frobSq (R * U - V) ∧
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) R_star)
            ![embedRectToComplex V, embedRectToComplex U] ≤
            motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) R)
              ![embedRectToComplex V, embedRectToComplex U]))) ∧
    -- (b1) Explicit SO(D) non-commutative role separation & MotherSpine energy gap for every D ≥ 3
    (∀ (D : ℕ) (hD : 3 ≤ D),
      let R_subj := gaugeRot01 D
      let R_verb := gaugeRot12 D
      let z₀ : Fin D → ℝ := Pi.single (⟨0, by omega⟩ : Fin D) 1
      let U_col := colVec z₀
      let V_col := colVec ((R_verb * R_subj) *ᵥ z₀)
      IsOrthogonal R_subj ∧ R_subj.det = 1 ∧
      IsOrthogonal R_verb ∧ R_verb.det = 1 ∧
      euclidNorm z₀ = 1 ∧
      (R_verb * R_subj) *ᵥ z₀ ≠ (R_subj * R_verb) *ᵥ z₀ ∧
      euclidNorm ((R_verb * R_subj) *ᵥ z₀ - (R_subj * R_verb) *ᵥ z₀) = Real.sqrt 2 ∧
      0 < euclidNorm ((R_verb * R_subj) *ᵥ z₀ - (R_subj * R_verb) *ᵥ z₀) ∧
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_verb * R_subj))
        ![embedRectToComplex V_col, embedRectToComplex U_col] = -1 ∧
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_subj * R_verb))
        ![embedRectToComplex V_col, embedRectToComplex U_col] = 0) ∧
    -- (b2) Abelian / commuting multi-token permutation & MotherSpine energy collapse
    ((∀ {Tok : Type} {D : ℕ} (R : Tok → Matrix (Fin D) (Fin D) ℝ),
        (∀ a b : Tok, R a * R b = R b * R a) →
        ∀ {w₁ w₂ : List Tok}, w₁.Perm w₂ →
          relChain R w₁ = relChain R w₂ ∧
          (∀ z : Fin D → ℝ,
            relChain R w₁ *ᵥ z - relChain R w₂ *ᵥ z = 0 ∧
            euclidNorm (relChain R w₁ *ᵥ z - relChain R w₂ *ᵥ z) = 0) ∧
          (∀ {N : ℕ} (U V : Matrix (Fin D) (Fin N) ℝ),
            motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) (relChain R w₁))
              ![embedRectToComplex V, embedRectToComplex U] =
            motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) (relChain R w₂))
              ![embedRectToComplex V, embedRectToComplex U])) ∧
     (∀ {Tok : Type} {D : ℕ} (d_op : Tok → Fin D → ℝ) {w₁ w₂ : List Tok},
        w₁.Perm w₂ →
        relChain (fun a => Matrix.diagonal (d_op a)) w₁
          = relChain (fun a => Matrix.diagonal (d_op a)) w₂) ∧
     ((∀ θ : ℝ, IsOrthogonal (rot2D θ) ∧ (rot2D θ).det = 1) ∧
      (∀ {Tok : Type} (α : Tok → ℝ) {w₁ w₂ : List Tok},
        w₁.Perm w₂ →
        relChain (fun a => rot2D (α a)) w₁ = relChain (fun a => rot2D (α a)) w₂)) ∧
     (∀ {Tok : Type} {D : ℕ} (α : Tok → Fin D → ℝ) {w₁ w₂ : List Tok},
        w₁.Perm w₂ →
        ∀ (z : Fin D → ℂ) (i : Fin D),
          (w₁.map (fun a => Complex.exp ((α a i : ℂ) * Complex.I))).prod * z i
          - (w₂.map (fun a => Complex.exp ((α a i : ℂ) * Complex.I))).prod * z i = 0)) := by
  refine ⟨?_, ?_, ⟨?_, ?_, ⟨rot2D_orth_det, ?_⟩, ?_⟩⟩
  · -- (a) Procrustes ↔ MotherSpine
    intro D N U V
    refine ⟨?_, ?_, ?_⟩
    · intro R
      exact ⟨procrustesConn_reciprocal (N := N) R, motherEnergy_procrustes_eq U V R⟩
    · intro R hR
      have hu := embedOrthToComplex_unitary (N := N) hR
      have hm := motherEnergy_procrustes_eq U V R
      have hf := frobSq_left_orth_sub U V hR
      exact ⟨hu.1, hu.2, hf, by linarith⟩
    · obtain ⟨P, Q, σ, hP, hQ, hσ, hSVD⟩ := exists_real_svd (V * Uᵀ)
      refine ⟨P, Q, σ, hP, hQ, hσ, hSVD, ?_⟩
      dsimp only
      have hPQ : IsOrthogonal (P * Qᵀ) := isOrthogonal_mul_transpose hP hQ
      have hdiag_tr : Matrix.trace (Matrix.diagonal σ) = ∑ k : Fin D, σ k := by
        simp [Matrix.trace, Matrix.diag_apply]
      have htr_opt : Matrix.trace ((P * Qᵀ)ᵀ * (V * Uᵀ)) = Matrix.trace (Matrix.diagonal σ) := by
        rw [hSVD, trace_mul_svd_eq_at_UVt σ hP hQ, hdiag_tr]
      have hm_opt : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) (P * Qᵀ))
          ![embedRectToComplex V, embedRectToComplex U] = -Matrix.trace (Matrix.diagonal σ) := by
        rw [motherEnergy_procrustes_eq, htr_opt]
      refine ⟨hPQ, htr_opt, hdiag_tr, hm_opt, fun R hR => ?_⟩
      have htr_le : Matrix.trace (Rᵀ * (V * Uᵀ)) ≤ Matrix.trace ((P * Qᵀ)ᵀ * (V * Uᵀ)) := by
        rw [htr_opt, hdiag_tr, hSVD]
        exact trace_mul_svd_le_sum_sv σ hP hQ hR hσ
      have hf_le : frobSq ((P * Qᵀ) * U - V) ≤ frobSq (R * U - V) := by
        rw [frobSq_left_orth_sub U V hPQ, frobSq_left_orth_sub U V hR]
        linarith
      have hm_le : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) (P * Qᵀ))
          ![embedRectToComplex V, embedRectToComplex U] ≤
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) R)
            ![embedRectToComplex V, embedRectToComplex U] := by
        rw [motherEnergy_procrustes_eq, motherEnergy_procrustes_eq]
        linarith
      exact ⟨htr_le, hf_le, hm_le⟩
  · -- (b1) Explicit SO(D) non-commutative role separation & MotherSpine energy gap for every D ≥ 3
    intro D hD
    dsimp only
    obtain ⟨hR01, hR12, hnorm, hne, hdist, hdot1, hdot0⟩ := gaugeRot_noncomm_witness hD
    refine ⟨hR01, gaugeRot01_det hD, hR12, gaugeRot12_det hD, hnorm, hne, hdist,
      by rw [hdist]; exact Real.sqrt_pos.mpr two_pos, ?_, ?_⟩
    · rw [motherEnergy_procrustes_eq, trace_colVec_eq_dotProduct, hdot1]
    · rw [motherEnergy_procrustes_eq, trace_colVec_eq_dotProduct, hdot0, neg_zero]
  · -- (b2a) General commuting multi-token permutation & MotherSpine energy collapse
    intro Tok D R hcomm w₁ w₂ hperm
    have heq := relChain_eq_of_perm R hcomm hperm
    refine ⟨heq, fun z => ?_, fun U V => by rw [heq]⟩
    rw [heq, sub_self]
    exact ⟨rfl, euclidNorm_zero⟩
  · -- (b2b) Diagonal scaling multi-token permutation collapse
    intro Tok D d_op w₁ w₂ hperm
    apply relChain_eq_of_perm _ _ hperm
    intro a b
    rw [Matrix.diagonal_mul_diagonal, Matrix.diagonal_mul_diagonal]
    congr 1; ext i; exact mul_comm (d_op a i) (d_op b i)
  · -- (b2c) SO(2) planar rotation multi-token permutation collapse
    intro Tok α w₁ w₂ hperm
    exact relChain_eq_of_perm (fun a => rot2D (α a)) (fun a b => rot2D_comm (α a) (α b)) hperm
  · -- (b2d) U(1) complex phase multi-token permutation collapse
    intro Tok D α w₁ w₂ hperm z i
    have hprod := (hperm.map (fun a => Complex.exp ((α a i : ℂ) * Complex.I))).prod_eq
    rw [hprod, sub_self]

end ProcrustesGaugeNoncommutativity

/-! ============================================================================
    SECTION 5 — RECURSIVE NPD CLAUSE FOLDING & EXACT GAUGE ASSOCIATIVITY
    ============================================================================ -/

section RecursiveNpdClauseFolding

/-- Folded token alphabet adjoining a single super-node token `Sum.inr ()` for a collapsed
subordinate clause. -/
abbrev FoldTok (Tok : Type*) := Tok ⊕ Unit

/-- Folded operator family assigning `R a` to base tokens and `R_locked` to the
collapsed clause super-node (orthogonal when `R` and `R_locked` are). -/
def foldedRel {Tok : Type*} {D : ℕ}
    (R : Tok → Matrix (Fin D) (Fin D) ℝ) (R_locked : Matrix (Fin D) (Fin D) ℝ) :
    FoldTok Tok → Matrix (Fin D) (Fin D) ℝ :=
  Sum.elim R (fun _ => R_locked)

/-- Folded semantic step map assigning `step a` to base tokens and the full multi-step clause
map `applyChain step clause` to the collapsed super-node token. -/
def foldedStep {Tok C : Type*} (step : Tok → C → C) (clause : List Tok) :
    FoldTok Tok → C → C :=
  Sum.elim step (fun _ => applyChain step clause)

/-- Folded sequence replacing the embedded subordinate `clause` in `pref ++ clause ++ suff`
with one super-node token `Sum.inr ()`. -/
def foldedWord {Tok : Type*} (pref suff : List Tok) : List (FoldTok Tok) :=
  pref.map Sum.inl ++ [Sum.inr ()] ++ suff.map Sum.inl

private lemma relChain_map_inl {Tok : Type*} {D : ℕ}
    (R : Tok → Matrix (Fin D) (Fin D) ℝ) (R_locked : Matrix (Fin D) (Fin D) ℝ)
    (w : List Tok) :
    relChain (foldedRel R R_locked) (w.map Sum.inl) = relChain R w := by
  induction w with
  | nil => simp [relChain]
  | cons a rest ih =>
    simp only [List.map_cons, relChain, ih]
    rfl

private lemma applyChain_map_inl {Tok C : Type*}
    (step : Tok → C → C) (clause w : List Tok) (c : C) :
    applyChain (foldedStep step clause) (w.map Sum.inl) c = applyChain step w c := by
  induction w with
  | nil => rfl
  | cons a rest ih =>
    simp only [List.map_cons, applyChain, ih]
    rfl

private lemma relChainL_append {Tok : Type*} {D : ℕ}
    (R : Tok → Matrix (Fin D) (Fin D) ℝ) (w₁ w₂ : List Tok) :
    relChainL R (w₁ ++ w₂) = relChainL R w₂ * relChainL R w₁ := by
  rw [relChainL_eq_relChain_reverse, List.reverse_append, relChain_append,
    ← relChainL_eq_relChain_reverse, ← relChainL_eq_relChain_reverse]

/-- **THEOREM 5 (RECURSIVE NPD CLAUSE FOLDING & EXACT GAUGE ASSOCIATIVITY).**
For an orthogonal relational transport family `R : Tok → Matrix (Fin D) (Fin D) ℝ`
(`∀ a, (R a)ᵀ * R a = 1`), concept embedding `z : C → Fin D → ℝ`, step map `step : Tok → C → C`,
and center-embedded sequence `w := pref ++ clause ++ suff`:
1. **(a) Exact associative super-node collapse (`relChain` & `relChainL`):**
   `R_super := relChain R clause` is strictly orthogonal (`IsOrthogonal R_super`), satisfies
   `relChain R (pref ++ clause ++ suff) = relChain R pref * R_super * relChain R suff`
   (and chronologically `relChainL R (pref ++ clause ++ suff) = relChainL R suff * relChainL R clause * relChainL R pref`),
   and preserves the global transported vector identically;
2. **(b) Hop-count compression & compressed linear error / retrieval horizon for locked super-node `R_locked ∈ O(D)`:**
   For ANY orthogonal `R_locked` (`R_lockedᵀ * R_locked = 1`), letting
   `w_fold := foldedWord pref suff`:
   - exact hop-count compression `w_fold.length = pref.length + 1 + suff.length` (strictly
     `< (pref ++ clause ++ suff).length` whenever `2 ≤ clause.length`),
   - exact ground-truth preservation `applyChain (foldedStep step clause) w_fold c = applyChain step (pref ++ clause ++ suff) c`,
   - whenever `suff` has visited 1-hop errors `≤ ε` from `c`, `pref` has visited 1-hop errors
     `≤ ε` from `c_out := applyChain step (clause ++ suff) c`, and `R_locked` has clause-level
     error `euclidNorm (R_locked *ᵥ z (applyChain step suff c) - z c_out) ≤ ε_super`:
     - folded Euclidean transport error is at most `((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super`
       (at most `(w_fold.length : ℝ) * ε` when `ε_super ≤ ε`, and strictly below `((pref ++ clause ++ suff).length : ℝ) * ε`
       when `ε_super ≤ ε`, `0 < ε`, and `2 ≤ clause.length`),
     - under pairwise concept separation `δ` and compressed horizon
       `((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super < δ / 2`, folded transport uniquely
       retrieves `applyChain step (pref ++ clause ++ suff) c` with margin
       `≥ δ - 2 * (((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super) > 0`;
3. **(c) `NestedDepth` (NPD) coherence non-splitting & structural descent bridge:**
   - re-exports `not_splits_of_coherent`: any connected `τ`-coherent graph `(ι, adj_c, w_coh)` (`ι : Type`) does not split (`¬ Splits adj_c w_coh τ`);
   - for any non-expanding schedule (`∀ m, comp m ≤ m`), `Foundation.Rung0.npd comp w.length ≤ w.length`;
   - for any coarse-graining schedule `comp : ℕ → ℕ` reducing `N := (pref ++ clause ++ suff).length`
     to `comp N = (foldedWord pref suff).length` when `2 ≤ clause.length` and `1 ≤ pref.length + suff.length`,
     `Foundation.Rung0.npd comp N = 1 + npd comp (foldedWord pref suff).length` and `1 ≤ npd comp N`. -/
theorem recursive_npd_clause_folding_exact_gauge_associativity
    {Tok C : Type*} {D : ℕ}
    (z : C → (Fin D → ℝ)) (R : Tok → Matrix (Fin D) (Fin D) ℝ) (step : Tok → C → C)
    (hR : ∀ a : Tok, (R a)ᵀ * R a = 1)
    (pref clause suff : List Tok) :
    let w := pref ++ clause ++ suff
    let R_super := relChain R clause
    let w_fold := foldedWord pref suff
    -- (a) Exact associative super-node collapse
    (IsOrthogonal R_super ∧
     relChain R w = relChain R pref * R_super * relChain R suff ∧
     relChainL R w = relChainL R suff * relChainL R clause * relChainL R pref ∧
     (∀ v : Fin D → ℝ, relChain R w *ᵥ v = relChain R pref *ᵥ (R_super *ᵥ (relChain R suff *ᵥ v)))) ∧
    -- (b) Hop-count compression & compressed error / retrieval horizon
    (w_fold.length = pref.length + 1 + suff.length ∧
     w.length = pref.length + clause.length + suff.length ∧
     (2 ≤ clause.length → w_fold.length < w.length) ∧
     (∀ c : C, applyChain (foldedStep step clause) w_fold c = applyChain step w c) ∧
     (∀ (R_locked : Matrix (Fin D) (Fin D) ℝ) (c : C) (ε ε_super : ℝ),
       R_lockedᵀ * R_locked = 1 →
       PathLocalErr z R step ε suff c →
       PathLocalErr z R step ε pref (applyChain step (clause ++ suff) c) →
       euclidNorm (R_locked *ᵥ z (applyChain step suff c) - z (applyChain step (clause ++ suff) c))
         ≤ ε_super →
       let v_fold := relChain (foldedRel R R_locked) w_fold *ᵥ z c
       let target := applyChain step w c
       euclidNorm (v_fold - z target)
         ≤ ((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super ∧
       (ε_super ≤ ε → euclidNorm (v_fold - z target) ≤ (w_fold.length : ℝ) * ε) ∧
       (ε_super ≤ ε → 0 < ε → 2 ≤ clause.length →
         euclidNorm (v_fold - z target) < (w.length : ℝ) * ε) ∧
       (∀ (δ : ℝ),
         (∀ c₁ c₂ : C, c₁ ≠ c₂ → δ ≤ euclidNorm (z c₁ - z c₂)) →
         ((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super < δ / 2 →
         ∀ c' : C, c' ≠ target →
           euclidNorm (v_fold - z target) < euclidNorm (v_fold - z c') ∧
           δ - 2 * (((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super)
             ≤ euclidNorm (v_fold - z c') - euclidNorm (v_fold - z target)))) ∧
    -- (c) NestedDepth (NPD) coherence non-splitting & structural descent bridge
    ((∀ {ι : Type} (adj_c : ι → ι → Prop) (w_coh : ι → ι → ℝ) (τ : ℝ),
        (∀ i j, adj_c i j → τ ≤ w_coh i j) →
        (∀ i j, Relation.ReflTransGen adj_c i j) →
        ¬ Splits adj_c w_coh τ) ∧
     (∀ (comp : ℕ → ℕ), (∀ m, comp m ≤ m) → npd comp w.length ≤ w.length) ∧
     (∀ (comp : ℕ → ℕ),
        comp w.length = w_fold.length →
        2 ≤ clause.length →
        1 ≤ pref.length + suff.length →
        npd comp w.length = 1 + npd comp w_fold.length ∧
        1 ≤ npd comp w.length)) := by
  dsimp only
  set w := pref ++ clause ++ suff
  set R_super := relChain R clause
  set w_fold := foldedWord pref suff
  have hlen_fold : w_fold.length = pref.length + 1 + suff.length := by
    simp [w_fold, foldedWord]; omega
  have hlen_w : w.length = pref.length + clause.length + suff.length := by
    simp [w]; omega
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ⟨hlen_fold, hlen_w, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
  · -- (a1) IsOrthogonal R_super
    exact (isOrthogonal_iff_transpose_mul_self R_super).mpr (relChain_orth R hR clause)
  · -- (a2) relChain associativity
    simp only [w, relChain_append, R_super]
  · -- (a3) relChainL associativity
    simp only [w, relChainL_append, Matrix.mul_assoc]
  · -- (a4) transported vector associativity
    intro v
    simp only [w, relChain_append, R_super, Matrix.mulVec_mulVec, Matrix.mul_assoc]
  · -- (b3) strict hop-count reduction
    intro hcl; omega
  · -- (b4) exact semantic ground-truth preservation
    intro c
    simp only [w_fold, foldedWord, w, applyChain_append, applyChain_map_inl]
    rfl
  · -- (b5) compressed linear error & retrieval horizon
    intro R_locked c ε ε_super hR_lock hsuff hpref hclause
    set c_mid := applyChain step suff c
    set c_out := applyChain step (clause ++ suff) c
    set target := applyChain step w c
    set v_fold := relChain (foldedRel R R_locked) w_fold *ᵥ z c
    have hrel_fold : relChain (foldedRel R R_locked) w_fold
        = relChain R pref * R_locked * relChain R suff := by
      simp only [w_fold, foldedWord, relChain_append, relChain_map_inl, relChain, Matrix.mul_one,
        Matrix.mul_assoc]
      rfl
    have htarget : target = applyChain step pref c_out := by
      simp [target, w, c_out, applyChain_append]
    have hv_decomp : v_fold = relChain R pref *ᵥ (R_locked *ᵥ (relChain R suff *ᵥ z c)) := by
      dsimp only [v_fold]
      rw [hrel_fold, Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
    have herr_suff : euclidNorm (relChain R suff *ᵥ z c - z c_mid) ≤ (suff.length : ℝ) * ε :=
      semantic_multihop_linear_error_bound_local z R step ε hR suff c hsuff
    have herr_pref : euclidNorm (relChain R pref *ᵥ z c_out - z target) ≤ (pref.length : ℝ) * ε := by
      rw [htarget]
      exact semantic_multihop_linear_error_bound_local z R step ε hR pref c_out hpref
    have hRpref_orth : (relChain R pref)ᵀ * relChain R pref = 1 := relChain_orth R hR pref
    have hstep1 : euclidNorm (R_locked *ᵥ (relChain R suff *ᵥ z c) - z c_out)
        ≤ (suff.length : ℝ) * ε + ε_super := by
      have htri := euclidNorm_sub_le
        (R_locked *ᵥ (relChain R suff *ᵥ z c)) (R_locked *ᵥ z c_mid) (z c_out)
      have hiso : euclidNorm (R_locked *ᵥ (relChain R suff *ᵥ z c) - R_locked *ᵥ z c_mid)
          = euclidNorm (relChain R suff *ᵥ z c - z c_mid) := by
        rw [← Matrix.mulVec_sub, orth_preserves_euclidNorm hR_lock]
      rw [hiso] at htri
      linarith
    have herr_tot : euclidNorm (v_fold - z target)
        ≤ ((pref.length + suff.length : ℕ) : ℝ) * ε + ε_super := by
      rw [hv_decomp]
      have htri := euclidNorm_sub_le
        (relChain R pref *ᵥ (R_locked *ᵥ (relChain R suff *ᵥ z c)))
        (relChain R pref *ᵥ z c_out)
        (z target)
      have hiso : euclidNorm (relChain R pref *ᵥ (R_locked *ᵥ (relChain R suff *ᵥ z c))
            - relChain R pref *ᵥ z c_out)
          = euclidNorm (R_locked *ᵥ (relChain R suff *ᵥ z c) - z c_out) := by
        rw [← Matrix.mulVec_sub, orth_preserves_euclidNorm hRpref_orth]
      rw [hiso] at htri
      push_cast
      linarith
    refine ⟨herr_tot, ?_, ?_, ?_⟩
    · intro hε_sup
      rw [hlen_fold]
      push_cast at herr_tot ⊢
      linarith
    · intro hε_sup hε_pos hcl
      have hle_f : euclidNorm (v_fold - z target) ≤ (w_fold.length : ℝ) * ε := by
        rw [hlen_fold]; push_cast at herr_tot ⊢; linarith
      have hlt_len : (w_fold.length : ℝ) < (w.length : ℝ) := by exact_mod_cast (by omega : w_fold.length < w.length)
      exact lt_of_le_of_lt hle_f (mul_lt_mul_of_pos_right hlt_len hε_pos)
    · intro δ hsep hhor c' hne
      have hdist : δ ≤ euclidNorm (z target - z c') := hsep target c' hne.symm
      have htri : euclidNorm (z target - z c') ≤ euclidNorm (z target - v_fold) + euclidNorm (v_fold - z c') :=
        euclidNorm_sub_le (z target) v_fold (z c')
      rw [euclidNorm_sub_comm (z target) v_fold] at htri
      constructor <;> linarith
  · -- (c1) NPD coherent clause non-splitting
    intro ι adj_c w_coh τ hcoh hconn
    exact not_splits_of_coherent adj_c w_coh τ hcoh hconn
  · -- (c2a) NPD upper bound for any non-expanding schedule
    intro comp hcomp
    exact npd_le comp hcomp w.length
  · -- (c2b) NPD single-step fold recursion & lower bound
    intro comp hred hcl houter
    have h2 : 2 ≤ comp w.length := by omega
    have hlt : comp w.length < w.length := by omega
    have hrec : npd comp w.length = 1 + npd comp w_fold.length := by
      conv_lhs => rw [npd]
      rw [if_pos h2, dif_pos hlt, hred]
    exact ⟨hrec, one_le_npd_of_split comp w.length h2⟩

end RecursiveNpdClauseFolding

/-! ============================================================================
    SECTION 6 — INFERENCE-TIME GAUGE ENERGY RELAXATION, LYAPUNOV DESCENT &
                COHERENCE CAPITAL ASCENT
    ============================================================================ -/

section InferenceGaugeRelaxation

/-- Embed a real slot vector `v : Fin D → ℝ` into the first column (`b.val = 0`) of a `D × D`
complex matrix so `Re Tr((slotColMatrix u)ᴴ * Rℂ * slotColMatrix v) = dotProduct u (R *ᵥ v)`
for every `D : ℕ`. -/
def slotColMatrix {D : ℕ} (v : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℂ :=
  Matrix.of fun a b => if b.val = 0 then (v a : ℂ) else 0

/-- Multi-slot reciprocal gauge-transport Dirichlet energy on `Fin S` slots in `ℝ^D`:
`E_multi(z) = (1/4) ∑_{i,j} G_{ij} ‖z_i - R_{ij} z_j‖² + (1/2) ∑_i κ_i ‖z_i‖² - ∑_i ⟨h_ext i, z_i⟩`. -/
noncomputable def multiGaugeEnergy {S D : ℕ}
    (G : Coupling (Fin S)) (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (κ : Fin S → ℝ) (h_ext z : Fin S → Fin D → ℝ) : ℝ :=
  (1 / 4 : ℝ) * ∑ i : Fin S, ∑ j : Fin S,
      (G i j : ℝ) * dotProduct (z i - R i j *ᵥ z j) (z i - R i j *ᵥ z j)
    + (1 / 2 : ℝ) * ∑ i : Fin S, κ i * dotProduct (z i) (z i)
    - ∑ i : Fin S, dotProduct (h_ext i) (z i)

/-- Multi-slot gauge-covariant screened Laplacian:
`(L_gauge z) i = ∑_j G_{ij} • (z_i - R_{ij} z_j) + κ_i • z_i`. -/
noncomputable def multiGaugeLaplacian {S D : ℕ}
    (G : Coupling (Fin S)) (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (κ : Fin S → ℝ) (z : Fin S → Fin D → ℝ) (i : Fin S) : Fin D → ℝ :=
  (∑ j : Fin S, (G i j : ℝ) • (z i - R i j *ᵥ z j)) + κ i • z i

/-- Euclidean gradient of `multiGaugeEnergy` (when `G` is symmetric and `R` is orthogonal and
reciprocal): `(∇E_multi z) i = (L_gauge z) i - h_ext i`. -/
noncomputable def multiGaugeGrad {S D : ℕ}
    (G : Coupling (Fin S)) (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (κ : Fin S → ℝ) (h_ext z : Fin S → Fin D → ℝ) (i : Fin S) : Fin D → ℝ :=
  multiGaugeLaplacian G R κ z i - h_ext i

/-- One explicit Euler relaxation step on `multiGaugeEnergy`. -/
noncomputable def multiGaugeEulerStep {S D : ℕ}
    (G : Coupling (Fin S)) (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (κ : Fin S → ℝ) (h_ext : Fin S → Fin D → ℝ) (dt : ℝ)
    (z : Fin S → Fin D → ℝ) (i : Fin S) : Fin D → ℝ :=
  z i - dt • multiGaugeGrad G R κ h_ext z i

/-- Multi-slot inference Coherence Capital `capital (E_ref - multiGaugeEnergy ...) ρ`. -/
noncomputable def multiGaugeCapital {S D : ℕ}
    (G : Coupling (Fin S)) (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (κ : Fin S → ℝ) (h_ext : Fin S → Fin D → ℝ) (E_ref ρ : ℝ)
    (z : Fin S → Fin D → ℝ) : ℝ :=
  Foundation.Rung0.capital (E_ref - multiGaugeEnergy G R κ h_ext z) ρ

/-- Single-slot context-anchor gauge energy:
`E_gauge(z) = (1/2) κ ‖z‖² - ∑_j w_j ⟨z, R_j z_j⟩`. -/
noncomputable def singleSlotGaugeEnergy {m D : ℕ}
    (κ : ℝ) (w : Fin m → ℝ) (R : Fin m → Matrix (Fin D) (Fin D) ℝ)
    (z_anc : Fin m → Fin D → ℝ) (z : Fin D → ℝ) : ℝ :=
  (1 / 2 : ℝ) * κ * dotProduct z z
    - ∑ j : Fin m, w j * dotProduct z (R j *ᵥ z_anc j)

/-- Gradient of `singleSlotGaugeEnergy`: `∇E_gauge(z) = κ • z - ∑_j w_j • (R_j *ᵥ z_j)`. -/
noncomputable def singleSlotGaugeGrad {m D : ℕ}
    (κ : ℝ) (w : Fin m → ℝ) (R : Fin m → Matrix (Fin D) (Fin D) ℝ)
    (z_anc : Fin m → Fin D → ℝ) (z : Fin D → ℝ) : Fin D → ℝ :=
  κ • z - ∑ j : Fin m, w j • (R j *ᵥ z_anc j)

/-- Explicit Euler relaxation step on `singleSlotGaugeEnergy`. -/
noncomputable def singleSlotEulerStep {m D : ℕ}
    (κ : ℝ) (w : Fin m → ℝ) (R : Fin m → Matrix (Fin D) (Fin D) ℝ)
    (z_anc : Fin m → Fin D → ℝ) (dt : ℝ) (z : Fin D → ℝ) : Fin D → ℝ :=
  z - dt • singleSlotGaugeGrad κ w R z_anc z

/-- Single-slot inference Coherence Capital `capital (E_ref - singleSlotGaugeEnergy ...) ρ`. -/
noncomputable def singleSlotGaugeCapital {m D : ℕ}
    (κ : ℝ) (w : Fin m → ℝ) (R : Fin m → Matrix (Fin D) (Fin D) ℝ)
    (z_anc : Fin m → Fin D → ℝ) (E_ref ρ : ℝ) (z : Fin D → ℝ) : ℝ :=
  Foundation.Rung0.capital (E_ref - singleSlotGaugeEnergy κ w R z_anc z) ρ

private lemma dotProduct_sub_self_expand {D : ℕ} (a b : Fin D → ℝ) :
    dotProduct (a - b) (a - b) = dotProduct a a + dotProduct b b - 2 * dotProduct a b := by
  simp only [sub_dotProduct, dotProduct_sub]
  rw [dotProduct_comm b a]
  ring

private lemma dotProduct_sub_le_two_sq {D : ℕ} (a b : Fin D → ℝ) :
    dotProduct (a - b) (a - b) ≤ 2 * dotProduct a a + 2 * dotProduct b b := by
  have hnn : 0 ≤ dotProduct (a + b) (a + b) := dotProduct_self_nonneg (a + b)
  have hexp : dotProduct (a + b) (a + b) + dotProduct (a - b) (a - b)
      = 2 * dotProduct a a + 2 * dotProduct b b := by
    simp only [add_dotProduct, dotProduct_add, sub_dotProduct, dotProduct_sub]
    rw [dotProduct_comm b a]
    ring
  linarith

private lemma slotColMatrix_trace_eq {D : ℕ} (u v : Fin D → ℝ) (R : Matrix (Fin D) (Fin D) ℝ) :
    (Matrix.trace ((slotColMatrix u)ᴴ * R.map Complex.ofReal * slotColMatrix v)).re
      = dotProduct u (R *ᵥ v) := by
  cases D with
  | zero =>
    simp [Matrix.trace, dotProduct]
  | succ D' =>
    have htr : Matrix.trace ((slotColMatrix u)ᴴ * R.map Complex.ofReal * slotColMatrix v)
        = ((dotProduct u (R *ᵥ v) : ℝ) : ℂ) := by
      simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply]
      rw [Finset.sum_eq_single (0 : Fin (D' + 1))]
      · simp only [slotColMatrix, Matrix.of_apply, Fin.val_zero, ↓reduceIte,
          RCLike.star_def, Complex.conj_ofReal, Matrix.map_apply]
        simp only [dotProduct, Matrix.mulVec]
        push_cast
        trans (∑ a : Fin (D' + 1), ∑ c : Fin (D' + 1), (u a : ℂ) * (R a c : ℂ) * (v c : ℂ))
        · rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [Finset.sum_mul]
        · refine Finset.sum_congr rfl fun a _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun c _ => by ring
      · intro b _ hb
        refine Finset.sum_eq_zero fun k _ => ?_
        simp [slotColMatrix, hb]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    rw [htr, Complex.ofReal_re]

private lemma multiGauge_bilinear_eq {S D : ℕ}
    (G : Coupling (Fin S)) (hG : ∀ i j, G i j = G j i)
    (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (hR_orth : ∀ i j, IsOrthogonal (R i j))
    (hR_rec : ∀ i j, R j i = (R i j)ᵀ)
    (φ ψ : Fin S → Fin D → ℝ) :
    (∑ i : Fin S, dotProduct (φ i) (∑ j : Fin S, (G i j : ℝ) • (ψ i - R i j *ᵥ ψ j)))
      = (1 / 2 : ℝ) * ∑ i : Fin S, ∑ j : Fin S,
          (G i j : ℝ) * dotProduct (φ i - R i j *ᵥ φ j) (ψ i - R i j *ᵥ ψ j) := by
  have h1 : (∑ i : Fin S, dotProduct (φ i) (∑ j : Fin S, (G i j : ℝ) • (ψ i - R i j *ᵥ ψ j)))
      = ∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (φ i) (ψ i - R i j *ᵥ ψ j) := by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [dotProduct_sum]
    refine Finset.sum_congr rfl fun j _ => by rw [dotProduct_smul, smul_eq_mul]
  have hswap : (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (φ i) (ψ i - R i j *ᵥ ψ j))
      = ∑ i : Fin S, ∑ j : Fin S,
          (G i j : ℝ) * dotProduct (-(R i j *ᵥ φ j)) (ψ i - R i j *ᵥ ψ j) := by
    conv_lhs => rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hG j i]
    congr 1
    have horth := (hR_orth i j).1
    have hrec_mul : R i j *ᵥ (R j i *ᵥ ψ i) = ψ i := by
      rw [hR_rec i j, Matrix.mulVec_mulVec, (hR_orth i j).2, Matrix.one_mulVec]
    have htrans : dotProduct (φ j) (ψ j - R j i *ᵥ ψ i)
        = dotProduct (R i j *ᵥ φ j) (R i j *ᵥ (ψ j - R j i *ᵥ ψ i)) :=
      (orth_preserves_dotProduct horth (φ j) (ψ j - R j i *ᵥ ψ i)).symm
    rw [htrans, Matrix.mulVec_sub, hrec_mul, neg_dotProduct, dotProduct_sub, dotProduct_sub]
    ring
  have hdouble : 2 * (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (φ i) (ψ i - R i j *ᵥ ψ j))
      = ∑ i : Fin S, ∑ j : Fin S,
          (G i j : ℝ) * dotProduct (φ i - R i j *ᵥ φ j) (ψ i - R i j *ᵥ ψ j) := by
    calc 2 * (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (φ i) (ψ i - R i j *ᵥ ψ j))
        = (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (φ i) (ψ i - R i j *ᵥ ψ j))
          + (∑ i : Fin S, ∑ j : Fin S,
              (G i j : ℝ) * dotProduct (-(R i j *ᵥ φ j)) (ψ i - R i j *ᵥ ψ j)) := by
            rw [← hswap]; ring
      _ = ∑ i : Fin S, ∑ j : Fin S,
            (G i j : ℝ) * dotProduct (φ i - R i j *ᵥ φ j) (ψ i - R i j *ᵥ ψ j) := by
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [← mul_add, ← add_dotProduct, ← sub_eq_add_neg]
  rw [h1, ← hdouble]
  ring

private lemma multiGaugeLaplacian_quadform_eq {S D : ℕ}
    (G : Coupling (Fin S)) (hG : ∀ i j, G i j = G j i)
    (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (hR_orth : ∀ i j, IsOrthogonal (R i j))
    (hR_rec : ∀ i j, R j i = (R i j)ᵀ)
    (κ : Fin S → ℝ) (δ : Fin S → Fin D → ℝ) :
    (∑ i : Fin S, dotProduct (δ i) (multiGaugeLaplacian G R κ δ i))
      = (1 / 2 : ℝ) * ∑ i : Fin S, ∑ j : Fin S,
          (G i j : ℝ) * dotProduct (δ i - R i j *ᵥ δ j) (δ i - R i j *ᵥ δ j)
        + ∑ i : Fin S, κ i * dotProduct (δ i) (δ i) := by
  have hsplit : (∑ i : Fin S, dotProduct (δ i) (multiGaugeLaplacian G R κ δ i))
      = (∑ i : Fin S, dotProduct (δ i) (∑ j : Fin S, (G i j : ℝ) • (δ i - R i j *ᵥ δ j)))
        + ∑ i : Fin S, κ i * dotProduct (δ i) (δ i) := by
    unfold multiGaugeLaplacian
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [dotProduct_add, dotProduct_smul, smul_eq_mul]
  rw [hsplit, multiGauge_bilinear_eq G hG R hR_orth hR_rec δ δ]

private lemma multiGaugeEnergy_add_eq {S D : ℕ}
    (G : Coupling (Fin S)) (hG : ∀ i j, G i j = G j i)
    (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (hR_orth : ∀ i j, IsOrthogonal (R i j))
    (hR_rec : ∀ i j, R j i = (R i j)ᵀ)
    (κ : Fin S → ℝ) (h_ext z δ : Fin S → Fin D → ℝ) :
    multiGaugeEnergy G R κ h_ext (z + δ) - multiGaugeEnergy G R κ h_ext z
      = (∑ i : Fin S, dotProduct (δ i) (multiGaugeGrad G R κ h_ext z i))
        + (1 / 2 : ℝ) * ∑ i : Fin S, dotProduct (δ i) (multiGaugeLaplacian G R κ δ i) := by
  have hdir_diff : (∑ i : Fin S, ∑ j : Fin S,
        (G i j : ℝ) * dotProduct ((z + δ) i - R i j *ᵥ (z + δ) j) ((z + δ) i - R i j *ᵥ (z + δ) j))
      - (∑ i : Fin S, ∑ j : Fin S,
        (G i j : ℝ) * dotProduct (z i - R i j *ᵥ z j) (z i - R i j *ᵥ z j))
      = 2 * (∑ i : Fin S, ∑ j : Fin S,
          (G i j : ℝ) * dotProduct (δ i - R i j *ᵥ δ j) (z i - R i j *ᵥ z j))
        + ∑ i : Fin S, ∑ j : Fin S,
          (G i j : ℝ) * dotProduct (δ i - R i j *ᵥ δ j) (δ i - R i j *ᵥ δ j) := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hvec : (z + δ) i - R i j *ᵥ (z + δ) j = (z i - R i j *ᵥ z j) + (δ i - R i j *ᵥ δ j) := by
      simp only [Pi.add_apply, Matrix.mulVec_add]; abel
    rw [hvec, add_dotProduct, dotProduct_add, dotProduct_add,
      dotProduct_comm (z i - R i j *ᵥ z j) (δ i - R i j *ᵥ δ j)]
    ring
  have hscr_diff : (1 / 2 : ℝ) * (∑ i : Fin S, κ i * dotProduct ((z + δ) i) ((z + δ) i))
      - (1 / 2 : ℝ) * (∑ i : Fin S, κ i * dotProduct (z i) (z i))
      = (∑ i : Fin S, κ i * dotProduct (δ i) (z i))
        + (1 / 2 : ℝ) * (∑ i : Fin S, κ i * dotProduct (δ i) (δ i)) := by
    have hd : (∑ i : Fin S, κ i * dotProduct ((z + δ) i) ((z + δ) i))
        - (∑ i : Fin S, κ i * dotProduct (z i) (z i))
        = 2 * (∑ i : Fin S, κ i * dotProduct (δ i) (z i))
          + (∑ i : Fin S, κ i * dotProduct (δ i) (δ i)) := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp only [Pi.add_apply, add_dotProduct, dotProduct_add, dotProduct_comm (z i) (δ i)]
      ring
    linarith
  have hsrc_diff : (∑ i : Fin S, dotProduct (h_ext i) ((z + δ) i))
      - (∑ i : Fin S, dotProduct (h_ext i) (z i))
      = ∑ i : Fin S, dotProduct (δ i) (h_ext i) := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [Pi.add_apply, dotProduct_add, dotProduct_comm (h_ext i) (δ i)]
    ring
  have hgrad : (∑ i : Fin S, dotProduct (δ i) (multiGaugeGrad G R κ h_ext z i))
      = (1 / 2 : ℝ) * (∑ i : Fin S, ∑ j : Fin S,
            (G i j : ℝ) * dotProduct (δ i - R i j *ᵥ δ j) (z i - R i j *ᵥ z j))
        + (∑ i : Fin S, κ i * dotProduct (δ i) (z i))
        - (∑ i : Fin S, dotProduct (δ i) (h_ext i)) := by
    have hsplit : (∑ i : Fin S, dotProduct (δ i) (multiGaugeGrad G R κ h_ext z i))
        = (∑ i : Fin S, dotProduct (δ i) (∑ j : Fin S, (G i j : ℝ) • (z i - R i j *ᵥ z j)))
          + (∑ i : Fin S, κ i * dotProduct (δ i) (z i))
          - (∑ i : Fin S, dotProduct (δ i) (h_ext i)) := by
      unfold multiGaugeGrad multiGaugeLaplacian
      rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [dotProduct_sub, dotProduct_add, dotProduct_smul, smul_eq_mul]
    rw [hsplit, multiGauge_bilinear_eq G hG R hR_orth hR_rec δ z]
  have hquad := multiGaugeLaplacian_quadform_eq G hG R hR_orth hR_rec κ δ
  unfold multiGaugeEnergy
  linarith

private lemma multiGaugeLaplacian_posDef {S D : ℕ}
    (G : Coupling (Fin S)) (hG : ∀ i j, G i j = G j i)
    (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (hR_orth : ∀ i j, IsOrthogonal (R i j))
    (hR_rec : ∀ i j, R j i = (R i j)ᵀ)
    (κ : Fin S → ℝ) (hκ : ∀ i, 0 < κ i)
    (δ : Fin S → Fin D → ℝ) (hδ : δ ≠ 0) :
    0 < ∑ i : Fin S, dotProduct (δ i) (multiGaugeLaplacian G R κ δ i) := by
  rw [multiGaugeLaplacian_quadform_eq G hG R hR_orth hR_rec κ δ]
  have hdir_nn : 0 ≤ (1 / 2 : ℝ) * ∑ i : Fin S, ∑ j : Fin S,
      (G i j : ℝ) * dotProduct (δ i - R i j *ᵥ δ j) (δ i - R i j *ᵥ δ j) := by
    apply mul_nonneg (by norm_num)
    exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
      mul_nonneg (NNReal.coe_nonneg _) (dotProduct_self_nonneg _)
  have hex : ∃ i : Fin S, ∃ a : Fin D, δ i a ≠ 0 := by
    by_contra hall
    push Not at hall
    apply hδ
    ext i a
    exact hall i a
  obtain ⟨i₀, a₀, ha₀⟩ := hex
  have hdot_pos : 0 < dotProduct (δ i₀) (δ i₀) := by
    unfold dotProduct
    have hterm : 0 < δ i₀ a₀ * δ i₀ a₀ := mul_self_pos.mpr ha₀
    exact lt_of_lt_of_le hterm
      (Finset.single_le_sum (fun a _ => mul_self_nonneg (δ i₀ a)) (Finset.mem_univ a₀))
  have hscr_pos : 0 < ∑ i : Fin S, κ i * dotProduct (δ i) (δ i) :=
    lt_of_lt_of_le (mul_pos (hκ i₀) hdot_pos)
      (Finset.single_le_sum (fun i _ => mul_nonneg (hκ i).le (dotProduct_self_nonneg _))
        (Finset.mem_univ i₀))
  linarith

private lemma multiGaugeLaplacian_bijective {S D : ℕ}
    (G : Coupling (Fin S)) (hG : ∀ i j, G i j = G j i)
    (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (hR_orth : ∀ i j, IsOrthogonal (R i j))
    (hR_rec : ∀ i j, R j i = (R i j)ᵀ)
    (κ : Fin S → ℝ) (hκ : ∀ i, 0 < κ i) :
    Function.Bijective (multiGaugeLaplacian G R κ) := by
  let L : (Fin S → Fin D → ℝ) →ₗ[ℝ] (Fin S → Fin D → ℝ) :=
    { toFun := multiGaugeLaplacian G R κ
      map_add' := fun u v => by
        ext i a
        simp only [multiGaugeLaplacian, Pi.add_apply, Pi.sub_apply, Pi.smul_apply,
          Matrix.mulVec_add, Finset.sum_apply, smul_eq_mul]
        have h1 : ∀ j : Fin S, (G i j : ℝ) * (u i a + v i a - ((R i j *ᵥ u j) a + (R i j *ᵥ v j) a))
            = (G i j : ℝ) * (u i a - (R i j *ᵥ u j) a) + (G i j : ℝ) * (v i a - (R i j *ᵥ v j) a) :=
          fun j => by ring
        simp_rw [h1, Finset.sum_add_distrib]
        ring
      map_smul' := fun c u => by
        ext i a
        simp only [multiGaugeLaplacian, Pi.smul_apply, Pi.add_apply, Pi.sub_apply,
          Matrix.mulVec_smul, Finset.sum_apply, smul_eq_mul, RingHom.id_apply]
        have h1 : ∀ j : Fin S, (G i j : ℝ) * (c * u i a - c * (R i j *ᵥ u j) a)
            = c * ((G i j : ℝ) * (u i a - (R i j *ᵥ u j) a)) := fun j => by ring
        simp_rw [h1, ← Finset.mul_sum]
        ring }
  have hinj : Function.Injective L := by
    rw [injective_iff_map_eq_zero]
    intro δ hLδ
    by_contra hne
    have hpos := multiGaugeLaplacian_posDef G hG R hR_orth hR_rec κ hκ δ hne
    have hzero : (∑ i : Fin S, dotProduct (δ i) (multiGaugeLaplacian G R κ δ i)) = 0 := by
      refine Finset.sum_eq_zero fun i _ => ?_
      have hi : multiGaugeLaplacian G R κ δ i = 0 := congrFun hLδ i
      rw [hi, dotProduct_zero]
    linarith
  exact ⟨hinj, LinearMap.injective_iff_surjective.mp hinj⟩

private lemma multiGaugeLaplacian_gershgorin {S D : ℕ}
    (G : Coupling (Fin S)) (hG : ∀ i j, G i j = G j i)
    (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (hR_orth : ∀ i j, IsOrthogonal (R i j))
    (hR_rec : ∀ i j, R j i = (R i j)ᵀ)
    {d_max κ_max : ℝ} (hd : ∀ i, vertexDeg G i ≤ d_max)
    (κ : Fin S → ℝ) (hκ_max : ∀ i, κ i ≤ κ_max)
    (δ : Fin S → Fin D → ℝ) :
    (∑ i : Fin S, dotProduct (δ i) (multiGaugeLaplacian G R κ δ i))
      ≤ (2 * d_max + κ_max) * ∑ i : Fin S, dotProduct (δ i) (δ i) := by
  rw [multiGaugeLaplacian_quadform_eq G hG R hR_orth hR_rec κ δ]
  have hdir_le : (1 / 2 : ℝ) * ∑ i : Fin S, ∑ j : Fin S,
        (G i j : ℝ) * dotProduct (δ i - R i j *ᵥ δ j) (δ i - R i j *ᵥ δ j)
      ≤ 2 * d_max * ∑ i : Fin S, dotProduct (δ i) (δ i) := by
    have hstep1 : ∑ i : Fin S, ∑ j : Fin S,
          (G i j : ℝ) * dotProduct (δ i - R i j *ᵥ δ j) (δ i - R i j *ᵥ δ j)
        ≤ ∑ i : Fin S, ∑ j : Fin S,
            (G i j : ℝ) * (2 * dotProduct (δ i) (δ i) + 2 * dotProduct (δ j) (δ j)) := by
      refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
      have hsub := dotProduct_sub_le_two_sq (δ i) (R i j *ᵥ δ j)
      rw [orth_preserves_dotProduct (hR_orth i j).1 (δ j) (δ j)] at hsub
      exact mul_le_mul_of_nonneg_left hsub (NNReal.coe_nonneg _)
    have hstep2 : (∑ i : Fin S, ∑ j : Fin S,
          (G i j : ℝ) * (2 * dotProduct (δ i) (δ i) + 2 * dotProduct (δ j) (δ j)))
        = 4 * ∑ i : Fin S, vertexDeg G i * dotProduct (δ i) (δ i) := by
      have hsplit : (∑ i : Fin S, ∑ j : Fin S,
            (G i j : ℝ) * (2 * dotProduct (δ i) (δ i) + 2 * dotProduct (δ j) (δ j)))
          = 2 * (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (δ i) (δ i))
            + 2 * (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (δ j) (δ j)) := by
        rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring
      have hA : (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (δ i) (δ i))
          = ∑ i : Fin S, vertexDeg G i * dotProduct (δ i) (δ i) := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← Finset.sum_mul]; rfl
      have hB : (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (δ j) (δ j))
          = ∑ i : Fin S, vertexDeg G i * dotProduct (δ i) (δ i) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun j _ => ?_
        have hsym : ∑ i : Fin S, (G i j : ℝ) * dotProduct (δ j) (δ j)
            = ∑ i : Fin S, (G j i : ℝ) * dotProduct (δ j) (δ j) :=
          Finset.sum_congr rfl fun i _ => by rw [hG i j]
        rw [hsym, ← Finset.sum_mul]; rfl
      rw [hsplit, hA, hB]; ring
    have hstep3 : ∑ i : Fin S, vertexDeg G i * dotProduct (δ i) (δ i)
        ≤ d_max * ∑ i : Fin S, dotProduct (δ i) (δ i) := by
      rw [Finset.mul_sum]
      exact Finset.sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_right (hd i) (dotProduct_self_nonneg _)
    linarith
  have hscr_le : ∑ i : Fin S, κ i * dotProduct (δ i) (δ i)
      ≤ κ_max * ∑ i : Fin S, dotProduct (δ i) (δ i) := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_right (hκ_max i) (dotProduct_self_nonneg _)
  linarith

private lemma multiGaugeEnergy_eq_motherEnergy {S D : ℕ}
    (G : Coupling (Fin S)) (hG : ∀ i j, G i j = G j i)
    (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
    (hR_orth : ∀ i j, IsOrthogonal (R i j))
    (κ : Fin S → ℝ) (h_ext z : Fin S → Fin D → ℝ) :
    multiGaugeEnergy G R κ h_ext z
      = (1 / 2 : ℝ) * ∑ i : Fin S, (vertexDeg G i + κ i) * dotProduct (z i) (z i)
        + (1 / 2 : ℝ) * motherEnergy (Spine.Kr G) (fun i j => (R i j).map Complex.ofReal)
            (fun i => slotColMatrix (z i))
        - ∑ i : Fin S, dotProduct (h_ext i) (z i) := by
  unfold multiGaugeEnergy motherEnergy Spine.Kr
  have hdir : (∑ i : Fin S, ∑ j : Fin S,
        (G i j : ℝ) * dotProduct (z i - R i j *ᵥ z j) (z i - R i j *ᵥ z j))
      = 2 * (∑ i : Fin S, vertexDeg G i * dotProduct (z i) (z i))
        - 2 * (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (z i) (R i j *ᵥ z j)) := by
    have hexp : ∀ i j, (G i j : ℝ) * dotProduct (z i - R i j *ᵥ z j) (z i - R i j *ᵥ z j)
        = (G i j : ℝ) * dotProduct (z i) (z i)
          + (G i j : ℝ) * dotProduct (z j) (z j)
          - 2 * ((G i j : ℝ) * dotProduct (z i) (R i j *ᵥ z j)) := by
      intro i j
      rw [dotProduct_sub_self_expand, orth_preserves_dotProduct (hR_orth i j).1 (z j) (z j)]
      ring
    simp_rw [hexp, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
    have hA : (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (z i) (z i))
        = ∑ i : Fin S, vertexDeg G i * dotProduct (z i) (z i) :=
      Finset.sum_congr rfl fun i _ => by rw [← Finset.sum_mul]; rfl
    have hB : (∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (z j) (z j))
        = ∑ i : Fin S, vertexDeg G i * dotProduct (z i) (z i) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => ?_
      have hsym : ∑ i : Fin S, (G i j : ℝ) * dotProduct (z j) (z j)
          = ∑ i : Fin S, (G j i : ℝ) * dotProduct (z j) (z j) :=
        Finset.sum_congr rfl fun i _ => by rw [hG i j]
      rw [hsym, ← Finset.sum_mul]; rfl
    rw [hA, hB]; ring
  have hm : (∑ i : Fin S, ∑ j : Fin S,
        (G i j : ℝ) * (Matrix.trace ((slotColMatrix (z i))ᴴ *
          (R i j).map Complex.ofReal * slotColMatrix (z j))).re)
      = ∑ i : Fin S, ∑ j : Fin S, (G i j : ℝ) * dotProduct (z i) (R i j *ᵥ z j) :=
    Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by
      rw [slotColMatrix_trace_eq]
  have hcomb : ∑ i : Fin S, (vertexDeg G i + κ i) * dotProduct (z i) (z i)
      = (∑ i : Fin S, vertexDeg G i * dotProduct (z i) (z i))
        + ∑ i : Fin S, κ i * dotProduct (z i) (z i) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [hdir, hm, hcomb]
  ring

private lemma multiGaugeEnergy_fin1_id_eq_screenedEnergy {S : ℕ}
    (G : Coupling (Fin S)) (κ : Fin S → ℝ) (h_ext z : Fin S → Fin 1 → ℝ) :
    multiGaugeEnergy G (fun _ _ => (1 : Matrix (Fin 1) (Fin 1) ℝ)) κ h_ext z
      = screenedEnergy G 1 κ (fun i => h_ext i 0) (fun i => z i 0) := by
  unfold multiGaugeEnergy screenedEnergy dirichletEnergy
  simp only [Matrix.one_mulVec, dotProduct, Fin.sum_univ_one, Pi.sub_apply]
  congr 1
  · congr 1
    · congr 1
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    · congr 1
      refine Finset.sum_congr rfl fun i _ => by ring

/-- **THEOREM 6 (INFERENCE-TIME GAUGE ENERGY RELAXATION, LYAPUNOV DESCENT & COHERENCE CAPITAL ASCENT).**
Unifies the multi-slot reciprocal gauge-transport network (`Fin S` slots in `ℝ^D`) and its exact
single-slot (`S = 1, G = 0, R = 1`) context-anchor specialization:
1. **(a) Multi-slot reciprocal gauge-transport network (+ hoisted `D = 1` Screened-Poisson & `MotherPrimitive` bridges):**
   - **Exact `D = 1` Screened-Poisson bridge (unconditional in `G, κ, h1, z1`):**
     at `D = 1, R ≡ 1`, `multiGaugeEnergy` equals `SpatialConductanceNavigation.screenedEnergy G 1 κ (· 0) (· 0)`;
   - **Exact MotherSpine bridge (needs only symmetric `G` and orthogonal `R`):**
     `multiGaugeEnergy G R κ h_ext z = (1/2) ∑_i (vertexDeg G i + κ i) ‖z_i‖² + (1/2) motherEnergy (Spine.Kr G) Rℂ (slotColMatrix ∘ z) - ∑_i ⟨h_ext i, z_i⟩`;
   - For symmetric `G : Coupling (Fin S)`, reciprocal orthogonal `R i j ∈ O(D)` (`R j i = (R i j)ᵀ`),
     `0 < κ i ≤ κ_max`, `vertexDeg G i ≤ d_max`, richness `ρ > 0`, and reference `E_ref`:
     - **Strict convexity & unique equilibrium:** `∃! z*, multiGaugeLaplacian G R κ z* = h_ext`,
       exact deficit `E(z) - E(z*) = (1/2) ∑_i ⟨z_i - z*_i, (L(z - z*))_i⟩`, strict global minimality
       `E(z*) < E(z)` for `z ≠ z*`, and global capital ceiling `C(z) ≤ C(z*)` for every `z` (hence in
       particular `C(z_next) ≤ C(z*)`);
     - **Gauge Gershgorin bound, discrete Euler Lyapunov descent & Coherence Capital ascent:**
       `∑_i ⟨δ_i, (L δ)_i⟩ ≤ (2 * d_max + κ_max) * ∑_i ‖δ_i‖²`; for any `dt : ℝ` and
       `z_next := multiGaugeEulerStep G R κ h_ext dt z`:
       - exact capital gain `ΔC = ρ * (E(z) - E(z_next))`,
       - quantitative lower bound `ρ * dt * (1 - (dt / 2) * (2 * d_max + κ_max)) * ∑_i ‖∇E z i‖² ≤ ΔC`,
       - under CFL `0 ≤ dt` and `dt * (2 * d_max + κ_max) ≤ 2`: `E(z_next) ≤ E(z)` and `0 ≤ ΔC`
         (strict `<` / `>` when `0 < dt`, `dt * (2 * d_max + κ_max) < 2`, and `∇E z ≠ 0`);
2. **(b) Single-slot closed-form context-anchor equilibrium (`E_gauge(z) = (1/2) κ ‖z‖² - ∑_j w_j ⟨z, R_j z_j⟩`):**
   - **Exact specialization identity (unconditional in `κ, w, R, z_anc, z`):**
     `singleSlotGaugeEnergy κ w R z_anc z = multiGaugeEnergy (fun _ _ : Fin 1 => 0) (fun _ _ => 1) (fun _ => κ) (fun _ => ∑ j, w j • (R j *ᵥ z_anc j)) (fun _ => z)`;
   - For `κ > 0`, `ρ > 0`, arbitrary anchor matrices `R j`, weights `w j`, anchors `z_anc j`, and
     `z* := (1 / κ) • ∑ j, w j • (R j *ᵥ z_anc j)`:
     - whenever `∀ j, IsOrthogonal (R j)`, anchor-isometry norm bound
       `euclidNorm z* ≤ (1 / κ) * ∑ j, |w j| * euclidNorm (z_anc j)`;
     - unique closed-form equilibrium (`∇E_gauge(z) = 0 ↔ z = z*`), exact quadratic identity
       `E_gauge(z) - E_gauge(z*) = (κ / 2) * ‖z - z*‖²` (strictly `> 0` for `z ≠ z*`), and unconditional
       global capital ceiling `C(z) ≤ C(z*)` for every `z`;
     - exact 1-step Euler contraction `z_next - z* = (1 - dt * κ) • (z - z*)`, exact energy drop
       `E_gauge(z) - E_gauge(z_next) = dt * (1 - dt * κ / 2) * ‖∇E_gauge(z)‖²`, and exact capital gain
       `ΔC = ρ * (E_gauge(z) - E_gauge(z_next))`;
     - under CFL `0 < dt` and `dt < 2 / κ`: `E_gauge(z_next) ≤ E_gauge(z)` and `0 ≤ ΔC`
       (strict `<` / `>` whenever `∇E_gauge(z) ≠ 0`). -/
theorem inference_time_gauge_energy_relaxation_lyapunov_ascent :
    -- (a) Multi-slot reciprocal gauge-transport network (+ hoisted screened & MotherSpine bridges)
    ((∀ {S : ℕ} (G : Coupling (Fin S)) (κ : Fin S → ℝ) (h1 z1 : Fin S → Fin 1 → ℝ),
        multiGaugeEnergy G (fun _ _ => (1 : Matrix (Fin 1) (Fin 1) ℝ)) κ h1 z1
          = screenedEnergy G 1 κ (fun i => h1 i 0) (fun i => z1 i 0)) ∧
     (∀ {S D : ℕ}
        (G : Coupling (Fin S)) (_hG : ∀ i j, G i j = G j i)
        (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
        (_hR_orth : ∀ i j, IsOrthogonal (R i j))
        (κ : Fin S → ℝ) (h_ext z : Fin S → Fin D → ℝ),
        multiGaugeEnergy G R κ h_ext z
          = (1 / 2 : ℝ) * ∑ i : Fin S, (vertexDeg G i + κ i) * dotProduct (z i) (z i)
            + (1 / 2 : ℝ) * motherEnergy (Spine.Kr G) (fun i j => (R i j).map Complex.ofReal)
                (fun i => slotColMatrix (z i))
            - ∑ i : Fin S, dotProduct (h_ext i) (z i)) ∧
     (∀ {S D : ℕ}
        (G : Coupling (Fin S)) (_hG : ∀ i j, G i j = G j i)
        (R : Fin S → Fin S → Matrix (Fin D) (Fin D) ℝ)
        (_hR_orth : ∀ i j, IsOrthogonal (R i j))
        (_hR_rec : ∀ i j, R j i = (R i j)ᵀ)
        {d_max κ_max E_ref ρ : ℝ} (_hρ : 0 < ρ)
        (_hd : ∀ i, vertexDeg G i ≤ d_max)
        (κ : Fin S → ℝ) (_hκ : ∀ i, 0 < κ i) (_hκ_max : ∀ i, κ i ≤ κ_max)
        (h_ext : Fin S → Fin D → ℝ),
      (∀ δ : Fin S → Fin D → ℝ,
        (δ ≠ 0 → 0 < ∑ i : Fin S, dotProduct (δ i) (multiGaugeLaplacian G R κ δ i)) ∧
        (∑ i : Fin S, dotProduct (δ i) (multiGaugeLaplacian G R κ δ i))
          ≤ (2 * d_max + κ_max) * ∑ i : Fin S, dotProduct (δ i) (δ i)) ∧
      (∃! z_star : Fin S → Fin D → ℝ, multiGaugeLaplacian G R κ z_star = h_ext) ∧
      (∀ z_star : Fin S → Fin D → ℝ, multiGaugeLaplacian G R κ z_star = h_ext →
        ∀ z : Fin S → Fin D → ℝ,
          multiGaugeEnergy G R κ h_ext z - multiGaugeEnergy G R κ h_ext z_star
            = (1 / 2 : ℝ) * ∑ i : Fin S,
                dotProduct (z i - z_star i) (multiGaugeLaplacian G R κ (z - z_star) i) ∧
          multiGaugeEnergy G R κ h_ext z_star ≤ multiGaugeEnergy G R κ h_ext z ∧
          (z ≠ z_star → multiGaugeEnergy G R κ h_ext z_star < multiGaugeEnergy G R κ h_ext z) ∧
          multiGaugeCapital G R κ h_ext E_ref ρ z ≤ multiGaugeCapital G R κ h_ext E_ref ρ z_star) ∧
      (∀ (z : Fin S → Fin D → ℝ) (dt : ℝ),
        let z_next := multiGaugeEulerStep G R κ h_ext dt z
        let ΔC := multiGaugeCapital G R κ h_ext E_ref ρ z_next
            - multiGaugeCapital G R κ h_ext E_ref ρ z
        ΔC = ρ * (multiGaugeEnergy G R κ h_ext z - multiGaugeEnergy G R κ h_ext z_next) ∧
        ρ * dt * (1 - (dt / 2) * (2 * d_max + κ_max)) *
            ∑ i : Fin S, dotProduct (multiGaugeGrad G R κ h_ext z i) (multiGaugeGrad G R κ h_ext z i)
          ≤ ΔC ∧
        (0 ≤ dt → dt * (2 * d_max + κ_max) ≤ 2 →
          multiGaugeEnergy G R κ h_ext z_next ≤ multiGaugeEnergy G R κ h_ext z ∧ 0 ≤ ΔC) ∧
        (0 < dt → dt * (2 * d_max + κ_max) < 2 →
          multiGaugeGrad G R κ h_ext z ≠ 0 →
          multiGaugeEnergy G R κ h_ext z_next < multiGaugeEnergy G R κ h_ext z ∧ 0 < ΔC)))) ∧
    -- (b) Single-slot closed-form context-anchor equilibrium & CFL Lyapunov ascent
    ((∀ {m D : ℕ} (κ : ℝ) (w : Fin m → ℝ) (R : Fin m → Matrix (Fin D) (Fin D) ℝ)
        (z_anc : Fin m → Fin D → ℝ) (z : Fin D → ℝ),
        singleSlotGaugeEnergy κ w R z_anc z
          = multiGaugeEnergy (fun _ _ : Fin 1 => (0 : NNReal))
              (fun _ _ => (1 : Matrix (Fin D) (Fin D) ℝ))
              (fun _ => κ) (fun _ => ∑ j : Fin m, w j • (R j *ᵥ z_anc j)) (fun _ => z)) ∧
     (∀ {m D : ℕ} {κ E_ref ρ : ℝ} (_hκ : 0 < κ) (_hρ : 0 < ρ)
        (w : Fin m → ℝ) (R : Fin m → Matrix (Fin D) (Fin D) ℝ)
        (z_anc : Fin m → Fin D → ℝ),
      let h_anc : Fin D → ℝ := ∑ j : Fin m, w j • (R j *ᵥ z_anc j)
      let z_star : Fin D → ℝ := (1 / κ) • h_anc
      ((∀ j, IsOrthogonal (R j)) →
        euclidNorm z_star ≤ (1 / κ) * ∑ j : Fin m, |w j| * euclidNorm (z_anc j)) ∧
      (∀ z : Fin D → ℝ,
        (singleSlotGaugeGrad κ w R z_anc z = 0 ↔ z = z_star) ∧
        singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_star
          = (κ / 2) * dotProduct (z - z_star) (z - z_star) ∧
        singleSlotGaugeEnergy κ w R z_anc z_star ≤ singleSlotGaugeEnergy κ w R z_anc z ∧
        (z ≠ z_star → singleSlotGaugeEnergy κ w R z_anc z_star < singleSlotGaugeEnergy κ w R z_anc z) ∧
        singleSlotGaugeCapital κ w R z_anc E_ref ρ z
          ≤ singleSlotGaugeCapital κ w R z_anc E_ref ρ z_star) ∧
      (∀ (z : Fin D → ℝ) (dt : ℝ),
        let z_next := singleSlotEulerStep κ w R z_anc dt z
        let ΔC := singleSlotGaugeCapital κ w R z_anc E_ref ρ z_next
            - singleSlotGaugeCapital κ w R z_anc E_ref ρ z
        z_next - z_star = (1 - dt * κ) • (z - z_star) ∧
        singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_next
          = dt * (1 - dt * κ / 2) *
              dotProduct (singleSlotGaugeGrad κ w R z_anc z) (singleSlotGaugeGrad κ w R z_anc z) ∧
        ΔC = ρ * (singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_next) ∧
        (0 < dt → dt < 2 / κ →
          singleSlotGaugeEnergy κ w R z_anc z_next ≤ singleSlotGaugeEnergy κ w R z_anc z ∧
          0 ≤ ΔC ∧
          (singleSlotGaugeGrad κ w R z_anc z ≠ 0 →
            singleSlotGaugeEnergy κ w R z_anc z_next < singleSlotGaugeEnergy κ w R z_anc z ∧
            0 < ΔC))))) := by
  refine ⟨⟨fun G κ h1 z1 => multiGaugeEnergy_fin1_id_eq_screenedEnergy G κ h1 z1,
    fun G hG R hR_orth κ h_ext z => multiGaugeEnergy_eq_motherEnergy G hG R hR_orth κ h_ext z,
    ?_⟩, ⟨?_, ?_⟩⟩
  · -- (a) Multi-slot network
    intro S D G hG R hR_orth hR_rec d_max κ_max E_ref ρ hρ hd κ hκ hκ_max h_ext
    have hbij := multiGaugeLaplacian_bijective G hG R hR_orth hR_rec κ hκ
    have huniq : ∃! z_star : Fin S → Fin D → ℝ, multiGaugeLaplacian G R κ z_star = h_ext := by
      obtain ⟨z_star, hz⟩ := hbij.2 h_ext
      exact ⟨z_star, hz, fun z' hz' => hbij.1 (hz'.trans hz.symm)⟩
    have hdiff_cap : ∀ z₁ z₂ : Fin S → Fin D → ℝ,
        multiGaugeCapital G R κ h_ext E_ref ρ z₂ - multiGaugeCapital G R κ h_ext E_ref ρ z₁
          = ρ * (multiGaugeEnergy G R κ h_ext z₁ - multiGaugeEnergy G R κ h_ext z₂) := by
      intro z₁ z₂
      unfold multiGaugeCapital Foundation.Rung0.capital
      ring
    refine ⟨fun δ => ⟨multiGaugeLaplacian_posDef G hG R hR_orth hR_rec κ hκ δ,
        multiGaugeLaplacian_gershgorin G hG R hR_orth hR_rec hd κ hκ_max δ⟩,
      huniq, ?_, ?_⟩
    · intro z_star hsol z
      have hex := multiGaugeEnergy_add_eq G hG R hR_orth hR_rec κ h_ext z_star (z - z_star)
      have hadd : z_star + (z - z_star) = z := by ext i a; simp
      rw [hadd] at hex
      have hgrad0 : ∑ i : Fin S, dotProduct ((z - z_star) i) (multiGaugeGrad G R κ h_ext z_star i) = 0 := by
        refine Finset.sum_eq_zero fun i _ => ?_
        have hi : multiGaugeGrad G R κ h_ext z_star i = 0 := by
          unfold multiGaugeGrad
          rw [congrFun hsol i, sub_self]
        rw [hi, dotProduct_zero]
      rw [hgrad0, zero_add] at hex
      have hsub_app : ∀ i, (z - z_star) i = z i - z_star i := fun _ => rfl
      simp_rw [hsub_app] at hex
      have hstrict : z ≠ z_star →
          multiGaugeEnergy G R κ h_ext z_star < multiGaugeEnergy G R κ h_ext z := by
        intro hne
        have hsub_ne : z - z_star ≠ 0 := sub_ne_zero.mpr hne
        have hpos := multiGaugeLaplacian_posDef G hG R hR_orth hR_rec κ hκ (z - z_star) hsub_ne
        simp_rw [hsub_app] at hpos
        linarith
      have hle : multiGaugeEnergy G R κ h_ext z_star ≤ multiGaugeEnergy G R κ h_ext z := by
        by_cases h : z = z_star
        · rw [h]
        · exact le_of_lt (hstrict h)
      have hcap_le : multiGaugeCapital G R κ h_ext E_ref ρ z
          ≤ multiGaugeCapital G R κ h_ext E_ref ρ z_star := by
        have hdc := hdiff_cap z z_star
        have hnn : 0 ≤ ρ * (multiGaugeEnergy G R κ h_ext z - multiGaugeEnergy G R κ h_ext z_star) :=
          mul_nonneg hρ.le (sub_nonneg.mpr hle)
        linarith
      exact ⟨hex, hle, hstrict, hcap_le⟩
    · intro z dt
      dsimp only
      set g := multiGaugeGrad G R κ h_ext z
      set z_next := multiGaugeEulerStep G R κ h_ext dt z
      have hstep_eq : z_next = z + ((-dt) • g) := by
        ext i a
        simp [z_next, multiGaugeEulerStep, g, sub_eq_add_neg]
      have hex := multiGaugeEnergy_add_eq G hG R hR_orth hR_rec κ h_ext z ((-dt) • g)
      rw [← hstep_eq] at hex
      have hlin : (∑ i : Fin S, dotProduct (((-dt) • g) i) (g i))
          = -dt * ∑ i : Fin S, dotProduct (g i) (g i) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        simp only [Pi.smul_apply, smul_dotProduct, smul_eq_mul]
      have hquad_scale : (∑ i : Fin S, dotProduct (((-dt) • g) i)
            (multiGaugeLaplacian G R κ ((-dt) • g) i))
          = dt ^ 2 * ∑ i : Fin S, dotProduct (g i) (multiGaugeLaplacian G R κ g i) := by
        have hLsmul : ∀ i, multiGaugeLaplacian G R κ ((-dt) • g) i = (-dt) • multiGaugeLaplacian G R κ g i := by
          intro i
          ext a
          simp only [multiGaugeLaplacian, Pi.smul_apply, Pi.add_apply, Pi.sub_apply,
            Matrix.mulVec_smul, Finset.sum_apply, smul_eq_mul]
          have hterm : ∀ j : Fin S, (G i j : ℝ) * (-dt * g i a - -dt * (R i j *ᵥ g j) a)
              = -dt * ((G i j : ℝ) * (g i a - (R i j *ᵥ g j) a)) := fun j => by ring
          simp_rw [hterm, ← Finset.mul_sum]; ring
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [hLsmul i]
        simp only [Pi.smul_apply, smul_dotProduct, dotProduct_smul, smul_eq_mul]
        ring
      have hgersh := multiGaugeLaplacian_gershgorin G hG R hR_orth hR_rec hd κ hκ_max g
      have hdrop_lb : dt * (1 - (dt / 2) * (2 * d_max + κ_max)) *
            ∑ i : Fin S, dotProduct (g i) (g i)
          ≤ multiGaugeEnergy G R κ h_ext z - multiGaugeEnergy G R κ h_ext z_next := by
        have hq_le : (1 / 2 : ℝ) * dt ^ 2 * (∑ i : Fin S, dotProduct (g i) (multiGaugeLaplacian G R κ g i))
            ≤ (1 / 2 : ℝ) * dt ^ 2 * ((2 * d_max + κ_max) * ∑ i : Fin S, dotProduct (g i) (g i)) :=
          mul_le_mul_of_nonneg_left hgersh (by positivity)
        have hex' : multiGaugeEnergy G R κ h_ext z_next - multiGaugeEnergy G R κ h_ext z
            = -dt * ∑ i : Fin S, dotProduct (g i) (g i)
              + (1 / 2 : ℝ) * dt ^ 2 * ∑ i : Fin S, dotProduct (g i) (multiGaugeLaplacian G R κ g i) := by
          rw [hex, hlin, hquad_scale]; ring
        linarith
      have hcap_id := hdiff_cap z z_next
      have hcap_lb : ρ * dt * (1 - (dt / 2) * (2 * d_max + κ_max)) *
            ∑ i : Fin S, dotProduct (g i) (g i)
          ≤ multiGaugeCapital G R κ h_ext E_ref ρ z_next
            - multiGaugeCapital G R κ h_ext E_ref ρ z := by
        rw [hcap_id]
        have hm := mul_le_mul_of_nonneg_left hdrop_lb hρ.le
        linarith
      have hgnorm_nn : 0 ≤ ∑ i : Fin S, dotProduct (g i) (g i) :=
        Finset.sum_nonneg fun i _ => dotProduct_self_nonneg _
      refine ⟨hcap_id, hcap_lb, ?_, ?_⟩
      · intro hdt hcfl
        have hfac : 0 ≤ dt * (1 - (dt / 2) * (2 * d_max + κ_max)) :=
          mul_nonneg hdt (by linarith)
        have hdrop_nn : 0 ≤ multiGaugeEnergy G R κ h_ext z - multiGaugeEnergy G R κ h_ext z_next :=
          le_trans (mul_nonneg hfac hgnorm_nn) hdrop_lb
        exact ⟨by linarith, by rw [hcap_id]; exact mul_nonneg hρ.le hdrop_nn⟩
      · intro hdt_pos hcfl_lt hg_ne
        have hgnorm_pos : 0 < ∑ i : Fin S, dotProduct (g i) (g i) := by
          have hex_g : ∃ i : Fin S, ∃ a : Fin D, g i a ≠ 0 := by
            by_contra hall; push Not at hall; apply hg_ne; ext i a; exact hall i a
          obtain ⟨i₀, a₀, ha₀⟩ := hex_g
          have h1 : 0 < dotProduct (g i₀) (g i₀) :=
            lt_of_lt_of_le (mul_self_pos.mpr ha₀)
              (Finset.single_le_sum (fun a _ => mul_self_nonneg (g i₀ a)) (Finset.mem_univ a₀))
          exact lt_of_lt_of_le h1
            (Finset.single_le_sum (fun i _ => dotProduct_self_nonneg (g i)) (Finset.mem_univ i₀))
        have hfac_pos : 0 < dt * (1 - (dt / 2) * (2 * d_max + κ_max)) :=
          mul_pos hdt_pos (by linarith)
        have hdrop_pos : 0 < multiGaugeEnergy G R κ h_ext z - multiGaugeEnergy G R κ h_ext z_next :=
          lt_of_lt_of_le (mul_pos hfac_pos hgnorm_pos) hdrop_lb
        exact ⟨by linarith, by rw [hcap_id]; exact mul_pos hρ hdrop_pos⟩
  · -- (b1) Unconditional single-slot = multi-slot (S = 1, G = 0, R = 1) specialization identity
    intro m D κ w R z_anc z
    have hdot_anc : (∑ j : Fin m, w j * dotProduct z (R j *ᵥ z_anc j))
        = dotProduct z (∑ j : Fin m, w j • (R j *ᵥ z_anc j)) := by
      rw [dotProduct_sum]
      refine Finset.sum_congr rfl fun j _ => by rw [dotProduct_smul, smul_eq_mul]
    unfold singleSlotGaugeEnergy multiGaugeEnergy
    rw [hdot_anc]
    simp [dotProduct_comm z]
    ring
  · -- (b2) Single-slot closed-form context-anchor equilibrium
    intro m D κ E_ref ρ hκ hρ w R z_anc
    dsimp only
    set h_anc : Fin D → ℝ := ∑ j : Fin m, w j • (R j *ᵥ z_anc j)
    set z_star : Fin D → ℝ := (1 / κ) • h_anc
    have hnorm_sum_le : ∀ (s : Finset (Fin m)) (f : Fin m → Fin D → ℝ),
        euclidNorm (∑ j ∈ s, f j) ≤ ∑ j ∈ s, euclidNorm (f j) := by
      intro s f
      classical
      induction s using Finset.induction_on with
      | empty => simp [euclidNorm_zero]
      | insert a s ha ih =>
        rw [Finset.sum_insert ha, Finset.sum_insert ha]
        exact le_trans (euclidNorm_add_le _ _) (add_le_add le_rfl ih)
    have hdot_anc : ∀ v : Fin D → ℝ,
        (∑ j : Fin m, w j * dotProduct v (R j *ᵥ z_anc j)) = dotProduct v h_anc := by
      intro v
      dsimp only [h_anc]
      rw [dotProduct_sum]
      refine Finset.sum_congr rfl fun j _ => by rw [dotProduct_smul, smul_eq_mul]
    have hz_star_bound : (∀ j, IsOrthogonal (R j)) →
        euclidNorm z_star ≤ (1 / κ) * ∑ j : Fin m, |w j| * euclidNorm (z_anc j) := by
      intro hR
      dsimp only [z_star, h_anc]
      rw [euclidNorm_smul, abs_of_pos (div_pos one_pos hκ)]
      refine mul_le_mul_of_nonneg_left ?_ (div_nonneg zero_le_one hκ.le)
      refine le_trans (hnorm_sum_le Finset.univ (fun j => w j • (R j *ᵥ z_anc j))) ?_
      refine Finset.sum_le_sum fun j _ => ?_
      rw [euclidNorm_smul, orth_preserves_euclidNorm (hR j).1 (z_anc j)]
    have hκ_zstar : κ • z_star = h_anc := by
      rw [show z_star = (1 / κ) • h_anc from rfl, smul_smul, mul_one_div_cancel hκ.ne', one_smul]
    have hgrad_eq : ∀ z : Fin D → ℝ, singleSlotGaugeGrad κ w R z_anc z = κ • (z - z_star) := by
      intro z
      unfold singleSlotGaugeGrad
      rw [smul_sub, hκ_zstar]
    have henergy_quad : ∀ z : Fin D → ℝ,
        singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_star
          = (κ / 2) * dotProduct (z - z_star) (z - z_star) := by
      intro z
      unfold singleSlotGaugeEnergy
      rw [hdot_anc z, hdot_anc z_star, ← hκ_zstar, dotProduct_sub_self_expand]
      simp only [dotProduct_smul, smul_eq_mul]
      ring
    have hcap_diff : ∀ z₁ z₂ : Fin D → ℝ,
        singleSlotGaugeCapital κ w R z_anc E_ref ρ z₂ - singleSlotGaugeCapital κ w R z_anc E_ref ρ z₁
          = ρ * (singleSlotGaugeEnergy κ w R z_anc z₁ - singleSlotGaugeEnergy κ w R z_anc z₂) := by
      intro z₁ z₂
      unfold singleSlotGaugeCapital Foundation.Rung0.capital
      ring
    have hdot_pos_of_ne : ∀ v : Fin D → ℝ, v ≠ 0 → 0 < dotProduct v v := by
      intro v hv
      have hex : ∃ a : Fin D, v a ≠ 0 := by
        by_contra h; push Not at h; exact hv (funext h)
      obtain ⟨a₀, ha₀⟩ := hex
      exact lt_of_lt_of_le (mul_self_pos.mpr ha₀)
        (Finset.single_le_sum (fun a _ => mul_self_nonneg (v a)) (Finset.mem_univ a₀))
    have hpart1 : ∀ z : Fin D → ℝ,
        (singleSlotGaugeGrad κ w R z_anc z = 0 ↔ z = z_star) ∧
        singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_star
          = (κ / 2) * dotProduct (z - z_star) (z - z_star) ∧
        singleSlotGaugeEnergy κ w R z_anc z_star ≤ singleSlotGaugeEnergy κ w R z_anc z ∧
        (z ≠ z_star → singleSlotGaugeEnergy κ w R z_anc z_star < singleSlotGaugeEnergy κ w R z_anc z) ∧
        singleSlotGaugeCapital κ w R z_anc E_ref ρ z
          ≤ singleSlotGaugeCapital κ w R z_anc E_ref ρ z_star := by
      intro z
      have hiff : singleSlotGaugeGrad κ w R z_anc z = 0 ↔ z = z_star := by
        rw [hgrad_eq z, smul_eq_zero, or_iff_right hκ.ne', sub_eq_zero]
      have hq := henergy_quad z
      have hle : singleSlotGaugeEnergy κ w R z_anc z_star ≤ singleSlotGaugeEnergy κ w R z_anc z := by
        have hnn : 0 ≤ (κ / 2) * dotProduct (z - z_star) (z - z_star) :=
          mul_nonneg (by linarith) (dotProduct_self_nonneg _)
        linarith
      have hstrict : z ≠ z_star →
          singleSlotGaugeEnergy κ w R z_anc z_star < singleSlotGaugeEnergy κ w R z_anc z := by
        intro hne
        have hp : 0 < (κ / 2) * dotProduct (z - z_star) (z - z_star) :=
          mul_pos (by linarith) (hdot_pos_of_ne _ (sub_ne_zero.mpr hne))
        linarith
      have hcap_le : singleSlotGaugeCapital κ w R z_anc E_ref ρ z
          ≤ singleSlotGaugeCapital κ w R z_anc E_ref ρ z_star := by
        have hd := hcap_diff z z_star
        have hnn : 0 ≤ ρ * (singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_star) :=
          mul_nonneg hρ.le (sub_nonneg.mpr hle)
        linarith
      exact ⟨hiff, hq, hle, hstrict, hcap_le⟩
    refine ⟨hz_star_bound, hpart1, fun z dt => ?_⟩
    set z_next := singleSlotEulerStep κ w R z_anc dt z
    have hcontr : z_next - z_star = (1 - dt * κ) • (z - z_star) := by
      dsimp only [z_next, singleSlotEulerStep]
      rw [hgrad_eq z]
      ext a
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      ring
    have hdrop : singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_next
        = dt * (1 - dt * κ / 2) *
            dotProduct (singleSlotGaugeGrad κ w R z_anc z) (singleSlotGaugeGrad κ w R z_anc z) := by
      have h1 := henergy_quad z
      have h2 := henergy_quad z_next
      rw [hcontr, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul] at h2
      rw [hgrad_eq z, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
      linarith
    have hcid := hcap_diff z z_next
    refine ⟨hcontr, hdrop, hcid, fun hdt hdt_lt => ?_⟩
    have hfac : 0 < dt * (1 - dt * κ / 2) := by
      have hlt2 : dt * κ < 2 := (lt_div_iff₀ hκ).mp hdt_lt
      exact mul_pos hdt (by linarith)
    have hdrop_nn : 0 ≤ singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_next := by
      rw [hdrop]
      exact mul_nonneg hfac.le (dotProduct_self_nonneg _)
    refine ⟨by linarith, by rw [hcid]; exact mul_nonneg hρ.le hdrop_nn, ?_⟩
    intro hg_ne
    have hdrop_pos : 0 < singleSlotGaugeEnergy κ w R z_anc z - singleSlotGaugeEnergy κ w R z_anc z_next := by
      rw [hdrop]
      exact mul_pos hfac (hdot_pos_of_ne _ hg_ne)
    exact ⟨by linarith, by rw [hcid]; exact mul_pos hρ hdrop_pos⟩

end InferenceGaugeRelaxation

/-! ============================================================================
    NON-VACUITY WITNESSES (KERNEL-CHECKED INSTANTIATIONS FOR ALL 6 THEOREMS)
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity witness for Theorem 1: explicit GLOBAL smooth solution `(C₁(t), C₂(t))` on `[0, ∞)`
with `e₁ = 2, e₂ = 1, η = 1/2, R² = 2, ρ₀ = 1` solving the exact shared-pool ODE everywhere,
verifying the entrywise Spine CLR reparametrization weld at `t = 0` (note `c_eff > 2`, outside
`[-1, 1]`, as disclosed in `SCOPE`), exact conservation `N₁(t) + N₂(t) = 2`, exact closed-form
ratio `N₂(t) / N₁(t) = exp(-t)`, and asymptotic detour extinction `N₂(t) → 0`. -/
example :
    let C₁ : ℝ → Fin 1 → ℝ := fun s _ => Real.sqrt (2 / (1 + Real.exp (-s)))
    let C₂ : ℝ → Fin 1 → ℝ := fun s _ => Real.sqrt (2 * Real.exp (-s) / (1 + Real.exp (-s)))
    (∀ x : Fin 1 ⊕ Fin 1,
      0 < Bessel.R0 (Sum.elim (C₁ 0) (C₂ 0) x) ∧
      (1 / 2 : ℝ) * BudgetRule.sqDrift (efficiencyBankGain 2 1 (C₁ 0) (C₂ 0))
          (Sum.elim (C₁ 0) (C₂ 0)) x
        = Foundation.Rung0.clrDrift (1 / 2)
            (1 / BudgetRule.sqPrice (efficiencyBankGain 2 1 (C₁ 0) (C₂ 0)) (Sum.elim (C₁ 0) (C₂ 0)))
            (efficiencyBankGain 2 1 (C₁ 0) (C₂ 0) x / Bessel.R0 (Sum.elim (C₁ 0) (C₂ 0) x))
            (Sum.elim (C₁ 0) (C₂ 0) x)) ∧
    (∀ t : ℝ, 0 ≤ t →
      bankSqCapital (C₁ t) + bankSqCapital (C₂ t) = 2 ∧
      bankSqCapital (C₂ t) / bankSqCapital (C₁ t) = Real.exp (-t)) ∧
    Filter.Tendsto (fun t => bankSqCapital (C₂ t)) Filter.atTop (nhds 0) ∧
    Filter.Tendsto (fun t => bankSqCapital (C₁ t)) Filter.atTop (nhds 2) := by
  dsimp only
  let C₁ : ℝ → Fin 1 → ℝ := fun s _ => Real.sqrt (2 / (1 + Real.exp (-s)))
  let C₂ : ℝ → Fin 1 → ℝ := fun s _ => Real.sqrt (2 * Real.exp (-s) / (1 + Real.exp (-s)))
  have hden_pos : ∀ s : ℝ, 0 < 1 + Real.exp (-s) := fun s => by positivity
  have hN₁ : ∀ s : ℝ, bankSqCapital (C₁ s) = 2 / (1 + Real.exp (-s)) := by
    intro s
    simp only [bankSqCapital, Fin.sum_univ_one, C₁]
    exact Real.sq_sqrt (by positivity)
  have hN₂ : ∀ s : ℝ, bankSqCapital (C₂ s) = 2 * Real.exp (-s) / (1 + Real.exp (-s)) := by
    intro s
    simp only [bankSqCapital, Fin.sum_univ_one, C₂]
    exact Real.sq_sqrt (by positivity)
  have hpos : ∀ s : ℝ, 0 ≤ s → 0 < bankSqCapital (C₁ s) ∧ 0 < bankSqCapital (C₂ s) := by
    intro s _
    rw [hN₁ s, hN₂ s]
    exact ⟨by positivity, by positivity⟩
  have hode : ∀ s : ℝ, 0 ≤ s →
      (∀ e : Fin 1, HasDerivAt (fun u => C₁ u e)
        ((1 / 2 : ℝ) * BudgetRule.sqDrift (efficiencyBankGain 2 1 (C₁ s) (C₂ s))
          (Sum.elim (C₁ s) (C₂ s)) (Sum.inl e)) s) ∧
      (∀ e : Fin 1, HasDerivAt (fun u => C₂ u e)
        ((1 / 2 : ℝ) * BudgetRule.sqDrift (efficiencyBankGain 2 1 (C₁ s) (C₂ s))
          (Sum.elim (C₁ s) (C₂ s)) (Sum.inr e)) s) := by
    intro s _
    have hexp_d : HasDerivAt (fun u : ℝ => Real.exp (-u)) (-Real.exp (-s)) s := by
      have h1 := (hasDerivAt_neg s).exp
      simpa [mul_comm] using h1
    have hden_d : HasDerivAt (fun u : ℝ => 1 + Real.exp (-u)) (-Real.exp (-s)) s :=
      hexp_d.const_add 1
    have hprice : BudgetRule.sqPrice (efficiencyBankGain 2 1 (C₁ s) (C₂ s))
        (Sum.elim (C₁ s) (C₂ s))
        = (2 + Real.exp (-s)) / (2 * (1 + Real.exp (-s))) := by
      rw [efficiency_sqPrice_eq, hN₁ s, hN₂ s]
      have hd : (1 + Real.exp (-s)) ≠ 0 := (hden_pos s).ne'
      field_simp [hd]
    constructor
    · intro e
      have hf : HasDerivAt (fun u : ℝ => 2 / (1 + Real.exp (-u)))
          (2 * Real.exp (-s) / (1 + Real.exp (-s)) ^ 2) s := by
        have hq := (hasDerivAt_const s (2 : ℝ)).div hden_d (hden_pos s).ne'
        refine hq.congr_deriv ?_
        ring
      have hsq := hf.sqrt (by positivity)
      refine hsq.congr_deriv ?_
      unfold BudgetRule.sqDrift
      rw [hprice]
      unfold efficiencyBankGain
      simp only [Sum.elim_inl]
      have hd : (1 + Real.exp (-s)) ≠ 0 := (hden_pos s).ne'
      have hrt_pos : 0 < Real.sqrt (2 / (1 + Real.exp (-s))) := Real.sqrt_pos.mpr (by positivity)
      have hrt_sq : Real.sqrt (2 / (1 + Real.exp (-s))) ^ 2
          = 2 / (1 + Real.exp (-s)) := Real.sq_sqrt (by positivity)
      change 2 * Real.exp (-s) / (1 + Real.exp (-s)) ^ 2 / (2 * Real.sqrt (2 / (1 + Real.exp (-s)))) = _
      dsimp only [C₁]
      field_simp [hd, hrt_pos.ne']
      rw [hrt_sq]
      field_simp [hd]
      ring
    · intro e
      have hf : HasDerivAt (fun u : ℝ => 2 * Real.exp (-u) / (1 + Real.exp (-u)))
          (-2 * Real.exp (-s) / (1 + Real.exp (-s)) ^ 2) s := by
        have hnum := hexp_d.const_mul 2
        have hq := hnum.div hden_d (hden_pos s).ne'
        refine hq.congr_deriv ?_
        ring
      have hsq := hf.sqrt (by positivity)
      refine hsq.congr_deriv ?_
      unfold BudgetRule.sqDrift
      rw [hprice]
      unfold efficiencyBankGain
      simp only [Sum.elim_inr]
      have hd : (1 + Real.exp (-s)) ≠ 0 := (hden_pos s).ne'
      have hrt_pos : 0 < Real.sqrt (2 * Real.exp (-s) / (1 + Real.exp (-s))) :=
        Real.sqrt_pos.mpr (by positivity)
      have hrt_sq : Real.sqrt (2 * Real.exp (-s) / (1 + Real.exp (-s))) ^ 2
          = 2 * Real.exp (-s) / (1 + Real.exp (-s)) := Real.sq_sqrt (by positivity)
      change -2 * Real.exp (-s) / (1 + Real.exp (-s)) ^ 2 /
          (2 * Real.sqrt (2 * Real.exp (-s) / (1 + Real.exp (-s)))) = _
      dsimp only [C₂]
      field_simp [hd, hrt_pos.ne']
      rw [hrt_sq]
      field_simp [hd]
      ring
  have hfull := thermodynamic_habit_pruning_efficiency_selection C₁ C₂ 2 1 (1 / 2)
  have hord : (0 : ℝ) < 1 ∧ (1 : ℝ) < 2 :=
    hfull.1 2 1 2 (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hclr0 : ∀ x : Fin 1 ⊕ Fin 1,
      0 < Bessel.R0 (Sum.elim (C₁ 0) (C₂ 0) x) ∧
      (1 / 2 : ℝ) * BudgetRule.sqDrift (efficiencyBankGain 2 1 (C₁ 0) (C₂ 0))
          (Sum.elim (C₁ 0) (C₂ 0)) x
        = Foundation.Rung0.clrDrift (1 / 2)
            (1 / BudgetRule.sqPrice (efficiencyBankGain 2 1 (C₁ 0) (C₂ 0)) (Sum.elim (C₁ 0) (C₂ 0)))
            (efficiencyBankGain 2 1 (C₁ 0) (C₂ 0) x / Bessel.R0 (Sum.elim (C₁ 0) (C₂ 0) x))
            (Sum.elim (C₁ 0) (C₂ 0) x) := fun x =>
    hfull.2.1.1 0 x (by
      cases x with
      | inl e => simp [C₁]
      | inr e => simp [C₂])
  have hthm := hfull.2.2 hpos hode
  have htend := hthm.2.2 hord.2 (by norm_num)
  have hRsq : bankSqCapital (C₁ 0) + bankSqCapital (C₂ 0) = 2 := by
    rw [hN₁ 0, hN₂ 0]; norm_num
  have hρ0 : bankSqCapital (C₂ 0) / bankSqCapital (C₁ 0) = 1 := by
    rw [hN₁ 0, hN₂ 0]; norm_num
  refine ⟨hclr0, fun t ht => ?_, htend.2.1, ?_⟩
  · have hct := hthm.2.1 t ht
    rw [hRsq, hρ0] at hct
    refine ⟨hct.1, ?_⟩
    have hratio : bankSqCapital (C₂ t) / bankSqCapital (C₁ t)
        = 1 * Real.exp (-(2 * (1 / 2 : ℝ) * (2 - 1)) * t) := hct.2.1
    change bankSqCapital (C₂ t) / bankSqCapital (C₁ t) = Real.exp (-t)
    rw [hratio]
    norm_num
  · rw [hRsq] at htend
    exact htend.2.2

/-- Non-vacuity witness for Theorem 2: non-degenerate 2D corridor/doorway/shortcut vectors
(`v_ψ = ![1, 0]`, habit `v_hab = ![-1, -1]` opposing BOTH doorway `u_door = ![0, 1]` and shortcut
`u_short = ![1, 0]`, curiosity `v_cur = ![0, 1]`) paired with a 4-site disconnected lattice
(`A = {0, 1}` with internal conductance `g 0 1 = 1` and active component `{2, 3}` with `g 2 3 = 1`,
`S = ![0, 0, 2, 0]`, nonzero equilibrium `ψ* = ![0, 0, 4/3, 2/3]`), instantiating (a3) near-saturation
bound, (a4) strict pre-saturation blindness at `w_val = 3/4 > w_crit = 1/2`, (b1) cut-room zero-flux &
`snrGatedDrive (id (bondFlux g ψ* 0 1)) 0 = v_hab`, (b2) binding shortcut threshold `B/(1+B) = 1/2`
(negative alignment at `w_ψ = 1/4, g_nov = 0`, strictly positive alignment at `w_ψ = 3/4, g_nov = 1/2`),
and (b3) Hill-gate doorway preservation at `w_ψ = 1/2` (`g_crit = 1/2`, `K_nov = 1, I_t = 2`). -/
example :
    let v_ψ : Fin 2 → ℝ := ![1, 0]
    let v_hab : Fin 2 → ℝ := ![-1, -1]
    let v_cur : Fin 2 → ℝ := ![0, 1]
    let u_door : Fin 2 → ℝ := ![0, 1]
    let u_short : Fin 2 → ℝ := ![1, 0]
    let g_lat : Coupling (Fin 4) :=
      ![![0, 1, 0, 0], ![1, 0, 0, 0], ![0, 0, 0, 1], ![0, 0, 1, 0]]
    let ψ_lat : Fin 4 → ℝ := ![0, 0, 4 / 3, 2 / 3]
    ψ_lat 2 ≠ 0 ∧
    dotProduct (uncondBlend (3 / 4) v_hab v_cur) u_door ≤ 1 / 4 ∧
    dotProduct (uncondBlend (3 / 4) v_hab v_cur) u_door < 0 ∧
    (∀ u ∈ ({0, 1} : Finset (Fin 4)), ∀ v : Fin 4, bondFlux g_lat ψ_lat u v = 0) ∧
    snrGatedDrive (id (bondFlux g_lat ψ_lat 0 1)) 0 v_ψ v_hab v_cur = v_hab ∧
    dotProduct (snrGatedDrive (1 / 4) 0 v_ψ v_hab v_cur) u_short < 0 ∧
    0 < dotProduct (snrGatedDrive (3 / 4) (1 / 2) v_ψ v_hab v_cur) u_short ∧
    0 < dotProduct (snrGatedDrive (1 / 2) (hillGate 1 2) v_ψ v_hab v_cur) u_door := by
  dsimp only
  let v_ψ : Fin 2 → ℝ := ![1, 0]
  let v_hab : Fin 2 → ℝ := ![-1, -1]
  let v_cur : Fin 2 → ℝ := ![0, 1]
  let u_door : Fin 2 → ℝ := ![0, 1]
  let u_short : Fin 2 → ℝ := ![1, 0]
  let g_lat : Coupling (Fin 4) :=
    ![![0, 1, 0, 0], ![1, 0, 0, 0], ![0, 0, 0, 1], ![0, 0, 1, 0]]
  let S_lat : Fin 4 → ℝ := ![0, 0, 2, 0]
  let ψ_lat : Fin 4 → ℝ := ![0, 0, 4 / 3, 2 / 3]
  let A : Finset (Fin 4) := {0, 1}
  have hthm := free_energy_snr_arbitration_doorway_preservation v_ψ v_hab v_cur u_door
  have hhab_d : dotProduct v_hab u_door = -1 := by simp [v_hab, u_door, dotProduct]
  have hcur_d : dotProduct v_cur u_door = 1 := by simp [v_cur, u_door, dotProduct]
  have hψ_d : dotProduct v_ψ u_door = 0 := by simp [v_ψ, u_door, dotProduct]
  have hψ_s : dotProduct v_ψ u_short = 1 := by simp [v_ψ, u_short, dotProduct]
  have hhab_s : dotProduct v_hab u_short = -1 := by simp [v_hab, u_short, dotProduct]
  have hcur_s : dotProduct v_cur u_short = 0 := by simp [v_cur, u_short, dotProduct]
  have ha3 := (hthm.1.2.2.1 v_hab (3 / 4) (1 / 4) (by linarith)
    (by rw [hcur_d]; norm_num) (by norm_num)).2.2 (by norm_num) (by linarith)
  have ha4 := ((hthm.1.2.2.2 v_hab (by linarith) (by linarith)).2.2.2 (3 / 4)).mpr (by
    rw [hcur_d, hhab_d]; norm_num)
  have hg_symm : ∀ u v : Fin 4, g_lat u v = g_lat v u := by
    intro u v; fin_cases u <;> fin_cases v <;> rfl
  have hcut : ∀ u ∈ A, ∀ v : Fin 4, v ∉ A → g_lat u v = 0 := by
    intro u hu v hv
    fin_cases u <;> fin_cases v <;> simp [A, g_lat] at hu hv ⊢
  have hS : ∀ u ∈ A, S_lat u = 0 := by
    intro u hu; fin_cases u <;> simp [A, S_lat] at hu ⊢
  have hsol : screenedLaplacian g_lat 1 (fun _ => 1) ψ_lat = S_lat := by
    ext u
    fin_cases u <;> simp [screenedLaplacian, g_lat, ψ_lat, S_lat, Fin.sum_univ_four] <;> norm_num
  have hcut_res := hthm.2.2.1.2 g_lat hg_symm A hcut 1 (by norm_num) (fun _ => 1) S_lat ψ_lat
    (fun _ => one_pos) hS hsol
  have hb2_neg : dotProduct (snrGatedDrive (1 / 4) 0 v_ψ v_hab v_cur) u_short < 0 := by
    rw [dotProduct_snrGatedDrive, hψ_s, hhab_s, hcur_s]; norm_num
  have hb2 := hthm.2.2.2.1.2.2 u_short 1 (3 / 4) (1 / 2) (by linarith) (by norm_num)
    (by linarith) (by linarith) (by norm_num) (by norm_num) (by rw [hψ_s]; norm_num) (by norm_num)
  have hhill_iff := (hthm.2.2.2.2.2 1 2 one_pos (by norm_num)).2.2.2 (1 / 2) (by norm_num)
  have hhill_gt : (1 / 2 : ℝ) < hillGate 1 2 := hhill_iff.mpr (by norm_num)
  have hb3_iff := (hthm.2.2.2.2.1 (1 / 2) (by norm_num) (by linarith)).1 (hillGate 1 2)
  have hb3 : 0 < dotProduct (snrGatedDrive (1 / 2) (hillGate 1 2) v_ψ v_hab v_cur) u_door :=
    hb3_iff.mpr (by rw [hψ_d, hhab_d, hcur_d]; linarith)
  refine ⟨by change (4 / 3 : ℝ) ≠ 0; norm_num, ha3, ha4, hcut_res.2.1,
    hcut_res.2.2 id rfl 0 (by simp [A]) 1, hb2_neg, hb2, hb3⟩

/-- Non-vacuity witness for Theorem 3: 5-unit directed `ChiralRing` (`m = 4`, `g = 1`, `q = 1`)
produces strictly positive `Spine.canonPhaseFlow` circulation `sin(lag 5 1) > 0` while the symmetric
reciprocal ring gives `0`, and on a vertical wall (`n = unitVec 0`, `dist* = 1, k = 1, σ = sin(lag 5 1)`)
the explicit orbit `p(t) = (1 + e^{-t}) • n + (σ t) • J n` satisfies exact exponential clearance
convergence `|dist(t) - 1| = exp(-t)` (`dist(t) → 1`) while sweeping tangentially at exact speed
`sin(lag 5 1) > 0` (linked directly via Theorem 3's Spine ring-to-orbit clause). -/
example :
    let σ := Real.sin (ChiralRing.lag 5 1)
    let n : SLPlane := unitVec 0
    let p : ℝ → SLPlane := fun t => (1 + Real.exp (-t)) • n + (σ * t) • slQuarterTurn n
    0 < σ ∧
    Spine.canonPhaseFlow (chiralRingCoupling 4 1) 0 0
      (Spine.unitState (ChiralRing.twist (n := 5) 1 0)) 0 = σ ∧
    Spine.canonPhaseFlow (reciprocalRingCoupling 4 1) 0 0
      (Spine.unitState (ChiralRing.twist (n := 5) 1 0)) 0 = 0 ∧
    (∀ t : ℝ, 0 ≤ t → |inner ℝ (p t - 0) n - 1| = Real.exp (-t)) ∧
    Filter.Tendsto (fun t => inner ℝ (p t - 0) n) Filter.atTop (nhds 1) ∧
    (∀ t : ℝ, 0 ≤ t → inner ℝ (p t - 0) (slQuarterTurn n) = σ * t) ∧
    0 < |inner ℝ (wallVelocity (fun x => 1 * (1 - x)) n
      (1 * Spine.canonPhaseFlow (chiralRingCoupling 4 1) 0 0
        (Spine.unitState (ChiralRing.twist (n := 5) 1 0)) 0) 1) (slQuarterTurn n)| := by
  dsimp only
  set σ := Real.sin (ChiralRing.lag 5 1)
  have hσ_pos : 0 < σ := ChiralRing.five_units_circulate.1
  set n : SLPlane := unitVec 0
  have hn : inner ℝ n n = 1 := unitVec_inner_self 0
  let p : ℝ → SLPlane := fun t => (1 + Real.exp (-t)) • n + (σ * t) • slQuarterTurn n
  have hthm := whisker_chiral_wall_following_invariance 0 n hn
  have hring := hthm.1.2.2.2.2.2.2.2 4 1 1 0 0
  have hp_ode : ∀ s : ℝ, 0 ≤ s →
      HasDerivAt p (wallVelocity (fun x => 1 * (1 - x)) n σ (inner ℝ (p s - 0) n)) s := by
    intro s _
    have hd_val : inner ℝ (p s - 0) n = 1 + Real.exp (-s) := by
      simp only [p, sub_zero, inner_add_left, real_inner_smul_left, hn,
        show inner ℝ (slQuarterTurn n) n = 0 from by rw [real_inner_comm]; exact hthm.1.1]
      ring
    have h1 : HasDerivAt (fun u : ℝ => 1 + Real.exp (-u)) (-Real.exp (-s)) s := by
      simpa using ((hasDerivAt_neg s).exp).const_add (1 : ℝ)
    have h2 : HasDerivAt (fun u : ℝ => σ * u) σ s := by
      simpa using (hasDerivAt_id s).const_mul σ
    have hsum := (h1.smul_const n).add (h2.smul_const (slQuarterTurn n))
    refine hsum.congr_deriv ?_
    unfold wallVelocity
    rw [hd_val]
    congr 1
    · congr 1; ring
  have horb := hthm.2.2.1 1 1 σ p hp_ode
  have hlink := (hthm.2.2.2 4 1 1 0 1 0 (fun x => 1 * (1 - x)) 1).2.1
    one_ne_zero (by norm_num) hσ_pos.ne'
  have hd0 : inner ℝ (p 0 - 0) n = 2 := by
    simp only [p, neg_zero, Real.exp_zero, mul_zero, zero_smul, add_zero, sub_zero,
      real_inner_smul_left, hn]
    norm_num
  have hst0 : inner ℝ (p 0 - 0) (slQuarterTurn n) = 0 := by
    simp [p, real_inner_smul_left, hthm.1.1]
  refine ⟨hσ_pos, by simpa [σ] using hring.1, hring.2.2, ?_, horb.2.2.2.1 one_pos, ?_, hlink⟩
  · intro t ht
    have habs := (horb.2.2.1 t ht).2.1
    dsimp only at habs
    rw [hd0] at habs
    have h21 : |(2 : ℝ) - 1| = 1 := by norm_num
    rw [h21, one_mul, neg_one_mul] at habs
    exact habs
  · intro t ht
    have hst := (horb.2.2.1 t ht).2.2
    linarith

/-- Non-vacuity witness for Theorem 4:
- Rectangular `D = 2, N = 3` Procrustes optimality (`U = !![1, 0, 1; 0, 1, 0]`,
  `V = !![0, -1, 0; 1, 0, 2]`) instantiating the SVD global-optimality block of Theorem 4(a),
  proving `∃ R*, IsOrthogonal R*` with strictly positive optimal residual `frobSq (R* * U - V) = 1 > 0`
  strictly beating the identity alignment (`frobSq (1 * U - V) = 9`) and attaining `motherEnergy = -4`;
- Explicit `D = 3` `SO(3)` non-commutativity witness (`gaugeRot01 3`, `gaugeRot12 3`, `z₀ = e₀`)
  certifying `IsOrthogonal`, `det = 1`, exact vector separation `√2 > 0`, AND exact `+1`
  `MotherPrimitive.motherEnergy` reversal gap (`-1` for `R_verb * R_subj` vs `0` for `R_subj * R_verb`). -/
example :
    let U : Matrix (Fin 2) (Fin 3) ℝ := !![1, 0, 1; 0, 1, 0]
    let V : Matrix (Fin 2) (Fin 3) ℝ := !![0, -1, 0; 1, 0, 2]
    let R_subj := gaugeRot01 3
    let R_verb := gaugeRot12 3
    let z₀ : Fin 3 → ℝ := Pi.single (0 : Fin 3) 1
    let U_col := colVec z₀
    let V_col := colVec ((R_verb * R_subj) *ᵥ z₀)
    (∃ R_star : Matrix (Fin 2) (Fin 2) ℝ,
      IsOrthogonal R_star ∧
      0 < frobSq (R_star * U - V) ∧
      frobSq (R_star * U - V) = 1 ∧
      frobSq (R_star * U - V) < frobSq ((1 : Matrix (Fin 2) (Fin 2) ℝ) * U - V) ∧
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 3) R_star)
        ![embedRectToComplex V, embedRectToComplex U] = -4) ∧
    IsOrthogonal R_subj ∧ R_subj.det = 1 ∧
    IsOrthogonal R_verb ∧ R_verb.det = 1 ∧
    euclidNorm z₀ = 1 ∧
    euclidNorm ((R_verb * R_subj) *ᵥ z₀ - (R_subj * R_verb) *ᵥ z₀) = Real.sqrt 2 ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_verb * R_subj))
      ![embedRectToComplex V_col, embedRectToComplex U_col] = -1 ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (R_subj * R_verb))
      ![embedRectToComplex V_col, embedRectToComplex U_col] = 0 := by
  dsimp only
  let U : Matrix (Fin 2) (Fin 3) ℝ := !![1, 0, 1; 0, 1, 0]
  let V : Matrix (Fin 2) (Fin 3) ℝ := !![0, -1, 0; 1, 0, 2]
  let R₀ : Matrix (Fin 2) (Fin 2) ℝ := !![0, -1; 1, 0]
  have hR₀ : IsOrthogonal R₀ := by
    rw [isOrthogonal_iff_transpose_mul_self]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [R₀, Matrix.mul_apply, Fin.sum_univ_two]
  have h1 : IsOrthogonal (1 : Matrix (Fin 2) (Fin 2) ℝ) := ⟨by simp, by simp⟩
  have hthm := procrustes_gauge_transport_exact_optimality_and_noncommutativity
  obtain ⟨P, Q, σ, hP, hQ, hσ, hSVD, hRstar, htr_opt, _, hm_opt, hopt⟩ := (hthm.1 U V).2.2
  have hRstar_le_R0 := (hopt R₀ hR₀).2.1
  have hf_R0 : frobSq (R₀ * U - V) = 1 := by
    unfold frobSq
    simp [R₀, U, V, Fin.sum_univ_two, Fin.sum_univ_three]
    norm_num
  have hf_1 : frobSq ((1 : Matrix (Fin 2) (Fin 2) ℝ) * U - V) = 9 := by
    unfold frobSq
    simp [U, V, Fin.sum_univ_two, Fin.sum_univ_three]
    norm_num
  have hVU_svd : V * Uᵀ = R₀ * Matrix.diagonal ![3, 1] * (1 : Matrix (Fin 2) (Fin 2) ℝ)ᵀ := by
    rw [Matrix.transpose_one, Matrix.mul_one]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [U, V, R₀, Matrix.mul_apply, Fin.sum_univ_two, Fin.sum_univ_three]
    norm_num
  have htr_ub : Matrix.trace ((P * Qᵀ)ᵀ * (V * Uᵀ)) ≤ 4 := by
    rw [hVU_svd]
    have hle := trace_mul_svd_le_sum_sv (![3, 1] : Fin 2 → ℝ) hR₀ h1 hRstar
      (fun k => by fin_cases k <;> norm_num)
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one] at hle
    linarith
  have hf_U : frobSq U = 3 := by
    unfold frobSq; simp [U, Fin.sum_univ_two, Fin.sum_univ_three]; norm_num
  have hf_V : frobSq V = 6 := by
    unfold frobSq; simp [V, Fin.sum_univ_two, Fin.sum_univ_three]; norm_num
  have hf_eq_Rstar := ((hthm.1 U V).2.1 (P * Qᵀ) hRstar).2.2.1
  have hf_lb : 1 ≤ frobSq ((P * Qᵀ) * U - V) := by
    rw [hf_eq_Rstar, hf_U, hf_V]
    linarith
  have hf_exact : frobSq ((P * Qᵀ) * U - V) = 1 := le_antisymm (by linarith) hf_lb
  have hm_exact : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 3) (P * Qᵀ))
      ![embedRectToComplex V, embedRectToComplex U] = -4 := by
    have hm_link := ((hthm.1 U V).2.1 (P * Qᵀ) hRstar).2.2.2
    rw [hf_exact, hf_U, hf_V] at hm_link
    linarith
  have hb1 := hthm.2.1 3 le_rfl
  refine ⟨⟨P * Qᵀ, hRstar, by linarith, hf_exact, by linarith, hm_exact⟩,
    hb1.1, hb1.2.1, hb1.2.2.1, hb1.2.2.2.1, hb1.2.2.2.2.1,
    hb1.2.2.2.2.2.2.1, hb1.2.2.2.2.2.2.2.2.1, hb1.2.2.2.2.2.2.2.2.2⟩

/-- Non-vacuity witness for Theorem 5: non-degenerate `D = 2` rational-rotation witness with
NON-IDENTITY semantic step (`step true = Bool.not`, `step false = id`), separation `δ = 2`
(`z true = ![1, 0]`, `z false = ![-1, 0]`), `pref = [false]`, `clause = [true, true, true]`,
`suff = [false]` (`w.length = 5`, `w_fold.length = 3`, ground-truth target `applyChain step w true = false ≠ true`):
- clause hop `R true = !![-3/5, -4/5; 4/5, -3/5]` (1-hop error `2/√5`), outer hop
  `R false = !![40/41, -9/41; 9/41, 40/41]` (nonzero 1-hop error `√82/41 ≤ 1/4 = ε`);
- NON-IDENTITY locked super-node `R_locked = !![-40/41, -9/41; 9/41, -40/41]` with NONZERO clause
  residual `0 < euclidNorm (R_locked *ᵥ z true - z false) = √82/41 ≤ 1/4 = ε_super`;
- instantiates Part (a) (`IsOrthogonal (relChain R clause)` and exact associativity), Part (b)
  (non-trivial ground-truth preservation `= false`, flat transport strictly misclassifying to `z true`,
  while folded transport certified by Theorem 5 strictly retrieves `z false` with margin `≥ 1/2`),
  and Part (c) (`npd comp 5 = 1 + npd comp 3 ∧ npd comp 5 = 1`). -/
example :
    let z : Bool → Fin 2 → ℝ := fun b => if b then ![1, 0] else ![-1, 0]
    let R : Bool → Matrix (Fin 2) (Fin 2) ℝ := fun b =>
      if b then !![-(3 / 5), -(4 / 5); 4 / 5, -(3 / 5)]
      else !![40 / 41, -(9 / 41); 9 / 41, 40 / 41]
    let R_locked : Matrix (Fin 2) (Fin 2) ℝ := !![-(40 / 41), -(9 / 41); 9 / 41, -(40 / 41)]
    let step : Bool → Bool → Bool := fun a b => if a then !b else b
    let pref : List Bool := [false]
    let clause : List Bool := [true, true, true]
    let suff : List Bool := [false]
    let w := pref ++ clause ++ suff
    let w_fold := foldedWord pref suff
    let comp : ℕ → ℕ := fun n => if n = 5 then 3 else if n < 2 then n else 1
    IsOrthogonal (relChain R clause) ∧
    relChain R w = relChain R pref * relChain R clause * relChain R suff ∧
    w_fold.length = 3 ∧
    w.length = 5 ∧
    applyChain (foldedStep step clause) w_fold true = false ∧
    0 < euclidNorm (R_locked *ᵥ z true - z false) ∧
    euclidNorm (relChain R w *ᵥ z true - z true)
      < euclidNorm (relChain R w *ᵥ z true - z false) ∧
    euclidNorm (relChain (foldedRel R R_locked) w_fold *ᵥ z true - z false)
      < euclidNorm (relChain (foldedRel R R_locked) w_fold *ᵥ z true - z true) ∧
    (1 / 2 : ℝ) ≤
      euclidNorm (relChain (foldedRel R R_locked) w_fold *ᵥ z true - z true)
        - euclidNorm (relChain (foldedRel R R_locked) w_fold *ᵥ z true - z false) ∧
    npd comp 5 = 1 + npd comp 3 ∧
    npd comp 5 = 1 := by
  dsimp only
  let z : Bool → Fin 2 → ℝ := fun b => if b then ![1, 0] else ![-1, 0]
  let R : Bool → Matrix (Fin 2) (Fin 2) ℝ := fun b =>
    if b then !![-(3 / 5), -(4 / 5); 4 / 5, -(3 / 5)]
    else !![40 / 41, -(9 / 41); 9 / 41, 40 / 41]
  let R_locked : Matrix (Fin 2) (Fin 2) ℝ := !![-(40 / 41), -(9 / 41); 9 / 41, -(40 / 41)]
  let step : Bool → Bool → Bool := fun a b => if a then !b else b
  let pref : List Bool := [false]
  let clause : List Bool := [true, true, true]
  let suff : List Bool := [false]
  let comp : ℕ → ℕ := fun n => if n = 5 then 3 else if n < 2 then n else 1
  have hR_orth : ∀ a : Bool, (R a)ᵀ * R a = 1 := by
    intro a; cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [R, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num
  have hRlock_orth : R_lockedᵀ * R_locked = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [R_locked, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num
  have hthm := recursive_npd_clause_folding_exact_gauge_associativity z R step hR_orth pref clause suff
  have hlen_f : (foldedWord pref suff).length = 3 := by
    have h := hthm.2.1.1; simp [pref, suff] at h; exact h
  have hlen_w : (pref ++ clause ++ suff).length = 5 := by simp [pref, clause, suff]
  have hgt_eq : applyChain (foldedStep step clause) (foldedWord pref suff) true = false := by
    rw [hthm.2.1.2.2.2.1 true]; rfl
  have hsep : ∀ c₁ c₂ : Bool, c₁ ≠ c₂ → (2 : ℝ) ≤ euclidNorm (z c₁ - z c₂) := by
    intro c₁ c₂ hne
    cases c₁ <;> cases c₂
    · exact absurd rfl hne
    · unfold euclidNorm dotProduct
      simp only [z, Fin.sum_univ_two, Pi.sub_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
        ↓reduceIte, Bool.false_eq_true]
      norm_num
    · unfold euclidNorm dotProduct
      simp only [z, Fin.sum_univ_two, Pi.sub_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
        ↓reduceIte, Bool.false_eq_true]
      norm_num
    · exact absurd rfl hne
  have hloc_false : ∀ b : Bool, PathLocalErr z R step (1 / 4) [false] b := by
    intro b
    refine ⟨?_, trivial⟩
    have hsq : dotProduct (R false *ᵥ z b - z (step false b)) (R false *ᵥ z b - z (step false b))
        ≤ (1 / 4 : ℝ) ^ 2 := by
      cases b <;> simp [R, z, step, dotProduct, Fin.sum_univ_two] <;> norm_num
    calc euclidNorm (R false *ᵥ z b - z (step false b))
        = Real.sqrt (dotProduct (R false *ᵥ z b - z (step false b))
            (R false *ᵥ z b - z (step false b))) := rfl
      _ ≤ Real.sqrt ((1 / 4 : ℝ) ^ 2) := Real.sqrt_le_sqrt hsq
      _ = 1 / 4 := Real.sqrt_sq (by norm_num)
  have hcl_pos : 0 < euclidNorm (R_locked *ᵥ z true - z false) := by
    unfold euclidNorm
    apply Real.sqrt_pos.mpr
    simp [R_locked, z, dotProduct, Fin.sum_univ_two]
    norm_num
  have hcl_err : euclidNorm (R_locked *ᵥ z (applyChain step suff true) -
      z (applyChain step (clause ++ suff) true)) ≤ (1 / 4 : ℝ) := by
    have hs1 : applyChain step suff true = true := rfl
    have hs2 : applyChain step (clause ++ suff) true = false := rfl
    rw [hs1, hs2]
    have hsq : dotProduct (R_locked *ᵥ z true - z false) (R_locked *ᵥ z true - z false)
        ≤ (1 / 4 : ℝ) ^ 2 := by
      simp [R_locked, z, dotProduct, Fin.sum_univ_two]
      norm_num
    calc euclidNorm (R_locked *ᵥ z true - z false)
        = Real.sqrt (dotProduct (R_locked *ᵥ z true - z false) (R_locked *ᵥ z true - z false)) := rfl
      _ ≤ Real.sqrt ((1 / 4 : ℝ) ^ 2) := Real.sqrt_le_sqrt hsq
      _ = 1 / 4 := Real.sqrt_sq (by norm_num)
  have hfold_res := (hthm.2.1.2.2.2.2 R_locked true (1 / 4) (1 / 4) hRlock_orth
    (hloc_false true) (by exact hloc_false false) hcl_err).2.2.2
    2 hsep (by norm_num [pref, suff]) true (by decide)
  have hflat_fail : euclidNorm (relChain R (pref ++ clause ++ suff) *ᵥ z true - z true)
      < euclidNorm (relChain R (pref ++ clause ++ suff) *ᵥ z true - z false) := by
    unfold euclidNorm
    apply Real.sqrt_lt_sqrt (dotProduct_self_nonneg _)
    simp only [pref, clause, suff, List.cons_append, List.nil_append,
      relChain, Matrix.mul_one, R, z, ↓reduceIte, Bool.false_eq_true,
      Matrix.mulVec, Matrix.mul_apply, dotProduct, Fin.sum_univ_two,
      Pi.sub_apply, Matrix.cons_val_zero, Matrix.cons_val_one]
    norm_num
  have hnpd_rec := (hthm.2.2.2.2 comp (by rw [hlen_w, hlen_f]; rfl)
    (by norm_num [clause]) (by norm_num [pref, suff])).1
  rw [hlen_w, hlen_f] at hnpd_rec
  have hnpd3 : npd comp 3 = 0 := by
    conv_lhs => rw [npd]
    have hlt2 : ¬ (2 ≤ comp 3) := by norm_num [comp]
    rw [if_neg hlt2]
  have hnpd5 : npd comp 5 = 1 := by rw [hnpd_rec, hnpd3]
  have htarget_eq : applyChain step (pref ++ clause ++ suff) true = false := rfl
  have hm : (2 : ℝ) - 2 * (((pref.length + suff.length : ℕ) : ℝ) * (1 / 4) + 1 / 4) = 1 / 2 := by
    norm_num [pref, suff]
  rw [htarget_eq, hm] at hfold_res
  exact ⟨hthm.1.1, hthm.1.2.1, hlen_f, hlen_w, hgt_eq, hcl_pos,
    hflat_fail, hfold_res.1, hfold_res.2, hnpd_rec, hnpd5⟩

/-- Non-vacuity witness for Theorem 6 (non-identity reciprocal rotation connection & nonzero start):
- Multi-slot (`S = 2, D = 2, G = off-diag 1`, reciprocal 90-degree connection `R_m 0 1 = !![0, -1; 1, 0]`,
  `R_m 1 0 = !![0, 1; -1, 0]`, `κ = 1`, `h_ext = ![![1, 0], ![0, 0]]`, nonzero start `z_m0 = ![![1, 0], ![1, 0]]`):
  verifies the `motherEnergy` bridge, unique equilibrium `∃! z*`, `D = 1` `screenedEnergy` bridge,
  strict `multiGaugeEnergy` drop, and strict `multiGaugeCapital` ascent at `dt = 1/4`;
- Single-slot (`κ = 2, ρ = 1, w = ![2], R = ![!![0, -1; 1, 0]], z_anc = ![![1, 0]]`, nonzero start
  `z₀ = ![1, 0]`): verifies exact equilibrium `z* = ![0, 1]`, anchor-isometry norm bound, exact
  multi-slot (`S = 1, G = 0, R = 1`) specialization identity, exact quadratic deficit `= 2`, and
  strict Lyapunov energy drop + Coherence Capital ascent at `dt = 1/4 < 1`. -/
example :
    let G : Coupling (Fin 2) := ![![0, 1], ![1, 0]]
    let R_m : Fin 2 → Fin 2 → Matrix (Fin 2) (Fin 2) ℝ := fun i j =>
      if i = 0 ∧ j = 1 then !![0, -1; 1, 0]
      else if i = 1 ∧ j = 0 then !![0, 1; -1, 0]
      else 1
    let h_ext : Fin 2 → Fin 2 → ℝ := ![![1, 0], ![0, 0]]
    let z_m0 : Fin 2 → Fin 2 → ℝ := ![![1, 0], ![1, 0]]
    let z_m1 := multiGaugeEulerStep G R_m (fun _ => 1) h_ext (1 / 4) z_m0
    let w : Fin 1 → ℝ := ![2]
    let R : Fin 1 → Matrix (Fin 2) (Fin 2) ℝ := ![!![0, -1; 1, 0]]
    let z_anc : Fin 1 → Fin 2 → ℝ := ![![1, 0]]
    let z₀ : Fin 2 → ℝ := ![1, 0]
    let z_star : Fin 2 → ℝ := ![0, 1]
    let z_next := singleSlotEulerStep 2 w R z_anc (1 / 4) z₀
    multiGaugeEnergy G R_m (fun _ => 1) h_ext z_m0
      = (1 / 2 : ℝ) * ∑ i : Fin 2, (vertexDeg G i + 1) * dotProduct (z_m0 i) (z_m0 i)
        + (1 / 2 : ℝ) * motherEnergy (Spine.Kr G) (fun i j => (R_m i j).map Complex.ofReal)
            (fun i => slotColMatrix (z_m0 i))
        - ∑ i : Fin 2, dotProduct (h_ext i) (z_m0 i) ∧
    (∃! z_eq : Fin 2 → Fin 2 → ℝ, multiGaugeLaplacian G R_m (fun _ => 1) z_eq = h_ext) ∧
    multiGaugeEnergy G (fun _ _ => (1 : Matrix (Fin 1) (Fin 1) ℝ)) (fun _ => 1)
        (fun i _ => h_ext i 0) (fun i _ => z_m0 i 0)
      = screenedEnergy G 1 (fun _ => 1) (fun i => h_ext i 0) (fun i => z_m0 i 0) ∧
    multiGaugeEnergy G R_m (fun _ => 1) h_ext z_m1 < multiGaugeEnergy G R_m (fun _ => 1) h_ext z_m0 ∧
    0 < multiGaugeCapital G R_m (fun _ => 1) h_ext 0 1 z_m1
        - multiGaugeCapital G R_m (fun _ => 1) h_ext 0 1 z_m0 ∧
    singleSlotGaugeGrad 2 w R z_anc z_star = 0 ∧
    euclidNorm z_star ≤ (1 / 2 : ℝ) * ∑ j : Fin 1, |w j| * euclidNorm (z_anc j) ∧
    singleSlotGaugeEnergy 2 w R z_anc z₀
      = multiGaugeEnergy (fun _ _ : Fin 1 => (0 : NNReal)) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℝ))
          (fun _ => 2) (fun _ => ∑ j : Fin 1, w j • (R j *ᵥ z_anc j)) (fun _ => z₀) ∧
    singleSlotGaugeEnergy 2 w R z_anc z₀ - singleSlotGaugeEnergy 2 w R z_anc z_star = 2 ∧
    singleSlotGaugeEnergy 2 w R z_anc z_next < singleSlotGaugeEnergy 2 w R z_anc z₀ ∧
    0 < singleSlotGaugeCapital 2 w R z_anc 0 1 z_next - singleSlotGaugeCapital 2 w R z_anc 0 1 z₀ := by
  dsimp only
  let G : Coupling (Fin 2) := ![![0, 1], ![1, 0]]
  let R_m : Fin 2 → Fin 2 → Matrix (Fin 2) (Fin 2) ℝ := fun i j =>
    if i = 0 ∧ j = 1 then !![0, -1; 1, 0]
    else if i = 1 ∧ j = 0 then !![0, 1; -1, 0]
    else 1
  let h_ext : Fin 2 → Fin 2 → ℝ := ![![1, 0], ![0, 0]]
  let z_m0 : Fin 2 → Fin 2 → ℝ := ![![1, 0], ![1, 0]]
  have hG : ∀ i j : Fin 2, G i j = G j i := by
    intro i j; fin_cases i <;> fin_cases j <;> rfl
  have hRm_orth : ∀ i j : Fin 2, IsOrthogonal (R_m i j) := by
    intro i j
    rw [isOrthogonal_iff_transpose_mul_self]
    fin_cases i <;> fin_cases j <;> ext a b <;> fin_cases a <;> fin_cases b <;>
      simp [R_m, Matrix.mul_apply, Fin.sum_univ_two]
  have hRm_rec : ∀ i j : Fin 2, R_m j i = (R_m i j)ᵀ := by
    intro i j
    fin_cases i <;> fin_cases j <;> ext a b <;> fin_cases a <;> fin_cases b <;> simp [R_m]
  have hd_m : ∀ i : Fin 2, vertexDeg G i ≤ 1 := by
    intro i; fin_cases i <;> simp [vertexDeg, G]
  have hscr := inference_time_gauge_energy_relaxation_lyapunov_ascent.1.1 G (fun _ => 1)
    (fun i _ => h_ext i 0) (fun i _ => z_m0 i 0)
  have hmoth := inference_time_gauge_energy_relaxation_lyapunov_ascent.1.2.1 G hG R_m hRm_orth
    (fun _ => 1) h_ext z_m0
  have hmulti := inference_time_gauge_energy_relaxation_lyapunov_ascent.1.2.2 G hG R_m hRm_orth hRm_rec
    (d_max := 1) (κ_max := 1) (E_ref := 0) (ρ := 1) one_pos hd_m (fun _ => 1)
    (fun _ => one_pos) (fun _ => le_rfl) h_ext
  have hg_m_ne : multiGaugeGrad G R_m (fun _ => 1) h_ext z_m0 ≠ 0 := by
    intro h0
    have hv := congrFun (congrFun h0 0) 0
    simp [multiGaugeGrad, multiGaugeLaplacian, G, R_m, z_m0, h_ext, Fin.sum_univ_two] at hv
  have hm_step := (hmulti.2.2.2 z_m0 (1 / 4)).2.2.2 (by norm_num) (by norm_num) hg_m_ne
  let w : Fin 1 → ℝ := ![2]
  let R : Fin 1 → Matrix (Fin 2) (Fin 2) ℝ := ![!![0, -1; 1, 0]]
  let z_anc : Fin 1 → Fin 2 → ℝ := ![![1, 0]]
  let z₀ : Fin 2 → ℝ := ![1, 0]
  let z_star : Fin 2 → ℝ := ![0, 1]
  have hR : ∀ j : Fin 1, IsOrthogonal (R j) := fun j => by
    fin_cases j
    rw [isOrthogonal_iff_transpose_mul_self]
    ext a b; fin_cases a <;> fin_cases b <;> simp [R, Matrix.mul_apply, Fin.sum_univ_two]
  have hspec_ex := inference_time_gauge_energy_relaxation_lyapunov_ascent.2.1 2 w R z_anc z₀
  have hthm := inference_time_gauge_energy_relaxation_lyapunov_ascent.2.2
    (κ := 2) (E_ref := 0) (ρ := 1) (by norm_num) (by norm_num) w R z_anc
  have hz_star_eq : (1 / 2 : ℝ) • ∑ j : Fin 1, w j • (R j *ᵥ z_anc j) = z_star := by
    ext a; fin_cases a <;> simp [w, R, z_anc, z_star]
  have hgrad0 : singleSlotGaugeGrad 2 w R z_anc z_star = 0 :=
    ((hthm.2.1 z_star).1).mpr hz_star_eq.symm
  have hnorm_bd : euclidNorm z_star ≤ (1 / 2 : ℝ) * ∑ j : Fin 1, |w j| * euclidNorm (z_anc j) := by
    have hb := hthm.1 hR
    rwa [hz_star_eq] at hb
  have hdef : singleSlotGaugeEnergy 2 w R z_anc z₀ - singleSlotGaugeEnergy 2 w R z_anc z_star = 2 := by
    have hq := (hthm.2.1 z₀).2.1
    rw [hz_star_eq] at hq
    rw [hq]
    simp [z₀, z_star, dotProduct, Fin.sum_univ_two]
    norm_num
  have hg_ne : singleSlotGaugeGrad 2 w R z_anc z₀ ≠ 0 := by
    intro h0
    have hv := congrFun h0 0
    simp [singleSlotGaugeGrad, w, R, z_anc, z₀] at hv
  have hs_step := ((hthm.2.2 z₀ (1 / 4)).2.2.2 (by norm_num) (by norm_num)).2.2 hg_ne
  exact ⟨hmoth, hmulti.2.1, hscr, hm_step.1, hm_step.2,
    hgrad0, hnorm_bd, hspec_ex, hdef, hs_step.1, hs_step.2⟩

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (6 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_thermodynamic_habit_pruning_efficiency_selection : NodeMeta :=
  { decl := ``thermodynamic_habit_pruning_efficiency_selection, rung := 0, kind := .proven,
    root := .rooted,
    title := "THERMODYNAMIC HABIT PRUNING & EFFICIENCY SELECTION (BUDGETRULE & SPINE CLR): on one shared BudgetRule sphere, the drift eta*sqDrift equals Spine clrDrift at r = 1/lam(t) and effective alignment g/R0(K) (on positive entries); at any instant with N1, N2 > 0 and e2 < e1 (discharged by shorter-path r/cost), Lagrange price lies in (e2/2, e1/2); along any solution on [0, inf) with N1, N2 > 0 (e2 < e1, eta > 0) it conserves total squared norm R^2 and solves N2(t)/N1(t) = (N2(0)/N1(0))*exp(-2*eta*(e1-e2)*t) -> 0 driving exponential detour extinction",
    paper := "ChiralStrategyAndGaugeComposition.lean; BudgetRule.lean; CLR.lean; EmbodiedCoherenceCapital.lean" }

def node_free_energy_snr_arbitration_doorway_preservation : NodeMeta :=
  { decl := ``free_energy_snr_arbitration_doorway_preservation, rung := 0, kind := .proven,
    root := .rooted,
    title := "FREE-ENERGY / SNR-GATED ARBITRATION & DOORWAY PRESERVATION (SPATIAL CONDUCTANCE ROOTING): unconditional habit saturation drives doorway curiosity to <= eps (<= 0 at w_val = 1 or above w_crit < 1 when opposing), whereas convex SNR+novelty arbitration preserves 100% habit at zero novelty on zero-source cut rooms for any flux-to-weight map vanishing at zero flux (SpatialConductanceNavigation), yields to strong model-based shortcuts as w_ψ -> 1, and for w_ψ < 1 with <v_hab, u_door> < <v_cur, u_door> achieves strictly positive doorway drive iff g_nov > g_crit (explicit Hill gate)",
    paper := "ChiralStrategyAndGaugeComposition.lean; SpatialConductanceNavigation.lean" }

def node_whisker_chiral_wall_following_invariance : NodeMeta :=
  { decl := ``whisker_chiral_wall_following_invariance, rung := 0, kind := .proven,
    root := .rooted,
    title := "WHISKER CHIRAL WALL-FOLLOWING INVARIANCE & SPINE CHIRAL RING BRIDGE: on uniformly twisted unit-amplitude states (omega = 0, d = 0), Spine.canonPhaseFlow on a directed ring equals ChiralRing.directed = g*sin(lag) (negating under q -> -q) while a symmetric reciprocal ring gives 0; on a 2D straight wall, zero chirality stalls tangentially (s_tang(t) = s_tang(0)), whereas nonzero chiral tangent sigma*slQuarterTurn(n) with restoring force k*(dist* - dist) (k > 0) yields exact invariant clearance dist = dist* (when dist(0) = dist*), exponential convergence |dist(t)-dist*| = |dist(0)-dist*|*exp(-k*t), and constant wall-sweep speed |sigma| > 0 (linked directly to Spine ring circulation)",
    paper := "ChiralStrategyAndGaugeComposition.lean; ChiralRing.lean; Spine.lean; StuartLandauReciprocalCLR.lean" }

def node_procrustes_gauge_transport_exact_optimality_and_noncommutativity : NodeMeta :=
  { decl := ``procrustes_gauge_transport_exact_optimality_and_noncommutativity, rung := 0,
    kind := .proven, root := .rooted,
    title := "PROCRUSTES GAUGE TRANSPORT OPTIMALITY ON MOTHERPRIMITIVE & NON-COMMUTATIVE ROLE SEPARATION: for arbitrary D x N matrices U, V, minimizing Frobenius error ||R*U - V||_F^2 over O(D) equals minimizing the symmetric 2-site MotherPrimitive.motherEnergy (-Tr(R^T V U^T)) and is globally attained at SVD R* = P*Q^T with energy -Tr(Sigma); every D >= 3 admits explicit SO(D) operators R_subj, R_verb (det = 1) and unit z0 with ||(R_verb*R_subj - R_subj*R_verb)*z0|| = sqrt(2) > 0 and MotherPrimitive.motherEnergy reversal gap +1 (-1 vs 0), whereas all pairwise-commuting/diagonal/SO(2) families suffer exact multi-token permutation and MotherSpine energy collapse (and U(1) phase products commute)",
    paper := "ChiralStrategyAndGaugeComposition.lean; MotherPrimitive.lean; PlatonicProcrustes.lean; SemanticManifoldBridge.lean" }

def node_recursive_npd_clause_folding_exact_gauge_associativity : NodeMeta :=
  { decl := ``recursive_npd_clause_folding_exact_gauge_associativity, rung := 0,
    kind := .proven, root := .mathematics,
    title := "SINGLE-LEVEL NPD CLAUSE FOLDING & EXACT GAUGE ASSOCIATIVITY: collapsing clause in pref ++ clause ++ suff into orthogonal R_super = relChain R clause preserves relChain and relChainL identically; a locked orthogonal super-node with clause error <= eps_super compresses hop count from L_pref+L_c+L_suff to L_pref+1+L_suff with total error <= (L_pref+L_suff)*eps + eps_super and extended retrieval margin, re-exporting NestedDepth coherent non-splitting and proving, for any schedule with comp(N) = L_pref+1+L_suff (2 <= L_c, 1 <= L_pref+L_suff), npd(N) = 1 + npd(L_pref+1+L_suff)",
    paper := "ChiralStrategyAndGaugeComposition.lean; SemanticManifoldBridge.lean; NestedDepth.lean" }

def node_inference_time_gauge_energy_relaxation_lyapunov_ascent : NodeMeta :=
  { decl := ``inference_time_gauge_energy_relaxation_lyapunov_ascent, rung := 0,
    kind := .proven, root := .rooted,
    title := "INFERENCE-TIME GAUGE ENERGY RELAXATION, LYAPUNOV DESCENT & COHERENCE CAPITAL ASCENT: on a multi-slot reciprocal O(D) gauge network (bridging MotherPrimitive.motherEnergy and, at D = 1 and R = 1, SpatialConductanceNavigation.screenedEnergy), the screened (kappa_i > 0) gauge Laplacian is strictly PD with unique equilibrium z*, Gershgorin cap 2*d_max+kappa_max, and Euler Lyapunov descent / Capital ascent under CFL 0 <= dt, dt*(2*d_max+kappa_max) <= 2; its single-slot anchor specialization has unique equilibrium z* = (1/kappa)*sum w_j R_j z_j, contraction (1-dt*kappa), and strict Lyapunov descent / Capital ascent whenever grad E != 0 under 0 < dt < 2/kappa",
    paper := "ChiralStrategyAndGaugeComposition.lean; MotherPrimitive.lean; SpatialConductanceNavigation.lean; Capital.lean" }

end Foundation.Rung0.ChiralStrategyAndGaugeComposition

