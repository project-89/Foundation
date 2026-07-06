# ROUTING SCOUT — FAST-WEIGHT / ASYMMETRIC COUPLING (S2, 2026-07-06)

**WHAT THIS IS.** A **DESIGN-LEVEL SCOUT**, not a build and not a frozen pre-registration. It scopes
ONE candidate mechanism for the open routing problem — the **asymmetric fast weight** (attention *is*
fast weights; Schmidhuber 1992; Ba et al. 2016; Schlag et al. 2021) — laid over the substrate as a
transient, state-computed coupling `A_ij(t)` on top of the slow learned symmetric `K`. It delivers the
five things a scout owes: (a) the mechanism made **precise** (equations, what routes, why
content-dependent); (b) why it is the **direct transcription** of attention into the phase substrate
(QKᵀ = the asymmetric outer product; the fast weight `A` is where `W_V` lives); (c) the
**EP-learnability / criticality** analysis (the crux); (d) **capacity** (honest — the classical ceiling
may reappear); (e) the **minimal falsifiable pre-test** + honest **tier and comparison axis vs
resonance**. No verdict is run here. No git commit.

**THE BENCH THIS SERVES (established facts, not re-litigated).**
1. **ROUTING-FAILS** (foundation commit `7560544`, frozen §11 of `ROUTING_EXPERIMENT_PREREG`): the
   critical fixed-`K` Kuramoto substrate does **not** content-route. `routing_check_results.json`:
   `interaction_ROUTING = 0.0148` (`<< PEAK_MARGIN = 0.15`), `adv_routing_crit_minus_offcrit = 0.007`,
   `acc_critical_ridge = 0.1482` (chance `0.125`), `acc_attention = 1.0`. The attention oracle solves it
   perfectly; the substrate sits at chance.
2. **SUBSTRATE-NOT-READOUT** (commit `9b9b6d9`, `winding_readout_proto_results.json`): even the best
   *structured* readout (windings/PLM/Fiedler) does not recover routing — `best_struct 0.155` vs
   `flat-MLP 0.119`, `Δ_kill 0.036 < 0.15`, `witness 0.031 < 0.10` → gate **FAIL**. The routing signal is
   **not in the representation**. (Memory on the same instrument was PARTIAL/PASS — the substrate
   *remembers*.)
3. Certified statement: **fixed-topology, symmetric-cosine Kuramoto at criticality REMEMBERS but does
   NOT content-route.** Memory = state on a fixed graph (QLRO, certified). **Routing = the graph/transport
   becoming a function of CONTENT** — a degree of freedom the fixed symmetric substrate lacks.
4. The **RESONANCE** scout (`RESONANCE_ROUTING_PREREG_2026-07-06.md`) is the LEAD candidate (frequency
   channel / Arnold tongue / communication-through-coherence, in flight). **These scouts are the bench**:
   scoped now so the next build starts the moment resonance reports — to *complement* a resonance win or
   to *replace* a resonance FAIL. The resonance prereg's own `RESONANCE-FAILS` token names the fallback
   list verbatim: *"an IMPORTED mechanism (learned/plastic asymmetric K … a gauge/vortex channel; **a
   fast-weight asymmetric bond**)"* (`RESONANCE_ROUTING_PREREG §7`). **This scout is that entry, pre-worked.**

**THE HARD CONSTRAINTS any mechanism must respect (from the bench).**
- **EP-learnability needs SYMMETRIC coupling during LEARNING** (`k_eff` reciprocity, `EP_GAP_LEDGER`
  App A). Inference-time transport MAY be asymmetric/fast (the two-timescale split: fast routing not
  learned by EP; slow symmetric `K` learned by EP).
- The substrate must **STAY at criticality** (the memory phase; the chaos guard from `OMEGA_VEHICLE`).
- The readout sees **PHASE STATE only** (frequency/weight labels are forbidden — the same-word guard).

**Label discipline (house style, mandatory — never round a tier up):** `STANDARD-lit` (cited,
web-verified) · `DERIVED` (algebra from a STANDARD result or our substrate definitions, shown here) ·
`DERIVED-STANDARD` (algebra from a cited standard result) · `CONJECTURE-ours` (proposed for *our*
operator, not proven) · `EMPIRICAL` (a measured in-tree number) · `DESIGN-CHOICE` · `HYPOTHESIS`. **A
rhyme is not a theorem. A NULL is a result.**

**THE HONEST HEADLINE (stated first, not buried).** The fast weight is the **MOST DIRECT** transcription
of attention into the substrate — QKᵀ *literally is* an asymmetric outer product, and "attention is fast
weights" is a textbook equivalence (Schlag et al. 2021, STANDARD-lit). It is simultaneously the **LEAST
NATIVE** candidate on the bench: it adds a **non-reciprocal force** the Kuramoto substrate does not have,
which is exactly the object the EP reciprocity guard forbids and exactly the object a symmetric-cosine
energy can never produce. **The asymmetry that makes it attention and the asymmetry that breaks EP are
the same object** (§1.3, the load-bearing lemma). So the fast weight buys directness at the price of
nativeness and of clean EP coverage — an imported mechanism dressed in phases. This scout says that
plainly and works out exactly what survives.

---

## §1 THE MECHANISM, MADE PRECISE — (a)

### 1.1 The substrate baseline (the thing that FAILS to route) [EMPIRICAL + DERIVED]

The substrate relaxes phases by gradient descent on the Kuramoto energy with a **symmetric** learned
coupling `K` (`ep_vehicle.py:163` `grad_theta`, `:174` `settle_n`):

&nbsp;&nbsp;`H(θ; K) = −Σ_{i<j} K_ij cos(θ_i − θ_j)`,&nbsp;&nbsp;`K_ij = K_ji`,

