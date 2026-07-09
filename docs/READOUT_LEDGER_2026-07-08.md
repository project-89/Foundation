# THE READOUT LEDGER — the cancellation theorem + every readout attempt

*Assembled 2026-07-08 · Claude (Fable) · R1 track. This is the spine: the load-bearing existing
theory (the first-principles cancellation theorem) stated precisely, then the complete evidence
ledger of every readout/routing attempt with its tier, its frozen token+sha, and its one-line lesson,
and the sharpest open question the whole record leaves.*

**Discipline.** No scoring run performed — this is pure assembly from frozen tokens, each of which
already carried its own two-sided falsifier / anti-confound gate (metric pre-cert satisfied by
construction, not re-introduced here). Every sha was `git cat-file`-verified to be a real commit in
the `foundation/` nested repo before citing (INTEGRITY SCAR: verify before citing). Every `file:line`
was read against the working tree. `rolling_ep.py` and `ROLLING_EP_PREREG_2026-07-08.md` are treated
**READ-ONLY** (a live agent owns them). One figure quoted in the task brief — the FD residual
`9.5e-9` — was **NOT found on disk** and is flagged below, not cited as fact.

Tiers used (honest, never rounded up): **PROVEN-KERNEL** [Lean, blessed-three `{propext,
Classical.choice, Quot.sound}`] · **PROVEN-PAPER** · **DERIVED** · **MEASURED** [frozen token + sha]
· **CARRIED** [imported/published] · **HYPOTHESIS** · **REFUTED**.

---

## 1. THE CANCELLATION THEOREM — the load-bearing existing theory

**Where it lives.** Named in the abstract at `LIVING_MIND_ARCHITECTURE_2026-07-06.md:34` and `:190-193`;
stated in full as **S2** at `LIVING_MIND_ARCHITECTURE_2026-07-06.md:2209-2241` (mirror:
`docs/living_mind_paper/06_computation_routing.md:268`); the primitive derivation is
`ROUTING_SCOUT_FASTWEIGHT_2026-07-06.md:113-127` (§1.3). Tier: **DERIVED** (paper-level, proof shown;
not Lean-certified). The equivalence "attention is fast weights" it builds on is **CARRIED** (Schlag,
Irie, Schmidhuber 2021, arXiv 2102.11174).

### 1.1 Statement (precise)

Let the substrate be the Kuramoto/XY medium with energy `H = −Σ_{ij} K_{ij} cos(θ_i − θ_j)` and flow
`θ̇ = −∇H`. Attention's affinity is an **asymmetric** outer product
`A_{ij} = φ(q_i)·φ(k_j)` with `W_Q ≠ W_K ⇒ A_{ij} ≠ A_{ji}` — the asymmetry *is* the "query ≠ key"
directedness (present-key ⇒ emit-value, which is **not** present-value ⇒ emit-key). Ask what an
asymmetric coupling `A` does when inserted into the cosine energy `H_A = −Σ_{ij} A_{ij} cos(θ_i − θ_j)`.
Differentiating (`ROUTING_SCOUT_FASTWEIGHT:120-127`):

> `∂H_A/∂θ_i = Σ_j (A_{ij} + A_{ji}) sin(θ_i − θ_j)` ⇒ force
> `f_i = −∂H_A/∂θ_i = Σ_j (A_{ij} + A_{ji}) sin(θ_j − θ_i)`.
>
> **The force depends only on the symmetric part `A_{ij} + A_{ji}`. The antisymmetric part
> `A⁻_{ij} = (A_{ij} − A_{ji})/2` cancels identically. ∎**

### 1.2 The readout/routing class it covers

**Any content-addressed routing (or "let the substrate itself read out the right binding") that is
implemented as a coupling term inside the energy `H` and delegated to the equilibrium settle.** This
is the whole class of "make the medium route by adding an attention-like bond and letting it relax."
S1's 2-key analytic toy makes the corollary concrete: with the antisymmetric offset absent, the settle
of a symmetric energy relaxes to the **sum of all stored values — the global average** — which under
distinct/bijective values carries no single value ⇒ **chance**. *This reproduces `ROUTING-FAILS`
analytically* (`LIVING_MIND_ARCHITECTURE:2274-2276`).

### 1.3 What cancels, and WHY (the mechanism)

