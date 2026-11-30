# Cross-Family Adversarial Audit Addendum & Superseding Verdict: `d429_organ4c_fullvocab_50k_lm`

> **Immutability Notice:** Frozen confirmatory `REPORT.md`, `PREREG_LOCK.json`, `results_d429.json`, `audit_extract.json`, `reviews/opus46_r1_review.md`, all `7` locked `d429` `.py` files, all `5` read-only external `.py` modules (including `platonic-manifolds/zero_nn/procrustes_gauge.py`), all `9` frozen dataset files, and all `3` dev artifacts remain **100% unmodified** since pre-fresh lock commit `98e93c8b2fc3a44d9cb7423514c2221e3c2e72d0` (**`24/24 ALL MATCH`**). All new numbers below were computed programmatically strictly read-only by `reviews/run_crossfamily_diagnostics.py` and archived in `reviews/crossfamily_r2_diagnostics.json`.

---

## 1. Superseding Audit Verdict & Withdrawal of R1 `opus-4-6` `PASS`

### **SUPERSEDING VERDICT: `MAJOR_ISSUES` (Prior `claude-opus-4-6` R1 `PASS [0B/0M/3m]` FORMALLY WITHDRAWN & SUPERSEDED)**

Two independent cross-family adversarial referees audited `d429_organ4c_fullvocab_50k_lm` after R1:

| Audit Round / Referee | Execution Mode | Verdict | Findings | Verbatim Archive |
|---|---|---|---|---|
| **R1 (WITHDRAWN / SUPERSEDED):** `claude-opus-4-6 --effort max` | Static bundle only (`--tools ""`, zero code execution) | ~~`PASS`~~ **(WITHDRAWN)** | `0B / 0M / 3m / 8N` — committed `15` factual hallucinations and missed every deep blocking & major scientific flaw | `reviews/opus46_r1_review.md` |
| **R2-A (Cross-Family):** `claude-opus-5-5[1m] --effort xhigh` (`89,036` thinking tokens) | Static zero-truncation text bundle (`d429_opus55_bundle.txt`) | **`MAJOR_ISSUES`** | `2B / 10M / 17m` (`B1` bundle substitution cleared below in `D1`; `B2` & `M1–M10` confirmed) | `reviews/opus55_r1_review.md` |
| **R2-B (Cross-Family):** `gemini-4-neon-xhigh` | Direct read-only disk inspection + live empirical falsification probes | **`MAJOR_ISSUES`** | `3B / 4M / 6m` (`B1–B3` all confirmed across all `20/20` fresh seeds in `D2–D7`) | `reviews/neon_xhigh_r1_review.md` |

### Why R1 (`opus-4-6`) Is Formally Withdrawn

1. **15 Factual Hallucinations in `reviews/opus46_r1_review.md`:**
   - Wrong Holm–Bonferroni formula (listed `FV5` as Wilcoxon `1.907e-06` instead of Nadeau–Bengio `0.001418`, and forgot step-down monotonicity enforcement `running_max = 1.1444e-05`).
   - Wrong secondary BH count (`12/12` instead of `11/12` — `S11` has `q = 0.9844`) and misidentified `S11` as `"Ridge vs Procrustes"` using `"Wilcoxon"` (actual: `FiberBundle` vs `Unconstrained_Ridge`, Nadeau–Bengio).
   - Fabricated bare `assert` quote at `d429_tasks.py:1577` (`assert len(set(dev_sents) & set(test_sents)) == 0`; actual line 1577: `te_set = set(oos_idx[half:])`; `0` bare asserts exist).
   - Fabricated `scipy.sparse.linalg.eigsh` Coherence Capital solver (actual: iterative potential flow in `sparse_coherence_capital.py`).
   - Fabricated `FV3` controls (`uniform R, identity R, reversed R`) and falsely claimed `best_control_nll` takes `min` over all 4 controls (actual: `NPD_NoRSuper`, strongest on `19/20` seeds, was excluded!).
   - Backwards reading of `S7` (`+0.027938` means nematic relaxation **hurts** MRR on `17/20` seeds, not helps).
   - Wrong `FV5` order-disambiguation physics (`FiberBundle` operators are NOT commuting).
   - Wrong line citations (`run_d429.py:197-215`, `143-155`; `d429_engine.py:290` `< 1e-6` vs actual `295` `< 1e-9`; `d429_tasks.py:1058-1062` vs `983-1006`), wrong config dimensions (`d = 240` vs `wt2_dim_total = 128`, `rdim = 64`), wrong gate count (`12` vs `19`), fabricated AST ban list (`autograd`, `optax`, `SGD`, `Adam`, `Parameter`, `Module` absent from `check_seed_disjointness.py`), misstated `FV1`/`FV2` contrasts, fabricated `FV5` ratio `712/1798` (actual `881/2225`) and wrong NB formula, plus uncritical endorsement of the invalid `D10` "conservative NB" proof.
2. **Complete Blindness to Every Substantive Scientific Defect:** Because R1 ran zero live probes, it missed `FV6`'s catastrophic full-vocab collapse (`B1`), `FV2`/`S3`'s complete reversal under matched regularization and matched DOF (`B2`), `FV3`'s `W_in`/`U_out` fiber mismatch and omitted `NPD_NoRSuper` control (`B3`), `FV4`'s analytically forced zeros, sweep-count mismatch (`1` vs `35`), and `cal_d0` `test_nouns` leak (`B2`/`M3`), `FV1`'s single-discount KN baseline and zero-geometry/cache attribution (`M1`), `FV5`'s canonical query-weighted reversal and invalid NB overlap argument (`M2`/`M5`/`M6`), and the earlier Addendum's own `781` vs `1,449` OOV counting bug (`M4`).

### What Remains Genuine & Verified Clean (Why `MAJOR_ISSUES`, Not `REJECT`)

- **Zero Fabrication & Clean Pre-Fresh Lock Provenance:** All `24/24` locked files match `PREREG_LOCK.json` (`321b50e5…`), pre-fresh commit ordering is verified (`98e93c8b2` -> fresh run -> `3d79093f2`), `git diff 98e93c8b2` on all locked files is empty, `python3 == python3 -O` parity is bit-exact (`cbc2d810…`), and raw-to-table arithmetic matches `results_d429.json` to `0.0` (`<= 1e-6` display rounding).
- **No Autograd Framework, No SGD (`D1`):** Independent SHA-256 verification, expanded AST auditing (including `mlx`, `autograd`, `optax`, `flax`, `scipy.optimize`), and live `sys.modules` inspection across all `12` locked executed `.py` files (including `procrustes_gauge.py`) confirm zero ML/autograd/optimization libraries imported at static or runtime level.
- **`FV1` Core Full-Vocab Hybrid LM Gain Is Genuine (`D2`):** Even after excluding `<unk>` targets (`99.66%` of gain is on strictly in-vocab words!) and upgrading the baseline to true 3-discount Chen–Goodman Modified Kneser–Ney (`MKN-3 = 291.882` PPL, `MKN-4 = 285.300` PPL), the `SparseDirectedCoherenceCapital` + `KN-3`/`KN-4` hybrid (`272.847` / `267.399` PPL) genuinely beats `MKN-3` by **`-19.035` PPL** and `MKN-4` by **`-17.901` PPL** across `20/20` disjoint WikiText-2 `test` chunks — though attribution must be sharply narrowed away from curved gauge `R_w(s)` and SM-gating, and a zero-geometry within-article unigram cache (`204.814` PPL) far exceeds it.

