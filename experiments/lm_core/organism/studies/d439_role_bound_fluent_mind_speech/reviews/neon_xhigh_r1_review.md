# Stage S8 (`d439_role_bound_fluent_mind_speech`) — Cold-Start Live-Probing Adversarial Referee Review (`Neon xhigh`, Round 1)

- **Target Worktree (Read-Only):** `/Users/parzival/workspace/oneirocom/project89/wt-d439-role-bound-speech` (`exp/d439-role-bound-fluent-speech`)
- **Commits Audited:** Commit 1 Pre-Fresh Lock `50668627d` -> Commit 2 Sealed Fresh `f1b6c3f20`
- **Headline Verdict:** **`MAJOR_ISSUES`** — **`2B / 4M / 3m`** (`2` Blockers, `4` Majors, `3` Minors)
- **Mergeability Ruling:**
  - **NOT mergeable as-is** (`REPORT.md` claims `6/6` Primary Holm and `14/14` Secondary BH-FDR while two primary rungs — `RBS-5` and `RBS-1` — suffer severe confirmatory confounds proved live below, and Gate 26 failed `18/20`).
  - **Path A — Scoped Merge via Read-Only `REPORT_ADDENDUM.md` (No Code Changes, `43/43` Lock Preserved):** Mergeable **ONLY** if a superseding `REPORT_ADDENDUM.md` backed by full-`n=20` read-only R2 diagnostics (`D1_R2..D5_R2` specified in Section 6) **explicitly downgrades/retracts** `RBS-1` (prose-level role-bound swap speech unconfirmed; only body-level Module 31 tensor binding confirmed) and `RBS-5` (`RBS-5B` `L=10` non-local archive PPL gain refuted vs matched `Severed_Matched` `EMA_0.78`; `RBS-5A` continuous-stream oscillator PPL gain refuted vs `Direct_DocEMA` & `Direct_DocEMA_GeomCacheMix`), documents `M1..M4`, and scopes Stage S8 confirmation honestly to its **4 genuinely confirmed rungs** (`RBS-2` scoped minus side-dict/splice-tautology caveats, `RBS-3` learned `SO(64)` vs fair Schur-`SO(2)`, `RBS-4` 3-hop closed-loop vs fair `OpenLoop_Pauli` + zero-pickle `R3` reboot, and `RBS-6` `M=10,240` `C_12` halting `20/20` stateless + `D11` per-sector stride `20/20`).
  - **Path B — Recommended for Genuine Stage S8 Role-Bound Speech & Episodic Return:** Clean code fix (`d439b` / `d440` with fresh disjoint seeds + new `PREREG_LOCK.json`) implementing the 4 surgical fixes in Section 7.

---

## 1. Executive Receipt: What Passed Cleanly (Zero Custody / Purity / Stats Defects!)

All cryptographic custody, AST purity, and statistical integrity checks passed with **zero defects**, cleanly curing `d438`'s `B1`, `B2`, `M2`, `M3`, `m1`, and `m3`:

| Audit Axis | Independent Verification Receipt | Status |
|---|---|---|
| **Git Commit Custody (`50668627d..f1b6c3f20`)** | Strictly 5 additive files (`REPORT.md`, `SPEECH_GALLERY.md`, `artifacts/py_pyo_parity.json`, `audit_extract.json`, `results_d439.json`); `0` locked files touched | **CLEAN** |
| **Pre-Fresh Cryptographic Lock (`--verify-lock`)** | `verified = True` (`43/43` SHA-256 matched, incl. `clr_runtime/__init__.py`); `fresh_files_present_at_lock = []`; `test_parsed_at_lock = {wt2: False, ptb: False}` | **CLEAN** |
| **Pure-Physics AST Audit (all 34 executed `.py`)** | `0` bare `ast.Assert`; `0` `scipy`/ML/autograd/NLP/`pickle` imports; **LITERAL `0` `argmax`/`argmin`/`argsort`/`partition`/`sort`/disguised-max/manual-ranking loops in `d439_body.py`** (all 45 `max`/`min` calls verified purely scalar/diagnostic); **`0` `source_6grams` peeking anywhere** | **CLEAN** |
| **Exact `2^20` DP Wilcoxon + Holm + BH-FDR** | Independently recomputed all 6 Primary Holm & all 14 Secondary BH-FDR p-values from raw per-seed arrays in `results_d439.json`: **`0.000e+00` max error** on `mean`, `raw_p`, `holm_adj_p`, and `bh_q` | **CLEAN** |
| **Determinism & Non-Interference** | Bit-exact `python3 == python3 -O` (`sha256 = ac23f4eb...`); `20/20` clean GoC tap (`sha_tap == sha_notap`, `0.0` body diff); `20/20` zero-pickle `R3` mid-paragraph reboot (`0` `sys.setprofile` pickle calls, `0.0` body diff, exact string match); `body_reset_keep_gauge_outer_drift_zero` genuinely tests non-empty `outer_mask` (`n_outer: 4 -> 4`, `n_fast: 3 -> 0`, `0.0` outer & wire drift) | **CLEAN** |
| **`RBS-3` Non-Abelian Learned `SO(64)`** | Genuinely learned from 256 noisy transitions via polar `SO(64)` Procrustes (`||R0-R0*|| = 0.359`, `||R1-R1*|| = 0.368`, `||[R0,R1]|| = 3.478`); `100.0%` Pure-Lex TF-IDF accuracy (`20/20` seeds) for BOTH `full_nonabelian_learned` AND `na_yout_only` vs fair non-degenerate exact commuting `Abelian_SchurR1_SO2` (`2.5%`, `||[R0,R1]|| = 4.00e-15`, `||R0-I|| = 4.057`, `||R1-I|| = 3.462`, `||R1-R1*|| = 0.042`) and `Abelian_BFrame_SO2` (`7.5%`, `||[R0,R1]|| = 3.78e-15`) | **CONFIRMED** |
| **`RBS-4` 3-Hop Closed-Loop + `R3` Reboot** | Fair Pauli-enabled `OpenLoop_Pauli` comparator (`20/0/0`, `+0.0470` Pure-Lex TF-IDF), beats `Scrambled_Ear_Null` (`18/0/2`, `+0.0362`), `20/20` exact `R3` reboot (`0` pickle calls); note `M4` bandwidth drop vs `d438` | **CONFIRMED (w/ M4)** |
| **`RBS-6` `M = 10,240` `C_12` + `D11` Stride** | `100.00%` 1-lit recall across all 4 `M = 10,240` regimes (`1,280/1,280` queries), `+105.72` ticks saved (`2.42x` speedup vs `AllOsc_DomFrac`); `D11` Per-Sector Stride `20/20` monotonic (`t0=0.0417 -> tmid=0.1938 -> tend=0.9354` vs `GlobalBug = 0.0417` flat); `C_12` is genuinely `O(M)` quiet-bath invariant & non-tautological (`20/20` stateless, `0/320` violations — Gate 26 failed only due to `M2` harness bug!) | **CONFIRMED (w/ M2)** |

