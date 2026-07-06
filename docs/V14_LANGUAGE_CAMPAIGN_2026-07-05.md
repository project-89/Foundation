# V14 LANGUAGE CAMPAIGN — the master plan for a rich language model built on the coherence physics, validated in practice (2026-07-05)

*The one document that sequences the week's certified physics into an engine-scale, backprop-free
language model — and says honestly where it can die. This is a strategy document. It carries the
physics-side honesty discipline verbatim: every claim is tiered, load-bearing numbers are cited to
`file:line` and were read this session, nothing is rounded up, and every phase has a **frozen GO/NO-GO
metric committed BEFORE the phase starts**. No git commit is performed by this session.*

**The strategic thesis, stated so it is falsifiable.** The program has spent months finding that its
substrate is *alive but not influencing* (the readout is the chronic killer, §12.8 of the parent
handoff). The 2026-07 arc changed the ground under that problem: it turned the learning rule into a
**kernel-certified exact gradient** (`FiniteTempEP`), located the substrate's memory in a **certified
power-law phase** (`EDGE_MEMORY_V2`), and proved the homeostat that holds it there is a **constrained
ascent to the BKT edge** (Edge Law). The campaign is the disciplined attempt to carry those three
certified results into the Rust engine and out to a rich language model — with the gates set so that
each of the three known killers **redirects the program rather than sinking it.**

---

## Tier legend (used everywhere; two failure modes, kept distinct)

| tier | meaning |
|---|---|
| **PROVEN** | Lean-kernel (blessed-three axioms, no `sorry`) OR paper-level theorem — annotated which |
| **MEASURED** | benchmarked/observed on a named machine (M1 Max unless stated); scale stated |
| **DERIVED** | algorithmic consequence of a proven/measured result; no new experiment |
| **DESIGN** | a design choice, frozen where it gates a verdict |
| **SPEC** | designed but NOT yet built — the remaining work |
| **ASPIRATIONAL** | the north star; explicitly not a deliverable |
| **OPEN** | a named research gap with no answer yet |

**The two enemies (ops discipline, distinct from physics):** *fast-but-wrong* (speed that silently
breaks learning — bias exceeds the certificate) and *optimistic projection* (numbers that will not
hold). Both are held off by the same rule, stated once and binding the whole document: **a settle may
go faster only if its truncation bias stays under the `EP_BOUNDS` certificate; symmetric ±β nudging is
mandatory** (`EP_BOUNDS_2026-07-03.md:238,241` — one-sided from an unsettled start collapses to
cos ≈ 0.006). Funder-facing and self-facing numbers obey the same freeze: MEASURED or loudly-PROJECTED,
never rounded up.

---

# 1. INVENTORY (honest) — what the engine HAS, what the physics REPLACES, what is UNBUILT

## 1.1 What the engine ALREADY has at scale

The Rust engine (`lattice_engine/`, L0 transformer transducer + L1 living lattice + Flash + Mouth/Bridge)
is a real, run-at-scale artifact. What is genuinely built and has been exercised:

| capability | what it is | status | source |
|---|---|---|---|
| **L0 token cortex** | growing coherence transformer, sparse z=4 diamond attention, grown-from-seed heads/channels/layers | **MEASURED** (v13b ran 8-layer, 48 max heads) | `ENGINEERING_SPEC.md:209-320`; v13b handoff |
| **L1 living lattice** | growable scatter lattice, node/edge neurogenesis+apoptosis under CLR, cap **100K** nodes | **MEASURED** (v13b growable SBM L1, cap 100K) | `ENGINEERING_SPEC.md:761-817` |
| **A9′ metastable controller** | 3-phase CONSOLIDATE/NOISE/ANNEAL cycling; noise-as-computation; D_low/D_high per-head from spectral topology | **MEASURED** (in-engine `a9.rs`) | `ENGINEERING_SPEC.md:376-451` |
| **CLR bulk learning** | `K̇ = η·c·R₀(K) − 2ηλK`, per head/channel/layer/edge | **MEASURED** (kernel-certified as a flow) | `ENGINEERING_SPEC.md:104-120`; `CLR.lean:26-44` |
| **Flash archive** | topology-invariant key→value episodic memory; v13b ran **10M** entries | **MEASURED** | `ENGINEERING_SPEC.md:555-638` |
| **B_succ / trajectory memory** | successor-token logit steering (the "Speak" channel) | **MEASURED** (100% rescue on L0 failures, +35.5% over gauge) | `ENGINEERING_SPEC.md:452-490` |
| **Fiedler / spectral machinery** | λ₂, weighted Fiedler vector, per-window Hessian eigendecomp | **MEASURED** (`spectral.rs:334,465`) | `THROUGHPUT_BENCH_2026-07-05.md:118-120` |
| **Kuramoto settle kernel** | Euler–Maruyama, z=4 sparse, candle-free hot path | **MEASURED: 29–47 M osc-upd/s single-thread, up to 106 M @ 10-thread** | `THROUGHPUT_BENCH_2026-07-05.md:83-85` |
| **KV compression (clr_optimize)** | 85% KV savings, ΔLoss = −0.002, 7 model families | **MEASURED as a tool** | `OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:57-58` |
| **Data pipelines** | AutoMath / TinyStories / SQuAD ingestion + eval harness (L0_only vs L0_mouth arms) | **MEASURED** | parent `§12.3`, `§12.7` |

