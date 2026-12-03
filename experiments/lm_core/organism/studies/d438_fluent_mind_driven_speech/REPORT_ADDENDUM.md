# Superseding Read-Only Forensic Addendum (`d438_fluent_mind_driven_speech`)

**Superseding Headline Verdict:** **`STAGE S7 PARTIAL / SCOPE-QUALIFIED (5/6 SURVIVING CAUSAL SPEECH/SCALING RUNGS [FMS-1..4, FMS-6 SCOPED]; FMS-5/D9/D10 REFUTED FOR OSCILLATOR PPL GAIN; 25/26 NON-TAUTOLOGICAL GATES [23/24 EXCL. CONST COMM]; 42/42 PREREG_LOCK)`**

> **EXPLORATORY / POST-HOC READ-ONLY DIAGNOSTICS — SUPERSEDING PROSE NOTICE:** This addendum is rendered **100% programmatically** from [neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json), [results_d438.json](results_d438.json), and [audit_extract.json](audit_extract.json) following the independent cold-start adversarial Round 1 live-probing audit ([neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md): **`2` Blocking (`B1`–`B2`) / `5` Major (`M1`–`M5`) / `3` Minor (`m1`–`m3`)**, verdict **`MAJOR_ISSUES`**). All **`42/42`** cryptographically locked pre-fresh inputs (`PREREG_LOCK.json`, SHA-256 `c018ab3677b21c0071c602eece6f58160c0ca0ecf1466ac8177b5db22469ccc0`) and all sealed confirmatory outputs at commit `259a27647` remain **100% bit-for-bit unmodified** (`0` locked or sealed files touched). Every diagnostic bundle below (`D1_R2`–`D5_R2`) runs at **FULL confirmatory scope** (`n = 20` fresh disjoint seeds `43811–43830`, all `20` WT-2 chunks, all `20` PTB chunks) using exact `2^20` DP Wilcoxon tests and `95%` Student-t CIs, is strictly **EXPLORATORY / POST-HOC READ-ONLY**, and **explicitly supersedes** all unqualified PPL claims, tautological gate tallies, and prose statements in `REPORT.md`. Five of six rungs (`FMS-1`, `FMS-2`, `FMS-3`, `FMS-4`, `FMS-6`) survive under fair non-`Z_sem` lexical, step-matched, commuting, Pauli-matched, and tight-`10K` controls with honest scope qualifications, while **`FMS-5` / `D9` / `D10` is formally downgraded to `CAUSAL-PoE-ONLY` and refuted for oscillator / `FoldCoreArchive` held-out perplexity gain over a direct topic EMA or unigram cache**.

## 0. Executive Forensic Summary & Sealed-Alignment Integrity Receipts

| Audit Dimension | Full-`n = 20` / Full-`20`-Chunk Receipt |
|---|---|
| **Superseding Stage `S7` Verdict** | **`STAGE S7 PARTIAL / SCOPE-QUALIFIED (5/6 SURVIVING CAUSAL SPEECH/SCALING RUNGS [FMS-1..4, FMS-6 SCOPED]; FMS-5/D9/D10 REFUTED FOR OSCILLATOR PPL GAIN; 25/26 NON-TAUTOLOGICAL GATES [23/24 EXCL. CONST COMM]; 42/42 PREREG_LOCK)`** |
| **Round 1 Adversarial Verdict** | **`MAJOR_ISSUES`** (`2` Blocking `B1–B2` / `5` Major `M1–M5` / `3` Minor `m1–m3`; SHA-256 `e8ea9f5b297a765b...`) |
| **Addendum Epistemic Status** | **EXPLORATORY / POST-HOC READ-ONLY DIAGNOSTICS** (strictly 4 additive files; `0` locked/sealed edits) |
| **Sealed Confirmatory Family (`n = 20`, `43811–43830`)** | Raw: **`6/6`** Primary Holm, **`12/12`** Secondary BH-FDR (`0` reversals); Post-Audit: **`5/6`** Primary Rungs Survive (Scoped), **`FMS-5`/`D9`/`D10` Refuted for Oscillator PPL Gain** |
| **Revised Non-Tautological Gate Tally (`B2`, `m3`)** | Raw `27/29` -> **`25/26`** non-tautological (3 hard-masked decoder gates retracted) -> **`23/24`** strictly data-dependent (also noting 2 constant `FMS-3` commutator gates; sole failure diagnosed as `L521` harness bug in `D5_R2`) |
| **Pre-Fresh Cryptographic Lock (`PREREG_LOCK.json`)** | `verified = True` (**`42/42 ALL MATCH`**) |
| **Pure-Physics AST Purity (`run_neon_r2_diagnostics.py` & `d438_body.py`)** | Script: `0` bare asserts, `0` forbidden imports (`0` scipy/ML/pickle), `workers = 4 <= 4`, single-threaded BLAS/OpenMP; `d438_body.py`: **`0` `argmax`/sort/ranking** |
| **Sealed Recomputation & Alignment (`max \|diff\|`)** | Holm-6: `0.000e+00` \| BH-12: `0.000e+00` \| `D1_R2`: `0.000e+00` \| `D2_R2`: `0.000e+00` \| `D3_R2`: `0.000e+00` \| `D4_R2`: `0.000e+00` \| `D5_R2`: `0.000e+00` |
| **Addendum-to-JSON On-Disk Parity Verification** | `n_tokens_verified = 854`, `n_table_rows_parsed = 137`, **`max \|diff\| = 0.000e+00`** |

### Complete Round 1 Findings & Full-`n = 20` Forensic Disposition (`B1–B2`, `M1–M5`, `m1–m3`)

