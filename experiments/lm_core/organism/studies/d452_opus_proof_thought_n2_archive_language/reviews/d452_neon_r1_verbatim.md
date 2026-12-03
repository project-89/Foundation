# Independent R1 Hostile Forensic Audit — Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`)

**VERDICT:** **`APPROVE_WITH_SCOPING`** — **`0` Blockers / `0` Majors / `5` Minors (Scoping & Hygiene)**
**Rung Credit Verified:** **`4/4`** (`W24-1`, `W24-2`, `W24-3`, `W24-4`)
**Worktree / HEAD:** `/Users/parzival/workspace/oneirocom/project89/wt-d452-opus-proof-tnal` @ `c0feb29ab` (read-only hygiene verified: `git status --short --ignored` empty, `0` `__pycache__`/`.pyc` files created).

---

## 1. Custody, Lock, Dual-Seed Parity, Determinism & Independent Stats

- **Two-Commit Custody (`fdd429365..c0feb29ab`):**
  - `fdd429365` froze all 15 code/protocol/dev/lock files (`fresh_files_present_at_lock == []`).
  - `c0feb29ab` added **only** `REPORT.md`, `artifacts/py_pyo_parity.json`, `audit_extract.json`, `results_d452.json`.
  - `verify_prereg_lock()` passed **`19/19`** (`lock_sha256 = 337e2eefd886503a9b1102c1100cdc63bd1d7fb51342d62d79109c86ddf37263`, `selection_sha256 = 82701de908ac49ae040f67f15b215a526d2730fb6c7ef23938fc2351725fe0da`).
  - `REPORT.md == generate_report(results_d452.json)` byte-identical; `audit_extract.json == results_d452.json - per_seed` exact; `test_d452.py` passed **`6/6`** under `python3 -I -B -O`.
- **Independent Bit-Exact Parity (live re-run from `/tmp` with `PYTHONDONTWRITEBYTECODE=1 python3 -I -B` & `-O`):**
  - **Seed `45230` (4-way exact match):** `python3 -I -B` == `python3 -I -B -O` == `results_d452.json["per_seed"]` == `artifacts/py_pyo_parity.json` == `55b6651a95cf45e88cdb796dff4a8a5250a6c9041e139a475029e55f2f8afbae`.
  - **Seed `45211` (`run_unit_checks=True`, 3-way exact match):** `python3 -I -B -O` == `results_d452.json["per_seed"]` == `artifacts/py_pyo_parity.json` == `ea7d1ae1556006aed3ed15857b71cf4df96493bbcc3b2672d6658e1938919a21`.
- **Independent Statistical Recomputation from `results_d452.json["per_seed"]` (`0.0e+00` max discrepancy):**
  - **Primary Holm (`m=4`, exact `2^20` DP Wilcoxon):** `4/4 CONFIRMED`, all `20/0/0`, raw `p = 2/1048576 = 1.907e-06`, Holm `p_adj = 7.629e-06`:
    - `W24-1`: `+0.201250`, 95% CI `[+0.1783, +0.2242]`, min `+0.108333`
    - `W24-2`: `+0.552344`, 95% CI `[+0.5262, +0.5785]`, min `+0.453125`
    - `W24-3`: `+0.501736`, 95% CI `[+0.4852, +0.5183]`, min `+0.416667`
    - `W24-4`: `+0.267188`, 95% CI `[+0.2379, +0.2964]`, min `+0.140625`
  - **Secondary BH-FDR (`m=4`, independent splits):** `4/4 CONFIRMED`, `0` reversals, all `20/0/0`, raw `p = 1.907e-06`, BH `q = 1.907e-06` (`S1=+0.219167`, `S2=+0.533594`, `S3=+0.859375`, `S4=+0.426563`).
  - **Full `4x4` Primary×Secondary Pearson `r`:** independently recomputed `max |r| = 0.534961 < 0.80` (`W24_4_Primary` vs `S4_Indep`, `max_err = 0.00e+00`). Notably, dev pilot (`n=5`, `artifacts/REPORT_DEV.md:29,108`) honestly applied the identical `< 0.80` rule and logged `FAIL` on a spurious cross-rung `n=5` correlation (`r = 0.9493`, `W24-4` vs `W24-1 S1`), which vanished on fresh `n=20` (`r = +0.1875`).

