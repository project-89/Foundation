# Superseding Read-Only Forensic Addendum (`d439_role_bound_fluent_mind_speech`)

**Superseding Headline Verdict:** **`STAGE S8 PARTIAL / SCOPE-QUALIFIED (4/6 SCOPED SURVIVING RUNGS [RBS-2 SCOPED, RBS-3, RBS-4, RBS-6 + D11 + I_OUTER RESET]; RBS-1 SPOKEN PROSE & RBS-5 L=10/CONTINUOUS ARCHIVE PPL REFUTED; 24/25 NON-M1 SEALED GATES [25/25 WITH STATELESS C_12; 25/26 RAW SEALED -> 26/26 WITH GATE 15 SCOPED]; 43/43 PREREG_LOCK)`**

> **EXPLORATORY / POST-HOC READ-ONLY DIAGNOSTICS — SUPERSEDING PROSE NOTICE:** This addendum is rendered **100% programmatically** from [neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json), [results_d439.json](results_d439.json), and [audit_extract.json](audit_extract.json) following the independent cold-start adversarial Round 1 live-probing audit ([neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md): **`2` Blocking (`B1`–`B2`) / `4` Major (`M1`–`M4`) / `3` Minor (`m1`–`m3`)**, verdict **`MAJOR_ISSUES`**). All **`43/43`** cryptographically locked pre-fresh inputs (`PREREG_LOCK.json`, SHA-256 `a0fbde88249ced50ac34c85be8dea59cf1fa99dc84a2dda5b48a87977fb554ce`) and all `5` sealed confirmatory fresh outputs at commit `f1b6c3f20` remain **100% bit-for-bit unmodified** (`0` locked or sealed files touched). Every diagnostic bundle below (`D1_R2`–`D5_R2`) runs at **FULL confirmatory scope** (`n = 20` fresh disjoint seeds `43911–43930`, `240` `RBS-1` pairs / `480` sentences, `160` `RBS-2` passages / `640` sentences, `120` `RBS-4` 3-hop episodes, all `20` WT-2 & `20` PTB chunks across all `L ∈ {1, 3, 6, 10}`, and `320` `M = 10,240` `C_12` counterfactual queries) using exact `2^20` DP Wilcoxon tests and `95%` Student-t CIs, is strictly **EXPLORATORY / POST-HOC READ-ONLY**, and **explicitly supersedes** the `6/6` Primary / `14/14` Secondary claims, self-audited `pivot_splice_rate == 0.0000`, and unqualified prose statements in [REPORT.md](REPORT.md). Four of six rungs survive under fair controls with honest scope qualifications (`RBS-2` scoped, `RBS-3`, `RBS-4`, `RBS-6 + D11 + I_outer reset`), while **`RBS-1` spoken role-swap prose** and **`RBS-5` (`RBS-5B` `L = 10` non-local archive PPL gain over matched `EMA_0.78` & `RBS-5A` continuous-stream oscillator PPL gain over matched `Direct_DocEMA`)** are formally **DOWNGRADED / REFUTED**.

## 0. Executive Forensic Summary & Sealed-Alignment Integrity Receipts

| Audit Dimension | Full-`n = 20` / Full-Confirmatory Receipt |
|---|---|
| **Superseding Stage `S8` Verdict** | **`STAGE S8 PARTIAL / SCOPE-QUALIFIED (4/6 SCOPED SURVIVING RUNGS [RBS-2 SCOPED, RBS-3, RBS-4, RBS-6 + D11 + I_OUTER RESET]; RBS-1 SPOKEN PROSE & RBS-5 L=10/CONTINUOUS ARCHIVE PPL REFUTED; 24/25 NON-M1 SEALED GATES [25/25 WITH STATELESS C_12; 25/26 RAW SEALED -> 26/26 WITH GATE 15 SCOPED]; 43/43 PREREG_LOCK)`** |
| **Round 1 Adversarial Verdict** | **`MAJOR_ISSUES`** (`2B / 4M / 3m`; verbatim copy SHA-256 `440c125ed5d14325...`) |
| **Addendum Epistemic Status** | **EXPLORATORY / POST-HOC READ-ONLY DIAGNOSTICS** (strictly 4 additive files; `0` locked/sealed edits) |
| **Sealed Confirmatory Family (`n = 20`, `43911–43930`)** | Raw: **`6/6`** Primary Holm, **`14/14`** Secondary BH-FDR (`0` reversals); Post-Audit: **`4/6`** Scoped Surviving Rungs (`RBS-2` scoped, `RBS-3`, `RBS-4`, `RBS-6`), **`RBS-1` Spoken Prose & `RBS-5` `L = 10`/Continuous PPL Refuted** |
| **Audited Non-Tautological Gate Tally (`M1`, `M2`, `m1`, `m3`)** | Raw sealed: **`25/26`** (`0` hard-masked tautology gates; sole failure Gate 25 `18/20` stateful carry); Excl. `M1`-scoped Gate 15: **`24/25`** (**`25/25`** with stateless `C_12` in `D4_R2`; **`26/26`** overall with Gate 15 scoped body+archive-only & `m1`/`m3` closed in `D5_R2`); strictly un-caveated in sealed run: **`21/22`** |
| **Pre-Fresh Cryptographic Lock (`PREREG_LOCK.json`)** | `verified = True` (**`43/43 ALL MATCH`**) |
| **Pure-Physics AST Purity (`run_neon_r2_diagnostics.py`, `d439_body.py`, `d439_voice.py`)** | Script: `0` bare asserts, `0` forbidden imports (`workers = 4 <= 4`); `d439_body.py`: **`0`** `argmax`/sort/ranking; `d439_voice.py`: **`0`** `source_6grams` peeking |
| **Sealed Recomputation & Alignment (`max \|diff\|`)** | Holm-6: `0.000e+00` / BH-14: `0.000e+00` / `D1_R2`: `0.000e+00` / `D2_R2`: `0.000e+00` / `D3_R2`: `0.000e+00` / `D4_R2`: `0.000e+00` / `D5_R2`: `0.000e+00` |
| **Addendum-to-JSON On-Disk Parity Verification** | `n_tokens_verified = 528`, `n_table_rows_parsed = 78`, `malformed_table_rows = 0`, **`max \|diff\| = 0.000e+00`** |

### Complete Round 1 Findings & Full-`n = 20` Forensic Disposition (`B1–B2`, `M1–M4`, `m1–m3`)

