# Part 8 — The Architecture

*The full stack, told honestly. This is the reference a new researcher or a
funder reads to understand what the Living Mind actually is — every load-bearing
component, what it is claimed to do, what it has been shown to do, and where the
seams are. The credibility of this document rests as much on its refutations as
on its wins; the honest-negatives ledger (§8.8) is first-class content, not an
appendix.*

---

## Tier vocabulary (mandatory on every claim)

Every architectural claim below carries one tag. This is the discipline that
keeps the paper honest.

| tier | meaning |
|---|---|
| **PROVEN-KERNEL** | Lean-certified against the blessed-three axioms, no `sorry` |
| **PROVEN-PAPER** | rigorous paper-level derivation; hypotheses named and pinned |
| **MEASURED** | benchmarked/observed verdict; scale + commit/artifact cited |
| **DERIVED** | algebraic/textbook consequence of proven pieces; citation given |
| **CARRIED** | standard physics imported and named (not re-derived here) |
| **HYPOTHESIS** | stated, plausible, not yet established |
| **REFUTED** | a frozen FAIL/NULL; the artifact is cited |
| **IN-FLIGHT** | a gated build in progress; the gate commit is cited |

## Shared notation (used exactly, throughout Parts 8–9)

Phases $\theta_i$ on the circle $S^1$; coupling $K_{ij}$ (learned, symmetric);
noise $D$ (the program temperature: $\beta = K/D$, LT-18); the XY/Kuramoto energy
$H = -\sum_{ij} K_{ij}\cos(\theta_i-\theta_j)$; order parameter $r$; the von Mises
mean-resultant $R_0(K) = I_1(K)/I_0(K)$; $K_{\mathrm{BKT}} = 2/\pi \approx 0.6366$
(program units); $\tau^* = R_0(K_{\mathrm{BKT}}) = 0.30320246$; coherence capital
$\hat{\mathcal C} = I_\phi \cdot \rho$; the EP nudge strength $\beta_n$ (symmetric
$\pm$); the Fiedler value $\lambda_2$; QLRO = the critical quasi-long-range-ordered
phase. All `file:line` and commit references were read against the working tree of
this session (branch `exp/wordmind-r1-readout-frontier`).

---

## 8.1 The stack at a glance

The Living Mind is a two-layer split with two memory organs bolted to it. The
whole thing is a **streaming Kuramoto/XY vehicle**: tokens are clamped as phase
codes, a coupling lattice settles and learns, a readout decodes the settled phase
field back to tokens.

```
   token stream
        │
        ▼
  ┌───────────┐   phase code / hidden      ┌──────────────────────────────┐
  │    L0     │ ─────────────────────────► │   FLASH (episodic KV memory)  │
  │ transducer│   (bounded, frozen)        │   fingerprint → (b_succ,      │
  │  "cortex" │                            │    k_patch)                   │
  └───────────┘                            └──────────────┬───────────────┘
        │ drive (ω / listen)                              │ retrieve
        ▼                                                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │  L1 — THE LIVING LATTICE (the "mind")                         │
  │  growable SBM, ≤100K oscillators, learned symmetric K_ij      │
  │  runs its own physics: Kuramoto settle + A9′ noise + CLR/EP   │
  └──────────────────────────────┬───────────────────────────────┘
        │ last_phase_delta                │ B_succ / K_patch ("Speak")
        ▼                                 ▼
  ┌───────────┐                    ┌───────────┐
  │   MOUTH   │ ─── logit bias ──► │    L0     │ ──► next-token logits
  │ (readout) │                    │  head     │
  └───────────┘                    └───────────┘
```

**The one-sentence honest read.** The engine *runs* — it learns a language-model
loss, grows its own architecture, and holds L1 in a critical multi-cluster regime
under a continual, backprop-free loop [MEASURED]. What it has **never** cleanly
demonstrated is that L1's living computation *reaches behavior*: the "L1 is the
mind" thesis has **no clean empirical support yet** — exp96 withdrawn as an
artifact, EXP-103 confounded (`LIVING_MIND_MASTER_HANDOFF.md:2450-2452`)
[REFUTED, as *tests*, not as the thesis]. The architecture is a validated
*coherence* engine with a chronic **readout gap** (§8.5) and no semantic operator
in its default loop (§8.8). Everything below holds both truths at once.

**What runs where (the load-bearing dichotomy, §8.6).** Two clocks run in this
machine. **Learning** happens in the *anchored, cold settle* — the substrate is
clamped to inputs and targets, relaxed to equilibrium, and its couplings updated
by a local contrastive rule (Equilibrium Propagation, §8.7). **Memory and
computation** happen in the *free-running flow* — the substrate steps live with
drive and noise, and its criticality is an actively-sustained steady state of that
running, not a saveable static artifact (`LIVING_MIND_MASTER_HANDOFF.md:2277-2291`)
[MEASURED]. Confusing the two is the single most common way to misread the system.

---

## 8.2 L0 — the bounded token transducer ("not the mind")

> *"L0 is not the mind. L0 is a bounded token transducer — GROWN from a seed, not
> designed."* (`lattice_engine/docs/ENGINEERING_SPEC.md:73`.)

