/-
Rung 2 (matter / 3D) — EXACT MINIMAL-SINGLET DIOPHANTINE UNIQUENESS OF WITNESS B
`(7 Σ₃ + 5 Σ₈ + 1 S)` FROM `Str[1] = 0` + ASYMPTOTIC FREEDOM, EXACT `ε_GW`-CANCELLATION &
`A₄ = SU(5)` QUANTIZED FROGGATT–NIELSEN POWER-LAW COLLAPSE, EXACT `y_ν`- & `M_R`-INDEPENDENT
1-LOOP `Y_ν† Y_ν` RADIATIVE RESONANT LEPTOGENESIS, CANDIDATE RADIATIVE INFLATION SCALING &
IRREDUCIBLE NON-CUSTODIAL PARETO WALL, AND PURE COORDINATION-NUMBER `Spine.clr` FIXED POINTS
(`r_4D = 5`, `r_5D = 7`) ZERO-PARAMETER REDUCTION MASTER BRIDGE (Module 60).

Formalizes four substantive, non-tautological pillars closing the zero-parameter reduction program
across Modules 43, 47, 49, 53, 54, 55, 58, and 59:

1. **Part 1 — Exact Minimal-Singlet (`n1 = 1`, Extended to `n1 ≤ 2`) Diophantine Uniqueness of
   Witness B `(7 Σ₃ + 5 Σ₈ + 1 S)` from `Str[1] = 0` + Asymptotic Freedom & Non-Singular 1-Loop
   Unification-Scale Lock (`root := .mathematics`, chaining Mod 43 & Mod 49):**
   - Defines the 1-loop SM + real `SU(2)_L` triplet (`n3 : ℕ`) + real `SU(3)_c` octet (`n8 : ℕ`)
     adjoint-fragment beta coefficients:
     - `b1_adj := 41 / 10`,
     - `b2_adj n3 := -19 / 6 + n3 / 3`,
     - `b3_adj n8 := -7 + n8 / 2`,
     - `bRatioAdj n3 n8 := (b2_adj n3 - b3_adj n8) / (b1_adj - b2_adj n3)`;
     proves `(10 : ℝ) * n3 ≠ 218` for all `n3 : ℕ` and the exact rational formula
     `bRatioAdj n3 n8 = (115 + 10 * n3 - 15 * n8) / (218 - 10 * n3)`.
   - **1A. Exact Minimal-Singlet (`n1 = 1`, and All `n1 ≤ 2`) Diophantine Uniqueness of Witness B
     for 15-Weyl `Str[1] = 0` (`3 n3 + 8 n8 + n1 = 62`, linked to Mod 43 `28 - 90 = -62` & Mod 49
     `specPlanckAdjoint`):**
     - Under the minimal-singlet `n1 = 1` assumption (`3 n3 + 8 n8 + 1 = 62`), proves over `ℕ` that
       `3 * n3 + 8 * n8 + 1 = 62 ↔ (n3 = 7 ∧ n8 = 5) ∨ (n3 = 15 ∧ n8 = 2)`, that strict non-Abelian
       asymptotic freedom (`b2_adj n3 < 0 ∧ b3_adj n8 < 0`) **UNIQUELY** selects **`(n3, n8) = (7, 5)`**,
       while the unique integer rival `(15, 2)` violates `SU(2)_L` asymptotic freedom
       (`b2_adj 15 = 11 / 6 > 0`), and certifies all four Witness-B conditions simultaneously:
       1. `3 * 7 + 8 * 5 + 1 = 62` (`Str[1] = 0`),
       2. `b2_adj 7 = -5 / 6 < 0` and `b3_adj 5 = -9 / 2 < 0` (strict asymptotic freedom),
       3. `bRatioAdj 7 5 = 55 / 74` and `7172 / 10000 < bRatioAdj 7 5` (exceeding PDG 2024
          `B_obs = 0.7172`, permitting `M_thr > M_Z` exact unification),
       4. unique rival rejection `3 * 15 + 8 * 2 + 1 = 62 ∧ b2_adj 15 = 11 / 6 > 0`.
     - **Extended `n1 ≤ 2` Uniqueness (`diophantine_uniqueness_witness_b_n1_le_2`):** proves that
       for ALL `n1 ≤ 2`,
       `3 n3 + 8 n8 + n1 = 62 ∧ b2_adj n3 < 0 ∧ b3_adj n8 < 0 ∧ 7172/10000 < bRatioAdj n3 n8 ↔ (n3 = 7 ∧ n8 = 5 ∧ n1 = 1)`,
       explicitly rejecting the sole AF solutions at `n1 = 0` (`(2, 7)`, `B = 5/33 < 7172/10000`)
       and `n1 = 2` (`(4, 6)`, `B = 65/178 < 7172/10000`).
     - **HONEST DISCLOSURE ON UNCONSTRAINED `n1 ≥ 3`:** Leaving `n1 ≥ 3` unconstrained admits 26
       additional asymptotically free + `B > 0.7172` integer solutions of `3 n3 + 8 n8 + n1 = 62`
       starting at `(9, 4, 3)` and `(8, 4, 6)`; uniqueness holds specifically under the
       minimal-singlet `n1 = 1` (and extended `n1 ≤ 2`) assumption.
   - **1B. Complete Fixed-Singlet-Slice Classification for 16-Weyl `+3 ν_R` `Str[1] = 0`
     (`3 n3 + 8 n8 + n1 = 68`, linked to Mod 43 `28 - 96 = -68`):**
     proves for the two physically motivated fixed-singlet slices:
     - minimal singlet slice `n1 = 1` (`3 n3 + 8 n8 + 1 = 68`): exhaustive integer solutions
       `{(1, 8), (9, 5), (17, 2)}`, and imposing `b2_adj n3 < 0 ∧ b3_adj n8 < 0 ∧ 7172/10000 < bRatioAdj n3 n8`
       **UNIQUELY** selects **`(n3, n8) = (9, 5)`** (`b2 = -1/6 < 0`, `b3 = -9/2 < 0`,
       `B = 65/64 > 7172/10000`), rejecting `(1, 8)` (`B = 5/208 < 7172/10000`) and `(17, 2)`
       (`b2 = 5/2 > 0`);
     - `n1 = 7` slice (`1` `ℤ₂`-odd DM singlet + `3` complex scalar partners of `3 ν_R`):
       `3 n3 + 8 n8 + 7 = 68 ↔ 3 n3 + 8 n8 = 61`, again **UNIQUELY** selecting
       **`(n3, n8, n1) = (7, 5, 7)`** under `b2_adj n3 < 0 ∧ b3_adj n8 < 0`.
   - **1C. Exact 1-Loop Threshold Unification-Scale Lock & `M_thr → M_U` Monotonicity:**
     defines `invAlphaThr aZ bSM bAdj tThr tGap := aZ - (bSM / (2 π)) tThr - (bAdj / (2 π)) tGap`
     (`tThr = ln(M_thr / M_Z)`, `tGap = ln(M_U / M_thr)`), proves the exact non-singular `2 × 2`
     Jacobian determinant **`det = 116 / 15 ≠ 0`** for Witness B `(7, 5, 1)`, proves **existence
     and uniqueness** of `(tThr, tGap, aU)` for ANY fixed `(a1, a2, a3)` at `M_Z` with zero
     continuous free parameters, proves strict physical positivity `0 < tThr ∧ 0 < tGap` iff
     `115 / 218 < (a2 - a3) / (a1 - a2) < 55 / 74` (for all `a2 < a1`, explicitly satisfied by PDG
     `7172 / 10000`), and proves exact `M_thr → M_U` negative slope `-(35 / 74) < 0` along the
     `α_1 = α_2` locus.
   - **HARD BOUNDARY:** Proves exact 1-loop rational beta-function Diophantine classification under
     minimal-singlet (`n1 = 1`, extended to `n1 ≤ 2`) and fixed-singlet (`n1 = 1, 7`) slices
     (explicitly noting that unconstrained `n1 ≥ 3` admits 26 additional AF + `B > 0.7172`
     solutions starting at `(9, 4, 3)` and `(8, 4, 6)`), plus linear threshold unification algebra;
     does NOT include 2-loop RG running, Yukawa feedback, multiplet mass splittings, or proton-decay
     lifetime bounds.

2. **Part 2 — Exact `ε_GW`-Cancellation Theorem & `A₄ = SU(5)` Quantized Froggatt–Nielsen
   Power-Law Collapse (`root := .mathematics`, chaining Mod 53 `kL_GW` & Mod 54 `fIRSq`):**
   - Defines `quantizedC q ε := 1 / 2 + q * ε` (coupling bulk localization mass `c = 1/2 + q ε` to
     the exact Goldberger–Wise anomalous dimension `ε` around the conformal fixed point `c_0 = 1/2`)
     and the `ε`-independent Froggatt–Nielsen profile
     `fnProfile q R := if q = 0 then 1 / Real.log R else (2 * q) / (R ^ (2 * q) - 1)`.
   - **2A. Exact `ε_GW` Cancellation Across ALL Regimes (UV `q > 0`, Conformal `q = 0`, IR `q < 0`):**
     for ALL `ε > 0` and `0 < K_IR < K_UV`:
     1. Exact exponent cancellation:
        `(2 * quantizedC q ε - 1) * kL_GW ε K_UV K_IR = 2 * q * Real.log (K_UV / K_IR)`
        (identically independent of `ε`);
     2. Universal single-profile factorization `fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) = ε * fnProfile q (K_UV / K_IR)`
        with explicit UV (`(2 q ε) / ((K_UV / K_IR)^(2 q) - 1)`), conformal (`ε / log(K_UV / K_IR)`),
        and IR (`(-2 q ε) / (1 - (K_IR / K_UV)^(-2 q))`) closed forms;
     3. **Exact Ratio Cancellation (ZERO `ε` and ZERO `kL_GW` dependence!):**
        - universal: `fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR) / fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) = fnProfile q₁ (K_UV / K_IR) / fnProfile q₂ (K_UV / K_IR)`,
        - UV (`q₁ > 0, q₂ > 0`): `= (q₁ / q₂) * (((K_UV / K_IR)^(2 q₂) - 1) / ((K_UV / K_IR)^(2 q₁) - 1))`,
        - IR (`q₁ < 0, q₂ < 0`): `= (q₁ / q₂) * ((1 - (K_IR / K_UV)^(-2 q₂)) / (1 - (K_IR / K_UV)^(-2 q₁)))`,
        - conformal-vs-UV (`q > 0`): `= ((K_UV / K_IR)^(2 q) - 1) / (2 q * log(K_UV / K_IR))`;
     4. Strict hierarchy ordering: `q₁ < q₂ → 0 < fnProfile q₂ (K_UV / K_IR) < fnProfile q₁ (K_UV / K_IR)`
        and `fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) < fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR)`.
   - **2B. `A₄ = SU(5)` Multiplet Lock — Quadratic Up-Quark Scaling, Bare Overlap `b–τ` Equality,
     Flavor-Flat `5̄` PMNS Anarchy, Hierarchical `10`-Multiplet Overlap-Ratio Ladder & Honest
     `SU(5)` Flavor-Tension Disclosures:**
     defines `su5Overlap`, `su5UpYukawa`, `su5DownYukawa`, `su5LeptonYukawa` for 3-generation
     multiplet charges `q10, q5b : Fin 3 → ℝ` (`10_i = (Q_i, u_i^c, e_i^c)`, `5̄_i = (d_i^c, L_i)`):
     1. Up-type Yukawa ratios scale quadratically in `10` and are identically `ε`-independent;
     2. Bare `SU(5)` overlap-factor equality `su5DownYukawa = su5LeptonYukawa` (and identical ratios)
        across all generations under equal unit 5D Yukawas;
     3. Flavor-flat `5̄` (`q5b 0 = q5b 1 = q5b 2`) forces `f5b i / f5b j = 1` (`O(1)` anarchic PMNS
        mixing) while hierarchical `q10 2 < q10 1 < q10 0` forces strictly hierarchical
        `10`-multiplet overlap ratios (`f10 0 / f10 1 < 1`, `f10 1 / f10 2 < 1`,
        `f10 0 / f10 2 < f10 1 / f10 2`);
     4. Exact `K_UV = 10 * K_IR` Witness-B certificate at `witnessBq10 = ![3, 1, -(1/2)]` (for ALL
        `ε > 0`, `K_IR > 0`, ZERO continuous flavor knobs):
        - up-quark mass span `= 185185 > 10^5`,
        - exact `10`-multiplet overlap-ratio ladder squares `1 / 55`, `1 / 3367`, `1 / 185185`
          giving `1 / 8 < f10 1 / f10 2 < 1 / 7` (`≈ 0.135`),
          `1 / 60 < f10 0 / f10 1 < 1 / 55` (`≈ 0.0172`), and
          `1 / 450 < f10 0 / f10 2 < 1 / 400` (`≈ 0.00232`).
   - **HONEST `SU(5)` FLAVOR-TENSION DISCLOSURES & HARD BOUNDARY:**
     - **CKM-inversion tension (`witnessBq10`):** At `q10 = (3, 1, -1/2)` with `K_UV = 10 K_IR`,
       `f10 0 / f10 1 ≈ 0.0172` is `~13×` below PDG `|V_us| ≈ 0.225` and inverted relative to
       `f10 1 / f10 2 ≈ 0.135` (`~3.2×` above PDG `|V_cb| ≈ 0.042`), reflecting the classic `SU(5)`
       `10`-multiplet unification tension (`V_us ~ √(m_u / m_c) ≈ 0.04 ≪ 0.225`); reproducing
       physical `V_us, V_cb` requires either split `Q_i / u_i^c` bulk charges or `O(10)` anarchic
       5D Yukawa ratios.
     - **Georgi–Jarlskog (1979) obstruction (`su5DownYukawa = su5LeptonYukawa`):** Generation-by-generation
       equality `su5DownYukawa = su5LeptonYukawa` holds only for the bare `SU(5)` overlap-factor
       skeleton under equal unit 5D Yukawas; realistic 1st/2nd-generation masses (`m_μ / m_s ≈ 3`,
       `m_e / m_d ≈ 1/3` at `M_U`) require breaking `m_μ = m_s, m_e = m_d` via distinct `O(1)`
       anarchic 5D Yukawas after `SU(5)` breaking or a `45_H` / Georgi–Jarlskog operator.
     - Does NOT derive the discrete charge assignment `q_i` from a 5D lattice action, compute `O(1)`
       anarchic Yukawa matrix diagonalizations, or include 4D RG running of `m_b / m_τ`.

3. **Part 3 — Exact `y_ν`- & `M_R`-Independent 1-Loop `Y_ν† Y_ν` Radiative Resonant Leptogenesis,
   Candidate Radiative Inflation Scaling & Exact Irreducible Non-Custodial Pareto Wall
   (`root := .mathematics`, chaining Mod 54, Mod 55 & Mod 59):**
   - **3A. Exact 1-Loop Neutrino Dirac-Yukawa (`Y_ν† Y_ν`) RG Majorana Splitting & Zero-Parameter
     Resonant Ratio Cancellation Theorem:**
     In SM + Type-I seesaw, `N_R` is a complete `SU(3)_c × SU(2)_L × U(1)_Y` gauge singlet whose
     exact 1-loop Majorana mass RGE `16 π² dM_R / d ln μ = (Y_ν† Y_ν) M_R + M_R (Y_ν† Y_ν)^T` is
     driven **exclusively by `Y_ν† Y_ν`** (charged-lepton `y_τ²` enters the 1-loop RGE of `Y_ν`,
     generating radiative CP phases, and feeds into `M_R` splitting only at 2-loop
     `O(Y_ν² y_τ² / (16 π²)²)`).
     Defines:
     - `radiativeSplitting cRG y_nu M_U M_R := (cRG * y_nu ^ 2 / (16 π²)) * log (M_U / M_R)`,
     - `majoranaDecayWidth y_nu M_R := y_nu ^ 2 * M_R / (8 π)`.
     Proves:
     1. Strict positivity & strict monotonicity of `radiativeSplitting`;
     2. **Exact Zero-Parameter Cancellation Theorem (`radiative_resonant_ratio_cancellation`):**
        for ALL `cRG > 0`, `y_nu ≠ 0`, `0 < M_R < M_U`, with
        `Δ_rad := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R` and
        `Γ := majoranaDecayWidth y_nu M_R`:
        - **`Δ_rad / Γ = (cRG / π) * log (M_U / M_R)`** — BOTH `y_nu²` AND `M_R` cancel identically!
        - **`resonantReg Δ_rad Γ = ((cRG / π) * log (M_U / M_R)) / (((cRG / π) * log (M_U / M_R))² + 1)`**
          — completely independent of `y_nu` and `M_R`!
     3. Kernel-certified Witness-B RG log enclosure `32 < log ((418 * 10^15) / 5000) < 33` and
        exact `y_nu`-independent Witness-B resonance certificate (for ALL `y_nu ≠ 0`, `cRG = 1`):
        - **`10 < Δ_rad / Γ < 11`**,
        - **`1 / 12 < resonantReg Δ_rad Γ < 1 / 10`** (`≈ 0.097`, within `~5×` of the maximal
          Pilaftsis–Underwood peak `1/2`, with ZERO bare UV splitting and ZERO sensitivity to `y_nu`!);
     4. Quasi-lepton-number-conserving / inverse-seesaw Dirac-Yukawa splitting benchmarks:
        - `y_nu = 1/100`: `1 / 10^5 < radiativeSplitting 1 (1/100) (418 * 10^15) 5000 < 3 / 10^5` (`~2.03 × 10⁻⁵`),
        - `y_nu = 6/10000`: `5 / 10^8 < radiativeSplitting 1 (6/10000) (418 * 10^15) 5000 < 1 / 10^7` (`~7.31 × 10⁻⁸`);
        plus general `O(1)` matching band `Γ / 2 ≤ Δ_rad ≤ 2 Γ → 2 / 5 ≤ resonantReg Δ_rad Γ`.
   - **3B. Candidate Radiative Inflation-Scale Relation (`radiativeLoopFactor`, STRICT HONESTY):**
     defines `radiativeLoopFactor invAlphaU := 1 / (4 π invAlphaU)`, proves strict antitonicity
     on `(0, ∞)` and Witness-B 2-loop unification enclosure for ALL `invAlphaU ∈ [245/10, 265/10]`:
     - `29 / 10000 < radiativeLoopFactor invAlphaU < 33 / 10000` (matching Planck `V_0^{1/4} / M_Pl ≈ 3.25 × 10⁻³`),
     - `8 / 10^6 < (radiativeLoopFactor invAlphaU)^2 < 11 / 10^6` (order-matching, within `~15%` of Starobinsky `M_scal / M_Pl ≈ 1.22 × 10⁻⁵`),
     - `7 / 10^11 < (radiativeLoopFactor invAlphaU)^4 < 12 / 10^11` (bracketing Planck `λ_K / ξ² ≈ 1.12 × 10⁻¹⁰`).
     **STRICT HONESTY DISCLOSURE:** Registered explicitly as a *candidate radiative scaling relation*
     only — a 1-loop Coleman–Weinberg potential scales as `α_U / (4 π) ~ 3 × 10⁻³`, NOT
     `(α_U / (4 π))⁴ ~ 10⁻¹⁰`, so deriving `10⁻¹⁰` rigorously from first principles still requires
     either a 2-loop quartic + `ξ ~ 4 π / α_U` or a dynamical scalaron mass derivation!
   - **3C. Exact Irreducible Non-Custodial Little-Hierarchy & Quark-FCNC Pareto Wall (chaining
     Mod 55 & Mod 54):**
     re-chains Mod 55's exact scale-independent invariant
     `obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW = (π / (2 cWsq)) * T * (1 - exp(-2 T))`
     and certifies across the Witness-B throat `T ∈ [35, 38]` (`cWsq = 77 / 100`) that
     `712 / 10 < obliqueT_RS * deltaIR < 78` and `obliqueT_RS ≤ 6 / 100 → 1180 < deltaIR`
     (irreducible `≤ 0.085%` bare non-custodial little hierarchy), paired directly with Mod 54's
     exact `ε_K` quark-FCNC wall `rsC4FromMasses ≤ C_max ↔ 2 g_s² T m_d m_s / (v_EW² C_max) ≤ M_KK² Y_star²`.
   - **HARD BOUNDARY:** Evaluates leading-log 1-loop `Y_ν† Y_ν` RG Majorana splitting (explicitly
     noting charged-lepton `y_τ²` enters the 1-loop RGE of `Y_ν` and feeds into `M_R` splitting only
     at 2-loop `O(Y_ν² y_τ² / (16 π²)²)`), algebraic powers of `α_U / (4 π)` (explicitly flagged as
     candidate radiative scaling, NOT dynamically derived), and tree-level non-custodial BPRS +
     RS-GIM Pareto walls; does NOT solve full coupled 2-loop seesaw RGEs, derive the inflationary
     amplitude dynamically, or compute custodial `SO(4)` bulk oblique loops.