| Finding | Severity | Rung / Location | Section | Full-`n = 20` Forensic Receipt & Superseding Ruling |
|---|---|---|---|---|
| **`B1`** | **Blocker** | `RBS-5`, `S9–S12` (`d439_probes.py:1597–1850`) | **§1 (`D1_R2`), §6** | **REFUTED:** At `L = 10`, `LiveMind_FoldCore - Severed_Matched` (`EMA_0.78`) is **EXACT NULL** on WT-2 (`+0.0004`, `p=0.595819`) and a **SIGNIFICANT LOSS** on PTB (`-0.0029`, `p=0.001690`); `EMA_0.78` accounts for **`99.1%`** (WT-2) / **`112.7%`** (PTB) of `LiveMind_FoldCore`'s gain. Fair `S10` (`LM_GCM - Sev_GCM`) is null on WT-2 (`-0.00038`, `p=0.927279`) and loses on PTB. In `RBS-5A`, zero-oscillator `Direct_DocEMA` beats `LiveMind_PoE` AND `Direct_DocEMA_GeomCacheMix` beats `LiveMind_GeomCacheMix` **`20/0/0`** on BOTH WT-2 & PTB (`p=1.9073e-06`), and `Direct_DocEMA` beats `LiveMind_PoE` **`20/0/0`** on zero-count novel tokens (`S12`). Narrow confirmed facts retained: WT-2 `L = 1` archive lift `+0.0086` (`20/0/0`) and `Pure_yMind > Base_MKN5` `+0.0418` (`20/0/0`) at `L = 10`. |
| **`B2`** | **Blocker** | `RBS-1`, `S1` (`d439_probes.py:472–518`, `d439_voice.py:1852–1866`) | **§2 (`D2_R2`), §6** | **UNCONFIRMED / REFUTED (SPOKEN PROSE):** Across all `240` pairs (`480` sentences), **`75.4%`** (`362/480`) collapse to `"it was not until..."`, **`77.1%`** (`370/480`) have ZERO content words in the Subject slot, median `Lex_sep = 0.0000` (`169/240` = `70.4%` exact zero), Paired Pure-Lex Swap Accuracy is only **`4.2%`** (`10/240`), and ablating `gamma_role_phase_align = 0.0` collapses `Z_sep` by **`87.8%`** and `Lex_sep` by **`86.4%`**. Only algebraic body-level Module 31 tensor binding/recall is retained (`unbind_err = 0.0`, `min_cos = 1.0000` across `480` recalls). |
| **`M1`** | **Major** | `RBS-2`, `S2`, `S6`, Gate 15 (`d439_probes.py:666–918`) | **§3 (`D3_R2`), §5** | **SCOPED & MITIGATED AT FULL `n = 20`:** Confirmed `body.V_role == 0.000e+00` and `body.T_role_val == 0.000e+00` across all `20` seeds (`page_roles_by_id` side-dict bypass). Removing the side-dict (`S8_NoSideDict_BodyArcOnly`, `y_roles = None`) retains **`Lex = 0.0902`** (still beats `Severed_Null` `20/0/0`, `p=1.9073e-06`, beats `HotOnly_Matched90` `18/0/2`, and improves MKN-5 fluency NLL vs `d438_FlatTilt` `20/0/0`); `S6_NoSideDict` still achieves `+0.3018` Lex flip (`20/0/0`). Gate 15 scoped as body+archive-only. |
| **`M2`** | **Major** | `RBS-6` Gate 25 (`d439_probes.py:1970–2123`) | **§4 (`D4_R2`), §5** | **HARNESS BUG DIAGNOSED & CURED READ-ONLY:** Sealed stateful sweep suffers `91/320` (`28.4%`) per-query inversions (`18/20` monotonic, failing seeds `43911, 43920`) from cross-query `w` carry. True stateless per-query counterfactual achieves **`20/20` strictly monotonic seeds (`0/320` violations)**, `t(0.20)=81.75 < t(0.55)=84.40 < t(0.80)=92.13` (both shifts `p=1.9073e-06`, static-bath floor `1 - B_quiet >= 0.854`). |
| **`M3`** | **Major** | `RBS-2`, `S4`, `S5` (`d439_voice.py:1269, 2052–2064, 2633–2664`) | **§3 (`D3_R2`)** | **SPLICE TAUTOLOGY RETRACTED & `S4`/`S5` SCOPED:** Self-audited `pivot_splice_rate == 0.0000` is **RETRACTED**; independent broad-verb (`1720` verbs, `cnt >= 2`) + prepositional-frame audit finds **`51/640`** (`7.97%`) spliced sentences (incl. `SPEECH_GALLERY.md:L135` `rendezvoused ... was`). `S4` (`4g` reduction) is driven by asymmetric `pauli_train_4gram/5gram` (`S8_No4g5gReg`: `4g=0.693` vs `d438`: `0.547`); `S5` (`Anaphora`) trades off NLL (`2.172` vs `2.275`); `26.9%` of Sentences 2–4 open with `"this was followed"` or `"in addition to"`. |
| **`M4`** | **Major** | `RBS-4` (`d439_probes.py:1427–1460`) | **§5 (`D5_R2.1`)** | **DISCLOSED AT FULL `n = 20` (`120` EPISODES):** On identical `RBS-4` archives, `S8` trades closed-loop semantic bandwidth for local MKN-5 fluency (`2.154` vs `d438` `2.295`): `cos(s1, h1) = 0.731` vs `0.830` (`Hop-2`: `83.3%` vs `90.8%`); `cos(s2, h2) = 0.576` vs `0.798` (`Hop-3`: `54.2%` vs `86.7%`). `RBS-4` still strongly beats fair `OpenLoop_Pauli` (`20/0/0`) and `Scrambled_Ear_Null` (`18/0/2`). |
| **`m1`** | **Minor** | Body Unit #9 & Gate 23 (`d439_body.py:2161`, `d439_probes.py:1892`) | **§5 (`D5_R2.3`)** | **CLOSED WITH REAL FUTURE MUTATION:** Both Body Unit #9 (`prefix_diff = 0.000e+00`, `final_diff = 6.0000`) and full-`n = 20` `RBS-5B` WT-2 + PTB (`40/40` checks: `body_prefix_diff = 0.000e+00`, `nll_prefix_diff = 0.000e+00`, `min_final_diff = 0.3970`) are verified exact. |
| **`m2`** | **Minor** | `RBS-3` `Abelian_Z2_Exact` (`d439_probes.py:1099–1220`) | **§5 (`D5_R2.2`)** | **ALGEBRAICALLY PROVED & DISCLOSED:** Exhaustive verification proves `Z_2` hits `0/516` (`L = 8`) and `0/16380` (`L = 13`, exact `RBS-3` length) order-sensitive `S_3` chains via the reversal anti-automorphism. Primary `RBS-3` & `S7` test fair non-degenerate `SchurR1_SO2` / `BFrame_SO2`, so `RBS-3` stands confirmed. |
| **`m3`** | **Minor** | Docstring `L28`, Norm Scope, PTB 5th Look | **§5 (`D5_R2.4`)** | **CLOSED & DISCLOSED:** Stale docstring `d439_probes.py:L28` (`0.20/0.60/0.85` vs locked `0.20/0.55/0.80`) documented; expanded multi-arm/multi-token full-vocab normalization verified across `198` checks (`max_err = 1.688e-14`); PTB 5th sequential look explicitly flagged. |

---

## 1. `D1_R2` (`B1` — Full-`n = 20` `RBS-5B` & `RBS-5A` Fair Matched-Control Audit: Mandatory Retraction)