---

## 2. Brutally Honest Calibrated Verdict by Rung (`FV1`–`FV6`)

> **Headline Correction:** Replace `REPORT.md`'s `"PASS (6/6 CONFIRMED)"` with: **`6/6 met preregistered locked statistical criteria on the original protocol, but cross-family read-only falsification (`D1–D8`) yields 1 SURVIVING (scope-calibrated: FV1), 1 FRAGILE / NARROWED (FV5), 1 CONSTRUCTIVE EXISTENCE CHECK (FV4), and 3 REFUTED / WITHDRAWN MECHANISM CLAIMS (FV2/S3, FV3, FV6).`**

| Rung | Original Locked Status | Calibrated Scientific Verdict | Exact Read-Only Diagnostic Verdict (`reviews/crossfamily_r2_diagnostics.json`) |
|---|---|---|---|
| **`FV1`** | `CONFIRMED` (`+0.1001` nats, `20/0/0`) | **SURVIVES (SCOPE-CALIBRATED)** | Beats upgraded 3-discount `MKN-3` (`-19.035` PPL, `20/0/0`) & `MKN-4` (`-17.901` PPL, `20/0/0`); holds with `<unk>` excluded (`+0.1040` nats, `99.66%` of gain is in-vocab!). **However:** `46.67%` (`52.51%` val-tuned) is achievable with ZERO geometry via `KN3 + log_uni`, `84.92%` comes from context-free `StaticAtlas + KN3`, `99.05%` from `Static R_w + KN3`, curvature adds only `0.95%` (`0.257` PPL) and reverses sign in `D3`, `Fixed w=0.22` beats `SM-Gated` `17/0/3`, and a zero-geometry causal unigram cache (`204.814` PPL) beats the hybrid by `3.9×`. ASCII tokenizer PPLs are **NOT** comparable to Merity et al. |
| **`FV2` & `S3`** | `CONFIRMED` (`+0.0078` / `+0.0009` nats) | **REFUTED / WITHDRAWN AS CURVATURE CLAIM** | **Reverses sign across all 20 chunks** against BOTH val-tuned `Static R_w (lam=2.0, 512 cells — 3.42× fewer params!)` (standalone `-0.013763`, `0/0/20`, `p=1.91e-6`; in `KN-3` `-0.000619`, `2/0/18`, `p=1.91e-5`) AND DOF-matched flat `Static R_w (K_op=1,749, lam=35)` (standalone `-0.012116`, `0/0/20`, `p=1.91e-6`; in `KN-3` `-0.000187`, `7/0/13`, `p=0.189`). Random noise sectors reproduce `48.59%` of the locked gain (2-stage shrinkage artifact) and produce curvature norm `0.16895` (`3.38×` above the `0.05` gate on `20/20` seeds). **Retract `"Curved R_w(s) closes d427 D5"`!** |
| **`FV3`** | `CONFIRMED` (`+0.0295` nats, `20/0/0`) | **REFUTED / WITHDRAWN AS NPD FOLDING CLAIM** | Severe `W_in` vs `U_out` speaking/listening fiber mismatch causes `Unsupervised_NPD_RSuper` (`10.1180` NLL) to **lose on `20/20` chunks** to zero-recurrence `u_a[t-1]` alone (`9.6579`, `-0.4601` nats), fixed-fiber `flat_u` (`9.7516`, `-0.3664` nats), trivial `sal_ema_w` (`9.6355`, `-0.4825` nats), and `sal_ema_u` (`9.8411`, `-0.2769` nats)! Strongest locked control `NPD_NoRSuper` (`19/20` best) was omitted from `best_control_nll` (`1.90×` inflation: true 4-control contrast = `+0.015533`, `19/0/1`). Single constant span-independent `R_const` (`10.1169`) captures `106.6%` of `S9` and beats NPD on `12/0/8` chunks (`p=0.2455`). Drop `"100% unsupervised"`. |
| **`FV4`** | `CONFIRMED` (`+0.9970`, `20/0/0`) | **DOWNGRADED TO CONSTRUCTIVE EXISTENCE CHECK** | Analytically determined: `Z_tok[OP1]=Z_tok[OP2]=0` forces `max_swap_state_diff = 0.0` (`Base_Only`) and `1.99e-16..2.63e-16` (`SO(2)^120`) on `20/20` seeds (`0.0000` joint accuracy is an algebraic identity, not an empirical baseline). Hardcoded `"sweeps_exact_match": True` is **false**: `SO(2)^120` early-stopped at **sweep `1`** (`BoW = 0`) vs `35` for `FB`/`Rigid` on `5/5` seeds! `cal_d0` leaked `test_nouns` into `39.6%–47.9%` (`mean 43.9%`) of Depth-0 supervised sentences; clean zero-leak check (`n=5`) still yields `FB = 0.996` vs `Rigid = 0.006` (`Rigid+W_out = 0.010`), confirming constructive existence only. |
| **`FV5`** | `CONFIRMED` (`+0.0633`, `p_NB=0.0014`) | **FRAGILE / NARROWED TO PROJECTED RIDGE BASE** | Fiber is inert (`Base_Only >= FB` on both protocols). Canonical chain-level (`n=10`) `FB - Proc` fails `alpha = 0.05` (`t(9)=2.236, p=0.0522`; exact Wilcoxon `n=9` `p=28/512=0.0547`). Canonical query-weighted `FB` (`0.5297`) **loses to `Identity_Baseline` (`0.5344`) and `TransE` (`0.5380`)**, with below-chance `0.3725`/`0.4550` on the two largest chains! Order disambiguation trails shuffled null (`0.7091 < 0.7265`, `p=0.3866`). Invalid `D10` "conservative NB" proof **WITHDRAWN** (`50.13%` test / `80.25%` cal overlap -> `p_NB(0.80) = 0.0728`). Resampled McNemar (`p=2.89e-12`) violates independence; dev evaluation traversed `23` `fresh_test` nodes (`164` edges). TOST confirms `FB ≈ Ridge` within `±0.01` (`p_TOST = 0.0186`). **Positive clearance (`D9`):** `Z_L3_fc_lohe_g10` is strictly inductive (`train_shared=900`, `0` non-train edges) with `9/9` `FV5` Wikidata properties redacted! |
| **`FV6`** | `CONFIRMED` (`+0.0465` MRR, `20/0/0`) | **REFUTED AT FULL VOCABULARY SCALE** | Locked `d429_tasks.py:1783` evaluated strictly **64-way OOV-only** ranking, concealing a catastrophic collapse under true **`38,494`-way full-vocabulary retrieval** across all 20 seeds (`3,639` queries): `Whitened_Cfreq_Unrelaxed` drops `0.4969 -> 0.0173` MRR (**`28.70×` mean collapse**, median `31.10×`, max `1,629×`; median rank `9,130.1`), while `NaiveSpawn_Unwhitened` retains `0.4333` MRR (median rank `4.4`) and **beats Intact `25.03×` (`0/0/20`, `p=1.91e-6`)!** `Direct_SparseCC` ties `NaiveSpawn` in 64-way (`p=0.9854`), loses with raw queries (`p=0.0023`), collapses `5.89×` in full-vocab (`0.0766`), and takes `4.69 ms` median per single token. Eligible OOV count corrected from `781` -> **`1,449`** (`75.78%` `train==0`, `24.22%` hapax); `342` words reused across seeds (`4.60%` overlap); context harvesting (`62.3 ms` median) omitted from `<1 ms` timer; OOVs never enter the `FV1` LM. |

