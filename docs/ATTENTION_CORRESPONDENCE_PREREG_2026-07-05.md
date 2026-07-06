# ATTENTION ⇄ COUPLING CORRESPONDENCE — theory + pre-registration (T1, 2026-07-05)

**STATUS: STAGING + PRE-REGISTRATION. This document builds the theory ladder, writes the exact map
with its stated domain and break points, states the CORRESPONDENCE CONJECTURE and the
theorem-to-prove, runs ONE small EXPLORATORY numeric sanity probe, and FREEZES the both-way
empirical verdict structure that T2 will execute. NOTHING here is claimed proven. The frozen §5
verdict tokens are committed BEFORE any T2 run; the T2 verdict rig is GATED on the orchestrator
git-committing this file first** (the T5 ERRATA process fix — freeze-order provable from git
history; `EP_VEHICLE_PREREG_2026-07-04.md` §Status).

**House style:** `EP_VEHICLE_PREREG_2026-07-04.md` / `EDGE_MEMORY_V2_PREREG_2026-07-05.md`
(disclosure-first, frozen thresholds, both-way falsifiers, AMBIGUOUS never relabeled).

**Label discipline (every claim carries one):**
`STANDARD-lit` (a cited, web-verified published result) · `DERIVED` (follows by algebra from a
STANDARD result or our substrate definitions, shown here) · `CONJECTURE` (proposed, not proven,
for *our* operator) · `EMPIRICAL` (a measured number from our runs) · `EXPLORATORY` (a plausibility
probe, not a verdict). **Never round a tier up. A rhyme is not a theorem.**

**THE SAME-WORD GUARD (paramount — this is the 6th "same value, wrong object" risk).**
"attention ~ coupling" is a RHYME until there is an EXACT MAP (Q,K,V ⇄ lattice objects; softmax
affinity ⇄ effective coupling; value-mixing ⇄ phase update) with a STATED domain of validity and
STATED break points. A rhyme dressed as a theorem is the failure mode the referee will hunt. This
document's deliverable is the **honest partial map** — where it holds exactly, and where it breaks
loudly — not a forced identity. §2.6 is the dedicated guard section.

**Verified sources (fetched and read this session; see §6 for the verification log):**
2312.10794, 2305.05465, 1909.01377, 2008.02217, 1807.03819, 2606.11585.

---

## 1. THE LADDER OF REDUCTIONS

The chain runs from the deployed object (a finite transformer) down to the physical substrate (a
CLR-coupled Kuramoto lattice at criticality). Each rung is a named reduction with a tier and a
citation. **The point of tiering the arrows is that the same-word guard fails silently if a
CONJECTURAL arrow is quietly read as PROVEN.** Arrows that are proven *in the literature for
attention* are marked `[STANDARD-lit]`; arrows that are only proposed *for our specific operator*
(CLR-coupled Kuramoto with EP-learned K at criticality) are marked `[CONJECTURE-ours]`.