---

## 2. AST, Pure-Physics & Branch-Purity Audit

- **All 13 executed files** (`8` study `.py` + `5` external read-only `foldcore_archive` `.py`): `0` bare `assert`s, `0` banned imports (`scipy`, `torch`, `jax`, `sklearn`, `pickle`, etc.).
- **Live `sys.setprofile`** on full `evaluate_single_seed(45201)`: `pickle_calls = []`, `banned_calls = []`, `after_banned_modules = []`, `zero_scipy_ml_autograd_pickle_confirmed = True`.
- **`d452_body.py` branch audit (`38` `ast.If`, `11` `ast.IfExp`, `0` `np.where`, `0` `np.linalg`/`argmax`/`sort`):**
  - **Minor m1 (body hygiene / dead code):** `solve_continuous_2hop_ik_pure(..., use_general_exp=False)` (`d452_body.py:315,331-371`) contains an unused dead branch (`use_general_exp=True`, never called in `d452_probes.py`, which uses `_solve_cartan_2hop_fast` instead) containing a manual argmax check (`if sc > best_sc:` at `d452_body.py:368`) that bypassed `BODY_FORBIDDEN_AST_SYMBOLS` only because `best_sc` is not in the literal denylist. Also `DualBranchThoughtRegister.gated_commit(..., commit_inner=True)` (`d452_body.py:514,521`) carries an ablation-only toggle used solely by `AlwaysOpen_Gate_Ablation` (`d452_probes.py:506`), and `banned_verb_step_d440` (`d452_body.py:1012-1018`) is a negative-control DFA in body. None affect the main organism's execution or physics.

---

## 3. Hostile Live Probing Results Across All 4 Rungs (`W24-1 .. W24-4`)

### `W24-1` (`THOUGHT` #14) — **SURVIVED ALL ATTACKS**
- **Stream & norm integrity (`fresh5` = `45211..45215`):** `max | ||v|| - 1 | = 3.33e-16`; `L_ep` uniform on `{7..13}` (`{7:76, 8:91, 9:93, 10:76, 11:83, 12:95, 13:86}`); `0` oracle boundary flags / manual resets; `0.00e+00` `h_outer` drift; `ResonantGate TP/FP = 120.0/120, 0.0`.
- **Single-tick marginal separability (`cue0+1` vs distractors):** `norm_x AUC = 0.4969`, `norm_h AUC = 0.5035`, `maxabs_h AUC = 0.4943` (pure chance `0.50`; only an oracle knowing the hidden `D_4` basis `e_basis` gets single-tick `AUC = 0.9917`; lag-1 coherence `coh` `AUC = 1.0000`).
- **Hostile comparator attacks (`fresh5` vs Main `0.9433`, `AD/CB = 0.9574`, `E/F = 0.9160`):**
  - Exhaustive `FixedTickCounter` sweep over ALL `(period in 1..20, phase in 0..period-1)`: best = **`0.7383`** at `(4, 2)` (`-0.2050` below Main).
  - Wide `AbelianCommuting` `tau` sweep (`[-1.0 .. +0.60]`): best = **`0.7200`** at `tau = 0.0` (`AD/CB = 0.7882`, `E/F = 0.5072`; empirical `AD/CB` gap still `+0.1692`, locked 20-seed `0.9359 vs 0.7359 = +0.2000`).
  - Alternative exact `D_4` commuting pairs `(R_r, I)`, `(R_r, R_r^2)`, `(I, R_f)`, `(R_r^2, R_f)`: **`0.4983..0.5783`** (confirming `fit_commuting_so_pair_alt_procrustes` is strictly strongest).
