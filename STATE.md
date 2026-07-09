# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE. This file IS the handoff; keep it ≤170 lines (history lives in git + the dated docs).
Read AGENT.md first, then this file TOP-TO-BOTTOM — the warning block below leads for a reason.*

- **Last updated:** 2026-07-09 · Claude · **HEAD:** 9c6593a · **registry: 166 nodes** (verified
  `node_count: 166`; 166 landed 07a8704; HEAD 9c6593a + 8ca17ed are docs/experiment only) · blessed-three
  {propext, Classical.choice, Quot.sound} · no `sorry` · rung-clean · gate green (committed state).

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

## THE HONEST SCOREBOARD — ~19 frozen mind-side tokens · ZERO clean positives · one SUSPECT positive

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
| PHYSICS-DECORATIVE + PASSIVE-KERNEL (random reservoir beats pinned medium 2.25×, 3/3 seeds) | **DOWN-TIERED → NOT-ESTABLISHED** | 8ca17ed / 9c6593a |
| binding-by-relaxation AMBIGUOUS (+0.133 over sequential) | **SUSPECT** (the one positive; no random-medium null) | 017a9e8 / 9c6593a |

**The one end-to-end positive (−46% PPL, backprop-off) is a Python prototype** (EXP-103 `sparse_clr.py`;
doc `lattice_engine/src/l0_clr.rs:11-12` — the PARENT engine repo, NOT foundation/); **the Rust port
"plateaus at F1≈0.025 because the entire frozen-branch CLR pathway was absent" (:16-17) — NEVER replicated.** Helicity JUMP-CONSISTENT-WITH-2/π (ef9a11d, E3) is a
physics-sector value token, not a mind positive.

## KERNEL STATE — 166 nodes (receipts; each `#print axioms` = the blessed three)

Landed this arc (verified theorem names on disk): **Cancellation.lean** (`antisym_dsum_symm_zero` :53 —
graph-independent; `kuramotoGrad_eq_symPart` :178 — −∇H reads only the symmetric part even for non-reciprocal
K) · **BindingRelaxation.lean** (`restrictedEnergy_hasGradientAt` :90 clamp commutes with the flow;
`kuramoto_binding_omegaLimit_subset_critical` :164 ω-limit⊆critical **CONDITIONAL on the unproven `hflow`**
Flow-construction frontier :124/:168; `binding_unique_critical_of_strictMonoGrad` :148 uniqueness
**CONDITIONAL on the named convexity binder `StrictMonoGradOn` :137, NEVER global** — XY energy is non-convex
globally) · **BindingContraction.lean** · **Growth.lean** (`localSpawnEnergy_ge` :112 = consensus is the
GLOBAL argmin; `differentiation_separates` :233 = **2-site minimal ONLY**) · **Mouth.lean** (`mouth_bond_
hasDerivAt` :160, `mouthCouplingEP_affine`) · **Zeeman.lean** (`zeemanEnergy_bddBelow` :78,
`drivenEnergy_bddBelow` :107 — the phase-clamp ear is EP-clean).
- **CONDITIONAL hypotheses named (do not read as proven):** `hflow` (Flow construction, binding ω-limit);
  the convexity binder `StrictMonoGradOn` (binding uniqueness); 2-site-only differentiation (Growth).
- `registry:59` pins WHERE the BKT edge sits (the edge LOCUS), **NOT 2/π itself.** `registry:629`: the NK
  jump is CONDITIONAL and **NOT proven; 2/π stays IMPORTED** (anti-circularity: no hypothesis contains 2/π).
- Anti-drift machine LIVE (`GenViews.lean` `collectAxioms`-gates every `proven` node + rung-monotonicity).

## DOWN-TIERS TO INHERIT (docs/ERRATA_2026-07-09.md — BOTH parts; NEVER REPEAT)

- **E1** GROWTH: "placement irrelevant" WITHDRAWN → `GROWTH-HELPS(coarse) / PLACEMENT-UNRESOLVED`
  (B−C=0 is a quantization coincidence; finer ruler shows 3/3-seed placement signal).
- **E2** the FALSE commit (74746eb): `GEN_GAP_TOL` was LOOSENED 0.04→0.0625 (an upper bound) while claiming
  "everything else identical"; the +0.062 GEN_GAP would have FAILED the original tolerance. "Gain
  generalizes" DOWN-TIERED.
