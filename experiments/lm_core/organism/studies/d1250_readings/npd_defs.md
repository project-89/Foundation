# NPD: what it is, what each version measures, and what a sound definition needs

Research report, 2026-11-12. Read-only on both repositories. Scripts, outputs and file lists are in
`/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_defs/` (listed in section 9).

Evidence labels: PROVED (kernel or exact argument, where), MEASURED (data file present and traced),
REPRODUCED (my own script in the scratch folder), DERIVED (informal mathematics given here), ASSERTED (stated in the
corpus without support), WRONG (with the reason), NOT FOUND.

Short paths: `CL` = `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`,
`FD` = `/Users/parzival/workspace/foundation-lean-integrate2`, `CANON` = `CL/papers/current/lattice_theory/canon/v4_2026-02-14`
(the Def 1.4–1.8 text, lines 74–137, is identical in canon v1, v2, v3 and v4; checked by diff).

---

## 0. Findings in one page

1. **There is no single NPD.** I found 28 distinct definitions under the name (27 computations plus the conceptual 2025 chat definition), reading five different
   kinds of object: a trajectory across smoothing windows, an instantaneous phase snapshot on a graph, a bare cluster
   count, the spectrum of the coupling matrix, and an ensemble of resting states. The acronym has five expansions
   (Nested PLM Depth, Nested Phase Depth, Nonlinear Phase Depth, Normalized Phase Dispersion, Number of PLM Dimensions)
   and two conventions for a flat network (0 or 1). The law's own factor, `D_npd` in `CL/papers/core/main.tex:84`, was
   never defined: the metrics appendix `main.tex:314` is an empty heading. MEASURED (code and text read); the
   main.tex definition is NOT FOUND.
2. **The canonical text, Def 1.7, is degenerate as written.** Its level PAS carries a double normalisation, so
   `PAS^(k) <= 1/|V^(k)|` and NPD is identically 0 for any network of 3 or more units. With that typo repaired it still
   returns 0 for both "one synchronised cluster" and "two separated clusters", so it cannot see depth 1. The running
   instrument `compute_NPD_canon` differs from the text in three ways (normalisation, counts levels instead of taking
   the maximum index, counts the final non-coarsening level). DERIVED, REPRODUCED.
3. **The canonical instrument does not measure nested coupling.** On two internally locked clusters it reads 2 only
   when their phase offset lies between 72.35° and 120°, and 0 otherwise; a disconnected, perfectly in-phase pair
   reads 2. It reads 0 on every nested phase pattern of a 4×4×4 hierarchy. It reads 3 on 151 of 200 uniformly random
   phase states of a sparse random graph, because a coarse super-node is weighted by its mass, not by its internal
   coherence. A single cosine gate used at every level cannot record nesting of tightly locked clusters (the merge
   window has width 2ε for ε-tight clusters). DERIVED, REPRODUCED.
4. **"Deep NPD verified (≥2 on 6/7 topologies, 3 on grids)" does not show nested coupling.** That instrument gates on
   a phase difference below 0.3 *radians* (not cosine 0.3). It reads 1 or 2 on uniformly random phases on every graph
   tested, including the complete graph. Running the published protocol with plasticity switched off (uniform
   coupling, no hierarchy of any kind) gives the same maximum NPD 2 on the kNN ring in 6/6 seeds and 2 on the 8×8
   grid in 6/6 seeds. With plasticity on, the grid reaches 3 in only 2/6 seeds. The top-level result file
   `CL/deep_npd_results.json` is truncated after the first topology. REPRODUCED, MEASURED.
5. **The spectral versions have specific defects.** The engine's `measure_npd_spec_v3` counts absolute eigenvalue
   gaps. It reads 16 on a uniform ring and 12 on a uniform torus (degenerate eigenvalue pairs make the median gap
   zero), reads a nearly flat hierarchy as 3 and a strong 3-level hierarchy as 2. The canon eigen-ratio version
   recurses only into the slow group and reads a 3-level hierarchy as 1 whenever the slowest gap is the largest.
   `effective_rank`, quoted as "≈183 distinguishable mode scales", sits near n for every graph tested and is
   *largest* for the complete graph, which has no structure at all. REPRODUCED.
6. **The 2026-09 meter-v2 `NPD_ms` is the soundest definition in the corpus but has two holes.** It is certified on
   gas, sync and planted trees. It reads depth 1 on a uniform 64-ring in 6/6 seeds (no ring or lattice null is in its
   certification beds). Its reading of a genuine hierarchy depends on the noise level: a 3-level hierarchy reads 2 only
   inside a temperature window. A structural definition I built and tested here (`D_struct`, section 7) reads
   0, 1, 2 and 3 correctly on sync, two modules, three-level and four-level hierarchies. It reads 0 on 120/120 ER, BA
   and Watts–Strogatz draws and on ring, grid and torus. REPRODUCED.
7. **The argument that NPD jumps cannot affect the flux is wrong.** `CANON/09_type1_closures.md:481` says threshold
   crossings are "measure zero in time" so "their contribution to the time-integrated flux ∫I dt is zero". A jump of
   ΔNPD changes C by `I_phase·ρ_base·β·ΔNPD` however short it is. WRONG (section 5.10). Separately, the factor
   `(1 + β·NPD)` with β = 0.1 is a postulate; the corpus already says so in
   `FD/docs/NPD_COMPLETE_2026-07-07.md` §2.3 and `FD/Foundation/Rung0_Substrate/Capital.lean:16-19`. MEASURED.

---

## 1. Scope and method

Search: `NPD|npd|nested phase depth|Nested Phase Depth|nested depth|npdProgress|shatterEnd|beta_npd|NPD_ms`, recursive,
in `CL` and `FD`.

- In `CL`, 8,082 files match (excluding the nested `foundation*` checkouts). Of these, 7,218 are in three stale
  Foundation worktrees (`CL/wt-*`), 6,930 of them certificate JSONs. Library, virtualenv and dataset noise is another
  ~70. That leaves 792 parent-corpus files
  (`npd_defs/parent_hits_core.txt`), 686 of which I dated by their first git commit (`npd_defs/dated_hits.txt`).
- In `FD`, 2,981 files match, 2,305 of them in one verdict-grid run directory (`npd_defs/foundation_hits.txt`).

I read every function that computes an NPD (the `def …npd…` hits listed in section 2), the canon definitions and
theorems that use NPD, the Foundation NPD audit docs, the Lean NPD files, and the organism instruments (QC-1, meter v2,
joint-ascent check).

I then ran each computable variant on five test networks with N = 64 (`npd_defs/cases.py`):

- (a) a synchronised random graph;
- (b) two weakly coupled clusters;
- (c) a three-level 4×4×4 hierarchy;
- (d) a ring carrying a current (twisted states);
- (e) a random network.

I added controls: stronger hierarchies, a four-level hierarchy, a flat 4-block SBM, grid, torus and complete graph, and
20 draws each of ER, BA, Watts–Strogatz and random geometric graphs.

Where a corpus module imports only numpy, I loaded it read-only by file path and called its function directly:
`canon_metrics.py`, `deep_npd_experiment.py` and `meter_v2.py`. Every other variant is copied with its source lines
cited (`npd_defs/variants.py`). Every script ran single-threaded under `nice`, numpy only, in under 90 s. No organism
code was run. `d1235` and `d1244` were not opened.

---

## 2. Inventory: every definition, with date, formula and intent

Dates are first-commit dates from `git log --diff-filter=A` unless the file header gives one.

### 2.1 Trajectory family (2025-10/11): depth across smoothing windows of one time series