&nbsp;&nbsp;`θ_i ← θ_i − τ · ∂H/∂θ_i = θ_i + τ · Σ_j K_ij sin(θ_j − θ_i)`.

This is the *whole* routing substrate (`routing_check.py:329` `run_to_query` → `ev.settle_n`). It
REMEMBERS (state on the graph) but does NOT route (bench fact 3). Content enters only as the initial
phase pattern; the *transport operator* `K` is content-independent and symmetric.

### 1.2 The fast rule [DERIVED — the construction; STANDARD-lit for the attention side]

Add a **transient, state-computed, ASYMMETRIC** coupling `A_ij(t)` laid over the slow `K`, so that the
*effective transport operator* becomes content-dependent:

&nbsp;&nbsp;**force:**&nbsp;`θ̇_i = Σ_j [ K_ij + A_ij(t) ] · sin(θ_j − θ_i)`,&nbsp;&nbsp;**with**&nbsp;`A_ij(t) = g(θ_i) · h(θ_j)`,&nbsp;`g ≢ h`.

The two ingredients:

- **BINDING = the fast outer-product write (Hebbian-instantaneous).** When a key–value pair is presented
  (key-block oscillators driven to phase `θ^k`, value-block to `θ^v`), the fast weight accumulates a
  rank-1 outer product, decaying like Ba et al. 2016's `A(t) = λ·A(t−1) + η·s(t)s(t)ᵀ`:

  &nbsp;&nbsp;`A ← λ·A + η · φ(θ^k) ⊗ ψ(θ^v)`&nbsp;&nbsp;(the write is `O(N)`, one-shot, no gradient).

  `φ`, `ψ` are fixed feature maps of the phase (e.g. `φ(θ) = [cos θ, sin θ]`). `φ ⊗ ψ` with `φ ≠ ψ` is
  the **asymmetric** stamp: it wires the key pattern to *drive* the value pattern, not vice versa.
- **RETRIEVAL = one relaxation under `K + A`.** At query, drive the query key-block to `θ^q`, then run the
  standard settle with the augmented force `K + A(t)`. The asymmetric `A` term transports the value phase
  bound to the matching key onto the output oscillators; mismatched writes contribute little (their `φ(θ^k)`
  is near-orthogonal to the query's). The readout reads the settled **phase field** and decodes the value.
  This is exactly Ba et al.'s "attend to the recent past" — a brief inner relaxation loop under the fast
  weights — and exactly Schlag et al.'s linear-attention read `out = φ(q)ᵀ W_fast` with
  `W_fast = Σ_j φ(k_j) ⊗ v_j`.

**WHY THIS ROUTES AND IS CONTENT-DEPENDENT (the point).** `A_ij(t)` is a function of the *current phase
state*, which is set by the content. The *effective graph of transport* — which oscillator drives which,
and how strongly — is therefore a function of what was written and what is queried, not a fixed learned
constant. That is precisely the reframe's requirement ("routing = the graph becoming a function of
content", bench fact 3), realized by a transient coupling rather than a scalar-per-site (`ω`, the
resonance route) or a slow learned re-training of `K`.

### 1.3 THE LOAD-BEARING LEMMA — asymmetry MUST live in the FORCE, not the energy [DERIVED]

This is the mathematical heart of the whole scout and the reason it is both attention-exact and
EP-hostile.

**Claim.** A coupling that enters through a *cosine interaction energy* can only ever act through its
**symmetric part**; the antisymmetric (query≠key) part is invisible to any energy. Therefore genuine
query/key asymmetry can only be injected **directly into the equation of motion**, which is a
**non-gradient** (non-EP-certifiable) dynamics.

**Proof.** Put an arbitrary (possibly asymmetric) `A` into a cosine energy term,
`H_A = −Σ_{i,j} A_ij cos(θ_i − θ_j)`. Using `∂_θi cos(θ_j−θ_k) = −sin(θ_j−θ_k)(δ_{ji}−δ_{ki})`,

&nbsp;&nbsp;`∂H_A/∂θ_i = Σ_k A_ik sin(θ_i−θ_k) − Σ_j A_ji sin(θ_j−θ_i) = Σ_j (A_ij + A_ji) sin(θ_i − θ_j)`,

so the force is

&nbsp;&nbsp;`f_i^A = −∂H_A/∂θ_i = Σ_j (A_ij + A_ji) sin(θ_j − θ_i)`.

The force depends **only on `A_ij + A_ji`** — the symmetric part. The antisymmetric part
`A⁻_ij = (A_ij − A_ji)/2` **cancels identically**. ∎

**Corollary (the two halves are one object).** To get a directed association "present key ⇒ emit value"
that is NOT also "present value ⇒ emit key", you need `A_ij ≠ A_ji` **acting** — i.e. the antisymmetric
part must survive into the force. By the lemma, that is impossible for any energy; the only way is to add
`Σ_j A_ij sin(θ_j−θ_i)` with `A_ij ≠ A_ji` **directly to `θ̇`** (§1.2), which is not `−∇H` for any `H`.
This is the *same* structure as the `settle_omega` harmonic-1-form injection
(`omega_vehicle_test.py:81`: *"NOT a gradient descent when omega≠0"*) — but a directed **coupling**
current instead of a site-drift current.

**This makes B1 and the EP reciprocity guard the same fact.** The attention-correspondence prereg's
break **B1** (`ATTENTION_CORRESPONDENCE_PREREG §2.4`) says the lattice's un-normalized, sign-changing
coupling *"is a genuine object attention does not have"*; the honest map there stops at the symmetric
`K_ij cos(Δθ_ij)`. The fast weight is the **constructive** completion: the antisymmetric `A⁻` is the
piece B1 was missing, and — by the lemma — it is exactly the piece the EP `k_eff`-reciprocity guard
(`EP_GAP_LEDGER` App A) is built to *forbid* during learning. §3 turns that collision into a clean
two-timescale split.

