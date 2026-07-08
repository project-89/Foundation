# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history into the dated docs + git log, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-07-08 · Claude (Fable 5) · **HEAD:** 2749b80 · **registry (122 nodes):** written 4821a62 · gate green.

## ★ LATEST (2026-07-06..08) — the BKT endgame + the routing matrix COMPLETE + the reframe

Terse; **detail lives in the dated docs cited** (each verified on disk). Lean at **122 nodes, gate green**.
Three arcs closed this window: the BKT close (kernel 81→122), the in-medium routing matrix (9+3 tokens,
all frozen), and the papers/treatise/handoff shipped. Live now: the survival-by-renewal → binding-by-relaxation reframe.

- **BKT CLOSE (kernel 81→122).** Four new families: **McBryanSpencer** (111, 36e2819 — first BKT fragment
  machine-checked: MS upper bound = item-4 Link C) · **NestedDepth/NPD** (111, 36e2819 — matches the real
  instrument) · **NelsonKosterlitz** (115, 13fc637 — `H2∧H3∧H4 ⟹ K_R(Tc⁻)=2/π ∧ η=1/4`, CONDITIONAL,
  anti-circularity grep-asserted) · **GreenLog** (122, 4821a62 — symbol pinch `(4/π²)‖k‖²≤λ(k)≤‖k‖²` +
  Green-diff SANDWICH KERNEL; continuum `(1/2π)ln|x|+κ` CARRIED). Also: 2/π DECOMPOSED (95, ea78621: π=angular
  MEASURED, 2=codim-2 KERNEL); continuum octave-slope → exactly πK (101, e910530: additive not multiplicative).
- **ROUTING MATRIX COMPLETE + NEGATIVE** (matrix block below — 8 static-address FAILs + grown-encoder VOID + motion slate, all frozen).
  Thesis: the substrate is a memory MEDIUM, not a wire.
- **PAPERS SHIPPED.** `LIVING_MIND_ARCHITECTURE` (a8b2fbd, 316KB; referee audit re-queued) · `ON_THE_LIVING_MIND`
  treatise (463240f) · `HANDOFF_JUDGMENT_2026-07-06` (7d1fcd6, §2 refreshed ccd4d21, §6 continuation appended; AGENT.md points here first).

---

## ⇄ SESSION PROTOCOL — read at start, run at end (every session)

**ON START:** read `AGENT.md` (load order), then this file top-to-bottom; pick from "Next actions"/frontiers.
That is the whole onboarding — do not load the corpus.
**ON CLOSE (not optional):** (1) update this file IN PLACE (bump Last-updated + HEAD; move done items out of
"Next actions"; re-rank). (2) verify before you write — every cited file exists (`ls`/Read), every number run
not remembered. (3) re-gate + commit — `bash ci/check.sh` (build · gen_views axiom gate · generated-pure · certs);
commit `generated/registry.yaml` if changed; message states verified-vs-claimed + Co-Authored-By. *Axiom gate is
MACHINE-ENFORCED; a sorry'd `proven` node or cross-rung leak turns it red. CI-on-remote = Next #6.*

---

## Current focus

**Substrate (Rung 0–2) + R₀(2/π) value + unconditional ascent law + EP theorem layer + Edge-Law statics +
the BKT close are IN — 122 nodes, gate green.** The mission stands (rigorous re-derivation that CLOSES gaps,
2026-06-20): the two keystones — **z=4 emergence** and **K_BKT pinning** — remain the PRIMARY targets, both
now sharply scoped (z=4 SELECTED-not-DERIVED; K_BKT statics kernel-certified, value = the named [V-JUMP] residue).

## BKT dependency graph (the K_BKT keystone, finest grain)

- **[V-JUMP]** (the universal-jump VALUE `K_R(Tc)=2/π` = NO-THEOREM for any model; item-4 re-tier 47250c2,
  `ITEM4_RIGOROUS_STATUS`) **= [A-SHARP] ∧ [B-SHARP]** (the H3 squeeze, 4821a62 `H3_SQUEEZE`): two
  mirror-image sharpness gaps — SIDE-A `F>0 ⟹ QLRO` (Fröhlich–Spencer 1981, IMPORTED-THEOREM, plane rotator;
  gap = only low-T, not up to the boundary); SIDE-B `F<0 ⟹ exp-decay` (Brydges 1978 Debye screening, verified
  from PDF; gap = low-density, not up to the boundary).
- **NK conditional (13fc637):** H2 (spin-wave two-point) **→ Green-log lemma** (122, the single missing analytic
  input; lattice half KERNEL). H4 (monotone renorm-stiffness limit) **≈ L1** (H-STIFF: x_para=C·ln(L/2)/L²
  DERIVED-FORM, 50ca299/821ed31; coefficient anchored). H3 = [A-SHARP]∧[B-SHARP].
- **Dressed-MS (4821a62): killed-EXACT for the jump species** (MS-min = effective-resistance, homogeneous ⇒ no
  sharpening); modest LEGAL sharpening only for STATIC inhomogeneity. **2/π stays IMPORTED; "jump proven" FORBIDDEN.**