---

## 2. Blocker Findings (`2B`)

### `B1` — `RBS-5` Primary Contrast Confound: `L = 10` Non-Local Episodic PPL Gain Is Refuted vs Matched Zero-Archive `Severed_Matched` (`EMA_0.78`), and Continuous-Stream `RBS-5A` Loses to `Direct_DocEMA` on Every Metric

- **Citations:** `d439_probes.py:L1597-L1672` (`RBS-5A`), `d439_probes.py:L1808-L1850` (`RBS-5B`), `d439_probes.py:L2228-L2230` (Primary `RBS-5`), `L2261-L2272` (`S9..S12`), `REPORT.md:L32, L47-L50, L101-L120`.
- **Mechanistic Root Cause:**
  In `RBS-5B` (`d439_probes.py:L1810-L1846`), `LiveMind_FoldCore` computes:
  ```python
  local_ctx = 0.78 * local_ctx + w_t * Z[tid]             # half-life ~2.8 tokens!
  v_comb = _unit_vec(0.48 * vl + 0.52 * y_mind_cur)       # 48% fast local EMA + 52% FoldCoreArchive
  ```
  while the pre-registered Primary contrast (`RBS-5`) and Secondary contrast (`S9`) compare `LiveMind_FoldCore` ONLY against **`Direct_DocEMA_Slow` (`decay = 0.998`, half-life `346` tokens)**, which is completely drowned by `L = 10` intervening distractors (`2,200` tokens: `-0.0013` on WT-2, `+0.0011` on PTB).
  Crucially, **`Severed_Matched`** (`vl = _unit_vec(local_ctx)` — literally **pure zero-archive, zero-oscillator `EMA_0.78`**) is ALREADY computed in `results_d439.json`!
- **Full `n = 20` Evidence From `results_d439.json` (`LiveMind_FoldCore - Severed_Matched`):**

| Corpus & Lag `L` | `LiveMind_FoldCore` (Full / Ret48) | `Severed_Matched` (Full / Ret48) | Archive Marginal Lift `LM - Sev` (Full) | W/T/L & Exact Wilcoxon `p` (Full) | Archive Marginal Lift `LM - Sev` (Ret48) | W/T/L & Exact Wilcoxon `p` (Ret48) |
|---|---:|---:|---:|---:|---:|---:|
| **WT-2 `L = 1`** | `+0.0532` / `+0.0498` | `+0.0447` / `+0.0393` | **`+0.0086 ± 0.0053`** | `20/0/0`, `1.91e-06` | **`+0.0105 ± 0.0071`** | `19/0/1`, `9.54e-06` |
| **WT-2 `L = 3`** | `+0.0492` / `+0.0461` | `+0.0454` / `+0.0412` | `+0.0038 ± 0.0051` | `13/0/7`, `6.39e-03` | `+0.0049 ± 0.0077` | `15/0/5`, `1.07e-02` |
| **WT-2 `L = 6`** | `+0.0512` / `+0.0494` | `+0.0496` / `+0.0461` | `+0.0016 ± 0.0044` | `12/0/8`, **`0.0759` (NS)** | `+0.0033 ± 0.0079` | `11/0/9`, **`0.0897` (NS)** |
| **WT-2 `L = 10` (Primary)** | `+0.0497` / `+0.0472` | **`+0.0492` / `+0.0450`** | **`+0.0004 ± 0.0052`** | `13/0/7`, **`0.5958` (NULL)** | **`+0.0022 ± 0.0072`** | `12/0/8`, **`0.2162` (NULL)** |
| **PTB `L = 1`** | `+0.0278` / `+0.0264` | `+0.0255` / `+0.0252` | `+0.0022 ± 0.0043` | `14/0/6`, `1.36e-02` | `+0.0012 ± 0.0068` | `11/0/9`, `0.4091` (NS) |
| **PTB `L = 3`** | `+0.0244` / `+0.0243` | `+0.0251` / `+0.0240` | `-0.0007 ± 0.0039` | `8/0/12`, `0.4304` (NS) | `+0.0003 ± 0.0069` | `10/0/10`, `0.8983` (NS) |
| **PTB `L = 6`** | `+0.0234` / `+0.0206` | `+0.0255` / `+0.0220` | **`-0.0021 ± 0.0035`** | `7/0/13`, **`0.0266` (LOSS)** | `-0.0014 ± 0.0071` | `7/0/13`, `0.3488` (NS) |
| **PTB `L = 10` (`S9`)** | `+0.0231` / `+0.0210` | **`+0.0260` / `+0.0234`** | **`-0.0029 ± 0.0037`** | `4/0/16`, **`1.69e-03` (LOSS)** | **`-0.0024 ± 0.0063`** | `6/0/14`, `0.0973` (LOSS) |