---

## §2 WHY THIS IS THE DIRECT TRANSCRIPTION OF ATTENTION — (b): the exact map, worked

### 2.1 QKᵀ = the asymmetric outer product [STANDARD-lit — Schlag et al. 2021]

Linear (softmax-free) attention is, term by term,

&nbsp;&nbsp;`out_i = Σ_j (φ(q_i)·φ(k_j)) v_j = φ(q_i)ᵀ · [ Σ_j φ(k_j) ⊗ v_j ] = φ(q_i)ᵀ · W_fast`,

with `W_fast = Σ_j φ(k_j) ⊗ v_j` an **additive sum of key⊗value outer products** — the fast weight
(Schlag, Irie, Schmidhuber 2021, *Linear Transformers Are Secretly Fast Weight Programmers*, arXiv
2102.11174: *"a slow net learns … to program the fast weights of another net through sequences of …
additive outer products of self-invented … keys and values"*). The affinity `Aᵢⱼ = φ(q_i)·φ(k_j)` is an
**asymmetric outer product**: `q` and `k` come from *different* learned projections `W_Q ≠ W_K`, so
`Aᵢⱼ ≠ Aⱼᵢ`. **That is the query/key split, and it is exactly `g ≠ h` in §1.2** (`g = φ∘W_Q`,
`h = φ∘W_K`). The symmetric `cos(θ_i−θ_j)` coupling can never produce it — the correspondence prereg's
`W_Q,W_K ⇄ K + cos-gate` row is marked `CONJECTURE-ours` precisely because the slow symmetric gate has no
asymmetric affinity (`§2.2`, break **B4**). The fast weight supplies it directly.

### 2.2 Where `W_V` lives — dissolving break B3 [DERIVED, resolving a CONJECTURE-ours-negative]

The correspondence prereg's sharpest negative is **B3** (`§2.4`): *"For a single scalar phase there is no
analog; V=I is forced. Inserting a generic V … collapses the numeric correspondence from cos=1.000 to
~0"* — the §4 probe measured tangential-cos `+1.000` at `V=I` but `±0.03` (pure noise) at `V≠I`. B3 is
the **weakest link** of the whole attention map. The fast weight is where `W_V` finally has a home, and
the map is exact:

| attention object | fast-weight / substrate object | tier |
|---|---|---|
| affinity `Aᵢⱼ = φ(q_i)·φ(k_j)` (asymmetric, `W_Q≠W_K`) | the fast coupling `A_ij(t) = g(θ_i)h(θ_j)`, `g≢h`, injected in the FORCE (§1.2–1.3) | `DERIVED` (attention side `STANDARD-lit`) |
| value `v_j = W_V x_j` — the **payload** carried by the affinity | the **second factor `ψ(θ^v)` of the outer-product write** (§1.2): the bound VALUE PHASE, a distinct pattern from the key phase | `DERIVED` |
| value-mixing `out_i = Σ_j A_ij v_j` | the retrieval relaxation `θ̇ = (K+A) sin Δθ` transporting `ψ(θ^v)` to the output block | `DERIVED` |

**The resolution of B3, stated exactly.** B3 fails for a *single scalar phase under an energy* because
`V=I` is forced and there is no coordinate to project. The fast weight sidesteps this on two counts: (i)
the payload is a **separate phase pattern** `ψ(θ^v)`, not a re-projection of the key — so "the value" is a
genuinely distinct object the write carries, which is `W_V`'s functional role (mix in a payload the
affinity selects); (ii) the substrate already provides the **role blocks** the write needs — the routing
rig allocates disjoint key / value / output oscillator blocks (`routing_check.py:75-77`:
`N_KEY_OSC=6`, `N_VAL_OSC=6`, `N_OUT=6`), so `φ` reads the key block and `ψ` writes toward the output
block. `W_V` = *the choice of which phase pattern is stamped as the payload and onto which block* —
present and non-trivial in the fast weight, absent in the symmetric single-band energy. **B3's "no
analog" is a statement about the energy formulation; the fast weight is the force formulation where the
analog exists.** (Honest caveat: this uses the role-block structure the rig already has; it does not
conjure `W_V` from a bare scalar phase — it needs the multi-block substrate, which is exactly B3's stated
"unless … a multi-band / multi-harmonic substrate" escape.)

### 2.3 Depth / iteration [STANDARD-lit map, DERIVED here]

Ba et al. 2016 retrieve by a **brief inner relaxation** under the fast weights (a few settling steps),
not a single matmul — identical in kind to the substrate's `settle_n` inner loop. So "one attention
layer" ⇄ "one bounded relaxation under `K+A`", and iterating ⇄ the DEQ/∞-depth limit
(`ATTENTION_CORRESPONDENCE_PREREG` R2, break B6: settle-clock, not depth-clock). The fast weight makes
the R2/R3 map *operational* rather than conjectural, because the retrieval is a genuine relaxation.

**Summary of (b).** The fast weight is the point where the three un-earned pieces of the attention
correspondence — **B1** (asymmetric/sign-changing coupling attention "does not have"), **B3** (`W_V` has
no scalar-phase analog), **B4** (content-routing mechanism is a RHYME) — become **constructive** in one
object: `A_ij = g(θ_i)h(θ_j)` with `g≠h`, written by an outer product, read by relaxation. It is the most
direct transcription because it is *the same equation* as linear attention, not an analogy.

---

## §3 EP-LEARNABILITY & CRITICALITY — (c): the crux

