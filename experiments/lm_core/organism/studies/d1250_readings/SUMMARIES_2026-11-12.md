# npd_defs

Report: /Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_defs.md
Scripts and outputs: /Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_defs/

No version of NPD in the corpus measures nested coupling structure. The canonical instrument and the "deep NPD verified" results give their depth readings on random phases and on networks with no hierarchy at all. A definition that does work exists and is stated exactly in section 7.

1. **The name covers 28 different definitions.** They read five kinds of object: one trajectory across smoothing windows, one phase snapshot on a graph, a cluster count, the coupling spectrum, and an ensemble of resting states. The acronym has five expansions, and a flat network reads 0 in some versions and 1 in others. The law's own factor, D_npd in main.tex:84, is never defined; the metrics appendix at main.tex:314 is empty. MEASURED / NOT FOUND.
2. **The canonical text (Def 1.7) always returns 0.** Its PAS is normalised twice, so it can never reach the 0.5 threshold. Even with that typo fixed, it cannot tell one cluster from two. DERIVED, REPRODUCED.
3. **The canonical instrument (compute_NPD_canon) behaves arbitrarily.**
   - Two locked clusters read 2 only when their phase offset is between 72° and 120°, and 0 otherwise.
   - It reads 0 on every nested phase pattern of a three-level hierarchy.
   - It reads 3 on 151 of 200 random phase states of a sparse graph.
   - The cause: one threshold reused at every level can merge tightly locked clusters only in a window 2ε wide. DERIVED, REPRODUCED.
4. **"Deep NPD verified" does not show nesting.** Its threshold is 0.3 radians, not cosine 0.3. With plasticity switched off, the published protocol still gives depth 2 on the ring (6/6 seeds) and the grid (6/6). The grid's depth 3 appears in only 2/6 seeds with plasticity on. deep_npd_results.json is cut off after the first topology. REPRODUCED, MEASURED.
5. **The spectral versions fail simple tests.**
   - NPD_spec_v3 reads 16 on a plain ring and 12 on a torus.
   - The eigen-ratio version reads a three-level hierarchy as 1.
   - effective_rank, cited as "≈183 mode scales", is highest for the complete graph, so it falls as depth rises.
   - "NPD jumps contribute nothing to the flux integral" is WRONG.

   REPRODUCED, WRONG.
6. **Recommended definitions (section 7).**
   - D_struct reads nested time scales from the coupling matrix. It gives the right depth (0 to 3) on every test case and 0 on 120/120 random graphs, ring, grid and torus. REPRODUCED.
   - D_cont is a graded form of it, for use in the capital.
   - NPD_ms (meter v2) is the best existing definition, but it reads depth 1 on a plain ring and depends on noise level. My proposed fixes for it are untested.

# npd_measured

No NPD rise in the corpus survives a control showing it came from learning: every rise is noise, the random starting state, built-in modules, graph size or a metric cap. A few claims (apr26, the May A1 run, exp135) have no data or only three seeds and cannot be tested.

1. **Canon NPD in the organism is zero by construction.** In the v0.3 registered run, 48 of 41,280 states were nonzero, all equal to 2; 5 of those 48 were native states, none at a learning checkpoint, against 43 in frozen and shuffled controls. QC-1's quotient NPD is 0 at every modular and dense checkpoint. On these all-to-all bodies the instrument can only read 0 or 2. It reads 2 only when the body breaks into 2–4 groups more than 72° apart, which is de-synchronisation. (MEASURED, REPRODUCED, DERIVED; no-split anchor PROVED, `NestedDepth.lean:138`.)
2. **The lattice-theory "deepening" results are noise.** I re-ran the deep-NPD protocol with plasticity off: same maxima over 8 seeds and 4 topologies, and the saved value matches exactly. The "0→1 transition" is the random initial state, which already reads 1. In A9, NPD is 0 at every consolidation and 2–3 in noise pulses, so capital peaks under noise. (REPRODUCED; growth claims WRONG.)
3. **Canon NPD is often high for pure noise.** On 3-D lattices random phases percolate through the gate, giving NPD 3 on 22 of 24 random states (simple cubic). In the z4 grid, NPD is positive 0.8% of the time in ordered states vs 59% in disordered ones. (DERIVED, REPRODUCED, MEASURED.)
4. **The Living Mind "NPD ema" was a capped-metric artifact.** It was capped at 5 until 2026-08-12. The EMA starts at 1.0, and the zero-input and no-living-mind controls end at 4.83–4.97, like full runs. Structureless graphs read the cap. The apr26 1→2→3 trajectory has no data. (MEASURED, REPRODUCED; NOT FOUND.)
5. **NPD_ms tracks built-in modules and plasticity, not learning.** Frozen ≈ native in modular bodies; outcome-shuffled ≥ native elsewhere; it falls with learning in v0.5 (1.4 → 0). (MEASURED, REPRODUCED.)
6. **Imposed depth did not help, and learning dissolved structure.** Imprinting NPD 1 → 2 → 3 left memory unchanged and lowered routing d′ (1.05 → 0.79). In QC-1, what rose with learning was effective rank, toward the structureless maximum. (MEASURED.)

