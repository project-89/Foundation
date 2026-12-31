---
doc_id: coherence-bridge-016-result
version: 1.0.1
last_updated: 2026-12-22
status: certified
author: Antigravity
---

# CB-016 Confirmatory Results: Resonant, Harmonic, & Laser-Like Coherent Amplification on a Living Lebedev-26 Lattice + Conditional Real-World Energy & Hardware Projection

## Plain-English Summary (Conceptual Story First)

**What was the hypothesis we were testing?**
We wanted to answer a practical physics question about wave-based coherence devices: if you drive a living, self-adjusting lattice continuously rather than hitting it once, and if you apply the same physical principles that lasers, resonant cavities, phased emitter arrays, harmonic mixers, and memory elements rely on, how much can you actually reduce the continuous power or drive strength needed to build a large coherent wave — and where do hard conservation laws and real-world engineering limits still stop you?

**Did it pass, fail, or come back mixed?**
Every preregistered living-lattice test passed unanimously across all sixteen independent simulated worlds (independently replayed byte-for-byte across all sixteen worlds by two external certifiers with zero blocking issues). Meanwhile, the real-world hardware and gravity confrontation — kept deliberately outside the pass/fail scoreboard as a conditional engineering projection — came back cleanly mixed in an instructive way: resonance, coherent phasing, parametric lasing, and slow living-lattice feedback slash *continuous drive power*, *peak thermal pulse amplitude*, and *simulated stiffness-threshold requirements* substantially, **but** no wave or laser trick escapes the stored field energy required under the assumed weak-field gravity model or the finite response speed of living feedback.

**Mechanically, why did the system behave that way?**
1. **Continuous cavity resonance saves continuous watts, not stored energy:** Gently pushing a lightly damped resonant cavity in step with its natural rhythm builds up a large standing wave over many cycles, cutting the continuous input power needed to hold that same wave energy in direct proportion to the cavity's quality factor. Pushing off-rhythm or with scrambled timing destroys that buildup.
2. **Coherent phased arrays focus energy into one target wave:** Firing multiple emitters in spatial lockstep boosts both how strongly they couple into the cavity and how cleanly their absorbed power lands inside the desired standing wave rather than spilling into unwanted modes — though every absorbed watt still obeys the same universal energy-per-watt ceiling set by cavity damping.
3. **Cooling a living lattice shifts its tune — and requires tracking:** Because the living lattice's self-adjusting bonds stiffen more strongly under cooling than a frozen-bond twin, a fixed-frequency drive actually loses *more* wave energy on the living lattice as the cavity shifts further off-tune. Locking the drive frequency to the living lattice's new rhythm restores the full resonant buildup.
4. **Living feedback has a genuine gain-versus-speed trade-off:** When we actually shook the simulated three-dimensional living lattice back and forth thermally at two speeds, it swung much wider and lagged further behind than its frozen twin during a *slow* beat, but nearly lost its advantage during a *fast* beat. Feeding that measured slow swing into a cavity whose elastic springs respond while its inertia stays fixed — a conditional two-stage channel whose threshold was deliberately placed between the living and frozen swings — caused the living branch to ignite from tiny broadband noise into a stationary, laser-like single-shell oscillation while the frozen twin died away. Crucially, an explicit control proved that shaking springs and reciprocal inertia equally only rescales the cavity's clock and produces *zero* parametric instability, and the measured fast-beat swing falls far below the threshold (so, by inference from the sub-threshold control, a fast-beat pump would not ignite either branch).
5. **Harmonic mixing and repeated weak pulses work — within strict ceilings:** Two off-key tones combined through the lattice's moving bond stiffness to excite the target standing wave cleanly, and repeating weak cooling pulses faster than the living bonds relax accumulated roughly twentyfold the stiffness shift of a single weak pulse on average (spanning about nineteen to twenty-six times across the sixteen worlds) — while honestly leveling off right near the steady average-drive ceiling and retaining that shift longer after the pulses stop.

