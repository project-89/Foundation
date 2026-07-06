# Part 9 — The Build Guide

*The practical heart. A new researcher who has read Part 8 (the architecture)
should be able to build a Living-Mind lattice from this document, run its
acceptance test, understand its throughput, and avoid the traps that have cost the
program weeks. **This supersedes the stale build guide.** It is deliberately
opinionated about what NOT to do — the deprecated-paths ledger (§9.7) is as
load-bearing as the recipes.*

**Tier vocabulary and shared notation are as defined in Part 8 §0.** Every number
below carries its provenance (`file:line` or commit); everything was read against
the working tree of this session (branch `exp/wordmind-r1-readout-frontier`).

---

## 9.1 Prerequisites

**Toolchain.**
- **Rust** (stable, 2021 edition). The engine is `lattice_engine/`, a Cargo
  workspace member. The default build pulls `candle-core` 0.9 + Metal
  (`Cargo.toml:14`), which is heavy and *unnecessary* for the pure-physics kernel.
- **The physics hot path is candle-free.** The Kuramoto stepper, graph, fields,
  spectral, coherence-gate, and the EP binaries do **not** depend on candle
  (`src/lib.rs`). Build them with candle skipped:
  ```
  cd lattice_engine
  cargo build --release --no-default-features --bin kuramoto_throughput_bench
  cargo build --release --bin ep_parity
  ```
  The throughput bench builds clean in ~10.4 s (`THROUGHPUT_BENCH_2026-07-05.md:54`).
- **Python 3** (numpy) for the reference vehicles under
  `foundation/experiments/ep_vehicle/` — the frozen physics oracle the Rust port is
  measured against.
- **Lean 4 + mathlib** only if you intend to touch the kernel proofs under
  `foundation/Foundation/` (the `GroundedLaplacian.lean`, `FiniteTempEP.lean`,
  `CLR.lean`, `BandEdge.lean` certificates). Not required to build or run the engine.

**Repo layout — the two trees, and why they are separate.**

| tree | what it is | you build/run here for… |
|---|---|---|
| **`lattice_engine/`** | the at-scale Rust engine — L0 transformer transducer + L1 living lattice + Flash + Mouth/Bridge, plus the physics binaries | training runs, the EP parity gate, the throughput bench, the settle kernel |
| **`foundation/`** | the rigorous re-derivation layer — Lean kernel proofs, the numpy reference vehicles, the pre-registrations, and the strategy/spec docs (EP port, Pi demo, throughput, V14) | the certified physics, the toy oracles, the pre-reg gates, this paper |

The discipline is: **`foundation/` proves and pre-registers; `lattice_engine/`
implements and measures.** A result is not canon until the foundation proof and the
engine measurement agree (the EP parity gate, §9.3, is exactly this handshake). The
canon registries live at `lattice_engine/docs/canon/` (LM-* mechanism entries +
`00_CANONICAL_QUANTITIES.md`) and `papers/current/lattice_theory/canon/` (LT
theorems).

---

## 9.2 The canonical quantities table

These are the load-bearing constants. Get them wrong and the substrate is silently
mis-tuned. Each is pinned to a source and a tier.

| quantity | value | tier | source |
|---|---|---|---|
| $K_{\mathrm{BKT}}$ (BKT coupling, program units) | $2/\pi = 0.63661977$ | PROVEN-PAPER | glossary `LIVING_MIND_MASTER_HANDOFF.md:2593`; `TWO_OVER_PI_DERIVATION_2026-07-06.md` |
| $\tau^* = R_0(K_{\mathrm{BKT}})$ (PLM / E1 coherence threshold) | **0.30320246** | DERIVED | `spectral.rs:38` `TAU_PLM`; `coherence_gate.rs:49` `TAU_STAR` |
| $R_0(K) = I_1(K)/I_0(K)$ (von Mises mean resultant) | Bessel ratio | CARRIED | `bessel.rs::r0_fast` |
| $R_0(K{=}1)$ (string-tension viability) | 0.4464 | DERIVED | `LIVING_MIND_MASTER_HANDOFF.md:284` |
| $U_{\mathrm{FREEZE}} = 1-R_0(K{=}1)$ | 0.554 | DERIVED | glossary `:2623` |
| $U_{\mathrm{UNFREEZE}} = 1-R_0(K_{\mathrm{BKT}})$ | 0.697 | DERIVED | glossary `:2623` |
| $\beta = K/D$ (program temperature) | — | DERIVED | LT-18 (Gibbs FDT) |
| A9′ $D_{\mathrm{high}} = K\,d_{\max}(1-\tau^*)/\tau^*$ | (per-graph) | DERIVED | `spectral.rs:61` |
| A9′ $D_{\mathrm{low}}$ (Fiedler perturbation energy) | (per-graph) | DERIVED | `spectral.rs:60` |
| certified settle depth $N^*$ | $\lceil \ln(C_0/\varepsilon)/(-\ln(1-\tau\mu_{\min}))\rceil$ | DERIVED / PROVEN-PAPER | `ep_nstar` `parallel.rs:5626`; `EP_BOUNDS_2026-07-03.md` §1.3 |