---

## 3. Consolidated Read-Only Diagnostic Receipts (`D1`–`D8`)

All receipts below are extracted programmatically from `reviews/crossfamily_r2_diagnostics.json` (`wall_time_s = 1920.74s`, `OMP_NUM_THREADS=1`, `max_workers=2`, `24/24` lock match verified before and after).

### `D1` — Clearance of Opus 5.5 `B1`: Verbatim `procrustes_gauge.py` Lock, Expanded AST & Runtime `sys.modules` Audit

- **Why Opus 5.5 Flagged `B1` (Bundle-Packing Defect, NOT Missing Locked Code):** Scanning `scratch/d429_opus55_bundle.txt` programmatically confirms the bundle script erroneously packed `external/d425_engine.py` (`52,345` chars) instead of `platonic_zero_nn/procrustes_gauge.py` (`28,945` bytes). Independently, `reviews/neon_xhigh_r1_review.md` audited `procrustes_gauge.py` directly on disk and verified `24/24` locks clean.
- **Verbatim On-Disk Receipt for `procrustes_gauge.py`:**
  - Path: `/Users/parzival/workspace/oneirocom/project89/coherence-lattice/platonic-manifolds/zero_nn/procrustes_gauge.py`
  - Actual SHA-256: `b1b07f4faa83782a84e5a577733be459d77df3d56e7faa29a757b692d8646640` (**EXACT MATCH** to `PREREG_LOCK.json`)
  - Size: `687` lines, `28,945` bytes; `15` top-level definitions (`fit_procrustes_orthogonal`, `real_schur_torus_basis`, `fit_abelian_torus_u1`, `fit_commuting_signed_orthogonal`, `fit_ridge_linear_operator`, `max_orthogonality_error`, `max_pairwise_commutator`, `fit_trigram_gauge_operators`, `transport_sentence_bidirectional_gauge`, `relax_spherical_nematic_batch_diagnostics`, `relax_spherical_nematic_batch`, `fold_sequence_with_r_super`, etc.).
- **Expanded AST Audit (`12` locked executed `.py` files + `reviews/run_crossfamily_diagnostics.py` = `13` files):**
  - Ban list expanded beyond `check_seed_disjointness.py` to explicitly include `mlx`, `autograd`, `optax`, `flax`, `scipy.optimize`, `chainer`, `mxnet`, `paddle`, `cupy`, `lightgbm`, `xgboost`, `catboost`, `theano`, `cntk`.
  - Result: **`0` bare `ast.Assert` statements**, **`0` AST violations** across all `13` files (`native_check_seed_disjointness_ast.clean = True`).
- **Live Subprocess `sys.modules` Audit (`import d429_engine` + `verify_all_organ4c_invariants()`):**
  - `invariants_passed = True`, `488` total modules loaded.
  - Non-stdlib top-level modules: ONLY `["charset_normalizer", "cython_runtime", "d425_data", "d429_data", "d429_engine", "numpy", "scipy"]` plus the 4 isolated `_pm_zero_nn` modules (`causal_nematic`, `nematic_lohe`, `procrustes_gauge`, `sparse_coherence_capital`).
  - `scipy` submodules loaded: strictly `scipy.linalg` and `scipy.sparse` (+ `scipy._lib`, `scipy.version`) — **ZERO `scipy.optimize`**, **ZERO `scipy.sparse.csgraph`**, **`ml_autograd_opt_runtime_hits = []`** (`zero_ml_autograd_opt_confirmed = True`).
  - *Honest minor disclosure (`m13`):* Python/NumPy/SciPy internals transitively load stdlib `heapq` and `pickle` (and `ProcessPoolExecutor` in `run_d429.py` uses IPC pickling), so `"zero pickle at runtime"` is imprecise; zero user-code imports of `pickle` or `heapq` exist in any of the `12` files.
- **Status of Opus 5.5 `B1`:** **CLEARED.**

---

### `D2` — `FV1` All-20-Chunk `<unk>` Breakdown, 3-Discount Modified KN (`MKN-3/4`), Zero-Geometry `log_uni` & Unigram Cache

- **Exact Corpus `<unk>` Rates (`V = 38,429` words + `<unk>` = `38,430`):**
  - `train`: `1.2944%` (`cov = 0.987056`), `validation`: `4.0291%` (`cov = 0.959709`), `test` (all `231,466` tokens): `4.6456%` (`cov = 0.953544`).
  - Evaluated `test` continuation positions (`231,404`): **`10,740` (`4.6412%`) `<unk>` targets**, **`220,664` (`95.3588%`) strictly in-vocab targets**, and `20,753` (`8.9683%`) `<unk>`-in-context positions.
- **3-Discount Chen–Goodman Modified KN Discounts (Train-Only, Continuation Counts on Backoff Levels, `max_norm_err = 6.661e-16`):**
  - `bi_cont`: `(D1=0.73813, D2=1.15482, D3+=1.46654)` | `tri_raw`: `(0.84355, 1.26413, 1.42186)` | `tri_cont`: `(0.87227, 1.25979, 1.45663)` | `quad_raw`: `(0.92378, 1.41291, 1.49295)`.