| ID | Where | Date | Exact computation | Range | Meant to capture |
|---|---|---|---|---|---|
| T0 | `CL/papers/chat_insights/original_lattice_chat.md:37941-37950` | 2025-11-12 (commit) | "NPD = length of the longest chain where each faster PLM sits under a slower PLM and shares stability/winding" | – | the conceptual origin: modes at several timescales, each nested inside the next |
| T1 | `CL/experiments/coherence.py:1365-1410`; `CL/coherence_lattice/plm.py:95-119`, gate `plm.py:198-238` | 2025-10-28; 2025-11-04 | For each window W (ascending), a boolean PLM gate per time step: mean PAS_EMA ≥ 0.72–0.78, curvature ≤ a 0.99 quantile, TSI ≥ threshold, optional winding R² ≥ 0.8, then a minimum-run filter. depth(t) = longest prefix of windows gated at t. **NPD = max_t depth(t)** | 0..#windows | how many timescales are locked at once |
| T2 | `CL/coherence_lattice/core.py:432-452` `tempo_pas_and_npd` | 2025-11-04 | NPD = #{W ∈ (5, 8, 13) : mean PAS_EMA of the W-rolling-mean trajectory ≥ 0.75} | 0..3 | same, simplified |
| T3 | `CL/coherence_lattice/cgat/objective.py:200-217`; norm `cgat/prob.py:12-20` | 2025-11-04 | Band order-parameter series r_b(t). NPD(t) = number of consecutive adjacent band pairs whose Pearson correlation over the last 8 steps is ≥ 0.6. NPD = max_t. npd_norm = NPD/(B−1), which enters ρ = active_frac·(K+κ)·(1/β)·(1+npd_norm) (`objective.py:233-240`) | 0..B−1 | cross-frequency coupling between bands |
| T4 | `CL/experiments/protein_folding/scripts/01_first_fold_experiment.py:480-492`, `02_…:334` | 2026-02-10 | NPD = 2 if PAS_s2 ≥ τ₂, else 1 if PAS_s1 ≥ τ₁, else 0 | 0..2 | locking at two spatial scales |

The "sits under a slower PLM and shares stability/winding" condition of T0 is not implemented in any of T1–T4. NOT
FOUND.

### 2.2 Snapshot recursion family: coherence-gated coarse-graining of one phase state on a graph

| ID | Where | Date | Gate | Level accepted when | Value returned | Notes |
|---|---|---|---|---|---|---|
| R1 canon **text** Def 1.4–1.7 | `CANON/01_coherence_capital_product_theorem.md:78-118` | 2026-02-10 (v1), unchanged to v4 | edge ∈ E and cos Δθ ≥ τ_PLM | M_k ≥ 2 and PAS^(k) ≥ τ_PAS, with **PAS^(k) = \|(1/\|V^(k)\|) Σ_α a_α/A_tot e^{iφ_α}\|** | NPD = max{k < k_stop : …}, 0 if none; halt at the first k with M_k < 2 or no strict reduction | double normalisation (section 5.1) |
| R2 canon **instrument** `compute_NPD_canon` | `CL/coherence_lattice/metrics/canon_metrics.py:324-491` | 2026-02-22; τ default changed 0.7 → 0.30320246 on 2026-08-12 (commit 30075d04d) | cos Δθ ≥ τ_PLM (= R₀(2/π) = 0.30320246) | n_clusters ≥ 2 and PAS ≥ 0.5, where PAS = \|Σσe^{iθ}\|/Σσ (`:441`) | **npd = level+1** of the last accepted level (`:453`), not required to be contiguous. A level is recorded *before* the no-reduction stop (`:484`). Coarse node mass = Σσ, not \|Σσe^{iθ}\| (`:465`) | Vendored copies are used by z4 cert, nursery v03–v05, QC-1 and deep_substrate |
| R3 radian recursion | `CL/experiments/lattice_theory/npd_growth_rate_experiment.py:42-150`; `npd_spectral_experiment.py:338-420`; `deep_npd_experiment.py:194-288` | 2026-02-10 | **\|Δθ\| < 0.3 rad** (`deep_npd_experiment.py:212`), i.e. cos ≥ 0.955 | ≥ 2 clusters of size ≥ 2, and the size-weighted mean of within-cluster PAS ≥ 0.75 (`:249`) | npd = level+1, stops at the first failing level. Orphans go to the best neighbour cluster, or to **cluster 0 by default** (`:265`) | used for every "deep NPD" number |
| R4 a9 cyclic | `CL/experiments/lattice_theory/a9_cyclic_experiment_v3.py:98-140` | 2026-02-10 | level 0: \|Δθ\| < 0.3 rad on edges, clusters ≥ 2 | higher levels: greedy grouping of cluster mean phases within 0.6 rad, **ignoring the graph**, with no PAS gate | 1 + number of reducing meta-levels | uses β_npd = 1.0 (`:140`) |
| R5 living lattice | `CL/coherence_lattice/living/scatter.py:580-665`; τ default 0.7 at `:90` | 2025-12-13 / 2026-02-18 | cos Δθ ≥ 0.7 | mean cos between adjacent super-nodes ≥ τ/2 | count | the docstring expands NPD as "Normalized Phase Dispersion"; coarse adjacency survives only one level, so **NPD ≤ 1** (section 5.4) |
| R6 protein vector version | `…/protein_folding/scripts/04_unified_product_fold.py:266-279` (and 03–13); spatial level 0 in 37–51 (e.g. `51_adaptive_torsion.py:2492`) | 2026-02-10 / 02-25 | dot(x_i, x_j) ≥ τ on K-edges | weighted centroid norm ≥ τ_PAS | k+1, counted before the reduction check | an S^{d−1} analogue of R2 |
| R7 Lean structural `npd` | `FD/Foundation/Rung0_Substrate/NestedDepth.lean:198-203` | 2026-07-08 | abstract component-count function comp : ℕ→ℕ | PAS gate omitted (an upper bound for R2) | comp n < 2 → 0; comp n = n → 1; else 1 + npd(comp n) | PROVED: `npd_le` (`:238`), `npd_eq_zero_iff` (`:224`), `splits_mono` (`:166`), `splits_of_cut` (`:176`) |
| R8 Lean `npdProgress` | `FD/…/NestedDepthProgress.lean:34-46` | 2026-09-29 | same | a level counts only if 2 ≤ comp n < n | – | PROVED: npd = npdProgress + shatterEnd (`:58`); 0 ≤ npd − npdProgress ≤ 1 (`:79-85`); two-cliques vs two-nodes witnesses (`:103-118`) |
| R9 hierarchical capacity HC(G) | `CANON/06_deep_npd_theorem.md:67-76`, recipe `:460-470` | 2026-02-10 | – | λ₁(G^(k))/d_max(G^(k)) < c_cross = 0.343 | number of levels that pass | G^(k) is "the k-th coarsened graph under the natural clustering". The clustering and its cluster number are unspecified, so HC is not well defined |
| R10 heat-kernel NPD_heat | `CANON/09_type1_closures.md:346-460` (Def 2.5, 2.7, 2.8) | 2026-02-18 | soft adjacency σ_β(cos Δθ − τ)σ(a_i)σ(a_j) | Σ_k σ_β(N_eff^(k)(t*) − 1.5)·σ_β(PAS_heat^(k) − τ_PAS), with N_eff = tr e^{−t*L} | real | t*, β and K_max are not fixed. Levels k ≥ 1 ("heat-kernel soft cluster assignments") are not constructed |

### 2.3 Count proxies presented as depth

