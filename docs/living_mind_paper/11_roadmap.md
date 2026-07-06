# Part 11 — The Roadmap

*Where the program goes next, and why each next step is a gate rather than a hope. Every phase here
carries a frozen GO/NO-GO metric or a named measurement; every fork has a both-way falsifier. The
roadmap is the forward face of the ledger (Part 10): the same discipline, pointed at the unknown.*

---

## 11.0 The shape of what remains

Three certified assets meet three known killers. The assets, all from the 2026-07 arc:

- **EP's spatial gradient is exact, kernel-certified, no backprop** (`FiniteTempEP.lean`; Part 10 W5) —
  **PROVEN-KERNEL**.
- **The substrate's memory lives in a certified power-law (QLRO) phase** (edge-memory v2; Part 10 W1) —
  **MEASURED**.
- **The homeostat that holds it there is a constrained ascent to the BKT edge** (the Edge Law; band
  hot-edge `R₀(K/D)=τ* ⟺ K/D=2/π`, `μ = +0.1192η > 0`) — **PROVEN-KERNEL** statics, dynamics half open.

The killers, all measured in Part 10:

- **the readout** (chronic: a rich substrate cannot reach behavior through a thin phase summary);
- **the RC / fixed-kernel ceiling** (a fixed critical kernel maximizes memory *horizon* but cannot
  task-select its temporal features; total capacity conserved = N);
- **the temporal-credit gap** (branch 4: EP underperforms BPTT on the carry; N4).

The roadmap sequences the assets against the killers on a ladder whose every rung is a pre-registered,
both-way-falsifiable gate. **The deliverable is the gated curve, not the hope.**

---

## 11.1 The V14 language campaign — four phases, four gates

The campaign carries the week's certified physics into the Rust engine and out to a rich language
model. Master plan: `V14_LANGUAGE_CAMPAIGN_2026-07-05.md` (staged at `ff61c62`). The engine already
*runs* at scale (v13b ran 8-layer / 48-head L0, growable L1 to a 100K cap, 10M-entry Flash) but has
**never** shown L1's living computation reaching behavior — the chronic readout gap. The four phases
replace three ad-hoc mechanisms (the learning rule → EP; the operating point → the homeostat-held edge;
uncertified settles → the fast-certified settle) and gate each known killer so it *redirects* rather
than sinks.

Two hard rules ship *with* the replacements, non-negotiable:

- **BAND_INTERSECTION rule:** an EP measurement runs ONLY in cold A9′ phases (β_th ≥ ~2·β_crit).
  `D_noise = 1.5` never hosts an EP measurement — criticality (K-side) and EP-viability (D-side) are
  orthogonal axes, and A9′ time-multiplexes D at fixed K.
- **K-symmetry guard:** the reciprocity check (`|k_eff(e) − k_eff(rev[e])| < ε`, α_inter==1, gauge
  none, k_succ off) must ship WITH the first EP-on-L1 experiment — the α_inter<1 force trap
  desymmetrizes the force while every stored-K check passes silently.

### PHASE 1 — the EP port (E-track)

**Build.** Port `FiniteTempEP` into the Rust L1: the 8 gap-list items (settle-mode, the nudge = the
canonical drive `β_n·sin(θ*−θ)` pointed at the target, ω=0/rotating frame during probes, K-symmetry
verified, the two-phase `cos Δθ` contrast wired to the eligibility trace, phase-coded targets, the
noise choice). Ship the K-symmetry guard and the coherence-gate (E1 cert) as runtime assertions.

**FROZEN GATE — EP-ON-ENGINE MATCHES THE PYTHON VEHICLE PHYSICS.** On the engine's own settled states:
`cos(ĝ_EP_engine, ĝ_finite-difference) → 1` as β_n→0 (target ≥ 0.999), matching the toy's 0.99999995
and the vehicle's 1.0; descent parity (EP-trained lattice descends, magnitude-matched random-sign stays
flat); error scaling (one-sided ∝ β_n, symmetric ∝ β_n²).

**Both-way falsifier (publishable negative):** if cos-sim does NOT approach 1 as β_n→0, the engine's
settling violates one of E1–E4 — a result about "the engine as an energy-based model," and a hard stop
before Phase-2 effort.

### PHASE 2 — the readout (R-track)

**Build.** The §12.8 winding/PLM readout: decode L1's PLM-cluster membership / winding (π₁ circulation) /
holonomy as the memory carrier, feeding a readout as expressive as the substrate's computation — in
place of the thin `last_phase_delta` MLP. Run it on the **live full-loop frozen-weights** vehicle, NOT
`generate_metal`'s stripped/ORDERED path.