| # | Rung | Reduction to the next rung | Tier | Citation (verified) |
|---|---|---|---|---|
| R0 | **Transformer** (finite depth L, untied weights per layer) | — the deployed object | — | — |
| R1 | **Universal Transformer** (weight-**tied**: one transition map applied L times = "parallel-in-time recurrence") | untying → tying is an *architectural restriction*; the tied map is "the same map iterated = depth-as-time" | `[STANDARD-lit]` the tied architecture exists and is studied; **`[CONJECTURE-ours]`** that the *untied* transformer's per-layer maps are close enough to one shared map that the tied idealization is faithful | Dehghani, Gouws, Vinyals, Uszkoreit, Kaiser, *Universal Transformers*, arXiv **1807.03819**, ICLR 2019 — "a parallel-in-time self-attentive **recurrent** sequence model"; single block "looped" over depth with shared parameters |
| R2 | **Deep Equilibrium Model** (iterate the tied map to a **fixed point** = infinite-depth limit) | if the tied map contracts, iterating it → a fixed point z\* = f(z\*); the fixed point *is* the ∞-depth weight-tied net, and one backprops through it by implicit differentiation | `[STANDARD-lit]` for attention: DEQ is applied to self-attention transformers explicitly; **`[CONJECTURE-ours]`** that our operator's iterate contracts to a unique fixed point on the relevant task inputs (it need not — see §3, criticality is exactly the *non*-contracting edge) | Bai, Kolter, Koltun, *Deep Equilibrium Models*, arXiv **1909.01377**, NeurIPS 2019 — "equivalent to running an infinite depth (weight-tied) feedforward network"; "directly finds these equilibrium points via root-finding"; demonstrated on "self-attention transformers" |
| R3 | **Interacting-particle mean-field dynamics** (tokens = particles on the sphere; **one attention layer = one Euler step** of an ODE/gradient flow) | the residual update xᵢ ← xᵢ + Δt·(attention pull) is the forward-Euler discretization of dxᵢ/dt = P_{xᵢ}(Σⱼ Aᵢⱼ V xⱼ); depth→∞ is the continuous-time flow | `[STANDARD-lit]` proven for standard self-attention (residual-net-as-neural-ODE framing, their §2.1); the clustering theorems are theirs | Geshkovski, Letrouit, Polyanskiy, Rigollet, *A mathematical perspective on Transformers*, arXiv **2312.10794** (Bull. AMS 62(3), 2025); companion *The emergence of clusters in self-attention dynamics*, arXiv **2305.05465**, NeurIPS 2023 |
| R4 | **Coupling relaxation / Kuramoto** (the physical substrate: phases θᵢ on the circle/torus, symmetric coupling Kᵢⱼ, gradient flow of H = −Σ Kᵢⱼ cos(θᵢ−θⱼ)) | on the **circle** (d=2), R3's sphere dynamics reduce *exactly* to a graph-weighted Kuramoto model; the softmax affinity Aᵢⱼ enters as the coupling weight | **`[STANDARD-lit]`** the reduction R3→R4 on the circle is proven and named in 2312.10794 §7–7.2 (see quotes below); **`[CONJECTURE-ours]`** that *our* EP-learned-K, A9′-critical lattice is the operator that R4 with those specific Kᵢⱼ describes | 2312.10794 §7 "make a link with the celebrated **Kuramoto model** when β=0"; §7.2 "The case β=0 is **exactly the Kuramoto model**"; graph variant (7.3) inserts "the coefficients **Aᵢⱼ** of the graph's adjacency matrix … as weights"; Nunley, arXiv **2606.11585** (2026), Lemma 2 (torus, see §2) |

**The two arrows the same-word guard is protecting.** R3→R4 (attention ⇄ Kuramoto) is
`[STANDARD-lit]` **as a mathematical reduction of the attention operator** — Geshkovski et al. and
Nunley did this work, we are not asserting it. What is `[CONJECTURE-ours]` is the *identification of
the resulting Kuramoto with our substrate*: that the Kᵢⱼ appearing in R4 is the EP-learned coupling
of L1, and that the operating point our homeostat maintains is the one that gives content-routing
rather than collapse (§3). **That identification is the whole T1→T2 program; it is not yet earned.**

**Verbatim STANDARD-lit anchors** (quoted from the fetched primaries):
- 2312.10794 §7.2: *"The case β = 0 is exactly the Kuramoto model."* and *"for sufficiently small
  coupling strength K, the oscillators θᵢ(t) … do not synchronize in long-time … when K exceeds
  some critical threshold value, a phase transition occurs, leading to the synchronization of a
  fraction of the oscillators … [for K] very large, there is total synchronization."* — **the
  critical-coupling phase transition is in the primary source; it is the backbone of §3.**
- 2312.10794: *"Proving the clustering/synchronization of all θᵢ(t) in long-time amounts to proving
  that ψ(t) converges to a Dirac mass"* — clustering = synchronization = order parameter → 1.
- 2305.05465 (abstract, fetched): tokens *"cluster toward particular limiting objects"* as t→∞;
  *"the type of limiting object depends on the value matrix spectrum"*; 1-D case → self-attention
  matrix converges to a **low-rank Boolean** matrix (leader emergence).

---

## 2. THE EXACT MAP (the anti-rhyme core)

### 2.1 The two updates, side by side

**Attention update** (one layer, residual/interacting-particle form; V=value, A=softmax affinity):

    yᵢ = Σⱼ softmax_j( ⟨q_i , k_j⟩ / √d ) · v_j ,      q_i = W_Q x_i, k_j = W_K x_j, v_j = W_V x_j
    xᵢ ← xᵢ + Δt · ( yᵢ − xᵢ )              [Geshkovski R3: forward-Euler of dxᵢ/dt = P_{xᵢ}(yᵢ)]

