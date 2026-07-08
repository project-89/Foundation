# GENERATION AS ROLLING RELAXATION — the generation⟷binding reconciliation (2026-07-08)

**STATUS: RECONCILIATION NOTE. No new rig, no new run, no lake.** This document pins one insight —
Michael's, arrived at independently from the inference side — to mathematics that is already verified
in the foundation record, and shows that it *unifies* two operations we have been treating as
separate: autoregressive generation and binding-by-joint-relaxation. It introduces no new claim of
its own beyond that identification, which it tiers honestly. Every anchor it leans on was fetched and
read in a prior session and is cited to the document that logged the verification; **this note does
NOT re-verify the web** (the integrity scar applies — nothing is attributed to a source not already
on disk).

**Label discipline (every claim carries one):** `STANDARD-lit` (cited, web-verified in the source
doc) · `DERIVED` (algebra from a standard result or our substrate definitions) · `CONJECTURE-ours`
(proposed, unproven, for our operator) · `EMPIRICAL` / `EXPLORATORY` (a measured / plausibility
number). **Never round a tier up. A rhyme is not a theorem.**

**Provenance of the insight.** The picture in §1 is Michael's, reached on the *inference-side road*:
studying how a transformer generates — tokens as resonance forces on the unit hypersphere, each
already-emitted token adding a propulsive push, the run of generation tracing a trajectory over the
sphere — worked out in conversation with GPT while reasoning about inference, independently of the
Geshkovski–Rigollet literature. This note's contribution is only to observe that the picture *is*
that literature's interacting-particle mathematics, and that read through the substrate it collapses
the generation/binding distinction. Credit for the seeing is his.

---

## §1 MICHAEL'S PICTURE IS THE INTERACTING-PARTICLE MATHEMATICS

The picture: a token is a point on the unit hypersphere; each token already in the context exerts a
force on the point being formed; generation is the trajectory this force field traces as points are
laid down one after another. Stated that way it is, term for term, the object Geshkovski, Letrouit,
Polyanskiy and Rigollet study — and every piece of the identification is already logged as
`STANDARD-lit` in `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md` (§1 ladder, §2 map, §6.1
verification log). Nothing below is re-derived here; it is cited.

- **Tokens are particles on the sphere.** The residual-stream state of a token is a point on
  `S^{d-1}`; one self-attention layer is **one forward-Euler step** of the interacting-particle flow
  `dxᵢ/dt = P_{xᵢ}(Σⱼ Aᵢⱼ V xⱼ)`, where `P_{xᵢ}` projects onto the tangent of the sphere at `xᵢ`.
  `[STANDARD-lit]` — rung R3, Geshkovski et al. *A mathematical perspective on Transformers*, arXiv
  2312.10794 (Bull. AMS 62(3), 2025), companion *Emergence of clusters in self-attention dynamics*,
  arXiv 2305.05465, NeurIPS 2023 (`ATTENTION_CORRESPONDENCE:46`, §2.1).

- **The force each token exerts is the softmax affinity — an attractive pull toward attended
  content.** `yᵢ = Σⱼ Aᵢⱼ vⱼ`, and the residual update `xᵢ ← xᵢ + Δt·(yᵢ − xᵢ)` moves the point
  toward the affinity-weighted mean of the others. This *is* Michael's "each prior token adds a
  propulsive force." `[STANDARD-lit]` (`ATTENTION_CORRESPONDENCE:74-77`, §2.1).

