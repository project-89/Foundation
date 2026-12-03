# Stage S10-A (`d442_learning_and_mouth_organ_integration`) — Dual-Family Adversarial Audit Addendum

**OFFICIAL STATUS: `REJECTED / DIAGNOSTIC-ONLY (0/4 CONFIRMATORY CREDIT)`**

- **Audit Date:** 2026-12-03
- **Audited Commits:** Commit 1 pre-fresh lock `ad77ac12f` (`17/17` SHA-256 verified) | Commit 2 sealed fresh `n = 20` `f86b2e902`
- **External Referee (Family A — Claude Opus 5.5 `[1m]` `xhigh`):** **`REJECT` (`2B / 6M / 6m`)** — verbatim archive in [`reviews/opus_r1_review.md`](reviews/opus_r1_review.md)
- **Internal Referee (Family B — Cold-Start Live-Probing Neon `xhigh`):** **`APPROVE_WITH_SCOPING` (`0B / 4M / 5m`)** — verbatim archive in [`reviews/neon_r1_review.md`](reviews/neon_r1_review.md)
- **Custody Rule:** Under the Dual-Family protocol, any external referee `REJECT` with unresolved blockers (`2B`) yields **0/4 confirmatory credit**. Zero locked code files or sealed fresh artifacts (`results_d442.json`, `audit_extract.json`, `REPORT.md`, `artifacts/py_pyo_parity.json`) have been edited; `run_d442.py --verify-lock` remains `17/17` intact.

---

## 1. Custody & Engineering Checks That Passed Cleanly

Both referees independently verified full cryptographic and statistical custody:
- `17/17` `PREREG_LOCK.json` hashes verified (`lock_sha256 = d71126a8...`); Commit 1 contained `0` fresh files and Commit 2 touched `0` locked files.
- Re-running the locked dev hyperparameter grid reproduced `selection_sha256 = fd18667f...` bit-for-bit.
- Independent `2^20` DP Wilcoxon + Holm (`m=4`) + BH-FDR (`m=8`) + Student-$t$ 95% CIs matched `audit_extract.json` to `1e-18`, with `0` duplicate secondaries.
- Bit-exact `python3 == python3 -O == results_d442.json` parity confirmed on fresh seeds.
- All `12` executed files had `0` bare `assert`s, `0` forbidden imports, `0` runtime `pickle` calls during full seed evaluation, and literal `0` `"argmax"` strings in `d442_body.py`.
- `B1` subcritical `mu_recall = -0.25` hollow (`j != i`) cure held at both `n_steps = 200` and `500` (`12/12` vs. `0/12` at `n_act = 1`, zero horizon artifact).
- `Neon M1` Haar `SO(64)` product-bundle vault verified (`max_geom_err = 2.26e-15`, `Q_true` `12/12` vs. `Q_wrong` `1/12`).
- Exact 5-block Energy-ODE FD gradchecks verified (`cos = 0.9999999994` MSE, `0.9999999996` reward; Mouth `cos(J) = 0.9999999983`).

---

## 2. Why `d442` Is Retracted (`2B / 6M` Live Counterfactual Findings)

Both referees independently executed live counterfactual probes showing that **two of the four primaries collapse to statistical ties (`p = 0.498` and `p = 0.694–0.760`)** under fair comparators, while the other two shrink substantially under fair compute/budget matching:

| Rung | Pre-Registered $\Delta$ | Fair Live Counterfactual (`n = 20` fresh) | Diagnosis & Lean 4 Root Cause |
|---|---:|---:|---|
| **`LM-3` (Opus `B1`, Neon `M2/M3`)** | `+0.461` | Uncapped with dev-tuned `wd_r = 0.5`: `0.8175–0.8267` vs. Capped `0.8221–0.8225` (**`p = 0.694 / 0.760`**, caps never bind: `g_loop = 0.11`). EP-legal `loss_type="mse"` scores **`0.9983`** Capped = Uncapped (`g_loop = 0.292`). | **FAIL (Blocker B1).** Fixed weak `wd = 1/12` + unbounded linear reward `L = -y · t` created runaway that strong isotropic decay or self-limiting MSE-EP eliminates without caps. True physical necessity of per-block spectral capping requires a **frequency-skewed reverberation/recruitment lower bound** (`f_fill / f_rare > g_crit / g_min`) where ANY single scalar `wd` either lets filler explode or kills rare-word self-sustaining recall. |
| **`LM-2` (Opus `B2`, Neon `M1`, Opus `M5`)** | `+0.081` | Byte-matched (`2,048 B`) 4-class **centroid replay** (`rf = 0.67`): `0.8581` vs. Protected `0.8629` (**`p = 0.498`**). Structure-agnostic Gram-Schmidt basis drops Protected to **`0.578`** (`-0.204` loss). Also exempted protected subspace from weight decay. | **FAIL (Blocker B2 + M5).** Comparing 48-sample denoised class-mean diffs (`4` vectors) against `4` noisy single exemplars on a `K = 4`-class task let `4` centroids equal a complete sufficient statistic of Day-1 (`B = K_1 · D`), while hard-coding antipodal pairs leaked task geometry. True information-theoretic separation requires **`K_1 > r` classes living in a rank-`r` subspace** (`B = r · D` bytes holds only `r/K_1` prototypes, while structure-agnostic rank-`r` PCA/QR basis protects all `K_1` classes simultaneously with identical weight decay!). |
| **`LM-1` (Opus `M3/M4`, Neon Clean)** | `+0.121` | Compute-matched 3-settle / 21-epoch Uncentered EP: **`+0.085`** (`18/2`, `p = 3.1e-5`) to `+0.135`. However, `StaticOverlay_On` used hand-set `ε = 2.4`; at `ε = 0.3`, HardOff vs. Overlay shrinks to `+0.014` (`p = 0.121`). | **SURVIVES (RE-SCOPED).** Centered vs. Uncentered finite-T EP survives compute matching (`+0.085`), while `StaticOverlay` requires an honest `ε` dose-response characterization (where `O(ε/β)` vs `O(β²)` scales with `ε/β`, matching Wave 22 Theorem 2`(a)`). |
| **`LM-4` (Opus `M1/M2`, Neon `M4`)** | `+0.185` | Best fixed `t <= 63` on dev is `t = 51` (`0.9583` vs. `1.0000`, **`+0.0417`**, `20/0`, `p = 1.91e-6`), because `t = 63` sits in a non-monotonic `n_lit = 2` trough (`0.8146`). Also `c_min = 0` achieves `1.000` at `51.5` ticks, and `n_lit == 1` matches the halting predicate (`argmax(amps)` hits `0.997` at `t = 63`). | **SURVIVES (RE-SCOPED).** Adaptive halting genuinely beats every fixed `t <= 63` (`20/20`) and continuous `y_out` cosine (`0.9604`), but the `+0.185` margin was 4.4× magnified by the `n_lit = 2` trough, and `C_12 >= 0.80` needs a noisy/ambiguous regime where premature `c_min = 0` halting actually makes wrong commits! |
| **Gates (Opus `M6`)** | `8/8` | 4 of 8 empirical gates (`sign`, `n_act=1` hollow, noiseless Procrustes vault, `cap_ok` projection) are construction/analytic identities rather than empirical falsifiers. | Move analytic/construction invariants to `unit_checks` in all successor studies. |

---

## 3. Formal Lean 4 Path Forward (Wave 23 -> Cured Stage S10-A2)

Per the Living Mind protocol (*"When things fail, understand it in Lean"*), the mathematical root causes of `B1`, `B2`, `M2`, and `M3` are formalized first in **Wave 23 Lean 4** before designing the cured `LEARNING + MOUTH` successor:
1. **Isotropic Decay vs. Local Per-Block Spectral Saturation Impossibility Law (Cures `B1`):** For any two-block recurrent dynamics under Zipfian drive skew $f_{\text{fill}} / f_{\text{rare}} > g_{\text{crit}} / g_{\text{min}}$, NO single scalar isotropic weight decay $\lambda > 0$ can simultaneously keep filler below seizure ($g_{\text{fill}} < g_{\text{crit}}$) and rare words above sustained reverberation ($g_{\text{rare}} \ge g_{\text{min}}$), whereas local per-block norm saturation ($\|J_b\| \le g_{\max} < g_{\text{crit}}$) solves both simultaneously!
2. **Rank-$r$ Subspace Protection vs. Byte-Matched $r$-Prototype Replay Information-Theoretic Separation Law (Cures `B2` & `M5`):** For $K_1 > r$ classes occupying an $r$-dimensional subspace $\mathcal{U} \subset \mathbb{R}^D$, at exact byte budget $B = r D$ floats, structure-agnostic rank-$r$ subspace projection $P_\perp = I - U U^\top$ incurs $0$ orthogonal interference across all $K_1$ classes (with identical isotropic decay on all weights), whereas any $r$-prototype replay buffer can represent at most $r$ class prototypes, leaving $\ge K_1 - r$ classes exposed to catastrophic erasure under orthogonal/antipodal Day-2 shifts!
3. **Finite-Contrast Noisy Halting Necessity Law (Cures `M1` & `M2`):** Under continuous sensory/thermal noise where premature low-contrast (`c_min = 0`) single-crossing triggers false commits on ambiguous/rival inputs, a nonzero runner-up contrast threshold $c_{\min} > 0$ strictly lowers false-commit error at matched mean tick budget against BOTH the best fixed horizon $t^* \le \bar{t}$ (selected on dev) AND the `c_min = 0` ablation!
