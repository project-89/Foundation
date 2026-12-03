# `Neon xhigh` Hostile Live-Probing Forensic Audit — Stage S13 (`d449_pi_rust_core_and_analog_readiness`)

- **VERDICT:** **`MAJOR_REVISIONS`**
- **Counts:** **`2` Blockers / `2` Majors / `4` Minors**
- **Worktree Hygiene:** Strictly read-only audit verified (`git status --short` empty; all Cargo builds/probes isolated to `/tmp/d449_neon_target` and `/tmp/d449_neon_probe`).

---

## Executive Summary & Per-Rung Scoping Assessment

| Rung / Artifact | Audit Verdict | Assessment |
|---|---|---|
| **Rust Core (`living_mind_pi_rs/`), Parity, Vault & Custody** | **PASS (Strong)** | Standalone 0-external-crate Rust (`599,632 B`), `16/16` release tests (`0` warnings), `0` hot-loop heap allocs, `0` `argmax`/`sort`/`partial_cmp` in `src/core.rs`, `23/23` `PREREG_LOCK.json` match, live parity `<= 6.44e-15` across 3 independent fresh seeds (`44930`, `44917`, `44999`) + `0`-byte `.r3` diff + non-trivial `SO(64)` (`||Q-I||_F ~ 11.1–11.5`), exact `2^20` DP Wilcoxon + Holm `m=3` verified. |
| **`PI-A` (`LivingMindCore` vs `OptimizedCpuEbm`)** | **FAIL — BLOCKER (`B1`)** | `LivingMindCore` genuinely runs full 6-step RK4 gap + 22-step RK4 `C0` settle (`19.21 us` @ `M=64`, `54.98 us` @ `M=192`), **but** its `2.16x / 1.72x` speedup is an artifact of an artificially handicapped `OptimizedCpuEbm` (`step_eta = 0.50`, `s_0 = 0`, redundant dense `W_sym`, redundant 10th pass -> `9.00` steps always). Changing ONLY `step_eta = 0.50 -> 1.0` on the **exact same struct/energy** collapses speedup to **`1.05x` (`M=64`)** and reverses it to **`0.84x` (`M=192`)**. A fair compiled-Rust **Ramsauer Modern Hopfield EBM** is **`7.12x` (1-step) / `3.64x` (2-step) / `2.46x` (3-step) FASTER** than `LivingMindCore` at matched `1.0000` recall and smaller RAM (`67.8 KB` vs `77.5 KB`). |
| **`PI-B` (10,000-Tick 5-Stage Continual Soak)** | **FAIL — BLOCKER (`B2`)** | Numerical/memory stability & `0.0` `I_outer` drift under 8,750 filler ticks are genuine, **but** the `1.0000` vs `0.4275` (`+0.5725`) continual-learning victory is **100% caused by an oracle stage-onset `commit_broadcast = 1.0`** copying exact noiseless ground-truth anchors into 15 pre-sized slots (`5*3 = 15 <= m_outer = 16`). `C1` EP (`ep_net`) is **completely disconnected** from evaluation (`ep_net` actual cosines `[-0.030, 0.370, 0.313, 0.214, 0.151]`); deleting `C1`+`C4` leaves `LivingMindCore` at `1.0000`; removing oracle `commit_broadcast` drops it to **`0.0000`**; giving `OptimizedCpuEbm` the exact same 15 oracle slots yields **`1.0000`**. |
| **`ANALOG-A`, `ANALOG-2` & Hardware Spec** | **REVISE — MAJORS (`M1`, `M2`)** | All 9 cited Lean 4 files & 25 declarations exist in `Foundation/Rung0_Substrate/` with `0` `sorry`/`axiom`; `K_Lean = K_runtime/2` is exact; all 75 `analog_sweep.json` cells match Tables 3.1–3.4; hardware-honesty framing (`PI-2/3`, `ANALOG-1..3` open) is disciplined; and `ANALOG-2` quantized EP survives even when `2%` 80/20 mismatch is injected (`20/20` seeds, `0.0411` vs `0.3255`). **However:** (1) `ANALOG_HARDWARE_READINESS_SPEC.md:118-125` drops the `2^10 = 1,024` Walden FoM factor (`50–250 pJ` should be **`51.2–256 nJ`** per phase — a **`1,024x`** error invalidating the `~0.1–0.44 nJ` total and `~10^5x` headline comparison); (2) `ANALOG-A`'s `root_id` metric is confounded by direct output pinning (`K=0` uncoupled array achieves **`80/80 = 1.0000`** with the same cue!), the primary contrast compares a small vs 20x larger ODE perturbation, and `ANALOG-2` omits static fabrication mismatch (`mismatch = 0.0`) and held-out test cues. |

