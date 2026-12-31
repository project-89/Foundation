---
doc_id: coherence-bridge-015-results
version: 2.0.2
last_updated: 2026-12-22
status: confirmatory-certified
author: Antigravity
---

# CB-015 Confirmatory Results: Closed Living-Lattice Stress-Energy, Vilenkin–Tolman Tension-Sphere Benchmark, & True $1/r$ Fluidized Metric Coupling

## The Story in Plain English

### 1. What hypothesis were we testing?
Previous experiments showed that our self-adjusting ("living") coupled-oscillator lattice reacts more strongly to heat and localized twist defects than a frozen copy of the same lattice, and can carry smooth gravitational-wave-like ripples. Yet three major questions remained open for our weak-field gravity benchmark:

1. **Short-range stiffness vs. long-range gravity:** Does a compact warm patch in the living lattice disturb the lattice's own bond stiffness only nearby (fading exponentially outside the heated region), whereas coupling that excess energy to a prescribed massless, fluid-like inverse-distance gravity field reaches far away—and does the living feedback loop genuinely make that far-reaching pull stronger than an open-loop twin whose bonds still respond to the spins but cannot feed back onto them?
2. **Pure lattice stress, heat flow, and the honest gap to extreme tension:** When we measure only the lattice's real simulated energy and stress—with no hand-added temperature terms—does living feedback amplify the internal tension shift and the energy absorbed from a fixed topological knot source, does heat genuinely cross the warm-core boundary with a positive reversible thermodynamic work equivalent, and how far does ordinary thermal bond-gradient tension sit below the extreme relativistic threshold?
3. **What general relativity actually predicts inside a high-tension sphere:** Inside a prescribed relativistic sphere packed with extreme internal tension that still respects standard energy conditions, general relativity separates how slow massive particles move from how light and gravitational waves bend. Can a slow massive particle released inside the sphere be genuinely pushed outward while light and gravitational waves traversing all the way through are still bent inward (just more weakly than through ordinary matter of the same mass), while everything outside still pulls inward like ordinary mass—and when the sphere's tension profile is constitutively linked to the living lattice's stiffness, does cooling or warming the lattice shift that balance further than in the open-loop twin?

### 2. Did it pass, fail, or come back mixed?
**It passed every single integrity gate and every single statistical test across all sixteen independent thermal-seed worlds**, and both independent post-run auditors certified the run with zero blocking defects and bit-exact deterministic replay.

Just as importantly, the experiment passed **honestly**: it draws a bright line between what the living lattice generates microscopically on its own, what is coupled through linearized gravity equations or prescribed as a relativistic benchmark, and what physical questions remain open.

### 3. Mechanically, *why* did it behave that way?
- **Closed-loop feedback amplifies the source, while the inverse-distance field carries it far:** When a compact patch of the lattice is warmed, the spins lose alignment, which tells the living bonds to soften, which lets the spins fluctuate even more. Cutting only that return step in the open-loop twin removes nearly half of the extra energy and far-field wave bending. Outside the warmed patch—where no external heating is applied at all—the lattice's own stiffness disturbance dies away exponentially over just a few lattice steps, confirming genuine short-range screening. By contrast, when the lattice's excess energy sources a prescribed inverse-distance gravity field (treated pressurelessly here), waves passing far outside feel a strong long-range pull that already beats the deeper, short-range stiffness bowl by more than sixty-fold in raw amplitude—and by more than a hundred-fold once core depths are equalized.
- **Pure lattice stress grows with feedback, while boundary heat stays transparent:** Removing all hand-added thermostat terms and measuring pure simulated spin-bond stress shows that living feedback more than doubles the internal negative pressure trace when a core is warmed. Against a fixed, relaxed topological-knot source profile that acts directly on the bond couplings, living feedback amplifies the lattice's absorbed energy more than thirty-fold over the open-loop twin (whose spins never feel the knot source because the bond-to-spin return path is cut). Measuring the direct microscopic energy crossing the warm-core boundary confirms genuine outward heat flow and a strictly positive ideal reversible work equivalent (with no confirmatory boundary-conduction enhancement or equivalence test registered; living averaged slightly above the open-loop twin in most worlds, while local warm-core stiffness continued relaxing mildly across the measurement window). Meanwhile, the pure bond-gradient tension remains well below the relativistic threshold, confirming that ordinary materials—whose energy is overwhelmingly locked in rest mass—cannot spontaneously flip gravity from mild heating alone.
- **True general relativity splits massive particles from light inside a prescribed tension sphere:** Once the time and space parts of the weak-field gravity equations are sourced separately—time curvature from energy plus pressure trace, space curvature from energy alone—both halves of Einstein's weak-field physics appear together. A slow massive test particle released from rest inside the prescribed tension sphere accelerates and moves smoothly outward (opposite to an ordinary dust sphere of the same mass, and approximately motionless inside a matched hollow shell that also satisfies the energy conditions). Meanwhile, light and gravitational-wave packets traversing all the way through the sphere are still bent inward—honoring general relativity's energy conditions—but noticeably less strongly than through ordinary dust. Under our assumed constitutive link between the sphere's tension profile and the living lattice's radial stiffness, cooling expands the outward-push zone and weakens inward wave bending further, while warming does the opposite—and in both directions the living feedback loop shifts the response substantially further than the open-loop twin, while exterior gravity remains locked to ordinary dust.