- **On the circle, that force field is exactly Kuramoto coupling.** The tangential part of the
  attention pull equals `Σⱼ Aᵢⱼ sin(θⱼ − θᵢ)` — the Kuramoto coupling term, with the softmax as the
  coupling kernel. This is the *direction* of Michael's force made precise: motion along the sphere
  by pairwise phase attraction. `[STANDARD-lit]` — Nunley, *Kuramoto Attention*, arXiv 2606.11585
  (2026), **Lemma 2** ("the value update is exactly a Kuramoto coupling step for fixed attention
  weights"); Geshkovski 2312.10794 §7.2 ("the case β=0 is exactly the Kuramoto model")
  (`ATTENTION_CORRESPONDENCE:47, 57-61, 95`). The one small in-tree probe agrees numerically: once
  the off-manifold (radial/normalization) part is projected off, `cos(attention-step,
  Kuramoto-step) = 1.000 ± 0.000` at V=I (`[EMPIRICAL, EXPLORATORY]`, 20 seeds,
  `ATTENTION_CORRESPONDENCE:265-277`).

So the inference-side picture and the coupling-substrate picture are the *same picture*, seen from
two roads. The honest caveat travels with it: the map is exact only in a narrow domain (one circle /
band, V=I, tangential component, affinity held for the step), and **six break points still stand**
(`ATTENTION_CORRESPONDENCE:111-153`, §2.4): B1 softmax is normalized/attractive-only while coupling
is un-normalized and sign-changing; B2 chord-vs-tangent (~60% of the raw attention step is the
off-manifold remainder); B3 the value projection W_V has no scalar-phase analog; B4 attention
recomputes the full affinity from content every layer while the lattice reweights a slowly-learned
K; B5 sphere vs torus; B6 depth-clock vs settle-clock. This note does not loosen any of them.

---

## §2 THE REFINEMENT — WHY THE TRANSFORMER HAS A SEAM AND THE SUBSTRATE DOES NOT

A transformer runs **two loops that look different but are the same operation**, and the reason they
look different is that the transformer is a *frozen, unrolled* object:

- **Depth-flow (within one forward pass):** the point relaxes under the force field of the *current*
  context — the interacting-particle flow of §1, one Euler step per layer, finite depth L. This is
  the relaxation road.
- **Sequence-flow (autoregression):** emit a token, *append it to the context as a new fixed
  particle*, and run the depth-flow again for the next position. This is the generation road.

In the transformer these are architecturally distinct: depth is a fixed stack of L untied layers;
sequence is an outer loop that re-invokes the stack. There is a **seam** between them — "settle"
(depth) and "advance" (sequence) are two different clocks. This is exactly break point B6
(`ATTENTION_CORRESPONDENCE:151-153`) and the two-time-axis subtlety the correspondence prereg refused
to paper over (`ATTENTION_CORRESPONDENCE:156-164`, §2.5): fast within-pass settling vs the causal
stream of tokens.

`[CONJECTURE-ours]` **The seam is an artifact of freezing.** A transformer separates depth-time from
sequence-time *because its weights are frozen and its computation is unrolled into a finite ladder* —
the only way a static feed-forward object can express an iterated dynamics is to lay the iterations
out as layers and re-enter the ladder once per token. A **continuously-coupled substrate has no
ladder to lay out.** In the CLR-coupled Kuramoto medium there is one dynamics running in one time;
"relax the current sites under the current forces" and "add a site and keep relaxing" are the *same*
update on the *same* clock. Depth-time and sequence-time are one time. The seam that B6 names as a
break in the transformer map *closes* on the substrate — not because we fixed the map, but because
the object it maps to never had the seam. (This is the substrate reading of the whole
correspondence-prereg thesis that attention is a "feed-forward distillation of one
coupling-relaxation step," `BINDING_BY_RELAXATION_PREREG_2026-07-08.md:44-46`.)

---

## §3 THE UNIFICATION — GENERATION = BINDING ITERATED; BINDING = GENERATION ARRESTED

With the seam gone, the two operations we have been studying separately are one machine read at two
speeds.

- **Binding-by-joint-relaxation** (`BINDING_BY_RELAXATION_PREREG_2026-07-08.md`) is: clamp several
  partial constraints as phase drives on a fixed coupling scaffold, **relax ONCE**, read whether the
  single settled fixed point satisfies all clamped constraints at once (§0, §2). It is *one settle
  under a clamped force set.*

- **Generation** (§1, the inference-side picture) is: relax under the current force set, **freeze one
  site (emit a token), append it to the force set, relax again** — and repeat. It is *rolling
  relaxation under a force set that grows by one clamp each step.*

`[CONJECTURE-ours]` **They are the same primitive.**

> **Generation = binding ITERATED** (a sequence of settles, each under a constraint set enlarged by
> the previous settle's committed output).
> **Binding = generation ARRESTED** (a single settle under a constraint set held fixed).
> Both = **"the free sites relax to consistency with the clamped forces on the coupling manifold."**

The only difference is whether the constraint set is *static* (binding: clamp, settle, read) or
*accreting* (generation: clamp, settle, commit-a-new-clamp, settle again). The energy machinery is
identical: gradient descent on `H(θ; W) = −Σ_{i<j} Wᵢⱼ cos(θᵢ − θⱼ)` to a fixed point
(`ep_vehicle.py:163-181`, cited `BINDING_BY_RELAXATION_PREREG:104-111`). Binding reads the fixed
point once; generation reads a *sequence* of fixed points, each seeding the next through the
appended clamp.

This is also why generation evades the two walls that killed the nine routing tokens for the same
reason binding does. The nine failures — fixed-K, resonance, gauge, flash-raw-fp, DG-encoder,
L0-raw, L0-manifold-at-L1, winding, and the in-flight grown encoder (`BINDING_BY_RELAXATION:61-74`,
shas `7560544 / 9d34617 / f28eb39 / 5293052 / 062cd39 / 0cae979 / 19149d3 / 9b9b6d9`) — all tested a
*relaxational* medium for a *transport* op (`encode → disconnect → probe-later`) and scored it as
retrieval accuracy. Rolling relaxation stores nothing to be transported and re-extracted: the
accumulating clamps are **present in H the whole time** — the constraint *is* the landscape, and the
next token forms under the live force of all prior tokens, never a recovered key. This is the
swarm's **survival-by-renewal** principle — *what survives the coupling is a process continuously
re-generated, never a stored value* (`ROUTING_IDEATION_SWARM_2026-07-08.md:3`) — read at the scale of
a whole utterance: the whole context is the continuously-reasserted force field, and generation is
that force field rolling forward one clamp at a time.

**The clustering/collapse theorem does double duty here.** Geshkovski et al. prove the idealized
self-attention flow *clusters* as depth → ∞ — the particles collapse toward a Dirac mass, total
synchronization, all distinction lost (`ATTENTION_CORRESPONDENCE:185-189`, §3.1; 2305.05465). Under
the unification this single theorem explains two things at once:

1. **Why long coherent context grips harder.** More clamped particles pulling on the forming token =
   a deeper, sharper energy well = a stronger propulsive force toward the consistent completion. The
   grip of a long, self-consistent context is the clustering drive doing its work — the same drive
   that, run to its limit, collapses.
2. **Why the interesting regime is the edge — ours.** Run to completion the clustering *is* collapse
   (information death: every token becomes the same token). A transformer escapes by **truncation**
   (finite depth L, read out partway down the synchronizing trajectory — the Hopfield metastable
   regime, `ATTENTION_CORRESPONDENCE:196-203`, Ramsauer et al. 2008.02217). Our substrate escapes by
   **operating at the critical edge**: quasi-long-range order that gives long-range binding *without*
   collapse, so distant constraints co-satisfy while distinct slots stay distinct
   (`ATTENTION_CORRESPONDENCE:204-222`, §3.2; `BINDING_BY_RELAXATION:114-120`, §2). Generation at the
   edge is rolling relaxation that grips the whole prior context (long-range order) yet never freezes
   into a single repeated token (no collapse) — which is exactly the behavior a good generator must
   have, stated as physics.

**⚠ SAME-VALUE / WRONG-OBJECT GUARD (carried verbatim from the source, not loosened).** The
edge-operating-point is a *structural* rhyme with Geshkovski's critical threshold, **not** a
value-identity. Our edge is a 2D BKT / QLRO vortex-confinement threshold; Geshkovski's is a
mean-field synchronization point (`ATTENTION_CORRESPONDENCE:208-222`). And the critical *value* of
the coupling — the Nelson–Kosterlitz universal jump `K_R(T_c) = 2/π` — **has no theorem for any
model**; it is a precisely-named open conjecture ([V-JUMP]), and in canon **the value 2/π stays
IMPORTED**, not derived (`ITEM4_RIGOROUS_STATUS_2026-07-07.md:39-51`). This note asserts the *edge is
where generation-without-collapse lives*; it does not assert, and does not need, the value.

---

## §4 WHAT IT PREDICTS

The reconciliation is worth stating because it makes the binding rig and any future generation rig
**read the same fixed-point machinery**, and it fixes what each should show.

**For the binding experiment (`BINDING_BY_RELAXATION_PREREG_2026-07-08.md`, in flight — spec frozen,
no run yet).** Binding is the *arrested* limit, so it is the clean, confound-free half to measure
first: one settle, static constraints, `J` = joint-satisfaction rate against the sequential baseline
(§4, §7). The unification adds one interpretive rider, changing none of the frozen tokens (`§7`
`BINDS-JOINTLY` / `BINDS-SINGLY-NOT-JOINTLY` / `CANT-BIND` / `FACTORIZES`, all committed before any
run and not relabeled here): **a `BINDS-JOINTLY` at the critical operating point is the arrested-limit
evidence that rolling relaxation would generate coherently**, because generation is just this settle
iterated. Conversely a `CANT-BIND` at the edge would predict that generation on the substrate cannot
hold multi-constraint coherence across a sequence — the two verdicts are linked by §3, not
independent. `CRIT_PEAK` (`BINDING_BY_RELAXATION:287`) — the criticality rider — is, under §3.2, the
same quantity as "generation grips without collapsing."

**For a future generation experiment on the substrate.** The prediction is concrete and pre-shaped by
the binding rig's own machinery: implement generation as *iterated* `settle_n` with a
commit-and-append step (freeze the decoded free-slot value, add it as a new clamp, re-settle), and
**read the SAME observables — rolling instead of arrested.** The joint-satisfaction check becomes a
*running* consistency check over the emitted sequence; the sequential baseline of the binding rig
(§5b, "one `run_to_query`-style retrieval per constraint, no revision") is *already* the generation
arm's honest strawman-free comparison, since a commit-without-revision generator is exactly the
sequential arm run long. The three-regime operating sweep carries over unchanged: disordered → no
long-range grip → incoherent generation; ordered → collapse → degenerate/repeating generation;
critical → the coherent-without-collapse band. The break points B1–B6 remain the honest failure
surface a generation rig must respect — in particular B4 (fast content re-routing vs slow K) is the
open question of whether rolling relaxation has the *routing power* a transformer's per-layer QK
recomputation has, which no verdict in the ledger has yet earned.

---

## §5 HONEST TIERS

- **`STANDARD-lit`** — the interacting-particle flow (tokens = particles on the sphere, one attention
  layer = one Euler step, Geshkovski 2312.10794 / 2305.05465); the circle reduction to Kuramoto
  (§7.2) and Nunley Lemma 2 (value update = exactly a Kuramoto coupling step); the clustering /
  collapse theorem; the DEQ ∞-depth-as-fixed-point framing (1909.01377); the Universal-Transformer
  depth-as-iterated-map (1807.03819); the Hopfield metastable-subset regime (2008.02217). All fetched
  and logged in `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:342-356` (§6.1) — **not re-verified
  here.**
- **`EMPIRICAL, EXPLORATORY`** — the `cos = 1.000` at V=I probe (20 seeds, matched random inputs, no
  task, no learning; a map-non-emptiness check, used in no verdict) (`ATTENTION_CORRESPONDENCE:265`).
- **`CONJECTURE-ours`** — (i) the identification of the R4 Kuramoto with *our* EP-learned,
  edge-held CLR substrate (`ATTENTION_CORRESPONDENCE:49-54`, the arrow the whole program is still
  earning); (ii) the §2 claim that the depth/sequence seam is an artifact of freezing and closes on a
  continuously-coupled medium; (iii) the §3 unification (generation = binding iterated; binding =
  generation arrested). None of these is proven. The correspondence prereg's **six break points
  (B1–B6) all still stand**, unedited — the value projection (B3) and the content-routing mechanism
  (B4) remain the pieces most at risk, marked as *not yet earned*.
- **`IMPORTED`, not derived** — the critical value `2/π` (the [V-JUMP] open conjecture); this note
  uses only the *existence* of a routing-without-collapse edge, never the value
  (`ITEM4_RIGOROUS_STATUS_2026-07-07.md:39-51`).

Lean kernel at **122 nodes** (`generated/registry.yaml`), gate green — unchanged by this note, which
adds no formal object. The binding rig is spec-frozen and unrun; this document is a reading, not a
result.

---

*Nothing above is claimed proven or measured beyond the one EXPLORATORY probe. §1 is the published
interacting-particle mathematics (STANDARD-lit, verified in the source doc, not re-verified here);
§2–§3 are `CONJECTURE-ours`; the six break points B1–B6 stand; the value `2/π` stays IMPORTED. The
insight the note reconciles is Michael's, reached from the inference side. This note authorizes no
code, no run, no lake, and makes no git commits.*
