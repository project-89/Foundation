# Rung 31 Phase 5 — Split First-Shell Hydration & Living-Cap Hydrophobic Study

## Conceptual Story

### 1. What hypothesis were we testing?

In our previous folding test, directional water exposure on side chains helped identify near-native shapes, but two structural flaws stayed in the way. First, even real folded proteins tended to swell slightly outward, and over-stretched chains kept stretching further apart instead of pulling inward toward their native size. We suspected that measuring water exclusion for the protein backbone over too wide a neighborhood made the backbone feel unfairly buried even in normal folded structures, pushing the whole chain to open up for air. Second, our hydrophobic crowding cap was computed from idealized equilibrium contact strengths rather than the live, still-adjusting contact strengths of the moving lattice, which allowed a newly strengthening contact to push backward against its own equilibrium direction.

In this study we tested both fixes together on a brand-new, strictly blinded set of balanced over-compact and over-extended distortions generated from three benchmark small proteins, with zero neural networks, zero evolutionary alignments, and zero native-structure shortcuts. We narrowed the backbone water-occlusion neighborhood to a first-shell distance while keeping forward-facing water exposure on the side chains, and we rebuilt the hydrophobic crowding cap directly from the living contact strengths at every step.

### 2. Did it pass, fail, or come back mixed?

**Mixed — with clear wins in blind static recognition, reduced native swelling, and lower living-cap opposition, but a clear failure on universal inward collapse of over-stretched chains and on dynamic recognition and adaptation gates.**

Every fresh target passed all panel-balance requirements, so every cell counted toward confirmatory scoring. Several targeted pieces worked well: forward-facing side-chain water exposure again decisively beat isotropic and reversed controls across almost every cell; the new split water shell achieved our highest pooled static recognition rate across the full panel (though cell-level ties and a small deficit in one extended cell kept the strict per-cell win rule from passing broadly); systematic outward swelling on the real native folds was largely eliminated—most folds contracted slightly while the smallest stayed nearly flat—although amplitude-matched controls also reduced native swelling substantially and the strict combined native stability bar did not pass; and the living-state hydrophobic cap reduced mixed-direction opposition against equilibrium and yielded a small pooled refinement gain, with heterogeneous individual outcomes among the few diverging cases and passes in part of the compact stratum.

However, the main dynamic goal did not pass. Every over-compact cell improved on average and across a clear majority of cases on overall distance error and on internal shape error separately, and over-extended cells improved their internal shape too—yet over-extended chains still drifted slightly *outward* in overall radius instead of pulling inward. Dynamic movement also lost a few recognition pairs—including one with a substantial initial margin—compared with the initial static score (even though the average gap between far and near structures widened). Across the living-adaptation controls, divergence rates differed sharply by mechanism—only a small handful of cases diverged for the cap contrast, a moderate share diverged for hydrophobic adaptation, and every case diverged when backbone hydrogen-bond couplings were frozen—yet none cleared the universal adaptation gates across cells.

### 3. Mechanically, why did it behave that way?

The factorial controls point away from our initial diagnosis: **narrowing the backbone water shell alone did not stop over-extended proteins from expanding.** Even in the amplitude-reduced control—where every polar desolvation penalty was heavily scaled down—over-stretched chains still expanded outward on a majority of accepted moves.

The per-move energy breakdown and hinge derivative magnitudes motivate a concrete force-balance hypothesis. Across accepted moves on over-extended chains, the inward hydrophobic terms (burial and living hydrophobic contacts) are far smaller in typical magnitude than backbone hydrogen bonds, steric clash, and the remaining backbone polar term. On average, accepted expanding moves earned substantial relief from steric clash and unbonded backbone polar exposure while giving up only a tiny amount of hydrophobic packing—though individual expanding moves still varied (some even raised clash or polar cost while gaining elsewhere), and accepted moves alone do not directly measure counterfactual opening versus closing from identical starting shapes. Even in the lowest-clash starting geometries, extended chains still tended to drift slightly outward. Meanwhile, the living hydrogen-bond and hydrophobic lattices behaved consistently with our formal guarantees—fixed-geometry energy nonincrease (with a positive quadratic descent margin on hydrogen-bond updates) and zero same-direction reversals across both cap variants, with the living cap cutting mixed-direction oppositions—while very few contacts starting from zero initial alignment ever grew strong enough to become active by the end of the short trajectory, which is a plausible contributor to sluggish collapse that warrants direct testing.

