# CB-013B Result: Live Five-Dimensional Bulk-Plus-Wall Dynamics Disproves Static Hand-Typed Coupling and Resolves a Positive Curvature Response Within the Locked Physical-Wall Scope

## Plain-English Summary

### 1. What hypothesis were we testing?
Our previous study left one central question open: when bonds on a four-dimensional boundary wall stiffen or soften, does the induced gravitational curvature coefficient rise or fall alongside them? That earlier calculation froze the five-dimensional interior bulk at a single fixed value and typed the vertical wall-to-bulk bond stiffness in by hand as a rigid halfway average, which left competing measurement prescriptions pointing in opposite signs.

Here we replaced those static shortcuts with a living five-dimensional slab—where both the boundary wall bonds and the interior bulk bonds self-adjust dynamically alongside fluctuating spins—and tested three linked questions:
1. **Live five-dimensional bulk-plus-wall dynamics:** When started near the predicted layered profile, does a fully alive five-dimensional lattice stay stable and keep its softer boundary wall, intermediate vertical bridge, and stiffer interior bulk under thermal fluctuations? More importantly, does the vertical bridge's response depend sharply on *what kind* of physical push hits the wall rather than following a single fixed halfway rule?
2. **Internal five-dimensional instrument consistency:** On the living slab, do operational horizontal and vertical distance rulers, internal rest clocks, planar wave speeds, and the lowest standing mode across the fifth dimension all stay mutually consistent with the slab's built-in clock-and-wave rules?
3. **Scoped physical-wall curvature-response sign:** Once the frozen-bulk and hand-typed vertical shortcuts are removed—and after subtracting paired frozen-bond runs so that only genuine living-bond motion counts—does the five-dimensional curvature response settle cleanly onto one sign (tested symmetrically for either positive or negative) under our locked physical-wall measurement rules, and how does that compare transparently against alternative prescriptions?

### 2. Did it pass, fail, or come back mixed?
**Passed every preregistered confirmatory gate across all sixteen fresh simulated worlds—with clear, honest scope boundaries.**
- **Pillar 1 (Live five-dimensional bulk-plus-wall dynamics): PASSED.** On both our canonical five-dimensional diamond-slab geometry and an independent Cartesian five-dimensional geometry, every simulated world stayed collapse-free, maintained the predicted soft-wall to stiff-bulk ordering closely (within a fraction of a percent of the first-principles prediction), and cleanly disproved the fixed halfway vertical-coupling assumption. Instead of clustering around a single universal midpoint, the vertical wall-to-bulk bond response separated sharply into three distinct physical regimes depending on whether the wall was driven by a pure horizontal current, heated thermally, or twisted across the boundary into the bulk.
- **Pillar 2 (Internal five-dimensional instrument consistency): PASSED (scoped as internal consistency).** Across all sixteen living slabs, operational rulers, internal clocks, local wave speeds, coordinate wave-slowing, and the lowest vertical standing mode all agreed tightly with the slab's imposed clock-and-wave geometry under energy-conserving real-time motion. (This verifies that our measuring instruments are mutually consistent with the chosen dynamics rather than serving as an independent test of general relativity.)
- **Pillar 3 (Scoped physical-wall curvature-response sign): RESOLVED POSITIVE WITHIN THE LOCKED PHYSICAL-WALL PRESCRIPTION.** After subtracting matched frozen-bond runs—which removed a little under half of the raw shift—so that only living-bond response remained, the wall drives softened the wall bonds and reduced the measured curvature coefficient together, producing a unanimous **positive** ratio (positive slope) across all sixteen simulated worlds and across all three driving types. At matched horizontal wall-interaction energy, coherent wall drives concentrated roughly triple the living curvature response onto the target probe region compared with equal-energy scrambled drives (an expected geometric consequence of localizing the drive on the probe site). Because the single-drive sign is nearly deterministic from world to world, the sixteen-for-sixteen score confirms clean reproducibility across independent thermal realizations rather than discovering a noisy random effect.
- **Honest scope boundary (what remains prescription-dependent):** This positive resolution holds specifically inside the locked physical-wall clock rules and smooth long-wavelength window where pure unit-rescaling controls hold. We simultaneously archived four alternative prescriptions side-by-side: a bare coordinate frame (which fails a built-in pure-rescaling symmetry control) and the older shortcut recipe both stay uniformly negative; a five-dimensional volume weighting stays positive under horizontal currents but splits across the two smoothing methods under thermal heating and five-dimensional twists; and replacing the local probe-weighted wall clock with a wall-wide average clock flips one smoothing method negative on localized drives while keeping the other positive.