Files are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/`:
- `npd_measured.md`, the full report
- `npd_measured/scripts/`, scripts s01–s16, with each output beside them as `npd_measured/sNN_*.out`

# npd_lean

Report: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_lean.md`. Scratch files are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_lean/`.

1. **No Lean theorem says nested depth rises under learning.** `npd` (`NestedDepth.lean:198`) is a recursion over component counts. Its theorems cover the gate, splits and cuts, `npd ≤ n`, `npd = 0 ⟺ top level does not split`, and the shatter defect with its repair (`NestedDepthProgress`). In the capital files, "depth" is a supplied number: a level index, a field or a rank. In `OscillatoryStructuralCapitalGrowth.lean:79-98` the capital law also takes energy non-increase as a hypothesis. PROVED, by reading the statements.
2. **The canon's growth chain breaks at Lemma B1** (`04_npd_spectral_theorem.md:136-195`). Taking the lemma's own bounds as equalities, K_in/K_out goes 1 → 1.87 → 1.00 while both stay below K_max. The proof compares absolute growth rates where it needs relative ones. Lemma B3's proof is also invalid: a monotone lower bound does not make the gap monotone. WRONG (DERIVED and REPRODUCED).
3. **Prop 4.2 counts a merge as a depth increase; in its two-cluster case the merge lowers canonical depth.** In Lean, canonical depth goes 2 → 1 (scratch `merge_lowers_canon_depth`). On the instrument, two cliques read 2 → 0. Canon Cor 7.3 (NPD = m − 1) is also WRONG. REFUTED (scratch PROVED, REPRODUCED).
4. **Canonical NPD obeys neither the log bound nor threshold monotonicity.** A zigzag phase chain reads N − 2 (62 at N = 64), against the log₂N bound claimed at `05:271`. Raising the threshold from 0.5 to 0.7 drops it from 14 to 1. The halving clause of Lemma 1.8 does hold (scratch `npd_le_log_of_halving`). REPRODUCED and PROVED.
5. **Lean `npd` matches only the canon instrument's PAS-free control flow.** It upper-bounds that instrument (0 violations in 4000 random trials, REPRODUCED). It does not formalize the coarsening geometry. Meter v2's NPD_ms, Rust `npd.rs`, canon Def 3.3 and the deep-NPD script are all different objects. The deep-NPD result file is truncated after its first topology (MEASURED, data NOT FOUND for 6 of 7 rows).
6. **The phase-snapshot NPD cannot carry a growth theorem.** A synchronized snapshot has depth 0 whatever the couplings (scratch `npd_zero_of_synchronized`, PROVED). It falls to 0 under the learning flow (MEASURED and REPRODUCED).
7. **A provable target exists, but learning copies depth from the inputs rather than creating it.** Under linear Hebbian learning on tree-structured input correlations, each tree level appears exactly as a component partition of the coupling field. Its threshold window widens strictly with training, and no partition outside the tree ever appears. Kernel pieces (`splits_affine`, `reachable_iff_same_block`, `hebbB_strictMono`) are PROVED in scratch. The spectral and thermal readouts carry the same tree (DERIVED; spot-checked numerically, REPRODUCED).

# alpha_chain

I've written the full report: /Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_chain.md. My scripts and their outputs are in /Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_chain/ (`chain.py`, `gaussian_variance.py`, `square_green_fft.py`, `versions_extra.py`, `bethe_check.py`, each with an `_output.txt`).

The published arithmetic is correct, but it is not a derivation. The final number has 13 inputs that are not derived; 6 already for the 29 ppm intermediate value. At least 7 of the 13 were set after computing the value needed to match α.

1. **REPRODUCED:** I re-ran the whole chain at 60 digits and get 1/α_BKT = 137.0320512 and 1/α = 137.0359989935, matching the paper. **PROVED** (Lean, `R0Interval.lean`): R₀(2/π) and 1/R₀⁴ ∈ (118.1, 118.6).
2. **WRONG, REPRODUCED:** "within CODATA ±80 ppb" misreads the uncertainty by a factor of 1,000. The cited Rb value has 81 parts per trillion, as the paper's own bibliography title says. The final value is −19σ from Rb, −4.3σ from CODATA-2018, −8.7σ from CODATA-2022, −11.5σ from α via the electron g−2, and −1.9σ from Cs. No audit in the corpus caught this.
3. **WRONG, REPRODUCED three ways:** the step labelled "PROVEN", base = π/z, has a factor-2 error. It uses the nearest-neighbour variance 1/(zK); done consistently it is 2/(zK), so the base is π/2 and the formula gives 1/α ≈ 90. The π/4 actually comes from one measurement (0.806, single seed, L=8) matched to 8/π².
4. **FITTED/CHOSEN, per the corpus's own journals:** each precision step was named after the needed value was known: R₀⁴ (from 6 candidates), the exponent 1/√e (from a menu, later 15 candidates), the α/2π term (a 10% match), c = z−1, and the weight R₀²/12.
5. **DERIVED/REPRODUCED:** standard two-loop vacuum polarisation, which the paper leaves out, is about +260 ppb (the corpus's own estimate is +50 ppb). Either way it is 30–170 times the claimed 1.5 ppb residual.
6. **WRONG:**
   - The convergence table mixes signs and reference values; against Rb the ladder is +5.2 → −6.9 → −1.5 ppb, so it does not shrink monotonically.
   - The Monte Carlo figure caption says the data confirm V = R₀⁴. The data (MEASURED) show 1.9 × R₀⁴, and K = 2/π is in the disordered phase of the real diamond lattice.
7. **Not independent:** the "11.4 matching digits in g" only restates the α residual. Even with CODATA's α, the corpus's QED series misses the measured g−2 by 28 standard deviations.

# alpha_audits

I've written the report at `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_audits.md`. It has a dated timeline from March to November 2026, the open list split into fatal, gaps and answered, and what Lean actually proves. My scripts and outputs are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_audits/`; I read no organism runs, d1235 or d1244.