**Honest read of "at scale":** the engine *runs*, learns a language-model loss, grows its own
architecture, and holds L1 CRITICAL under the continual loop. What it has **never** done is demonstrate
that L1's living computation reaches behavior — the "L1 is the mind" thesis has **no clean empirical
support yet** (`LIVING_MIND_MASTER_HANDOFF.md:2452`; exp96 withdrawn as an artifact `:2450`, EXP-103
confounded `:2451`). The engine is a validated *coherence* engine with a **chronic readout gap** and,
per the physics-gap review, **no semantic operator in its default loop** (the input wire is a
meaning-destroying golden-ratio hash; `LIVING_MIND_MASTER_HANDOFF.md:2458-2482`, gaps M-1…M-10).

## 1.2 What the week's physics REPLACES (the upgrades that migrate in)

The 2026-07 arc does not add features — it **replaces three ad-hoc mechanisms with certified ones**:

| the engine's old mechanism | the certified replacement | tier of the replacement |
|---|---|---|
| **The learning rule.** CLR is free-phase-only coherence ascent (orthogonal to the task, exp17 corr 0.095, p 0.46). The Dec-18 "CLR replaces backprop" rule is greedy zeroth-order proposal descent (≤1 bit/probe, O(d) probes/gradient). | **Equilibrium Propagation.** Two clamped settles (free + ±β nudge) → the **exact** loss gradient at each edge, local, no backprop. `FiniteTempEP.lean` kernel-certifies `∂_K⟨L⟩_free = −∂_λ\|₀⟨∂_K u⟩_nudged`. The EP update is contrastive-Hebbian in `cos Δθ` — the CLR's own drive, evaluated contrastively. | **PROVEN** (kernel: `EP_GAP_LEDGER_2026-07-03.md:47`; paper: `EP_KURAMOTO_2026-07-02.md:146-188`) + **MEASURED** (toy cos 0.99999995, `EP_KURAMOTO_2026-07-02.md:32`) |
| **The operating point.** A9′'s "metastable band" was a designed heuristic; *where* the loop rests was anthropic ("we observe α at criticality"). | **The homeostat-held edge.** The Edge Law derives that A9′'s rest point is a **boundary optimum on the BKT line** β=K/D=2/π (constrained ascent, μ = +0.1192η > 0), and that the substrate's memory lives in the QLRO **power-law phase** at that edge (`EDGE_MEMORY_V2` CONFIRMED). A9′ is the **bang-bang primal-dual controller** riding that active constraint. | **PROVEN statics** (kernel `BandEdge.lean`; `EDGE_LAW_PINNING_2026-07-04.md:240-263`) + **MEASURED** (`EDGE_MEMORY_V2_VERDICT_2026-07-05.md`); **dynamics half (T-PD) OPEN** |
| **Uncertified settles.** The engine runs L1 at a fixed 4–50-substep budget, never settled, no accuracy bound. | **Certified / fast-certified settle.** Bounded-depth EP gives a **known** bias `\|EP_N − EP_∞\| ≤ C·e^{−μτN}` at fixed N; Fiedler-deflation + bounded-depth turn the critical-slowing wall (N* = 2413→13031) into a **state-independent ~756-step (aggressive 240) settle**. | **PROVEN-local** (bias bound) + **DERIVED** (deflation) + **MEASURED** wall (`THROUGHPUT_BENCH_2026-07-05.md:22-40`) |

Two hard rules ship *with* these replacements, non-negotiable:
- **BAND_INTERSECTION rule:** EP measurement runs **only in cold A9′ phases** (CONSOLIDATE/ANNEAL,
  β_th ≥ ~2·β_crit). **D_noise = 1.5 never hosts an EP measurement** — it maps outside the EP-viability
  band (`BAND_INTERSECTION_2026-07-04.md:9-17,251-252`). Criticality (K-side) and EP-viability (D-side)
  are orthogonal axes; A9′ time-multiplexes D at fixed K, so gradient learning happens cold and escape
  happens hot — the architecture already implements the resolution.