### The decalibration story (τ*: **0.7 and 0.2975 are BOTH wrong**)

The single quantity most-corrupted in this codebase's history is the PLM/E1
coherence threshold $\tau^*$. **The canonical value is
$\tau^* = R_0(K_{\mathrm{BKT}}) = I_1(2/\pi)/I_0(2/\pi) = 0.30320246$**, computed at
runtime via `bessel::r0_fast(FRAC_2_PI)` and **never hardcoded** (`a9.rs:324-327`;
`spectral.rs:32-38`). Two wrong values were frozen into code and docs at various
times and must be treated as errata:

- **0.2975 is WRONG.** The literal **0.297485** is $I_1/I_0$ evaluated at the wrong
  point (an early miscalc / SO(3) evaluation), and it was frozen into `a9.rs:325`
  and `parallel.rs:5301` and multiple docs. The **2026-05-29 / 2026-05-31 erratum**
  corrected it: `a9.rs` now computes `r0_fast` (the erratum-fix comment is at
  `a9.rs:324-327`), and `bessel.rs::r0_fast` was confirmed *correct* all along —
  the "returns SO(3) value" hypothesis was itself wrong
  (`LM-23_a9pp_topological_noise.md:84-93`) [erratum, RESOLVED]. LM-23's validation
  had passed *under* 0.297485, so that pass stands for that value; the ~1–2% shift
  to 0.303202 is expected immaterial but the constant is now canonical.
- **0.7 is WRONG.** A **0.7/0.3** pair was used as an *engineering-guess* CRITICAL
  threshold on the L1[STATE] dashboard, and replaced with the canonical Bessel-ratio
  values ($R_0(K{=}1)=0.4464$ ordered, $\tau^*=0.303202$ critical) in the 2026-05-21
  pivot (`00_CANONICAL_QUANTITIES.md:453`) [RESOLVED]. Beware the near-collision:
  **$U_{\mathrm{UNFREEZE}} = 1-\tau^* = 0.697 \approx 0.7$ is a legitimate but
  DIFFERENT quantity** — do not confuse the freeze-threshold complement with the
  coherence threshold itself.
- **Related conservatism (not τ* per se):** `parallel.rs` long carried a separate
  `r0_bkt = 0.55` hardcode as the topological-noise firing threshold — *more
  conservative* than canonical (fires noise less often); a distinct issue from the
  0.297485 bug (`LM-23_a9pp_topological_noise.md:174`). The v13b divergence
  (§9.6) ran with this conservative value plus $K_{\mathrm{fast}}$ corruption.

**Bottom line:** if you see 0.7, 0.2975, 0.297485, or a bare 0.3 standing in for
$\tau^*$, it is an erratum — replace with `bessel::r0_fast(FRAC_2_PI) = 0.30320246`.

### The A9′ noise windows (CONSOLIDATE / NOISE / ANNEAL)

The per-node A9′ controller cycles noise $D$ at fixed coupling $K$ (`a9.rs:16-70`):

| phase | noise $D$ | role | EP-viable? |
|---|---|---|---|
| **CONSOLIDATE** | $D = D_{\mathrm{low}}$ (`consolidate_d_frac = 1.0`, Corollary 6.6′.1) | hold multi-cluster structure; below $D_{\mathrm{low}}$ the Gibbs measure collapses to one cluster | **YES (cold)** |
| **NOISE** | $D = D_{\mathrm{low}} + 0.3\,(D_{\mathrm{high}}-D_{\mathrm{low}})$ ≈ **1.5** in the toy | explore metastable basins | **NO (hot)** — maps outside the EP band |
| **ANNEAL** | ramps NOISE → $D_{\mathrm{low}}$ | settle clusters back down | **YES (cold, at the ramp end)** |