### 3. Mechanically, why did it behave that way?
- **Why the slab stays layered and why the static halfway rule broke down:** Interior sites in a five-dimensional slab simply have more neighbors than boundary wall sites, so the living balance between spin alignment and coordination naturally keeps interior bonds stiffer, wall bonds softer, and the vertical bridge right in between. When a push hits the wall, how far the vertical bridge bends depends on whether the push actually couples into the fifth dimension: a purely horizontal wall current barely disturbs the vertical bridge; heating the wall sends a measurable stiffness drop into the first interior layer and pulls the vertical bridge nearly halfway; and twisting five-dimensional loops directly across the boundary bends the vertical bridge strongly. Freezing the bulk and hard-coding a halfway average artificially forced a horizontal wall push to behave as if it leaked deeply into the bulk.
- **Why the locked physical-wall sign stayed unanimously positive—and why comparators split:** On a single four-dimensional slice with no extra dimension, uniformly rescaling bond stiffness is merely a change of units and must give zero curvature slope; any prescription that leaves out physical wall clocks mistakes that unit change for a negative slope. A natural physical interpretation of our positive locked slope is that, once energies are read on the wall's own local physical clock inside the smooth long-wavelength window, softening the wall slows its local clock and shifts how wall and extra-dimensional modes weight the curvature coefficient together (though this microscopic interpretation was not separately isolated by an independent intervention). Meanwhile, the comparator disagreements trace to distinct modeling choices: replacing the local probe clock with a wall-wide average dilutes the local clock adjustment on localized pushes (explaining one split), while five-dimensional volume weighting, the older shortcut recipe's dropped horizontal stiffness term, and the bare coordinate frame represent separate modeling forks.

### 4. What does this tell us to try next?
- **For the five-dimensional slab and curvature mechanism:** Three focused follow-ups stand out. First, start the live five-dimensional slab from substantially different, far-from-equilibrium initial bond profiles (rather than near the one-loop prediction) to test spontaneous convergence from scratch. Second, move beyond our scalar and scalar-proxy curvature operators to a fully dynamical spin-connection or gauge-covariant five-dimensional field operator, and test finer grid spacings near the short-wavelength cutoff where our two smoothing methods separate.
- **For the wider living-lattice gravity roadmap:** With live five-dimensional bulk-plus-wall dynamics established alongside microscopic bond elasticity and finite-temperature living-bond thermodynamics, the next major frontier milestones are testing gapless propagating spin-two waves in an explicitly inertial or coherent bond regime and running the tension-sphere gravitational benchmark.

---

## Technical Details & Receipts

- **Experiment ID:** `CB-013B` (`protocol_version: 2.0.0`, fresh disjoint Philox-4x32-10 namespace `0xCB13B000`, confirmatory stages `{"p1_diamond": 11, "p1_hypercubic": 12, "p3_scram": 14}`, deterministic/fixed-key stage `STAGE_DET = 99`, fixed `N = 16` independent blocks, zero interim outcome peeking).
- **Pre-Run Locked Commit:** `68eb2e4076f9475b132ee0bd7d69b566496d55d9` (`clean_git_at_run = True`, scoped to `experiments/physics/coherence_bridge/` and auto-enforced by `--confirmatory`, `pre_run_bundle_sha256 = c54c11f5f21bbf33e4ec09828bbe87716c98a666d6d9b1a2334d4b6db4279fc4`, C99 source SHA-256 `6949ef279a0f9489025bdcf50fbc86adfd375491b2375aee8aabf23cf1ce8b0d`, total wall time `402.9 s`: Stage 99 `87.0 s` + 16 blocks across 8 parallel workers).
- **Confirmatory Archive Commit:** `db94252a83baf85438d2e22b5198e3f983984445` (`38` additions only: `receipts/cb-013b/`, `receipts/run-013b.log`, `result-013b.md`; zero edits to code, spec, Lean, rehearsals, or historical `CB-001`..`CB-013` / `CB-012B` files).
- **Formal Lean 4 Companion (`Living5DBulkWall.lean`, SHA-256 `8845c5a20493b9194bb72ec71ac9fdc4eb31dd10a75c092afdfedf61ca813b36`):** Compiled sorry-free under `lake env lean -DwarningAsError=true` against Foundation Rung 31 commit **`6de15df7c`** (worktree `wt-foundation-coherence-bridge-unified`, providing `Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds`; archived log `receipts/lean-013b.log`, SHA-256 `85c5d8b0dd8f37aa13a89839ff6c80f950240a0daf82772dd2a499a04ab06435`, independently recompiled byte-identically by Astra post-run). All `6/6` theorems depend strictly on `[propext, Classical.choice, Quot.sound]`: `slab5D_three_tier_equilibrium_hierarchy`, `pure4D_spurious_coordinate_slope`, `einsteinHilbert_sign_flip_identity`, `decoupled_5d_slab_physical_wall_slope_pos`, `pv_reciprocal_inertia_det_cancellation`, and `operational_5d_light_cone_isotropy_and_slowing`.
- **Multi-Model Audit Record (Complete Ledger in `review-013b.md`):**
  - *Pre-Run:* R1 `HOLD-FOR-FIXES` (`gpt-6.3-astra [xhigh]`: `1 P0 / 4 P1 / 3 P2`) & `GO-WITH-REVISIONS` (`claude-opus-5-5 [xhigh]`: `0 P0 / 3 P1 / 10 P2`) → all 8 blockers fixed in `v2.0.0` → R2 unanimous **`GO` (`0 P0 / 0 P1`)** from both `gpt-6.3-astra [xhigh]` (`2 P2`) and `claude-opus-5-5 [xhigh]` (`9 P2`).
  - *Post-Run Certification:* Unanimous **`PASS-WITH-NOTES` (`0 P0 / 0 P1`)** from fresh-instance `gpt-6.3-astra [xhigh]` (`6 P2`) and `claude-opus-5-5 [xhigh]` (`10 P2`), including byte-identical independent scoring (`20/20` `G0`, `M = 7` Holm gates, all 3 verdicts), independent bit-exact deterministic replay (`0.0` max abs diff, `0` bit mismatches) of `stage99.json` & `block_01.json` (both referees; Astra `864/864` floats, Opus `stage99` + `block_01` + `block_16` `1,315/1,315` floats), direct raw C99 CRN `freeze_mode = 2` DiD verification on `block_01` (Opus: `max |J_frz - K_0*c_frz| = 8.9e-16`, `max |DiD diff| = 0.0`, frozen component removes `~45%` of raw shift across primary operators), and independent byte-identical Lean recompilation (Astra). All post-run P2 reporting notes are closed in this finalized report and in `review-013b.md`.