**FROZEN GATE — THE WINDING READOUT BEATS THE `last_phase_delta` MLP ON HELD-OUT.** Measure the
substrate's *marginal* contribution (`L0_mouth − L0_only`) against a common base, in a regime where the
mouth is net-positive. Decodability discipline: measure the intermediate (state divergence), not just
the output null.

- **GO (readout was the bottleneck):** winding widens the marginal gap over the MLP ⇒ the chronic
  killer is beaten; Phase 3 runs on the winding readout.
- **NO-GO (readout was NOT the bottleneck):** winding ≤ MLP ⇒ **redirect to the input side** (M-1
  distributed drive + manifold Flash key; the KEY-side retrieval already works 15× above chance).

*Part 10 W7 (MEMORY_CTRL = PARTIAL) and N3 (SUBSTRATE-NOT-READOUT) pre-position this gate: for MEMORY
the features double the MLP; for ROUTING nothing is in the representation. Phase 2 tests whether the
memory half survives on the live loop.*

### PHASE 3 — the scaling curve (the graded language-primitive ladder)

**The curve IS the deliverable** — not a single benchmark but a ladder of language primitives, each rung
a pre-registered scaling point `acc(N_lattice, D_data)`, each gated, each null redirecting. On the
CLEAN_RIG standard (causal mask, held-out set, n-gram/transformer controls, memory-dissociation — the
standard bought with EXP-96/EXP-103):

| rung | primitive | GO metric | the ceiling it detects |
|---|---|---|---|
| **R-a** | content-binding / routing | ROUTING-AT-CRITICALITY: critical arm beats chance, peaks vs ordered+disordered, interaction > margin, approaches the attention baseline | PARTIAL = short-range only (RC range ceiling) → escalate to learned-K |
| **R-b** | composition | unstored multi-hop A→C above memory-only + shuffle controls | ROUTING-FLAT → retrieval-only |
| **R-c** | recursion | acc holds as depth grows with N_lattice | acc decays with depth at fixed N → depth ceiling |
| **R-d** | TinyStories | PPL beats matched n-gram/transformer on HELD-OUT (not the moving stream — the EXP-103 lesson) | PPL plateaus vs N_lattice → scale ceiling |
| **R-e** | richer corpus | acc/PPL scales with N_lattice AND D_data on the pre-registered curve | plateau independent of N → fixed-kernel ceiling |

*R-a's gate is armed by the ROUTING-FAILS baseline (Part 10 N2): the fixed-K substrate does not route,
so R-a's positive requires a substrate-level mechanism (§11.2).*

### PHASE 4 — v14 foundational (the rich-language attempt)

A full EP-native, criticality-held foundational run at engine scale — the v13b successor, with v13b's
divergence lessons applied (K_fast/K_slow corruption guards, grad-spike-skip, the LR-schedule fix; v13b
died at step 144550 with K_fast=3.0 corruption). Gated on Phases 1–3 GO **and** the fast-settle build
(else compute-infeasible).

**Frozen pre-registration with both-way falsifiers, including the honest one:**

- **falsifier (down):** EP-native fails to beat the BPTT-oracle / a matched transformer on held-out
  language ⇒ the temporal-credit gap (branch 4) binds at scale.
- **falsifier (honest redirect):** the RC / fixed-kernel ceiling shows up at rung X. A *fixed* critical
  kernel maximizes memory horizon but cannot task-select temporal features (Dambre conservation, total
  capacity = N). This is **not a sink** — it is the finding that the temporal side needs *trained
  recurrence* (move the kernel = train the medium), redirecting to the temporal-EP frontier. The program
  **plans for this outcome as a result.**

**The gate discipline is the load-bearing feature.** Each phase's GO/NO-GO is frozen and committed
BEFORE its verdict run, both-way. The ladder is sound because of its gating, not because the substrate
thesis is established — the same sentence that governs Part 10.

---

## 11.2 The routing decision tree — resonance → static gauge → fast-weight

ROUTING-FAILS (Part 10 N2) and SUBSTRATE-NOT-READOUT (N3) together establish that the fixed-K symmetric
substrate REMEMBERS but does not CONTENT-ROUTE. Routing needs a substrate-level mechanism — a way for
the graph to become a function of content, with `|K|` untouched. Three candidates are scouted
(`21614ae`), ranked, each with a both-way pre-test. The decision tree runs them in order of physical
naturalness and capacity honesty:

```
        ROUTING-FAILS (N2) + SUBSTRATE-NOT-READOUT (N3)
                          │
                          ▼
        ┌─────────────────────────────────────────────┐
        │  S1 — RESONANCE ROUTING  (the LEAD, IN-FLIGHT)│
        │  frequency/content-address channel on the    │
        │  FREE-RUNNING finite-T Kuramoto operator;     │
        │  Arnold-locking selects the matched channel   │
        │  gate a90d643 (armed, not fired)             │
        └───────────────┬─────────────────────────────┘
              LOCKS+EDGE │ frac_locked≥0.5, FTLE≤0.02   │ NO-LOCK / chaotic
                         ▼                               ▼
             RESONANCE IS THE MECHANISM      ┌───────────────────────────┐
             (routing = Arnold tongues       │  S2 — STATIC GAUGE FIELD  │
              at criticality)                │  a learned U(1)/SU(2)     │
                                             │  connection sets parallel │
                                             │  transport; query         │
                                             │  configures the link      │
                                             └──────────┬────────────────┘
                                              routes?   │ collapse-check
                                                        ▼
                                             ┌───────────────────────────┐
                                             │  S3 — FAST-WEIGHT         │
                                             │  asymmetric A_ij(t) atop  │
                                             │  slow symmetric K         │
                                             │  (attention = fast weights)│
                                             │  ⚠ CAPACITY-COMPLIANT ONLY │
                                             └───────────────────────────┘
```

**S1 — resonance routing (the lead, in-flight).** The frequency channel is injected into the
free-running finite-T noisy-Kuramoto dynamics (`θ ← θ + dt·(ω − grad_coupling(W,θ)) + √(2Ddt)·ξ`, NO
onsite anchor) — the SAME operator that certified the memory edge. The key band carries a natural-
frequency address; a query Arnold-locks the matched channel. The mechanism EXISTS on the substrate: the
`locking_sweep` exhibits a clean lock at criticality (K_int=0.90, Ω_SCALE=1.0, |ω|∈[2.5,3.5], D=0.30,
frac_locked=1.00, FTLE=−0.19 = edge, non-chaotic). The gate (`a90d643`) requires frac_locked ≥ 0.5 AND
FTLE ≤ 0.02 at critical; the chaos guard genuinely fires (positive FTLE at D=1.0), so *critical-not-
chaotic* is a real both-way certification. **A win here = resonance is the routing mechanism** and R-a
runs on it. **A null redirects to S2.**

*The referee catch that saved S1 (banked at the amendment): the original operator injected ω into the
T=0 PD-anchored settle — a contraction (FTLE≈−1.3) that damps ω and cannot sustain the running limit
cycle Arnold-locking needs (a foregone RESONANCE-FAILS by construction). Re-targeting to the free-running
operator is why the mechanism now exists. A same-value/wrong-object cousin: right value, wrong operator.*

**S2 — the static gauge field.** In lattice gauge theory the link field sets parallel transport: HOW a
value moves j→i is a dynamical field, not a fixed weight. Attention's affinity is a *connection*. The
substrate already carries a U(1) connection (`A_ij = −(θ_j − θ_i)`) and an SU(2) one (default OFF). The
routing hypothesis: a query configures the connection so transport is constructive only along the
matched channel, `|K|` untouched. Scouted design-level only (`ROUTING_SCOUT_GAUGE`); its own collapse-
check is the pre-test.

**S3 — the fast weight (capacity-compliant only).** Attention IS fast weights (Schmidhuber 1992; Ba
2016; Schlag 2021): a transient state-computed asymmetric coupling `A_ij(t)` atop the slow symmetric K
— the direct transcription of QKᵀ into the phase substrate. The honest caveat, carried at the top of
the scout (`ROUTING_SCOUT_FASTWEIGHT`): **the classical capacity ceiling may reappear.** Total reservoir
capacity is conserved (= N; the T-MEM ceiling), so a fast-weight route must be shown *capacity-compliant*
— it must add routing without silently spending the memory budget that Part 10 W1 depends on. S3 is last
because it is the least physically native and the most capacity-fraught; it is the fallback, not the
hope. (The I₀-softmax / modern-Hopfield route, `ROUTING_SCOUT_I0SOFTMAX`, is scouted as the capacity
arithmetic itself — asking whether ROUTING-FAILS is a *capacity* verdict from first principles.)

---

