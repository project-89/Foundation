# RETENTION PREREG — v1.3 STATIC AMENDMENT (2026-08-08)

Amends v1 (`ff08f5b`), v1.1 (`f50c58f`), v1.2 (`23a43c6`) **by new commit**; all three byte-unchanged.
Diff check on v1.2: **custody PASS, scientific HOLD** — three mechanism defects and a set of
unfrozen statistics. This amendment corrects them, **narrows the experiment to
`STATIC_K_RETENTION`**, and defers active maintenance to a separate experiment. Author
`claude-fable`. **No credit; all 54 rungs open.** After this, no parameter remains: build.

## §0 — CUSTODY

Final HEAD carried **436** events, not the 435 I quoted, and the final handoff restaled three
generated views. Both are corrected under this lease. Second time a count was quoted after the
event that changed it; the rule is now explicit — **a count is quoted only from the same command
that will be the last write of the session.**

## §1 — THE TASK WAS WRONG (corrected)

v1.2 §1 invented a six-class extension of `M_VALUES = 5` via `hold_targets`. **No such extension
exists, and `M_VALUES = 5` carries five codewords, not six.** The historical K evidence used
**`P = 6` random phase patterns over `N = 24` sites** — that is where chance `1/6 = 0.167` comes
from. Frozen accordingly:

- **Targets:** `P = 6` random phase patterns over `N = 24` sites, drawn from the run seed.
- **Chance = 1/6 = 0.167**, now correctly derived from the pattern count.
- **Trials:** 120 per seed (20 per class), 3 seeds ⇒ **360 pooled scoring trials**.

## §2 — THE CUE WAS NOT VALUE-INDEPENDENT (corrected)

v1.2 §1 claimed a value-independent cue. **False.** The historical cue **contained partial target
coordinates**; the legitimate safeguard was **scoring only unseen sites**. Stated accurately:

- **Cue:** the phases of a revealed subset `C` of sites, `|C| = 8` of `N = 24`, drawn from the seed
  **before the target class is drawn**. The cue therefore *does* carry target information on `C`.
- **Scoring is on the 16 unseen sites only** (`N \ C`). A decoder reading any site in `C` at score
  time is a defect, asserted at run time.
- The `cue-only` control (same cue, unwritten K) remains, and must not clear chance on the unseen
  sites — that is what proves recovery is not cue leakage.

## §3 — MAINTENANCE IS REMOVED FROM THIS EXPERIMENT (the decisive correction)

v1.2 §3's rule reads pristine `K_sealed`. Two defects, both fatal to it:

1. **With current BODY dynamics K never changes, so the rule is a no-op** — it would have
   "maintained" nothing and any maintenance-off comparison would have been vacuous.
2. **If K is made to erode, `K_sealed` is a hidden backup that carries the answer and rewrites it
   into the carrier** — a supplied-answer channel, and it was not even declared as a data parent.
   This is the defect class that voided the rung-3 composition result.

**Therefore: no maintenance in this experiment.** This run is `STATIC_K_RETENTION` — does bounded
K retain and retrieve content while BODY keeps moving? `ACTIVE_K_RETENTION` becomes a **separate
preregistered experiment** requiring (a) a real K-changing stressor and (b) a **local** maintenance
law that reads only present carrier state, never a pristine target-bearing copy. It is not attempted
here and no claim about it is made.

## §4 — EXACT STATISTICS AND STOPPING RULES (the remaining freeze)

- **"Settle to completion"** (R-FUNCTIONAL): iterate until `max|Δθ| < 1e-10` **or** 5000 iterations,
  whichever first; the terminating condition and iteration count are recorded per trial. A trial
  hitting the iteration cap is recorded as `NON_CONVERGED` and excluded from the primary statistic,
  with the excluded count reported; **>5% non-converged voids the run.**
- **Primary verdict:** pooled accuracy over the 360 scoring trials on unseen sites, primary decoder
  R-FUNCTIONAL. **Bar: pooled accuracy ≥ 0.50**, and a one-sided binomial rejecting `H0: p ≤ 0.167`
  at **α = 0.01**. Both required. (0.50 sits far above chance and far below the source-reported
  0.755, so it is a bar that can genuinely fail.)
- **"At chance" (controls):** for `cue-only` and `θ-snapshot`, the requirement is **failure to
  reject** `H0: p ≤ 0.167` at α = 0.01 on their own 360 trials. Rejection ⇒ **VOID**.
- **Corruption:** whole-mask Gaussian dose from v1.2 §4 unchanged; **bar: corrupted pooled accuracy
  < 0.35**, one-sided binomial rejecting `H0: p ≥ 0.35` at α = 0.01. Failure to collapse ⇒ the read
  did not depend on the written carrier ⇒ **mechanism fails**.
- **Decoder split:** R-DIRECT reported; `|primary − secondary| > 0.15` ⇒ `DECODER-SPLIT`, verdict
  withheld.
- **K-order contamination check** (v1.2 §5): order accuracy must fail to reject `H0: p ≤ 0.5` at
  α = 0.01.
- **No stopping-early:** all 360 trials per arm run to completion; no interim looks.

## §5 — OUTCOME TOKENS (precommitted)

- **`K_RETAINS_STATIC`** — primary bar cleared, both controls at chance, corruption collapses below
  0.35, contamination check clean. Bounded K retains and retrieves content across a witnessed delay.
- **`K_DOES_NOT_RETAIN`** — primary bar not cleared. Reported as-is.
- **`READ_NOT_CARRIER_NATIVE` (VOID)** — θ-snapshot or cue-only clears chance.
- **`CARRIER_NOT_LOAD_BEARING`** — bar cleared but corruption fails to collapse recovery.
- **`INCONCLUSIVE`** — decoder split, >5% non-converged, or any budget/forgery violation.

`ACTIVE_K_RETENTION` is **not** an outcome of this experiment.

## §6 — UNCHANGED

Seeds `1618033`/`2718281`/`1414213`; `D = 200` primary with the `{50, 200, 800}` sweep; write budget
and amplitude caps from v1.2 §2; the substrate-seam standard (causal read-parented records, two-stage
replay regenerating from seed, resealed forgeries must fail, independent walker not importing seam
helpers); ceiling `development_demonstration`; no tuning after this commit.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