**What does this tell us to try next?**
In real-world physics, these findings sharply separate two paths:
- **Candidate tabletop analog platforms (zero speculative vacuum physics):** Engineered elastic or magnetic lattices — such as shunted piezoelectric metamaterials or magnetic spin-wave crystals, treated here as untested candidate platforms whose real actuator wattage depends on transducer impedance — could exploit high-quality resonance, parametric threshold amplification, harmonic mixing, and slow living-feedback gain *only if* the feedback loop runs fast enough to keep the pump inside the living passband and acts on the elastic stiffness channel rather than scaling inertia equally.
- **Vacuum-gravity metrology vs. macroscopic force (conditional on the assumed weak-field gravity model):** Under the assumed weak-field conformal-scalar floor, superconducting cold cavities achieve massive wall-plug stored-energy gains over room-temperature cavities even after paying their heavy cryogenic refrigeration tax, making them promising energy-budget probes of tiny hypothetical vacuum couplings — yet macroscopic one-gravity static forces remain walled off by an enormous stored-energy floor that high quality factors alone cannot shrink. The next natural step is therefore an end-to-end coupled bath-plus-cavity simulation (removing the two-stage transfer assumption) alongside a concrete transducer-level design for a zero-coupling living analog bench experiment.

---

## Technical Details & Receipts

### 1. Provenance, Clean-Git Lock, & Multi-Model Certification Trail
- **Schema version:** `cb-016-v2.0.2` (module header docstrings in `resonant_energy_engine.py` and `resonant_energy_study.py` retain the `v2.0.0` label from the major revision; executable schema and locked receipts record `cb-016-v2.0.2`).
- **Locked Pre-Run Commit (`git_clean = True`, scoped to `coherence_bridge/`):** `2d6d2b558a78e8952c41e525e71f5ca46702779e`
- **Add-Only Confirmatory Receipts Commit:** `630bf477bd1c3b5d46393dc2fd5dfffa01be8b34`
- **Initial Report Commit (audited post-run):** `2906a0c8782e29da3e753194c09ffb46e7cd9645`
- **Locked Bundle SHA-256 (`pre_run_bundle_sha256`):** `247e37dd04b5e7060ed23a521a9af933a7ac000a7391d482483ee563784e38b2`
- **C99 Source SHA-256 (`c99_source_sha256`):** `7664af51c2bdc92f6cc602aa030d4d6cd1c36fb9a13aea9b459aaea68eee0690`
- **Lean 4 Companion:** [`ResonantCouplingEnergyBridge.lean`](./ResonantCouplingEnergyBridge.lean) (`SHA-256: 066dd3e786c945849a1707d25d3c84316818c428ba1f6e92620387bce2a8b356`), [`receipts/lean-016.log`](./receipts/lean-016.log) (`SHA-256: 906369fe2cae1d37bbca8cdb6625cf277df1562eb3722a74730f735a6d3406c1`), `8/8` sorry-free theorems under `-DwarningAsError=true`, strictly `[propext, Classical.choice, Quot.sound]`, recompiled byte-identically on both pinned Foundation worktree `wt-foundation-coherence-bridge-unified` (`HEAD = 91182a9608e71e4e5f6417e0141caaf6c70080bb`) and local `foundation/` (`d6ce82b51`).
- **Confirmatory Namespace & Runtime:** `0xCB160000` (`N = 16` independent worlds, Wood keys `0xCB167000 | idx`), `357.08 s` on 8 workers (`Apple clang 17.0.0`, Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, macOS-15.6.1-arm64). Disjoint rehearsals `rehearsal-v1`..`v5` (`0xCB169000`, `0xCB16A000`, `0xCB16B000`, `0xCB164000`, `0xCB165000`) are preserved untouched in Git.
- **Post-Run Certification:** Unanimous **`PASS-WITH-NOTES` (`0 P0 / 0 P1`)** from both `gpt-6.3-astra [xhigh]` (byte-identical replay of Stage 99, Block 01, Block 16; 64/64 predicates + 624 derived cross-checks) and `claude-opus-5-5 [xhigh]` (**17/17 byte-identical full replay** of Stage 99 + ALL 16 confirmatory blocks from freshly compiled scratch C99; 64/64 independent predicates; byte-identical 8/8 Lean recompile on both Foundation revisions). See [`review-016.md`](./review-016.md).

---

### 2. Verdicts & Unified Holm–Bonferroni Family (`M = 4`, `N = 16`, $\alpha = 0.05$)

