# OPERATIONAL SPEC — the Pi real-time backprop-free continual-language-learning demo (2026-07-05)

*The concrete architecture + roadmap for the funding proof-of-concept of the resonance substrate:
**backprop-free continual language learning, running in real time on an $80 Raspberry Pi 5.** This is
a strategy document. It carries the SAME honesty discipline as the physics docs — every claim is
tiered, every number is cited to `file:line` and was read this session, nothing is rounded up. It is
the one page a funder and a future instance read to understand the operational path.*

**Author:** Claude (ops session). **Target hardware:** Raspberry Pi 5 (4× Cortex-A76 @ 2.4 GHz, NEON
128-bit, 8 GB). **Dev/measurement machine (this session's MEASURED numbers):** Apple M1 Max (arm64).

---

## Tier legend (ops discipline — different failure modes from physics)

The two enemies here are **(a) fast-but-wrong** (speed that silently breaks the learning — bias
exceeds the certificate, the gradient diverges, end-to-end accuracy degrades) and **(b) optimistic
projections** (Pi numbers that will not hold). Every claim is one of:

| tier | meaning |
|---|---|
| **MEASURED** | benchmarked/observed number, from a committed run on a named machine; scale stated |
| **DERIVED** | algorithmic consequence of a proven/measured result (the spectral argument); no new experiment |
| **PROJECTED** | a Pi number obtained through an EXPLICIT hardware model — flagged as such, conservative end quoted, NEVER rounded up |
| **PROVEN** | Lean-kernel or paper-level theorem (physics-doc label carried through) |
| **SPEC** | designed but NOT yet built; the remaining work |
| **OPEN** | a named research gap with no answer yet |

**Frozen both-way on the correctness gate:** a settle is only allowed to go faster if its truncation
bias stays *below the certificate* (`EP_BOUNDS_2026-07-03.md` Bound 1). Speed that breaks the
certificate is a bug, not an optimization. This is stated once and binds the whole document.

---

## §1 THE ARCHITECTURE — honestly tiered by proven / built / needed

The system is the Living-Mind two-layer split, instantiated as a **streaming Kuramoto/XY vehicle**:
L0 clamps tokens as phase codes, L1 is a coupling lattice that settles and learns, a readout decodes
the settled phase field back to tokens. The vehicle that already runs all of this end-to-end is
`experiments/ep_vehicle/critical_carry_vehicle.py` (imports `ep_vehicle.py` verbatim).

### 1.1 L0 — the phase-code transducer (nearly free; BUILT)

**"L0 is not the mind. L0 is a bounded token transducer — GROWN from a seed, not designed."**
(`lattice_engine/docs/ENGINEERING_SPEC.md:73`.)

- **DEMO path — clamp a frozen phase code [MEASURED / BUILT].** A token is mapped to a fixed
  per-token phase vector and *clamped* onto a small band of input oscillators — a table lookup plus a
  clamp, essentially free. Built and running: `PHI_IN`/`PSI_OUT` frozen codes at `ep_vehicle.py:134-136`,
  clamped in `ep_vehicle.py:179` (`g[IN_IDX] = 0.0` holds the input phases fixed through the settle).
  The vehicle already uses this on a 12-token grammar; the code margin is certified at
  `ep_vehicle.py:139-144`.
- **SCALING path — a real transformer L0, KV-compressed [MEASURED elsewhere, NOT yet wired].** For a
  large vocabulary and a richer token cortex, L0 becomes a trained transformer whose KV cache is
  compressed by `clr_optimize`. The compression is validated across 7 model families at **85% KV
  savings with ΔLoss = −0.002 (quality-neutral, in fact slightly improving)** at 2.4-bit CLR-mixed
  allocation (`coherence-lattice-compression/clr_optimize/ARCHITECTURE.md:93`; pipeline headline
  `:151`). The geometric-KV compactor is a working prototype
  (`clr_optimize/clr_optimize/geometric_kv.py:1-9`, "intentionally small … tests the core idea before
  any runtime surgery"). **Status: BUILT as a compression tool, SPEC as an L0→L1 wire** — the
  transformer-L0-to-lattice-L1 bridge is not built. This is explicitly the *scaling* path, not the
  demo; the demo runs the frozen-code transducer.

### 1.2 L1 — the fast-certified-settle lattice running EP-continual (core; mixed status)

L1 is the coupling lattice. It **settles** (relaxes to a clamped equilibrium) and **learns** (updates
its couplings) with a **local, backprop-free** rule. Three sub-claims, tiered separately because they
have genuinely different status:

- **EP-continual learning — the within-block gradient is EXACT and local [PROVEN + MEASURED].**
  Equilibrium Propagation computes the coupling gradient from two clamped relaxations (a symmetric
  ±β nudge), no backward pass. `FiniteTempEP.lean` proves the estimator equals the free-energy
  gradient at kernel level (`STATE.md:16`). Empirically the settled EP contrast equals the exact
  implicit gradient to **cos = 1.0000000 (ten digits)** on every seed of the recurrent vehicle
  (`EP_VEHICLE_VERDICT_2026-07-04.md:53`) and again on the critical substrate
  (`CRITICAL_CARRY_PREREG_2026-07-05.md:234`). This is the load-bearing "no backprop" claim and it is
  the strongest part of the story.
- **The temporal-credit gap — HONEST, load-bearing [OPEN].** On a *streaming* substrate the carried
  phase field couples successive settles across block boundaries; EP's equilibrium estimator captures
  the within-block gradient but **not** the cross-block temporal credit that backprop-through-time
  gets. The pre-registered recurrent-vehicle verdict is **BRANCH 4 = EP underperforms BPTT**
  (held-out 0.637 vs BPTT-oracle 0.720; `EP_VEHICLE_VERDICT_2026-07-04.md:8-9`), with the deficit
  **carry-localized** (two-thirds of it vanishes when the recurrence is ablated, `:59-66`). The
  gradient theorem is confirmed; the recurrent temporal credit is not delivered by EP-as-stated.
  Resolution options are named but unchosen (isolate the recurrence / temporal-EP / eligibility-trace
  hybrid — `EP_VEHICLE_VERDICT_2026-07-04.md:96-104`). **For the demo this means: honest continual
  *within-context* adaptation is proven; long-range temporal credit is the named frontier, not a
  shipped feature.**
- **A9′ cold-phase cycling — the operating-point discipline [DERIVED, PARTIAL build].** Criticality
  (K-side) and EP-viability (D-side) are *orthogonal* axes (phase-resolved nesting,
  `BAND_INTERSECTION_2026-07-04.md`, `STATE.md:23-24,156-157`): the homeostat A9′ time-multiplexes the
  noise D at fixed coupling K, and **an EP measurement is only taken in the cold (low-D) phase** —
  the hard rule "D_noise = 1.5 never hosts an EP measurement." A runtime E1-coherence gate that
  refuses a measurement when the clamped Hessian is not certifiably PD exists as a module
  (`experiments/ep_vehicle/coherence_gate.py`, `STATE.md:28`). Brief critical excursions (soft
  Hessian) are exactly where Fiedler-deflation (§2.2) earns its keep.

### 1.3 The readout — the standing unbuilt item (§12.8 winding/phase readout) [SPEC]

The mechanism of influence L1→behavior is the long-standing bottleneck: the parent-corpus §12.8
"readout frontier" (a richer readout of PLM/winding), and the 2026-06-01 finding that "the bottleneck
is the readout/channel L1→behavior," not the input. What exists today are **three readout prototypes**,
all BUILT, none of them the topological winding readout:

- **nearest-code decode** — argmin over output-band phase distance to the target codes
  (`ep_vehicle.py:223-226`); the vehicle's native readout.
- **RIDGE readout** — closed-form ridge on the settled `[cos θ, sin θ]` features (the "is routing
  present in the representation" ceiling; `ROUTING_EXPERIMENT_PREREG_2026-07-05.md:230`).
- **EP-learned readout** — the native backprop-free readout: nudge the output block toward the target,
  EP-estimate on the readout pairs, unit-norm step (`ROUTING_EXPERIMENT_PREREG_2026-07-05.md:234-236`).

**The named unbuilt item** is the *winding/phase* readout — decoding the topological circulation (π₁
winding) of the ongoing L1 flow as the memory carrier (`HARMONIC_SECTOR_FRONTIER_2026-07-04.md:54,111,130`).
That is the §12.8 frontier object; it is **SPEC**. The demo ships on nearest-code + EP-readout; the
winding readout is the first post-demo science build.

### 1.4 Architecture status at a glance

| component | what it is | status |
|---|---|---|
| L0 clamp transducer | frozen phase code + clamp | **BUILT / MEASURED** (`ep_vehicle.py:134-179`) |
| L0 transformer (scaling) | trained TF, 85% KV-compressed | **BUILT as tool, SPEC as wire** (`ARCHITECTURE.md:93`) |
| L1 settle (relaxation) | clamped Kuramoto/XY descent | **BUILT** (`ep_vehicle.py:174-181`) |
| L1 EP within-block gradient | ±β symmetric nudge, no backprop | **PROVEN + MEASURED** (cos=1.0) |
| L1 temporal credit (carry) | cross-block credit assignment | **OPEN** (branch-4) |
| N\* self-certification | bounded-depth accuracy certificate | **BUILT** (`ep_vehicle.py:351-441`) |
| A9′ cold-phase gating | EP only in the cold phase | **DERIVED / PARTIAL** |
| readout (nearest / ridge / EP) | phase field → token | **BUILT** (3 prototypes) |
| winding/phase readout (§12.8) | π₁ circulation → token | **SPEC** |
| Fiedler deflation in settle | the compute-wall fix (§2) | **SPEC** (Fiedler computed, not wired) |
| Rust integration of the settle | move off numpy to the engine | **SPEC** |

---

## §2 THE COMPUTE BUDGET — the wall, the two levers, and the honest Pi number

### 2.1 The wall = critical slowing [MEASURED]

The settle is certified to a bias budget by a self-certifying depth

&nbsp;&nbsp;&nbsp;`N* = ⌈ ln(C0/ε) / (−ln(1 − τ·μ_min)) ⌉ ≈ ln(C0/ε)/(μ_min·τ)` &nbsp;(`ep_vehicle.py:404`),

with **μ_min = λ_min of the clamped Hessian** and τ the settle step. The house rule is explicit and
binding: **"Settling depth is an ACCURACY knob with a certificate, never a speed knob"**
(`ep_vehicle.py:20-22`). At the QLRO edge — exactly the memory-bearing operating point — the clamped
Hessian has a **soft collective mode**, μ_min → 0, so **N\* explodes**:

- **MEASURED (critical-carry verdict, M1 Max):** μ_min = 0.157, **N\* = 2413 at init**, rising under
  mid-training re-certification to **N\* up to 13031** (seed 42 BPTT arm; EP arm up to 11382 seed 44).
  Per-window wall cost **67–197 ms** (EP), **103–325 ms** (BPTT) — read directly off
  `experiments/ep_vehicle/critical_carry_results.json`. The full 3-seed × 15-epoch × 1024-token
  verdict took **4.94 h** (17792.7 s). (Depth/slowing disclosed in
  `CRITICAL_CARRY_PREREG_2026-07-05.md:171-177`.)
- **The correctness gate is real, not rhetorical [MEASURED].** You cannot simply shrink N to go fast:
  at N = 3 the estimate is truncation-dominated at **412× the bias floor**, and the certificate
  **indicts N = 3 and certifies only N ≳ 300** on the toy instance
  (`EP_BOUNDS_2026-07-03.md:241-244`). Also frozen: **symmetric nudging is mandatory** — a one-sided
  nudge from an unconverged free phase collapses to cos ≈ 0.006 (pure noise)
  (`EP_BOUNDS_2026-07-03.md:238`). Fast-but-wrong is a measured failure mode; the levers below beat it
  the *right* way — by raising the effective μ, not by lying about N.

### 2.2 Lever 1 — Fiedler deflation [DERIVED, with an honest same-object caveat]

The clamped free-block Hessian **IS the grounded weighted graph Laplacian** — this is
kernel-proven, no `sorry`: `∇²_FF H` has off-diagonal `−K_ij cos(θ_i−θ_j)` and grounded diagonal, its
quadratic form is the grounded Dirichlet energy, and it is positive-definite under coherent weights
(`Foundation/Rung0_Substrate/GroundedLaplacian.lean:9-18,269-283,349-362`; capstone
`kuramoto_coherent_critical_strict`). Therefore **the slow settle mode is the softest Laplacian
eigenvector** — a Fiedler-type collective mode — and it is **low-rank** (one or a few soft modes at
the edge, not a broad band). The lever:

1. project the soft mode(s) out of the settle direction;
2. solve that scalar/low-rank mode **exactly** (closed form / one step — it is a 1-D or few-D linear
   problem);
3. settle the orthogonal complement, which has a **healthy gap λ_next ≫ λ_soft** and therefore
   converges fast.

Net effect on the certificate: the binding rate becomes `μ_eff = λ_next` instead of `λ_soft`, so
`N*_deflated ≈ ln(C0/ε)/(λ_next·τ)` — a depth reduction of factor **≈ λ_next/λ_soft**. Because the
soft sector is low-rank at the edge, this ratio is large exactly where the wall is worst.

**In-tree backing:** the engine already computes the Fiedler eigenvalue λ₂ and eigenvector v₂
(`lattice_engine/src/spectral.rs:16-18`; `compute_fiedler` at `:334`, weighted `compute_fiedler_weighted`
at `:465`). The `certify()` path already eigendecomposes the exact clamped Hessian per window
(`ep_vehicle.py:379`), so **λ_next/λ_soft is cheap to MEASURE** and turn this DERIVED factor into a
number.

> **Same-value-wrong-object flag (house standing failure mode, `STATE.md:174-177`).** The deflation
> target is the **grounded** Hessian's softest eigenvector (λ_min of `∇²_FF H`, which the anchor
> a = 0.25 lifts off zero). The engine's `spectral.rs` Fiedler is the **ungrounded** graph λ₂. They
> coincide only in the weak-grounding limit; with a stiff anchor they diverge. So the honest statement
> is: *the ungrounded Fiedler vector is a cheap proxy / warm-start for the grounded soft mode, not
> literally it.* The exact deflation must use the grounded eigenvector (available from `certify`'s
> eigendecomposition); the engine Fiedler is the initializer. **This distinction is a build
> requirement, not a footnote.**

**Status: SPEC.** The Fiedler machinery exists; deflation is **not yet wired into the settle loop**.

### 2.3 Lever 2 — certified bounded-depth EP [PROVEN-LOCAL + MEASURED; already in the rig]

`EP_BOUNDS_2026-07-03.md` Bound 1 proves, at paper level, **|EP_N − EP_∞| ≤ C·e^{−μτN}** near a
nondegenerate clamped minimum, with the symmetric ±β nudge cancelling the free-phase truncation error
**at first order** (`EP_BOUNDS_2026-07-03.md:26,110-124`; status ledger `:380`). Consequence: **at
fixed N the bias is bounded and KNOWN** — an accuracy knob with a certificate, not an uncontrolled
error. The measured decay rate matches the Hessian prediction to 0.4–2.5%, R² ≥ 0.999997, 6/6 patterns
(`EP_BOUNDS_2026-07-03.md:185-187`). This is already the mechanism the vehicle's `certify()` uses to
pick N\* and re-certify live (`ep_vehicle.py:404-427`). **Status: BUILT (bounded-depth) + PROVEN-LOCAL
(bias bound).**

### 2.4 The levers COMPOSE

Deflation raises the effective rate to `μ_eff = λ_next`; bounded-depth then certifies a **small** N at
that rate: `N*_composed ≈ ln(C0/ε)/(λ_next·τ)`. Deflation makes μ large; bounded-depth turns large-μ
into small-N with a certificate. This is the **one build** — a *fast certified settle* — and it is the
lever that turns the measured 4.94 h wall into an edge-affordable loop.

### 2.5 The honest Pi number [PROJECTED — explicit model, conservative end]

There is **no Pi benchmark yet** — running one is the first SPEC deliverable. What we can state
honestly is a model with one measured anchor and explicitly-flagged projected multipliers:

- **Anchor [MEASURED, M1 Max, numpy toy N = 116 / P = 1692]:** EP settle-bound window ≈ 67 ms at
  N\* = 2413, i.e. ≈ **9 µs per settle-iteration** (a window is ~3·N\* matvecs on the dense 116-node
  W). Source: `critical_carry_results.json` (seed 42 EP).
- **Deflation speedup [DERIVED]:** `N* : 2413 → ~ln(C0/ε)/(λ_next·τ)`; with the soft sector low-rank
  and λ_next/λ_soft in the 10–50× range (to be MEASURED from `ep_vehicle.py:379`), the settle-iteration
  count drops to **~50–250** at the same certified bias. Take a conservative **10×** for the projection.
- **numpy → Rust [SPEC, not benchmarked]:** the demo path is the engine's fast Kuramoto stepper
  (`lattice_engine/src/parallel.rs:352` `step()`, `:3542` `aux_kuramoto_step`, `:3698`
  `kuramoto_with_pregenerated_noise`), not Python. Expect a further large constant off the numpy
  per-step overhead — **claimed as SPEC, not counted in the conservative projection below.**
- **M1 Max → Pi 5 [PROJECTED]:** same ISA family (arm64/NEON). Conservative single-thread slowdown
  **5–15×**; the Pi has 4 A76 cores for the embarrassingly-parallel per-oscillator update. Use the
  pessimistic **15× single-thread, no threading credit.**

Composing **only the MEASURED anchor × DERIVED 10× deflation × PROJECTED 15× Pi slowdown** (Rust gain
set to 1, i.e. still on numpy-class per-step cost): a toy-scale L1 settle-bound token costs
≈ `67 ms /10 ×15 ≈ 100 ms`, i.e. **order ~10 tokens/s at demo scale on the Pi, single-thread,
pessimistic**. With the 4-core parallel update and the Rust constant (both unbudgeted here), there is
comfortable headroom to real-time streaming. **This is an order-of-magnitude feasibility claim, not a
spec sheet;** the honest deliverable is the actual Pi benchmark, which this model exists to motivate.

**What is DEMO-READY vs what needs building:**

| | status |
|---|---|
| settle + EP within-block learning + N\* certificate + leak certificate + nearest/EP readout | **DEMO-READY** (built, measured on M1 Max) |
| Fiedler deflation wired into the settle (the compute-wall fix) | **NEEDS-BUILD** |
| Rust integration of the certified settle (off numpy) | **NEEDS-BUILD** |
| the winding/phase readout (§12.8) | **NEEDS-BUILD** |
| the memory-control routing arm (§11 of the routing prereg) | **NEEDS-BUILD** (gates the routing verdict) |
| cross-block temporal credit (the branch-4 carry gap) | **OPEN research** |
| achievable lattice scale on 8 GB | ~10³–10⁴ oscillators is the near-term target (**PROJECTED**); 10⁴–10⁵ is the L1-production number cited for the separation factor (`EP_BOUNDS_2026-07-03.md:270`) |

---

## §3 HOW THIS UNBLOCKS THE OPEN SCIENCE — one build, three payoffs

The fast certified settle (§2.4) is not only the demo enabler; it is the **rate-limiter on the two
open pre-registered experiments**. Same build, three payoffs.

1. **The Pi demo** (the funding PoC) — real-time backprop-free continual learning, above.
2. **Turns the critical-carry AMBIGUOUS verdict into a decision [MEASURED bottleneck].** The
   critical-carry verdict landed **AMBIGUOUS** — ratio 0.900, gap 0.058, and a leave-one-out
   **seed-removal flip** (one dropped seed reads A_GAP_CLOSES;
   `critical_carry_results.json` BRANCH field). It was run at the *reduced* 1024/15/3 shape precisely
   because critical slowing made the full 2048/25/3 comparator shape ≈ 19.9 h
   (`CRITICAL_CARRY_PREREG_2026-07-05.md:160`). A 10× settle speedup makes **more seeds and the full
   shape affordable**, which is exactly what an AMBIGUOUS-with-a-seed-flip result needs to resolve.
   The wall *is* the reason the verdict is soft.
3. **Makes the routing experiment affordable at the edge [MEASURED bottleneck].** The routing verdict
   grid is projected at **≈ 2.8 h with "the EP-readout loop dominating"**
   (`ROUTING_EXPERIMENT_PREREG_2026-07-05.md:386-387`) — i.e. it is settle-bound. Faster certified
   settles shrink the dominant cost directly, and the routing rig is the decisive test of whether the
   substrate does attention's *computation* (content routing) at all
   (`ROUTING_EXPERIMENT_PREREG_2026-07-05.md:3-9`).

One fast-settle build de-risks the product **and** buys the two science verdicts. That is the
strategic core of the argument.

---

## §4 THE FUNDING NARRATIVE + THE RESONANCE ROADMAP

### 4.1 The de-risking argument

> **Backprop-free continual learning, in real time, on an $80 Raspberry Pi — in SLOW digital
> simulation, where every settle costs thousands of iterations that native analog silicon does *for
> free* at the speed of physics. This is the FLOOR. The resonance substrate is the CEILING.**

The demo proves the *algorithm* on the worst-case hardware. Everything about the substrate that is
expensive to *emulate* is exactly what dedicated physics makes free. The compute wall is not a
weakness of the idea — it is the **quantified value proposition of going analog.**

### 4.2 The compute wall QUANTIFIES what analog buys [DERIVED from the measured wall]

The certified settle is a digital emulation of a **physical relaxation to equilibrium**. The
**~2413-iteration settle** (rising to ~13k under critical slowing;
`critical_carry_results.json`) is the digital price of one relaxation of a coupled oscillator field.
On a native analog oscillator array the field **relaxes continuously to its fixed point in one
physical relaxation time τ_relax — independent of N\***. There is no iteration count to pay: the
2000+-iteration settle collapses to a single continuous-time relaxation, and the measured **4.94 h**
critical-carry verdict is, in that light, **the tax of emulating physics on a von Neumann machine.**

The analog device is bounded not by iteration count but by the **physical relaxation time and the
thermodynamic speed limit** (`ADIABATIC_SPEEDLIMIT_2026-07-04.md:288`, Theorem B, PROVEN-PAPER: loss
descends at most `√(σ̇_tot·χ_L)` per unit time). That is the deepest honest statement of what analog
buys: the *algorithm's* speed limit is thermodynamic, and analog hardware runs *at* it while digital
pays an N\*-fold emulation overhead on top. Critical slowing — the thing that makes the digital demo
hard — is the thing a physical critical medium provides for free.

### 4.3 The resonance roadmap — tiered by readiness (NO analog overclaim)

| stage | what it is | readiness |
|---|---|---|
| **S0 — digital emulator demo (Pi 5)** | the fast certified settle (§2.4) in Rust on the Pi; frozen-code L0, critical L1, EP-continual, nearest/EP readout | **NEEDS-BUILD** — the funding PoC; every ingredient is BUILT or DERIVED except the deflation wire + Rust integration (both SPEC, both scoped in §2) |
| **S1 — larger digital** | multi-core / server / GPU; scale L1 to 10⁴–10⁵ oscillators; the KV-compressed transformer L0 wired in for real vocabulary | **SPEC** — no physics blocker; the L0→L1 wire and the winding readout are the builds |
| **S2 — FPGA / neuromorphic** | the settle mapped to systolic phase updates or event-driven spiking (Loihi-class); the EP update is **hardware-local** (no global backward pass — this is the property that makes it map) | **SPEC / early** — architecturally motivated by the locality of EP; not prototyped |
| **S3 — analog oscillator array** | spintronic / photonic / CMOS-ring oscillators; the **physical relaxation IS the settle**; the substrate is literally Kuramoto/XY, which these arrays natively implement | **ASPIRATIONAL — the north star, NOT a deliverable.** We do **not** possess this hardware; no analog device has been built or benchmarked by this project. The claim is only that the substrate's native dynamics *is* what such arrays compute — a research direction, not a product timeline |

**Explicit non-claim:** the analog hardware does not exist in our hands. S3 is the scientific
motivation for the whole program, stated as aspiration; S0 is the thing we build now, and it stands on
its own as a working backprop-free continual learner even if S3 never arrives.

### 4.4 What a funder is actually buying

- **Now (S0):** a working demo that a competitor cannot trivially reproduce — backprop-free continual
  language learning on commodity edge hardware, with a *certificate* on the learning signal
  (`EP_BOUNDS` Bound 1) rather than a hope.
- **The de-risking:** the same build resolves two pre-registered science verdicts (§3), so the
  research and the product are the same dollar.
- **The upside (S1→S3):** a credible, physics-grounded path to hardware that runs the learner at the
  thermodynamic speed limit — quantified, not hand-waved, by the very compute wall the digital demo
  measures.

---

## §5 THE ONE-PAGE BUILD LIST (for the next instance)

Ranked, each with its gating tier:

1. **Wire Fiedler deflation into the settle loop** (§2.2) — SPEC. Use the **grounded** soft
   eigenvector from `certify`'s eigendecomposition (`ep_vehicle.py:379`), the engine Fiedler
   (`spectral.rs:334/465`) as warm-start. **First: MEASURE λ_next/λ_soft** to turn the DERIVED
   speedup into a number. Correctness gate: post-deflation truncation bias must stay under ε
   (`EP_BOUNDS` Bound 1) — frozen both-way.
2. **Port the certified settle to Rust** (§2.5) — SPEC. Target `parallel.rs:352/3542/3698`.
3. **Run the actual Pi 5 benchmark** — replaces the PROJECTED §2.5 model with MEASURED tokens/s.
4. **Re-run critical-carry at full shape with the fast settle** (§3.2) — resolves the AMBIGUOUS +
   seed-flip verdict.
5. **Build the §11 memory-control routing arm** and run the routing grid (§3.3) — the decisive
   "does the substrate route like attention" verdict.
6. **Build the §12.8 winding/phase readout** (§1.3) — the richer L1→token channel.
7. **Attack the branch-4 temporal-credit gap** (§1.2) — OPEN; option (a) isolate-the-recurrence first
   (`EP_VEHICLE_VERDICT_2026-07-04.md:97-100`).

---

*Discipline footer: every `file:line` above was read this session. MEASURED numbers are from committed
runs on the named machine (M1 Max) — never a Pi (no Pi run exists yet; §2.5 is an explicit PROJECTED
model). Nothing was rounded up. The correctness gate (settle bias under certificate) is frozen
both-way. No git commit performed by this session.*