The canonical `consolidate_d_frac = 1.0` (do NOT set below 0.8 — the historical 0.15
ran CONSOLIDATE 85% below the metastable floor and is a suspected cause of the
apr23–25 PLM-persistence failures, `a9.rs:40-56`). The measured **NOISE $D\approx1.5$
maps OUTSIDE the EP-viability band** — this is the hard "$D_{\mathrm{noise}}=1.5$
never hosts an EP measurement" rule (`BAND_INTERSECTION_2026-07-04.md`;
`EP_ENGINE_PORT_SPEC_2026-07-05.md:187-208`); the cold phases (CONSOLIDATE, and
ANNEAL near its ramp end at $D\to D_{\mathrm{low}}$, small) map far inside it. This is
why EP measures only cold (Guard a, §9.3).

### On "$\alpha_c \approx 0.038$" — an honesty flag

There is **no clean Hopfield-style storage-capacity constant $\alpha_c \approx
0.038$** established in this project, and this guide will not invent one. The nearest
real number is the **fitted QLRO power-law decay exponent** $\alpha$, which falls
continuously to **0.036–0.038 at $\beta = 3.00$** in the edge-memory probe
(`EDGE_MEMORY_TEST_2026-07-05.md:212-215`) [MEASURED, uncertified] — a
memory-relevant exponent (the continuously-varying-exponent signature of a marginal
phase), *not* a storage capacity. If a downstream doc cites "$\alpha_c=0.038$
capacity," it is almost certainly this exponent misremembered; treat the memory
capacity of the substrate as an **OPEN** quantity (the edge-memory law returned NULL
on every substrate probed to date, `EDGE_MEMORY_TEST_2026-07-05.md:230-234`) until a
pre-registered capacity test certifies otherwise.

---

## 9.3 The EP config + the parity gate (the acceptance test)

**Status flip you must know:** the `EP_ENGINE_PORT_SPEC_2026-07-05.md` marked the EP
port as SPEC/BUILD. **It has since been built.** The nudged phase, all five guards,
and the parity harness are in the tree, and the parity gate **PASSES**.

**The EP config.** Enable EP on a `HighPerfLattice` with
`set_ep_config(enabled, beta, eta, tol, max_iter, step_frac, replace_clr)`
(`parallel.rs:5432`). Default is OFF, and `ep_enabled=false` is bit-identical to the
pre-EP engine (`ep_window` early-returns, `parallel.rs:5764-5768`). Set the
phase-coded target and clamp/output masks with `set_ep_targets(clamp, output, target)`
(`parallel.rs:5456`). The window fires from `step()` between the free settle and the
K-update, gated on a cold A9′ phase and a present target.

**The five guards (each a real code site, do not skip any).**
1. **(a) cold-phase gate** — `ep_output_nodes_cold` (`parallel.rs:5748`); measures
   only in CONSOLIDATE/ANNEAL, never NOISE.
2. **(b) symmetric ±β nudge — MANDATORY** — `ep_measure` runs both `+β` and `−β`
   settles warm-started from the free endpoint (`parallel.rs:5663-5675`). One-sided
   from an unconverged free phase collapses to cos ≈ 0.006 (`EP_BOUNDS` §1.5). Never
   ship a one-sided nudge (§9.7).
3. **(c) reciprocity** — hard config assert `ep_config_reciprocity_ok`
   ($\alpha_{\mathrm{inter}}=1 \wedge$ gauge none $\wedge \neg$k_succ,
   `parallel.rs:5714`) + O(E) field invariant `ep_field_reciprocity_ok:5725`. Ships
   *with* the first EP run, not after.
4. **(d) coherence gate** — `ep_coherence_gate` (`parallel.rs:5595`) → `coherence_gate::gate`
   (O(V+E) sign + BFS grounding, `coherence_gate.rs`); on FAIL, SKIP-UPDATE-AND-COUNT.
5. **(e) certified depth** — `ep_grounded_lambda2` (`parallel.rs:5610`, effective
   weights $K\cos\Delta\theta$) → `ep_nstar` (`parallel.rs:5626`).

**Run the parity gate (the DONE-test).**
```
cargo run --release --bin ep_parity        # writes out/ep_parity/ep_parity_results.json
```
The rig mirrors the toy: N=20 (6 in / 10 hidden / 4 out), P=175 trainable weights,
ω=0 (frozen substrate), mixed-sign symmetric couplings, β-sweep vs finite-difference
gradient (`bin/ep_parity.rs`). **Expect PARITY-CONFIRMED with these numbers**
(`out/ep_parity/ep_parity_results.json`, seed 0):