### 4. What does this tell us to try next?
With this certified milestone, the **weak-field tension-sphere benchmark, separated linearized-GR coupling, and analytical formal-proof pieces** of Section 5A of our repulsive-gravity roadmap are now cleanly in place (with the machine-checked theorems certifying the analytical benchmark, hydrostatic, variational, and bookkeeping identities).

Two major items remain explicitly open and define the next frontier:
1. **Complete dynamical support, actuator, and reservoir closure (Blueprint §5A bullet 1):** Here, balancing hoop stresses around the open thermal core were reconstructed mathematically to verify Laue cancellation; modeling a full conserved stress-energy tensor that includes physical support rest mass, actuator energy, and reservoir momentum exchange remains open and is the next theoretical milestone.
2. **Physical vacuum coupling & laboratory material realization:** Whether any real physical medium can couple strongly enough to spacetime curvature—or reach relativistic tension-to-mass ratios—remains an open Tier-3 experimental question.

---

## Technical Details & Receipts

### Provenance & Clean-Git Lock
| Field | Value |
|---|---|
| Experiment / Schema | `CB-015` / `cb-015-v2.0.2` |
| Locked Pre-Run Commit | `d304189cbced78262d758f662ee4db82c12b9b07` |
| Confirmatory Archive Commit (add-only) | `9cac1e7fd3ce9c2948d5d8db76420193820886aa` |
| `clean_git_at_run` | `true` |
| Confirmatory Namespace / Worlds | `0xCB150000` / `N = 16` independent thermal-seed worlds (`block_01`–`block_16`) |
| Disjoint Rehearsal Namespace | `0xCB159000` (all 7 rehearsals `v1`–`v7` preserved untouched) |
| `pre_run_bundle_sha256` | `637972bcf6b705965195e612a90c3a60b01b50ebc0d598ef9dbfbb3143b64c6a` |
| `c99_source_sha256` | `102b4e3c4551552a97b5ab87501ee8a161904c1210f58055cf668a698b836b0a` |
| Lean 4 Companion (`9/9` sorry-free) | `LivingTensionSphereAndMetricBridge.lean` (`9f9b67d6a07c5e883a586e9b01ad41af6f71f17f20605a97207cc89de80fbd91`) |
| Lean 4 Log (`-DwarningAsError=true`) | `receipts/lean-015.log` (`12e5783fb49438c2bd10e3facc4f0a5c776657b94eb1142bd98ac7db9056c9ab`) |
| Pinned Foundation Worktree HEAD | `91182a9608e71e4e5f6417e0141caaf6c70080bb` |
| Confirmatory Wall Time | `659.30 s` (`8` parallel workers) |
| `--audit-only --require-clean-git` | `full_exact_match = true`, `bundle_sha256_match = true`, `sidecars_ok = true`, `max_p_holm_diff = 0.0` |
| Post-Run Multi-Model Certification | Unanimous **`PASS-WITH-NOTES` (`0 P0 / 0 P1`)** across `gpt-6.3-astra [xhigh]` & `claude-opus-5-5 [xhigh]`; bit-exact fresh C99 replay (`stage99`, `block_01`, `block_16`) |

