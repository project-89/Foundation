# R4 — the ML/diffusion/EBM/Hopfield readout literature, and what it imports to *our* settle→token step

*Foundation assembly, 2026-07-08. Literature synthesis + import proposal. No rig was run to produce this
document — every claim about the outside literature is EXTERNAL (cited, arXiv-verified where noted) and
every claim about *our* system is drawn from artifacts already on disk (cited file:line / commit sha, verified
by direct read this session). Nothing here is a verdict; the "transferable lesson" boxes are HYPOTHESIS-tier
import proposals, none yet built or tested.*

**Read-only collision respected.** `experiments/ep_kuramoto/rolling_ep.py` and
`docs/ROLLING_EP_PREREG_2026-07-08.md` were only *read* (to source the 0.825/0.70 figures below), never
edited, per the standing collision notice. This file is new; it does not touch either.

---

## 0. Why this doc exists — the readout is the indicted bottleneck

Restating the evidence this survey is answering to, each independently re-verified on disk this session:

| # | Finding | Verdict | Where (verified) |
|---|---|---|---|
| 1 | Mouth = 2-layer MLP on `last_phase_delta`, applied once, at the end of settle | **HYPOTHESIS (bottleneck), indicted**: 0.510 win-rate, ~10% PPL | `docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:130` (row 18 of the master table) |
| 2 | A first-principles cancellation theorem: attention's *asymmetry* cannot live inside any energy | forces a two-timescale architecture | `docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:34` |
| 3 | Best *structured* readout of a static settle misses the routing margin | **SUBSTRATE-NOT-READOUT**, Δ+0.036 ≪ 0.15 | `STATE.md:78`; sha `9b9b6d9` |
| 4 | Even the *supervised upper bound* readout can't lift d′ off ~1.0 at the L1 readout site | **DG-FAILS-INFO-ABSENT** | `STATE.md:67`; sha `062cd39` |
| 5 | Rolling-EP smoke (Δ=1 config): substrate/MLP-head reads 0.825, the emergent codeword-decode reads only 0.70 — info present, not decodable by the current readout | in-flight, caps the exact-BPTT ceiling at ~0.6–0.7 | `experiments/ep_kuramoto/rolling_ep.py:571-573` (comment; read-only) |
| 6 | Settle-timecourse: info is present and routable at the input **drive** (d′=10.85) but absent from the **reservoir** at every settle depth | **MIXED, winner=RAW** — route on L0, not L1 | `STATE.md` routing matrix row 7; sha `38d8d39` |
| 7 | `−46% PPL` with backprop OFF, then REGRESSED — precedent that a working substrate signal can still be lost at readout | engine precedent | `lattice_engine/src/l0_clr.rs:12` |
| 8 | Engine Mouth precedent: `b_succ` logit-bias accumulator + `MouthState` sidecar co-evolving with the medium | shows the *engine* already treats readout as a separate, stateful, trained object — not a fixed decode formula | `lattice_engine/src/living_mind.rs:72,123-140,225-485,625-653` |

The common shape: **the settled state *carries* task-relevant structure that a shallow, single-shot,
post-hoc readout cannot get out.** That is exactly the problem five different ML subfields solve for a
living, — each in a domain where "a continuous/relaxational/energy process must end in one of finitely many
discrete symbols." This document mines each for the actual mechanism (not just the headline), and asks what
of it is portable to a Kuramoto/XY lattice whose only legal operations are phase dynamics and coupling
learning.

---

## 1. Tier key for this document

Since this is a literature survey feeding *proposals*, not a scored rig, two tier vocabularies are in play:

- **External literature claims** — tagged `[ARXIV id, verified]` when the abstract/claim was fetched and
  read this session via `mcp__gpd-arxiv__search_papers`, or `[CARRIED, textbook/pre-arXiv]` for
  well-established results that predate or sit outside arXiv's ML corpus (Hopfield 1982 capacity theory,
  echo-state/liquid-state reservoir computing) — recalled from training, **not** independently re-fetched
  this session, flagged so as not to overclaim verification.