| ID | Where | Date | Formula |
|---|---|---|---|
| C1 | `CL/experiments/lattice_theory/canon/v4_2026-02-14/59_dynamical_quantum_origin_verification.py:126-156` ("Number of PLM Dimensions") and `CANON/14_universal_plm_manifold.md:760-768` (Cor 7.3) | 2026-02-18 | **NPD = (number of clusters) − 1**, clusters being components with cos Δθ > 0.3 |
| C2 | `CL/experiments/lattice_theory/winding_empirical_closure.py:160-179` (real-valued, normalised by log₂ n; this is the `npd_norm` in the fingerprint F_t of canon docs 10, 11 and 14); `CL/experiments/resonance_model/141_annealing_lambda_noise.py:371-381` (integer) | 2026-02-10; 2026-02-25 | NPD = log₂(cluster count) |
| C3 | `CL/lattice_engine/portal/backend/anatomy.py:111-200` (`NPD_rec`) | 2026-04-23 | Graph-free. Peaks of a 72-bin smoothed phase histogram above mean + 0.5σ (`:47-48`) give m₀; cluster means are re-histogrammed. Returns m₀ itself if there is no strict reduction, otherwise the ladder length. Flat = 1 |

### 2.4 Coupling-spectrum family (reads K only, not phases)

| ID | Where | Date | Formula | Flat value |
|---|---|---|---|---|
| S1 | `CANON/04_npd_spectral_theorem.md:86-96` (Def 3.2) | 2026-02-10 | number of tiers of spec(L_K)\{0}, split by absolute gaps ≥ γ_gap | 1 (one tier) |
| S2 | `CANON/04_npd_spectral_theorem.md:98-130` (Def 3.3); code `CL/experiments/lattice_theory/npd_spectral_experiment.py:118-292` | 2026-02-10 | Pick the largest jump ratio λ_{k+1}/λ_k (or its "enhancement" over the uniform-K baseline). It counts if ≥ 1.5 (≥ 3 without baseline). Then **recurse only into the slow group** | 0 |
| S3 | `npd_spectral_experiment.py:294-333` | 2026-02-10 | #positions where (ratio/baseline ratio) > 2 | 0 |
| S4 | `CL/lattice_engine/src/npd.rs:234-257` `measure_npd_spec_v3` (capped variant `:266-274`) | 2026-04-26; uncapped 2026-07-08 | 1 + #{absolute gaps of positive eigenvalues > 10·median gap and > 0.3·max gap} | 1 |
| S5 | `FD/experiments/ep_kuramoto/deep_substrate.py:256-273` | 2026-07-08 | 1 + #{multiplicative jumps > 3} after flooring, then clamped | 1 |
| S6 | `deep_substrate.py:326-349` `realized_npd_eigvec` | 2026-07-08 | 1 + #{planted tiers recovered by k-means on the low eigenvectors with accuracy ≥ 0.85}. **Needs the true labels**, so it exists only for planted arms | 1 |
| S7 | `npd.rs:186-211` `effective_rank` = exp(−Σ p_i ln p_i), p_i = λ_i/Σλ | 2026-04-26 | real in [1, n−1] | n−1 |
| S8 | `CL/docs/research_atlas/topic_atlas.md:144` | 2026-05-11 | # eigenvalue gaps above γ_gap = 0.1 | – |
| S9 | `CL/experiments/resonance_model/142_annealed_generation.py:305-333` | 2026-02-25 | thresholds on entry counts of \|K\|, \|K²\|, \|K³\| | 1..4 |

### 2.5 Ensemble family

| ID | Where | Date | Formula |
|---|---|---|---|
| E1 `NPD_ms` | `FD/experiments/lm_core/meter_v2/meter_v2.py:61-80`; doc `:1-24` | 2026-09-29 | Take S ≥ 128 independent settles. P_ij = sign(PPC)·√\|PPC\| of θ_i − θ_j, where PPC is the debiased pairwise phase consistency over the ensemble. Build an average-linkage (UPGMA) dendrogram on 1 − P. NPD_ms = number of plateaus at component count c with 2 ≤ c < n and similarity width ≥ W_MIN = 0.15 |

### 2.6 Uses of the name that are not an observable

- `NPD-Fold`: `CL/coherence-lattice-compression/docs/analysis/NPD_FOLD_HIERARCHICAL_COARSENING_DESIGN_2026-08-27.md:1-40`,
  `FD/…/FoldRuntimeNPDComposition.lean`, `NestedFoldComplexity.lean`. This is a cache hierarchy with designed depth
  D = ⌈log_c(T/W)⌉.
- `NestedAddressCount.lean` (addrCount = ∏ m_ℓ): a counting ceiling only.
- `UniversalCoherenceProduction.lean:49-67`: `npdCapital = capital · (1 + β·npd)` with an abstract depth.
- `PersistenceQualifiedRichness.lean:34-60`: separate types `CanonDepth`, `SpectralGapDepth`, `RecursivePhaseDepth`,
  so the different NPDs cannot be confused in Lean. This is good practice, and none of the Python instruments has an
  equivalent. MEASURED.

### 2.7 Acronym and convention drift

| Expansion | Where |
|---|---|
| Nested PLM Depth | most sources (e.g. `plm.py`, canon 01, NestedDepth.lean) |
| Nested Phase Depth | `CL/journal/2025-11-27-eeg-plv-vs-alpha-plv-word-dtw.md:190` |
| Nonlinear Phase Depth | `CANON/04_npd_spectral_theorem.md:5`; `CL/journal/theory/2026-02-09-npd-growth-rate.md:9` |
| Normalized Phase Dispersion | `scatter.py:581`; `CL/journal/theory/2026-02-14-living-lattice-canon-alignment-audit.md:102` |
| Number of PLM Dimensions | `59_dynamical_quantum_origin_verification.py:128` |

Flat or fully synchronised reads **0** in R1–R8, E1 and C1. It reads **1** in S1, S4, S5, S6, C3 and in
`CL/papers/current/COHERENCE_THEORY_OF_CONSCIOUSNESS.md:134` ("NPD = 1 means global synchrony"). MEASURED.

---

## 3. Where NPD enters the program, and what was measured

| Use | Variant actually used | Outcome (label) |
|---|---|---|
| ρ = N_active·K̄·B_fb·(1+β·NPD), β = 0.1 (`CANON/01…:164-172`) | R1 in text, R2 in code | β and the linear form are a postulate (`FD/docs/NPD_COMPLETE_2026-07-07.md` §2.3; `Capital.lean:16-19`). MEASURED (text) |
| Metastable band M = {τ_low ≤ I_phase ≤ τ_high, **NPD ≥ 1**} (`CANON/01…:573`) | R1 | Under R1 as written, NPD ≡ 0, so M is empty. With the PAS typo fixed, NPD ≥ 1 needs two strict reductions (section 5.1). The band theorems therefore concern an empty or very thin set. DERIVED |
| "Deep NPD verified" (`CANON/06…:527-544`; `CANON/01…:895, 1186-1189`) | R3 | Section 5.5: reproduced without any plasticity. REPRODUCED |
| Spectral NPD theorem: "growth of NPD is a theorem" (`CANON/04…:589`), NPD_spec = NPD (Thm 6.1, `:454-492`, proof sketch) | S2 vs R3 | The document's own data show NPD_spec = 0 throughout dynamics while NPD_rec = 1 (`:629-640`; K ratio 1.01–1.03). The equivalence is ASSERTED and contradicted by its own MEASURED data |
| Winding-law fingerprint F_t = [I_phase, ρ_norm, npd_norm, K̄_norm] (canon 10, 11, 14) | C2 (log₂ cluster count) | "Orthogonal turns at ΔNPD events" are turns at changes in cluster count. MEASURED (code) |
| exp135 "NPD = 2 emerges when hierarchical structure forms" (`CL/journal/theory/2026-02-22-exp135-canon-grounded-coherence.md:74-78`) | R2 | By section 5.2, R2 = 2 is what two modules at a 72–120° offset, or a disconnected in-phase pair, produce. It is not evidence of two nested levels. DERIVED reinterpretation (not re-run) |
| Engine capital `capital_with_npd`, "NPD ~ 5 clamp hid 183 mode scales" (`NPD_COMPLETE` §1.4, §3.6) | S4, S7 | S7 is ≈ n for all graphs and largest for the complete graph (section 5.7). The "183 scales" reading is WRONG |
| QC-1, nursery organisms (`FD/experiments/lm_core/nursery_gate_v0/thesis_capital/PREREG.md:13`; meter v2 doc `meter_v2.py:7` "identically 0") | R2 on full and quotient graphs | `artifacts/qc1_registered/replay_v03.json`: full_NPD is non-zero in 34 of 2,400 trained entries (means ≤ 0.5) and 9 of 180 pre entries. v0.5: 0 in all 1,120. "Identically 0" is overstated; "≈ 0" is right. MEASURED |
| Meter v2 replay (`FD/experiments/lm_core/meter_v2/artifacts/meter_v2_registered/analysis.json`) | E1 | Token `METER_V2_DOES_NOT_TRACK`; shuffled-coupling controls show as much NPD_ms occupancy as native. MEASURED |
| Joint-ascent instrument check (`FD/experiments/lm_core/theory/joint_ascent/npd_dynamics.log:5-14`) | R2 | Two synced modules read 0 at 30°, 1 or 2 at 85°, 0 at 150°. Matches section 5.2. MEASURED and REPRODUCED |

