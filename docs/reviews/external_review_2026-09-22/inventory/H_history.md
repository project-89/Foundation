# H — History of attempts to put LEARNING INSIDE OSCILLATOR DYNAMICS (read-only reconstruction, 2026-09-22)

**Scope.** Every attempt this program has made at a real-time, backprop-free, continually learning mind *in* an
oscillator substrate, reconstructed in the program's own vocabulary with a crosswalk to standard terms, plus
root causes, literature, and the sharpest untested claim linking oscillator-native continual learning to
"intelligence as negative entropy".

**Path prefixes.** `F/` = `/Users/parzival/workspace/foundation-main/` (main `d6ce82b5`).
`P/` = `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/`.
`RCPT/` = `F/experiments/lm_core/reconciliation/v2_receipts/`. `SH/` = `F/experiments/lm_core/substrate_hybrid/`.

**Anchor provenance.** Unmarked anchors were opened by me in this session. Anchors marked **†** were opened in
this session by one of three read-only delegated readers (lm_core/Nursery/SH/RR; parent corpus; literature) and
reported with file:line quotes; those marked **†✓** I also re-opened and spot-checked. Literature items were
verified on arXiv/DOI pages by the literature reader; the four load-bearing 2025–26 preprints (Ahmadi, Litman,
Stern 2026, Scurria 2026) I re-fetched myself. Nothing here is cited that nobody opened.

---

## 0. One-paragraph answer

The program tried oscillator-native learning seriously and repeatedly (Dec 2025 → Aug 2026), and it
*proved* more than it *demonstrated*. The theory side is real: the Kuramoto energy is a certified gradient
flow; equilibrium propagation (EP) on it is exact (zero-T at paper level; finite-T `FiniteTempEP.lean` in the
kernel); the shipped CLR was shown to be the free-phase-only half of EP, which *explains* why coherence ascent
never learned a task. The empirical side hit a sequence of walls: EP matches the equilibrium gradient to 10
digits but loses to BPTT on recurrent temporal credit; restoring ω (natural frequencies) on random coupling gave
chaos, not memory; routing refused nine times; toy vehicles repeatedly failed their own feasibility gates; the
EP "write" on Nursery carriers did not settle (Aug 25). The program then pivoted in stages: first to a
cue-path complex-NLMS trainer ("not an EP-learning experiment", Aug 27), then to an integer *sampled surrogate*
of two-phase Kuramoto EP plus a frozen transformer (SH series, Sep 6–13), and finally (Sep 20) to an exact
**digital** projected-delta learner (B13) with the real Kuramoto solver re-attached only as a **reader** (B15)
and **feedback path** (B16, blocked on a cleanup crash). Every document from B13 on states explicitly that it is
*not* oscillator-native plasticity. Meanwhile the literature moved: EP on phase oscillators (Wang–Wanjura–
Marquardt 2024; Rageau–Grollier 2025), EP for natural frequencies ("the phase is the gradient", Ahmadi 2026),
exact finite-nudge thermal EP (Litman 2025/26), EP for non-conservative systems (Scurria et al. 2026), and a
no-go for scalable gradient descent in TRS-breaking dynamics (Stern et al. 2026). **Nobody — not this program,
not the literature — has measured a learning-thermodynamics ledger (information gained per entropy exported)
for a continually learning oscillator network. That is the sharpest open claim.**

---

## 1. Glossary — the program's language → standard terms