- **Primary Confirmatory Verdicts (`G0_global = True`, `20/20` integrity checks PASS; `--audit-only receipts/cb-013b --require-clean-git` `full_exact_match = True`, `max_p_holm_diff = 0.0`, `sidecars_all_ok = True`, `cache_bindings_all_ok = True`, `bundle_sha256_match = True`):**
  - **`V1_live_5d_bulk_wall_dynamics`:** **`PASS`**
  - **`V2_live_5d_instrument_consistency`:** **`PASS_INSTRUMENT_CONSISTENCY`**
  - **`V3_live_5d_curvature_sign_resolution`:** **`LIVE_5D_LOCKED_PRESCRIPTION_POSITIVE_RESOLVED`**

### Integrity Gate Ledger (`G0_global = True`, `20 / 20` PASS)

| Check | Status | Measured Receipt (`N = 16` / Stage 99) |
|---|---|---|
| `clean_git_confirmatory` | **PASS** | `git_head = 68eb2e4076f9475b132ee0bd7d69b566496d55d9`, `clean_git_at_run = True` (scoped to `coherence_bridge/`) |
| `exact_block_count` | **PASS** | `16 / 16` independent blocks (`block_01`..`block_16`) |
| `collapse_free_4diamond` / `collapse_free_hypercubic` | **PASS** | 4-Diamond `K ∈ [1.5094, 2.7323]`; Hypercubic `K ∈ [3.3277, 4.3504]` |
| `kinetic_temp_consistent` | **PASS** | 4-Diamond `T_kin = 0.5927` (`[0.5857, 0.5999]`); HC wall `0.7883`, bulk `0.7839` |
| `pure_gauge_null` / `unif_phase_shift_null` | **PASS** | `pure_gauge_max_dK = 8.88e-16`; `unif_phase_shift_max_dK = 0.0` |
| `frozen_all_K_null` / `frozen_bulk_hand_kv_control` | **PASS** | `frozen_all_K_max_dK = 9.77e-15`; `frozen_bulk_max_dK_bulk = 0.0`, `alpha_perp = 0.500000000000` |
| `live_equal_energy_match` | **PASS** | HC `coh` vs. `scram` horizontal `dEw_h` relative error mean `2.84e-8`, max `6.13e-8` (`< 1e-4`) |
| `mala_clr_thermal_bond_robust` | **PASS** | Thermal-bond MALA-CLR: `K_wall = 2.1965 < K_perp01 = 2.4710 < K_bulk = 2.7013`, `alpha_perp_heat = 0.3669 > 0`, `acc = 0.9865`, `min_K = 0.050004` |
| `l5_1_phys_diffeo_invariance` / `l5_1_coord_frame_violation_confirmed` | **PASS** | `micro_H_Z_phys`, `bare_clock`, `ep`, `cov_5d`, `micro_H_Z_meanclk` `max |slope| ≈ 9.54e-11` (exact `9.5434e-11`; `p2_can = 0.0`); `bare_coord` violates at `1.55e-4..3.80e-4` |
| `quadrature_identity` / `pv_reciprocal_inertia_cancel` | **PASS** | `quadrature_identity_err = 8.47e-22`; `pv_cancel_rel_err = 1.21e-7` |
| `eps_linearity` / `conformal_weyl_default` | **PASS** | `eps ∈ {5e-4..4e-3}` max relative spread `2.09%` (`< 5%` observed; preregistered bound `< 8%`); default HK Weyl `|ratio| ∈ [0.79%, 2.12%]` (`< 5%`) |
| `p2_verlet_energy_drift` / `p2_instrument_yukawa_and_clocks` / `p2_instrument_light_cone_and_slowing` | **PASS** | `max_H_drift ≈ 3.48e-6` (exact `3.4828e-6`); Yukawa max err `3.33e-15` (wall `2.67e-15`); clock err `<= 1.24e-7`; KK1 err `<= 2.54e-7`; `c_local = 0.9999996`, light-slowing err `<= 7.19e-8` |

### Unified Distribution-Free Holm–Bonferroni Family (`M = 7`, `N = 16`, Exact `binomtest` + IUT Max-$p$, $\alpha = 0.05$)

