# Preregistered Protocol — Rung 31 Directional Water Occlusion, Concerted Crankshaft Motion & Living HB/NP Lattice

## 1. Scientific Hypotheses

This prospective study tests three tightly coupled pure-geometry and living-lattice mechanisms on a freshly seeded, pure-geometry balanced panel of 3D protein distortions (`1VII`, `1CRN`, `1PGB`; 144 conformations = 72 matched near/far pairs across 6 target × stratum cells):

1. **Directional Forward-Hemisphere Water Occlusion (Zero-Parameter Geometry vs Amplitude Weakening):** Replacing the isotropic water burial count (`K_iso = 6`) with the `C^2` forward-hemisphere directional occlusion kernel along each polar group's actual outward anchor ray (`N->H`, `C->O`, `CA->SC`, `CB->TIP`), normalized by its exact `S^2` solid-angle mean `K_fwd = 6 * (1/4) = 1.5`, lowers spurious burial penalties on solvent-facing groups while preserving interior burial under the exact weighted-moment hypothesis `4 * S_fwd = S_iso`. Including an **amplitude-matched isotropic control** (`Iso x alpha_iso`, calibrated once on the disjoint archived `water-response` 24-case pool) separates genuine directional geometry from simply weakening the polar desolvation weight.
2. **Primary Concerted Block Crankshaft Motion over an 8-Move / 64-Sweep Schedule:** Elevating concerted local crankshaft moves (spans `4, 8, 12`) to the primary motion engine over 8 backbone opportunities / 64 sweeps (with safe `slot % 4` phase sampling and dual full checkpoints at move 4 / sweep 32 and move 8 / sweep 64) eliminates single-torsion lever-arm blow-up while testing whether directional occlusion reverses extended-chain expansion and stabilizes measured native folds (`1VII`, `1CRN`, `1PGB`) in a separate post-seal diagnostic.
3. **Joint Living CliffordCLR Lattice (`dK/dt != 0`) on Cooperative Backbone H-Bonds AND Phase-Resolved Nonpolar Contacts:** Demoting polar-site CLR (`V_sat`) to an explicit endpoint cross-score and historical bridge arm (Arms 1–11 use a genuine polar-only site law `E_polar = 1.60 * scale * sum_g max(B_g - I_g, 0)` with zero site `V` or site lag), and placing living `CliffordCLR` (`r = 6`, `eta = 1`, 8 warm init sweeps from `K*(0.88, 6)`) on BOTH cooperative backbone H-bonds (`w = 22.0`) AND phase-resolved nonpolar hydrophobic contacts (1 coupling per phase-invariant `CB-CB` link with weight `w_e`, and 3 separate phase couplings per `TIP`-containing link with weight `w_e / 3`, keeping the equilibrium saturation cap `A_p(x)` invariant as in `PeptideWater.lean` and `DirectionalShell.lean`). Isolated instantaneous-equilibrium (`eq`) and frozen-warm (`fixed`) controls are run separately for HB and NP.

## 2. Exact Mathematical Specification

### 2.1 Directional Polar Water Occlusion
For each active polar group `g` on residue `i` with site position `p_g` and outward unit vector `u_g = (p_g - a_g) / ||p_g - a_g||` (using `exchange::Group.anchor`: `N->H`, `C->O`, `CA->SC` retaining the literal residue-0 construction normalized for direction, and `CB->TIP` separately per side-chain phase `p in {2, 6, 10}` for nonzero-reach `TIP` sites):
- Radial neighbor weight over all residues `j` with `|j - i| >= 3` and `d_j = ||x_{j,CA} - p_g|| < 10.5 A`:
  `w_r(d_j) = fall(d_j; 5.5, 10.5) = q(clamp((10.5 - d_j)/5, 0, 1))`, where `q(u) = 10u^3 - 15u^4 + 6u^5`.