### 3.1 The clean split: `A` is NEVER learned by EP [DESIGN-CHOICE + DERIVED]

The two-timescale split the bench mandates is not a workaround here — it is forced by §1.3 and it is
clean:

- **Slow `K`: symmetric, EP-learned, gradient-flow, criticality-homeostatted.** `K` stays exactly the
  object EP is certified for: `H(θ;K)` with `K_ij=K_ji` ⇒ force `= −∇H` ⇒ EP computes a valid gradient
  (`EP_GAP_LEDGER` Gap-1 decision (b): *"EP is L1's continual-learning rule"* on the symmetric substrate).
- **Fast `A`: asymmetric, COMPUTED not trained — zero learnable parameters in the fast path.** `A(t)` is
  a deterministic outer-product function of the state (§1.2); it has **no weights EP could differentiate
  for**. `g`, `h`, `λ`, `η` are fixed (or, if adapted, adapted slowly by the *slow* loop shaping the
  feature maps — they are hyperparameters of the write, not per-context weights). So EP never learns `A`;
  it learns `K` only.

**What theorem coverage survives, stated exactly.** EP's certificate (the FiniteTempEP / E1 gradient
bound, `EP_BOUNDS`) is a statement about **the parameters of a gradient-flow energy**. It survives
**verbatim for `K`** — provided the EP measurement window sees the **gradient-flow force only**, i.e. `A`
is OFF (or symmetrized) during the two nudged settles. It does **not** extend to `A`, and cannot: `A` is
non-reciprocal (§1.3), so the augmented inference dynamics `θ̇ = (K+A)sinΔθ` is not `−∇` of anything, and
carries **no EP certificate**. This is the honest inference-time clause the bench already anticipated
("inference-time transport may be asymmetric/fast … not learned by EP"). Two concrete regimes:

- **(3.1-a) `A` OFF during the EP nudge (recommended).** Freeze/zero the fast weights during the free +
  clamped settles that EP differentiates. `K`'s gradient stays certified (clean). Cost: `K` is learned in
  the `A`-free energy and does not co-adapt to the fast path — acceptable if `A` is a thin overlay.
- **(3.1-b) `A` ON during settle (EMPIRICAL only).** If `A` is live during the nudge, EP's `K`-gradient
  is **biased by the non-reciprocal force** — the `EP_VEHICLE_VERDICT` **branch-4 whisper**
  (`ATTENTION_CORRESPONDENCE_PREREG §2.4` B4: *"EP learns the equilibrium coupling but not fast
  content-conditioned re-routing"*). Report it as `EMPIRICAL`, not certified. This is the same caveat the
  resonance prereg carries for its ω-driven EP leg (`RESONANCE_ROUTING_PREREG §9`).

**The reciprocity guard applies to `K` only — cleanly.** App A's guard
(`EP_GAP_LEDGER_2026-07-03.md:213-217`) checks `|k_total(e) − k_total(rev[e])| < ε` **and**
`|k_eff_cache(e) − k_eff_cache(rev[e])| < ε`. Under the split, the guard runs on the **stored `K`**
(which stays symmetric, passes) and is **deliberately NOT applied to `A`** (which is asymmetric by
design, would fail — correctly, because `A` is not an EP object). The guard's job is to catch a
*symmetry regression in the EP-learned field*; `A` is out of its scope by construction. The one thing the
build MUST enforce: `A` writes into a **separate field**, never into `k_slow/k_fast/k_eff_cache`, so the
guard's invariant on `K` is never contaminated. (In-tree, App A already lists three directed fields kept
out of the EP path by default — `k_succ`, the gauge sector, PredictiveEnergyCLR — §5; `A` joins that
list.)

### 3.2 Does the asymmetric overlay destabilize criticality? [HYPOTHESIS — the chaos guard, forced]

**The threat is real and named.** A non-reciprocal coupling injects a **persistent current / curl** into
the phase field (there is no potential to relax into — §1.3). This is the same class of object as the
`ω` harmonic 1-form that produced **OMEGA-CHAOS** (`OMEGA_VEHICLE_TEST`: PINNED→CHAOS, positive Lyapunov,
`‖cross‖/‖diag‖ → 10¹⁰⁹`, harmonic-memory REFUTED). Non-reciprocal oscillator couplings are known to
break time-reversal and produce traveling/chiral and chaotic states rather than fixed points
(non-reciprocal phase transitions, Fruchart–Vitelli–Han et al., *Nature* 2021 — STANDARD-lit,
search-surfaced, cited as corroborating not load-bearing). So **the resonance design's chaos guard
applies here verbatim** and is mandatory:

- per cell, over the retrieval settle: order parameter `r` must stay in the critical band; a finite-time
  Lyapunov proxy `FTLE ≤ FTLE_CHAOS`; `‖θ̇‖ < THETADOT_MAX` (the `OMEGA_VEHICLE §3.5` /
  `RESONANCE_ROUTING_PREREG §2.4` battery, reused).
- A "routing" number from a chaotic cell is **not** a pass — it is chaotic mixing masquerading as
  routing, logged as **FASTWEIGHT-DESTROYS-CRITICALITY** (§6).

**The safe window (the crux, may be empty).** The mechanistic hope: `A` is a **weak, rank-limited,
decaying** overlay (`η` small, `λ<1`), a transient rank-1 bump that perturbs the critical relaxation
enough to steer transport without driving the lattice off the QLRO edge. Whether a window exists where
`A` is strong enough to route but weak enough to stay critical is **exactly the open question**, and it
may be empty — that is a real, pre-registerable negative (the `OMEGA_VEHICLE` precedent generalizing to a
structured lattice), not a failure of the test. Sweep `A`-strength; report routing vs criticality at each.

