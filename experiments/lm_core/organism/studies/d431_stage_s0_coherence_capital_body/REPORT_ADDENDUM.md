# Adversarial Audit-Calibrated Addendum — Stage S0 (`d431_stage_s0_coherence_capital_body`, Round 2)

> **SUPERSEDING INTERPRETATION NOTICE (Read-Only Preservation of Sealed Artifacts):** This addendum is generated 100% programmatically from [`reviews/neon_r2_diagnostics.json`](reviews/neon_r2_diagnostics.json) and **explicitly supersedes** the uncalibrated headline narrative in locked [`REPORT.md`](REPORT.md) (`CONFIRMED (6/6 PRIMARY HOLM CONFIRMED)`, `Sanity Gates: 16/16`, and `'zero-free-parameter'` prose) **without modifying any locked file or sealed confirmatory output** (`PREREG_LOCK.json`: **`23/23 ALL MATCH`**, SHA-256 `f1a89e0dcf17cc908ccf9c4259fdfe5a8634c674e5b9d4577df7b781f1169431`). The verbatim Round 1 independent adversarial audit is permanently archived at [`reviews/neon_xhigh_r1_review.md`](reviews/neon_xhigh_r1_review.md) (`VERDICT: MAJOR_ISSUES | 1 Blocking, 5 Major, 4 Minor`). All forensic probes are upgraded here to **full `n = 20` fresh disjoint seeds (`43111–43130`) / full `20` disjoint WikiText-2 `test` chunks**.

## 1. Audit-Calibrated Stage S0 Executive Scoreboard

