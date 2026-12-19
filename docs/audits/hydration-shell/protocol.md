# Preregistered Protocol — Rung 31 Split First-Shell Hydration & Living-Cap Hydrophobic Study (`docs/audits/hydration-shell`)

## 1. Scientific Hypotheses & Honest Scope

This prospective, strictly blinded study tests two pure-geometry / living-lattice interventions on freshly generated balanced distortions of `1VII` (`n = 36`), `1CRN` (`n = 46`), and `1PGB` (`n = 56`), using zero neural networks, zero MSAs, and zero native-structure shortcuts:

1. **Split Short-Range Backbone + Forward Side-Chain Occlusion (`split_fs40`):**
   - **Backbone (`HYD`, `OXY`):** Short-range isotropic Cα occlusion proxy motivated by first-shell hydration geometry, `S_fs40 = sum_{|j-i|>=3} fall(d, 4.0, 7.0)` with octahedral reference scale `K_bb = 6.0`, `B_bb = S_fs40 / (6.0 + S_fs40)`. (This is a Cα occlusion proxy, not explicit water occupancy; `K = 6` is a reference scale, not uniquely determined by geometry. Note that shortening the transition from `[5.5, 10.5]` to `[4.0, 7.0]` increases the peak radial switch slope from `0.375` to `0.625 A^-1`, so both finite polar energy changes and directional derivatives along each selected hinge are recorded separately.)
   - **Side chains (`SC`, `TIP`):** Zero-parameter forward-hemisphere occlusion on `[5.5, 10.5]` with exact `S^2` solid-angle normalization `K_fwd = 6.0 * (1/4) = 1.5`, `B_sc = S_fwd / (1.5 + S_fwd)` (averaged over tip phases `{2, 6, 10}` for rotating `W`/`Y` tips).
   - **Neutral-only sensitivity:** `[3.5, 6.5]` (`fs35`, `K = 6`) is computed and sealed strictly on neutral prepacks only (no dynamic arm and excluded from dynamic checkpoint cross-scores).
   - **Amplitude controls (strictly disjoint calibration):** Because `split_fs40` changes both geometry and average polar amplitude, two amplitude-matched controls are calibrated once on the disjoint archived `docs/audits/water-response/inputs.json.gz` pool (`SHA-256 = ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf`, stride 6, 24 geometries):
     - `ALPHA_BB  = sum(E_BB_fs40) / sum(E_BB_iso) = 0.2541140426273098` (Arm 5 `split_iso_amp`: scales BB `iso` outside `max(B - I, 0)` while preserving unscaled forward SC!).
     - `ALPHA_ALL = sum(E_polar_split_fs40) / sum(E_polar_iso) = 0.30454999433209495` (Arm 6 `iso_amp_fs40`: scales uniform `iso` outside `max(B - I, 0)`).
     Group-specific scales `(bb_scale, sc_scale)` are applied consistently in rotamer selection (`turn`), Cartesian gradients (`contact_gradient`), tangent scoring (`partial`), proposal acceptance (`evaluate_at`), and checkpoint readout.

