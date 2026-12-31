---
doc_id: coherence-bridge-014b-result
version: 1.0.1
last_updated: 2026-12-22
status: confirmatory-certified
author: Antigravity
---

# CB-014B Results: Intrinsic Microscopic Spin-2 & $1/r$ Emergence via Dynamical Shear Fluidization on a Living Lebedev-26 Lattice

## Plain-English Conceptual Summary

1. **What was the hypothesis we were testing?**
   In our previous studies (`CB-014` and `CB-015`), the living, self-adjusting lattice reliably bent gravity-like waves and amplified long-range gravitational response whenever we fed those waves through pre-built textbook gravity operators. The deeper question left open was whether we could throw away those textbook shortcuts completely — no hand-imposed gravitational wave operator, no artificial polarization filter, and no external long-range `1/r` solver — and ask whether a living 3D crystal made solely of microscopic springs connecting each site to its 26 neighbors can generate smooth, direction-independent gravity-like ripples and long-range inverse-distance gravity **on its own** once its rigid solid shear relaxes like a fluid, while still letting the living self-adjusting lattice bend and amplify those ripples more strongly than a cut-feedback twin.

2. **Did it pass, fail, or come back mixed?**
   **It passed cleanly across all three pillars, and both independent post-run certifiers reproduced the results bit-for-bit.** Every deterministic mathematical, spectral, viscoelastic, and numerical integrity gate passed, and across all sixteen independent simulated thermal worlds every single preregistered hypothesis passed sixteen out of sixteen times after strict multiple-testing correction (including clearing the original tighter thermal wave-speed bar across all sixteen worlds).

3. **Mechanically, why did it behave that way?**
   - **Why the 26-neighbor geometry and free vertices mattered:** On an ordinary cubic or face-centered grid, spring tension pulls harder along crystal axes than along diagonals, splitting the two polarizations of a gravity-like ripple into wildly different speeds. Because the 26-neighbor Lebedev-26 geometry balances three neighbor shells with exact geometric weights, and because the lattice vertices are free to slide into equilibrium as a wave passes, those directional mismatches cancel out and unphysical coordinate ripples are relaxed away in the long-wavelength limit.
   - **Why solid shear had to relax like a fluid:** If microscopic bonds remember their original resting lengths forever, the lattice behaves like a stiff elastic solid: gravity-like ripples develop an energy gap that slows and stalls them, and static gravitational fields fail to balance space curvature against time dilation. Letting bond rest-lengths continuously relax toward the instantaneous strain (a viscoelastic fluidization mechanism) drains away the solid shear resistance: at moderate relaxation rates the waves lose energy monotonically as viscosity dictates, and at fast relaxation rates the gap collapses cleanly and smooth wave propagation recovers.
   - **Why the living lattice reached further and bent waves harder:** When a localized warm region weakens nearby bonds, the direct bond-stiffness disturbance dies off exponentially within a few lattice spacings. Yet when the lattice's excess microscopic energy sources the full coupled 10-field spring equilibrium (with calibrated continuum-matching couplings), both gravitational potentials decay cleanly like inverse distance across the measured exterior shell interval (`r ∈ [3, 9]`) and reach far beyond the hot core. Even when we erase the central warm region completely so no wave can win by grazing the core, the long-range emergent field still bends distant passing waves about **55–65× more strongly on average** (and at least **44×** in every single world, at a conservatively shallower emergent core depth and the preregistered optical coupling) than the short-range stiffness tail, while the leading-order coupling-independent falloff ratio beats the short-range tail by roughly four- to six-fold. In every geometry tested — repulsive actively cooled anti-bowls, attractive warm cores, topological knots, and distant long-range passes — keeping the lattice alive and self-adjusting amplified the response by roughly thirty to eighty-three percent over the cut-feedback twin, and letting wave inertia respond to the living stiffness produced the expected two-fold deflection doubling on live thermal anti-bowls.