- **K-symmetry guard:** the α_inter<1 / k_eff force trap (`EP_GAP_LEDGER_2026-07-03.md` Appendix A,
  `parallel.rs:4471-4487`) desymmetrizes the *force* while stored K stays symmetric. The reciprocity
  check (`assert α_inter==1 ∧ gauge.none ∧ ¬k_succ`; `\|k_eff(e)−k_eff(rev[e])\|<ε`) **must ship with
  the first EP-on-L1 experiment**.

## 1.3 What is UNBUILT (the SPEC surface the campaign builds)

| unbuilt item | why it matters | tier |
|---|---|---|
| **EP nudged-phase in Rust** | the whole E-track. The toy has it (numpy); the engine settling machinery lacks a settle-mode, an ω=0/rotating-frame probe, and the two-phase contrast wired to the eligibility trace. 8-item gap list is enumerated. | **SPEC** (`EP_KURAMOTO_2026-07-02.md:405-455`, items 1–8) |
| **The winding readout** | the chronic killer. The deployed readout is a **2-layer MLP on `last_phase_delta`** that discards PLM/winding/holonomy; "richer readout reading L1 PLM/cluster/winding" was proposed 2026-06-01 and **never built** (`LIVING_MIND_MASTER_HANDOFF.md:2186-2195`, §12.8 sub-direction 1). | **SPEC** |
| **The routing / memory-control arm** | tests whether the substrate does attention's *computation* (content-based associative recall), memory dissociated. Rig exists; the §11 memory-control task + interaction adjudicator are the required remaining build. | **SPEC** (`ROUTING_EXPERIMENT_PREREG_2026-07-05.md:439-442`) |
| **Fast-settle wired into the loop** | Fiedler machinery is computed but deflation is **not wired into the settle loop**; the certified settle is not yet ported off numpy to Rust. This is the Tier-0 shared build (§4). | **SPEC** (`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:197,342-347`) |
| **M-1 similarity-preserving distributed input map** | the root semantic gap: under the golden-ratio hash, synonyms never co-activate, so CLR/EP have nothing meaningful to bind. Content-selectable deployment needs it. | **SPEC / OPEN** (`LIVING_MIND_MASTER_HANDOFF.md:2470-2477`) |
| **The temporal-credit mechanism** | branch-4: EP's local rule does not deliver cross-block temporal credit. Options named (isolate-recurrence / temporal-EP / eligibility-hybrid), none chosen. | **OPEN** (`EP_VEHICLE_VERDICT_2026-07-04.md:95-108`) |

---

# 2. THE PHASED LADDER (pre-registered gates between phases)

**Gate discipline (the load-bearing feature of the whole plan).** Each phase's GO/NO-GO metric is
**frozen and git-committed BEFORE the phase's verdict run**, both-way (a NULL is a result; a NULL
redirects, it does not embarrass). This mirrors the parent program's own conclusion that *the ladder is
sound because of its gating discipline, not because the substrate thesis is established*
(`LIVING_MIND_MASTER_HANDOFF.md:2443`). The four phases are sequenced so the three known killers
(readout / RC ceiling / temporal credit) each hit a gate that redirects.

```
   PHASE 1 ───► PHASE 2 ───► PHASE 3 (rung ladder) ───► PHASE 4 (v14 foundational)
   EP-port      readout      scaling curve              rich-language attempt
     │            │            │                          │
     └── fast-settle (Tier-0) shared by all ──┐          │
                    └────► PI DEMO (S0) forks here (parallel funding PoC, §4)
```

## PHASE 1 — THE EP-PORT (E-track)

**Build.** Port FiniteTempEP into the Rust L1: the 8 gap-list items — settle-mode (‖drift‖_∞ < tol,
noise off), the nudge (= the canonical drive `β·sin(θ*−θ)` pointed at the target — no new force channel),
ω=0 / rotating frame during probes, K-symmetry verified, the two-phase `cos Δθ` contrast wired to the
existing eligibility trace (`clr.rs:83-84`), phase-coded targets, and the noise choice (anneal-to-cold
or thermal covariance) (`EP_KURAMOTO_2026-07-02.md:405-455`). Ship the K-symmetry guard and the
coherence-gate (E1 cert, `coherence_gate.py`) as runtime assertions; gate every EP measurement on the
A9′ cold-phase flag.