The short version: the number is close and the derivation is not. Only the 118.32 skeleton is exact, and it is 14% off.

1. **Only the skeleton is exact.** 1/R0(2/π)^4 = 118.323, and Lean proves it lies between 118.1 and 118.6 (`R0Interval.lean:332`). Everything that moves 118 to 137.036 is a choice: the base π/4, the exponent 1/√e, the shell width l = 1, the α/2π term inside the exponent, the cutoff Q_lat and the coefficient c. The program's own May 2026 work proved l = 1 cannot be derived. **PROVED** (skeleton) / **MEASURED** (the no-go).
2. **New: the "PROVEN, K cancels" step base = π/z has a factor-of-2 error.** It sets half the nearest-neighbour phase variance, 1/(zK), against the full per-e-fold variance. With matching conventions the ratio is 2π/z, and the formula then gives 1/α = 89.9. The corpus noticed this in March 2026 and kept the convention that gives 137 (`kbulk_derivation.py:472`, "WAIT…"). It also undermines K_bulk = z·K_BKT² and the z ≥ 4 floor used for z selection. **REPRODUCED**.
3. **The 1.5 ppb claim cannot stand as written.** **REPRODUCED**.
   - The paper quotes Morel 2020's uncertainty 1000× too large.
   - Its table mixes two anchors and two sign conventions.
   - The dumbbell coefficient was judged against a 9-digit truncation, 137.035999.
   - Against the measurements the prediction is −19σ from Morel 2020 and −8.7σ from CODATA 2022.
   - Switching between plausible definitions of the cutoff Q_lat moves the answer by several to tens of ppm.
4. **R0(2/π) is not the bond correlation of any lattice the chain names.** Metropolis runs give 0.367 (2D at K = 2/π), 0.7225 (2D at the critical coupling) and 0.323 (3D diamond at 2/π), against 0.303. The chain also needs a thermal regime for the "2" and for σ², and a frozen one for "endpoint evaluation". Raised as fatal on 2026-09-22; never answered. **REPRODUCED** / **DERIVED**.
5. **Nothing from the CLR enters the α number.** The formula uses only 2/π, z = 4 and the structural choices. The CLR only justifies sitting at 2/π: the single-λ self-tuning claim was refuted on 2026-05-30. EXP-LT-218 found K_bulk ≈ 16/π² to be a consequence of the r the program picked. **MEASURED**.
6. **Most of what the audits found wrong is still unfixed in the text.** The 2026-06-20 label fixes reached paper.tex only. Unrepaired at HEAD:
   - the five September errata;
   - the May errata;
   - "CLR selects BKT: PROVEN";
   - the Morel misquote;
   - "zero free parameters" and "1.5 ppb" on the explorable site and in CURRENT_STATE.md.

   **MEASURED**.

# alpha_steelman

