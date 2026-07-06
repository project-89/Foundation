# THE WINDING READOUT — design + pre-registration of the §12.8 build (the chronic killer), on the
# edge-memory-v2 critical lattice + the routing task streams (2026-07-05)

**This is the readout build that was proposed 2026-06-01 and never built** — `§12.8 sub-direction 1`,
"a mouth that reads L1's PLM/cluster/winding structure … as expressive as the substrate's computation"
(`lattice_engine/docs/LIVING_MIND_MASTER_HANDOFF.md:2192-2195`). This document ends that: it DESIGNS the
richer readout from the theory of what the substrate actually stores, and PRE-REGISTERS the both-way
falsifier that decides whether the deployed flat readout was the chronic killer of task contribution.

**STATUS:** THEORY (§0–§3, labeled per claim) + FROZEN PRE-REGISTRATION (§4–§7, never edited above the
freeze line after the registering commit) + ENGINE-PORT SPEC (§8). **NO VERDICT RUN in this document.**
A machinery + information-content SMOKE (§10, below the freeze line) was run to prove the feature ladder
executes end-to-end on the real substrate; it is NOT interpreted as a result. The verdict grid is GATED
(twice): on this file being git-committed BEFORE launch
(`experiments/ep_kuramoto/winding_readout_proto.py:prereg_committed()` refuses `--run` until then) AND on
the anti-confound gate (§5.3) passing at run start.

**This is a Python design + spec build. No `.lake`. No Rust edits. No git commits.** (Engine-side
citations in §2/§8 are read-only recon; the Rust port is SPEC, not performed here.)

**Label discipline (house style; never round up; a null is a result):** `PROVEN` (kernel- or
paper-level, annotated which) · `MEASURED` (read from a certified rig, scale stated) · `DERIVED` (from
elementary math) · `DESIGN` (a frozen design choice) · `SPEC` (engine port, not built here) ·
`ASPIRATIONAL` (named future, not claimed). **SAME-VALUE-WRONG-OBJECT discipline** (the named
program-level failure mode, `EDGE_ADJUDICATION_SPLIT_2026-07-05.md`): every imported number is named for
WHICH OBJECT it is.

---

## 0. What this document establishes, and the §12.8 lineage it closes