4. **What does this tell us to try next (and what stays open)?**
   Inside this microscopic effective model, we no longer need hand-built gravitational wave operators or external `1/r` solvers: both arise directly from 26 microscopic bond springs, free vertex relaxation, and calibrated continuum-matching couplings. At the same time, we must keep four honest boundaries front and center: (a) the real-time wave evolution omits the static lapse constraint, so the lattice also supports a light-speed "breathing" wave mode that real General Relativity forbids (though our unprojected polarized wavepackets stayed ~87–89% gravity-like spin-2 in squared field and ~95–97% in bending impulse on the analytic curved benchmarks, and ~84–86% in squared field on the live thermal worlds, with supplementary post-run thermal replays confirming ~87–94% spin-2 impulse share); (b) the real-time viscoelastic fluidization benchmark ran on a uniform stiffness background, whereas the inhomogeneous curved-space living worlds ran directly in the already-fluidized zero-shear limit; (c) the continuum matching constants (`κ_Φ`, `β_vol*`, and `C_norm`) are calibrated continuum-matching choices rather than parameter-free predictions; and (d) replacing continuum viscoelastic rest-length relaxation with true discrete graph reconnection (bond flips / dynamic triangulation), coupling inhomogeneous living stiffness simultaneously with finite-rate fluidization, and moving toward nonlinear 4D General Relativity and laboratory vacuum-coupling scales remain open frontier work (Tiers B–C).

---

## Technical Details & Receipts

### 1. Provenance, Clean Locks, & Formal Companion
- **Preregistration:** [cb-014b.md](cb-014b.md) (`schema_version = cb-014b-v2.0.1`)
- **Review & Certification Ledger:** [review-014b.md](review-014b.md) (unanimous `PASS-WITH-NOTES`, `0 P0 / 0 P1` across `gpt-6.3-astra [xhigh]` and `claude-opus-5-5 [xhigh]`, `792/792` bit-exact replay)
- **Pre-Run Locked Commit:** `de0e69840d9faa96c4afd78d0fa9bf005add55f6` (`git_clean = true`)
- **Add-Only Confirmatory Receipts Commit:** `595d84a925ce881f8f31541d2004216cc2bb0fcd` (37 added files only: 18 JSON receipts, 18 `.sha256` sidecars, and `run.log`; zero code/preregistration/Lean modifications)
- **Confirmatory Namespace:** `0xCB14B000` (`N = 16` independent worlds, zero interim hypothesis peeking; strictly disjoint from preserved rehearsals `v1/v2` on `0xCB14B900`, `v3` on `0xCB14BA00`, `v4` on `0xCB14BB00`, and prior `CB-014`/`CB-015` namespaces)
- **Locked Pre-Run Bundle SHA-256:** `f46cfdbec4c68244c83d11b5589dcdf7121c107200771934dfe32566f606484a`
- **C99 Engine Source SHA-256 (`-O3 -std=c99 -ffp-contract=off -Wall -Wextra -Werror`):** `a0eb733e5ea4ca135dbbb0612719698baa3ef9f3473bd25cb89f1ae64a726b7c`
- **Lean 4 Formal Companion (Tier A1):** [IntrinsicFluidizedSpin2Emergence.lean](IntrinsicFluidizedSpin2Emergence.lean) (`ca6e67ab0c41bd5f6bb3adc5289f06bb28d543b70227ba7d78a307d71f8a924c`) + [receipts/lean-014b.log](receipts/lean-014b.log) (`c42cc09f31907efd5a5842f52544f123bf40de75f89621599c209af4b4111810`), compiled under `-DwarningAsError=true` against `wt-foundation-coherence-bridge-unified` (`HEAD = 91182a9608e71e4e5f6417e0141caaf6c70080bb`): **8/8 sorry-free theorems**, strictly `[propext, Classical.choice, Quot.sound]` (byte-identical recompile verified by both post-run certifiers).
- **Confirmatory Receipt SHA-256 Digests (`receipts/cb-014b/`):**
  - `summary.json`: `e4d06debafbd2ce41b71c0514498d72ecd6817dd9868e8256bb2bd0eb3a42978`
  - `stage99.json`: `6517accce7b8aed61235abcada97d5527e768ca949f916d6e622e1e06f7661fc`
  - `block_01.json`: `356f846ef8b1023731a1581cdf24ba4dd5a7dca3c3f461a0da45a21144fa09a4`
  - `block_16.json`: `e34600918c7f6d13513d32380a202edaff72ef4dcfa6a5a94027eb5e06ed24aa`
  - `--audit-only experiments/physics/coherence_bridge/receipts/cb-014b --require-clean-git`: **`AUDIT OK`** (`16` blocks, `13/13 G0_global PASS`, all `18` JSON sidecars verified, `0` leaked `/Users/` paths).

