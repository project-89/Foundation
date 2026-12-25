# Independent Cold-Start Cross-Family Hostile Audit — Round 1 (`Astra xhigh`)

- **Reviewer:** `codex` / `gpt-6.3-astra` (`reasoningEffort: "xhigh"`, strictly independent cross-family cold-start referee; read-only)
- **Date:** `2026-12-25`
- **Scope:** Milestone 1 (`LEVIN_BRIEFING_DOSSIER.md` + `LEVIN_BRIEFING_DOSSIER.pdf`) and Milestone 2 (`MANUSCRIPT.md`, `main.tex`, `references.bib`, `main.pdf`, `paper.json`, `reproduce.py`, `THEOREM_CITATION_APPENDIX.md`, `receipts/foundation_theorem_inventory.json`)
- **Archive Note:** Verbatim R1 audit output archived below with absolute local workstation filesystem prefixes converted strictly to repository-relative paths per the zero-path-leak custody policy.

---

# R1 VERDICT: REVISE

**0 P0 / 17 P1 / 3 P2**

## Story Emerging from the Data

The central question was whether the briefing and manuscript faithfully connect the mathematical foundations, experimental results, and proposed collaboration with Michael Levin. The answer is mixed. The underlying research records are substantially reproducible, and the authors have preserved an unusually strong record of negative results.

The principal problem is scientific compression. Several passages turn conditional mathematical statements into general physical conclusions, exploratory comparisons into confirmed discoveries, or plausible explanations into established mechanisms. The briefing also promises a biological measurement capability whose full requirements exceed the proposed input data.

The synthesis remains viable. I recommend correcting the specific claims below, regenerating both PDFs, and conducting a narrowly scoped verification round. I found no reason to restart the underlying research program.

# Technical Details & Receipts

## 1. Verification matrix

| Audit domain | Verdict | Independently verified |
|---|---|---|
| Charter, publishing protocol and references | **FAIL** | Charter digest matches. All four boundaries present, with enforcement issues below. All 11 charter reference groups reproduced, encompassing 13 works. Two inherited bibliographic errors. Draft manifest has 1,746/1,920 abstract characters, 124/124 proven theorem references and 3/3 correct receipt digests. |
| Lean formal accuracy | **FAIL** | Foundation `e1b0a5c93` confirmed. 3,945 nodes, 3,944 proven, one legacy assumption, zero recorded `sorry`. All 29 curated modules and 252 declarations verified. Several prose statements exceed their corresponding theorem premises. |
| Empirical accuracy and provenance | **FAIL** | Molecular, GoC, U10, FoldCore, Phase 12C and developmental records located and checked. Primary outcome counts substantially match. Statistical attribution, control interpretation and causal explanations require correction. |
| Cross-document consistency, offline reproduction and leaks | **FAIL** | Both reproduction commands pass identically. Both PDFs render and extract successfully. Zero workstation-path leaks. One incorrect dossier digest, inconsistent versions and incomplete correspondence between manuscript editions. |

### Artifact key

Line references below use these abbreviations.

- **D** — `papers/ingressing_the_platonic_manifold/LEVIN_BRIEFING_DOSSIER.md`
- **M** — `papers/ingressing_the_platonic_manifold/MANUSCRIPT.md`
- **T** — `papers/ingressing_the_platonic_manifold/main.tex`
- **P** — `papers/ingressing_the_platonic_manifold/paper.json`
- **B** — `papers/ingressing_the_platonic_manifold/references.bib`
- **A** — `papers/ingressing_the_platonic_manifold/THEOREM_CITATION_APPENDIX.md`

## 2. Detailed findings

### P0 — Critical

**None identified.** I found no evidence of fabricated primary experimental receipts, compromised sealed cohorts, introduced Lean proof holes, or workstation-path disclosure.

### P1 — Material corrections required

**P1-1 — False signed molecular-similarity inequality**