| Gate | Estimand & Clause Summary | Block Pass Count | Raw $p$ | Holm $p$ | Descriptive Wilcoxon $p$ | Result |
|---|---|---:|---:|---:|---:|---|
| **`H1a_p1_4diamond_live_hierarchy_and_1loop`** | 1-sided IUT: `K_wall < K_perp01 < K_bulk`, `c_wall < c_perp01 < c_bulk`, 1-loop err `< 3%` | `16 / 16` | $1.526 \times 10^{-5}$ | $1.068 \times 10^{-4}$ | — | **PASS** |
| **`H1b_p1_live_vertical_alpha_perp_separation`** | 1-sided IUT: `alpha_hflx ∈ (0, 0.10)`, `alpha_heat ∈ (0.25, 0.65)`, `alpha_plaq5d > 0.55`, strict ordering, `pen1_heat > 0.03` & `> pen1_hflx` | `16 / 16` | $1.526 \times 10^{-5}$ | $1.068 \times 10^{-4}$ | — | **PASS** |
| **`H1c_p1_hypercubic_live_profiles_and_coherence`** | 1-sided IUT: HC `K` hierarchy, 1-loop `< 2%`, `alpha_coh ∈ (0, 0.10)`, `alpha_heat > 0.30`, `alpha_plaq5d > 0.65`, `alpha_frz_bulk > 0.25`, `|dK_coh| > |dK_scram|` | `16 / 16` | $1.526 \times 10^{-5}$ | $1.068 \times 10^{-4}$ | — | **PASS** |
| **`H3a_p3_live_coherent_over_scrambled_microZ_and_ep`** | 1-sided IUT: `|dF_coh_living| > |dF_scram_living|` across all 8 `(micro_H_Z_phys, ep)` channels | `16 / 16` | $1.526 \times 10^{-5}$ | $1.068 \times 10^{-4}$ | — | **PASS** |
| **`H3b_p3_signed_slope_microH_Z_and_bare_phys`** | 2-sided IUT across all 8 `(micro_H_Z_phys, bare_clock)` channels (`6` algebraically distinct; see disclosures) | `16 / 16` (`+`) | $3.052 \times 10^{-5}$ | $1.068 \times 10^{-4}$ | $3.052 \times 10^{-5}$ | **PASS (`+`)** |
| **`H3c_p3_signed_slope_ep_on_live_5d`** | 2-sided IUT across all 4 `ep` channels (`hk_bos, hk_lichn, pv_bos, pv_lichn`) | `16 / 16` (`+`) | $3.052 \times 10^{-5}$ | $1.068 \times 10^{-4}$ | $3.052 \times 10^{-5}$ | **PASS (`+`)** |
| **`H3d_p3_cross_regime_sign_stability`** | 2-sided IUT across all 8 `micro_H_Z_phys` `(heat, plaq5d)` channels | `16 / 16` (`+`) | $3.052 \times 10^{-5}$ | $1.068 \times 10^{-4}$ | $3.052 \times 10^{-5}$ | **PASS (`+`)** |

*(Preregistered reproducibility note from `cb-013b.md`: because single-drive slopes such as `coh_only` have `CV ≈ 0.2%` across independent worlds—while `coh_vs_scram` `CV` of `~7%` for `micro_H_Z_phys` and `~37%` for `ep` comes from the random scramble phases—the `16/16` binomial $p$-values confirm reproducibility across independent thermal/scramble realizations rather than independent stochastic discovery of a noisy sign.)*

---

### Pillar 1 — Live 5D Bulk-Plus-Wall Equilibrium & Drive-Dependent Vertical Coupling (`N = 16`)

*(Both geometries are initialized from their predicted 1-loop profiles and evolved live with zero frozen bulk.)*

#### Canonical `4-Diamond × [0..5]` (`r_wall = 6, r_perp_wb = 6.5, r_bulk = 7`, Zero Frozen Bulk)
| Observable | Measured Mean $\pm$ SE (`N = 16`) | Range `[min, max]` | 1-Loop Prediction / Control | Notes |
|---|---:|---:|---:|---|
| `K_wall` / `K_perp01` / `K_bulk` | `1.98428 ± 0.00017` / `2.32080 ± 0.00014` / `2.63868 ± 0.00017` | `[1.9833, 2.6397]` | `1.99356` / `2.32752` / `2.64276` | `16/16` strict `K_w < K_v01 < K_b`; max 1-loop err **`0.500%`** (`[0.399%, 0.593%]`) |
| `c_wall` / `c_perp01` / `c_bulk` | `0.95142` / `0.95974` / `0.96743` | — | `0.95379` / `0.96147` / `0.96845` | `16/16` strict alignment hierarchy `c_w < c_v01 < c_b` |
| Live `alpha_perp(horiz_flux)` | **`0.04584 ± 0.00014`** | `[0.04491, 0.04704]` | `CB-013` static `0.50` | `16/16` in `(0, 0.10)`; first-layer stiffness penetration `pen1 = +0.00179` (`0.18%`) |
| Live `alpha_perp(wall_heat)` | **`0.42660 ± 0.00038`** | `[0.42398, 0.42974]` | `CB-013` static `0.50` | `16/16` in `(0.25, 0.65)`; first-layer stiffness penetration `pen1 = +10.35% ± 0.02%` |
| Live `alpha_perp(plaq_5d)` | **`0.64471 ± 0.00102`** | `[0.63788, 0.65213]` | `CB-013` static `0.50` | `16/16` `> 0.55`; `pen1 = +2.90%`; strict ordering `16/16` |