### 2. Pillar Verdicts & Unified Holm–Bonferroni Statistical Summary (`M = 5`, `N = 16`, $\alpha = 0.05$)

| Pillar / Hypothesis | Passed / N | `p_raw` | `p_holm` | Verdict |
|---|---:|---:|---:|---|
| **`G0_global` (13 deterministic, BZ, Maxwell, 10-field, & integrity gates)** | **13 / 13** | — | — | **PASS** |
| **`H1_p1_living_equilibrium_shell_order_and_intrinsic_null`** | **16 / 16** | `1.526e-05` | `7.629e-05` | **PASS** |
| **`H2a_p2_intrinsic_1overr_outreaches_living_yukawa_screening`** | **16 / 16** | `1.526e-05` | `7.629e-05` | **PASS** |
| **`H2b_p2_living_amplification_and_einstein_vs_cauchy_solid_ppn`** | **16 / 16** | `1.526e-05` | `7.629e-05` | **PASS** |
| **`H3a_p3_living_antibowl_and_skyrmion_intrinsic_spin2_lensing`** | **16 / 16** | `1.526e-05` | `7.629e-05` | **PASS** |
| **`H3b_p3_far_field_intrinsic_1overr_lensing_vs_yukawa_reach`** | **16 / 16** | `1.526e-05` | `7.629e-05` | **PASS** |
| **`V1_p1_living_lebedev26_intrinsic_spin2_substrate`** | — | — | — | **PASS** |
| **`V2_p2_intrinsic_1overr_gravity_and_cauchy_breaking_ppn`** | — | — | — | **PASS** |
| **`V3_p3_living_control_of_intrinsic_bond_spring_spin2_lensing`** | — | — | — | **PASS** |

*Note on V2 stochastic vs. calibration content:* Within `H2a` and `H2b`, `reach_ratio_7 > 10` (median `2,473×`) and the tight $\gamma_{\mathrm{PPN}}$ windows ($\text{SD} \approx 4\times 10^{-6}$) are near-deterministic calibration sub-clauses governed primarily by the linearized 10-field Green's function; the genuine stochastic thermal-bath physics tested by `V2` is the closed-loop living vs. open-loop frozen-$K$ amplification of excess lattice energy (`1.831×`), core softening (`1.591×`), and far-field gravitational potential (`1.832×` warm core, `1.792×` Skyrmion, all clearing `> 1.30×` on `16/16` worlds) alongside live finite-mass Yukawa screening (`m_K = 1.534 ± 0.143`).

