# LM-HELLO v3 — PRE-CHECK A RESULTS (referee Rec-2a / V3-R4)

**Date:** 2026-07-19. **Tier: DEVELOPMENT** (3 seeds, ungated, no verdict-gate exists in this rig). Prereg
`docs/LM_HELLO_V3_PRECHECKA_2026-07-18.md` (committed `eecb113` before any arm was scored). Rig
`experiments/lm_hello/lm_hello_v3_precheckA.py` (NEW file; `lm_hello_v3.py` and all v1/v2 files
untouched, imported read-only). Raw artifacts: `lm_hello_v3_precheckA_results_dev.json`,
`lm_hello_v3_precheckA_headroom.json`, `lm_hello_v3_precheckA_results_smoke.json`.

## Bottom line

**REFEREE-CONFIRMED, both tracking variants.** Re-standardizing the flux features every epoch (instead
of freezing them at epoch 0 while `K` drifts underneath) recovers all three drift arms
(full/shuffle/randk) from `V3-COLLAPSE` (0.350, `pred_max=1.0`, a dead fixed point) to **non-collapsed
accuracies in the same band as `frozen_k`** (0.58–0.70 vs `frozen_k`'s 0.65). The referee's diagnosis —
that `V3-COLLAPSE` was a **readout-side** pathology (stale standardization racing a moving substrate),
not evidence that the reservoir's flux competence lives in a narrow, drift-fragile `K`-neighborhood — is
**empirically validated**. **The existence question stays closed**: `full` does not separate from
`frozen_k` or `shuffle` beyond the (seed-noise-dominated) pre-registered margin in either tracking
variant — recovering the readout does not, by itself, show that EP `K`-learning adds anything over a
frozen random reservoir read the same way. The **readout-headroom** question (0.657 vs the oracle's
0.993, present even at zero drift) is **HEADROOM-PARTIAL**: more of the identical certified delta rule
helps monotonically (0.646 → 0.662 → 0.690 → 0.750 as `mouth_inner` goes 15 → 60 → 150 → 450) but does
not close the gap even at 30× the baseline optimization depth — and there is a clean algebraic reason
for a real ceiling here, not just an optimization-budget shortfall (§4).

## 1. The arm table — v3-original (frozen standardization) vs the two tracking variants

Dev config (`make_config("dev")`, unchanged): `C=M=3, T=8, g=1, N=(10,10,12), settle_iter=60, beta=0.02,
lr_mouth=0.01, lr_k=0.15, epochs=40, KSTEP_CAP=0.005`, seeds `[0,1,2]`, identical task/teacher. Floor
0.380, majority 0.380, reservoir-oracle ceiling 0.993 (all cited from `lm_hello_v3_results_dev.json`,
not re-measured — they do not depend on the readout standardization schedule).

| arm | v3-original (frozen mu,sd @ epoch 0) | TRACK-EPOCH (re-fit every epoch) | TRACK-FINAL (+ final re-fit pass) |
|---|---|---|---|
| **full** | **0.350** `[.35,.35,.35]` **COLLAPSED** (pred_max 1.00) | **0.636** `[.770,.583,.553]` non-collapsed (pred_max 0.44) | **0.644** `[.787,.577,.570]` non-collapsed (pred_max 0.42) |
| **frozen_k** | 0.646 `[.657,.583,.697]` non-collapsed | **0.646** `[.657,.583,.697]` — **bit-identical to v3** (see §2) | 0.647 `[.657,.587,.697]` |
| **shuffle** | **0.350** `[.35,.35,.35]` **COLLAPSED** (pred_max 1.00) | **0.579** `[.377,.637,.723]` non-collapsed (pred_max 0.62) | **0.702** `[.713,.663,.730]` non-collapsed (pred_max 0.43) |
| **randk** | 0.400 `[.35,.50,.35]` COLLAPSED (2/3 seeds) | **0.636** `[.557,.603,.747]` non-collapsed (pred_max 0.44) | **0.618** `[.580,.590,.683]` non-collapsed (pred_max 0.42) |
| bptt_ceil (cited) | 0.712 `[.993,.430]` | — (not re-run; standardization-independent) | — |

Per-seed drift `‖K_final − K_random‖/‖K_random‖` (identical substrate/seed streams both variants):
full ≈0.03–0.08, shuffle ≈0.026–0.042, randk ≈0.03–0.034 — the same small (≤8%) drift magnitudes the
referee's oracle-on-drifted-K control scored at ≈1.0. `frozen_k`'s drift is exactly 0.000 by construction
(K never updates in that arm).

**Collapse status, R3 guard (`pred_max > 0.85` on ≥2/3 seeds), reused verbatim:** all of full/shuffle/
randk are **collapsed under the original frozen standardization** and **non-collapsed under BOTH
tracking variants**, in both cases with headroom over the collapse threshold (`pred_max` 0.42–0.62, well
under 0.85). This is the direct, unambiguous part of the result.

## 2. Internal consistency check (built into the design, not an independent result)

`frozen_k` never updates `K`, so its free-pass features are bit-identical at every epoch, so "re-fit
`(mu,sd)` every epoch" re-derives the exact same numbers epoch-0 already had. The `--smoke` self-test
confirms this directly (`lm_hello_v3_precheckA_results_smoke.json`): `v3.train_student`'s frozen_k
accuracy and `train_student_track`'s (TRACK-EPOCH) frozen_k accuracy are **identical to machine
precision** (`IDENTICAL=True`, `W`, `mu` compared `atol=1e-9`), and the dev-tier run reproduces this
bit-for-bit (`0.6566666.../0.5833333.../0.6966666...` in both columns). This is the mechanism doing
exactly what the prereg's EP-cleanliness argument (§2) said it would — a pure change of standardization
chart, verified to be a no-op when there is nothing to track.

## 3. The pre-registered verdict (prereg §4/§5)

`quantum_track = max(std across the 3 arms' 3-seed spreads, floor 1e-3)`; `MARGIN_TRACK = 2*quantum_track`.

| | TRACK-EPOCH | TRACK-FINAL |
|---|---|---|
| `quantum_track` | 0.1473 | 0.1006 |
| `MARGIN_TRACK` | 0.2946 | 0.2012 |
| bar (`frozen_k − MARGIN_TRACK`) | 0.351 | 0.446 |
| full | 0.636 ✓ recovered | 0.644 ✓ recovered |
| shuffle | 0.579 ✓ recovered | 0.702 ✓ recovered |
| randk | 0.636 ✓ recovered | 0.618 ✓ recovered |
| **token** | **REFEREE-CONFIRMED** | **REFEREE-CONFIRMED** |
| existence check (`full > frozen_k+MARGIN` AND `full > shuffle+MARGIN`) | full 0.636 vs frozen_k+margin 0.941 — NO | full 0.644 vs frozen_k+margin 0.848 — NO |
| **existence token** | **EXISTENCE-STILL-CLOSED** | **EXISTENCE-STILL-CLOSED** |

Both tracking variants independently agree: **REFEREE-CONFIRMED / EXISTENCE-STILL-CLOSED.** They do not
disagree in a way that needs adjudicating (prereg §5's disagreement clause is moot).

**Honest caveat on the margin's width.** `MARGIN_TRACK` (0.20–0.29) is much wider than v3's own dev-tier
margin (0.094, from `quantum=0.047`) because the per-seed spread under tracking is larger — e.g. `full`
ranges `0.553–0.770` across the 3 seeds, vs the original collapsed arms' spread of exactly 0 (all three
seeds landing on the identical dead fixed point). A wide margin makes RECOVERED easy to satisfy in the
literal rule, so the qualitative claim should rest on the raw numbers, not the margin alone: **every
drift arm moved from a dead, seed-invariant 0.350/0.400 fixed point to a live, seed-varying 0.55–0.79
band overlapping `frozen_k`'s own 0.58–0.70 band** — that shift is the result, and it is far larger than
any plausible noise floor. The higher seed variance itself is a secondary, disclosed finding: tracking
trades a false floor (guaranteed collapse) for real but noisier competence — expected, since the
standardization now depends on each seed's own idiosyncratic drift trajectory rather than a shared
frozen chart.

**Existence question, read past the token.** `full` vs `frozen_k`: 0.636 vs 0.646 (TRACK-EPOCH, a
statistical tie) and 0.644 vs 0.647 (TRACK-FINAL, also a tie). `full` vs `shuffle`: 0.636 vs 0.579
(TRACK-EPOCH, full nominally ahead) but 0.644 vs 0.702 (TRACK-FINAL, full nominally BEHIND shuffle — the
pairing-broken control outperforms the certified-EP arm on its own point estimate). Nothing in either
variant supports `full` beating both controls; if anything TRACK-FINAL's shuffle > full is a mild
argument for pairing-independence of what small edge exists. **The coupling-learning existence claim
remains untested-as-a-positive on this vehicle**, exactly as the referee said — recovering the readout
answers "was the collapse the substrate or the readout" (readout, confirmed) without automatically
answering "does the coupling-learning rule add anything" (still no).

## 4. The readout headroom sweep (prereg §6): HEADROOM-PARTIAL, with a mechanism

Zero drift, `arm="frozen_k"` only, `v3.train_student` **completely unmodified** — only `cfg["mouth_inner"]`
varied (more steps of the identical certified delta rule; no extra settles, no new formula):

| `mouth_inner` | total delta-rule steps (`epochs=40 × inner`) | mean acc (3 seeds) | vals |
|---|---|---|---|
| 15 (baseline, = v3's committed number) | 600 | 0.6456 | `[.657, .583, .697]` |
| 60 | 2,400 | 0.6622 | `[.670, .607, .710]` |
| 150 | 6,000 | 0.6900 | `[.720, .637, .713]` |
| 450 | 18,000 | 0.7500 | `[.813, .700, .737]` |
| oracle (logistic regression, same frozen features, cited) | — | 0.9933 | — |

Monotone, real, but slow: 30× the optimization depth buys +0.10 accuracy and still leaves a 0.24 gap to
the oracle — **HEADROOM-PARTIAL** (moves meaningfully, does not close; the pre-registered `HEADROOM-CLOSED`
bar, `>= 0.943`, is not met, and the trend has not visibly plateaued at 450, so more steps would likely
buy a bit more, but not for free — this was not swept further because it stops being "cheap").

**Why there is a real ceiling here — checked two ways, not just asserted.** First, algebra on the
already-gradchecked closed form (`ep_grad_closed_flat`, `lm_hello_v3.py:449-458`): the mouth's task cost
is `L_a = 1 − 1[a=y]` (`emt.token_cost`), so `C = E[Σ_a p_a L_a] = E[1 − p_y]` under the Gibbs policy
`p = softmax(β·u)`; substituting `L_a − L̄ = p_y − 1[a=y]` gives, at the true class,
`∂C/∂u_y = −β·p_y·(1−p_y)`. This was checked numerically against the actual `ep_grad_closed_flat`
output over a sweep of true-class logits (`coef_y` matches `−β·p_y(1−p_y)` to machine precision at every
point tested) — the formula is exact, not a guess. Compare the oracle's loss (standard softmax
cross-entropy on the identical features, `reservoir_flux_probe:711-729`): its gradient at the true-class
logit is `p_y − 1`, magnitude ≈1 whenever confidently wrong; the mouth's `p_y(1−p_y)` is bounded by 1/4
and shrinks toward 0 at BOTH `p_y→0` and `p_y→1`, and the update carries **no weight-decay/regularization
term** on `W, b` at all — an unregularized, saturating-gradient delta rule.

Second, this was instrumented directly on a real training run (`full` arm, dev config, seed 0, the ORIGINAL
frozen-standardization vehicle that collapses to 0.350) to see which regime it actually operates in, since
the algebra alone does not say whether `p_y` ever reaches the saturating tails in practice. It does, fast
and hard: per-training-example `p_y` spreads from a tight band around 1/3 at epoch 0 to `[0.0008, 0.998]`
by epoch 15 and stays there (epoch 39: `[0.00076, 0.998]`) — some training examples become essentially
perfectly confident, right or wrong, within the first third of training. Simultaneously the raw decision
scale `max|u|` grows **without bound**: `0.75 → 3.5 → 108 → 165 → 226` at epochs `0/5/10/15/39` — a
>300× escalation over 40 epochs, with no sign of leveling off. This is the classic unregularized-logistic
runaway (once a fixed, finite training set — here `n_train=240` — becomes even partially separable in
feature space, gradient descent on ANY loss of this shape drives `‖W‖→∞` chasing ever-higher training
confidence); nothing in the delta rule's update law caps it. **The held-out collapse is this runaway
landing on a degenerate boundary**, not a stalled optimizer: training confidence keeps climbing while
generalization collapses to a single fixed class.

This resolves cleanly against the `frozen_k` headroom sweep (same table, static features, zero drift):
there, MORE of the identical unregularized rule does not collapse anything — `pred_max` stays 0.38–0.46
throughout, and held-out accuracy climbs monotonically 0.646→0.750 as steps increase. **The runaway is
benign when the features are stationary** (it converges toward a genuine, if oracle-inferior, decision
surface) **and catastrophic when the features are moving under a frozen normalization** (the runaway
chases a target that is itself an artifact of stale rescaling, landing on a boundary that generalizes to
nothing). This is a sharper, empirically-grounded version of the referee's Part-2 recommendation "the
readout must be stronger than a delta-rule mouth": stronger should mean *regularized* (bounded weight
growth) and, per the algebra, ideally a loss whose gradient does not vanish when confidently wrong — not
merely more parameters or more steps. The two pieces (exact-but-saturating gradient shape; unregularized
runaway confirmed on a real run) are each individually verified here; their combination is offered as the
explanatory mechanism, not re-certified end-to-end by a dedicated ablation (e.g., an L2-regularized or
cross-entropy-style mouth update was not built or tested — that is future work, not this pre-check).