1. **[MEASURED — the indictment, read from the engine]** The deployed readout is a 2-layer MLP whose
   INPUT is `last_phase_delta` = a **single `|Δθ|` per node** — a magnitude-only, phase-blind, per-node
   scalar (`lattice_engine/src/phase_momentum.rs:2-10`; `living_mind.rs:72` "single `|Δθ|` per node").
   The MLP is `hidden = relu(phase_delta @ W_in); bias = hidden @ W_out`
   (`phase_momentum.rs:7-9`), **Xavier-initialized and frozen** in v1 (`phase_momentum.rs:40` "Frozen
   random init … *no* online learning"). A thin, blind readout of a substrate whose computation lives —
   per the theory — in its PLM-torus winding / holonomy / multi-cluster structure
   (`LIVING_MIND_MASTER_HANDOFF.md:2186-2190`).

2. **[DESIGN]** The **FEATURE LADDER** (§2): four feature tiers, EACH justified by an in-tree result —
   (i) per-band phase-field cos/sin = the QLRO slow modes T-MEM localizes the memory to
   (`TMEM_CAPACITY_2026-07-05.md`); (ii) the PLM fingerprint (LM-05 1.000 self-retrieval,
   `flash.rs:66`); (iii) cluster/winding features = per-plaquette winding numbers + loop circulations +
   the two toroidal (homology) winding numbers (`topology.rs:29,340,372`); (iv) Fiedler-coordinate
   projections = the soft modes (`spectral.rs:47`).

3. **[DESIGN]** The **READOUT ARCHITECTURE**, tiered by locality (§3): linear/ridge on the features
   (RC-style, matches the T-MEM local-readout theorem) → EP-trained readout (the native rule, with the
   week's hard EP rules attached) → small attention over PLM tokens (the scaling option).

4. **[FROZEN PREREG]** The both-way verdict (§5): on the `EDGE_MEMORY_V2` critical lattice + the routing
   task streams, the winding/phase-field feature readout vs the `last_phase_delta`-MLP baseline vs
   ridge-on-raw-θ. **READOUT-WAS-THE-KILLER** (feature readout beats the MLP baseline decisively ⇒ §12.8
   sub-direction 1 confirmed, the historical F1 plateau explained) / **FEATURES-DONT-HELP** (the flat
   summary was enough ⇒ the killer is elsewhere, an honest negative that redirects to the
   routing/computation gap) / **PARTIAL** — plus the anti-confound tokens **SUBSTRATE-NOT-READOUT** and
   **MEMORY-NOT-ROUTING** (§5.3–§5.4).

### 0.1 SAME-VALUE-WRONG-OBJECT LEDGER (name which object every imported number is — up front)

| number | value | WHICH OBJECT it is | role here |
|---|---|---|---|
| `K_CRIT` | 0.90 | the substrate's **finite-size QLRO marginal edge** on the L_INT torus (`routing_check.py:70`), NOT the thermodynamic β_edge | the fixed operating point (the readout is what varies) |
| `β_edge = 2/π` | 0.63662 | the **Nelson–Kosterlitz RENORMALIZED universal jump** = the L→∞ QLRO edge in (K,D) (`EDGE_MEMORY_V2_PREREG_2026-07-05.md §0.1`), a K/D ratio | why "critical" is the right phase to read (memory lives here) — NOT the finite-L operating K |
| `τ_PLM = R₀(K_BKT)` | 0.30320246 | the **thermal gain** `I₁(2/π)/I₀(2/π)` (`spectral.rs:38`; `LT03_DECALIBRATION`) | the coherence-gate / PLM threshold in the engine port (§8), NOT used in the Python feature math |
| `chance = 1/N_VAL` | 0.125 | the **bijective-value floor** of the routing task (`routing_check.py:57`) | the accuracy null every token is scored against |
| `cos(ĝ_EP,ĝ_impl) = 1.0` | exact | the **spatial-credit** fidelity of FiniteTempEP at the settled state (`EP_VEHICLE_VERDICT_2026-07-04.md:53`) | licenses the EP-readout tier (§3.2); it is a SPATIAL-credit result, not a temporal one |

**Why the ratio-vs-K distinction matters here (the same-value guard):** the routing rig operates the
reservoir at a *fixed local K* (`K_CRIT=0.90`), chosen because its measured `r`/`τ_e` land at the
finite-size QLRO edge (`routing_check.py §10` smoke: `r_crit≈0.73` between disordered `0.24` and ordered
`0.94`). `2/π` is the *renormalized jump* the memory law attaches to (`EDGE_MEMORY_V2_VERDICT §0.1`), a
different object; this document never conflates them.

---

## 1. THE PROBLEM — why the deployed readout is the chronic killer (the localization, restated)

The §12.8 localization (`LIVING_MIND_MASTER_HANDOFF.md:2154-2190`) eliminated two explanations for the
substrate's chronically marginal task contribution (0.510 win rates, ~10% PPL effects):

- **not the substrate being inert** — it is alive, reaches CRITICAL, builds NPD-deep PLM hierarchy, and
  computes (`:2159-2161`, "Settled: the substrate thinks");
- **not its INPUT** — grounding L1 in L0's geometry is GENUINE_INERT at the output across both encodings
  (`:2162-2166`; §12.7).

The residual leading hypothesis (HYPOTHESIS, downgraded from CONFIRMED by the 2026-06-20 audit,
`:2171-2178`): **the bottleneck is the mechanism of influence — the readout channel that carries L1's
computation to behavior.** The structural suspicion (`:2186-2190`): the substrate's computation lives in
its PLM-torus winding / holonomy / multi-cluster structure, but the readout is a 2-layer MLP on
`last_phase_delta` — "a low-rank phase summary … A thin, blind readout of a rich substrate. No amount of
substrate richness reaches behavior through that wire."

**This is exactly the WORLD_I / T-MEM disease in its readout edition.** WORLD_I: the coupling manifold
holds structure the histogram *key* discards (`LIVING_MIND_MASTER_HANDOFF.md:2202-2214`). T-MEM: the
memory is in the phase field's slow power-law modes (`TMEM_CAPACITY_2026-07-05.md §0`,
`EDGE_MEMORY_V2_VERDICT_2026-07-05.md`: power-law memory in the QLRO critical phase, CONFIRMED). Same
disease: a rich substrate, a lossy summary read of it. The question this build answers: **is the loss
recoverable — does reading the substrate's actual stored structure recover signal the flat summary throws
away?**

The design principle (frozen): **hold the substrate constant, vary only the readout.** Every feature
family is extracted from the SAME query-settled state on the SAME critical reservoir with the SAME settle
budget; the ONLY thing that differs is which structure the readout reads. This isolates readout
expressiveness from every substrate/input confound the §12.8 arc already spent.

---

## 2. THE FEATURE LADDER — each tier justified by an in-tree result [DESIGN]

State (the settled query state, `routing_check.run_to_query`): `θ ∈ [−π,π)^{N}` over
`N = N_IN + N_INT + N_OUT`, with the internal block an `L_INT × L_INT` 2D-XY torus at `K_CRIT`
(row-major indexing, `edge_memory_v2.py:160-169`). "Free" sites = internal ∪ output. All features are
read from ONE settle; the readout-fairness invariant (§1) is that the state is shared.

### F0 — `last_phase_delta` magnitude [the DEPLOYED BASELINE INPUT, indicted]
A single `|Δθ|` per free node — the exact object the Mouth MLP receives
(`phase_momentum.rs:2-10`, `living_mind.rs:72`). Computed as the wrapped one-step phase velocity at the
settled state (`winding_readout_proto.py:feat_last_phase_delta`). **Magnitude-only ⇒ discards the phase
value, the sign/direction, and all spatial structure beyond a per-node scalar.** This is the floor the
richer tiers must beat to indict the wire.

### F1 — raw θ cos/sin [RIDGE-ON-RAW-θ, the fair "is the signal in the representation at all" probe]
`[cos θ, sin θ]` over free sites — identical to `routing_check.substrate_features` (`routing_check.py:291`),
the RC "is routing present in the representation" ceiling. F1 carries the full per-site phase but no
*structured* summary; it is the reference the structured tiers (F2–F5) are compared against, and it is
the **anti-confound witness** (§5.3): if even F1 sits at chance, the substrate does not carry the signal
and no readout can be the killer.

### F2 — per-band phase field, low-|k| modes [the QLRO SLOW MODES — T-MEM says the memory is HERE]
2D FFT of `e^{iθ}` over the internal torus; keep the low spatial frequencies `|k_x|,|k_y| ≤ KCUT`;
flatten real+imag. **Justification (MEASURED + PROVEN):** `T-MEM` locates the recoverable memory in the
medium's autocorrelation kernel `C(t)`, whose scale-free (power-law) structure at the QLRO edge is the
low-spatial-frequency phase pattern (`TMEM_CAPACITY_2026-07-05.md §0`, the `T^{1-α}` divergent-persistence
statement); `EDGE_MEMORY_V2_VERDICT` CONFIRMED this memory is present in the critical phase. The flat
`|Δθ|` summary integrates over exactly these modes — F2 reads them.

### F3 — the PLM fingerprint [LM-05, engine-side, EXISTS]
L2-normalized histogram of `cos(Δθ)` over free-site pairs — the LM-05 canonical fingerprint's
histogram block (`flash.rs:66,136` `compute_canonical_fingerprint[_histogram_only]`). **Justification
(MEASURED):** LM-05 self-retrieval = 1.000 vs shuffled 0.000
(`flash.rs:61-62`; `docs/canon/LM-05_per_head_l0_plm_fingerprint.md`) — the fingerprint provably
discriminates substrate states; the readout has never been given it.

### F4 — cluster / winding features [the cycle-space objects from the harmonic work]
Per-plaquette vortex **winding numbers** (`(1/2π)·Σ` wrapped bond phase differences CCW around each unit
plaquette ∈ {−1,0,+1}), summarized as a winding-charge histogram + total vorticity + net circulation, PLUS
the two non-contractible **toroidal (homology) winding numbers** (per-row / per-column phase holonomy) —
the "PLM-torus winding / holonomy" the §12.8 doc names (`LIVING_MIND_MASTER_HANDOFF.md:2186-2187`).
**Justification (engine machinery EXISTS):** the engine computes these cycle-space objects on its own
graph — `topology.rs:29` `skyrmion_charge` (π₃ winding), `topology.rs:340` `wilson_plaquette_mean`
(6-bond loop holonomy `Re tr(∏V_e)/3`), `topology.rs:372` `enumerate_hex_plaquettes`. The 2D-XY vortex
winding is the S¹ instance of the same construction; `spectral.rs` supplies the graph.

### F5 — Fiedler-coordinate projections [the soft modes ARE the informative ones at criticality]
Project `[cos θ, sin θ]` onto the `m = N_FIEDLER` lowest non-trivial eigenvectors of the internal
graph Laplacian. **Justification (engine machinery EXISTS + criticality theory):** `spectral.rs:16-18,47`
`compute_fiedler` returns `λ₂` and `fiedler_vec`; at criticality the soft (low-λ) modes carry the
slow, informative dynamics (LT-174 Fiedler sensitivity, `spectral.rs:7`). **HONEST NOTE (DERIVED):** on
the *homogeneous* torus the low-Laplacian eigenvectors ARE the low 2D Fourier modes, so **F5 ≈ F2 in the
Python rig** — F5 is carried as a distinct tier because on the engine's *irregular learned* L1 graph they
DIFFER (the Fiedler modes follow the learned coupling structure, the Fourier modes do not). The rig
measures F2; the engine port (§8) is where F5 earns its separate keep.

### F_all — the winding/phase-field readout [the build's actual object]
Concatenation F2 ⊕ F3 ⊕ F4 ⊕ F5. This is the "richer readout reading L1 PLM/cluster/winding/holonomy" of
§12.8 sub-direction 1, made concrete.

---

## 3. THE READOUT ARCHITECTURE — tiered by locality [DESIGN + SPEC]

### 3.1 Tier-1 — linear / ridge on the features [PRIMARY; RC-style; matches the T-MEM theorem]
Closed-form multiclass ridge (`routing_check.ridge_fit/ridge_predict`, `routing_check.py:297-307`) on each
feature family → `N_VAL` logits → argmax. **Why this is the right primary:** the T-MEM capacity theorem is
a statement about a **linear/local readout** on a fixed medium (`TMEM_CAPACITY_2026-07-05.md §0`: "the
medium holds the temporal structure … the readout stays local/linear"). A linear readout is the cleanest
probe of "is the signal LINEARLY present in this feature family" — the least-confounded form of "the
readout was discarding it." (Ridge is also the exact instrument `routing_check` already uses for its
"routing present in the representation" ceiling, so the comparison is apples-to-apples.)

### 3.2 Tier-2 — EP-trained readout [the NATIVE rule; with the week's hard EP rules attached]
The pre-registered native mechanism (`routing_check.ep_train_readout`, `routing_check.py:311`): at the
query step, free-settle, then the **symmetric ±β nudge** of the OUTPUT block toward the target code,
EP estimate `(dHdW_pairs(θ⁺) − dHdW_pairs(θ⁻))/2β`, unit-norm η step. **The week's certified physics that
MUST ship with this tier (the hard rules, cited):**

- **[PROVEN, paper-level; MEASURED cos=1.0]** FiniteTempEP gives EXACT spatial credit at the settled
  state — `cos(ĝ_EP, ĝ_implicit) = 1.0000000` on all seeds (`EP_VEHICLE_VERDICT_2026-07-04.md:53`). The
  readout weights are a spatial-credit problem, so EP is exact here (this tier is NOT gated on the
  temporal-carry deficit that FiniteTempEP does not address).
- **[MANDATORY, DERIVED]** the **symmetric (±β) nudge** — the one-sided estimate is `O(β)` biased, the
  symmetric is `O(β²)` (`EP_BOUNDS_2026-07-03.md:110,136`, Laborieux et al. 2021). The rig uses ±β
  (`routing_check.py:325-327`); a one-sided variant is forbidden.
- **[MANDATORY, SPEC for the engine]** measurement ONLY in **cold A9′ phases** — the A9′ NOISE phase
  (`D = 1.5`) maps OUTSIDE the EP-viability band (`BAND_INTERSECTION_2026-07-04.md:10`); EP measurement
  must be time-multiplexed into the cold (low-D) phase. (In the T=0 Python rig `D=0` throughout, so this
  is a no-op here and a hard requirement in the port.)
- **[MANDATORY, SPEC]** a **coherence gate** before each measurement — the O(E) E1 certificate
  (`experiments/ep_vehicle/coherence_gate.py:3-5`, discharging `E1_DISCHARGE_2026-07-04.md §7`, the
  `GroundedLaplacian.lean:377` PROVEN-KERNEL PD⇒gradient-flow theorem): EP's precondition (PD clamped
  Hessian) must be certified at the state where the contrast is taken.
