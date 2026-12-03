# Mixed-Signal Hardware Readiness & Thermal/Quantization Stability Specification (`ANALOG` #18 — Stage S13 / `d449`, Revised Post-Dual-Family R1 Audit)

**Document Status:** Mixed-Signal Kuramoto EP Emulation & Formal Lean-4-to-Silicon Specification (**REVISED PER DUAL-FAMILY R1 AUDIT — `Opus 5.5` `M2–M4` & `Neon` `M1–M2` ADOPTED**) | Physical Silicon / CMOS Bench (`ANALOG-1..3`) & Physical Raspberry Pi Wall-Clock / Inline Watt-Meter (`PI-2`, `PI-3`): **EXPLICITLY HARDWARE-FRONTIER OPEN**

- **Grounded Empirical Sweeps:** [`analog_sweep.json`](analog_sweep.json) (`75`-point grid on fresh seed `44911` across `N in {16, 32, 100}`, `4–8` trials/point), [`audit_extract.json`](audit_extract.json) (`n = 20` fresh seeds `44911..44930`), [`living_mind_pi_rs/src/analog_emu.rs`](living_mind_pi_rs/src/analog_emu.rs).
- **Pre-Fresh Custody Lock:** [`PREREG_LOCK.json`](PREREG_LOCK.json) (`23/23` SHA-256 verified untouched; `lock_sha256 = a8ceb85abc70461c5a07f49646221c30bb8b3cd6002012fc5baf14bd9a4bf7b3`).
- **Architectural Boundary Notice (`Opus M3(c)`):** The mixed-signal emulator in `analog_emu.rs` models a **phase-only reciprocal Kuramoto array with explicit pairwise couplings $K_{ij}$** (matching `EngineRuntimeBridge.lean` and `StuartLandauReciprocalCLR.lean`). By contrast, the digital Rust edge kernel `LivingMindCore` (`src/core.rs`) implements **mean-field hollow lateral inhibition without explicit $K_{ij}$ bonds**. Consequently, the Kuramoto emulation below characterizes the mixed-signal tolerance envelope for **pairwise reciprocal analog Kuramoto arrays (`BODY`/`LEARNING` `ANALOG-1..3`)**, NOT a direct silicon mapping of the digital mean-field `LivingMindCore` kernel!

---

## 1. Executive Summary: What Is Proven, What Is Emulated, and What Remains Open