L0 is the sensory cortex: it maps a token stream into a representation L1 can
couple to, and it hosts the output head. It is deliberately **bounded and, in the
learning regime, frozen** — the decision "L1 is the symmetric always-on substrate;
L0 stays frozen and directed" is Gap-1 decision (b) of the EP port
(`EP_GAP_LEDGER_2026-07-03.md:23-46`) [DESIGN]. Freezing L0 is what makes the
continual-learning claim well-posed: a stationary L0 means L1's listen target is
stationary, so there is no "chasing a moving target" instability
(`LIVING_MIND_MASTER_HANDOFF.md:2118-2123`) [DERIVED].

There are **two L0 options**, and the paper is explicit that only one is the demo
path today:

**Option A — the frozen phase-code transducer (BUILT, the demo path).** A token
is mapped to a fixed per-token phase vector and *clamped* onto a small band of
input oscillators — a table lookup plus a clamp, essentially free. This is the
`PHI_IN`/`PSI_OUT` frozen-code scheme running end-to-end in the vehicle
(`ep_vehicle.py:134-179`; `OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:47-51`)
[MEASURED / BUILT]. In the engine, the default token→phase drive is
`encode_token_drive`: a fixed golden-ratio map $\theta = 2\pi\,\mathrm{frac}(\text{token\_id}\cdot\varphi)$
written into $\omega_i$ (`encoding.rs`, cited at
`LIVING_MIND_MASTER_HANDOFF.md:2069-2071`) [MEASURED]. **This map is a chronic
liability, not a feature** — it is a *hash*: "cat"/"cats"/"feline" land at
unrelated phases, so L1's input is semantically blind (§8.8, killer #5). The demo
uses a small curated grammar where the codes are certified to be well-separated
(`ep_vehicle.py:139-144`), which sidesteps the problem at demo scale but not at
language scale.

**Option B — the clr_optimize-compressed transformer (BUILT as a tool, SPEC as a
wire).** For a real vocabulary, L0 becomes a trained transformer whose KV cache is
compressed by `clr_optimize`. The compression is validated across **7 model
families at 85% KV savings with $\Delta\mathrm{Loss} = -0.002$** (quality-neutral,
in fact slightly improving) at 2.4-bit CLR-mixed allocation
(`coherence-lattice-compression/clr_optimize/ARCHITECTURE.md:93,151`;
`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:57-58`) [MEASURED, as a compression tool].
The geometric-KV compactor is a working prototype
(`clr_optimize/clr_optimize/geometric_kv.py`). **What is NOT built** is the
transformer-L0 → lattice-L1 bridge: the wire that turns a rich token cortex into
phase-coded drive for L1 (`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:60-62`) [SPEC].

**The engine's grown L0.** The at-scale artifact (v13b) ran an 8-layer, up-to-48-
head **growing coherence transformer** with sparse $z=4$ diamond attention, heads
and channels and layers grown from a seed under the same CLR dynamics that govern
L1 (`ENGINEERING_SPEC.md:209-320`; §1.1 of `V14_LANGUAGE_CAMPAIGN_2026-07-05.md`)
[MEASURED]. The forward is R₀·cos attention (LM-27), not softmax — a detail that
matters for head-pruning transfer (§8.8) but not for the top-level story.

**Scope correction you must carry.** A controlled synonym test showed this frozen
L0 carries **essentially no abstract paraphrase-invariant meaning**: on an
attribute-conjunction corpus where paraphrases share *zero* content tokens, the
mean-pooled representation is no more similar to its own synonym-paraphrase than to
a random fact (cos gap **−0.006**, vs a paraphrase-trained MiniLM's **+0.039**)
(`LIVING_MIND_MASTER_HANDOFF.md:2228-2243`) [MEASURED]. The earlier "WORLD_I"
reading — "the meaning is in L0, the wires discard it" — is **SHARED-TOKEN, not
semantic**, scoped to this small L0. This is why §8.8 killer #5 (the meaning
carve-out) is a scope boundary the whole program lives inside, not a bug to patch.

---

## 8.3 L1 — the living lattice (THE mind)

L1 is the claim. It is a **growable stochastic-block-model lattice of coupled
phase oscillators** — a Kuramoto scatter lattice — that runs by its own physics
with **no backprop through it**: it settles, it holds structure, it grows and
prunes nodes and edges under CLR, and it is where the paradigm locates memory,
planning, question-pressure, and long-horizon control
(`ENGINEERING_SPEC.md:76-77`, `761-817`) [MEASURED that it runs; HYPOTHESIS that
it thinks-usefully — the two are kept strictly separate, see §8.8].

**The dynamics (the free-running flow).** Each oscillator obeys the stochastic
Kuramoto update (Euler–Maruyama), on the sparse $z=4$ graph:

$$\frac{d\theta_i}{dt} = \omega_i + \sum_{j} K_{ij}\sin(\theta_j-\theta_i) + \sqrt{2D}\,\xi_i(t)$$

(`kuramoto.rs:1-7`, inner loop `kuramoto.rs:86-116`; the production fused path is
`parallel.rs::kuramoto_with_pregenerated_noise:5101`) [MEASURED]. The coupling is
sparse — with the $z=4$ diamond topology this is $O(4N)$ per substep, not $O(N^2)$
(`kuramoto.rs:9-10`; `graph.rs::DiamondGraph`) [DERIVED]. The energy the free flow
descends (noise off) is $H = -\sum_{ij}K_{ij}\cos(\theta_i-\theta_j)$ — the XY
energy in the shared notation.