- Cosine angle `cos theta_j = clamp(((x_{j,CA} - p_g) . u_g) / d_j, -1, 1)`.
- Degenerate vectors (`||p_g - a_g|| <= 1e-12` or `d_j <= 1e-12` or nonfinite) are explicitly detected, rejected at proposal time, and counted (`degenerate_proposals`); initial geometries are checked separately.
- Directional sums and exact solid-angle-matched normalizers (`Tools/DirectionalShell.lean`):
  - Isotropic: `S_iso = sum w_r`, `B_iso = S_iso / (6 + S_iso)`.
  - Forward quintic (PRIMARY): `S_fwd = sum w_r * I[cos theta > 0] * q(cos theta)`, `B_fwd = S_fwd / (1.5 + S_fwd)`.
  - Squared cone (sensitivity): `S_cone = sum w_r * ((1 + cos theta)/2)^2`, `B_cone = S_cone / (2 + S_cone)`.
  - Hemisphere quintic (sensitivity): `S_hemi = sum w_r * q((1 + cos theta)/2)`, `B_hemi = S_hemi / (3 + S_hemi)`.
  - Reversed forward ray (negative orientation control): `S_rev = sum w_r * I[cos theta < 0] * q(-cos theta)`, `B_rev = S_rev / (1.5 + S_rev)`.
- Rotating side-chain `TIP` groups average the three **burial fractions** `B_m = (1/3) sum_{p in {2,6,10}} B_m^(p)` before applying `c = min(B_m, I)` (Jensen concavity formalized in `burial_phase3_avg_le`).
- Diagnostic coordination `r_sat` retains the isotropic neighbor count `S_iso`: `r_sat = n_local + (12 - n_local) S_iso / ((12 - n_local) + S_iso)`.

### 2.2 Disjoint Amplitude-Matched Isotropic Calibration (`alpha_iso`)
Calibrated once by `Tools/directional_calibrate.py` strictly on the archived anonymous `docs/audits/water-response/inputs.json.gz` (pinned SHA-256 `ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf`, deterministic stride-6 subsample = 24 geometries across lengths 36, 46, 56; zero native structures, labels, or fresh-panel inputs read):
- On neutral steric prepacks `I_0`: `alpha_iso = mean(E_polar_fwd) / mean(E_polar_iso) = 27.86261279838784 / 38.918026945693356 = 0.7159307648681069` (`ISO_AMP_SCALE`).
- `alpha_iso` is an exploratory calibration constant from a disjoint archive to separate amplitude weakening from angular geometry, NOT a fundamental physical constant.

### 2.3 Phase-Resolved Living Nonpolar Contacts & Backbone H-Bonds
- **Backbone H-bonds:** `r = 6`, `w_hb = 22.0` per `(i, j)` pair (`i >= 1`, non-Pro, `|i - j| >= 3`).
- **Phase-resolved nonpolar contacts:** For each nonpolar link `e` with weight `w_e`:
  - Phase-invariant (`CB-CB`, no `TIP` slot): 1 coupling state `K_s` with weight `w_s = w_e`.
  - Phase-dependent (`TIP` slot on either end): 3 separate coupling states `K_{s,p}` (`p in {2, 6, 10}`) each with weight `w_s = w_e / 3`.
  - Equilibrium shielding identity (enforced at `< 1e-10` in C++ `ShellCalc`, checked at `< 1e-6` in the general SciPy trial verifier, observed at `3.55e-15` on the archived calibration pool): `E_shielded^eq(x) = A_avg(x) + sum_s w_s V_min(c_s(x), 6)`, where `A_avg(x) = (1/3) sum_p A_p(x)` is the phase-averaged equilibrium load cap.
  - Living nonpolar energy: `E_np^live(x, K_np) = A_avg(x) + sum_s w_s V(K_s, c_s(x), 6) = E_shielded^eq(x) + L_np(x, K_np)`, where `L_np >= 0` vanishes identically at equilibrium.