**Contrast with resonance on this axis (important).** Resonance keeps the dynamics a **gradient flow**
(the `ω` drive is a site current, but the coupling stays symmetric-cosine) — its chaos risk is the ω
*drive* magnitude. The fast weight makes the **coupling itself** non-reciprocal — its chaos risk is
structural (the current is in the transport operator, not an external drive). This is a *stronger*
perturbation of the critical phase, so the fast weight's `DESTROYS-CRITICALITY` prior is **higher** than
resonance's. Honest.

---

## §4 CAPACITY — (d): where the phase-outer-product sits (honest — the RC ceiling may reappear)

**The two poles [STANDARD-lit].**
- **Classical Hopfield / linear correlation-matrix memory: `≈ 0.14N`.** An additive Hebbian
  outer-product memory retrieved by relaxation stores `α_c N ≈ 0.138 N` patterns before the crosstalk
  catastrophe (Amit–Gutfreund–Sompolinsky 1985; Hopfield 1982). Capacity scales **linearly** in the
  number of feature neurons.
- **Modern Hopfield / attention: EXPONENTIAL.** Replacing the polynomial interaction with an
  **exponential** one, `F(x)=exp(x)`, gives storage exponential in dimension (Demircigil et al. 2017;
  Ramsauer et al. 2020, *Hopfield Networks is All You Need*, arXiv 2008.02217 — the modern-Hopfield
  update *is* one attention step). The nonlinearity is what breaks the linear ceiling.

**Where the phase-outer-product `A` sits — the honest answer.** The §1.2 fast weight is an **additive**
sum of rank-1 phase outer products, read by **one relaxation**. That is a **linear associative memory**:
it sits at the **classical `≈0.14N` ceiling**, i.e. **the reservoir-computing capacity ceiling
reappears** — the same PARTIAL / short-range-decay ceiling the memory verdicts already hit
(`EDGE_MEMORY_V2`, and the winding-readout memory PARTIAL). Schlag et al. 2021 make this exact diagnosis
about linear attention (*"a memory capacity limitation of recent linearised softmax attention variants"*)
and fix it by replacing the pure additive outer product with a **delta rule**. So the bare fast weight
does **not** buy attention's exponential capacity for free — it buys a directed transport with a
classical capacity budget.

**The escape, and why it CONVERGES with resonance [DERIVED].** To beat `0.14N` the retrieval must be
**multiplicative/exponential**, not additive-linear. The substrate *already contains* the exact kernel:
the **von Mises free energy `log I₀(K)`**, where `I₀(K) = (1/π)∫₀^π e^{K cos θ}dθ`
(`Foundation/Rung0_Substrate/Bessel.lean:23`) is the normalizer of the von Mises distribution
`p(θ) ∝ e^{K cos θ}`, and `d/dK log I₀(K) = R₀(K) = I₁/I₀` is a **theorem**
(`Bessel.lean:87` `hasDerivAt_log_I0`). **`log I₀` is a log-sum-exp over the circle = a continuous
softmax**; `e^{K cos Δθ}` is the **von Mises kernel** = the circular analog of the modern-Hopfield /
attention `exp` kernel (`EntropySpectrum.lean:104` `C = R₀` the von Mises order parameter;
`massGap = −log R₀`). Therefore:

> An **additive** phase-outer-product fast weight → **classical `0.14N`** (RC ceiling reappears). An
> **exponential/von-Mises-kernel** retrieval (soft multiplicative gate `e^{K cos Δθ}`, or a delta-rule
> write) → **potentially exponential** — but that nonlinearity **IS** the modern-Hopfield/resonance
> exp-kernel. The fast weight's only route past the classical ceiling runs *through* the same
> `exp`-kernel the resonance/CTC lead is built on.

**Honest capacity verdict.** The bare asymmetric fast weight most likely re-hits the RC ceiling
(PARTIAL). Its *directedness* (the `W_V`/QKᵀ win of §2) is orthogonal to *capacity*; capacity is bought
only by the exp-kernel, which is not native to the additive outer product and pulls toward the resonance
side of the bench. This is the single most likely way the fast weight underperforms attention even if it
routes.

---

## §5 IN-TREE ANCHOR AUDIT (what exists, file:line)