**FROZEN GATE (committed before the run): EP-ON-ENGINE MATCHES THE PYTHON VEHICLE PHYSICS.**
On the engine's own settled states, run the toy's β-sweep-vs-finite-difference protocol:
- **cos parity:** `cos(ĝ_EP_engine, ĝ_finite-difference) → 1` as β→0 (target ≥ 0.999 at the certified
  β), matching the toy's cos = 0.99999995 and the vehicle's cos = 1.0 to 10 digits
  (`EP_VEHICLE_VERDICT_2026-07-04.md:53`);
- **descent parity:** an EP-trained small Rust lattice descends the task cost, and a magnitude-matched
  random-sign control stays flat (the toy's −92.7% vs +2.6%, `EP_KURAMOTO_2026-07-02.md:374-388`);
- **error scaling:** one-sided rel-err ∝ β, symmetric ∝ β² (`EP_KURAMOTO_2026-07-02.md:350-364`).

**Both-way falsifier (a publishable negative if it fires):** if cos-sim does **not** approach 1 as β→0
on the engine's settled states, the engine's settling violates one of E1–E4 in a way the recon missed —
that is itself a result about "the engine as an energy-based model," not a failure of the plan
(`EP_KURAMOTO_2026-07-02.md:457-461`). NO-GO ⇒ diagnose which hypothesis breaks (ω≠0, K-asymmetry,
non-isolated minimum) before spending Phase-2 effort.

**Status of ingredients:** the theorem is **PROVEN** (kernel + paper), the toy is **MEASURED**, the
nudge/settle/trace ports are **SPEC**, the guard and coherence-gate are **BUILT** (as toy modules,
`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:93-96`).

## PHASE 2 — THE READOUT (R-track)

**Build.** The §12.8 winding/PLM readout: decode L1's PLM-cluster membership / winding (π₁ circulation) /
holonomy as the memory carrier, feeding a readout as expressive as the substrate's computation — in
place of the thin `last_phase_delta` MLP. Run it on the **live full-loop frozen-weights** vehicle, not
`generate_metal`'s stripped/ORDERED path (which collapses to spread≈0 and produced the discredited
"confirmed by intervention" reading; `LIVING_MIND_MASTER_HANDOFF.md:2171-2178,2277-2291`).

**FROZEN GATE: THE WINDING READOUT BEATS THE `last_phase_delta` MLP ON HELD-OUT.** This is the §12.8
hypothesis, finally tested head-to-head. Measure the substrate's **marginal** contribution
(`L0_mouth − L0_only`) against a common base, in a regime where the mouth is net-positive (the §12.7
floor effect limits dynamic range — pick a horizon/corpus where the readout's contribution is
measurable; `LIVING_MIND_MASTER_HANDOFF.md:2245-2250`). Decodability-probe discipline: measure the
intermediate (state divergence), not just the output null.
- **GO (readout was the bottleneck):** winding readout widens the marginal gap materially over the MLP
  on held-out ⇒ the chronic killer is beaten; promote toward canon; Phase 3 runs on the winding readout.
- **NO-GO (readout was NOT the bottleneck):** winding ≤ MLP ⇒ the readout was never the binding
  constraint — **redirect to the input side** (M-1 distributed drive + manifold Flash key; the KEY-side
  retrieval already works 15× above chance, `LIVING_MIND_MASTER_HANDOFF.md:2409`). This is the exact
  fork the 2026-06 arc left open ("both L0→L1 wires route surface not meaning"); a readout NO-GO makes
  the input map the highest-leverage move instead.

**Status:** the winding readout is **SPEC** (`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:112-115`); the three
existing readout prototypes (nearest-code / ridge / EP-learned) are **BUILT** and serve as the baselines.

## PHASE 3 — THE SCALING CURVE (the graded language-primitive ladder)

**The curve IS the deliverable.** Not a single benchmark — a ladder of language primitives, each rung a
**pre-registered scaling point** (accuracy vs lattice size vs data-tokens), so the *shape* of
acc(N_lattice, D_data) at each primitive is the result. Rungs escalate in temporal/compositional demand;
each is gated, each null redirects.