Report: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_steelman.md`. My scripts and outputs are in `alpha_steelman_scratch/` beside it.

The strongest honest case is that the number is real and tight, but it is not a derivation. Only one factor is derived (the tree identity), and the one model check I could run on the actual lattice goes the wrong way.

1. **The number is real (REPRODUCED; existence and uniqueness PROVED in Lean, `AlphaReadout.lean` on branch `agent/alpha-readout`).** The formula R₀(2/π)⁴·(π/4)^(e^(−1/2)+α/2π) gives 1/α = 137.0320512, which is 28.8 ppm below the measured value.

2. **Three of the factors were chosen to fit (traced in the journals).** The R₀⁴ term itself was picked as the closest of six candidate definitions of α. The base π/4, the exponent 1/√e and the α/2π term were each chosen because they matched α. Separately, the "proof" of the base is WRONG by a factor of 2. I confirmed this with the explicit Laplacian and a Monte Carlo run (REPRODUCED). With consistent conventions the base is π/2, which gives 1/α = 89.9.

3. **The lattice pushes the result the wrong way (REPRODUCED).** On the real diamond lattice at K = 2/π, the four-leg vertex comes out 1.13 ± 0.01 times its tree value. The formula assumes a factor of 0.863 instead. K = 2/π is also not a critical point of this lattice: I find the diamond critical coupling at about 0.77.

4. **The ppb layer is a fit (traced in the journal).** The final correction's weight was solved backwards from the rounded value 137.035999. Adding the standard two-loop correction, which the papers leave out, adds +258 ppb to every rung (DERIVED, size REPRODUCED). The papers' "within CODATA ±80 ppb" is WRONG: CODATA's uncertainty is 0.15 ppb.

5. **How close it is, against what the method could achieve (REPRODUCED/DERIVED).** The approximations the derivation itself leaves out are worth about 0.1% to 10%. The scheme question alone is worth about 1300 ppm. A 29 ppm agreement is far better than that budget allows, which points to selection. On the recorded menus alone, a 29 ppm hit would be about a 1-in-50 to 1-in-200 chance. Under a modest grammar of simple constants, nearly any target number can be hit that closely.

6. **Most valuable missing piece (NOT FOUND).** The model needs its own definition of α as a measurable quantity, evaluated once without using the formula. The papers currently hold two incompatible definitions.

**Defensible restatement:** the fixed point is 1/137.0320512, 28.8 ppm from α. Only its first factor, 1/118.323 on the tree, is derived. Calling it α assumes (A) that the electromagnetic coupling is this vertex, and (B) that the lattice dresses it by 0.863, a factor the measurement contradicts.

# alpha_lookelsewhere

**Report:** `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_lookelsewhere.md`
Scripts and outputs are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_lookelsewhere/`. The family definitions were timestamped before any enumeration ran.

The alpha formula's agreement is what searching formulas of this size produces, and the ppb digits were fitted to the target.

1. **The 29 ppm core is fully explained by search (REPRODUCED).** The core is R₀(2/π)⁴·(π/4)^{1/√e+α/2π}, giving 1/α = 137.032051, −28.8 ppm. In a family with the same template, building blocks and complexity (about 10⁶ members), a random target gets 1.7 formulas this close on average, and 82% of targets get at least one. At the real target, R₀(1/e)²(1/√e)^{3+α/2π} lands at −3.8 ppm and R₀(1/√2)⁴(1/√e)^{π/3} at −19.9 ppm.
2. **Only the narrowest menu leaves any surprise (REPRODUCED; history MEASURED).** Restricting to the 1,512 options the corpus itself named, the chance of a hit is 1–3%. The dated journals show a wider real search. Two different "zero free parameter" formulas were announced six days apart (+137 ppm, then −28.8 ppm). The base and exponent were picked by fit and explained afterwards. The Schwinger term was added to match a residual to 2%.
3. **The ppb closure adds no evidence (REPRODUCED).** Reaching 1.55 ppb only requires tuning one coefficient c to about 0.1%. The scale, the 3R₀⁴ correction and the final weight were each chosen after seeing the residual. The weight R₀²/12 was solved from the target and named afterwards (`two_vertex_lce.py:975-984`). A 180-item menu of similar weights gives about 19 chance hits within 1.55 ppb.
4. **The published precision claims are wrong (WRONG).**
   - "±80 ppb" misreads the uncertainty of 137.035999206(11), which is 81 ppt (`paper.tex:1157`). The residual is about 19σ from that measurement.
   - The convergence table mixes targets and sign conventions.
   - The fit lands 0.048 ppb from the rounded 137.035999, against 0.38–1.55 ppb from the actual measurements.
5. **The g-factor is not a second prediction (WRONG).** The "11.4 digits of g" are computed from α; plugging in 1/137.035999 gives the same 11.44.
6. **A simpler closure does better (REPRODUCED).** Using l = 1 − R₀/12 gives +0.28 ppb vs Rb 2020 and +0.49 ppb vs CODATA 2022. The published closure gives −1.55 and −1.34 ppb.
7. **What would change the verdict (DERIVED).** A second constant predicted with no new choices and registered before comparison, or a next-layer correction whose sign and size are fixed in advance (for example, one that takes a side in the Cs–Rb disagreement).