### 4. What does this tell us to try next?

Because the specific radial cutoff and amplitude controls tested here did not reverse extended-chain expansion, the diagnostics motivate three concrete physics-first hypotheses to test directly next:

1. **Test hydrophobic-vs-steric/polar force balance directly:** Measure counterfactual radial forces from matched starting geometries and test whether physically stronger hydrophobic core cohesion or solvent-cavity attraction can pull over-extended chains inward without over-crushing compact or native folds.
2. **Test directional heavy-atom clearance for backbone hydration:** Replace the steep isotropic backbone neighbor count with a true outward-facing hydration cone so unbonded backbone groups pay a desolvation penalty only when solvent access is genuinely blocked.
3. **Test faster live recruitment for newly approaching contacts:** Test whether a physically grounded nucleation seed or longer coupled lattice relaxation between backbone steps allows initially unaligned contacts to wake up and contribute meaningfully during folding collapse.

---

## Technical Details & Receipts

### Provenance, Determinism & Formal Verification

- **Branch:** `exp/rung31-multiscale-protein-folding` (local worktree commit, no remote push)
- **Locked source commit (`HEAD`):** `ea0a5570e7cb143512c0f0df36a935270ae00c42` (updated 1-line midpoint lookup fix in `Tools/check_hydration.py` on top of Astra R2-approved commit `729211257a1c64c20f080aa355bddfba09897066`; `diff -qr` confirmed every scientific payload byte-identical between both commits)
- **Locked pre-run bundle SHA-256 (`source.json`):** `b15417e3aac401511798c4d2ada0ac6b42d8fe6139c7ef297f8f7adeb7f9f4f1`
- **Fresh disjoint seeds:** `SEED_BASE = 89710000`, `SHUFFLE_SEED = 89719999`
- **Disjoint calibration pool (`docs/audits/water-response/inputs.json.gz`):** SHA-256 `ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf` → `ALPHA_BB = 0.2541140426273098`, `ALPHA_ALL = 0.30454999433209495`
- **Dual deterministic replay:** Sequential clean runs `run1` and `run2` matched byte-for-byte (`diff -qr` exit `0` across all 40 output files: 20 payloads and 20 `.sha256` sidecars).
- **Independent verification (`verification.json`):** `ok = True`, `n_cases = 144`, `n_arms = 12`, `n_shared_gates = 19`, `max_svd_end = 0.00e+00`, `max_svd_mid = 0.00e+00`, `max_native_svd = 0.00e+00`, `max_sq_end = 0.00e+00`, `max_cap_lag_viol = 0.00e+00`, `cap_live_same_dir_opp = 0`, `max_acc_err = 0.00e+00`.
- **SciPy 64-sweep replay max discrepancies (`results.json`):** `ascent = 0.00e+00`, `np_lyap_viol = 0.00e+00`, `np_lag_neg_viol = 0.00e+00`, `np_lag_upper_viol = 0.00e+00`, `np_rewrite = 3.11e-14`, `step_np_lag = 8.24e-13`, `step_hb_lag = 2.65e-11`, `end_scores = 7.11e-14`, `rebuild_b_fs40 = 0.00e+00`.
- **Lean 4 formal verification (`Tools/HydrationShell.lean` → `axioms.txt`):** `41/41` public theorems verified under `-DwarningAsError=true` on standard axioms `[propext, Classical.choice, Quot.sound]` only (zero `sorryAx`; `axioms.txt` SHA-256 `d954da00b31304150275509347917ac7c9292453f06c8e7183032787a9634e60`).

### Target-Wide Panel Balance & Recognition Eligibility

| Target | Compact OK | Extended OK | Pooled OK | Second Pass | Confirmatory Eligible |
|---|---|---|---|---|---|
| `1VII` | `True` | `True` | `True` | `False` | **`True`** |
| `1CRN` | `True` | `True` | `True` | `False` | **`True`** |
| `1PGB` | `True` | `True` | `True` | `False` | **`True`** |

### Preregistered Shared Gates A–E (6 Target × Stratum Cells)