- **Warm initialization & update schedule:** All live and frozen-warm HB and NP networks start at `K*(0.88, 6)` and receive 8 fixed-geometry `r = 6` CliffordCLR updates (`K <- K + c R_0(K) - K/3`) on `x_0` before sweep 0. Living networks update once at the end of each of the 64 sweeps. Backbone proposals occur at `s % 8 == 3` (`s = 3, 11, 19, 27, 35, 43, 51, 59`; slots `0..7`), using safe window phase `slot % 4`. Full checkpoints are recorded after sweep 32 (`s = 31`, 4 moves) and sweep 64 (`s = 63`, 8 moves).

## 3. Locked 12-Arm Matrix (8 Moves / 64 Sweeps, 3 Starts Each)

Site `V_sat` energy and lag are identically zero in Arms 1–11 (genuine polar-only site law in energy, rotamers, Cartesian contact gradient, and proposal scoring).

| # | Arm Name | Motion | Polar Shell | Site Law | HB Lattice | NP Lattice | Purpose |
|---:|---|---|---|---|---|---|---|
| **1** | `block_fwd_hb_live_np_live` | Block (4,8,12) | Forward (`K=1.5`) | Polar-only | Live warm | Live warm | **PRIMARY** |
| 2 | `block_iso_hb_live_np_live` | Block | Iso (`K=6`) | Polar-only | Live warm | Live warm | Directional effect (`1 vs 2`) |
| 3 | `block_iso_amp_hb_live_np_live` | Block | Iso × `alpha_iso` | Polar-only | Live warm | Live warm | Amplitude control (`1 vs 3`) |
| 4 | `single_fwd_hb_live_np_live` | Single (`phi/psi`) | Forward | Polar-only | Live warm | Live warm | Motion effect (`1 vs 4`) |
| 5 | `single_iso_hb_live_np_live` | Single | Iso | Polar-only | Live warm | Live warm | Shell × motion (`(1-2)-(4-5)`) |
| 6 | `block_fwd_hb_eq_np_live` | Block | Forward | Polar-only | Equilibrium | Live warm | HB zero-lag control (`1 vs 6`) |
| 7 | `block_fwd_hb_fixed_np_live` | Block | Forward | Polar-only | Frozen warm | Live warm | HB adaptation control (`1 vs 7`) |
| 8 | `block_fwd_hb_live_np_eq` | Block | Forward | Polar-only | Live warm | Equilibrium | NP zero-lag control (`1 vs 8`) |
| 9 | `block_fwd_hb_live_np_fixed` | Block | Forward | Polar-only | Live warm | Frozen warm | NP adaptation control (`1 vs 9`) |
| 10 | `block_fwd_hb_held_np_live` | Block | Forward | Polar-only | Held (off) | Live warm | Cooperative HB ablation (`1 vs 10`) |
| 11 | `block_iso_hb_live_np_eq` | Block | Iso | Polar-only | Live warm | Equilibrium | Historical bridge without site |
| 12 | `block_iso_hb_live_np_eq_sat_site` | Block | Iso | Living `V_sat` | Live warm | Equilibrium | Historical Arm 14 bridge (sweep-32 parity) |

## 4. Panel, Blinding, Common Score & Post-Seal Native Diagnostic

