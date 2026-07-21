# LM-HELLO v2 — PRE-REGISTRATION (repair-the-vehicle + re-run the static rung; eligibility conditional)

*The second run of the transformer-teaches-lattice loop. This prereg is written AFTER, and is DRIVEN BY, the
fresh-context referee report on v1 (`docs/REFEREE_LM_HELLO_2026-07-18.md`, commit `886f1d1`). It does NOT
supersede v1's files (a referee is reviewing them); v2 is NEW files. It supersedes the *ordering* of the v2
work: eligibility-trace EP is held CONDITIONAL behind a repaired static rung, per the referee's finding.*

*Rig: `experiments/lm_hello/lm_hello_v2.py` (OWN NEW file). Packet `LM-HELLO-V2`; claims `LM-HELLO-EXISTENCE`,
`LM-TEMPORAL-CREDIT`, `LM-EP-LOCAL-LEARNING`. numpy + torch (teacher only); NO lake, NO engine, NO git write
from the rig; the orchestrator commits. The rig REFUSES `--run` unless THIS file is git-committed clean
(`prereg_committed()`). READ-ONLY reuse of v1's verified machinery via `ear_mouth_training` (emt): `FreeSubstrate`,
`feat_full`, `mouth_u`, `gibbs_p`, `token_cost`, `expected_loss`, `ep_grad_closed`, `init_mouth`,
`gradcheck_mouth`. COPIED-with-citation from v1 `lm_hello.py`: `nudge_force_R_raw`, `dHdW_matrix`,
`k_ep_contrast`, `EarEmb`, `settle_sequence`, `linear_probe_pooled`, `bptt_ceiling`, `gradcheck_k`, the
`prereg_committed` idiom. Certified EP object: `Foundation/Rung0_Substrate/FiniteTempEP.lean:206`.*

**Tiers (never rounded up).** `MEASURED` · `CARRIED` · `DERIVED` · `PROVEN-KERNEL` · `HYPOTHESIS` ·
`DESIGN-CHOICE` · `REFUTED`.

**Status at authoring: SMOKE-BUILD + DEVELOPMENT prereg.** Margins are pinned AS A RULE (`MARGIN = 2·quantum`);
the numeric anchors (`majority`, `pooled`, `bptt_ceiling`, `reservoir`) are measured by a calibration pilot at
the SELECTED config BEFORE the arms are scored and are frozen here (§7). **The authoring agent runs `--smoke`,
`--calibrate`, `--dev` only (HOLD the frozen verdict); a FROZEN ≥5-seed verdict requires separately-assigned
fresh referees and is NOT self-supplied.**

---

## 0. Why this prereg exists: the v1 referee finding (CARRIED, `REFEREE_LM_HELLO_2026-07-18.md`)

The v1 fresh-context referee reproduced every v1 number bit-exactly but **refuted the interpretation**:

- v1's `Task(seed=0)` carries a **53% majority class** scored against `chance = 1/M = 0.25`. Every arm
  **collapsed the readout to (nearly) one class** (`feat_std ≈ 0.03`, 1–2 distinct predictions); all reported
  accuracies sit **below** the 0.53 majority floor. The best seed (full-1 0.523) is **majority-class
  prediction, not competence**.
- The **"PAIRING-INDEPENDENT" diagnosis is REFUTED**: the shuffle "tie" is majority-class collapse, not
  pairing-independent conditioning. The §12 "sequence info IS present in the settled state" claim is refuted
  (the best oracle reaches 0.53 by predicting ONE class). The **BPTT feasibility gate was fooled by imbalance**
  (0.53 = the majority rate). The K-EP gradcheck at the verdict config is **cos ≈ 0.60**, not the smoke 0.92.
- **Therefore eligibility-trace EP is PREMATURE**: it targets a gap (static EP lacks target-selectivity) the
  data does not establish. The referee's mandate: **repair the vehicle (R1–R7), then re-run the SAME static
  rung**; only if a *non-degenerate* task still shows the static rule tying the shuffle control (non-collapse)
  is the temporal-credit hypothesis motivated.

This prereg implements that mandate. **The decisive rung of the v2 dev run is the repaired STATIC
(terminal-contrast) EP arm.** The eligibility-trace design (drafted, §4) is kept but its arm is **interpreted
only in the branch the referee named** (`STATIC-PAIRING-INDEPENDENT`, §6).

