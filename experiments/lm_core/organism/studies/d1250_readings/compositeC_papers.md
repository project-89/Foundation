# Composite capital C = I_phase x rho: worklist for the paper pass

Worker report, 2026-11-11. Read-only sweep of the parent corpus
`/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice` (called PARENT below)
against the Lean library in `/Users/parzival/workspace/foundation-lean-integrate2` (called FND below, head bbc80ba55).
Nothing in any repository was edited. Scratch files: `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/compositeC_papers/`
(`hits.txt`, `current_lines.txt`, `checks.py`, `checks_output.txt`). Literature not searched. `foundation-runs/d1235` not touched.

Status words used below:

| word | meaning here |
|---|---|
| PROVED | a Lean theorem in FND says it, file:line given |
| MEASURED | a saved result file in PARENT says it, and I read the file |
| DERIVED | follows by a short argument I give (mine unless a file is named); not Lean |
| ASSUMED | the statement is a premise of the result that claims it |
| CIRCULAR | the "proof" cites its own conclusion as a hypothesis |
| ASSERTED | stated as a result with no proof or data in the file |
| WRONG | the argument given is invalid, or a Lean theorem / my check contradicts it |
| MISATTRIBUTED | the cited source does not contain the claim |

---

## 1. What is actually known about the product C and its ascent law

| fact | status | where |
|---|---|---|
| C = I_phase x rho is a definition; rho = N_active x Kbar x B_fb x (1 + beta_npd NPD) | definition | PARENT `papers/current/lattice_theory/canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:166,186-188`; FND `Capital.lean:36` |
| Product rule dC/dt = I' rho + I rho' | PROVED | FND `Capital.lean:50` (`capital_deriv`) |
| Bound C <= I_max rho_max (so a fixed positive rate cannot last forever) | PROVED | FND `Capital.lean:61` (`capital_le_of_le`) |
| Sufficient conditions: both sector rates >= 0, or structural term compensates | PROVED (algebra only) | FND `UniversalCoherenceProduction.lean:185,200` |
| Positive capital does not force dC/dt >= 0 (I = 1 - t, rho = 1) | PROVED counterexample | FND `UniversalCoherenceProduction.lean:215` |
| Raising NPD alone does not force capital growth | PROVED counterexample | FND `OscillatoryStructuralCapitalGrowth.lean:223` |
| Full coherence implies no split (so NPD contributes 0 at full sync) | PROVED | FND `NestedDepth.lean:138` |
| Most that is proved for the product: PAS half ascends under exact rank-one Kuramoto flow; the product then ascends ONLY with "rho >= 0 and nondecreasing" supplied as a premise | PROVED (conditional) | FND `UniversalCoherenceProduction.lean:379,404` (`pasCapital_deriv_nonneg_of_kuramotoFlow`, `pasCapital_monotone_of_kuramotoFlow`) |
| Canon Thm 7.1 (the ascent theorem) | CIRCULAR: proof step 1 "Item (1) is exactly assumption (A10.2)", and A10.2 assumes I(t) = dC/dt >= delta_+ | PARENT LT-01 `:720,740`; recorded in FND `Ascent.lean:4-8`, `Capital.lean:20-26` |
| 2024 "Coherence Theorem" Thm 4.1, cited by the spine as the proof | not about the product: it is dI_H/dt >= 0 for I_H = -H/H_max, and its proof is legality condition L3 (dH/dt <= 0) restated. The product is "not used in formal proofs" there | PARENT `papers/opus_45/coherence_energy_matter.md:230-236,273-293` |
| 2025 original theorem (`main.tex`) | ASSERTED: proof sketch only, and the "Proof Details" appendix it points to is empty | PARENT `papers/core/main.tex:93-103`, appendix header `:313` followed directly by `:314` |
| The product ascent measured in a running system | MEASURED, mixed (Section 1.2) | PARENT `out/exp135_full/results.json` |
| The canon composite tracks learning | not supported: FND's own header records that registered replay QC-1 (Decision 6a54924e) found it does NOT track learning | FND `JointCoherenceAscent.lean:27-28` (I did not re-check QC-1) |

### 1.1 Closed-form checks (mine, `compositeC_papers/checks.py`, output in `checks_output.txt`)

1. **B_fb is identically 0 on every bipartite active graph** under LT-01 Def 1.9 (`:145-152`, mu_2 = largest |eigenvalue| other than 1), exactly as implemented in PARENT `coherence_lattice/metrics/canon_metrics.py:235-306` (`np.abs(eigvals)`, second largest). A bipartite random walk has eigenvalue -1. Checked: path P4, ring C6, cube Q3 (unit and random positive weights) all give B_fb = 0; odd rings give 0.19 and 0.10. DERIVED + numerical check. Consequence (DERIVED): the diamond lattice is bipartite, and so is every subgraph of it, so rho = 0 and C = 0 there under Def 1.9. The alpha paper uses C on the diamond lattice (Section 3, items C1-C3). Its footnote words B_fb as "spectral gap of the K-weighted random-walk matrix" (`papers/publication/coherence_lattice_alpha/paper.tex:86-87`), which is ambiguous; I did not check which convention its runs used.
2. **rho can fall while clusters form at fixed total coupling.** Two triangles joined by one bridge, total coupling held at 7, weight moved off the bridge: Kbar fixed at 1.000, B_fb falls 0.2047 -> 0.1196 -> 0.0531 -> 0.0140, so Kbar x B_fb falls by the same factors. DERIVED + check. This is the budget-neutral regime of Shannon-CLR and of A9' cluster formation, so "rho nondecreasing, guaranteed by Theorem 3.2" (Theorem 3.2 controls Kbar only) does not follow.
3. **LT-14 Cor 4.3 is false as stated for the ungated rule.** I_H = sum K c / sum K with cos = (1, 0.5): raising the weight on the 0.5 edge (positive eligibility, so the plasticity rule raises it) moves I_H 0.750 -> 0.667 -> 0.600. Same as LT-14's own gradient `n_a n_b (cos - I_H)/H_max` (`14_universal_plm_manifold.md:442`), which is negative whenever 0 < cos < I_H. DERIVED + check.

### 1.2 The one running measurement cited as validation (EXP-RM-135)