- **What cancels:** the antisymmetric (non-reciprocal, *directed*) part `A⁻` of the affinity. Only the
  symmetric part survives — and a symmetric coupling merely re-weights the **undirected** bond
  (memory), it never selects a direction (routing).
- **Why (structural, not incidental):** the force of *any* scalar energy is `−∇H`, whose Jacobian is
  the Hessian `∂²H/∂θ_i∂θ_j` — **symmetric by Clairaut/Schwarz**. A force derived from an energy is
  therefore necessarily **reciprocal** (`∂f_i/∂θ_j = ∂f_j/∂θ_i`). Directed association requires
  `A_{ij} ≠ A_{ji}` to *act*; a non-reciprocal force is `−∇H` **of nothing**. So the very property that
  makes it attention is annihilated the instant it is asked to live inside an energy. This is why the
  program's headline is: **"attention-ness (query≠key asymmetry) and EP-hostility (non-reciprocity) are
  the same object"** (`LIVING_MIND_ARCHITECTURE:2229-2231`) — the asymmetry attention needs is exactly
  the asymmetry the EP `k_eff`-reciprocity guard is built to forbid during learning (a non-reciprocal
  force carries **no EP certificate**, `EP_GAP_LEDGER §App A`).

### 1.4 What it does NOT cover — the escape it implies

The theorem does **not** forbid routing. It forbids routing *inside the energy* and thereby **forces
the two-timescale split as a theorem, not a design choice** (`LIVING_MIND_ARCHITECTURE:2237-2241`):

1. **Learning MUST be** an equilibrium/gradient process on a **slow symmetric** `K` (EP-certified).
2. **Routing MUST be** a **fast, non-gradient** overlay `Σ_j A_{ij} sin(θ_j − θ_i)` with `A_{ij} ≠ A_{ji}`
   added **directly to `θ̇`** (outside `∇H`), computed at inference, **never learned by EP**.

The escape space is one axis with two corners (**S1**, `LIVING_MIND_ARCHITECTURE:2249-2282`,
`ROUTING_SCOUT_GAUGE §5`): **resonance** = the driven, time-dependent gauge corner (non-gradient,
chaos-risk) and **static gauge** = the time-independent Hermitian twist `K⊙e^{iA}` with `A_{ji}=−A_{ij}`
(curl-free ⇒ EP-clean by derivation, chaos-impossible by construction). The direct transcription
(fast-weight `QK^T` literally on `θ̇`) is the **CARRIED/IMPORTED** fallback.

### 1.5 Two scope limits the theorem is SILENT about (do not conflate)

The cancellation theorem is a statement about **dynamics** — what a symmetric energy's force can carry.
It says nothing about, and does **not** cause, two other measured walls:

- **It does not explain info-absence at L1.** `SUBSTRATE-NOT-READOUT`/`DG-FAILS` (below) are a
  **representation** failure — the invariant key is not *written into* the settled L1 state, so even a
  fair rich readout or a supervised upper bound finds nothing to decode. That is orthogonal to whether
  the dynamics could carry an asymmetry.
- **It does not explain decodability gaps.** `rolling-EP` (below) shows a regime where the info **is**
  present and physically carried, yet the *emergent* nearest-codeword decode under-reads a trained
  head. That is a **decodability** failure of the readout map, again orthogonal to the cancellation.

**So the ledger separates three distinct walls** — the theorem owns exactly one of them:

| Wall | Nature | Owned by | Frozen evidence |
|---|---|---|---|
| **W1 · DYNAMICS** | directed routing cannot live inside the energy | the **cancellation theorem** (DERIVED) | `ROUTING-FAILS` `7560544`; reproduced analytically |
| **W2 · REPRESENTATION** | the invariant key is not in the settled **L1** state | measured, not the theorem | `SUBSTRATE-NOT-READOUT` `9b9b6d9`; `DG-FAILS` `062cd39` |
| **W3 · DECODABILITY** | where the key IS present, the emergent decode under-extracts | measured, not the theorem | `rolling-EP` build-probe `e9b33aa` |

---

## 2. THE ATTEMPT LEDGER — every readout/routing attempt

Each row: attempt · frozen token (or status) · tier · sha/provenance · the one-line lesson. Wins,
nulls, and refutations at equal dignity; nothing rounded up.