---

## Verified Strengths (Live Probe Receipts)

1. **Custody, Lock & Build:**
   - `git log -n 3 --stat`: Clean 2-commit custody (`1e126b63` Commit 1 lock -> `8acb0b42` Commit 2 sealed fresh outputs; `git status --short` clean).
   - `run_d449.py --verify-lock`: `"verified": true, "n_verified": 23, "n_total": 23, "mismatches": []`, `lock_sha256 = a8ceb85abc70461c5a07f49646221c30bb8b3cd6002012fc5baf14bd9a4bf7b3`.
   - `Cargo.toml` / `Cargo.lock`: Strictly `0` external crates (`std`-only).
   - `cargo test --release --target-dir /tmp/d449_neon_target`: `15` unit tests + `1` integration test (`tests/zero_alloc.rs`, `0` heap allocs) = `16 passed; 0 failed; 0 warnings`. Fresh `/tmp` release binary size = `599,632 B` (matches worktree binary byte-count; worktree binary SHA-256 matches `audit_extract.json`).
   - Purity scan: `0` occurrences of `argmax`/`sort`/`partial_cmp`/`max_by`/`min_by` in `living_mind_pi_rs/src/core.rs` (`sort_by` appears only in `main.rs:427-429` for latency percentiles and `sort_by_key` in `vault.rs:246` for canonical `page_id` ordering). `0` bare `assert`s and `0` forbidden linalg/index-selection calls in Python modules.
2. **Live Independent Parity (`<= 1e-12`) & Vault on 3 Independent Fresh Seeds:**
   - **Seed `44930`:** `overall_max_abs_diff = 2.887e-15` (all 19 mechanisms `<= 2.89e-15`), `py_max_outer_filler_drift = 0.0`, `r3_vault_diff_bytes = 0` (`7,336 B`, SHA `f44eb9d0...`), `r3_unrot_independent_diff_bytes = 0` (SHA `1a36be73...`), `r3_vault_discrete_fiber_exact = true`. Verified `q_rot`: `orth_err = 3.546e-15`, `det = +1.000000000000006`, `||Q - I||_F = 11.0796`.
   - **Seed `44917`:** `overall_max_abs_diff = 6.439e-15`, `r3_vault_diff_bytes = 0`, `r3_unrot_independent_diff_bytes = 0`, `q_rot`: `orth_err = 3.543e-15`, `det = +1.000000000000000`, `||Q - I||_F = 11.4824`.
   - **Seed `44999`:** `overall_max_abs_diff = 2.665e-15`, `r3_vault_diff_bytes = 0`, `r3_unrot_independent_diff_bytes = 0`, `q_rot`: `orth_err = 3.277e-15`, `det = +0.999999999999993`, `||Q - I||_F = 11.3496`.
3. **Lean 4 Grounding & Statistical Verification:**
   - All 9 cited modules (`StuartLandauReciprocalCLR.lean`, `EngineRuntimeBridge.lean`, `UnifiedOrganIntegrationAndGroundingLaws.lean`, `NudgeNoise.lean`, `RaceNoise.lean`, `FiniteNoisyOscillatorThermodynamics.lean`, `LearningMouthAndAdaptiveHaltingLaws.lean`, `EquivarianceBlindSpotAndHomeostaticTailStability.lean`, `CalibratedDeviceLearningBridge.lean`) and all **25 cited declarations** verified present with **0 `sorry`** and **0 custom `axiom`s**.
   - Exact `EngineRuntimeBridge.lean:92-125` (`toKuramotoMatrix`, `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad`) and `StuartLandauReciprocalCLR.lean:560` (`fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad`) match `K_Lean = K_runtime / 2` in `analog_emu.rs:104-125` and the symmetric bond EP update sign/factor in `analog_emu.rs:530-531`.
   - Independent recomputation from `results_d449.json` raw `per_seed_*` reproduces exact `2^20` DP Wilcoxon (`2/1048576 = 1.9073486328125e-06`), Holm `m=3` (`5.7220458984375e-06`), means, SDs, and Student-$t$ 95% CIs identically on all 3 contrasts.

---

## Blockers (`2`)