**One CLR-coupled relaxation step** (our substrate; a single gradient-descent step on the Kuramoto
energy H(θ;K) = −Σ_{i<j} Kᵢⱼ cos(θᵢ−θⱼ), the exact settle rule at
`foundation/experiments/ep_vehicle/ep_vehicle.py:163-181` `grad_theta`/`settle_n`):

    θᵢ ← θᵢ − τ · ∂H/∂θᵢ = θᵢ + τ · Σⱼ Kᵢⱼ sin(θⱼ − θᵢ)

with the **CLR-frozen effective coupling** (`CLR_SCHA_RENORMALIZATION_2026-07-05.md:112`,
`E1_DISCHARGE_2026-07-04.md:38,137`):

    K*ᵢⱼ = (r/2) · cos(Δθᵢⱼ) · R₀(K*ᵢⱼ) ,   effective bond weight wᵢⱼ = Kᵢⱼ cos(Δθᵢⱼ)

### 2.2 What maps to what (the correspondence table)

| attention object | ⇄ | lattice object | tier | the honest caveat |
|---|---|---|---|---|
| input-dependent softmax affinity **Aᵢⱼ = softmax_j(⟨q_i,k_j⟩/√d)** | ⇄ | **effective coupling Kᵢⱼ·cos(Δθᵢⱼ)** (the phase-gated bond weight wᵢⱼ) | `[STANDARD-lit]` on the torus (Nunley: "the softmax matrix is the coupling kernel"); `[DERIVED]` for our wᵢⱼ | softmax row-normalizes (Σⱼ Aᵢⱼ=1, always ≥0); wᵢⱼ does **not** normalize and **changes sign** at \|Δθ\|>π/2 (break B1) |
| **value-mixing** yᵢ = Σⱼ Aᵢⱼ v_j (V=I), residual pull | ⇄ | **phase update** Σⱼ Aᵢⱼ sin(θⱼ−θᵢ) | **`[STANDARD-lit]`** Nunley Lemma 2: *"the value update is exactly a Kuramoto coupling step for fixed attention weights"*, aᵢ = Σⱼ Aᵢⱼ sin(θⱼ−θᵢ); numerically **cos = 1.000** here (§4) | exact only on the **tangent** of the circle with V=I; the radial/normalization part of yᵢ has no lattice analog (break B2) |
| **W_Q, W_K projections** (produce the affinity by comparing content) | ⇄ | **the EP-learned Kᵢⱼ + the cos(Δθᵢⱼ) phase gate** | `[CONJECTURE-ours]` | attention re-derives the *full* affinity from content **every layer** (fast, fully input-dependent); the lattice's per-step routing is only the cos(Δθᵢⱼ) reweighting of a **slowly** EP-learned Kᵢⱼ (break B4 — the crux) |
| **W_V value projection** (mixes embedding coordinates) | ⇄ | **(no scalar-phase analog)** — see §2.4 | `[CONJECTURE-ours]`, negative | for a single scalar phase per oscillator, V=I is forced; V≠I collapses the map to ~0 (§4, break B3) |
| **residual stream / token state xᵢ ∈ ℝ^d** | ⇄ | **oscillator phase θᵢ (or a bank of phases, per band)** | `[STANDARD-lit]` d=2 (circle) exact; torus = product of circles | d>2 sphere ≠ torus (break B5); our per-band structure IS a torus (Nunley's "bank of k oscillators"), matching Nunley's geometry, not Geshkovski's sphere |
| **depth (layer index ℓ)** | ⇄ | **relaxation/settling time t** | `[STANDARD-lit]` R2/R3: iterated tied map = discrete time; DEQ fixed point = t→∞ | our settle is a *within-token* relaxation (§2.5); depth-as-time and settle-as-time are two different clocks — do not conflate (break B6) |

### 2.3 Domain of validity (where the map is EXACT)

The full-strength identity **attention layer (tangential part) = one Kuramoto coupling step** holds
in this narrow domain, and is `[STANDARD-lit]` (Nunley Lemma 2) + `[EMPIRICAL]` (§4, cos=1.000):

> **d = 2 (a single circle / one band) · V = I · the on-manifold (tangential) component only ·
> affinity A held fixed for the step.**

Outside this domain the map degrades continuously; §2.4 lists the break points that switch it off.

### 2.4 BREAK POINTS (stated LOUDLY — the deliverable is the honest map, not a forced identity)

- **B1 — softmax normalization vs sign-changing coupling.** Attention's Aᵢⱼ is row-stochastic
  (convex, purely *attractive*: yᵢ is a weighted mean inside the convex hull). Kuramoto's wᵢⱼ =
  Kᵢⱼ cos(Δθᵢⱼ) is **un-normalized and negative for \|Δθᵢⱼ\|>π/2 (repulsive)**. *Attention cannot
  repel; the lattice can.* This is not a defect of the map — it is the mechanism by which the
  lattice preserves distinction (anti-collapse, §3). But it means the affinity ⇄ coupling arrow is
  an approximation, exact only in the small-Δθ (already-aligned) regime. **Loud: the un-normalized,
  sign-changing coupling is a genuine object attention does not have.**
- **B2 — chord (secant) vs tangent (sine).** yᵢ−xᵢ pulls along the *chord* toward the attended mean;
  the Kuramoto step moves θᵢ along the *tangent* by Σ Aᵢⱼ sin(Δθ). On the circle these agree only to
  first order: the Kuramoto step equals the **tangential projection** of the attention pull. The
  radial remainder (the part that would push a token off the unit circle, absorbed by
  LayerNorm/normalization in a real transformer) has **no lattice analog**. Measured share of the
  attention update that is tangential: **≈ 40%** (§4) — so ~60% of the raw attention update is the
  break-B2 remainder.
- **B3 — the value projection W_V.** For a single scalar phase there is **no analog**; V=I is
  forced. Inserting a generic V (orthogonal or Gaussian) collapses the numeric correspondence from
  cos=1.000 to ~0 (§4). *"…unless"*: W_V acquires a lattice analog **only in a multi-band / multi-
  harmonic substrate**, where it becomes a **cross-band mixing / gain matrix** (Nunley's learned
  value-gate v(θ_t) that "rescales the tangent update"). In the single-band scalar Kuramoto it is
  simply absent. **Loud: the transformer's value projection is the piece with the weakest lattice
  claim; T2 must not assume it maps.**
- **B4 — content-routing mechanism (the crux, ties to the open question).** Attention recomputes the
  *entire* affinity from content via learned W_Q, W_K **at every layer** — full, fast, input-
  dependent routing. The lattice's per-step routing is **only** the cos(Δθᵢⱼ) reweighting of a
  **slowly EP-learned, otherwise fixed** Kᵢⱼ. These *rhyme* ("route by similarity") but the
  mechanism differs: attention compares learned projections of content; the lattice compares current
  phases against a slow learned coupling. **Whether phase-alignment gating has the same routing
  POWER as Q–K content comparison is exactly the open computational question** (arc-open:
  "does L1 do the COMPUTATION attention does?"). The `EP_VEHICLE_VERDICT` branch-4 gap (EP misses
  cross-window temporal credit) is the whisper of this: EP learns the *equilibrium* coupling but not
  fast content-conditioned re-routing.
- **B5 — sphere vs torus.** Geshkovski's clustering/collapse theorems live on S^{d−1} (d>2); our
  substrate and Nunley's map live on the torus (product of circles). **The one geometry where both
  the collapse theorem AND the exact per-step map hold is the circle (d=2), Geshkovski §7 =
  Kuramoto.** Our multi-band torus is a product of such circles. Bridging Geshkovski's
  *sphere*-collapse to the *torus* is itself a `[CONJECTURE-ours]` gap; on the circle it is closed.
- **B6 — depth-clock vs settle-clock.** R2/R3 read "time" as *depth* (successive layers). Our L1
  reads "time" as *within-token settling* toward a phase equilibrium. Both are iterations of a
  contraction-or-not map, but they are **different clocks**; the DEQ fixed-point limit (R2) is the
  clean bridge (both are "iterate to equilibrium"), yet identifying transformer-depth with lattice-
  settle-depth is not automatic. `[CONJECTURE-ours]`.

### 2.5 A subtlety we will not paper over

Our substrate has *two* time axes: (i) fast within-token **settling** of phases to a coupling
equilibrium (R4 relaxation), and (ii) the **stream** of tokens as causal drive (the recurrent carry,
`EP_VEHICLE_PREREG` §3). The transformer's "depth" maps most naturally to (i) via DEQ, while its
handling of a *token sequence* is the attention-over-positions that (ii) replaces with a causal
stream. The exact map of §2.1–2.4 is about (i) — one settling step ⇄ one attention layer over the
*current* set of active oscillators. The sequence dimension is a separate correspondence (streaming
vs full self-attention) that T2 must keep distinct. **Not claimed: that the causal stream reproduces
full bidirectional self-attention.**

### 2.6 THE SAME-WORD GUARD, discharged explicitly

The word "coupling" appears on both sides. The guard asks: *is there an object-level identity, or
only a shared word?* Verdict of this section, tiered:
- **Affinity ⇄ coupling and value-mixing ⇄ phase-update: OBJECT-LEVEL, not a word.** `[STANDARD-lit]`
  (Nunley Lemma 2) + `[EMPIRICAL]` cos=1.000 (§4), in the §2.3 domain.
- **Value projection ⇄ lattice object: NO object identity** in the scalar-phase substrate (`[CONJECTURE-
  ours]`, negatively confirmed numerically). This is the piece most at risk of being a rhyme; we
  mark it as *not mapping* rather than force it.
- **Content-routing mechanism ⇄ phase-gating: RHYME until T2.** Same verb ("route by similarity"),
  unproven object identity. **This is where a referee will attack, and where we agree the claim is
  not yet earned.** T2's job (§5).

---

## 3. THE SHARP PROGRAM CLAIM

### 3.1 The literature horn (STANDARD-lit)

Geshkovski et al. **prove** (2312.10794 / 2305.05465): for the idealized self-attention flow,
**depth → ∞ ⇒ clustering** — particles collapse toward limiting objects (on the circle, ψ(t) → a
Dirac mass = total synchronization = Kuramoto order parameter → 1). **Clustering to a point is
COLLAPSE is information death:** every token becomes the same token; all distinction — hence all
content the sequence carried — is lost in the ∞-depth limit. (Cf. the "oversmoothing" literature:
Scholkemper–Wu–Jadbabaie–Schaub, arXiv 2406.02997, show residual connections + normalization
provably *prevent* this collapse in GNNs — the same phenomenon, named from the network side.
[STANDARD-lit, search-surfaced, not fetched line-by-line — cited as corroborating, not load-bearing.])

### 3.2 The two escapes

1. **The transformer escapes by TRUNCATION.** It has *finite* depth L. It never reaches the
   collapsed fixed point; it reads out the state partway down the synchronizing trajectory, where
   partial clusters (metastable, content-bearing) still exist. This is exactly Hopfield's
   "metastable states averaging over a subset of patterns" (Ramsauer et al., arXiv **2008.02217**:
   the modern-Hopfield update = one attention step; energy minima come in three kinds — **global
   average = collapse**, **metastable subset-average = partial cluster**, **single pattern =
   separation**; heads sit in the metastable regime in higher layers). Finite depth = stopping
   before the global-average collapse. `[STANDARD-lit]`.
2. **The CRITICAL lattice escapes by OPERATING AT THE EDGE.** Instead of truncating a collapsing
   flow, it runs the flow *forever* but at the coupling value where collapse does not complete: the
   BKT/QLRO critical point **K_eff = 2/π** (`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:19-20`: confined for
   K_eff>2/π, proliferating for K_eff<2/π, **marginal at 2/π**).
   **⚠ SAME-VALUE/WRONG-OBJECT GUARD (referee-corrected 2026-07-05 — the 6th instance, caught here):**
   this is a STRUCTURAL RHYME with Geshkovski's picture (a critical threshold separating incoherent /
   critical / collapsed), NOT a value-identity. Our 2/π is a **2D BKT vortex-confinement / QLRO
   threshold** (a critical *phase*); Geshkovski's is a **mean-field synchronization *point*** at "some
   critical threshold" (their words, §7.2) — and classical Kuramoto K_c = 2/(π·g(0)) is
   frequency-distribution-dependent, **not universally 2/π**. Different mechanism (vortex unbinding vs
   mean-field sync), different geometry (2D lattice vs all-to-all sphere), coincident only in the
   three-regime STRUCTURE. So: the SHARED CLAIM is qualitative — *there is a critical operating point
   between no-binding and collapse, and our homeostat holds the substrate there*; the QUANTITATIVE
   value 2/π is ours (BKT), not imported from Geshkovski. `[STANDARD-lit]` = the three-regime structure
   + the collapse theorem; `[CONJECTURE-ours]` = that OUR 2/π BKT edge is where OUR operator routes
   content. At the edge, quasi-long-range order gives long-range binding WITHOUT loss of distinction;
   the homeostat (Edge Law + A9′, `EDGE_LAW_PINNING_2026-07-04.md`; TPD_THEOREM) holds K_eff there;
   the QLRO phase is exactly where memory is power-law and durable
   (`EDGE_MEMORY_V2_VERDICT_2026-07-05.md`).