- **Import proposals for our system** — every "Transferable lesson" is **HYPOTHESIS**: a scoped, falsifiable
  claim about what *should* help, phrased so it could be turned into a prereg. None has a frozen token, a
  sha, or a rig result. Where a proposal directly reopens a routing-matrix row (STATE.md), that's flagged.

---

## 2. (a) Diffusion text models — how denoising produces a discrete token

The puzzle diffusion text models solve is structurally the closest to ours: the *entire* generative process
is a smooth relaxation (denoising / score-following), yet the output must be one of |V| discrete tokens.

**Continuous-embedding diffusion, with rounding as a *repeated*, not final, operation.**
Diffusion-LM (Li, Thickstun, Gulrajani, Liang, Hashimoto, 2022) `[2205.14217, verified]` runs a Gaussian
diffusion in word-embedding space and denoises a sequence of Gaussian vectors down to word vectors. Its key
engineering fix (documented as necessary for the model to work at all, not an optional extra) is an
**embedding-rounding term added to the training objective at every diffusion step**, not just decoded once
at $t=0$: intermediate latents are continually pulled back toward the manifold of valid embeddings during
the *whole* trajectory, precisely because leaving "rounding" as a one-shot terminal operation lets errors
accumulate uncorrectably along the chain.

**Bit-diffusion + self-conditioning.** Analog Bits (Chen, Zhang, Hinton, 2022) `[2208.04202, verified]`
represents each discrete symbol as a vector of ±1 "analog bits," diffuses those continuously, and
*thresholds* to recover the discrete value only at the very end — a genuinely terminal, cheap readout. What
makes this work at scale is **self-conditioning**: at each denoising step the network is given its own
previous estimate of the clean signal $\hat{x}_0$ as extra input, so the model conditions its next update on
its own tentative *answer*, not just on the noisy state. The paper reports this as the single largest
quality lever they found — bigger than the bit-representation trick itself.

**Fully discrete-space diffusion.** D3PM (Austin, Johnson, Ho, Tarlow, van den Berg, 2021) `[2107.03006,
verified]` runs the forward/reverse chain natively over categorical states (including an *absorbing* mask
state), unifying diffusion with mask-based/autoregressive generative models. Readout here is trivial by
construction — sample from the estimated categorical posterior — because the whole apparatus never leaves
discrete space; the hard work of D3PM is choosing a good corruption/transition matrix, not decoding.