**D:33,37.** The claimed chain `−1/3 ≤ Tanimoto ≤ Hodgkin ≤ Carbo ≤ 1` omits the nonnegative-overlap premise. The briefing's own opposite-charge witness gives Tanimoto `−1/3` and Hodgkin and Carbo `−1`, contradicting the chain.

`Foundation/Rung2_Matter_3D/MolecularFieldGeometry.lean:747–752` explicitly requires positive self-overlaps and nonnegative cross-overlap. `Foundation/Rung2_Matter_3D/DarbouxEnsembleGeometry.lean:1219` also specializes the `exp(−2)` coefficient to `chiralTetCloud`.

**Fix:** Separate the signed Tanimoto bound from the nonnegative similarity ordering. Identify the attenuation coefficient as an explicit tetrahedral witness.

**P1-2 — Joint-ascent count and missing hypotheses**

**M:47–51, T:85–89, A:23,91–97.** M reports `JointCoherenceAscent.lean` has "8 nodes." The registry and appendix contain **3**.

`Foundation/Rung0_Substrate/JointCoherenceAscent.lean:222` requires the specified phase and bond differential equations. The prose additionally describes a convex maintenance cost for arbitrary nonzero `r` and a metric containing `1/η` while admitting `η=0`.

**Fix:** Change `8` to `3`, specify solutions of the displayed dynamics, require `r>0` for convexity and `η>0` for the metric. Identify `η=0` as the frozen control. Retain the discrete update and stabilization premises alongside the step bound.

**P1-3 — Overstated formal separation of the three free energies**

**M:32,53–61, T:103–112, D:134.** "Exact algebraic bridges" and "minimized uniquely at the Gibbs state (`equilibriumFreeEnergy_le`)" overstate the cited result.

`Foundation/Rung0_Substrate/FiniteNonequilibriumFreeEnergy.lean:77–82,127–138` proves the finite strict-distribution identity for nonzero inverse temperature and the inequality for positive inverse temperature. The cited inequality does not establish uniqueness.

**Fix:** Remove the uniqueness attribution or cite its separate proof. Label variational free energy as the literature definition. State the conditional thermal-capital relation from `Foundation/Rung0_Substrate/ThermalJointCoherenceAscent.lean:259–263`. Avoid claiming a general formal identification with variational inference.

**P1-4 — Incorrect sign attribution in the spectral divergence theorem**

**T:107,112.** The phrase "both ... under strictly growing living bonds" is false for the first witness.

`Foundation/Rung0_Substrate/SpectralFreeCoherenceCapital.lean:3293` distinguishes an aligned overcost bond with negative derivative from a second witness with strictly positive bond derivative.

**Fix:** Separate the two instantaneous sign reversals. Restrict the growing-bond assertion to witness B and the derivative claims to `t=0`. State the distinct dynamics under which each capital ascends.

**P1-5 — Maxwell unification overgeneralized**

**D:89, M:70–73, T:121.**

- "Arbitrary Clifford Mother energies" requires reciprocal links, explicitly stipulated in `Foundation/Rung0_Substrate/MaxwellMetriplecticUnification.lean:279–286`.
- "Gradient flow toward a rank-1 projection" omits the preserved complementary block in `Foundation/Rung0_Substrate/MaxwellMetriplecticCore.lean:2841–2844`.
- The discrete zero-production theorem establishes bond-step immobility. The continuous theorem additionally establishes vanishing spin velocities.

**Fix:** Restore reciprocity, describe the affine transport target, and separate continuous and discrete conclusions.

**P1-6 — Stationary coexistence presented as biological collapse prevention**

**D:17,75,93,147, M:79–85, T:107,180, P:20,183.** "Preventing rank-1 consensus collapse" and "Why Living Tissues Do Not Collapse" exceed the theorem.

`Foundation/Rung0_Substrate/SpectralFreeCoherenceCapital.lean:99–121` establishes a zero-field Bessel-profile variational result, a sufficient local threshold on a four-oscillator ring and an exact positive-bond stationary solution with zero bond drift. The partial-range saddle classification is numerical.