- **Sealed Alignment Receipt:** Replay of ALL `8` sealed `RBS-5B` arms (`L ∈ {1, 3, 6, 10}`, Full & `Ret48`) and ALL `5` sealed `RBS-5A` arms across all `20` fresh seeds on WT-2 & PTB matches `results_d439.json` to **`max |diff| = 0.000e+00`**.
- **MANDATORY RETRACTION (`RBS-5` Primary & `S9–S12` Secondary):** Both **`RBS-5` (`RBS-5B` `L = 10` non-local episodic-return PPL gain over matched local `EMA_0.78`)** and **`RBS-5A` (continuous-stream oscillator PPL gain over matched `Direct_DocEMA` & `Direct_DocEMA_GeomCacheMix`)** are hereby formally recorded as **REFUTED** on BOTH WikiText-2 and Penn Treebank (5th look). The pre-registered Primary `RBS-5` (`+0.050923`) and Secondary `S9` (`+0.021980`) compared `LiveMind_FoldCore` (`0.48 * EMA_0.78 + 0.52 * y_mind`) ONLY against `Direct_DocEMA_Slow` (`decay = 0.998`), which is drowned by `2,200` distractor tokens, masking the fact that **zero-archive `Severed_Matched` (`EMA_0.78`) alone accounts for `99.10%` of `LiveMind_FoldCore`'s WT-2 `L = 10` gain and `112.70%` of its PTB `L = 10` gain!**
- **Retained Narrow Confirmed Facts (Non-Local Archive Retrieval Signal vs. `Base_MKN5` / `EMA_Slow`):** (1) On WT-2 at short lag **`L = 1`**, `LiveMind_FoldCore` delivers a genuine, statistically significant marginal archive lift over matched `Severed_Matched` (`+0.0086 ± 0.0053`, `20/0/0`, `p=1.9073e-06` Full; `+0.0105` `Ret48`). (2) Even at `L = 10`, **`Pure_yMind`** (100% pure `FoldCoreArchive`, ZERO `EMA_0.78`) beats `Base_MKN5` (`+0.0418`, `20/0/0`, `p=1.9073e-06`) and `Direct_DocEMA_Slow` (`+0.0430`, `20/0/0`) on WT-2 and `+0.0155` (`19/0/1`) on PTB — proving the archive genuinely retrieves non-local Part-1 topic geometry (`78.1%` WT-2 early Part-1 page hit rate at `L = 10`), **but NOT strongly enough to outperform zero-archive `EMA_0.78` (`Severed_Matched`) or `Severed_Matched_GeomCacheMix` at `L = 10`!**

### 1.1 `RBS-5B` Full-`n = 20` Fair Matched-Control Decay Across Lag `L ∈ {1, 3, 6, 10}` (`LiveMind_FoldCore - Severed_Matched`)

| Corpus & Lag | `LM - Sev` Full (`95% CI`, W/T/L, `p`) | `LM - Sev` Ret48 (W/T/L, `p`) | `LM - Sev` Early `[0:16)` (W/T/L, `p`) | `LM - Sev` Post-Q `[8:16)` (W/T/L, `p`) | Early Part-1 / Late Dist-Only Hit % |
|---|---|---|---|---|---:|
| **WT-2 `L_1`** | `+0.0086 ± 0.0053` (`[+0.0061, +0.0110]`, `20/0/0`, `p=1.9073e-06`) | `+0.0105` (`19/0/1`, `p=9.5367e-06`) | `+0.0103` (`17/0/3`, `p=0.000851`) | `+0.0074` (`12/0/8`, `p=0.048441`) | `100.0%` / `0.9%` |
| **WT-2 `L_3`** | `+0.0038 ± 0.0051` (`[+0.0015, +0.0062]`, `13/0/7`, `p=0.006390`) | `+0.0049` (`15/0/5`, `p=0.010689`) | `+0.0058` (`13/0/7`, `p=0.113987`) | `+0.0064` (`12/0/8`, `p=0.105398`) | `88.1%` / `7.9%` |
| **WT-2 `L_6`** | `+0.0016 ± 0.0044` (`[-0.0005, +0.0036]`, `12/0/8`, `p=0.075851`) | `+0.0033` (`11/0/9`, `p=0.089695`) | `+0.0103` (`16/0/4`, `p=0.005581`) | `+0.0113` (`15/0/5`, `p=0.013617`) | `85.6%` / `15.7%` |
| **WT-2 `L_10`** | `+0.0004 ± 0.0052` (`[-0.0020, +0.0029]`, `13/0/7`, `p=0.595819`) | `+0.0022` (`12/0/8`, `p=0.216167`) | `+0.0068` (`12/0/8`, `p=0.053169`) | `+0.0114` (`15/0/5`, `p=0.004860`) | `78.1%` / `25.5%` |
| **PTB `L_1`** | `+0.0022 ± 0.0043` (`[+0.0002, +0.0043]`, `14/0/6`, `p=0.013617`) | `+0.0012` (`11/0/9`, `p=0.409098`) | `+0.0044` (`13/0/7`, `p=0.230513`) | `+0.0040` (`13/0/7`, `p=0.261099`) | `98.1%` / `0.4%` |
| **PTB `L_3`** | `-0.0007 ± 0.0039` (`[-0.0025, +0.0012]`, `8/0/12`, `p=0.430433`) | `+0.0003` (`10/0/10`, `p=0.898317`) | `+0.0048` (`13/0/7`, `p=0.089695`) | `+0.0023` (`12/0/8`, `p=0.452375`) | `75.6%` / `10.6%` |
| **PTB `L_6`** | `-0.0021 ± 0.0035` (`[-0.0038, -0.0005]`, `7/0/13`, `p=0.026642`) | `-0.0014` (`7/0/13`, `p=0.348810`) | `+0.0049` (`11/0/9`, `p=0.202450`) | `+0.0022` (`11/0/9`, `p=0.674223`) | `73.1%` / `27.1%` |
| **PTB `L_10`** | `-0.0029 ± 0.0037` (`[-0.0046, -0.0012]`, `4/0/16`, `p=0.001690`) | `-0.0024` (`6/0/14`, `p=0.097307`) | `+0.0005` (`10/0/10`, `p=1.000000`) | `-0.0005` (`9/0/11`, `p=0.869488`) | `58.8%` / `39.6%` |

### 1.2 `RBS-5B` `L = 10` Full-`n = 20` `Pure_yMind` & Fair `S10` (`LiveMind_GeomCacheMix - Severed_Matched_GeomCacheMix`) Decomposition