| Finding | Severity | Rung / Location | Section | Full-`n = 20` / `20`-Chunk Forensic Receipt & Ruling |
|---|---|---|---|---|
| **`B1`** | **Blocker** | `FMS-5`, `D9`, `D10` (`d438_probes.py:1311–1339`) | **D4_R2, §6** | **REFUTED / DOWNGRADED TO `CAUSAL-PoE-ONLY`:** Direct `0.985` `doc_vec` EMA (`Direct_DocEMA`, zero oscillators/archive) beats `LiveMind_d438` **`20/0/0`** on WT-2 (`+0.00878` nats, `p=1.9073e-06`) AND **`20/0/0`** on PTB (`+0.01080` nats, `p=1.9073e-06`). Matching `Severed_Body_PoE` `beta=2.10` erases `82.7%` of `D9` on WT-2 and beats `LiveMind_d438` `20/0/0` on PTB. Textbook `O(1)` unigram cache beats `LiveMind_d438` `20/0/0` by `-91.3` PPL (WT-2) / `-21.0` PPL (PTB). Exact causality (`0.000e+00`) and norm (`<= 2.10e-14`) confirmed. |
| **`B2`** | **Blocker** | `FMS-1`, `FMS-4`, Gates (`d438_probes.py:343,479,1140`; `d438_voice.py:1238–1259`) | **D1_R2, D3_R2, §0** | **3 TAUTOLOGICAL GATES RETRACTED & CLEAN ZERO-PEEKING VERIFIED:** Passing oracle held-out `source_6grams` altered `7/160` (`4.4%`) `FMS-1` outputs and `0/120` `FMS-4` episodes; with `source_6grams=None`, non-`Z_sem` grounding stays uninflated (`37.5%` 64-way Top-1, `0.0914` TF-IDF, `v6_src = 0.0012`). Three hard-masked decoder gates retracted -> **`25/26`** non-tautological gates (`23/24` excl. constant commutator gates). |
| **`M1`** | **Major** | `FMS-1`, `FMS-2` (`d438_voice.py:1300–1317`; `REPORT.md:56–65`) | **D1_R2, §6** | **SURVIVES OUTSIDE `Z_sem` (SCOPED AS PHRASE-STITCHED ENGLISH):** Pure non-`Z_sem` lexical grounding reaches **`36.9%`** Top-1 / **`72.5%`** Top-5 (vs `5.6%` `Severed`, `2.5%` `Pure_MKN5`, `0.0%` `WrongSwap`), `4.11x` TF-IDF (`20/0/0`, `p=1.9073e-06`), and `D3` lexical preference flips **`92.5% A -> 86.2% B`**. Honestly qualified: relies on `55.3%` 4g / `22.2%` 5g train stitching and pays `+0.673` nats fluency PPL (`5.6 -> 11.1`). |
| **`M2`** | **Major** | `D2` `HotOnly`, `U_mind` (`d438_probes.py:379,396,472,542`) | **D1_R2, §6** | **STEP CONFOUND QUANTIFIED & `y_out` vs `U_mind` DECOMPOSED:** Matching `HotOnly` from `45/12` to `90/24` steps lifts `Z_sem` by `+0.08579` (`74.7%` of locked `D2` `Z_sem` gap), reducing `Full - HotOnly_Matched90` to `+0.02899` (`p=0.001209`) while TF-IDF stays `+0.03052` (`p=9.5367e-06`). `y_out`-only beats `Severed` `20/0/0` (`Z_sem`), and `U_mind` adds `+0.01122` TF-IDF (`p=0.000395`) and `+8.8 pp` Top-5 (`+0.6 pp` Top-1, `p=1.000000`). |
| **`M3`** | **Major** | `FMS-3` (`d438_probes.py:750–762,820–830,915–916`) | **D2_R2, §6** | **SURVIVES FAIR COMMUTING COMPARATORS & `y_out`-ONLY (ORACLE-OP SCOPED):** Locked axis-aligned `Abelian_SO2` collapsed near `I` (`\|\|R0-I\|\|_F=0.251`, returning `s_init` on `151/160` = `94.4%`). Under fair commuting comparators (`Abelian_BFrame_SO2 = 0.0625`, `Abelian_SchurR1_SO2 = 0.0750`, `Abelian_Z2_Exact = 0.0000`), `Full_NonAbelian` (`1.0000` `Z_sem` / `1.0000` LexSeed / `1.0000` LexTFIDF) and pure `y_out`-only (`0.9938` / `0.9938` LexTFIDF) win `20/0/0` (`p=1.9073e-06`). Oracle `R0_na, R1_na` scope explicitly noted. |
| **`M4`** | **Major** | Failed Gates 1 & 2 (`d438_probes.py:465–526,627`; `d438_voice.py:1417–1460`) | **D5_R2** | **BOTH FAILED GATES 100% ROOT-CAUSED TO HARNESS/CUE BUGS:** Clean `FoldCoreArchive v0.2.2` vault round-trip is **`20/20`** (`0.000e+00` diff) and clean matched-clone passive GoC tap is **`20/20`** (`0.000e+00` diff); the `9/20` failure is 100% `L521` `wrong_memory_swap` contamination. All **`7/640`** pivot splices occur `7/7` inside verbatim opening cues of Articles `#34` and `#44` (`0/640` = **`100.0%`** clean generated-token compliance!). |
| **`M5`** | **Major** | `FMS-6` (`d438_body.py:17,132,904–916`) | **D5_R2, §6** | **INERT PARAM DISCLOSED & `10K` LAW CONFIRMED AT FULL `n = 20`:** `adaptive_dom_frac = 0.98` vs `0.01` yields `max_state_diff = 0.000e+00` (`dom_frac ≡ 1.0` when `n_lit == 1`); true halting law is single-lit suprathreshold persistence (`n_lit == 1 & p_lit >= 0.65` for `k_hold = 4` ticks). At full `n = 20`, `M = 10,240` holds **`100.00%`** `1-lit` recall (`+85.57` ticks) on `EXP-NEXT-20 H3b` (`0.75, 16°`), **`100.00%`** on `0.80, 16°`, and **`100.00%`** on `0.75, 20°`! |
| **`m1`** | Minor | `FMS-4` `OpenLoop` (`d438_probes.py:1190–1191`) | **D3_R2** | **VERIFIED INTACT WITH FAIR PAULI:** Enabling cross-sentence Pauli history (`open_loop_pauli`) leaves `ClosedLoop_SelfFed_3Hop` ahead by `+0.10580` pure-lexical TF-IDF (`20/0/0`, `p=1.9073e-06`, `79.5x`), with `114/120` (`95.0%`) Hop-2 & `108/120` (`90.0%`) Hop-3 page hits and `120/120` zero-pickle (`0` calls) `R3` reboots. |
| **`m2`** | Minor | `D4` & `D6` (`d438_probes.py:569–579,965`) | **D1_R2, D2_R2, §6** | **ANNOTATED AS MECHANISTIC SANITY CHECKS:** `D4` toggles the hard decoder DFA mask directly; `D6` (`Order_Shuffled_Null`) reverses chains pre-filtered by `s_fwd != s_rev` (`0/160` `s_fwd == s_init` on $S_3$). Both are explicitly qualified as mechanistic sanity verifications rather than independent generalization tests. |
| **`m3`** | Minor | `clr_runtime/__init__.py` & `FMS-3` Commutator Gates | **D5_R2, §0** | **LOGGED IN PROVENANCE:** `clr_runtime/__init__.py` verified empty (`0` bytes); `fms3_nonabelian_commutator_gt` (`3.464102`, `SD = 0.0e+00`) and `fms3_abelian_commutator_lt` (`max = 8.31e-17`) noted as deterministic algebraic identities (lock empty marker in Stage S8). |

---

## D1_R2. `[BLOCKER B2, MAJOR M1 & M2, MINOR m2]` Full-`n = 20` `FMS-1` / `FMS-2` Non-`Z_sem` Lexical Grounding, 3/4/5/6-Gram Stitching, Fluency PPL, `source_6grams=None`, `y_out` vs `U_mind`, & Step-Matched `HotOnly_Matched90`