| Gate | Pass Count | Passed Cells |
|---|---|---|
| `gate_A_dynamic` | **1/6** | `1crn_extended` |
| `gate_A_geometry` | **0/6** | — |
| `gate_A_neutral_full` | **1/6** | `1pgb_extended` |
| `gate_A_neutral_sc` | **5/6** | `1crn_extended`, `1pgb_compact`, `1pgb_extended`, `1vii_compact`, `1vii_extended` |
| `gate_B_directional` | **3/6** | `1crn_compact`, `1pgb_compact`, `1vii_compact` |
| `gate_B_restoration` | **0/6** | — |
| `gate_C_native` | **0/6** | — |
| `gate_C_native_mid` | **0/6** | — |
| `gate_D_recognition_common` | **0/6** | — |
| `gate_D_recognition_own` | **0/6** | — |
| `gate_E_cap_recognition_common` | **0/6** | — |
| `gate_E_cap_recognition_own` | **0/6** | — |
| `gate_E_cap_refinement` | **2/6** | `1crn_compact`, `1vii_compact` |
| `gate_E_hb_recognition_common` | **0/6** | — |
| `gate_E_hb_recognition_own` | **0/6** | — |
| `gate_E_hb_refinement` | **1/6** | `1vii_compact` |
| `gate_E_np_recognition_common` | **0/6** | — |
| `gate_E_np_recognition_own` | **0/6** | — |
| `gate_E_np_refinement` | **1/6** | `1vii_compact` |

### Pooled Neutral Prepack Recognition (`n = 72` Matched Pairs)

| Neutral Metric | Accuracy | Wins / n | Mean Gap (Far − Near) |
|---|---:|---:|---:|
| `score_common` | 0.8056 | 58/72 | +7.8040 |
| `score_split_iso_amp_common` | 0.7917 | 57/72 | +7.4609 |
| `score_iso_amp_fs40_common` | 0.7917 | 57/72 | +6.6026 |
| `score_fs35_common` | 0.7917 | 57/72 | +7.7245 |
| `score_split_iso_common` | 0.7778 | 56/72 | +8.0713 |
| `score_fwd_common` | 0.7639 | 55/72 | +7.6855 |
| `score_fs40_iso_sc_common` | 0.7639 | 55/72 | +6.6640 |
| `score_rev_sc_common` | 0.7500 | 54/72 | +6.3571 |
| `score_iso_common` | 0.7222 | 52/72 | +6.9313 |
| `polar_fwd_sc` | 0.6667 | 48/72 | +0.7944 |
| `polar_iso_sc` | 0.4028 | 29/72 | -0.3456 |
| `polar_rev_sc_only` | 0.3889 | 28/72 | -0.6526 |
| `polar_split_fs40` | 0.6111 | 44/72 | +1.3455 |
| `polar_split_iso` | 0.6111 | 44/72 | +1.6128 |
| `polar_fwd` | 0.5972 | 43/72 | +1.2269 |
| `polar_iso` | 0.4861 | 35/72 | +0.4727 |
| `polar_fs40_bb` | 0.5278 | 38/72 | +0.5511 |
| `polar_iso_bb` | 0.6111 | 44/72 | +0.8184 |
| `polar_fwd_bb` | 0.5833 | 42/72 | +0.4325 |
| `polar_fs35_bb` | 0.5833 | 42/72 | +0.4716 |

### Locked 12-Arm Pooled Summary (`n = 72` Near Cases & 72 Matched Pairs, Sweep 64)

