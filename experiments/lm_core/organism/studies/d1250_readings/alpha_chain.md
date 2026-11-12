# The α derivation, step by step: what each link is, and what my recomputation shows

Researcher report, 2026-11-12. Read-only on all repositories. No organism runs. Every number below was recomputed by the scripts in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_chain/`. All of them use numpy only, run in under a minute, and the outputs sit next to them.

| script | what it does | output |
|---|---|---|
| `chain.py` | Runs the whole published chain in 60-digit Decimal arithmetic (float64 only for cross-checks). Compares the result with five experimental values of 1/α, computes sensitivities and alternatives, and rebuilds the historical versions. | `chain_output.txt` |
| `gaussian_variance.py` | Checks the "base = π/z" step: nearest-neighbour Gaussian variance on the diamond (L=4, 6) and square (L=32) lattices, computed by exact covariance, direct sampling and equipartition. | `gaussian_variance_output.txt` |
| `square_green_fft.py` | Square-lattice Green's function on a 2048² torus. Gives the per-e-fold variance in the same normalisation. | `square_green_fft_output.txt` |
| `versions_extra.py` | Evaluates side versions (LT-106 screening, "Formula B", VP from Q_lat). | `versions_extra_output.txt` |
| `bethe_check.py` | Tree-lattice ordering point for z=4, and a high-temperature estimate of the true diamond-lattice nn correlation at K=2/π. | `bethe_check_output.txt` |

Evidence labels: **PROVED** (where, by what), **MEASURED** (data file present and traced), **REPRODUCED** (my script), **DERIVED** (informal mathematics, mine or the corpus's), **ASSERTED**, **WRONG** (with the reason), **NOT FOUND**. Paths are relative to `.../wayfaring/06_intelligence/coherence_lattice/` (written `CL/`) unless absolute.

---

## 0. Bottom line

1. **The published arithmetic is correct to every digit, and I reproduced it.** The self-consistent formula gives 1/α_BKT = 137.0320512366 (REPRODUCED). The full master equation gives 1/α = 137.0359989935 (REPRODUCED; the paper states 137.035998994). R₀(2/π) = 0.30320246166973700717. The Foundation kernel PROVES R₀(2/π) ∈ (0.3031, 0.3033) and 1/R₀(2/π)⁴ ∈ (118.1, 118.6) (`/Users/parzival/workspace/foundation-lean-integrate2/Foundation/Rung0_Substrate/R0Interval.lean:321-351`).

2. **The ppb claim rests on reading the experimental uncertainty 1,000 times too large.** The paper says the 1.5 ppb residual sits "within CODATA ±80 ppb" (`paper.tex:639, 1454`; `da1_kbulk_bkt_theorem.md:3, 732`). The measurement it cites is 137.035999206(11), whose uncertainty is 0.000000011. That is 81 parts per *trillion*, and the paper's own bibliography title says so (`references.bib:164`). Against that value the residual is −1.55 ppb = **−19σ**. Against the other modern values it is −4.3σ (CODATA-2018), −8.7σ (CODATA-2022), −11.5σ (α from the 2023 electron g−2) and −1.9σ (Cs 2018). **WRONG** as stated; REPRODUCED. I found no audit in the corpus that catches this.

3. **The step that turns 118.3 into 137 contains a factor-2 error.** That step is base = K_BKT/K_cross = π/z, labelled PROVEN (`paper.tex:718-722, 1097`; NUMEROLOGY_AUDIT scored it 10/10). The "proof" divides the nearest-neighbour Gaussian variance, written as 1/(zK), by the per-e-fold variance 1/(πK). For the XY weight e^{K cos Δθ} that the formula uses, the nn variance is 2/(zK), not 1/(zK). The corpus value is the variance at coupling 2K, which is the code's R₀_c convention. Done consistently, the ratio is 2π/z = π/2, and the formula then gives 1/α ≈ 90. **WRONG**; REPRODUCED three independent ways. The value π/4 actually comes from a single-seed measurement, K_cross ≈ 0.806 at L=8, which was matched to 8/π² (0.56% away).

4. **Every precision-carrying step after the 118 skeleton was chosen after computing what the target required.** The journals record each choice:
   - R₀⁴ was picked from 6 candidate definitions.
   - The exponent 1/√e was picked from a menu, later from 15 candidates.
   - α/2π was added because the needed exponent shift, 0.00128, was "≈" α/2π = 0.00116.
   - VP running was introduced after other corrections "go WRONG direction".
   - c = z−1 was named after c_exact = 2.989 had been computed from CODATA.
   - The dumbbell weight R₀²/12 was named after the needed weight 0.0077 had been computed from CODATA.

   ASSERTED-as-derived in the papers; documented as FITTED or CHOSEN in the corpus's own journals (references in §2).

5. **Standard QED left out of the VP step is 30–170 times the claimed residual.** Two-loop vacuum polarization at the matching scale shifts 1/α by about +3.6×10⁻⁵, which is +259 ppb (my estimate, Källén–Sabry leading term). The corpus's own cruder estimate is +50 ppb, and a journal dismissed it as "below our CODATA precision target" because of the ×1000 misreading. Adding the two-loop term moves the paper's result to +258 ppb from Rb, and the c that would be "needed" falls from 2.989 to 2.45. DERIVED/REPRODUCED.

6. **What does hold.** The closed-form expression R₀(2/π)⁴·(π/4)^{1/√e+α/2π} equals 1/137.0320512, which is 28.8 ppm from experiment. That is a real numerical near-coincidence. But it is the endpoint of a sequence of selections, not of a derivation. The parts that are derived (Bessel ratio, star-graph factorisation, η = 1/4 at the Nelson–Kosterlitz jump) are textbook. They connect to α only through identifications that are assumed.

**Count:** the final number has **13 independent inputs that are not derived** (§6). The 29 ppm intermediate result alone has **6**. The corpus says "zero fitted parameters". At least 7 of the 13 were fixed with the target known.

---

## 1. The formula as finally published

Master equation (`paper.tex:994-1003`; `da1_kbulk_bkt_theorem.md:712-718`):

$$\frac1\alpha=\frac1{\alpha_{\rm BKT}}+\frac{1}{3\pi}\int_0^1 6u(1-u)\ln\!\Big(1+\tfrac{Q_{\rm lat}^2}{m_e^2}e^{-2l}u(1-u)\Big)du,$$
$$\alpha_{\rm BKT}=R_0(\tfrac2\pi)^4\Big(\tfrac\pi4\Big)^{e^{-1/2}+\alpha_{\rm BKT}/2\pi},\qquad R_0(K)=\frac{I_1(K)}{I_0(K)},$$
$$l=1-cV,\;V=R_0^4,\;c=c_1+\frac{R_0^2}{z(z-1)}\big(c_{\rm dumb}-c_1\big),\;c_1=\frac{1-(1-V)^{z-1}}V,\;c_{\rm dumb}=\frac{1-p^{z-1}}V,\;p=\frac{(1-V)(z-2)}{z-2+V},$$
with z = 4 and Q_lat/m_e = 2/√3. The paper then maps α to g through the QED series.

---

## 2. The chain, numbered

Columns: where it is stated; what kind of step it is in the corpus's own history (**derived** from earlier steps, **imported** from standard physics, **chosen**, or **fitted**); the value entering; my recomputation and evidence label.

| # | step | where stated | kind | value entering | my recomputation / label |
|---|---|---|---|---|---|
| 0 | Phases on a lattice graph, couplings evolve by the CLR; the CLR settles into frozen phase-locked modes (PLM lemma) | `paper.tex:60-65, 162-192, 724-738` | assumed framework | none directly | Not numeric. The PLM lemma (a strictly convex 1-D potential per bond at frozen phases) is a correct short argument: DERIVED. |
| 1 | Lattice = diamond, d = 3, z = 4 | `paper.tex:280-314, 586` | **chosen** (five filters, one of them, d ≥ 3, added 2026-04-03) | z = 4 | z enters as the power of R₀, in base π/z, and in c (z−1, z−2, z(z−1)). z=5 gives 1/α = 517.4 (REPRODUCED). The paper itself calls z "selected" (`paper.tex:49`). In Lean, `diamond_z_ge_four` and `bravais_bound_tight` are proved, but the z<6 corridor premise is undischarged (`foundation/program/claims/PHY-ALPHA-CHAIN.json`). |
| 2 | K = K_BKT = 2/π | `paper.tex:589, 740-771` | **imported** (Nelson–Kosterlitz universal jump of the *renormalised* 2D stiffness), used as a *bare* coupling on a 3D lattice | 0.636619772367581343 | IMPORTED. Lean marks it the program's single `assumed` node (`Foundation/Rung1_EM_2D/Critical.lean:1-38`). The bare-vs-renormalised identification is the named hypothesis [H-STIFF] (`paper.tex:773`). The corpus's own MC finds the real diamond XY lattice at K = 2/π in the **disordered** phase (\|m\| → 0) with ⟨cos Δθ⟩ = 0.322 (MEASURED: `journal/theory/2026-03-12-plaquette-correction-mc.md:27-45`, `papers/publication/coherence_lattice_alpha/data/plaquette_correction_alpha_results.json`). Even the z=4 tree (Bethe) ordering point is K_c = 0.7075 (R₀ = 1/3) > 2/π (REPRODUCED, `bethe_check.py`). |
| 3 | R₀(K) = I₁(K)/I₀(K) is the single-bond coherence | `paper.tex:591, 1263-1275` | **imported** maths (von Mises mean). It is exact on a tree, not on the lattice. | R₀ = 0.30320246166973700717 | REPRODUCED (series to 60 digits; float check). PROVED as an interval in Lean (`R0Interval.lean:321`). On the actual diamond lattice at this K the nn correlation is 0.3222 (MEASURED, as in row 2). My high-temperature estimate t + 6t⁵ = 0.3186 is consistent with that (REPRODUCED). |
| 4 | α_bare = V = R₀^z (star-graph vertex amplitude) | `paper.tex:592, 863-866, 1277-1290` | factorisation **derived** for a star graph; identifying it with α is **chosen**: on 2026-02-23 it was picked from 6 candidates as the one nearest 1/137 (`journal/theory/2026-02-23-lt106-effective-coupling-constant.md:13-22`) | V = 0.00845144348873195820, 1/V = 118.3229825 | REPRODUCED. PROVED in Lean as 1/V ∈ (118.1, 118.6). The corpus MC gives V_MC = 0.01606 ≈ 1.90 V on the real lattice (MEASURED, json above). The paper's figure caption says the MC "confirm[s] the star-graph vertex V = R₀⁴ to high precision" (`paper.tex:1076-1080`), but its own panel (b) shows 0.0157–0.0164 against 0.00845. **WRONG** caption. |
| 5 | base = K_BKT/K_cross = π/z = π/4 | origin: K_cross ≈ 0.806 measured (r_clr sweep, L = 8, seed 42), identified with 8/π² (`alpha_137_derivation_master.md:59-74, 366-371`). Later "proof": variance ratio (1/(zK))/(1/(πK)) (`da1_kbulk_bkt_theorem.md:155-165`; `paper.tex:718-722`) | **chosen** (closed form fitted to one measurement). The "proof" is **WRONG**. | 0.785398163397448 | The variance ratio uses ⟨Δθ²⟩_nn = G_diff/K = 1/(zK). For the Gaussian expansion of e^{KΣcos}, ⟨(θ₀−θ₁)²⟩ = (G₀₀+G₁₁−2G₀₁)/K = 2/(zK). REPRODUCED: diamond L=6 gives 0.78358 by covariance, 0.78390±0.00027 by sampling and 0.78358 by equipartition, against 2/(zK) = 0.78540. The corpus's 1/(zK) = 0.39270 is the variance at coupling 2K. In the same normalisation, the per-e-fold variance on the square lattice is 0.4998 ≈ 1/(πK) (REPRODUCED, FFT). The ratio is therefore π/2 = 2π/z, not π/z. With base = π/2 the formula gives 1/α = 89.98; with base = K_BKT/0.806 (the raw measurement), 136.566 (−3,429 ppm). A journal shows the base was first "IDENTIFIED (need independent derivation)" (`journal/theory/2026-03-07-exponent-derivation-dw-intensity.md:179`), then promoted to PROVEN the same day (`2026-03-07-kbulk-follows-from-base.md:26-37`). `diamond_greens_function.py:136` even computes R_eff = 2·G_diff but uses G_diff/K for the variance (lines 12, 183). |
| 6 | η = 1/(2πK) = 1/4, σ² = 2η = 1/(πK) = 1/2 | `paper.tex:595, 1307-1352` | **imported** (spin-wave value at the NK jump) plus arithmetic | σ² = 0.5 | DERIVED (arithmetic). "σ² = ⟨Δθ²⟩_nn/base" is a tautology, because base is *defined* as ⟨Δθ²⟩_nn/⟨Δθ²⟩_RG. So σ² = 1/(πK) whatever value ⟨Δθ²⟩_nn has. On the real lattice the corpus MC measures ⟨Δθ²⟩ = 2.05 per bond (MEASURED). |
| 7 | n = e^{−σ²} = 1/√e (intensity Debye–Waller at one e-fold, evaluated at the attractor) | `paper.tex:596, 868-873, 896-906` | **chosen**. On 2026-03-01 it was picked from {0.5, 1/√e, 2/π, 1/φ} by error against 137 (`alpha_137_derivation_master.md:89-100`), later from 15 f(η) (`da1:518`; journal 03-07 §6). The rationale came afterwards. The one-e-fold scale l = 1 is a convention the corpus could not derive (`papers/publication/coherence_lattice_alpha/CLR_SHARP_SCALE_FRONTIER.md:45-53, 61-78`). Endpoint vs trajectory integral is also a choice (137 vs 143). | 0.60653065971263342 | REPRODUCED. The exponent needed to hit Rb with the Schwinger term kept is 0.60664996, so 1/√e is 196.7 ppm short (REPRODUCED; corpus: 197 ppm). Sensitivity: 1 ppm in n moves 1/α by 146 ppb. Alternatives (full chain): e^{−η} → 142.857, 1−2η → 133.556, trajectory integral → 143.138, 2/π → 138.035, 2R₀ → 137.0318 (REPRODUCED). |
| 8 | Add the Schwinger term to the exponent: n_eff = 1/√e + α/(2π) | `paper.tex:888, 1100`; `alpha_minimal_derivation.md:113-121` | **fitted**. "Δn = n_exact − 1/√e ≈ 0.00128 ≈ α/(2π)" (`journal/theory/2026-03-01-alpha-137-self-consistent-derivation.md:71-77`) | α/2π = 0.0011614 | REPRODUCED. Needed Δn = 0.00128071; α/2π = 0.00116141, a 10% match. Moves 1/α from 136.99361 to 137.03205 (+281 ppm). Where it sits is a modelling choice (rigor note, `ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:25`). |
| 9 | Self-consistent solve | `paper.tex:891-894, 1371-1383` | **derived** (contraction, factor about 3×10⁻⁴) | n/a | 1/α_BKT = 137.032051236566604 (REPRODUCED). Exponent at the fixed point: 0.607692103. |
| 10 | α_BKT is α "at an intermediate scale", to be run down with QED VP | `paper.tex:915-917`; `journal/theory/2026-03-12-vacuum-polarization-alpha-gap.md:10-17` | **chosen** after the 29 ppm residual, once the tried corrections "go WRONG direction" | n/a | ASSERTED. VP running all the way from Q_lat overshoots by 6.3× (1/α = 137.05696, REPRODUCED), which is why a matching scale had to be chosen. The framework's electron is a vortex, yet the VP used is the Dirac-electron loop; the corpus's vortex-VP route reached only percent level (`VORTEX_VP_SCOPING.md`). |
| 11 | Q_lat = (2/√3) m_e, from lattice spacing h = (√3/2)λ_C via m_e = ħc√(j(j+1))/h at j = 1/2 | `paper.tex:919-924, 1126-1137` | **chosen** identification (it calibrates the lattice to the electron) | 1.154700538379252 | REPRODUCED. A 0.1% change in Q_lat moves 1/α by +56 ppb, which equals Δc = 0.117 (REPRODUCED; matches the corpus's "11× the dumbbell", `LCE_FRONTIER2_DERIVATION_NOTE.md:68`). With h = λ_C (Q_lat = m_e), 1/α = 137.03503 (−7.1 ppm). |
| 12 | Q_match = Q_lat e^{−l}, l = 1 − cV | `paper.tex:926-932` | **chosen** form. On 2026-03-13 l_exact = 0.9756 was computed from CODATA first, and the journal said "δl/(α/2π) ≈ −21 does not correspond to any obvious structural constant" (`journal/theory/2026-03-13-two-loop-vp-1ppm-limit.md:47-56`). | l = 0.974765463296 | REPRODUCED. l required by CODATA-2018 (one loop) = 0.974754, i.e. (1−l)/V = 2.9872. |
| 13 | c₁ = (1−(1−V)³)/V = 3 − 3V + V² (single-vertex "binomial LCE") | `paper.tex:934-952` | **chosen** model ("walker" blocking picture). It followed the identification c_exact = 2.989 ≈ z−1 = 3 (`journal/theory/2026-03-13-crossover-scale-discovery.md:44-50`; `alpha_crossover_scale.py:165-195` computes c_exact from CODATA, then tests candidate forms). | 2.974717096431 | REPRODUCED. Not a linked-cluster expansion in the technical sense: the corpus itself shows the free-energy cumulant of these clusters is trivial on a girth-6 lattice (`LCE_FRONTIER2_DERIVATION_NOTE.md:80-84`). |
| 14 | Dumbbell transparency p = (1−V)(z−2)/(z−2+V); c_dumb = (1−p^{z−1})/V | `paper.tex:954-959, 1354-1369` | **derived** inside the chosen walker model (absorbing Markov chain); the exponent z−1 is **chosen** | p = 0.987376179520, c_dumb = 4.4247341538 | REPRODUCED. The full dumbbell (weight 1) gives +694 ppb (REPRODUCED). With exponent k = 1 or 2 instead of 3: −4.2 / −2.4 ppb vs CODATA-2018. |
| 15 | Embedding weight w = R₀²/(z(z−1)) = R₀²/12 | `paper.tex:961-968` (with its own "Open derivation" note, 969-982) | **fitted**. "Only k_eff/3 = 0.0077 of exits need dressing → ratio ≈ R₀²/12" (`journal/theory/2026-03-13-two-vertex-lce-gap-closure.md:72-78`) | w = 0.007660977730 | REPRODUCED. Nearby small-integer weights land in the same band: /9 → +0.22 ppb vs Rb (closer than the paper's −1.55); /8 → +1.10; /16 → −2.88; R₀⁴/12 → −6.37; R₀/12 → +10.6 (REPRODUCED). The paper's claim that alternatives are "5–2500× off" (`paper.tex:978`) does not cover these, as the corpus's 2026-05-29 note also found. |
| 16 | c = c₁ + w(c_dumb − c₁) | `paper.tex:1028-1031` | assembly | c = 2.985825644816 | REPRODUCED (δc = 0.0111085). |
| 17 | One-loop electron VP: Δ(1/α) = F(t)/(3π), t = (Q_match/m_e)² | `paper.tex:984-990` | **imported** (Uehling; the formula is correct). Truncating at one loop and at the electron is **chosen**. | t = 0.1897877656, F = 0.037206732313, Δ = 0.003947756909 | REPRODUCED (closed form checked against 200-point Gauss–Legendre to 15 digits). Omitted standard terms: two-loop ≈ +3.55×10⁻⁵ (+259 ppb; DERIVED from the Källén–Sabry low-q² coefficient 41/162, quoted from memory and cross-checked against the 82/81 two-loop Lamb-shift coefficient); the corpus's own estimate is +6.9×10⁻⁶ (+50 ppb, `alpha_crossover_scale.py:91, 198-202`); muon loop +9.4×10⁻⁸ (+0.7 ppb). |
| 18 | 1/α = 1/α_BKT + Δ | `paper.tex:1153` | assembly | n/a | **137.0359989935** (REPRODUCED; paper: 137.035998994). |
| 19 | g = 2(1 + a_e(α)), QED series C₁..C₅ | `paper.tex:602`; `alpha_crossover_scale.py:279-296` | **imported** | n/a | Not independent evidence: δa_e/a_e ≈ δα/α. The corpus series leaves out the mass-dependent, hadronic and weak terms (about 4.4×10⁻¹², quoted from memory). REPRODUCED consequence: even CODATA-2018 α run through the corpus series misses the measured a_e by −3.7×10⁻¹² (−28 sd). The "11.4 matching digits in g" is therefore not a meaningful test. |

---

## 3. The recomputation: residuals, sensitivities, and where the precision comes from

### 3.1 Residuals against the experimental values (REPRODUCED, `chain_output.txt`)

Residual = (prediction − reference)/reference. σ = the reference's quoted standard uncertainty. The reference values are quoted from memory of the published numbers; the Rb value and its "81 parts per trillion" match the corpus's own bibliography.

| version | 1/α | vs CODATA-2018 (137.035999084(21)) | vs CODATA-2022 (…177(21)) | vs Rb Morel 2020 (…206(11)) | vs Cs Parker 2018 (…046(27)) | vs a_e Fan 2023 (…166(15)) |
|---|---|---|---|---|---|---|
| R₀⁴ only | 118.3229825 | −136,555 ppm | same | same | same | same |
| × (π/4)^{1/√e} | 136.9936104 | −309.3 ppm | −309.3 | −309.3 | −309.3 | −309.3 |
| + α/2π in exponent | 137.0320512 | −28.8 ppm | −28.8 | −28.8 | −28.8 | −28.8 |
| + VP from Q_lat/e | 137.0358083 | −1.39 ppm | −1.39 | −1.39 | −1.39 | −1.39 |
| + VP, c = 3 | 137.0359999208 | +6.11 ppb (+40σ) | +5.43 (+35σ) | +5.22 (+65σ) | +6.38 (+32σ) | +5.51 (+50σ) |
| + VP, c = c₁ | 137.0359982668 | −5.96 ppb (−39σ) | −6.64 (−43σ) | −6.85 (−85σ) | −5.69 (−29σ) | −6.56 (−60σ) |
| + VP, paper's c | **137.0359989935** | **−0.66 ppb (−4.3σ)** | **−1.34 (−8.7σ)** | **−1.55 (−19σ)** | **−0.38 (−1.9σ)** | **−1.26 (−11.5σ)** |

Two consequences.

- **"Within CODATA ±80 ppb" is WRONG** (`paper.tex:639, 1157, 1454`; `da1:3, 274, 732`; `journal/theory/2026-03-13-two-vertex-lce-gap-closure.md:6, 48, 70`). The paper writes the Rb value as "137.035 999 206 ± 0.000 011". The 11 belongs to the last two digits, so the uncertainty is 0.000 000 011 (81 ppt = 0.081 ppb). The same misreading appears in `alpha_complete_derivation.md` and `alpha_137_derivation_master.md`. As a prediction, the final number is excluded by every modern determination except Cs. It is also on the far side of the known Rb–Cs tension (1.2 ppb).
- **The paper's convergence table (`paper.tex:635-639, 1450-1454`) mixes sign conventions and references.** The c = 3 row says −6.7 ppb. That is the value against the *rounded* 137.035999 (the `two_vertex_lce.py:49` constant) in the scripts' "reference minus prediction" convention (`alpha_crossover_scale.py:390`; `two_vertex_lce.py:407`). In the paper's convention against Rb it is **+5.2 ppb**. So the "plaquette" layer c₁ did not improve agreement: it flipped the sign at about the same size (+5.2 → −6.9 ppb vs Rb; +6.1 → −6.0 vs CODATA-2018). The text's "the residual … shrinks monotonically" (`paper.tex:974`) is WRONG even on the paper's own numbers (6.7 → 6.9).

### 3.2 Sensitivity of the final 1/α (REPRODUCED)

| input | d ln(1/α)/d ln(x) | what that means |
|---|---|---|
| K (2/π) | −3.55 | 1% in K moves 1/α by −3.5%. The 1.5 ppb would need K known to 4×10⁻¹⁰. |
| base (π/4) | −0.61 | 1 ppm in base gives 0.61 ppm. |
| n (1/√e) | +0.146 | 1 ppm in n gives 146 ppb. |
| Q_lat | +5.6×10⁻⁵ | 0.1% gives +56 ppb. |
| c | d(1/α)/dc = 6.54×10⁻⁵ | 1 ppb needs Δc = 0.0021. The paper's whole two-vertex layer is Δc = 0.0111 (5.3 ppb). |
| z (integer) | z=4 → 137.04, z=5 → 517.4 | The formula is rigid in z. Only z = 4 lands near 137. |

Required c per reference, at one loop: 2.98721 (CODATA-2018), 2.98863 (2022), 2.98907 (Rb), 2.98663 (Cs), 2.98846 (a_e). The two-vertex δc covers 78–93% of the gap from c₁, depending on which experiment is chosen. With two-loop VP included, the required c drops to about 2.447, so c₁ and the dumbbell are then far off. That is the corpus's own "scheme dependence" point, quantified.

### 3.3 Where the agreement actually comes from

On a log scale, V = R₀⁴ carries 97% of ln(1/α). That is the corpus's "97/3" (`paper.tex:268-274`), REPRODUCED: ln 118.32 / ln 137.036 = 0.970. On the linear scale people quote, though, the step from 118.3 to 137.03 is a 16% move. It is produced entirely by base^n, and that is the step whose "proof" has the factor-2 error (row 5) and whose exponent was picked from a menu (row 7). Taken over the whole history, the precision ladder is 13.7% → 309 ppm → 28.8 ppm → 1.39 ppm → 5–6 ppb → 1.5 ppb. Each rung was added after computing the value the target required (rows 4, 7, 8, 10, 12, 13, 15).

---

## 4. What is new here and what the corpus already knew

**Already recorded in the corpus.** I re-verified these numerically and credit them.

- K_BKT is imported and z selected: abstract caveat added 2026-06-20 (`paper.tex:49`); Lean `Critical.lean`.
- The bare-vs-renormalised stiffness hypothesis [H-STIFF] (`paper.tex:773`; `foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`).
- The one-e-fold scale l = 1 cannot be derived: exhaustive no-go, 2026-05-29 (`CLR_SHARP_SCALE_FRONTIER.md:45-78`).
- The dumbbell exponent, normalisation and coefficient are modelled; nearby alternatives straddle the target; c depends on the scheme; CODATA-version dependence (`LCE_FRONTIER2_DERIVATION_NOTE.md:30-55, 65-76`).
- R_match is inconsistent: 1.80a vs 1.16a. I REPRODUCED both from the paper's own relations: n·ln(4/π)/η = 0.587 → 1.80a, and α = V(a/R) → R/a = 1.158.
- The R₀ = 0.2975 erratum elsewhere.
- EXP-LT-218: r was selected by the target 16/π², and K_bulk ≈ 16/π² is a geometric consequence of the chosen r (`journal/theory/2026-09-03-exp-lt-218-kbulk-fss-noconverge.md:14-17, 31`).

**Not found anywhere in the corpus (new in this report):**

1. The experimental uncertainty is misread by ×1000, so the ppb result is 4–19σ from modern values (§3.1). NOT FOUND in any audit; the misreading is repeated in at least 6 files.
2. The factor-2 error in the "PROVEN" base = π/z (row 5). NUMEROLOGY_AUDIT.md:59-65 scored this step 10/10, and the rigor handoff lists it as "PROVEN/EXACT" (`ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:23`).
3. The progressive-convergence table's sign/reference mix-up (§3.1).
4. The MC figure caption contradicts the MC data (row 4). The journal itself called the result an "INFORMATIVE NEGATIVE" (`2026-03-12-plaquette-correction-mc.md:5`), and the paper caption says the opposite.
5. Two-loop VP at the matching scale is about 260 ppb, not 50 ppb. Either way it exceeds the claimed residual by 30–170×. The journal's dismissal ("below our CODATA precision target", `2026-03-13-two-vertex-lce-gap-closure.md:68`) only works under the ×1000 misreading.
6. The g-factor step adds no independent test, and the corpus's QED series misses measured a_e by 28 sd even with CODATA α (row 19).

---

## 5. Versions of the derivation over time

Dates come from file headers and journals; git commits are coarse (`986aad3c5` 2026-03-13; paper.tex commits `48a537b05` 2026-03-14 → `c2a1dc51c` 2026-04-16 → `66ad35b50` 2026-06-20 → `3db25eb25` 2026-07-05). Residuals are REPRODUCED against CODATA-2018 unless marked.

| ver | date | formula | 1/α (mine) | residual | how it was reached | where |
|---|---|---|---|---|---|---|
| V0 | ≤ 2026-02-14 | α not determined | n/a | n/a | n/a | `papers/current/lattice_theory/canon/v4_2026-02-14/28_frame_quantization_theorem.md:495` |
| V1 | 2026-02-23 | α = R₀(2/π)⁴ | 118.323 | −13.7% | chosen from 6 candidates; also K_match = 0.6115 = 0.9605·K_BKT (REPRODUCED) | LT-106 journal `:13-34` |
| V1b | 2026-02-23 | α = R₀(K_eff)⁴, K_eff⁻¹ = π/2 + Aα | A = π²−1: 137.0547; A = 8.860: 137.0360 | +137 ppm / ≈0 | A **fitted** (8.860), then named π²−1 | LT-106 journal `:66-81` |
| V2 | 2026-03-01 | R₀⁴(π/4)^{1/√e}, with π/4 from measured K_cross ≈ 0.806 → 8/π² | 136.99361 | −309 ppm | exponent picked from a 4-item menu | `alpha_137_derivation_master.md:89-106` |
| V2b | 2026-03-01 | "Formula B": α = R₀^{z+1/(2z)−α/2π} | 137.1675 | +959 ppm | alternative, abandoned | `alpha_first_principles_summary.md:84-93` |
| V3 | 2026-03-01 | R₀⁴(π/4)^{1/√e+α/2π} | 137.0320512 | −28.8 ppm | α/2π fitted to Δn | journal 03-01 `:64-87` |
| V3′ | 2026-03-07/08 | same number, rewritten R₀^z(π/z)^{e^{−2η}+α/2π}; base and n "proven/derived"; K_bulk = zK_BKT² "follows" | 137.0320512 | −28.8 ppm | post-hoc rationale (factor-2 error in base) | `da1_kbulk_bkt_theorem.md` v3.x §3-§11; journals 03-07 |
| V4a | 2026-03-12 | + one-loop VP from Q_lat | 137.05696 | +153 ppm | overshoot ×6.3, rejected | VP journal `:21-31` |
| V4b | 2026-03-13 | + VP from Q_lat/e (l = 1) | 137.0358083 | −1.39 ppm | "one e-fold" | `2026-03-13-vp-efold-matching-breakthrough.md` |
| V4b′ | 2026-03-13 | + β-ratio two-loop, self-consistent | 137.035814 (corpus) | −1.35 ppm | n/a | `2026-03-13-two-loop-vp-1ppm-limit.md:68-75` |
| V4c | 2026-03-13 | l = 1 − 3R₀⁴ | 137.0359999208 | +6.1 ppb | c_exact computed first, then named z−1 | crossover journal `:44-50` |
| V4d | 2026-03-13 | c = c₁ (binomial) | 137.0359982668 | −6.0 ppb | n/a | `double_plaquette_lce.py`; `da1 §15` |
| V4e | 2026-03-13 | c = c₁ + (R₀²/12)(c_dumb − c₁) | 137.0359989935 | −0.66 ppb (−1.55 vs Rb) | weight solved from CODATA, then named | two-vertex journal `:72-78` |
| P1 | 2026-03-14 | paper headline "1/α = 137.035 999 (1.5 ppb), zero free parameters" | same | n/a | n/a | `git show 48a537b05` abstract |
| P2 | 2026-04-16 | headline becomes 1/α_BKT = 137.032 "29 ppm, no fitted parameters"; living-vs-static (137 vs 143) added; 1.5 ppb "plausibility" | same | n/a | n/a | `c2a1dc51c` abstract; `paper.tex:982` |
| P3 | 2026-06-20 / 07-05 | caveats: 2/π imported, z selected; [H-STIFF] named | same | n/a | n/a | `paper.tex:49, 773` |
| R | 2026-05-29 | tiered verdict: 29 ppm "scheme-free"; l = 1 a convention; 1.5 ppb "within-scheme model"; hexagon R₀⁶ proposed to replace the dumbbell | (no new number) | n/a | n/a | `ALPHA_RIGOR_INVESTIGATION_HANDOFF.md`; `LCE_FRONTIER2…`; `VORTEX_VP_SCOPING.md` |
| L | 2026-10-14 | Lean: R₀(2/π) ∈ (0.3031, 0.3033), 1/R₀⁴ ∈ (118.1, 118.6) PROVED; K_BKT `assumed`; everything else outside Lean | n/a | n/a | n/a | `R0Interval.lean:321-351`; `Critical.lean` |

The *formula* for α_BKT has not changed since 2026-03-01. Everything after that is either re-justification (V3′) or the VP/matching construction (V4b–V4e). The *claims* moved the other way over time: from "1.5 ppb, zero parameters" (March) to "29 ppm, two structural inputs" (June–July).

---

## 6. Inputs that are not derived: count, list, and what deriving each would take

**13 independent non-derived inputs in the final 1/α.** The first 6 suffice for the 29 ppm α_BKT. Items marked † (7 of them: 3, 5, 6, 7, 9, 10, 12) were set with the target known, per the corpus's own records.

| # | input | kind | what it would take to derive it |
|---|---|---|---|
| 1 | z = 4 (diamond) | selected | A selection theorem that does not encode the filters needed downstream. Lean: discharge the z<6 corridor premise (`PHY-ALPHA-CHAIN.json`). |
| 2 | K = 2/π used as the bare bond coupling | imported | Prove [H-STIFF]: at the CLR fixed point on the 3D lattice, the bare frozen coupling equals the renormalised stiffness at which a vortex line is marginal. This has to be reconciled with the corpus's own MC, which finds the diamond XY lattice disordered at that K with ⟨cos⟩ = 0.322. |
| 3† | α is identified with the star-graph amplitude R₀(K)^z, R₀ = I₁/I₀ (tree value) | chosen (6 candidates) | Compute the charge–charge interaction of the framework's vortex excitation (for example via the Coulomb-gas dual) and show its dimensionless strength equals R₀^z. In the standard 2D Coulomb gas the coupling scales like πK, not R₀⁴. |
| 4 | base = π/4 = K_BKT/K_cross | measured value (0.806, one seed, L=8) matched to the closed form 8/π²; the records do not show whether the target was in view at that moment; stated proof WRONG | Derive K_cross (the da₁ sign change) analytically, in one consistent coupling convention. The variance-ratio route gives 2π/z instead. |
| 5† | n = e^{−σ²} (one e-fold, intensity level, evaluated at the endpoint) | chosen from a menu | An RG calculation that fixes the matching scale. The corpus's own no-go says the current theory does not contain one (`CLR_SHARP_SCALE_FRONTIER.md:76-78`). |
| 6† | + α/(2π) inside the exponent | fitted (10% match to the needed Δn) | A lattice vertex-correction calculation that puts the one-loop QED vertex into the power-law exponent. |
| 7† | α_BKT is a scale-dependent coupling, to be run by QED VP from a matching point | chosen after the residual | A matching computation of lattice (vortex) polarisation against QED, or the continuous lattice-VP run the corpus scoped (`VORTEX_VP_SCOPING.md`, percent-level ceiling). |
| 8 | Q_lat = (2/√3)m_e (h = √3/2 λ_C via the j = 1/2 Casimir mass formula) | chosen | Derive the lattice spacing from the dynamics rather than calibrate it to the electron. A 0.1% change here is worth 56 ppb. |
| 9† | Q_match = Q_lat e^{−l}, l = 1 − cV | chosen form | The same as 7: a derived matching condition. |
| 10† | c₁ = (1−(1−V)^{z−1})/V (walker blocking model) | chosen | Define c as a lattice observable and compute it from the character expansion. The corpus showed tree-level cumulants are trivial, so the model is not an LCE term as it stands. |
| 11 | Dumbbell rules (exponent z−1, survival 1−V, uniform onward choice) | chosen | The same as 10 (the connected-cumulant computation proposed at `LCE_FRONTIER2_DERIVATION_NOTE.md:59-61`). |
| 12† | Weight w = R₀²/(z(z−1)) | fitted | The same as 10. The corpus itself now says the genuine leading loop is the hexagon (R₀⁶), not the dumbbell. |
| 13 | Truncation of VP at one loop, electron only | chosen | Include two-loop (+260 ppb) and muon (+0.7 ppb). Then re-fit nothing, and report the residual. |

Not counted: the Bessel ratio's mathematical value (PROVED), the star-graph factorisation (exact for a star graph), η = 1/4 given K = 2/π (arithmetic), the Uehling formula (correct standard QED), and the QED series for g (imported, and outside α). The "zero fitted parameters" claim is WRONG for the final number (items 6, 12 are continuous fits; 3, 5 are menu selections against the target). For α_BKT it is wrong as well (6 is a fit).

---

## 7. Was it "very close"?

Numerically, yes, at the 29 ppm level: R₀(2/π)⁴(π/4)^{1/√e+α/2π} is a striking closed form. Conditional on V and π/4, the needed exponent sits 197 ppm from 1/√e. A rough look-elsewhere estimate (mine, DERIVED): a 15-item menu of "natural" constants spread over [0.4, 0.8] has about a 1% chance of putting one that close. On top of that, α/2π was a separate fitted step, and π/4 replaced a measurement that was 0.56% away.

As a derivation, no. The 118 → 137 step rests on:

- a base whose stated proof has a factor-2 error, and whose real source is one measurement;
- an exponent chosen from a menu;
- a fitted Schwinger insertion.

The ppb extension is a chain of target-informed choices, and it was judged against an experimental uncertainty misread by a factor of 1,000. The only fully derived, kernel-checked statement is that 1/R₀(2/π)⁴ = 118.32, a 13.7% miss. To make this a derivation, items 2–6 of §6 would each need an independent calculation. The most tractable first targets are item 4 (derive K_cross in one convention and see whether π/4 survives) and item 2 ([H-STIFF] against the corpus's own MC).