| Arm (All `20` Disjoint WT2 `test` Chunks, `V = 38,430`) | All `231,404` NLL / PPL | All Top-1 / MRR | `<unk>` Target `10,740` NLL / PPL | **In-Vocab Non-`<unk>` `220,664` NLL / PPL** | In-Vocab Top-1 / MRR | Share of `FV1` `Hybrid−KN3` Gain (`+0.099487`) |
|---|---:|---:|---:|---:|---:|---:|
| **`ZeroGeom: MKN-3 + Unigram Cache` (val `lam=0.20, dec=0.995`)** | **`5.317181 / 203.809`** | `0.191583 / 0.283100` | `3.530470 / 34.140` | **`5.404142 / 222.325`** | `0.192143 / 0.277890` | — (beats `Hybrid` `20/0/0`) |
| **`ZeroGeom: KN-3 + Unigram Cache` (val `lam=0.20, dec=0.995`)** | **`5.322102 / 204.814`** | `0.191176 / 0.282906` | `3.530927 / 34.156` | **`5.409281 / 223.471`** | `0.191758 / 0.277881` | **`388.29%`** (`-0.2928` vs `Hybrid`, `20/0/0`) |
| `Hybrid_CurvedRws_KN4_SM` | `5.588742 / 267.399` | `0.195671 / 0.285582` | `4.063396 / 58.172` | `5.662983 / 288.006` | `0.198333 / 0.284637` | — (`-17.901` PPL vs `MKN-4`, `20/0/0`) |
| `Hybrid_CurvedRws_KN3_Fixed (w=0.22)` | `5.607601 / 272.490` | `0.192248 / 0.281825` | `4.086380 / 59.524` | `5.681641 / 293.431` | `0.194042 / 0.280260` | `101.32%` (beats SM NLL `17/0/3`) |
| `Hybrid_CurvedRws_KN3_SM` (`FV1` Intact) | `5.608912 / 272.847` | `0.192451 / 0.282090` | `4.074339 / 58.812` | `5.683601 / 294.006` | `0.194277 / 0.280552` | **`100.00%`** (`-19.035` PPL vs `MKN-3`, `20/0/0`) |
| `Hybrid_StaticRw_KN3_SM` (`lam=35`) | `5.609854 / 273.104` | `0.192330 / 0.281965` | `4.074329 / 58.811` | `5.684590 / 294.297` | `0.194146 / 0.280423` | **`99.05%`** (curvature = `0.95%`, `0.257` PPL) |
| `Hybrid_ReqI_KN3_SM` | `5.621540 / 276.315` | `0.192404 / 0.281850` | `4.073979 / 58.790` | `5.696862 / 297.931` | `0.193869 / 0.279937` | `87.31%` |
| `Hybrid_StaticAtlas_KN3_Val (U_out only)` | `5.623919 / 276.973` | `0.192045 / 0.281547` | `4.056638 / 57.780` | `5.700201 / 298.928` | `0.193484 / 0.279393` | **`84.92%`** |
| **3-Discount Modified `MKN-4`** | **`5.653541 / 285.300`** | `0.193039 / 0.282817` | `4.034005 / 56.487` | `5.732366 / 308.699` | `0.195614 / 0.281816` | Closes `48.28%` of `S1` PPL gap |
| `ZeroGeom: 0.85*log(KN3) + 0.15*log_uni` (val-tuned) | `5.656163 / 286.049` | `0.191198 / 0.281098` | `3.913048 / 50.051` | `5.741003 / 311.377` | `0.192052 / 0.277867` | **`52.51%`** (ZERO geometry!) |
| `ZeroGeom: 0.90*log(KN3) + 0.10*log_uni` | `5.661969 / 287.715` | `0.191250 / 0.281038` | `3.956666 / 52.283` | `5.744968 / 312.614` | `0.192211 / 0.278349` | **`46.67%`** (ZERO geometry!) |
| **3-Discount Modified `MKN-3`** | **`5.676348 / 291.882`** | `0.189837 / 0.279297` | `4.046268 / 57.184` | `5.755687 / 315.982` | `0.191531 / 0.277636` | Closes `33.31%` of `FV1` PPL gap |
| `TRUE_Interp_KN4` (single-D locked) | `5.693481 / 296.925` | `0.191980 / 0.281712` | `4.078618 / 59.064` | `5.772078 / 321.205` | `0.194377 / 0.280828` | — |
| `TRUE_Interp_KN3` (single-D locked control) | `5.708399 / 301.388` | `0.189625 / 0.278968` | `4.081576 / 59.239` | `5.787578 / 326.222` | `0.191277 / 0.277449` | `0.00%` |
| `Unigram_Prior` | `6.861589 / 954.883` | `0.069333 / 0.144856` | `4.366480 / 78.766` | `6.983029 / 1078.180` | `0.072708 / 0.146499` | — |

- **`<unk>` Attribution Receipt:** `<unk>` target positions contribute only **`0.34%`** (`+0.007237` nats on `4.64%` of tokens) of `Hybrid - KN3`, whereas strictly **in-vocab targets contribute `99.66%`** (`+0.103977` nats, `-32.216` PPL on `220,664` positions). Paired 20-chunk tests vs upgraded MKN: `Hybrid_KN3 vs MKN-3 = +0.067730 ± 0.013013` (`20/0/0`, `p = 1.9073e-06`), `Hybrid_KN4 vs MKN-4 = +0.065069 ± 0.012339` (`20/0/0`, `p = 1.9073e-06`), `Hybrid_KN3 vs MKN-4 = +0.045341` (`19/0/1`, `p = 3.8147e-06`).

---

### `D3` — `B2` `FV2` & `S3` Full All-20-Chunk Falsification Sweep (Curved `R_w(s)` Refuted)

- **Validation-Only `lam_stat` Tuning (`val_chunks_20[:4]`, `N = 38,349`, dev seed `42901`):** `lam=35.0` (`6.282484`) -> `20.0` (`6.274830`) -> `10.0` (`6.267934`) -> `5.0` (`6.263829`) -> **`2.0` (`6.261069`)** -> `1.0` (`6.260046`) -> `0.5` (`6.259761`). Locked `lam_stat = 35.0` severely over-regularized `Static R_w`.
- **All-20-Chunk Paired Falsification Table (`231,404` positions, parity vs `results_d429.json` = `0.0`):**