The Lean library proves R₀(2/π) = 0.3032 and 1/R₀⁴ = 118.32 (PROVED). These are 16% from 1/137.

# vortex_map

I found no run in which the CLR holds a vortex as a topological knot that fixed uniform couplings could not hold. The one direct test in the corpus lost its vortex, and with fixed uniform couplings the same vortex survives.

Report: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_map.md`. My scripts and outputs are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_map/`.

1. **The direct test lost the vortex.** EXP-LT-195 Protocol E2 is the one run with phases free, couplings adapting, nothing pinned and no drive. Its only 20,000-sweep file (`CL/out/coupled_vortex_skyrmion_E2_L12_s42.json`) loses the vortex by about sweep 2,800. The journal and registry say "VORTEX_STABLE". I replicated it and added the missing control: the vortex dies under the CLR and survives with fixed uniform couplings (L = 12, 2 of 2 seeds). **MEASURED + REPRODUCED**; the journal claim is **WRONG**.
2. **The CLR "holds" a vortex only by pinning it in holes it cuts.** K = 0 is an exact fixed point of the CLR because R₀(0) = 0, and dead bonds act as vacancies that pin vortices.
   - On a 2D free-phase pair, η = 1 annihilates faster than fixed couplings (750 vs 1,100 steps), and lifetime grows roughly as 1/η.
   - A fixed lattice with the same bonds removed by hand holds the pair in 3 of 3 seeds. **REPRODUCED.**
3. **Best evidence FOR is a Foundation scratch run.** In the driven-lattice test (branch `claude/driven-lattice`, 2026-09-29), the CLR arm keeps 5.3 vortices after the drive stops and the fixed arm keeps 0. It has one seed and no "same holes" control. **MEASURED.**
4. **The Shannon/Fiedler term works against holding.** It revives the dead core bonds (106 of 108 in LT-174, on frozen phases). With free phases it delays annihilation but never prevents it. **MEASURED + REPRODUCED.**
5. **Almost every "electron" run froze or drove the phases.** About 30 scripts freeze them, including LT-174/177/179/180. D9 and the Rust hydrogen/proton binaries impose the winding with a frequency drive, and all the Rust binaries use fixed uniform phase coupling (`proton_mass.rs:8-11`: "No CLR operates on the phase coupling K"). The alpha paper's "not hand-seeded, random phases" contradicts its own script, which seeds the vortex phases; its log shows the vortex lost at L = 6 and 71% of bonds dead at L = 10. **WRONG.**
6. **"Knot" is NOT FOUND as a simulated object.** No code computes a Hopf invariant or linking number. The gauge-skyrmion "survives 20k sweeps" claim rests on a coupling-deficit number; that file's own verdict is SKYRMION_DISSIPATED and it records no topological charge. **MEASURED.**

The earlier quick pass is mostly right. It missed E2, the vacancy mechanism and the Foundation runs, and wrongly lists the LT-105/174/177 outputs as missing; they are in the archive folder that `CL/out` links to.

# vortex_math