2. **Consistent Living-State Hydrophobic Saturation Cap (`cap_live`):**
   - For each phase `p in {0, 1, 2}`, reconstruct every active NP link with its **full physical edge weight `w_e`** (replicating phase-invariant CB–CB links into all 3 phases and restoring `w_e` for phase-specific `TIP` links), compute living potential `V_{e,p} = K_{e,p}^2 / 6 - c_{e,p} log I_0(K_{e,p})`, accumulate nonnegative half-gains `g_{e,p} = max(0, -0.5 * w_e * V_{e,p})` onto both endpoint residues `a, b`, evaluate `excess_i(z_{i,p}) = z_{i,p}^2 / (h_i + z_{i,p})` (`h_i = 1.60 * hydro[i]`) independently per phase, and average across the 3 phases:
     `E_np_live(K, c) = (1/3) sum_p [sum_e w_e V_{e,p} + sum_i excess_i(z_{i,p})] = (1/3) sum_p [sum_e max(w_e V_{e,p}, 0) - sum_i h_i z_{i,p} / (h_i + z_{i,p})]`.
   - Exact properties certified in `Tools/HydrationShell.lean`: (i) equilibrium shielding identity `E_np_live(K*, c) = shielded(c)`, (ii) living lag bounds `0 <= L_NP <= L_pair` where `L_NP = L_pair + A_live - A_eq`, (iii) simultaneous fixed-geometry discrete Lyapunov descent under `step6`, and (iv) fixed-coupling alignment monotonicity eliminating all same-direction (`all_nonneg` / `all_nonpos`) opposition against equilibrium.
   - Because `max(0, -0.5 w V)` has a continuous piecewise-smooth kink at `V = 0` when pre-existing residue loads are positive, identical full `eval_np_cap_live` is used across `partial`, `evaluate`, installed energy, and independent SciPy replay, and off-panel tests explicitly verify same-step tangents, smooth multiscale convergence away from switches, and exact one-sided derivatives at `V = 0`.

## 2. Locked 12-Arm Factorial Matrix

All 12 arms share identical block crankshaft motion (`spans {4, 8, 12}`), polar-only site energy (`site_law = 0`), `gated = 3` rotamer grid, alternating forward/reverse rotamer sweeps, 8 backbone opportunities at sweeps `3, 11, 19, 27, 35, 43, 51, 59`, 64 sweeps total, 3 deterministic rotamer starts `{0, 1, 2}`, midpoint checkpoint (move 4 / sweep 32), and primary endpoint (move 8 / sweep 64):

| # | Arm Name | Polar Shell (BB / SC) | Scales `(bb, sc)` | HB | NP | Cap |
|---|---|---|---|---|---|---|
| **1** | **`split_fs40_hb_live_np_live_cap_live`** | **fs40 / fwd** | **(1, 1)** | **Live** | **Live** | **Live** |
| 2 | `split_iso_hb_live_np_live_cap_live` | iso / fwd | (1, 1) | Live | Live | Live |
| 3 | `uniform_iso_hb_live_np_live_cap_live` | iso / iso | (1, 1) | Live | Live | Live |
| 4 | `uniform_fwd_hb_live_np_live_cap_live` | fwd / fwd | (1, 1) | Live | Live | Live |
| 5 | `split_iso_amp_hb_live_np_live_cap_live` | iso / fwd | `(ALPHA_BB, 1)` | Live | Live | Live |
| 6 | `iso_amp_fs40_hb_live_np_live_cap_live` | iso / iso | `(ALPHA_ALL, ALPHA_ALL)` | Live | Live | Live |
| 7 | `fs40_bb_iso_sc_hb_live_np_live_cap_live` | fs40 / iso | (1, 1) | Live | Live | Live |
| 8 | `split_fs40_hb_live_np_live_cap_eq` | fs40 / fwd | (1, 1) | Live | Live | Eq |
| 9 | `split_fs40_hb_live_np_eq_cap_eq` | fs40 / fwd | (1, 1) | Live | Eq | Eq |
| 10 | `split_fs40_hb_live_np_fixed_cap_live` | fs40 / fwd | (1, 1) | Live | Fixed warm | Live-state |
| 11 | `split_fs40_hb_eq_np_live_cap_live` | fs40 / fwd | (1, 1) | Eq | Live | Live |
| 12 | `split_fs40_hb_fixed_np_live_cap_live` | fs40 / fwd | (1, 1) | Fixed warm | Live | Live |

Arm 10 computes `cap_live` from its frozen warm `K_np` values and current alignment `c_np` so freezing the cap itself does not confound the NP adaptation contrast (`1 vs 10`).

## 3. Panel Generation, Blinding & Target-Wide Eligibility