---

## 4. Behaviour on the five test networks (REPRODUCED; `npd_defs/run_cases_out.txt`, `follow3_out.txt`, `follow5_out.txt`)

### 4.1 Snapshot variants (one phase state on the graph)

τ values are the corpus defaults: R2 τ = 0.30320246 (cos), τ_PAS = 0.5; R3 0.3 rad, 0.75; R5 0.7.

| Case / state | R1 text | R1 text, PAS fixed | **R2 instrument** | R7 Lean npd | R8 progress | R3 radian | R4 a9 | C1 clusters−1 | C3 NPD_rec | R5 living |
|---|---|---|---|---|---|---|---|---|---|---|
| (a) ER(64, .15), all in phase | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **2** | 0 |
| (b) two modules, offset 30° | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| (b) offset 100° | 0 | 0 | **2** | 2 | 1 | 1 | 1 | 1 | 2 | 0 |
| (b) offset 150° | 0 | 0 | **0** | 2 | 1 | 1 | 1 | 1 | 2 | 0 |
| (c) 4×4×4 hierarchy, 5 nested phase patterns | 0 (all) | 0 (all) | **0 (all)** | 0 (all) | 0 (all) | 1, 0, 0, 0, 0 | 1, 1, 0, 1, 1 | 0 (all) | 2, 2, 13, 2, 7 | 0 |
| (d) ring k=4, twist q = 0 / 3 / 12 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/2 | 0/0/1 | 0/1/0 | 0/2/0 | 0/0/5 | 1/11/3 | 0 |
| (e) ER(64, .1), uniform random phases | 0 | **2** | **4** | 4 | 3 | 1 | 3 | 13 | 15 | 0 |

The expected answers are 0 for (a), 1 for (b) (at any offset that is visibly split), 2 for (c), 0 for (d) and 0 for
(e). No snapshot variant gets (c), and only R8 gets (b) and (e) roughly right.

Uniform random phases ("gas"), 200 draws per graph (`follow1_out.txt`). Histograms are over NPD = 0, 1, 2, …:

| Graph | R2 instrument | R3 radian | R8 progress |
|---|---|---|---|
| ER mean degree 4 | [28, 0, 5, **151**, 15, 1] | [0, 107, 93] | [0, 5, 164, 26, 5] |
| ER mean degree 6 | [10, 0, 62, 125, 3] | [0, 97, 103] | [5, 66, 126, 3] |
| ER mean degree 10 | [108, 0, 78, 14] | [0, 87, 113] | [96, 90, 14] |
| ER mean degree 20 | [199, 0, 1] | [0, 179, 21] | [197, 3] |
| 8×8 grid | [180, 0, 0, 7, 13] | [0, 162, 38] | [0, 0, 67, 100, 24, 7, 2] |
| complete | [200] | [114, **86**, 0] | [200] |

Thermal settles (`run_cases_out.txt`, last block): at T = 1, R2 reads 2 or 3 in 13/32 settles of the uniform ring and
in 9/32 settles of the random graph.

### 4.2 Coupling-only variants

| Network | S2 eigen-ratio (no base / uniform base) | S4 NPD_spec_v3 | S7 effective rank | S9 walk | **D_struct (R=2)** (this report) | D_cont |
|---|---|---|---|---|---|---|
| (a) ER(64, .15) uniform K | 0 / 0 | 1 (= flat) | 58.4 | 4 | **0** | – |
| complete graph | 0 / 0 | 1 | **63.0** | – | **0** | 0 |
| (b) two modules, K_out .05 | 1 / 1 | 2 | 59.9 | 4 | **1** | – |
| (c) hierarchy K 1/.1/.01 | **1** / 1 | 3 | 58.1 | 3 | **2** | 1.57 |
| hierarchy K 1/.02/.0005 | 2 / 2 | **2** | 51.6 | – | **2** | 2.00 |
| four-level 8\|4\|2 hierarchy | **1** | **2** | – | – | **3** | – |
| flat SBM, 4 blocks | 0 / 0 | 2 | 58.5 | – | **1** | – |
| (d) ring k=4 | **1** / 0 | **16** | 53.9 | 3 | **0** | – |
| 8×8 torus | 0 / 0 | **12** | 55.4 | – | **0** | – |
| (e) ER(64, .1), K ~ U[.5, 1.5] | 0 / 0 | 1 | 54.8 | 4 | **0** | – |

Correct values are 0, 0, 1, 2, 2, 3, 1, 0, 0, 0 for S-family conventions shifted to flat = 0. Sources:
`run_cases_out.txt`, `follow3_out.txt`, `follow4_out.txt`.

A hierarchy sweep K = (1, x, x²) (`follow6_out.txt`) shows S4 reads 3 already at x = 0.5, where the spectrum is
0, 16, 20, 22 and nearly flat. The effective rank falls monotonically from 63.0 (x = 1) to 48.8 (x = 0.003), so it
*decreases* as depth increases. D_struct(R=2) steps 0 → 2 at x = 0.1, and D_cont rises smoothly
0 → 0.33 → 0.85 → 1.57 → 2.00.

### 4.3 Ensemble variant NPD_ms (S = 128–256 settles, Euler–Maruyama, dt 0.02, 2,500 steps)

| Network | T = 0.02–0.05 | T = 0.1–0.2 | T = 0.3–0.5 | T = 1 | Expected |
|---|---|---|---|---|---|
| (a) ER uniform | 0 | 0 | 0 | 0 | 0 |
| (b) two modules, K_out .05 | 0 | 0 | 0 | 0 | 1 |
| two modules, K_out .01 / .002 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 |
| (c) hierarchy 1/.1/.01 | 0 | 0 | 0 | 0 | 2 |
| hierarchy 1/.02/.0005 | 1 | 1 | **2** | 1 | 2 |
| hierarchy 1/.005/.00005 | **2** | **2** | 1 | 1 | 2 |
| (d) ring k=4 (3 seeds at S=256, plus 2 runs at S=128) | **1,1,1 / 2 / 2** | **1,1,1 / 2 / 2** | 0–1 | 0 | 0 |
| ring k=2 (3 seeds) | 1, 2, 0 | 0, 1, 0 | – | – | 0 |
| 8×8 grid, 8×8 torus | 0 | 0 | 0 | 0 | 0 |
| (e) ER, random K | 0 | 0 | 0 | 0 | 0 |