- **Minor m2 (scoping):** A stateless raw lag-1 threshold (`coh > 0.55`, NO Stuart-Landau ODE) also achieves `TP = 120.0/120, FP = 0.00` on these 2-tick onset streams. Thus `W24-1` empirically proves autonomous coherence-gated variable-length onset latching beats fixed-period clocks (`+0.205..+0.219`), not that quintic bistability outperforms raw lag-1 thresholding. Also note `ShuffledContext_Roll_Null` (`d452_probes.py:462`) shifts `stream_h` by 37 ticks so joint `coh < 0.55` rarely triggers the gate (`mean TP = 10.30/120`, valid null at `0.5154`).

### `W24-2` (`N2` #10) — **SURVIVED ALL ATTACKS**
- **RK4 stability & contraction (verified live):** StrictMin Hessian eigenvalues `[2.0, 3.5, 3.5]`, `|R(-lambda * 0.20)| = [0.6704, 0.4978, 0.4978]`, `max = 0.6704 < 0.85 < 1.0`. Contraction at locked `dt = 0.20, 20 steps`: **`2000/2000`** in `[-0.55, 0.55]^3` (`max dist = 3.26e-04 < 1e-3`) and **`1997/2000`** even out to `[-1.20, 1.20]^3`.
- **Genuine `w2_omega_reg` interior trade-off (`fresh5`):** `0.001 -> 0.9125`, `0.25 -> 0.9250`, `1.0 (locked) -> 0.9437`, `2.0 -> 0.9469`, `4.0 -> 0.9156`.
- **Hostile comparator attacks (`fresh5` vs Main `0.9437`):**
  - `AbelianCommutingWire_AltProcrustes`: wider `31x31` `[-pi, pi]^2` grid + 40 polish steps = exact **`0.3250`** (matches locked `_solve_cartan_2hop_fast`, zero IK handicap!); raising AltProcrustes `n_iters` `24 -> 100` yields `0.3844`; projecting oracle `om_true` to Cartan caps at `0.5000`; even an impossible **oracle order-blind upper bound** (exact non-commuting continuous IK, random 50/50 order) caps at **`0.6031`** (`-0.3406` below Main!).
  - Oracle discrete lattice `Z_M` sweeps (`true_ops`, `2*M^2` plans/leg): `Z_4` (`ExactD4_Plus_StrictMin`, 32 plans) = **`0.1437`**, `Z_8` (128 plans) = `0.8094`, `Z_12` (288 plans) = `0.9469`, `Z_16` (512 plans) = `0.9469`.
- **Minor m3 (scoping):** `SymbolicTable16_Plus_StrictMin` (`d452_probes.py:731,906`) uses 8 random unit centroids and `+pi/2`-only actions (`0.0047`), which is weak on its own; however, `ExactD4_Plus_StrictMin` (`0.1336`, exact `om_true` + all 4 `D_4` angles), `AbelianCommutingWire_AltProcrustes` (`0.3398`), and `PotentialAblated_NoRelax_Null` (`0.3867`) carry the fair max-comparator separation cleanly. Scope should note separation is against coarse `D_4` lattice / commuting / unrelaxed comparators (sufficiently fine `O(M^2)` lookup grids with `M >= 12` / `>= 288` plans/leg can match continuous `SO(48)`).