### 3. Deterministic Stage 99 Benchmarks (`G0.1`–`G0.9`, `stage99.json`)
- **Wood $S^3$ vMF sampler (`G0.1`):** `max z_err = 1.884` (`< 4.5`), `max_norm_err = 3.33e-16` (`< 1e-13`).
- **`U_CLR(K)` quadrature (`G0.2`):** `max_val_err = 2.66e-15`, `max_der_err = 1.97e-12` (`< 1e-11`), `min_hbond = +3.32e-6 >= 0`.
- **Exhaustive `16³` 3D BZ audit (`G0.3`):** `min_eig(C) = 6.62e-4 > 1e-4`, `min_eig(S) = -1.37e-32 > -1e-12`, `min_4th_eig(S) = 2.90e-3 > 1e-3`; the $O(q^4)$ continuum gauge-eigenvalue residual gives an $O(q^2)$ gauge-to-TT eigenvalue ratio $\lambda_{\text{gauge}}/\lambda_{\text{TT}}$ that shrinks `22.32×` from `q = 0.25` (`0.1802`) to `q = 0.05` (`0.00807`) and reaches `3.24e-8` at `q = 1e-4` (vs. pinned-vertex `A(k)` `2.689`). Exactly 3 isolated $(\pi,\pi,0)$-type zone-edge checkerboard null modes exist (independently verified in post-run certification by both Astra and Opus 5.5, not stored as a receipt field; each carries `0.25` squared `TT+` overlap in `h_xy`-type shear while strictly orthogonal to scalar matter sources `< 1e-15`).
- **Birefringence architecture separation along `(1, 1, 0)` at `q = 1e-6` (`G0.4`):**
  - Shell-normalized Lebedev-26: directional Rayleigh quotient `1.59e-12%`, full diagonalized Schur eigenvalue `1.93e-12%` (`lp = lx = 2/105`).
  - Single-shell FCC: directional Rayleigh `96.08%`, diagonalized eigenvalue `96.13%` (`TT+` overlap `0.9996`, `TrT` mix `0.0004`).
  - Dual-shell `SC+FCC` 4-design: directional Rayleigh `50.08%`, diagonalized eigenvalue `50.47%` (`TT+` overlap `0.9870`, `TrT` mix `0.0130`; central-spring Lean Thm 7 `19/7×` squared-speed ratio corresponds to `48.91%` symmetric speed splitting).
  - Unnormalized `CB-014` `λ_b`: directional Rayleigh `17.23%`, diagonalized eigenvalue `19.48%` (`TT+` overlap `0.9332`, `TrT` mix `0.0668`).
  - Raw living `K_eq3`: deviatoric directional `0.619%` / diagonalized `0.646%`; central-spring `0.615%`, matching Lean Theorem 7 to `1.45e-15`.
- **6-Direction finite-size dispersion & C99-vs-Python cross-check (`G0.5`):**
  - Fixed-$q = 2\pi/L$ (`L = 24 → 32`): anisotropy `0.206% → 0.116%`, max birefringence `0.155% → 0.087%`.
  - Commensurate periodic integer modes `(nx,ny,nz)*2π/L` (`L = 24 → 32`): anisotropy `2.708% → 1.501%`, max birefringence `1.068% → 0.594%`.
  - Flat-space `L = 24` PCG wavepacket null: `D_def = +9.73e-18` (`+`), `-8.51e-18` (`×`); travel `dx = 8.509` (`+`), `8.054` (`×`).
  - C99 vs. pure-Python inhomogeneous 8³ force cross-check: `gh_rel = 3.93e-16`, `gu_rel = 5.51e-16`, `V_rel = 3.80e-15`.
- **Real-time 3D ETD-linear Maxwell viscoelastic fluidization (`G0.6`, uniform `s ≡ 1`, `ms2 = 0.25, dt = 0.02, T_sw = 18.0, T_wp = 9.0`):**