---

## 5. The mathematics, variant by variant

### 5.1 R1, the canon text: degenerate (DERIVED; REPRODUCED in every row of 4.1)

**The normalisation bug.** PAS^(k) = |(1/|V^(k)|) Σ_α (a_α/A_tot) e^{iφ_α}|. The weights a_α/A_tot sum to 1, so the
modulus of the sum is ≤ 1 and PAS^(k) ≤ 1/|V^(k)|.

**Why that forces 0.** Any level k < k_stop has M_k ≥ 2 and strict reduction, so |V^(k)| > M_k ≥ 2, i.e.
|V^(k)| ≥ 3. Hence PAS^(k) ≤ 1/3 < τ_PAS = 0.5 at every level, and **NPD ≡ 0**. At level 0 with N = 64 the bound is PAS^(0) ≤ 1/64. The soft-PAS definition in `CANON/09_type1_closures.md:355-358` and the instrument
(`canon_metrics.py:441`) both use a single normalisation, so this is a typo, but it is the canonical text.

**With the typo repaired.** NPD = max{k < k_stop}. A one-level structure (N → M₀ → no further reduction) has
k_stop = 1, so NPD = 0. That is the same value as "no split at all". So depth 1 is invisible, and NPD ≥ 1 needs a
ladder N > M₀ > M₁ ≥ 2. In 4.1 the repaired text reads non-zero only on the random gas (2).

**Text and instrument disagree on conventions.** The text returns the maximum *index*. The instrument returns
*index + 1* and also counts the terminal non-coarsening level. On the same state they differ by one or two levels
(row (b) 100°: text 0, instrument 2).

### 5.2 R2, the canon instrument: well defined, not a depth of nested coupling

**Closed form for two ε-tight clusters** (masses m₁, m₂, offset Δ, θ_τ = arccos τ = 72.35°):

- If the clusters are joined by edges: NPD = 2 exactly when θ_τ < Δ and |m₁ + m₂e^{iΔ}|/(m₁+m₂) ≥ 0.5. For equal
  masses that is 72.35° < Δ < 120°. Otherwise NPD = 0.
- If they share no edges: NPD = 2 for all Δ < 120°, including Δ = 0.

The 2 comes from level 0 (two components, PAS passes) plus level 1 (two super-nodes that again fail the gate; this
level is recorded and then the loop stops on no reduction). DERIVED. REPRODUCED at 10° resolution with exact edges:
72° → 0, 73° → 2, 119° → 2, 121° → 0 (`follow5_out.txt`). This matches the organism-side check in
`npd_dynamics.log:5-14`. MEASURED.

So the reading is non-monotone in separation, and it ranks a two-module split as depth 2 (Lean
`npd_twoCliques`, `NestedDepthProgress.lean:103`, PROVED).

**Merge-window lemma: a single gate cannot see nesting of tight clusters.** DERIVED.

- Let blocks A and B be distinct level-0 components joined by at least one base edge, and let each block be ε-tight
  (every phase within ε of its block mean).
- Every A–B edge failed the gate, so every A–B edge has |Δθ| > θ_τ. Therefore |φ_A − φ_B| > θ_τ − 2ε.
- A level-1 merge needs |φ_A − φ_B| ≤ θ_τ. So merges happen only when the mean separation falls in the window
  (θ_τ − 2ε, θ_τ], of width 2ε.
- Blocks with no base edge between them are not adjacent at level 1 either.
- Hence the same threshold at every level records a second level only for loosely locked clusters (phase chains),
  never for a hierarchy of tightly locked modules. The same argument holds for R3 with θ = 0.3 rad.

All five nested patterns of case (c) read 0 (4.1), REPRODUCED. The meter-v2 docstring states the symptom ("modules
separated at level 0 almost never merge at level 1", `meter_v2.py:6`), ASSERTED there; this lemma is the reason.

**Coarse PAS ignores internal coherence.** A super-node carries mass Σσ_i and the angle of Σσ_i e^{iθ_i}
(`canon_metrics.py:462-465`). Its phasor length is the mass, not |Σσ_i e^{iθ_i}|. A gated component is connected by
chains of edges each within 72°, so it can contain phases spread round the whole circle and still count as a
perfectly coherent unit.

- On sparse graphs random phases percolate: each edge passes with probability θ_τ/π = 0.402, and at mean degree 4,
  0.402 × 4 > 1.
- The giant component's mass then dominates the coarse PAS, which passes 0.5. That gives 151/200 random states
  reading 3 on ER of mean degree 4.
- On dense graphs the gas is one component, so it reads 0.

DERIVED, REPRODUCED. The reading of a random state therefore depends on graph density, not on any structure.

**Complete-graph ceiling.** On a complete graph the level-0 components are arcs of the circle separated by empty arcs
longer than θ_τ, so M₀ ≤ ⌊360°/72.35°⌋ = 4. DERIVED.

**What the instrument is.** It is a well-defined, threshold-dependent function of (θ, graph). It is a measure of
phase fragmentation and percolation, not of nested coupling. It ignores K entirely; only the edge set matters. The
multi-band input is reduced by a circular mean across bands (`canon_metrics.py:357-362`), which mixes bands.
MEASURED (code).

### 5.3 R7/R8, Lean: correct statements about an abstract recursion

What is PROVED (no sorry, the module headers say standard axioms):

- termination;
- npd ≤ n;
- npd = 0 ⇔ comp n < 2;
- level-local τ-monotonicity of splitting;
- "a cut splits at every τ";
- canon = progress + a 0/1 shatter term.

The comp : ℕ → ℕ abstraction is faithful for one descent, because sizes strictly decrease and each size occurs once.
What is not in Lean: the PAS gate, the coarse phase rule, and any physical meaning. The file headers say so
(`NestedDepth.lean:56-72`, `NPDGeometricCoarsening.lean:1-12`). MEASURED. npdProgress removes the shatter over-count
(two modules → 1). It does not remove the merge-window problem or the percolation problem: random gas still reads 3
on sparse ER in 26/200 draws and 2 in 164/200. REPRODUCED.

### 5.4 R4, R5, R6

- **R4 (a9)** merges cluster means within 0.6 rad regardless of edges, so it is a phase-histogram clustering with a
  graph-dependent first level. It reads 3 on gas.
- **R5 (living)** builds level-1 adjacency only from base edges (`scatter.py:630-636`). At level ≥ 1 the gated
  adjacency contains only intra-component edges, so `new_adj` is empty and the loop breaks. **NPD ∈ {0, 1}** always.
  DERIVED from code; consistent with 4.1, where the maximum read is 1.
- **R6** is the vector analogue of R2 and inherits the same over-count, because the level is counted before the
  reduction check (`04_unified_product_fold.py:274-277`). MEASURED (code).

### 5.5 R3, the "deep NPD" instrument and the deep-NPD claim

**The unit.** `tau_plm = 0.3` is compared with an angular difference in radians (`deep_npd_experiment.py:210-213`). So
"τ_PLM = 0.3" means a 17° cone here and a 72° cone in R2: one symbol, two thresholds 4.2× apart. MEASURED.

**Random phases read depth.** Pairs of neighbours within 0.3 rad (probability 0.095 per edge) form tight two-node
clusters that pass the 0.75 within-cluster PAS. Their means, re-gated on the coarse graph, form pairs again. Isolated
orphans are assigned to cluster 0 (`:265`), which inflates coarse adjacency. Gas therefore reads 1 or 2 on every graph,
including 86/200 draws reading 1 on the complete graph. REPRODUCED.

**The headline is reproduced without hierarchy.** I ran the corpus simulator `run_topology_test` read-only with its
published parameters (K_init 2, K_max 10, dt 0.01, 15 cycles of 300/150/75, measure every 25 steps), once with
eta = 0.05 as published and once with eta = 0, i.e. no plasticity and uniform K (`follow2_out.txt`):

| Topology | eta 0.05: max NPD by seed | eta 0: max NPD by seed | Published |
|---|---|---|---|
| kNN ring k=4 | 2, 2, 2, 2, 2, 2 | 2, 2, 2, 2, 2, 2 | 2 |
| 8×8 grid, 4-nbr | 3, 3, 2, 2, 2, 2 | 2, 2, 2, 2, 2, 2 | 3 |

The published values for seed 42 reproduce exactly, REPRODUCED. The same depth 2 appears with no coupling structure
at all. NPD = 3 on the grid occurs in 2 of 6 seeds, so it is seed-fragile and is a maximum over 315 noisy readings.
The deep-NPD claim ("≥2 on 6/7 topologies, 3 on grids … deep NPD is real and robust", `CANON/06…:527-544`) is
therefore not evidence of nested coupling. Its own spectral companion found coupling-ratio divergence of only
1.01–1.03 (`CANON/04…:633`). The table's predictions also missed in both directions (k=4 predicted 1, got 2; k=16
predicted ≥2, got 1; `CANON/06…:529-531`), and the misses are labelled "EXCEEDED"/"✗" without consequence. The
result file `CL/deep_npd_results.json` is 494 bytes and ends mid-object at `"band_exists":`. So only the kNN k=4 row
has data on disk; the other six rows of the table are ASSERTED from a run whose output was not saved. MEASURED.