| # | Attempt | Token / status | Tier | sha / provenance | Wall |
|---|---|---|---|---|---|
| 1 | **Mouth-MLP** (2-layer MLP on `last_phase_delta`) | HYPOTHESIS(bottleneck), *indicted* | HYPOTHESIS + MEASURED(symptom) | `LIVING_MIND_ARCHITECTURE:130,3113-3126`; number `LIVING_MIND_MASTER_HANDOFF:2157-2158` | — |
| 2 | **SUBSTRATE-NOT-READOUT** (winding-readout feature ladder) | `SUBSTRATE-NOT-READOUT` | MEASURED | `9b9b6d9`; `LIVING_MIND_ARCHITECTURE:2109-2145` | W2 |
| 3 | **FLASH overlay** (dedicated content-addressable wire) | `FLASH-ROUTES-BUT-TRIVIAL` | MEASURED | `5293052`; `HANDOFF_JUDGMENT:246` | W2 (key, not wire) |
| 4 | **DG key-encoder** (dentate-gyrus separator) | `DG-FAILS-INFO-ABSENT` | MEASURED | `062cd39`; `DG_KEY_ENCODER_PREREG:164-181`; `HANDOFF_JUDGMENT:131-144` | W2 |
| 5 | **Settle-timecourse key** (L0 drive vs L1 reservoir) | `MIXED, winner=RAW` | MEASURED | `38d8d39`; `HANDOFF_JUDGMENT:249`; `STATE.md:69` | W2 (relocates to L0) |
| 6 | **Winding address** (topological readout) | `WINDING-NO-SEPARATION-WINDOW` | MEASURED | `19149d3`; `HANDOFF_JUDGMENT:250`; `STATE.md:70` | W2 |
| 7 | **Rolling-EP emergent decode** (next-token readout) | build-probe (verdict GATED, HELD) | MEASURED(toy build-probe) | `e9b33aa`; `rolling_ep.py:569-576` **[READ-ONLY]** | W3 |
| 8 | **Engine B_succ / MouthState** (L1→L0 logit steer) | `B_succ` = the one validated actuator | MEASURED | `living_mind.rs:1,273-337,357`; `LIVING_MIND_ARCHITECTURE:2732-2742` | actuator OK, substrate open |
| 9 | **l0_clr bp-off readout** (Shannon-CLR frozen branch) | `−46%` (Python) then REGRESSED (Rust) | MEASURED(Python) + REGRESSED | `l0_clr.rs:11-19` | W3-adjacent |

### One-line lessons (in order)

1. **Mouth-MLP** — a *thin, blind wire on a rich substrate*: a 2-layer MLP on `last_phase_delta` (a
   single magnitude-only `|Δθ|` per node, `phase_momentum.rs:2-10`), whose *input is the token-ω
   golden-ratio hash, not L1's semantic state*. This is the chronic symptom the whole investigation
   exists to explain: **0.510 win rate, ~10% PPL** across apr-q1 / LM canon / cotrain
   (`LIVING_MIND_ARCHITECTURE:3113-3126`). It is implementation drift — "Mouth" is *absent from the
   original WordMind spec*, which specifies L1→L0 through Flash B_succ + K_patch, not an MLP. **[REFUTED
   as a lead; HYPOTHESIS as the bottleneck — do not lean on "readout is the bottleneck" as settled,
   `LIVING_MIND_ARCHITECTURE:1621`.]**

2. **SUBSTRATE-NOT-READOUT** — a *rich* theory-justified feature ladder (F1 raw `[cos θ, sin θ]`, F2
   QLRO low-`|k|` modes, F3 PLM fingerprint self-retrieval 1.000, F4 plaquette winding + toroidal
   holonomy, F5 Fiedler `λ₂`, `F_all`) does **not** rescue routing: best family `F_all = 0.155` vs
   flat-MLP baseline `0.119`, `Δ_kill = +0.036 ≪ KILL_MARGIN 0.15`; anti-confound witness `0.031 <
   0.10 → gate FAIL`; LOO 3/3 no flip. The *same* ladder on the position-addressed **memory** control
   returned **PARTIAL** (`0.252` vs `0.124`, `Δ +0.128`). **Lesson: "just build a better readout" is
   REFUTED for routing (half-right for memory) — nothing reads out what is not written in; routing info
   is not in the L1 representation.**

