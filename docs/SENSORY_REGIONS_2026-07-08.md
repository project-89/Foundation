# SENSORY REGIONS VIA GROWTH — the architecture of specialized channels

*2026-07-08 · S-track theory (Michael's generalization; NO scoring run fired here). The question: if the
ear (input drive) and the mouth (output readout) are both **learned coupling channels** into/out of one
substrate, does the same machinery yield **specialized regions** — distinct input channels for distinct
modalities (the smell / sight / hearing analogy)? This doc FORMALIZES the architecture claim and tiers
it honestly. It is pure assembly + derivation from frozen tokens and kernel nodes; every `file:line` was
opened this session before being cited (INTEGRITY SCAR). No lake track claimed; this file is `.md` only.
`foundation/` is a nested repo — no `git add` from the parent, no commit; the orchestrator commits.*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three `{propext, Classical.choice,
Quot.sound}`, no `sorry`] · `PROVEN-PAPER` · `DERIVED` [algebra shown here] · `MEASURED` [seeded probe /
frozen token] · `CARRIED` [imported/published] · `HYPOTHESIS` [what a future rig would test] · `REFUTED`.

**STANDING ERRATA INHERITED (`docs/ERRATA_2026-07-09.md`, `c827103`).** This doc adopts the corrected
language, not the old:
- GROWTH placement is **UNRESOLVED (quantization)**, NOT null (E1). The scored ruler is quantized at
  `0.0625` (one recovered site); the "PLACEMENT IS IRRELEVANT" claim is WITHDRAWN. Do **not** claim
  demand-driven placement, and do **not** claim it is refuted — it is below the current ruler.
- Multiband Q1 is **UNRESOLVED-BOTH-AT-FLOOR** (E4), NOT band/site equivalence. Both knees pinned at the
  grid floor; two arms that both fail to resolve are not equivalent. This is a live caution against the
  obvious "one ω-band per modality" answer (§4).

---

## 0. The one-line claim

**A "region" is not a new kind of thing.** It is a subset of substrate sites plus a **transduction
channel** — a learned coupling layer that reads an external modality into (or writes the substrate out
onto) that patch. The ear and the mouth are the two channels we already have; the generalization is that
the *same* growth machinery that spawns substrate nodes can spawn **channels**, and each channel + patch
is a modality region. The claim is architecturally clean and partly kernel-backed. Its single hard
constraint — the reason it is not a free lunch — is the W2 CAPACITY finding: **a region is worthless
unless its transduction channel preserves similarity.** Everything below is that claim, tiered.

---

## 1. (i) Formal definition of a region

The substrate is the frozen-amplitude XY / Kuramoto medium `H = −Σ_{ij} K_ij cos(θ_i − θ_j)` on a site
set `V`, with the binding atom (input sites clamped Dirichlet, free sites descend the restricted energy;
`Foundation/Rung0_Substrate/BindingRelaxation.lean`). The two channels already in the engine:

- **The ear** = input transduction. `encode_token_drive` maps external symbols to phase drives, injected
  as a **natural-frequency perturbation** on a set of L1 sites: `self.l1.omega[i] = drive[i]`
  (`lattice_engine/src/organism.rs:264-271`). The drive **is** an ω-injection on a patch — a coupling of
  an external signal into a subset of sites.
- **The mouth** = output transduction. The learned-linear readout is algebraically a layer of **output
  oscillators** coupled to the substrate by complex weights `c = J·e^{iδ}`, `logit_a = Re⟨c_a, e^{iθ}⟩`
  (`docs/MOUTH_AS_LATTICE_2026-07-08.md`, isomorphism EXACT to `2.22e-15`). It is a coupling of a patch
  *out* onto an external symbol space.

**Definition (DERIVED — a restatement, no new physics).** A **region** `R = (S, T)` is
1. a subset `S ⊆ V` of substrate sites (a *patch*), and
2. a **transduction channel** `T` — a coupling layer between `S` and an external modality space `X`.
   `T` is *afferent* (an ear: `X → ω|_S`, a drive perturbation on `S`), *efferent* (a mouth: `θ|_S → X`,
   an output-oscillator read), or both.

The substrate has **no intrinsic region structure**: `H` is a single sum over one graph. A region exists
only relative to a channel `T`. This is important and is the seed of the open question in §5 — *regions
may be a property of the transduction, not of the substrate.*