The registry says EXP-RM-135 "VALIDATES LT-01 Theorem 7.1" (PARENT `research_registry/experiment_registry.yaml`, entry `EXP-RM-135`; `research_registry/theorem_experiment_matrix.md:12`). The saved data (`out/exp135_full/results.json`, 3 seeds) show:

| seed | baseline C | THINKING final C | THINKING mean dC | SILENT final C | SILENT mean dC |
|---|---|---|---|---|---|
| 42 | 1.3075 | 1.1434 | +3.53e-05 | 1.1585 | -6.32e-04 |
| 43 | 1.0653 | 1.0355 | **-4.05e-05** | 0.8649 | -2.36e-05 |
| 44 | 1.2785 | 0.7205 | +2.38e-04 | 0.7221 | +1.17e-04 |

MEASURED. Final C is below baseline in all six runs. One THINKING seed has negative mean dC. The registry's "C +5.6%" is THINKING final vs SILENT final (0.9665 vs 0.9152 averaged), not growth over time. The journal attributes the drop from baseline to intervention windows (`journal/theory/2026-02-22-exp135-canon-grounded-coherence.md:86`), which is the A10 escape hatch. The SILENT condition (undriven) has negative mean dC on 2 of 3 seeds. Reading: this run does not show the product law; it is at most "thinking runs lose capital more slowly than silent runs on average".

---

## 2. What replaces it (each with its stated limits)

