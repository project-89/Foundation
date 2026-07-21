# FRESH-CONTEXT REFEREE — LM-HELLO v3 (read-the-flux + memory-substrate) + the v4 synthesis mandate

**Date:** 2026-07-19 · **Role:** adversarial fresh-context referee, no part in the reviewed work,
empowered to return FATAL. · **Scope (Part 1):** the `LM-HELLO-V3` packet — prereg
`docs/LM_HELLO_V3_PREREG_2026-07-18.md`; rig `experiments/lm_hello/lm_hello_v3.py` +
`lm_hello_v3_results_dev.json` + `lm_hello_v3_calib*.json` + `depth60_grid.json` + `gradcheck_*.json` +
`randk_control.json` + `dev_v3_run{1,2,3}*` forensic artifacts; packet `program/packets/LM-HELLO-V3.json`
and its two events; the STATE.md `LM-HELLO-V3` thread. Context read: the v1 referee
`docs/REFEREE_LM_HELLO_2026-07-18.md` (R1–R7) and `docs/LM_HELLO_V2_PREREG_2026-07-18.md`. Commits
`76f44f0`/`0b9eb6e`/`0be7365`/`b2ff811` (+ `e9a13c4`). · **Scope (Part 2):** mine the certified layer +
living-mind corpus + cross-repo receivability line for what bears on the trilemma and the proposed v4
instrument/learner split. · This report emits **NO frozen token**, changes **no STATE.md verdict**, edits
no reviewed file (referee/author separation). Every file:line cited was opened and read this session.