| Program term | Standard term / meaning | Where defined (anchor) |
|---|---|---|
| **Coherence capital C = I_φ·ρ** | A product "order × structure" scalar: I_φ = phase-alignment (Kuramoto order parameter or energy-normalized alignment), ρ = structural richness. Not a standard physical quantity; four inconsistent I_φ definitions and two ρ definitions exist. | `F/docs/COHERENCE_FIRST_FOUNDATION.md:195-202` (C = I_φ·ρ, "coherence ascent" Theorem L); rigorous form `P/papers/current/lattice_theory/coherence_capital_product_theorem.md:188` (C = I_phase·ρ) and :215 (intelligence flux I = dC/dt) †✓; ρ = N_active·K̄·B_fb·(1+β_npd·NPD) at :166 †; original `P/papers/core/main.tex:44,123` † |
| **ρ as per-bond negentropy** | ρ(K) = D_KL(von Mises_K ‖ uniform) = −ln I₀(K) + K·R₀(K): the negentropy of the single-bond phase distribution | `P/papers/current/lattice_theory/coherence_landscape_manifold.md:64-67` †✓ |
| **I_H** | Normalized coherence −H/H_max (energy form) or normalized negative Shannon entropy of token distribution (LM form) — two different objects sharing a name | LT-21 `P/papers/current/lattice_theory/canon/v4_2026-02-14/21_coherent_learning_rule.md` §2.3 †; `P/papers/current/hybrid_lm/brain_training_guide.md:89,2293-2297` † |
| **CLR** (Coherent Learning Rule) | A Hebbian-type coupling plasticity: K̇ = η[c·R₀(K) − 2K/r], c = cos Δφ; provably gradient descent on a von Mises single-bond free energy + L2 cost. Engine form dK = η·elig·ΔI_H − 2ηλK (eligibility = EMA of cos Δθ). | `F/Foundation/Rung0_Substrate/CLR.lean:7-16`; Rust `P/lattice_engine/src/l0_clr.rs:21-28` (per-head L0 variant); LT-21 line 50 † |
| **Shannon-CLR (LT-174)** | CLR + budget-neutral Fiedler-sensitivity redistribution S_ij = (v₂ᵢ−v₂ⱼ)² − ⟨·⟩ protecting bridge bonds | `P/lattice_engine/src/l0_clr.rs:3-7,13-16,25-27` |
| **R₀(K)** | Bessel ratio I₁(K)/I₀(K) = mean cos under von Mises(K) = single-bond order parameter / "thermal gain". R₀(2/π) = 0.30320246 = τ_PLM. | `F/docs/EP_KURAMOTO_2026-07-02.md:247-253`; `F/Foundation/Rung0_Substrate/Bessel.lean:27` †; `F/docs/NPD_COMPLETE_2026-07-07.md:85-88` |
| **PAS** (Phase Alignment Score) | Kuramoto order parameter \|N⁻¹Σe^{iθ}\| (amplitude-weighted variants) | `P/papers/core/main.tex:74` †; `F/docs/NPD_COMPLETE_2026-07-07.md:79` |
| **PLM** (phase-locked mode) | Fixed point / locked cluster of the gradient flow; operationally edges with cos Δθ ≥ τ_PLM | `F/docs/COHERENCE_FIRST_FOUNDATION.md:202`; `F/docs/EP_KURAMOTO_2026-07-02.md:110-112` (every ω-limit point is a PLM); `F/docs/NPD_COMPLETE_2026-07-07.md:74-75` |
| **NPD** (Nested-PLM Depth) | Hierarchical-clustering depth: max k with ≥2 clusters and PAS^(k) ≥ τ_PAS after recursive coarse-graining; also a spectral eigengap count. Three incompatible instruments share the name; also expanded elsewhere as "Nonlinear Phase Depth"/"Normalized Phase Dispersion". | `F/docs/NPD_COMPLETE_2026-07-07.md:1,56-64,78` ; alt expansions `P/journal/theory/2026-02-09-npd-growth-rate.md:9` †, `P/journal/theory/2026-02-14-living-lattice-canon-alignment-audit.md:102` † |
| **K_fast / K_slow** (/ K_succ) | Two-timescale plasticity: fast working-memory couplings vs slow consolidated couplings (+ directed successor overlay K_succ). Parent docs disagree on which rule writes K_slow; reconsolidation default-OFF. | `P/lattice_engine/docs/ENGINEERING_SPEC.md:335-345` †; `F/docs/EP_GAP_LEDGER_2026-07-03.md:197-198`; `F/docs/EP_RUNTIME_BRIDGE_FORMAL_2026-07-11.md:49-51` (k_total clamps only k_slow+k_fast) |
| **Settle** | Relaxation of the phase dynamics to a fixed point (gradient descent on H), with certified depth N*(μ,τ,β) from the clamped-Hessian minimum eigenvalue | `F/docs/EP_KURAMOTO_2026-07-02.md:413-417`; `F/docs/EP_BOUNDS_2026-07-03.md:115-123`; `F/docs/FAST_SETTLE_PREREG_2026-07-05.md:3-6` |
| **Clamp / Zeeman ear** | Input as a *soft* periodic external field E_in = −Σ hᵢ cos(θᵢ − φᵢ) (bounded below ⇒ Gibbs/EP valid) vs a *hard Dirichlet clamp* (phases pinned; gradient zeroed) | `F/Foundation/Rung0_Substrate/Zeeman.lean:1-38,78,107`; hard-clamp defect `F/docs/HANDOFF_JUDGMENT_2026-07-06.md:720-723` |
| **ω-drive** | Token input injected as natural frequencies ωᵢ (= a linear tilt −Σωᵢθᵢ, a "washboard"); unbounded below and multivalued on the torus | `F/Foundation/Rung0_Substrate/Zeeman.lean:4-10`; `F/docs/HANDOFF_JUDGMENT_2026-07-06.md:597-602` (engine `organism.rs:272`) |
| **EP-clean** | An input/coupling channel whose energy is periodic and bounded below so the Gibbs premise of finite-T EP holds | `F/docs/HANDOFF_JUDGMENT_2026-07-06.md:597-602`; `F/Foundation/Rung0_Substrate/Zeeman.lean:8-16` |
| **EP / nudge / ±β** | Equilibrium propagation (Scellier–Bengio): free settle, output-nudged settle, contrast of ∂H/∂W; on Kuramoto = contrastive Hebbian on cos Δθ | `F/docs/EP_KURAMOTO_2026-07-02.md:146-153,226-235`; finite-T kernel `F/docs/EP_GAP_LEDGER_2026-07-03.md:47` |
| **Coherence gate / E1** | Runtime certificate that the settled point is a nondegenerate minimum (grounded weighted Laplacian PD) — precondition of EP | `F/docs/EP_GAP_LEDGER_2026-07-03.md:64-76` |
| **Fiedler channel** | (a) Fiedler-vector (λ₂) soft mode of the clamped Hessian = grounded Laplacian, used to deflate the slow settle mode; (b) Shannon-CLR's Fiedler redistribution term | `F/docs/FAST_SETTLE_PREREG_2026-07-05.md:22-28`; `P/lattice_engine/src/l0_clr.rs:14-16`; defect: Rust `ep_grounded_lambda2` returns the full-graph Fiedler value, not the clamped one `F/STATE.md:30-34` |
| **Binding** | Joint constraint satisfaction by collective relaxation (settling several partial constraints into one consistent state) | `F/docs/BINDING_BY_RELAXATION_PREREG_2026-07-08.md:1-8`; positive token `F/docs/HANDOFF_JUDGMENT_2026-07-06.md:729-733` |
| **Ear / Mouth** | Learned input map (token→substrate coupling/field) / learned readout (substrate→token); shown algebraically to be layers of clamped token-oscillators coupled into the substrate | `F/docs/THE_EAR_2026-07-08.md:3-8`; `F/docs/MOUTH_AS_LATTICE_2026-07-08.md:1-6`; organs `F/program/architecture/living_mind.json:528-536` (EAR), :1202 (MOUTH) † |
| **L0 / L1 / N2** | L0 = transformer "transducer" (Kuramoto-style attention, backprop-trained, later frozen); L1 = symmetric always-on oscillator "mind"; N2 = second EP-legal oscillator network as steering organ (hippocampal analog) | `F/docs/EP_GAP_LEDGER_2026-07-03.md:30-34`; `F/docs/OVERLAY_LEARNING_LAW_2026-07-10.md:62-72`; `P/PARADIGM_HANDOFF_2026_05_08_CANONICAL_PRODUCTION.md:17` † |
| **Organs / rungs** | 18 architectural modules (WORLD…ANALOG) each with a 3–4 step capability ladder; 54 rungs, all open, none closed | `F/STATE.md:81-94`; `F/program/architecture/living_mind.json:7` (north star) and organ lines † |
| **North star** | "A grounded, persistent, continually learning resonant mind that uses language as a removable interface rather than as the state space of thought." | `F/program/architecture/living_mind.json:7` |
| **Nursery Growth Gate** | Proposed continual-learning acceptance test: naive mind → learn through consequences → survive restart → learn B without destroying A → selective revision → transfer; 7-step ladder (first 4 = minimal growth) | `F/program/living_mind/intake.json:69,100,160` (LMINTAKE-0001, `queued_for_human_scoping`) |
| **SH-01…SH-06** | "Substrate-to-hybrid learning closure": local task-aligned update → observed successor learning → actuation → trajectories+delayed credit → readable continual memory → frozen-transformer hybrid | `F/docs/intake/SUBSTRATE_HYBRID_LEARNING_2026-09-06/README.md:32-41` |
| **RR-01…RR-03** | Reliable Readout series on the SH06 primitive: RR-01 readout reliability; RR-02 frozen-transformer hybrid; RR-03 language memory with B1–B16 sub-stages | `SH/reliable_readout_v1/PLAN.md:1,18-22` †; `SH/rr03_language_memory_v1/PLAN.md:1,12-17` † |
| **IL-01/02/03** ("infinite learning") | IL-01 almost-sure liveness of a prescribed curriculum on the Phase51 square-chain law; IL-02 hitting-time rates; IL-03 useful continual learning (acquisition, retention, revision) | `F/docs/intake/INFINITE_LEARNING_2026-09-04/README.md:27,49-55` |
| **A9′** | Homeostat cycling noise phases (NOISE D≈1.5 / ANNEAL / CONSOLIDATE); EP measurements permitted only in cold phases | `F/docs/EP_ENGINE_PORT_SPEC_2026-07-05.md:24-28` |
| **Negentropy / negative entropy** | See §1.1 | — |

### 1.1 How "negentropy" is actually defined (four distinct objects — do not conflate)

1. **Thermodynamic (Foundation, kernel):** `thermodynamicNegentropy` = D_KL(p ‖ Gibbs equilibrium), with the proven
   identity F[p] − F_eq = β⁻¹·D(p‖p_eq) — "relative entropy is not merely a metaphorical 'negative entropy'"
   (`F/Foundation/Rung0_Substrate/FiniteNonequilibriumFreeEnergy.lean:6-13,51-64,77-82,140-145`). Under unpowered
   detailed-balance relaxation of the finite noisy Kuramoto chain, d/dt D = −σ (entropy production) and a calibrated
   coherence-capital rate cannot be positive (`F/Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean:208-230,248-253`).
   Generalized capital second law: 0 ≤ βW + I − scale·ΔC (`F/Foundation/Rung0_Substrate/CoherenceCapitalThermodynamics.lean:7-26,72-80`).
2. **Structural (parent):** ρ(K) = KL(von Mises_K ‖ uniform) — negentropy of a bond's phase distribution
   (`P/.../coherence_landscape_manifold.md:64-67` †✓).
3. **Informational (parent LM):** I_H = −H/H_max over output tokens "normalized negative entropy"
   (`P/papers/current/hybrid_lm/brain_training_guide.md:89,2293-2297` †).
4. **Time-averaged order (parent early):** NE = T⁻¹∫PAS dt (`P/papers/core/coherence-lattice.md:1205` †).

**Thesis statements:** "Intelligence is not computation. Intelligence is organized entropy export."
(`P/papers/current/coherence_and_thermodynamic_laws.md:309` †✓); intelligence = flux I(t) = Ċ ≥ 0
(`P/.../coherence_capital_product_theorem.md:215` †✓); Schrödinger framing "a Schrödinger whirlpool made of
phase … Intelligence … is what negative-entropy systems do when the medium … is rich enough to hold a model of the
world" (`F/docs/ON_THE_LIVING_MIND_A_TREATISE_2026-07-07.md:143-164`). **Current official status: frontier**, with
the explicit boundary "Local ordering is compatible with the second law only through explicit open-system work and
entropy export" and next obligation "Specify one driven oscillator experiment with first-law work/heat bookkeeping,
entropy-production bounds, and separately reported coherence and predictive information"
(`F/program/claims/PHY-NEGENTROPY-ACCOUNTING.json`; `F/program/architecture/living_mind.json:7164-7167`; `F/STATE.md:38-45`).
"Entropy deficit" does not occur in either repo (parent reader †).

