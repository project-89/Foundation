# LM-HELLO v3 — PRE-CHECK A (referee Rec-2a) — PRE-REGISTRATION

*Does a DRIFT-TRACKING readout recover the v3 K-arms? The empirical validation of the referee's
readout-side diagnosis, before any statistic is read.*

*Rig: `experiments/lm_hello/lm_hello_v3_precheckA.py` (OWN NEW file; `lm_hello_v3.py` and all v1/v2
files are READ-ONLY and untouched — imported as a module, `import lm_hello_v3 as v3`). Packet
`LM-HELLO-V3` (scout, dev-tier addendum; no verdict claimed here — this is a PRE-CHECK, not a frozen
run). Committed BEFORE any arm is scored, per repo discipline (prereg-before-stats).*

**Tiers (never rounded up).** `MEASURED` · `CARRIED` · `DERIVED` · `PROVEN-KERNEL` · `HYPOTHESIS` ·
`DESIGN-CHOICE` · `REFUTED`.

**Status at authoring: DEVELOPMENT-tier pre-check.** This is the referee's costed repair V3-R4
(`docs/REFEREE_LM_HELLO_V3_2026-07-18.md` §(d) table, row V3-R4) plus the cheap V3-R1-adjacent
headroom question named in the same report's §(c) corollary 1. It is not itself a frozen verdict; a
frozen verdict for LM-HELLO-V3 (repaired interpretation) still needs separately-assigned FATAL-capable
referees, per that report's closing line.

---

## 0. Why this exists (read first)

`docs/REFEREE_LM_HELLO_V3_2026-07-18.md` (commit `3e92978`), a fresh-context adversarial referee with
FATAL authority, reproduced every v3 number bit-exactly and then ran one control the author had not
run: an **oracle logistic probe on each drift arm's own final (drifted) K**, freshly standardized.
Result (§(c), reproduced here as the thing under test, not re-derived):

| arm | final relative drift ‖K−K₀‖/‖K₀‖ | delta-rule readout (the arm, frozen-standardization) | oracle on the SAME drifted K |
|---|---|---|---|
| frozen_k | 0.000 | 0.657 | (0.993 at K₀) |
| full | 0.040 | 0.350 (collapsed) | **1.000** |
| shuffle | 0.043 | 0.350 (collapsed) | **1.000** |
| randk | 0.032 | 0.350 (collapsed) | **0.993** |

The oracle re-fits its standardization from scratch on each arm's final-K features; the arm's own
delta-rule mouth uses standardization frozen at epoch 0 (`lm_hello_v3.py:638-642`, `D-V3-11`) while `K`
drifts underneath it for 40 epochs. The referee's diagnosis (§(c)/(d)): **`V3-COLLAPSE` is a
readout-side pathology (stale standardization racing a moving substrate), not evidence that the
substrate's flux competence lives in a narrow K-neighborhood.** The prereg's "knife-edge fragile
reservoir" language is over-attributed; costed repair **V3-R4** names the direct test: *re-run the
K-arms with a drift-tracking readout (per-epoch re-standardization); predicted (from the oracle test)
to recover to >= frozen_k's level.* This file pre-registers that test, plus the adjacent readout-vs-
oracle headroom question the same report's §(c) corollary 1 names as untested (0.657 vs 0.993 on
`frozen_k` even with NO drift at all).

**This is confirmatory, not exploratory craft**: the referee already ran the informative diagnostic
(oracle-on-drifted-K) and named the predicted outcome. Pre-check A asks whether the *cheapest legal
fix* (re-standardization) — as opposed to the oracle's full logistic re-fit, which is not an
EP-legal delta-rule readout — actually delivers that recovery under the SAME certified mouth update
law used everywhere else in v3.

## 1. The question

> Holding the certified per-window EP contrast on `K` (arms a/c/randk) and the certified affine
> delta-rule mouth update EXACTLY as specified in `lm_hello_v3.py` §4/§5, and holding the dev
> configuration, seeds, and task EXACTLY fixed, does replacing ONLY the feature standardization
> (frozen-epoch-0 `(mu,sd)` -> re-fit-every-epoch `(mu,sd)`) recover the drift arms (full/shuffle/randk)
> to at least `frozen_k`'s (tracking) level? And, once recovered, does `full` now separate from
> `frozen_k`/`shuffle` (the existence question the referee says was never actually tested)?

## 2. What changes, and what does NOT (the ONE legal change, argued)

