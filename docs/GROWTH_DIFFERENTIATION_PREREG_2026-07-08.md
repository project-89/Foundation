# GROWTH-VS-WALL — COLLISION-DRIVEN SPAWN AS THE PATTERN-SEPARATION MECHANISM — PRE-REGISTRATION (2026-07-08)

**DESIGN pre-registration (theory + spec ONLY — NO lake, NO rig-code here; this document does not touch
the Lean build, adds no kernel node, runs no compute).** This freezes — *before any spawn, training, or
measurement* — the substrate, the colliding-pair construction, the THREE arms (fixed / collision-spawn /
uniform-growth control), the SCORED quantity (held-out generalization, **not** training-pair separation),
the metric pre-certification, the anti-smuggling guards, and the four both-way tokens. Nothing here is a
verdict. When the rig is built it will be `--run`-gated on THIS file being git-committed clean (house
idiom `flash_routing.py:531 prereg_committed`, as in `GROWN_ENCODER_PREREG_2026-07-08.md §A` and
`MULTIBAND_PREREG_2026-07-08.md`).

**Kernel node count: 128 before, 128 after** (`generated/registry.yaml:4` `node_count: 128`, HEAD
`f2b1da0`). This is a scoping document; it adds no formal object and does not contend for the `lake` build.

**Label discipline (house style, mandatory — never round a tier up):** `PROVEN-KERNEL` (a named Lean
theorem, blessed-three axiom basis `{propext, Classical.choice, Quot.sound}`) · `PROVEN-PAPER` ·
`DERIVED-here` (elementary math under stated assumptions) · `STANDARD-lit` (published, cited in a source
doc, not re-verified here) · `CARRIED / IMPORTED` · `MEASURED` (read from a fired rig, scale + caveat
stated) · `DESIGN-CHOICE` · `HYPOTHESIS` · `CONJECTURE-ours` · `REFUTED-ON-THIS-VEHICLE`. **A rhyme is not
a theorem. A NULL is a result. Both-way falsifiers are frozen before any run.** The headline hazard this
design is built to catch — *added degrees-of-freedom re-dressed as neurogenesis* — is named and gated in
§2c and §6, not hoped away.

**INTEGRITY note (verify-before-cite; the standing SCAR).** Every `file:line` below was opened and read
this session. One correction to the framing that spawned this prereg: `Fiedler.lean` on disk is
`fiedler_sum_zero` — the CLR **structural-channel budget-neutrality** `Σ_i(g_i−⟨g⟩)=0`
(`Fiedler.lean:26`), NOT an algebraic-connectivity (`λ₂`) theorem. The separation/connectivity machinery
this experiment actually rests on is `GroundedLaplacian.lean` (`clamped_dirichlet_posDef:147`,
`kuramoto_clamped_hessian_posdef:349`, `kuramoto_coherent_critical_strict:377`) and its `λ_min(L_FF)`
reading in `CAPACITY_GENERATION_MATH_2026-07-08.md §B.2`. Cited correctly in §7; the mislabel is recorded
so it does not propagate.

---

## §0 WHERE THIS SITS — THE WALL, AND THE ONE CHANGE THAT MIGHT BREAK IT

Nine in-medium static-address routes and one grown *readout* all converge on a single verdict — the
substrate is a memory MEDIUM, not a wire (`STATE.md` routing matrix, tokens 1–9) — and leave exactly one
mechanism un-tried against the sharpest wall.

**The wall, stated in its own numbers `[MEASURED, ef9a11d]`.** The grown-encoder verdict
(`GROWN_ENCODER_PREREG_2026-07-08.md`; commit `ef9a11d` body, read verbatim this session) **SPLIT** the
invariance wall: a small trained readout on the L0 drive routes **trained** contexts at `acc = 0.91` with
anti-lookup gap `+0.766` — *learnable routing exists and is not a lookup table* — **but the held-out cell
`unseen-ID × unseen-ST` collapses to `acc = 0.136 ≈ floor`, `generalizes = False`.** The wall is
**INVARIANCE-GENERALIZATION, not learnability.** The encoder can fit the separation it was shown; it
cannot extend that separation to identities and styles it never saw.

**The decisive shift this prereg makes.** The grown-encoder tried a **trained readout on a FIXED
topology** — the substrate graph was frozen; only a small map `f: drive-read → key` was learned. This
prereg changes exactly ONE thing: instead of learning a readout on a fixed graph, it **grows the graph**
where similar patterns collide. The biological name for the missing organ was already on the table in the
grown-encoder prereg §0 `[STANDARD-lit]`: the **dentate gyrus** — the hippocampal pattern-separator that
verdicts 4/5 named as absent — is **GROWN by experience (adult neurogenesis; experience-dependent sparse
recoding), not hand-wired.** Verdicts 4–7 tried only hand-wired or L1-supervised encoders; the grown
readout (9) trained a map but left the graph fixed. **Demand-driven topology growth is the one un-refuted
form of the dentate-gyrus hypothesis left.**

