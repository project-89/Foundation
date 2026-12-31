---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-006b-001
version: 1.0.0
last_updated: 2026-12-18
status: active
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-006b-001
    relationship: reviews
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-006-001
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CB-006B, confirmation, adversarial review, Astra, compact cavity clocks, tidal bias]

# SYNCHRONIZATION
last_sync: 2026-12-18
sync_notes: CB-006B disjoint rehearsal and pre-run adversarial audit log.
---

# CB-006B Pre-Run Rehearsal & Adversarial Audit Log

## Motivation from CB-006 Post-Lock Autopsy

CB-006 passed `9/9` integrity gates (`min_K_all = 1.3576`, zero collapses) and `9/10` Holm-Bonferroni tests (`V1 = PASS`, `V3 = PASS`), missing `V2` solely on `H6` (`11/16`, `p_Holm = 0.1051`). Post-lock Rayleigh decomposition (`metric_followup.py`) proved (`R = 0.9997`) that the `lapse` control exceeded `1.06` on 5 blocks solely because Clock A's leaky zero-center shell defect `(0, 7.5)` (vs Clock B `(9, 16.5)`) at `y = +4` sampled the `5.58×` deeper `y = 3` inner ring of the Yukawa-screened living bowl (`+4.40%` deterministic tidal bias; zero-tidal uniform shift gave `1.000000`). CB-006B keeps CB-006's exact unchanged C99 engine, Lean proofs, calibration/flying/freefall/ruler routines, and all `H1–H7` and `G1/G2/G3/G5/G6` thresholds intact, upgrading ONLY the H6 cavity clocks to tightly confined matched-barrier defects `(0.5, 60.0)/(9.5, 69.0)` (`99.83%` center-site weight, strongly suppressing tidal sensitivity) at `y = +3` vs `+16`, plus an explicit C99 time-domain zero-tidal uniform-shift clock control inside `G6`.

## Stage 1 — Disjoint 2-Block Rehearsal (`stages 111, 112, 115, 116`) & Pre-Run Audit

- **Disjoint 2-block rehearsal (`metric_confirm_rehearse.py`, stages `111, 112, 115, 116`, zero contact with CB-006 `{0..6, 90..95}` or CB-006B live `{21, 22, 25, 26}`):**
  - **Runtime:** `207.72s` (`3m28s`: primitives `0.10s`, setup `10.25s`, calib `27.28s`, bowls `17.54s`, blocks_v2 `110.79s`, controls/static `40.61s`); projected 16-block runtime on 8 cores: `~6–7 minutes`.
  - **Integrity gates:** **`5/5 PASS`** (`G1, G2, G3, G5, G6` all `True`, `verify_receipts` + `audit_receipts` **`AUDIT_OK`**, `7` manifest files excluding non-manifest `timings.json`).
  - **Compact clock apparatus (`setup_meta`):** `mu_A = (0.5, 60.0)`, `mu_B = (9.5, 69.0)`, `y = +3` vs `+16`, `dt = 0.020`, `T = 60.0`, `center_v2_weight = 0.99830`, `fA = 0.90606`, `fB = 0.37651`, exact analytical `dual` split `= 1.3847037217171925`, deterministic `v11` SHA-256 `= 2a8e808b5838a7f292866377af39d4c22f01c51d76a3dacf66cff07c45688f08`.
  - **Zero-tidal uniform-shift C99 clock control (`G6`):** `dual = 1.384197` (`0.037%` error vs exact), `lapse = 0.999700` (`0.030%` error vs `1.0`), `max_Hmod_drift = 2.51e-12 << 1e-7`.
  - **Rehearsal observables (`2/2` on ALL `7/7` hypotheses `H1..H7`):**
    - `H1`: `delta_XY_fixed_beta = +0.2959 [+0.2910, +0.3008]` (`eq_path = +0.4092`) (`2/2`).
    - `H2`: `null dual/lapse = 1.6028×`, `Born_dual err = 0.112%`, `dT18 dual/lapse = 4.84×` (`2/2`).
    - `H3`: `wep_fly = 3.31%`, `Born_dual err = 0.157%`, `dual/Born_lapse = 1.270×` (`2/2`).
    - `H4`: `mass_heavy` `lapse dT12 = -2.38e-5, dT18 = -2.30e-5` (EARLY) vs `dual dT12 = +6.65e-6, dT18 = +7.55e-6` (LATE) (`2/2`).
    - `H5`: `ff_wep_dual = 1.103%`, `dual_vs_lapse = 2.037%` (`2/2`).
    - `H6`: `clk_dual_split = 1.38429 [1.38429, 1.38429]` (`0.030%` vs exact `1.38470`), `clk_lapse_split = 1.00394 [1.00326, 1.00461]` (`0.39%` from `1.000`) (`2/2`).
    - `H7`: `ruler_slope_dual = +0.496304` (`lapse = -4.3e-14`), `c_local = +0.003633` (`0.73%`), `bowl_dual = -4.33e-4 < bowl_lapse = -3.79e-4 < 0` (`2/2`).
- **Pre-run R1 adversarial audit (Astra):** Returned **`GO`** (`0 P0`, `0 P1`). Independently verified all 5 SHA-256 pins (`BUNDLE_SHA256 = 87ec0eb882d9b93e88ffa37699ce6d7ccfc15ff4ec62102b000804433aca991b`, `C99_SHA256 = 9e5cdfdcb72fc4c64439779420eecaa7011a0036346b3edabeb649b9e6318a98`, `SpatialMetric.lean = 753d7edf3a7340108957f9b16ef2a23b8aeb3b495f8166fef514d267f7998927`, `lean-006.log = 909fb1e72ba8272cba93677fdc8fc50690f2c0f00490038f4a179e7230d17156`, `v11_sha256 = 2a8e808b5838a7f292866377af39d4c22f01c51d76a3dacf66cff07c45688f08`), `218` live / `36` rehearsal distinct experimental Philox keys with zero intersections, Rayleigh derivatives within `1.29e-14`, uniform C99 discrete-dispersion parity within `1.5e-8`, cross-process determinism, and exact H1–H7 / Holm / gate parity. All code files and `cb-006b.md` remain byte-unchanged from this reviewed candidate; only this R1 `GO` disposition and non-blocking P2 clarifications (historical CB-006 clock parameters `(0, 7.5)/(9, 16.5)`, stage-0 G1 self-test reuse, compact clocks strongly suppressing tidal sensitivity vs truly zero-tidal uniform control, and `FAIL` vs `PRE_ADMISSION_HOLD` gate-failure label) are logged here prior to locking `LOCK_HEAD_006B`.