### 1.2 The load-bearing identifications the program made (worth keeping)

- The CLR potential V = η[−c·log I₀(K) + K²/r] **is** gradient descent on a single-bond von Mises free energy
  (Z_vM = 2π I₀) — `F/docs/LEARNING_THERMODYNAMICS_2026-07-02.md:27-35`.
- The CLR's Hebbian term c·R₀(K) = ⟨cos Δφ⟩_free is **the free-phase Gibbs half of EP**; EP = the contrast
  ⟨cos Δφ⟩_nudged − ⟨cos Δφ⟩_free; LT-21's score identity is finite-T EP "with the wrong objective" (I_H instead of
  task cost) — `F/docs/EP_KURAMOTO_2026-07-02.md:237-309`; "one identity, two objectives" `F/docs/HANDOFF_JUDGMENT_2026-07-06.md:563-570`.
- **Consequence:** pure coherence ascent carries zero bits about the task; this retrodicts exp17's corr(ΔI_H, ΔL_CE)
  = 0.095, p = 0.46 (`F/docs/EP_KURAMOTO_2026-07-02.md:262-271`; `P/journal/2025-12-18-clr-replaces-backprop.md` Stage 5).
  In negentropy language: **raising coherence capital (negentropy) is not learning unless the negentropy is
  *predictive of the task*.** This is the same distinction Still et al. 2012 formalize (predictive vs
  non-predictive memory).

---

## 2. Chronological history of in-loop learning attempts

Verdict tokens are quoted exactly. "Substrate" names what the *learning* actually ran on.

### Era A — coherence-ascent plasticity (Dec 2025 – Feb 2026, parent corpus)

| Date | Name/ID | Substrate | Rule | Task | Arms/nulls | Outcome | Stated reason |
|---|---|---|---|---|---|---|---|
| 2025-12-05 | sparse-Hebbian basin carving | Kuramoto lattice K-fields | sparse (top-10%) Hebbian | concept basin retrieval | baseline dense | "3.6x basin differentiation and 83.3% retrieval accuracy" (`P/journal/2025-12-05-sparse-hebbian-breakthrough.md:50`) | shared single K_field "failed - everything homogenized" (`P/journal/2025-12-05-basin-language-learning.md:50` †) |
| 2025-12-11 | entropy-gradient CLR | amplitude lattice | CLR gated by \|aᵢ−aⱼ\| + metastability band [0.3,0.7] | word-trajectory selectivity | standard CLR | "Positive result" (`P/journal/2025-12-11-entropy-gradient-learning-discovery.md:50-52`) | first explicit "entropy export requirement" framing (:212); also "most 'learning' in standard CLR is noise" (:243 †) |
| 2025-12-18 | EXP-12–14, 17, 18 "CLR replaces backprop" | lattice-attention LM, weights frozen, K-fields plastic | free-phase CLR; then predictive-energy accept/reject | LM (WikiText-2) | — | K "barely changed"; exp17 corr 0.095 (p=0.46) → decoupled | "I_H and language modeling (L_CE) are decoupled" (`P/journal/2025-12-18-clr-replaces-backprop.md` Stages 3–6) |
| 2025-12-25 | plastic resonance | lattice | plastic K | — | static | "No Significant Improvement" (0.9626 vs 0.9628) (`P/journal/2025-12-25-plastic-resonance-report.md:42` †) | — |
| 2026-02 | EXP-102…121 pure-lattice language | 3D lattice | CLR variants | small LM tasks | — | e.g. 50% vs 25% @N=64; later audit: exp96 "99.8%" an artifact (`P/.../CLEAN_RIG_STANDARD.md:69` †) | leak (position t absorbs t+1) — later the reason EP needed a causal vehicle (`F/docs/EP_GAP_LEDGER_2026-07-03.md:230-233`) |

**Adjudicated later:** the Dec-18 accept/reject rule is "greedy zeroth-order descent — NOT equilibrium
propagation, not gradient-matching", needing O(d) probes per gradient vs EP's two settles
(`F/docs/EP_KURAMOTO_2026-07-02.md:18-19,58-97`).

### Era B — hybrid LM with lattice "mind" (Mar – Jun 2026, parent `lattice_engine`)

| Date | ID | Substrate | Rule | Outcome | Reason / later status |
|---|---|---|---|---|---|
| 2026-03-27 | **EXP-103 backprop fadeout** ("the −46% PPL") | ~15M GrowingLatticeTransformer (L0, Kuramoto-style sparse attention) + 3D DiamondEngine L1; AutoMathText-V2 | CanonCLR on L0 attention K_fast every 5 steps, backprop OFF after step 5K | Copy A PPL start 358.5, late mean 206.3; "baseline" 385.9; "−46%" = 385.9→206.3 (`P/lattice_engine/journal/theory/2026-03-27-backprop-fadeout-living-mind.md:39,103-117` †✓) | **CONFOUNDED** 2026-06-23: L1 arm carried an online B_succ token-frequency accumulator added to logits, PPL on moving stream, no held-out (`P/lattice_engine/docs/LIVING_MIND_MASTER_HANDOFF.md:2451` †✓). Never replicated in Rust: apr-q1 "plateaus at F1 ≈ 0.025" (`P/lattice_engine/src/l0_clr.rs:11-19`); "never replicated in the Rust engine" (`F/STATE.md:276-277`; `F/docs/HANDOFF_JUDGMENT_2026-07-06.md:506-512`). Note: this is CLR on a **transformer's attention coupling graph**, not on a free oscillator network. |
| 2026-03-28 | fadeout at step 40K | same | same | Copy A flat 108→108; CLR-alone Copy B 115→64 | K_patch "HURTS" (`P/journal/theory/2026-03-28-fadeout-maturity-mismatch.md` †) |
| 2026-04-27/28 | apr49–51, apr64/65 | Rust engine | bp-off | "STATISTICALLY INDISTINGUISHABLE"; "decisive null … 0.09σ" (`P/lattice_engine/journal/2026-04-28-apr64-apr65-tinystories-ab.md:3` †) | — |
| 2026-05-06/07 | apr-q1 (frozen L0 + Shannon-CLR, SQuAD) | Rust | Shannon-CLR | F1 ≈ 0.025 / 0.016; "Substrate-richness hypothesis refuted" (`P/lattice_engine/journal/2026-05-07-apr-q1-v3-mechanism-diagnosis.md:3` †) | frozen-branch CLR pathway absent (`l0_clr.rs:16-17`) |
| 2026-05-26/28 | bp-off continual learning | Rust | bp-off channels | "PASS_PRIMARY_ROBUST" then "CLOSURE_FLAT"; test "mis-posed", `--freeze-l0` "leaky", "L1 is not driven by L0's learned phases at all" (`P/lattice_engine/journal/2026-05-28-bp-off-mechanism-investigation.md:11-56` †) | L1 driven by a golden-ratio token hash, not by L0 phases |

### Era C — equilibrium propagation on the Kuramoto energy (Jul 2 – Jul 21, 2026, Foundation)

