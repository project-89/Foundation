# TRIAGE BRIEF — 2026-07-20/21 CAMPAIGN (PROPOSED)

**This is a PROPOSED referee triage brief. It is DOCUMENTATION ONLY.** It mutates no
state: it creates no scientific packets, no events, no claims, and no rung promotions, and it
touches nothing in the repo except this one file on a documentation-only branch off the accepted
Lean junction (`f7ce34c`). Part A records results that are ALREADY machine-checked in the
foundation Lean kernel and are NOT up for empirical adjudication. **Every finding in Part B is
DEV-TIER and remains dev-tier pending a fresh FATAL-capable referee pass** — nothing here promotes
any empirical verdict. The brief exists to give that referee a triaged map: what is kernel-proven
vs. empirical, and among the empirical findings which SURVIVE, which are VOID, and which REQUIRE
RE-MEASUREMENT after the four instrument bugs caught during the campaign.

Provenance discipline: this program carries a fabricated-citation scar. Every commit cited below
was verified to exist and to carry the stated subject line (`git cat-file -t` + `git log -1` in the
compression worktree `exp/EXP-LT-217-fable-geometric-transfer`, HEAD `4221b4c7`); the kernel section
is drawn from `foundation/docs/LEAN_PORT_2026-07-21.md` and the campaign memory ledger. Claims are
attributed only to sources actually read.

---

## PART A — KERNEL-PROVEN (machine-checked, NOT empirical)

Source: `foundation/docs/LEAN_PORT_2026-07-21.md`. Branch `lean/fable-first-wave-2026-07-21` (off
`codex/fable-foundation-junction-v2` @ `5294f7db`), HEAD `f7ce34cd` = the junction this brief
branches from. `lake build` → 8550 jobs, zero errors, zero sorries. `#print axioms` on all 31
declarations across the 7 nodes prints exactly **`[propext, Classical.choice, Quot.sound]`** — the
blessed three, no `sorryAx`. Meets `NodeKind.proven`.

**These seven nodes are already validated. They are NOT dev-tier and are NOT subject to empirical
adjudication.** The referee task for Part A is narrow and structural: **for each node, confirm the
proof binds the LOAD-BEARING step and not a labelled triviality trap.** A Lean proof of a node's
algebraic core is NOT a promotion of the empirical verdict that motivated it (see Part B).

| # | Node | Load-bearing step (referee's check target) | Certifies the algebraic core of |
|---|------|--------------------------------------------|--------------------------------|
| 1 | `PlaquetteCurvature` | `plaquette_so3`'s **`J_z ≠ 0` conjunct** — bracket genuinely non-degenerate (trap: a ZERO bracket is also bilinear) | SU(2)/SO(3) curvature multiplier: "addition=flat holonomy, multiplication=curvature" (LMH_PLAQUETTE_MULTIPLIER) |
| 2 | `CharacterLattice` | `no_variable_angle_product` — the **IMPOSSIBILITY (lift-dependence)** direction; the trivial converse `exp(ψ₁+ψ₂)=exp ψ₁·exp ψ₂` must NOT stand in for it | The character-lattice ℤ^K boundary: substrate is an abelian-group calculator, not a ring (LMH_BOND_ALGEBRA §2) |
| 3 | `MatrixBond` | `matrixBond_reciprocal` — **energy-symmetry ONLY** (`Re Tr(UᵢᴴRᵢⱼUⱼ)` symmetric given `Rⱼᵢ=Rᵢⱼᴴ`); does NOT claim ⇒ gradient flow | Fixed SU(2)-connection bond program is EP-class installable (P5) |
| 4 | `BondTwistAlgebra` | **`twistedTwist_active`** (twisted energy genuinely differs from untwisted on a symmetric-J/antisymmetric-Δ witness), NOT `twistedBondEnergy_summand_symm` (the labelled reciprocity trap). `twistedWeight_inert` routes through frozen `kuramotoEnergy_antisym_eq_zero` — a live dependency edge, verified | Data/control separation: directed content flows on the twist/current channel through symmetric energy (LMH_BOND_ALGEBRA §1) |
| 5 | `NullBroadcast` | `symUpdate_broadcast_null` = the **ZERO projection** (no smallness/genericity hypothesis); non-vacuity witness `symUpdate_differenced_active`; `eligibility_antisym` **DERIVED** from the leaky recursion, not assumed; `symPart` is the frozen `Cancellation.symPart`, imported not redefined | The trace-law NEGATIVE-1: scalar/dopamine global reward is EXACTLY null on symmetric couplings; error must arrive DIFFERENCED across the bond (TRACE_LAW) |
| 6 | `GduPrecondition` | `transitionForm_symm_of_energy` via Mathlib `second_derivative_symmetric` (**Clairaut on the energy Φ**), NOT the labelled trap `transitionMatrix_isSymm` (propagates an *assumed* symmetry) | The GDU precondition: settle Jacobian I−ηH symmetric ⇒ finite-horizon EP is well-posed (FHEP) |
| 7 | `BondQuadrature` (**N-QUAD**) | **`twist_eq_neg_force`** — the bond identity **∂H/∂φ = −∂H/∂θᵢ** (twist = −force), stated over arbitrary derivative values pinned by uniqueness so it CANNOT be satisfied vacuously. Trap: `quadrature_unit_phasor` (Re/Im of e^{iD} = `Complex.exp_mul_I` repackaged). `quadrature_amplitude_asymmetry` records that ∂/∂K is amplitude-blind while ∂/∂φ carries K — so the honest object is the UNIT phasor | The quadrature theorem's core (QUADRATURE_CONJECTURE) |

