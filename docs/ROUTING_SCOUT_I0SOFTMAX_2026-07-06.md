# ROUTING SCOUT — THE I₀-SOFTMAX / MODERN-HOPFIELD ROUTE (2026-07-06)

**Scout S3 of the routing bench.** DESIGN-level scoping only — no full build. Sibling scouts: the
RESONANCE-ROUTING lead (`RESONANCE_ROUTING_PREREG_2026-07-06.md`, in flight) and the attention↔coupling
correspondence (`ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md`). This scout asks whether **exponential-
capacity content-addressing is LATENT in the substrate free energy**, and — the sharpest deliverable —
does the **capacity arithmetic** on the actual routing task to see whether ROUTING-FAILS is a *capacity*
verdict from first principles.

**Honest-label vocabulary (house discipline):** STANDARD-lit · DERIVED-STANDARD · DERIVED · EMPIRICAL ·
EXPLORATORY · DESIGN-CHOICE · CONJECTURAL · HYPOTHESIS · REFUTED-BY-ANALYSIS. **Never round up. A NULL is
a result.** Both-way falsifiers stated before any run.

---

## §0 THE ONE-PARAGRAPH IDEA, AND THE HEADLINE VERDICT

Ramsauer et al. ("Hopfield Networks is All You Need", arXiv **2008.02217**) showed that dot-product
attention **is** one update of a modern (continuous) Hopfield network whose energy carries a **log-sum-exp**
over the stored patterns — and *that* lse is exactly what buys **exponential** storage capacity. Our free
energy already contains a log-sum-exp: `log I₀(K) = log ∫ exp(K cos θ) dθ` — the von Mises partition
function, **kernel-certified** in Lean (`Foundation/Rung0_Substrate/Bessel.lean:23` def `I0`, `:87`
`hasDerivAt_log_I0`). The seductive hypothesis: *if our energy already has an lse, exponential content-
addressing is latent, and something just needs to read it.*

**HEADLINE (REFUTED-BY-ANALYSIS, with a constructive residue).** The lse in `log I₀(K)` is a sum over the
**continuum of a single site's angle θ** (the normalizer of one oscillator's von Mises marginal) — **not**
a sum over **stored patterns**. Exponential capacity in Ramsauer/Krotov comes from the lse being indexed by
the patterns `μ`; the coupling gain must be **exp of the overlap with each stored pattern**. Pairwise
`cos(θᵢ−θⱼ)` Kuramoto coupling has a **degree-2 (quadratic) energy** ⇒ **classical** associative-memory
capacity, and for *continuous phase* patterns that constant is the **phasor value α_c ≈ 0.038**, *below*
the binary-Hopfield 0.138. The von Mises soft-argmax `R₀ = I₁/I₀` is a **saturating** nonlinearity (bounded
in [0,1)), not a per-pattern exponential amplifier, so putting `log I₀` in the coupling **does not** lift
capacity. **Result: the substrate's native retrieval map is classical, not exp** — and (§2) the routing
task's per-context load **R = 8 exceeds the N = 100 reservoir's classical phasor capacity (~3.8) by ~2×**.
The exp-capacity mechanism is real and worth building, but it is **fast-weights / dense associative memory
IMPORTED** onto the substrate (a fast Hebbian key⊗value write + one settle = one Hopfield update), **not**
latent in the fixed-K free energy.