- **[MANDATORY, SPEC]** a **certified settle depth** `N ≥ N*(μ,τ,β)` (`EP_BOUNDS_2026-07-03.md §1.3`) or
  the fast-certified settle (Fiedler-deflated + bounded-depth truncation, `THROUGHPUT_BENCH_2026-07-05.md:27,195`
  `N ∈ [240,756]`; `OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md §2`).

**What Tier-2 additionally buys (the whisper, testable here):** reporting Tier-1 (ridge) alongside Tier-2
(EP) separates the `EP_VEHICLE` branch-4 whisper — **ridge ≫ EP** ⇒ the substrate carries the signal but
EP under-extracts (a readout-learner gap, chain-the-readout-Jacobian per `EP_KURAMOTO_2026-07-02.md §4
item 6`); **ridge ≈ EP** ⇒ EP extracts what is there. **SCOPE (honest):** EP on the *structured* features
F2–F5 (not the raw readout pairs) needs the feature→output Jacobian (`EP_KURAMOTO §4 item 6`); the frozen
grid runs EP on the F1/readout-pair layout (native), and carries **EP-on-features as SPEC** (§8), not a
Python claim.

### 3.3 Tier-3 — small attention over PLM tokens [the SCALING option; ASPIRATIONAL]
A single induction-head-style attention over per-cluster PLM aggregates (the C3 Hopfield "one retrieval"
of `ROUTING_EXPERIMENT_PREREG_2026-07-05.md §0.1`). Named as the scaling escalation if Tier-1/Tier-2
PARTIAL; **NOT run here** (it introduces its own trained parameters and would blur the "readout
expressiveness at fixed substrate" question). ASPIRATIONAL, pre-declared.

---

## 4. FROZEN OBSERVABLES [pre-registration — not edited after the registering commit]

Primary: **held-out routing accuracy per feature family** under the Tier-1 ridge readout, on the
`K_CRIT` critical lattice + the routing task streams. Reported alongside: Tier-2 EP accuracy (native
layout); the `last_phase_delta`-MLP baseline accuracy (§4.1); the ridge-on-raw-θ (F1) accuracy; the
attention induction-head ceiling (`routing_check` comparator (c), the analytic ceiling to approach); and
the range-resolved `acc(d)` vs query-to-binding distance.

Secondary (the dissociation, §5.4): the SAME feature-family accuracies on the **memory-control task**
(position-addressed, fixed lag `MEM_CTRL_LAG` — `routing_check §11.1`), where the signal is provably
present (T-MEM / EDGE_MEMORY_V2), so any readout-expressiveness effect is confound-free.

### 4.1 The three registered contrasts [frozen]
Let `ch = 1/N_VAL = 0.125`. Best-structured = `max(acc[F2], acc[F3], acc[F4], acc[F5], acc[F_all])`.
1. **`Δ_kill := acc[best-structured] − acc[last_phase_delta-MLP]`** — the primary. `last_phase_delta-MLP`
   = the deployed baseline: a frozen-random Xavier MLP (`MLP_HIDDEN=32`) on the `|Δθ|` input, with a
   TRAINED ridge on its hidden layer (GENEROUS — the shipped v1 W_out is *also* frozen, `phase_momentum.rs:40`;
   if even the generous version loses, the indictment is clean).
2. **`Δ_raw := acc[best-structured] − acc[F1 raw-θ]`** — does STRUCTURE beat the unstructured full state?
3. **`witness := max over ALL feature families of acc − ch`** — the anti-confound witness (§5.3).

---

## 5. THE FROZEN VERDICT RULE — both-way tokens, decided BEFORE any run [pre-registration]

Aggregate each accuracy over the fresh seeds `{101,102,103}` by mean; single-seed-removal
re-adjudication (branch-flip ⇒ token annotated "seed-removal flip"), mirroring `ep_vehicle §8`. Frozen
margins in §5.5.

### 5.1 The three primary tokens
- **READOUT-WAS-THE-KILLER** iff the anti-confound gate PASSES (§5.3) **AND**
  `Δ_kill ≥ KILL_MARGIN` **AND** `acc[best-structured] − ch ≥ ABOVE_CHANCE`. *A richer readout recovers
  signal the flat `last_phase_delta` summary discards ⇒ §12.8 sub-direction 1 CONFIRMED; the historical
  F1 plateau is explained as a readout-expressiveness bottleneck.* Escalation: port the winning feature
  family to the engine Mouth (§8).
- **FEATURES-DONT-HELP** iff the anti-confound gate PASSES (§5.3) **AND** `Δ_kill < NULL_MARGIN`. *The
  flat summary was as good as the rich features ⇒ the readout was NOT the killer; the bottleneck is
  elsewhere.* Redirect: the routing/computation gap (`ROUTING_EXPERIMENT_PREREG_2026-07-05.md`) — an
  honest negative that RETIRES the §12.8 sub-direction-1 lead.
- **PARTIAL** iff `NULL_MARGIN ≤ Δ_kill < KILL_MARGIN`, OR the structured features beat `last_phase_delta`
  but do not approach the attention ceiling (`acc_attn − acc[best-structured] > APPROACH_GAP`), OR
  `Δ_far ≥ PARTIAL_DECAY` (short-range only). *A readout gain that is real but sub-ceiling ⇒ quantify and
  escalate to Tier-2/Tier-3.*

### 5.2 The Tier-1-vs-Tier-2 split, reported with every token (the whisper)
- **ridge ≫ EP** (`acc[ridge] − acc[EP] ≥ EXTRACT_GAP`) ⇒ signal present, EP under-extracts (readout-learner
  gap; the port needs the feature→output Jacobian, `EP_KURAMOTO §4 item 6`).
- **ridge ≈ EP** ⇒ the native rule extracts what is there.

### 5.3 THE ANTI-CONFOUND GATE — SUBSTRATE-NOT-READOUT [the hard gate; frozen]
**If `witness < ABOVE_CHANCE` (NO feature family — not even raw-θ or Fiedler — clears chance), then the
signal is NOT in the substrate, and no readout can be the killer.** Token: **SUBSTRATE-NOT-READOUT**. The
verdict grid ABORTS the readout adjudication and redirects to `ROUTING_EXPERIMENT_PREREG` (the
fixed-coupling substrate may simply be unable to content-route — break point 1 of the correspondence,
static vs data-dependent coupling). This gate is why a `FEATURES-DONT-HELP` reading is *sound*: it can
only fire when the signal IS demonstrably recoverable by SOME readout, so "the flat one was enough" is a
real statement about the flat readout, not an artifact of an empty substrate.

### 5.4 THE DISSOCIATION — MEMORY-NOT-ROUTING [the confound-free demonstrator; frozen]
The routing task confounds readout-expressiveness with content-routing ability. So the readout finding
is ALSO required on the **memory-control task** (position-addressed, fixed lag — signal provably present
via T-MEM/EDGE_MEMORY_V2, requires memory not routing). Pre-registered readings:
- If `READOUT-WAS-THE-KILLER` holds on the memory-control task (rich features beat `last_phase_delta` where
  the signal is GUARANTEED present) ⇒ a **confound-free** demonstration that the readout, not the
  substrate, was discarding recoverable structure. This is the cleanest evidence for sub-direction 1.
- If the rich-readout gain appears ONLY on the routing task and not the memory-control task ⇒ token
  **MEMORY-NOT-ROUTING** annotation: the gain is entangled with content-routing (report plainly; the
  interaction metric `[Δ_kill(routing)] − [Δ_kill(memory-ctrl)]` is the routing-specific readout gain).

### 5.5 FROZEN MARGINS
| symbol | value | role |
|---|---|---|
| `ABOVE_CHANCE` | 0.10 | min `acc − ch` to count as "signal recovered at all" (matches `routing_check.py:114`) |
| `KILL_MARGIN` | 0.15 | min `Δ_kill` for READOUT-WAS-THE-KILLER (matches the `PEAK_MARGIN`/`BEAT_MEM` family) |
| `NULL_MARGIN` | 0.05 | max `Δ_kill` for FEATURES-DONT-HELP |
| `APPROACH_GAP` | 0.15 | max `acc_attn − acc[best-structured]` for "approaches ceiling" (matches `routing_check.py:112`) |
| `EXTRACT_GAP` | 0.10 | min `acc[ridge] − acc[EP]` for "EP under-extracts" |
| `PARTIAL_DECAY` | 0.15 | far-range accuracy drop that flags PARTIAL (matches `routing_check.py:115`) |

### 5.6 FROZEN VERDICT-GRID SCALING POINTS (pre-registered, not hopes)
| knob | smoke (§10) | **verdict grid (frozen)** | why this point |
|---|---|---|---|
| `L_INT` (torus side) | 6 (N_INT=36) | **10 (N_INT=100)** | matches `routing_check.py:65` verdict scale (comparable substrate) |
| `N_SETTLE` | 30 | **60** | matches `routing_check.py:82` (settled QLRO relaxation) |
| `N_TRAIN / N_HO` | 200 / 120 | **4000 / 2000** | matches `routing_check.py:84-85` (ridge-fittable feature dims) |
| `KCUT` (phase-field) | 2 | **2** | low-|k| QLRO slow modes; F2 dim `= 2·(2·KCUT+1)²` |
| `N_FIEDLER` | 8 | **16** | soft-mode count; scales with N_INT |
| `FP_BINS` | 32 | **64** | LM-05 canonical `CANONICAL_FP_HIST_BINS=64` (`flash.rs:23`) |
| `MEM_CTRL_LAG` | 3 | **4** | matches `routing_check §11.3` `MEM_CTRL_LAG=4` |
| seeds | 101 | **{101,102,103}** | fresh (NOT `ep_vehicle` {42,43,44}) |
| EP epochs | 0 (ridge-only smoke) | **20** | matches `routing_check.py:86` |

Projected verdict runtime (micro-bench × grid): the ridge tier is `≈ N_SETTLE × (N_TRAIN+N_HO) ×
L_INT²` settle-site-steps per feature family, dominated by the shared `run_to_query` settles (features are
extracted from ONE settle) — the EP tier dominates (`≈ routing_check`'s ≈2.8 h grid,
`ROUTING_EXPERIMENT_PREREG §10 (f)`). Ridge-only readout comparison ≈ 20–40 min at the verdict scale.

---

## 6. WHAT WOULD CHANGE EACH TOKEN (pre-committed reading)
- **READOUT-WAS-THE-KILLER** ⇒ the §12.8 chronic-killer hypothesis graduates from HYPOTHESIS to
  EMPIRICAL-supported *for the readout channel*; the next build ports the winning feature family into the
  Mouth (§8), replacing `last_phase_delta` with the structured read. The historical F1 plateau
  (0.510 win rates) is explained.
- **FEATURES-DONT-HELP** ⇒ the readout lead is RETIRED (like the §12.7 input-grounding lead before it);
  the bottleneck is the routing/computation gap. Redirect to `ROUTING_EXPERIMENT`. A major honest
  negative that saves the program from building a richer Mouth that would not have helped.
- **PARTIAL** ⇒ the readout carries SOME of the marginal contribution; quantify the range/ceiling and
  escalate Tier-1→Tier-2→Tier-3.
- **SUBSTRATE-NOT-READOUT** ⇒ the signal isn't in the fixed-coupling substrate at all; break point 1
  (static coupling) is load-bearing ⇒ the next experiment must make coupling data-dependent (learned/plastic K).

---

## 7. SCOPE / NON-CLAIMS [honest]
This DESIGNS and PRE-REGISTERS. It asserts no verdict. **The Python rig measures readout expressiveness on
a fixed reservoir at a single lattice scale on a synthetic content-recall task — it is NOT a language
result and NOT engine-scale.** F5 ≈ F2 in the homogeneous-torus rig (§2, honest note); the F5-vs-F2
separation is an engine-graph phenomenon carried as SPEC. EP-on-structured-features is SPEC, not run. The
attention Tier-3 is ASPIRATIONAL. A positive is evidence the readout was discarding recoverable structure
*on this task at this scale* — the engine port (§8) is where the claim earns its language-model keep. The
finite-T-certified / T=0-run split for the operating-point PHASE is inherited from
`critical_carry_vehicle.py §3.4`, not re-derived.

---

## 8. THE ENGINE PORT — SPEC (not built here; the EP-engine gap list this feeds) [SPEC]

The winning feature family (if READOUT-WAS-THE-KILLER) replaces `last_phase_delta` as the Mouth's input.
The port is `EP_KURAMOTO_2026-07-02.md §4`'s 8-item nudged-phase design PLUS the readout-input swap:

1. **The feature extractor is read-only on state the engine already holds.** F2 (phase field) reads
   `HighPerfLattice` per-band phases; F3 reuses `flash.rs:66` `compute_canonical_fingerprint` VERBATIM;
   F4 reuses `topology.rs:29,340,372` (winding/holonomy) on the L1 graph; F5 reuses `spectral.rs:47`
   `compute_fiedler`. No new physics — the machinery exists; it has simply never been WIRED to the Mouth.
2. **The Mouth input dim changes** from `n_active` (`phase_momentum.rs:60`) to the feature-family dim.
   The low-rank fiber-bundle argument for `hidden_d≈32` (`phase_momentum.rs:26-36`) still applies.
3. **If the readout is EP-trained (Tier-2), the week's hard rules are MANDATORY** (§3.2): symmetric ±β
   nudge (`EP_BOUNDS §1.1`); measurement only in cold A9′ phases, `D≠1.5` (`BAND_INTERSECTION:10`);
   coherence gate before each measurement (`coherence_gate.py`, E1 certificate); certified settle depth
   `N*(μ,τ,β)` or the fast-certified (Fiedler-deflated bounded-depth) settle
   (`THROUGHPUT_BENCH:27`, `OPERATIONAL_SPEC_PI_DEMO §2`).
4. **THE K-SYMMETRY / RECIPROCITY GUARD MUST SHIP WITH THE PORT.** EP is a gradient only on a symmetric
   coupling; the load-bearing subtle break is `α_inter < 1`, which desymmetrizes the FORCE (`k_eff`) while
   stored K stays symmetric (`EP_GAP_LEDGER_2026-07-03.md:38-41`, Appendix A `:206`
   `k_eff_cache[e] ≠ k_eff_cache[rev[e]]`). The minimal guard (config gate + `k_total` AND `k_eff`
   reciprocity checks, `EP_GAP_LEDGER Appendix A`) is a PRECONDITION of the EP-readout port.
5. **The feature→output Jacobian** (`EP_KURAMOTO §4 item 6`): EP on structured features F2–F5 needs one
   dense JVP through the feature map (cheap relative to a settle) — the open build the Python rig defers.

Falsification of the port (pre-declared): if the ported structured Mouth does not lift the marginal
contribution `L0_mouth − L0_only` (measured per `LIVING_MIND_MASTER_HANDOFF.md:2245-2250`, common-base
reference, in a net-positive regime) despite the Python verdict being READOUT-WAS-THE-KILLER, then the
readout expressiveness measured in Python does not survive to language — a real negative that returns the
bottleneck to the routing/computation gap.

---

## 9. REUSE LEDGER (import-and-rebind, no fork; `critical_carry_vehicle.py:patch_ev` idiom)
- `rc = routing_check`: `patch_ev, make_reservoir, run_to_query, make_context/make_contexts, ridge_fit,
  ridge_predict, ep_train_readout, substrate_features, decode_value, PHI_KEY/PHI_VAL/QUERY_CODE/PSI_VAL,
  K_CRIT, N_VAL_CLASSES, R_BINDINGS, CHANCE, ev` (routing_check.py:150–372, §11.1). Not one physics
  function is forked.
- `em = edge_memory_v2`: `lattice_neighbors` (the torus graph, for the phase-field reshape + Laplacian).
- The proto's only new code: the six feature extractors (§2), the frozen-MLP baseline transform, and the
  memory-control context generator. All in `experiments/ep_kuramoto/winding_readout_proto.py`.

---
<!-- FREEZE LINE — nothing above this line is edited after the git commit that registers this prereg. -->

## 10. PRE-FREEZE SMOKE (machinery + information-content proof — NOT interpreted; from `winding_readout_proto.py`)

Rig `experiments/ep_kuramoto/winding_readout_proto.py` (default `--smoke`, numpy only, ~20–40 s). Results
`experiments/ep_kuramoto/winding_readout_proto_results_smoke.json`. **The smoke proves ONLY that the
feature ladder executes end-to-end on the real critical substrate and every readout fits; NO accuracy
number is interpreted as a verdict** (tiny `L_INT=6`, `N_SETTLE=30`, 200/120 contexts, fixed coupling,
ridge-only, single seed 101 — far below the §5.6 verdict scale). ALL machinery PASS:

- **[every feature extractor runs, finite features of expected dim]** F0_delta 42 · F0_mlp 32 · F1_theta
  84 · F2_field 50 · F3_fp 32 · F4_wind 17 · F5_fied 16 · F_all 115 — all ridge-fit, all accuracies finite
  in [0,1]. `machinery_pass = True`.
- **[the two tasks generate + score]** routing (content-addressed) and memory_ctrl (position-addressed,
  lag 3) both run; `chance = 0.125`.
- **[NOT-a-verdict accuracy table, recorded verbatim, interpreted for NOTHING]** at this tiny scale the
  numbers sit at/near chance as expected (a fixed-coupling 36-site reservoir with a 30-step settle carries
  little linearly-decodable content-routing signal — the ROUTING verdict itself has not run):
  - routing: F0_delta 0.167 · F0_mlp 0.167 · F1_theta 0.058 · F2_field 0.100 · F3_fp 0.142 · F4_wind
    0.167 · F5_fied 0.100 · F_all 0.108.
  - memory_ctrl: F0_delta 0.133 · F0_mlp 0.133 · **F1_theta 0.208** · F2_field 0.150 · F3_fp 0.117 ·
    F4_wind 0.133 · F5_fied 0.125 · F_all 0.150. (The lone above-`ABOVE_CHANCE` cell, raw-θ on the
    position-addressed task, is consistent with T-MEM carrying positional memory in the phase field — but
    is a single tiny-scale seed and is registered here as NOT-interpreted, exactly the kind of cell the
    §5 verdict grid exists to adjudicate at scale.)
- **[GATE self-check]** the rig reports `prereg_committed_clean = False` while this file is uncommitted —
  `--run` correctly REFUSES (`winding_readout_proto.py:prereg_committed`, mirroring `edge_memory_v2.py:1093`
  / `routing_check.prereg_committed`).

### 10.1 THE EXACT VERDICT LAUNCH (GATED — commit THIS file first)
```
cd foundation/experiments/ep_kuramoto
python3 -u winding_readout_proto.py --run --confirm-verdict
```
Refuses until `docs/WINDING_READOUT_DESIGN_2026-07-05.md` is git-tracked AND clean. (The `--run` verdict
grid — §5.6 scale, both tasks, ridge + EP tiers, 3 seeds — is the remaining build; the proto ships the
ridge-tier machinery + the gate, and the frozen grid is registered above the freeze line.)

## 11. STATUS LEDGER
| claim | label |
|---|---|
| deployed readout = frozen-random MLP on single-`|Δθ|`-per-node `last_phase_delta` | MEASURED (`phase_momentum.rs:2-10,40`; `living_mind.rs:72`) |
| the memory lives in the phase field's slow (low-\|k\|) power-law modes | MEASURED (`EDGE_MEMORY_V2_VERDICT`) + PROVEN-paper (`TMEM_CAPACITY §0`) |
| PLM fingerprint discriminates substrate states (self-retrieval 1.000) | MEASURED (LM-05, `flash.rs:61-62`) |
| winding / circulation / holonomy machinery exists engine-side | MEASURED-EXISTS (`topology.rs:29,340,372`) |
| Fiedler soft modes exist engine-side; F5≈F2 on the homogeneous torus | MEASURED-EXISTS (`spectral.rs:47`) + DERIVED (torus note) |
| FiniteTempEP spatial credit is EXACT (licenses the EP-readout tier) | MEASURED cos=1.0 (`EP_VEHICLE_VERDICT:53`) + PROVEN-paper (`EP_KURAMOTO §2`) |
| feature ladder + readout tiers + both-way verdict + anti-confound gate | FROZEN PREREG (§2–§5) |
| feature ladder executes end-to-end on the real critical substrate | SMOKE-VERIFIED (§10) — NOT a verdict |
| readout expressiveness lifts task/language contribution | HYPOTHESIS (the verdict grid + engine port §8 test it) |
| K-symmetry/`k_eff` reciprocity guard ships with the EP port | SPEC-PRECONDITION (`EP_GAP_LEDGER App A`) |