**Fix:** Say that the objective admits a noncollapsed stationary configuration under specified conditions. Mark biological preservation and dynamical stability as hypotheses. Separate numerical saddle evidence from Lean-proven results.

**P1-7 — Horizon and peptide theorem scope**

**M:104–105, T:140.** "Exact conical-deficit replica cancellation" omits the minimally coupled heat-kernel ansatz. The horizon monotonicity is a single-bond, fixed-area relationship. Peptide dominance compares equilibrated couplings at a fixed conformation.

See `Foundation/Rung2_Matter_3D/BlackHoleEntropySakharovAreaLawAndHorizonCoherence.lean:58–66,101–114` and `Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean:519–524`.

**Fix:** Restore the ansatz, nonminimal contact correction, fixed-area dependence and fixed-conformation equilibrium comparison. Preserve the Candidate Framework designation.

**P1-8 — Passive-observation impossibility and clinical verdict overstated**

**D:120–122,146, M:157–160, T:156.** "Active perturbation ... is mathematically necessary" exceeds `Foundation/Rung0_Substrate/GoCMeasurementInvarianceAndPoiseLaws.lean:998–1013` (`N6-L`), which establishes an equal-time covariance ambiguity for the specified linear stationary model.

`Foundation/Rung0_Substrate/GoCMeasurementInvarianceAndPoiseLaws.lean:859–869` (`N4-L`) concerns component SNR and retained count as baseline deviation increases.

`geometry-of-consciousness/experiments/2026-12-prios-ecog-v08/VERDICT.md:15–16` distinguishes **INCONCLUSIVE — MANIPULATION CHECK UNMET** for the paired comparison from the `0/14` single-state null.

**Fix:** Restrict both mathematical statements to their actual observables and restore both clinical verdicts in M and T.

**P1-9 — Wet-lab handoff promises unsupported measurement capability**

**D:124,165, M:162, T:156.** "Zero-dependency," "sampling-rate invariant" and "requiring only ... perturbation timestamps plus sham/gap-junction-blocked negative controls" misdescribe the full battery.

`geometry-of-consciousness/protocols/perturbational-v09.md:27–28,48–50,67` requires explicit monitoring and body variables, intervention and closure controls, and paired perturbation orders. The `0.523%` result measures synthetic decay-time spread. The `LP-04` intake specification (`experiments/exp_levin_goc_01/WETLAB_INTAKE_SPEC.md:98–104`) explicitly distinguishes the reduced and full batteries.

**Fix:** Offer the reduced battery where appropriate, reserve `full4` for eligible recordings, remove "zero-dependency," and identify the specific synthetic sampling-rate endpoint.

**P1-10 — Confirmatory and exploratory molecular statistics conflated**

**D:48, M:120,180, T:148.** The reported `+7.08..+7.99 pp` range shares an inappropriate Holm-7 attribution.

`platonic-manifolds/papers/02_3d_molecular_resonance/FINDINGS_R3D_v3.md:26,32,297–298,328–336` establishes:

| Comparison | Correct interpretation |
|---|---|
| Nyström `+7.08 pp` | Confirmatory Holm-7 ≤ `0.0007` |
| Nyström `+7.99 pp` | Post-audit regularization diagnostic |
| Standalone loss `4.55 pp` | Adjusted `p=0.436752`, nonsignificant |
| Standalone loss `11.19 pp` | Adjusted `p≤0.0032` |
| Darboux `+4.07 pp` | Composite improvement |
| Matched local-frame increment | `+1.35 pp`, `p=0.0802` on Cohort A |

The extended convergence check covered five of twenty repeats.

**Fix:** Separate primary tests from diagnostics, remove the blanket "lost significantly," and qualify convergence and local-frame attribution.

**P1-11 — Molecular evaluation units and matched controls**

**D:55–58,144, M:122–123, T:149,180, P:20,180.**