### N-QUAD boundary — DO NOT OVERSTATE (critical)

What N-QUAD certifies is a **RELATED-CURRENT-CHANNEL** statement, NOT literal equality of the trace
law's force-sensitivity and the twist derivative.

- **Proven identity:** `twist_eq_neg_force` — `∂H/∂φ = −∂H/∂θᵢ` (twist = −force), exact, per bond,
  at the leading harmonic.
- **What this licenses:** it licenses *reading* the trace law's drive — a sensitivity of the settle
  FORCE `∇_θ H` along the coupling — as riding **the same current channel** `∂H/∂φ`. The two are a
  priori DISTINCT objects.
- **What is NOT proven:** it is NOT proven that the trace sensitivity **literally equals** the twist
  derivative. They coincide *as channels* through this identity; the trace's `sin` term is `∂g/∂S`
  (velocity-sensitivity of the settle force), and its coincidence with the twist channel is exactly
  what the identity mediates — not a bare equality.
- **Referee note / ledger correction:** any ledger or doc phrasing that reads N-QUAD as "the twist
  derivative EQUALS the trace sensitivity" overstates it. Correct phrasing: **twist = −force is the
  proven identity; the trace law's force-sensitivity RIDES the same current channel.** Honest scope:
  exact PER BOND, LEADING HARMONIC only, UNIT phasor (not amplitude-weighted).

### Rejected-as-theorem / Mathlib-blocked frontier — NOT census-eligible

The following are named-out in the port and must NOT be treated as pending kernel nodes:

- **H-STRUCT — REJECTED as a theorem.** It is an empirical, rig-specific verdict; formalizing it
  would fabricate rigor (`LEARNING_LAW_LEAN_INTAKE_2026-07-20.md`, the right call).
- **#1b** full Pontryagin classification (`PontryaginDual Circle ≃ ℤ` does not exist in pinned Mathlib).
- **#4 / #4′** ContentKFlow (flat + sphere gradient forms).
- **#5b** matrix-manifold gradient flow (no Riemannian-gradient API on matrix manifolds).
- **#6.1** counter-machine sufficiency.
- **#6.2** BCH remainder bound.
- **Learning-law (B)** equality-of-factorizations (algebraic core only tractable; analytic version project-tier).
- **Learning-law (D2)** trace-truncation bound.

---

## PART B — EMPIRICAL DEV-TIER, TRIAGED

**All of Part B is dev-tier pending referee.** Each verdict is classified against the four caught
instrument bugs (Part C):