**Unchanged, verbatim, imported read-only from `lm_hello_v3.py`:** `Task`, `SubstrateV3`, `EarEmb`,
`free_pass`/`window_features`/`feat_offsets` (the flux features), `ep_grad_closed_flat` /
`mouth_u_flat` / `expected_loss_flat` (the certified affine mouth EP closed form),
`make_nudge_flux`/`k_contrast_batch`/`dHdW_batch` (the certified per-window K contrast, `ep_window`
idiom), `score_student`, `reservoir_flux_probe`, `bptt_ceiling`, `make_config("dev")`, `KSTEP_CAP`,
`NUDGE_FMAX`, the teacher, the pulse mechanism (off at this config), and the arm semantics (shuffle
breaks only the K-nudge pairing; the decoder always trains on true teacher targets — v3 docstring
note). **No update law, no gradient formula, no learning rate, no epoch/inner-step count, no trust
region, no seed, no bar, no floor is touched.**

**The one change:** in `train_student` (`lm_hello_v3.py:610-675`), `(mu, sd)` are computed ONCE at
epoch 0 from that epoch's free-pass features and then held constant while `K` (and hence the true
feature distribution) drifts for the remaining epochs (`:638-642`, the `if mu is None:` guard). The
new rig's `train_student_track` removes that guard: **`(mu, sd)` are recomputed from the CURRENT
epoch's own free-pass features every epoch**, with the identical dead-feature floor
(`sd = where(sd<1e-3, 1.0, sd)`) carried verbatim. Two labeled variants:

- **TRACK-EPOCH (primary, the pre-registered bar).** `(mu, sd)` re-fit every epoch from that epoch's
  train-set features (computed under that epoch's *pre-update* `K`); the returned mouth for scoring
  uses the LAST epoch's `(mu, sd)` (one K-update stale relative to the returned final `K`, since the
  epoch loop computes features, re-standardizes, trains the decoder, THEN updates `K` — an unavoidable
  and disclosed one-step lag, bounded by one trust-region-capped step, `KSTEP_CAP=0.005 * ||K_random||_F`).
- **TRACK-FINAL (secondary, labeled).** Same as TRACK-EPOCH throughout training, PLUS one additional
  re-fit pass after the full epoch loop: a fresh `free_pass` at the FINAL trained `K`, a fresh
  `(mu, sd)` from those features, and `mouth_inner` additional delta-rule-only steps (K held fixed for
  this pass) in the new coordinate frame. This removes the one-epoch staleness and is the closest
  legal analog to "retrain the readout on the final K" (referee §(d) V3-R4 alternate phrasing).