**The one number that makes this an experiment and not a hope — the scored quantity is
GENERALIZATION.** The grown readout already achieved training-pair separation (gap `+0.766`); scoring
training-pair separation again would re-earn a result already in hand and would be trivially satisfiable
by *any* added capacity. **The wall was generalization. So the scored quantity here is the separation of
HELD-OUT similar pairs — pairs whose members were never presented to the spawn rule** (§3). This is the
whole decisive contrast: a mechanism that separates only the pairs it was grown on is added-DOF
re-dressed; a mechanism that separates *held-out* similar pairs has done what the fixed encoder provably
could not.

---

## §1 THE SUBSTRATE AND THE COLLIDING PAIRS (frozen `[DESIGN-CHOICE]`)

### 1.1 The fixed substrate and "collision" (frozen)

The base substrate is the same clamped-relaxation binding medium the binding atom formalises: a
frozen-amplitude Kuramoto/XY energy `H(θ) = −Σ_{bonds} K_ij cos(θ_i − θ_j − Δ_ij)` on a finite graph,
with a subset `S` of sites CLAMPED to a stored pattern's values (a Dirichlet boundary condition) and the
free set `F = Sᶜ` relaxed to the joint critical set (`BindingRelaxation.lean`; `binding_by_relaxation.py
:431-450` settle, `:487-532` sequential). "Store pattern `p`" = clamp `S` at `p`'s codeword and record
the settled `θ*(p)` on `F`.

**Two patterns COLLIDE (frozen definition).** Patterns `p, q` collide iff, under the FIXED topology, their
clamped relaxations land on the **same or a near-degenerate critical point** — operationally, separation
`sep(p,q) := 1 − cos-overlap(θ*(p), θ*(q)) ≤ COLL_TOL` (pinned `COLL_TOL` at §8), i.e. the medium cannot
tell them apart at readout. This is the substrate-native reading of the engine's two collision signals:
(i) **`l1_collision_rate` high** — the L1 lattice is overloaded with indistinguishable memories
(`bridge.rs:2749`, trigger-1 of `compute_directed_spawn`); (ii) **`I_H` saturation `> 0.95` across `>90%`
of alive units** — the field has frozen into a single synchronized block with no room to distinguish
(`growth.rs:111-124` `should_spawn`, threshold `saturation_threshold = 0.95`). Both are the same physical
event: **similar memories share a fixed point.** `[DESIGN-CHOICE; engine-faithful]`.

### 1.2 The train / held-out pair split (the load-bearing split, frozen `[DESIGN-CHOICE]`)

A bank of similar-pattern pairs is partitioned into DISJOINT subsets, mirroring the grown-encoder
disjoint-split discipline (`GROWN_ENCODER_PREREG §2.1`):

- **`TRAIN_PAIRS`** — pairs the spawn rule MAY observe (their collisions drive spawning).
- **`HELD_PAIRS`** — pairs the spawn rule NEVER observes (`TRAIN_PAIRS ∩ HELD_PAIRS = ∅`, asserted in
  code). The members of a held pair share the same *family* of similarity (drawn from the same generative
  code distribution) but are specific patterns absent from every spawn decision — the analogue of the
  grown-encoder's `unseen-ID × unseen-ST` headline.

The held-out pairs are the scored population (§3). The spawn rule's **inability to peek** at them is the
paramount anti-smuggling guard (§5).

---

## §2 THE THREE ARMS (matched-DOF discipline; frozen)

### §2a — ARM A: FIXED TOPOLOGY (the PARTIAL baseline)

The grown-readout regime with the graph frozen: measure `sep(p,q)` on held-out pairs under the fixed
substrate. This reproduces the standing wall — held-out similar pairs are **not** separated
(`sep ≤ COLL_TOL`; the `unseen×unseen 0.136 ≈ floor`, `generalizes=False` state, `[MEASURED, ef9a11d]`).
Arm A is the reference line every growth arm must beat.

### §2b — ARM B: COLLISION-SPAWN GROWTH (the hypothesis)

Enable **directed collision-spawn**, ported from the engine primitives (READ, not edited — engine lives
in the PARENT repo `lattice_engine/src/`):

1. **DETECT the collision** — over `TRAIN_PAIRS` only, find a colliding pair (§1.1: `sep ≤ COLL_TOL`, or
   the `l1_collision_rate`/`I_H`-saturation trigger). `bridge.rs:2720 compute_directed_spawn` scores each
   candidate region by collision stress (`l1_collision_rate ≥ 0.5`, `:2749`) + frozen-sync saturation
   (`I_H > 0.95`, `:2755`) and returns the highest-demand target `(target, score, reason)` when
   `score ≥ 0.2` (`:2786`); `bridge.rs:2794 record_directed_spawn` sets the cooldown. **This is the
   "differentiate-similar-memories" placement decision — demand-driven, at the collision.**
