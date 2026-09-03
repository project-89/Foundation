# PREREG — Transformer-to-Lohe intervention test: the substrate-transfer leg (v1)

- **Status: DRAFT, NOT RUN.** Reviewer-authored by Claude Fable 5.1 (`foundation-intake-scout`, lease `20260903T200611Z`). Second half of the reviewer-proposed pair (first half: `PREREG_KBULK_FSS_v1.md`, scale invariance); this half tests substrate transfer.
- Intake: `docs/intake/KBULK_FSS_2026-09-03/` (OPS-INTAKE front door; creditless; DEVELOPMENT tier). Source: `docs/intake/TRANSFORMER_LOHE_2026-08-18/04_transformer_lohe_closure_experiment.json` (LMHYP-0025, parent LMHYP-0022). Once frozen and run it discharges the `next_obligation` of `program/claims/XFER-OSCILLATOR-IDENTIFICATION.json` (one layer-evolution and one causal-ablation prediction with matched alternatives).
- Lead: Michael (orchestrator). DRAFT until a FATAL-capable referee passes it; then FROZEN by content hash in `FREEZE.json`, with `predictions.json` (§4), before any intervened forward pass is inspected.
- **Honest cost:** no weights are cached here (`~/.cache/huggingface/hub` absent): ~9 GB of downloads; six models ≤ 1.7B in fp32 on Apple MPS (torch 2.9.1, 64 GB, no CUDA); ≈ 25k intervened passes per model batched by prompt ≈ 15 min/model plus ≈ 10 min/model fitting alternatives: **≈ 3–5 h compute, zero cloud spend**; driver, predictor, analyzer, self-tests **2–3 agent-days**; referee separate; ≈ 1 week elapsed. The local `mlxfast-gemma4-26b-a4b` checkpoint (14 GB, MoE, sandwich norms, MLX-only) is excluded.

## 0. Why this experiment

The program's central claim is a substrate-agnostic, scale-invariant law. What is formally in hand is narrower: `GeneralizedDirectedLoheField.lean` proves that the tangent projection of a single-head attention write **is**, algebraically, a directed matrix-coupled Lohe field under the Q/K softmax and O∘V transport, and `NormalizedResidualRetraction.lean` proves that `normalize(x + h·F(x))` **is** a retraction-Euler step. Both are identities at one discrete state; the umbrella decision (`v2_receipts/lmw2-7ab2b5045e44…/…DECISION_2026-08-19.md`) grants integration visibility only and "no generic-transformer, trained-model, empirical, MLP-forcing, or capability claim." What can fail empirically is what the identities leave outside: that the **MLP is inert local forcing** and that a perturbation **propagates through the attention coupling** as a Lohe system would. This test isolates exactly that, with interventions predicted before they are observed; trajectory fit is excluded by construction (intake risk 1).

## 1. Object identity