### `W24-3` (`ARCHIVE` #12) — **SURVIVED ALL ATTACKS**
- **Live Haar `SO(48)` `FoldCoreArchive` & byte accounting (`20/20` seeds):** `min ||Q_haar - I||_F = 9.6179`, `max equiv/roundtrip err = 6.01e-15`; exact `18,432 B` runtime `W` across all 7 arms + transparent persistent (`27,648 B` arrays / `47,676 B` `PLTPBV01` vault) and transient sleep (`32,256 B`) accounting.
- **Hostile archive-free attacks (`fresh5` vs 20-seed `Sleep_TransitiveFoldCore_Archive = 0.9361`):**
  - Wide `W + a W^2 + b W^3`: best = **`0.3653`** (`a=0.5, b=2.0`; `AB=0.0000, BC=0.9958, AC=0.1000`).
  - Archive-free given **same** homeostatic Day-2 refresh `gamma_h W_a + eta_d2 W_2 + eta_2 (W_2 @ W_a)`: best = **`0.3792`** (`AB=0.0333, BC=1.0000, AC=0.1042`).
  - Wide `BackwardRecall` (`eta in [-3..+4]`): best = **`0.3681`** (`AB=0.0000, BC=1.0000, AC=0.1042`).
  - Standard causal `OnlineRLS (ff <= 1.0) + eta * W_rls^2`: best = **`0.4764`** (`lam=1.0, ff=1.0, eta=1.0`; `AB=0.2208, BC=0.9750, AC=0.2333`).
  - Non-standard adversarial **anti-forgetting `OnlineRLS (ff = 1.01 > 1.0) + 2.0 * W_rls^2`** (primacy-locking Day-1 at `36,864 B` persistent state while freezing future plasticity): best = **`0.7292`** (`AB=0.8792, BC=0.7208, AC=0.5875`) — STILL **`-0.207`** below `Sleep_TransitiveFoldCore_Archive`!
- **Minor m4 (margin note):** `Sleep_TransitiveFoldCore_Archive` `Day-2 B->C` averages `0.8562` (`min = 0.7292`, `max = 0.9375`, vs Awake `0.9917`), clearing the `>= 0.85` gate by `+0.0062` because `eta_replay = 1.35` produces mild norm asymmetry (`||W_sleep @ a_0|| = 1.756` vs `||W_sleep @ b_0|| = 0.942`).

### `W24-4` (`LANGUAGE` #16) — **SURVIVED ALL ATTACKS**
- **20-Seed Live Causality Proofs (verified across ALL `n=20` fresh seeds, not just seed `45211`):**
  - `N(0, 25)` random `p_base` ablation: `Full = 0.8625 -> RandomPBase = 0.0055`, mean drop = **`+0.8570`** (`min = +0.7812`, `>= 0.25` on `20/20` seeds).
  - DFA-removal ablation: `Full = 0.8625 -> NoDFA = 0.3023`, mean drop = **`+0.5602`** (`min = +0.4844`, `>= 0.25` on `20/20` seeds).
  - Minimum active PoE support across EVERY step of ALL 20 fresh seeds = **`3`** (`>= 3`).
- **Zero Ground-Truth Leaks Verified:** `r_hat` inferred via Lohe competition from noisy `q_rel` (`d452_probes.py:1868-1871`); missing entity vectors non-orthogonal (`mix_alpha = 0.42`, `d452_probes.py:1659-1670`); `MaskedRandomLM_Null` uses live `mem_hit` (zero `is_known` leak; theoretical exact match `1/62208` Known / `1/7776` Missing); `ExternalWorldOracle` (`d452_probes.py:1442-1544`) shares zero DFA code with `d452_body.py`.
- **Hostile comparator attacks (`fresh5` vs `Full_Integrated_Mind = 0.8625`):**
  - **Unconstrained `No4Phase` 5D optimization:** Measured corpus bigram log-probs inside `gm_q` create an exact **`+0.94` nat unbreakable cyclic inequality** (`b_ent - b_aux < +1.38` from `wh->aux/ent` vs `b_ent - b_aux > +2.32` from `aux->ent/rel` + `ent->rel/aux`). Aggressive 190-eval 4D grid + random + coordinate polish AND exact analytic minimax biases (`[0, 0, 1.85, -0.35, 0]`) cap MissingAcc at **`<= 0.0125`** (Overall `0.4281` vs locked `0.4367`).
  - **`SentenceGate` up to `4096x` compute (wide `temp in [0.3..1.3]`):** `1024x` = `0.5437` (`Known = 0.2062`); `2048x` = `0.5875` (`Known = 0.2938`); `4096x` = **`0.7063`** (`Known = 0.5312`) — still `-0.156` below 1-pass `Full_Integrated_Mind` (`REPORT.md:83` honestly notes `~10,000x` asymptotic convergence).
  - **Wider `EuclideanSense` & `PolarityBlind`:** best `EuclideanSense` (`shrink=0.0`) = **`0.5969`**; best `PolarityBlind` (`thresh=0.95`) = **`0.4406`**.
  - **Hostile oracle re-tuning of `mem_thresh` for `Diagnostic_ArchiveFreeW2Swap`:** locked `0.90` gives `Overall = 0.4531, Known = 0.0000` (20-seed drop `+0.4141`); even oracle-sweeping `mem_thresh in [0.00..0.90]` specifically for `w_archive_free_w2` peaks at **`0.4625`** (`mem_thresh = 0.30`, `Known = 0.0375`, `Missing = 0.8875`; at `0.00`, `Known` hits `1/4` chance `0.2437` and `Missing = 0.0000`), confirming an unbreakable **`+0.4000..+0.4141`** live cross-organ archive-necessity drop!