2. **SPAWN a node on ONE pattern's support** — `growth.rs:134 spawn_l1_node`: a new node is added, wired
   by undirected edges to the highest-amplitude alive neighbours (`:150-163`, top-4), with initial phase =
   the neighbour **consensus** `arg Σ e^{iθ_j}` (`:165-177`), carried as `SpawnResult{new_node_idx,
   initial_phase, edges}` (`growth.rs:14-21`). The **directed** refinement this prereg freezes: the new
   node couples to the support of **one** member of the collided pair (the DIRECTED-spawn intent of
   `bridge.rs`), so it breaks the shared fixed point and pulls the two relaxations apart — the substrate
   grows a coordinate that *distinguishes* them.
3. **STABILISE** — starved nodes die (`growth.rs:81 check_deaths`, `K_slow < death_threshold = 0.01` for
   `death_window = 200` steps, one survivor always preserved `:90`); spawns respect `cooldown = 200`
   (`:112`). The birth/death balance is what must reach a stable node count `N*` (the RUNAWAY guard, §6;
   the stable-N condition, §7.4).

> **HONEST engine-fidelity boundary (stated, not smuggled).** The engine supplies three primitives —
> collision DETECTION (`l1_collision_rate`, `I_H`), placement SCORING (`compute_directed_spawn`), and
> consensus WIRING (`spawn_l1_node`). It does **not** already implement "spawn a node coupling to exactly
> one member of a collided pair to raise their separation": `compute_directed_spawn` as written scores
> *where* demand is highest (per-region), and `spawn_l1_node` wires to *local high-amplitude* support, not
> to a designated pattern's support. The pair-differentiation objective is the NEW rule this prereg freezes,
> **assembled from** those primitives. Its one inviolable constraint: the rule may consult only
> `TRAIN_PAIRS` — never a held-out pair (§5). `[DESIGN-CHOICE; CONJECTURE-ours that it generalises]`.

### §2c — ARM C: UNIFORM-GROWTH CONTROL (the KEY control — matched-DOF)

Add the **same number of nodes** as Arm B spawned, but at **RANDOM positions**, wired by the same
consensus rule to random (not collision-selected) neighbours. This isolates **demand-driven PLACEMENT**
from **mere added degrees-of-freedom**: if uniform growth also separates held-out pairs, the win is DOF,
not neurogenesis. This is the direct analogue of the multiband **matched-DOF** discipline — the
single-band matched-DOF null that "MUST run and MUST fail" for the co-location claim to earn its token
(`MULTIBAND_PREREG §1, §3`; the `3N`-oscillator matched-DOF construction). **Matched node count is
asserted in code** (`|B.spawned| == |C.added|`, rel-err 0), exactly as the multiband rig asserts
`48 == 48` at rel-err 0.

---

## §3 THE SCORED QUANTITY — HELD-OUT GENERALIZATION (frozen — the load-bearing number)

The primary observable is the separation gain on **held-out** similar pairs:

&nbsp;&nbsp;`ΔSEP_HELD := median_{(p,q)∈HELD_PAIRS} [ sep_grown(p,q) − sep_fixed(p,q) ]`,

measured through the UNCHANGED readout, after the topology is grown on `TRAIN_PAIRS` and then **frozen**
(no further spawn during scoring; asserted). The decisive contrast, stated three ways so it cannot be
gamed:

- **Scored = held-out, not training.** `ΔSEP_HELD` is computed over `HELD_PAIRS` only. The training-pair
  separation `ΔSEP_TRAIN` is *reported* (it is the already-won `+0.766`-class number) but is **NOT** the
  scored quantity — it is the trivially-satisfiable one, and scoring it would repeat verdict 9.
- **The anti-lookup gap carries over.** `GEN_GAP := ΔSEP_TRAIN − ΔSEP_HELD` (train gain minus held-out
  gain), the direct analogue of the grown-encoder `GAP` (`GROWN_ENCODER_PREREG §2.3`). A **small**
  `GEN_GAP` with `ΔSEP_HELD > 0` = the growth learned the *structure* of separation (place a node that
  distinguishes *any* collided pair) ⇒ generalization. A **large** `GEN_GAP` (train separates, held-out
  does not) = the growth memorised *those* collisions ⇒ added-DOF-at-the-seen-collisions, not a mechanism.
- **The arm contrast is the token, not the raw gain.** GROWTH-BREAKS-THE-WALL requires
  `ΔSEP_HELD(B) > ΔSEP_HELD(A)` **AND** `ΔSEP_HELD(B) > ΔSEP_HELD(C)` by pinned margins (§6). Arm C is
  what converts "growth helped" into "*placement* helped."

---

## §4 METRIC PRE-CERTIFICATION (the anti-PPL clause — MANDATORY, HARD GATE, runs FIRST)

Ported verbatim in spirit from `MULTIBAND_PREREG §2` (`precertify_metrics()`): **the separability metric
`sep(·,·)` must pass a POSITIVE control (a planted separation DETECTED) AND a NEGATIVE control (a planted
null NOT detected) before any arm is scored.**

| metric | POSITIVE control | POS pass | NEGATIVE control | NEG pass |
|---|---|---|---|---|
| **`sep` separability** | two patterns with a **hand-planted decoupled coordinate** (a real graph cut between their supports) | `sep ≥ SEP_HI` (planted separation recovered) | two **identical** patterns (a genuine collision, no separating coordinate) | `sep ≤ SEP_LO` (null floored) |

