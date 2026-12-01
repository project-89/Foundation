# Adversarial Scientific Referee Audit — Round 1 (`gemini-4-neon-xhigh`)

**Target Study:** Stage S0 (`d431_stage_s0_coherence_capital_body`)  
**Audited Commit:** `83d4de988` (pre-fresh lock commit `6e6a454d3`)  
**Study Directory:** `/Users/parzival/workspace/oneirocom/project89/wt-d431-stage-s0-body/experiments/lm_core/organism/studies/d431_stage_s0_coherence_capital_body/`  
**Audit Method:** Full line-by-line inspection of all 7 `d431` `.py` modules + `LEDGER.md` + `PREREG_LOCK.json` + `REPORT.md` + 5 independent single-threaded live forensic Python probes against the frozen code and raw `results_d431.json`.  
**Severity Rubric:**
- **BLOCKING:** A claim-vs-mechanism failure that invalidates a primary confirmatory claim as framed and blocks sealing Stage S0 without a superseding calibration addendum and/or pre-`S1` remediation.
- **MAJOR:** Severe attribution confound, control bundling, regime reversal, `LEDGER` closure gap, or permanent-benchmark miscalibration requiring explicit quantitative calibration before advancing to Stage `S1`.
- **MINOR:** Code/gate/docstring defect or secondary nuance that does not overturn a primary empirical claim.

---

## Executive Summary

Stage S0's **cryptographic lock, code hygiene, purity, determinism, statistical arithmetic, core continuous-time `C0` WTA selection (`S0-1`), detached non-language core (`S0-5`), and `R3` zero-pickle byte persistence are genuinely exemplary**:
- **23/23** `PREREG_LOCK.json` SHA-256 digests re-hash identically; `git diff --stat 6e6a454d3..HEAD` touches zero locked files.
- **11/11** executed `.py` files contain `0` bare `ast.Assert`s and `0` banned imports; `d431_body.py` contains `0` `argmax`/`argmin`/`argsort`/`argpartition` calls and `0` disguised selection shortcuts across all 46 audited `max/min/where/nonzero` calls.
- Fresh subprocess `sys.modules` + `sys.setprofile` tracing (including live `to_bytes()`/`from_bytes()`) confirms `0` hits for `scipy|torch|jax|tensorflow|sklearn|mlx|autograd|optax|flax` and `0` runtime `pickle` calls.
- All **6 primary** + **12 secondary** exact `2^20` DP Wilcoxon `p`-values, Holm (`m = 6`), directional BH (`m = 12`), W/T/L counts, means, SDs, and 95% Student-t CIs recomputed directly from raw `results_d431.json` match `audit_extract.json` and `REPORT.md` with **0/18 discrepancies**.
- **`S0-1`** (`0.9917` vs `NoLatInh 0.0924`, `0/11,520` 2nd-pass recall fallbacks, holds at `0.9840` vs oracle `0.9958` even at 45° sphere noise `sigma = 1.00`), **`S0-5`** (verified bit-exact `0.932292` in an isolated subprocess with zero WikiText-2 data loaded), and **`R3`** (`0.0` state diff, `0.0` 10-step noisy rollout diff, 1-bit SHA-256 tamper rejection) survive full adversarial stress-testing cleanly.

**However, live forensic probing breaks the uncalibrated `"6/6 PRIMARY HOLM CONFIRMED"` narrative across FOUR primary rungs (`S0-4`, `S0-6`, `S0-3`, `S0-2`), exposes a miscalibrated permanent `Probe B` ledger, and identifies four `COMPUTED` mechanisms in `d431_body.py` that prevent `LEDGER` stage closure:**

1. **[BLOCKING B1] `S0-4` (`Probe A`) completely bypasses `C0` oscillator retrieval (`0.000e+00` diff vs `sym_mahal_direct_oracle` across all 20 seeds × all metrics), while `S0`'s own Coherence Capital (`cc=True`) actively *destroys* `body.K` (`-0.1725 MRR`, `0/0/20`) and true live `C0` recall (`-5.1` to `-6.5 pp` Top-1 / `-0.048` to `-0.080` Full-38,494 MRR).**
2. **[MAJOR M1] `S0-6` (`Probe D`) is `96.70%` frozen `zero_nn` Ear/Mouth (`s0_linear_mix_no_osc_ablation`: `203.81 -> 198.64 PPL`); the live `S0` oscillator bank adds a statistically real (`20/0/0`, `p = 1.91e-6`) but tiny `+0.000888` nats (`3.30%`, `-0.175 PPL`) and `+0.000001` Top-1 (`p = 1.0`).** Furthermore, `in_vocab` MRR is non-significant (`p = 0.277`), `in_vocab` Top-5 regresses (`p = 0.0143`), `novel_c_eq_0` MRR regresses `0/0/20` (`p = 1.91e-6`), and over half of `S10`'s `all` MRR gain comes from `<unk>` tokens.
3. **[MAJOR M2] `S0-3` (`Core CC Drive`) bundles `PR`-bar (`48.6%`) with CC repulsion (`51.4%`; pure CC repulsion is barely significant `p = 0.0374` with 95% CI crossing zero, n.s. on Hub `p = 0.154` and Rare `p = 0.883`), uses an arbitrarily handicapped `StaticFixedThreshold = 0.62` comparator (matched `Stat0.81 == UnregNoCC`), and suffers a catastrophic `-33.0 pp` All (`-44.2 pp` Rare) hub self-fragmentation collapse under tight budget (`M = 64, 20x/1x, jit = 0.25`: `16` hubs hoard `43` registers, starving `26/48` rares).**
4. **[MAJOR M3] `S0-2` (`Core LEARNING`) bundles `novelty_race_enabled = False` into `Unprotected_FastOverwrite`, crippling spare recruitment (`42.4/192` active regs); unbundled live 2×2 factorial proves `97.0%` of `S0-2`'s `+0.536` Joint gain comes solely from `novelty_race` spare allocation in an overprovisioned `M = 192` bank (`nov=T, ema=0.5, cc=F` scores `0.9701` Joint / `0.9813` Set A), NOT trace-norm maturity (`+0.013`, `2.5%`).**
5. **[MAJOR M4] Permanent `Probe B` baseline ledger is miscalibrated for Stage `S1` (`commit_slots`):** `S0_BareBody` stays flat at `0.803 -> 0.819 -> 0.813` across `L = 16, 64, 128` because its `M = 32` bank never even fills (`27.1/32` active at `L = 128`), while neither comparator (`DecayingEMA`, `2ScaleCache`) even receives the query key `e_query`.
6. **[MAJOR M5] `LEDGER.md` mechanism classification & "zero-free-parameter" overclaim:** Four mechanisms in `d431_body.py` (`_cc_consolidate_lit_registers` 8-step speculative backtracking with tuned `cc_p = 0.20`, `_clear_gap` hard state reset, Python Frobenius `c_rms` with 3 clamp constants, and `query_recall` `mean + 1.5*std` + 2-pass retry) remain `COMPUTED`, so Stage S0 is NOT `LEDGER`-closed.