**Why this is a local feature-preprocessing choice, not a learning-signal change (the EP-cleanliness
argument the referee's V3-R2/R4 both invite).** The mouth update is the certified closed form for an
**affine-in-parameters** decoder: `u = F'@W + b`, `∂<L>/∂W = beta*E[F' p (L-Lbar)]` — this holds for
ANY invertible affine reparametrization `F' = (F-mu)/sd` of the SAME raw features `F`, which is exactly
how `lm_hello_v3.py` already treats it (`D-V3-11` docstring: "an affine reparametrization — the
certified algebra is basis-independent"; the K-nudge already converts back with `Wr=W/sd,
br=b-(mu/sd)@W` so `u(theta)` is IDENTICAL in both bases regardless of which `(mu,sd)` is current).
Re-fitting `(mu,sd)` at a NEW epoch is the same operation the rig already performs once (at epoch 0);
performing it every epoch changes *which* affine chart the identical certified update is expressed in,
not the update rule, its gradient, its estimator, or what is being learned. It uses only the current
epoch's OWN features (already computed for the free pass; no additional information, no held-out
peeking, no extra settle). It is the textbook definition of a "legal feature-preprocessing choice":
the oracle probe the referee ran already does exactly this (`reservoir_flux_probe:711-729` fits
`mu,sd` from whatever features it is given at call time) — precheck A puts the EP-legal delta-rule
mouth on the same footing, nothing more.

**What stays a real (disclosed) approximation, unaffected by this change:** the K-contrast estimator's
T1 (carry-credit) and T3 (pi0/path-credit) truncations (prereg §5) are UNCHANGED — re-standardization
touches only the mouth's input coordinates, not which quantities the K-nudge is allowed to differentiate.

## 3. Arms, seeds, config — IDENTICAL to the frozen v3 dev anchors

`make_config("dev")` verbatim: `C=M=3, T=8, g=1, N=(10,10,12), settle_iter=60, beta=0.02, lr_mouth=0.01,
lr_k=0.15, epochs=40, n_train=240, n_heldout=300, mouth_inner=15 (default), KSTEP_CAP=0.005`. Same
`Task(seed=0)`, same teacher (`seed=0`), same 3 seeds `[0, 1, 2]` for substrate/init. Arms: **full**
(a), **frozen_k** (b), **shuffle** (c), **randk** (the post-hoc localization control already implemented
in `v3.train_student`, arm-dispatch `"randk"`, `lm_hello_v3.py:650-657` — reused verbatim, not
reimplemented). `bptt_ceil` and `majority`/`pooled`/`floor` are NOT re-measured (they do not depend on
the readout's standardization schedule; the committed `lm_hello_v3_results_dev.json` anchors are cited
directly). `frozen_k` is expected to reproduce v3's committed number **bit-for-bit** under TRACK-EPOCH
(its `K` never moves, so its free-pass features are identical every epoch, so "re-fit every epoch"
re-derives the SAME `(mu,sd)` epoch 0 already had — this is a built-in internal consistency check, not
an independent result, and is reported as such).

## 4. Pre-registered bar (stated as a number, before any arm is scored)

Let `quantum_track = max(std_full, std_frozen_k, std_shuffle across the 3 seeds, floor 1e-3)` computed
from the TRACK-EPOCH run itself (the same convention as v3's own `MARGIN = 2*quantum`,
`lm_hello_v3.py` dev_cmd). Define `MARGIN_TRACK = 2 * quantum_track`. For each drift arm
`x in {full, shuffle, randk}`:

- **RECOVERED(x)**: `x` is non-collapsed (R3 collapse guard, `pred_max > 0.85` on `>=2/3` seeds ⇒
  collapsed, reused verbatim from `lm_hello_v3.py:summarize`) AND `mean(x) >= mean(frozen_k) - MARGIN_TRACK`.
- **NOT-RECOVERED(x)**: collapsed, or `mean(x) < mean(frozen_k) - MARGIN_TRACK`.

## 5. Pre-registered outcomes (both-way, honest either way)

- **REFEREE-CONFIRMED**: RECOVERED holds for all three of {full, shuffle, randk} under TRACK-EPOCH.
  The referee's readout-side diagnosis is empirically validated: the collapse was standardization
  staleness, not substrate fragility; v4's readout must track drift. Report separately, honestly,
  whichever obtains:
  - **EXISTENCE-REOPENED**: `mean(full) > mean(frozen_k) + MARGIN_TRACK` AND
    `mean(full) > mean(shuffle) + MARGIN_TRACK`, full non-collapsed — the coupling-learning existence
    question (never actually tested per the referee) now has a first affirmative reading under this
    vehicle+readout combination. This would be the headline, if it obtains.
  - **EXISTENCE-STILL-CLOSED**: full recovers (non-collapsed, >= frozen_k - MARGIN_TRACK) but does NOT
    clear frozen_k and/or shuffle by MARGIN_TRACK — i.e. the readout fix rescues competence but the
    coupling-learning-adds question remains open/negative (V3-RESERVOIR-SUFFICIENT- or
    V3-PAIRING-INDEPENDENT-flavored, using the v3 token semantics for the report prose, NOT re-emitting
    those machine tokens here since this is a dev-tier pre-check, not the gated verdict path).
- **PRECHECKA-PARTIAL**: RECOVERED holds for some but not all of {full, shuffle, randk}. Report which,
  and inspect whether the pattern tracks drift magnitude (`‖K-K0‖`) or arm identity — a partial recovery
  that is NOT explained by residual staleness would itself be informative (e.g. it would suggest a
  second, undiagnosed failure mode).
- **REFEREE-REFUTED**: RECOVERED fails for all three. The referee's readout-side localization is wrong
  (or incomplete) — report the residual collapse pattern (pred_max, feat_std, per-seed diagnostics) and
  what it implies: either drift genuinely degrades the substrate's flux beyond what re-standardization
  can track (contradicting the oracle-on-drifted-K result, which would need re-examination), or a
  DIFFERENT readout-side pathology remains (e.g., the one-epoch staleness in TRACK-EPOCH, tested
  directly by comparing against TRACK-FINAL: if TRACK-FINAL recovers where TRACK-EPOCH does not, the
  failure was staleness-of-degree, not staleness-of-kind, and TRACK-FINAL is the honest headline).

TRACK-FINAL is adjudicated by the identical rule (§4) with its own `quantum_track`/`MARGIN_TRACK`
computed from its own 3-seed spread, reported alongside TRACK-EPOCH — NOT used to cherry-pick the
better-looking variant; both are reported, and if they disagree the disagreement is the finding.

## 6. The second referee gap, closed if cheap (§(c) corollary 1: the readout is weak even at zero drift)

The referee's frozen-standardization control already shows `frozen_k` (delta-rule, EP-legal) = 0.646
vs the oracle (logistic-regression-to-convergence on the SAME frozen features) = 0.993 — a 0.34 gap
that exists with NO drift at all. Pre-registered cheap test: **sweep `mouth_inner`** (the existing
`cfg.get("mouth_inner", 15)` hook in `lm_hello_v3.py:630/646`, unmodified — calling `v3.train_student`
verbatim with a larger `mouth_inner`, no new code path) at `mouth_inner in {15 (baseline, cited from
the committed JSON), 60, 150, 450}`, `arm="frozen_k"`, epochs/lr_mouth/all else unchanged, 3 seeds. This
is still the IDENTICAL certified delta rule, more iterations of it (`inner` steps are cheap
vectorized ops on an already-computed free-pass; no extra settles, no extra wall-clock beyond the
baseline's ~35s/seed). **HEADROOM-CLOSED** if the best swept mean `>= oracle(0.993) - 0.05`;
**HEADROOM-PARTIAL** if it moves meaningfully toward 0.993 without reaching the band;
**HEADROOM-FLAT** if additional iterations do not move the number (a ceiling of the delta-rule
functional form itself, not an optimization-budget artifact — informative either way for v4's "the
readout must be stronger than a delta-rule mouth" recommendation, referee Part 2 "ancillary
convergences" (ii)).

## 7. CLEAN_RIG_STANDARD checklist (`lattice_engine/docs/CLEAN_RIG_STANDARD.md`)

1 held-out split: unchanged, inherited from v3 (train seed 100 / held-out seed 300, disjoint). 2 causal
masking: n/a, inherited (label is a function of input only). 3 leakage gate: `shuffle` arm is the
pairing-leak gate, unchanged. 4 cross-distribution: out of scope, inherited (single generator; this is
a readout-instrument pre-check, not a new existence claim). 5 confound ablations: `randk` isolates
"any drift" from "EP-directed drift", unchanged; `frozen_k` isolates "no drift at all" — both reused
verbatim. 6 live regime at probe time: unchanged (flux features ARE the regime probe; collapse guard
live in every scored arm here too). 7 measure the intermediate: this WHOLE pre-check IS an
intermediate-localizing control per the referee's own item-7 argument (§(c)) — it separates
"readout stale" from "substrate fragile" the same way the oracle-on-drifted-K control did, but using
the actually-EP-legal mouth instead of an oracle. 8 pre-registered decision rule: §5/§6 above, with
named falsifying branches (REFEREE-REFUTED; HEADROOM-FLAT). Rules 9/10: every file:line cited above was
opened and read this session; this document, `lm_hello_v3.py`, and `docs/REFEREE_LM_HELLO_V3_2026-07-18.md`.

## 8. Disclosed deviations / caveats

- **D-PCA-1** TRACK-EPOCH's returned `(mu,sd)` for scoring is one K-update stale relative to the
  returned `K` (§2); bounded by one `KSTEP_CAP`-capped step; TRACK-FINAL removes this lag and is
  reported alongside, not in place of, TRACK-EPOCH.
- **D-PCA-2** The `mouth_inner` sweep (§6) reuses `v3.train_student` completely unmodified — it is not
  part of the drift-tracking rig; it is a separate, independent, orthogonal cheap check (zero drift,
  arm=`frozen_k` only) of a DIFFERENT referee-named gap (readout weakness, not readout staleness).
- **D-PCA-3** No new gradcheck is required: the mouth's closed-form update is untouched algebra: the
  change is only in which `(mu,sd)` numbers are substituted into an already-gradchecked-exact formula.
  The `k_contrast_batch` raw-space conversion (`Wr=W/sd, br=b-(mu/sd)@W`) is exercised with a
  DIFFERENT, per-epoch-updating `(mu,sd)` than v3 used, but is the SAME formula v3 already runs every
  epoch (v3 just happened to feed it a constant `(mu,sd)` after epoch 0) — no new formula, so no new
  gradcheck is claimed; the existing mouth/K gradchecks (`lm_hello_v3_calib.json`) remain the
  applicable certificates for the update laws themselves.
- **D-PCA-4** This file does not re-run `bptt_ceiling`, `majority`, `pooled`, or the latch probe — none
  depend on the readout standardization schedule; they are cited from the committed
  `lm_hello_v3_results_dev.json` verbatim.
- **D-PCA-5** Dev tier only (3 seeds); no frozen token is emitted or claimed by this file or its rig; a
  frozen verdict for LM-HELLO-V3 (any interpretation) still requires separately-assigned fresh
  FATAL-capable referees, per `docs/REFEREE_LM_HELLO_V3_2026-07-18.md`'s closing line.

---

*Committed before any arm in this pre-check is scored. The authoring agent runs `--smoke`, `--dev`,
and `--headroom` only; no verdict-gate, no `--confirm-verdict` path exists in this rig, since this is
explicitly a development-tier pre-check, not a candidate freeze.*