| Arm / Contrast (All `20` Disjoint WT2 `test` Chunks) | Fitted Cells / DOF | Standalone Chunk Mean NLL (TW PPL) | Standalone Δ vs `Curved` (W/T/L, Exact Wilc `p`) | In-`KN3` (SM) Chunk Mean NLL (TW PPL) | In-`KN3` Δ vs `Curved` (W/T/L, Exact Wilc `p`) |
|---|---|---:|---|---:|---|
| **`Static R_w (val lam=2.0, ZERO curvature!)`** | **`512` (`1.03M`, `3.4×` fewer!)** | **`6.270908` (`524.538`)** | **`Curved` LOSES `-0.013763` (`0/0/20`, `1.91e-6`)** | **`5.621056` (`272.676`)** | **`Curved` LOSES `-0.000619` (`2/0/18`, `1.91e-5`)** |
| **`Static R_w (DOF-matched K_op=1,749, lam=35, ZERO curv!)`** | **`1,749` (`3.53M`, matched)** | **`6.272556` (`525.541`)** | **`Curved` LOSES `-0.012116` (`0/0/20`, `1.91e-6`)** | **`5.621489` (`272.800`)** | **`Curved` LOSES `-0.000187` (`7/0/13`, `0.1893`)** |
| `Curved R_w(s)` (`d429` Locked, `K_op=512, K=4`) | `1,746.3` (`3.53M`) | `6.284672` (`531.863`) | Reference (`0.0`) | `5.621676` (`272.847`) | Reference (`0.0`) |
| `Random-Sector` (`rand_sec`, **PURE NOISE**, 2-stage) | `2,048` (`4.13M`) | `6.288673` (`534.113`) | Beats `stat35` `+0.003782` (`20/0/0`, **`48.59%` of `FV2`**!) | `5.622341` (`273.035`) | Beats `stat35` `+0.000251` (`20/0/0`, `27.4%` of `S3`) |
| `Static R_w` (`d429` Locked Control, `lam=35`) | `512` (`1.03M`) | `6.292455` (`536.170`) | `Curved` wins `+0.007783` (`20/0/0`, `1.91e-6`) | `5.622592` (`273.104`) | `Curved` wins `+0.000916` (`20/0/0`, `1.91e-6`) |
| `Curved_1Stage` (shrinks to `R_glob`, NO 2-stage bias) | `1,746.3` (`3.53M`) | `6.314465` (`548.117`) | Loses to `stat35` `-0.022010` (`0/0/20`, `1.91e-6`) | `5.623765` (`273.424`) | Loses to `stat35` `-0.001173` |

- **Fixed `w=0.22` Hybrid Check:** `Static R_w (lam=2.0)` (`272.304` PPL) ALSO beats `Curved R_w(s)` (`272.490` PPL) by **`-0.000666` nats (`2/0/18`, `p = 2.670e-05`)**, and `Static R_w (K_op=1,749)` (`272.472` PPL) yields `-0.000082` (`8/0/12`, `p = 0.4980`).
- **Tautological Curvature Gate Exposed:** Pure random noise sectors yield `mean_word_curvature_fro = 0.16895` (`[0.16782, 0.16989]`) vs locked `0.31721` (`[0.31625, 0.31798]`) — exceeding the `> 0.05` gate threshold by **`3.38×` on `20/20` seeds** purely from finite-sample noise! (True spectral sectors do retain a small residual `+0.004001` nats over `rand_sec` standalone, `18/0/2`, `p = 1.68e-4`, and `+0.000665` in `KN-3`, `19/0/1`, `p = 5.72e-6`, but cannot overcome flat `Static R_w` under fair regularization or fair DOF.)

---

### `D4` — `B3` `FV3` Full All-20-Chunk Falsification Sweep (`4,970` Real `5–30` Token WT2 LR Deps — Refuted)

- **Excluded Strongest Control (`1.90×` Inflation):** `NPD_NoRSuper` beats all three controls included in `best_control_nll` on **`19/20` seeds**. Including all 4 controls drops `FV3` from `+0.029460 ± 0.012494` (`20/0/0`) to **`+0.015533 ± 0.010141` (`19/0/1`, exact Wilcoxon `p = 3.8147e-06`)** — exact inflation factor **`1.8966×`**.
- **All-20-Chunk Falsification Table (`4,970` targets, parity vs `results_d429.json` = `0.0`):**

| `FV3` Arm / Missing Control (`4,970` Real WT2 `5–30` Tok LR Deps) | 20-Chunk Mean NLL ± SD | Token-Weighted NLL | Mean MRR | Median Rank | `NPD` Gain vs Arm (`Arm − NPD`, W/T/L, Exact Wilc `p`) |
|---|---:|---:|---:|---:|---|
| **`sal_ema_w` (Trivial salient EMA in `W_in`, NO folding, NO `R_super`!)** | **`9.635480 ± 0.401413`** | **`9.552325`** | `0.003578` | `1604.1` | **`NPD` LOSES `-0.482504` (`0/0/20`, `1.91e-6`)** |
| **`static_ut` (`u_a[t-1]` ALONE — ZERO recurrence, ZERO folding!)** | **`9.657876 ± 0.414079`** | **`9.592979`** | **`0.005330`** | `1819.6` | **`NPD` LOSES `-0.460108` (`0/0/20`, `1.91e-6`)** |
| **`flat_u` (Flat recurrence fixed to `U_out` speaking fiber, NO folding!)** | **`9.751611 ± 0.407225`** | **`9.689162`** | `0.003803` | `1829.7` | **`NPD` LOSES `-0.366373` (`0/0/20`, `1.91e-6`)** |
| **`sal_ema_u` (Salient EMA in `U_out`, NO folding, NO `R_super`!)** | **`9.841122 ± 0.419572`** | **`9.758646`** | `0.003545` | `1782.9` | **`NPD` LOSES `-0.276862` (`0/0/20`, `1.91e-6`)** |
| **`npd_r_const` (Single constant span-independent `R_const`!)** | **`10.116936 ± 0.394759`** | **`10.046213`** | `0.002508` | `1894.1` | **`NPD` LOSES `-0.001048` (`8/0/12`, `0.2455`; `106.6%` of `S9`!)** |
| `Unsupervised_NPD_RSuper` (`d429` Intact, `W_in` fiber mismatch) | `10.117984 ± 0.398506` | `10.046939` | `0.002510` | `1890.1` | Reference (`0.0`) |
| `NPD_NoRSuper` (`R_super = I`, **omitted from `BestControl`**!) | `10.133869 ± 0.396526` | `10.062364` | `0.002500` | `1894.9` | `+0.015885` (`19/0/1`, `3.81e-6`) |
| `SpanDeletion` (`d429` reported `"BestControl"`) | `10.147444 ± 0.397980` | `10.076038` | `0.002489` | `1912.0` | `+0.029460` (`20/0/0`, `1.91e-6`) |
| `RandomBoundary_RSuper` | `10.267620 ± 0.413578` | `10.195462` | `0.002295` | `1972.1` | `+0.149636` (`20/0/0`, `1.91e-6`) |
| `RandomBoundary_NoRSuper` (missing factorial cell) | `10.286548 ± 0.412176` | `10.213583` | `0.002282` | `1968.5` | `+0.168564` (`20/0/0`, `1.91e-6`) |
| `Unigram_Prior` (on these `4,970` targets) | `10.326316 ± 0.183449` | `10.308517` | — | — | `+0.208331` (`15/0/5`, `0.00271`) |
| `Flat_Recurrent` (`flat_w`, broken `W_in` + fast decay `0.65`) | `10.328241 ± 0.416532` | `10.255405` | `0.002313` | `2026.9` | `+0.210257` (`20/0/0`, `1.91e-6`) |
| `Hybrid_CurvedRws_KN3_SM` (on these `4,970` targets) | `10.349356 ± 0.334472` | `10.302649` | — | — | `+0.231372` (`17/0/3`, `6.29e-5`) |
| `MKN-3` / `TRUE_Interp_KN3` (trigram-blind by target selection) | `10.537796` / `10.741721` | `10.4994` / `10.7026` | — | — | — |