---

## 1. Lock, Git, AST, Runtime `sys.modules` & Statistical Verification

All cryptographic, static-analysis, runtime-purity, and exact statistical checks were independently re-executed via `/tmp/neon_d431_probe_1_integrity.py`.

| Verification Check | Result | Independent Forensic Evidence |
|---|---|---|
| `PREREG_LOCK.json` SHA-256 re-hash | **PASS (23/23)** | `PREREG_LOCK.json` SHA-256 `f1a89e0dcf17cc908ccf9c4259fdfe5a8634c674e5b9d4577df7b781f1169431`; `0` mismatches across 7 `d431` `.py`, 4 external `.py`, 9 frozen datasets, 3 dev artifacts. |
| `git diff --stat 6e6a454d3..HEAD` | **PASS (0 locked touched)** | Only `REPORT.md`, `artifacts/py_pyo_parity.json`, `audit_extract.json`, `results_d431.json`, `stage_s0_baseline_ledger.json` added post-lock. |
| AST bare `ast.Assert` & banned imports (11 `.py`) | **PASS (0 / 0)** | `0` bare asserts, `0` forbidden ML/scipy/pickle imports across all 11 audited `.py` files. |
| `d431_body.py` explicit & disguised `argmax` scan | **PASS (0 hits)** | `0` `argmax`/`argmin`/`argsort`/`argpartition`; all 46 `max/min/maximum/where/nonzero` calls inspected line-by-line: zero `h == np.max(h)`, zero `max(..., key=...)`, zero sorting; every `np.max` is strictly inside `max_abs_state_diff` or `verify_all_stage_s0_body_invariants`. |
| Subprocess `sys.modules` + `sys.setprofile` | **PASS (0 / 0)** | Importing `d431_data, d431_body, d431_probes, run_d431` + exercising `to_bytes`/`from_bytes` + unit checks: `banned_hits = []`, `pickle_calls = []`, `r3_diff = 0.0`. (Note: `numpy.random._pickle` loads when NumPy's `default_rng` initializes, with `0` `pickle` calls executed.) |
| Closed-form `t_{0.975, df=19}` quadrature | **PASS (`3.66e-15`)** | Independent Simpson quadrature ($N = 20{,}000$): $F_{t_{19}}(2.093024054408263) = 0.974999999999996$. |
| Primary (`S0-1..S0-6`) + Holm (`m = 6`) recompute | **PASS (6/6 exact)** | Recomputed directly from raw arm outputs in `results_d431.json`: `0` discrepancies in means, SDs, 95% CIs, W/T/L, exact `2^20` DP Wilcoxon `p`, or Holm adjusted `p`. |
| Secondary (`S1..S12`) + Dir-BH (`m = 12`) recompute | **PASS (12/12 exact)** | `0` discrepancies vs `audit_extract.json` and `REPORT.md` (`11/12` positive directional confirmations, `0` significant reversals). |
| Cross-seed disjointness (`S0-1`, `S0-4`) | **PASS (`0.0%`)** | Direct scan of `per_seed`: `1920/1920` unique `S0-1` pairs; `1280/1280` unique `S0-4` OOV words. |

---

## 2. `d431_body.py` Physics Verification & `LEDGER.md` Mechanism Classification

### 2.1 Live Physical Invariants Verified (`/tmp/neon_d431_probe_2_body_physics.py`)
- **Analytic Riemannian Gradient of $\log C_p$ (`d431_body.py:403-408`):** Numerically exact! Central finite-difference check across 10 random tangent directions on $S^{63}$ yields max relative error **`1.704e-08`** against $\nabla_{k_r} \log C_p = \frac{2}{I_\phi}(\langle k_r, \hat{t}_r\rangle \hat{t}_r - \frac{2 p I_\phi}{\|C_{\text{bank}}\|_F^2} C_{\text{bank}} k_r)$.
- **Strict Zero Drift on Unlit Registers:** Across 96 consecutive `present_and_learn` calls with `cc_enabled = True`, max absolute drift across all unlit registers (`K`, `T_key`, `V`, `T_val`) is **`0.000e+00`**.
- **`R3` Zero-Pickle Byte Persistence (`d431_body.py:655-781`):** Exact `struct` + raw little-endian `<f8` + JSON header + SHA-256 footer. Live probe confirms `max_abs_state_diff = 0.0`, 10-step post-restart noisy rollout max diff = `0.0` (exact RNG bit-generator state restored), and 1-bit payload flip cleanly raises `ValueError: R3 byte persistence SHA-256 checksum mismatch!`.
- **Fallback Pass Frequency (`d431_body.py:595-600`):** Across all 20 fresh seeds in `results_d431.json`, the `query_recall` 2nd-pass fallback (`mu_soft = theta_lit + 0.40`) fired **`0.00` times** in `S0-1` (`0/11,520`), `S0-2` (`0/17,280`), `S0-3` (`0/10,240`), and `S0-5` (`0/11,520`), and only `0.20/seed` (max `1`) in `S0-4`.

### 2.2 Honest `LEDGER.md` Classification (`PHYSICS` vs `BROADCAST` vs `COMPUTED`) — **[MAJOR M5]**

`REPORT.md` provides no `LEDGER.md` mechanism classification and claims *"zero-free-parameter Coherence Capital"* (`d431_body.py:179, 368`). Auditing `LivingMindS0Body` against `organism/LEDGER.md` yields:

| Mechanism | Location (`d431_body.py`) | `LEDGER` Category | Forensic Assessment |
|---|---|---|---|
| Stuart–Landau + lit-only lateral-inhibition ODE (`C0`) | `L286-350` | **PHYSICS** | Genuine continuous-time exponential rate-step ODE; zero `argmax` or index routing. |
| Amplitude-weighted physical mouth superposition | `L352-364` | **PHYSICS** | Pure `normalize(sum 1[p_r > theta_lit] p_r v_r)`. |
| Local lit-only Hebbian trace accumulation (`C1`) | `L522-540` | **PHYSICS** | Strictly local on lit registers; maturity = `||T_r^key||`; exact `0.0` unlit drift. |
| Local maturity population gating (`in_use_mask`) | `L248-250, L472, L486` | **PHYSICS / BROADCAST** | Each register's membership depends solely on its own local `||T_r^key|| > 0.20`, responding to uniform population bias broadcasts (`mu_fam`, `mu_sp`). |
| Novelty-quench spare release (`if not np.any(lit)`) | `L481-492` | **BROADCAST** | Global scalar "zero-lit" broadcast releasing spares (`LEDGER.md` §2). |
| Inter-cue `_clear_gap` hard state reset | `L281-284` | **COMPUTED** | Directly overwrites `self.w` with fresh Gaussian noise instead of integrating a continuous decoupled gap (`LEDGER.md` §1: *"Continuous trajectory never reset (`11.11`)"*). |
| Self-consistent `h_bar` from `||K_act^T K_act||_F^2` | `L262-280` | **COMPUTED** | Exact Python matrix covariance norm + 3 hardcoded constants (`fam_margin_alpha=0.22`, `fam_bar_min=0.68`, `fam_bar_max=0.94`) rather than a slow homeostatic ODE. |
| `query_recall` feedforward `mean + 1.5*std` + 2-pass retry | `L578-600` | **COMPUTED** | Computes second moment (`np.std(h_pos)`) with cap `0.75` + `+0.35` and a conditional Python retry pass (`mu_soft = theta_lit + 0.40`). (In practice, 2nd pass fired `0` times in `S0-1/2/3/5`.) |
| `_cc_consolidate_lit_registers` backtracking line search | `L366-444` | **COMPUTED** | Speculative 8-step accept/reject backtracking line search evaluating global `log C_p` candidates with rollback, adaptive `eta` (`1.2x/0.5x`, `[1e-4, 0.4]`), `gn + 0.1` damping, and tuned `cc_p = 0.20` (not `0.50`). Not a local continuous-time ODE and not "zero-free-parameter." |

Under `LEDGER.md`'s stage-closure rule (`DESIGN 11.102`), Stage S0 is **NOT `LEDGER`-closed** while these four `COMPUTED` mechanisms remain in `LivingMindS0Body`.

### 2.3 Dead-Code Tautology in `cc_monotone_violations` (`d431_body.py:427-429`) — **[MINOR m1]**

```python
if logC_cand >= logC - 1e-15:
    if logC_cand < logC - 1e-12:
        self.cc_monotone_violations += 1
```
Because $-10^{-15} > -10^{-12}$, whenever `logC_cand >= logC - 1e-15` evaluates `True`, `logC_cand < logC - 1e-12` is **algebraically unsatisfiable (`False` for all finite floats and `NaN`)**. Thus `cc_monotone_violations` can **never** be incremented, making Sanity Gate #8 (`body_cc_monotone_violations_exact_zero`) a **vacuous tautology**. (Mitigation: line 427 itself genuinely rejects any step with `logC_cand < logC - 1e-15`, so monotonicity up to `1e-15` is enforced by rejection.)

### 2.4 Docstring vs Code Parameter Mismatch — **[MINOR m2]**
`d431_body.py:31` states `C_p = I_phi * PR^p, p = 0.5`, whereas `BodyConfig.cc_p = 0.20` (`d431_body.py:97`; `REPORT.md` correctly states `p = 0.20`, while the frozen Ear atlas uses `p = 0.5`).

---

## 3. Forensic Audit of `S0-1` (`Core BODY`) & `S0-2` (`Core LEARNING + R3`)

### 3.1 `S0-1`: Genuine Continuous-Time WTA Selection, With One Mechanistic Nuance **[MINOR m3]**

Live probe `/tmp/neon_d431_probe_2_body_physics.py` tested: (a) why `NoLatInh_Body` drops to `0.0924`, (b) recall-only `gamma_inh = 0.0` on a cleanly trained `b_phys`, and (c) noise stress sweep from `sigma = 0.28` (`15.6°`) to `sigma = 1.00` (`45.0°`) on 5 fresh seeds (`43111..43115`, 288 queries/seed):

| `S0-1` Live Forensic Test (5 Fresh Seeds) | `PhysBody` Top-1 | `ArgmaxOracle` Top-1 | Gap (`Phys - Oracle`) | 2nd-Pass Fallbacks | Notes |
|---|---:|---:|---:|---:|---|
| Default `sigma = 0.28` (`cos = 0.963`) | `0.9910` | `0.9958` | `-0.0049` | `0.0 / 288` | Clean single-lit WTA (`1.0000`). |
| Stress `sigma = 0.45` (`cos = 0.912`) | `0.9917` | `0.9958` | `-0.0042` | `0.0 / 288` | Zero degradation. |
| Stress `sigma = 0.65` (`cos = 0.838`) | `0.9889` | `0.9958` | `-0.0069` | `0.0 / 288` | Zero fallbacks. |
| Stress `sigma = 0.85` (`cos = 0.762`) | `0.9868` | `0.9958` | `-0.0090` | `0.0 / 288` | Zero fallbacks. |
| Extreme `sigma = 1.00` (`cos = 0.707`, 45°) | `0.9840` | `0.9958` | `-0.0118` | `0.0 / 288` | Still within `1.2 pp` of argmax oracle! |
| **Recall-ONLY `gamma_inh = 0.0`** on trained `b_phys` | **`0.9611`** | `0.9958` | `-0.0347` | — | `single_lit = 1.53%`, `multi_lit = 98.47%`. |
| **Train+Recall `gamma_inh = 0.0`** (`NoLatInh_Body`, 20 seeds) | **`0.0924`** | `0.9938` | `-0.9014` | — | Presentation #1 lights `127/192` spares simultaneously; ends `192/192` in-use, `95.76%` multi-lit. |

**Verdict on `S0-1`:** **SOLID.** `NoLatInh_Body` is a fair single-parameter ablation (`gamma_inh = 0.0`), not a misconfigured strawman; the collapse to `0.0924` is the genuine physical consequence of losing lateral inhibition during *training-time* spare recruitment (`127/192` registers fuse on step 1). Disclosing the recall-only (`0.9611`) vs joint train+recall (`0.0924`) distinction clarifies the exact role of lateral inhibition.

### 3.2 `S0-2`: Bundled Control Confound (`97.0%` from `novelty_race` Spare Allocation, NOT Trace-Norm Maturity) — **[MAJOR M3]**

In `d431_probes.py:456-470`, `unprotected_fast_overwrite` simultaneously disables `novelty_race_enabled = False`, disables `cc_enabled = False`, AND sets `ema_overwrite_alpha = 0.50`. Live unbundled factorial (`/tmp/neon_d431_probe_2_body_physics.py`) across 10 fresh seeds (`43111..43120`) at default `M = 192` and 5 fresh seeds at forced-collision tight capacity `M = 48`:

| `S0-2` Unbundled Arm (`M = 192`, 10 Fresh Seeds) | `novelty_race` | `ema_alpha` | `cc_enabled` | Joint A+B Top-1 | Set A Retention | Set B Acquisition | Active Regs | Share of `+0.5365` |
|---|---|---|---|---:|---:|---:|---:|---:|
| `Canonical` (`s0_physical_body_cc`) | `True` | `0.0` | `True` | **`0.9865`** | `0.9889` | `0.9882` | `95.0 / 192` | `100.0%` |
| `NoCC_Only` | `True` | `0.0` | `False` | **`0.9833`** | `0.9854` | `0.9875` | `94.7 / 192` | `99.4%` |
| **`NovOnly + EMA=0.5`** (unbundled!) | **`True`** | **`0.5`** | **`False`** | **`0.9701`** | **`0.9813`** | **`0.9653`** | **`192.0 / 192`** | **`97.0%`** |
| `FixedPool_Hebb` (in `d431`) | `False` | `0.0` | `False` | `0.4243` | `0.4611` | `0.3889` | `40.6 / 192` | `-4.8%` |
| `Unprotected_Control` (in `d431`) | `False` | `0.5` | `False` | `0.4500` | `0.2917` | `0.6083` | `42.4 / 192` | `0.0%` |

| Forced-Collision Tight Capacity (`M = 48` for `48+48=96` concepts, 5 Fresh Seeds) | Joint A+B Top-1 | Set A Retention | Set B Acquisition |
|---|---:|---:|---:|
| `M=48` `nov=T, ema=0.0, cc=T` | `0.5035` | `0.4792` | `0.5292` |
| `M=48` `nov=T, ema=0.0, cc=F` | `0.5014` | `0.4667` | `0.5292` |
| `M=48` `nov=T, ema=0.5, cc=F` | `0.4993` | `0.4222` | `0.5792` |
| `M=48` `nov=F, ema=0.0, cc=F` | `0.2826` | `0.3042` | `0.2625` |
| `M=48` `nov=F, ema=0.5, cc=F` | `0.3104` | `0.1542` | `0.4667` |

**Diagnosis (`MAJOR M3`):**
- At `M = 192` (2× overprovisioned for 96 concepts), turning OFF **both** trace-norm maturity (`ema = 0.5`) and CC (`cc = False`) while keeping only `novelty_race = True` still achieves **Joint = `0.9701`** and **Set A Retention = `0.9813`**!
- **`97.0%`** (`+0.5201 / +0.5365`) of `S0-2`'s primary gain comes strictly from `novelty_race` spare-register carving (because `nov = False` traps all 96 concepts onto `40–42` registers despite 150 idle spares!). Trace-norm maturity adds only `+0.0132` (`2.5%`), and CC adds `+0.0032` (`0.6%`).
- Even under forced collisions (`M = 48`), trace-norm maturity (`ema = 0.0` vs `0.5` with `nov = True`) yields zero Joint gain (`0.5014` vs `0.4993`), trading `+4.5 pp` Set A retention for `-5.0 pp` Set B acquisition.
- Note: `R3` zero-pickle byte kill-restart (`0.0` state diff, `0.0` post-restart recall drift) is 100% genuine and unconfounded.

---

## 4. Forensic Audit of `S0-3` (Coherence Capital Anti-Collapse) — **[MAJOR M2]**

### 4.1 Exact 20-Seed Attribution Decomposition (`/tmp/neon_d431_probe_3a_json_attributions.py`)

`S0-3` primary (`s0_physical_body_cc` vs `unregulated_nocc_body`) bundles `cc_enabled = True` AND `pr_bar_enabled = True`. Decomposing all 20 fresh seeds directly from `results_d431.json`:

| `S0-3` Metric (`n = 20`) | Total (`CC+PRbar` vs `UnregNoCC`) | Pure CC Repulsion (`CC+PRbar` vs `PRbarOnly`) | Pure `PR`-Bar (`PRbarOnly` vs `UnregNoCC`) | Share (CC / `PR`-Bar) |
|---|---:|---:|---:|---:|
| **All Top-1** | `+0.007227 ± 0.008714` (`15/4/1`, `p=2.75e-4`) | **`+0.003711 ± 0.009354`** (`13/5/2`, `p=0.0374`, 95% CI `[-0.00067, +0.00809]`) | `+0.003516 ± 0.008105` (`7/10/3`, `p=0.0625`, CI `[-0.00028, +0.00731]`) | **`51.4% / 48.6%`** |
| **Hub Top-1** | `+0.021094 ± 0.030532` (`8/12/0`, `p=7.81e-3`) | `+0.008594 ± 0.022939` (`9/9/2`, **`p=0.154` n.s.**) | `+0.012500 ± 0.026146` (`7/10/3`, `p=0.0352`) | `40.7% / 59.3%` |
| **Rare Top-1** | `+0.003385 ± 0.006817` (`7/12/1`, `p=0.0625` n.s.) | `+0.000781 ± 0.009298` (`7/9/4`, **`p=0.883` n.s.**) | `+0.002604 ± 0.009780` (`4/14/2`, `p=0.344` n.s.) | `23.1% / 76.9%` |
| **All Cosine** | `+0.003090 ± 0.003918` (`17/2/1`, `p=6.71e-4`) | `+0.002661 ± 0.004565` (`14/2/4`, `p=4.75e-3`) | `+0.000429 ± 0.004073` (`8/5/7`, `p=0.561`) | `86.1% / 13.9%` |
| **Bank `PR`** | `+15.4909 ± 1.0608` (`20/0/0`, `p=1.91e-6`) | **`+15.6098 ± 0.9948`** (`20/0/0`, `p=1.91e-6`) | `-0.1190 ± 0.2629` (`10/0/10`, `p=0.330`) | `100.8% / -0.8%` |
| **Bank `C_p`** | `+12.0091 ± 2.7853` (`20/0/0`, `p=1.91e-6`) | `+11.2207 ± 2.7533` (`20/0/0`, `p=1.91e-6`) | `+0.7884 ± 1.0722` (`15/0/5`, `p=9.44e-3`) | `93.4% / 6.6%` |
| **`mean_cos(k, t_hat)`** | `-0.029257 ± 0.004340` (`0/0/20`, `p=1.91e-6`) | **`-0.029257 ± 0.004340`** (`0/0/20`, `p=1.91e-6`) | `+0.000000` (`0/20/0`, `p=1.000`) | `100.0% / 0.0%` |
| **Active Regs** | `+1.80 ± 1.94` (`14/6/0`, `p=1.22e-4`) | `+1.25 ± 1.92` (`10/9/1`, `p=5.86e-3`) | `+0.55 ± 0.69` (`9/11/0`, `p=3.91e-3`) | `69.4% / 30.6%` |

### 4.2 Handicapped `StaticFixedThreshold = 0.62` & Catastrophic Tight-Budget Hub Self-Fragmentation (`/tmp/neon_d431_probe_3b_live_stress.py`, `/tmp/neon_d431_probe_4_quick_checks.py`)

| `S0-3` Live Stress Regime (5 Fresh Seeds) | Arm | All Top-1 | Hub Top-1 | Rare Top-1 | Bank `PR` | Active Regs | Final `h_bar` |
|---|---|---:|---:|---:|---:|---:|---:|
| **Default** (`M=96, 10x/2x, jit=0.14, pnoise=0.45`) | `CC+PRbar` | `0.9789` | `0.9437` | `0.9979` | `31.58` | `64.6` | `0.8082` |
| | `PRbarOnly` | `0.9781` | `0.9250` | `0.9948` | `15.89` | `63.2` | `0.8282` |
| | `UnregNoCC` | `0.9734` | `0.9187` | `0.9948` | `15.99` | `63.0` | `0.8075` |
| | **`Stat0.81` (matched!)** | **`0.9734`** | **`0.9187`** | **`0.9948`** | **`15.99`** | **`63.0`** | **`0.8075`** |
| | `Stat0.62` (prereg `S5`) | `0.8469` | `0.6750` | `0.9042` | `17.79` | `54.0` | `0.6200` |
| **High Noise** (`M=96, 10x/2x, jit=0.14, pnoise=0.80`) | `CC+PRbar` | `0.9750` | `0.9344` | `0.9927` | `31.58` | `64.6` | `0.8082` |
| | `PRbarOnly` | `0.9758` | `0.9156` | `0.9917` | `15.89` | `63.2` | `0.8282` |
| | `UnregNoCC` | `0.9719` | `0.9094` | `0.9906` | `15.99` | `63.0` | `0.8075` |
| **Hard Skew + Tight Budget** (`M=64, 20x/1x, jit=0.25, pnoise=0.65`) | **`CC+PRbar`** | **`0.6516`** | `0.9594` | **`0.5490`** | `18.24` | `64.0` | `0.8241` |
| | `PRbarOnly` | `0.9594` | `0.9500` | `0.9604` | `15.39` | `63.6` | `0.8293` |
| | **`UnregNoCC` / `Stat0.81`** | **`0.9812`** | `0.9406` | **`0.9906`** | `16.47` | `63.2` | `0.8075` |

**Mechanism Confirmed on Seed `43111` (Hard Regime `M = 64`, `16` hubs × `20`, `48` rares × `1`):**
- **`UnregNoCC`**: `hub_recruits = 16` (ideal = 16), `rare_recruits = 48` (ideal = 48), **`rare_starved_bank_full = 0`**.
- **`PRbarOnly`**: `hub_recruits = 17`, `rare_recruits = 47`, `rare_starved_bank_full = 1`.
- **`CC+PRbar`**: **`hub_recruits = 43` (2.7× duplicate hoarding!)**, **`rare_recruits = 21`**, **`rare_starved_bank_full = 26`**!

**Diagnosis (`MAJOR M2`):**
1. **`48.6%`** of `S0-3`'s `+0.72 pp` headline (`59.3%` of Hub gain) comes from `PR`-bar, not CC repulsion; pure CC repulsion is barely significant (`p = 0.0374`, 95% CI crossing zero) on All Top-1 and non-significant on Hub (`p = 0.154`) and Rare (`p = 0.883`), while `S0-3` is ceiling-saturated (`0.9717 -> 0.9789`).
2. `S5` (`+0.1367` vs `StaticFixedThreshold`) compares against an arbitrarily low threshold (`0.62`), whereas `UnregNoCC` is mathematically identical to `StaticFixedThreshold(0.8075)`.
3. **Critical architectural bug for Stages `S1-S6`:** Because CC repulsion pushes `k_r` away from its own Hebbian trace `t_hat_r` (`mean_cos = -0.029`), jittered hub revisits drop below `h_bar`, **self-alienate, and spam-recruit duplicate registers**, causing a **`-33.0 pp` All (`-44.2 pp` Rare) catastrophic collapse** when register capacity is tight (`M = 64`). Default `S0-3` masked this pathology only because `32` excess spares (`M = 96` for `64` concepts) absorbed the extra hub duplicates (`64.45` active regs).

---

## 5. Forensic Audit of `S0-4` (`Probe A`: Online OOV Full-`38,494`) — **[BLOCKING B1]**

### 5.1 Complete `C0` & `body.K` Bypass Verified to `0.000e+00` (`/tmp/neon_d431_probe_3a_json_attributions.py`)
In `d431_probes.py:731-825`:
1. `U_sym_direct = row_l2_normalize(Pu_raw @ W_u)` and `W_sym_direct = row_l2_normalize(Pw_raw @ W_w)` are computed **outside** `LivingMindS0Body` (which is never given `metric_W`).
2. Each of the `64` OOV vectors is streamed once into `128` empty registers (`64/64` unique on all 20/20 seeds), copying `Z_sym_in[oi]` verbatim into `body_sym.V[r]` (**`max|V - direct| = 1.11e-16`**).
3. At query time, `_extract_uw_from_body` **completely bypasses `C0` oscillator competition and `body_sym.K`**, looks up `body_sym.V[sym_reg_of_oov]` via an external Python `word_id -> reg_id` table, and performs exact dense dot-product scoring against all `38,494` words.
4. **Result across all 20 fresh seeds × all metrics (`full38494`, `oov64`, `train0_mrr`, `hapax_mrr`):**
   - **`MAX ABS DIFF(s0_oscillator_sym_mahal, sym_mahal_direct_oracle) = 0.000e+00`**!
   - On 18/20 seeds (`unique_regs_unw = 64`), `s0_oscillator_unwhitened == naive_spawn_direct` identically (differing slightly on 2 seeds where 2 unwhitened OOVs shared 1 register).
   - Thus `S0-4`'s `+0.020115` MRR contrast (`19/0/1`, `p = 9.54e-6`) is **100% `d430`'s pre-computed `W = G^{-1/2}` whitening copied verbatim through `body.V`**, with zero query-time role for the oscillator core!

### 5.2 Coherence Capital Actively *Destroys* Both `body.K` and True Live `C0` OOV Retrieval (`/tmp/neon_d431_probe_3a_json_attributions.py`, `/tmp/neon_d431_probe_3b_live_stress.py`)

When the live `S0` oscillator body's physical keys `K` or live `C0` competition (`body.query_recall`) are actually used:

| 20-Seed `Probe A` Comparison (from `results_d431.json`) | Mean | Δ vs Bypassed `V` | W / T / L | Exact Wilcoxon `p` |
|---|---:|---:|---:|---:|
| Bypassed `V` (`s0_oscillator_sym_mahal` == `sym_mahal_direct_oracle`) — Full-38,494 MRR | `0.442803` | `0.000000` | — | — |
| Bypassed CC-Keys (`s0_oscillator_sym_mahal_keys`) — Full-38,494 MRR | **`0.270281`** | **`-0.172522`** | **`0 / 0 / 20`** | **`1.907e-06`** |
| Bypassed CC-Keys vs Unwhitened `V` (`0.422688`) — Full-38,494 MRR | `0.270281` | **`-0.152407`** | **`0 / 0 / 20`** | **`1.907e-06`** |
| Bypassed `V` — `64`-Way OOV Top-1 | `0.352039` | `0.000000` | — | — |
| Bypassed CC-Keys — `64`-Way OOV Top-1 | `0.251578` | `-0.100461` | — | — |
| **TRUE Live `C0` Oscillator Recall (`live_c0_oov64_top1`)** — `64`-Way OOV Top-1 | **`0.230375`** | **`-0.121664`** | **`0 / 0 / 20`** | **`1.907e-06`** |

**Live Ablation of `cc_enabled = True` vs `False` on TRUE End-to-End Live `C0` Retrieval (Seeds `43111–43113`, `n_q = 529` held-out OOV queries):**

| Seed | `cc_enabled` | `max\|V - direct\|` | `mean cos(K, V)` | Bank `PR` | True `C0` `64`-Way Top-1 | True `C0` `38,494`-Way Top-1 | True `C0` `38,494`-Way MRR | 2nd-Pass FB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `43111` | `True` (S0) | `1.11e-16` | `0.9202` | `15.94` | `0.2147` | `0.2147` | `0.3384` | `0 / 177` |
| `43111` | **`False`** | `1.11e-16` | **`0.9966`** | `3.44` | **`0.2655` (`+5.1 pp`)** | **`0.2655`** | **`0.3864` (`+0.0480`)** | `13 / 177` |
| `43112` | `True` (S0) | `1.11e-16` | `0.9205` | `14.76` | `0.3030` | `0.3030` | `0.3942` | `0 / 198` |
| `43112` | **`False`** | `1.11e-16` | **`0.9967`** | `3.19` | **`0.3636` (`+6.1 pp`)** | **`0.3636`** | **`0.4746` (`+0.0804`)** | `12 / 198` |
| `43113` | `True` (S0) | `1.11e-16` | `0.9216` | `16.47` | `0.1883` | `0.1883` | `0.2777` | `0 / 154` |
| `43113` | **`False`** | `1.11e-16` | **`0.9969`** | `3.51` | **`0.2532` (`+6.5 pp`)** | **`0.2532`** | **`0.3323` (`+0.0546`)** | `29 / 154` |

**Diagnosis (`BLOCKING B1`):** On real natural-language OOV contexts, `LivingMindS0Body`'s Coherence Capital repulsion bends `K` ~23° away from `V` (`cos = 0.920`), **destroying true live `C0` retrieval by `-5.9 pp` Top-1 and `-0.061` Full-38,494 MRR** relative to `cc = False`! `S0-4` achieved `0.4428` solely by bypassing `C0` and `K` completely and copying `sym_mahal_direct_oracle` through `body.V` (`0.000e+00` diff). `S0-4` therefore validates only lossless `V`-storage + `R3` persistence + `0.0` anchor drift of `d430`'s `W = G^{-1/2}` vectors—NOT live `C0` oscillator OOV retrieval or Coherence Capital benefit—and MUST be explicitly downgraded/recalibrated in a superseding addendum!

---

## 6. Forensic Audit of `S0-5` (`Probe E`: Detached Non-Language Core) — **CLEAN**

- Isolated fresh-subprocess execution (`eval_s05_probe_e_detached_core(43111, D431Config())`, `/tmp/neon_d431_probe_3b_live_stress.py`) verified:
  - `d431_data._FROZEN_EAR_MOUTH_CACHE == {}` (`cache_empty = True`, zero language atlas loaded).
  - Exact bit match to `results_d431.json`: `top1 = 0.932292`, `noinh_top1 = 0.083333`, `r3_diff = 0.0`.
  - Uses identical `LivingMindS0Body` class and physical constants (`dim=64, M=128, cc_enabled=True`), `1.000000` single-lit rate, `0` recall fallbacks across all 20 fresh seeds.

---

## 7. Forensic Audit of `S0-6` (`Probe D`: Full-Vocab `38,430` Linear Mixture) — **[MAJOR M1]**

Decomposing ALL 20 disjoint WikiText-2 `test` chunks (`N = 231,404` continuations) directly from `results_d431.json` (`/tmp/neon_d431_probe_3a_json_attributions.py`):

### 7.1 Attribution Split: Frozen `zero_nn` Ear/Mouth (`NoOsc`) vs Live `S0` Oscillator Bank

| Stratum & Metric (`20` WT2 `test` Chunks) | TOTAL (`S0Mix` vs `MKN3+Cache`) | FROZEN `zero_nn` ONLY (`NoOsc` vs `MKN3+Cache`) | LIVE `S0` OSC ONLY (`S0Mix` vs `NoOsc`) | Share (`Frozen / Live Osc`) |
|---|---:|---:|---:|---:|
| **`all` NLL gain (chunk-mean, `S0-6`)** | `+0.026879 ± 0.005861` (`20/0/0`, `p=1.91e-6`) | **`+0.025991 ± 0.005840`** (`20/0/0`, `p=1.91e-6`) | **`+0.000888 ± 0.000325`** (`20/0/0`, `p=1.91e-6`) | **`96.70% / 3.30%`** |
| **`all` NLL gain (token-weighted)** | `+0.026574` (`203.81 -> 198.46 PPL`) | **`+0.025694`** (`203.81 -> 198.64 PPL`) | **`+0.000880`** (`-0.175 PPL`) | **`96.69% / 3.31%`** |
| **`all` Top-1 (`S9`)** | `+0.000041 ± 0.000409` (`9/5/6`, `p=0.561`) | `+0.000040 ± 0.000418` (`10/4/6`, `p=0.562`) | `+0.000001 ± 0.000029` (`1/18/1`, `p=1.000`) | `96.95% / 3.05%` |
| **`all` MRR (`S10`)** | `+0.000255 ± 0.000276` (`17/0/3`, `p=8.51e-4`) | **`+0.000244 ± 0.000272`** (`16/0/4`, `p=1.21e-3`) | `+0.000011 ± 0.000021` (`15/0/5`, `p=2.78e-3`) | **`95.61% / 4.39%`** |
| **`novel_in_vocab_content` NLL (`S11`)** | `+0.139693 ± 0.016125` (`20/0/0`, `p=1.91e-6`) | **`+0.138424 ± 0.015903`** (`20/0/0`, `p=1.91e-6`) | `+0.001270 ± 0.000710` (`20/0/0`, `p=1.91e-6`) | **`99.09% / 0.91%`** |
| **`repeat_c_gt_0` NLL gain** | `-0.002385 ± 0.006775` (`7/0/13`, `p=0.154`) | `-0.003190 ± 0.006826` (`7/0/13`, `p=0.0637`) | **`+0.000804 ± 0.000268`** (`20/0/0`, `p=1.91e-6`) | Live osc partially rescues `NoOsc` repeat loss |
| **`in_vocab` NLL gain** | `+0.029557 ± 0.005985` (`20/0/0`, `p=1.91e-6`) | `+0.028624 ± 0.005985` (`20/0/0`, `p=1.91e-6`) | `+0.000933 ± 0.000332` (`20/0/0`, `p=1.91e-6`) | `96.84% / 3.16%` |

### 7.2 Undisclosed Ranking Regressions Inside `in_vocab` and `novel_c_eq_0`

| Stratum & Ranking Metric (`S0Mix` vs `MKN3+Cache`, 20 Chunks) | Mean Δ ± SD | W / T / L | Exact Wilcoxon `p` | Direction |
|---|---:|---:|---:|---|
| `in_vocab` Top-1 | `-0.000041 ± 0.000384` | `9 / 3 / 8` | `0.7467` | Null |
| `in_vocab` Top-5 | **`-0.000391 ± 0.000603`** | **`3 / 2 / 15`** | **`0.0143`** | **Significant Regression** |
| `in_vocab` MRR | `+0.000053 ± 0.000247` | `14 / 0 / 6` | `0.2774` | **Non-Significant!** |
| `novel_c_eq_0` Top-1 | `-0.000231 ± 0.000310` | `1 / 9 / 10` | `0.0068` | **Significant Regression** |
| `novel_c_eq_0` Top-5 | `-0.000841 ± 0.000878` | `1 / 2 / 17` | `3.28e-4` | **Significant Regression** |
| `novel_c_eq_0` MRR | **`-0.000415 ± 0.000216`** | **`1 / 0 / 19`** | **`3.81e-6`** | **Significant Regression** |
| `novel_in_vocab_content` MRR | **`-0.000260 ± 0.000163`** | **`0 / 0 / 20`** | **`1.91e-6`** | **20/20 Regression!** |
| `unk_target` MRR (`~4.5%` of tokens) | **`+0.002905 ± 0.004722`** | `14 / 0 / 6` | `0.0136` | Drives >50% of `S10` `all` MRR gain! |
| `unk_target` NLL gain | **`-0.029349 ± 0.005224`** | **`0 / 0 / 20`** | **`1.91e-6`** | **20/20 NLL Regression** |

**Diagnosis (`MAJOR M1`):**
- Two-sided truth: (1) Wave 16-B Thm 4 linear probability mixture (`mix_only`) genuinely cures `d430`'s Gibbs-tilt `all`-token Top-1/MRR regression, AND the live `S0` oscillator online episode bank (firing on `11,483 / 231,404 = 4.96%` of tokens) DOES add a clean, statistically uniform **`20/0/0` (`p = 1.91e-6`)** marginal NLL improvement (`+0.000888` nats) and `15/0/5` (`p = 0.00278`) MRR improvement (`+0.000011`).
- (2) **However**, **`96.70%`** of `S0-6`'s NLL gain (`95.61%` of `S10`'s MRR cure, `99.09%` of `S11`) comes strictly from the **frozen `zero_nn` Ear/Mouth (`NoOsc`)** with zero live oscillator! `REPORT.md` prints the `NoOsc` row silently without disclosing the `96.7% / 3.3%` split, and omits that `in_vocab` MRR is non-significant (`p = 0.277`), `novel_in_vocab_content` MRR regresses `0/0/20`, and `<unk>` targets drive over half of `S10`'s `all`-token MRR gain. (Also note: 5th sequential look on frozen WT2 `test` — honestly disclosed in `REPORT.md`.)