**The operating point is the BKT edge.** L1 is held at criticality — the
quasi-long-range-ordered (QLRO) phase at the Berezinskii–Kosterlitz–Thouless line
$\beta = K/D = 2/\pi$ [CARRIED: BKT physics]. That the homeostat's rest point is a
*boundary optimum* on this line (a constrained ascent, not an anthropic
coincidence) is the Edge Law (`EDGE_LAW_PINNING_2026-07-04.md:240-263`, kernel
`BandEdge.lean`) [PROVEN-PAPER statics; dynamics half OPEN]. The memory-bearing
content of the substrate lives in this power-law phase (`EDGE_MEMORY_V2` CONFIRMED)
[MEASURED], which is exactly why it is expensive to emulate (§9.5): at the QLRO
edge the settle exhibits critical slowing.

**The A9′ homeostat (per-node noise cycling).** L1's noise $D$ is not fixed — a
per-node three-phase controller time-multiplexes it: **CONSOLIDATE → NOISE →
ANNEAL → …** (`a9.rs:16-29`). CONSOLIDATE runs $D = D_{\mathrm{low}}$ (the minimum
noise that sustains multi-cluster structure — below it the Gibbs measure collapses
to a single synchronized cluster, `a9.rs:19-23,40-52`); NOISE runs
$D_{\mathrm{low}} + 0.3\,(D_{\mathrm{high}}-D_{\mathrm{low}})$ (exploration);
ANNEAL ramps back down. The band edges are computed from the graph's spectral
constants, $D_{\mathrm{high}} = K\,d_{\max}(1-\tau^*)/\tau^*$ and $D_{\mathrm{low}}$
from the Fiedler perturbation energy (`spectral.rs:58-61`) [DERIVED]. The phases
are staggered per node so different regions explore at different times
(`a9.rs:222`) [DESIGN]. **Criticality (the $K$-side) and the noise band (the
$D$-side) are orthogonal axes** — A9′ moves $D$ at fixed $K$ — which is the fact
the EP port exploits: gradient learning happens *cold*, escape happens *hot*
(`BAND_INTERSECTION_2026-07-04.md`) [MEASURED band verdict].

**Growth.** L1 is a growable SBM: nodes and edges spawn and die under the CLR /
capital machinery, cap **100K** nodes; v13b ran this growable substrate at scale
(`ENGINEERING_SPEC.md:761-817`; `V14_LANGUAGE_CAMPAIGN_2026-07-05.md:52`)
[MEASURED]. Spawn acceptance is gated on the local coherence-capital proxy
(`parallel.rs::capital_proxy:4103+`, canonical $I_\phi^{\mathrm{local}}$ per
CQ-002) [MEASURED].

**★ The load-bearing positive result: learned K-placement sustains criticality.**
This is the cleanest causal evidence in the whole program that the substrate's
learned structure does real work. A **degree-and-weight-preserving K-shuffle** —
scramble the learned $K$ values across the *fixed* edge set, preserving degree
exactly and the weight multiset exactly, destroying only the learned
topology×weight *placement* — drops the substrate from **59% → ~23% CRITICAL**
(median spread $I_\phi^{\mathrm{local}}-I_\phi^{\mathrm{global}}$ from 0.33 → ~0.10),
consistently across 3 seeds (`LIVING_MIND_MASTER_HANDOFF.md:2293-2316`;
`scripts/shuffle_checkpoint_k_2026-06-20.py`) [MEASURED, EMPIRICALLY_SUPPORTED].
Combined with the freeze-toggle result below, this isolates the cause: it is the
learned coupling *structure/placement*, not the ongoing learning dynamics, that
sustains the signature multi-cluster CRITICAL regime.

**★ Criticality is RUNNING-sustained, learning-independent.** Freezing the
substrate's slow *learning* (consolidation = 0, Shannon-CLR disabled, growth off)
while Kuramoto + drive + A9′ noise + $K_{\mathrm{fast}}$ keep stepping is **INERT**
— FROZEN spread median 0.389 / 70% CRITICAL, statistically identical to LIVE (0.395
/ 72%) (`LIVING_MIND_MASTER_HANDOFF.md:2271-2291`) [MEASURED]. But a static
$K$-field snapshot loaded into a stripped forward pass collapses to **ORDERED**
(spread ≈ 0). The consequence is architectural: **the Living Mind is a
continuously-running process, not a saveable static artifact** — deployment must
run the living loop, but needs neither backprop nor slow-learning to hold its
regime. This retires the static-artifact deployment model and is why every
substrate measurement must be taken on the *live full-loop* vehicle, never on
`generate_metal`'s stripped/ORDERED path (§8.5, §8.8).