- **Independent Full `n = 20` Live-Probe Decomposition (`L = 10`, Pure `y_mind`, Early `[0:16)` Return Window, & Fair `Sev_GCM`):**
  - **99.0% of WT-2 `L = 10`'s `+0.0497` full-Part-2 gain (`+0.0492`) and 112.6% of PTB `L = 10`'s `+0.0231` gain (`+0.0260`) come from zero-archive `EMA_0.78` (`Severed_Matched`), NOT `FoldCoreArchive`!**
  - The marginal archive contribution is **NOT `O(1)` lag-invariant**: it decays monotonically with `L` (`+0.0086 -> +0.0038 -> +0.0016 -> +0.0004` on WT-2; `+0.0022 -> -0.0007 -> -0.0021 -> -0.0029` on PTB) as distractor pages grow from `2` (`L = 1`) to `18` (`L = 10`, where distractor-only hits reach `23.2%` late on WT-2 and `40.0%` late on homogeneous WSJ PTB; `5`-seed page-hit audit).
  - Even isolating the **strict early return window `[0:16)`** (before ANY Part-2 chunk is archived and before `EMA_0.78` fully adapts) across ALL `n = 20` fresh seeds:
    - **WT-2 `L = 10` (`n = 20`):**
      - `Pure_yMind` (100% pure `FoldCoreArchive`, ZERO `EMA_0.78`) beats `Base_MKN5` (`+0.04178 ± 0.01900`, `20/0/0`, `p = 1.91e-6` full; `+0.03196 ± 0.03277`, `16/0/4`, `p = 7.08e-4` early16), proving the archive genuinely retrieves non-local Part-1 topic geometry (`80.0%` early Part-1 page hit rate on seeds `43911..43915`).
      - **HOWEVER**, against `Severed_Matched` (`EMA_0.78`): `Pure_yMind` **significantly LOSES** on full Part 2 (`-0.00744 ± 0.00952`, `4/0/16`, `p = 1.02e-3`) and is **null** on `[0:16)` (`+0.00767 ± 0.01781`, `10/0/10`, `p = 0.1537`); `LiveMind_FoldCore` is **non-significant** even on `[0:16)` (`+0.00683 ± 0.01063`, `12/0/8`, `p = 0.0532`).
      - **Fair `S10` comparator (`LM_GCM - Sev_GCM`, where `Sev_GCM = EMA_0.78 + UnigramCache_999`):** **`-0.00038 ± 0.00405`, `11/0/9`, `p = 0.9273` (EXACT NULL!)** full; `+0.00420 ± 0.00979`, `10/0/10`, `p = 0.1769` early16. Thus **100% of `S10`'s `+0.0366` gain over `UnigramCache_999` is zero-archive `EMA_0.78`!**
    - **PTB `L = 10` (`n = 20`):**
      - `Pure_yMind` beats `Base_MKN5` (`+0.01555`, `19/0/1`, `p = 5.72e-6`), **but LOSES `1/0/19` (`-0.01047`, `p = 5.72e-6`) to `Severed_Matched`** full and `-0.00237` (`9/0/11`, `p = 0.6215`) on `[0:16)`.
      - `LiveMind_FoldCore - Severed_Matched` on `[0:16)`: `+0.00052` (`10/0/10`, `p = 1.0000`).
      - **Fair `S10` comparator (`LM_GCM - Sev_GCM`):** **`-0.00204 ± 0.00294`, `5/0/15`, `p = 4.86e-3` (SIGNIFICANT LOSS!)**.
  - **Continuous-Stream `RBS-5A` Confounds (`S11`, `S12`):**
    - On `results_d439.json` (`n = 20`), `LiveMind_PoE` **LOSES `0/20` (`p = 1.91e-6`)** to zero-oscillator `Direct_DocEMA` on BOTH WT-2 (`5.6833` vs `5.6700`, `-0.0133` nats) AND PTB (`5.1345` vs `5.1208`, `-0.0138` nats).
    - Live probe (`seeds 43911..43915`) proves **`Direct_DocEMA_GeomCacheMix` strictly beats `LiveMind_GeomCacheMix` (`S11`) on `5/5` seeds** of WT-2 (`5.2228` vs `5.2296`, `-0.00681` nats) AND `5/5` seeds of PTB (`4.8958` vs `4.9020`, `-0.00627` nats).
    - On zero-count novel tokens (`S12`, `+0.2734`), **`+0.1508` (`55.2%`) is an elementary algebraic penalty** `-ln(1 - 0.14) = +0.150823` that `Simple_Unigram_Cache` pays vs `Pure_MKN5` on every zero-count token (`Nov_Cache = 8.6575` vs `Nov_MKN5 = 8.5067`), AND zero-oscillator **`Direct_DocEMA` beats `LiveMind_PoE` on `5/5` seeds** of both WT-2 (`8.3450` vs `8.3864`, `-0.0414` nats) and PTB (`6.6733` vs `6.7150`, `-0.0417` nats).