3. **FLASH overlay** — the *wire works*: a dedicated content-addressable overlay, given clean keys,
   routes **perfectly** (ID-keyed ceiling `acc = 1.000` every cell) — but the *substrate fingerprint
   cannot key it* (raw-fp `acc = 0.088 < chance 0.125`, `d′ ≈ 1.0` every cell). **Lesson: the
   bottleneck is producing a clean, context-invariant KEY from the settled state, not the readout wire
   — dissociates channel (proven) from key (absent).**

4. **DG-FAILS-INFO-ABSENT** — even the **supervised upper bound** (LEARNED-SEP, an LDA trained
   explicitly to separate) cannot lift `d′` above ~1.0 or accuracy above chance, against an ID-ceiling
   of 1.000. **Lesson: the context-invariant key is not recoverable from the settled *L1* fingerprint
   by ANY encoder — info ABSENT at L1 (distinct from cancellation; a pure representation wall). The
   un-refuted lead: key on L0's manifold UPSTREAM of the settle (WORLD_I), not L1 downstream.**

5. **Settle-timecourse** — info is robustly present and routable at the *input DRIVE* (`d′ = 10.85`)
   but **absent from the reservoir at every settle depth**; the problem is the drive→reservoir
   coupling. **Lesson: route on L0, not L1 — the settle *destroys* the separable drive signal it is
   handed.**

6. **Winding address** — topological protection buys **no premium** over a continuous imprint at the
   marginal operating point (winding `0.287` vs continuous floor `0.987`); core processes
   (vortex/antivortex annihilation, loop-hopping) defeat the vortex exactly where it is marginal.
   **Lesson: the topology-as-address hope dies at the operating point — the 8th and final in-medium
   static-address token.** *(NB: distinct from #2 — #2 used winding as a readout FEATURE; #6 uses
   winding as the ADDRESS. Same object, two roles, both fail.)*

7. **Rolling-EP emergent decode** — the substrate **carries** the signal, but the **emergent** readout
   under-extracts it: the bolted MLP head reads `0.825` at `Δ=1` where the emergent nearest-codeword
   decode reads only `0.70`, and the exact-gradient BPTT ceiling caps at `~0.6–0.7` *because of this
   readout*, so the temporal-credit verdict Q1 may land **UNRESOLVED** at toy scale
   (`rolling_ep.py:569-576`, build-time disclosure). **Lesson: info PRESENT, physically-not-decodable —
   the emergent readout caps even the exact-gradient ceiling (W3, decodability). A trained head at
   matched capacity beats the emergent decode by ~0.12.** *[These are the BUILD-TIME probe numbers, not
   the frozen verdict — the verdict is GATED and NOT fired; this rig is READ-ONLY.]*

8. **Engine B_succ / MouthState** — the **one validated** L1→behavior actuator is **B_succ logit
   steering** (LM-06, `P ≈ 1.0` in Rust, MEASURED); meaning-keyed Flash retrieval → B_succ steering
   **generalizes across paraphrase** (R1, DONE 2026-06-22, KEY-LIMITED; answer-token lift `+9.91`
   oracle vs `−0.09` histogram). MouthState / `from_mouth_state` carries the apr81-v2 mouth
   co-evolution + the EXP-103 BSuccSteering `b_succ_accumulator`. **Lesson: a memory win does NOT
   validate the substrate — the actuator wire is proven, the substrate-readout reframe stays
   HYPOTHESIS (`LIVING_MIND_ARCHITECTURE:2738-2742`).**

9. **l0_clr bp-off readout** — EXP-103 backprop-fadeout (Python `sparse_clr.py`) achieved **−46% PPL
   with backprop OFF** + CanonCLR every 5 steps; the Rust apr-q1 port **REGRESSED** (plateaued at
   `F1 ≈ 0.025`) because the entire frozen-branch Shannon-CLR pathway was absent, now restored to the
   canonical Shannon-CLR (LT-174) form (`l0_clr.rs:11-19`). **Lesson: bp-off learning *worked* in the
   Python prototype then regressed at the Rust readout/frozen-branch port — the −46% is a
   not-yet-reproduced prototype result; the readout/frozen-branch pathway is fragile.**

### The two related-physics anchors (context, not readout attempts)