## 11.3 The z=4 constrained-ascent keystone (in-flight)

The capital-maximum form of z=4 is dead (Part 10 N1: `Ĉ` monotone-increasing in z, ~100σ FAIL). What
that FAIL *sharpened* is the surviving hypothesis: because the objective increases with z, z=4 cannot be
an interior optimum — it must be where a **constraint binds**. This is the Edge-Law inversion applied to
topology selection: z=4 as the active-constraint boundary of coherence ascent over topologies, with a
positive multiplier.

**IN-FLIGHT.** The ascent prereg is banked (`4ab2904`); the gate commit fixed the referee's three
blockers and made the null reachable (`72a613a`); the verdict runner is wired, gated on `--confirm-
verdict` + git-clean, 8-cell grid, modal-token adjudication with DEGENERATE-on-split (`a1c44e3`). The
pre-derivation: TWO floors land on 4 (⌈π⌉ vortex-marginality + d+1 Dirac); the one honest ceiling binds
at 5; the favourite is RUNS-AWAY/halt-at-≈5. **The live twist** — the untested thing the run exists to
measure — is the ascent DIRECTION under a conserved diluting budget.

- **A win (z=4 binds, μ>0 at the crystallized state):** the active-set signature confirms z=4 as the
  tight constraint — the constrained-ascent form is established, and z=4 dynamical selection joins the
  structural floor (proven, Rung 2) as a *derived* selection. The z-consistency computation
  (`Z_CONSISTENCY_2026-07-06`, EXPLORATORY) already SUGGESTS it: z=3 infeasible, z=5/6 slack, z=4 binds.
- **A null (runs away / halts at ≈5, no z=4 signature):** there is NO dynamical selection of z=4 — only
  the structural floor. The FAIL of N1 is consistent with this too. The program is then allowed exactly
  ONE z=4 statement — the structural one — and the imports are not reduced.

Either way the run sharpens which z=4 the program may claim. The capital-max refutation does not touch
the structural floor, and "2 = d−1" in the 2/π decomposition still hangs on d=3, not on any capital
claim.

---

## 11.4 The 2/π remaining links — L1 (bare↔dressed) + d=3

The last import is nearly retired. 2/π DECOMPOSED (Part 10 W4, `ea78621`): π = the angular integral
(lattice-independent, measured); 2 = codim-2 of the U(1) winding (PROVEN-KERNEL). The two remaining
imports reduce to **one geometric fact: d=3.** What stands between the program and a fully derived 2/π:

- **L1 — [H-STIFF], the bare↔dressed stiffness link (HYPOTHESIS).** Does the frozen-PLM local `K_eff`
  equal the vortex-free-energy stiffness `K` in `F(R)=(πK−2)ln(R/a)`, up to O(x)? The direct check froze
  H-STIFF-VIOLATED (Part 10 N12: ANNEAL 2.5% vs ±2% band), then L1-LEMMA-VERIFIED explained the gap as a
  sum of derived terms (W3). Scoped: holds ~1% cold, O(1) hot/frozen-J. **The decisive measurement** is
  the ρ = K_R/K_eff bench check (`L1_STIFFNESS_SCOPING §4.4`, arms A/B/C) — cheap, pre-registerable.
- **L2 — the dynamics half (HYPOTHESIS/FRONTIER).** Does the full three-timescale loop CONVERGE to a KKT
  point of the constrained problem (T-PD, μ-boundedness)? The statics are kernel-certified (the Edge Law
  is a boundary optimum); L2 is genuinely new mathematics.
- **d=3 (the single remaining geometric import).** With L1+L2 closed and 2/π decomposed, the whole 2/π
  rests on the substrate's dimension being 3.

**The RG bridge, and the prize.** W2 (JUMP-AT-EDGE-CONFIRMED) measured the renormalized 2/π at the
lattice's own edge — so the bridge's target span is now measured fact. The bridge's remaining burden is
exactly L1 (does OUR coupling equal that renormalized object) and L2 (does the loop converge to the
wall). **The prize** (`EDGE_ADJUDICATION_SPLIT §THE PRIZE`): if L1 (β=K/D is an effective stiffness) and
L2 (the homeostat pins the renormalized coupling at the universal jump), then CLR/A9″'s criticality-
maintenance and α's 2/π are THE SAME geometry-independent anchor — the Living Mind program and the α
program become one. Exactly two unproven links, counted honestly; the bar is: helicity jumps at 2/π
(W2, FSS-certified — DONE) AND L1+L2 Lean-green (open). Prove them and it is the result of the arc;
assert them and it is the eighth same-value/wrong-object trap.