- **SURVIVES** — rests on oracle / native reads or paired controls unaffected by the caught bugs.
- **VOID** — rests on a caught-bug instrument and flips or is uninterpretable.
- **REQUIRES-REMEASUREMENT** — plausibly affected, not yet re-run.

Repo: all commits below are in the compression worktree branch `exp/EXP-LT-217-fable-geometric-transfer`
(HEAD `4221b4c7`); the docs are under `.../coherence-lattice-compression/docs/analysis/`. All 36
hashes were verified present with matching subject lines.

### B.1 — Learning-law / substrate arc

| Verdict | Commit | Class | One-line reason |
|---------|--------|-------|-----------------|
| Winding-trainability (EQUILIBRIUM-BORNE; write-stiff, write-by-drive) | `479eaeb0` | SURVIVES | Native holonomy read + ridge-holdout 1.000; bit-identical clean-room re-run; drift() sign bug caught+disclosed |
| N2 spine (H4 winding PASS 0.950; ANALOG-PATH-OPEN) | `ee495530` | SURVIVES | `n2_spine.py` reads by cosine-argmax reconstruction — no mouth/ridge/ep_grad in the rig (ridge audit explicitly cleared it) |
| FHEP = PARTIAL (stay-at-solution HOLD 3/3) | `ea37c80c` | SURVIVES | Gradcheck cos=1.0000 (sign-flag bug found+disclosed); HOLD is an oracle read |
| Trace law (G2 HOLD 3/3 at 34% alignment; NULL-BROADCAST) | `af68f245` | SURVIVES | Sign-audit confirmed the trace arc byte-clean; gradcheck present; NULL-BROADCAST is now kernel-proven (Node 5) |
| Learn-from-random SOLVED (BPTT parity from random) | `e4722d5b` | SURVIVES | Preconditioning finding on right-objective laws; explicitly NOT eqEP's 0.20; readout via oracle-convention mouth |
| LS-mouth learner (fully legal stack at BPTT parity) | `7abfc612` | SURVIVES | This IS the certified fix — legality caveat discharged, no illegal component anywhere |
| Readout-conditioning (gap SOLVED, H-COND REFUTED) | `27f2e0e6` | SURVIVES | Certified least-squares mouth; the source of Instrument Rule 1 (the ridge break is the defect this doc fixes) |
| Two-variable substrate (gated register escapes the frontier; FIRST content-dependent write) | `bf941102` | SURVIVES | Cosine-argmax reconstruction reads; held 0.75 vs no-hold 0.000 paired control |
| Factorized substrate (m^F capacity exponent, slope=log m exact) | `552c28fd` | SURVIVES | Round-trip fidelity 1.000 + native winding read; flat single-ring control |
| Fast/slow scaling (escape carries to 4×; span=4; gate×addressing composes) | `12e0396c` | SURVIVES | Bit-identical register independence; paired shared-sum control collapses to 0/R |
| Imagination (composition 0.000/936; deform-persists 0/16) | `2c6765a4` | SURVIVES | Clean negative vs random-cue floor; new basins evaporate on K-restore |
| Basin-creation (REFUTED for uniform pair-local class; persist⊥retention) | `d8b66318` | SURVIVES | NO-HOLD control OUTPERFORMS held arms — the load-bearing paired control |
| Selective-plasticity (stability-plasticity dilemma IRREDUCIBLE in pair-local class) | `54a8636f` | SURVIVES | FRONTIER-DISJOINT across uniform/sparse/Fisher/Fiedler; paired no-hold |
| GIT transfer (REAL but GAUGE-RELATIVE, 110–128% of recipient ceiling) | `681e0f05` | SURVIVES | Under-determination installed (A,B land 1.55 rad apart); held-out cue-hidden reconstruction scoring; naive-copy floor held |
| Chart-recovery (PARTIAL; site-level OPAQUE, active=passive) | `cf63e1f8` | SURVIVES | Site-recovery ~chance for every method; rig imports `git_transfer.py` verbatim |
| Quadrature theorem (all 4 predictions PASS; corollary of proven structure) | `5a9caf0c` | SURVIVES | Derivative identities exact ~1e-9; this is the empirical companion to kernel Node 7 (N-QUAD) |
| Quadrature→2/π = NO MECHANISM | `514375cf` | SURVIVES | Clean negative; all hooks rejected; essential-singularity forecloses the whole analytic-local class; K_BKT stays imported |

