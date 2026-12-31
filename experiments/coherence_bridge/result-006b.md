---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-006b-001
version: 1.0.0
last_updated: 2026-12-18
status: active
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-006b-001
    relationship: reports
  - doc_id: coherence-bridge-program-001
    relationship: updates
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-006-001
    relationship: confirms
  - doc_id: coherence-bridge-review-006b-001
    relationship: verified_by

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CB-006B, confirmation, spatial curvature, living site inertia, compact cavity clocks, Yukawa physical ruler, opposite-sign transit flip]

# SYNCHRONIZATION
last_sync: 2026-12-18
sync_notes: Complete CB-006B Pillar I & II confirmation report (stages 21, 22, 25, 26; 16 fresh blocks; 5/5 gates PASS; 7/7 Holm PASS all 16/16; V1 PASS, V2 PASS).
---

# CB-006B Results: Clean Pillar I & II Confirmation with Compact Cavity Clocks

## The Conceptual Story

### 1. What hypothesis were we testing?

In CB-006, every single integrity and stability check passed with zero collapses, the native thermal spin-lattice audit passed cleanly, the unpinned radiation-versus-dust and three-stage momentum-closure pillar passed cleanly, and five of the six geometric tests in the middle pillar swept every independent run. Only one cavity-clock comparison missed formally — and our follow-up autopsy proved why: the old clock's loose outer rest-mass ring sat close to a steeply curved living bowl, dipping disproportionately into the much deeper inner ring and nudging the frozen-inertia baseline clock slightly above flat unity on five runs.

In CB-006B, we kept the exact same living lattice, wave equations, formal proofs, and locked scoring thresholds untouched, and simply tightened the cavity clock's barrier so nearly all of its energy sits cleanly on a single site — adding a direct uniform-shift flat control alongside the real living bowls — to test whether the full microscopic-substrate and spatial-geometry pillars pass cleanly across completely fresh living runs.

### 2. Did it pass, fail, or come back mixed?

**Clean sweep — every single test and every single integrity gate passed across every independent run.** Both the microscopic substrate audit and the living-inertia geometry-and-rulers pillar passed with zero collapses and wide headroom on every check. Combined with CB-006's already-passed unpinned active-coupling and momentum-closure pillar, every pillar of the spatial-curvature study is now cleanly confirmed on fresh living bowls.

### 3. Mechanically, why did it behave that way?

Tightening the cavity barrier pulled the clock mode almost completely onto a single lattice site, cutting the unwanted inner-ring gradient tilt in the frozen-inertia baseline by more than thirtyfold while locking the living-inertia clock split tightly onto its exact theoretical target on every single run. In the uniform zero-gradient control, the frozen-inertia baseline sat dead flat at unity and the living-inertia clocks matched the exact discrete prediction down to tiny integration residuals.

Across all sixteen completely fresh living bowls, every other geometric signature replicated right on top of CB-006: thermal spin fluctuations supplied the same partial share of spatial curvature on their own, while unlocking living site inertia (where effective site inertia grows *heavier* — velocity per unit momentum softens — as surrounding living bonds soften) boosted light bending substantially, flipped heavy-packet arrival timing from early to late across every single run (and even during live, continuously updating thermal passage), preserved universal free-fall from rest, and contracted an independent static length standard smoothly to keep the locally measured speed of light constant.

### 4. What does this tell us to try next?

With CB-006 and CB-006B completely confirmed across all three pillars, the constitutive stage of the program is finished. The clear next frontier (CB-007) — guided by our exhaustive sweep across the entire existing Lean proof library — is **microscopic derivation**: deriving reciprocal living site inertia directly from real microscopic three-dimensional spin precession rather than prescribing it constitutively, uniting living-soliton sizing virials with discrete supporting-stress (Laue) cancellation so self-bound lumps gravitate by pure rest mass while unbound radiation keeps its enhanced coupling, and closing momentum directly inside a conservative microscopic spin-and-bond bath.

---

## Technical Details & Receipts

### 1. Frozen Provenance & Verification Receipts

| Receipt Item | Value |
|---|---|
| Pre-run lock commit (`LOCK_HEAD_006B`) | `202be7a8158d52983f0332a9f5468bd1501d50f1` |
| Raw archive commit (local only, 37 files incl. `.npz`) | `3585d1f6a3985eb330c284889d945473f7667932` |
| Locked `pre_run_bundle_sha256` | `dacf796bd06c03e49d253bfbe96cd694ff92750b02d7340cbb51d2b68bc662ea` |
| Unchanged `C99_SHA256` (`metric_engine.py`) | `9e5cdfdcb72fc4c64439779420eecaa7011a0036346b3edabeb649b9e6318a98` |
| Unchanged `SpatialMetric.lean` & `receipts/lean-006.log` | `753d7edf3a7340108957f9b16ef2a23b8aeb3b495f8166fef514d267f7998927` / `909fb1e72ba8272cba93677fdc8fc50690f2c0f00490038f4a179e7230d17156` |
| Compact clock `v11_sha256` (`center_v2 = 0.99830`) | `2a8e808b5838a7f292866377af39d4c22f01c51d76a3dacf66cff07c45688f08` |
| Disjoint Philox stages (`0xCB06`, `N = 16`) | `calib = 21`, `bowl = 22`, `ctrl = 25`, `static_val = 26` (`218` distinct live keys) |
| Confirmatory runtime (8 cores, `timings.json`) | `496.23s` (`8m16s`: primitives `0.08s`, setup `10.20s`, calib `63.01s`, bowls `39.25s`, blocks_v2 `334.73s`, controls/static `47.74s`) |
| Manifest & independent audit | `35` manifest files, `metric_confirm_study.py verify` + `metric_confirm_audit.py` **`AUDIT_OK`** |
| Clean detached replay (`diff -rq -x timings.json`) | **PASS — byte-exact match across all 35 manifest files (`diff -rq -x timings.json == 0`)** from a fresh detached checkout of `202be7a8158d52983f0332a9f5468bd1501d50f1` (`9m40s`) |