#### Cartesian `4D-Hypercubic × [0..5]` (`r_wall = 9, r_perp_wb = 9.5, r_bulk = 10`, Pillar 3 Source Geometry)
| Observable | Measured Mean $\pm$ SE (`N = 16`) | Range `[min, max]` | 1-Loop Prediction / Control | Notes |
|---|---:|---:|---:|---|
| `K_wall` / `K_perp01` / `K_bulk` | `3.74947 ± 0.00014` / `4.01657 ± 0.00015` / `4.28744 ± 0.00007` | `[3.7485, 4.2879]` | `3.75182` / `4.01868` / `4.28901` | `16/16` strict hierarchy; max 1-loop err **`0.075%`** (`[0.050%, 0.112%]`) |
| Live `alpha_perp(coh)` | **`0.01937 ± 0.00025`** | `[0.01707, 0.02101]` | Frozen-bulk `0.500000` | `16/16` in `(0, 0.10)`; falsifies static `0.50` by **`25.8×`** on ensemble mean (`23.8×–29.3×` per block) |
| Live `alpha_perp(heat)` | **`0.44671 ± 0.00039`** | `[0.44355, 0.45038]` | Frozen-bulk `0.500000` | `16/16` `> 0.30`; first-layer stiffness penetration `pen1 = +13.75% ± 0.02%` |
| Live `alpha_perp(plaq_5d)` | **`0.86722 ± 0.00092`** | `[0.86011, 0.87520]` | Frozen-bulk `0.500000` | `16/16` `> 0.65`; `pen1 = +2.09%` |
| Frozen-bulk control `alpha_perp(frz_bulk_coh)` | **`0.500000 ± 1.0e-15`** | `[0.500000, 0.500000]` | Exact `0.50` (`CB-013`) | `16/16` `> 0.25`; reproduces `CB-013`'s frozen-bulk inflation (`pen1 = 0.0`) |
| Wall probe stiffness drop `dK_coh_wR` vs. `dK_scram_wR` | `-0.04643` vs. `-0.01566` (`2.97×`) | `16/16` `|coh| > |scram|` | Matched `dEw_h` (`2.84e-8` err) | Coherent localization concentrates `~3×` stronger living drop on `w_R` at matched horizontal `dEw_h` |

---

### Pillar 2 — Operational 5D Instrument Consistency on Living Slabs (`N = 16`, Gated in `G0_global`)

*(Explicit scope: verifies internal consistency of the implemented normalized site-averaged reciprocal-inertia $Z_{\mathrm{liv}}$ wave operator on the live equilibrated 5D slab profile; does not serve as standalone proof of general relativity.)*

| Instrument Observable | Measured Mean $\pm$ SE (`N = 16`) | Range `[min, max]` | Exact Target / Max Rel. Error |
|---|---:|---:|---:|
| Horizontal Yukawa ruler (`s_par(0)` wall, `s_par(3)` bulk) | `s_par(0) = 0.8745239`, `s_par(3) = 1.0000065` | wall err `[1.27e-16, 2.67e-15]` | max err incl. bulk **`3.33e-15`** |
| Vertical Yukawa bridge (`s_perp(0->1)`) | `s_perp(0) = 0.9368131` | err `[1.19e-16, 1.07e-15]` | exact (`<= 1.07e-15`) |
| Internal rest-clock wall/bulk ratio `omega_wall / omega_bulk` | `0.938896 ± 0.000029` | `[0.938703, 0.939114]` | `pred = 0.938896` (max rel err `1.24e-7`) |
| Operational local speed of light (`c_local_wall_liv` / `c_local_bulk_liv`) | `0.99999957` / `0.99999960` | `[0.99999957, 0.99999960]` | `1.000000` (isotropic to `< 5e-7`) |
| Coordinate light-slowing ratio `ln(c_w_liv/c_b_liv) / ln(c_w_lap/c_b_lap)` | `1.94048 ± 0.00004` | `[1.94031, 1.94083]` | `pred = 1.94048` (max rel err `7.19e-8`; `< 2.0` because normalized site-averaged wall inertia `Z_liv(0) = 0.8815335` differs from `s_par(0) = 0.8745239`) |
| Lowest vertical Kaluza–Klein standing mode (`KK1` Verlet) | `omega_KK1 = 0.49348` (`0.493481`) | rel err `[2.536e-7, 2.538e-7]` | max rel err `2.54e-7`; Verlet `max_H_drift ≈ 3.48e-6` (exact `3.4828e-6`) |

---

### Pillar 3 — Live 5D Curvature-Response Sign Resolution Across All 7 Operators (`N = 16`, CRN-Paired Frozen-All-$K$ DiD)

All living-only curvature shifts below are computed by exact difference-in-differences against matched CRN-paired frozen-all-$K$ (`freeze_mode = 2`, starting from `(x, s)` cell-averaged base $K$) trajectories: $\Delta F_{\mathrm{living}} = (F[J_{\mathrm{live}}(\mathrm{pert})] - F[J_{\mathrm{live}}(\mathrm{base})]) - (F[J_{\mathrm{frz}}(\mathrm{pert})] - F[J_{\mathrm{frz}}(\mathrm{base})])$, normalized in dimensionless wall units ($s = J / K_{\mathrm{ref}}$, $\tau_{\mathrm{UV}} = 1.0$, $M_1 = 1.0$). Independent raw C99 replay on `block_01` confirmed the frozen subtraction removes `~45%` of the raw shift across the primary operators (e.g., `micro_H_Z_phys hk_bos` coherent: live `-3.985e-5`, frozen `-1.813e-5`, living-only DiD `-2.172e-5`).

#### Primary Confirmatory Drive (`coh_vs_scram`) & Cross-Regime Drives (`heat`, `plaq5d`) — Median Calibrated Slope $\mathcal{S}_b$ & Sign Counts (`16` Worlds)

