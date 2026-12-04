# Wave 26 Cold-Start Lean 4 R1 Referee Report (`Neon xhigh`)

- **Worktree / Commit:** `/Users/parzival/workspace/oneirocom/project89/wt-wave26-factual-oscillator-laws` · `exp/wave26-factual-oscillator-laws` @ `78f7df66e3a3f9d1597bb2160d503a1dc7ec348d`
- **Module:** `Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean` (2,164 lines, 5 registered Rung-0 `.proven` `.rooted` theorems)
- **Verdict:** **`REVISE (0B / 2S / 6m)`** (`0` Blockers / `2` Substantive / `6` Minor)

---

## Executive Summary

The Lean 4 proofs are **kernel-sound, build-clean, and trust-boundary clean**: zero `sorry`, zero forbidden tokens, zero warnings, `#print axioms` strictly `[propext, Classical.choice, Quot.sound]` across all 5 theorems, `./foundationctl check --strict` passes (`2650` Lean nodes), and all 5 `NodeMeta` records match `generated/registry.yaml` byte-for-byte with genuine Spine-rooted objects reached (`loheRHS`, `Coupling`, plus `SpineStuartLandau.slCanonFlow`, `SpineStuartLandau.landauGain`, `Oscillator`, and `SpineInhibition.inhEnergy` in Theorem 4).

Revision is required before merge because of **two substantive mathematical/honesty defects**:
1. **`S1` (Theorem 4(b3) & 4(c)):** The claimed anti-symmetric linear-stability eigenvalue `-4*(1-γ)*μ/(1+γ)` is **off by a factor of 2** from the true Jacobian eigenvalue `-2*(1-γ)*μ/(1+γ)` (caused by differentiating `F₀ - F₁ = 2δ̇` with respect to `δ` where `x - y = 2δ`), AND the Lean statement only checks **1 scalar component per direction** (3 of 9 Jacobian entries/components) while claiming **"FULL 3D LINEAR STABILITY"** / **"3D Jacobian HasDerivAt linear stability"**.
2. **`S2` (Theorem 5):** The headline claim across header, section title, docstring, and registered `NodeMeta.title` advertises **"Coherence-Weighted SNR Denoising"**, yet Section 5 contains **zero weights and zero coherence variables** — only the unweighted uniform average `empMean`.