| object | where | file:line | state |
|---|---|---|---|
| symmetric-`K` Kuramoto force / settle (the routing substrate) | `foundation/experiments/ep_vehicle/ep_vehicle.py` | `grad_theta:163`, `settle_n:174` | LIVE, the baseline that FAILS to route |
| **non-gradient force injection idiom** (where `A` slots in) | `foundation/experiments/ep_vehicle/omega_vehicle_test.py` | `grad_omega:69` (`g − omega`), `settle_omega:81` (*"NOT a gradient descent when omega≠0"*) | LIVE — the exact insertion point; `A sin Δθ` replaces/joins `−omega` |
| routing task + arms + comparators + role-blocks | `foundation/experiments/ep_kuramoto/routing_check.py` | `make_context:173`, `K_DIS/K_CRIT/K_ORD:83-85`, `N_KEY_OSC/N_VAL_OSC/N_OUT:75-77`, `attention_baseline`, `memory_only_control`, `anticheat_battery`, `run_to_query:329` | LIVE, committed ROUTING-FAILS |
| committed FAIL numbers (the A/B anchor) | `foundation/experiments/ep_kuramoto/routing_check_results.json` | `interaction_ROUTING 0.0148`, `adv_routing_crit_minus_offcrit 0.007`, `acc_critical_ridge 0.1482`, `acc_attention 1.0` | the fixed-`K` before-value |
| frequency-blind structured readout grid + adjudicator + margins | `foundation/experiments/ep_kuramoto/winding_readout_proto.py` | feature ladder `feat_*`, `adjudicate_task`, `ABOVE_CHANCE 0.10`, `KILL_MARGIN 0.15` | LIVE — the same instrument that said "not there"; reuse verbatim |
| chaos guard (FTLE / `‖θ̇‖` / `r`-band) | `RESONANCE_ROUTING_PREREG_2026-07-06.md §2.4`; `OMEGA_VEHICLE_TEST §3.5` | — | designed, reusable |
| **EP `k_eff` reciprocity guard** (applies to `K` only) | `foundation/docs/EP_GAP_LEDGER_2026-07-03.md` App A | `:204-217` — `k_eff_cache[e]≠k_eff_cache[rev[e]]` non-reciprocal force (`parallel.rs:4471-4487`); reader no symmetrization (`parallel.rs:5038,5074`); guard `|k_total|,|k_eff|` reciprocity `<ε` | the theorem-boundary `A` must respect (§3.1) |
| **`k_succ` — directed-by-design coupling** (candidate home for `A`) | engine; App A break-path (3) | `EP_GAP_LEDGER:208-209` (*"directed by design, disabled and unwired by default"*) | present, OFF by default |
| **`b_succ` / FlashPlan** — directed key→value bias (deployed asymmetric key-value memory) | `lattice_engine/src/candle_transformer.rs`, `flash_plan_executor.rs` | `candle_transformer.rs:4,10`; `flash_plan_executor.rs:1-29` (`b_succ_horizon[age−1]`) | LIVE (directed READOUT bias, not a coupling — the closest deployed asymmetric assoc-memory) |
| **gauge sector** — SU(2) directed link `V_ij` (asymmetric-coupling home) | `lattice_engine/src/gauge_ext.rs`, `gauge_clr.rs`, `frame.rs` | `gauge_ext.rs:11-13` (`cos_dressed = (1/3)tr(R_iᵀ V_ij R_j)`); App A break-path (1): *"cos_dressed symmetric only if `V_ji=V_ijᵀ`"* | present, `gauge=None` default; relaxing `V_ji=V_ij⁻¹` = an in-tree asymmetric link |
| PredictiveEnergyCLR — asymmetric top-K writer | App A break-path (4) | `EP_GAP_LEDGER:209-210` | PROPOSED, not instantiated |
| von Mises exp-kernel / continuous softmax (capacity escape) | `Foundation/Rung0_Substrate/Bessel.lean`, `EntropySpectrum.lean` | `Bessel.lean:11,23` (`I₀=(1/π)∫e^{K cos θ}`), `:87` (`hasDerivAt_log_I0`); `EntropySpectrum.lean:104` (`C=R₀`) | PROVEN kernel — the `exp`-kernel already in the substrate |