## 5. What this fixes in the v4 design

1. **The referee's readout-side diagnosis is confirmed, not just plausible.** v4 (and any future
   drift-training K-arm on this substrate family) MUST NOT freeze standardization against a moving
   substrate; per-epoch re-fit is the minimum viable fix and it is cheap (no algorithm change, no new
   gradcheck, ~30 lines).
2. **The substrate-fragility narrative in the v3 prereg (§13.3, "knife-edge FRAGILE to any K motion")
   is retired.** Nothing in this run supports it; every drift arm recovers to the `frozen_k` band once
   the readout tracks. v4 should carry forward "freeze the instrument (N1), learn elsewhere (N2)"
   (referee Part 2, C1–C3) on its own merits (the EP-legality argument, Cancellation, the
   learned-placement-vs-shuffle result), NOT on the refuted premise that N1's flux is fragile to its own
   slow learning — it is not; the readout was.
3. **Recovering the readout is necessary but not sufficient for an existence proof.** v4's task/vehicle
   selection still needs a regime where a frozen random reservoir is provably insufficient (the referee's
   C5 / `BINDING-SURVIVES-RESERVOIR` pointer) — this vehicle's gappair task is not that regime, tracking
   or not; `full` ties `frozen_k` and does not clearly beat `shuffle` in either variant.
