# Stage S13 (`d449_pi_rust_core_and_analog_readiness`) — Superseding Dual-Family Adversarial Audit Addendum

> **AUTHORITY & IMMUTABILITY NOTICE:**
> This read-only addendum **supersedes** the confirmatory headline claims (`PI-A`, `PI-B`, `ANALOG-A` `3/3 PASS`) of [`REPORT.md`](REPORT.md) while keeping ALL `23/23` files sealed in [`PREREG_LOCK.json`](PREREG_LOCK.json) (Commit 1 `1e126b63b`) and all `9` frozen JSON/receipt files from Commit 2 (`8acb0b424`) **100% unmodified (`verified = true`, `23/23 ALL MATCH`)**. (The unlocked specification [`ANALOG_HARDWARE_READINESS_SPEC.md`](ANALOG_HARDWARE_READINESS_SPEC.md) has been revised directly to adopt every R1 correction below.)
>
> **DUAL-FAMILY R1 VERDICTS ARCHIVED VERBATIM:**
> - **Independent Claude Opus 5.5 (`claude-opus-5-5[1m] --effort xhigh`) R1 Audit** ([`reviews/OPUS_5_5_R1_REVIEW.md`](reviews/OPUS_5_5_R1_REVIEW.md)): **`REJECT` (`PI-A` & `PI-B` as sealed; `2` Blockers, `5` Majors, `7` Minors)** — explicitly marking **Rust Core + Parity** as `APPROVE_WITH_SCOPING (M5)` and **`ANALOG-A` + Spec** as `APPROVE_WITH_SCOPING (after M2–M4 revisions)`.
> - **Independent Cold-Start Live-Probing Gemini Neon (`xhigh`) R1 Audit** ([`reviews/NEON_XHIGH_R1_REVIEW.md`](reviews/NEON_XHIGH_R1_REVIEW.md)): **`MAJOR_REVISIONS` (`2` Blockers, `2` Majors, `4` Minors)** — explicitly marking **Rust Core + Parity + Vault + Custody** as `PASS (Strong)`.
>
> **SUPERSEDING SCOPED DISPOSITION (PENDING OPUS 5.5 R2 VERIFICATION):**
> - **`PI-A` Digital Speedup Claim:** **WITHDRAWN / REJECTED (`0` credit)** — `B1` adopted in full.
> - **`PI-B` Continual-Learning Claim:** **WITHDRAWN / REJECTED (`0` credit)** — `B2` adopted in full; reclassified strictly as a **10,000-tick numerical-stability & `.r3` serialization soak**.
> - **`ANALOG-A` Confirmatory Superiority Credit:** **WITHDRAWN (`0` confirmatory Wilcoxon credit)** — reclassified strictly as **mixed-signal Kuramoto EP emulation characterization** with `M2` caveats disclosed.
> - **RETAINED & VERIFIED ENGINEERING / SPECIFICATION DELIVERABLES (`PI-1` Edge Core Parity & Feasibility + Revised `ANALOG` Spec):** Standalone `0`-external-crate pure-Rust Living Mind core (`living_mind_pi_rs/`), `<= 6.44e-15` Python-vs-Rust float parity across 4 seeds, independent `Q = I` `0`-byte `.r3` binary vault SHA-256 parity + dense `SO(64)` `PayloadFiber` invariance, `10,000`-tick numerical-stability soak, verified `25/25` Lean-4-to-silicon declaration mapping, and corrected [`ANALOG_HARDWARE_READINESS_SPEC.md`](ANALOG_HARDWARE_READINESS_SPEC.md).

---

## 1. Full Adoption of Both Blockers (`B1`, `B2` — Zero Confirmatory Credit Retained)