- **Minor m5 (important scoping disclosure — `p_base` register-selection scope vs `TemplateFiller`):**
  - Because `eff_mk = dfa_mk * gm` (`d452_probes.py:1989,2056`) narrows every slot to the **3 register variants (`-f/-t/-c`) of the single grounded lemma**, and `log_lm[ctx_reg, prev]` (`d452_probes.py:1994,2061`) receives `ctx_reg` as a clean discrete index (with `+3.87` nat register separation vs `0.45` jitter, `0/1600` register flips on `BOS->wh`), `p_base`'s causal role in `Full_Integrated_Mind` is strictly **prompt-conditioned stylistic register disambiguation** among 3 grounded synonyms (not open-ended lexical/syntactic generation). Consistently, `Sense_Plus_Memory_TemplateFiller` (register-0 only, no `p_base`, `d452_probes.py:1930-1938`) scores `0.3281`, whereas a template filler handed `ctx_reg` directly matches `Full_Integrated_Mind` (`0.8625` vs `0.8625` on `fresh5`). This is fully consistent with `REPORT.md §6`'s closed 75-token 3-register scope and cures `d451` Opus `B1` cleanly, provided the scope explicitly notes that `p_base` performs register/collocation selection within grounded 3-synonym slots while the 5-phase DFA enforces cyclic subject-aux-inverted clause syntax.

---

## 4. Empirical Gate Falsifiability Audit (`REPORT.md §4`, `run_d452.py:105-111,484-509`)

| Gate | Clauses Audited | Algebraic / Constructional Tautologies? | Assessment |
|---|---|---|---|
| `w24_1_jittered_path_hazard_thought_separation` | `main>=0.85`, `vsCompMax>=0.15`, `ad_cb_margin>=0.12`, `vsFixedTick>=0.18` | **None (`0/4`)** | All 4 strictly empirical (`AD/CB` cleanly separated from commutator-blind `E/F`). |
| `w24_2_continuous_so48_strictmin_n2_separation` | `main>=0.82`, `vsCompMax>=0.20`, `vsExactD4>=0.20`, `vsSymTab16>=0.25`, `vsNoRelaxIndep>=0.25` | **None (`0/5`)** | All 5 empirical (`vsSymTab16` is weak/subsumed by `vsExactD4` & `vsCompMax`, see m3). |
| `w24_3_day15_eroded_archive_sleep_consolidation` | `sleepJoint>=0.85`, `AB>=0.85`, `BC>=0.85`, `AC>=0.82`, `vsCompMax>=0.25`, `awakeBC>=0.88`, `afW2_AC<=0.35`, `afBwd_AC<=0.35` | **None (`0/8`)** | All 8 strictly empirical (`sleepBC = 0.8562` clears `0.85` by `+0.0062`, proving falsifiability). |
| `w24_4_integrated_poe_dfa_lang_ext_world_separation` | `full>=0.80`, `vsCompMax>=0.14`, `vsTemplate>=0.35`, `vsSG1024>=0.14`, `vsNo4P>=0.14`, `afW2SwapDrop>=0.25` | **None (`0/6`)** | All 6 strictly empirical end-to-end through noisy organs + live `W_sleep` + independent oracle (`W:=0`, `BannedVerb`, `p_base`/`DFA` ablations cleanly segregated in §5 `unit_checks`). |
| `nonredundant_primary_secondary_low_correlation` | `zero_dups`, `full 4x4 max |r| < 0.80` (identical dev & fresh) | **None (`0/2`)** | Strictly empirical (actually failed on dev `n=5` at `0.9493`, passed on fresh `n=20` at `0.5350`). |