| # | Arm | Shell (BB/SC) | Scales | HB / NP / Cap | Mean ΔRMSD (Å) | avg3 ΔRMSD (Å) | Mean ΔD_s (Å) | Mean ΔR_g (Å) | Δ((R_g−R_0)²) | Δ((R_g/R_0)D_s²) | Rec Common | Mean Gap | Rec Own | Mid Common |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `split_fs40_hb_live_np_live_cap_live` | fs40 / fwd | (1, 1) | Live/Live/Live | -0.0253 | -0.0241 | -0.0293 | +0.0304 | -0.0003 | -0.1219 | 0.7639 | +8.527 | 0.7639 | 0.7639 |
| 2 | `split_iso_hb_live_np_live_cap_live` | iso / fwd | (1, 1) | Live/Live/Live | -0.0256 | -0.0252 | -0.0296 | +0.0330 | -0.0023 | -0.1221 | 0.7639 | +8.136 | 0.7500 | 0.7500 |
| 3 | `uniform_iso_hb_live_np_live_cap_live` | iso / iso | (1, 1) | Live/Live/Live | -0.0267 | -0.0241 | -0.0309 | +0.0336 | -0.0016 | -0.1252 | 0.7639 | +8.379 | 0.7222 | 0.7500 |
| 4 | `uniform_fwd_hb_live_np_live_cap_live` | fwd / fwd | (1, 1) | Live/Live/Live | -0.0207 | -0.0214 | -0.0238 | +0.0241 | -0.0009 | -0.1008 | 0.7500 | +8.277 | 0.7083 | 0.7500 |
| 5 | `split_iso_amp_hb_live_np_live_cap_live` | iso / fwd | (ALPHA_BB, 1) | Live/Live/Live | -0.0228 | -0.0247 | -0.0261 | +0.0273 | -0.0016 | -0.1076 | 0.7639 | +8.154 | 0.7778 | 0.7500 |
| 6 | `iso_amp_fs40_hb_live_np_live_cap_live` | iso / iso | (ALPHA_ALL, ALPHA_ALL) | Live/Live/Live | -0.0261 | -0.0264 | -0.0286 | +0.0223 | -0.0027 | -0.1243 | 0.7639 | +8.281 | 0.7917 | 0.7639 |
| 7 | `fs40_bb_iso_sc_hb_live_np_live_cap_live` | fs40 / iso | (1, 1) | Live/Live/Live | -0.0270 | -0.0239 | -0.0318 | +0.0358 | -0.0001 | -0.1296 | 0.7500 | +8.553 | 0.7639 | 0.7639 |
| 8 | `split_fs40_hb_live_np_live_cap_eq` | fs40 / fwd | (1, 1) | Live/Live/Eq | -0.0245 | -0.0232 | -0.0284 | +0.0306 | -0.0005 | -0.1178 | 0.7639 | +8.559 | 0.7639 | 0.7639 |
| 9 | `split_fs40_hb_live_np_eq_cap_eq` | fs40 / fwd | (1, 1) | Live/Eq/Eq | -0.0246 | -0.0230 | -0.0287 | +0.0325 | -0.0012 | -0.1187 | 0.7639 | +8.531 | 0.7639 | 0.7639 |
| 10 | `split_fs40_hb_live_np_fixed_cap_live` | fs40 / fwd | (1, 1) | Live/Fixed warm/Live-state | -0.0272 | -0.0255 | -0.0305 | +0.0245 | +0.0010 | -0.1325 | 0.7639 | +8.545 | 0.7639 | 0.7778 |
| 11 | `split_fs40_hb_eq_np_live_cap_live` | fs40 / fwd | (1, 1) | Eq/Live/Live | -0.0262 | -0.0240 | -0.0301 | +0.0293 | -0.0002 | -0.1300 | 0.7639 | +8.484 | 0.7639 | 0.7778 |
| 12 | `split_fs40_hb_fixed_np_live_cap_live` | fs40 / fwd | (1, 1) | Fixed warm/Live/Live | -0.0276 | -0.0247 | -0.0318 | +0.0302 | +0.0007 | -0.1348 | 0.7778 | +8.329 | 0.7778 | 0.7639 |

### Compact (`n = 36`) vs Extended (`n = 36`) Breakdown Across All 12 Arms

