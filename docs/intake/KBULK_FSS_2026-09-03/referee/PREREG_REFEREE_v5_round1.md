# Referee report — PREREG_KBULK_FSS_v5_DRAFT.md

Referee: fresh, FATAL-capable, prereg stage. Every number recomputed (`scratchpad/opus_referee/`).
No frozen file touched; no seed re-rolled.

## VERDICT: FATAL — three kills, all fixable in a v5.1 with no new physics and no new runs.

## Verified
- **§2's firing table is real.** An independent reimplementation of the registered rule over
  `gate8_*.json` reproduces **all 16 rows exactly** — fire step, w, B_fire, diff, tail slope (A s1
  88,999/w43/1.6062/+0.0064/+0.0018; C2′ s8 254,999/w126/1.4983/−0.0049/**+0.0132**).
- **Both static bands are right.** Plateau at L = 16…48: L/4 κ(5.893) = 0.9964 (half-range 0.0011,
  reproducing v4's pin 0.9965 ± 0.0012); L/3 0.9936 (0.0032); ±1% edges L/4 [5.867, 5.940], L/3
  [5.883, 5.960]. Ring mismatch confirmed (`kbulk_fss.py:637,699` vs `191_…py:284`).
- **LT-191 cost *structure* is right:** 1 + 15 + 14 = 30 dense `eigh`, N = 2L³ (`:492,555,627`, `:573-574`).

## FATAL

1. **§1/§4 — two falsification bands, no primary.** §1 promises v5 "names which one each prediction uses";
   §4 registers both ([5.881, 5.960] L/3; [5.867, 5.941] L/4) and names neither. My recomputation puts the
   edges 0.016–0.020 apart ≈ 0.6 δ_r: r̄* = 5.95 passes on L/3 and fails on L/4; 5.87 the reverse. An
   unregistered post-hoc choice of object at the falsification edge — §0.1 wrong-object at the one place
   the prereg claims to be falsifiable. **Fix:** name one radius as primary (preferably run Q4 at the
   driver's L/4 so crossing and consistency condition share a vortex); other reported-only.

2. **§4 — no rule for multiple da₁ = 0 crossings, and the estimator is order-dependent.**
   `estimate_zero_cross` (`191_…py:988-1006`) returns the **first** sign change in list order and never
   looks for another. Up and down sweeps feed r in opposite order, so with ≥ 2 crossings r*_up and r*_down
   are *different roots*: the registered midpoint averages two roots and h_hyst records multiplicity as
   hysteresis. The v3 referee found six crossings in the L=8 da₁ log (K_bulk 1.17–1.96) and "1.654 was
   kept" — the target picked the crossing. The v5 coarse window is 0.50 wide against the reference's
   0.007, so multiplicity is likelier, and the draft leaves the choice to an operator who has 5.893 in
   front of him: the v3 fatal reappearing *inside* the test built to be target-free. **Fix:** register
   "all sign changes in the fine window are reported; > 1 ⇒ `Q4-MULTICROSS-L{n}`, no verdict", and require
   both directions to bracket the same interval before a midpoint is formed.

3. **§2 — τ is the treatment arm's constant applied to the null (Directive #0).** τ = 0.003 is registered
   as "half the measured **Arm A** scatter" and used for both arms. Measured per-run window sd: **A 0.0060,
   C2′ 0.0109**; against each arm's own lag-10 block-difference scatter τ is **0.87 sd (A) but 0.54 sd (C2′)**
   — the null must be twice as stationary in its own noise to be allowed to stop. Measured consequence on the
   frozen runs: stopping bias in κ **+0.0007 (A), −0.0016 (C2′)**, differential **+0.0023 = 23% of δ = 0.010**,
   stable over τ ∈ [0.002, 0.005] (+0.0021…+0.0035) — pointing at Q2-DISTINCT, the registered program prior.
   §0: never pin an arm at a constant calibrated on another rig. **Fix (symmetric):** τ_arm = ½ that arm's own
   measured window sd from a registered calibration stage, or keep one τ and register the measured
   differential stopping bias as a named systematic on the Q2 margin.

## MAJOR

4. **§2 — the Σdt guard is unimplementable as written, with two inequivalent readings.** Of 8,507 recorded
   windows, `sum_dt == 40.0` holds **0 times** (recorded 40.000000000000654); the "i.e. dt sat at dt_max"
   gloss is not equivalent — `dt_end == 0.02` in *every* window, including the 37 (all w = 0) down to
   sum_dt 32.2. One reading never fires (f(L) = 0: v4's NOCONVERGE by floating point), the other never
   bites. Register `Σdt ≥ 40 − 1e-6`. The guard is also **never exercised** — no window outside w = 0 is
   starved at any L — so "not dt-starvable" is untested.

5. **§7 — the cost model omits the CLR half.** Every r point runs 14 × 10,000 `equilibrate_clr` steps in the
   living scan (`:604,762,781`) on top of the warm 60,000 (`:312`); "≈60,000 r-continued" is 200,000, and at
   L = 6 that is ~2× the eigh cost, so the ≤ 6 core-h cap for L = 6, 8 is not conservative. The eigh
   arithmetic also does not close: 176 × 30 × 4.09 s = **6.0 core-h at L = 8**, not "≈4"; my uncontended
   single-thread benchmark gives 0.093 s (N=432), 1.80 s (N=1024), exponent 3.44. The table is a bound in
   neither direction — S0 must time a whole point, not an `eigh`.

6. **§1 — Object II is not the object that produced 5.8927.** `run_lt191_overnight_full.sh` passes
   `--fast_lobpcg` (default on) and `--spec_interval 80` (script default 20) into every `equilibrate_clr`
   call; the v5 flag list omits both while claiming "as `run_lt191_overnight_full.sh` invokes it". Both
   change the equilibrium K field, hence da₁. Name them or state the deviation.

7. **§4/§5 — δ_r is unpowered and its calibration scale is censored.** Both the fine grid ("matched to the
   LT-191 within-L scatter, crossings 5.891–5.898") and δ_r ("4–15× that scatter") rest on a range that is
   **exactly the reference grid span** [5.8910, 5.8980] (`run_lt191_overnight_full.sh:38-45`) — censored at
   both edges, so seed scatter is unmeasured. No Q4 power table is registered (§3's covers Q1/Q2), and
   C1(i) plants N(0, 0.003) = δ_r/10, so it cannot fail. **Fix:** extend S0 to a verdict-excluded
   r*(seed, direction) calibration at L = 6, and register P(PLATEAU | plateau), P(DRIFT | LT-105 shape),
   P(INCONCLUSIVE) at that scatter over planted h_hyst.

8. **§4 — decision-rule gaps.** (a) PLATEAU and DRIFT are jointly satisfiable with no precedence:
   r*(6, 8, 12) = 5.95/5.92/5.895 gives a tight CI on 12−8 inside ±δ_r *and* excluding 0 *and*
   |12−6| = 0.055 > δ_r. (b) The extension grid is downward-only ({4.80…5.55}), so upward drift is
   undetectable by construction; make it symmetric. (c) n = 4 seeds with a percentile bootstrap: simulated
   coverage **0.80**, half-width 0.76 sd against t's 1.59 sd — the undercoverage narrows the CI, and PLATEAU
   is an equivalence test on it, so the error again favours the program prior. Use BCa/t or ≥ 8 seeds.
   (d) `Q4-NO-L12` applies the same δ_r to r*(10) − r*(6), a different lever, unrescaled.

## MINOR

9. **§2 arithmetic.** τ is claimed "≈1.1× the sd of the difference of two independent block means"; m_w has
   lag-1 autocorrelation **+0.27**, so the measured lag-10 block-difference sd is 0.0034 and τ is **0.87 sd**.
10. **§2 disclosure errs both ways.** The composite (fire ∧ tail) passes only **2/16 at −0.015/100k**, 8/16
    at −0.010 — the tail is a better defence than "the only defence" implies — but fails **1/16 at zero
    drift** (6% type-I, on the noisier arm), and `DRIFT-SUSPECT` exclusion conditions on a run's own
    dynamics: carry over v1's fix (κ over all runs vs survivors, flag > 2·SEM).
11. **u_geom = 0.0012 is the L/4 half-range.** On L/3, where §4 states its band, I measure **0.0032–0.0049**.
12. **At L = 8 the calibration data are the verdict data** (same driver, seeds, r). Mitigating: B_fire moves
    ≤ 0.0005 in κ over τ ∈ [0.002, 0.005]; stop time and f(L) are not robust. Register that band.

## What survives
§2's replacement of the max-norm is the right instrument and its table is reproducible. The Q4 *decision* is
genuinely target-free — 16/π² enters only in the consequence, after the token — and that separation is the
draft's best feature; issues 1, 2 and 7 are what stop it being target-free end to end. §8 does not overclaim.