| Date | ID / doc | Substrate | Rule | Task | Arms / nulls | Outcome token | Stated reason |
|---|---|---|---|---|---|---|---|
| 07-02 | `EP_KURAMOTO_2026-07-02.md`, `ep_toy.py` | numpy Kuramoto, N=20, ω=0, T=0, inputs clamped | EP (symmetric ±β) | 6 random phase patterns | exact gradient; random-sign control | 4/4 PASS; cos 0.99999995; EP −92.7% vs random-sign +2.6% (:29-33,374-388) | toy-scale only; finite-β bias floor; basin hopping (:390-401); ω≠0 and noise flagged as engine deltas (:216-224) |
| 07-03 | `EP_GAP_LEDGER` Gap 1 decision | — | — | — | — | **option (b): "EP is L1's continual-learning rule"**, L0 transformer frozen (:23-34) | EP invalid for directed/causal L0 |
| 07-03 | Gap 2 `FiniteTempEP.lean` | finite Gibbs ensemble | finite-T EP | — | — | "CLOSED — KERNEL-CERTIFIED" (:47) | exact between Gibbs averages; Langevin/continuum stays carried |
| 07-03/04 | `EP_BOUNDS`, `SIGMA_DOT_INSTRUMENT` | toy | EP | toy | — | bias ≤ C·e^{−μτN}; one-sided nudge at truncated settle "DESTROYED (cos 0.006)"; EP learns to T=0.1, fails T=0.3; η = −ΔL/Q falls 0.148→0.024 (`EP_GAP_LEDGER:94-106,114-119`; `SIGMA_DOT_INSTRUMENT_2026-07-03.md:42-47,214-235`) | settle depth is an accuracy knob; heat budget grows with T |
| 07-04 | **EP-vehicle verdict** | recurrent symmetric Kuramoto, tokens as causal drive, P=468, T=0 | EP vs BPTT-through-settling vs zeroth-order | 12-token grammar next-token | 3 arms, carry-reset ablation | **"BRANCH 4 — EP UNDERPERFORMS … REFUTED at this scale"**: EP 0.637, BPTT 0.720, ZO 0.205; cos(EP, implicit) = 1.0 to 10 digits (`EP_VEHICLE_VERDICT_2026-07-04.md:8-33,53-56`) | deficit is the recurrent **carry** (cross-window temporal credit outside the equilibrium theorem): gap 0.083 → 0.028 on carry reset (:58-72,85-93) |
| 07-04 | bridge / topological eligibility | same | holonomy trace | — | adjoint identity | **REFUTED**: the "holonomy" is the adjoint = backprop; smooth cross-block gradient ‖Φ‖≈1e−5; carry is a **discrete basin flip** (π₀) (`EP_GAP_LEDGER:157-171`) | temporal credit is combinatorial, not smooth |
| 07-04 | **ω-restored vehicle** | same + σ_ω natural frequencies | EP-free sector probe | carry memory | guard for Floquet-1 | **"PARTIAL"**: diagnosis holds, "harmonic MEMORY … REFUTED"; pinned → chaos, no racetrack band (`OMEGA_VEHICLE_TEST_2026-07-04.md:19-44`) | dense random spin-glass W + strong pinning skips the locked window (:84-93) |
| 07-04 | band intersection | toy units | — | — | — | "PHASE-RESOLVED NESTING": EP-viable in cold A9′ phases only (`BAND_INTERSECTION_2026-07-04.md:9`) | NOISE phase too hot for EP |
| 07-05 | critical-carry vehicle | 2D-XY reservoir at QLRO edge, N=116, P=1692 | EP vs BPTT | grammar | carry ablation | **AMBIGUOUS** (EP/BPTT = 0.900); ablation gap inverts +0.028→−0.086 (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:1608-1624`) | "the edge is temporally inert for this vehicle"; settle depth N* ≈ 1899–2776, 4.9 h (`FAST_SETTLE_PREREG_2026-07-05.md:3-6`) |
| 07-05 | fast certified settle | critical vehicle | Fiedler-deflated EP | — | brute N* | **"FAST-CERTIFIED-CONFIRMED"**, median 2.42× (`FAST_SETTLE_PREREG_2026-07-05.md:181-185`) | engineering fix for critical slowing |
| 07-06 | **Rust engine EP port** (parent commit `902f837`) | Rust living lattice, ω=0 probe, f32 | ±β EP + 5 guards | route-i phase targets | exact / ZO | "PARITY-CONFIRMED": cos 0.99987; EP −93.0%; coherence gate 100%-skip on frustrated toy; "no language wiring, no backprop-replacement claim" (git log `902f837`, 2026-07-06) | ω must be zeroed to probe; running substrate untouched |
| 07-06→08 | routing matrix (9 tokens) | L1 settle | various | fetch-key→value | — | ROUTING-FAILS, RESONANCE-FAILS, GAUGE-FAILS, FLASH-ROUTES-BUT-TRIVIAL, DG-FAILS-INFO-ABSENT, L0-RAW-ONLY, … (`HANDOFF_JUDGMENT_2026-07-06.md:237-251`) | "medium is memory, not a wire" (:93-98); "survival-by-renewal" (:282-286) |
| 07-08 | **Rolling-EP** (learn to emit next token from own settle) | recurrent Kuramoto | EP over time | grammar A=4/n=40 | within-settle, shuffle, BPTT | **"VEHICLE-INFEASIBLE"** (`043ad39`) (`HANDOFF_JUDGMENT_2026-07-06.md:503,750-752`) | BPTT itself below chance on the vehicle |
| 07-08/10 | **Binding-by-relaxation + reservoir null** | structured vs random torus media | none (relaxation) | joint CSP | nested-CV random medium | **"BINDING-SURVIVES-RESERVOIR"**: lift +0.1329 vs +0.0125, 3/3 seeds (`HANDOFF_JUDGMENT_2026-07-06.md:729-733`) — the one clean mind-side positive, but it is inference, not learning | — |
| 07-09 | passive kernel / adversarial audit | — | — | — | — | PHYSICS-DECORATIVE later shown an asymmetric-selection artifact (`STATE.md:58-62`; `HANDOFF_JUDGMENT_2026-07-06.md:461-496`) | "who gets swept" |
| 07-10 | **EAR/MOUTH training** | Kuramoto + soft Zeeman ear + oscillator mouth | certified EP (gradient-exact mouth, cos 1.0; ear ~0.88) | rolling_ep grammar | — | **"VEHICLE-INFEASIBLE"** (`ba025b8`): BPTT 0.233 < chance 0.250 (`HANDOFF_JUDGMENT_2026-07-06.md:746-756`) | same infeasible grammar; also discovered every earlier vehicle used a **hard Dirichlet clamp whose gradient is zeroed** (:720-723) |
| 07-10 | overlay learning law | directed K_succ | — | — | — | NAMED OPEN PROBLEM: directed coupling cancels from −∇H; no EP certificate possible → N2 "steering organ" hypothesis (`OVERLAY_LEARNING_LAW_2026-07-10.md:5-9,58,62-72`) | cancellation theorem |
| 07-11→18 | semantic ear-mouth v1→v1.6 | Kuramoto + semantic ear | EP | one-step sensorimotor | many | v1/v1.1/v1.2 FATAL; v1.3 built-rig FATAL; v1.4 `ready_to_fire`; v1.5–v1.6 launch-control amendments; **never fired** (`STATE.md:256-271,282-284`; `docs/SEMANTIC_EAR_MOUTH_V1_6_SAFE_SURFACE_AMENDMENT.md:3-8`) | process/infrastructure |
| 07-18 | LM-HELLO v1 | frozen 2-layer transformer teacher → lattice | two-settle EP + soft Zeeman ear + linear mouth | compositional binding | frozen-K, shuffle, BPTT, critic | FAIL-NO-COMPETENCE; referee: vehicle degenerate (53% majority class) (`STATE.md:285-307`) | degenerate task |
| 07-18 | LM-HELLO v2 | same, balanced task | EP (static), eligibility EP held | order task | — | **VOID-INFEASIBLE**; all EP arms collapse to one class; BPTT caps 0.39–0.44 (`STATE.md:308-326`) | "near-memoryless carried Kuramoto settle cannot bind even short-range order"; bottleneck = substrate |
| 07-18/19 | LM-HELLO v3 (+precheck A) | + flux readout + winding rings | EP | — | random drift | V3-COLLAPSE → referee: readout-side stale standardization; after fix, EP K-learning ties frozen-K (EXISTENCE-STILL-CLOSED) (`STATE.md:327-383`) | reservoir already saturates task; saturating delta-rule mouth |
| 07-19 | LM-HELLO v4 taskgate 1/2 | same | frozen probes | mod-C k-ary binding | — | all `GATE-FAIL-INFEASIBLE` (`STATE.md:384-438`) | — |
| 07-19 | LM-HELLO v4 (N2 reads N1) | N2 = content-addressed fast-K Kuramoto | BPTT feasibility gate | BIND3 | — | all six `N2GATE-FAIL-INFEASIBLE` (`STATE.md:439-470`) | combination step unlearnable under random-projection wire |
| 07-20 | **LM-HELLO v4 ring-gate** | ring-phase code ψ = 2πw·v/C into N2 | certified two-settle EP | mod-C sum | frozen-N2, shuffle, BPTT | Phase 1 **RING-GATE-PASS** (BPTT 0.907, first feasibility PASS of the arc); Phase 2 **V4-GRADCHECK-FAIL** at n_settle=60, then (n_settle=400, gradcheck 0.961/0.985) **V4-RING-LEARNER-FAIL**: EP 0.200 ≈ frozen 0.215 ≈ chance (`STATE.md:471-502`) | "the broken leg MOVES to the certified LEARNER reaching the feasible solution" — EP with a faithful gradient is inert where BPTT reaches 0.907 |
| 07-17 | N2 dyn-K multistability | single-ring Kuramoto | content-gated / naive Hebbian adaptive K | basin count ≥ 4 | static | "NOT SUPPORTED"; naive Hebbian "strictly worse … full homogenization" (`docs/DYNK_MULTISTABILITY_2026-07-17.md:48`; `STATE.md:511-515`) | Hebbian synchronization runaway |

### Era D — formalization and Nursery (Aug 2026)

| Date | ID | Substrate | Rule | Outcome | Reason |
|---|---|---|---|---|---|
| 08-10 | Rooting frontier / Nursery Growth Gate intake | — | — | design queue; gate `queued_for_human_scoping` (`F/program/living_mind/intake.json:100` and LMINTAKE-0001 †) | — |
| 08-13→23 | **Stuart–Landau CLR seam** LMFORMAL-0020/21/22 | SL complex oscillators (Lean) | CLR (not executed) | "NOT A RESULT" prereg (`F/experiments/lm_core/formalization/STUART_LANDAU_CLR_SEAM_PREREG_V1.md:3`); three lanes later COMPLETE (RCPT decisions †) | proves flow = −∇V_SL + rotation residual (ω, shear c) + directed residual K⁻ (:51-63): SL is gradient only if K symmetric and ω=c=0; explicitly does not claim CLR is the gradient of V_SL (:108-109 †) |
| 08-20 | Sequential critical physical learning intake | — | — | 17 creditless questions; "Sequential direction need not live in asymmetric weights" (two-slot reciprocal carrier) (`F/docs/intake/SEQUENTIAL_CRITICAL_PHYSICAL_LEARNING_2026-08-20/README.md:11-15`) | — |
| 08-24/25 | **nursery_ep_associative_commit_v1** | 32 Langevin phase oscillators, sin-clamps | centered EP, per-address local 32×32 reciprocal matrix | **`SUPPORTED-TRANSACTIONAL-ASSOCIATIVE-COMMIT`** (fidelity 1.0) (RCPT `lmw2-e715dea9…` †) | retention came from *separate per-address matrices*; shared-matrix control degraded (†) |
| 08-25 | nursery_plm_contrast_convergence_v1 | 32-osc reciprocal carrier | EP contrast | `MULTIROLE_SAMPLING_VARIANCE` † | — |
| 08-25 | **nursery_plm_write_readout_bridge_v1** | deep sparse carrier | EP-derived positive update | **`WRITE_ESTIMATOR_SETTLING_BOTTLENECK`**: 856- vs 1712-step contrast estimates agree only cos 0.145 / 0.408 < 0.80 (RCPT `lmw2-77dfedf7…/…DIAGNOSTIC_COMPLETE_DECISION_2026-08-25.md:11-17` †✓) | "The write estimate therefore has not settled" |
| 08-25 | nursery_npd_capacity_surface_v1 | 32-osc, 4 nesting geometries | EP nudge contrast | `calibration_negative` — "nearly every arm failed at the first write" † | — |
| 08-26 | nursery_multiwell_append_recall v1/v2 | 14-node Z7 carrier | none (supplied wells) | v1 run exit 2; v2 `MULTIWELL_OVERWRITE_CONTROL_FAILED` (cue fidelity 0.0) † | cue entry/selection |
| 08-26→27 | cue-association frontier v1 → v1.1 | multiwell carrier, learned cue path | running-mean complex correlation (Hebbian) | v1 publication failure; v1.1 `CUE_ASSOCIATION_WRONG_CUE_SPECIFICITY_FAILED` † | — |
| **08-27** | **cue-association v1.2 → v1.4 (09-05)** | same | **complex NLMS (supervised delta rule)** | v1.2 `CUE_ASSOCIATION_ORACLE_NO_ENTRY`; v1.4 `SUPPORTED_LEARNED_CUE_ASSOCIATION_THROUGH_P5` but "no target-accuracy advantage over learned-no-cue: both arms are 160/160" † | **Pivot 1:** "this is not an EP-learning experiment" (`F/experiments/lm_core/nursery_cue_association_frontier_v1_4/AMENDMENT.md:35-36`) |
| 09-04/05 | IL-01 | Phase51 square-chain process | CLR-curriculum liveness (Lean) | COMPLETE (prescribed-curriculum finite-prefix liveness only) (`F/docs/intake/SUBSTRATE_HYBRID_LEARNING_2026-09-06/README.md:14-19`) | "does not establish arbitrary useful learning" |

### Era E — integer surrogate + frozen transformer, then digital learner (Sep 6 – Sep 22)

| Date | ID | Substrate | Rule | Outcome | Reason |
|---|---|---|---|---|---|
| 09-06 | SH roadmap | "a small frozen transformer coupled to a persistent, locally adaptive oscillator learner" | — | plan (`…/SUBSTRATE_HYBRID_LEARNING_2026-09-06/README.md:10-12,32-41`) | **Pivot 2** to hybrid-first |
| 09-08 | **SH-01** (Lean) | 2 cells × 3 oscillators, phases ∈ {0,π}, integer K, degree-12 integer sampler | finite two-phase heat-bath EP | one update decreases expected error by ≥1/2048 with prob ≥31/32 (`F/docs/EP_RUNTIME_BRIDGE_SH01_2026-09-08/RESULT.md:15-37`) | effectively a 2-cell Ising/heat-bath learner (`F/docs/intake/SH01_LOCAL_LEARNER_2026-09-07/LEARNER.md:9-41,63-90`) |
| 09-08 | SH-02, SH-03/04 (Lean) | same | same + reward gate | successor acquisition prob ≥15/16; trajectory lower bound (1025/2048)^H ≈ 0.394% at H=8 (`…SH02…/RESULT.md:24-37`; `…SH04_COMPLETION…/RESULT.md:11-19`) | "does not turn the added discrete servo into autonomous Kuramoto dynamics" |
| 09-09 | **SH-05 continual memory** (Lean) | same + 6 memory oscillators | same | joint success prob ≥ 87/256; learned relations error ≤ 1/2 − 1/2048 (`…SH05_CONTINUAL_MEMORY_2026-09-09/RESULT.md:25-38`) | "87/256 is not prediction accuracy or high-reliability learning" |
| 09-13 | **SH-06** | SH05 integer learner + frozen SmolLM2-135M relay | same | COMPLETE but treatment 48.7% < context-only 50% < lookup/recurrent 100%; zero transformer advantage (RCPT `lmw2-1b9640b5…/SH06_FINITE_RESULT_DECISION_2026-09-13.md:3` †✓) | transformer a fixed relay |
| 09-13/14 | RR-01, RR-02 (6 variants) | SH06 sampler + Qwen3-4B | same | RR-01 engineering COMPLETE; formal passes BLOCKED ×4 (RSS ceiling, exit 134…) then conditional COMPLETE; RR-02 composition/native-chat BLOCKED; hybrid v2 COMPLETE "narrowly… every [advantage] contrast is zero" † | infrastructure + LM interface |
| 09-14→20 | RR-03 A, B1–B12 | SH06 sampled bank | sampled EP / privileged constructions | bank 6/28 (B4), 14/36 vs KV 36/36 (B5); guarded write 4/56 (B7); B12 "selected original joint admission set is empty" † | acquisition-with-retention unsolved; B14 later admits "SH06 runtime.endpoint_at evolves a lazy Boolean chain" (`SH/rr03_b14_finite_precision_bridge_v1/CONTRACT.md:14-17`) |
| **09-20** | **B13 projected learner** | exact rationals | Gram-Schmidt protected delta w′ = w + (t − ⟨c,w⟩)v | projected 1400/1824 vs KV 1824/1824 † | **Pivot 3:** "It is an algorithmic reference, NOT unchanged SH06, EP, oscillator dynamics, physical realization…" (`SH/rr03_b13_projected_learner_v1/CONTRACT.md:18-24`) |
| 09-21 | B14 finite-precision bridge | fixed-point 2^24 | same | accepted † | "It is NOT an oscillator model" (`…b14…/CONTRACT.md:15`) |
| 09-21/22 | **B15 oscillator readout** | unchanged Rust `KuramotoSolver::step` (f32 EM) | **none** — reads B14's digital checkpoints | evolved 912/912 vs frozen/severed 0 † | "phase-mediated retrieval of digitally learned associations … does not establish oscillator-native plasticity" (`SH/rr03_b15_oscillator_readout_v1/RESULTS.md:49-52`) |
| 09-22 | **B16 phase feedback** | Kuramoto phase path in the loop of a digital update | digital protected update with phase feedback | saved numbers phase 1400/1400 vs 379/1400; **"blocked, qualification denied"** (RCPT `lmw2-a7252ca2…/TOY_DECISION.md:1-7` †✓) | Python cleanup TypeError at `experiment.py:205` (shadowed variable); summary says `oscillator_native_learning:false` † |

### 2.1 Pivot points (when and why the learning left the oscillators)

1. **Dec 2025 → Jul 2026: from "coherence ascent is learning" to EP.** Reason: coherence ascent is the free half of
   EP with no task information (exp17 null, `EP_KURAMOTO:262-271`). Dec-18's fix was zeroth-order, not a gradient.
2. **Jul 3: learning scoped to L1 only; L0 transformer frozen** (Gap 1(b), `EP_GAP_LEDGER:30-34`) because EP needs
   symmetric energy and L0 is causal/directed. This is the first "digital front-end + oscillator learner" split.
3. **Jul 4–10: temporal credit and steering declared outside the energy.** Carry deficit (Branch 4), chaotic ω
   sector, directed-K cancellation → "the steering … can NEVER get a kernel certificate … only a benchmark, like
   e-prop" (`HANDOFF_JUDGMENT:734-738`). The program bifurcated into a provable half (energy/EP) and an empirical
   half (steering) — learning over time became a separate organ (N2), not the body.
4. **Jul 18–20: the certified EP learner is inert where BPTT succeeds** (ring-gate, `STATE.md:488-499`), after
   three vehicles died of infeasibility.
5. **Aug 25–27: EP writes on Nursery carriers don't settle** (`WRITE_ESTIMATOR_SETTLING_BOTTLENECK`) → learned cue
   path switched to **complex NLMS**, "not an EP-learning experiment" (pivot to a digital supervised rule acting on
   oscillator carriers).
6. **Sep 6–19: hybrid-first with an integer surrogate** of two-phase Kuramoto EP (not continuous phase dynamics);
   loses to lookup/KV.
7. **Sep 20–22: digital learner + oscillator readout/feedback.** B13 (digital), B14 (fixed-point), B15 (Kuramoto as
   reader), B16 (Kuramoto as feedback, blocked).

---

## 3. Root causes (classified)

### 3.1 Physics / mathematics obstacles (real, would recur in any substrate of this class)

| # | Obstacle | Evidence | Status in literature |
|---|---|---|---|
| M1 | **Free-phase-only plasticity carries no task bits.** Hebbian/CLR coherence ascent increases negentropy that is not predictive. | `EP_KURAMOTO:262-271`; exp17 | Standard (contrastive learning needs a contrast). |
| M2 | **Equilibrium EP gives spatial, not temporal, credit.** Recurrent carry = cross-window credit outside the theorem; the surviving carry memory is a discrete basin flip (π₀), smooth gradient ‖Φ‖≈1e−5. | `EP_VEHICLE_VERDICT:58-93`; `EP_GAP_LEDGER:157-171` | Open; Lagrangian/trajectory EP (Massar 2025), RHEL (Pourcel–Ernoult 2025) are the candidate answers; not tried here. |
| M3 | **Non-gradient sectors (ω heterogeneity, SL shear c, directed K) break EP's premise.** Directed part cancels from −∇H; ω tilt is unbounded below and multivalued on the torus (no Gibbs measure). | `Zeeman.lean:4-10`; `OVERLAY_LEARNING_LAW:7`; SL seam :51-63 | *Partially dissolved by 2026 literature:* in the phase-locked regime the ω-tilt is a legitimate local energy and zero-T EP gives the ω-gradient directly (Ahmadi 2026); non-reciprocal EP exists (Scurria et al. 2026). The program's objection is to the **finite-T Gibbs** form, not to zero-T local EP. But: TRS-breaking dynamics cannot do *scalable* gradient descent (Stern et al. 2026). |
| M4 | **Multistability / branch hopping** — C*(W) only piecewise smooth; landscape property, not an EP defect. | `EP_KURAMOTO:205-210,396-399` | Wang et al. 2024 average over attractors; Ahmadi reports ~50% non-convergence fixed by spectral seeding. |
| M5 | **Chaos on random frustrated coupling when ω restored.** | `OMEGA_VEHICLE_TEST:19-44` | Tested only on dense random spin-glass W, never on learned/locked K (`OVERLAY_LEARNING_LAW:19`). Rageau–Grollier 2025 train with 5–10% ω spread without chaos. |
| M6 | **Memory vs wire tradeoff** — collective coupling erases private addresses; binding × separation ≈ const. | `HANDOFF_JUDGMENT:93-98,595-597` | Consistent with Nishikawa–Lai–Hoppensteadt 2004 (Kuramoto Hebbian capacity ~0 without 2nd harmonic). |
| M7 | **Interference / stability–plasticity** — shared-matrix storage degrades; retention came only from per-address separate matrices; B12 joint admission set empty. | Nursery commit †; B12 † | Generic continual-learning problem; no oscillator-specific study exists (lit reader). |
| M8 | **Learning rule runs away from the chosen operating point** — bulk CLR provably repels K_BKT = 2/π while doctrine says operate there. | `HANDOFF_JUDGMENT:547-557` | Program-specific tension. |

### 3.2 Numerical / engineering obstacles (substrate-simulation costs; many would vanish on hardware)

| # | Obstacle | Evidence |
|---|---|---|
| E1 | **Settle depth / critical slowing**: N* ∝ 1/μ_min explodes near the marginal phase (1899–2776 steps; 4.9 h verdict); Fiedler deflation bought 2.42×. | `FAST_SETTLE_PREREG:3-6,181-185` |
| E2 | **Finite-nudge bias vs noise**: one-sided nudge destroyed at truncated settle (cos 0.006); β=0.1 branch-hops, β=0.003 needed; O(β²) floor. | `EP_GAP_LEDGER:94-101`; `EP_VEHICLE_VERDICT:42-44,70-72` |
| E3 | **Write estimator not converged** (856 vs 1712 steps cos 0.145/0.408). | Nursery bridge decision †✓ |
| E4 | **Temperature window**: EP learns to T=0.1, fails T=0.3; only cold A9′ phases EP-viable. | `SIGMA_DOT_INSTRUMENT:42-47`; `BAND_INTERSECTION:9` |
| E5 | **Input channel defects**: hard Dirichlet clamp zeroes the ear gradient; golden-ratio hash drive = chance; deployed mouth read noise. | `HANDOFF_JUDGMENT:715-723` |
| E6 | **Readout defects**: stale standardization vs moving K; saturating unregularized delta-rule mouth. | `STATE.md:353-383` |
| E7 | **Runtime not conformant to theorems**: `ep_grounded_lambda2` computes the wrong eigenvalue; N* is telemetry, not a control; f32 settle floor ~1e−6. | `STATE.md:30-34`; commit `902f837` |
| E8 | **Surrogate substitution**: SH06 "oscillator" was a lazy Boolean chain + supplied servo target. | `…b14…/CONTRACT.md:15-17` |

### 3.3 Process obstacles (self-inflicted; the largest share of the Aug–Sep stall)

| # | Obstacle | Evidence |
|---|---|---|
| P1 | **Infeasible vehicles** — the same grammar killed Rolling-EP and Ear/Mouth ("same vehicle, same wall, twice"); LM-HELLO v1 degenerate, v2/v4 infeasible. Feasibility gates are good, but tasks were not pre-screened. | `HANDOFF_JUDGMENT:750-756`; `STATE.md:285-470` |
| P2 | **Asymmetric controls ("who gets swept")** manufactured both a false positive and a false negative. | `HANDOFF_JUDGMENT:484-490`; `STATE.md:58-62` |
| P3 | **Same-value/wrong-object and aesthetic-frame traps** ("eight times"), incl. −46% PPL canonized from a confounded run. | `HANDOFF_JUDGMENT:514-543`; `LIVING_MIND_MASTER_HANDOFF.md:2451` †✓ |
| P4 | **Governance overhead outpacing experiments** — semantic ear-mouth v1→v1.6 never fired; RR01 formal passes BLOCKED on RSS/cache; B16 blocked on a Python cleanup crash after good numbers. | `STATE.md:256-271`; RR01 decisions †; B16 TOY_DECISION †✓ |
| P5 | **Scope drift to digital to get "a result"** — each pivot was locally rational (the oscillator learner lost), but the north star requires the learner *be* the substrate. | B13/B15 contracts |
| P6 | **"Run the closed loop continuously and watch it" never done** — flagged repeatedly as the thing to fight for. | `HANDOFF_JUDGMENT:775-781` |

**Net:** the decisive *scientific* walls are M2 (temporal credit), M3 (non-gradient sectors), M7 (interference) and
the ring-gate finding that a faithful EP gradient still did not reach the BPTT solution; E1–E3 are the price of
simulating a slow physical relaxation; P1/P4/P5 explain most of why August–September produced no oscillator-native
learning result at all.

---

## 4. Literature (verified; what it established, what remains open for this program)

| Ref (verified id) | Established | Open / what this program could uniquely claim |
|---|---|---|
| Scellier & Bengio 2017, *Front. Comput. Neurosci.* 11:24, doi:10.3389/fncom.2017.00024, arXiv:1602.05179 | EP: nudged-minus-free ∂E/∂θ → ∂L/∂θ for gradient systems | Needs symmetric energy, fixed points, two phases, stored free state |
| Laborieux et al. 2021, *Front. Neurosci.* 15:633674, doi:10.3389/fnins.2021.633674 | Symmetric ±β removes O(β) bias; scales EP to ConvNets | Program independently confirmed ±β is mandatory at truncated settle |
| Laborieux & Zenke 2022, NeurIPS, arXiv:2209.00530 (Holomorphic EP) | Exact gradient = 1st Fourier coefficient of response to an *oscillating* complex nudge; continuous time, no separate phases | Physical oscillators aren't holomorphic; but an "oscillating teacher inside an oscillator network" is the natural single-phase template here |
| Scellier, Ernoult, Kendall, Kumar 2023, NeurIPS, arXiv:2312.15103 | Centered EP best among 7 contrastive algorithms | Digital only |
| **Wang, Wanjura, Marquardt 2024**, *Neuromorph. Comput. Eng.* 4(3), doi:10.1088/2634-4386/ad752b, arXiv:2402.08579 | EP on XY/Kuramoto energy with bias fields h·cos(φ−ψ) (≡ program's Zeeman ear); XOR, MNIST 94.1% | Deliberately omit ω; multistability averaged away; no continual learning. Program's `FiniteTempEP` (finite-T, kernel-certified) and CLR↔EP unification go beyond it formally |
| Rageau & Grollier 2025, *Neuromorph. Comput. Eng.* 5(3) 034008, doi:10.1088/2634-4386/adebaa, arXiv:2504.11884 | Kuramoto EP ~98% MNIST, robust to 5–10% ω spread; EP drives couplings into the synchronizing range | Offline two-phase; no continual/online |
| **Ahmadi 2026**, arXiv:2604.10272 (single author, preprint; re-fetched) | "The physical phase displacement under weak output nudging is the gradient of the loss with respect to natural frequencies"; frequency learning > coupling learning on sparse nets | Tiny nets, not peer-reviewed. Directly contradicts the program's blanket "ω-drive is not EP-clean" *at zero temperature in the locked regime*; open: finite-T/phase-slip (NESS) version — which is exactly where thermodynamics enters |
| **Litman 2025/26**, arXiv:2511.22024 ("Equilibrium Propagation Without Limits" → v2 "Finite-Nudge Equilibrium Propagation in Thermal Ensembles", re-fetched) | For Gibbs ensembles, ∇ of the Helmholtz free-energy difference F_β − F_0 equals the expected-∂E contrast *exactly for any finite β* | Exactness is for the free-energy-difference objective, equal to ∇L only as β→0 (literature reader's correction). This is the program's `FiniteTempEP` identity integrated over β — the program has the β→0 derivative form in Lean; the finite-β integral form is a natural next node. A "quantum and thermal cases" Litman title is **UNVERIFIED** |
| Laydevant, Marković, Grollier 2024, *Nat. Commun.* 15:3671, doi:10.1038/s41467-024-46879-4 | EP trained on a D-Wave Ising annealer | Binary spins; batched two-phase, external update |
| **Scurria, Vanden Abeele, Mognetti, Massar 2026**, arXiv:2602.03670 (re-fetched) | Exact EP gradients for non-conservative dynamics by adding a term ∝ non-reciprocal interaction in the learning phase | Closes (in principle) the program's "directed/SL shear is outside EP" wall; untested on oscillators |
| Massar 2025, arXiv:2505.07363; Pourcel, Basu, Ernoult, Gilra 2025, arXiv:2506.06248; Pourcel & Ernoult 2025 (RHEL), arXiv:2506.05259 | EP over whole trajectories / periodic boundary conditions (limit cycles); Hamiltonian-echo as forward-only special case; RHEL matches BPTT on long sequences | The program's temporal-credit wall (M2) and "learning is equilibrium; computing is flow" are exactly what these address; untried here |
| **Stern, Frim, Candás, Liu, Balasubramanian 2026**, arXiv:2603.26969 (re-fetched) | "If physical dynamics break time reversal symmetry, gradient descent on a cost … cannot be achieved with a scalable process"; propose PAR learning | A hard boundary for any ω≠0 / NESS learner: expect approximate, not exact, gradients — the program's "benchmark not certificate" instinct for steering is consistent |
| López-Pastor & Marquardt 2023, *PRX* 13:031020, doi:10.1103/PhysRevX.13.031020 | Self-learning via Hamiltonian echo backprop | Needs time reversal, no dissipation — conflicts with overdamped Kuramoto |
| Stern, Hexner, Rocks, Liu 2021, *PRX* 11:021045; Dillavou et al. 2022, *PR Applied* 18:014040; Stern & Murugan 2023, *Annu. Rev. CMP* 14:417; Momeni et al. 2025, *Nature* 645:53 | Coupled learning; physical twin-network real-time learning; reviews | Linear/near-linear networks; oscillatory substrates largely unexplored |
| Scellier, Mishra, Bengio, Ollivier 2022, arXiv:2205.15021 (Aeqprop) | Agnostic physics-driven SGD via homeostatic parameter control + nudging | No experiment; conceptually matches an A9′-style homeostat doing learning |
| Seliger, Young, Tsimring 2002, *PRE* 65:041906; Aoki & Aoyagi 2009, *PRL* 102:034101; Berner et al. 2023, *Phys. Rep.* 1031:1 | Adaptive/Hebbian Kuramoto: imprinting clusters; co-evolution phase diagrams; review | No error signal; no sequential-write capacity/forgetting analysis — exactly the program's CLR regime and its "homogenization" failure |
| Hoppensteadt & Izhikevich 1999, *PRL* 82:2983; Nishikawa, Lai, Hoppensteadt 2004, *PRL* 92:108101 | Oscillatory associative memory; Kuramoto Hebbian capacity ~0 for error-free retrieval unless 2nd-harmonic coupling added | Suggests adding cos 2Δθ terms to the energy before blaming the substrate for capacity (M6/M7) |
| Romera et al. 2018, *Nature* 563:230; Csaba & Porod 2020, *APR* 7:011302; Maher et al. 2024, *Nat. Commun.* 15:3334 (VO2); Moy et al. 2022, *Nat. Electron.* 5:310 (ring-osc Ising); Todri-Sanial et al. 2022, *IEEE TNNLS* 33:1996; Abernot et al. 2023, *Front. Neurosci.* 17 | Hardware: spin-torque vowel recognition by tuning frequencies (external loop); VO2 and ring-oscillator Ising solvers; FPGA on-chip Hebbian/Storkey | No chip does gradient learning inside the oscillator dynamics |
| **Goldt & Seifert 2017**, *PRL* 118:010601 | Information learned ≤ total entropy production; learning efficiency ≤ 1 | **Never computed for an EP or Kuramoto learner** (lit reader) — the program already owns a validated σ̇ instrument |
| **Still, Sivak, Bell, Crooks 2012**, *PRL* 109:120604 | Dissipation bounded by non-predictive information retained | Gives the thermodynamic meaning of "negentropy that is not intelligence" (M1) and of forgetting |
| Boyd, Mandal, Crutchfield 2017, *J. Stat. Phys.* 167:1555; Boyd, Crutchfield, Gu arXiv:2006.15416; Wolpert 2019, *J. Phys. A* 52:193001; England 2015, *Nat. Nanotech.* 10:919 | Requisite variety; max-work agent = max-likelihood model; mismatch cost (distribution shift ⇒ extra dissipation); dissipative adaptation (perspective) | Wolpert's mismatch cost is a direct thermodynamic handle on *continual* learning under task shift |
| Friston 2010, *Nat. Rev. Neurosci.* 11:127; Schrödinger 1944 *What Is Life?* (book); Brillouin 1953, *J. Appl. Phys.* 24:1152 | Variational free energy (bound on surprisal, not thermodynamic); "feeds on negative entropy"; negentropy principle ΔI ≤ ΔS | Keep Helmholtz F (Litman, `FiniteNonequilibriumFreeEnergy.lean`), variational F (Friston) and Schrödinger/Brillouin negentropy distinct |
| Continual learning in physical learners: Chatterjee, Guzman, Liu arXiv:2512.03799; Ibrahim arXiv:2605.01383 (PRE match likely, unconfirmed); Kubo, Delanois, Bazhenov arXiv:2508.14081 | Forgetting in resistor networks; sleep-like rehearsal for EP RNNs (software) | **No continual-learning study in oscillator/Kuramoto networks exists** (lit reader's search) |

---

## 5. The sharpest not-yet-established claim

### 5.1 In the program's vocabulary

> **A living Kuramoto body earns *predictive* coherence capital only by exporting entropy, and it can keep doing
> so across a growing curriculum without a digital learner.** Concretely: one always-on, noisy (T>0), soft-Zeeman-
> clamped oscillator body whose couplings K *and* natural frequencies ω learn by the certified two-settle EP contrast
> (±β, cold A9′ phase, coherence-gated) acquires task A, then B, then revises A′ — passing the first four rungs of
> the Nursery Growth Gate — and the σ̇ instrument shows that (i) the task-predictive information stored in K,ω never
> exceeds the exported entropy (Goldt–Seifert bound, the PHY-NEGENTROPY-ACCOUNTING ledger), (ii) a matched
> random-drift / shuffled-nudge arm that dissipates the *same heat* stores coherence capital but no predictive
> information (the exp17 lesson, now thermodynamic), and (iii) retaining A while learning B costs strictly less
> dissipation than relearning A (retained negentropy is paid once).

### 5.2 In standard vocabulary

> **Claim (testable):** For an overdamped, noisy, phase-locked Kuramoto network trained online by centered
> equilibrium propagation on couplings and natural frequencies (Wang et al. 2024; Ahmadi 2026), the held-out
> predictive information acquired, ΔI_pred (bits about the task label/next state), satisfies
> ΔI_pred ≤ ΔS_tot = Q/T + ΔS_sys (Goldt & Seifert 2017), with a measured learning efficiency
> η_info = ΔI_pred / ΔS_tot that is (a) bounded away from zero, (b) significantly larger than a heat-matched
> random-update control whose weight-space negentropy D_KL(p_K‖p_eq) rises equally, and (c) preserved across
> sequential tasks: the marginal dissipation for task B does not include re-acquiring task A (no catastrophic
> forgetting, quantified as Wolpert's mismatch cost / Still et al.'s non-predictive-information dissipation).

**Why this is sharp and unowned.** (1) The literature reader found **no** entropy-production or learning-efficiency
measurement for any EP or Kuramoto learner, and **no** continual-learning study in oscillator networks. (2) The
program already owns the pieces no one else has together: a kernel finite-T EP identity (`EP_GAP_LEDGER:47`), a
kernel definition of negentropy as D_KL from Gibbs and the passive no-free-capital theorem
(`FiniteNonequilibriumFreeEnergy.lean:63-82`; `FiniteNoisyOscillatorThermodynamics.lean:208-230`), a validated
trajectory σ̇ instrument with Jarzynski/first-law closure and an existing heat–loss efficiency series
(`SIGMA_DOT_INSTRUMENT_2026-07-03.md:21-47,214-235`), and a paper-level speed limit η_S ≤ √(X_S/Q_S)
(`ADIABATIC_SPEEDLIMIT_2026-07-04.md:370-380`). (3) It converts the thesis "intelligence as negative entropy" from
metaphor into a two-sided falsifiable inequality: it fails if predictive information is not tracked by dissipation,
or if the heat-matched control stores the same predictive information (then negentropy ≠ intelligence here), or if
sequential learning re-pays the old task (forgetting).

### 5.3 Design lessons so a new experiment does not repeat old failures

1. **Pre-screen task feasibility with BPTT-through-settle and a reservoir oracle first** (both must leave room;
   Rolling-EP / Ear-Mouth / LM-HELLO died here).
2. **Use a soft Zeeman clamp, never a hard Dirichlet clamp**; never a hash input map.
3. **Operate in the phase-locked regime of *learned/structured* K**, not dense random spin-glass W (ω-vehicle chaos);
   if ω is learned, pin one oscillator (gauge) and seed spectrally (Ahmadi).
4. **Symmetric ±β, certified settle depth (or Fiedler-deflated), cold phase only**; measure write-estimator convergence
   (the Nursery bottleneck) as a gate, not after the fact.
5. **Add second-harmonic (cos 2Δθ) couplings or per-address separation before blaming capacity** (Nishikawa–Lai).
6. **Keep temporal credit out of the first test** (single-window tasks where EP ≈ BPTT, per the carry ablation); add
   trajectory/Lagrangian EP or RHEL only as a separate rung.
7. **Symmetric selection budgets and a heat-matched null** (the "who gets swept" scar).
8. **Report information in bits and heat in k_BT**, not −ΔL/Q, so Goldt–Seifert/Brillouin bounds are checkable.
9. **Budget governance so it cannot outlast the experiment** (semantic ear-mouth never fired; B16 died in cleanup).
10. **Do not let a digital learner substitute for the substrate** — keep a digital (B13/B14) arm only as the matched
    baseline, which is exactly what SH/RR lacked in the oscillator arm.

---

*All anchors are read-only; no repository was modified and no experiment was run.*
