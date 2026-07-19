# FRESH-CONTEXT REFEREE — the LM-HELLO existence-proof experiment

**Date:** 2026-07-18 · **Role:** adversarial fresh-context referee (no part in producing the reviewed
work; empowered to return FATAL). · **Scope:** the `LM-HELLO` packet — prereg
`docs/LM_HELLO_PREREG_2026-07-18.md`, rig `experiments/lm_hello/lm_hello.py`
(+`lm_hello_results_smoke.json`, `lm_hello_results_dev.json`), claim `program/claims/LM-HELLO-EXISTENCE.json`,
packet `program/packets/LM-HELLO.json`, and the STATE.md `LM-HELLO` thread entry. Commits
`c39087d`/`bf5c46a`/`e7b6137`; reviewed at HEAD `e7b6137`. · **Mandate:** reproduce; break the method and
the interpretation where they break; state precisely what survives. This report emits **NO frozen token**,
changes no STATE.md verdict, and follows the standalone-doc practice of `docs/referee_transcripts/` /
`REFEREE_SUBSTRATE_PROBES_2026-07-17.md` (referee/author separation; STATE is not edited by the referee).

**Bottom line up front.** Reproduction is **bit-exact** — every reported number reproduces to the digit.
The rig is honest at the token level: it emits **FAIL-NO-COMPETENCE** and holds the frozen verdict. But the
**vehicle is degenerate and the diagnostic narrative over-reads**. The task instance carries a **53% majority
class**, which the rig scores against `chance = 1/M = 0.25`. Every arm collapses the readout to a single
class; the reported accuracies (full 0.418, shuffle 0.408, frozen_k 0.338) are all **below** the 0.53
majority-class floor, and the best single seed (full-1 0.523, shuffle-1 0.503) is **majority-class
prediction, not competence**. Two load-bearing interpretive claims — §12 "the sequence information IS present
in the settled state, not washed out," and the packet/STATE "**PAIRING-INDEPENDENT**" story — are **refuted
by rerun**. Verdict: **SOUND-WITH-REPAIRS** as an honest development-tier negative; **NOT fit** for the frozen
≥5-seed run as-is; the proposed v2 (temporal-credit / eligibility-trace EP) is **premature**.

---

## (a) Reproduction — EXACT

All runs `../.venv/bin/python lm_hello.py {--smoke,--dev}` from the rig dir; committed result JSONs backed
up first, reruns diffed against them.

| Quantity | Reported (prereg §12 / JSON) | Reran | Match |
|---|---|---|---|
| reachability selftest | 5/5 | 5/5 | ✓ |
| mouth gradcheck | cos 1.000000, resid 1.60e-11, null 0 | cos 1.0, resid 1.598e-11, null 0.0 | ✓ (PROVEN-exact survives) |
| K gradcheck (smoke cfg) | cos_k 0.9163 | cos_k 0.9163028… | ✓ |
| teacher acc | 0.999 | 0.999 | ✓ |
| pooled probe | 0.573 | 0.573 | ✓ |
| BPTT ceiling | 0.530 | 0.530 | ✓ |
| **full** (held-out) | 0.418 `[0.313, 0.523]` | 0.418 `[0.313, 0.523]` | ✓ |
| **frozen_k** | 0.338 `[0.313, 0.363]` | 0.338 `[0.313, 0.363]` | ✓ |
| **shuffle** | 0.408 `[0.313, 0.503]` | 0.408 `[0.313, 0.503]` | ✓ |
| margin (2·quantum) | 0.210 | 0.210 | ✓ |
| **verdict token** | `FAIL-NO-COMPETENCE` (JSON) | `FAIL-NO-COMPETENCE` | ✓ |

`--dev` rerun's `lm_hello_results_dev.json` is **byte-identical** to the committed file. The earlier
`dev.log` (all arms 0.247) vs `dev2.log` (0.418/0.338/0.408) discrepancy is benign — it is the **pre-D7-fix**
run (K frozen by the double-β bug → all arms tie near chance) vs the **post-fix** run; the current code
reproduces the post-fix numbers deterministically. The stray `linear_probe=0.583` in `calib2.log` did not
recur (probe reproduces at 0.573); it appears to be an earlier torch-teacher run, not the committed pipeline.

**Citations spot-checked and correct:** `ep_vehicle.py:229` (`dHdW_pairs = -cos(θ_i-θ_j)`) and `:273-283`
(`ep_window` symmetric ±β contrast `/(2β)`); `rolling_ep.py:227` (`dH_dW_pairs`); `FiniteTempEP.lean:206`
(`theorem finiteTempEP … HasDerivAt … gibbsMeanOf`, with the docstring's O(λ) one-sided / O(λ²) symmetric
bias note the rig relies on). No fabricated citations found.