---

## 11.5 The Pi demo path

The funding proof-of-concept: *backprop-free continual language learning, in real time, on an $80
Raspberry Pi 5.* It forks off the main line after Phase 1 + the fast-settle build — it needs the EP
within-block learner + the N* certificate + the leak certificate + a nearest/EP readout (all DEMO-READY
today), plus the two SPEC builds (Fiedler deflation wired + Rust integration). It does NOT need Phase 2's
winding readout, Phase 3's curve, or Phase 4. A parallel deliverable, not a prerequisite.

Honest numbers (PROJECTED, conservative end, never rounded up): 9.8–52 tok/s at N=1k; 0.85–4.5 tok/s at
N=10k (deflated). The single biggest projection risk (the per-core M1→A76 ratio) is un-measured on a Pi
— so the **first SPEC deliverable is a Pi micro-bench** that replaces the projection with a measurement.
The narrative is honest by construction: the digital demo is the FLOOR (worst-case hardware paying the
N*-fold emulation tax); the analog substrate (§11.7) is the CEILING.

---

## 11.6 CI-on-remote

The axiom gate (blessed three + no-sorry + rung-monotonicity, both negative tests proven) is machine-
enforced locally; the nine numeric certs run in `ci/check.sh`. The gap: it runs on self-reported ON-CLOSE
discipline, not on every push. **The next action:** register a `foundation/` remote, drop
`ci/foundation-ci.yml`, and confirm green + red-on-negative on the remote. This closes the last hand-
enforced link in Part 10's trust chain — after it, the ledger's PROVEN-KERNEL rows are gated by machine
on every commit, not by discipline.

---

## 11.7 The far frontier — the analog / resonance substrate

The strongest part of the compute story is that the very operating point that gives divergent memory
horizon — the QLRO edge, where μ_min→0 — is the one whose *digital* emulation is most expensive (the N*
wall: 2413 → 13031 measured). FAST-CERTIFIED (Part 10 W6) cuts that wall by a certified 2.42× median and
makes the digital demo affordable. But the wall is also the *value proposition* of going analog: a
physical oscillator network does the settle **for free**, at the thermodynamic speed limit, because it
does not emulate the dynamics — it *is* the dynamics.

This is **ASPIRATIONAL — not in our hands.** It is named here because it reframes the whole roadmap: the
digital ladder (Phases 1–4, the Pi demo) is the FLOOR that proves the physics works on worst-case
hardware paying the emulation tax; an analog resonance substrate — where EP's two clamped settles are two
relaxations of a real network and the critical-slowing wall vanishes — is the CEILING. The routing lead
(S1, §11.2) points the same direction: resonance/Arnold-locking is not just a routing mechanism, it is
*native* to an analog oscillator medium. The far frontier is not a different program; it is the same
physics on hardware that stops paying the tax.

---

## 11.8 State of the program (the honest paragraph)

The program has a kernel-certified exact learning rule with no backprop (EP), a measured power-law memory
phase to run it in (edge-memory v2), and a proven constrained-ascent homeostat that holds the substrate
at the BKT edge where α is read (the Edge Law) — 95 kernel nodes, gate green, nine numeric certs, every
headline resting on the blessed three. It also has, at equal dignity, a fixed-K substrate that REMEMBERS
but does NOT route (ROUTING-FAILS, confirmed from two directions), an EP that UNDERPERFORMS BPTT on
temporal credit (branch 4), a dead capital-maximum form of the z=4 keystone, and a stack of honest nulls
(harmonic memory, basin credit, the naive bare-2/π wall) — each of which redirected the program to a
deeper question rather than sinking it. What is NOT yet shown is the thing the whole edifice is for: that
L1's living computation reaches rich language behavior. That is Phase 4, and it is gated on a routing
mechanism the substrate does not yet have (§11.2, in-flight), a readout that beats the thin MLP (Phase 2,
untested on the live loop), and a temporal-credit story that may require trained recurrence (the honest
Phase-4 falsifier). The two keystones remain the primary open targets: z=4 dynamical selection (in-flight
as constrained ascent) and the full derivation of 2/π (one geometric fact, d=3, plus two Lean-green
links away). The program's claim is not that it has built a living mind — it is that it has built a
ladder where every way that ambition can fail is instrumented, tripwired, and turned into a finding, and
that so far, at every rung, the record has said so honestly. The deliverable is the gated curve, not the
hope.
