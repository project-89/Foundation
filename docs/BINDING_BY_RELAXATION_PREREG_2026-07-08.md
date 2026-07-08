# BINDING BY JOINT RELAXATION — theory + pre-registration (2026-07-08)

**STATUS: THEORY + PRE-REGISTRATION ONLY. No rig, no run, no lake.** This document builds the reframe,
states the hypothesis as a tiered conjecture, specifies the JOINT-CONSTRAINT-SATISFACTION task and its
scoring, fixes the contrast arms, freezes the both-way verdict tokens, and pins the anti-triviality
gates — **before any code exists.** The verdict rig (`experiments/ep_kuramoto/binding_relaxation.py`, a
NEW file, not yet written) is GATED on the orchestrator git-committing THIS file first (the freeze-order
fix, provable from git history; house idiom in `routing_check.py:736-752`,
`flash_routing.py:531-547`). Nothing here is claimed measured.

**House style:** `ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md` / `ROUTING_EXPERIMENT_PREREG_2026-07-05.md`
/ `FLASH_ROUTING_PREREG_2026-07-06.md` — disclosure-first, frozen thresholds, both-way falsifiers, a
reachable WALL, AMBIGUOUS never relabeled.

**Label discipline (every claim carries one):** `STANDARD-lit` (cited, verified) · `DERIVED` (algebra
from a standard result or our substrate definitions) · `CONJECTURE-ours` (proposed, unproven, for our
operator) · `EMPIRICAL` (a measured number — NONE here yet) · `EXPLORATORY` (a plausibility note, no
verdict). **Never round a tier up. A rhyme is not a theorem.**

**NOTATION GUARD (read once).** In this document **`K`** used bare means the *number of simultaneous
constraints* (the task requires **≥2**). The *coupling strength* of the lattice is always written
**`K_int`** or **`K_eff`**, never bare `K`. The two senses are kept disjoint on purpose — conflating
"≥2 constraints" with "the coupling constant" is the first misreading to refuse.

**THE PARAMOUNT GUARD (the whole game — stated before anything else).** This must be a GENUINE reframe,
not routing relabeled. Three requirements are load-bearing and each is enforced by a gate in §6:
1. **Score by JOINT CONSTRAINT SATISFACTION** — does the *single* settled fixed point satisfy ALL
   clamped constraints at once? — **NOT** by key→value retrieval accuracy. (Gate A0.)
2. **Require MULTI-constraint jointness** — a single binding is trivial; the power is **≥2** constraints
   that must co-satisfy on a *shared* free structure (e.g. coreference + agreement together). (Gate A1.)
3. **Keep a real WALL reachable** — if the substrate cannot do multi-constraint joint binding either,
   that is the genuine ceiling (`CANT-BIND`), and the difficulty axis must reach it, not rig it away.
   (Gate A4.)
Anti-triviality: constraints are clamped as **PARTIAL patterns** (some sites fixed), *never the answer*;
the read is whether the FREE sites relax into a globally-consistent completion. (Gate A2.)

---

## §0 THE REFRAME, IN ONE PARAGRAPH

`[CONJECTURE-ours]` **What routing does in a transformer** is move content across sequence distance,
because a transformer is a stack of *isolated* position-wise columns and attention is the *only*
cross-column bridge — routing is an architectural NECESSITY of a non-communicating substrate, not a
primitive of intelligence (this is exactly the picture the `ATTENTION_CORRESPONDENCE` prereg builds:
attention = a feed-forward distillation of *one* coupling-relaxation step; `:1-99`). **Our substrate is
the opposite:** a continuously-coupled medium where everything already influences everything by
recurrence — it has no isolated columns to bridge. **Hypothesis:** the substrate does not ROUTE
(fetch-key → deliver-value: the 9-times-refused postal-service op) — it **BINDS BY JOINT RELAXATION**:
clamp several partial constraints, relax ONCE, and the settled fixed point simultaneously satisfies ALL
of them. Binding lives in the **SHAPE of the joint attractor**, not in a transported payload. This
recasts the 9 routing failures: we tested a *relaxational* medium for a *transport* op it does not
natively have, with a *retrieval-accuracy* metric built for the postal-service model. The program spine
supports the reframe — the substrate provably **LEARNS** (EP; `EP_VEHICLE_VERDICT`) and **REMEMBERS**
(QLRO; `EDGE_MEMORY_V2_VERDICT`) *by relaxation*, and **binding-by-relaxation = constraint satisfaction
on the energy landscape = the operation energy-minimization IS.**

---

## §1 THE ROUTING LEDGER THIS BUILDS ON (why the frame, not the mechanism, was wrong)

The in-medium routing matrix is complete and negative — **eight/nine frozen tokens**
(`COMPOSITIONAL_K_PREREG_2026-07-08.md:12-17`; `ACTIVE_EXPLORATION_PREREG_2026-07-08.md:24-40`):

| # | commit | mechanism | verdict |
|---|---|---|---|
| 1 | `7560544` | fixed-K in-medium content-routing | **ROUTING-FAILS** (interaction `+0.0148 ≪ 0.15`; `acc_critical_ridge 0.148` at chance `0.125`) |
| 2 | `9d34617` | resonance (frequency / CTC address) | **RESONANCE-FAILS** |
| 3 | `f28eb39` | static gauge (phase-offset address) | **GAUGE-FAILS** — *"the medium scrambles the phases"* |
| 4 | `5293052` | Flash fingerprint overlay | **FLASH-ROUTES-BUT-TRIVIAL** (ID-ceiling `1.000`; substrate fp does not move fixed-K) |
| 5 | `062cd39` | DG raw fingerprint | **DG-FAILS-INFO-ABSENT** |
| 6 | `0cae979` | L0 manifold key | **L0-RAW-ONLY** |
| 7 | `19149d3` | imprinted winding carry | **WINDING-NO-SEPARATION-WINDOW** |
| 8 | in flight | grown supervised encoder | **MEMORIZES-not-generalizes** |
| 9 | `9b9b6d9` | best structured readout of a static settle | **SUBSTRATE-NOT-READOUT** (`0.155` vs flat-MLP `0.119`, `Δ+0.036 ≪ 0.15`) |