| # | Arm | Compact ΔRMSD | Compact ΔD_s | Compact med ΔR_g | Compact Rec C | Extended ΔRMSD | Extended ΔD_s | Extended med ΔR_g | Extended Rec C |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `split_fs40_hb_live_np_live_cap_live` | -0.0238 | -0.0259 | +0.0331 | 0.8333 | -0.0267 | -0.0327 | +0.0300 | 0.6944 |
| 2 | `split_iso_hb_live_np_live_cap_live` | -0.0274 | -0.0302 | +0.0339 | 0.8333 | -0.0237 | -0.0290 | +0.0237 | 0.6944 |
| 3 | `uniform_iso_hb_live_np_live_cap_live` | -0.0292 | -0.0318 | +0.0339 | 0.8333 | -0.0242 | -0.0300 | +0.0213 | 0.6944 |
| 4 | `uniform_fwd_hb_live_np_live_cap_live` | -0.0168 | -0.0188 | +0.0189 | 0.8056 | -0.0246 | -0.0287 | +0.0203 | 0.6944 |
| 5 | `split_iso_amp_hb_live_np_live_cap_live` | -0.0239 | -0.0258 | +0.0296 | 0.8333 | -0.0217 | -0.0263 | +0.0204 | 0.6944 |
| 6 | `iso_amp_fs40_hb_live_np_live_cap_live` | -0.0283 | -0.0303 | +0.0246 | 0.8333 | -0.0238 | -0.0269 | +0.0149 | 0.6944 |
| 7 | `fs40_bb_iso_sc_hb_live_np_live_cap_live` | -0.0249 | -0.0273 | +0.0390 | 0.8056 | -0.0291 | -0.0362 | +0.0330 | 0.6944 |
| 8 | `split_fs40_hb_live_np_live_cap_eq` | -0.0222 | -0.0242 | +0.0352 | 0.8333 | -0.0267 | -0.0327 | +0.0300 | 0.6944 |
| 9 | `split_fs40_hb_live_np_eq_cap_eq` | -0.0224 | -0.0247 | +0.0352 | 0.8333 | -0.0268 | -0.0328 | +0.0296 | 0.6944 |
| 10 | `split_fs40_hb_live_np_fixed_cap_live` | -0.0242 | -0.0256 | +0.0274 | 0.8333 | -0.0301 | -0.0354 | +0.0267 | 0.6944 |
| 11 | `split_fs40_hb_eq_np_live_cap_live` | -0.0231 | -0.0252 | +0.0309 | 0.8333 | -0.0294 | -0.0351 | +0.0240 | 0.6944 |
| 12 | `split_fs40_hb_fixed_np_live_cap_live` | -0.0221 | -0.0241 | +0.0261 | 0.8333 | -0.0332 | -0.0395 | +0.0289 | 0.7222 |

### Per-Cell Primary Arm 1 (`split_fs40_hb_live_np_live_cap_live`) Summary

| Cell | ΔRMSD Mean (Med, Closer) | ΔD_s Mean (Closer) | ΔR_g Med | Δ\|R_g−R_0\| Mean | Neutral Acc | End Common Acc | Gate B Dir | Passed Gates |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `1crn_compact` | -0.0105 (-0.0088, 8/12) | -0.0120 (7/12) | +0.0474 | -0.0312 | 0.833 | 0.750 | `True` | `gate_B_directional`, `gate_E_cap_refinement` |
| `1crn_extended` | -0.0336 (-0.0256, 8/12) | -0.0402 (9/12) | +0.0391 | +0.0293 | 0.750 | 0.667 | `False` | `gate_A_dynamic`, `gate_A_neutral_sc` |
| `1pgb_compact` | -0.0367 (-0.0293, 8/12) | -0.0380 (8/12) | +0.0274 | -0.0232 | 1.000 | 1.000 | `True` | `gate_A_neutral_sc`, `gate_B_directional` |
| `1pgb_extended` | -0.0303 (-0.0287, 8/12) | -0.0359 (8/12) | +0.0242 | +0.0269 | 0.750 | 0.667 | `False` | `gate_A_neutral_full`, `gate_A_neutral_sc` |
| `1vii_compact` | -0.0244 (-0.0365, 9/12) | -0.0276 (9/12) | +0.0370 | -0.0467 | 0.667 | 0.750 | `True` | `gate_A_neutral_sc`, `gate_B_directional`, `gate_E_cap_refinement`, `gate_E_hb_refinement`, `gate_E_np_refinement` |
| `1vii_extended` | -0.0163 (-0.0114, 10/12) | -0.0219 (10/12) | +0.0303 | +0.0249 | 0.833 | 0.750 | `False` | `gate_A_neutral_sc` |

### Paired Factorial Contrasts (Arm 1 − Control; Negative = Arm 1 Better)

