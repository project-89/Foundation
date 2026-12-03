# Stage S9 (`d440_factual_curious_sleeping_mind`) — Cold-Start Live-Probing Adversarial Referee Review (`Neon`, Round 1)

- **Target Worktree (Strictly Read-Only — Verified Untouched via `git status`):** `/Users/parzival/workspace/oneirocom/project89/wt-d440-factual-curious-mind` (`exp/d440-factual-curious-sleeping-mind`)
- **Commits Audited:** Commit 1 Pre-Fresh Lock `a6138dc53f9cf658523a56b8b3b5b9881a4ebac5` -> Commit 2 Sealed Fresh `1e0fe1e1cf432c6ff747d23e1fef336eb8a47fe1`
- **VERDICT:** **`APPROVE_WITH_SCOPING`** — **`0B / 5M / 4m`** (`0` Blockers, `5` Majors, `4` Minors)
- **Mergeability Ruling:**
  - **All 6 Primary Confirmatory Rungs (`FCS-1..FCS-6`) survive live adversarial counterfactual probing in their core physical mechanisms** (`0` Blockers), and Stage S9 cleanly cures every `d439` blocker/custody defect (`B1` on WT-2 `L = 10`, `B2` cold-start `"it was not until..."` & empty-subject collapse, `M1` external side-dict removal, `M2` stateless `10K C_12` `0/320` violations, `M4` restored 3-hop closed-loop bandwidth, `m1` real future-mutated causality, and `m3` expanded multi-arm simplex norm checks).
  - **NOT mergeable under the unedited headline claims of `REPORT.md` alone.** Mergeable **ONLY with a mandatory read-only `REPORT_ADDENDUM.md`** (preserving the `43/43` pre-fresh lock with zero code edits) that explicitly discloses and scopes **`M1..M5`** and **`m1..m4`**, specifically:
    1. Disclosing that bit-packed integer rows (`slot_lex_packed`, `slot_uni_packed`) in the 5-row `FoldCoreArchive` trailer **break Gate 18 $O(D)$ Mind-to-Mind equivariance** under any non-identity rotation $Q \neq I_D$ (`M1`).
    2. Reporting the exact `FCS-5` decomposition (`93.8%` of `+0.0475` WT-2 Early24 lift comes from the asymmetric sparse IDF unigram cache, while pure 64D `LM_GeomOnly` genuinely wins `20/0/0` `+0.00293` and matched-IDF-cache `LM+IDFCache100` wins `20/0/0` `+0.01461`) and **retracting/scoping Secondary `S11` (PTB Early `[0:24)`)**, which is exact null under matched pure-geometry (`+0.00039`, `p = 0.557`) and matched global IDF cache (`-0.00011`, `p = 1.000`) (`M2`).
    3. **Downgrading `FCS-3`'s "Real Grammatical Question-Asking (`99.2%` valid)" claim and flagging `Gate 20` as tautological** (`MKN-5 PPL = 252.4`, `10.0%` modal-without-main-verb fragments because `ClauseChargeGauge` hard-bans all main verbs after `Wh + Aux`, pronoun `"you"` leak, and unread-question teacher oracle), while retaining the genuinely confirmed physical 3-regime curiosity gate (`100%` OOD silence even on unfiltered & same-article near-OOD!) and `EAR` closed-loop learning (`M3`).
    4. Scoping `FCS-1` (and `FCS-3` Turn 3) from **"True Factual Speech"** to **IDF-weighted lexical entity-token grounding via lossless unfold**, explicitly disclosing the **`2.55x` fluency collapse** (`MKN-5 PPL 9.5 -> 24.3`), the `6.8x` asymmetric Hankel damping relaxation for unfolded lexical tokens, and verbatim propositional falsehoods/negations that score high bag-of-words `ER-F1` (`M4`).
    5. Scoping `FCS-2`'s `98.75%` averaged Both-Slot accuracy with **Strict 4-Slot Swap Accuracy (`73.3%`)**, Module-31 vs. role-tagged lexical-bag attribution (`16.7%/0.0%` pure Module 31, `81.7%/21.7%` pure LexDict, `98.3%/73.3%` combined synergy), and the **`7.5%` (`9/120`) `Det + Finite-Verb` grammatical glitch** (`M5`).

---

## 1. Executive Receipt: Cryptographic Custody, Purity, Stats & Confirmed Core Physics

All cryptographic preregistration, AST purity, determinism, and statistical verification checks passed with **zero defects**:

| Audit Axis | Independent Verification Receipt | Status |
|---|---|---|
| **Git Commit Custody (`a6138dc53..1e0fe1e1c`)** | Strictly 5 additive files in Commit 2 (`REPORT.md`, `SPEECH_GALLERY.md`, `artifacts/py_pyo_parity.json`, `audit_extract.json`, `results_d440.json`); `0` locked files touched; `git status` clean (`0` untracked/modified files, `0` `__pycache__`) | **CLEAN** |
| **Pre-Fresh Cryptographic Lock (`--verify-lock`)** | Independently executed `run_d440.py --verify-lock`: `verified = True`, `43/43` SHA-256 matched (incl. `clr_runtime/__init__.py`), `lock_sha256 = d99c9ea3...`, `fresh_files_present_at_lock = []`, `test_parsed_at_lock = {wikitext2_test: false, ptb_test: false}` | **CLEAN** |
| **Independent AST Audit (all 34 executed `.py`)** | `0` banned imports (`scipy`/ML/autograd/`pickle`/NLP), `0` bare `ast.Assert`, `0` `source_6grams` hits, `0` `page_roles_by_id` side-dict hits; **LITERAL `0` `argmax`/`argmin`/`argsort`/`argpartition`/`partition`/`sorted`/`sort`/manual-ranking loops in `d440_body.py`** (all 49 `max`/`min` calls independently inspected and verified purely scalar/diagnostic) | **CLEAN** |
| **Exact `2^20` DP Wilcoxon + Holm + BH-FDR** | Independently recomputed all 6 Primary Holm & all 14 Secondary BH-FDR stats from raw `per_seed` arrays in `results_d440.json`: **`0.000e+00` max discrepancy** across `mean_diff`, `raw_p`, `holm_adj_p`, and `bh_q` | **CLEAN** |
| **Determinism, Causality & Norm Parity** | `results_d440.json` Seed `44011` stripped SHA-256 `d362a176...` matches BOTH `sha256_python` and `sha256_python_O` in `py_pyo_parity.json` bit-for-bit; `verify_all_stage_s9_body_invariants()` passes live (`causal_prefix_diff = 0.0`, `causal_final_diff = 4.0`, `r3_roundtrip_max_diff = 0.0`, `r3_1bit_tamper_rejected = True`); `FCS-5` multi-arm norm err `1.869e-15` & real `+50`-token future-mutated `body.to_bytes()` prefix diff `0.0`, final diff `0.3590` | **CLEAN** |
| **`FCS-4` Multi-Day Sleep Consolidation (`M_fast = 24`)** | Live 3-seed counterfactual: Day 1–3 vector recall (`cos > 0.85`) = **`35/36` (`97.2%`)** (`12/12` Day 1, `12/12` Day 2, `11/12` Day 3, `12/12` Day 4 hot), exact `0.0` `I_outer` & `wire` drift across 3 nights; `Sleep_Full = 0.4687` beats **even an idealized `Oracle_FIFO_24` upper bound (`0.1121`)** by `>4x` (note `m2` re: `Sleep_GeomOnly_NoLex = 0.0974`) | **CONFIRMED** |
| **`FCS-6` Stateless `10K C_12`, `D11`, `SO(64)` & 3-Hop Loop** | Stateless per-query `from_bytes()` reset (`d440_probes.py:L1988`): `20/20` strictly monotonic, **`0/320` per-query violations** (`15/16` strictly higher at `0.80` vs `0.20` on Seed `44011`), `+106.44` ticks saved vs `AllOsc_DomFrac`; `D11` `20/20` monotonic; Non-Abelian `SO(64)` (`||[R0,R1]|| = 3.471`, `100.0%` full / `99.4%` `na_yout_only`) vs fair non-degenerate `Abelian_SchurR1_SO2` (`9.4%`, `||[R0,R1]|| = 3.75e-15`, `||R0-I|| = 4.519`, `||R1-R1*|| = 0.037`); Restored 3-Hop closed-loop (`95.8%` Hop-2, `79.2%` Hop-3) **genuinely holds even WITHOUT `lex_roles`** (live 18-episode ablation: `94.4%` Hop-2, `66.7%` Hop-3, Hops23 Lex `0.0678` vs `0.0043` `OpenLoop_NoLex`!), plus `20/20` zero-pickle `R3` mid-paragraph reboot (`0` traced `pickle` calls, `0.0` body diff) | **CONFIRMED** |

---

## 2. Blocker Findings (`0B`)

**None.** Unlike Stage S8 (`d439`, `2B`), no primary confirmatory rung in Stage S9 (`d440`) is refuted under live counterfactual testing. Every primary rung retains a statistically robust, mechanistically verified physical effect once scoped accurately for the 5 Major findings below.

---

## 3. Major Findings (`5M`)

### `M1` — Non-Geometric Bit-Packed Integer Trailer (`slot_lex_packed`, `slot_uni_packed`) Breaks `FoldCoreArchive` Gate 18 $O(D)$ Mind-to-Mind Equivariance

- **Citations:** `d440_body.py:L74-L86, L166-L305, L2533-L2559, L2733-L2738, L2974-L2999`; `d440_probes.py:L584-L591, L2391-L2395`; `REPORT.md:L17, L68, L157`.
- **Mechanistic Root Cause:**
  To eliminate `d439 M1`'s external `page_roles_by_id` side-dict, `S9ArchiveDock.fold_role_lex_page` (`d440_body.py:L2545-L2547`) appends a 5-row trailer `[z_S, z_R, z_O, lex_row, uni_row]` directly into `FoldCoreArchive`'s geometric `values` array `V_full`. Rows `-5..-3` (`z_S, z_R, z_O`) are genuine unit vectors in $\mathbb{R}^{64}$, **but rows `-2..-1` (`lex_row`, `uni_row`) are bit-packed 31-bit integer token-ID codes (`tid | (rid << 16) | (wq << 18) | (1 << 30)`) disguised as `float64` coordinates!**
  Because every vault round-trip test in `d440` (`d440_body.py:L2974`, `d440_probes.py:L584, L1188, L2391`) passes the **identity anchor matrix `I_D = np.eye(64)`**, the Procrustes transport matrix is $Q = I_{64}$ (`I @ v == v`), completely hiding the fact that `FoldCoreArchive`'s Gate 18 Mind-to-Mind transfer rotates ALL rows of `V_full` by $Q \in O(D)$!