### 1.1 Blocker `B1` (`PI-A` Speedup Claim — WITHDRAWN)
Both independent referees proved via live compiled-Rust probes in the exact same `--release` binary that the reported `2.16× / 1.72×` speedup over `OptimizedCpuEbm` came from artificial handicaps in `OptimizedCpuEbm` (`step_eta = 0.50`, `s_0 = 0`, unused dense `W_sym` matvec, redundant 10th pass):
- Changing ONLY `step_eta = 0.50 -> 1.0` on the exact same `OptimizedCpuEbm` struct collapses speedup to **`1.05×` (`M = 64`)** and reverses it to **`0.84×` (`M = 192`, `LivingMindCore` slower!)**.
- Against a standard compiled-Rust **Ramsauer Modern Hopfield / one-shot softmax readout** (`2.70–2.77 µs` at `M = 64`, `7.85 µs` at `M = 192`, matched `1.0000` recall, smaller RAM `67.8 KB` vs `77.5 KB`), 22-step continuous RK4 `LivingMindCore` (`19.11–20.66 µs` at `M = 64`, `54.86 µs` at `M = 192`) is **`~7×` SLOWER on digital CPU**!
- Furthermore, on random-key recall, only `7–36 / 256` queries have `> 1` non-zero drive (`h_bar = 0.15` picks the winner without needing 22-step ODE competition).
- **Adopted Conclusion:** Digital CPU latency/EDP superiority (`PI-A` / `PI-3`) is **completely withdrawn (`0` credit)**. Simulating 28 continuous RK4 ODE steps on a digital CPU naturally costs `~7×` more FLOPs than 1-step digital softmax; the engineering receipt retained is strictly **absolute edge feasibility** (`19.11 µs/tick` / `52.3k ticks/sec` on Apple Silicon M-series, `75.7–222.7 KB` resident core state, `2.47 MB` peak RSS, `0` heap allocs in recall/wire hot loops).

### 1.2 Blocker `B2` (`PI-B` Continual-Learning Claim — WITHDRAWN)
Both independent referees proved via live ablations that `PI-B`'s `1.0000` vs `0.4275` (`+0.5725`) retention gap came from an **oracle stage-onset `commit_broadcast = 1.0` slot-allocation schedule** (`5 * 3 = 15 <= m_outer = 16` pre-sized write-protected slots) combined with a handicapped `MatchedSmallRecurrent` baseline (no slot/replay buffer, per-step `weight_decay = 0.0005`, `W_hy` update ordering bug, omitted `0.65` in `dtanh`):
- Turning `C1` EP + `C4` homeostat + `C3` vault **all OFF** leaves `LivingMindCore` at **`1.000` on all 5 stages** (and `ep_net` is disconnected from recall evaluation, scoring `[-0.030, 0.370, 0.313, 0.214, 0.151]`).
- Removing the oracle commit gate drops `LivingMindCore` to **`0.000` on all 5 stages**; adding a 6th stage (`18 > 16`) immediately overwrites Stage 0 (`0.333`); and giving a plain 16-slot softmax KV ring or `OptimizedCpuEbm` the exact same 15 oracle slots yields **`1.000` on all 5 stages**.
- **Adopted Conclusion:** Continual-learning credit for `PI-B` is **completely withdrawn (`0` credit)**. `PI-B` is strictly reclassified as a **10,000-tick numerical-stability & serialization soak** (`0` NaN/Inf, bounded oscillator amplitude `<= 1.18`, bounded Gershgorin `<= 0.77`, bounded `h_bar <= 0.155`, `5/5` `.r3` vault round-trips per seed), explicitly noting that `7/8` (`87.5%`) of soak ticks are lightweight filler steps (`step_context_token`, no RK4 settle) so the `142,855 ticks/sec` soak figure is a mixed-workload rate, NOT pure RK4 recall throughput (`52,346 ticks/sec`), and that the soak harness itself allocates temporary vectors outside the zero-alloc hot loops (`main.rs:601-603, 631-632`).

---

## 2. Full Adoption of All Majors (`Opus M1–M5` & `Neon M1–M2`) and Minors