- `300 pairs × 4 templates = 2,400` omits the two members per pair.
- `static_e2e ≥ live` contradicts OLMo's `46.38% < 46.58%`. Qwen does favor static, `31.13% > 29.67%` (`platonic-manifolds/results/molecular_2d_compositional_atlas/RESULTS.md:64`).
- `platonic-manifolds/experiments/molecular_3d_reconstructed/TARE3D_RESULTS.md:68–81,132–141` distinguishes `99.44%` pair correctness from `99.72%` individual accuracy. Blind-2D scores `0%` and `50%` respectively. Sign-only and magnitude-shuffled baselines also reach `99.44%` pair correctness.

**Fix:** Correct the arithmetic, give both static comparisons, identify scoring units and tied controls, and identify the `93.89%` chiral result as Qwen-specific. Preserve the exploratory tier in summaries.

**P1-12 — Phase 12C mechanism presented as established**

**D:113,145, M:140,182, T:180, P:181.** "Due to empty-row dilution" promotes a proposed mechanism to a measured causal conclusion.

`living-mind/experiments/phase12c_u10_language/PHASE12C_U10_LOCK_NOTE.md:39,110,127` explicitly identifies "source-consistent hypotheses pending internal instrumentation in `U11`."

**Fix:** Preserve the falsification at both vocabulary scales. Describe dilution as a possible explanation for the full-vocabulary silence and distinguish the separate small-vocabulary hypothesis.

**P1-13 — Pending work represented as completed verification**

**D:14,153,157,166, M:6,200, T:169–173,183, P:173.** "Everything below is already verified," "each preregistered ... independently audited," and "integrated receipts from LP-02..04" conflict with pending integration slots and empty draft audits.

Additionally, `papers/ingressing_the_platonic_manifold/reproduce.py:460–477,556–584` verifies inventory and selected manifest properties and excludes PDFs from its text scan.

**Fix:** Mark sibling experiments and diagrams as prospective. Describe the script's actual verification scope. Keep the draft hold until independent audit receipts exist.

**P1-14 — Planarian evidence assigned an unsupported storage mechanism**

**D:105.** "Proving that memory can persist in distributed non-neural tissue geometry rather than fixed synaptic weights" exceeds the experiment.

Shomrat and Levin (2013, `PMID: 23821717`) reports behavioral evidence of memory retrieval in a savings paradigm following regeneration. It does not establish the anatomical storage mechanism.

**Fix:** State the observed persistence and identify distributed non-neural storage as a hypothesis motivating the computational analogy.

**P1-15 — Two inherited charter bibliography errors**

**D:76–77,206–207, M:219–220, B:65–83.** These faithfully reproduce errors in `coherence-lattice/docs/LEVIN_BRIDGE_PAPER_SERIES_CHARTER.md:20–21`.

| Entry | Required correction |
|---|---|
| "Levin, M. (2019) ... 57, 35–44" | **Jessica L. Whited and Michael Levin**, volume 57, pages **61–69** (`PMID: 31442749`) |
| Durant et al. `10.1016/j.bpj.2017.03.031` | **`10.1016/j.bpj.2017.04.011`** (`PMID: 28538159`) |

**Fix:** Correct both manuscript editions, dossier and BibTeX. Record a corresponding charter erratum with updated provenance.

**P1-16 — Incorrect bridge-audit SHA-256**

**D:178.** The printed value contains 65 hexadecimal characters, including an extra `7` in `...b258c210917f300...`.

Direct hashing agrees with **P:166 and A:13**.

**Fix:** Replace the dossier digest with:

```text
f33b8f1f24841db2997d4b05c118e2d4b258c21091f300ec55d1008da66c1085
```

**P1-17 — FoldCore symbolic benchmark scope**

**D:107, M:139, T:153.** "100% across Suites 1–6" combines two different evaluations.

`coherence-llm/benchmarks/run_detachable_shell_benchmark.py:642–655,663–669,712–743,773–797` runs five symbolic baseline suites, followed by a separate cross-family experiment containing two unplugged checks, four transfer checks and two return checks.

**Fix:** Report those denominators explicitly. Describe the native `25/25` as checks across four causal probes. Preserve the successful transfer and digest-invariance results.

### P2 — Non-blocking improvements