| Operator & Role | `L5 = 1` Diffeo Control | Drive | `hk_bos` | `hk_lichn` *(proxy)* | `pv_bos` | `pv_lichn` *(proxy)* | Sign (`16` Worlds) |
|---|---|---|---|---|---|---|---|
| **`micro_H_Z_phys`** *(PRIMARY — local `Z_wall(w_R)` cutoff)* | PASS (`≈9.54e-11`) | `coh_vs_scram` | **`+4.616e-4`** | **`+4.852e-4`** | **`+1.803e-4`** | **`+9.393e-5`** | **16/16 `+` (ALL 4)** |
| **`micro_H_Z_phys`** *(PRIMARY)* | PASS | `heat` | **`+4.217e-4`** | **`+4.712e-4`** | **`+9.678e-5`** | **`+4.253e-5`** | **16/16 `+` (ALL 4)** |
| **`micro_H_Z_phys`** *(PRIMARY)* | PASS | `plaq5d` | **`+4.180e-4`** | **`+4.500e-4`** | **`+8.873e-5`** | **`+3.364e-5`** | **16/16 `+` (ALL 4)** |
| **`bare_clock`** *(PRIMARY — physical-wall conversion, fixed HK cutoff)* | PASS (`≈7.63e-11`) | `coh_vs_scram` | **`+3.123e-4`** | **`+3.335e-4`** | **`+1.803e-4`** | **`+9.393e-5`** | **16/16 `+` (ALL 4)** |
| **`bare_clock`** *(PRIMARY)* | PASS | `heat` / `plaq5d` | `+2.358e-4` / **`+2.464e-4`** | `+2.773e-4` / `+2.750e-4` | `+9.678e-5` / `+8.873e-5` | `+4.253e-5` / `+3.364e-5` | **16/16 `+` (ALL 4)** |
| **`ep`** *(PRIMARY — `CB-013` EP normalization)* | PASS (`≈3.05e-11`) | `coh_vs_scram` | **`+8.973e-5`** | **`+8.215e-5`** | **`+1.026e-4`** | **`+7.109e-5`** | **16/16 `+` (ALL 4)** |
| **`ep`** *(PRIMARY)* | PASS | `heat` / `plaq5d` | `+5.396e-5` / `+3.329e-5` | `+4.778e-5` / `+2.748e-5` | `+5.694e-5` / `+1.704e-5` | `+3.828e-5` / `+1.318e-5` | **16/16 `+` (ALL 4)** |
| **`cov_5d`** *(DIAGNOSTIC — 5D covariant weight)* | PASS (`≈5.34e-11`) | `coh_vs_scram` | `+1.500e-4` | `+2.091e-4` | `+5.151e-5` | `+2.673e-5` | 16/16 `+` (`coh_vs_scram`) |
| **`cov_5d`** *(DIAGNOSTIC)* | PASS | `heat` / `plaq5d` | `+1.083e-4` / `+8.149e-5` | `+1.595e-4` / **`+1.555e-4`** | **`-9.391e-6`** / **`-3.906e-5`** | **`-3.015e-5`** / **`-2.823e-5`** | **SPLIT (`HK +`, `PV -`)** |
| **`micro_H_Z_meanclk`** *(DIAGNOSTIC — mean wall clock)* | PASS (`≈9.54e-11`) | `coh_vs_scram` | **`-1.306e-4`** | **`-1.523e-4`** | `+1.803e-4` | `+9.393e-5` | **SPLIT (`HK -`, `PV +`)** |
| **`micro_H_Z_meanclk`** *(DIAGNOSTIC)* | PASS | `heat` / `plaq5d` | `+4.224e-4` / **`-3.988e-5`** | `+4.718e-4` / **`-4.315e-5`** | `+9.678e-5` / `+8.873e-5` | `+4.253e-5` / `+3.364e-5` | `heat` `+`; `plaq5d` **SPLIT (`HK -`, `PV +`)** |
| **`bare_coord`** *(DIAGNOSTIC — raw coordinate frame)* | **FAIL** (`3.80e-4`) | `coh_vs_scram` | **`-2.766e-4`** | **`-2.978e-4`** | **`-1.276e-4`** | **`-5.655e-5`** | 16/16 `-` (fails `L5=1`) |
| **`p2_can`** *(DIAGNOSTIC — `CB-013` heuristic)* | PASS (trivial `0.0`) | `coh_vs_scram` | **`-1.771e-6`** | **`-1.812e-6`** | **`-2.778e-6`** | **`-1.957e-6`** | 16/16 `-` (`~18×` smaller than `frz_bulk`) |
| **`p2_can`** *(DIAGNOSTIC)* | PASS (trivial `0.0`) | `heat` / `plaq5d` | **`-3.400e-5`** / `-5.481e-5` | `-3.260e-5` / `-5.509e-5` | `-5.168e-5` / `-8.424e-5` | `-3.461e-5` / `-5.876e-5` | 16/16 `-` (scales approx. linearly with `alpha_perp`) |