| verdict | expected | meaning |
|---|---|---|
| **V1** cos ≥ 0.99 as β→0 | **PASS** — cos-sim **0.99987** at β=$10^{-3}$; degrades gracefully to 0.925 at β=0.5 | the EP contrast IS the exact equilibrium gradient |
| **V2** clamped Hessian PD | **PASS** — 6/6 patterns PD (Cholesky min-pivots 0.60–1.33) | the E1 nondegeneracy hypothesis holds |
| **V3** descent ordering | **PASS** — EP **4.006 → 0.281**; random-sign 4.006 → 3.858 (flat); true-grad 4.006 → 0.937 | EP ≈ exact ≫ zeroth-order |
| **V4** leak + gate soundness | **PASS** — target-independence max\|Δθ\| = 0; PASS⇒PD holds | no future token leaks into a past (free) measurement |

`runtime ≈ 32 s`. **Two numbers that look alarming but are correct:** (i) the
coherence-gate **skip-rate is 100%** on this rig — all 6 patterns fail the O(E) sign
check because the toy is a *frustrated, mixed-sign* instance, exactly the
"sufficient-not-necessary" conservatism the gate is documented to have
(`coherence_gate.rs:26-28`); PASS⇒PD still holds vacuously and the descent proceeds.
(ii) EP *out-descends* the true-gradient arm (0.281 vs 0.937) only because the
implicit-gradient arm basin-hops at this lr — the load-bearing claim is the arm
*ordering*, not the magnitudes.

**Both-way falsifier (freeze it before any engine-scale run).** If cos-sim does NOT
approach 1 as β→0 on the engine's *own* settled states, the engine's settling
violates one of the EP preconditions (ω≠0, K-asymmetry, non-isolated minimum) — that
is itself a publishable result about "the engine as an energy-based model," and a
hard stop before Phase-2 effort (`EP_ENGINE_PORT_SPEC_2026-07-05.md:414-432`;
`V14_LANGUAGE_CAMPAIGN_2026-07-05.md:140-144`).

**Scope discipline.** Parity ≠ language learning. The parity gate proves the Rust
engine computes the exact *equilibrium* gradient the certified vehicle does — nothing
about beating BPTT, learning language, or the temporal carry (all downstream, all
open; Part 8 §8.7). Phase-1 uses **phase-space targets** (route i) to stay off the
readout confound.

---

## 9.4 The fast-settle recipe

The compute wall of this whole program is **critical slowing**: at the QLRO edge —
the memory-bearing operating point — the clamped Hessian has a soft collective mode,
$\mu_{\min}\to 0$, so the certified depth $N^*$ explodes. **MEASURED:** $\mu_{\min}$
0.156 → 0.029 drives $N^*$ from **2413 → 13031** (`THROUGHPUT_BENCH_2026-07-05.md:113-134`;
`critical_carry_results.json`). Every settle pays it. Two composing levers beat it —
the *right* way, without lying about $N$:

**Lever 1 — Fiedler deflation [DERIVED].** The clamped free-block Hessian **IS the
grounded weighted graph Laplacian** (kernel-proven, `GroundedLaplacian.lean`), so its
softest mode is exactly the **Fiedler vector $v_2$** — and it is *low-rank*: MEASURED
**exactly 2 soft modes** below $2\mu_{\min}$, with the third eigenvalue (bulk gap)
**$\lambda_3 = 0.53$–0.56, stable across seeds** (`THROUGHPUT_BENCH_2026-07-05.md:141-160`).
Project the soft mode(s) out, solve that scalar mode in closed form, and settle the
orthogonal complement at effective $\mu = \lambda_3$ (which does *not* collapse when
$\mu_{\min}$ does). Result: **$N^*_{\mathrm{defl}} \approx 756$ steps,
state-independent — a 17× speedup at the wall.** The engine already computes $v_2$
(`spectral.rs:334` `compute_fiedler`, `:465` `compute_weighted`; `ep_grounded_lambda2`
feeds it the *effective* weights $K\cos\Delta\theta$, not bare K).

