# Alpha: how much of the agreement could be chance?

Date: 2026-11-12. Independent researcher report (read-only on all repositories).
Scratch folder with every script and its output: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_lookelsewhere/`
Family definitions were written and timestamped before any enumeration ran: `alpha_lookelsewhere/00_family_prereg.txt` (00:27:10 MST).

Evidence labels used: PROVED, MEASURED, REPRODUCED (by my scripts), DERIVED (informal maths), ASSERTED, WRONG, NOT FOUND.
Corpus root below is `CL = /Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`.
I took reference values for 1/α from memory, because web lookup was not allowed: CODATA 2018 137.035999084(21); CODATA 2022 137.035999177(21); Rb 2020 (Morel) 137.035999206(11), which is 81 parts per trillion; Cs 2018 (Parker) 137.035999046(27).

---

## 1. Bottom line

1. **The core formula's 29 ppm agreement can be fully explained by search.** The core formula is α_BKT = R₀(2/π)⁴ (π/4)^{1/√e + α/2π}, giving 1/α = 137.032051. I built a family with the same template, the same building blocks and slot fillers no more complex than the originals. In that family, a random target near 137 gets on average 1.7 formulas as close as 28.8 ppm, and 82% of random targets get at least one. At the real target, two rivals of equal or lower complexity do better: R₀(1/e)²(1/√e)^{3+α/2π} is off by 3.8 ppm, and R₀(1/√2)⁴(1/√e)^{π/3} by 19.9 ppm. (REPRODUCED)
2. **Only the most charitable family leaves any surprise.** That family contains only the options the corpus itself named (1,512 combinations). Chance then gives 0.01 to 0.03 hits within 28.8 ppm, so P(at least one) is 1% to 3%: about 5 bits of surprise left. The dated history shows the real search was wider than that menu (Section 3). Within six days the corpus announced two different formulas, each called "zero free parameters". (REPRODUCED for the numbers; the history is MEASURED from dated journals)
3. **The ppb closure adds no evidence.** It has to supply one number, the vacuum-polarization (VP) shift of 0.003948 in 1/α. Getting 1.55 ppb is the same as tuning one coefficient c to ±0.003, about 0.1%. The scale, the first correction and the final weight were each chosen after the residual was seen. The final weight R₀²/(z(z−1)) was solved from the target first (k_eff in `two_vertex_lce.py:975-984`) and named afterwards. A 180-item menu of weights of the same kind gives about 19 chance hits within 1.55 ppb. (REPRODUCED)
4. **The published precision statements contain checkable errors.** (WRONG)
   - The quoted "±80 ppb" experimental uncertainty misreads 137.035999206(11), whose uncertainty is ±0.000000011 (81 ppt). The paper wrote ±0.000011 (`paper.tex:1157`). So the "1.5 ppb residual" is about 19 standard deviations from the value the paper cites, not "50× inside" it.
   - The "progressive convergence" table compares rows against different targets with opposite sign conventions.
   - The final coefficient was tuned to the truncated number 137.035999: it lands within 0.048 ppb of that, while every real measurement lies 0.4 to 1.6 ppb away.
   - The "11.4 digits of g" restates α, not a second prediction.
5. **A simpler rival closure beats the published one** against the newest measurements. Using l = 1 − R₀/(z(z−1)), with the same building blocks and no linked-cluster (LCE) layers, gives +0.28 ppb vs Rb 2020 and +0.49 ppb vs CODATA 2022. The published two-layer LCE gives −1.55 and −1.34 ppb. (REPRODUCED)

**Plain verdict:** the alpha work was not "very close" in any sense that carries evidential weight.
- The 29 ppm core is about what you expect when you search formulas of this size.
- The ppb digits were fitted.
- The parts that are genuinely rigid are R₀(2/π) = 0.3032024617 and 1/R₀⁴ = 118.32, and the Lean library proves those (Section 8). They are 16% away from 1/137.
- What would change this verdict is a second number predicted with no new choices, or a correction term whose sign and size were fixed in advance (Section 9).

---

## 2. The formula as published: closed forms, constants, residuals

### 2.1 Core (the "rigorous headline", `paper.tex:47`, `paper.tex:892`; `CL/papers/current/lattice_theory/da1_kbulk_bkt_theorem.md:17`)

α_BKT = R₀(2/π)⁴ · (π/4)^{e^{−1/2} + α_BKT/(2π)}, solved self-consistently, with R₀(K) = I₁(K)/I₀(K).

| Constant | Where it enters | Corpus's stated origin |
|---|---|---|
| π | K = 2/π, base π/4, Schwinger 2π | BKT critical coupling; base = K_BKT/K_cross, later π/z |
| e | exponent e^{−1/2} = 1/√e | Debye–Waller intensity exp(−2η), η = 1/4 |
| 2, 4 | 2/π, π/4, power 4 | 4 = z (diamond coordination) |
| I₁/I₀ at 2/π | R₀ = 0.3032024617 | star-graph vertex factor |
| α/(2π) | added to the exponent, self-consistent | Schwinger term |

Value: 1/α_BKT = 137.032051237, which is **−28.81 ppm** from 137.035999. (REPRODUCED, `01_reproduce.out`; the Foundation cert `foundation-lean-integrate2/certs/alpha_readout/alpha_cert.py:22-36` gives the same value.)

### 2.2 Final, with the vacuum-polarization closure (`da1_kbulk_bkt_theorem.md:712-718`, `paper.tex:997`)

1/α = 1/α_BKT + (1/3π) ∫₀¹ 6u(1−u) ln(1 + (Q_lat/m_e)² e^{−2l} u(1−u)) du

where:
- Q_lat/m_e = 2/√3, from the lattice spacing h = (√3/2) times the reduced Compton wavelength, taken from the j = 1/2 Casimir mass formula (`journal/theory/2026-03-12-electron-mass-from-lattice.md:12-21`).
- l = 1 − cV and V = R₀⁴.
- c = c₁ + [R₀²/(z(z−1))](c_dumb − c₁).
- c₁ = (1 − (1−V)^{z−1})/V and c_dumb = (1 − p^{z−1})/V.
- p = (1−V)(z−2)/(z−2+V) and z = 4.

Constants added by this step: √3, e (one e-fold), the integers 1, 2, 3, 4 and 12, the one-loop VP kernel and 3π.

| Quantity | Value (REPRODUCED) |
|---|---|
| c₁, c_dumb, c (final) | 2.974717, 4.424734, 2.985826 |
| 1/α final | 137.035998993 |
| vs 137.035999 | **−0.048 ppb (−0.000048 ppm)** |
| vs CODATA 2018 / 2022 | −0.66 / −1.34 ppb |
| vs Rb 2020 / Cs 2018 | −1.55 / −0.38 ppb |
| d(1/α)/dc | 6.54×10⁻⁵, so 1 ppb corresponds to Δc = 0.0021 |
| c needed to hit 137.035999 / 2018 / 2022 / Rb | 2.98593 / 2.98721 / 2.98863 / 2.98907 |

The rows above are REPRODUCED. They agree with the corpus's own later audit (`CL/papers/publication/coherence_lattice_alpha/LCE_FRONTIER2_DERIVATION_NOTE.md:7,55`: −0.66 ppb vs 2018, −1.34 ppb vs 2022).

---

## 3. How the formula changed: every revision is a look

The file headers carry the dates. Git commits are batch commits: `a2725ebcd` (2026-03-06) and `986aad3c5` (2026-03-13). All residuals are recomputed by me against 137.035999 (`01_reproduce.out`).

| Date | Version | 1/α | Residual | How the new piece was chosen (source) |
|---|---|---|---|---|
| 02-23 | α = R₀(2/π)⁴ | 118.323 | −13.7% | chosen from 6 candidate "α definitions" (`journal/theory/2026-02-23-lt106-effective-coupling-constant.md:13-24`) |
| 02-23 | α = R₀(K_eff)⁴, 1/K_eff = π/2 + (π²−1)α | 137.0547 | +137 ppm | screening coefficient fitted as A = 8.860, then recognized as π²−1 at 0.11%; also 8π/3 tried (same file :70-81). Announced as "Zero free parameters" (:79) |
| 03-01 | R₀⁴(π/4)^{1/√e} | 136.9936 | −309 ppm | base from a measured K_cross ≈ 0.806, matched to 8/π² at 0.57%, from one seed at L = 8 (`alpha_137_derivation_master.md:65-87,356-371`). Exponent picked from a table {1/2, 1/√e, 2/π, 1/φ} by best fit (:89-100) |
| 03-01 | + α/(2π) in the exponent | 137.032051 | −28.8 ppm | exponent residual Δn ≈ 0.0011 "≈ α/(2π)", a 2% match (`journal/theory/2026-03-01-alpha-137-self-consistent-derivation.md:71-77`) |
| 03-01 | "Formula B" R₀^{z+1/(2z)−α/2π} | 137.1675 | +959 ppm | alternative kept alongside (`alpha_first_principles_summary.md:84-93`) |
| 03-01 → 03-07 | the exponent 1/√e explained twice | — | — | first as an essential-singularity scale with ξ = e (LT-190; `alpha_complete_derivation.md:81-99`), then replaced by Debye–Waller intensity exp(−2η) (`journal/theory/2026-03-07-exponent-derivation-dw-intensity.md`). The 15-candidate "systematic f(η) test" came after the fit (`exponent_derivation.py:242-258`) |
| 03-12 | + full one-loop VP from Q_lat | 137.0570 | +153 ppm | three other correction mechanisms tried first; all "go WRONG direction" (`journal/theory/2026-03-12-vacuum-polarization-alpha-gap.md:10-14`). VP overshoots 6.3× |
| 03-13 | VP from Q_lat/e | 137.035808 | −1.39 ppm | chosen from 6 listed scales (`journal/theory/2026-03-13-vp-efold-matching-breakthrough.md:70-80`). Two-loop, self-consistent and l = 1+α/2π also tried (`...two-loop-vp-1ppm-limit.md:13-56`) |
| 03-13 | l = 1 − 3R₀⁴ | 137.0359999 | +6.7 ppb | needed δl ≈ 0.025 recognized as (z−1)R₀⁴; alternatives (z−1)(1±(z−1)V) and (z−1)(1−V) printed (`alpha_crossover_scale.py:187-194`) |
| 03-13 | l = (1−V)³ | 137.0359983 | −5.4 ppb | "binomial LCE" (`journal/theory/2026-03-13-double-plaquette-master-equation.md`) |
| 03-13 | + R₀²/12 × dumbbell | 137.0359990 | −0.048 ppb | 10 models A–J and k = 0..3 dressed exits tried. k_eff was solved from the target, and the weight was then named R₀²/12 (`two_vertex_lce.py:417-518, 945-984`; `journal/theory/2026-03-13-two-vertex-lce-gap-closure.md:72-78`) |
| 05-29 | variants re-examined | — | — | normalizations 6, 8, 9, 12 and dumbbell exponents k = 1..4 "straddle the target within a few ppb"; the hexagon R₀⁶ was proposed (`LCE_FRONTIER2_DERIVATION_NOTE.md:36-41`) |

Between 02-23 and 03-13 (18 days) the value changed 9 times. At least about 70 candidate expressions were evaluated against the target, counting only those written down in the journals and scripts above. That is a lower bound. Each new piece was introduced after the previous residual was known, and it was sized to that residual. (MEASURED from dated files)

The one proposed out-of-sample check of an ingredient was never carried out in usable form. That check was K_cross on the triangular lattice, which should be half the diamond value. The run used plain XY Monte Carlo, a different observable, and its own entry calls it an "INFORMATIVE NEGATIVE (for direct test)" (`journal/theory/2026-03-13-triangular-kcross-mc.md:5,92-102`). K_cross has since been redefined as an algebraic identity (`da1_kbulk_bkt_theorem.md:505-506`), so it no longer predicts anything independently. (NOT FOUND: no completed independent test)

---

## 4. Families and method (pre-registered)

**Complexity measure.** Count the tokens in reverse-Polish notation. Each leaf (an integer, π or e) is one token, and each operator is one token. S_k is the set of distinct values of all expressions with at most k tokens; values are de-duplicated at 10⁻¹¹ relative. The unary operators are sqrt and reciprocal.

In this measure the core formula's slots are:
- K = "2 π /": 3 tokens
- p = "4": 1 token
- base = "π 4 /": 3 tokens
- exponent = "e sqrt recip": 3 tokens
- Schwinger term: on or off.

**Test A** (the core; target 137.035999; window = the formula's own residual r = 28.81 ppm, then 10r and 100r). The template is α = R₀(K)^p · B^{E + sα}, solved self-consistently.

| Family | K | p | B (base) | E (exponent) | s (Schwinger-like) | Size |
|---|---|---|---|---|---|---|
| A-C corpus menu | {2/π, 8/π², 16/π²} | {2, 4} | {π/3, π/4, π/5, π/6, 2/π, 4/π} | {1/2, 1/√e, 2/π, 1/φ} plus the 15 f(η) candidates (14 distinct) | {0, ±1/2π} | 1,512 |
| A-N narrow | S₃ over {1,2,3,4,π,e} with ×, /, ^ | 1–4 | same S₃ | same S₃ | {0, +1/2π} | 1.12 M (236 skeletons × 4,359 dressings) |
| A-G generous | S₃ over {1..9,π,e} with +, −, ×, /, ^ | 1–9 | same | same | {0, ±1/2π, ±1/π, ±1/4π, ±1, ±1/2} | 4.4×10⁸ |
| A-NK (supplement) | 2/π fixed | 4 fixed | S₃ narrow | S₃ narrow | {0, +1/2π} | 4.8 k |
| A-GK (supplement) | 2/π fixed | 4 fixed | S₃ generous | S₃ generous | 11 options | 2.6×10⁵ |

**Test B** (the closure; α_BKT is held fixed). The B-N and B-G families vary the matching scale Q; the B-W family varies the closure coefficient c, which sets Q through l = 1 − cV.

| Family | Matching scale Q/m_e | Size |
|---|---|---|
| B-N narrow (the corpus's scaffold fixed) | (2/√3)·e^{−1}·e^{±c·X}, with c = m/n (m, n ≤ 12) and X ∈ {R₀, R₀², R₀³, R₀⁴, R₀⁶, α_BKT, α_BKT/2π} | 1,275 |
| B-G generous (scale menu too) | A·e^{−L}·e^{±c·X}, with A ∈ S₃ ∩ [0.25, 8] plus 2/√3 and √3/2, and L ∈ {0, 1/4, 1/2, 1, 3/2, 2, 1/√e, 1/e, ln 2} | 461,550 distinct |
| B-W last step only | c = c₁ + w·D, with w = R₀^k/n (k ∈ {0,1,2,3,4,6}, n ∈ {1,2,3,4,6,8,9,12,16,24}) and D = dumbbell excess for k = 1, 2 or 3 dressed exits | 180 |

**Controls.**
- Test A: 1,000 targets log-uniform in [100, 200] and 1,000 uniform in [130, 145]. For A-G only 150 of each were used, for time. Each control re-solves the self-consistent term at its own α. Expected chance hits = the mean count; P(≥1) = the fraction of targets with at least one hit.
- Test B: the needed VP shift g = 0.003948 is replaced by g′ drawn log-uniformly from [g/3, 3g], 1,000 draws.

**Disclosed deviations from the pre-registration** (all in `04_history_matches.py` and `05_supplement.py`):
- (a) B-G's scale set S₃ did not contain the corpus's own 2/√3, which has 4 tokens. I added 2/√3 and √3/2. This enlarges the family slightly.
- (b) The pre-registered B-W control was mis-scaled: c₁ + w·D cannot reach most random gaps in [g/3, 3g]. I replaced it with a random needed δc, log-uniform in [δc/3, 3δc].
- (c) A-NK, A-GK, a 1.39 ppm window for the scale-only stage, and a test of the constant "recognitions" against complexity-5 grammars were added afterwards as supplements, and are labelled as such.
- (d) The formula itself sits exactly on the edge of its own window r. Approximate counts can therefore be off by 1 at r; the explicit, exactly re-solved hit lists are authoritative.

---

## 5. Results, Test A (the 29 ppm core)

| Family | Hits at 137.035999 (r / 10r / 100r) | Chance mean (log-uniform controls) | P(≥1) at r / 10r / 100r |
|---|---|---|---|
| A-C corpus menu | 1 / 1 / 6 (the formula only) | 0.010 / 0.19 / 2.0 | **0.010** / 0.14 / 0.52 |
| A-C (uniform [130,145]) | same | 0.028 / 0.25 / 2.5 | **0.028** / 0.16 / 0.60 |
| A-NK (skeleton granted) | 1 / 1 / 14 | 0.098 / 0.99 / 9.7 | **0.09** / 0.52 / 1.00 |
| A-N narrow | **3** / 26 / 182 | 1.74 / 16.8 / 169 | **0.82** / 1.00 / 1.00 |
| A-GK (skeleton granted) | 3 / 35 / 403 | 4.6 / 46 / 460 | 0.99 / 1 / 1 |
| A-G generous | 1,123 / 11,120 / 110,607 | 1.1×10³ / 1.1×10⁴ / 1.1×10⁵ | 1 / 1 / 1 |

Source: `02_testA_core.out` and `05_supplement.out`. The density estimate from counting values within ±5% of the target agrees with the controls in every family (for example A-N: 2,975 values within ±5%, so 1.71 expected hits).

Rival formulas at the real target, all re-solved exactly in `06_verify_examples.out` (REPRODUCED):

| Expression (template slots) | 1/α | Residual |
|---|---|---|
| R₀(1/e)² · (1/√e)^{3 + α/2π} (A-N; simpler than the corpus formula) | 137.035476 | **−3.8 ppm** |
| R₀(1/√2)⁴ · (1/√e)^{π/3} (A-N; also power 4, i.e. "z = 4") | 137.033279 | −19.9 ppm |
| **corpus**: R₀(2/π)⁴ · (π/4)^{1/√e + α/2π} | 137.032051 | −28.8 ppm |
| R₀(1)² · (1/8)^{5/π − α/2π} (A-G) | 137.035993 | −0.047 ppm |

**In bits.** One fixed expression landing within ±28.8 ppm of a target that is log-uniform on [100, 200] is a 13.6-bit event. Near 137, the A-N family has about 21,000 distinct values per octave, which is 14.4 bits of look-elsewhere: more than the hit is worth. The A-C menu has about 340 per octave, 8.4 bits, which leaves about 5 bits (P ≈ 1/40, matching the controls). (DERIVED from the counts)

**Reading.** With the formula's own building blocks at its own complexity, chance alone produces formulas this good. Only a menu limited to the options the corpus named leaves a 1–3% coincidence. Three things in Section 3 show the actual search was larger than that menu:
- an earlier, incompatible template (the screening formula, +137 ppm) was announced as zero-parameter;
- the base and exponent were chosen by fit, and their derivations are dated after the fit;
- the Schwinger term was inserted to match a 2%-level residual.

Even granting the skeleton R₀(2/π)⁴ completely (A-NK), the dressing factor (π/4)^{1/√e+α/2π} is about a 1-in-11 draw from its own narrow grammar. (REPRODUCED)

---

## 6. Results, Test B (the closure from 29 ppm to "1.5 ppb")

**What the closure has to do** (REPRODUCED). It has to supply a VP shift of 0.0039478 in 1/α.
- To within the claimed 1.55 ppb, the shift must be right to 5.4×10⁻⁵ relative. That is c to ±0.0033, Q_match to about 26 ppm, or l to ±2.7×10⁻⁵.
- To within 0.048 ppb, c must be right to ±0.0001.

Against a log-uniform spread of possible gaps over a factor of 9, hitting 1.55 ppb is a 14.3-bit event, not the 27.7 bits the headline "1.5 ppb" suggests. The other 13.6 bits belong to the core.

| Family (distinct) | Real hits at 0.048 / 0.48 / 1.55 / 6.7 / 15.5 ppb | Chance mean (same windows) | P(≥1) |
|---|---|---|---|
| B-N scaffold fixed (1,275) | 0 / 0 / 0 / 3 / 5 | 0.002 / 0.020 / 0.065 / 0.23 / 0.53 | 0.002 / 0.015 / **0.047** / **0.12** / 0.22 |
| B-G scale × correction (461,550) | 0 / 1 / 8 / 31 / 84 | 0.38 / 3.3 / **10.0** / 44 / 101 | 0.30 / 0.92 / **0.997** / 1 / 1 |
| B-W weight menu (180) | 3 / 3 / 15 / 121 / 133 | 0.54 / 5.4 / **18.6** / 87 / 134 | 0.28 / 0.98 / **1.00** / 1 / 1 |
| Scale only, the "Q_lat/e" stage (362), at the 1.39 ppm window | 8 | 7.0 | 1.00 |

Sources: `03_testB_closure.out` and `04_history_matches.out`.

**What the table says.**
- The "one e-fold" scale Q_lat/e (−1.39 ppm) is what any menu of a few hundred simple scales would give: about 7 such hits are expected.
- On that fixed scaffold, a correction of the form c·X with a simple rational c reaches the 6.7 ppb tree level about 12% of the time by chance. The corpus's 3R₀⁴ is one of three hits there.
- One of the other two hits beats it: l = 1 − R₀/12, at 1.78 ppb vs the truncated target and **+0.28 ppb vs Rb 2020** (REPRODUCED, `06_verify_examples.out`).
- The final weight step is fully covered by its own menu: about 19 chance hits within 1.55 ppb. Three menu entries give the same ~0.05 ppb as R₀²/12·D(k = 3): R₀²/4·D(k = 1) and R₀²/8·D(k = 2) also do, because D(k) ∝ k.
- At the 0.048 ppb level the final formula actually reaches, the menu would still produce a hit 28% of the time. In any case the weight was obtained by solving for the target.

**The fingerprint of the fit (REPRODUCED).** The final 1/α sits 0.048 ppb from 137.035999, the six-decimal truncation used as `INV_ALPHA_CODATA = 137.035999` in `two_vertex_lce.py:49`, where c_exact is solved (:81-85). Every real determination lies above that truncation, by 0.34 ppb (Cs 2018) up to 1.50 ppb (Rb 2020). The formula therefore sits 0.38 to 1.55 ppb from the measurements but only 0.048 ppb from the rounding. A derivation that knew nothing of the target would not land 8 to 30 times closer to a rounding of the measurement than to the measurement.

---

## 7. The "recognitions": each constant was matched from a number

Each step in Section 3 took a fitted or measured number and found a simple constant near it. How often does a complexity-5 grammar contain such a constant by chance? (`05_supplement.out`, REPRODUCED)

| Number recognized | Tolerance | Constants within tolerance in S₅(1,2,3,4,8,π,e; +−×/^) | Expected for a random number of that size |
|---|---|---|---|
| K_cross 0.806 → 8/π² | 0.57% | 6 | 5.1 |
| screening A = 8.860 → π²−1 | 0.11% | 4 (incl. 3+π+e, 4+8−π) | 1.0 |
| exponent 0.6078 → 1/√e | 0.21% | 2 | 1.8 |
| Q*/Q_lat = 0.3773 → 1/e | 2.5% | 24 | 21 |
| R₀(8/π²) → 3/8 | 0.073% | 1 | 0.6 |
| R₀(2/π) → 1/(2√e) | 0.021% | 1 | 0.15 |

Every recognition is at or near the chance rate. The corpus itself later declared the last one a coincidence (`journal/theory/2026-04-03-alpha-derivation-chain-closed.md`, section "R₀(2/π) ≈ 1/(2√e) Is a Coincidence").

---

## 8. Statements in the corpus, checked

| Claim (location) | Label | Why |
|---|---|---|
| R₀(2/π) ∈ (0.3031, 0.3033) and 1/R₀(2/π)⁴ ∈ (118.1, 118.6) (`foundation-lean-integrate2/Foundation/Rung0_Substrate/R0Interval.lean:318-341`, git 2336795e6, 2026-10-14) | PROVED (Lean; I did not rebuild it) | interval bounds only; 137.032 itself is a Python cert, not Lean (`certs/alpha_readout/alpha_cert.py:10-16`) |
| K_BKT = 2/π is "IMPORTED, not derived" (`Foundation/Rung1_EM_2D/Critical.lean:1-10`) | ASSERTED (correctly, as an honesty label) | consistent with this report |
| "1.5 ppb, within CODATA ±80 ppb" (`da1_kbulk_bkt_theorem.md:3,23,274,524,730,732`; `alpha_137_derivation_master.md:5,259,287`; `alpha_complete_derivation.md:3,128`; two-vertex journal :6,48,70; `paper.tex:639,1157,1454`) | **WRONG** | 137.035999206(11) means ±1.1×10⁻⁸ (81 ppt). `paper.tex:1157` writes "±0.000011 (±81 ppb)", a factor-1000 misreading. The 1.55 ppb residual is about 19σ of that measurement. Against CODATA, whose uncertainty is 0.15 ppb, the residuals are about 4σ (2018) and 9σ (2022). The residual is comparable in size to the 1.2 ppb Cs–Rb disagreement |
| Convergence table "−6.7 → −6.9 → −1.5 ppb" (`da1_kbulk_bkt_theorem.md:726-730`; `paper.tex:636-639,974`) | **WRONG** | row 1 is vs 137.035999 with sign (T − pred); rows 2–3 are vs Rb 2020 with sign (pred − T). Against one target: +6.72, −5.35, −0.048 ppb (truncated) or +5.22, −6.85, −1.55 ppb (Rb) |
| c_exact = 2.9859 listed in the Morel-2020 row (`paper.tex:639`; master :259) | **WRONG** | 2.9859 is the c for 137.035999; for Morel's value it is 2.98907 |
| "Zero free parameters" for the ppb result (`da1...:11,274,720`; two-vertex journal :14,99) | **WRONG** | the weight came from k_eff solved against the target (`two_vertex_lce.py:975-984`), then named (journal :74-78). `paper.tex:49,982` already softens this to "plausibility" |
| "Candidate enumeration rules out alternatives (5–2500× off) … the only candidate" (`paper.tex:978`) | **WRONG** | the tested models were not the near neighbours. In my B-W menu, 15 of 180 forms reach within 1.55 ppb, and two other forms equal the published one at ~0.05 ppb. The corpus's own later note agrees (`LCE_FRONTIER2_DERIVATION_NOTE.md:41`) |
| g = 2.002319304355, "11.4 matching digits" as a second success (`paper.tex:49`; `paper_v2_discovery.tex:484`) | **WRONG as independent evidence** | g is computed from α through the QED series. Plugging in α = 1/137.035999 gives exactly the same 11.44 digits (`01_reproduce.out`) |
| "Rigid, so not numerology … cannot be retargeted" (`NUMEROLOGY_AUDIT.md:198-203,281-285`) | **WRONG inference** | each member of a family is rigid; what matters is how many members there are. A-N holds about 10⁶ rigid members and gives 1.7 chance hits. The audit's own "would weaken" test, "another formula with z = 4 that gives 137" (:338), is met: R₀(1/√2)⁴(1/√e)^{π/3}, at −19.9 ppm |
| The 1/√e exponent is "DERIVED" (`da1...:137-224`) | DERIVED after the fit | the exponent was chosen by fit on 03-01 and explained twice afterwards (LT-190 on 03-01, then DW intensity on 03-07). The 15-candidate test (`exponent_derivation.py:242-258`) checks alternatives against an exponent already fitted, so it cannot discriminate |
| "The rigorous parameter-free precision is 6.7 ppb (c = z−1 = 3, zero contested inputs)" (`LCE_FRONTIER2_DERIVATION_NOTE.md:21`) | **overstated** | the scaffold (Q_lat/e) and the form cV were chosen after the 1.39 ppm residual. In B-N, 6.7 ppb is a 12% chance event, before counting the 6 scales tried |

---

## 9. What would make coincidence untenable

Precision counts as evidence only for numbers that were fixed before they were compared. Concretely:

1. **A second dimensionless constant, with no new choices.** For example sin²θ_W, m_μ/m_e or m_p/m_e, built from the same R₀(2/π), z and K_BKT. Register the formula (hash and date) before comparing, and state the family of alternatives considered.
   - A single 30 ppm hit from a family of 10 or fewer members has P ≈ 10⁻³. Two independent ones would make chance untenable.
   - The existing mass and Koide claims do not qualify yet. They involve choices made while fitting: the j values and a "vertex dressing" term without which m_p/m_e misses by 2,600 ppm (`NUMEROLOGY_AUDIT.md:145-151,214`). I did not assess them further.
2. **A correction term with its sign and size fixed in advance.** Write down the rule for the next LCE layer before computing it, then compute it.
   - The present gap between c and the measured c is +0.0001 (truncated), +0.0014 (2018), +0.0028 (2022), +0.0032 (Rb) and +0.0008 (Cs).
   - The corpus's two candidate layer-3 rules disagree: about +1.6 to +3.8 ppb, or sub-ppb (`LCE_FRONTIER2_DERIVATION_NOTE.md:39`).
   - A pre-registered rule that took a side in the 5σ Cs–Rb disagreement, and was right, would be real evidence. Hitting the truncated 137.035999 is not.
3. **Testing the mechanism instead of the number.**
   - K_bulk → 16/π² under controlled finite-size scaling (only L = 6, 8 have converged; `da1...:69-80`).
   - The triangular K_cross = K_BKT² prediction, run with CLR dynamics.
   - The star-vertex factor R₀^z measured in a physical oscillator network.
   These test whether the ingredients mean what the formula says, which no amount of digit-matching can do.

---

## 10. Plain conclusion

- **The core 29 ppm result.** About 1.7 rivals as good are expected in the formula's own complexity class (82% of random targets get one). Only by restricting the family to the options the corpus named does a 1–3% coincidence remain. The documented search history (two different "zero-parameter" formulas in six days, fitted base and exponent, a Schwinger term added to match a 2% residual) is more than wide enough to account for those last ~5 bits.
- **The step from 29 ppm to ppb.** It was fitted step by step to the residual, the last time to a truncated target.

So I cannot support "we were very close" as evidence about nature. The search space explains the agreement. What is real and rigid is R₀(2/π) and the 118.32 skeleton (proved in Lean), and they are 16% from 1/137. The ingredients that turn 118 into 137 were chosen to fit.

---

## Appendix: files and how to rerun

All scripts are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_lookelsewhere/`. Each uses numpy only, takes under 70 s, and was run as `nice -n 15 env OMP_NUM_THREADS=1 ... python3 -B <script>`.

| File | What it does |
|---|---|
| `00_family_prereg.txt` | timestamped family definitions |
| `lib_alpha.py`, `grammar.py` | Bessel series, VP integral (96-point Gauss–Legendre), self-consistent solver, expression enumerator |
| `01_reproduce.py/.out` | every dated version, its residual against 5 references, sensitivities, needed c per target, g-digits check |
| `02_testA_core.py/.out` | families A-C, A-N, A-G; controls; rival lists |
| `03_testB_closure.py/.out` | families B-N, B-G0, B-G, B-W |
| `04_history_matches.py/.out` | recognitions vs S₃/S₄; corrected B-W control; 1.39 ppm scale stage |
| `05_supplement.py/.out` | recognitions vs S₅; A-NK, A-GK; bits |
| `06_verify_examples.py/.out` | independent exact re-evaluation of the rival formulas and closures |