| Corpus & Window (`L = 10`, `n = 20`) | `Pure_yMind - Base_MKN5` (W/T/L, `p`) | `Pure_yMind - Severed_Matched` (W/T/L, `p`) | Fair `S10`: `LM_GCM - Sev_GCM` (W/T/L, `p`) | Verdict |
|---|---|---|---|---|
| **WT-2 Full `[0:128)`** | `+0.04178` (`20/0/0`, `p=1.9073e-06`) | `-0.00744` (`4/0/16`, `p=0.001017`) | `-0.00038` (`11/0/9`, `p=0.927279`) | **NULL vs `Sev_GCM`** |
| **WT-2 Ret48 `[0:48)`** | `+0.04142` (`20/0/0`, `p=1.9073e-06`) | `-0.00361` (`11/0/9`, `p=0.430433`) | `+0.00059` (`11/0/9`, `p=0.595819`) | **NULL vs `Sev_GCM`** |
| **WT-2 Early `[0:16)`** | `+0.03195` (`16/0/4`, `p=0.000708`) | `+0.00766` (`10/0/10`, `p=0.153646`) | `+0.00420` (`10/0/10`, `p=0.176853`) | **NULL vs `Sev_GCM`** |
| **PTB Full `[0:128)`** | `+0.01555` (`19/0/1`, `p=5.7220e-06`) | `-0.01047` (`1/0/19`, `p=5.7220e-06`) | `-0.00204` (`5/0/15`, `p=0.004860`) | **SIGNIFICANT LOSS vs `Sev_GCM`** |
| **PTB Ret48 `[0:48)`** | `+0.01452` (`15/0/5`, `p=0.001986`) | `-0.00887` (`4/0/16`, `p=0.003654`) | `-0.00141` (`8/0/12`, `p=0.189348`) | **NULL vs `Sev_GCM`** |
| **PTB Early `[0:16)`** | `+0.01202` (`13/0/7`, `p=0.082550`) | `-0.00236` (`9/0/11`, `p=0.621513`) | `+0.00126` (`10/0/10`, `p=0.474905`) | **NULL vs `Sev_GCM`** |

### 1.3 `RBS-5A` Continuous Stream Full-`n = 20` Fair Matched-Control Audit (`S11` & `S12` Refutation)

| Corpus (`n = 20` Chunks) | `LiveMind_PoE` vs `Direct_DocEMA` (NLL, W/T/L, `p`) | Fair `S11`: `LM_GCM` vs `Direct_DocEMA_GCM` (NLL, W/T/L, `p`) | Fair `S12` Novel Tokens: `LiveMind_PoE` vs `Direct_DocEMA` (W/T/L, `p`) | Algebraic `-ln(1-0.14)` Share of `S12` |
|---|---|---|---|---:|
| **WT-2** | `5.6833` vs `5.6700` (`-0.01333`, `0/0/20`, `p=1.9073e-06`) | `5.3101` vs `5.3049` (`-0.00527`, `0/0/20`, `p=1.9073e-06`) | `8.5339` vs `8.4922` (`-0.04176`, `0/0/20`, `p=1.9073e-06`) | `+0.150823` (**`55.2%`**) |
| **PTB (5th Look)** | `5.1345` vs `5.1208` (`-0.01376`, `0/0/20`, `p=1.9073e-06`) | `4.9983` vs `4.9907` (`-0.00761`, `0/0/20`, `p=1.9073e-06`) | `6.8215` vs `6.7775` (`-0.04406`, `0/0/20`, `p=1.9073e-06`) | `+0.150823` (**`67.1%`**) |

---

## 2. `D2_R2` (`B2` — Full-`n = 20` `RBS-1` `240`-Pair / `480`-Sentence Audit & Beam-Contrastive Ablation: Mandatory Retraction)

- **Sealed Alignment Receipt:** Exact full-`n = 20` (`240`-pair) replay matches `results_d439.json` to **`max |diff| = 0.000e+00`**.
- **MANDATORY RETRACTION (`RBS-1` Primary & `S1` Secondary Spoken Prose):** Spoken role-bound Subject/Object swap realization in `RBS-1` is formally downgraded to **`UNCONFIRMED / REFUTED`**. **Scope retained:** Algebraic body-level **Module 31 orthogonal role tensor binding & recall** inside `LivingMindS8Body` IS exact (`unbind_err = 0.0`, `swap_frob_err = 0.0`, and across all `480` `RBS-1` body recalls, `min_cos = 1.000000`, `mean_cos = 1.000000`, `body_swap_margin = +0.7745`).
- **Mechanistic Root Cause (Cold-Start `alpha_mix` Collapse + Beam-Contrastive Objective):** At step 0 after `.` (`prefix_tokens = []`, `thought_dir = None`), WT-2 MKN-5 has `delta_syn = p1 - p2 = 0.1114`, yielding `syntax_confidence_alpha(delta_syn) = 0.1448` (`14.5%` Mind weight vs `beta_mix_logp = 2.80`). The beam immediately locks onto `"it was not until..."`, triggers `q_pred: 0 -> 1` on `"was"` at token 1 (leaving Subject = `"it"` empty of content words!), and relies on `_global_bonus`'s explicit contrastive penalty (`+0.50 * dot(z_O, y_O) - 0.25 * dot(z_O, y_S)`, `d439_voice.py:1852–1866`) to steer the Object tail.

| `RBS-1` Condition (`n = 20` Seeds = `240` Pairs / `480` Sentences) | `"it was not until"` Rate | Empty-Subject Slot Rate | `Z_sep` Total (Subj / Obj Share) | `Lex_sep` Mean / **Median** (Subj / Obj Share) | `Lex_sep == 0` Pairs | Paired `Z` / **Pure-Lex** / **Both-Slot Lex** Swap Acc |
|---|---:|---:|---|---|---:|---|
| **`RoleBound_LiveMind` (Sealed Full)** | `75.4%` (`362/480`) | `77.1%` (`370/480`) | `+0.1336` (`+0.0388` [`29.1%`] / `+0.0948` [`70.9%`]) | `+0.0231` / **`0.0000`** (`+0.0053` [`23.0%`] / `+0.0178` [`77.0%`]) | `169/240` (`70.4%`) | `57.5%` / **`4.2%`** (`10/240`) / **`0.0%`** (`0/240`) |
| **Ablation: `gamma_role_phase_align = 0.0`** (Full Clause-Phased `(phi_S, phi_R, phi_O)` Retained!) | `95.4%` (`458/480`) | `96.7%` (`464/480`) | `+0.0162` (`+0.0095` / `+0.0067`) | `+0.0032` / **`0.0000`** (`+0.0015` / `+0.0016`) | `225/240` (`93.8%`) | `10.0%` / **`0.4%`** (`1/240`) / **`0.0%`** (`0/240`) |

- **Beam-Contrastive Ablation Collapse (`n = 20` paired):** Removing `gamma_role_phase_align` collapses `Z_sep` by **`87.8%`** (`+0.1174`, `20/0/0`, `p=1.9073e-06`) and collapses `Lex_sep` by **`86.4%`** (`+0.0200`, `20/0/0`, `p=1.9073e-06`).

---

## 3. `D3_R2` (`M1, M3` — Full-`n = 20` `RBS-2` Side-Dict Removal, Component Ablations, & Independent Broad-Verb Splice Audit)

- **Sealed Alignment & Side-Dict Bypass Proof (`M1`):** Exact full-`n = 20` (`160`-passage) replay matches `results_d439.json` to **`max |diff| = 0.000e+00`**, while confirming `max |body.V_role| == 0.000e+00` and `max |body.T_role_val| == 0.000e+00` across all `20` seeds (`RBS-2` reads `(z_S, z_R, z_O)` from the external Python dict `page_roles_by_id`, NOT from `LivingMindS8Body` or `FoldCoreArchive`).