> **Same-value-wrong-object flag (a real build requirement, not a footnote).** The
> deflation target is the **grounded** Hessian's softest eigenvector (the anchor
> $a=0.25$ lifts it off zero). The engine's `spectral.rs` Fiedler is the
> **ungrounded** graph $\lambda_2$. They coincide only in the weak-grounding limit;
> with a stiff anchor they diverge. Use the ungrounded Fiedler as a *warm-start* for
> the grounded soft mode, not literally as it — the exact deflation must use the
> grounded eigenvector (`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:188-196`).

**Lever 2 — certified bounded-depth EP [PROVEN-LOCAL].** `EP_BOUNDS` Bound 1 proves
$|EP_N - EP_\infty| \le C\,e^{-\mu\tau N}$ with the symmetric nudge cancelling the
free-phase truncation error at first order. So at a *fixed* $N$ the bias is bounded
and KNOWN — an accuracy knob with a certificate, not a silent error. After deflation
raises $\mu\to\lambda_3$, the certificate licenses truncating to
**$N \in [240, 756]$** at a certified bias (`THROUGHPUT_BENCH_2026-07-05.md:162-173`).

**Composition (the one build).** Deflation makes $\mu$ large ($=\lambda_3$);
bounded-depth turns large-$\mu$ into small-$N$ with a certificate:
$N^*_{\mathrm{composed}} \approx 240$–756 steps/settle, vs 2413–13031 undeflated —
**~3–54× fewer stepper-steps per settle.** This is the *fast certified settle*, and
it is Tier-0: it unblocks the Pi demo, the EP probes, the critical-carry verdict, and
the routing grid at once.

**The correctness gate is frozen both-way.** A settle may go faster *only* if its
truncation bias stays under the `EP_BOUNDS` certificate. Speed that breaks the
certificate is a bug, not an optimization. Re-certify $\mu_{\min}$ and re-fit $N^*$
whenever the substrate moves toward the edge (the vehicle's `certify()` recert loop
already does this). **Status: the Fiedler machinery is computed but deflation is NOT
yet wired into the settle loop** (`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:197`) [SPEC].
First deliverable: MEASURE $\lambda_{\mathrm{next}}/\lambda_{\mathrm{soft}}$ to turn
the DERIVED 17× into a number for your substrate.

---

## 9.5 The throughput reality (MEASURED M1; PROJECTED Pi5; RAM budget)

**MEASURED — the settle kernel (Apple M1 Max, `kuramoto_throughput_bench`).** The
kernel benchmarked is `KuramotoSolver::step` (`kuramoto.rs:68`) on the $z=4$ cubic
diamond (`graph.rs:186`, verified degree exactly 4), near-critical $K=0.65$:

| N (L) | osc-updates/s single-thread (settle) | osc-updates/s 10-thread (rayon) |
|---|---|---|
| 1 024 (L=8) | **47.2 M** | 12.9 M (0.27× — thread dispatch dominates) |
| 9 826 (L=17) | 39.2 M | 53.0 M (1.35×) |
| 101 306 (L=37) | **29.1 M** | 106.4 M (3.65×) |

Single-thread falls 47→29 M as the state goes out of L2 cache (the 100k state is
~8 MB); the kernel is **scalar-`sinf` / memory-latency bound, not FP-throughput
bound** (~2.9 GFLOP/s effective, far below peak) — which is why the Pi projection
uses a *per-core scalar-throughput ratio*, not a GFLOP ratio
(`THROUGHPUT_BENCH_2026-07-05.md:79-109`). numpy cross-check: 20–25 M osc-upd/s,
within ~1.4–2× of scalar Rust (`:96-100`).

**PROJECTED — Raspberry Pi 5 (4× Cortex-A76 @ 2.4 GHz, NEON, 8 GB).** *There is no Pi
benchmark yet* — these are an explicit hardware model, conservative end quoted, never
rounded up. Assumptions, all flagged: **A1** per-core A76/Firestorm scalar ratio
$\in[0.25, 0.45]$ (the single biggest projection risk — a Pi micro-bench is the first
deliverable); **A2** 4-core scaling $\in[3.2,3.8]$ at N≤10k (cache-resident),
$[2.0,3.0]$ at 100k (LPDDR4X-bound); **A3** deflated depth $N\in[240,756]$, 2–5
settles/token.

| N (demo scale) | Pi5 tokens/s, conservative ($N{=}756$) | aggressive ($N{=}240$) | undeflated ($N{=}2413$) |
|---|---|---|---|
| **1 024** | **9.8 – 52 tok/s** | 31 – 164 | 3.1 – 16 |
| **9 826** | **0.85 – 4.5 tok/s** | 2.7 – 14 | 0.27 – 1.4 |
| 101 306 | 0.04 – 0.26 | 0.12 – 0.81 | 0.01 – 0.08 |