| rung | primitive | the pre-registered test | GO metric | detecting the ceiling |
|---|---|---|---|---|
| **R-a** | **content-binding / routing** | the routing rig (content-addressed associative recall, memory-dissociated) | **ROUTING-AT-CRITICALITY**: critical arm beats chance, peaks vs ordered+disordered, `ROUTING > MEM_MATCHED_MARGIN` (interaction), approaches the attention baseline | **PARTIAL** = short-range only (RC range ceiling) → escalate to learned-K |
| **R-b** | **composition** | WS3 / R3-lite: unstored multi-hop A→C, critical vs degree-matched-shuffle arm | substrate COMPOSES: acc(A→C) above the memory-only + shuffle controls | ROUTING-FLAT / no-compose → substrate is retrieval-only |
| **R-c** | **recursion** | nested/deeper multi-hop; depth-graded | acc holds as recursion depth grows with N_lattice | acc decays with depth at fixed N → depth ceiling |
| **R-d** | **TinyStories** | real narrow-vocab corpus; PPL + held-out continuation | PPL beats matched n-gram/transformer control on held-out (NOT the moving stream — exp96/EXP-103 leak lesson) | PPL plateaus vs N_lattice → scale ceiling |
| **R-e** | **richer corpus** | broader vocabulary; the L0→L1 semantic wire (M-1) engaged | acc/PPL scales with N_lattice AND D_data on the pre-registered curve | plateau independent of N → fixed-kernel ceiling (→ Phase 4 falsifier) |

Each rung is **committed blind** (observable + verdict rule frozen before the run), on the CLEAN_RIG
standard (`LIVING_MIND_MASTER_HANDOFF.md:2447`): causal mask, held-out set, n-gram/transformer controls,
memory-dissociation. R-a and R-b are already prereg'd (`ROUTING_EXPERIMENT_PREREG_2026-07-05.md`; WS3 in
the Adjudication Program `:2454`). R-a's smoke passes the anti-cheat hard gate; the verdict is **SPEC**
pending the §11 memory-control build.

## PHASE 4 — v14 FOUNDATIONAL (the rich-language-model attempt)

**The run.** A full EP-native, criticality-held foundational run at engine scale: growable L1 toward the
100K cap, KV-compressed transformer L0 wired in for real vocabulary, EP-continual learning in the cold
A9′ phases, the winding readout, fast-certified settles. This is the v13b successor — with v13b's
divergence lessons applied (K_fast/K_slow corruption guards, grad-spike-skip, the LR-schedule fix; the
v13b run died at step 144550 with K_fast=3.0 corruption, `MEMORY.md` v13b-divergence).

**FROZEN PRE-REGISTRATION with both-way falsifiers — including the honest one.** The v14 prereg commits,
before launch, the acceptance criteria (language competence, continual-learning, criticality-sustained)
AND the falsifiers:
- **falsifier (down):** EP-native run fails to beat the BPTT-oracle / a matched transformer on held-out
  language ⇒ the temporal-credit gap (branch 4) binds at scale.
- **falsifier (honest redirect):** **the RC / fixed-kernel ceiling shows up at rung X.** If accuracy
  plateaus in a way the T-MEM N3 ceiling predicts (a *fixed* critical kernel maximizes memory horizon
  but **cannot task-select** its temporal features; Dambre conservation, total capacity = N,
  `TMEM_CAPACITY_2026-07-05.md:270-294`), that is **not a sink** — it is the finding that **the temporal
  side needs trained recurrence** (move the kernel = train the medium, which leaves the fixed-reservoir
  paradigm), redirecting to the §12.8 winding-readout-as-trained-medium / temporal-EP frontier. The
  program **plans for this outcome as a result**, not a failure.

**Gated on:** Phases 1–3 GO, and the fast-settle build (else the run is compute-infeasible; see §4).

---

# 3. RISK REGISTER (honest) — the known killers, ranked, each with instrument + tripwire