| Contrast | Pooled Div (any/72) | Pooled Common ΔRMSD / ΔD_s | Pooled avg3 ΔRMSD / ΔD_s | Compact Common ΔRMSD | Extended Common ΔRMSD | Pooled Beats Both |
|---|---:|---:|---:|---:|---:|---|
| `1_vs_2_split_iso` | 70/72 | +0.0003 / +0.0003 | +0.0012 / +0.0016 | +0.0036 | -0.0030 | `False` |
| `1_vs_3_uniform_iso` | 72/72 | +0.0014 / +0.0016 | +0.0001 / +0.0004 | +0.0054 | -0.0025 | `False` |
| `1_vs_4_uniform_fwd` | 72/72 | -0.0046 / -0.0055 | -0.0027 / -0.0033 | -0.0070 | -0.0021 | `True` |
| `1_vs_5_split_iso_amp` | 71/72 | -0.0025 / -0.0032 | +0.0006 / -0.0001 | +0.0000 | -0.0051 | `False` |
| `1_vs_6_iso_amp_fs40` | 72/72 | +0.0008 / -0.0007 | +0.0023 / +0.0010 | +0.0045 | -0.0029 | `False` |
| `1_vs_7_fs40_bb_iso_sc` | 71/72 | +0.0017 / +0.0025 | -0.0002 / +0.0001 | +0.0011 | +0.0024 | `False` |
| `1_vs_8_cap_eq` | 7/72 | -0.0008 / -0.0008 | -0.0008 / -0.0008 | -0.0017 | +0.0000 | `True` |
| `1_vs_9_np_eq` | 23/72 | -0.0007 / -0.0005 | -0.0010 / -0.0007 | -0.0014 | +0.0001 | `True` |
| `1_vs_10_np_fixed` | 54/72 | +0.0019 / +0.0012 | +0.0015 / +0.0008 | +0.0004 | +0.0034 | `False` |
| `1_vs_11_hb_eq` | 54/72 | +0.0009 / +0.0009 | -0.0000 / +0.0000 | -0.0008 | +0.0027 | `False` |
| `1_vs_12_hb_fixed` | 72/72 | +0.0024 / +0.0026 | +0.0007 / +0.0008 | -0.0018 | +0.0065 | `False` |
| `2_vs_3_sc_dir_long_bb` | 67/72 | +0.0011 / +0.0013 | -0.0011 / -0.0012 | +0.0018 | +0.0005 | `False` |
| `2_vs_4_bb_fwd_ablation` | 69/72 | -0.0049 / -0.0058 | -0.0038 / -0.0049 | -0.0106 | +0.0009 | `True` |
| `7_vs_3_bb_radial_iso_sc` | 72/72 | -0.0003 / -0.0008 | +0.0003 / +0.0003 | +0.0043 | -0.0049 | `False` |

- **BB-radial × SC-directional factorial interaction `(1 − 2) − (7 − 3)` (pooled):** `common_d_rmsd = +0.0006`, `common_d_shape = +0.0012`, `avg3_d_rmsd = +0.0009`, `avg3_d_shape = +0.0013`.

### Measured Native Stability Diagnostic (`native.json`, Post-Seal)

| Target | Native Energy (`burial` / `shielded` / `hb_eq` / `pol_fs40` / `pol_iso`) | Arm 1 RMSD (avg3) | Arm 1 ΔR_g (avg3 \|ΔR_g\|) | Arm 2 `split_iso` RMSD / ΔR_g | Arm 4 `uniform_fwd` RMSD / ΔR_g | Gate C End / Mid |
|---|---|---:|---:|---:|---:|---|
| `1VII` (`R_0=8.818`) | -10.78 / -2.20 / -30.24 / +9.26 / +33.23 | 0.1407 (0.1418) | +0.0026 (0.0032) | 0.1407 / +0.0075 | 0.1127 / +0.0153 | `False` / `False` |
| `1CRN` (`R_0=9.676`) | -21.49 / -2.14 / -53.50 / +14.68 / +36.78 | 0.1346 (0.1346) | -0.0299 (0.0299) | 0.1708 / -0.0224 | 0.1568 / +0.0241 | `False` / `False` |
| `1PGB` (`R_0=10.270`) | -19.77 / -3.51 / -83.54 / +11.17 / +44.41 | 0.1367 (0.1376) | -0.0172 (0.0191) | 0.1117 / +0.0125 | 0.1657 / +0.0254 | `False` / `False` |

### Mechanistic Diagnostics: Move Budget, Opposition Partition, `clash0` Bins & Living Lattices