Interpretation for a funder: a **1k-oscillator** continual-language demo runs
**~10–50 tok/s** on a Pi5 (conservative deflated) — comfortably interactive,
backprop-free; a **10k** demo is real-time-ish (~1–4.5 tok/s); **100k is not
real-time on one Pi** (the honest ceiling). The **deflation lever is worth ~17×** —
the difference between a live demo and a batch job. Quote the *conservative* column
and the *range*, never the top of the aggressive band
(`THROUGHPUT_BENCH_2026-07-05.md:198-219,251-272`).

**RAM budget — NOT the binding constraint [MEASURED-layout].** From the actual
structs: minimal task layout **36 B/osc** (θ + 4 edges × {$K_{\mathrm{slow}},
K_{\mathrm{fast}}$}); realistic engine layout **84 B/osc** (`fields.rs:16-24,134-136`,
`graph.rs:25-27`). With ~7 GB usable of 8 GB the Pi holds **83 M** (realistic) to
**194 M** (minimal) oscillators — far beyond any demo substrate (10³–10⁵). **The Pi is
settle-depth-bound, not RAM-bound** (`THROUGHPUT_BENCH_2026-07-05.md:225-247`). This
is the whole strategic point: the compute wall *quantifies what analog buys* — a
native oscillator array relaxes to its fixed point in one physical $\tau_{\mathrm{relax}}$,
independent of $N^*$, so the 2000+-iteration digital settle collapses to a single
continuous relaxation. The digital demo is the FLOOR (worst-case hardware paying an
$N^*$-fold emulation tax); analog is the CEILING — **aspirational, not in our hands**
(`OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:283-323`).

**Reproduce.**
```
cd lattice_engine
cargo build --release --no-default-features --bin kuramoto_throughput_bench
./target/release/kuramoto_throughput_bench            # JSON to stdout
cd foundation/experiments/ep_vehicle && python3 throughput_bench.py
```

---

## 9.6 The failure-modes ledger (hard-won operational lore)

Every entry here cost the program real time. Cite them in your run logs so the next
instance does not re-pay.

**F-1 — the LR-schedule trap (cold-init singularity).** A cosine LR schedule that
scales to `max_steps` keeps the LR at ~99% of base through ~20% of a short run, so
Q/K drift faster than the lattice adapts → attention collapses to one-hot → forward
activation explodes → gradient explodes (observed step ~2425 at 25K). **Fix:**
`--lr-warmup-steps 250 --lr-cosine-end-step 5000` (default 0 = legacy). The first
clean 25K cold-init after the fix: PPL 62.4, NPD held 50 (4× the prior corrupted-L0
max) (`MEMORY.md` reference_lr_schedule_fix_2026-05-10). This was mis-diagnosed as a
BKT-init-floor problem for a full session — the LR schedule was the actual cause.

**F-2 — the bistable-init fix (the deeper root of F-1).** Heads spawned exactly at
the marginal critical band ($K$ just above $K_{\mathrm{BKT}}$, via
`--l0-head-init-bkt-critical`) are *bistable* under Q/K drift; the softmax flips
one-hot and the activation explodes. CLR correctly excludes bistable heads
($c_{\mathrm{elig}}<\tau_{\mathrm{PLM}}$), so $K_{\mathrm{slow}}$ stays at init
forever. **Fix:** shift the init floor from $K_{\mathrm{BKT}}$ to
$K_{\mathrm{BKT}}\times1.3$ so all heads sit safely above the bistable margin
(`metal_transformer.rs:683`; `MEMORY.md` reference_cold_init_root_cause_2026-05-10).
Confirmed deterministic by a zero-noise run (same spike with noise off).

**F-3 — the $K_{\mathrm{fast}}$-corruption saga (v13b divergence).** The v13b
foundational run **died at step 144550** with $K_{\mathrm{fast}}=3.0$
($\approx 4.7\times K_{\mathrm{BKT}}$) and `per_head_noise=6.222` ($\approx 60\times$
canonical); two recovery attempts failed; `step_125000` was already corrupted
($L_{\mathrm{ntp}}$ 4.5→11.5, worse than uniform, during a dense grad-spike cluster).
Root contributors, all from the LM-23 open items: the conservative `r0_bkt=0.55`
(vs canonical 0.303), A9″ protecting L1 only not L0, and untested-at-long-horizons —
"all bit us" (`MEMORY.md` reference_v13b_divergence_2026-05-18). **Guard for v14:**
a $K_{\mathrm{total}}$ cap, plus the fixes below, before any multi-day run.

