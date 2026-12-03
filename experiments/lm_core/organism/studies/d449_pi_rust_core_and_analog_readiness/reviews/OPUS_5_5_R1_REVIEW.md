## Verdict: **REJECT** (PI-A and PI-B as sealed). Counts: **2 Blockers / 5 Majors / 7 Minors**

The engineering is real: the zero-dependency crate builds, tests pass, Python/Rust float parity holds, and the custody chain is clean. But the two headline contrasts don't measure what they claim. The 2.16× "physics advantage" comes from a slow comparator. The 1.0000 retention comes from an oracle write schedule. Neither can be fixed under the current lock; both need a new preregistration with fair comparators. On current evidence PI-A would reverse.

| Rung | Assessment |
|---|---|
| Rust core + parity | APPROVE_WITH_SCOPING (one wording fix, M5) |
| PI-A | REJECT (B1) |
| PI-B | REJECT as continual learning (B2); survives only as a numerical-stability soak |
| ANALOG-A + spec | APPROVE_WITH_SCOPING after spec revisions (M2–M4) |

File paths below are relative to the study directory. All probes ran in `/tmp/d449_opus_probe/` against a copy of the crate.

### Verified live (holds)
- **Custody:** `--verify-lock` gives 23/23. Commit 2 (`8acb0b4`) is 10 new files only (`A` ×10); no locked file was touched. `Cargo.toml` has no dependencies and `Cargo.lock` lists only the crate itself.
- **Build:** `cargo test --release --target-dir /tmp/...` passes 16/16 with 0 warnings, including `tests/zero_alloc.rs`.
- **Float parity on independent seed 44930:** max diff is 2.9e-15 across all 19 fields covering the 6 mechanisms.
- **Rotation is genuinely dense:** ‖Q−I‖_F = 11.3, 97% of off-diagonal entries exceed 1e-3, orthogonality error 6.7e-16, det = 1.0. The fiber IDs survive.
- **Statistics reproduce independently:** p = 2/1,048,576 = 1.907e-6, Holm-adjusted 5.72e-6, CIs identical for all three contrasts.
- **The LM bench runs the full settle:** 6-step gap plus 22-step RK4 (`core.rs:471,520`; the bench doesn't override the defaults). Both engines use the same f64, D, M, binary and zero-allocation loops.
- **Lean citations:** all 25 declarations exist. `toKuramotoMatrix = energyCoupling / 2` (`Foundation/Rung0_Substrate/EngineRuntimeBridge.lean:92-93`), and the bridge theorem requires `s.Reciprocal` (`:108-111`).

### Blockers

**B1: The PI-A speedup comes from the comparator, not the physics.**
- `OptimizedCpuEbm` starts from s=0 (`baselines.rs:146`).
- It uses η=0.5 gradient steps, averaging 9 steps.
- Every step includes a dense D×D `W_sym` matvec (`:191-198`) that contributes nothing to this task.

Live probe, same binary and queries; every engine scores 100% recall:

| Engine (M=64) | seed 44930 µs | seed 44911 µs | LM time ÷ engine time |
|---|---|---|---|
| LivingMindCore (22-step RK4) | 20.66 | 20.07 | 1.0× |
| OptimizedCpuEbm as shipped | 45.91 | 43.67 | 0.45× |
| Same energy, no `W_sym`, start at q̂ | 22.86 | 21.82 | ~0.9× |
| One-shot softmax readout (β=14, no iterations) | 2.77 | 2.72 | **7.4×** |
| LM's own drive rule without the ODE | 1.91 | 1.83 | **10.8×** |

The ODE isn't load-bearing either. Only 7–36 of 256 queries ever have more than one nonzero drive. The h̄=0.15 threshold (`core.rs:487-490`) picks the winner, not the RK4 competition. M=192 shows the same pattern (one-shot softmax is 7.3–9.9× faster than the LM). The accurate statement is: **LM is about 7× slower than a standard modern-Hopfield readout at matched accuracy.**

**B2: PI-B's 1.0000 retention is an oracle slot-allocation schedule.**
- Anchors are written with `commit_broadcast=1.0` (`main.rs:579-588`) into a ring of 16 (`core.rs:678-680`).
- The schedule is sized to fit: `main.rs:540` reads `// 5 * 3 = 15 <= M_outer = 16!`.
- Filler tokens never touch the protected slots (`core.rs:681-689`).

Probe (the as-shipped run reproduces the receipts exactly):

| Variant | LM per-stage accuracy |
|---|---|
| C1 EP + C4 homeostat + C3 vault all off | **1.000** on every stage (these mechanisms are decorative for retention) |
| 4 anchors/stage (20 > 16 slots) | stage 0 = 0.000, mean 0.80 |
| No oracle commit gate | **0.000 on every stage** |
| Plain 16-slot softmax key-value ring, same commit events | 1.000 on every stage |

The baseline is also handicapped. `MatchedSmallRecurrent` has no memory or replay, and its per-step weight decay erases old stages. Setting `weight_decay=0` alone lifts it from 0.347/0.380 to 0.587/0.637 (seeds 44911/44930). The obvious matched comparator, the key-value store already in the binary, was left out.

### Majors
- **M1: Gate components that can't fail.** `max_outer_filler_drift == 0.0` holds because those addresses are never written. `memory_leak_bytes == 0` sums capacities of preallocated Vecs that never resize (`main.rs:566,691`). Meanwhile the soak harness allocates every tick (`main.rs:601-603,631-632`). The EDP ratio is just speedup² (`main.rs:447`; max |edp − s²| = 2.3e-6), so the 2.25/1.95 thresholds are already implied by the 1.5/1.4 speedup gates.
- **M2: The ANALOG-A contrast is largely built in.** "DriftOnly" (`analog_emu.rs:389-407`) is `(cos(Δ+ε₁) − cos(Δ+ε₂))/(2β)` with independent noise. That is a random vector, so its |cos| is set by dimension alone: about √(2/πE) ≈ 0.029 at N=100 versus 0.027 observed. It is never the binding term (max drift 0.073 < min cliff 0.398). So ANALOG-A reduces to "10-bit beats 4-bit", two author-chosen points on a monotone sweep. The root-ID agreement is mostly fixed by the cue design (`:336-341`).
- **M3: Spec overclaims.**
  - (a) "1/β … directly observed in `analog_sweep.json`" (`ANALOG_HARDWARE_READINESS_SPEC.md:30`) is false. β is hard-coded at 0.35 (`analog_emu.rs:296`) and the sweep has no β axis. The β∈[0.25,0.45] requirement therefore has no empirical basis here.
  - (b) "~10⁵× energy advantage" (`:125`) compares a projected N=100 oscillator settle against a Pi-TDP figure for a different system, which is itself about 7× slower than one-shot softmax.
  - (c) The emulator is a phase-only Kuramoto network with pairwise K_ij. The PI core has no K_ij at all (mean-field inhibition, `core.rs:254-288`). ANALOG therefore says nothing about hardware readiness of the PI core.
- **M4: The TDP projection mixes platforms.** It computes `µJ = P_Pi × latency_on_Apple_Silicon` (`main.rs:441-444`; confirmed as exactly 5× the median µs for every seed). A Pi 4's Cortex-A72 is several times slower per thread, so these figures understate Pi energy by roughly that factor. Affects `REPORT.md:17,41` and the spec at `:124`.
- **M5: The "rotated R3 0-byte diff" is circular.** Python decodes Rust's rotated bytes and re-encodes the same floats (`d449_py_ref.py:780-783`). When Python encodes **its own** rotation instead: 625 of 7,336 bytes differ, the SHA doesn't match, and 580 of 896 floats are not bit-identical (max difference 8.3e-17). Only the Q=I vault is an independent byte test. `REPORT.md:15` needs rewording.

### Minors
1. "Haar SO(64)" is really 3 Givens sweeps plus 5 Householder reflections, which is not Haar-distributed. The invariance holds for any Q by construction, because `transport_under_so_d` simply copies the fiber over (`vault.rs:212-238`).
2. `zero_alloc_hot_loop_verified` is the same boolean as `cargo_test_release_pass` (`run_d449.py:578-579`), so it is counted twice in 9/9. Zero-allocation coverage also excludes the EP path (`learning.rs:391-409`) and the analog settle (`analog_emu.rs:243`).
3. The K_Lean = K/2 check runs only on symmetric `k_rt` (`analog_emu.rs:316`), where the result is exactly 0.0. It is never run on the non-reciprocal `k_phys`, where the Lean `Reciprocal` hypothesis fails.
4. Spec sweep verdicts rest on 1 seed and 4–8 trials per point (`main.rs:819`). The "8-bit minimum viable" row has N=16 at 0.957.
5. ANALOG-2 is genuine EP (anti-EP raises the loss to about 1.95; random-sign updates end at 0.42–0.54, worse than no learning). But it is a 2-pattern, 4-output toy with about 750 couplings, and "beats fixed null" is the weakest null available.
6. `PROTOCOL.md` (07:47:16) was written after the code froze (07:43:30), and dev-to-lock took 5 seconds. This doesn't breach the protocol, but it weakens the preregistration claim.
7. The purity scan is lexical: `core.rs` has 0 forbidden tokens, but selection still happens through hard thresholds (`core.rs:487-490,711`). Python uses `sorted` only for vault page ordering (`d449_py_ref.py:485,786`), which mirrors the Rust code and is fine.

### What survives with scoping
- **Rust core:** a zero-dependency, 586 KB binary with zero-allocation recall, 19 µs per tick on Apple M-series, 100% recall on a random-key task, and ≤1e-12 float parity with Python.
- **PI-B:** a 10,000-tick numerical-stability soak with no NaN/Inf and bounded amplitude and h̄. It is not evidence of continual learning.
- **ANALOG:** in emulation, the Kuramoto EP contrast stays at cos ≥ 0.99 under 10-bit DAC/ADC, σ=0.005 noise and 2% mismatch, and EP learning survives quantization on a toy task.
- **Open hardware items:** PI-2/3 and ANALOG-1..3 are honestly labelled as open.

**Housekeeping:** my probe left one git-ignored file in the study directory: `__pycache__/d449_py_ref.cpython-311.pyc` (07:58). `git status` stays clean and the lock still verifies 23/23. I stayed read-only, so remove it with `rm -rf <study_dir>/__pycache__`. I couldn't write the plan file because no Write tool was available in this session.