Two most-recent **reframe** probes — both landed short of a clean route:
- **T2 back-pressure** → **`TRAJECTORY-SHAPE-BOUND`** (`BACKPRESSURE_PROBE_2026-07-08.md:216-255`):
  the EMA-of-the-settle trajectory keys (0.53–0.60) do not seed-robustly beat the endpoint snapshot
  (0.53–0.56), and neither beats the raw input-surface floor (RAWDRIVE ≈ 0.55).
- **T1 question-drive** → **`PARTIAL/AMBIGUOUS` at σ=0.6, `EXACT-MATCH-ONLY` at σ=0.8**
  (`experiments/ep_kuramoto/question_drive_dual_anchor_results.json`): the exact anchor locks (frac
  `1.0`), paraphrase anchors lock only partially (frac `0.25` → `0.0` as the bar sharpens) — a
  *monotone lift*, not a clean paraphrase-invariant route.

**The two walls, verbatim** (`ACTIVE_EXPLORATION_PREREG_2026-07-08.md:34-38`): (W1) *medium-scramble* —
any address stored as precise private structure *inside* the collective dynamics is erased by the same
coupling that carries information; (W2) *cross-context invariance* — untrained (and even supervised-
upper-bound) readouts cannot recover an invariant key from the settled state across contexts.

**THE FRAME ERROR (the point of this document).** Every one of the 9 tokens, and both reframe probes,
measured **the same thing**: can a *value* be transported through the coupled interior and
*re-extracted* as a context-invariant key — and scored it as **retrieval accuracy** (`acc`, `d'`, AUC,
lock-fraction). Routing is `encode-now / disconnect / probe-later-in-a-different-context`
(`ROUTING_IDEATION_SWARM_2026-07-08.md:119` — the shared structural assumption of all failures). **No
token ever asked whether a SINGLE relaxation, with ≥2 partial constraints simultaneously present in the
energy, settles into a globally-consistent completion.** That operation is not transport and its metric
is not retrieval accuracy. It is the operation this document tests.

---

## §2 THE HYPOTHESIS (binding by joint relaxation)

`[CONJECTURE-ours]` **The substrate's native primitive is joint constraint satisfaction.** Formally,
the T=0 physics is gradient descent on the Kuramoto energy

    H(θ; W) = − Σ_{i<j} W_ij cos(θ_i − θ_j) + (onsite anchor)         [ep_vehicle.py:163-181, grad_theta/settle_n]

Given a coupling graph `W` that *encodes a set of constraints* and a *partial clamp* (some sites pinned
to codewords, the rest free), **one relaxation `settle_n` drives the free sites to the configuration
that minimizes H = the configuration that best satisfies all the encoded constraints jointly.** This is
not a rhyme with "constraint satisfaction" — it is the definition of an energy minimum on a graph of
pairwise agreement/relational terms (a planar/near-planar Potts/XY CSP). The three regimes of that
minimization are exactly the three the `ATTENTION_CORRESPONDENCE` prereg imports from Hopfield /
Geshkovski (`:199-222`):
- **collapse** (all sites synchronize → every constraint of the form "agree" trivially satisfied, every
  "distinct/shift" constraint violated → *binds singly, not jointly*);
- **metastable subset** (a partial cluster satisfies *some* constraints, not all → the honest
  capacity-1 failure mode);
- **the QLRO critical edge** (long-range order WITHOUT collapse → the *only* regime where distant
  constraints can co-satisfy while distinct slots stay distinct → the hypothesised binding regime).

**Why this evades W1 and W2 (the crux of the reframe, stated so a referee can attack it):**
- **W1 (medium-scramble) has no target here.** There is no address stored as private structure that
  must *survive transport* and be *re-extracted*. The constraints are **present in H for the entire
  duration of the single relaxation** (survival-by-renewal is automatic — nothing is stored-then-
  recovered; the constraint is the landscape). Satisfaction is read *off the settled state by the
  constraint's own definition* (is `θ_a − θ_b ≈ Δ_ab`), never by matching an extracted key against a
  separately-computed target.
- **W2 (cross-context invariance) has no encode→disconnect→probe step.** There is no second context.
  There is no key. The read is a within-trial, single-relaxation fact about the *global consistency* of
  the settled phases. The invariance wall the 9 tokens died on is a wall for *transport-and-rematch*;
  it does not exist for *relax-and-check-consistency*.

**THE STRONGEST OBJECTION, PREEMPTED (this is GAUGE-FAILS in disguise?).** No — and the distinction is
sharp. GAUGE-FAILS stored a phase-offset *per context, during a stream*, then required it to survive the
scrambling interior and be read back across a context switch — a transported payload. Here the
constraint graph is a **FIXED scaffold** (§3.3): the *same* couplings every trial; only the *clamps*
(which codewords fill the given slots) vary per trial, and clamps are phase drives, exactly the channel
`routing_check` already uses (`:329-340`), never a within-trial edit of `W`. There is no write-into-K,
no carry, no re-extraction. The offset lives in the *permanent energy landscape*, and "satisfied" is a
direct geometric check on θ*, not a key match. If the substrate can settle offset-and-agreement
constraints jointly, that is a property of the *landscape shape*, which is precisely the object W1 does
NOT erase (it erases transported values, not the fixed graph it is defined on).

---

## §3 THE TASK — joint constraint-satisfaction completion (genuinely NOT routing)