### **Blocker B1 (`PI-A` Fairness Failure): `OptimizedCpuEbm` Is Artificially Handicapped (`src/baselines.rs:48-53, 100-127, 146, 155-263`)**
- **Mechanism of Handicap:**
  1. `LivingMindCore::recall_tick` (`src/core.rs:465-542`) projects `keys @ q` **once** (`O(MD)`), runs 6 RK4 gap steps + 22 RK4 hollow `C0` settle steps purely in `M`-oscillator space (zero `D`-matvecs, zero `exp()` calls, `~133K` FLOPs at `M=64`), and reads out `vals^T @ power` **once** (`O(MD)`).
  2. By contrast, `OptimizedCpuEbm::recall_tick` (`src/baselines.rs:132-263`) initializes `s_state = 0.0` (`line 146`), uses an over-damped Euler step `step_eta = 0.50` against `alpha_quad = 1.0` (`lines 49, 51`), computes a redundant dense `D x D` matvec `w_sym @ s_state` (`lines 191-198`, where `w_sym = (0.15/M) P_K^T P_K` adds ~0.0023 perturbation and is unnecessary for `1.0000` recall), wastes Step 0 running `M` dot products + `M` `exp(0.0)` + `D x D` matvec on `s = 0`, contracts geometrically at `0.5^t` so `delta_sq < 1e-4` triggers at **literally `9.000` steps on every query of all 20 seeds at both `M=64` and `M=192`**, and then executes a redundant **10th** `M x D` dot-product + `M`-`exp()` readout pass (`lines 222-261`).
- **Live Probe Proof (Isolated `--release` ABBA benchmark, `n = 5` fresh seeds `44911..44915`, exact `f64`, zero-alloc, same `sigma = 0.45` recall task):**
  - **`M = 64, D = 64`:**
    - `LivingMindCore` (as-is, 22 RK4 + 6 gap): **`19.21 us`** | `acc = 1.0000` | `77,536 B`
    - `OptimizedCpuEbm` (as-is, `eta = 0.5`, `s_0 = 0`, `9.00` steps): **`41.71 us`** | `acc = 1.0000` | `LM speedup = 2.17x` (`102,192 B`)
    - `OptimizedCpuEbm` (**EXACT same struct/energy/`s_0=0`/`W_sym`, ONLY `step_eta = 1.0`** = exact MM/CCCP step for `alpha = 1.0`): **`20.11 us`** (`4.00` steps) | `acc = 1.0000` | **`LM speedup = 1.05x`** *(FAILS `>= 1.50x` gate!)*
    - `ModernHopfieldEbm` (standard Ramsauer 2020 factored CCCP, `s_0 = q_norm`, `67,760 B`):
      - 1-step: **`2.70 us`** | `acc = 1.0000` | **`LivingMindCore` is `7.12x SLOWER`**
      - 2-step: **`5.28 us`** | `acc = 1.0000` | **`LivingMindCore` is `3.64x SLOWER`**
      - 3-step: **`7.82 us`** | `acc = 1.0000` | **`LivingMindCore` is `2.46x SLOWER`**
  - **`M = 192, D = 64`:**
    - `LivingMindCore` (as-is): **`54.98 us`** | `acc = 1.0000` | `228,064 B`
    - `OptimizedCpuEbm` (as-is, `eta = 0.5`, `s_0 = 0`, `9.00` steps): **`94.70 us`** | `acc = 1.0000` | `LM speedup = 1.72x`
    - `OptimizedCpuEbm` (**ONLY `step_eta = 1.0`**): **`46.35 us`** (`4.00` steps) | `acc = 1.0000` | **`LM speedup = 0.84x` (`LivingMindCore` is SLOWER!)**
    - `ModernHopfieldEbm` (Ramsauer 2020, `200,880 B`):
      - 1-step: **`7.85 us`** (**`7.00x` faster**) | 2-step: **`15.52 us`** (**`3.54x` faster**) | 3-step: **`23.24 us`** (**`2.37x` faster**), all `acc = 1.0000`.

### **Blocker B2 (`PI-B` Fairness Failure): Oracle Stage-Onset `I_outer` Slot Shortcut + Disconnected `C1` EP (`src/main.rs:540, 577-629, 699-725`)**
- **Mechanism of Shortcut:**
  - At every stage onset (`main.rs:577-588`), the harness hands `LivingMindCore` the **exact noiseless ground-truth `(stage_keys[stage][a], stage_vals[stage][a])`** with an **oracle `commit_broadcast = 1.0`**, copying them verbatim into `15` dedicated write-protected slots (`5 * 3 = 15 <= m_outer = 16`, never touched by filler ticks where harness forces `commit_broadcast = 0.0`).
  - Meanwhile, `MatchedSmallRecurrent` (`main.rs:626-628`) NEVER receives noiseless anchors, NEVER receives the oracle commit signal, has NO slot/replay buffer, and applies `weight_decay = 0.0005` (`baselines.rs:300, 369`) on every step — while `OptimizedCpuEbm` is omitted from `PI-B` altogether.
  - Furthermore, the `C1` EP network (`ep_net`, `main.rs:610-624`) is **completely disconnected from the evaluated recall readout (`main.rs:699-725`)**.