#### 1. Near-vs-Far Score Relaxation (Neutral → Arm 1 Endpoint)

| Stratum | Pairs | Mean ΔE Near | Mean ΔE Far | Neutral Gap → End Gap | Flips Lost / Won |
|---|---:|---:|---:|---:|---:|
| `compact` | 36 | -12.803 | -12.432 | +9.582 → +9.954 | 1 / 1 |
| `extended` | 36 | -12.474 | -11.399 | +6.026 → +7.100 | 3 / 0 |
| `all` | 72 | -12.638 | -11.915 | +7.804 → +8.527 | 4 / 1 |

#### 2. Extended-Stratum Expanding vs Contracting Accepted Moves (Arm 1, `n = 288` Moves)

| Move Direction | Count | Mean ΔR_g | Mean ΔRMSD | Mean ΔD_s | ΔClash | ΔPolar BB | ΔPolar SC | ΔBurial | ΔNP Live | ΔHB Total | ΔInternal |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `expanding` | 185 | +0.0084 | -0.0031 | -0.0050 | -0.365 | -0.211 | -0.009 | +0.025 | +0.016 | -0.293 | -0.102 |
| `contracting` | 103 | -0.0057 | -0.0038 | -0.0024 | -0.296 | -0.099 | +0.001 | -0.019 | -0.004 | -0.403 | -0.107 |

- **Mean `|directional derivative|` magnitudes on extended Arm 1 moves (`n = 288`):** `|d_hb| = 16.344`, `|d_clash| = 13.427`, `|d_polar_bb| = 8.713`, `|d_internal| = 6.698`, `|d_polar_sc| = 4.039`, `|d_burial| = 0.952`, `|d_np| = 0.881` (hydrophobic total `|d_burial| + |d_np| = 1.833` vs `|d_clash| + |d_polar_bb| = 22.139`).

#### 3. 4-Way NP Alignment-Direction Opposition Partition (Pooled 576 Near-Band Slots)

| Arm | Accepted | Total Opposes Eq | `all_nonneg` (opp/n) | `all_nonpos` (opp/n) | `mixed` (opp/n) | `unchanged` (opp/n) |
|---|---:|---:|---:|---:|---:|---:|
| `split_fs40_hb_live_np_live_cap_live` | 576 | 77 (13.4%) | 0/1 | 0/4 | 77/569 | 0/2 |
| `split_iso_hb_live_np_live_cap_live` | 576 | 69 (12.0%) | 0/1 | 0/7 | 69/565 | 0/3 |
| `uniform_iso_hb_live_np_live_cap_live` | 576 | 65 (11.3%) | 0/0 | 0/8 | 65/567 | 0/1 |
| `uniform_fwd_hb_live_np_live_cap_live` | 575 | 71 (12.3%) | 0/0 | 0/4 | 71/571 | 0/0 |
| `split_iso_amp_hb_live_np_live_cap_live` | 575 | 63 (11.0%) | 0/1 | 0/6 | 63/564 | 0/4 |
| `iso_amp_fs40_hb_live_np_live_cap_live` | 576 | 78 (13.5%) | 0/1 | 0/7 | 78/566 | 0/2 |
| `fs40_bb_iso_sc_hb_live_np_live_cap_live` | 575 | 70 (12.2%) | 0/0 | 0/9 | 70/563 | 0/3 |
| `split_fs40_hb_live_np_live_cap_eq` | 576 | 90 (15.6%) | 0/1 | 0/4 | 90/568 | 0/3 |
| `split_fs40_hb_live_np_eq_cap_eq` | 576 | 0 (0.0%) | 0/1 | 0/5 | 0/568 | 0/2 |
| `split_fs40_hb_live_np_fixed_cap_live` | 576 | 139 (24.1%) | 0/2 | 0/6 | 139/567 | 0/1 |
| `split_fs40_hb_eq_np_live_cap_live` | 575 | 72 (12.5%) | 0/1 | 0/7 | 72/565 | 0/2 |
| `split_fs40_hb_fixed_np_live_cap_live` | 575 | 75 (13.0%) | 0/0 | 0/5 | 75/567 | 0/3 |

#### 4. Prespecified Descriptive Neutral `clash0` Bins (Arm 1 Near Cases)