1. **`Opus M1` (Non-Falsifiable Gate Components):** Explicitly acknowledge that `max_outer_filler_drift == 0.0` holds by address exclusion (`I_outer` not written on filler ticks), `memory_leak_bytes == 0` checks preallocated `Vec` capacity sums (not allocator high-water mark, while the soak loop allocates), and `edp_ratio == speedup^2` (`max diff = 2.3e-6`) is redundant with speedup. All three are withdrawn as independent empirical gates.
2. **`Opus M2` & `Neon M2` (`ANALOG-A` Confounds & `ANALOG-2` Scope):**
   - `ANALOG-A` confirmatory Wilcoxon credit is **withdrawn** (`DriftOnly` is a random unit-vector baseline `~sqrt(2/(pi E))`, never binding vs the `4-bit` cliff, making `ANALOG-A` a monotone `10-bit > 4-bit` sweep check).
   - `root_id` in `evaluate_hardware_point` (`analog_emu.rs:337-341`) is confounded by direct output-node cue pinning (`K = 0` uncoupled array achieves `80/80 = 1.0000` with the same cue); removed from engineering pass claims in [`ANALOG_HARDWARE_READINESS_SPEC.md`](ANALOG_HARDWARE_READINESS_SPEC.md).
   - `ANALOG-2` (`0.3260 -> 0.0302` vs fixed `0.3261`) is an emulated 2-pattern, 4-output toy run at `mismatch = 0.0` (though Opus verified anti-EP diverges to `~1.95` and random-sign degrades to `0.42–0.54`, and Neon verified injecting `2%` 80/20 static mismatch still converges `0.0411` vs `0.3255` on `20/20` fresh seeds).
3. **`Opus M3` & `Neon M1` (Spec Overclaims & `1,024×` Walden FoM Error — FIXED in `ANALOG_HARDWARE_READINESS_SPEC.md`):**
   - Fixed the `2^10 = 1,024×` Walden FoM omission (`50–250 pJ` corrected to **`51.2–256 nJ` per settle phase** for off-correlator 10-bit ADC readout, cleanly separated from on-die analog cosine correlation `~50–190 pJ` without per-step 10-bit ADCs!).
   - Removed the false `"1/β ... directly observed in analog_sweep.json"` claim (`β = 0.35` was fixed in `analog_sweep.json`; `1/β` scaling is from `NudgeNoise.lean`, not swept here).
   - Removed the `~10^5×` mixed-platform energy advantage claim.
   - Explicitly stated that `analog_emu.rs` models a **phase-only pairwise Kuramoto array ($K_{ij}$)**, whereas `LivingMindCore` (`src/core.rs`) uses **mean-field hollow lateral inhibition (no $K_{ij}$)**, so `ANALOG` does not claim silicon readiness for the digital mean-field PI core.
4. **`Opus M4` (Mixed-Platform TDP Projection):** Withdrawn completely! `47.8–152.9 µJ/tick` multiplied Apple Silicon M-series latency by Pi 4/5 TDP watts (`2.5–8.0 W`), understating true Cortex-A72 Pi energy by the single-thread speed gap. Only measured host Apple Silicon latency/RSS are retained; true Pi watts remain **HARDWARE-FRONTIER OPEN (`PI-3`)**.
5. **`Opus M5` (Rotated R3 Byte-Diff Wording — Corrected):**
   - The **independent `0`-byte Rust-vs-Python `.r3` binary vault test** is the unrotated (`Q = I`) encode (`7,336 B`, identical SHA-256 across all 4 tested seeds `44911, 44917, 44930, 44999`).
   - The rotated `r3_vault_diff_bytes == 0` check decoded Rust's rotated bytes in Python and re-encoded the same floats; when Python independently computes its own `Q @ x` float64 matrix multiplication, IEEE-754 rounding differs by `<= 8.3e-17` across `580/896` floats (`625/7,336` raw bytes differ, as expected for non-identical matmul summation orders).