The full report is at `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_math.md`. The scripts and their outputs are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_math/`. No repository was changed and no organism run was made.

**Summary.** In two dimensions the electron-as-vortex picture is real and exact. It does not carry over to the 3D electron. The CLR pins a vortex; it does not hold it as a knot.

1. **2D vortices are exact charges (DERIVED, REPRODUCED).** A 2D phase vortex is an exact charge of a dual U(1) field. The dual field is E = K ẑ×∇θ, and Gauss's law gives charge q = 2πK·n. Charges attract logarithmically, which is the 2D Coulomb law (fitted slope 6.07 against 2πK = 6.28). The corpus never writes this duality down. It uses A = −∇θ, which is pure gauge, and its "transverse photon" built from A is identically zero (WRONG).
2. **In 3D there is no point charge or 1/r law (DERIVED, REPRODUCED).** A U(1) phase has no point defects in 3D (π₂(S¹)=0). Vortex rings interact as dipoles, falling as 1/d³ (fitted exponent −2.86). A ring's energy grows as perimeter × log size (fitted slope 3.02 against π), so it has no fixed size and no rest mass.
3. **Spin, statistics and g = 2 do not come from the vortex.**
   - Spin ½ comes from choosing SU(2) wavefunctions for a separate frame rotor (ASSERTED). The free-energy "selection" argument for that choice is WRONG.
   - The fermion argument applies the spin–statistics theorem outside its scope (WRONG).
   - g = 2 belongs to a graphene-like band fermion (DERIVED). The vortex "g" of LT-179 equals 2 by definition (WRONG as a g-factor).
4. **`vD_sq_ge_third` (PROVED, `DiracVelocity.lean:74`).** It is a four-weight mean inequality. It rules out g > 2 only from static, mean-preserving reweighting of the four diamond hoppings. It leaves open:
   - overall scale, which is what produced the earlier "paramagnetic BKT window";
   - hoppings that vary in space;
   - fluctuation corrections;
   - the vertex formula itself, which is carried, not proved.
5. **The CLR digs a hole; it does not tie a knot (REPRODUCED).**
   - With couplings frozen, the dead core pins the vortex behind a barrier of about 4.6 to 6 times the bulk coupling.
   - The CLR rule also has fixed points where the whole winding sits on a strip of dead bonds and the phase field is flat. On a 26 × 26 lattice these score lower on the CLR's own potential than the pinned vortex.
6. **None of the "Skyrmion" numbers is a topological charge (REPRODUCED).**
   - The D9 density cancels at leading order because orientation signs are missing. A true degree-one hedgehog scores about 0, and random frames score 5× the reported "Skyrmion".
   - With the signs restored, the hedgehog scores about 1 and the D9 state 0.07.
   - LT-195's "330" is a coherence-capital deficit. The "Skyrme term" has the destabilising sign (DERIVED).
7. **Bare K = 2/π is a dense vortex plasma, not the BKT point (REPRODUCED).** The stiffness is about zero there. The real transition is at bare K ≈ 1.05 to 1.12, in line with the Foundation's own [H-STIFF] note.

# vortex_test

Report: /Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_test.md (scripts, raw JSON, snapshots and the pre-run plan are in /Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_test/).

Main findings (2D square lattice, L = 48, seamless vortex pair 16 apart; exploratory):

1. **The live coupling rule does not hold a vortex pair in 2D.** I ran 69 adaptive runs with no prepared core, in conditions where frozen couplings let the pair annihilate. None held it. Fast adaptation (η = 1) mostly sped annihilation, to 0.3–0.8× the frozen time. Slow adaptation (η = 0.02, the corpus's coupled rate) slowed it 1.6–6.2× at T = 0.05 and had no effect at T = 0.2. REPRODUCED.
2. **A frozen dead core holds the pair (16/16), but the running rule releases it.** At η = 1 it releases as fast as with no prepared core; at η = 0.02 it delays about 10×, then releases. This is static pinning, which any frozen weak spot gives. Plain Hebbian learning matched the CLR in every cell. REPRODUCED.
3. **The rule cuts the core open instead of knotting it.** Under live dynamics each core becomes two opposite dead bonds carrying about ±π each. A pair has zero net winding, so topology never forbids annihilation. REPRODUCED + DERIVED.
4. **The corpus's "dead core" and "disconnected graph" figures (LT-174, LT-105) come from seams in its starting phase fields.** I reproduced LT-174's 108 dead bonds and λ2 ≈ 0 exactly. 86 of those bonds lie more than 3 sites from the cores, and the field holds 8 vortices, not 2. A seamless field has 8 dead bonds, all at the cores. LT-105's diamond field: about 95% of its "irreducible" dead bonds lie off the vortex lines. Numbers REPRODUCED; their reading as a property of the vortex is WRONG.
5. **The Fiedler term never engages its "bridge" regime in a seamless field.** The graph never disconnects (λ2 ≥ 0.034). The term props core bonds at K ≈ 0.2–0.3 and slows annihilation 1.0–1.55× relative to the rule without it. REPRODUCED.
6. **At r = 4.5 (the corpus's "BKT window") with noise T = 0.2, every bond dies (Shannon-only CLR).** About 780 thermal vortices appear; Hebbian survives. REPRODUCED + DERIVED.
7. **The survival line (cos > 4/r) is only partly in Lean.** Existence and uniqueness are proved (BesselTuran.lean:349). The "no fixed point below the line" half is not a named theorem anywhere, and CLRBondCollapse is not in any worktree or git history (NOT FOUND).

Not tested: 3D vortex lines, where the corpus actually places its claim, and the random-start protocol. The preregistration draft in §8 covers both.

I read "at most 12 runs" as 12 script runs under 3 minutes each. They contained 207 short simulations, about 7 CPU-minutes in total. If you meant 12 simulations, I went over.

# vortex_literature

Report: /Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_literature.md
Scripts and outputs: /Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_literature/

1. **No vortex, knot or soliton model of the electron works in the published literature.** Kelvin's vortex atoms, Williamson and van der Mark, Faddeev–Niemi/Hopf, Skyrme and Hestenes each get part of it: stability, spin 1/2 by Finkelstein–Rubinstein, or g = 2. None gets the charge, the mass, the g−2 anomaly series, and pointlike scattering below 2.8×10⁻¹⁹ m together (sourced). A U(1) phase vortex alone cannot carry spin 1/2 or a Coulomb charge (DERIVED, standard).

2. **I found no study of Hebbian couplings acting on lattice vortices** (NOT FOUND). Vacancies are known to pin vortices and lower their energy (MEASURED/PROVED, Wysin 2005; Kapikranian 2010). The corpus CLR keeps a bond only if cos Δθ > 2/r, so it cuts core bonds and digs its own vacancy (DERIVED + REPRODUCED). That pins the vortex as winding round a hole, which is π₁ protection, not a knot. In 3D a carved tube could protect a real knot; that is untested.

3. **The bipartite CLR does not settle at K_BKT** (REPRODUCED). K_BKT is its unstable fixed point and bonds run to about 5.70, so emergent_clr.md:119 is WRONG.

4. **2/π is the renormalised stiffness at the BKT point, not the bare coupling.** The bare value on the square lattice is 1.1199, and 3D has no BKT transition (sourced). So bkt_clr_interplay_theorem.md:713 and da1_kbulk_bkt_theorem.md:588-589 are WRONG. I found no published link between 2/π or 16/π² and α (NOT FOUND).

5. **The alpha formula is no closer than old numerology** (REPRODUCED):

   | Formula | Gap to CODATA 2022 |
   |---|---|
   | Rosen 1976 | 26 ppm |
   | Corpus BKT formula | 28.8 ppm |
   | Gilson (29/π formula) | 4.4 ppb |
   | Corpus value after the crossover step | 6.0 ppb (39σ off) |

   da1:524's "±80 ppb CODATA uncertainty" is WRONG (actual 0.15 ppb). The "g-factor digits" score only restates α's accuracy. At least one step was picked by comparison with 137.036 (da1:518, ASSERTED as a derivation).

6. **NPD's construction is already in print.** Counting gap-separated Laplacian tiers is Arenas et al. 2006, resting on Simon–Ando and spectral coarse-graining (sourced). Markov stability and the Laplacian RG offer threshold-free versions and null-model controls NPD should adopt.

# rung128

The 128-back rung is ready for the lead to review and commit. The draft entry, driver, judge and notes are written, and the driver has not been started. No organism was run and no repository was touched. Nothing under `d1235` or `d1244` was opened. Nobody has reviewed any of it.

Report: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/rung128.md`. The files (`PREREG_DRAFT.md`, `run_128.sh`, `judge_128.py`, `run_probe.py`, `fcxp0ks_r128.json`, `NOTES.md`) are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/rung128/`.

Key findings, with evidence labels:

1. **The three predictions check out, and the old fit's interval at 128 back is new.** REPRODUCED / DERIVED.
   - **Old fit:** 0.647 [0.493, 0.802]. My method reproduces 11.215's committed 64-back interval [0.730, 0.899] exactly. The task's 0.646 came from a rounded fit constant.
   - **Power law refitted on 16-64 back:** 0.840, as reported. The draft keeps the reported interval [0.749, 0.916]; my resampling gave [0.749, 0.922].
   - **Band model:** 0.861, 0.814 and 0.902 for its three variants, exactly as reported.

2. **Accuracy alone cannot tell the models apart.** DERIVED.
   - The power law, logarithmic, saturating and band forms predict 0.84-0.88, with overlapping intervals.
   - The only mechanism-specific test is band 5's context share exceeding band 4's at 96 per combination. At 64 back the order was reversed: 0.0426 against 0.0239 (MEASURED; the judge reproduces both digits from the saved traces).

3. **The LAW tier is weak at the top.** DERIVED. The 64-back cell's own mean (0.9158) sits inside the refitted law's interval. A 128-back cell that costs nothing over 64 back would earn the tier about half the time. NOTES offers an optional line on the 64→128 step that would close most of this gap.

4. **Cost.** MEASURED inputs, DERIVED scaling. About 22.4 h per run and about 181 worker-hours in all. Memory peaked near 0.2 GB in a measured stand-in; a whole process is likely under 0.5 GB.

5. **The smoke needed a workaround.** DERIVED. A full-size 128-back smoke takes about 8 h, so a small wrapper cuts the evaluation to one trial per combination, about 35 min. It is new code, tested only against a fake module.

6. **The design departs from the 2026-11-10 seeds ruling,** which made one path per seed and more seeds the default (MEASURED). The draft states the reason. As built, wear is forecast at 23-27% of searches accepting nothing, a confound the two lever runs can only show if large.

The judge met all 49 expectations on stand-ins, and the driver's check mode passed or stopped correctly. Not tested, because they need an organism: the bit-identity runs, the smoke itself and any 128-back numbers.

# npd_plan

The report is at `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_plan.md`. Scripts and outputs are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_plan/`. Nothing was edited in any repository, no organism was run, and `foundation-runs/d1235` and `d1244` were not opened.