---

## 8. Forensic Audit of Permanent Non-Claim Baseline Ledgers (`Probes B & C`)

### 8.1 `Probe B` (Long-Range Fact Recall for `S1` & `S3`) — **[MAJOR M4]**

Live instrumented anatomy across seeds `43111–43113` (`/tmp/neon_d431_probe_3b_live_stress.py`, 16 trials/lag/seed):

| Seed | Lag `L` | `S0_BareBody` Top-1 | Unique Fact Regs | `n_in_use` at End (of `32`) | Queried Fact Overwritten | `lit_q == q_reg` | Misses (`Intact / Overwritten`) |
|---|---:|---:|---:|---:|---:|---:|---|
| `43111` | `16` | `0.938` | `3.94 / 4` | **`12.6 / 32`** | `1 / 16` | `15 / 16` | `0 / 1` |
| `43111` | `64` | `0.750` | `3.88 / 4` | **`23.2 / 32`** | `2 / 16` | `12 / 16` | `2 / 2` |
| `43111` | `128` | `0.812` | `3.75 / 4` | **`27.0 / 32`** | `4 / 16` | `13 / 16` | `0 / 3` |
| `43112` | `16` | `0.750` | `3.88 / 4` | **`11.5 / 32`** | `2 / 16` | `12 / 16` | `3 / 1` |
| `43112` | `64` | `0.750` | `3.75 / 4` | **`23.8 / 32`** | `2 / 16` | `11 / 16` | `2 / 2` |
| `43112` | `128` | `0.688` | `3.69 / 4` | **`26.6 / 32`** | `5 / 16` | `12 / 16` | `0 / 5` |
| `43113` | `16` | `0.625` | `3.75 / 4` | **`12.6 / 32`** | `3 / 16` | `10 / 16` | `3 / 3` |
| `43113` | `64` | `0.750` | `3.62 / 4` | **`22.6 / 32`** | `4 / 16` | `12 / 16` | `0 / 4` |
| `43113` | `128` | `0.938` | `3.88 / 4` | **`27.8 / 32`** | `1 / 16` | `15 / 16` | `0 / 1` |