| # | killer | why it kills | detecting instrument | pre-registered tripwire (redirect on fire) |
|---|---|---|---|---|
| **1** | **The readout (chronic killer).** The deployed readout is a 2-layer MLP on `last_phase_delta` that discards PLM/winding; a thin blind wire on a rich substrate. It has capped the substrate's marginal contribution for the whole program (0.510 win rates, ~10% PPL). | A rich substrate's computation cannot reach behavior through a low-rank phase summary. History: proposed 2026-06-01, **never built**. | **Phase-2 gate**: winding-vs-MLP held-out marginal-contribution comparison, on the live full-loop (not the stripped path), measuring the intermediate. `LIVING_MIND_MASTER_HANDOFF.md:2186-2195`. | winding ≤ MLP on held-out ⇒ readout was NOT the bottleneck ⇒ **redirect to the input map (M-1) + manifold Flash key** (KEY-side already 15× chance). |
| **2** | **The RC expressivity ceiling.** A fixed critical kernel maximizes memory *horizon* but the temporal-feature family is fixed by the medium; a linear/local readout cannot realize input-dependent time constants. Total capacity is conserved (= N). | Language needs task-selected temporal features (induction, binding, long-range coreference). Reallocation ≠ manufacture. | **T-MEM N3 ceiling** (`TMEM_CAPACITY_2026-07-05.md:270-294`); the **routing PARTIAL branch** (short-range only, `ROUTING_EXPERIMENT_PREREG_2026-07-05.md:314`); the **Phase-3 scaling curve plateau** independent of N. | acc plateaus at rung X with a range/expressivity signature ⇒ **the temporal side needs a TRAINED medium** (move the kernel); this is the Phase-4 honest falsifier — **redirects, does not sink**. |
| **3** | **The temporal-credit gap (branch 4, freshly MEASURED).** EP's local equilibrium estimator delivers the *within-block* gradient exactly (cos=1.0) but **not** the cross-block temporal credit BPTT gets. On the recurrent vehicle EP underperformed the BPTT oracle (0.637 vs 0.720), deficit carry-localized. | Language is deeply temporal; the carry IS the streaming/memory mechanism. The bridge test showed the smooth cross-block gradient is exponentially negligible; the real carry is a **discrete basin flip** (π₀), not a smooth gradient. | **EP-vs-BPTT gap** on streaming (`EP_VEHICLE_VERDICT_2026-07-04.md:8-9`); the **critical-carry verdict** (does holding at the edge close it?). | critical-carry lands **B_GAP_WIDENS** (`ratio ≤ 0.82` or `gap ≥ 0.12`) ⇒ the edge does not rescue EP ⇒ **temporal side needs trained recurrence** (temporal-EP / eligibility-hybrid). **Current status: AMBIGUOUS** (ratio 0.900, gap 0.058, seed-flip; `OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:264-269`) — needs fast-settle to afford more seeds/full shape. |
| **4** | **Critical-slowing compute at scale.** At the QLRO edge (the memory-bearing operating point) μ_min→0, so the certified settle depth N* explodes: **2413 → 13031** measured. Every window pays it. | The very operating point that gives divergent memory horizon is the one whose digital emulation is most expensive. | **N\* recert loop** (`ep_vehicle.py:404-427`); the **throughput bench** (`THROUGHPUT_BENCH_2026-07-05.md:113-134`). | **MITIGATED, quantified:** Fiedler deflation (soft mode is low-rank, 2 modes; λ₃≈0.5 stable) + bounded-depth EP → **state-independent ~756 (aggressive 240) steps, 17× lever** (`THROUGHPUT_BENCH_2026-07-05.md:137-173`). Tripwire: if λ₃ collapses with μ_min (deflation fails) ⇒ the low-rank assumption is wrong — **MEASURE λ_next/λ_soft first** before trusting the projection. |
| **5** | **The meaning carve-out.** The physics founds **HOW** the mind learns (EP gradient, edge memory), **NOT WHAT it means.** Meaning enters only through the data the loss is computed against, and the default input wire destroys it (golden-ratio hash; this L0 carries essentially no paraphrase-invariant meaning: synonym cos-gap −0.006 vs MiniLM +0.039). | A perfect learning rule on a meaning-blind input learns surface, not semantics. Content-selectable deployment needs a semantic operator the loop does not have. | **Routing content-binding rung** (R-a); the **M-1 distributed-drive fair test**; the **L0 synonym cos-gap probe** (`LIVING_MIND_MASTER_HANDOFF.md:2228-2243,2476`). | routing FAILS OR L0 carries no invariant meaning ⇒ **meaning must be LEARNED by the substrate (R2/R3) or come from a stronger L0** — the bisected-dream fork (`LIVING_MIND_MASTER_HANDOFF.md:2456`): ship infinite-context-for-KNOWLEDGE (meaning-keyed archive, validated) while the reasons-half is decided. |
| **6** | **Scale-transfer of the bench physics.** Every certified 2026-07 result is **toy-scale**: EP theorem N=20, the vehicles N=32–116, band-intersection per-bond↔per-node ambiguity ~16×. None is engine-scale, none is language. | Toy validity need not survive the sparse z=4 diamond at N=10³–10⁵, ω≠0 running dynamics, heterogeneous K. | **Phase-1 gate** (engine parity); the **band-intersection caveats ledger** (`BAND_INTERSECTION_2026-07-04.md:271-305`). | Phase-1 engine cos-sim fails to approach 1 ⇒ E1–E4 violated at scale ⇒ diagnose (ω, K-symmetry, isolated-minimum) — a publishable negative, and a hard stop before Phase 2/4 effort. |
| **7** | **K-symmetry violation (the α_inter/k_eff force trap).** EP is valid only for symmetric coupling; L1's K is symmetric-in-practice-but-violable. α_inter<1 desymmetrizes the *force* (`k_eff`) while every stored-K check passes — a silent, subtle break. | An asymmetric force exits the energy-based setting; the vector-field EP generalization only approximates the gradient with bias ∝ asymmetry. | The **reciprocity check** (`EP_GAP_LEDGER_2026-07-03.md:213-217`; `debug_assert` at `parallel.rs:4487`). | `\|k_eff(e) − k_eff(rev[e])\| > ε` ⇒ abort the EP measurement (config gate: α_inter==1, gauge none, k_succ off). Ships **with** the first EP-on-L1 run, not after. |