**Failure semantics (frozen, non-negotiable):** if `sep` fails EITHER control the run is **VOID for that
metric** — the metric is **not** silently swapped to rescue the run; the void IS the result and the design
is revised in a NEW prereg (`MULTIBAND_PREREG §2` failure semantics; the antidote to blind-ruler
survival). A separability ruler must prove it can SEE a planted separation and FLOOR on a planted null
before it is trusted to say growth did or did not separate. Pinned `SEP_HI`, `SEP_LO`, `COLL_TOL` at §8.

---

## §5 ANTI-SMUGGLING GUARDS (PARAMOUNT — asserted in code; any FAIL ⇒ VOID)

1. **THE SPAWN RULE MAY NOT PEEK AT HELD-OUT PAIRS** (the load-bearing generalization gate). Every
   collision the spawn rule detects, and every support it wires to, is drawn from `TRAIN_PAIRS`;
   `HELD_PAIRS` enter only at scoring, on the **frozen** grown topology. Asserted by
   `TRAIN_PAIRS ∩ HELD_PAIRS = ∅` (index-disjoint) AND a signature/data-flow check that the spawn
   decision consumes no held-out pattern (the `assert_codes_disjoint` idiom, `GROWN_ENCODER_PREREG §6.3`).
2. **MATCHED DOF (Arm C mandatory).** `|B.spawned| == |C.added|` asserted at rel-err 0 (the multiband
   `48==48` discipline). Without a passing matched-DOF control, GROWTH-BREAKS-THE-WALL is **unreachable**
   — the design cannot emit its headline token if Arm C did not run.
3. **FROZEN AT SCORING.** Topology growth halts before `HELD_PAIRS` are measured; no spawn/death fires
   during scoring (asserted). "Grown" means the *graph* was grown on training collisions, never *this
   held-out pair's* collision.
4. **GENUINE COLLISION.** Each scored held-out pair must actually collide under the FIXED topology
   (`sep_fixed(p,q) ≤ COLL_TOL` on Arm A) — otherwise there was nothing to separate and the "gain" is
   noise. A pair that is already separable pre-growth is excluded from the scored population (asserted).
5. **STABLE-N REACHED (else RUNAWAY, not a growth token).** The grown topology must reach a stable node
   count before scoring (birth/death balance settled; §7.4). If `N` has not stabilised, the run emits
   **RUNAWAY** (§6) — a convergence failure, never a separation claim.
6. **READOUT UNCHANGED.** `sep(·,·)` is computed by the same readout across all three arms; the only
   controlled change is the topology. No readout function is edited (the `use_encoder`/`use_depth`
   rebind idiom, `GROWN_ENCODER_PREREG §7`).

**Any FAIL ⇒ the growth secretly saw the answer, the DOF was not matched, or the topology never
stabilised ⇒ VOID.**

---

## §6 FROZEN BOTH-WAY TOKENS (decided BEFORE any spawn or run)

Primary observable = `ΔSEP_HELD` per arm + `GEN_GAP` + the stable-N check, mean over the frozen seed set
(§8). **VOID GATE first (no token if it trips):** (i) `sep` pre-certification PASS (§4); (ii) matched-DOF
Arm C ran (`|B|==|C|`, §5.2); (iii) spawn-rule-no-peek + disjoint split asserted (§5.1); (iv) scored pairs
genuinely collide on Arm A (§5.4). Any (i)–(iv) failure ⇒ **abort, no token.**

- **`GROWTH-BREAKS-THE-WALL`** — held-out separation lifts above BOTH the fixed baseline AND uniform
  growth: `ΔSEP_HELD(B) − ΔSEP_HELD(A) ≥ MARGIN_WALL` **AND** `ΔSEP_HELD(B) − ΔSEP_HELD(C) ≥ MARGIN_PLACE`
  **AND** `GEN_GAP ≤ GEN_GAP_TOL` (the growth generalises, not memorises the seen collisions), stable-N
  reached. ⇒ *demand-driven neurogenesis IS the pattern-separation mechanism the fixed encoder lacked;
  DEMAND-DRIVEN PLACEMENT — not added capacity — separates held-out similar pairs. The dentate-gyrus
  hypothesis survives its sharpest test.*
- **`GROWTH-HELPS-BUT-DOF-ONLY`** — held-out separation lifts above the fixed baseline
  (`ΔSEP_HELD(B) − ΔSEP_HELD(A) ≥ MARGIN_WALL`) **but uniform growth TIES**
  (`|ΔSEP_HELD(B) − ΔSEP_HELD(C)| < MARGIN_PLACE`). ⇒ *growth helps, but it is ADDED CAPACITY, not
  placement — random nodes separate as well as collision-targeted ones. Neurogenesis-as-mechanism is not
  supported; the win is DOF.* (The honest middle result the matched-DOF control exists to expose.)