4. **The readout itself should not be the certified affine delta-rule mouth if the v4 vehicle needs a
   confident, well-separated decision.** §4's mechanism argues for a stronger decision rule (or at least
   a loss reformulation with non-vanishing wrong-answer gradient) as a first-class v4 design choice, not
   an afterthought — consistent with, and now mechanistically deeper than, the referee's ancillary
   convergence (ii) ("the readout is the repeatedly-confirmed failure locus").
5. **No change to the K-learning rule's status.** T1/T3 truncations, the `KSTEP_CAP` trust region, and
   the per-window EP contrast are all untouched and unimplicated by this pre-check; this result is
   entirely about the mouth's coordinate frame and loss shape, not the coupling-learning estimator.

## 6. Disclosed deviations / caveats (mirrors prereg §8, resolved)

- **D-PCA-1 (realized).** TRACK-EPOCH's returned `(mu,sd)` is one `KSTEP_CAP`-bounded step stale
  relative to the final `K`; TRACK-FINAL removes this and both are reported — they agree on the token,
  disagreeing only in point estimates within noise (e.g. shuffle 0.579 vs 0.702).
- **D-PCA-2 (realized).** The headroom sweep is orthogonal (zero drift, `frozen_k` only, unmodified
  `v3.train_student`) and does not bear on the drift-tracking verdict; reported separately (§4).