### 3.3 The CORRESPONDENCE CONJECTURE (stated, NOT asserted)

> **CONJECTURE (attention ⇄ critical coupling).** `[CONJECTURE-ours]`
> One linearized CLR-relaxation step of the L1 substrate equals one self-attention layer under the
> map M of §2 (affinity ⇄ phase-gated coupling; value-mixing ⇄ phase update), within the §2.3
> domain and up to the §2.4 break points. Iterating the tied map to its fixed point is the
> DEQ/deep-transformer ∞-depth limit (R2). The deep-transformer limit *collapses* (Geshkovski,
> STANDARD-lit); the transformer avoids collapse by finite depth (truncation); **the critical
> lattice avoids collapse by operating at K_eff = 2/π — the non-collapsed operating point — where it
> performs content-based routing natively (clustering-without-collapse = QLRO = long-range binding
> without loss of distinction).** Therefore: *content-routing is what the critical lattice does
> natively, and criticality is what the homeostat maintains* — the two halves of the whole arc meet
> here.

### 3.4 The theorem-to-prove (the target, explicitly not yet a theorem)

> **TARGET.** Under map M, (a) one linearized relaxation step of H(θ;K) with the CLR effective
> coupling equals one attention layer to O(Δθ²) + O(‖V−I‖) + O(normalization), with the error terms
> being exactly break points B1–B3; (b) the fixed point of the iterated map is the DEQ/∞-depth
> transformer state (R2); (c) **the operating point K_eff = 2/π is the unique coupling at which the
> flow neither dies (K<K_c: no binding) nor collapses (K≫K_c: total sync), i.e. the content-routing
> regime** — and this is the point the homeostat pins. Parts (a)/(b) are within reach of the
> Nunley/Geshkovski machinery on the torus; part (c) — that criticality = the routing regime *for a
> computation, not just for memory* — is what T2 tests empirically before any proof is attempted.