**Diagnosis (`MAJOR M4`):**
1. **Why `S0_BareBody` scores a flat `0.803 -> 0.819 -> 0.813` across `L = 16, 64, 128`:** Even after `L = 128` WikiText-2 distractor tokens, the `M = 32` bank **never fills up** (`26.6–27.8 / 32` active; `4–5` unused spares still remain!) because real English tokens repeat heavily and cluster into ~23 semantic prototypes. Consequently, the planted fact registers sit undisturbed on ~80% of trials at every lag, with **zero lag-dependent forgetting curve**.
2. **Unconditioned comparators:** Neither `ValTuned_DecayingEMA` (`d431_probes.py:1417`: `cand_W @ s_ema`) nor `Symbolic_2Scale_Cache` (`L1438`: unigram span frequencies) is ever given the query key `e_query`, pitting unconditioned bag-of-tokens heuristics against an associative key-value memory given `U_out[e_query]`.
3. **Action required before Stage `S1`:** Recalibrate `Probe B` (e.g., tighter register budget `M = 12..16` OR `L = 256..512` OR entity-interference updates where bare `S0` genuinely saturates and decays with `L`, plus query-conditioned baselines) so Stage `S1` (`commit_slots`) faces an honest, steep lag-decay wall instead of an already-flat `81%` ceiling.