### 3.1 Full-`n = 20` (`160`-Passage) `RBS-2` Side-Dict Removal & Component Ablation Matrix

| `RBS-2` Arm (`n = 20` Seeds = `160` Passages) | Pure-Lex TF-IDF | 64-Way Top-1 / Top-5 | `Z_sem` Cos | MKN-5 NLL (PPL) | Train `4g` / `5g` | Anaphora Cont. |
|---|---:|---:|---:|---:|---:|---:|
| `S8_Full_WithSideDict` (Sealed) | `0.0948` | `35.0%` / `74.4%` | `0.7824` | `2.275` (`9.9`) | `0.490` / `0.088` | `0.5332` |
| **`S8_NoSideDict_BodyArcOnly` (`y_roles = None`)** | `0.0902` | `36.9%` / `67.5%` | `0.7634` | `2.231` (`9.4`) | `0.505` / `0.115` | `0.4914` |
| **`S8_TrueYOutOnly_NoSideDictNoU` (`y_roles = U = None`)** | `0.0824` | `31.2%` / `60.6%` | `0.7411` | `2.177` (`8.9`) | `0.523` / `0.113` | `0.4574` |
| `S8_No4g5gReg` (`enable_train_4g5g_reg = False`) | `0.0791` | `31.9%` / `62.5%` | `0.7747` | `2.020` (`7.6`) | `0.693` / `0.318` | `0.4806` |
| `S8_NoConfGate` (`enable_confidence_gate = False`) | `0.0888` | `25.0%` / `69.4%` | `0.7808` | `2.346` (`10.7`) | `0.479` / `0.093` | `0.5760` |
| `S8_NoClassLift` (`enable_class_lift = False`) | `0.0762` | `23.1%` / `61.9%` | `0.7837` | `2.239` (`9.5`) | `0.518` / `0.113` | `0.5388` |
| `S8_NoAnaphoraBoost` (`enable_anaphoric_pauli = False`) | `0.0958` | `35.6%` / `74.4%` | `0.7849` | `2.172` (`8.8`) | `0.506` / `0.105` | `0.2750` |
| `d438_FlatTilt_Style` (Sealed Comparator) | `0.0945` | `33.1%` / `73.8%` | `0.7732` | `2.429` (`11.5`) | `0.547` / `0.215` | `0.2797` |
| `HotOnly_Matched90` (Sealed Step-Matched) | `0.0632` | `19.4%` / `46.9%` | `0.7131` | `2.160` (`8.7`) | `0.519` / `0.112` | `0.4421` |
| `HotOnly_NativeRoleBound` (`body_hot` + Module 31) | `0.0645` | `14.4%` / `44.4%` | `0.7367` | `2.183` (`9.0`) | `0.527` / `0.103` | `0.4412` |
| `Severed_Null` (Sealed Zero-Mind) | `0.0208` | `6.2%` / `21.9%` | `0.5554` | `1.949` (`7.0`) | `0.525` / `0.114` | `0.1717` |

### 3.2 Full-`n = 20` Paired Causal Attribution Receipts (`M1` & `M3`)

- **Pure Body + `FoldCoreArchive` Survives Side-Dict Removal (`M1`):** `S8_NoSideDict_BodyArcOnly` beats `Severed_Null` by **`+0.0694`** Lex TF-IDF (`20/0/0`, `p=1.9073e-06`), beats `HotOnly_Matched90` by **`+0.0271`** (`18/0/2`, `p=1.9073e-05`), improves MKN-5 fluency NLL vs `d438_FlatTilt` by **`+0.1987`** (`20/0/0`, `p=1.9073e-06`), and `S8_TrueYOutOnly_NoSideDictNoU` beats `HotOnly_Matched90` by **`+0.0192`** (`20/0/0`, `p=1.9073e-06`).
- **Counterfactual Memory Edit `S6` Survives Side-Dict Removal (`80` pairs):** With `y_roles = None`, `S6_NoSideDict_BodyArcOnly` yields Pure-Lex Flip = **`+0.3018`** vs Unedited `-0.0010` (diff `+0.3028`, `20/0/0`, `p=1.9073e-06`) and `Z_sem` Flip = **`+1.1809`** vs `-0.0032` (`p=1.9073e-06`).
- **Fairness Check (`HotOnly_NativeRoleBound`):** Giving `body_hot` native Module 31 role tensors yields `Lex = 0.0645` (diff vs `HotOnly_Matched90`: `+0.0014`, `p=0.647655`), confirming `S2`'s gain over `HotOnly_Matched90` is genuinely driven by `5.33x` working-memory saturation (`1,024` facts in `192` registers), NOT by withholding role tensors.
- **`S4` Confound (`pauli_train_4gram/5gram` Asymmetry, `M3`):** Removing `pauli_train_4gram/5gram` (`S8_No4g5gReg`) inflates train `4g` overlap to **`0.693`** and `5g` to **`0.318`** — WORSE memorization than `d438_FlatTilt` (`4g = 0.547`, excess `+0.1467`, `20/0/0`, `p=1.9073e-06`). Conversely, Wave 21 Thm 2a confidence gating (`S8_Full` vs `S8_NoConfGate`: Lex `+0.0059`, `p=0.048441`; NLL saved `+0.0711`, `p=9.5367e-06`) and Wave 21 Thm 2b class lifting (`S8_Full` vs `S8_NoClassLift`: Lex `+0.0186`, `p=9.5367e-06`; `4g` saved `+0.0278`) are genuinely beneficial.
- **`S5` Anaphora Trade-Off & Opener Concentration (`M3`):** Disabling `enable_anaphoric_pauli` drops Anaphora (`+0.2582`, `20/0/0`) while **IMPROVING MKN-5 fluency NLL** by `+0.1026` (`20/0/0`, `p=1.9073e-06`) and shifting Lex TF-IDF by `+0.0010` (`p=0.927279`). Across all `480` Sentences 2–4 of `S8_Full_WithSideDict`, **`26.9%`** (`129/480`: `"this was followed"` `47/480`, `"in addition to"` `82/480`) open with just two trigrams (vs `5.6%` in `d438_FlatTilt`).

### 3.3 Independent Broad-Verb & Prepositional-Frame Splice Audit (`640` Sentences) + `SPEECH_GALLERY.md` Spot-Audit (Retraction of `pivot_splice_rate == 0.0000`)

- **Self-Audit Retraction (`M3`):** `REPORT.md:L67–L72`'s `pivot_splice_rate == 0.0000` is hereby **RETRACTED** as self-audited: `ClauseChargeGauge` and `audit_generated_prose` share the exact same `714`-verb list (`uni_counts >= 12`), making lower-frequency finite verbs (e.g., `"rendezvoused"`, WT-2 train count `5`, `in_gauge = False`, `in_broad = True`) and prepositional-frame verb splices (`"In addition to <NP> <FIN_VERB>"`) completely invisible. Expanding strictly on WT-2 `train` to `uni_counts >= 2` (`1720` finite-verb candidates, `+1006` beyond the gauge):