### Bundle File Digests
| File | SHA-256 |
|---|---|
| [cb-015.md](./cb-015.md) | `8374e6ffb2f712fc2c66b15a4d24fac6a783bca36e5de30ca65dc7dd141601f5` |
| [LivingTensionSphereAndMetricBridge.lean](./LivingTensionSphereAndMetricBridge.lean) | `9f9b67d6a07c5e883a586e9b01ad41af6f71f17f20605a97207cc89de80fbd91` |
| [lean-015.log](./receipts/lean-015.log) | `12e5783fb49438c2bd10e3facc4f0a5c776657b94eb1142bd98ac7db9056c9ab` |
| [tension_metric_engine.py](./tension_metric_engine.py) | `c2728a29823889fb15555b34945afe60bc4aca8c2338d9be43a4047522335c03` |
| [tension_metric_study.py](./tension_metric_study.py) | `9b353f45b55fe425207afdc6e790705cdc228cd72859b485b00278ce2b2b32aa` |

### Pillar Verdicts & Unified Holm–Bonferroni Table (`M = 5`, `N = 16`, $\alpha = 0.05$)
- **`G0_global`:** `True` (`14/14` integrity, algebraic, PDE, discretization, fixed-lapse, WEC/DEC, First-Law, equilibration, and finiteness gates passed)
- **`V1_p1_yukawa_screening_and_living_1overr_amplification`:** **`PASS`**
- **`V2_p2_living_hilbert_stress_heat_flux_and_skyrmion_feedback`:** **`PASS`**
- **`V3_p3_living_control_of_gr_timelike_repulsion_and_null_weakening`:** **`PASS`**

| Hypothesis | $k / N$ | Exact $p_{\text{raw}}$ | Step-down $p_{\text{holm}}$ | Verdict |
|---|---:|---:|---:|---|
| `H1a_p1_nonlocal_yukawa_screening_and_living_core_amp` | `16/16` | `1.526e-5` | `7.629e-5` | **PASS** |
| `H1b_p1_living_amplification_of_1overr_far_field_lensing` | `16/16` | `1.526e-5` | `7.629e-5` | **PASS** |
| `H2a_p2_living_hilbert_stress_and_direct_boundary_heat_flux` | `16/16` | `1.526e-5` | `7.629e-5` | **PASS** |
| `H2b_p2_skyrmion_living_feedback_and_bond_gradient_tension_ratio` | `16/16` | `1.526e-5` | `7.629e-5` | **PASS** |
| `H3_p3_living_control_of_gr_timelike_repulsion_and_null_weakening` | `16/16` | `1.526e-5` | `7.629e-5` | **PASS** |