**P2-1 — Version consistency.** M:6 and T:38 identify `0.1.0-backbone`, while P:5 uses `0.1.0`. Adopt one canonical version or explicitly separate the release version from its editorial designation.

**P2-2 — Condensed PDF omits falsification details.** M:188–194 contains four explicit cross-scale kill conditions, while T:169–185 retains only a subset. The plain bibliography style also suppresses DOI and arXiv fields. Add a compact falsification table and visible reference identifiers.

**P2-3 — Executive reading time.** D:1,10–20 advertises a fifteen-minute briefing. The rendered dossier contains approximately 5,917 extracted words across fourteen pages. Mark a shorter primary reading path and move detailed receipts and secondary results into explicitly optional reading.

## 3. Independent verification receipts

### Formal inventory — PROVEN (Lean 4), registry and source inspection

| Property | Verified value |
|---|---:|
| Foundation commit | `e1b0a5c93df450fb049da6a16b5cd41e6ce69c04` |
| Registered declarations | 3,945 |
| Proven | 3,944 |
| Assumed | 1 — `Foundation.Rung1.K_BKT` |
| Recorded `sorry` | 0 |
| Rung 0 / 1 / 2 / 3 | 3,571 / 2 / 367 / 5 |
| Curated modules / declarations | 29 / 252 |
| Maxwell / spectral / molecular / GoC | 13 / 7 / 91 / 27 |
| Manifest theorem references | 124/124 proven |

Axiom set verified as `propext`, `Classical.choice`, `Quot.sound`.

`generated/bridge_audit.json` reconciles exactly (`spine_law_strict = 612`, `standalone_mathematics = 2,605`, `spine_conjunction_bundle = 158`, `unrooted = 310`, `controller = 130`, `primitive_mention_only = 51`, `eft_interface_bridged = 40`, `scaffold = 39`).

### Empirical verification

- Molecular `c82a6086`: R3D v1.1 `4/10`, v2 `2/8`, v3 `2/7`, corrected H8 failure preserved; `4c743716` M3D-27 pre-run confirmed.
- GoC `0ccae2b`: `protocols-v0.9 @ 2bd1c7d` confirmed; calibration recomputed from 320 runs (`98/100` sensitivity, `0/220` FPR, identical without `late-C`); NHD-REM `0/16` and PRIOS `0/14` single-state / inconclusive paired confirmed; sealed cohorts `EPCTL13–29` (`N=17`) and `ds004541` (`N=7`) confirmed untouched.
- U10 `b29b1c6f` (`e7bf5363…`, `74` exports, `341` theorems, `1,604` checks), FoldCore `1b8bbe47..c35c63d` (`365,146` B, `c9ec0da6…`, `35/35`, `30/34`), Phase 12C `d3089a53` (`HC2` falsified at both scales), U11 Stage 1 pending R3 (no shell credit), and developmental organism `main @ 842f76c` / `research/do18 @ 297f5b8` (`DO-01R 67.85% < 70%`) confirmed.

### Publishing, reproducibility, PDF and workspace integrity

- Both `python3 -I -B` and `python3 -I -B -O` runs of `reproduce.py` passed identically (`exit 0`).
- Charter (`617328da...`), registry (`031ffb6d...`), theorem appendix (`305447e9...`), theorem inventory (`7a4655e0...`), 20/21 dossier digests, and 10/10 sibling empirical receipt digests matched.
- `LEVIN_BRIEFING_DOSSIER.pdf` (14 pp.) and `main.pdf` (8 pp.) readable and extractable; zero workstation-path or username leaks in text, raw binary, or decoded PDF objects; empty Git diff, `?? papers/ingressing_the_platonic_manifold/`.

## 4. Round 2 disposition

**REVISE both milestones before external circulation.** Preserve the existing empirical receipts and formal inventory. Restrict R2 to verification of the seventeen material corrections, regenerated PDFs, reference reconciliation and unchanged offline reproducibility.

The three P2 observations are non-blocking. No additional general adversarial round is warranted.