Plus **6 crisp Minor (`m1`–`m6`) findings** (including a formula typo `α•K_0` vs `α•k_topic` in Theorem 2's header/docstring, ray-vs-global drift wording in Theorem 4(b3), omitted `q_lead2_Q` `O(D)` invariance in Theorem 2(d), unused/over-constrained binders in Theorems 1(b), 4(b1), 4(b2), and SCOPE clarifications).

---

## Substantive Findings (`2S`)

### `S1` — Theorem 4(b3) & 4(c): Factor-of-2 error in anti-symmetric Jacobian eigenvalue (`-4(1-γ)μ/(1+γ)` vs true `-2(1-γ)μ/(1+γ)`) and incomplete 3D Jacobian verification
- **Locations:**
  - Header `L21` (`FULL 3D LINEAR STABILITY`),
  - SCOPE `L138–L140` (`exporting explicit HasDerivAt linear-stability eigenvalues along symmetric radial (-2 μ), anti-symmetric splitting (-4 (1 - γ) μ / (1 + γ) < 0), and transverse distractor (μ_3 - 2 γ μ / (1 + γ) < 0) directions`),
  - Theorem 4 docstring `L1543–L1545` (`exported 3D Jacobian HasDerivAt linear stability (symmetric -2 μ < 0, anti-symmetric -4(1-γ)μ/(1+γ) < 0, ...)`),
  - Theorem 4(b3) `L1627–L1640` (`slCompField` derivatives),
  - Theorem 4(c) witness `L1653` (`-4 * (1 - (1 / 2 : ℝ)) * 1 / (1 + 1 / 2) = -(4 / 3)`),
  - `NodeMeta` `L2154` & `generated/registry.yaml` (`exported HasDerivAt 3D linear stability (radial -2*mu < 0, anti-symmetric -4*(1-gamma)*mu/(1+gamma) < 0, ...)`).
- **Exact defect:**
  1. **Factor-of-2 eigenvalue error:** For `slCompField μ γ` at `a* = (r₀, r₀, 0)` with `r₀² = μ_shared / (1 + γ)`, the exact 3×3 Jacobian is
     $$DF(a^*) = \begin{pmatrix} -2 r_0^2 & -2\gamma r_0^2 & 0 \\ -2\gamma r_0^2 & -2 r_0^2 & 0 \\ 0 & 0 & \mu_3 - 2\gamma r_0^2 \end{pmatrix}.$$
     On the eigenbasis `v_sym = ![1, 1, 0]`, `v_anti = ![1, -1, 0]`, `v_trans = ![0, 0, 1]`, its three exact eigenvalues are:
     - `λ_sym = -2 * μ_shared`,
     - `λ_anti = -2 * (1 - γ) * μ_shared / (1 + γ)` (**not** `-4 * (1 - γ) * μ_shared / (1 + γ)`!),
     - `λ_trans = μ₃ - 2 * γ * μ_shared / (1 + γ)`.
     At `L1631–L1634`, differentiating `F₀(r₀+δ, r₀-δ, 0) - F₁(r₀+δ, r₀-δ, 0)` w.r.t. `δ` differentiates `ẋ - ẏ = 2 δ̇` w.r.t. `δ` (since `x - y = 2 δ`), producing `2 * λ_anti = -4(1-γ)μ/(1+γ)` (`-(4/3)` at `μ = 1, γ = 1/2` in `L1653`), yet SCOPE `L139` explicitly calls `-4(1-γ)μ/(1+γ)` the linear-stability **eigenvalue**.
  2. **Incomplete 3D Jacobian proof:** `L1628–L1640` only checks **1 scalar projection per direction** (`F₀` along `v_sym`, `F₀ - F₁` along `v_anti`, `F₂` along `v_trans`). None of the 6 off-diagonal/orthogonal components (`F₁, F₂` along `v_sym`; `F₀ + F₁, F₂` along `v_anti`; `F₀, F₁` along `v_trans`) are checked in the theorem statement. Checking only 3 diagonal/Rayleigh numbers on a 3×3 Jacobian does not rule out off-diagonal coupling/shear and therefore does not establish full 3D linear stability.
- **Live receipt:** Lean Probe `P1` (`EXIT 0`) verifies all 9 directional derivative components (`3 eigenbasis directions × 3 coordinates`), confirming `DF(a*) v_sym = (-2 μ_shared) • v_sym`, `DF(a*) v_anti = (-2 (1 - γ) μ_shared / (1 + γ)) • v_anti`, and `DF(a*) v_trans = (μ₃ - 2 γ μ_shared / (1 + γ)) • v_trans`.
- **R2 Fix:**
  - In Theorem 4(b3), export all 3 coordinate `HasDerivAt` equations (or `HasFDerivAt` with explicit 3×3 Jacobian) along all 3 eigenbasis directions `v_sym = ![1, 1, 0]`, `v_anti = ![1, -1, 0]`, `v_trans = ![0, 0, 1]`, with exact anti-symmetric eigenvalue **`-2 * (1 - γ) * μ_shared / (1 + γ) < 0`**.
  - Update witness `L1653` to `-2 * (1 - (1 / 2 : ℝ)) * 1 / (1 + 1 / 2) = -(2 / 3)` and sync `L139`, `L1544`, `L2154`, and `generated/registry.yaml`.
  - Also note in SCOPE that this 3D linear stability holds on the real 3-mode amplitude field `slCompField` (the zero-phase invariant manifold of `slCanonFlow + inhForce`, since phases are `U(1)`-neutral when `K = zeroC, ω = 0, c = 0`).

### `S2` — Theorem 5: "Coherence-Weighted SNR Denoising" has zero weights anywhere in the Lean formalization
- **Locations:**
  - Header `L26` (`EQUAL-CAPACITY COHERENCE-WEIGHTED 1/k SNR VARIANCE DENOISING`),
  - Section title `L1917`, docstring `L1964`, comment `L1991`,
  - `NodeMeta` `L2161` & `generated/registry.yaml` (`EQUAL-CAPACITY COHERENCE-WEIGHTED SNR DENOISING (1/k VARIANCE LAW)`),
  - Actual Lean statement `L1992–L2043` (uses only uniform `empMean x := (1 / (k : ℝ)) • ∑ r, x r` from `L754`).
- **Exact defect:** No weight vector `w : Fin k → ℝ` and no coherence weights appear anywhere in Section 5; Theorem 5(b)–(d) solely analyzes the unweighted uniform arithmetic mean `empMean`.
- **R2 Fix (choose either):**
  - **Option A (stronger math, fulfills title):** Generalize Theorem 5(b) to convex coherence weights `w : Fin k → ℝ` (`∀ r, 0 ≤ w r`, `∑ r, w r = 1`), prove exact weighted variance `‖weightedMean w x - s‖² = σ² * ∑ r, (w r)²`, strict variance reduction `< σ²` whenever `∀ r, w r < 1` (`0 < σ`), and optimality of equal weights `σ² / k ≤ σ² * ∑ r, (w r)²` (Cauchy–Schwarz) attained at `w ≡ 1/k` (`empMean`).
  - **Option B (honest naming):** Rename "Coherence-Weighted" → "Uniform-Mean / Empirical-Mean (`1/k`)" across `L26`, `L1917`, `L1964`, `L1991`, and `NodeMeta` `L2161` (and regenerate `generated/registry.yaml`).

---

## Minor Findings (`6m`)

1. **`m1` (`L10`, `L833`) — Theorem 2 header & docstring write `α•K_0` instead of `α•k_topic`:**
   - `L10` and `L833` write `(1/β)•(K_j - α•K_0) = R^[j] φ_0`, whereas Theorem 2(a) (`L846`, `L860`) defines `K := affinePhaseKey α β k_topic R φ₀` (so `K 0 = α•k_topic + β•φ₀ ≠ k_topic`) and recovers via `recoverPhase α β k_topic (K j) = (1/β)•(K j - α•k_topic)`. Live Lean Probe `P2` (`EXIT 0`) confirms `recoverPhase 2 1 (K 0) (K 1) ≠ rot90Euc2^[1] e0Euc2`. (`NodeMeta` `L2140` already correctly says `alpha*k_topic`.)
   - **Fix:** Change `K_0` → `k_topic` at `L10` and `L833`.

2. **`m2` (`L140`, `L1545`, `L1636`, `L2154`) — Theorem 4(b3) "global strict negative drift for all `x > 0`" omits "along the transverse ray `(a*₀, a*₁, x)`":**
   - `L1643` proves `∀ x > 0, slCompField μ γ ![aStar 0, aStar 1, x] 2 < 0` (modes 0, 1 held at `aStar`). Live Lean Probe `P5` (`EXIT 0`) proves `0 < slCompField ![1, 1, 1/2] (1/2) ![0, 0, 1/2] 2` even though `μ₃ = 1/2 < 2/3 = 2γμ/(1+γ)`.
   - **Fix:** Clarify phrasing at `L140`, `L1545`, `L1636`, and `NodeMeta` `L2154` to "strict negative drift along the full transverse ray `(a*₀, a*₁, x)` for all `x > 0`".

3. **`m3` (`L41`, `L840`, `L893–L898`, `L2140`) — Theorem 2(d) omits `O(D)` trajectory invariance for `q_lead2`:**
   - `L41`, `L840`, and `NodeMeta` `L2140` claim exact `O(D)` trajectory invariance over both lag-0 and lead-2, but `L893–L898` only defines `g_lag0_Q`, `q_lag0_Q` and proves `∀ τ, q_lag0_Q τ = q_lag0 τ`, omitting `q_lead2_Q τ = q_lead2 τ`.
   - **Fix:** Add `g_lead2_Q`, `q_lead2_Q`, and `∀ τ : ℝ, q_lead2_Q τ = q_lead2 τ` to Theorem 2(d).

4. **`m4` (`L487`, `L501/L605`, `L520`, `L538–L550`) — Theorem 1(b) unused binders & docstring detail:**
   - In Theorem 1(b)(iv), `E_base` is bound at `L520` across both conjuncts, yet the second conjunct (`L538–L550`) hardcodes `E_base = 0, β = 1` and ignores `E_base`; docstring `L487` omits `β = 1, E_base = 0` (SCOPE `L109` and `NodeMeta` `L2133` state it).
   - In Theorem 1(b)(i) (`L501`, `L605`), `1 ≤ p` is unused in the proof (`intro ... p _ ...`) because `capAlign 0 (V j₀) V = 1` trivially (Probe `P4` confirms `capPenalty 0 lam capConfW26 capBankW26 = 0` too).
   - **Fix:** Move `E_base` inside the first conjunct of 1(b)(iv) (or generalize the second conjunct to `0 < β` with `E_base c_conf ≤ E_base c_true` and `log p_conf - log p_true < β * lam`), mention `β = 1, E_base = 0` in docstring `L487` if kept specialized, and add a brief note or strict `< 0` off-episode bound at `1 ≤ p, 0 < lam` in 1(b)(ii) where `1 ≤ p` actually carries load.

5. **`m5` (`L864–L874`, `L1569–L1570/L1715`, `L1596–L1601`) — Over-constrained `Γ` in Theorem 4(b2), unused sign hypotheses in 4(b1), and redundant conjuncts in 2(b):**
   - **4(b2) (`L1596–L1601`):** Forces `a` and `a_reset` to share the *identical* `Γ, G`, even though state-dependent lateral inhibition (`Γ(t) = γ ∑ a_k(t)²`) yields distinct `Γ, Γ_reset` under persistent vs. reset initial conditions. Separating `(Γ_reset, G_reset)` makes 4(b2) strictly stronger at zero proof cost.
   - **4(b1) (`L1569–L1570`, `L1715`):** `0 < α_Q` and `dip_n < dip_v` are unused (`_`) in the proof at `L1715` (implied in product by `E_n < E_v` and `E_v - E_n < α_Q * κ * d * (dip_v - dip_n)`). Keeping them is fine as physical sign pins, or drop/use them cleanly.
   - **2(b) (`L864–L874`):** `inner < 1` is repeated right after `= inner ℝ (R φ₀) φ₀` under `inner ℝ (R φ₀) φ₀ < 1`, and `L872–L874` repeats `inner < 1 ∧ ∃ R φ₀, ...` immediately after the concrete witness `‖e0Euc2‖ = 1 ∧ inner ℝ (rot90Euc2 e0Euc2) e0Euc2 = 0`.

6. **`m6` (`L128–L131`, `L147–L151`, `L1652–L1653`) — SCOPE precision notes & Theorem 4(c) witness linkage:**
   - **Theorem 4(a) SCOPE (`L128–L131`):** Clarify that the shared-inhibition ansatz `a_i' = (μ(E_i) - Γ(t)) a_i` matches `slCompField` specifically at `γ = 1` (where `a_i² + ∑_{j≠i} a_j² = ∑_j a_j² = Γ(t)`), while per-mode self-saturation `-(1 - γ) a_i²` for `γ ≠ 1` lies outside this integrating-factor form.
   - **Theorem 5(b) SCOPE (`L147–L151`):** Note that for `σ ≠ 0`, `k` pairwise-orthogonal vectors of norm `|σ| > 0` exist in `EuclideanSpace ℝ (Fin D)` iff `k ≤ D` (witnessed at `D = 2, k = 2` in 5(d)).
   - **Theorem 4(c) (`L1652–L1653`):** The last two witness conjuncts are bare arithmetic equalities (`norm_num`) rather than instantiated `HasDerivAt` / eigenvalue statements on `slCompField ![1, 1, 1/2] (1/2) (coActiveEq 1 (1/2))` (and `L1653` must change from `-(4/3)` to `-(2/3)` under `S1`).

---

## Verified Clean Edge Cases (No Defect Found)
- **Theorem 1:** `D = 0` harmless (`‖V j‖ = 1` unsatisfiable on `Fin 0`, non-vacuous for `D ≥ 1`); `[NeZero m]` properly enforces nonempty bank for `Finset.sup'`; `IsPosSimplex` prevents `log 0`; `p_true < p_conf` + `p_conf - p_true < lam` implies `0 < lam`; `withinClassPoEDist` non-vacuity verified by Probe `P3`.
- **Theorem 2:** `conjIso Q R = (Q.symm.trans R).trans Q` applies `Q (R (Q.symm v))` (`Q ∘ R ∘ Q⁻¹`) accurately; `[NeZero N]` strictly required in 2(c) to prevent `1 / 0 = 0`; non-periodic separation properly scoped to lag 0 and lead 2 only (`L117–L118`).
- **Theorem 3:** Signed weights summing to `1` explicitly scoped (`L120`); `V = 0` excluded by `∑ π = 1`; `d_orth = 0` harmless in 3(c); 3(e) concretely witnesses all clauses of 3(a)–(d).
- **Theorem 4:** `1 ≤ t`, `0 < dt`, `0 < c`, `0 < 1 + dt*(μ(E i) - Γ t)` in 4(a) discrete and `0 < t` in 4(a) continuous are all sharp; `spine_sl_inh_eq_slCompField` (`L1453–L1498`) is a genuine exact algebraic identity on `SpineStuartLandau.slCanonFlow + SpineInhibition.inhForce` with `lam = γ / 2` and `singletonMods3`; non-vacuity of 4(a) verified by Probe `P6`.
- **Theorem 5:** `N = 0` in 5(a) vacuously safe (`Fin 0`); `Q_rebase : EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D)` genuinely covers all `O(D)` including reflections (`det = -1`); `2 ≤ k, 0 < σ` sharp for strict denoising; `5(d)` witnesses `D = 2, k = 2` with `rot90Euc2`.

---

## Live Verification Receipts

| Check | Command / Probe | Result |
|---|---|---|
| Git state & diff | `git status --porcelain`, `git rev-parse HEAD`, `git diff main..HEAD --stat` | Clean worktree (before & after); `78f7df66e3a3f9d1597bb2160d503a1dc7ec348d`; 3 files (`Foundation.lean`, Wave-26 `.lean`, `generated/registry.yaml`) |
| Forbidden tokens | `grep -nE '\b(sorry\|admit\|axiom\|native_decide\|unsafe\|opaque\|implemented_by\|extern\|maxHeartbeats)\b\|/Users/\|linter\..*false' ...` | `NO_FORBIDDEN_TOKENS` (0 hits) |
| Live Lean compile | `lake env lean Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean` | **EXIT 0**, 0 errors, 0 warnings |
| `#print axioms` (all 5 theorems) | `lake env lean --stdin` | All 5 strictly `[propext, Classical.choice, Quot.sound]` |
| `foundationctl check --strict` | `PYTHONDONTWRITEBYTECODE=1 ./foundationctl check --strict` | **EXIT 0**: `PROGRAM CHECK PASS: 31 claims, 21 packets, 2542 events, 18 organs, 2650 Lean nodes` |
| `GenViews` gates & registry sync (read-only) | Read-only Lean verifier running `GenViews` `collectAxioms`, `AXIOM_ALLOWLIST.txt`, `reachesSpine`, `foundationDeps` rung-monotonicity, and exact `renderRow` comparison against `generated/registry.yaml` for all 5 Wave-26 nodes + Python sort/count check *(note: full `lake env lean --run Tools/GenViews.lean` writes `generated/registry.yaml` and exceeded 7m in interpreted mode over 2,650 nodes, so read-only per-node gate verification was used to keep the worktree strictly unmodified)* | **`ALL_5_W26_GENVIEWS_GATES_PASS`**: all 5 nodes `rung=0`, `hasSorry=false`, `offlist=false`, `higherRungDeps=[]`, `exactRegistryMatch=true`; `SORTED_OK count=2650 w26_count=5`; Thms 1,2,3,5 reach `[Coupling, loheRHS]`, Thm 4 reaches `[SpineInhibition.inhEnergy, SpineStuartLandau.landauGain, Oscillator, SpineStuartLandau.slCanonFlow, Coupling, loheRHS]` |
| Live Lean Probes `P1–P6` | `lake env lean --stdin` (`P1` full 9-component Jacobian eigenvector derivatives confirming `λ_anti = -2(1-γ)μ/(1+γ)`, `P2` counterexample to `K_0` recovery formula, `P3` Thm 1(b)(iv) non-vacuity, `P4` `p = 0` degeneracy, `P5` `slCompField ![1,1,1/2] (1/2) ![0,0,1/2] 2 > 0`, `P6` Thm 4(a) discrete & continuous non-vacuity) | **EXIT 0**, 0 errors, 0 warnings |