| Arm | `ms2` | `γ_f` | `relx` | `w_sw` | Reduced-Mode `expm` `w` | `E_ratio_sw` | Reduced-Mode `expm` `E` | `wp_dx` | `max_step_dE` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `fluidized` | `0.00` | `0` | `0` | `0.368396` | `0.368340` | `0.999998` | `1.000000` | `6.16503` | `+4.69e-05` |
| `solid` | `0.25` | `0` | `0` | `1.373262` | `1.373192` | `0.999969` | `1.000000` | `4.56464` | `+3.37e-02` |
| `damped` | `0.25` | `2` | `0` | `0.657783` | `0.657867` | `0.000014` | `0.000012` | `10.46738` | `-5.04e-05` |
| `maxwell_mid` | `0.25` | `100` | `1` | `0.369312` | `0.369239` | `0.740740` | `0.740933` | `6.20454` | `-3.36e-06` |
| `maxwell_fast` | `0.25` | `800` | `1` | `0.368545` | `0.368485` | `0.963174` | `0.963218` | `6.16977` | `-8.87e-07` |
| `maxwell_fast_unrelaxed` | `0.25` | `800` | `0` | `0.368582` | `0.368490` | `0.069452` | `0.069306` | `6.16702` | `-3.50e-05` |

  *Time-step refinement (`dt = 0.02 → 0.01`):* `mid_w_sw_rel_diff = 5.86e-5`, `mid_E_ratio_abs_diff = 3.51e-6`, `fast_wp_dx_rel_diff = 6.94e-5`. *(Qualification: the archived `expm` column is the exact single-mode reduced 3-coordinate reference checked under absolute tolerance `0.005`, while supplementary independent 38-coordinate matrix-exponential audits by Astra [R2 & Post-Run] and Opus 5.5's `dt/2, dt/4` damped convergence probe confirmed actual 3D coupled integrator accuracy of `0.096%` on `damped` and `0.215%` on `maxwell_fast_unrelaxed`, with `≤ 0.003%` on all other arms — see [review-014b.md](review-014b.md).)*
- **Exact 3D 10-field `(h, u, Φ)` benchmark (`G0.7`):** C99 real-space Euler–Lagrange residual `max(|dH/dh|, |dH/du|, |dH/dPhi|) = 9.37e-17`; Einstein (`22/175`) `L = 24`: `R²_Φ = 0.99950`, `R²_Ψ = 0.99950` on `r ∈ [3, 9]`, `γ_PPN = 1.00009`, continuum slope error shrinks `8.31% (L=24) → 6.24% (L=32)`; Cauchy (`11/60`): `R² = 0.99950`, `γ_PPN = 0.71437` (vs. exact `5/7 = 0.71429`); Solid (`ms2 = 0.05`): `R²_Φ = 0.96956`, `γ_PPN = 0.13527`.
- **Analytic inhomogeneous PCG Schur lensing & TT polarization diagnostics (`G0.8`):**
  - Anti-bowl `+0.05`: `D_+ = -0.02878`, `D_× = -0.03268`, doubling `2.168× (+)` / `2.159× (×)`; final squared-field `tt_frac_h = 87.78% (+)` / `87.01% (×)` (`trt_frac_h = 0.62% / 0.56%`), TT impulse share **`D_Py_TT_share = 95.29% (+)` / `97.30% (×)`**.
  - Warm bowl `-0.15`: `D_+ = +0.09698`, `D_× = +0.11265`; final squared-field `tt_frac_h = 88.78% (+)` / `88.63% (×)` (`trt_frac_h = 0.64% / 0.58%`), TT impulse share **`D_Py_TT_share = 94.70% (+)` / `96.67% (×)`**.
- **Canonical full-energy $B = -1$ Skyrmion (`G0.9`):** `B = -1`, `E_tot = 523.909` (`E0 = 55.344, E2 = 108.274, E4 = 360.291`), `sum_rel_err = 3.80e-14`, `max_proj_grad = 1.10e-6`.

### 4. Confirmatory `N = 16` Living vs. Open-Loop Frozen-$K$ Ensemble Distributions

| Pillar | Observable | Mean ± SD (`N = 16`) | Range `[min, max]` | Preregistered Bar |
|---|---|---:|---:|---:|
| **P1** | Living shell stiffnesses `(K_SC, K_FCC, K_BCC)` | `(8.8920, 8.6734, 8.5659) ± 0.002` | `K_SC > K_FCC > K_BCC` all 16 | `K_SC > K_FCC > K_BCC > 2.0` |
| **P1** | Raw living `(1,1,0)` directional birefringence | `0.6224 ± 0.0024%` | `[0.6187, 0.6275]%` | `< 1.5%` |
| **P1** | Homogeneous vacuum speed `c_vac_cal = s_mean_vac` | `0.99896 ± 0.00026` | `[0.99857, 0.99944]` | `1.000 ± 0.01` |
| **P1** | Live thermal `zero` null `(\|D_+\|, \|D_×\|)` | `(0.00326, 0.00397)` | max `(0.00790, 0.00963)` | `< 0.015` |
| **P1** | Live thermal `zero` wave-speed shift `(+, ×)` | `(0.265%, 0.288%)` | max `(0.509%, 0.541%)` | `< 2.0%` (all `< 1.0%`) |
| **P2** | `warm_core` excess energy `ΔU_live / ΔU_frz` | `1.831 ± 0.052×` | `[1.743, 1.910]×` | `> 1.30×` |
| **P2** | `warm_core` core softening `\|Δs_live(0)\| / \|Δs_frz(0)\|` | `1.591 ± 0.053×` | `[1.522, 1.689]×` | `> 1.25×` |
| **P2** | `warm_core` nonlocal halo energy fraction (`r >= 2.5`) | `14.68 ± 0.64%` | `[13.69, 15.82]%` | disclosed diagnostic |
| **P2** | Exterior Yukawa screening mass `m_K` (`r ∈ [3,6]`) | `1.534 ± 0.143` | `[1.307, 1.802]` | `> 0.80`, `R² > 0.90` |
| **P2** | 10-field `1/r` vs. Yukawa persistence `reach_ratio_7` | `4,294 ± 5,879×` (med `2,473×`) | `[486, 22,043]×` | `> 10×` |
| **P2** | Static far-field `Φ(7)` live/frz (`warm_core`, `sky_core`) | `1.832 ± 0.049×`, `1.792 ± 0.018×` | `[1.743, 1.911]×`, `[1.753, 1.818]×` | `> 1.30×` |
| **P2** | Calibrated 10-field PPN `(γ_ein, γ_cau, γ_sol)` (`r ∈ [3,9]`) | `(1.00005, 0.71434, 0.13103)` (SDs `4.4e-6, 4.5e-6, 1.3e-4`) | `[1.00004,1.00006]`, `[0.71433,0.71434]`, `[0.13078,0.13129]` | `[0.97,1.03]`, `[0.69,0.74]`, `<0.25` |
| **P3** | Repulsive `cool_anti` deflection `(D_+, D_×)` | `(-0.0940, -0.1046)` | `[-0.0953,-0.0922]`, `[-0.1067,-0.1024]` | `< 0` |
| **P3** | `cool_anti` living/frozen amplification `(+, ×)` | `1.301 ± 0.009×`, `1.286 ± 0.009×` | `[1.289,1.313]×`, `[1.275,1.300]×` | `> 1.20×` |
| **P3** | `cool_anti` reciprocal-inertia doubling `(+, ×)` | `2.039 ± 0.008×`, `1.973 ± 0.007×` | `[2.017,2.056]×`, `[1.958,1.985]×` | `[1.75, 2.35]` |
| **P3** | Attractive `warm_core` & `sky_core` live/frz `(+, ×)` | `(1.740, 1.745)×`, `(1.747, 1.773)×` | min `1.668×` | `> 1.20×` |
| **P3** | Far-field (`b = 7.5`) `s_em` deflection `(D_+, D_×)` | `(+0.02087, +0.02080)` | pol diff `0.32 ± 0.07%` | `> 0`, `< 20%` diff |
| **P3** | Core optical depth conservatism `1 - s_em(0) < \|Δs(0)\|` | `0.1066 ± 0.0037 < 0.1638 ± 0.0085` | max `0.1143 <` min `0.1494` | strict `<` all 16 |
| **P3** | Leading-order `G_EM`-invariant falloff reach `(+, ×)` | `4.37 ± 0.12×`, `6.05 ± 0.20×` | `[4.15,4.54]×`, `[5.68,6.36]×` | `> 2.5×` |
| **P3** | Exterior-only radial-excision (`r < 2.5`) reach `(+, ×)` | `55.1 ± 4.7×`, `64.5 ± 6.2×` | `[44.0,63.7]×`, `[51.2,78.8]×` | `> 15×` |
| **P3** | Far-field (`b = 7.5`) `s_em` live/frz `(+, ×)` | `1.823 ± 0.052×`, `1.822 ± 0.052×` | `[1.750,1.904]×`, `[1.750,1.904]×` | `> 1.30×` |
| **P3** | Final TT squared-field fraction (`cool_anti`, `far_em`) | `85.84% (+)/84.01% (×)`, `85.30% (+)/84.23% (×)` | all `> 83.7%` | disclosed diagnostic |
| **INT** | Bath First-Law, eq-drift, `K` range, PCG & `dE_rel` | `FL ≤ 2.40e-9`, `eq ≤ 3.97e-4` | rounded `K ∈ [5.52, 10.49]`, `dE ≤ 2.80e-4`, `pcg ≤ 1.00e-8` | `13/13 G0 PASS` |

### 5. Explicit Non-Blocking Qualifications Carried Forward from Multi-Model Audits
1. **Reduced-mode `expm` label & full-system accuracy:** `w_sw_expm` / `E_ratio_expm` in `stage99.json` come from the exact single-mode 3-coordinate Maxwell oscillator (audited under `abs_err < 0.005`), whereas `dt/2` refinement (`≤ 6.94e-5`) and independent supplementary 38-coordinate verification (`review-014b.md`) confirm full 3D coupled integrator accuracy of `0.096%` on `damped`, `0.215%` on `maxwell_fast_unrelaxed`, and `≤ 0.003%` on the other four arms.
2. **Leading-order weak-field `G_EM` cancellation:** `falloff_reach_ratio = R_em / R_yuk` cancels `G_EM` at leading weak-field order; nonlinear exponential `exp(-G_EM(Phi+Psi))` induces `< 2%` maximum deviation from the nominal `G_EM = 0.004` ratio across `G_EM ∈ [0.002, 0.006]` (and `3.12%` endpoint-to-endpoint span relative to nominal on cross polarization in confirmatory block 16, as independently measured by Astra in `review-014b.md`). Exterior radial excision (`55.1× / 64.5×` mean, `≥ 44.0×` all worlds) uses `G_EM = 0.004` under the conservative core-depth guard (`0.1066 < 0.1638`).
3. **Squared-field vs. impulse TT diagnostics:** Archived per-block receipts store final squared-field fractions `tt_frac_h` and `trt_frac_h` (`84.0–86.0%` TT, `< 0.9%` TrT on live thermal worlds), while `G0.8` archives exact TT canonical momentum impulse share `D_Py_TT_share = 94.70–97.30%` on the four analytic curved benchmarks. Supplementary post-run thermal replays by Astra (not stored in confirmatory receipts; see `review-014b.md`) independently measured thermal TT impulse shares of `87.36–88.21%` on `far_em` and `93.20–94.39%` on baseline-subtracted `cool_anti` across confirmatory blocks `01` and `16`.
4. **Stale docstring headers:** `intrinsic_spin2_engine.py:1` and `intrinsic_spin2_study.py:1,45` retain `v2.0.0` / `rehearsal-v3` in top-level comments; executable `SCHEMA_VERSION = "cb-014b-v2.0.1"`, namespaces (`0xCB14BB00` rehearsal-v4, `0xCB14B000` confirmatory), and preregistration `cb-014b.md` all accurately identify `v2.0.1` and were intentionally left untouched post-R2 to preserve the locked bundle SHA-256 `f46cfdbec4c68244...`.