The key point that makes ear and mouth the **same** object: both are couplings, and — critically — both
are trainable by the **same** EP rule that trains the substrate. `finiteTempEP`
(`Foundation/Rung0_Substrate/FiniteTempEP.lean:206`) is stated for a **GENERAL** `Fintype` index and a
**GENERAL** energy `u : ℝ → ι → ℝ` with **no cosine baked in**; its only hypothesis is differentiability
of `u` in the parameter `K`. `PROVEN-KERNEL`. So a channel's couplings are just more parameters the same
learning law moves. There is no separate "sensory-cortex learning rule": one substrate, one law, N
channels.

---

## 2. (ii) GROWTH is the mechanism that creates channels — what it gives, and what it does NOT

Growth is the engine's node-birth operation, and it is the natural candidate for *channel creation*: a
channel is a set of couplings into a patch, and growth spawns coupled sites. The proven content, tiered:

**What growth gives — PROVEN-KERNEL (`Foundation/Rung0_Substrate/Growth.lean`):**

- **Spawn lands at the energy minimum.** `localSpawnEnergy_ge` (`Growth.lean:112`): a node spawned at the
  neighbour-consensus phase `x⋆ = arg Σ_j K_j e^{iθ_j}` sits at the **GLOBAL argmin** of its own
  coordinate's local energy `−Σ_j K_j cos(x − θ_j)`. Spawning does not raise energy at birth — growth is
  compatible with the descent structure. This is the engine's spawn rule
  (`lattice_engine/src/growth.rs:165-174`, `θ_new = arg Σ e^{iθ}`) proved sound. Supporting nodes:
  `exists_consensus_polar` (`Growth.lean:163`, the consensus always exists, ties `x⋆` to `Complex.arg`);
  `localSpawnEnergy_foc/_soc` (stationary, curvature `= R ≥ 0`, a local min on the aligned branch).
- **Prune is an exact restriction.** `kuramoto_prune_energy` (`Growth.lean:187`): a fully decoupled node
  contributes nothing — removing it does not change the energy landscape, so it preserves every critical
  point. A channel can be *pruned* without perturbing the rest. `PROVEN-KERNEL`.
- **A directed spawn provably separates a collided pair.** `differentiation_separates` /
  `differentiation_energy` (`Growth.lean:233,275`): a discriminator clamped at `ψ ∈ (0,π)` coupled to
  node 1 only drives node 1's equilibrium to `arg(a + b e^{iψ}) ∈ (0,π)` while node 2 stays at 0 — the
  collided pair acquires **strictly distinct** fixed points, and the collision is destabilised (energy
  strictly lowered away from it). `PROVEN-KERNEL`, but note this is the **2-site minimal case**; the
  general Fiedler/overlap separation is a NAMED CONDITIONAL in `Growth.lean`, not proved.

**Net: growth gives CAPACITY / degrees of freedom, well-posedly.** Spawn adds a free site at the argmin
of the local stressed configuration; prune removes a dead one exactly; a directed spawn pulls one
specific colliding pair apart. These are the mathematically sound operations a channel-creation mechanism
needs. They say the operation is **well-posed and descent-compatible** — no more.

**What growth does NOT give — placement is UNRESOLVED (ERRATA E1).** The tempting next claim — *"growth
places channels where the demand is"* (demand-driven / dentate-gyrus neurogenesis) — is **NOT
established**. Per E1, the committed "PLACEMENT IS IRRELEVANT: collision-directed = uniform random
(B−C=+0.000)" was a **quantization coincidence** (scored ruler quantized at `0.0625`, both arms on the
same quantum), and is WITHDRAWN. The finer cos-overlap ruler shows collision-placement beating uniform
in **all three seeds** (`+0.0045 / +0.0018 / +0.0068`) — a consistent signal **below the scored ruler's
resolution**. So:

> **Placement is UNRESOLVED, not null.** Growth gives capacity (proven); *whether* growth can steer a
> channel to the site that carries the demand is below the current ruler and needs a finer-ruler re-run.
> Do not claim demand-driven placement; do not claim it is refuted.

The `Growth.lean` header states this same caution independently: these theorems "do NOT claim growth
improves generalization" — imposed static depth bought nothing (`ef9a11d` DEPTH-NEUTRAL), and whether
DEMAND-driven growth differs from imposed depth is "an EMPIRICAL question these nodes do not settle."

---

## 3. (iii) The W2 CONSTRAINT — capacity is MEANING-GATED, and it hard-binds the design

This is the load-bearing constraint on the whole architecture, and it is the reason a region is not free.