---

### `B2` — `RBS-1` Spoken Role-Bound Swap Failure: `80.0%` Boilerplate Collapse (`"It was not until..."`), `82.5%` Empty Subject Slot, `0.0000` Median Pure-Lex Separation, & `85.6%` Beam-Contrastive Metric-Matching Artifact

- **Citations:** `d439_probes.py:L472-L518`, `d439_voice.py:L1852-L1866`, `L1882-L1897`, `SPEECH_GALLERY.md:L33-L57, L141-L166`, `REPORT.md:L28, L39, L56-L61`.
- **Direct Visual Proof in `SPEECH_GALLERY.md`:**
  - Seed `43911` Pair #1 (Ref: `"the plant , manned by 40 people ,"` / `"produces"` / `"ordinary portland cement and portland blast furnace cement"`):
    - `(S, R, O)` (scored `Z = +0.0165`): `> It was not until the whole world hears of the brave spirit of justice for all ages.`
    - `(O, R, S)`: `> It was not until the whole world hears of the brave spirit of justice for carol.`
  - **5 out of 6** `RoleBound_LiveMind` sentences in Seed `43911` `RBS-1` gallery (and **4 out of 6** in Seed `43912`) literally emit the exact `Severed_Null` WT-2 boilerplate `"It was not until the whole world hears of the brave spirit..."`!
- **Independent Live-Probe Quantification (`60` pairs = `120` sentences across fresh seeds `43911..43915`):**
  1. **80.0% (`96/120`)** of generated `RoleBound_LiveMind` sentences start with **`"it was not until..."`**.
  2. **82.5% (`99/120`)** of generated `RoleBound_LiveMind` sentences have **LITERAL ZERO CONTENT WORDS IN THE SUBJECT SLOT** (Subject = `"it"` before `"was"`!).
  3. **Subject vs. Object Decomposition:**
     - `Z_sep` (`+0.1135`): **ONLY `22.0%` (`+0.0250`)** comes from the Subject slot, while **`78.0%` (`+0.0885`)** comes purely from the Object tail!
     - `Pure-Lex Sep` (`+0.0192`): **MEDIAN = `0.0000`**, **`43/60` (`71.7%`) of pairs are EXACTLY `0.0000`**, Subject-slot lexical separation is **`+0.0017`** (`91.1%` is Object tail `+0.0175`), and **Paired Pure-Lex Swap Accuracy (`mA_l > 0 and mB_l > 0`) is only `3/60` (`5.0%`)**!
  4. **Beam-Level Contrastive Metric-Matching Artifact (`d439_voice.py:L1852-L1866`):**
     `_global_bonus` explicitly scores beam hypotheses with `+0.50 * gamma_role * dot(z_S, y_S) - 0.25 * gamma_role * dot(z_S, y_O)` and `+0.50 * gamma_role * dot(z_O, y_O) - 0.25 * gamma_role * dot(z_O, y_S)` — directly optimizing the exact contrastive `Z_sem` margin formula evaluated by `_score_pair` (`d439_probes.py:L498-L499`).
     Live ablation on Seed `43911` setting `gamma_role_phase_align = 0.0` (retaining full Clause-Phased `(phi_S, phi_R, phi_O)` token logits from Module 31 tensor recall!) **collapses `Z_sep` by `85.6%` (`+0.1304 -> +0.0188`) and collapses `Lex_sep` by `100%` (`+0.0172 -> +0.0000`)**!
  5. **Root Cause in `RoleBoundLivingMindVoice`:** In `RBS-1`, `compose_sentence` is called with `prefix_tokens = []` and `thought_dir = None`. At step 0 after `.`, `delta_syn = p1 - p2 = 0.1768 - 0.0654 = 0.1114`, so `syntax_confidence_alpha(0.1114) = 0.1448` (`14.5%` Mind weight vs `beta_mix_logp = 2.80`!). The beam immediately locks onto high-MKN-5 `"it was not until..."`, transitions `q_pred = 0 -> 1` on `"was"` at token 1 (leaving Subject empty!), and only lets `_global_bonus` tweak the last 1–3 words of the Object tail.
  6. **Scope Distinction:** Module 31 orthogonal role tensor binding inside `LivingMindS8Body` IS mathematically exact (`unbind_err = 0.0`, `swap_frob_err = 0.0`, `role_body_recall_min_cos = 1.0`). What fails is **unprompted `RBS-1` spoken realization**; comparing against an algebraically exact-zero `FlatBag_d438` (`0.000000` on `20/20` seeds) allowed `20/0/0` statistical significance despite `82.5%` empty-subject collapse.