| Item | Fixed choice |
|---|---|
| Architecture family (one) | Llama-type **pre-RMSNorm sequential** decoder (attention then MLP; GQA allowed). Parallel-block (Pythia) and sandwich-norm (Gemma) families excluded. |
| Calibration widths | `HuggingFaceTB/SmolLM2-135M` (d = 576), `HuggingFaceTB/SmolLM2-360M` (d = 960) |
| Held-out widths (three) | `Qwen/Qwen2.5-0.5B` (d = 896), `Qwen/Qwen2.5-1.5B` (d = 1536), `HuggingFaceTB/SmolLM2-1.7B` (d = 2048) |
| Arm B, object-identity control (no verdict) | `gpt2` (d = 768, **LayerNorm**): states projected onto the mean-zero subspace before normalization. Documents that the RMSNorm sphere and the LayerNorm quotient are different objects. |
| Normalization | RMSNorm gain `g` absorbed into the block operators (`Q ← Q·diag(g)`, likewise K, V, MLP input). **Unit state** `x̂ = r/‖r‖`, so the sphere is `S^{d−1}` in raw residual coordinates and the Lean `sphereRetraction` applies verbatim. Qwen2.5's Q/K/V biases are declared per-head constant forcing, not fitted. |
| "State" (token i, layer ℓ) | pre-block residual `r_ℓ`; attention write `w^A_ℓ = Σ_h Σ_j a^h_ij O_h V_h x_j`; MLP write `w^M_ℓ`; post-block residual `r_{ℓ+1} = r_ℓ + w^A_ℓ + w^M_ℓ`. All four captured for every token and layer. |
| Lohe step | `x̂_{ℓ+1}^{Lohe} = normalize(x̂_ℓ + h_ℓ,i · w^A_ℓ)`, `h_ℓ,i = 1/‖r_ℓ,i‖` **measured**, `w^A` from **frozen Q/K/V/O at the pre-block state**. Nothing fitted. |
| Layers | first 2 and last 1 excluded (the τ law's boundary protection); **calibration** = even-indexed remaining, **held-out** = odd-indexed. |
| Prompts | `prompts_v1.txt`: 64 fixed English paragraphs × 128 tokens, sha256 in `FREEZE.json`; 48 calibration / 16 held-out. |

## 2. The dimensionless law under test

Let an intervention (§4) change the attention write at layer ℓ. Define the tangential response at horizon k ∈ {1, 2} blocks, projected at the unperturbed pre-block unit state, `P = I − x̂_ℓ x̂_ℓᵀ`:

    Δ_meas(k) := P (x̂_{ℓ+k}[intervened] − x̂_{ℓ+k}[base])          measured on the transformer
    Δ_Lohe(k) := P (x̂_{ℓ+k}^{Lohe}[intervened] − x̂_{ℓ+k}^{Lohe}[base])  Lohe map iterated k steps, attention-only field

and the **intervention-response gain**

    χ_k(d) := ⟨Δ_meas(k) · Δ_Lohe(k)⟩ / ⟨‖Δ_Lohe(k)‖²⟩     (averages over held-out prompts, tokens, layers, interventions)

- **Collapse variable:** width d. Secondary collapse checks (reported, no verdict): depth fraction ℓ/L and token position t.
- **Universal parameters:** none fitted. χ = 1 is the exact value when the Lean identities are the whole story (MLP inert, coupling carries propagation).
- **Correction budget:** χ_k(d) = χ_k^∞ + a·d^{−1/2} (primary; the 1/√d fluctuation scale of the dead-head law), χ_k^∞ + a·d^{−1} (robustness). Nothing else may be added after unblinding.
- **Held-out:** widths {896, 1536, 2048}, odd layers, 16 prompts, and all four intervention types at magnitudes not used to fit any alternative.

**H_osc (the program's claim, `GENERAL_THEORY.md` §III.3 "mechanical, not metaphorical"; `coupling_manifold/PAPER_SKELETON.md` "equivalent to the Lohe sphere model"):** χ_1^∞ = χ_2^∞ = 1 within budget, and the zero-fit Lohe predictor beats every matched alternative on held-out data.

**H_mix (the reviewer's alternative):** the MLP is not inert. It responds to attention perturbations at first order, so χ_1 < 1 by a layer-dependent amount, and at k = 2 the attention-only iteration under-predicts, so a fitted linear response map beats it.

**Anchor (must pass first):** the causal-ablation constant already published for two of these models. With `c_h = E[cos(w^A_h, r_ℓ)]` and `τ(d) = 0.96/√d` (`coherence_guided_transformer_pruning/paper.tex`), the driver must reproduce dead-head precision within 3 points of the paper's 99.6 % (SmolLM2-360M, τ = 0.03098) and 95.5 % (Qwen2.5-0.5B, τ = 0.03207) under the paper's ablation tolerance. The size-free constant `√d·τ(d) = 0.96` is then **recorded** on the three held-out widths as the causal-ablation half of the XFER obligation; it enters no verdict because it was calibrated on these families. Failure: `TLI-ANCHOR-MISMATCH`, stop.

**Registered priors:** the lead's program predicts PASS at both horizons. The author's prior: χ_1 ≈ 0.6–0.9 (MLP write norms in these models are comparable to attention write norms, so the MLP's first-order response is not small); **FAIL at k = 2**, because the fitted linear map will beat zero-fit attention-only iteration; hence **INCONCLUSIVE-or-FAIL overall**; and that even a PASS will replicate on the shuffled-weight contrast (C5), i.e. be architectural rather than selected by training. Both priors are recorded so neither can be claimed afterwards.

## 3. Grid (Arm A)

| Parameter | Value |
|---|---|
| models | 2 calibration + 3 held-out (§1); fp32; greedy no-op decode (states only) |
| layers | all non-boundary layers, split even/odd |
| heads per layer | 4, chosen by frozen rule: two highest and two lowest `c_h` on calibration prompts |
| interventions | rotate θ ∈ {15°, 45°, 90°}; damp λ ∈ {0.5, 0.25, 0}; disconnect top-1 source; redirect top-1 → rank-2 source |
| seeds | 3 (random rotations, alternative-model inits) |
| horizon | k = 1, 2 |

## 4. Interventions and prospective predictions

Each intervention acts on the **transformer** (XFER assumption 3), on head h at layer ℓ, for every receiver token; its Lohe prediction is computed in closed form from frozen operators at the unperturbed pre-block state and written to `predictions.json`, hashed in `FREEZE.json`, **before** the intervened pass is run.

| Intervention | Applied to the model | Lohe prediction (tangent field change, then retraction; k = 2 iterates through layer ℓ+1's attention only) |
|---|---|---|
| **rotate** | `O_h ← R_θ O_h`, R_θ a seeded rotation in the head's output subspace | `P Σ_j a_ij (R_θ − I) O_h V_h x_j` (the raw formula; the Lean common-isometry covariance is conditional and is not assumed) |
| **damp** | head write scaled by λ (λ = 0 is the ablation the τ law used) | `(λ − 1) P Σ_j a_ij O_h V_h x_j` |
| **disconnect** | zero `a_ij` for the top-1 source j, softmax renormalized | `−a_ij P O_h V_h x_j`, renormalized weights |
| **redirect** | move receiver i's top-1 mass to its rank-2 source j′ | `a_ij P O_h V_h (x_{j′} − x_j)` |

**Matched alternatives** (fit on calibration prompts/layers/magnitudes only, never on anything held-out; parameter budget ≥ Lohe's, which is zero):

- **M1 unconstrained linear:** rank-16 least-squares map from the ambient write change to Δ_meas.
- **M2 static displacement:** per-(layer, type) mean Δ_meas on calibration.
- **M3 phase-order:** response confined to the mean-field direction `m = mean_j x̂_j`, one fitted scalar gain (scalar Kuramoto surrogate).
- **M4 generic neural-ODE:** per-layer 64-unit MLP tangent field trained on unperturbed calibration trajectories, applied to the perturbed state.
- **M5 ablated-Lohe:** (a) transport `O_h V_h` replaced by its isotropic scalar `tr(O_h V_h)/d · I` (scalar reciprocal coupling, the intake's named boundary); (b) attention weights frozen at unperturbed values (no softmax response).

Metric: normalized closure residual `ε_M = ‖Δ_meas − Δ_M‖ / ‖Δ_meas‖`, median over held-out cells; paired bootstrap (2000 resamples) on `ε_M − ε_Lohe`.

## 5. Controls

- **C1 analyzer self-test (before freeze):** PASS on synthetic χ(d) = 1 + 0.5·d^{−1/2} + N(0, 0.03) with Lohe residuals below all alternatives; FAIL on χ = 0.7 + 0.5·d^{−1/2}; INCONCLUSIVE with one held-out width missing. Output committed with the freeze.
- **C2 planted positive (exact):** a synthetic model of the same architecture with random frozen Q/K/V/O, **MLP zeroed**, gain 1. By the two Lean identities the Lohe prediction is exact: χ_1 = χ_2 = 1 to float precision, ε_Lohe ≈ 0; M1–M5 must not match this. A second plant adds a known small MLP (‖w^M‖/‖w^A‖ = 0.1) whose analytic χ deviation must be recovered.
- **C3 planted negative (shuffled operators):** predictions made with Q/K/V/O from a different layer (and, separately, heads permuted) applied to the real model. χ must fall outside [0.8, 1.2] and ε must exceed M2's; otherwise the observable is insensitive and the run halts with `TLI-PLANT-FAIL`.
- **C4 Arm B (GPT-2, LayerNorm):** same pipeline; no verdict.
- **C5 shuffled-weight contrast:** SmolLM2-360M re-initialized from seed (architecture intact, training destroyed; `GENERAL_THEORY.md` §V.5 control 2), printed beside the trained model. If trained and shuffled agree within CIs, any PASS is annotated **architectural** and may not be cited as evidence that training selects oscillator dynamics.

## 6. Decision rule (frozen with the analyzer)

1. Per width and horizon: χ̄_k(d) with bootstrap SEM over held-out cells; per-type and per-layer breakdowns reported.
2. Primary fit: weighted least squares of χ̄_k(d) on d^{−1/2} over all five widths; χ_k^∞ 95 % CI by bootstrap; robustness: d^{−1} fit and held-out-widths-only fit.
3. **PASS** iff C1–C3 and the anchor pass, the χ_1^∞ CI contains 1 with half-width ≤ 0.10, the χ_2^∞ CI contains 1 with half-width ≤ 0.20, each intervention type's χ_1 CI contains 1 on ≥ 2 of 3 held-out widths, and ε_Lohe < ε_M for all of M1–M5 at both horizons with the paired-bootstrap CI excluding 0.
4. **FAIL** iff C1–C3 and the anchor pass and either (i) the χ_1^∞ CI excludes 1 with |χ̄_1(d) − 1| > 3·SEM on every held-out width, same sign, or (ii) any of M1–M5 has ε_M ≤ ε_Lohe at k = 2 on held-out data with CI excluding 0 in its favor.
5. **INCONCLUSIVE** otherwise, naming the failing clause.

Terminal tokens: `TLI-A-PASS`, `TLI-A-FAIL`, `TLI-A-INCONCLUSIVE`, `TLI-ANCHOR-MISMATCH`, `TLI-PLANT-FAIL`.

## 7. Honesty gates

- `predictions.json` and all alternative-model fits are hashed before any intervened pass is inspected; no magnitude, head rule, layer split, or bar changes afterwards. A crashed cell is re-run once with the same seed and logged.
- Every cell, including C4, C5 and budget-exceeded cells, is in the readout table. Nothing is dropped.
- Alternatives see calibration outcomes; the Lohe predictor sees none. The verdict uses held-out splits only.
- The readout states the tier (DEVELOPMENT), grants no rung, claim, or packet credit, leaves LMHYP-0025 `open`, and is an intake artifact for `geometric_compression/causal_geometry` custody and the `XFER-OSCILLATOR-IDENTIFICATION` owner to adjudicate. A PASS satisfies that claim's `next_obligation`, not its statement.
- The C5 annotation (architectural vs selected) travels with any PASS wherever cited.
- The author's prior (§2) is disclosed. The referee must be able to return FATAL.

## 8. Scope

Smallest decisive version: one architecture family (Llama-type pre-RMSNorm sequential decoders), widths 576–2048, horizon ≤ 2 blocks, four intervention types, English text. It tests the empirical content outside the Lean identities and nothing else. It cannot establish a universal transformer theorem, an ambient ODE or continuous-depth statement (LMHYP-0024/0026/0028 stay conditional), an MLP-forcing identification, or anything about intelligence or consciousness; the C1–C4 battery of `GENERAL_THEORY.md` §V is untouched. A PASS says: in this family, at these widths, the intervention response is carried by tangential attention coupling as the retraction-Euler Lohe map predicts. A FAIL says the MLP or a fitted linear response carries it. Either is publishable.

## 9. Commands (registered form)

    PY=/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python
    cd <monorepo worktree>/06_intelligence/coherence_lattice
    X=experiments/geometric_compression/transformer_lohe_closure
    $PY $X/analyze_tli.py --selftest                                              # C1, before freeze
    $PY $X/run_tli.py --config $X/grid_v1.json --stage planted                    # C2, C3
    $PY $X/run_tli.py --config $X/grid_v1.json --stage anchor                     # §2 anchor
    $PY $X/predict_tli.py --config $X/grid_v1.json --out $X/out/predictions.json  # §4, then FREEZE
    $PY $X/run_tli.py --config $X/grid_v1.json --stage verdict                    # §3
    $PY $X/run_tli.py --config $X/grid_v1.json --stage controls                   # C4, C5
    $PY $X/analyze_tli.py --runs $X/out/runs --predictions $X/out/predictions.json --out $X/out/summary.json

Outputs: `out/runs/<model>/<layer>/<intervention>.npz` (all four states per token), `out/predictions.json`, `out/alternatives/<model>_<M>.pt`, `out/summary.json`, `out/REPORT.md` (χ_k(d) table, ε_M table, anchor table, `√d·τ(d)` on held-out widths, C5 contrast row).
