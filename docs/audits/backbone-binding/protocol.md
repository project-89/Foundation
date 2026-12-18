# Preregistered Protocol — Rung 31 Responsive Backbone Binding & Bounded 3D Coordination (`backbone-binding`)

## 1. Scientific Question & Hypotheses

Building directly on the sealed diagnosis in `docs/audits/fold-capacity/`, this study tests two targeted physical mechanisms on a freshly seeded, balanced over-compact + over-extended protein panel (`1VII`, `1CRN`, `1PGB`), under living alignment-coupled CliffordCLR (`dK/dt != 0`) with zero neural networks, zero evolutionary data, and zero native-structure leakage:

1. **Responsive cooperative backbone hydrogen-bond binding (`hb_live_warm`):** Replace the previously frozen input backbone H-bond offset `t["terms"]["hb"]` during backbone motion with the live cooperative NH-O backbone H-bond potential `22 * sum_e V(K_e, c_e(x), 6)` (`Tools/elastic_environment.hpp`), evolved simultaneously with site couplings via `K_e(t+1) = K_e(t) + c_e(x) R_0(K_e(t)) - K_e(t) / 3`, and tested against `hb_held` (frozen input energy), `hb_eq` (instantaneous zero-lag equilibrium), and `hb_fixed_warm` (static warm couplings, `dK_hb/dt = 0`).
2. **Kissing-number-bounded 3D site coordination (`lang12` / `r_sat`):** Cap the raw 3D local coordination `n_local(i) + S_g` via the zero-parameter rational saturation form `r_sat(g) = n_local(i) + (12 - n_local(i)) S_g / ((12 - n_local(i)) + S_g) < 12` (applying saturation once to the phase-averaged raw `S_g` while leaving `B_g` and literal terminal `r = 2` behavior unchanged), tested directly against unbounded `r_unb = n_local + S` and fixed `r = 6`.

**Honest interpretive caveats preregistered up front:**
- Over the 32-sweep / 4-move schedule (`s = 3, 11, 19, 27`), warm-initialized living HB couplings on initially absent edges decay geometrically (`(2/3)^t`), so `hb_live_warm` primarily tests retention and strengthening of pre-existing or weakly pre-aligned bonds rather than rapid de novo recruitment from `c_e = 0`. Both populations (`c0 == 0` vs `0 < c0 <= 2/3`) are tracked explicitly.
- Backbone N-H and C=O groups participate in both the heavy-atom polar exchange model (`1.60 * (B - c)` and site `V_min`) and the directed cooperative backbone H-bond graph (`22 * sum V`). Inherited weights are kept unmodified prospectively; overlap and bifurcation are logged explicitly without claiming physical independence of the additive terms.
- The kissing number `12` is a physically motivated modeling ceiling rather than a geometric theorem for distance-weighted C-alpha shell sums; `tanh12` is recorded as a preregistered endpoint sensitivity readout.

## 2. Formal Mathematical Companion (`Tools/BackboneBinding.lean`)

32 standalone Lean 4 theorems compiled with `lake env lean -DwarningAsError=true` (`docs/audits/backbone-binding/axioms.txt`, strictly `[propext, Classical.choice, Quot.sound]`):
- `rSat_bounds`, `rSat_compression`, `rSat_terminal_zero`, `rSat_strictMono`: `n <= rSat n S < 12`, exact loss `S^2 / (12 - n + S)`, literal `rSat 2 0 = 2`.
- `interior_sat_supercrit_iff`, `interior_sat_supercrit_sqrt_iff`, `interior_sat_fast_recovery_iff`: exact interior (`n = 4, H = 8`) thresholds `B(S) rSat 4 S > 4 <=> S^2 - 3S - 24 > 0 <=> S > (3 + sqrt(105))/2 (~6.6235)` and `B(S) rSat 4 S > 8 <=> S > 24`. Applicability: exact for backbone sites (`HYD`/`OXY`, single phase); for rotating side-chain `TIP` sites (`ShellCalc` averages `B = mean_phase(S_p/(6+S_p))` and `S = mean_phase(S_p)` separately), concavity makes `B(S) · rSat(n, S)` an upper envelope (necessary under full satisfaction, not generally sufficient).
- `log_I0_le_self`, `edgeClrPotential_lower_bound`, `vmin_uniform_bounds`, `weighted_site_vmin_bounds`, `hb_vmin_uniform_bounds`: uniform energy floors `-3 < V_min(c, rSat) <= 0` (`-4.8` weighted) and `-3/2 <= V_min(c, 6) <= 0` (`-33` weighted).
- `site_step_invariant`, `hb_step_invariant`: invariant coupling boxes `0 <= K_site <= 6` and `0 < K_hb <= 3`.
- `joint_living_descent`, `protein_joint_descent`, `hb_geometry_diff_identity`: exact simultaneous fixed-geometry discrete Lyapunov descent for both site and backbone H-bond couplings, and exact cancellation of the quadratic HB penalty across fixed-coupling backbone probes.