Main findings:

1. **D_tree passes every planted test in the organism's own format.** It is the depth of the tree of reproducible, separated, branching clusters in the coupling between homes. It reads 0 for identical homes, random or birth-like homes, rings, tori and every bond-shuffle null. It reads 1 for flat modules and 2, 3 and 4 for planted trees of those depths at R = 1.5. The results are shown across R from 1.5 to 4, with a graded form. REPRODUCED.
2. **D_spec, the spectral alternative, cannot read this organism.** It reads 0 when modules sit among unclustered single homes. In dense hierarchies the inner levels are not separated in relaxation rate. It reads 0 in keys and body in 20 of 20 organisms. REPRODUCED, DERIVED.
3. **The organism has one level of modules, and learning made it.** Across 20 saved organisms (1 to 64 back), D_tree is 0 at birth in all 20 and at least 1 in keys, answers, body and rows in all 20 trained ones. The null reads 0 in 598 of 600 draws. MEASURED, REPRODUCED.
4. **A second nested level is present only weakly.** In the context rows, each class splits by target, with a target part of 1.4–7.7% of row power that repeats across independent halves of the homes. It counts at R = 1.5 but mostly not at R = 3. Most of the within-family structure in the keys is a precision gradient that follows the key-wear law. The branching rule that removes it was added after the organisms were read, so these 20 are a development set. REPRODUCED.
5. **Depth does not grow with context depth.** Context rows read 1.71, 1.55 and 1.72 at 16, 24 and 32 back. The bell bands act as an address in time, not a nesting. REPRODUCED.
6. **Growth with training is only a lead.** The rows' graded depth rose in 3 of 3 seed-matched pairs, by 0.14–0.36, which is no more than the run-to-run spread. REPRODUCED.