**Tier of the scout as literally stated ("exp capacity is latent in the substrate free energy"):**
**REFUTED-BY-ANALYSIS.** **Tier of the reframe ("add a physical fast Hebbian write; the settle then *is*
the Hopfield update"):** **CONJECTURAL, and IMPORTED** (not native) — capacity-superior to resonance but
strictly less native. Details, arithmetic, pre-tests below.

### 0.1 Citation ledger (central claim used, and tier)

| # | source | locator | claim USED here | tier |
|---|---|---|---|---|
| H1 | Ramsauer et al., *Hopfield Networks is All You Need* | arXiv **2008.02217**, ICLR 2021 | attention = one update of a modern Hopfield net with energy `E(ξ)=−lse(β,Xᵀξ)+½‖ξ‖²`; update `ξ←X·softmax(βXᵀξ)`; **exponential** storage in pattern dimension; retrieval error exp-small when patterns are **well-separated** (their Thm 3/4, separation `Δᵢ`) | STANDARD-lit |
| H2 | Krotov & Hopfield, *Dense Associative Memory* | arXiv **1606.01164**, NeurIPS 2016 | energy `−Σ_μ F(⟨x_μ,ξ⟩)`; capacity set by the **order of F** — polynomial deg-n ⇒ `∝Nⁿ⁻¹`, **F=exp ⇒ exponential**. This is the exact lever: capacity lives in the per-pattern nonlinearity | STANDARD-lit |
| H3 | Hopfield 1982; Amit–Gutfreund–Sompolinsky, *Phys. Rev. A* **32**, 1007 (1985) | AGS replica | binary Hopfield capacity `α_c ≈ 0.138 N` (degree-2 energy) | STANDARD-lit |
| H4 | Noest, *Phasor neural networks*, NIPS 1988; Cook, *J. Phys. A* **22**, 2057 (1989) "Q-state" | phasor / clock model | **continuous-phase (XY/phasor)** associative memory capacity is *below* binary; `α_c ≈ 0.03–0.05`. Corroborated in-session (§2.3, knee ≈ 0.038) | DERIVED-STANDARD |
| H5 | Schmidhuber, *Learning to control fast-weight memories*, Neural Comp. **4**(1) 131 (1992); Schlag–Irie–Schmidhuber, arXiv **2102.11174** (2021) | fast weights ⇄ linear attention | a **transient outer-product write** `ΔW=Σ v⊗k` is a content memory; retrieval = one read. This is the physical form of the "import" | STANDARD-lit |
| H6 | von Mises / Bessel identity | `Bessel.lean:23,27,87`; `COHERENCE_FIRST_FOUNDATION.md §3 (A_K)`; LT-60 | `log I₀(K)=log∫exp(K cosθ)dθ`, `d/dK log I₀=R₀=I₁/I₀`; kernel-proven, no axiom | DERIVED (in-tree, PROVEN) |
| H7 | Nunley, arXiv **2606.11585** (2026), Lemma 2 (torus) | via `ATTENTION_CORRESPONDENCE_PREREG:95` | the attention **value update = one Kuramoto coupling step** for fixed weights `aᵢ=Σⱼ Aᵢⱼ sin(θⱼ−θᵢ)` — the map that makes "one settle ≈ one Hopfield update" precise on the circle | STANDARD-lit (map) + CONJECTURE-ours (our operator) |

---

## §1 (a) THE MATH MADE PRECISE — WHERE THE lse LIVES, AND WHAT READS IT

### 1.1 The modern-Hopfield energy (the thing we want)

For stored patterns `X = [x₁ … x_P] ∈ ℝ^{d×P}` and query/state `ξ ∈ ℝ^d` (H1):

```
E(ξ) = −lse(β, Xᵀξ) + ½ ξᵀξ + const,     lse(β, z) = β⁻¹ log Σ_{μ=1..P} exp(β z_μ)
ξ_new = X · softmax(β Xᵀξ)           # ONE update ≡ one attention layer (Q=ξ, K=V=X)
```

The lse is indexed by **the stored patterns μ**. Its gradient gives softmax weights
`p_μ = exp(β⟨x_μ,ξ⟩)/Σ_ν exp(β⟨x_ν,ξ⟩)` — an **exp gain on the overlap with each pattern**. That per-
pattern exp is *the entire source of exponential capacity* (H2 makes this explicit: capacity = order of the
per-pattern nonlinearity `F`; `F=exp` ⇒ exponential).

**Separation condition (H1, translated to phases — §1.4).** Pattern `x_i` is a fixed point with
exp-small error iff its separation `Δ_i = ⟨x_i,x_i⟩ − max_{j≠i}⟨x_i,x_j⟩` exceeds an `O(β⁻¹ log P)`
threshold.

### 1.2 The substrate free energy (the thing we have)

Single site under a mean field `H_i e^{iΨ_i}`: the Gibbs-equilibrium marginal is **von Mises**
`p(θ) ∝ exp(|H_i| cos(θ−Ψ_i))`, with local free energy `−log I₀(|H_i|)` and mean resultant
`R₀(|H_i|) = I₁/I₀` (`Bessel.lean:23,27`; `d/dK log I₀ = R₀` is `hasDerivAt_log_I0`, `Bessel.lean:87`,
kernel-proven). The **coupled** variational free energy over the torus is

```
F({θ}) = −Σᵢ log I₀(|Hᵢ|) + (double-count correction),     Hᵢ e^{iΨᵢ} = Σⱼ Kᵢⱼ e^{iθⱼ} + drive
```

and the T=0 relaxation actually run by the rig (`ep_vehicle.settle_n`, imported verbatim into
`routing_check.py:336`) is gradient descent on `H = −Σ_{⟨ij⟩} Kᵢⱼ cos(θᵢ−θⱼ)`: each site aligns to
`arg(Hᵢ)`, i.e. `θᵢ ← arg(Σⱼ Kᵢⱼ e^{iθⱼ})`.

### 1.3 The decisive structural mismatch — the lse is over the WRONG index

| object | modern Hopfield (H1/H2) | substrate `log I₀` (H6) |
|---|---|---|
| what the lse sums over | **the P stored patterns μ** | **the continuum of one site's angle θ ∈ [0,2π)** |
| the exp gain | `exp(β⟨x_μ, ξ⟩)` — per pattern | `exp(K cos θ)` — per angle, of ONE linear field `K` |
| the field into a site | **nonlinear**: softmax-weighted `Σ_μ x_μ p_μ` | **linear**: `Σⱼ Kᵢⱼ e^{iθⱼ}` (a plain vector sum) |
| resulting capacity | **exponential** in `d` | **classical**, degree-2 (§2) |

The `log I₀` lse is the **partition function / normalizer of a single oscillator**. It is *integrated out*;
it never appears as a per-pattern gain in the dynamics. One EP settle therefore realizes the **classical**
associative-memory update ("each site soft-aligns to the linear vector sum of its neighbours' phases"),
which is Nunley Lemma 2 (`ATTENTION_CORRESPONDENCE_PREREG:95`, H7) with **V=I and a *linear* affinity** —
*not* the softmax-over-patterns update. Nunley makes "one settle ≈ one Kuramoto step" exact; but the
Kuramoto step it equals is the one whose affinity is a fixed linear coupling, **not** `softmax(βXᵀξ)`.

> **The exp is present but it is the wrong exp.** Capacity is set by the exp *on the pattern overlap*
> (H2), and pairwise-cos coupling has none — its per-pair gain is the *linear* `cos`, giving a degree-2
> energy. `log I₀` supplies the angular soft-argmax (a good *sharpening* nonlinearity) but **not** the
> per-pattern amplification that makes capacity exponential.

### 1.4 Separation on the torus — NOT the blocker

Phase-pattern overlap = the winding/PLM fingerprint inner product `m_{μν} = (1/N) Σᵢ cos(θᵢ^μ − θᵢ^ν)`
(the same object `winding_readout_proto.py` reads). For random patterns each `cos` term has mean 0,
variance ½, so `m_{μν} ~ 𝒩(0, 1/(2N))`, std `1/√(2N)`. **In-session check (EXPLORATORY):** at N=100,
measured cross-overlap std **0.0709** vs predicted `1/√(2N)=0.0707`; typical separation
`Δ = 1 − max_{ν≠μ} m_{μν} ≈ 0.77`. So **random phase patterns are well-separated on the torus** — the
Ramsauer separation condition (H1) is comfortably met. **Separation is not why routing fails.** The blocker
is the **retrieval MAP** (linear/degree-2), which interferes at `P ≳ α_c N` *regardless* of separation.

---

## §2 (b) THE CAPACITY AUDIT — THE SHARPEST DELIVERABLE

### 2.1 The task's binding load (exact, from `routing_check.py`)

- `N_KEY_CLASSES = 24`, `N_VAL_CLASSES = 8` (`routing_check.py:69–70`); chance `1/8 = 0.125`.
- **`R_BINDINGS = 8`** (`:72`): each context holds **8** `(key,value)` pairs that must coexist, then one
  interior query key is content-addressed to its bound value.
- Internal reservoir: `L_INT_VERDICT = 10` ⇒ **`N_INT = 100`** oscillators (`:80`); smoke `N_INT = 36`.
- Operating points `K_int`: disordered 0.30, **critical 0.90**, ordered 3.00 (`:83–85`); `K_int` is
  **fixed** — `make_reservoir` writes the torus at `K_int` and only the *readout* pairs are ever trained
  (`:294–314`). **No mechanism writes the 8 bindings into K.**

### 2.2 Two capacity readings — and which one bites

**Reading A — static attractor storage (the charitable one).** *Suppose* the substrate Hebbian-wrote the
8 bindings as phasor attractors `Kᵢⱼ = (1/N) Σ_μ cos(θᵢ^μ − θⱼ^μ)`. Continuous-phase (XY/phasor) memory
has capacity **α_c ≈ 0.038** (H4), i.e. **P_max ≈ 0.038 × 100 ≈ 3.8** patterns. **R = 8 > 3.8 ⇒ the load
exceeds the reservoir's classical phasor capacity by ~2.1×.** To hold 8 classically you would need
**N ≥ 8/0.038 ≈ 211** oscillators. (Contrast: modern-Hopfield/attention capacity is exponential in the
pattern dimension, so `BETA_ATTN = 30` induction head (`:110,462`) hits **acc = 1.000** — 8 patterns is
trivial for an lse-over-patterns memory. That is *exactly* why the attention baseline ceilings and the
substrate does not.)

**Reading B — the actual mechanism (the one that runs).** `K_int` is context-independent; nothing writes
the 8 bindings anywhere retrievable. The substrate's addressable, context-specific storage is therefore
**≈ 0 slots** — the QLRO "memory" (CONFIRMED, `EDGE_MEMORY_V2`) is a **single fading echo** (one power-law-
decaying trajectory), not 8 addressable slots. This is why the MEMORY-ONLY fading-memory ESN is the
anti-cheat and **fails by design** (`:509`), and why the critical arm fails *with* it.

**Synthesis (the honest capacity verdict).** ROUTING-FAILS is **over-determined**:
1. **No write** (Reading B): effective addressable capacity ≈ 0 — the classical 3.8-pattern budget is not
   even *engaged*.
2. **Even if you add the obvious write** (Reading A), **R = 8 > α_c·N ≈ 3.8** — the classical phasor
   capacity of a 100-oscillator memory is *itself* below the task load. So the naive fix (Hebbian write at
   the current N) would **still fail on capacity**.
3. And the all-pairs static table is under-provisioned anyway: `N_KEY×N_VAL = 24×8 = 192 > N_INT = 100`
   — a fixed associative memory can't even *hold* the mapping table, and the mapping is per-context random,
   so a static table is the *wrong architecture* regardless of size. **Routing needs DYNAMIC binding, not
   more static capacity.**

> **Answer to the scout's central question:** is exp capacity latent? **No.** The measured retrieval map is
> classical (phasor, α_c ≈ 0.038). At the rig's parameters the task load `R = 8` sits **above** the
> reservoir's classical capacity `α_c·N ≈ 3.8`, so the substrate is **architecturally capacity-capped for
> this task** — it can only scale routing *linearly* (`N ∝ R/α_c`), whereas attention scales *logarithmically*
> (`d ∝ log R`). This capacity gap is a **first-principles corroboration** of ROUTING-FAILS (interaction
> **+0.0148 < 0.225** margin; `routing_check_results.json`, commit `7560544`), independent of the readout
> null (SUBSTRATE-NOT-READOUT, commit `9b9b6d9`).

### 2.3 In-session numeric probe (EXPLORATORY — pins the knee; not a frozen verdict)

A ~30-line numpy check ran the **actual** T=0 XY/Kuramoto settle (`θ ← arg(Σⱼ Kᵢⱼ e^{iθⱼ})`) on a Hebbian
phasor memory, N=100, retrieval overlap vs load `α = P/N`:

| α = P/N | P | retrieval overlap | status |
|---|---|---|---|
| 0.020 | 2 | 0.958 | OK |
| **0.038** | **4** | **0.705** | weak (the knee) |
| 0.050 | 5 | 0.622 | weak |
| **0.080** | **8** | **0.331** | **FAIL** ← the task load R=8 |
| 0.140 | 14 | 0.310 | FAIL |
| 0.200 | 20 | 0.271 | FAIL |

The knee is at **α ≈ 0.038** — **classical (phasor), not exponential** (an lse-over-patterns memory would
hold ≫ 0.14N with overlap ≈ 1). At the routing load **P = 8 (α = 0.08)** retrieval has already collapsed
(0.331). Separation held throughout (§1.4). **Both-way reading:** knee at ~0.038 ⇒ classical CONFIRMED
(this scout's REFUTED-BY-ANALYSIS verdict corroborated numerically); had the overlap stayed ≈ 1 past
0.14N, exp capacity would be latent and the literal scout resurrected. It did not.

---

## §3 (c) THE CONSTRUCTIVE MOVE — WHAT UPGRADES CLASSICAL → EXP, AND IS IT PHYSICAL?

Three candidate knobs, adjudicated:

**(c-i) `log I₀` nonlinearity in the coupling instead of linear `sin` — REFUTED-BY-ANALYSIS.** The scout's
own suggestion. `R₀(x) = I₁(x)/I₀(x)` is **monotone, bounded in [0,1), saturating** (`R₀(0)=0`,
`R₀→1`) — a **soft-threshold / squashing** function, *not* an exponential amplifier. Replacing the per-edge
gain `cos` by `R₀(K·overlap)` **sharpens** the classical basins but keeps the energy a **sum of pairwise
terms** ⇒ still degree-2 ⇒ still `α_c`-classical. The exp lives only in the *normalizer* `Z = 2πI₀`, which
is integrated out. **Putting `log I₀` in the coupling does not buy exp capacity.** (It would also move the
BKT fixed point — the entire criticality calibration is pinned to `K_BKT` via `TAU_PLM = R₀(K_BKT)`,
`spectral.rs:33` — endangering the memory phase for no capacity gain. Do **not** pursue this knob.)

**(c-ii) Temperature / β scaling — insufficient.** Lowering T sharpens each von Mises marginal but does not
add pattern-addressability; classical capacity does not exceed `α_c·N` no matter how sharp T is. Sharpening
reduces *within-capacity* retrieval error only.

**(c-iii) A fast Hebbian key⊗value WRITE + one settle — the ONLY route to exp capacity, and it is IMPORTED.**
To get the per-pattern exp (H2) you must evaluate the exp *at each stored binding's overlap*, i.e. give the
site a field `Hᵢ = Σ_μ x_μ · exp(β⟨x_μ, ξ⟩)`. On a Kuramoto substrate the physical realization is a
**two-timescale fast-weight overlay** (H5): at each context event write a transient outer-product bond
`ΔW += γ · e^{iθ_key(p)} ⊗ e^{iθ_val(p)}` into the all-to-all readout block; at query, the T=0 settle over
`W + ΔW` performs `ξ ← ΣV·softmax(β K̂ᵀξ)` — **one Hopfield update = one settle** (Nunley Lemma 2 read at
`V≠I` on a multi-band torus, `ATTENTION_CORRESPONDENCE_PREREG:127–130`, break **B3** — the value projection
that "was the map's off-switch" becomes the cross-band gain that the write supplies).

- **Is it physical?** The write is a **local Hebbian outer product** — legitimate fast plasticity (H5),
  implementable as coupling physics. **But it is a genuinely new mechanism (fast weights), not latent in the
  fixed-K free energy.** So: physical, yes; native/latent, **no — IMPORTED.**
- **Capacity delivered:** exponential (it *is* attention/dense-associative-memory), so `R = 8` becomes
  trivial *provided the write exists and N is not the bottleneck*. This is the honest "what would route."

**The nearest in-tree relative (not the answer, but worth logging):** the engine already has an OFF-by-
default **gauge sector** — per-edge SU(2) links `V_ij` dressing `cos(Δθ) → cos_dressed = (1/3)tr(RᵢᵀV_ijRⱼ)`
(`gauge_ext.rs` header; `living_step_fast.rs:54,69–70`; default `gauge: None` at `living_step_fast.rs:213`).
This is the substrate's existing "coupling becomes a function of a field" machinery — but the gauge link is a
**slow, content-independent** structural field (it crystallizes vortex commitments), **not** a fast content-
dependent transport. It is *not* the routing dof; it is the precedent that "dressed coupling" is already in
the physics vocabulary.

---

## §4 (d) EP-LEARNABILITY & CRITICALITY COMPATIBILITY

**The fast Hebbian KV write is ASYMMETRIC** (`e^{iθ_key} ⊗ e^{iθ_val}`: key-band → value-band ≠ reverse).
EP is valid **only for symmetric K** (force `= −∇H`); the language rig already forked on exactly this
(`EP_GAP_LEDGER_2026-07-03.md §GAP-1:23–30`, DECISION (b): "EP is L1's continual-learning rule" for the
**symmetric** substrate), and the reciprocity guard is named down to `parallel.rs:4471–4487` (`k_eff`
desymmetrization) and the reader at `parallel.rs:5038,5074` (App A, `:192–216`). A naive asymmetric write
would **break EP**.

**The two-timescale split rescues it — and it is precisely the split the bench mandates.**
- **SLOW, symmetric, EP-learned:** the reservoir + readout K (the QLRO substrate). Stays symmetric,
  stays EP-eligible, stays at criticality. This is untouched.
- **FAST, asymmetric, NOT EP-learned:** the transient KV write is a **fixed** (non-EP) plasticity rule
  applied at inference; it is *outside* EP by construction, so it never violates the symmetry precondition.
  This matches the bench constraint verbatim ("fast routing not learned by EP, slow symmetric K learned by
  EP").

**Criticality tension (the real cost).** The fast write perturbs the operating point. The critical arm sits
at `K_CRIT = 0.90`, `r_mean ≈ 0.60`, `marginal = true` (`routing_check_results.json` phase certificate). A
write strong enough to seed a retrievable attractor risks pushing the local coupling toward the **ordered**
phase (over-sync, the routing-killing regime). The write gain `γ` must be small and **decay between
contexts** so the transient rides *on* the critical bulk without collapsing it. This is **testable**
(re-run the finite-T phase certificate `em.run_lattice` with writes active) and is the main physical risk of
the route.

---

## §5 (d) THE MINIMAL FALSIFIABLE PRE-TEST (days, not weeks; both-way frozen)

Both pre-tests reuse `ep_vehicle.settle_n` (the T=0 physics) and the frozen `routing_check.py` task
verbatim (import-and-rebind, no fork). No new Lean kernel.

**PRE-TEST 1 — the capacity curve (settles §2 empirically; ~½ day, pure numpy).**
`phasor_capacity_check.py`: Hebbian phasor memory `Kᵢⱼ=(1/N)Σ_μ cos(θᵢ^μ−θⱼ^μ)`, sweep `N ∈ {50,100,200,400}`
and `P`, settle from a noisy copy of pattern 1 with the **same** relaxation the rig uses, measure retrieval
overlap vs `α = P/N`.
- **KILL (classical, expected):** knee at `α ≈ 0.038` (P≈4 at N=100), `R=8` well past it. ⇒ capacity is
  classical, ROUTING-FAILS corroborated from first principles, and "exp latent" is dead. (The §2.3 probe
  already shows this at N=100; PRE-TEST 1 confirms the *scaling* `N ∝ R/α_c` across N.)
- **RESURRECT (exp, would be a surprise):** overlap ≈ 1 out to `α ≫ 0.14`. ⇒ exp capacity latent in the
  bare pairwise settle; re-open the literal scout.

**PRE-TEST 2 — the write-and-scale probe (isolates write-vs-capacity vs deeper deficit; ~1–2 days).**
In `routing_check.py`, add **one** step before the query settle: a transient rank-R fast-weight write
`ΔW = γ Σ_p e^{iθ_key(p)} ⊗ e^{iθ_val(p)}` into the all-to-all readout block; then settle over `W+ΔW`.
Three arms, EP-off (isolate the mechanism):
- **2a** write + settle at **N=100** (capacity-limited): predict PARTIAL, ceiling `~ α_c·N/R ≈ 3.8/8`.
- **2b** write + settle at **N=400** (`α_c·400 ≈ 15 > 8`): predict the interaction **clears** the frozen
  margin (routing appears) **iff** write+capacity is the whole story.
- **2c** re-run the finite-T phase certificate with writes active: predict `r_mean` stays in the critical
  band `(0.45, 0.85)` for small `γ` (criticality survives the write).
- **KILL of the whole route:** if **2b does not route even at N=400**, the deficit is *deeper* than
  write+capacity (the settle cannot read a written binding) ⇒ hand the baton to RESONANCE (the value phase
  is not transportable by the coupling at all) and mark the fast-weight import insufficient.
- **ADVANCE:** if **2b routes and 2a does not**, the capacity story is **quantified** — routing needs
  `N ≳ R/α_c` **and** a write; the constructive path is "fast Hebbian overlay + scaled reservoir," and the
  open question narrows to whether that counts as *the substrate* or *attention bolted on* (the nativity
  axis, §6).

Total: **2–3 days**, no new physics kernel, no frozen-verdict launch (both are EXPLORATORY probes, gated
below the ROUTING/DISSOCIATION verdict machinery).

---

## §6 (e) HONEST TIER + THE COMPARISON AXIS VS RESONANCE

**Tier of this scout.**
- Literal claim ("exponential-capacity content-addressing is LATENT in the substrate free energy"):
  **REFUTED-BY-ANALYSIS** (§1.3 structural mismatch + §2.3 numeric knee + §3 c-i R₀-saturation).
- Reframed claim ("a physical fast Hebbian write makes one settle = one Hopfield update with exp capacity"):
  **CONJECTURAL, and IMPORTED** — high capacity ceiling (it *is* attention), physical (Hebbian fast weights,
  H5), EP-safe via the two-timescale split (§4), but **not native/latent** and criticality-risky (§4).

**The comparison axis vs RESONANCE = NATIVITY × CAPACITY-CEILING.**

| | RESONANCE (frequency/CTC, `RESONANCE_ROUTING_PREREG`) | I₀-SOFTMAX / FAST-WEIGHT (this scout) |
|---|---|---|
| new degree of freedom | ONE native `ω` (Kuramoto-standard); no fast weights | a **fast Hebbian KV write** (fast weights) — new mechanism |
| nativity | **maximal** (ω is textbook Kuramoto; Arnold tongue, Fries CTC) | **minimal** (imports attention's write; "attention bolted on"?) |
| capacity ceiling | **linear** — # resolvable channels `≈ W_bandwidth/Δω` (also a capacity question, Arnold-tongue-limited) | **exponential** — true content-addressing (H1/H2); `R=8` trivial once written |
| does it route? | **OPEN** — the rig tests exactly this | **essentially yes if the write exists** (it *is* the Hopfield update); open only "is it the substrate" |
| EP/criticality | ω is a fixed per-node property, not EP-learned; slow K stays symmetric+critical — **clean** | EP-safe via two-timescale split; **criticality-risky** (write perturbs the operating point, §4) |
| main risk | OMEGA-CHAOS (ω on generic coupling chaoses, `OMEGA_VEHICLE_TEST`); may not route | write may over-sync (leave criticality); may be "not native" |

**They are complementary bench candidates, not competitors.** RESONANCE answers *"can maximally-native
physics route at all, at linear capacity?"* This scout answers *"if native physics can't, here is the
minimal PHYSICAL import that provably routes, WHY it routes (exp capacity, H1/H2), and the first-principles
reason the fixed-K substrate could not (classical α_c ≈ 0.038, load R=8 > 3.8)."* **Recommended sequencing:**
run PRE-TEST 1 immediately (cheap, closes the capacity question for the whole bench); hold PRE-TEST 2 as the
**fallback build** to fire the moment RESONANCE reports — to *complement* a resonance win (does adding a
write raise its capacity ceiling from linear to exp?) or to *replace* a resonance FAIL (the write is the
minimal physical mechanism that routes).

---

## §7 IN-TREE ANCHOR AUDIT (file:line)

| anchor | location | what it certifies |
|---|---|---|
| von Mises lse / `log I₀` | `Foundation/Rung0_Substrate/Bessel.lean:23` (def `I0`), `:27` (`R0`), `:87` (`hasDerivAt_log_I0`) | `log I₀=log∫exp(K cosθ)dθ`, `d/dK log I₀=R₀=I₁/I₀`; kernel-PROVEN (no axiom). **The lse is over angle θ, per site.** |
| routing task params | `experiments/ep_kuramoto/routing_check.py:69–85` | `R_BINDINGS=8`, `N_VAL=8`, `N_INT=L²=100` (`L_INT=10`), `K_CRIT=0.90`, chance 0.125 |
| fixed-K, readout-only | `routing_check.py:294–314` (`make_reservoir`), `:336` (`settle_n`) | K is fixed per operating point; **no binding write**; only readout pairs trained |
| attention baseline = 1 Hopfield update | `routing_check.py:110` (`BETA_ATTN=30`), `:458–475`, comment `:462` "one Hopfield update" | exponential-capacity content router → acc **1.000** (the ceiling) |
| ROUTING-FAILS verdict | `routing_check_results.json` (`interaction_ROUTING=0.01483`, `DISSOCIATION_VERDICT=ROUTING-FAILS`, `acc_attention=1.0`); commit **7560544** | fixed-K substrate does NOT content-route; +0.0148 ≪ 0.225 margin |
| SUBSTRATE-NOT-READOUT | commit **9b9b6d9**; via `RESONANCE_ROUTING_PREREG:` (best-struct 0.155 vs flat-MLP 0.119, Δ_kill 0.036 < 0.15) | routing signal not in the representation, even under rich readout |
| modern-Hopfield = attention | `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:199–200` (Ramsauer 2008.02217), Nunley Lemma 2 `:95`, break **B3** (W_V) `:97,127–130` | the exact map "one settle ⇄ one Kuramoto/attention step"; B3 = the value-projection off-switch |
| EP needs symmetric K | `EP_GAP_LEDGER_2026-07-03.md §GAP-1:23–30`, App A `:192–216`; `k_eff` reciprocity `parallel.rs:4471–4487`, reader `:5038,5074` | EP valid only for symmetric K; the two-timescale split keeps the fast asymmetric write outside EP |
| gauge sector (dressed coupling, OFF) | `lattice_engine/src/gauge_ext.rs` (header, SU(2) `V_ij`, `cos_dressed`); `living_step_fast.rs:54,69–70,213` (`gauge: None` default) | nearest in-tree "coupling = function of a field" — but SLOW & content-INDEPENDENT, not the routing dof |

---

## §8 RECOMMENDATION (one line)

**Fire PRE-TEST 1 now** (½-day capacity curve — closes the "exp latent?" question for the whole bench and
already reads NO at N=100); **stage PRE-TEST 2 as the fallback build** behind RESONANCE. The I₀-softmax idea
as literally stated is **REFUTED-BY-ANALYSIS** (the lse is over angle, not patterns; `R₀` saturates; classical
`α_c ≈ 0.038` puts `R=8` over the N=100 reservoir's capacity — a first-principles corroboration of
ROUTING-FAILS). Its **residue is valuable**: it names the *minimal physical mechanism that would route* (fast
Hebbian KV write = one Hopfield update, exp capacity), tells us that mechanism is **imported not latent**, and
supplies the **nativity × capacity-ceiling axis** on which to judge whatever RESONANCE returns.