## 3. Freshly Seeded Panel & Lexicographic Matcher

- **Targets:** `1VII` (36 res), `1CRN` (46 res), `1PGB` (56 res). 12 compact (`R_g <= R_0 - 0.10 A`) + 12 extended (`R_g >= R_0 + 0.10 A`) matched `(near, far)` pairs per target = 72 pairs = 144 anonymous cases.
- **Fresh disjoint seeds:** `SEED_BASE = 89510000`, `SHUFFLE_SEED = 89519999` (disjoint from `fold-capacity`'s `89410000 / 89419999` and all other repo seeds). Globally uniform budgets across all three targets: `near = (512 compact, 512 extended)`, `far = (2048 compact, 1024 extended)`.
- **Lexicographic feasibility-first matching (`Tools/backbone_match.py`):**
  1. Disjoint pairs satisfying all individual calipers (`strain, clash, local, backbone` + `|R_g,near - R_g,far| <= 0.05 A`).
  2. Minimize hard mandatory gate violations ONLY (within-stratum `|SMD| <= 0.10`, `KS <= 3/12`, `|pos - neg| <= 2`; pooled `|SMD| <= 0.10`, `KS <= 4/24`), with an optional deterministic feasibility-preserving compact pass if pooled remains violated after extended matching.
  3. Only once mandatory violation equals zero, permit strictly feasibility-preserving moves optimizing smooth within-limit discrepancies and secondary cross-near balance.
- **No outcome-conditioned redraws:** If any target misses any mandatory gate (compact, extended, or pooled), the entire target is automatically marked `exploratory` and excluded from confirmatory recognition claims across both strata and eligible aggregates.
- **Strict target-wide recognition eligibility:** Requires `compact_ok AND extended_ok AND pooled_ok` (`balance["ok"] == True`). Neither stratum of a target may enter confirmatory recognition if the sibling stratum or pooled balance fails.

## 4. Disjoint Calibration of Blind Compaction Control (`BLIND_ALPHA_SAT`)

Calibrated once on the disjoint archived `docs/audits/water-response/inputs.json.gz` (pinned SHA-256 `ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf`, stride-6 = 24 cases, 2,007 single-angle probes) matching the RMS directional hinge slope of `1.60 * sum V_min(B, r_sat)` to `1.60 * sum V_min(c, r_sat)` (`Tools/backbone_calibrate.py`):
- `rms_clr = 0.2961004626863929`, `rms_blind = 0.719761122746412`
- Frozen **`BLIND_ALPHA_SAT = 0.41138713015862033`** (unbounded parity check reproduced `0.5439779091715874` bit-exact).

## 5. Locked 14-Arm Experimental Matrix

Every arm runs 3 starts x 32 sweeps x 4 fresh-water backbone opportunities (`s = 3, 11, 19, 27`) with identical probing and backtracking budgets:

| # | Arm Name | Motion | Backbone HB | Site Law & Coord |
|---:|---|---|---|---|
| 1 | `single_hb_held_r6_lag_live_high` | Single | Held | `r=6` lag live high (historical) |
| 2 | `single_hb_held_unb_clr_live_warm` | Single | Held | Unbounded CLR live warm (`fold-capacity` primary) |
| 3 | `single_hb_held_sat_clr_live_warm` | Single | Held | Saturated CLR live warm (saturation alone) |
| 4 | `single_hb_live_r6_lag_live_high` | Single | Live warm | `r=6` lag live high (HB alone vs `r=6`) |
| 5 | `single_hb_live_unb_clr_live_warm` | Single | Live warm | Unbounded CLR live warm |
| **6** | **`single_hb_live_sat_clr_live_warm`** | **Single** | **Live warm** | **Saturated CLR live warm (PRIMARY)** |
| 7 | `single_hb_eq_sat_clr_live_warm` | Single | Equilibrium | Saturated CLR live warm (HB zero-lag control) |
| 8 | `single_hb_fixed_sat_clr_live_warm` | Single | Fixed warm | Saturated CLR live warm (HB frozen-K control) |
| 9 | `single_hb_live_sat_clr_fixed_warm` | Single | Live warm | Saturated CLR fixed warm (Site frozen-K control) |
| 10 | `single_hb_live_sat_clr_eq` | Single | Live warm | Saturated CLR eq (Site zero-lag control) |
| 11 | `single_hb_live_sat_blind_live_warm` | Single | Live warm | Saturated blind compaction live warm |
| 12 | `block_hb_held_sat_clr_live_warm` | Block | Held | Saturated CLR live warm |
| 13 | `block_hb_live_unb_clr_live_warm` | Block | Live warm | Unbounded CLR live warm |
| 14 | `block_hb_live_sat_clr_live_warm` | Block | Live warm | Saturated CLR live warm |

## 6. Fair Endpoint Recognition Readout & Restart Selection

Let `C_i = t_i["eq"] - sum_{q in {clash, polar, disulfide, hb, directional}} t_i["terms"][q]` and
`M_i(x) = C_i + E_clash(x) + dE_internal(x) + dE_solvent(x) + 1.60 * sum_g (B_g - c_g)`.

- **Primary common endpoint score (identical formula for all 14 arms):**
  `F_common(x) = M_i(x) + 22 * sum_e V_min(c_e(x), 6) + 1.60 * sum_g V_min(c_g(x), r_sat,g(x))`
- **Own-law equilibrium score (complete physical model per arm, excluding transient site/HB lag and frozen directional offset):**
  `F_own(x) = M_i(x) + H_own(x) + V_site,own(x)`, where `H_own = H_eq(x_0)` for `hb_held` and `H_eq(x_end)` for responsive HB treatments.
- **Restart selection:** Primary restart `starts_common` minimizes `F_common(x)` across the 3 starts and is frozen for all fixed-endpoint cross-scores (`common_no_hb`, `common_held_hb`, `common_r6`, `common_unb`, `common_tanh12`, `common_blind`) and primary refinement reporting. `starts_own` (minimizing `F_own(x)`) and 3-restart averages are reported separately alongside agreement counts.

## 7. Preregistered Descriptive Gates (Evaluated on Primary Arm 6 across all 6 Target x Stratum Cells)

All gates preserve the exact numerical thresholds of `fold-capacity`:
- **Gate A (Physical Site Activation):** Compare Arm 6 vs Arm 4 (`hb_live + r=6`) on Arm 6's persistent supercritical site indices (`c*r > 4` at slot 0 and end): `frac_sup_slot3 >= 0.05`, `persistent_n > 0`, 100% of persistent sites `K_end > 0`, `mean(K_end) > 0.50`, and `mean(K_end) > 2 * mean(K_end, Arm 4)`. Note: `1VII extended` sat near `5.2%` under `lang12` in counterfactual replay; the `5%` gate is retained unchanged.
- **Gate B (Bidirectional Restoration):** On Arm 6 (`starts_common`):
  - `directional`: `mean(dRMSD) < 0`, `median(dRMSD) < 0`, `> 50%` closer on RMSD; `mean(dD_s) < 0`, `median(dD_s) < 0`, `> 50%` closer on `D_s`; `mean(d|R_g - R_0|) < 0`; `median(dR_g) > 0` (compact) or `< 0` (extended).
  - `strict`: `directional` AND `mean(dRMSD) <= -0.10 A` AND `mean(dD_s) <= -0.03 A`.
- **Gate C (Wrong-Way Move Reduction):** Arm 6 strictly beats BOTH Arm 4 (`r6_lag+hb_live`) AND Arm 11 (`sat_blind+hb_live`) on fewer RMSD-outward moves, `>=` RMSD-inward moves, and strictly lower outward/accepted fraction. Direct contrasts vs Arm 3 (`hb_held`) and Arm 5 (`unb`) are reported separately.
- **Gate D (Matched-Radius Recognition):** Published separately for **Common Score (`gate_D_recognition_common`, `starts_common`)** and **Own-Law Score (`gate_D_recognition_own`, `starts_own`)**: requires `eligible_recognition`, accuracy `> 0.50`, and strict superiority over BOTH Arm 4 and Arm 11 (half-credit for ties).
- **Gate E (Isolated Living Adaptation Advantage):**
  - **E-HB:** Arm 6 beats BOTH Arm 7 (`hb_eq`) AND Arm 8 (`hb_fixed_warm`) on paired `dRMSD` and `dD_s` (both `starts_common` and 3-restart average) for refinement, and on `rank_common` (plus separate `rank_own`) for recognition.
  - **E-Site:** Arm 6 beats BOTH Arm 9 (`site_fixed_warm`) AND Arm 10 (`site_eq`) under the identical paired criteria.
- **Prespecified Factorial & Diagnostic Reporting:**
  - `6 vs 3` (HB under saturation), `6 vs 5` (saturation under living HB), `(6 - 5) - (3 - 2)` (interaction), `14 vs 12` & `14 vs 13` (block replication).
  - Complete HB diagnostic panel (supercritical edge counts pre/post, persistent/lost/recruited split by `c0 == 0` vs `0 < c0 <= 2/3`, `K_0`, `K_end`, `K*`, `hb_lag`, donor/acceptor sharing, heavy-atom overlap, distinct endpoints). Strict `K_e > 0` is NOT used as evidence of HB activation.
  - Accepted move energy budgets reported BOTH by RMSD direction (`inward`/`outward`) AND by radius direction (`dR_g > 0` expanding vs `dR_g < 0` contracting), including backbone vs side-chain polar splits and HB equilibrium/lag splits.

## 8. Provenance, Determinism & Verification

- Clean Git `HEAD` lock (`source.json`, `pre_run_bundle_sha256`).
- Two independent end-to-end replays (`run1`, `run2`) under Python 3.11.2, single-thread BLAS (`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`), requiring `diff -qr` exit 0.
- Full independent audit via `Tools/backbone_study.py check` (`Tools/check_backbone.py`, zero imports from verifier/grader).