- **Fresh disjoint seeds:** `SEED_BASE = 89610000`, `SHUFFLE_SEED = 89619999` (disjoint from `fold-capacity` `89410000/89419999` and `backbone-binding` `89510000/89519999`), globally uniform draw budgets (`near: 512/512`, `far: 2048 compact / 1024 extended`), strict feasibility-first lexicographic matcher (`backbone_match.match_target`), and **strict target-wide recognition eligibility** (a target is confirmatory-eligible only if compact, extended, AND pooled balance gates all pass; any failure marks both strata exploratory).
- **Strict blinding:** `Tools/directional_worker.py` runs in an isolated subprocess receiving ONLY `inputs.json.gz` (anonymous sequences, backbones, springs, unoriented fixtures), writes 8 trajectory shards (`trajectories-0..7.json.gz`) and `choices.json.gz` (sealing end, mid, neutral, and `R_g`-baseline choices). Neither `directional_worker.py` nor `directional_calibrate.py` directly imports label/measured/native modules or reads any target identity, label, or measured structure (noting that `bend_model` transitively imports `contact_panel.require` as a shared assertion helper without accessing target tables).
- **Common Endpoint Recognition Score `F_common(x)` & Own-Law / Cross-Score Conventions:**
  - Background constant `C_i = t["eq"] - (clash_0 + polar_0 + disulfide_0) - hb_eq_0 - directional_0` (retaining `burial_0 + shielded_0 + internal_0` and excluding the inherited frozen directional offset).
  - Common forward equilibrium score (identical for all 12 arms, recomputed from each arm's endpoint coordinates and forward shell, never reusing isotropic stored polar values):
    `F_common(x) = C_i + E_clash(x) + ΔE_internal(x) + ΔE_burial(x) + ΔE_shielded^eq(x) + 1.60 * sum_g max(B_fwd,g(x) - I_g(x), 0) + 22 * sum_e V_min(c_hb,e(x), 6)`
  - Own-law equilibrium score `F_own(x) = C_i + E_clash(x) + ΔE_internal(x) + ΔE_burial(x) + ΔE_shielded^eq(x) + E_polar^arm(x) + E_hb^own(x) + V_site^arm(x)`, where `E_polar^arm` uses the arm's own polar shell (`fwd`, `iso`, or `alpha_iso * iso`), `E_hb^own` equals `hb_eq_0` for held-HB Arm 10 and `hb_eq(x)` for all other arms, and `V_site^arm` is `0` in Arms 1–11 and `1.60 * sum V_min(min(B_iso, I), r_sat)` in historical bridge Arm 12.
  - Primary restart selector: `starts_common` (minimizing `F_common` at sweep 64; `mid_starts` at sweep 32). All refinement and move summaries (`moves` at sweep 64; `moves_mid` from `mid_starts` at sweep 32) are evaluated on the **near-band population** (12 near cases per cell, 72 near cases pooled), matching all prior Rung 31 studies.
  - Published sensitivity selectors & fixed-endpoint cross-scores at BOTH sweep 32 and sweep 64: `starts_iso` (minimizing `F_iso_common`), `starts_own`, 3-start averages, `iso_common`, `iso_amp_common`, `cone_common`, `hemi_common`, `rev_common`, `site_sat` (`iso` polar + isotropic `V_sat`), `fwd_site_sat` (`fwd` polar + isotropic `V_sat` binding), and `inherited`.
- **Measured Native-Fold Stability Diagnostic (`Tools/directional_native.py`):** Runs STRICTLY AFTER `choices.json.gz` is sealed on the 3 measured native backbones (`1VII`, `1CRN`, `1PGB`), rebuilding all side chains from sequence and geometry across all 12 arms × 3 starts × 8 moves, reporting RMSD drift, `D_s`, `ΔR_g`, and `|ΔR_g|` at both sweep-32 and sweep-64 checkpoints for common-selected, iso-selected, own-selected, and 3-start averages.

## 5. Preregistered Gates A–E (Descriptive Per Cell; Universal Claim Requires 6/6 Cells)

Evaluated at the primary sweep-64 (8-move) endpoint for every `(target × stratum)` cell (`1VII/1CRN/1PGB × compact/extended`), with pooled and sweep-32 (4-move) summaries published separately alongside:

- **Gate A — Directional Specificity:**
  - `gate_A_neutral`: Requires strict target-wide `eligible_recognition` AND on identical neutral prepacks, forward polar mean far-minus-near gap `> 0` and strictly greater than isotropic, scaled-isotropic, and reversed-ray polar mean gaps; AND forward polar accuracy strictly exceeds isotropic and reversed-ray polar accuracy.
  - `gate_A_dynamic`: On near-band conformations, Arm 1 achieves strictly better (lower) mean `ΔRMSD` AND mean `ΔD_s` than BOTH Arm 2 (`iso`) and Arm 3 (`iso_amp`) on BOTH common-selected starts AND 3-start averages. (`gate_A_dynamic_iso_sel` applies the symmetric check replacing common-selected starts with isotropic-selected starts alongside 3-start averages.)
  - `gate_A_directional`: `gate_A_neutral` AND `gate_A_dynamic`.
- **Gate B — Bidirectional Restoration (Arm 1):**
  - `gate_B_directional`: Mean & median `ΔRMSD < 0` with `closer > n/2`; mean & median `ΔD_s < 0` with `closer > n/2`; mean `Δ|R_g - R_0| < 0`; median `ΔR_g > 0` (compact) or `< 0` (extended).
  - `gate_B_restoration` (strict): `gate_B_directional` AND `mean(ΔRMSD) <= -0.10 A` AND `mean(ΔD_s) <= -0.03 A`.
- **Gate C — Motion & Native Stability (Arm 1 vs Arm 4):**
  - `gate_C_motion`: Arm 1 vs Arm 4 reduces outward/accepted fraction, retains at least as many inward moves, and improves both mean `ΔRMSD` and mean `ΔD_s`.
  - `gate_C_native`: In the post-seal native stability diagnostic for that target, Arm 1 achieves strictly lower common-selected RMSD drift AND `|ΔR_g|` than Arm 4 at sweep 64 (pooled requires all 3 targets; sweep-32 and 3-start average sensitivities also reported).
  - `gate_C_motion_and_native`: `gate_C_motion` AND `gate_C_native`.
- **Gate D — Recognition (Arm 1):**
  - `gate_D_recognition_common`: Target-wide recognition eligibility, Arm 1 `F_common` accuracy `> 0.50`, `mean_gap > 0`, and strictly greater accuracy than neutral `F_common`, Arm 2 `F_common`, and Arm 3 `F_common`.
  - `gate_D_recognition_own`: Target-wide eligibility, Arm 1 own-law accuracy `> 0.50`, `mean_gap > 0`, and strictly greater than neutral `F_common`, Arm 2 own-law, and Arm 3 own-law.
  - Paired win/loss counts (`gains`, `losses`, `net`) reported for all principal recognition contrasts.
- **Gate E — Living Adaptation (Isolated E-HB and E-NP):**
  - **E-HB (`Arm 1 vs Arm 6 [hb_eq]` AND `Arm 1 vs Arm 7 [hb_fixed]`):**
    - `gate_E_hb_refinement`: Strictly distinct endpoints (`distinct > 0`) AND strictly better paired mean `ΔRMSD` and `ΔD_s` on BOTH selected starts AND 3-start averages against both controls.
    - `gate_E_hb_recognition_common` / `_own`: Target-wide eligibility, distinct endpoints against both controls, and strictly higher accuracy than both controls.
  - **E-NP (`Arm 1 vs Arm 8 [np_eq]` AND `Arm 1 vs Arm 9 [np_fixed]`):** identical isolated criteria against both NP controls.
  - Mechanistic trajectories (distinct endpoints, first-divergence move slot, initial zero/weak/supercritical classes, dwell time, entry `K`, final `K`, proposal-level crossings, and frequency of net living NP change opposing equilibrium NP change) are reported regardless of gate pass/fail.

## 6. Honest Scope & Non-Claims

- Fresh distortions of `1VII`, `1CRN`, and `1PGB` test prospective replication on these three proteins and do NOT establish generalization to unseen protein families or *de novo* folding from unfolded coils.
- `Tools/DirectionalShell.lean` proves exact real-number angular means, burial invariance under the explicit hypothesis `4 * S_fwd = S_iso`, concavity, fixed-geometry Lyapunov descent, and late-recruitment growth bounds (`late_recruitment_bound` proves the constant-alignment envelope for any fixed `0 <= c <= 1`, while the single-step `step6_le_seven_sixths` holds pointwise for arbitrary time-varying `0 <= c_t <= 1`); it does not claim real protein interiors are isotropic or guarantee biological fold recovery.
- `source.json` records SHA-256 digests of all study-local Python, C++, Lean, and protocol files (110 files) alongside clean Git `HEAD`, which pins imported `Foundation/` Lean modules and archived measured PDB inputs.
- All gates are descriptive (12 matched pairs per cell); paired win/loss counts are reported to prevent over-interpreting single-pair flips.