**F-4 — grad-spike-skip (the engineering guard that existed but was not wired).** The
runaway is *activations, not weights* — a near-one-hot attention softmax produces a
forward-activation explosion → a $10^6\times$ backward gradient, while `max_w_l2`
stays stable (the missing third diagnostic category at
`metal_transformer.rs:1712`). The guard `--grad-spike-skip-threshold` exists (default
0.0 = disabled); the launcher did not set it. **Set it** (e.g. 100) for long runs;
the prediction "5/5 clean at 25K with `--grad-spike-skip-threshold 100`" held
(`MEMORY.md` reference_l0_corruption_l1_compensation_2026-05-09).

**F-5 — the silent-default-off trap (K_slow fossil).** A canonically-right,
code-correct, synthetically-validated mechanism can run **zero times in production**
because a default CLI flag closes its gate: LM-28 (Mechanism A on L0) early-returns at
`metal_transformer.rs:3329` when `consolidation_rate=0.0` (the default), so
$K_{\mathrm{slow}}$ stays a fossil and CLR structure dissolves every NOISE phase
(`00_CANONICAL_QUANTITIES.md:190-209`). **Before diagnosing "the mechanism has no
effect," audit the launcher's `COMMON_FLAGS` against the gate condition** — the fix is
often one flag, not a redesign. This is the runtime-activation axis of the canonical
registry; check it first.