---

## 4. NUMERIC SANITY (EXPLORATORY — a plausibility probe, NOT a verdict)

**Script:** `foundation/experiments/attention_correspondence/attention_correspondence_probe.py`
(committed with this doc). **Config:** 20 seeds (42–61), n=64 tokens, softmax inverse-temp 4.0
(a content-routing / sharp regime). **This licenses NO ordering claim and NO verdict** — it only
asks whether the map of §2 is *non-empty* (attention's update correlates with a Kuramoto step under
M) and whether it *degrades at the pre-registered break point* (V≠I).

**Design (non-circular by construction).** Tokens are phases θᵢ on the circle, embedded as unit
phasors xᵢ=(cos θᵢ, sin θᵢ). The **same** softmax affinity Aᵢⱼ = softmax_j(⟨W_Q xᵢ, W_K xⱼ⟩/√2) (random
W_Q,W_K) drives **both** sides — it is the honest common object, not a fitted one. Compare the
attention update Δx_attn = A(xV^T) − x against the Kuramoto step Δθᵢ = Σⱼ Aᵢⱼ sin(θⱼ−θᵢ) lifted to the
tangent. Then vary V ∈ {I, random-orthogonal, random-Gaussian} — the pre-registered break-B3 knob.

**Results** (`attention_correspondence_probe_results.json`; mean ± sd over 20 seeds):

