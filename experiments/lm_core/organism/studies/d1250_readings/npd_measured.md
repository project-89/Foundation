# NPD: what was actually measured

Research note, 2026-11-12. Read-only on both repositories. No organism runs were made.
All numerics are small numpy scripts in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_measured/scripts/` (s01–s16), each with its output beside it as `npd_measured/sNN_*.out`.

**Repositories**
- Corpus: `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`, written `CL/` below.
- Foundation worktree: `/Users/parzival/workspace/foundation-lean-integrate2` at 3110f22a9, written `FD/` below.

**Evidence labels**
- PROVED: a Lean theorem, file and line given.
- MEASURED: a data file is present and was traced.
- REPRODUCED: recomputed by my own script.
- DERIVED: informal mathematics.
- ASSERTED: stated in a document, with no data behind it.
- WRONG: the reason is given.
- NOT FOUND: no data could be located.

**Scope.** This note covers what was measured. A sibling researcher covers the definitions in depth (`npd_defs`), so §1 lists them only as far as the measurements need.

---

## 0. Bottom line

1. **Canon NPD in the organism is zero, and the zero is mechanical rather than a finding about learning.**
   - In the v0.3 registered run, canon NPD was read on 41,280 cue and rest states. 48 states were nonzero, every one of them equal to 2, and the value 1 never occurred. Of the 14,400 native states, 5 were nonzero, and none of those fell at a learning checkpoint. The frozen and outcome-shuffled controls had 43 nonzero states between them. (MEASURED, REPRODUCED from the saved file.)
   - QC-1's quotient NPD is exactly 0 at every checkpoint of every modular and dense body, and in every v0.5 state. (MEASURED, REPRODUCED.)
   - On an all-to-all body the instrument can return only 0, 2, or rarely 1, and never anything deeper. It returns 2 only when the phases split into 2–4 groups separated by empty arcs wider than 72.35° while global alignment stays ≥ 0.5. That is a de-synchronised state, not a nested one. (DERIVED, REPRODUCED in s15; the no-split anchor is PROVED in `NestedDepth.lean:138`.)
2. **Every lattice-theory result that "NPD grows" is a reading of noise.**
   - LT-06 "deep NPD". I reproduced the saved value (kNN k=4: max 2, final 2) and the 12×12 grid's 3. With plasticity switched off (η = 0) the result is the same over 8 seeds, and the share of readings at NPD ≥ 2 is equal or higher. (REPRODUCED.)
   - LT-05 "0→1 at t = 0.01". This is the random initial state, which already reads NPD 1. (REPRODUCED.)
   - LT-04. Its spectral NPD stayed 0 under its own dynamics. (MEASURED.)
   - A9 v1 and v2. NPD was 0 at all 360 consolidations and ≥ 1 in 358 of 360 noise pulses, and with β = 1 the capital C rose during the noise. (MEASURED, REPRODUCED.)
   - Read as claims that learning deepens nesting, all of these are WRONG.
3. **Canon NPD does not rise steadily with disorder, and it is often high for pure noise.**
   - On 3-D lattices, uniform random phases read NPD 3 (22 of 24 states on a periodic 6³ simple-cubic lattice).
   - The cause: two random phases pass the gate with probability arccos(0.3032)/π = 0.402. That is above the lattice's bond-percolation threshold, so one giant "cluster" of noise forms. It becomes a super-node carrying most of the mass, and level-1 PAS jumps to about 0.94.
   - In the z=4 certification grid, NPD was positive 0.8% of the time at ½D* (I_φ 0.96) and 59% of the time at 1.5D* (I_φ 0.18).
   - (DERIVED, REPRODUCED in s07 and s14, MEASURED in s06.)
4. **The engine's "NPD ema" in the Living Mind logs (April–May 2026) was pinned at its cap, and the controls read the same.**
   - The metric was capped at 5 until commit 912af13ad (2026-08-12).
   - The EMA starts at 1.0, and after every resume that ran long enough it reaches 4.5 within roughly 475–1,125 steps. This includes the zero-input control (final 4.83, max 5.00) and the no-living-mind control (4.97, against 4.96 for the full stack). (MEASURED, s04.)
   - Graphs with no learned structure also read the cap: a uniform 2-D torus reads 32 uncapped and a uniform ring reads 60. On random graphs the reading grows with N. (REPRODUCED, s10 and s16.)
   - The apr26 "NPD 1→2→3" trajectory has no surviving data. The engine's own detector code later called its step-30K reading an artifact. (NOT FOUND / ASSERTED.)
5. **The multiscale NPD_ms (meter v2) reads the wiring and generic plasticity, not learning.**
   - In modular bodies, frozen and native read the same (mean 0.58 vs 0.45 in modular-herm).
   - In flat and dense bodies the frozen control reads 0, but outcome-shuffled training raises NPD_ms as much as native training or more.
   - In the v0.5 gaussian-twin, NPD_ms falls with learning (1.4 → 0.0) while the frozen control stays near 1.2.
   - (MEASURED, REPRODUCED from file, s02 and s11.)
6. **Where depth was imposed or tracked directly, it did not help, and learning removed structure rather than adding it.**
   - In the deep-substrate test (July), imprinting NPD 1 → 2 → 3 gave a DEPTH-NEUTRAL memory result, and routing d′ fell from 1.05 to 0.79. (MEASURED.)
   - In QC-1, the one structural number that rose more under native learning than under shuffled training was the |C|-Laplacian effective rank (51.8 → 61.0, against a maximum of 63). That number rises as spectral structure dissolves toward what a structureless graph scores. (MEASURED, REPRODUCED, s13.)
   - The "effective rank 182.6 = 183 distinguishable mode scales" claim is undercut by a null: a structureless random graph of the same size and density scores about 400–410. (DERIVED and REPRODUCED for the null; the dump it was computed from is NOT FOUND.)

**No surviving data show NPD rising because a system learned.** Most rises disappear under a no-learning control: noise, the random initial state, EMA warm-up, graph size, built-in modules, or shuffled training produce them as well. A few early claims (apr26, the May A1 run, exp135's 3-seed contrast) cannot be checked against data at all.

---

## 1. Which "NPD" (only as far as the measurements need)

At least ten different objects carry the name. Values from one cannot be compared with values from another. The fourth column gives the property that decides each instrument's behaviour.

| Key | Instrument | Where | What decides its behaviour |
|---|---|---|---|
| D1 canon | `compute_NPD_canon` | `CL/coherence_lattice/metrics/canon_metrics.py:324-493`; vendored byte-identical in `FD/.../v03/canon_metrics.py` (sha ab6c26c1; the NPD body diffs identical) | See the D1 notes below the table |
| D1-text | Canon Definition 1.7 as written | `CL/papers/current/lattice_theory/canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:104-118` | Not what the code computes. The PAS formula at :109 carries an extra 1/\|V^(k)\| factor, so PAS^(k) ≤ 1/\|V^(k)\| and the 0.5 gate can pass only at levels with ≤ 2 nodes. :116 takes the max of the 0-based level index, so a qualifying level 0 gives NPD = 0. The code uses level+1 and drops the factor. (WRONG as written; the code is the de-facto definition.) |
| D2 LT-angle | `compute_npd` in the Feb 2026 lattice-theory scripts | `CL/experiments/lattice_theory/deep_npd_experiment.py:194-294` (same algorithm in `npd_growth_rate_experiment.py` and `npd_spectral_experiment.py`) | See the D2 notes below the table |
| D3 a9 | Centroid meta-clustering | `CL/experiments/lattice_theory/a9_cyclic_experiment.py:69-119` | 0.3 rad chained clusters, all-to-all centroid merging at 0.6 rad, no PAS gate. ρ uses β = 1 (:122-124) |
| D4 scatter | `LivingScatterLattice.compute_npd` | `CL/coherence_lattice/living/scatter.py:580-666` | Its own PAS rule (mean cos of adjacent super-nodes ≥ τ/2). Docstring calls it "Normalized Phase Dispersion". Used by exp122–129 |
| D5 NPD_rec | Phase-histogram depth | `CL/lattice_engine/portal/backend/anatomy.py:110-200` | When only one level exists, it reports the cluster count m₀ as the depth (:119-125, :192-199) |
| D6 NPD_spec | Eigengap count of the K-Laplacian | `CL/lattice_engine/src/npd.rs:234-264` | 1 + the number of gaps that exceed both 10× the median gap and 0.3× the max gap. `.min(5)` until 912af13ad (2026-08-12). Python port: `FD/.../thesis_capital/quotient_capital.py:113-134` |
| D7 eff. rank | exp(spectral entropy) of the Laplacian | `npd.rs:186-230` | Continuous; it is largest when the eigenvalues are equal, which a structureless graph comes closest to |
| D8 NPD_ms | UPGMA on 1 − debiased PPC over ≥ 128 settles | `FD/experiments/lm_core/meter_v2/meter_v2.py:32-84` | Counts plateaus of component count with 2 ≤ c < n and width ≥ 0.15 |
| D9 Q_NPD | D1 applied to the module quotient | `FD/.../thesis_capital/quotient_capital.py:91-110,137-157` | Blocks become phasor meta-oscillators |
| D10 proxies | Cluster-count, band, eigengap and coarse-graining proxies | exp141 `compute_npd` (`141_annealing_lambda_noise.py:371-381`); `winding_empirical_closure.py:162`; text/EEG band co-locking (`semantic_kinematics/model_scaling_coherence.py:535-560`); Gemma KV "npd_proxy" (`coherence-lattice-compression/scripts/probe_geometric_kv_head_anatomy.py:234-268`, self-labelled "not canonical lattice NPD"); protein `05_scaling_fold.py:256-269` | exp141 and winding use floor(log2(#clusters)); the KV proxy counts eigengaps; the protein code is a vector-state coarse-graining |

**D1 notes.**
- The PLM edge test is cos Δθ ≥ τ_PLM = 0.30320246, i.e. |Δθ| ≤ 72.35° (:41, :389).
- The loop stops when fewer than 2 clusters remain (:436-437).
- The PAS gate uses global PAS (:440-441).
- At any level with ≥ 2 clusters and PAS ≥ 0.5 it sets `npd = level+1`, overwriting earlier values, and it does not stop when a shallower level fails the gate (:451-453).
- A level that does not reduce the node count is still counted once before the loop stops (:484-486; PROVED as a "shatter" level in `NestedDepthProgress.lean:88-90`).
- Exp134 and exp135 called it with the stale τ = 0.7 (`135_canon_grounded.py:364`).

**D2 notes.**
- The threshold is |Δθ| < 0.3 **radians** (17.2°), chained by BFS (:210-212), while the same file's spectral constants treat 0.3 as a **cosine** (:169).
- The PAS gate is size-weighted *within-cluster* PAS ≥ 0.75, not global.
- Clusters must have size ≥ 2.

---

## 2. Inventory of every NPD measurement found

Dates come from `git log` or file mtimes.

| # | System (date) | Instrument | Data file | Values | Reproduced? |
|---|---|---|---|---|---|
| 1 | LT-05 growth rate; kNN ring N=64 (committed d5c0716cc, 2026-02-10) | D2 | `CL/npd_growth_rate_results.json` | Max NPD 1 in every arm (5 η values, 3 N values, 6 α values). First "0→1" at t = 0.01 for every η, while the predicted time ran from 12.5 down to 0.78 | Yes (s12): the initial random phases already read 1 (seed 42; 2 for some seeds) |
| 2 | LT-04 spectral; kNN, 2-D grid, SBM, plus planted K fields (2026-02-10) | D6-like eigenvector/eigengap; D2 | `CL/npd_spectral_results.json` | Planted 5/5 pass. Under dynamics, spectral NPD max **0** on all three graphs. K_intra/K_inter between 0.969 and 1.033 (final 0.976 on the ring). D2 on the ring read 1 for the first 31 of 180 readings, then 0 | Tabulated from file |
| 3 | LT-06 deep NPD; 7 topologies (2026-02-10) | D2 | `CL/deep_npd_results.json`, **truncated at 494 bytes**: only `knn_k4` is complete (max 2, final 2); it is also truncated in git history | Document table (`deep_npd_theorem.md:527-535`): 2, 2, 1, 3, 2, 2, 3 | Yes (s08, s09). kNN k=4 gives 2/2 exactly as saved; 8×8 grid gives 3 (seed 42); 12×12 grid gives 3. **η = 0 gives the same**, see §5.1 |
| 4 | A9 cyclic v1/v2/v3; kNN ring N=64 (2026-02-09/10) | D3 | `CL/a9_cyclic_results{,_v2,_v3}.json` | See the A9 details below the table | Yes (s01) |
| 5 | Resonance-model "living language" lattices, exp122–142 (Feb 2026) | D4 (122–129), D1 at τ = 0.7 (134–138), D10 (141) | `CL/out/exp1xx*/results.json` | See the exp details below the table | Yes (s05) |
| 6 | Protein folding exp05 (2026-02-10) | D10-protein, time-averaged under noise D | `CL/experiments/protein_folding/out/*_v5/results_05.json` | NPD 0 at D = 0 for every protein and both arms. Ubiquitin at D = 0.2: native 0.318 vs scrambled 0.041. At D = 0.3: 0.088 vs 0.079. Trp-cage and villin: scrambled ≥ native at D = 0.3 | Tabulated |
| 7 | Living Mind apr26 (2026-04-21) | D5/D6 (portal) | Checkpoints `out/apr26_physics_fresh/` **absent**; `lattice_engine/out/apr26_physics_fresh.log` contains no NPD | Handoff text only (`CL/context/2026-04-21-session4-apr26-handoff.md:61-72`) | NOT FOUND |
| 8 | Living Mind apr48–apr86, 36 logs (2026-04-26 to 05-04) | D6 EMA, capped at 5 | `CL/lattice_engine/out/apr*.log`, `NPD[ema=…]` lines printed at `train_metal.rs:8186-8196`; EMA at `parallel.rs:2044-2070`, initialised to 1.0 at `parallel.rs:1364` | Final EMA 4.6–5.0 in every run of ≥ 10k steps, controls included | Yes (s04), parsed |
| 9 | Living Mind "A1" (2026-05-08) | D6 EMA | No log found | "NPD ema climbed 1.0 → 1.16" (`PARADIGM_HANDOFF_2026_05_08_CANONICAL_PRODUCTION.md:402`) | NOT FOUND |
| 10 | apr81-v2 L1 dump (2026-05-04) | D6 uncapped, D7, spectral-cluster K ratio | `scripts/measure_effective_rank.py`, `measure_k_intra_inter.py` (no null or shuffle in either); the dump file is **absent** | Effective rank 182.62 for n = 417; K ratio 7–15 (`lattice_engine/docs/LIVING_MIND_V2.md:1558-1598`) | NOT FOUND; null computed (s10) |
| 11 | Transformers: v12 Gemma head anatomy (Apr 2026); Gemma-4 26B KV heads (2026-05-03/04) | Ng-Jordan-Weiss NPD_spec/NPD_rec; D10 KV proxy | `coherence-lattice-compression/out/cloud_runs/2026050*/.../head_anatomy_summary.json` | KV proxy 0–2 per head (24 values: 2 × 14, 1 × 9, 0 × 1). v12: "NPD_spec = 0, NPD_rec = 1" (`FD/docs/NPD_COMPLETE_2026-07-07.md:290-296`) | KV values tabulated. No training trend and no control exist |
| 12 | z=4 capital cert and verdict grid; 8 crystal and graph lattices (2026-07-06) | D1 (τ 0.3032, PAS 0.5) | `FD/certs/z4_capital/z4_capital_result.json` (settled states: NPD 0 for all lattices); `verdict_grid_run/cells/*.json` (2,304 cells) | Time-averaged NPD 0.010 at ½D*, 1.454 at D*, 1.871 at 1.5D*. Positive fraction 0.008, 0.54, 0.59. NPD_final up to 7 at high noise | Yes (s06) |
| 13 | Deep substrate (imprinted hierarchical K on a torus; 2026-07-08) | Eigenvector tier recovery (D6 hardened) | `FD/experiments/ep_kuramoto/deep_substrate_results.json` | Arms NPD 1/2/3: τ_e 2.44 / 3.09 / 2.78 → **DEPTH-NEUTRAL**; d′ 1.05 / 0.98 / 0.79 → **DEPTH-IRRELEVANT-TO-ROUTING** | Read from file |
| 14 | Nursery v0.3 organism, 6 bodies × 3 roles (registered 2026-09-26, ececd9bf4) | D1 | `FD/experiments/lm_core/nursery_gate_v0/v03/artifacts/v03_registered/result.json` | 41,280 states: 41,232 read 0, 48 read 2, none read 1. Native: 5 of 14,400, at `pre` or `after_R1` only | Yes (s03) |
| 15 | QC-1 replay of v0.3 and v0.5 (2026-09-27, 25b267fbe) | D1 full, D9, D6, D7 | `FD/.../thesis_capital/artifacts/qc1_registered/replay_v0{3,5}.json` | Q_NPD 0 in every modular and dense checkpoint and in every v0.5 checkpoint. NPD_spec on the quotient is constant by body (modular 2, dense 3), whatever the role | Yes (s02, s13) |
| 16 | Meter v2 replay (2026-09-29/30) | D8 NPD_ms, plus D1 | `FD/experiments/lm_core/meter_v2/artifacts/meter_v2_registered/{replay_v03,replay_v05,analysis}.json` | Token METER_V2_DOES_NOT_TRACK; details in §6 | Yes (s02, s11) |
| 17 | SSC replay (2026-09-30) | D1, D9, D6 | `FD/experiments/lm_core/ssc/artifacts/ssc_registered/replay_v0{3,5}.json` | Q_NPD max: 0 in 2,556 states, 2 in 24 (v0.3); 0 everywhere in v0.5 | Tabulated |
| 18 | Two cliques under the joint flow (2026-09-28, 2017efc9a) | D1 | `FD/experiments/lm_core/theory/joint_ascent/npd_dynamics.log` | Lag scan: NPD > 0 only at 85° of {30°, 85°, 150°}. Drifting modules: NPD ≥ 1 for 0.263 of the time | The window is reproduced (s07): nonzero from 75° to 115° at 5° steps |
| 19 | NPD capacity surface v1 (2026-08-25) | Nested geometry as the input | `FD/experiments/lm_core/nursery_npd_capacity_surface_v1/calibration_summary.json` | "nearly every arm failed at the first write"; isolates no NPD effect (:75) | Read |
| 20 | Text, EEG, audio, AI-text features (2025-10 to 2025-12) | D10 band co-locking | `CL/artifacts/universal/2025-11-09/*.json` (npd_norm 0.5–1.0, fast_npd_max 1–2); DetectRL and audio features | Used as descriptors. The scaling hypothesis H-T4 has no result file | Not pursued beyond tabulation |

**Row 4, A9 details.**
- v1: NPD read 0 at all 160 consolidations, and 2 or 3 in all 160 noise pulses.
- v2: NPD read 0 at all 200 consolidations, and ≥ 1 in 198 of 200 noise pulses.
- v3: NPD held at 2–3 because inter-cluster coupling was set to α = 0–0.1 by hand. Global C stayed far below its synchronised value: cycle means 28.7–83.5 against ρ = 192, with C_local about 213.

**Row 5, exp details.**
- exp122–129: NPD read 0 or 1.
- exp134: NPD read 1 throughout.
- exp135: final NPD per seed was SILENT {2, 0, 0} and THINKING {2, 2, 0}.
- exp136: 22 of 51 readings were 2.
- exp141: readings were 3–4 (the floor(log2) proxy).

---

## 3. What I re-ran or recomputed

| Script | What it does | Headline output |
|---|---|---|
| s01 | Tabulates NPD by controller phase in the three A9 result files | v1: consolidation {0: 160}; noise {2: 114, 3: 46}. Mean C 46.6 at consolidation vs 82.5–107.5 under noise. v2: C 180 vs 356–493 under noise |
| s02 | Every NPD field in the QC-1 and meter-v2 replays, by body and role | Q_NPD 0.0 in all 140–150 checkpoint means of modular and dense bodies; full_NPD_max is never anything but 0 or 2 |
| s03 | Per-state NPD histograms in the v0.3 registered result | Native {0: 14,395, 2: 5}; frozen {0: 13,416, 2: 24}; shuffled {0: 13,421, 2: 19} |
| s04 | Parses NPD EMA telemetry in 36 Living Mind logs | Zero-input control apr69b: 1.00 → 4.83 (max 5.00). No-living-mind control apr56: 4.97 vs apr55 at 4.96. Every resumed run longer than about 1,200 steps reaches 4.5 within 475–1,125 steps |
| s05 | NPD and I_phase pairs in the exp1xx results | exp135: I_phase 0.748 when NPD = 0 vs 0.689 when NPD > 0. exp136: 0.732 vs 0.688 |
| s06 | z4 verdict grid by noise level | See §4.3 |
| s07 | D1 and D2 on states of known order, with no learning | See §4.2 and §5.1 |
| s08, s09 | The LT-06 protocol re-run, with and without plasticity | See §5.1 |
| s10, s16 | NPD_spec and effective rank on graphs with no learned structure | See §7 |
| s11 | NPD_ms by checkpoint and role | See §6 |
| s12 | LT-05 initial state | NPD = 1 before any dynamics |
| s13 | QC-1 structural NPD_spec and effective-rank trends | See §8 |
| s14 | D1 hierarchy trace on random 3-D states | Level 0: 15 clusters, PAS 0.09 (fails). Level 1: 8 clusters, PAS 0.94. Level 2: no reduction, counted. NPD 3 |
| s15 | D1 on organism-like all-to-all bodies | Only the values 0 and 2 occur; synced reads 0; random reads 0 (400/400) |

Every script imports the original instrument code read-only from its source file, except s08 and s09. Those use a vectorised copy of the published simulator step and import the original `compute_npd`.

---

## 4. Why canon NPD is zero in the organism

### 4.1 The anchor (PROVED)

A connected graph whose bonds all pass the coherence gate does not split:
- `not_splits_of_coherent`, `FD/Foundation/Rung0_Substrate/NestedDepth.lean:138-144`;
- with `npd_eq_zero_iff`, :224: depth is 0 exactly when the top level does not split.

A settled, phase-locked organism has every bond at cos ≥ 0.303, so it reads 0. The Lean object is the structural recursion only; the PAS gate is explicitly deferred (`NestedDepth.lean` header).

### 4.2 Dense bodies can only read 0 or 2 (DERIVED, REPRODUCED)

The v0.3 bodies are built as follows (`FD/.../v03/DESIGN.md:30`):
- flat: 32 units all-to-all;
- dense and modular: P/L units bonded to every hidden unit, and modular adds 4 hidden modules of 8.

**Level 0.** On a complete graph, the components are maximal arcs of the phase circle whose neighbouring points are within 72.35° of each other. Two units lie in different components only if every path around the circle between them crosses an empty arc wider than 72.35°.

**Level 1.** A component's circular mean lies inside its arc whenever the arc spans less than 180°, which holds for any locked group. So any two component means are more than 72.35° apart, and level 1 never merges. The no-reduction rule then counts that level once. (A contrived chain wider than 180° could put its mean outside its arc; none of the 41,280 registered states shows the resulting signature of a 1 or a 3+.)

**The result.** The reading is 2 when PAS^(1) ≥ 0.5, rarely 1, and **never more than 2**. A split needs at least two empty gaps of 72.35°, so at most 4 groups exist (5 × 72.35° > 360°). With the PAS gate, two equal tight groups split only at lags in (72.35°, 120°].

**The data agree.**
- 41,280 v0.3 states give 48 readings of 2 and none of 1 (s03).
- Synthetic states on the same wirings (s15):
  - synchronised: 0;
  - uniform random: 0 in 400/400;
  - modules each locked at random offsets with random P/L units: 0 in 400/400 (the P/L units bridge everything);
  - 2–4 tight groups at random offsets: 0 or 2 only.
- A uniformly drifting two-module system spends (120 − 72.35)/180 = 0.2647 of the time in the window. The registered log measured 0.263 (`npd_dynamics.log:2`, scenario B). (DERIVED, agrees with MEASURED.)

**So when canon NPD fires in the organism, it is detecting a body broken into a few groups more than 72° apart, not clusters within clusters.** That fits where it fired:
- 43 times in the frozen and shuffled controls, against 5 times in native states;
- mostly at `pre`, before training;
- with I_phase lower whenever NPD > 0 in exp135, exp136 and exp138 (s05).

### 4.3 Canon NPD on disordered states (DERIVED, REPRODUCED, MEASURED)

The overwrite rule (:451-453) lets a deep level pass the PAS gate even when level 0 fails.

On a sparse 3-D lattice with uniform random phases, a bond passes the gate with probability arccos(τ)/π = 0.402. That exceeds the bond-percolation thresholds of the simple-cubic (0.249), BCC (0.180) and diamond (0.388) lattices. So the gated graph has a giant component made of noise. At level 1 it becomes one super-node carrying most of the mass, and level-1 PAS jumps from about 0.02–0.09 to about 0.86–0.95 (s14).

Measured readings:
- sc 6³ periodic, random phases: NPD 3 in 22 of 24 states. Thermal states at D = 4: NPD 2–3 in all 24 (s07).
- The 2-D square lattice (threshold 0.5) and the ring do not percolate. Random states there mostly read 0.
- The certification grid tracks noise, not order: NPD was positive 0.8% of the time at ½D* (I_φ 0.96), 54% at D* (I_φ 0.59) and 59% at 1.5D* (I_φ 0.18). Diamond read 0.94 and sc 0.99 at 1.5D* (s06).

So in sparse 3-D lattices, D1 is a disorder and percolation detector. In dense bodies it is blind at both ends: 0 for synchronised states and 0 for random ones.

### 4.4 Q_NPD

The quotient keeps the 32 P/L units as singletons and makes each module or block one meta-oscillator (`quotient_capital.py:60-68,91-98`). The P/L singletons stay bonded to every block, so the quotient is again nearly complete, and §4.2 applies. The measured result is Q_NPD 0.0 in every modular and dense checkpoint mean (s02), which matches the QC-1 receipt.

The lead's note "NPD identically 0" is **accurate for Q_NPD in modular and dense bodies and for every v0.5 state**. It is **not literally true for full-graph NPD**: flat bodies and the frozen and shuffled controls had rare 2s.

---

## 5. The lattice-theory "growth" results, checked against controls

### 5.1 LT-06 deep NPD (`CL/papers/current/lattice_theory/deep_npd_theorem.md:509-622`)

**What the document claims.**
- "Deep NPD is real and robust… confirms the recursive deepening mechanism" (:541-544), with NPD ≥ 2 on 6 of 7 topologies and 3 on the grids.
- The same document says the depth comes from "transient multi-cluster states during EXPLORE phases" with K_intra/K_inter ≈ 1 (:566-572).

**What I did.** I re-ran the published protocol: CONSOLIDATE 300 / EXPLORE 150 / ANNEAL 75, 15 cycles, D_explore = (D_low + D_high)/2 ≈ 1.67, NPD read every 25 steps in every phase, `max_npd` taken over the whole run. I ran it once with η = 0.05 as published and once with η = 0, which freezes K at 2.0 (s08 for seed 42, s09 for seeds 42–49).

| Topology | Arm | Max NPD per seed (42–49) | Share of readings ≥ 2 | Share ≥ 3 |
|---|---|---|---|---|
| kNN ring k=4 | learning | 2 2 2 2 3 2 2 2 | 0.169 | 0.0004 |
| kNN ring k=4 | **no learning** | 2 2 2 2 2 2 2 2 | 0.161 | 0 |
| kNN ring k=8 | learning | 2 2 1 1 1 1 2 1 | 0.001 | 0 |
| kNN ring k=8 | **no learning** | 2 2 1 2 2 1 1 2 | 0.004 | 0 |
| 8×8 grid | learning | 3 2 2 2 2 2 2 2 | 0.223 | 0.0004 |
| 8×8 grid | **no learning** | 2 2 3 2 3 2 2 2 | 0.237 | 0.0008 |
| 12×12 grid | learning | 3 3 3 3 3 3 3 3 | 0.351 | 0.0083 |
| 12×12 grid | **no learning** | 3 3 3 3 3 3 3 3 | 0.367 | 0.0143 |

**How the readings split by phase.** CONSOLIDATE (no noise) reads mostly 0. EXPLORE and ANNEAL (noise on) read 1–3.

**Plasticity did not differentiate the couplings.** K rose only from a mean of 2.0 to 2.36–2.40, with a standard deviation of about 0.1.

**The instrument fires on any state that is not synchronised.**
- On two internally locked cliques it reads 1 at every lag from 20° to 180° (s07).
- On thermal states with no plasticity, it reads 1–2 on the ring and the 8×8 grid and 2–3 on sc 6³.

**Verdict.** The values are REPRODUCED. The claim of "deepening under plasticity" is WRONG: the measurement is a max-statistic over noise-phase readings, and it is the same with learning switched off. The saved data file covers 1 of the 7 table rows.

### 5.2 LT-05 growth rate (`npd_growth_rate.md:512-515`; `coherence_capital_product_theorem.md` v4:447, :1156)

The document says "NPD 0→1 transition: confirmed". In the data, the first transition is at t = 0.01 for every η, so the claimed scaling T ∝ 1/η is absent.

The tracker starts from `prev_npd = 0` (`npd_growth_rate_experiment.py:408`), and the first measurement comes after one step taken from uniform random phases (:212, :388). Those random phases already read NPD 1 for seeds 42 and 0–3, 5 and 6, and 2 for seeds 4 and 7 (s12).

**Verdict: WRONG.** The "transition" is the random initial condition.

### 5.3 LT-04 spectral NPD (`npd_spectral_theorem.md:589` "The growth of NPD is a **theorem**"; :629-672 "fully confirmed")

The planted-K tests pass. Under the actual plasticity dynamics, the experiment's own file shows:
- spectral NPD = 0 at all 180 readings on the ring, and max 0 on the grid and the SBM;
- K_intra/K_inter between 0.969 and 1.033, against the R_crit ≈ 2.5 the theorem needs;
- the recursive NPD on the ring at 1 for the first 31 readings, then 0 for the rest.

**Verdict.** The dynamical premise (coupling divergence) was not observed. The "growth" remains ASSERTED: the document defers it to "many plasticity cycles", which were never run.

### 5.4 A9 cyclic (`a9_cyclic_experiment*.py`; journal `2026-02-09-a9-cyclic-topology-sweep.md`)

- **v1 and v2.** NPD was 0 at every consolidation and 2–3 in every noise pulse. Because ρ = N·K̄·B_fb·(1 + 1·NPD), with K̄ and B_fb fixed in v1, the capital C was highest during noise: v1 82.5–107.5 vs 46.6, and v2 405–493 vs 180 (s01).
- **v3.** Clusters "persist" only because the controller sets inter-cluster coupling to α = 0–0.1 (`a9_cyclic_experiment_v3.py:247-288`). That is hand-built modularity, and global C stays low (cycle means 28.7–83.5 against ρ = 192 when synchronised).

**Verdict.** MEASURED and REPRODUCED from file. As evidence that A9 grows nesting through learning, it is WRONG: NPD and C reward fragmentation.

### 5.5 exp135 "canon-grounded" (`CL/journal/theory/2026-02-22-exp135-canon-grounded-coherence.md:101-143`)

The journal reports "NPD +100%" (THINKING 1.33 vs SILENT 0.67) and "Proposition 4.2 VALIDATED". The data are `CL/out/exp135_full/results.json`:
- 3 seeds, final NPD SILENT {2, 0, 0} and THINKING {2, 2, 0};
- within a seed the per-cycle readings flicker between 0 and 2 (e.g. THINKING seed 2: 0 → 2 → 0);
- read with the stale τ = 0.7;
- I_phase is lower when NPD = 2 (0.689 vs 0.748).

**Verdict.** The difference is one seed, there is no untrained control, and the NPD = 2 states are less aligned. Validation of nesting is ASSERTED, not supported.

### 5.6 Protein exp05 (`EXPERIMENT_05_REPORT.md:116,126-137`)

The report calls ubiquitin's native-over-scrambled NPD gap (0.318 vs 0.041 at D = 0.2) the "Bach fugue" effect. The file shows:
- NPD 0 at D = 0 for every protein and both arms;
- the gap appears at one noise level only (0.088 vs 0.079 at D = 0.3);
- for trp-cage and villin, scrambled ≥ native at D = 0.3.

**Verdict.** This is a difference in how two fixed contact graphs fragment under noise (topology). It is not learned nesting. MEASURED; the hierarchy interpretation is ASSERTED.

---

## 6. Why NPD_ms reads only built-in modules (and plasticity)

**The mechanism.** NPD_ms clusters units by debiased PPC, which measures phase consistency of each pair across 256 random-start settles (`meter_v2.py:32-40,64-84`).
- In a modular body, the wiring itself makes pairs within a module phase-consistent across settles and pairs across modules much less so. UPGMA therefore shows a plateau at c = 4 modules whether or not the body learned.
- In flat and dense bodies with frozen couplings, there is no block structure and nothing reads (0 in 210/210).
- Any plasticity, even toward shuffled outcomes, introduces correlated coupling blocks that PPC sees.

**The measured trends** (`meter_v2_registered/analysis.json`, NPD_ms occupancy averaged over learning checkpoints; s11):

| Body | Frozen | Native | Outcome-shuffled | Before learning |
|---|---|---|---|---|
| modular-herm | 0.58 | 0.45 | 0.55 | 0.8 |
| modular-real | 0.53 | 0.58 | 0.82 | 0.6 |
| dense-herm / real | 0.00 / 0.00 | 0.32 / 0.20 | 0.43 / 0.67 | 0 / 0 |
| flat-herm / real | 0.00 / 0.00 | 0.42 / 0.40 | 0.48 / 1.00 | 0 / 0 |
| v0.5 gaussian-twin | 1.15 (B_96: 1.2) | 0.52 (**B_96: 0.0**) | 0.58 | 1.4 |

**The review receipts already narrowed this result.**
- `FD/experiments/lm_core/reconciliation/v2_receipts/lmw2-8f4f3e1a…/METER_V2_REVIEW_FIELDS.json` records "DOES_NOT_TRACK is partly definitional", "NPD_ms inert at beta 0.1", and "smooth 1-D field probe gives spurious depth 1 in 3/10 (no such null certified)".
- The meter's own docstring lists the canon defects it repairs: the shatter level counted as depth, the fixed threshold at every level, and the instantaneous flicker (`meter_v2.py:4-8`).

**Verdict.** The lead's note ("reflects built-in modules, not learning") is CONFIRMED, with one addition: in bodies without modules, NPD_ms tracks *plasticity*, not learning (shuffled ≥ native), and where it moves with learning it moves *down*.

---

## 7. The engine NPD_spec and the Living Mind "NPD ema"

**The cap and the warm-up (MEASURED).**
- `measure_npd_spec_v3` ended in `((n_significant + 1) as u32).min(5)` until 912af13ad (2026-08-12). The diff is shown by `git show 912af13ad`.
- The EMA is initialised to 1.0 (`parallel.rs:1364`), with α = 0.2.
- After every resume that logged more than about 1,200 steps, the EMA rose from 1.00 to ≥ 4.5 within 475–1,125 steps (s04; apr53 logged only 300 steps and reached 3.79). That is the EMA converging onto a raw reading already at the cap.

**The controls read the same as the treatments.**

| Run | Description | Final EMA | Max |
|---|---|---|---|
| apr69b | **zero-input control** | 4.83 | 5.00 |
| apr64 | full stack | 5.00 | 5.00 |
| apr65 | TinyStories control | 4.99 | 5.00 |
| apr56 | **no-living-mind control** | 4.97 | — |
| apr55 | H10 validation (paired with apr56) | 4.96 | — |

**Cold starts.** In cold starts (apr49, apr81-v2) the EMA wanders between 2.4 and 3.9 while L1 has fewer than about 250 nodes, and settles at about 5 once L1 passes roughly 330–370 nodes. That co-moves with graph growth, and no growth-matched control without learning exists.

**Structureless graphs read high (REPRODUCED, s10 and s16).** Uncapped NPD_spec readings:

| Graph | Reading |
|---|---|
| Uniform 2-D torus 16×16 | 32 |
| Same torus with 5% jitter in K | 19 |
| Uniform ring N=256, k=4 | 60 |
| Same ring with 5% jitter | 1 |
| ER graph, N=417, mean degree 63 | 4–6 |
| ER graphs at fixed degree, N = 50 → 400 | rises from 1 to 2–7 (a third to a half of the draws ≥ 5 at N = 400) |

Foundation's own deep-substrate code says the same: "flat torus reads NPD=5" (`FD/experiments/ep_kuramoto/deep_substrate.py:101-104`).

**What these readings mean for the documents.**
- The ROADMAP's success criterion, "NPD ema climbs from current ~5 toward higher tiers (6, 7, 8…)" (`CL/ROADMAP.md:43`, last touched 2026-05-11), could not be met while the cap was in place. WRONG as a criterion.
- **apr26 "NPD 1→2→3":**
  - the checkpoints and their anatomy readings are absent;
  - the run log has no NPD field;
  - the portal code notes that "apr26's 'NPD=2 at step 30K' finding … was such an artifact (gap at index 21)" (`CL/lattice_engine/portal/backend/anatomy.py:300-307`);
  - the D5 convention reports a cluster count as depth (:119-125).
  So the claim is NOT FOUND, and the instrument behind it is self-declared unreliable.
- **"NPD ema 1.0 → 1.16" (A1):** no log was found, and 1.0 is the EMA's initial value. NOT FOUND.
- **apr81-v2 "effective rank 182.62 = ~183 distinguishable mode scales":** a structureless ER graph of the same size and density scores 400–410, and uniform lattices score about 85% of N (s10). Effective rank is largest for structureless spectra, so 182.6 out of 416 says the spectrum is *less* uniform than random (heavy hubs or weights). It is not a count of hierarchy. The dump is absent, and the K_intra/K_inter 7–15 figure has no shuffle control in its script. The interpretation is DERIVED to be wrong; the number itself cannot be checked.

---

## 8. Other measurements on learned systems

**QC-1 structural readings by checkpoint** (s13; mean over 5 seeds, `pre` → B_96, against a maximum of 63 for effective rank):

| Body | Measure | Frozen | Native | Shuffled |
|---|---|---|---|---|
| modular | Q_NPD_spec | 2 at every checkpoint | 2 at every checkpoint | 2 at every checkpoint |
| dense | Q_NPD_spec | 3 at every checkpoint | 3 at every checkpoint | 3 at every checkpoint |
| modular-herm | full_NPD_spec | 3 constant | 3 → 2.2 → 4.0 → 2.2 (non-monotone) | 3 → 2.0 |
| modular-herm | effective rank | 51.75 constant | 51.75 → 60.96 | 51.75 → 57.39 |
| modular-real | effective rank | constant | 50.75 → 60.05 | 50.75 → 57.06 |
| dense and flat | effective rank | — | native ≈ shuffled | native ≈ shuffled |

The quotient NPD_spec is a property of the declared partition. The learning-related signal is the rise in effective rank toward the structureless maximum: the modules' spectral separation *dissolves*. That matches the meter-v2 pre-statement "NPD_ms … dissolves toward 0 as learning integrates the modules". (MEASURED, REPRODUCED.)

**Deep substrate (July).** NPD was imprinted, so it was the independent variable, not a measured outcome.
- Memory: τ_e 2.44 / 3.09 / 2.78 for NPD 1 / 2 / 3, not monotone. Token DEPTH-NEUTRAL.
- Routing: d′ 1.05 / 0.98 / 0.79, accuracy about 2%. Token DEPTH-IRRELEVANT-TO-ROUTING.

(MEASURED, `deep_substrate_results.json` H_MEM and H_ROUTE VERDICT.)

**Transformers.** No NPD measurement on a transformer has a training trajectory or a control. The Gemma KV "npd_proxy" (0–2 per head) is self-labelled advisory. ASSERTED as anything more than a descriptor.

---

## 9. Every claim that NPD rose with learning or training

| Claim (where) | Data | Control available? | Check | Verdict |
|---|---|---|---|---|
| LT-06: NPD grows to HC(G) under plasticity; 3 on grids (`deep_npd_theorem.md:537-544`; `NPD_COMPLETE_2026-07-07.md:177,249-253`) | 1 of 7 rows saved (kNN k=4, max 2) | None in the original | I ran η = 0: same values, 8 seeds × 4 topologies (s09) | **WRONG**; values REPRODUCED |
| LT-05: NPD 0→1 confirmed; rate law (`npd_growth_rate.md:513`; capital theorem v4:447, :1156) | `npd_growth_rate_results.json` | — | First reading = random initial state = 1 (s12); T_first independent of η | **WRONG** |
| LT-04: "growth of NPD is a theorem" (`npd_spectral_theorem.md:589`) | `npd_spectral_results.json` | Planted fields | Spectral NPD 0 under dynamics; K ratio ≈ 1 | **ASSERTED** (premise not observed) |
| A9: noise cycles raise ρ via NPD (`a9_formal_closure.md:272`; `a9_internal_degree_generation.md`) | a9 v1–v3 JSON | Consolidation phases | NPD 0 at every consolidation; C peaks under noise; v3 modules made by hand | **WRONG** as learning; MEASURED as noise |
| exp135: NPD emergence, "Prop 4.2 VALIDATED" (journal 2026-02-22:101-143) | `out/exp135_full/results.json` | SILENT vs THINKING only | 3 seeds, values 0/2, NPD = 2 at lower I_phase, τ = 0.7 | **ASSERTED** (one-seed difference) |
| Protein exp05 "Bach fugue" | `results_05.json` | Scrambled graphs | Noise-only; one D level; topology | MEASURED gap; nesting **ASSERTED** |
| apr26: NPD 1→2→3 at 95–125k (handoff 2026-04-21:61-72; `NPD_COMPLETE:266-269`) | None | — | Detector later self-declared artifact-prone | **NOT FOUND** |
| apr48+: NPD ema climbs to ~5; ROADMAP "toward 6, 7, 8" | 36 logs | Zero-input and no-LM controls | Controls identical; cap 5; EMA warm-up; nulls read the cap | **WRONG** (artifact) |
| A1: "NPD ema 1.0 → 1.16" (handoff 2026-05-08:402) | None | — | 1.0 is the EMA initial value | **NOT FOUND** |
| apr81-v2: depth ≈ 183 mode scales | Dump absent | None | Structureless null scores higher | Interpretation **WRONG** (DERIVED); number NOT FOUND |
| Text/LLM scaling: NPD rises with model size (chat insights, `scaling_laws.md:3,11`) | No result file | — | — | **ASSERTED** (hypothesis only) |
| Meter-v2 NPD_ms in flat and dense bodies (rises from 0 after training starts) | `analysis.json` | Frozen, shuffled | Shuffled ≥ native | Tracks plasticity, **not learning** |

**Not a single case survives as "NPD rose because the system learned".**

---

## 10. What is formally established (PROVED)

| Theorem | File | What it settles |
|---|---|---|
| `not_splits_of_coherent`, `npd_eq_zero_iff`, `npd_le` | `FD/Foundation/Rung0_Substrate/NestedDepth.lean:138-144, 224, 238` | Coherent connected states read 0; depth is 0 exactly when the top level does not split |
| `npd_eq_one_of_shatter`, `npd_twoCliques = 2`, `npd_eq_npdProgress_add_shatterEnd` | `FD/Foundation/Rung0_Substrate/NestedDepthProgress.lean:58-59, 88-90, 103-107` | The canon instrument counts a non-coarsening split as a level; two locked cliques read 2 |
| `npdCapital`, `depthMultiplier_mono` | `FD/Foundation/Rung0_Substrate/UniversalCoherenceProduction.lean:55-130` | Algebra only: capital rises if depth rises. No dynamics |
| Proved ascent law | `FD/Foundation/Rung0_Substrate/JointCoherenceAscent.lean:28-31` | Explicitly excludes the canon composite with NPD |

**No Lean theorem says that NPD increases under any learning dynamics.** Both files are imported by `Foundation.lean:45-46`, so they are CI-built.

---

## 11. Final table

| System | Definition | Value | Trend | Control | Verdict |
|---|---|---|---|---|---|
| v0.3 organism, 6 bodies (Sep 2026) | D1 canon | 0 in 41,232 of 41,280 states; else 2; never 1 | None; native nonzero only at pre and after_R1 | Frozen, shuffled: more nonzero (43 vs 5) | MEASURED, REPRODUCED. Zero is mechanical (all-to-all → {0, 2}); not about learning |
| QC-1 quotient, v0.3 and v0.5 | D9 Q_NPD | 0 in every modular, dense and v0.5 checkpoint | None | Frozen = shuffled = native | MEASURED, REPRODUCED; "identically 0" accurate for Q_NPD |
| QC-1 structural | D6 NPD_spec (quotient) | Modular 2, dense 3, constant | None | All roles equal | Reads the declared partition |
| QC-1 structural | D7 effective rank | Modular 51.8 → 61.0 (max 63) | Up, native > shuffled | Frozen flat | MEASURED; rise means structure *dissolving* |
| Meter v2 | D8 NPD_ms | 0–2 | Modular: frozen ≈ native; flat/dense: shuffled ≥ native; v0.5 twin: native 1.4 → 0 | Frozen, shuffled | MEASURED, REPRODUCED; built-in modules plus plasticity, not learning |
| SSC replay | D1, D9 | Q_NPD 0 (v0.5); 24 of 2,580 checkpoint maxima = 2 (v0.3) | None | Roles | MEASURED |
| Two cliques, joint flow | D1 | 0/2; window 72.35°–120° | Time share 0.263 when drifting | Analytic window 0.2647 | MEASURED, DERIVED, REPRODUCED |
| LT-06 deep NPD, 7 graphs (Feb) | D2 (0.3 rad) | Max 1–3 | "Deepening" | **η = 0 gives the same** (s09) | Values REPRODUCED; claim WRONG; data file truncated |
| LT-05 growth rate (Feb) | D2 | Max 1 | "0→1 at t = 0.01" | Initial random state = 1 | WRONG |
| LT-04 spectral (Feb) | Eigengap/eigenvector | 0 under dynamics | None | Planted fields pass | Premise not observed; growth ASSERTED |
| A9 cyclic v1/v2/v3 (Feb) | D3 | 0 at consolidation; 2–3 under noise | Follows noise | Consolidation phases | MEASURED, REPRODUCED; NPD and C reward fragmentation |
| Random and thermal states (my nulls) | D1, D2 | D1: 0 synced; 3 on random sc 6³. D2: ≥ 1 for anything not synced | Non-monotone (D1) | No learning by construction | REPRODUCED; both instruments fire on disorder |
| z4 cert grid (Jul) | D1 | Pos. fraction 0.008 / 0.54 / 0.59 at ½D* / D* / 1.5D* | Rises with noise | Noise levels | MEASURED, REPRODUCED from file |
| Deep substrate (Jul) | Imposed NPD 1/2/3 | — | Memory neutral; d′ 1.05 → 0.79 | Matched operating point | MEASURED; depth did not help |
| exp122–142 (Feb) | D4, D1 at τ 0.7, D10 | 0–1; 0/2; 3–4 | Flicker; NPD = 2 at lower I_phase | SILENT vs THINKING (3 seeds) | ASSERTED |
| Protein exp05 (Feb) | D10-protein under noise | 0 at D = 0; ubiquitin 0.318 vs 0.041 at D = 0.2 | Noise-only | Scrambled graphs | MEASURED; topology plus noise, not nesting |
| Living Mind apr48–86 (Apr–May) | D6 EMA, cap 5 | 4.6–5.0 | "Climb" = EMA warm-up / graph growth | Zero-input, no-LM: same | MEASURED, REPRODUCED-null; artifact |
| Living Mind apr26 (Apr) | D5/D6 v1 | 1 → 3 claimed | — | — | NOT FOUND; detector self-declared faulty |
| apr81-v2 effective rank (May) | D7 | 182.6 / 417 | — | None | NOT FOUND; "mode scales" reading WRONG vs null |
| Transformers (Apr–May) | NJW / KV eigengap proxy | 0–2 | None | None | Descriptor only |

---

## 12. Coverage and limits

**Not opened or not run.**
- `foundation-runs/d1235` and `d1244`.
- No organism code: every organism number above comes from saved registered files.
- I did not re-derive meter v2's planted certification, and I did not reproduce the reviewer's smooth-field false positive (it is cited from the receipt).

**Not pursued beyond inventory.**
- The 37 protein-folding scripts, apart from exp05 and the exp07 table line.
- The EEG, audio and AI-text feature uses.
- `critical_memory_bkt`, the lab observables (they call the QC-1 panel; no saved lab runs were examined) and the v13+ organisms. The G3 correspondence notes that V013d "never computes NPD" (`lean_correspondence/G3_memory/test_NestedAddressCount.py:177-181`).

**Small deviations in s08/s09.**
- The simulator is vectorised, so summation order differs from the original's Python loops. Trajectories therefore diverge chaotically from the original after a while; only statistics are comparable. The one saved value (kNN k=4: 2 and 2) matched exactly.
- The Fiedler value uses `numpy.linalg.eigvalsh` instead of scipy `eigsh`, which computes the same quantity.

**Where the files are.**
- Script outputs: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_measured/sNN_*.out`.
- File indexes:
  - `corpus_py_npd_files.txt` (193 Python files);
  - `foundation_py_npd_files.txt` (43 Python files);
  - `corpus_data_npd_files.txt` (11,715 data files, 11,520 of them in z4 verdict-grid copies inside corpus worktrees).