**F-6 — measure on the LIVE loop, never the stripped path.** `generate_metal`'s L1
settles to ORDERED (spread ≈ 0) even with A9″ + warmup; only the full continual-loop
DRIVE holds CRITICAL. Any substrate measurement on the stripped/snapshot path is
measuring a *collapsed* substrate (this is what invalidated the "readout confirmed by
intervention" claim, Part 8 §8.5). Use the live full-loop frozen-weights vehicle
(`LIVING_MIND_MASTER_HANDOFF.md:2252-2291`). And add an L1-reset between concatenated
articles or your long-range targets are carryover-contaminated (no `reset_phases()`
API exists yet — build it, `EXP_DECODABILITY_PROBE_SPEC_v2.md`).

**F-7 — the settle floor in f32.** The Kuramoto drift is a cancelling f32 sum with a
~$2\times10^{-7}$ rounding floor, so a settle tolerance below ~$10^{-6}$ is
*unreachable* and the loop spins to max-iter. The EP probe settle uses a plateau
detector (stop when the residual stops improving over 200 iters, `parallel.rs:5519-5566`)
and `SETTLE_TOL = 1e-6` (`ep_parity.rs:46-48`). Do not set the tol below the f32 floor.

---

## 9.7 What NOT to do (deprecated paths — DEAD, cite before re-proposing)

These are closed. Re-opening one without a *new* pre-registration that addresses the
recorded failure is wasted effort.

**D-1 — Wilson-holonomy compression: DEAD.** The fiber-bundle §15.2 program tested all
three Wilson-holonomy compression variants and **all failed**; variant C (joint
$W_O+W_Q$) was catastrophic at every rank (`MEMORY.md` reference_wilson_closed)
[REFUTED]. Do not propose Wilson holonomy compression again.

**D-2 — capital-max z=4: DEAD (2026-07-06).** The conjecture that $z=4$ maximizes the
coherence-capital functional $\hat{\mathcal C}=I_\phi\cdot\rho$ is **REFUTED, frozen
verbatim FAIL** — $\hat{\mathcal C}$ is monotone-increasing in $z$ (no interior
maximum); z=4 loses to bcc(z=8) by ~100σ (`Z4_KEYSTONE_VERDICT_2026-07-06.md`, commit
`b2b156b`) [REFUTED]. The *structural* z=4 (the $z\ge d+1$ floor) survives untouched.
The live-but-untested reframing is z=4 as a *constrained-ascent boundary* — do not
re-run the capital-maximization form.

**D-3 — one-sided EP nudge: DEAD.** A one-sided nudge from an unconverged free phase
is DESTROYED — cos ≈ 0.006, pure noise — because it carries the free-phase truncation
error divided by β; only the *symmetric* ±β contrast cancels it at first order
(`EP_BOUNDS_2026-07-03.md:238` §1.5) [MEASURED]. The symmetric nudge is MANDATORY, not
an accuracy nicety. Never ship one-sided.

**D-4 — the thin-MLP readout: INDICTED (do not build more onto it).** The deployed
2-layer MLP on `last_phase_delta` is a thin, token-ω-driven wire on a rich substrate
and has capped the marginal contribution for the whole program (0.510 win rates, ~10%
PPL). It is *implementation drift* — absent from the WordMind spec, which specifies
L1→L0 through Flash B_succ + K_patch (Part 8 §8.5;
`LIVING_MIND_MASTER_HANDOFF.md:2186-2190,2431`). Do not add capacity to the MLP; the
sanctioned directions are the winding/PLM readout (SPEC, gated head-to-head test) and
the COUPLING-style Flash re-key (the KEY side works, 15× chance;
`LIVING_MIND_MASTER_HANDOFF.md:2409`). Note the downgrade discipline: "readout is the
bottleneck" is HYPOTHESIS, not settled — do not lean on it downstream (§8.5, N-2).

**D-5 — field-style meaning injection: DEAD as a mechanism.** Wiring meaning into L1
as an additive listen drive is NULL and source-independent (any field-style pull
fights criticality; `LIVING_MIND_MASTER_HANDOFF.md:2363-2377`) [MEASURED, NULL].
Influence must be COUPLING-style (retrieval / shared manifold), not FIELD-style. Do
not try higher-β field injection to "break through" — it collapses criticality.

**D-6 — harmonic (ω-restored) memory, and finite-T basin credit: both DEAD as
memories.** Restoring ω to open a harmonic-circulation memory gives a chaotic Lyapunov
explosion, not an orderly limit cycle (`OMEGA_VEHICLE_TEST_2026-07-04.md`, harmonic
memory REFUTED); heating the substrate to recover cross-block temporal credit is
NULL-noresurrect (`BASIN_CREDIT_T_2026-07-04.md`). The temporal-carry gap is real and
does not close by adding ω or heat — it needs a *trained recurrence* (the named
frontier), not a physics tweak.

---

## 9.8 Reproduce, end to end

```
# 1. build the candle-free physics binaries
cd lattice_engine
cargo build --release --no-default-features --bin kuramoto_throughput_bench
cargo build --release --bin ep_parity

# 2. the acceptance test — EP parity gate (expect PARITY-CONFIRMED, ~32 s)
cargo run --release --bin ep_parity            # out/ep_parity/ep_parity_results.json

# 3. the settle-kernel throughput (M1 or aarch64)
./target/release/kuramoto_throughput_bench     # JSON to stdout

# 4. the numpy floor + deflation + Pi projection
cd ../foundation/experiments/ep_vehicle
python3 throughput_bench.py

# 5. the critical-Hessian spectrum (deflation factor λ₃, soft-mode count)
python3 -c "import numpy as np, critical_carry_vehicle as cc, ep_vehicle as ev; \
cc.patch_ev(); W=ev.make_weights(np.random.default_rng(42)); \
th,_,_=ev.settle_tol(W,np.random.default_rng(1042).uniform(-np.pi,np.pi,ev.N),0.,None,1e-10,200000); \
print(np.sort(np.linalg.eigvalsh(ev.hessian_free(W,th,0.,None)))[:4])"
```

**Provenance footer.** Kernel `kuramoto.rs:68-121`; graph `graph.rs:186`; EP window +
guards `parallel.rs:5432-5829`; coherence gate `coherence_gate.rs`; parity harness
`bin/ep_parity.rs` + `out/ep_parity/ep_parity_results.json`; canonical $\tau^*$
`spectral.rs:38`; A9′ `a9.rs:16-70`; Fiedler `spectral.rs:334,465`; state layout
`fields.rs:16-24,134-136`; throughput + wall `THROUGHPUT_BENCH_2026-07-05.md`; Pi
model + RAM `OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md`; decalibration erratum
`LM-23_a9pp_topological_noise.md:84-93`; failure lore `MEMORY.md` +
`LIVING_MIND_MASTER_HANDOFF.md`; deprecated paths as cited. Every number carries its
provenance; nothing was rounded up; the correctness gate (settle bias under
certificate; symmetric ±β nudge) is frozen both-way. No git commit performed by this
session (the orchestrator commits).