- **Calibrated Primary Scoreboard (`S0-1..S0-6`, full `n = 20`):** **2/6 bulletproof (S0-1, S0-5), 1/6 scope-calibrated (S0-2: 96.7% novelty_race spare carving + bulletproof R3), 1/6 narrow/scope-calibrated (S0-6: 96.7% frozen zero_nn mix-only + 3.3% genuine 20/0/0 live S0 osc), 1/6 narrowed/fragile (S0-3: bundled PR-bar/CC, S5 retracted, catastrophic -30.2 pp All / -41.3 pp Rare M=64 collapse), 1/6 RETRACTED as live oscillator retrieval (S0-4 / B1: 0.0 diff bypassed C0 & body.K, CC hurts live C0 -7.4 pp 0/0/20)** (superseding `REPORT.md`'s uncalibrated `6/6 PRIMARY HOLM CONFIRMED`).
- **Calibrated Secondary BH-FDR (`S1..S12`, `q = 0.05`):** **`11/12` positive directional confirmations (`0` significant reversals)** arithmetically verified (`0/18` errors), with **`S5` retracted** (handicapped `Stat0.62`; exact matched `Stat0.8075 == UnregNoCC`), **`S6`/`S7` downgraded** (`0.0` `C0`-bypassed `V`-storage), **`S10` qualified** (`>50%` `<unk>` MRR contribution; `in_vocab` MRR non-significant), and **`S11` attributed** (`99.09%` frozen `zero_nn` Ear/Mouth).
- **Calibrated Implementation Sanity Gates:** **`15/16 non-tautological PASS (1 vacuous dead-code tautology: body_cc_monotone_violations_exact_zero)`** (`d431_body.py:427–429` dead-code tautology `m1`; line 427 rejection still enforces `1e-15` monotonicity).
- **Honest `LEDGER.md` Status (`MAJOR M5`):** **`EARNED (partial, scope-calibrated), NOT LEDGER-closed (4 COMPUTED mechanisms in d431_body.py)`** (`DESIGN 11.102`).
- **Pure Physics / Math / Geometry Hygiene:** Strictly Python stdlib + NumPy (`0` `scipy`, `0` ML/autograd/opt, `0` `pickle` runtime calls, `0` bare `assert`s across all 12 audited `.py` files, `0` `argmax` in `d431_body.py`, exact `0.0` `R3` zero-pickle state & noisy-rollout diff with 1-bit SHA-256 tamper rejection). Frozen WikiText-2 `test` is on its **5th sequential confirmatory look** (`d425/d427/d429/d430/d431`).

| Rung | Sealed `REPORT.md` | Audit-Calibrated Verdict | Receipt | Full-`n = 20` Forensic Summary |
|---|---|---|---|---|
| **`S0-1`** | `CONFIRMED` | **CONFIRMED (BULLETPROOF SURVIVOR)** | `D1` | 0 argmax, 1.0000 single-lit, 0/11,520 fallbacks; holds to 45 deg noise sigma=1.00 (0.9826 vs oracle 0.9936, 0 fallbacks). Clarifies train+recall NoLatInh (0.0924; step-1 lights 127.0/192 spares) vs recall-only gamma_inh=0 (0.9611). |
| **`S0-5`** | `CONFIRMED` | **CONFIRMED (BULLETPROOF SURVIVOR)** | `D1` | Verified bit-exact in isolated subprocess with empty language cache (_FROZEN_EAR_MOUTH_CACHE == {}), 0.0 R3 byte diff, 1.0000 single-lit, 0/11,520 fallbacks. |
| **`S0-2`** | `CONFIRMED` | **CONFIRMED (SCOPE-CALIBRATED — novelty_race SPARE CARVING)** | `D4` | R3 zero-pickle persistence is bulletproof (0.0 state & rollout diff, 1-bit tamper rejected). Full n=20 unbundled 2x2 factorial proves 96.7% of +0.5352 Joint gain comes from novelty_race spare carving in overprovisioned M=192, NOT trace-norm maturity (2.7%; null Joint at forced-collision M=48). |
| **`S0-6`** | `CONFIRMED` | **CONFIRMED NARROWLY (96.7% FROZEN / 3.3% LIVE OSC)** | `D5` | 96.70% of NLL gain comes from frozen zero_nn linear mix (NoOsc); live S0 oscillator bank adds genuine 20/0/0 (p=1.91e-6) but small +0.000888 nats (3.30%, -0.175 PPL) and +0.000001 Top-1 (p=1.0). Discloses in_vocab null MRR, in_vocab Top-5 regression, novel_c_eq_0 MRR 0/0/20 regression, and <unk>-driven S10 MRR (77.4%). |
| **`S0-3`** | `CONFIRMED` | **NARROWED / FRAGILE (CATASTROPHIC COLLAPSE AT TIGHT M=64)** | `D3` | Bundled 48.6% PR-bar + 51.4% CC repulsion (pure CC p=0.0374 CI crossing 0; Hub/Rare n.s.); S5 retracted (Stat0.8075 == UnregNoCC exact 0.0 diff). At tight M=64 (20x/1x, jit=0.25, n=20), asymmetric CC key repulsion causes catastrophic -0.3023 All / -0.4133 Rare collapse (0/0/20, p=1.9073e-06) via hub duplicate hoarding. |
| **`S0-4`** | `CONFIRMED` | **RETRACTED AS LIVE OSCILLATOR RETRIEVAL (BLOCKING B1)** | `D2` | 0.000e+00 diff vs sym_mahal_direct_oracle across all 20 seeds x 9 metrics (bypassed C0 & body.K). Using body.K crashes MRR 0.4428->0.2703 (0/0/20); full n=20 live C0 proves cc=True hurts true C0 recall by -0.0742 64-way Top-1 (0/0/20 for cc=True, p=1.9073e-06) and -0.0599 full-38,494 mouth MRR. Downgraded to lossless V-storage + R3 + 0.0 anchor drift. With cc=False, live C0 SymMahal vs Unwhitened 64-way Top-1 delta = +0.0261 (15/3/2, p=0.000214). |

## 2. `D1` — Lock, Purity, `0/18` Arithmetic, `LEDGER.md` Classification (`M5`), Dead-Code (`m1–m2`) & `S0-1`/`S0-5` Stress (`m3`)

- **Cryptographic Lock & Purity:** `PREREG_LOCK.json` verified **`23/23 ALL MATCH`** (`0` mismatches); `audit_pure_physics_ast()` **`clean = True`** across all **`12`** `.py` files (including `reviews/run_neon_r2_diagnostics.py`, `0` bare asserts, `0` `argmax` in `d431_body.py`, `0` forbidden imports/identifiers); live subprocess `sys.modules` + `sys.setprofile` confirms **`0`** `scipy`/ML/autograd/opt hits and **`0`** runtime `pickle` calls.
- **Exact Statistical & Disjointness Re-Verification:** **`0/18` arithmetic discrepancies** across all 6 primary Holm + 12 secondary Directional-BH contrasts recomputed from raw arm outputs; independent Simpson quadrature ($N = 20{,}000$) verifies `|F_{t_19}(2.093024054408263) - 0.975| = 3.442e-15`; cross-seed disjointness exact (`S0-1`: `1920/1920`; `S0-4`: `1280/1280`).
- **Live Physical Invariants & Isolated `S0-5`:** Analytic Riemannian gradient of $\log C_p$ (`d431_body.py:403–408`) matches central finite differences to max relative error **`9.211e-09`**; unlit register max drift across 96 CC steps = **`0.0`**; `R3` byte persistence (`265363` bytes) achieves **`0.0`** state diff, **`0.0`** 10-step noisy rollout diff, and 1-bit SHA-256 tamper rejection = **`True`**. Sealed `query_recall` 2nd-pass fallback firings: `S0-1` **`0/11520`**, `S0-2` **`0/17280`**, `S0-3` **`0/10240`**, `S0-5` **`0/11520`**, `S0-4` `4/3565` (mean `0.2/seed`). Isolated subprocess `S0-5` (`seed 43111`) confirms `_FROZEN_EAR_MOUTH_CACHE == {}` (`cache_empty = True`) and exact bit match `top1 = 0.932292`.
- **Dead-Code Tautology (`m1`) & Docstring Mismatch (`m2`):** Confirmed `d431_body.py:427–429` (`if logC_cand >= logC - 1e-15:` enclosing `if logC_cand < logC - 1e-12:`) is algebraically unsatisfiable, reducing non-tautological sanity gates to **`15/16`** (monotonicity up to `1e-15` remains enforced by L427 rejection). Confirmed `d431_body.py:31` docstring states `p = 0.5` while `BodyConfig.cc_p = 0.20` (`L97`).

### 2.1 Honest `LEDGER.md` Mechanism Classification (`MAJOR M5` — NOT `LEDGER`-Closed)

| Mechanism (`LivingMindS0Body`) | Location | `LEDGER` Category | Forensic Assessment |
|---|---|---|---|
| Stuart-Landau + lit-only lateral-inhibition ODE (C0) | `d431_body.py:286-350` | **PHYSICS** | Genuine continuous-time exponential rate-step ODE; zero argmax or index routing. |
| Amplitude-weighted physical mouth superposition | `d431_body.py:352-364` | **PHYSICS** | Pure normalize(sum 1[p_r > theta_lit] p_r v_r). |
| Local lit-only Hebbian trace accumulation (C1) | `d431_body.py:522-540` | **PHYSICS** | Strictly local on lit registers; maturity = ||T_r^key||; exact 0.0 unlit drift. |
| Local maturity population gating (in_use_mask) | `d431_body.py:248-250,472,486` | **PHYSICS / BROADCAST** | Membership depends solely on local ||T_r^key|| > 0.20 under uniform population bias broadcasts. |
| Novelty-quench spare release (if not np.any(lit)) | `d431_body.py:481-492` | **BROADCAST** | Global scalar zero-lit broadcast releasing spares (LEDGER.md §2). |
| Inter-cue _clear_gap hard state reset | `d431_body.py:281-284` | **COMPUTED** | Directly overwrites self.w with Gaussian noise rather than continuous decoupled gap decay (LEDGER.md §1). |
| Self-consistent h_bar from Python Frobenius norm ||K_act^T K_act||_F^2 | `d431_body.py:262-280` | **COMPUTED** | Exact Python covariance Frobenius norm + 3 clamp/margin constants (0.22, 0.68, 0.94), not a slow homeostatic ODE. |
| query_recall feedforward mean + 1.5*std + 2-pass retry | `d431_body.py:578-600` | **COMPUTED** | Computes 2nd moment np.std(h_pos) with cap 0.75 + 0.35 and conditional Python retry pass (0 firings in S0-1/2/3/5). |
| _cc_consolidate_lit_registers 8-step speculative backtracking | `d431_body.py:366-444` | **COMPUTED** | Speculative accept/reject backtracking line search over global log C_p with rollback, adaptive eta (1.2x/0.5x, [1e-4,0.4]), gn+0.1 damping, and tuned cc_p=0.20 (not zero-free-parameter). |

### 2.2 `S0-1` Full `n = 20` Recall-Only vs Train+Recall `gamma_inh = 0` & Extreme `45°` Noise Sweep (`m3`)

- **Mechanistic Clarification (`m3`):** Sealed `NoLatInh_Body` (`0.0924`) sets `gamma_inh = 0.0` during BOTH training and recall; on presentation #1 it lights **`127.0 ± 6.7 / 192`** spares simultaneously and saturates `192.0/192` registers. Setting `gamma_inh = 0.0` during **recall-only** on a cleanly trained `b_phys` yields **`0.9611 ± 0.0227`** Top-1 (`single_lit = 1.55%`, `multi_lit = 98.45%`). `S0-1` reproduction error at `sigma = 0.28`: `0.0e+00`.

| `S0-1` Sphere Noise `sigma` (`n = 20` Fresh Seeds) | Expected `cos` | `PhysBody` Top-1 | `ArgmaxOracle` Top-1 | `Phys − Oracle` ± SD | 2nd-Pass FB (`20` Seeds) |
|---:|---:|---:|---:|---:|---:|
| `0.28` | `0.9630` | `0.9917 ± 0.0071` | `0.9938 ± 0.0119` | `-0.0021 ± 0.0125` | `0 / 5760` |
| `0.45` | `0.9119` | `0.9918 ± 0.0068` | `0.9938 ± 0.0119` | `-0.0019 ± 0.0123` | `0 / 5760` |
| `0.65` | `0.8384` | `0.9899 ± 0.0086` | `0.9938 ± 0.0119` | `-0.0038 ± 0.0126` | `0 / 5760` |
| `0.85` | `0.7619` | `0.9868 ± 0.0093` | `0.9938 ± 0.0119` | `-0.0069 ± 0.0134` | `0 / 5760` |
| `1.00` | `0.7071` | `0.9826 ± 0.0105` | `0.9936 ± 0.0118` | `-0.0109 ± 0.0134` | `0 / 5760` |

## 3. `D2` — `S0-4` (`Probe A`) Full `n = 20` Live `C0` Retrieval & CC Self-Alienation Autopsy (`BLOCKING B1` — RETRACTED)

- **Exact `C0`/`body.K` Bypass Proof (`n = 20`, `3565` Held-Out OOV Queries, Repro Err `c0 = 0.0e+00`, `K = 0.0e+00`):** Across ALL `20` fresh seeds × ALL `9` metrics, **`max |s0_oscillator_sym_mahal − sym_mahal_direct_oracle| = 0.000e+00`**! `body.V` copies `Z_sym_in` verbatim (`max|V − Z_in| = 1.110e-16`), and `_extract_uw_from_body` bypasses both `C0` competition and `body.K` via an external `word_id -> reg_id` table. When `body.K` is used directly, Full-`38,494` MRR crashes **`0.442803 -> 0.270281`** (`-0.172522`, `0/0/20`, `p = 1.9073e-06`), falling `-0.152407` below unwhitened `V` (`0/0/20`). **`S0-4` is formally RETRACTED as a live oscillator retrieval claim** and downgraded strictly to lossless `V`-storage + `R3` persistence + `0.0` anchor drift.

### 3.1 Full `n = 20` TRUE End-to-End Live `C0` Retrieval (`SymMahal` vs `Unwhitened` × `cc=True` vs `cc=False`)

| Live `C0` Arm (ALL `20` Fresh Seeds, `3,565` Queries) | `mean cos(K,V)` (`∠°`) | Bank `PR` | Direct `body.K` Full MRR | Live `C0` `64`-Way Top-1 / MRR | Live `C0` Full-`38,494` Mouth Top-1 / MRR | Live `C0` Strict-vs-Anchors Top-1 / MRR | 2nd-Pass FB |
|---|---:|---:|---:|---:|---:|---:|---:|
| `SymMahal (cc=True)` [S0] | `0.9232` (`22.6°`) | `15.78` | `0.2703` | `0.2304 / 0.3437` | `0.2304 / 0.3409` | `0.2171 / 0.2202` | `4` |
| **`SymMahal (cc=False)`** | `0.9967` (`4.6°`) | `3.47` | `0.4398` | `0.3046 / 0.4036` | `0.3046 / 0.4008` | `0.2925 / 0.2958` | `352` |
| `Unwhitened (cc=True)` | `0.9223` (`22.7°`) | `10.70` | `0.2646` | `0.2072 / 0.3202` | `0.2072 / 0.3180` | `0.1977 / 0.1995` | `5` |
| **`Unwhitened (cc=False)`** | `0.9964` (`4.9°`) | `2.69` | `0.4181` | `0.2785 / 0.3810` | `0.2785 / 0.3786` | `0.2687 / 0.2713` | `421` |

### 3.2 Full `n = 20` Paired Wilcoxon Tests: Asymmetric CC Self-Alienation Cost vs Symmetric `W = G^{-1/2}` Lift

| Paired Full-`n = 20` Contrast (`Probe A` Live `C0`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `SymMahal`: `cc=False − cc=True` (`mean cos(K,V)`) | `+0.073505 ± 0.003330` | `[+0.071946, +0.075063]` | `20/0/0` | `1.9073e-06` |
| `SymMahal`: `cc=False − cc=True` (Live `C0` `64`-Way Top-1) | `+0.074188 ± 0.034557` | `[+0.058014, +0.090361]` | `20/0/0` | `1.9073e-06` |
| `SymMahal`: `cc=False − cc=True` (Live `C0` `64`-Way MRR) | `+0.059839 ± 0.021465` | `[+0.049793, +0.069885]` | `20/0/0` | `1.9073e-06` |
| `SymMahal`: `cc=False − cc=True` (Live `C0` Full-`38,494` Mouth MRR) | `+0.059853 ± 0.021452` | `[+0.049813, +0.069893]` | `20/0/0` | `1.9073e-06` |
| `SymMahal`: `cc=False − cc=True` (Live `C0` Strict-vs-Anchors MRR) | `+0.075610 ± 0.035430` | `[+0.059028, +0.092192]` | `20/0/0` | `1.9073e-06` |
| `SymMahal`: `cc=False − cc=True` (Direct `body.K` Full-`38,494` MRR) | `+0.169534 ± 0.040544` | `[+0.150559, +0.188509]` | `20/0/0` | `1.9073e-06` |
| `Unwhitened`: `cc=False − cc=True` (Live `C0` `64`-Way Top-1) | `+0.071352 ± 0.045767` | `[+0.049932, +0.092771]` | `19/0/1` | `3.8147e-06` |
| `Unwhitened`: `cc=False − cc=True` (Live `C0` Strict-vs-Anchors MRR) | `+0.071865 ± 0.046587` | `[+0.050061, +0.093668]` | `19/0/1` | `3.8147e-06` |
| **With `cc=False`: `SymMahal − Unwhitened` (Live `C0` `64`-Way Top-1)** | `+0.026059 ± 0.027186` | `[+0.013336, +0.038783]` | `15/3/2` | `0.000214` |
| **With `cc=False`: `SymMahal − Unwhitened` (Live `C0` Full-`38,494` Mouth MRR)** | `+0.022170 ± 0.019831` | `[+0.012889, +0.031451]` | `17/0/3` | `8.2016e-05` |
| **With `cc=False`: `SymMahal − Unwhitened` (Live `C0` Strict-vs-Anchors MRR)** | `+0.024435 ± 0.027805` | `[+0.011422, +0.037449]` | `16/0/4` | `0.000322` |
| **With `cc=False`: `SymMahal − Unwhitened` (Direct `body.K` Full-`38,494` MRR)** | `+0.021742 ± 0.011223` | `[+0.016489, +0.026994]` | `20/0/0` | `1.9073e-06` |

## 4. `D3` — `S0-3` Full `n = 20` Attribution, `Stat0.8075` Identity & Tight-Budget (`M = 64`) Hub Self-Fragmentation (`MAJOR M2`)

- **Exact `Stat0.8075 == UnregNoCC` Identity (`S5` Retracted):** When `pr_bar_enabled = False`, `_self_consistent_fam_bar` computes `1.0 - 0.22 * (1.0 - 1.0/sqrt(64)) == 0.8075` constantly; live execution across all 20 fresh seeds confirms **`max |Stat0.8075 − UnregNoCC| = 0.0`** (mean `0.971680` vs handicapped `Stat0.62` `0.842188`).

### 4.1 Sealed Default Regime (`M = 96, 10x/2x, jit = 0.14`, Full `n = 20`) — Bundled `PR`-Bar vs CC Repulsion Split

| `S0-3` Metric (`n = 20`) | Total (`CC+PRbar − UnregNoCC`) | Pure CC (`CC+PRbar − PRbarOnly`) | Pure `PR`-Bar (`PRbarOnly − UnregNoCC`) | Share (`CC / PR-Bar`) |
|---|---:|---:|---:|---:|
| **All Top-1** | `+0.007227` (`15/4/1`, `p=0.000275`) | `+0.003711` (`13/5/2`, `p=0.037415`) | `+0.003516` (`7/10/3`, `p=0.062500`) | `51.4% / 48.6%` |
| **Hub Top-1** | `+0.021094` (`8/12/0`, `p=0.007812`) | `+0.008594` (`9/9/2`, `p=0.154297`) | `+0.012500` (`7/10/3`, `p=0.035156`) | `40.7% / 59.3%` |
| **Rare Top-1** | `+0.003385` (`7/12/1`, `p=0.062500`) | `+0.000781` (`7/9/4`, `p=0.882812`) | `+0.002604` (`4/14/2`, `p=0.343750`) | `23.1% / 76.9%` |
| All Cosine | `+0.003090` (`17/2/1`, `p=0.000671`) | `+0.002661` (`14/2/4`, `p=0.004745`) | `+0.000429` (`8/5/7`, `p=0.561401`) | `86.1% / 13.9%` |
| Bank `PR` | `+15.490856` (`20/0/0`, `p=1.9073e-06`) | `+15.609846` (`20/0/0`, `p=1.9073e-06`) | `-0.118990` (`10/0/10`, `p=0.329983`) | `100.8% / -0.8%` |
| Bank `C_p` | `+12.009065` (`20/0/0`, `p=1.9073e-06`) | `+11.220689` (`20/0/0`, `p=1.9073e-06`) | `+0.788376` (`15/0/5`, `p=0.009436`) | `93.4% / 6.6%` |
| `mean_cos(k, t_hat)` | `-0.029257` (`0/0/20`, `p=1.9073e-06`) | `-0.029257` (`0/0/20`, `p=1.9073e-06`) | `+0.000000` (`0/20/0`, `p=1.000000`) | `100.0% / -0.0%` |
| Active Regs | `+1.800000` (`14/6/0`, `p=0.000122`) | `+1.250000` (`10/9/1`, `p=0.005859`) | `+0.550000` (`9/11/0`, `p=0.003906`) | `69.4% / 30.6%` |

### 4.2 Full `n = 20` Tight-Budget Hub Self-Fragmentation Stress (`M = 64, 20x/1x, jit = 0.25, pnoise = 0.65`)

| Arm (`M = 64`, `16` Hubs + `48` Rares, Full `n = 20`) | All Top-1 ± SD | Hub Top-1 | Rare Top-1 | `mean_cos(k, t_hat)` | Bank `PR` | Active Regs | Hub Recruits (Ideal `16`) | Rare Recruits (Ideal `48`) | Rares Starved (Bank Full) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`CC+PRbar` (S0)** | `0.6639 ± 0.0874` | `0.9594` | `0.5659` | `0.9470` | `19.40` | `64.00` | `41.75` | `22.25` | `25.55` |
| `PRbarOnly` | `0.9406 ± 0.0391` | `0.9461` | `0.9375` | `1.0000` | `15.48` | `63.60` | `18.15` | `45.45` | `1.75` |
| **`UnregNoCC` (`== Stat0.8075`)** | `0.9662 ± 0.0194` | `0.9344` | `0.9792` | `1.0000` | `16.59` | `62.65` | `15.50` | `47.15` | `0.00` |

- **Full `n = 20` Collapse Statistics (`CC+PRbar − UnregNoCC` at `M = 64`):** All Top-1 = **`-0.3023 ± 0.0920`** (`0/0/20`, `p = 1.9073e-06`); Rare Top-1 = **`-0.4133 ± 0.1258`** (`0/0/20`, `p = 1.9073e-06`); excess Hub Recruits = **`+26.25`** (`41.75` vs `15.50`); Rares Starved = **`+25.55`** (`25.55` vs `0.00`). **Exact same asymmetric key-query self-alienation mechanism as `D2` (`B1`)!**

## 5. `D4` — `S0-2` Full `n = 20` Unbundled `2×2` Factorial (`M = 192` & Tight `M = 48`, `MAJOR M3`)

- **Exact Reproduction (`M = 192`):** Max error vs sealed `results_d431.json` across `Canonical`, `FixedPool_Hebb`, and `Unprotected_Control` = **`0.0e+00`**.
- **Attribution Split (`M = 192`, Full `n = 20`):** Of `S0-2`'s total **`+0.535243`** Joint A+B Top-1 gain: (1) **`novelty_race` spare carving alone** (`NovOnly_EMA05 − Unprotected`) delivers **`+0.517535`** (**`96.69%`**, `20/0/0`, `p = 1.9073e-06`); (2) **trace-norm maturity** (`NoCC_Only − NovOnly_EMA05`) adds only **`+0.014583`** (**`2.72%`**, `p = 3.8147e-06`); (3) **CC repulsion** (`Canonical − NoCC_Only`) adds **`+0.003125`** (**`0.58%`**, `p = 0.014648`).
- **Forced-Collision Tight Capacity (`M = 48` for `96` Concepts, Full `n = 20`):** Trace-norm maturity (`NoCC_Only` vs `NovOnly_EMA05`) yields **`+0.001389`** Joint A+B (`9/3/8`, `p = 0.844070`), trading **`+0.0413`** Set A retention (`p = 0.005630`) for **`-0.0424`** Set B acquisition (`p = 0.012558`).

| `S0-2` Unbundled Arm (Full `n = 20`) | `nov` / `ema` / `cc` | `M = 192` Joint / Set A / Set B | `M = 192` Active Regs | `M = 48` Joint / Set A / Set B |
|---|---|---:|---:|---:|
| `Canonical` (`s0_physical_body_cc`) | `T / 0.0 / T` | `0.9899 / 0.9913 / 0.9878` | `95.1 / 192` | `0.5033 / 0.4642 / 0.5420` |
| `NoCC_Only` | `T / 0.0 / F` | `0.9868 / 0.9872 / 0.9844` | `94.8 / 192` | `0.5012 / 0.4514 / 0.5490` |
| **`NovOnly + EMA=0.5` (unbundled!)** | **`T / 0.5 / F`** | `0.9722 / 0.9774 / 0.9694` | `192.0 / 192` | `0.4998 / 0.4101 / 0.5913` |
| `FixedPool_Hebb` (sealed) | `F / 0.0 / F` | `0.4253 / 0.4722 / 0.3799` | `40.6 / 192` | `0.2845 / 0.3319 / 0.2361` |
| `Unprotected_Control` (sealed) | `F / 0.5 / F` | `0.4547 / 0.2948 / 0.6146` | `42.7 / 192` | `0.2988 / 0.1358 / 0.4615` |

## 6. `D5` — `S0-6` (`Probe D`) Full `20`-Chunk Live-Oscillator Attribution & All-Strata Transparency (`MAJOR M1`)

- **Frozen vs Live Oscillator Split (`20` WT2 `test` Chunks, `231404` Continuations):** Live `S0` oscillator bank fires on **`11483/231404` (`4.96%`)** of all tokens (`10.53%` of `109104` content queries; `42727` online writes). Frozen `zero_nn` Ear/Mouth (`NoOsc`) delivers **`96.70%`** of the `S0-6` NLL win (`203.81 -> 198.64` PPL, `-5.170` PPL); the live `S0` oscillator adds a genuine **`20/0/0` (`p = 1.9073e-06`)** but small **`+0.000888` nats (`3.30%`, `-0.175` PPL)**, `+0.000001` Top-1 (`p = 1.000000`), and `+0.000011` MRR (`15/0/5`, `p = 0.002785`).
- **`<unk>` Contribution to `S10` `all`-Token MRR:** Token-weighted `all` MRR gain = `+0.000248`; **`<unk>` tokens (`4.64%` of stream, `ΔMRR = +0.004125`) generate `77.4%`** of `S10`'s `all` MRR gain, while `in_vocab` (`95.36%` of stream, `ΔMRR = +0.000059`) is non-significant (`p = 0.277355`) and contributes `22.6%`.

### 6.1 Full `20`-Chunk 3-Way Attribution (`TOTAL` = `Frozen NoOsc` + `Live S0 Oscillator`)

| Stratum & Metric (`20` WT2 `test` Chunks) | TOTAL (`S0Mix − MKN3+Cache`) | FROZEN (`NoOsc − MKN3+Cache`) | LIVE `S0` OSC (`S0Mix − NoOsc`) | Share (`Frozen / Live`) |
|---|---:|---:|---:|---:|
| **`all` NLL gain (`S0-6`)** | `+0.026879` (`20/0/0`, `p=1.9073e-06`) | `+0.025991` (`20/0/0`, `p=1.9073e-06`) | `+0.000888` (`20/0/0`, `p=1.9073e-06`) | `96.70% / 3.30%` |
| `all` Top-1 (`S9`) | `+0.000041` (`9/5/6`, `p=0.561401`) | `+0.000040` (`10/4/6`, `p=0.561890`) | `+0.000001` (`1/18/1`, `p=1.000000`) | `97.56% / 2.44%` |
| `all` MRR (`S10`) | `+0.000255` (`17/0/3`, `p=0.000851`) | `+0.000244` (`16/0/4`, `p=0.001209`) | `+0.000011` (`15/0/5`, `p=0.002785`) | `95.69% / 4.31%` |
| `novel_in_vocab_content` NLL (`S11`) | `+0.139693` (`20/0/0`, `p=1.9073e-06`) | `+0.138424` (`20/0/0`, `p=1.9073e-06`) | `+0.001270` (`20/0/0`, `p=1.9073e-06`) | `99.09% / 0.91%` |
| `repeat_c_gt_0` NLL | `-0.002385` (`7/0/13`, `p=0.153646`) | `-0.003190` (`7/0/13`, `p=0.063723`) | `+0.000804` (`20/0/0`, `p=1.9073e-06`) | Osc rescues part of NoOsc loss |
| `in_vocab` NLL | `+0.029557` (`20/0/0`, `p=1.9073e-06`) | `+0.028624` (`20/0/0`, `p=1.9073e-06`) | `+0.000933` (`20/0/0`, `p=1.9073e-06`) | `96.84% / 3.16%` |

### 6.2 Complete Transparent All-Strata Table (`S0Mix` vs `MKN3+Cache`, ALL `20` Chunks)

| Stratum (`n`, `%`) | NLL Gain (`W/T/L`, `p`) | Top-1 Δ (`W/T/L`, `p`) | Top-5 Δ (`W/T/L`, `p`) | MRR Δ (`W/T/L`, `p`) |
|---|---:|---:|---:|---:|
| `all` (`231404`, `100.0%`) | `+0.026879` (`20/0/0`, `p=1.9073e-06`) | `+0.000041` (`9/5/6`, `p=0.561401`) | `+0.000081` (`10/1/9`, `p=0.515278`) | `+0.000255` (`17/0/3`, `p=0.000851`) |
| `in_vocab` (`220664`, `95.4%`) | `+0.029557` (`20/0/0`, `p=1.9073e-06`) | `-0.000041` (`9/3/8`, `p=0.746658`) | `-0.000391` (`3/2/15`, `p=0.014282`) | `+0.000053` (`14/0/6`, `p=0.277355`) |
| `repeat_c_gt_0` (`180156`, `77.9%`) | `-0.002385` (`7/0/13`, `p=0.153646`) | `+0.000136` (`12/2/6`, `p=0.264526`) | `+0.000338` (`13/1/6`, `p=0.031662`) | `+0.000459` (`18/0/2`, `p=6.2943e-05`) |
| `novel_c_eq_0` (`51248`, `22.1%`) | `+0.127623` (`20/0/0`, `p=1.9073e-06`) | `-0.000231` (`1/9/10`, `p=0.006836`) | `-0.000841` (`1/2/17`, `p=0.000328`) | `-0.000415` (`1/0/19`, `p=3.8147e-06`) |
| `novel_in_vocab_content` (`46514`, `20.1%`) | `+0.139693` (`20/0/0`, `p=1.9073e-06`) | `-0.000171` (`1/10/9`, `p=0.013672`) | `-0.000513` (`1/5/14`, `p=0.000305`) | `-0.000260` (`0/0/20`, `p=1.9073e-06`) |
| `unk_target` (`10740`, `4.6%`) | `-0.029349` (`0/0/20`, `p=1.9073e-06`) | `+0.000329` (`9/4/7`, `p=0.781952`) | `+0.008416` (`18/0/2`, `p=0.001017`) | `+0.002905` (`14/0/6`, `p=0.013617`) |

## 7. `D6` — `Probe B` Saturation Diagnosis, Full `n = 20` `M = 12` Stage `S1` Blueprint (`MAJOR M4`) & `Probe C` (`m4`)

- **Why Sealed `Probe B` (`M = 32, n_steps = 50`) Is Flat Across `L = 16, 64, 128` (`repro_err = 0.0e+00`):** Full `n = 20` instrumentation (`320` trials/lag) exposes **TWO compounding defects**: (1) truncating `n_steps` from canonical `90` down to `50` (`d431_probes.py:1366`) causes **`19.4%–16.9%` immediate zero-lit initial encoding failure (`q_reg == -1`)** right at `t = 0..3` before ANY distractor arrives (explaining almost all ~19% misses!); and (2) `M = 32` never fills (`12.02` -> `22.92` -> **`27.50 / 32`** active; full on only **`0.6%`** of `L = 128` trials), so true distractor overwriting is only **`2.2%`** at `L = 128` and lag decay is flat (`L16 − L128 = -0.0094`, `p = 0.989746`). Moreover, `d431_probes.py:1417 (ValTuned_DecayingEMA) and L1438 (Symbolic_2Scale_Cache) never receive e_query.`
- **Recalibrated Saturated-Bank Stage `S1` Blueprint (`M = 12, canonical n_steps = 90`, Full `n = 20`, `320` Trials/Lag):** Restoring canonical `n_steps = 90` eliminates zero-lit initial encoding failure (`0.0%` unencoded across all lags), saturates `M = 12` (`100.0%` full at `L = 128`), and produces a **genuine, monotonic lag-decay forgetting curve**: `M=12 (cc=True)` decays **`0.8313 -> 0.3531 -> 0.2750`** (`L16 − L128 = +0.5563`, `20/0/0`, `p = 1.9073e-06`); `M=12 (cc=False)` decays **`0.8500 -> 0.4281 -> 0.3500`** (`L16 − L128 = +0.5000`, `19/0/1`, `p = 3.8147e-06`); and the query-conditioned distributed baseline `QueryCond_DecayingHebbianMatrix` decays cleanly (`0.5531 -> 0.0813 -> 0.0719`), while `QueryCond_BigramCache` (`1.000`) demonstrates why Stage `S1` should also include conflicting entity-value updates in the intervening span.

| Lag `L` (`320` Trials/Lag, `n = 20`) | Orig `M=32, 50st` Top-1 (`in_use`, `unenc%`, `dist_ow%`) | Blueprint `M=12, 90st (cc=T)` Top-1 (`%full`, `dist_ow%`) | Blueprint `M=12, 90st (cc=F)` Top-1 (`%full`, `dist_ow%`) | `QueryCond_Hebbian` Top-1 / MRR | `QueryCond_BiCache` Top-1 | Sealed Uncond EMA / 2Scale |
|---:|---|---|---|---|---:|---|
| `L = 16` | `0.8031` (`12.0/32`, `19.4%`, `0.3%`) | **`0.8313`** (`94.1%`, `23.8%`) | **`0.8500`** (`94.1%`, `19.7%`) | `0.5531 / 0.6516` | `1.0000` | `0.0187 / 0.2625` |
| `L = 64` | `0.8187` (`22.9/32`, `18.4%`, `0.3%`) | **`0.3531`** (`100.0%`, `72.2%`) | **`0.4281`** (`100.0%`, `65.9%`) | `0.0813 / 0.1795` | `1.0000` | `0.0094 / 0.1219` |
| `L = 128` | `0.8125` (`27.5/32`, `16.9%`, `2.2%`) | **`0.2750`** (`100.0%`, `81.9%`) | **`0.3500`** (`100.0%`, `76.6%`) | `0.0719 / 0.1539` | `1.0000` | `0.0219 / 0.0719` |

- **`Probe C` Baseline Ledger (`m4`, READY for Stage `S2`):** Verified strictly zero-oracle (`zero_oracle_index_splits = True`), strictly commuting `SO(2)^32` control (`max_comm = 5.579e-16`, `0.0000` joint acc across `L = 1..4`). **Stage `S2` (`WIRE`) upgrade:** Add embedded-clause role queries (ents[2*lv] vs ents[2*lv+1] for lv >= 1) so shallow primacy/recency heuristics cannot game L >= 2.

## 8. `D7` — Complete `10/10` Resolution Matrix (`reviews/neon_xhigh_r1_review.md`: `1B, 5M, 4m`) & Pre-`S1` Design Blueprint

| ID | Severity | Receipt | Audit-Calibrated Disposition (`n = 20`) |
|---|---|---|---|
| **B1** | `BLOCKING` | `D2` | ACCEPTED & RESOLVED (S0-4 RETRACTED AS LIVE OSCILLATOR RETRIEVAL): Verified 0.000e+00 diff vs sym_mahal_direct_oracle across all 20 seeds x 9 metrics; body.K crashes -0.1725 MRR (0/0/20); upgraded live C0 cc=True vs cc=False ablation to ALL 20 fresh seeds confirming asymmetric CC repulsion bends K ~23 deg away from V and destroys live C0 retrieval (cc=True vs cc=False: -0.0742, 0/0/20, p=1.9073e-06). |
| **M1** | `MAJOR` | `D5` | ACCEPTED & RESOLVED: Full 20-chunk attribution archived (96.70% frozen NoOsc vs 3.30% genuine 20/0/0 live S0 osc); complete all-strata table exposes in_vocab null MRR (p=0.277355), in_vocab Top-5 regression (p=0.014282), novel_in_vocab_content MRR 0/0/20 regression, and 77.4% <unk> share of S10 MRR. |
| **M2** | `MAJOR` | `D3` | ACCEPTED & RESOLVED: Full n=20 attribution splits S0-3 into 48.6% PR-bar / 51.4% CC repulsion (Hub/Rare n.s.); proved Stat0.8075 == UnregNoCC (0.0 diff, retracting S5); upgraded tight-budget M=64 stress to ALL 20 fresh seeds confirming catastrophic -0.3023 All / -0.4133 Rare self-fragmentation collapse (41.8 hub recruits vs 16 ideal, 25.6/48 rares starved). |
| **M3** | `MAJOR` | `D4` | ACCEPTED & RESOLVED: Upgraded unbundled 2x2 factorial to ALL 20 fresh seeds at both M=192 and M=48: novelty_race accounts for 96.69% of S0-2's Joint gain (trace maturity 2.72%, CC 0.58%); at tight M=48 trace maturity yields null Joint gain (+0.0014, p=0.844070). |
| **M4** | `MAJOR` | `D6` | ACCEPTED & RESOLVED: Upgraded Probe B M=32 (n_steps=50) anatomy to ALL 20 seeds exposing TWO compounding bugs: (a) truncated n_steps=50 causes 19.4% immediate zero-lit encoding failure at t=0..3, and (b) M=32 never saturates (27.50/32 at L=128, distractor overwrite=2.2%, flat L16->L128 delta -0.0094), plus unconditioned comparators. Full n=20 Stage S1 blueprint (M=12, canonical n_steps=90) achieves 0% zero-lit encoding loss, saturates 12/12, and produces a genuine lag-decay wall (0.8313 -> 0.3531 -> 0.2750) + query-conditioned baselines. |
| **M5** | `MAJOR` | `D1` | ACCEPTED & RESOLVED: Classified all 9 LivingMindS0Body mechanisms against organism/LEDGER.md; retracted 'zero-free-parameter' claim; explicitly flagged 4 COMPUTED mechanisms (_cc_consolidate_lit_registers backtracking + cc_p=0.20, _clear_gap hard reset, Python Frobenius c_rms + 3 clamps, query_recall std + 2-pass retry) -> honest status: EARNED (partial, scope-calibrated), NOT LEDGER-closed. |
| **m1** | `MINOR` | `D1` | ACCEPTED & RESOLVED: Verified d431_body.py:427-429 dead-code tautology; recalibrated non-tautological sanity gates from 16/16 to 15/16 (noting L427 rejection still enforces 1e-15 monotonicity). |
| **m2** | `MINOR` | `D1` | ACCEPTED & RESOLVED: Documented d431_body.py:31 docstring (p = 0.5) vs BodyConfig.cc_p = 0.20 (L97) mismatch. |
| **m3** | `MINOR` | `D1` | ACCEPTED & RESOLVED: Full n=20 S0-1 verification distinguishes train+recall NoLatInh (0.0924) vs recall-only gamma_inh=0 (0.96+); verified 45-deg noise robustness (sigma=1.00) and 5th WT2 test look. |
| **m4** | `MINOR` | `D6` | ACCEPTED & RESOLVED: Verified Probe C zero-oracle/commuting invariants across all 20 seeds and queued embedded-clause role queries (ents[2*lv] vs ents[2*lv+1]) for Stage S2 (WIRE). |

### 8.1 Unified Wave 17 Lean / Stage `S0B` Pre-`S1` Architectural Fix

- **Unified Geometric Root Cause (`B1` & `M2`):** Asymmetric Coherence Capital key repulsion rotates stored register keys k_r away from their own Hebbian sensory trace t_hat_r while incoming sensory queries x remain unrotated in the original metric. This single geometric asymmetry causes BOTH (1) B1: ~23 deg key-value self-alienation on real OOV contexts in Probe A (destroying body.K and live C0 recall), AND (2) M2: jittered hub revisits falling below h_bar in S0-3 tight capacity (M=64), triggering duplicate register hoarding and starving rare concepts.
- **Symmetric Pullback-Metric Fix (`W = G^{-1/2}`):** Keep the key-query inner product strictly symmetric via pullback metric geometry W = G^{-1/2} (mapping BOTH keys and queries into the same whitened sphere: k_r <- normalize(W t_r), x_tilde <- normalize(W x), guaranteeing <k_r, t_hat_r> = 1 with ZERO self-alienation!). Replace one-sided CC key repulsion and 8-step Python backtracking with symmetric metric whitening + continuous-time trace-coupled lateral homeostasis (closing both the B1/M2 self-alienation bug AND M5 LEDGER COMPUTED debt before Stage S1).
- **Mandatory Pre-`S1` Engineering Checklist:**
  1. Stage S0B / Wave 17 Lean: Prove symmetric-metric W = G^{-1/2} zero self-alienation vs asymmetric key-repulsion self-alienation threshold; eliminate one-sided CC key drift.
  2. Stage S0B LEDGER closure: Replace _clear_gap hard reset with continuous decoupled gap decay, replace Python Frobenius h_bar and query_recall std+retry with slow continuous homeostatic ODEs, and fix d431_body.py:427-429 dead code.
  3. Stage S1 (d432) Probe B recalibration: Restore canonical n_steps=90 (eliminating n_steps=50 zero-lit encoding loss) with saturated working bank (M=12) + genuine lag-decay wall AND query-conditioned baselines (QueryCond_DecayingHebbianMatrix, QueryCond_BigramCache with entity updates).
  4. Stage S2 (WIRE) Probe C upgrade: Add embedded-clause role queries (ents[2*lv] vs ents[2*lv+1]) across L=1..4.

---
*Generated programmatically at `2026-12-01T04:57:40Z` by `reviews/run_neon_r2_diagnostics.py` (`wall_time_s = 422.21`, `workers = 4`, `OMP_NUM_THREADS = 1`, `PREREG_LOCK = 23/23 ALL MATCH`, `AST_PURE = True`).*