## 1. The question (re-scoped by the referee)

> On a **repaired** vehicle — balanced labels, an empirical-majority floor, a feature-collapse guard, an
> imbalance-proof feasibility gate, and a task where the sequential settle genuinely has room (pooled probe at
> the floor, not above the lattice ceiling) — does the **certified single-terminal-contrast EP** (v1's static
> rule) acquire **reliable, non-collapse, above-floor, pairing-dependent** M-way competence from a frozen
> transformer teacher? And **only if** that static rung shows non-collapse pairing-*independence*: does adding a
> local eligibility trace (temporal credit) unlock the pairing?

## 2. The repaired task — balanced constant-bag "tailpair" (DESIGN-CHOICE, calibrated & disclosed)

Vocabulary: `n_filler` filler ids, `C` value-token ids (value-token `j` carries value `j`, one per value), one
marker id (unused in tailpair, reserved). Each length-`seq_len` sequence places an **ordered value pair**
`(a, b)` at the **last two positions** (`a` at `seq_len−2`, `b` at `seq_len−1`, `a ≠ b`), and scatters the
remaining `C−2` value-tokens at earlier positions, so the **bag of item VALUES is CONSTANT** (all `C` values
present exactly once) every example. Label `y = LUT[a, b]`.

**R1 — balanced, non-symmetric LUT (the load-bearing repair).** `LUT` is constructed so that over the
`C·(C−1)` ordered distinct pairs, **each of the `M = C` labels appears exactly `C−1` times** (label marginal
uniform → the majority-class rate ≈ chance), and `LUT[a,b] ≠ LUT[b,a]` on every unordered pair (`0` symmetric
collisions → **order is fully load-bearing**). A mean-pooled linear probe on raw embeddings is therefore at
CHANCE **by construction**: a constant value-bag reveals neither which two values are at the tail nor their
order, and the balanced marginal removes the majority-class shortcut that fooled v1.

**Why tailpair and not v1's random-position lookup, or a marked-successor:** the carried Kuramoto settle is
**recency-dominated / near-memoryless** (calibration §7; a held-out-to-terminal "hold" task like
marked-successor is BPTT-INFEASIBLE at this substrate — disclosed). Placing the ordered pair at the **tail**
puts the order signal in the **short-range** window the settle can actually bind, while the constant balanced
bag keeps the pooled probe at the floor. This is the "the sequential settle genuinely has room" the referee's
R5 demands: pooled at the floor, lattice ceiling (if any) above it.

VERDICT/DEV sizing (calibration-selected, §7): `C = M = 3`, `seq_len = 6`, chance `1/3 ≈ 0.333`.

## 3. The referee's repairs (R1–R7), as implemented in the rig

| # | Repair | Implementation |
|---|---|---|
| R1 | Balance the labels | `Task._balanced_lut` (uniform label marginal, 0 symmetric collisions); calibration verifies held-out marginal ≈ uniform. |
| R2 | Replace `chance=1/M` with the empirical **majority-class rate**; add a majority-class control | `majority_class_rate(y)`; `floor = max(majority, pooled)`; every bar and gate uses `majority`/`floor`, never `1/M`. |
| R3 | Feature-collapse guard | `score_student` returns `feat_std`, `pred_hist`, `n_distinct_pred`, `pred_max`; an arm predicting one class `> 0.85` of the time (majority of seeds) is flagged `collapsed` and cannot be read as competence. |
| R4 | Imbalance-proof feasibility gate | `VOID-INFEASIBLE` iff `bptt_ceiling < majority + MARGIN_FEAS` (0.15), NOT `chance + 0.15`. |
| R5 | Lattice must beat the static pooled probe | `floor = max(majority, pooled)`; the treated arm must clear `floor + MARGIN`. |
| R6 | `gradcheck_k` at the actual config | `calibrate` runs `gradcheck_k` at the dev/verdict config over 4 sequences and reports the real operating-depth `cos` (not the smoke 0.92). |
| R7 | Retract over-claims | This prereg and the STATE thread report only the emitted tokens; no "pairing-independent"/"sequence-info-present" claim is carried; `|ΔK|` phrasing is "numerically ~0". |

## 4. The eligibility-trace EP rule (kept, CONDITIONAL — DERIVED-not-certified)

