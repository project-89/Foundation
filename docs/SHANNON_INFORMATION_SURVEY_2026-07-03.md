# Shannon-Information Archaeology — the derivations that fed the Shannon-CLR, and what is kernel-provable on the existing Bessel tree (2026-07-03)

*Survey of every Shannon/information-theoretic derivation in the corpus (registry → canon → engine →
experiments), triggered by the user directive: "look at the shannon information derivations we have in
the LT experiments, as it also informed the shannon CLR." Companion to
`LEARNING_THERMODYNAMICS_2026-07-02.md` (the free-energy side of the same coin). All identities below
were re-verified numerically this session (`experiments/shannon_checks.py` (copied in-tree from the session scratchpad), machine-precision unless
stated); all claims cite file:line. Labels: PROVEN (kernel-certified Lean) / DERIVED (corpus algebra,
verified) / EMPIRICAL / EXPLORATORY / SPECULATION / **WRONG** (found this session).*

---

## 0. Executive summary

1. **The von Mises CHANNEL CAPACITY theorem is LT-64** (`information_theoretic_bridge_theorem.md`).
   Its core identity `C_channel(β) = −log I₀(β) + β·R₀(β)` is exact algebra on objects that are
   **already kernel-certified** (`Bessel.lean` I₀/I₁/R₀, `hasDerivAt_log_I0`). The whole
   information ridge (LT-64/65/67/68 S¹ cores) rides the certified tree the way `EntropySpectrum.lean`
   did — **no new analytic machinery needed for the top 5 shortlist items** (§4).
2. **Three errors found** (none previously recorded):
   (a) LT-64 Cor 2.2's β→∞ limit "`C_channel → log 2π`" is **WRONG** — capacity diverges as
   `½log(2πβ) − ½` (numerics §3.4; the corpus itself contradicts it at LT-78 §9.1);
   (b) the registry's "7/7 numerical tests" for LT-64 (`theorem_registry.yaml:1283`) is **registry
   drift** — the stored artifact says **4/7** (`out/info_theory_bridge_exploration.json`, summary
   "4/7 tests passed/confirmed", test 5 "Capacity limits" `passed: False`);
   (c) LT-78 Cor 9.2 ("CLR equilibrium maximizes η·C_channel − λK²", labeled DERIVED) is **FALSE** —
   it rests on the wrong derivative `dC_channel/dK = R₀` (`coulomb_gas_schwinger_correspondence.md:894`);
   the true derivative is `K·χ(K)`, and the two optimizers differ numerically (argmax at K=1.0937 vs
   CLR K*=2.1725 at r=6).
3. **"Does the CLR ascend channel capacity?" — precise answer** (§3.5): capacity is strictly
   increasing in K (kernel-ridable: `dC_channel/dK = K·χ > 0` via `R0_deriv_pos`), so capacity rises
   whenever CLR raises K — but **capacity is NOT the Lyapunov functional**; V = η[−c·log I₀ + K²/r]
   is (kernel-certified, `CLR.lean`). The only corpus claim that CLR *optimizes* capacity is LT-78
   Cor 9.2, which is wrong; LT-64 §8 lists "CLR as capacity gradient ascent" as **future work**
   (`information_theoretic_bridge_theorem.md:375`), never done. The correct exact statement is LT-67
   Thm 3.2's *evaluation identity* `V(K*)/η = C_channel(K*) − (K*)²/r` (verified 1e-13).
4. **The engine's "Shannon-CLR" term is not Shannon-derived.** The `S_ij = (v₂ᵢ−v₂ⱼ)²` push is
   Fiedler eigenvalue perturbation theory (LT-174); "Shannon" is inherited from LT-64's
   *interpretive frame* (K = channel SNR ⇒ preserve network connectivity = network capacity). The
   derived content is `∂λ₂/∂K_ij = (v₂ᵢ−v₂ⱼ)²` + budget neutrality `ΣS_ij = 0`; the capacity language
   is diagnosis, not theorem (§2).

---

## 1. The Bessel/entropy ridge — per-LT inventory

The `MIGRATION_STRATEGY.md:45` ridge: LT-57 → 58 → 59 → 60(done) → 61 → 64 → 67 → 62 → 65 → 68.
LT-57 is now also done (`EntropySpectrum.lean` + `BesselFamily.lean`). What the certified tree
already holds (all `.proven`, no sorry):

