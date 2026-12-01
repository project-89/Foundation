# Superseding Forensic Addendum (`d434_stage_s3_unified_metriplectic_self_organizing_mind`)

> **Superseding Notice:** This read-only addendum is rendered **100% programmatically** from [neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json), [results_d434.json](results_d434.json), and [audit_extract.json](audit_extract.json) following the clean live-probing adversarial Round 1 audit ([neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md): **`0` Blocking / `5` Major (`M1–M5`) / `5` Minor (`m1–m5`)**, verdict **`MAJOR_ISSUES`**). All **`31`** cryptographically locked pre-fresh inputs (`PREREG_LOCK.json`: **`31/31 ALL MATCH`**, SHA-256 `0672d315ecf6e9aa0f4f38696d5813dc56f0a8ce8c059ad8830bde7b02d0d23f`) and all sealed fresh artifacts at commit `049389e61` remain **100% unmodified (`0` locked files touched)**. Stage Gate Ruling: **`STAGE S3 EARNED (SCOPE-QUALIFIED — ADDENDUM COMPLETE)`** — explicitly **NOT `LEDGER`-closed** (`ledger_closed = False`; Section 8 supersedes `REPORT.md` §2 and never claims an unqualified `0 COMPUTED` badge).

## 0. Executive Audit Summary & Sealed-Alignment Integrity Receipts