| `RBS-2` Arm (`640` Sentences Total) | Self-Audited Gauge Splices | Independent Broad-Verb Pivot Splices (Invisible to Gauge) | Prepositional-Frame Verb Splices (`In addition to <NP> <V>`) | Total Independent Spliced Sentences (%) |
|---|---:|---:|---:|---:|
| `S8_Full_WithSideDict` | `0/640` (`0.00%`) | `4/640` (`4` invisible, `0.62%`) | `47/640` (`7.34%`) | **`51/640` (`7.97%`)** |
| `S8_NoSideDict_BodyArcOnly` | `0/640` (`0.00%`) | `3/640` (`3` invisible, `0.47%`) | `49/640` (`7.66%`) | **`52/640` (`8.12%`)** |
| `d438_FlatTilt_Style` | `0/640` (`0.00%`) | `15/640` (`15` invisible, `2.34%`) | `8/640` (`1.25%`) | **`23/640` (`3.59%`)** |

**Honest Verbatim Spot-Audit of `SPEECH_GALLERY.md` (`RBS-2` `S8 RoleBound_LiveMind`, all scored `Splices = 0.00` by self-audit):**

| Line | Location | Verbatim Gallery Sentence | Independent Grammatical Diagnosis |
|---:|---|---|---|
| `L11` | Seed 43911 Q0 (Art #40) | In addition to the capital, he was not until the mid atlantic university of pennsylvania. | Expletive boilerplate splice (`he was not until`) inside `In addition to` opener; self-audited `Splices = 0.00`. |
| `L19` | Seed 43911 Q1 (Art #6) | In addition to the german and ottoman empire, which is a song by british troops to withdraw. | Subjectless fragment (`In addition to <NP>, which ...`) + infinitival splice; self-audited `Splices = 0.00`. |
| `L27` | Seed 43911 Q2 (Art #32) | In addition to the rifles were also armed with a main battery. | Prepositional-frame finite-verb splice (`In addition to the rifles were`); self-audited `Splices = 0.00`. |
| `L119` | Seed 43912 Q0 (Art #10) | The portage to san diego comic con screening of donated to the west. | Preposition-participle collision (`of donated`); self-audited `Splices = 0.00`. |
| `L135` | Seed 43912 Q2 (Art #59) S2 | In addition to the fleet sailed off the east coast of africa on june, the rebels. | Prepositional-frame finite-verb splice (`In addition to the fleet sailed ...`) + dangling NP; self-audited `Splices = 0.00`. |
| `L135` | Seed 43912 Q2 (Art #59) S4 | The fleet rendezvoused with the ship was the second world war ii. | Direct two-finite-verb pivot splice (`rendezvoused` [train cnt `5`, excluded by `cnt >= 12`] + `was`); self-audited `Splices = 0.00`! |

---

## 4. `D4_R2` (`M2` — Full-`n = 20` `RBS-6` Stateless Per-Query `C_12` Counterfactual Sweep & Static-Bath Floor)

- **Sealed Alignment & Root-Cause Proof (`M2`):** Replaying `_eval_c12_regime` verbatim reproduces `results_d439.json` to **`max |diff| = 0.000e+00`** (`18/20` monotonic, failing seeds `[43911, 43920]`). Because `_eval_c12_regime` (`d439_probes.py:1971`) restores `bd` ONCE before the 16-query loop, halting earlier on query `0` at `c_min = 0.20` vs `0.80` leaves `bd.w` diverged by up to **`0.2889`** entering query `1`'s 24-step gap ODE, causing **`91/320` (`28.4%`) per-query inversions** (including `7/16` on `43911`, `7/16` on `43920`, and `4/16` on passing seed `43912`).

| `M = 10,240` Close-Rival (`18°` Toward Rival) Counterfactual (`n = 20`, `320` Queries) | `t_stop(0.20)` | `t_stop(0.55)` | `t_stop(0.80)` | Monotonic Seeds | Per-Query Violations | Close-Rival `1-lit` Recall (`0.20 -> 0.55 -> 0.80`; Min) |
|---|---:|---:|---:|---:|---:|---:|
| Sealed Stateful Harness (`_eval_c12_regime`, `M2` carry bug) | `81.70` | `84.37` | `91.99` | `18/20` | `91/320` | `94.1% -> 94.4% -> 95.6%` (`min 75.0%`) |
| **True Stateless Per-Query Counterfactual (`bd` reset per query)** | **`81.75`** | **`84.40`** | **`92.13`** | **`20/20`** | **`0/320`** | **`97.2% -> 97.2% -> 97.2%`** (`min 87.5%`) |

- **Stateless Paired Shifts (`n = 20`, Exact `2^20` DP Wilcoxon):** `d(0.55 - 0.20) = +2.650 ± 0.909` (`95% CI [+2.224, +3.076]`, `20/0/0`, `p=1.9073e-06`); `d(0.80 - 0.55) = +7.734 ± 1.274` (`95% CI [+7.138, +8.331]`, `20/0/0`, `p=1.9073e-06`); `d(0.80 - 0.20) = +10.384 ± 1.973` (`20/0/0`, `p=1.9073e-06`).
- **Wave 21 Thm 4 Static-Bath Floor & Binding Queries:** `C_12` is strictly binding on `131/320` (`40.9%`) of queries between `0.20 -> 0.55` (on the remaining queries `a_(1) >= r_lit` is binding first) and on `278/320` (`86.9%`) between `0.55 -> 0.80` (`278/320` = `86.9%` for `0.20 -> 0.80`). At `c_min = 0.80` halt, `mean(a_(2)/a_(1)) = 0.1458` -> `1 - B_quiet >= 0.8542` (`min = 0.8261`), and asymptotic quiet-bath contrast across the 4 sealed `M = 10,240` regimes is `0.9408..0.9693` (`~0.96`), confirming all three thresholds `{0.20, 0.55, 0.80}` lie strictly below Wave 21 Thm 4's static-bath ceiling `1 - B_quiet`.

---

## 5. `D5_R2` (`M4, m1, m2, m3` — `RBS-4` Bandwidth Trade-Off, `RBS-3` `Z_2` Proof, Real Future-Mutation Causality, & Complete 26-Gate Audit)

### 5.1 `D5_R2.1` (`M4` — Full-`n = 20`, `120`-Episode `RBS-4` Closed-Loop Bandwidth Trade-Off vs `d438`)

- **Sealed Alignment Receipt:** `S8 RoleBound` `RBS-4` replay matches `results_d439.json` to **`max |diff| = 0.000e+00`**.

| Closed-Loop 3-Hop Voice on IDENTICAL `RBS-4` Archives (`120` Episodes) | `cos(s1, h1)` | Hop-2 Page-0 Hit Rate (Min Seed) | `cos(s2, h2)` | Hop-3 Page-1 Hit Rate (Min Seed) | Hops 2–3 Pure-Lex TF-IDF | Hops 1–3 MKN-5 NLL | S2 Boilerplate Opener Rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`S8 RoleBound` (Sealed)** | `0.7311` | `83.3%` (`100/120`, min `33.3%`) | `0.5758` | `54.2%` (`65/120`, min `16.7%`) | `0.0507` | `2.154` | `42.5%` (`51/120`) |
| **`d438 FlatTilt` (Identical Archives)** | `0.8295` | `90.8%` (`109/120`, min `66.7%`) | `0.7980` | `86.7%` (`104/120`, min `50.0%`) | `0.0882` | `2.295` | `0.0%` (`0/120`) |

- **Fluency vs. Bandwidth Trade-Off (`n = 20` paired):** `S8` improves MKN-5 fluency NLL over `d438` by `+0.1419` nats (`20/0/0`, `p=1.9073e-06`), at the cost of lower unprompted Sentence-2 semantic coupling (`d438 - S8`: `cos(s2, h2) = +0.2221`, `p=3.8147e-06`, Hop-3 hit rate `+32.5 pp`, `p=7.6294e-06`). Crucially, `S8` `RBS-4` still decisively beats fair `OpenLoop_Pauli` (`+0.047029`, `20/0/0`) and `Scrambled_Ear_Null` (`+0.036175`, `18/0/2`) with `120/120` zero-pickle `R3` reboots.

### 5.2 `D5_R2.2` (`m2` — Exact Exhaustive $S_3$ Anti-Automorphism Proof for `Abelian_Z2_Exact == 0.0000`)

- **Algebraic Proof:** In $S_3 = \langle r_0, r_1 \mid r_0^2 = r_1^3 = (r_0 r_1)^2 = e \rangle$ acting on 6 states via `perm0 = (1, 0, 5, 4, 3, 2)` and fixed-point-free 3-cycles `perm1 = (2, 4, 3, 0, 5, 1)`, reversing a word applies the unique anti-automorphism $\phi(r_0)=r_0, \phi(r_1)=r_1$, which fixes $\{e, r_0, r_1, r_1^2\}$ and swaps $r_0 r_1 \leftrightarrow r_0 r_1^2$. Hence `s_fwd != s_rev` holds **if and only if** $g_{\text{fwd}} \in \{r_0 r_1, r_0 r_1^2\}$. The $\mathbb{Z}_2$ abelianization $\pi: S_3 \to S_3 / \langle r_1 \rangle$ maps both elements to $r_0$, whereas $r_0(r_1^{\pm 1}(s)) \neq r_0(s)$ for every state $s$, algebraically forcing `Abelian_Z2_Exact == 0.0000` for every word length $L \ge 2$.
- **Exhaustive Computational Receipts:** At `L = 8` (`256` words × `6` states = `1536` pairs): `516` order-sensitive pairs (`sf != sr`), `Abelian_Z2_Exact` hits **`0/516`** (`0.0000`). At exact `RBS-3` length `L = 13` (`8192` words × `6` states = `49152` pairs): `16380` order-sensitive pairs, `Abelian_Z2_Exact` hits **`0/16380`** (`0.0000`). Primary `RBS-3` and Secondary `S7` properly test against non-degenerate commuting comparators `Abelian_SchurR1_SO2` (`2.5%`) and `Abelian_BFrame_SO2` (`7.5%`), so `RBS-3` stands cleanly confirmed.

### 5.3 `D5_R2.3` (`m1` — Real Future-Mutated Body-State Causality) & `D5_R2.4` (`m3` — Multi-Arm Norm, Docstring & PTB 5th-Look Disclosures)

- **Body Unit Invariant #9 Real Future-Mutation Verification (`m1`):** Running full length-12 streams sharing prefix `(3, 0, 1, 4)` (`4` tokens) with completely mutated `8`-token future suffixes yields exact **`prefix_body_max_abs_diff = 0.000e+00`** (`SHA-256 match = True`) at `t = 3`, while genuinely diverging downstream (`final_body_diff = 6.0000` at `t = 11`).
- **Full-`n = 20` `RBS-5B` Real Future-Mutated Body-State Verification (`m1`, Gate 23):** Running full `s_base` vs full `s_mut` (`+50` mutated future tokens) across all `40` checks (`20` WT-2 + `20` PTB) with in-loop `body.to_bytes()` snapshot at `t = cut - 1` yields **`max_nll_prefix_diff = 0.000e+00`**, **`max_body_prefix_diff = 0.000e+00`** (`40/40` SHA-256 identical), while confirming genuine post-mutation body divergence (`min_final_body_diff = 0.3970`, `mean = 1.7644`).
- **Expanded Multi-Arm / Multi-Token Full-Vocab Normalization (`m3`, Gate 22):** Verified full-vocab sum `== 1.0` and partition-function `Z_h` match across ALL PoE & mixture arms (`Pure_MKN5`, `Direct_DocEMA`, `Direct_DocEMA_Fast`, `Direct_DocEMA_Slow`, `Severed_Matched`, `Pure_yMind`, `LiveMind_FoldCore`, `Direct_DocEMA_GeomCacheMix`, `Severed_Matched_GeomCacheMix`, `LiveMind_GeomCacheMix`) at `198` token positions (`20` WT-2 + `20` PTB seeds): **`max_err_overall = 1.688e-14`** (`RBS-5A: 1.957e-15`, `RBS-5B: 1.688e-14`).
- **Stale Docstring & PTB 5th-Look Disclosures (`m3`):** (1) `d439_probes.py:L28` docstring reads `c_min in {0.20, 0.60, 0.85}`, whereas locked `D439Config.rbs6_c_min_sweep` (`L223`) uses `[0.2, 0.55, 0.8]`. (2) `ptb.test.txt` is on its **5th sequential confirmatory look** (`d435..d439`); all PTB p-values carry sequential-look inflation (and `RBS-5` is refuted on BOTH WT-2 and PTB regardless).

### 5.4 Complete 26-Gate Programmatic Integrity Audit (Reconciling `results_d439.json` & `neon_xhigh_r1_review.md`)

- **Programmatic Breakdown (`26` Non-Tautological Pre-Registered Gates — `0` Hard-Masked Decoder Tautologies):** `21/26` strictly un-caveated PASS (`Gates 1–8, 10–14, 16–21, 24, 26`) + `3/26` PASS with minor `m1`/`m3` scope notes independently closed in `D5_R2` (`Gates 9, 22, 23`) = **`24/25` non-`M1` sealed PASS**; `+ 1/26` PASS with `M1` body+archive-only scope caveat (`Gate 15`, vault omits external `page_roles_by_id`) = **`25/26` raw sealed PASS**; `+ 1/26` FAILED in sealed stateful harness (`Gate 25`, `18/20` on `43911, 43920`) and proved **`20/20` PASS (`0/320` violations)** under true stateless counterfactual in `D4_R2` -> **`25/25` non-`M1` (`26/26` overall with Gate 15 scoped)**! (Note: `neon_xhigh_r1_review.md:L168` informally wrote `22/26` while enumerating those exact `21` un-caveated + `3` minor-caveated = `24` non-`M1` passing gates; the programmatic tally above is authoritative. Separately, the non-gate metric `pivot_splice_rate == 0.0000` is retracted as self-audited in §3.3.)

---

## 6. Authoritative Post-Addendum Rung & Contrast Disposition (Supersedes `REPORT.md`)

| Rung / Contrast | Sealed `REPORT.md` Status | **Audited R2 Superseding Status** | Scope Qualification & Full-`n = 20` Forensic Basis |
|---|---|---|---|
| **`RBS-1`, `S1`** (`Role-Swap Spoken Prose`) | `PASS` (`+0.133602` / `+0.023138`) | **`REFUTED / UNCONFIRMED (SPOKEN)`** | **FORMALLY RETRACTED (`B2`):** `75.4%` `"it was not until..."` boilerplate, `77.1%` empty Subject slots, `0.0000` median `Lex_sep` (`70.4%` exact zero), `4.2%` Paired Lex Swap Acc, and `87.8%` `Z_sep` / `86.4%` `Lex_sep` collapse when `gamma_role_phase_align = 0`. **Retained narrow scope:** Algebraic body-level Module 31 tensor binding/recall (`unbind_err = 0.0`, `min_cos = 1.0`). |
| **`RBS-2`, `S2–S6`** (`Fluent Mind Prose`) | `PASS` (`+0.073983`) | **`SURVIVES (SCOPED)`** | Survives cleanly WITHOUT external `page_roles_by_id` side-dict (`S8_NoSideDict_BodyArcOnly`: `Lex = 0.0902`, beats `Severed_Null` `20/0/0` & `HotOnly_Matched90` `18/0/2`; `S3` fluency NLL improvement confirmed; `S6_NoSideDict` flip `+0.3018`, `20/0/0`; `20/20` clean GoC tap; `0` `source_6grams`). **Caveats:** `V_role == 0` in `RBS-2` (`M1`, Gate 15 scoped body+archive-only); `S4` driven by asymmetric `pauli_train_4gram/5gram` (`M3`); `S5` trades fluency NLL; self-audited `pivot_splice_rate == 0.0000` retracted (`7.97%` independent splices). |
| **`RBS-3`, `S7`** (`Non-Abelian Learned SO(64)`) | `PASS` (`+0.975000`) | **`SURVIVES (CONFIRMED)`** | Genuinely learned from `256` noisy transitions via polar `SO(64)` Procrustes (`0` oracle operators); `100.0%` Pure-Lex TF-IDF (`20/20`) for BOTH `Full` and `y_out`-only vs fair non-degenerate `Abelian_SchurR1_SO2` (`2.5%`) and `Abelian_BFrame_SO2` (`7.5%`). `Abelian_Z2_Exact == 0.0%` algebraically proved (`m2`, non-blocking). |
| **`RBS-4`, `S8`** (`Closed-Loop 3-Hop + R3`) | `PASS` (`+0.047029`) | **`SURVIVES (SCOPED)`** | Decisively beats fair Pauli-enabled `OpenLoop_Pauli` (`20/0/0`) and `Scrambled_Ear_Null` (`18/0/2`) with `120/120` zero-pickle (`0` calls) bit-exact mid-paragraph `R3` reboots and `0` `source_6grams`. **Scoped (`M4`):** Trades Hop-2/Hop-3 semantic bandwidth (`83.3% / 54.2%`) vs `d438` (`90.8% / 86.7%`) for improved MKN-5 fluency (`+0.142` nats). |
| **`RBS-5`, `S9–S12`** (`Causal WT-2 / PTB PPL`) | `PASS` (`+0.050923`) | **`REFUTED (L=10 & CONTINUOUS)`** | **FORMALLY RETRACTED (`B1`):** `RBS-5B` `L = 10` `LM - Severed_Matched` (`EMA_0.78`) is exact null on WT-2 (`+0.0004`, `p=0.595819`) and loses on PTB (`-0.0029`, `p=0.001690`); fair `S10` (`LM_GCM - Sev_GCM`) is null on WT-2 / loses on PTB; in `RBS-5A`, zero-oscillator `Direct_DocEMA` & `Direct_DocEMA_GCM` beat `LiveMind` **`20/0/0`** on WT-2 & PTB (incl. `S12` novel tokens). **Retained narrow facts:** Exact causality (`0.000e+00`, `m1` closed) & norm (`<= 1.69e-14`, `m3` closed); WT-2 `L = 1` archive lift `+0.0086` (`20/0/0`); `Pure_yMind > MKN5/EMA_Slow` `+0.0418` (`20/0/0`) at `L = 10`. |
| **`RBS-6`, `S13–S14` + `I_outer` Reset** (`10K C_12` + `D11`) | `PASS` (`+105.72` ticks; Gate 25 `18/20`) | **`SURVIVES (CONFIRMED — STATELESS)`** | `100.00%` 1-lit recall across all 4 `M = 10,240` regimes (`1,280/1,280`), `+105.72` ticks saved (`2.42x`), `D11` `20/20` monotonic, `I_outer` reset `0.0` drift. Gate 25's `18/20` failure is proved purely a stateful cross-query harness bug (`M2`): stateless per-query counterfactual passes **`20/20` (`0/320` violations)**, `p=1.9073e-06` for both shifts, cleanly below Wave 21 Thm 4 ceiling `1 - B_quiet`. |

## 7. Next-Stage Engineering Remediation Queue (Path B Recipe From `Neon R1` & `D1_R2`–`D5_R2`)

1. **Cure `B2` (`RBS-1` Spoken Realization):** Elevate Phase-0 Subject `alpha_mix` on open sentence-initial slots when `phi_S` is active, block expletive `"it"` / empty-subject transitions before a Phase-0 content noun when role-bound `y_S` is provided, remove evaluation-mirroring `-0.25 * dot(z_S, y_O)` / `-0.25 * dot(z_O, y_S)` contrastive terms from `_global_bonus`, and require **BOTH** Subject-slot and Object-slot Pure-Lex swap separation.
2. **Cure `B1` (`RBS-5B` Episodic Return PPL):** Preregister `Severed_Matched` (`EMA_0.78`) and `Severed_Matched_GeomCacheMix` as mandatory direct baselines on the immediate pre-archiving return window (`[0:16)` / `[0:32)`), add **confidence-gated (`C_12` / familiarity) abstention** to `FoldCoreArchive` recall so homogeneous distractors cannot poison `y_mind`, and use content-filtered multi-token query windows (`16–24` tokens) + page-aligned archiving.
3. **Cure `M1`, `M3`, & `M4` (`RBS-2` & `RBS-4`):** Store and restore `(z_S, z_R, z_O)` natively through `FoldCoreArchive` / `LivingMindS8Body` (zero external `page_roles_by_id`), apply `pauli_train_4gram/5gram` symmetrically when evaluating `S4`, temper `subj_anchor_boost` and diversify openers (`"this was followed"` / `"in addition to"`), elevate Sentence-2 unprompted `alpha_mix` to recover `d438` closed-loop Hop-3 bandwidth, and audit grammatical splices with an independent broad-verb + prepositional-frame checker.
4. **Cure `M2`, `m1`, & `m3` (`RBS-6` & Hygiene):** Reset `bd` from `body_bytes` per query inside `_eval_c12_regime`, run genuine future-mutated suffix checks in Body Unit #9 and Gate 23, expand Gate 22 to all PoE/mixture arms across multiple positions, and fix the stale docstring at `d439_probes.py:L28`.