| geometry | V | cos(Δx_attn, Δx_kuramoto) | tangential fraction of Δx_attn | **cos(tangential-part, Δx_kuramoto)** |
|---|---|---|---|---|
| circle | **I** | +0.400 ± 0.136 | 0.400 | **+1.000 ± 0.000** |
| circle | orthogonal | +0.009 ± 0.308 | 0.440 | +0.032 ± 0.600 |
| circle | Gaussian | +0.023 ± 0.252 | 0.304 | −0.030 ± 0.735 |

**Reading (EXPLORATORY, tiered):**
- **V=I, tangential part: cos = 1.000 ± 0.000.** Once the radial/normalization component (break B2)
  is projected off, the attention update **is** the Kuramoto step — an exact identity, numerically
  reproducing Nunley Lemma 2. *The map is not empty; it is exact in its §2.3 domain.* `[EMPIRICAL,
  EXPLORATORY]`.
- **Raw cos = 0.400, tangential fraction = 0.400.** ~40% of the attention update is the on-manifold
  (Kuramoto) part; ~60% is the radial normalization remainder with no lattice analog — **break B2
  quantified.**
- **V≠I collapses everything to ~0.** Orthogonal and Gaussian value projections destroy the
  correspondence (raw cos → 0.01–0.02; tangential-cos → ±0.03, with sd spanning [−1,1] = pure
  noise). **Break B3 quantified: the value projection is the map's off-switch.** This is exactly the
  PARTIAL picture (§5).