- **Live Counterfactual Proof (`Seed 44011` `FCS-1` Archive, Haar Random $Q \in SO(64)$):**
  Exporting the `FCS-1` `FoldCoreArchive` with `anchors_A` (`128 x 64`) and importing into Mind B with rotated anchors `anchors_B = anchors_A @ Q_haar.T`:
  - Import Procrustes residual: `1.933e-14` (exact $SO(64)$ alignment)
  - Geometric role vector `z_S` equivariance: **`||z_S_B - Q @ z_S_A|| = 1.757e-15`** (exact!)
  - Bit-packed `slot_lex_packed` (`Vp_B[14]`):
    - Mind A counts `(S / R / O)`: **`3 / 9 / 36`** (`48` exact tokens)
    - Mind B counts `(S / R / O)`: **`3 / 1 / 2` (`exact match = False`)** — raw rotated floats `[+8.677e+08, -1.450e+08, -2.536e+09, +3.912e+08]` corrupt 100% of stored token IDs and **silently fabricate random hallucinated vocabulary IDs** whenever bit 30 happens to be set in a rotated positive float!
  - Bit-packed `slot_uni_packed` (`Vp_B[15]`):
    - Mind A: **`64` tokens** -> Mind B: **`15` corrupted/fabricated tokens (`exact match = False`)**!
- **Required Scoping / Future Fix:** Explicitly scope `Gate 17` (`fcs1_clean_native_vault_roundtrip_exact_all_seeds`) and `R3` vault parity to **same-basis (`Q = I_D`) single-mind persistence**. For true cross-mind $O(D)$ transfer, symbolic lexical/unigram payloads must be stored as an explicit rotation-invariant metadata side-channel in the portable vault format rather than inside Euclidean value rows.

---

### `M2` — `FCS-5` Asymmetric Sparse IDF-Cache Attribution (`93.8%` of WT-2 Lift) & `S11` (PTB Early `[0:24)`) Null Under Matched Controls

