# Mixed-Signal Hardware Readiness & Thermal/Quantization Stability Specification (`ANALOG` #18 — Stage S13 / `d449`)

**Document Status:** Mixed-Signal Emulation & Formal Lean-4-to-Silicon Specification (**COMPLETE**) | Physical Silicon / CMOS Bench (`ANALOG-1..3`) & Inline Pi Watt-Meter (`PI-2/3`): **EXPLICITLY HARDWARE-FRONTIER OPEN**

- **Grounded Empirical Sweeps:** [`analog_sweep.json`](analog_sweep.json) (`75`-point grid on fresh seed `44911` across `N in {16, 32, 100}`), [`audit_extract.json`](audit_extract.json) (`n = 20` fresh confirmatory seeds `44911..44930`), [`living_mind_pi_rs/src/analog_emu.rs`](living_mind_pi_rs/src/analog_emu.rs).
- **Pre-Fresh Custody Lock:** [`PREREG_LOCK.json`](PREREG_LOCK.json) (`23/23` SHA-256 verified untouched; `lock_sha256 = a8ceb85abc70461c5a07f49646221c30bb8b3cd6002012fc5baf14bd9a4bf7b3`).

---

## 1. Executive Summary: What Is Proven, What Is Emulated, and What Remains Open

| Layer | Status | Exact Scope & Evidence |
|---|---|---|
| **Formal Mathematics (`Foundation` Lean 4)** | **KERNEL-PROVEN (0 `sorry`)** | Exact reciprocal energy/gradient split, `K_Lean = K_runtime / 2` factor-two normalization, `O(β²)` centered EP bias vs `1/β` window noise and finite optimum `β*`, Gaussian noisy race probit law `Φ(-ρ)`, finite noisy-oscillator local detailed balance & Gibbs equilibrium, Wave 18 `C¹`-smooth `DampedSafeBgHbar` upper safety, Wave 22 hard-off `C1` / `PayloadFiber` / `I_outer ⊕ Q_in` laws, Wave 23 local Gershgorin saturation. |
| **Pure-Rust Mixed-Signal Emulation (`d449` `ANALOG-A`)** | **VERIFIED (`n = 20` fresh seeds)** | `K_Lean = K_runtime / 2` verified to `0.000e+00 < 1e-13`; operating envelope (`>= 10-bit` DAC/ADC, `sigma_th <= 0.005`, static mismatch `<= 2%`) achieves `cos = 0.9977` (`root_id = 0.975`) at `N = 32` and `cos = 0.9966` (`root_id = 1.000`) at `N = 100` (vs `DriftOnly = 0.0424` and `4-bit` noisy cliff `= 0.5178`, `20/0/0`, Holm `p = 5.72e-6`); `N = 100` on-device 10-bit quantized EP learning reduces loss `0.3260 -> 0.0302` vs fixed null `0.3261` (`20/20` seeds). |
| **Physical Analog Silicon Bench (`ANALOG-1..3`)** | **HARDWARE-FRONTIER OPEN** | Requires physical CMOS/LC/ring coupled-oscillator array (`N = 8..32` for `ANALOG-1`, `N = 100` for `ANALOG-2`, `N = 1000` for `ANALOG-3`), measured parasitics, $1/f$ flicker noise characterization, and physical die-level energy metering. |
| **Physical Edge Deployment (`PI-2`, `PI-3`)** | **HARDWARE-FRONTIER OPEN** | Pure-Rust zero-dependency binary (`585.6 KB`, `2.47 MB` peak RSS, `19.11 us/tick` at `M = 64`, `0` heap allocs) is measured on Apple Silicon ARM64 macOS; physical 24h Raspberry Pi wall-clock run (`PI-2`) and inline INA219 watt-meter measurement (`PI-3`) remain open. |

---

## 2. Exact Lean-4-to-Silicon Mapping

Every hardware design constraint below maps directly to a kernel-verified `Foundation` Lean 4 declaration (with explicit scope boundaries preserved — no Lean theorem proves physical CMOS silicon conformance on its own).

