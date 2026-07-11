# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE. This file IS the handoff; keep it ≤170 lines (history lives in git + the dated docs).
Read AGENT.md first, then this file TOP-TO-BOTTOM — the warning block below leads for a reason.*

- **Last updated:** 2026-07-11 · Codex takeover · **scientific base HEAD:** 6ddb7c3 (§13 remains
  PROPOSED/NOT IN FORCE; N2 closeout and program-control work continue in isolated branches) ·
  **registry: 166 nodes**
  · blessed-three · no `sorry` · rung-clean.
- **WAVE-1 (2026-07-09/10): 7 frozen verdicts fired against fc7ed0d — see §WAVE-1 below. The falsifier
  RAN. Binding survived its null (FIRST clean positive). PHYSICS-DECORATIVE = artifact CONFIRMED (tie).
  Edge doctrine: bare-2/π computation optimum FALSIFIED; renormalized-jump memory reading STANDS.**

---

## ⚠ METHODOLOGY WARNING — READ BEFORE ANY RESULT (the PRIME DIRECTIVE)

**A fresh instance will read 166 machine-checked Lean nodes as evidence the mind-side thesis is working.
It is NOT. The rigour is real and the thesis is in serious trouble; do not let the first buy the second.**

**THE CENTRAL FINDING — ASYMMETRIC OPTIMIZATION OF CONTROLS ("who gets swept").** Verified on disk today:
- `passive_kernel.py:1677-1678` — `best_rho = max(n3_sweep, key=…J)`; `arms["N3"] = n3_sweep[best_rho]`:
  the COMPETITOR arm selected its spectral radius by MAXIMIZING THE SCORE IT WAS GRADED ON. No held-out
  selection. (:1682 is the print the errata anchor to.)
- `passive_kernel.py:477` — `K_CRIT = 0.90  # critical medium op-point (routing_check.py:83 K_CRIT)`: OUR
  arm N0 was PINNED at a constant calibrated for a DIFFERENT substrate — a deep-ordered (r≈0.999)
  ferromagnetic medium mislabeled "critical." **N0 WAS NEVER AT CRITICALITY.**
- `binding_by_relaxation.py` has EXACTLY TWO arms (`arm_joint_relax` :479, `arm_sequential` :487; grep for
  `reservoir|random_med|medium_bonds` = **0**) — **NO random-medium null, ever.** The program's ONLY
  positive has never faced the control that inverted the passive-kernel verdict.