### B.2 — Fold / retrieval arc (fold-trigger instrument)

| Verdict | Commit | Class | One-line reason |
|---------|--------|-------|-----------------|
| Retrieval-sector feasibility (unfold inert for semantic; in-context restore works; persistence 10/12) | `a87fc8d8` | SURVIVES | E2 unfold no-op, E3 cold-restart persistence, and the −rea bombshell (spiral, not erasure) do not depend on the trigger metric |
| Fold head-bias root-caused; content addressing = NULL | `d425d0da` | SURVIVES | This IS the corrective/catcher: uncontaminated randomised-placement measurement is the first valid one and is NEGATIVE. Runtime/throughput + index-unfold 36/36 survive; the ADDRESSING and ARM-TABLE claims it names are VOID (see B.4) |
| V12 layer-signal replication (layer-5 dead-but-loud; strongest layer 23) | `0d52c123` | SURVIVES | Deployment-artifact replication of the dead-but-loud structure with deranged null + 4000-boot CI; diagnostic-only, defaults re-verified unchanged |
| Coherence↔layer link (dead-but-loud = query coupling to the ordered common key-mode) | `0b21d748` | SURVIVES | Mechanism claim (n=3 layers, effect large+clean); ties the fold defect to the quadrature blind spot in a shipped transformer |
| Retained-key signal (E2B: signal exists, MAX-OVER-LAYERS metric wrong) | `19822da6` | REQUIRES-REMEASUREMENT | Verdict is on **E2B, not v12**; positional prior runs recency here vs primacy on v12 — the layer-4 null must be re-measured on v12 before any C++ index change (author's own flag) |

### B.3 — Self-supervised / N2-objective arc

| Verdict | Commit | Class | One-line reason |
|---------|--------|-------|-----------------|
| Self-prediction (naive self-prediction fails; "representational collapse") | `36b40d60` | VOID | Rests on the sign-inverted three-factor rig (SIGN_AUDIT `093b3d5a`): the teaching signal ASCENDED the loss — "rig defect, uninformative", NOT "self-prediction doesn't work". Superseded by V2 |
| Anti-collapse (clean negative twice over) | `3be1c2b2` | VOID | Same sign-inverted rig; the decorrelation-floor arms are uninterpretable under the ascent bug (SIGN_AUDIT names self_prediction + anti_collapse as the ONLY two affected) |
| Target-information (EMPTY-TARGET diagnosis FALSIFIED; free-run target decodes 0.990) | `41db12ca` | SURVIVES | Measurement only, NO learning rule → not touched by the sign bug; supervised decoder confounds only the successor post-hoc, disclosed |
| Rule-capacity (constraints info-preserving; "decodable but not learnable") | `160ee86d` | VOID | Structural claim OVERTURNED by V2 ceiling sweep (budget artifact of one grid point, exactly its own caveat). Its M2 cos=−0.90 sign measurement stands (verified vs BPTT to 5 digits) — see superseded chain below |
| Sign-audit (H-LOCAL; the LMH/trace arc is CLEAN; nothing retracted there) | `093b3d5a` | SURVIVES | The corrective: decisive re-run flips the self-prediction rig −0.90 → +0.97; source of Instrument Rule 3 |
| Self-prediction V2 (corrected sign; exact gradient DOES learn the target 2/3) | `43ed3013` | REQUIRES-REMEASUREMENT | Gradcheck + sign fix survive, but the **0.286 headline and the absolute bar are retracted by PROBE_VALIDITY** (`4221b4c7`); real effect ≈ +0.08–0.10, 3/6 not 2/3 |
| Nondegenerate objective (masking decollapses but buys nothing; collapse taxonomy) | `1089b6df` | REQUIRES-REMEASUREMENT | The core negative strengthens, but its P1-probe-based claims are probe-affected: "decollapse ⊥ gain anti-correlated" WEAKENED to a hypothesis and A1_mask 1/3 VOIDED by PROBE_VALIDITY |
| Probe-validity (concentration confound REFUTED; absolute P1 null was WRONG) | `4221b4c7` | SURVIVES | The corrective: exact-zero concentration test + the discovery that untrained seeds hit the "headline"; source of Instrument Rule 4 |

### B.4 — Fold-instrument / substrate audits & designs

| Verdict | Commit | Class | One-line reason |
|---------|--------|-------|-----------------|
| Ridge-read audit (damage is NARROW; H-STRUCT survives on its oracle leg) | `cc832f9f` | SURVIVES | The corrective for Instrument Rule 1; it explicitly marks 5 foundation anchors for re-measurement (below) |
| Gated-register impact audit (TWO_VARIABLE ripples; broad unification REFUSED) | `1ab710ee` | SURVIVES | Audit; N2/steering WEAKENED (over-claim exposed), FACTORIZED/quarantine STRENGTHENED — a re-scoping, not a new measurement |
| Targeted-CLR Phase-4 = NULL (no λ passes; PROVENANCE FAIL) | `a267dc4f` | SURVIVES | Null verdict; caveat: PPL numbers are the GGUF/llama-perplexity harness, inter-arm only, NOT comparable to the frozen HF 54.27 anchor |
| Tail-anchor (waterbed REFUTED+REVERSED; ship pinned-cal λ=0) | `8c98c130` | SURVIVES | Byte-identical pinned calibration across arms; hand-read overturned the automated scorer (which ranked the confabulating arm cleaner) |
| Knowledge-loss attribution (v12 damage artifact-real + deterministic; "calibration lottery") | `6bc6b9f9` | SURVIVES | Temp-0 verbatim reproduction; independently replicated by a digest fork |
| Gauge-commons design (five axioms; minimal prototype spec) | `dc159ce8` | SURVIVES | DESIGN doc, dev-tier; open items flagged not asserted (site-level chart sufficiency; quarantine preregistered-not-demonstrated) |

### B.5 — REQUIRES-REMEASUREMENT: the 5 ridge-read anchors (from RIDGE_READ_AUDIT `cc832f9f`)

The audit re-measured what it could and marked these as needing re-measurement, NOT overturned
(discipline: nothing overturned without re-measurement):

- **V4-RING-LEARNER-FAIL — the `0.200` number** (foundation): the verdict SURVIVES on its `0.389`
  oracle leg, but the ridge citation must MOVE off the 0.200 figure.
- **ROUTING-FAILS** (routing anchors, ridge 0.148): NEEDS RE-MEASUREMENT.
- **LM-HELLO-V2** (`0.326` single-class collapse): NEEDS RE-MEASUREMENT, high suspicion.
- Plus the self-prediction arc's probe-affected items (SELF_PREDICTION_V2 `43ed3013`,
  NONDEGENERATE `1089b6df`) already listed in B.3.