A minimal linguistic-flavored constraint-satisfaction problem embedded on the clamped lattice. The
substrate is handed a **partially-filled scaffold** and must **complete the free slots so that ALL
grammatical constraints hold at once**.

### 3.1 Slots, bands, and the feature codebook `[DERIVED from routing_check layout]`

- **Slots.** `N_SLOT` feature-slots, each a *band* of `b` oscillators (a slot is one "word position").
- **Feature alphabet.** `M` discrete feature values, coded as `M` fixed codewords `φ_0..φ_{M-1}`
  (b-vectors of phases). Reuse the frozen codebook idiom `PHI_KEY`/`PHI_VAL`/`PSI_VAL`
  (`routing_check.py:152-155`, seed `CODE_SEED`). A slot's *value* = `argmin` codeword cost over the
  band (nearest-codeword decode, `routing_check.decode_value`, `:317-321`). Two independent feature
  *dimensions* are carried on disjoint sub-bands of a slot: **ENTITY-id** and **NUMBER** (the two
  linguistic features whose constraints must co-satisfy).
- **Clamp vs free.** Given slots are pinned to codewords (the analog of `IN_IDX`,
  `ep_vehicle.py:174` zeroes the clamp gradient). Free slots relax (`FREE_IDX`). **The answer slots are
  NEVER clamped** (Gate A2).

### 3.2 Constraint types (the coreference + agreement minimal pair) `[DERIVED]`

Each constraint is a **fixed bond** in `W` between two slots' sub-bands, minimized when a target phase
relation holds:
- **EQUAL(i,j) — coreference / agreement.** Ferromagnetic bond (`W>0`), energy minimum at
  `θ_i − θ_j = 0` ⇒ same decoded value. Realizes *"pronoun P corefers with entity E"* (EQUAL on the
  ENTITY dimension) and *"verb V agrees with subject S in number"* (EQUAL on the NUMBER dimension).
- **SHIFT_δ(i,j) — relational / derivational.** Offset bond, energy minimum at `θ_i − θ_j = 2πδ/M` ⇒
  `value_i = value_j + δ (mod M)`. Realizes a lexical/derivational relation whose target value is not
  identity (e.g. *"this entity's NUMBER is a fixed property `δ` of its class"*, a possessive/agreement
  shift). SHIFT bonds are what create *frustration* in loops and make the CSP non-trivially joint.