6. **Minors (`Opus m1–m7` & `Neon m1–m4`):** Explicitly noted: `q_rot` is a dense composed Givens+Householder `SO(64)` matrix (`||Q-I||_F ~ 11.1–11.5`, `orth < 4e-15`, `det = 1`), NOT Haar-uniform; `zero_alloc_hot_loop_verified` duplicated `cargo_test_release_pass` in `unit_checks` (`8` distinct checks, not `9`), and zero-alloc coverage applies strictly to `LivingMindCore::recall_tick`, `GaugeWire`, `OptimizedCpuEbm`, and `MatchedSmallRecurrent` (excluding `learning.rs`, `analog_emu.rs`, and the `main.rs` soak harness); `K_Lean = K_runtime/2` was checked only on symmetric `k_rt`; `analog_sweep.json` is single-seed (`4–8` trials/point); `core.rs` uses continuous thresholds (`h_bar`, `theta_lit`) with `0` `argmax`/`sort` tokens; and `PROTOCOL.md` timestamped 3m46s after final code freeze (weakening temporal preregistration separation, though `23/23` lock custody held strictly before fresh execution).

---

## 3. What Cleanly Survives Dual-Family Live Verification (Retained Scoped Scope)

1. **Zero-Dependency Standalone Pure-Rust Edge Core (`living_mind_pi_rs/`):** `0` external crates (`std`-only), `599,632 B` (`585.6 KB`) release binary, `16/16` `cargo test --release` pass (`0` warnings, incl. NIST SHA-256 & `tests/zero_alloc.rs`), `0` `argmax`/`sort`/`partial_cmp` in `src/core.rs`, `19.11 µs/tick` (`M = 64`) / `54.86 µs/tick` (`M = 192`) on Apple Silicon ARM64, `2.47 MB` peak RSS, `75.7 KB` (`M=64`) / `222.7 KB` (`M=192`) resident state.
2. **Tight Python-vs-Rust Numerical Parity & Vault Serialization:** `overall_max_abs_diff <= 6.44e-15` across 4 independent fresh seeds (`44911, 44917, 44930, 44999`) covering all 6 core mechanisms (`C0` settle, `I_outer`, `SO(64)` wire, centered `C1` EP, Gershgorin cap, `DampedSafeBgHbar`), independent `Q = I` `0`-byte `.r3` SHA-256 vault identity, and `100%` `PayloadFiber` discrete-ID preservation under dense `SO(64)` transport (`||Q - I||_F > 11.0`).
3. **10,000-Tick Numerical Stability & Vault Serialization Soak:** `0` NaN/Inf, bounded amplitudes (`<= 1.18`), bounded Gershgorin row-L1 (`<= 0.77`), bounded `h_bar` (`<= 0.155`), `5/5` SHA-256 `.r3` round-trips per seed across `n = 20` seeds.
4. **Verified Lean-4-to-Silicon Mapping & Corrected Mixed-Signal Kuramoto EP Hardware Spec:** All `25/25` cited Lean 4 declarations across `9` modules verified `0 sorry`, exact `K_Lean = K_runtime/2`, corrected `1,024×` Walden FoM energy budget separating off-correlator ADC (`51–256 nJ`) from on-die analog correlation (`50–190 pJ`), Kuramoto EP emulation showing `cos >= 0.996` at `10-bit / sigma_th = 0.005 / 2%` mismatch, and explicit **HARDWARE-FRONTIER OPEN** labeling for `PI-2/3` and `ANALOG-1..3`.

---

## 4. Verbatim Audit Archive & Lock Verification

- Claude Opus 5.5 R1 review: [`reviews/OPUS_5_5_R1_REVIEW.md`](reviews/OPUS_5_5_R1_REVIEW.md)
- Cold-Start Neon xhigh R1 review: [`reviews/NEON_XHIGH_R1_REVIEW.md`](reviews/NEON_XHIGH_R1_REVIEW.md)
- Pre-fresh lock verification after adding this addendum, reviews, and revised spec: **`23/23 ALL MATCH` (`verified = true`, zero edits to any locked file)**.