### 2. Verdicts & 7-Test Holm-Bonferroni Family ($\alpha = 0.05$)

- **`V1_microscopic_xy_helicity_audit`: `PASS`** (`G1, G2, G3` PASS; `H1` `16/16`, `p_Holm = 1.07e-4`)
- **`V2_constitutive_living_inertia_geometry_and_rulers`: `PASS`** (`G1, G2, G3, G5, G6` PASS; `H2–H7` all `16/16`, `p_Holm = 1.07e-4`)

| Test | Wins | Holm $p$ | Status | CB-006B Confirmatory Mean ± SD `[min, max]` |
|---|---:|---:|:---:|---|
| `H1_helicity_partial_gamma` | `16/16` | `1.07e-4` | **PASS** | `delta_XY_fixed_beta = +0.2856 ± 0.0072 [+0.2730, +0.2963]` (`eq_path` `+0.3944`) |
| `H2_null_dual_bending_and_tangent` | `16/16` | `1.07e-4` | **PASS** | `dual/lapse = 1.5918 ± 0.0134×`, `Born_dual err = 0.116%`, `dT18 = 5.64×` |
| `H3_flying_massive_wep_and_dual_tangent` | `16/16` | `1.07e-4` | **PASS** | `wep_fly = 3.71 ± 0.50%`, `Born_dual err = 0.162%`, `dual/Born_lapse = 1.2662×` |
| `H4_opposite_sign_massive_transit_flip` | `16/16` | `1.07e-4` | **PASS** | `lapse dT12 = -2.33e-5, dT18 = -2.26e-5` (EARLY) vs `dual dT12 = +6.97e-6, dT18 = +7.86e-6` (LATE) |
| `H5_resting_freefall_wep_and_lapse` | `16/16` | `1.07e-4` | **PASS** | `ff_wep_dual = 1.102 ± 0.001%`, `dual_vs_lapse = 2.037 ± 0.003%` |
| `H6_compact_cavity_clock_split` | `16/16` | `1.07e-4` | **PASS** | `dual = 1.384286 ± 7.9e-7 [1.384284, 1.384287]` (`0.030%` vs `1.384704`); `lapse = 1.00362 ± 0.00100 [1.00213, 1.00555]` (**`43×` tighter SD than CB-006!**) |
| `H7_physical_yukawa_ruler_and_local_c` | `16/16` | `1.07e-4` | **PASS** | `ruler_slope_dual = +0.496303` (`lapse = -3.8e-14`), `c_local = +0.003634` (`99.27%` restored), `bowl_dual = -4.40e-4 < bowl_lapse = -3.86e-4 < 0` |

### 3. Five Pre-Admission Integrity Gates (`5/5 PASS`)

- `G1_engine_and_primitives`: **PASS** (identical unchanged C99 engine primitives; Poynting continuity `2.70e-16`, tangent FD lin `2.28e-10 / 4.78e-11`, nl `2.19e-8 / 3.60e-8`).
- `G2_living_fixed_points_and_stability`: **PASS** (`min_K_all = 1.3918`, static `8/8 min_K_overall = 1.4037`, **zero collapses**, `bowl_site_mean_err <= 1.33e-15`, `bowl_stationarity <= 0.1086`).
- `G3_calibration_and_helicity`: **PASS** (`val_iso <= 4.11%`, `val_aniso <= 0.44%`, `min(m_0) = 0.0561`, `helicity_iso <= 0.131%`, static `core = 3.33%`, `shell_1 = 0.32%`, `shell_2 = 5.09%`).
- `G5_flying_probe_controls`: **PASS** (`fly_H <= 2.38e-8`, `fly_Hmod <= 8.09e-13`, `flux ∈ [1.00005, 1.00085]`, anti-bowl `0.23% / 0.33%`, `dt/2 daP = 3.54e-6`, `dt/2` & `T=96` signs `True`; live continuing-CLR passage `null` `daP = -5.66e-5, dT18 = +4.62e-5` & `mass_heavy` `daP = -9.35e-5, dT18 = +1.59e-5`, `jump <= 1.56e-14`, `min_K_live = 1.4066`).
- `G6_clock_and_ruler_controls`: **PASS** (`clock_rayleigh <= 0.0303%`, `clock_Hmod <= 2.52e-12`, `ruler_cg <= 5.97e-14`, `L32 = 0.4963024` vs `L24 = 0.4963027`, uniform zero-tidal C99 control `dual = 1.384197` / `lapse = 0.999700`, `Hmod = 2.51e-12`).

### 4. Artifacts & Interactive Visual

- Protocol, review, & report: [cb-006b.md](cb-006b.md), [review-006b.md](review-006b.md), [result-006b.md](result-006b.md)
- Confirmation harness & receipts: [metric_confirm_study.py](metric_confirm_study.py), [metric_confirm_audit.py](metric_confirm_audit.py), [receipts/cb-006b/MANIFEST.sha256](receipts/cb-006b/MANIFEST.sha256)
- Post-lock comparison & explorer: [metric_confirm_followup.py](metric_confirm_followup.py), [receipts/metric-006b-followup.json](receipts/metric-006b-followup.json), [metric-006b.html](metric-006b.html)
