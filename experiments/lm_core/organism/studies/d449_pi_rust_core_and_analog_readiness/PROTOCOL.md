# Stage S13 (`d449_pi_rust_core_and_analog_readiness`) — Pre-Registered Protocol

## 1. Scope, Objectives & Brutal Hardware Honesty
Stage S13 (`d449`) delivers two hardware-readiness milestones grounded in the verified `Foundation` Lean 4 theorems:
1. **`PI` (#17 — Pure-Rust Living Mind Core & Edge Resource Evaluation):**
   - A standalone, **zero-external-crate** (`std`-only, offline-compilable on macOS ARM64 & Raspberry Pi ARM64 Linux) pure-Rust crate `living_mind_pi_rs/` implementing all 6 core Living Mind mechanisms:
     1. Continuous-time reciprocal `BODY` (#2) RK4 Stuart-Landau + hollow (`j != i`) lateral-inhibition `C0` settle + `I_outer ⊕ Q_in` commit slots (`RETENTION` #6) + continuous decoupled `RestingGap` ODE (`src/core.rs`, strictly zero `argmax` / `sort` / `partial_cmp` / heap allocations in hot loops);
     2. Isometric Non-Abelian `SO(64)` Gauge Wire (`WIRE` #9: Givens + Householder + parity bit `O(D) -> SO(64)`, `diag(I_16, Q_in)`, reversible cyclic depth push/pop `R_push` / `R_push^T`, `src/wire.rs`);
     3. Centered Two-Phase `C1` Equilibrium Propagation (`LEARNING` #3) with hard Global Invariant #2 scheduler enforcement (`Err(SchedulerViolation)` if `C2` overlay or `C4` homeostat active) + Wave 23 Thm 1 Local Per-Row Gershgorin Cap (`MOUTH` #8) + Wave 18 `DampedSafeBgHbar` smooth `C^1` Michaelis-Menten homeostat (`HOMEOSTAT` #13, `src/learning.rs`);
     4. Haar-invariant `PayloadFiber` Binary `R3` Vault (`ARCHIVE` #12, Wave 22 Thm 1: strict $V_{\text{geom}} \oplus \Sigma_{\text{inv}}$ separation, canonical `LMPI_R3\0` little-endian binary envelope, embedded pure-Rust FIPS 180-4 SHA-256, `src/vault.rs`);
     5. Fair compiled-Rust comparators in the **exact same `--release` binary** (`OptimizedCpuEbm` dense symmetric + prototype iterative EBM with adaptive early stopping, `MatchedSmallRecurrent` gated tanh recurrent network, and `NoLearningBaseline`, `src/baselines.rs`);
     6. Mixed-signal `ANALOG` (#18) hardware emulator (`src/analog_emu.rs`).
2. **`ANALOG` (#18 — Mixed-Signal Hardware Readiness & Thermal/Quantization Stability):**
   - Mixed-signal reciprocal oscillator array emulation ($N \in \{16, 32, 100\}$) enforcing the exact `Foundation` Lean 4 factor-two coupling convention `K_Lean = K_runtime / 2` (`StuartLandauReciprocalCLR.lean`, `EngineRuntimeBridge.lean`) and sweeping DAC coupling bit-depth (`4..16` bits), ADC phase readout bit-depth (`4..16` bits), thermal Langevin phase noise (`0.0..0.10` rad/$\sqrt{\text{dt}}$), and static fabrication mismatch (`0%..10%`, 80% reciprocal + 20% non-reciprocal).
   - Detailed `ANALOG_HARDWARE_READINESS_SPEC.md` mapping verified Lean 4 theorems to physical CMOS/oscillator requirements.

### Explicit Hardware-Honesty Boundary (NEVER Over-Claimed!)
- **Measured on Host (Apple Silicon ARM64 macOS):** `cargo test --release`, zero-allocation hot-loop proof (`CountingAlloc`), Rust-vs-Python `<= 1e-12` float parity & `0`-byte `.r3` vault parity, real host wall-clock latency (`us/tick`, median/p95, `ticks/sec`) via interleaved `ABBA` timing, compiled binary size, resident core state bytes, `/usr/bin/time -l` peak RSS bytes, `10,000`-tick continual soak stability/retention, and numerical mixed-signal emulation (`ANALOG-A`).
- **TDP-Bracket Projections (Clearly Labeled as Projections):** `uJ/tick` energy figures at `[2.5 W, 5.0 W, 8.0 W]` (Raspberry Pi 4 idle/full & Pi 5 full TDP brackets) derived from host ARM64 latency.
- **Explicitly Remaining HARDWARE-FRONTIER OPEN:**
  - `PI-2` physical 24-hour wall-clock run on physical Raspberry Pi hardware;
  - `PI-3` physical inline power-meter (e.g. INA219) watt measurement on Raspberry Pi;
  - `ANALOG-1..3` physical CMOS / coupled-oscillator bench fabrication and silicon tape-out verification.

---

## 2. Two-Commit Custody & Seed Disjointness
- **Dev Pilot Seeds (`n = 5`):** `[44901, 44902, 44903, 44904, 44905]` (used exclusively prior to locking).
- **Fresh Confirmatory Seeds (`n = 20`):** `44911..44930` (strictly disjoint from dev seeds; zero fresh files exist at Commit 1 lock time).
- **Commit 1 (Pre-Fresh Custody Lock):** Locks SHA-256 digests of all `.rs`, `Cargo.toml`, `.py`, `PROTOCOL.md`, and dev pilot receipts in `PREREG_LOCK.json`.
- **Commit 2 (Sealed Fresh Evaluation):** Verifies `PREREG_LOCK.json` `100% ALL MATCH` (zero edits to any locked file) and commits fresh confirmatory outputs (`results_d449.json`, `audit_extract.json`, `analog_sweep.json`, receipts, `REPORT.md`, `ANALOG_HARDWARE_READINESS_SPEC.md`).

---

## 3. Strictly Separated Unit Checks vs. Empirical Confirmatory Gates

### A. Deterministic Unit, Algebraic, Parity, Purity & Custody Checks (`unit_checks` — NOT counted as empirical gates!)
1. `cargo_test_release_pass`: `cargo test --release` passes 100% with 0 compiler warnings (including NIST FIPS 180-4 SHA-256 vectors, `SO(64)` orth/det/Noether `< 1e-13`, non-zero commutator, scheduler hard-off rejection, Haar `SO(64)` `PayloadFiber` invariance vs bit-packed mutant destruction, exact `0.0` `I_outer` filler drift, `K_Lean = K_runtime/2 < 1e-13`, Gershgorin cap, `DampedSafeBgHbar` upper safety).
2. `zero_alloc_hot_loop_verified`: Custom counting `GlobalAlloc` integration test (`tests/zero_alloc.rs`) proves `0` heap allocations inside hot loops.
3. `core_purity_and_zero_bare_asserts`: Static scan verifies `0` occurrences of `argmax`, `sort`, `partial_cmp`, `max_by`, `min_by` in `living_mind_pi_rs/src/core.rs`; `0` forbidden linalg/index-selection calls in `d449_py_ref.py` core dynamics; `0` bare `assert` statements across executed Python modules (`d449_py_ref.py`, `run_d449.py`, `test_d449.py`).
4. `rust_vs_python_float_parity_le_1e12`: `max_abs_diff <= 1e-12` across all 6 mechanisms between compiled Rust and Python reference.
5. `rust_vs_python_r3_vault_zero_byte_diff`: Exact `0`-byte diff and identical SHA-256 on both rotated round-trip AND independent unrotated (`Q = I`) `.r3` vaults.
6. `host_rss_and_resident_state_budget`: `/usr/bin/time -l` measured peak RSS `< 32 MB` (`< 1%` of 4 GB Pi 4 RAM) AND resident `LivingMindCore` state `< 600 KB` at `M = 192, D = 64`.
7. `dp_wilcoxon_unit_check_verified`: Exact `2^m` DP Wilcoxon signed-rank test matches exhaustive brute-force enumeration (`512` subsets on tied + zero sample).
8. `prereg_lock_custody_and_seed_disjointness`: `DEV_SEEDS ∩ FRESH_SEEDS == ∅` and `PREREG_LOCK.json` `100% ALL MATCH`.

### B. Primary Confirmatory Contrasts (`n = 20` fresh seeds `44911..44930`, Exact `2^20` DP Wilcoxon + Holm-Bonferroni `m = 3`, `alpha = 0.05`)
1. **`PI-A` (`PI_A_RustLivingMind_vs_RustOptimizedEbm_LatencyAdvantage_M64`):**
   - Paired difference `ebm_median_us - lm_median_us` (`> 0` favors `LivingMindCore`, both compiled `--release` in the same binary, exact `f64`, `D = 64, M = 64`, zero-alloc hot loops, interleaved `ABBA` timing, matched recall utility) + `M = 192` scaling check & Energy-Delay Product (`EDP`) ratio.
2. **`PI-B` (`PI_B_RustLivingMind_vs_BestBaseline_10kSoak_MeanAcc`):**
   - Paired difference `lm_mean_acc - max(rec_mean_acc, nolearn_mean_acc)` (`> 0` favors `LivingMindCore`) across a `10,000`-tick 5-stage non-stationary continual-learning soak (with periodic `C3` `.r3` vault reload, `C4` `DampedSafeBgHbar`, `C1` EP + Gershgorin cap; fair task-gated training for `MatchedSmallRecurrent`).
3. **`ANALOG-A` (`ANALOG_A_Envelope10Bit_vs_WorstControlOrCliff_ContrastCos`):**
   - Paired difference `env_mean_cos - max(drift_mean_cos, cliff_mean_cos)` (`> 0` favors the `10-bit DAC/ADC, sigma_th = 0.005, mismatch = 2%` operating envelope over both `DriftOnly` control and the `4-bit, sigma_th = 0.10, mismatch = 10%` degraded cliff, averaged across `N = 32` and `N = 100` random reciprocal arrays).

### C. Strictly Falsifiable Empirical Gates (`empirical_gates` — `3/3`, ZERO Analytic Tautologies!)
1. `pi_a_matched_utility_speed_and_scaling`:
   - `mean(lm_recall_acc_m64) >= 0.95`, `mean(ebm_recall_acc_m64) >= 0.95`, `mean(lm_recall_acc_m64) >= mean(ebm_recall_acc_m64) - 0.02`,
   - `mean(speedup_m64) >= 1.50` AND `mean(speedup_m192) >= 1.40` (with `mean(edp_ratio_m64) >= 2.25` and `mean(edp_ratio_m192) >= 1.95`), AND Holm-adjusted `p < 0.05`.
2. `pi_b_10k_soak_stability_and_retention`:
   - Across `n = 20` 10,000-tick soaks: `mean(lm_mean_acc) >= 0.90`, `mean(lm_hmean_acc) >= 0.85`, `mean(lm_mean_acc - max(rec, nl)) >= 0.25`, `total_nan_inf == 0`, `max_outer_filler_drift == 0.0`, `all_vault_roundtrips_ok == True`, `max_memory_leak_bytes == 0`, AND Holm-adjusted `p < 0.05`.
3. `analog_a_envelope_pass_and_honest_cliff`:
   - Across `n = 20` fresh random device/task realizations:
     - Operating envelope passes (`mean(n32_env_cos) >= 0.99`, `mean(n100_env_cos) >= 0.99`, `mean(n32_env_root_id) >= 0.95`, `mean(n100_env_root_id) >= 0.95`),
     - `DriftOnly` fails (`mean(drift_mean_cos) < 0.20`),
     - Degraded `4-bit / high-noise / 10% mismatch` cliff honestly fails (`mean(cliff_mean_cos) < 0.85`),
     - On-device `N = 100` quantized EP learning beats fixed-coupling null on `>= 18/20` seeds, AND Holm-adjusted `p < 0.05`.