4. **Part 4 — Pure Coordination-Number `Spine.clr` Fixed Points (`r_4D = 5`, `r_5D = 7`) &
   Unified Zero-Parameter Reduction Master Bridge (`root := .rooted` via
   `Foundation.Rung0.{capital, Spine.clr}`, `Foundation.Bessel.{R0, scha_sharp, R0_deriv_pos}`,
   and Modules 43, 47, 49, 53, 54, 55, 58, 59):**
   - **4A. Universal Exact Analytic `Spine.clr` Fixed-Point Sandwich:**
     from `Foundation.Bessel.scha_sharp` (`K (1 - R0(K)²) < 2 R0(K)`) and
     `Foundation.Bessel.R0_deriv_pos` (`0 < 1 - R0(K)² - R0(K) / K`), proves for EVERY `r > 4`,
     `η > 0`, and positive equilibrium `K > 0` solving `Spine.clr η (1 / r) 0 K = 0`:
     **`r * (r - 4) / 4 < K ^ 2 ∧ K ^ 2 < r * (r - 2) / 4`** (equivalently
     `√(r (r - 4)) / 2 < K < √(r (r - 2)) / 2`), completely analytic with zero numerical quadrature!
   - **4B. Zero-Knob Pure Coordination-Number `Spine.clr` Fixed Points (`r_4D = 5` `4-Diamond` 4D
     brane vs. `r_5D = 7` `4-Diamond × ℤ` 5D bulk):**
     proves existence and uniqueness of `K_4D ∈ (0, 5/2)` and `K_5D ∈ (0, 7/2)` solving
     `Spine.clr η (1/5) 0 K_4D = 0` and `Spine.clr η (1/7) 0 K_5D = 0` with:
     - `5 / 4 < K_4D ^ 2 < 15 / 4` (hence `1 < K_4D < 2`),
     - `21 / 4 < K_5D ^ 2 < 35 / 4` (hence `2 < K_5D < 3`),
     - `7 / 5 < (K_5D / K_4D) ^ 2 < 7` (hence **`7 / 6 < K_5D / K_4D < 8 / 3`** — ZERO continuous
       knobs; exact numerical values `K_4D ≈ 1.474`, `K_5D ≈ 2.770`, `K_5D / K_4D ≈ 1.879`!),
     - strict Coherence Capital ordering `0 < capital (R0 K_4D) K_4D < capital (R0 K_5D) K_5D`,
     - strict positive GW thickness `0 < kL_GW ε K_5D K_4D`, AND exact `ε_GW`-canceling
       Froggatt–Nielsen fermion ratio evaluated directly on `(K_5D, K_4D)`!
   - **4C. Unified Zero-Parameter Reduction Master Theorem (`clr_zero_parameter_reduction_master_bridge`):**
     cleanly separates quantifier scopes across 7 top-level conjuncts on ONE `Spine.clr` substrate:
     (1) subcritical melt collapse (`0 < r ≤ 4`),
     (2) pure coordination-number fixed points `(r_4D = 5, r_5D = 7)` with `7/6 < K_5D / K_4D < 8/3`,
         `0 < capital(K_4D) < capital(K_5D)`, `0 < kL_GW ε K_5D K_4D`, and `ε_GW`-canceling flavor ratio,
     (3) minimal-singlet (`n1 = 1` & `n1 ≤ 2`) Diophantine uniqueness of Witness B `(7, 5, 1)` +
         16-Weyl fixed-singlet slices (`n1 = 1 → (9, 5)`, `n1 = 7 → (7, 5)`) + `det = 116 / 15`
         unification-scale lock,
     (4) locked `K_UV = 10 * K_IR` Witness-B `Spine.clr` throat (`35 < T_GW < 38`, binding only
         `K_IR`/`T_GW`-dependent clauses): `A_4 = SU(5)` quantized Froggatt–Nielsen collapse
         (`185185 > 10^5` up-quark span + all three `10`-multiplet overlap ratios `(1/8, 1/7)`,
         `(1/60, 1/55)`, `(1/450, 1/400)`) + Mod 55 irreducible non-custodial Pareto wall
         (`71.2 < T_RS · Δ_IR < 78`, `obliqueT_RS ≤ 0.06 → Δ_IR > 1180`) evaluated directly on
         `T_GW` + Mod 54 `ε_K` quark-FCNC wall evaluated directly on `T_GW`,
     (5) `K_IR`-independent exact `y_ν`- & `M_R`-independent 1-loop `Y_ν† Y_ν` radiative resonant
         leptogenesis bridge wiring `Δ_rad` and `Γ = majoranaDecayWidth` directly into Mod 59's
         `resonantReg` (`∀ y_nu ≠ 0, 10 < Δ_rad / Γ < 11 ∧ 1/12 < resonantReg Δ_rad Γ < 1/10`)
         plus Dirac-Yukawa benchmarks, Mod 59 `cSphaleron 3 1 = 28/79`, and Planck `η_B`,
     (6) `K_IR`-independent candidate radiative inflation scaling `(α_U / (4 π))⁴ ∈ (7×10⁻¹¹, 12×10⁻¹¹)`
         (explicitly marked candidate), and
     (7) `K_IR`-independent Mod 58 `Str[1] = 0` singlet DM thermal plateau.
   - **HARD BOUNDARY:** Pure coordination-number fixed points `(5, 7)` yield
     `K_5D / K_4D ∈ (7/6, 8/3)` (`ln(K_5D / K_4D) ≈ 0.631`, `~3.65×` smaller than `ln 10 ≈ 2.303`,
     so hitting `T_GW ∈ (35, 38)` at `r = (5, 7)` requires smaller `ε ~ 0.017` whereas
     `K_UV = 10 K_IR` hits `(35, 38)` at `ε_half ≈ 0.0616`); Diophantine uniqueness assumes
     minimal singlet `n1 = 1` (or `n1 ≤ 2`, with 26 unconstrained `n1 ≥ 3` solutions); `witnessBq10`
     exhibits the classic `SU(5)` `10`-multiplet CKM-inversion tension and bare `su5DownYukawa = su5LeptonYukawa`
     requires Georgi–Jarlskog / anarchic breaking for generations 1–2; does NOT dynamically derive
     the bulk anomalous dimension `ε`, discrete `SU(5)` charges `q_i`, or the `10⁻¹⁰` inflationary
     amplitude from Rung-0 microscopic oscillator dynamics.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2, 3`
`root := .mathematics`, `Part 4` `root := .rooted`; completely kernel-certified with zero
placeholders, zero custom axioms, zero warnings, zero compiler option overrides, and zero global
instances; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.AnomalyLedgerHoppingHexagonAndValleyObstructions
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra
import Foundation.Rung2_Matter_3D.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
import Foundation.Rung2_Matter_3D.WarpedFermionLocalizationFlavorHierarchyAndRsGim
import Foundation.Rung2_Matter_3D.ElectroweakPrecisionHiggsPngbAndLittleHierarchy
import Foundation.Rung2_Matter_3D.DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection
import Foundation.Rung2_Matter_3D.NeutrinoSeesawPmnsAndResonantLeptogenesis

namespace Foundation.Rung2.ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions
  (sm_actual_supertrace_nonzero)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (F_Bessel guardrail3_conformal_coherence_breathing_and_radion_obstruction)
open Foundation.Rung2.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra
  (specPlanckAdjoint totalStr1 witness_specPlanckAdjoint_exact)
open Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
  (V_GW_lead kL_GW ε_half clr_supercritical_ordered_pair_exists
   clr_coherence_boundary_goldberger_wise_hierarchy)
open Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim
  (fIRSq fIR fIRSq_pos fIRSq_strictAnti fIRSq_at_kL_GW_ne_half
   rsC4FromMasses rsC4FromMasses_le_iff)
open Foundation.Rung2.ElectroweakPrecisionHiggsPngbAndLittleHierarchy
  (obliqueT_RS deltaIR obliqueT_RS_mul_deltaIR obliqueT_RS_le_iff_deltaIR_ge)
open Foundation.Rung2.DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection
  (singletAnnih singletSigmaSI relicDensity
   higgs_portal_singlet_relic_invariant_lz_reopening_and_unitarity)
open Foundation.Rung2.NeutrinoSeesawPmnsAndResonantLeptogenesis
  (resonantReg cSphaleron etaB_leptogenesis cSphaleron_sm_and_bounds
   witness_b_resonant_leptogenesis_planck_certificate
   clr_coherence_neutrino_leptogenesis_cosmology_closure_bridge)

noncomputable section

/-! ## Part 1 — Exact Minimal-Singlet (`n1 = 1`, Extended to `n1 ≤ 2`) Diophantine Uniqueness of Witness B `(7 Σ₃ + 5 Σ₈ + 1 S)` from `Str[1] = 0` + Asymptotic Freedom -/

section DiophantineWitnessBUniqueness

/-- 1-loop `U(1)_Y` (GUT-normalized) beta coefficient for SM + pure real `SU(2)_L`/`SU(3)_c`
adjoint fragments (`Δb_1 = 0`). -/
def b1_adj : ℝ := 41 / 10

/-- 1-loop `SU(2)_L` beta coefficient for SM + `n3` real scalar triplets `(1, 3)_0`:
`b2_adj n3 = -19/6 + n3/3`. -/
def b2_adj (n3 : ℕ) : ℝ := -(19 / 6) + (n3 : ℝ) / 3

/-- 1-loop `SU(3)_c` beta coefficient for SM + `n8` real scalar octets `(8, 1)_0`:
`b3_adj n8 = -7 + n8/2`. -/
def b3_adj (n8 : ℕ) : ℝ := -7 + (n8 : ℝ) / 2

/-- 1-loop `SU(5)` gauge-unification `B`-ratio `(b_2 - b_3) / (b_1 - b_2)` for SM + `(n3, n8)`
real adjoint scalars. -/
def bRatioAdj (n3 n8 : ℕ) : ℝ :=
  (b2_adj n3 - b3_adj n8) / (b1_adj - b2_adj n3)

/-- Exact 1-loop two-stage threshold running equation for `1 / α_i(M_U)` with SM running over
`tThr = ln(M_thr / M_Z)` and SM + BSM adjoint running over `tGap = ln(M_U / M_thr)`. -/
def invAlphaThr (aZ bSM bAdj tThr tGap : ℝ) : ℝ :=
  aZ - (bSM / (2 * Real.pi)) * tThr - (bAdj / (2 * Real.pi)) * tGap

/-- For every natural number `n3 : ℕ`, `10 * n3 ≠ 218` (since `218 ≡ 8 (mod 10)`). -/
lemma ten_mul_nat_ne_218 (n3 : ℕ) : (10 : ℝ) * (n3 : ℝ) ≠ 218 := by
  intro h
  have hnat : 10 * n3 = 218 := by exact_mod_cast h
  omega

/-- Exact rational closed form of `bRatioAdj n3 n8`:
`bRatioAdj n3 n8 = (115 + 10 * n3 - 15 * n8) / (218 - 10 * n3)`. -/
theorem bRatioAdj_eq (n3 n8 : ℕ) :
    bRatioAdj n3 n8 = (115 + 10 * (n3 : ℝ) - 15 * (n8 : ℝ)) / (218 - 10 * (n3 : ℝ)) := by
  have hden : (218 : ℝ) - 10 * (n3 : ℝ) ≠ 0 := by
    intro h0
    exact ten_mul_nat_ne_218 n3 (by linarith)
  have hden2 : b1_adj - b2_adj n3 = (218 - 10 * (n3 : ℝ)) / 30 := by
    unfold b1_adj b2_adj; ring
  have hnum : b2_adj n3 - b3_adj n8 = (115 + 10 * (n3 : ℝ) - 15 * (n8 : ℝ)) / 30 := by
    unfold b2_adj b3_adj; ring
  unfold bRatioAdj
  rw [hnum, hden2]
  field_simp [hden]

/-- Complete integer solution set of the 15-Weyl `Str[1] = 0` minimal-singlet (`n1 = 1`)
Diophantine equation `3 * n3 + 8 * n8 + 1 = 62` over `ℕ`: ONLY `(7, 5)` and `(15, 2)`. -/
theorem diophantine_15weyl_solutions (n3 n8 : ℕ) :
    3 * n3 + 8 * n8 + 1 = 62 ↔ (n3 = 7 ∧ n8 = 5) ∨ (n3 = 15 ∧ n8 = 2) := by
  omega

/-- Complete integer solution set of `3 * n3 + 8 * n8 + n1 = 62` over `ℕ` for all `n1 ≤ 2`:
- `n1 = 0`: `(2, 7)`, `(10, 4)`, `(18, 1)`;
- `n1 = 1`: `(7, 5)`, `(15, 2)`;
- `n1 = 2`: `(4, 6)`, `(12, 3)`, `(20, 0)`. -/
theorem diophantine_15weyl_n1_le_2_solutions (n3 n8 n1 : ℕ) (hn1 : n1 ≤ 2) :
    3 * n3 + 8 * n8 + n1 = 62 ↔
      (n3 = 2 ∧ n8 = 7 ∧ n1 = 0) ∨ (n3 = 10 ∧ n8 = 4 ∧ n1 = 0) ∨ (n3 = 18 ∧ n8 = 1 ∧ n1 = 0) ∨
      (n3 = 7 ∧ n8 = 5 ∧ n1 = 1) ∨ (n3 = 15 ∧ n8 = 2 ∧ n1 = 1) ∨
      (n3 = 4 ∧ n8 = 6 ∧ n1 = 2) ∨ (n3 = 12 ∧ n8 = 3 ∧ n1 = 2) ∨ (n3 = 20 ∧ n8 = 0 ∧ n1 = 2) := by
  constructor
  · intro h
    have hn8 : n8 ≤ 7 := by omega
    interval_cases n8 <;> interval_cases n1 <;> omega
  · rintro (⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩) <;> norm_num

/-- **Extended `n1 ≤ 2` Diophantine Uniqueness of Witness B `(7 Σ₃ + 5 Σ₈ + 1 S)`:**
For ALL `n1 ≤ 2`, requiring 15-Weyl `Str[1] = 0` (`3 n3 + 8 n8 + n1 = 62`), strict non-Abelian
asymptotic freedom (`b2_adj n3 < 0 ∧ b3_adj n8 < 0`), and `7172 / 10000 < bRatioAdj n3 n8`
holds iff **`(n3, n8, n1) = (7, 5, 1)`** (explicitly rejecting `n1 = 0 → (2, 7)` with
`B = 5/33 < 7172/10000` and `n1 = 2 → (4, 6)` with `B = 65/178 < 7172/10000`).
Note: leaving `n1 ≥ 3` unconstrained admits 26 additional AF + `B > 0.7172` solutions starting at
`(9, 4, 3)` and `(8, 4, 6)`. -/
theorem diophantine_uniqueness_witness_b_n1_le_2 :
    (∀ n3 n8 n1 : ℕ, n1 ≤ 2 →
      (3 * n3 + 8 * n8 + n1 = 62 ∧ b2_adj n3 < 0 ∧ b3_adj n8 < 0 ∧
        (7172 / 10000 : ℝ) < bRatioAdj n3 n8 ↔
        n3 = 7 ∧ n8 = 5 ∧ n1 = 1)) ∧
    (bRatioAdj 2 7 = 5 / 33 ∧ bRatioAdj 2 7 < 7172 / 10000 ∧
      bRatioAdj 4 6 = 65 / 178 ∧ bRatioAdj 4 6 < 7172 / 10000) := by
  refine ⟨?_, ?_⟩
  · intro n3 n8 n1 hn1
    constructor
    · rintro ⟨hEq, hb2, _hb3, hB⟩
      rcases (diophantine_15weyl_n1_le_2_solutions n3 n8 n1 hn1).mp hEq with
        ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ |
        h751 | ⟨rfl, rfl, rfl⟩ |
        ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩
      · exfalso; rw [bRatioAdj_eq] at hB; norm_num at hB
      · exfalso; unfold b2_adj at hb2; norm_num at hb2
      · exfalso; unfold b2_adj at hb2; norm_num at hb2
      · exact h751
      · exfalso; unfold b2_adj at hb2; norm_num at hb2
      · exfalso; rw [bRatioAdj_eq] at hB; norm_num at hB
      · exfalso; unfold b2_adj at hb2; norm_num at hb2
      · exfalso; unfold b2_adj at hb2; norm_num at hb2
    · rintro ⟨rfl, rfl, rfl⟩
      refine ⟨by norm_num, ?_, ?_, ?_⟩
      · unfold b2_adj; norm_num
      · unfold b3_adj; norm_num
      · rw [bRatioAdj_eq]; norm_num
  · refine ⟨?_, ?_, ?_, ?_⟩ <;> (rw [bRatioAdj_eq]; norm_num)

/-- **Theorem 1A — Exact Minimal-Singlet (`n1 = 1`) Diophantine Uniqueness of Witness B
`(7 Σ₃ + 5 Σ₈ + 1 S)` for 15-Weyl `Str[1] = 0` + Strict Non-Abelian Asymptotic Freedom:**
1. Under the minimal-singlet `n1 = 1` assumption (`3 n3 + 8 n8 + 1 = 62`), strict non-Abelian
   asymptotic freedom (`b2_adj n3 < 0 ∧ b3_adj n8 < 0`) **UNIQUELY** selects `(n3, n8) = (7, 5)`;
2. Simultaneous 4-fold Witness-B certificate:
   - `3 * 7 + 8 * 5 + 1 = 62` (matching Mod 43 `28 - 90 = -62` and Mod 49 `totalStr1 specPlanckAdjoint 0 false = 0`),
   - `b2_adj 7 = -5 / 6 < 0` and `b3_adj 5 = -9 / 2 < 0` (strict non-Abelian asymptotic freedom),
   - `bRatioAdj 7 5 = 55 / 74` and `7172 / 10000 < bRatioAdj 7 5` (exceeds PDG 2024 `B_obs`),
   - unique non-negative rival `(15, 2)` satisfies `3 * 15 + 8 * 2 + 1 = 62` and VIOLATES `SU(2)_L`
     asymptotic freedom (`b2_adj 15 = 11 / 6 > 0`).
(Extended to all `n1 ≤ 2` by `diophantine_uniqueness_witness_b_n1_le_2`; leaving `n1 ≥ 3`
unconstrained admits 26 additional AF + `B > 0.7172` solutions starting at `(9, 4, 3)` and
`(8, 4, 6)`.) -/
theorem diophantine_uniqueness_witness_b_15weyl :
    (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 1 = 62 → b2_adj n3 < 0 → b3_adj n8 < 0 →
      n3 = 7 ∧ n8 = 5) ∧
    (3 * 7 + 8 * 5 + 1 = 62 ∧
      (28 : ℤ) - 90 = -62 ∧
      totalStr1 specPlanckAdjoint 0 false = 0 ∧
      b2_adj 7 = -(5 / 6) ∧ b2_adj 7 < 0 ∧
      b3_adj 5 = -(9 / 2) ∧ b3_adj 5 < 0 ∧
      bRatioAdj 7 5 = 55 / 74 ∧ (7172 / 10000 : ℝ) < bRatioAdj 7 5) ∧
    (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 1 = 62 → (n3 = 7 ∧ n8 = 5) ∨ (n3 = 15 ∧ n8 = 2)) ∧
    (3 * 15 + 8 * 2 + 1 = 62 ∧ b2_adj 15 = 11 / 6 ∧ (0 : ℝ) < b2_adj 15) := by
  refine ⟨?_, ?_, fun n3 n8 h => (diophantine_15weyl_solutions n3 n8).mp h, ?_⟩
  · intro n3 n8 hEq hb2 _hb3
    rcases (diophantine_15weyl_solutions n3 n8).mp hEq with h75 | ⟨rfl, rfl⟩
    · exact h75
    · exfalso
      unfold b2_adj at hb2
      norm_num at hb2
  · refine ⟨by norm_num, sm_actual_supertrace_nonzero.2.2.1.1, witness_specPlanckAdjoint_exact.1,
      ?_, ?_, ?_, ?_, ?_, ?_⟩
    · unfold b2_adj; norm_num
    · unfold b2_adj; norm_num
    · unfold b3_adj; norm_num
    · unfold b3_adj; norm_num
    · rw [bRatioAdj_eq]; norm_num
    · rw [bRatioAdj_eq]; norm_num
  · refine ⟨by norm_num, ?_, ?_⟩
    · unfold b2_adj; norm_num
    · unfold b2_adj; norm_num

/-- Complete integer solution set of the 16-Weyl (`+3 ν_R`) minimal-singlet (`n1 = 1`) `Str[1] = 0`
Diophantine equation `3 * n3 + 8 * n8 + 1 = 68` over `ℕ`: ONLY `(1, 8)`, `(9, 5)`, and `(17, 2)`. -/
theorem diophantine_16weyl_n1_eq_1_solutions (n3 n8 : ℕ) :
    3 * n3 + 8 * n8 + 1 = 68 ↔ (n3 = 1 ∧ n8 = 8) ∨ (n3 = 9 ∧ n8 = 5) ∨ (n3 = 17 ∧ n8 = 2) := by
  omega

/-- **Theorem 1B — Complete Fixed-Singlet-Slice Diophantine Classification for 16-Weyl (`+3 ν_R`)
`Str[1] = 0` (`3 n3 + 8 n8 + n1 = 68`, linked to Mod 43 `28 - 96 = -68`):**
1. Fixed minimal-singlet slice `n1 = 1` (`3 n3 + 8 n8 + 1 = 68`): requiring asymptotic freedom
   (`b2_adj n3 < 0 ∧ b3_adj n8 < 0`) and `7172 / 10000 < bRatioAdj n3 n8` **UNIQUELY** selects
   **`(n3, n8) = (9, 5)`** (`b2 = -1/6 < 0`, `b3 = -9/2 < 0`, `B = 65/64 > 7172/10000`), while
   `(1, 8)` fails `B = 5/208 < 7172/10000` and `(17, 2)` fails `SU(2)_L` asymptotic freedom
   (`b2 = 5/2 > 0`);
2. Fixed `n1 = 7` slice (`1` `ℤ₂`-odd DM singlet + `3` complex scalar partners of `3 ν_R`):
   `3 n3 + 8 n8 + 7 = 68` reduces identically to `3 n3 + 8 n8 = 61`, again **UNIQUELY** selecting
   **`(n3, n8, n1) = (7, 5, 7)`** under `b2_adj n3 < 0 ∧ b3_adj n8 < 0`. -/
theorem diophantine_classification_16weyl :
    ((28 : ℤ) - 96 = -68) ∧
    (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 1 = 68 →
      b2_adj n3 < 0 → b3_adj n8 < 0 → (7172 / 10000 : ℝ) < bRatioAdj n3 n8 →
      n3 = 9 ∧ n8 = 5) ∧
    (3 * 9 + 8 * 5 + 1 = 68 ∧
      b2_adj 9 = -(1 / 6) ∧ b2_adj 9 < 0 ∧
      b3_adj 5 = -(9 / 2) ∧ b3_adj 5 < 0 ∧
      bRatioAdj 9 5 = 65 / 64 ∧ (7172 / 10000 : ℝ) < bRatioAdj 9 5) ∧
    (bRatioAdj 1 8 = 5 / 208 ∧ bRatioAdj 1 8 < 7172 / 10000 ∧
      b2_adj 17 = 5 / 2 ∧ (0 : ℝ) < b2_adj 17) ∧
    (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 7 = 68 ↔ 3 * n3 + 8 * n8 = 61) ∧
    (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 7 = 68 → b2_adj n3 < 0 → b3_adj n8 < 0 →
      n3 = 7 ∧ n8 = 5) := by
  refine ⟨sm_actual_supertrace_nonzero.2.2.2.1.1, ?_, ?_, ?_, fun n3 n8 => by omega, ?_⟩
  · intro n3 n8 hEq hb2 _hb3 hB
    rcases (diophantine_16weyl_n1_eq_1_solutions n3 n8).mp hEq with
      ⟨rfl, rfl⟩ | h95 | ⟨rfl, rfl⟩
    · exfalso
      rw [bRatioAdj_eq] at hB
      norm_num at hB
    · exact h95
    · exfalso
      unfold b2_adj at hb2
      norm_num at hb2
  · refine ⟨by norm_num, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · unfold b2_adj; norm_num
    · unfold b2_adj; norm_num
    · unfold b3_adj; norm_num
    · unfold b3_adj; norm_num
    · rw [bRatioAdj_eq]; norm_num
    · rw [bRatioAdj_eq]; norm_num
  · refine ⟨?_, ?_, ?_, ?_⟩
    · rw [bRatioAdj_eq]; norm_num
    · rw [bRatioAdj_eq]; norm_num
    · unfold b2_adj; norm_num
    · unfold b2_adj; norm_num
  · intro n3 n8 hEq hb2 hb3
    have h62 : 3 * n3 + 8 * n8 + 1 = 62 := by omega
    exact diophantine_uniqueness_witness_b_15weyl.1 n3 n8 h62 hb2 hb3

/-- **Theorem 1C — Exact Non-Singular 1-Loop Unification-Scale Lock & `M_thr → M_U` Monotonicity
for Witness B `(7, 5, 1)`:**
For fixed 1-loop couplings `(a1, a2, a3)` at `M_Z` (`a_i = α_i⁻¹(M_Z)`):
1. The `2 × 2` Witness-B threshold unification Jacobian has exact nonzero determinant
   `det = (b1_SM - b2_SM)(b2_adj(7) - b3_adj(5)) - (b1_adj - b2_adj(7))(b2_SM - b3_SM) = 116 / 15 ≠ 0`;
2. There exist **UNIQUE** `(tThr, tGap, aU)` solving the 3-coupling unification system
   `invAlphaThr a_i b_i^SM b_i^adj tThr tGap = aU` (`i = 1, 2, 3`), with explicit closed forms
   `tThr = (2 π / (116 / 15)) * ((11 / 3) * (a1 - a2) - (74 / 15) * (a2 - a3))` and
   `tGap = (2 π / (116 / 15)) * (-(23 / 6) * (a1 - a2) + (109 / 15) * (a2 - a3))` (zero continuous
   free parameters!);
3. Under `a2 < a1`, strict physical scale ordering `0 < tThr ∧ 0 < tGap` (`M_Z < M_thr < M_U`)
   holds iff `115 / 218 < (a2 - a3) / (a1 - a2) < 55 / 74` (explicitly satisfied by PDG
   `7172 / 10000`);
4. Along the `α_1(M_U) = α_2(M_U)` locus, total unification log-scale `tU = tThr + tGap` is a
   strictly decreasing affine function of `tThr` with exact negative slope `-(35 / 74) < 0`. -/
theorem witness_b_unification_scales_uniquely_determined :
    ((b1_adj - b2_adj 0) * (b2_adj 7 - b3_adj 5) -
      (b1_adj - b2_adj 7) * (b2_adj 0 - b3_adj 0) = 116 / 15 ∧
      ((116 / 15 : ℝ) ≠ 0)) ∧
    (∀ a1 a2 a3 : ℝ,
      let tThrStar : ℝ := (2 * Real.pi / (116 / 15)) * ((11 / 3) * (a1 - a2) - (74 / 15) * (a2 - a3))
      let tGapStar : ℝ := (2 * Real.pi / (116 / 15)) * (-(23 / 6) * (a1 - a2) + (109 / 15) * (a2 - a3))
      let aUStar : ℝ := invAlphaThr a1 b1_adj b1_adj tThrStar tGapStar
      (invAlphaThr a1 b1_adj b1_adj tThrStar tGapStar = aUStar ∧
        invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThrStar tGapStar = aUStar ∧
        invAlphaThr a3 (b3_adj 0) (b3_adj 5) tThrStar tGapStar = aUStar) ∧
      (∀ tThr tGap aU : ℝ,
        invAlphaThr a1 b1_adj b1_adj tThr tGap = aU →
        invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThr tGap = aU →
        invAlphaThr a3 (b3_adj 0) (b3_adj 5) tThr tGap = aU →
        tThr = tThrStar ∧ tGap = tGapStar ∧ aU = aUStar)) ∧
    (∀ a1 a2 a3 : ℝ, a2 < a1 →
      let tThrStar : ℝ := (2 * Real.pi / (116 / 15)) * ((11 / 3) * (a1 - a2) - (74 / 15) * (a2 - a3))
      let tGapStar : ℝ := (2 * Real.pi / (116 / 15)) * (-(23 / 6) * (a1 - a2) + (109 / 15) * (a2 - a3))
      (0 < tThrStar ∧ 0 < tGapStar) ↔
        (115 / 218 : ℝ) < (a2 - a3) / (a1 - a2) ∧ (a2 - a3) / (a1 - a2) < 55 / 74) ∧
    ((115 / 218 : ℝ) < 7172 / 10000 ∧ (7172 / 10000 : ℝ) < 55 / 74) ∧
    (∀ a1 a2 tThr₁ tGap₁ tThr₂ tGap₂ : ℝ,
      invAlphaThr a1 b1_adj b1_adj tThr₁ tGap₁ = invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThr₁ tGap₁ →
      invAlphaThr a1 b1_adj b1_adj tThr₂ tGap₂ = invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThr₂ tGap₂ →
      (tThr₂ + tGap₂) - (tThr₁ + tGap₁) = -(35 / 74) * (tThr₂ - tThr₁) ∧
      (tThr₁ < tThr₂ → tThr₂ + tGap₂ < tThr₁ + tGap₁)) := by
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hpi_pos : 0 < Real.pi := Real.pi_pos
  refine ⟨⟨by unfold b1_adj b2_adj b3_adj; norm_num, by norm_num⟩, ?_, ?_, by norm_num, ?_⟩
  · intro a1 a2 a3
    dsimp only
    set tThrStar : ℝ := (2 * Real.pi / (116 / 15)) * ((11 / 3) * (a1 - a2) - (74 / 15) * (a2 - a3))
    set tGapStar : ℝ := (2 * Real.pi / (116 / 15)) * (-(23 / 6) * (a1 - a2) + (109 / 15) * (a2 - a3))
    refine ⟨⟨rfl, ?_, ?_⟩, ?_⟩
    · unfold invAlphaThr b1_adj b2_adj
      dsimp only [tThrStar, tGapStar]
      field_simp [hpi]
      ring
    · unfold invAlphaThr b1_adj b3_adj
      dsimp only [tThrStar, tGapStar]
      field_simp [hpi]
      ring
    · intro tThr tGap aU h1 h2 h3
      have heq12 : invAlphaThr a1 b1_adj b1_adj tThr tGap =
          invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThr tGap := h1.trans h2.symm
      have heq23 : invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThr tGap =
          invAlphaThr a3 (b3_adj 0) (b3_adj 5) tThr tGap := h2.trans h3.symm
      unfold invAlphaThr b1_adj b2_adj at heq12
      unfold invAlphaThr b2_adj b3_adj at heq23
      have hlin12 : (109 / 15 : ℝ) * (tThr / (2 * Real.pi)) + (74 / 15) * (tGap / (2 * Real.pi)) =
          a1 - a2 := by
        have h' : a1 - a2 =
            ((41 / 10 : ℝ) - (-19 / 6 + (0 : ℕ) / 3)) * (tThr / (2 * Real.pi)) +
            ((41 / 10 : ℝ) - (-19 / 6 + (7 : ℕ) / 3)) * (tGap / (2 * Real.pi)) := by
          field_simp [hpi] at heq12 ⊢
          linarith
        norm_num at h'
        linarith
      have hlin23 : (23 / 6 : ℝ) * (tThr / (2 * Real.pi)) + (11 / 3) * (tGap / (2 * Real.pi)) =
          a2 - a3 := by
        have h' : a2 - a3 =
            ((-19 / 6 + (0 : ℕ) / 3 : ℝ) - (-7 + (0 : ℕ) / 2)) * (tThr / (2 * Real.pi)) +
            ((-19 / 6 + (7 : ℕ) / 3 : ℝ) - (-7 + (5 : ℕ) / 2)) * (tGap / (2 * Real.pi)) := by
          field_simp [hpi] at heq23 ⊢
          linarith
        norm_num at h'
        linarith
      have htThr : tThr = tThrStar := by
        have hx : (116 / 15 : ℝ) * (tThr / (2 * Real.pi)) =
            (11 / 3) * (a1 - a2) - (74 / 15) * (a2 - a3) := by
          linarith
        dsimp only [tThrStar]
        field_simp [hpi] at hx ⊢
        linarith
      have htGap : tGap = tGapStar := by
        have hy : (116 / 15 : ℝ) * (tGap / (2 * Real.pi)) =
            -(23 / 6) * (a1 - a2) + (109 / 15) * (a2 - a3) := by
          linarith
        dsimp only [tGapStar]
        field_simp [hpi] at hy ⊢
        linarith
      refine ⟨htThr, htGap, ?_⟩
      rw [← h1, htThr, htGap]
  · intro a1 a2 a3 h21
    dsimp only
    have hd12 : 0 < a1 - a2 := sub_pos.mpr h21
    have hfac : 0 < 2 * Real.pi / (116 / 15) := by positivity
    constructor
    · rintro ⟨hT, hG⟩
      have hT' : 0 < (11 / 3 : ℝ) * (a1 - a2) - (74 / 15) * (a2 - a3) :=
        pos_of_mul_pos_right hT hfac.le
      have hG' : 0 < -(23 / 6 : ℝ) * (a1 - a2) + (109 / 15) * (a2 - a3) :=
        pos_of_mul_pos_right hG hfac.le
      constructor
      · rw [lt_div_iff₀ hd12]; linarith
      · rw [div_lt_iff₀ hd12]; linarith
    · rintro ⟨hlo, hhi⟩
      rw [lt_div_iff₀ hd12] at hlo
      rw [div_lt_iff₀ hd12] at hhi
      exact ⟨mul_pos hfac (by linarith), mul_pos hfac (by linarith)⟩
  · intro a1 a2 tThr₁ tGap₁ tThr₂ tGap₂ h1 h2
    unfold invAlphaThr b1_adj b2_adj at h1 h2
    have heq1 : (109 / 15 : ℝ) * tThr₁ + (74 / 15) * tGap₁ = 2 * Real.pi * (a1 - a2) := by
      field_simp [hpi] at h1
      norm_num at h1
      linarith
    have heq2 : (109 / 15 : ℝ) * tThr₂ + (74 / 15) * tGap₂ = 2 * Real.pi * (a1 - a2) := by
      field_simp [hpi] at h2
      norm_num at h2
      linarith
    have hslope : (tThr₂ + tGap₂) - (tThr₁ + tGap₁) = -(35 / 74) * (tThr₂ - tThr₁) := by
      linarith
    refine ⟨hslope, fun hlt => by linarith⟩

/-- **Part 1 Headline Theorem (Module 60, `.mathematics`):**
Exact minimal-singlet (`n1 = 1`, extended to all `n1 ≤ 2`) Diophantine uniqueness of Witness B
`(7 Σ₃ + 5 Σ₈ + 1 S)` from 15-Weyl `Str[1] = 0` + non-Abelian asymptotic freedom, complete
fixed-singlet-slice 16-Weyl (`+3 ν_R`) Diophantine classification (`n1 = 1 → (9, 5)` and
`n1 = 7 → (7, 5)`), and exact non-singular (`det = 116 / 15`) 1-loop threshold unification-scale
determination with zero continuous free parameters. -/
theorem diophantine_uniqueness_witness_b_and_unification_scales :
    (∀ n3 n8 : ℕ,
      bRatioAdj n3 n8 = (115 + 10 * (n3 : ℝ) - 15 * (n8 : ℝ)) / (218 - 10 * (n3 : ℝ))) ∧
    ((∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 1 = 62 → b2_adj n3 < 0 → b3_adj n8 < 0 →
        n3 = 7 ∧ n8 = 5) ∧
      (3 * 7 + 8 * 5 + 1 = 62 ∧
        (28 : ℤ) - 90 = -62 ∧
        totalStr1 specPlanckAdjoint 0 false = 0 ∧
        b2_adj 7 = -(5 / 6) ∧ b2_adj 7 < 0 ∧
        b3_adj 5 = -(9 / 2) ∧ b3_adj 5 < 0 ∧
        bRatioAdj 7 5 = 55 / 74 ∧ (7172 / 10000 : ℝ) < bRatioAdj 7 5) ∧
      (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 1 = 62 → (n3 = 7 ∧ n8 = 5) ∨ (n3 = 15 ∧ n8 = 2)) ∧
      (3 * 15 + 8 * 2 + 1 = 62 ∧ b2_adj 15 = 11 / 6 ∧ (0 : ℝ) < b2_adj 15)) ∧
    ((∀ n3 n8 n1 : ℕ, n1 ≤ 2 →
        (3 * n3 + 8 * n8 + n1 = 62 ∧ b2_adj n3 < 0 ∧ b3_adj n8 < 0 ∧
          (7172 / 10000 : ℝ) < bRatioAdj n3 n8 ↔
          n3 = 7 ∧ n8 = 5 ∧ n1 = 1)) ∧
      (bRatioAdj 2 7 = 5 / 33 ∧ bRatioAdj 2 7 < 7172 / 10000 ∧
        bRatioAdj 4 6 = 65 / 178 ∧ bRatioAdj 4 6 < 7172 / 10000)) ∧
    (((28 : ℤ) - 96 = -68) ∧
      (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 1 = 68 →
        b2_adj n3 < 0 → b3_adj n8 < 0 → (7172 / 10000 : ℝ) < bRatioAdj n3 n8 →
        n3 = 9 ∧ n8 = 5) ∧
      (3 * 9 + 8 * 5 + 1 = 68 ∧
        b2_adj 9 = -(1 / 6) ∧ b2_adj 9 < 0 ∧
        b3_adj 5 = -(9 / 2) ∧ b3_adj 5 < 0 ∧
        bRatioAdj 9 5 = 65 / 64 ∧ (7172 / 10000 : ℝ) < bRatioAdj 9 5) ∧
      (bRatioAdj 1 8 = 5 / 208 ∧ bRatioAdj 1 8 < 7172 / 10000 ∧
        b2_adj 17 = 5 / 2 ∧ (0 : ℝ) < b2_adj 17) ∧
      (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 7 = 68 ↔ 3 * n3 + 8 * n8 = 61) ∧
      (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 7 = 68 → b2_adj n3 < 0 → b3_adj n8 < 0 →
        n3 = 7 ∧ n8 = 5)) ∧
    (((b1_adj - b2_adj 0) * (b2_adj 7 - b3_adj 5) -
        (b1_adj - b2_adj 7) * (b2_adj 0 - b3_adj 0) = 116 / 15 ∧
        ((116 / 15 : ℝ) ≠ 0)) ∧
      (∀ a1 a2 a3 : ℝ,
        let tThrStar : ℝ := (2 * Real.pi / (116 / 15)) * ((11 / 3) * (a1 - a2) - (74 / 15) * (a2 - a3))
        let tGapStar : ℝ := (2 * Real.pi / (116 / 15)) * (-(23 / 6) * (a1 - a2) + (109 / 15) * (a2 - a3))
        let aUStar : ℝ := invAlphaThr a1 b1_adj b1_adj tThrStar tGapStar
        (invAlphaThr a1 b1_adj b1_adj tThrStar tGapStar = aUStar ∧
          invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThrStar tGapStar = aUStar ∧
          invAlphaThr a3 (b3_adj 0) (b3_adj 5) tThrStar tGapStar = aUStar) ∧
        (∀ tThr tGap aU : ℝ,
          invAlphaThr a1 b1_adj b1_adj tThr tGap = aU →
          invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThr tGap = aU →
          invAlphaThr a3 (b3_adj 0) (b3_adj 5) tThr tGap = aU →
          tThr = tThrStar ∧ tGap = tGapStar ∧ aU = aUStar)) ∧
      (∀ a1 a2 a3 : ℝ, a2 < a1 →
        let tThrStar : ℝ := (2 * Real.pi / (116 / 15)) * ((11 / 3) * (a1 - a2) - (74 / 15) * (a2 - a3))
        let tGapStar : ℝ := (2 * Real.pi / (116 / 15)) * (-(23 / 6) * (a1 - a2) + (109 / 15) * (a2 - a3))
        (0 < tThrStar ∧ 0 < tGapStar) ↔
          (115 / 218 : ℝ) < (a2 - a3) / (a1 - a2) ∧ (a2 - a3) / (a1 - a2) < 55 / 74) ∧
      ((115 / 218 : ℝ) < 7172 / 10000 ∧ (7172 / 10000 : ℝ) < 55 / 74) ∧
      (∀ a1 a2 tThr₁ tGap₁ tThr₂ tGap₂ : ℝ,
        invAlphaThr a1 b1_adj b1_adj tThr₁ tGap₁ = invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThr₁ tGap₁ →
        invAlphaThr a1 b1_adj b1_adj tThr₂ tGap₂ = invAlphaThr a2 (b2_adj 0) (b2_adj 7) tThr₂ tGap₂ →
        (tThr₂ + tGap₂) - (tThr₁ + tGap₁) = -(35 / 74) * (tThr₂ - tThr₁) ∧
        (tThr₁ < tThr₂ → tThr₂ + tGap₂ < tThr₁ + tGap₁))) :=
  ⟨bRatioAdj_eq,
   diophantine_uniqueness_witness_b_15weyl,
   diophantine_uniqueness_witness_b_n1_le_2,
   diophantine_classification_16weyl,
   witness_b_unification_scales_uniquely_determined⟩

end DiophantineWitnessBUniqueness

/-! ## Part 2 — Exact `ε_GW`-Cancellation Theorem & `A₄ = SU(5)` Quantized Froggatt–Nielsen Power-Law Collapse -/

section EpsilonGwCancellationAndSu5Quantization

/-- Bulk fermion localization parameter quantized around the conformal fixed point `c_0 = 1/2`
in units of the Goldberger–Wise anomalous dimension `ε`: `quantizedC q ε = 1/2 + q * ε`. -/
def quantizedC (q ε : ℝ) : ℝ :=
  1 / 2 + q * ε

/-- Universal `ε_GW`-independent Froggatt–Nielsen power-law overlap factor for bulk charge `q : ℝ`
and UV/IR boundary coupling ratio `R = K_UV / K_IR > 1`:
`fnProfile q R = 1 / log R` if `q = 0`, else `(2 * q) / (R ^ (2 * q) - 1)`. -/
def fnProfile (q R : ℝ) : ℝ :=
  if q = 0 then 1 / Real.log R else (2 * q) / (R ^ (2 * q) - 1)

/-- Exact `ε_GW` cancellation in the warped fermion localization exponent `(2 c - 1) * kL_GW`:
for ALL `q : ℝ`, `ε > 0`, and `0 < K_IR < K_UV`,
`(2 * quantizedC q ε - 1) * kL_GW ε K_UV K_IR = 2 * q * Real.log (K_UV / K_IR)`. -/
theorem quantizedC_exponent_eps_cancellation (q : ℝ) {ε K_UV K_IR : ℝ}
    (hε : 0 < ε) :
    (2 * quantizedC q ε - 1) * kL_GW ε K_UV K_IR = 2 * q * Real.log (K_UV / K_IR) := by
  unfold quantizedC kL_GW
  field_simp [hε.ne']
  ring

/-- Universal single-profile `ε_GW` factorization across ALL regimes (`q > 0`, `q = 0`, `q < 0`):
`fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) = ε * fnProfile q (K_UV / K_IR)`. -/
theorem fIRSq_quantizedC_eq_eps_mul_fnProfile (q : ℝ) {ε K_UV K_IR : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (hord : K_IR < K_UV) :
    fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) = ε * fnProfile q (K_UV / K_IR) := by
  have hUV : 0 < K_UV := lt_trans hIR hord
  have hR : 1 < K_UV / K_IR := (one_lt_div hIR).mpr hord
  have hlog_pos : 0 < Real.log (K_UV / K_IR) := Real.log_pos hR
  by_cases hq : q = 0
  · subst hq
    unfold quantizedC fnProfile fIRSq kL_GW
    simp only [zero_mul, add_zero, ↓reduceIte]
    field_simp [hε.ne', hlog_pos.ne']
  · have hc_ne : quantizedC q ε ≠ 1 / 2 := by
      unfold quantizedC
      intro h0
      have hmul : q * ε = 0 := by linarith
      rcases mul_eq_zero.mp hmul with hq0 | hε0
      · exact hq hq0
      · exact hε.ne' hε0
    rw [fIRSq_at_kL_GW_ne_half hε hIR hord hc_ne]
    unfold fnProfile
    rw [if_neg hq]
    have h12c : 1 - 2 * quantizedC q ε = -(2 * q * ε) := by
      unfold quantizedC; ring
    have hexp : (1 - 2 * quantizedC q ε) / ε = -(2 * q) := by
      rw [h12c]; field_simp [hε.ne']
    have hrpow : (K_IR / K_UV) ^ (-(2 * q)) = (K_UV / K_IR) ^ (2 * q) := by
      rw [Real.rpow_def_of_pos (div_pos hIR hUV), Real.rpow_def_of_pos (div_pos hUV hIR),
        Real.log_div hIR.ne' hUV.ne', Real.log_div hUV.ne' hIR.ne']
      congr 1
      ring
    rw [hexp, h12c, hrpow]
    have hpow_ne1 : (K_UV / K_IR) ^ (2 * q) ≠ 1 := by
      rw [Real.rpow_def_of_pos (div_pos hUV hIR)]
      intro h1
      have h0 : Real.log (K_UV / K_IR) * (2 * q) = 0 :=
        Real.exp_injective (by simpa [Real.exp_zero] using h1)
      rcases mul_eq_zero.mp h0 with hl | h2q
      · exact hlog_pos.ne' hl
      · exact hq (by linarith)
    have hden1 : 1 - (K_UV / K_IR) ^ (2 * q) ≠ 0 := sub_ne_zero.mpr hpow_ne1.symm
    have hden2 : (K_UV / K_IR) ^ (2 * q) - 1 ≠ 0 := sub_ne_zero.mpr hpow_ne1
    field_simp [hden1, hden2]
    ring

/-- Strict positivity of `fnProfile q R` for ALL `q : ℝ` and ALL `R > 1`. -/
lemma fnProfile_pos (q : ℝ) {R : ℝ} (hR : 1 < R) : 0 < fnProfile q R := by
  have h := fIRSq_quantizedC_eq_eps_mul_fnProfile q (ε := 1) (K_UV := R) (K_IR := 1)
    one_pos one_pos hR
  simp only [one_mul, div_one] at h
  have hkL : 0 < kL_GW 1 R 1 := by
    unfold kL_GW
    rw [one_div_one, one_mul, div_one]
    exact Real.log_pos hR
  rw [← h]
  exact fIRSq_pos _ hkL

/-- Strict antitonicity of `fnProfile q R` in bulk charge `q` for ALL `R > 1`:
`q₁ < q₂ → fnProfile q₂ R < fnProfile q₁ R`. -/
lemma fnProfile_strictAnti {R q₁ q₂ : ℝ} (hR : 1 < R) (hq : q₁ < q₂) :
    fnProfile q₂ R < fnProfile q₁ R := by
  have h1 := fIRSq_quantizedC_eq_eps_mul_fnProfile q₁ (ε := 1) (K_UV := R) (K_IR := 1)
    one_pos one_pos hR
  have h2 := fIRSq_quantizedC_eq_eps_mul_fnProfile q₂ (ε := 1) (K_UV := R) (K_IR := 1)
    one_pos one_pos hR
  simp only [one_mul, div_one] at h1 h2
  have hkL : 0 < kL_GW 1 R 1 := by
    unfold kL_GW
    rw [one_div_one, one_mul, div_one]
    exact Real.log_pos hR
  rw [← h1, ← h2]
  exact fIRSq_strictAnti hkL (by unfold quantizedC; linarith)

/-- **Theorem 2A — Exact `ε_GW`-Cancellation Theorem Across UV (`q > 0`), Conformal (`q = 0`),
and IR (`q < 0`) Regimes:**
For ALL `ε > 0` and `0 < K_IR < K_UV`:
1. Exact exponent cancellation `(2 * quantizedC q ε - 1) * kL_GW ε K_UV K_IR = 2 q log(K_UV / K_IR)`;
2. Universal factorization `fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) = ε * fnProfile q (K_UV / K_IR)`
   with explicit UV (`q > 0`), conformal (`q = 0`), and IR (`q < 0`) closed forms;
3. **Exact Ratio Cancellation (ZERO `ε` and ZERO `kL_GW` dependence!):**
   - universal for ALL `q₁, q₂ : ℝ`,
   - explicit UV closed form for `q₁ > 0, q₂ > 0`:
     `(q₁ / q₂) * (((K_UV / K_IR) ^ (2 * q₂) - 1) / ((K_UV / K_IR) ^ (2 * q₁) - 1))`,
   - explicit IR closed form for `q₁ < 0, q₂ < 0`:
     `(q₁ / q₂) * ((1 - (K_IR / K_UV) ^ (-2 * q₂)) / (1 - (K_IR / K_UV) ^ (-2 * q₁)))`,
   - explicit conformal-vs-UV closed form for `q > 0`:
     `((K_UV / K_IR) ^ (2 * q) - 1) / (2 * q * Real.log (K_UV / K_IR))`;
4. Strict hierarchy ordering for all `q₁ < q₂`. -/
theorem epsilon_gw_cancellation_and_power_law_collapse {ε K_UV K_IR : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (hord : K_IR < K_UV) :
    (∀ q : ℝ, (2 * quantizedC q ε - 1) * kL_GW ε K_UV K_IR = 2 * q * Real.log (K_UV / K_IR)) ∧
    (∀ q : ℝ, fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) = ε * fnProfile q (K_UV / K_IR)) ∧
    (∀ q : ℝ, 0 < q →
      fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) =
        (2 * q * ε) / ((K_UV / K_IR) ^ (2 * q) - 1)) ∧
    (fIRSq (quantizedC 0 ε) (kL_GW ε K_UV K_IR) = ε / Real.log (K_UV / K_IR)) ∧
    (∀ q : ℝ, q < 0 →
      fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) =
        (-(2 * q * ε)) / (1 - (K_IR / K_UV) ^ (-(2 * q)))) ∧
    (∀ q₁ q₂ : ℝ,
      fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR) /
        fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) =
        fnProfile q₁ (K_UV / K_IR) / fnProfile q₂ (K_UV / K_IR)) ∧
    (∀ q₁ q₂ : ℝ, 0 < q₁ → 0 < q₂ →
      fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR) /
        fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) =
        (q₁ / q₂) * (((K_UV / K_IR) ^ (2 * q₂) - 1) / ((K_UV / K_IR) ^ (2 * q₁) - 1))) ∧
    (∀ q₁ q₂ : ℝ, q₁ < 0 → q₂ < 0 →
      fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR) /
        fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) =
        (q₁ / q₂) * ((1 - (K_IR / K_UV) ^ (-(2 * q₂))) / (1 - (K_IR / K_UV) ^ (-(2 * q₁))))) ∧
    (∀ q : ℝ, 0 < q →
      fIRSq (quantizedC 0 ε) (kL_GW ε K_UV K_IR) /
        fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) =
        ((K_UV / K_IR) ^ (2 * q) - 1) / (2 * q * Real.log (K_UV / K_IR))) ∧
    (∀ q₁ q₂ : ℝ, q₁ < q₂ →
      0 < fnProfile q₂ (K_UV / K_IR) ∧
      fnProfile q₂ (K_UV / K_IR) < fnProfile q₁ (K_UV / K_IR) ∧
      fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) <
        fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR)) := by
  have hUV : 0 < K_UV := lt_trans hIR hord
  have hR : 1 < K_UV / K_IR := (one_lt_div hIR).mpr hord
  have hlog_pos : 0 < Real.log (K_UV / K_IR) := Real.log_pos hR
  have hfac := fun q => fIRSq_quantizedC_eq_eps_mul_fnProfile q hε hIR hord
  have hUV_eq : ∀ q : ℝ, 0 < q →
      fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) =
        (2 * q * ε) / ((K_UV / K_IR) ^ (2 * q) - 1) := by
    intro q hq
    rw [hfac q]
    unfold fnProfile
    rw [if_neg hq.ne']
    ring
  have hIR_eq : ∀ q : ℝ, q < 0 →
      fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) =
        (-(2 * q * ε)) / (1 - (K_IR / K_UV) ^ (-(2 * q))) := by
    intro q hq
    have hc_ne : quantizedC q ε ≠ 1 / 2 := by
      unfold quantizedC
      intro h0
      have : q * ε = 0 := by linarith
      nlinarith
    rw [fIRSq_at_kL_GW_ne_half hε hIR hord hc_ne]
    have h12c : 1 - 2 * quantizedC q ε = -(2 * q * ε) := by
      unfold quantizedC; ring
    have hexp : (1 - 2 * quantizedC q ε) / ε = -(2 * q) := by
      rw [h12c]; field_simp [hε.ne']
    rw [hexp, h12c]
  have h0_eq : fIRSq (quantizedC 0 ε) (kL_GW ε K_UV K_IR) = ε / Real.log (K_UV / K_IR) := by
    rw [hfac 0]
    unfold fnProfile
    simp only [↓reduceIte]
    ring
  refine ⟨fun q => quantizedC_exponent_eps_cancellation q hε,
    hfac, hUV_eq, h0_eq, hIR_eq, ?_, ?_, ?_, ?_, ?_⟩
  · intro q₁ q₂
    rw [hfac q₁, hfac q₂]
    exact mul_div_mul_left _ _ hε.ne'
  · intro q₁ q₂ hq1 hq2
    rw [hUV_eq q₁ hq1, hUV_eq q₂ hq2]
    have hd1 : (K_UV / K_IR) ^ (2 * q₁) - 1 ≠ 0 := by
      have : 1 < (K_UV / K_IR) ^ (2 * q₁) := Real.one_lt_rpow hR (by linarith)
      linarith
    have hd2 : (K_UV / K_IR) ^ (2 * q₂) - 1 ≠ 0 := by
      have : 1 < (K_UV / K_IR) ^ (2 * q₂) := Real.one_lt_rpow hR (by linarith)
      linarith
    field_simp [hε.ne', hq1.ne', hq2.ne', hd1, hd2]
  · intro q₁ q₂ hq1 hq2
    rw [hIR_eq q₁ hq1, hIR_eq q₂ hq2]
    have hlt1 : K_IR / K_UV < 1 := (div_lt_one hUV).mpr hord
    have hpos : 0 < K_IR / K_UV := div_pos hIR hUV
    have hd1 : 1 - (K_IR / K_UV) ^ (-(2 * q₁)) ≠ 0 := by
      have : (K_IR / K_UV) ^ (-(2 * q₁)) < 1 := Real.rpow_lt_one hpos.le hlt1 (by linarith)
      linarith
    have hd2 : 1 - (K_IR / K_UV) ^ (-(2 * q₂)) ≠ 0 := by
      have : (K_IR / K_UV) ^ (-(2 * q₂)) < 1 := Real.rpow_lt_one hpos.le hlt1 (by linarith)
      linarith
    field_simp [hε.ne', hq1.ne', hq2.ne', hd1, hd2]
  · intro q hq
    rw [h0_eq, hUV_eq q hq]
    have hd : (K_UV / K_IR) ^ (2 * q) - 1 ≠ 0 := by
      have : 1 < (K_UV / K_IR) ^ (2 * q) := Real.one_lt_rpow hR (by linarith)
      linarith
    field_simp [hε.ne', hq.ne', hlog_pos.ne', hd]
  · intro q₁ q₂ hq
    have hpos2 := fnProfile_pos q₂ hR
    have hlt := fnProfile_strictAnti hR hq
    refine ⟨hpos2, hlt, ?_⟩
    rw [hfac q₂, hfac q₁]
    exact mul_lt_mul_of_pos_left hlt hε

/-- Chiral zero-mode IR-brane overlap `f_i = √(fIRSq (1/2 + q_i ε) (kL_GW ε K_UV K_IR))` for a
3-generation `SU(5)` multiplet with discrete bulk charges `q : Fin 3 → ℝ`. -/
def su5Overlap (q : Fin 3 → ℝ) (ε K_UV K_IR : ℝ) (i : Fin 3) : ℝ :=
  fIR (quantizedC (q i) ε) (kL_GW ε K_UV K_IR)

/-- Structural `SU(5)` up-type quark Yukawa scaling (`10_i × 10_i × 5_H`) with unit `O(1)`
anarchic prefactors: `su5UpYukawa = f_{10,i}²`. -/
def su5UpYukawa (q10 : Fin 3 → ℝ) (ε K_UV K_IR : ℝ) (i : Fin 3) : ℝ :=
  su5Overlap q10 ε K_UV K_IR i * su5Overlap q10 ε K_UV K_IR i

/-- Bare `SU(5)` overlap-factor down-type quark Yukawa skeleton (`10_i × 5̄_i × 5̄_H`) under equal
unit 5D Yukawas: `su5DownYukawa = f_{10,i} * f_{5̄,i}`. -/
def su5DownYukawa (q10 q5b : Fin 3 → ℝ) (ε K_UV K_IR : ℝ) (i : Fin 3) : ℝ :=
  su5Overlap q10 ε K_UV K_IR i * su5Overlap q5b ε K_UV K_IR i

/-- Bare `SU(5)` overlap-factor charged-lepton Yukawa skeleton (`5̄_i × 10_i × 5̄_H`) under equal
unit 5D Yukawas: `su5LeptonYukawa = f_{5̄,i} * f_{10,i}`. -/
def su5LeptonYukawa (q10 q5b : Fin 3 → ℝ) (ε K_UV K_IR : ℝ) (i : Fin 3) : ℝ :=
  su5Overlap q5b ε K_UV K_IR i * su5Overlap q10 ε K_UV K_IR i

/-- Canonical discrete `SU(5)` `10`-multiplet bulk charges `(q10_1, q10_2, q10_3) = (3, 1, -1/2)`
generating a `> 10^5` up-quark mass span (`185185`) and an exact `10`-multiplet overlap-ratio
ladder `(1/√55, 1/√3367, 1/√185185)` at `K_UV / K_IR = 10` with ZERO continuous flavor parameters.
Note: at `q10 = (3, 1, -1/2)`, `f10 0 / f10 1 ≈ 0.0172` is `~13×` below PDG `|V_us| ≈ 0.225` and
inverted relative to `f10 1 / f10 2 ≈ 0.135` (`~3.2×` above PDG `|V_cb| ≈ 0.042`), reflecting the
classic `SU(5)` `10`-multiplet unification tension (`V_us ~ √(m_u/m_c) ≈ 0.04 ≪ 0.225`). -/
def witnessBq10 : Fin 3 → ℝ := ![3, 1, -(1 / 2)]

lemma su5Overlap_sq (q : Fin 3 → ℝ) {ε K_UV K_IR : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (hord : K_IR < K_UV) (i : Fin 3) :
    (su5Overlap q ε K_UV K_IR i) ^ 2 = fIRSq (quantizedC (q i) ε) (kL_GW ε K_UV K_IR) := by
  have hkL : 0 < kL_GW ε K_UV K_IR := by
    unfold kL_GW
    exact mul_pos (one_div_pos.mpr hε) (Real.log_pos ((one_lt_div hIR).mpr hord))
  unfold su5Overlap fIR
  exact Real.sq_sqrt (fIRSq_pos _ hkL).le

lemma su5Overlap_pos (q : Fin 3 → ℝ) {ε K_UV K_IR : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (hord : K_IR < K_UV) (i : Fin 3) :
    0 < su5Overlap q ε K_UV K_IR i := by
  have hkL : 0 < kL_GW ε K_UV K_IR := by
    unfold kL_GW
    exact mul_pos (one_div_pos.mpr hε) (Real.log_pos ((one_lt_div hIR).mpr hord))
  unfold su5Overlap fIR
  exact Real.sqrt_pos.mpr (fIRSq_pos _ hkL)

/-- **Theorem 2B — `A₄ = SU(5)` Multiplet Lock (Quadratic Up-Quark Scaling, Bare Overlap `b–τ`
Equality, Flavor-Flat `5̄` PMNS Anarchy, Hierarchical `10`-Multiplet Overlap-Ratio Ladder) &
Exact Witness-B `K_UV = 10 * K_IR` Certificate:**
For ALL `ε > 0`, `0 < K_IR < K_UV`, and `q10, q5b : Fin 3 → ℝ`:
1. Up-type Yukawa ratios scale quadratically in `10` and are identically `ε`-independent:
   `su5UpYukawa i / su5UpYukawa j = (f10 i / f10 j)^2 = fnProfile (q10 i) (K_UV / K_IR) / fnProfile (q10 j) (K_UV / K_IR)`;
2. Bare `SU(5)` overlap-factor equality `su5DownYukawa = su5LeptonYukawa` and identical ratios
   across all generations under equal unit 5D Yukawas (Georgi–Jarlskog 1979 obstruction: realistic
   1st/2nd-generation masses `m_μ / m_s ≈ 3`, `m_e / m_d ≈ 1/3` at `M_U` require breaking
   `m_μ = m_s, m_e = m_d` via distinct `O(1)` anarchic 5D Yukawas after `SU(5)` breaking or a
   `45_H` / Georgi–Jarlskog operator);
3. Flavor-flat `5̄` (`q5b 0 = q5b 1 ∧ q5b 1 = q5b 2`) forces `f5b i / f5b j = 1` (`O(1)` anarchic
   PMNS mixing), while hierarchical `q10 2 < q10 1 < q10 0` simultaneously forces strictly
   hierarchical `10`-multiplet overlap ratios (`f10 0 / f10 1 < 1`, `f10 1 / f10 2 < 1`,
   `f10 0 / f10 2 < f10 1 / f10 2`);
4. Exact Witness-B `K_UV = 10 * K_IR` certificate at `witnessBq10 = ![3, 1, -1/2]` (valid for ALL
   `ε > 0`, `K_IR > 0`, ZERO continuous flavor knobs):
   - up-quark mass span `su5UpYukawa 2 / su5UpYukawa 0 = 185185` (`> 10^5`),
   - exact `10`-multiplet overlap-ratio ladder squares `1 / 55`, `1 / 3367`, `1 / 185185` giving
     `1 / 8 < f10 1 / f10 2 < 1 / 7` (`≈ 0.135`),
     `1 / 60 < f10 0 / f10 1 < 1 / 55` (`≈ 0.0172`), and
     `1 / 450 < f10 0 / f10 2 < 1 / 400` (`≈ 0.00232`).
   (Honest CKM-inversion note: `f10 0 / f10 1 ≈ 0.0172` is `~13×` below PDG `|V_us| ≈ 0.225` and
   inverted relative to `f10 1 / f10 2 ≈ 0.135` [`~3.2×` above PDG `|V_cb| ≈ 0.042`], reflecting
   the classic `SU(5)` `10`-multiplet unification tension `V_us ~ √(m_u/m_c) ≈ 0.04 ≪ 0.225`;
   reproducing physical `V_us, V_cb` requires split `Q_i / u_i^c` bulk charges or `O(10)` anarchic
   5D Yukawa ratios.) -/
theorem su5_multiplet_lock_ckm_pmns_and_witness_b_certificate :
    (∀ q10 q5b : Fin 3 → ℝ, ∀ ε K_UV K_IR : ℝ, 0 < ε → 0 < K_IR → K_IR < K_UV →
      (∀ i j : Fin 3,
        su5UpYukawa q10 ε K_UV K_IR i / su5UpYukawa q10 ε K_UV K_IR j =
          (su5Overlap q10 ε K_UV K_IR i / su5Overlap q10 ε K_UV K_IR j) ^ 2 ∧
        su5UpYukawa q10 ε K_UV K_IR i / su5UpYukawa q10 ε K_UV K_IR j =
          fnProfile (q10 i) (K_UV / K_IR) / fnProfile (q10 j) (K_UV / K_IR)) ∧
      (∀ i : Fin 3, su5DownYukawa q10 q5b ε K_UV K_IR i = su5LeptonYukawa q10 q5b ε K_UV K_IR i) ∧
      (∀ i j : Fin 3,
        su5DownYukawa q10 q5b ε K_UV K_IR i / su5DownYukawa q10 q5b ε K_UV K_IR j =
          su5LeptonYukawa q10 q5b ε K_UV K_IR i / su5LeptonYukawa q10 q5b ε K_UV K_IR j) ∧
      (q5b 0 = q5b 1 → q5b 1 = q5b 2 →
        ∀ i j : Fin 3, su5Overlap q5b ε K_UV K_IR i / su5Overlap q5b ε K_UV K_IR j = 1) ∧
      (q10 2 < q10 1 → q10 1 < q10 0 →
        su5Overlap q10 ε K_UV K_IR 0 / su5Overlap q10 ε K_UV K_IR 1 < 1 ∧
        su5Overlap q10 ε K_UV K_IR 1 / su5Overlap q10 ε K_UV K_IR 2 < 1 ∧
        su5Overlap q10 ε K_UV K_IR 0 / su5Overlap q10 ε K_UV K_IR 2 <
          su5Overlap q10 ε K_UV K_IR 1 / su5Overlap q10 ε K_UV K_IR 2)) ∧
    (∀ ε K_IR : ℝ, 0 < ε → 0 < K_IR →
      let K_UV : ℝ := 10 * K_IR
      su5UpYukawa witnessBq10 ε K_UV K_IR 2 / su5UpYukawa witnessBq10 ε K_UV K_IR 0 = 185185 ∧
      (10 : ℝ) ^ 5 < su5UpYukawa witnessBq10 ε K_UV K_IR 2 / su5UpYukawa witnessBq10 ε K_UV K_IR 0 ∧
      (su5Overlap witnessBq10 ε K_UV K_IR 1 / su5Overlap witnessBq10 ε K_UV K_IR 2) ^ 2 = 1 / 55 ∧
      (1 / 8 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 1 / su5Overlap witnessBq10 ε K_UV K_IR 2 ∧
      su5Overlap witnessBq10 ε K_UV K_IR 1 / su5Overlap witnessBq10 ε K_UV K_IR 2 < 1 / 7 ∧
      (su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 1) ^ 2 = 1 / 3367 ∧
      (1 / 60 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 1 ∧
      su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 1 < 1 / 55 ∧
      (su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 2) ^ 2 = 1 / 185185 ∧
      (1 / 450 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 2 ∧
      su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 2 < 1 / 400) := by
  constructor
  · intro q10 q5b ε K_UV K_IR hε hIR hord
    have hcan := epsilon_gw_cancellation_and_power_law_collapse hε hIR hord
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · intro i j
      have hsq_i := su5Overlap_sq q10 hε hIR hord i
      have hsq_j := su5Overlap_sq q10 hε hIR hord j
      have hup : ∀ k : Fin 3, su5UpYukawa q10 ε K_UV K_IR k = (su5Overlap q10 ε K_UV K_IR k) ^ 2 := by
        intro k; unfold su5UpYukawa; ring
      refine ⟨by rw [hup i, hup j, div_pow], ?_⟩
      rw [hup i, hup j, hsq_i, hsq_j]
      exact hcan.2.2.2.2.2.1 (q10 i) (q10 j)
    · intro i
      unfold su5DownYukawa su5LeptonYukawa
      ring
    · intro i j
      unfold su5DownYukawa su5LeptonYukawa
      ring
    · intro h01 h12 i j
      have hq_eq : q5b i = q5b j := by
        fin_cases i <;> fin_cases j <;> simp_all
      have hpos : 0 < su5Overlap q5b ε K_UV K_IR j := su5Overlap_pos q5b hε hIR hord j
      have hov : su5Overlap q5b ε K_UV K_IR i = su5Overlap q5b ε K_UV K_IR j := by
        unfold su5Overlap
        rw [hq_eq]
      rw [hov, div_self hpos.ne']
    · intro h21 h10
      have hpos0 := su5Overlap_pos q10 hε hIR hord 0
      have hpos1 := su5Overlap_pos q10 hε hIR hord 1
      have hpos2 := su5Overlap_pos q10 hε hIR hord 2
      have hkL : 0 < kL_GW ε K_UV K_IR := by
        unfold kL_GW
        exact mul_pos (one_div_pos.mpr hε) (Real.log_pos ((one_lt_div hIR).mpr hord))
      have hlt01 : su5Overlap q10 ε K_UV K_IR 0 < su5Overlap q10 ε K_UV K_IR 1 := by
        unfold su5Overlap fIR
        exact Real.sqrt_lt_sqrt (fIRSq_pos _ hkL).le (hcan.2.2.2.2.2.2.2.2.2 (q10 1) (q10 0) h10).2.2
      have hlt12 : su5Overlap q10 ε K_UV K_IR 1 < su5Overlap q10 ε K_UV K_IR 2 := by
        unfold su5Overlap fIR
        exact Real.sqrt_lt_sqrt (fIRSq_pos _ hkL).le (hcan.2.2.2.2.2.2.2.2.2 (q10 2) (q10 1) h21).2.2
      exact ⟨(div_lt_one hpos1).mpr hlt01,
        (div_lt_one hpos2).mpr hlt12,
        div_lt_div_of_pos_right hlt01 hpos2⟩
  · intro ε K_IR hε hIR
    dsimp only
    have hord : K_IR < 10 * K_IR := by linarith
    have hrat : (10 * K_IR) / K_IR = 10 := by field_simp [hIR.ne']
    have hcan := epsilon_gw_cancellation_and_power_law_collapse hε hIR hord
    have hfn0 : fnProfile (witnessBq10 0) 10 = 6 / 999999 := by
      unfold witnessBq10 fnProfile
      norm_num
    have hfn1 : fnProfile (witnessBq10 1) 10 = 2 / 99 := by
      unfold witnessBq10 fnProfile
      norm_num
    have hfn2 : fnProfile (witnessBq10 2) 10 = 10 / 9 := by
      have hw2 : witnessBq10 2 = -(1 / 2) := rfl
      rw [hw2]
      unfold fnProfile
      rw [if_neg (by norm_num)]
      rw [show (2 : ℝ) * -(1 / 2 : ℝ) = (-1 : ℝ) by norm_num, Real.rpow_neg_one]
      norm_num
    have hup_ratio : ∀ i j : Fin 3,
        su5UpYukawa witnessBq10 ε (10 * K_IR) K_IR i /
          su5UpYukawa witnessBq10 ε (10 * K_IR) K_IR j =
          fnProfile (witnessBq10 i) 10 / fnProfile (witnessBq10 j) 10 := by
      intro i j
      have hsq_i := su5Overlap_sq witnessBq10 hε hIR hord i
      have hsq_j := su5Overlap_sq witnessBq10 hε hIR hord j
      have hup : ∀ k : Fin 3,
          su5UpYukawa witnessBq10 ε (10 * K_IR) K_IR k =
            (su5Overlap witnessBq10 ε (10 * K_IR) K_IR k) ^ 2 := by
        intro k; unfold su5UpYukawa; ring
      rw [hup i, hup j, hsq_i, hsq_j, hcan.2.2.2.2.2.1, hrat]
    have hov_sq_ratio : ∀ i j : Fin 3,
        (su5Overlap witnessBq10 ε (10 * K_IR) K_IR i /
          su5Overlap witnessBq10 ε (10 * K_IR) K_IR j) ^ 2 =
          fnProfile (witnessBq10 i) 10 / fnProfile (witnessBq10 j) 10 := by
      intro i j
      rw [div_pow, su5Overlap_sq witnessBq10 hε hIR hord i,
        su5Overlap_sq witnessBq10 hε hIR hord j, hcan.2.2.2.2.2.1, hrat]
    have h20 : su5UpYukawa witnessBq10 ε (10 * K_IR) K_IR 2 /
        su5UpYukawa witnessBq10 ε (10 * K_IR) K_IR 0 = 185185 := by
      rw [hup_ratio 2 0, hfn2, hfn0]; norm_num
    have h12_sq : (su5Overlap witnessBq10 ε (10 * K_IR) K_IR 1 /
        su5Overlap witnessBq10 ε (10 * K_IR) K_IR 2) ^ 2 = 1 / 55 := by
      rw [hov_sq_ratio 1 2, hfn1, hfn2]; norm_num
    have h01_sq : (su5Overlap witnessBq10 ε (10 * K_IR) K_IR 0 /
        su5Overlap witnessBq10 ε (10 * K_IR) K_IR 1) ^ 2 = 1 / 3367 := by
      rw [hov_sq_ratio 0 1, hfn0, hfn1]; norm_num
    have h02_sq : (su5Overlap witnessBq10 ε (10 * K_IR) K_IR 0 /
        su5Overlap witnessBq10 ε (10 * K_IR) K_IR 2) ^ 2 = 1 / 185185 := by
      rw [hov_sq_ratio 0 2, hfn0, hfn2]; norm_num
    have hp0 := su5Overlap_pos witnessBq10 hε hIR hord 0
    have hp1 := su5Overlap_pos witnessBq10 hε hIR hord 1
    have hp2 := su5Overlap_pos witnessBq10 hε hIR hord 2
    have hpos12 : 0 < su5Overlap witnessBq10 ε (10 * K_IR) K_IR 1 /
        su5Overlap witnessBq10 ε (10 * K_IR) K_IR 2 := div_pos hp1 hp2
    have hpos01 : 0 < su5Overlap witnessBq10 ε (10 * K_IR) K_IR 0 /
        su5Overlap witnessBq10 ε (10 * K_IR) K_IR 1 := div_pos hp0 hp1
    have hpos02 : 0 < su5Overlap witnessBq10 ε (10 * K_IR) K_IR 0 /
        su5Overlap witnessBq10 ε (10 * K_IR) K_IR 2 := div_pos hp0 hp2
    refine ⟨h20, by rw [h20]; norm_num, h12_sq, ?_, ?_, h01_sq, ?_, ?_, h02_sq, ?_, ?_⟩
    · nlinarith
    · nlinarith
    · nlinarith
    · nlinarith
    · nlinarith
    · nlinarith

/-- **Part 2 Headline Theorem (Module 60, `.mathematics`):**
Exact `ε_GW`-cancellation theorem across UV (`q > 0`), conformal (`q = 0`), and IR (`q < 0`)
regimes, `A₄ = SU(5)` multiplet lock (quadratic up-quark scaling, bare overlap `b–τ` equality
with explicit Georgi–Jarlskog disclosure, flavor-flat `5̄` PMNS anarchy, hierarchical
`10`-multiplet overlap ratios), and exact Witness-B `K_UV = 10 * K_IR` discrete-charge certificate
(`185185 > 10^5` up-quark span and exact `10`-multiplet overlap-ratio ladder
`1/√55, 1/√3367, 1/√185185` with ZERO continuous flavor parameters and explicit `SU(5)`
CKM-inversion tension disclosure). -/
theorem epsilon_gw_cancellation_and_su5_quantized_froggatt_nielsen :
    (∀ ε K_UV K_IR : ℝ, 0 < ε → 0 < K_IR → K_IR < K_UV →
      (∀ q : ℝ, (2 * quantizedC q ε - 1) * kL_GW ε K_UV K_IR = 2 * q * Real.log (K_UV / K_IR)) ∧
      (∀ q : ℝ, fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) = ε * fnProfile q (K_UV / K_IR)) ∧
      (∀ q : ℝ, 0 < q →
        fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) =
          (2 * q * ε) / ((K_UV / K_IR) ^ (2 * q) - 1)) ∧
      (fIRSq (quantizedC 0 ε) (kL_GW ε K_UV K_IR) = ε / Real.log (K_UV / K_IR)) ∧
      (∀ q : ℝ, q < 0 →
        fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) =
          (-(2 * q * ε)) / (1 - (K_IR / K_UV) ^ (-(2 * q)))) ∧
      (∀ q₁ q₂ : ℝ,
        fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR) /
          fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) =
          fnProfile q₁ (K_UV / K_IR) / fnProfile q₂ (K_UV / K_IR)) ∧
      (∀ q₁ q₂ : ℝ, 0 < q₁ → 0 < q₂ →
        fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR) /
          fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) =
          (q₁ / q₂) * (((K_UV / K_IR) ^ (2 * q₂) - 1) / ((K_UV / K_IR) ^ (2 * q₁) - 1))) ∧
      (∀ q₁ q₂ : ℝ, q₁ < 0 → q₂ < 0 →
        fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR) /
          fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) =
          (q₁ / q₂) * ((1 - (K_IR / K_UV) ^ (-(2 * q₂))) / (1 - (K_IR / K_UV) ^ (-(2 * q₁))))) ∧
      (∀ q : ℝ, 0 < q →
        fIRSq (quantizedC 0 ε) (kL_GW ε K_UV K_IR) /
          fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) =
          ((K_UV / K_IR) ^ (2 * q) - 1) / (2 * q * Real.log (K_UV / K_IR))) ∧
      (∀ q₁ q₂ : ℝ, q₁ < q₂ →
        0 < fnProfile q₂ (K_UV / K_IR) ∧
        fnProfile q₂ (K_UV / K_IR) < fnProfile q₁ (K_UV / K_IR) ∧
        fIRSq (quantizedC q₂ ε) (kL_GW ε K_UV K_IR) <
          fIRSq (quantizedC q₁ ε) (kL_GW ε K_UV K_IR))) ∧
    (∀ q10 q5b : Fin 3 → ℝ, ∀ ε K_UV K_IR : ℝ, 0 < ε → 0 < K_IR → K_IR < K_UV →
      (∀ i j : Fin 3,
        su5UpYukawa q10 ε K_UV K_IR i / su5UpYukawa q10 ε K_UV K_IR j =
          (su5Overlap q10 ε K_UV K_IR i / su5Overlap q10 ε K_UV K_IR j) ^ 2 ∧
        su5UpYukawa q10 ε K_UV K_IR i / su5UpYukawa q10 ε K_UV K_IR j =
          fnProfile (q10 i) (K_UV / K_IR) / fnProfile (q10 j) (K_UV / K_IR)) ∧
      (∀ i : Fin 3, su5DownYukawa q10 q5b ε K_UV K_IR i = su5LeptonYukawa q10 q5b ε K_UV K_IR i) ∧
      (∀ i j : Fin 3,
        su5DownYukawa q10 q5b ε K_UV K_IR i / su5DownYukawa q10 q5b ε K_UV K_IR j =
          su5LeptonYukawa q10 q5b ε K_UV K_IR i / su5LeptonYukawa q10 q5b ε K_UV K_IR j) ∧
      (q5b 0 = q5b 1 → q5b 1 = q5b 2 →
        ∀ i j : Fin 3, su5Overlap q5b ε K_UV K_IR i / su5Overlap q5b ε K_UV K_IR j = 1) ∧
      (q10 2 < q10 1 → q10 1 < q10 0 →
        su5Overlap q10 ε K_UV K_IR 0 / su5Overlap q10 ε K_UV K_IR 1 < 1 ∧
        su5Overlap q10 ε K_UV K_IR 1 / su5Overlap q10 ε K_UV K_IR 2 < 1 ∧
        su5Overlap q10 ε K_UV K_IR 0 / su5Overlap q10 ε K_UV K_IR 2 <
          su5Overlap q10 ε K_UV K_IR 1 / su5Overlap q10 ε K_UV K_IR 2)) ∧
    (∀ ε K_IR : ℝ, 0 < ε → 0 < K_IR →
      let K_UV : ℝ := 10 * K_IR
      su5UpYukawa witnessBq10 ε K_UV K_IR 2 / su5UpYukawa witnessBq10 ε K_UV K_IR 0 = 185185 ∧
      (10 : ℝ) ^ 5 < su5UpYukawa witnessBq10 ε K_UV K_IR 2 / su5UpYukawa witnessBq10 ε K_UV K_IR 0 ∧
      (su5Overlap witnessBq10 ε K_UV K_IR 1 / su5Overlap witnessBq10 ε K_UV K_IR 2) ^ 2 = 1 / 55 ∧
      (1 / 8 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 1 / su5Overlap witnessBq10 ε K_UV K_IR 2 ∧
      su5Overlap witnessBq10 ε K_UV K_IR 1 / su5Overlap witnessBq10 ε K_UV K_IR 2 < 1 / 7 ∧
      (su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 1) ^ 2 = 1 / 3367 ∧
      (1 / 60 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 1 ∧
      su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 1 < 1 / 55 ∧
      (su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 2) ^ 2 = 1 / 185185 ∧
      (1 / 450 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 2 ∧
      su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 2 < 1 / 400) :=
  ⟨fun _ _ _ hε hIR hord => epsilon_gw_cancellation_and_power_law_collapse hε hIR hord,
   su5_multiplet_lock_ckm_pmns_and_witness_b_certificate.1,
   su5_multiplet_lock_ckm_pmns_and_witness_b_certificate.2⟩

end EpsilonGwCancellationAndSu5Quantization

/-! ## Part 3 — Exact `y_ν`- & `M_R`-Independent 1-Loop `Y_ν† Y_ν` Radiative Resonant Leptogenesis, Candidate Radiative Inflation Scaling & Exact Irreducible Non-Custodial Pareto Wall -/

section RadiativeResonanceInflationScalingAndParetoWall

/-! ### 3A. Exact 1-Loop Neutrino Dirac-Yukawa (`Y_ν† Y_ν`) RG Majorana Splitting & Zero-Parameter Resonant Ratio Cancellation -/

/-- Leading-log 1-loop neutrino Dirac-Yukawa (`Y_ν† Y_ν`) RG Majorana mass splitting `ΔM_rad / M_1`
generated between an exact UV-degenerate Majorana pair `M_1(M_U) = M_2(M_U)` and the seesaw scale
`M_R` from the exact 1-loop gauge-singlet `N_R` RGE
`16 π² dM_R / d ln μ = (Y_ν† Y_ν) M_R + M_R (Y_ν† Y_ν)^T`:
`radiativeSplitting cRG y_nu M_U M_R = (cRG * y_nu² / (16 π²)) * ln(M_U / M_R)`.
Note: in SM + Type-I seesaw, charged-lepton `y_τ²` does NOT enter the 1-loop RGE of `M_R` directly
(it enters the 1-loop RGE of `Y_ν`, generating radiative CP phases, and feeds into `M_R` splitting
only at 2-loop `O(Y_ν² y_τ² / (16 π²)²)`). -/
def radiativeSplitting (cRG y_nu M_U M_R : ℝ) : ℝ :=
  (cRG * y_nu ^ 2 / (16 * Real.pi ^ 2)) * Real.log (M_U / M_R)

/-- Tree-level Majorana neutrino decay width `Γ = (Y_ν† Y_ν) M_R / (8 π) = y_nu² M_R / (8 π)`. -/
def majoranaDecayWidth (y_nu M_R : ℝ) : ℝ :=
  y_nu ^ 2 * M_R / (8 * Real.pi)

/-- Kernel-certified Witness-B RG logarithm enclosure:
`32 < ln((418 × 10¹⁵) / 5000) < 33` (proved from scratch via `Real.exp_one_gt_d9` and
`Real.exp_one_lt_d9`). -/
theorem witness_b_rg_log_bounds :
    (32 : ℝ) < Real.log ((418 * (10 : ℝ) ^ 15) / 5000) ∧
    Real.log ((418 * (10 : ℝ) ^ 15) / 5000) < 33 := by
  have he_lo : (27 / 10 : ℝ) < Real.exp 1 := by linarith [Real.exp_one_gt_d9]
  have he_hi : Real.exp 1 < 68 / 25 := by linarith [Real.exp_one_lt_d9]
  have hval_pos : (0 : ℝ) < (418 * (10 : ℝ) ^ 15) / 5000 := by positivity
  have hexp32_lt : Real.exp 32 < (418 * (10 : ℝ) ^ 15) / 5000 := by
    have hpow : Real.exp 32 = (Real.exp 1) ^ (32 : ℕ) := by
      rw [← Real.exp_nat_mul]; norm_num
    rw [hpow]
    calc (Real.exp 1) ^ (32 : ℕ)
        < (68 / 25 : ℝ) ^ (32 : ℕ) :=
          pow_lt_pow_left₀ he_hi (Real.exp_pos 1).le (by norm_num)
      _ < (418 * (10 : ℝ) ^ 15) / 5000 := by norm_num
  have hlt_exp33 : (418 * (10 : ℝ) ^ 15) / 5000 < Real.exp 33 := by
    have hpow : Real.exp 33 = (Real.exp 1) ^ (33 : ℕ) := by
      rw [← Real.exp_nat_mul]; norm_num
    rw [hpow]
    calc (418 * (10 : ℝ) ^ 15) / 5000
        < (27 / 10 : ℝ) ^ (33 : ℕ) := by norm_num
      _ < (Real.exp 1) ^ (33 : ℕ) :=
          pow_lt_pow_left₀ he_lo (by norm_num) (by norm_num)
  exact ⟨(Real.lt_log_iff_exp_lt hval_pos).mpr hexp32_lt,
    (Real.log_lt_iff_lt_exp hval_pos).mpr hlt_exp33⟩

/-- **Exact Zero-Parameter `y_ν`- & `M_R`-Cancellation Theorem for 1-Loop `Y_ν† Y_ν` Radiative
Resonant Leptogenesis:**
For ALL `cRG > 0`, `y_nu ≠ 0`, `0 < M_R < M_U`, setting
`Δ_rad := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R` and `Γ := majoranaDecayWidth y_nu M_R`:
1. **`Δ_rad / Γ = (cRG / π) * log (M_U / M_R)`** — BOTH `y_nu²` AND `M_R` cancel identically!
2. **`resonantReg Δ_rad Γ = ((cRG / π) * log (M_U / M_R)) / (((cRG / π) * log (M_U / M_R))² + 1)`**
   — the Pilaftsis–Underwood resonant regulator is **completely independent of `y_nu` and `M_R`**! -/
theorem radiative_resonant_ratio_cancellation {cRG y_nu M_U M_R : ℝ}
    (_hc : 0 < cRG) (hy : y_nu ≠ 0) (hMR : 0 < M_R) (_hlt : M_R < M_U) :
    let Δ_rad : ℝ := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R
    let Γ : ℝ := majoranaDecayWidth y_nu M_R
    let x : ℝ := (cRG / Real.pi) * Real.log (M_U / M_R)
    0 < Γ ∧
    Δ_rad / Γ = x ∧
    resonantReg Δ_rad Γ = x / (x ^ 2 + 1) := by
  dsimp only
  set Δ_rad : ℝ := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R
  set Γ : ℝ := majoranaDecayWidth y_nu M_R
  set x : ℝ := (cRG / Real.pi) * Real.log (M_U / M_R)
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hΓ_pos : 0 < Γ := by
    unfold Γ majoranaDecayWidth
    exact div_pos (mul_pos (sq_pos_of_ne_zero hy) hMR) (by positivity)
  have hratio : Δ_rad / Γ = x := by
    dsimp only [Δ_rad, Γ, x]
    unfold radiativeSplitting majoranaDecayWidth
    field_simp [hpi, hy, hMR.ne']
    ring
  have hΔ_eq : Δ_rad = x * Γ := (div_eq_iff hΓ_pos.ne').mp hratio
  have hreg : resonantReg Δ_rad Γ = x / (x ^ 2 + 1) := by
    unfold resonantReg
    rw [hΔ_eq]
    have hden1 : (x * Γ) ^ 2 + Γ ^ 2 = (x ^ 2 + 1) * Γ ^ 2 := by ring
    have hnum1 : x * Γ * Γ = x * Γ ^ 2 := by ring
    rw [hden1, hnum1]
    exact mul_div_mul_right x (x ^ 2 + 1) (sq_pos_of_pos hΓ_pos).ne'
  exact ⟨hΓ_pos, hratio, hreg⟩

/-- **Theorem 3A — Exact `y_ν`- & `M_R`-Independent 1-Loop `Y_ν† Y_ν` Radiative Resonant
Leptogenesis from Exact UV Degeneracy (`M_1(M_U) = M_2(M_U)`):**
1. Strict positivity (`cRG > 0, y_nu ≠ 0, 0 < M_R < M_U`) and strict monotonicity of
   `radiativeSplitting` in `M_U / M_R`;
2. Exact zero-parameter cancellation: `Δ_rad / Γ = (cRG / π) * log (M_U / M_R)` and
   `resonantReg Δ_rad Γ = x / (x² + 1)` completely independent of `y_nu` and `M_R`;
3. Kernel-certified Witness-B RG log enclosure `32 < log ((418 * 10^15) / 5000) < 33` and
   **`y_nu`-independent Witness-B resonance certificate** (for ALL `y_nu ≠ 0`, `cRG = 1`):
   `10 < Δ_rad / Γ < 11` AND **`1 / 12 < resonantReg Δ_rad Γ < 1 / 10`** (`≈ 0.097`, within `~5×`
   of the theoretical ceiling `1/2`, with ZERO bare UV splitting and ZERO sensitivity to `y_nu`!);
4. Quasi-lepton-number-conserving / inverse-seesaw Dirac-Yukawa splitting benchmarks:
   - `y_nu = 1/100`: `1 / 10^5 < radiativeSplitting 1 (1/100) (418 * 10^15) 5000 < 3 / 10^5` (`~2.03 × 10⁻⁵`),
   - `y_nu = 6/10000`: `5 / 10^8 < radiativeSplitting 1 (6/10000) (418 * 10^15) 5000 < 1 / 10^7` (`~7.31 × 10⁻⁸`);
5. General Pilaftsis–Underwood regulator properties for arbitrary `Γ > 0` (`resonantReg Δ_rad Δ_rad = 1/2`,
   and `Γ / 2 ≤ Δ_rad ≤ 2 Γ → 2 / 5 ≤ resonantReg Δ_rad Γ`). -/
theorem radiative_splitting_and_resonant_leptogenesis :
    (∀ cRG y_nu M_U M_R : ℝ, 0 < cRG → y_nu ≠ 0 → 0 < M_R → M_R < M_U →
      0 < radiativeSplitting cRG y_nu M_U M_R) ∧
    (∀ cRG y_nu M_U₁ M_R₁ M_U₂ M_R₂ : ℝ, 0 < cRG → y_nu ≠ 0 →
      0 < M_R₁ → 0 < M_U₁ → 0 < M_R₂ → M_U₁ / M_R₁ < M_U₂ / M_R₂ →
      radiativeSplitting cRG y_nu M_U₁ M_R₁ < radiativeSplitting cRG y_nu M_U₂ M_R₂) ∧
    (∀ cRG y_nu M_U M_R : ℝ, 0 < cRG → y_nu ≠ 0 → 0 < M_R → M_R < M_U →
      let Δ_rad : ℝ := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R
      let Γ : ℝ := majoranaDecayWidth y_nu M_R
      let x : ℝ := (cRG / Real.pi) * Real.log (M_U / M_R)
      0 < Γ ∧ Δ_rad / Γ = x ∧ resonantReg Δ_rad Γ = x / (x ^ 2 + 1)) ∧
    ((32 : ℝ) < Real.log ((418 * (10 : ℝ) ^ 15) / 5000) ∧
      Real.log ((418 * (10 : ℝ) ^ 15) / 5000) < 33) ∧
    (∀ y_nu : ℝ, y_nu ≠ 0 →
      let Δ_rad : ℝ := 2 * 5000 * radiativeSplitting 1 y_nu (418 * (10 : ℝ) ^ 15) 5000
      let Γ : ℝ := majoranaDecayWidth y_nu 5000
      (10 : ℝ) < Δ_rad / Γ ∧ Δ_rad / Γ < 11 ∧
      (1 / 12 : ℝ) < resonantReg Δ_rad Γ ∧ resonantReg Δ_rad Γ < 1 / 10) ∧
    (1 / (10 : ℝ) ^ 5 < radiativeSplitting 1 (1 / 100) (418 * (10 : ℝ) ^ 15) 5000 ∧
      radiativeSplitting 1 (1 / 100) (418 * (10 : ℝ) ^ 15) 5000 < 3 / (10 : ℝ) ^ 5) ∧
    (5 / (10 : ℝ) ^ 8 < radiativeSplitting 1 (6 / 10000) (418 * (10 : ℝ) ^ 15) 5000 ∧
      radiativeSplitting 1 (6 / 10000) (418 * (10 : ℝ) ^ 15) 5000 < 1 / (10 : ℝ) ^ 7) ∧
    (∀ cRG y_nu M_U M_R Γ : ℝ, 0 < cRG → y_nu ≠ 0 → 0 < M_R → M_R < M_U → 0 < Γ →
      let Δ_rad : ℝ := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R
      0 < Δ_rad ∧
      0 < resonantReg Δ_rad Γ ∧
      resonantReg Δ_rad Δ_rad = 1 / 2 ∧
      (Γ / 2 ≤ Δ_rad → Δ_rad ≤ 2 * Γ → (2 / 5 : ℝ) ≤ resonantReg Δ_rad Γ)) := by
  have hpi_lo : (314 / 100 : ℝ) < Real.pi := by linarith [Real.pi_gt_d2]
  have hpi_hi : Real.pi < 315 / 100 := by linarith [Real.pi_lt_d2]
  have hpi2_lo : (98596 / 10000 : ℝ) < Real.pi ^ 2 := by nlinarith
  have hpi2_hi : Real.pi ^ 2 < 99225 / 10000 := by nlinarith
  have hlog := witness_b_rg_log_bounds
  have hpos : ∀ cRG y_nu M_U M_R : ℝ, 0 < cRG → y_nu ≠ 0 → 0 < M_R → M_R < M_U →
      0 < radiativeSplitting cRG y_nu M_U M_R := by
    intro cRG y_nu M_U M_R hc hy hMR hlt
    unfold radiativeSplitting
    have hgt1 : 1 < M_U / M_R := (one_lt_div hMR).mpr hlt
    have hcoeff : 0 < cRG * y_nu ^ 2 / (16 * Real.pi ^ 2) :=
      div_pos (mul_pos hc (sq_pos_of_ne_zero hy)) (by positivity)
    exact mul_pos hcoeff (Real.log_pos hgt1)
  refine ⟨hpos, ?_,
    fun _ _ _ _ hc hy hMR hlt => radiative_resonant_ratio_cancellation hc hy hMR hlt,
    hlog, ?_, ?_, ?_, ?_⟩
  · intro cRG y_nu M_U₁ M_R₁ M_U₂ M_R₂ hc hy hMR1 hMU1 _hMR2 hlt
    unfold radiativeSplitting
    have hcoeff : 0 < cRG * y_nu ^ 2 / (16 * Real.pi ^ 2) :=
      div_pos (mul_pos hc (sq_pos_of_ne_zero hy)) (by positivity)
    exact mul_lt_mul_of_pos_left (Real.log_lt_log (div_pos hMU1 hMR1) hlt) hcoeff
  · intro y_nu hy
    dsimp only
    have hcan := radiative_resonant_ratio_cancellation (cRG := 1) (y_nu := y_nu)
      (M_U := 418 * (10 : ℝ) ^ 15) (M_R := 5000) one_pos hy (by norm_num) (by norm_num)
    dsimp only at hcan
    set x : ℝ := (1 / Real.pi) * Real.log ((418 * (10 : ℝ) ^ 15) / 5000)
    have hx_lo : (10 : ℝ) < x := by
      dsimp only [x]
      rw [one_div_mul_eq_div, lt_div_iff₀ Real.pi_pos]
      nlinarith [hlog.1, hpi_hi]
    have hx_hi : x < 11 := by
      dsimp only [x]
      rw [one_div_mul_eq_div, div_lt_iff₀ Real.pi_pos]
      nlinarith [hlog.2, hpi_lo]
    have hreg_lo : (1 / 12 : ℝ) < x / (x ^ 2 + 1) := by
      rw [lt_div_iff₀ (by positivity : 0 < x ^ 2 + 1)]
      nlinarith
    have hreg_hi : x / (x ^ 2 + 1) < 1 / 10 := by
      rw [div_lt_iff₀ (by positivity : 0 < x ^ 2 + 1)]
      nlinarith
    rw [hcan.2.1, hcan.2.2]
    exact ⟨hx_lo, hx_hi, hreg_lo, hreg_hi⟩
  · unfold radiativeSplitting
    have hden_pos : 0 < 16 * Real.pi ^ 2 := by positivity
    constructor
    · rw [mul_comm, ← mul_div_assoc, lt_div_iff₀ hden_pos]
      nlinarith [hlog.1, hpi2_hi]
    · rw [mul_comm, ← mul_div_assoc, div_lt_iff₀ hden_pos]
      nlinarith [hlog.2, hpi2_lo]
  · unfold radiativeSplitting
    have hden_pos : 0 < 16 * Real.pi ^ 2 := by positivity
    constructor
    · rw [mul_comm, ← mul_div_assoc, lt_div_iff₀ hden_pos]
      nlinarith [hlog.1, hpi2_hi]
    · rw [mul_comm, ← mul_div_assoc, div_lt_iff₀ hden_pos]
      nlinarith [hlog.2, hpi2_lo]
  · intro cRG y_nu M_U M_R Γ hc hy hMR hlt hΓ
    dsimp only
    set Δ_rad : ℝ := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R
    have hΔ_pos : 0 < Δ_rad := mul_pos (by positivity) (hpos cRG y_nu M_U M_R hc hy hMR hlt)
    refine ⟨hΔ_pos, ?_, ?_, ?_⟩
    · unfold resonantReg
      exact div_pos (mul_pos hΔ_pos hΓ) (by positivity)
    · unfold resonantReg
      field_simp [hΔ_pos.ne']
      ring
    · intro hlo hhi
      unfold resonantReg
      rw [le_div_iff₀ (by positivity : 0 < Δ_rad ^ 2 + Γ ^ 2)]
      nlinarith [mul_nonneg (show 0 ≤ 2 * Δ_rad - Γ by linarith)
        (show 0 ≤ 2 * Γ - Δ_rad by linarith)]

/-! ### 3B. Candidate Radiative Inflation-Scale Relation (Strict Honesty Disclosure) -/

/-- Candidate radiative 1-loop coupling factor `α_U / (4 π) = 1 / (4 π * α_U⁻¹)`.
**STRICT HONESTY DISCLOSURE:** The fourth power `(α_U / (4 π))⁴ ~ 10⁻¹⁰` matches Planck's
inflationary amplitude `λ_K / ξ² ≈ 1.12 × 10⁻¹⁰` numerically, while a 1-loop Coleman–Weinberg
potential scales as `α_U / (4 π) ~ 3 × 10⁻³` (NOT `(α_U / (4 π))⁴`); therefore this is registered
explicitly as a *candidate radiative scaling relation*, NOT a dynamically derived inflationary
potential. -/
def radiativeLoopFactor (invAlphaU : ℝ) : ℝ :=
  1 / (4 * Real.pi * invAlphaU)

/-- **Theorem 3B — Candidate Radiative Inflation-Scale Enclosure on Witness B's Unification Window
(`245 / 10 ≤ α_U⁻¹ ≤ 265 / 10`):**
1. Strict antitonicity of `radiativeLoopFactor` on `(0, ∞)`;
2. Across ALL `invAlphaU ∈ [24.5, 26.5]`:
   - `29 / 10000 < radiativeLoopFactor invAlphaU < 33 / 10000` (matching Planck `V_0^{1/4} / M_Pl ≈ 3.25 × 10⁻³`),
   - `8 / 10^6 < (radiativeLoopFactor invAlphaU)^2 < 11 / 10^6` (order-matching, within `~15%` of Starobinsky `M_scal / M_Pl ≈ 1.22 × 10⁻⁵`),
   - `7 / 10^11 < (radiativeLoopFactor invAlphaU)^4 < 12 / 10^11` (bracketing Planck `λ_K / ξ² ≈ 1.12 × 10⁻¹⁰`).
   (Explicitly flagged as candidate radiative scaling; deriving `10⁻¹⁰` dynamically still requires
   a 2-loop quartic + `ξ ~ 4 π / α_U` or a dynamical scalaron mass derivation.) -/
theorem candidate_radiative_inflation_scaling :
    (∀ a₁ a₂ : ℝ, 0 < a₁ → a₁ < a₂ → radiativeLoopFactor a₂ < radiativeLoopFactor a₁) ∧
    (∀ invAlphaU : ℝ, 245 / 10 ≤ invAlphaU → invAlphaU ≤ 265 / 10 →
      (29 / 10000 : ℝ) < radiativeLoopFactor invAlphaU ∧
      radiativeLoopFactor invAlphaU < 33 / 10000 ∧
      8 / (10 : ℝ) ^ 6 < (radiativeLoopFactor invAlphaU) ^ 2 ∧
      (radiativeLoopFactor invAlphaU) ^ 2 < 11 / (10 : ℝ) ^ 6 ∧
      7 / (10 : ℝ) ^ 11 < (radiativeLoopFactor invAlphaU) ^ 4 ∧
      (radiativeLoopFactor invAlphaU) ^ 4 < 12 / (10 : ℝ) ^ 11) := by
  have hpi_lo : (314 / 100 : ℝ) < Real.pi := by linarith [Real.pi_gt_d2]
  have hpi_hi : Real.pi < 315 / 100 := by linarith [Real.pi_lt_d2]
  refine ⟨?_, ?_⟩
  · intro a₁ a₂ ha₁ hlt
    unfold radiativeLoopFactor
    exact div_lt_div_of_pos_left one_pos (by positivity) (by nlinarith)
  · intro invAlphaU hlo hhi
    have hden_pos : 0 < 4 * Real.pi * invAlphaU := by positivity
    have hf_lo : (299 / 100000 : ℝ) < radiativeLoopFactor invAlphaU := by
      unfold radiativeLoopFactor
      rw [lt_div_iff₀ hden_pos]
      nlinarith
    have hf_hi : radiativeLoopFactor invAlphaU < 326 / 100000 := by
      unfold radiativeLoopFactor
      rw [div_lt_iff₀ hden_pos]
      nlinarith
    have hf2_lo : (8 / (10 : ℝ) ^ 6) < (radiativeLoopFactor invAlphaU) ^ 2 := by nlinarith
    have hf2_hi : (radiativeLoopFactor invAlphaU) ^ 2 < 11 / (10 : ℝ) ^ 6 := by nlinarith
    have hf4_lo : (7 / (10 : ℝ) ^ 11) < (radiativeLoopFactor invAlphaU) ^ 4 := by
      have hsq_lo : (89 / (10 : ℝ) ^ 7) < (radiativeLoopFactor invAlphaU) ^ 2 := by nlinarith
      nlinarith [sq_nonneg (radiativeLoopFactor invAlphaU)]
    have hf4_hi : (radiativeLoopFactor invAlphaU) ^ 4 < 12 / (10 : ℝ) ^ 11 := by
      have hsq_hi : (radiativeLoopFactor invAlphaU) ^ 2 < 107 / (10 : ℝ) ^ 7 := by nlinarith
      nlinarith [sq_nonneg (radiativeLoopFactor invAlphaU)]
    exact ⟨by linarith, by linarith, hf2_lo, hf2_hi, hf4_lo, hf4_hi⟩

/-! ### 3C. Exact Irreducible Non-Custodial Little-Hierarchy & Quark-FCNC Pareto Wall -/

/-- **Theorem 3C — Exact Irreducible Non-Custodial Little-Hierarchy & Quark-FCNC Pareto Wall
(chaining Mod 55 & Mod 54):**
1. Re-chains Mod 55's exact scale-independent non-custodial BPRS invariant
   `obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW = (π / (2 cWsq)) * T * (1 - exp(-2 T))` and
   exact oblique-ceiling biconditional `obliqueT_RS ≤ T_max ↔ inv / T_max ≤ deltaIR`;
2. Across the entire Witness-B warped throat `T ∈ [35, 38]` (`cWsq = 77 / 100`), proves:
   - `712 / 10 < obliqueT_RS T (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW < 78`,
   - clearing `obliqueT_RS ≤ 6 / 100` unconditionally forces **`1180 < deltaIR Λ_IR v_EW`**
     (an irreducible `≤ 0.085%` bare non-custodial little hierarchy);
3. Paired directly with Mod 54's `ε_K` quark-FCNC perturbativity wall
   `rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star ≤ C_max ↔ (2 g_s² T m_d m_s) / (v_EW² C_max) ≤ M_KK² Y_star²`,
   certifying the genuine irreducible Pareto boundary (eliminating non-custodial tuning requires
   bulk custodial `SO(4)` while still confronting the `ε_K` quark-FCNC wall). -/
theorem irreducible_noncustodial_pareto_wall :
    (∀ T cWsq v_EW Λ_IR : ℝ, v_EW ≠ 0 → Λ_IR ≠ 0 →
      obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW =
        (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T)))) ∧
    (∀ T cWsq v_EW Λ_IR T_max : ℝ, 0 < v_EW → 0 < Λ_IR → 0 < T_max →
      (obliqueT_RS T cWsq v_EW Λ_IR ≤ T_max ↔
        (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T))) / T_max ≤ deltaIR Λ_IR v_EW)) ∧
    (∀ T v_EW Λ_IR : ℝ, 35 ≤ T → T ≤ 38 → 0 < v_EW → 0 < Λ_IR →
      (712 / 10 : ℝ) < obliqueT_RS T (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW ∧
      obliqueT_RS T (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW < 78 ∧
      (obliqueT_RS T (77 / 100) v_EW Λ_IR ≤ 6 / 100 → (1180 : ℝ) < deltaIR Λ_IR v_EW)) ∧
    (∀ g_s T M_KK m_d m_s v_EW Y_star C_max : ℝ,
      0 < M_KK → 0 < v_EW → 0 < Y_star → 0 < C_max →
      (rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star ≤ C_max ↔
        (2 * g_s ^ 2 * T * m_d * m_s) / (v_EW ^ 2 * C_max) ≤ M_KK ^ 2 * Y_star ^ 2)) := by
  refine ⟨fun _ _ _ _ hv hΛ => (obliqueT_RS_mul_deltaIR hv hΛ).1,
    fun _ _ _ _ _ hv hΛ hTmax => obliqueT_RS_le_iff_deltaIR_ge hv hΛ hTmax,
    ?_,
    fun _ _ _ _ _ _ _ _ hM hv hY hC => rsC4FromMasses_le_iff hM hv hY hC⟩
  intro T v_EW Λ_IR hTlo hThi hv hΛ
  have hinv := (obliqueT_RS_mul_deltaIR (T := T) (cWsq := 77 / 100) hv.ne' hΛ.ne').1
  have hpi_lo : (31415 / 10000 : ℝ) < Real.pi := by linarith [Real.pi_gt_d4]
  have hpi_hi : Real.pi < 31416 / 10000 := by linarith [Real.pi_lt_d4]
  have hexp_pos : 0 < Real.exp (-(2 * T)) := Real.exp_pos _
  have hexp_lt : Real.exp (-(2 * T)) < 1 / 1000 := by
    have h70 : (70 : ℝ) ≤ 2 * T := by linarith
    have he70 : (1000 : ℝ) < Real.exp (2 * T) := by
      have he1 : (2 : ℝ) < Real.exp 1 := by linarith [Real.exp_one_gt_d9]
      calc (1000 : ℝ) < (2 : ℝ) ^ (10 : ℕ) := by norm_num
        _ < (Real.exp 1) ^ (10 : ℕ) := pow_lt_pow_left₀ he1 (by norm_num) (by norm_num)
        _ = Real.exp 10 := by rw [← Real.exp_nat_mul]; norm_num
        _ ≤ Real.exp (2 * T) := Real.exp_le_exp.mpr (by linarith)
    rw [Real.exp_neg]
    have hinv_lt : (Real.exp (2 * T))⁻¹ < (1000 : ℝ)⁻¹ :=
      inv_strictAnti₀ (by norm_num) he70
    linarith
  have h1m_lo : (999 / 1000 : ℝ) < 1 - Real.exp (-(2 * T)) := by linarith
  have h1m_hi : 1 - Real.exp (-(2 * T)) < 1 := by linarith
  have hlo_inv : (712 / 10 : ℝ) < obliqueT_RS T (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW := by
    rw [hinv]
    have h1 : (31415 / 10000 : ℝ) / (2 * (77 / 100)) * 35 <
        (Real.pi / (2 * (77 / 100))) * T := by
      calc (31415 / 10000 : ℝ) / (2 * (77 / 100)) * 35
          < (Real.pi / (2 * (77 / 100))) * 35 :=
            mul_lt_mul_of_pos_right (div_lt_div_of_pos_right hpi_lo (by norm_num)) (by norm_num)
        _ ≤ (Real.pi / (2 * (77 / 100))) * T :=
            mul_le_mul_of_nonneg_left hTlo (by positivity)
    have h2 : (31415 / 10000 : ℝ) / (2 * (77 / 100)) * 35 * (999 / 1000) <
        (Real.pi / (2 * (77 / 100))) * T * (1 - Real.exp (-(2 * T))) := by
      exact mul_lt_mul'' h1 h1m_lo (by norm_num) (by norm_num)
    linarith
  have hhi_inv : obliqueT_RS T (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW < 78 := by
    rw [hinv]
    have h1 : (Real.pi / (2 * (77 / 100))) * T <
        (31416 / 10000 : ℝ) / (2 * (77 / 100)) * 38 := by
      calc (Real.pi / (2 * (77 / 100))) * T
          ≤ (Real.pi / (2 * (77 / 100))) * 38 :=
            mul_le_mul_of_nonneg_left hThi (by positivity)
        _ < (31416 / 10000 : ℝ) / (2 * (77 / 100)) * 38 :=
            mul_lt_mul_of_pos_right (div_lt_div_of_pos_right hpi_hi (by norm_num)) (by norm_num)
    have hpos : 0 < (Real.pi / (2 * (77 / 100))) * T := by positivity
    nlinarith
  refine ⟨hlo_inv, hhi_inv, ?_⟩
  intro hbound
  have hge := (obliqueT_RS_le_iff_deltaIR_ge hv hΛ (by norm_num : (0 : ℝ) < 6 / 100)).mp hbound
  rw [← hinv] at hge
  linarith

/-- **Part 3 Headline Theorem (Module 60, `.mathematics`):**
Exact `y_ν`- & `M_R`-independent 1-loop `Y_ν† Y_ν` radiative resonant leptogenesis from exact UV
degeneracy (`M_1(M_U) = M_2(M_U)` ⇒ `Δ_rad / Γ = (cRG / π) log(M_U / M_R) ∈ (10, 11)` and
`resonantReg Δ_rad Γ ∈ (1/12, 1/10)` for ALL `y_nu ≠ 0`), candidate radiative inflation scaling
`(α_U / (4 π))⁴ ∈ (7×10⁻¹¹, 12×10⁻¹¹)` (explicitly marked candidate, not dynamically derived), and
exact irreducible non-custodial Pareto wall (`71.2 < T_RS · Δ_IR < 78`,
`obliqueT_RS ≤ 0.06 → Δ_IR > 1180`, paired with Mod 54's `ε_K` quark-FCNC wall). -/
theorem radiative_resonant_leptogenesis_inflation_scaling_and_pareto_wall :
    ((∀ cRG y_nu M_U M_R : ℝ, 0 < cRG → y_nu ≠ 0 → 0 < M_R → M_R < M_U →
        0 < radiativeSplitting cRG y_nu M_U M_R) ∧
      (∀ cRG y_nu M_U₁ M_R₁ M_U₂ M_R₂ : ℝ, 0 < cRG → y_nu ≠ 0 →
        0 < M_R₁ → 0 < M_U₁ → 0 < M_R₂ → M_U₁ / M_R₁ < M_U₂ / M_R₂ →
        radiativeSplitting cRG y_nu M_U₁ M_R₁ < radiativeSplitting cRG y_nu M_U₂ M_R₂) ∧
      (∀ cRG y_nu M_U M_R : ℝ, 0 < cRG → y_nu ≠ 0 → 0 < M_R → M_R < M_U →
        let Δ_rad : ℝ := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R
        let Γ : ℝ := majoranaDecayWidth y_nu M_R
        let x : ℝ := (cRG / Real.pi) * Real.log (M_U / M_R)
        0 < Γ ∧ Δ_rad / Γ = x ∧ resonantReg Δ_rad Γ = x / (x ^ 2 + 1)) ∧
      ((32 : ℝ) < Real.log ((418 * (10 : ℝ) ^ 15) / 5000) ∧
        Real.log ((418 * (10 : ℝ) ^ 15) / 5000) < 33) ∧
      (∀ y_nu : ℝ, y_nu ≠ 0 →
        let Δ_rad : ℝ := 2 * 5000 * radiativeSplitting 1 y_nu (418 * (10 : ℝ) ^ 15) 5000
        let Γ : ℝ := majoranaDecayWidth y_nu 5000
        (10 : ℝ) < Δ_rad / Γ ∧ Δ_rad / Γ < 11 ∧
        (1 / 12 : ℝ) < resonantReg Δ_rad Γ ∧ resonantReg Δ_rad Γ < 1 / 10) ∧
      (1 / (10 : ℝ) ^ 5 < radiativeSplitting 1 (1 / 100) (418 * (10 : ℝ) ^ 15) 5000 ∧
        radiativeSplitting 1 (1 / 100) (418 * (10 : ℝ) ^ 15) 5000 < 3 / (10 : ℝ) ^ 5) ∧
      (5 / (10 : ℝ) ^ 8 < radiativeSplitting 1 (6 / 10000) (418 * (10 : ℝ) ^ 15) 5000 ∧
        radiativeSplitting 1 (6 / 10000) (418 * (10 : ℝ) ^ 15) 5000 < 1 / (10 : ℝ) ^ 7) ∧
      (∀ cRG y_nu M_U M_R Γ : ℝ, 0 < cRG → y_nu ≠ 0 → 0 < M_R → M_R < M_U → 0 < Γ →
        let Δ_rad : ℝ := 2 * M_R * radiativeSplitting cRG y_nu M_U M_R
        0 < Δ_rad ∧
        0 < resonantReg Δ_rad Γ ∧
        resonantReg Δ_rad Δ_rad = 1 / 2 ∧
        (Γ / 2 ≤ Δ_rad → Δ_rad ≤ 2 * Γ → (2 / 5 : ℝ) ≤ resonantReg Δ_rad Γ))) ∧
    ((∀ a₁ a₂ : ℝ, 0 < a₁ → a₁ < a₂ → radiativeLoopFactor a₂ < radiativeLoopFactor a₁) ∧
      (∀ invAlphaU : ℝ, 245 / 10 ≤ invAlphaU → invAlphaU ≤ 265 / 10 →
        (29 / 10000 : ℝ) < radiativeLoopFactor invAlphaU ∧
        radiativeLoopFactor invAlphaU < 33 / 10000 ∧
        8 / (10 : ℝ) ^ 6 < (radiativeLoopFactor invAlphaU) ^ 2 ∧
        (radiativeLoopFactor invAlphaU) ^ 2 < 11 / (10 : ℝ) ^ 6 ∧
        7 / (10 : ℝ) ^ 11 < (radiativeLoopFactor invAlphaU) ^ 4 ∧
        (radiativeLoopFactor invAlphaU) ^ 4 < 12 / (10 : ℝ) ^ 11)) ∧
    ((∀ T cWsq v_EW Λ_IR : ℝ, v_EW ≠ 0 → Λ_IR ≠ 0 →
        obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW =
          (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T)))) ∧
      (∀ T cWsq v_EW Λ_IR T_max : ℝ, 0 < v_EW → 0 < Λ_IR → 0 < T_max →
        (obliqueT_RS T cWsq v_EW Λ_IR ≤ T_max ↔
          (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T))) / T_max ≤ deltaIR Λ_IR v_EW)) ∧
      (∀ T v_EW Λ_IR : ℝ, 35 ≤ T → T ≤ 38 → 0 < v_EW → 0 < Λ_IR →
        (712 / 10 : ℝ) < obliqueT_RS T (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW ∧
        obliqueT_RS T (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW < 78 ∧
        (obliqueT_RS T (77 / 100) v_EW Λ_IR ≤ 6 / 100 → (1180 : ℝ) < deltaIR Λ_IR v_EW)) ∧
      (∀ g_s T M_KK m_d m_s v_EW Y_star C_max : ℝ,
        0 < M_KK → 0 < v_EW → 0 < Y_star → 0 < C_max →
        (rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star ≤ C_max ↔
          (2 * g_s ^ 2 * T * m_d * m_s) / (v_EW ^ 2 * C_max) ≤ M_KK ^ 2 * Y_star ^ 2))) :=
  ⟨radiative_splitting_and_resonant_leptogenesis,
   candidate_radiative_inflation_scaling,
   irreducible_noncustodial_pareto_wall⟩

end RadiativeResonanceInflationScalingAndParetoWall

/-! ## Part 4 — Pure Coordination-Number `Spine.clr` Fixed Points (`r_4D = 5`, `r_5D = 7`) & Unified Zero-Parameter Reduction Master Bridge (`.rooted`) -/

section ClrCoordinationFixedPointsAndZeroParameterMaster

/-- **Universal Exact Analytic `Spine.clr` Fixed-Point Sandwich (for ALL `r > 4`):**
From `Foundation.Bessel.scha_sharp` (`K (1 - R₀(K)²) < 2 R₀(K)`) and
`Foundation.Bessel.R0_deriv_pos` (`0 < 1 - R₀(K)² - R₀(K) / K`), ANY strictly positive
supercritical equilibrium `K > 0` solving `Spine.clr η (1 / r) 0 K = 0` (`η > 0, r > 4`) satisfies
the exact analytic algebraic enclosure:
`r * (r - 4) / 4 < K ^ 2 ∧ K ^ 2 < r * (r - 2) / 4`
(equivalently `√(r (r - 4)) / 2 < K < √(r (r - 2)) / 2`). -/
theorem clr_fixed_point_universal_sandwich {η r K : ℝ}
    (hη : 0 < η) (hr : 4 < r) (hK : 0 < K) (hclr : clr η (1 / r) 0 K = 0) :
    r * (r - 4) / 4 < K ^ 2 ∧ K ^ 2 < r * (r - 2) / 4 ∧
    Real.sqrt (r * (r - 4)) / 2 < K ∧ K < Real.sqrt (r * (r - 2)) / 2 := by
  have hr_pos : 0 < r := by linarith
  have hR0_eq : Foundation.Bessel.R0 K = 2 * K / r := by
    unfold clr at hclr
    simp only [Real.cos_zero, mul_one] at hclr
    have h0 : Foundation.Bessel.R0 K - 2 * (1 / r) * K = 0 := by
      rcases mul_eq_zero.mp hclr with hη0 | hsub
      · exact absurd hη0 hη.ne'
      · exact hsub
    have hrew : 2 * (1 / r) * K = 2 * K / r := by ring
    linarith
  have hscha := Foundation.Bessel.scha_sharp K hK
  have hdpos := Foundation.Bessel.R0_deriv_pos K hK
  rw [hR0_eq] at hscha hdpos
  have hlo_sq : r * (r - 4) / 4 < K ^ 2 := by
    have h1 : K * (1 - (2 * K / r) ^ 2) < 2 * (2 * K / r) := hscha
    have h2 : 1 - (2 * K / r) ^ 2 < 4 / r := by
      have hmul : K * (1 - (2 * K / r) ^ 2) < K * (4 / r) := by
        calc K * (1 - (2 * K / r) ^ 2) < 2 * (2 * K / r) := h1
          _ = K * (4 / r) := by ring
      exact lt_of_mul_lt_mul_left hmul hK.le
    have h3 : (4 : ℝ) * K ^ 2 / r ^ 2 = (2 * K / r) ^ 2 := by ring
    rw [← h3] at h2
    have hr2_pos : 0 < r ^ 2 := sq_pos_of_pos hr_pos
    have h4 : r ^ 2 * (1 - 4 * K ^ 2 / r ^ 2) < r ^ 2 * (4 / r) :=
      mul_lt_mul_of_pos_left h2 hr2_pos
    have h5 : r ^ 2 * (1 - 4 * K ^ 2 / r ^ 2) = r ^ 2 - 4 * K ^ 2 := by
      field_simp [hr_pos.ne']
    have h6 : r ^ 2 * (4 / r) = 4 * r := by
      field_simp [hr_pos.ne']
    linarith
  have hhi_sq : K ^ 2 < r * (r - 2) / 4 := by
    have h1 : (2 * K / r) / K = 2 / r := by field_simp [hK.ne']
    rw [h1] at hdpos
    have h2 : (4 : ℝ) * K ^ 2 / r ^ 2 = (2 * K / r) ^ 2 := by ring
    rw [← h2] at hdpos
    have hr2_pos : 0 < r ^ 2 := sq_pos_of_pos hr_pos
    have h3 : 0 < r ^ 2 * (1 - 4 * K ^ 2 / r ^ 2 - 2 / r) :=
      mul_pos hr2_pos hdpos
    have h4 : r ^ 2 * (1 - 4 * K ^ 2 / r ^ 2 - 2 / r) = r ^ 2 - 4 * K ^ 2 - 2 * r := by
      field_simp [hr_pos.ne']
    linarith
  have hlo : Real.sqrt (r * (r - 4)) / 2 < K := by
    have hnn : 0 ≤ r * (r - 4) := by nlinarith
    have hsq : (Real.sqrt (r * (r - 4)) / 2) ^ 2 = r * (r - 4) / 4 := by
      rw [div_pow, Real.sq_sqrt hnn]; norm_num
    nlinarith [Real.sqrt_nonneg (r * (r - 4))]
  have hhi : K < Real.sqrt (r * (r - 2)) / 2 := by
    have hnn : 0 ≤ r * (r - 2) := by nlinarith
    have hsq : (Real.sqrt (r * (r - 2)) / 2) ^ 2 = r * (r - 2) / 4 := by
      rw [div_pow, Real.sq_sqrt hnn]; norm_num
    nlinarith [Real.sqrt_nonneg (r * (r - 2))]
  exact ⟨hlo_sq, hhi_sq, hlo, hhi⟩

/-- **Theorem 4A — Zero-Knob Coordination-Number `Spine.clr` Fixed Points (`r_4D = 5` `4-Diamond`
4D brane vs. `r_5D = 7` `4-Diamond × ℤ` 5D bulk):**
For ANY `η > 0`, pure integer lattice coordination numbers `r_4D = 5` and `r_5D = 7` uniquely
determine positive equilibria `K_4D, K_5D` solving `Spine.clr η (1/5) 0 K_4D = 0` and
`Spine.clr η (1/7) 0 K_5D = 0` with:
1. `0 < K_4D < K_5D`, `K_4D < 5 / 2`, `K_5D < 7 / 2`;
2. Exact analytic bounds from `scha_sharp` + `R0_deriv_pos`:
   - `5 / 4 < K_4D ^ 2 < 15 / 4` (hence `1 < K_4D < 2`),
   - `21 / 4 < K_5D ^ 2 < 35 / 4` (hence `2 < K_5D < 3`),
   - `7 / 5 < (K_5D / K_4D) ^ 2 < 7` (hence **`7 / 6 < K_5D / K_4D < 8 / 3`** and `1 < K_5D / K_4D`);
3. Strict `Coherence Capital` ordering `0 < capital (R0 K_4D) K_4D < capital (R0 K_5D) K_5D`;
4. Direct chaining into Mod 53 `0 < kL_GW ε K_5D K_4D` and Theorem 2A's exact `ε_GW`-canceling
   Froggatt–Nielsen fermion ratio on `(K_5D, K_4D)`. -/
theorem clr_coordination_5_7_fixed_points {η : ℝ} (hη : 0 < η) :
    ∃ K_4D K_5D : ℝ,
      0 < K_4D ∧ K_4D < K_5D ∧ K_4D < 5 / 2 ∧ K_5D < 7 / 2 ∧
      clr η (1 / 5) 0 K_4D = 0 ∧ clr η (1 / 7) 0 K_5D = 0 ∧
      (∀ K : ℝ, 0 < K → clr η (1 / 5) 0 K = 0 → K = K_4D) ∧
      (∀ K : ℝ, 0 < K → clr η (1 / 7) 0 K = 0 → K = K_5D) ∧
      (5 / 4 : ℝ) < K_4D ^ 2 ∧ K_4D ^ 2 < 15 / 4 ∧
      (1 : ℝ) < K_4D ∧ K_4D < 2 ∧
      (21 / 4 : ℝ) < K_5D ^ 2 ∧ K_5D ^ 2 < 35 / 4 ∧
      (2 : ℝ) < K_5D ∧ K_5D < 3 ∧
      (7 / 5 : ℝ) < (K_5D / K_4D) ^ 2 ∧ (K_5D / K_4D) ^ 2 < 7 ∧
      (7 / 6 : ℝ) < K_5D / K_4D ∧ K_5D / K_4D < 8 / 3 ∧
      F_Bessel K_4D = capital (Foundation.Bessel.R0 K_4D) K_4D ∧
      F_Bessel K_5D = capital (Foundation.Bessel.R0 K_5D) K_5D ∧
      0 < capital (Foundation.Bessel.R0 K_4D) K_4D ∧
      capital (Foundation.Bessel.R0 K_4D) K_4D < capital (Foundation.Bessel.R0 K_5D) K_5D ∧
      (∀ ε : ℝ, 0 < ε →
        0 < kL_GW ε K_5D K_4D ∧
        ∀ q₁ q₂ : ℝ,
          fIRSq (quantizedC q₁ ε) (kL_GW ε K_5D K_4D) /
            fIRSq (quantizedC q₂ ε) (kL_GW ε K_5D K_4D) =
            fnProfile q₁ (K_5D / K_4D) / fnProfile q₂ (K_5D / K_4D)) := by
  obtain ⟨K_4D, K_5D, hK4_pos, hK45, hK4_lt, hK5_lt, hclr4, hclr5,
    huniq4, huniq5, hF4, hF5, hcap4, _hcap5⟩ :=
    clr_supercritical_ordered_pair_exists hη (by norm_num : (4 : ℝ) < 5) (by norm_num : (5 : ℝ) < 7)
  have hK5_pos : 0 < K_5D := lt_trans hK4_pos hK45
  have hs4 := clr_fixed_point_universal_sandwich hη (by norm_num : (4 : ℝ) < 5) hK4_pos hclr4
  have hs5 := clr_fixed_point_universal_sandwich hη (by norm_num : (4 : ℝ) < 7) hK5_pos hclr5
  have hK4_sq_lo : (5 / 4 : ℝ) < K_4D ^ 2 := by linarith [hs4.1]
  have hK4_sq_hi : K_4D ^ 2 < 15 / 4 := by linarith [hs4.2.1]
  have hK5_sq_lo : (21 / 4 : ℝ) < K_5D ^ 2 := by linarith [hs5.1]
  have hK5_sq_hi : K_5D ^ 2 < 35 / 4 := by linarith [hs5.2.1]
  have hK4_gt1 : (1 : ℝ) < K_4D := by nlinarith
  have hK4_lt2 : K_4D < 2 := by nlinarith
  have hK5_gt2 : (2 : ℝ) < K_5D := by nlinarith
  have hK5_lt3 : K_5D < 3 := by nlinarith
  have hrat_pos : 0 < K_5D / K_4D := div_pos hK5_pos hK4_pos
  have hrat_sq_lo : (7 / 5 : ℝ) < (K_5D / K_4D) ^ 2 := by
    rw [div_pow, lt_div_iff₀ (sq_pos_of_pos hK4_pos)]
    nlinarith
  have hrat_sq_hi : (K_5D / K_4D) ^ 2 < 7 := by
    rw [div_pow, div_lt_iff₀ (sq_pos_of_pos hK4_pos)]
    nlinarith
  have hrat_lo : (7 / 6 : ℝ) < K_5D / K_4D := by nlinarith
  have hrat_hi : K_5D / K_4D < 8 / 3 := by nlinarith
  have hF_mono : StrictMonoOn F_Bessel (Set.Ici (0 : ℝ)) :=
    guardrail3_conformal_coherence_breathing_and_radion_obstruction.2.2.2.2.2.1
  have hcap_lt : capital (Foundation.Bessel.R0 K_4D) K_4D <
      capital (Foundation.Bessel.R0 K_5D) K_5D := by
    rw [← hF4, ← hF5]
    exact hF_mono hK4_pos.le hK5_pos.le hK45
  refine ⟨K_4D, K_5D, hK4_pos, hK45, hK4_lt, hK5_lt, hclr4, hclr5,
    huniq4, huniq5, hK4_sq_lo, hK4_sq_hi, hK4_gt1, hK4_lt2,
    hK5_sq_lo, hK5_sq_hi, hK5_gt2, hK5_lt3,
    hrat_sq_lo, hrat_sq_hi, hrat_lo, hrat_hi, hF4, hF5, hcap4, hcap_lt, ?_⟩
  intro ε hε
  have hkL_pos : 0 < kL_GW ε K_5D K_4D := by
    unfold kL_GW
    exact mul_pos (one_div_pos.mpr hε) (Real.log_pos ((one_lt_div hK4_pos).mpr hK45))
  exact ⟨hkL_pos, fun q₁ q₂ =>
    (epsilon_gw_cancellation_and_power_law_collapse hε hK4_pos hK45).2.2.2.2.2.1 q₁ q₂⟩

/-- **Part 4 Headline Theorem (Module 60, `.rooted` via `Foundation.Rung0.{capital, Spine.clr}`,
`Foundation.Bessel.{R0, scha_sharp, R0_deriv_pos}`, and Modules 43, 47, 49, 53, 54, 55, 58, 59) —
Unified Zero-Parameter Reduction Master Bridge:**
Cleanly separates quantifier scopes across 7 top-level conjuncts on ONE `Spine.clr` substrate:
1. Subcritical melt collapse (`0 < r ≤ 4 → clr < 0` on `K > 0`, unique `K = 0`, `capital = 0`,
   `V_GW_lead = 0`);
2. Zero-knob pure coordination-number `Spine.clr` fixed points (`r_4D = 5` brane, `r_5D = 7` bulk):
   unique `K_4D ∈ (1, 2)`, `K_5D ∈ (2, 3)`, `7 / 6 < K_5D / K_4D < 8 / 3`,
   `0 < capital (R0 K_4D) K_4D < capital (R0 K_5D) K_5D`, `0 < kL_GW ε K_5D K_4D`, and exact
   `ε_GW`-canceling Froggatt–Nielsen fermion ratio on `(K_5D, K_4D)`;
3. Exact minimal-singlet (`n1 = 1` & extended `n1 ≤ 2`) Diophantine uniqueness of Witness B
   `(7, 5, 1)` from Mod 43 `Str[1] = 0` (`28 - 90 = -62`, `3 n3 + 8 n8 + 1 = 62`) + asymptotic
   freedom (`b2 < 0, b3 < 0`), plus 16-Weyl fixed-singlet slices (`n1 = 1 → (9, 5)`,
   `n1 = 7 → (7, 5)`) and non-singular `det = 116 / 15` 1-loop unification-scale lock;
4. Locked `K_UV = 10 * K_IR` Witness-B `Spine.clr` throat (`35 < T_GW < 38`, `4 < r_IR < r_UV`,
   `capital = F_Bessel > 0`, binding ONLY `K_IR`/`T_GW`-dependent clauses):
   - (4a) `Spine.clr` & `Coherence Capital` + `35 < T_GW < 38`,
   - (4b) `A_4 = SU(5)` quantized Froggatt–Nielsen collapse (`185185 > 10^5` up-quark span + all
     three exact `10`-multiplet overlap ratios `(1/8, 1/7)`, `(1/60, 1/55)`, `(1/450, 1/400)` —
     ZERO continuous flavor knobs; with honest `SU(5)` CKM-inversion & Georgi–Jarlskog disclosures),
   - (4c) Mod 55's exact irreducible non-custodial Pareto wall `71.2 < T_RS · Δ_IR < 78`
     (`obliqueT_RS ≤ 0.06 → Δ_IR > 1180`) evaluated directly on `T_GW` + Mod 54's `ε_K` quark-FCNC
     wall evaluated directly on `T_GW`;
5. `K_IR`-independent exact `y_ν`- & `M_R`-independent 1-loop `Y_ν† Y_ν` radiative resonant
   leptogenesis bridge wiring `Δ_rad := 2 * 5000 * radiativeSplitting 1 y_nu (418 * 10^15) 5000`
   and `Γ := majoranaDecayWidth y_nu 5000` directly into Mod 59's `resonantReg`
   (`∀ y_nu ≠ 0, 10 < Δ_rad / Γ < 11 ∧ 1/12 < resonantReg Δ_rad Γ < 1/10`), plus Dirac-Yukawa
   splitting benchmarks, Mod 59 `cSphaleron 3 1 = 28/79`, and Planck `η_B ∈ (60/10¹¹, 63/10¹¹)`;
6. `K_IR`-independent candidate radiative inflation scaling `(α_U / (4 π))⁴ ∈ (7×10⁻¹¹, 12×10⁻¹¹)`
   across `invAlphaU ∈ [24.5, 26.5]` (explicitly marked candidate, not dynamically derived);
7. `K_IR`-independent Mod 58 `Str[1] = 0` singlet DM `σ_SI` thermal plateau. -/
theorem clr_zero_parameter_reduction_master_bridge :
    -- (1) Subcritical melt collapse (0 < r ≤ 4)
    (∀ η r c ε u : ℝ, 0 < η → 0 < r → r ≤ 4 →
      (∀ K : ℝ, 0 < K → clr η (1 / r) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0 ∧
      V_GW_lead c ε 0 0 u = 0) ∧
    -- (2) Zero-knob coordination-number fixed points (r_4D = 5, r_5D = 7) + ε_GW-canceling flavor ratio
    (∀ η : ℝ, 0 < η →
      ∃ K_4D K_5D : ℝ,
        0 < K_4D ∧ K_4D < K_5D ∧ K_4D < 5 / 2 ∧ K_5D < 7 / 2 ∧
        clr η (1 / 5) 0 K_4D = 0 ∧ clr η (1 / 7) 0 K_5D = 0 ∧
        (∀ K : ℝ, 0 < K → clr η (1 / 5) 0 K = 0 → K = K_4D) ∧
        (∀ K : ℝ, 0 < K → clr η (1 / 7) 0 K = 0 → K = K_5D) ∧
        (1 : ℝ) < K_4D ∧ K_4D < 2 ∧
        (2 : ℝ) < K_5D ∧ K_5D < 3 ∧
        (7 / 6 : ℝ) < K_5D / K_4D ∧ K_5D / K_4D < 8 / 3 ∧
        F_Bessel K_4D = capital (Foundation.Bessel.R0 K_4D) K_4D ∧
        F_Bessel K_5D = capital (Foundation.Bessel.R0 K_5D) K_5D ∧
        0 < capital (Foundation.Bessel.R0 K_4D) K_4D ∧
        capital (Foundation.Bessel.R0 K_4D) K_4D < capital (Foundation.Bessel.R0 K_5D) K_5D ∧
        (∀ ε : ℝ, 0 < ε →
          0 < kL_GW ε K_5D K_4D ∧
          ∀ q₁ q₂ : ℝ,
            fIRSq (quantizedC q₁ ε) (kL_GW ε K_5D K_4D) /
              fIRSq (quantizedC q₂ ε) (kL_GW ε K_5D K_4D) =
              fnProfile q₁ (K_5D / K_4D) / fnProfile q₂ (K_5D / K_4D))) ∧
    -- (3) Minimal-singlet (n1 = 1 & n1 ≤ 2) Diophantine uniqueness of Witness B (7, 5, 1) +
    --     16-Weyl fixed-singlet slices + det = 116/15 lock
    ((∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 1 = 62 → b2_adj n3 < 0 → b3_adj n8 < 0 →
        n3 = 7 ∧ n8 = 5) ∧
      (∀ n3 n8 n1 : ℕ, n1 ≤ 2 →
        (3 * n3 + 8 * n8 + n1 = 62 ∧ b2_adj n3 < 0 ∧ b3_adj n8 < 0 ∧
          (7172 / 10000 : ℝ) < bRatioAdj n3 n8 ↔
          n3 = 7 ∧ n8 = 5 ∧ n1 = 1)) ∧
      (bRatioAdj 7 5 = 55 / 74 ∧ (7172 / 10000 : ℝ) < bRatioAdj 7 5) ∧
      (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 1 = 68 →
        b2_adj n3 < 0 → b3_adj n8 < 0 → (7172 / 10000 : ℝ) < bRatioAdj n3 n8 →
        n3 = 9 ∧ n8 = 5) ∧
      (∀ n3 n8 : ℕ, 3 * n3 + 8 * n8 + 7 = 68 → b2_adj n3 < 0 → b3_adj n8 < 0 →
        n3 = 7 ∧ n8 = 5) ∧
      ((b1_adj - b2_adj 0) * (b2_adj 7 - b3_adj 5) -
        (b1_adj - b2_adj 7) * (b2_adj 0 - b3_adj 0) = 116 / 15)) ∧
    -- (4) Locked Witness-B K_UV = 10 * K_IR Spine.clr throat (strictly K_IR / T_GW-dependent clauses)
    (∀ K_IR η : ℝ, 0 < K_IR → 0 < η →
      let K_UV : ℝ := 10 * K_IR
      let r_IR : ℝ := 2 * K_IR / Foundation.Bessel.R0 K_IR
      let r_UV : ℝ := 2 * K_UV / Foundation.Bessel.R0 K_UV
      let T_GW : ℝ := kL_GW ε_half K_UV K_IR
      -- (4a) Spine.clr & Coherence Capital + Mod 53 throat
      4 < r_IR ∧ r_IR < r_UV ∧
      clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
      F_Bessel K_IR = capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      F_Bessel K_UV = capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      0 < capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      (35 : ℝ) < T_GW ∧ T_GW < 38 ∧
      -- (4b) A_4 = SU(5) quantized Froggatt-Nielsen collapse (ZERO continuous flavor knobs)
      (∀ ε : ℝ, 0 < ε →
        su5UpYukawa witnessBq10 ε K_UV K_IR 2 / su5UpYukawa witnessBq10 ε K_UV K_IR 0 = 185185 ∧
        (10 : ℝ) ^ 5 < su5UpYukawa witnessBq10 ε K_UV K_IR 2 / su5UpYukawa witnessBq10 ε K_UV K_IR 0 ∧
        (1 / 8 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 1 / su5Overlap witnessBq10 ε K_UV K_IR 2 ∧
        su5Overlap witnessBq10 ε K_UV K_IR 1 / su5Overlap witnessBq10 ε K_UV K_IR 2 < 1 / 7 ∧
        (1 / 60 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 1 ∧
        su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 1 < 1 / 55 ∧
        (1 / 450 : ℝ) < su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 2 ∧
        su5Overlap witnessBq10 ε K_UV K_IR 0 / su5Overlap witnessBq10 ε K_UV K_IR 2 < 1 / 400) ∧
      -- (4c) Mod 55 irreducible non-custodial Pareto wall + Mod 54 ε_K FCNC wall evaluated directly on T_GW
      (∀ v_EW Λ_IR : ℝ, 0 < v_EW → 0 < Λ_IR →
        (712 / 10 : ℝ) < obliqueT_RS T_GW (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW ∧
        obliqueT_RS T_GW (77 / 100) v_EW Λ_IR * deltaIR Λ_IR v_EW < 78 ∧
        (obliqueT_RS T_GW (77 / 100) v_EW Λ_IR ≤ 6 / 100 → (1180 : ℝ) < deltaIR Λ_IR v_EW)) ∧
      (∀ g_s M_KK m_d m_s v_EW Y_star C_max : ℝ,
        0 < M_KK → 0 < v_EW → 0 < Y_star → 0 < C_max →
        (rsC4FromMasses g_s T_GW M_KK m_d m_s v_EW Y_star ≤ C_max ↔
          (2 * g_s ^ 2 * T_GW * m_d * m_s) / (v_EW ^ 2 * C_max) ≤ M_KK ^ 2 * Y_star ^ 2))) ∧
    -- (5) Exact y_ν- & M_R-independent 1-loop Y_ν† Y_ν radiative resonant leptogenesis + Mod 59 c_sph & η_B
    ((∀ y_nu : ℝ, y_nu ≠ 0 →
        let Δ_rad : ℝ := 2 * 5000 * radiativeSplitting 1 y_nu (418 * (10 : ℝ) ^ 15) 5000
        let Γ : ℝ := majoranaDecayWidth y_nu 5000
        (10 : ℝ) < Δ_rad / Γ ∧ Δ_rad / Γ < 11 ∧
        (1 / 12 : ℝ) < resonantReg Δ_rad Γ ∧ resonantReg Δ_rad Γ < 1 / 10) ∧
      (1 / (10 : ℝ) ^ 5 < radiativeSplitting 1 (1 / 100) (418 * (10 : ℝ) ^ 15) 5000 ∧
        radiativeSplitting 1 (1 / 100) (418 * (10 : ℝ) ^ 15) 5000 < 3 / (10 : ℝ) ^ 5) ∧
      (5 / (10 : ℝ) ^ 8 < radiativeSplitting 1 (6 / 10000) (418 * (10 : ℝ) ^ 15) 5000 ∧
        radiativeSplitting 1 (6 / 10000) (418 * (10 : ℝ) ^ 15) 5000 < 1 / (10 : ℝ) ^ 7) ∧
      cSphaleron 3 1 = 28 / 79 ∧
      (60 / (10 : ℝ) ^ 11) <
        etaB_leptogenesis (cSphaleron 3 1) (704 / 100) (39 / 10000) (21 / 10000000) (3 / 100) ∧
      etaB_leptogenesis (cSphaleron 3 1) (704 / 100) (39 / 10000) (21 / 10000000) (3 / 100) <
        63 / (10 : ℝ) ^ 11) ∧
    -- (6) Candidate radiative inflation scaling (explicitly marked candidate)
    (∀ invAlphaU : ℝ, 245 / 10 ≤ invAlphaU → invAlphaU ≤ 265 / 10 →
      7 / (10 : ℝ) ^ 11 < (radiativeLoopFactor invAlphaU) ^ 4 ∧
      (radiativeLoopFactor invAlphaU) ^ 4 < 12 / (10 : ℝ) ^ 11) ∧
    -- (7) Mod 58 Str[1] = 0 singlet DM σ_SI thermal plateau
    (∀ lam fN mN mh mS c_th Ω_obs : ℝ,
      lam ≠ 0 → mS ≠ 0 → mh ≠ 0 → 0 < c_th → 0 < Ω_obs →
      relicDensity c_th (singletAnnih lam mS) = Ω_obs →
      singletSigmaSI lam fN mN mh mS =
        (4 * fN ^ 2 * mN ^ 4 / mh ^ 4) * (c_th / Ω_obs)) := by
  refine ⟨clr_coherence_boundary_goldberger_wise_hierarchy.1, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro η hη
    obtain ⟨K_4D, K_5D, hK4_pos, hK45, hK4_lt, hK5_lt, hclr4, hclr5,
      huniq4, huniq5, _, _, hK4_gt1, hK4_lt2, _, _, hK5_gt2, hK5_lt3,
      _, _, hrat_lo, hrat_hi, hF4, hF5, hcap4, hcap_lt, hfn⟩ :=
      clr_coordination_5_7_fixed_points hη
    exact ⟨K_4D, K_5D, hK4_pos, hK45, hK4_lt, hK5_lt, hclr4, hclr5,
      huniq4, huniq5, hK4_gt1, hK4_lt2, hK5_gt2, hK5_lt3,
      hrat_lo, hrat_hi, hF4, hF5, hcap4, hcap_lt, hfn⟩
  · exact ⟨diophantine_uniqueness_witness_b_15weyl.1,
      diophantine_uniqueness_witness_b_n1_le_2.1,
      ⟨diophantine_uniqueness_witness_b_15weyl.2.1.2.2.2.2.2.2.2.1,
       diophantine_uniqueness_witness_b_15weyl.2.1.2.2.2.2.2.2.2.2⟩,
      diophantine_classification_16weyl.2.1,
      diophantine_classification_16weyl.2.2.2.2.2,
      witness_b_unification_scales_uniquely_determined.1.1⟩
  · intro K_IR η hKIR hη
    dsimp only
    have h59 := clr_coherence_neutrino_leptogenesis_cosmology_closure_bridge.2.2 K_IR η hKIR hη
    dsimp only at h59
    have hTlo : (35 : ℝ) < kL_GW ε_half (10 * K_IR) K_IR := h59.2.2.2.2.2.2.2.2.1
    have hThi : kL_GW ε_half (10 * K_IR) K_IR < 38 := h59.2.2.2.2.2.2.2.2.2.1
    refine ⟨h59.1, h59.2.1, h59.2.2.1, h59.2.2.2.1,
      h59.2.2.2.2.1, h59.2.2.2.2.2.1,
      h59.2.2.2.2.2.2.1, h59.2.2.2.2.2.2.2.1,
      hTlo, hThi, ?_, ?_, ?_⟩
    · intro ε hε
      have hw := su5_multiplet_lock_ckm_pmns_and_witness_b_certificate.2 ε K_IR hε hKIR
      dsimp only at hw
      exact ⟨hw.1, hw.2.1,
        hw.2.2.2.1, hw.2.2.2.2.1,
        hw.2.2.2.2.2.2.1, hw.2.2.2.2.2.2.2.1,
        hw.2.2.2.2.2.2.2.2.2.1, hw.2.2.2.2.2.2.2.2.2.2⟩
    · intro v_EW Λ_IR hv hΛ
      exact irreducible_noncustodial_pareto_wall.2.2.1
        (kL_GW ε_half (10 * K_IR) K_IR) v_EW Λ_IR hTlo.le hThi.le hv hΛ
    · intro g_s M_KK m_d m_s v_EW Y_star C_max hM hv hY hC
      exact rsC4FromMasses_le_iff hM hv hY hC
  · have hrad := radiative_splitting_and_resonant_leptogenesis
    exact ⟨hrad.2.2.2.2.1,
      hrad.2.2.2.2.2.1,
      hrad.2.2.2.2.2.2.1,
      cSphaleron_sm_and_bounds.1,
      witness_b_resonant_leptogenesis_planck_certificate.1,
      witness_b_resonant_leptogenesis_planck_certificate.2⟩
  · intro invAlphaU hlo hhi
    have hinf := candidate_radiative_inflation_scaling.2 invAlphaU hlo hhi
    exact ⟨hinf.2.2.2.2.1, hinf.2.2.2.2.2⟩
  · intro lam fN mN mh mS c_th Ω_obs hlam hmS hmh hc hΩ hrel
    exact (higgs_portal_singlet_relic_invariant_lz_reopening_and_unitarity.1
      lam fN mN mh mS hlam hmS hmh).2 c_th Ω_obs hc hΩ hrel

end ClrCoordinationFixedPointsAndZeroParameterMaster

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_diophantine_uniqueness_witness_b_and_unification_scales : NodeMeta :=
  { decl := ``diophantine_uniqueness_witness_b_and_unification_scales,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod43.{sm_actual_supertrace_nonzero}, Mod49.{specPlanckAdjoint, totalStr1, witness_specPlanckAdjoint_exact}",
      "MODEL: 1-loop SM + adjoint-scalar beta coefficients b1_adj = 41/10, b2_adj n3 = -19/6 + n3/3, b3_adj n8 = -7 + n8/2, B-ratio bRatioAdj n3 n8 = (b2_adj n3 - b3_adj n8) / (b1_adj - b2_adj n3), and two-stage 1-loop threshold running invAlphaThr aZ bSM bAdj tThr tGap",
      "SCOPE: proves bRatioAdj n3 n8 = (115 + 10 n3 - 15 n8) / (218 - 10 n3) for all n3, n8 : ℕ; under the minimal-singlet n1 = 1 assumption proves 3 n3 + 8 n8 + 1 = 62 ↔ (7, 5) ∨ (15, 2) and exact Diophantine uniqueness of Witness B (n3, n8) = (7, 5) under strict non-Abelian asymptotic freedom (b2_adj < 0, b3_adj < 0), certifying simultaneously 3*7 + 8*5 + 1 = 62 (Mod 43 28 - 90 = -62, Mod 49 totalStr1 = 0), b2 = -5/6 < 0, b3 = -9/2 < 0, bRatioAdj 7 5 = 55/74 > 7172/10000 (PDG 2024 B_obs), and rejection of the unique rival (15, 2) (b2 = +11/6 > 0); extends uniqueness to ALL n1 ≤ 2 (3 n3 + 8 n8 + n1 = 62 ∧ b2 < 0 ∧ b3 < 0 ∧ 7172/10000 < B ↔ (7, 5, 1), explicitly rejecting n1 = 0 → (2, 7) with B = 5/33 and n1 = 2 → (4, 6) with B = 65/178); proves complete fixed-singlet-slice 16-Weyl (+3 ν_R, Mod 43 28 - 96 = -68) classification: minimal-singlet slice n1 = 1 uniquely selects (9, 5) (b2 = -1/6, b3 = -9/2, B = 65/64) under AF + B > 0.7172 (rejecting (1, 8) with B = 5/208 and (17, 2) with b2 = +5/2), while n1 = 7 slice (1 ℤ₂-odd DM singlet + 3 complex scalar ν_R partners) reduces identically to 3 n3 + 8 n8 = 61 and again uniquely selects (7, 5, 7); proves non-singular 2×2 Witness-B unification Jacobian det = 116/15 ≠ 0 uniquely determining (tThr, tGap, aU) with zero continuous free parameters, physical positivity 0 < tThr ∧ 0 < tGap iff (a2 - a3)/(a1 - a2) ∈ (115/218, 55/74) (for a2 < a1, containing PDG 7172/10000), and exact negative slope dtU/dtThr = -35/74 along the α_1 = α_2 locus. HARD BOUNDARY: uniqueness holds under the minimal-singlet n1 = 1 (and extended n1 ≤ 2) assumption and fixed-singlet slices (n1 = 1, 7) — leaving n1 ≥ 3 unconstrained admits 26 additional AF + B > 0.7172 solutions starting at (9, 4, 3) and (8, 4, 6); 1-loop rational beta-function algebra only, excluding 2-loop RG running, Yukawa feedback, multiplet mass splittings, and proton-decay bounds"
    ],
    title := "PART 1 (MOD 60) — EXACT MINIMAL-SINGLET (n1 = 1, EXTENDED TO n1 ≤ 2) DIOPHANTINE UNIQUENESS OF WITNESS B (7 Σ₃ + 5 Σ₈ + 1 S) FROM Str[1] = 0 + ASYMPTOTIC FREEDOM: proves (7, 5, 1) unique over ℕ for n1 ≤ 2 (26 unconstrained n1 ≥ 3 solutions disclosed), 16-Weyl fixed slices n1 = 1 → (9, 5) & n1 = 7 → (7, 5), and non-singular det = 116/15 unification-scale lock",
    paper := "Foundation/Rung2_Matter_3D/ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance.lean (Module 60, Part 1)" }

def node_epsilon_gw_cancellation_and_su5_quantized_froggatt_nielsen : NodeMeta :=
  { decl := ``epsilon_gw_cancellation_and_su5_quantized_froggatt_nielsen,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod53.{kL_GW}, Mod54.{fIRSq, fIR, fIRSq_pos, fIRSq_strictAnti, fIRSq_at_kL_GW_ne_half}",
      "MODEL: quantized bulk localization parameter quantizedC q ε = 1/2 + q ε around conformal fixed point c_0 = 1/2, universal ε-independent Froggatt–Nielsen profile fnProfile q R = if q = 0 then 1 / log R else (2 q) / (R^(2 q) - 1), and 3-generation SU(5) multiplet overlaps su5Overlap, su5UpYukawa, su5DownYukawa, su5LeptonYukawa with discrete Witness-B 10-multiplet charges witnessBq10 = ![3, 1, -1/2]",
      "SCOPE: proves exact exponent cancellation (2 quantizedC q ε - 1) * kL_GW ε K_UV K_IR = 2 q log(K_UV / K_IR) and universal single-profile factorization fIRSq (quantizedC q ε) (kL_GW ε K_UV K_IR) = ε * fnProfile q (K_UV / K_IR) across ALL regimes (UV q > 0, conformal q = 0, IR q < 0); proves exact ε_GW- and kL_GW-cancellation in every warped fermion overlap ratio fIRSq(q1)/fIRSq(q2) = fnProfile q1 R / fnProfile q2 R (with explicit UV, IR, and conformal-vs-UV closed forms) and strict hierarchy ordering q1 < q2 ⇒ fnProfile q2 R < fnProfile q1 R; proves SU(5) multiplet lock yielding quadratic up-quark scaling (f10 i / f10 j)², bare overlap equality su5DownYukawa = su5LeptonYukawa, simultaneous O(1) anarchic PMNS mixing for flavor-flat 5̄ (f5b i / f5b j = 1) and hierarchical 10-multiplet overlap ratios for hierarchical q10, and exact Witness-B K_UV = 10 K_IR certificate at q10 = (3, 1, -1/2) giving up-quark span = 185185 > 10^5 and exact 10-multiplet overlap-ratio ladder squares 1/55, 1/3367, 1/185185 (f10 1/f10 2 ∈ (1/8, 1/7), f10 0/f10 1 ∈ (1/60, 1/55), f10 0/f10 2 ∈ (1/450, 1/400)) with ZERO continuous flavor parameters. HONEST SU(5) TENSION DISCLOSURES & HARD BOUNDARY: (1) CKM-inversion tension: at q10 = (3, 1, -1/2) with K_UV = 10 K_IR, f10 0 / f10 1 ≈ 0.0172 is ~13× below PDG |V_us| ≈ 0.225 and inverted relative to f10 1 / f10 2 ≈ 0.135 (~3.2× above PDG |V_cb| ≈ 0.042), reflecting the classic SU(5) 10-multiplet unification tension (V_us ~ √(m_u/m_c) ≈ 0.04 ≪ 0.225), so reproducing physical V_us, V_cb requires split Q_i/u_i^c bulk charges or O(10) anarchic 5D Yukawa ratios; (2) Georgi–Jarlskog (1979) obstruction: generation-by-generation su5DownYukawa = su5LeptonYukawa holds only for the bare SU(5) overlap skeleton under equal unit 5D Yukawas, whereas realistic 1st/2nd-generation masses (m_μ/m_s ≈ 3, m_e/m_d ≈ 1/3 at M_U) require breaking m_μ = m_s, m_e = m_d via distinct O(1) anarchic 5D Yukawas after SU(5) breaking or a 45_H / Georgi–Jarlskog operator; does NOT derive discrete charges q_i from a 5D lattice action, compute O(1) Yukawa diagonalizations, or include 4D RG running"
    ],
    title := "PART 2 (MOD 60) — EXACT ε_GW-CANCELLATION THEOREM & A₄ = SU(5) QUANTIZED FROGGATT–NIELSEN POWER-LAW COLLAPSE: proves exact ε-independent fermion ratios across UV/conformal/IR regimes, SU(5) multiplet lock & Witness-B 185185 > 10^5 span + exact 10-multiplet overlap-ratio ladder (with honest CKM-inversion & Georgi–Jarlskog disclosures)",
    paper := "Foundation/Rung2_Matter_3D/ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance.lean (Module 60, Part 2)" }

def node_radiative_resonant_leptogenesis_inflation_scaling_and_pareto_wall : NodeMeta :=
  { decl := ``radiative_resonant_leptogenesis_inflation_scaling_and_pareto_wall,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod54.{rsC4FromMasses, rsC4FromMasses_le_iff}, Mod55.{obliqueT_RS, deltaIR, obliqueT_RS_mul_deltaIR, obliqueT_RS_le_iff_deltaIR_ge}, Mod59.{resonantReg}",
      "MODEL: 1-loop neutrino Dirac-Yukawa (Y_ν† Y_ν) RG Majorana splitting radiativeSplitting cRG y_nu M_U M_R = (cRG y_nu² / (16 π²)) log(M_U / M_R) from exact UV degeneracy M_1(M_U) = M_2(M_U), tree-level Majorana decay width majoranaDecayWidth y_nu M_R = y_nu² M_R / (8 π), candidate radiative loop factor radiativeLoopFactor invAlphaU = 1 / (4 π invAlphaU), and Mod 55/54 non-custodial BPRS + RS-GIM Pareto walls",
      "SCOPE: proves exact zero-parameter cancellation theorem Δ_rad / Γ = (cRG / π) log(M_U / M_R) and resonantReg Δ_rad Γ = x / (x² + 1) (x = (cRG / π) log(M_U / M_R)) completely independent of BOTH y_nu and M_R; certifies Witness-B log bounds 32 < log(418×10¹⁵ / 5000) < 33 and exact y_nu-independent Witness-B resonance 10 < Δ_rad / Γ < 11 and 1/12 < resonantReg Δ_rad Γ < 1/10 (≈ 0.097, within ~5× of maximal 1/2) for ALL y_nu ≠ 0, alongside Dirac-Yukawa benchmarks y_nu = 1/100 (∈ (10⁻⁵, 3×10⁻⁵)) and y_nu = 6/10000 (∈ (5×10⁻⁸, 10⁻⁷)) and general O(1) matching band Γ/2 ≤ Δ_rad ≤ 2 Γ ⇒ 2/5 ≤ resonantReg; proves candidate radiative inflation enclosure across invAlphaU ∈ [24.5, 26.5] giving radiativeLoopFactor ∈ (29/10⁴, 33/10⁴), square ∈ (8×10⁻⁶, 11×10⁻⁶) (order-matching, within ~15% of Starobinsky M_scal/M_Pl ≈ 1.22×10⁻⁵), and fourth power ∈ (7×10⁻¹¹, 12×10⁻¹¹); and chains Mod 55's exact T_RS · Δ_IR invariant (71.2 < T_RS · Δ_IR < 78 on T ∈ [35, 38], obliqueT_RS ≤ 0.06 ⇒ Δ_IR > 1180) alongside Mod 54's ε_K quark-FCNC wall. STRICT HONESTY DISCLOSURES & HARD BOUNDARY: (1) In SM + Type-I seesaw, N_R is a complete gauge singlet whose 1-loop Majorana mass RGE 16 π² dM_R/d ln μ = (Y_ν† Y_ν) M_R + M_R (Y_ν† Y_ν)^T is driven exclusively by Y_ν† Y_ν (charged-lepton y_τ² enters the 1-loop RGE of Y_ν generating radiative CP phases and feeds into M_R splitting only at 2-loop O(Y_ν² y_τ² / (16 π²)²)); (2) radiativeLoopFactor^4 is registered explicitly as a CANDIDATE radiative scaling relation only — a 1-loop Coleman–Weinberg potential scales as α_U/(4π) (~3×10⁻³), NOT (α_U/(4π))⁴ (~10⁻¹⁰), so deriving 10⁻¹⁰ rigorously from first principles still requires either a 2-loop quartic + ξ ~ 4π/α_U or a dynamical scalaron mass derivation; does NOT solve coupled 2-loop seesaw RGEs or compute custodial SO(4) bulk oblique loops"
    ],
    title := "PART 3 (MOD 60) — EXACT y_ν- & M_R-INDEPENDENT 1-LOOP Y_ν† Y_ν RADIATIVE RESONANT LEPTOGENESIS, CANDIDATE RADIATIVE INFLATION SCALING & IRREDUCIBLE NON-CUSTODIAL PARETO WALL: proves Δ_rad/Γ = (cRG/π) log(M_U/M_R) ∈ (10, 11) & resonantReg ∈ (1/12, 1/10) independent of y_ν, candidate (α_U/(4π))⁴ ∈ (7×10⁻¹¹, 12×10⁻¹¹), and exact 71.2 < T_RS·Δ_IR < 78 + ε_K Pareto wall",
    paper := "Foundation/Rung2_Matter_3D/ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance.lean (Module 60, Part 3)" }

def node_clr_zero_parameter_reduction_master_bridge : NodeMeta :=
  { decl := ``clr_zero_parameter_reduction_master_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.{R0, scha_sharp, R0_deriv_pos}, Mod43.{sm_actual_supertrace_nonzero}, Mod47.{F_Bessel, guardrail3_conformal_coherence_breathing_and_radion_obstruction}, Mod49.{specPlanckAdjoint, totalStr1, witness_specPlanckAdjoint_exact}, Mod53.{V_GW_lead, kL_GW, ε_half, clr_supercritical_ordered_pair_exists, clr_coherence_boundary_goldberger_wise_hierarchy}, Mod54.{fIRSq, fIR, rsC4FromMasses, rsC4FromMasses_le_iff}, Mod55.{obliqueT_RS, deltaIR, obliqueT_RS_mul_deltaIR, obliqueT_RS_le_iff_deltaIR_ge}, Mod58.{singletAnnih, singletSigmaSI, relicDensity, higgs_portal_singlet_relic_invariant_lz_reopening_and_unitarity}, Mod59.{resonantReg, cSphaleron, etaB_leptogenesis, cSphaleron_sm_and_bounds, witness_b_resonant_leptogenesis_planck_certificate, clr_coherence_neutrino_leptogenesis_cosmology_closure_bridge}, and Parts 1–3",
      "MODEL: Rung-0 Spine.clr supercritical equilibria with Coherence Capital capital (R0 K) K = F_Bessel K evaluated at pure integer lattice coordination numbers (r_4D = 5 for 4-Diamond 4D brane, r_5D = 7 for 4-Diamond × ℤ 5D bulk) via scha_sharp + R0_deriv_pos universal fixed-point sandwich r(r-4)/4 < K² < r(r-2)/4, unified with Witness B's minimal-singlet Diophantine spectrum, SU(5) ε_GW-canceling flavor collapse, y_ν-independent 1-loop Y_ν† Y_ν radiative resonant leptogenesis, candidate inflation scaling, non-custodial Pareto wall, ε_K FCNC wall, and singlet DM plateau",
      "SCOPE: proves universal exact analytic Spine.clr fixed-point sandwich r(r-4)/4 < K² < r(r-2)/4 for all r > 4; proves existence and uniqueness of zero-knob coordination-number fixed points K_4D ∈ (1, 2) (r = 5) and K_5D ∈ (2, 3) (r = 7) with exact analytic ratio 7/6 < K_5D / K_4D < 8/3 (numeric K_4D ≈ 1.474, K_5D ≈ 2.770, K_5D/K_4D ≈ 1.879), strict Coherence Capital ascent 0 < capital(K_4D) < capital(K_5D), positive kL_GW ε K_5D K_4D, and exact ε_GW-canceling Froggatt–Nielsen fermion ratios directly on (K_5D, K_4D); and cleanly chains 7 properly-scoped top-level conjuncts on ONE Spine.clr substrate: (1) subcritical melt collapse (0 < r ≤ 4), (2) pure coordination fixed points (5, 7), (3) minimal-singlet (n1 = 1 & n1 ≤ 2) Witness-B Diophantine uniqueness (7, 5, 1) + 16-Weyl fixed-singlet slices + det = 116/15 unification lock, (4) locked K_UV = 10 K_IR Witness-B throat (35 < T_GW < 38, binding strictly K_IR/T_GW-dependent clauses) unifying SU(5) quantized flavor collapse (185185 > 10^5 span + all three exact 10-multiplet overlap ratios (1/8, 1/7), (1/60, 1/55), (1/450, 1/400)) + Mod 55 irreducible non-custodial Pareto wall 71.2 < T_RS · Δ_IR < 78 (obliqueT_RS ≤ 0.06 ⇒ Δ_IR > 1180) on T_GW + Mod 54 ε_K FCNC wall on T_GW, (5) K_IR-independent exact y_ν- & M_R-independent 1-loop Y_ν† Y_ν radiative resonant leptogenesis (∀ y_nu ≠ 0, 10 < Δ_rad/Γ < 11 ∧ 1/12 < resonantReg Δ_rad Γ < 1/10) + Mod 59 c_sph = 28/79 + Planck η_B, (6) K_IR-independent candidate radiative inflation scaling (α_U/(4π))⁴ ∈ (7×10⁻¹¹, 12×10⁻¹¹) [explicitly marked candidate, not dynamically derived], and (7) K_IR-independent Mod 58 singlet DM thermal plateau. HARD BOUNDARY: pure coordination-number fixed points (5, 7) yield K_5D/K_4D ∈ (7/6, 8/3) (ln(K_5D/K_4D) ≈ 0.631, ~3.65× smaller than ln 10 ≈ 2.303, so reaching T_GW ∈ (35, 38) at r = (5, 7) requires smaller ε ~ 0.017 vs ε_half ≈ 0.0616 at K_UV = 10 K_IR); Diophantine uniqueness assumes minimal singlet n1 = 1 (or n1 ≤ 2, with 26 unconstrained n1 ≥ 3 solutions); witnessBq10 carries the classic SU(5) 10-multiplet CKM-inversion tension and bare su5DownYukawa = su5LeptonYukawa requires Georgi–Jarlskog / anarchic breaking for generations 1–2; does NOT dynamically derive bulk anomalous dimension ε, discrete SU(5) charges q_i, or the 10⁻¹⁰ inflationary amplitude from Rung-0 microscopic oscillator dynamics"
    ],
    title := "PART 4 (MOD 60) — PURE COORDINATION-NUMBER SPINE.CLR FIXED POINTS (r_4D = 5, r_5D = 7) & UNIFIED ZERO-PARAMETER REDUCTION MASTER BRIDGE (ROOTED): proves universal r(r-4)/4 < K² < r(r-2)/4 sandwich, zero-knob 7/6 < K_5D/K_4D < 8/3 with ε_GW-canceling flavor ratio, and master bridge uniting minimal-singlet Diophantine (7, 5, 1), SU(5) collapse, y_ν-independent radiative resonant leptogenesis, candidate inflation scaling & Pareto wall",
    paper := "Foundation/Rung2_Matter_3D/ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance.lean (Module 60, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance
