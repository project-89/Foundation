# Alpha: the strongest honest case

Research report, 2026-11-12. Read-only on every repository. Scripts and outputs are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_steelman_scratch/`. I did not open the other researchers' folders in `research_2026-11-12/`, so this report is independent of them.

Evidence labels: **PROVED** (where, by what), **MEASURED** (data file present and traced), **REPRODUCED** (by my own script), **DERIVED** (informal mathematics), **ASSERTED**, **WRONG** (with the reason), **NOT FOUND**.

Residual convention throughout: (prediction − measured)/measured. The default reference is CODATA-2022, 1/α = 137.035999177(21), which has a relative uncertainty of 0.15 ppb.

---

## 0. Bottom line

1. **The number is real.** Take the unique fixed point x* of x = R₀(2/π)⁴ · (π/4)^(e^(−1/2) + x/2π), where R₀ = I₁/I₀. It gives 1/x* = 137.0320512, which is 28.8 ppm below 1/α. I reproduced this. Existence and uniqueness of x* are proved in Lean. The formula is short and rigid, and it really is 29 ppm from α.

2. **It is not a derivation, and it is further from one than the ppm figure suggests.** Of the five factors, one is a tree identity, R₀⁴ = 1/118.32. One is an imported constant, 2/π, used outside its domain. The remaining three (the base π/4, the exponent e^(−1/2) and the term α/2π) were picked because they matched α. The project's own journals record this. The "proof" of the base contains a factor-2 convention error. With consistent conventions the base comes out as π/2, which gives 1/α = 89.9.

3. **The one ingredient I could test in the model points the wrong way.** On the real diamond lattice at K = 2/π, the four-leg vertex is 1.13 ± 0.01 times its tree value, so the lattice makes it larger. The formula instead multiplies it by 0.863. If the formula were a derivation, including the model's own next correction should improve the agreement. Here it makes the agreement worse by about 13%.

4. **The ppb layer is a fit.** The weight of the final correction was solved backwards from a rounded CODATA value; the journal says so. The ladder 3 → 2.9747 → 2.9858 only appears to converge because QED running stops at one loop. Adding the standard two-loop term (Källén–Sabry) moves every rung by +258 ppb and shifts the required c to 2.45. The claim "within CODATA ±80 ppb" is wrong by a factor of about 500, because CODATA's uncertainty is 0.15 ppb.

5. **How close it is.** In ppm terms it is close: 28.8 ppm with no fitted continuous parameter, or 1.4 ppm after one-loop running from a chosen scale. As a derivation it is far. The method's own neglected corrections are 10³ to 10⁵ ppm, so a derivation of this kind could not be expected to do better than roughly 0.1% to 10%. An agreement 30 to 3,000 times tighter than the method's own error budget is the mark of selection.

6. **The most valuable missing piece** is an operator-level definition of α inside the model, together with one evaluation of it that does not use the formula. Without it, nothing in the model can confirm or refute the formula.

---

## 1. The chain as published

Sources: `papers/current/lattice_theory/da1_kbulk_bkt_theorem.md` (v3.3, dated 2026-03-13; git 986aad3c5), `alpha_137_derivation_master.md`, `alpha_minimal_derivation.md` and `papers/publication/coherence_lattice_alpha/paper.tex` (last change 2026-07-05, 3db25eb25). All paths below are relative to `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/` unless absolute.

| Stage | Expression | 1/α | Residual vs CODATA-2022 | Label |
|---|---|---|---|---|
| Skeleton | 1/R₀(2/π)⁴ | 118.3229825 | −13.66% | REPRODUCED; PROVED in Lean as an interval (118.1, 118.6) |
| First order | 1/[R₀⁴(π/4)^(e^(−1/2))] | 136.9936104 | −309.3 ppm | REPRODUCED |
| BKT formula | fixed point with +α/2π in the exponent | 137.0320512 | −28.81 ppm | REPRODUCED; existence and uniqueness PROVED in Lean |
| + one-loop VP from Q_lat/e | Q_lat = (2/√3)m_e, l = 1 | 137.0358083 | −1.393 ppm | REPRODUCED |
| + crossover c = z−1 = 3 | l = 1 − 3R₀⁴ | 137.035999921 | +5.43 ppb | REPRODUCED |
| + layer 1 c₁ = 2.97472 | (1−(1−V)³)/V | 137.035998267 | −6.64 ppb | REPRODUCED |
| + layer 2 δc = 0.011109 | dumbbell × R₀²/(z(z−1)) | 137.035998993 | −1.34 ppb | REPRODUCED |
| + two-loop VP (standard QED; absent from the corpus) | Källén–Sabry low-Q term, 41/162 | 137.0360345 | +257.8 ppb | REPRODUCED (`s6_vp_scheme.out`) |

Notes on the published table (`da1_kbulk_bkt_theorem.md` §16.6, lines 724–730):

- **WRONG.** The table lists c = 3 at "−6.7 ppb" and c₁ at "−6.9 ppb", which reads as a monotone approach. In fact c = 3 overshoots and c₁ undershoots: +5.4 then −6.6 ppb against CODATA-2022. The published numbers mix two targets: the truncated 137.035999 used in `experiments/lattice_theory/scripts/two_vertex_lce.py:49`, and Rb-2020's 137.035999206 used in `alpha_crossover_scale.py:50`. They also use inconsistent signs.

- **The headline "−1.5 ppb" depends on the reference.** Against Rb-2020 it is −1.55 ppb. Against CODATA-2018 it is −0.66 ppb, against CODATA-2022 −1.34 ppb, and against Cs-2018 −0.38 ppb. Against the truncated value 137.035999, which the dumbbell weight was tuned on (§5.5), it is −0.05 ppb. REPRODUCED (`s1_core_numbers.out`).

---

## 2. Tier (a): solid mathematics and solid numerics, each re-derived

| # | Item | Value | How I checked it | Label |
|---|---|---|---|---|
| a1 | R₀(2/π) = I₁/I₀(2/π) | 0.303202461669737 | 50-digit Decimal power series (`s1`) | REPRODUCED. PROVED in Lean that it lies in (0.3031, 0.3033): `/Users/parzival/workspace/foundation-lean-integrate2/Foundation/Rung0_Substrate/R0Interval.lean:253` (`R0_two_div_pi_bound`) |
| a2 | Star-graph vertex ⟨∏e^(i(θμ−θ₀))⟩ = R₀^z on a tree | 1/V = 118.3229825 | One-line factorization (`paper.tex:1284-1286`) | PROVED (trivial; correct). Lean interval: `R0Interval.lean:332` (`inv_R0_pow4_skeleton`) |
| a3 | Fixed point of x ↦ V(π/4)^(e^(−1/2)+x/2π) | 1/x* = 137.0320512366; map slope −2.8×10⁻⁴ | Iteration (`s1`) | REPRODUCED. Unique fixed point in [0,1] PROVED in Lean: `foundation-alpha-readout/Foundation/Rung2_Matter_3D/AlphaReadout.lean:193` (`alphaReadout_existsUnique_unitInterval`, branch `agent/alpha-readout`, 2026-08-25; this file is not in foundation-lean-integrate2 at 3110f22a9). Its ledger labels π/4, e^(−1/2) and 1/2π as "model input", and 2/π as "IMPORTED" (`foundation-alpha-readout/docs/ALPHA_READOUT_FORMAL_2026-08-24.md:41-60`) |
| a4 | G_diff = G(0,0) − G(0,nn) = 1/z on a vertex-transitive z-regular graph | 0.24951 at N = 512; equals (1/z)(1−1/N) because of the zero mode | Explicit periodic diamond Laplacian and pseudo-inverse (`s2`) | PROVED (`paper.tex:1229-1237`); REPRODUCED |
| a5 | 2D spin-wave variance per e-fold at stiffness K: 1/(πK) = 2η; at K = 2/π this is 1/2, and η = 1/4 | σ² = 1/2 | Standard 2D Gaussian result | DERIVED (standard). This is the only correct route to σ² = 1/2; see c3 for the "z-cancellation" route |
| a6 | One-loop on-shell vacuum polarization: Δ(1/α) = F(Q²/m²)/3π with F(t) = ∫6u(1−u)ln(1+tu(1−u)) | F(t)/t → 0.2000 as t → 0 | Gauss–Legendre (`s1`) | REPRODUCED (textbook) |
| a7 | Scale at which one-loop running closes the 28.8 ppm | Q = 0.43566 m_e; Q_lat/e = 0.42479 m_e (ratio 1.0256) | Bisection (`s1`) | REPRODUCED |
| a8 | LCE arithmetic | c₁ = 2.9747171, p = 0.9873762, c_dumb = 4.424734, δc = 0.011109, c = 2.9858256 | `s1` | REPRODUCED (the arithmetic only; §4 covers how the terms were chosen) |
| a9 | K_BKT = 2/π | 0.63662 | Literature: Nelson–Kosterlitz universal jump of the renormalized 2D stiffness | Imported (correctly labelled IMPORTED in `foundation-lean-integrate2/Foundation/Rung1_EM_2D/Critical.lean:1-20`). It is not a bare critical coupling of any lattice: the 2D square lattice has 1.1199 and the triangular lattice about 0.70 (`experiments/lattice_theory/out/triangular_kcross_mc.json`). For the diamond lattice see a10 |
| a10 | Where 2/π sits on the diamond XY model (weight e^(K Σcos)) | K_c(diamond) = 0.770 ± 0.01 (Binder crossing, L = 4–10). At K = 2/π the Binder ratio is about 2.0 for every L and ⟨m²⟩N ≈ 12 independent of L, so the model is disordered with finite susceptibility | Vectorized checkerboard Metropolis plus over-relaxation (`s3`, `s3b`) | REPRODUCED (small MC, not precision). So 2/π is 17% below the diamond critical coupling and is not a critical point of the lattice the derivation is said to live on |
| a11 | The only lattice constant on record measured with finite-size scaling, K_bulk (EXP-LT-218, 2026-09-03) | Static per-bond fixed point on the frozen chiral profile: κ_geom = 0.9965 ± 0.0012 for L = 16–64, i.e. K = 1.6155 ± 0.0019. Dynamic CLR at L = 8 (cold, 8 seeds): 1.5963, sd 0.0111 (SEM 0.0039), κ = 0.985, with 0 of 8 runs verdict-converged | Data traced in git branch `exp/kbulk-fss-20260903`: `06_intelligence/coherence_lattice/experiments/fss/results/REPORT.md` and `results/runs/*.json` | MEASURED. **Not an α input.** The CLR rate ratio r = 5.893 was chosen to put K_bulk at 16/π²; by my arithmetic, r = 3K/R₀(2K) at K = 16/π² gives 5.8850 (`s6`). K_BKT enters this protocol nowhere |

The project's own later ledger already reaches most of the conclusions in this table and in §§3–4. See `papers/current/lattice_theory/COHERENCE_FIRST_FOUNDATION.md:316` (git aca17899a, 2026-07-06), `papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md` (2026-05-29), `LCE_FRONTIER2_DERIVATION_NOTE.md` and `CLR_SHARP_SCALE_FRONTIER.md`. Those notes are honest and mostly correct. Where I go further than they do, I say so.

---

## 3. Tier (b): plausible physics awaiting proof

| # | Claim | Status | Comment |
|---|---|---|---|
| b1 | A lattice-scale coupling has to be run to Q = 0 with QED vacuum polarization | Correct in principle; DERIVED | The gap has the right sign (running only increases 1/α) and the right order for a scale near m_e. This is the one place where the chain behaves the way physics would. The scheme of the lattice coupling is never specified, though, and that ambiguity is about 10³ ppm (§5.2) |
| b2 | The dressing equals a Debye–Waller intensity, n = \|C(e)/C(1)\|² = e^(−2η) | ASSERTED (a defined 2D spin-wave quantity; its role in α is not derived) | n = e^(−1/2) is the 2D intensity correlator across one e-fold at η = 1/4. Its exponent and its "one e-fold" scale are conventions. The project's own no-go note finds that l = 1 cannot be derived (`CLR_SHARP_SCALE_FRONTIER.md:45-80`) |
| b3 | The "frozen" CLR coupling equals the renormalized stiffness ([H-STIFF]) | ASSERTED; named HYPOTHESIS at `paper.tex:773` | There is an internal tension. R₀(K) = I₁/I₀ is a thermal quantity: it is the resultant of a fluctuating bond at inverse temperature K. The defence of [H-STIFF], however, relies on a frozen, T → 0 state in which bare and renormalized couplings agree. In that state the bond resultant would approach 1, not 0.303. Both readings cannot hold at once (DERIVED) |
| b4 | The electron is a vortex, and VP is vortex-pair screening | ASSERTED | `VORTEX_VP_SCOPING.md` estimates this can be checked to about 1% at best. It has not been done |
| b5 | Lattice spacing h = (√3/2)λ_C, hence Q_lat = (2/√3)m_e | ASSERTED | Comes from the mass formula m_e c² = ħc√(j(j+1))/h with j = 1/2 (LT-70 Thm 8.1; `experiments/lattice_theory/scripts/electron_mass_from_lattice.py:6-14`). The same paper, LT-70, also says α is a free matching condition (§4, c1) |

---

## 4. Tier (c): selected, imported, or wrong

Each item gives the documented provenance. Dates come from document headers and git.

**c1. The skeleton was picked as the candidate closest to 1/137 among six.** LT-106, `papers/current/lattice_theory/effective_coupling_constant_theorem.md:19-32` (git afd095c87, 2026-02-20), tabulates six "candidate alpha definitions" at K = 2/π. Their ratios to 1/137 range from 1.16 to 34. "Route D = R₀⁴ is closest to 1/137 among all candidates" (line 32).

- Route A, K/2π ≈ 0.10, is the standard Coulomb-gas coupling of vortices, and it is the one an operator-level duality would suggest.
- Route D's stated meaning was a 4-bond vortex core, exp(−E_core) with E_core = −4 ln R₀ (line 28). That is square-lattice plaquette physics. On diamond the minimal vortex loop is a hexagon, which gives R₀⁶ = 1/1287. The project's own May investigation found exactly this (`ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:57`).
- The power 4 was later reread as the "z = 4 star vertex" of diamond, and the number was kept.
- LT-70 (`electron_photon_coupling_theorem.md:1010-1026`) defines α as e²/(4πħc) built from lattice parameters and concludes that "α is free … a matching condition, not a prediction."

So the corpus holds two incompatible operator definitions, and the one used in the chain was chosen by proximity to the answer. **Label: selected (documented).**

**c2. Evaluating R₀ at 2/π is a category mix.** 2/π is the universal value of the renormalized 2D stiffness. R₀(K) = I₁/I₀(K) is a function of the bare coupling on a single bond. The corpus states the conflation explicitly at `bkt_clr_interplay_theorem.md:713`: "We use only the bare BKT condition K_BKT = 2/π, not the renormalized crossing." That sentence is **WRONG**, because 2/π is the renormalized value. There is no equilibrium XY lattice in which bond coupling 2/π is critical: diamond's critical coupling is 0.77 (a10), square 1.12 and triangular 0.70. **Label: imported.**

**c3. The base π/4 has no consistent derivation.**

- *Origin.* A single-seed L = 8 sweep of the CLR parameter r gave da₁ = +31.8, +27.9, +11.1, −40.0, −5.4, which is non-monotone. Linear interpolation gave K_cross = 0.806, which was matched to 8/π² = 0.8106 (0.57%) (`alpha_137_derivation_master.md:61-74,366-371`; journal `journal/theory/2026-03-01-alpha-137-self-consistent-derivation.md`). With the project's own "0.806 ± 0.01" (`alpha_first_principles_summary.md:50`), the measured base (2/π)/0.806 gives **1/α = 136.6 ± 1.0**. REPRODUCED arithmetic; that error bar is 250 times the 29 ppm.
- *A mundane reading of the "factor 2".* In the FSS runs, K_eq (the mean over alive bonds) ≈ 0.757 and K_bulk ≈ 1.61. Their ratio of 0.47 matches the population fraction n_bulk/n_alive = 373/803 = 0.465 (MEASURED, 3 anchor runs in branch `exp/kbulk-fss-20260903`). "K_cross ≈ K_bulk/2" can therefore be a counting effect rather than sublattice doubling. This is DERIVED and suggestive only: the March sweep used a different protocol.
- *The later "proof".* The base was later redefined as π/z, "proven" as the variance ratio ⟨Δθ²⟩_nn/⟨Δθ²⟩_RG = [1/(zK)]/[1/(πK)] (`da1_kbulk_bkt_theorem.md:155-165`; `paper.tex:718-722,1321`). **WRONG by a factor 2.** For the paper's own weight e^(K cos θ) (`paper.tex:1266`) and Laplacian L = zI − A (`paper.tex:1229`), the harmonic nearest-neighbour variance is 2G_diff/K = 2/(zK), not G_diff/K. Checks:
  - Equipartition gives (K/2)·(zN/2)·⟨Δθ²⟩ = N/2.
  - Explicit pseudo-inverse on diamond gives 0.7839 against 2/(zK) = 0.7854, while the paper's value is 0.3927.
  - MC in the spin-wave regime gives ⟨Δθ²⟩ = 0.03158 at K = 16, against 2/(zK) = 0.03125 and the paper's 1/(zK) = 0.0156 (REPRODUCED, `s2`, `s3`).
  
  The paper's 1/(zK) is the variance for weight e^(2K cos), the "code convention" of `da1_kbulk_bkt_theorem.md:292-298`. That line also claims "K_BKT = 2/π in both" conventions, which is **WRONG**: in the e^(2K cos) convention the stiffness is 2K and the BKT point is K = 1/π. With one consistent convention the ratio is 2π/z = π/2 > 1, and the formula gives 1/α = 89.90 (REPRODUCED). By the paper's own criterion that the base must be below 1 (§13.4, which drops z = 3 for this reason), z = 4 would also be ruled out. The paper's own table contains the correct variance under another name: the "Villain" row 1/(2K) = π/4 at `da1_kbulk_bkt_theorem.md:197` equals 2/(zK) for z = 4.

**c4. The exponent was chosen from a menu.** Table 2.3 of `alpha_137_derivation_master.md:93-100` tries four exponents (1/2, 1/√e, 2/π, 1/φ) and keeps the best (309 ppm). The derivations of 1/√e came afterwards (journal 2026-03-07), together with catalogues of more than 30 candidates (`experiments/lattice_theory/scripts/exponent_derivation.py:242-258`, `sqrt_e_identity_exploration.py:121-139`, `exponent_step5_formalization.py:72-87`). The "endpoint versus trajectory integral" argument (PLM freezing: 137 against 143; `paper.tex:45`) chooses between two forms, which is one bit. **Label: selected.**

**c5. The QED term was matched to the residual.** Journal `2026-03-01-alpha-137-self-consistent-derivation.md:66-75`: "Δn = n_exact − 1/√e ≈ 0.00128 ≈ α/(2π)". I find a required Δn of 0.0012807 against α/2π = 0.0011614, a ratio of 1.10 (REPRODUCED). Putting the term inside the exponent shifts 1/α by +280.6 ppm. Its sign, placement and coefficient are all choices. **Label: selected.**

**c6. The VP layer was fitted step by step.**

- Q_lat comes from b5 and was chosen from a tabulated menu of six scales (`alpha_vacuum_polarization.py:258-265`).
- l = 1 is a convention.
- "(z−1)R₀^z" was presented as a "BREAKTHROUGH" closing 29 ppm to 0.005 ppm. Its own journal says two-loop uncertainties dominate at that level (`journal/theory/2026-03-13-crossover-scale-discovery.md:1-60,100`).
- The layer-2 weight was solved backwards. `journal/theory/2026-03-13-two-vertex-lce-gap-closure.md:72-77` reads: "Wrote two_vertex_lce.py with 10 models (A-J) … Full dumbbell overshoots 130× … Only k_eff/3 = 0.0077 of exits need dressing → ratio ≈ R₀²/12 … matches CODATA to 1.5 ppb". The script states the target first ("CODATA requires c_exact = 2.9859", `two_vertex_lce.py:12`), using the truncated 137.035999 (line 49).
- My check: the required c for 137.035999 is 2.98593, and the LCE gives 2.98583. That is a 0.05 ppb hit on the rounded number, against 0.4 to 1.6 ppb on any actual measurement. **Label: fitted (documented).**

**c7. The two-loop estimate in the corpus is WRONG.** The corpus estimates two-loop VP as 0.048 ppm using the leading-log β-function ratio 3α/4π (`journal/theory/2026-03-13-two-loop-vp-1ppm-limit.md:29-31`). At Q ≈ 0.44 m_e the leading-log regime does not apply. The low-momentum two-loop term is Π₂ = (α/π)²(41/162)(Q²/m²) (Källén–Sabry; the standard coefficient). That makes the ratio to one loop 3.80 α/π, about 0.9%, and gives Δ₂(1/α) = 3.55×10⁻⁵, i.e. **+258 ppb**. DERIVED (standard coefficient), with the size REPRODUCED in `s1` and `s6`. With two-loop running included, the needed c is 2.448, not 2.986. The "convergent LCE" then converges to the wrong number.

**c8. "Within CODATA ±80 ppb" is WRONG.** It appears at `da1_kbulk_bkt_theorem.md:3,23,274,524,730-732` and in the two-vertex journal at line 6. CODATA-2018 and CODATA-2022 give 1/α with a relative uncertainty of 1.5×10⁻¹⁰ (0.15 ppb), about 500 times smaller. Measured against CODATA-2022, the claimed −1.34 ppb is about 9σ. The two best single measurements, Rb-2020 and Cs-2018, themselves differ by 1.17 ppb.

**c9. The g-factor digits are not independent evidence.** g is computed from α through the standard QED series (`alpha_crossover_scale.py:279-296`). d ln g/d ln α = 1.16×10⁻³ (REPRODUCED), so "11.4 matching digits of g" is the same α residual restated. Presenting it as a second prediction is **WRONG** framing.

**c10. "Zero free parameters" is WRONG.** See the count in §6.

---

## 5. How close, quantitatively

### 5.1 Residual ladder against four measured values, in ppb (REPRODUCED, `s1_core_numbers.out`)

| Stage | CODATA-2018 | CODATA-2022 | Rb-2020 | Cs-2018 |
|---|---|---|---|---|
| BKT formula | −28,810 | −28,810 | −28,810 | −28,810 |
| + VP at Q_lat/e | −1,392 | −1,393 | −1,393 | −1,392 |
| c = 3 | +6.1 | +5.4 | +5.2 | +6.4 |
| c₁ | −6.0 | −6.6 | −6.9 | −5.7 |
| c₁ + dumbbell | −0.66 | −1.34 | −1.55 | −0.38 |
| same, with two-loop VP | about +258 | +257.8 | about +258 | about +258 |
| c needed (one-loop) | 2.98721 | 2.98863 | 2.98907 | 2.98663 |

### 5.2 What a derivation of this kind could be expected to reach

The useful comparison is not with the experimental error. It is with the size of the corrections the derivation itself leaves out.

| Neglected or unspecified piece | Effect on 1/α | Label |
|---|---|---|
| Loops beyond the star graph on the actual diamond lattice at K = 2/π (vertex observable measured by MC) | V_lattice/R₀⁴ = 1.133 ± 0.009 (L = 8, 24k sweeps) and 1.122 ± 0.008 (L = 10), so 1/V ≈ 105 instead of 118. That is −11% to −13% (more than 10⁵ ppm), and **opposite in sign** to the formula's dressing of 0.8635. The leading hexagon character-expansion estimate is 1.086 | REPRODUCED (`s7`, `s7b`); hexagon estimate DERIVED |
| Gaussian spin-wave quantities used at K = 2/π, a strongly non-Gaussian point | Gaussian NN coherence exp(−π/8) = 0.675 against the exact 0.303 (tree) and measured 0.3225 (lattice). This is an O(1) error in the inputs to n. 1/α moves 147 ppm per 0.1% change in n, so a 10% error in n is about 1.5% | REPRODUCED (`s1`, `s3`) |
| Factor-2 convention for σ² (σ² = 1 versus 1/2) | n = e^(−1) gives 129.36 (−5.6%) | REPRODUCED |
| Scheme of the "lattice α at Q_match", never specified | Reading α_BKT as MS-bar at μ = Q_match instead of momentum-subtracted gives 136.856 (−1,316 ppm) | REPRODUCED (one-loop formula); DERIVED |
| Two-loop VP | +258 ppb | DERIVED/REPRODUCED |
| UV scale Q_lat | 0.1% change → 56 ppb. Q_lat = m_e (h = λ_C) → −7.1 ppm, needing c = 20 | REPRODUCED (`s1`, `s6`) |

**Conclusion (DERIVED from the table).** The intrinsic accuracy of this kind of derivation, a tree vertex dressed by Gaussian spin-wave factors and matched to QED in an unstated scheme, is between about 0.1% and 10%. The reported 29 ppm is 30 to 3,000 times better than that. The reported 1.5 ppb is 10⁵ to 10⁷ times better. Agreement much tighter than the method's own error budget means one of two things: the target was selected for, or there is an exact identity nobody has found yet. The record (§4) shows selection. There is no exact identity on record. The one model computation available (the lattice vertex) points the wrong way.

---

## 6. How many free choices were available

| # | Stage | Choice | Alternatives on record | Leverage | How chosen |
|---|---|---|---|---|---|
| 1 | Definition of α | R₀⁴ (Route D) | 6 routes A–F, ratios 1.16 to 34 | ×12 to ×34 | Closest to 1/137 (LT-106:32) |
| 2 | Coupling | 2/π (renormalized 2D) | Bare K_c: 1.12 (square), 0.70 (triangular), 0.77 (diamond); 1/π (code convention) | 0.1% in K → 3,617 ppm | Imported |
| 3 | R₀ convention | I₁(K)/I₀(K) | I₁(2K)/I₀(2K) (both used in the corpus) | factor ≈ 10 | Mixed (c3) |
| 4 | Power / lattice | z = 4 | z = 5 → 517; z = 6 → 1906; the 2D square lattice also has z = 4 | integer | Selected |
| 5 | Base | π/4 | Measured 0.790 ± 0.012 (one seed); consistent variance ratio π/2 | 0.1% → 607 ppm | Rounded measurement, later redefined |
| 6 | Exponent | e^(−1/2) | 4 tabulated before the choice, more than 30 after | 0.1% → 147 ppm | Best fit (master §2.3) |
| 7 | QED term | +α/2π inside the exponent | sign, placement, coefficient | 281 ppm | Δn matched to α/2π (journal 03-01:75) |
| 8 | UV scale | (2/√3)m_e | 6 tabulated | 56 ppb per 0.1% | Mass formula b5 |
| 9 | Matching e-folds | l = 1 | b = 2, √2, π give 140.4, 145, 135.6 (`LCE_FRONTIER2_DERIVATION_NOTE.md:101`) | about 1.4% per 0.1 | Convention |
| 10 | VP order / scheme | one loop, on-shell | two loop (+258 ppb); MS-bar (−1,316 ppm) | as shown | Unstated |
| 11 | Crossover form | l = 1 − cV, c = z−1 | c is effectively continuous | 1 ppb per Δc = 0.0021 | "Natural integer" |
| 12 | Layer-2 model | dumbbell, weight R₀²/(z(z−1)), k = z−1, coefficient 1 | 10 models A–J; k = 0..3 scan; the data prefer coefficient 1.12 (`LCE_FRONTIER2_DERIVATION_NOTE.md:38`) | up to 10.6 ppb | Solved backwards from 137.035999 |
| 13 | Target value | 137.035999 / Rb-2020 | CODATA-2018, CODATA-2022, Cs | 1.2 ppb spread | Mixed |

Roughly six discrete choices (rows 1–7) carry the 29 ppm, and five or six more (rows 8–13) carry the ppb.

**Calibration by decoy test** (REPRODUCED, `s4_lookelsewhere.out`). For each menu of formulas, I measured the fraction of decoy targets (1/α log-uniform in [125, 150]) that the menu hits at least as well as it hits the real value.

| Menu | Formulas | Best hit on real α | P(decoy hit ≤ 29 ppm) |
|---|---|---|---|
| M1: recorded path (base π/4, 4 tabulated exponents, QED term on/off) | 8 | 28.8 ppm | 0.005 |
| M2: base π/4, the ~30 tabulated exponents, QED term on/off | 60 | 28.8 ppm | 0.020 |
| M3: base = any simple constant inside the measured window [0.76, 0.82], tabulated exponents, 7 QED placements | 630 | **17.0 ppm** (beats the published formula: n = 1 − π/8, s = +α/4π) | 0.14 |
| M4: modest grammar of simple constants (51 bases × 88 exponents × 7 QED placements) | 31,416 | 4.1 ppm | 0.96 |

- On the VP layer, a menu of 1,134 combinations of (Q_lat, l, small correction) hits 17.8% of decoy targets within 7 ppb, and 4% within 1.5 ppb.
- **Reading.** If only the recorded trials had ever been made, a 29 ppm hit would be roughly a 1-in-50 to 1-in-200 event. That is interesting but not compelling, and it does not count the documented selection of the skeleton itself (c1). With anything like the implicit grammar, the hit carries no evidence.
- The published formula is not even the best member of its own neighbourhood. Examples from `s5_alternatives.out`: (π/4)^(1−π/8+α/4π) gives 17 ppm, (1/φ)^(3/π²+α/2π) gives 4.1 ppm, and (π/4)^((3/8)φ+α/2π) gives 27 ppm.

---

## 7. The single most valuable missing lemma or measurement

**An operator definition of the fine-structure constant inside the model, plus one evaluation of it that does not use the formula.** NOT FOUND in the corpus.

Concretely, this needs:

1. A gauge-invariant observable α_lat of the diamond phase field (CLR-frozen or equilibrium, stated explicitly). The natural candidate is the strength of the long-range interaction between two separated vortex defects in units of ħc, equivalently the Q → 0 residue of the vortex-current correlator.
2. A proof that its tree-level value is R₀(K*)⁴.
3. A non-perturbative evaluation of its dressed value at the operating point, by Monte Carlo or exactly.

Why this, rather than more digits:

- The corpus has two incompatible definitions of α. One is R₀⁴, chosen by proximity (c1). The other is LT-70's e²/(4πħc), where α is free.
- The standard vortex Coulomb-gas coupling (Route A, K/2π ≈ 0.10) is of order 0.1 to 1, not 1/137.
- Until α_lat exists, the formula's precision is a statement about arithmetic, not about the model.
- The one sub-part already testable in the model, the star vertex at K = 2/π, comes out 1.13 times the tree value instead of 0.863 times. A measured α_lat would decide at once whether the dressing (π/4)^0.6078 has any meaning.
- If α_lat came out at 1/137 ± 1% without using the formula, that would be strong evidence. At ±0.1% it would be a discovery. Either result would turn the chain from coincidence into derivation, or end it.

A cheaper first step: repeat my vertex measurement (`s7`) on the CLR-living lattice at its own operating point rather than on equilibrium XY, and see whether the dressing is below 1 there.

---

## 8. Cleanest restatement that can be defended today

> In the XY model, the four-leg star vertex at inverse temperature K = 2/π equals R₀(2/π)⁴ = 1/118.32298 exactly on a tree. Here 2/π is the universal 2D stiffness, imported, and R₀ = I₁/I₀. On the 3D diamond lattice the same vertex measures 1/105 ± 1.
>
> The unique fixed point x* of x = R₀(2/π)⁴ · (π/4)^(e^(−1/2) + x/2π) satisfies 1/x* = 137.0320512 to all digits shown. Existence and uniqueness are proved in Lean. This is 28.8 ppm below 1/α(0). The factors π/4 and e^(−1/2) and the α/2π term were selected by agreement with α, and none of them has a convention-consistent derivation.
>
> The identification of x* with α rests on two assumptions:
>
> - (A) The electromagnetic coupling is this star vertex. No operator derivation exists, and the corpus elsewhere treats α as free.
> - (B) The lattice dresses the vertex by (π/4)^0.6078 = 0.8635. A direct lattice computation finds a dressing of 1.13 instead.
>
> One-loop QED running from Q = 0.4357 m_e to 0 removes the 28.8 ppm. That scale is fitted, not derived, and agreement below 1 ppm does not survive standard two-loop running.

The strongest positive sentence that survives scrutiny is this: *a short closed form built from π, e and the von Mises resultant at the BKT stiffness lands 29 ppm from 1/α, and one-loop running from a scale near m_e has the right sign and size to absorb the remainder.* It should be presented as a numerical observation or conjecture, not as a derivation.

---

## 9. What "very close" means here

Michael's sense that the work was very close is right about the arithmetic and wrong about the derivation. As a number, 28.8 ppm from an unfitted closed form is genuinely tight. It is the kind of coincidence that deserves a careful look, and the program gave it one: the May to August 2026 rigor notes and the Lean ledger already label 2/π as imported, z = 4 as selected, l = 1 as a convention, and the ppb layer as within-scheme.

As a derivation, the distance is not measured in ppm. It is measured in three missing lemmas, all open:

- the operator identification (A);
- the dressing (B), which the one available model check contradicts in sign;
- the matching scheme, which is worth about 10³ ppm on its own.

The CLR does no numerical work anywhere in the α chain. K_BKT enters the CLR protocol nowhere, the corpus's own Lean labels say the bulk CLR repels from 2/π (`Critical.lean:5-9`), and the only CLR-specific step (endpoint versus integral) is a one-bit choice. So the α result neither supports nor needs the CLR. Whether the CLR holds a vortex as a topological knot is a separate question, and it does not stand or fall with α.

---

## Appendix A. Scripts and outputs

All in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_steelman_scratch/`. Each was run with `nice -n 15`, single-threaded, using numpy and the standard library only, and each finished in under 3 minutes.

| Script | Purpose | Output |
|---|---|---|
| `s1_core_numbers.py` | R₀, V, fixed point, exponent and base menus, leverage, VP ladder, c for each target, sensitivities, two-loop size, scheme offset | `s1_core_numbers.out` |
| `s2_green_variance.py` | Diamond Laplacian, G_diff, harmonic variance 2/(zK), the factor-2 error | `s2_green_variance.out` |
| `s3_diamond_xy_mc.py`, `s3b_diamond_kc_refine.py` | Diamond XY Binder crossing (K_c ≈ 0.77), disorder at 2/π, NN cos, spin-wave check | `.out` and `.json` files |
| `s4_lookelsewhere.py`, `s5_alternatives.py` | Decoy calibration of the menus; competing formulas | `s4_lookelsewhere.out`, `s5_alternatives.out` |
| `s6_vp_scheme.py` | Needed c under two-loop VP and alternative Q_lat; r from the K_bulk target | `s6_vp_scheme.out` |
| `s7_vertex_mc.py`, `s7b_vertex_mc_long.py` | Star vertex on the diamond lattice at K = 2/π versus the tree and the hexagon estimate | `s7_vertex_mc.out`, `s7b_vertex_mc_long.out` and `.json` files |
| `s8_spot_checks.py` | Arithmetic spot checks: 1/α from the measured K_cross ± 0.01 (135.53 / 136.56 / 137.59); code-convention R₀_c(2/π) = 0.5349 (V larger by ×9.7); two-loop value | `s8_spot_checks.out` |

## Appendix B. External reference values used (literature, not reproduced)

- CODATA-2018: 1/α = 137.035999084(21).
- CODATA-2022: 137.035999177(21).
- Rb-2020 (LKB): 137.035999206(11).
- Cs-2018 (Berkeley): 137.035999046(27).
- 2D XY bare critical coupling, square lattice: 1.1199(1) (Hasenbusch 2005).
- Universal jump K_R = 2/π (Nelson–Kosterlitz 1977).
- Low-Q two-loop vacuum polarization coefficient 41/162 (Källén–Sabry).