### B.6 — SUPERSEDED-SAME-DAY chain (do NOT adjudicate a corpse)

A referee should NOT independently re-adjudicate the following — they were overturned/retracted by a
later same-day result:

1. **`self_prediction` (36b40d60) → `self_prediction_v2` (43ed3013).** The sign bug made the naive
   rig ASCEND the loss; V2 re-ran with the corrected sign. Both keep a FAIL, but V2's is the clean,
   specific one; the original's "representational collapse" reading is superseded.
2. **`rule_capacity` (160ee86d) structural claim "decodable but NOT learnable into the couplings" —
   OVERTURNED** by V2's ceiling sweep, which showed the exact gradient DOES learn the target at
   low-lr/long-horizon (a budget artifact of one grid point). Its cos=−0.90 sign MEASUREMENT stands.
3. **The `0.286` figure (V2 headline) — RETRACTED** by PROBE_VALIDITY (`4221b4c7`): the no-learning
   null was wrong (3/10 untrained seeds hit ≥0.286), the absolute P1 bar is retired, and the real
   effect is ≈ +0.08–0.10.

---

## PART C — THE FOUR STANDING INSTRUMENT RULES (from the four caught bugs)

These are the methodological rules the campaign's four caught instrument bugs generated. They frame
what a referee should demand of any future rig — and they are why several Part B items are VOID or
REQUIRE-REMEASUREMENT rather than accepted.