### 5.6 C1–C3: counts, not depth

- **C1** is m − 1. Eight flat clusters give 7, while R2 gives at most 2. Cor 7.3 "NPD = m − 1 = stratum index"
  (`CANON/14…:760-768`) contradicts Def 1.7 in the same canon. **WRONG** relative to Def 1.7.
- **C2** (log₂ count) grows with fragmentation: random gas gives 3.
- **C3** reads 2 on a perfectly synchronised state, 10–11 on twisted rings and 15 on gas. This is because a jittered
  peak spans adjacent 5° bins and the mean + 0.5σ threshold on a mostly empty histogram admits noise peaks. When no
  strict reduction occurs, C3 returns m₀ (`anatomy.py:192-198`). DERIVED, REPRODUCED.

### 5.7 S-family: what the spectrum can and cannot say

The idea behind S1–S5 is correct. If modules are coupled internally much more strongly than to each other, the
Laplacian spectrum splits into tiers: m slow modes for m modules, a gap, then fast modes. Nested modules give nested
tiers. This is standard, DERIVED (Davis–Kahan / Weyl).

The defects are in the operationalisations:

- **S4 uses absolute gaps on a linear scale.**
  - Degenerate spectra (ring pairs, torus quadruplets) make the median gap 0, so every non-zero gap clears
    10 × median. Ring → 16, torus → 12.
  - Absolute gaps are dominated by the fastest scale, so slower tiers fail the "0.3 × max gap" test. The strong
    hierarchy reads 2 instead of 3, and the four-level hierarchy reads 2 instead of 4.
  - The `.min(5)` clamp is a lesser issue than these.
  - REPRODUCED.
- **S2 recurses only downward.** It cuts at the largest ratio, then searches only the slower group. If the slowest
  gap is the largest, the faster tiers are never examined. The 1/.1/.01 hierarchy (ratios 3.25 at m=4, 2.73 at m=16)
  and the four-level hierarchy both read 1. With the uniform-K "baseline" it counts only change relative to that
  baseline (`CANON/04…:98-130`), so it is not a state function of K: community structure present in the graph itself
  (the flat SBM) reads 0. REPRODUCED.
- **S1** counts tiers with an absolute γ_gap. It is scale-dependent (multiply K by 10 and the count changes) and
  reads 1 for flat. DERIVED.
- **S6** needs the planted labels. It is a recovery test, not a measurement. DERIVED.
- **S7, effective rank**, is exp of the entropy of {λ_i/Σλ}. It equals n − 1 for the complete graph, the maximum
  possible, and drops as modular structure appears (63.0 → 48.8 in the sweep). It measures how evenly spectral mass is
  spread, which is roughly the reverse of depth. "effective_rank = 182.62 … the substrate has ~183 distinguishable
  mode scales" (`FD/docs/NPD_COMPLETE_2026-07-07.md:300-301`) is **WRONG** as an interpretation: an unstructured graph
  of 417 nodes would score in the same range or higher. REPRODUCED for n = 64.
- **S9** saturates at 3–4 on every graph. Degenerate. REPRODUCED.

### 5.8 R10, NPD_heat: under-specified, and its level-0 cluster proxy is not a cluster count

N_eff(t) = tr e^{−tL} counts modes slower than 1/t. It equals the number of clusters only when the spectrum has a gap
near 1/t. On lattices it counts long-wavelength modes instead: a fully coherent ring (one cluster) gives
N_eff(1) = 8.7, against 1.1 on a synchronised random graph (4.1, REPRODUCED).

Levels ≥ 1 are described ("heat-kernel soft cluster assignments") but not constructed. t*, β and K_max are not
fixed. The "full ε–δ convergence" (`CANON/13_tightening_supplement.md:543`) is about an object that is not fully
defined. I did not check that proof: ASSERTED. The journal records that the proxy "caps at 1.5 instead of converging
to integer NPD = 2" (`CL/journal/theory/2026-02-09-type1-closures-coherence-capital-product-theorem.md:110`).
MEASURED.

### 5.9 E1, NPD_ms: the right kind of object, with two holes

NPD_ms reads which phase relations are *reproducible across independent rests*, and the dendrogram is nested by
construction. Those are the two properties a depth needs. Its certification passes on its own beds
(`FD/…/meter_v2_registered/certification.json`: gas and sync read 0, planted depths 1–3 read exactly). MEASURED.

**Hole 1: no lattice null.** On a uniform ring k=4 it reads 1 in 6/6 seeds at S = 256 and 2 at S = 128. Settles from
random starts land in different winding sectors, so PPC decays with distance along the ring. UPGMA on a
distance-decaying similarity produces contiguous-arc plateaus wider than W_MIN = 0.15. W_MIN was calibrated on gas and
sync only (`meter_v2.py:15`; beds `FD/experiments/lm_core/meter_v2/beds.py:17-46` contain only gas, sync, planted trees and
core-gas). Grids and tori read 0. REPRODUCED.

**Hole 2: it is a function of the noise regime as well as the coupling.** Two modules lock collectively unless the
total cross-coupling (number of cross edges × K_out) is small compared with the noise on module-mean phases, which is
of order T/n_module. So the modules with K_out = .05 read 0 at every T, and the hierarchy reads 2 only in a window of
T. DERIVED, REPRODUCED. This is physics, not a bug, but it means "NPD_ms = 0" cannot be read as "no nested coupling".

### 5.10 The jump-accounting claim (WRONG)

C(t) = I_phase·ρ_base·(1 + β·NPD(t)). If NPD is piecewise constant with jumps ΔNPD_j at times t_j, then

C(T) − C(0) = ∫_{regular t} (dC/dt) dt + Σ_j I_phase(t_j)·ρ_base(t_j)·β·ΔNPD_j.