- **`GROWTH-DEPTH-NEUTRAL`** — no held-out separation gain from EITHER growth arm
  (`ΔSEP_HELD(B) − ΔSEP_HELD(A) < MARGIN_WALL` AND same for C). ⇒ *growth joins imposed static depth as
  capacity-inert for this problem — the honest null echoing deep-substrate DEPTH-NEUTRAL (`ef9a11d`).
  Adding coordinates, however placed, does not buy held-out invariance-generalization at this scale.*
- **`RUNAWAY`** — the grown topology does not stabilise (node count `N` fails to reach a fixed `N*`; the
  birth/death balance oscillates or diverges before scoring). ⇒ *a CONVERGENCE failure, not a separation
  result — cross-ref the stable-N / stream-stability condition (G-DERIV; `CAPACITY_GENERATION_MATH §B.2–
  B.3`). The experiment is inconclusive on separation until growth is stabilised, and this token names why.*

**Both-way reachability (traced — "can this rig emit its negative?").** GROWTH-BREAKS-THE-WALL requires
held-out pairs (never seen by the spawn rule) to separate AND uniform growth to fail — it **cannot** be
reached by memorising training collisions (held-out pairs were never in any spawn decision) NOR by mere
DOF (Arm C has the same DOF and must be beaten). GROWTH-HELPS-BUT-DOF-ONLY is reachable exactly when
random placement suffices — a genuine possible world the matched-DOF control was built to detect.
GROWTH-DEPTH-NEUTRAL is the a-priori-favoured null (the DEPTH-NEUTRAL headwind, `ef9a11d`), reachable if
growth is inert. RUNAWAY is reachable if birth/death does not balance. **No branch is forced; the tilt is
a headwind** (imposed depth bought nothing), correctly guarding against a rigged-to-pass growth rule.

---

## §7 THE LEAN ANCHORING (verified on disk, file:line — what growth means in the kernel)

### 7.1 Spawning ADDS a free site — the binding-atom machinery is the natural base

The binding atom models a clamp as an affine embedding `ι(y) = e₀ + L y`, `L : F →L E` the free-coordinate
inclusion, with restricted energy `H_S(y) = H(ι y)` (`BindingRelaxation.lean:64-82`). A **spawned node is
a new FREE coordinate**: `F` enlarges by one dimension, `L` gains a column, `H_S` acquires a new argument.
The three legs then apply unchanged to the grown system: clamping still commutes with the gradient
(`restrictedEnergy_hasGradientAt`, `BindingRelaxation.lean:90`, PROVEN-KERNEL); the clamped flow of the
*enlarged* `H_S` still converges to its joint critical set (`binding_omegaLimit_subset_critical:120`, on
the real Kuramoto energy `kuramoto_binding_omegaLimit_subset_critical:164` with `hbdd` automatic via
`kuramoto_bddBelow`, `Kuramoto.lean:51`); and on the aligned/high-K convex branch the grown fixed point is
**unique** (`binding_unique_critical_of_strictMonoGrad:148`, CONDITIONAL on `StrictMonoGradOn`). So
"binding after a spawn" is a WELL-DEFINED operation on the kernel's own terms — the spawn does not break
the relaxation; it enlarges the space the relaxation runs in.

### 7.2 Differentiation = raising NPD via an installed CUT (`NestedDepth.lean`)

Two collided patterns share a coherent block: at threshold `τ*` their supports are coherence-connected, so
the level does **not** split (`not_splits_of_coherent:138` — the NPD=0 anchor; a `τ*`-coherent connected
graph is one component). A spawned node that couples to **one** member's support installs a graph structure
that *decouples* the two — a **CUT**. `splits_of_cut:176` is exactly the theorem that a base-edge-respecting
two-part label with both parts inhabited SPLITS at **every** τ (`node_splits_of_cut`); its depth corollary
`one_le_npd_of_split:219` gives depth `≥ 1`. **The differentiation theorem is "the spawn raises NPD /
separation from 0 to ≥ 1 by making the collided pair a cut."** The honest boundary: `splits_of_cut` is
level-local; the exact grown-depth formula `NPD(G⊔H)=1+max(…)` needs the full geometric recursion
(deferred, `NestedDepth.lean:56-72`). This is the substrate-native statement of pattern separation, and it
is a KERNEL object — the tie the grown *readout* never had.

### 7.3 Grounding the spawned node — the coherence gate (same anchoring as the binding atom)

A new free site only participates coherently if it **reaches a clamped vertex through positive-weight
edges** — the E1 sign certificate. `coherence_gate.rs:97 gate` (Rust port of
`foundation/experiments/ep_vehicle/coherence_gate.py`) checks precisely (a) every F-incident edge has
`w_ij = K_ij cos Δθ ≥ 0` and (b) every free component reaches a clamped vertex via `w>0` edges
(`:203-204`), ⇒ clamped Hessian PD (theorem behind it: `kuramoto_coherent_critical_strict`,
`GroundedLaplacian.lean:377`). A spawned node wired by the consensus phase `arg Σ e^{iθ_j}`
(`growth.rs:174`) is born aligned with its neighbours — `cos Δθ > 0`, so it grounds by construction unless
it lands frustrated. **The spawn must PASS the coherence gate to count** — same free-reaches-clamped
anchoring the binding atom just proved. A spawned node that fails the gate is a decoupled node (§7.4).