- **E3** helicity `CONVERGES` → `CONSISTENT-WITH-2/π` (only CI-inclusion survives; g_∞=0.504≈½, c_fit pinned).
- **E4** multiband `BANDS-EQUIVALENT` → `UNRESOLVED-BOTH-AT-FLOOR`. **E5** W3 `CLOSED` →
  `RESOLVED-BY-CONCESSION` + SCOPED-TO-TOY; the cancellation lemma post-dicts ONE routing FAIL and is SILENT
  on RESONANCE/GAUGE — it does NOT "explain the nine." **W2 = a GATING wall, not "the only wall."**
- **E8** `PHYSICS-DECORATIVE` NOT ESTABLISHED. **E9** binding SUSPECT. **E10** the symmetry (same flaw, both
  headlines). **E11** the 2/π contradiction (above). δ-is-outside-EP is REFUTED (cc2df87).

## THE FALSIFIER — the named next action (SWEEP_RECONCILIATION §6)

**Re-run the passive-kernel joint-CSP with BOTH N0's medium coupling AND N3's ρ swept on a NESTED-CV grid at
MATCHED selection budget** (inner fold picks K, outer fold scores; no arm pinned by doctrine). Strong nulls:
degree+weight-preserving shuffle (N-B); raw-drive/no-settle ceiling control (N-C); run BOTH the meaning-blind
golden hash AND a similarity-preserving input map (N-D, separation is input-map-bound 0.118 vs 0.538); FSS at
L=8,16,32 testing whether the computational optimum drifts toward 2/π (N-E). **Pre-registered to be able to
lose:** if the structured lattice still loses across seeds AND sizes → the negative is a REAL physics finding;
if they tie → artifact confirmed; if the optimum sits far from 2/π and does not drift → the Edge Law as a
mind-doctrine is FALSIFIED. The only substrate on which "does computation peak near 2/π?" is even askable.

## STANDING ENGINEERING DEFECTS (verified on disk)

1. **The engine's ω-drive is EP-ILLEGAL.** `organism.rs:272` `self.l1.omega[i] = drive[i]` injects the drive
   as a natural frequency (confirmed `kuramoto.rs:89`). The ω-tilt energy is unbounded-below and multivalued
   on the torus, so EP's Gibbs premise fails — **the engine has been running an EP-illegal input channel.**
   Only the phase-clamp/Zeeman ear (Zeeman.lean) is proven bounded-below + EP-clean. Smoke: the ω-settle
   discards separation the clamp keeps (0.1875 vs 0.4375). Real liability of the *deployed* engine; the
   certified verdicts avoid it by running on the clean clamp channel. **Port the clamp channel to the engine.**
2. **The golden-ratio hash is meaning-blind BY DESIGN.** `encoding.rs:3-4`: "maximally separates consecutive
   token IDs" — a pure function of token_id; separation is input-map-bound (0.118 vs 0.538 similarity-map).
3. **[RESOLVED — do NOT re-file] Mouth.lean's δ-outside-EP claim is GONE.** cc2df87 REFUTED it; `Mouth.lean:
   20-27` and node :169 now carry the CORRECTION inline (both J and δ EP-trainable, citing ERRATA E5). The
   task brief that said this "still stands" is stale — verified corrected on disk this session.

## NEXT ACTIONS (ranked)

1. **P0 — THE FALSIFIER** (§ above): the symmetric nested-CV sweep on a 2D-XY FSS lattice. Resolves the
   DOMINANT root cause (#1 methodology) AND the keystone premise (Edge Law) in one shot. Highest leverage.
2. **P0 — add the random-medium null to `binding_by_relaxation.py`** and re-fire; it is the program's only
   positive and has never faced the control that inverted passive-kernel.
3. **P1 — commit referee transcripts + abort logs as first-class artifacts** (E7): the post-abort recovery
   is the one place the discipline was exploited; a referee that cannot return FATAL must be re-prompted.
4. **P1 — port the EP-clean clamp channel to the engine** (retire the ω-drive at organism.rs:272).
5. **P1 — keystones (physics sector, separate program):** close [A-SHARP]/[B-SHARP] (the [V-JUMP] residue);
   z=4 DYNAMICAL SELECTION (structural floors PROVEN; realizability = named hypothesis).

## SESSION PROTOCOL — read at start, run at end

**ON START:** read AGENT.md, then this file top-to-bottom (the warning block FIRST). Do not load the corpus.
**ON CLOSE (not optional):** update this file IN PLACE (bump Last-updated + HEAD; re-rank). foundation/ is a
NESTED git repo — never `git add` from the parent; the orchestrator commits (no commits, no lake, no verdict
firing from here). Verify before you write: every cited file exists, every number RUN not remembered.
**INTEGRITY SCAR:** an instance once FABRICATED citations here. Verify file contents before attributing —
never cite what you have not read. This session re-read every load-bearing citation on disk before writing.