- **Fresh disjoint seeds:** `SEED_BASE = 89710000`, `SHUFFLE_SEED = 89719999` (verified disjoint from `89410000`, `89510000`, `89610000` and their shuffle seeds).
- **Generator & matcher:** Unchanged `evolve_stratum` + `return_comfort` + `backbone_match.match_target` (globally uniform budgets `512/512/2048/1024`, 12 compact + 12 extended matched near/far pairs per target = 72 pairs / 144 candidates).
- **Blinding:** `hydration_worker.py` runs in an isolated subprocess receiving ONLY `inputs.json.gz` whose top-level keys are strictly `{"springs", "items", "pairs"}` and whose items contain strictly `{"sequence", "bb"}` (zero seeds, target IDs, stratum labels, or native coordinates; `seed_base` and `shuffle_seed` live exclusively in `labels.json.gz` and `source.json`). It seals `choices.json.gz` before `hydration_native.py` or `hydration_grade.py` executes.
- **Common & Own-Law Equilibrium Scores (exact Phase 4 background convention):**
  - Candidate-specific background constant `C_i = t["eq"] - (clash_0 + polar_0 + disulfide_0) - hb_eq_0 - directional_0` (retaining `burial_0 + shielded_0 + internal_0` and inherited local/backbone/spring background while excluding the inherited frozen directional offset).
  - Common equilibrium score `F_common(x) = C_i + E_clash(x) + ΔE_internal(x) + ΔE_burial(x) + ΔE_shielded^eq(x) + E_polar^{split_fs40}(x) + E_hb^eq(x)` (on neutral prepacks, `ΔE_internal = ΔE_burial = ΔE_shielded^eq = 0`).
  - Own-law equilibrium score `F_own(x) = C_i + E_clash(x) + ΔE_internal(x) + ΔE_burial(x) + ΔE_shielded^eq(x) + E_polar^arm(x) + E_hb^own(x)`.
- **Strict target-wide recognition eligibility:** A target is confirmatory-eligible across both strata iff `matching["ok"]`, both `compact` and `extended` stratum balance checks pass, AND all pooled balance gates pass. Failure of any single balance check excludes the entire target from all confirmatory recognition gates (including both neutral Gate A sub-gates and Gates D–E).

## 4. Preregistered Shared Gates A–E (6 Target × Stratum Cells; Universal Claim Requires 6/6)

All ranking accuracies award half-credit (`0.5`) to exact ties. Primary endpoint is sweep 64; midpoint (sweep 32), isotropic-selected (`starts_iso`), and own-law (`starts_own`) results are published alongside primary common-selected (`starts`) and 3-start-averaged (`avg3`) results.

1. **Gate A — Geometry (`gate_A_neutral_sc`, `gate_A_neutral_full`, `gate_A_dynamic`, `gate_A_geometry`):**
   - `gate_A_neutral_sc`: Target-wide eligible AND on identical neutral prepacks, `polar_fwd_sc` has positive mean gap AND strictly higher mean gap and accuracy than both `polar_iso_sc` and `polar_rev_sc_only`.
   - `gate_A_neutral_full`: Target-wide eligible AND full neutral Arm 1 (`score_common`) has positive mean gap AND strictly higher accuracy than neutral Arms 2–6 (`split_iso`, `uniform_iso`, `uniform_fwd`, `split_iso_amp`, `iso_amp_fs40`). (Arm 7 `fs40_bb_iso_sc` and `fs35` are reported separately.)
   - `gate_A_dynamic`: On near-band trajectories, Arm 1 achieves strictly lower mean `ΔRMSD` AND strictly lower mean `ΔD_s` than ALL of Arms 2–7, on BOTH common-selected starts AND casewise 3-start averages (`avg3`). Each individual pairwise contrast (`1 vs 2..7`) and the factorial interaction `(1 - 2) - (7 - 3)` are published independently.
   - `gate_A_geometry`: Conjunction of all three sub-gates above.
