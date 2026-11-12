# Transformers as coupled oscillators in the parent corpus: a map, the evidence, and leads for the organism

Worker report, 2026-11-11. Read-only on every repository. No organism or model was run. Small closed-form checks and
reads of saved JSON only; their scripts are in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_transformers/`
(`wilson_null.py`, `tau_sweep.py`, `asym_null.py`, `peek_heads.py`). Nothing under `foundation-runs/d1235` was opened.
Literature not searched.

Path abbreviations used below:

- `P/` = `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/`
- `CLC/` = `P/coherence-lattice-compression/`
- `F/` = `/Users/parzival/workspace/foundation-lean-integrate2/`

Evidence tags: PROVED (Lean, kernel-checked), MEASURED (a number with its result file present), MEASURED-NO-FILE (a
number reported in prose with no result file found), DERIVED (algebra or informal derivation), ASSERTED (stated with no
backing), WRONG (contradicted by the corpus's own data or by a check here), NOT FOUND.

---

## 0. Bottom line

1. **The owner's three phrases map onto real work, with uneven backing.** "Attention is coupling on a sphere" is a
   design frame. Its exact parts are PROVED in Lean as structural identities: LMHYP-0022/0023/0024, five files in
   `F/Foundation/Rung0_Substrate`. "Fiber bundles projecting down to an effective coupling dimension" is the
   fiber-bundle compression program (April 2026). There the "base" is the participation ratio exp(H2) of a singular
   spectrum and the "total space" is exp(H1) of the same spectrum. That is two entropy orders of one spectrum. It is
   not a measured bundle. The corpus's own most careful paper says the full bundle reading is a "design frame", and
   that only RoPE is a rigorous connection. "Language moves through its manifold in flows" is backed mainly by
   essays. The one direct topological test (winding of residual trajectories, SmolLM2) was **falsified**. The
   trajectories were contractible loops. The only measured flow facts are depth profiles of consecutive layer
   updates.
2. **What was measured on real transformers, with files present:**
   - Dead-head ablation on five models.
   - Score-matrix asymmetry and symmetrization ablation on three small models.
   - Cross-layer update alignment on GPT-2 and Qwen3-0.6B.
   - Per-layer spectral dimensions on SmolLM2, GPT-2 and Qwen3-8B.
   - Many Gemma4-26B KV-cache compression runs.

   Many headline numbers in the synthesis essays have no result file, or were measured on 34 to 81 tokens.
3. **Checks made here change four headline claims:**
   - The 95 to 100% dead-head precision sits at the base rate of individually safe heads (88 to 99.7%). The
     coefficient 0.96 does not matter (MEASURED from the saved JSONs).
   - The "Wilson holonomy slow-manifold decay" 246→37 is mostly what any product of random matrices does. An iid
     Gaussian null decays 417→108.
   - The "deeply irreversible" attention medians (0.38 to 0.58) sit at or below what random weights give (0.49 to
     0.70).
   - The Gemma4 "64-sample holdout" with "zero false positives" has 23 distinct samples. Its three positives are one
     item repeated, and that item is the training item.
4. **Leads for the organism.** The strongest is about the movement half (DESIGN 11.221). Three things agree:
   - In transformers, symmetrizing the most antisymmetric attention couplings costs perplexity in 2 of 3 models.
   - In the December 2025 lattice, a symmetric global K could not hold directed transitions.
   - In Lean, the antisymmetric part cannot live in the energy, and abelian phase holonomy cannot carry order.

   Together they predict that a small oscillator learner can hold order or context only in a directed current (or a
   non-abelian or keyed degree of freedom). Only time-ordered readings would see it. Section 6 ranks six leads.

---

## 1. What the owner's sentence corresponds to in the files

| Owner's phrase | Closest work in the corpus | Exact words found? |
|---|---|---|
| "transformers as loop dynamics in high dimensional coupled oscillator networks" | Lohe/vector-Kuramoto reading of attention (`CLC/docs/WHAT_IS_HAPPENING_INSIDE_A_TRANSFORMER.md` L56-76; `P/papers/publication/fiber_bundle_compression/PARADIGM_SHIFT.md` L11); "Wilson loops" W_O^(l) W_Q^(l+1) as layer-to-layer transport (`P/papers/current/GEOMETRIC_KV_DYNAMIC_CHART_SELECTION.md` L148-156; `P/journal/theory/2026-04-09-fiber-bundle-compression-session.md` L51-59); Lean LMHYP-0022..0024 | "loop dynamics" in this sense: NOT FOUND. The two hits are unrelated (`P/journal/2025-11-14-handoff-coherence-decoder-cgat-fingerprints.md` L62; `P/papers/current/lattice_theory/v4_episodic_memory_theorems_2026_05_07.md` L128, closed-loop token feedback). |
| "many of the dimensions are actual fiber bundles projecting down into lower dynamics of their effective coupling dimension" | Fiber-bundle compression: base = d_eff = exp(H2), total = d_total = exp(H1), fiber = "routing overhead" (`P/journal/theory/2026-04-09-fiber-bundle-compression-session.md` L12-33; `CLC/clr_optimize/clr_optimize/wilson.py` L16-19, L188-219; `P/papers/publication/fiber_bundle_compression/paper.tex` L299-525). Also the tangent bundle: states sit near one point while motion uses ~110-156 tangent directions (`P/journal/theory/2026-03-24-hyperspherical-correction.md` L21-39). | "base space", "fiber", "projecting to the base space fails" appear (paper.tex L460-473). "Effective coupling dimension" verbatim: NOT FOUND. |
| "language moves through its manifold in flows" | Semantic kinematics on sentence-embedding trajectories (`P/journal/2025-10-30-kinematics.md`); "Language as Flow" lattice essay (`P/papers/current/resonance_model/language_as_flow_theory.md`, copy at `P/lattice_engine/docs/LANGUAGE_AS_FLOW.md`); "reasoning is winding on the PLM torus" (`P/lattice_engine/docs/INTELLIGENCE_ON_THE_MANIFOLD.md` L72-86); depth-profile measurements (§3 rows 6-7) | "flows through the manifold" verbatim: NOT FOUND. Closest: "Language is a sequence of perturbations that ... produce coherent trajectories" (INTELLIGENCE_ON_THE_MANIFOLD L94). |

**The word "fiber/bundle" has at least six meanings in the corpus.** Readers should not merge them.

| Meaning | Where | Status |
|---|---|---|
| (a) exp(H1)/exp(H2) gap of one activation spectrum ("routing multiplier") | fiber_bundle_compression journal L12-33, paper.tex L496-525 | DERIVED as a definition. The "safe dimension" theorem has "TODO: Proof" (paper.tex L519-523). |
| (b) sequence position as base, content as fiber, RoPE as U(1) connection | `CLC/papers/coupled_oscillators/paper.md` L65-73; `CLC/THE_GEOMETRY_OF_INTELLIGENCE_2026-07-07.md` L54-59 | RoPE part exact (DERIVED, standard algebra). The full bundle is a "picture" by the paper's own words (L73). |
| (c) specialist heads as "routing fibers" | `P/journal/theory/2026-04-15-k-eff-attention-entropy-sensitivity.md` L72-81 | ASSERTED |
| (d) KV cache as a bundle over token-time and depth; head "bundles" by CKA; charts | `P/papers/current/GEOMETRIC_KV_DYNAMIC_CHART_SELECTION.md` L55-67; `CLC/docs/WHAT_IS_HAPPENING_INSIDE_A_TRANSFORMER.md` L279-287 | Design language over measured head groupings |
| (e) trivial product E = U × F: semantic position × oscillator fingerprint | `P/papers/current/lattice_theory/universal_manifold_specification.md` L308-322; `P/papers/current/manifold/universal_multimodal_binding.md` L50-63 | Definition. The "trivial bundle" is stated as such. |
| (f) lattice: the CRS fingerprint Ψ: M_m → R^4 as a submersion whose fibers are gauge-like classes | `P/lattice_engine/docs/theorems/UNIVERSAL_PLM_MANIFOLD.md` L471-550 | DERIVED, informal. The Jacobian rank is "verified: each column has a dominant component in a different row" (L530-532). Not Lean. |

---

## 2. Map of the work

Dates are from file headers where present, otherwise file mtime.

| # | Path | Date | Claim | Backing data/code | Status |
|---|---|---|---|---|---|
| 1 | `CLC/docs/WHAT_IS_HAPPENING_INSIDE_A_TRANSFORMER.md` | May 2026 (mtime 05-11) | Transformers "are oscillator networks, mathematically" (L437-441). A layer is "literally" Lohe sphere oscillators (L76). The coupling manifold has d_eff≈42-48 and the rest is "fiber" (L226-239). Dead-head table on 6 models (L172-181). Random-init 9-18× (L193-202). | Essay. Five of the six dead-head rows are backed (row 11). The Gemma-3-4B row and random-init numbers have no artifact (see row 3 L72 and row 4 L130). | Frame ASSERTED. Several numbers MEASURED elsewhere. Some WRONG or unbacked (§4). |
| 2 | `P/papers/publication/fiber_bundle_compression/PARADIGM_SHIFT.md` | 2026-04-10 | Corrected dimensions: SmolLM2 d_eff 41.4, d_total 115.8; GPT-2 47.8 and 129.8 (L47-56). 2×d_total projection rule (L60-80). Wilson k-plaquette decay 246→37 is "first direct empirical confirmation of Fenichel slow-manifold concentration" (L88-111). Winding falsified (L287-309). Full-layer state ~900+ dims (L235, L344). U-shape (L152-161). | Scripts in `CLC/scripts/` (e.g. `bottleneck_wilson_surgery.py` L109-126). No result JSONs located for the Wilson decay table or the winding table. | Mixed. Corrections and negatives are careful. The Wilson "confirmation" is WRONG as stated (§4.2). |
| 3 | `CLC/THE_GEOMETRY_OF_INTELLIGENCE_2026-07-07.md` | 2026-07-07, correction 07-09 | "Canonical" synthesis. RoPE as connection (L54-59). Joint-layer d_eff 2-19 and rank-2 at logit cosine 1.0000 (L92-97). "Reasoning is winding on the PLM torus" (L103-106). K-side 250-800× V-side (L130-139). Knife-edge ledger (L170-201). | Gemma4 runs under `CLC/out/cloud_runs/` (present). GPT-2 manifold numbers come from journal 2026-04-08 (34 tokens). | Mixed. Restates the winding/torus claim **after** it was falsified in row 2 (WRONG). |
| 4 | `CLC/papers/coupled_oscillators/paper.md` | 2026-07-08 | External draft. Only cross-architecture claim: dead-head τ=0.96/√d precision on 5 models (L102-116). Says 0.96/√d sits at the random-cosine null scale (L122-126) and the bundle framing is a picture (L71-73). Corrects the six-model and random-init claims (L128-131). | `CLC/papers/head_pruning/data/*.json` (5 JSONs present). | The most honest transformer document. Base-rate problem not noted (§4.1). |
| 5 | `P/papers/publication/fiber_bundle_compression/` (README, HANDOFF, AE_V2_RESULTS, WILSON_SURGERY_RESULTS, TOPOLOGICAL_WINDING_EXPLORATION, paper.tex/pdf) | 2026-04-09 to 04-11 | "Three fiber bundles" (paper.tex L299-311). d_total = exp(H_Shannon) "theorem" (L496-525). Strong-coupling d_total → √(2πeK) (L527-538). Connection curvature [W_Q,W_O]≈0.051 (L555-559). | README says "SKELETON — validation in progress" (L3). Theorem marked "TODO: Proof". Curvature line is a skeleton comment. | DERIVED/ASSERTED. Some engineering numbers MEASURED. |
| 6 | `P/journal/theory/2026-04-09-fiber-bundle-compression-session.md` | 2026-04-09 | First fiber-bundle numbers: GPT-2 29/66 ×2.46, SmolLM2 25/57 ×2.35 (L29-37). Attention/MLP Wilson d_eff anti-correlated, Spearman −0.33 (L56). | Superseded by row 2's corrections (undersampled SVD: 512 samples vs 960 dims, PARADIGM_SHIFT L33). | Superseded. |
| 7 | `P/journal/theory/2026-04-08-vector-kuramoto-coupling-manifold-breakthrough.md` | 2026-04-08 | "Attention IS Vector Kuramoto" (L19-34). GPT-2 joint head d_eff 1.6-7.5 (L9-13). "PLM count predicts manifold dimension" (L188-205). Rank-2 projection of L11 attention output "ZERO information loss" (L295-307). Cross-layer d_eff 1.6 (GPT-2), 3.8 (Qwen3-8B), per-token trajectory d_eff 2.2 (L327-341). | "Experiment script used: inline in Claude session (to be formalized)" (L178). 34 tokens (GPT-2) and 81 tokens (Qwen3) (L372; `P/papers/publication/coupling_manifold/RESEARCH.md` L33, L102, L398). | MEASURED-NO-FILE on tiny samples. Superseded (§4.4). |
| 8 | `P/journal/theory/2026-03-24-hyperspherical-correction.md` | 2026-03-24 | Ambient PR ≈1.1 at GPT-2 L3-L9 is a coordinate artifact. Tangent-space PR is 110-156 (L21-39). "Rotation heads" (L63-73). | No script or result path given in the entry. | MEASURED-NO-FILE. Important, and it contradicts row 7 two weeks before row 7 was written. |
| 9 | `P/journal/theory/2026-03-25-plm-torus-unification.md` | 2026-03-25 | The PLM manifold is T^6 in GPT-2. 97% of "dead" heads are rotation specialists (L18-20). "~24 heads × 0.02 × 6 PLMs ≈ 150" dressed tangent directions (L56-58). | None for the 97%. | ASSERTED. The arithmetic at L58 is WRONG: 24×0.02×6 = 2.88. |
| 10 | `P/journal/theory/2026-04-15-k-eff-attention-entropy-sensitivity.md` | 2026-04-15 | Fraction of "ordered" heads predicts pruning damage, R²=0.9997 (L1, L44-62). Specialist heads = "routing fibers" (L72-81). | `CLC/out/k_eff_diagnostics/{qwen3_8b,gemma3_4b,gemma4_e4b}_k_eff.json` (present). | MEASURED on n=3 models with a 2-parameter fit (1 degree of freedom). R² is uninformative. The entry itself says "n=3 ... Need replication" (L3). |
| 11 | `CLC/papers/head_pruning/` (paper.md, data/, scripts/98_verify_threshold_bundle.py) | 2026-03-21 data, script 09-23 | Dead-head precision table (5 models). | 5 frozen JSONs present. `threshold_transfer_summary.json`, listed in `data/README.md`, is **absent**. I re-ran the verifier read-only and it reproduces the table. Random-init control script `P/papers/publication/coherence_guided_transformer_pruning/scripts/98_random_init_control.py` prints only (L123-148) and saves no artifact. | MEASURED. See §4.1 for base rate. |
| 12 | `P/papers/current/GEOMETRIC_KV_DYNAMIC_CHART_SELECTION.md` + `P/journal/2026-05-11-geometric-kv-dynamic-chart-selection.md` | 2026-05-11 | KV cache as a bundle atlas. Load-bearing transport closures L17→L23→L29 (4K), plus L5.kv0 (8K). Exactness is "not globally additive". Phase-gated holdout of 64 gave 3 selected, 0 FP (L134-144, L213-221). | `CLC/out/cloud_runs/20260511_174539_clr-geomkv-gemma4-26b-8kgatehold/results/geometric_kv_gemma4_26b_ce_8k_l5kv0_gate_holdout/*.json` (present; the journal's folder name `..._phase_gate_holdout64/` does not match the actual name). | MEASURED, but the holdout claim is WRONG as a holdout (§4.6). |
| 13 | `CLC/docs/analysis/CROSS_LAYER_COUPLING_2026-07-09.md` | 2026-07-09 | Effective layer count by per-token PR of update directions: GPT-2 6.75/12, Qwen3-0.6B 15.35/28. Consecutive-update cosine rises late (to 0.58 and 0.55), then the final block flips (−0.31, −0.47). Cosine does not rank skip cost (L25-79). | `CLC/scripts/analysis/cross_layer_coupling_results.json` (present; values re-read and match). 6 prompts, ≤64 tokens, no held-out set (L103-106). | MEASURED (small). |
| 14 | `P/experiments/attention_thermo/ATTENTION_THERMO_2026-07-17.md` (+ prereg, `attention_thermo.py`, `out/thermo_*.json`) | 2026-07-17 | T1: score asymmetry median 0.472 / 0.578 / 0.379 (GPT-2, SmolLM2-135M, Qwen2.5-0.5B). T2: induction heads not the asymmetric ones (2/3 null). T3: symmetrizing the 8 most asymmetric heads costs ΔPPL +3.10 (2.5× random) and +3.87 (16× random), but −0.19 in Qwen (L8-14, L34-44, L84-99). | Prereg before statistics, result JSONs present. A deviation is disclosed (causal mask, L140-144). | MEASURED, preregistered. T1 lacks a random-weights null (§4.7). |
| 15 | `F/docs/CONTENT_K_ENERGY_THEORY_2026-07-17.md` | 2026-07-17 | Symmetric pair-local content coupling is a sphere gradient flow (PROVEN by algebra in the doc). Row-softmax is not (Poincaré argument). In the router toy the routing power comes from the competitive normalization, "exactly the energy-illegal part" (L16-31). | `content_k_energy_results.json` per L7. | DERIVED plus a toy experiment. Not Lean. |
| 16 | Lean: `F/Foundation/Rung0_Substrate/{GeneralizedDirectedLoheField, AttentionResidualJacobianBridge, NormalizedResidualRetraction, LoheContinuousDepthLimit, NormalizationFlowObstruction}.lean`; hypotheses `P/foundation/experiments/lm_core/hypotheses/LMHYP-0022/0023/0024.json` | Aug 2026 (receipts 08-19) | The tangent-projected single-head attention write equals a generalized directed Lohe field. The normalized residual update equals a retraction-Euler step. The depth limit is O(1/N) under supplied stability premises. A non-injective block is not a time-t map of any flow. | Kernel-checked. Each header states its hard boundary, e.g. GeneralizedDirectedLoheField L13-17: "does not prove that a trained transformer integrates the classical Lohe ODE". | PROVED (structural, conditional). The atlas places them in G15c, "None bears on the organism" (`F/docs/LEAN_ATLAS_2026-11-07.md` L665-674). |
| 17 | `P/lattice_engine/docs/theorems/UNIVERSAL_PLM_MANIFOLD.md` (= `P/papers/current/lattice_theory/universal_plm_manifold.md`) | 2026-02-10 / 04-16 | Lattice (not transformer): Fenichel slow manifold of dimension (m−1)+abs(E_inter) (L145-227). CRS submersion (L495-550). Winding-coherence law, meta-kinematic angle (L575-664). | Paper proof sketch. Fenichel hypotheses (normal hyperbolicity, gap) are verified only in an ε→0 regime. | DERIVED (informal). Prop 6.4 (L666-685) is a non-sequitur: two orthogonal velocities need not lie one in T_phase and one in T_coupling. |
| 18 | `P/lattice_engine/docs/INTELLIGENCE_ON_THE_MANIFOLD.md` | April 2026 | Coupling manifold of 5 dims in GPT-2 L11, "a theorem ... and we have measured it" (L64-70). Torus T^k, "Reasoning ... is winding on the PLM torus" (L72-86). Different embedders share "the same manifold", with CRT roundtrip 1e-9 as evidence (L102). | Essay. | ASSERTED. The winding claim was falsified in row 2. The roundtrip of a pure rotation is ~0 by construction (`P/journal/2025-11-12-crt-canonical-resonance-transform.md` L65: "roundtrip ≈ 1e−9 (pure rotation)"), so it is not evidence of a shared manifold. |
| 19 | `P/journal/2025-10-30-kinematics.md` | 2025-10-30 | Semantic kinematics: sentence-embedding trajectories of one Claude–human dialogue. A toroidal structure index from persistent homology is far above a random-walk baseline at fast window bands (W=2,5,8) and is 0 at slow bands (L33-37). | Notebook `experiments/notebooks/semantic_kinematics.ipynb` (named, not opened). | MEASURED on n=1 dialogue, on an embedding model, not on transformer internals. |
| 20 | `P/papers/current/resonance_model/language_as_flow_theory.md` + journals 2025-12-06, 12-08, 12-09 | 2025-12 | Lattice (not transformer): "Some concepts are movements"; trajectory training. "100% role sensitivity" for "dog chases cat" vs "cat chases dog" (L162-209). | Journals: 10 words, 4 training sentences, seed 42 (`P/journal/2025-12-09-word-trajectory-learning.md` L100-109, L143). Role sensitivity 75% with 4 trajectories, 92.6% (25/27) with 27, and positional encoding made no difference (`P/journal/2025-12-08-contrastive-basin-carving-trajectory-training.md` L182-217). "Global K_field cannot encode directed transitions (averages over all sentences)" (12-09 L75, L235). | MEASURED, tiny. The essay's "100%" does not match the journal's 75% / 92.6%. |
| 21 | `P/papers/current/hybrid_lm/trajectory_physics_and_steering_report.md` | 2025-12-22 | "Memory is a physical force" with "100% causal efficacy". | Exp 67.3: random K gives "High KL, Low Entropy" like structured K (L85-91). Exp 67.4: a pulse "decays to zero immediately" and only a sustained drive persists (L93-98). | MEASURED-NO-FILE (code dir named, L124). Overclaimed. |
| 22 | `P/papers/current/manifold/*`, `P/papers/current/navigate/*`, `P/papers/current/hybrid_lm/{trajectories,trajectory_intelligence,riemannian_coherence,semantic_state_coordinate,infinite_context}.md` | 2025-11 to 2026-03 | Universal embedding manifold, navigation, Riemannian score models, lattice attention. | Mostly chat-written specs ("Here's the canonical navigation paper you asked for", navigate/canonical_manifold_navigation.md L1). | ASSERTED / design. Not about transformer internals. |
| 23 | `P/papers/current/settling_is_the_backward_pass.md` | 2026-07-02 | EP thesis: settling twice and differencing gives the gradient. | The file is **truncated**. It ends at L17 with a bare "##". | Fragment. |
| 24 | `P/papers/current/halo/*`, `P/papers/current/lattice_engine/*` | various | EEG/BCI hardware and a CFD solver spec | none relevant | Not relevant to this question. Checked by grep only. |
| 25 | `P/audits/2026-04-27-transformer-optimization-audit.md` | 2026-04-27 | Wilson holonomy retracted as a compression lever, "Do not propose Wilson again" (L270, L404). MLP hidden state d_total 9-28% of d_model refutes an earlier claim (L48, L271). | audit | Audit (reliable as a status record). |
| 26 | `P/papers/publication/general_theory_intelligence_consciousness/EXPERIMENT_INDEX.md` | 2026-08-13 | Lists the rank-2 384×, the fiber multiplier 2.5-2.8×, "rotation specialists 97%", the random-init 9-18× and CRT roundtrip as "E-S" (L50-55). | Points to rows 2, 7, 8, 9, 11 | Propagates claims that row 4 had already corrected (random-init) or that rows 2 and 8 had superseded. |

---

## 3. What was measured on real transformers

| # | Measurement | Models | Numbers | Result files | Evidence |
|---|---|---|---|---|---|
| 1 | Dead-head precision at τ=0.96/√d vs single-head ablation | GPT-2, GPT-2-medium, Qwen2.5-0.5B, SmolLM2-360M, OpenLLaMA-7B | 95.2 / 98.2 / 95.5 / 99.6 / 100.0% | `CLC/papers/head_pruning/data/*.json` | MEASURED (re-run here, reproduces). See §4.1. |
| 2 | Per-layer d_eff and d_total of attention output (after bug fixes) | SmolLM2-360M, GPT-2 | 41.4/115.8 (×2.80); 47.8/129.8 (×2.72) | No JSON located for the corrected table | MEASURED-NO-FILE |
| 3 | Same, per layer | Qwen3-8B | multiplier 1.66× to 5.54× across 36 layers | `CLC/out/qwen3_8b_v5/PIPELINE_REPORT.md` L41-77 (2026-04-12) | MEASURED. It does not show a stable "universal 2.5-2.8×". |
| 4 | Hook projection of attention output onto top 2×d_total directions | SmolLM2, GPT-2 | ΔCE +0.07, +0.09; sweep 0.5→3×d_total gives +1.25→+0.03 (PARADIGM_SHIFT L64-78) | not located | MEASURED-NO-FILE |
| 5 | Full-layer output compression (AE, linear, torus bottleneck) | SmolLM2 | best ΔCE +1.92 at rank 232; torus k=5,7,10 flat at +6.06; full-layer write ~500-900+ dims (L215-235) | `AE_V2_RESULTS.md` (prose) | MEASURED-NO-FILE. A negative. |
| 6 | Winding numbers of residual trajectories (24 prompts) | SmolLM2 | winding features 25% of a Spearman ceiling; random 20-dim projection 73%; top-20 PCA 99.8% Spearman, but ΔCE +2.95 (L293-326) | `TOPOLOGICAL_WINDING_EXPLORATION.md` (prose) | MEASURED-NO-FILE. Falsifies winding. |
| 7 | Consecutive layer-update cosine, per-token PR | GPT-2, Qwen3-0.6B (also SmolLM2 per L152-161 of row 2) | see §2 row 13 | `CLC/scripts/analysis/cross_layer_coupling_results.json` | MEASURED (6 prompts) |
| 8 | Score-matrix asymmetry, symmetrization ablation | GPT-2, SmolLM2-135M, Qwen2.5-0.5B | see §2 row 14 | `P/experiments/attention_thermo/out/thermo_*.json` | MEASURED, preregistered |
| 9 | k-plaquette W_O W_Q product d_total | SmolLM2-360M | 246, 120, 78, 57, 44, 37 for k=1..6 | not located | MEASURED-NO-FILE. No null (§4.2). |
| 10 | Per-head Q^T K bilinear spectrum, activation-weighted vs unweighted | GPT-2, SmolLM2 | 90% energy in 3 (GPT-2) or 2 (SmolLM2) of 64 dims weighted; 48 and 38 of 64 unweighted (paper.tex L1173-1183) | not located | MEASURED-NO-FILE |
| 11 | Tangent vs ambient PR of states | GPT-2 (by context: 12 layers, "EXP-102") | ambient 1.1, tangent 110-156 at L3-L9 | none named | MEASURED-NO-FILE |
| 12 | Joint head d_eff; cross-layer d_eff; rank-2 logit cosine | GPT-2 (34 tokens), Qwen3-8B (81 tokens) | 1.6-7.5; 1.6 / 3.8; logit cos 1.0000 at rank 2 on one prompt | inline session script, no file | MEASURED-NO-FILE, tiny and superseded |
| 13 | KV merging at decision points; K vs V sensitivity; deep-capture probe | Gemma4-26B-A4B-it, 4K/8K/16K | 0/6 closures save the hard six; K-side ~250-800× V-side (derived magnitudes); AUC 0.617 for the probe (n=26) | `CLC/out/cloud_runs/2026050*`-`202607*` (301 run dirs) | MEASURED, single model, small n |
| 14 | Phase-gated chart selection | Gemma4-26B 8K | 3/3 selected, 0 FP | present | MEASURED, but not a holdout (§4.6) |
| 15 | Attention-entropy "ordered fraction" vs pruning damage | Qwen3-8B, Gemma3-4B, Gemma4-E4B | R²=0.9997, n=3 | present | MEASURED, uninformative fit |

Not measured anywhere I found:

- Any trained transformer's trajectory as a solution of a Lohe ODE. LMHYP-0024 is conditional, and the atlas says so.
- Any holonomy of a non-RoPE connection.
- Any curvature with data behind it. The [W_Q, W_O] ≈ 0.051 line is a skeleton comment (paper.tex L555-559).
- Any random-weights null for rows 2, 3, 8 (T1), 9 or 10.

---

## 4. Problems found

### 4.1 Dead-head precision equals the base rate (MEASURED here, from the saved JSONs)

Each JSON stores, per head, `mean_cosine` and `safe_ground_truth`. Safe means the single-head ablation raised loss by
less than 0.020-0.028 nats. I computed the fraction of all heads that are safe, and the precision of the bare
threshold c/√d for several c (`corpus_transformers/tau_sweep.py`):

| Model | Base rate (all heads safe) | Bare c=0.5 | c=0.96 | c=1.28 | c=2.0 | c=3.0 | Flagged dead (with patience and protection rules) |
|---|---|---|---|---|---|---|---|
| GPT-2 | 0.882 | 0.841 | 0.862 | 0.852 | 0.855 | 0.848 | 0.952 |
| GPT-2-medium | 0.995 | 0.983 | 0.986 | 0.987 | 0.990 | 0.991 | 0.982 |
| Qwen2.5-0.5B | 0.932 | 0.931 | 0.942 | 0.949 | 0.948 | 0.937 | 0.955 |
| SmolLM2-360M | 0.958 | 0.967 | 0.968 | 0.967 | 0.963 | 0.962 | 0.996 |
| OpenLLaMA-7B | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |

- Picking heads at random gives 88-99.7% precision.
- The bare threshold at 0.96 is *below* the base rate on GPT-2.
- The coefficient (0.5 to 3.0) barely matters.
- What lift exists comes from the patience and protection rules, and on GPT-2-medium the flagged set is below the base
  rate.

So "95-100% precision, no fitted parameters, physics transferring" (WHAT_IS_HAPPENING L164-185;
THE_GEOMETRY_OF_INTELLIGENCE L70-73) measures mainly that single heads are almost always individually ablatable at this
tolerance. The paper's planned "de-calibration test", unrun per coupled_oscillators/paper.md L126, is effectively
answered by this table: any coefficient works. Also, the essay says SmolLM2 has 234 dead heads (L179). The JSON and
the paper say 261.

### 4.2 The "Wilson holonomy slow-manifold" decay is mostly generic (closed-form check here)

d_total = exp(Shannon entropy of σ²/Σσ²) of products of k pairs of iid Gaussian 960×960 matrices
(`corpus_transformers/wilson_null.py`, 2 trials, identical to 1 decimal):

| k | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| iid Gaussian null | 417 | 266 | 195 | 154 | 126 | 108 |
| SmolLM2 trained (PARADIGM_SHIFT L100-107) | 246 | 120 | 78 | 57 | 44 | 37 |
| ratio k6/k1 | null 0.26 | trained 0.15 | | | | |

Effective rank falls under repeated multiplication for any matrices, because singular values spread (a
Lyapunov-spectrum effect). The trained chain falls faster per doubling of k (×0.47-0.49 against ×0.55-0.64), but it
also starts lower. The fair null was never run, as far as I found: keep each trained W_O and W_Q, insert random
rotations between links, and compare. So "first direct empirical confirmation of Fenichel slow-manifold concentration"
(L109) and the match to "2k_torus ≈ 10-14" (paper.tex L1160-1165) are not supported. The audit already retired Wilson
as a compression lever (row 25). The theoretical claim was never retired.

### 4.3 The "routing multiplier" is an entropy-order identity, and it is not universal

exp(H1)/exp(H2) ≥ 1 for any spectrum, because Rényi entropies fall with order. Its size reflects tail heaviness. The
iid null above gives 1.31-1.47. The 2.4-2.8 "universal" figure is a layer average on two small models after
corrections. Qwen3-8B per layer spans 1.66-5.54 (§3 row 3). Calling the gap a "fiber" (wilson.py L16-19) adds no
geometric content: no projection map, no local triviality, no connection is measured. The corpus's best paper agrees
(coupled_oscillators/paper.md L71-73).

### 4.4 The "PLM count = manifold dimension" match rests on 34 tokens and was superseded twice

- Journal 04-08 measured GPT-2 joint head d_eff 1.6-7.5 on 34 tokens per layer, from an inline script (L178, L372).
  Its own research note says "With 34 tokens d_eff = 1.6, which may be artificially low" (RESEARCH.md L102).
- Two weeks earlier, 03-24 had already found that the ambient PR ≈1.1 is a coordinate artifact of states sitting near
  one point, and that the tangent PR is 110-156.
- Two days later, 04-10 found pooled low-d measurements were "a variance concentration artifact" of BOS/prefix bias,
  with per-layer subspaces not aligned (PARADIGM_SHIFT L146-150). It also gave corrected per-layer d_eff of 41-48.

The 2-8 figure, the rank-2 "384×" and the "pre-registered PLM hit" are nonetheless still MEASURED in
THE_GEOMETRY_OF_INTELLIGENCE L92-101, coupled_oscillators/paper.md L139-143, and EXPERIMENT_INDEX L50. The rank-2
result reads logit cosine on one prompt. Logit cosine over a 50k vocabulary barely moves under small changes. The same
program later found that task CE disagrees sharply with such similarity metrics (PARADIGM_SHIFT L311-334).

### 4.5 Winding/torus: falsified twice, still asserted

- On transformers: SmolLM2 residual trajectories are "contractible loops". No basis beats random at winding. Windings
  take values in {−2..2}, and the per-layer phase step is under π/8 (PARADIGM_SHIFT L287-309).
- On the organism side, the imprinted-vortex address lost to a smooth bump at every carry. Its token was
  NO-SEPARATION-WINDOW (`F/docs/WINDING_ADDRESS_PREREG_2026-07-07.md` L33-52).
- Still asserted afterwards: THE_GEOMETRY_OF_INTELLIGENCE L101-106 (July) and INTELLIGENCE_ON_THE_MANIFOLD L72-86.

### 4.6 The 8K "phase-gated holdout" is not a holdout (MEASURED here)

`l5kv0_holdout_gate_score.json` trains on Co samples [18, 41] and selects [64, 87, 110] in the holdout. In the
holdout's `gemma4_26b_ce_validation.json`, the 64 samples have **23 distinct** (baseline_ce, target_id) signatures.
Samples 64/87/110 are byte-identical (baseline CE 3.0994e-06, ΔCE 4.4349, ' Co'→' It'). In the training run, samples
18 and 41 carry the same signature. The data repeat with period 23. The "harmful" set [75, 98, 121] is one item three
times too. The 8K closure-confirm run has 24 distinct of 64; the 4K holdout has 57 of 64. So "Phase gate selected
exactly the three Co-class failures ... zero false positives ... Supported on 64-sample holdout"
(GEOMETRIC_KV_DYNAMIC_CHART_SELECTION L134-144, L220) is one item, seen in training, recognized again. I did not check
the 16K "hard six" for duplicates (no validation JSON in that run directory).

### 4.7 Attention irreversibility T1 has no random-weights null (closed-form check here)

For S = X Q^T K X^T with iid Gaussian Q, K (`corpus_transformers/asym_null.py`), asym_S = abs(S−S^T)/2 over abs(S)
(Frobenius) is:

- 0.704 for isotropic tokens;
- 0.665 when a shared direction carries half the token energy;
- 0.485 at 90% (range 0.14-0.71).

Real median heads are 0.38-0.58. That is at or below random weights, not "deeply irreversible" relative to chance.
T1's bar was the toy router, not random weights. W_Q ≠ W_K makes asymmetry generic, as the report says itself (L39,
L83, L152). **T3 is the informative result**: removing the antisymmetric part from the most asymmetric heads costs
capability in GPT-2 and SmolLM2. It does not in Qwen2.5.

### 4.8 Smaller items

- K_eff law: 2 parameters, 3 points, R²=0.9997 (§2 row 10). It carries almost no information.
- "Safe compression dimension" is labeled Theorem, with "TODO: Proof" (paper.tex L496-525).
- U-shape: paper.tex L1185-1199 says GPT-2 is U-shaped. The later GPT-2 measurement rises monotonically
  (0.14→0.58), then flips at the last block (`cross_layer_coupling_results.json`). Qwen3-0.6B is U-like (early 0.25,
  middle negative, late 0.55).
- WHAT_IS_HAPPENING L216-224 defines Shannon effective rank and calls it d_eff≈42-48. In the program's own
  definitions Shannon is d_total (116-130) and d_eff is the participation ratio (wilson.py L188-219).
- The essay says "MLP weights have much higher effective rank" (L133). The audit records the MLP hidden state as
  low-rank, d_total 9-28% of d_model (audit L48). These are different objects, and the essay's sentence is easy to
  misread.

---

## 5. What is PROVED that bears on these questions

| Lean (in `F/Foundation/Rung0_Substrate/`) | Content | Bearing |
|---|---|---|
| `GeneralizedDirectedLoheField` (`transformerAttentionWrite_eq_directedMatrixCoupling`, `tangentialAttention_eq_generalizedDirectedLoheField`) | single-head attention write = directed matrix coupling; its tangent projection = a directed Lohe field | The "attention is coupling" identity, exact at one state |
| `NormalizedResidualRetraction`, `LoheContinuousDepthLimit`, `NormalizationFlowObstruction` | residual+norm = retraction-Euler step; O(1/N) depth limit under supplied stability; a non-injective block is not a flow map | Makes "depth is a flow" conditional, and fails exactly where blocks are non-injective |
| `NonreciprocalFlow` (`directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym`) | a directed scalar coupling = gradient + antisymmetric current | Scalar phases only. Not proved for the matrix-valued field above. |
| `Cancellation` (`kuramotoEnergy_antisym_eq_zero`, `kuramotoGrad_antisym_eq_zero`) | the antisymmetric part of K drops out of the energy and its gradient | Directed association cannot be stored in the energy. This matches the December lattice finding that a global symmetric K "averages over sentences". |
| `StationaryCirculation`, `SpineCirculation` (DESIGN 11.221, `F/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md` L24702-24830) | a current can be laid on a resting medium without moving its state; price ≥ 2ΣA²/s; equal-time readings are blind to it; reading f then g minus g then f sees exactly it; the rotated pull J·∇ keeps the thermal density and resting points | The organism's movement half: the counterpart of the transformer's antisymmetric coupling |
| `PhaseRead` and the atlas note "phase sums generalize but products are impossible on an abelian substrate" (`F/docs/LEAN_ATLAS_2026-11-07.md` L181); `PlaquetteCurvature` (non-abelian bracket) | U(1) holonomy composes by adding phases, so it is blind to order | A context path cannot be stored as accumulated phase alone in the organism. Transformers have matrix transport (O∘V, W_O W_Q). |
| `CurrentMemorySeparation` | reciprocal memory matrix symmetric, directed current antisymmetric, kept apart | Shape vs movement as separate objects |

---

## 6. Ranked leads for the present organism

Each lead says what the corpus predicts, what it rests on, a test on a small oscillator learner, and what would
falsify it. I ran none of them.

**1. Order and context live in the antisymmetric part, and only ordered readings see it (strongest).**

- *Rests on:*
  - Transformer T3: symmetrizing the most antisymmetric heads costs ΔPPL 2.5× and 16× a random-head control in 2 of
    3 models (§2 row 14, MEASURED).
  - The router toy: routing power came from the non-gradient normalization (row 15, DERIVED plus toy).
  - The December lattice: a symmetric global K "cannot encode directed transitions", and directed transitions
    appeared only with per-word successor fields (row 20, MEASURED, tiny).
  - Lean `Cancellation` and 11.221 (PROVED).
- *Prediction:* on a sequence task where the same items come in two orders, a learner with a laid circulation (a
  rotated pull J·∇ or a directed table C with zero row sums) carries order information. Equal-time readings will not
  show it. The swap difference lagRate(f,g) − lagRate(g,f) will. Symmetrizing J or C removes order performance and
  leaves item memory and the resting state unchanged.
- *Persistence at rest:* after the drive is withdrawn, the ordered-reading asymmetry should stay at the thermal law
  as long as C is held. The cost is ≥ 2ΣC²/(thermal traffic) (`drivenJumpRates_entropyProduction_ge`). With C=0 it
  should decay like the "pulse" case of Exp 67.4 (row 21, effect "decays to zero immediately").
- *Falsifier:* order performance survives symmetrization, or equal-time readings already separate the two orders.

**2. Shared directions must be measured in tangent coordinates, against a spectrum-matched null.**

- *Rests on:* GPT-2 ambient PR 1.1 against tangent PR 110-156 (row 8). Pooled low-d being BOS-bias artifacts and
  per-layer bases not aligned (§4.4). Q^T K energy concentrated in 2-3 of 64 dims only under the input distribution,
  with 38-48 unweighted (§3 row 10).
- *Prediction for the organism:* its global phase mode (`phaseDrift_sum_eq_zero`, `gibbsDensity_commonShift`) will
  make any uncentered or ambient measure of "shared structure between memories" look very low-dimensional. Directions
  that are really shared will show up only after removing the common phase and weighting by the cue distribution.
- *Test (on saved organisms):* exp(H1), exp(H2), and their ratio for learned K-rows and for settled states across
  memories. Use (a) ambient and (b) phase-difference coordinates. Compare against the same spectra after random
  rotations. The iid ratio here is 1.3-1.5.
- *Falsifier:* ambient and tangent dimensions agree, or learned spectra match the rotated null.

**3. The middle anti-alignment of transformer depth is a current signature. A reciprocal settle should not show it.**

- *Rests on:* consecutive-update cosine profiles (row 13; PARADIGM_SHIFT L152-161). They are near zero or negative in
  the middle (Qwen3-0.6B to −0.16, SmolLM2 to −0.23), rise late to 0.55-0.58, and flip at the last block.
- *Reasoning:* a reciprocal gradient settle with small steps approaches its rest point along slow directions, so
  consecutive velocities align. Lean says reciprocal frozen-amplitude flows have no limit cycle (`KuramotoFlowGlobal`).
  Sustained anti-alignment needs a rotation, a large step, or forcing.
- *Test (saved settle traces):* the turning angle between consecutive phase velocities along settles. Compare the
  organism with C=0 against one with a rotated pull.
- *Prediction:* late alignment in both. A middle anti-aligned phase only with a current, or with a stiff step (check
  `EulerTrap`).
- *Falsifier:* the C=0 organism shows the transformer's middle anti-alignment at small step.

**4. Context as a path needs non-commuting transport. On U(1) phases, accumulated phase cannot hold order.**

- *Rests on:*
  - The atlas note on abelian products and `PlaquetteCurvature` (PROVED).
  - EMERGENT_SU2, "PRIMITIVE-REQUIRED" for the non-abelian sector (`CLC/docs/analysis/EMERGENT_SU2_2026-07-21.md`
    L28-29, DERIVED).
  - Transformer transport is matrix-valued (row 16).
  - RoPE is the one exact connection in the corpus, and it is abelian. It gives relative position, not order of
    content (coupled_oscillators L67-73).
- *Prediction:* for a sequence A,B vs B,A, any phase-only read of accumulated holonomy gives the same answer. Order
  must come from lead 1 (current or time-ordered readings), from keyed or gated couplings (the December successor
  fields, the organism's keys and homes), or from an amplitude or matrix degree of freedom.
- *Test:* products of per-step linearized settle maps for AB vs BA on saved organisms. The commutator norm is the
  curvature. It should be ~0 on the phase sector.
- *Falsifier:* a phase-only readout that separates AB from BA without keys or currents.

**5. Decisions ride on routing (keys), not content (answers).**

- *Rests on:* Gemma4-26B K-side sensitivity 250-800× the V-side (single run, derived magnitudes, row 3 L130-139).
  Value-side residual corrections failed while K-side ones mattered (ledger L175-183).
- *Organism match:* the key wear law and the key-write lever (DESIGN 11.230, 11.237) already point the same way.
- *Test (replay tool, by the lead):* equal-norm perturbations of key rows vs answer rows on saved organisms, with the
  decision flip rate measured.
- *Prediction:* key perturbations flip decisions far more often.
- *Falsifier:* comparable flip rates.

**6. Knife-edge decisions: perturbation at a near-tie flips to a generic attractor, and free-state readings cannot
predict it.**

- *Rests on:* the Gemma4 ledger (any one of six per-head perturbations flips the hard samples to bulk tokens), and a
  preregistered free-side probe with AUC 0.617 < 0.75, n=26 (coupled_oscillators L167-171). Single model, small n,
  and the 8K data repeat (§4.6).
- *Organism counterpart:* near-tie races (RaceLead, incumbency).
- *Test:* on saved traces, flip rate under small perturbation as a function of race margin. Then ask whether
  equal-time features predict flips better than chance, against the two-point (nudged minus free) contrast.
- *Prediction:* flip rate diverges as the margin goes to 0. Equal-time features do no better than chance. The contrast
  does.
- *Falsifier:* equal-time features predict flips (AUC ≥ 0.75).

**Not leads (closed by the corpus's own data):**

- winding or torus addresses (§4.5);
- Wilson-product dimension as evidence of a slow manifold (§4.2);
- the 0.96/√d "death threshold" as physics (§4.1);
- the routing multiplier as a geometric constant (§4.3).

On prior art: literature not searched. From background knowledge only, and unverified here: work treating
transformer tokens as interacting particles on the sphere exists outside this corpus. The corpus itself marks its
Kuramoto/RoPE prior art "[CITATION TO VERIFY]" (coupled_oscillators/paper.md L212).