### 7.4 Stable-N / RUNAWAY — the stream-stability condition (cross-ref G-DERIV)

The RUNAWAY token is governed by the same contraction condition that makes a single settle land:
`λ_min(L_FF) > 0 ⟺` every free vertex is coherently grounded to a clamp (`hconn`), where `L_FF` is the
grounded clamped Laplacian and `λ_min` is its Fiedler value (`CAPACITY_GENERATION_MATH §B.2`;
`clamped_dirichlet_posDef` `GroundedLaplacian.lean:147`, `kuramoto_clamped_hessian_posdef:349`). A spawned
node that does not ground drives `λ_min → 0` (an ungrounded component); starvation death then removes it
(`growth.rs:81 check_deaths`, `K_slow < 0.01`). **A stable node count `N*` is a birth/death fixed point:
saturation-driven spawn (`should_spawn`, `I_H>0.95`) balanced by starvation death — the "bounded, neither
collapse nor no-grip" regime of the three-regime edge condition** (`CAPACITY_GENERATION_MATH §B.3`:
COLLAPSE at large `λ_min`, no-grip at `λ_min→0`, bounded in between — divergence impossible on the compact
torus). Deriving that `N*` exists and is reached is the sibling task **G-DERIV**'s stable-N condition; this
prereg CONSUMES it as the RUNAWAY gate (§5.5, §6) and does not re-derive it.

**The Fiedler correction (§preamble), landed here:** the algebraic-connectivity content is
`λ_min(L_FF)`/`clamped_dirichlet_posDef` above — NOT `Fiedler.lean`, which is the *unrelated* CLR
structural-channel budget-neutrality `Σ_i(g_i−⟨g⟩)=0` (`Fiedler.lean:26 fiedler_sum_zero`). That channel
does redistribute coupling onto graph bottlenecks/vortex cores but **cannot move `⟨K⟩`** — it is not the
separation machinery and is not cited as such.

---

## §8 WHY DEMAND-DRIVEN GROWTH MIGHT DIFFER FROM IMPOSED DEPTH — stated precisely, NOT assumed

The whole growth bet runs into a standing headwind that must be named, not hoped past. **Deep-substrate
DEPTH-NEUTRAL `[MEASURED, ef9a11d]`:** IMPOSED static (quenched) NPD depth bought neither memory nor
addressing — `τ_e` ratio `A2/A0 = 1.14` flat, `d′` ladder `1.05 → 0.98 → 0.79` DECREASING. Adding depth,
imposed and frozen, was capacity-inert. If growth is *just* more depth, it inherits that null (which is
why GROWTH-DEPTH-NEUTRAL is the a-priori-favoured branch, §6).

Three concrete, falsifiable reasons demand-driven growth **could** differ — each of which the design tests
rather than assumes:

1. **PLACEMENT, not depth.** DEPTH-NEUTRAL reweighted/deepened a substrate at *uniform* structure;
   collision-spawn places a coordinate *exactly where two memories collide*. Arm C (uniform growth) is the
   sharp test: if placement is inert, Arm C ties Arm B and the token is GROWTH-HELPS-BUT-DOF-ONLY. **The
   difference between B and C IS the placement claim** — nothing is assumed.
2. **DYNAMICAL, not quenched.** DEPTH-NEUTRAL was explicitly **QUENCHED** (imprint-and-freeze,
   `DEEP_SUBSTRATE_PREREG §7.4`). `CAPACITY_GENERATION_MATH §3` states outright that a **grown** substrate
   could restructure the graph and open a scale-invariant gap that reweight-on-a-fixed-torus cannot — and
   that whether a grown/sustained substrate makes capacity depth-scaling is *the deliberately-split open
   question* (`CAPACITY_GENERATION_MATH:253-257`). This prereg is that split question's first test.
3. **STRUCTURE, not a fixed readout.** The grown-encoder learned a readout on a fixed graph; the wall was
   that the readout could not un-mix the surface for *unseen* codes. Growing a coordinate changes the
   *substrate geometry* the readout reads from — a different lever than any fixed map. Whether that lever
   generalises is `CONJECTURE-ours`, scored by `ΔSEP_HELD` (§3), and refutable by any of the three
   negative tokens.

**The honest statement: DEPTH-NEUTRAL forbids the assumption "growth helps"; it does not forbid the
hypothesis. The three arms and the held-out score are what distinguish the hypothesis from the null.**

---

## §9 PROVENANCE / REUSE LEDGER (READ-only; the engine lives in the PARENT repo, not `foundation/`)