**Score entropy for discrete data.** SEDD (Lou, Meng, Ermon, 2023) `[2310.16834, verified]` generalizes
score matching to discrete state spaces via *ratios* of the data distribution rather than gradients (which
don't exist on discrete supports), closing 25–75% of the perplexity gap to autoregressive models and beating
GPT-2 outright, at $32\times$ fewer network evaluations for comparable quality. The lesson embedded in the
result: the network is never required to be *locally correct* about any single symbol at any single step —
only correct about the *field* of pairwise transition ratios — and a legal discrete token falls out as a
cheap, almost-deterministic terminal operation once few denoising steps remain. Readout quality is bought
upstream, in the shape of the learned field, not downstream, in decoder cleverness.

**Masked-diffusion LLMs at scale, and staged/confidence-gated commit.** The LLaDA family (LLaDA-V,
`[2505.16933, verified]`; LLaDA 1.5, `[2505.19223, verified]`; LLaDA-MoE, `[2509.24389, verified]`) scales
masked discrete diffusion to be competitive with autoregressive LLMs. Practically, their generation loop
does **not** commit every position to a token simultaneously: positions are unmasked progressively, with a
remasking/confidence policy that locks in only the model's most-confident predictions first and leaves the
rest open for further refinement passes. **The readout itself is a schedule, not an event** — early passes
fix a few high-confidence tokens; later passes clean up the rest conditioned on what's now fixed.

### Transferable lesson (a) — HYPOTHESIS

Every one of these systems succeeds by NOT treating "decode" as a single terminal function applied to a
finished continuous state — exactly what our Mouth currently is (`last_phase_delta` → one MLP call →
token). Two specific, buildable imports:

1. **Intermediate re-anchoring ("phase rounding").** Add a term — either to the settle dynamics or to the
   training objective — that continually pulls the lattice's phase configuration toward the *nearest legal
   discrete pattern* throughout settling, not just once at readout. This is a direct answer to finding #3/#4
   above (SUBSTRATE-NOT-READOUT, DG-FAILS-INFO-ABSENT): those measured whether a *static* end-state could be
   decoded; diffusion's lesson is that static end-states are the wrong object to decode in the first place.
2. **Phase self-conditioning.** Feed the Mouth's own tentative (in-progress) token estimate back into the
   lattice as a bias field *before* settle finishes — closing a loop that presently does not exist (settle
   happens once, then Mouth reads once; there is no return path). The engine's `b_succ` accumulator
   (`living_mind.rs:625-653`, "Updates toward the observed-token distribution") is the closest existing
   structure to this, but it updates *after* generation for training, not *during* a single settle for
   self-conditioning — a genuinely new wire.

Both proposals reopen the routing-matrix rows tagged "info absent at readout" (STATE.md rows 5, 7) under a
different mechanism than anything already tried (rows 1–9 all probe *keys into a static or trajectory-EMA
snapshot*; neither tries *iterative re-commitment during settle*).

---

## 3. (b) Energy-based models / modern Hopfield networks — retrieval *is* the readout

Ramsauer et al., "Hopfield Networks is All You Need" (2020) `[2008.02217, verified]` is the load-bearing
citation here. Its continuous modern Hopfield network:

- stores exponentially many patterns (in the dimension of the associative space) — collapsing the classical
  Hopfield capacity bound (~0.14$N$ patterns for $N$ neurons, Amit–Gutfreund–Sompolinsky-style analysis,
  `[CARRIED, textbook]`) into an exponential one;
- **retrieves with a single update**, converging with exponentially small retrieval error;
- has an energy with three families of fixed points: (1) a single global average over all stored patterns,
  (2) **metastable states** averaging a subset of patterns, (3) fixed points that store one pattern exactly
   — and which regime you land in is set by the inverse-temperature $\beta$ (their separation parameter);
- and — the equivalence that made the paper load-bearing for the whole field — **the update rule *is* the
  softmax-attention mechanism used in transformers**, exactly. Retrieving from a modern Hopfield net and
  computing one attention head are the same operation, letting the authors characterize transformer heads
  as doing global averaging in early layers and partial (metastable) averaging in higher layers.

The structurally important fact for us is *not* the exponential capacity headline — it's **where the
discreteness comes from**. Hopfield's retrieval-is-readout works because the stored patterns $\Xi$ are an
*explicit, separately parameterized matrix* built into the energy so that the energy's only deep minima are
the *known* pattern vectors (or their metastable combinations). "Decoding" is then just "which minimum did
we fall into," which is trivial precisely because the vocabulary was placed directly into the geometry of
the minima before any dynamics ran.

### Transferable lesson (b) — HYPOTHESIS

Our lattice's coupling $K$ is *not* built this way: $K$ encodes constraint/coherence structure, and its
minima are not indexed to a vocabulary — there is no equivalent of $\Xi$. This is a candidate first-principles
explanation for *why* a shallow-or-not-so-shallow readout on `last_phase_delta` keeps failing (findings #1,
#3, #4): Hopfield's exponential storage and one-shot retrieval are consequences of the energy being
*constructed* around the vocabulary, not something a probe can recover post hoc from a vocabulary-agnostic
energy. The buildable proposal: give the lattice a small set of **learned attractor patterns baked into an
auxiliary energy term** (or directly into $K$) so that settling becomes literal pattern-selection, mirroring
Ramsauer's "store as stationary points" trick. This is the *most invasive* proposal in this document — it
touches the substrate's energy, not just the head — and needs to be reconciled with the EP-learned-$K$
discipline (AGENT.md §2.1: K is dynamical) so that adding vocab-indexed structure doesn't become smuggling a
lookup table into what's supposed to be a physically-emergent coupling. It bears directly on the VOID/FAIL
history of rows 5, 6, 9 in the routing matrix (DG key-encoder, L0 keys, grown encoder) — all of which tried
to build a *key* that reads content out of a medium never built to hold content at the queried site; Hopfield
says the content has to be a literal energy feature, not a discovered one.

---

## 4. (c) DEQ / implicit models — reading a token out of a fixed point

Bai, Kolter, Koltun, "Deep Equilibrium Models" (2019) `[1909.01377, verified]`: rather than stacking finite
layers, DEQ directly *root-finds* the fixed point $z^\*$ of an implicit layer (equivalent to running an
infinite-depth, weight-tied network to convergence), and backpropagates through $z^\*$ via the **implicit
function theorem** — no unrolling, $O(1)$ memory regardless of effective depth. Applied to
self-attention-transformer and trellis-network language models on WikiText-103, DEQs match or beat the
explicit models at similar parameter counts while cutting memory by up to 88%. Multiscale DEQ (Bai, Koltun,
Kolter, 2020) `[2006.08656, verified]` extends the idea to jointly-solved multi-resolution equilibria for
vision; more recent work targets DEQ's main practical weakness (approximate/unstable gradients through the
fixed point) directly — Reversible DEQ `[2509.12917, verified]` for exact gradients with far fewer function
evaluations, Consistency DEQ `[2602.03024, verified]` for distilling the iterative solve into a few steps.

The single most important fact for us is what DEQ's **readout looks like**: nothing exotic. $z^\*$ goes
through the *same plain linear vocab-projection head* the explicit model would have used. All of the "hard
work" that makes a good LM happen inside the *equilibrium-finding*, not the decode step. That is diagnostic,
read the right way: a boring linear readout works on a DEQ's fixed point **because the fixed point is
trained end-to-end, jointly with that exact readout, from the start** — the equilibrium is *shaped* during
learning specifically so a linear map suffices at the end of it. A simple readout succeeding is evidence
about the *training regime*, not a general property of settled states.

### Transferable lesson (c) — HYPOTHESIS

Our current Mouth is already *more* expressive than a typical DEQ readout (a 2-layer MLP vs. DEQ's linear
head) and still underperforms (finding #1). Read through the DEQ lens, that rules out "readout capacity" as
the fix and points at "end-to-end shaping pressure": DEQ's boring-readout-that-works only works because the
readout's error is *part of the signal that shapes the fixed point during training* — every equilibrium the
network can reach was found under pressure from that exact readout. This converges with, and gives a
mechanistic reason for, finding #4 (DG-FAILS-INFO-ABSENT: even the *supervised upper bound* readout can't
separate at L1) and finding #5 (rolling-EP: substrate/MLP-head 0.825 vs. emergent-decode 0.70) — the fix DEQ
implies is not "try a bigger readout" (already the negative result), it's "route the readout's error back
into what shapes the settle," i.e. make the **EP contrast** (`FiniteTempEP.lean:206`'s free/nudged
differencing) explicitly *readout-aware* rather than task-agnostic-energy-only. This is a genuine
architectural claim about where in the EP loop the readout objective needs to enter, not merely "train the
head harder."