The second term does not vanish because the jump times have measure zero. With the smooth proxy, the contribution is
∫ (∂ρ/∂NPD_heat)(dNPD_heat/dt) dt ≈ ρ_base·β·ΔNPD however short the transition. So "their contribution to the
time-integrated flux ∫I(t)dt is zero" (`CANON/09_type1_closures.md:481`) is WRONG, and Law C4 (`CANON/01…:823-828`)
inherits the error. Downward NPD jumps do occur during ascent: `npd_dynamics.log:1-3` counts 10, 80 and 43 NPD
down-jumps in three arms. MEASURED. They are exactly the terms the argument drops.

### 5.11 T-family (trajectory windows)

The rolling mean over W of i.i.d. unit vectors has PAS_EMA rising with W: 0.32, 0.48, 0.58, 0.68, 0.76, 0.84, 0.88,
0.92 for W = 2…89. This is because consecutive windows share W − 1 samples. White noise therefore scores 4/8 on
Fibonacci bands, and any slowly drifting trajectory scores 8/8 (`follow4_out.txt`). REPRODUCED.

So T1/T2 are bounded by the number of bands chosen and are driven by smoothness and window choice, not by nesting.
"Claude NPD = 5 vs human NPD = 2" (`original_lattice_chat.md:42997-42998`) is ASSERTED and not re-run, but it is
exactly what this artefact produces for a smoother trace. T3 (band correlation) is a cross-frequency coupling count
and could mean something, but it takes a maximum over time of a correlation computed over 8 samples. No null was
found for it. NOT FOUND.

### 5.12 Classification

| Variant | Well defined? | Degenerate? | Arbitrary thresholds | Reads nested coupling? |
|---|---|---|---|---|
| R1 text | yes | **≡ 0** (normalisation); repaired: blind to depth 1 | τ_PLM, τ_PAS | no |
| R2 instrument | yes | over-counts by up to 1 (PROVED, R8); 0 for any tight nesting; max on sparse gas | τ_PLM (0.7 / 0.3 / 0.3032 in history), τ_PAS 0.5, σ threshold 0.01 | no |
| R3 radian | yes | reads 1–2 on gas, reproduced without plasticity | 0.3 rad, 0.75, min size 2, level cap log₂N + 2, orphan default | no |
| R4 a9 | yes | ignores graph above level 0 | 0.3 / 0.6 rad | no |
| R5 living | yes | **∈ {0, 1}** | 0.7, τ/2 | no |
| R6 protein | yes | as R2 | τ_PLM, τ_PAS, spatial radius | no |
| R7/R8 Lean | yes (abstract) | – | none (abstract) | not addressed |
| R9 HC(G) | **no** (clustering unspecified) | λ₁/d_max < 0.343 holds for almost every sparse graph | c_cross | no |
| R10 NPD_heat | **no** above level 0 | N_eff counts slow lattice modes | t*, β, K_max | no |
| C1–C3 | yes | counts; C3 reads 2 on sync | 0.3 / 0.3032; 72 bins, 0.5σ | no |
| S1 | yes | flat = 1; scale-dependent | absolute γ_gap | partly |
| S2 | yes | misses tiers above the first cut; baseline-relative | 1.5, 1.5 (3 without baseline) | partly |
| S4 | yes | ring 16, torus 12; misses slow tiers | 10 × median, 0.3 × max | partly |
| S5 | yes | scale-fragile on tori (its own erratum, `deep_substrate.py:261-263`) | ratio 3, floor, clamp | partly |
| S6 | only with planted labels | – | 0.85 | supervised only |
| S7 effective rank | yes | anti-monotone in depth | none | no |
| S9 walk | yes | saturates | 0.1, 10, 100 | no |
| T1–T4 | yes | bounded by band count; smoothness-driven | many | no (trajectory, not network) |
| E1 NPD_ms | yes | ring false positive; noise-window dependent | S ≥ 128, W_MIN 0.15, settle protocol | functional nesting, yes |

---

## 6. What a definition of "depth of nested coupling structure" needs

1. **Declare the object.** Either the coupling K (structural depth) or the resting dynamics on K (functional depth).
   Never a single noisy snapshot, which mixes structure with phase texture (sections 5.2, 5.5).
2. **Nested partitions.** Each level is a partition, and each finer level refines the coarser one. Only dendrogram
   methods (E1) guarantee this. No spectral variant in the corpus checks it.
3. **Scale-free separation per level.** Use a ratio of rates or a plateau on a log axis, with the same meaning at
   every level. Not absolute gaps (S1, S4), and not one fixed angle reused at every level (R1–R3), which provably
   cannot nest tight clusters (5.2).
4. **Clusterability.** The slow modes of a level must be close to block-constant (Davis–Kahan). This is what
   separates modules from the continuum of a lattice, where ring modes trace a circle, not clusters.
5. **Nulls that must read 0, and positives that must read their depth.**
   - Nulls: complete graph; ER, BA and WS random graphs; ring, grid and torus; twisted or current-carrying states;
     gas; sync.
   - Positives: planted hierarchies of known depth must read that depth; a disconnected pair must read 1, not 2.
6. **Invariances.** Relabelling, global phase, overall scale of K (use the normalised Laplacian), and representation
   (a clique and a node must read the same; Lean `npd_twoCliques`).
7. **A graded version** wherever a derivative is needed (capital), because an integer factor produces jumps
   (section 5.10).

Standard constructions that meet these requirements (cited from memory; no web search was allowed):

- **Separated time scales in the coupling Laplacian.** Count gaps of log λ with block-constant slow eigenvectors.
  The dynamical twin is Arenas, Díaz-Guilera and Pérez-Vicente (PRL 96, 114102, 2006): synchronisation of identical
  Kuramoto oscillators shows plateaus in the number of synchronised groups versus log time, and the plateaus match
  Laplacian gaps on hierarchical networks.
- **Markov stability across Markov time** (Delvenne, Yaliraki and Barahona, PNAS 2010; Lambiotte and co-workers),
  with robustness by variation of information. This gives a scale-indexed family of partitions whose stable plateaus
  are levels.
- **Hierarchical clustering depth with a stability criterion.** Plateau width on a functional similarity (E1 is this)
  plus a bootstrap or consensus stability test.
- **Nested stochastic block model** (Peixoto, PRX 2014): depth chosen by minimum description length. This is the most
  principled statistical depth, but it costs more.
- **Laplacian renormalisation group** (Villegas, Gili, Caldarelli and Gabrielli, Nature Physics 2023): characteristic
  scales from the specific heat C(τ) = −dS/d ln τ of ρ(τ) = e^{−τL}/Z.

I tried a naive version of the last one, counting C(τ) peaks (`candidates.py:d_rg`). It **failed the lattice nulls**:
ring, grid and torus read 1. It is not ready without plateau-based counting. REPRODUCED.

---

## 7. The definitions I would stand behind

### 7.1 D_struct: structural nested-scale depth (tested; `npd_defs/candidates.py:d_struct`)

**Input.** A symmetric K ≥ 0 on n units, connected or not.

**Definition.**

- Let L = I − D^{−1/2} K D^{−1/2}, with eigenvalues 0 = λ₁ ≤ λ₂ ≤ … ≤ λ_n and eigenvectors v_i.
- Let u_i = D^{−1/2} v_i be the random-walk modes.
- A **scale** m ∈ {2, …, n−1} is a *candidate* if λ_{m+1} ≥ R·λ_m. If λ_m = 0 < λ_{m+1}, it is a candidate
  (exact components).
- A candidate is *clusterable* if the n rows of [u₂ … u_m] (each column normalised) admit an m-cluster partition P_m
  (k-means, best of 8 restarts) with between-cluster variance share β_m = 1 − WSS/TSS ≥ β_min.
