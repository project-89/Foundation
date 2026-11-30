/-
Rung 0 (substrate) — UNIGRAM CACHE VS. GEOMETRIC CONTEXT SEPARATION, SLAM LOOP-CLOSURE
CONTRACTION & DOORWAY PERSISTENCE, MULTI-FLOOR CAUSAL PORTAL COHERENCE & COUPLING THRESHOLD,
AND SEQUENTIAL ONLINE SYMMETRIC MAHALANOBIS INSERTION & HUB SUPPRESSION
(Wave 15 Track 3 formalization motivated by the burstiness-vs-geometry separation in `d429 FV1` /
`d430 TG6`, dynamic loop closure completing Wave 14-C `d428 B2`, multi-floor portal coupling
thresholds in `d428 GL2`, and sequential online fact insertion extending Wave 14-A `d429 FV6`;
rooted onto `MotherPrimitive`, `SpatialConductanceNavigation`, `CausalBurgShermanMorrison`,
`SpineSU2`, `BridgeLohe`, `ChiralStrategyAndGaugeComposition`, `MetricCompatibilityAndShrinkage`,
and `DriftRobustNavigationAndSwitching`).

WHAT THIS MODULE PROVES (4 kernel-checked `NodeMeta` theorems; all `.rooted`; zero `sorry`,
zero custom axioms):

1. **Unigram Cache vs. Geometric Context Separation (`unigram_cache_vs_geometric_context_separation`,
   `.rooted` via `MotherPrimitive.motherEnergy` & `procrustesBondCoupling : Coupling (Fin 2)`):**
   Compares the token-ID unigram cache mixture `cacheMix p_base q_cache lam w = (1 - lam) * p_base w + lam * q_cache w`
   against the normalized Boltzmann-Gibbs geometric context pullback
   `geomContextProb p_base β b u w = p_base w * exp(-β * geomContextEnergy b (u w)) / geomPartition p_base β b u`
   and their combined mixture `geomCacheMix p_base q_cache lam β b u = cacheMix (geomContextProb p_base β b u) q_cache lam`:
   - **(a) Bursty repetition advantage & rare-word divergence:**
     For `0 < lam < 1`, `0 < p_base w`, `0 ≤ q_cache w`: `cacheMix` is strictly positive (and preserves
     `IsPosProbDist` when `IsPosProbDist p_base` and `IsProbDist q_cache`), achieves strictly positive
     log-likelihood gain iff `p_base w < q_cache w` (zero iff `p_base w = q_cache w`), obeys the strict
     lower bound `log (lam * q_cache w / p_base w) < log (cacheMix ...) - log (p_base w)` when `0 < q_cache w`,
     and diverges to `+∞` as `p_base → 0⁺` for any fixed `0 < q_val` (`Filter.Tendsto ... (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop`);
   - **(b) Exact zero-count novel-token penalty floor of every token-ID Unigram Cache:**
     Whenever `0 < lam < 1`, `0 < p_base w`, and `q_cache w = 0`, `cacheMix p_base q_cache lam w = (1 - lam) * p_base w`
     and `log (cacheMix ...) - log (p_base w) = log (1 - lam) < 0` with `|log (1 - lam)| = -log (1 - lam)`,
     an exact constant independent of `p_base w`, context `b`, and semantic embedding `u w`;
   - **(c) Boltzmann-Gibbs `MotherPrimitive` geometric context pullback strictly beats Unigram Cache
     on zero-count novel in-topic tokens:**
     - Unconditional `MotherPrimitive` bond identity:
       `geomContextEnergy b u_w = -(dotProduct b u_w)` on `procrustesBondCoupling : Coupling (Fin 2)`;
     - For `IsPosProbDist p_base`, `geomPartition > 0` and `IsPosProbDist (geomContextProb p_base β b u)` for all `β : ℝ`,
       with exact log-ratio `log p_geom(w) - log p_base(w) = β * ⟨b, u w⟩ - log Z(β)`;
     - For `β > 0`, exact finite-`β` iff `0 < log p_geom(w) - log p_base(w) ↔ (1/β) * log Z(β) < ⟨b, u w⟩`
       and universal Jensen floor `E_align ≤ (1/β) * log Z(β)` (`E_align := ∑ v, p_base v * ⟨b, u v⟩`);
     - Exact derivative `HasDerivAt (fun β => log p_geom(w) - log p_base(w)) (⟨b, u w⟩ - E_align) 0` and
       **sharp mean-alignment equivalence**:
       `(∃ β > 0, p_base w < p_geom(β, w)) ↔ (∃ β₀ > 0, ∀ β ∈ (0, β₀), p_base w < p_geom(β, w)) ↔ E_align < ⟨b, u w⟩`;
     - **Universal all-`β > 0` maximum-alignment guarantee:** if `∀ v, ⟨b, u v⟩ ≤ ⟨b, u w⟩` and
       `∃ v, ⟨b, u v⟩ < ⟨b, u w⟩`, then `0 < log p_geom(β, w) - log p_base(w)` for EVERY `β > 0`;
     - **Strict victory over EVERY token-ID Unigram Cache on zero-count novel token `w`:** whenever
       `0 < lam < 1`, `q_cache w = 0`, and `p_base w < p_geom(w)`,
       `log p_geom(w) - log (cacheMix p_base q_cache lam w) = (log p_geom(w) - log p_base(w)) + |log (1 - lam)| > |log (1 - lam)|`;
   - **(d) Strict dominance of combined burstiness + geometric context (`geomCacheMix`) on mixed streams:**
     For `IsPosProbDist p_base`, `IsProbDist q_cache`, `IsProbDist μ`, and fixed `β, b, u` (`p_geom := geomContextProb p_base β b u`):
     - `IsPosProbDist (geomCacheMix ...)` for all `lam ∈ (0, 1)`;
     - Pointwise comparisons on novel tokens (`q_cache w = 0, p_base w < p_geom w`: strictly beats `cacheMix`
       for all `lam ∈ (0, 1)` by exact gain `log p_geom(w) - log p_base(w)`, and beats `p_base` iff
       `lam < 1 - p_base w / p_geom w`) and bursty tokens (`p_base w ≤ p_geom w < q_cache w`: strictly
       beats `p_base` and `p_geom` and `≥ cacheMix` for all `lam ∈ (0, 1)`);
     - Stream-level log-likelihood (`streamLL μ p := ∑ v, μ v * log (p v)`): whenever `∀ v, 0 < μ v → p_base v ≤ p_geom v`
       with strict `<` at some supported token, `streamLL μ p_base < streamLL μ p_geom` and
       `streamLL μ (cacheMix ... lam) < streamLL μ (geomCacheMix ... lam)` for EVERY `lam ∈ [0, 1)`;
     - Exact burstiness derivative at `lam = 0` (`∑ v, μ v * (q_cache v / p_geom v - 1)`) and **sharp iff**
       `(∃ lam ∈ (0, 1), streamLL μ p_geom < streamLL μ (geomCacheMix ... lam)) ↔ 1 < ∑ v, μ v * (q_cache v / p_geom v)`;
     - Combining both conditions yields `∃ lam₀ ∈ (0, 1]` such that for ALL `lam ∈ (0, lam₀)`, `geomCacheMix`
       simultaneously strictly beats `p_base`, `p_geom`, AND `cacheMix` in stream log-likelihood.

2. **SLAM Loop-Closure Contraction & Eternal Doorway Persistence
   (`slam_loop_closure_contraction_and_doorway_persistence`, `.rooted` via `SpatialConductanceNavigation`
   & Wave 14-C `slam_drift_doorway_aperture_threshold`):**
   Closes the dynamical half of Wave 14-C Theorem 1:
   - **(a) Sharp two-sided open-loop pinching thresholds (BOTH two-pass and single-pass rigid-offset):**
     Under systematic dead-reckoning drift `openLoopDrift b_drift T = T * b_drift` (`0 < b_drift`) on a
     zero-drift passable doorway (`0 ≤ r_cut`, `0 < w₀ := effectiveDoorwayWidth a b_door 0 r_cut`):
     - Two-pass opposite-sign drift (`(δ_T, -δ_T)`) crosses `w₀ / 2` iff `T_two := Nat.ceil (w₀ / (2 * b_drift)) ≤ T`
       (`1 ≤ T_two ≤ T_rigid`):
       - **Below threshold (`T < T_two`):** `0 < w_eff(δ_T)`, and for every `1 ≤ N`, `x₀`, `0 < h ≤ w_eff(δ_T) / 2`,
         `0 < g₀`, `0 < D`, `κ > 0`, `S ≥ 0`, `0 < S (Sum.inl 0)`, there exists `k_off : ℤ` giving unique `ψ*`
         with `0 < ψ*(Sum.inl 1)` (and positive fitting-cell goalward flux whenever `S (Sum.inl 1) = 0`);
       - **At/above threshold (`T_two ≤ T`):** Wave 14-C Part (c) covers `[a, b_door]` and forces `g ≡ 0`,
         `ψ*(Sum.inl 1) = 0`, `ψ*(Sum.inl 0) = S(inl 0)/κ(inl 0)`, and zero flux on all edges for EVERY `h > 0`,
         `x₀`, `k_off` (when `0 ≤ D, κ > 0, S (Sum.inl 1) = 0`);
     - Single-pass rigid-offset drift (`(δ_T, δ_T)`, no sign reversal required) crosses
       `doorwayWidth a b_door - r_cut ≤ max |δ_T| r_cut` iff `T_rigid := Nat.ceil ((doorwayWidth a b_door - r_cut) / b_drift) ≤ T`:
       - **Below threshold (`T < T_rigid`):** `0 < rigidDriftedWidth a b_door r_cut δ_T`, and for every `1 ≤ N`,
         `x₀`, `0 < h ≤ rigidDriftedWidth a b_door r_cut δ_T / 2`, `0 < g₀`, `0 < D`, `κ > 0`, `S ≥ 0`,
         `0 < S (Sum.inl 0)`, there exists `k_off : ℤ` giving unique `ψ*` with `0 < ψ*(Sum.inl 1)`
         (and positive fitting-cell goalward flux whenever `S (Sum.inl 1) = 0`);
       - **At/above threshold (`T_rigid ≤ T`):** Wave 14-C Part (d) forces the identical universal blackout
         (`g ≡ 0, ψ*(Sum.inl 1) = 0`, zero flux) for EVERY `h > 0`, `x₀`, `k_off` (when `0 ≤ D, κ > 0, S (Sum.inl 1) = 0`);
   - **(b) Per-step landmark loop-closure contraction & invariant trapping ball:**
     For `0 < γ ≤ 1`, `0 ≤ η_max`, `0 ≤ r_lm`, and trapping radius `ε_inf := trappingRadius γ η_max r_lm = η_max / γ + r_lm`:
     - Exact fixed point `(1 - γ) * ε_inf + η_max + γ * r_lm = ε_inf`, and constructive realization from linear
       landmark fusion `δ (k + 1) = (1 - γ) * δ k + η_seq k + γ * δ_lm k` (`|η_seq k| ≤ η_max`, `|δ_lm k| ≤ r_lm`);
     - For EVERY sequence satisfying `ObeysLoopClosureBound γ η_max r_lm δ`:
       exact sharp contraction `|δ k| ≤ (1 - γ)^k * |δ 0| + (1 - (1 - γ)^k) * ε_inf ≤ (1 - γ)^k * |δ 0| + ε_inf`,
       monotone trapping-ball invariance (`ε_inf ≤ ε_bar → |δ 0| ≤ ε_bar → ∀ k, |δ k| ≤ ε_bar`, specializing at
       `ε_bar = ε_inf`), and finite-time entry into every strictly larger ball (`∀ ε_target > ε_inf, ∃ K, ∀ k ≥ K, |δ k| ≤ ε_target`);
     - Exact bound attainment & fixed-point convergence `δ_ex k → ε_inf` for every `δ₀ ≥ 0`;
   - **(c) Eternal phase-universal doorway transmission & finite-time recovery:**
     Directly feeding `ε_inf` into Wave 14-C `slam_drift_doorway_aperture_threshold` whenever
     `ε_inf < (doorwayWidth a b_door - 2 * r_cut) / 2` (under `0 < g₀`, `0 < D`, `∀ u, 0 < κ u`, `∀ u, 0 ≤ S u`, `0 < S (Sum.inl 0)`):
     - **(c1) Eternal from `k = 0` inside trapping ball:** whenever `0 < h ≤ effectiveDoorwayWidth a b_door ε_inf r_cut / 2`
       and `|δ_L 0|, |δ_R 0| ≤ ε_inf`, for EVERY window shift `k_off` covering a contracted fitting cell (guaranteed
       to exist independently of `k` for EVERY grid phase `x₀` whenever `1 ≤ N`), `rasterDoorwayCoupling` admits a
       unique equilibrium `ψ*` with `0 < ψ*(Sum.inl 1)` for ALL `k : ℕ` (and positive fitting-cell goalward flux
       for ALL `k : ℕ` whenever `S (Sum.inl 1) = 0`);
     - **(c2) Finite-time recovery from arbitrary initial drift:** whenever `0 < h < effectiveDoorwayWidth a b_door ε_inf r_cut / 2`
       and `1 ≤ N`, even from arbitrarily large supercritical initial drift `|δ_L 0|, |δ_R 0|`, there exist `K_rec : ℕ`
       and a `k`-independent shift `k_off : ℤ` guaranteeing `0 < ψ*(Sum.inl 1)` for ALL `k ≥ K_rec` (and positive
       fitting-cell goalward flux for ALL `k ≥ K_rec` whenever `S (Sum.inl 1) = 0`).

3. **Multi-Floor Causal Portal Coherence & Sharp Coupling Threshold
   (`multifloor_causal_portal_coherence_and_coupling_threshold`, `.rooted` via `SpatialConductanceNavigation`
   & `Coupling (Fin 4)`):**
   Solves the exact 4-site coupled screened-Poisson conductance chain (`0 = start`, `1 = switch`,
   `2 = portal`, `3 = goal`) under `twoFloorPortalCoupling g₀ g₁ g_p : Coupling (Fin 4)`, `D > 0`,
   uniform screening `κ > 0`, and Floor-1 goal source `twoFloorSource S_goal = ![0, 0, 0, S_goal]` (`S_goal > 0`,
   with `c₀ := D * g₀`, `c₁ := D * g₁`, `c_p := D * g_p`):
   - **(a) Uncoupled blindness (`g_p = 0`) directly via `zero_flux_and_component_decoupling_across_cut`:**
     Applying `SpatialConductanceNavigation.zero_flux_and_component_decoupling_across_cut` across the Floor-0 cut
     `A = {0, 1}` proves: for EVERY source `S : Fin 4 → ℝ` vanishing on Floor 0 (`S 0 = 0 ∧ S 1 = 0`) and EVERY
     equilibrium `ψ` of `screenedLaplacian g_no D (fun _ => κ) ψ = S`, `ψ 0 = 0`, `ψ 1 = 0`, `ψ 1 - ψ 0 = 0`,
     `bondFlux g_no ψ 0 1 = 0`, `bondFlux g_no ψ 1 2 = 0`, and `screenedEnergy` splits additively across `{0, 1}`
     and `{0, 1}ᶜ` (with `bondFlux g_no Φ 1 2 = bondFlux g_no Φ 2 1 = 0` for arbitrary `Φ`); specializing to
     `twoFloorSource S_goal` recovers `ψ_no = twoFloorExactPotential c₀ c₁ 0 κ S_goal` with exact Floor-0 blindness
     while Floor 1 retains `0 < ψ_no 2 < ψ_no 3 < S_goal / κ`;
   - **(b) Exact Schur-complement portal transmission, strict hierarchy, strict monotonicity in `g_p` and `κ`, & saturation:**
     - Exact Schur-complement elimination via `floorSchurLoad c₀ κ`, `floorSchurLoad c₁ κ`, and Michaelis-Menten
       gradient law `ψ* 1 - ψ* 0 = portalGradSat c₀ c₁ κ S_goal * (c_p / (c_p + portalGradHalf c₀ c₁ κ))`;
     - Whenever `0 < g_p`, strict multi-floor hierarchy `0 < ψ* 0 < ψ* 1 < ψ* 2 < ψ* 3 < S_goal / κ`
       and strictly positive goalward flux on every bond `(0, 1), (1, 2), (2, 3)`;
     - Strictly increasing `ψ* 0`, `ψ* 1`, `ψ* 1 - ψ* 0`, and `bondFlux 0 1` in `g_p`, converging as `g_p → ∞`
       to exact saturation limits `portalGradSat`, `((c₀ + κ) / κ) * portalGradSat`, `(c₀ / κ) * portalGradSat`;
     - Strictly decreasing `ψ* 0`, `ψ* 1`, `ψ* 1 - ψ* 0` (for `g_p > 0`), and `portalGradSat` in screening `κ > 0`,
       with `portalGradSat → 0` as `κ → ∞`;
   - **(c) Sharp steering signal-to-noise threshold against Floor-0 perturbation `σ_noise > 0`:**
     - Additive perturbation margin equivalence: `(∀ η : Fin 4 → ℝ, |η 1 - η 0| ≤ σ_noise → ψ* 0 + η 0 < ψ* 1 + η 1) ↔ σ_noise < ψ* 1 - ψ* 0`;
     - Exact sharp threshold: `σ_noise < ψ* 1 - ψ* 0 ↔ σ_noise < portalGradSat c₀ c₁ κ S_goal ∧ portalCritConductance D c₀ c₁ κ S_goal σ_noise < (g_p : ℝ)`
       (separating the feasible regime `σ_noise < portalGradSat` with `0 < g_crit` from the universal
       infeasibility wall `portalGradSat ≤ σ_noise` where no `g_p : NNReal` suffices).

4. **Sequential Online Symmetric Mahalanobis Insertion, Log-Det Budget & Hub Suppression
   (`symmetric_mahalanobis_online_insertion_budget_and_hub_suppression`, `.rooted` via `MotherPrimitive.motherEnergy`,
   `procrustesBondCoupling : Coupling (Fin 2)`, `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg`,
   `SpineSU2.su2Flow`, `loheRHS`, & Wave 14-A `asymmetric_whitening_metric_collapse_and_symmetric_rescue`):**
   Extends Wave 14-A Theorem 1 to sequential rank-1 online insertion
   `onlineGram G₀ h m = G₀ + ∑_{j < m} h j (h j)ᵀ`:
   - **(a) PosDef preservation, exact Sherman-Morrison recursion & symmetric pullback invariance:**
     Matches `CausalBurgSM.causalGramSum ε₀ h m` definitionally when `G₀ = ε₀ • 1`; for ANY `G₀.PosDef`,
     `h`, and `m`, `G_m := onlineGram G₀ h m` is `PosDef`, satisfies exact recursion `G_{k+1}⁻¹ = smUpdate G_k⁻¹ (h k)`,
     admits symmetric `PosDef` `W_m` with `W_m * W_m = G_m⁻¹`, obeys `unitCos (W_m *ᵥ x) (W_m *ᵥ y) = mahalCos G_m x y`
     for any factor `W_mᵀ * W_m = G_m⁻¹`, and attains strict global self-retrieval maximum `1` on every nonzero vector
     `v ≠ 0` (in particular every past inserted nonzero fact `h i`) against all non-positively-collinear probes `x`;
   - **(b) Exact Sherman-Morrison log-det information-gain telescoping:**
     `∑_{k < m} log (1 + h_kᵀ G_k⁻¹ h_k) = log (det G_m) - log (det G₀)` with every summand `≥ 0` and
     strictly `> 0 ↔ h k ≠ 0`, so `log (det G₀) < log (det G_m) ↔ ∃ k < m, h k ≠ 0`;
   - **(c) Two-subspace spectral bath + `m` pairwise-orthogonal sub-dominant unit insertions:**
     Exact 3-projector orthogonal spectral decomposition
     `G_m = lam_dom • P_dom + (lam_sub + 1) • P_ins + lam_sub • P_rem` and exact inverse
     `G_m⁻¹ = (1/lam_dom) • P_dom + (1/(lam_sub + 1)) • P_ins + (1/lam_sub) • P_rem`;
     shifts each inserted fact's eigenvalue from `lam_sub` to `lam_sub + 1` (independent of `m`), preserves
     exact zero cross-interference `mahalCos G_m (h i) (h j) = if i = j then 1 else 0`, achieves constant
     per-step innovation `1 / lam_sub` and linear log-det budget `m * log (1 + 1 / lam_sub)`, suppresses
     every dominant unit distractor `z_a` to exact `0` on pure queries `h i`, exact ratio
     `√((lam_sub + 1) / lam_dom)` on balanced queries `z_a + h i`, per-query bound
     `|mahalCos G_m z_a q| ≤ |z_a ⬝ᵥ q| / √(a² + (lam_dom / (lam_sub + 1)) b²) ≤ (|z_a ⬝ᵥ q| / b) √((lam_sub + 1) / lam_dom)`
     for each fixed unit query `q` with `b = ‖(1 - P_dom) q‖ > 0` (tending to `0` as `lam_dom → ∞`, independent of `m`,
     with `q`-dependent prefactor `|z_a ⬝ᵥ q| / b` that diverges as `b → 0` where `q = z_a` attains `|mahalCos| = 1`),
     and on mixed queries `q = a • u_dom + b • h i` achieves exact zero interference from all `h j` (`j ≠ i`) and
     sharp retrieval dominance `|mahalCos G_m z_a q| < mahalCos G_m (h i) q ↔ (z_a ⬝ᵥ q)² * (lam_sub + 1) < b² * lam_dom`;
   - **(d) Dual Spine Rooting (`MotherPrimitive.motherEnergy` & `D = 4` `SpineSU2.su2Flow` / `loheRHS`):**
     - **(d1)** Arbitrary-`D` `MotherPrimitive` precision-bond bridge expressing `mahalInner`, `mahalNormSq`, AND
       `mahalCos G x y = (-mahalBondEnergy G x y) / (√(-mahalBondEnergy G x x) * √(-mahalBondEnergy G y y))`
       directly through `mahalBondEnergy` on `procrustesBondCoupling : Coupling (Fin 2)`;
     - **(d2)** `D = 4` (`ℍ ≅ S³ ≅ SU(2)`) isotropic-prior `G₀ = ε₀ • 1` weld of `P_m = (onlineGram (ε₀ • 1) h m)⁻¹`
       into `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg` (`SpineSU2.su2Flow` + `loheRHS` at any site
       `i₀ : Fin N` of any `N`-site symmetric coupling `K : Coupling (Fin N)`);
     - **(d3)** `D = 4` **two-subspace bath weld** directly linking Part (c)'s `G_m = onlineGram (twoSubspaceBath lam_dom lam_sub P_dom) h m`
       into `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg` for BOTH `lam_sub ≤ lam_dom`
       (`G_eff = insertedProj h m + (lam_dom - lam_sub) • P_dom`, `ε = lam_sub`, with exact 3-projector Burg operator
       `G_eff * P_m = ((lam_dom - lam_sub) / lam_dom) • P_dom + (1 / (lam_sub + 1)) • insertedProj h m` under Part (c)'s
       orthogonal sub-dominant insertions) AND `lam_dom ≤ lam_sub` (`G_eff' = insertedProj h m + (lam_sub - lam_dom) • (1 - P_dom)`,
       `ε = lam_dom`, with exact mirror Burg operator).

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical laws motivated by
  `d428` (`B2`, `GL2`), `d429` (`FV1`, `FV6`), and `d430` (`TG6`). No formal equivalence between these
  Lean definitions and any Python script, empirical perplexity, or benchmark score is proved here.
- **Theorem 1 scope & rooting disclosure:** Models finite-vocabulary (`Fin V`) strictly positive base
  distributions `p_base`, static/empirical cache distributions `q_cache`, and fixed-temperature Boltzmann-Gibbs
  exponential tilts `geomContextProb` (no dynamic token-window counting, smoothing backoff, or online learning of `b, u`).
  Parts (a)–(b) analyze the scalar baseline mixture `cacheMix`, consumed directly by Parts (c)–(d) where
  `geomContextEnergy b u_w = -(dotProduct b u_w)` is the exact 2-site `MotherPrimitive.motherEnergy`
  bilinear polarization on `procrustesBondCoupling : Coupling (Fin 2)` with connection `procrustesConn 1`.
  In Part (c), above-mean alignment `E_align < ⟨b, u w⟩` is necessary for gain at any `β > 0` and sufficient
  for sufficiently small `β ∈ (0, β₀)`, NOT for every large `β > 0` (non-maximal above-mean tokens lose
  probability mass at large `β`, as explicitly witnessed in `NonVacuityExamples`); all-`β > 0` gain is
  certified for vocabulary-maximal aligned tokens. In Part (d), stream dominance over pure `cacheMix`
  requires stream-supported tokens to satisfy `p_base v ≤ p_geom v` (strict somewhere), and beating `p_geom`
  via burstiness cache requires `1 < ∑ μ_v (q_cache v / p_geom v)` (which holds in the small-`lam ∈ (0, lam₀)`
  window, not necessarily at arbitrarily large `lam` close to `1`).
- **Theorem 2 scope:** Extends Wave 14-C's 1D doorway-pinching model (`rasterDoorwayCoupling`,
  `cellFitsDoorway`, capped walls `driftedLeft`/`driftedRight`) to deterministic discrete-time drift
  dynamics. Part (a) proves two-sided transmission-vs-blackout thresholds for BOTH two-pass opposite-sign
  pinching (`T_two`, using `(δ_T, -δ_T)`) and single-pass rigid-offset pinching (`T_rigid`, using identical
  drift `δ_L = δ_R = δ_T` with no sign reversal). Part (b) analyzes deterministic per-step bounded-error
  contraction `|δ (k + 1)| ≤ (1 - γ) |δ k| + η_max + γ r_lm` (fusion applied at every step `k → k + 1`, not
  stochastic Kalman/particle filtering or probabilistic loop-closure false-positive detection). Part (c2)'s
  recovery from arbitrary initial drift requires strict grid slack `h < effectiveDoorwayWidth a b_door ε_inf r_cut / 2`
  because contraction to `ε_inf` is asymptotic when `γ < 1` (at `γ = 1`, `ε_inf` is reached in one step).
  Positive fitting-cell bond flux in Parts (a) and (c) requires `S (Sum.inl 1) = 0` in addition to
  `0 < g₀, 0 < D, κ > 0, S ≥ 0, 0 < S (Sum.inl 0)`.
- **Theorem 3 scope:** Solves the exact 4-vertex screened-Poisson chain `Fin 4` (`start - switch - portal - goal`)
  under uniform positive screening `κ > 0`, diffusivity `D > 0`, and Floor-1 point source `S_goal > 0`
  (not multi-room 2D grid discretizations, spatially varying screening, or fixed Dirichlet voltage clamping
  `ψ(3) = V_goal`, under which `ψ(1) - ψ(0)` vanishes at `κ = 0` rather than decreasing monotonically in `κ`).
  Part (a) directly applies `SpatialConductanceNavigation.zero_flux_and_component_decoupling_across_cut` across
  `A = {0, 1}` for any Floor-0-source-free `S`, then specializes to `twoFloorSource S_goal`. Part (c) models
  local Floor-0 additive perturbation `η` bounded by `|η 1 - η 0| ≤ σ_noise` (worst-case deterministic margin,
  not stochastic noise variance).
- **Theorem 4 scope & rooting disclosure:** Parts (a)–(c) are finite-dimensional precision linear algebra
  built on `CausalBurgSM` and Wave 14-A `MetricCompatibilityAndShrinkage`. As disclosed in Wave 14-A,
  self-retrieval invariance `mahalCos G_m v v = 1` holds for every nonzero vector `v` under EVERY `PosDef`
  matrix `G_m` (including `G₀` and `1`); the online-whitening-specific content is the exact Sherman-Morrison
  precision recursion & log-det budget in (a)–(b) and the `m`-independent `λ_sub → λ_sub + 1` spectral shift,
  zero orthogonal cross-interference, and per-query hub suppression `(|z_a ⬝ᵥ q| / b) √((λ_sub + 1)/λ_dom)`
  in (c) (assuming pairwise-orthogonal unit insertions inside `range (1 - P_dom)`; non-orthogonal or
  dominant-aligned insertions are outside Part (c), the prefactor `|z_a ⬝ᵥ q| / b` depends on `q` and diverges
  as `b → 0`, and the mirror-image sub-dominant margin compression disclosed in Wave 14-A still applies to
  aligned sub-dominant anchors). Part (d) supplies the dual Spine rooting: arbitrary-`D` `mahalBondEnergy`
  is a bilinear polarization identity on `procrustesBondCoupling : Coupling (Fin 2)` using symmetric
  (non-orthogonal) `G⁻¹` expressing `mahalCos` directly in terms of `mahalBondEnergy`, while the `D = 4`
  clauses (d2)–(d3) genuinely weld BOTH the isotropic prior `onlineGram (ε₀ • 1) h m` AND Part (c)'s
  `onlineGram (twoSubspaceBath lam_dom lam_sub P_dom) h m` into the `S³ ≅ SU(2)` constrained spherical gradient
  flow `SpineSU2.su2Flow` + `loheRHS` at an arbitrary site `i₀ : Fin N` in an `N`-site `Coupling (Fin N)` network
  via `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg` (no continuous-time multi-site ODE convergence).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.SpatialConductanceNavigation
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.FiberBundleCurvatureAndScaling
import Foundation.Rung0_Substrate.CausalBurgShermanMorrison
import Foundation.Rung0_Substrate.MetricCompatibilityAndShrinkage
import Foundation.Rung0_Substrate.DriftRobustNavigationAndSwitching

namespace Foundation.Rung0.CacheBurstinessPortalAndLoopClosure

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.SpatialConductanceNavigation
open Foundation.Rung0.CausalBurgSM
open Foundation.Rung0.MetricCompatibilityAndShrinkage
open Foundation.Rung0.DriftRobustNavigationAndSwitching
open scoped BigOperators Matrix RealInnerProductSpace Quaternion

/-! ============================================================================
    SHARED PRIVATE HELPERS
    ============================================================================ -/

section SharedHelpers

private lemma trace_colVec_eq_dotProduct_local {D : ℕ} (u v : Fin D → ℝ)
    (R : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Rᵀ * (ChiralStrategyAndGaugeComposition.colVec v *
      (ChiralStrategyAndGaugeComposition.colVec u)ᵀ)) = dotProduct v (R *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    ChiralStrategyAndGaugeComposition.colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct,
    Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => by ring

private lemma motherEnergy_colVec_eq_neg_dotProduct {D : ℕ}
    (R : Matrix (Fin D) (Fin D) ℝ) (v u : Fin D → ℝ) :
    motherEnergy (Spine.Kr ChiralStrategyAndGaugeComposition.procrustesBondCoupling)
      (ChiralStrategyAndGaugeComposition.procrustesConn (N := 1) R)
      ![ChiralStrategyAndGaugeComposition.embedRectToComplex (ChiralStrategyAndGaugeComposition.colVec v),
        ChiralStrategyAndGaugeComposition.embedRectToComplex (ChiralStrategyAndGaugeComposition.colVec u)]
      = -dotProduct v (R *ᵥ u) := by
  have hproc :=
    ((ChiralStrategyAndGaugeComposition.procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
      (ChiralStrategyAndGaugeComposition.colVec u)
      (ChiralStrategyAndGaugeComposition.colVec v)).1 R).2
  rw [hproc, trace_colVec_eq_dotProduct_local]

private lemma dotProduct_self_eq_zero_iff_local {D : ℕ} (v : Fin D → ℝ) :
    dotProduct v v = 0 ↔ v = 0 := by
  constructor
  · intro h
    ext i
    have hnn : ∀ j ∈ (Finset.univ : Finset (Fin D)), 0 ≤ v j * v j :=
      fun j _ => mul_self_nonneg (v j)
    have hzero := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h i (Finset.mem_univ i)
    exact mul_self_eq_zero.mp hzero
  · intro h; subst h; simp [dotProduct]

private lemma dotProduct_self_pos_iff_local {D : ℕ} (v : Fin D → ℝ) :
    0 < dotProduct v v ↔ v ≠ 0 := by
  constructor
  · intro hpos hzero; subst hzero; simp [dotProduct] at hpos
  · intro hne
    rcases (dotProduct_self_nonneg v).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((dotProduct_self_eq_zero_iff_local v).mp heq.symm) hne

private lemma euclidNorm_pos_iff_local {D : ℕ} (v : Fin D → ℝ) :
    0 < euclidNorm v ↔ v ≠ 0 := by
  unfold euclidNorm
  rw [Real.sqrt_pos, dotProduct_self_pos_iff_local]

private lemma dotProduct_mulVec_transpose_left_local {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ)
    (x y : Fin D → ℝ) :
    dotProduct x (Mᵀ *ᵥ y) = dotProduct (M *ᵥ x) y := by
  simp only [dotProduct, Matrix.mulVec, Matrix.transpose_apply]
  trans ∑ i : Fin D, ∑ j : Fin D, x i * (M j i * y j)
  · refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
  · rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => by ring

private lemma vecMulVec_mulVec_local {D : ℕ} (u v w : Fin D → ℝ) :
    Matrix.vecMulVec u v *ᵥ w = (dotProduct v w) • u := by
  funext i
  simp only [Matrix.mulVec, Matrix.vecMulVec_apply, dotProduct, Pi.smul_apply, smul_eq_mul]
  have hpt : ∀ j : Fin D, u i * v j * w j = (v j * w j) * u i := fun j => by ring
  simp_rw [hpt, ← Finset.sum_mul]

private lemma vecMulVec_posSemidef_local {D : ℕ} (z : Fin D → ℝ) :
    (Matrix.vecMulVec z z).PosSemidef := by
  have hHerm : (Matrix.vecMulVec z z).IsHermitian := by
    ext i j
    simp [Matrix.conjTranspose_apply, Matrix.vecMulVec_apply, mul_comm]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
  intro x
  have hquad : star x ⬝ᵥ (Matrix.vecMulVec z z *ᵥ x) = (dotProduct z x) ^ 2 := by
    rw [star_trivial, vecMulVec_mulVec_local, dotProduct_smul, smul_eq_mul, dotProduct_comm x z, sq]
  rw [hquad]
  exact sq_nonneg _

end SharedHelpers

/-! ============================================================================
    SECTION 1 — UNIGRAM CACHE VS. GEOMETRIC CONTEXT SEPARATION
    ============================================================================ -/

section UnigramCacheVsGeometricContext

/-- Finite discrete probability distribution on `Fin V` (`0 ≤ p w` and `∑ p = 1`). -/
def IsProbDist {V : ℕ} (p : Fin V → ℝ) : Prop :=
  (∀ w : Fin V, 0 ≤ p w) ∧ ∑ w : Fin V, p w = 1

/-- Strictly positive discrete probability distribution on `Fin V` (`0 < p w` and `∑ p = 1`). -/
def IsPosProbDist {V : ℕ} (p : Fin V → ℝ) : Prop :=
  (∀ w : Fin V, 0 < p w) ∧ ∑ w : Fin V, p w = 1

/-- Token-ID unigram cache mixture `(1 - lam) * p_base w + lam * q_cache w`. -/
def cacheMix {V : ℕ} (p_base q_cache : Fin V → ℝ) (lam : ℝ) (w : Fin V) : ℝ :=
  (1 - lam) * p_base w + lam * q_cache w

/-- Geometric context bond energy rooted onto `MotherPrimitive.motherEnergy` via the 2-site
unit-weight `procrustesBondCoupling : Coupling (Fin 2)` and identity connection `procrustesConn 1`:
equals `-⟨b, u_w⟩` identically. -/
noncomputable def geomContextEnergy {D : ℕ} (b u_w : Fin D → ℝ) : ℝ :=
  motherEnergy (Spine.Kr ChiralStrategyAndGaugeComposition.procrustesBondCoupling)
    (ChiralStrategyAndGaugeComposition.procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
    ![ChiralStrategyAndGaugeComposition.embedRectToComplex (ChiralStrategyAndGaugeComposition.colVec b),
      ChiralStrategyAndGaugeComposition.embedRectToComplex (ChiralStrategyAndGaugeComposition.colVec u_w)]

/-- Boltzmann-Gibbs partition function `Z(β) = ∑_v p_base(v) * exp(-β * geomContextEnergy b (u v))`. -/
noncomputable def geomPartition {V D : ℕ} (p_base : Fin V → ℝ) (β : ℝ)
    (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) : ℝ :=
  ∑ v : Fin V, p_base v * Real.exp (-β * geomContextEnergy b (u v))

/-- Normalized geometric context Gibbs pullback over `MotherPrimitive` bond energy:
`p_geom(w) = p_base(w) * exp(-β * geomContextEnergy b (u w)) / Z(β)`. -/
noncomputable def geomContextProb {V D : ℕ} (p_base : Fin V → ℝ) (β : ℝ)
    (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) (w : Fin V) : ℝ :=
  p_base w * Real.exp (-β * geomContextEnergy b (u w)) / geomPartition p_base β b u

/-- Combined mixture of burstiness unigram cache (`q_cache`) with Boltzmann-Gibbs geometric context
pullback (`geomContextProb`): `(1 - lam) * p_geom(w) + lam * q_cache(w)`. -/
noncomputable def geomCacheMix {V D : ℕ} (p_base q_cache : Fin V → ℝ) (lam β : ℝ)
    (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) (w : Fin V) : ℝ :=
  cacheMix (geomContextProb p_base β b u) q_cache lam w

/-- Stream-averaged log-likelihood `∑_v μ(v) * log(p(v))` for an empirical stream distribution `μ`. -/
noncomputable def streamLL {V : ℕ} (μ p : Fin V → ℝ) : ℝ :=
  ∑ v : Fin V, μ v * Real.log (p v)

private lemma geomContextEnergy_eq_neg_dot {D : ℕ} (b u_w : Fin D → ℝ) :
    geomContextEnergy b u_w = -dotProduct b u_w := by
  unfold geomContextEnergy
  rw [motherEnergy_colVec_eq_neg_dotProduct, Matrix.one_mulVec]

private lemma isPosProbDist_nonempty {V : ℕ} {p : Fin V → ℝ} (hp : IsPosProbDist p) :
    Nonempty (Fin V) := by
  by_contra h
  haveI : IsEmpty (Fin V) := not_nonempty_iff.mp h
  have hsum : ∑ w : Fin V, p w = 0 := by simp
  linarith [hp.2]

private lemma geomPartition_pos {V D : ℕ} {p_base : Fin V → ℝ} (hp : IsPosProbDist p_base)
    (β : ℝ) (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) :
    0 < geomPartition p_base β b u := by
  haveI : Nonempty (Fin V) := isPosProbDist_nonempty hp
  unfold geomPartition
  exact Finset.sum_pos (fun v _ => mul_pos (hp.1 v) (Real.exp_pos _)) Finset.univ_nonempty

private lemma geomContextProb_isPosProbDist {V D : ℕ} {p_base : Fin V → ℝ}
    (hp : IsPosProbDist p_base) (β : ℝ) (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) :
    IsPosProbDist (geomContextProb p_base β b u) := by
  have hZ : 0 < geomPartition p_base β b u := geomPartition_pos hp β b u
  refine ⟨fun w => div_pos (mul_pos (hp.1 w) (Real.exp_pos _)) hZ, ?_⟩
  unfold geomContextProb
  rw [← Finset.sum_div]
  exact div_self hZ.ne'

private lemma geomPartition_jensen_ge {V D : ℕ} {p_base : Fin V → ℝ}
    (hp : IsPosProbDist p_base) (β : ℝ) (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) :
    Real.exp (β * ∑ v : Fin V, p_base v * dotProduct b (u v)) ≤ geomPartition p_base β b u := by
  set E := ∑ v : Fin V, p_base v * dotProduct b (u v)
  have h1 : (1 : ℝ) ≤ ∑ v : Fin V, p_base v * Real.exp (β * (dotProduct b (u v) - E)) := by
    have hlin : ∑ v : Fin V, p_base v * (1 + β * (dotProduct b (u v) - E)) = 1 := by
      have hexp : ∑ v : Fin V, p_base v * (1 + β * (dotProduct b (u v) - E))
          = (∑ v : Fin V, p_base v) + β * ((∑ v : Fin V, p_base v * dotProduct b (u v))
              - E * (∑ v : Fin V, p_base v)) := by
        rw [Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.mul_sum, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun v _ => by ring
      rw [hexp, hp.2]
      dsimp only [E]
      ring
    rw [← hlin]
    refine Finset.sum_le_sum fun v _ => ?_
    refine mul_le_mul_of_nonneg_left ?_ (le_of_lt (hp.1 v))
    linarith [Real.add_one_le_exp (β * (dotProduct b (u v) - E))]
  have hfac : (∑ v : Fin V, p_base v * Real.exp (β * (dotProduct b (u v) - E)))
      * Real.exp (β * E) = geomPartition p_base β b u := by
    rw [Finset.sum_mul]
    unfold geomPartition
    refine Finset.sum_congr rfl fun v _ => ?_
    rw [geomContextEnergy_eq_neg_dot, mul_assoc, ← Real.exp_add]
    congr 2
    ring
  have hpos : 0 < Real.exp (β * E) := Real.exp_pos _
  have hmul := mul_le_mul_of_nonneg_right h1 (le_of_lt hpos)
  rw [one_mul, hfac] at hmul
  exact hmul

private lemma hasDerivAt_geomLogGain {V D : ℕ} {p_base : Fin V → ℝ}
    (hp : IsPosProbDist p_base) (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) (w : Fin V) :
    HasDerivAt
      (fun β : ℝ => Real.log (geomContextProb p_base β b u w) - Real.log (p_base w))
      (dotProduct b (u w) - ∑ v : Fin V, p_base v * dotProduct b (u v)) 0 := by
  have hfun : (fun β : ℝ => Real.log (geomContextProb p_base β b u w) - Real.log (p_base w))
      = fun β : ℝ => β * dotProduct b (u w) - Real.log (geomPartition p_base β b u) := by
    funext β
    have hZ : 0 < geomPartition p_base β b u := geomPartition_pos hp β b u
    unfold geomContextProb
    rw [geomContextEnergy_eq_neg_dot, Real.log_div (mul_pos (hp.1 w) (Real.exp_pos _)).ne' hZ.ne',
      Real.log_mul (hp.1 w).ne' (Real.exp_pos _).ne', Real.log_exp]
    ring
  rw [hfun]
  have hd_lin : HasDerivAt (fun β : ℝ => β * dotProduct b (u w)) (dotProduct b (u w)) 0 := by
    simpa using (hasDerivAt_id (0 : ℝ)).mul_const (dotProduct b (u w))
  have hd_Z : HasDerivAt (fun β : ℝ => geomPartition p_base β b u)
      (∑ v : Fin V, p_base v * dotProduct b (u v)) 0 := by
    have hterm : ∀ v ∈ (Finset.univ : Finset (Fin V)),
        HasDerivAt (fun β : ℝ => p_base v * Real.exp (-β * geomContextEnergy b (u v)))
          (p_base v * dotProduct b (u v)) 0 := by
      intro v _
      have he : HasDerivAt (fun β : ℝ => β * dotProduct b (u v)) (dotProduct b (u v)) 0 := by
        simpa using (hasDerivAt_id (0 : ℝ)).mul_const (dotProduct b (u v))
      have hexp : HasDerivAt (fun β : ℝ => Real.exp (β * dotProduct b (u v)))
          (Real.exp ((0 : ℝ) * dotProduct b (u v)) * dotProduct b (u v)) 0 :=
        he.exp
      have hmul := hexp.const_mul (p_base v)
      have hrew : (fun β : ℝ => p_base v * Real.exp (-β * geomContextEnergy b (u v)))
          = fun β : ℝ => p_base v * Real.exp (β * dotProduct b (u v)) := by
        funext β; rw [geomContextEnergy_eq_neg_dot]; congr 2; ring
      rw [hrew]
      simpa using hmul
    simpa [geomPartition] using HasDerivAt.fun_sum hterm
  have hZ0 : geomPartition p_base 0 b u = 1 := by
    unfold geomPartition
    simp [hp.2]
  have hd_logZ : HasDerivAt (fun β : ℝ => Real.log (geomPartition p_base β b u))
      (∑ v : Fin V, p_base v * dotProduct b (u v)) 0 := by
    have h1 := hd_Z.log (by rw [hZ0]; exact one_ne_zero)
    simpa [hZ0] using h1
  exact hd_lin.sub hd_logZ

private lemma pos_of_hasDerivAt_zero_pos {f : ℝ → ℝ} {c : ℝ}
    (hf0 : f 0 = 0) (hd : HasDerivAt f c 0) (hc : 0 < c) :
    ∃ t₀ : ℝ, 0 < t₀ ∧ ∀ t : ℝ, 0 < t → t < t₀ → 0 < f t := by
  have hslope := hasDerivAt_iff_tendsto_slope_zero.mp hd
  have hmem : Set.Ioi (0 : ℝ) ∈ nhds c := Ioi_mem_nhds hc
  have hev := hslope.eventually hmem
  rw [Filter.Eventually, Metric.mem_nhdsWithin_iff] at hev
  obtain ⟨δ, hδ_pos, hball⟩ := hev
  refine ⟨δ, hδ_pos, fun t ht_pos ht_lt => ?_⟩
  have hmem_t : t ∈ Metric.ball (0 : ℝ) δ ∩ ({0} : Set ℝ)ᶜ := by
    refine ⟨?_, ht_pos.ne'⟩
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_pos ht_pos]
    exact ht_lt
  have hpos_slope : 0 < t⁻¹ * (f t - f 0) := by
    simpa [smul_eq_mul] using hball hmem_t
  rw [hf0, sub_zero] at hpos_slope
  have ht_inv_pos : 0 < t⁻¹ := inv_pos.mpr ht_pos
  have := mul_pos ht_pos hpos_slope
  rw [← mul_assoc, mul_inv_cancel₀ ht_pos.ne', one_mul] at this
  exact this

private lemma hasDerivAt_streamLL_geomCacheMix {V D : ℕ} {p_base q_cache μ : Fin V → ℝ}
    (hp : IsPosProbDist p_base) (β : ℝ) (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) :
    HasDerivAt
      (fun lam : ℝ => streamLL μ (geomCacheMix p_base q_cache lam β b u))
      (∑ v : Fin V, μ v * (q_cache v / geomContextProb p_base β b u v - 1)) 0 := by
  set p_geom := geomContextProb p_base β b u
  have hpg : IsPosProbDist p_geom := geomContextProb_isPosProbDist hp β b u
  have hterm : ∀ v ∈ (Finset.univ : Finset (Fin V)),
      HasDerivAt
        (fun lam : ℝ => μ v * Real.log (geomCacheMix p_base q_cache lam β b u v))
        (μ v * (q_cache v / p_geom v - 1)) 0 := by
    intro v _
    have hmix_d : HasDerivAt
        (fun lam : ℝ => (1 - lam) * p_geom v + lam * q_cache v)
        (q_cache v - p_geom v) 0 := by
      have h1 : HasDerivAt (fun lam : ℝ => (1 - lam) * p_geom v) (-p_geom v) 0 := by
        have := ((hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub (hasDerivAt_id (0 : ℝ))).mul_const (p_geom v)
        simpa using this
      have h2 : HasDerivAt (fun lam : ℝ => lam * q_cache v) (q_cache v) 0 := by
        simpa using (hasDerivAt_id (0 : ℝ)).mul_const (q_cache v)
      convert h1.add h2 using 1
      ring
    have hval0 : (1 - (0 : ℝ)) * p_geom v + (0 : ℝ) * q_cache v = p_geom v := by ring
    have hlog_d : HasDerivAt
        (fun lam : ℝ => Real.log ((1 - lam) * p_geom v + lam * q_cache v))
        ((q_cache v - p_geom v) / p_geom v) 0 := by
      have h1 := hmix_d.log (by rw [hval0]; exact (hpg.1 v).ne')
      simpa [hval0] using h1
    have hdiv_eq : (q_cache v - p_geom v) / p_geom v = q_cache v / p_geom v - 1 := by
      field_simp [(hpg.1 v).ne']
    rw [hdiv_eq] at hlog_d
    simpa [geomCacheMix, cacheMix, p_geom] using hlog_d.const_mul (μ v)
  simpa [streamLL, p_geom] using HasDerivAt.fun_sum hterm

/-- **THEOREM 1 (UNIGRAM CACHE VS. GEOMETRIC CONTEXT SEPARATION).**
Rooted onto `MotherPrimitive.motherEnergy` via `procrustesBondCoupling : Coupling (Fin 2)`:
1. **(a) Bursty repetition advantage & rare-token divergence:** `cacheMix` increases log-likelihood
   iff `p_base w < q_cache w` (with strict lower bound `log (lam * q_cache w / p_base w)` when `0 < q_cache w`),
   preserves `IsPosProbDist`, and diverges to `+∞` as `p_base → 0⁺` for any fixed `0 < q_val`;
2. **(b) Exact zero-count novel-token penalty floor:** whenever `q_cache w = 0`, every token-ID
   unigram cache suffers the exact negative penalty `log (1 - lam) < 0` independent of `p_base w`, `b`, and `u w`;
3. **(c) Boltzmann-Gibbs `MotherPrimitive` geometric context pullback strictly beats Unigram Cache
   on zero-count novel in-topic tokens:** proves `geomContextEnergy b u_w = -⟨b, u_w⟩`, exact finite-`β`
   log-gain equivalence `(1/β) * log Z(β) < ⟨b, u w⟩`, Jensen floor `E_align ≤ (1/β) * log Z(β)`, exact
   derivative `⟨b, u w⟩ - E_align` at `β = 0`, sharp mean-alignment equivalence
   `(∃ β > 0, p_base w < p_geom(β, w)) ↔ (∃ β₀ > 0, ∀ β ∈ (0, β₀), p_base w < p_geom(β, w)) ↔ E_align < ⟨b, u w⟩`,
   all-`β > 0` gain for non-degenerate vocabulary-maximal alignment, and strict victory over every
   token-ID unigram cache by `> |log (1 - lam)|` on zero-count novel tokens;
4. **(d) Strict dominance of combined burstiness + geometric context (`geomCacheMix`) on mixed streams:**
   pointwise dominance on novel and bursty tokens, stream-level strict dominance over pure `cacheMix`
   for every `lam ∈ [0, 1)` on in-topic streams, sharp burstiness-gain iff `1 < ∑ μ_v (q_cache v / p_geom v)`
   for beating pure `p_geom`, and simultaneous strict triple dominance over `p_base`, `p_geom`, and `cacheMix`. -/
theorem unigram_cache_vs_geometric_context_separation :
    -- (a) Bursty repetition advantage & rare-token divergence
    ((∀ {V : ℕ} (p_base q_cache : Fin V → ℝ) (lam : ℝ) (w : Fin V),
        0 < lam → lam < 1 → 0 < p_base w → 0 ≤ q_cache w →
        0 < cacheMix p_base q_cache lam w ∧
        (0 < Real.log (cacheMix p_base q_cache lam w) - Real.log (p_base w) ↔
          p_base w < q_cache w) ∧
        (Real.log (cacheMix p_base q_cache lam w) - Real.log (p_base w) = 0 ↔
          p_base w = q_cache w) ∧
        (0 < q_cache w →
          Real.log (lam * q_cache w / p_base w)
            < Real.log (cacheMix p_base q_cache lam w) - Real.log (p_base w)) ∧
        (IsPosProbDist p_base → IsProbDist q_cache →
          IsPosProbDist (cacheMix p_base q_cache lam))) ∧
     (∀ (lam q_val : ℝ), 0 < lam → lam < 1 → 0 < q_val →
        Filter.Tendsto
          (fun p : ℝ => Real.log ((1 - lam) * p + lam * q_val) - Real.log p)
          (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop)) ∧
    -- (b) Exact zero-count novel-token penalty floor of every token-ID Unigram Cache
    (∀ {V : ℕ} (p_base q_cache : Fin V → ℝ) (lam : ℝ) (w : Fin V),
        0 < lam → lam < 1 → 0 < p_base w → q_cache w = 0 →
        cacheMix p_base q_cache lam w = (1 - lam) * p_base w ∧
        Real.log (cacheMix p_base q_cache lam w) - Real.log (p_base w) = Real.log (1 - lam) ∧
        Real.log (1 - lam) < 0 ∧
        |Real.log (1 - lam)| = -Real.log (1 - lam)) ∧
    -- (c) MotherPrimitive Gibbs geometric context pullback strictly beats Unigram Cache on zero-count novel tokens
    ((∀ {D : ℕ} (b u_w : Fin D → ℝ), geomContextEnergy b u_w = -dotProduct b u_w) ∧
     (∀ {V D : ℕ} (p_base : Fin V → ℝ) (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ) (w : Fin V),
        IsPosProbDist p_base →
        let E_align := ∑ v : Fin V, p_base v * dotProduct b (u v)
        (∀ β : ℝ,
          0 < geomPartition p_base β b u ∧
          IsPosProbDist (geomContextProb p_base β b u) ∧
          Real.log (geomContextProb p_base β b u w) - Real.log (p_base w)
            = β * dotProduct b (u w) - Real.log (geomPartition p_base β b u)) ∧
        (∀ β : ℝ, 0 < β →
          (0 < Real.log (geomContextProb p_base β b u w) - Real.log (p_base w) ↔
            (1 / β) * Real.log (geomPartition p_base β b u) < dotProduct b (u w)) ∧
          E_align ≤ (1 / β) * Real.log (geomPartition p_base β b u)) ∧
        HasDerivAt
          (fun β : ℝ => Real.log (geomContextProb p_base β b u w) - Real.log (p_base w))
          (dotProduct b (u w) - E_align) 0 ∧
        ((∃ β : ℝ, 0 < β ∧ p_base w < geomContextProb p_base β b u w) ↔
          E_align < dotProduct b (u w)) ∧
        ((∃ β₀ : ℝ, 0 < β₀ ∧ ∀ β : ℝ, 0 < β → β < β₀ →
            p_base w < geomContextProb p_base β b u w) ↔
          E_align < dotProduct b (u w)) ∧
        ((∀ v : Fin V, dotProduct b (u v) ≤ dotProduct b (u w)) →
          (∃ v : Fin V, dotProduct b (u v) < dotProduct b (u w)) →
          ∀ β : ℝ, 0 < β →
            0 < Real.log (geomContextProb p_base β b u w) - Real.log (p_base w)) ∧
        (∀ (q_cache : Fin V → ℝ) (lam β : ℝ),
          0 < lam → lam < 1 → q_cache w = 0 →
          p_base w < geomContextProb p_base β b u w →
          Real.log (geomContextProb p_base β b u w) - Real.log (cacheMix p_base q_cache lam w)
            = (Real.log (geomContextProb p_base β b u w) - Real.log (p_base w)) +
                |Real.log (1 - lam)| ∧
          |Real.log (1 - lam)|
            < Real.log (geomContextProb p_base β b u w) - Real.log (cacheMix p_base q_cache lam w)))) ∧
    -- (d) Orthogonal burstiness + geometric context strictly dominates on mixed streams
    (∀ {V D : ℕ} (p_base q_cache μ : Fin V → ℝ) (β : ℝ) (b : Fin D → ℝ)
        (u : Fin V → Fin D → ℝ),
        IsPosProbDist p_base → IsProbDist q_cache → IsProbDist μ →
        let p_geom := geomContextProb p_base β b u
        (∀ lam : ℝ, 0 < lam → lam < 1 →
          IsPosProbDist (geomCacheMix p_base q_cache lam β b u)) ∧
        (∀ lam : ℝ, 0 < lam → lam < 1 →
          (∀ w : Fin V, p_base w < p_geom w →
            cacheMix p_base q_cache lam w < geomCacheMix p_base q_cache lam β b u w ∧
            (q_cache w = 0 →
              Real.log (geomCacheMix p_base q_cache lam β b u w) -
                Real.log (cacheMix p_base q_cache lam w)
                = Real.log (p_geom w) - Real.log (p_base w) ∧
              (p_base w < geomCacheMix p_base q_cache lam β b u w ↔
                lam < 1 - p_base w / p_geom w))) ∧
          (∀ w : Fin V, p_base w ≤ p_geom w → p_geom w < q_cache w →
            p_base w < geomCacheMix p_base q_cache lam β b u w ∧
            p_geom w < geomCacheMix p_base q_cache lam β b u w ∧
            cacheMix p_base q_cache lam w ≤ geomCacheMix p_base q_cache lam β b u w)) ∧
        ((∀ v : Fin V, 0 < μ v → p_base v ≤ p_geom v) →
          (∃ v : Fin V, 0 < μ v ∧ p_base v < p_geom v) →
          streamLL μ p_base < streamLL μ p_geom ∧
          ∀ lam : ℝ, 0 ≤ lam → lam < 1 →
            streamLL μ (cacheMix p_base q_cache lam)
              < streamLL μ (geomCacheMix p_base q_cache lam β b u)) ∧
        HasDerivAt
          (fun lam : ℝ => streamLL μ (geomCacheMix p_base q_cache lam β b u))
          (∑ v : Fin V, μ v * (q_cache v / p_geom v - 1)) 0 ∧
        ((∃ lam : ℝ, 0 < lam ∧ lam < 1 ∧
            streamLL μ p_geom < streamLL μ (geomCacheMix p_base q_cache lam β b u)) ↔
          1 < ∑ v : Fin V, μ v * (q_cache v / p_geom v)) ∧
        ((∃ lam₀ : ℝ, 0 < lam₀ ∧ lam₀ ≤ 1 ∧
            ∀ lam : ℝ, 0 < lam → lam < lam₀ →
              streamLL μ p_geom < streamLL μ (geomCacheMix p_base q_cache lam β b u)) ↔
          1 < ∑ v : Fin V, μ v * (q_cache v / p_geom v)) ∧
        ((∀ v : Fin V, 0 < μ v → p_base v ≤ p_geom v) →
          (∃ v : Fin V, 0 < μ v ∧ p_base v < p_geom v) →
          1 < ∑ v : Fin V, μ v * (q_cache v / p_geom v) →
          ∃ lam₀ : ℝ, 0 < lam₀ ∧ lam₀ ≤ 1 ∧
            ∀ lam : ℝ, 0 < lam → lam < lam₀ →
              streamLL μ p_base < streamLL μ (geomCacheMix p_base q_cache lam β b u) ∧
              streamLL μ p_geom < streamLL μ (geomCacheMix p_base q_cache lam β b u) ∧
              streamLL μ (cacheMix p_base q_cache lam)
                < streamLL μ (geomCacheMix p_base q_cache lam β b u))) := by
  refine ⟨⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, ?_⟩
  · -- (a1) Bursty repetition advantage
    intro V p_base q_cache lam w hlam0 hlam1 hpb hqc
    have hmix_pos : 0 < cacheMix p_base q_cache lam w := by
      unfold cacheMix
      have h1 : 0 < (1 - lam) * p_base w := mul_pos (by linarith) hpb
      have h2 : 0 ≤ lam * q_cache w := mul_nonneg (le_of_lt hlam0) hqc
      linarith
    have hdiff_gt : 0 < Real.log (cacheMix p_base q_cache lam w) - Real.log (p_base w) ↔
        p_base w < q_cache w := by
      rw [sub_pos, Real.log_lt_log_iff hpb hmix_pos]
      unfold cacheMix
      constructor <;> intro h <;> nlinarith
    have hdiff_eq : Real.log (cacheMix p_base q_cache lam w) - Real.log (p_base w) = 0 ↔
        p_base w = q_cache w := by
      rw [sub_eq_zero, Real.log_injOn_pos.eq_iff (Set.mem_Ioi.mpr hmix_pos) (Set.mem_Ioi.mpr hpb)]
      unfold cacheMix
      constructor <;> intro h <;> nlinarith
    refine ⟨hmix_pos, hdiff_gt, hdiff_eq, fun hqc_pos => ?_, fun hpb_dist hqc_dist => ?_⟩
    · rw [← Real.log_div hmix_pos.ne' hpb.ne']
      refine Real.log_lt_log (div_pos (mul_pos hlam0 hqc_pos) hpb) ?_
      rw [div_lt_div_iff_of_pos_right hpb]
      unfold cacheMix
      nlinarith
    · refine ⟨fun v => ?_, ?_⟩
      · unfold cacheMix
        have h1 : 0 < (1 - lam) * p_base v := mul_pos (by linarith) (hpb_dist.1 v)
        have h2 : 0 ≤ lam * q_cache v := mul_nonneg (le_of_lt hlam0) (hqc_dist.1 v)
        linarith
      · unfold cacheMix
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hpb_dist.2, hqc_dist.2]
        ring
  · -- (a2) Rare-word log-gain divergence as p → 0⁺
    intro lam q_val hlam0 hlam1 hq_pos
    have hinv_top : Filter.Tendsto (fun p : ℝ => p⁻¹) (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop :=
      tendsto_inv_nhdsGT_zero
    have hmul_top : Filter.Tendsto (fun p : ℝ => (lam * q_val) * p⁻¹)
        (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop :=
      Filter.Tendsto.const_mul_atTop (mul_pos hlam0 hq_pos) hinv_top
    have hadd_top : Filter.Tendsto (fun p : ℝ => (1 - lam) + (lam * q_val) * p⁻¹)
        (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop :=
      Filter.tendsto_atTop_add_const_left _ (1 - lam) hmul_top
    have hlog_top : Filter.Tendsto (fun p : ℝ => Real.log ((1 - lam) + (lam * q_val) * p⁻¹))
        (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop :=
      Real.tendsto_log_atTop.comp hadd_top
    refine hlog_top.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with p hp
    have hp_pos : 0 < p := hp
    have hmix_pos : 0 < (1 - lam) * p + lam * q_val := by
      nlinarith [mul_pos hlam0 hq_pos]
    rw [← Real.log_div hmix_pos.ne' hp_pos.ne']
    congr 1
    field_simp [hp_pos.ne']
  · -- (b) Exact zero-count novel-token penalty floor
    intro V p_base q_cache lam w hlam0 hlam1 hpb hq0
    have heq : cacheMix p_base q_cache lam w = (1 - lam) * p_base w := by
      unfold cacheMix; rw [hq0, mul_zero, add_zero]
    have h1m_pos : 0 < 1 - lam := by linarith
    have hlog_eq : Real.log (cacheMix p_base q_cache lam w) - Real.log (p_base w)
        = Real.log (1 - lam) := by
      rw [heq, Real.log_mul h1m_pos.ne' hpb.ne']
      ring
    have hlog_neg : Real.log (1 - lam) < 0 := Real.log_neg h1m_pos (by linarith)
    exact ⟨heq, hlog_eq, hlog_neg, abs_of_neg hlog_neg⟩
  · -- (c1) MotherPrimitive bond identity
    intro D b u_w
    exact geomContextEnergy_eq_neg_dot b u_w
  · -- (c2) Gibbs geometric context pullback & victory over Unigram Cache
    intro V D p_base b u w hp
    dsimp only
    set E_align := ∑ v : Fin V, p_base v * dotProduct b (u v)
    have hall_β : ∀ β : ℝ,
        0 < geomPartition p_base β b u ∧
        IsPosProbDist (geomContextProb p_base β b u) ∧
        Real.log (geomContextProb p_base β b u w) - Real.log (p_base w)
          = β * dotProduct b (u w) - Real.log (geomPartition p_base β b u) := by
      intro β
      have hZ : 0 < geomPartition p_base β b u := geomPartition_pos hp β b u
      have hdist := geomContextProb_isPosProbDist hp β b u
      refine ⟨hZ, hdist, ?_⟩
      unfold geomContextProb
      rw [geomContextEnergy_eq_neg_dot,
        Real.log_div (mul_pos (hp.1 w) (Real.exp_pos _)).ne' hZ.ne',
        Real.log_mul (hp.1 w).ne' (Real.exp_pos _).ne', Real.log_exp]
      ring
    have hpos_β : ∀ β : ℝ, 0 < β →
        (0 < Real.log (geomContextProb p_base β b u w) - Real.log (p_base w) ↔
          (1 / β) * Real.log (geomPartition p_base β b u) < dotProduct b (u w)) ∧
        E_align ≤ (1 / β) * Real.log (geomPartition p_base β b u) := by
      intro β hβ
      have hZ := (hall_β β).1
      have hlog := (hall_β β).2.2
      refine ⟨?_, ?_⟩
      · rw [hlog, sub_pos]
        constructor
        · intro hlt
          have := mul_lt_mul_of_pos_left hlt (div_pos one_pos hβ)
          have hlhs : 1 / β * (β * dotProduct b (u w)) = dotProduct b (u w) := by
            field_simp [hβ.ne']
          linarith
        · intro hlt
          have := mul_lt_mul_of_pos_left hlt hβ
          have hrhs : β * (1 / β * Real.log (geomPartition p_base β b u))
              = Real.log (geomPartition p_base β b u) := by
            field_simp [hβ.ne']
          linarith
      · have hj := geomPartition_jensen_ge hp β b u
        have hlj : β * E_align ≤ Real.log (geomPartition p_base β b u) := by
          rw [← Real.log_exp (β * E_align)]
          exact Real.log_le_log (Real.exp_pos _) hj
        have := mul_le_mul_of_nonneg_left hlj (le_of_lt (div_pos one_pos hβ))
        have hlhs : 1 / β * (β * E_align) = E_align := by field_simp [hβ.ne']
        linarith
    have hderiv := hasDerivAt_geomLogGain hp b u w
    have hiff_small : (∃ β₀ : ℝ, 0 < β₀ ∧ ∀ β : ℝ, 0 < β → β < β₀ →
        p_base w < geomContextProb p_base β b u w) ↔ E_align < dotProduct b (u w) := by
      constructor
      · rintro ⟨β₀, hβ₀, hfor⟩
        have hhalf_pos : 0 < β₀ / 2 := by linarith
        have hlt := hfor (β₀ / 2) hhalf_pos (by linarith)
        have hlog_pos : 0 < Real.log (geomContextProb p_base (β₀ / 2) b u w) - Real.log (p_base w) :=
          sub_pos.mpr (Real.log_lt_log (hp.1 w) hlt)
        have h1 := (hpos_β (β₀ / 2) hhalf_pos).1.mp hlog_pos
        have h2 := (hpos_β (β₀ / 2) hhalf_pos).2
        linarith
      · intro hgt
        have hf0 : Real.log (geomContextProb p_base 0 b u w) - Real.log (p_base w) = 0 := by
          rw [(hall_β 0).2.2]
          have hZ0 : geomPartition p_base 0 b u = 1 := by unfold geomPartition; simp [hp.2]
          rw [hZ0, Real.log_one]; ring
        obtain ⟨β₀, hβ₀, hfor⟩ := pos_of_hasDerivAt_zero_pos hf0 hderiv (sub_pos.mpr hgt)
        refine ⟨β₀, hβ₀, fun β hβ0 hβlt => ?_⟩
        have hpg_pos := ((hall_β β).2.1.1 w)
        exact (Real.log_lt_log_iff (hp.1 w) hpg_pos).mp (sub_pos.mp (hfor β hβ0 hβlt))
    have hiff_ex : (∃ β : ℝ, 0 < β ∧ p_base w < geomContextProb p_base β b u w) ↔
        E_align < dotProduct b (u w) := by
      constructor
      · rintro ⟨β, hβ, hlt⟩
        have hlog_pos : 0 < Real.log (geomContextProb p_base β b u w) - Real.log (p_base w) :=
          sub_pos.mpr (Real.log_lt_log (hp.1 w) hlt)
        have h1 := (hpos_β β hβ).1.mp hlog_pos
        have h2 := (hpos_β β hβ).2
        linarith
      · intro hgt
        obtain ⟨β₀, hβ₀, hfor⟩ := hiff_small.mpr hgt
        exact ⟨β₀ / 2, by linarith, hfor (β₀ / 2) (by linarith) (by linarith)⟩
    refine ⟨hall_β, hpos_β, hderiv, hiff_ex, hiff_small, ?_, ?_⟩
    · -- All-β > 0 gain for non-degenerate vocabulary-maximal alignment
      intro hmax ⟨v₀, hv₀⟩ β hβ
      have hZ_lt : geomPartition p_base β b u < Real.exp (β * dotProduct b (u w)) := by
        have hrhs : Real.exp (β * dotProduct b (u w))
            = ∑ v : Fin V, p_base v * Real.exp (β * dotProduct b (u w)) := by
          rw [← Finset.sum_mul, hp.2, one_mul]
        rw [hrhs]
        unfold geomPartition
        refine Finset.sum_lt_sum (fun v _ => ?_) ⟨v₀, Finset.mem_univ v₀, ?_⟩
        · rw [geomContextEnergy_eq_neg_dot]
          have hrew : -β * -dotProduct b (u v) = β * dotProduct b (u v) := by ring
          rw [hrew]
          exact mul_le_mul_of_nonneg_left
            (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left (hmax v) (le_of_lt hβ)))
            (le_of_lt (hp.1 v))
        · rw [geomContextEnergy_eq_neg_dot]
          have hrew : -β * -dotProduct b (u v₀) = β * dotProduct b (u v₀) := by ring
          rw [hrew]
          exact mul_lt_mul_of_pos_left
            (Real.exp_lt_exp.mpr (mul_lt_mul_of_pos_left hv₀ hβ))
            (hp.1 v₀)
      rw [(hall_β β).2.2, sub_pos]
      have hZ_pos := (hall_β β).1
      rw [← Real.log_exp (β * dotProduct b (u w))]
      exact Real.log_lt_log hZ_pos hZ_lt
    · -- Strict victory over every token-ID Unigram Cache on zero-count novel token w
      intro q_cache lam β hlam0 hlam1 hq0 hpg_gt
      have h1m_pos : 0 < 1 - lam := by linarith
      have hlog1m_neg : Real.log (1 - lam) < 0 := Real.log_neg h1m_pos (by linarith)
      have habs : |Real.log (1 - lam)| = -Real.log (1 - lam) := abs_of_neg hlog1m_neg
      have hcache_eq : cacheMix p_base q_cache lam w = (1 - lam) * p_base w := by
        unfold cacheMix; rw [hq0, mul_zero, add_zero]
      have hcache_log : Real.log (cacheMix p_base q_cache lam w)
          = Real.log (1 - lam) + Real.log (p_base w) := by
        rw [hcache_eq, Real.log_mul h1m_pos.ne' (hp.1 w).ne']
      have hgain_pos : 0 < Real.log (geomContextProb p_base β b u w) - Real.log (p_base w) :=
        sub_pos.mpr (Real.log_lt_log (hp.1 w) hpg_gt)
      have heq : Real.log (geomContextProb p_base β b u w) - Real.log (cacheMix p_base q_cache lam w)
          = (Real.log (geomContextProb p_base β b u w) - Real.log (p_base w)) +
              |Real.log (1 - lam)| := by
        rw [hcache_log, habs]; ring
      exact ⟨heq, by linarith⟩
  · -- (d) Orthogonal burstiness + geometric context dominance on mixed streams
    intro V D p_base q_cache μ β b u hp hq hμ
    dsimp only
    set p_geom := geomContextProb p_base β b u
    have hpg : IsPosProbDist p_geom := geomContextProb_isPosProbDist hp β b u
    have hmix_dist : ∀ lam : ℝ, 0 < lam → lam < 1 →
        IsPosProbDist (geomCacheMix p_base q_cache lam β b u) := by
      intro lam hlam0 hlam1
      refine ⟨fun v => ?_, ?_⟩
      · unfold geomCacheMix cacheMix
        have h1 : 0 < (1 - lam) * p_geom v := mul_pos (by linarith) (hpg.1 v)
        have h2 : 0 ≤ lam * q_cache v := mul_nonneg (le_of_lt hlam0) (hq.1 v)
        linarith
      · unfold geomCacheMix cacheMix
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hpg.2, hq.2]
        ring
    have hpt : ∀ lam : ℝ, 0 < lam → lam < 1 →
        (∀ w : Fin V, p_base w < p_geom w →
          cacheMix p_base q_cache lam w < geomCacheMix p_base q_cache lam β b u w ∧
          (q_cache w = 0 →
            Real.log (geomCacheMix p_base q_cache lam β b u w) -
              Real.log (cacheMix p_base q_cache lam w)
              = Real.log (p_geom w) - Real.log (p_base w) ∧
            (p_base w < geomCacheMix p_base q_cache lam β b u w ↔
              lam < 1 - p_base w / p_geom w))) ∧
        (∀ w : Fin V, p_base w ≤ p_geom w → p_geom w < q_cache w →
          p_base w < geomCacheMix p_base q_cache lam β b u w ∧
          p_geom w < geomCacheMix p_base q_cache lam β b u w ∧
          cacheMix p_base q_cache lam w ≤ geomCacheMix p_base q_cache lam β b u w) := by
      intro lam hlam0 hlam1
      have h1m_pos : 0 < 1 - lam := by linarith
      refine ⟨fun w hlt => ⟨?_, fun hq0 => ⟨?_, ?_⟩⟩, fun w hle hlt => ?_⟩
      · unfold geomCacheMix cacheMix
        nlinarith
      · have h1 : geomCacheMix p_base q_cache lam β b u w = (1 - lam) * p_geom w := by
          unfold geomCacheMix cacheMix; rw [hq0, mul_zero, add_zero]
        have h2 : cacheMix p_base q_cache lam w = (1 - lam) * p_base w := by
          unfold cacheMix; rw [hq0, mul_zero, add_zero]
        rw [h1, h2, Real.log_mul h1m_pos.ne' (hpg.1 w).ne', Real.log_mul h1m_pos.ne' (hp.1 w).ne']
        ring
      · have h1 : geomCacheMix p_base q_cache lam β b u w = (1 - lam) * p_geom w := by
          unfold geomCacheMix cacheMix; rw [hq0, mul_zero, add_zero]
        rw [h1]
        have hpgw : 0 < p_geom w := hpg.1 w
        constructor
        · intro hgt
          have hdiv := (div_lt_iff₀ hpgw).mpr hgt
          linarith
        · intro hlam_lt
          have hdiv : p_base w / p_geom w < 1 - lam := by linarith
          exact (div_lt_iff₀ hpgw).mp hdiv
      · unfold geomCacheMix cacheMix
        refine ⟨by nlinarith, by nlinarith, by nlinarith⟩
    have hstream_cache : (∀ v : Fin V, 0 < μ v → p_base v ≤ p_geom v) →
        (∃ v : Fin V, 0 < μ v ∧ p_base v < p_geom v) →
        streamLL μ p_base < streamLL μ p_geom ∧
        ∀ lam : ℝ, 0 ≤ lam → lam < 1 →
          streamLL μ (cacheMix p_base q_cache lam)
            < streamLL μ (geomCacheMix p_base q_cache lam β b u) := by
      intro hall ⟨v₀, hv₀μ, hv₀lt⟩
      refine ⟨?_, fun lam hlam0 hlam1 => ?_⟩
      · unfold streamLL
        refine Finset.sum_lt_sum (fun v _ => ?_) ⟨v₀, Finset.mem_univ v₀,
          mul_lt_mul_of_pos_left (Real.log_lt_log (hp.1 v₀) hv₀lt) hv₀μ⟩
        rcases (hμ.1 v).lt_or_eq with hpos | hzero
        · exact mul_le_mul_of_nonneg_left (Real.log_le_log (hp.1 v) (hall v hpos)) (le_of_lt hpos)
        · rw [← hzero, zero_mul, zero_mul]
      · have h1m_pos : 0 < 1 - lam := by linarith
        have hcm_pos : ∀ v : Fin V, 0 < cacheMix p_base q_cache lam v := fun v => by
          unfold cacheMix
          have h1 : 0 < (1 - lam) * p_base v := mul_pos h1m_pos (hp.1 v)
          have h2 : 0 ≤ lam * q_cache v := mul_nonneg hlam0 (hq.1 v)
          linarith
        unfold streamLL
        refine Finset.sum_lt_sum (fun v _ => ?_) ⟨v₀, Finset.mem_univ v₀, ?_⟩
        · rcases (hμ.1 v).lt_or_eq with hpos | hzero
          · have hle : cacheMix p_base q_cache lam v ≤ geomCacheMix p_base q_cache lam β b u v := by
              unfold geomCacheMix cacheMix
              nlinarith [hall v hpos]
            exact mul_le_mul_of_nonneg_left (Real.log_le_log (hcm_pos v) hle) (le_of_lt hpos)
          · rw [← hzero, zero_mul, zero_mul]
        · have hlt : cacheMix p_base q_cache lam v₀ < geomCacheMix p_base q_cache lam β b u v₀ := by
            unfold geomCacheMix cacheMix
            nlinarith
          exact mul_lt_mul_of_pos_left (Real.log_lt_log (hcm_pos v₀) hlt) hv₀μ
    have hderiv_lam := hasDerivAt_streamLL_geomCacheMix (q_cache := q_cache) (μ := μ) hp β b u
    have hsum_ident : (∑ v : Fin V, μ v * (q_cache v / p_geom v - 1))
        = (∑ v : Fin V, μ v * (q_cache v / p_geom v)) - 1 := by
      have hsub : (∑ v : Fin V, μ v * (q_cache v / p_geom v - 1))
          = (∑ v : Fin V, μ v * (q_cache v / p_geom v)) - ∑ v : Fin V, μ v := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun v _ => by ring
      rw [hsub, hμ.2]
    have hupper_lam : ∀ lam : ℝ, 0 < lam → lam < 1 →
        streamLL μ (geomCacheMix p_base q_cache lam β b u) - streamLL μ p_geom
          ≤ lam * ((∑ v : Fin V, μ v * (q_cache v / p_geom v)) - 1) := by
      intro lam hlam0 hlam1
      have hdiff : streamLL μ (geomCacheMix p_base q_cache lam β b u) - streamLL μ p_geom
          = ∑ v : Fin V, μ v * Real.log (geomCacheMix p_base q_cache lam β b u v / p_geom v) := by
        unfold streamLL
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun v _ => ?_
        have hm_pos := (hmix_dist lam hlam0 hlam1).1 v
        rw [Real.log_div hm_pos.ne' (hpg.1 v).ne']
        ring
      rw [hdiff, ← hsum_ident, Finset.mul_sum]
      refine Finset.sum_le_sum fun v _ => ?_
      have hratio_pos : 0 < geomCacheMix p_base q_cache lam β b u v / p_geom v :=
        div_pos ((hmix_dist lam hlam0 hlam1).1 v) (hpg.1 v)
      have hlog_le := Real.log_le_sub_one_of_pos hratio_pos
      have hsub_eq : geomCacheMix p_base q_cache lam β b u v / p_geom v - 1
          = lam * (q_cache v / p_geom v - 1) := by
        unfold geomCacheMix cacheMix
        field_simp [(hpg.1 v).ne']
        ring
      rw [hsub_eq] at hlog_le
      have := mul_le_mul_of_nonneg_left hlog_le (hμ.1 v)
      linarith
    have hiff_lam_small : (∃ lam₀ : ℝ, 0 < lam₀ ∧ lam₀ ≤ 1 ∧
        ∀ lam : ℝ, 0 < lam → lam < lam₀ →
          streamLL μ p_geom < streamLL μ (geomCacheMix p_base q_cache lam β b u)) ↔
        1 < ∑ v : Fin V, μ v * (q_cache v / p_geom v) := by
      constructor
      · rintro ⟨lam₀, h0, hle1, hfor⟩
        have hhalf_pos : 0 < lam₀ / 2 := by linarith
        have hhalf_lt1 : lam₀ / 2 < 1 := by linarith
        have hlt := hfor (lam₀ / 2) hhalf_pos (by linarith)
        have hup := hupper_lam (lam₀ / 2) hhalf_pos hhalf_lt1
        nlinarith
      · intro hgt
        have hf0 : streamLL μ (geomCacheMix p_base q_cache 0 β b u) - streamLL μ p_geom = 0 := by
          have heq : geomCacheMix p_base q_cache 0 β b u = p_geom := by
            funext v; unfold geomCacheMix cacheMix; ring
          rw [heq, sub_self]
        have hd_sub : HasDerivAt
            (fun lam : ℝ => streamLL μ (geomCacheMix p_base q_cache lam β b u) - streamLL μ p_geom)
            (∑ v : Fin V, μ v * (q_cache v / p_geom v - 1)) 0 := by
          simpa using hderiv_lam.sub_const (streamLL μ p_geom)
        have hpos_d : 0 < ∑ v : Fin V, μ v * (q_cache v / p_geom v - 1) := by
          rw [hsum_ident]; linarith
        obtain ⟨δ, hδ_pos, hfor⟩ := pos_of_hasDerivAt_zero_pos hf0 hd_sub hpos_d
        refine ⟨min δ 1, lt_min hδ_pos zero_lt_one, min_le_right _ _, fun lam hlam0 hlam_lt => ?_⟩
        exact sub_pos.mp (hfor lam hlam0 (lt_of_lt_of_le hlam_lt (min_le_left _ _)))
    have hiff_lam_ex : (∃ lam : ℝ, 0 < lam ∧ lam < 1 ∧
        streamLL μ p_geom < streamLL μ (geomCacheMix p_base q_cache lam β b u)) ↔
        1 < ∑ v : Fin V, μ v * (q_cache v / p_geom v) := by
      constructor
      · rintro ⟨lam, hlam0, hlam1, hlt⟩
        have hup := hupper_lam lam hlam0 hlam1
        nlinarith
      · intro hgt
        obtain ⟨lam₀, h0, hle1, hfor⟩ := hiff_lam_small.mpr hgt
        exact ⟨lam₀ / 2, by linarith, by linarith, hfor (lam₀ / 2) (by linarith) (by linarith)⟩
    refine ⟨hmix_dist, hpt, hstream_cache, hderiv_lam, hiff_lam_ex, hiff_lam_small, ?_⟩
    · intro hall hex hburst
      obtain ⟨hbase_lt_geom, hcache_lt_both⟩ := hstream_cache hall hex
      obtain ⟨lam₀, h0, hle1, hfor⟩ := hiff_lam_small.mpr hburst
      refine ⟨lam₀, h0, hle1, fun lam hlam0 hlam_lt => ?_⟩
      have hgeom_lt_both := hfor lam hlam0 hlam_lt
      exact ⟨lt_trans hbase_lt_geom hgeom_lt_both, hgeom_lt_both,
        hcache_lt_both lam (le_of_lt hlam0) (lt_of_lt_of_le hlam_lt hle1)⟩

end UnigramCacheVsGeometricContext

/-! ============================================================================
    SECTION 2 — SLAM LOOP-CLOSURE CONTRACTION & ETERNAL DOORWAY PERSISTENCE
    ============================================================================ -/

section SlamLoopClosurePersistence

/-- Open-loop dead-reckoning drift accumulation `δ_T = T * b_drift` after `T` steps at systematic
bias `b_drift`. -/
def openLoopDrift (b_drift : ℝ) (T : ℕ) : ℝ :=
  (T : ℝ) * b_drift

/-- Invariant trapping radius `ε_∞ = η_max / γ + r_lm` of per-step landmark loop-closure contraction
with contraction gain `γ ∈ (0, 1]`, bounded step drift `η_max ≥ 0`, and landmark anchor residual
`r_lm ≥ 0`. -/
noncomputable def trappingRadius (γ η_max r_lm : ℝ) : ℝ :=
  η_max / γ + r_lm

/-- Discrete loop-closure contraction recurrence `|δ (k + 1)| ≤ (1 - γ) * |δ k| + η_max + γ * r_lm`. -/
def ObeysLoopClosureBound (γ η_max r_lm : ℝ) (δ : ℕ → ℝ) : Prop :=
  ∀ k : ℕ, |δ (k + 1)| ≤ (1 - γ) * |δ k| + η_max + γ * r_lm

/-- Linear landmark-fusion update `δ_{k+1} = (1 - γ) * δ_k + η_step + γ * δ_lm`. -/
def linearLoopClosureStep (γ δ_prev η_step δ_lm : ℝ) : ℝ :=
  (1 - γ) * δ_prev + η_step + γ * δ_lm

private lemma loopClosure_sharp_contraction {γ η_max r_lm : ℝ}
    (hγ0 : 0 < γ) (hγ1 : γ ≤ 1) {δ : ℕ → ℝ}
    (hrec : ObeysLoopClosureBound γ η_max r_lm δ) (k : ℕ) :
    |δ k| ≤ (1 - γ) ^ k * |δ 0| + (1 - (1 - γ) ^ k) * trappingRadius γ η_max r_lm := by
  set ε_inf := trappingRadius γ η_max r_lm
  have hfix : (1 - γ) * ε_inf + η_max + γ * r_lm = ε_inf := by
    dsimp only [ε_inf, trappingRadius]
    field_simp [hγ0.ne']
    ring
  have hshift : ∀ n : ℕ, |δ n| - ε_inf ≤ (1 - γ) ^ n * (|δ 0| - ε_inf) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have hstep := hrec n
      have h1m_nn : 0 ≤ 1 - γ := by linarith
      have hmul := mul_le_mul_of_nonneg_left ih h1m_nn
      calc |δ (n + 1)| - ε_inf
          ≤ ((1 - γ) * |δ n| + η_max + γ * r_lm) - ((1 - γ) * ε_inf + η_max + γ * r_lm) := by
            linarith [hstep, hfix]
        _ = (1 - γ) * (|δ n| - ε_inf) := by ring
        _ ≤ (1 - γ) * ((1 - γ) ^ n * (|δ 0| - ε_inf)) := hmul
        _ = (1 - γ) ^ (n + 1) * (|δ 0| - ε_inf) := by rw [pow_succ']; ring
  linarith [hshift k]

/-- **THEOREM 2 (SLAM LOOP-CLOSURE CONTRACTION & ETERNAL DOORWAY PERSISTENCE).**
Rooted in `SpatialConductanceNavigation` (`screenedLaplacian`, `bondFlux`), `Coupling`, and
Wave 14-C Theorem 1 (`DriftRobustNavigationAndSwitching.slam_drift_doorway_aperture_threshold`):
1. **(a) Sharp two-sided open-loop pinching thresholds (two-pass & single-pass rigid-offset):**
   Under `openLoopDrift b_drift T = T * b_drift` (`0 < b_drift`) on a zero-drift passable doorway
   (`0 ≤ r_cut`, `0 < w₀ := effectiveDoorwayWidth a b_door 0 r_cut`):
   - Two-pass opposite-sign drift `(δ_T, -δ_T)` crosses `w₀ / 2` iff `T_two := Nat.ceil (w₀ / (2 * b_drift)) ≤ T`:
     strictly below `T_two`, `0 < w_eff(δ_T)` and for every `1 ≤ N, x₀, 0 < h ≤ w_eff(δ_T)/2, 0 < g₀, 0 < D, κ > 0, S ≥ 0, 0 < S(inl 0)`,
     there exists `k_off` with `0 < ψ*(Sum.inl 1)` (and positive fitting-cell flux whenever `S (Sum.inl 1) = 0`);
     at/above `T_two`, universal blackout `g ≡ 0, ψ*(Sum.inl 1) = 0`, zero flux holds for EVERY `h > 0, x₀, k_off`
     (when `0 ≤ D, κ > 0, S (Sum.inl 1) = 0`);
   - Single-pass rigid-offset drift `(δ_T, δ_T)` crosses `doorwayWidth a b_door - r_cut ≤ max |δ_T| r_cut` iff
     `T_rigid := Nat.ceil ((doorwayWidth a b_door - r_cut) / b_drift) ≤ T`: strictly below `T_rigid`,
     `0 < rigidDriftedWidth a b_door r_cut δ_T` and for every `1 ≤ N, x₀, 0 < h ≤ rigidDriftedWidth ... / 2, 0 < g₀, 0 < D, κ > 0, S ≥ 0, 0 < S(inl 0)`,
     there exists `k_off` with `0 < ψ*(Sum.inl 1)` (and positive fitting-cell flux whenever `S (Sum.inl 1) = 0`);
     at/above `T_rigid`, identical universal blackout holds for EVERY `h > 0, x₀, k_off` with no sign reversal;
2. **(b) Per-step landmark loop-closure contraction & invariant trapping ball:**
   For `0 < γ ≤ 1`, `0 ≤ η_max`, `0 ≤ r_lm`, `ε_inf := trappingRadius γ η_max r_lm = η_max / γ + r_lm`
   is the exact contraction fixed point, realized by `linearLoopClosureStep`, yielding sharp geometric
   contraction `|δ k| ≤ (1 - γ)^k * |δ 0| + (1 - (1 - γ)^k) * ε_inf ≤ (1 - γ)^k * |δ 0| + ε_inf`,
   monotone ball invariance (`ε_inf ≤ ε_bar → |δ 0| ≤ ε_bar → ∀ k, |δ k| ≤ ε_bar`), finite-time entry
   into every strictly larger ball `ε_target > ε_inf`, and exact attainment converging to `ε_inf`;
3. **(c) Eternal phase-universal doorway transmission & finite-time recovery:**
   Whenever `ε_inf < (doorwayWidth a b_door - 2 * r_cut) / 2` and `0 < g₀, 0 < D, ∀ u, 0 < κ u, ∀ u, 0 ≤ S u, 0 < S (Sum.inl 0)`,
   feeding `ε_inf` into Wave 14-C Theorem 1 certifies (c1) eternal transmission (`0 < ψ*(Sum.inl 1)` for ALL `k : ℕ`,
   and positive fitting-cell goalward flux for ALL `k : ℕ` whenever `S (Sum.inl 1) = 0`, with a `k`-independent
   window shift `k_off` existing for every grid phase `x₀` whenever `1 ≤ N` and `0 < h ≤ effectiveDoorwayWidth a b_door ε_inf r_cut / 2`)
   when initialized inside `ε_inf`, and (c2) finite-time permanent recovery (`∃ K_rec k_off, ∀ k ≥ K_rec, ...`) from
   ARBITRARY initial drift whenever `0 < h < effectiveDoorwayWidth a b_door ε_inf r_cut / 2` and `1 ≤ N`. -/
theorem slam_loop_closure_contraction_and_doorway_persistence :
    -- (a) Sharp two-sided open-loop pinching thresholds (two-pass & rigid single-offset)
    (∀ (a b_door r_cut b_drift : ℝ),
        0 ≤ r_cut → 0 < b_drift → 0 < effectiveDoorwayWidth a b_door 0 r_cut →
        let w₀ := effectiveDoorwayWidth a b_door 0 r_cut
        let T_two := Nat.ceil (w₀ / (2 * b_drift))
        let T_rigid := Nat.ceil ((doorwayWidth a b_door - r_cut) / b_drift)
        openLoopDrift b_drift 0 = 0 ∧
        (∀ T : ℕ, openLoopDrift b_drift (T + 1) = openLoopDrift b_drift T + b_drift) ∧
        1 ≤ T_two ∧ T_two ≤ T_rigid ∧
        (∀ T : ℕ, w₀ / 2 ≤ openLoopDrift b_drift T ↔ T_two ≤ T) ∧
        -- Below T_two: positive two-pass aperture & phase-universal transmission
        (∀ T : ℕ, T < T_two →
          let ε_T := openLoopDrift b_drift T
          0 < effectiveDoorwayWidth a b_door ε_T r_cut ∧
          (∀ (N : ℕ), 1 ≤ N → ∀ (x₀ h : ℝ) (g₀ : NNReal) (D : ℝ)
              (κ S : (Fin 2 ⊕ Fin N) → ℝ),
              0 < h → h ≤ effectiveDoorwayWidth a b_door ε_T r_cut / 2 →
              0 < (g₀ : ℝ) → 0 < D → (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) → 0 < S (Sum.inl 0) →
              ∃ k_off : ℤ,
                let g := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling N
                  (driftedLeft a r_cut ε_T) (driftedRight b_door r_cut (-ε_T)) x₀ h k_off g₀
                (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
                (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
                  0 < ψ_star (Sum.inl 1) ∧
                  (S (Sum.inl 1) = 0 →
                    ∃ c : Fin N,
                      FiberBundleCurvatureAndScaling.cellFitsDoorway
                        (driftedLeft a r_cut ε_T) (driftedRight b_door r_cut (-ε_T))
                        x₀ h (k_off + (c : ℤ)) ∧
                      0 < bondFlux g ψ_star (Sum.inl 1) (Sum.inr c))))) ∧
        -- At/above T_two: universal two-pass blackout for every h > 0
        (∀ T : ℕ, T_two ≤ T →
          let ε_T := openLoopDrift b_drift T
          0 ≤ ε_T ∧
          (∀ y : ℝ, a ≤ y → y ≤ b_door →
            (∃ δ_L : ℝ, |δ_L| ≤ ε_T ∧ |y - (a + δ_L)| ≤ r_cut) ∨
            (∃ δ_R : ℝ, |δ_R| ≤ ε_T ∧ |y - (b_door + δ_R)| ≤ r_cut)) ∧
          (∀ (N : ℕ) (x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
              (κ S : (Fin 2 ⊕ Fin N) → ℝ),
              0 < h → 0 ≤ D → (∀ u, 0 < κ u) → S (Sum.inl 1) = 0 →
              let g := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling N
                (driftedLeft a r_cut ε_T) (driftedRight b_door r_cut (-ε_T)) x₀ h k_off g₀
              (∀ u v, g u v = 0) ∧
              (∃! ψ_star, screenedLaplacian g D κ ψ_star = S) ∧
              (∀ ψ_star, screenedLaplacian g D κ ψ_star = S →
                ψ_star (Sum.inl 1) = 0 ∧
                ψ_star (Sum.inl 0) = S (Sum.inl 0) / κ (Sum.inl 0) ∧
                ∀ u v, bondFlux g ψ_star u v = 0))) ∧
        (∀ T : ℕ, doorwayWidth a b_door - r_cut ≤ max |openLoopDrift b_drift T| r_cut ↔
          T_rigid ≤ T) ∧
        -- Below T_rigid: positive rigid-offset aperture & phase-universal transmission
        (∀ T : ℕ, T < T_rigid →
          let d_T := openLoopDrift b_drift T
          0 < rigidDriftedWidth a b_door r_cut d_T ∧
          (∀ (N : ℕ), 1 ≤ N → ∀ (x₀ h : ℝ) (g₀ : NNReal) (D : ℝ)
              (κ S : (Fin 2 ⊕ Fin N) → ℝ),
              0 < h → h ≤ rigidDriftedWidth a b_door r_cut d_T / 2 →
              0 < (g₀ : ℝ) → 0 < D → (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) → 0 < S (Sum.inl 0) →
              ∃ k_off : ℤ,
                let g_rig := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling N
                  (driftedLeft a r_cut d_T) (driftedRight b_door r_cut d_T) x₀ h k_off g₀
                (∃! ψ_star, screenedLaplacian g_rig D κ ψ_star = S) ∧
                (∀ ψ_star, screenedLaplacian g_rig D κ ψ_star = S →
                  0 < ψ_star (Sum.inl 1) ∧
                  (S (Sum.inl 1) = 0 →
                    ∃ c : Fin N,
                      FiberBundleCurvatureAndScaling.cellFitsDoorway
                        (driftedLeft a r_cut d_T) (driftedRight b_door r_cut d_T)
                        x₀ h (k_off + (c : ℤ)) ∧
                      0 < bondFlux g_rig ψ_star (Sum.inl 1) (Sum.inr c))))) ∧
        -- At/above T_rigid: universal rigid-offset blackout for every h > 0
        (∀ T : ℕ, T_rigid ≤ T →
          let d_T := openLoopDrift b_drift T
          ∀ (N : ℕ) (x₀ h : ℝ) (k_off : ℤ) (g₀ : NNReal) (D : ℝ)
            (κ S : (Fin 2 ⊕ Fin N) → ℝ),
            0 < h → 0 ≤ D → (∀ u, 0 < κ u) → S (Sum.inl 1) = 0 →
            let g_rig := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling N
              (driftedLeft a r_cut d_T) (driftedRight b_door r_cut d_T) x₀ h k_off g₀
            (∀ u v, g_rig u v = 0) ∧
            (∃! ψ_star, screenedLaplacian g_rig D κ ψ_star = S) ∧
            (∀ ψ_star, screenedLaplacian g_rig D κ ψ_star = S →
              ψ_star (Sum.inl 1) = 0 ∧
              ψ_star (Sum.inl 0) = S (Sum.inl 0) / κ (Sum.inl 0) ∧
              ∀ u v, bondFlux g_rig ψ_star u v = 0))) ∧
    -- (b) Per-step landmark loop-closure contraction & invariant trapping ball
    (∀ (γ η_max r_lm : ℝ), 0 < γ → γ ≤ 1 → 0 ≤ η_max → 0 ≤ r_lm →
        let ε_inf := trappingRadius γ η_max r_lm
        0 ≤ ε_inf ∧
        (1 - γ) * ε_inf + η_max + γ * r_lm = ε_inf ∧
        (∀ (δ η_seq δ_lm : ℕ → ℝ),
          (∀ k : ℕ, δ (k + 1) = linearLoopClosureStep γ (δ k) (η_seq k) (δ_lm k)) →
          (∀ k : ℕ, |η_seq k| ≤ η_max) →
          (∀ k : ℕ, |δ_lm k| ≤ r_lm) →
          ObeysLoopClosureBound γ η_max r_lm δ) ∧
        (∀ (δ : ℕ → ℝ), ObeysLoopClosureBound γ η_max r_lm δ →
          (∀ k : ℕ, |δ k| ≤ (1 - γ) ^ k * |δ 0| + (1 - (1 - γ) ^ k) * ε_inf) ∧
          (∀ k : ℕ, |δ k| ≤ (1 - γ) ^ k * |δ 0| + ε_inf) ∧
          (∀ ε_bar : ℝ, ε_inf ≤ ε_bar → |δ 0| ≤ ε_bar → ∀ k : ℕ, |δ k| ≤ ε_bar) ∧
          (|δ 0| ≤ ε_inf → ∀ k : ℕ, |δ k| ≤ ε_inf) ∧
          (∀ ε_target : ℝ, ε_inf < ε_target →
            ∃ K_enter : ℕ, ∀ k : ℕ, K_enter ≤ k → |δ k| ≤ ε_target)) ∧
        (∀ δ₀ : ℝ, 0 ≤ δ₀ →
          let δ_ex : ℕ → ℝ := fun k => (1 - γ) ^ k * δ₀ + (1 - (1 - γ) ^ k) * ε_inf
          δ_ex 0 = δ₀ ∧
          (∀ k : ℕ, 0 ≤ δ_ex k) ∧
          (∀ k : ℕ, δ_ex (k + 1) = (1 - γ) * δ_ex k + η_max + γ * r_lm) ∧
          ObeysLoopClosureBound γ η_max r_lm δ_ex ∧
          Filter.Tendsto δ_ex Filter.atTop (nhds ε_inf))) ∧
    -- (c) Eternal phase-universal doorway transmission & finite-time recovery
    (∀ (a b_door r_cut γ η_max r_lm : ℝ),
        0 ≤ r_cut → 0 < γ → γ ≤ 1 → 0 ≤ η_max → 0 ≤ r_lm →
        let ε_inf := trappingRadius γ η_max r_lm
        ε_inf < (doorwayWidth a b_door - 2 * r_cut) / 2 →
        0 < effectiveDoorwayWidth a b_door ε_inf r_cut ∧
        -- (c1) Eternal transmission from k = 0 inside the invariant trapping ball
        (∀ (N : ℕ) (x₀ h : ℝ) (g₀ : NNReal) (D : ℝ) (κ S : (Fin 2 ⊕ Fin N) → ℝ)
            (δ_L δ_R : ℕ → ℝ),
            0 < h → h ≤ effectiveDoorwayWidth a b_door ε_inf r_cut / 2 →
            0 < (g₀ : ℝ) → 0 < D → (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) → 0 < S (Sum.inl 0) →
            ObeysLoopClosureBound γ η_max r_lm δ_L →
            ObeysLoopClosureBound γ η_max r_lm δ_R →
            |δ_L 0| ≤ ε_inf → |δ_R 0| ≤ ε_inf →
            (∀ k_off : ℤ,
              (∃ c : Fin N, FiberBundleCurvatureAndScaling.cellFitsDoorway
                (a + r_cut + ε_inf) (b_door - r_cut - ε_inf) x₀ h (k_off + (c : ℤ))) →
              ∀ k : ℕ,
                let g_k := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling N
                  (driftedLeft a r_cut (δ_L k)) (driftedRight b_door r_cut (δ_R k)) x₀ h k_off g₀
                (∃! ψ_star, screenedLaplacian g_k D κ ψ_star = S) ∧
                (∀ ψ_star, screenedLaplacian g_k D κ ψ_star = S →
                  0 < ψ_star (Sum.inl 1) ∧
                  (S (Sum.inl 1) = 0 →
                    ∃ c : Fin N,
                      FiberBundleCurvatureAndScaling.cellFitsDoorway
                        (driftedLeft a r_cut (δ_L k)) (driftedRight b_door r_cut (δ_R k))
                        x₀ h (k_off + (c : ℤ)) ∧
                      0 < bondFlux g_k ψ_star (Sum.inl 1) (Sum.inr c)))) ∧
            (1 ≤ N →
              ∃ k_off : ℤ,
                (∃ c : Fin N, FiberBundleCurvatureAndScaling.cellFitsDoorway
                  (a + r_cut + ε_inf) (b_door - r_cut - ε_inf) x₀ h (k_off + (c : ℤ))) ∧
                ∀ k : ℕ,
                  let g_k := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling N
                    (driftedLeft a r_cut (δ_L k)) (driftedRight b_door r_cut (δ_R k)) x₀ h k_off g₀
                  (∃! ψ_star, screenedLaplacian g_k D κ ψ_star = S) ∧
                  (∀ ψ_star, screenedLaplacian g_k D κ ψ_star = S →
                    0 < ψ_star (Sum.inl 1) ∧
                    (S (Sum.inl 1) = 0 →
                      ∃ c : Fin N,
                        FiberBundleCurvatureAndScaling.cellFitsDoorway
                          (driftedLeft a r_cut (δ_L k)) (driftedRight b_door r_cut (δ_R k))
                          x₀ h (k_off + (c : ℤ)) ∧
                        0 < bondFlux g_k ψ_star (Sum.inl 1) (Sum.inr c))))) ∧
        -- (c2) Finite-time permanent doorway recovery from ARBITRARY initial drift
        (∀ (N : ℕ), 1 ≤ N → ∀ (x₀ h : ℝ) (g₀ : NNReal) (D : ℝ) (κ S : (Fin 2 ⊕ Fin N) → ℝ)
            (δ_L δ_R : ℕ → ℝ),
            0 < h → h < effectiveDoorwayWidth a b_door ε_inf r_cut / 2 →
            0 < (g₀ : ℝ) → 0 < D → (∀ u, 0 < κ u) → (∀ u, 0 ≤ S u) → 0 < S (Sum.inl 0) →
            ObeysLoopClosureBound γ η_max r_lm δ_L →
            ObeysLoopClosureBound γ η_max r_lm δ_R →
            ∃ (K_rec : ℕ) (k_off : ℤ), ∀ k : ℕ, K_rec ≤ k →
              let g_k := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling N
                (driftedLeft a r_cut (δ_L k)) (driftedRight b_door r_cut (δ_R k)) x₀ h k_off g₀
              (∃! ψ_star, screenedLaplacian g_k D κ ψ_star = S) ∧
              (∀ ψ_star, screenedLaplacian g_k D κ ψ_star = S →
                0 < ψ_star (Sum.inl 1) ∧
                (S (Sum.inl 1) = 0 →
                  ∃ c : Fin N,
                    FiberBundleCurvatureAndScaling.cellFitsDoorway
                      (driftedLeft a r_cut (δ_L k)) (driftedRight b_door r_cut (δ_R k))
                      x₀ h (k_off + (c : ℤ)) ∧
                    0 < bondFlux g_k ψ_star (Sum.inl 1) (Sum.inr c))))) := by
  obtain ⟨_, ⟨_, h14_open, h14_koff, _⟩, h14_twopass, h14_rigid⟩ :=
    slam_drift_doorway_aperture_threshold
  refine ⟨?_, ?_, ?_⟩
  · -- (a) Open-loop finite-horizon pinching inevitability
    intro a b_door r_cut b_drift hr hb hw0
    dsimp only
    set w₀ := effectiveDoorwayWidth a b_door 0 r_cut
    set T_two := Nat.ceil (w₀ / (2 * b_drift))
    set T_rigid := Nat.ceil ((doorwayWidth a b_door - r_cut) / b_drift)
    have hw0_eq : w₀ = doorwayWidth a b_door - 2 * r_cut := by
      dsimp only [w₀, effectiveDoorwayWidth]; ring
    have hT_two_pos : 1 ≤ T_two := by
      have hpos : 0 < w₀ / (2 * b_drift) := div_pos hw0 (by linarith)
      exact Nat.one_le_iff_ne_zero.mpr (Nat.ceil_pos.mpr hpos).ne'
    have hT_le : T_two ≤ T_rigid := by
      refine Nat.ceil_mono ?_
      rw [div_le_div_iff₀ (by linarith : 0 < 2 * b_drift) hb]
      nlinarith [hw0_eq]
    have htwo_iff : ∀ T : ℕ, w₀ / 2 ≤ openLoopDrift b_drift T ↔ T_two ≤ T := by
      intro T
      dsimp only [T_two, openLoopDrift]
      rw [Nat.ceil_le, div_le_iff₀ (by linarith : 0 < 2 * b_drift)]
      constructor <;> intro h <;> linarith
    have hrig_iff : ∀ T : ℕ,
        doorwayWidth a b_door - r_cut ≤ max |openLoopDrift b_drift T| r_cut ↔ T_rigid ≤ T := by
      intro T
      dsimp only [T_rigid, openLoopDrift]
      have hnn : 0 ≤ (T : ℝ) * b_drift := mul_nonneg (Nat.cast_nonneg T) (le_of_lt hb)
      rw [abs_of_nonneg hnn, le_max_iff, Nat.ceil_le, div_le_iff₀ hb]
      have hr_lt : r_cut < doorwayWidth a b_door - r_cut := by linarith [hw0_eq]
      constructor
      · rintro (h1 | h2)
        · exact h1
        · linarith
      · intro h1; exact Or.inl h1
    refine ⟨by simp [openLoopDrift],
      fun T => by unfold openLoopDrift; push_cast; ring,
      hT_two_pos, hT_le, htwo_iff, fun T hTlt => ?_, fun T hT => ?_,
      hrig_iff, fun T hTlt => ?_, fun T hT => ?_⟩
    · -- Below T_two: positive two-pass aperture & transmission via Wave 14-C
      set ε_T := openLoopDrift b_drift T
      have hε_nn : 0 ≤ ε_T := mul_nonneg (Nat.cast_nonneg T) (le_of_lt hb)
      have hε_lt : ε_T < w₀ / 2 := by
        by_contra hge
        push Not at hge
        have := (htwo_iff T).mp hge
        omega
      have hweff_pos : 0 < effectiveDoorwayWidth a b_door ε_T r_cut := by
        unfold effectiveDoorwayWidth
        linarith [hw0_eq]
      refine ⟨hweff_pos, fun N hN x₀ h g₀ D κ S hh hh_le hg₀ hD hκ hS hS0 => ?_⟩
      obtain ⟨k_off, c, hc⟩ :=
        h14_koff N hN a b_door ε_T r_cut x₀ h hε_nn hr hh hh_le
      refine ⟨k_off, ?_⟩
      exact h14_open N a b_door ε_T r_cut x₀ h k_off g₀ D κ S
        hε_nn hr hh ⟨c, hc⟩ hg₀ hD hκ hS hS0 ε_T (-ε_T)
        (by rw [abs_of_nonneg hε_nn]) (by rw [abs_neg, abs_of_nonneg hε_nn])
    · -- At/above T_two: universal two-pass blackout
      have hε_nn : 0 ≤ openLoopDrift b_drift T :=
        mul_nonneg (Nat.cast_nonneg T) (le_of_lt hb)
      have hcross : (doorwayWidth a b_door - 2 * r_cut) / 2 ≤ openLoopDrift b_drift T := by
        rw [← hw0_eq]; exact (htwo_iff T).mpr hT
      obtain ⟨_, hpinch⟩ := h14_twopass a b_door (openLoopDrift b_drift T) r_cut hε_nn hr
      obtain ⟨hcov, _, _, _, hpde⟩ := hpinch hcross
      exact ⟨hε_nn, hcov, hpde⟩
    · -- Below T_rigid: positive rigid-offset aperture & transmission via Wave 14-C at (L, R, 0, 0)
      set d_T := openLoopDrift b_drift T
      have hlt_max : max |d_T| r_cut < doorwayWidth a b_door - r_cut := by
        by_contra hge
        push Not at hge
        have := (hrig_iff T).mp hge
        omega
      have hwrig_pos : 0 < rigidDriftedWidth a b_door r_cut d_T := by
        unfold rigidDriftedWidth; linarith
      set L := driftedLeft a r_cut d_T
      set R := driftedRight b_door r_cut d_T
      obtain ⟨hRL_eq, _, _, _⟩ := h14_rigid a b_door r_cut d_T hr
      have hweff_LR : effectiveDoorwayWidth L R 0 0 = rigidDriftedWidth a b_door r_cut d_T := by
        unfold effectiveDoorwayWidth doorwayWidth
        dsimp only [L, R]
        linarith [hRL_eq]
      have hweff_LR_pos : 0 < effectiveDoorwayWidth L R 0 0 := by rw [hweff_LR]; exact hwrig_pos
      refine ⟨hwrig_pos, fun N hN x₀ h g₀ D κ S hh hh_le hg₀ hD hκ hS hS0 => ?_⟩
      obtain ⟨k_off, c, hc⟩ :=
        h14_koff N hN L R 0 0 x₀ h le_rfl le_rfl hh (by rwa [hweff_LR])
      refine ⟨k_off, ?_⟩
      have hopen := h14_open N L R 0 0 x₀ h k_off g₀ D κ S
        le_rfl le_rfl hh ⟨c, hc⟩ hg₀ hD hκ hS hS0 0 0
        (by simp) (by simp)
      have hL0 : driftedLeft L 0 0 = L := by unfold driftedLeft; simp
      have hR0 : driftedRight R 0 0 = R := by unfold driftedRight; simp
      simpa [hL0, hR0, L, R] using hopen
    · -- At/above T_rigid: universal rigid-offset blackout
      have hcross : doorwayWidth a b_door - r_cut ≤ max |openLoopDrift b_drift T| r_cut :=
        (hrig_iff T).mpr hT
      obtain ⟨_, _, _, hpinch⟩ := h14_rigid a b_door r_cut (openLoopDrift b_drift T) hr
      exact (hpinch hcross).2
  · -- (b) Per-step landmark loop-closure contraction & invariant trapping ball
    intro γ η_max r_lm hγ0 hγ1 hη hr
    dsimp only
    set ε_inf := trappingRadius γ η_max r_lm
    have hε_nn : 0 ≤ ε_inf := add_nonneg (div_nonneg hη (le_of_lt hγ0)) hr
    have hfix : (1 - γ) * ε_inf + η_max + γ * r_lm = ε_inf := by
      dsimp only [ε_inf, trappingRadius]; field_simp [hγ0.ne']; ring
    have h1m_nn : 0 ≤ 1 - γ := by linarith
    have h1m_lt1 : 1 - γ < 1 := by linarith
    have hpow_lim : Filter.Tendsto (fun k : ℕ => (1 - γ) ^ k) Filter.atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one h1m_nn h1m_lt1
    refine ⟨hε_nn, hfix, ?_, ?_, ?_⟩
    · -- Linear landmark fusion obeys loop-closure bound
      intro δ η_seq δ_lm hstep hη_bd hlm_bd k
      rw [hstep k]
      unfold linearLoopClosureStep
      calc |(1 - γ) * δ k + η_seq k + γ * δ_lm k|
          ≤ |(1 - γ) * δ k + η_seq k| + |γ * δ_lm k| := abs_add_le _ _
        _ ≤ |(1 - γ) * δ k| + |η_seq k| + |γ * δ_lm k| := by linarith [abs_add_le ((1 - γ) * δ k) (η_seq k)]
        _ = (1 - γ) * |δ k| + |η_seq k| + γ * |δ_lm k| := by
            rw [abs_mul, abs_of_nonneg h1m_nn, abs_mul, abs_of_pos hγ0]
        _ ≤ (1 - γ) * |δ k| + η_max + γ * r_lm := by
            nlinarith [hη_bd k, hlm_bd k]
    · -- Contraction, invariance & finite-time entry
      intro δ hrec
      have hsharp : ∀ k : ℕ, |δ k| ≤ (1 - γ) ^ k * |δ 0| + (1 - (1 - γ) ^ k) * ε_inf :=
        fun k => loopClosure_sharp_contraction hγ0 hγ1 hrec k
      have hclosed : ∀ k : ℕ, |δ k| ≤ (1 - γ) ^ k * |δ 0| + ε_inf := by
        intro k
        have hpow_nn : 0 ≤ (1 - γ) ^ k := pow_nonneg h1m_nn k
        nlinarith [hsharp k]
      have hinv_bar : ∀ ε_bar : ℝ, ε_inf ≤ ε_bar → |δ 0| ≤ ε_bar → ∀ k : ℕ, |δ k| ≤ ε_bar := by
        intro ε_bar hle h0 k
        have hpow_nn : 0 ≤ (1 - γ) ^ k := pow_nonneg h1m_nn k
        have hpow_le1 : (1 - γ) ^ k ≤ 1 := pow_le_one₀ h1m_nn (le_of_lt h1m_lt1)
        have h1m_pow_nn : 0 ≤ 1 - (1 - γ) ^ k := by linarith
        nlinarith [hsharp k]
      have htrapping : ∀ ε_target : ℝ, ε_inf < ε_target →
          ∃ K_enter : ℕ, ∀ k : ℕ, K_enter ≤ k → |δ k| ≤ ε_target := by
        intro ε_target hgt
        have hlim_rhs : Filter.Tendsto (fun k : ℕ => (1 - γ) ^ k * |δ 0| + ε_inf)
            Filter.atTop (nhds ε_inf) := by
          simpa using (hpow_lim.mul_const |δ 0|).add tendsto_const_nhds
        have hev := hlim_rhs.eventually (gt_mem_nhds hgt)
        rw [Filter.eventually_atTop] at hev
        obtain ⟨K, hK⟩ := hev
        exact ⟨K, fun k hk => le_trans (hclosed k) (le_of_lt (hK k hk))⟩
      exact ⟨hsharp, hclosed, hinv_bar, hinv_bar ε_inf le_rfl, htrapping⟩
    · -- Exact attainment & convergence to ε_inf
      intro δ₀ hδ₀
      set δ_ex : ℕ → ℝ := fun k => (1 - γ) ^ k * δ₀ + (1 - (1 - γ) ^ k) * ε_inf
      have hnn : ∀ k : ℕ, 0 ≤ δ_ex k := by
        intro k
        have hpow_nn : 0 ≤ (1 - γ) ^ k := pow_nonneg h1m_nn k
        have hpow_le1 : (1 - γ) ^ k ≤ 1 := pow_le_one₀ h1m_nn (le_of_lt h1m_lt1)
        exact add_nonneg (mul_nonneg hpow_nn hδ₀) (mul_nonneg (by linarith) hε_nn)
      have hstep_eq : ∀ k : ℕ, δ_ex (k + 1) = (1 - γ) * δ_ex k + η_max + γ * r_lm := by
        intro k
        dsimp only [δ_ex]
        rw [pow_succ']
        have hγ_eq : η_max + γ * r_lm = γ * ε_inf := by linarith [hfix]
        rw [add_assoc, hγ_eq]
        ring
      have hobey : ObeysLoopClosureBound γ η_max r_lm δ_ex := by
        intro k
        rw [abs_of_nonneg (hnn (k + 1)), abs_of_nonneg (hnn k), hstep_eq k]
      have hlim : Filter.Tendsto δ_ex Filter.atTop (nhds ε_inf) := by
        have hrew : δ_ex = fun k => (1 - γ) ^ k * (δ₀ - ε_inf) + ε_inf := by
          funext k; dsimp only [δ_ex]; ring
        rw [hrew]
        simpa using (hpow_lim.mul_const (δ₀ - ε_inf)).add tendsto_const_nhds
      exact ⟨by simp, hnn, hstep_eq, hobey, hlim⟩
  · -- (c) Eternal phase-universal doorway transmission & finite-time recovery
    intro a b_door r_cut γ η_max r_lm hr hγ0 hγ1 hη hrlm ε_inf hsub
    have hε_nn : 0 ≤ ε_inf := add_nonneg (div_nonneg hη (le_of_lt hγ0)) hrlm
    have hweff_pos : 0 < effectiveDoorwayWidth a b_door ε_inf r_cut := by
      unfold effectiveDoorwayWidth; linarith
    refine ⟨hweff_pos, ?_, ?_⟩
    · -- (c1) Eternal from k = 0 inside invariant trapping ball
      intro N x₀ h g₀ D κ S δ_L δ_R hh hh_le hg0 hD hκ hS hS0 hrecL hrecR h0L h0R
      have h1m_nn : 0 ≤ 1 - γ := by linarith
      have h1m_le1 : 1 - γ ≤ 1 := by linarith
      have hbound_all : ∀ (δ : ℕ → ℝ), ObeysLoopClosureBound γ η_max r_lm δ →
          |δ 0| ≤ ε_inf → ∀ k : ℕ, |δ k| ≤ ε_inf := by
        intro δ hrec h0 k
        have hpow_nn : 0 ≤ (1 - γ) ^ k := pow_nonneg h1m_nn k
        have hpow_le1 : (1 - γ) ^ k ≤ 1 := pow_le_one₀ h1m_nn h1m_le1
        nlinarith [loopClosure_sharp_contraction hγ0 hγ1 hrec k]
      have hL_all := hbound_all δ_L hrecL h0L
      have hR_all := hbound_all δ_R hrecR h0R
      have hfor_koff : ∀ k_off : ℤ,
          (∃ c : Fin N, FiberBundleCurvatureAndScaling.cellFitsDoorway
            (a + r_cut + ε_inf) (b_door - r_cut - ε_inf) x₀ h (k_off + (c : ℤ))) →
          ∀ k : ℕ,
            let g_k := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling N
              (driftedLeft a r_cut (δ_L k)) (driftedRight b_door r_cut (δ_R k)) x₀ h k_off g₀
            (∃! ψ_star, screenedLaplacian g_k D κ ψ_star = S) ∧
            (∀ ψ_star, screenedLaplacian g_k D κ ψ_star = S →
              0 < ψ_star (Sum.inl 1) ∧
              (S (Sum.inl 1) = 0 →
                ∃ c : Fin N,
                  FiberBundleCurvatureAndScaling.cellFitsDoorway
                    (driftedLeft a r_cut (δ_L k)) (driftedRight b_door r_cut (δ_R k))
                    x₀ h (k_off + (c : ℤ)) ∧
                  0 < bondFlux g_k ψ_star (Sum.inl 1) (Sum.inr c))) := by
        intro k_off hfit k
        exact h14_open N a b_door ε_inf r_cut x₀ h k_off g₀ D κ S
          hε_nn hr hh hfit hg0 hD hκ hS hS0 (δ_L k) (δ_R k) (hL_all k) (hR_all k)
      refine ⟨hfor_koff, fun hN => ?_⟩
      obtain ⟨k_off, c, hc⟩ := h14_koff N hN a b_door ε_inf r_cut x₀ h hε_nn hr hh hh_le
      exact ⟨k_off, ⟨c, hc⟩, hfor_koff k_off ⟨c, hc⟩⟩
    · -- (c2) Finite-time permanent recovery from arbitrary initial drift
      intro N hN x₀ h g₀ D κ S δ_L δ_R hh hh_lt hg0 hD hκ hS hS0 hrecL hrecR
      set slack : ℝ := (effectiveDoorwayWidth a b_door ε_inf r_cut / 2 - h) / 2
      have hslack_pos : 0 < slack := by dsimp only [slack]; linarith
      set ε_target : ℝ := ε_inf + slack
      have hεt_gt : ε_inf < ε_target := by dsimp only [ε_target]; linarith
      have hεt_nn : 0 ≤ ε_target := by linarith
      have hh_le_t : h ≤ effectiveDoorwayWidth a b_door ε_target r_cut / 2 := by
        dsimp only [ε_target, slack]
        unfold effectiveDoorwayWidth at hh_lt ⊢
        linarith
      have h1m_nn : 0 ≤ 1 - γ := by linarith
      have h1m_lt1 : 1 - γ < 1 := by linarith
      have hpow_lim : Filter.Tendsto (fun k : ℕ => (1 - γ) ^ k) Filter.atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one h1m_nn h1m_lt1
      have hentry : ∀ (δ : ℕ → ℝ), ObeysLoopClosureBound γ η_max r_lm δ →
          ∃ K : ℕ, ∀ k : ℕ, K ≤ k → |δ k| ≤ ε_target := by
        intro δ hrec
        have hlim : Filter.Tendsto (fun k : ℕ => (1 - γ) ^ k * |δ 0| + ε_inf)
            Filter.atTop (nhds ε_inf) := by
          simpa using (hpow_lim.mul_const |δ 0|).add tendsto_const_nhds
        obtain ⟨K, hK⟩ := Filter.eventually_atTop.mp (hlim.eventually (gt_mem_nhds hεt_gt))
        refine ⟨K, fun k hk => ?_⟩
        have hpow_nn : 0 ≤ (1 - γ) ^ k := pow_nonneg h1m_nn k
        have hsharp := loopClosure_sharp_contraction hγ0 hγ1 hrec k
        have hle : |δ k| ≤ (1 - γ) ^ k * |δ 0| + ε_inf := by nlinarith
        exact le_trans hle (le_of_lt (hK k hk))
      obtain ⟨KL, hKL⟩ := hentry δ_L hrecL
      obtain ⟨KR, hKR⟩ := hentry δ_R hrecR
      obtain ⟨k_off, c, hc⟩ := h14_koff N hN a b_door ε_target r_cut x₀ h hεt_nn hr hh hh_le_t
      refine ⟨max KL KR, k_off, fun k hk => ?_⟩
      exact h14_open N a b_door ε_target r_cut x₀ h k_off g₀ D κ S
        hεt_nn hr hh ⟨c, hc⟩ hg0 hD hκ hS hS0 (δ_L k) (δ_R k)
        (hKL k (le_trans (le_max_left _ _) hk))
        (hKR k (le_trans (le_max_right _ _) hk))

end SlamLoopClosurePersistence

/-! ============================================================================
    SECTION 3 — MULTI-FLOOR CAUSAL PORTAL COHERENCE & COUPLING THRESHOLD
    ============================================================================ -/

section MultifloorCausalPortal

/-- Canonical 4-vertex two-floor causal quest conductance coupling on `Fin 4`
(`0 = start` on Floor 0, `1 = switch` on Floor 0, `2 = portal` on Floor 1, `3 = goal` on Floor 1):
chain `0 —g₀— 1 —g_p— 2 —g₁— 3`. -/
def twoFloorPortalCoupling (g₀ g₁ g_p : NNReal) : Coupling (Fin 4) :=
  ![![0, g₀, 0, 0],
    ![g₀, 0, g_p, 0],
    ![0, g_p, 0, g₁],
    ![0, 0, g₁, 0]]

/-- Floor-1 goal source field `![0, 0, 0, S_goal]` (zero source on Floor 0 and at the portal entry). -/
def twoFloorSource (S_goal : ℝ) : Fin 4 → ℝ :=
  ![0, 0, 0, S_goal]

/-- Exact single-floor Schur-complement load `L(c, κ) = κ * (2 c + κ) / (c + κ)` obtained by
eliminating the end vertex of a two-site screened floor of conductance `c` and uniform screening `κ`. -/
noncomputable def floorSchurLoad (c κ : ℝ) : ℝ :=
  κ * (2 * c + κ) / (c + κ)

/-- Exact denominator `D(c₀, c₁, c_p, κ) = c_p * ((2 c₀ + κ)(c₁ + κ) + (2 c₁ + κ)(c₀ + κ)) + κ (2 c₀ + κ)(2 c₁ + κ)`
of the coupled two-floor screened-Poisson equilibrium. -/
def portalDenom (c₀ c₁ c_p κ : ℝ) : ℝ :=
  c_p * ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ)) + κ * (2 * c₀ + κ) * (2 * c₁ + κ)

/-- Infinite-portal (`g_p → ∞`) saturation ceiling of the Floor-0 steering gradient `ψ*(1) - ψ*(0)`. -/
noncomputable def portalGradSat (c₀ c₁ κ S_goal : ℝ) : ℝ :=
  c₁ * S_goal / ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ))

/-- Half-saturation effective portal conductance `c_half = L₀ * L₁ / (L₀ + L₁)` of the Michaelis-Menten
Floor-0 gradient transmission law `Δψ₀(c_p) = Δψ₀_sat * (c_p / (c_p + c_half))`. -/
noncomputable def portalGradHalf (c₀ c₁ κ : ℝ) : ℝ :=
  κ * (2 * c₀ + κ) * (2 * c₁ + κ) / ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ))

/-- Sharp critical portal conductance `g_crit` above which the Floor-0 steering gradient
`ψ*(1) - ψ*(0)` strictly exceeds `σ_noise` (when `σ_noise < portalGradSat c₀ c₁ κ S_goal`). -/
noncomputable def portalCritConductance (D c₀ c₁ κ S_goal σ_noise : ℝ) : ℝ :=
  (σ_noise * (κ * (2 * c₀ + κ) * (2 * c₁ + κ))) /
    (D * (c₁ * S_goal - σ_noise * ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ))))

/-- Exact closed-form equilibrium potential on `Fin 4` solving
`screenedLaplacian (twoFloorPortalCoupling g₀ g₁ g_p) D (fun _ => κ) ψ = twoFloorSource S_goal`
with `c₀ = D * g₀`, `c₁ = D * g₁`, `c_p = D * g_p`. -/
noncomputable def twoFloorExactPotential (c₀ c₁ c_p κ S_goal : ℝ) : Fin 4 → ℝ :=
  let D_den := portalDenom c₀ c₁ c_p κ
  let ψ₂ := c₁ * (c_p * (c₀ + κ) + κ * (2 * c₀ + κ)) * S_goal / (κ * D_den)
  ![c₀ * c₁ * c_p * S_goal / (κ * D_den),
    (c₀ + κ) * c₁ * c_p * S_goal / (κ * D_den),
    ψ₂,
    (S_goal + c₁ * ψ₂) / (c₁ + κ)]

private lemma twoFloorPortalCoupling_symm (g₀ g₁ g_p : NNReal) (u v : Fin 4) :
    twoFloorPortalCoupling g₀ g₁ g_p u v = twoFloorPortalCoupling g₀ g₁ g_p v u := by
  fin_cases u <;> fin_cases v <;> rfl

private lemma portalDenom_pos {c₀ c₁ c_p κ : ℝ}
    (hc0 : 0 < c₀) (hc1 : 0 < c₁) (hcp : 0 ≤ c_p) (hκ : 0 < κ) :
    0 < portalDenom c₀ c₁ c_p κ := by
  unfold portalDenom
  have h1 : 0 ≤ c_p * ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ)) := by positivity
  have h2 : 0 < κ * (2 * c₀ + κ) * (2 * c₁ + κ) := by positivity
  linarith

private lemma twoFloorExactPotential_solves {D : ℝ} (g₀ g₁ g_p : NNReal)
    {κ S_goal : ℝ} (hc0 : 0 < D * (g₀ : ℝ)) (hc1 : 0 < D * (g₁ : ℝ))
    (hD : 0 < D) (hκ : 0 < κ) :
    screenedLaplacian (twoFloorPortalCoupling g₀ g₁ g_p) D (fun _ => κ)
      (twoFloorExactPotential (D * (g₀ : ℝ)) (D * (g₁ : ℝ)) (D * (g_p : ℝ)) κ S_goal)
      = twoFloorSource S_goal := by
  set c₀ := D * (g₀ : ℝ)
  set c₁ := D * (g₁ : ℝ)
  set c_p := D * (g_p : ℝ)
  have hcp_nn : 0 ≤ c_p := mul_nonneg (le_of_lt hD) (NNReal.coe_nonneg g_p)
  have hden_pos : 0 < portalDenom c₀ c₁ c_p κ := portalDenom_pos hc0 hc1 hcp_nn hκ
  have hden_ne : portalDenom c₀ c₁ c_p κ ≠ 0 := hden_pos.ne'
  have hc1k_ne : c₁ + κ ≠ 0 := (by linarith : 0 < c₁ + κ).ne'
  have hκ_ne : κ ≠ 0 := hκ.ne'
  funext u
  fin_cases u
  · -- u = 0 (start)
    change D * ∑ v : Fin 4, ((twoFloorPortalCoupling g₀ g₁ g_p 0 v : NNReal) : ℝ) *
        (twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 - twoFloorExactPotential c₀ c₁ c_p κ S_goal v) +
      κ * twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 = twoFloorSource S_goal 0
    simp [twoFloorPortalCoupling, twoFloorSource, twoFloorExactPotential, Fin.sum_univ_four]
    have hmul : D * ((g₀ : ℝ) * (c₀ * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ) -
        (c₀ + κ) * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ)))
        = c₀ * (c₀ * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ) -
        (c₀ + κ) * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ)) := by
      dsimp only [c₀]; ring
    rw [hmul]
    field_simp [hκ_ne, hden_ne]
    ring
  · -- u = 1 (switch)
    change D * ∑ v : Fin 4, ((twoFloorPortalCoupling g₀ g₁ g_p 1 v : NNReal) : ℝ) *
        (twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 - twoFloorExactPotential c₀ c₁ c_p κ S_goal v) +
      κ * twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 = twoFloorSource S_goal 1
    simp [twoFloorPortalCoupling, twoFloorSource, twoFloorExactPotential, Fin.sum_univ_four]
    have hmul : D * ((g₀ : ℝ) * ((c₀ + κ) * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ) -
          c₀ * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ)) +
        (g_p : ℝ) * ((c₀ + κ) * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ) -
          c₁ * (c_p * (c₀ + κ) + κ * (2 * c₀ + κ)) * S_goal / (κ * portalDenom c₀ c₁ c_p κ)))
        = c₀ * ((c₀ + κ) * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ) -
          c₀ * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ)) +
        c_p * ((c₀ + κ) * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ) -
          c₁ * (c_p * (c₀ + κ) + κ * (2 * c₀ + κ)) * S_goal / (κ * portalDenom c₀ c₁ c_p κ)) := by
      dsimp only [c₀, c_p]; ring
    rw [hmul]
    field_simp [hκ_ne, hden_ne]
    ring
  · -- u = 2 (portal)
    change D * ∑ v : Fin 4, ((twoFloorPortalCoupling g₀ g₁ g_p 2 v : NNReal) : ℝ) *
        (twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 - twoFloorExactPotential c₀ c₁ c_p κ S_goal v) +
      κ * twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 = twoFloorSource S_goal 2
    simp [twoFloorPortalCoupling, twoFloorSource, twoFloorExactPotential, Fin.sum_univ_four]
    set ψ₂ := c₁ * (c_p * (c₀ + κ) + κ * (2 * c₀ + κ)) * S_goal / (κ * portalDenom c₀ c₁ c_p κ)
    have hmul : D * ((g_p : ℝ) * (ψ₂ - (c₀ + κ) * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ)) +
        (g₁ : ℝ) * (ψ₂ - (S_goal + c₁ * ψ₂) / (c₁ + κ)))
        = c_p * (ψ₂ - (c₀ + κ) * c₁ * c_p * S_goal / (κ * portalDenom c₀ c₁ c_p κ)) +
        c₁ * (ψ₂ - (S_goal + c₁ * ψ₂) / (c₁ + κ)) := by
      dsimp only [c_p, c₁]; ring
    rw [hmul]
    dsimp only [ψ₂]
    field_simp [hκ_ne, hden_ne, hc1k_ne]
    unfold portalDenom
    ring
  · -- u = 3 (goal)
    change D * ∑ v : Fin 4, ((twoFloorPortalCoupling g₀ g₁ g_p 3 v : NNReal) : ℝ) *
        (twoFloorExactPotential c₀ c₁ c_p κ S_goal 3 - twoFloorExactPotential c₀ c₁ c_p κ S_goal v) +
      κ * twoFloorExactPotential c₀ c₁ c_p κ S_goal 3 = twoFloorSource S_goal 3
    simp [twoFloorPortalCoupling, twoFloorSource, twoFloorExactPotential, Fin.sum_univ_four]
    set ψ₂ := c₁ * (c_p * (c₀ + κ) + κ * (2 * c₀ + κ)) * S_goal / (κ * portalDenom c₀ c₁ c_p κ)
    have hmul : D * ((g₁ : ℝ) * ((S_goal + c₁ * ψ₂) / (c₁ + κ) - ψ₂))
        = c₁ * ((S_goal + c₁ * ψ₂) / (c₁ + κ) - ψ₂) := by
      dsimp only [c₁]; ring
    rw [hmul]
    field_simp [hc1k_ne]
    ring

private lemma twoFloorExactPotential_grad_eq {c₀ c₁ c_p κ S_goal : ℝ}
    (hc0 : 0 < c₀) (hc1 : 0 < c₁) (hcp : 0 ≤ c_p) (hκ : 0 < κ) :
    let ψ := twoFloorExactPotential c₀ c₁ c_p κ S_goal
    ψ 1 - ψ 0 = c₁ * c_p * S_goal / portalDenom c₀ c₁ c_p κ ∧
    ψ 1 - ψ 0 = portalGradSat c₀ c₁ κ S_goal * (c_p / (c_p + portalGradHalf c₀ c₁ κ)) := by
  dsimp only
  have hden_pos : 0 < portalDenom c₀ c₁ c_p κ := portalDenom_pos hc0 hc1 hcp hκ
  have hA_pos : 0 < (2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ) := by positivity
  have hhalf_pos : 0 < portalGradHalf c₀ c₁ κ := by
    unfold portalGradHalf; exact div_pos (by positivity) hA_pos
  have h1 : twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 -
      twoFloorExactPotential c₀ c₁ c_p κ S_goal 0
      = c₁ * c_p * S_goal / portalDenom c₀ c₁ c_p κ := by
    simp only [twoFloorExactPotential, Matrix.cons_val_zero, Matrix.cons_val_one]
    field_simp [hκ.ne', hden_pos.ne']
    ring
  refine ⟨h1, ?_⟩
  rw [h1]
  unfold portalGradSat portalGradHalf portalDenom
  unfold portalGradHalf at hhalf_pos
  have hsum_ne : c_p + κ * (2 * c₀ + κ) * (2 * c₁ + κ) /
      ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ)) ≠ 0 := by linarith [hhalf_pos]
  field_simp [hden_pos.ne', hA_pos.ne', hsum_ne]

/-- **THEOREM 3 (MULTI-FLOOR CAUSAL PORTAL COHERENCE & SHARP COUPLING THRESHOLD).**
Rooted in `SpatialConductanceNavigation` (`screenedLaplacian`, `bondFlux`,
`zero_flux_and_component_decoupling_across_cut`) on `twoFloorPortalCoupling : Coupling (Fin 4)`:
1. **(a) Uncoupled blindness (`g_p = 0`) directly via `zero_flux_and_component_decoupling_across_cut`:**
   For EVERY Floor-0-source-free source `S : Fin 4 → ℝ` (`S 0 = 0 ∧ S 1 = 0`) and EVERY equilibrium `ψ`
   of `screenedLaplacian g_no D (fun _ => κ) ψ = S`, `zero_flux_and_component_decoupling_across_cut` across
   `A = {0, 1}` forces `ψ 0 = 0`, `ψ 1 = 0`, `ψ 1 - ψ 0 = 0`, `bondFlux g_no ψ 0 1 = 0`, `bondFlux g_no ψ 1 2 = 0`,
   and additive energy splitting across `{0, 1}` and `{0, 1}ᶜ` (plus `bondFlux g_no Φ 1 2 = bondFlux g_no Φ 2 1 = 0`
   for every `Φ : Fin 4 → ℝ`). Specializing to `twoFloorSource S_goal` yields `ψ_no = twoFloorExactPotential c₀ c₁ 0 κ S_goal`
   with exact Floor-0 blindness while Floor 1 maintains `0 < ψ_no 2 < ψ_no 3 < S_goal / κ`;
2. **(b) Exact Schur-complement portal transmission, strict hierarchy, monotonicity & saturation:**
   solves the coupled screened-Poisson system in closed form via Floor-0/Floor-1 Schur loads
   `floorSchurLoad`, proves `ψ* 1 - ψ* 0 = portalGradSat * (c_p / (c_p + portalGradHalf))`, strict
   hierarchy `0 < ψ* 0 < ψ* 1 < ψ* 2 < ψ* 3 < S_goal / κ` and positive goalward bond fluxes whenever
   `0 < g_p`, strict increase in `g_p` with exact `g_p → ∞` saturation limits, and strict decrease
   in screening `κ > 0` with `portalGradSat → 0` as `κ → ∞`;
3. **(c) Sharp steering signal-to-noise threshold:** under any local Floor-0 additive perturbation `η` with
   `|η 1 - η 0| ≤ σ_noise` (`0 < σ_noise`), positive Floor-0 steering `ψ* 0 + η 0 < ψ* 1 + η 1`
   survives all perturbations iff `σ_noise < ψ* 1 - ψ* 0`, which holds **if and only if**
   `σ_noise < portalGradSat c₀ c₁ κ S_goal ∧ portalCritConductance D c₀ c₁ κ S_goal σ_noise < (g_p : ℝ)`
   (with universal infeasibility when `portalGradSat ≤ σ_noise`). -/
theorem multifloor_causal_portal_coherence_and_coupling_threshold :
    ∀ (D : ℝ) (g₀ g₁ : NNReal) (κ S_goal : ℝ),
      0 < D → 0 < (g₀ : ℝ) → 0 < (g₁ : ℝ) → 0 < κ → 0 < S_goal →
      let c₀ := D * (g₀ : ℝ)
      let c₁ := D * (g₁ : ℝ)
      -- (a) Uncoupled blindness at g_p = 0 via zero_flux_and_component_decoupling_across_cut
      (let g_no := twoFloorPortalCoupling g₀ g₁ 0
       let ψ_no := twoFloorExactPotential c₀ c₁ 0 κ S_goal
       let A_floor0 : Finset (Fin 4) := {0, 1}
       (∀ u v, g_no u v = g_no v u) ∧
       (∀ Φ : Fin 4 → ℝ, bondFlux g_no Φ 1 2 = 0 ∧ bondFlux g_no Φ 2 1 = 0) ∧
       (∀ (S : Fin 4 → ℝ) (ψ : Fin 4 → ℝ),
         screenedLaplacian g_no D (fun _ => κ) ψ = S →
         S 0 = 0 → S 1 = 0 →
         ψ 0 = 0 ∧ ψ 1 = 0 ∧ ψ 1 - ψ 0 = 0 ∧
         bondFlux g_no ψ 0 1 = 0 ∧ bondFlux g_no ψ 1 2 = 0 ∧
         screenedEnergy g_no D (fun _ => κ) S ψ =
           regionEnergy g_no D (fun _ => κ) S ψ A_floor0 +
           regionEnergy g_no D (fun _ => κ) S ψ A_floor0ᶜ) ∧
       (∃! ψ_star, screenedLaplacian g_no D (fun _ => κ) ψ_star = twoFloorSource S_goal) ∧
       screenedLaplacian g_no D (fun _ => κ) ψ_no = twoFloorSource S_goal ∧
       ψ_no 0 = 0 ∧ ψ_no 1 = 0 ∧ ψ_no 1 - ψ_no 0 = 0 ∧
       bondFlux g_no ψ_no 0 1 = 0 ∧ bondFlux g_no ψ_no 1 2 = 0 ∧
       0 < ψ_no 2 ∧ ψ_no 2 < ψ_no 3 ∧ ψ_no 3 < S_goal / κ) ∧
      -- (b) Exact Schur-complement transmission, strict hierarchy, monotonicity & saturation
      ((∀ g_p : NNReal,
          let g := twoFloorPortalCoupling g₀ g₁ g_p
          let c_p := D * (g_p : ℝ)
          let ψ := twoFloorExactPotential c₀ c₁ c_p κ S_goal
          let L₀ := floorSchurLoad c₀ κ
          let L₁ := floorSchurLoad c₁ κ
          (∀ u v, g u v = g v u) ∧
          (∃! ψ_star, screenedLaplacian g D (fun _ => κ) ψ_star = twoFloorSource S_goal) ∧
          screenedLaplacian g D (fun _ => κ) ψ = twoFloorSource S_goal ∧
          ψ 0 = (c₀ / (c₀ + κ)) * ψ 1 ∧
          (L₀ + c_p) * ψ 1 = c_p * ψ 2 ∧
          (c_p * L₀ / (L₀ + c_p) + L₁) * ψ 2 = (c₁ / (c₁ + κ)) * S_goal ∧
          portalGradHalf c₀ c₁ κ = L₀ * L₁ / (L₀ + L₁) ∧
          ψ 1 - ψ 0 = c₁ * c_p * S_goal / portalDenom c₀ c₁ c_p κ ∧
          ψ 1 - ψ 0 = portalGradSat c₀ c₁ κ S_goal * (c_p / (c_p + portalGradHalf c₀ c₁ κ)) ∧
          bondFlux g ψ 0 1 = (g₀ : ℝ) * (ψ 1 - ψ 0) ∧
          (0 < (g_p : ℝ) →
            0 < ψ 0 ∧ ψ 0 < ψ 1 ∧ ψ 1 < ψ 2 ∧ ψ 2 < ψ 3 ∧ ψ 3 < S_goal / κ ∧
            0 < bondFlux g ψ 0 1 ∧ 0 < bondFlux g ψ 1 2 ∧ 0 < bondFlux g ψ 2 3)) ∧
       (∀ g_p₁ g_p₂ : NNReal, (g_p₁ : ℝ) < (g_p₂ : ℝ) →
          let ψ₁ := twoFloorExactPotential c₀ c₁ (D * (g_p₁ : ℝ)) κ S_goal
          let ψ₂ := twoFloorExactPotential c₀ c₁ (D * (g_p₂ : ℝ)) κ S_goal
          ψ₁ 0 < ψ₂ 0 ∧ ψ₁ 1 < ψ₂ 1 ∧
          (ψ₁ 1 - ψ₁ 0) < (ψ₂ 1 - ψ₂ 0) ∧
          bondFlux (twoFloorPortalCoupling g₀ g₁ g_p₁) ψ₁ 0 1
            < bondFlux (twoFloorPortalCoupling g₀ g₁ g_p₂) ψ₂ 0 1) ∧
       Filter.Tendsto
         (fun gp : ℝ => twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 1 -
           twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 0)
         Filter.atTop (nhds (portalGradSat c₀ c₁ κ S_goal)) ∧
       Filter.Tendsto
         (fun gp : ℝ => twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 1)
         Filter.atTop (nhds (((c₀ + κ) / κ) * portalGradSat c₀ c₁ κ S_goal)) ∧
       Filter.Tendsto
         (fun gp : ℝ => twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 0)
         Filter.atTop (nhds ((c₀ / κ) * portalGradSat c₀ c₁ κ S_goal)) ∧
       (∀ (κ₁ κ₂ : ℝ) (g_p : NNReal), 0 < κ₁ → κ₁ < κ₂ → 0 < (g_p : ℝ) →
          let ψ₁ := twoFloorExactPotential c₀ c₁ (D * (g_p : ℝ)) κ₁ S_goal
          let ψ₂ := twoFloorExactPotential c₀ c₁ (D * (g_p : ℝ)) κ₂ S_goal
          ψ₂ 0 < ψ₁ 0 ∧ ψ₂ 1 < ψ₁ 1 ∧
          (ψ₂ 1 - ψ₂ 0) < (ψ₁ 1 - ψ₁ 0) ∧
          portalGradSat c₀ c₁ κ₂ S_goal < portalGradSat c₀ c₁ κ₁ S_goal) ∧
       Filter.Tendsto (fun κ' : ℝ => portalGradSat c₀ c₁ κ' S_goal) Filter.atTop (nhds 0)) ∧
      -- (c) Sharp steering signal-to-noise threshold against Floor-0 perturbation σ_noise > 0
      (∀ (g_p : NNReal) (σ_noise : ℝ), 0 < σ_noise →
          let ψ := twoFloorExactPotential c₀ c₁ (D * (g_p : ℝ)) κ S_goal
          ((∀ η : Fin 4 → ℝ, |η 1 - η 0| ≤ σ_noise → ψ 0 + η 0 < ψ 1 + η 1) ↔
            σ_noise < ψ 1 - ψ 0) ∧
          (σ_noise < ψ 1 - ψ 0 ↔
            σ_noise < portalGradSat c₀ c₁ κ S_goal ∧
            portalCritConductance D c₀ c₁ κ S_goal σ_noise < (g_p : ℝ)) ∧
          (σ_noise < portalGradSat c₀ c₁ κ S_goal →
            0 < portalCritConductance D c₀ c₁ κ S_goal σ_noise ∧
            (σ_noise < ψ 1 - ψ 0 ↔
              portalCritConductance D c₀ c₁ κ S_goal σ_noise < (g_p : ℝ))) ∧
          (portalGradSat c₀ c₁ κ S_goal ≤ σ_noise →
            ψ 1 - ψ 0 < portalGradSat c₀ c₁ κ S_goal ∧ ψ 1 - ψ 0 < σ_noise)) := by
  intro D g₀ g₁ κ S_goal hD hg0 hg1 hκ hS
  dsimp only
  set c₀ := D * (g₀ : ℝ)
  set c₁ := D * (g₁ : ℝ)
  have hc0 : 0 < c₀ := mul_pos hD hg0
  have hc1 : 0 < c₁ := mul_pos hD hg1
  have hA_pos : 0 < (2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ) := by positivity
  have hB_pos : 0 < κ * (2 * c₀ + κ) * (2 * c₁ + κ) := by positivity
  -- Helper: strict Floor-1 inequalities ψ₂ < ψ₃ < S_goal / κ for all c_p ≥ 0
  have hfloor1_ineq : ∀ c_p : ℝ, 0 ≤ c_p →
      let ψ := twoFloorExactPotential c₀ c₁ c_p κ S_goal
      0 < ψ 2 ∧ ψ 2 < ψ 3 ∧ ψ 3 < S_goal / κ := by
    intro c_p hcp
    dsimp only
    have hden_pos : 0 < portalDenom c₀ c₁ c_p κ := portalDenom_pos hc0 hc1 hcp hκ
    have hψ₂_pos : 0 < twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 := by
      simp only [twoFloorExactPotential, Matrix.cons_val]
      exact div_pos (by positivity) (mul_pos hκ hden_pos)
    have hdiff_23 : twoFloorExactPotential c₀ c₁ c_p κ S_goal 3 -
        twoFloorExactPotential c₀ c₁ c_p κ S_goal 2
        = (c_p * (3 * c₀ + 2 * κ) + κ * (2 * c₀ + κ)) * S_goal / portalDenom c₀ c₁ c_p κ := by
      simp only [twoFloorExactPotential, Matrix.cons_val]
      have hc1k : c₁ + κ ≠ 0 := (by linarith : 0 < c₁ + κ).ne'
      field_simp [hκ.ne', hden_pos.ne', hc1k]
      unfold portalDenom
      ring
    have h23 : twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 <
        twoFloorExactPotential c₀ c₁ c_p κ S_goal 3 := by
      rw [← sub_pos, hdiff_23]
      exact div_pos (by positivity) hden_pos
    have hψ₂_lt_ceil : twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 < S_goal / κ := by
      have hsub : S_goal / κ - twoFloorExactPotential c₀ c₁ c_p κ S_goal 2
          = (c₁ + κ) * (c_p * (3 * c₀ + 2 * κ) + κ * (2 * c₀ + κ)) * S_goal /
              (κ * portalDenom c₀ c₁ c_p κ) := by
        simp only [twoFloorExactPotential, Matrix.cons_val]
        field_simp [hκ.ne', hden_pos.ne']
        unfold portalDenom
        ring
      rw [← sub_pos, hsub]
      exact div_pos (by positivity) (mul_pos hκ hden_pos)
    have hψ₃_lt_ceil : twoFloorExactPotential c₀ c₁ c_p κ S_goal 3 < S_goal / κ := by
      simp only [twoFloorExactPotential, Matrix.cons_val] at hψ₂_lt_ceil ⊢
      have hc1k_pos : 0 < c₁ + κ := by linarith
      rw [div_lt_iff₀ hc1k_pos]
      have hmul : c₁ * (c₁ * (c_p * (c₀ + κ) + κ * (2 * c₀ + κ)) * S_goal /
          (κ * portalDenom c₀ c₁ c_p κ)) < c₁ * (S_goal / κ) :=
        mul_lt_mul_of_pos_left hψ₂_lt_ceil hc1
      have hrhs : S_goal / κ * (c₁ + κ) = S_goal + c₁ * (S_goal / κ) := by
        field_simp [hκ.ne']; ring
      linarith
    exact ⟨hψ₂_pos, h23, hψ₃_lt_ceil⟩
  refine ⟨?_, ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩, ?_⟩
  · -- (a) Uncoupled blindness at g_p = 0 via zero_flux_and_component_decoupling_across_cut
    set g_no := twoFloorPortalCoupling g₀ g₁ 0
    set A_floor0 : Finset (Fin 4) := {0, 1}
    have hsymm := twoFloorPortalCoupling_symm g₀ g₁ 0
    have hcut : ∀ u ∈ A_floor0, ∀ v : Fin 4, v ∉ A_floor0 → g_no u v = 0 := by
      intro u hu v hv
      fin_cases u <;> fin_cases v <;> simp [A_floor0, g_no, twoFloorPortalCoupling] at hu hv ⊢
    have h1_mem : (1 : Fin 4) ∈ A_floor0 := by simp [A_floor0]
    have h2_nmem : (2 : Fin 4) ∉ A_floor0 := by simp [A_floor0]
    have h0_mem : (0 : Fin 4) ∈ A_floor0 := by simp [A_floor0]
    have hcut_flux : ∀ Φ : Fin 4 → ℝ, bondFlux g_no Φ 1 2 = 0 ∧ bondFlux g_no Φ 2 1 = 0 := by
      intro Φ
      obtain ⟨_, _, _, hbleed⟩ := zero_flux_and_component_decoupling_across_cut g_no hsymm
        (le_of_lt hD) (fun _ => κ) (fun _ => 0) Φ (fun _ => hκ) A_floor0 hcut
      exact hbleed Φ 1 h1_mem 2 h2_nmem
    have hgen_decouple : ∀ (S : Fin 4 → ℝ) (ψ : Fin 4 → ℝ),
        screenedLaplacian g_no D (fun _ => κ) ψ = S →
        S 0 = 0 → S 1 = 0 →
        ψ 0 = 0 ∧ ψ 1 = 0 ∧ ψ 1 - ψ 0 = 0 ∧
        bondFlux g_no ψ 0 1 = 0 ∧ bondFlux g_no ψ 1 2 = 0 ∧
        screenedEnergy g_no D (fun _ => κ) S ψ =
          regionEnergy g_no D (fun _ => κ) S ψ A_floor0 +
          regionEnergy g_no D (fun _ => κ) S ψ A_floor0ᶜ := by
      intro S ψ hsol hS0 hS1
      obtain ⟨_, hEsplit, hdecouple, hbleed⟩ :=
        zero_flux_and_component_decoupling_across_cut g_no hsymm (le_of_lt hD)
          (fun _ => κ) S ψ (fun _ => hκ) A_floor0 hcut
      have hS_A : ∀ u ∈ A_floor0, S u = 0 := by
        intro u hu
        simp only [A_floor0, Finset.mem_insert, Finset.mem_singleton] at hu
        rcases hu with rfl | rfl
        · exact hS0
        · exact hS1
      have hψ_A := hdecouple hsol hS_A
      have h0 : ψ 0 = 0 := hψ_A 0 h0_mem
      have h1 : ψ 1 = 0 := hψ_A 1 h1_mem
      have hf01 : bondFlux g_no ψ 0 1 = 0 := by unfold bondFlux; rw [h0, h1]; ring
      have hf12 : bondFlux g_no ψ 1 2 = 0 := (hbleed ψ 1 h1_mem 2 h2_nmem).1
      exact ⟨h0, h1, by rw [h0, h1, sub_self], hf01, hf12, hEsplit⟩
    have huniq := (screenedLaplacian_bijective g_no hsymm
      (le_of_lt hD) (fun _ => κ) (fun _ => hκ)).2 (twoFloorSource S_goal)
    have hsol : screenedLaplacian g_no D (fun _ => κ)
        (twoFloorExactPotential c₀ c₁ 0 κ S_goal) = twoFloorSource S_goal := by
      simpa [c₀, c₁, g_no] using twoFloorExactPotential_solves g₀ g₁ 0 hc0 hc1 hD hκ
    obtain ⟨h0, h1, hdiff0, hf01, hf12, _⟩ :=
      hgen_decouple (twoFloorSource S_goal) (twoFloorExactPotential c₀ c₁ 0 κ S_goal) hsol rfl rfl
    obtain ⟨h2pos, h23, h3lt⟩ := hfloor1_ineq 0 le_rfl
    exact ⟨hsymm, hcut_flux, hgen_decouple, huniq, hsol, h0, h1, hdiff0, hf01, hf12, h2pos, h23, h3lt⟩
  · -- (b1) Exact Schur-complement equations & strict hierarchy for every g_p
    intro g_p
    set c_p := D * (g_p : ℝ)
    have hcp_nn : 0 ≤ c_p := mul_nonneg (le_of_lt hD) (NNReal.coe_nonneg g_p)
    have hsymm := twoFloorPortalCoupling_symm g₀ g₁ g_p
    have huniq := (screenedLaplacian_bijective (twoFloorPortalCoupling g₀ g₁ g_p) hsymm
      (le_of_lt hD) (fun _ => κ) (fun _ => hκ)).2 (twoFloorSource S_goal)
    have hsol := twoFloorExactPotential_solves (S_goal := S_goal) g₀ g₁ g_p hc0 hc1 hD hκ
    have hden_pos : 0 < portalDenom c₀ c₁ c_p κ := portalDenom_pos hc0 hc1 hcp_nn hκ
    have h01_ratio : twoFloorExactPotential c₀ c₁ c_p κ S_goal 0
        = (c₀ / (c₀ + κ)) * twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 := by
      simp only [twoFloorExactPotential, Matrix.cons_val_zero, Matrix.cons_val_one]
      have hc0k : c₀ + κ ≠ 0 := (by linarith : 0 < c₀ + κ).ne'
      field_simp [hκ.ne', hden_pos.ne', hc0k]
    have hschur1 : (floorSchurLoad c₀ κ + c_p) * twoFloorExactPotential c₀ c₁ c_p κ S_goal 1
        = c_p * twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 := by
      simp only [twoFloorExactPotential, floorSchurLoad, Matrix.cons_val_one, Matrix.cons_val]
      have hc0k : c₀ + κ ≠ 0 := (by linarith : 0 < c₀ + κ).ne'
      field_simp [hκ.ne', hden_pos.ne', hc0k]
      ring
    have hschur2 : (c_p * floorSchurLoad c₀ κ / (floorSchurLoad c₀ κ + c_p) + floorSchurLoad c₁ κ) *
        twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 = (c₁ / (c₁ + κ)) * S_goal := by
      simp only [twoFloorExactPotential, floorSchurLoad, Matrix.cons_val]
      have hc0k : c₀ + κ ≠ 0 := (by linarith : 0 < c₀ + κ).ne'
      have hc1k : c₁ + κ ≠ 0 := (by linarith : 0 < c₁ + κ).ne'
      have hL0p_ne : κ * (2 * c₀ + κ) / (c₀ + κ) + c_p ≠ 0 := by
        have hpos : 0 < κ * (2 * c₀ + κ) / (c₀ + κ) := by positivity
        linarith
      field_simp [hκ.ne', hden_pos.ne', hc0k, hc1k, hL0p_ne]
      unfold portalDenom
      ring
    have hhalf_eq : portalGradHalf c₀ c₁ κ
        = floorSchurLoad c₀ κ * floorSchurLoad c₁ κ /
            (floorSchurLoad c₀ κ + floorSchurLoad c₁ κ) := by
      unfold portalGradHalf floorSchurLoad
      have hc0k : c₀ + κ ≠ 0 := (by linarith : 0 < c₀ + κ).ne'
      have hc1k : c₁ + κ ≠ 0 := (by linarith : 0 < c₁ + κ).ne'
      have hLsum_ne : κ * (2 * c₀ + κ) / (c₀ + κ) + κ * (2 * c₁ + κ) / (c₁ + κ) ≠ 0 := by
        have hp0 : 0 < κ * (2 * c₀ + κ) / (c₀ + κ) := by positivity
        have hp1 : 0 < κ * (2 * c₁ + κ) / (c₁ + κ) := by positivity
        linarith
      field_simp [hA_pos.ne', hc0k, hc1k, hLsum_ne]
    obtain ⟨hgrad1, hgrad2⟩ := twoFloorExactPotential_grad_eq (S_goal := S_goal) hc0 hc1 hcp_nn hκ
    have hflux01 : bondFlux (twoFloorPortalCoupling g₀ g₁ g_p)
        (twoFloorExactPotential c₀ c₁ c_p κ S_goal) 0 1
        = (g₀ : ℝ) * (twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 -
            twoFloorExactPotential c₀ c₁ c_p κ S_goal 0) := by
      unfold bondFlux twoFloorPortalCoupling; simp
    refine ⟨hsymm, huniq, hsol, h01_ratio, hschur1, hschur2, hhalf_eq, hgrad1, hgrad2, hflux01,
      fun hgp_pos => ?_⟩
    have hcp_pos : 0 < c_p := mul_pos hD hgp_pos
    have hψ0_pos : 0 < twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 := by
      simp only [twoFloorExactPotential, Matrix.cons_val_zero]
      exact div_pos (by positivity) (mul_pos hκ hden_pos)
    have h01_lt : twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 <
        twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 := by
      rw [← sub_pos, hgrad1]; exact div_pos (by positivity) hden_pos
    have h12_lt : twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 <
        twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 := by
      have hdiff12 : twoFloorExactPotential c₀ c₁ c_p κ S_goal 2 -
          twoFloorExactPotential c₀ c₁ c_p κ S_goal 1
          = c₁ * (2 * c₀ + κ) * S_goal / portalDenom c₀ c₁ c_p κ := by
        simp only [twoFloorExactPotential, Matrix.cons_val_one, Matrix.cons_val]
        field_simp [hκ.ne', hden_pos.ne']
        ring
      rw [← sub_pos, hdiff12]
      exact div_pos (by positivity) hden_pos
    obtain ⟨_, h23_lt, h3_lt⟩ := hfloor1_ineq c_p hcp_nn
    have hf01_pos : 0 < bondFlux (twoFloorPortalCoupling g₀ g₁ g_p)
        (twoFloorExactPotential c₀ c₁ c_p κ S_goal) 0 1 := by
      rw [hflux01]; exact mul_pos hg0 (sub_pos.mpr h01_lt)
    have hf12_pos : 0 < bondFlux (twoFloorPortalCoupling g₀ g₁ g_p)
        (twoFloorExactPotential c₀ c₁ c_p κ S_goal) 1 2 := by
      unfold bondFlux twoFloorPortalCoupling
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
      exact mul_pos hgp_pos (sub_pos.mpr h12_lt)
    have hf23_pos : 0 < bondFlux (twoFloorPortalCoupling g₀ g₁ g_p)
        (twoFloorExactPotential c₀ c₁ c_p κ S_goal) 2 3 := by
      unfold bondFlux
      have h23_g : twoFloorPortalCoupling g₀ g₁ g_p 2 3 = g₁ := rfl
      rw [h23_g]
      exact mul_pos hg1 (sub_pos.mpr h23_lt)
    exact ⟨hψ0_pos, h01_lt, h12_lt, h23_lt, h3_lt, hf01_pos, hf12_pos, hf23_pos⟩
  · -- (b2) Strict monotonicity in g_p
    intro g_p₁ g_p₂ hlt
    set cp₁ := D * (g_p₁ : ℝ)
    set cp₂ := D * (g_p₂ : ℝ)
    have hcp1_nn : 0 ≤ cp₁ := mul_nonneg (le_of_lt hD) (NNReal.coe_nonneg g_p₁)
    have hcp2_nn : 0 ≤ cp₂ := mul_nonneg (le_of_lt hD) (NNReal.coe_nonneg g_p₂)
    have hcp_lt : cp₁ < cp₂ := mul_lt_mul_of_pos_left hlt hD
    have hd1 : 0 < portalDenom c₀ c₁ cp₁ κ := portalDenom_pos hc0 hc1 hcp1_nn hκ
    have hd2 : 0 < portalDenom c₀ c₁ cp₂ κ := portalDenom_pos hc0 hc1 hcp2_nn hκ
    have hfrac_lt : cp₁ / portalDenom c₀ c₁ cp₁ κ < cp₂ / portalDenom c₀ c₁ cp₂ κ := by
      rw [div_lt_div_iff₀ hd1 hd2]
      unfold portalDenom
      nlinarith [hB_pos]
    have hgrad_lt : twoFloorExactPotential c₀ c₁ cp₁ κ S_goal 1 -
        twoFloorExactPotential c₀ c₁ cp₁ κ S_goal 0 <
        twoFloorExactPotential c₀ c₁ cp₂ κ S_goal 1 -
        twoFloorExactPotential c₀ c₁ cp₂ κ S_goal 0 := by
      rw [(twoFloorExactPotential_grad_eq hc0 hc1 hcp1_nn hκ).1,
        (twoFloorExactPotential_grad_eq hc0 hc1 hcp2_nn hκ).1]
      have h1 : c₁ * cp₁ * S_goal / portalDenom c₀ c₁ cp₁ κ
          = (c₁ * S_goal) * (cp₁ / portalDenom c₀ c₁ cp₁ κ) := by ring
      have h2 : c₁ * cp₂ * S_goal / portalDenom c₀ c₁ cp₂ κ
          = (c₁ * S_goal) * (cp₂ / portalDenom c₀ c₁ cp₂ κ) := by ring
      rw [h1, h2]
      exact mul_lt_mul_of_pos_left hfrac_lt (mul_pos hc1 hS)
    have h0_lt : twoFloorExactPotential c₀ c₁ cp₁ κ S_goal 0 <
        twoFloorExactPotential c₀ c₁ cp₂ κ S_goal 0 := by
      simp only [twoFloorExactPotential, Matrix.cons_val_zero]
      have h1 : c₀ * c₁ * cp₁ * S_goal / (κ * portalDenom c₀ c₁ cp₁ κ)
          = (c₀ * c₁ * S_goal / κ) * (cp₁ / portalDenom c₀ c₁ cp₁ κ) := by ring
      have h2 : c₀ * c₁ * cp₂ * S_goal / (κ * portalDenom c₀ c₁ cp₂ κ)
          = (c₀ * c₁ * S_goal / κ) * (cp₂ / portalDenom c₀ c₁ cp₂ κ) := by ring
      rw [h1, h2]
      exact mul_lt_mul_of_pos_left hfrac_lt (by positivity)
    have h1_lt : twoFloorExactPotential c₀ c₁ cp₁ κ S_goal 1 <
        twoFloorExactPotential c₀ c₁ cp₂ κ S_goal 1 := by
      simp only [twoFloorExactPotential, Matrix.cons_val_one]
      have h1 : (c₀ + κ) * c₁ * cp₁ * S_goal / (κ * portalDenom c₀ c₁ cp₁ κ)
          = ((c₀ + κ) * c₁ * S_goal / κ) * (cp₁ / portalDenom c₀ c₁ cp₁ κ) := by ring
      have h2 : (c₀ + κ) * c₁ * cp₂ * S_goal / (κ * portalDenom c₀ c₁ cp₂ κ)
          = ((c₀ + κ) * c₁ * S_goal / κ) * (cp₂ / portalDenom c₀ c₁ cp₂ κ) := by ring
      rw [h1, h2]
      exact mul_lt_mul_of_pos_left hfrac_lt (by positivity)
    have hf_lt : bondFlux (twoFloorPortalCoupling g₀ g₁ g_p₁)
        (twoFloorExactPotential c₀ c₁ cp₁ κ S_goal) 0 1 <
        bondFlux (twoFloorPortalCoupling g₀ g₁ g_p₂)
        (twoFloorExactPotential c₀ c₁ cp₂ κ S_goal) 0 1 := by
      unfold bondFlux twoFloorPortalCoupling
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
      exact mul_lt_mul_of_pos_left hgrad_lt hg0
    exact ⟨h0_lt, h1_lt, hgrad_lt, hf_lt⟩
  · -- (b3) Saturation limit of Δψ₀ as g_p → ∞
    have hhalf_pos : 0 < portalGradHalf c₀ c₁ κ := by
      unfold portalGradHalf; exact div_pos hB_pos hA_pos
    have hDgp : Filter.Tendsto (fun gp : ℝ => D * gp) Filter.atTop Filter.atTop :=
      Filter.Tendsto.const_mul_atTop hD Filter.tendsto_id
    have hdiv0 : Filter.Tendsto (fun gp : ℝ => portalGradHalf c₀ c₁ κ / (D * gp))
        Filter.atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop hDgp
    have hden1 : Filter.Tendsto (fun gp : ℝ => 1 + portalGradHalf c₀ c₁ κ / (D * gp))
        Filter.atTop (nhds 1) := by
      simpa using tendsto_const_nhds.add hdiv0
    have hlim : Filter.Tendsto
        (fun gp : ℝ => portalGradSat c₀ c₁ κ S_goal / (1 + portalGradHalf c₀ c₁ κ / (D * gp)))
        Filter.atTop (nhds (portalGradSat c₀ c₁ κ S_goal)) := by
      convert (tendsto_const_nhds (x := portalGradSat c₀ c₁ κ S_goal)).div hden1 one_ne_zero using 1
      simp
    refine hlim.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with gp hgp
    have hcp_pos : 0 < D * gp := mul_pos hD hgp
    rw [(twoFloorExactPotential_grad_eq hc0 hc1 (le_of_lt hcp_pos) hκ).2]
    have hsum_ne : D * gp + portalGradHalf c₀ c₁ κ ≠ 0 := (by linarith : 0 < D * gp + portalGradHalf c₀ c₁ κ).ne'
    have h1p_ne : 1 + portalGradHalf c₀ c₁ κ / (D * gp) ≠ 0 := by
      have : 0 < portalGradHalf c₀ c₁ κ / (D * gp) := div_pos hhalf_pos hcp_pos
      linarith
    field_simp [hcp_pos.ne', hsum_ne, h1p_ne]
  · -- (b4) Saturation limit of ψ₁ as g_p → ∞
    have hDgp : Filter.Tendsto (fun gp : ℝ => D * gp) Filter.atTop Filter.atTop :=
      Filter.Tendsto.const_mul_atTop hD Filter.tendsto_id
    have hhalf_pos : 0 < portalGradHalf c₀ c₁ κ := by
      unfold portalGradHalf; exact div_pos hB_pos hA_pos
    have hdiv0 : Filter.Tendsto (fun gp : ℝ => portalGradHalf c₀ c₁ κ / (D * gp))
        Filter.atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop hDgp
    have hden1 : Filter.Tendsto (fun gp : ℝ => 1 + portalGradHalf c₀ c₁ κ / (D * gp))
        Filter.atTop (nhds 1) := by
      simpa using tendsto_const_nhds.add hdiv0
    have hlim : Filter.Tendsto
        (fun gp : ℝ => ((c₀ + κ) / κ) *
          (portalGradSat c₀ c₁ κ S_goal / (1 + portalGradHalf c₀ c₁ κ / (D * gp))))
        Filter.atTop (nhds (((c₀ + κ) / κ) * portalGradSat c₀ c₁ κ S_goal)) := by
      have hq : Filter.Tendsto
          (fun gp : ℝ => portalGradSat c₀ c₁ κ S_goal / (1 + portalGradHalf c₀ c₁ κ / (D * gp)))
          Filter.atTop (nhds (portalGradSat c₀ c₁ κ S_goal)) := by
        convert (tendsto_const_nhds (x := portalGradSat c₀ c₁ κ S_goal)).div hden1 one_ne_zero using 1
        simp
      exact hq.const_mul ((c₀ + κ) / κ)
    refine hlim.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with gp hgp
    have hcp_pos : 0 < D * gp := mul_pos hD hgp
    have hden_pos : 0 < portalDenom c₀ c₁ (D * gp) κ := portalDenom_pos hc0 hc1 (le_of_lt hcp_pos) hκ
    have hψ1_rel : twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 1
        = ((c₀ + κ) / κ) * (twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 1 -
            twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 0) := by
      rw [(twoFloorExactPotential_grad_eq hc0 hc1 (le_of_lt hcp_pos) hκ).1]
      simp only [twoFloorExactPotential, Matrix.cons_val_one, Matrix.cons_val_zero]
      field_simp [hκ.ne', hden_pos.ne']
    rw [hψ1_rel, (twoFloorExactPotential_grad_eq hc0 hc1 (le_of_lt hcp_pos) hκ).2]
    have hsum_ne : D * gp + portalGradHalf c₀ c₁ κ ≠ 0 := by linarith
    have h1p_ne : 1 + portalGradHalf c₀ c₁ κ / (D * gp) ≠ 0 := by
      have : 0 < portalGradHalf c₀ c₁ κ / (D * gp) := div_pos hhalf_pos hcp_pos
      linarith
    field_simp [hcp_pos.ne', hsum_ne, h1p_ne]
  · -- (b5) Saturation limit of ψ₀ as g_p → ∞
    have hDgp : Filter.Tendsto (fun gp : ℝ => D * gp) Filter.atTop Filter.atTop :=
      Filter.Tendsto.const_mul_atTop hD Filter.tendsto_id
    have hhalf_pos : 0 < portalGradHalf c₀ c₁ κ := by
      unfold portalGradHalf; exact div_pos hB_pos hA_pos
    have hdiv0 : Filter.Tendsto (fun gp : ℝ => portalGradHalf c₀ c₁ κ / (D * gp))
        Filter.atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop hDgp
    have hden1 : Filter.Tendsto (fun gp : ℝ => 1 + portalGradHalf c₀ c₁ κ / (D * gp))
        Filter.atTop (nhds 1) := by
      simpa using tendsto_const_nhds.add hdiv0
    have hlim : Filter.Tendsto
        (fun gp : ℝ => (c₀ / κ) *
          (portalGradSat c₀ c₁ κ S_goal / (1 + portalGradHalf c₀ c₁ κ / (D * gp))))
        Filter.atTop (nhds ((c₀ / κ) * portalGradSat c₀ c₁ κ S_goal)) := by
      have hq : Filter.Tendsto
          (fun gp : ℝ => portalGradSat c₀ c₁ κ S_goal / (1 + portalGradHalf c₀ c₁ κ / (D * gp)))
          Filter.atTop (nhds (portalGradSat c₀ c₁ κ S_goal)) := by
        convert (tendsto_const_nhds (x := portalGradSat c₀ c₁ κ S_goal)).div hden1 one_ne_zero using 1
        simp
      exact hq.const_mul (c₀ / κ)
    refine hlim.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with gp hgp
    have hcp_pos : 0 < D * gp := mul_pos hD hgp
    have hden_pos : 0 < portalDenom c₀ c₁ (D * gp) κ := portalDenom_pos hc0 hc1 (le_of_lt hcp_pos) hκ
    have hψ0_rel : twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 0
        = (c₀ / κ) * (twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 1 -
            twoFloorExactPotential c₀ c₁ (D * gp) κ S_goal 0) := by
      rw [(twoFloorExactPotential_grad_eq hc0 hc1 (le_of_lt hcp_pos) hκ).1]
      simp only [twoFloorExactPotential, Matrix.cons_val_zero]
      field_simp [hκ.ne', hden_pos.ne']
    rw [hψ0_rel, (twoFloorExactPotential_grad_eq hc0 hc1 (le_of_lt hcp_pos) hκ).2]
    have hsum_ne : D * gp + portalGradHalf c₀ c₁ κ ≠ 0 := by linarith
    have h1p_ne : 1 + portalGradHalf c₀ c₁ κ / (D * gp) ≠ 0 := by
      have : 0 < portalGradHalf c₀ c₁ κ / (D * gp) := div_pos hhalf_pos hcp_pos
      linarith
    field_simp [hcp_pos.ne', hsum_ne, h1p_ne]
  · -- (b6) Strict decrease in screening κ > 0
    intro κ₁ κ₂ g_p hκ1 hκ12 hgp_pos
    have hκ2 : 0 < κ₂ := lt_trans hκ1 hκ12
    set c_p := D * (g_p : ℝ)
    have hcp_pos : 0 < c_p := mul_pos hD hgp_pos
    have hA_lt : (2 * c₀ + κ₁) * (c₁ + κ₁) + (2 * c₁ + κ₁) * (c₀ + κ₁) <
        (2 * c₀ + κ₂) * (c₁ + κ₂) + (2 * c₁ + κ₂) * (c₀ + κ₂) := by
      nlinarith
    have hB_lt : κ₁ * (2 * c₀ + κ₁) * (2 * c₁ + κ₁) < κ₂ * (2 * c₀ + κ₂) * (2 * c₁ + κ₂) := by
      have h1 : (2 * c₀ + κ₁) * (2 * c₁ + κ₁) < (2 * c₀ + κ₂) * (2 * c₁ + κ₂) := by nlinarith
      nlinarith [mul_pos (by linarith : 0 < 2 * c₀ + κ₁) (by linarith : 0 < 2 * c₁ + κ₁)]
    have hd1 : 0 < portalDenom c₀ c₁ c_p κ₁ := portalDenom_pos hc0 hc1 (le_of_lt hcp_pos) hκ1
    have hd2 : 0 < portalDenom c₀ c₁ c_p κ₂ := portalDenom_pos hc0 hc1 (le_of_lt hcp_pos) hκ2
    have hden_lt : portalDenom c₀ c₁ c_p κ₁ < portalDenom c₀ c₁ c_p κ₂ := by
      unfold portalDenom; nlinarith
    have hgrad_lt : twoFloorExactPotential c₀ c₁ c_p κ₂ S_goal 1 -
        twoFloorExactPotential c₀ c₁ c_p κ₂ S_goal 0 <
        twoFloorExactPotential c₀ c₁ c_p κ₁ S_goal 1 -
        twoFloorExactPotential c₀ c₁ c_p κ₁ S_goal 0 := by
      rw [(twoFloorExactPotential_grad_eq hc0 hc1 (le_of_lt hcp_pos) hκ2).1,
        (twoFloorExactPotential_grad_eq hc0 hc1 (le_of_lt hcp_pos) hκ1).1]
      exact div_lt_div_of_pos_left (by positivity) hd1 hden_lt
    have h0_lt : twoFloorExactPotential c₀ c₁ c_p κ₂ S_goal 0 <
        twoFloorExactPotential c₀ c₁ c_p κ₁ S_goal 0 := by
      simp only [twoFloorExactPotential, Matrix.cons_val_zero]
      exact div_lt_div_of_pos_left (by positivity) (mul_pos hκ1 hd1) (by nlinarith)
    have h1_lt : twoFloorExactPotential c₀ c₁ c_p κ₂ S_goal 1 <
        twoFloorExactPotential c₀ c₁ c_p κ₁ S_goal 1 := by
      have hfac : ∀ κ' : ℝ, 0 < κ' →
          twoFloorExactPotential c₀ c₁ c_p κ' S_goal 1
            = (c₀ / κ' + 1) * (c₁ * c_p * S_goal / portalDenom c₀ c₁ c_p κ') := by
        intro κ' hκ'
        have hd' := portalDenom_pos hc0 hc1 (le_of_lt hcp_pos) hκ'
        simp only [twoFloorExactPotential, Matrix.cons_val_one, Matrix.cons_val_zero]
        field_simp [hκ'.ne', hd'.ne']
      rw [hfac κ₂ hκ2, hfac κ₁ hκ1]
      have hc0k_lt : c₀ / κ₂ + 1 < c₀ / κ₁ + 1 := by
        have := div_lt_div_of_pos_left hc0 hκ1 hκ12
        linarith
      have hgrad_pos2 : 0 < c₁ * c_p * S_goal / portalDenom c₀ c₁ c_p κ₂ := div_pos (by positivity) hd2
      have hgrad_lt' : c₁ * c_p * S_goal / portalDenom c₀ c₁ c_p κ₂
          < c₁ * c_p * S_goal / portalDenom c₀ c₁ c_p κ₁ :=
        div_lt_div_of_pos_left (by positivity) hd1 hden_lt
      nlinarith [div_pos hc0 hκ2]
    have hsat_lt : portalGradSat c₀ c₁ κ₂ S_goal < portalGradSat c₀ c₁ κ₁ S_goal := by
      unfold portalGradSat
      exact div_lt_div_of_pos_left (mul_pos hc1 hS) (by positivity) hA_lt
    exact ⟨h0_lt, h1_lt, hgrad_lt, hsat_lt⟩
  · -- (b7) portalGradSat → 0 as κ → ∞
    have hsq_top : Filter.Tendsto (fun κ' : ℝ => κ' * κ') Filter.atTop Filter.atTop :=
      Filter.Tendsto.atTop_mul_atTop₀ Filter.tendsto_id Filter.tendsto_id
    have hA_top : Filter.Tendsto
        (fun κ' : ℝ => (2 * c₀ + κ') * (c₁ + κ') + (2 * c₁ + κ') * (c₀ + κ'))
        Filter.atTop Filter.atTop := by
      refine Filter.tendsto_atTop_mono' Filter.atTop ?_ hsq_top
      filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with κ' hκ'
      nlinarith
    unfold portalGradSat
    exact tendsto_const_nhds.div_atTop hA_top
  · -- (c) Sharp steering SNR threshold against σ_noise > 0
    intro g_p σ_noise hσ
    set c_p := D * (g_p : ℝ)
    have hcp_nn : 0 ≤ c_p := mul_nonneg (le_of_lt hD) (NNReal.coe_nonneg g_p)
    have hden_pos : 0 < portalDenom c₀ c₁ c_p κ := portalDenom_pos hc0 hc1 hcp_nn hκ
    have hgrad_eq := (twoFloorExactPotential_grad_eq (S_goal := S_goal) hc0 hc1 hcp_nn hκ).1
    have hsurv_iff : (∀ η : Fin 4 → ℝ, |η 1 - η 0| ≤ σ_noise →
        twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 + η 0 <
          twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 + η 1) ↔
        σ_noise < twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 -
          twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 := by
      constructor
      · intro hfor
        let η_adv : Fin 4 → ℝ := ![σ_noise / 2, -(σ_noise / 2), 0, 0]
        have hbd : |η_adv 1 - η_adv 0| ≤ σ_noise := by
          have hsub : η_adv 1 - η_adv 0 = -σ_noise := by
            dsimp only [η_adv]; norm_num; ring
          rw [hsub, abs_neg, abs_of_pos hσ]
        have hlt := hfor η_adv hbd
        dsimp only [η_adv] at hlt
        simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at hlt
        linarith
      · intro hgt η hbd
        have hlo := (abs_le.mp hbd).1
        linarith
    have hgrad_lt_sat : twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 -
        twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 < portalGradSat c₀ c₁ κ S_goal := by
      rw [hgrad_eq]
      unfold portalGradSat
      rw [div_lt_div_iff₀ hden_pos hA_pos]
      unfold portalDenom
      nlinarith [mul_pos hc1 hS, hB_pos]
    have hfeas_iff : σ_noise < portalGradSat c₀ c₁ κ S_goal →
        0 < portalCritConductance D c₀ c₁ κ S_goal σ_noise ∧
        (σ_noise < twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 -
          twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 ↔
          portalCritConductance D c₀ c₁ κ S_goal σ_noise < (g_p : ℝ)) := by
      intro hfeas
      unfold portalGradSat at hfeas
      have hmargin_pos : 0 < c₁ * S_goal -
          σ_noise * ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ)) := by
        have hlt := (lt_div_iff₀ hA_pos).mp hfeas
        linarith
      have hcrit_pos : 0 < portalCritConductance D c₀ c₁ κ S_goal σ_noise := by
        unfold portalCritConductance
        exact div_pos (mul_pos hσ hB_pos) (mul_pos hD hmargin_pos)
      refine ⟨hcrit_pos, ?_⟩
      rw [hgrad_eq, lt_div_iff₀ hden_pos]
      unfold portalCritConductance portalDenom
      rw [div_lt_iff₀ (mul_pos hD hmargin_pos)]
      dsimp only [c_p]
      have hident :
          c₁ * (D * (g_p : ℝ)) * S_goal -
            σ_noise * ((D * (g_p : ℝ)) * ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ)) +
              κ * (2 * c₀ + κ) * (2 * c₁ + κ))
          = (g_p : ℝ) * (D * (c₁ * S_goal -
              σ_noise * ((2 * c₀ + κ) * (c₁ + κ) + (2 * c₁ + κ) * (c₀ + κ)))) -
            σ_noise * (κ * (2 * c₀ + κ) * (2 * c₁ + κ)) := by ring
      constructor <;> intro h <;> linarith
    have hunif_iff : σ_noise < twoFloorExactPotential c₀ c₁ c_p κ S_goal 1 -
        twoFloorExactPotential c₀ c₁ c_p κ S_goal 0 ↔
        σ_noise < portalGradSat c₀ c₁ κ S_goal ∧
        portalCritConductance D c₀ c₁ κ S_goal σ_noise < (g_p : ℝ) := by
      constructor
      · intro hlt
        have hfeas : σ_noise < portalGradSat c₀ c₁ κ S_goal := lt_trans hlt hgrad_lt_sat
        exact ⟨hfeas, (hfeas_iff hfeas).2.mp hlt⟩
      · rintro ⟨hfeas, hgt⟩
        exact (hfeas_iff hfeas).2.mpr hgt
    exact ⟨hsurv_iff, hunif_iff, hfeas_iff, fun hinfeas => ⟨hgrad_lt_sat, lt_of_lt_of_le hgrad_lt_sat hinfeas⟩⟩

end MultifloorCausalPortal

/-! ============================================================================
    SECTION 4 — SEQUENTIAL ONLINE SYMMETRIC MAHALANOBIS INSERTION & HUB SUPPRESSION
    ============================================================================ -/

section OnlineSymmetricMahalanobis

/-- Inserted outer-product sum `∑_{j < m} h j (h j)ᵀ` after `m` sequential rank-1 insertions. -/
def insertedProj {D : ℕ} (h : ℕ → Fin D → ℝ) (m : ℕ) : Matrix (Fin D) (Fin D) ℝ :=
  ∑ j ∈ Finset.range m, Matrix.vecMulVec (h j) (h j)

/-- Sequential online rank-1 updated Gram matrix `G_m = G₀ + ∑_{j < m} h j (h j)ᵀ`.
Matches `CausalBurgSM.causalGramSum ε₀ h m` definitionally when `G₀ = ε₀ • 1`. -/
def onlineGram {D : ℕ} (G₀ : Matrix (Fin D) (Fin D) ℝ) (h : ℕ → Fin D → ℝ) (m : ℕ) :
    Matrix (Fin D) (Fin D) ℝ :=
  G₀ + insertedProj h m

/-- Precision-metric bond energy rooted onto `MotherPrimitive.motherEnergy` via
`procrustesBondCoupling : Coupling (Fin 2)` and precision connection `procrustesConn G⁻¹`:
equals `-mahalInner G x y` identically. -/
noncomputable def mahalBondEnergy {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ) (x y : Fin D → ℝ) : ℝ :=
  motherEnergy (Spine.Kr ChiralStrategyAndGaugeComposition.procrustesBondCoupling)
    (ChiralStrategyAndGaugeComposition.procrustesConn (N := 1) G⁻¹)
    ![ChiralStrategyAndGaugeComposition.embedRectToComplex (ChiralStrategyAndGaugeComposition.colVec x),
      ChiralStrategyAndGaugeComposition.embedRectToComplex (ChiralStrategyAndGaugeComposition.colVec y)]

private lemma onlineGram_zero {D : ℕ} (G₀ : Matrix (Fin D) (Fin D) ℝ) (h : ℕ → Fin D → ℝ) :
    onlineGram G₀ h 0 = G₀ := by
  simp [onlineGram, insertedProj]

private lemma onlineGram_succ {D : ℕ} (G₀ : Matrix (Fin D) (Fin D) ℝ) (h : ℕ → Fin D → ℝ)
    (k : ℕ) :
    onlineGram G₀ h (k + 1) = onlineGram G₀ h k + Matrix.vecMulVec (h k) (h k) := by
  simp only [onlineGram, insertedProj, Finset.sum_range_succ]
  abel

private lemma onlineGram_posDef {D : ℕ} {G₀ : Matrix (Fin D) (Fin D) ℝ} (hG₀ : G₀.PosDef)
    (h : ℕ → Fin D → ℝ) (m : ℕ) :
    (onlineGram G₀ h m).PosDef := by
  induction m with
  | zero => rw [onlineGram_zero]; exact hG₀
  | succ k ih => rw [onlineGram_succ]; exact rankOneUpdate_posDef ih (h k)

private lemma insertedProj_posSemidef {D : ℕ} (h : ℕ → Fin D → ℝ) (m : ℕ) :
    (insertedProj h m).PosSemidef := by
  induction m with
  | zero =>
    have h0 : insertedProj h 0 = 0 := by simp [insertedProj]
    rw [h0]
    exact Matrix.PosSemidef.zero
  | succ k ih =>
    have hs : insertedProj h (k + 1) = insertedProj h k + Matrix.vecMulVec (h k) (h k) := by
      simp [insertedProj, Finset.sum_range_succ]
    rw [hs]
    exact ih.add (vecMulVec_posSemidef_local (h k))

private lemma insertedProj_orthProj_and_decomp {D m : ℕ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P_dom)
    {h : ℕ → Fin D → ℝ}
    (hsub : ∀ i < m, (1 - P_dom) *ᵥ h i = h i)
    (horth : ∀ i < m, ∀ j < m, dotProduct (h i) (h j) = if i = j then 1 else 0) :
    let P_ins := insertedProj h m
    let P_rem := 1 - P_dom - P_ins
    IsOrthProj P_ins ∧ IsOrthProj P_rem ∧
    P_dom * P_ins = 0 ∧ P_ins * P_dom = 0 ∧
    P_dom * P_rem = 0 ∧ P_rem * P_dom = 0 ∧
    P_ins * P_rem = 0 ∧ P_rem * P_ins = 0 := by
  dsimp only
  set P_ins := insertedProj h m
  set P_rem := 1 - P_dom - P_ins
  have hdom_zero : ∀ i < m, P_dom *ᵥ h i = 0 := by
    intro i hi
    have h1 := hsub i hi
    rw [Matrix.sub_mulVec, Matrix.one_mulVec] at h1
    ext r
    have hr := congrFun h1 r
    simp only [Pi.sub_apply] at hr
    simp only [Pi.zero_apply]
    linarith
  have hPins_T : P_insᵀ = P_ins := by
    ext a b
    simp [P_ins, insertedProj, Matrix.transpose_apply, Matrix.sum_apply, Matrix.vecMulVec_apply,
      mul_comm]
  have hPins_mulVec : ∀ i < m, P_ins *ᵥ h i = h i := by
    intro i hi
    dsimp only [P_ins, insertedProj]
    rw [Matrix.sum_mulVec]
    rw [Finset.sum_eq_single i]
    · rw [vecMulVec_mulVec_local, horth i hi i hi, if_pos rfl, one_smul]
    · intro j hj hji
      have hjlt : j < m := Finset.mem_range.mp hj
      rw [vecMulVec_mulVec_local, horth j hjlt i hi, if_neg hji, zero_smul]
    · intro him; exact absurd (Finset.mem_range.mpr hi) him
  have hPins_idem : P_ins * P_ins = P_ins := by
    dsimp only [P_ins, insertedProj]
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hilt : i < m := Finset.mem_range.mp hi
    rw [Finset.mul_sum, Finset.sum_eq_single i]
    · ext a b
      simp only [Matrix.mul_apply, Matrix.vecMulVec_apply]
      have hpt : ∀ k : Fin D, h i a * h i k * (h i k * h i b) = (h i k * h i k) * (h i a * h i b) :=
        fun k => by ring
      simp_rw [hpt, ← Finset.sum_mul]
      have h1 : ∑ k : Fin D, h i k * h i k = 1 := by simpa [dotProduct] using horth i hilt i hilt
      rw [h1, one_mul]
    · intro j hj hji
      have hjlt : j < m := Finset.mem_range.mp hj
      ext a b
      simp only [Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.zero_apply]
      have hpt : ∀ k : Fin D, h i a * h i k * (h j k * h j b) = (h i k * h j k) * (h i a * h j b) :=
        fun k => by ring
      simp_rw [hpt, ← Finset.sum_mul]
      have h0 : ∑ k : Fin D, h i k * h j k = 0 := by
        simpa [dotProduct, Ne.symm hji] using horth i hilt j hjlt
      rw [h0, zero_mul]
    · intro him; exact absurd hi him
  have hdom_ins : P_dom * P_ins = 0 := by
    dsimp only [P_ins, insertedProj]
    rw [Finset.mul_sum]
    refine Finset.sum_eq_zero fun i hi => ?_
    have hilt : i < m := Finset.mem_range.mp hi
    ext a b
    have hmul_v : (P_dom * Matrix.vecMulVec (h i) (h i)) a b = (P_dom *ᵥ h i) a * h i b := by
      simp only [Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.mulVec, dotProduct, Finset.sum_mul]
      exact Finset.sum_congr rfl fun k _ => by ring
    rw [hmul_v, hdom_zero i hilt]
    simp
  have hins_dom : P_ins * P_dom = 0 := by
    have hT := congrArg Matrix.transpose hdom_ins
    rw [Matrix.transpose_mul, hPins_T, hP.1, Matrix.transpose_zero] at hT
    exact hT
  have hPrem_T : P_remᵀ = P_rem := by
    dsimp only [P_rem]
    rw [Matrix.transpose_sub, Matrix.transpose_sub, Matrix.transpose_one, hP.1, hPins_T]
  have hdom_rem : P_dom * P_rem = 0 := by
    dsimp only [P_rem]
    rw [Matrix.mul_sub, Matrix.mul_sub, Matrix.mul_one, hP.2, hdom_ins, sub_self, sub_zero]
  have hrem_dom : P_rem * P_dom = 0 := by
    dsimp only [P_rem]
    rw [Matrix.sub_mul, Matrix.sub_mul, Matrix.one_mul, hP.2, hins_dom, sub_self, sub_zero]
  have hins_rem : P_ins * P_rem = 0 := by
    dsimp only [P_rem]
    rw [Matrix.mul_sub, Matrix.mul_sub, Matrix.mul_one, hins_dom, hPins_idem, sub_zero, sub_self]
  have hrem_ins : P_rem * P_ins = 0 := by
    dsimp only [P_rem]
    rw [Matrix.sub_mul, Matrix.sub_mul, Matrix.one_mul, hdom_ins, hPins_idem, sub_zero, sub_self]
  have hPrem_idem : P_rem * P_rem = P_rem := by
    calc P_rem * P_rem
        = (1 - P_dom - P_ins) * P_rem := rfl
      _ = 1 * P_rem - P_dom * P_rem - P_ins * P_rem := by rw [Matrix.sub_mul, Matrix.sub_mul]
      _ = P_rem := by rw [Matrix.one_mul, hdom_rem, hins_rem, sub_zero, sub_zero]
  exact ⟨⟨hPins_T, hPins_idem⟩, ⟨hPrem_T, hPrem_idem⟩, hdom_ins, hins_dom, hdom_rem, hrem_dom,
    hins_rem, hrem_ins⟩

private lemma threeSubspace_gram_and_inv {D m : ℕ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P_dom)
    {lam_dom lam_sub : ℝ} (hld : 0 < lam_dom) (hls : 0 < lam_sub)
    {h : ℕ → Fin D → ℝ}
    (hsub : ∀ i < m, (1 - P_dom) *ᵥ h i = h i)
    (horth : ∀ i < m, ∀ j < m, dotProduct (h i) (h j) = if i = j then 1 else 0) :
    let G₀ := twoSubspaceBath lam_dom lam_sub P_dom
    let G_m := onlineGram G₀ h m
    let P_ins := insertedProj h m
    let P_rem := 1 - P_dom - P_ins
    G_m = lam_dom • P_dom + (lam_sub + 1) • P_ins + lam_sub • P_rem ∧
    G_m⁻¹ = (1 / lam_dom) • P_dom + (1 / (lam_sub + 1)) • P_ins + (1 / lam_sub) • P_rem := by
  dsimp only
  set G₀ := twoSubspaceBath lam_dom lam_sub P_dom
  set G_m := onlineGram G₀ h m
  set P_ins := insertedProj h m
  set P_rem := 1 - P_dom - P_ins
  obtain ⟨hPins, hPrem, hdi, hid, hdr, hrd, hir, hri⟩ :=
    insertedProj_orthProj_and_decomp hP hsub horth
  have hGm_eq : G_m = lam_dom • P_dom + (lam_sub + 1) • P_ins + lam_sub • P_rem := by
    dsimp only [G_m, onlineGram, G₀, twoSubspaceBath, P_rem]
    ext a b
    simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
    ring
  have hG0_pd : G₀.PosDef :=
    (asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP hld hls).1
  have hGm_pd : G_m.PosDef := onlineGram_posDef hG0_pd h m
  have hdet : IsUnit G_m.det := isUnit_iff_ne_zero.mpr (ne_of_gt hGm_pd.det_pos)
  set Inv := (1 / lam_dom) • P_dom + (1 / (lam_sub + 1)) • P_ins + (1 / lam_sub) • P_rem
  have hls1 : 0 < lam_sub + 1 := by linarith
  have hmul : Inv * G_m = 1 := by
    rw [hGm_eq]
    dsimp only [Inv]
    have hP2 : P_dom * P_dom = P_dom := hP.2
    have hI2 : P_ins * P_ins = P_ins := hPins.2
    have hR2 : P_rem * P_rem = P_rem := hPrem.2
    have hdi' : P_dom * P_ins = 0 := hdi
    have hid' : P_ins * P_dom = 0 := hid
    have hdr' : P_dom * P_rem = 0 := hdr
    have hrd' : P_rem * P_dom = 0 := hrd
    have hir' : P_ins * P_rem = 0 := hir
    have hri' : P_rem * P_ins = 0 := hri
    rw [Matrix.add_mul, Matrix.add_mul, Matrix.mul_add, Matrix.mul_add,
      Matrix.mul_add, Matrix.mul_add, Matrix.mul_add, Matrix.mul_add]
    simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, hP2, hI2, hR2,
      hdi', hid', hdr', hrd', hir', hri', smul_zero, add_zero, zero_add]
    rw [mul_one_div_cancel hld.ne', mul_one_div_cancel hls1.ne', mul_one_div_cancel hls.ne',
      one_smul, one_smul, one_smul]
    dsimp only [P_rem]
    abel
  have hInv_eq : G_m⁻¹ = Inv := by
    calc G_m⁻¹ = 1 * G_m⁻¹ := (Matrix.one_mul _).symm
      _ = (Inv * G_m) * G_m⁻¹ := by rw [hmul]
      _ = Inv * (G_m * G_m⁻¹) := Matrix.mul_assoc _ _ _
      _ = Inv := by rw [Matrix.mul_nonsing_inv _ hdet, Matrix.mul_one]
  exact ⟨hGm_eq, hInv_eq⟩

private lemma isOrthProj_posSemidef {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P) :
    P.PosSemidef := by
  have hHerm : P.IsHermitian := by
    simpa [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial] using hP.1
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm fun x => ?_
  have hsq : dotProduct x (P *ᵥ x) = dotProduct (P *ᵥ x) (P *ᵥ x) := by
    calc dotProduct x (P *ᵥ x)
        = dotProduct x ((P * P) *ᵥ x) := by rw [hP.2]
      _ = dotProduct x (P *ᵥ (P *ᵥ x)) := by rw [Matrix.mulVec_mulVec]
      _ = dotProduct (x ᵥ* P) (P *ᵥ x) := Matrix.dotProduct_mulVec x P (P *ᵥ x)
      _ = dotProduct (Pᵀ *ᵥ x) (P *ᵥ x) := by rw [Matrix.mulVec_transpose]
      _ = dotProduct (P *ᵥ x) (P *ᵥ x) := by rw [hP.1]
  simp only [star_trivial]
  rw [hsq]
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg _

private lemma one_sub_isOrthProj {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P) :
    IsOrthProj (1 - P) := by
  refine ⟨by rw [Matrix.transpose_sub, Matrix.transpose_one, hP.1], ?_⟩
  rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, Matrix.one_mul, Matrix.one_mul, Matrix.mul_one,
    hP.2]
  abel

/-- **THEOREM 4 (SEQUENTIAL ONLINE SYMMETRIC MAHALANOBIS INSERTION, LOG-DET BUDGET & HUB SUPPRESSION).**
Rooted onto `MotherPrimitive.motherEnergy` (`procrustesBondCoupling : Coupling (Fin 2)`) and `D = 4`
`SpineSU2.su2Flow` / `loheRHS` via `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg`, and
directly consuming Wave 14-A `asymmetric_whitening_metric_collapse_and_symmetric_rescue`:
1. **(a) PosDef preservation, exact Sherman-Morrison online recursion & symmetric pullback invariance:**
   `onlineGram G₀ h m` matches `causalGramSum ε₀ h m` at `G₀ = ε₀ • 1`, preserves `PosDef`, obeys exact
   Sherman-Morrison inverse updates `G_{k+1}⁻¹ = smUpdate G_k⁻¹ (h k)`, admits a symmetric `PosDef`
   inverse square root `W_m` (`W_m * W_m = G_m⁻¹`), pulls back `unitCos (W_m *ᵥ x) (W_m *ᵥ y) = mahalCos G_m x y`,
   and attains strict global self-retrieval maximum `1` on EVERY nonzero vector `v` (in particular every
   previously inserted nonzero fact `h i`);
2. **(b) Exact Sherman-Morrison log-det information-gain telescoping:**
   `∑_{k < m} log (1 + h_kᵀ G_k⁻¹ h_k) = log (det G_m) - log (det G₀)`, with every summand `≥ 0`
   and strictly `> 0 ↔ h k ≠ 0`, and `log (det G₀) < log (det G_m) ↔ ∃ k < m, h k ≠ 0`;
3. **(c) Two-subspace spectral bath + `m` pairwise-orthogonal sub-dominant unit insertions:**
   exact 3-projector decomposition `G_m = lam_dom P_dom + (lam_sub + 1) P_ins + lam_sub P_rem` and
   exact inverse `G_m⁻¹`, `m`-independent eigenvalue shift `lam_sub → lam_sub + 1` on every `h i`,
   exact zero cross-interference `mahalCos G_m (h i) (h j) = if i = j then 1 else 0`, constant
   per-step innovation `1 / lam_sub` and exact linear budget `m * log (1 + 1 / lam_sub)`, dominant
   hub suppression (exact `0` on pure `h i`, exact ratio `√((lam_sub + 1)/lam_dom)` on `z_a + h i`,
   per-query bound `(|z_a ⬝ᵥ q| / b) √((lam_sub + 1) / lam_dom)` and `lam_dom → ∞` vanishing for each
   fixed unit query `q` with `b = ‖(1 - P_dom) q‖ > 0`, and sharp retrieval iff `(z_a ⬝ᵥ q)² (lam_sub + 1) < b² lam_dom`
   with zero cross-fact interference on mixed queries `q = a • u_dom + b • h i`);
4. **(d) Dual Spine Rooting:**
   - **(d1)** arbitrary-`D` `MotherPrimitive` precision-bond bridge expressing `mahalInner`, `mahalNormSq`,
     and `mahalCos` directly through `mahalBondEnergy` on `procrustesBondCoupling : Coupling (Fin 2)`;
   - **(d2)** `D = 4` `SpineSU2.su2Flow` / `loheRHS` constrained spherical gradient weld for the isotropic
     prior `P_m = (onlineGram (ε₀ • 1) h m)⁻¹` at any site `i₀ : Fin N` of any symmetric `K : Coupling (Fin N)`;
   - **(d3)** `D = 4` `SpineSU2.su2Flow` / `loheRHS` weld directly coupling Part (c)'s two-subspace bath
     `G_m = onlineGram (twoSubspaceBath lam_dom lam_sub P_dom) h m` into the Burg flow for both
     `lam_sub ≤ lam_dom` and `lam_dom ≤ lam_sub`, with exact 3-projector Burg operator decomposition under
     Part (c)'s orthogonal sub-dominant insertions. -/
theorem symmetric_mahalanobis_online_insertion_budget_and_hub_suppression :
    -- (a) PosDef preservation, online Sherman-Morrison recursion & symmetric pullback invariance
    ((∀ {D : ℕ} (G₀ : Matrix (Fin D) (Fin D) ℝ) (h : ℕ → Fin D → ℝ),
        onlineGram G₀ h 0 = G₀ ∧
        ∀ k : ℕ, onlineGram G₀ h (k + 1) = onlineGram G₀ h k + Matrix.vecMulVec (h k) (h k)) ∧
     (∀ {D : ℕ} (ε₀ : ℝ) (h : ℕ → Fin D → ℝ) (m : ℕ),
        onlineGram (ε₀ • (1 : Matrix (Fin D) (Fin D) ℝ)) h m = causalGramSum ε₀ h m) ∧
     (∀ {D : ℕ} {G₀ : Matrix (Fin D) (Fin D) ℝ}, G₀.PosDef →
        ∀ (h : ℕ → Fin D → ℝ) (m : ℕ),
        let G_m := onlineGram G₀ h m
        G_m.PosDef ∧
        (∀ k : ℕ, (onlineGram G₀ h (k + 1))⁻¹ = smUpdate (onlineGram G₀ h k)⁻¹ (h k)) ∧
        (∃ W_m : Matrix (Fin D) (Fin D) ℝ, W_mᵀ = W_m ∧ W_m.PosDef ∧ W_m * W_m = G_m⁻¹) ∧
        (∀ W_m : Matrix (Fin D) (Fin D) ℝ, W_mᵀ * W_m = G_m⁻¹ →
          ∀ (x y : Fin D → ℝ), unitCos (W_m *ᵥ x) (W_m *ᵥ y) = mahalCos G_m x y) ∧
        (∀ v : Fin D → ℝ, v ≠ 0 →
          mahalCos G_m v v = 1 ∧
          (∀ W_m : Matrix (Fin D) (Fin D) ℝ, W_mᵀ * W_m = G_m⁻¹ →
            unitCos (W_m *ᵥ v) (W_m *ᵥ v) = 1) ∧
          (∀ x : Fin D → ℝ, x ≠ 0 → (∀ α : ℝ, 0 < α → x ≠ α • v) →
            mahalCos G_m x v < 1)))) ∧
    -- (b) Exact Sherman-Morrison log-det information-gain telescoping
    (∀ {D : ℕ} {G₀ : Matrix (Fin D) (Fin D) ℝ}, G₀.PosDef →
        ∀ (h : ℕ → Fin D → ℝ) (m : ℕ),
        0 < Matrix.det (onlineGram G₀ h m) ∧
        ∑ k ∈ Finset.range m,
          Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k))
          = Real.log (Matrix.det (onlineGram G₀ h m)) - Real.log (Matrix.det G₀) ∧
        (∀ k : ℕ,
          0 ≤ Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k)) ∧
          (0 < Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k)) ↔ h k ≠ 0)) ∧
        Real.log (Matrix.det G₀) ≤ Real.log (Matrix.det (onlineGram G₀ h m)) ∧
        (Real.log (Matrix.det G₀) < Real.log (Matrix.det (onlineGram G₀ h m)) ↔
          ∃ k : ℕ, k < m ∧ h k ≠ 0)) ∧
    -- (c) Two-subspace bath + m pairwise-orthogonal sub-dominant unit insertions
    (∀ {D m : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}, IsOrthProj P_dom →
        ∀ {lam_sub : ℝ}, 0 < lam_sub →
        ∀ (h : ℕ → Fin D → ℝ),
          (∀ i : ℕ, i < m → (1 - P_dom) *ᵥ h i = h i) →
          (∀ i : ℕ, i < m → ∀ j : ℕ, j < m →
            dotProduct (h i) (h j) = if i = j then 1 else 0) →
          (∀ {lam_dom : ℝ}, 0 < lam_dom →
            let G₀ := twoSubspaceBath lam_dom lam_sub P_dom
            let G_m := onlineGram G₀ h m
            let P_ins := insertedProj h m
            let P_rem := 1 - P_dom - P_ins
            IsOrthProj P_ins ∧ IsOrthProj P_rem ∧
            P_dom * P_ins = 0 ∧ P_dom * P_rem = 0 ∧ P_ins * P_rem = 0 ∧
            G_m = lam_dom • P_dom + (lam_sub + 1) • P_ins + lam_sub • P_rem ∧
            G_m⁻¹ = (1 / lam_dom) • P_dom + (1 / (lam_sub + 1)) • P_ins + (1 / lam_sub) • P_rem ∧
            (∀ i : ℕ, i < m →
              G_m *ᵥ h i = (lam_sub + 1) • h i ∧
              G_m⁻¹ *ᵥ h i = (1 / (lam_sub + 1)) • h i) ∧
            (∀ i : ℕ, i < m → ∀ j : ℕ, j < m →
              mahalCos G_m (h i) (h j) = if i = j then 1 else 0) ∧
            (∀ k : ℕ, k < m →
              dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k) = 1 / lam_sub) ∧
            Real.log (Matrix.det G_m) - Real.log (Matrix.det G₀)
              = (m : ℝ) * Real.log (1 + 1 / lam_sub) ∧
            (∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
              (∀ i : ℕ, i < m →
                mahalCos G_m z_a (h i) = 0 ∧
                mahalCos G_m z_a (z_a + h i) / mahalCos G_m (h i) (z_a + h i)
                  = Real.sqrt ((lam_sub + 1) / lam_dom) ∧
                (mahalCos G_m z_a (z_a + h i) / mahalCos G_m (h i) (z_a + h i) < 1 ↔
                  lam_sub + 1 < lam_dom)) ∧
              (∀ q : Fin D → ℝ, dotProduct q q = 1 → (1 - P_dom) *ᵥ q ≠ 0 →
                let a := euclidNorm (P_dom *ᵥ q)
                let b := euclidNorm ((1 - P_dom) *ᵥ q)
                |mahalCos G_m z_a q|
                  ≤ |dotProduct z_a q| / Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) ∧
                |mahalCos G_m z_a q|
                  ≤ (|dotProduct z_a q| / b) * Real.sqrt ((lam_sub + 1) / lam_dom) ∧
                (lam_sub + 1 < lam_dom → dotProduct z_a q ≠ 0 →
                  |mahalCos G_m z_a q| < |dotProduct z_a q|)) ∧
              (∀ (i : ℕ) (u_dom : Fin D → ℝ) (a b : ℝ),
                i < m → P_dom *ᵥ u_dom = u_dom → dotProduct u_dom u_dom = 1 →
                0 < a → 0 < b → a ^ 2 + b ^ 2 = 1 →
                let q := a • u_dom + b • h i
                mahalCos G_m z_a q
                  = dotProduct z_a q / Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) ∧
                mahalCos G_m (h i) q
                  = b / Real.sqrt (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom)) ∧
                (∀ j : ℕ, j < m → j ≠ i → mahalCos G_m (h j) q = 0) ∧
                (|mahalCos G_m z_a q| < mahalCos G_m (h i) q ↔
                  (dotProduct z_a q) ^ 2 * (lam_sub + 1) < b ^ 2 * lam_dom)))) ∧
          (∀ (z_a q : Fin D → ℝ), P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
            dotProduct q q = 1 → (1 - P_dom) *ᵥ q ≠ 0 →
            Filter.Tendsto
              (fun lam_d : ℝ => mahalCos (onlineGram (twoSubspaceBath lam_d lam_sub P_dom) h m) z_a q)
              Filter.atTop (nhds 0))) ∧
    -- (d) Dual Spine Rooting (MotherPrimitive mahalCos bridge & D = 4 isotropic + two-subspace SpineSU2 welds)
    ((∀ {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ) (x y : Fin D → ℝ),
        mahalBondEnergy G x y = -mahalInner G x y ∧
        mahalInner G x y = -mahalBondEnergy G x y ∧
        mahalNormSq G x = -mahalBondEnergy G x x ∧
        mahalCos G x y =
          (-mahalBondEnergy G x y) /
            (Real.sqrt (-mahalBondEnergy G x x) * Real.sqrt (-mahalBondEnergy G y y))) ∧
     (∀ {N : ℕ} (K : Coupling (Fin N)) (α ε₀ : ℝ), 0 < ε₀ →
        ∀ (h : ℕ → Fin 4 → ℝ) (m : ℕ) (q : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q i‖ = 1)
          (i₀ : Fin N), (∀ j : Fin N, K i₀ j = K j i₀) →
        let G_m := onlineGram (ε₀ • (1 : Matrix (Fin 4) (Fin 4) ℝ)) h m
        let G_hist := insertedProj h m
        let P_m := G_m⁻¹
        let f : ℍ → ℝ :=
          fun x =>
            -(1 / 2 : ℝ) *
                ZeroNNFrontier.frobInner (Matrix.of (Spine.Kr K))
                  (SpectralLoheNystrom.innerGram (Function.update q i₀ x)) -
              ((α * ε₀) / 2) * inner ℝ x (quatMatApply P_m x)
        let g : ℍ :=
          -(∑ j : Fin N, Spine.Kr K i₀ j • q j) - (α * ε₀) • quatMatApply P_m (q i₀)
        G_hist.PosSemidef ∧
        G_m = G_hist + ε₀ • 1 ∧
        P_m.PosDef ∧
        HasGradientAt f g (q i₀) ∧
        InnerProductSpace.IsConstrainedGradientFor f (q i₀)
          (InnerProductSpace.projTangent (q i₀) g) ∧
        (∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q i₀) t →
          Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
            SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
              Quaternion.toMatrixℂ ((2 : ℝ) •
                loheRHS (q i₀) (α • quatMatApply (G_hist * P_m) (q i₀))))) ∧
     -- (d3) Direct D = 4 SpineSU2 / loheRHS weld for Part (c)'s twoSubspaceBath + m insertions
     ((∀ {N : ℕ} (K : Coupling (Fin N)) (α : ℝ)
          {P_dom : Matrix (Fin 4) (Fin 4) ℝ}, IsOrthProj P_dom →
        ∀ {lam_dom lam_sub : ℝ}, 0 < lam_sub → lam_sub ≤ lam_dom →
        ∀ (h : ℕ → Fin 4 → ℝ) (m : ℕ) (q : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q i‖ = 1)
          (i₀ : Fin N), (∀ j : Fin N, K i₀ j = K j i₀) →
        let G₀ := twoSubspaceBath lam_dom lam_sub P_dom
        let G_m := onlineGram G₀ h m
        let G_eff := insertedProj h m + (lam_dom - lam_sub) • P_dom
        let P_m := G_m⁻¹
        let f : ℍ → ℝ :=
          fun x =>
            -(1 / 2 : ℝ) *
                ZeroNNFrontier.frobInner (Matrix.of (Spine.Kr K))
                  (SpectralLoheNystrom.innerGram (Function.update q i₀ x)) -
              ((α * lam_sub) / 2) * inner ℝ x (quatMatApply P_m x)
        let g : ℍ :=
          -(∑ j : Fin N, Spine.Kr K i₀ j • q j) - (α * lam_sub) • quatMatApply P_m (q i₀)
        G_eff.PosSemidef ∧
        G_m = G_eff + lam_sub • 1 ∧
        P_m.PosDef ∧
        HasGradientAt f g (q i₀) ∧
        InnerProductSpace.IsConstrainedGradientFor f (q i₀)
          (InnerProductSpace.projTangent (q i₀) g) ∧
        (∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q i₀) t →
          Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
            SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
              Quaternion.toMatrixℂ ((2 : ℝ) •
                loheRHS (q i₀) (α • quatMatApply (G_eff * P_m) (q i₀)))) ∧
        ((∀ i : ℕ, i < m → (1 - P_dom) *ᵥ h i = h i) →
         (∀ i : ℕ, i < m → ∀ j : ℕ, j < m → dotProduct (h i) (h j) = if i = j then 1 else 0) →
          G_eff * P_m =
            ((lam_dom - lam_sub) / lam_dom) • P_dom + (1 / (lam_sub + 1)) • insertedProj h m)) ∧
      (∀ {N : ℕ} (K : Coupling (Fin N)) (α : ℝ)
          {P_dom : Matrix (Fin 4) (Fin 4) ℝ}, IsOrthProj P_dom →
        ∀ {lam_dom lam_sub : ℝ}, 0 < lam_dom → lam_dom ≤ lam_sub →
        ∀ (h : ℕ → Fin 4 → ℝ) (m : ℕ) (q : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q i‖ = 1)
          (i₀ : Fin N), (∀ j : Fin N, K i₀ j = K j i₀) →
        let G₀ := twoSubspaceBath lam_dom lam_sub P_dom
        let G_m := onlineGram G₀ h m
        let G_eff := insertedProj h m + (lam_sub - lam_dom) • (1 - P_dom)
        let P_m := G_m⁻¹
        let f : ℍ → ℝ :=
          fun x =>
            -(1 / 2 : ℝ) *
                ZeroNNFrontier.frobInner (Matrix.of (Spine.Kr K))
                  (SpectralLoheNystrom.innerGram (Function.update q i₀ x)) -
              ((α * lam_dom) / 2) * inner ℝ x (quatMatApply P_m x)
        let g : ℍ :=
          -(∑ j : Fin N, Spine.Kr K i₀ j • q j) - (α * lam_dom) • quatMatApply P_m (q i₀)
        G_eff.PosSemidef ∧
        G_m = G_eff + lam_dom • 1 ∧
        P_m.PosDef ∧
        HasGradientAt f g (q i₀) ∧
        InnerProductSpace.IsConstrainedGradientFor f (q i₀)
          (InnerProductSpace.projTangent (q i₀) g) ∧
        (∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q i₀) t →
          Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
            SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
              Quaternion.toMatrixℂ ((2 : ℝ) •
                loheRHS (q i₀) (α • quatMatApply (G_eff * P_m) (q i₀)))) ∧
        ((∀ i : ℕ, i < m → (1 - P_dom) *ᵥ h i = h i) →
         (∀ i : ℕ, i < m → ∀ j : ℕ, j < m → dotProduct (h i) (h j) = if i = j then 1 else 0) →
          G_eff * P_m =
            ((lam_sub - lam_dom + 1) / (lam_sub + 1)) • insertedProj h m +
            ((lam_sub - lam_dom) / lam_sub) • (1 - P_dom - insertedProj h m))))) := by
  obtain ⟨_, ⟨h14a_pull, _, _⟩⟩ := asymmetric_whitening_metric_collapse_and_symmetric_rescue
  refine ⟨⟨?_, ?_, ?_⟩, ?_, ?_, ⟨?_, ?_, ⟨?_, ?_⟩⟩⟩
  · -- (a1) Base and step identities for onlineGram
    intro D G₀ h
    exact ⟨onlineGram_zero G₀ h, onlineGram_succ G₀ h⟩
  · -- (a2) Definitional identification with CausalBurgSM.causalGramSum
    intro D ε₀ h m
    rfl
  · -- (a3) PosDef preservation, SM recursion & symmetric Mahalanobis pullback invariance
    intro D G₀ hG₀ h m
    dsimp only
    have hGm_pd : (onlineGram G₀ h m).PosDef := onlineGram_posDef hG₀ h m
    obtain ⟨hW_ex, hW_pull, hcs⟩ := h14a_pull (onlineGram G₀ h m) hGm_pd
    refine ⟨hGm_pd, fun k => ?_, hW_ex, fun W_m hW x y => (hW_pull W_m hW x y).2.2,
      fun v hv_ne => ?_⟩
    · rw [onlineGram_succ]
      exact (shermanMorrison_rankOne_inv (onlineGram_posDef hG₀ h k) (h k)).2.2.1
    · have hself : mahalCos (onlineGram G₀ h m) v v = 1 :=
        (hcs v v hv_ne hv_ne).2.2.2.1.mpr ⟨1, one_pos, by simp⟩
      refine ⟨hself, fun W_m hW => by rw [(hW_pull W_m hW v v).2.2, hself],
        fun x hx hnc => ?_⟩
      have hlt := (hcs x v hx hv_ne).2.2.2.2.2 hnc
      rwa [hself] at hlt
  · -- (b) Exact Sherman-Morrison log-det telescoping
    intro D G₀ hG₀ h m
    have hpd_all : ∀ k : ℕ, (onlineGram G₀ h k).PosDef := fun k => onlineGram_posDef hG₀ h k
    have htele : ∀ n : ℕ,
        ∑ k ∈ Finset.range n,
          Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k))
          = Real.log (Matrix.det (onlineGram G₀ h n)) - Real.log (Matrix.det G₀) := by
      intro n
      induction n with
      | zero => rw [Finset.sum_range_zero, onlineGram_zero, sub_self]
      | succ k ih =>
        rw [Finset.sum_range_succ, ih, onlineGram_succ,
          matrix_determinant_lemma_rankOne (hpd_all k) (h k)]
        have hdet_pos : 0 < Matrix.det (onlineGram G₀ h k) := (hpd_all k).det_pos
        have hden_pos : 0 < 1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k) :=
          (shermanMorrison_denom_ge_one (hpd_all k) (h k)).2.1
        rw [Real.log_mul hdet_pos.ne' hden_pos.ne']
        ring
    have hterm : ∀ k : ℕ,
        0 ≤ Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k)) ∧
        (0 < Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k)) ↔ h k ≠ 0) := by
      intro k
      obtain ⟨hge1, _, hgt1⟩ := shermanMorrison_denom_ge_one (hpd_all k) (h k)
      refine ⟨Real.log_nonneg hge1, ⟨fun hpos h0 => ?_, fun hne => Real.log_pos (hgt1 hne)⟩⟩
      rw [h0, Matrix.mulVec_zero, dotProduct_zero, add_zero, Real.log_one] at hpos
      exact lt_irrefl 0 hpos
    have hsum_nn : 0 ≤ ∑ k ∈ Finset.range m,
        Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k)) :=
      Finset.sum_nonneg fun k _ => (hterm k).1
    have hle : Real.log (Matrix.det G₀) ≤ Real.log (Matrix.det (onlineGram G₀ h m)) := by
      linarith [htele m]
    have hstrict_iff : Real.log (Matrix.det G₀) < Real.log (Matrix.det (onlineGram G₀ h m)) ↔
        ∃ k : ℕ, k < m ∧ h k ≠ 0 := by
      rw [← sub_pos, ← htele m]
      constructor
      · intro hpos
        by_contra hno
        push Not at hno
        have hsum0 : ∑ k ∈ Finset.range m,
            Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k)) = 0 := by
          refine Finset.sum_eq_zero fun k hk => ?_
          rw [hno k (Finset.mem_range.mp hk), Matrix.mulVec_zero, dotProduct_zero, add_zero,
            Real.log_one]
        linarith
      · rintro ⟨k, hk, hne⟩
        have hlt := Finset.sum_lt_sum (s := Finset.range m)
          (f := fun _ => (0 : ℝ))
          (g := fun j => Real.log (1 + dotProduct (h j) ((onlineGram G₀ h j)⁻¹ *ᵥ h j)))
          (fun j _ => (hterm j).1)
          ⟨k, Finset.mem_range.mpr hk, (hterm k).2.mpr hne⟩
        simpa using hlt
    exact ⟨(hpd_all m).det_pos, htele m, hterm, hle, hstrict_iff⟩
  · -- (c) Two-subspace spectral bath + m pairwise-orthogonal sub-dominant unit insertions
    intro D m P_dom hP lam_sub hls h hsub horth
    have hdom_zero : ∀ i < m, P_dom *ᵥ h i = 0 := by
      intro i hi
      have h1 := hsub i hi
      rw [Matrix.sub_mulVec, Matrix.one_mulVec] at h1
      ext r
      have hr := congrFun h1 r
      simp only [Pi.sub_apply] at hr
      simp only [Pi.zero_apply]
      linarith
    have hmain : ∀ {lam_dom : ℝ}, 0 < lam_dom →
        let G₀ := twoSubspaceBath lam_dom lam_sub P_dom
        let G_m := onlineGram G₀ h m
        let P_ins := insertedProj h m
        let P_rem := 1 - P_dom - P_ins
        IsOrthProj P_ins ∧ IsOrthProj P_rem ∧
        P_dom * P_ins = 0 ∧ P_dom * P_rem = 0 ∧ P_ins * P_rem = 0 ∧
        G_m = lam_dom • P_dom + (lam_sub + 1) • P_ins + lam_sub • P_rem ∧
        G_m⁻¹ = (1 / lam_dom) • P_dom + (1 / (lam_sub + 1)) • P_ins + (1 / lam_sub) • P_rem ∧
        (∀ i : ℕ, i < m →
          G_m *ᵥ h i = (lam_sub + 1) • h i ∧
          G_m⁻¹ *ᵥ h i = (1 / (lam_sub + 1)) • h i) ∧
        (∀ i : ℕ, i < m → ∀ j : ℕ, j < m →
          mahalCos G_m (h i) (h j) = if i = j then 1 else 0) ∧
        (∀ k : ℕ, k < m →
          dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k) = 1 / lam_sub) ∧
        Real.log (Matrix.det G_m) - Real.log (Matrix.det G₀)
          = (m : ℝ) * Real.log (1 + 1 / lam_sub) ∧
        (∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
          (∀ i : ℕ, i < m →
            mahalCos G_m z_a (h i) = 0 ∧
            mahalCos G_m z_a (z_a + h i) / mahalCos G_m (h i) (z_a + h i)
              = Real.sqrt ((lam_sub + 1) / lam_dom) ∧
            (mahalCos G_m z_a (z_a + h i) / mahalCos G_m (h i) (z_a + h i) < 1 ↔
              lam_sub + 1 < lam_dom)) ∧
          (∀ q : Fin D → ℝ, dotProduct q q = 1 → (1 - P_dom) *ᵥ q ≠ 0 →
            let a := euclidNorm (P_dom *ᵥ q)
            let b := euclidNorm ((1 - P_dom) *ᵥ q)
            |mahalCos G_m z_a q|
              ≤ |dotProduct z_a q| / Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) ∧
            |mahalCos G_m z_a q|
              ≤ (|dotProduct z_a q| / b) * Real.sqrt ((lam_sub + 1) / lam_dom) ∧
            (lam_sub + 1 < lam_dom → dotProduct z_a q ≠ 0 →
              |mahalCos G_m z_a q| < |dotProduct z_a q|)) ∧
          (∀ (i : ℕ) (u_dom : Fin D → ℝ) (a b : ℝ),
            i < m → P_dom *ᵥ u_dom = u_dom → dotProduct u_dom u_dom = 1 →
            0 < a → 0 < b → a ^ 2 + b ^ 2 = 1 →
            let q := a • u_dom + b • h i
            mahalCos G_m z_a q
              = dotProduct z_a q / Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) ∧
            mahalCos G_m (h i) q
              = b / Real.sqrt (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom)) ∧
            (∀ j : ℕ, j < m → j ≠ i → mahalCos G_m (h j) q = 0) ∧
            (|mahalCos G_m z_a q| < mahalCos G_m (h i) q ↔
              (dotProduct z_a q) ^ 2 * (lam_sub + 1) < b ^ 2 * lam_dom))) := by
      intro lam_dom hld
      dsimp only
      set G₀ := twoSubspaceBath lam_dom lam_sub P_dom
      set G_m := onlineGram G₀ h m
      set P_ins := insertedProj h m
      set P_rem := 1 - P_dom - P_ins
      have hls1 : 0 < lam_sub + 1 := by linarith
      obtain ⟨hPins, hPrem, hdi, hid, hdr, hrd, hir, hri⟩ :=
        insertedProj_orthProj_and_decomp hP hsub horth
      obtain ⟨hGm_eq, hGminv_eq⟩ := threeSubspace_gram_and_inv hP hld hls hsub horth
      have hPins_hi : ∀ i < m, P_ins *ᵥ h i = h i := by
        intro i hi
        dsimp only [P_ins, insertedProj]
        rw [Matrix.sum_mulVec, Finset.sum_eq_single i]
        · rw [vecMulVec_mulVec_local, horth i hi i hi, if_pos rfl, one_smul]
        · intro j hj hji
          rw [vecMulVec_mulVec_local, horth j (Finset.mem_range.mp hj) i hi, if_neg hji, zero_smul]
        · intro him; exact absurd (Finset.mem_range.mpr hi) him
      have hPrem_hi : ∀ i < m, P_rem *ᵥ h i = 0 := by
        intro i hi
        dsimp only [P_rem]
        rw [Matrix.sub_mulVec, Matrix.sub_mulVec, Matrix.one_mulVec, hdom_zero i hi,
          hPins_hi i hi, sub_zero, sub_self]
      have heig_hi : ∀ i < m,
          G_m *ᵥ h i = (lam_sub + 1) • h i ∧ G_m⁻¹ *ᵥ h i = (1 / (lam_sub + 1)) • h i := by
        intro i hi
        refine ⟨?_, ?_⟩
        · dsimp only [G_m, G₀]
          rw [hGm_eq, Matrix.add_mulVec, Matrix.add_mulVec, Matrix.smul_mulVec,
            Matrix.smul_mulVec, Matrix.smul_mulVec, hdom_zero i hi, hPins_hi i hi,
            hPrem_hi i hi, smul_zero, smul_zero, zero_add, add_zero]
        · dsimp only [G_m, G₀]
          rw [hGminv_eq, Matrix.add_mulVec, Matrix.add_mulVec, Matrix.smul_mulVec,
            Matrix.smul_mulVec, Matrix.smul_mulVec, hdom_zero i hi, hPins_hi i hi,
            hPrem_hi i hi, smul_zero, smul_zero, zero_add, add_zero]
      have hhi_normSq : ∀ i < m, mahalNormSq G_m (h i) = 1 / (lam_sub + 1) := by
        intro i hi
        unfold mahalNormSq mahalInner
        rw [(heig_hi i hi).2, dotProduct_smul, smul_eq_mul, horth i hi i hi, if_pos rfl, mul_one]
      have hhi_cos : ∀ i < m, ∀ j < m, mahalCos G_m (h i) (h j) = if i = j then 1 else 0 := by
        intro i hi j hj
        unfold mahalCos mahalNorm
        rw [hhi_normSq i hi, hhi_normSq j hj]
        have hinner : mahalInner G_m (h i) (h j) = (1 / (lam_sub + 1)) * (if i = j then 1 else 0) := by
          unfold mahalInner
          rw [(heig_hi j hj).2, dotProduct_smul, smul_eq_mul, horth i hi j hj]
        rw [hinner, ← sq, Real.sq_sqrt (div_nonneg zero_le_one (le_of_lt hls1))]
        have hne : (1 / (lam_sub + 1)) ≠ 0 := div_ne_zero one_ne_zero hls1.ne'
        split_ifs
        · field_simp [hne]
        · simp
      have hstep_innov : ∀ k < m, dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k) = 1 / lam_sub := by
        intro k hk
        have hsub_k : ∀ i < k, (1 - P_dom) *ᵥ h i = h i := fun i hi => hsub i (lt_trans hi hk)
        have horth_k : ∀ i < k, ∀ j < k, dotProduct (h i) (h j) = if i = j then 1 else 0 :=
          fun i hi j hj => horth i (lt_trans hi hk) j (lt_trans hj hk)
        have hGk_inv := (threeSubspace_gram_and_inv hP hld hls hsub_k horth_k).2
        have hPins_k_zero : insertedProj h k *ᵥ h k = 0 := by
          unfold insertedProj
          rw [Matrix.sum_mulVec]
          refine Finset.sum_eq_zero fun j hj => ?_
          have hjlt : j < k := Finset.mem_range.mp hj
          rw [vecMulVec_mulVec_local, horth j (lt_trans hjlt hk) k hk, if_neg hjlt.ne, zero_smul]
        have hPrem_k_eq : (1 - P_dom - insertedProj h k) *ᵥ h k = h k := by
          rw [Matrix.sub_mulVec, Matrix.sub_mulVec, Matrix.one_mulVec, hdom_zero k hk,
            hPins_k_zero, sub_zero, sub_zero]
        have hinv_hk : (onlineGram G₀ h k)⁻¹ *ᵥ h k = (1 / lam_sub) • h k := by
          rw [hGk_inv, Matrix.add_mulVec, Matrix.add_mulVec, Matrix.smul_mulVec,
            Matrix.smul_mulVec, Matrix.smul_mulVec, hdom_zero k hk, hPins_k_zero, hPrem_k_eq,
            smul_zero, smul_zero, zero_add, zero_add]
        rw [hinv_hk, dotProduct_smul, smul_eq_mul, horth k hk k hk, if_pos rfl, mul_one]
      have hG0_pd : G₀.PosDef :=
        (asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP hld hls).1
      have hlogdet_lin : Real.log (Matrix.det G_m) - Real.log (Matrix.det G₀)
          = (m : ℝ) * Real.log (1 + 1 / lam_sub) := by
        have htele : ∑ k ∈ Finset.range m,
            Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k))
            = Real.log (Matrix.det G_m) - Real.log (Matrix.det G₀) := by
          have hpd_all : ∀ k : ℕ, (onlineGram G₀ h k).PosDef := fun k => onlineGram_posDef hG0_pd h k
          have hind : ∀ n : ℕ, ∑ k ∈ Finset.range n,
              Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k))
              = Real.log (Matrix.det (onlineGram G₀ h n)) - Real.log (Matrix.det G₀) := by
            intro n
            induction n with
            | zero => rw [Finset.sum_range_zero, onlineGram_zero, sub_self]
            | succ k ih =>
              rw [Finset.sum_range_succ, ih, onlineGram_succ,
                matrix_determinant_lemma_rankOne (hpd_all k) (h k)]
              have hdp := (hpd_all k).det_pos
              have hdenp := (shermanMorrison_denom_ge_one (hpd_all k) (h k)).2.1
              rw [Real.log_mul hdp.ne' hdenp.ne']; ring
          exact hind m
        rw [← htele]
        have hsum_const : ∑ k ∈ Finset.range m,
            Real.log (1 + dotProduct (h k) ((onlineGram G₀ h k)⁻¹ *ᵥ h k))
            = ∑ _k ∈ Finset.range m, Real.log (1 + 1 / lam_sub) := by
          refine Finset.sum_congr rfl fun k hk => ?_
          rw [hstep_innov k (Finset.mem_range.mp hk)]
        rw [hsum_const, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
      -- Helper: orthogonal dot-product splits across P_dom, P_ins, P_rem
      have horth_dot : ∀ A B : Matrix (Fin D) (Fin D) ℝ, Aᵀ = A → A * B = 0 →
          ∀ u v : Fin D → ℝ, dotProduct (A *ᵥ u) (B *ᵥ v) = 0 := by
        intro A B hAT hAB u v
        calc dotProduct (A *ᵥ u) (B *ᵥ v)
            = dotProduct u (Aᵀ *ᵥ (B *ᵥ v)) := (dotProduct_mulVec_transpose_left_local A u _).symm
          _ = dotProduct u ((A * B) *ᵥ v) := by rw [hAT, Matrix.mulVec_mulVec]
          _ = 0 := by rw [hAB, Matrix.zero_mulVec, dotProduct_zero]
      have hdecomp_vec : ∀ v : Fin D → ℝ, P_dom *ᵥ v + P_ins *ᵥ v + P_rem *ᵥ v = v := by
        intro v
        rw [← Matrix.add_mulVec, ← Matrix.add_mulVec]
        have h1 : P_dom + P_ins + P_rem = 1 := by dsimp only [P_rem]; abel
        rw [h1, Matrix.one_mulVec]
      have hnormSq_split : ∀ q : Fin D → ℝ,
          mahalNormSq G_m q =
            (1 / lam_dom) * dotProduct (P_dom *ᵥ q) (P_dom *ᵥ q) +
            (1 / (lam_sub + 1)) * dotProduct (P_ins *ᵥ q) (P_ins *ᵥ q) +
            (1 / lam_sub) * dotProduct (P_rem *ᵥ q) (P_rem *ᵥ q) := by
        intro q
        unfold mahalNormSq mahalInner
        dsimp only [G_m, G₀]
        rw [hGminv_eq, Matrix.add_mulVec, Matrix.add_mulVec, Matrix.smul_mulVec,
          Matrix.smul_mulVec, Matrix.smul_mulVec]
        conv_lhs => arg 1; rw [← hdecomp_vec q]
        have h01 := horth_dot P_dom P_ins hP.1 hdi q q
        have h02 := horth_dot P_dom P_rem hP.1 hdr q q
        have h12 := horth_dot P_ins P_rem hPins.1 hir q q
        have h10 : dotProduct (P_ins *ᵥ q) (P_dom *ᵥ q) = 0 := by rw [dotProduct_comm, h01]
        have h20 : dotProduct (P_rem *ᵥ q) (P_dom *ᵥ q) = 0 := by rw [dotProduct_comm, h02]
        have h21 : dotProduct (P_rem *ᵥ q) (P_ins *ᵥ q) = 0 := by rw [dotProduct_comm, h12]
        rw [add_dotProduct, add_dotProduct, dotProduct_add, dotProduct_add, dotProduct_add,
          dotProduct_add, dotProduct_add, dotProduct_add]
        simp only [dotProduct_smul, smul_eq_mul]
        dsimp only [P_ins, P_rem] at h01 h02 h12 h10 h20 h21 ⊢
        rw [h01, h02, h12, h10, h20, h21]
        ring
      have hsub_split : ∀ q : Fin D → ℝ,
          dotProduct ((1 - P_dom) *ᵥ q) ((1 - P_dom) *ᵥ q)
            = dotProduct (P_ins *ᵥ q) (P_ins *ᵥ q) + dotProduct (P_rem *ᵥ q) (P_rem *ᵥ q) := by
        intro q
        have hsum_sub : P_ins *ᵥ q + P_rem *ᵥ q = (1 - P_dom) *ᵥ q := by
          rw [← Matrix.add_mulVec]; congr 1; dsimp only [P_rem]; abel
        rw [← hsum_sub, add_dotProduct, dotProduct_add, dotProduct_add]
        have h12 := horth_dot P_ins P_rem hPins.1 hir q q
        have h21 : dotProduct (P_rem *ᵥ q) (P_ins *ᵥ q) = 0 := by rw [dotProduct_comm, h12]
        rw [h12, h21]; ring
      have hGminv_dom : ∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a →
          G_m⁻¹ *ᵥ z_a = (1 / lam_dom) • z_a := by
        intro z_a hza
        have hins0 : P_ins *ᵥ z_a = 0 := by
          rw [← hza, Matrix.mulVec_mulVec, hid, Matrix.zero_mulVec]
        have hrem0 : P_rem *ᵥ z_a = 0 := by
          rw [← hza, Matrix.mulVec_mulVec, hrd, Matrix.zero_mulVec]
        rw [hGminv_eq, Matrix.add_mulVec, Matrix.add_mulVec, Matrix.smul_mulVec,
          Matrix.smul_mulVec, Matrix.smul_mulVec, hza, hins0, hrem0, smul_zero, smul_zero,
          add_zero, add_zero]
      have hGm_symm : (G_m⁻¹)ᵀ = G_m⁻¹ := by
        rw [hGminv_eq, Matrix.transpose_add, Matrix.transpose_add, Matrix.transpose_smul,
          Matrix.transpose_smul, Matrix.transpose_smul, hP.1, hPins.1, hPrem.1]
      have hinner_za : ∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → ∀ v : Fin D → ℝ,
          mahalInner G_m z_a v = (1 / lam_dom) * dotProduct z_a v := by
        intro z_a hza v
        unfold mahalInner
        calc dotProduct z_a (G_m⁻¹ *ᵥ v)
            = dotProduct z_a ((G_m⁻¹)ᵀ *ᵥ v) := by rw [hGm_symm]
          _ = dotProduct (G_m⁻¹ *ᵥ z_a) v := dotProduct_mulVec_transpose_left_local G_m⁻¹ z_a v
          _ = (1 / lam_dom) * dotProduct z_a v := by rw [hGminv_dom z_a hza, smul_dotProduct, smul_eq_mul]
      refine ⟨hPins, hPrem, hdi, hdr, hir, hGm_eq, hGminv_eq, heig_hi, hhi_cos, hstep_innov,
        hlogdet_lin, ?_⟩
      -- Dominant distractor hub suppression
      intro z_a hza_dom hza_unit
      have hza_normSq : mahalNormSq G_m z_a = 1 / lam_dom := by
        unfold mahalNormSq
        rw [hinner_za z_a hza_dom z_a, hza_unit, mul_one]
      have hza_dot_hi : ∀ i < m, dotProduct z_a (h i) = 0 := by
        intro i hi
        calc dotProduct z_a (h i)
            = dotProduct (P_dom *ᵥ z_a) (h i) := by rw [hza_dom]
          _ = dotProduct z_a (P_domᵀ *ᵥ h i) := (dotProduct_mulVec_transpose_left_local P_dom z_a _).symm
          _ = 0 := by rw [hP.1, hdom_zero i hi, dotProduct_zero]
      refine ⟨?_, ?_, ?_⟩
      · -- Pure query h i and balanced query z_a + h i
        intro i hi
        have hcos0 : mahalCos G_m z_a (h i) = 0 := by
          unfold mahalCos
          rw [hinner_za z_a hza_dom (h i), hza_dot_hi i hi, mul_zero, zero_div]
        have hbal_norm_pos : 0 < mahalNorm G_m (z_a + h i) := by
          have hne : z_a + h i ≠ 0 := by
            intro h0
            have hdot := congrArg (dotProduct z_a) h0
            rw [dotProduct_add, hza_unit, hza_dot_hi i hi, dotProduct_zero] at hdot
            norm_num at hdot
          have hGm_pd := onlineGram_posDef hG0_pd h m
          exact (h14a_pull G_m hGm_pd).2.2 (z_a + h i) (z_a + h i) hne hne |>.1
        have hratio : mahalCos G_m z_a (z_a + h i) / mahalCos G_m (h i) (z_a + h i)
            = Real.sqrt ((lam_sub + 1) / lam_dom) := by
          have hin_za : mahalInner G_m z_a (z_a + h i) = 1 / lam_dom := by
            rw [hinner_za z_a hza_dom (z_a + h i), dotProduct_add, hza_unit, hza_dot_hi i hi,
              add_zero, mul_one]
          have hin_hi : mahalInner G_m (h i) (z_a + h i) = 1 / (lam_sub + 1) := by
            unfold mahalInner
            rw [Matrix.mulVec_add, hGminv_dom z_a hza_dom, (heig_hi i hi).2, dotProduct_add,
              dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
              dotProduct_comm (h i) z_a, hza_dot_hi i hi, horth i hi i hi, if_pos rfl]
            ring
          unfold mahalCos mahalNorm
          rw [hin_za, hin_hi, hza_normSq, hhi_normSq i hi]
          have h1 : Real.sqrt (1 / lam_dom) = 1 / Real.sqrt lam_dom := by
            rw [Real.sqrt_div zero_le_one, Real.sqrt_one]
          have h2 : Real.sqrt (1 / (lam_sub + 1)) = 1 / Real.sqrt (lam_sub + 1) := by
            rw [Real.sqrt_div zero_le_one, Real.sqrt_one]
          have h3 : Real.sqrt ((lam_sub + 1) / lam_dom) = Real.sqrt (lam_sub + 1) / Real.sqrt lam_dom :=
            Real.sqrt_div (le_of_lt hls1) lam_dom
          have hsd : 0 < Real.sqrt lam_dom := Real.sqrt_pos.mpr hld
          have hss : 0 < Real.sqrt (lam_sub + 1) := Real.sqrt_pos.mpr hls1
          have hbal_ne : Real.sqrt (mahalNormSq G_m (z_a + h i)) ≠ 0 := hbal_norm_pos.ne'
          rw [h1, h2, h3]
          field_simp [hld.ne', hls1.ne', hsd.ne', hss.ne', hbal_ne]
          rw [Real.sq_sqrt (le_of_lt hld), Real.sq_sqrt (le_of_lt hls1)]
        have hlt1_iff : mahalCos G_m z_a (z_a + h i) / mahalCos G_m (h i) (z_a + h i) < 1 ↔
            lam_sub + 1 < lam_dom := by
          rw [hratio]
          have hdiv_nn : 0 ≤ (lam_sub + 1) / lam_dom := div_nonneg (le_of_lt hls1) (le_of_lt hld)
          have hsqrt1 : Real.sqrt ((lam_sub + 1) / lam_dom) < 1 ↔ (lam_sub + 1) / lam_dom < 1 := by
            simpa [Real.sqrt_one] using Real.sqrt_lt_sqrt_iff (y := (1 : ℝ)) hdiv_nn
          rw [hsqrt1, div_lt_one hld]
        exact ⟨hcos0, hratio, hlt1_iff⟩
      · -- General unit query q with (1 - P_dom) *ᵥ q ≠ 0
        intro q hq hq_sub
        set a := euclidNorm (P_dom *ᵥ q)
        set b := euclidNorm ((1 - P_dom) *ᵥ q)
        have hb_pos : 0 < b := (euclidNorm_pos_iff_local _).mpr hq_sub
        have ha2 : a ^ 2 = dotProduct (P_dom *ᵥ q) (P_dom *ᵥ q) := euclidNorm_sq _
        have hb2 : b ^ 2 = dotProduct ((1 - P_dom) *ᵥ q) ((1 - P_dom) *ᵥ q) := euclidNorm_sq _
        have hab1 : a ^ 2 + b ^ 2 = 1 := by
          rw [ha2, hb2]
          have hsplit : dotProduct q q = dotProduct (P_dom *ᵥ q) (P_dom *ᵥ q) +
              dotProduct ((1 - P_dom) *ᵥ q) ((1 - P_dom) *ᵥ q) := by
            have h1 : P_dom *ᵥ q + (1 - P_dom) *ᵥ q = q := by
              rw [← Matrix.add_mulVec, add_sub_cancel, Matrix.one_mulVec]
            conv_lhs => rw [← h1]
            have horth_c : dotProduct (P_dom *ᵥ q) ((1 - P_dom) *ᵥ q) = 0 :=
              horth_dot P_dom (1 - P_dom) hP.1 (by rw [Matrix.mul_sub, Matrix.mul_one, hP.2, sub_self]) q q
            rw [add_dotProduct, dotProduct_add, dotProduct_add, horth_c,
              dotProduct_comm ((1 - P_dom) *ᵥ q) (P_dom *ᵥ q), horth_c]
            ring
          linarith
        have hq_normSq_ge : (1 / lam_dom) * (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2)
            ≤ mahalNormSq G_m q := by
          rw [hnormSq_split q]
          have hinv_le : 1 / (lam_sub + 1) ≤ 1 / lam_sub :=
            one_div_le_one_div_of_le hls (by linarith)
          have hrem_nn := dotProduct_self_nonneg (P_rem *ᵥ q)
          have hsub_ge : (1 / (lam_sub + 1)) * b ^ 2 ≤
              (1 / (lam_sub + 1)) * dotProduct (P_ins *ᵥ q) (P_ins *ᵥ q) +
              (1 / lam_sub) * dotProduct (P_rem *ᵥ q) (P_rem *ᵥ q) := by
            rw [hb2, hsub_split q, mul_add]
            exact add_le_add le_rfl (mul_le_mul_of_nonneg_right hinv_le hrem_nn)
          have hlhs : (1 / lam_dom) * (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2)
              = (1 / lam_dom) * a ^ 2 + (1 / (lam_sub + 1)) * b ^ 2 := by
            field_simp [hld.ne', hls1.ne']
          rw [hlhs, ha2]
          linarith
        have hrad_pos : 0 < a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2 := by positivity
        have hprod_ge : (1 / lam_dom) * Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2)
            ≤ mahalNorm G_m z_a * mahalNorm G_m q := by
          unfold mahalNorm
          rw [hza_normSq]
          have hsq : Real.sqrt ((1 / lam_dom) * (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2))
              ≤ Real.sqrt (mahalNormSq G_m q) := Real.sqrt_le_sqrt hq_normSq_ge
          rw [Real.sqrt_mul (div_nonneg zero_le_one (le_of_lt hld))] at hsq
          have hmul := mul_le_mul_of_nonneg_left hsq (Real.sqrt_nonneg (1 / lam_dom))
          rw [← mul_assoc, ← sq, Real.sq_sqrt (div_nonneg zero_le_one (le_of_lt hld))] at hmul
          exact hmul
        have hbd1 : |mahalCos G_m z_a q| ≤
            |dotProduct z_a q| / Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) := by
          unfold mahalCos
          rw [hinner_za z_a hza_dom q, abs_div, abs_mul, abs_of_pos (div_pos one_pos hld)]
          have hprod_pos : 0 < mahalNorm G_m z_a * mahalNorm G_m q :=
            lt_of_lt_of_le (mul_pos (div_pos one_pos hld) (Real.sqrt_pos.mpr hrad_pos)) hprod_ge
          rw [abs_of_pos hprod_pos]
          have h1 : (1 / lam_dom) * |dotProduct z_a q| / (mahalNorm G_m z_a * mahalNorm G_m q)
              ≤ (1 / lam_dom) * |dotProduct z_a q| /
                ((1 / lam_dom) * Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2)) :=
            div_le_div_of_nonneg_left (mul_nonneg (div_nonneg zero_le_one (le_of_lt hld)) (abs_nonneg _))
              (mul_pos (div_pos one_pos hld) (Real.sqrt_pos.mpr hrad_pos)) hprod_ge
          have hcancel : (1 / lam_dom) * |dotProduct z_a q| /
              ((1 / lam_dom) * Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2))
              = |dotProduct z_a q| / Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) := by
            field_simp [hld.ne', (Real.sqrt_pos.mpr hrad_pos).ne']
          linarith
        have hbd2 : |mahalCos G_m z_a q| ≤
            (|dotProduct z_a q| / b) * Real.sqrt ((lam_sub + 1) / lam_dom) := by
          have hrad_ge : Real.sqrt ((lam_dom / (lam_sub + 1)) * b ^ 2)
              ≤ Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) :=
            Real.sqrt_le_sqrt (by linarith [sq_nonneg a])
          have hr_pos : 0 < Real.sqrt ((lam_dom / (lam_sub + 1)) * b ^ 2) :=
            Real.sqrt_pos.mpr (by positivity)
          have hdiv := div_le_div_of_nonneg_left (abs_nonneg (dotProduct z_a q)) hr_pos hrad_ge
          have heq_r : |dotProduct z_a q| / Real.sqrt ((lam_dom / (lam_sub + 1)) * b ^ 2)
              = (|dotProduct z_a q| / b) * Real.sqrt ((lam_sub + 1) / lam_dom) := by
            rw [Real.sqrt_mul (div_nonneg (le_of_lt hld) (le_of_lt hls1)),
              Real.sqrt_sq (le_of_lt hb_pos),
              Real.sqrt_div (le_of_lt hld), Real.sqrt_div (le_of_lt hls1)]
            have hsd : 0 < Real.sqrt lam_dom := Real.sqrt_pos.mpr hld
            have hss : 0 < Real.sqrt (lam_sub + 1) := Real.sqrt_pos.mpr hls1
            field_simp [hb_pos.ne', hsd.ne', hss.ne']
          linarith
        refine ⟨hbd1, hbd2, fun hsup hc_ne => ?_⟩
        have hrad_gt1 : 1 < a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2 := by
          have hk1 : 1 < lam_dom / (lam_sub + 1) := (one_lt_div hls1).mpr hsup
          nlinarith [sq_pos_of_pos hb_pos]
        have hsqrt_gt1 : 1 < Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) := by
          conv_lhs => rw [← Real.sqrt_one]
          exact Real.sqrt_lt_sqrt zero_le_one hrad_gt1
        exact lt_of_le_of_lt hbd1 (div_lt_self (abs_pos.mpr hc_ne) hsqrt_gt1)
      · -- Exact mixed query q = a • u_dom + b • h i
        intro i u_dom a b hi hu_dom hu_unit ha hb hab1
        set q := a • u_dom + b • h i
        have hu_ins : P_ins *ᵥ u_dom = 0 := by
          rw [← hu_dom, Matrix.mulVec_mulVec, hid, Matrix.zero_mulVec]
        have hu_rem : P_rem *ᵥ u_dom = 0 := by
          rw [← hu_dom, Matrix.mulVec_mulVec, hrd, Matrix.zero_mulVec]
        have hq_dom : P_dom *ᵥ q = a • u_dom := by
          dsimp only [q]
          rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul, hu_dom, hdom_zero i hi,
            smul_zero, add_zero]
        have hq_ins : P_ins *ᵥ q = b • h i := by
          dsimp only [q]
          rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul, hu_ins, hPins_hi i hi,
            smul_zero, zero_add]
        have hq_rem : P_rem *ᵥ q = 0 := by
          dsimp only [q]
          rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul, hu_rem, hPrem_hi i hi,
            smul_zero, smul_zero, add_zero]
        have hq_normSq : mahalNormSq G_m q = (1 / lam_dom) * (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) := by
          rw [hnormSq_split q, hq_dom, hq_ins, hq_rem, dotProduct_zero, mul_zero, add_zero,
            dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
            smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
            hu_unit, horth i hi i hi, if_pos rfl]
          field_simp [hld.ne', hls1.ne']
        have hrad1_pos : 0 < a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2 := by positivity
        have hrad2_pos : 0 < b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom) := by positivity
        have hcos_za : mahalCos G_m z_a q
            = dotProduct z_a q / Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2) := by
          unfold mahalCos mahalNorm
          rw [hinner_za z_a hza_dom q, hza_normSq, hq_normSq,
            Real.sqrt_mul (div_nonneg zero_le_one (le_of_lt hld)),
            ← mul_assoc, ← sq, Real.sq_sqrt (div_nonneg zero_le_one (le_of_lt hld))]
          have hne1 : (1 / lam_dom) ≠ 0 := div_ne_zero one_ne_zero hld.ne'
          field_simp [hne1, (Real.sqrt_pos.mpr hrad1_pos).ne']
        have hu_dot_hj : ∀ j < m, dotProduct u_dom (h j) = 0 := by
          intro j hj
          calc dotProduct u_dom (h j)
              = dotProduct (P_dom *ᵥ u_dom) (h j) := by rw [hu_dom]
            _ = dotProduct u_dom (P_domᵀ *ᵥ h j) := (dotProduct_mulVec_transpose_left_local P_dom u_dom _).symm
            _ = 0 := by rw [hP.1, hdom_zero j hj, dotProduct_zero]
        have hinner_hj : ∀ j < m, mahalInner G_m (h j) q
            = if j = i then (1 / (lam_sub + 1)) * b else 0 := by
          intro j hj
          unfold mahalInner
          have h1 : dotProduct (h j) (G_m⁻¹ *ᵥ q) = dotProduct (G_m⁻¹ *ᵥ h j) q := by
            calc dotProduct (h j) (G_m⁻¹ *ᵥ q)
                = dotProduct (h j) ((G_m⁻¹)ᵀ *ᵥ q) := by rw [hGm_symm]
              _ = dotProduct (G_m⁻¹ *ᵥ h j) q := dotProduct_mulVec_transpose_left_local G_m⁻¹ (h j) q
          rw [h1, (heig_hi j hj).2, smul_dotProduct, smul_eq_mul]
          dsimp only [q]
          rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
            dotProduct_comm (h j) u_dom, hu_dot_hj j hj, mul_zero, zero_add, horth j hj i hi]
          split_ifs <;> ring
        have hcos_hi : mahalCos G_m (h i) q
            = b / Real.sqrt (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom)) := by
          unfold mahalCos mahalNorm
          rw [hinner_hj i hi, if_pos rfl, hhi_normSq i hi]
          have hq_rew : mahalNormSq G_m q
              = (1 / (lam_sub + 1)) * (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom)) := by
            rw [hq_normSq]; field_simp [hld.ne', hls1.ne']; ring
          rw [hq_rew, Real.sqrt_mul (div_nonneg zero_le_one (le_of_lt hls1)),
            ← mul_assoc, ← sq, Real.sq_sqrt (div_nonneg zero_le_one (le_of_lt hls1))]
          have hne1 : (1 / (lam_sub + 1)) ≠ 0 := div_ne_zero one_ne_zero hls1.ne'
          field_simp [hne1, (Real.sqrt_pos.mpr hrad2_pos).ne']
        have hzero_other : ∀ j < m, j ≠ i → mahalCos G_m (h j) q = 0 := by
          intro j hj hji
          unfold mahalCos
          rw [hinner_hj j hj, if_neg hji, zero_div]
        have hvict_iff : |mahalCos G_m z_a q| < mahalCos G_m (h i) q ↔
            (dotProduct z_a q) ^ 2 * (lam_sub + 1) < b ^ 2 * lam_dom := by
          rw [hcos_za, hcos_hi, abs_div, abs_of_pos (Real.sqrt_pos.mpr hrad1_pos)]
          have hrel_rad : Real.sqrt (a ^ 2 + (lam_dom / (lam_sub + 1)) * b ^ 2)
              = Real.sqrt (lam_dom / (lam_sub + 1)) *
                  Real.sqrt (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom)) := by
            rw [← Real.sqrt_mul (div_nonneg (le_of_lt hld) (le_of_lt hls1))]
            congr 1
            field_simp [hld.ne', hls1.ne']
            ring
          rw [hrel_rad, div_lt_div_iff₀
            (mul_pos (Real.sqrt_pos.mpr (div_pos hld hls1)) (Real.sqrt_pos.mpr hrad2_pos))
            (Real.sqrt_pos.mpr hrad2_pos)]
          have hcancel : |dotProduct z_a q| * Real.sqrt (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom))
              < b * (Real.sqrt (lam_dom / (lam_sub + 1)) *
                  Real.sqrt (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom))) ↔
              |dotProduct z_a q| < b * Real.sqrt (lam_dom / (lam_sub + 1)) := by
            have hpos := Real.sqrt_pos.mpr hrad2_pos
            constructor
            · intro hlt
              have := (mul_lt_mul_iff_left₀ hpos).mp (by linarith :
                |dotProduct z_a q| * Real.sqrt (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom)) <
                (b * Real.sqrt (lam_dom / (lam_sub + 1))) *
                  Real.sqrt (b ^ 2 + a ^ 2 * ((lam_sub + 1) / lam_dom)))
              exact this
            · intro hlt
              have := (mul_lt_mul_iff_left₀ hpos).mpr hlt
              linarith
          rw [hcancel]
          have hnn1 : 0 ≤ |dotProduct z_a q| := abs_nonneg _
          have hnn2 : 0 ≤ b * Real.sqrt (lam_dom / (lam_sub + 1)) :=
            mul_nonneg (le_of_lt hb) (Real.sqrt_nonneg _)
          rw [← sq_lt_sq₀ hnn1 hnn2, sq_abs, mul_pow,
            Real.sq_sqrt (div_nonneg (le_of_lt hld) (le_of_lt hls1)),
            mul_div_assoc', lt_div_iff₀ hls1]
        exact ⟨hcos_za, hcos_hi, hzero_other, hvict_iff⟩
    refine ⟨fun hld => hmain hld, ?_⟩
    -- Asymptotic hub vanishing as lam_dom → ∞
    intro z_a q hza_dom hza_unit hq hq_sub
    set b := euclidNorm ((1 - P_dom) *ᵥ q)
    have hb_pos : 0 < b := (euclidNorm_pos_iff_local _).mpr hq_sub
    have hls1 : 0 < lam_sub + 1 := by linarith
    have hinv_zero : Filter.Tendsto (fun lam_d : ℝ => (lam_sub + 1) / lam_d) Filter.atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop Filter.tendsto_id
    have hsqrt_zero : Filter.Tendsto (fun lam_d : ℝ => Real.sqrt ((lam_sub + 1) / lam_d))
        Filter.atTop (nhds 0) := by
      have h := (Real.continuous_sqrt.tendsto 0).comp hinv_zero
      simpa [Function.comp_def, Real.sqrt_zero] using h
    have hbound_zero : Filter.Tendsto
        (fun lam_d : ℝ => (|dotProduct z_a q| / b) * Real.sqrt ((lam_sub + 1) / lam_d))
        Filter.atTop (nhds 0) := by
      simpa using hsqrt_zero.const_mul (|dotProduct z_a q| / b)
    have hneg_zero : Filter.Tendsto
        (fun lam_d : ℝ => -((|dotProduct z_a q| / b) * Real.sqrt ((lam_sub + 1) / lam_d)))
        Filter.atTop (nhds 0) := by
      simpa using hbound_zero.neg
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hneg_zero hbound_zero ?_ ?_
    · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_d hld
      have hbd := ((hmain hld).2.2.2.2.2.2.2.2.2.2.2 z_a hza_dom hza_unit).2.1 q hq hq_sub |>.2.1
      exact (abs_le.mp hbd).1
    · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_d hld
      have hbd := ((hmain hld).2.2.2.2.2.2.2.2.2.2.2 z_a hza_dom hza_unit).2.1 q hq hq_sub |>.2.1
      exact (abs_le.mp hbd).2
  · -- (d1) Arbitrary-D MotherPrimitive precision-bond polarization & mahalCos expression
    intro D G x y
    have hxy : mahalBondEnergy G x y = -mahalInner G x y := by
      unfold mahalBondEnergy mahalInner
      exact motherEnergy_colVec_eq_neg_dotProduct G⁻¹ x y
    have hxx : mahalBondEnergy G x x = -mahalInner G x x := by
      unfold mahalBondEnergy mahalInner
      exact motherEnergy_colVec_eq_neg_dotProduct G⁻¹ x x
    have hyy : mahalBondEnergy G y y = -mahalInner G y y := by
      unfold mahalBondEnergy mahalInner
      exact motherEnergy_colVec_eq_neg_dotProduct G⁻¹ y y
    refine ⟨hxy, by linarith, by unfold mahalNormSq; linarith, ?_⟩
    unfold mahalCos mahalNorm mahalNormSq
    rw [hxy, hxx, hyy, neg_neg, neg_neg, neg_neg]
  · -- (d2) D = 4 SpineSU2 / loheRHS online precision-flow weld (isotropic prior)
    intro N K α ε₀ hε₀ h m q hq i₀ hK
    dsimp only
    set G_hist : Matrix (Fin 4) (Fin 4) ℝ := insertedProj h m
    set G_m : Matrix (Fin 4) (Fin 4) ℝ := onlineGram (ε₀ • (1 : Matrix (Fin 4) (Fin 4) ℝ)) h m
    set P_m : Matrix (Fin 4) (Fin 4) ℝ := G_m⁻¹
    have hGhist_psd : G_hist.PosSemidef := insertedProj_posSemidef h m
    have hGm_eq : G_m = G_hist + ε₀ • (1 : Matrix (Fin 4) (Fin 4) ℝ) := by
      dsimp only [G_m, onlineGram, G_hist]; rw [add_comm]
    have hGm_pd : G_m.PosDef := onlineGram_posDef (Matrix.PosDef.one.smul hε₀) h m
    have hPm_pd : P_m.PosDef := hGm_pd.inv
    obtain ⟨hgrad, hcg, hflow⟩ :=
      causal_burg_quat_flow_eq_loheRHS_add_burg K α ε₀ hPm_pd q hq i₀ hK
    refine ⟨hGhist_psd, hGm_eq, hPm_pd, hgrad, hcg, fun t ht => ?_⟩
    exact (hflow t ht).2.2.2 G_hist hGhist_psd hε₀ (by rw [← hGm_eq])
  · -- (d3a) D = 4 twoSubspaceBath SpineSU2 / loheRHS weld (lam_sub ≤ lam_dom)
    intro N K α P_dom hP lam_dom lam_sub hls hle h m q hq i₀ hK
    dsimp only
    set G₀ := twoSubspaceBath lam_dom lam_sub P_dom
    set G_m := onlineGram G₀ h m
    set G_eff := insertedProj h m + (lam_dom - lam_sub) • P_dom
    set P_m := G_m⁻¹
    have hld : 0 < lam_dom := lt_of_lt_of_le hls hle
    have hGeff_psd : G_eff.PosSemidef :=
      (insertedProj_posSemidef h m).add ((isOrthProj_posSemidef hP).smul (sub_nonneg.mpr hle))
    have hGm_eq : G_m = G_eff + lam_sub • (1 : Matrix (Fin 4) (Fin 4) ℝ) := by
      dsimp only [G_m, onlineGram, G₀, twoSubspaceBath, G_eff]
      ext a b
      simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
      ring
    have hG0_pd : G₀.PosDef :=
      (asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP hld hls).1
    have hGm_pd : G_m.PosDef := onlineGram_posDef hG0_pd h m
    have hPm_pd : P_m.PosDef := hGm_pd.inv
    obtain ⟨hgrad, hcg, hflow⟩ :=
      causal_burg_quat_flow_eq_loheRHS_add_burg K α lam_sub hPm_pd q hq i₀ hK
    refine ⟨hGeff_psd, hGm_eq, hPm_pd, hgrad, hcg,
      fun t ht => (hflow t ht).2.2.2 G_eff hGeff_psd hls (by rw [← hGm_eq]),
      fun hsub horth => ?_⟩
    obtain ⟨hPins, _, hdi, hid, hdr, _, hir, _⟩ := insertedProj_orthProj_and_decomp hP hsub horth
    obtain ⟨_, hInv⟩ := threeSubspace_gram_and_inv hP hld hls hsub horth
    have hP2 : P_dom * P_dom = P_dom := hP.2
    have hI2 : insertedProj h m * insertedProj h m = insertedProj h m := hPins.2
    dsimp only [G_eff, P_m]
    rw [hInv, Matrix.add_mul, Matrix.mul_add, Matrix.mul_add, Matrix.mul_add, Matrix.mul_add]
    simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, hP2, hI2,
      hdi, hid, hdr, hir, smul_zero, add_zero, zero_add]
    have hc1 : (1 / lam_dom) * (lam_dom - lam_sub) = (lam_dom - lam_sub) / lam_dom := by ring
    rw [hc1, add_comm]
  · -- (d3b) D = 4 twoSubspaceBath SpineSU2 / loheRHS weld (lam_dom ≤ lam_sub)
    intro N K α P_dom hP lam_dom lam_sub hld hle h m q hq i₀ hK
    dsimp only
    set G₀ := twoSubspaceBath lam_dom lam_sub P_dom
    set G_m := onlineGram G₀ h m
    set G_eff := insertedProj h m + (lam_sub - lam_dom) • (1 - P_dom)
    set P_m := G_m⁻¹
    have hls : 0 < lam_sub := lt_of_lt_of_le hld hle
    have hGeff_psd : G_eff.PosSemidef :=
      (insertedProj_posSemidef h m).add
        ((isOrthProj_posSemidef (one_sub_isOrthProj hP)).smul (sub_nonneg.mpr hle))
    have hGm_eq : G_m = G_eff + lam_dom • (1 : Matrix (Fin 4) (Fin 4) ℝ) := by
      dsimp only [G_m, onlineGram, G₀, twoSubspaceBath, G_eff]
      ext a b
      simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
      ring
    have hG0_pd : G₀.PosDef :=
      (asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP hld hls).1
    have hGm_pd : G_m.PosDef := onlineGram_posDef hG0_pd h m
    have hPm_pd : P_m.PosDef := hGm_pd.inv
    obtain ⟨hgrad, hcg, hflow⟩ :=
      causal_burg_quat_flow_eq_loheRHS_add_burg K α lam_dom hPm_pd q hq i₀ hK
    refine ⟨hGeff_psd, hGm_eq, hPm_pd, hgrad, hcg,
      fun t ht => (hflow t ht).2.2.2 G_eff hGeff_psd hld (by rw [← hGm_eq]),
      fun hsub horth => ?_⟩
    obtain ⟨hPins, hPrem, hdi, hid, hdr, hrd, hir, hri⟩ :=
      insertedProj_orthProj_and_decomp hP hsub horth
    obtain ⟨_, hInv⟩ := threeSubspace_gram_and_inv hP hld hls hsub horth
    have hI2 : insertedProj h m * insertedProj h m = insertedProj h m := hPins.2
    have hR2 : (1 - P_dom - insertedProj h m) * (1 - P_dom - insertedProj h m) =
        1 - P_dom - insertedProj h m := hPrem.2
    have h1sub : (1 : Matrix (Fin 4) (Fin 4) ℝ) - P_dom =
        insertedProj h m + (1 - P_dom - insertedProj h m) := by abel
    dsimp only [G_eff, P_m]
    conv_lhs => rw [h1sub, hInv]
    rw [Matrix.add_mul, smul_add, Matrix.add_mul,
      Matrix.mul_add, Matrix.mul_add, Matrix.mul_add, Matrix.mul_add,
      Matrix.mul_add, Matrix.mul_add]
    simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, hI2, hR2,
      hid, hrd, hir, hri, smul_zero, add_zero, zero_add]
    ext a b
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    have hls1 : 0 < lam_sub + 1 := by linarith
    field_simp [hls.ne', hls1.ne']
    ring

end OnlineSymmetricMahalanobis

/-! ============================================================================
    SECTION 5 — CONCRETE CONSTRUCTIVE NON-VACUITY & SHARPNESS WITNESSES
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity & sharpness witness for **Theorem 1** (`unigram_cache_vs_geometric_context_separation`):
1. `V = 3, D = 2` in-topic bursty+novel stream (`p_base = ![1/2, 1/4, 1/4]`, `b = e₁ = ![0, 1]`,
   `u = ![e₀, e₁, e₁]`, `q_cache = ![0, 1, 0]`, `μ = ![0, 1/2, 1/2]`):
   - Bursty token `1` achieves positive cache gain `log(cacheMix) - log(p_base) > 0`;
   - Novel in-topic token `2` (`q_cache 2 = 0`) incurs exact cache penalty `Real.log (1/2) < 0`;
   - `geomContextEnergy b (u 2) = -1` and `E_align = 1/2`; because `u 2 = e₁` attains the non-degenerate
     vocabulary maximum alignment `1` (strictly exceeding `⟨b, u 0⟩ = 0`), Part (c)'s maximality clause
     guarantees `0 < log p_geom(β, 2) - log p_base(2)` for ALL `β > 0`, and at `β = 1`,
     `log p_geom 2 - log p_cache 2 > |Real.log (1/2)|`;
   - Mixed stream `μ` satisfies `1 < ∑ μ_v (q_cache v / p_geom v)` at `β = 1`, yielding a window
     `(0, lam₀)` on which `geomCacheMix` simultaneously strictly beats `p_base`, `p_geom`, and `cacheMix`.
2. Sharpness witness for Part (c)'s small-`β` vs. large-`β` boundary (`V = 3, D = 1`,
   `p_base = ![7/10, 1/5, 1/10]`, scores `s = ![0, 2, 10]`, `E_align = 7/5 < 2`):
   token `1` gains mass for small `β > 0` (`∃ β₀ > 0, ...`) YET loses mass at `β = 1`
   (`geomContextProb ... 1 < p_base 1`), proving above-mean alignment does NOT imply gain at every `β > 0`. -/
example :
    let p_base : Fin 3 → ℝ := ![1 / 2, 1 / 4, 1 / 4]
    let q_cache : Fin 3 → ℝ := ![0, 1, 0]
    let μ : Fin 3 → ℝ := ![0, 1 / 2, 1 / 2]
    let b : Fin 2 → ℝ := ![0, 1]
    let u : Fin 3 → Fin 2 → ℝ := ![![1, 0], ![0, 1], ![0, 1]]
    let p_s : Fin 3 → ℝ := ![7 / 10, 1 / 5, 1 / 10]
    let b1 : Fin 1 → ℝ := ![1]
    let u_s : Fin 3 → Fin 1 → ℝ := ![![0], ![2], ![10]]
    0 < Real.log (cacheMix p_base q_cache (1 / 2) 1) - Real.log (p_base 1) ∧
    Real.log (cacheMix p_base q_cache (1 / 2) 2) - Real.log (p_base 2) = Real.log (1 / 2) ∧
    geomContextEnergy b (u 2) = -1 ∧
    (∑ v : Fin 3, p_base v * dotProduct b (u v)) = 1 / 2 ∧
    (∀ β : ℝ, 0 < β → 0 < Real.log (geomContextProb p_base β b u 2) - Real.log (p_base 2)) ∧
    |Real.log (1 / 2)| <
      Real.log (geomContextProb p_base 1 b u 2) - Real.log (cacheMix p_base q_cache (1 / 2) 2) ∧
    (∃ lam₀ : ℝ, 0 < lam₀ ∧ lam₀ ≤ 1 ∧
      ∀ lam : ℝ, 0 < lam → lam < lam₀ →
        streamLL μ p_base < streamLL μ (geomCacheMix p_base q_cache lam 1 b u) ∧
        streamLL μ (geomContextProb p_base 1 b u) < streamLL μ (geomCacheMix p_base q_cache lam 1 b u) ∧
        streamLL μ (cacheMix p_base q_cache lam) < streamLL μ (geomCacheMix p_base q_cache lam 1 b u)) ∧
    (∑ v : Fin 3, p_s v * dotProduct b1 (u_s v)) = 7 / 5 ∧
    (∃ β₀ : ℝ, 0 < β₀ ∧ ∀ β : ℝ, 0 < β → β < β₀ →
      p_s 1 < geomContextProb p_s β b1 u_s 1) ∧
    geomContextProb p_s 1 b1 u_s 1 < p_s 1 := by
  dsimp only
  set p_base : Fin 3 → ℝ := ![1 / 2, 1 / 4, 1 / 4]
  set q_cache : Fin 3 → ℝ := ![0, 1, 0]
  set μ : Fin 3 → ℝ := ![0, 1 / 2, 1 / 2]
  set b : Fin 2 → ℝ := ![0, 1]
  set u : Fin 3 → Fin 2 → ℝ := ![![1, 0], ![0, 1], ![0, 1]]
  obtain ⟨⟨hT1a, _⟩, hT1b, ⟨hT1c_en, hT1c⟩, hT1d⟩ := unigram_cache_vs_geometric_context_separation
  have hp_dist : IsPosProbDist p_base := by
    refine ⟨fun w => by fin_cases w <;> norm_num [p_base], ?_⟩
    simp [p_base, Fin.sum_univ_three]; norm_num
  have hq_dist : IsProbDist q_cache := by
    refine ⟨fun w => by fin_cases w <;> norm_num [q_cache], ?_⟩
    simp [q_cache, Fin.sum_univ_three]
  have hμ_dist : IsProbDist μ := by
    refine ⟨fun w => by fin_cases w <;> norm_num [μ], ?_⟩
    simp [μ, Fin.sum_univ_three]; norm_num
  have hbursty : 0 < Real.log (cacheMix p_base q_cache (1 / 2) 1) - Real.log (p_base 1) := by
    have h := (hT1a p_base q_cache (1 / 2) 1 (by norm_num) (by norm_num) (hp_dist.1 1) (hq_dist.1 1)).2.1
    exact h.mpr (by norm_num [p_base, q_cache])
  have hpen : Real.log (cacheMix p_base q_cache (1 / 2) 2) - Real.log (p_base 2) = Real.log (1 / 2) := by
    have h := (hT1b p_base q_cache (1 / 2) 2 (by norm_num) (by norm_num) (hp_dist.1 2) (by simp [q_cache])).2.1
    convert h using 2; norm_num
  have hen : geomContextEnergy b (u 2) = -1 := by
    rw [hT1c_en]; simp [b, u, dotProduct, Fin.sum_univ_two]
  have hdot : ∀ v : Fin 3, dotProduct b (u v) = if v = 0 then 0 else 1 := by
    intro v; fin_cases v <;> simp [b, u, dotProduct, Fin.sum_univ_two]
  obtain ⟨hall_β, _, _, _, _, hmax_β, hvict⟩ := hT1c p_base b u 2 hp_dist
  have hall_pos_β : ∀ β : ℝ, 0 < β → 0 < Real.log (geomContextProb p_base β b u 2) - Real.log (p_base 2) :=
    hmax_β (fun v => by fin_cases v <;> simp [hdot])
      ⟨0, by simp [hdot]⟩
  have hpg2_gt : p_base 2 < geomContextProb p_base 1 b u 2 := by
    have hlog := hall_pos_β 1 one_pos
    exact (Real.log_lt_log_iff (hp_dist.1 2) ((hall_β 1).2.1.1 2)).mp (sub_pos.mp hlog)
  have hbeat_cache : |Real.log (1 / 2)| <
      Real.log (geomContextProb p_base 1 b u 2) - Real.log (cacheMix p_base q_cache (1 / 2) 2) := by
    have h := (hvict q_cache (1 / 2) 1 (by norm_num) (by norm_num) (by simp [q_cache]) hpg2_gt).2
    have h12 : (1 - (1 / 2 : ℝ)) = 1 / 2 := by norm_num
    rwa [h12] at h
  -- Mixed stream triple dominance at β = 1
  have hZ1 : geomPartition p_base 1 b u = 1 / 2 + (1 / 2) * Real.exp 1 := by
    unfold geomPartition
    simp only [Fin.sum_univ_three, hT1c_en, hdot]
    simp [p_base]; ring
  have hpg1_eq : geomContextProb p_base 1 b u 1 = Real.exp 1 / (2 + 2 * Real.exp 1) := by
    unfold geomContextProb
    rw [hT1c_en, hdot 1, hZ1]
    have hpb1 : p_base 1 = 1 / 4 := by simp [p_base]
    have hif1 : (if (1 : Fin 3) = 0 then (0 : ℝ) else 1) = 1 := by simp
    rw [hpb1, hif1]
    have hne : (2 : ℝ) + 2 * Real.exp 1 ≠ 0 := by positivity
    have hne2 : (1 / 2 : ℝ) + 1 / 2 * Real.exp 1 ≠ 0 := by positivity
    simp only [neg_mul, neg_neg, one_mul]
    field_simp [hne, hne2]
    ring
  have hpg1_gt : p_base 1 < geomContextProb p_base 1 b u 1 := by
    rw [hpg1_eq]
    have hpb1 : p_base 1 = 1 / 4 := by simp [p_base]
    rw [hpb1, div_lt_div_iff₀ (by norm_num) (by positivity)]
    have he1 : (1 : ℝ) < Real.exp 1 := Real.one_lt_exp_iff.mpr one_pos
    linarith
  have hburst_cond : 1 < ∑ v : Fin 3, μ v * (q_cache v / geomContextProb p_base 1 b u v) := by
    rw [Fin.sum_univ_three]
    have hμ0 : μ 0 = 0 := by simp [μ]
    have hμ1 : μ 1 = 1 / 2 := by simp [μ]
    have hμ2 : μ 2 = 1 / 2 := by simp [μ]
    have hq0 : q_cache 0 = 0 := by simp [q_cache]
    have hq1 : q_cache 1 = 1 := by simp [q_cache]
    have hq2 : q_cache 2 = 0 := by simp [q_cache]
    rw [hμ0, hμ1, hμ2, hq1, hq2, hpg1_eq]
    have he_pos : 0 < Real.exp 1 := Real.exp_pos 1
    have heq : 0 * (q_cache 0 / geomContextProb p_base 1 b u 0) +
        (1 / 2 : ℝ) * (1 / (Real.exp 1 / (2 + 2 * Real.exp 1))) +
        (1 / 2 : ℝ) * (0 / geomContextProb p_base 1 b u 2)
        = 1 + 1 / Real.exp 1 := by
      field_simp [he_pos.ne']; ring
    rw [heq]
    linarith [div_pos one_pos he_pos]
  obtain ⟨_, _, _, _, _, _, htriple⟩ := hT1d p_base q_cache μ 1 b u hp_dist hq_dist hμ_dist
  have htrip_ex := htriple
    (fun v hv => by
      fin_cases v
      · simp [μ] at hv
      · exact le_of_lt hpg1_gt
      · exact le_of_lt hpg2_gt)
    ⟨2, by simp [μ], hpg2_gt⟩
    hburst_cond
  -- Sharpness witness for small-β vs large-β
  set p_s : Fin 3 → ℝ := ![7 / 10, 1 / 5, 1 / 10]
  set b1 : Fin 1 → ℝ := ![1]
  set u_s : Fin 3 → Fin 1 → ℝ := ![![0], ![2], ![10]]
  have hps_dist : IsPosProbDist p_s := by
    refine ⟨fun w => by fin_cases w <;> norm_num [p_s], ?_⟩
    simp [p_s, Fin.sum_univ_three]; norm_num
  have hdots : ∀ v : Fin 3, dotProduct b1 (u_s v) = ![0, 2, 10] v := by
    intro v; fin_cases v <;> simp [b1, u_s, dotProduct]
  obtain ⟨_, _, _, _, hsmall_iff, _, _⟩ := hT1c p_s b1 u_s 1 hps_dist
  have hsmall_ok : ∃ β₀ : ℝ, 0 < β₀ ∧ ∀ β : ℝ, 0 < β → β < β₀ →
      p_s 1 < geomContextProb p_s β b1 u_s 1 := by
    refine hsmall_iff.mpr ?_
    simp only [Fin.sum_univ_three, hdots, p_s, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
    norm_num
  have hlarge_fail : geomContextProb p_s 1 b1 u_s 1 < p_s 1 := by
    unfold geomContextProb
    have hZ_s : geomPartition p_s 1 b1 u_s = 7 / 10 + (1 / 5) * Real.exp 2 + (1 / 10) * Real.exp 10 := by
      unfold geomPartition
      simp only [Fin.sum_univ_three, hT1c_en, hdots, p_s, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val]
      simp
    rw [hT1c_en, hdots 1, hZ_s]
    have hZ_pos : 0 < 7 / 10 + (1 / 5) * Real.exp 2 + (1 / 10) * Real.exp 10 := by positivity
    rw [div_lt_iff₀ hZ_pos]
    have hps1_pos : 0 < p_s 1 := hps_dist.1 1
    have hexp_gap : Real.exp 2 < (1 / 10 : ℝ) * Real.exp 10 := by
      have h8 : (10 : ℝ) < Real.exp 8 := by
        have h1 := Real.add_one_lt_exp (by norm_num : (8 : ℝ) ≠ 0)
        have h2 : (1 + (4 : ℝ)) ^ 2 ≤ (Real.exp 4) ^ 2 := by
          have := Real.add_one_le_exp (4 : ℝ)
          nlinarith
        have he8 : Real.exp 8 = (Real.exp 4) ^ 2 := by
          rw [sq, ← Real.exp_add]; norm_num
        linarith
      have he10 : Real.exp 10 = Real.exp 2 * Real.exp 8 := by rw [← Real.exp_add]; norm_num
      rw [he10]
      nlinarith [Real.exp_pos 2]
    have hrew : -1 * -![(0 : ℝ), 2, 10] 1 = 2 := by norm_num
    rw [hrew]
    nlinarith [Real.exp_pos 2]
  have hE1 : (∑ v : Fin 3, p_base v * dotProduct b (u v)) = 1 / 2 := by
    simp only [Fin.sum_univ_three, hdot, p_base, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
    simp; norm_num
  have hEs : (∑ v : Fin 3, p_s v * dotProduct b1 (u_s v)) = 7 / 5 := by
    simp only [Fin.sum_univ_three, hdots, p_s, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
    norm_num
  exact ⟨hbursty, hpen, hen, hE1, hall_pos_β, hbeat_cache, htrip_ex, hEs, hsmall_ok, hlarge_fail⟩

/-- Non-vacuity & sharpness witness for **Theorem 2** (`slam_loop_closure_contraction_and_doorway_persistence`):
Doorway `[0, 4]`, `r_cut = 1/2`, `b_drift = 1/2` (`w₀ = 3`, `T_two = 3`, `T_rigid = 7`),
loop-closure parameters `γ = 1/2, η_max = 1/4, r_lm = 1/2` (`ε_inf = 1 < 3/2`, `w_eff = 1`):
- Part (a) two-sided thresholds:
  - Two-pass: at `T = 2 < T_two = 3`, `openLoopDrift (1/2) 2 < 3/2` and the doorway STILL transmits (`∃ k_off, 0 < ψ*(inl 1)` and positive flux at `h = 1/2`), while at `T = 3 = T_two`, `g ≡ 0` and `ψ*(inl 1) = 0` for EVERY `h > 0`;
  - Single-pass rigid-offset: at `T = 6 < T_rigid = 7`, the rigid doorway STILL transmits (`∃ k_off, 0 < ψ*(inl 1)` and positive flux at `h = 1/4`), while at `T = 7 = T_rigid`, `g_rig ≡ 0` and `ψ*(inl 1) = 0` for EVERY `h > 0` with no sign reversal;
- Part (b): exact trapping radius `ε_inf = 1`, non-constant linear fusion `δ_in k = (1/2)^k*(1/2) + (1 - (1/2)^k)*1`
  obeys `linearLoopClosureStep` and `ObeysLoopClosureBound` inside `|δ_in k| ≤ 1`, and exact attainment sequence
  `δ_rec` starting from `10` converges to `1`;
- Part (c1) & (c2): eternal transmission for ALL `k : ℕ` under time-varying `δ_in k` at the sharp grid boundary
  `h = 1/2 = w_eff / 2`, AND genuine closed-to-open recovery from `δ_rec 0 = 10` (explicitly blacked out at `k = 0`
  for EVERY `h > 0, k_off`) to eternal transmission for all `k ≥ K_rec` at `h = 1/4 < 1/2`. -/
example :
    let w₀ := effectiveDoorwayWidth 0 4 0 (1 / 2)
    let T_two := Nat.ceil (w₀ / (2 * (1 / 2)))
    let T_rigid := Nat.ceil ((doorwayWidth 0 4 - 1 / 2) / (1 / 2))
    let ε_inf := trappingRadius (1 / 2) (1 / 4) (1 / 2)
    let S : (Fin 2 ⊕ Fin 1) → ℝ := fun u => match u with | Sum.inl 0 => 1 | _ => 0
    let δ_in : ℕ → ℝ := fun k => (1 / 2 : ℝ) ^ k * (1 / 2) + (1 - (1 / 2 : ℝ) ^ k) * 1
    let δ_rec : ℕ → ℝ := fun k => (1 / 2 : ℝ) ^ k * 10 + (1 - (1 / 2 : ℝ) ^ k) * 1
    w₀ = 3 ∧ T_two = 3 ∧ T_rigid = 7 ∧ ε_inf = 1 ∧
    openLoopDrift (1 / 2) 2 < w₀ / 2 ∧
    (∃ k_off : ℤ,
      let g := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (openLoopDrift (1 / 2) 2))
        (driftedRight 4 (1 / 2) (-(openLoopDrift (1 / 2) 2))) 0 (1 / 2) k_off 1
      ∀ ψ_star, screenedLaplacian g 1 (fun _ => 1) ψ_star = S →
        0 < ψ_star (Sum.inl 1) ∧ 0 < bondFlux g ψ_star (Sum.inl 1) (Sum.inr 0)) ∧
    (∀ h : ℝ, 0 < h →
      let g := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (openLoopDrift (1 / 2) 3))
        (driftedRight 4 (1 / 2) (-(openLoopDrift (1 / 2) 3))) 0 h 0 1
      (∀ u v, g u v = 0) ∧
      ∀ ψ_star, screenedLaplacian g 1 (fun _ => 1) ψ_star = S → ψ_star (Sum.inl 1) = 0) ∧
    (∃ k_off : ℤ,
      let g_rig := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (openLoopDrift (1 / 2) 6))
        (driftedRight 4 (1 / 2) (openLoopDrift (1 / 2) 6)) 0 (1 / 4) k_off 1
      ∀ ψ_star, screenedLaplacian g_rig 1 (fun _ => 1) ψ_star = S →
        0 < ψ_star (Sum.inl 1) ∧ 0 < bondFlux g_rig ψ_star (Sum.inl 1) (Sum.inr 0)) ∧
    (∀ h : ℝ, 0 < h →
      let g_rig := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (openLoopDrift (1 / 2) 7))
        (driftedRight 4 (1 / 2) (openLoopDrift (1 / 2) 7)) 0 h 0 1
      (∀ u v, g_rig u v = 0) ∧
      ∀ ψ_star, screenedLaplacian g_rig 1 (fun _ => 1) ψ_star = S → ψ_star (Sum.inl 1) = 0) ∧
    (∀ k : ℕ, δ_in (k + 1) = linearLoopClosureStep (1 / 2) (δ_in k) (1 / 4) (1 / 2)) ∧
    ObeysLoopClosureBound (1 / 2) (1 / 4) (1 / 2) δ_in ∧
    (∀ k : ℕ, |δ_in k| ≤ ε_inf) ∧
    Filter.Tendsto δ_rec Filter.atTop (nhds 1) ∧
    (∃ k_off : ℤ, ∀ k : ℕ,
      let g_k := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (δ_in k)) (driftedRight 4 (1 / 2) (-(δ_in k))) 0 (1 / 2) k_off 1
      ∀ ψ_star, screenedLaplacian g_k 1 (fun _ => 1) ψ_star = S →
        0 < ψ_star (Sum.inl 1) ∧ 0 < bondFlux g_k ψ_star (Sum.inl 1) (Sum.inr 0)) ∧
    (∀ (h : ℝ) (k_off : ℤ), 0 < h →
      let g_0 := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (δ_rec 0)) (driftedRight 4 (1 / 2) (-(δ_rec 0))) 0 h k_off 1
      (∀ u v, g_0 u v = 0) ∧
      ∀ ψ_star, screenedLaplacian g_0 1 (fun _ => 1) ψ_star = S → ψ_star (Sum.inl 1) = 0) ∧
    (∃ (K_rec : ℕ) (k_off : ℤ), ∀ k : ℕ, K_rec ≤ k →
      let g_k := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (δ_rec k)) (driftedRight 4 (1 / 2) (-(δ_rec k))) 0 (1 / 4) k_off 1
      ∀ ψ_star, screenedLaplacian g_k 1 (fun _ => 1) ψ_star = S →
        0 < ψ_star (Sum.inl 1)) := by
  dsimp only
  obtain ⟨hT2a, hT2b, hT2c⟩ := slam_loop_closure_contraction_and_doorway_persistence
  have hw0 : effectiveDoorwayWidth 0 4 0 (1 / 2) = 3 := by
    unfold effectiveDoorwayWidth doorwayWidth; norm_num
  have hTtwo : Nat.ceil (effectiveDoorwayWidth 0 4 0 (1 / 2) / (2 * (1 / 2))) = 3 := by
    rw [hw0]; norm_num
  have hTrig : Nat.ceil ((doorwayWidth 0 4 - 1 / 2) / (1 / 2)) = 7 := by
    unfold doorwayWidth; norm_num
  have hεinf : trappingRadius (1 / 2) (1 / 4) (1 / 2) = 1 := by
    unfold trappingRadius; norm_num
  set S : (Fin 2 ⊕ Fin 1) → ℝ := fun u => match u with | Sum.inl 0 => 1 | _ => 0
  have hS_nn : ∀ u, 0 ≤ S u := fun u => by cases u with | inl r => fin_cases r <;> norm_num [S] | inr _ => norm_num [S]
  have hS0 : 0 < S (Sum.inl 0) := by norm_num [S]
  have hS1 : S (Sum.inl 1) = 0 := by rfl
  obtain ⟨_, _, _, _, _, htwo_open, htwo_blk, _, hrig_open, hrig_blk⟩ :=
    hT2a 0 4 (1 / 2) (1 / 2) (by norm_num) (by norm_num) (by rw [hw0]; norm_num)
  have htwo_T2 : ∃ k_off : ℤ,
      let g := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (openLoopDrift (1 / 2) 2))
        (driftedRight 4 (1 / 2) (-(openLoopDrift (1 / 2) 2))) 0 (1 / 2) k_off 1
      ∀ ψ_star, screenedLaplacian g 1 (fun _ => 1) ψ_star = S →
        0 < ψ_star (Sum.inl 1) ∧ 0 < bondFlux g ψ_star (Sum.inl 1) (Sum.inr 0) := by
    obtain ⟨_, hopen2⟩ := htwo_open 2 (by rw [hTtwo]; omega)
    obtain ⟨k_off, _, hfor⟩ := hopen2 1 le_rfl 0 (1 / 2) 1 1 (fun _ => 1) S
      (by norm_num) (by unfold effectiveDoorwayWidth doorwayWidth openLoopDrift; norm_num)
      (by norm_num) (by norm_num) (fun _ => by norm_num) hS_nn hS0
    refine ⟨k_off, fun ψ hψ => ?_⟩
    obtain ⟨hpos, hfl_fn⟩ := hfor ψ hψ
    obtain ⟨c, _, hfl⟩ := hfl_fn hS1
    fin_cases c
    exact ⟨hpos, hfl⟩
  have hrig_T6 : ∃ k_off : ℤ,
      let g_rig := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) (openLoopDrift (1 / 2) 6))
        (driftedRight 4 (1 / 2) (openLoopDrift (1 / 2) 6)) 0 (1 / 4) k_off 1
      ∀ ψ_star, screenedLaplacian g_rig 1 (fun _ => 1) ψ_star = S →
        0 < ψ_star (Sum.inl 1) ∧ 0 < bondFlux g_rig ψ_star (Sum.inl 1) (Sum.inr 0) := by
    obtain ⟨_, hopen6⟩ := hrig_open 6 (by rw [hTrig]; omega)
    obtain ⟨k_off, _, hfor⟩ := hopen6 1 le_rfl 0 (1 / 4) 1 1 (fun _ => 1) S
      (by norm_num) (by unfold rigidDriftedWidth doorwayWidth openLoopDrift; norm_num)
      (by norm_num) (by norm_num) (fun _ => by norm_num) hS_nn hS0
    refine ⟨k_off, fun ψ hψ => ?_⟩
    obtain ⟨hpos, hfl_fn⟩ := hfor ψ hψ
    obtain ⟨c, _, hfl⟩ := hfl_fn hS1
    fin_cases c
    exact ⟨hpos, hfl⟩
  have hrec0_blk : ∀ (h : ℝ) (k_off : ℤ), 0 < h →
      let g_0 := FiberBundleCurvatureAndScaling.rasterDoorwayCoupling 1
        (driftedLeft 0 (1 / 2) ((1 / 2 : ℝ) ^ 0 * 10 + (1 - (1 / 2 : ℝ) ^ 0) * 1))
        (driftedRight 4 (1 / 2) (-((1 / 2 : ℝ) ^ 0 * 10 + (1 - (1 / 2 : ℝ) ^ 0) * 1))) 0 h k_off 1
      (∀ u v, g_0 u v = 0) ∧
      ∀ ψ_star, screenedLaplacian g_0 1 (fun _ => 1) ψ_star = S → ψ_star (Sum.inl 1) = 0 := by
    intro h k_off hh
    have hval10 : ((1 / 2 : ℝ) ^ 0 * 10 + (1 - (1 / 2 : ℝ) ^ 0) * 1) = openLoopDrift (1 / 2) 20 := by
      unfold openLoopDrift; norm_num
    have hblk := (htwo_blk 20 (by rw [hTtwo]; omega)).2.2 1 0 h k_off 1 1 (fun _ => 1) S
      hh (by norm_num) (fun _ => by norm_num) hS1
    simpa only [hval10] using ⟨hblk.1, fun ψ hψ => (hblk.2.2 ψ hψ).1⟩
  obtain ⟨_, _, hlin_b, hinv_b, hexact_b⟩ :=
    hT2b (1 / 2) (1 / 4) (1 / 2) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  obtain ⟨_, _, _, hδ_obey, hδ_lim⟩ := hexact_b 10 (by norm_num)
  have h1m_half : (1 - (1 / 2 : ℝ)) = 1 / 2 := by norm_num
  have hδ_eq : (fun k : ℕ => (1 - (1 / 2 : ℝ)) ^ k * 10 + (1 - (1 - (1 / 2 : ℝ)) ^ k) * trappingRadius (1 / 2) (1 / 4) (1 / 2))
      = fun k : ℕ => (1 / 2 : ℝ) ^ k * 10 + (1 - (1 / 2 : ℝ) ^ k) * 1 := by
    funext k; rw [h1m_half, hεinf]
  rw [hδ_eq] at hδ_obey hδ_lim
  rw [hεinf] at hδ_lim
  set δ_in : ℕ → ℝ := fun k => (1 / 2 : ℝ) ^ k * (1 / 2) + (1 - (1 / 2 : ℝ) ^ k) * 1
  have hδ_in_lin : ∀ k : ℕ, δ_in (k + 1) = linearLoopClosureStep (1 / 2) (δ_in k) (1 / 4) (1 / 2) := by
    intro k; dsimp only [δ_in, linearLoopClosureStep]; rw [pow_succ']; ring
  have hδ_in_obey : ObeysLoopClosureBound (1 / 2) (1 / 4) (1 / 2) δ_in :=
    hlin_b δ_in (fun _ => 1 / 4) (fun _ => 1 / 2) hδ_in_lin
      (fun _ => by norm_num) (fun _ => by norm_num)
  have hδ_in_neg_obey : ObeysLoopClosureBound (1 / 2) (1 / 4) (1 / 2) (fun k => -(δ_in k)) := by
    intro k; dsimp only; rw [abs_neg, abs_neg]; exact hδ_in_obey k
  have hδ_in_ball : ∀ k : ℕ, |δ_in k| ≤ trappingRadius (1 / 2) (1 / 4) (1 / 2) :=
    (hinv_b δ_in hδ_in_obey).2.2.2.1 (by rw [hεinf]; dsimp only [δ_in]; norm_num)
  obtain ⟨_, hc1, hc2⟩ := hT2c 0 4 (1 / 2) (1 / 2) (1 / 4) (1 / 2)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by rw [hεinf]; unfold doorwayWidth; norm_num)
  have hweff1 : effectiveDoorwayWidth 0 4 (trappingRadius (1 / 2) (1 / 4) (1 / 2)) (1 / 2) = 1 := by
    rw [hεinf]; unfold effectiveDoorwayWidth doorwayWidth; norm_num
  obtain ⟨_, hc1_ex⟩ := hc1 1 0 (1 / 2) 1 1 (fun _ => 1) S δ_in (fun k => -(δ_in k))
    (by norm_num) (by rw [hweff1]) (by norm_num) (by norm_num) (fun _ => by norm_num)
    hS_nn hS0 hδ_in_obey hδ_in_neg_obey
    (by rw [hεinf]; dsimp only [δ_in]; norm_num) (by rw [hεinf]; dsimp only [δ_in]; norm_num)
  obtain ⟨k_off1, _, hk1_all⟩ := hc1_ex le_rfl
  have hneg_obey : ObeysLoopClosureBound (1 / 2) (1 / 4) (1 / 2)
      (fun k => -((1 / 2 : ℝ) ^ k * 10 + (1 - (1 / 2 : ℝ) ^ k) * 1)) := by
    intro k
    dsimp only
    rw [abs_neg, abs_neg]
    exact hδ_obey k
  obtain ⟨K_rec, k_off2, hrec_all⟩ := hc2 1 le_rfl 0 (1 / 4) 1 1 (fun _ => 1) S
    (fun k => (1 / 2 : ℝ) ^ k * 10 + (1 - (1 / 2 : ℝ) ^ k) * 1)
    (fun k => -((1 / 2 : ℝ) ^ k * 10 + (1 - (1 / 2 : ℝ) ^ k) * 1))
    (by norm_num) (by rw [hweff1]; norm_num) (by norm_num) (by norm_num) (fun _ => by norm_num)
    hS_nn hS0 hδ_obey hneg_obey
  refine ⟨hw0, hTtwo, hTrig, hεinf, by rw [hw0]; unfold openLoopDrift; norm_num,
    htwo_T2, fun h hh => ?_, hrig_T6, fun h hh => ?_,
    hδ_in_lin, hδ_in_obey, hδ_in_ball, hδ_lim,
    ⟨k_off1, fun k ψ hψ => ?_⟩, hrec0_blk,
    ⟨K_rec, k_off2, fun k hk ψ hψ => ((hrec_all k hk).2 ψ hψ).1⟩⟩
  · have hblk := (htwo_blk 3 (by rw [hTtwo])).2.2 1 0 h 0 1 1 (fun _ => 1) S
      hh (by norm_num) (fun _ => by norm_num) hS1
    exact ⟨hblk.1, fun ψ hψ => (hblk.2.2 ψ hψ).1⟩
  · have hblk := hrig_blk 7 (by rw [hTrig]) 1 0 h 0 1 1 (fun _ => 1) S
      hh (by norm_num) (fun _ => by norm_num) hS1
    exact ⟨hblk.1, fun ψ hψ => (hblk.2.2 ψ hψ).1⟩
  · obtain ⟨hpos, hflux_fn⟩ := (hk1_all k).2 ψ hψ
    obtain ⟨c, _, hfl⟩ := hflux_fn hS1
    fin_cases c
    exact ⟨hpos, hfl⟩

/-- Non-vacuity & sharpness witness for **Theorem 3**
(`multifloor_causal_portal_coherence_and_coupling_threshold`):
`D = 1, g₀ = 1, g₁ = 1, κ = 1, S_goal = 10`:
- Exact `portalGradSat = 5/6`, `portalGradHalf = 3/4`, `portalCritConductance = 9/8` at `σ_noise = 1/2`;
- Uncoupled `g_p = 0`: `zero_flux_and_component_decoupling_across_cut` forces Floor-0 blindness on ANY
  Floor-0-source-free source (exercised on non-canonical `![0, 0, 5, 10]` as well as `twoFloorSource 10`,
  where `ψ* 0 = 0, ψ* 1 = 0`, `ψ* 2 = 10/3, ψ* 3 = 20/3`);
- Half-saturation `g_p = 3/4`: exact `Δψ₀ = 5/12`, strict hierarchy `0 < ψ* 0 < ψ* 1 < ψ* 2 < ψ* 3 < 10`,
  strictly less than `g_p = 3` (`Δψ₀ = 2/3`) and strictly larger than `κ = 2`;
- Feasible noise `σ_noise = 1/2 < 5/6`: failing at `g_p = 1` (`10/21 < 1/2`), tying at `g_p = 9/8`
  (`1/2`), and surviving EVERY perturbation `|η 1 - η 0| ≤ 1/2` at `g_p = 2` (`20/33 > 1/2`);
- Infeasible noise `σ_noise = 1 ≥ 5/6`: fails for EVERY `g_p : NNReal`. -/
example :
    portalGradSat 1 1 1 10 = 5 / 6 ∧
    portalGradHalf 1 1 1 = 3 / 4 ∧
    portalCritConductance 1 1 1 1 10 (1 / 2) = 9 / 8 ∧
    (∀ ψ : Fin 4 → ℝ,
      screenedLaplacian (twoFloorPortalCoupling 1 1 0) 1 (fun _ => 1) ψ = ![0, 0, 5, 10] →
        ψ 0 = 0 ∧ ψ 1 = 0 ∧ bondFlux (twoFloorPortalCoupling 1 1 0) ψ 1 2 = 0) ∧
    twoFloorExactPotential 1 1 0 1 10 0 = 0 ∧
    twoFloorExactPotential 1 1 0 1 10 1 = 0 ∧
    twoFloorExactPotential 1 1 0 1 10 2 = 10 / 3 ∧
    twoFloorExactPotential 1 1 0 1 10 3 = 20 / 3 ∧
    twoFloorExactPotential 1 1 (3 / 4) 1 10 1 - twoFloorExactPotential 1 1 (3 / 4) 1 10 0 = 5 / 12 ∧
    0 < twoFloorExactPotential 1 1 (3 / 4) 1 10 0 ∧
    twoFloorExactPotential 1 1 (3 / 4) 1 10 0 < twoFloorExactPotential 1 1 (3 / 4) 1 10 1 ∧
    twoFloorExactPotential 1 1 (3 / 4) 1 10 1 < twoFloorExactPotential 1 1 (3 / 4) 1 10 2 ∧
    twoFloorExactPotential 1 1 (3 / 4) 1 10 2 < twoFloorExactPotential 1 1 (3 / 4) 1 10 3 ∧
    twoFloorExactPotential 1 1 (3 / 4) 1 10 3 < 10 ∧
    twoFloorExactPotential 1 1 (3 / 4) 1 10 1 - twoFloorExactPotential 1 1 (3 / 4) 1 10 0 <
      twoFloorExactPotential 1 1 3 1 10 1 - twoFloorExactPotential 1 1 3 1 10 0 ∧
    twoFloorExactPotential 1 1 3 1 10 1 - twoFloorExactPotential 1 1 3 1 10 0 = 2 / 3 ∧
    twoFloorExactPotential 1 1 (3 / 4) 2 10 1 - twoFloorExactPotential 1 1 (3 / 4) 2 10 0 <
      twoFloorExactPotential 1 1 (3 / 4) 1 10 1 - twoFloorExactPotential 1 1 (3 / 4) 1 10 0 ∧
    twoFloorExactPotential 1 1 (9 / 8) 1 10 1 - twoFloorExactPotential 1 1 (9 / 8) 1 10 0 = 1 / 2 ∧
    twoFloorExactPotential 1 1 1 1 10 1 - twoFloorExactPotential 1 1 1 1 10 0 = 10 / 21 ∧
    twoFloorExactPotential 1 1 1 1 10 1 - twoFloorExactPotential 1 1 1 1 10 0 < 1 / 2 ∧
    twoFloorExactPotential 1 1 2 1 10 1 - twoFloorExactPotential 1 1 2 1 10 0 = 20 / 33 ∧
    (∀ η : Fin 4 → ℝ, |η 1 - η 0| ≤ 1 / 2 →
      twoFloorExactPotential 1 1 2 1 10 0 + η 0 < twoFloorExactPotential 1 1 2 1 10 1 + η 1) ∧
    (∀ g_p : NNReal,
      twoFloorExactPotential 1 1 (g_p : ℝ) 1 10 1 - twoFloorExactPotential 1 1 (g_p : ℝ) 1 10 0 < 1) := by
  obtain ⟨hT3a, ⟨hT3b1, hT3b_gp, _, _, _, hT3b_κ, _⟩, hT3c⟩ :=
    multifloor_causal_portal_coherence_and_coupling_threshold 1 1 1 1 10
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hc1 : (1 : ℝ) * ((1 : NNReal) : ℝ) = 1 := by norm_num
  have hsat : portalGradSat 1 1 1 10 = 5 / 6 := by unfold portalGradSat; norm_num
  have hhalf : portalGradHalf 1 1 1 = 3 / 4 := by unfold portalGradHalf; norm_num
  have hcrit : portalCritConductance 1 1 1 1 10 (1 / 2) = 9 / 8 := by
    unfold portalCritConductance; norm_num
  obtain ⟨_, _, hgen_dec, _, _, hno0, hno1, _, _, _, _, _, _⟩ := hT3a
  have hdec_noncanon : ∀ ψ : Fin 4 → ℝ,
      screenedLaplacian (twoFloorPortalCoupling 1 1 0) 1 (fun _ => 1) ψ = ![0, 0, 5, 10] →
        ψ 0 = 0 ∧ ψ 1 = 0 ∧ bondFlux (twoFloorPortalCoupling 1 1 0) ψ 1 2 = 0 := by
    intro ψ hsol
    obtain ⟨h0, h1, _, _, hf12, _⟩ := hgen_dec ![0, 0, 5, 10] ψ hsol rfl rfl
    exact ⟨h0, h1, hf12⟩
  let gp34 : NNReal := ⟨3 / 4, by norm_num⟩
  let gp98 : NNReal := ⟨9 / 8, by norm_num⟩
  have hgp34 : (gp34 : ℝ) = 3 / 4 := rfl
  have hgp98 : (gp98 : ℝ) = 9 / 8 := rfl
  obtain ⟨_, _, _, _, _, _, _, h34_grad, _, _, h34_ord_fn⟩ := hT3b1 gp34
  obtain ⟨h34_p0, h34_01, h34_12, h34_23, h34_3c, _, _, _⟩ := h34_ord_fn (by rw [hgp34]; norm_num)
  simp only [hc1, one_mul, hgp34] at h34_grad h34_p0 h34_01 h34_12 h34_23 h34_3c
  have hgrad34 : twoFloorExactPotential 1 1 (3 / 4) 1 10 1 -
      twoFloorExactPotential 1 1 (3 / 4) 1 10 0 = 5 / 12 := by
    rw [h34_grad]; unfold portalDenom; norm_num
  obtain ⟨_, _, _, _, _, _, _, h3_grad, _, _, _⟩ := hT3b1 3
  simp only [one_mul, NNReal.coe_ofNat, NNReal.coe_one] at h3_grad
  have hgrad3 : twoFloorExactPotential 1 1 3 1 10 1 -
      twoFloorExactPotential 1 1 3 1 10 0 = 2 / 3 := by
    rw [h3_grad]; unfold portalDenom; norm_num
  obtain ⟨_, _, _, _, _, _, _, h98_grad, _, _, _⟩ := hT3b1 gp98
  simp only [hc1, one_mul, hgp98] at h98_grad
  have hgrad98 : twoFloorExactPotential 1 1 (9 / 8) 1 10 1 -
      twoFloorExactPotential 1 1 (9 / 8) 1 10 0 = 1 / 2 := by
    rw [h98_grad]; unfold portalDenom; norm_num
  obtain ⟨_, _, _, _, _, _, _, h1_grad, _, _, _⟩ := hT3b1 1
  simp only [one_mul, NNReal.coe_one] at h1_grad
  have hgrad1_eq : twoFloorExactPotential 1 1 1 1 10 1 -
      twoFloorExactPotential 1 1 1 1 10 0 = 10 / 21 := by
    rw [h1_grad]; unfold portalDenom; norm_num
  have hgrad1 : twoFloorExactPotential 1 1 1 1 10 1 -
      twoFloorExactPotential 1 1 1 1 10 0 < 1 / 2 := by
    rw [hgrad1_eq]; norm_num
  obtain ⟨_, _, _, _, _, _, _, h2_grad, _, _, _⟩ := hT3b1 2
  simp only [one_mul, NNReal.coe_ofNat, NNReal.coe_one] at h2_grad
  have hgrad2_eq : twoFloorExactPotential 1 1 2 1 10 1 -
      twoFloorExactPotential 1 1 2 1 10 0 = 20 / 33 := by
    rw [h2_grad]; unfold portalDenom; norm_num
  have hmono_gp := (hT3b_gp gp34 3 (by rw [hgp34]; norm_num)).2.2.1
  simp only [hc1, one_mul, hgp34, NNReal.coe_ofNat] at hmono_gp
  have hmono_κ := (hT3b_κ 1 2 gp34 (by norm_num) (by norm_num) (by rw [hgp34]; norm_num)).2.2.1
  simp only [hc1, one_mul, hgp34] at hmono_κ
  have hsurv2 : ∀ η : Fin 4 → ℝ, |η 1 - η 0| ≤ 1 / 2 →
      twoFloorExactPotential 1 1 2 1 10 0 + η 0 < twoFloorExactPotential 1 1 2 1 10 1 + η 1 := by
    obtain ⟨hsurv, hunif, _, _⟩ := hT3c 2 (1 / 2) (by norm_num)
    simp only [hc1, one_mul, NNReal.coe_ofNat] at hsurv hunif
    exact hsurv.mpr (hunif.mpr ⟨by rw [hsat]; norm_num, by rw [hcrit]; norm_num⟩)
  have hinfeas : ∀ g_p : NNReal,
      twoFloorExactPotential 1 1 (g_p : ℝ) 1 10 1 - twoFloorExactPotential 1 1 (g_p : ℝ) 1 10 0 < 1 := by
    intro g_p
    obtain ⟨_, _, _, hinf⟩ := hT3c g_p 1 (by norm_num)
    simp only [hc1, one_mul] at hinf
    exact (hinf (by rw [hsat]; norm_num)).2
  have hno2 : twoFloorExactPotential 1 1 0 1 10 2 = 10 / 3 := by
    simp [twoFloorExactPotential, portalDenom]; norm_num
  have hno3 : twoFloorExactPotential 1 1 0 1 10 3 = 20 / 3 := by
    simp [twoFloorExactPotential, portalDenom]; norm_num
  refine ⟨hsat, hhalf, hcrit, hdec_noncanon, by simpa [hc1] using hno0, by simpa [hc1] using hno1,
    hno2, hno3, hgrad34, h34_p0, h34_01, h34_12, h34_23, by linarith [h34_3c],
    hmono_gp, hgrad3, hmono_κ, hgrad98, hgrad1_eq, hgrad1, hgrad2_eq, hsurv2, hinfeas⟩

private lemma quat_norm_eq_one_local {q : ℍ} (h : Quaternion.normSq q = 1) : ‖q‖ = 1 := by
  rw [Quaternion.normSq_eq_norm_mul_self] at h
  nlinarith [norm_nonneg q]

private lemma toMatrixℂ_ne_zero_of_re_ne {x : ℍ} (h : x.re ≠ 0) :
    Quaternion.toMatrixℂ x ≠ 0 := by
  intro hz
  have h00 := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => (M 0 0).re) hz
  simp [Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun] at h00
  exact h h00

private lemma toMatrixℂ_ne_zero_of_imI_ne {x : ℍ} (h : x.imI ≠ 0) :
    Quaternion.toMatrixℂ x ≠ 0 := by
  intro hz
  have h00 := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => (M 0 0).im) hz
  simp [Quaternion.toMatrixℂ_apply, Quaternion.toMatrixℂFun] at h00
  exact h h00

/-- Non-vacuity & sharpness witness 4A for **Theorem 4**
(`symmetric_mahalanobis_online_insertion_budget_and_hub_suppression`, two-subspace spectral bath +
`P_rem ≠ 0` + remainder-query slack + `lam_dom → ∞` + `MotherPrimitive` bridge):
`D = 4`, `P_dom = diag(1, 0, 0, 0)`, `lam_dom = 100`, `lam_sub = 1`, `m = 2` orthogonal sub-dominant
facts `h 0 = e₁, h 1 = e₂`, dominant distractor `z_a = e₀`, untouched remainder `e₃` (`P_rem = diag(0, 0, 0, 1) ≠ 0`):
- `P_rem ≠ 0`, `G₂ *ᵥ (h 0) = 2 • h 0` (shifted) while `G₂ *ᵥ e₃ = 1 • e₃` (untouched remainder block);
- `G₂` is `PosDef`, exact Sherman-Morrison step `(onlineGram G₀ h 1)⁻¹ = smUpdate G₀⁻¹ (h 0)`,
  symmetric `PosDef` pullback `W₂` (`W₂ * W₂ = G₂⁻¹`, `unitCos (W₂ *ᵥ h 0) (W₂ *ᵥ h 0) = 1`),
  exact `mahalCos G₂ (h 0) (h 0) = 1`, exact zero cross-interference `mahalCos G₂ (h 0) (h 1) = 0`;
- Exact log-det budget `log (det G₂) - log (det G₀) = 2 * log 2` with per-step innovation `1` at `k = 0, 1`;
- Exact balanced ratio `√(2 / 100) < 1`; on mixed query `q = (4/5) e₀ + (3/5) e₁`, `h 0` strictly
  beats `z_a` while `h 1` has exact `0` interference; on remainder-supported query `q_rem = (4/5) e₀ + (3/5) e₃`,
  the general-query upper bound exhibits strict slack (`|mahalCos G₂ z_a q_rem| < (|z_a ⬝ᵥ q_rem| / (3/5)) √(2/100)`),
  and `mahalCos ... z_a q → 0` as `lam_dom → ∞`;
- Exact `MotherPrimitive` precision-bond energy `mahalBondEnergy G₂ (h 0) (h 0) = -1/2` and `mahalCos`
  expressed directly through `mahalBondEnergy`. -/
example :
    let P_dom : Matrix (Fin 4) (Fin 4) ℝ :=
      ![![1, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]]
    let G₀ := twoSubspaceBath 100 1 P_dom
    let h : ℕ → Fin 4 → ℝ := fun k => if k = 0 then ![0, 1, 0, 0] else ![0, 0, 1, 0]
    let G₂ := onlineGram G₀ h 2
    let P_rem : Matrix (Fin 4) (Fin 4) ℝ := 1 - P_dom - insertedProj h 2
    let z_a : Fin 4 → ℝ := ![1, 0, 0, 0]
    let e₃ : Fin 4 → ℝ := ![0, 0, 0, 1]
    let q : Fin 4 → ℝ := (4 / 5 : ℝ) • z_a + (3 / 5 : ℝ) • h 0
    let q_rem : Fin 4 → ℝ := (4 / 5 : ℝ) • z_a + (3 / 5 : ℝ) • e₃
    P_rem ≠ 0 ∧
    G₂ *ᵥ (h 0) = (2 : ℝ) • h 0 ∧
    G₂ *ᵥ e₃ = (1 : ℝ) • e₃ ∧
    G₂.PosDef ∧
    (onlineGram G₀ h 1)⁻¹ = smUpdate G₀⁻¹ (h 0) ∧
    (∃ W₂ : Matrix (Fin 4) (Fin 4) ℝ, W₂ᵀ = W₂ ∧ W₂.PosDef ∧ W₂ * W₂ = G₂⁻¹ ∧
      unitCos (W₂ *ᵥ h 0) (W₂ *ᵥ h 0) = 1) ∧
    mahalCos G₂ (h 0) (h 0) = 1 ∧
    mahalCos G₂ (h 1) (h 1) = 1 ∧
    mahalCos G₂ (h 0) (h 1) = 0 ∧
    dotProduct (h 0) (G₀⁻¹ *ᵥ h 0) = 1 ∧
    dotProduct (h 1) ((onlineGram G₀ h 1)⁻¹ *ᵥ h 1) = 1 ∧
    Real.log (Matrix.det G₂) - Real.log (Matrix.det G₀) = (2 : ℝ) * Real.log 2 ∧
    mahalCos G₂ z_a (h 0) = 0 ∧
    mahalCos G₂ z_a (z_a + h 0) / mahalCos G₂ (h 0) (z_a + h 0) = Real.sqrt (2 / 100) ∧
    Real.sqrt (2 / 100) < 1 ∧
    |mahalCos G₂ z_a q| < mahalCos G₂ (h 0) q ∧
    mahalCos G₂ (h 1) q = 0 ∧
    |mahalCos G₂ z_a q_rem| < (|dotProduct z_a q_rem| / (3 / 5)) * Real.sqrt (2 / 100) ∧
    Filter.Tendsto (fun lam_d : ℝ => mahalCos (onlineGram (twoSubspaceBath lam_d 1 P_dom) h 2) z_a q)
      Filter.atTop (nhds 0) ∧
    mahalBondEnergy G₂ (h 0) (h 0) = -(1 / 2) ∧
    mahalCos G₂ (h 0) (h 0) =
      (-mahalBondEnergy G₂ (h 0) (h 0)) /
        (Real.sqrt (-mahalBondEnergy G₂ (h 0) (h 0)) *
          Real.sqrt (-mahalBondEnergy G₂ (h 0) (h 0))) := by
  dsimp only
  set P_dom : Matrix (Fin 4) (Fin 4) ℝ :=
    ![![1, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]]
  set G₀ := twoSubspaceBath 100 1 P_dom
  set h : ℕ → Fin 4 → ℝ := fun k => if k = 0 then ![0, 1, 0, 0] else ![0, 0, 1, 0]
  set G₂ := onlineGram G₀ h 2
  set P_rem : Matrix (Fin 4) (Fin 4) ℝ := 1 - P_dom - insertedProj h 2
  set z_a : Fin 4 → ℝ := ![1, 0, 0, 0]
  set e₃ : Fin 4 → ℝ := ![0, 0, 0, 1]
  set q : Fin 4 → ℝ := (4 / 5 : ℝ) • z_a + (3 / 5 : ℝ) • h 0
  set q_rem : Fin 4 → ℝ := (4 / 5 : ℝ) • z_a + (3 / 5 : ℝ) • e₃
  obtain ⟨⟨_, _, hT4a⟩, _, hT4c, ⟨hT4d1, _, _⟩⟩ :=
    symmetric_mahalanobis_online_insertion_budget_and_hub_suppression
  have hP : IsOrthProj P_dom := by
    refine ⟨?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom, Matrix.mul_apply, Fin.sum_univ_four]
  have hsub : ∀ i < 2, (1 - P_dom) *ᵥ h i = h i := by
    intro i hi
    have hcases : i = 0 ∨ i = 1 := by omega
    rcases hcases with rfl | rfl <;> (
      ext r; fin_cases r <;> simp [P_dom, h, Matrix.mulVec, dotProduct, Fin.sum_univ_four])
  have horth : ∀ i < 2, ∀ j < 2, dotProduct (h i) (h j) = if i = j then 1 else 0 := by
    intro i hi j hj
    have hci : i = 0 ∨ i = 1 := by omega
    have hcj : j = 0 ∨ j = 1 := by omega
    rcases hci with rfl | rfl <;> rcases hcj with rfl | rfl <;>
      simp [h, dotProduct, Fin.sum_univ_four]
  have hza_dom : P_dom *ᵥ z_a = z_a := by
    ext r; fin_cases r <;> simp [P_dom, z_a, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
  have hza_unit : dotProduct z_a z_a = 1 := by simp [z_a, dotProduct, Fin.sum_univ_four]
  have hG0_pd : G₀.PosDef :=
    (asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP (by norm_num) (by norm_num)).1
  obtain ⟨hG2_pd, hsm_all, ⟨W₂, hW₂_symm, hW₂_pd, hW₂_sq⟩, _, hself_all⟩ := hT4a hG0_pd h 2
  have hsm0 : (onlineGram G₀ h 1)⁻¹ = smUpdate G₀⁻¹ (h 0) := by
    simpa [onlineGram_zero] using hsm_all 0
  have hh0_ne : h 0 ≠ 0 := by
    intro h0; have := congrFun h0 1; norm_num [h] at this
  have hW₂_self : unitCos (W₂ *ᵥ h 0) (W₂ *ᵥ h 0) = 1 :=
    (hself_all (h 0) hh0_ne).2.1 W₂ (by rw [hW₂_symm, hW₂_sq])
  obtain ⟨hT4c_main, hT4c_lim⟩ := hT4c hP (by norm_num : (0 : ℝ) < 1) h hsub horth
  obtain ⟨_, _, _, _, _, _, hInv_spec, heig, hcos_ij, hinnov, hlogdet, hdom_all⟩ :=
    hT4c_main (by norm_num : (0 : ℝ) < 100)
  have hPrem_ne : P_rem ≠ 0 := by
    intro h0
    have h33 := congrFun (congrFun h0 3) 3
    simp [P_rem, P_dom, insertedProj, h, Finset.sum_range_succ] at h33
  have hG2_h0 : G₂ *ᵥ (h 0) = (2 : ℝ) • h 0 := by
    have h1 := (heig 0 (by omega)).1
    convert h1 using 2
    norm_num
  have hG2_e3 : G₂ *ᵥ e₃ = (1 : ℝ) • e₃ := by
    ext r; fin_cases r <;>
      simp [G₂, G₀, onlineGram, twoSubspaceBath, insertedProj, P_dom, h, e₃,
        Finset.sum_range_succ, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
  have hinnov0 : dotProduct (h 0) (G₀⁻¹ *ᵥ h 0) = 1 := by
    simpa [onlineGram_zero] using hinnov 0 (by omega)
  have hinnov1 : dotProduct (h 1) ((onlineGram G₀ h 1)⁻¹ *ᵥ h 1) = 1 := by
    simpa using hinnov 1 (by omega)
  obtain ⟨hpure_bal, _, hmixed⟩ := hdom_all z_a hza_dom hza_unit
  obtain ⟨hcos_za0, hbal_rat, hbal_lt_iff⟩ := hpure_bal 0 (by omega)
  have hsqrt_lt : Real.sqrt (2 / 100) < 1 := by
    have hlt := hbal_lt_iff.mpr (by norm_num)
    rw [hbal_rat] at hlt
    convert hlt using 2; norm_num
  obtain ⟨_, _, hq_zero1, hq_vict⟩ := hmixed 0 z_a (4 / 5) (3 / 5) (by omega) hza_dom hza_unit
    (by norm_num) (by norm_num) (by norm_num)
  have hza_dot_q : dotProduct z_a q = 4 / 5 := by
    dsimp only [q, z_a, h]; simp [dotProduct, Fin.sum_univ_four]
  have hvict_ok : |mahalCos G₂ z_a q| < mahalCos G₂ (h 0) q := by
    refine hq_vict.mpr ?_
    rw [hza_dot_q]; norm_num
  -- Strict slack on remainder-supported query q_rem = (4/5) e₀ + (3/5) e₃
  have hslack_rem : |mahalCos G₂ z_a q_rem| <
      (|dotProduct z_a q_rem| / (3 / 5)) * Real.sqrt (2 / 100) := by
    have hInv_val : G₂⁻¹ =
        ![![(1 : ℝ) / 100, 0, 0, 0], ![0, 1 / 2, 0, 0], ![0, 0, 1 / 2, 0], ![0, 0, 0, 1]] := by
      rw [show G₂⁻¹ = (1 / (100 : ℝ)) • P_dom + (1 / ((1 : ℝ) + 1)) • insertedProj h 2 +
          (1 / (1 : ℝ)) • (1 - P_dom - insertedProj h 2) from hInv_spec]
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [P_dom, insertedProj, h, Finset.sum_range_succ] <;> norm_num
    have hza_qrem : dotProduct z_a q_rem = 4 / 5 := by
      dsimp only [q_rem, z_a, e₃]; simp [dotProduct, Fin.sum_univ_four]
    have hnum : mahalInner G₂ z_a q_rem = 4 / 500 := by
      unfold mahalInner
      rw [hInv_val]
      simp [z_a, q_rem, e₃, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
    have hnz : mahalNormSq G₂ z_a = 1 / 100 := by
      unfold mahalNormSq mahalInner
      rw [hInv_val]
      simp [z_a, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    have hnq : mahalNormSq G₂ q_rem = 229 / 625 := by
      unfold mahalNormSq mahalInner
      rw [hInv_val]
      simp [q_rem, z_a, e₃, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
    have hcos_eq : mahalCos G₂ z_a q_rem = (4 / 500) / (Real.sqrt (1 / 100) * Real.sqrt (229 / 625)) := by
      unfold mahalCos mahalNorm
      rw [hnum, hnz, hnq]
    rw [hcos_eq, hza_qrem]
    have hlhs_nn : 0 ≤ (4 / 500 : ℝ) / (Real.sqrt (1 / 100) * Real.sqrt (229 / 625)) := by positivity
    rw [abs_of_nonneg hlhs_nn, abs_of_pos (by norm_num : (0 : ℝ) < 4 / 5)]
    rw [← sq_lt_sq₀ hlhs_nn (by positivity)]
    rw [div_pow, mul_pow, mul_pow, Real.sq_sqrt (by norm_num), Real.sq_sqrt (by norm_num),
      Real.sq_sqrt (by norm_num)]
    norm_num
  -- Asymptotic vanishing as lam_dom → ∞ on q
  have hq_unit : dotProduct q q = 1 := by
    dsimp only [q, z_a, h]; simp [dotProduct, Fin.sum_univ_four]; norm_num
  have hq_sub_ne : (1 - P_dom) *ᵥ q ≠ 0 := by
    intro h0
    have h1 := congrFun h0 1
    simp [P_dom, q, z_a, h, Matrix.mulVec, dotProduct, Fin.sum_univ_four] at h1
  have hlim_q := hT4c_lim z_a q hza_dom hza_unit hq_unit hq_sub_ne
  -- MotherPrimitive precision bond & mahalCos bridge
  have hbond : mahalBondEnergy G₂ (h 0) (h 0) = -(1 / 2) := by
    rw [(hT4d1 G₂ (h 0) (h 0)).1]
    unfold mahalInner
    rw [(heig 0 (by omega)).2, dotProduct_smul, smul_eq_mul, horth 0 (by omega) 0 (by omega),
      if_pos rfl]
    norm_num
  have hcos_bond := (hT4d1 G₂ (h 0) (h 0)).2.2.2
  refine ⟨hPrem_ne, hG2_h0, hG2_e3, hG2_pd, hsm0,
    ⟨W₂, hW₂_symm, hW₂_pd, hW₂_sq, hW₂_self⟩,
    by simpa [h, G₂, G₀] using hcos_ij 0 (by omega) 0 (by omega),
    by simpa [h, G₂, G₀] using hcos_ij 1 (by omega) 1 (by omega),
    by simpa [h, G₂, G₀] using hcos_ij 0 (by omega) 1 (by omega),
    hinnov0, hinnov1,
    by convert hlogdet using 2; norm_num,
    hcos_za0, by convert hbal_rat using 2; norm_num, hsqrt_lt,
    hvict_ok, hq_zero1 1 (by omega) (by omega), hslack_rem, hlim_q,
    hbond, hcos_bond⟩

/-- Non-vacuity witness 4B for **Theorem 4** (`symmetric_mahalanobis_online_insertion_budget_and_hub_suppression`,
non-degenerate `D = 4` isotropic-prior `SpineSU2.su2Flow` + `loheRHS` instantiation):
`N = 2`, `K ≡ 1`, `ε₀ = 1`, `α = 1`, `m = 1`, `h₄ 0 = ![1, 1, 0, 0]`, `q₄ = ![1, SpineSU2.qI]`:
exports `G₄ = causalGramSum 1 h₄ 1`, `P₄.PosDef`, `HasGradientAt f₄ g₄ (q₄ 0)`,
`IsConstrainedGradientFor f₄ (q₄ 0) t₄`, the exact `Quaternion.toMatrixℂ` flow identity of Part (d2),
AND proves BOTH right-hand-side terms (`SpineSU2.su2Flow` and `loheRHS`) are strictly nonzero. -/
example :
    let K₁ : Coupling (Fin 2) := fun _ _ => 1
    let h₄ : ℕ → Fin 4 → ℝ := fun _ => ![1, 1, 0, 0]
    let G₄ := onlineGram ((1 : ℝ) • (1 : Matrix (Fin 4) (Fin 4) ℝ)) h₄ 1
    let P₄ := G₄⁻¹
    let q₄ : Fin 2 → ℍ := ![1, SpineSU2.qI]
    let hq₄ : ∀ i : Fin 2, ‖q₄ i‖ = 1 := fun i => by
      fin_cases i
      · simp [q₄]
      · exact quat_norm_eq_one_local (by simp [q₄, SpineSU2.qI, Quaternion.normSq_def'])
    let f₄ : ℍ → ℝ := fun x =>
      -(1 / 2 : ℝ) * ZeroNNFrontier.frobInner (Matrix.of (Spine.Kr K₁))
          (SpectralLoheNystrom.innerGram (Function.update q₄ 0 x)) -
        ((1 * 1) / 2) * inner ℝ x (quatMatApply P₄ x)
    let g₄ : ℍ :=
      -(∑ j : Fin 2, Spine.Kr K₁ 0 j • q₄ j) - (1 * 1 : ℝ) • quatMatApply P₄ (q₄ 0)
    let t₄ : ℍ := InnerProductSpace.projTangent (q₄ 0) g₄
    G₄ = causalGramSum 1 h₄ 1 ∧
    P₄.PosDef ∧
    HasGradientAt f₄ g₄ (q₄ 0) ∧
    InnerProductSpace.IsConstrainedGradientFor f₄ (q₄ 0) t₄ ∧
    Quaternion.toMatrixℂ ((2 : ℝ) • (-t₄)) =
      SpineSU2.su2Flow K₁ (SpineSU2.ofQuat q₄ hq₄ (fun _ => 1)) 0 +
        Quaternion.toMatrixℂ ((2 : ℝ) •
          loheRHS (q₄ 0) ((1 : ℝ) • quatMatApply (insertedProj h₄ 1 * P₄) (q₄ 0))) ∧
    SpineSU2.su2Flow K₁ (SpineSU2.ofQuat q₄ hq₄ (fun _ => 1)) 0 ≠ 0 ∧
    Quaternion.toMatrixℂ ((2 : ℝ) •
      loheRHS (q₄ 0) ((1 : ℝ) • quatMatApply (insertedProj h₄ 1 * P₄) (q₄ 0))) ≠ 0 := by
  dsimp only
  set K₁ : Coupling (Fin 2) := fun _ _ => 1
  set h₄ : ℕ → Fin 4 → ℝ := fun _ => ![1, 1, 0, 0]
  set G₄ := onlineGram ((1 : ℝ) • (1 : Matrix (Fin 4) (Fin 4) ℝ)) h₄ 1
  set P₄ := G₄⁻¹
  set q₄ : Fin 2 → ℍ := ![1, SpineSU2.qI]
  obtain ⟨⟨_, hT4a_cg, _⟩, _, _, ⟨_, hT4d2, _⟩⟩ :=
    symmetric_mahalanobis_online_insertion_budget_and_hub_suppression
  have hq4_unit : ∀ i : Fin 2, ‖q₄ i‖ = 1 := fun i => by
    fin_cases i
    · simp [q₄]
    · exact quat_norm_eq_one_local (by simp [q₄, SpineSU2.qI, Quaternion.normSq_def'])
  obtain ⟨_, _, hP4_pd, hgrad4, hcg4, hflow4⟩ :=
    hT4d2 K₁ 1 1 one_pos h₄ 1 q₄ hq4_unit 0 (fun _ => rfl)
  have hflow4_eq := hflow4 _ hcg4
  have hq40_inner : ⟪q₄ 0, q₄ 0⟫ = 1 := by
    rw [real_inner_self_eq_norm_sq, hq4_unit 0]; norm_num
  have hsu2_4_ne : SpineSU2.su2Flow K₁ (SpineSU2.ofQuat q₄ hq4_unit (fun _ => 1)) 0 ≠ 0 := by
    rw [SpineSU2.su2Flow_ofQuat_eq_loheRHS, loheRHS_eq_neg_tangentProj hq40_inner]
    refine toMatrixℂ_ne_zero_of_imI_ne ?_
    have hdrv : quatDrive (SpineSU2.symAmpK K₁ (fun _ => 1)) (fun _ _ => 1) q₄ 0
        = ⟨1, 1, 0, 0⟩ := by
      ext <;> simp [quatDrive, SpineSU2.symAmpK, Spine.Kr, K₁, q₄, SpineSU2.qI, Fin.sum_univ_two]
    rw [hdrv]
    simp [tangentProj, q₄, Quaternion.inner_def]
  have hP4_val : P₄ =
      ![![(2 : ℝ) / 3, -(1 / 3), 0, 0], ![-(1 / 3), 2 / 3, 0, 0],
        ![0, 0, 1, 0], ![0, 0, 0, 1]] := by
    set P4e : Matrix (Fin 4) (Fin 4) ℝ :=
      ![![(2 : ℝ) / 3, -(1 / 3), 0, 0], ![-(1 / 3), 2 / 3, 0, 0],
        ![0, 0, 1, 0], ![0, 0, 0, 1]]
    have hG4_val : G₄ =
        ![![(2 : ℝ), 1, 0, 0], ![1, 2, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, 1]] := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [G₄, onlineGram, insertedProj, h₄] <;> norm_num
    have hmul : P4e * G₄ = 1 := by
      rw [hG4_val]
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [P4e, Matrix.mul_apply, Fin.sum_univ_four] <;> norm_num
    have hG4_pd : G₄.PosDef := onlineGram_posDef (Matrix.PosDef.one.smul one_pos) h₄ 1
    have hdet : IsUnit G₄.det := isUnit_iff_ne_zero.mpr (ne_of_gt hG4_pd.det_pos)
    calc P₄ = 1 * G₄⁻¹ := (Matrix.one_mul _).symm
      _ = (P4e * G₄) * G₄⁻¹ := by rw [hmul]
      _ = P4e * (G₄ * G₄⁻¹) := Matrix.mul_assoc _ _ _
      _ = P4e := by rw [Matrix.mul_nonsing_inv _ hdet, Matrix.mul_one]
  have hGP4_val : insertedProj h₄ 1 * P₄ =
      ![![(1 : ℝ) / 3, 1 / 3, 0, 0], ![1 / 3, 1 / 3, 0, 0],
        ![0, 0, 0, 0], ![0, 0, 0, 0]] := by
    rw [hP4_val]
    have hI4 : insertedProj h₄ 1 =
        ![![(1 : ℝ), 1, 0, 0], ![1, 1, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]] := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [insertedProj, h₄]
    rw [hI4]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_four] <;> norm_num
  have hqma4 : quatMatApply (insertedProj h₄ 1 * P₄) (q₄ 0) = ⟨1 / 3, 1 / 3, 0, 0⟩ := by
    rw [hGP4_val]
    have hqc : SpectralLoheNystrom.quatCoords (q₄ 0) = ![1, 0, 0, 0] := by
      ext k; fin_cases k <;> simp [SpectralLoheNystrom.quatCoords, q₄]
    have hmv : (![![(1 : ℝ) / 3, 1 / 3, 0, 0], ![1 / 3, 1 / 3, 0, 0],
        ![0, 0, 0, 0], ![0, 0, 0, 0]] : Matrix (Fin 4) (Fin 4) ℝ) *ᵥ ![1, 0, 0, 0]
        = ![1 / 3, 1 / 3, 0, 0] := by
      ext r; fin_cases r <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    unfold quatMatApply
    rw [hqc, hmv]
    ext <;> rfl
  have hlohe_4_ne : Quaternion.toMatrixℂ ((2 : ℝ) •
      loheRHS (q₄ 0) ((1 : ℝ) • quatMatApply (insertedProj h₄ 1 * P₄) (q₄ 0))) ≠ 0 := by
    rw [hqma4, one_smul, loheRHS_eq_neg_tangentProj hq40_inner]
    refine toMatrixℂ_ne_zero_of_imI_ne ?_
    simp [tangentProj, q₄, Quaternion.inner_def]
  exact ⟨hT4a_cg 1 h₄ 1, hP4_pd, hgrad4, hcg4, hflow4_eq, hsu2_4_ne, hlohe_4_ne⟩

/-- Non-vacuity witness 4C for **Theorem 4** (`symmetric_mahalanobis_online_insertion_budget_and_hub_suppression`,
non-degenerate `D = 4` two-subspace bath `SpineSU2.su2Flow` + `loheRHS` instantiation directly on Witness 4A's
`G₂ = onlineGram (twoSubspaceBath 100 1 P_dom) h 2`):
`N = 2`, `K ≡ 1`, `α = 1`, `q_b = ![⟨3/5, 4/5, 0, 0⟩, SpineSU2.qI]`: exports `HasGradientAt`,
`IsConstrainedGradientFor`, exact 3-projector Burg operator `G_eff * G₂⁻¹ = (99/100) • P_dom + (1/2) • insertedProj h 2`,
exact `Quaternion.toMatrixℂ` flow identity of Part (d3), AND proves BOTH right-hand-side terms
(`SpineSU2.su2Flow` and `loheRHS`) are strictly nonzero. -/
example :
    let P_dom : Matrix (Fin 4) (Fin 4) ℝ :=
      ![![1, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]]
    let G₀ := twoSubspaceBath 100 1 P_dom
    let h : ℕ → Fin 4 → ℝ := fun k => if k = 0 then ![0, 1, 0, 0] else ![0, 0, 1, 0]
    let G₂ := onlineGram G₀ h 2
    let K₁ : Coupling (Fin 2) := fun _ _ => 1
    let q_b : Fin 2 → ℍ := ![⟨3 / 5, 4 / 5, 0, 0⟩, SpineSU2.qI]
    let hq_b : ∀ i : Fin 2, ‖q_b i‖ = 1 := fun i => by
      fin_cases i
      · exact quat_norm_eq_one_local (by simp [q_b, Quaternion.normSq_def']; norm_num)
      · exact quat_norm_eq_one_local (by simp [q_b, SpineSU2.qI, Quaternion.normSq_def'])
    let G_eff := insertedProj h 2 + ((100 : ℝ) - 1) • P_dom
    let f_b : ℍ → ℝ := fun x =>
      -(1 / 2 : ℝ) * ZeroNNFrontier.frobInner (Matrix.of (Spine.Kr K₁))
          (SpectralLoheNystrom.innerGram (Function.update q_b 0 x)) -
        ((1 * 1) / 2) * inner ℝ x (quatMatApply G₂⁻¹ x)
    let g_b : ℍ :=
      -(∑ j : Fin 2, Spine.Kr K₁ 0 j • q_b j) - (1 * 1 : ℝ) • quatMatApply G₂⁻¹ (q_b 0)
    let t_b : ℍ := InnerProductSpace.projTangent (q_b 0) g_b
    HasGradientAt f_b g_b (q_b 0) ∧
    InnerProductSpace.IsConstrainedGradientFor f_b (q_b 0) t_b ∧
    G_eff * G₂⁻¹ = ((99 : ℝ) / 100) • P_dom + (1 / 2 : ℝ) • insertedProj h 2 ∧
    Quaternion.toMatrixℂ ((2 : ℝ) • (-t_b)) =
      SpineSU2.su2Flow K₁ (SpineSU2.ofQuat q_b hq_b (fun _ => 1)) 0 +
        Quaternion.toMatrixℂ ((2 : ℝ) •
          loheRHS (q_b 0) ((1 : ℝ) • quatMatApply (G_eff * G₂⁻¹) (q_b 0))) ∧
    SpineSU2.su2Flow K₁ (SpineSU2.ofQuat q_b hq_b (fun _ => 1)) 0 ≠ 0 ∧
    Quaternion.toMatrixℂ ((2 : ℝ) •
      loheRHS (q_b 0) ((1 : ℝ) • quatMatApply (G_eff * G₂⁻¹) (q_b 0))) ≠ 0 := by
  dsimp only
  set P_dom : Matrix (Fin 4) (Fin 4) ℝ :=
    ![![1, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]]
  set G₀ := twoSubspaceBath 100 1 P_dom
  set h : ℕ → Fin 4 → ℝ := fun k => if k = 0 then ![0, 1, 0, 0] else ![0, 0, 1, 0]
  set G₂ := onlineGram G₀ h 2
  set K₁ : Coupling (Fin 2) := fun _ _ => 1
  set q_b : Fin 2 → ℍ := ![⟨3 / 5, 4 / 5, 0, 0⟩, SpineSU2.qI]
  set G_eff := insertedProj h 2 + ((100 : ℝ) - 1) • P_dom
  obtain ⟨_, _, _, ⟨_, _, ⟨hT4d3a, _⟩⟩⟩ :=
    symmetric_mahalanobis_online_insertion_budget_and_hub_suppression
  have hP : IsOrthProj P_dom := by
    refine ⟨?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom, Matrix.mul_apply, Fin.sum_univ_four]
  have hsub : ∀ i < 2, (1 - P_dom) *ᵥ h i = h i := by
    intro i hi
    have hcases : i = 0 ∨ i = 1 := by omega
    rcases hcases with rfl | rfl <;> (
      ext r; fin_cases r <;> simp [P_dom, h, Matrix.mulVec, dotProduct, Fin.sum_univ_four])
  have horth : ∀ i < 2, ∀ j < 2, dotProduct (h i) (h j) = if i = j then 1 else 0 := by
    intro i hi j hj
    have hci : i = 0 ∨ i = 1 := by omega
    have hcj : j = 0 ∨ j = 1 := by omega
    rcases hci with rfl | rfl <;> rcases hcj with rfl | rfl <;>
      simp [h, dotProduct, Fin.sum_univ_four]
  have hqb_unit : ∀ i : Fin 2, ‖q_b i‖ = 1 := fun i => by
    fin_cases i
    · exact quat_norm_eq_one_local (by simp [q_b, Quaternion.normSq_def']; norm_num)
    · exact quat_norm_eq_one_local (by simp [q_b, SpineSU2.qI, Quaternion.normSq_def'])
  obtain ⟨_, _, _, hgrad_b, hcg_b, hflow_b, hGeff_spec⟩ :=
    hT4d3a K₁ 1 hP (by norm_num : (0 : ℝ) < 1) (by norm_num : (1 : ℝ) ≤ 100) h 2 q_b hqb_unit 0
      (fun _ => rfl)
  have hflow_b_eq := hflow_b _ hcg_b
  have hGeff_eq : G_eff * G₂⁻¹ = ((99 : ℝ) / 100) • P_dom + (1 / 2 : ℝ) • insertedProj h 2 := by
    have h1 := hGeff_spec hsub horth
    convert h1 using 2 <;> norm_num
  have hqb0_inner : ⟪q_b 0, q_b 0⟫ = 1 := by
    rw [real_inner_self_eq_norm_sq, hqb_unit 0]; norm_num
  have hsu2_b_ne : SpineSU2.su2Flow K₁ (SpineSU2.ofQuat q_b hqb_unit (fun _ => 1)) 0 ≠ 0 := by
    rw [SpineSU2.su2Flow_ofQuat_eq_loheRHS, loheRHS_eq_neg_tangentProj hqb0_inner]
    refine toMatrixℂ_ne_zero_of_re_ne ?_
    have hdrv : quatDrive (SpineSU2.symAmpK K₁ (fun _ => 1)) (fun _ _ => 1) q_b 0
        = ⟨3 / 5, 9 / 5, 0, 0⟩ := by
      ext <;> simp [quatDrive, SpineSU2.symAmpK, Spine.Kr, K₁, q_b, SpineSU2.qI,
        Fin.sum_univ_two]
      norm_num
    rw [hdrv]
    simp [tangentProj, q_b, Quaternion.inner_def]
    norm_num
  have hGeffP2_val : G_eff * G₂⁻¹ =
      ![![(99 : ℝ) / 100, 0, 0, 0], ![0, 1 / 2, 0, 0], ![0, 0, 1 / 2, 0], ![0, 0, 0, 0]] := by
    have hI2_val : insertedProj h 2 =
        ![![(0 : ℝ), 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, 0]] := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [insertedProj, h, Finset.sum_range_succ]
    rw [hGeff_eq, hI2_val]
    ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom]
  have hqma_b : quatMatApply (G_eff * G₂⁻¹) (q_b 0) = ⟨297 / 500, 2 / 5, 0, 0⟩ := by
    rw [hGeffP2_val]
    have hqc : SpectralLoheNystrom.quatCoords (q_b 0) = ![3 / 5, 4 / 5, 0, 0] := by
      ext k; fin_cases k <;> simp [SpectralLoheNystrom.quatCoords, q_b]
    have hmv : (![![(99 : ℝ) / 100, 0, 0, 0], ![0, 1 / 2, 0, 0], ![0, 0, 1 / 2, 0],
        ![0, 0, 0, 0]] : Matrix (Fin 4) (Fin 4) ℝ) *ᵥ ![3 / 5, 4 / 5, 0, 0]
        = ![297 / 500, 2 / 5, 0, 0] := by
      ext r; fin_cases r <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_four] <;> norm_num
    unfold quatMatApply
    rw [hqc, hmv]
    ext <;> rfl
  have hlohe_b_ne : Quaternion.toMatrixℂ ((2 : ℝ) •
      loheRHS (q_b 0) ((1 : ℝ) • quatMatApply (G_eff * G₂⁻¹) (q_b 0))) ≠ 0 := by
    rw [hqma_b, one_smul, loheRHS_eq_neg_tangentProj hqb0_inner]
    refine toMatrixℂ_ne_zero_of_imI_ne ?_
    simp [tangentProj, q_b, Quaternion.inner_def]
    norm_num
  exact ⟨hgrad_b, hcg_b, hGeff_eq, hflow_b_eq, hsu2_b_ne, hlohe_b_ne⟩

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_unigram_cache_vs_geometric_context_separation : NodeMeta :=
  { decl := ``unigram_cache_vs_geometric_context_separation, rung := 0, kind := .proven,
    root := .rooted,
    title := "UNIGRAM CACHE VS GEOMETRIC CONTEXT SEPARATION (MOTHERPRIMITIVE GIBBS ROOTING) - for 0 < lam < 1, token-ID cacheMix strictly improves log-likelihood iff p_base w < q_cache w (diverging to +inf as p_base -> 0+ for fixed q_val > 0) while incurring exact penalty log(1 - lam) < 0 on every zero-count novel token (q_cache w = 0) independent of semantic similarity; defining geomContextEnergy b u_w = -dotProduct b u_w via MotherPrimitive.motherEnergy on procrustesBondCoupling, the normalized Boltzmann-Gibbs pullback geomContextProb improves on p_base w at beta > 0 iff (1/beta)*log Z(beta) < dotProduct b (u w) (with Jensen floor E_align), yields exact sharp small-beta iff E_align < dotProduct b (u w) and all-beta > 0 gain on non-degenerate vocabulary-maximal tokens, and strictly beats every token-ID unigram cache on zero-count novel tokens by > |log(1 - lam)|; combined mixture geomCacheMix strictly beats cacheMix on in-topic streams for all lam in [0, 1), strictly beats geomContextProb on (0, lam0) iff 1 < sum mu_v*(q_cache v / p_geom v), and simultaneously strictly dominates p_base, p_geom, and cacheMix on mixed bursty-plus-novel streams",
    paper := "CacheBurstinessPortalAndLoopClosure.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean" }

def node_slam_loop_closure_contraction_and_doorway_persistence : NodeMeta :=
  { decl := ``slam_loop_closure_contraction_and_doorway_persistence, rung := 0, kind := .proven,
    root := .rooted,
    title := "SLAM LOOP-CLOSURE CONTRACTION & ETERNAL DOORWAY PERSISTENCE (SPATIAL CONDUCTANCE + WAVE 14-C ROOTING) - under open-loop dead-reckoning drift delta_T = T*b_drift (b_drift > 0) on a zero-drift passable doorway (0 <= r_cut, w0 = (b_door - a) - 2*r_cut > 0), two-pass opposite-sign drift crosses w0/2 iff T >= ceil(w0/(2*b_drift)) and single-pass rigid-offset drift crosses (b_door - a) - r_cut iff T >= ceil(((b_door - a) - r_cut)/b_drift), proving sharp two-sided thresholds where strictly below each threshold the doorway still transmits (exists k_off with 0 < psi*(inl 1) and positive fitting-cell flux when S(inl 1) = 0) while at/above each threshold Wave 14-C forces g = 0 blackout (psi*(inl 1) = 0, zero flux) for every h > 0; under per-step loop-closure contraction |delta_{k+1}| <= (1 - gamma)*|delta_k| + eta_max + gamma*r_lm (0 < gamma <= 1, eta_max >= 0, r_lm >= 0, realized by linearLoopClosureStep), exact contraction |delta_k| <= (1 - gamma)^k*|delta_0| + (1 - (1 - gamma)^k)*eps_inf <= (1 - gamma)^k*|delta_0| + eps_inf yields invariant trapping radius eps_inf = eta_max/gamma + r_lm and finite-time entry into every strictly larger ball; whenever eps_inf < w0/2, Wave 14-C certifies eternal positive doorway transmission (0 < psi*(inl 1) for all k, and positive fitting-cell flux when S(inl 1) = 0, with k-independent k_off existing for every phase x0 when 1 <= N and 0 < h <= w_eff(eps_inf)/2) inside the trapping ball, plus finite-time permanent recovery from arbitrary initial drift when 0 < h < w_eff(eps_inf)/2 and 1 <= N",
    paper := "CacheBurstinessPortalAndLoopClosure.lean; DriftRobustNavigationAndSwitching.lean; FiberBundleCurvatureAndScaling.lean; SpatialConductanceNavigation.lean" }

def node_multifloor_causal_portal_coherence_and_coupling_threshold : NodeMeta :=
  { decl := ``multifloor_causal_portal_coherence_and_coupling_threshold, rung := 0, kind := .proven,
    root := .rooted,
    title := "MULTI-FLOOR CAUSAL PORTAL COHERENCE & SHARP COUPLING THRESHOLD (SPATIAL CONDUCTANCE ROOTING) - on the 4-site two-floor screened-Poisson chain twoFloorPortalCoupling g0 g1 g_p (D > 0, g0 > 0, g1 > 0, uniform screening kappa > 0, Floor-1 source S_goal > 0), uncoupled g_p = 0 directly invokes SpatialConductanceNavigation.zero_flux_and_component_decoupling_across_cut across Floor 0 ({0, 1}) to force exact Floor-0 blindness (psi 0 = psi 1 = 0, zero Floor-0 and portal flux, additive energy splitting) for every Floor-0-source-free S while Floor 1 keeps 0 < psi* 2 < psi* 3 < S_goal/kappa on twoFloorSource S_goal; for g_p > 0, exact Schur-complement elimination via floorSchurLoad solves the equilibrium in closed form with psi* 1 - psi* 0 = portalGradSat * (c_p / (c_p + portalGradHalf)), proving strict hierarchy 0 < psi* 0 < psi* 1 < psi* 2 < psi* 3 < S_goal/kappa, positive goalward bond fluxes, strict increase in g_p with exact g_p -> inf saturation limits, and strict decrease in kappa > 0 with portalGradSat -> 0 as kappa -> inf; under bounded Floor-0 additive perturbation |eta 1 - eta 0| <= sigma_noise (sigma_noise > 0), positive Floor-0 steering survives all perturbations iff sigma_noise < psi* 1 - psi* 0 iff sigma_noise < portalGradSat and portalCritConductance < g_p (with universal infeasibility when portalGradSat <= sigma_noise)",
    paper := "CacheBurstinessPortalAndLoopClosure.lean; SpatialConductanceNavigation.lean" }

def node_symmetric_mahalanobis_online_insertion_budget_and_hub_suppression : NodeMeta :=
  { decl := ``symmetric_mahalanobis_online_insertion_budget_and_hub_suppression, rung := 0, kind := .proven,
    root := .rooted,
    title := "SEQUENTIAL ONLINE SYMMETRIC MAHALANOBIS INSERTION, LOG-DET BUDGET & HUB SUPPRESSION (MOTHERPRIMITIVE + SPINESU2 ROOTING) - extending Wave 14-A asymmetric_whitening_metric_collapse_and_symmetric_rescue to sequential rank-1 online insertion onlineGram G0 h m = G0 + sum_{j<m} h_j h_j^T (matching CausalBurgSM.causalGramSum at G0 = eps0*1), every G0.PosDef preserves PosDef, exact Sherman-Morrison recursion G_{k+1}^-1 = smUpdate G_k^-1 (h_k), symmetric PosDef inverse square root W_m pullback unitCos(W_m*x, W_m*y) = mahalCos G_m x y, and strict global self-retrieval maximum 1 on every nonzero vector v, with exact log-det telescoping sum_{k<m} log(1 + h_k^T G_k^-1 h_k) = log det G_m - log det G0 (strictly positive summand iff h_k != 0); on a two-subspace spectral bath G0 = lam_dom*P_dom + lam_sub*(1 - P_dom) (IsOrthProj P_dom, lam_dom > 0, lam_sub > 0), m pairwise-orthogonal sub-dominant unit insertions yield exact 3-projector inverse, m-independent eigenvalue shift lam_sub -> lam_sub + 1, exact zero cross-interference mahalCos G_m (h_i) (h_j) = delta_ij, linear budget m*log(1 + 1/lam_sub), and per-query dominant-hub suppression (|z_a.q|/b)*sqrt((lam_sub + 1)/lam_dom) for fixed unit q with b = ||(1 - P_dom)q|| > 0 (exact ratio sqrt((lam_sub + 1)/lam_dom) on z_a + h_i, vanishing as lam_dom -> inf, and sharp retrieval iff (z_a.q)^2*(lam_sub + 1) < b^2*lam_dom on mixed queries); rooted via arbitrary-D MotherPrimitive mahalCos-via-mahalBondEnergy bridge and D = 4 SpineSU2.su2Flow + loheRHS welds for both isotropic prior and Part (c) twoSubspaceBath with exact 3-projector Burg operator",
    paper := "CacheBurstinessPortalAndLoopClosure.lean; MetricCompatibilityAndShrinkage.lean; CausalBurgShermanMorrison.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean; SpineSU2.lean; BridgeLohe.lean" }

end Foundation.Rung0.CacheBurstinessPortalAndLoopClosure