- **Citations:** `d440_probes.py:L1714-L1729, L1806-L1834, L2606-L2608, L2642-L2647`; `REPORT.md:L32, L48-L49, L95-L120`.
- **Mechanistic Root Cause:**
  In `FCS-5`, `LiveMind_ConfGated_FoldCore` adds **two** mechanisms on top of `Severed_Matched (EMA_0.78)`:
  1. **Confidence-gated 64D geometric vector tilt** (`v_comb = _unit_vec(vl + 0.65 * g_conf * y_mind_cur)`), AND
  2. **A confidence-gated sparse, content-filtered, IDF-weighted unigram cache** (`ep_mix_weight = 0.028 * g_conf`, mixing `ep_unigram_probs` unpacked from the cold page's `uni_bag`).
  Meanwhile, `Severed_Matched (EMA_0.78)` receives **ZERO unigram cache**, and `Severed_Matched_GeomCacheMix` (`Sev_GCM`) receives ONLY an **unweighted** `UnigramCache_999` (where high-frequency function words/punctuation consume most of the `0.08` mass).
- **Live Counterfactual Decomposition (`n = 20` Fresh Seeds WT-2 `L = 10` & `n = 10` Seeds `44011..44020` PTB `L = 10`):**

| Arm / Contrast (`L = 10`) | WT-2 Early `[0:24)` (`n=20` / `n=10*`) | WT-2 Full `[0:128)` | PTB Early `[0:24)` (`n=10`) | PTB Full `[0:128)` |
|---|---:|---:|---:|---:|
| `Sev_078` (`Severed_Matched`) | `5.6440` (`5.6326*`) | `5.6139` (`5.5999*`) | `5.2078` | `5.2285` |
| `Sev_EMA_085` (best tuned EMA in `{0.50..0.95}`) | `5.6325*` (`+0.00017` NS) | `5.5948*` | `5.2075` (`+0.00030` NS) | `5.2258` |
| **`LM_GeomOnly`** (`lam_ep = 0.0`, pure 64D `FoldCore`) | **`5.6410`** (**`+0.00293`**, `20/0`, `p=1.91e-6`) | **`5.6095`** (**`+0.00443`**, `20/0`) | `5.2074` (`+0.00039`, `6/4`, **NS `p=0.557`**) | `5.2278` (`+0.00070`, `10/0`) |
| `LM_UniBagOnly` (`w_mind = 0.0`, `EMA_0.78 + uni_bag`) | `5.5767*` (`+0.05588*`, `10/0`) | `5.5298*` | `5.2031` (`+0.00476`, `8/2`, `p=0.106`) | `5.2074` |
| **`LM_Full`** (`LiveMind_ConfGated_FoldCore`) | **`5.5965`** (`5.5752*`) | **`5.5384`** (`5.5282*`) | `5.2028` (`+0.00500`, `8/2`) | `5.2071` |
| `DirectCos_PageCache_Full` (non-oscillator cosine top-1) | `5.5777*` (worse than `LM_Full` `5.5752*`) | `5.5306*` | `5.2052` (worse than `LM_Full` `5.2028`) | `5.2090` |
| **`Sev_FullHistIDFCache_028`** (ZERO archive, `0.028` IDF cache) | **`5.5310*`** (**BEATS `LM_Full` by `+0.0442`!**) | **`5.4741*`** | **`5.1677`** (**BEATS `LM_Full` by `+0.0351`!**) | `5.1741` |
| `Sev_GCM` (`0.92 * Sev_078 + 0.08 * c999`) | **`5.5556`** (**BEATS `LM_Full` by `+0.0409`!**) | `5.4821` | **`5.1645`** (**BEATS `LM_Full` by `+0.0383`!**) | `5.1602` |
| `LM_GCM_Full` | **`5.5232`** (`+0.0324` vs `Sev_GCM`, `20/0`) | `5.4388` | `5.1609` (`+0.0036` vs `Sev_GCM`, `p=0.232`) | `5.1485` |
| `Sev_IDFCache999_008+028` (decaying IDF + `c999`) | `5.5494` (`LM_GCM` wins `+0.0262`, `20/0`) | `5.4663` | `5.1684` (`LM_GCM` wins `+0.00745`, `p=0.049`) | `5.1572` |
| `Sev_IDFCache100_008+028` (undecayed IDF + `c999`) | `5.5192` (`LM_GCM` `-0.00401`, `8/12`, **NS**) | `5.4470` (`LM_GCM` `+0.00815`, `17/3`) | `5.1545` (`LM_GCM` `-0.00645`, `4/6`, **NS**) | `5.1528` (`+0.00434`, `9/1`) |
| **`LM+IDFCache100` vs `Sev+IDFCache100`** (matched global IDF cache!) | **`5.5137` vs `5.5283`** (**`+0.01461`**, `20/0`, `p=1.91e-6`) | **`5.4403` vs `5.4613`** (**`+0.02099`**, `20/0`) | `5.1711` vs `5.1710` (**`-0.00011`**, `5/5`, **NULL `p=1.000`**) | `5.1678` vs `5.1733` (`+0.00556`, `10/0`) |

*\*Asterisked WT-2 values are from the 10-seed (`44011..44020`) sweep; un-asterisked WT-2 values are exact full `n = 20` (`44011..44030`).*

- **Key Diagnostic Receipts:**
  1. **What IS genuinely confirmed (curing `d439 B1` on WT-2):** During Early `[0:24)` (strictly before any Part-2 page is archived, since `p2_start = 2392` and the next flush is at `t = 2432`), when the confidence gate fires (`44.2%` on WT-2, `23.9%` on PTB), **`76.8%` (`285/371`) on WT-2 and `70.6%` (`142/201`) on PTB are genuine non-local Part-1 page hits across 10 distractors (`2,200` tokens)**. Pure 64D geometric `FoldCoreArchive` (`LM_GeomOnly`, ZERO `uni_bag`!) beats `Severed_Matched` **`20/0/0` (`+0.00293` Early24, `+0.00443` Full128, `p = 1.91e-6`)**; matched-IDF-cache `LM+IDFCache100` beats `Sev+IDFCache100` **`20/0/0` (`+0.01461` Early24, `+0.02099` Full128, `p = 1.91e-6`)**; `EMA_0.78` is genuinely near-optimal across `decay in [0.50, 0.95]`; and `FoldCoreArchive` beats non-oscillator `DirectCos_PageCache_Full`.
  2. **What MUST be scoped / retracted:** **93.8%** (`+0.0445 / +0.0475`) of headline `FCS-5` (and **95.9%** of `S10`) comes from adding the sparse IDF unigram cache (`lam_ep = 0.028`) to `LiveMind` while omitting it from `Severed_Matched`; a zero-archive global IDF cache (`Sev_FullHistIDFCache_028`) beats `LM_Full` outright on both corpora; and **Secondary `S11` (PTB 6th-Look `L = 10` Early `[0:24)`) is completely confounded by the asymmetric IDF cache** (pure geometry `+0.00039` NS; matched-IDF-cache `-0.00011` exact null; marginal FoldCore lift on PTB appears only over Full `[0:128)`, `+0.00556`, `10/0`).

---

### `M3` — `FCS-3` Tautological Question-Validity Gate (`Gate 20`: `99.2%`) Masks Severe Question Ungrammaticality (`PPL = 252.4`, Hard-Banned Main Verbs) & Unread-Question Teacher Oracle

- **Citations:** `d440_voice.py:L1677-L1691, L2523-L2526, L3009-L3044`; `d440_probes.py:L1103-L1163, L1301-L1325`; `SPEECH_GALLERY.md:L72-L110, L256-L294`; `REPORT.md:L77-L83, L160`.
- **Mechanistic Root Cause & Live Probe Receipts (`30` partial queries across Seeds `44011..44015`):**
  1. **Hard-Banned Main Verbs in Missing-Object Questions:** In `ClauseChargeGauge.transition` (`d440_voice.py:L1686-L1687`), for `target_role != "subject"` (missing Object), **EVERY finite or main predicate after token 1 (`Wh + Aux`) is explicitly rejected (`if is_fin_aux or is_main_pred: return False, state`)**! It is therefore structurally impossible to generate grammatical English modal/do-support questions like *"What did the war office order?"* or *"What would the rebels receive?"*.
  2. **Severe Question Ungrammaticality Masked by a Tautological Auditor:**
     - Live 5-seed audit (`30` partial queries):
       - `audit_interrogative_question` valid rate: **`30/30` (`100.0%`)** (`99.2%` across all 20 seeds; fallback template `["what","is","this","known","for","?"]` triggered `0/30` — confirmed genuinely non-templated).
       - **Question `MKN-5 NLL = 5.531` (`PPL = 252.4`!!)** — `26.5x` worse perplexity than `Blurred64D` declarative prose (`9.5`)!
       - **Modal / `do`-support without ANY main verb:** **`3/30` (`10.0%`)** (e.g., verbatim `SPEECH_GALLERY.md:L84`: `> Who would office of the war of 1812?`).
       - **Stranded preposition endings:** **`4/30` (`13.3%`)** (e.g., verbatim `L278`: `> What had been croatia and the city of?`).
       - Verbatim gallery inspection reveals nearly every `ASK` output is broken or garbled English yet scored `Valid Question = True`:
         - `> Which were many of rebels they estimated at?` (`SPEECH_GALLERY.md:L74`)
         - `> Who would office of the war of 1812?` (`L84`)
         - `> What is now you know?` (`L94` — passes `grounded_entity_hit` ONLY because `"you"` leaks past `CLOSED_CLASS_FUNCTION_WORDS`, see `m1`!)
         - `> What is now masses of the song?` (`L258`)
         - `> Which is larger than life of the most important?` (`L268`)
         - `> What had been croatia and the city of?` (`L278`)
         - `> Which requires studio album metal band?` (`L288`)
         - Live Seed `44012` unprinted samples: `> What is used as a largely campbell?`, `> Which began halted due to financial difficulties?`
     - **Why `Gate 20` (`curiosity_grammar_check`, docstring `"ZERO tautology!"`) reports `99.2%`:** `audit_interrogative_question` (`d440_voice.py:L3024-L3044`) checks only `len >= 5`, `low[0] in WH`, `low[-1] == "?"`, `low[-2] not in BAD_QUESTION_END` (which explicitly allows stranded `"of"`/`"at"`), `ids[1] in inv_q_aux_ids` (hard-enforced by `compose_question:L2526`), `no_splice` (hard-enforced by banning all second verbs), and `>= 1` overlapping token with `known_content_words`. It is structurally tautological with `ClauseChargeGauge`'s own constraints.
  3. **Unread-Question Teacher Oracle:** In Turn 2 (`d440_probes.py:L1304-L1307`), the teacher does NOT parse or respond to what the question actually asked; whenever `q_aud["valid_question"]` is True (even for `"What is now you know?"`), the harness unconditionally supplies the full ground-truth clause `cl["clause_toks"]` to the `EAR`.
- **Crucial Mitigating Live Verification (What IS Genuinely Confirmed in `FCS-3`!):**
  1. **Physical OOD Silence Is NOT an Artifact of the `cos <= 0.58` Pre-Filter (`d440_probes.py:L1115`):**
     Live 5-seed stress tests on the exact same `dock_cur`:
     - Filtered OOD (`cos <= 0.58`): **`100.0%` ABSTAIN** (`0.0%` hallucination)
     - **Unfiltered random unseen OOD (no `<= 0.58` filter):** **`100.0%` ABSTAIN** (`0.0%` hallucination; `max_cos = 0.438`, `3.3% > 0.62` still physically rejected by `body_cur`'s `static_h_bar = 0.78`!)
     - **Same-Article Near-OOD (different unstored clause from the SAME Wikipedia article!):** **`100.0%` ABSTAIN** (`0.0%` hallucination; `max_cos = 0.472`, `5.2% > 0.62` still rejected by `h_bar = 0.78`!)
     - **Noisy In-Distribution Queries:** At `15°` (`cos = 0.966`) and `25°` (`cos = 0.906`): **`100.0%` Complete -> `ASSERT` AND `100.0%` Partial -> `ASK`**! (At `35°`, `cos = 0.819`, it cleanly abstains near the `0.78` familiarity boundary.)
  2. **Closed-Loop `EAR` Answer Learning Works Without External `q_cue` Copying:** Replacing `q_cue` at `d440_probes.py:L1323` with a key derived strictly from the `EAR`-parsed teacher answer (`ear(s_a + r_a)` / `ear(r_a + o_a)`) still achieves **`30/30` (`100.0%`) `ASK -> ASSERT` flip** (via hot-tier override: `30/30` Turn 3 reads hit `source = "hot"`).
  3. **Epistemic Utility Dominance Survives Neutral Abstention Reward:** Even setting OOD `ABSTAIN` reward from `+1.0` to `0.0`, `CuriousVoluntaryGate` (`~+0.3258`) still strongly outperforms `AlwaysAbstain` (`0.0000`) and `AlwaysAssert` (`-0.4964`).

---

### `M4` — `FCS-1` & `FCS-3` "True Factuality" Overclaim: `2.55x` Fluency Collapse (`PPL 9.5 -> 24.3`), `6.8x` Asymmetric Hankel Relaxation, & Propositional Falsehoods Scoring High `ER-F1`

- **Citations:** `d440_voice.py:L1960-L1992, L2210, L2300-L2305, L2870-L2918`; `d440_probes.py:L674-L725`; `SPEECH_GALLERY.md:L11, L19, L27, L35, L88, L108, L211, L272, L282`; `REPORT.md:L1, L56-L65`.
- **Live Counterfactual Ablation (`24` queries across Seeds `44011..44013`) & Ground-Truth Inspection:**

| `FCS-1` Ablation Arm (`24` queries) | `Factual ER-F1` | `Lex TF-IDF` | `MKN-5 NLL` (`PPL`) | `Indep. Splices` |
|---|---:|---:|---:|---:|
| `A0_Full_LiveMind` (`y_out + V_role + U_mind + lex_roles`) | **`0.1272`** | `0.2206` | `3.125` (`22.8`) | `0.0139` |
| `A1_LexOnly_ZeroBodyGeom` (`y_out=0, V_role=0, U_mind=0`, keep `lex_roles`) | `0.0942` | `0.1533` | `2.686` (`14.7`) | `0.0139` |
| `A2_RandBodyGeom_KeepLex` (random unit `y_out` & `V_role`, keep `lex_roles`) | `0.0885` | `0.1570` | `2.719` (`15.2`) | `0.0139` |
| `A3_Blurred64D_NoLex` (`d439`-style 64D vectors only, `lex_roles=None`) | `0.0576` | `0.0961` | **`2.218` (`9.2`)** | `0.0139` |
| `A4_LexOnly_NoHankelRelax` (`A1` without `compose_sentence` `lex_roles` relaxation) | `0.0982` | `0.1610` | `2.744` (`15.6`) | `0.0278` |
| `A5_ShuffledOscK_CorruptBody` (oscillator lights up the other unfolded page) | **`0.0040`** | `0.0119` | `3.090` (`22.0`) | `0.0139` |

- **Two-Sided Forensic Conclusions:**
  1. **Genuine Oscillator & Body Geometry Contribution Confirmed (`d439 M1` cured):** `A5` collapses to `0.0040` (proving the C0 oscillator dynamics genuinely select the unfolded page), and adding the 64D body readout (`y_out + V_role + U_mind`) on top of `lex_roles` (`A1 -> A0`) genuinely adds **`+0.0330` ER-F1 (`+35%`)** and **`+0.0673` Lex TF-IDF** (so both 64D body geometry and lossless `lex_roles` contribute roughly `50/50`).
  2. **Major Fluency Trade-Off, Asymmetric Gating, & Semantic Mislabeling:**
     - Across all `n = 20` seeds, `FactualUnfold_LiveMind` degrades fluency by **`+0.910` nats (`MKN-5 PPL 9.53 -> 24.27`, `2.55x` worse)** vs `Blurred64D_d439_Style` (`REPORT.md:L60-L61`), driven by stacking up to `+6.35` log-odds lexical boosts (`lex_role_boost = 4.40`, `lex_ep_boost = 1.95`) AND **asymmetrically relaxing syntax gating ONLY for unfolded tokens** (`d440_voice.py:L2210` bypasses `hk_min`, and `L2301-L2302` applies `gate_g = 0.68` vs `ungram_damp = 0.10` — a `6.8x` weaker ungrammaticality penalty!).
     - **`compute_factual_er_f1` (`d440_voice.py:L2870-L2918`) is purely bag-of-words IDF unigram overlap**, NOT propositional factuality. Comparing `SPEECH_GALLERY.md` verbatim against the ground-truth held-out Wikipedia articles exposes severe **factual hallucinations and literal negations scoring high `ER-F1`**:
       - **Art #16** (GT: *"Clayton Edward Kershaw (born March 19, 1988) is an American professional baseball pitcher for the Los Angeles Dodgers..."* — alive!):
         `> Edward had died in the league baseball draft dodgers, pitching a scoreless innings.` (`SPEECH_GALLERY.md:L19`, **ER-F1 = `0.3259`!**)
       - **Art #48** (GT: *"The Zrinski Battalion... established in Kumrovec on 18 May 1991, during the Croatian War of Independence."*):
         `> The battalion was a member of the croatian independence in 1947.` (`L35`, wrong year by 44 years, **ER-F1 = `0.2830`!**)
       - **Art #4** (GT: football coach Richard Gale "Dick" Sheridan):
         `> Gale warnings were issued by the michigan state highway department... Gale force winds were reported...` (`L211`, lexical homograph hallucination, **ER-F1 = `0.1129`!**)
       - **Art #22** (GT: Ricardo Arjona's *Independiente*): broken syntax `> The thirteenth spanish language was released album chart... A week after the release of his was the first songs chart.` (`L11`)
       - **`FCS-3` Turn 3 Art #13** (GT: *"The larger the temperature difference is, the stronger the tropical cyclone."*):
         `> The temperature and pressure of at least two is not a tropical cyclone.` (`L272`, **literal negation**, **Missing-Slot F1 = `0.5333`!**)
       - **`FCS-3` Turn 3 Art #48** (GT: *"In the beginning of 1991, Croatia had no regular army."*):
         `> Croatia was first regular season, the army corps of engineers.` (`L282`, **factual inversion**, **Missing-Slot F1 = `0.4034`!**)

---

### `M5` — `FCS-2` Averaged (`98.3%`) vs. Strict 4-Slot (`73.3%`) Accuracy, Role-Tagged Word-Bag Dominance over Pure Module-31 (`16.7% / 0.0%`), & `7.5%` `Det + Verb` Ungrammaticality

- **Citations:** `d440_probes.py:L941-L1026`; `d440_voice.py:L1752`; `SPEECH_GALLERY.md:L43-L68, L227-L252`; `REPORT.md:L29, L70-L75`.
- **Live Counterfactual Ablation (`60` pairs = `120` sentences across Seeds `44011..44015`):**

| `FCS-2` Ablation Arm (`60` pairs / `120` sents) | Averaged Both-Slot Acc (Reported Metric) | **Strict 4-Slot Acc** (`m_sA>0 & m_oA>0 & m_sB>0 & m_oB>0`) | `S_mar` | `O_mar` | `MKN-5 NLL` | `Det + Verb` Glitches |
|---|---:|---:|---:|---:|---:|---:|
| **`B0_Full_RoleBound`** (`V_role + lex_roles`) | **`98.3%`** | **`73.3%`** (`44/60`) | `+0.4286` | `+0.4752` | `3.052` | **`9/120` (`7.5%`)** |
| `B1_PureModule31_NoLex` (`V_role` ONLY, `lex_roles=None`) | **`16.7%`** | **`0.0%`** (`0/60`) | `+0.0735` | `+0.0699` | `1.984` | `1/120` (`0.8%`) |
| `B2_PureLexDict_NoModule31` (`lex_roles` ONLY, `V_role=0`) | **`81.7%`** | **`21.7%`** (`13/60`) | `+0.2718` | `+0.2221` | `2.422` | `3/120` (`2.5%`) |
| `B3_NoGlobalRoleAlign` (`gamma_role = 0.0`) | `95.0%` | `41.7%` (`25/60`) | `+0.3897` | `+0.3252` | `2.803` | `8/120` (`6.7%`) |
| `B4_FlatBag_Lossless` | `0.0%` | `0.0%` | `+0.0000` | `+0.0000` | `2.813` | `10/120` (`8.3%`) |

- **Three Required Scoping Disclosures:**
  1. **Averaged vs. Strict 4-Slot Metric:** `_score_pair` (`d440_probes.py:L1018-L1020`) averages margins across `(S, R, O)` and `(O, R, S)`. Consequently, a pair passes as `Both-Slot Pass = True` even when one direction completely fails its Subject slot and emits boilerplate — e.g., `SPEECH_GALLERY.md:L61-L65` (Seed `44011` Pair #2, Subject `"once ezra"`): `(S, R, O)` outputs `> The song was written and directed by jack and jill came in the united states.` (zero mention of `ezra`, Subject = `"the song"`!), yet passes because `(O, R, S)` gets `+0.5732` on Subject `"jack"` (`avg = +0.2866 > 0`)! True **Strict 4-Slot Accuracy** is **`73.3%`** (`44/60`), NOT `98.75%`.
  2. **Role-Tagged Word-Bag Attribution & Genuine Synergy:** Pure 64D Module 31 `V_role` without the bit-packed role-tagged word bag (`B1`) achieves only `16.7%` averaged / **`0.0%` Strict 4-Slot**, whereas `B2` (`lex_roles` alone with `V_role = 0`) achieves `81.7%` averaged / `21.7%` Strict 4-Slot. Crucially, combining both (`B0`) produces a massive **`+51.6 pp` synergy jump in Strict 4-Slot accuracy (`21.7% -> 73.3%`)** and remains strong (`95.0%` averaged) even with `gamma_role_phase_align = 0.0` (`B3`), proving `d439 B2` is genuinely cured — but the mechanism must be framed honestly as a **Module-31 + role-tagged lexical-bag hybrid**, not pure 64D tensor binding alone.
  3. **`Det + Finite-Verb` Grammatical Defect & Residual Openers:** `9/120` (`7.5%`) of `RoleBound` sentences contain a `Det + Verb` glitch (e.g., `SPEECH_GALLERY.md:L45` `"the failed to qualify"`, `L47` `"of the failed to reach"`, `L240` `"the weakened to a tropical storm"`) because `ClauseChargeGauge.transition` (`d440_voice.py:L1752`) blocks `det -> det/coord/subord/prep` but omits `fin_aux_ids | unsupervised_predicate_ids`. Top 3-word openers are `"as a result"` (`10/120 = 8.3%`), `"according to the"` (`6/120 = 5.0%`), and `"the episode was"` (`5/120 = 4.2%`); `"it was not until..."` is cleanly `0/120` (`0.0%`) and non-empty Subject rate is `100.0%`.

---

## 4. Minor Findings (`4m`)

1. **`m1` — Pronoun Leak in `CLOSED_CLASS_FUNCTION_WORDS` (`d440_voice.py:L93, L137-L148`):**
   `SUBJECT_PRONOUNS` omits object/2nd-person pronouns, leaving **`['you', 'him', 'them']`** with `is_lex_content_word(w) == True` (alongside function-like high-frequency tokens `'now'`, `'many'`, `'all'`, `'out'`). This directly causes `"What is now you know?"` (`SPEECH_GALLERY.md:L94`) to pass `audit_interrogative_question`'s `grounded_entity_hit` solely on `"you"`.
2. **`m2` — `FCS-4` Spoken F1 Reliance on Lossless `slot_lex_packed` (`d440_probes.py:L1500-L1520`):**
   Live 3-seed ablation (`36` Day 1–3 queries): `Sleep_FoldCore_Mind` gets `0.4687` Days 1–3 F1 (beating `StayAwake = 0.1318` and `Oracle_FIFO_24 = 0.1121` by `>4x`, with `97.2%` Day 1–3 vector recall `cos > 0.85` and `0.0` `I_outer` drift), whereas **`Sleep_GeomOnly_NoLex` (64D vectors only, `lex_roles = None`) gets `0.0974`**. Disclose clearly that cold-tier memory retention is geometric (`97.2%` vector recall), while high spoken F1 (`0.4769`) requires unfolding `slot_lex_packed`.
3. **`m3` — `FCS-6` Minor `Scrambled_Ear_Null` Asymmetry (`d440_probes.py:L2443-L2446`) & `ptb.test.txt` 6th Sequential Look:**
   In `_eval_fcs6_restored_3hop_closed_loop`, `ClosedLoop_3Hop` and `OpenLoop_Pauli` (`S14`) are strictly matched (`lex_role_boost=5.0, lex_ep_boost=2.3`, `lex_roles`, `role_dirs`), whereas non-primary `Scrambled_Ear_Null` uses default `4.40 / 1.95` and omits `lex_roles` / `role_dirs` in `compose_sentence`. Also `ptb.test.txt` is now on its **6th sequential confirmatory look** (transparently disclosed in `REPORT.md:L16, L110-L118`).
4. **`m4` — `FCS-3` `AlwaysAssert` OOD Behavior & Utility Weighting (`d440_probes.py:L1194, L1256, L1365-L1370`):**
   Because `arc_aa` inherits `familiarity_energy_floor = 0.62`, `AlwaysAssert` receives `radar_abstained` (`y_out = 0`) on OOD queries and therefore outputs the identical `Severed_Null` fallback sentence (`"The song was performed at the age of the person in the world."`) on every OOD test, rather than retrieving a nearest-neighbor memory. In addition, `epistemic_utility` awards `+1.0` for OOD `ABSTAIN` (double a complete factual assertion `~0.50`) and `0.0` cost for `ASK`. (As verified in `M3`, `CuriousVoluntaryGate` still wins strongly even if OOD `ABSTAIN` is scored `0.0`.)

---

## 5. Complete 35-Gate Integrity Audit

- **33 / 35 gates are genuinely non-tautological and PASS** (`Gates 1–16, 18–19, 21–35`), cleanly fixing `d439`'s failed `Gate 25` (`stateless C_12` now `20/20`, `0/320` violations) and `m1`/`m3` causality/norm caveats.
- **1 / 35 gate has a scope caveat (`Gate 17`, `fcs1_clean_native_vault_roundtrip_exact_all_seeds`):** Genuinely verifies bit-exact single-mind (`Q = I_D`) vault round-trip INCLUDING `V_role` and `slot_lex_packed`, **but** does NOT test non-identity $O(D)$ cross-mind transfer where `slot_lex_packed`/`slot_uni_packed` fail (`M1`).
- **1 / 35 gate is structurally tautological (`Gate 20`, `fcs3_question_validity_rate_ge >= 0.85`, observed `99.2%`):** `audit_interrogative_question` mirrors `ClauseChargeGauge`'s own hard slot rules and passes `100%` of 5-seed questions despite `MKN-5 PPL = 252.4` and `10.0%` verbless modal fragments (`M3`).

---

## 6. Recommended Path Forward (Read-Only `REPORT_ADDENDUM.md` — Preserves `43/43` Lock!)

Because **`0` Blockers** exist and all 6 Primary Rungs survive adversarial counterfactual probing:
1. **For Immediate Scoped Merge (Zero Code Edits, `43/43` Lock Intact):** Add a read-only `REPORT_ADDENDUM.md` recording:
   - The `M1` $O(D)$ non-identity vault scope boundary (`Q = I_D` single-mind exactness vs. $Q \neq I_D$ integer-row non-equivariance);
   - The `M2` full-`n=20` WT-2 & `n=10` PTB `FCS-5` decomposition (`LM_GeomOnly = +0.00293` `20/0`, `LM+IDFCache100 vs Sev+IDFCache100 = +0.01461` `20/0` on WT-2; **retract/scope `S11` PTB Early `[0:24)` as cache-confounded null**);
   - The `M3` scoping of `FCS-3` (downgrading `Gate 20` / "grammatical wh-questions" due to `PPL = 252.4`, hard-banned main verbs, and unread-question teacher, while highlighting the genuinely strong unfiltered + same-article near-OOD `100%` silence and derived-key `EAR` closed-loop learning);
   - The `M4` reframing of `FCS-1` from "True Factual Speech" to **IDF lexical/entity-token grounding via lossless unfold** with explicit `2.55x` PPL (`9.5 -> 24.3`) and propositional-error disclosure;
   - The `M5` disclosure of `FCS-2` Strict 4-Slot accuracy (`73.3%`), Module-31 + LexDict synergy (`0.0% / 21.7% -> 73.3%`), and `7.5%` `Det + Verb` glitches.
2. **For Stage S10 (`d441`) Engineering Backlog:**
   - Move `slot_lex_packed`/`slot_uni_packed` into an explicit $O(D)$-invariant vault metadata record (fixing `M1`);
   - Allow a single bare-infinitive/participle main verb after `Wh + Aux + Subject` in `ClauseChargeGauge` interrogative mode and audit questions with a non-tautological fluency + verb-completeness + question-responsive teacher check (fixing `M3`);
   - Add `fin_aux_ids | unsupervised_predicate_ids` to forbidden post-determiner tokens in `ClauseChargeGauge:L1752`, add `you/him/them` to `CLOSED_CLASS_FUNCTION_WORDS`, and report Strict 4-Slot Swap Accuracy + propositional relation precision alongside `ER-F1` (fixing `M4`, `M5`, `m1`).