### 8.2 `Probe C` (Zero-Oracle Nested Role-Swap for `S2` & `S4`) — **READY** **[MINOR m4]**
- Verified strictly zero-oracle (`zero_oracle_index_splits = True`, real WT2 `U_out` vectors, zero subspace masks), strictly commuting `SO(2)^32` Abelian control (`max_comm = 5.58e-16`, `0.0000` joint acc across all 20 seeds × `L = 1..4`), and clean bare-S0 floor (`0.1297 -> 0.0844 -> 0.0344 -> 0.0187` from small sequential recruitment/CC noise asymmetry).
- **[MINOR m4]:** Across `L = 1..4`, `Probe C` currently queries only the outer matrix-clause subject (`ents[0]` vs `ents[1]`). Clean and well-defined as an S0 baseline; Stage `S2` (`WIRE`) should additionally evaluate embedded-clause role queries (`ents[2*lv]` vs `ents[2*lv+1]`) so shallow recency/primacy heuristics cannot game `L >= 2`.

---

## 9. Summary of Classified Findings & Mandatory Next Actions

| ID | Severity | Rung / Component | Concise Forensic Finding |
|---|---|---|---|
| **B1** | **BLOCKING** | `S0-4` (`Probe A`) | Complete `C0`/`body.K` bypass (`MAX ABS DIFF = 0.000e+00` vs `sym_mahal_direct_oracle` across all 20 seeds); using `body.K` crashes MRR `-0.1725` (`0/0/20`) and `cc=True` actively hurts true live `C0` recall by `-5.1` to `-6.5 pp` Top-1 / `-0.048` to `-0.080` MRR. |
| **M1** | **MAJOR** | `S0-6` (`Probe D`) | `96.70%` of NLL gain (`95.61%` MRR, `99.09%` Novel Content NLL) comes from frozen `zero_nn` Ear/Mouth (`NoOsc`); live `S0` osc contributes a genuine (`20/0/0`) but tiny `+0.000888` nats (`3.30%`, `-0.175 PPL`); undisclosed `in_vocab` null MRR (`p=0.277`), `in_vocab` Top-5 regression (`p=0.0143`), `novel_c_eq_0` MRR `0/0/20` regression, and `<unk>`-driven `S10` MRR. |
| **M2** | **MAJOR** | `S0-3` (`Core CC`) | Bundled `PR`-bar (`48.6%`) + CC repulsion (`51.4%`, `p=0.0374` CI crossing zero, n.s. on Hub `p=0.154` & Rare `p=0.883`); handicapped `Stat0.62` control (`Stat0.81 == UnregNoCC`); catastrophic `-33.0 pp` All (`-44.2 pp` Rare) hub self-fragmentation collapse at `M=64, 20x/1x, jit=0.25` (`43` regs hoarded by `16` hubs). |
| **M3** | **MAJOR** | `S0-2` (`Core LEARNING`) | Control bundling: `97.0%` of `+0.536` Joint gain comes solely from `novelty_race` spare allocation in overprovisioned `M=192` (`nov=T, ema=0.5, cc=F` scores `0.9701` Joint / `0.9813` Set A), NOT trace-norm maturity (`+0.013`, `2.5%`). |
| **M4** | **MAJOR** | `Probe B` Ledger | Unsaturated `M=32` bank (`27.1/32` active at `L=128`) produces flat `0.803 -> 0.819 -> 0.813` across lags with zero forgetting curve for `S1` to break; comparators never receive `e_query`. |
| **M5** | **MAJOR** | `d431_body.py` / `LEDGER` | Four `COMPUTED` mechanisms (`_cc_consolidate_lit_registers` 8-step backtracking + `cc_p=0.20`, `_clear_gap` hard reset, Python `c_rms` + 3 clamps, `query_recall` `std` + 2-pass retry) block `LEDGER` stage closure and contradict "zero-free-parameter" claims. |
| **m1** | **MINOR** | `d431_body.py:427-429` | Dead-code bug (`>= logC - 1e-15` then `< logC - 1e-12`) makes `cc_monotone_violations` unreachable and Sanity Gate #8 tautological (rejection at `1e-15` still operates). |
| **m2** | **MINOR** | `d431_body.py:31` vs `L97` | Docstring says `p = 0.5` while `BodyConfig.cc_p = 0.20`. |
| **m3** | **MINOR** | `S0-1` & WT2 `test` | Clarify `NoLatInh_Body` (`0.0924`) reflects training-time spare-carving collapse vs recall-only `gamma_inh = 0` (`0.9611`); note 5th sequential look on WT2 `test`. |
| **m4** | **MINOR** | `Probe C` Ledger | Queries outer matrix subject only across `L = 1..4`; Stage `S2` should add embedded-clause role queries. |