**The finding (MEASURED, `docs/W2_DIAGNOSIS_2026-07-08.md` §6,
`experiments/ep_kuramoto/w2_separation_diagnosis.py`, 3 seeds, deterministic `default_rng`).** Add
`N_extra=12` free hidden DOF (the growth lever) and measure held-out concept-decode:

| input map | Δacc per seed | Δacc mean |
|---|---|---|
| **golden-ratio hash** (meaning-blind) | `+0.021 · +0.021 · −0.047` | **−0.002 (≈0)** |
| **M-1 similarity-preserving** | `−0.125 · +0.250 · +0.010` | **+0.045** |

**Capacity does NOTHING for a meaning-blind input** (golden Δacc ≈ 0 every seed — you cannot manufacture
an invariant from a hash that destroyed it), and gives a variable, mean-positive effect **only once the
input carries meaning.** The killer upstream is the input map: the engine's default `encode_token_drive`
runs the **golden-ratio hash** (`lattice_engine/src/encoding.rs:1-20`), which "maximally separates
consecutive token IDs" — i.e. is **meaning-blind by design**: synonyms never co-activate (drive cos-gap
`−0.056` golden vs `+0.178` M-1; W2_DIAGNOSIS §3). The rank-1 cause of W2 is **INPUT-MAP-BOUND**: on the
*same* substrate, swapping the golden hash for a similarity-preserving map lifts held-out decode from
`0.118 ≈ chance` to `0.538 ≈ 4.3× chance` (Δ = +0.420).

**The design law (DERIVED from the above).**

> **GROW THE CHANNEL ONLY WHERE THE INPUT CARRIES MEANING.**
> Adding degrees of freedom to a meaning-blind transduction is inert (Δacc ≈ −0.002). Growing a region —
> spawning its patch, wiring its channel — is worthless unless the channel `T` is **similarity-
> preserving**: `x, x' close in X ⇒ ω|_S(x), ω|_S(x') close`. A region's value is gated by its channel's
> geometry, not by its site count.