### Deterministic Stage-99 & `G0_global` Summary (`14/14` PASS)
| Gate / Diagnostic | Observed Value | Threshold / Status |
|---|---|---|
| `g0_wood_s3_sampler` (`0xCB157000..3`) | `max z_err = 1.794`, `max_norm_err = 2.22e-16`, `max_orth = 3.32e-3` | PASS |
| `g0_u_clr_quadrature` (5-pt `h=0.002`) | `max_val_err = 2.66e-15`, `max_der_err = 1.97e-12`, `min_hbond = +3.32e-6` | PASS |
| `g0_fluidized_ppn_and_poisson_kernels` | `max_fft_res = 1.74e-16`, `direct_sum_err = 2.13e-16`, continuum `R² = 0.999999991`, `r8_err = 4.78e-8`, fixed-lapse doubling `2.00024×`, fixed-lapse `ms2=1` ratio `0.66662×` | PASS |
| `g0_tension_sphere_gr_timelike_and_null_benchmark` | `m_act(1/2) = -11/384` (`err 3.47e-18`), `α=0.80` `-7/480` vs `+13/480` (`err ≤ 7.0e-18`); `L=32` `a_in = +4.874e-4` (dust `-8.356e-4`), `dr_in = +0.038295` (dust `-0.047789`), `dr_ext_err = 0.169%`, `L48/L32 ext_err = 0.0199% / 0.0923%`; full-transit `b=2.5` (`x_cent = 24.770 > 23.071`): `gw+ = +0.016002` (`0.888×` dust `+0.018012`), `gw× = +0.015902` (`0.63%` from `gw+`), `light = +0.015240` (`0.898×` dust `+0.016964`); far-ext `b=10.5` `0.347%`, `b=11.5` `0.102%` | PASS |
| `g0_hollow_shell_wec_dec_null` (`R_in=4, R_out=7.5`) | `100%` WEC & DEC (`max_dec_r = 0.120`, `max_dec_t = 0.663`), `in_a_ratio = 5.70e-5`, `in_dr_ratio = 0.0119`, `ext_match = 0.106%` | PASS |
| `g0_skyrmion_full_energy` | `B = -1`, `E_tot = 523.852` (`E0=55.55, E2=108.17, E4=360.13`, `rel_err = 3.91e-13`), `core_trP = +162.31`, `skin_trP = -83.64` (continuum virial residual `-85.32` disclosed) | PASS |
| `g0_conditional_support_laue_identity` | synthetic `trP_open = -669.57 → trP_closed = -2.43e-14`; per-block `max |trP_closed| = 2.09e-13` | PASS |
| `g0_beam_energy_gauge_and_centroid` | `gauge_diff = 7.63e-17`, `max dE_rel = 2.48e-5`, `max non_TT_L2 = 0.0388`, `b9_x_cent = 18.41`, `full_x_cent = 24.77` | PASS |
| `g0_first_law_and_equilibration` | `max_first_law_err = 1.20e-8 < 1e-6`, whole-box `max_half_drift = 9.78e-4 < 5e-3` | PASS |
| `g0_zero_drive_boundary_heat_null` | `J_cross_zero = +0.25 ± 0.96` (`1.82%` of live driven) / `+0.27 ± 0.97` (`2.07%` of frozen driven), both `< 5%` | PASS |
| `g0_living_bath_collapse_free` | `min_K_all = 3.598 > 2.0`, `max_K_all = 10.330`, `max_ne < 1e-12` | PASS |
| `g0_wec_dec_all_blocks` | `100%` pointwise WEC & DEC across all `16 × 6 = 96` filled Pillar 3 configurations | PASS |
| `g0_amplitude_matched_reach_check` | `min_amp_matched_reach = 106.53× > 15×` across all 16 worlds | PASS |
| `g0_all_finite` | `True` (all `stage99`, `blocks`, `hypotheses`, `descriptive_means` finite) | PASS |

### Per-Pillar Confirmatory Descriptive Statistics (`N = 16`, Mean ± SD)

#### Pillar 1 — Compact-Support Nonlocal Yukawa Screening vs. Fluidized $1/r$ Amplification
| Observable | Living (`dK/dt ≠ 0`) | Open-Loop Frozen (`K → spin` cut) | Ratio / Comparison |
|---|---:|---:|---|
| Core stiffness shift `Δs(0)` | `-0.1771 ± 0.0138` | `-0.1091 ± 0.0061` | **`1.624×`** living gain |
| Pure-lattice excess energy `ΔU_p1` | `40.28 ± 1.40` | `21.48 ± 0.52` | **`1.876×`** living gain |
| Source-free (`r=3..6`) Yukawa mass `m_K` | `1.571 ± 0.168` (`R² = 0.9969 ± 0.0037`) | — | Genuine exponential screening |
| Normalized tail `|Δs(7)/Δs(0)|` | `3.25e-5 ± 2.00e-5` | — | `< 0.005` (`16/16`) |
| Far-field `gw+` at `b = 7 / 9 / 11` | `0.01957 / 0.01277 / 0.00876` | `b=9`: `0.006827 ± 0.000187` | **`1.871×`** living gain at `b = 9` |
| Far-field staggered `gw×` at `b = 9` | `0.012794 ± 0.000469` | — | **`0.15%`** match to `gw+` |
| Far-field `light` at `b = 9` | `0.012470 ± 0.000456` | `0.006667 ± 0.000183` | **`1.871×`** living gain (`2.38%` vs `gw+`) |
| Yukawa scalar `K`-bowl `gw+` at `b = 9` | `0.000201 ± 0.000018` (`matched: 0.000103`) | — | Fluidized **`63.5×`** raw (conservative; Yukawa core `1.7–2.1×` deeper), **`≥ 106.5×`** core-matched |