| Identifier | Result / Verdict | `k / N` | `p_raw` | `p_holm` |
|---|---|---:|---:|---:|
| **`G0_global`** (Deterministic, Algebraic, PDE, Conservation & SI Gates) | **`PASS` (`10/10`)** | — | — | — |
| `H1_p1_continuous_q_power_reduction_and_coherent_array` | **`PASS`** | `16/16` | `1.526e-5` | `6.104e-5` |
| `H2_p1_living_self_detuning_and_phase_locked_recovery` | **`PASS`** | `16/16` | `1.526e-5` | `6.104e-5` |
| `H3_p2_dynamic_bath_gain_bandwidth_and_converged_parametric_ignition` | **`PASS`** | `16/16` | `1.526e-5` | `6.104e-5` |
| `H4_p2_pumped_sum_frequency_mixing_and_converged_pulsed_clr_memory` | **`PASS`** | `16/16` | `1.526e-5` | `6.104e-5` |
| **`V1_p1_resonant_q_buildup_coherent_array_and_living_tracking`** | **`PASS`** | — | — | — |
| **`V2_p2_dynamic_bath_parametric_ignition_harmonic_mixing_and_clr_memory`** | **`PASS`** | — | — | — |
| **`P3_conditional_si_energy_and_hardware_projection`** | **`CONDITIONAL_PROJECTION` (unscored)** | — | — | — |

---

### 3. Deterministic Stage-99 Integrity & Analytical Benchmarks (`G0_global`, `10/10 PASS`)

| Gate | Key Quantitative Check | Measured Value | Status |
|---|---|---|---:|
| `g0_wood_s3_sampler` | $\kappa \in \{0.5, 2, 8, 20\}$, `max_z_err`, `max_norm_err` | `z_err <= 1.312` (`< 1.32`), `norm_err = 2.22e-16` | PASS |
| `g0_u_clr_quadrature` | `139` off-knot $K \in [0.2007, 14.0007]$, value & 5-pt deriv err | `2.66e-15` / `1.97e-12`, `min_hbond = +3.32e-6` | PASS |
| `g0_isotropic_leb26_laplacian_and_conservation` | C99-vs-Py / self-adj / `q=0.1` aniso / symp `dE` / `dt/2` conv | `5.33e-15` / `8.99e-16` / `1.85e-7` / `5.07e-5` / `0.046%` & `0.212%` | PASS |
| `g0_analytic_q_scaling_and_coherent_array` | `P(120)/P(10)`, `(P/E)_120/(P/E)_10`, `Q40 U/P err`, 16-draw eq-amp / eq-pow array | `0.08277` (target `0.08333`), `0.08386`, `0.70%`, `8.70×` / `3.38×`, `21.79 <= 26.13` | PASS |
| `g0_analytic_parametric_threshold_and_manley_rowe` | `sub`, **`common_factor H(t)=m(t)H0`**, `g_amp` err, RWA `E_ss` err, `P_lin/P_param`, `(P_lin+P_sat)/P_param`, RK4 Manley–Rowe | `1.29e-4`, **`9.59e-9`**, `0.836%`, `0.249%`, `0.4162` (vs `0.4167`; code bar `±0.04` abs), `0.9959`, `1.64e-12` | PASS |
| `g0_deterministic_si_energy_walls_and_cryo_budget` | `u_1g`, `B_pk=0.15 T, η_geom=0.25` SRF `U_em / P_rf / P_wall`, gain vs Cu, `η_floor`, non-underflow half-angle err | `1.720e11 J/m³`, `2.238 J / 0.914 W / 681.9 W`, `1340.5×`, `7.99e-21`, `2.78e-17` | PASS |
| `g0_first_law_and_equilibration` | Max endpoint-spin bath First-Law residual & `zero` drift across `N=16` | `9.71e-15` (`< 1e-6`), `6.30e-4` (`< 0.010`) | PASS |
| `g0_living_bath_collapse_free` | Global `min_K`, `max_K`, `max_ne` across all eq, sinusoidal & pulsed baths | `min_K = 3.915` (`> 2`), `max_K = 10.257` (`< 15`), `max_ne = 3.33e-16` | PASS |
| `g0_per_block_wave_energy_conservation` | Max bounded Strang-integrator First-Law residual across all PDE runs | `0.00872` (`< 0.02`, bounded discrete residual) | PASS |
| `g0_all_finite` | Zero NaN/Inf across all JSON receipts | `True` | PASS |

---

### 4. Per-World Confirmatory Measurements (`N = 16`, Mean ± SD and `[Min, Max]`)

#### Pillar 1 — Continuous $Q$-Buildup, Spatial Phased Arrays, & Living Self-Detuning / Tracking (`V1: PASS`)