**Ranking rationale.** #1–#2 are the *chronic* killers (they have blocked the program before and are
structural). #3 is the *freshly measured* killer (branch-4, this week). #4 is *mitigated and quantified*
(the strongest part of the story: the wall is the value proposition of going analog). #5 is the *scope
boundary* (honest carve-out, not a bug). #6–#7 are *port hygiene* (real, cheap to detect, must ship
with the code). Every tripwire redirects; none is a dead end — that is the design.

---

# 4. COMPUTE + SEQUENCING (tiered; the dependency graph; where the Pi forks)

## 4.1 What runs on this Mac (M1 Max) vs what needs bigger

| workload | machine | tier | evidence |
|---|---|---|---|
| All toy vehicles (ep_vehicle, critical_carry, routing, edge_memory_v2, tmem) — numpy | **this Mac** | MEASURED | ep-vehicle 9740 s; critical-carry 4.94 h; routing grid ~2.8 h; tmem 58.7 s |
| Rust settle kernel, L0/L1 engine (candle-free hot path) | **this Mac** | MEASURED | 29–47 M osc-upd/s ST, 106 M @ 10-thread (`THROUGHPUT_BENCH_2026-07-05.md:83-85`) |
| **Phase 1** EP-port + gate (small Rust lattice, β-sweep) | **this Mac** | SPEC→MEASURED | toy protocol is cheap; engine kernel is fast |
| **Phase 2** winding readout (live full-loop frozen-weights) | **this Mac** | SPEC | frozen-weights, no training; settle-bound (fast-settle helps) |
| **Phase 3** R-a/R-b/R-c (routing, composition, recursion) | **this Mac** | SPEC | settle-bound; fast-settle makes the grids affordable |
| **Phase 3** R-d/R-e (TinyStories, richer corpus) | **Mac (small) → bigger (scale points)** | SPEC | early scaling points on Mac; upper N_lattice on cloud |
| **Phase 4** v14 foundational (10⁴–10⁵ L1, real vocab, full run) | **BIGGER (A100/cloud)** | SPEC | v13b ran on cloud (`scripts/cloud/`); multi-day |
| RAM for L1 | **not the constraint** — 8 GB Pi holds 83–194 M oscillators | MEASURED | `THROUGHPUT_BENCH_2026-07-05.md:225-247` |

The binding constraint everywhere is **settle-depth (compute)**, not memory. That is exactly what the
Tier-0 fast-settle build attacks.

## 4.2 The dependency graph (what blocks what)

```
        ┌──────────────────────────────────────────────┐
 TIER-0 │  FAST-SETTLE BUILD (the shared rate-limiter)  │
        │  = Fiedler deflation wired into the settle    │
        │    (grounded soft eigenvector; engine λ₂ as   │
        │     warm-start) + bounded-depth EP + Rust     │
        │     port of the certified settle              │
        └───────┬───────────────┬──────────────┬───────┘
                │               │              │
        ┌───────▼──────┐ ┌──────▼───────┐ ┌───▼────────────┐
        │ PI DEMO (S0) │ │ Phase-1 EP   │ │ resolves the   │
        │ funding PoC  │ │ port + gate  │ │ AMBIGUOUS      │
        │ (forks here) │ │              │ │ critical-carry │
        └──────────────┘ └──────┬───────┘ │ + routing grid │
                                │          └────────────────┘
                         ┌──────▼───────┐
                         │ Phase-2      │  K-symmetry guard + coherence
                         │ readout gate │  gate ride ALONG the EP port
                         └──────┬───────┘
                         ┌──────▼───────┐
                         │ Phase-3 rungs│  R-a→R-b→R-c→R-d→R-e
                         └──────┬───────┘  (each a prereg'd scaling point)
                         ┌──────▼───────┐
                         │ Phase-4 v14  │  gated on 1–3 GO + fast-settle
                         └──────────────┘
```