---

## 3. Major Findings (`4M`)

### `M1` — `RBS-2` Architectural Bypass: Role Vectors Live in an External Side-Dict `page_roles_by_id` (`LivingMindS8Body.V_role == 0.000e+00` Throughout `RBS-2`!)

- **Citations:** `d439_probes.py:L666, L684, L759, L771, L798, L807, L831, L918`.
- **Live-Probe Evidence (Seeds `43911..43912`, 16 queries):**
  - `body.V_role` and `body.T_role_val` are **identically `0.000e+00`** throughout `RBS-2` (`present_and_learn_role_bound` and `query_role_recall` are NEVER called in `RBS-2`!).
  - Instead, `RBS-2` stores `(z_S, z_R, z_O)` in an external Python dictionary `page_roles_by_id[p_idx]` outside BOTH `LivingMindS8Body` and `FoldCoreArchive`, indexed by `selected_page_ids[0]`.
  - Three downstream consequences:
    1. **`yout_only_s8` (`L798`) is mislabeled** as "Pure `y_out`-only" because it still injects 3 full-article role vectors from `page_roles_by_id[sel_top]`.
    2. **Gate 15 (`rbs2_clean_vault_roundtrip_exact_all_seeds`, `L771`)** does NOT persist or restore role vectors through `FoldCoreArchive`'s portable vault — the vault-restored replica reads the in-memory dict `page_roles_by_id`.
    3. **`S6` Counterfactual Memory Edit (`L918`)** manually substitutes `page_roles_by_id[pid_b]` in Python when `sel_aft == pid_a` rather than reading edited role tensors from the archive/body.
  - **Crucial Mitigating Live Ablation (`16` queries, Seeds `43911..43912`):**
    Removing the side-dict completely (`y_roles = None`, pure Body + FoldCoreArchive ONLY!) retains almost the entire `RBS-2` performance profile:
    - `S8_Full_WithSideDict`: `Lex = 0.1269`, `Z = 0.8107`, `NLL = 2.234`, `4g = 0.476`, `Anaph = 0.4562`
    - **`S8_NoSideDict_BodyArcOnly`**: `Lex = 0.1162`, `Z = 0.7870`, `NLL = 2.221`, `4g = 0.489`, `Anaph = 0.4423`
    - **`S8_TrueYOutOnly_NoSideDictNoU`**: `Lex = 0.1173`, `Z = 0.7757`, `NLL = 2.160`, `4g = 0.526`, `Anaph = 0.4442`
    - **`HotOnly_Matched90` fairness check (`task-70`, Seed `43911`):** Giving `body_hot` native `present_and_learn_role_bound` yields `Lex = 0.0442` vs `HotOnly_Flat = 0.0646` — confirming `S2`'s gain over `HotOnly_Matched90` is genuinely caused by 5.33x working-memory saturation (`1,024` facts in `192` registers), NOT by denying `body_hot` role vectors!

### `M2` — `RBS-6` Gate 26 Failure (`18/20`, Seeds `43911` & `43920`) Caused Purely by Stateful Cross-Query Phase-Carry Harness Bug in `_eval_c12_regime`

- **Citations:** `d439_probes.py:L1970-L1997`, `L2119-L2123`, `REPORT.md:L3, L133, L164`.
- **Root Cause & Full `n = 20` Live-Probe Proof (`task-45` & `task-64`):**
  - `_eval_c12_regime` restores `bd = LivingMindS8Body.from_bytes(body_bytes)` ONCE before the 16-query loop (`L1971`). Halting earlier on query `qi` under `c_min = 0.20` leaves `bd.w` at a different amplitude/phase entering query `qi+1`'s 24-step gap ODE, decoupling all subsequent queries `qi+1..15` across the three `c_min` sweeps (`5/16` per-query inversions on `43911`, `7/16` on `43920`, and even `4/16` on passing seed `43912`).
  - **Resetting `bd` from `body_bytes` before EACH query (true per-query counterfactual on identical initial `w` & noise trajectory across ALL `n = 20` fresh seeds):**
    - **Strict Monotonicity:** **`20/20` seeds (`100%`)**, **`0/320` per-query violations**!
    - **Stateless Means:** `t_stop(0.20) = 81.75 < t_stop(0.55) = 84.40 < t_stop(0.80) = 92.13`
    - **Paired Shifts:** `d(0.55 - 0.20) = +2.650 ± 0.909` (`p = 1.9073e-6`), `d(0.80 - 0.55) = +7.734 ± 1.274` (`p = 1.9073e-6`).
    - **Static-Bath Floor Verification (`Wave 21 Thm 4`):** At `M = 10,240`, asymptotic quiet-bath contrast in the 4 regimes is `mean_C_12 = 0.941..0.969` (`1 - B_quiet ~ 0.96`), and at `c_min = 0.80` halt `a_(2)/a_(1) ~ 0.146` (`1 - B_quiet >= 0.854`), so all three thresholds `{0.20, 0.55, 0.80}` sit cleanly below `1 - B_quiet`. Note also that on `~75%` of individual queries `t(0.55) == t(0.20)` because `a_(1) >= r_lit` is binding before `C_12` crosses `0.55`, while on the `~25%` genuinely close-rival queries `C_12` is strictly binding (`+2..+10` ticks).