---

## 5. Per-Rung Verification & Credit Table

| Rung | Organ | Primary Diff (Holm `p_adj`) | Secondary Indep Diff (BH `q`) | Credit | Blockers / Majors | Required Scoping Notes |
|---|---|---:|---:|---|---|---|
| **`W24-1`** | `THOUGHT` (#14) | `+0.201250` (`7.63e-06`) | `+0.219167` (`1.91e-06`) | **EARNED** | `0B / 0M` | **m2:** Autonomous onset gating beats all fixed-period clocks (`+0.205`..`+0.219`); raw `coh>0.55` threshold matches ODE TP/FP on 2-tick onset streams. |
| **`W24-2`** | `N2` (#10) | `+0.552344` (`7.63e-06`) | `+0.533594` (`1.91e-06`) | **EARNED** | `0B / 0M` | **m3:** Continuous `SO(48)` + RK4 `StrictMin` beats `ExactD4`, `AbelianCartan` (even oracle order-blind `0.6031`), and `NoRelax`; `SymbolicTable16` is weak; `O(M^2)` lookup grids with `M>=12` match continuous at `>=288x` plan cost. |
| **`W24-3`** | `ARCHIVE` (#12) | `+0.501736` (`7.63e-06`) | `+0.859375` (`1.91e-06`) | **EARNED** | `0B / 0M` | **m4:** Archive necessity under Day-1.5 overwriting verified vs all archive-free attacks (causal `OnlineRLS+W^2 <= 0.4764`; anti-forgetting `ff=1.01 <= 0.7292`); note tight `sleepBC = 0.8562` margin over `0.85` gate. |
| **`W24-4`** | `LANGUAGE` (#16) | `+0.267188` (`7.63e-06`) | `+0.426563` (`1.91e-06`) | **EARNED** | `0B / 0M` | **m5:** Closed 75-token 3-register micro-language where `p_base` performs prompt-conditioned stylistic register selection across 3 grounded synonyms (`+0.8570` 20-seed drop under `N(0,25)` noise) and 5-phase DFA enforces cyclic inverted syntax (`+0.5602` 20-seed drop); live `W24-3` archive necessity (`+0.4000..+0.4141` even under oracle `mem_thresh` re-tuning). |
| **Body** | `d452_body.py` | — | — | **CLEAN** | `0B / 0M` | **m1:** Unused dead branch `use_general_exp=True` (`L331-371`) + ablation helper `commit_inner` (`L514,521`) & `banned_verb_step_d440` (`L1012-1018`). |

**Summary:** Stage S11-v3 (`d452`) cleanly remediated every `d451` blocker and major finding across all four rungs with sealed two-commit cryptographic custody, dual-seed bit-exact `python3 == python3 -O` determinism, `0` tautological empirical gates, and strong margins that survived every hostile live comparator and ablation attack. **VERDICT: `APPROVE_WITH_SCOPING` (`0B / 0M / 5m`, `4/4` rung credit).**