**The fast-settle build is Tier-0** because it unblocks four things at once
(`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:257-279`): the Pi demo (makes it real-time), Phase-1 (makes EP
probes affordable), the AMBIGUOUS critical-carry verdict (more seeds/full shape), and the routing grid
(EP-readout loop is the dominant cost). One build, four payoffs — the strategic core.

## 4.3 Where the Pi demo forks off the main line

The **Pi demo (S0)** is the funding proof-of-concept: *backprop-free continual language learning, in
real time, on an $80 Raspberry Pi 5*. It **forks off the main line after Phase 1 + fast-settle** — it
needs the EP within-block learner + N* certificate + leak certificate + **nearest/EP readout** (all
DEMO-READY today), plus the two SPEC builds (Fiedler deflation wired + Rust integration). It does **NOT**
need Phase 2's winding readout, Phase 3's scaling curve, or Phase 4. So it is a **parallel deliverable**,
not a prerequisite.

Honest Pi numbers (PROJECTED, conservative end quoted, never rounded up;
`THROUGHPUT_BENCH_2026-07-05.md:28-40`): **9.8–52 tok/s at N=1k**, **0.85–4.5 tok/s at N=10k** (deflated,
conservative); undeflated the same demo is 0.01–1.4 tok/s (sub-real-time). The single biggest projection
risk (per-core M1→A76 ratio 0.25–0.45, A1) is un-measured on a Pi — **the first SPEC deliverable is a Pi
micro-bench** to replace the projection with a measurement. The funding narrative is honest: the digital
demo is the **FLOOR** (worst-case hardware paying an N*-fold emulation tax); the analog resonance
substrate (S3, **ASPIRATIONAL — not in our hands**) is the CEILING that does the settle for free at the
thermodynamic speed limit (`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:283-323`).

## 4.4 The tiered build list (ranked, with gating tier)

1. **Fast-settle build** (Fiedler deflation into the settle loop, grounded soft eigenvector; Rust port).
   **SPEC, Tier-0.** First MEASURE λ_next/λ_soft to turn the DERIVED 17× into a number. Correctness gate:
   post-deflation bias under ε (`EP_BOUNDS` Bound 1), frozen both-way.
2. **EP-port + Phase-1 gate** (the 8 gap items + K-symmetry guard + coherence gate + cold-phase gating).
   **SPEC.**
3. **Pi 5 micro-bench** (replaces the PROJECTED per-core ratio with MEASURED tok/s). **SPEC.**
4. **Winding readout + Phase-2 gate** (live full-loop, marginal-contribution vs MLP). **SPEC.**
5. **Routing memory-control arm** (§11) + the R-a/R-b scaling-curve rungs. **SPEC.**
6. **Re-run critical-carry at full shape** with the fast settle (resolve AMBIGUOUS + seed-flip). **SPEC.**
7. **v14 foundational prereg + run** (gated on 1–6 GO). **SPEC / needs bigger.**
8. **Temporal-credit frontier** (isolate-the-recurrence single-block vehicle first; temporal-EP if the
   edge does not close the gap). **OPEN.**

---

## Closing frame — what makes this plan honest

Three certified assets (EP exact gradient, edge power-law memory, the constrained-ascent homeostat) meet
three known killers (readout, RC ceiling, temporal credit) on a ladder whose every rung is a
pre-registered, both-way-falsifiable gate. The strongest asset — **EP's spatial gradient is exact,
kernel-certified, no backprop** — is real and load-bearing. The freshest wound — **EP underperforms BPTT
on temporal credit (branch 4)** — is measured, localized, and given a redirect (the T-MEM reframe: the
edge supplies a divergent memory horizon *for free*; the open question is whether a *fixed* kernel
suffices or the medium must be *trained*). The chronic wound — **the readout** — finally gets its
head-to-head test in Phase 2. The plan does not promise a rich language model; it promises that each way
this can fail is instrumented, tripwired, and turned into a finding. **The deliverable is the gated
curve, not the hope.**

---

*Discipline footer: every `file:line` above was read this session across `foundation/docs/` and
`lattice_engine/docs/`. MEASURED numbers are from committed runs on the M1 Max (no Pi run exists yet;
all Pi figures are explicitly PROJECTED). PROVEN is annotated kernel-vs-paper. Nothing was rounded up.
The correctness gate (settle bias under certificate; symmetric ±β nudge) is frozen both-way. No git
commit performed by this session.*