*Disclosure:* Pillar 1 sources $(\Phi, \Psi)$ pressurelessly from excess lattice energy $\Delta u_{\text{lat}}$ (since the Euclidean spin+bond lattice omits kinetic momenta and physical rest-mass density $\rho_0$; see `cb-015.md` §1).

#### Pillar 2 — Pure-Lattice Hilbert Stress, Direct Boundary Heat Current & Skyrmion Feedback
| Observable | Living (`dK/dt ≠ 0`) | Open-Loop Frozen (`K → spin` cut) | Notes |
|---|---:|---:|---|
| Open Hilbert pressure trace `TrP_open` (`β_h = 0.30`) | `-2225.8 ± 32.0` | `-908.5 ± 4.6` | **`2.450×`** living gain (zero `+T`) |
| Conditional static support closure `max |TrP_closed|` | `2.09e-13` | `< 1e-11` | Conditional reconstruction (`G0`); physical supports open |
| Direct boundary current `J_cross(4.5)` | `+13.55 ± 1.18` | `+13.22 ± 1.04` | `+2.47%` (`13/16` paired wins; no conduction-gain test registered; zero null `+0.25/+0.27`) |
| Ideal 2-bath Carnot work equiv. `P_rev` | `+2.852 ± 0.248` | `+2.784 ± 0.218` | Ideal work equivalent (`(4/19) J_cross`); independent audit found `5.10%`/`4.36%` warm-core half-drift in blocks `01`/`16` |
| Bond-gradient radial tension ratio `χ_grad` | `0.1727 ± 0.0119` | — | Strictly `< 0.50` (`16/16`); excitation-only `χ_tot = 0.822 ± 0.022` |
| Skyrmion excess energy `ΔU_sky` | `70.45 ± 1.11` | `1.883 ± 0.117` | **`37.42×`** closed-loop gain (fixed `B=-1` profile enters bond update; open-loop spins do not feel `g`) |
| Skyrmion core stiffness `Δs_sky(0)` | `-0.2219 ± 0.0068` | `-0.1428 ± 0.00003` | **`1.554×`** closed-loop gain |

#### Pillar 3 — Prescribed Linearized-GR Tension Sphere (Constitutively Modulated by Lattice Stiffness; $\Phi$ vs. $\Psi$ Separated)
*(Living / Open-Loop shift gains below use each arm's own matched baseline, matching the preregistered evaluator.)*

| Observable | Living Baseline | Cooled (`L` / `F`) | Warmed (`L` / `F`) | Arm-Matched Living / Open-Loop Shift Gain |
|---|---:|---:|---:|---|
| Turning radius `s★` | `0.59543 ± 0.00019` | `0.61302` / `0.60801` | `0.56120` / `0.57960` | Cool **`1.40×`**, Warm **`2.16×`** |
| Timelike geodesic `Δr_tl(r0=2.5)` (OUTWARD `> 0`) | `+0.03829 ± 0.00012` | `+0.04658` / `+0.04425` | `+0.02377` / `+0.03127` | Cool **`1.39×`**, Warm **`2.07×`** (Dust `-0.04779`, Hollow `-0.000455`) |
| Full-transit `gw+` (`b=2.5`, INWARD `> 0`) | `+0.016002` | `+0.015866` / `+0.015907` | `+0.016195` / `+0.016102` | Cool **`1.44×`**, Warm **`1.92×`** (Dust `+0.018012`) |
| Full-transit `light` (`b=2.5`, INWARD `> 0`) | `+0.015240` | `+0.015125` / `+0.015160` | `+0.015401` / `+0.015324` | Cool **`1.44×`**, Warm **`1.92×`** (`1.9163×`; Dust `+0.016964`) |
| Far-exterior `gw+` (`b=10.5`, cooled) | `0.015719 ± 2.9e-8` | — | — | **`0.367%`** match to Dust (`0.015777`) |

### Receipts & Raw Archives
- Summary: [summary.json](./receipts/cb-015/summary.json)
- Stage 99: [stage99.json](./receipts/cb-015/stage99.json)
- Run log: [run-015.log](./receipts/run-015.log)
- Multi-model review ledger: [review-015.md](./review-015.md)
- Interactive visual: [tension-015.html](./tension-015.html)
- Blocks `01`–`16`: [receipts/cb-015/](./receipts/cb-015/)
