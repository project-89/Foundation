# Adversarial Scientific Referee Report (Round 1 — `gemini-4-neon-xhigh`)
## Audit Target: Stage S0B + Stage S1 (`d432_stage_s0b_s1_symmetric_metric_commit_slots`)

- **Repository / Worktree:** `/Users/parzival/workspace/oneirocom/project89/wt-d432-stage-s0b-s1` (strictly read-only audit; zero files modified)
- **Branch / Commits Verified:** `exp/d432-stage-s0b-s1` | Pre-fresh lock `976217720` → Sealed fresh commit `f45454f4d` (strictly additive: 6 output files, `+36,806` lines; `git status --short` clean)
- **Pre-Fresh Cryptographic Lock:** `PREREG_LOCK.json` SHA-256 `9d7fe63bd63b96edd6bcb824fc338170b5c4dca9a22465b34779dbe53c0d32da` — **`27/27` SHA-256 digests independently verified (`0` mismatches)**, `fresh_files_present_at_lock = []`, `test_parsed_at_load = false`
- **Purity & Arithmetic Audit:** **`0/18`** statistical/arithmetic discrepancies across all 6 primary Holm + 12 secondary Directional-BH contrasts (independently recomputed from raw arm values in `results_d432.json` via exact `2^20` DP Wilcoxon + numerical Student-$t$ quadrature); **`0`** forbidden imports/symbols (`scipy`/ML/autograd/`pickle`), **`0`** bare `assert`s across all 13 executed `.py` files, **`0`** explicit or disguised `argmax`/`argmin`/`argsort`/`sorted` hits in `d432_body.py`; clean fresh-subprocess `sys.modules` + `sys.setprofile` trace (`0` banned modules, `0` pickle runtime calls)
- **Live Counter-Probes Executed:** `/tmp/d432_neon_r1_probes/{01..06}_*.py` (`OMP/OPENBLAS/MKL/NUMBA/VECLIB=1`, Python 3.11.2, NumPy 2.3.5)

---

## Executive Summary