### `M3` — `RBS-2` Self-Auditing `pivot_splice_rate == 0.0000` Tautology + `S4`/`S5` Confounds & Residual Grammatical Glitches

- **Citations:** `d439_voice.py:L1256-L1275, L1493, L2052-L2064, L2633-L2664`, `SPEECH_GALLERY.md:L11, L19, L135`, `REPORT.md:L42-L43, L67-L72`.
- **Live-Probe Evidence:**
  1. **Self-Auditing Splice Tautology:** Both `ClauseChargeGauge` (`L1493`) and `audit_generated_prose` (`L2633-L2664`) use the EXACT same `714`-verb `atlas.unsupervised_predicate_ids` (`uni_counts >= 12`). Any lower-frequency finite verb — e.g., `"rendezvoused"` (verified train count `5`, `in unsupervised_predicate_ids == False`) — is invisible to BOTH gauge and auditor. Thus genuine grammatical splices and fragments in `SPEECH_GALLERY.md:L135` (`"The fleet rendezvoused with the ship was the second world war ii."`, `"In addition to the fleet sailed off the east coast of africa on june, the rebels."`, and `L11` `"In addition to the capital, he was not until the mid atlantic university..."`) are scored **`pivot_splice_rate = 0.0000`** and **`clean_grammatical_clause_rate = 0.997`**.
  2. **`S4` (`Train 4g Overlap Reduction` vs `d438_FlatTilt`) Attribution Confound (`task-70`, Seed `43911`):**
     - `S8_Full`: `Lex = 0.1210`, `NLL = 2.232`, `4g = 0.470`, `5g = 0.097`
     - **`S8_No4g5gReg`** (turning off `pauli_train_4gram/5gram`): `Lex = 0.1112`, `NLL = 1.954`, **`4g = 0.705`, `5g = 0.351`** — **WORSE memorization than `d438_FlatTilt` (`4g = 0.551`, `5g = 0.224`)!**
     - **`S8_NoConfGate`**: `Lex = 0.0937`, `NLL = 2.324` (confirms Wave 21 Thm 2a confidence gate genuinely improves BOTH Lex and NLL!).
     - **`S8_NoClassLift`**: `Lex = 0.1124`, `4g = 0.506` (confirms Wave 21 Thm 2b class-lifting genuinely adds `+0.0086` Lex and `-0.036` 4g!).
     - Thus `S3` (fluency NLL improvement at matched Lex) IS genuine, whereas `S4` (4g reduction vs `d438_FlatTilt`) is driven primarily by adding an explicit `pauli_train_4gram/5gram` regularizer to `S8` that was omitted from `d438_FlatTilt` (and without it, `beta_mix_logp = 2.80` increases 4g/5g stitching).
  3. **`S5` (`Anaphora Continuity = 0.533` vs `0.280`) Quality Trade-Off & Boilerplate Openers (`task-47`, Seeds `43911..43912`):**
     - Turning OFF `enable_anaphoric_pauli` drops `Anaphora` from `0.4562` to `0.2695` (`d438` parity `0.2542`) while **IMPROVING BOTH `Lex` (`0.1269 -> 0.1357`) AND `MKN-5 NLL` (`2.234 -> 2.154`)**! The aggressive `subj_anchor_boost = 4.80` forces cue/Sentence-1 tokens (including generic nouns/fragments like `['capital']`, `['aa', 'mk', 'rifles']`, `['bi', 'lu', 'tu']`, `['fleet']`) into Sentences 2..4 even at grammatical cost.
     - **`41.7%` (`20/48`)** of Sentences 2..4 open with just two high-MKN-5 trigrams (`"this was followed"` `11/48`, `"in addition to"` `9/48`).

### `M4` — `RBS-4` Closed-Loop Hop-2 / Hop-3 Cold-Page Hit Regression vs `d438` (`83.3% / 54.2%` vs `95% / 90%`)

- **Citations:** `d439_probes.py:L1427-L1460`, `REPORT.md:L96`.
- **Live-Probe Evidence (`task-57`, 18 episodes across Seeds `43911..43913` on identical archives):**
  - `d438 FlatTilt Voice`: `cos(s1, h1) = 0.829 -> Hop-2 = 16/18 (88.9%)`, `cos(s2, h2) = 0.830 -> Hop-3 = 16/18 (88.9%)`
  - `S8 RoleBound Voice`: `cos(s1, h1) = 0.716 -> Hop-2 = 15/18 (83.3%)`, **`cos(s2, h2) = 0.530 -> Hop-3 = 9/18 (50.0%)`** (`54.2%` across all 20 seeds, min `16.7%`!).
- **Mechanistic Cause:** Unprompted Sentence 2 (`prefix_tokens = []`) starts at `alpha_mix = 0.145` (`beta_mix_logp = 2.80`), burning the opening clause on generic MKN-5 frames (`"In addition to the east of the highway continues to be a way of life."`) and diluting `ear_encode_tokens(s2)` fed back to `FoldCoreArchive` for Hop 3. While `RBS-4` still strongly beats fair `OpenLoop_Pauli` (`20/0/0`) and `Scrambled_Ear_Null` (`18/0/2`), this fluency-vs-closed-loop-bandwidth regression vs `d438` must be explicitly disclosed.