| Object | Where | Statement |
|---|---|---|
| `I0, I1, R0` defs (von Mises integrals) | `Foundation/Rung0_Substrate/Bessel.lean:23-27` | integral defs, no axiom |
| `I0_pos`, `hasDerivAt_I0` (I₀′=I₁), `hasDerivAt_log_I0` (=R₀) | `Bessel.lean:30,39,87` | the N-CLR-GRAD library fact |
| `hasDerivAt_I1` (I₁′ = I₀ − I₁/K), `hasDerivAt_R0` (R₀′ = 1 − R₀² − R₀/K) | `BesselDeriv.lean:102,124` | χ in kernel form |
| `In` family, `In_recurrence` ((n+1)Iₙ₊₁ = (K/2)(Iₙ−Iₙ₊₂)), `spectralRatio_recurrence` | `BesselFamily.lean:38,74,169` | LT-57 Thm 4.1 promoted |
| `I1_pos`, `massGap = −log R0`, `susceptibility_eq`, `zpe(β)=β−log I₀`, `zpe_eq_integral` | `EntropySpectrum.lean:53,105,123,131,219` | LT-57 core |
| `R0_deriv_pos` (χ>0), `R0_strictMonoOn` | `R0Monotone.lean:187,215` | monotonicity |
| `vonMisesPotential V(K)=η[−c·log I₀+K²/r]`, `clrDrift = −V′` | `CLR.lean:26-36` | N-CLR-GRAD |
| `gibbsEntropy = log Z − β⟨u⟩`, `dS_G/dβ = −β·Var ≤ 0` (finite ensemble) | `GibbsEntropy.lean:61,150,173` | LT-18 core |

### LT-57 — Entropy-Spectrum Correspondence (`registry:1087`; PROVED, **migrated**)
`m = −log C` (Thm 3.1), `ZPE = ∫₀^β(1−C)` (Thm 3.3), `χ = 1 − C² − C/β` (Thm 3.5), spectral-ratio
recursion (Thm 4.1). All kernel-certified (`EntropySpectrum.lean`, `BesselFamily.lean`). Not
information-theoretic per se — but it is the dictionary every information theorem below rides.

### LT-58 — Frame (SO(3)) Entropy-Spectrum (`registry:1110`; PROVED corpus, NOT migrated)
Primary doc `papers/current/lattice_theory/canon/v4_2026-02-14/43_frame_entropy_spectrum_correspondence_theorem.md`.
`a_l(K) = e^K[I_l(2K) − I_{l+1}(2K)]` (Thm 3.1, from Weyl integration — the hard part);
`Z_frame = a₀` (Cor 3.2); `b_l = e^K I_l(2K) = Σ_{j≥l} a_j` telescoping (Cor 3.3); three-term
recursion `a_l[1−K/(l(l+1))] = K·a_{l−1}/l − K·a_{l+1}/(l+1)` (Thm 4.1); degeneracy
`a_{l+1}/a_{l−1} = (l+1)/l` at K = l(l+1) (Thm 4.3). DERIVED, 8/8 numeric.
**Kernel status**: everything *downstream of the a_l definition* is Iₙ-algebra riding
`BesselFamily.In` — provable now if `a_l` is *defined* in its Bessel form (the character-integral
origin stays carried, exactly the `massGap`-definition pattern of `EntropySpectrum.lean:99-101`).

### LT-59 — Spectral Heat Equation (`registry:1134`; PROVED corpus, NOT migrated)
`da_l/dK = a_{l−1} + a_l + a_{l+1}` (Thm 3.1); rescaled `c_l = a_l e^{−3K}` satisfies discrete heat
equation (Thm 4.1); `d(log Z)/dK = a₁/a₀` (Thm 7.1); CLR = spectral thermostat (Thm 5.1). DERIVED.
**Kernel gap**: needs `hasDerivAt_In : In′ = (I_{n−1} + I_{n+1})/2` — ONE new
differentiate-under-the-integral lemma (same dominated-convergence pattern as `Bessel.lean:39`;
integrand `e^{Kcosθ}cosθ·cos(nθ)`, product-to-sum exactly as `BesselFamily.lean:59`). Verified
numerically this session (diff ≤ 1.4e-10, §11 of checks).

### LT-61 / LT-62 — Abelian-vs-non-abelian bistability, Weyl origin (`registry:1186,1210`; PROVED corpus)
S¹: `g(β)=R₀/β` strictly decreasing, two-phase; SO(3): interior max g=1.309 at K≈0.97 ⇒ subcritical
bifurcation; cause = Weyl denominator ⇒ Bessel *differences*. Information reading (via LT-64):
"capacity anomaly — two codebooks at the same rate" (`information_theoretic_bridge_theorem.md:205`,
EXPLORATORY). Kernel: the S¹ monotonicity side is close to the tree (needs g′<0, i.e.
βR₀′ < R₀ — rides `hasDerivAt_R0`); the SO(3) interior max is a numeric fact → cert bucket
(`MIGRATION_STRATEGY.md:56` already lists LT-61 there).

### LT-64 — Information-Theoretic Bridge = **the von Mises channel capacity theorem** (`registry:1261`; claim_label PROVED — honest status below)
Primary doc `papers/current/lattice_theory/information_theoretic_bridge_theorem.md`. What is actually derived:

- **Thm 2.1 (Channel Capacity Identity)** (`:89-102`): for the additive von Mises noise channel on S¹
  with uniform input, `C_channel(β) = −log I₀(β) + β·I₁(β)/I₀(β) = E₀ + β·C`.
  Proof = `C_channel = log 2π − H(vM_β)` with `H(vM_β) = log(2πI₀) − βC` (App A.1-A.2, `:453-472`).
  **DERIVED, exact** — re-verified against direct quadrature of the mutual-information integral this
  session, diff ≤ 6.7e-16 at β ∈ {0.5,1,2,5,10}.
- **Cor 2.2 (Capacity Limits)** (`:104-106`): β→0 gives C→0 (**correct**); "β→∞ gives
  C → log(2π) ≈ 1.84" — **WRONG**. `C_channel(β) = ½log(2πβ) − ½ + O(1/β)` → ∞ (numerics:
  C_channel(10³)=3.8726, C_channel(10⁶)=7.3267 vs claimed limit 1.8379). The stored verification
  artifact already recorded this failure: `out/info_theory_bridge_exploration.json` test
  "Capacity limits and Third Law" `passed: False` (the script's β=1000 evaluation NaN'd on
  unscaled `iv` overflow — but the claim fails even with overflow-safe evaluation). The corpus
  later derives the correct asymptote itself at `coulomb_gas_schwinger_correspondence.md:873-875`
  ("`C_channel → K − log I₀(K) ~ ½ log(2πK)` [large K]"). **The §3.3 "Third Law = capacity
  saturation" table (`:167-176`) rests on the wrong limit and is EXPLORATORY at best.**
- **Thm 2.3 (Rate-Distortion)** (`:110-114`): `R(D) = −log I₀(λ) + λ(1−D)` with `C(λ)=1−D`, cosine
  distortion. DERIVED (standard Blahut-form argument, App A.3). **Cor 2.4** (`:116-119`):
  `R(D)=C_channel(β)` at matched distortion `D = 1−C(β)` — trivial algebra given both formulas.
- **Conj 4.1 (SO(3) capacity)** (`:192-196`): `C_SO(3)(K) = −log a₀(K) + K·R₀(K)` — **HYPOTHESIS**,
  explicitly unproved (`:408`).
- §§3, 5, 6, 7 (dictionary, CLR-as-channel-optimization, neuroscience/ML applications) —
  EXPLORATORY prose, no theorems. §8 roadmap `:375` lists "CLR as capacity gradient ascent — Prove
  dC_channel/dK relation" as **undone future work** (see §3.5 below).
- **Registry drift**: `theorem_registry.yaml:1283` says "7/7 numerical tests"; the artifact
  (`out/info_theory_bridge_exploration.json`, timestamp 2026-02-17) says **4/7** (tests 1
  "C=1−D correspondence", 5 "Capacity limits", 7 "Key identity search" all `passed: False`).
  claim_label PROVED should be read as: *core identity DERIVED-exact; limits corollary partly wrong;
  SO(3) hypothesis; applications exploratory*.

### LT-65 — Compactness-Coding Correspondence (`registry:1285`; PROVED label, honest = DERIVED core + EXPLORE)
`compactness_coding_correspondence_theorem.md`. Gaussian entropy `H = ½ − E₀` **lacks** the β·C
term (Thm 3.1, `:86-96`); non-compact capacity diverges without an external power constraint
(Thm 3.2 + Cor 3.3, `:100-110`); von Mises = wrapped Gaussian, wrapping creates the Bessel structure
via Poisson summation (Thm 4.1, `:118-130`). Registry note itself honest: "4/7 tests PASS (3
EXPLORE)" (`registry:1305`). Kernel: Thm 3.1's Gaussian side is one-line Gaussian-integral algebra
(mathlib has Gaussian integrals); the wrapping theorem needs Poisson summation — mathlib has
`Real.tsum_exp_neg_mul_int_sq`-family / Jacobi theta machinery, MEDIUM. Low priority: the *contrast*
is the content, and half of it lives off the compact tree.

### LT-66 — Compact-Noncompact Interface (`registry:1308`)
Law 3 = "K sets channel capacity C(K) = −log I₀ + K·R₀" — same object as LT-64, no new math.
Law 4 (effective compactification, K_eff_max ≈ 4.38) is a numeric-cert candidate. 5/8 tests pass.

### LT-67 — CLR Potential Theory & Information-Theoretic Barriers (`registry:1333`; PROVED corpus, S¹ core half-migrated)
`clr_potential_theory_barriers.md`. The information-relevant results:

- **Thm 2.1** (`:59-65`): CLR is gradient descent on `V(K) = η[−ψ(K) + K²/r]`, ψ = ∫R₀. The S¹
  instance **is already kernel-certified** (`CLR.lean:36`, via `hasDerivAt_log_I0`).
- **Thm 3.2 (Information Decomposition)** (`:100-113`): at S¹ equilibrium `R₀(K*) = 2K*/r`,
  `V(K*)/η = C_channel(K*) − (K*)²/r`. Pure conditional algebra; re-verified this session to
  ≤ 9.7e-14 at r ∈ {4.5,5,6,8}. **This is the ONLY correct corpus link between the certified CLR
  potential and channel capacity** — top shortlist item.
- **Thm 4.1 + a₀′ = a₁** (`:136-159`): SO(3) potential `V = η[−log a₀ + K²/r]`; the key lemma
  `a₀′ = a₁` is proven from `d/dK I_n(2K) = I_{n−1}(2K) + I_{n+1}(2K)` (`:140-146`); re-verified
  numerically (diff ≤ 1.6e-8). Rides the same missing `hasDerivAt_In` as LT-59.
- **Thms 4.2/4.3, Cor 4.4** (`:175-195`): escape/fallback barriers in exact Bessel form; barrier
  annihilation at r_c and r=2. DERIVED (conditional on the LT-60 landscape facts).
- **Thm 5.1 Kramers** (`:213-225`): imported standard theory (honest: the *formula* is imported,
  the *inputs* are Bessel-exact). **Prop 5.2** (`:229-237`): S¹ curvature uses
  `R₀′ = 1 − R₀/K − R₀²` — literally `BesselDeriv.hasDerivAt_R0`, already PROVEN.
- **Thm 6.1** (`:251-257`): traps ⟺ non-abelian (Weyl). DERIVED given LT-61/62.

### LT-68 — Entanglement & Spectral Entropy (`registry:1356`; PROVED label, honest = DERIVED algebra + one HYPOTHESIS)
`entanglement_spectral_entropy_theorem.md`. The Shannon-entropy-proper results:

- **Def 3.1 + Thm 3.2** (`:156,165-183`): Bessel spectral distribution `p_n = I_n(K)/e^K` (n∈ℤ,
  normalized by Jacobi-Anger `Σ I_n = e^K`); its **Shannon entropy**
  `H_spec(K) = K − e^{−K} Σ I_n log I_n`. DERIVED. Limits (Thm 3.3, `:187-218`): H_spec→0 at K=0;
  `H_spec ~ ½log(2πK) + ½` at large K (re-verified: K=100 gives 3.721522 vs asymptote 3.721524).
- **Thm 4.1 (Rényi-2 = Parseval)** (`:247-262`): `S₂(K) = −log Σp_n² = 2K − log I₀(2K)`, via
  `Σ_n I_n(K)² = I₀(2K)`. Re-verified to 1e-12 (scaled sums).