#### Additional Pillar 3 Sensitivity & Control Receipts (`N = 16` + Stage 99)
- **Coherent vs. equal-energy scrambled living response (`H3a`, `16/16` per channel):**
  - `micro_H_Z_phys` ensemble `mean(|dF_coh|) / mean(|dF_scram|)`: `2.93×` (`hk_bos`, per-block `[1.04×, 23.85×]`), `2.80×` (`hk_lichn`, `[1.03×, 18.37×]`), `3.39×` (`pv_bos`, `[1.19×, 24.08×]`), `3.28×` (`pv_lichn`, `[1.15×, 20.53×]`).
  - `ep`: `3.32×`, `3.25×`, `3.22×`, `3.17×` (all per-block ratios `>= 1.16×`).
  - Diagnostic `micro_H_Z_meanclk`: `0.40×` (`hk_bos`) and `0.35×` (`hk_lichn`) because the spatially averaged clock cancels localized `coh` more strongly than delocalized `scram`, while `pv_bos/pv_lichn` remain identical (`3.39× / 3.28×`) via exact `det Z` cancellation.
- **Robustness across `coh_only`, `fixed_align_coh`, `pureK_coh`, and `frz_bulk_coh` (`16/16` `+` for all 3 primary operators):**
  - For `micro_H_Z_phys`: `coh_only` medians `+4.661e-4 / +4.970e-4 / +1.720e-4 / +9.082e-5`; `fixed_align_coh` `+4.576e-4 / +4.877e-4 / +1.697e-4 / +8.987e-5`; `pureK_coh` `+4.960e-4 / +5.242e-4 / +1.700e-4 / +8.390e-5`; `frz_bulk_coh` `+4.443e-4 / +4.754e-4 / +1.261e-4 / +5.873e-5`.
  - Under `frz_bulk_coh` (`alpha_perp = 0.50`), `p2_can` jumps `~18×` larger (`-3.11e-5 / -3.14e-5 / -4.85e-5 / -3.38e-5`) than on the live slab (`-1.77e-6`..`-2.78e-6`), directly quantifying how `CB-013`'s frozen-bulk assumption inflated the negative `p2_can` artifact.
  - Estimator spread relative to `coh_vs_scram` (disclosed transparently): across the 12 primary channels, median relative differences span **`0.99%–4.61%`** for `coh_only` and **`0.73%–10.68%`** for `pureK_coh`; mean relative differences span **`2.42%–15.46%`** for `coh_only` (max `15.46%` on `pv_bos`) and **`9.03%–19.18%`** for `pureK_coh` (max `19.18%` on `pv_lichn`), reflecting denominator variance in `dK_coh - dK_scram` across random scrambles.
- **Stage 99 Deterministic Regime-Boundary Sweeps (Archived Transparently):**
  - *`alpha_perp` stress sweep (`0.0 → 2.0`):* `micro_H_Z_phys` HK stays `+` through `alpha_perp = 2.0` (`+4.78e-4 → +3.92e-4`), while its PV channels flip negative between `alpha_perp = 1.0` (`+6.25e-5 / +1.72e-5`) and `1.5` (`+1.34e-5 / -1.65e-5`) / `2.0` (`-3.65e-5 / -5.07e-5`). `ep` PV flips negative by `alpha_perp = 1.0` (`-1.94e-6 / -1.64e-6`) and `ep` HK flips negative between `1.0` and `1.5`. `p2_can` vanishes identically (`0.0`) at `alpha_perp = 0.0` and grows *approximately* linearly negative with `alpha_perp` (e.g., `hk_bos` steps `-3.10, -3.17, -3.23, -3.30 × 10^-5`; doubling from `1.0` to `2.0` exceeds exact doubling by `1.52%–2.09%`).
  - *`M1` continuum-window sweep (`0.5, 1.0, 2.0, 4.0`):* Both `bare_clock` (= `micro_H_Z_phys` PV) and `ep` are `+` at `M1 ∈ {0.5, 1.0}`; above the continuum window (`M1 = 2.0`), `bare_clock` `pv_lichn` flips to `-1.87e-4` (and `pv_bos` flips to `-7.71e-4` at `M1 = 4.0`), whereas `ep` stays `+` through `M1 = 4.0`.
  - *Volume scaling & conformal Weyl ratios (`16×8×4`, `24×8×6`, `32×8×8`):* All 12 primary channels remain unanimously `+` across all 3 volumes; note transparently that `micro_H_Z_phys` HK magnitude grows with volume (`hk_bos`: `+3.43e-4 → +4.98e-4 → +6.73e-4`) while `ep` stays nearly volume-flat (`+9.56e-5 → +8.57e-5 → +8.11e-5`). Conformal HK Weyl ratios remain `< 2.4%` across all 3 volumes (`-2.39%, -2.12%, -2.28%` for `micro_H_Z_phys`; `-1.39%, -0.79%, -0.68%` for `ep`), while ungated PV Weyl ratios sit at `6.54%–8.43%` (`7.57%` / `7.99%` at default `24×8×6`).

---