This subordinates growth to transduction: capacity (§2) is a **second-order amplifier that only pays
after** the channel preserves meaning (W2_DIAGNOSIS §7 ranking: S4 CAPACITY is rank-4, "subordinate to
S1 INPUT MAP"). For sensory regions this is the whole game — a modality region is defined by whether its
transducer maps *perceptually similar stimuli to nearby drives.* An "eye" that hashes pixels to phases
by a golden rule would be a blind eye no matter how large its patch grows.

---

## 4. (iv) What would physically DISTINGUISH modality regions — HYPOTHESIS (with a hard caution)

If regions are real, what makes a "hearing" region different from a "sight" region at the substrate
level? Three candidate axes, all `HYPOTHESIS` (what a future rig would test), none claimed:

1. **Different ω-bands.** The drive is an ω-injection (`organism.rs:264-271`) and the engine already
   supports multiple bands (`l1_bands`). The obvious guess: one modality per frequency band, so regions
   are spectrally separated. `HYPOTHESIS`.
2. **Different coupling stiffness.** W2_DIAGNOSIS §5 found separation is best **deep in the ordered /
   stiff regime** (monotone-increasing in coupling, optimum stiff — NOT the edge, NOT `2/π`). A region
   demanding sharp discrimination (fine pitch, fine hue) might run stiffer coupling than one pooling
   coarse features. `HYPOTHESIS`.
3. **Different NPD depth.** Regions could differ in nested-partition depth (hierarchy of sub-channels).
   `HYPOTHESIS`.

**HARD CAUTION against axis 1 (the obvious answer), from ERRATA E4.** The multiband experiment is
**UNRESOLVED-BOTH-AT-FLOOR**, not a demonstration that bands carry distinct content: both knees pinned at
the grid floor (knee = 1), and *two arms that both fail to resolve are not equivalent, nor
distinguished.* So the clean "one band per modality" story is **not supported by current data** — it is
the exact hypothesis the floor-pinned multiband run **could not resolve**. Treat spectral-region
separation as an open question, not a mechanism. Down-tiering per E4 is mandatory here: do not write
"bands are modalities."

Honest reading: we have **candidate physical distinguishers** but **zero** confirmed one. Region
differentiation is a `HYPOTHESIS`-tier menu, with axis 1 additionally flagged UNRESOLVED-at-floor.

---

## 5. (v) The honest open question — does the substrate need REGIONS at all?

The definition in §1 already exposes the deepest uncertainty: **the substrate `H` has no intrinsic region
structure.** Regions appear only relative to a channel `T`. This forces a genuine fork:

- **(A) Regions are substrate structure.** Distinct modalities occupy distinct patches `S` with distinct
  physics (ω-band / stiffness / depth, §4), and the substrate genuinely partitions. Then growing a region
  means growing a physically distinct sub-medium.
- **(B) Regionalization is an artifact of transduction locality.** The substrate is homogeneous; a
  "region" is *nothing but* the footprint of where a channel `T` happens to couple. Two modalities look
  regional only because their ears wire to different sites — swap the wiring and the "regions" move. On
  this reading there is **one undifferentiated medium** and all structure lives in the channels.

**Current evidence does not decide this, and leans toward (B) as the null.** The W2 finding (§3) says the
substrate is meaning-agnostic — it faithfully compresses whatever the channel writes and adds nothing if
the channel is blind. That is a substrate that behaves like (B): a passive medium whose apparent structure
is inherited from its transducers. Meanwhile (A) rests entirely on §4's distinguishers, which are
`HYPOTHESIS` and (for bands) UNRESOLVED-at-floor. And placement — the mechanism that would let growth
*build* a distinct region rather than just add homogeneous capacity — is itself UNRESOLVED (§2, E1). So
the machinery that (A) would require is exactly the machinery we have **not** established.

**The honest verdict:** whether the substrate *needs* regions, or whether regionalization is purely an
artifact of transduction locality, is **OPEN**. The parsimonious position — consistent with the
meaning-gated, input-map-bound W2 result — is **(B): one medium, many channels; "regions" are where the
channels land.** (A) is not refuted, but every leg it would stand on (distinct-band content, stiffness-
per-modality, demand-driven placement) is currently HYPOTHESIS or UNRESOLVED. The architecture claim
survives at its weak, sound form; its strong form (physically distinct sensory sub-media) is unearned.

---

## 6. Summary — the claim at its honest altitude

| # | claim | tier |
|---|---|---|
| i | region `= (patch S, transduction channel T)`; ear & mouth are the two existing channels, both trainable by the same EP law | DERIVED (restatement); `finiteTempEP` `FiniteTempEP.lean:206` PROVEN-KERNEL |
| ii | growth ops are well-posed & descent-compatible — spawn lands at argmin, prune is exact restriction, directed spawn separates a collided pair | PROVEN-KERNEL (`Growth.lean:112,163,187,233,275`) |
| ii | growth gives **capacity/DOF**; it does **NOT** give demand-driven **placement** — that is UNRESOLVED (quantized ruler, 3/3-seed sub-ruler signal), per E1 | UNRESOLVED (not null, not proven) |
| iii | capacity is **MEANING-GATED** (golden Δacc≈−0.002 every seed; M-1 Δacc=+0.045) ⇒ design law: **grow the channel only where the input carries meaning** | MEASURED (W2_DIAGNOSIS §6) → DERIVED law |
| iv | ω-band / stiffness / NPD-depth as modality distinguishers | HYPOTHESIS; **band axis UNRESOLVED-BOTH-AT-FLOOR** per E4 |
| v | does the substrate need regions, or is regionalization a transduction-locality artifact? | **OPEN**; parsimony leans (B) one-medium-many-channels |

**The one durable design principle:** a sensory region is its **transduction channel**, not its site
count. Growth makes the channel mathematically buildable (capacity, proven); W2 makes it worth building
**only if the channel preserves similarity** (meaning-gated, measured). Whether distinct regions are
substrate physics or transduction footprints is the honest frontier — and the current, defensible default
is that the substrate is one homogeneous medium wearing its channels as regions.

---

*Provenance. This file owns no rig; it is assembly from frozen artifacts. Kernel line-existence verified
on disk this session: `Foundation/Rung0_Substrate/Growth.lean:112,163,187,233,275` (spawn/prune/
differentiation nodes, all `.proven`), `FiniteTempEP.lean:206` (`finiteTempEP`, general `u`, no cosine).
Docs read this session: `docs/ERRATA_2026-07-09.md` (E1 placement-UNRESOLVED, E4 multiband-floor),
`docs/W2_DIAGNOSIS_2026-07-08.md` (§3 input-map-bound, §5 operating-point, §6 capacity meaning-gated),
`docs/MOUTH_AS_LATTICE_2026-07-08.md` (mouth = output-oscillator channel). Engine read:
`lattice_engine/src/organism.rs:264-271` (encode_token_drive → ω injection = the ear),
`lattice_engine/src/encoding.rs:1-20` (golden-ratio hash, meaning-blind by design). No claim exceeds its
tier; the ERRATA language is inherited verbatim.*