- **"Cor 4.2b"** (survey-assigned label; the identity is §4.1 body text at `:282-285` — the corpus's own Corollary 4.2 at `:289` is "Spectral Purity"): `S₂(K) = C_channel(2K) + 2K(1 − C(2K))` — **exact algebra** linking
  Rényi-2 purity to LT-64 capacity at doubled coupling; re-verified to ≤ 4.4e-16.
- Calabrese-Cardy entanglement scaling (Thm 5.2) — **HYPOTHESIS** (imported CFT result), as the
  paper itself labels (`:21`). `dS_ent/dt = χ/(6mC)·K̇` (CLR-entanglement coupling) is DERIVED
  *conditional on* that hypothesis.
- Note: `H_spec(K)` and `C_channel(β) = ½log(2πβ) − ½ + …` share the same leading asymptote up to
  the constant (+½ vs −½) — the corpus does not remark on this; the difference is exactly 1 nat
  (discrete-Gaussian vs noise-deficit entropy). EXPLORATORY observation, this survey.

---

## 2. The Shannon-CLR lineage — what actually licensed the engine term

**The engine composes TWO rules** (`lattice_engine/src/clr.rs:1-13`,
`lattice_engine/src/l0_clr.rs:22-28`):

```
dK_canon = η · c_elig[e] · ΔI_H − 2ηλ · K_total[e]      [LT-21 CanonCLR]
dK_shan  = η_shannon · I_phase · S_ij  (gated I_phase > τ_gate)   [LT-174 Shannon push]
S_ij     = (v₂ᵢ − v₂ⱼ)² − ⟨(v₂ᵢ − v₂ⱼ)²⟩                 [zero-mean Fiedler sensitivity]
```

**Lineage of each piece:**

- **CanonCLR** is licensed by LT-21 Thm 3.3 (score identity): the update direction is an unbiased
  estimate of `∇_K J(K)`, `J(K) = E[∫I_H dt] − λ‖K‖²`
  (`canon/v4_2026-02-14/21_coherent_learning_rule.md:134,341-348`; Lyapunov `V = −J + λ‖K‖² + C₀`
  at `:666`). **No Shannon content** — LT-21 contains zero occurrences of "Shannon". The
  DERIVED status is "proved under CLR-A1..A4 using the Paper-18 Gibbs measure" (`:445`).
- **The Shannon push** is licensed by LT-174 (`shannon_sensitive_clr_theorem.md`,
  `registry:3202`, EMPIRICALLY_SUPPORTED). Its derivation chain (`:53-99`):
  1. *Diagnosis* (§1.3, `:53-57`): from LT-64, `K_ij` IS the SNR of a von Mises channel on bond ij
     with per-bond capacity `C_channel(K)`; but pure CLR kills vortex-core bonds, disconnecting the
     graph → **network** capacity → 0 even as per-bond quality → 1. This step is
     **interpretive** — the Shannon bridge motivates *what to protect*, it does not derive the term.
  2. *Derivation* (§2.1-2.3, `:66-99`): product rule on coherence capital `𝒞 = I_phase·ρ`;
     the structural gradient reduces to first-order eigenvalue perturbation
     `∂λ₂/∂K_ij = (v₂ᵢ−v₂ⱼ)²` ("exact for simple λ₂", `:96-99`). **DERIVED** (standard
     perturbation theory + product rule). Budget neutrality `ΣS_ij = 0` by construction (§2.4).
  3. *Validation*: Experiment 169 — dead-bond revival 98-100%, budget conserved at machine eps,
     K_bulk = 2.08 (`registry:3216-3222`). EMPIRICAL.
- **So: "Shannon" in "Shannon-CLR" is a NAME inherited from the LT-64 bridge, not a Shannon-entropy
  derivation.** The derived content is spectral-graph algebra (Fiedler), plus the honest scope note
  that LT-174 predates the LT-07 global→local I_φ patch (`lattice_engine/docs/canon/00_CANONICAL_QUANTITIES.md:405-425`).
- The Rust `SpectralConstants::compute_weighted` computes v₂ of the **K-weighted** Laplacian L_K
  (LT-174 canonical form, `l0_clr.rs:30-31`), refreshed every 100 firings (`l0_clr.rs:56-58`).

**Disambiguation — four distinct "Shannon"s live in this program** (do not conflate):

| # | Object | Shannon entropy *of what* | Where | Rigor |
|---|---|---|---|---|
| 1 | Shannon-CLR push `S_ij` | nothing — Fiedler sensitivity; "Shannon" = LT-64-motivated name | `l0_clr.rs`, LT-174 | DERIVED (perturbation) + EMPIRICAL |
| 2 | von Mises channel capacity ridge | noise distribution on S¹ (differential entropy of the Gibbs state) | LT-64/65/66/67/68 | DERIVED exact (with the Cor 2.2 erratum) |
| 3 | Spectral-entropy capital / effective rank | K-Laplacian eigenvalue distribution `p_i = λ_i/Σλ` | `npd.rs:169-201`, `parallel.rs:1954-1957` | engineering metric (canonical since 2026-05-05) |
| 4 | U confusion entropy (GapMonitor) | output logit distribution | LM-12, `00_CANONICAL_QUANTITIES.md:420` | engineering (validated in LM-21 loop) |

(#3 and LT-68's `H_spec` are both Shannon entropies of a spectrum, but of **different objects** —
K-Laplacian eigenvalues vs transfer-matrix Bessel weights `I_n/e^K`. No corpus doc connects them;
connecting them honestly would be new work, not archaeology.)

---

## 3. The tie to the free-energy program — the Shannon face, link by link

`LEARNING_THERMODYNAMICS_2026-07-02.md` §1 established: the certified CLR potential
`V = η[−c·log I₀(K) + K²/r]` (`CLR.lean:26`) IS alignment-weighted von Mises free energy + quadratic
cost, since `Z_vM = 2π·I₀` ⇒ `−log I₀ = F_vM + log 2π`. The Shannon face adds the following chain —
each link labeled:

1. **Gibbs entropy of the von Mises state** (the LT-18 object, continuous instance):
   `S_G^{vM}(β) = log Z − β⟨u⟩ = log(2πI₀(β)) − β·R₀(β)` with `u = −cosθ` (LT-18 form at
   `18_entropy_bridge_theorem.md:152-159,224`; vM instance at
   `information_theoretic_bridge_theorem.md:453-459`). **DERIVED** (one integral). The finite-ensemble
   analogue `gibbsEntropy = log Z − β⟨u⟩` is PROVEN (`GibbsEntropy.lean:61`).
2. **Capacity = entropy deficit from uniform**:
   `C_channel(β) = log(2π) − S_G^{vM}(β)` (LT-64 proof line `:94`). Capacity is exactly how far the
   Gibbs state's entropy has fallen below the uniform (K=0) state. **DERIVED, exact.** In free-energy
   variables: `C_channel = β·⟨u⟩_deficit`-free form `= −log I₀ + βR₀ = zpe(β) − β(1−R₀)` — pure
   algebra on `EntropySpectrum.zpe` (`EntropySpectrum.lean:131`). *(This last rewriting is this
   survey's observation — trivial, but it puts capacity literally on two certified nodes.)*
3. **The fluctuation identity is the SAME theorem on both faces**: this session verified
   `Var_vM(cosθ) = χ = 1 − R₀² − R₀/β` **exactly** (diff ≤ 3.3e-16; derivation: `⟨cos²θ⟩ =
   1 − R₀/β` via the I₂ recurrence). Hence LT-18's `dS_G/dβ = −β·Var(u)` (PROVEN finite-ensemble,
   `GibbsEntropy.lean:150`) instantiates on the circle as `dS_G^{vM}/dβ = −β·χ(β)` — whose
   Bessel form is the already-certified `hasDerivAt_R0`/`susceptibility_eq`. **The entropy bridge
   and the susceptibility identity are one identity.** Not stated anywhere in the corpus; the
   nearest miss is LT-60 Thm 3.3 (`χ_frame = Var(tr R)`, SO(3) side, `registry:1166`).
4. **Capacity slope = β × susceptibility**: `dC_channel/dβ = −dS_G^{vM}/dβ = β·χ(β)`. Verified
   numerically (diff < 1e-8 vs central differences at β ∈ {0.5,1,2,5}). **DERIVED here; nowhere in
   the corpus** — and its absence is what let LT-78's wrong `dC_channel/dK = R₀` (`:894`) through.
   With `R0_deriv_pos` (χ>0 for K>0, PROVEN) this gives **capacity strictly increasing in K** —
   LT-66 Law 3's "capacity monotone" observation, now kernel-ridable.
5. **What CLR actually optimizes** (the honest answer to "does the CLR ascend channel capacity?"):
   - The bulk CLR provably descends `V = η[−c·log I₀ + K²/r]` (**PROVEN**, `CLR.lean:36`) —
     i.e. ascends `c·log I₀ − K²/r` = alignment-weighted negative free energy minus cost.
   - Along any trajectory segment with `K̇ > 0`, capacity rises (`dC_channel/dt = Kχ·K̇`, link 4).
     So *learning increases capacity whenever it increases coupling* — DERIVED, conditional, sharp.
   - **Capacity is NOT the objective**: argmax`[η·C_channel − λK²]` requires `χ(K*) = 2/r`,
     while CLR equilibrium is `R₀(K*) = 2K*/r`. Numerically at r=6: K=1.0937 vs K*=2.1725 —
     **different points** (this session). LT-78 Cor 9.2 claiming otherwise is WRONG (§0.2c).
   - The correct capacity↔potential statement is LT-67 Thm 3.2's evaluation identity
     `V(K*)/η = C_channel(K*) − (K*)²/r` — an *accounting* of the equilibrium potential in
     information units, not an optimization claim.
6. **What a "Shannon face" adds to the unified-F program** (`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md`
   context): links 1-4 mean the free-energy story and the information story are one certified
   object viewed twice — `F_vM` up to constants IS `−C_channel` up to the `βR₀` Legendre-type term
   (`C_channel = −βF_vM − log 2π·(β-part) + βR₀`; concretely `C_channel = β⟨cos⟩ − log I₀`
   = β·(energy) − (free-energy), i.e. **capacity = β·(⟨u⟩ − F) = S-deficit** — the standard
   thermodynamic identity `S = β(⟨E⟩−F)` re-read). The Shannon face contributes to the unified F:
   (i) an *interpretation* of the legality/constraint term (LT-174's connectivity = network
   capacity floor) and (ii) a second, information-native Lyapunov *candidate* that is provably NOT
   the one CLR uses (link 5) — a sharp negative that constrains unified-F design: any F whose
   gradient flow is CLR must reduce to `−c·log I₀ + K²/r` per bond, not to `−C_channel + cost`.

---

## 4. The migration shortlist — ranked, Lean-agent-ready

Everything in Tier 1 is algebra/one-derivative on objects already in
`Foundation/Rung0_Substrate/{Bessel,BesselDeriv,BesselFamily,EntropySpectrum,R0Monotone,CLR}.lean` —
the `EntropySpectrum` pattern (define the composite in Bessel form; prove the identity; carry the
physics interpretation as a named note).

### Tier 1 — rides the certified tree NOW (no new analytic machinery)

1. **N-CAPACITY-DEF + capacity-zpe identity** [easy]. Define
   `channelCapacity (β : ℝ) : ℝ := −Real.log (I0 β) + β * R0 β`. Prove
   `channelCapacity β = zpe β − β * (1 − R0 β)` (ring, `EntropySpectrum.zpe`), and
   `channelCapacity 0 = 0` (needs `I1 0 = 0`: integrand `cosθ` integrates to 0 on [0,π] — one
   `intervalIntegral` computation; `I0_zero` exists at `EntropySpectrum.lean:140`). Carried note:
   the *operational* meaning (capacity of the additive vM channel) stays corpus-side (LT-64 Thm 2.1).
2. **N-CAPACITY-DERIV: `dC_channel/dβ = β·χ`** [easy-medium]. Statement:
   `HasDerivAt channelCapacity (β * (1 − R0 β ^ 2 − R0 β / β)) β` for `β ≠ 0`.
   Proof: `hasDerivAt_log_I0` (`Bessel.lean:87`) + `hasDerivAt_R0` (`BesselDeriv.lean:124`) +
   product rule; the `−R₀ + R₀` cancellation is `ring`. Corollary via `R0_deriv_pos`
   (`R0Monotone.lean:187`): `StrictMonoOn channelCapacity (Set.Ici 0)` (mirror the
   `R0_strictMonoOn` proof shape at `R0Monotone.lean:215`). **This kernel-refutes LT-78:894 and
   retires the LT-64 §8 "prove dC_channel/dK" roadmap item.**
3. **N-VM-ENTROPY + the entropy bridge, continuous instance** [easy-medium]. Define
   `vmEntropy β := Real.log (2 * π * I0 β) − β * R0 β`. Prove:
   (a) `channelCapacity β = Real.log (2*π) − vmEntropy β` (ring);
   (b) `HasDerivAt vmEntropy (−(β * χ)) β` (same two nodes as item 2);
   (c) `AntitoneOn vmEntropy (Set.Ici 0)` via `R0_deriv_pos`.
   This is the von Mises instance of `gibbsEntropy_hasDerivAt` (`GibbsEntropy.lean:150`) — the
   node note should state the correspondence `Var_vM(cos) = χ` explicitly (§3.3). *(Optionally
   prove `Var = χ` itself: needs `⟨cos²⟩ = 1 − R₀/β`, i.e. an `I2c`-relation — `R0Monotone.lean:42`
   already defines the second-moment integral `I2c` and `hasDerivAt_I1_second_moment`; the missing
   step is IBP `I2c = I0 − I1/K`, which is EXACTLY `hasDerivAt_I1` re-read (`BesselDeriv.lean:102`).
   So `Var = χ` is: `Var = I2c/I0 − R0² = (I0 − I1/K)/I0 − R0² = 1 − R0/K − R0² = χ`. All nodes
   exist — this is pure quotient algebra.)* **Highest conceptual value per line of proof in this list.**
4. **N-INFO-DECOMP (LT-67 Thm 3.2)** [easy]. Conditional statement:
   `(h : R0 Ks = 2 * Ks / r) : vonMisesPotential η r 1 Ks / η = channelCapacity Ks − Ks^2 / r`.
   Pure `field_simp`/`ring` from the definitions (`CLR.lean:26`) given `h`. This puts the ONLY
   correct corpus capacity↔CLR link on the kernel.
5. **N-RENYI2-CAPACITY (LT-68 Cor 4.2b)** [easy, definition-level]. Define
   `renyi2 K := 2*K − Real.log (I0 (2*K))`; prove
   `renyi2 K = channelCapacity (2*K) + 2*K*(1 − R0 (2*K))` (ring). Honest scope note: the
   *identification* of `renyi2` with `−log Σp_n²` is carried until item 8 (Parseval) lands.

### Tier 2 — ONE new integral lemma unlocks the SO(3)/heat-equation ridge

6. **N-BESSEL-FAMILY-DERIV: `HasDerivAt (In n) ((In (n−1) K + In (n+1) K)/2) K`** [medium].
   Same dominated-convergence scaffold as `hasDerivAt_I0` (`Bessel.lean:39-85`); integrand
   `e^{Kcosθ}·cosθ·cos(nθ)`; product-to-sum lemma already in tree (`BesselFamily.lean:59`).
   Numerically re-verified this session (≤1.4e-10). Unlocks:
7. **N-FRAME-A: the `a_l` ladder** [medium, after 6]. Define
   `a l K := Real.exp K * (In l (2*K) − In (l+1) (2*K))`. Prove:
   (a) `a₀′ = a₁` (LT-67 `:140-146` chain — verified ≤1.5e-8);
   (b) `d/dK log a₀ = R₀^{SO(3)} := a₁/a₀` (needs `a₀ > 0`: from `In` monotonicity in order —
   `I_l > I_{l+1}` for K>0, a genuinely new but elementary integral comparison);
   (c) LT-59 spectral heat equation `a_l′ = a_{l−1} + a_l + a_{l+1}` (algebra from 6 + recurrence);
   (d) LT-58 Cor 3.3 telescoping `e^K I_l(2K) = Σ_{j≥l} a_j` (finite-sum version: trivial;
   tsum version needs a tail-vanishing lemma).
   This makes the SO(3) potential `V_SO3 = η[−log a₀ + K²/r]` and its gradient-flow theorem
   (LT-67 Thm 4.1) exact mirrors of the certified `CLR.lean` node.
8. **N-PARSEVAL-BESSEL: `Σ_{n∈ℤ} I_n(K)² = I₀(2K)`** [medium-hard]. The one genuinely analytic
   gap in the Shannon ridge (licenses LT-68's S₂ as an actual Rényi entropy). Route A: mathlib
   Fourier-Parseval (`fourierBasis` L²(circle)) applied to `θ ↦ e^{Kcosθ}` whose Fourier
   coefficients are I_n. Route B: product of integral representations + angle-addition. Both need
   tsum handling. If it stalls → numeric-cert (verified ≤1e-12 this session).

### Numeric-cert candidates (recompute + interval check, `certs/`, NO Lean obligation)

- **cert/lt64_capacity_asymptote**: `C_channel(β) − (½log(2πβ) − ½)| → 0` table + the
  **erratum record** that Cor 2.2's log(2π) limit is wrong (β ∈ {10..10⁶} table from this session).
- **cert/lt78_capacity_not_objective**: the r=6 separation (argmax 1.0937 vs K* 2.1725) — records
  the LT-78 Cor 9.2 refutation as a negative, per the refuted-never-migrated-as-positive rule.
- **cert/lt68_hspec**: `H_spec(K)` values + asymptote approach (K ∈ {0.01,1,10,100} table).
- **cert/lt67_barriers**: SO(3) escape/fallback barrier tables vs r, barrier-annihilation
  endpoints (Cor 4.4) — rides script 73's PASS but as a CI-wired recompute.
- (already listed in `MIGRATION_STRATEGY.md:56`): LT-60 r_c=1.528, LT-61 interior max, LT-66 K_eff_max.

### Registry/doc fixes to file (not Lean)

- `theorem_registry.yaml:1283` — change "7/7 numerical tests" → "4/7 (artifact
  `out/info_theory_bridge_exploration.json`); core identity exact, Cor 2.2 β→∞ limit WRONG
  (capacity diverges ½log(2πβ)−½), tests 1/5/7 failed".
- `information_theoretic_bridge_theorem.md:106` — erratum: `β→∞: C_channel ~ ½log(2πβ) − ½ → ∞`
  (the log 2π value is where capacity crosses the *naive* "noiseless" bound; the §3.3 Third-Law
  table needs restating in terms of C→1 / m→0, which IS correct, not capacity saturation).
- `coulomb_gas_schwinger_correspondence.md:882-899` (LT-78) — erratum: `dC_channel/dK = K·χ ≠ R₀`;
  Cor 9.2 false as stated; the surviving true statement is LT-67 Thm 3.2's evaluation identity.

---

## 5. Sources read (verification trail)

Registry: `research_registry/theorem_registry.yaml:1087-1420` (LT-57..69), `:3202-3224` (LT-174),
`:1477-1484` (LT-78). Papers: LT-64 `information_theoretic_bridge_theorem.md` (full), LT-65
`compactness_coding_correspondence_theorem.md:1-130`, LT-67 `clr_potential_theory_barriers.md`
(full), LT-68 `entanglement_spectral_entropy_theorem.md` (§§2-4 via targeted reads), LT-174
`shannon_sensitive_clr_theorem.md:40-115` + full grep, LT-21
`canon/v4_2026-02-14/21_coherent_learning_rule.md` (J/score-identity/V lines), LT-18
`18_entropy_bridge_theorem.md` (S_G definition + Thm 4.1), LT-78
`coulomb_gas_schwinger_correspondence.md:860-910`. Engine: `lattice_engine/src/l0_clr.rs`
(header + `:340-430`), `clr.rs:1-50`, `npd.rs:160-215`, `parallel.rs` spectral-entropy accessors.
Lean: headers + full theorem lists of `Bessel.lean`, `BesselDeriv.lean`, `BesselFamily.lean`,
`EntropySpectrum.lean`, `R0Interval.lean`, `R0Monotone.lean`, `CLR.lean`, `GibbsEntropy.lean`.
Artifacts: `out/info_theory_bridge_exploration.json` (4/7, 2026-02-17), scripts 70/71/73/74/169
confirmed present. Numerics: `experiments/shannon_checks.py` (copied in-tree from the session scratchpad) (11 check blocks, output preserved in
session log). NO Lean/lake was run (compiler owned by another agent).