- **Exploratory Scope & Sealed Alignment (`n = 20` fresh seeds `43811–43830`, `160` queries/arm, `640` sentences/arm):** Exact bit-level alignment across all 7 locked arms and `D3` against `results_d438.json`: **`max |diff| = 0.000e+00`**.
- **Oracle `source_6grams` Audit (`B2`):** Removing oracle held-out `source_6grams` (`source_6grams=None`) altered **`7/160` (`4.38%`)** `FMS-1` queries, lifting `6g Src` from `0.0000` to `0.0012` while keeping non-`Z_sem` lexical grounding uninflated (`37.50%` 64-way Top-1, `0.0914` TF-IDF vs locked `36.88%` / `0.0912`).
- **Formal Retraction of 3 Tautological Hard-Masked Decoder Gates (`B2`):** `fms1_verbatim_6gram_train_exact_zero`, `fms1_verbatim_6gram_source_exact_zero`, and `fms1_clean_clause_rate_exact_one` directly test hard exclusion masks inside `d438_voice.py:1238–1259` and are **formally retracted** from the non-tautological tally (`27/29 -> 25/26`, or `23/24` also excluding `m3`'s 2 constant commutator gates). Similarly, `D4` (`NoClauseCharge`, `m2`) toggles the hard DFA mask and is annotated as a mechanistic sanity check.
- **Honest Phrase-Stitching & Fluency Qualification (`M1`):** Mind steering is genuinely real strictly outside `Z_sem` (`36.9%` 64-way Top-1 / `72.5%` Top-5 vs chance `1.56%` / `7.81%`, `4.11x` TF-IDF over `Severed`, `20/0/0`), **but** operates as **mind-steered sub-6-gram phrase-stitched English**: `Full_LiveMind` carries `84.6%` 3-gram, `55.3%` 4-gram, and `22.2%` 5-gram verbatim train overlap right below the hard 6-gram wall, and pays **`+0.6735` nats** of local MKN-5 fluency NLL (`PPL 5.6 -> 11.1`, `20/0/0`).
- **`D2` Step-Budget Confound & `U_mind` Decomposition (`M2`):** Halving `HotOnly`'s ODE budget (`45/12` vs `90/24`) accounted for **`74.7%`** (`+0.08579` / `+0.11478`) of `D2`'s reported `Z_sem` margin. Even after matching `90/24` steps, `Full_LiveMind` remains ahead on `Z_sem` (`+0.02899`, `p = 0.001209`) and pure-lexical TF-IDF (`+0.03052`, `p = 9.5367e-06`), with `U_mind` providing `+0.01122` pure-lexical TF-IDF (`p = 0.000395`) and `+8.8 pp` Top-5 (`63.7% -> 72.5%`; Top-1 `+0.6 pp`, `36.2% -> 36.9%`) while pure `y_out`-only still beats `HotOnly_Matched90` on both `Z_sem` (`+0.03134`, `p = 0.003153`) and TF-IDF (`+0.01930`, `p = 0.000134`).

### D1_R2.1 Full-`n = 20` 11-Arm Non-`Z_sem` Lexical Grounding, 3/4/5/6-Gram Overlap, & MKN-5 Fluency Table

| Arm (`n = 20` Fresh Seeds, `160` Queries) | `Z_sem` Cos | Lex TF-IDF | Lex F1 | Jaccard | 64-Way Top-1 | 64-Way Top-5 | 3g/4g/5g/6g Train | 3g/4g/5g/6g Src | MKN-5 NLL (PPL) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`full_livemind`** (`y_out + U_mind`) | `0.7638` | `0.0912` | `0.0657` | `0.0344` | `36.9%` | `72.5%` | `0.846/0.553/0.222/0.000` | `0.081/0.024/0.004/0.000` | `2.405` (`11.1`) |
| **`livemind_nosrc6g`** (`source_6grams=None`) | `0.7637` | `0.0914` | `0.0660` | `0.0346` | `37.5%` | `72.5%` | `0.845/0.552/0.222/0.000` | `0.079/0.024/0.005/0.001` | `2.407` (`11.1`) |
| `livemind_yout_only` (NO `U_mind`) | `0.7661` | `0.0799` | `0.0603` | `0.0315` | `36.2%` | `63.7%` | `0.875/0.585/0.247/0.000` | `0.074/0.021/0.001/0.000` | `2.280` (`9.8`) |
| `livemind_umind_only` (NO `y_out`) | `0.6289` | `0.0385` | `0.0533` | `0.0276` | `10.6%` | `29.4%` | `0.930/0.758/0.403/0.000` | `0.091/0.031/0.005/0.000` | `1.744` (`5.7`) |
| **`hot_only_matched_90`** (`90/24` steps) | `0.7348` | `0.0606` | `0.0560` | `0.0293` | `28.7%` | `52.5%` | `0.890/0.621/0.257/0.000` | `0.077/0.021/0.002/0.000` | `2.234` (`9.3`) |
| `hot_only_locked_45` (`45/12` locked `D2`) | `0.6490` | `0.0592` | `0.0449` | `0.0234` | `21.9%` | `47.5%` | `0.883/0.601/0.247/0.000` | `0.062/0.016/0.001/0.000` | `2.291` (`9.9`) |
| `severed_null` (`y_out=0, U_mind=0`) | `0.5225` | `0.0222` | `0.0502` | `0.0259` | `5.6%` | `12.5%` | `0.944/0.783/0.424/0.000` | `0.091/0.032/0.003/0.000` | `1.731` (`5.6`) |
| `wrong_memory_swap` (`D1`) | `0.1558` | `0.0039` | `0.0103` | `0.0053` | `0.0%` | `1.2%` | `0.818/0.518/0.204/0.000` | `0.044/0.015/0.002/0.000` | `2.564` (`13.0`) |
| `pure_mkn5_nomind` (`FMS-2`) | `0.4052` | `0.0235` | `0.0180` | `0.0092` | `2.5%` | `13.8%` | `0.954/0.927/0.888/0.737` | `0.117/0.049/0.011/0.002` | `1.194` (`3.3`) |
| `no_clause_charge` (`D4`) | `0.7496` | `0.0848` | `0.0550` | `0.0287` | `33.8%` | `70.6%` | `0.836/0.534/0.215/0.000` | `0.077/0.022/0.002/0.000` | `2.476` (`11.9`) |
| `no_pauli` (`D5`) | `0.7029` | `0.0700` | `0.0346` | `0.0179` | `25.6%` | `61.3%` | `0.879/0.673/0.453/0.267` | `0.082/0.024/0.007/0.002` | `2.051` (`7.8`) |

### D1_R2.2 Key Full-`n = 20` Paired Contrasts & `D3` Counterfactual Pure-Lexical Flip (Exact `2^20` DP Wilcoxon)

| Paired Contrast (`n = 20` Fresh Seeds) | Metric | Mean Δ ± SD | 95% Student-t CI | W/T/L | Exact Wilcoxon `p` |
|---|---|---:|---|---:|---:|
| `Full_LiveMind − Severed_Null` | Lex TF-IDF Cos | `+0.068969 ± 0.027837` | `[+0.055941, +0.081997]` | `20/0/0` | `1.9073e-06` |
| `Full_LiveMind − Severed_Null` | 64-Way Lex Top-1 | `+0.312500 ± 0.143385` | `[+0.245394, +0.379606]` | `19/1/0` | `3.8147e-06` |
| `Full_LiveMind − Severed_Null` | 64-Way Lex Top-5 | `+0.600000 ± 0.192798` | `[+0.509768, +0.690232]` | `19/1/0` | `3.8147e-06` |
| `Full_LiveMind − Severed_Null` | Unseen Lex F1 | `+0.015427 ± 0.016701` | `[+0.007611, +0.023244]` | `16/0/4` | `0.000483` |
| `Full_LiveMind − Wrong_Swap` | Lex TF-IDF Cos | `+0.087227 ± 0.028377` | `[+0.073947, +0.100508]` | `20/0/0` | `1.9073e-06` |
| `Full_LiveMind − Pure_MKN5` | Lex TF-IDF Cos | `+0.067627 ± 0.031956` | `[+0.052672, +0.082583]` | `20/0/0` | `1.9073e-06` |
| `NoSrc6g − Severed_Null` *(zero-peek)* | Lex TF-IDF Cos | `+0.069218 ± 0.027733` | `[+0.056238, +0.082197]` | `20/0/0` | `1.9073e-06` |
| `NoSrc6g − Severed_Null` *(zero-peek)* | 64-Way Lex Top-1 | `+0.318750 ± 0.154297` | `[+0.246537, +0.390963]` | `19/1/0` | `3.8147e-06` |
| `y_out_Only − Severed_Null` *(no `U_mind`)* | `Z_sem` Cos | `+0.243644 ± 0.058705` | `[+0.216169, +0.271118]` | `20/0/0` | `1.9073e-06` |
| `y_out_Only − Severed_Null` *(no `U_mind`)* | Lex TF-IDF Cos | `+0.057746 ± 0.025401` | `[+0.045858, +0.069634]` | `19/0/1` | `3.8147e-06` |
| `Full − y_out_Only` *(`U_mind` marginal)* | `Z_sem` Cos | `-0.002349 ± 0.011014` | `[-0.007504, +0.002806]` | `8/0/12` | `0.189348` |
| `Full − y_out_Only` *(`U_mind` marginal)* | Lex TF-IDF Cos | `+0.011224 ± 0.012864` | `[+0.005203, +0.017244]` | `17/0/3` | `0.000395` |
| `Full − y_out_Only` *(`U_mind` marginal)* | 64-Way Lex Top-1 | `+0.006250 ± 0.143241` | `[-0.060789, +0.073289]` | `6/9/5` | `1.000000` |
| `HotOnly_Matched90 − HotOnly_Locked45` *(`M2` confound)* | `Z_sem` Cos | `+0.085789 ± 0.067716` | `[+0.054097, +0.117481]` | `19/0/1` | `2.6703e-05` |
| `Full_LiveMind − HotOnly_Matched90` | `Z_sem` Cos | `+0.028989 ± 0.035109` | `[+0.012558, +0.045421]` | `16/0/4` | `0.001209` |
| `Full_LiveMind − HotOnly_Matched90` | Lex TF-IDF Cos | `+0.030522 ± 0.017898` | `[+0.022146, +0.038899]` | `18/0/2` | `9.5367e-06` |
| `y_out_Only − HotOnly_Matched90` *(no `U_mind`)* | `Z_sem` Cos | `+0.031339 ± 0.038120` | `[+0.013498, +0.049179]` | `14/0/6` | `0.003153` |
| `y_out_Only − HotOnly_Matched90` *(no `U_mind`)* | Lex TF-IDF Cos | `+0.019298 ± 0.015576` | `[+0.012009, +0.026588]` | `19/0/1` | `0.000134` |
| `Full_LiveMind − Severed_Null` *(fluency cost)* | MKN-5 NLL (nats) | `+0.673455 ± 0.061591` | `[+0.644630, +0.702281]` | `20/0/0` | `1.9073e-06` |
| `D3` Edited `(A->B)` − Unedited *(same cue!)* | Pure-Lex TF-IDF Flip | `+0.320031 ± 0.099903` | `[+0.273275, +0.366786]` | `20/0/0` | `1.9073e-06` |
| `D3` Edited `(A->B)` − Unedited *(same cue!)* | Pure-Lex F1 Flip | `+0.177351 ± 0.049858` | `[+0.154017, +0.200685]` | `20/0/0` | `1.9073e-06` |

- **`D3` Counterfactual Memory-Edit Independent Lexical Steering (`n = 20`, `80` pairs, EXACT SAME opening cue):** Before memory edit, pure-lexical TF-IDF prefers Article A over B on **`92.50%`** of pairs; after overwriting Page A with Article B's values under the exact same cue, pure-lexical TF-IDF flips to Article B on **`86.25%`** of pairs (mean pure-lexical TF-IDF flip = **`+0.320298`** vs unedited control `+0.000267`, mean Lex-F1 flip = **`+0.178227`** vs unedited `+0.000876`).

---

## D2_R2. `[MAJOR M3 & MINOR m2]` Full-`n = 20` `FMS-3` Fair Commuting Comparators, `y_out`-Only, & Non-`Z_sem` Lexical Classification

- **Exploratory Scope & Sealed Alignment (`n = 20` fresh seeds, `160` narratives/arm):** Exact match to sealed `results_d438.json` across all 4 locked arms: **`max |diff| = 0.000e+00`**.
- **Exact Diagnosis of Locked `Abelian_SO2` Strawman & `D6` Pre-Filter (`M3`, `m2`):** Locked axis-aligned `_fit_abelian_so2_blocks` collapsed near identity (`||R0_ab - I||_F = 0.2514 ± 0.0498`, `||R1_ab - I||_F = 0.4813 ± 0.0613` vs true `4.0000` / `3.4641`), outputting `s_init` on **`151/160` (`94.38%`)** of narratives. Because `s_fwd != s_rev` on $S_3$ restricts every word to $w \in \{(02), (12)\}$ (`s_fwd == s_init` occurs `0/160` times!), `D6` (`Order_Shuffled_Null`) is explicitly annotated as a pre-filtered reversed-$S_3$ mechanistic check (`m2`).
- **Non-Abelian Survival Under Fair Commuting Comparators & `y_out`-Only:** Giving commuting `SO(2)^32` full alignment in `B_frame` (`||R0-I||_F=4.029`, `||R1-I||_F=3.316`, `comm <= 4.34e-15`), OR even the exact real Schur eigenbasis of `R1_na` (`||R1_sc - R1_na||_F <= 1.61e-15`, `comm <= 4.32e-15`), OR exact $\mathbb{Z}_2$ abelianization (`R0=R0_na, R1=I`, `comm = 0.0`) still leaves `Full_NonAbelian` AND pure Body `y_out`-only (ZERO `wire.z_work` blend!) overwhelmingly ahead on `Z_sem`, independent `LexSeed`, and independent `LexTFIDF` (`20/0/0`, `p = 1.9073e-06`). **Scope note (`M3`):** `FMS-3` uses oracle `S_3` generators `(R0_na, R1_na)` (not online-learned from noisy transitions) to isolate non-Abelian transport -> spoken decoding.

### D2_R2.1 Full-`n = 20` 9-Arm `FMS-3` Spoken Accuracy (`Z_sem`, Independent `LexSeed` & `LexTFIDF`), Fluency PPL, & Copy Audit

| Arm (`n = 20`, `160` Narratives) | `Z_sem` Joint Acc | Independent `LexSeed` Acc | Independent `LexTFIDF` Acc | MKN-5 NLL (PPL) | 4g/5g/6g Train |
|---|---:|---:|---:|---:|---:|
| **`full_nonabelian`** (`0.65 y_out + 0.35 z_work`) | `1.0000` | `1.0000` | `1.0000` | `2.689` (`14.7`) | `0.460/0.184/0.000` |
| **`na_yout_only`** (pure Body `y_out`, NO `z_work`) | `0.9938` | `0.9938` | `0.9938` | `2.571` (`13.1`) | `0.489/0.208/0.000` |
| `na_zwork_only` (pure Wire `z_work`, NO Body) | `0.9938` | `0.9938` | `0.9938` | `2.571` (`13.1`) | `0.489/0.208/0.000` |
| **`abelian_bframe_so2`** (`B_frame`-aligned `SO(2)^32`) | `0.0625` | `0.0125` | `0.0750` | `2.370` (`10.7`) | `0.568/0.247/0.000` |
| **`abelian_schur_r1_so2`** (`R1_na`-Schur `SO(2)^32`) | `0.0750` | `0.0500` | `0.0938` | `2.265` (`9.6`) | `0.616/0.281/0.000` |
| **`abelian_z2_exact`** (exact $\mathbb{Z}_2$ abelianization) | `0.0000` | `0.0000` | `0.0000` | `2.734` (`15.4`) | `0.449/0.174/0.000` |
| `abelian_axis_aligned_d438` *(locked strawman)* | `0.0000` | `0.0063` | `0.0000` | `2.497` (`12.1`) | `0.515/0.221/0.000` |
| `order_shuffled` *(`D6`, pre-filtered `m2`)* | `0.0000` | `0.0000` | `0.0000` | `2.718` (`15.2`) | `0.448/0.176/0.000` |
| `severed_wire` *(`D7`)* | `0.1437` | `0.0500` | `0.1437` | `1.654` (`5.2`) | `0.826/0.399/0.000` |

### D2_R2.2 Key Full-`n = 20` Fair-Comparator Paired Contrasts (Exact `2^20` DP Wilcoxon)

| Paired Contrast (`n = 20` Fresh Seeds) | Metric | Mean Δ ± SD | 95% Student-t CI | W/T/L | Exact Wilcoxon `p` |
|---|---|---:|---|---:|---:|
| `Full_NA − Abelian_BFrame_SO2` | `Z_sem` Joint Acc | `+0.937500 ± 0.095111` | `[+0.892987, +0.982013]` | `20/0/0` | `1.9073e-06` |
| `Full_NA − Abelian_BFrame_SO2` | Independent `LexSeed` | `+0.987500 ± 0.038474` | `[+0.969494, +1.005506]` | `20/0/0` | `1.9073e-06` |
| `Full_NA − Abelian_BFrame_SO2` | Independent `LexTFIDF` | `+0.925000 ± 0.102598` | `[+0.876983, +0.973017]` | `20/0/0` | `1.9073e-06` |
| `Full_NA − Abelian_SchurR1_SO2` | `Z_sem` Joint Acc | `+0.925000 ± 0.110322` | `[+0.873367, +0.976633]` | `20/0/0` | `1.9073e-06` |
| `Full_NA − Abelian_SchurR1_SO2` | Independent `LexTFIDF` | `+0.906250 ± 0.127443` | `[+0.846605, +0.965895]` | `20/0/0` | `1.9073e-06` |
| `Full_NA − Abelian_Z2_Exact` | `Z_sem` Joint Acc | `+1.000000 ± 0.000000` | `[+1.000000, +1.000000]` | `20/0/0` | `1.9073e-06` |
| `Full_NA − Abelian_Z2_Exact` | Independent `LexSeed` | `+1.000000 ± 0.000000` | `[+1.000000, +1.000000]` | `20/0/0` | `1.9073e-06` |
| `Full_NA − Abelian_Z2_Exact` | Independent `LexTFIDF` | `+1.000000 ± 0.000000` | `[+1.000000, +1.000000]` | `20/0/0` | `1.9073e-06` |
| `y_out_Only − Abelian_BFrame_SO2` *(no `z_work`)* | `Z_sem` Joint Acc | `+0.931250 ± 0.094894` | `[+0.886838, +0.975662]` | `20/0/0` | `1.9073e-06` |
| `y_out_Only − Abelian_Z2_Exact` *(no `z_work`)* | `Z_sem` Joint Acc | `+0.993750 ± 0.027951` | `[+0.980669, +1.006831]` | `20/0/0` | `1.9073e-06` |
| `y_out_Only − Abelian_Z2_Exact` *(no `z_work`)* | Independent `LexTFIDF` | `+0.993750 ± 0.027951` | `[+0.980669, +1.006831]` | `20/0/0` | `1.9073e-06` |
| `Full_NA − Severed_Wire` | Independent `LexTFIDF` | `+0.856250 ± 0.109387` | `[+0.805055, +0.907445]` | `20/0/0` | `1.9073e-06` |

---

## D3_R2. `[BLOCKER B2 & MINOR m1]` Full-`n = 20` `FMS-4` Closed-Loop 3-Hop Non-`Z_sem` Grounding, `source_6grams=None`, Fair Pauli `OpenLoop`, & Zero-Pickle `R3` Trace

- **Exploratory Scope & Sealed Alignment (`n = 20`, `120` episodes/arm):** Exact alignment across all 3 locked arms against `results_d438.json`: **`max |diff| = 0.000e+00`**.
- **Authentic Closed-Loop Page Selection & Traced Zero-Pickle `R3` Reboot:** From spoken words alone (zero oracle page index among 14 folded pages), `EAR -> FoldCoreArchive` selects Hop-2 Page 0 on **`114/120` (`95.00%`)** and Hop-3 Page 1 on **`108/120` (`90.00%`)** of episodes. Mid-paragraph `R3` reboot yields **`120/120` exact string matches**, `max_body_diff = 0.000e+00`, `max_procrustes = 0.000e+00`, and **`0` `pickle` calls** traced live via `sys.setprofile`.
- **Zero-Peeking (`source_6grams=None`, `B2`) & Fair Pauli `OpenLoop` (`m1`):** Removing oracle `source_6grams` changed `0/120` episodes. Enabling cross-sentence Pauli history on `OpenLoop` (`open_loop_pauli`) leaves `ClosedLoop_SelfFed_3Hop` ahead by **`79.5x`** on independent pure-lexical TF-IDF (`20/0/0`, `p = 1.9073e-06`).

### D3_R2.1 Full-`n = 20` 5-Arm `FMS-4` Hops 2–3 Grounding (`Z_sem`, Pure-Lexical TF-IDF/F1/Jaccard) & Fluency

| Arm (`n = 20`, `120` Episodes) | Hops 2–3 `Z_sem` Cos | Independent TF-IDF Cos | Independent Lex F1 | Jaccard | MKN-5 NLL (PPL) | 4g/5g Train | 6g Src |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`closed_loop_3hop`** *(sealed)* | `0.7867` | `0.1071` | `0.0457` | `0.0237` | `2.180` (`8.8`) | `0.639/0.289` | `0.0000` |
| **`closed_loop_nosrc6g`** *(`source_6grams=None`)* | `0.7867` | `0.1071` | `0.0457` | `0.0237` | `2.180` (`8.8`) | `0.639/0.289` | `0.0000` |
| **`open_loop_pauli`** *(fair cross-sentence Pauli `m1`)* | `0.1960` | `0.0013` | `0.0029` | `0.0014` | `2.220` (`9.2`) | `0.654/0.280` | `0.0000` |
| `open_loop_static_d438` *(sealed `FMS-4`)* | `0.1761` | `0.0015` | `0.0030` | `0.0015` | `2.176` (`8.8`) | `0.631/0.282` | `0.0000` |
| `scrambled_ear_null` *(sealed `D8`)* | `0.3019` | `0.0141` | `0.0069` | `0.0035` | `2.170` (`8.8`) | `0.655/0.293` | `0.0000` |

### D3_R2.2 Key Full-`n = 20` `FMS-4` Paired Contrasts (Exact `2^20` DP Wilcoxon)

| Paired Contrast (`n = 20` Fresh Seeds) | Metric | Mean Δ ± SD | 95% Student-t CI | W/T/L | Exact Wilcoxon `p` |
|---|---|---:|---|---:|---:|
| `ClosedLoop − OpenLoop_Pauli` | Hops 2–3 `Z_sem` Cos | `+0.590698 ± 0.064215` | `[+0.560644, +0.620752]` | `20/0/0` | `1.9073e-06` |
| `ClosedLoop − OpenLoop_Pauli` | Pure-Lex TF-IDF Cos | `+0.105798 ± 0.023996` | `[+0.094567, +0.117029]` | `20/0/0` | `1.9073e-06` |
| `ClosedLoop − OpenLoop_Pauli` | Unseen Lex F1 | `+0.042811 ± 0.007685` | `[+0.039215, +0.046408]` | `20/0/0` | `1.9073e-06` |
| `ClosedLoop_NoSrc6g − OpenLoop_Pauli` | Pure-Lex TF-IDF Cos | `+0.105798 ± 0.023996` | `[+0.094567, +0.117029]` | `20/0/0` | `1.9073e-06` |
| `ClosedLoop − Scrambled_Ear` | Hops 2–3 `Z_sem` Cos | `+0.484772 ± 0.078746` | `[+0.447918, +0.521626]` | `20/0/0` | `1.9073e-06` |
| `ClosedLoop − Scrambled_Ear` | Pure-Lex TF-IDF Cos | `+0.093078 ± 0.031778` | `[+0.078206, +0.107951]` | `20/0/0` | `1.9073e-06` |
| `ClosedLoop − Scrambled_Ear` | Unseen Lex F1 | `+0.038817 ± 0.007874` | `[+0.035131, +0.042502]` | `20/0/0` | `1.9073e-06` |

---

## D4_R2. `[BLOCKER B1]` Full-`20`-Chunk WT-2 & PTB `FMS-5` / `D9` / `D10` Causal EMA & Unigram Cache Refutation & Formal Scope Downgrade

- **Exploratory Scope & Sealed Alignment (`20` WT-2 chunks = `231404` tokens; `20` PTB chunks = `78574` tokens):** Exact reproduction of locked `Pure_MKN5`, `Severed_085`, and `LiveMind_d438` across all 40 chunks: **`max |diff| = 0.000e+00`**.
- **Causality & Probability Normalization Verified Exact Across ALL 8 Arms:** `+50`-token future-tail mutation yields `max |prefix_diff| = 0.000e+00` (WT-2) and `0.000e+00` (PTB); full-vocabulary probability normalization error is `<= 2.10e-14` (WT-2) and `<= 1.10e-14` (PTB).
- **DEVASTATING REFUTATION OF OSCILLATOR / ARCHIVE PPL ATTRIBUTION (`B1`):** Plugging `d438_probes.py:1315`'s own already-computed `0.985` document EMA (`doc_vec`) directly into the PoE (`Direct_DocEMA`, deleting `LivingMindS7Body` and `FoldCoreArchive` completely!) **strictly beats `LiveMind_d438` `20/0/0` on WT-2 (`+0.00878` nats, `p = 1.9073e-06`) AND `20/0/0` on PTB (`+0.01080` nats, `p = 1.9073e-06`)** — as does 1-stride-lagged `Direct_DocEMA_Lag1` AND single-vector `Pure_DocEMA_180`! Simply matching `Severed_Body_PoE`'s `beta` (`0.85 -> 2.10`, `Severed_Matched210`) erases **`82.7%`** of `D9` on WT-2 and **beats `LiveMind_d438` `20/0/0` on PTB** (`+0.00337` nats). A textbook `O(1)` causal unigram cache (`lam = 0.15, decay = 0.995`) beats `LiveMind_d438` `20/0/0` on both corpora (`8.1x` WT-2 / `6.0x` PTB larger gain over `Pure_MKN5`, `-91.26` WT-2 PPL / `-21.03` PTB PPL).

> **FORMAL SCOPE DOWNGRADE (`B1`):** Any claim that `d438` oscillators or `FoldCoreArchive` improve held-out next-token perplexity over a direct document topic EMA or unigram cache is **FORMALLY RETRACTED**. `FMS-5`, `D9`, and `D10` are hereby downgraded to **`CAUSAL-PoE-ONLY / REFUTED FOR OSCILLATOR/ARCHIVE PPL GAIN`** (confirming ONLY strict zero-lookahead causality `0.000e+00`, exact full-vocab normalization `<= 2.10e-14`, and non-degradation vs unaugmented `Pure_MKN5`).

### D4_R2.1 Full-`20`-Chunk WT-2 & PTB 8-Arm Causal Perplexity Table (Positive Gain = Lower NLL)

| Strictly Causal Arm (`20` Chunks Each) | WT-2 NLL (PPL) | WT-2 Gain vs MKN5 | WT-2 Gain vs LiveMind (`W/T/L`, `p`) | PTB NLL (PPL) | PTB Gain vs MKN5 | PTB Gain vs LiveMind (`W/T/L`, `p`) |
|---|---:|---:|---|---:|---:|---|
| `Pure_MKN5` *(locked baseline)* | `5.72968` (`316.37`) | `+0.00000` | `-0.04973` (`0/0/20`, `p=1.9073e-06`) | `5.15542` (`181.22`) | `+0.00000` | `-0.02409` (`0/0/20`, `p=1.9073e-06`) |
| `Severed_085` *(locked `D9`, `beta=0.85`)* | `5.70798` (`309.87`) | `+0.02170` | `-0.02803` (`0/0/20`, `p=1.9073e-06`) | `5.14098` (`178.61`) | `+0.01443` | `-0.00966` (`0/0/20`, `p=1.9073e-06`) |
| **`Severed_Matched210`** *(`beta=2.10`, 0 body/arch)* | `5.68480` (`303.14`) | `+0.04488` | `-0.00485` (`3/0/17`, `p=4.7684e-05`) | `5.12796` (`176.28`) | `+0.02746` | `+0.00337` (`20/0/0`, `p=1.9073e-06`) |
| **`LiveMind_d438`** *(Body + FoldCoreArchive)* | `5.67995` (`301.75`) | `+0.04973` | `0.00000` *(ref)* | `5.13133` (`176.87`) | `+0.02409` | `0.00000` *(ref)* |
| **`Direct_DocEMA`** *(same `L1315` `doc_vec`, 0 osc/arch)* | `5.67117` (`299.17`) | `+0.05850` | `+0.00878` (`20/0/0`, `p=1.9073e-06`) | `5.12053` (`174.99`) | `+0.03489` | `+0.01080` (`20/0/0`, `p=1.9073e-06`) |
| **`Direct_DocEMA_Lag1`** *(1-stride lagged EMA)* | `5.67272` (`299.62`) | `+0.05696` | `+0.00723` (`19/0/1`, `p=3.8147e-06`) | `5.12265` (`175.37`) | `+0.03277` | `+0.00868` (`20/0/0`, `p=1.9073e-06`) |
| **`Pure_DocEMA_180`** *(single `0.985` EMA, `beta=1.80`)* | `5.67176` (`299.32`) | `+0.05792` | `+0.00819` (`19/0/1`, `p=3.8147e-06`) | `5.12157` (`175.18`) | `+0.03385` | `+0.00976` (`20/0/0`, `p=1.9073e-06`) |
| **`Simple_Unigram_Cache_MKN5`** *(`O(1)` causal cache)* | `5.32737` (`210.50`) | `+0.40231` | `+0.35259` (`20/0/0`, `p=1.9073e-06`) | `5.01193` (`155.84`) | `+0.14348` | `+0.11939` (`20/0/0`, `p=1.9073e-06`) |

### D4_R2.2 Full-`20`-Chunk Paired Confidence Intervals vs `LiveMind_d438` (Positive = Comparator Strictly Beats `LiveMind_d438`)

| Corpus | Comparator − `LiveMind_d438` (NLL Gain) | Mean Δ ± SD | 95% Student-t CI | W/T/L | Exact Wilcoxon `p` |
|---|---|---:|---|---:|---:|
| **WT-2** | `Severed_Matched210` vs `LiveMind_d438` | `-0.004847 ± 0.004074` | `[-0.006754, -0.002941]` | `3/0/17` | `4.7684e-05` |
| **WT-2** | `Direct_DocEMA` vs `LiveMind_d438` | `+0.008777 ± 0.002924` | `[+0.007408, +0.010146]` | `20/0/0` | `1.9073e-06` |
| **WT-2** | `Direct_DocEMA_Lag1` vs `LiveMind_d438` | `+0.007232 ± 0.002880` | `[+0.005885, +0.008580]` | `19/0/1` | `3.8147e-06` |
| **WT-2** | `Pure_DocEMA_180` vs `LiveMind_d438` | `+0.008191 ± 0.003080` | `[+0.006749, +0.009632]` | `19/0/1` | `3.8147e-06` |
| **WT-2** | `Simple_Unigram_Cache_MKN5` vs `LiveMind_d438` | `+0.352586 ± 0.075571` | `[+0.317217, +0.387954]` | `20/0/0` | `1.9073e-06` |
| **PTB** | `Severed_Matched210` vs `LiveMind_d438` | `+0.003367 ± 0.002319` | `[+0.002282, +0.004453]` | `20/0/0` | `1.9073e-06` |
| **PTB** | `Direct_DocEMA` vs `LiveMind_d438` | `+0.010797 ± 0.002057` | `[+0.009835, +0.011760]` | `20/0/0` | `1.9073e-06` |
| **PTB** | `Direct_DocEMA_Lag1` vs `LiveMind_d438` | `+0.008677 ± 0.001965` | `[+0.007757, +0.009596]` | `20/0/0` | `1.9073e-06` |
| **PTB** | `Pure_DocEMA_180` vs `LiveMind_d438` | `+0.009757 ± 0.002412` | `[+0.008628, +0.010885]` | `20/0/0` | `1.9073e-06` |
| **PTB** | `Simple_Unigram_Cache_MKN5` vs `LiveMind_d438` | `+0.119392 ± 0.046167` | `[+0.097785, +0.140999]` | `20/0/0` | `1.9073e-06` |

---

## D5_R2. `[MAJOR M4 & M5, MINOR m3]` Clean `GoC` Tap + `FoldCoreArchive` Vault Exactness, All `7/640` Verbatim-Cue Splices, Inert `adaptive_dom_frac`, & Full-`n = 20` `M = 10,240` Tight-Crowding Stress Test

- **Exploratory Scope & Sealed Alignment (`n = 20` fresh seeds `43811–43830`):** Exact alignment to sealed `results_d438.json` on `M = 10,240` (`corr = 0.75, 14°`) AND exact `20/20` match on polluted `d12_goc_tap_byte_exact` booleans (exact 9 failing seeds `[43813, 43815, 43818, 43820, 43821, 43824, 43825, 43826, 43827]`): **`max |diff| = 0.000e+00`**.

### D5_R2.1 Failed Gate 2 Root-Cause Dissection (`fms6_d12_goc_tap_byte_exact_all_seeds`, `M4`, `n = 20`)

| Dissection Track (`n = 20` Fresh Seeds, All 8 `FMS-1` Queries) | Exact Match Rate | Max `y_out` / Array Diff | Max Body State Diff | Root-Cause Ruling |
|---|---:|---:|---:|---|
| **Clean Matched Clones `sha_tap == sha_notap`** *(8 queries, passive tap vs no tap)* | **`20/20`** (`100%`) | `0.000e+00` | `0.000e+00` | Passive GoC tap is **100% byte-exact non-interfering** |
| **Pre-Query `FoldCoreArchive v0.2.2` Vault Export/Import** *(`centroids`, `W`, `bath_mean`, `_w_radar`)* | **`20/20`** (`100%`) | `0.000e+00` | `0.000e+00` | Vault codec is **100% bit-exact** |
| **Clean Incremental `ad_clean_inc` vs Clean Vault `ad_vault`** *(8 queries, NO `L521` swap)* | **`20/20`** (`100%`) | `0.000e+00` | `0.000e+00` | **Zero** vault round-trip divergence (`20/20`) |
| `d438` Polluted `adapter` (`wrong_memory_swap` at `L521`) vs unpolluted `adapter_notap` | `11/20` (`9` fail) | `3.857e-01` | `n/a` | Exact repro of sealed `9/20` harness contamination bug (`L521`) |

### D5_R2.2 Failed Gate 1 Complete Enumeration of ALL `7/640` Pivot-Splice Sentences (`M4`, `n = 20`)

Across all **`640`** `full_livemind` sentences (`20` seeds × `8` queries × `4` sentences), exactly **`7`** trigger the `ClauseChargeGauge` pivot-splice flag (`7/7` strictly inside verbatim opening cues at `sent_idx = 0`; **`0/640` = `100.00%`** clean generated-token compliance!):

| # | Seed | `qi` | Art `#` | `sent_idx` | Verbatim Cue | Trigger (`prev -> splice`) | Inside Cue? | Full Generated Sentence (`full_livemind`) |
|---:|---:|---:|---:|---:|---|---|---|---|
| `1` | `43816` | `6` | `#44` | `0` | `"come what may is"` | `may[FIN_AUX] -> is[FIN_AUX]` (idx `2->3`) | **`True`** | Come what may is stevens acoustic guitar hero world tour, dylan albums chart. |
| `2` | `43819` | `6` | `#34` | `0` | `"the heads are at"` | `heads[PRED] -> are[FIN_AUX]` (idx `1->2`) | **`True`** | The heads are at byron center avenue intersection with ny and the highway intersects sr. |
| `3` | `43821` | `5` | `#34` | `0` | `"the heads are at"` | `heads[PRED] -> are[FIN_AUX]` (idx `1->2`) | **`True`** | The heads are at byron center avenue intersection with ny and the highway intersects sr. |
| `4` | `43824` | `4` | `#34` | `0` | `"the heads are at"` | `heads[PRED] -> are[FIN_AUX]` (idx `1->2`) | **`True`** | The heads are at byron center avenue intersection with ny and the highway intersects sr. |
| `5` | `43826` | `0` | `#34` | `0` | `"the heads are at"` | `heads[PRED] -> are[FIN_AUX]` (idx `1->2`) | **`True`** | The heads are at byron center avenue intersection with ny and the highway intersects sr. |
| `6` | `43829` | `4` | `#44` | `0` | `"come what may is"` | `may[FIN_AUX] -> is[FIN_AUX]` (idx `2->3`) | **`True`** | Come what may is stevens acoustic guitar hero world tour, dylan albums chart. |
| `7` | `43830` | `2` | `#34` | `0` | `"the heads are at"` | `heads[PRED] -> are[FIN_AUX]` (idx `1->2`) | **`True`** | The heads are at byron center avenue intersection with ny and the highway intersects sr. |

### D5_R2.3 Inert `S7BodyConfig.adaptive_dom_frac = 0.98` Proof (`M5`) & Full-`n = 20` `M = 10,240` Tight-Crowding Stress Test

- **Exact Zero-Sensitivity Proof (`M5`, `d438_body.py:17, 132, 904–916`):** Across all `20` fresh seeds (`320` queries at `M = 10,240`), changing `adaptive_dom_frac` from `0.98` to `0.01` under default `all_osc_dom_frac_ablation = False` produces `max |t_stop_diff| = 0`, `max |y_out_diff| = 0.000e+00`, and `max |state_diff| = 0.000e+00` because `dom_frac = lit_p_sum / lit_p_sum ≡ 1.0` whenever `n_lit == 1`. **Disclosure:** The active `10K` early-halting law is strictly **`n_lit == 1 and p_lit >= 0.65 (adaptive_theta_settle) for k_hold = 4 consecutive ticks`**, while `adaptive_dom_frac = 0.98` is active ONLY in the legacy `all_osc_dom_frac_ablation = True` comparator.

| `M = 10,240`, `N = 180` Regime (`n = 20` Fresh Seeds Each) | `t_stop` LitOnly ± SD | `t_stop` AllOsc | Ticks Saved ± SD (`95% CI`, `p`) | Speedup | `1-lit` Recall Mean [Min] (`AllOsc`) |
|---|---:|---:|---|---:|---|
| `d438` locked (`corr = 0.75, 14°`) | `85.88 ± 1.30` | `180.00` | `+94.12 ± 1.30` (`[+93.52, +94.73]`, `p=1.9073e-06`) | `2.10x` | **`100.00%`** [`100.0%`] (`100.00%`) |
| **`EXP-NEXT-20 H3b` (`corr = 0.75, 16°`)** | `94.43 ± 0.85` | `180.00` | `+85.57 ± 0.85` (`[+85.18, +85.97]`, `p=1.9073e-06`) | `1.91x` | **`100.00%`** [`100.0%`] (`100.00%`) |
| **Tight Crowding (`corr = 0.80, 16°`)** | `94.93 ± 1.16` | `180.00` | `+85.07 ± 1.16` (`[+84.52, +85.61]`, `p=1.9073e-06`) | `1.90x` | **`100.00%`** [`100.0%`] (`100.00%`) |
| **Hard Angle (`corr = 0.75, 20°`)** | `128.83 ± 1.49` | `180.00` | `+51.17 ± 1.49` (`[+50.47, +51.87]`, `p=1.9073e-06`) | `1.40x` | **`100.00%`** [`100.0%`] (`100.00%`) |

- **Minor Provenance Notes (`m3`):** (1) `coherence-compression/clr_runtime/__init__.py` exists (`True`) and is strictly empty (`0` bytes; should be SHA-256 locked in Stage S8). (2) `fms3_nonabelian_commutator_gt` (`3.464102`, `SD = 0.0e+00`) and `fms3_abelian_commutator_lt` (`max = 8.31e-17`) are deterministic algebraic identities; excluding the 3 `B2` tautological decoder gates gives **`25/26`** non-tautological gates, and also excluding those 2 deterministic commutator gates gives **`23/24`** strictly data-dependent gates.

---

## 6. Authoritative Post-Addendum Rung & Contrast Disposition (Supersedes `REPORT.md`)

| Rung / Contrast | Sealed `REPORT.md` Status | **Audited R2 Superseding Status** | Scope Qualification & Full-`n = 20` Forensic Basis |
|---|---|---|---|
| **`FMS-1`** (`LiveMind vs Severed`) | `PASS` (`+0.241294`) | **`SURVIVES (SCOPED)`** | Survives decisively OUTSIDE `Z_sem` (`36.9%` vs `5.6%` 64-way lex Top-1, `4.11x` TF-IDF, `20/0/0`) and under zero-peeking `source_6grams=None` (`37.5%` Top-1). Scoped as sub-6-gram phrase-stitched English (`55.3%` 4g / `22.2%` 5g train overlap, `+0.673` nats MKN-5 fluency cost). `D1` & `D3` confirmed outside `Z_sem` (`92.5% A -> 86.2% B`); `D2` step-budget confound (`74.7%`) disclosed, residual `Full` and `y_out`-only still beat `HotOnly_Matched90`. |
| **`FMS-2`** (`LiveMind vs Pure MKN-5`) | `PASS` (`+0.358558`) | **`SURVIVES (SCOPED)`** | Survives decisively on pure lexical TF-IDF (`20/0/0`, `p=1.9073e-06`) and 64-way Top-1 (`36.9%` vs `2.5%`) with `0.000` Rep-4 vs `0.492`; scoped for MKN-5 local fluency trade-off (`11.1` vs `3.3` PPL) and `D4` annotated as a hard-mask mechanistic check (`m2`). |
| **`FMS-3`** (`Non-Abelian SO(64) Spoken`) | `PASS` (`+1.000000`) | **`SURVIVES (SCOPED)`** | Survives against ALL fair commuting comparators (`Abelian_BFrame_SO2 = 0.0625`, `Abelian_SchurR1_SO2 = 0.0750`, `Abelian_Z2_Exact = 0.0000`), pure `y_out`-only (`0.9938`), and independent `LexSeed`/`LexTFIDF` (`20/0/0`, `p=1.9073e-06`). Scoped for oracle `(R0_na, R1_na)` generators (`M3`) and `D6` annotated as pre-filtered reversed-$S_3$ mechanistic check (`m2`). |
| **`FMS-4`** (`Closed-Loop 3-Hop + R3`) | `PASS` (`+0.610562`) | **`SURVIVES (CONFIRMED)`** | Survives zero-peeking `source_6grams=None` (`0/120` changed) AND fair Pauli-enabled `OpenLoop_Pauli` (`79.5x` pure-lexical TF-IDF, `20/0/0`, `p=1.9073e-06`), with `114/120` Hop-2 / `108/120` Hop-3 page hits and `120/120` zero-pickle (`0` calls) `R3` reboots. |
| **`FMS-5`, `D9`, `D10`** (`Causal WT-2 / PTB PPL`) | `PASS` / `CONFIRMED` | **`REFUTED FOR OSCILLATOR PPL GAIN` (`CAUSAL-PoE-ONLY`)** | **FORMALLY DOWNGRADED (`B1`):** Direct `0.985` `doc_vec` EMA beats `LiveMind_d438` `20/0/0` on WT-2 AND `20/0/0` on PTB; `Severed_Matched210` erases `82.7%` of `D9` (WT-2) and beats `LiveMind_d438` `20/0/0` (PTB); textbook unigram cache beats `LiveMind_d438` `20/0/0` by `-91.3` (WT-2) / `-21.0` (PTB) PPL. Valid ONLY as a verified strictly-causal (`0.000e+00`) normalized (`<= 2.10e-14`) PoE plumbing check. |
| **`FMS-6`, `D11`, `D12`** (`10K`, Stride, GoC Tap) | `PASS` / `CONFIRMED` | **`SURVIVES (SCOPED)`** | Halting law holds at full `n = 20` on `EXP-NEXT-20 H3b` (`0.75, 16°`: **`100.00%`** recall, `+85.57` ticks), `0.80, 16°` (`100.00%`), and `0.75, 20°` (`100.00%`); `D11` cures `d437 M1` `20/20`; clean GoC tap & vault are `20/20` bit-exact (`0.000e+00`). Scoped for inert `adaptive_dom_frac = 0.98` disclosure (`M5`). |

## 7. Stage `S8` Engineering Remediation Queue (Derived Directly From `D1_R2`–`D5_R2`)

1. **True Episodic Multi-Document Retrieval PPL Benchmark (`B1`):** Replace single-document slow-EMA topic tracking in `FMS-5` (where direct `0.985` EMA & unigram cache strictly dominate) with genuine long-range interleaved / episodic recall where non-contiguous past episodes must be retrieved across topic switches — and include `Direct_DocEMA`, `Severed_MatchedBeta`, and `Simple_Unigram_Cache_MKN5` as mandatory preregistered baselines.
2. **Zero Held-Out `source_6grams` in Decoder & Non-Tautological Gate Hygiene (`B2`, `M1`):** Remove held-out `source_6grams` from `compose_sentence()` completely (keep strictly train-only 6-gram anti-copy if desired, reporting 3/4/5/6-gram overlap and external MKN-5 fluency PPL transparently rather than asserting hard decoder masks as sanity gates).
3. **Fair Step-Matched `D2`, Learned-Operator `FMS-3`, & Fair Pauli `FMS-4` (`M2`, `M3`, `m1`):** Match ODE steps (`90/24`) and decompose `y_out` vs `U_mind` in `D2`; pair `FMS-3` with online-learned operators + fair `B_frame`/Schur/$\mathbb{Z}_2$ commuting baselines; propagate cross-sentence Pauli history into `OpenLoop` in `FMS-4`.
4. **Clean Harness Isolation, Cue Filtering, & Active-Only `S7BodyConfig` (`M4`, `M5`, `m3`):** Isolate `wrong_memory_swap` onto a separate clone so `adapter` is never mutated before `tap_text_exact_all`; exclude ambiguous POS-colliding opening cues in `extract_clean_opening_cue`; remove inert `adaptive_dom_frac` from default `LitOnly` mode (naming the true law `SingleLit_Suprathreshold_Persistence`); and SHA-256 lock `clr_runtime/__init__.py`.