---

## 4. Minor Findings (`3m`)

1. **`m1` — Two Non-Mutating Body Prefix-Diff Checks (`d439_body.py:L2161-L2171` & `d439_probes.py:L1892-L1893`):**
   - Body Unit Invariant #9 (`d439_body.py:L2161-L2171`) passes identical 4-token streams `(3, 0, 1, 4)` to `b_c1` and `b_c2` without mutating any future suffix (testing determinism only, not causal prefix invariance).
   - In Gate 23 (`d439_probes.py:L1884-L1895`), the NLL check (`L1888-L1891`) **DOES** genuinely mutate `+50` future tokens (`s_base` vs `s_mut`) and verifies `nll_d == 0.0`, **but** the body-state check (`L1892-L1893`) passes `s_base[:cut]` and `s_mut[:cut]`, which are bit-identical slices since only `[cut : cut + mut_len]` was mutated.
2. **`m2` — `RBS-3` `Abelian_Z2_Exact` Is Algebraically Forced to `0.0000` on Order-Sensitive $S_3$ Chains (`d439_probes.py:L1099-L1100, L1208-L1220`):**
   - Exhaustive live group-theoretic verification over all `516` length-8 $S_3$ words with `sf != sr` confirms `Z_2` hits `sf` **`0/516` (`0.0%`)**: reversing a word in $S_3$ applies the anti-automorphism $\phi(r_0)=r_0, \phi(r_1)=r_1$, which fixes $e$ and $r_0$, so `sf != sr` mathematically implies $g_{\text{fwd}} \notin \{e, r_0\}$, forbidding the $Z_2$ abelianization from ever matching. Primary `RBS-3` and Secondary `S7` properly test against the non-trivial commuting comparators `Abelian_SchurR1_SO2` (`2.5%`) and `Abelian_BFrame_SO2` (`7.5%`), so this is minor disclosure hygiene only.
3. **`m3` — Stale Docstring, Single-Token Norm Audit Scope & PTB 5th-Look Caveat:**
   - `d439_probes.py:L28` docstring says `c_min in {0.20, 0.60, 0.85}` whereas locked `D439Config.rbs6_c_min_sweep` (`L223`) uses `(0.20, 0.55, 0.80)`.
   - Gate 22 (`rbs5_wt2_ptb_prob_norm_err_lt`) verifies exact full-vocab normalization at 1 token per seed per task (`t=48` in 5A, `t=p2_start+24` in 5B `L=10 ep=0`) and only explicitly checks `LiveMind_FoldCore`/`LiveMind_GeomCacheMix` (not `EMA_Fast`/`EMA_Slow`/`Severed_Matched`).
   - `ptb.test.txt` is now on its **5th sequential confirmatory look** (`REPORT.md:L16, L119`); PTB p-values carry sequential-look inflation.

---

## 5. Complete 26-Gate Tautology & Integrity Audit