**Per-band / per-cluster structure.** L1 organizes into PLMs (Phase-Locked Modes —
clusters of phase-aligned oscillators, the paradigm's "concept basins"). The
substrate-coherence observable is the *cluster-size-weighted* local order parameter
$I_\phi^{\mathrm{local}} = \sum_k (|C_k|/N)\,\mathrm{PAS}(C_k)$ (CQ-002, LT-07 Def
2.1′), **not** the global Kuramoto $r$ — a healthy multi-cluster organism has
$I_\phi^{\mathrm{local}}\to 1$ per-cluster while $I_\phi^{\mathrm{global}}\to 0$
(`00_CANONICAL_QUANTITIES.md:384-401`) [DERIVED]. The spread between them is the
health signature; using the global form as a "bloom" input produces false
descending readings on healthy organisms — a documented reachability trap
(`00_CANONICAL_QUANTITIES.md:427-438`).

---

## 8.4 Flash — the episodic KV store (and its honest history)

Flash is the explicit episodic memory: a **topology-invariant key → value archive**,
fingerprint → `(b_succ, k_patch)`, that v13b ran at **10M entries**
(`ENGINEERING_SPEC.md:555-638`; `V14_LANGUAGE_CAMPAIGN_2026-07-05.md:55`)
[MEASURED]. It is the one component whose necessity is corroborated across both
eras of the project — "explicit-Flash-memory-necessary" survives the 2026-06 audit
(`LIVING_MIND_MASTER_HANDOFF.md:2452`). The value side has two channels: `b_succ`
(successor-token logit steering — the "Speak" channel; 100% rescue on L0 failures,
+35.5% over gauge, `ENGINEERING_SPEC.md:452-490`) [MEASURED] and `k_patch` (a
per-(layer,head) coupling patch).

**The honest history — described, never implemented as designed, until recently.**
The canonical key-value memory was described from 2025-12-22 but **never
implemented in any working prototype** for years: EXP-97h's "100% on 5 facts" used
a pre-populated key→logit lookup, not learned writes (`MEMORY.md`,
flash_archive_research). The 2026-05 arc built the storage layer (LM-08) and the
per-entry SGD writer (LM-22 Flavor B), but a three-arm controlled test showed the
capital gate that was supposed to govern those writes is **behaviorally INERT** at
6L×16H (best-loss spread 0.10% across gate-local / gate-global / gate-off,
`00_CANONICAL_QUANTITIES.md:496-542`) [MEASURED, CONFIRMED-INERT]. The mechanism
works through the underlying retrieval-driven updates, not through the canonical
Lyapunov throttle — a sobering result about how little of the canon is
load-bearing at tested scale.

**The key defect that matters: discrimination yes, invariance no.** LM-05 validated
that distinct facts produce distinct keys (ARI 1.0, self-retrieval 1.000) — but
**never** validated *invariance* (same fact, varied phrasing → same key), which is
what continual-learning generalization through Flash actually needs
(`LIVING_MIND_MASTER_HANDOFF.md:2199-2201`) [MEASURED discrimination; invariance
was assumed, not tested]. When finally tested, the 64-bin histogram key **FAILS
invariance**: paraphrases are no more similar than distinct facts
(`lm_05_paraphrase_invariance.rs`, instrument-validated by reproducing the LM-05
discrimination 0.610) [MEASURED, REFUTED for invariance].

**★ Where the meaning could be recovered: the KEY side works.** The drive side and
the key side of the "connect L1 to L0's meaning manifold" fix were tested
separately, and they came apart cleanly:

- **Drive side (field-style additive injection): NULL.** Wiring L1's additive
  listen drive to L0's meaning geometry adds *no* decodable task content over the
  token-hash, or over a random-L0 control (Δ on zero, linear and MLP,
  `LIVING_MIND_MASTER_HANDOFF.md:2363-2377`) [MEASURED, NULL]. And it is
  source-independent: any field-style additive pull trades injection against
  criticality (β=0.1 collapses CRITICAL; β=0.02 preserves it but injects nothing
  decodable) [MEASURED].
- **KEY side (coupling/retrieval): WORKS.** Keying Flash on L0's full manifold
  position and asking whether a *paraphrase* query retrieves the entry stored under
  the original phrasing gives **top-1 0.469 = 15× chance** (MRR 0.607), where the
  histogram key is **at chance (0.031)** (`l0_key_retrieval.rs`, 32 paraphrase
  pairs; `LIVING_MIND_MASTER_HANDOFF.md:2395-2423`) [MEASURED,
  EMPIRICALLY_SUPPORTED, scoped].

**The localization (the arc closes).** Influence on the substrate's decodable state
is **COUPLING-style (retrieval, shared manifold), NOT field-style (additive
drive)** — an imposed external field fights criticality; a coupling/retrieval
mechanism need not. The empirically-supported next Flash build is to **re-key Flash
on L0's manifold position** (full / task-relevant rank, not corpus-top-variance —
the frozen rank-2 basis FAILS) in place of the histogram. Still open: that re-keyed
retrieval lifts task *behavior*, not just retrieval accuracy; and the orthogonal
beyond-window memory-horizon question. R1 of the WordMind ladder settled the
narrow **memory** claim (pos-keyed Flash retrieval → B_succ steering, answer-token
lift oracle +9.91 > pos-key +4.68 > histogram −0.09; `r1_result.json`) [MEASURED]
— but a memory win does **not** validate the substrate thesis (§8.8).

---

## 8.5 Mouth / Bridge — the readout (the chronic killer, told straight)

This is the wound. The mechanism of influence from L1 to behavior — the readout —
has capped the substrate's contribution for the entire program, and the paper says
so plainly.