---

## 5. (d) Vector quantization (VQ-VAE) — the nearest-codeword readout done right

Van den Oord, Vinyals, Kavukcuoglu, "Neural Discrete Representation Learning" (2017) `[1711.00937,
verified]`. Mechanism, precisely: an encoder produces a continuous vector $z_e(x)$; the discrete code is
$k = \arg\min_k \lVert z_e(x) - e_k \rVert$ against a **learned codebook** $\{e_k\}$; the decoder consumes
only $e_k$ (or a straight-through copy of it), never $z_e(x)$ directly. The training loss has three parts:

1. reconstruction, through the decoder;
2. **codebook loss** $\lVert \mathrm{sg}[z_e(x)] - e_k \rVert^2$ — moves the codebook vector toward the
   encoder's output (stop-gradient on the encoder side);
3. **commitment loss** $\beta \lVert z_e(x) - \mathrm{sg}[e_k] \rVert^2$ — moves the *encoder's* output
   toward the codebook (stop-gradient on the codebook side), which exists because nothing else in the
   objective bounds how far $z_e(x)$ can wander from any codeword; without it the encoder's continuous
   output volume can grow arbitrarily and quantization error explodes.

The nearest-neighbor lookup is non-differentiable, so a **straight-through estimator** (Bengio, Léonard,
Courville, 2013, `[1308.3432, verified]` — the original source of the "copy the gradient straight through
a hard non-linearity" trick VQ-VAE reuses) copies the gradient from the decoder's input straight back to
$z_e(x)$, treating the lookup as the identity for backprop purposes: biased, but empirically workable.

Follow-on literature diagnoses that this is *not* a solved problem in practice: Huh, Cheung, Agrawal, Isola
(2023) `[2305.08842, verified]` trace VQ training instability to a *distributional mismatch* between the
encoder's embedding output and the code-vector distribution, and fix it with affine re-parameterization of
codewords, alternating optimization, and a corrected commitment loss; Shah, Yan, Mozer, Liu (2024)
`[2410.13331, verified]` show the standard STE conflates two genuinely separate concerns — forward-pass
exploration and backward-pass gradient dispersion — and that decoupling them (two temperatures instead of
one) recovers performance across binary/categorical/logic-gate quantization tasks that a single-temperature
STE leaves on the table.

### Transferable lesson (d) — HYPOTHESIS, the flagged key import

This is, structurally, an almost exact miniature of our settle→token problem: a continuous point (their
$z_e(x)$; our `last_phase_delta` or full phase configuration $\theta$) must become one of a **finite legal
set** (their codebook; our vocabulary). VQ-VAE's answer has three ingredients our current Mouth has *none*
of:

1. an **explicit, learned codebook living in the same space as the settled state** — not a separate MLP that
   maps a phase summary into an unrelated vocab-logit space;
2. a **commitment term that pulls the continuous state toward its own discrete readout *during settling /
   training*, not only a post-hoc classification loss** graded after the fact;
3. a **straight-through gradient** that lets the discrete choice itself participate in the learning signal,
   rather than being purely a downstream, non-differentiable readout the medium never "feels."

The concrete, buildable proposal: reframe the Mouth as **nearest-attractor lookup in phase space**, where
the attractors are a *trained codebook of phase patterns* (θ-configurations, or positions on the coupling
manifold), with a commitment energy added to settling itself — the lattice is rewarded, during relaxation,
for landing near an existing codeword, not merely scored afterward for having landed there. This is
independently motivated by **WORLD_I** (`reference_l0_manifold_world_i_2026_06_20`): the L0 coupling
manifold already holds paraphrase-invariant meaning (separation +0.092) that a *histogram* Flash key
discards (routing matrix row 6, `0cae979`, L0-RAW-ONLY). A VQ-style codebook keyed on **manifold position**
— not a histogram over it — is the WORLD_I-native fix this survey converges on independently from the ML
side; the two lines of evidence (one from the coherence-lattice program's own routing failures, one from the
generative-modeling literature) point at the same missing structure. This is the strongest, most concrete,
most falsifiable import in this document — commitment loss and codebook-in-native-space are both directly
prereg-able against the existing SUBSTRATE-NOT-READOUT (`9b9b6d9`) and DG-FAILS-INFO-ABSENT (`062cd39`)
margins.

---

## 6. (e) The readout head in SSMs/RNNs — when is a linear readout on a recurrent state enough?

S4 (Gu, Goel, Ré, 2021) `[2111.00396, verified]` and Mamba (Gu, Dao, 2023) `[2312.00752, verified]` both use
a deliberately unremarkable readout: a linear (or near-linear — norm + linear) map from the final
hidden/state representation to logits. All the engineering effort goes into the **state update**, not the
head: S4 diagonalizes the state matrix via a low-rank-corrected, numerically stable parameterization reduced
to a Cauchy kernel; Mamba's central diagnosis of *why* earlier sub-quadratic sequence models (linear
attention, gated convolutions, LTI SSMs) underperformed attention is that they could not do **content-based
reasoning** — the recurrence itself lacked the expressivity, and no readout modification could have
compensated. Mamba's fix — making the SSM's transition parameters *input-dependent* ("selective") so the
model can choose, per token, what to remember or forget — is entirely a change to the **recurrence**, not
the readout.