**Recommendation:** add no depth factor to the one-function law yet, because the robust depth is 1 everywhere. If "complexity" is wanted, D_tree_cont (D_tree's graded form) should carry it, labelled as depth copied from the world. Section 7 has the preregistration draft for a census of all saved organisms.

# alpha_vortex_synthesis

The synthesis is written. It reads all eight reports and the earlier quick pass; where they disagreed or a claim mattered, I checked the corpus file, Lean file or data myself. I also ran one small script, `synth_checks.py` (output in `synth_checks.out`).

Report: /Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_vortex_synthesis.md
Scratch: /Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_vortex_synthesis/

1. **Alpha is close as a number, not as a derivation.** The fixed-point formula gives 1/α = 137.0320512, 28.8 ppm low (REPRODUCED). Only the skeleton 1/R₀(2/π)⁴ = 118.32 is derived (PROVED, `R0Interval.lean:332`), and it is 13.7% off. 13 inputs are not derived; 6 already carry the 29 ppm.
2. **The step labelled PROVEN, base = π/z, is WRONG by a factor of 2.** The consistent ratio is 2π/z, which gives 1/α = 89.9 (REPRODUCED by four independent scripts, mine included).
3. **The ppb claim fails on three counts (WRONG / REPRODUCED).**
   - Morel's uncertainty is misread ×1000: the final value is −19σ from Rb and −8.7σ from CODATA 2022. The 2026-09-22 Foundation review (B_physics.md) flagged this; the paper was never fixed.
   - The last weight was solved backwards from the truncated value 137.035999.
   - Two-loop vacuum polarisation, left out, adds about +0.25 ppm.
4. **Chance explains most of the 29 ppm.** For the family of formulas that mirrors how it was actually found, a hit this close is about a 1-in-7 event (REPRODUCED, worth under 3 bits). It is 1-in-35 to 1-in-200 only if the written menus were the whole search, which the dated journals contradict.
5. **No run shows the CLR holding a vortex beyond what a frozen hole of the same shape does (MEASURED + REPRODUCED).** The corpus's one direct test, E2, says VORTEX_DISSIPATED in its stored file (winding 0 from sweep 2,800), while its journal says it survived. The live rule cuts the core, carries the hole with the vortex, and lets pairs slide together along dead bonds.
6. **"Knot" was never computed (NOT FOUND), and none of the "Skyrmion" numbers is a topological charge (REPRODUCED).**
7. **Real routes remain.** One is a winding round a hole the rule cuts; `SelfWritingRing.lean` proves the ring version (PROVED, toy). The other is a winding stored as bond twists (one seed, MEASURED). Lean shows such a stored vortex is a memory, not a new charge (PROVED). The 3D versions, knotted or linked loops, are untested; the report's research plan says how to test them.