| Layer | Status | Exact Scope & Evidence (Revised Post-R1) |
|---|---|---|
| **Formal Mathematics (`Foundation` Lean 4)** | **KERNEL-PROVEN (0 `sorry`, 25/25 decls verified)** | Exact reciprocal energy/gradient split, `K_Lean = K_runtime / 2` factor-two normalization (`EngineRuntimeBridge.lean:92-125`, requiring `s.Reciprocal`), `O(β²)` centered EP bias vs `1/β` window noise and finite optimum `β*` (`NudgeNoise.lean`), Gaussian noisy race probit law `Φ(-ρ)` (`RaceNoise.lean`), finite noisy-oscillator local detailed balance (`FiniteNoisyOscillatorThermodynamics.lean`), Wave 18 `DampedSafeBgHbar`, Wave 22 hard-off `C1` / `PayloadFiber` / `I_outer ⊕ Q_in`, Wave 23 local Gershgorin saturation. |
| **Pure-Rust Mixed-Signal Kuramoto EP Emulation (`analog_emu.rs`)** | **CHARACTERIZED IN EMULATION (`n = 20` seeds; NOT confirmatory superiority credit)** | Symmetric `K_Lean = K_runtime / 2` verified to `0.000e+00 < 1e-13` (note: reciprocity check is on symmetric `k_rt`, not non-reciprocal `k_phys` where `s.Reciprocal` fails). At fixed `β = 0.35`, the `10-bit` DAC/ADC + `sigma_th = 0.005` + `2%` static mismatch operating envelope preserves centered EP gradient cosine `>= 0.996` (`N = 32`: `0.9977`, `N = 100`: `0.9966`), degrading sharply at `4-bit / sigma_th = 0.10 / 10%` (`0.5178`). **Important Caveats Disclosed (`Opus M2, m5` & `Neon M2`):** (i) `root_id` in `evaluate_hardware_point` is confounded by direct output-node cue pinning (`K = 0` uncoupled array achieves `80/80 = 1.0000` with the same cue); (ii) `ANALOG-A` compares two chosen points on a monotone perturbation sweep rather than a non-trivial baseline; (iii) `ANALOG-2` quantized EP (`loss 0.3260 -> 0.0302` vs fixed `0.3261`) is an emulated 2-pattern, 4-output toy that trains and evaluates on the **exact same 2 fixed cues from the same `phi0 = 0.2`** at `mismatch = 0.0` against only the weakest null (fixed coupling), though an independent Neon live probe verified it still converges (`0.0411` vs `0.3255` on `20/20` seeds) when `2%` 80/20 static mismatch is injected. |
| **Pure-Rust Digital Edge Core (`living_mind_pi_rs/`)** | **VERIFIED ENGINEERING DELIVERABLE (`PI-1` Feasibility Only)** | Standalone `0`-external-crate Rust binary (`585.6 KiB`), `16/16` release tests (`0` warnings), `0` allocs in recall/wire hot loops, `<= 6.44e-15` float parity vs Python across 4 tested seeds (`44911, 44917, 44930`, plus out-of-range check `44999`), `2.47 MiB` peak RSS, `77,536 B` (`75.7 KiB`) / `228,064 B` (`222.7 KiB`) resident state, `19.11 µs/tick` measured on **Apple Silicon M-series** (`PI-A` speedup and `PI-B` continual-learning claims **WITHDRAWN** in [`REPORT_ADDENDUM.md`](REPORT_ADDENDUM.md)!). |
| **Physical Analog Silicon Bench (`ANALOG-1..3`)** | **HARDWARE-FRONTIER OPEN** | Physical CMOS/LC/ring coupled-oscillator array (`N = 8..32` `ANALOG-1`, `N = 100` `ANALOG-2`, `N = 1,000` `ANALOG-3`), parasitics, $1/f$ flicker noise, and metered die power remain unbuilt and open. |
| **Physical Raspberry Pi Deployment (`PI-2`, `PI-3`)** | **HARDWARE-FRONTIER OPEN** | Physical ARM Cortex-A72/A76 Raspberry Pi 4/5 latency, 24h wall-clock soak (`PI-2`), and inline INA219 watt-meter joule accounting (`PI-3`) remain open. |

---

## 2. Exact Lean-4-to-Silicon Mapping

Every hardware design constraint below maps directly to a kernel-verified `Foundation` Lean 4 declaration (`25/25` declarations across `9` modules independently verified present with `0 sorry` and `0` custom axioms).