During the driven FREE settle over the token sequence (θ carried across token steps), accumulate a per-edge
leaky eligibility trace of edge coherence, then modulate the certified terminal free/nudge EP contrast by it:

```
e_ij(t) = λ·e_ij(t−1) + cos(θ_i(t) − θ_j(t))      (t = token steps of the free settle)
ê_ij    = (1 − λ)·e_ij(T)                          (normalized EWMA, O(1), input-specific, order-sensitive)
ΔK_ij  ∝ ê_ij · m_ij ,   m_ij = ( ⟨∂_K u⟩_{−β} − ⟨∂_K u⟩_{+β} ) / (2β)      (∂_K u = cos(θ_i−θ_j))
```

`m_ij` is v1's certified two-settle modulator; `ê_ij` gates it by how coherent edge `ij` was, weighted toward
recent tokens, during THIS input's trajectory. `ê_ij = ê_ji` (cos even under `i↔j`) so `ΔK` stays symmetric →
`K` remains a symmetric in-energy coupling. Per epoch the gated update is **NORM-MATCHED** (D-NM) to the
ungated (terminal-only) update's Frobenius norm, so the eligibility arm and the terminal arm take the **same
total step** and differ ONLY in the per-edge **distribution** of credit — an exact test of "does eligibility
redirect credit to the input-specific edges."