- **D-PCA-3 (realized).** No new gradcheck was run; §4's mechanism argument is algebra on the
  already-gradchecked closed form (`gradcheck_mouth_flux`, cos>0.999, in the committed calibration
  artifacts), not a new empirical certificate.
- **D-PCA-4 (realized).** `bptt_ceiling`/`majority`/`pooled`/latch-probe numbers are cited from
  `lm_hello_v3_results_dev.json` verbatim, not re-measured.
- **D-PCA-5 (realized).** Dev tier only (3 seeds); no frozen token is emitted; a frozen verdict for
  LM-HELLO-V3 (any interpretation, tracking or not) still requires separately-assigned fresh
  FATAL-capable referees.
- **New, not pre-registered:** the headroom sweep was not extended past `mouth_inner=450` (18,000 steps)
  once the trend was clearly monotone-but-slow and the "cheap" budget (prereg §6) had been spent (~8 min
  wall time for the whole sweep); a full closure attempt (if wanted) would need either many more steps or
  the loss-shape change argued in §4, not just more of the same.
- **New, not pre-registered (D-PCA-6):** the §4 mechanism claim was checked two ways before being
  written down, per the repo's "never cite what you haven't verified" rule — (i) the closed-form
  `coef_y = −β·p_y(1−p_y)` was checked numerically against `ep_grad_closed_flat`'s actual output over a
  logit sweep (exact match), and (ii) a real training run (`full` arm, seed 0, original frozen-standardization
  vehicle) was instrumented to log per-epoch `p_y` range and `max|u|`; both are reported in §4 with the
  actual numbers, not asserted from algebra alone. This diagnostic script is scratch/throwaway (not part
  of the committed rig; it duplicates `train_student`'s loop with added logging) and is not saved as a
  deliverable — its numeric results are reproduced verbatim in §4 for anyone who wants to re-run it.
- **Runtime:** TRACK-EPOCH+TRACK-FINAL dev run 1871s (~31 min); headroom sweep 462s (~8 min); both on the
  M1 box, foreground-polled per protocol, no background monitors left running.

## Files

- Prereg: `docs/LM_HELLO_V3_PRECHECKA_2026-07-18.md`
- Rig: `experiments/lm_hello/lm_hello_v3_precheckA.py`
- Results: `experiments/lm_hello/lm_hello_v3_precheckA_results_dev.json`,
  `experiments/lm_hello/lm_hello_v3_precheckA_headroom.json`,
  `experiments/lm_hello/lm_hello_v3_precheckA_results_smoke.json`
- Logs: `experiments/lm_hello/precheckA_dev.log`, `experiments/lm_hello/precheckA_headroom.log`
- Checkpoints: `experiments/lm_hello/v3_precheckA_ckpt/` (`track_epoch/`, `track_final/`, `headroom/`)
- Cited, unmodified: `experiments/lm_hello/lm_hello_v3.py`, `experiments/lm_hello/lm_hello_v3_results_dev.json`,
  `docs/REFEREE_LM_HELLO_V3_2026-07-18.md`, `docs/LM_HELLO_V3_PREREG_2026-07-18.md`