- **`R_cls` Near-Identity Receipt:** Across all 20 seeds, `||R_cls[k] - I||_F` averages only `0.02216` (`min 0.00170`, `max 0.23675`); a single span-independent `R_const` (`||R_const - I||_F = 0.13987`) beats `NPD_NoRSuper` on **`20/0/0` chunks (`+0.016933` nats, `p = 1.91e-6`)** and matches/beats composed `R_super` (`106.60%` of `S9`).

---

### `D5` — `FV4` Constructive Existence Check, Actual Sweep Counts & Clean Zero-Leak Audit

- **Analytic Determination (`max_swap_state_diff` across all 20 fresh seeds from `results_d429.json`):**
  - `Base_Only_Contractive`: **`0.0` identically on `20/20` seeds** (`min = 0.0, max = 0.0`).
  - `Base + DOFMatched_SO(2)^120`: **`1.990e-16` to `2.634e-16`** (mean `2.294e-16`) on `20/20` seeds — because `Z_tok[OP1] == Z_tok[OP2] == 0`, any commuting operator family maps minimal pairs `(OP1 OP2)` and `(OP2 OP1)` to the identical final vector (`0.0000` joint accuracy is an algebraic identity!).
  - `FiberBundle`: `2.544..2.814` (mean `2.703`); `Rigid_O(16)`: `2.421..3.092` (mean `2.690`).
- **Actual Sweep Counts Falsify `"sweeps_exact_match": True` (`n = 5` seeds `42911..42915`, cap = `35`):**
  - `FiberBundle = 35` sweeps, `Rigid_O(16) = 35` sweeps, **`Base + SO(2)^120 = 1` sweep (early-stopped at sweep 1 on `5/5` seeds!)**, `Base_Only (BoW) = 0` sweeps. `"sweeps_exact_match": True` (`d429_tasks.py:1161`) was a hardcoded literal; `REPORT.md:106` (`"All arms trained at exact matched 35 sweeps"`) is **retracted**.
- **`cal_d0` `test_nouns` Leak Across All 20 Seeds & Clean Zero-Leak Verification (`n = 5`):**
  - Locked `cal_d0` (`240` Depth-0 sentences) leaked `test_nouns` into **`95–115 / 240` (`39.58%–47.92%`, mean `43.85%`)** of supervised calibration sentences (`104–136` token occurrences per seed, mean `120.85`; `cal_rc` had `0` leaks), contradicting prior `REPORT_ADDENDUM.md` `D7`.
  - Filtering `cal_fit` strictly to **zero `test_nouns`** (`445–461` clean sentences on seeds `42911..42915`) still gives **`FiberBundle = 0.9960`** (`1.00, 1.00, 0.98, 1.00, 1.00`) vs **`Rigid_O(16) = 0.0060`** (`0.02, 0.00, 0.00, 0.00, 0.01`) and **`Rigid_O(16) + ridge readout W_out = 0.0100`** (`0.03, 0.00, 0.00, 0.00, 0.02`). Thus `FV4` is retained strictly as a **constructive existence check**, NOT an empirical confirmatory hypothesis in the Holm family.

---

### `D6` — `FV5` Wikidata `Z_math` Deep Statistical, Overlap, TOST & `Z_L3` Provenance Audit

- **Canonical Chain-Level Inference (`n = 10` chains — the real generalization unit):**
  - `FB - Proc`: `7` wins / `1` tie / `2` losses; mean = `+0.067500 ± 0.095481`; paired **`t(9) = 2.2356`, two-sided `p = 0.05222`** (fails `alpha = 0.05`!); exact Wilcoxon on `9` nonzero chains: **`p = 28/512 = 0.05469`** (fails `alpha = 0.05`!).
- **Undisclosed Canonical Query-Weighted Reversal (`2,177` queries):**
  - `Additive_TransE` (`0.5380`) > `Identity_Baseline` (`0.5344`) > `Base_Only` (`0.5316`) > **`FiberBundle` (`0.5297`)** > `Unconstrained_Ridge` (`0.5245`) > `Z_NULL_Haar` (`0.5237`) > `Rigid_O(64)` (`0.4819`).
  - `FB - Identity = -0.004702`; `FB - TransE = -0.008278`; `FB - Base_Only = -0.001931`.
  - Below-chance canonical chains: `P27->P150->P47` (`n=415`: `FB = 0.3725`, `Identity = 0.4925`, `TransE = 0.5100`) and `P27->P47->P150` (`n=530`: `FB = 0.4550`, `Proc = 0.4850`, `Identity = 0.5125`, `TransE = 0.5025`). Meanwhile `P495` chains carry only `474 / 2,177 = 21.77%` of canonical queries but `40.0%` of unweighted chain weight.
- **Order Disambiguation (`n = 574` canonical pairs):** `FB = 0.7091` is **below** `shuffled_query_null = 0.7265` (McNemar `b = 49, c = 59, p = 0.3866`) — zero query-specific order signal.
- **20-Split Overlap & Withdrawal of `D10` "Conservative NB" Proof:**
  - Across the 20 splits (`1,345` fixed base entities + 50/50 split of `1,761` `fresh_test` entities; `33` shared hubs, `109` tails): mean pairwise **test-set overlap = `50.13%`** (`[46.88%, 53.35%]`), mean pairwise **cal-set overlap = `80.25%`** (`[78.97%, 81.53%]`).
  - Therefore prior `D10`'s claim that `test_frac = 0.50` is conservative relative to implied `0.2836` is **mathematically wrong and WITHDRAWN** (as are `REPORT.md`'s `Exact Sign p = 1.907e-6`, `D5`'s naive bootstrap CI `[+0.0565, +0.0706]`, and the resampled-with-replacement pooled McNemar `p = 2.89e-12` drawn from `400` pairs per chain including a `76`-query chain!).
  - **Nadeau–Bengio `rho` Sensitivity (`mean = +0.063250, sd = 0.016547`):**

| Assumed Split Correlation `rho` | NB Inflator `1/20 + rho/(1-rho)` | `SE_NB` | `t(19)` | Two-Sided `p_NB` | 95% CI | Sig (`< 0.05`) |
|---:|---:|---:|---:|---:|---|---|
| `0.50` (locked) | `1.0500` | `0.016956` | `3.7303` | `0.001418` | `[+0.0278, +0.0987]` | Yes |
| `0.60` | `1.5500` | `0.020601` | `3.0703` | `0.006299` | `[+0.0201, +0.1064]` | Yes |
| `0.70` | `2.3833` | `0.025545` | `2.4760` | `0.022867` | `[+0.0098, +0.1167]` | Yes |
| `0.75` | `3.0500` | `0.028898` | `2.1887` | `0.041308` | `[+0.0028, +0.1237]` | Yes |
| **`0.80`** | **`4.0500`** | **`0.033300`** | **`1.8994`** | **`0.072803`** | **`[-0.0064, +0.1329]`** | **NO** |
| `0.85` | `5.7167` | `0.039563` | `1.5987` | `0.126382` | `[-0.0196, +0.1461]` | NO |