2. **Gate B — Restoration (`gate_B_directional`, `gate_B_restoration`):**
   - Preserves Phase 4 thresholds verbatim on near-band Arm 1: mean and median `ΔRMSD < 0` with `> n/2` improving `RMSD`, mean and median `ΔD_s < 0` with `> n/2` improving `D_s`, mean `Δ|R_g - R_0| < 0`, median `ΔR_g > 0` (compact) / `< 0` (extended). Pooled mixed-stratum `"all"` omits signed-`R_g` Gate B verdicts (`null`).
   - `gate_B_restoration` additionally requires mean `ΔRMSD <= -0.10 A` and mean `ΔD_s <= -0.03 A`.
   - Both squared components of `RMSD^2 = (R_g - R_0)^2 + (R_g / R_0) D_s^2` (`Δ((R_g - R_0)^2)` and `Δ((R_g / R_0) D_s^2)`) and prespecified neutral-prepack `clash0` bins (`< 4`, `[4, 8)`, `>= 8`, nested at case level with per-target counts and continuous Pearson `r`) are reported descriptively.
3. **Gate C — Native Stability (`gate_C_native`, `gate_C_native_mid`):**
   - Post-seal on each measured native protein (`1VII`, `1CRN`, `1PGB`), Arm 1 achieves strictly lower `rmsd_drift` AND strictly lower `abs_d_rg` than BOTH Arm 2 (`split_iso`) AND Arm 4 (`uniform_fwd`), for BOTH common-selected AND 3-start-averaged (`avg3`) starts. Shape drift, signed `ΔR_g`, and comparisons to Arms 3, 5, 6 are reported separately. Universal native claim requires 3/3 targets (`6/6` cells).
4. **Gate D — Dynamic Recognition (`gate_D_recognition_common`, `gate_D_recognition_own`):**
   - Target-wide eligible, endpoint Arm 1 accuracy `> 0.5`, positive mean gap, AND strictly higher accuracy than neutral Arm 1 AND endpoint Arms 2–6. Graded separately on common equilibrium score (`score_common`) and each arm's own equilibrium score (`score_own`).
5. **Gate E — Living Adaptation (`cap`, `np`, `hb` separated for refinement & recognition):**
   - `gate_E_cap_refinement` (Arm 1 vs Arm 8), `gate_E_np_refinement` (Arm 1 vs BOTH Arms 9 & 10), `gate_E_hb_refinement` (Arm 1 vs BOTH Arms 11 & 12): require actual same-start trajectory divergence (`same_start_diverged_any > 0`) AND strictly better paired mean `ΔRMSD` and `ΔD_s` (both common-selected and `avg3`) against every control in the contrast.
   - `gate_E_{cap,np,hb}_recognition_{common,own}`: target-wide eligible AND strictly higher accuracy than every control in the contrast.

## 5. Move-Level Opposition & Verification Guarantees

- Moves are partitioned into four alignment-direction classes (`all_nonneg`, `all_nonpos`, `mixed`, `unchanged`, tolerance `1e-12`), reporting accepted moves and all slots separately with opposition defined by `moved and |ΔE_eq| > 1e-9 and |ΔE_live| > 1e-9 and (ΔE_eq * ΔE_live < 0)`. Any opposition in `all_nonneg` or `all_nonpos` for any `cap_live` arm across any of the 3 starts is a hard verification failure in both `hydration_verify.py` and `check_hydration.py`.
- SciPy independently replays every trial across all 64 sweeps, rebuilding full per-phase residue loads at every recorded state and after every coupling update, checking `0 <= L_NP <= L_pair`, discrete fixed-geometry Lyapunov nonincrease, and exact parity against C++.
- Two sequential clean-Git runs (`run1` and `run2`) must match byte-for-byte (`diff -qr` exit `0`) across all output payloads and `.sha256` sidecars.