1. **Ridge / EP-covariance readout under-reads competence — use the certified LS mouth (`fit_ls`).**
   The incumbent EP-covariance ("ridge") mouth was optimising the WRONG loss and under-read
   competence by up to ~0.65; a certified least-squares mouth on identical features reads +0.51
   higher and recovers 78–89% of the illegal oracle ceiling. **"Ridge" names TWO objects in this
   corpus — the plain-least-squares kind is the FIX, not the defect.** Any rig judged "NOT LEARNING"
   on a ridge read deserves re-examination.
   *Bug/source:* READOUT_CONDITIONING `27f2e0e6`, LS_MOUTH_LEARNING `7abfc612`, audited by
   RIDGE_READ_AUDIT `cc832f9f`.

2. **Attention-sink / dead-but-loud layers corrupt max-over-layer argmax — contrast per-layer before
   argmax, and randomise fact placement.** A single unguarded attention-sink row (and dead-but-loud
   layers whose raw cosines OUTBID the layers that actually carry content) made the fold trigger a
   query-independent positional attractor. Content-based fact addressing has NEVER been demonstrated
   on this stack; the first uncontaminated (randomised-placement) measurement is NEGATIVE. Fixes:
   per-layer contrast before cross-layer argmax; randomise fact placement (positional confound).
   *Bug/source:* FOLD_HEAD_BIAS `d425d0da`, V12_LAYER_SIGNAL `0d52c123`, MEMORY_DISCRIMINATION.

3. **Three-factor rigs MUST assert `cos(update, exact autograd/FD gradient) > 0` and abort loudly.**
   The self-prediction rig improvised a teaching signal from the phase error and got the sign
   inverted (used raw error, not −sin(err)/N) — so the "learning" rule ASCENDED the loss (cos=−0.90).
   The LMH rigs each carried a cos-vs-autograd assertion and were clean; the self-prediction family
   carried NONE. **A cos-vs-autograd gradcheck assertion (hard abort) is mandatory for any
   three-factor rig.**
   *Bug/source:* SIGN_AUDIT `093b3d5a`; affected SELF_PREDICTION `36b40d60` + ANTI_COLLAPSE `3be1c2b2` (only).

4. **NO absolute B/K bars — pair every probe against BOTH shuffled AND same-seed no-learning, ≥6
   seeds, whitened scoring.** The published no-learning null was simply wrong: with no learning at
   all, P1 = 0.175 ± 0.081 over 10 seeds, and 3/10 untrained seeds scored ≥ the headline 0.286 — the
   published seeds were, by luck, the three lowest-baseline seeds. Retire the absolute bar; require
   `learn ≥ shuffle+δ` AND `learn ≥ same-seed-no-learning+δ`, ≥6 seeds, report pfrac/const with every
   P1, headline on WHITENED P1.
   *Bug/source:* PROBE_VALIDITY `4221b4c7`; strengthens every FAIL in the self-prediction arc, VOIDs
   the `0.286` figure and A1_mask 1/3.

---

## TRIAGE COUNTS (Part B)

- **SURVIVES: 30**
- **VOID: 3** — self_prediction (`36b40d60`), anti_collapse (`3be1c2b2`), rule_capacity structural
  claim (`160ee86d`, sign measurement excepted).
- **REQUIRES-REMEASUREMENT: 3** — retained_key_signal on v12 (`19822da6`), self_prediction_v2
  (`43ed3013`), nondegenerate_objective probe-affected claims (`1089b6df`); plus the 3 foundation
  ridge-read anchors of B.5 (V4-RING number, ROUTING-FAILS, LM-HELLO-V2), which are foundation-side,
  not among the 36 compression commits.

*All 36 cited commits verified present with matching subject lines. No citation failed to resolve.*