**EP-legality accounting (mandatory):**
- **MODULATOR `m_ij`**: certified finiteTempEP two-settle contrast — per-edge but **forward-computed** (two
  extra settles), NOT a backward signal (so NOT the "per-edge modulator = smuggled backprop" the overlay-law
  §2.2 forbids). CERTIFIED as an estimator; DERIVED-approximate at finite β/depth (gradcheck'd vs FD, §8).
- **ELIGIBILITY `ê_ij`**: a LOCAL HEURISTIC gate — edge-local phase history accumulated FORWARD in time; no
  backprop, no non-local signal, no reverse costate/holonomy (clears the adjoint trap, overlay-law §1.1, by
  construction; the rig's order-sensitivity self-test shows `ê(seq) ≠ ê(reverse seq)`). NOT certified.
- **COMPOSITE `ê·m`**: **DERIVED-not-certified**. A new learning rule whose warrant is EMPIRICAL (overlay-law
  §5: "the overlay learns like e-prop learns — by benchmark, not by equilibrium certificate"). Honest and
  sufficient for an existence proof.

This is the three-factor / e-prop form the OVERLAY_LEARNING_LAW_2026-07-10.md named (§2.1/2.2/3).

## 5. Arms (ALL pre-registered)

- **(a0) TERM — the DECISIVE static rung.** `K` trained by v1's terminal-only EP contrast (`ê ≡ 1`); readout
  by the delta rule. This is the repaired re-run of v1's static rule.
- **(b) FROZEN-K.** `K` frozen at random init (reservoir); readout trained. *Does coupling learning beat a
  random reservoir?*
- **(c) SHUFFLE.** the v2 eligibility rule with nudge targets shuffled (pairing broken). *Learning must depend
  on input-target pairing.*
- **(d) BPTT-CEIL.** backprop through the settle trains `K` + readout (vehicle feasibility, imbalance-proof).
- **(a) ELIG — CONDITIONAL.** the eligibility-trace EP full loop. Run every time (cheap) but **interpreted only
  under `STATIC-PAIRING-INDEPENDENT`** (§6).
- **majority-class control** (R2): the trivial `argmax`-marginal predictor; its accuracy is the `majority` floor.

All arms share the identical substrate seed, ear, feature set `[cos,sin,r]`, epoch budget, learning rates, and
settle depth; they differ ONLY in the axis under test.

## 6. Bars & adjudication (frozen RULE; numeric anchors from §7). Static-rung first.

`floor = max(majority, pooled)`. `MARGIN = 2·quantum`, `quantum` = observed std of held-out accuracy across the
verdict seeds (measured BEFORE adjudication). `MARGIN_FEAS = 0.15`. `COLLAPSE`: an arm predicting one class
`> 0.85` of the time.

**Static rung (decisive):**
- **VOID-INFEASIBLE** — `bptt_ceiling < majority + MARGIN_FEAS` (imbalance-proof). No EP result interpretable.
- **STATIC-COLLAPSE** — `term` collapses (majority-class readout on the balanced vehicle). The v1 failure recurs
  even after repair: the EP static rule cannot get off the ground.
- **STATIC-NO-COMPETENCE** — `term` (non-collapse) does not clear `floor + MARGIN`.
- **STATIC-PAIRING-INDEPENDENT** — `term > floor + MARGIN`, non-collapse, `> frozen_k + MARGIN`, but ties
  `shuffle`. **This — and only this — motivates the eligibility hypothesis** (the referee's condition).
- **STATIC-RESERVOIR-SUFFICIENT** — `term > floor + MARGIN`, `> shuffle + MARGIN`, non-collapse, ties
  `frozen_k`. Static EP learns pairing-dependently, but a random reservoir suffices.
- **STATIC-CONFIRMED** — `term > floor + MARGIN` AND `> frozen_k + MARGIN` AND `> shuffle + MARGIN`,
  non-collapse. **v1's negative was a vehicle/baseline artifact**: the certified static EP DOES learn
  pairing-dependent competence beyond a reservoir. (No eligibility work needed yet.)

**Eligibility branch (interpreted ONLY under `STATIC-PAIRING-INDEPENDENT`):**
- **ELIG-CONFIRMED** — `elig > floor + MARGIN` AND `> frozen_k + MARGIN` AND `> shuffle + MARGIN` AND
  `> term + MARGIN`, non-collapse. Temporal credit unlocks the pairing the static rung lacked (the v2 headline
  positive, if reached).
- **ELIG-NEUTRAL** — eligibility does not clear the `> term`/`> shuffle` bar: the eligibility form does not
  unlock pairing on this vehicle (name the failure; the form is wrong/insufficient).
- **ELIG-NOT-TRIGGERED** — any static token other than `STATIC-PAIRING-INDEPENDENT`.

## 7. Calibration (mechanism, disclosed — NOT a verdict). SELECTED config frozen here.

Selected config (calibration over task mode ∈ {tailpair, successor, first, last}, `C`, `seq_len`, `N`,
`settle_iter`): **`C = M = 3`, `seq_len = 6`, `N = (N_E, N_R, N_H) = (10, 10, 24)`, `settle_iter = 10`,
`β = 0.02`, `λ = 0.8`.** Rationale: small readout band + large hidden band = reservoir-insufficient with room
for memory; `settle_iter = 10` balances settle quality against the recurrent carryover the tail-order binding
needs. Disclosed negative calibration results: (i) `marked-successor`/`first` (label held from a marker or the
sequence start to the terminal readout) are **BPTT-INFEASIBLE** — the carried settle is near-memoryless; (ii)
`C = 4` tailpair is **BPTT-infeasible** (the 4-way ordered binding exceeds the substrate); (iii) an unbalanced
LUT inflates pooled/BPTT/reservoir to a majority-class artifact (the v1 disease) — the balanced LUT is
mandatory.

**FROZEN calibration anchors (measured deterministically at the selected config, held-out `n=300`, BEFORE the
arms are scored; `../.venv/bin/python -c "import lm_hello_v2 as v2; v2.calibrate(v2.make_config('dev'))"`):**

```
chance                    = 0.333
majority-class rate       = 0.353     (balanced LUT: marginal ~uniform, so majority ≈ chance — R1/R2 hold)
teacher accuracy          = 1.000     (the task is transformer-learnable)
pooled linear probe       = 0.387     (a mean-pool probe on raw embeddings; ≈ chance — order IS load-bearing)
floor = max(maj, pooled)  = 0.387     (the treated arm must beat THIS — R2/R5)
BPTT ceiling              = 0.392     (backprop-through-settle, imbalance-proof; over 1 seed at config)
reservoir feature ceiling = 0.357     (frozen-K + oracle readout)
K-modulator gradcheck cos = 0.780     @config over 4 seqs [0.804, 0.878, 0.757, 0.680]  (R6; honest, > 0.5)
```

**READOUT of the frozen anchors (pre-registered consequence, §6/§10):** `bptt_ceiling (0.392) < majority
(0.353) + MARGIN_FEAS (0.15) = 0.503` → the imbalance-proof feasibility gate (R4) is **NOT met**; and
`bptt_ceiling (0.392) ≈ floor (0.387)` → the lattice has **no room over the static pooled probe** (R5). By the
frozen §6 rule this is **VOID-INFEASIBLE**: once v1's majority-class crutch is removed (R1), the near-memoryless
carried Kuramoto settle cannot bind even short-range order well enough to clear the balanced floor — even by
backprop, and across every substrate size swept (BPTT caps ~0.39–0.44; disclosed §7 selection). This is a
statement about the **substrate-vehicle**, not about EP, and it is the pre-registered "deepest correction to
v1" outcome (§10). The `--dev` arm table (§12) is reported as a DISCLOSED SUB-FEASIBILITY diagnostic only (do
the EP arms collapse as in v1, or show the ~0.04 sub-margin signal), NOT as an interpretable verdict.

Calibration health targets (disclosed, not a verdict): `teacher` high ✓; `pooled ≈ chance` ✓; `majority ≈
chance` ✓; `bptt_ceiling > majority + 0.15` ✗ (→ VOID-INFEASIBLE, honestly pre-registered); `reservoir <
bptt_ceiling − 0.10` ✗ (the whole learnable band is < 0.04 wide); `k_gradcheck_cos@config ≥ 0.5` ✓ (0.780).

## 8. Metric pre-cert (HARD-GATED FIRST)

- **Mouth gradcheck** (`gradcheck_mouth`, reused): planted → EP == FD (`cos > 0.999`, resid `< 2e-4`); null →
  EP grad `== 0`. **PROVEN-exact.**
- **K-modulator gradcheck at the config** (R6, `gradcheck_k`, ≥4 sequences): the two-settle contrast vs central
  FD of the held loss, report the operating-depth `cos` (DERIVED-approximate; gate `cos ≥ 0.5`, direction-only).
- **Eligibility self-tests** (`elig_selftests`): order-sensitivity (`ê(seq) ≠ ê(reverse)`), reduction (`ê≡1 ⇒
  composite = terminal-only`), symmetry (`ê = êᵀ`, zero diagonal).
- **Reachability selftest**: hand-built arm dictionaries fire every (static, elig) token pair through the
  adjudicator.

Any pre-cert fail → VOID before any arm is scored.

## 9. Gate

`prereg_committed()`: refuses `--run`/`--confirm-verdict` unless THIS file is git-tracked and clean (idiom
copied from v1 / `w2_intervention.py:531-547`). The authoring agent runs only `--smoke`/`--calibrate`/`--dev`.

## 10. Pre-registered honest outcomes (both-way)

Any of: **STATIC-CONFIRMED** (v1's negative was artifact; static EP learns — eligibility unneeded);
**STATIC-RESERVOIR-SUFFICIENT** (static learns but a reservoir suffices); **STATIC-PAIRING-INDEPENDENT** →
then **ELIG-CONFIRMED** (temporal credit unlocks the pairing — the first end-to-end eligibility positive) or
**ELIG-NEUTRAL** (the eligibility form is wrong); **STATIC-COLLAPSE**/**STATIC-NO-COMPETENCE** (the repaired
vehicle still doesn't get off the ground — the substrate, not the credit rule, is the wall); **VOID-INFEASIBLE**
(the substrate cannot clear the majority floor even by backprop — the deepest correction to v1). All are worth
having. A FROZEN verdict awaits separately-assigned fresh referees who can return FATAL.

## 11. Disclosed deviations / caveats

- **D-REF** this prereg is a redesign DRIVEN by `REFEREE_LM_HELLO_2026-07-18.md`; the ordering (static rung
  decisive, eligibility conditional) is the referee's, not the author's original plan.
- **D-NM** the eligibility-gated per-epoch update is norm-matched to the terminal-only update's Frobenius norm,
  so the a-vs-a0 comparison isolates credit DIRECTION from step MAGNITUDE. Applied to the elig and shuffle arms.
- **D6/D7** inherited from v1 (β-independent mouth step; single-β raw nudge — `nudge_force_R_raw`). The `1/(2β)`
  in the K-contrast is a direction-preserving rescale absorbed into `lr_k` (referee note), not a literal
  finiteTempEP magnitude; only the descent DIRECTION is claimed (verified by the config gradcheck).
- **D-MEM** the carried Kuramoto settle is recency-dominated; tasks requiring a hold-to-terminal are infeasible.
  tailpair is the calibration-selected feasible order vehicle; this scopes the claim to SHORT-RANGE order.
- **D-COND** the eligibility arm is always run but interpreted only under `STATIC-PAIRING-INDEPENDENT`.
- **D5** CLR / dynamical-K medium selection out of scope (fixed learned `K`).

## 12. DEVELOPMENT-tier readout (2026-07-18, committed `--dev`; 3 seeds; NOT a frozen verdict)

`chance=0.333`; calibration `teacher 1.000`, `majority 0.353`, `pooled 0.387`, `floor 0.387`, `reservoir
0.357`, `K-gradcheck cos@config 0.780`; **BPTT ceiling `0.382`** (2 seeds `[0.392, 0.372]`).

| arm | mean (3 seeds) | vals | collapsed? | pred_max | n_distinct | feat_std |
|---|---|---|---|---|---|---|
| **term** (a0, static — DECISIVE) | **0.326** | `[0.330, 0.330, 0.317]` | **YES** | 1.000 | 1.00 | 0.021 |
| elig (a, conditional) | 0.326 | `[0.330, 0.330, 0.317]` | YES | 1.000 | 1.00 | 0.022 |
| frozen_k (b) | 0.326 | `[0.330, 0.330, 0.317]` | YES | 1.000 | 1.00 | 0.022 |
| shuffle (c) | 0.326 | `[0.330, 0.330, 0.317]` | YES | 1.000 | 1.00 | 0.022 |

**STATIC TOKEN: `VOID-INFEASIBLE`. ELIG TOKEN: `ELIG-NOT-TRIGGERED`.** (`bptt_ceiling 0.382 < majority 0.353 +
MARGIN_FEAS 0.15 = 0.503`.)

**What the decisive run shows (honest either way — it came out VOID + collapse):**

1. **The referee's core finding is CONFIRMED and EXTENDED.** v1's arm spread was majority-class collapse. On
   the REPAIRED (balanced, R1) vehicle the majority-class crutch is gone (`majority 0.353 ≈ chance 0.333`), and
   **every EP arm still collapses to a single-class readout** (`pred_max = 1.000`, `n_distinct = 1`,
   `feat_std ≈ 0.021`; per-seed the readout predicts one class always). All four arms — including the
   frozen-K reservoir — score the **identical 0.326**, which is BELOW the 0.353 majority floor. The collapse
   is a property of the substrate/readout, not of which credit rule trains `K` (term = elig = frozen_k =
   shuffle to the digit).

2. **The vehicle is VOID-INFEASIBLE.** Even backprop-through-the-settle (BPTT `0.382`) cannot clear the
   majority floor by the feasibility margin, and it barely exceeds the pooled probe (`0.387`). Across every
   substrate size swept in calibration, the BPTT ceiling caps at `~0.39–0.44`. The near-memoryless carried
   Kuramoto settle (terminal readout) **cannot bind even short-range sequence order** once the majority-class
   shortcut is removed.

3. **Therefore the decisive question is answered: NEITHER redirect branch obtains.** The repaired static rung
   does NOT show pairing-dependent learning (`STATIC-CONFIRMED`), NOR non-collapse pairing-independence
   (`STATIC-PAIRING-INDEPENDENT`, the only branch that would justify eligibility). It **collapses on an
   infeasible vehicle.** The eligibility arm is correctly `ELIG-NOT-TRIGGERED` — **temporal-credit /
   eligibility-trace EP is premature**, and for a deeper reason than the referee stated: not "static might
   already work" but "the substrate cannot get any order-binding signal off the ground on a balanced vehicle,
   even by backprop." The bottleneck is the SUBSTRATE (readout collapse + no memory), not the credit rule.

4. **Consequence for the overlay learning law.** The eligibility×modulator (three-factor) design (§4) stands
   drafted and machinery-verified (gradchecks, order-sensitivity, norm-matched a-vs-a0 comparison), but it has
   **no vehicle to run on yet**: the successor-steering program (OVERLAY_LEARNING_LAW_2026-07-10.md) needs a
   substrate whose terminal readout is (i) NON-collapsing and (ii) genuinely order/memory-bearing on a balanced
   task — the "reservoir-insufficient, feasible, non-degenerate" regime this rig searched for and did not find
   in the carried-vector-Kuramoto family. That search — a substrate that binds order without a majority
   crutch — is the correct next stake, BEFORE any eligibility experiment.

No frozen token; a frozen verdict needs ≥5 seeds and separately-assigned fresh referees who can return FATAL.