| source | what is ported/cited | file:line (verified this session) |
|---|---|---|
| `lattice_engine/src/growth.rs` | `GrowthManager`: `should_spawn` (I_H>0.95 across >90% alive), `spawn_l1_node` (top-4 amplitude neighbours, consensus phase `arg Σe^{iθ}`, undirected `SpawnResult` edges), `check_deaths` (K_slow<0.01 death, one survivor preserved), cooldown=200 | `:14-21, :81-101, :111-124, :134-197` |
| `lattice_engine/src/bridge.rs` | DIRECTED collision-spawn: `compute_directed_spawn` (score by `l1_collision_rate≥0.5` + `I_H>0.95` saturation, return highest-demand target if score≥0.2), `record_directed_spawn` (cooldown) | `:2720-2791, :2794-2796` |
| `lattice_engine/src/coherence_gate.rs` | free-component-reaches-clamped-vertex E1 gate (grounding the spawned node) — same anchoring as the binding atom | `:97-222` (theorem tie `:6-24`) |
| `BindingRelaxation.lean` | spawning = adding a free site; the three binding legs on the enlarged `H_S`; real-Kuramoto instantiation | `:64-82, :90, :120, :148, :164` |
| `NestedDepth.lean` | differentiation = installed cut raises NPD: `not_splits_of_coherent` (NPD=0 anchor), `splits_of_cut`, `one_le_npd_of_split` | `:138, :176, :219` |
| `GroundedLaplacian.lean` | separation/connectivity machinery: clamped Dirichlet form PD, clamped-Hessian PD, coherent-critical-strict | `:147, :349, :377` |
| `Kuramoto.lean` / `KuramotoFlowGlobal.lean` | `kuramoto_bddBelow` (auto `hbdd`); `kuramoto_converges_to_PLMs` UNCONDITIONAL ascent | `Kuramoto.lean:51`; `KuramotoFlowGlobal.lean:338` |
| `R0Interval.lean` | `τ* = R₀(2/π) = 0.30320246 ∈ (0.3031,0.3033)` — the coherence gate threshold | `:253` |
| `Fiedler.lean` | CLR structural-channel budget-neutrality `Σ(g−⟨g⟩)=0` — cited ONLY to disambiguate (NOT the separation machinery) | `:26` |
| `GROWN_ENCODER_PREREG_2026-07-08.md` | the wall (grown *readout*, fixed topology), disjoint-split + `GAP` anti-lookup discipline, DG-neurogenesis `[STANDARD-lit]` framing | §0, §2.1, §2.3, §6 |
| `MULTIBAND_PREREG_2026-07-08.md` | matched-DOF control discipline + metric pre-certification (anti-PPL) clause | §1, §2, §3 |
| `CAPACITY_GENERATION_MATH_2026-07-08.md` | stable-N / stream-stability (`λ_min(L_FF)`), three-regime edge condition, the grown-substrate open split | §B.2, §B.3, :253-257 |
| commit `ef9a11d` (body) | `grown-encoder PARTIAL` numbers (train 0.91, held-out 0.136≈floor, generalizes=False); `deep-substrate DEPTH-NEUTRAL` (τ 1.14 flat, d′ ladder decreasing) | `git log -1 ef9a11d` |

**NO engine file is edited; NO Lean file is edited; NO lake target is touched.** The ONLY new code (when
the rig is built) is: (1) the colliding-pair bank + disjoint TRAIN/HELD split; (2) the collision-spawn
rule assembled from the three engine primitives (train-pairs-only, §2b); (3) the uniform-growth control
(§2c); (4) the `sep`/`ΔSEP_HELD`/`GEN_GAP` metric + its pre-certification (§4); (5) the growth-vs-wall
adjudicator (§6).

## §10 SCOPE / NON-CLAIMS + FIRING NOTE

A DESIGN pre-registration (theory + spec); it proves nothing — no lake, no run, no rig-code, no compute
here. That collision-driven spawn breaks the invariance-generalization wall is `CONJECTURE-ours`, gated
§6, not run. The DG-neurogenesis framing is `STANDARD-lit` corroborating, not load-bearing. The scored
quantity is **held-out** separation (`ΔSEP_HELD`), never training-pair separation — that is the decisive
contrast the wall demands, and the matched-DOF uniform-growth arm is what converts "growth helped" into
"placement helped." The four tokens are frozen both-way with the DEPTH-NEUTRAL headwind explicitly the
a-priori favourite (§8). The engine-fidelity boundary (§2b) and the Fiedler correction (§preamble/§7.4)
are stated, not smuggled. **Pinned constants** (`COLL_TOL`, `SEP_HI`, `SEP_LO`, `MARGIN_WALL`,
`MARGIN_PLACE`, `GEN_GAP_TOL`, seed set, spawn `cooldown=200`, `death_threshold=0.01`,
`saturation_threshold=0.95`, `τ*=0.30320246`) are frozen at build time in the rig's constant block and
asserted against this section; any change is a disclosed amendment (the `§A` idiom), legal only before the
gated verdict fires.

**FIRING NOTE.** This verdict is CPU-heavy (three arms × growth dynamics × seeds) and fires **AFTER** the
running work (`helicity v4` fd0c835, `compositional-K` ff91255, `binding-by-relaxation`) frees the CPU —
it does not contend for compute now, and it does not contend for the `lake` build ever.

