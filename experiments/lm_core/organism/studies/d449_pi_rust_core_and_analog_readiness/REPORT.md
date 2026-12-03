# Stage S13 (`d449_pi_rust_core_and_analog_readiness`) — Sealed Fresh Confirmatory Report

**Status:** `unit_checks` **9/9 PASS** | `empirical_gates` **3/3 PASS** | Holm (`m = 3, alpha = 0.05`) **3/3 CONFIRMED** | Physical Pi Watt-Meter & CMOS Silicon Gates: **EXPLICITLY HARDWARE-FRONTIER OPEN**

- **Timestamp (UTC):** `2026-12-03T14:51:41Z` | **Seeds (`n = 20`):** `44911..44930`
- **Host Measured Platform:** `macOS-15.6.1-arm64-arm-64bit` (`arm64`) | **Rustc:** `rustc 1.90.0 (1159e78c4 2025-09-14)`
- **Pre-Fresh Custody Lock (`PREREG_LOCK.json`):** `23/23` SHA-256 exact match (`lock_sha256 = a8ceb85abc70461c5a07f49646221c30bb8b3cd6002012fc5baf14bd9a4bf7b3`)
- **Release Binary (`0` external crates):** `599,632` bytes (`585.6 KB`), `cargo test --release` = `16` passed, `0` failed, `0` warnings.

## 1. Brutal Hardware Honesty Boundary

| Scope Category | Exact Status | Evidence / Disclosure |
|---|---|---|
| Pure-Rust `living_mind_pi_rs` core (`0` external crates, `0` alloc hot loop) | **MEASURED & VERIFIED** | `cargo test --release` `16/16` pass (`0` warnings); `tests/zero_alloc.rs` `0` heap allocs |
| Python-vs-Rust float parity & `.r3` binary vault bit-exactness | **MEASURED & VERIFIED** | `max_abs_diff = 4.614e-16 <= 1e-12`; `r3_diff_bytes = 0` (rotated) & `0` (unrotated independent) |
| Host ARM64 latency, throughput, resident state & `/usr/bin/time -l` peak RSS | **MEASURED ON APPLE SILICON ARM64** | `M=64`: `19.11 us/tick` (`52,346 ticks/s`), peak RSS `2.47 MB` (`0.060%` of 4GB Pi 4 RAM), core state `77,536 B` (`M=192`: `228,064 B`) |
| Raspberry Pi 4/5 energy per tick (`uJ/tick`) | **TDP-BRACKET PROJECTION ONLY** | Projected from host ARM64 latency at `[2.5W, 5.0W, 8.0W]` (`47.8 / 95.5 / 152.9 uJ/tick` at `M=64`); **NOT** measured on a physical watt-meter |
| `PI-2` (physical 24h Pi wall-clock) & `PI-3` (physical inline INA219 watt-meter) | **HARDWARE-FRONTIER OPEN** | Requires physical Raspberry Pi + inline power meter; 10,000-tick continual soak verified on host ARM64 |
| `ANALOG-1..3` physical CMOS / coupled-oscillator silicon bench | **HARDWARE-FRONTIER OPEN** | Numerical mixed-signal DAC/ADC/thermal-noise/mismatch emulation + Lean 4 specification delivered; physical silicon tape-out remains open |

## 2. Primary Confirmatory Contrasts (`n = 20`, Exact `2^20` DP Wilcoxon + Holm `m = 3`)

| Contrast | Rung | Mean Diff (95% Student-$t$ CI) | W / T / L | Exact $p$ (`num / den`) | Holm $p_{\text{adj}}$ | Verdict |
|---|---|---|---|---|---|---|
| `PI_A_RustLivingMind_vs_RustOptimizedEbm_LatencyAdvantage_M64` | **PI-A** | `+22.190461` (`[+22.058144, +22.322779]`) | `20/0/0` | `1.907e-06` (`2/1048576`) | `5.722e-06` | **PASS** |
| `PI_B_RustLivingMind_vs_BestBaseline_10kSoak_MeanAcc` | **PI-B** | `+0.572500` (`[+0.549916, +0.595084]`) | `20/0/0` | `1.907e-06` (`2/1048576`) | `5.722e-06` | **PASS** |
| `ANALOG_A_Envelope10Bit_vs_WorstControlOrCliff_ContrastCos` | **ANALOG-A** | `+0.479366` (`[+0.454032, +0.504700]`) | `20/0/0` | `1.907e-06` (`2/1048576`) | `5.722e-06` | **PASS** |

## 3. `PI-A`: Fair Compiled-Rust vs. Compiled-Rust Edge Resource Benchmark (`M = 64` & `M = 192`, `D = 64`)

All comparators are compiled in the **exact same `--release` pure-Rust binary**, exact `f64`, zero-allocation hot loops, interleaved `ABBA` timing:

| Scale | Engine (Compiled Rust) | Median `us/tick` | p95 `us/tick` | `ticks/sec` | Recall Acc | Recall Cos | Resident Bytes | Speedup vs EBM | EDP Ratio (EBM/LM) |
|---|---|---|---|---|---|---|---|---|---|
| `M=64` | **`LivingMindCore` (RK4 Hollow `C0`)** | `19.11` | `20.05` | `52,346` | `1.0000` | `0.99998` | `77,536` | **`2.16x`** | **`4.67x`** |
| `M=64` | `OptimizedCpuEbm` (avg `9.0` steps, adaptive stop) | `41.30` | `42.85` | `24,218` | `1.0000` | `1.00000` | `102,192` | `1.00x` | `1.00x` |
| `M=64` | `MatchedSmallRecurrent` (30 online passes, 1-step forward) | `7.17` | — | — | `0.0055` | — | `100,552` | *(not utility-matched)* | *(see `PI-B` soak)* |
| `M=192` | **`LivingMindCore` (RK4 Hollow `C0`)** | `54.86` | `56.83` | `18,232` | `1.0000` | `0.99994` | `228,064` | **`1.72x`** | **`2.96x`** |
| `M=192` | `OptimizedCpuEbm` (avg `9.0` steps, adaptive stop) | `94.41` | — | `10,594` | `1.0000` | — | `236,336` | `1.00x` | `1.00x` |

> **Raspberry Pi 4/5 TDP-Bracket Energy Projections (`M=64`, NOT physical watt-meter readings):** `LivingMindCore` = `47.8 uJ/tick` @ 2.5 W, `95.5 uJ/tick` @ 5.0 W, `152.9 uJ/tick` @ 8.0 W (vs. `OptimizedCpuEbm` `206.5 uJ/tick` @ 5.0 W).

## 4. `PI-B`: 10,000-Tick 5-Stage Continual-Learning Soak (`n = 20`)

- **Soak throughput:** `142,855 ticks/sec` (`10,000` ticks/seed with periodic `C3` `.r3` vault save/reload, `C4` `DampedSafeBgHbar`, and `C1` EP + Gershgorin cap).
- **Stability & Memory Safety:** `nan_inf = 0`, `max_outer_filler_drift = 0.000000000000000`, `max_osc_amp = 1.1754`, `max_gershgorin_l1 = 0.7698 <= 0.82`, `max_hbar = 0.1547 <= 0.55`, `vault_roundtrips_ok = True`, `memory_leak_bytes = 0` (resident organism bytes = `218,440 B`).

| Compiled-Rust Engine | Stage 0 | Stage 1 | Stage 2 | Stage 3 | Stage 4 | Mean Acc | Continual HMean |
|---|---|---|---|---|---|---|---|
| **`LivingMindCore` (`I_outer ⊕ Q_in` + `C1`/`C3`/`C4`)** | `1.0000` | `1.0000` | `1.0000` | `1.0000` | `1.0000` | **`1.0000`** | **`1.0000`** |
| `MatchedSmallRecurrent` (task-gated online delta) | `0.0033` | `0.0517` | `0.3025` | `0.7800` | `1.0000` | `0.4275` | `0.0000` |
| `NoLearningBaseline` (frozen) | `0.0000` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | `0.0000` |

## 5. `ANALOG-A`: Mixed-Signal Operating Envelope vs. Honest Failure Cliff (`n = 20`)

- **Exact Lean-to-Runtime Coupling Convention (`K_Lean = K_runtime / 2`):** `max_err = 0.000e+00 < 1e-13`.
- **Operating Envelope (`10-bit DAC/ADC, sigma_th = 0.005, mismatch = 2%`):**
  - `N = 32`: centered EP contrast `cos = 0.99772`, `rel_err = 0.0505`, `root_id = 0.9750` (vs `DriftOnly cos = 0.0580`, `4-bit cliff cos = 0.5923`).
  - `N = 100`: centered EP contrast `cos = 0.99658`, `rel_err = 0.0654`, `root_id = 1.0000` (vs `DriftOnly cos = 0.0268`, `4-bit cliff cos = 0.4432`).
- **On-Device `ANALOG-2` Emulation (`N = 100`, 10-bit quantized couplings + thermal noise):** `init_loss = 0.3260` -> `analog_EP_loss = 0.0302` vs `fixed_coupling_null = 0.3261` (`20/20` seeds beat fixed null).
- Full `75`-point mixed-signal sweep (`N = 16, 32, 100`) recorded in [`analog_sweep.json`](analog_sweep.json) and mapped to Lean 4 theorems in [`ANALOG_HARDWARE_READINESS_SPEC.md`](ANALOG_HARDWARE_READINESS_SPEC.md).

## 6. Unit Checks vs. Empirical Gates Ledger

### A. Deterministic Unit, Purity, Parity & Custody Checks (`unit_checks` — NOT counted as empirical gates)
- `cargo_test_release_pass`: **PASS**
- `zero_alloc_hot_loop_verified`: **PASS**
- `core_purity_and_zero_bare_asserts`: **PASS**
- `rust_vs_python_float_parity_le_1e12`: **PASS**
- `rust_vs_python_r3_vault_zero_byte_diff`: **PASS**
- `host_rss_and_resident_state_budget`: **PASS**
- `dp_wilcoxon_unit_check_verified`: **PASS**
- `analog_k_lean_factor_two_identity`: **PASS**
- `prereg_lock_custody_and_seed_disjointness`: **PASS**

### B. Strictly Falsifiable Empirical Gates (`empirical_gates`)
- `pi_a_matched_utility_speed_and_scaling`: **PASS**
- `pi_b_10k_soak_stability_and_retention`: **PASS**
- `analog_a_envelope_pass_and_honest_cliff`: **PASS**