**Bottom line up front.** Reproduction is **bit-exact** on everything checked, including a from-scratch
(no-checkpoint) reproduction of the dev arms and the load-bearing K-gradcheck@config (0.649). All seven
v1 repairs R1–R7 are genuinely inherited and live. The rig emits the correct machine token
(`V3-COLLAPSE`), holds the frozen verdict, and discloses its whole instrument-iteration trail — this is
scrupulous negative-result practice; it manufactures **no false positive**. **But the central
INTERPRETATION mis-localizes the failure.** The prereg reads `V3-COLLAPSE` as *substrate* drift-fragility
("the flux competence lives in a narrow K-neighborhood … the reservoir competence is knife-edge FRAGILE
to any K motion"). A control the author did **not** run — an **oracle readout on the arms' own drifted
K** — refutes that reading: at the full/shuffle/randk arms' final drifted couplings the flux features are
still **fully decodable** (oracle **1.000 / 1.000 / 0.993**, vs 0.993 at init), while the EP-legal
delta-rule readout collapses to 0.350. The collapse is a **readout-side** pathology (the delta-rule mouth
under frozen epoch-0 standardization, co-trained against a moving K), not loss of substrate competence.
Verdict: **SOUND-WITH-REPAIRS** — token and discipline sound; the localization narrative and one leg of
the trilemma need repair (re-attribute to the readout; add the oracle-on-drifted-K control). The trilemma
is a defensible summary only after that repair; the data admit a sharper reading (§Part 1.c).

---

# PART 1 — REFEREE

## (a) Reproduction — EXACT

All reruns with `../../../.venv/bin/python` from the rig dir; committed JSONs backed up first, reruns
diffed. A standalone referee harness (`scratchpad/ref_diag.py`, imports the rig read-only) rebuilt the dev
config **from scratch (no checkpoints)** for the arms + the two load-bearing calibration numbers.

| Quantity | Reported (prereg §8/§13 / JSON) | Reran | Match |
|---|---|---|---|
| smoke: mouth gradcheck | cos 1.000000, resid 1.43e-11, null 1.1e-18 | identical | ✓ (PROVEN-exact survives) |
| smoke: ring-branch selftest | pass, branches [-1,0,1] | identical | ✓ |
| smoke: K gradcheck (smoke cfg) | cos_mean 0.800 | 0.800 | ✓ |
| smoke: reachability | 8/8 PASS | 8/8 | ✓ |
| smoke: arm means | 0.450 / 0.200 / 0.450 | identical | ✓ |
| **K gradcheck @ CONFIG (g=1, settle 60)** | 0.649 `[.846,.522,.826,.380,.663,.658]` | **0.649, identical 6 vals** | ✓ (R6 satisfied) |
| **reservoir ORACLE on K_random** | 0.993 | **0.9933** | ✓ |
| **full** (seed 0, from scratch) | 0.350, pred_max 1.0, collapsed | **0.350, pred_max 1.0** | ✓ |
| **frozen_k** (seed 0) | 0.657 | **0.6567** | ✓ |
| **shuffle** (seed 0) | 0.350, collapsed | **0.350** | ✓ |
| **randk** (seed 0) | 0.350, collapsed | **0.350** | ✓ |
| dev arm means (3 seeds, committed JSON) | full 0.350 / frozen_k 0.646 / shuffle 0.350 | (seed 0 matches; JSON internally consistent) | ✓ |
| BPTT ceiling (2 seeds) | 0.712 `[.993,.430]` | (committed JSON; not re-trained — see (b)) | — |

**Calibration-history consistency (spot-checked, no fabrication found).** The one apparent conflict —
`lm_hello_v3_calib.json` records `selected_cell = C3_g2_latch0` (settle 20, K-gradcheck 0.219 FAIL) while
the frozen config is **g=1, settle 60, K-gradcheck 0.649 PASS** — is a **superseded round-2 artifact**, not
a contradiction. `depth60_grid.json` (round 2b, settle 60) re-measures the feasible latch-off cells and
`C3_g1_latch0` has the larger reservoir room (0.0 vs g2's −0.11); the restated selection rule
(`calibrate_cmd:1201-1208`, "feasibility → max reservoir room → max g") picks it, and
`gradcheck_g1latch0.json`/`gradcheck_depth.json["60"]` give 0.649/0.657 there. The whole 10→20→60
settle-deepening and the feature-family swap are disclosed as D-V3-10(i–v) and every intermediate JSON is
on disk. Citations `ep_vehicle.py:273-283` (ep_window), `FiniteTempEP.lean:206`, `CycleWinding.lean:128/209`
were opened and are correct. **No fabricated citation found.**

## (b) Attacks on the method

**R1–R7 are all genuinely implemented** (not merely claimed): R1 `_balanced_lut`
(`lm_hello_v3.py:108-122`); R2 `majority_class_rate:144` + majority anchor + the imbalance-proof gate; R3
collapse guard `summarize:1113-1125` (`pred_max>0.85` on ≥½ seeds); R4 `feasible = bptt≥majority+0.15`
(`:1194`, adjudicate `:948` uses **majority**, not chance); R5 `floor = max(majority,pooled)` (`:1296`);
R6 `gradcheck_k_v3` **run at the dev config** and reported honestly (0.649, not the smoke 0.800/0.92); R7
the dev readout emits the machine token and holds the frozen verdict. This is a real, creditable repair of
the v1 degeneracy the first referee found.

**The windowed nudge / DERIVED-approximate label — HONEST, and matches the certified scope.**
`FiniteTempEP.lean` (read in full) certifies `∂_K⟨L⟩_free = β·Cov_free(L,∂_K u)` for **one** symmetric
in-energy coupling's **single** Gibbs equilibrium (`finiteTempEP:206`; continuum/Langevin and T=0 envelope
are explicitly *carried, not proven*, lines 47–57). So the per-window contrast is a legitimate per-window
application; the **window-sum across the carried state is genuinely out of scope** — exactly the T1 (carry
credit) truncation the prereg labels DERIVED-approximate and measures by gradcheck (0.649). At g=1 the
carry spans a single filler window, so T1 is mild, consistent with cos 0.649. **The DERIVED-approximate
label is honest and correctly scoped.** T1/T3 are **not fatal to this verdict** because the collapse is
readout-side and upstream of credit quality (§c) — but they would bind for any genuine learning *positive*,
and the prereg says so.

**The BPTT `[.993,.430]` bimodality — a real weakness in the "feasible" leg.** BPTT is trained on
`seeds[:2]` (`dev_cmd:1324`); seed 1 (0.430) is **below** the feasibility bar (majority+0.15 = 0.530), so
exact-gradient BPTT clears the gate on only **1 of 2** seeds and the gate passes on the **mean** 0.712.
Feasibility is better witnessed by the **reservoir oracle (0.993, reproduced)** — a static logistic readout
on frozen-K flux solves the task — than by the unstable BPTT training. The bimodality is not evidence of
infeasibility; it is another symptom of the readout/optimization instability that §c pins down.

**The trust-region / sd-floor / standardization POST-RUN fixes — do NOT change the reported numbers, but
they patch the wrong layer.** Run 1 (raw features) collapsed; run 2 (feat_std → 7078) exploded; the fixes
(frozen epoch-0 standardization `:638-642`; dead-feature sd-floor `:640`; per-epoch trust region
`KSTEP_CAP·‖K_random‖_F`, `:346,664-672`; nudge clip `:571`) stabilized runs 3 (cap 0.02) and 4 (cap 0.005),
which the prereg reports as "STABLE and IDENTICAL in pattern." Reproduced: full/shuffle collapse to 0.350
regardless, frozen_k (no K-drift) is unaffected. **So the fixes do not manufacture the collapse.** But note
(§c) they are all **readout-side** band-aids, and the residual collapse is precisely a readout-side failure
they do not touch — the frozen epoch-0 standardization co-trained against a drifting K is itself part of the
pathology.

**The latch-probe drop — SOUND, and physically expected.** `CycleWinding.lean` (read in full) proves the
C9(w=2) ring has exactly four winding branches {−1,0,1,2}, each a positive-curvature basin separated by an
**isolation barrier** (`c9StrictBranches:128`, `c9Principal_cos_pos_iff_mem:209`, the radius-r barrier
lemma). A winding number is a **topologically protected integer sector**; flipping it needs a coordinated
global phase slip, which a **local** per-site Zeeman pulse (κ_w ≤ 6) cannot supply — so 0 flips / MI 0.000
is the *predicted* outcome, not an instrument failure. Dropping the rings by the pre-registered gate is
correct. **Consequence to record:** v3's second pillar ("give the substrate MEMORY") evaporated pre-arm;
v3 in fact tests only the flux-readout repair with ordinary carried-state memory. Honest and disclosed
(D-V3-10(iv)), but the packet title "give the substrate memory / the first vehicle every measurement
endorses" over-reads what the arms actually exercised.

**The two integrity notes — benign, disclosed in-band, not breaches.** (i) The decision event carries
`session: …-bootstrap` with an explicit `session_note`: the packet-created event must validate before a bus
session can be claimed — a documented chicken-and-egg of the event bus, not a mislabel. (ii)
`e9a13c4` widened `write_scope` from specific files to the `experiments/lm_hello` dir (+ the decision event)
to cover run artifacts written under the handoff lease. Both are lease/bookkeeping items; neither touches a
number, a bar, or a token. Record them; they are not scientific-integrity problems.

## (c) The decisive rerun — the collapse is READOUT-side, not substrate fragility

The prereg's headline mechanism (§13.2–3): "the reservoir's competence is **knife-edge fragile to ANY K
motion** … every training walk of this magnitude … exits the narrow K-neighborhood the flux competence
lives in." The author's own randk control shows *drift collapses the readout* and is *not EP-specific* — a
correct and honestly post-hoc-labeled result. **But it cannot distinguish "the substrate's flux stops
carrying the task" from "the readout stops tracking the substrate."** The missing control does: freeze
nothing about the substrate, take each drift arm's **own final K**, and ask whether an **oracle** readout
(fresh standardization + logistic regression — `reservoir_flux_probe:711-729`) still solves the task.

Reran (`ref_diag.py`, seed 0, dev config; the arms reproduce the committed dev numbers exactly):

| arm | final relative drift ‖K−K₀‖/‖K₀‖ | delta-rule readout (the arm) | **ORACLE on the SAME drifted K** |
|---|---|---|---|
| frozen_k | 0.000 | **0.657** | (0.993 at K₀) |
| full | 0.040 | 0.350 (pred_max 1.0, collapsed) | **1.000** |
| shuffle | 0.043 | 0.350 (collapsed) | **1.000** |
| randk | 0.032 | 0.350 (collapsed) | **0.993** |

**What this shows.** For **every** drift type — certified-EP, pairing-broken, and pure noise — the drifted
substrate's flux features remain **perfectly (≈oracle-1.0) decodable**. The competence does **not** live in
a narrow K-neighborhood: a 4%-drifted K is still oracle-solvable. The collapse is entirely in the **EP-legal
readout pipeline** — the delta-rule mouth (`ep_grad_closed_flat:449`, 15 inner steps/epoch `:646`) trained
under **epoch-0-frozen** standardization (`mu,sd` frozen at the *random* K, `:638-642`) while K moves, then
scored one K-update downstream. `frozen_k` survives (0.657) only because its K never moves, so its
standardization never goes stale.

Two corollaries the prereg's framing misses:

1. **The EP-legal readout is *weak*, independent of drift.** Even on the frozen reservoir the delta-rule
   mouth reaches only **0.657** vs the oracle **0.993** on the identical features — a 0.34 readout gap. So
   the "ROOM DISCLOSURE / no room" argument conflates two different statements. *Oracle*-sufficiency (0.993)
   is real; but the *matched-EP-legal-budget* reservoir is 0.657, and there **was** room (0.657→0.993) for
   something to add. K-learning collapsed instead of climbing, for readout-side reasons — so the existence
   proof was **never actually tested**: the binding constraint is the readout, not the coupling-learning rule.

2. **The correct localization of `V3-COLLAPSE` is: the EP-legal readout pipeline (weak + drift-untracking),
   NOT the substrate.** "Not EP-specific" (randk) is right; "substrate/flux fragile to K-motion" is an
   over-attribution the oracle-on-drifted-K control refutes.

(Minor note: full/shuffle collapse 3/3 at exactly 0.350; randk collapses 2/3 — one seed reaches 0.500
(`randk_control.json`). EP-directed drift is *at least as* collapse-prone as random, consistent with the
"not-better-than-random" reading; it does not rescue the substrate-fragility narrative.)

## (d) Verdict: **SOUND-WITH-REPAIRS**; and the trilemma re-adjudicated

Honest, bit-reproducible, correct machine token, R1–R7 live, frozen verdict held, everything disclosed — so
**not UNSOUND** (no false positive; if anything, an over-conservative negative). But the interpretation
mis-localizes the failure and one leg of the trilemma rests on an untested attribution — so **not SOUND** as
written.

**Is the trilemma ("BPTT-feasible ∧ reservoir-insufficient ∧ drift-robust — not jointly achieved") the
correct summary?** Partly, and only after repair. Re-adjudicated on the evidence:
- **Feasible:** YES (oracle 0.993; BPTT 0.993 when it converges — but seed-brittle 1/2).
- **Reservoir-insufficient:** the leg is ambiguous. At **oracle** level the reservoir is *sufficient* (0.993).
  At the **matched EP-legal-budget** level the reservoir is 0.657 — competent but sub-oracle, i.e. there
  *is* readout headroom. The prereg reads only the oracle level.
- **Drift-robust:** the **substrate is drift-robust** (oracle ≈1.0 at every drifted K); the **readout is
  not**. The prereg attributes the fragility to the substrate.

So the sharper, defensible summary is: **v3's flux repair over-shot into a regime where (i) a frozen random
reservoir's flux is oracle-sufficient AND drift-robust, (ii) the EP-legal delta-rule readout is a weak
decoder (0.657≪0.993) even frozen, and (iii) K-motion of learning magnitude breaks that readout but not the
features. The coupling-learning existence proof was not tested, because the binding constraint is the
readout, not the learning rule.** The author's own §13.5 already gestures at the right fix ("substrates whose
flux read is invariant under K-drift (normalized/gauge-fixed readouts)") — the oracle-on-drifted-K result
shows that fix is *cheaper than implied*: re-standardizing per epoch (what the oracle does) already recovers
competence; a new substrate is not required to reveal it.

### Costed repairs (interpretive + one cheap added control; NOT a bar change, NOT a seed reroll)

| # | Repair | Cost |
|---|---|---|
| V3-R1 | **Add the oracle-on-drifted-K control** to the rig/readout: after each drift arm, score an oracle logistic probe on that arm's final-K features (re-standardized). Report it alongside the arm. It localizes readout-vs-substrate — the single control that separates the two failure modes the randk control conflates. | ~30 lines; 1 run (~5 min) — already prototyped (`ref_diag.py`) |
| V3-R2 | **Re-attribute the interpretation.** Strike "the flux competence lives in a narrow K-neighborhood" / "reservoir competence knife-edge FRAGILE to any K motion" as substrate claims; restate as "the EP-legal delta-rule readout under frozen standardization is fragile to K-drift; the substrate flux is drift-robust (oracle ≈1.0)." Note the 0.657≪0.993 readout gap as a *readout-weakness*, not "no room." | doc edit |
| V3-R3 | **Re-state the trilemma leg** as "reservoir *insufficiency at the matched budget* and *readout*-robustness-to-drift were not jointly achieved" — not "substrate drift-robustness." | doc edit |
| V3-R4 | **Confirm the readout-side diagnosis before any freeze**: re-run the K-arms with a **drift-tracking readout** (per-epoch re-standardization, or read out the final K's features with the readout retrained on the final K). Predicted (from the oracle test): competence returns to ≥ frozen_k. If it does, the frozen ≥5-seed run of *this* vehicle would only re-measure a readout artifact — do not freeze it; pivot per Part 2. | 1 run (~10 min) |
| V3-R5 | **Down-weight "feasible"** to the reservoir-oracle witness (0.993), noting BPTT is feasible on only 1/2 dev seeds. | doc edit |

None of R1–R7 (v1) is undone; the EP machinery, mouth exactness, R1–R7 inheritance, controls architecture,
and adjudicator conservatism are retained. The repair is: run the one control that localizes the collapse,
and stop attributing a readout pathology to the substrate.

---

# PART 2 — THE v4 SYNTHESIS (corpus-mined constraints for instrument/learner separation)

The proposed v4 direction — **frozen lattices as flux sensors; learning relocated to routing/composition
over them; soft writable memory instead of stiff C9 rings** — is checked against the certified layer, the
living-mind corpus, and the cross-repo receivability line. Everything below was read this session.

## Ranked v4 design constraints & insights (with provenance)

**C1 — The only EP-legal place for a LEARNED parameter is inside a symmetric in-energy substrate's own
energy. Directed/routing couplings are forbidden from the settle — FORCED by three certified results.**
- `FiniteTempEP.lean:206` certifies learning only for a symmetric in-energy coupling `u=−H/K`.
- `Cancellation.lean` proves any **antisymmetric (directed) coupling contributes zero energy and zero
  force** (`kuramotoGrad_eq_symPart:178`) — a learned directed router placed *inside* the settle energy is
  **inert** ("−∇H of nothing"). The escape it *forces* (not forbids): routing must be a **non-gradient
  overlay on θ̇ outside ∇H**; a per-site **drive** `d_i(t)` is explicitly *outside the lemma's hypothesis*
  (docstring lines 27–34) and therefore allowed.
- `CONTENT_K_ENERGY_THEORY_2026-07-17.md` §0/§2/§3: EP is licensed on the **symmetric** pair-local content-K
  (trains symmetric per-edge gains `a_ij` and the gating `g`-parameters); **row-softmax routing is NOT a
  gradient flow** (Poincaré: ~11% antisymmetric), and the *only* energy-legal router that still routes is
  the **symmetric-normalized graph-Laplacian** `D^{-1/2}AD^{-1/2}` — "approximately (not exactly) a gradient,
  the best available EP-router candidate."
- **Implication for v4:** "learning relocated to routing/composition" is EP-legal **only if the composition
  layer is itself symmetric-in-energy** (a second symmetric substrate, or symmetric content-gated gains, or
  the symmetric-Laplacian router). If v4 implements learned *directed* attention/routing over the
  instruments, Cancellation makes it inert-in-energy and Poincaré makes it uncertifiable. This is a hard
  gate on the v4 learner's form.

**C2 — The frozen lattice is a GOOD, drift-robust flux sensor — the "instrument" premise is measurement-
endorsed.** v3's own data (this referee's oracle-on-drifted-K, §Part 1.c): the frozen reservoir's flux is
oracle-decodable (0.993) **and stays decodable under 4% K-drift** (oracle ≈1.0). Cross-repo:
`STATIC_VS_LATTICE_2026-07-18.md` — the equilibrium lattice read is **LATTICE-NECESSARY on 3/3 hard cells**
(the nonlinear equilibrium dynamics, not the raw geometry, is the load-bearing correctness read);
`RESERVOIR_CONTROL_2026-07-18.md` — the lattice beats best-of-{3 ESN radii, leaky integrator} by
**+0.077…+0.126 on all 3 cells**, "decisively NOT generic nonlinearity." **Implication:** freeze the
instrument and read it; the sensor is real and specific, not a generic reservoir. *Caveat:* the same
RESERVOIR_CONTROL finds the **criticality axis mixed** (off-critical degradation fires 1/3 cells; where it
peaks it peaks in the deeply-ordered regime, not the controller-held R*≈0.60) — so select instruments for a
bank by **measured task-flux-decodability**, not by a BKT-criticality prior.

**C3 — Prefer LEARNED/critical K-placement for the frozen instrument, but do not keep drifting it.**
`LIVING_MIND_ARCHITECTURE_2026-07-06.md:3031-3055`: a degree-and-weight-preserving K-shuffle (destroying
only learned *placement*) drops CRITICAL **59%→~23%** (3 seeds) — learned placement does real work; and
criticality is **running-sustained, learning-independent** (freezing slow learning is INERT; a static
snapshot in a stripped pass collapses to ORDERED). **Implication:** the instrument bank should be
**frozen-at-a-good-(learned/critical)-placement** lattices, run as a live loop — *held*, not continuously
re-learned. This is the direct kin of v3's K-fragility, correctly localized: destroying/perturbing placement
is what hurts; *holding* a good placement and reading it is safe. It is the empirical case for "freeze the
instrument, learn elsewhere."

**C4 — Replace the topologically-stiff winding latch with a SOFT, drive-writable bistable — but only where
the task needs persistent discrete memory.** `CycleWinding.lean`: winding branches are integer sectors
behind an isolation barrier (unwritable by local drive — confirmed by v3's dead latch probe and the STEER
band-cue-negative family). A usable memory needs a barrier **low enough** to write with a content drive yet
**high enough** to persist g windows — a continuous double-well / Zeeman-biased two-state element, *not* a
winding number. *But* v3's oracle result shows carried-state flux already suffices for easy tasks — so soft
memory is needed only for the harder, reservoir-insufficient tasks (C5).

**C5 — v3's "random reservoir saturates" is TASK-SPECIFIC; a reservoir-INSUFFICIENT regime is already
measured, and it is the binding/joint-relaxation family at intermediate K.** `BINDING-SURVIVES-RESERVOIR`
(verified in `HANDOFF_JUDGMENT_2026-07-06.md:729-730` and `OVERLAY_LEARNING_LAW:53`): on a binding task
(joint-lift), a **structured** medium beats a **random reservoir** by **S−R = +0.1204** (S=+0.1329,
R=+0.0125), 3/3 seeds, lift prefers **K≈0.90 (intermediate)**; *caveat: 3 reservoir draws*. This does **not
contradict** v3 — it **refines** it: v3's gappair-read-through-flux is *easy* (random reservoir
oracle-sufficient), whereas the binding-joint-lift task is a *measured* regime where the random reservoir is
**insufficient and structure adds** — exactly the "reservoir-insufficient" leg v3 could not find, and
exactly what v3 §13.5 asks for.