- **22/26 gates are genuinely non-tautological and PASS** (`Gates 1–8, 10–14, 16–21, 24, 26`, plus `Gate 9` / `Gate 22` / `Gate 23` with the minor scope caveats noted in `m1`/`m3`).
- **1/26 gate has a partial scope caveat (`Gate 15`):** `rbs2_clean_vault_roundtrip_exact_all_seeds` verifies body + archive vault parity (`0.0` diff), **but** omits `RBS-2`'s role vectors because they live in the external side-dict `page_roles_by_id` (`M1`).
- **1/26 gate FAILED (`Gate 25` / Gate #25 of 26, `rbs6_c12_counterfactual_strict_monotonic_all_seeds`):** Failed `18/20` (`43911`, `43920`) strictly due to stateful cross-query phase carry in `_eval_c12_regime` (`M2`); independently proved **`20/20` PASS (`0/320` violations)** under true per-query stateless evaluation.
- **Additional Non-Gate Metric Tautology:** `pivot_splice_rate == 0.0000` in `REPORT.md:L67-L72` is self-audited by the identical `714`-verb list used inside `ClauseChargeGauge` (`M3`).

---

## 6. Path A Remediation Recipe (Read-Only `REPORT_ADDENDUM.md` — Zero Edits to Locked Code!)

If merging `d439` as a scoped historical record without modifying locked code (`43/43` lock preserved), add a read-only `REPORT_ADDENDUM.md` + `artifacts/r2_diagnostics.json` containing **5 full-`n=20` read-only diagnostics (`D1_R2..D5_R2`)**:

1. **`D1_R2` (Full-`n=20` `RBS-5B` & `RBS-5A` Fair Matched-Control Audit — Addresses `B1`):**
   - Report full `n=20` paired `LiveMind_FoldCore - Severed_Matched` across `L in {1, 3, 6, 10}` (Full, `Ret48`, and early `[0:16)`), `Pure_yMind` vs `Base_MKN5` and vs `Severed_Matched`, `LiveMind_GeomCacheMix - Severed_Matched_GeomCacheMix` (`S10`), and full `n=20` `RBS-5A` `LiveMind_GeomCacheMix - Direct_DocEMA_GeomCacheMix` (`S11`) & `LiveMind_PoE - Direct_DocEMA` on zero-count novel tokens (`S12`).
   - **Mandatory Retraction:** Explicitly record `RBS-5` (`L=10` non-local archive PPL gain over matched local EMA) and `RBS-5A` (continuous-stream oscillator PPL gain) as **REFUTED** on WT-2 & PTB, while retaining the true confirmed narrow facts (`WT-2 L=1` archive lift `+0.0086`, `20/0/0`; `Pure_yMind > MKN5/EMA_Slow` `+0.0418`, `20/0/0` at `L=10`).
2. **`D2_R2` (Full-`n=20` `RBS-1` Boilerplate, Empty-Subject & Beam-Contrastive Ablation Audit — Addresses `B2`):**
   - Report exact `240`-pair (`480`-sentence) rates of `"it was not until..."`, empty Subject slots, Subject-vs-Object `Z_sep`/`Lex_sep` breakdown, median `Lex_sep`, Paired Pure-Lex Swap Accuracy, and `gamma_role_phase_align = 0.0` ablation.
   - **Mandatory Retraction:** Explicitly downgrade `RBS-1` spoken role-swap realization to **UNCONFIRMED / REFUTED** (retaining only body-level Module 31 tensor binding exactness).
3. **`D3_R2` (Full-`n=20` `RBS-2` Side-Dict Removal & Component Ablation — Addresses `M1` & `M3`):**
   - Report full `n=20` `S8_NoSideDict_BodyArcOnly` (`y_roles=None`), `S8_TrueYOutOnly_NoSideDictNoU`, `S8_No4g5gReg`, `S8_NoConfGate`, `S8_NoClassLift`, `S8_NoAnaphoraBoost`, opener repetition concentration, and an independent broader-verb splice check (`count >= 2` verb heuristic / manual spot-audit of `SPEECH_GALLERY.md`).
4. **`D4_R2` (Full-`n=20` `RBS-6` Stateless Per-Query `C_12` Counterfactual Sweep — Addresses `M2`):**
   - Report the full `n=20` stateless per-query `C_12` sweep (`20/20` strictly monotonic, `0/320` per-query violations, `t(0.20)=81.75 < t(0.55)=84.40 < t(0.80)=92.13`, `p=1.91e-6`), explaining the Gate 26 stateful carry harness bug cleanly.
5. **`D5_R2` (Full-`n=20` `RBS-4` Hop-Decay vs `d438` & `RBS-3` `Z_2` Algebraic Note — Addresses `M4` & `m2`):**
   - Document the `S8` vs `d438` closed-loop Hop-2/Hop-3 semantic-cosine bandwidth trade-off (`0.530` vs `0.830` at Hop 2) and the $S_3$ anti-automorphism proof for `Abelian_Z2_Exact == 0.0000`.

---

## 7. Path B Remediation Recipe (Clean Code Fix + Fresh Disjoint Seeds `d439b`/`d440` — Recommended if Seeking Genuine `RBS-1` & `RBS-5B` Confirmation!)

1. **Cure `B2` (`RBS-1`):** In `d439_voice.py`, eliminate cold-start `"It was not until..."` collapse by (a) elevating Phase-0 Subject `alpha_mix` on open sentence-initial slots when `phi_S` is active and disallowing expletive `"it"`/empty-subject transitions before a Phase-0 content noun when role-bound `y_S` is provided, (b) setting `thought_dir` per phase rather than `None`, (c) removing the evaluation-mirroring `-0.25 * dot(z_S, y_O)` / `-0.25 * dot(z_O, y_S)` contrastive terms from `_global_bonus`, and (d) making **BOTH** Subject-slot and Object-slot Pure-Lex swap separation mandatory pass criteria.
2. **Cure `B1` (`RBS-5B`):** Benchmark `RBS-5B` directly against `Severed_Matched` (`EMA_0.78`) and `Severed_Matched_GeomCacheMix` on the immediate episodic-return window (`[0:16)` or `[0:32)` before Part 2's own text is archived), upgrade `FoldCoreArchive` retrieval in `RBS-5B` with **confidence-gated recall** (only mixing `y_mind` when the archive's `C_12` / familiarity energy clears an abstention threshold, preventing distractor poisoning on homogeneous PTB!), and use content-filtered multi-token query windows (`16–24` tokens) + page-aligned archiving.
3. **Cure `M1` & `M3` (`RBS-2`):** Route `(z_S, z_R, z_O)` natively through `FoldCoreArchive` / `LivingMindS8Body` (zero external `page_roles_by_id` side-dict), include `pauli_train_4gram/5gram` on both sides of `S4` (or isolate Wave 21 Thm 2b class-lifting directly), temper `subj_anchor_boost` so `S5` doesn't degrade `Lex`/`NLL`, diversify sentence openers, and audit grammatical splices with an independent verb set broader than `ClauseChargeGauge`'s `714`-verb list.
4. **Cure `M2` & `m1` (`RBS-6` & Causality Tests):** Reset `bd` from `body_bytes` per query inside `_eval_c12_regime`, and mutate future suffixes in BOTH `d439_body.py:L2161-L2171` and `d439_probes.py:L1892-L1893`.