- **WORLD_I** (`HANDOFF_JUDGMENT:136-140`, `reference_l0_manifold_world_i`): the invariant meaning is
  independently *MEASURED* **PRESENT in L0's coupling MANIFOLD** (sep `+0.092`) and *discarded by the
  histogram Flash key*. The DG test's MANIFOLD family read an *L1* manifold (downstream of the L0→L1
  wire); keying on **L0's manifold position, upstream of the settle, is still UNTESTED** — the one
  measured move left.
- **Settle-timecourse `d′ = 10.85`** (row 5) is the quantitative twin of WORLD_I: separability lives at
  the drive/L0 surface and is annihilated by the settle into L1.

---

## 3. THE SHARPEST OPEN QUESTION

The record has done something a single null cannot: it **separated three walls and assigned each to a
different mechanism**, and — critically — *no single move has been aimed at their union.*

- **W1 (dynamics)** is a theorem: directed routing cannot live inside the energy. Its own residue is
  narrow but real — the theorem tells us routing *must* be a fast non-gradient overlay outside `∇H`,
  **but every out-of-energy overlay tested has failed for a reason the theorem does not predict**:
  resonance died because *the coupling fights the address* (`RESONANCE-FAILS`, `9d34617`; in-task lock
  `1.00 → 0.08`), static gauge because *the medium scrambles the phases* (`GAUGE-FAILS`, `f28eb39`).
  So the theorem says *where* routing must live; it does **not** say any overlay there survives the
  medium.
- **W2 (representation)** was hit by readout-side moves (rich ladder, supervised DG, winding) that all
  read the **L1** state *downstream* of the settle — and the settle is exactly what destroys the
  separability that provably exists at the **L0 drive** (`d′ = 10.85`) and in **L0's coupling manifold**
  (WORLD_I sep `+0.092`).
- **W3 (decodability)** was hit only by an **emergent** nearest-codeword decode, which a trained head at
  matched capacity beats by ~0.12.

**The one unattacked move is the union of the three escapes:** a readout **keyed on L0's coupling-
manifold position UPSTREAM of the settle** (beats W2 — reads where the info is, before it is destroyed),
**decoded by a trained head at matched capacity** (beats W3 — closes the emergent-vs-trained gap),
**routed by a fast non-gradient overlay outside the energy** (respects W1 — the only place the theorem
permits routing to live). Each wall was breached-or-explained by a *different* mechanism; **none has
been attacked by the composite.**

> **Sharpest open question.** *Does keying on L0's manifold position upstream of the settle recover the
> invariant key that L1 destroys (WORLD_I / settle-timecourse predict YES) — and if so, can a trained
> readout on that key drive a fast non-gradient overlay (static-gauge / fast-weight, the only
> theorem-legal home for routing) to clear the routing margin — or does the medium scramble/fight even
> an upstream address, making content-routing substrate-irreducible on a critical Kuramoto lattice?*

The honest guard the whole ledger earns (`HANDOFF_JUDGMENT:142-144`): **if the L0-manifold-upstream key
also fails, the limit is real — report it; do not try a seventh in-medium mechanism.** The
cancellation theorem has already told us the only legal escape is out-of-energy; the open question is
whether that escape, fed an upstream key and read by a trained head, survives the medium.

---

*Provenance note. All nine shas `git cat-file`-verified in `foundation/`. Cancellation theorem: DERIVED
(`LIVING_MIND_ARCHITECTURE:2209-2241`, `ROUTING_SCOUT_FASTWEIGHT:113-127`). Kernel this builds on:
`BindingRelaxation.lean:90` (`restrictedEnergy_hasGradientAt` — the settle = clamped relaxation),
`:164` (`kuramoto_binding_omegaLimit_subset_critical`), `FiniteTempEP.lean:206`, `R0Interval.lean`
(R₀(2/π)=0.30320246), `Fiedler.lean`, `ModeMap.lean`, `EntropySpectrum.lean`, `NestedDepth.lean` (NPD),
`Growth.lean`. **Unverified figure flagged:** the FD residual `9.5e-9` quoted for the rolling-EP BPTT
gradcheck was NOT found on disk (the ep_kuramoto gradcheck present is `grown_encoder` `1.95e-7`) — the
BPTT ceiling `~0.6–0.7` IS verified at `rolling_ep.py:569-576`; the exactness residual is carried from
the task brief, not independently confirmed.*