## Convergence / divergence calls

**CONVERGENCE (load-bearing): the N2 steering-organ hypothesis IS the instrument/learner split — and the
certified layer proves it is the ONLY EP-legal realization.** `OVERLAY_LEARNING_LAW_2026-07-10.md` §5–§6
(read in full): §5 proves there is **no EP certificate for a directed out-of-energy `K_succ`** — "no
free/nudge equilibrium contrast on a directed drive." §6 (Michael, 2026-07-10) **relocates** the certified
object: make the overlay a **second oscillator network N2** with its own symmetric energy `H2`; N2's `K2`
learns by the **same certified EP law** (it is symmetric-in-energy *for N2*); N2's **output is a directed
drive on N1 — a fixed wire, not a trained coupling** (needs no certificate); the successor map is N2's
learned attractor landscape; and N2 learns by **self-supervised next-basin prediction** (local TD,
backprop-free). This is the proposed v4 split arriving from a *different direction nine days earlier*, and
C1 shows it is **forced**: FiniteTempEP + Cancellation + CONTENT_K together say the only EP-legal learner is
a symmetric in-energy substrate, and the only legal composition wire is an out-of-energy drive. **Two
independent design lines + three theorems converging on one architecture is a strong "this is the right
frame" signal.** v3 supplies the missing *empirical* leg: learning on the instrument's own K collapses the
readout while the instrument's flux is drift-robust — i.e., *don't* learn on N1; freeze it and put the
learning in N2.
- **The divergence to flag:** v4's phrasing "learning relocated to routing/composition" must not become a
  learned *directed* router over the instruments — that is inert-in-energy (Cancellation) and uncertifiable
  (Poincaré). The convergence holds **only** if the v4 learner is a symmetric substrate (N2's `K2`) or the
  symmetric-Laplacian router, with the composition realized as an out-of-energy **drive**.

**CONVERGENCE/REFINEMENT: binding-structured-reservoir ↔ reservoir-sufficiency — no contradiction; it names
the v4 task.** (C5.) v3's reservoir-sufficiency is a property of the *easy flux-read task*, not of reservoirs
in general; BINDING-SURVIVES-RESERVOIR is the existence-witness that reservoir-insufficient regimes exist in
this exact substrate family. **v4 should adopt a binding/joint-relaxation task at intermediate K as its
vehicle** — the one measured regime where a frozen random sensor is provably insufficient and learned
structure is required.

**Ancillary convergences (each an independent instance of the same pattern).** (i) `STILL-RISING` (decode
along the settle rises 0.116@d0→0.752@d60, still climbing; wave-1) is the same effect v3 rediscovered when
deepening settle 10→60 lifted the K-gradcheck 0.35→0.66 — **v4 instruments should be read at deep settle.**
(ii) `MOUTH-INERT` + `CHANNELS-EQUIVALENT` (wave-1: the readout was noise for five generations; the input
*map* is the stage-1 killer) plus v3's readout-side collapse (§Part 1.c) make **the readout the repeatedly-
confirmed failure locus** — v4 must treat the readout as first-class (drift-tracking, and stronger than a
delta-rule mouth), and must gate the *input map* quality before crediting any substrate.

## The 2–3 sharpest v4 recommendations + cheapest discriminating tests

**V4-Rec-1 (do this first, before building anything): pre-gate the task for the viable band with ZERO
learning.** The whole LM-HELLO arc (v1 degenerate, v2 starved, v3 saturated) failed at *task/vehicle
selection*, not at the learning rule. Before any learner, run two frozen probes on the candidate task:
(a) reservoir-oracle on a **random** medium's flux, and (b) on a **structured/critical** medium's flux. The
existence-proof-viable band is **feasible (oracle-structured high) ∧ reservoir-insufficient
(oracle-random materially below oracle-structured)**. *Cheapest test:* exactly the binding-joint-lift task of
C5 — reuse `binding_by_relaxation` structured-vs-reservoir media; require oracle(structured) − oracle(random)
> margin *before* committing. This is the one pre-registered gate v3 lacked, and it is pure frozen-forward
inference (~minutes).

**V4-Rec-2: freeze the instrument; put every learned parameter in a symmetric second substrate (N2) whose
output drives N1 as an out-of-energy wire.** Forced by C1 (three theorems) and empirically motivated by C2/C3
and v3 (learning on N1's K collapses the readout; N1's flux is drift-robust). *Cheapest discriminating test:*
OVERLAY §6's own head-to-head — **N2-as-oscillator (learning K2 by the certified EP law on next-basin
prediction) vs N2-as-abstract-TD-matrix**, both driving the same frozen N1, scored on trajectory-consistency.
If they tie, the oscillator realization is decorative (say so); if the oscillator wins on
criticality/noise-robustness/generalization, "physics all the way down" earns something. Even cheaper as a
pre-check: **re-run v3's K-arms with a drift-tracking (per-epoch re-standardized) readout** (Part-1 V3-R4) —
predicted to recover ≥ frozen_k competence, confirming the instrument should be frozen and the learning moved
off it.

**V4-Rec-3: if the viable task needs persistent discrete memory, use a soft drive-writable bistable, not a
winding latch — and validate it with the probe that already exists.** Forced by C4 + CycleWinding. *Cheapest
test:* the rig's own `latch_probe` (flip-rate / content-MI / persistence) on a candidate soft element (e.g. a
Zeeman-biased double-well or a slow leaky-integrator DOF) at a write strength that leaves N1's flux intact —
pass iff MI ≥ 0.2 bits AND persistence ≥ 0.5 (the pre-registered rule). This reuses machinery verbatim and is
seconds of compute.

---

*Referee artifacts (bit-exact smoke rerun; from-scratch dev-arm + K-gradcheck@config + oracle-on-drifted-K
reruns; `ref_diag.py` / `ref_diag_out.json`) retained in the session scratchpad. This report emits no frozen
token and changes no STATE.md verdict, per referee/author separation. A frozen verdict for LM-HELLO-V3 still
requires a separately-assigned FATAL-capable referee acting on a repaired-interpretation readout.*