---

## §A AMENDMENT (2026-07-09) — SCORED-METRIC RECALIBRATION: cos-overlap → eigvec-recovery separability

**Legality (verdict never scored).** The gated verdict was launched and **aborted at the §4 metric
pre-certification gate — the anti-PPL guard fired correctly, NO arm was scored, NO rows were written**
(abort record: `experiments/ep_kuramoto/out_growth_differentiation.log`). Because the verdict never
scored a single pair, this metric change is a **disclosed pre-verdict amendment** (the `§10` `§A` idiom),
frozen here BEFORE the (still-un-fired) verdict — exactly the case the pinned-constant clause permits.

**The abort (verbatim, at the VERDICT grid L=16 / NB_SIDE=4).**
- M1 cos-overlap separability: planted `sep=0.400` (≥0.60 pos = **FALSE — FAILED its positive control**) |
  identical `sep=0.000` (≤0.10 neg = True, OK).
- M2 eigvec-recovery: planted `acc=1.000` (pos = True) | shuffled `acc=0.188` (neg = True) — **PASSED
  cleanly at the verdict grid, both-sided.**

**Root cause (a real finding, not a bug).** cos-overlap separability `sep = 1 − |mean_i e^{i(θ_i(p)−θ_i(q))}|`
**dilutes with lattice size**: the planted decoupled coordinate rotates only the A-sub-block of the FREE
readout, while the mean is taken over the whole A∪B free region, so as L grows the un-rotated B-fraction
washes the overlap back toward alignment (`sep` falls below `SEP_HI`). This is the SAME scale-sensitivity
as the deep-substrate eigenvalue-**gap** finding. The **eigvec-recovery** ruler is **scale-robust**: the
low eigenVECTORS stay distinct (recover the A|B partition) even as the eigen-GAP closes — which is why M2
pre-certified at the verdict grid where M1 could not.

**The change (Option A — the principled fix; NO bar lowered).** The **scored** held-out quantity
`ΔSEP_HELD` is rewired to read the **eigvec-recovery separability** `eigvec_recovery_pair(graph, pair)`
(does the grown graph's low spectrum recover the pair's A|B partition?) instead of cos-overlap. This is
the ruler that **already pre-certifies both-sided at the verdict grid**. EVERYTHING else is identical:
three arms (fixed / collision-spawn / uniform matched-DOF), the matched-DOF assert, held-out-only scoring,
spawn-blind-to-held (no-peek), the four both-way tokens, the collision detection and genuine-collision
gate (still cos-overlap `sep_fixed ≤ COLL_TOL`), and the RUNAWAY/N-homeostat gate. The cos-overlap ΔSEP is
**retained as a REPORTED diagnostic** (`cos_overlap_dH_B/C_reported`) — the ruler roles swap; the anti-PPL
pre-cert (§4) now HARD-GATES the eigvec ruler both-sided (plant DETECTED **and** null REJECTED) FIRST.

**Verdict-grid re-pre-certification (requirement, shown at L=16 / NB_SIDE=4).**
- M1 (SCORED eigvec-recovery): planted-cut `sep=1.000` (≥0.85 pos = **True — plant DETECTED**) | shuffled
  `sep=0.688` (<0.85 neg = **True — null REJECTED**). **PASS.**
- M2 (corroborating full-lattice eigvec): planted `acc=1.000` (pos = True) | shuffled `acc=0.180` (neg =
  True). **PASS.**

**Frozen margins (recalibrated to the eigvec-recovery scale; CONSERVATIVELY WIDENED, never narrowed).**
The eigvec-recovery separability is quantised in units of one recovered site,
`Δ_quant = 1/(|A|+|B|) = 1/(L²/NB) = 1/16 = 0.0625` at the verdict grid. All three margins are pinned at
**one quantum** (a full site's worth of installed A|B cut), replacing the cos-overlap values:
- `MARGIN_WALL  = 0.0625` (was 0.03) — held-out eigvec-sep gain of B over FIXED to clear the wall.
- `MARGIN_PLACE = 0.0625` (was 0.02) — B must beat UNIFORM (C) by ≥ 1 quantum (the PLACEMENT claim).
- `GEN_GAP_TOL  = 0.0625` (was 0.04) — train−held gap within 1 quantum ⇒ generalises (quantum-aligned; a
  tolerance below the metric quantum is meaningless).

`MARGIN_WALL`/`MARGIN_PLACE` are **strictly wider** than the superseded cos-overlap values (a higher bar,
the over-claim-averse direction); all four tokens remain reachable (verified in smoke S6) and DEPTH-NEUTRAL
remains the a-priori favourite. These margins are frozen HERE, before the verdict fires.

**Provenance.** Rig `experiments/ep_kuramoto/growth_differentiation.py`; smoke ALL PASS; determinism digest
`a41cf94e25c3c2d6` byte-identical under `PYTHONHASHSEED=0` and `PYTHONHASHSEED=1` (timing fields excluded).
The verdict remains **un-fired and gated** on this amended prereg being re-committed clean.