## Routing matrix (in-medium; every token frozen, one line each)

| # | token | verdict | sha |
|---|---|---|---|
| 1 | fixed-K content-route | **ROUTING-FAILS** (interaction +0.0148 ≪ 0.15) | 7560544 |
| 2 | resonance (freq/CTC) | **RESONANCE-FAILS** (coupling fights the address; lock collapses in-task) | 9d34617 |
| 3 | static gauge (phase-offset) | **GAUGE-FAILS** (the medium scrambles the phases) | f28eb39 |
| 4 | Flash fp-overlay | **FLASH-ROUTES-BUT-TRIVIAL** (ID-key ceiling 1.0; fp-key 0.088<chance) | 5293052 |
| 5 | DG key-encoder | **DG-FAILS-INFO-ABSENT** (supervised d′≈1.0; invariant key not at L1 readout) | 062cd39 |
| 6 | L0 keys | **L0-RAW-ONLY** (both untrained L0 keys collapse; WORLD_I manifold did NOT transfer) | 0cae979 |
| 7 | settle-timecourse | **MIXED, winner=RAW** (info at the DRIVE, absent in reservoir; route on L0 not L1) | 38d8d39 |
| 8 | winding address | **NO-SEPARATION-WINDOW** (winding 0.287 vs cont floor 0.987; final in-medium token) | 19149d3 |
| 9 | grown encoder | **VOID** (genuine-invariance gate tripped: exact-match control routed 0.288>0.225 ceiling) | ddc61a5 |

*Motion slate (survival-by-renewal, 4dd6c85 `ROUTING_IDEATION_SWARM`):* **T1** question-drive dual-anchor =
**PARTIAL** leaning exact-match-only (0% dual-lock at clear paraphrase, but real monotone PLV lift; ff91255) ·
**T2** back-pressure = **TRAJECTORY-SHAPE-BOUND** (settle-trajectory carries no invariance the snapshot lacks;
ff91255) · active-exploration = **MOTION-FAILS** (interaction +0.003 ≪ 0.225; 310cde8) · deep-substrate =
**ABORTED-BY-GUARD** (depth-not-realized censoring fired, NO rows — honest instrument refusal; 310cde8).
*(Prior: winding-readout SUBSTRATE-NOT-READOUT 9b9b6d9; z=4 keystone capital-max FAIL d99f099.)* **VOID ≠
refuted; ABORTED ≠ failed; PARTIAL ≠ fail.**

**THE REFRAME (in flight):** survival-by-renewal (what survives the coupling is a PROCESS continuously
re-generated, never a stored value) → **binding-by-relaxation** (`BINDING_BY_RELAXATION_PREREG` frozen +
rig smoke-clean, committed 2749b80: score by JOINT constraint satisfaction, not key→value retrieval; referee
ACCEPT-WITH-DISCLOSURE, verdict HELD for 4 punches). Diagnostic `ROUTING_RESCORE_RELAXATION` (2749b80)
re-scored the frozen tokens under a relaxation ruler: **"reframe does not save"** the fails; T2 direction confirms it but magnitude far too small to route.

## In-flight verdicts (gated rigs, fire against a pinned commit)