| Stratum | `clash0` Bin | n | Mean `clash0` | Mean `clash_end` | Mean ΔR_g | Med ΔR_g | Contracting | Mean ΔRMSD | Mean ΔD_s |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `compact` (`r(c0,ΔR_g)=-0.094`) | `lt_4` | 13 | 2.39 | 2.36 | +0.0248 | +0.0261 | 4/13 | +0.0018 | +0.0005 |
| `compact` (`r(c0,ΔR_g)=-0.094`) | `4_to_8` | 11 | 5.75 | 3.42 | +0.0547 | +0.0598 | 0/11 | -0.0335 | -0.0368 |
| `compact` (`r(c0,ΔR_g)=-0.094`) | `ge_8` | 12 | 11.35 | 6.28 | +0.0241 | +0.0274 | 1/12 | -0.0427 | -0.0443 |
| `extended` (`r(c0,ΔR_g)=+0.149`) | `lt_4` | 19 | 2.25 | 1.97 | +0.0201 | +0.0140 | 4/19 | -0.0108 | -0.0157 |
| `extended` (`r(c0,ΔR_g)=+0.149`) | `4_to_8` | 7 | 6.56 | 3.63 | +0.0435 | +0.0331 | 0/7 | -0.0525 | -0.0618 |
| `extended` (`r(c0,ΔR_g)=+0.149`) | `ge_8` | 10 | 11.90 | 5.12 | +0.0287 | +0.0212 | 1/10 | -0.0390 | -0.0446 |

#### 5. Living HB & NP Lattice Population Diagnostics (Arm 1 Pooled, 72 Near Cases)

- **Living HB (`n_edges = 132264`, `n_touched = 1766`):** `sup0 = 930` → `sup_mid = 956` → `sup_end = 971`; `persistent = 919` (`k_end = 1.851` vs `k* = 1.852`), `lost = 11`, `recruited_weak = 50` (`k_end = 0.877` vs `k* = 1.265`), `recruited_zero` (zero initial alignment `c_0 = 0`, warm start `k_0 = 0.06584`) = `2` (`k_end = 0.000112` vs `k* = 1.903`, consistent with the previously proved `(7/6)^m (2/3)^m0` growth ceiling); `marginal_bb_credit_fs40 = 1013.56` vs `iso = 1807.60`.
- **Living NP (`n_states = 94824`, `n_touched = 18501`):** `sup0 = 4440` → `sup_mid = 4448` → `sup_end = 4419`; `persistent = 4183`, `lost = 257`, `recruited_weak = 236`, `recruited_zero = 0`; mean endpoint `np_cap_live = 0.9805`, `np_pair_lag = 0.01996`, `np_lag = 0.01680`.

### Artifact SHA-256 Manifest

| File | SHA-256 |
|---|---|
| `protocol.md` | `53916eaf8b75dc0cf11852947c6c65f2d60bc9ae1d1902503d5015f2523dd0ff` |
| `PRIOR_ART.md` | `05160701c04d951fa34e870375137bdb45c5c80e9a132daa6bb5b47a0ea79b59` |
| `axioms.txt` | `d954da00b31304150275509347917ac7c9292453f06c8e7183032787a9634e60` |
| `source.json` | `60520622852e937f94c17bf33e6e99d99cc352cf77adf48d2cb9bf887b5465c7` |
| `inputs.json.gz` | `6414b94d124a0ced35d89e5d8462085616ce7e636346044e8aa35e522bb3bf08` |
| `labels.json.gz` | `4ef3dac545f43028c4786f63e62a6db78e5d56e0fbc630488d013d77f8895c61` |
| `choices.json.gz` | `f7fb22bf8cc6db9b2ebe5748935435628b2920d3c8b86b4dc4060c3ee11d209e` |
| `native.json` | `334502ae27d742fa9a46df24b7fd0ef70226eacbf73d3f113b3504564266cfc5` |
| `graded.json.gz` | `1c1ce2a155d5689a5754596e4b3e71887baef4bdc5ad5fd9924d60b4f486e162` |
| `results.json` | `4b17631d2ce42649e32f3ab6c5585064eaa7b3034e8b248087ccad82d760ee5d` |
| `verification.json` | `385a4a5c6b988d7d86fb7993ecfa7c03f6293fbe26faf5a8b7f56f1412fbd2c8` |