**Disclosed non-load-bearing check (d=8 sphere):** cos(Δx_attn, sphere-projected Δx_attn) ≈ 0.19
across all V — but this is **near-tautological** (a vector's cosine with its own projection = the
tangential fraction), so it only reports that ~19% of the raw high-d attention update is on-manifold
flow. It is *not* an independent correspondence test and is not used in any verdict. Disclosed so it
is not mistaken for one.

---

## 5. FROZEN BOTH-WAY VERDICT STRUCTURE (feeds T2 — committed BEFORE any T2 run)

T1 **stages**; T2 **adjudicates**. The three verdict tokens and the observable are frozen here;
**T2's own prereg pins the exact numeric thresholds** with a power analysis (this file freezes the
decision *structure* and the *observable*, not the cut values — stated plainly, not hidden).

**Frozen observable (T2).** A **content-routing** task where the answer requires routing on token
*content*, not position (associative recall / induction-head-style copy: "when you see key k again,
emit the value it was bound to"). Arms:
1. **Critical lattice** — CLR-coupled Kuramoto, K learned by EP (FiniteTempEP), held at K_eff = 2/π
   by A9′ (the homeostat ON). Readout of the phase equilibrium.
2. **Off-critical controls** — same lattice with the homeostat forced OFF-edge: (2a) **collapsed**
   (K_eff ≫ 2/π → total sync, distinction lost); (2b) **incoherent** (K_eff ≪ 2/π → no binding).
3. **Attention oracle** — a single matched-parameter self-attention layer on the same task.

**Frozen both-way rule (tokens, verbatim; T2 fills the thresholds):**
- **CORRESPONDENCE-SUPPORTED** — the critical lattice matches the attention oracle on routing
  accuracy (within T2's pre-registered margin) **AND** both off-critical controls fail (2a loses
  distinction, 2b loses binding). ⇒ criticality is *necessary* and the critical lattice routes like
  attention; the §3 conjecture is empirically supported (still not *proven* — a supported
  conjecture). Feeds T2 as "pursue the exact-map theorem (§3.4 parts a–c)."
- **PARTIAL** — the critical lattice **beats its off-critical controls** (criticality helps routing:
  the affinity ⇄ coupling map is doing real work) **but falls materially short of the attention
  oracle** (the value-projection / full-QK-routing gap, breaks B3/B4, is load-bearing). ⇒ the map
  holds for the affinity+phase-update but **not** for the value-projection/content-routing — the
  honest current expectation given §2/§4. Feeds T2 as "map the affinity, do NOT claim the value
  projection; the routing-power gap is the frontier."
- **RHYME-ONLY** — the critical lattice shows **no routing advantage** over its off-critical controls
  (criticality is irrelevant to routing). ⇒ "attention ⇄ coupling" is a shared word with **no
  computational content on our operator**; the exact map of §2 (real as it is on the torus) does not
  give L1 the *computation* attention does. Feeds T2 as "abandon the routing claim; L1 learns +
  remembers but does not compute-route — record it."

**Stated prior (a prior, not a verdict; disclosed for chronology, §6):** given Nunley Lemma 2
(exact map on the torus), the §4 probe (cos=1.000 at V=I; ~0 at V≠I), and the value-projection break
having no scalar-phase analog, the **honest pre-registered expectation is PARTIAL**. We freeze all
three tokens anyway and will not relabel whichever fires. AMBIGUOUS (controls disagree across seeds
such that removing one seed flips the token) is reported loudly, never relabeled.

**What would move PARTIAL → each pole (frozen intent).** PARTIAL→CORRESPONDENCE-SUPPORTED if a
multi-band substrate gives W_V a working cross-band analog (§2.4 B3 "unless") *and* closes the oracle
gap. PARTIAL→RHYME-ONLY if the off-critical *incoherent* arm routes as well as the critical arm
(criticality not load-bearing for routing, only — as already shown — for memory).

---

## 6. CHRONOLOGY, CITATION-VERIFICATION LOG, AND WHAT IS BLIND

### 6.1 Citation verification (this session, web; every load-bearing paper fetched and read)
| paper | arXiv | verified claim used | how verified |
|---|---|---|---|
| Geshkovski, Letrouit, Polyanskiy, Rigollet — *A mathematical perspective on Transformers* | 2312.10794 (Bull. AMS 2025) | attention = interacting-particle flow (residual→neural-ODE §2.1); **§7.2 "β=0 is exactly the Kuramoto model"**; critical-coupling phase transition to synchronization; graph-Kuramoto with Aᵢⱼ weights (7.3); clustering = ψ→Dirac mass | full text fetched (gpd-arxiv) + grepped for "Kuramoto"/"synchroniz"/"Euler"; quotes in §1 are verbatim |
| Geshkovski et al. — *The emergence of clusters in self-attention dynamics* | 2305.05465 (NeurIPS 2023) | clustering as t→∞; limiting object depends on **value-matrix spectrum**; 1-D → low-rank Boolean self-attention matrix | abstract fetched (arXiv) |
| Bai, Kolter, Koltun — *Deep Equilibrium Models* | 1909.01377 (NeurIPS 2019) | fixed point = ∞-depth weight-tied net; implicit diff; **applied to self-attention transformers** | abstract fetched + search synthesis |
| Ramsauer et al. — *Hopfield Networks is All You Need* | 2008.02217 (ICLR 2021) | modern Hopfield update = attention; energy with **three minima kinds** (global-avg collapse / metastable subset / single pattern) | abstract fetched + search synthesis |
| Dehghani, Gouws, Vinyals, Uszkoreit, Kaiser — *Universal Transformers* | 1807.03819 (ICLR 2019) | weight-tied **parallel-in-time recurrent** transformer = one map iterated over depth | abstract fetched + search synthesis |
| Nunley — *Kuramoto Attention: Synchronizing Self-Attention on the Torus* | 2606.11585 (2026) | **Lemma 2: value update = exactly a Kuramoto coupling step for fixed A**; softmax = coupling kernel; RoPE = natural frequencies; **local order parameter R_t ≈ 1 at every layer**; value-gate/tanh/SwiGLU **break** the equivalence | HTML fetched + read |

Corroborating, **search-surfaced only (NOT fetched line-by-line; cited as non-load-bearing)**:
*The Mean-Field Dynamics of Transformers* (2512.01868); *Spectral Selection in Symmetric
Self-Attention Dynamics* (2604.26085, relevant: symmetric case = our symmetric K); *Artificial
Kuramoto Oscillatory Neurons / AKOrN* (2410.13821); *oversmoothing* (2406.02997). These are marked
as such wherever used so they cannot be mistaken for verified anchors.

### 6.2 What is blind (nothing verdict-relevant has run)
No T2 arm has executed. No routing task, no critical-vs-off-critical comparison, no attention-oracle
number exists on disk. The only numbers here are the §4 EXPLORATORY probe (matched *random* inputs,
no task, no learning) — a map-non-emptiness check, frozen as EXPLORATORY and used in no verdict.

### 6.3 Order of operations from here (binding)
(1) freeze §1–6 (this commit-candidate) → (2) orchestrator GIT-COMMITS this file → (3) T2 writes its
own prereg (pins the §5 thresholds + power analysis, freezes its rig) → (4) T2 verdict run →
(5) T2 adjudicates by the §5 tokens, which are never relabeled.

---

*NOTHING above is claimed proven. The exact map (§2) is STANDARD-lit on the torus (Nunley) +
EMPIRICAL (§4) in its stated narrow domain; the identification with our operator, and the claim that
criticality is the content-routing regime, are CONJECTURE-ours (§3) staged for T2 (§5). The
same-word guard (§2.6) marks the value-projection and the content-routing mechanism as the pieces
NOT yet earned — that is the honest partial map, which is the deliverable.*