**THE SAME FLAW MANUFACTURED THE STRONGEST POSITIVE (binding) AND THE STRONGEST NEGATIVE
(PHYSICS-DECORATIVE). THE BIAS HAS NO DIRECTION — it points wherever the asymmetry points.** Consequence
(docs/ERRATA_2026-07-09.md §E8–E10): `PHYSICS-DECORATIVE` is NOT ESTABLISHED and NOT REFUTED —
*we do not know*; `binding-by-relaxation` is SUSPECT (§E9). The seductive reading — "criticality is the
wrong operating point / the critical band kills the learning gradient" — is REJECTED:
**"The gradient is not dead. Reject as root cause."** (SWEEP_RECONCILIATION_2026-07-09.md §2, #5).

**SECOND STRUCTURAL FACT — the doctrine and the learning rule point opposite ways.** `K_BKT = 2/π` is the
ONLY `kind: assumed` node in all 166 (`registry.yaml:878`; title: "IMPORTED Kosterlitz value; NOT a CLR
output"). And `Foundation/Rung0_Substrate/CLR.lean:11-13`, our own kernel: *"that value is IMPORTED, and
the bulk flow provably **repels** from it (N-CLR-REPEL)."* **Our learning rule provably runs away from the
point our doctrine (Edge Law / A9′) says the mind must occupy.** This does NOT settle the operating-point
question (we never tested it — see above); it sat written and unread and must never again go unnoticed.

**THE PATTERN (most actionable prior in the program): EVERY aesthetically compelling inference that was
tested turned out WRONG.** criticality-is-beautiful→the-mind-lives-there (contradicted); 2/π-is-exact→name
the token "converges" (down-tiered; point est 0.504, `c_fit` pinned at bound); bipartite-fixed-the-vortex→
fixes-routing (refuted — `kuramotoGrad_eq_symPart`: a non-reciprocal K inside −∇H STILL cancels);
δ-is-outside-EP (refuted — a Hermitian phase in a cosine survives, a directed real coupling cancels);
placement/dentate-gyrus (a quantization artifact on a ruler quantized at 0.0625); the-settle-organizes
(it CONTRACTS: 0.986→0.575 supervised, 0.814→0.053 unsupervised); W2-was-the-wrong-ruler (refuted by a
control already in the frozen JSON); criticality-is-the-wrong-op-point (the arm was never at criticality).
**Nine corrections in one day, six the orchestrator's — and one FALSE commit message (74746eb: claimed
margins "strictly WIDENED / everything else identical" while omitting `GEN_GAP_TOL` LOOSENED 0.04→0.0625,
the constant that licensed "the gain generalizes").**

**PRIME DIRECTIVE:** adversarial SCORING is not adversarial CONTROLS. Before you trust ANY favourable
token, ask which arm's operating point was tuned on the held-out set and whether every null is real. A rig
can pass its own smoke, two-sided pre-cert, EP gradcheck (1.7e-11) and a six-token self-test while ALL
THREE of its nulls are hobbled. Verify every number and sha against disk; never cite what you have not read.

---

## THE TWO THESES — keep them SEPARATE (they have been borrowing each other's credibility)

- **(i) "Energy-based physical systems can learn without backprop." — SUPPORTED, untouched by everything
  below.** `finiteTempEP` PROVEN-KERNEL (`FiniteTempEP.lean:206`/node :227); CLR is a proven gradient flow
  (`CLR.lean:36`); EP's K-face IS "LT-21's score identity with the TASK COST in place of I_H" (:28) — ONE
  identity, two objectives. Gradcheck 1.7e-11. **HONEST SCOPE: T=0 EP is Scellier–Bengio's envelope-theorem
  form (cited :48) — EP IS NOT OURS; ours is the certified finite-T statement + the CLR/EP unification.**
- **(ii) "Coupled oscillators at criticality are a good body for a mind." — IN SERIOUS TROUBLE.** ~19 frozen
  tokens, ZERO clean positives, one SUSPECT positive. The accumulation of negatives IS the evidence.
- **The physics-of-nature sector (α / BKT / gravity) is a claim about a lattice as a model of NATURE and is
  UNTOUCHED by any claim about minds.** Do NOT conflate; evidence for one is not evidence for the other.
  The only honest cross-link: both rest on the SAME imported 2/π (registry:878).

## THE HONEST SCOREBOARD — ~26 frozen mind-side tokens · ONE CLEAN POSITIVE (binding) · doctrine re-aimed

| token | polarity | sha |
|---|---|---|
| in-medium routing matrix (9 static-address routes: content/resonance/gauge/Flash/DG/L0/settle/winding/grown) | **9× NEGATIVE / VOID** | 7560544…ddc61a5 |
| compositional-K DOOR-STAYS-CLOSED (crit at chance 0.137 — closure not a structureless-K artifact) | NEGATIVE | ef9a11d |
| deep-substrate DEPTH-NEUTRAL + DEPTH-IRRELEVANT-TO-ROUTING (d′ ladder DECREASING) | NEGATIVE | ef9a11d |
| multiband Q1 UNRESOLVED-BOTH-AT-FLOOR (was BANDS-EQUIV; both knees=1) + Q2 TRIVIAL-COPY | UNRESOLVED / null | f2b1da0 |
| GROWTH-HELPS(coarse) / PLACEMENT-UNRESOLVED (helps=2 quanta; B−C=0 is a quantization coincidence) | coarse-marginal | 31d108c |
| READOUT-LEARNED-LINEAR-CEILING (NO physically-forced readout; the mouth must be LEARNED) | NEGATIVE (north-star) | 78863ea |
| ROLLING-EP VEHICLE-INFEASIBLE-AT-TOY-SCALE (informativeness gate held Q1 UNRESOLVED) | UNRESOLVED | 043ad39 |
| W2-STANDS (fixing the input map alone does NOT break the separation wall; the settle CONTRACTS) | NEGATIVE | 4412682 / 07a8704 |
| PHYSICS-DECORATIVE + PASSIVE-KERNEL | **RESOLVED 07-10: ARMS-TIE = artifact CONFIRMED** (symmetric nested-CV falsifier; margins −0.03/−0.08/−0.05 at L=8/16/32, all inside 0.08) | fc7ed0d |
| binding-by-relaxation | **BINDING-SURVIVES-RESERVOIR — THE FIRST CLEAN POSITIVE** (joint-lift S=+0.1329 vs R=+0.0125, S−R=+0.1204 ≥ 0.10, 3/3 seeds, symmetric 2-fold cross-fit; caveat: 3 reservoir draws) | fc7ed0d |

**The one end-to-end positive (−46% PPL, backprop-off) is a Python prototype** (EXP-103 `sparse_clr.py`;
doc `lattice_engine/src/l0_clr.rs:11-12` — the PARENT engine repo, NOT foundation/); **the Rust port
"plateaus at F1≈0.025 because the entire frozen-branch CLR pathway was absent" (:16-17) — NEVER replicated.** Helicity JUMP-CONSISTENT-WITH-2/π (ef9a11d, E3) is a
physics-sector value token, not a mind positive.

## KERNEL STATE — 166 nodes (receipts; each `#print axioms` = the blessed three; theorem-name detail in git)

Load-bearing this arc: **Cancellation.lean** (`kuramotoGrad_eq_symPart` :178 — −∇H reads ONLY the symmetric
part even for non-reciprocal K → the theorem that forces the overlay OUTSIDE the energy). **Mouth.lean** +
**Zeeman.lean** (mouth coupling + soft-phase-clamp ear both EP-trainable — the ear/mouth rig's license; NB
kernel proves SOFT cosine field, NOT the hard Dirichlet clamp old vehicles used). **BindingRelaxation.lean**
(binding atom; ω-limit⊆critical CONDITIONAL on unproven `hflow`; uniqueness CONDITIONAL on named
`StrictMonoGradOn`, NEVER global). **Growth.lean** (`differentiation_separates` = 2-site ONLY).
- **CONDITIONAL hypotheses (do not read as proven):** `hflow`; `StrictMonoGradOn`; 2-site differentiation.
- `registry:59` pins the edge LOCUS **NOT 2/π**; `registry:629` NK jump CONDITIONAL, **2/π stays IMPORTED**
  (anti-circularity: no hypothesis contains 2/π). Anti-drift machine LIVE (`GenViews.lean` collectAxioms-gate).

## DOWN-TIERS TO INHERIT (docs/ERRATA_2026-07-09.md — BOTH parts; NEVER REPEAT; details in the doc)

- **E1** GROWTH placement UNRESOLVED (quantized ruler) · **E2** FALSE commit 74746eb (GEN_GAP_TOL loosened) ·
  **E3** helicity → CONSISTENT-WITH-2/π · **E4** multiband → UNRESOLVED-BOTH-AT-FLOOR · **E5** W3 →
  RESOLVED-BY-CONCESSION, cancellation lemma covers ONE fail not nine · **E8/E9/E10** superseded by wave-1
  (see scoreboard: ARMS-TIE artifact-confirmed; binding now CLEAN-POSITIVE) · **E11** the 2/π "contradiction"
  RESTATED 07-10: repel is the c=1 CERT slice; c*≈0.607 bonds pin AT 2/π (CLR.lean:13, 3dbc1f9); the real
  issue was bare-vs-renormalized (falsifier: bare-2/π computation optimum dead; renormalized-jump memory
  reading stands). δ-is-outside-EP REFUTED (cc2df87).

## WAVE-1 VERDICTS (2026-07-09/10, all pre-registered + FATAL-capable-refereed, fired against fc7ed0d)

1. **ECHO/MOUTH-INERT** (engine, lattice_engine/out/echo_control_2026-07-09/): deployed mouth win-rate =
   chance in ALL arms incl. mouth-off; the historic 0.510 was itself chance; mouth adds ~3.4 nats NOISE to
   gold NLL. Referee: instrument has no dynamic range — every engine mouth claim needs the mouth-off control.
2. **STILL-RISING** (depth_resolved_decode): decode RISES monotonically 0.116(d=0)→0.575(d=40)→0.752(d=60,
   still climbing), 3/3 seeds. The settle CONSTRUCTS decodable structure in-window; "0.986→0.575 contraction"
   compared drive-space to phase-space. Open: where does it peak past d=60?
3. **BINDING-SURVIVES-RESERVOIR** — first clean positive (see scoreboard). Selection chose K=0.90 (grid
   middle) every seed/fold: the joint-lift prefers intermediate coupling. Follow-up prereg: does the lift
   optimum track the transition under FSS? (= Edge Law v2, the correctly-aimed successor doctrine.)
4. **CHANNELS-EQUIVALENT** (drive_maps_verdict): clamp 0.7422 vs ω 0.7357 at fair per-channel gains; golden
   hash = chance in BOTH channels; M-1 ≈ 0.74 in BOTH. The input MAP is the stage-1 killer, not the channel.
5. **FALSIFIER: ARMS-TIE · OPTIMUM-ELSEWHERE-NO-DRIFT · SCHEDULE-NO-GAIN** — (a) PHYSICS-DECORATIVE artifact
   CONFIRMED; structure buys no raw-J advantage (nor deficit). (b) K*(L)=0.50/0.35/0.35 drifts AWAY from
   bare 2/π: **bare-2/π-as-computation-optimum FALSIFIED** (⚠ scope: computation task, NOT retention;
   EDGE_MEMORY_V2 untouched; 2/π-as-RENORMALIZED-jump memory reading STANDS at CONSISTENT-WITH). (c) Within-
   trial K-schedule loses at L=32 (−0.149); read-window caveat disclosed but insufficient to rescue.
6. **STILL-CHANCE-SUBCAPACITY + REHEARSAL-NO-EFFECT** (subcap_routing, EP ruler): routing wall is mechanistic
   not capacity-bound (R=3 @ α=0.013 still chance); renewal doesn't rescue the EP router. ⚠ Unfrozen
   diagnostic: R=3-rehearsal ridge probe 0.24–0.26 vs verbatim ~0.15 (2× chance, 3/3, despite under-budget
   arm) — the first supervised-recoverable renewal trace; confound-controlled follow-up prereg required.

**SYNTHESIS:** what structure buys is the JOINT-RELAXATION property (binding lift), not raw capacity (tie).
Different functions live in different phases: retention@critical-window (renormalized jump ≈ 2/π), learning@
cold, separation@ordered, computation@task-dependent-weak, binding-lift@intermediate. The one-operating-point
doctrine is dead; the multi-phase map replaces it. Full audit: docs/ADVERSARIAL_AUDIT_2026-07-09.md.

## POST-WAVE-1 (2026-07-10): READOUT + OVERLAY frontier

- **EAR/MOUTH TRAINING — the LAW TRAINS THE COUPLINGS (gradient), verdict VEHICLE-INFEASIBLE (readout untested).**
  Rig `ear_mouth_training.py` (gate-commit 29fb73f; prereg + spec committed): first all-stages-fixed pipeline
  (learned soft-Zeeman ear → deep settle → learned-linear [cos,sin,r] mouth, EP-trained by two-settle contrast).
  **CONFIRMED (build+Opus-referee, gradient level):** mouth gradcheck EXACT (cos 1.0, 7e-12); ear gradcheck
  APPROXIMATE (cos ~0.88 @ training depth, stable sign flip = ∂_hE=−cos vs ∂_hu=+cos convention, not fudge);
  expected_loss descends 0.5015→0.4354. **The certified EP law genuinely trains BOTH ear and mouth couplings —
  first time.** **VERDICT (frozen, outcome c): VEHICLE-INFEASIBLE** — BPTT informativeness ceiling 0.233 <
  chance 0.250 all 3 seeds; every cell at chance (decode 0.24–0.31, unigram 0.225); MOUTH/EAR/DEPTH all VOID.
  The rolling_ep grammar at A=4/n=40-CUE is unlearnable even by backprop → cannot distinguish mouth-fail from
  task-too-hard. CONVERGES with prior ROLLING-EP VEHICLE-INFEASIBLE-AT-TOY-SCALE (043ad39): same vehicle, same
  wall, twice. ⚠ SCOPE: does NOT test the readout; the gradient-level "law trains it" STANDS independently.
  NEXT: a LEARNABLE-vehicle prereg (A=2 chance-0.5, or n≫40, or a task the BPTT reference clears ≥chance+0.35)
  fired FRESH — do not re-run this config and call it a mouth verdict.
- **OVERLAY LEARNING LAW = NAMED OPEN PROBLEM** (docs/OVERLAY_LEARNING_LAW_2026-07-10.md, bbf3f38). K_succ is
  antisymmetric/out-of-energy → structurally OUTSIDE certified EP (no kernel rule possible; §5). Four brain
  mechanisms converge on ONE candidate: K_succ = reward-free successor representation over π₀ basins, three-
  factor (eligibility×modulator), offline A9′ replay, directed sign from phase-order (STDP-asym). Convergence
  on FORM real (all clear the adjoint trap by construction); EFFICACY unestablished (all 4 skeptics downgrade on
  the same π₀/multi-hop/chaos/criticality point = where the 8/8 prior expects null). Falsifiable rig specced
  (§4: 4 nulls, trajectory-consistency ruler, adjoint+criticality gates). Constraint-2 RESOLVED 2026-07-10
  (force-kernel read, OVERLAY §2 resolution note): integrator = direct asymmetric sum (CSR half-edges,
  direction representable AND active — the channel does NOT symmetrize), but K_succ actuation was DEAD CODE
  → not deaf, DISCONNECTED (defect #4 below).

## STANDING ENGINEERING DEFECTS (verified on disk)

1. **The engine's ω-drive: RE-SCOPED 2026-07-10 by CHANNELS-EQUIVALENT.** `organism.rs:272` injects drive as
   natural frequency; the ω-tilt still lacks a Gibbs/EP theorem (Zeeman covers only the clamp) — but the
   verdict-scale channel test shows ω TRANSMITS information as well as clamp at fair gain (0.736 vs 0.742;
   the old 0.1875-vs-0.4375 smoke was a gain-scale artifact). The defect is now an EP-LEGALITY-of-LEARNING
   formality, not an information-flow liability. Port the clamp before any live EP training run; no urgency
   for inference. THE actual stage-1 killer is the meaning-blind hash (defect #2) — fix the MAP first.
2. **The golden-ratio hash is meaning-blind BY DESIGN.** `encoding.rs:3-4`: "maximally separates consecutive
   token IDs" — a pure function of token_id; separation is input-map-bound (0.118 vs 0.538 similarity-map).
3. **[RESOLVED — do NOT re-file] Mouth.lean's δ-outside-EP claim is GONE.** cc2df87 REFUTED it; `Mouth.lean:
   20-27` and node :169 now carry the CORRECTION inline (both J and δ EP-trainable, citing ERRATA E5). The
   task brief that said this "still stands" is stale — verified corrected on disk this session.
4. **K_succ actuation was DEAD CODE (found 2026-07-10, force-kernel read; OVERLAY §2 resolution note).**
   `step_k_succ` (parallel.rs:4992) writes the directed Hebbian trace, but `k_total_with_succ` (fields.rs:213)
   has ZERO call sites — every force loop and Metal edge-weight build reads `k_total(e)` (excludes K_succ);
   `k_succ_bias` parsed/logged/tested, never consumed. Every historical `--k-succ` run trained a telemetry-
   only buffer; **any Mechanism-A efficacy claim from such runs is VOID** (the arm was a no-op). B_succ
   (logit channel) is separately wired and unaffected. **Fix LANDED same session** (parent tree fields.rs+
   parallel.rs, uncommitted pending triage): K_succ → `k_eff_cache` fold in step() phase 1 (per-half-edge,
   settle-only; k_total consumers verified succ-free); opus FATAL-capable referee PASS-WITH-PUNCHES (4 MINOR,
   all folded); fold-disabled = bit-identical (3-arm test); 446/446 engine tests. Referee bonus: EP window
   hard-asserts K_succ-off (mutually exclusive fail-loud) + config-time warnings added both directions. NB the
   wired settle is NON-GRADIENT wherever K_succ is asymmetric — the overlay slot by design; EP bookkeeping
   treats those bonds as out-of-energy.

## CURRENT N2 FINDING (2026-07-11 — do not round either result)

- **v2.4 chain vehicle:** verdict-scale census independently reproduced: K_int*=0.9, B=[1,3,3],
  feasible=false, and 64/256/1024 oversampling gives the same ceiling. The physics result is sound;
  the formal `VEHICLE-INFEASIBLE-MULTISTABILITY` token awaits a committed provenance-safe rig,
  fresh built-rig referee, one fire, and independent artifact adjudication.
- **§13 cycle proposal:** round-5 fresh-context referee = **FATAL; MUST NOT FREEZE.** The scout's fixed-depth
  decoded states include unconverged transients/saddles; a high straight-chord energy is the wrong-sided
  certificate for a B≥4 gate; and the discrete loop-sum obstruction does not imply localized defect minima
  in the continuous cosine energy, which can share twist. Next vehicle work must certify converged strict
  minima (gradient + energy + free-Hessian + continuous-state perturbation return) and disclose the full
  n×w×K development selection budget.

## NEXT ACTIONS (Living Mind first; machine queue is `./foundationctl next`)

1. **P0 — land the v2.4 chain VOID honestly:** finish isolated rig → built-rig FATAL-capable referee →
   exact clean fire → independent adjudication. Do not train arms on the dead vehicle.
2. **P0 — strict-minimum N2 vehicle design review:** §13 stays proposed/blocked. No new family or v3 freeze
   until the continuous dynamical object is correct and its feasibility instrument can fail both ways.
3. **P0 — semantic ear + learned mouth fresh vehicle:** oracle/BPTT informativeness gate first; preserve
   M-1/hash/scramble/mouth-off/untrained controls and held-out semantic variants.
4. **P0 — Lean/engine bridges:** typed oscillator/coupling refinement, centered finite-depth EP, settle
   error, and scheduler invariants that keep overlay/K_succ off during every EP measurement.
5. **P1 — binding-lift FSS + compression teacher instrument + STILL-RISING extension.** Compression exports
   receiving-organ transfer packets; physics constants remain a separate evidence rail.

## SESSION PROTOCOL — read at start, run at end

**ON START:** read AGENT.md, then this file top-to-bottom (the warning block FIRST). Do not load the corpus.
**ON CLOSE (not optional):** update this file IN PLACE (bump Last-updated + HEAD; re-rank). foundation/ is a
NESTED git repo — never `git add` from the parent; the orchestrator commits (no commits, no lake, no verdict
firing from here). Verify before you write: every cited file exists, every number RUN not remembered.
**INTEGRITY SCAR:** an instance once FABRICATED citations here. Verify file contents before attributing —
never cite what you have not read. This session re-read every load-bearing citation on disk before writing.
