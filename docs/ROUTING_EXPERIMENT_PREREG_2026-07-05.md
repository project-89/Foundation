# THE ROUTING EXPERIMENT — PRE-REGISTRATION (2026-07-05)

**THE DECISIVE COMPUTATIONAL EXPERIMENT.** The arc has proved the substrate **LEARNS** (`FiniteTempEP`,
the spatial gradient is exact, no backprop) and **REMEMBERS** (`EDGE_MEMORY_V2` CONFIRMED: power-law
memory in the QLRO critical phase), and that the homeostat **HOLDS** it at criticality (Edge Law +
`TPD_THEOREM`). The one thing not yet tested: does the substrate do the **COMPUTATION** that
attention does — **content-based associative recall (routing)** — or only learning + memory? The
`EP_VEHICLE_VERDICT` branch-4 finding (EP underperforms BPTT on temporal credit) is the *whisper* of
this gap; this experiment measures it head-on.

Rig: `experiments/ep_kuramoto/routing_check.py`. Reuses the T=0 vehicle physics (`ep_vehicle.py`) and
the finite-T QLRO phase instrument (`edge_memory_v2.py`) VERBATIM (import-and-rebind, the
`critical_carry_vehicle.py:patch_ev()` idiom) — not one physics function is forked.

**STATUS OF THIS DOCUMENT:** THEORY (§0–§2, labeled per claim) + FROZEN PRE-REGISTRATION (§3–§9, never
edited above the freeze line after commit). **NO VERDICT RUN in this document.** The verdict grid is
GATED (twice): (1) on this file being git-committed BEFORE launch
(`routing_check.py:prereg_committed()` refuses `--run` until then), and (2) on the **anti-cheat
battery** (§3.5 / A0) passing at run start (`routing_check.py:run_verdict()` aborts with NO rows if a
positional/frequency shortcut leaks OR the memory-only control does not fail). §10 records the
pre-freeze SMOKE (harness-proof + phase-lock + anti-cheat, harness-only — NOT interpreted).

**Honest-label vocabulary (mandatory, house discipline):** STANDARD-lit / DERIVED / EMPIRICAL /
DESIGN-CHOICE / CONJECTURAL / HYPOTHESIS. Never round up. **A NULL is a result** — here a strong
negative (ROUTING-FAILS) is a *major honest finding*, not a failure of the experiment. Both-way
falsifiers frozen BEFORE any run.

**THE SAME-WORD GUARD IS PARAMOUNT (this is the 6th same-value-wrong-object risk).** "attention ≈
coupling" is a **RHYME** unless there is an EXACT MAP (Q,K,V ↔ lattice objects; softmax affinity ↔
effective coupling; value-mixing ↔ phase update) with a stated **domain of validity** and stated
**BREAK POINTS**. A rhyme dressed as a theorem is the failure mode the referee will hunt. §2 states the
map, its validity, and — loudly — its four break points, and confines every proven statement to the
STANDARD-lit tier. This document **STAGES** the sharp claim; it does not assert it.

---

## §0 THE SHARP CLAIM BEING STAGED (NOT asserted) — and its literature spine

**[CONJECTURAL — the thesis this experiment probes, stated so it is falsifiable]** *Attention is a
single amortized step of interacting-particle / coupling relaxation. A transformer truncates the
synchronizing collapse by **finite depth**; the critical lattice regulates it by **operating at the
edge** — routing WITHOUT collapse.* The experiment does not try to prove this; it asks whether the
substrate, at its critical operating point, can perform the one computation the thesis says it should:
retrieve a value bound to a queried key by content, not position.

The spine is real, cited, and web-verified (§0.1). It is imported as STANDARD-lit — the *published*
results — never as our own proof:

### 0.1 CITATION LEDGER (verified via web search 2026-07-05; arXiv IDs + central claim used)