### Explicit Scientific Scope & Complete Pre-Run & Post-Run Referee P2 Disclosures
1. **Effective-model & proxy scope:** `CB-013B` evaluates a scalar bosonic 5D slab operator and a scalar Lichnerowicz curvature proxy (`*_lichn`, $\xi = 1/4, -2$ loop, no spin connection or full DWF transport) on a finite 5D lattice (`L5 = 6`) within a locked dimensionless wall-unit continuum window ($\tau_{\mathrm{UV}} = 1.0, M_1 = 1.0$, where $1/\tau_{\mathrm{UV}} = 1.0$ sits above the probe's fastest discrete mode $p_{\mathrm{fast}}^2 = 0.61685$). Consequently, `V3` certifies a scoped positive resolution within this locked physical-wall prescription rather than a universal theorem over all possible UV cutoffs, spatial-clock definitions, or spin-2 covariant operators.
2. **Exact PV algebraic duplication across clock variants (Opus R2 P2):** Because $\det(Z \cdot \mathrm{Id})$ cancels exactly in the Pauli–Villars log-determinant ratio (`pv_reciprocal_inertia_det_cancellation`, verified numerically to `1.21e-7`), the two PV channels (`pv_bos`, `pv_lichn`) are algebraically identical across `micro_H_Z_phys`, `bare_clock`, and `micro_H_Z_meanclk`. Thus the `12` primary channels span `10` algebraically distinct observables, and `H3b`'s `8` IUT clauses span `6` algebraically distinct channels (conservative under max-$p$ IUT).
3. **Comparator splits across distinct modeling forks (Astra R2 P2.1, Opus R2 & Post-Run P2):** Using a spatially averaged wall clock (`micro_H_Z_meanclk`) reverses *both* HK channels (`hk_bos`, `hk_lichn`) negative on localized drives (`coh_vs_scram` and `plaq5d`, remaining `+` on `coh_only` and `heat`) while leaving PV identical (`+`). Separately, `cov_5d` (5D volume weighting) stays `+` on `coh_vs_scram` and HK under `heat`/`plaq5d` but flips negative on PV under `heat`/`plaq5d`; `p2_can` (dropped horizontal $K$ variation) and `bare_coord` (coordinate frame failing `L5 = 1`) remain uniformly negative.
4. **Regime-boundary precision & `p2_can` `L5 = 1` note (Opus R2 P2):** In the `alpha_perp` sweep, `ep` PV turns negative in `(0.5, 1.0]` (exact zero-crossing below `1.0`), and `p2_can` passes the `L5 = 1` diffeomorphism control trivially (`0.0`) because it has zero wall-stiffness dependence when `L5 = 1`.
5. **MALA-CLR boundary rejection & acceptance rate (Opus R2 & Post-Run P2.9):** In the Stage 99 thermal-bond MALA-CLR robustness check, `[0.05, 20.0]` is enforced by Metropolis–Hastings *proposal rejection* outside `[0.05, 20.0]` (valid MH on the truncated target; thus `min_K >= 0.05` holds by construction, with `min_K = 0.050004` showing bonds reach the floor, and `acc = 0.9865` near the `0.99` ceiling), confirming qualitative preservation of the 3-tier `K` hierarchy (`2.1965 < 2.4710 < 2.7013`) and positive `alpha_perp_heat = 0.3669`.
6. **Lean environment pin, code comments, Pillar 2 G0 bounds & rehearsal calibration history (Astra R2/Post-Run P2, Opus R2/Post-Run P2):** Recompiling `Living5DBulkWall.lean` requires Foundation commit **`6de15df7c`** (`wt-foundation-coherence-bridge-unified`, Rung 31 build) where `UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds` resides; the locked `bulk5d_study.py` retains three non-executing header/docstring comments from `v1.0.0` (`v1.0.0`, `M=9`, `s=2` while executable constants are `2.0.0`, `M=7`, `L5//2 = 3`); Pillar 2's numeric `G0` tolerances live in `bulk5d_study.py`; and all four pre-lock disjoint rehearsal archives (`cb-013b-rehearsal/`, `-v1/`, `-v2/`, `-r2/`) are preserved untouched to document the `v1→v2` calibration history (where normalizing to dimensionless wall units shifted affected HK slope magnitudes by `30–60×` and shifted `cov_5d` positive on `coh_vs_scram`, while `micro_H_Z_phys` was already positive in `v1`).

---

### Archived Receipts
- `experiments/physics/coherence_bridge/receipts/cb-013b/summary.json` (+ `.sha256`, SHA-256 `5cb61872baf70364bf93b58a8e8009a7db9a66df2dc80a363faa4c69c93b24b9`)
- `experiments/physics/coherence_bridge/receipts/cb-013b/stage99.json` (+ `.sha256`, SHA-256 `ff5e6812ffef51e3ccdbc7b8a33f23c575dd15a897d7a1c64bf52d570727a671`)
- `experiments/physics/coherence_bridge/receipts/cb-013b/block_01.json` .. `block_16.json` (+ `.sha256`; `block_01` SHA-256 `cd2230a3c6cd81692c960ca34ddad038732b8c22a254bc3308bdc245a58f0a3f`, `block_16` SHA-256 `b77ca7720964802e85170bc028ef2f6fa54e27702f980672b2b799ff70f01fe8`)
- `experiments/physics/coherence_bridge/receipts/run-013b.log`
- `experiments/physics/coherence_bridge/review-013b.md` (complete multi-model pre-run & post-run audit ledger)
- `experiments/physics/coherence_bridge/bulk5d-013b.html` (standalone interactive Pillar 1 + Pillar 3 visual comparison)
- `experiments/physics/coherence_bridge/Living5DBulkWall.lean` + `experiments/physics/coherence_bridge/receipts/lean-013b.log` (pinned to Foundation commit `6de15df7c`)
- Preserved disjoint rehearsals: `receipts/cb-013b-rehearsal/`, `receipts/cb-013b-rehearsal-v1/`, `receipts/cb-013b-rehearsal-v2/`, `receipts/cb-013b-rehearsal-r2/`