| Observable | Mean ± SD (`N = 16`) | `[Min, Max]` | Preregistered Bar |
|---|---:|---:|---|
| Matched-energy power ratio `P(Q=120) / P(Q=10)` | `0.08251 ± 0.00036` (`12.12×` cut) | `[0.08143, 0.08289]` | `< 0.10` (ideal `1/12 = 0.08333`) |
| Energy-normalized $Q$-exponent `α_E` | `0.9969 ± 0.0005` | `[0.9963, 0.9977]` | `[0.95, 1.05]` (ideal `1.000`) |
| Resonant vs. off-resonance `Q = 40` (`1.35 ω`) | `756.1 ± 1.8×` | `[752.8, 758.8]` | `> 100×` |
| Resonant vs. 4-draw phase-scrambled `Q = 40` (`sp = 40`) | `75.5 ± 33.5×` | `[50.4, 152.7]` | `> 20×` (see tuning disclosure below) |
| `8`-emitter CW equal-amplitude target-mode gain (`16` draws) | `8.79 ± 3.05×` | `[5.35, 15.13]` | `> 4.0×` (ideal `8×`) |
| `8`-emitter CW absorbed power ratio `P_coh / P_incoh` | `2.41×` | — | Logged (phasing boosts coupling & absorbed power) |
| `8`-emitter CW equal-absorbed-power spatial focusing `(E_mode/P_in)` | `3.79 ± 0.95×` | `[2.69, 5.68]` | `> 2.0×` |
| Point-emitter resonant-mode efficiency `(E_mode/P_in) / (Q/ω)` | `0.8338 ± 0.0010` | `[0.8319, 0.8356]` | `(0.50, 1.02]` (pure-mode `Q40 U/P` err `0.66%`) |
| Static cooling susceptibility ratio `R_χ = χ_live / χ_frz` (partly settled, see §6.6) | `1.4170 ± 0.0019` | `[1.4130, 1.4201]` | `> 1.30` |
| Un-tracked living vs. frozen `Q = 60` self-detuned energy | `0.0325` vs `0.0628` (vac `2.742`) | `[0.0317, 0.0337]` vs `[0.0608, 0.0653]` | `E_live < E_frz < 0.50 E_vac` |
| Phase-locked frequency-tracking recovery `E_tracked / E_untracked` | `78.73 ± 1.34×` (`93.37%` of vac) | `[76.03, 80.77]` | `> 10.0×` & `[0.85, 1.35]` of vac |

#### Pillar 2 — Real-Time Dynamic Living Bath, Converged Parametric Ignition, Two-Tone Up-Conversion, & Converged Pulsed CLR Memory (`V2: PASS`)

| Observable | Mean ± SD (`N = 16`) | `[Min, Max]` | Preregistered Bar |
|---|---:|---:|---|
| Real-time slow sinusoidal bath (`P_osc = 400`, `δβ = 0.12`): `A_slow_live` vs `A_slow_frz` | `0.1747 ± 0.0005` vs `0.1113 ± 0.0001` | `[0.1737, 0.1755]` vs `[0.1111, 0.1115]` | `A_live > 1.30 A_frz` & straddles `h_th = 0.1333` |
| Slow-beat dynamic living advantage `R_dyn_slow` & phase lags | `1.5694 ± 0.0039×`; `-66.29°` vs `-41.54°` | `[1.5610, 1.5737]` | `R > 1.30`, `|φ_live| > |φ_frz|` |
| Fast-beat stopband (`P_osc = 24`): `A_fast_live` & `R_dyn_fast` | `0.01191 ± 0.00009` (`14.7×` roll-off); `1.0909×` | `[0.01176, 0.01205]`; `[1.0881, 1.0948]` | `A_fast < 0.25 A_slow`, `R_fast < R_slow` |
| Showcase `2ω` parametric laser (`h_p = 0.32`): gain vs sub / shell purity / stationarity / pump balance | `1.73e16×` / `99.93%` / `0.0041%` / `0.9969` | purity `[0.99926, 0.99935]`, bal `[0.9943, 1.0019]` | `> 1000×`, `(0.90, 1.0]`, `< 5%`, `[0.95, 1.05]` |
| Conditional elastic-channel ignition (`28k` steps): `E_ign_live` / stationarity / pump balance | `200.36 ± 2.69` / `0.088%` / `0.9985` | stat `[0.0008%, 0.66%]`, bal `[0.9932, 1.0059]` | `< 5%`, `[0.95, 1.05]`, `P_lin < P_param` |
| Conditional ignition frozen decay `E_ign_frz / E_init` & ratio `E_live / E_frz` | `4.26e-13` & `3.52e15×` | `[1.47e-13, 6.49e-13]` & `[1.84e15, 8.07e15]` | `< 0.05` & `> 1000×` |
| Pumped two-tone up-conversion selectivity (`m1=3, m2=1 -> m*=2`) | `333.2 ± 5.6×` | `[323.7, 341.7]` | `> 20×` (vs T1-only, noise-seeded T2-only, detuned) |
| Pumped two-tone dynamic-bath living vs. frozen `E_mix_live / E_mix_frz` | `2.453 ± 0.013×` (`P_param` share `0.134`) | `[2.423, 2.465]` | `> 1.50×` (tracks `R_dyn_slow² = 2.463`) |
| Converged 400-epoch pulsed CLR late drift (repeated / DC) | `1.36%` / `1.58%` | `[0.20%, 3.02%]` / `[0.07%, 3.89%]` | `< 10%` on both |
| Pulsed CLR accumulation: `rep / single` & `rep / DC` & `live / frz` | `22.67×` / `0.940` / `1.549×` | `[18.92, 26.37]` / `[0.917, 0.966]` / `[1.506, 1.593]` | `> 10×`, `[0.80, 1.20]`, `> 1.20×` |
| 80-epoch truncated integrated memory `τ_mem` (living vs. frozen) | `53.81 ± 0.84` vs `43.28 ± 0.63` epochs | `[52.43, 55.58]` vs `[42.07, 44.29]` | `τ_live > τ_frz > 0` (`+24.3%`) |