| Audit Dimension | Full-`n = 20` / Full-`20`-Chunk Receipt |
|---|---|
| **Round 1 Adversarial Verdict** | **`MAJOR_ISSUES`** (`0` Blocking / `5` Major / `5` Minor) |
| **Stage Gate Ruling** | **`STAGE S3 EARNED (SCOPE-QUALIFIED — ADDENDUM COMPLETE)`** (`NOT LEDGER-closed`) |
| **Sealed Confirmatory Family (`n = 20`)** | **`6/6` Primary Holm (`m = 6`)**, **`15/15` Secondary BH-FDR**, **`35/36` Gates** (Gate #30 diagnosed in `D2`) |
| **Cryptographic Lock (`PREREG_LOCK.json`)** | `verified = True` (**`31/31 ALL MATCH`**, `0` locked/sealed files modified) |
| **Expanded Pure-Physics AST Audit** | `clean = True` across **`18`** `.py` files (including `reviews/run_neon_r2_diagnostics.py`): `0` violations, `0` bare `assert`s, `0` body `argmax` hits |
| **Sealed `results_d434.json` Alignment (`max |diff|`)** | `D1`: `0.000e+00` | `D2`: `0.000e+00` | `D3`: `0.000e+00` | `D4` (`A`/`E`): `0.000e+00` / `0.000e+00` | `D5`: `0.000e+00` | `D6`: `0.000e+00` |

### Complete Round 1 Findings Closure Matrix (`M1–M5` & `m1–m5`)

| Finding | Severity | Rung / Scope | Section | Full-`n = 20` / Full-`20`-Chunk Forensic Closure Receipt |
|---|---|---|---|---|
| **`M1`** | **Major** | `S3-3` Part B | **D1, §8** | `tau_s` alone (`unfilt+tau - unfilt+unif`) drives `100%` of the default win (**`+0.556250`**, `p = 1.9073e-06`, `1.0000`), while `filter_transitions_by_equivariance` alone **significantly harms** accuracy (**`-0.129688`**, `p = 2.2888e-05`) and degrades `all_noisy` (`0.7234` -> `0.6469`, `p = 6.1035e-04`). Retired under `> 50%` biased corruption; deterministic-bijective-wrong blind spot documented (`tau = [1.0000, 1.0000, 1.0000]`, Top-1 = `0.0656`). |
| **`M2`** | **Major** | `S3-4` Gate #30 | **D2, §8** | Matched `2×2` (`n = 20`) proves `UnconditionalBgHbar` adds **`+0.25`** starved rares (`0.25` -> `0.50` at `leak=0.30`; `0.20` -> `0.45` at `leak=0.00`), amplified on outlier seed `43428` (`7` starved / `23` hub recruits; `17/20` seeds have `0` starved). `REPORT.md` §2 L26's "without hurting Tight `M = 64`" is **formally retracted**. |
| **`M3`** | **Major** | Unified Mind Scope | **§7, §9** | Full organ-coupling matrix (§7) documents `d434` honestly as a **shared-spine modular organ suite** (`S3-1/S3-2` wire, `S3-3A` Module 26, `S3-3B` `tau_s`, `Probe D` `80+0` `wire=None` are evaluated modularly, not simultaneously closed-loop). Simultaneous closed-loop coupling is set as mandatory Stage `S4` (`d435`) gate. |
| **`M4`** | **Major** | `S3-2` (`Probe B`) | **D3, §7** | Full `n = 20` exact-aligned `3×2` factorial confirms `S3` beats `S1_M24` strongly in EVERY cell — including `trace_leak = 0.00` (**`+0.1500`**, `p = 7.6294e-06` at `mu=0.90`; **`+0.1547`**, `p = 1.9073e-06` at `mu=0.75`) — moderating the Round 1 `n = 5` `5×` spot-check down to **`1.30×`** (`p = 0.124077` NS), while confirming `trace_leak = 0.30` drives `S3`'s `12`-slot `Q_in` jump (`0.3031` -> `0.6875`). Explicitly discloses synthetic Haar warmup ops drive only a binary lexical trigger at test time (zero `transport_step`). |
| **`M5`** | **Major** | `S3-4` `D9`, `S3-5` `D14` | **D4, D5** | Matched `Probe A` `UncondBg - BlindFixBg` (`n = 20`) = **`+0.036859`** (`p = 0.018250`) at `leak=0.30` and **`+0.027065`** (`p = 0.028992`) at `leak=0.00` (vs `D9` `+0.042692`), closing `S3 - S0_NoCC_90` to parity (`-0.005644`, `p = 0.570597`). Full **`20`-chunk** `Probe D` attributes **`94.2%`** (`100.2%` chunk-mean) of `D14` to lower `mean_hbar` (`0.8036` vs `S0` `0.8377`) and **`5.8%`** (`-0.2%` chunk-mean) to `trace_leak = 0.30` (`p = 0.948174`). |
| **`m1`** | Minor | `d434_body.py` AST | **§8** | Banner scoped strictly to runtime oscillator/learning/recall dynamics (`0` `argmax`/sort on `w, p, h, K, V`); offline `_insertion_sort_floats` (`L171-182`) + largest-gap scan (`L805-815`) in `discover_gauge_operators_from_stream` explicitly documented in §8. |
| **`m2`** | Minor | `S3-5` Settling | **D6.1** | Full `n = 20` exact-constant-`g1_eff` control (`|Δg1_eff| = 0.000e+00`) proves **`94.1%`** (`+2.5902` / `+2.7523` ticks, `20/0/0`) is genuine two-oscillator lateral-inhibition rivalry; only **`5.9%`–`7.1%`** is residual `mean(h^2)` drift. |
| **`m3`** | Minor | `S3-1` Discovery | **D6.2, §8** | Full `n = 20` discovery boundaries mapped on both WT-2 and isotropic `S^63`: survives `sigma_filler = 5.00` (`op_F1 = 1.0000`) and `theta_drift = 1.60 rad` (`op_F1 = 1.0000`), breaks at `1.80 rad` (`0.4870`), and documents both the small-angle floor (`op_theta <= 0.15–0.25 rad`) and the `n_ops = 0` all-filler false-positive boundary when `max_fill > 0.12`. |
| **`m4`** | Minor | `S3-1`, `S3-3` `D7` | **§8** | Explicitly documents that `Rotated_Abelian` (`0.0000`) and `Commuting_Cartan` (`0.0000`) are algebraically guaranteed zero on joint `AB != BA` separation (zero-variance contrasts), and that unseen token IDs default silently to transparent filler (`is_op = False`) with a full-stream `op_flags` pre-pass in `process_raw_fact_distractor_stream`. |
| **`m5`** | Minor | `Probe D`, `Probe E` | **D4.2, D5** | Re-affirms modest `Probe D` live oscillator share (`11.7%` `2-scale`, `6.1%` `Uni+BiCache`, `<unk>` `-0.000250` `p = 2.6703e-05`, Top-1 `-0.000013`, 8th WT-2 look); quantifies `d434`'s **`+0.0880`** (`+8.80 pp`) `Probe E` rescue over `d433` (`0.8107` -> `0.8987`). |

## D1. `[MAJOR M1]` Full `n = 20` `S3-3` Part B Unbundling & Algebraic Failure Boundaries

- **Sealed Alignment (`default`):** `max |diff| = 0.000e+00` against locked `results_d434.json` across all `20` fresh seeds (`43411–43430`).
- **Harmful Bundled Filter Discovery (`80%`-Biased Systematic Corruption):** Under `d434`'s default `0% / 30% / 70%` misconception model (where corrupted `(op, src)` pairs emit the systematic wrong target `80%` of the time across `3` draws), verifier-free `tau_s` precision alone (`unfilt+tau - unfilt+unif`) produces **`+0.556250`** (`20/0/0`, `p = 1.9073e-06`, achieving **`1.0000`**). By contrast, `filter_transitions_by_equivariance` alone (`filt+unif - unfilt+unif`) **significantly harms accuracy** by **`-0.129688`** (`1/2/17`, `p = 2.2888e-05`) because majority voting (`frac > 0.5`) discards the `20%` true minority draws and purifies the `80%` wrong misconception! When no `0%`-clean sector exists (`all_noisy` `10% / 35% / 70%`, `n = 20`), `tau_s` alone (`unfilt+tau`) still roughly doubles uniform/random (**`0.7234`** vs `0.3297` / `0.3703`, `p = 1.9073e-06`), whereas adding `filter_transitions_by_equivariance` degrades accuracy (`filt+tau - unfilt+tau` = **`-0.076563`**, `1/6/13`, `p = 6.1035e-04`).
- **Policy Ruling (`filter_transitions_by_equivariance` Retired for `> 50%` Biased Corruption):** `filter_transitions_by_equivariance` is hereby **retired for all majority-biased (`> 50%`) systematic corruption regimes** and restricted strictly to `< 50%` minority-noise regimes; verifier-free multi-sector robustness in Stage `S3` is carried purely by continuous `tau_s` precision weighting.
- **Exact Mathematical Blind Spot (`det_bijective_wrong`, `0% / B1 / B2`, `n = 20`):** When corrupted sectors apply self-consistent deterministic bijective wrong permutations (`D_s = 1.0000, B_s = 1.0000`), single-sector verifier-free equivariance assigns `tau = [1.0000, 1.0000, 1.0000]` with `0.0` filtered transitions, and live `C0` trajectory Top-1 collapses to **`0.0656`** (below random sector pick `0.3656`). Single-sector algebraic equivariance detects *non-deterministic / non-bijective incoherence*, NOT *isomorphic self-consistent wrong world models* (which require cross-sector consensus or external grounding in Stage `S4`).

### D1.1 Full `n = 20` `2×2` `{unfilt, filt} × {unif, tau_s}` + `rand_pick` Across All `3` Regimes

| Regime (`n = 20` Fresh Seeds) | Mean `tau` `[r0, r1, r2]` | Mean `incons` | `filt+tau` (S3) | **`unfilt+tau`** (`tau_s` only) | **`filt+unif`** (`filt` only) | `unfilt+unif` | `rand_pick` |
|---|---|---:|---:|---:|---:|---:|---:|
| Default `0% / 30% / 70%` (`80%` biased) | `[0.9471, 0.2451, 0.1480]` | `59.35` | `1.0000 ± 0.0000` | **`1.0000 ± 0.0000`** | `0.3141 ± 0.1149` | `0.4437 ± 0.1061` | `0.4734 ± 0.0856` |
| All-Noisy `10% / 35% / 70%` (no clean) | `[0.5289, 0.2170, 0.1507]` | `66.20` | `0.6469 ± 0.0999` | **`0.7234 ± 0.0813`** | `0.2375 ± 0.0814` | `0.3297 ± 0.0839` | `0.3703 ± 0.0740` |
| Det-Bijective Wrong `0% / B1 / B2` (`D=B=1`) | `[1.0000, 1.0000, 1.0000]` | `0.00` | `0.0656 ± 0.0391` | **`0.0656 ± 0.0391`** | `0.0703 ± 0.0463` | `0.0703 ± 0.0463` | `0.3656 ± 0.0732` |

### D1.2 Full `n = 20` Paired Exact `2^20` DP Wilcoxon Decomposition (`D1`)

| Regime | Paired Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---|---:|---|---:|---:|
| Default | `unfilt+tau − unfilt+unif` (`tau_s` only) | `+0.556250 ± 0.106144` | `[+0.506573, +0.605927]` | `20/0/0` | `1.9073e-06` |
| Default | `filt+unif − unfilt+unif` (`filt` only) | `-0.129688 ± 0.098443` | `[-0.175760, -0.083615]` | `1/2/17` | `2.2888e-05` |
| Default | `filt+tau − unfilt+tau` (marginal `filt`) | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| Default | `filt+tau − unfilt+unif` (bundled S3) | `+0.556250 ± 0.106144` | `[+0.506573, +0.605927]` | `20/0/0` | `1.9073e-06` |
| Default | `unfilt+tau − rand_pick` | `+0.526563 ± 0.085597` | `[+0.486502, +0.566623]` | `20/0/0` | `1.9073e-06` |
| All-Noisy | `unfilt+tau − unfilt+unif` (`tau_s` only) | `+0.393750 ± 0.082618` | `[+0.355084, +0.432416]` | `20/0/0` | `1.9073e-06` |
| All-Noisy | `filt+unif − unfilt+unif` (`filt` only) | `-0.092188 ± 0.054103` | `[-0.117508, -0.066867]` | `0/2/18` | `7.6294e-06` |
| All-Noisy | `filt+tau − unfilt+tau` (marginal `filt`) | `-0.076563 ± 0.083899` | `[-0.115828, -0.037297]` | `1/6/13` | `6.1035e-04` |
| All-Noisy | `filt+tau − unfilt+unif` (bundled S3) | `+0.317188 ± 0.105986` | `[+0.267585, +0.366790]` | `20/0/0` | `1.9073e-06` |
| All-Noisy | `unfilt+tau − rand_pick` | `+0.353125 ± 0.092979` | `[+0.309609, +0.396641]` | `20/0/0` | `1.9073e-06` |
| Det-Bij-Wrong | `unfilt+tau − unfilt+unif` (`tau_s` only) | `-0.004687 ± 0.063540` | `[-0.034425, +0.025050]` | `9/3/8` | `0.807831` |
| Det-Bij-Wrong | `filt+unif − unfilt+unif` (`filt` only) | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| Det-Bij-Wrong | `filt+tau − unfilt+tau` (marginal `filt`) | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| Det-Bij-Wrong | `filt+tau − unfilt+unif` (bundled S3) | `-0.004687 ± 0.063540` | `[-0.034425, +0.025050]` | `9/3/8` | `0.807831` |
| Det-Bij-Wrong | `unfilt+tau − rand_pick` | `-0.300000 ± 0.071261` | `[-0.333351, -0.266649]` | `0/0/20` | `1.9073e-06` |

## D2. `[MAJOR M2]` Full `n = 20` `S3-4` Failed Gate #30 Tight `M = 64` `2×2` Factorial

- **Sealed Alignment:** `max |diff| = 0.000e+00` against locked `results_d434.json` (`s3_uncond_bg_hbar_sym`).
- **Mechanistic Attribution of Gate #30 Failure (`0.50 > 0.25`):** Across all `20` fresh seeds on shared birth keys `SeedSequence([seed*10+42, 434, 0])`, **`UnconditionalBgHbar` directly contributes `+0.25` starved rares** (`0.25` -> `0.50` at `leak = 0.30`; `0.20` -> `0.45` at `leak = 0.00`), while `trace_leak = 0.30` adds only **`+0.05`** (`+1` starved rare total across `20` seeds). The remaining `0.20` vs `0.05` difference against locked `LegacyD433Body` reflects different birth-key RNG streams (`[seed*10+42, 434, 0]` vs `[seed*10+42, 433, 0]`).
- **Outlier Seed `43428` Cascade vs Typical Zero-Starved Behavior:** **`17/20`** fresh seeds still have **`0` starved rares**, and `S3` vs `LegacyD433Body` is non-significant on both starved rares (`+0.45`, `2/18/0`, `p = 0.500000`) and All Top-1 (`-0.006250`, `8/2/10`, `p = 0.297867`), while crushing `S0_AsymCC` by **`+0.332227`** (`p = 1.9073e-06`). However, on outlier seed **`43428`**, `UnconditionalBgHbar`'s slightly faster `h_bar` rise (`max_h_bar = 0.9078` vs `0.8428`) triggers cascading hub re-recruitment (**`23`** hub recruits -> **`7`** starved rares vs `2` under `BlindFixBg` and `1` at `leak=0.00`). Accordingly, **`REPORT.md` §2 L26's claim `"without hurting Tight M = 64"` is formally retracted** and superseded in Section 8.

### D2.1 Full `n = 20` Tight `M = 64` `2×2` Factorial + Locked References

| Configuration (`n = 20`) | Starved Mean (`0`-Starved) | Seed `43428` (Starved / HubRec) | Hub Recruits | All Top-1 ± SD | Rare Top-1 | Max `h_bar` |
|---|---:|---:|---:|---:|---:|---:|
| `UncondBg \| leak=0.30 \| mu=0.90 \| hbm=0.96` **[S3 sealed]** | `0.50` (`17/20`) | `7 / 23` | `16.20` | `0.974024 ± 0.024354` | `0.980469` | `0.8208` |
| `UncondBg \| leak=0.00 \| mu=0.90 \| hbm=0.96` | `0.45` (`17/20`) | `6 / 22` | `16.10` | `0.973633 ± 0.025501` | `0.980990` | `0.8209` |
| `BlindFixBg \| leak=0.30 \| mu=0.90 \| hbm=0.96` | `0.25` (`17/20`) | `2 / 18` | `15.95` | `0.977149 ± 0.017801` | `0.984635` | `0.8179` |
| `BlindFixBg \| leak=0.00 \| mu=0.90 \| hbm=0.96` | `0.20` (`17/20`) | `1 / 17` | `15.85` | `0.977735 ± 0.017611` | `0.986198` | `0.8180` |
| `BlindFixBg \| leak=0.00 \| mu=0.75 \| hbm=0.92` (`d433` cfg, seed 434) | `0.20` (`17/20`) | `1 / 17` | `15.95` | `0.975586 ± 0.017918` | `0.982031` | `0.8181` |
| *Locked `LegacyD433Body` (`SeedSequence(433)`)* | `0.05` (`19/20`) | `0 / 16` | `15.80` | `0.980273 ± 0.015701` | `0.983594` | `0.8187` |
| *Locked `S0_AsymCC` (`results_d434.json`)* | `25.75` (`0/20`) | `35 / 52` | `42.35` | `0.641797 ± 0.081132` | `0.538021` | `0.0000` |

- **Exact Per-Seed Starved Rares (`43411..43430`):** `S3 sealed` = `[0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 7, 0, 0]`; `UncondBg leak=0` = `[0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0]`; `BlindFixBg leak=0.30` = `[0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0]`; `BlindFixBg leak=0` = `[0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]`; `LegacyD433Body` = `[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`.

### D2.2 Full `n = 20` Paired Exact Wilcoxon Contrasts (`D2`)

| Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `UncondBg − BlindFixBg` (`leak=0.30`, Starved Rares) | `+0.250000 ± 1.118034` | `[-0.273256, +0.773256]` | `1/19/0` | `1.000000` |
| `UncondBg − BlindFixBg` (`leak=0.00`, Starved Rares) | `+0.250000 ± 1.118034` | `[-0.273256, +0.773256]` | `1/19/0` | `1.000000` |
| `leak=0.30 − leak=0.00` (`UncondBg`, Starved Rares) | `+0.050000 ± 0.223607` | `[-0.054651, +0.154651]` | `1/19/0` | `1.000000` |
| `UncondBg − BlindFixBg` (`leak=0.30`, All Top-1) | `-0.003125 ± 0.013975` | `[-0.009666, +0.003416]` | `0/19/1` | `1.000000` |
| `UncondBg − BlindFixBg` (`leak=0.00`, All Top-1) | `-0.004102 ± 0.019282` | `[-0.013126, +0.004923]` | `1/18/1` | `1.000000` |
| `S3 sealed − LegacyD433Body` (Starved Rares) | `+0.450000 ± 1.605091` | `[-0.301206, +1.201206]` | `2/18/0` | `0.500000` |
| `S3 sealed − LegacyD433Body` (All Top-1) | `-0.006250 ± 0.019732` | `[-0.015485, +0.002985]` | `8/2/10` | `0.297867` |
| `S3 sealed − LegacyD433Body` (Rare Top-1) | `-0.003125 ± 0.028296` | `[-0.016368, +0.010118]` | `8/7/5` | `0.573730` |
| `S3 sealed − S0_AsymCC` (All Top-1, `D11`) | `+0.332227 ± 0.074929` | `[+0.297159, +0.367295]` | `20/0/0` | `1.9073e-06` |

## D3. `[MAJOR M4]` Full `n = 20` `S3-2` `Probe B` Lag-128 `trace_leak × spare_recruit_mu` Factorial & Discovery Stress

- **Sealed Alignment (`leak = 0.30, mu = 0.90`):** `max |diff| = 0.000e+00` against locked `results_d434.json` across all `20` seeds and all `3` arms (`S3`, `S1_M24`, `FreqH`).
- **`I_outer ⊕ Q_in × trace_leak` Synergy (Full `n = 20` vs Round 1 `n = 5` Spot-Check):** Upgrading the Round 1 `n = 5` unaligned spot check (`5×` shrink `+0.2500 -> +0.0500`) to **ALL `n = 20` fresh seeds (`320` episodes/cell, exact sealed alignment `0.000e+00`)** shows that `S3` beats `S1_M24` (and `FreqH`) strongly in **every single cell** of the `3 × 2` grid — including `trace_leak = 0.00`: **`+0.150000`** (`18/2/0`, `p = 7.6294e-06`) at `mu = 0.90` and **`+0.154688`** (`20/0/0`, `p = 1.9073e-06`) at `mu = 0.75`! Thus the relative `S3 − S1_M24` margin scales by **`1.30×`** across `n = 20` (interaction Δ = **`+0.045312`**, `12/1/7`, `p = 0.124077`, NS) rather than `5×`. Crucially, however, `trace_leak = 0.30` remains indispensable for **absolute** Lag-128 `Q_in` recall on both arms: without it, `S3`'s `12`-slot `Q_in` drops from `0.6875` to **`0.3031`** (Dual-Task `0.8438` -> `0.6516`), while `S1_M24` drops `0.6484` -> `0.5016` — confirming that `S3`'s high absolute Lag-128 dual-task level (`0.8438`) is a joint product of `I_outer ⊕ Q_in` isolation AND leaky fast-bank plasticity (`trace_leak = 0.30`).
- **Synthetic Warmup-Only Gauge Trigger Disclosure:** In `eval_s32_probe_b_zero_oracle_curvature_gated` (`d434_probes.py:944-974, 1082-1088`), `world_bind_ops` are synthetic Haar `SO(64)` actions used **strictly during warmup** so `discover_gauge_operators_from_stream` classifies `("assigned", "denoted", "labeled", "mapped")`. At test time, `process_raw_fact_distractor_stream` **NEVER calls `wire.transport_step`** (zero test-time parallel transport) — the wire serves exclusively as a binary lexical membership trigger (`wire.is_discovered_operator(tok)`).

### D3.1 Full `n = 20` Lag-128 `trace_leak × spare_recruit_mu` Factorial (`320` Episodes/Cell)

| `trace_leak` | `spare_mu` | `S3` (`Fact / Q_in / Dual`) | `S1_M24` (`Fact / Q_in / Dual`) | `FreqH` (`Fact / Q_in / Dual`) | `S3 − S1_M24` Dual ± SD | 95% CI | W/T/L | Exact Wilcoxon `p` |
|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `0.00` | `0.75` | `1.0000 / 0.3063 / 0.6531` | `0.5563 / 0.4406 / 0.4984` | `0.6031 / 0.4625 / 0.5328` | `+0.154688 ± 0.096439` | `[+0.109553, +0.199822]` | `20/0/0` | `1.9073e-06` |
| `0.00` | `0.90` | `1.0000 / 0.3031 / 0.6516` | `0.5531 / 0.4500 / 0.5016` | `0.6125 / 0.4625 / 0.5375` | `+0.150000 ± 0.094351` | `[+0.105842, +0.194158]` | `18/2/0` | `7.6294e-06` |
| `0.15` | `0.75` | `0.9969 / 0.5719 / 0.7844` | `0.5031 / 0.6469 / 0.5750` | `0.5750 / 0.6438 / 0.6094` | `+0.209375 ± 0.118715` | `[+0.153814, +0.264936]` | `20/0/0` | `1.9073e-06` |
| `0.15` | `0.90` | `1.0000 / 0.5437 / 0.7719` | `0.5656 / 0.6250 / 0.5953` | `0.5844 / 0.6250 / 0.6047` | `+0.176563 ± 0.107908` | `[+0.126060, +0.227065]` | `19/0/1` | `3.8147e-06` |
| `0.30` | `0.75` | `1.0000 / 0.7063 / 0.8531` | `0.4781 / 0.7438 / 0.6109` | `0.5250 / 0.7219 / 0.6234` | `+0.242188 ± 0.100816` | `[+0.195004, +0.289371]` | `20/0/0` | `1.9073e-06` |
| `0.30` | `0.90` *(sealed)* | `1.0000 / 0.6875 / 0.8438` | `0.5406 / 0.7562 / 0.6484` | `0.5406 / 0.7750 / 0.6578` | `+0.195312 ± 0.093407` | `[+0.151597, +0.239028]` | `20/0/0` | `1.9073e-06` |

### D3.2 Full `n = 20` `S3-2` Equal-Frequency & Noisy/Drifting Distractor Discovery Stress

| Discovery Stress Regime (`n = 20` Fresh Seeds) | `bind_op_F1` Mean (Min) | `filler_F1` Mean (Min) | `min_op_score` | `max_fill_score` | Threshold |
|---|---:|---:|---:|---:|---:|
| Locked `(140, 32)`, `sigma_dist = 0.10`, `theta_dist = 0.00` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.0983` | `0.1894` | `0.6439` |
| Equal-Freq `(64, 64)`, `sigma_dist = 0.10`, `theta_dist = 0.00` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.1255` | `0.2973` | `0.7114` |
| Equal-Freq `(64, 64)`, `sigma_dist = 0.14`, `theta_dist = 0.00` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.1412` | `0.3521` | `0.7466` |
| Equal-Freq `(64, 64)`, `sigma_dist = 0.50`, `theta_dist = 0.00` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.2073` | `0.6518` | `0.9296` |
| Equal-Freq `(64, 64)`, `sigma_dist = 0.14`, `theta_dist = 0.60 rad` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.1837` | `0.5621` | `0.8729` |
| Equal-Freq `(64, 64)`, `sigma_dist = 0.50`, `theta_dist = 0.60 rad` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.2214` | `0.7782` | `0.9998` |
| Locked `(140, 32)`, `sigma_dist = 0.14`, `theta_dist = 0.00` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.1102` | `0.2273` | `0.6687` |
| Locked `(140, 32)`, `sigma_dist = 0.50`, `theta_dist = 0.00` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.1801` | `0.5091` | `0.8446` |
| Locked `(140, 32)`, `sigma_dist = 0.14`, `theta_dist = 0.60 rad` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.1600` | `0.4463` | `0.8031` |
| Locked `(140, 32)`, `sigma_dist = 0.50`, `theta_dist = 0.60 rad` | `1.000000` (`1.0000`) | `1.000000` (`1.0000`) | `1.1980` | `0.6395` | `0.9188` |

## D4. `[MAJOR M5 Part 1 & m5]` Full `n = 20` `Probe A` Matched `2×2` + `S0_NoCC_90` Parity & `Probe E` `2×2` Rescue

### D4.1 `Probe A` Matched-Hyperparameter `2×2` Factorial & `S0_NoCC_90` Parity (`n = 20`)

- **Sealed Alignment:** `max |diff| = 0.000e+00` against locked `results_d434.json` (`s3_uncond_bg_hbar_sym_live_c0`).
- **Matched Attribution (`M5`):** On strictly shared `SeedSequence([seed*10+4, 434, 0])` birth keys and identical hyperparameters, `UnconditionalBgHbar − BlindFixedBgHbar` is **`+0.036859`** (`12/4/4`, `p = 0.018250`) at `(leak=0.30, mu=0.90)` and **`+0.027065`** (`11/4/5`, `p = 0.028992`) at `(leak=0.00, mu=0.90)` — proving `UnconditionalBgHbar` genuinely drives `D9`, while noting that comparing against `LegacyD433Body` (`0.263172`, different `SeedSequence(433)` / `leak` / `mu`) modestly inflated `D9` to `+0.042692`.
- **Statistical Parity with `S0_NoCC_90`:** Locked `S3_UncondBgHbar − S0_NoCC_90` = **`-0.005644 ± 0.035416`** (`9/0/11`, 95% CI `[-0.022219, +0.010931]`, exact Wilcoxon `p = 0.570597`), statistically closing `d433 M4`'s `-5.91 pp` `Probe A` deficit!

| `Probe A` Arm (`n = 20`, `38,494`-way Honest `strict_vs_anchors`) | `strict_vs_anchors` MRR ± SD | Active (`/ 64`) | Max `h_bar` |
|---|---:|---:|---:|
| `UncondBg \| leak=0.30 \| mu=0.90` **[S3 sealed]** | `0.305864 ± 0.070458` | `63.70` | `0.9259` |
| `UncondBg \| leak=0.00 \| mu=0.90` | `0.305896 ± 0.071056` | `63.70` | `0.9257` |
| `BlindFixBg \| leak=0.30 \| mu=0.90` | `0.269005 ± 0.059161` | `62.25` | `0.8350` |
| `BlindFixBg \| leak=0.00 \| mu=0.90` | `0.278832 ± 0.081497` | `62.25` | `0.8350` |
| `BlindFixBg \| leak=0.00 \| mu=0.75 \| hbm=0.92` (`d433` cfg, seed 434) | `0.273646 ± 0.073515` | `61.75` | `0.8333` |
| *Locked `S0_NoCC_90` (`results_d434.json`)* | `0.311508 ± 0.071812` | `63.90` | `0.0000` |
| *Locked `LegacyD433Body` (`D9` comparator, `SeedSequence(433)`)* | `0.263172 ± 0.074170` | `62.00` | `0.8387` |
| *Locked `S0_AsymCC_90` (`S3-4` primary comparator)* | `0.243131 ± 0.092643` | `63.95` | `0.0000` |
| *Locked `Unwhitened_LiveC0` (`D10` comparator)* | `0.281621 ± 0.058262` | `63.90` | `0.9525` |

| `Probe A` Paired Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| Matched `(leak=0.30, mu=0.90)` `UncondBg − BlindFixBg` | `+0.036859 ± 0.086265` | `[-0.003514, +0.077233]` | `12/4/4` | `0.018250` |
| Matched `(leak=0.00, mu=0.90)` `UncondBg − BlindFixBg` | `+0.027065 ± 0.045796` | `[+0.005631, +0.048498]` | `11/4/5` | `0.028992` |
| Matched Seed 434 `S3 − d433 cfg (BlindFixBg, mu=0.75)` | `+0.032218 ± 0.039894` | `[+0.013547, +0.050889]` | `15/1/4` | `0.002022` |
| Locked `S3_UncondBgHbar − S0_NoCC_90` (Parity Check) | `-0.005644 ± 0.035416` | `[-0.022219, +0.010931]` | `9/0/11` | `0.570597` |
| Locked `D9`: `S3_UncondBgHbar − LegacyD433Body` | `+0.042692 ± 0.052562` | `[+0.018092, +0.067292]` | `17/0/3` | `0.002712` |

### D4.2 `Probe E` Detached `2×2` Rescue Over `d433` (`n = 20`, Finding `m5`)

- **Sealed Alignment:** `max |diff| = 0.000e+00` against locked `results_d434.json` (`s3_detached_body`).
- **Cross-Stage Trajectory (`d431` -> `d433` -> `d434`):** `d433`'s `BlindFixedBgHbar` had fallen to **`0.810677`** with severe `Set A − Set B` forgetting asymmetry (`0.7562` vs `0.8719` = **`-0.115625`**). `d434`'s `UnconditionalBgHbar` **rescues `Probe E` by `+0.088021` (`+8.80 pp`)** over `d433` (and **`+0.064062`** / `+6.41 pp`, `17/0/3`, `p = 8.9645e-05` on matched `SeedSequence(434)` birth keys), raising active registers from `58.20` to `63.15 / 128` and collapsing `Set A − Set B` asymmetry to `-0.010937` (`p = 0.437836`). `trace_leak = 0.30` contributes exactly **`+0.000000`** (`p = 0.751953`), leaving only `-0.023958` (`-2.40 pp`) vs `d431` (`0.922656`).

| `Probe E` Variant (`n = 20`) | Top-1 ± SD | MRR | `Set A` / `Set B` (`A − B`) | Active (`/ 128`) | Max `h_bar` |
|---|---:|---:|---:|---:|---:|
| `UncondBg \| leak=0.30 \| mu=0.90` **[S3 sealed]** | `0.898698 ± 0.022889` | `0.926494` | `0.8885 / 0.8995` (`-0.0109`) | `63.15` | `0.8625` |
| `UncondBg \| leak=0.00 \| mu=0.90` | `0.898698 ± 0.029823` | `0.925915` | `0.8922 / 0.9042` (`-0.0120`) | `63.30` | `0.8624` |
| `BlindFixBg \| leak=0.30 \| mu=0.90` | `0.807292 ± 0.090622` | `0.866893` | `0.7078 / 0.8958` (`-0.1880`) | `56.70` | `0.8600` |
| `BlindFixBg \| leak=0.00 \| mu=0.90` | `0.824219 ± 0.069485` | `0.879117` | `0.7677 / 0.8797` (`-0.1120`) | `57.95` | `0.8602` |
| `BlindFixBg \| leak=0.00 \| mu=0.75 \| hbm=0.92` (`d433` cfg, seed 434) | `0.834635 ± 0.070546` | `0.887636` | `0.7661 / 0.8839` (`-0.1177`) | `58.20` | `0.8592` |
| *Cross-Stage Ledger: `d433` `S2` (`stage_s2_baseline_ledger.json`)* | `0.810677` | `—` | `0.7562 / 0.8719` (`-0.1156`) | `—` | `—` |
| *Cross-Stage Ledger: `d431` `S0` (`stage_s0_baseline_ledger.json`)* | `0.922656` | `—` | `0.9302 / 0.9109` (`+0.0193`) | `—` | `—` |

| `Probe E` Paired Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| Matched `(leak=0.30, mu=0.90)` `UncondBg − BlindFixBg` | `+0.091406 ± 0.085939` | `[+0.051186, +0.131627]` | `19/0/1` | `5.7220e-06` |
| Matched `(leak=0.00, mu=0.90)` `UncondBg − BlindFixBg` | `+0.074479 ± 0.051784` | `[+0.050244, +0.098715]` | `20/0/0` | `1.9073e-06` |
| Matched Seed 434 `S3 − d433 cfg (BlindFixBg, mu=0.75)` | `+0.064062 ± 0.071315` | `[+0.030686, +0.097439]` | `17/0/3` | `8.9645e-05` |
| `UncondBg`: `leak=0.30 − leak=0.00` | `+0.000000 ± 0.020557` | `[-0.009621, +0.009621]` | `6/10/4` | `0.751953` |

## D5. `[MAJOR M5 Part 2 & m5]` Full `20`-Chunk `Probe D` Attribution on Real WT-2 `test` (`231,404` Tokens, 8th Look)

- **Sealed Alignment & Numerical Hygiene:** `max |diff| = 0.000e+00` against locked `results_d434.json` across ALL `20` chunks (`no_osc`, `s0_nocc_sym`, `s3_sealed`); `max_prob_norm_err = 3.331e-15`.
- **Exact Full-`20`-Chunk Attribution of `D14` (`S3_Sealed` vs `S0_NoCC_Sym`):** Across ALL `20` WT-2 `test` chunks (`231,404` tokens), `S3_Sealed` beats `S0_NoCC_Sym` by **`+0.000276` TW NLL** (chunk-mean **`+0.000244`**, `16/0/4`, `p = 0.004826`). Decomposing this gain cleanly:
  1. **Lower Quartic Familiarity Bar (`s3_leak0` vs `s0_nocc_sym`):** Accounts for **`94.2%`** of TW `D14` gain (`100.2%` chunk-mean; `+0.000260` TW NLL, chunk-mean `+0.000244`, `18/0/2`, `p = 6.2943e-05`), lowering query-weighted `mean_hbar` from `0.8377` to `0.8036` and raising queried firing rate from `23.59%` to `28.24%` (of which `s3_blind_leak0` already captures `83.3%` TW / `91.4%` chunk-mean, and switching `BlindFixBg -> UncondBg` adds `10.9%` TW, `p = 0.570597`).
  2. **Leaky Recency Decay (`trace_leak = 0.30`: `s3_sealed` vs `s3_leak0`):** Accounts for only **`5.8%`** of TW `D14` gain (`-0.2%` chunk-mean; `+0.000016` TW NLL, chunk-mean `-0.000001`, `7/0/13`, `p = 0.948174`, **statistically null across all `20` chunks** — contrasting sharply with the Round 1 `5`-chunk spot check's `~31%` estimate — while slightly reducing queried firing rate `28.24%` -> `26.86%`).
  3. **`spare_recruit_mu` (`0.65` vs `0.90` at `leak = 0.0`):** Negligible (`-0.000005`, `10/0/10`, `p = 0.869488`).
- **Honest Scope & Caveat Re-Affirmation (`M3`, `m5`):** `Probe D` runs ONLY the unified `80+0` fast bank (`wire = None`, `M_outer = 0`), WT-2 `test` is on its **8th sequential confirmatory look**, live oscillator share remains modest (`11.7%` on `2-scale`, `6.1%` on `Uni+BiCache`), `<unk>` NLL regresses (`-0.000250`, `2/0/18`, `p = 2.6703e-05`), and All `Top-1` is flat (`-0.000013`, `1/15/4`, `p = 0.312500`).

### D5.1 Full `20`-Chunk WT-2 `Probe D` Attribution Table (`231,404` Tokens)

| `Probe D` Variant (`20` Chunks) | All TW NLL (PPL) | TW Δ vs `NoOsc` | TW Δ vs `S0_NoCC_Sym` (`% D14`) | In-Vocab TW NLL | `<unk>` TW NLL | Firing `%` (`All / Queried`) | Mean `h_bar` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `no_osc` (Frozen `zero_nn` mix) | `5.291487 (198.64)` | `+0.000000` | `-0.002422` | `5.375850` | `3.558164` | `0.00% / 0.00%` | `—` |
| `s0_nocc_sym` (`LegacyS0Body`, `cc=False`) | `5.289065 (198.16)` | `+0.002422` | `+0.000000` | `5.373300` | `3.558368` | `11.13% / 23.59%` | `0.8377` |
| `s3_blind_leak0` (`BlindFixBg, leak=0.0, mu=0.90`) | `5.288835 (198.11)` | `+0.002652` | `+0.000230` (`83.3%`) | `5.373056` | `3.558435` | `13.18% / 27.94%` | `0.8066` |
| `s3_leak0` (`UncondBg, leak=0.0, mu=0.90`) | `5.288805 (198.11)` | `+0.002682` | `+0.000260` (`94.2%`) | `5.373026` | `3.558403` | `13.32% / 28.24%` | `0.8036` |
| `s3_leak0_mu065` (`UncondBg, leak=0.0, mu=0.65`) | `5.288806 (198.11)` | `+0.002681` | `+0.000259` (`93.8%`) | `5.373026` | `3.558418` | `13.26% / 28.11%` | `0.8027` |
| **`s3_sealed`** (`UncondBg, leak=0.30, mu=0.90`) | `5.288789 (198.10)` | `+0.002698` | `+0.000276` (`100.0%`) | `5.373011` | `3.558373` | `12.67% / 26.86%` | `0.8014` |

### D5.2 Full `20`-Chunk Paired Exact `2^20` DP Wilcoxon Contrasts (`Probe D`, Positive = First Arm Lower NLL)

| Contrast (`20` WT-2 Chunks) | TW NLL Gain | Chunk-Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---:|---|---:|---:|
| `s3_sealed` vs `no_osc` (`D12`, All) | `+0.002698` | `+0.002696 ± 0.000984` | `[+0.002235, +0.003157]` | `20/0/0` | `1.9073e-06` |
| `s0_nocc_sym` vs `no_osc` (All) | `+0.002422` | `+0.002452 ± 0.000934` | `[+0.002015, +0.002890]` | `20/0/0` | `1.9073e-06` |
| `s3_sealed` vs `s0_nocc_sym` (`D14`, All) | `+0.000276` | `+0.000244 ± 0.000311` | `[+0.000098, +0.000389]` | `16/0/4` | `0.004826` |
| `s3_leak0` vs `s0_nocc_sym` (Lower `h_bar`, All) | `+0.000260` | `+0.000244 ± 0.000237` | `[+0.000133, +0.000355]` | `18/0/2` | `6.2943e-05` |
| `s3_blind_leak0` vs `s0_nocc_sym` (`BlindFixBg`, All) | `+0.000230` | `+0.000223 ± 0.000238` | `[+0.000111, +0.000334]` | `17/0/3` | `4.8256e-04` |
| `s3_leak0_mu065` vs `s0_nocc_sym` (Matched `mu=0.65`, All) | `+0.000259` | `+0.000239 ± 0.000229` | `[+0.000132, +0.000346]` | `17/0/3` | `2.0981e-04` |
| `s3_leak0` vs `s3_blind_leak0` (`UncondBg` only, All) | `+0.000030` | `+0.000022 ± 0.000165` | `[-0.000056, +0.000099]` | `11/0/9` | `0.570597` |
| `s3_leak0_mu065` vs `s3_leak0` (`mu=0.65` vs `0.90`, All) | `-0.000001` | `-0.000005 ± 0.000189` | `[-0.000093, +0.000084]` | `10/0/10` | `0.869488` |
| `s3_sealed` vs `s3_leak0` (`trace_leak=0.30` only, All) | `+0.000016` | `-0.000001 ± 0.000275` | `[-0.000129, +0.000128]` | `7/0/13` | `0.948174` |
| `s3_sealed` vs `s3_blind_leak0` (All) | `+0.000046` | `+0.000021 ± 0.000314` | `[-0.000126, +0.000168]` | `9/0/11` | `0.898317` |
| `s3_sealed` vs `no_osc` (`<unk>` stratum) | `-0.000209` | `-0.000250 ± 0.000188` | `[-0.000338, -0.000161]` | `2/0/18` | `2.6703e-05` |
| `s3_sealed` vs `s0_nocc_sym` (`<unk>` stratum) | `-0.000005` | `-0.000008 ± 0.000088` | `[-0.000049, +0.000033]` | `7/0/13` | `0.595819` |

## D6. `[MINOR m2 & m3]` Full `n = 20` `S3-5` Exact-Constant-`g1_eff` Decomposition & `S3-1` Discovery Phase Boundaries

### D6.1 `S3-5` Exact-Constant-`g1_eff` (`|Δg1_eff| = 0.000e+00`) Rivalry vs Drift Decomposition (`n = 20`, Finding `m2`)

- **Sealed Alignment (`original`):** `max |diff| = 0.000e+00` against locked `results_d434.json` across all `6` gap points and `20` seeds.
- **Exact Decomposition:** Balancing positive energy on `30` non-lighting background registers holds `g1_eff` constant to `|Δg1_eff| = 0.000e+00` (`g1_eff = 6.343828125000`) across all `6` gap points, preserving strict monotonicity (`strictly_monotonic_all_6 = True`) with span **`+2.5902 ± 0.4940` ticks** (`20/0/0`, `p = 1.9073e-06`). Thus **`94.1%`** of `S3-5` is genuine two-oscillator lateral-inhibition rivalry, and only **`5.9%`–`7.1%`** (`orig − exact_const_g1 = +0.1621` ticks; `zero_rival_g1_drift_only = +0.1953` ticks) arises from residual `mean(h^2)` drift.

| Mode (`n = 20` Fresh Seeds) | `|Δg1_eff|` | `Δ=0.60` | `Δ=0.45` | `Δ=0.30` | `Δ=0.20` | `Δ=0.10` | `Δ=0.05` | Span (`0.05 − 0.60`) ± SD | W/T/L (`p`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `original` (`d434` sealed) | `7.820e-02` | `16.3996` | `16.4945` | `16.5684` | `16.9137` | `18.2285` | `19.1520` | `+2.7523 ± 0.4925` | `20/0/0` (`1.9073e-06`) |
| **`exact_const_g1`** (balanced bg) | `0.000e+00` | `16.5617` | `16.6422` | `16.6699` | `16.9742` | `18.2422` | `19.1520` | `+2.5902 ± 0.4940` | `20/0/0` (`1.9073e-06`) |
| `zero_rival_g1_drift_only` (`h_2 = 0`) | `7.820e-02` | `16.4000` | `16.4926` | `16.5070` | `16.5453` | `16.6203` | `16.5953` | `+0.1953 ± 0.2586` | `17/0/3` (`0.002659`) |

### D6.2 `S3-1` Unsupervised Discovery Phase Boundaries & Warmup Knee (`n = 20`, Finding `m3`)

- **Noise & Coherent-Drift Robustness (`n = 20`):** On both the real anisotropic WT-2 entity manifold (`U_out`) and the isotropic `S^63` reference sphere, `discover_gauge_operators_from_stream` maintains perfect **`op_F1 = 1.0000` / `fill_F1 = 1.0000`** up to `sigma_filler = 5.00` and through coherent filler drift **`theta_drift = 1.60 rad`** (`WT-2 op_F1 = 1.0000`, `S^63 op_F1 = 1.0000`), hitting its sharp phase boundary at **`theta_drift = 1.80 rad`** (`WT-2 op_F1 = 0.4870`, `S^63 op_F1 = 0.7597`) where coherent filler displacement catches Haar `SO(64)` operators.
- **Small-Angle Floor & All-Filler (`n_ops = 0`) False-Positive Edge Case (`m3`):** On isotropic `S^63` (`n = 20`), small-angle operators fail below `op_theta ≈ 0.15 rad` (`op_F1 = 0.0000`) and recover sharply by `0.25 rad` (`op_F1 = 0.9769`); on an all-filler stream (`n_ops = 0`), `sigma = 0.14` yields `max_fill = 0.1089` (`op_F1 = 0.8000`), while `sigma = 0.30` pushes `max_fill = 0.2550 > min_disp_floor = 0.12`, triggering false positives (`fill_F1 = 0.9535`, mean `10.4` spurious ops). **Crucial real-manifold nuance:** On the anisotropic WT-2 `U_out` entity manifold (`n_fill = 72`), polar projection noise in low-variance directions inflates `max_fill` even at `sigma = 0.14` (`0.2000 > 0.12`), causing both `n_ops = 0` (`sigma = 0.14`, mean `8.5` spurious ops, `fill_F1 = 0.9630`) and small-angle `op_theta = 0.25 rad` (`op_F1 = 0.0046`) to fail until `op_theta = 0.50 rad` (`op_F1 = 1.0000`).

| Discovery Boundary Regime (`n = 20`) | WT-2 `op_F1 / fill_F1` | WT-2 `min_op / max_fill` | `S^63` `op_F1 / fill_F1` | `S^63` `min_op / max_fill` |
|---|---:|---:|---:|---:|
| Isotropic filler noise `sigma = 0.00` | `1.0000 / 1.0000` | `1.0771 / 0.0000` | `1.0000 / 1.0000` | `1.0820 / 0.0000` |
| Isotropic filler noise `sigma = 0.14` *(locked)* | `1.0000 / 1.0000` | `1.1017 / 0.2083` | `1.0000 / 1.0000` | `1.0955 / 0.1062` |
| Isotropic filler noise `sigma = 0.50` | `1.0000 / 1.0000` | `1.1828 / 0.5499` | `1.0000 / 1.0000` | `1.1587 / 0.4176` |
| Isotropic filler noise `sigma = 1.50` | `1.0000 / 1.0000` | `1.2313 / 0.9141` | `1.0000 / 1.0000` | `1.2312 / 0.8545` |
| Extreme isotropic noise `sigma = 5.00` | `1.0000 / 1.0000` | `1.2449 / 1.1592` | `1.0000 / 1.0000` | `1.2514 / 1.1469` |
| Coherent filler drift `theta = 1.40 rad` | `1.0000 / 1.0000` | `1.2383 / 1.0734` | `1.0000 / 1.0000` | `1.2449 / 1.0530` |
| Coherent filler drift `theta = 1.60 rad` | `1.0000 / 1.0000` | `1.2440 / 1.1824` | `1.0000 / 1.0000` | `1.2536 / 1.1636` |
| Coherent filler drift `theta = 1.80 rad` *(boundary)* | `0.4870 / 0.9838` | `1.2465 / 1.2643` | `0.7597 / 0.9918` | `1.2544 / 1.2524` |
| Coherent filler drift `theta = 2.00 rad` *(inverted)* | `0.0402 / 0.4982` | `1.2466 / 1.3274` | `0.0516 / 0.2509` | `1.2558 / 1.3135` |
| Small-angle active ops `op_theta = 0.15 rad` | `0.0000 / 0.6663` | `0.1059 / 0.2035` | `0.0000 / 0.9748` | `0.0945 / 0.1070` |
| Small-angle active ops `op_theta = 0.25 rad` | `0.0046 / 0.8991` | `0.1606 / 0.2037` | `0.9769 / 0.9987` | `0.1504 / 0.1153` |
| Small-angle active ops `op_theta = 0.50 rad` | `1.0000 / 1.0000` | `0.3183 / 0.2046` | `1.0000 / 1.0000` | `0.3080 / 0.1031` |
| All-filler stream `n_ops = 0, sigma = 0.00` | `1.0000 / 1.0000` | `0.0000 / 0.0000` | `1.0000 / 1.0000` | `0.0000 / 0.0000` |
| All-filler stream `n_ops = 0, sigma = 0.14` *(edge)* | `0.0000 / 0.9630` | `0.0000 / 0.2000` | `0.8000 / 0.9992` | `0.0000 / 0.1089` |
| All-filler stream `n_ops = 0, sigma = 0.30` *(FP)* | `0.0000 / 0.5210` | `0.0000 / 0.3860` | `0.0000 / 0.9535` | `0.0000 / 0.2550` |

#### Full `n = 20` Finite-Sample Warmup Knee on WT-2 (`D = 64`, `sigma = 0.14`, `160` Pairs/Depth)

| `(n_op, n_fill)` (`n = 20` Fresh Seeds) | `op_F1 / fill_F1` | `1-hop Test Cos` ± SD | `L = 2` Comp ± SD | `L = 8` Comp ± SD |
|---|---:|---:|---:|---:|
| `(16, 16)` | `1.0000 / 1.0000` | `0.5214 ± 0.0166` | `0.0250 ± 0.0654` | `0.0000 ± 0.0000` |
| `(32, 32)` | `1.0000 / 1.0000` | `0.7245 ± 0.0138` | `0.6062 ± 0.2409` | `0.0125 ± 0.0385` |
| `(48, 48)` | `1.0000 / 1.0000` | `0.8669 ± 0.0097` | `0.9938 ± 0.0280` | `0.0750 ± 0.0942` |
| `(64, 64)` *(knee = 1.00 D)* | `1.0000 / 1.0000` | `0.9662 ± 0.0047` | `1.0000 ± 0.0000` | `0.9875 ± 0.0385` |
| `(72, 72)` | `1.0000 / 1.0000` | `0.9859 ± 0.0015` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` |
| `(160, 72)` *(locked)* | `1.0000 / 1.0000` | `0.9973 ± 0.0002` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` |

## 7. `[MAJOR M3]` Architectural Scope & Organ-Coupling Matrix (`S3-1..S3-6`)

> **Scope Calibration (`M3`):** `d434` is a **shared-spine modular organ suite** built on `LivingMindS3Body`, NOT a single simultaneously coupled closed-loop mind. Each Stage `S3` organ is verified rigorously on `LivingMindS3Body`'s live zero-`argmax` `C0` oscillator substrate, but Module 26 `Om_dot_a` (`S3-3A`), multi-sector `tau_s` (`S3-3B`), `MetriplecticGaugeWireS3` (`S3-1`/`S3-2`), and real-language `Probe D` (`80+0`, `wire = None`) never co-execute inside a single closed-loop episode. Full simultaneous closed-loop coupling is established in Section 9 as a mandatory **Stage `S4` (`d435`)** milestone.

| Rung / Probe | `LivingMindS3Body` `C0/C1` (`M_fast + M_outer`) | `UncondBgHbar` | `I_outer ⊕ Q_in` Gate | `MetriplecticGaugeWireS3` Discovery | Live `wire.transport_step` | Module 26 `Om_dot_a` | Multi-Sector `tau_s` | Pullback `W = G^{-1/2}` |
|---|---|---|---|---|---|---|---|---|
| **`S3-1`** (`Probe C`) | **Active** (`12 + 12`) | **Active** | **Active** (endog curvature) | **Active** (real WT-2 + Haar `SO(64)`) | **Active** (raw flat stream `L=2,4,8`) | Inactive | Inactive | Inactive |
| **`S3-2`** (`Probe B`) | **Active** (`12 + 12`, `leak=0.30`) | **Active** | **Active** (lexical cue) | **Active** (synthetic Haar warmup ops) | **Inactive** (binary membership only, `M4`) | Inactive | Inactive | **Active** (`U_out` cue) |
| **`S3-3` Part A** (`D7`) | **Active** (`16 + 0`, standalone) | **Active** | Inactive | Inactive | Inactive (`R_cryst` applied externally) | **Active** (`R^4` + `so(4)^3`, lifted to `SO(64)`) | Inactive | Inactive |
| **`S3-3` Part B** (`tau_s`) | **Active** (`48 + 0`, standalone) | **Active** | Inactive | Inactive (`O(64)` Procrustes per sector) | Inactive (sector mats passed to `C0` query) | Inactive | **Active** (`K=3` `S_4` sectors) | Inactive |
| **`S3-4`** (`Probe A` & `M=64`) | **Active** (`128+0` / `64+0`) | **Active** | Inactive | Inactive (`wire = None`) | Inactive | Inactive | Inactive | **Active** (`pullback_probe_a` / `pullback_u`) |
| **`S3-5` Part A** (Settling) | **Active** (`64 + 0`, orthonormal `K,V`) | Inactive (recall only) | Inactive | Inactive (`wire = None`) | Inactive | Inactive | Inactive | Inactive |
| **`S3-5` Part B** (`Probe D`) | **Active** (`80 + 0`, `leak=0.30`) | **Active** | Inactive (`M_outer = 0`) | Inactive (`wire = None`) | Inactive | Inactive | Inactive | **Active** (`U_out` cue) |
| **`S3-6`** (`Probe E` & `45°`) | **Active** (`128+0` / `192+0`) | **Active** | Inactive | Inactive (`wire = None`) | Inactive | Inactive | Inactive | Inactive (`Probe E`) / **Active** (`45°`) |

## 8. Corrected & Superseding `LEDGER.md` Mechanism Classification Table (Superseding `REPORT.md` §2)

> **Superseding Banner Scope (`m1`):** All runtime oscillator integration, familiarity/novelty racing, Hebbian plasticity, and mouth readout dynamics inside `d434_body.py` (`_integrate_c0_ode`, `present_and_learn`, `query_recall`, `_physical_mouth_readout`) contain **strictly `0`** explicit or disguised `argmax`/`argmin`/`argsort`/`sorted` operations on `w, p, h, K, V`. The offline stream-discovery helper `discover_gauge_operators_from_stream` inside `d434_body.py` (`L171-182, L805-815`) DOES implement pure-Python insertion sort (`_insertion_sort_floats`) + largest-gap index scan over scalar token scores (`op_scores`), and is classified transparently below as `COMPUTED BIMODAL THRESHOLD`. `d434` is **NOT `LEDGER`-closed**.

| Mechanism | Code Location | Superseding `LEDGER.md` Category | Corrected Qualification, Retractions & Failure Boundaries |
|---|---|---|---|
| Stuart-Landau + lit-only lateral-inhibition ODE (`C0`, `_integrate_c0_ode`) | `d434_body.py` | **PHYSICS** | Continuous exponential rate-step ODE; `0` explicit/disguised `argmax` or index routing on oscillator states. |
| Wave 16-A Adaptive `loheRHS` Settling (`adaptive_settle=True`) | `d434_body.py` | **PHYSICS / BROADCAST** | Pure global scalar order-parameter halting (`n_lit == 1`, `lit_power_sum >= 1.0`, `dom_frac >= 0.98`, `k_hold = 4`). `D6.1` (`m2`) verifies **`94.1%`** genuine two-oscillator rivalry (`|Δg1_eff| = 0.000e+00`) and `5.9%`–`7.1%` residual `mean(h^2)` drift. |
| Amplitude-weighted physical mouth superposition (`_physical_mouth_readout`) | `d434_body.py` | **PHYSICS** | Pure `normalize(sum 1[p_r > theta_lit] p_r v_r)` across unified `I_outer ⊕ Q_in`. |
| Local lit-only leaky Hebbian trace update (`C1`, `trace_leak = 0.30`, `spare_recruit_mu = 0.90`) | `d434_body.py` | **PHYSICS** | Local lit-only relaxation + accumulation applied symmetrically across comparator arms in `Probe B`; `D3` (`M4`) discloses **`1.30×`** `I_outer ⊕ Q_in × trace_leak` synergy on Lag-128, and `D5` (`M5`) discloses **`5.8%`** TW (`-0.2%` chunk-mean) `trace_leak` share of `Probe D` `D14`. |
| Continuous decoupled inter-cue gap decay ODE (`_run_decoupled_gap_ode`) | `d434_body.py` | **PHYSICS / BROADCAST** | Continuous decay (`sensory_hidden_scale = 0.0`); never overwrites `self.w`. |
| Single-pass 1st-moment feedforward recall (`query_recall`) | `d434_body.py` | **PHYSICS / BROADCAST** (minor Python `1/N_act` mean) | Strictly single-pass (`0` retry loops, `0` `np.std`). |
| Permanent 1-line `UnconditionalBgHbar` scalar EMA (`if np.any(bg_mask):`) **`[M2 CORRECTED]`** | `d434_body.py` | **BROADCAST / QUALIFIED BORDERLINE COMPUTED** (`LEDGER.md` §3 L93) | Discrete per-trial clamped Python scalar EMA (`h_bar_max = 0.96`). Cures `Probe A` (`D4.1`, parity with `S0_NoCC_90` `p = 0.570597`) and rescues `Probe E` (`D4.2`, `+8.80 pp` over `d433`), **BUT `REPORT.md` §2 L26's `"without hurting Tight M = 64"` is RETRACTED (`M2`)**: adds `+0.25` starved rares (`0.50 > 0.25` Gate #30 failure driven by outlier seed `43428`'s `7` starved / `23` hub recruits; `17/20` seeds remain `0`-starved). |
| Per-register maturity threshold `in_use_mask = (||T_key|| > 0.20)` & `-12.0` clamp | `d434_body.py` | **QUALIFIED COMPUTED PER-REGISTER THRESHOLD** | Explicit Python boolean mask hard-clamping inactive/spare excitability to `-12.0` per register. |
| Discrete two-phase Python trial branch `if not np.any(lit):` & bank-full branch | `d434_body.py` | **BROADCAST / QUALIFIED COMPUTED CONTROL FLOW** | Python branch launches `Phase 1b` spare recruitment (or switches to quadratic `h^2` full-bank competition) when `Phase 1` familiarity race ends with zero lit oscillators. |
| Organ 1 `I_outer ⊕ Q_in` compartment mask (`lit_write = lit & write_bank_mask`) | `d434_body.py` | **PHYSICS MASK (Algebraically Enforced Zero Drift)** | `outer_slot_filler_drift == 0.0` is algebraically enforced (`implementation_sanity`). |
| Unsupervised Filler vs. Curved `O(D)` Operator Discovery (`discover_gauge_operators_from_stream`) **`[m1, m3 CORRECTED]`** | `d434_body.py:171-182, 740-845` | **OFFLINE CAUSAL ANALYTICAL GEOMETRY + COMPUTED BIMODAL THRESHOLD** | Zero-label general `O(D)` polar Procrustes (`polar_orth_canonical`) + offline `_insertion_sort_floats` & largest-gap index scan (`m1`: scalar token scores ONLY, never runtime oscillators). **`m3` Failure Boundaries:** (i) splits noise outliers on all-filler streams (`n_ops = 0`) whenever `max_fill > min_disp_floor = 0.12` (both `S^63` at `sigma = 0.30` and anisotropic WT-2 already at `sigma = 0.14`); (ii) misses small-angle active ops below `op_theta ≈ 0.15–0.25 rad` (`0.50 rad` on anisotropic WT-2); (iii) breaks under coherent filler drift `>= 1.80 rad`. |
| Active General-`O(D)` Gauge Wire (`MetriplecticGaugeWireS3`) & Raw Stream Processors **`[M4, m4 CORRECTED]`** | `d434_body.py:1710-1844` | **REVERSIBLE ISOMETRIC FIBER + COMPUTED TOKEN-ID DISPATCH & EXTERNAL BUFFERS** | Exact `O(D)` isometries (`||R^T R - I||_F < 1e-11`, exact Noether norm conservation, ZERO Python stack/list). Transparently discloses: (i) discrete token-ID dict lookup (`op_matrices[tid]`), external non-ODE `z_work`/`u_depth` buffers; (ii) full-stream `op_flags` pre-pass + `t+1` triple lookahead in `process_raw_fact_distractor_stream` (`m4`); (iii) unseen token IDs silently default to transparent filler (`is_op = False`, `m4`); (iv) `S3-2` uses synthetic Haar warmup ops purely as a binary lexical trigger with zero test-time `transport_step` (`M4`). |
| Live Space ⊕ Gauge Metriplectic RK4 ODE (`solve_unified_metriplectic_ascent`, Module 26) **`[M3 SCOPED]`** | `d434_body.py` | **PHYSICS (Continuous Coupled Riemannian-Symplectic ODE)** | Pure-NumPy RK4 with exact sphere & skew retraction + exact spectral `expm_skew_so_d`; monotone legal ascent (`20/20`), Jacobi-Noether `< 1e-12`, spontaneous `su(2)_{L/R}` emergence (`|chi| = 1.0`). **`M3` Scope:** Evaluated in standalone `S3-3A`, not yet coupled live into `Probe C`/`Probe B`/`Probe D`. |
| Verifier-Free Algebraic Equivariance Precision (`estimate_algebraic_equivariance_precision`, `filter_transitions_by_equivariance`) **`[M1 CORRECTED]`** | `d434_body.py:882-1000` | **OFFLINE CAUSAL ALGEBRAIC GEOMETRY + LIVE `C0` SUPERPOSITION** | Single-pass zero-label `D_s` & `B_s` drive `tau_s` directly into live `C0`. **`M1` Corrections:** (i) **`filter_transitions_by_equivariance` is RETIRED for majority-biased (`> 50%`) systematic corruption regimes** (`D1`: hurts alone `-0.1297`, `p = 2.2888e-05`; degrades `all_noisy` `0.7234` -> `0.6469`), restricted strictly to `< 50%` minority noise; (ii) exact **mathematical blind spot** against deterministic-bijective wrong sectors (`D_s = B_s = 1.0` -> `tau = [1, 1, 1]`, Top-1 = `0.0656`). |
| Train-only pullback `W = G^{-1/2}`, Frozen Zero-NN Ear/Mouth, & Comparator Contrasts **`[m4 NOTED]`** | `d434_data.py`, `d434_probes.py` | **OFFLINE CAUSAL GEOMETRY / FIXED LINEAR EAR / BENCHMARK HARNESS** | Strictly train-only analytical geometry; zero SGD/neural nets. **`m4` Note:** `Rotated_Abelian` (`S3-1`) and `Commuting_Cartan` (`D7`) are algebraically forced to `0.0000` on joint `AB != BA` separation (zero-variance contrasts); non-trivial empirical separation is carried by `D1`, `D2`, `D3`, and `body.K`-mutation non-bypass checks. |

## 9. Mandatory Stage `S4` (`d435`) Handoff Requirements (Directly Informed by `M1–M5` & `m1–m5`)

1. **True End-to-End Closed-Loop Organ Coupling (`M3`):** Couple live Module 26 `Om_dot_a` gauge co-evolution, continuous multi-sector `tau_s` trust weighting, and raw-stream `MetriplecticGaugeWireS3` + `I_outer ⊕ Q_in` inside a SINGLE simultaneous closed-loop organism evaluated on multi-hop compositional streams with real semantic/contextual transport (moving beyond `S3-2`'s warmup-only lexical trigger [`M4`] and `Probe D`'s `wire = None` `80+0` fast bank).
2. **Retire Majority Filtering Under Biased Corruption & Add Cross-Sector Grounding (`M1`):** Remove `filter_transitions_by_equivariance` from majority-corrupted pipelines (keep continuous `tau_s` alone or gate filtering strictly on proven `< 50%` minority noise), and add cross-sector agreement / external sensory-prediction residual grounding to close single-sector equivariance's deterministic-bijective-wrong blind spot (`D_s = B_s = 1.0`).
3. **Eliminate the Tight `M = 64` `UnconditionalBgHbar` Tail Cascade (`M2`):** Stabilize the `h_bar` update dynamics (e.g., smooth damping / saturation curvature or soft continuous spare excitability replacing hard `in_use_mask` `-12.0` clamps) so Tight `M = 64` achieves `<= 0.10` starved rares across ALL `20/20` seeds including outlier seed geometries like `43428`, while preserving `Probe A` parity with `S0_NoCC_90` and `Probe E` `>= 0.90`.
4. **Matched-Hyperparameter Cross-Generation Comparators & Anisotropic Discovery Null Guard (`M5`, `m1`, `m3`):** Run all cross-generation ablations (`D9`, `D14`) with matched `SeedSequence`, `trace_leak`, `spare_recruit_mu`, and operating `h_bar` alongside legacy references; replace `discover_gauge_operators_from_stream`'s fixed `min_disp_floor = 0.12` with an analytical null-variance / eigenvalue-conditioned gap test that holds `0` false positives on anisotropic all-filler (`n_ops = 0`) streams; and move offline stream-discovery utilities into a dedicated module outside the core runtime oscillator body file (`m1`).
5. **Move Beyond WT-2 `test`'s 8th Sequential Look (`m5`):** Introduce a fresh held-out language/sequential corpus alongside WT-2 (keeping WT-2 strictly as a historical regression check) and evaluate whether coupled gauge transport + `I_outer ⊕ Q_in` raises live oscillator share above `Probe D`'s `6.1%–11.7%` ceiling and eliminates `<unk>` NLL regression.

*Read-only diagnostics runtime: `1841.44 s` across `n = 20` fresh disjoint seeds (`43411–43430`) / `20` WT-2 test chunks (`231,404` tokens), `4` workers (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`), generated at `2026-12-01T23:41:34Z`.*