- **TOST Equivalence (`FB` vs `Unconstrained_Ridge`, `S11 = -0.000087 ± 0.004317`) & Effective DOF:**
  - Formal TOST at conservative NB `SE = 0.004423`: **equivalent within `±0.01`** (`p_TOST = 0.01858 < 0.05`) and `±0.02` (`p_TOST = 0.00012`), NOT within `±0.005` (`p_TOST = 0.1403`). (Under naive paired-t `SE = 0.000965`: equivalent at `±0.005`, `p = 3.26e-5`.)
  - Effective DOF (`tr(H) * dim_out`) on canonical calibration edges is far below nominal entry counts (`4,096` / `3,192`): e.g. `P27` (`302` edges): Ridge `1,506.2` vs Base-48 `1,129.7`; `P495` (`34` edges): Ridge `422.1` vs Base-48 `316.6`; `P150` (`27` edges): Ridge `225.9` vs Base-48 `169.5`.
- **Dev `fresh_test` Traversal Disclosure (`DEV_SEEDS = 42901..42906`):** Although `0` `fresh_test` entities entered dev `cal_set` or `te_set`, global `cand_ids` contained **`43` `fresh_test` entities**, and `_reach(u, chain)` traversed **`23` `fresh_test` nodes** and **`164` edges incident to `fresh_test`** across `1,252` dev `(seed, chain, query)` evaluations — contradicting `run_d429.py:8`'s docstring.
- **Provenance of `zero_nn_manifolds_v4_frozen.npz` (`Z_L3_fc_lohe_g10`) — CLEARS Opus 5.5 `D9` Transductive Escalation:**
  - Frozen `2026-11-27T01:41:19Z` (SHA-256 `ee0a543f…`) by `build_e6_v4_manifolds.py`.
  - **Strictly inductive on `train_shared` (`n = 900` items):** vocabulary, IDF, k-NN graph, banlist, and Nematic Lohe bath were fitted exclusively on `train_shared` (`0` non-train-to-non-train edges); `fresh_test` entities were settled independently against the frozen train bath.
  - **All `9/9` `FV5` Wikidata evaluation properties (`P17, P27, P47, P112, P131, P150, P463, P495, P530`) were REDACTED** inside the `74`-property `FAIL_CLOSED_WD_PROPS` banlist (`0/9` unredacted; `wd_hit_rate = 0.0%`). Residual Wikipedia lexical hit rate in `v4_frozen_provenance.json` is `159 / 1,775 = 8.96%`.

---

### `D7` — `B1` `FV6` Full 20-Seed `38,494`-Way Full-Vocab Retrieval Audit & True `1,449` OOV Breakdown (Refuted)

- **Full 20-Seed `64`-Way OOV-Only vs True `38,494`-Way Full-Vocabulary Retrieval (`3,639` queries, parity vs `results_d429.json` = `0.0`):**

| `FV6` Arm (All `20` Fresh Seeds, `3,639` Queries) | Locked `64`-Way OOV-Only (Top-1 / Top-5 / MRR) | **True `38,494`-Way Full-Vocab (Top-1 / Top-5 / MRR)** | Full-Vocab Median Rank | MRR Collapse (`64w / 38,494w`) | Full-Vocab Δ vs `NaiveSpawn` (W/T/L, Exact Wilc `p`) |
|---|---:|---:|---:|---:|---|
| **`NaiveSpawn_Unwhitened` (Control)** | `0.3326 / 0.5690 / 0.4503` | **`0.3217 / 0.5516 / 0.4333`** | **`4.4`** | **`1.04×`** | Reference (`0.0`) |
| `Direct_SparseCC_FrozenBath (PMIq)` | `0.3218 / 0.5923 / 0.4509` | `0.0537 / 0.0964 / 0.0766` | `2,233.6` | `5.89×` | **LOSES `-0.356736` (`0/0/20`, `1.91e-6`)** |
| `Direct_SparseCC_FrozenBath (rawq)` | `0.2732 / 0.5661 / 0.4115` | `0.0491 / 0.0923 / 0.0711` | `3,016.9` | `5.79×` | **LOSES `-0.362255` (`0/0/20`, `1.91e-6`)** |
| **`Whitened_Cfreq_Unrelaxed` (`FV6` Intact)** | `0.3825 / 0.6137 / 0.4969` | **`0.0152 / 0.0187 / 0.0173`** | **`9,130.1`** | **`28.70×` (`11×–1,629×`)** | **LOSES `-0.415996` (`0/0/20`, `1.91e-6`; `25.03×` worse!)** |
| `Whitened_Cfreq_NematicRelaxed` | `0.3549 / 0.5838 / 0.4689` | `0.0110 / 0.0148 / 0.0129` | `15,670.5` | `36.25×` | Catastrophic collapse |
| `Random_OOV_Null` | `0.0132 / 0.0825 / 0.0740` | `0.0000 / 0.0000 / 0.00003` | `35,911.5` | `2,167.8×` | Floor |

- **Per-Seed Collapse & Physics-Arm Null Receipt:** Across the 20 seeds, `Whitened_Cfreq_Unrelaxed` collapses by `11.02×` (min), `31.10×` (median), `28.70×` (ratio of means), up to **`1,629.05×` (max)**; `NaiveSpawn` beats it by **`25.03×`** overall (median `27.52×`, range `9.02×..1,392.62×`). Even inside 64-way OOV-only ranking, `Direct_SparseCC (PMIq)` ties `NaiveSpawn` (`+0.000514`, `9/0/11`, `p = 0.9854`), `Direct_SparseCC (rawq)` loses (`-0.038869`, `3/0/17`, `p = 0.002325`), and nematic relaxation hurts (`-0.027938`, `3/0/17`, `q = 7.55e-5`).
- **Correction of Prior Addendum `D6/D13` Factual Error (`781` -> `1,449` Eligible OOVs):**
  - Actual eligible `test_raw` OOV pool (`len(oov_occ[w]) >= 2`, matching `d429_tasks.py:1651` & `results_d429.json`): **`1,449` words** (`0` overlap with `V = 38,429` in-vocab words):
    - Strictly `train_count == 0`: **`1,098` (`75.78%`)** (64-way query MRR: `Whitened 0.5144` vs `Naive 0.4616`, `+0.0528` across `2,850` queries)
    - Train hapax (`train_count == 1`, absorbed into `<unk>`): **`351` (`24.22%`)** (64-way query MRR: `Whitened 0.4855` vs `Naive 0.4656`, `+0.0199` across `789` queries — confirms zero hapax leakage!)
  - Surface classification of the `1,449` OOVs (against raw untokenized `wikitext-test.arrow`): `1,395` (`96.27%`) pure ASCII alphabetic, `27` (`1.86%`) non-ASCII split fragments only (e.g. `antropolog`, `filipovi`, `nchez`, `souffl`, `tenochtitl`; 64-way MRR `0.6060`), `23` (`1.59%`) numeric (`0.2809`), `4` (`0.28%`) mixed.
  - Prior `opus46_r1_diagnostics.json` (`D6/D13`) erroneously filtered `test_raw_count >= 3` without checking context windows, reproducing `781` (`601 = 76.95%` / `180 = 23.05%`) — formally retracted here.