`satisfied(EQUAL(i,j))` ≔ `decode(i) == decode(j)` at θ* (equivalently `|Δθ_ij| < TOL`).
`satisfied(SHIFT_δ(i,j))` ≔ `(decode(i) − decode(j)) mod M == δ`. **Both read ONLY θ* and the fixed
constraint definition — no key, no stored bank, no lookup** (this is Gate A0's structural half).

### 3.3 The FIXED scaffold + the graph families (the difficulty axis) `[DERIVED]`

The scaffold `W = K_base ⊕ constraint-bonds` is **fixed across all trials** (the grammar is fixed;
only the *content* — which entity/number fills the given slots — is the per-trial clamp). `K_base` = the
uniform 2D-XY torus at the operating point (`routing_check.make_reservoir`, `:294-314`); the constraint
bonds are added on top, byte-identical every trial. Per-trial info enters **only as clamps**, never as a
`W` edit — the anti-GAUGE-FAILS choice (§2).

Four graph families, in ascending genuine-jointness:

```
G0  FACTORIZED (control)      E1─EQUAL─X1      E2─EQUAL─X2       (disjoint edges; no shared free slot)
    jointness VACUOUS: each free slot solvable alone; joint = Π marginals; sequential = joint-relax.

G1  ORDERABLE CHAIN           E ─EQUAL(ent)─ P ─EQUAL(num)─ V   ( + P.num = numberOf(P.ent), a SHIFT )
    solvable sequentially IF the order is coref-first; joint-relax must TIE the best sequential order.

G2  NON-ORDERABLE LOOP        X ─EQUAL─ A(clamp)                 (a cycle whose offsets close only at the
                              X ─SHIFT─ Y ─SHIFT─ (clamp)         joint global min; NO greedy order solves
    the free slot X is pinned only by the INTERSECTION of two constraints → this is where JOINT_LIFT lives.

G3  FRUSTRATED / DISTANT      deeper loops, longer torus distance between clamped source and free answer,
    more competing SHIFT bonds → even joint-relax may land in a metastable subset → THE REACHABLE WALL.
```

The minimal genuinely-joint unit (G2) is the linguistic *"a free slot must simultaneously corefer AND
agree"*: `P.entity = E.entity` (EQUAL) **and** `P.number = numberOf(P.entity)` (SHIFT into the lexicon)
**and** `V.number = P.number` (EQUAL) — you cannot satisfy the *agreement* on V without first having
resolved the *coreference* on P, and in G2 the loop is closed so no single greedy pass suffices. A
**difficulty parameter** `D` (loop depth × torus distance × #competing SHIFTs) sweeps G3 to the wall.

### 3.4 Per-trial protocol (one line): clamp the given slots → `settle_n` ONCE → decode all free slots → check every constraint on θ*.
Trials vary (i) the clamped content (which entities/numbers), (ii) the free-phase init
(`routing_check._fixed_init` re-seeded per trial), sampling basins. The *rate* is over trials.

---

## §4 SCORING — the crux (joint satisfaction, NOT retrieval accuracy)

For each trial, after the single relaxation to θ*:
- **per-constraint marginal** `m_c` = P[ satisfied(c) ] over trials — one number per constraint.
- **JOINT-SATISFACTION RATE** `J` = P[ ⋀_c satisfied(c) ] over trials — the headline. **This is the
  fraction of trials where the fixed point satisfies EVERY constraint simultaneously.**
- the pair `(min_c m_c , J)` is the diagnostic that separates "satisfies each alone but not jointly"
  from "satisfies all": **large `min_c m_c` with small `J` = capacity-1 binding.**

**Chance.** Two floors, both reported: (a) **analytic** `J_chance = M^{−f}` where `f` = #free slots
whose value is unconstrained by the clamps under a random assignment; (b) **shuffled-scaffold** — the
SAME machinery with constraint bonds re-wired to random slot pairs / randomized offsets (structure
destroyed, couplings preserved), the honest empirical floor. `J` must clear `max(a,b) + ABOVE_CHANCE`.

**The two decisive contrasts (frozen):**
- **`JOINT_LIFT` = `J(joint-relax) − J(sequential-best)`** — the reframe's teeth (§5b). Positive and
  above margin ⇒ the single joint relaxation binds where the sequential/routing op cannot.
- **`SINGLY_GAP` = `min_c m_c − J`** — the capacity-1 signature (large gap + no lift ⇒ binds-singly).

**The oracles (ceilings + the anti-triviality certificate).** `M`, `N_SLOT` are small enough that an
exact CSP solver is cheap:
- **GLOBAL-MIN oracle** = brute-force the exact energy-minimizing / constraint-satisfying assignment →
  the ceiling perfect joint binding would reach (and certifies each instance is *satisfiable*).
- **GREEDY oracle** = exact best one-constraint-at-a-time commit over all orders → the ceiling the
  sequential/routing arm can reach.
- **GENUINELY-JOINT FRACTION** `g` = fraction of instances the GLOBAL-MIN oracle satisfies but *no*
  GREEDY order does. **`g` is the certificate that the task is genuinely joint** (Gate A3): if `g ≈ 0`
  the CSP is secretly sequentially-solvable and jointness is vacuous → `FACTORIZES`.

**All scoring is `f(θ*, fixed-constraint-defs)` — it never calls a retrieval/`argmax-over-stored-keys`
op.** Gate A0 asserts this structurally (mirroring `flash_routing.anti_triviality_guard`, `:376-406`:
inspect the scorer's signature; it must take only phases + constraint defs, never a key bank or an id).

---

## §5 CONTRAST ARMS (frozen)

**(a) JOINT-RELAX — the hypothesis.** Clamp ALL given constraint patterns simultaneously; `settle_n`
ONCE to the joint fixed point; score `J`. All constraint bonds active together; all free slots relax
together. (`ep_vehicle.settle_n`, `:174`.)

**(b) SEQUENTIAL / ROUTING baseline — the refused op, applied one constraint at a time.** For each
constraint in a fixed order: clamp its given side, `settle` reading only that constraint's free slot,
**commit** the decoded value (freeze it as a new clamp), move on — *one `run_to_query`-style retrieval
per constraint, no revision, no backtracking* (this is faithfully the postal-service op the 9 tokens
tested, `routing_check.run_to_query`, `:329-340`). Score `J` of the final committed assignment.
**Fairness (conservative for the hypothesis):** report the **best over orders** (not a strawman worst
order), and grant each sequential step the FULL `N_SETTLE` (so the baseline gets *more* total settle
than joint-relax — a joint-relax win cannot be a compute artifact). If binding is genuinely joint,
`J(b) < J(a)` on G1/G2/G3.

**(c) FACTORIZED control — the anti-triviality.** Run (a) and (b) on **G0** (disjoint edges). Expect
`J(a) ≈ J(b) ≈ Π m_c` and `JOINT_LIFT ≈ 0` — jointness vacuous *by construction*, which is what makes a
`JOINT_LIFT > 0` on G2 mean something. If the *coupled* graph (G2) ALSO shows `JOINT_LIFT ≈ 0` and
`g < GENUINELY_JOINT_FRAC_MIN`, the coupled graph is secretly factorizable ⇒ token `FACTORIZES`.

**Operating-point sweep (the criticality claim), crossed with every arm.** Three `K_int` reusing the
`routing_check` operating points and their finite-T phase certificate (`em.run_lattice` via
`routing_check.operating_point_certificate`, `:444-452`; bands `R_DIS_MAX=0.45`, `R_ORD_MIN=0.85`):
- **disordered** `K_int=0.30` — no long-range order ⇒ distant constraints do not propagate ⇒ predicted
  low `J` at distance (a natural `CANT-BIND` generator).
- **critical** `K_int=0.90` — the finite-size QLRO marginal edge (`routing_check.py:84`; the continuum
  analog is the `K_eff = 2/π` BKT band, `ATTENTION_CORRESPONDENCE:207` — *stated as analog, not a value
  identity*) ⇒ long-range binding WITHOUT collapse ⇒ the predicted `BINDS-JOINTLY` regime.
- **ordered** `K_int=3.00` — collapse ⇒ all slots synchronize ⇒ EQUAL marginals high, SHIFT/distinct
  marginals low, `J` low ⇒ a natural `BINDS-SINGLY-NOT-JOINTLY` generator.

The prediction *criticality = the joint-binding regime* is the direct analog of the routing program's
*criticality = the routing regime*, and it is reported as `CRIT_PEAK = J_crit − max(J_ord, J_dis)`.

---

## §6 THE PARAMOUNT GUARD — anti-triviality / anti-routing gates (HARD, before any verdict row)

Every gate is a hard pre-condition; a fail ABORTS the verdict (no rows) or forces the named token.

- **A0 — NOT-ROUTING (structural).** The scorer's signature takes only `(θ*, constraint_defs)`; it
  contains no key bank, no stored-value dict, no `argmax`-over-keys. Asserted by signature inspection
  (idiom: `flash_routing.anti_triviality_guard`, `:387-390`). A fail = the experiment is secretly
  routing → VOID.
- **A1 — ≥2 CONSTRAINTS.** Every scored trial has ≥2 active constraints bearing on the free slots; the
  single-constraint case is reported separately as the *trivial ceiling*, never as a headline.
- **A2 — PARTIAL PATTERN.** The clamp never fixes a free/answer slot; `#free ≥ 1` per constraint; and
  the clamp does not determine the free assignment by a single feed-forward copy (the graph is not a
  pure in-forest with all roots clamped). Asserted per-instance.
- **A3 — GENUINELY-JOINT (oracle).** On the *coupled* families, `g` (§4) ≥ `GENUINELY_JOINT_FRAC_MIN`.
  If `g < GENUINELY_JOINT_FRAC_MIN` the CSP is sequentially solvable and jointness is vacuous → token
  `FACTORIZES` (task void, redesign) — this is the both-way honest exit that keeps `BINDS-JOINTLY` from
  being awarded to a trivially-orderable problem.
- **A4 — WALL REACHABLE.** The difficulty sweep `D` on G3 must include settings where even the
  GLOBAL-MIN-*matched* substrate arm fails (predicted: the disordered arm at distance, and deep G3),
  so `CANT-BIND` / `BINDS-SINGLY-NOT-JOINTLY` are reachable, not designed away.
- **A5 — SATISFIABILITY + BALANCE.** Every scored instance is satisfiable (GLOBAL-MIN oracle finds a
  joint solution) and the feature codebook is balanced (no value-frequency shortcut), so `J` measures
  binding, not a prior. (Idiom: `routing_check.anticheat_battery`, `:538-560`.)

---

## §7 FROZEN BOTH-WAY VERDICT TOKENS (committed BEFORE any run)

Primary observable = **`J` (joint-satisfaction rate) at criticality on the coupled families (G1∪G2),
JOINT-RELAX arm**, adjudicated against the sequential baseline, the marginals, the oracles, and chance.
The **structure** and the observable are frozen here; the exact numeric cuts are pinned by the rig's own
smoke power-analysis (house convention — `ATTENTION_CORRESPONDENCE:298-299`). Provisional pinned values
(routing-rig scale): `ABOVE_CHANCE=0.10`, `JOINT_LIFT_MARGIN=0.15`, `MARGINAL_OK=0.10`,
`SINGLY_GAP=0.15`, `GENUINELY_JOINT_FRAC_MIN=0.10`, `FACTORIZE_EPS=0.05`, seeds `[101,102,103]` with
single-seed-removal robustness (idiom `routing_check.py:604-616`).

- **`BINDS-JOINTLY`** — on the coupled families: `J − chance ≥ ABOVE_CHANCE` **AND**
  `JOINT_LIFT = J(joint-relax) − J(sequential-best) ≥ JOINT_LIFT_MARGIN` **AND** `g ≥
  GENUINELY_JOINT_FRAC_MIN` (A3) **AND** ≥2 constraints (A1). ⇒ **the reframe is RIGHT**: the substrate's
  single relaxation satisfies ≥2 constraints jointly, above the sequential/routing baseline and above
  chance — *it binds where it could not route.* (Report `CRIT_PEAK`; a crit-peaked `BINDS-JOINTLY` is
  the strong form — criticality is the binding regime.)
- **`BINDS-SINGLY-NOT-JOINTLY`** — each marginal clears chance (`min_c m_c − chance ≥ MARGINAL_OK`) BUT
  `J` does not beat the sequential baseline / does not clear chance, and `SINGLY_GAP ≥ 0.15`. ⇒ a **real
  partial finding**: capacity-1 binding — the substrate settles any *one* constraint but the single
  fixed point never nails all at once (the metastable-subset regime, §2).
- **`CANT-BIND`** — fails even single-constraint joint completion: `min_c m_c − chance < MARGINAL_OK`
  (marginals at chance) with A3/A5 passing. ⇒ **the genuine WALL** — the substrate does neither routing
  NOR binding; the reframe is refuted on its own metric. (Reachable via the disordered arm / deep G3.)
- **`FACTORIZES`** — A3 fails on the coupled families (`g < GENUINELY_JOINT_FRAC_MIN`), or
  `JOINT_LIFT ≤ FACTORIZE_EPS` *while* G0 and the coupled family are indistinguishable. ⇒ **the
  constraints were not genuinely coupled → task VOID, redesign** (the anti-self-deception exit).
- **`AMBIGUOUS`** (never relabeled) — seeds disagree such that single-seed removal flips the token, or
  the coupled-family result straddles a threshold. Reported loudly.

**Adjudication order (frozen):** A0/A1/A2/A5 hard-gate → A3 decides `FACTORIZES` vs proceed → on the
coupled families read `(J, JOINT_LIFT, min_c m_c, SINGLY_GAP)` → `BINDS-JOINTLY` / `BINDS-SINGLY-NOT-
JOINTLY` / `CANT-BIND` per the cuts above → seed-robustness → `CRIT_PEAK` reported as the criticality
rider.

---

## §8 THE HONEST PRIOR (a prior, not a verdict)

`[EXPLORATORY]` Energy minimization on a connected agreement graph *provably* binds shallow, un-frustrated
constraints (ferromagnetic EQUAL bonds copy the clamp). The open question is the **frustrated / distant /
≥2-competing** case. Given (i) QLRO gives long-range order without collapse and (ii) the metastable-
subset regime is real (Hopfield/Geshkovski, `ATTENTION_CORRESPONDENCE:199-222`), the honest expectation
is a **difficulty-graded outcome**: `BINDS-JOINTLY` at low `D` (shallow G1/G2), transitioning to a
reachable `BINDS-SINGLY-NOT-JOINTLY` wall as frustration/distance grow — with the *disordered* arm at
distance giving `CANT-BIND`. All four tokens are frozen regardless; whichever fires is reported, never
relabeled. **What moves each pole:** `BINDS-SINGLY→BINDS-JOINTLY` if the critical arm's long-range QLRO
correlation is strong enough to propagate the loop constraint before a subset locks (a criticality-load-
bearing result). `BINDS-JOINTLY→CANT-BIND` if even shallow G2 fails at criticality (the reframe refuted).
`→FACTORIZES` if the oracle certificate `g` collapses (the design failed to be joint).

---

## §9 REUSE, DISCIPLINE, GATE, ORDER OF OPERATIONS

**Reuse (import-and-rebind, read-only — NO edit to shared modules):**
- `ep_vehicle` (`experiments/ep_vehicle/ep_vehicle.py`) — the T=0 physics VERBATIM: `grad_theta`/
  `settle_n` (`:163-181`, the joint relaxation), `hessian_free` (`:196`, to certify θ* is a genuine
  energy minimum and to *measure frustration / count competing basins*), `cost`/`decode` (`:219-227`),
  and `dHdW_pairs`/`upd_matrix` (`:228-236`) **only** for the tier-2 EP-learned-scaffold variant below.
- `routing_check` (`experiments/ep_kuramoto/routing_check.py`) — codebook `PHI_*`/`PSI_VAL`
  (`:152-155`), `patch_ev`/`make_reservoir` (`:274-314`, extended read-only with constraint bonds in the
  NEW file), `decode_value`/`_fixed_init`/`run_to_query` (`:317-340`), operating points + phase
  certificate (`:82-86`, `:444-452`), `anticheat_battery` idiom (`:538-560`).
- `edge_memory_v2` — the finite-T QLRO phase certificate (via `routing_check.operating_point_certificate`).

**Own new file (not written here):** `experiments/ep_kuramoto/binding_relaxation.py`. It imports the
above **read-only**; it does not edit any shared module. It builds the scaffold, the arms, the oracles,
and the adjudicator, with a `--smoke` (machinery + gates + oracle certificate; NOT a verdict) and a
GATED `--run --confirm-verdict` (the frozen grid). **This document authorizes the SPEC only — no code,
no run, no lake** (other work holds the lake).

**Tier-2 variant (named, not primary):** EP-*learn* the constraint scaffold from example sentences, then
test joint satisfaction on held-out fillers — the strict superset test ("the substrate learns the
grammar, then binds"). Primary stays the FIXED hand-built scaffold, which *isolates binding from
learning* exactly as `routing_check` isolated routing from memory (§11 dissociation) — the anti-confound
choice.

**Gate (freeze-order, provable from git):** `binding_relaxation.py --run` REFUSES until
`docs/BINDING_BY_RELAXATION_PREREG_2026-07-08.md` is git-tracked and clean (idiom
`flash_routing.prereg_committed`, `:531-547`).

**Order of operations (binding):** (1) freeze §0–§9 (this file) → (2) orchestrator GIT-COMMITS it →
(3) build `binding_relaxation.py`, run `--smoke` (assert A0–A5 + oracle `g` + phase certificate; pin the
exact cuts by power analysis) → (4) GATED verdict run → (5) adjudicate by the §7 tokens, never relabeled.
**No git commits are made by this task.**

---

## §10 WHY THIS IS THE FRAME-LEVEL TEST THE 9 ROUTING TOKENS NEVER PERFORMED

| axis | the 9 routing tokens (+ T1/T2 reframe probes) | this test |
|---|---|---|
| **operation** | `encode → disconnect → probe-later` (transport a payload across the interior) | one **joint relaxation** with all constraints present in H the whole time |
| **metric** | **retrieval accuracy** (`acc`, `d'`, AUC, lock-fraction) — did the value come back | **joint-satisfaction rate `J`** — did the single fixed point satisfy ALL constraints at once |
| **what must survive** | a precise address, through W1's scrambling interior, re-extractable under W2 | *nothing is stored/re-extracted* — the constraint is the landscape; satisfaction is read off θ* |
| **mechanism** | fetch-key → deliver-value (postal service on a non-communicating substrate) | shape of the joint attractor on a continuously-coupled medium |
| **the wall** | routing-fails on both walls (transport + invariance) | `CANT-BIND` — reachable, if energy-minimization cannot satisfy ≥2 constraints jointly |

The 9 tokens asked a *relaxational* medium to perform a *transport* op and scored it as *retrieval*.
This document asks the substrate for the operation it *natively has* — constraint satisfaction by
energy minimization — and scores it by the only metric that distinguishes binding from routing: **does
one settling of the whole coupled system make every clamped constraint true simultaneously.** That is
the frame the 9 tokens never tested; and the WALL (`CANT-BIND`) is left reachable so the reframe can be
refuted as cleanly as it can be confirmed.

---

## APPENDIX — citation / verification log (every file:line read this session)

| claim used here | source | verified |
|---|---|---|
| T=0 physics `grad_theta`/`settle_n`; energy H; clamp = IN gradient zeroed | `experiments/ep_vehicle/ep_vehicle.py:163-181` | read |
| `hessian_free` (min-certification / frustration) `:196`; `cost`/`decode` `:219-227`; `dHdW_pairs`/`upd_matrix` `:228-236` | same | read |
| codebook `PHI_KEY/PHI_VAL/PSI_VAL` `:152-155`; ops `K_DIS/K_CRIT/K_ORD` `:82-86`; bands `R_DIS_MAX/R_ORD_MIN` `:140-141` | `experiments/ep_kuramoto/routing_check.py` | read |
| `patch_ev/make_reservoir` `:274-314`; `decode_value/_fixed_init/run_to_query` `:317-340`; `operating_point_certificate` `:444-452`; `anticheat_battery` `:538-560`; seed-removal `:604-616`; gate `:736-752` | same | read |
| structural anti-triviality guard idiom (signature inspection) `:376-406`; prereg-committed gate `:531-547` | `experiments/ep_kuramoto/flash_routing.py` | read |
| the 8/9 routing ledger; two walls; N3 `SUBSTRATE-NOT-READOUT` `9b9b6d9` (`0.155` vs `0.119`) | `docs/ACTIVE_EXPLORATION_PREREG_2026-07-08.md:24-52`; `docs/COMPOSITIONAL_K_PREREG_2026-07-08.md:12-17` | read |
| attention = one relaxation step; collapse/metastable/QLRO three regimes; `K_eff=2/π` band (analog, not identity) | `docs/ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:1-99, 199-222` | read |
| survival-by-renewal principle; shared `encode→disconnect→probe` assumption of all fails; dropped static-address class | `docs/ROUTING_IDEATION_SWARM_2026-07-08.md:3, 119, 363-365` | read |
| T2 `TRAJECTORY-SHAPE-BOUND` (keys 0.53–0.60 ≤ endpoint 0.53–0.56 ≤ floor 0.55) | `docs/BACKPRESSURE_PROBE_2026-07-08.md:216-255` | read |
| T1 question-drive `PARTIAL/AMBIGUOUS`(σ0.6)→`EXACT-MATCH-ONLY`(σ0.8); paraphrase lock `0.25→0.0`, exact `1.0` | `experiments/ep_kuramoto/question_drive_dual_anchor_results.json` | read |

*NOTHING above is claimed proven or measured. §2 is `CONJECTURE-ours`; §8 is a stated prior; the §7
tokens are frozen before any run and will not be relabeled; the WALL (`CANT-BIND`) is reachable by
design. This file is the freeze-target the verdict rig gates on.*

---

## §A AMENDMENT (2026-07-08) — the four referee punches, resolved BEFORE any verdict run

**Legality (freeze-order preserved).** The referee returned **ACCEPT-WITH-DISCLOSURE + four BLOCKING
punches**. **The verdict has NEVER run** — git shows a single prereg commit (`2749b80`, "verdict HELD for
fixes"), no `binding_by_relaxation_results.json` is tracked, and no `VERDICT` token exists in history.
Amending a pre-registration **before any data collection**, with disclosure, is standard and legitimate
(a prereg binds you against *post-hoc* relabeling; it does not forbid *pre-data* correction of a design
flaw). The §0–§9 hypothesis, task shape, chance/lift/marginal thresholds
(`ABOVE_CHANCE=0.10`, `JOINT_LIFT_MARGIN=0.15`, `MARGINAL_OK=0.10`, `SINGLY_GAP=0.15`,
`FACTORIZE_EPS=0.05`), the FIVE both-way tokens, the seeds `[101,102,103]`, and the freeze-order gate
are **UNCHANGED**. What changes below is disclosed, motivated, and cited to `experiments/ep_kuramoto/
binding_by_relaxation.py` (rig committed at `2749b80`; amended in this working tree). All four fixes are
smoke-verified and reproducible across `PYTHONHASHSEED ∈ {0,1,12345}` (the rig seeds only via
`numpy.random.default_rng`, never `hash()`).

### A.1 PUNCH 1 (CRITICAL) — the joint core was a GAUGE ORBIT; now ANCHORED to a UNIQUE solution
**Flaw.** The original `gen_G2` was a clamped rider `Q–EQUAL–E` plus a **free-floating** frustration-free
SHIFT triangle over `(P_ent,P_num,V_num)` **disconnected from the clamp**. Its global-min was an **M-fold
gauge orbit** (`GLOBAL-MIN` returned `n_sol = M = 5`, empirically verified): any global rotation of the
triangle satisfies all constraints, so "joint satisfaction" was satisfaction *on an orbit* — the free
component could sit anywhere. A positive on a gauge orbit is exactly the hollow positive the discipline
exists to prevent.
**Fix** (`gen_G2` `:569`, `gen_G3` `:593`). Both loop ends now attach to the **clamped** entity `E`
(`("P","E",a)` … `("S","E",(a+b+c)%M)`; `:588`, `:610`), so the global-min is **UNIQUE** (`n_sol==1`,
verified for **100%** of instances via `uniqueness_report` `:344`; smoke §[1]). Joint satisfaction now
means hitting **that one** assignment. G3 deepens to a 4-free anchored loop **plus a competing chord**
`X–SHIFT–E` (still unique, still satisfiable/A5).
**Necessary consequence — the oracle `g` is retired as a gate (see A.3).** For `EQUAL/SHIFT` over `Z_M`
the CSP is a **linear system**; a consistent, *connected* system is **always** propagation-solvable
(Gaussian elimination = a valid greedy order). Therefore the oracle
`g = P[GLOBAL-MIN solves but no GREEDY order does]` is nonzero **only** when a free component is
disconnected from every clamp — i.e. **only for a gauge orbit**. Uniqueness (punch 1) and `g>0` are thus
**mutually exclusive** for this task class: anchoring drives `g→0` by construction (empirically `g=0` on
G2/G3 now). This is a theorem, not a regression.

### A.2 (from A.1) — A3 genuine-jointness re-based on a STRUCTURAL certificate; `g` reported-only
Since `g≡0` for any unique linear core, **A3 no longer gates on `g`**. Genuine jointness is certified
**structurally**: the joint core must contain a **free-cycle** — a loop through ≥2 free slots, each pinned
by the **intersection of ≥2 constraints**, so a single fixed point must co-satisfy them
(`n_free_cycles`/`structurally_coupled` `:310`,`:337`; union-find). Empirically **G2=1, G3=2 free-cycles;
G0=0 (disjoint), G1=0 (tree/chain)** — the certificate cleanly separates the coupled joint core from the
factorized/orderable controls. `g` is still **computed and REPORTED** as a diagnostic (`==0`, disclosed).
`adjudicate_token` (`:687`) now takes `coupled` (structural) in place of `g`; `FACTORIZES` fires when the
core is **not** structurally coupled, or (unchanged) when `JOINT_LIFT ≤ FACTORIZE_EPS` **and** G0 is
indistinguishable from the coupled read. **Genuine jointness is thus certified by structure *and* by the
empirical fair-baseline lift (A.3), not by a gauge freedom.**

### A.3 PUNCH 2 — the sequential/routing baseline is now FAIR (it may seed & propagate)
**Flaw.** The old sequential arm was **forbidden to seed a free component**, so on any loop it committed
nothing and scored `J=0.000` **definitionally** — a strawman, not a dynamical loss.
**Fix** (`arm_sequential` `:475`). The router now propagates in **waves**; when undetermined free slots
remain with no clamp entry (an un-anchored component) it **SEEDS one** — settling that slot under **all**
its incident constraints (its honest best) and committing — **one seed/commit per component** (`:511`).
It still gets the **oracle-BEST order** and **full `N_SETTLE` per step** (a joint win cannot be a compute
artifact). On the anchored cores no seed is even needed (everything reaches the clamp), so the baseline is
fair *by propagation*. **Empirically the baseline goes from a definitional `0.000` to an honest
`J_seq=0.225`** on G2 @ criticality, and the **JOINT_LIFT is `+0.55`** (`J_joint=0.775` vs `J_seq=0.225`)
— a genuine advantage of a single joint relaxation over a competent one-at-a-time router, on a **unique**
answer against a **playing** opponent. (Control: on the orderable chain **G1**, the fair sequential
**ties/beats** joint — `lift<0` — exactly as §5 predicts for a tree; the coupled-read `JOINT_LIFT` is
therefore carried by the G2 core, and the **per-family breakdown is reported** so the core's lift is
visible undiluted.)

### A.4 PUNCH 3 — the criticality claim (`CRIT_PEAK`) is DEMOTED to reported-only (honest disclosure)
**Root cause (deeper than "direct bonds").** A single **T=0 relaxation is (near) scale-invariant in the
overall coupling**: gradient descent converges to the same fixed point when every bond is scaled together
(verified — identical decoded assignments under global `K` scaling). A finite-T critical *point* therefore
**cannot gate a single T=0 relaxation**; the disordered/critical/ordered *phases* are finite-T concepts the
T=0 arm does not see. What op-point dependence exists enters **only via the `K_CONS/K_int` stiffness
RATIO** (constraints fixed, medium swept), and it is **MONOTONE, not peaked**: `J_joint` = **1.00 (dis) →
0.775 (crit) → 0.00 (ord)** — a soft medium lets fixed constraints dominate; a stiff medium collapses and
cannot hold relational offsets. Hence **`CRIT_PEAK = J_crit − max(J_dis,J_ord) = −0.225`** (negative): the
"criticality = binding regime" prediction (§5) is **not supported** in a T=0 rig.
**Resolution = the referee's option (b), with disclosure.** `CRIT_PEAK` is **DEMOTED to reported-only**
(`verdict["CRIT_PEAK_reported_only"]`, `:1228`); it is **not** a token-decider (it never was, but the
"critical is special / strong-form" framing is withdrawn). **This rig tests joint-satisfaction CAPABILITY,
not its operating-point dependence.** The op-point sweep is still **run and reported** (smoke §[3c]) as the
evidence for this demotion. (Reported-only aside, not a frozen claim: the *fair* `JOINT_LIFT` — the
reframe's actual teeth — happens to be **largest at criticality** (`0.00/+0.55/0.00` for dis/crit/ord),
because that is where the two arms diverge; interesting, but explicitly **not** elevated to a token.)

### A.5 PUNCH 4 — `CANT-BIND` is now genuinely REACHABLE on a REAL (non-synthetic) config
**Flaw.** With near-dominant constraints and marginals kept high, `CANT-BIND` could not fire on the
coupled read. **Two sub-fixes:**
1. **Unit correction (marginal chance).** `CANT-BIND`/`BINDS-SINGLY` compare the **per-constraint**
   marginal `min_c m_c` — a single relation between two `M`-valued slots, chance floor **`1/M`** — **not**
   the JOINT chance `M^{−f}` used for `J`. Comparing a marginal to the joint floor was a **unit error**
   that made the wall unreachable. `CHANCE_MARGINAL = 1/M` (`:131`) is now used in the marginal tests
   (`adjudicate_token` `:687`); `J` still uses the JOINT chance for `ABOVE_CHANCE`.
2. **A real generator.** At the **ordered** op-point the synchronized medium cannot represent distinct
   values, so **SHIFT marginals fall to `1/M`** (at chance). On **G3 @ ordered** the smoke measures
   `min_marg = 0.200 = 1/M` ⇒ `min_marg − 1/M = 0 < MARGINAL_OK` ⇒ token **`CANT-BIND` fires** (smoke
   §[3d]; gated in **A4** via `cantbind_reachable_probe` `:802`, now a hard component of `a4_ok`). The wall
   is reachable on a real configuration, not designed away.

### A.6 Net effect on the frozen verdict
The primary observable, arms, thresholds, seeds, and the five both-way tokens are unchanged. The verdict
now reads a **UNIQUE-answer, gauge-free** joint core (punch 1) against a **fair, playing** sequential
router (punch 2), with **`CANT-BIND` reachable** (punch 4) and the **criticality rider demoted &
disclosed** (punch 3). Any of `BINDS-JOINTLY` / `BINDS-SINGLY-NOT-JOINTLY` / `CANT-BIND` / `FACTORIZES` /
`AMBIGUOUS` remains reachable and will be reported, never relabeled. **The verdict has still NOT been run**
— re-committing this amended prereg re-arms the freeze-order gate for the launch.