- **D_struct(K) = the length of the longest chain m₁ < m₂ < … of clusterable scales whose partitions are nested.**
  Nested means every block of P_{m_{j+1}} has at least a fraction nest_min of its units inside one block of
  P_{m_j}.

**Parameters.** R = 2, β_min = 0.9, nest_min = 0.95, declared and frozen.

**Tested values.** REPRODUCED:

- complete graph 0; uniform ER 0; random-K ER 0;
- ring 0; grid 0; torus 0;
- 20/20 ER at mean degree 3, 6 and 12 read 0; 20/20 BA read 0; 20/20 WS read 0;
- two modules 1; flat 4-block SBM 1;
- 4×4×4 hierarchy 2 at every separation ≥ ×10; four-level hierarchy 3.

Random geometric graphs read 1–2 in 9/20 draws. Those graphs have real density bottlenecks; that is a property of the
graph, not an error, but it should be reported as such.

**Known limits.** At R = 4 the weak 1/.1/.01 hierarchy (rate ratios 3.25 and 2.73) reads 0, so R must be declared.
Cost is O(n³).

### 7.2 D_cont: graded structural depth (for the capital, where a derivative is needed)

**Definition.** D_cont(K) = Σ_{m ∈ chain} min(1, ln(λ_{m+1}/λ_m) / ln R₀), with R₀ = 4. The chain is the D_struct
chain found at R = 1.5, β_min = 0.9, nest_min = 0.95.

It equals D_struct(R₀) when every level is separated by at least R₀, and rises continuously as separation grows.
Sweep values: 0, 0, 0.33, 0.85, 1.57, 2.00 for x = 1, 0.5, 0.3, 0.2, 0.1, ≤ 0.05 (`follow6_out.txt`), REPRODUCED.

It is piecewise smooth in K. It changes non-smoothly only where the clusterable chain itself changes. Any capital law
that uses it must book those changes explicitly as jumps (section 5.10).

### 7.3 NPD_ms with a declared protocol and a lattice null: functional depth (the meter-v2 definition, amended)

**Definition.** As in `meter_v2.py:61-80`: S ≥ 128 independent settles; P_ij = sign(PPC)√|PPC|; UPGMA on 1 − P; count
plateaus with 2 ≤ c < n and width ≥ W_MIN.

**Amendments**, to be preregistered before use:

1. Report the settle protocol (temperature, duration, initial distribution) as part of the value, e.g.
   NPD_ms(T = 0.2).
2. Set W_MIN as the 99th percentile of plateau widths over the substrate's own nulls, run with the same protocol:
   gas, sync, *and* a ring/lattice of matched size and degree. This replaces the gas/sync-only 0.15.
3. To call a functional level "nested coupling", require that its partition match a D_struct level with ≥ 0.95
   purity.

Amendment 3 makes the joint quantity count only levels that exist both in the coupling and in the resting dynamics.

**Status.** The unamended definition is REPRODUCED here, with the ring false positive. The amendments are proposed and
**not tested**.

**Recommendation.** Use 7.1 or 7.2 for any statement about "nested coupling structure", and 7.3 for "what the resting
organism actually does". Retire R1/R2 as a depth: keep R2, if at all, under its honest name, phase fragmentation. Never
quote an NPD number without naming which of the 28 objects it is. The Lean typed coordinates in
`PersistenceQualifiedRichness.lean` already enforce that discipline.

---

## 8. Claims audit

| Claim (where) | Label | Why |
|---|---|---|
| ρ uses D_npd (`main.tex:84`) | NOT FOUND (definition) | the metrics appendix `main.tex:314` is empty |
| Def 1.7 NPD (`CANON/01…:104-118`) | WRONG as written | PAS^(k) ≤ 1/\|V^(k)\| forces NPD ≡ 0 (5.1) |
| Lemma 1.8: NPD ≤ N−1 (`CANON/01…:120-137`) | PROVED (trivially; also Lean `npd_le`) | – |
| Metastable band requires NPD ≥ 1 (`CANON/01…:573`) | DERIVED: empty under the written Def 1.7 | 5.1 |
| "NPD is a derived quantity … growth is a theorem" (`CANON/04…:5-9, 589`) | ASSERTED | Thm 6.1 is a proof sketch; the same document measures NPD_spec = 0 vs NPD_rec = 1 (`:629-640`) |
| "Deep NPD verified: ≥2 on 6/7, 3 on grids" (`CANON/06…:527-544`; `CANON/01…:895, 1186-1189`) | REPRODUCED numbers; claim of nested structure **not supported** | same values with plasticity off; result file truncated (5.5) |
| HC(G) "computable before dynamics" (`CANON/06…:460-470`) | ASSERTED / not well defined | "natural clustering" unspecified; predictions missed 2 of 7 |
| "NPD = m − 1 = stratum index" (`CANON/14…:760-768`) | WRONG | contradicts Def 1.7 (5.6) |
| "NPD jumps contribute zero to ∫I dt" (`CANON/09…:481`; Law C4 `CANON/01…:823-828`) | WRONG | 5.10 |
| "NPD_heat → NPD, ε–δ closed" (`CANON/13…:543`) | ASSERTED | object under-specified above level 0 (5.8) |
| "effective_rank 182.6 = ~183 distinguishable mode scales" (`NPD_COMPLETE_2026-07-07.md:300-301`) | WRONG interpretation | effective rank ≈ n, maximal for the complete graph (5.7) |
| "canon NPD identically 0 in every registered organism checkpoint" (`meter_v2.py:7`; `thesis_capital/PREREG.md:13`) | MEASURED, overstated | 34/2,400 trained entries non-zero (means ≤ 0.5) in v0.3; 0/1,120 in v0.5 |
| NPD_ms certified (`certification.json`) | MEASURED on its beds; REPRODUCED false positive on rings | 5.9 |
| npd = npdProgress + shatterEnd; over-count ≤ 1 (`NestedDepthProgress.lean:58-85`) | PROVED | – |
| (1+β·NPD) is a postulate, β = 0.1 free (`NPD_COMPLETE` §2.3; `Capital.lean:16-19`) | MEASURED (agreed) | – |
| exp135 "NPD=2 when hierarchical structure forms" | DERIVED reinterpretation: R2 = 2 is a two-module 72–120° split or a disconnected pair | 5.2 (not re-run) |
| "Claude NPD = 5, human 2" (`original_lattice_chat.md:42997`) | ASSERTED; the band artefact is REPRODUCED on noise | 5.11 |

---

## 9. Files

All in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_defs/`:

**Code**
- `variants.py`: every computable corpus variant (imports or line-cited copies).
- `cases.py`: the five networks and the settle simulator.
- `candidates.py`: D_struct, D_cont, D_rg.

**Runs** (each with a matching `_out.txt` and/or `_out.json`)
- `run_cases.py` → `run_cases_out.txt` / `.json`: section 4.
- `follow1_deep_null.py` → `follow1_out.*`: deep-NPD reproduction, eta 0, and gas histograms.
- `follow2_seeds.py` → `follow2_out.*`: 6 seeds × plasticity on/off.
- `follow3_struct_ms.py` → `follow3_out.*`: structural variants on controls; NPD_ms sweeps.
- `follow4_nulls_bands.py` → `follow4_out.*`: D_struct nulls; four-level hierarchy; band artefact.
- `follow5_checks.py` → `follow5_out.txt`: two-cluster offset sweep; NPD_ms ring and grid nulls.
- `follow6_cont.py` → `follow6_out.txt`: hierarchy sweep, D_cont.

**Search lists**
- `parent_hits.txt`, `parent_hits_core.txt`, `dated_hits.txt`, `foundation_hits.txt`, `parent_added_dates.txt`.