| Hardware Mechanism / Constraint | Verified `Foundation` Lean 4 Module & Declarations | Exact Mathematical Law | Physical Silicon Implication & Scope |
|---|---|---|---|
| **Reciprocal Coupling Normalization (`K_Lean = K_runtime / 2`)** | `Foundation/Rung0_Substrate/StuartLandauReciprocalCLR.lean` (`slCouplingPotential`, `slPotential_hasGradientAt`, `fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad`); `EngineRuntimeBridge.lean` (`toKuramotoMatrix`, `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad`) | Because `kuramotoEnergy` double-sums ordered pairs `(i, j)`, matching single-neighbor-sum current $\dot{\phi}_i = \sum_j K_{\mathrm{rt},ij}\sin(\phi_j - \phi_i)$ requires $K_{\mathrm{Lean}} = K_{\mathrm{rt}} / 2$ under exact symmetry (`s.Reciprocal`). | Passive resistive / varactor / symmetric OTA coupling banks implement reciprocal conductance $G_{ij} = G_{ji}$. Neglecting `1/2` miscalibrates effective $\beta_{\mathrm{eff}}$ and EP steps by `2×`. Exact on symmetric `k_rt` (`0.000e+00`); non-reciprocal mismatch violates `s.Reciprocal`. |
| **Reciprocity & Zero-Residual Gradient Slice** | `StuartLandauReciprocalCLR.lean` (`slFlow_eq_neg_grad_add_residuals`, `slFlow_eq_neg_grad_of_symmetric`) | Full Cartesian flow splits into $-\nabla V + \text{rotationResidual}(\omega, c) + \text{directedDiffusiveResidual}(K_{\mathrm{anti}})$. Exact gradient flow holds iff $K = K^T$ and $\omega = c = 0$. | Non-reciprocal OTA mismatch ($\delta K_{\mathrm{anti}} \ne 0$) and oscillator frequency dispersion ($\Delta \omega_i \ne 0$) inject non-gradient curl currents. Design margin proposal: target `<= 2–3%` total mismatch and `<= 1%` antisymmetric mismatch with frequency-locked oscillators (note: `analog_sweep.json` used a fixed 80/20 variance split, so at `10%` total mismatch the antisymmetric component is `~4.5%` and `cos` still stays `>= 0.9945`; `<= 1%` is a conservative design margin, not a tight sweep cliff). |
| **Hard-Off `C1` EP Scheduler (`Global Invariant #2`)** | `EngineRuntimeBridge.lean` (`epMeasurementState`, `epUpdateState`); Wave 22 `UnifiedOrganIntegrationAndGroundingLaws.lean` Thm 2 (`hard_off_ep_and_nonlinear_commit_slot_delayed_credit`) | Directed shear $\varepsilon$ or active homeostat drift during `C1` injects an `O(1/β)` bias leak into centered EP contrast; hard-off restores `O(β²)` exactness. | Hardware state-machine MUST hard-gate `C2` directional phase-shift buffers and `C4` AGC/homeostat loops via a clock-enable switch during `+β` / `-β` EP windows (`Err(SchedulerViolation)` enforced in `learning.rs`). |
| **Finite Optimal Nudge `β*` vs. Thermal Noise (`Opus M3(a)` Corrected)** | `NudgeNoise.lean` (`estSym_bias_le`, `estOne_bias_ge`, `var_symEstimator`, `symNoise_eq`, `exists_optimal_nudge`) | Centered EP bias $\le M\beta^2$; window variance scales as $\sigma^2/(2\beta^2)$ (SD $\propto 1/\beta$); total MSE $M^2\beta^4 + v/\beta^2$ is minimized at finite $\beta^* = (v/(2M^2))^{1/6}$. | **Theoretical Lean 4 law (NOT empirically swept in `d449`!):** `analog_sweep.json` held `β = 0.35` fixed (`analog_emu.rs:296`) and did NOT sweep a `β` axis. Empirically characterizing optimal `β*` under hardware thermal + ADC noise remains an explicit bench calibration requirement. |
| **Winner-Take-All Thermal Flip Odds** | `RaceNoise.lean` (`flip_prob_continuum`, `ratio_anti_rate`, `temperature_lever`, `incumbent_threshold`) | Weak-rival win probability tends to $\Phi(-(d_0 + \delta/\mu)\sqrt{2\mu}/\sigma)$; faster WTA rate $\mu$ freezes early noise (`ratio_anti_rate`). | Lateral inhibition gain must be moderated at cue onset and inter-cue resting gaps must clear incumbent amplitude $d_0 \to 0$ before cue injection. |
| **Thermal Local Detailed Balance & Passive Bound** | `FiniteNoisyOscillatorThermodynamics.lean` (`finiteNoisyKuramoto_localDetailedBalance`, `finiteNoisyKuramoto_gibbsDetailedBalance`, `passive_noisyKuramoto_capitalRate_nonpositive`) | Discrete-phase energy-biased jump rates satisfy exact Gibbs stationarity; passive relaxation cannot generate positive calibrated coherence capital. | Bounds passive thermodynamic settling; writing new coherence capital requires active work during nudged `C1` phases. (Lean proves finite-phase Markov jump balance; continuum Langevin limit remains open.) |
| **Local Per-Row Gershgorin Cap (`MOUTH` #8)** | Wave 23 `LearningMouthAndAdaptiveHaltingLaws.lean` Thm 1 (`isotropic_decay_vs_local_spectral_saturation_skew_impossibility`) | Local per-row L1 saturation (`sum_j |W_ij| <= g_max < 1`) enforces $\rho(W) \le g_{\max}$ locally without eigendecomposition. | Maps naturally to per-oscillator local current-limiting / synaptic compliance ($\sum_j |G_{ij}| \le g_{\max} < g_{\mathrm{crit}}$) with zero global matrix-norm controller. |
| **Smooth `C¹` Homeostat Ceiling (`HOMEOSTAT` #13)** | Wave 18 `EquivarianceBlindSpotAndHomeostaticTailStability.lean` (`smoothDampedBgHbarStep`, `homeostatic_cascade_tail_vs_damped_hbar_stability`) | Headroom-damped `h_bar` update strictly preserves `h_bar <= min(h_bar_max, h_match_ema - delta_safe)`. | Realizable via a single analog saturating differential AGC tracking matched peak envelope minus a fixed voltage margin $\Delta_{\mathrm{safe}}$. |
| **Product-Bundle `PayloadFiber` & `I_outer ⊕ Q_in`** | Wave 22 `UnifiedOrganIntegrationAndGroundingLaws.lean` Thm 1 & Thm 2 | Discrete metadata lives in an `SO(D)`-invariant fiber $\Sigma_{\mathrm{inv}}$ separated from $V_{\mathrm{geom}}$. | Analog core handles strictly continuous geometric phase/amplitude dynamics (`V_geom`), while discrete token/page IDs (`Sigma_inv`) reside in digital SRAM/NVM side-registers (`LMPI_R3\0` vault). |

---

## 3. Mixed-Signal Kuramoto EP Emulation Envelope (`analog_sweep.json`, Single Seed `44911`, `4–8` Trials/Point)

All values below are measured directly from [`analog_sweep.json`](analog_sweep.json) (`75` grid points, fixed `beta = 0.35`, `dt = 0.05`, `n_steps = 90`, `n_avg = 25`, `4–8` trials/point on seed `44911` — exploratory sweep, NOT multi-seed confirmatory certification). **Note (`Neon M2`):** `root_id` columns are omitted from engineering pass decisions below because direct output-node cue pinning (`analog_emu.rs:337-341`) yields `1.0000` even at `K = 0`; only centered EP gradient cosine (`cos`) and relative L2 error (`rel_err`) reflect genuine reciprocal coupling sensitivity.

### 3.1 DAC Coupling Quantization (`b_adc = 16`, `sigma_th = 0`, `mismatch = 0`)

| `b_dac` (bits) | `N = 16` (`cos` / `rel_err`) | `N = 32` (`cos` / `rel_err`) | `N = 100` (`cos` / `rel_err`) | Emulation Observation |
|---|---|---|---|---|
| **4-bit** | `0.9374` / `34.2%` | `0.9689` / `25.1%` | `0.8590` / `50.4%` | **FAIL (CLIFF)** — coarse coupling quantization |
| **6-bit** | `0.9537` / `27.2%` | `0.9991` / `5.62%` | `0.9323` / `34.9%` | **MARGINAL** — degrades at `N = 100` |
| **8-bit** | `0.9567` / `25.4%` | `1.0000` / `1.02%` | `0.9912` / `12.1%` | **MIXED** (`N = 16` at `0.957`; `N = 32, 100` > `0.99`) |
| **10-bit** | `1.0000` / `0.12%` | `1.0000` / `0.21%` | `0.9956` / `8.17%` | **TARGET ENVELOPE (`>= 0.995` across all `N`)** |
| **12-bit** | `1.0000` / `0.03%` | `1.0000` / `0.08%` | `1.0000` / `0.02%` | **REFERENCE-GRADE** |
| **16-bit** | `1.0000` / `0.01%` | `1.0000` / `0.01%` | `1.0000` / `0.01%` | **SATURATED** |

### 3.2 ADC Phase Readout Quantization (`b_dac = 16`, `sigma_th = 0`, `mismatch = 0`)

| `b_adc` (bits) | `N = 16` (`cos` / `rel_err`) | `N = 32` (`cos` / `rel_err`) | `N = 100` (`cos` / `rel_err`) | Emulation Observation |
|---|---|---|---|---|
| **4-bit** | `0.5635` / `144.3%` | `0.8039` / `71.6%` | `0.8466` / `57.7%` | **HARD FAIL (CLIFF)** — phase quantization divided by `2β = 0.70` |
| **6-bit** | `0.9634` / `29.4%` | `0.9850` / `17.0%` | `0.9837` / `17.8%` | **MARGINAL** (`< 0.99`) |
| **8-bit** | `0.9998` / `2.11%` | `0.9994` / `3.29%` | `0.9980` / `6.28%` | **NEAR-ENVELOPE (`> 0.998`)** |
| **10-bit** | `1.0000` / `0.40%` | `1.0000` / `0.48%` | `0.9999` / `1.52%` | **TARGET ENVELOPE (`<= 6.14 mrad` LSB, `< 1.6%` error)** |
| **12-bit** | `1.0000` / `0.13%` | `1.0000` / `0.08%` | `1.0000` / `0.24%` | **REFERENCE-GRADE** |
| **16-bit** | `1.0000` / `0.01%` | `1.0000` / `0.01%` | `1.0000` / `0.01%` | **SATURATED** |

### 3.3 Thermal Langevin Phase Noise (`b_dac = 12`, `b_adc = 12`, `mismatch = 0`) & Static Fabrication Mismatch (`80/20` Reciprocal/Non-Reciprocal)

| `sigma_th` ($\text{rad}/\sqrt{\text{dt}}$) | `N = 16` / `N = 32` / `N = 100` `cos` | Mismatch $\delta K / K$ | `N = 16` / `N = 32` / `N = 100` `cos` (`rel_err`) |
|---|---|---|---|
| `0.0000` | `1.0000` / `1.0000` / `1.0000` | `0%` | `1.0000` / `1.0000` / `1.0000` (`0.12% / 0.10% / 0.24%`) |
| `0.0010` | `1.0000` / `1.0000` / `1.0000` | `1%` | `1.0000` / `0.9999` / `1.0000` (`0.82% / 1.22% / 0.56%`) |
| `0.0050` | `0.9997` / `0.9993` / `0.9993` | `3%` | `0.9998` / `0.9995` / `0.9999` (`2.36% / 3.72% / 1.57%`) |
| `0.0100` | `0.9988` / `0.9972` / `0.9971` | `5%` | `0.9993` / `0.9986` / `0.9997` (`3.97% / 6.24% / 2.57%`) |
| `0.0300` | `0.9890` / `0.9766` / `0.9733` | `10%` | `0.9973` / `0.9945` / `0.9987` (`7.97% / 12.6% / 5.04%`) |
| `0.1000` | `0.8916` / `0.7389` / `0.7451` | — | *(Multi-seed `n = 20` joint envelope `10-bit, 0.005, 2%`: `cos = 0.9977` @ `N=32`, `0.9966` @ `N=100`.)* |

---

## 4. Physical Thermal Noise ($k_B T$) and Corrected Mixed-Signal Transduction Energy Budget (`Neon M1` & `Opus M3(b), M4` Fixed!)

To ground the dimensionless emulator parameters in physical room-temperature CMOS electronics ($T = 300\text{ K}$, $k_B T = 4.14 \times 10^{-21}\text{ J}$), consider a coupled LC or ring-oscillator array at $f_0 = 100\text{ MHz}$, $\tau_{\text{settle}} \approx 100\text{ ns}$, $V_{\text{osc}} = 0.5\text{ V}$, $Q_{\text{tank}} \approx 10$:

### 4.1 Thermal Phase Diffusion vs. Tank Energy ($k_B T$ Bound — Verified Sound)
Requiring $\sigma_{\text{th}} \le 0.005\text{ rad}/\sqrt{\text{dt}}$ ($\sigma_{\phi,\text{settle}} \le 10.6\text{ mrad}$ RMS) implies:
$$C_{\text{tank}} V_{\text{osc}}^2 \gtrsim \frac{k_B T}{\sigma_{\phi,\text{settle}}^2} \cdot \frac{\omega_0 \tau_{\text{settle}}}{Q_{\text{tank}}} \approx \frac{4.14 \times 10^{-21}}{1.12 \times 10^{-4}} \times 6.3 \approx 2.3 \times 10^{-16}\text{ J} \implies C_{\text{tank}} \gtrsim 1\text{ fF}$$
Practical CMOS tank capacitances ($50\text{–}200\text{ fF}$) sit $> 25\times$ above the fundamental $k_B T$ thermal floor.

### 4.2 Corrected Mixed-Signal Transduction Energy Budget (`2^10 = 1,024×` Walden FoM Fix & `Opus M1-R2` Scoping!)
**Critical Correction (`Neon M1`):** Walden's Figure of Merit ($\text{FoM}_W = E_{\text{conv}} / 2^{\text{ENOB}}$) measures energy **per quantization step**, NOT per full conversion! At 10-bit resolution (`2^10 = 1,024` steps), `20–100 fJ/conv-step` equals **`20.5–102.4 pJ` per single conversion** — so digitizing `N = 100` oscillators × `25` averaging samples (`2,500` conversions) via off-correlator 10-bit ADCs costs **`51.2–256 nJ` per settle phase (`102.4–512 nJ` for `+β` and `-β`)**, NOT `50–250 pJ`!

Below are two **unverified design projections** (`28 nm–65 nm` CMOS order-of-magnitude ballpark — **NOT measured silicon**; note that `d449`'s `analog_emu.rs` emulates **Architecture A only** — digitizing every phase via ADC and computing cosines digitally — and does **NOT** emulate Architecture B or model analog correlator gain/offset/linearity error!):

| Subsystem (`N = 100`, `~800` sparse reciprocal bonds, `100 ns` settle) | Architecture A (Emulated in `d449`): Off-Correlator 10-Bit Digital ADC Readout | Architecture B (Post-R1 Unemulated Design Projection): On-Die Analog Correlator | Primary Bottleneck |
|---|---|---|---|
| **1. Oscillator Array Core** (`V = 0.5 V, C = 100 fF, Q = 10`) | `~5–20 pJ` | `~5–20 pJ` | Tank $Q$ & bias current |
| **2. Reciprocal Coupling Matrix (`K_phys`, 10-bit static DACs)** | `~10–40 pJ` | `~10–40 pJ` (static bias during settle only; excludes per-update write-back!) | Area & mismatch |
| **3. Phase Readout / Local `C1` Correlator** | **`~51.2–256 nJ` per phase** (`20–100 fJ/step × 1024 × 100 × 25`) — **`>= 99.78%` of budget!** | **`~20–80 pJ`** (unemulated on-chip Gilbert/XOR phase-cosine multiplier + analog integrator; `+/-β` chopping cancels static DC offset) | **ADC wall in Arch A** vs. unmodelled gain/linearity in Arch B |
| **4. Digital Host Interface (`Sigma_inv` Vault SRAM)** | `~10–50 pJ` (amortized) | `~10–50 pJ` (amortized) | Off-chip I/O |
| **5. Per-Update Bond Readout & DAC Write-Back (`~800` bonds, `C1` update step)** | Included via digital contrast + `~0.8 nJ` DAC write (`~1 pJ/bond`) | **OPEN ASSUMPTION:** If updating 10-bit static DAC codes digitally, converting `~800` analog bond contrasts at 10-bit FoM costs **`16.4–81.9 nJ`** (and even direct `~1 pJ/bond` write adds `~0.8 nJ`, raising each update to **`~0.89–1.18 nJ` (`±β` pair + write)**); sub-nJ `C1` updates require **in-place continuous analog weight storage** (e.g., memristive/floating-gate/capacitive synapse) rather than 10-bit digital DAC re-quantization! | **Bond write-back dominates if DACs are digitally re-quantized!** |
| **PROJECTED SETTLE-PHASE TOTAL (Excluding Step 5 Write-Back)** | **`~51.2–256.1 nJ/phase`** (`102.4–512.2 nJ` per `+/-β` EP pair) | **`~45–190 pJ/phase`** *(unemulated settle-phase projection ONLY; excludes `C1` bond write-back!)* | **Projection: per-sample 10-bit ADC readout cannot reach sub-nJ at `20–100 fJ/step`.** |

### 4.3 Platform-Honest Digital Comparison Notice (`Opus M3(b), M4`)
- **No mixed-platform energy ratios are claimed here.** The earlier `47.8–152.9 µJ/tick` figure multiplied Apple Silicon M-series execution latency (`19.11 µs`) by Raspberry Pi TDP watts (`2.5–8.0 W`), which understates true Pi 4 Cortex-A72 energy by the M-series-vs-Cortex-A72 single-thread speed ratio. Furthermore, on digital CPUs, one-shot Modern Hopfield softmax (`2.70 µs` on M-series) is **`~7×` faster** than 22-step continuous RK4 ODE simulation (`19.11 µs`).
- Any true energy-advantage claim (`PI-3`, `ANALOG-3`) requires **same-task, same-accuracy, metered physical hardware measurements** (inline INA219 watt-meter on physical Raspberry Pi 4/5 and physical analog silicon die power), both of which remain **HARDWARE-FRONTIER OPEN**.

---

## 5. Minimum Tape-Out & Physical Bench Checklist (`ANALOG-1..3`, `PI-2/3` — ALL OPEN)

1. **`ANALOG-1` (`N = 8–32` Reciprocal Test Chip):** $\ge 10$-bit symmetric coupling DAC (`<= 2%` total mismatch, design margin target `<= 1%` antisymmetric mismatch), input-only cue injection (NO output-node pinning!), per-oscillator `>= 10-bit` phase readout (`<= 6.14 mrad` LSB) OR on-die analog cosine correlator with **`< 1%` gain/linearity error**, calibrated $\beta$ sweep verifying `NudgeNoise.lean` `1/β` vs `β²` optimum `β*`, hard-off `C2`/`C4` clock switch, and metered die + transduction power.
2. **`ANALOG-2` (`N = 100` On-Device Learning Chip):** On-die analog cosine correlator (`< 1%` gain/linearity error) paired with either budgeted DAC write-back or continuous in-place analog weight storage (explicitly accounting for Step 5 above), local per-node current compliance (Wave 23 Gershgorin cap), held-out noisy evaluation under real fabrication mismatch, beating matched fixed-coupling and off-device controls.
3. **`ANALOG-3` (`N = 1,000` Dimensionless Scaling):** Fixed-fan-in $O(N)$ settle preservation with metered total board energy beating compiled-Rust digital baselines at matched task utility.
4. **Physical Pi Gates (`PI-2`, `PI-3`):** Native `aarch64-unknown-linux-gnu` build on physical Raspberry Pi 4B/5, 24-hour physical soak (`PI-2`), and inline INA219 watt-meter benchmarking against unhandicapped compiled-Rust Modern Hopfield / CCCP baselines (`PI-3`).