The formal condition for *when a linear readout suffices* comes from classical reservoir computing: the
**echo state property** (Jaeger, 2001, `[CARRIED, pre-arXiv GMD technical report]`) and **liquid state
machines** (Maass, Natschläger, Markram, 2002, `[CARRIED, pre-arXiv, Neural Computation 14(11)]`) — a fixed,
untrained, sufficiently rich, nonlinear recurrent reservoir performs a nonlinear kernel expansion of the
input history into a high-dimensional state space; a linear readout then suffices *iff* that expansion has
already made the target function linearly separable in reservoir-state coordinates. This is the dynamical
-systems version of the kernel trick: push all the nonlinearity into the (untrained) recurrence, keep the
readout linear, and correctness depends entirely on whether the reservoir's dynamics are rich/separating
enough for the *specific* task at hand — never on the readout algorithm.

### Transferable lesson (e) — HYPOTHESIS, but really a corroboration

Our Mouth is already *more* expressive than the archetypal linear-readout case (2-layer MLP, not linear), so
by the reservoir-computing criterion, readout **capacity is not the obvious lever** — what the criterion
asks instead is **separability**: does the settled/instantaneous lattice summary even *nonlinearly* separate
the target classes at the site being read? Our own findings already answer this, independently:

- **No, at L1** — DG-FAILS-INFO-ABSENT (finding #4): even a *supervised upper-bound* readout cannot lift d′
  off ~1.0.
- **Yes, at the drive/L0** — settle-timecourse (finding #6): d′=10.85, info present and routable at the
  input drive, absent from the reservoir at every settle depth.
- **Yes, in the raw substrate, no, after emergent decode** — rolling-EP (finding #5): MLP-head on the raw
  substrate reads 0.825, the medium's own emergent codeword-decode reads 0.70.

This is *exactly* the reservoir-computing failure mode described above, converging with Mamba's own
diagnosis: when a competent readout underperforms, the literature's answer — twice, independently, from two
different subfields (implicit models in §4, selective SSMs here) — is **look at what shapes the state, not
at the readout head**. That both DEQ and Mamba reach this conclusion from opposite architectural directions
(DEQ: solve for a better fixed point; Mamba: make the recurrence content-selective) and that both match our
own SUBSTRATE-NOT-READOUT (`9b9b6d9`) and settle-timecourse (`38d8d39`) verdicts almost exactly is best read
as **external corroboration of a conclusion the coherence-lattice program already reached from its own
experiments** — not new information that overturns anything. It does *not*, on its own, license a new build;
it is evidence against spending further effort on readout-head capacity (already tried and already a
negative result) and evidence for effort on state-shaping (§3, §4, §5's proposals; also STATE.md's own
`SETTLE-TIMECOURSE` recommendation, "route on L0 not L1").

---

## 7. Synthesis — ranked imports

| Rank | Import | Source | What it touches | Status | Falsifiable against |
|---|---|---|---|---|---|
| 1 | **Nearest-codeword readout**: trained codebook in the *same space* as the settled state, + commitment energy pulling settling toward codewords, + straight-through gradient | VQ-VAE §5 (`1711.00937`) + WORLD_I convergence | Mouth architecture (new object: codebook); settle energy (new term) | HYPOTHESIS, most concrete, buildable | `9b9b6d9` margin (+0.036 ≪ 0.15); `062cd39` d′ ceiling |
| 2 | **Intermediate re-anchoring + self-conditioning**: pull toward legal patterns *throughout* settle, feed tentative decode back before commit | Diffusion-LM + Analog Bits §2 (`2205.14217`, `2208.04202`) | Settle loop (new feedback wire); composes with #1's codebook as the "legal pattern" target | HYPOTHESIS | Same margins as #1, plus a new ablation (single-shot vs. iterative-commit Mouth) |
| 3 | **Vocabulary-indexed attractors baked into $K$/an auxiliary energy**: give settling literal pattern-selection dynamics | Modern Hopfield §3 (`2008.02217`) | Substrate energy itself — the most invasive; must reconcile with EP-learned-K discipline | HYPOTHESIS, highest risk/payoff | Routing-matrix rows 5/6/9 (DG-FAILS-INFO-ABSENT, L0-RAW-ONLY, grown-encoder VOID) |
| 4 | **Route the readout's error into the EP contrast itself** (readout-aware nudge, not task-agnostic-energy-only) | DEQ §4 (`1909.01377`) | The "nudged" free-energy differencing that defines the EP gradient | HYPOTHESIS | `062cd39`; rolling_ep 0.825/0.70 gap |
| — | **Do not add readout-head capacity** | DEQ §4 + Mamba/reservoir §6 (`2312.00752`) | Negative-result corroboration only | Already established by our own findings #1/#3/#4 | n/a — this is a *stop* signal, not a build |

VQ's nearest-codeword mechanism (#1) and diffusion's iterative re-commit (#2) are the two imports flagged as
most promising going in, and the literature agrees with that framing on independent grounds: both are the
only two mechanisms surveyed that (a) put the *vocabulary itself* into the state space rather than treating
decode as an external classifier, and (b) give a concrete, differentiable, already-battle-tested training
signal (commitment loss; self-conditioning) rather than requiring an entirely new theoretical apparatus.
Hopfield's explicit-attractor idea (#3) is the deepest and most native to a coupled-oscillator medium — it is
literally "make settling *be* retrieval" — but it is also the proposal most likely to collide with the
program's standing discipline that $K$ is dynamical and learned, not authored (AGENT.md §2.1); any build
here needs to show the vocabulary structure *emerges* under EP rather than being hand-placed.

---

## 8. What this document does NOT claim

- No rig was run. Every "HYPOTHESIS" import above is a prereg candidate, not a result.
- The `9.5e-9`-scale finite-difference verification of the exact-BPTT gradient mentioned in the task framing
  was **not** independently located in this session's grep of `experiments/ep_kuramoto/` or
  `docs/ROLLING_EP_PREREG_2026-07-08.md` — it is omitted rather than repeated unverified, per the INTEGRITY
  SCAR discipline (never cite what hasn't been read). What *was* verified directly: the exact-gradient BPTT
  ceiling comment ("~0.6–0.7") and the 0.825/0.70 MLP-head-vs-emergent-decode figures, both at
  `experiments/ep_kuramoto/rolling_ep.py:571-573`.
- Reservoir-computing citations (Jaeger 2001, Maass et al. 2002) are pre-arXiv-era and were not independently
  re-fetched this session; they are carried from training knowledge and flagged `[CARRIED]` rather than
  `[verified]`. Every other citation in this document was fetched and its abstract read via
  `mcp__gpd-arxiv__search_papers` this session (ids given inline).
- The Hopfield-network capacity comparison (classical ~0.14$N$ vs. modern exponential) is likewise
  `[CARRIED, textbook]` — a standard result, not re-derived or re-fetched here.

---

## Appendix — citation list (arXiv-verified this session unless flagged)

- Ramsauer et al., *Hopfield Networks is All You Need*, arXiv:2008.02217 (2020).
- van den Oord, Vinyals, Kavukcuoglu, *Neural Discrete Representation Learning* (VQ-VAE), arXiv:1711.00937 (2017).
- Li, Thickstun, Gulrajani, Liang, Hashimoto, *Diffusion-LM Improves Controllable Text Generation*, arXiv:2205.14217 (2022).
- Chen, Zhang, Hinton, *Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning*, arXiv:2208.04202 (2022).
- Austin, Johnson, Ho, Tarlow, van den Berg, *Structured Denoising Diffusion Models in Discrete State-Spaces* (D3PM), arXiv:2107.03006 (2021).
- Lou, Meng, Ermon, *Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution* (SEDD), arXiv:2310.16834 (2023).
- You, Nie, Zhang, Hu, Zhou, Lu, Wen, Li, *LLaDA-V: Large Language Diffusion Models with Visual Instruction Tuning*, arXiv:2505.16933 (2025).
- Zhu, Wang, Nie, Zhang, Wu, Hu, Zhou, Chen, Lin, Wen, Li, *LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models*, arXiv:2505.19223 (2025).
- Zhu et al., *LLaDA-MoE: A Sparse MoE Diffusion Language Model*, arXiv:2509.24389 (2025).
- Bai, Kolter, Koltun, *Deep Equilibrium Models*, arXiv:1909.01377 (2019).
- Bai, Koltun, Kolter, *Multiscale Deep Equilibrium Models*, arXiv:2006.08656 (2020).
- McCallum, Arora, Foster, *Reversible Deep Equilibrium Models*, arXiv:2509.12917 (2025).
- Lin, Ling, Xu, Qiu, *Consistency Deep Equilibrium Models*, arXiv:2602.03024 (2026).
- Bengio, Léonard, Courville, *Estimating or Propagating Gradients Through Stochastic Neurons for Conditional Computation* (straight-through estimator), arXiv:1308.3432 (2013).
- Huh, Cheung, Agrawal, Isola, *Straightening Out the Straight-Through Estimator: Overcoming Optimization Challenges in Vector Quantized Networks*, arXiv:2305.08842 (2023).
- Shah, Yan, Mozer, Liu, *Improving Discrete Optimisation Via Decoupled Straight-Through Estimator*, arXiv:2410.13331 (2024).
- Gu, Goel, Ré, *Efficiently Modeling Long Sequences with Structured State Spaces* (S4), arXiv:2111.00396 (2021).
- Gu, Dao, *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*, arXiv:2312.00752 (2023).
- Ho, Jain, Abbeel, *Denoising Diffusion Probabilistic Models*, arXiv:2006.11239 (2020) — background.
- Song, Ermon, *Generative Modeling by Estimating Gradients of the Data Distribution*, arXiv:1907.05600 (2019) — background (score matching / Langevin).
- Dawid, LeCun, *Introduction to Latent Variable Energy-Based Models: A Path Towards Autonomous Machine Intelligence*, arXiv:2306.02572 (2023) — EBM/JEPA background.
- `[CARRIED]` Jaeger, *The "echo state" approach to analysing and training recurrent neural networks*, GMD Report 148 (2001).
- `[CARRIED]` Maass, Natschläger, Markram, *Real-time computing without stable states: A new framework for neural computation based on perturbations*, Neural Computation 14(11) (2002).
- `[CARRIED]` Amit, Gutfreund, Sompolinsky-style classical Hopfield capacity analysis (~0.14$N$ patterns), standard statistical-mechanics-of-neural-networks result.

### Internal artifacts cited (verified on disk this session)

- `docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:34,130`
- `STATE.md` (routing matrix, rows 1–9; `:67`, `:78` context)
- `docs/HANDOFF_JUDGMENT_2026-07-06.md:240-260` (ledger items 1–9, matching STATE.md)
- `experiments/ep_kuramoto/rolling_ep.py:571-573` (read-only; MLP-head 0.825 / emergent-decode 0.70, BPTT ceiling ~0.6-0.7)
- `experiments/ep_kuramoto/rolling_ep_results_smoke.json` (arms_seed0: emergent 0.125, mlp 0.75, gap=3 config — a different config from the Δ=1 figures quoted in the code comment; both read, not conflated)
- `lattice_engine/src/living_mind.rs:72,123-140,225-485,625-653` (Mouth/`MouthState`/`b_succ_accumulator`)
- `lattice_engine/src/l0_clr.rs:12` (`-46% PPL` bp-off precedent)