**What the Mouth is.** The deployed readout is a **2-layer MLP on
`last_phase_delta`** (`PhaseMomentumProjector`) — a low-rank phase summary
projected to a logit bias (`LIVING_MIND_MASTER_HANDOFF.md:2186-2190`, glossary
"Mouth"). Worse, its *input* is token-ω-derived (the golden-ratio hash), not L1's
semantic state (§8.2). It is **a thin, blind wire on a rich substrate.** The Bridge
is the complementary channel: L1 fingerprint → Flash `b_succ` (the "Speak"
direction). "Mouth" is, notably, **absent from the original WordMind spec** — it is
implementation drift; the canon specifies L1→L0 through Flash B_succ + K_patch, not
an MLP (`LIVING_MIND_MASTER_HANDOFF.md:2431`).

**The chronic symptom.** Across apr-q1 / the LM canon / cotrain, the substrate's
marginal task contribution is persistently small: **0.510 win rates, ~10% PPL
effects** (`LIVING_MIND_MASTER_HANDOFF.md:2157-2158`) [MEASURED]. This is the
number the whole readout investigation is trying to explain.

**The localization by elimination (SUBSTRATE-NOT-READOUT, then the correction).**
The 2026-05/06 arc eliminated two candidate causes:

1. **The substrate is not inert.** It is alive, reaches CRITICAL, builds NPD-deep
   PLM hierarchy, and computes (drives validated LM-13b/14/19/21/25). *Settled: the
   substrate thinks* (in the sense of rich internal dynamics)
   (`LIVING_MIND_MASTER_HANDOFF.md:2159-2161`) [MEASURED].
2. **The input is not the limiter.** Grounding L1's drive in L0's geometry (both a
   random-projection and the faithful head-phase encoding) is **GENUINE_INERT** at
   the output (3 seeds × 4 metrics, best-case SQuAD;
   `LIVING_MIND_MASTER_HANDOFF.md:2013-2024`) [MEASURED]. But a state-divergence
   probe (`generate_metal --dump-l1-theta`) showed the input *does* move L1
   substantially — **PLV 0.61**, mean circular distance 0.61 rad between token-driven
   and L0-phase-driven states (`:2030-2037`) [MEASURED]. So the input isn't inert;
   its effect *doesn't reach behavior*.

The reading was therefore: a substantial L1-state change produces ~0 output change
⇒ **the readout flattens it** — the bottleneck is the *mechanism of influence*, and
a 2-layer MLP on a phase-delta is too thin to transmit a rich substrate's
PLM/winding/holonomy into logits.

> **⚠ STATUS DISCIPLINE — this is HYPOTHESIS, not confirmed
> (`LIVING_MIND_MASTER_HANDOFF.md:2171-2178`).** The "CONFIRMED BY INTERVENTION"
> reading was measured on `generate_metal`'s **stripped/ORDERED** path — the very
> substrate later proven collapsed (spread ≈ 0). It therefore does *not* establish
> a readout bottleneck on the substrate that actually computes. **The only settled
> causal link is `learned-K → criticality`; `criticality → task-relevance` is
> UNKNOWN.** Do not lean on "readout is the bottleneck" as settled downstream. This
> downgrade is itself a first-class methodology scar: *an output null does not
> localize a bottleneck — measure the upstream intermediate (state divergence)
> before concluding which component flattened it* (caught by an external critique).

**The unified diagnosis (input side, not readout out).** By 2026-06-20 the two
independent findings read as one disease: **both** continuous L0→L1 wires route
*surface form, not meaning* — the listen drive is a token-ID hash, and the Flash
key is a phrasing-sensitive histogram. "Alive but not influencing" is not primarily
a thin readout *out*; it is that nothing carries L0's available meaning *in*
(`LIVING_MIND_MASTER_HANDOFF.md:2216-2226`) [HYPOTHESIS]. The KEY-side result
(§8.4) is the surviving thread of the fix.

**The winding readout — PARTIAL, for memory only, and still SPEC.** The named
richer-readout object is a decode of L1's topological circulation (π₁ winding /
holonomy / per-cluster phase aggregates) as the memory carrier
(`HARMONIC_SECTOR_FRONTIER_2026-07-04.md:54,111,130`;
`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:112-115`) [SPEC]. Three readout prototypes
exist as baselines — nearest-code decode, ridge on $[\cos\theta,\sin\theta]$, and
an EP-learned readout (`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:104-110`) [BUILT] —
but the topological winding readout has been **proposed since 2026-06-01 and never
built** (`V14_LANGUAGE_CAMPAIGN_2026-07-05.md:96`). And the honest caveat on the
memory it would read: the harmonic (ω≠0) circulation sector that the winding
readout targets is real as a *diagnosis* but **REFUTED as a durable memory** — the
ω-restored dynamics are a chaotic Lyapunov explosion, not an orderly limit cycle
(§8.8, killer/negative). So the winding readout is at best a partial, memory-scoped
instrument; it is not a proven route to task behavior. **It gets its first
head-to-head test against the MLP in Phase 2 of the V14 campaign**, on the live
full-loop (not the stripped path) — a GO widens the marginal gap, a NO-GO redirects
to the input map (`V14_LANGUAGE_CAMPAIGN_2026-07-05.md:150-173`) [IN-FLIGHT,
gated].

---

## 8.6 What runs where — the two clocks

The single most important operational fact about this architecture is that
**learning and computation happen in different regimes of the same substrate.**