- **Live Probe Proof (Seed `44911` controlled ablations):**
  - `LivingMindCore` **WITHOUT `C1` EP AND WITHOUT `C4` homeostat** (oracle slots only): **`[1.0, 1.0, 1.0, 1.0, 1.0]`** (`1.0000`!)
  - `LivingMindCore` **WITHOUT oracle `commit_broadcast = 1.0`** (streaming into `Q_in`): **`[0.0, 0.0, 0.0, 0.0, 0.0]`** (`0.0000`!)
  - **`OptimizedCpuEbm` given the EXACT SAME 15 oracle slots + 48 filler slots:** **`[1.0, 1.0, 1.0, 1.0, 1.0]`** (`1.0000`!)
  - **Disconnected `C1` `ep_net` actual stage mean cosines (stages 0..4):** **`[-0.0301, 0.3703, 0.3133, 0.2140, 0.1514]`** (forgets Stage 0 completely!)
  - `LivingMindCore` with **6 stages (`18` anchors `> m_outer = 16`)**: **`[0.3333, 1.0, 1.0, 1.0, 1.0, 1.0]`** (immediate FIFO ring overwrite of Stage 0).

---

## Majors (`2`)

### **Major M1 (`ANALOG_HARDWARE_READINESS_SPEC.md:118-125`): `1,024x` Walden FoM Error in Mixed-Signal Transduction Energy Budget**
- Line 118 reports 10-bit ADC readout energy for `N = 100` oscillators x `25` averaging samples as `~50–250 pJ (20–100 fJ/conv-step × N × 25 avg)`.
- **Error:** Walden FoM ($\text{FoM}_W = E_{\text{conv}} / 2^{\text{ENOB}}$) is energy **per quantization step**, not per conversion. At 10-bit resolution (`2^10 = 1,024` steps), `20–100 fJ/conv-step` is **`20.5–102.4 pJ` per single conversion**, so `100 × 25 = 2,500` conversions cost **`51.2–256 nJ`** per settle phase (`102–512 nJ` for `+β` and `-β`) — **`1,024x` higher** than the listed `50–250 pJ`.

### **Major M2 (`src/analog_emu.rs:337-341, 389-408, 443-550` & `run_d449.py:451-454`): `ANALOG-A` Output-Pinning `root_id` Confound, Near-Tautological Primary Contrast, & Missing Mismatch in `ANALOG-2`**
- **`root_identity_agreement` confound (`analog_emu.rs:337-341`):** `evaluate_hardware_point` directly pins the target output oscillator `winner_k` toward `0.0` (`cue_strength = 0.45`) and rivals toward `1.3–1.9 rad` (`cue_strength = 0.25`). Even an uncoupled oscillator array (`K = 0`) receiving that same cue achieves `root_id == winner_k` on **`80/80` (`1.0000`)** trials.
- **Primary contrast tautology risk (`run_d449.py:451-454`):** Comparing `10-bit / 0.005 / 2%` vs `4-bit / 0.10 / 10%` against the unperturbed exact same ODE is largely monotonicity of a Lipschitz ODE.
- **`ANALOG-2` scope gap (`analog_emu.rs:443-550`):** `run_analog_on_device_learning` sets `mismatch = 0.0` and trains/evaluates on the same 2 fixed noiseless cues from fixed `phi0 = 0.2`. *(Positive live-probe finding: injecting `2%` static 80/20 reciprocal/non-reciprocal mismatch into `ANALOG-2` still converges and beats fixed-coupling null on **`20/20` fresh seeds**, `ep_loss = 0.0411` vs `fixed = 0.3255`.)*

---

## Minors (`4`)

- **m1 (`PROTOCOL.md:37-45` vs `run_d449.py:577-594`, `REPORT.md:3`):** `PROTOCOL.md` lists 8 `unit_checks`, whereas `run_d449.py` / `REPORT.md` / `audit_extract.json` emit `9/9`; `zero_alloc_hot_loop_verified` aliases `cargo_test["clean"]`.
- **m2 (`REPORT.md:45` vs `src/main.rs:595`):** Soak throughput `142,855 ticks/sec` (`7.0 us/tick`) omits that `7/8` (`87.5%`) of soak ticks are lightweight filler steps (no RK4 settle).
- **m3 (`src/baselines.rs:365-383`, `src/main.rs:321-329`):** `MatchedSmallRecurrent::train_step` mutates `W_hy` before back-projecting `dh` and omits `0.65` in `dtanh`.
- **m4 (`src/analog_emu.rs:243`):** `vec![0.0; n]` allocates inside `settle_phase_array` (outside `tests/zero_alloc.rs`), and `analog_emu.rs` integrates phase-only Kuramoto Euler-Maruyama rather than full complex-amplitude Stuart-Landau ODEs.