| # | paper | arXiv | verified central claim USED here | tier |
|---|---|---|---|---|
| C1 | Geshkovski, Letrouit, Polyanskiy, Rigollet — *The emergence of clusters in self-attention dynamics* | [2305.05465](https://arxiv.org/abs/2305.05465) (NeurIPS 2023) | tokens = particles on the sphere; a self-attention layer = one time-step of an interacting-particle ODE; as **t (depth) → ∞ the particles CLUSTER** toward limiting points; the limiting object's type is set by the **spectrum of the value matrix V**; in 1-D the self-attention matrix converges to a **low-rank Boolean** matrix | STANDARD-lit |
| C2 | Geshkovski, Letrouit, Polyanskiy, Rigollet — *A mathematical perspective on Transformers* | [2312.10794](https://arxiv.org/abs/2312.10794) (Bull. AMS 62 (2025) 427–479) | the interacting-particle-system framework; **clustering emerges in long time** = the depth→∞ limit; depth plays the role of time | STANDARD-lit |
| C3 | Ramsauer et al. — *Hopfield Networks is All You Need* | [2008.02217](https://arxiv.org/abs/2008.02217) | the transformer attention map **is the update rule of a modern (continuous) Hopfield network**; it **retrieves a stored pattern in ONE update**; three fixed-point types — (i) global average of all patterns, (ii) **metastable states averaging a SUBSET**, (iii) a single stored pattern | STANDARD-lit |
| C4 | Bai, Kolter, Koltun — *Deep Equilibrium Models* | [1909.01377](https://arxiv.org/abs/1909.01377) (NeurIPS 2019) | a **fixed point** of a weight-tied layer = an **infinite-depth** weight-tied network; solved by root-finding, differentiated implicitly (constant memory) | STANDARD-lit |
| C5 | Dehghani et al. — *Universal Transformers* | [1807.03819](https://arxiv.org/abs/1807.03819) (ICLR 2019) | **weight-tying across depth** = the same map iterated = recurrence-in-depth = "depth is time"; refines each token's representation until it stabilizes | STANDARD-lit |

The four independently make the same identification: **an attention layer is one step of a
weight-tied iterated map (C4, C5); that map is a mean-field particle relaxation on the sphere (C1, C2)
whose infinite-depth limit is CLUSTERING = SYNCHRONIZATION; and a single such step is one associative
(Hopfield) retrieval (C3).** Kuramoto synchronization is the S¹ instance of exactly this relaxation.
That is the RHYME. §2 asks whether it is more than a rhyme — and where it breaks.

---

## §1 WHAT ROUTING IS, AND WHY IT IS NOT MEMORY (the design crux)

**The task must REQUIRE content-routing, not be solvable by memory alone — this is the whole design.**

### 1.1 Definitions [DESIGN-CHOICE, frozen]

- **Memory** (already CONFIRMED, `EDGE_MEMORY_V2`): the state at time *t* retains a fading trace of the
  past — a *query-independent* superposition. A fading-memory reservoir with a fixed linear/nonlinear
  readout computes `out(t) = f( recent inputs )` where the map `f` is **not conditioned on a query**.
- **Routing** (the OPEN question): `retrieve(query, {(kₚ, vₚ)}) = v_{p*}` with `p* = argmaxₚ sim(query, kₚ)`
  — a **query-conditioned, multiplicative selection**. This is the induction-head / associative-recall
  primitive and the operation attention is *for*.

The separator between them is **query-conditioning**: routing needs the readout (or the dynamics) to
select which past binding to emit, keyed on the query. A generic fading-memory reservoir + fixed
readout cannot do this (the well-known reservoir ceiling on multiplicative/flip-flop/binding tasks).

### 1.2 THE TASK — content-addressed associative recall (induction) [DESIGN-CHOICE, frozen]

One example = one *context*: `R` binding pairs streamed as `(k₀,v₀), (k₁,v₁), …, (k_{R−1},v_{R−1})`,
keys **distinct**, values a **bijection** — `R` **DISTINCT** values (a permutation), with **`N_VAL = R`**
so the value SET is ALWAYS all classes (§3.6) — then a **query**: one key `k_q` re-presented (value slot
blanked). **Target = v_q** — the value bound to `k_q` *in this context*.

Three properties make it content-addressed and memorization-proof:
- **Per-context random binding.** The key→value map is redrawn every example, so there is NO global
  map to memorize; the answer lives ONLY in this context's stream. (This is the MQAR / associative-
  recall guarantee: held-out accuracy above chance ⟺ within-context content retrieval.)
- **Content-addressed, not position-addressed.** `q` is drawn uniformly over the **interior** positions
  `{1, …, R−2}` (never the first, never the last), so recency and primacy carry **zero** information.
- **Bijective values kill the frequency channel.** With DISTINCT values and `N_VAL = R`, the value
  multiset is a constant permutation of all classes — value-**frequency** carries **zero** information
  about the target, and any "output a present value" predictor is **exactly chance** (§1.3). (With
  i.i.d. values the target is drawn from the same multiset, so frequency LEAKS — measured `≈0.33` vs
  chance `0.125` in the pre-freeze smoke; the bijection removes this. This is the design crux.)

**Chance = 1/N_VAL = 1/R.** Range structure (for the PARTIAL test): each context records the
**query-to-binding distance** `d = (R−1) − q` (# of distractor bindings streamed AFTER the answer);
accuracy is resolved vs `d` (`R` fixed — a within-`R` range axis, no `N_VAL≠R` value-pool confound).

### 1.3 THE ANTI-CHEAT — why memory-alone provably FAILS (A0, the hard gate) [DERIVED + EMPIRICAL]

If a positive result could be produced by memory alone, "positive" is the CONFIRMED memory result
re-run, not routing. So the verdict is HARD-GATED on a two-part anti-cheat battery
(`routing_check.py:anticheat_battery()`), run BEFORE any verdict row; failure ⇒ ABORT, no rows:

- **(A0-i) Deterministic-shortcut oracles ≤ chance [DERIVED, analytic + smoke-verified].** Four
  parameter-free predictors — **last-value**, **first-value**, **most-frequent-value**, **global-prior**
  — must NONE **exceed** `1/N_VAL + tol` over a large draw (a leak is a predictor that BEATS chance;
  below-chance is safe). Under bijective values with interior `q`: last/first-value predict a
  *different* position's value, which under distinctness **can never equal the target** ⇒ accuracy is
  *exactly 0* (stronger than chance); most-frequent/global-prior are constant on the fixed value set ⇒
  *exactly chance*. Smoke-measured: last=first=0.000, freq=prior≈0.12. This PROVES no positional or
  frequency shortcut exists.
- **(A0-ii) Memory-only learned control FAILS [EMPIRICAL].** A **contractive fading-memory reservoir**
  (spectral radius ρ < 1 — the Jaeger echo-state property, provable fading memory, provably NO
  arbitrary-range binding) driven by the SAME key+value embedding stream, with a trained ridge
  readout, must score **below `MEM_FAIL_CEIL`** (§3.4). A **linear-EWMA** baseline (ridge on an
  exponentially-weighted moving average of value embeddings, timescale swept) is reported as a floor.
  If a pure fading-memory model clears the ceiling, the task leaks memory into routing ⇒ ABORT.

An **edge-of-chaos** ESN (ρ ≈ 1) is deliberately NOT the anti-cheat control (it could itself be a
generic-criticality router — a different hypothesis); A0-ii uses the *contractive* reservoir precisely
because its failure is provable, so the gate is sound.

---

## §2 THE EXACT MAP — Q,K,V ↔ lattice objects, its validity, and its BREAK POINTS

*(This is the same-word guard. Everything PROVEN is STANDARD-lit — the cited papers. Everything we
add is labeled CONJECTURAL/DESIGN-CHOICE. The break points are stated as loudly as the map.)*

### 2.1 The map [STANDARD-lit for the correspondence; DERIVED for the S¹ reduction]

Following C1/C2, a residual self-attention layer acting on tokens `xᵢ ∈ S^{d−1}` is one forward-Euler
step of the mean-field interacting-particle ODE

&nbsp;&nbsp;&nbsp;`ẋᵢ = P_{xᵢ}( Σⱼ Aᵢⱼ(x) · V xⱼ )`,&nbsp;&nbsp; `Aᵢⱼ = exp(β⟨Q xᵢ, K xⱼ⟩) / Zᵢ`,&nbsp;&nbsp; `P_{xᵢ} = I − xᵢxᵢᵀ` (sphere tangent projection),

and depth→∞ ⇒ clustering (the order parameter → 1). Restricting to **S¹** (`d = 2`, `xᵢ = e^{iθᵢ}`),
the tangent projection makes the update a **phase** update and the aggregation reduces to a coupled
`sin(θⱼ − θᵢ)` pull — i.e. **noisy Kuramoto / stochastic XY**, the substrate. The correspondence:

| attention object (C1–C3) | lattice / substrate object | tier |
|---|---|---|
| tokens `xᵢ ∈ S^{d−1}` | oscillator phases `θᵢ ∈ S¹` (the `d=2` restriction) | DERIVED |
| affinity `Aᵢⱼ = softmaxⱼ(β⟨Qxᵢ,Kxⱼ⟩)` | effective coupling `Kᵢⱼ` between oscillators | STANDARD-lit (C1) |
| value aggregation `Σⱼ Aᵢⱼ V xⱼ` | mean-field phase pull `Σⱼ Kᵢⱼ sin(θⱼ − θᵢ)` | DERIVED (S¹) |
| one attention layer | one relaxation step of the settling/Langevin dynamics | STANDARD-lit (C4, C5) |
| depth `L` (# layers) | integration time / # settling steps | STANDARD-lit (C4, C5) |
| depth → ∞ clustering | synchronization, order parameter `r → 1` | STANDARD-lit (C1, C2) |
| ONE Hopfield retrieval (C3) | one settling to a **metastable** basin (subset-average) | STANDARD-lit (C3) |
| metastable subset-average state (C3-ii) | a **per-binding attractor** — the routing carrier | CONJECTURAL |

### 2.2 Domain of validity [DERIVED]

The map is **exact only in the S¹ restriction** (`d = 2`). C1/C2 are stated for general `S^{d−1}`; the
substrate is `d = 2`, so we inherit their theorems only for the phase case. Within S¹, "attention layer
= Euler step of the Kuramoto/XY relaxation" and "depth→∞ = synchronization" are the *published* results,
not ours.

### 2.3 THE FOUR BREAK POINTS (where the rhyme is NOT a theorem — stated loudly) [DERIVED]

1. **Coupling is data-dependent in attention, static in vanilla Kuramoto.** `Aᵢⱼ` is recomputed every
   layer from the *current* `x` (query–key); standard Kuramoto `Kᵢⱼ` is fixed. This is THE break. Our
   substrate reconciles it in a SPECIFIC, limited way: the query key is **clamped onto input
   oscillators**, so the settled state is query-conditioned through the *fixed* coupling — an
   associative (Hopfield, C3) read, NOT a per-layer recomputed softmax. A fixed-coupling reservoir can
   therefore only route bindings that its transient state still holds ⇒ predicts a **short-range /
   capacity ceiling** (the PARTIAL branch), and motivates a learned-`K` escalation if PARTIAL/FAILS.
2. **No softmax normalization.** `Aᵢⱼ` carries a per-token partition `Zᵢ` making it a convex
   combination (a probability); Kuramoto's `Σⱼ Kᵢⱼ sin(·)` is un-normalized. The normalization is
   exactly what makes attention a *selection*; its absence is why routing on the substrate is non-trivial.
3. **No native Q ≠ K ≠ V separation.** Attention has three learned projections; the substrate has ONE
   phase variable per site. We split key vs value onto **disjoint input sub-bands** and read value on an
   output band — an ENCODING CHOICE (DESIGN-CHOICE §3.2), not an emergent property.
4. **Finite depth vs equilibrium.** C1/C2's clustering is the `t→∞` (full-collapse) limit; useful
   attention lives at FINITE depth (pre-collapse). The substrate's analogue of "finite depth" is
   **operating at criticality** (the edge, `EDGE_MEMORY_V2` phase), where relaxation forms metastable
   clusters without collapsing — this is precisely the staged claim (§0), and it is CONJECTURAL.

**Consequence for adjudication.** Break points 1 and 4 are why the 3-phase test is decisive: if the
substrate routes ONLY at criticality (finite-depth analogue) and NOT when synchronized (ordered =
collapse completed = binding destroyed) or incoherent (disordered = no relaxation = binding never
formed), that is the map's prediction realized. If it routes everywhere or nowhere, the rhyme did not
become a mechanism.

---

## §3 FROZEN DESIGN (§3.1–§3.6 are the pre-registration; not edited after commit)

### 3.1 Substrate = the `critical_carry` reservoir, at THREE operating points [DESIGN-CHOICE]

The internal bulk is an `L_INT × L_INT` **2D-XY ferromagnetic torus** reservoir at bond `K_int`
(`edge_memory_v2.lattice_neighbors`), exactly the `critical_carry_vehicle.py` substrate. Input
oscillators are CLAMPED (phase-code drive); output oscillators are FREE. **Fixed** blocks:
input→internal (random, scale `W_IN_SCALE`) and internal→internal (torus `K_int`). **Trainable (the
readout only)**: every pair with an OUTPUT endpoint (internal→output, input→output, output→output) —
the canonical reservoir-computing split (fixed input + fixed reservoir + learned readout). The three
arms share ONE reservoir realization per seed and differ ONLY in `K_int` (the operating point):

| arm | `K_int` | target phase | certified by (§3.3) |
|---|---|---|---|
| **(b-DIS) disordered** | `K_DIS` | incoherent bulk (`r` low, `τ_e` short) | `em.run_lattice` r + τ_e |
| **(a) CRITICAL** | `K_CRIT` | QLRO edge (`r` intermediate, `τ_e` marginal ≥ 5) | the `EDGE_MEMORY_V2`-validated regime |
| **(b-ORD) ordered** | `K_ORD` | synchronized (`r → 1`, collapsed) | `em.run_lattice` r |

Frozen values in §3.6. `K_CRIT` is the `EDGE_MEMORY_V2` / `critical_carry` finite-size marginal edge.
The routing readout runs the **T=0** vehicle relaxation (`ev.settle_n`, the substrate's native
dynamics); the PHASE label is a property of `K_int` and is certified by the **finite-T** instrument —
the identical T-split as `critical_carry_vehicle.py §3.4` (precedent-backed, cited, not novel).

### 3.2 Encoding [DESIGN-CHOICE, frozen] (break point 3, made explicit)

`N_IN = N_KEY_OSC + N_VAL_OSC` split into a KEY band and a VALUE band; `N_OUT` output oscillators.
Frozen phase codes (seed `CODE_SEED`): `PHI_KEY[N_KEY_CLASSES, N_KEY_OSC]`,
`PHI_VAL[N_VAL_CLASSES, N_VAL_OSC]`, a fixed `QUERY_CODE[N_VAL_OSC]` (the blanked value slot at query),
and output targets `PSI_VAL[N_VAL_CLASSES, N_OUT]`. Binding step *p*: clamp KEY←`PHI_KEY[kₚ]`,
VALUE←`PHI_VAL[vₚ]`, carry-settle `N_SETTLE`. Query step: KEY←`PHI_KEY[k_q]`, VALUE←`QUERY_CODE`,
settle; **decode** = nearest `PSI_VAL` to the output oscillators (`ev.decode` idiom).

### 3.3 The two readouts (routing-present vs EP-extractable — separates the whisper) [DESIGN-CHOICE]

- **RIDGE readout (ceiling / "is routing PRESENT in the representation").** Closed-form ridge on the
  query-step settled features `[cos θ, sin θ]` over internal+output sites → `N_VAL` logits, fit on train
  contexts, argmax on held-out. This is the substrate's *fair best shot*: routing-in-the-representation.
- **EP readout (the pre-registered native mechanism).** The mandate's "EP-learned readout": at the
  query step, free-settle, ±`BETA_NUDGE` symmetric nudge of the OUTPUT block toward `PSI_VAL[target]`,
  EP estimate on the readout pairs `(ev.dHdW_pairs(θ⁺)−ev.dHdW_pairs(θ⁻))/2β`, unit-norm `η` step
  (`ev.grad_theta / settle_n / upd_matrix`, VERBATIM). PRIMARY substrate metric.

Reporting BOTH makes the `EP_VEHICLE` branch-4 whisper *testable here*: **RIDGE ≫ EP** ⇒ the substrate
routes but EP under-extracts (a readout-learner gap, not a substrate gap); **RIDGE ≈ EP ≈ high** ⇒
substrate routes and EP extracts it; **RIDGE ≈ chance** ⇒ routing is absent from the representation.

### 3.4 The comparators [DESIGN-CHOICE]

- **(c) ATTENTION baseline — the ceiling to approach.** A single **induction head** on the symbolic
  context: `aₚ = softmax(β_attn ⟨e_k[k_q], e_k[kₚ]⟩)`, output `Σₚ aₚ e_v[vₚ]`, decode = nearest value
  embedding (near-orthogonal embeddings + large `β_attn` ⇒ near-exact retrieval = the analytic
  induction-head ceiling; C3 with one update).
- **(d) MEMORY-ONLY control — must FAIL (A0-ii).** Contractive ESN (ρ = `ESN_RHO` < 1) on the same
  embedding stream + ridge readout; plus linear-EWMA + ridge floor; plus the A0-i oracles.

### 3.5 A0 — THE ANTI-CHEAT HARD GATE (pre-verdict) [frozen]

`anticheat_battery()` runs at verdict start and HARD-GATES: **(i)** all four A0-i oracles within
`ORACLE_TOL` of `1/N_VAL` over `N_ANTICHEAT_CTX` contexts, AND **(ii)** the contractive-ESN control
scores `< MEM_FAIL_CEIL`. Either failing ⇒ `sys.exit`, NO rows. (Mirror of `edge_memory_v2.py` G2.)

### 3.6 FROZEN CONSTANTS

| symbol | value | role |
|---|---|---|
| `N_KEY_CLASSES` | 24 | key vocabulary (≥ R, distinct keys drawable) |
| `N_VAL_CLASSES` | 8 | value vocabulary; **= R (bijective)** ⇒ value-set constant ⇒ **chance = 0.125** |
| `R_BINDINGS` | 8 | bindings per context (interior query set `{1..6}`, 6 distance bins) |
| `N_KEY_OSC / N_VAL_OSC / N_OUT` | 6 / 6 / 6 | key band / value band / output band |
| `N_IN` | 12 | `= N_KEY_OSC + N_VAL_OSC` |
| `L_INT` (verdict / smoke) | 10 / 6 | internal torus side ⇒ `N_INT` = 100 / 36 |
| `K_DIS / K_CRIT / K_ORD` | 0.30 / 0.90 / 3.00 | disordered / **critical edge** / ordered operating points |
| `W_IN_SCALE` | 0.30 | fixed input→internal reservoir scale |
| `ANCHOR / BETA_NUDGE / ETA` | 0.25 / 0.003 / 0.05 | inherited (`ep_vehicle`): PD clamp / EP nudge / step |
| `N_SETTLE` (verdict / smoke) | 60 / 30 | T=0 settling steps per stream event |
| `N_TRAIN_CTX / N_HO_CTX` (verdict) | 4000 / 2000 | readout train / held-out contexts |
| `EP_EPOCHS` (verdict) | 20 | EP-readout passes |
| `RIDGE_LAMBDA` | 1.0 | ridge regularizer |
| `ESN_UNITS / ESN_RHO` | 200 / 0.90 | contractive memory-only reservoir (provable fading memory) |
| `SEEDS` (verdict) | {101, 102, 103} | fresh seeds (NOT the `ep_vehicle` {42,43,44}) |
| `ORACLE_TOL / N_ANTICHEAT_CTX` | 0.03 / 4000 | A0-i chance tolerance / draw |
| `MEM_FAIL_CEIL` | chance + 0.10 | A0-ii memory-only fail ceiling |
| `PEAK_MARGIN` | 0.15 | criticality-peak margin |
| `APPROACH_GAP` | 0.15 | max (attention − critical) for "approaches" |
| `BEAT_MEM_MARGIN` | 0.15 | min (critical − memory-only) |
| `ABOVE_CHANCE` | 0.10 | min (acc − chance) to be "routing at all" |
| `PARTIAL_DECAY` | 0.15 | far-range acc drop that flags PARTIAL |

(Operating-point `K` values and the r/τ_e phase-bands are VERIFIED in the §10 smoke and frozen here; if
a band misses, the smoke prints the measured r and the constant is corrected BEFORE the freeze commit.)

---

## §4 FROZEN OBSERVABLES

Primary substrate metric: **held-out routing accuracy** at each operating point, **EP readout**
(RIDGE reported alongside). Comparators: `acc_attn` (ceiling), `acc_mem` (memory-only, must be low).
Range-resolved: `acc(d)` vs query-to-binding distance (`R` fixed). Anti-cheat: the four oracle
accuracies and the ESN/EWMA accuracies. Phase certificate: per-`K_int` `r_mean`, `τ_e`, marginal flag.

---

## §5 THE FROZEN VERDICT RULE — both-way tokens (decided BEFORE any run)

Let `c = acc_crit` (EP, primary), `o = acc_ord`, `s = acc_dis`, `A = acc_attn`, `M = acc_mem`,
`ch = 1/N_VAL`, and `Δfar = acc(near) − acc(far)` at criticality. `routing_check.adjudicate_routing()`:

- **ROUTING-AT-CRITICALITY** — `(c − ch) ≥ ABOVE_CHANCE` **AND** `c − max(o,s) ≥ PEAK_MARGIN` **AND**
  `A − c ≤ APPROACH_GAP` **AND** `c − M ≥ BEAT_MEM_MARGIN`. *Recall works at the edge, fails
  ordered+disordered, approaches the attention baseline, beats memory-only ⇒ **the substrate computes
  like attention at its operating point**.*
- **ROUTING-FLAT** — `(c − ch) ≥ ABOVE_CHANCE` but `c − max(o,s) < PEAK_MARGIN` (works everywhere) OR
  `c − M < BEAT_MEM_MARGIN` (memory-only also clears it). *Works everywhere or nowhere-special ⇒ **not
  the criticality mechanism**.*
- **ROUTING-FAILS** — `(c − ch) < ABOVE_CHANCE` (and no operating point clears chance). *The lattice
  cannot content-route at ANY phase ⇒ **attention's computation is IRREDUCIBLE for the substrate**; the
  transformer is genuinely needed for routing — a MAJOR honest negative.*
- **PARTIAL** — routing peaks at criticality (`c` above chance, peaked) **but** `Δfar ≥ PARTIAL_DECAY`
  (short-range only; accuracy decays to chance for far bindings — large query-to-binding distance `d`).
  *The RC computational ceiling, mirroring the memory ceiling.*

Robustness: single-seed-removal re-adjudication (branch-flip ⇒ token annotated "seed-removal flip"),
mirroring `ep_vehicle §8`. RIDGE-vs-EP split reported with every token (§3.3 disambiguation).

---

## §6 WHAT WOULD CHANGE EACH TOKEN (pre-committed reading)

- **ROUTING-AT-CRITICALITY** ⇒ the substrate does attention's *computation*, not just learning+memory;
  the staged claim (§0) graduates from CONJECTURAL to EMPIRICAL-supported (still not "proven"; §2 break
  points stand). Escalation: learned-`K` (does structure raise the ceiling toward `A`?).
- **ROUTING-FLAT** ⇒ routing is not a criticality phenomenon on this substrate (generic-reservoir or
  no-op); the edge is not privileged for routing. The memory↔routing distinction may be ill-posed here.
- **ROUTING-FAILS** ⇒ honest negative: fixed-coupling-at-criticality cannot route; break point 1
  (static vs data-dependent coupling) is load-bearing ⇒ the next experiment MUST make coupling
  data-dependent (learned/plastic `K`) or concede routing is irreducible to this substrate.
- **PARTIAL** ⇒ the RC ceiling; quantify the range and test whether learned/plastic `K` extends it.

## §7 SCOPE / NON-CLAIMS [honest]

This STAGES and PRE-REGISTERS. It does not prove §0. The map (§2) is exact only on S¹ and only for its
STANDARD-lit rows; the four break points are unresolved by design. A positive is evidence the substrate
*can* route at criticality on THIS task at THIS scale — not that attention *is* Kuramoto. The
finite-T-certified / T=0-run split (§3.1) is inherited, not re-derived. Fixed-coupling is the weakest-
but-cleanest substrate variant; learned-`K` is the pre-declared escalation, not run here.

## §8 GATE MECHANISM

`routing_check.py:prereg_committed()` (copied from `edge_memory_v2.py:1093`): resolves this file
relative to `foundation/`, requires it `git ls-files`-tracked AND `git diff HEAD` clean, else refuses.
`--run` additionally needs `--confirm-verdict` AND the A0 battery (§3.5) passing. `--smoke` (default)
never touches the gate except to report it.

## §9 REUSE LEDGER (import-and-rebind, no fork)

`ev = ep_vehicle`: `grad_theta, settle_n, step_of, dHdW_pairs, upd_matrix, decode, cost, init_state,
ANCHOR/BETA/ETA` (ep_vehicle.py:150–345). `em = edge_memory_v2`: `lattice_neighbors, run_lattice,
phase_two_time_acf_unbiased, lambda_mem, TAU_MARG_TIME, SAMPLE_EVERY, DT` (edge_memory_v2.py:160–508).
`patch_ev()` rebinds `ev`'s globals to this layout (critical_carry idiom). Nothing physics is copied.

---
<!-- FREEZE LINE — nothing above this line is edited after the git commit that registers this prereg. -->

## §10 PRE-FREEZE SMOKE (harness-proof only — NOT interpreted; filled from `routing_check.py --smoke`)

Recorded here after the smoke runs and BEFORE the freeze commit. The smoke proves ONLY: (a) the task
generator emits genuinely content-addressed items; (b) the A0-i oracles are provably at chance and the
A0-ii memory-only control fails (the anti-cheat holds); (c) every arm runs mechanically on tiny sizes;
(d) each operating point sits at its target phase (measured `r`, `τ_e`); (e) the gate refuses `--run`
until this file is committed; (f) an honest runtime projection for the frozen verdict grid. **No verdict
number is produced or interpreted by the smoke.**

- SMOKE STATUS: `routing_check.py --smoke` ⇒ **ALL PASS** (1.5 s), `smoke_pass=true`,
  `experiments/ep_kuramoto/routing_check_results_smoke.json`. Harness-proof only — NOT interpreted.
- **(a) content-addressed** [A]: oracles last=**0.000** first=**0.000** freq=**0.131** prior=**0.131**
  (chance 0.125; leak == exceeds chance) ⇒ PASS. Bijective values ⇒ positional oracles exactly 0,
  frequency/prior exactly chance, as §1.3 predicts.
- **(b) anti-cheat HARD GATE** [A0]: oracles all ≤ chance (last=first=0.000, freq=prior=0.120) AND
  memory-only FAILS — **ESN+ridge = 0.139**, **EWMA+ridge = 0.128** (both < ceil 0.225, ≈ chance) ⇒
  A0 **PASS**. A positive cannot be the memory result re-run.
- **(c) phase-lock** [C] (finite-T instrument, `L=6` smoke, burn shrunk — verdict uses the full
  instrument): `r_mean` **disordered 0.240** < **critical 0.726** < **ordered 0.939** (monotone,
  spans the bands `R_DIS_MAX=0.45` / `R_ORD_MIN=0.85`, critical strictly between) ⇒ PASS. (τ_e is
  censored at the short smoke record for critical/ordered — resolved by the full verdict instrument;
  the r-ordering is the robust discriminator and is what the smoke gates on.)
- **(d) arms run mechanically** [D] (tiny `L=6`, 60/40 contexts, 1 EP epoch — NOT a verdict): substrate
  ridge {dis 0.050, crit 0.050, ord 0.150}, EP(crit) 0.200; **attention 1.000** (the analytic ceiling);
  memory-only {ESN 0.100, EWMA 0.125} ⇒ every arm executed, `ran=true`.
- **(e) gate** [GATE]: `--run` refused — `prereg_committed()=False` ("not git-tracked") until this file
  is committed by the orchestrator.
- **(f) runtime projection** [E]: sec/context-run(`L=10`) ≈ 4.4e-3, `2.23e6` substrate context-runs ⇒
  **≈ 2.8 h** for the frozen verdict grid (EP-readout loop dominates; certificate/attention/memory small).
</content>
</invoke>

---

## §11 REFEREE-REQUIRED AMENDMENT (2026-07-05, BEFORE freeze/gate) — the memory/routing DISSOCIATION

The referee flagged a load-bearing confound: the memory-only ESN control (arm d) proves the task is
not *recency*-solvable, but it does NOT prove that the **critical arm's win over the off-critical
arms isolates ROUTING from the QLRO MEMORY the arc already proved** (`EDGE_MEMORY_V2`). The critical
arm has both better memory AND conjectured routing; the off-critical arms co-vary memory with routing.
So "critical wins" is, as frozen, confounded. This amendment adds the dissociation and is part of the
FROZEN design (the verdict gate requires the rig to implement it).

### 11.1 The 2×2 dissociation (memory held constant by design)
Add a **MEMORY-CONTROL TASK** run on the SAME lattice arms (a-critical / b-ORD / b-DIS), identical
substrate, identical memory:
- **ROUTING task** (existing §3.2): the answer is **content-addressed** — the value bound to the
  query KEY, which appeared at a random middle position ⇒ requires selecting the key-matched item.
- **MEMORY-CONTROL task** (new): the answer is **position-addressed** — the value at a FIXED, known
  lag Δ from the query (`MEM_CTRL_LAG`), same stream statistics, same value alphabet, same settle
  budget. Requires matched memory depth, requires NO content-routing (recency/position suffices).

**Pre-registered routing metric = the INTERACTION (not the main effect):**
`ROUTING := [acc_a(routing) − acc_offcrit(routing)] − [acc_a(memory-ctrl) − acc_offcrit(memory-ctrl)]`
where `acc_offcrit = max(acc_b-ORD, acc_b-DIS)` per the §5 phase-sweep convention.

- If the critical arm's advantage is the SAME on both tasks ⇒ `ROUTING ≈ 0` ⇒ the critical win is
  **MEMORY, not routing** (the confound realized — a genuine, honest negative for the routing claim).
- If the critical advantage is LARGER on the routing task ⇒ `ROUTING > MEM_MATCHED_MARGIN` ⇒ the extra
  is content-routing with memory held constant.

### 11.2 Amended frozen tokens (supersede §5 for the criticality claim)
- **ROUTING-AT-CRITICALITY** requires: A0 anti-cheat PASS · critical arm beats chance on the routing
  task · **AND `ROUTING > MEM_MATCHED_MARGIN`** (the interaction, memory dissociated) · AND critical
  approaches the attention baseline.
- **MEMORY-CONFOUND** (new token): critical wins the routing task but `ROUTING ≈ 0` ⇒ the win is the
  already-proven QLRO memory, not routing. Reported plainly; does NOT support the correspondence.
- ROUTING-FLAT / ROUTING-FAILS / PARTIAL as in §5, each additionally requiring the interaction read.

### 11.3 Frozen constants (this amendment)
`MEM_CTRL_LAG = 4` (fixed query→answer lag for the memory-control task) · `MEM_MATCHED_MARGIN =
chance + 0.10` (the interaction must clear this) · the memory-control task shares `CODE_SEED`,
alphabet, `N_SETTLE`, arms, and readouts with the routing task; ONLY the answer-selection rule differs.

### 11.4 Rhyme-guard note (mirrors the correspondence doc)
The three phases (b-DIS / a / b-ORD) are a BKT/QLRO K-sweep, NOT a mean-field Kuramoto sync sweep;
the "critical = 2/π" is the substrate's own BKT edge (`EDGE_MEMORY_V2`), used as an operating point,
not imported from Geshkovski. T2 must report the achieved `r`/`τ_e` per arm to certify the phases
land where nominally forced (referee measurement punch).

**BUILD STATUS:** the rig (`routing_check.py`) currently implements the routing task + arms a/b/c/d;
the MEMORY-CONTROL task (§11.1) + the interaction adjudicator (§11.2) are the REQUIRED remaining build
before the verdict gate fires. This corrected prereg is frozen as of this commit; the verdict cannot
run until the rig matches it (the gate mechanism enforces prereg-committed-clean).