**Learning: the anchored, cold settle.** To learn, the substrate is clamped to
inputs (and, for a supervised step, its outputs are nudged toward targets),
relaxed to a *deterministic equilibrium* with noise off and ω frozen, and its
couplings updated from the contrast between two such equilibria (§8.7). This
happens **only in the cold A9′ phases** (CONSOLIDATE/ANNEAL) — the hard rule is
"$D_{\mathrm{noise}} \approx 1.5$ never hosts a learning measurement," because the
NOISE band maps outside the gradient-viability band
(`BAND_INTERSECTION_2026-07-04.md`) [MEASURED]. Learning is *episodic and cold.*

**Memory + computation: the free-running flow.** Between learning windows the
substrate runs live — Kuramoto settle + A9′ noise + drive + $K_{\mathrm{fast}}$
working memory — and *this running is the computation.* Its critical regime is
sustained by the running, not by the learning (§8.3), and its memory horizon comes
from the QLRO power-law phase. Deployment runs *this* loop and needs no learning at
all.

**Why the split is load-bearing, not incidental.** The certified learning rule (EP)
computes the *equilibrium* gradient exactly; the memory/computation lives *off*
equilibrium by design. Whether the substrate's equilibria are even the right
operating points for its computation is a named frontier (§8.7, §8.8 killer #3), not
a settled design — but the architecture keeps the two clocks physically separate so
that each can be reasoned about, and certified, on its own terms.

---

## 8.7 The learning rule — Equilibrium Propagation replaces CLR-as-backprop

**What the engine's default learning rule actually is.** The Coherent Learning Rule
(CLR) is $\dot K = \eta\,c\,R_0(K) - 2\eta\lambda K$ (`ENGINEERING_SPEC.md:104-120`,
kernel-certified as a flow, `CLR.lean:26-44`) [PROVEN-KERNEL as a flow]. But CLR is
**free-phase-only coherence ascent** — it drives toward phase alignment, orthogonal
to the task (exp17 task-correlation 0.095, p 0.46). In the step loop, the K-update
`dk_clr = eta_clr · c_elig[e] · delta_ih − decay` (`parallel.rs:5387`) reads the
eligibility trace `c_elig` (the EMA of $\cos(\theta_j-\theta_i)$, `parallel.rs`,
`clr.rs`) — exactly "the free-phase Gibbs half of a contrastive rule, with no target
information" (`EP_ENGINE_PORT_SPEC_2026-07-05.md:91-104`) [MEASURED, code].

**Equilibrium Propagation supplies the missing half.** EP computes the *exact* loss
gradient at each edge from two clamped relaxations — a symmetric $\pm\beta_n$ nudge —
with no backward pass:

$$\frac{\partial \hat{\mathcal C}^*}{\partial W_{ij}} = \lim_{\beta_n\to 0}\frac{1}{\beta_n}\Big[\cos(\theta_i-\theta_j)\big|_{\text{free}} - \cos(\theta_i-\theta_j)\big|_{\text{nudged}}\Big]$$

— contrastive-Hebbian on phase alignment, i.e. the CLR's own drive evaluated
*contrastively* (`EP_KURAMOTO_2026-07-02.md` §2.2/§2.4; finite-T face
kernel-certified `FiniteTempEP.lean`, `EP_GAP_LEDGER_2026-07-03.md:47`)
[PROVEN-KERNEL finite-T face; PROVEN-PAPER the estimator]. The nudge force
$\beta_n\sin(t_o-\theta_o)$ is **form-identical to the canonical additive drive
already in the engine** (`parallel.rs:3879`, `5178`) — no new force channel is
needed (`EP_ENGINE_PORT_SPEC_2026-07-05.md:106-121`) [MEASURED, form-identity].

**★ The EP port is BUILT and PARITY-CONFIRMED (this supersedes the "SPEC" status of
the port spec).** As of the current tree, the nudged phase is implemented on the
Rust `HighPerfLattice`: the EP window and its five guards live at
`parallel.rs:5432-5829` (`set_ep_config`, `ep_settle_probe:5513`, `ep_measure:5650`,
`ep_window:5764`, telemetry `:5821`), with the coherence gate ported to
`coherence_gate.rs`, and the frozen parity gate driven by `bin/ep_parity.rs`. The
parity run **PASSES all four verdicts** (`out/ep_parity/ep_parity_results.json`,
seed 0, N=20 = 6/10/4, P=175):

| verdict | result |
|---|---|
| **V1** gradient cosine ≥ 0.99 as $\beta_n\to0$ | **PASS** — cos-sim **0.99987** at $\beta_n=10^{-3}$ (rising toward $\beta_n\to0$) |
| **V2** clamped Hessian positive-definite at the free equilibria | **PASS** — all 6 patterns PD (min Cholesky pivots 0.60–1.33) |
| **V3** descent ordering EP ≈ exact ≫ zeroth-order | **PASS** — EP cost 4.006 → **0.281**; random-sign 4.006 → 3.858 (flat); true-grad 4.006 → 0.937 |
| **V4** leak certificate + gate soundness (PASS ⇒ PD) | **PASS** — free-equilibrium target-independence max\|Δθ\| = 0; PASS⇒PD holds |

[MEASURED, PARITY-CONFIRMED, toy scale]. Two honest reads of these numbers: (a) the
coherence gate's **skip-rate is 100%** on this rig — all 6 patterns FAIL the O(E)
sign check — because the EP toy is a *frustrated, mixed-sign* instance, exactly the
"sufficient-not-necessary" conservatism the gate is documented to have
(`coherence_gate.rs:26-28`; PASS⇒PD still holds vacuously) [MEASURED, expected]; (b)
EP here *out-descends* the true-gradient arm only because the implicit-gradient arm
basin-hops at this lr — the load-bearing claim is the arm *ordering* (EP ≈ exact ≫
zeroth-order), which holds.

**The five guards (each wired, each cited).** EP is valid only under conditions the
port enforces as runtime guards (`EP_ENGINE_PORT_SPEC_2026-07-05.md` §3):

- **(a) A9′ cold-phase gate** — measure only when the output nodes are in
  CONSOLIDATE/ANNEAL, never NOISE (`ep_output_nodes_cold`, `parallel.rs:5748`).
- **(b) symmetric ±β nudge — MANDATORY** — one-sided nudging from an unconverged
  free phase is *destroyed* (cos ≈ 0.006), because the symmetric contrast cancels
  the free-phase truncation error at first order (`EP_BOUNDS_2026-07-03.md` §1.5;
  `ep_measure` runs both `+β` and `−β` warm-started from the free endpoint,
  `parallel.rs:5663-5675`) [MEASURED mandate].
- **(c) k_eff reciprocity** — $\alpha_{\mathrm{inter}}<1$ desymmetrizes the *force*
  (`k_eff_cache[e] ≠ k_eff_cache[\mathrm{rev}[e]]`, `parallel.rs:4594-4601`) while
  stored K stays symmetric; a hard config assert (`ep_config_reciprocity_ok:5714`)
  + an O(E) field invariant (`ep_field_reciprocity_ok:5725`) catch it. The deployed
  default $\alpha_{\mathrm{inter}}=1.0$ is a no-op, so the engine is EP-eligible
  today (`parallel.rs:1338`) [MEASURED].
- **(d) coherence gate** — the O(V+E) E1 sign + BFS-grounding certificate; on FAIL,
  SKIP-UPDATE-AND-COUNT (`coherence_gate.rs`, `ep_coherence_gate:5595`). The theorem
  behind it (`kuramoto_coherent_critical_strict`, `GroundedLaplacian.lean`) is
  PROVEN-KERNEL.
- **(e) certified depth $N^*$** — the settle runs to a depth
  $N^* = \lceil \ln(C_0/\varepsilon)/(-\ln(1-\tau\mu_{\min}))\rceil$ from the
  grounded-Laplacian Fiedler $\lambda_2$ (`ep_grounded_lambda2:5610`,
  `ep_nstar:5626`, on effective weights $K\cos\Delta\theta$, not bare K)
  [DERIVED / PROVEN-PAPER bound].

**The honest scope of the EP win (what parity does NOT buy).** Parity means "the
Rust engine computes the exact *equilibrium* gradient the certified vehicle
computes" — a theorem re-run in Rust. It is **not** a claim that EP learns language,
beats BPTT, or fixes the marginal task performance. In fact the recurrent vehicle
verdict is that **EP underperforms BPTT on cross-block temporal credit** (held-out
0.637 vs 0.720, deficit carry-localized; `EP_VEHICLE_VERDICT_2026-07-04.md:8-9`)
[MEASURED, negative] — because BPTT's edge is exact backprop-through-time on a
*discrete* basin flip (π₀-like), not a smooth equilibrium gradient. EP-on-L1 gets
the within-settle *spatial* credit exactly and does **not**, by itself, get the
cross-token *temporal* carry. That gap is a named frontier (§8.8 killer #3), not a
shipped feature. And Phase-1 targets are **phase-space** (route i), deliberately off
the §12.8 readout confound, precisely so the EP validation does not inherit the
readout bottleneck (`EP_ENGINE_PORT_SPEC_2026-07-05.md:369-378`) [DESIGN].

---

## 8.8 The honest-negatives ledger (first-class content)

The paper's credibility is built here. Each of the following is a frozen refutation
or null, with its artifact cited. They are load-bearing: they close doors that
would otherwise waste a new researcher's time, and several of them *redirect* the
program rather than merely embarrassing it.

**N-1 — capital-max z=4 is REFUTED (2026-07-06).** The conjecture that the $z=4$
diamond coordination *maximizes* the coherence-capital functional
$\hat{\mathcal C} = I_\phi\cdot\rho$ is **FAIL, recorded verbatim**
(`Z4_KEYSTONE_VERDICT_2026-07-06.md`, full grid: 2304 cells, 16 seeds, gate commit
`b2b156b`). $\hat{\mathcal C}$ is **monotone-increasing in $z$** (sign
$\partial\hat{\mathcal C}/\partial z = +1$ at every step) — there is *no interior
maximum*; the maximizer is $z\to\infty$. z=4 loses to bcc ($z=8$) by ~100σ
(mean $\hat{\mathcal C}$: diamond 0.089 ≪ bcc 0.311) [MEASURED, REFUTED]. **What
survives:** the *structural* $z=4$ (the $z\ge d+1$ floor + saturation +
codim-2 + simplex equiangularity) is kernel-proven and UNTOUCHED — it was never a
capital claim. The live-but-untested reframing is $z=4$ as an *active-constraint
boundary* of coherence ascent, not an interior optimum. Do not re-propose
capital-maximization as the z=4 selector.

**N-2 — the readout intervention was NOT clean (SUBSTRATE-NOT-READOUT downgraded to
HYPOTHESIS).** The "readout is the bottleneck, confirmed by intervention" claim was
measured on the stripped/ORDERED substrate and is **downgraded to HYPOTHESIS**; the
only settled link is `learned-K → criticality`
(`LIVING_MIND_MASTER_HANDOFF.md:2171-2178`) [REFUTED as *confirmed*]. See §8.5.

**N-3 — the "L1 is the mind" thesis has no clean empirical support yet.** exp96
("pure lattice 99.8%") is an **ARTIFACT** — its coupling matrix was fully symmetric
(no causal mask; position $t$ absorbs $t{+}1$'s embedding before readout) *and* it
evaluated on a subset of the training data; LT-31 (Minimal-L0 Sufficiency) is
therefore **UNTESTED, not VALIDATED**. EXP-103 ("L1 contributes 32.7% without
backprop") is **CONFOUNDED** — the L1 arm exclusively carried an online B_succ
frequency accumulator (within-batch leak), PPL measured on the moving stream with
no held-out set (`LIVING_MIND_MASTER_HANDOFF.md:2449-2452`) [REFUTED as tests]. The
thesis is *not refuted* — it was never cleanly tested. This is the honest ground the
V14 campaign is built to change.

**N-4 — field-style meaning injection into L1 is NULL.** Wiring L1's additive
listen drive to L0's meaning manifold adds no decodable content over token-hash or a
random-L0 control, at criticality-preserving strength — and the
criticality/injection tension is source-independent
(`LIVING_MIND_MASTER_HANDOFF.md:2363-2377`) [MEASURED, NULL]. Positive inference:
influence must be COUPLING-style, not FIELD-style (§8.4). Do not try to inject
meaning as an external field.

**N-5 — harmonic-sector memory (winding as durable memory) is REFUTED.** Restoring
ω to open a harmonic-circulation memory gives a **chaotic Lyapunov explosion**
(window $M_a$ up to $3\times10^{39}$; monodromy modulus ≥ 1.15), not an orderly
limit cycle; **no harmonic memory was found**
(`OMEGA_VEHICLE_TEST_2026-07-04.md:19-53`) [MEASURED, REFUTED]. The *diagnosis*
(an ω≠0 NESS sector exists) PASSES; the *memory* claim does not. This scopes the
winding readout (§8.5) to a diagnostic, not a proven memory carrier.

**N-6 — finite-T basin credit does not resurrect (NULL-noresurrect).** Turning on
finite-T Langevin noise does not produce a resolvable cross-block temporal credit
signal above the T=0 E1-null floor: the point-estimate rises but the *mean* is
FD-consistent with zero — nothing resolvably there to read
(`BASIN_CREDIT_T_2026-07-04.md:18-27`) [MEASURED, NULL]. The temporal-carry gap is
real and does not close by heating the substrate.

**N-7 — routing / "does the substrate do attention's computation" is REFUTED for the
fixed-K substrate (twice).** The routing rig (content-addressed associative recall,
memory-dissociated 2×2) is the decisive test of whether L1 routes like attention. Its
verdict has since **landed**, from two independent instruments: **ROUTING-FAILS** —
the interaction isolator is `+0.015 ≪ 0.225` margin, no operating point clears it
(`7560544`) — and **SUBSTRATE-NOT-READOUT** — the richest structured readout
(winding/PLM/Fiedler) is `0.155 < 0.15`-margin over the flat MLP, so the routing
signal is *not in the representation* (`9b9b6d9`). Both are robust to leave-one-seed-out
(`ROUTING_EXPERIMENT_PREREG_2026-07-05.md §5`; Part 6; Part 10 N2/N3) [MEASURED,
REFUTED ×2]. The fixed-K, symmetric-cosine Kuramoto substrate at criticality REMEMBERS
but does NOT content-route; routing needs a substrate-level mechanism the fixed graph
does not supply (the resonance / static-gauge / fast-weight frontier, §11.2, IN-FLIGHT).

**N-8 — Wilson-holonomy compression is DEAD.** The fiber-bundle §15.2 program
tested all three Wilson-holonomy compression variants and **all failed** — variant
C (joint $W_O+W_Q$) catastrophic at every rank (`MEMORY.md` reference_wilson_closed)
[REFUTED]. Do not propose Wilson holonomy compression again.

**N-9 — the meaning carve-out (scope boundary, not a bug).** The physics founds
**how** the mind learns (the EP gradient, the edge memory), **not what it means.**
Meaning enters only through the data the loss is computed against, and the default
input wire destroys it (the golden-ratio hash; this L0's synonym cos-gap −0.006 vs
MiniLM +0.039). A perfect learning rule on a meaning-blind input learns surface, not
semantics (`V14_LANGUAGE_CAMPAIGN_2026-07-05.md:229`; §8.2) [MEASURED constraint].
This is the boundary the program lives inside; content-selectable deployment needs a
semantic operator (the M-1 distributed-drive map) the loop does not yet have
(`LIVING_MIND_MASTER_HANDOFF.md:2470-2477`) [SPEC/OPEN].

---

*Part 8 sits above Part 9 (the build guide), which turns this architecture into a
reproducible construction: the canonical quantities, the EP config and its parity
gate, the fast-settle recipe, the measured throughput, and the failure-mode lore.
Every `file:line` and commit above was read against the working tree this session;
every number carries its provenance; the negatives are reported as verbatim as the
wins.*