### Recommended Remediation Path (Preserving Frozen Pre-Fresh Lock)
1. **Seal a superseding `REPORT_ADDENDUM.md` for `d431`** (never mutating locked files!) that explicitly downgrades `S0-4` to lossless `V`-storage/`R3`/anchor-invariance (with honest disclosure of the `0.000e+00` `C0`-bypass and CC degradation on `K`/`C0`), reports the `96.70% / 3.30%` `S0-6` attribution split and `in_vocab`/`novel_c_eq_0` strata, reports the `S0-3` `51.4% / 48.6%` split and `M = 64` self-fragmentation boundary, reports the `S0-2` unbundled factorial (`97.0%` `novelty_race`), and adds an honest `LEDGER.md` table marking Stage S0 as *mechanically earned (scope-calibrated), NOT `LEDGER`-closed*.
2. **Fix TWO architectural bugs BEFORE Stage `S1` (`d432`):**
   - **CC key-trace self-alienation:** Decouple familiarity recognition from repelled `K` (or bound key-trace angle / replace hard-repelled `K` with a continuous-time trace-coupled lateral homeostat) so `cc=True` does NOT cause hub self-fragmentation under tight capacity (`M=64`) or hurt live `C0` OOV recall (`Probe A`).
   - **Recalibrate `Probe B` for Stage `S1`:** Saturate capacity / introduce lag-growing interference and query-conditioned comparators so bare `S0` actually decays with `L` and `S1` `commit_slots` can be tested honestly.

VERDICT: MAJOR_ISSUES | 1 Blocking, 5 Major, 4 Minor