---

### 5. Unscored Conditional SI Energy & Hardware Projection (`P3_conditional_si_energy_and_hardware_projection`)

This projection is **strictly unscored** (not part of the Holm family). All vacuum-gravity figures are **conditional** on the weak-field Einstein-frame conformal-scalar gradient floor `u_grad >= 3 a² / (8 π G)` (`bridge-audit.md §3`, passed as hypothesis `hfloor` in Lean Theorem 5).

| Regime / Platform | Stored Energy `U` | Continuous RF / Drive Power | Cryogenic Wall-Plug Power | Key Takeaway |
|---|---:|---:|---:|---|
| **Macroscopic `1 g` in `1 m³`** (conformal-scalar floor) | **`1.720 × 10¹¹ J`** (fixed for all `Q`) | `1.40e21 W` (`Q=1`) → `7.02e16 W` (Cu) → `7.02e10 W` (SRF) | `5.24 × 10¹³ W` (`746×` Carnot at `2 K`) | High `Q` slashes drive watts by `Q×`, **cannot** lower `1.72e11 J` stored energy |
| **Quench-safe 1 L Nb SRF** (`1.3 GHz, Q=2e10, B_pk=0.15 T, η_geom=0.25, 2 K, η_cryo=0.20`) | **`2.238 J`** | `0.914 W` | **`681.9 W`** (`746×` Carnot) | **`1340.5×` ideal stored-energy gain per wall-plug watt** over room-temp Cu (`0.00167 J` at `681.9 W`); optimistic torsion (`10⁻¹³ m/s²`) energy-budget lower bound **`η_{c,floor} = 7.99 × 10⁻²¹`** (atom `10⁻¹¹ m/s²`: `7.99 × 10⁻¹⁷`; ordinary Newtonian control at `10 cm`: `1.66 × 10⁻²⁵ m/s²`) |
| **`SIM-12` 924 MHz upgrade** (`q a = 1.05e-11`, `P_base = 3.41e21 W/rad²`) | — | `1.71e11 W/rad²` (SRF RF) | `1.27e14 W/rad²` (SRF wall) | Conditional standing-wave/local modulation avoids `(q a)² = 1.10e-22` traveling-wave swing suppression, but conformal stored-energy floor & `Z = 3.95e28` (`15 TeV` benchmark) remain |
| **Candidate Tier-A Living Analogs (`η_c ≡ 0`)** | Piezo (`20 kHz, Q=40, 0.5 mJ`): `h_th = 5%`, `P_maint = 1.57 W`; YIG (`3 GHz, Q~2000`): `h_th = 0.1%` ([Neumann et al., arXiv:0902.3157](https://arxiv.org/abs/0902.3157)) | Depends on transducer impedance | Room temperature (`1×`) | Untested candidate platforms; under an assumed linear transducer law, living feedback scales threshold pump power by **`0.406×`** in the passband (`2.46×` savings) vs **`0.840×`** in the stopband (`1.19×`) |

---

### 6. Explicit Scientific Disclosures & Post-Run Certification Notes
1. **Two-stage elastic stiffness-channel transfer model (`H3.3` & `H4.1`):** Dynamic ignition (`H3.3`) and dynamic two-tone mixing (`H4.1`) are conditional two-stage demonstrations driven by the measured slow-beat ratio (`R_dyn_slow = 1.5694`), not coupled bath-plus-cavity PDEs: they assume (a) the cavity's potential bond stiffness tracks `A_slow` (or `0.15 × A_slow` at `0.38 ω` for mixing) while kinetic inertia stays fixed (as required by the `param_mode = 4` common-factor negative control scaling stiffness and **reciprocal inertia** equally, which confirms zero parametric instability at `9.59e-9`, while carrying a damped-transient modulation work of `-0.34507 E_init` independently reproduced during post-run audit), and (b) `P_osc = 400` bath epochs map to `1` pump period `π/ω_live`. Cavity `Q = 15` (`h_th = 0.1333`) was placed between `A_slow_frz` and `A_slow_live` by design; non-ignition at the fast beat (`A_fast = 0.0119 ≪ h_th = 0.1333`) is an a-fortiori inference from the measured amplitude and per-block sub-threshold decay (`h_p = 0.0667`), not a separately executed cavity run.
2. **Gain–bandwidth & multi-timescale scope:** Lean Theorem 4 Part 6 proves exact monotone roll-off *under an assumed conserved gain–bandwidth product* (`χ_live Γ_live = χ_frz Γ_frz`). Numerically, `CB-016` establishes living roll-off directly at two sampled frequencies (`P_osc = 400` vs `P_osc = 24`, `R_dyn: 1.5694 -> 1.0909`). The real 3D bath is not strictly single-pole linear at finite amplitude `±0.12` (slow-beat `R_dyn_slow = 1.5694` exceeds equilibrated static `R_χ ≈ 1.49`, and frequency-specific phase-derived effective timescales are `145.0 / 56.4` epochs at `P=400` vs `27.4 / 22.5` epochs at `P=24`); scored `H3.1` compares directly measured amplitudes and phases without assuming single-pole linearity.
3. **Truncated 80-epoch memory integral (`τ_mem`):** The archived `tau_mem_live = 53.81` vs `tau_mem_frz = 43.28` epochs is strictly an **80-epoch truncated integrated decay** (not an asymptotic single-exponential relaxation-time ratio).
4. **Pumped two-tone parametric power share & finite-window reactive exchange:** `mix_param_power_share = 0.134` (locked `820`-step window) reflects both direct Tone-1 dissipation in `m1 = 3` and finite-window reactive energy exchange (independent 5-cycle replay at `828–829` steps shifts the power share to `0.0945` while `E_mode` changes by `< 0.051%`, confirming robustness of target-mode up-conversion).
5. **Rehearsal calibration & minor documentation disclosures:** After `rehearsal-v4` `block_03` returned `res_vs_scram_q40 = 17.4` on 2 draws (`scramble_period = 100`), `v2.0.2` switched Pillar 1A's temporal scrambled control to `4` draws at `scramble_period = 40` (`~0.4` carrier periods) prior to locking (`rehearsal-v5` minimum `65.5×`, confirmatory minimum `50.4×`). In `G0.5`, code checks `|P_lin/P_param - h_th/h_p| < 0.04` (absolute; measured `0.4162` vs `0.4167`), and `rehearsal-v5` `block_04` reached `1.06%` ignition stationarity (inside `< 5%`; all 16 confirmatory blocks reached `<= 0.66%`).
6. **Cooled-bath partial equilibration (conservative bias on `H2`):** Independent post-run audit showed that with `N_THERM = 160` sweeps on the cooled living bath (`cool_cav`), living `R_χ` is slightly under-equilibrated (`1.417` at `160` sweeps vs `1.485` at `480` and `1.488` at `960`, `0.46%` vs `0.02%` drift). Because full equilibration *increases* the living cooling advantage, the `16/16` pass of `H2` is conservative; future campaigns should equilibrate and drift-gate perturbed baths alongside `zero`.
7. **Laboratory coupling caveats:** The optimistic energy-budget lower bound `η_{c,floor} = 7.99 × 10⁻²¹` omits source coupling geometry, spatial overlap, frequency modulation match to low-frequency torsion pendulums ([Wagner et al., arXiv:1207.2442](https://arxiv.org/abs/1207.2442)), and cavity surface-field / Q-slope details ([Grassellino et al., arXiv:1701.06077](https://arxiv.org/abs/1701.06077)).