---

## (b) Attack the method

### D7 (double-counted β) — the fix is correct; the normalization is cosmetic (survives, with a note)
`emt.nudge_force_R` folds β into `coef = β·p·(L−L̄)`, so it returns exactly `dC/dθ` (the Gibbs-cost
gradient, C = Σ p_a L_a, which is itself O(β) because C's θ-dependence enters through the softmax). Passing
that with `lam=±β` gives an added force `β·dC/dθ = O(β²)` → the nudged equilibrium collapses onto the free
one → contrast ≈ 0. The rig's `nudge_force_R_raw` drops the β (`coef = p·(L−L̄)`), returning `dC/dθ / β`;
with `lam=±β` the added force is `±dC/dθ = O(β)`, a proper first-order nudge. **The derivation checks out.**
Note for the record: because `raw = dC/dθ/β` and `lam=±β` cancel, the effective augmented energy is
`H ± 1·C(θ)` (unit clamp on C), while the estimator still divides by `2β`. So the `1/(2β)` is **not** the
finiteTempEP β — it is a direction-preserving rescale that is absorbed into `lr_k`. That is fine for the
claim (only the descent **direction** matters, and the gradcheck verifies direction), but the
"certified two-phase contrast /(2β)" framing should not be read as a literal magnitude match to
`finiteTempEP`. The "`|ΔK| = 0` exactly" phrasing (D7) is loose — it is numerically ~0, not identically 0.

### K-EP contrast at the VERDICT config — cos ≈ 0.60, not the advertised 0.92 (weakness)
The `cos_k = 0.92` number is a **smoke-config, single-sequence** value (β=0.05, N=24, iter=18). The rig
**never runs `gradcheck_k` at the dev/verdict config**. Re-running it there (β=0.02, N=64), the operating
depth (settle_iter=20) gives **cos_k = 0.595** — above the relaxed code gate (≥0.5) but **below the §8
target ("cos ≥ 0.85 … at the operating depth")**. The depth sweep is non-monotonic —
`{6:0.37, 12:0.54, 20:0.60, 40:0.42, 80:0.76}` — i.e. iter=80 (0.76) **exceeds** iter=20 (0.60),
**contradicting** the prereg's "peak near settle_iter≈20, degrades by ≈80" (D4). The single-sequence
gradcheck is also near-degenerate at verdict scale because the loss landscape is nearly flat there (features
collapse, see (c)). **The 0.5 gate is defensible for a direction-only estimator, but the 0.92 carried into
STATE/packet/D4 is not representative of the config the verdict would run at.**

### EP-legality / "secretly backprop?" — clean (survives)
The K update is the two-settle contrast of locally-computed `-cos(θ_i-θ_j)` at the ±β equilibria (no
backprop through the settle; symmetrized, zero-diagonal). The mouth update is `ep_grad_closed` (a local
delta rule, verified exact vs FD). The only backprop is arm (d) BPTT, which is explicitly the feasibility
control, not the claimed channel. **Nothing is secretly backprop; the EP-legality accounting is honest.**

### Task choice / "pooling-hard" — REFUTED (fatal to the vehicle premise)
The task is designed (§1) so a mean-pool linear probe is "genuinely LOW" and the lattice's order-sensitivity
"is the value-add." Measured: pooled probe = **0.573**, which is **higher than the lattice's own BPTT/oracle
ceiling (0.53)**. So the static baseline the lattice is supposed to beat already **out-performs** the
lattice. The §7 "room" gate (`teacher 0.999 > probe 0.573 + 0.15`) passes, but it is the **wrong test**: the
existence claim needs the lattice to beat the *static baseline*, and it cannot (0.53 < 0.573). Even a perfect
positive on this vehicle would not show "value over static extraction."

### 2 seeds vs ≥5 — ≥5 would NOT fix it
`Task(seed=0)` is fixed across all runs; the verdict config's `seeds=[0,1,2,3,4]` vary only the **substrate
init**, not the task. So all 5 seeds face the **same 53%-majority task**, and the only thing that varies is
**which class each run's collapse lands on** (see (c)). ≥5 seeds samples the collapse-class lottery; it does
not change the majority-class confound. The frozen ≥5-seed run would produce a mean near the average of
collapse-class frequencies, still below the true (majority) floor.

---

## (c) Attack the interpretation — the decisive rerun

I instrumented the arms at dev config (seeds 0,1) to read the **held-out label marginal**, the **per-arm
prediction histogram**, and **feature spread**. Result (`diag_shuffle.py`, `diag_probe.py`):

```
held-out label marginal = [0.113, 0.043, 0.530, 0.313]   MAJORITY-CLASS baseline = 0.530  (class 2)
arm=full     seed0  acc=0.313  pred_hist=[0,0,0,1.00]  n_distinct_pred=1  feat_std=0.033
arm=frozen_k seed0  acc=0.313  pred_hist=[0,0,0,1.00]  n_distinct_pred=1  feat_std=0.008
arm=shuffle  seed0  acc=0.313  pred_hist=[0,0,0,1.00]  n_distinct_pred=1  feat_std=0.033
arm=full     seed1  acc=0.523  pred_hist=[0,0,0.97,0.03]  n_distinct_pred=2  feat_std=0.030
arm=frozen_k seed1  acc=0.363  pred_hist=[0,0,0.24,0.76]  n_distinct_pred=2  feat_std=0.029
arm=shuffle  seed1  acc=0.503  pred_hist=[0,0,0.95,0.05]  n_distinct_pred=2  feat_std=0.030
pooled probe (0.573): pred_hist=[0.02,0,0.81,0.18]  → 81% majority-class, only +0.04 over the 0.53 floor
ORACLE logreg on lattice features (full,seed1): acc=0.530, pred_hist=[0,0,1.00,0]  feat_std=0.030
```

**What this shows:**

1. **The "chance" baseline is wrong.** The label distribution is severely imbalanced (**53% majority**). The
   rig scores every arm and every gate against `1/M = 0.25`. The correct trivial baseline is **0.53**.

2. **Every arm collapses to majority-class prediction.** Seeds output 1–2 distinct classes and `feat_std ≈
   0.03` (readout features nearly constant). Seed 0 collapses onto class 3 (freq 0.313) → all arms 0.313.
   Seed 1 collapses onto the true majority class 2 (freq 0.53) → full 0.523, shuffle 0.503. The seed-1-vs-0
   spread is **which class the collapse lands on**, not competence. No arm learns the LUT.

3. **The shuffle "tie" is majority-class collapse, not "pairing-independent conditioning."** The shuffle
   arm's mouth is trained on *scrambled* targets, yet scores 0.50 on true held-out labels — impossible for a
   genuine feature→label map, but exactly what majority-class collapse predicts (predict class 2 ⇒ 0.53). The
   packet/STATE label **"FAIL / PAIRING-INDEPENDENT"** and the §12 gloss ("K-learning reaches the reservoir
   feature ceiling … but pairing-independently … generic feature-conditioning") are **refuted**. The emitted
   machine token **FAIL-NO-COMPETENCE** is the accurate one; the propagated narrative is not.

4. **"Sequence info IS present in the settled state, not washed out" (§12) is REFUTED.** The best-case oracle
   (logreg on terminal lattice features, full arm, TRUE labels) reaches **exactly 0.530 by predicting one
   class always** (`pred_hist=[0,0,1,0]`, feat_std 0.030). A 0.53 that requires predicting a single class is
   majority-class prediction with **zero** sequence information. The features are **collapsed / washed out**,
   the opposite of the claim.

5. **The BPTT feasibility gate is fooled by imbalance.** BPTT ceiling = **0.530 = the majority-class rate**.
   The `VOID-INFEASIBLE` gate (`feas < chance + 0.15 = 0.40`) passes because 0.53 > 0.40 — but 0.53 is
   majority-class, so "the vehicle is feasible" is **not** actually demonstrated; a majority-class predictor
   clears the gate. The gate cannot distinguish a learnable vehicle from an imbalanced one.

6. **The "re-derives the overlay learning law gap" framing is not earned.** §12 concludes the missing
   ingredient is target-selectivity via temporal credit (`LM-TEMPORAL-CREDIT`). That presumes the substrate
   nearly works and just needs credit assignment. In fact **no arm gets off the ground** — all collapse to
   majority-class on a degenerate task. The temporal-credit signpost is narrative laid over a broken-vehicle
   result.

---

## What survives

- **Reproduction is bit-exact** (rare and creditable); the rig is checkpoint-free but deterministic.
- **The EP machinery is legitimate and the mouth EP closed form is PROVEN-exact** (cos 1.0, resid 1.6e-11,
  null 0). The two-settle K-contrast is structurally EP-legal (no backprop through the settle).
- **The D7 fix is correct** (first-order-in-β nudge restored; derivation verified).
- **The controls *architecture* is sound in principle** (frozen-K reservoir, shuffled-nudge, BPTT ceiling are
  the right four arms) and the **adjudicator is conservatively correct** — it emitted the honest
  `FAIL-NO-COMPETENCE`, refusing to read 0.418 as above a 0.46 bar.
- **Discipline held:** verdict held for fresh referees, D6/D7 disclosed, development tier honored, no frozen
  token self-supplied, prereg-commit gate present.

What does **not** survive: the vehicle's "pooling-hard / lattice has room" premise; the `chance=0.25`
baseline; the BPTT/room feasibility certification; the §12 "sequence-info-present" claim; the
"PAIRING-INDEPENDENT" diagnosis carried into the packet/STATE; and the "cos 0.92 at operating depth" claim.

---

## (d) Verdict: **SOUND-WITH-REPAIRS**

Honest, bit-reproducible, development-tier **negative** with a correct machine token — so **not UNSOUND**
(it manufactures no false positive). But the vehicle is degenerate and the surrounding interpretation
over-reads in ways a rerun refutes — so **not SOUND** as written. The repairs below are **mandatory before
any freeze**.

**Is the rig fit for the frozen ≥5-seed verdict run?** **No, not as-is.** The frozen run would (i) reuse the
same 53%-majority `Task(seed=0)`, (ii) score against `chance=0.25`, (iii) pass a majority-class BPTT gate,
and (iv) report majority-class-collapse accuracies. It cannot, in its current form, distinguish learning
from majority-class exploitation. Fix the vehicle first.

**Is v2 (eligibility-trace / temporal-credit EP; reservoir-insufficient regime) the right next experiment?**
**Premature.** The current negative is a vehicle/baseline artifact, not evidence that static single-contrast
EP lacks target-selectivity. Repair the vehicle and re-run the **same static rung** first; only if a
*non-degenerate* task still shows arm(a) tying arm(c) is the temporal-credit hypothesis motivated. Building
eligibility-trace EP now would chase a gap the data does not yet establish.

### Costed repairs

| # | Repair | Cost |
|---|---|---|
| R1 | **Balance the task labels** — reject/resample LUTs (or remap classes) so the majority-class frequency ≤ chance + a small ε; verify the held-out marginal is ~uniform before scoring. Highest priority; without it nothing else is interpretable. | rig edit + 1 calibration run (~min) |
| R2 | **Replace `chance = 1/M` with the empirical majority-class rate** everywhere (bars, `room_ok`, `feasible`, adjudicator) and add an explicit **majority-class control arm**; the existence claim must beat *that*, not uniform chance. | rig edit; re-adjudicate |
| R3 | **Add a feature-collapse guard** — report `feat_std` / number of distinct predicted classes per arm; VOID (or flag) any arm whose readout collapses to <2 classes. Catches the majority-class-collapse failure the current gates miss. | rig edit (~lines) |
| R4 | **Fix the feasibility gate to be imbalance-proof** — require BPTT (and a static probe) to beat the **majority-class** floor by `MARGIN_FEAS`, not uniform chance. Re-verify on a genuinely-learnable balanced instance. | rig edit + 1 BPTT run |
| R5 | **Require the lattice to beat the static pooled probe**, not merely `teacher > probe`. On the current task the probe (0.573) already exceeds the lattice ceiling — the "room" test must compare against the beatable baseline. | prereg + adjudicator edit |
| R6 | **Run `gradcheck_k` at the verdict config** (not only smoke), over ≥several sequences, and report the real operating-depth cos (measured ~0.60, non-monotonic in depth) instead of the smoke 0.92. Down-tier the D4/§8 claim. | 1 run (~min) |
| R7 | **Retract the interpretive over-claims** — align the packet/STATE label to the emitted token (`FAIL-NO-COMPETENCE`, not "PAIRING-INDEPENDENT"); strike the §12 "sequence info present, not washed out" sentence; note the majority-class collapse. Loosen "`|ΔK|=0` exactly" to "numerically ~0". | doc edits |

None of R1–R7 is a bar-lowering or seed-reroll; they repair a mis-specified baseline and a degenerate task
instance, and retract claims the rerun refutes. The EP method, mouth exactness, control architecture, and
adjudicator conservatism are retained.

---

*Referee reproduction artifacts (bit-exact `--smoke`/`--dev` reruns byte-identical to committed JSONs;
`diag_shuffle.py`, `diag_probe.py`, `diag_gradk.py` and their logs) retained in the session scratchpad.
This report emits no frozen token and changes no STATE.md verdict, per referee/author separation.*