| Hardware Mechanism / Constraint | Verified `Foundation` Lean 4 Module & Declarations | Exact Mathematical Law | Physical Silicon Implication |
|---|---|---|---|
| **Reciprocal Coupling Normalization (`K_Lean = K_runtime / 2`)** | `Foundation/Rung0_Substrate/StuartLandauReciprocalCLR.lean` (`slCouplingPotential`, `slPotential_hasGradientAt`, `fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad`); `EngineRuntimeBridge.lean` (`toKuramotoMatrix`, `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad`) | Because `kuramotoEnergy` double-sums ordered pairs `(i, j)`, matching single-neighbor-sum current $\dot{\phi}_i = \sum_j K_{\mathrm{rt},ij}\sin(\phi_j - \phi_i)$ requires $K_{\mathrm{Lean}} = K_{\mathrm{rt}} / 2$ (and `1/4` ordered-pair Cartesian potential). | Passive resistive / varactor / symmetric OTA coupling banks implement reciprocal single-bond conductance $G_{ij} = G_{ji}$. Neglecting the factor `1/2` miscalibrates the effective temperature $\beta_{\mathrm{eff}}$ and EP learning step by `2×`. Verified to `0.000e+00` in `analog_emu.rs`. |
| **Reciprocity & Zero-Residual Gradient Slice** | `StuartLandauReciprocalCLR.lean` (`slFlow_eq_neg_grad_add_residuals`, `slFlow_eq_neg_grad_of_symmetric`) | Full Cartesian flow splits into $-\nabla V + \text{rotationResidual}(\omega, c) + \text{directedDiffusiveResidual}(K_{\mathrm{anti}})$. Exact gradient flow holds iff $K = K^T$ and $\omega = c = 0$. | Non-reciprocal OTA mismatch ($\delta K_{\mathrm{anti}} \ne 0$) and free-running oscillator frequency dispersion ($\Delta \omega_i \ne 0$) inject non-gradient curl currents. Mismatch must stay symmetric-dominated (`<= 2–3%` total, `<= 1%` antisymmetric) and oscillators frequency-locked to a common reference carrier. |
| **Hard-Off `C1` EP Scheduler (`Global Invariant #2`)** | `EngineRuntimeBridge.lean` (`epMeasurementState`, `epUpdateState`); Wave 22 `UnifiedOrganIntegrationAndGroundingLaws.lean` Thm 2 (`hard_off_ep_and_nonlinear_commit_slot_delayed_credit`) | Directed shear $\varepsilon$ or active homeostat drift during `C1` injects an `O(1/β)` bias leak into centered EP contrast; hard-off restores `O(β²)` exactness. | Hardware state-machine MUST hard-gate `C2` directional phase-shift buffers and `C4` AGC/homeostat bias loops via a physical clock-enable switch during `+β` and `-β` EP measurement windows (`Err(SchedulerViolation)` enforced in `learning.rs`). |
| **Finite Optimal Nudge `β*` vs. Thermal Noise** | `NudgeNoise.lean` (`estSym_bias_le`, `estOne_bias_ge`, `var_symEstimator`, `symNoise_eq`, `exists_optimal_nudge`) | Centered EP bias $\le M\beta^2$ (one-sided has first-order bias $|c|\beta$); window variance is $\sigma^2/(2\beta^2)$ (SD scales as $1/\beta$); total MSE $M^2\beta^4 + v/\beta^2$ is strictly minimized at finite $\beta^* = (v / (2M^2))^{1/6}$. | Shrinking the analog output nudge $\beta \to 0$ blows up thermal + ADC readout noise as $1/\beta$ (directly observed in `analog_sweep.json` below). Analog hardware MUST operate at a calibrated finite nudge ($\beta \in [0.25, 0.45]$ in normalized coupling units) with temporal phase-averaging windows. |
| **Winner-Take-All Thermal Flip Odds** | `RaceNoise.lean` (`flip_prob_continuum`, `ratio_anti_rate`, `temperature_lever`, `incumbent_threshold`) | Weak-rival win probability tends to $\Phi(-(d_0 + \delta/\mu)\sqrt{2\mu}/\sigma)$; faster winner-take-all rate $\mu$ freezes early noise (`ratio_anti_rate`), and `d₀` incumbency margin is $-\delta/\mu$. | Lateral inhibition gain must be moderated during cue onset and resting gaps (`RestingGap`) must clear incumbent amplitude $d_0 \to 0$ prior to cue injection so thermal noise does not freeze a stale winner. |
| **Thermal Local Detailed Balance & Passive Bound** | `FiniteNoisyOscillatorThermodynamics.lean` (`finiteNoisyKuramoto_localDetailedBalance`, `finiteNoisyKuramoto_gibbsDetailedBalance`, `passive_noisyKuramoto_capitalRate_nonpositive`) | Discrete-phase energy-biased jump rates satisfy $\log(q_{xy}/q_{yx}) = -\beta(E_y - E_x)$ and exact Gibbs stationarity; passive relaxation cannot generate positive calibrated coherence capital. | Bounds passive thermodynamic settling: physical energy dissipation during relaxation is strictly downhill; writing new coherence capital requires active work during the nudged `C1` phase. (Note: Lean proves finite-phase Markov jump balance; continuum Langevin diffusion limit remains an open formal obligation.) |
| **Local Per-Row Gershgorin Cap (`MOUTH` #8)** | Wave 23 `LearningMouthAndAdaptiveHaltingLaws.lean` Thm 1 (`isotropic_decay_vs_local_spectral_saturation_skew_impossibility`) | Under skewed unbounded `FiniteNudge` EP, global scalar decay cannot simultaneously keep fillers silent and rare words reverberant; local per-row L1 saturation (`sum_j |W_ij| <= g_max < 1`) enforces $\rho(W) \le g_{\max}$ locally without eigendecomposition. | Maps naturally to **per-oscillator local current-limiting / synaptic compliance** (total incoming conductance per node clamped at $g_{\max} < g_{\mathrm{crit}}$), requiring ZERO global matrix-norm controller on silicon! |
| **Smooth `C¹` Homeostat Ceiling (`HOMEOSTAT` #13)** | Wave 18 `EquivarianceBlindSpotAndHomeostaticTailStability.lean` (`smoothDampedBgHbarStep`, `homeostatic_cascade_tail_vs_damped_hbar_stability`) | Michaelis-Menten headroom-damped `h_bar` update strictly preserves `h_bar <= min(h_bar_max, h_match_ema - delta_safe)` for all background streams (`0` hub re-recruitment). | Realizable via a single analog saturating differential AGC / transconductance headroom amplifier tracking matched peak envelope minus a fixed voltage margin $\Delta_{\mathrm{safe}}$. |
| **Product-Bundle `PayloadFiber` & `I_outer ⊕ Q_in`** | Wave 22 `UnifiedOrganIntegrationAndGroundingLaws.lean` Thm 1 & Thm 2 | Discrete metadata lives in an `SO(D)`-invariant fiber $\Sigma_{\mathrm{inv}}$ separated from $V_{\mathrm{geom}}$; `I_outer` commit banks have `0.0` drift under filler `Q_in` transport. | Analog core handles strictly continuous geometric phase/amplitude relaxation (`V_geom`), while discrete token/page IDs (`Sigma_inv`) reside in digital SRAM/NVM side-registers (`LMPI_R3\0` vault). |

---

## 3. Mixed-Signal Operating Envelope & Honest Failure Cliffs (`analog_sweep.json`, Fresh Seed `44911`)

All values below are measured directly from [`analog_sweep.json`](analog_sweep.json) (`75` grid points, `beta = 0.35`, `dt = 0.05`, `n_steps = 90`, `n_avg = 25` averaging window) and [`audit_extract.json`](audit_extract.json) (`n = 20` fresh seeds `44911..44930`).

### 3.1 DAC Coupling Quantization Sweep (`b_adc = 16`, `sigma_th = 0`, `mismatch = 0`)

| `b_dac` (bits) | `N = 16` (`cos` / `rel_err` / `root`) | `N = 32` (`cos` / `rel_err` / `root`) | `N = 100` (`cos` / `rel_err` / `root`) | Engineering Verdict |
|---|---|---|---|---|
| **4-bit** | `0.9374` / `34.2%` / `1.00` | `0.9689` / `25.1%` / `0.88` | `0.8590` / `50.4%` / `1.00` | **FAIL (CLIFF)** — coarse coupling steps distort sensitivity |
| **6-bit** | `0.9537` / `27.2%` / `1.00` | `0.9991` / `5.62%` / `0.88` | `0.9323` / `34.9%` / `1.00` | **MARGINAL** — degrades at `N = 100` |
| **8-bit** | `0.9567` / `25.4%` / `1.00` | `1.0000` / `1.02%` / `1.00` | `0.9912` / `12.1%` / `1.00` | **MINIMUM VIABLE** (`N = 32, 100` > `0.99`) |
| **10-bit** | `1.0000` / `0.12%` / `1.00` | `1.0000` / `0.21%` / `1.00` | `0.9956` / `8.17%` / `1.00` | **PASS (TARGET ENVELOPE)** |
| **12-bit** | `1.0000` / `0.03%` / `1.00` | `1.0000` / `0.08%` / `1.00` | `1.0000` / `0.02%` / `1.00` | **PASS (REFERENCE-GRADE)** |
| **16-bit** | `1.0000` / `0.01%` / `1.00` | `1.0000` / `0.01%` / `1.00` | `1.0000` / `0.01%` / `1.00` | **PASS (SATURATED)** |

### 3.2 ADC Phase Readout Quantization Sweep (`b_dac = 16`, `sigma_th = 0`, `mismatch = 0`)

| `b_adc` (bits) | `N = 16` (`cos` / `rel_err` / `root`) | `N = 32` (`cos` / `rel_err` / `root`) | `N = 100` (`cos` / `rel_err` / `root`) | Engineering Verdict |
|---|---|---|---|---|
| **4-bit** | `0.5635` / `144.3%` / `0.38` | `0.8039` / `71.6%` / `0.62` | `0.8466` / `57.7%` / `0.75` | **HARD FAIL (CLIFF)** — `1/(2β)` amplifies phase quantization |
| **6-bit** | `0.9634` / `29.4%` / `0.88` | `0.9850` / `17.0%` / `0.88` | `0.9837` / `17.8%` / `1.00` | **MARGINAL** — root identity drops below `0.95` on `N = 16, 32` |
| **8-bit** | `0.9998` / `2.11%` / `1.00` | `0.9994` / `3.29%` / `0.88` | `0.9980` / `6.28%` / `1.00` | **NEAR-ENVELOPE** (`cos > 0.998`, minor root risk at `N = 32`) |
| **10-bit** | `1.0000` / `0.40%` / `1.00` | `1.0000` / `0.48%` / `1.00` | `0.9999` / `1.52%` / `1.00` | **PASS (TARGET ENVELOPE)** (`<= 6.1 mrad` LSB!) |
| **12-bit** | `1.0000` / `0.13%` / `1.00` | `1.0000` / `0.08%` / `1.00` | `1.0000` / `0.24%` / `1.00` | **PASS (REFERENCE-GRADE)** |
| **16-bit** | `1.0000` / `0.01%` / `1.00` | `1.0000` / `0.01%` / `1.00` | `1.0000` / `0.01%` / `1.00` | **PASS (SATURATED)** |

> **Key Physical Asymmetry (Direct Consequence of `NudgeNoise.lean`):** ADC phase quantization is **sharper** than DAC coupling quantization at `4–6` bits (`0.5635` vs `0.9374` at `N = 16`, `4`-bit) because centered EP divides the **readout phase-cosine difference** by $2\beta = 0.70$, magnifying phase-LSB noise directly by $1/(2\beta)$. A `10-bit` phase-to-digital converter (`2π / 1024 = 6.14 mrad` LSB) reduces relative contrast error below `1.6%` across all scales `N = 16..100`.

### 3.3 Thermal Langevin Phase Noise Sweep (`b_dac = 12`, `b_adc = 12`, `mismatch = 0`)

| `sigma_th` ($\text{rad}/\sqrt{\text{dt}}$) | `N = 16` (`cos` / `rel_err` / `root`) | `N = 32` (`cos` / `rel_err` / `root`) | `N = 100` (`cos` / `rel_err` / `root`) | Physical $k_B T$ Scaling Check |
|---|---|---|---|---|
| `0.0000` | `1.0000` / `0.12%` / `1.00` | `1.0000` / `0.10%` / `1.00` | `1.0000` / `0.24%` / `1.00` | Quantization floor |
| `0.0010` | `1.0000` / `0.53%` / `1.00` | `1.0000` / `0.80%` / `1.00` | `1.0000` / `0.76%` / `1.00` | **PASS** — `1×` baseline |
| `0.0050` | `0.9997` / `2.54%` / `1.00` | `0.9993` / `3.78%` / `1.00` | `0.9993` / `3.79%` / `1.00` | **PASS (TARGET)** — `4.99×` (`N=100`, exact linear!) |
| `0.0100` | `0.9988` / `5.08%` / `1.00` | `0.9972` / `7.49%` / `1.00` | `0.9971` / `7.60%` / `1.00` | **PASS (UPPER BOUND)** — `10.0×` linear law |
| `0.0300` | `0.9890` / `15.2%` / `1.00` | `0.9766` / `21.9%` / `1.00` | `0.9733` / `23.0%` / `1.00` | **DEGRADED** — `30.3×`, drops below `0.99` |
| `0.1000` | `0.8916` / `51.1%` / `0.75` | `0.7389` / `70.7%` / `0.88` | `0.7451` / `80.4%` / `1.00` | **HARD FAIL (CLIFF)** — thermal noise overwhelms `2β` signal |

### 3.4 Static Fabrication Mismatch Sweep (`b_dac = 12`, `b_adc = 12`, `sigma_th = 0`; 80% reciprocal + 20% non-reciprocal)

| Mismatch $\delta K / K$ | `N = 16` (`cos` / `rel_err` / `root`) | `N = 32` (`cos` / `rel_err` / `root`) | `N = 100` (`cos` / `rel_err` / `root`) | Engineering Verdict |
|---|---|---|---|---|
| `0%` | `1.0000` / `0.12%` / `1.00` | `1.0000` / `0.10%` / `1.00` | `1.0000` / `0.24%` / `1.00` | Ideal reference |
| `1%` | `1.0000` / `0.82%` / `1.00` | `0.9999` / `1.22%` / `1.00` | `1.0000` / `0.56%` / `1.00` | **PASS** — standard trimmed CMOS |
| `3%` | `0.9998` / `2.36%` / `1.00` | `0.9995` / `3.72%` / `1.00` | `0.9999` / `1.57%` / `1.00` | **PASS** — untrimmed matched CMOS |
| `5%` | `0.9993` / `3.97%` / `1.00` | `0.9986` / `6.24%` / `1.00` | `0.9997` / `2.57%` / `1.00` | **PASS (CONTRAST)** — monitor non-reciprocal curl |
| `10%` | `0.9973` / `7.97%` / `1.00` | `0.9945` / `12.6%` / `1.00` | `0.9987` / `5.04%` / `1.00` | **CAUTION** — relative error exceeds `10%` at `N = 32` |

### 3.5 Joint Confirmatory Operating Envelope vs. Honest Failure Cliff (`n = 20` fresh seeds `44911..44930`)

| Configuration | `N = 32` Mean `cos` (`root_id`) | `N = 100` Mean `cos` (`root_id`) | Pooled Mean `cos` | Status |
|---|---|---|---|---|
| **Operating Envelope** (`10-bit` DAC/ADC, `sigma_th = 0.005`, `mismatch = 2%`) | **`0.99772`** (`0.9750`) | **`0.99658`** (`1.0000`) | **`0.99715`** | **PASS (`>= 0.99`, `root >= 0.95`)** |
| **Degraded Cliff** (`4-bit` DAC/ADC, `sigma_th = 0.10`, `mismatch = 10%`) | `0.59233` | `0.44324` | `0.51778` | **HONEST FAILURE CLIFF (`< 0.85`)** |
| **`DriftOnly` Negative Control** (uncoupled diffusion, `K = 0`) | `0.05805` | `0.02684` | `0.04244` | **NULL CONTROL (`< 0.20`)** |
| **Paired Primary Contrast (`ANALOG-A`)** | — | — | **`+0.47937` (`20/0/0`)** | **CONFIRMED (Holm `p = 5.72e-6`)** |
| **`ANALOG-2` Emulation (`N = 100` on-device 10-bit EP learning)** | — | `loss 0.3260 -> 0.0302` (vs fixed `0.3261`) | **`20/20` seeds beat fixed null** | **EMULATED PASS** |

---

## 4. Physical Thermal Noise ($k_B T$), Bandwidth, and Mixed-Signal Transduction Energy Accounting

To ground the dimensionless emulator parameters in physical room-temperature CMOS electronics ($T = 300\text{ K}$, $k_B T = 4.14 \times 10^{-21}\text{ J}$), consider a coupled LC or ring-oscillator array running at carrier frequency $f_0 = \omega_0 / (2\pi) = 100\text{ MHz}$ with effective tank capacitance $C_{\text{tank}}$ and swing $V_{\text{osc}} = 0.5\text{ V}$:

### 4.1 Thermal Phase Diffusion vs. Tank Energy ($k_B T$ Bound)
In a damped reciprocal phase oscillator with relaxation rate $\tau_{\text{settle}}^{-1} \sim \bar{K} \approx 10^7\text{ rad/s}$ ($\tau_{\text{settle}} \approx 100\text{ ns}$, corresponding to `n_steps * dt = 4.5` dimensionless settle time units at $1\text{ dimless unit} = 22\text{ ns}$), the dimensionless phase-noise parameter $\sigma_{\text{th}}$ maps to physical integrated phase jitter over one settle time via:
$$\sigma_{\phi,\text{settle}}^2 \approx \sigma_{\text{th}}^2 \cdot T_{\text{settle}} \sim \frac{k_B T}{C_{\text{tank}} V_{\text{osc}}^2} \cdot \frac{\omega_0 \tau_{\text{settle}}}{Q_{\text{tank}}}$$
Requiring $\sigma_{\text{th}} \le 0.005\text{ rad}/\sqrt{\text{dt}}$ ($\sigma_{\phi,\text{settle}} \le 10.6\text{ mrad}$ RMS, i.e., `-39.5 dBc` integrated phase jitter) at $T = 300\text{ K}$, $V_{\text{osc}} = 0.5\text{ V}$, and $Q_{\text{tank}} \approx 10$ implies:
$$C_{\text{tank}} V_{\text{osc}}^2 \gtrsim \frac{k_B T}{\sigma_{\phi,\text{settle}}^2} \cdot \frac{\omega_0 \tau_{\text{settle}}}{Q_{\text{tank}}} \approx \frac{4.14 \times 10^{-21}}{1.12 \times 10^{-4}} \times 6.3 \approx 2.3 \times 10^{-16}\text{ J} \implies C_{\text{tank}} \gtrsim 1\text{ fF}$$
Practical CMOS parasitics ($C_{\text{tank}} \approx 50\text{–}200\text{ fF}$, stored tank energy $\frac{1}{2} C V^2 \approx 6\text{–}25\text{ fJ}$) sit **$> 25\times$ above the fundamental $k_B T$ thermal-noise floor**, leaving generous headroom for active OTA thermal noise factor ($F \approx 3\text{–}6\text{ dB}$) and $1/f$ flicker noise!

### 4.2 Full Mixed-Signal System-Level Transduction Energy Budget (Honest Accounting — Not Oscillator Core Alone!)
A recurring pitfall in analog computing claims is counting only the oscillator tank dissipation while omitting **DAC coupling programming, ADC/TDC phase readout, and digital-to-analog transduction** (the exact pitfall flagged in `CalibratedDeviceLearningBridge.lean` and the gap map!). Below is an explicit system-level order-of-magnitude budget for `N = 100` oscillators (`~800` sparse reciprocal bonds, `f_0 = 100 MHz`, `T_settle = 100 ns`, `28 nm–65 nm` CMOS ballpark figures — **projected engineering budget, NOT measured silicon!**):

| Subsystem | Design Target (From `analog_sweep.json`) | Estimated Energy per Settle (`N = 100`, `100 ns`) | Scaling with `N` (Fixed Fan-In `d_deg ~ 8`) | Primary Bottleneck |
|---|---|---|---|---|
| **1. Oscillator Array Core** | `N = 100`, `V_osc = 0.5 V`, `C = 100 fF`, `Q = 10` | `~5–20 pJ` (`50–200 uW` continuous) | $O(N)$ | Tank $Q$ & bias current |
| **2. Reciprocal Coupling Matrix (`K_phys`)** | `10-bit` symmetric DACs/resistor-DACs (`mismatch <= 2%`, static during settle) | `~10–40 pJ` (static OTA bias; amortized write `~1 pJ/bond`) | $O(N \cdot d_{\text{deg}})$ | Area & mismatch matching |
| **3. Phase-Detector / ADC Readout** | `10-bit` TDC / quadrature SAR-ADC (`<= 6.1 mrad` LSB, `BW >= 20 MHz`, `25` samples/avg) | `~50–250 pJ` (`20–100 fJ/conv-step` × `N` × `25` avg) | $O(N \cdot W_{\text{avg}})$ | **DOMINANT OVERHEAD** during `C1` EP! |
| **4. `C1` Centered EP Local Correlator** | On-chip Gilbert/XOR phase-cosine multiplier + capacitor integrator (`+β` / `-β` subtraction) | `~20–80 pJ` (avoids off-chip ADC per bond!) | $O(N \cdot d_{\text{deg}})$ | Offset cancellation (chopped `+/-β` cancels static offset!) |
| **5. Digital Host Interface (`Sigma_inv` Vault)** | `LMPI_R3\0` discrete fiber SRAM + clock scheduler (`C2`/`C4` hard-off switch) | `~10–50 pJ` (I/O amortized across episodes) | $O(1)$ per settle | Off-chip I/O if bond weights leave die |
| **TOTAL Mixed-Signal System (Projected)** | **Full `C0` settle + `C1` EP window** | **`~0.1–0.44 nJ/settle` (`~100–440 pJ`)** | **$O(N)$** (fixed fan-in) | **ADC/Readout (`~50%` of total!)** |

Compare honestly against our measured compiled-Rust digital ARM64 baseline (`M = 64, D = 64`):
- Measured host ARM64 latency: `19.11 us/tick` (`52,346 ticks/sec`), projected Raspberry Pi 4/5 TDP energy = **`47.8–152.9 uJ/tick`** (`47,800–152,900 nJ/tick`).
- Even with full conservative mixed-signal transduction overhead (`~0.44 nJ/settle`), a native reciprocal oscillator chip promises an **$\sim 10^5\times$ projected energy-per-settle advantage** *if and only if* the `C1` bond correlation and update stay **on-die** (avoiding off-chip ADC/DAC serialization of $O(N^2)$ weights!). Note that `+/-β` centered EP naturally acts as **chopper stabilization** on static phase-detector DC offsets: any constant readout offset cancels identically in `stat(+β) - stat(-β)`!

---

## 5. Minimum Tape-Out Hardware Requirements Checklist (Path to Closing `ANALOG-1..3`)

To close the remaining **HARDWARE-FRONTIER OPEN** physical silicon gates (`ANALOG-1..3`), a test-chip bench must satisfy:

1. **`ANALOG-1` (`N = 8–32` Reciprocal Test Chip):**
   - Programmable symmetric reciprocal coupling array with **$\ge 10$-bit effective DAC linearity** (`INL/DNL < 1 LSB`) and **$\le 2\%$ static mismatch** (`<= 0.5%` non-reciprocal antisymmetric mismatch);
   - Per-oscillator phase readout with **$\ge 10$-bit effective phase resolution** (`<= 6.1 mrad` LSB) OR on-die analog cosine correlator with `< 1%` gain error;
   - Integrated RMS phase noise $\sigma_{\text{th}} \le 0.005\text{ rad}/\sqrt{\text{dt}}$ ($\le 10.6\text{ mrad}$ per settle window) with external programmable finite nudge $\beta \in [0.1, 0.5]$;
   - Hardware clock-gating switch guaranteeing hard-off `C2` directional overlays and `C4` AGC/homeostat during `C1` EP windows;
   - Acceptance target: centered EP contrast `cos >= 0.99`, `root_id >= 0.95` vs digital `K_Lean = K_runtime / 2` reference, beating `DriftOnly` null with metered total die + I/O power.
2. **`ANALOG-2` (`N = 100` On-Device Learning Chip):**
   - Adds local on-die bond update loop with local per-node current compliance (Wave 23 local Gershgorin cap $\sum_j |G_{ij}| \le g_{\max} < g_{\mathrm{crit}}$) and `C¹`-smooth headroom AGC (`DampedSafeBgHbar`);
   - Acceptance target: on-device quantized centered EP lowers task loss strictly below fixed-coupling and off-device-frozen controls with full system power metered.
3. **`ANALOG-3` (`N = 1,000` Dimensionless Scaling & Energy Advantage):**
   - Demonstrates fixed-fan-in $O(N)$ settle time and dimensionless fidelity preservation from `N = 32 -> 100 -> 1,000` with metered wall-plug / board-level energy beating compiled-Rust `living_mind_pi_rs` at matched task utility.
4. **Physical Pi Gates (`PI-2` & `PI-3`):**
   - Cross-compile `living_mind_pi_rs` (`cargo build --release --target aarch64-unknown-linux-gnu`, zero external crates!) onto physical Raspberry Pi 4B / Pi 5, execute a continuous 24-hour (`> 10^8` tick) wall-clock soak (`PI-2`), and log inline INA219/USB-C watt-meter joules against compiled-Rust `OptimizedCpuEbm` (`PI-3`).