1. **helicity v4** — value certification of [V-JUMP] on OUR lattice (L=256, Weber–Minnhagen FSS fit: does g_∞ drop
   from v3's 0.668 onto 2/π=0.6366?). Fires against **fd0c835** (~5–6h). v3=JUMP-AT-EDGE-CONFIRMED (cd4cc04). Ceiling=EMPIRICAL.
2. **compositional-K** — was ROUTING-FAILS about the TASK or the GENERIC/random K it ran on? (Exp-151 per-word
   K-field.) Fires against **ff91255** (~11h). `COMPOSITIONAL_K_PREREG`.
3. **binding-by-relaxation** — prereg frozen + rig smoke-clean (2749b80); fire the held verdict after the 4 punches. The genuine reframe test.

## Kernel state (receipts — 122 nodes, each `#print axioms` = the blessed three)

- **Anti-drift machine LIVE.** `GenViews.lean` `collectAxioms`-gates every `proven` node (basis ⊆ allowlist, no
  `sorryAx`) + rung-monotonicity; both negative tests PROVEN. NOT yet on a remote (Next #6).
- **Substrate Rung 0–2:** primitives → capital (LT-01) → Bessel from scratch → N-CLR-GRAD → Fiedler → `K_BKT=2/π`
  IMPORTED → Dirac/Clifford (LT-89, LT-80 g=2) → z=4 ladder. **R₀ chain** → `R0_two_div_pi_bound ∈(0.3031,0.3033)`
  → `inv_R0_pow4_skeleton ∈(118.1,118.6)`; value **0.30320246** (canon; NOT 0.2975/0.7).
- **Ascent law** `kuramoto_converges_to_PLMs` UNCONDITIONAL (replaces circular Thm 7.1). **EP layer** (`FiniteTempEP`/
  `KKT`/`ChannelCapacity`/`BandEdge`): free-energy descent = entropy gradient; Edge Law μ>0. **BKT families (new):**
  McBryanSpencer · NestedDepth/NPD · NelsonKosterlitz · GreenLog · vortex-* (`vortex_marginality` F=0⟺K=2/π). **Certs**
  (numpy, ci Gate 4): R₀(2/π) · CLR repulsion · noise_band · bessel_ratios · langevin(9/9).
- **Indices (consult BEFORE grepping the corpus):** `docs/LT_MAP.md` · `docs/OPEN_DERIVATIONS.md` ·
  `docs/CANON_LOCK_2026-07-05.md` · `docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md`.

## Next actions (ranked)

1. **P0 — helicity v4 value verdict** — fire against fd0c835; the sharpest numeric anchor on [V-JUMP]
   (or JUMP-ELSEWHERE ⇒ [V-TRANSFER] fails, a large result).
2. **P0 — compositional-K verdict** — fire against ff91255; isolates the generic-K confound on ROUTING-FAILS.
3. **P0 — binding-by-relaxation** — commit the prereg, write the rig, run the genuine reframe test.
4. **P0 — close [A-SHARP] / [B-SHARP]** — the two sharpness gaps that ARE the [V-JUMP] residue (sharpen FS to
   the boundary; sharpen Debye screening to the marginal boundary). `H3_SQUEEZE §gap`.
5. **P1 — z=4 realizability selector** — dynamical selection is the last open piece (structural floors PROVEN,
   uniform-K route RETIRED). No space-filling z=5 lattice ⇒ REALIZABILITY = named HYPOTHESIS (762b5ae).
6. **P1 — CI-on-remote** — register a `foundation/` remote, drop `ci/foundation-ci.yml`, confirm green + red-on-negative.
7. **P1 — EP carry question / engine port** — isolate the recurrence (single-block vehicle, predict EP≈BPTT);
   V14 engine port GATED on it (`EP_ENGINE_PORT_SPEC`). **P2:** LIVING_MIND_ARCHITECTURE referee audit · Rung 3 (SO(3)).

## Open frontiers (the two keystones — the mission's PRIMARY targets)

- **z=4 emergence — SELECTED-not-DERIVED.** Structural floor (z≥d+1 + saturation + codim-2 + simplex) PROVEN;
  geometry half closes (five-regular-nets excludes z=5, bd6865b); physics half forces only ISOTROPY; UNIFORM-K-NOT-NEEDED
  (0cae979 — graded-K preserves QLRO ⇒ that route RETIRED). Corridor z∈[4,5] sandwiched (floors 4 + ceiling 5.02);
  open = DYNAMICAL SELECTION (realizability = named hypothesis); dimensional ladder: matter-corridor empty d≥6.
- **K_BKT pinning — statics kernel-certified; value = [V-JUMP].** Edge Law boundary optimum μ>0 (KERNEL); 2/π
  DECOMPOSED; item-4 IRREDUCIBLE (08443f8 — every route to 2/π contains it; "2"=codim-2, does NOT reduce to d=3).
  Open = [A-SHARP]∧[B-SHARP] + whether 2/π is irreducibly imported vs a renorm-jump anchor (helicity v4 = the anchor).

## Recent decisions (durable)

- **Substrate is a memory MEDIUM, not a wire (2026-07-06/08).** 9 in-medium static-address routes all fail; reframe =
  survival-by-renewal → binding-by-relaxation (joint constraint satisfaction, in flight).
- **Item-4 SPLITS (2026-07-07):** Links B+C = IMPORTED-RIGOROUS-THEOREM (plane rotator, native); value = NO-THEOREM =
  [V-JUMP]. "Physics lore" retired; 2/π stays IMPORTED.
- **Mission = rigorous RE-DERIVATION that CLOSES gaps (2026-06-20, user).** Keystones PRIMARY; keystone work =
  PRE-REGISTRATION (verdict fixed blind; adversarial verification substitutes for human blind-approval). Foundation =
  intended PUBLIC repo; Lean-first (mathlib-only), certs outside Lean, Rust = instrument. **Prove, don't axiomatize.**

## Process note (carried for the next agent)

**"SAME VALUE, WRONG OBJECT" (9 instances: keystone F-form · holonomy-as-adjoint · U(1)-vs-SU(2) winding · 2/π
bare-vs-renorm-jump · codim-2-vs-d−1 · [BARE-K]/[RENORM-Υ]/[UNIV-2/π] · Villain-vs-cosine-XY scope).** Before importing
ANY number/word, ask WHICH OBJECT it is (bare/renorm · form/instance · static/dynamic · model-scope). Every catch went deeper.
**INTEGRITY SCAR:** the founding session fabricated file citations 3+ times (only `ls`/`test -f`/loading caught it).
Verify a file exists before citing it; read a source before attributing to it. This window's BKT citations were each checked against a fetched abstract/PDF.