- **Cross-Seed OOV Reuse (`20 × 64 = 1,280` draws):** `840` unique words drawn, **`342` words reused across `2–5` seeds**, mean pairwise overlap = **`4.60%`** (max `10.94%`), violating exact Wilcoxon cross-seed independence.
- **Complete Latency & Context-Harvesting Disclosure:**
  - `Whitened_Unrelaxed` (`n = 1,280`): p50 `0.0334 ms`, mean `0.0376 ms`, p99 `0.0972 ms`, max `0.4006 ms`.
  - `Whitened_Relaxed` (`n = 1,280`): p50 `0.2772 ms`, mean `0.2893 ms`, p99 `0.4869 ms`, max `0.6864 ms`.
  - `Direct_SparseCC` amortized (`batch=64`, `n = 20`): p50 `0.3254 ms/tok`, mean `0.3332 ms/tok`, max `0.3909 ms/tok` — **single-token `Direct_SparseCC` (`n = 160`): p50 `4.6923 ms`, mean `4.9050 ms`, p99 `7.7631 ms`, max `8.5363 ms` (exceeds `< 1 ms` per single token!)**.
  - **Untimed OOV Context Harvesting (`oov_occ` scan per seed, `n = 20`):** p50 `62.27 ms`, mean `131.44 ms`, p99 `510.86 ms`, max `552.25 ms` (excluded from reported `< 1 ms` insertion latency).

---

### `D8` — Transparent Classification of All `19` Deterministic Gates, Framing Repairs & Provenance

- **19/19 Gates Reclassified as Implementation Sanity Checks (NOT Empirical Validation):**
  - **`14/19` `true_by_construction`** (`full_vocab_size_ge`, `all_coherence_capital_monotone`, `fv1_max_prob_norm_err_lt`, `fv2_mean_word_curvature_fro_gt`, `fv3_n_r_super_applied_total_gt`, `fv4_dof_exact_match`, `fv4_comm_max_commutator_fro_lt`, `fv4_fb_min_of_max_commutator_fro_gt`, `fv4_max_base_spec_norm_le`, `fv5_orth_split_err_lt`, `fv5_max_base_spec_norm_le`, `fv6_anchor_drift_exact`, `fv6_inter_query_drift_exact`, `fv6_lyapunov_violations_total`).
  - **`2/19` `numerical_identity`** (`max_orth_err_all_lt = 3.121e-13 < 1e-12`, `fv6_mdl_telescoping_err_lt = 1.421e-13 < 1e-12`).
  - **`3/19` `hygiene_check`** (`zero_bare_asserts_all_executed_files`, `pure_physics_ast_clean_all_executed_files`, `py_vs_pyo_bit_exact`).
- **Required Framing Repairs:**
  1. **Reword `"Zero-NN"` -> `"No Autograd Framework, No SGD"`:** `FV1` is a log-bilinear LM (`beta * q @ W_in.T + log_uni`) over SPPMI-factorized embeddings, and `FV3`/`FV4` optimize sequential recurrences via hand-coded reverse-mode linear adjoints (`b <- b R^T`, i.e., manual BPTT + polar projection + line search).
  2. **Disconnected Rungs:** `FV1` does not incorporate `FV3`'s NPD folding, `FV4`/`FV5`'s `Base x Fiber` decomposition, or `FV6`'s online OOV insertion; the six rungs are separate modular experiments rather than a single integrated engine.
  3. **Sequential Confirmatory Reuse & Misnomers:** `FV1, FV2, FV3, FV5, FV6` represent a third confirmatory look (`d425 -> d427 -> d429`) on the same frozen splits; `"SM-Gated"` in `FV1` and `P_sal` in `FV3` use fixed precision matrices (no rank-1 Sherman–Morrison updates); `"curvature"` in `FV2` is sector-conditioned rotation divergence (no holonomy loop); `fv1_max_prob_norm_err` checks continuous/hybrid arms on `3` batches/seed (KN on every batch); study ID `"50k"` has `V = 38,430`; `PREREG_LOCK.json:291` hardcodes an ephemeral worktree path for `d425_data.py` (currently matching SHA-256 `bda1daae…`).
- **Compute, BLAS & Git Provenance Receipt:**
  - Environment: Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, `macOS-15.6.1-arm64-arm-64bit`, BLAS & LAPACK = Apple `accelerate`.
  - Git history (`foundation`): pre-fresh lock commit `98e93c8b2fc3a44d9cb7423514c2221e3c2e72d0` (`2026-11-30T03:25:56-07:00`) -> confirmatory commit `3d79093f2fe4307a6d0801d4ed3e45d8f39b0de0` (`2026-11-30T04:14:58-07:00`); `git diff 98e93c8b2` on all locked `.py` / `PREREG_LOCK.json` = **empty (`""`)**.
  - Read-only `platonic-manifolds` HEAD: `e0084545ea239b8a0aed004d4caa49bf536fcf5d` (`dirty = False`).

---

## 4. Final Post-Repair Cryptographic Lock & Hygiene Receipt

- **`PREREG_LOCK.json` Verification:** **`ALL MATCH (24/24)`**, `mismatches = []`, SHA-256 = `321b50e55cec93aac88924e3b311f8613606a05597a3405f7d0b06d291f7e5c2`.
- **Expanded Pure-Physics AST Hygiene (All `12` Locked Executed `.py` Files + `reviews/run_crossfamily_diagnostics.py`):** `0` bare `ast.Assert`s, `0` forbidden imports/submodules/identifiers (including `mlx`, `autograd`, `optax`, `flax`, `scipy.optimize`), `live sys.modules` ML/autograd/opt hits = `[]`.
- **Superseding Study Verdict:** **`MAJOR_ISSUES` (`1` Surviving Scope-Calibrated [`FV1`], `1` Fragile/Narrowed [`FV5`], `1` Constructive Existence Check [`FV4`], `3` Refuted/Withdrawn Mechanism Claims [`FV2/S3`, `FV3`, `FV6`]; `D1` Clears `procrustes_gauge.py` `B1`; `D6` Clears `Z_L3` `D9`; Prior `opus-4-6` R1 `PASS` Formally Withdrawn & Superseded).**