**Reading of the audit.** Nothing needs to be invented from scratch: the *insertion point* (`settle_omega`
idiom), the *task + readout grid* (resonance scout's scaffold), the *chaos guard*, and the *EP boundary*
(App A) all exist. Three in-tree fields are directed-by-design and OFF by default (`k_succ`, gauge `V_ij`,
PredictiveEnergyCLR) — the fast weight `A` is the *fourth* such field, and App A already treats "directed
field kept out of the EP path" as a known category. The `exp`-kernel needed for the capacity escape is a
proven Rung-0 node. **The build is an overlay on existing scaffolding, not a new engine.**

---

## §6 THE MINIMAL FALSIFIABLE PRE-TEST — (c): cheapest kill-or-advance, days not weeks

Two stages; the first is the **cheapest possible kill** and runs in ~a day.

**STAGE 0 — the one-day criticality pre-check (the cheapest kill).** *Does an asymmetric outer-product
`A`, added to the force on the critical arm, STAY at criticality at any strength that also transports?*
Reuse `make_reservoir` (`routing_check.py:294`) at `K_CRIT`; add `A_ij = η·φ(θ^k)h(θ^v)` (a single planted
directed bump); run the free settle with the augmented force (a `settle_fast` cloned from `settle_omega`,
the `−omega` term replaced by `+A sinΔθ`); sweep `η`. Measure, per `η`: (i) directed transport (does the
value-block phase move toward the bound value, and the key-block NOT move toward the value — the
directedness a symmetric cos cannot give); (ii) the chaos battery (`FTLE`, `‖θ̇‖`, `r`-band). **KILL
condition:** if every `η` that produces directed transport also drives `FTLE>0` / `‖θ̇‖`-explosion off the
critical edge → **FASTWEIGHT-DESTROYS-CRITICALITY**, killed in one day (the `OMEGA_VEHICLE` PINNED→CHAOS
pattern on the structured lattice). This is the highest-prior negative (§3.2) and it is the cheapest to
find. A companion deterministic 3-oscillator toy (mirroring the resonance §10 Arnold demo) confirms
directedness (`A_ij≠A_ji` ⇒ key→value transports, value→key does not) with no lattice — mechanism-live
check only, interprets no verdict.

**STAGE 1 — the routing A/B verdict (days, only if Stage 0 survives).** The committed ROUTING-FAILS run
IS the fixed-`K` (`A=0`) arm; the fast-weight arm is the SAME task + SAME readout grid + the `A` overlay.
Pre-registered metric = the **INTERACTION** (fast-weight isolated), against the identical frozen margins
the fixed-`K` version FAILED:

&nbsp;&nbsp;`FASTWEIGHT_GAIN := [best_struct_crit(with A) − ch] − [best_struct_crit(A=0) − ch]`,

with the `A=0` term anchored to the committed witness `0.031` / `Δ_kill 0.036` / `interaction 0.0148`.
Plus (reused verbatim from `routing_check` / `winding_readout_proto`): the anticheat battery (oracles at
chance + memory-only fails, `anticheat_battery`), the memory-held-constant 2×2 dissociation
(`MEM_CTRL_LAG`), the attention oracle ceiling (`acc_attention=1.0`), and the §3.2 chaos guard per cell.
**A cell that is chaotic is not a routing row.** EP-leg reported as `EMPIRICAL` (§3.1-b) alongside the
frequency-blind RIDGE primary.

**Both-way tokens (decided before any run; mirror `RESONANCE_ROUTING_PREREG §7`).**
- **FASTWEIGHT-ROUTES** — critical arm non-chaotic AND clears the fixed-`K`-FAILED margins
  (`witness ≥ 0.10`, `Δ_kill ≥ 0.15`) AND `FASTWEIGHT_GAIN >` margin AND peak-at-criticality AND
  memory-dissociated. ⇒ *the asymmetric fast weight IS a routing mechanism on this substrate; attention's
  QKᵀ/`W_V` transcribes constructively (B1/B3/B4 discharged).* Escalate to capacity (§4: additive vs
  delta-rule scaling).
- **FASTWEIGHT-FLAT** — routes but the SAME with and without `A` (`GAIN ≤` margin) or works off-critical
  too. ⇒ *not the fast-weight mechanism; whatever signal exists was already in the fixed substrate.*
- **FASTWEIGHT-FAILS** — no arm clears the margins at any `A`-strength. ⇒ **major honest negative: even a
  direct asymmetric outer-product does not route here** — the additive fast weight is insufficient;
  routing needs the exp-kernel/delta-rule nonlinearity or full learned re-routing. Converges toward the
  resonance/modern-Hopfield side.
- **FASTWEIGHT-DESTROYS-CRITICALITY** — every routing-capable `A` chaoses the edge (§3.2 / Stage 0). ⇒
  *the non-reciprocal coupling is incompatible with the memory phase on this substrate; the safe window is
  empty* — the `OMEGA_VEHICLE` chaos generalized to a non-reciprocal coupling. (Highest prior; cheapest to
  find.)
- **PARTIAL** — routes and clears the margins but `acc(d)` decays with query-to-binding distance / caps
  near `0.14N`. ⇒ *the classical / RC capacity ceiling (§4); test the delta-rule (exp-kernel) upgrade.*

**Cost.** Stage 0 ≈ 1 day (reuses `settle_omega` + the resonance chaos guard, one new `settle_fast`).
Stage 1 reuses the **entire** resonance scaffold (`routing_check` task/arms/anticheat/comparators +
`winding_readout_proto` grid/adjudicator/margins); the only new code is `settle_fast` (the augmented
force), the outer-product write, and the `FASTWEIGHT_GAIN` A/B adjudicator — **days, not weeks**, and only
if Stage 0 does not kill it first.

---

## §7 HONEST TIER + COMPARISON AXIS vs RESONANCE — (e)

**Tier of the central claim.** `HYPOTHESIS` — *the asymmetric fast weight routes on this substrate at
criticality.* Supporting tiers: the mechanism map (QKᵀ = asymmetric outer product; `W_V` = the
outer-product payload; asymmetry-in-the-force lemma) is `DERIVED` (attention side `STANDARD-lit`, Schlag
2021 / Ba 2016 / Schmidhuber 1992); the EP split (`A` not EP-learnable; `K` stays certified) is `DERIVED`;
the criticality-compatibility and capacity outcomes are `OPEN` (chaos window may be empty; capacity most
likely re-hits the RC ceiling).

**Comparison axis vs the resonance lead — the four dimensions that decide bench order.**

| axis | RESONANCE (lead) | FAST-WEIGHT (this scout) | who wins |
|---|---|---|---|
| **directness to attention** | analogy (route-by-matched-rhythm, CTC / Arnold tongue) — a *frame with a mechanical core* | **exact**: QKᵀ *is* the asymmetric outer product; "attention is fast weights" is textbook (Schlag 2021) | **fast-weight** — most direct |
| **nativeness to substrate** | 1 scalar `ω` per site; coupling stays **symmetric-cosine**; parameter-cheap, gradient-flow preserved | a **non-reciprocal coupling field** `A` the substrate lacks; breaks gradient flow; an **imported mechanism dressed in phases** | **resonance** — most native; fast-weight is *least* native |
| **EP-learnability** | `K` symmetric, EP-clean; the new `ω` is a drive (EP-leg `EMPIRICAL` when ω live) | `K` symmetric+EP-clean, but `A` is **intrinsically non-EP** (§1.3 lemma); forced two-timescale split | resonance slightly cleaner; both keep `K` certified |
| **criticality risk** | ω-drive can chaos (OMEGA-CHAOS, a *drive* magnitude) | non-reciprocal **coupling** current — a *structural* perturbation of the transport operator ⇒ **higher `DESTROYS-CRITICALITY` prior** | **resonance** — lower chaos prior |
| **capacity** | modern-Hopfield exp-kernel available via selective coherence ⇒ potentially exponential | **additive** outer product ⇒ classical `0.14N` (RC ceiling reappears); exponential only by importing the **von-Mises exp-kernel** (= the resonance side) | **resonance** at the capacity frontier; they **converge** on the `exp`-kernel |

**The one-line verdict for bench ordering.** Fast-weight is the **most theoretically-grounded** route to
actually reproducing attention's *computation* (it is the constructive completion of B1/B3/B4), but the
**least native** and the **highest-risk on criticality**, and its bare form likely inherits the RC
capacity ceiling. Therefore: **run resonance first** (native, cheap, gradient-flow-preserving, lower
chaos prior). **Build the fast weight when resonance reports `RESONANCE-FAILS`** — it is the named
fallback (`RESONANCE_ROUTING_PREREG §7`), and it is the mechanism to reach for precisely because it is the
*direct* transcription: if the *native* channel cannot route, the question becomes whether the *imported*
attention operator can, transplanted onto the phase substrate — and the fast weight is that transplant,
made exact. Its most informative outcome is **FASTWEIGHT-FAILS or DESTROYS-CRITICALITY**: a direct
asymmetric-outer-product transplant failing would be strong evidence that content-routing is
substrate-irreducible on a critical Kuramoto lattice (the correspondence prereg's `RHYME-ONLY` pole made
load-bearing), not merely that the native channels are too weak.

---

## §8 SCOPE / NON-CLAIMS [honest]

This is a scout: it stages and scopes; it proves nothing. The attention↔fast-weight equivalence is
`STANDARD-lit` (Schlag 2021), but that `A` routes on **our** critical Kuramoto substrate is
`HYPOTHESIS`. The asymmetry-in-the-force lemma (§1.3) and the EP split (§3.1) are `DERIVED` and clean, but
they establish only that `A` *can* be added without touching `K`'s certificate — not that the result
routes or stays critical. The capacity analysis (§4) predicts the RC ceiling reappears for the additive
form; the exp-kernel escape converges onto the resonance lead and is not demonstrated. The chaos window
(§3.2) may be empty. No lattice has run for this scout; the only in-tree numbers cited are the committed
fixed-`K` ROUTING-FAILS anchors and the proven `log I₀` kernel. Nothing here is a verdict.

---

## Status ledger

| claim | tier |
|---|---|
| attention (linearised) = fast weights; QKᵀ = asymmetric outer product; `W_V` = the outer-product value factor | STANDARD-lit (Schmidhuber 1992; Ba et al. 2016; Schlag et al. 2021) |
| asymmetric coupling ⇒ must live in the FORCE, not the energy (antisymmetric part invisible to any cosine energy) | DERIVED (§1.3, proof shown) |
| the fast weight is the constructive completion of correspondence breaks B1 / B3 / B4 | DERIVED (§2) |
| `A` is non-EP by construction; `K` stays symmetric + EP-certified under the two-timescale split; reciprocity guard applies to `K` only | DERIVED (§3.1; `EP_GAP_LEDGER` App A) |
| non-reciprocal coupling threatens the QLRO critical phase (chaos guard mandatory) | HYPOTHESIS + STANDARD-lit precedent (OMEGA-CHAOS in-tree; non-reciprocal phase transitions, Fruchart–Vitelli 2021) |
| additive phase-outer-product capacity = classical `≈0.14N` (RC ceiling reappears); exponential only via the von-Mises exp-kernel | DERIVED-STANDARD (AGS 1985; Demircigil 2017; Ramsauer 2020) + in-tree kernel (`Bessel.lean:23,87`) |
| the fast weight routes on this substrate at criticality | HYPOTHESIS — the gated §6 verdict (NOT run) |
| the safe (routes-and-stays-critical) `A` window is non-empty | OPEN — the crux; may be empty (⇒ FASTWEIGHT-DESTROYS-CRITICALITY) |

## Citation ledger (web-verified 2026-07-06)

| # | source | claim used | tier |
|---|---|---|---|
| F1 | Schmidhuber, *Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks*, Neural Computation 4(1):131–139 (1992) — people.idsia.ch/~juergen/fastweights/ncfastweightsrev.html | a slow net controls a transient fast-weight memory (the original fast-weight construction) | STANDARD-lit |
| F2 | Ba, Hinton, Mnih, Leibo, Ionescu, *Using Fast Weights to Attend to the Recent Past*, NeurIPS 2016, arXiv:1610.06258 | fast weight `A(t)=λA(t−1)+η·s(t)s(t)ᵀ` (outer-product Hebbian write); retrieval by a brief inner **relaxation** loop | STANDARD-lit |
| F3 | Schlag, Irie, Schmidhuber, *Linear Transformers Are Secretly Fast Weight Programmers*, ICML 2021 (PMLR 139:9355-9366), arXiv:2102.11174 | linearised attention = fast weight programmer; keys/values are the two factors of **additive outer products**; additive outer products are **capacity-limited**, fixed by a **delta rule** | STANDARD-lit |
| F4 | Amit, Gutfreund, Sompolinsky (1985); Hopfield (1982) | classical Hopfield capacity `α_c ≈ 0.138 N` (linear scaling) | STANDARD-lit |
| F5 | Demircigil et al. (2017); Ramsauer et al., *Hopfield Networks is All You Need*, ICLR 2021, arXiv:2008.02217 | exponential-interaction (`F(x)=exp x`) ⇒ **exponential** capacity; modern-Hopfield update = one attention step | STANDARD-lit |
| F6 | Fruchart, Hanai, Littlewood, Vitelli, *Non-reciprocal phase transitions*, Nature 592 (2021) | non-reciprocal couplings break time-reversal ⇒ traveling/chiral/chaotic states (corroborating the §3.2 chaos prior; NOT load-bearing) | STANDARD-lit, search-surfaced |
| in-tree | `Bessel.lean:23,87`, `EntropySpectrum.lean:104` | `I₀=(1/π)∫e^{K cos θ}` = von Mises normalizer; `log I₀` = continuous softmax; `d/dK log I₀ = R₀` (PROVEN); `C=R₀` | EMPIRICAL/PROVEN in-tree |

*A scout, not a build. The mechanism is DERIVED and the attention equivalence is STANDARD-lit; that it
routes on our critical substrate is HYPOTHESIS, gated §6, not run. This is the most DIRECT and the least
NATIVE candidate on the bench — an imported operator made exact in phases — scoped as the resonance
fallback and as the constructive test of whether attention's computation is substrate-irreducible here.*