**R1. Free-capital ascent (the relaxation law).** PROVED.
- Statement: for the bulk CLR on any finite bond graph, F = sum_e K_e cos dphi_e - sum_e U(K_e) has
  dF/dt = sum_i (dH/dphi_i)^2 + eta sum_e R0(K_e)(U'(K_e) - cos dphi_e)^2 >= 0.
  The sum_e K_e cos dphi_e term is total coupling times coupling-weighted alignment, so F is "alignment x richness, net of a maintenance cost".
- Sources: FND `JointCoherenceAscent.lean:222` (`joint_coherence_ascent`); on the spine, `SpineCoherenceAscent.lean:98` (`coherence_ascent_on_spine`).
- Positivity of the couplings is discharged in `JointCoherenceAscentExtensions.lean:189`.
- Noise on a finite phase grid: <A> + T S - sum U rises (`ThermalJointCoherenceAscent.lean:198`).
- It is bounded by T log Z - sum U (`:276`, `thermalCapital_le_equilibrium`) and it converges (`JointCoherenceConvergence.lean`).
- Structural channel: `JointCoherenceAscentExtensions.lean:345` (`structural_coherence_ascent`), and `:512` for Fiedler, which is conditional.
- Limits, as stated in the files:
  - phase-only units with a = 1 (the amplitude version is `AmplitudeJointCoherenceAscent.lean`, for Stuart-Landau units);
  - identical frequencies, and the bulk A_K channel only;
  - the structural drift must carry the bulk mobility eta R0(K) and is NOT mean-centred, whereas canon Shannon-CLR is mean-centred;
  - Fiedler needs a simple differentiable eigenbranch, a premise the file carries but does not prove;
  - fixed T.
- What kind of law it is:
  - a relaxation law. "ASCENT IS NOT SURVIVAL": the annealed single bond has no positive fixed point for r < 8.2023 (`ThermalJointCoherenceAscent.lean:52-56`);
  - not sustained growth, which needs drive power (dC/dt = D - d_tE, `AmplitudeJointCoherenceAscent.lean`).
- Ready-made replacement prose: FND `docs/COHERENCE_FIRST_FOUNDATION.md:204-253,401-404`.

**R2. One function (learning against a world).** PROVED, with no reviewer (DESIGN 11.241 says no reader other than its author).
- Statement:
  - Phi(K, lam) = (1/beta) log sum_states exp(beta(sum_b K_b a_b + lam R));
  - C(K) = Phi(K,0) + mu [Phi(K,+n) - Phi(K,-n)]/(2n) - sum_b K_b^2/(2r).
  - The write dK_b/dt = eta dC/dK_b = eta(<a_b>_0 + mu(<a_b>_{+n} - <a_b>_{-n})/(2n) - K_b/r) is the exact slope at any nudge n.
  - So dC/dt = eta sum_b (dC/dK_b)^2 >= 0.
  - mu = 0 is the Hebbian law on free capital.
- Sources:
  - FND `FiniteNudge.lean:466` (`oneCapital`), `:477` (`oneCapital_path_hasDerivAt`), `:490` (`one_ascent`);
  - the bracket is the reward averaged over the swing, `:241` (`bracket_eq_average_reward`);
  - as n -> 0 the write is the covariance rule beta Cov(a_b, R) - K_b/r (`:250`);
  - ledger: Phi = <u> + S/beta (`:383`), dS/dt = -beta heatOut (`:360`);
  - DESIGN `experiments/lm_core/nursery_gate_v0/v15/DESIGN.md:27820-` (entry 11.241).
- Limits, as stated in the file (`FiniteNudge.lean:49-57`):
  - exact Gibbs averages of a finite state set, quasi-static, fixed rule, cost K^2/(2r) chosen;
  - nothing is measured on the organism (finite windows, driven, bars, births, races, bells);
  - no bath is modelled;
  - the sign of dS/dt along the learning write is not fixed;
  - believed known in the equilibrium-propagation literature (literature not searched); no novelty claimed;
  - it is explicitly not about the product (DESIGN 11.241, "It is not the product C = I_phase x rho").
- Canon precursor: LT-21 Thm 3.3 has the same covariance form for an I_H objective (`canon/v4_2026-02-14/21_coherent_learning_rule.md:343-352`). It is the natural citation for R2's n -> 0 limit.

**R3. Energy form, for the many "dI_H/dt >= 0" statements.** At fixed couplings the gradient flow descends H (FND `Ascent.lean:46`, `gradientFlow_descent`), and the Kuramoto flow converges to PLMs unconditionally (`KuramotoFlowGlobal.lean:338`). With fixed K and fixed H_max this is exactly dI_H/dt >= 0. It does not cover plasticity (H_max moves), noise pathwise, or amplitude pumping. With plasticity, use R1.

**R4. Keep as plain algebra:** the product rule, the bound, Cor 2.4 / Prop 2.5 sign bookkeeping (Section 1). They are true of any product and say nothing about dynamics.

**R5. Cite as hostile controls:**
- `positive_capital_does_not_force_nonnegative_derivative` (`UniversalCoherenceProduction.lean:215`);
- `depthIncrease_alone_does_not_force_capitalGrowth` (`OscillatoryStructuralCapitalGrowth.lean:223`);
- `not_splits_of_coherent` (`NestedDepth.lean:138`);
- the B_fb bipartite fact and the I_H weighted-average fact (Section 1.1; mine, not Lean).

---

## 3. Worklist, ranked by how load-bearing the statement is for other papers

Path prefixes:
- C4 = `papers/current/lattice_theory/canon/v4_2026-02-14/`;
- LT = `papers/current/lattice_theory/`;
- PC = `papers/current/`;
- PUB = `papers/publication/`;
- SA = `papers/standalone/`.

Working copies: every C4 file has a sibling in LT.
- Byte-identical: `bloom_doom_bridge`, `platonic_canon_rigorous_supplement`, `universal_plm_manifold`, `npd_growth_rate`, `tightening_supplement`, `entropy_bridge_theorem`.
- Near-identical (small diffs): `a9_internal_degree_generation`, `a9_formal_closure`, `coherence_energy_matter_pure_math`.
- `LT/coherence_capital_product_theorem.md` is a "draft" copy with the same line numbers through line 1139. Its status table row sits at `:4035` instead of `:1153`.
- Canon snapshots v1-v3 (`LT/canon/v1_2026-02-10`, `v2_2026-02-10`, `v3_2026-02-11`) each carry an `01_coherence_capital_product_theorem.md` with Thm 7.1. They are superseded frozen copies: add a supersession note rather than editing them item by item.

### Tier A. Sources: other papers cite these or inherit their status

| # | path:line | exact statement (short) | real status | replace with |
|---|---|---|---|---|
| A1 | C4 `01_...product_theorem.md:725-753` (Thm 7.1); A10 at `:714-721` | "the coherence capital C(t) = I_phase(t) . rho(t) satisfies: 1. dC/dt >= 0 for almost every t in [0,T] \ R_T" | CIRCULAR. Proof `:740` "Item (1) is exactly assumption (A10.2)". Part 2 (time average) is valid arithmetic given A10, which is assumed | Retire. Point to R1 (relaxation law) and R2 (learning law). Keep the time-average arithmetic only as a lemma about any function with the A10 budget |
| A2 | C4 `01_...:186-215` (Def 2.1, 2.1', 2.2) | "C(t) = I_phase . rho"; "I(t) = dC/dt = d/dt(I_phase . rho)" (intelligence flux) | definitions | Mark C retired. If "intelligence flux" is kept, define it on R1/R2's capital. Owner ruling needed (Section 6) |
| A3 | C4 `01_...:203-205` | "Theorem 7.1 holds with this substitution because per-cluster energy descent is guaranteed" | WRONG as argued. Per-cluster energy descent does not give per-cluster PAS ascent off the rank-one case (FND restricts PAS ascent to rank-one, `UniversalCoherenceProduction.lean:358`). And 7.1 was circular anyway | Delete with A1 |
| A4 | C4 `01_...:755-780` (7.3) | "original statement ... I(t) = d/dt(PAS . rho_coupling) >= 0 ... is recovered as follows" | CIRCULAR (via A1) | Replace with: the original law holds for no proved C in the product form. Its proved descendants are R1 and R2 |
| A5 | C4 `01_...:531-559` (Thm 5.3, Cor 5.4) | "Sustained intelligence flux requires growing graphs" | The boundedness step is PROVED (`Capital.lean:61`). The conclusion is about the retired C | Restate for free capital: F_T <= T log Z - sum U (`ThermalJointCoherenceAscent.lean:276`) and F converges (JointCoherenceConvergence). So a fixed positive rate cannot last on a fixed graph |
| A6 | C4 `01_...:948-961` (ledger items 2, 7, 10, 15), `:981` (item 29), `:1153-1154,1162` (status table), `:1225-1227` | "Proved in this document ... 10. Composite coherence capital ascent theorem"; status "Conditional theorem schema"; item 29 "Integral curves monotonically ascend in coherence capital" | Items 2 and 7 PROVED (algebra). Items 10 and 15 CIRCULAR. Item 29 WRONG (see B9) | Rewrite the ledger and the 9.3 table rows. Row "dot(rho_coupling) >= 0 ... Substantially proved" (`:1154`) is WRONG: Thm 3.2 controls Kbar only, and check 1.1.2 shows rho can fall |
| A7 | PARENT `research_registry/theorem_registry.yaml:26-29` | `id: LT-01 ... claim_label: PROVED` | The label contradicts its own note at `:44` ("canon Thm 7.1 itself found CIRCULAR") | Relabel: split into (a) product algebra PROVED and (b) ascent RETIRED/CIRCULAR. Add R1/R2 as the proved law nodes |
| A8 | PARENT `research_registry/theorem_experiment_matrix.md:12`; `experiment_registry.yaml` entry EXP-RM-135 | "EXP-RM-135 (canon-grounded: VALIDATES Thm 7.1 ...)" | MEASURED data do not show ascent (Section 1.2) | Change to "does not validate; C below baseline in 6/6 runs; THINKING loses less than SILENT on average" |
| A9 | `LT/COHERENCE_FIRST_FOUNDATION.md:182-196` and `:340` (parent copy of the spine) | "Theorem L ... dC/dt >= 0 ... Status: PROVEN (2024 Thm 4.1/4.2 ...)"; ledger row "The law  dC/dt >= 0 ... PROVEN" | WRONG and MISATTRIBUTED. 2024 Thm 4.1 is about I_H, not the product, and its proof is L3 restated (Section 1). FND's copy already corrected this on 2026-09-28 (FND `docs/COHERENCE_FIRST_FOUNDATION.md:204-253,401-404`); the parent copy is stale | Port the FND text. Change FND's row `:404` from "OPEN" to "RETIRED" per the ruling. Add R2 as a fourth form of the law (FND spine does not mention FiniteNudge; grep found none) |
| A10 | `papers/core/main.tex:42-46`, `:93-105`, `:123`, `:271-273`, `:282`; appendix `:313-314` | Theorem (Coherence Theorem): "I(t) = d/dt(PAS . rho_coupling) >= 0, with equality only at fixed points". Proof sketch "V = 1 - PAS ... dot V <= 0 ... Product rule gives dot I >= 0. Full details in Appendix" | ASSERTED. The appendix "Proof Details" is empty. "dot V <= 0 under coupling and legality" (PAS ascent) is not implied by energy descent off rank-one. "dot rho_coupling >= 0 whenever DoFs join ..." is conditional, not shown. The paper's own falsifiers say I can be negative (`:328`) | Mark as historical. Point to R1/R2. Do not carry the "law of becoming" sentence forward as a theorem |
| A11 | C4 `00_CANON_INDEX.md:11-12`, `:42`, `:486-488`, `:537` | "the complete coherence-capital theorem chain with all six open items ... closed"; "Master document. Product form ..., composite ascent theorem (Thm 7.1)" | CIRCULAR at the root (A1) | Re-root the dependency graph at R1/R2 and the energy form. Mark 01 as "algebra + retired law" |

### Tier B. Canon supplements whose results are conditioned on Thm 7.1 or on the product

| # | path:line | exact statement (short) | real status | replace with |
|---|---|---|---|---|
| B1 | C4 `12_bloom_doom_bridge.md:28`, `:82-85`, `:119`, `:163`, `:276-279`, `:341-356`, `:588-604`, `:646-657` | "Theorem 7.1 provides a deterministic drift condition"; "mu(C) >= ... mu_net (positive by A10)"; Cor 6.1 "(a) <=> (b): Theorem 7.1"; Cor 6.4 "the stochastic formulation of the Coherence Theorem" | The drift positivity is ASSUMED (A10, `:163`). "(a) <=> (b)" is WRONG: 7.1 gives only (a) => (b), since a positive average does not imply the stated budget constants. Built on CIRCULAR A1 | The Kramers/first-passage machinery can be re-run on a capital with a proved drift. For F_T the drift is the dissipation (thermal, R1). Until then mark bloom/doom as conditional on an assumed drift |
| B2 | C4 `20_platonic_canon_rigorous_supplement.md:17-30`, `:259-318`, `:328` | Claim "dI_H/dt >= 0" with "Proof location: Product theorem (Theorem 7.1)"; Prop 3.1 "d/dt E[C] >= mu_net - D Lambda_correction"; "The third term (K-field plasticity) is always non-negative" | Mixes I_H with the product C. Prop 3.1 imports mu_net from A10 (ASSUMED). The "always non-negative" plasticity term is ASSERTED: dC/dK includes dB_fb/dK, which can be negative (check 1.1.2), elig can be negative, and NPD is not differentiable | Replace Section 3 with ThermalJointCoherenceAscent (R1, noise version). Fix the claim row at `:328` |
| B3 | C4 `08_a9_internal_degree_generation.md:290-305` | "Theorem 7.1' (Self-contained composite coherence ascent) ... C(t) = I_phase(t) * rho(t) has positive time-averaged growth" | Still under (A10); not self-contained. CIRCULAR via A1 | Drop "self-contained". The A9' numerics (`:374-390`, "3-4x coherence capital") are product-C readings: re-express in free capital or report factors separately |
| B4 | C4 `07_a9_formal_closure.md:39-63`, `:329`, `:355` | "Therefore Theorem 7.1 holds with I_phase^local replacing I_phase^global ... T_struct non-negative when rho is non-decreasing (guaranteed by K_ij plasticity, Theorem 3.2 ...)" | WRONG step. Theorem 3.2 controls Kbar only; rho also contains B_fb, which falls as clusters separate (check 1.1.2). T_phase^local >= 0 "by energy descent" is not shown off rank-one | Delete with A1 |
| B5 | C4 `09_type1_closures.md:199-234`, `:484-487` | A10 parameter formulas; "Corollary 2.3 (NPD discontinuity is measure-zero for the product theorem)" | The recruitment-dip bounds stand alone (PAS dip bound). Their use is to calibrate an ASSUMED budget for a retired C | Keep the dip bound (Thm 1.1). Drop "connects to Theorem 7.1" |
| B6 | C4 `05_npd_growth_rate.md:225-262` | "T_struct\|_NPD >= I_phase . rho_base . beta_npd . eta ..."; "Therefore coherence capital ascent is guaranteed when: ..." | WRONG as a pointwise bound: NPD is integer-valued, so d(NPD)/dt is 0 almost everywhere, and the bound is a rate-averaging heuristic. "guaranteed" is ASSERTED | Keep the coupling-growth rate (Thm 4.3'). Drop the capital guarantee |
| B7 | C4 `04_npd_spectral_theorem.md:576-589`, `:658-668` | Chain ending "-> NPD contribution to drho/dt >= 0 -> Composite coherence capital ascent ... No unjustified intermediate assumptions" | The last arrow is CIRCULAR (A1). The NPD contribution ignores B_fb (check 1.1.2) | Cut the chain at "spectral NPD growth" |
| B8 | C4 `13_tightening_supplement.md:119-134`, `:467-492` | "sufficient for the product theorem because the composite theorem (Theorem 7.1) operates in the metastable band"; doom probability for "the coherence capital process dC = mu dt + sigma dW" | Conditional on A1 / A10 | As B1 |
| B9 | C4 `14_universal_plm_manifold.md:418-467`, `:909-910` | Prop 4.2 "<V_K, grad I_H>_g >= 0"; Cor 4.3 "coupling plasticity ALWAYS increases coherence capital on the slow manifold" | WRONG. The proof's own gradient (`:442`) is negative for 0 < cos < I_H; the proof then appeals to Thm 3.2 (Kbar), which is about a different quantity. Counterexample in check 1.1.3 | Replace with R1: the bulk CLR is the mobility-weighted gradient of F (`JointCoherenceAscent.lean:177`, `clrDrift_eq_mobility_form`) |
| B10 | C4 `21_coherent_learning_rule.md:32-35`, `:128-143` | Upstream fact 2 "coupling evolution ascends coherence capital when restricted to the manifold" (cites B9); objective J(K) = E[int I_H] - lambda \|\|K\|\|^2 | Fact 2 inherits B9 (WRONG). The objective is I_H-based, not the product. Thm 3.3's covariance gradient is the canon precursor of R2's n -> 0 limit | Replace fact 2 with R1. Cite R2 (`FiniteNudge.lean:250`, `write_tendsto`) next to Thm 3.3 |
| B11 | C4 `22_hydrodynamic_bridge_theorem.md:1036`, `:2060-2075`, `:2108` | "(L2) ... dH_coup/dt <= 0 under the coherence ascent mechanism (Theorem 2.1 of LT-01)"; "The product theorem (LT-01, Theorem 7.1) establishes coherence capital ascent C = I_phase . rho" | `:1036` MISATTRIBUTED: LT-01 has no Theorem 2.1, and under plasticity it is G = H + sum U that descends, not H (`JointCoherenceAscent.lean:93`). `:2062` CIRCULAR via A1 | Cite `joint_descent` / R1. Rewrite the G1 consistency check against F |
| B12 | C4 `23_gravity_bridge_theorem.md:752-760` | "The product theorem (LT-01, Theorem 7.1) establishes coherence capital ascent ..." | CIRCULAR via A1 | As B11 |
| B13 | C4 `30_universal_cover_selection_theorem.md:92`; `26_coherence_capital_continuum_limit.md:12`; `19_se3_coherence_field_theory.md:389-400` | "Coherence capital I_H = -H/H_max is non-decreasing under legal operation (Coherence Theorem)"; SE(3) Thm 17.1 | I_H form. True at fixed K by R3; not under plasticity (H_max moves) | R3, with "at fixed couplings" added. Use R1 where K moves |
| B14 | C4 `02_coherence_energy_matter_pure_math.md:955-958` | "Expected coherence capital drift d/dt E[C] >= mu_net - D*Lambda_correction, positive for D <= D_max" | Imports B2 (ASSUMED mu_net) | Point to R1 thermal |
| B15 | C4 `18_entropy_bridge_theorem.md:166-170`, `:690-699` | "C(beta) = <I_H>_beta"; "dS_E/dt >= ... beta \|E\| dC/dt >= 0 whenever dC/dt >= 0" | Conditional and honest. C here is a third object (<I_H>), a name clash only | Rename C to avoid confusion with the retired product. Cross-cite R2's ledger (`FiniteNudge.lean:360,383`) |
| B16 | C4 `98_...:46`, `108_...:50`, `109_...:53`, `110_...:54` | dependency tables "LT-01 \| Product form C = I_phi . rho \| Ground state structure" | citation only; I found no use of C in these papers' results | Change the dependency to R1 or drop it |
| B17 | C4 `03_spectral_constants_derivation.md:3`, `04_...:3`, `05_...:3`, `12_...:3`, `13_...:3`, `14_...:3` | "Supplement to the Coherence Capital Product Theorem" | framing only | Re-title as supplements to the lattice-theory chain |
| B18 | C4 `41_dynamical_quantum_origin_theorem.md:17,31-33,69-70,162,186` | cites LT-01 Cor 7.3, Thm 6.2, Thm 7.2 (noise necessity, Lohe consensus) | These LT-01 results do not depend on C. They survive retirement | No change, except to cite them as LT-01 sections that are kept |

### Tier C. Publication-track papers and sites that present the law as a result

| # | path:line | exact statement (short) | real status | replace with |
|---|---|---|---|---|
| C1 | `PUB/coherence_lattice_alpha/paper.tex:80-89`, `:91-127` (also SA copy, same lines) | Def "coherence capital is the product C(t) = I_phase(t) . rho(t)"; Theorem (Coherence Ascent) "I(t) := dC/dt ... >= 0, with equality only at fixed points". Proof: "(i) drho/dt >= 0 ... (ii) dI_phase/dt >= 0 under L3" | (i) ASSERTED; the paper's own note `:125` says it is only "confirmed in all numerical experiments". (ii) not implied by energy descent off rank-one. On the diamond lattice B_fb = 0 under Def 1.9 (check 1.1.1). The note at `:125` says the alpha derivation does not use the ascent | Remove the theorem, or demote it to context with R1. The alpha result stands without it, by the paper's own note |
| C2 | `PUB/coherence_lattice_alpha/paper.tex:137-145` | Corollary (Attractor) "The coherence capital C is continuous, bounded, and non-decreasing under legality (Theorem ascent). By LaSalle's invariance principle ..." | Inherits C1. The fixed-K attractor result is PROVED by other means (`KuramotoFlowGlobal.lean:338`). For the joint flow: `JointCoherenceConvergence.lean` | Cite R3 / JointCoherenceConvergence instead |
| C3 | `PUB/coherence_lattice_alpha/paper.tex:251`, `:332` | table "Capital ascent dC/dt >= 0 \| All runs"; "Diamond is selected by coherence capital maximization---the product C = I_phase . rho favors the lattice ..." | `:251` claimed measured; I did not find or check its data. With Def 1.9, C = 0 on diamond (check 1.1.1). `:332` ASSERTED: the selection table (`:300-330`) lists energy, vortex cost and lambda_1/d_max, and no C value | State which B_fb convention was used, or drop the row. Re-word `:332` to the filters actually applied |
| C4 | `PUB/coherence_lattice_alpha/explorable/foundations/sections/04-coherence-theorem.html:112` (also SA copy `:112`); `paradigm/sections/17-coda.html:69` | "Honest scope: The Coherence Theorem is proven for a fixed graph directly from the legality conditions, and for a growing, restructuring graph under an explicit intervention-cycle budget." | WRONG (A1 is circular; no fixed-graph proof exists). Public-facing | Replace with the R1 statement and its limits |
| C5 | `SA/geometry-of-consciousness/GEOMETRY_OF_CONSCIOUSNESS.md:12,22,104-111,130,155,357,491-492,512,553`; `audits/2026-10-05/CLAIM_LEDGER.md:31-32` | Current paper (v3). Already: "v2's 'Coherence Theorem dot C >= 0' ... is withdrawn as stated". Keeps "Operational capital C = I_phi . rho ... the measured coherence quantity" and table row "Operational capital ... never decreases \| open" | Largely correct. "open" should become "retired". `:155` uses the product bound C <= I_max rho_max for the growth argument. `:109` calls U "convex", which the FND review note says is not claimed or needed (FND `docs/COHERENCE_FIRST_FOUNDATION.md:219-220`) | Owner ruling on whether C survives as an operational metric (Section 6). Change "open" -> "retired". Restate `:155` with F bounded (A5). Drop "convex" |
| C6 | `PUB/general_theory_intelligence_consciousness/GENERAL_THEORY_v2_2026-08-13.md:18,55,95-99,113-119,163-167,393,419-420` (superseded per `GENERAL_THEORY.md:3-12`); v1 `GENERAL_THEORY_v1_maximalist_2026-08-13.md:16-20,58,103,123-127,181,317,468,493-494` | "This is proven for the fixed-graph case, and for an evolving graph under an explicit intervention-cycle budget" (`v2:119`); "Intelligence Theorem I >= 0" | WRONG status (A1). Archived, but `README.md:11-12` and `HANDOFF.md:23-27` in the same folder still advertise "A substrate-agnostic law: dot C >= 0 (Coherence Theorem)" | Add a withdrawn banner to v1/v2. Fix README/HANDOFF to point at GoC v3 + R1/R2 |
| C7 | `PUB/general_theory_intelligence_consciousness/explorable/OUTLINE.md:17,33,75-90,109,170,208` (and `PUB/coherence_lattice_alpha/explorable/OUTLINE.md`) | "Under legality, dC/dt >= 0 — the Coherence Theorem. The counterpart to dS/dt >= 0." | plan for public pages built on A1 | Rebuild section 04 on R1 (relaxation, "two arrows" honest version: FND `CoherenceCapitalThermodynamics.lean` / R2 ledger) |
| C8 | `PC/vacuum_entropy_sink.md:53`, `:63`, `:271`, `:279` | "derives the fine structure constant ... from a single dynamical inequality dC/dt >= 0 (the Coherence Theorem)" | WRONG. The alpha paper itself says the derivation uses only the CLR fixed point, not the ascent (`PUB/coherence_lattice_alpha/paper.tex:125`) | Remove the "single inequality" framing. Use R2's entropy ledger for the bath question |
| C9 | `papers/core/CL_PORT.tex:2590-2600`, `:2659-2672`; `papers/core/coherence-lattice.md:253-255,1202-1203` | "Proposition (Entropy complement) ... dot S(t) = beta - alpha I(t) + epsilon(t)" with I = d/dt(PAS rho_cpl) | ASSERTED (no proof). The flux is the retired product's | R2 ledger (`held_path_hasDerivAt`, `entropy_path_hasDerivAt`) is the proved version for the free capital |
| C10 | PARENT `full_manuscript.md:115-117,159,370,665-679`; `GITHUB_README_DRAFT.md:27,60` | "The principle is stated as a physical law, the 'Intelligence Flux': I = d/dt(PAS * rho_coupling) >= 0"; README "the product of phase alignment and structural richness ... never decreases" | ASSERTED / CIRCULAR | README: replace with the R1 sentence. Manuscript: historical text, mark |

### Tier D. papers/current statements and mechanism derivations that lean on C

| # | path:line | exact statement (short) | real status | replace with |
|---|---|---|---|---|
| D1 | `LT/shannon_sensitive_clr_theorem.md:63-80` (LT-174) | "Coherence capital is the product C = I_phase . rho ... Shannon-CLR adds a drive for the second [term]" (structural correction eta I_phase S_ij) | The product rule is fine. The mechanism's objective is the retired C. Shannon-CLR is used in the alpha paper (`paper.tex:206-251`) | Re-motivate from `structural_coherence_ascent` (R1). Note the mismatch: the proved drift uses mobility eta R0(K) and is not mean-centred; Shannon-CLR is mean-centred with weight I_phase. So the proved ascent does not yet cover Shannon-CLR as written |
| D2 | `LT/r0_attention_unification.md:32`; `LT/u_threshold_bkt_derivation.md:51-52`; `PC/SCULPTURE_IN_THE_STONE.md:108-112`; `PC/THE_LIVING_MIND_ESSAY.md:47` | "CLR updates ... via stochastic gradient ascent on the coherence-capital Lyapunov function C = I_phi . rho (LT-21 Theorem 3.3)"; "C = I_phi . rho is the Lyapunov function CLR ascends" | MISATTRIBUTED. LT-21's objective is I_H-based (`C4 21_...:130-143`). What is proved is that the bulk CLR is the natural gradient of F | R1 (`clrDrift_eq_mobility_form`, `JointCoherenceAscent.lean:177`) |
| D3 | `PC/LIVING_MIND_MATHEMATICAL_FORMALIZATION.md:276-283` | "Theorem (LT-22, Capital Ascent). Under question drive: dC/dt >= 0 (in expectation). Verified empirically: correlation between dE and question activation = -0.9995" | MISATTRIBUTED: LT-22 (C4 `36_wm_plan_question_thermodynamic_equivalence.md`) contains no capital and no ascent (grep). The evidence quoted measures an energy correlation, not dC/dt | Drop, or restate as R2 (question = world pull lam on a reward) with R2's limits |
| D4 | `PC/COHERENCE_THEORY_OF_CONSCIOUSNESS.md:627-641` | "Theorem (LT-21): ... coherence capital C is a Lyapunov function" with C = sum K cos; "total dC/dt >= -lambda C ... For lambda small, C is non-decreasing" | WRONG (non sequitur: >= -lambda C does not give >= 0). The right object is F = sum K cos - sum U | R1 verbatim. It is exactly this theorem with the cost term |
| D5 | `PC/UNIFIED_COHERENCE_PARADIGM.md:288`, `:717` | "Proved ... Coherence Theorem: dot C >= 0 under legality (LT-01 product theorem + LT-21 CLR)" | WRONG status | R1/R2 |
| D6 | `LT/transformer_oscillator_unified_theory.md:161,575,702`; `PC/hybrid_lm/clr_guided_transformer_optimization.md:665`; `PC/hybrid_lm/green_loom_coherence_optimization_platform_spec.md:63,104,520,662`; `PC/hybrid_lm/coherence_reorganization_engine.md:71` | "The coherence capital (LT-01, PROVED)"; "C(t) = I_phase(t) . rho(t), dC/dt >= 0 [LT-01, PROVED]"; "dC/dt >= 0 guarantees monotonic improvement" | WRONG status labels | Relabel; cite R1 for the proved law, and say what (if anything) these systems compute |
| D7 | `LT/coupled_clr_ordering_hierarchy.md:23,55,274-292,429-470,657` (LT-102) | Thm 7.1 "(Product-Rule CLR Dynamics) [DERIVED]" with "I_phase = R_0^phi(K_phi), rho = R_0^F(K_F)" | The product rule is PROVED. But rho is silently redefined as the frame order parameter, not LT-01 Def 1.10. The regime story is descriptive | Rename the product (for example "two-sector order product"). Drop the LT-01 link. Keep the regimes as observations |
| D8 | `PC/canon/skeleton.md:84-96`, `:696` (alpha paper skeleton) | "Theorem 1.1 (Coherence Ascent) ... dC/dt >= 0"; status table "CONJECTURE (verified)" | honest-ish, but "verified" is unsupported (Section 1.2, check 1.1.1) | Status -> RETIRED. Point to R1 |
| D9 | PARENT `research_registry/COHERENCE_ASCENT_FRAMEWORK_2026-04-25.md:1-25`, `:124-130` | "Under legal dynamics (A1-A8, A9'), dC/dt >= 0 time-averaged. C is the substrate's life signal ... LT-01 Theorem 7.1 requires dC/dt >= 0 along all legal trajectories" | MISREAD of 7.1 (it assumes this off intervention windows; it does not prove it on all legal trajectories). Using a C-gate to reject mutations makes C monotone by construction: a certificate, not a law (cf. FND `CertifiedCoherenceGrowth.lean:122`, `hybridTrace_monotone`) | Keep any gate as a design choice. Do not cite it as a theorem |
| D10 | `PC/hybrid_lm/architecture/living_mind_v2_unified.md:384,457-463` | diagnostics "Coherence capital non-ascent"; "freezes when U is low and dot C >= 0 ... This is the Coherence Theorem applied to structural change" | design use of C as a signal | Decide the metric (Section 6). Drop "Coherence Theorem applied" |
| D11 | `LT/opus_coherence_theorem.md:446-528`, `:676-680`, `:724` | Thm 8.1 "dI/dt >= 0 where I(t) = PAS . rho_cpl ... The coherence theorem is not a definition or a hypothesis. It is a mathematical consequence of the axioms" | WRONG. The proof reaches dI/dt >= -C_3 epsilon and then sets epsilon -> 0 "(ideal case)" (`:520-526`). The step-2/3 bounds are asserted | Mark as superseded by R1/R2 |
| D12 | `LT/coherence_formalism.md:139-166`; `LT/coherence_canon.md:326-336,365` | Step 4: "Since both factors are non-negative and at least one is non-decreasing: dI/dt >= 0" | WRONG, and directly contradicted by the Lean counterexample (rho = 1 nondecreasing, I = 1 - t, derivative -1; `UniversalCoherenceProduction.lean:215`). Step 3 ("energy descent ... hence rho increases") is also invalid | Same as D11 |
| D13 | `PC/vision/PhysicsVision3.md:13-30,86-96,417,492-545,603`; `PC/resonance_atlas/b3-resonance-atlas.md:30-35,198-204`; `PC/resonance_model/manifold_cognition.md:5,61,268-272`; `LT/coherence_energy_matter.md:78-87`; `LT/three_branches_synthesis.md:85` (via PC) | "Coherence Theorem. For any lawful, adaptive system ... I(t) = d/dt(PAS(t) rho_cpl(t)) is non-negative"; "We postulate a substrate-agnostic law ... I > 0" | ASSERTED / postulated. PhysicsVision3 itself concedes "we cannot prove a strict inequality" (`:540`) | Re-word as an interpretation, or drop |
| D14 | `LT/unified_lattice_learning_guide.md:25,84,343,965-970`; `LT/coherence_derived_engineering.md:66,432,502,521,733` | "Fix: Optimize C = I_phase^local * rho"; "Gate on dC > 0 where C = I_phase * rho" | engineering choices built on C | Decide the metric (Section 6) |

### Tier E. Engineering metrics (no theorem claimed, but C or its flux is the instrument)

| # | path:line | statement | action |
|---|---|---|---|
| E1 | `docs/pipelines/DECODER.md:34` | "maximizes discrete intelligence flux I_t = PAS_t . rho_t - PAS_{t-1} . rho_{t-1}" | metric choice; follow the Section 6 ruling |
| E2 | `docs/pipelines/resonance_atlas_quickstart.md:88` | "Flux I(t): mean of d/dt(PAS_h . rho_coupling); positive indicates coherence ascent" | same |
| E3 | `docs/theory/CGAT_THEORY_TO_PRACTICE.md:40,73,78` | "Intelligence Flux (I >= 0): The prime directive" | same; drop "law" wording |
| E4 | `PC/universal_lattice/cgat.md:724` | "Coherence capital: C(t) = PAS_h(t) . rho_coupling(t); flux: I(t) = d/dt C(t)" | same |
| E5 | `coherence_lattice/metrics/canon_metrics.py:235-306` (code, not a paper) | B_fb via second-largest |eigenvalue| | if C is kept anywhere, document the bipartite zero (check 1.1.1) or switch to the lazy walk (LT-01 `:153-154` already mentions it) |

### Tier F. The other "Coherence Theorem": dI_H/dt >= 0 (normalized energy), a separate fix

Many papers state "the Coherence Theorem" for I_H = -H/H_max, not for the product. The source is 2024 Thm 4.1, whose proof is legality condition L3 restated (`papers/opus_45/coherence_energy_matter.md:273-293`). At fixed K it is the PROVED energy form (R3). Under plasticity it is not shown; use R1. These need a wording fix ("at fixed couplings"), not retirement:

- `PC/DOCUMENT_INDEX.md:38,46`;
- `PC/entropy_coherence_duality.md:78-84,159`;
- `PC/thermodynamic_learning_paper.md:88-93`;
- `PC/coherence_and_thermodynamic_laws.md:80,188,275,300`;
- `LT/cultivation_canon.md:31` ("We declare as physical law");
- `LT/platonic_computation_canon.md:90,216,390,578,582,1271,1294,1360,1449`;
- `LT/coherent_learning_canon.md:28,82,261`;
- `LT/task_coupled_energy.md:5,22,50`;
- `LT/RESTRUCTURED_FOUNDATIONS_v3.md:234`;
- `LT/DOCUMENT_GRAPH.md:16`;
- `LT/part_x_general_intelligence.md:13,35`;
- `LT/grand_synthesis_physics_engine.md:28,360` ("I(t) >= 0");
- `LT/resonance_atlas_universal_isomorphism.md:38,105`;
- `PC/halo/*` (`eeg_lattice_steering.md:21,78,1264`, `halo_v2.md:148-150,202,381`, `halo_v3.md:43`, `active_decoding_sound_crown.md:36`);
- `PC/hybrid_lm/core/*` and `PC/hybrid_lm/*` (`coherence_augmented_language_models.md:36,105-137`, `wordmind_first_architecture.md:28`, `unified_brain_architecture.md:305`, `coherence_ascent.md:102`, `brain_training_guide.md:83`);
- `PC/resonance_model/*` (`lattice_language_model.md:27,34,65,119`, `language_as_flow_theory.md:121-125`, `first_principles_language_learning.md:25`, `lattice_language_training_regime.md:22`);
- `PC/manifold/*` (`universal_manifold.md:68`, `universal_multimodal_binding.md:446`, `unsupervised_manifold_alignment.md:21-22`).

I classified these by grep line only; I did not read each argument.

Origin and philosophy texts (outside the listed scope; listed so the pass knows they exist):
- `papers/opus_45/coherence_theorem_synthesis.md:13,99` (product law as "the Coherence Theorem");
- `coherence_papers_combined.md`;
- `omega_gradient.md:15-17,267,406`;
- `coherence_treatise.md:71-73`;
- `emerald_calculus.md:120,1349`;
- `luminious_lattice.md` (18 mentions).

---

## 4. Contradictions and misattributions found (one line each)

1. The parent spine says "PROVEN (2024 Thm 4.1/4.2)" (`LT/COHERENCE_FIRST_FOUNDATION.md:191`). 2024 Thm 4.1 is about I_H, proved by assuming L3. FND's copy already says "NOT PROVEN" (`docs/COHERENCE_FIRST_FOUNDATION.md:208-210`).
2. The registry labels LT-01 PROVED (`theorem_registry.yaml:28`). Its own note on the same entry says Thm 7.1 is circular (`:44`).
3. `main.tex:102` promises "Full details in Appendix", but the appendix "Proof Details" (`:313`) has no content.
4. LT-01 9.3 says "dot(rho) >= 0 ... Substantially proved" (`:1154`). Thm 3.2 proves Kbar ascent only. B_fb can fall (check 1.1.2), and on bipartite graphs B_fb = 0 (check 1.1.1).
5. LT-14 Cor 4.3 contradicts its own gradient formula at `:442` (check 1.1.3).
6. Bloom/doom Cor 6.1 claims "(a) <=> (b): Theorem 7.1"; 7.1 gives one direction only.
7. LT-37 / Paper 22 `:1036` cites "Theorem 2.1 of LT-01". LT-01 has Definition 2.1, no Theorem 2.1.
8. The LIVING_MIND formalization `:278` cites "LT-22, Capital Ascent". LT-22 has no capital or ascent statement.
9. `vacuum_entropy_sink.md:53` says alpha is derived "from a single dynamical inequality dC/dt >= 0". The alpha paper says only the CLR fixed point is used (`paper.tex:125`).
10. The registry marks EXP-RM-135 "VALIDATES Thm 7.1". Its data show C below baseline in 6/6 runs and one THINKING seed with negative mean dC (Section 1.2).
11. GoC v3 keeps "convex" for U (`:109`). FND's review note says convexity is not claimed or needed.
12. FND's corrected spine still lists the product law as "OPEN" (`docs/COHERENCE_FIRST_FOUNDATION.md:404`). Under the ruling it should read "RETIRED". This is in FND, outside this sweep's scope; noted only.

---

## 5. Suggested order for the paper pass

1. Registry and spine first (A7, A8, A9, A11). Every other paper's status labels are copied from these.
2. LT-01 itself (A1-A6): keep sections 1-6 and 7.5-7.6 as they stand (they do not use C's ascent). Mark 2.1/2.2 retired, 7.1-7.4 retired, and rewrite the ledger.
3. Public-facing material (C4 explorable, C6 README/HANDOFF, C10 README draft), because it states a false proof status to outside readers.
4. The alpha paper (C1-C3). Small edits, since its result does not use the ascent.
5. The canon supplements (Tier B). Most reduce to deleting the final link to 7.1. B9/B10 and D1/D2/D4 are where R1 can be written in as the correct mechanism statement.
6. Tier D-F wording.

---

## 6. Decisions only the owner can make (not mine to settle)

- **Does C = I_phase x rho survive as an operational metric?** GoC v3 keeps it as "the measured coherence quantity". Several pipelines optimize or gate on it (D9, D10, D14, E1-E4). The ruling "retire composite C" may mean only "retire its law". If the metric is kept:
  - B_fb needs a non-bipartite-blind definition (check 1.1.1);
  - the NPD factor's beta_npd is a free postulate (memory note 2026-09-26; I did not re-verify).
- **What is "intelligence flux" now?** A2, C6, D-tier. GoC v3 already moved to a trajectory definition (`GEOMETRY_OF_CONSCIOUSNESS.md:147`). Defining I = dF/dt on R1 would make "I >= 0" a proved relaxation statement. That is not growth, and the files say so.
- **Which law is "the law"?** Options:
  - R1, the relaxation law, PROVED with wide scope;
  - R2, the learning law, PROVED in an idealised setting with no reviewer.
  - FND's spine presents R1. R2 is newer and not yet in the spine.
- **Shannon-CLR (D1)** currently has no proved objective. The proved structural ascent needs the matched mobility and no mean-centring. Either change the rule or record the gap.

---

## 7. Not found / not covered

- I did not find the data behind the alpha paper's "Capital ascent All runs" row (`paper.tex:251`), so it is unchecked.
- I did not read the argument bodies of Tier F files or of `papers/opus_45`; they are classified by grep line only.
- I did not check `PC/hybrid_lm/*`, `PC/halo/*` and `PC/resonance_model/*` beyond the grep lines listed.
- Canon v1-v3 snapshots: located, not itemised.
- No prior-art positioning was attempted. Literature not searched.
- The foundation repo's own docs beyond the spine (for example `docs/LT_1_20_REVIEW.md`, `STATE.md`) were not swept. Another worker may cover FND.