`d432` represents a major engineering and methodological step forward over `d431`: its cryptographic preregistration lock (`27/27`), statistical arithmetic (`0/18` discrepancies), zero-`scipy`/zero-`pickle`/zero-`argmax` purity, bit-exact `python3 == python3 -O` determinism, isolated empty-cache `Probe E`, and true zero-bypass `Probe A` (`body.K`-mutation drop `>= 0.2378`) are immaculate. Moreover, **Stage `S0B` (replacing `d431`'s asymmetric CC backtracking and hard gap/retry shortcuts with continuous decoupled gap decay, single-pass quadratic feedforward recall, and shared causal symmetric pullback `W = G^{-1/2}`)** yields genuine, surviving wins on `Probe A` (`D1/D2/D3`), `S1-2` tight `M = 64` (once a live-discovered `h_bar` bug is fixed), `Probe D` de-bundled primary (`S1-5`, small but genuine `20/0/0`), and `Probe E` (`S1-6`, bulletproof).

**However, live adversarial counter-experiments exposed `1 Blocking`, `5 Major`, and `4 Minor` issues that invalidate Stage `S1`'s headline Organ 1 (`I_outer (+) Q_in`) claim as framed and require substantial scope-calibration across 4 of the 6 confirmatory rungs:**

1. **`[Blocking B1]` `S1-3` (`Probe B`) + `D6/D7/D8` Oracle `commit_broadcast` Asymmetry:** `S1_Factored_Iouter_Qin` receives an exact external oracle target/distractor classifier (`commit_broadcast = 1.0` exclusively on the 4 test facts, `0.0` on all 128 distractors), whereas `S0B_NoCommit` and `S1_UnfactoredCoupled` (`M_outer = 0`) silently **ignore** `commit_broadcast` in `d432_body.py:467-471` despite the misleading comment at `d432_probes.py:899`. Giving `S0B_M12`, `S1_UnfacM24`, or `Hebbian` the exact same oracle `commit_broadcast` lets them score **`1.0000` / `1.0000` / `0.9875`** at Lag 128 (tying or beating `S1_Factored`'s `0.9875`), while removing the oracle (using `Probe D`'s own causal rarity trigger `w0 >= 2500`) collapses `S1_Factored` from **`0.9875 -> 0.6000`** (`MaxDrift = 0.6974`, barely `+2.50 pp` above unfactored `M = 24`). Worse, on real WT-2 (`Probe D`), **removing Organ 1 commit slots (`80+0` vs `56+24`) actually improves NLL and hit rate!**
2. **`[Major M1]` `S1-1` (`Probe A`) Attractor-Snapping Anchor Bypass in `full38494_mouth`:** Because `Y_out = V[r*]` snaps to a clean OOV vector (`100%` single-lit), every Top-1 OOV hit gets exact score `2.0`, making **`hitAnchorBeat == 0` on 100% of queries** and **`full38494_mouth.top1 == oov64.top1` to 6 decimal places on 20/20 seeds**. This makes `full38494_mouth` apples-to-oranges against the raw-query `Direct Oracle` (causing the failed `seed 43221` gate `0.000856 < 0.005` and allowing `S0_NoCC_90 = 0.4598` to beat the "ceiling" Oracle `0.4439` on `seed 43225`). The true 38,494-way test is `strict_vs_anchors` (`D3`, which genuinely survives `19/0/1`).
3. **`[Major M2]` `S1-2` (`Tight M = 64`) Self-Inflicted `_step_homeostatic_h_bar` Hub-Fragmentation Bug (`-7.74 pp`):** Live tracing revealed that `mean(max(0, h_act)^4)` includes the self-matching hub register (`h^4 ~ 0.885`) divided by a small early `n_in_use`, spiking `h_bar_state` up to `0.869+` early in the stream and causing `S1_Sym` to spawn `22.10` hub clones (ideal `16`) and starve `4.50` rares (`0.8937` 10-seed Top-1). Turning off `_step_homeostatic_h_bar` (`static_h_bar = 0.80`) immediately rockets `S1_Sym` to **`0.9711`** (`0.00` starved rares) and `S1_Unw` to **`0.9664`** (`0.00` starved rares), collapsing `D5`'s whitening gap by `~80%` (`+2.26 pp -> +0.47 pp`).
4. **`[Major M3]` `S1-5` (`Probe D` WT-2) `D10` Unmatched-Budget Confound (`62.9%` of Gap), Null/Negative Organ-1 Lift on Real Text, Bundled `2-Scale`/`Uni+BiCache` Tables (`87.5%–93.8%` Frozen `zero_nn`), and Stratum Regressions (`<unk>` NLL `1/0/19`, Top-1 `0/16/4`):** `D10` handicaps `S0` at `M = 64, n_steps = 45` vs `S1` at `M = 80, n_steps = 70`; matching `S0` (`M = 80, n_steps = 70`) cuts the `D10` gap by **`62.9%`**, `S0_80_70_NoCC` recovers **`97.4%`** of `S1`'s lift, and `S1_80_0_70_Sym` (NO commit slots) beats `S1_56_24_70_Sym` (`+0.002937` vs `+0.002813`).
5. **`[Major M4]` `S1-4` (`Probe C`) `L = 1` Degenerate 2-Transition Bigram Lookup vs Algebraically Zero-Ceiling Multiset Controls:** `L = 1` (`1.0000 ± 0.0000` vs `0.0000 ± 0.0000`) tests looking up `prev_token(verb)` in a 2-entry dictionary against order-invariant bag/commuting operators whose joint accuracy on `AB` vs `BA` is mathematically forced to `0.0000`. All `L >= 2` main-clause scores are `0.0000` (and `L = 8` embedded collapses to `0.0016` due to `verb_ids[lv % 4]` collision).
6. **`[Major M5]` Dead-Code Tautology (`zero_recall_retries_all_s1_bodies`) & `LEDGER.md` Closure Qualification:** `self.recall_retries` is initialized to `0` at `d432_body.py:242` and never incremented anywhere (`0 == 0` by construction); and per `LEDGER.md` §3 L93, the discrete per-trial Python scalar EMA `_step_homeostatic_h_bar` + 3-branch bank-full drive-switching control flow require qualification rather than an unqualified `"0 COMPUTED"` badge.

---

## 1. Cryptographic Lock, Purity, Arithmetic & Sanity-Gate Audit

### 1.1 Git & `PREREG_LOCK.json` Verification — **PASS (Clean)**
- `git rev-parse --short HEAD` = `f45454f4d`; `git status --short` = empty (clean).
- `git log --stat 6c80ef563..f45454f4d`:
  - Commit `976217720` adds only the 12 pre-fresh `d432` study/dev/lock files (`PREREG_LOCK.json`, 7 `.py` scripts, 4 `artifacts/*_dev.json`).
  - Commit `f45454f4d` is strictly additive (`6` fresh output files: `REPORT.md`, `audit_extract.json`, `results_d432.json`, `stage_s1_baseline_ledger.json`, `artifacts/probe_e_isolated_fresh.json`, `artifacts/py_pyo_parity.json`). Zero touches to `Foundation/` or any prior study.
- Independent SHA-256 verification across all 4 sections of `PREREG_LOCK.json`:
  - `locked_code_sha256`: `7/7` match
  - `locked_external_code_sha256`: `7/7` match
  - `locked_frozen_datasets_sha256`: `9/9` match
  - `locked_dev_artifacts_sha256`: `4/4` match
  - **Total: `27/27` match**, `PREREG_LOCK.json` digest = `9d7fe63bd63b96edd6bcb824fc338170b5c4dca9a22465b34779dbe53c0d32da`.

### 1.2 AST, Disguised `argmax` & Live `sys.modules` + `sys.setprofile` Purity — **PASS (Clean)**
- Independent AST walk over all 13 executed `.py` files (7 `d432` + 6 read-only external modules):
  - `0` banned imports (`scipy`, `torch`, `jax`, `tensorflow`, `sklearn`, `pickle`, `dill`, `shelve`, `mlx`, `autograd`, `optax`, `flax`, `numba`, `cvxpy`, etc.).
  - `0` bare `ast.Assert` statements.
  - `0` explicit or disguised `argmax`/`argmin`/`argsort`/`argpartition`/`partition`/`sorted`/`max(key=)`/`min(key=)` inside `d432_body.py`. Every `max`/`min`/`nonzero` call in `d432_body.py` was manually inspected (22 calls total: numeric clamps, `np.nonzero(lit_write)` to iterate physically lit registers, read-only diagnostics, and unit-test invariants).
- Independent fresh-subprocess runtime trace importing all 6 `d432` modules + running `verify_all_stage_s1_body_invariants()` and `eval_s16_probe_e_detached_only(43211)`:
  - `banned_sys_modules = []`, `pickle_added = []`, `traced_banned_calls = []`, `probe_e_cache_empty = True`, `probe_e_top1 = 0.895833` (exact match to pooled `results_d432.json`).

### 1.3 Independent Recomputation of All 18 Contrasts (6 Primary Holm + 12 Secondary BH-FDR) — **PASS (`0/18` Discrepancies)**
- Every contrast was recomputed directly from the raw per-arm metrics in `results_d432.json` (`per_seed`, `n = 20`, seeds `43211..43230`), with independent `2^20` DP Wilcoxon, independent Simpson-quadrature Student-$t_{0.975,19} = 2.093024054408340$ (diff `7.68e-14` vs hardcoded `2.093024054408263`), independent Holm step-down, and independent directional BH-FDR:
  - **Primary Holm (`6/6`):** `0/6` discrepancies on `mean_diff`, `sd_diff_ddof1`, 95% Student-$t$ CI, `W/T/L`, `wilcoxon_n_nz/num/den`, exact `p`, and `holm_adj_p`.
  - **Secondary BH-FDR (`12/12`):** `0/12` discrepancies on all fields including exact `bh_q`.
  - **Total arithmetic discrepancies: `0/18`.**

### 1.4 Forensic Inspection of All 21 Sanity Gates (`19/21` Passed, `2` Failed, `1` Dead-Code Tautology)
- **Failed Gate 1 — `probe_a_live_c0_not_equal_direct_oracle_gt` (`actual = 0.000856`, threshold `> 0.005`, `seed 43221`):**
  - NOT a bypass (`k_mut_mrr_diff = 0.2818` on `seed 43221`, proving live `C0` reads `body.K`). Instead, it exposes **`Major M1`**: `full38494_mouth` scores attractor-snapped `Y_out` (zero anchor beats on hits) while `Direct Oracle` scores raw noisy queries `Q` (anchors beat OOVs), allowing the two apples-to-oranges MRRs to cross (`0.393564` vs `0.394420` on `43221`).
- **Failed Gate 2 — `probe_b_initial_encoding_zero_lit_exact_zero` (`actual = 0.001736` = `2 / 11,520` facts, threshold `== 0.0`):**
  - Live forensic replay (`06_hbar_trace_and_probeb_zerolit.py`) pinpointed the exact 2 events (`Minor m2`):
    1. `seed=43218, lag=64, ti=12, arm=s0b, fact_idx=3 ('useful')`: `max_spare_h = 0.0652`, final power `max_p = 0.2429` (`0.0071` shy of `theta_lit = 0.25` at `n_steps = 90`).
    2. `seed=43220, lag=64, ti=4, arm=s1_fact, fact_idx=3 ('elements')`: `max_spare_h = 0.0588`, final power `max_p = 0.2460` (`0.0040` shy of `theta_lit = 0.25` at `n_steps = 90`; this was the queried fact and accounts for 1 of `S1_Factored`'s 2 misses at Lag 64).
  - Genuine continuous-time ODE finite-horizon tail fluctuation (`0.017%`), benign.
- **Dead-Code Tautology Detected (`Major M5`) — `zero_recall_retries_all_s1_bodies`:**
  - `self.recall_retries` is set to `0` in `LivingMindS1Body.__init__` (`d432_body.py:242`) and **never incremented anywhere in `d432_body.py`**. The gate checks `0 == 0` by construction.
- **Semi-Tautological Structural Checks:** `probe_b_outer_slot_filler_drift_exact_zero` is algebraically enforced by `lit_write = lit & write_bank_mask` (`d432_body.py:533`) when `commit_broadcast = 0.0` (a useful unit-bug guard, not a dynamical conservation law); `probe_a_anchor_drift_exact_zero` hashes read-only arrays never passed to any mutator.
- **Minor Typo (`Minor m1`):** `PREREG_LOCK.json:333` and `run_d432.py:22,344` state `"20"` gates while actually defining **21** gates.

---

## 2. `LEDGER.md` Physics-Closure Audit (`d432_body.py`)

Line-by-line inspection of every method of `LivingMindS1Body` (`d432_body.py:157-859`) and `SymmetricMetricPullback` (`d432_data.py:91-204`) against `LEDGER.md` (`PHYSICS` / `BROADCAST` / `COMPUTED`):

| Mechanism | Code Location | Audit Verdict | Forensic Notes |
|---|---|---|---|
| `_run_decoupled_gap_ode` | `d432_body.py:306-354` | **PHYSICS / BROADCAST** | Genuine continuous decoupled decay ODE (`g = -lam_gap - p - gamma_inh*inh`, `lam_gap=6.0`, `24` steps, thermal noise `sigma_gap=0.12`). Never overwrites `self.w`. Max residual power `0.0278 < 0.05 << theta_lit = 0.25`. **Closes `d431 M5 Fix 1`.** |
| `_integrate_c0_ode` & `_physical_mouth_readout` | `d432_body.py:355-435` | **PHYSICS** | Continuous Stuart–Landau + lit-only lateral inhibition + amplitude-weighted superposition. Zero `argmax`, zero index routing. |
| `query_recall` | `d432_body.py:568-648` | **PHYSICS / BROADCAST** | Genuine single-pass ODE (`0` retries in code, zero `np.std`, zero `argmax`). Local quadratic resonance power `phi(h) = max(0, h)^2` minus global 1st-moment active-population mean `mean(phi(h_act))` (`FeedforwardScreen.lean`). Note: exact `1 / N_in_use` active-count denominator is computed in Python. **Closes `d431 M5 Fix 3`.** |
| Local `C1` Hebbian trace update | `d432_body.py:546-559` | **PHYSICS** | Strictly local lit-only `T_key[r] += eta * p_r * x`, per-unit L2 norm; exact `0.0` drift on unlit registers. |
| `SymmetricMetricPullback` (`W = G^{-1/2}`) | `d432_data.py:91-204`, `284-319` | **PHYSICS / GEOMETRY (Fixed Offline Ear)** | Strictly causal: `C_freq_u, C_freq_w` and `np.linalg.eigh` are computed ONCE offline on frozen WT-2 `train` only (`test_parsed_at_load = False`, zero test/query leakage). Inside `LivingMindS1Body`, `W` is a fixed `O(r D)` linear sensory-transduction metric (`W = W^T`, `||W^2 G - I||_F = 1.74e-14`), eliminating `d431`'s 8-step speculative backtracking (`_cc_consolidate_lit_registers`). **Closes `d431 M5 Fix 4`.** (Caveat: offline `eigh` is precomputed geometry, not online oscillator dynamics.) |
| `_step_homeostatic_h_bar` | `d432_body.py:289-304`, `478-484` | **BROADCAST / Borderline COMPUTED** | Eliminates `d431`'s `O(M D^2)` matrix Frobenius norm and computes a single unaddressed scalar broadcast. **However**, per `LEDGER.md` §3 L93 (*"currently updated as scalar numbers per trial rather than continuous oscillator ODEs"*), a discrete per-trial clamped Python EMA with 5 hardcoded constants sits in the `LEDGER` §3 gray zone — AND contains a functional self-fragmentation bug (`Major M2`). |
| `present_and_learn` bank-full & novelty branch | `d432_body.py:467-533` | **BROADCAST / Minor COMPUTED Control Flow** | Two fixed anatomical masks (`fast_mask`, `outer_mask`) switched by a global scalar `commit_broadcast` (no per-register routing). However, lines `502-521` check `if np.any(spares_bank)` in Python and, when 100% full, switch the ODE drive law from linear `h` (`g = 8.0`) to quadratic `h^2` (`g = 14.0`). |

**`LEDGER` Assessment (`Major M5`):** `LivingMindS1Body` legitimately eliminates all 4 heavy `d431 M5` `COMPUTED` shortcuts (no hard `w` reset, no Frobenius matrix norm, no `np.std`/2-pass recall retry, no 8-step CC backtracking), a major advance. However, calling it unqualified **`"0 COMPUTED mechanisms"`** while retaining (i) a dead-code `recall_retries == 0` gate, (ii) a discrete per-trial clamped Python scalar EMA (`LEDGER.md` §3 L93), and (iii) a Python bank-full gain/nonlinearity switch overstates full physical closure.

---

## 3. Detailed Forensic Attacks by Rung

### 3.1 `[Major M1]` `S1-1` (`Probe A`) — Zero-Bypass Confirmed, but `full38494_mouth` Attractor-Snapping Bypasses Anchors on 100% of Hits

**What holds cleanly:**
- Zero test-word leakage into `U_dom` (`W = G^{-1/2}` built strictly on WT-2 `train`).
- Zero `C0`/`body.K` bypass: permuting `body.K` while holding `body.V` fixed collapses MRR by `min 0.237820` (`mean 0.296126`) across all 20 seeds.
- `D1` (`+0.023819`, `18/0/2`, `p = 2.67e-5`) and `D2` (`+0.029923`, `19/0/1`, `p = 2.67e-5`) cleanly isolate `W = G^{-1/2}` inside the exact same `LivingMindS1Body`.
- `D3` (`strict_vs_anchors` MRR: `0.300630` vs `S0_AsymCC` `0.236599`, `+0.064030`, `19/0/1`, `p = 3.81e-6`; also beats `S1_Unwhitened` `0.273352`) is a **true, unconfounded 38,494-way test** and genuinely confirms Stage `S0B`.

**What broke under live dissection (`02_attack_s11_s12.py`, 5 seeds including `43213`, `43221`, `43225`):**

| Seed (`nq`) | Arm | `full38494_mouth` MRR (`hit + miss`) | `oov64` MRR | `full38494` T1 / `oov64` T1 | `strict_vs_anchors` T1 / MRR | `hitAnchorBeat` |
|---|---|---:|---:|---:|---:|---:|
| `43211` (`173`) | `Oracle` (raw query) | `0.4013` | — | `0.2890 / 0.3064` | — | — |
| `43211` | `S1_Sym_90` | `0.3568` (`0.2890 + 0.0678`) | `0.3587` | **`0.2890 / 0.2890`** | `0.2717 / 0.2768` | **`0`** |
| `43211` | `S0_CC_70` / `S0_CC_90` | `0.2845` / `0.2901` | `0.2862` / `0.2916` | `0.2081` / `0.2197` | `0.1965` / `0.2081` | **`0` / `0`** |
| `43211` | `S0_NoCC_70` / `S0_NoCC_90` | `0.3430` / **`0.3631`** | `0.3451` / `0.3648` | `0.2601` / `0.2948` | `0.2486` / `0.2775` | **`0` / `0`** |
| `43212` (`212`) | `Oracle` / `S1_Sym_90` / `S0_NoCC_90` | `0.4957` / `0.4519` / **`0.4880`** | — / `0.4549` / `0.4905` | `0.4009` / `0.3443` / `0.3821` | — / `0.3408` / `0.3657` | **`0`** |
| `43213` (`118`) | `S1_Sym_90` vs `S0_CC_70` (`S1` lost!) | `0.3545` (`0.2881+0.0663`) vs `0.3555` (`0.2712+0.0844`) | `0.3626` vs `0.3634` | `0.2881` vs `0.2712` | **`0.2825`** vs `0.2528` | **`0` / `0`** |
| `43221` (`150`) | `Oracle` vs `S1_Sym_90` (**Gate Fail!**) | `0.3944` vs **`0.3936`** (`Δ = -0.000856`) | — vs `0.3973` | `0.3133` vs `0.3067` | — vs `0.3022` | **`0`** |
| `43225` (`209`) | `Oracle` / `S1_Sym_90` / `S0_CC_70` / `S0_NoCC_90` | `0.4439` / `0.4220` / `0.4392` / **`0.4598 > Oracle!`** | — / `0.4234` / `0.4418` / `0.4625` | `0.3445` / `0.3206` / `0.3636` / `0.3732` | — / `0.3011` / `0.3075` / `0.3268` | **`0`** |

Key forensic findings on `S1-1`:
1. **100% Attractor-Snapping Anchor Bypass on Top-1 Hits:** Because `s1_sym_metric_live_c0` is `100.0%` single-lit (`n_lit = 1`), any correct register selection outputs `Y_out ≈ Z_sym_in[q_oi]`, giving self-similarity `= 2.000` in `full38494_mouth` — mathematically unbeatable by any of the 38,430 frozen anchors (`hitAnchorBeat == 0` across every tested seed and `full38494_mouth.top1 == oov64.top1` to 6 decimal places on **20/20 seeds**!). Even on misses, all 64 OOV context-average vectors occupy a tight cone (`bank_pr = 3.50`), so `full38494_mouth` MRR (`0.3964`) barely differs from `oov64` MRR (`0.3991`). Comparing `full38494_mouth` against raw-query `sym_mahal_direct_oracle_ref` is invalid: on `seed 43221` this apples-to-oranges artifact tripped the anti-bypass gate (`|0.393564 - 0.394420| = 0.000856 < 0.005`), and on `seed 43225` `S0_NoCC_90` (`0.4598`) exceeded the supposed analytical ceiling (`0.4439`)!
2. **De-Bundling `S1` vs `S0` (including the `n_steps = 90` vs `70` mismatch):** Step-matching `S0_CC_90` (`mean 0.3516` across the 5 seeds) vs `S0_CC_70` (`0.3509`) shows the step mismatch did **not** drive `S1-1` (`S1_Sym_90 = 0.3958`). Removing CC from `LivingMindS0Body` (`S0_NoCC_90 = 0.4057`) actually slightly beats `S1_Sym_90` (`0.3958`), proving the `S1-1` win comes cleanly from removing asymmetric CC (plus `W = G^{-1/2}` per `D1/D2`).
3. **Why `S1-1` lost `2/20` seeds (`43213`, `43225`):** On `43213`, `S1_Sym_90` actually beat `S0_CC_70` on `oov64_T1` (`0.2881` vs `0.2712`) and `strict_vs_anchors` (`0.2825` vs `0.2528`) and lost `full38494_mouth` by `-0.0010` purely from miss-cone proximity; on `43225`, `S0`'s key repulsion (`PR = 16.53` vs `3.50`) separated a few colliding OOV cones (`0.3636` vs `0.3206`).

---

### 3.2 `[Major M2]` `S1-2` (`Tight M = 64` Hub-Hoarding Stress) — `_step_homeostatic_h_bar` Self-Fragmentation Bug Costs `-7.74 pp` and Explains `~80%` of `D5`

`S1-2` (`S1_SymMetric = 0.9121` vs `S0_AsymCC = 0.6447`, `+0.2674`, `19/1/0`) genuinely fixes `d431`'s catastrophic CC hub-hoarding collapse (`27.30` starved rares -> `4.05`). **However**, our live probe answered the exact puzzle of why `S1_SymMetric` (`0.9121`, `4.05` starved rares) still trailed `d431 D3`'s `UnregNoCC` (`0.9662`, `0` starved rares):

| 10-Seed (`43211..43220`) `S1-2` Arm (`M = 64`) | All Top-1 | Hub Recruits (Ideal `16`) | Rare Recruits (Ideal `48`) | Rares Starved | Final `h_bar` |
|---|---:|---:|---:|---:|---:|
| `S1_Sym` (default `d432` `_step_homeostatic_h_bar`) | `0.8937` | `22.10` | `41.80` | `4.50` | `0.8190` |
| `S1_Unw` (default `d432` `_step_homeostatic_h_bar`) | `0.8711` | `23.70` | `40.30` | `6.00` | `0.8374` |
| `S0_CC` (`d431` asymmetric CC) | `0.6039` | `46.30` | `17.70` | `30.00` | — |
| `S0_NoCC_PRbarOn` (`d431` `cc=False, pr_bar=True`) | `0.9414` | `18.10` | `45.60` | `1.30` | — |
| `S0_NoCC_PRbarOff` (`d431 D3` `UnregNoCC`) | `0.9688` | `15.60` | `47.30` | **`0.00`** | — |
| **`S1_Sym_staticBar080` (`d432` body, `static_h_bar = 0.80`)** | **`0.9711`** | **`15.50`** | **`47.00`** | **`0.00`** | `0.8000` |
| **`S1_Unw_staticBar080` (`d432` body, `static_h_bar = 0.80`)** | **`0.9664`** | **`15.40`** | **`46.90`** | **`0.00`** | `0.8000` |

- **Root Cause (`06_hbar_trace_and_probeb_zerolit.py`):** In `d432_body.py:478-482`, `mean(max(0, h[in_use_bank])^4)` includes the self-matching hub register (`h_self^4 ≈ 0.885`) divided by the small early `n_in_use` (`5..25`). On `seed 43211`, `h_bar_state` spikes to **`0.8693`** early in the stream (tick 22: `h_bar = 0.8678` at `n_in_use = 15`), causing jittered hub repeats (`jit = 0.25`) to fail familiarity and self-fragment into excess hub clones (`22.10` instead of `16`), starving `4.50` rares!
- **Impact on `D5`:** Fixing the `h_bar` spike (`static_h_bar = 0.80`) rescues **`+7.74 pp`** on `S1_Sym` (`0.8937 -> 0.9711`, `0.00` starved rares, beating `d431`'s `0.9688`) and **`+9.53 pp`** on `S1_Unw` (`0.8711 -> 0.9664`), shrinking the `S1_Sym vs S1_Unw` whitening gap by **`79.2%`** (`+2.26 pp -> +0.47 pp`). Thus `~80%` of `D5`'s reported `+2.87 pp` (`14/1/5`) lift was `W` partially cushioning the self-inflicted `_step_homeostatic_h_bar` spike!

---

### 3.3 `[Blocking B1]` `S1-3` (`Probe B`) & `D6/D7/D8` — Critical Oracle `commit_broadcast` Information Asymmetry & Collapse Under Causal Salience

In `d432_probes.py:899-921`, the harness feeds an **exact external oracle task-boundary label** (`commit_broadcast = 1.0` exclusively on the 4 test facts; `0.0` on all 128 distractors) with the comment `(commit_broadcast = 1.0 identically to all 3 oscillator bodies!)`. **In reality (`d432_body.py:467-471`), `S0B_NoCommit` (`M_outer = 0`) and `S1_UnfactoredCoupled` (`M_outer = 0`) completely ignore `commit_broadcast` (`use_outer` is identically `False`), and `QueryCond_Hebbian` never receives it!**

Live fairness & non-oracle counter-probes (`03_attack_s13_probe_b_fairness.py`, `n = 10` fresh seeds `43211..43220`, `160` episodes per lag):

| `Probe B` Counter-Probe Arm (`n = 10` seeds, `160` eps/lag) | Lag 64 Fact Top-1 | Lag 64 `Q_in` T1 (48-way) / Cos | Lag 128 Fact Top-1 | Lag 128 `Q_in` T1 (48-way) / Cos | Lag 128 `OutWr` | Lag 128 `MaxDrift` |
|---|---:|---:|---:|---:|---:|---:|
| `S1_Factored_OracleCB` (`12+12`, exact oracle `cb`) | `0.9750` | `0.4625 / 0.6389` | `0.9875` | `0.3500 / 0.5962` | `4.0` | `0.0000` |
| `S0B_M12_IgnoredCB` (`12`, `d432` comparator) | `0.3875` | `0.4813 / 0.6481` | `0.3937` | `0.3688 / 0.5822` | `0.0` | `0.0000` |
| `S1_UnfacM24_IgnoredCB` (`24`, `d432 D6/D7` comparator) | `0.7063` | `0.7063 / 0.7635` | `0.5750` | `0.5250 / 0.6589` | `0.0` | `0.0000` |
| **`S0B_M12_GateByOracleCB`** (same oracle `cb` write gate) | **`0.9938`** | `0.0063 / 0.1944` | **`1.0000`** | `0.0000 / 0.1616` | `0.0` | `0.0000` |
| **`S1_UnfacM24_GateByOracleCB`** (same oracle `cb` write gate) | **`0.9938`** | `0.0063 / 0.2022` | **`1.0000`** | `0.0000 / 0.1574` | `0.0` | `0.0000` |
| **`Hebbian_GateByOracleCB`** (same oracle `cb` write gate) | **`1.0000`** | `0.0063 / 0.2610` | **`0.9875`** | `0.0000 / 0.2169` | `4.0` | `0.0000` |
| **`S1_Factored_CausalRarity2500`** (`Probe D` rule `w0>=2500`!) | **`0.7250`** | `0.5375 / 0.7092` | **`0.6000`** | `0.5563 / 0.6732` | `21.8` | **`0.6974`** |
| `S1_Factored_NoisyCB_FP25` (oracle facts + `25%` filler FP) | `0.8562` | `0.5938 / 0.6883` | **`0.7000`** | `0.4938 / 0.6284` | `32.0` | **`0.6852`** |
| `S1_Factored_NoisyCB_FP10` (oracle facts + `10%` filler FP) | `0.9938` | `0.5375 / 0.6794` | `0.9563` | `0.4313 / 0.6014` | `14.8` | `0.6723` |
| `S1_Factored_NoisyCB_FP10_FN25` (`75%` fact recall + `10%` FP) | `0.8500` | `0.5250 / 0.6762` | `0.8688` | `0.4688 / 0.6241` | `14.0` | `0.6677` |

*(Note: Under `w0 >= 2500`, `53.7%` of target facts and `17.8%` of WT-2 distractors trigger `commit_broadcast = 1.0`, generating `21.8` outer writes into `M_outer = 12` slots at Lag 128.)*

**Exact Forensic Conclusion on `B1`:**
1. **Confounded Headline Metric:** `S1-3` (`+0.6375`) and `D6/D7/D8` evaluate **solely Fact Top-1** while giving **only** `S1_Factored` an active oracle target/distractor classifier. Giving `S0B_M12`, `S1_UnfacM24`, or `Hebbian` that exact same oracle signal yields **`1.0000` / `1.0000` / `0.9875`** at Lag 128!
2. **What `I_outer (+) Q_in` Actually Proves (and Does NOT Prove):** To be strictly fair, `I_outer (+) Q_in` DOES genuinely buy **simultaneous dual-bank retention** when given a low-FP (`<= ~10%`) commit signal: `S1_Factored_OracleCB` holds `0.9875` Fact Top-1 **and** `0.3500` 48-way `Q_in` Top-1 (`0.5962` cos) simultaneously (and `0.9563` + `0.4313` at `FP = 10%`), whereas a single-bank global write gate blinds `Q_in` (`0.0000` Top-1). **However**, without an oracle target tag — under `Probe D`'s own causal rarity rule `w0 >= 2500` — `S1_Factored` collapses to **`0.6000`** at Lag 128 (`MaxDrift = 0.6974`), only `+2.50 pp` above unfactored `M = 24` (`0.5750`), and at `L = 64` only `+1.87 pp` (`0.7250` vs `0.7063`). Stage `S1` has **NOT** solved endogenous long-lag commit gating; it has built a clean conditional dual-bank storage substrate that still requires an exogenous or low-FP commit detector (and whose `Probe B` contrasts must be re-scoped as a dual-task conditional test or re-run with matched endogenous salience).

---

### 3.4 `[Major M4]` `S1-4` (`Probe C`) — `L = 1` Primary Contrast Is a Trivial 2-Entry Backward-Bigram Lookup vs Algebraically Zero-Ceiling Comparators

- At `L = 1` (`d432_probes.py:1130-1204`), `seq_1 = [A, verb, B]` stores just 2 transitions `(verb -> A)` and `(B -> verb)` in a `48`-register bank; querying `verb` retrieves `A` (`1.0000 ± 0.0000`, zero variance across 20 seeds).
- Both comparators (`Commuting_Abelian` and `S1_SymmetricBag`) compute **order-invariant multiset functions** of `{A, verb, B}`, so `f(seq_1) == f(seq_2)` identically and `minimal_pair_joint_acc` is **algebraically forced to `0.0000`** (`+1.0000 ± 0.0000`, `p = 1.91e-6`).
- At every genuinely compositional depth (`L = 2, 3, 4, 8`), `S1_DirectedBody` scores **`0.0000` main-clause joint AND `0.0000` single-role accuracy** (strictly worse than bag/Abelian `0.2680` at `L = 2`, because querying `verb_0` deterministically returns the wrong immediately-preceding embedded object `ents[2L-1]`). And the drop in `emb_lv1` from `1.0000` (`L = 2..4`) to `0.0016` (`L = 8`) is simply a `verb_ids[lv % 4]` vocabulary wrap-around collision (`lv = 1` overwritten by `lv = 5`).
- `REPORT.md:90` honestly acknowledges the `L >= 2` floor for Stage `S2` (`WIRE`), which is good hygiene — but elevating a trivial 2-entry bigram lookup vs an algebraically zero-ceiling control to 1 of 6 primary Holm rungs inflates the `6/6` confirmatory score.

---

### 3.5 `[Major M3]` `S1-5` (`Probe D` Real WT-2, 6th Sequential Look) — De-Bundled Primary Is Genuine but Tiny (`-0.49` PPL, `12.3%` Firing, `<unk>` / Top-1 Regressions); `D10` Is `62.9%` Budget-Confounded & Organ 1 Hurts on Real Text

**Hyperparameter Causality Check — PASS:** `PREREG_LOCK.json` (`test_parsed_at_load = false`) and `artifacts/results_dev.json` (`21/21` dev gates, `S1-5` dev mean `+0.002227` `4/0/0` vs fresh `+0.002483` `20/0/0`) confirm zero WT-2 `test` peeking during calibration (while WT-2 `test` itself is transparently on its 6th sequential look).

**Full 6-Stratum × 4-Metric Audit (`results_d432.json`, `231,404` WT-2 `test` continuations):**
- **Actual Firing Rate:** `S1` queries `109,127 / 231,404` tokens (`47.16%`, content words `100 <= wc < V_in`) and lights on **`28,430` tokens (`12.29%` of all tokens**, `26.05%` of queried; `7,040` outer + `21,392` fast, `2` dual-lit). `S0` lights on `12,197` (`5.27%` of all tokens).
- **`S1_LiveOsc_Mix` vs `NoOsc_FrozenZeroNN_Mix`:**
  - **Genuine NLL & MRR wins:** `all` NLL `+0.002459` TW (`5.291487 -> 5.289028`, PPL `198.64 -> 198.15`, `20/0/0`, `p = 1.91e-6`), `in_vocab` NLL `+0.002591` (`20/0/0`), `repeat_c_gt_0` NLL `+0.002249` (`20/0/0`), **`novel_in_vocab_content` NLL `+0.003450` (`20/0/0`)** & MRR `+0.000022` (`19/0/1`, `p = 4.60e-4`), `all` MRR `+0.000021` (`15/0/5`, `p = 5.34e-3`), `all` Top-5 `+0.000034` (`9/7/4`, `p = 3.27e-2`).
  - **Real Regressions:** **`unk_target` NLL significantly regresses `1/0/19` (`p = 3.81e-6`) vs `NoOsc` (`3.558164 -> 3.558417`) and `0/0/20` (`p = 1.91e-6`) vs `S0`** (because `S1` only writes in-vocab targets `wn < V_in`, pulling probability mass off `<unk>` whenever lit). **`all`, `in_vocab`, and `repeat_c_gt_0` Top-1 all slightly regress (`0/16/4`, `p = 0.125` — ZERO winning chunks out of 20!).**

**Live Parameter-Matched & De-Bundled Ablation (`05_attack_probe_d_matched.py`, 5 fresh chunks `43211..43215` = `64,974` tokens):**

| `Probe D` Ablation Arm (`64,974` WT-2 `test` tokens) | TW NLL | PPL | Gain vs `NoOsc` | Hit Rate | Forensic Finding |
|---|---:|---:|---:|---:|---|
| `no_osc_mix` | `5.233283` | `187.407` | `+0.000000` | `0.0000` | De-bundled baseline |
| `s1_56_24_70_sym` (`d432` `S1`, `M=56+24, steps=70`) | `5.230470` | `186.881` | `+0.002813` | `0.2814` | Full Stage `S1` |
| **`s1_80_0_70_sym`** (`M=80+0, steps=70`, **NO `I_outer`!**) | **`5.230346`** | **`186.858`** | **`+0.002937`** | **`0.2901`** | **NO commit slots BEATS `S1 (56+24)`!** |
| `s1_56_24_70_unw` (`M=56+24, steps=70`, **NO `W`!**) | `5.230506` | `186.887` | `+0.002778` | `0.2685` | `W = G^{-1/2}` adds only `+0.000035` NLL |
| `s1_64_0_45_sym` (`M=64+0, steps=45`, matched to `S0`!) | `5.231356` | `187.046` | `+0.001927` | `0.1699` | Budget/steps explain `62%` of `S1` vs `S0` |
| `s0_64_45_cc` (`d432` handicapped `S0` in `D10`!) | `5.231894` | `187.147` | `+0.001389` | `0.1084` | Handicapped `D10` comparator (`-0.001424`) |
| **`s0_80_70_cc`** (matched `M=80, steps=70` `S0`!) | **`5.230999`** | **`186.980`** | **`+0.002284`** | **`0.2122`** | **Matching budget cuts `D10` gap by `62.9%`!** |
| **`s0_80_70_nocc`** (matched `M=80, steps=70`, `cc=False`) | **`5.230543`** | **`186.894`** | **`+0.002740`** | **`0.2569`** | **Recovers `97.4%` of `S1` (zero `W`, zero `I_outer`)!** |

**De-Bundling the `REPORT.md` Table 5.5 Auxiliary Cache Arms (`64,974` tokens):**
- `val_2scale` (`186.27`) -> `no_osc_2scale` (`183.00`, **`87.5%`** frozen `zero_nn`: `+0.017723` NLL) -> `s1_2scale` (`182.53`, **`12.5%`** live `S1` osc: `+0.002543` NLL).
- `val_bicache` (`148.56`) -> `no_osc_bicache` (`144.42`, **`93.8%`** frozen `zero_nn`: `+0.028234` NLL) -> `s1_bicache` (`144.15`, **`6.2%`** live `S1` osc: `+0.001867` NLL, `-0.27` PPL).
- Presenting `s1_live_osc_2scale_mix` and `s1_live_osc_uni_plus_bicache_mix` in `REPORT.md` without `no_osc_2scale` and `no_osc_bicache` rows repeats `d431`'s bundling pitfall on those two rows, even though `S1-5` primary itself is properly de-bundled.

---

### 3.6 `S1-6` (`Probe E` Detached Core & `45°` Stress) — **PASS (Bulletproof Survivor)**
- Isolated fresh subprocess (`seed 43211`) independently verified `_FROZEN_EAR_MOUTH_CACHE == {}` (`True`), `top1 = 0.895833` bit-exact match to pooled `results_d432.json`, `r3_diff = 0.0`, 1-bit SHA-256 tamper rejection `True`, `100.0%` single-lit.
- Across all 20 seeds: Detached `0.919010` vs `NoLatInh 0.121615` (`+0.797396`, `20/0/0`, `p = 1.91e-6`); Core `45°` (`sigma = 1.0`) `0.982986` vs `NoLatInh 0.070833` (`+0.912153`, `20/0/0`, `p = 1.91e-6`), sitting cleanly `-0.010069` below `ComputedArgmax_Oracle` (`0.993056`, range `[-0.0243, +0.0104]`).
- Minor note (`Minor m3`): Detached `Set A` (`0.904167`) trails `Set B` (`0.918229`) by `-1.41 pp` after sequential `Set B` training.

---

## 4. Classified Findings Ledger

### Blocking (`1`)
- **`B1` — `S1-3` (`Probe B`) + `D6/D7/D8` Oracle `commit_broadcast` Information Asymmetry:** Only `S1_Factored_Iouter_Qin` acts on the exact external oracle target/distractor `commit_broadcast`; comparators (`M_outer = 0` and `Hebbian`) silently ignore it. Giving them the exact same oracle signal yields `1.0000` / `1.0000` / `0.9875` at Lag 128 (tying/beating `S1_Factored`'s `0.9875`), while removing the oracle via `Probe D`'s own causal rarity rule (`w0 >= 2500`) collapses `S1_Factored` to `0.6000` (`MaxDrift = 0.6974`, only `+2.50 pp` over unfactored `M = 24`). Combined with `I_outer (+) Q_in` underperforming unfactored `M = 80` on real WT-2 (`Probe D`), Stage `S1`'s Organ 1 commit-slot claim is **blocked** from closure until re-tested on a matched dual-task `(I_outer, Q_in)` objective AND/OR with an endogenous/causal low-FP commit mechanism.

### Major (`5`)
- **`M1` — `S1-1` (`Probe A`) `full38494_mouth` Attractor-Snapping Anchor Bypass:** `hitAnchorBeat == 0` on 100% of Top-1 hits (`full38494_mouth.top1 == oov64.top1` on 20/20 seeds), making `full38494_mouth` apples-to-oranges against raw-query `Direct Oracle` (causing the failed `seed 43221` gate `0.000856` and allowing `S0_NoCC_90 > Oracle` on `seed 43225`). Promote `strict_vs_anchors` (`D3`, genuinely `19/0/1`) to the canonical 38,494-way metric.
- **`M2` — `S1-2` (`Tight M = 64`) `_step_homeostatic_h_bar` Self-Fragmentation Defect (`-7.74 pp`):** Including self-matching hub drive `h_self^4 / n_in_use` spikes `h_bar_state` up to `0.869+` early in the stream, causing `22.10` hub recruits and `4.50` starved rares (`0.8937` 10-seed Top-1). `static_h_bar = 0.80` jumps `S1_Sym` to `0.9711` and `S1_Unw` to `0.9664` (`0.00` starved rares), collapsing `D5`'s claimed whitening lift by `~80%`. Fix `h_bar` to exclude self-match or use background/off-peak overlap.
- **`M3` — `S1-5` (`Probe D`) `D10` Budget Confound (`62.9%` of Gap), Null/Negative Organ-1 Lift on WT-2, Bundled `2-Scale`/`Uni+BiCache` Rows, and `<unk>`/`Top-1` Regressions:** Matching `S0` to `M = 80, steps = 70` eliminates `62.9%` of `D10`; `S0_80_70_NoCC` recovers `97.4%` of `S1`; removing `I_outer` (`80+0`) beats `56+24` (`+0.002937` vs `+0.002813`); `2-scale` and `Uni+BiCache` tables omit `no_osc` controls (`87.5%–93.8%` frozen `zero_nn`); and `S1-5` regresses `<unk>` NLL `1/0/19` (`p = 3.81e-6`) and Top-1 `0/16/4`.
- **`M4` — `S1-4` (`Probe C`) `L = 1` Trivial 2-Transition Bigram vs Algebraically Zero-Ceiling Controls:** `1.0000 ± 0.0000` vs `0.0000 ± 0.0000` tests a 2-entry `prev_token(verb)` lookup against order-invariant multiset controls mathematically locked at `0.0000`; all `L >= 2` main-clause scores are `0.0000`.
- **`M5` — Dead-Code `zero_recall_retries_all_s1_bodies` Gate & Qualified `LEDGER` Closure:** `self.recall_retries` is never incremented (`0 == 0` tautology), and per `LEDGER.md` §3 L93 the discrete per-trial Python scalar EMA `_step_homeostatic_h_bar` + Python bank-full gain/nonlinearity switch should be transparently qualified rather than badged `"0 COMPUTED"`.

### Minor (`4`)
- **`m1`:** `PREREG_LOCK.json:333` & `run_d432.py:22,344` describe `"20"` sanity gates when `21` exist.
- **`m2`:** Failed gate `probe_b_initial_encoding_zero_lit_exact_zero` (`2 / 11,520`) is a benign `0.017%` finite-horizon spare-recruitment tail miss (`max_p = 0.2429 / 0.2460` vs `theta_lit = 0.25` at `n_steps = 90`).
- **`m3`:** `Probe E` detached `Set A` (`0.9042`) shows a minor `-1.41 pp` recency/interference dip vs `Set B` (`0.9182`), and Core `45°` sits `-1.01 pp` below the computed-argmax oracle (`0.9830` vs `0.9931`).
- **`m4`:** `Probe A` overrides `h_bar_max` (`0.92 -> 0.96`) for its tight OOV cone, and `Probe B` shows `~1.25%` sensitivity to `query_recall` RNG streams (`task-46`).

---

## Final Verdict

**Summary Scorecard:** Stage **`S0B`** (LEDGER-hardened single-pass body + causal symmetric pullback `W = G^{-1/2}` + zero-bypass `Probe A` `strict_vs_anchors` + `Probe E` + narrow de-bundled `Probe D` lift) is **largely earned pending `M1/M2/M5` fixes**, whereas Stage **`S1`** (Organ 1 `I_outer (+) Q_in` commit slots breaking the lag-128 wall) is **blocked (`B1`)** by oracle `commit_broadcast` asymmetry and zero/negative benefit on real WT-2 text.

VERDICT: MAJOR_ISSUES (1 Blocking, 5 Major, 4 Minor)
