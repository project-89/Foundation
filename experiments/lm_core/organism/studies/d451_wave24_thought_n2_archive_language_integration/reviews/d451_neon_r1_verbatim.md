# Independent Round 1 (R1) Hostile Forensic Audit — Stage S11-v2 (`d451_wave24_thought_n2_archive_language_integration`)

- **Referee:** Fresh Cold-Start Live-Probing Senior Referee (`Neon xhigh`)
- **Worktree / Commit Audited:** `/Users/parzival/workspace/oneirocom/project89/wt-d451-wave24-tnal` @ HEAD `478bb6d45` (pre-fresh lock commit `987808890`)
- **Read-Only Hygiene:** Confirmed `git status --short --ignored` empty and `0` `__pycache__` / `.pyc` files in worktree after all probes (all probes run from `/tmp` with `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`).

---

## VERDICT: **`MAJOR_REVISIONS`** — **`1 Blocker / 3 Majors / 4 Minors`**

Stage S11-v2 (`d451`) is a major architectural and hygiene step forward over `d446` — custody (`19/19` lock), bit-exact determinism, exact DP statistics, and pure-physics body purity (`0` banned ops / `0` arm branches in `d451_body.py`) are **100% verified**, and all four rungs retain `20/0/0` (`p = 1.91e-06`) directional separation under hostile attack. However, approval is blocked by **(B1)** the study's own failed sealed confirmatory Empirical Gate 6 (`r(P3, S3) = +0.8270 >= 0.80`, self-verdict `FAIL`, `5/6` empirical gates), compounded by three live-probed **Majors**: **(M1)** a severely handicapped `W24-4` position-blind comparator (`0.6047` -> **`0.7945`–`0.8055`** when tuned without the self-sabotaging `1.00:1.65:1.15` ratio, breaking Gate 4's `vsCompMax >= 0.14` margin), **(M2)** an RK4-linearly-unstable locked timestep in `W24-2` (`w2_relax_dt = 0.95 > 0.7958`, `R(-3.325) = +2.169 > 1`, preventing contraction to the root and fabricating an artifactual "strictly interior peak"), and **(M3)** 1-hot singleton PoE masks in `W24-4` (cancelling `p_base` completely) paired with a boundary-truncated `64x` `SentenceThresholdGate` that converges to **`0.8820`** (margin `+0.0086`) at `512x`.

---

## 1. Custody, Lock, Determinism, Exact Stats & AST Purity (ALL VERIFIED CLEAN)

1. **Two-Commit Custody & Lock (`19/19`):**
   - `git log -n 4`: `987808890` (pre-fresh lock, 15 files) -> `478bb6d45` (fresh results ONLY: `REPORT.md`, `results_d451.json`, `audit_extract.json`, `artifacts/py_pyo_parity.json`, 4 files, +7808 lines).
   - `run_d451.py --verify-lock`: **`verified: true`, `19/19` ALL MATCH**, `selection_sha256 = 46dd41ed984e2085f6c7bc6cfcffd129f400724e508f143306942831e007f176`, `lock_sha256 = 0784cae66e2a52acda65ec4eb54b610f20a0ea2d0c787039a4d757fb304ee869`.
2. **3-Way Bit-Exact Determinism (Fresh Seed `45130` & `45111`):**
   - Independent re-run of seed **`45130`** (`run_unit_checks=False`, matching saved row):
     - `results_d451.json["per_seed"][-1]`: `8157b0dd2e1007bcf8d7ff16e513e36031d3c1489380b21eedcfa5e7a6f9b535`
     - `python3 -I -B`: `8157b0dd2e1007bcf8d7ff16e513e36031d3c1489380b21eedcfa5e7a6f9b535`
     - `python3 -I -B -O`: `8157b0dd2e1007bcf8d7ff16e513e36031d3c1489380b21eedcfa5e7a6f9b535` -> **3-way bit-exact match (`True`)**.
   - Seed `45111` matches `artifacts/py_pyo_parity.json` (`a436a7ce113a76d9cd4ab1d25710ac21a5ba1d5641434cfd68e63f488bdd918e`).
3. **Independent Exact `2^20` DP Wilcoxon, Holm (`m=4`), BH-FDR (`m=4`), Pearson `r`:**
   - All 4 Primary contrasts (`20/0/0` W/T/L): exact raw `p = 2/1048576 = 1.907349e-06`, Holm `p_adj = 7.629395e-06` (exact match to `results_d451.json`).
   - All 4 Secondary contrasts (`20/0/0` W/T/L): exact raw `p = 1.907349e-06`, BH `q = 1.907349e-06`, `0` reversals (exact match).
   - `4x4` Primary × Secondary Pearson `r`:
     - `P1`: `S1=+0.4076, S2=-0.0989, S3=-0.0410, S4=-0.1226`
     - `P2`: `S1=-0.3438, S2=+0.7228, S3=-0.1345, S4=+0.0253`
     - `P3`: `S1=+0.1328, S2=-0.0228, S3=+0.8270, S4=-0.5234`
     - `P4`: `S1=-0.0799, S2=+0.1350, S3=-0.0478, S4=+0.3711`
     - `max |r| = 0.826952` on `(W24_3_TransitiveSleepArchive_vs_MaxComparator, S3_W24_3_SleepTransitive_vs_MaxAwake_AC_Only)` (exact match).
4. **AST, Pure-Physics & Branch-Purity Inspection:**
   - `d451_body.py`: **0** bare asserts; **0** banned AST symbols (`argmax/argmin/argsort/sort/sorted/linalg/svd/eigh/eig/qr/cholesky/pinv/lstsq/solve/det/scipy/torch/jax/sklearn/pickle`); **0** `np.where`; all **32** `ast.If`/`ast.IfExp` nodes verified line-by-line (numerical guards, onset-gate threshold, `op_idx==0`, `c_bank_settled is not None`, and 4-phase/banned-verb DFA transitions — **0** arm/regime branches).
   - `d451_probes.py`: **0** bare asserts; only 4 `argmax` hits (`L537, L538, L543, L697`), strictly isolated to the `SymbolicTable16_Null` baseline (`sym_counts`, `sym_table`, `s_dec`).
   - `d451_vault.py`: **0** bare asserts; `np.linalg.{qr, det, svd, eigh, eigvalsh, norm}` confined strictly to external spectral verifiers, Haar `SO(D)` generation, and the commuting comparator (`fit_commuting_so_pair_alt_procrustes`).
   - `d451_stats.py`, `run_d451.py`, `test_d451.py`, `generate_report.py`: **0** bare asserts, **0** `scipy`/`torch`/`jax`/`sklearn`/`pickle` (note: no separate `d451_lang.py` exists; language is implemented in `d451_body.py` + `d451_probes.py`).

---

## 2. Findings: Blockers, Majors & Minors (with Exact `file:line` & Live Probe Outputs)

### BLOCKER (`1`)
- **[B1] Pre-Registered Confirmatory Empirical Gate 6 FAILED on Sealed Fresh `n = 20` (`r = +0.8270 >= 0.80`, Study Self-Verdict = `FAIL`):**
  - **Citations:** `REPORT.md:1,3,29,95`, `PROTOCOL.md:23,36`, `PREREG_LOCK.json:166-170`, `run_d451.py:112,465,610,634`.
  - **Live Decomposition:** `P3 = (Sleep_AB + Sleep_BC + Sleep_AC)/3 - max_comp_joint` (`sd = 0.02716`) and `S3 = Sleep_AC - max_awake_AC` (`sd = 0.05174`). Because `Awake_AB` (`0.9823`), `Awake_BC` (`0.9781`), and `Sleep_AB` (`0.9760`, `sd = 0.02059`) sit near ceiling, `S3 / 3` is a direct algebraic sub-term of `P3` explaining `r^2 = 68.4%` of `P3`'s seed-to-seed variance (`r(P3, aw_ac) = -0.6791`, `r(P3, sl_ac) = +0.5140`, `r(P3, (sl_ac - aw_ac)/3) = +0.826952`).
  - On dev (`n = 5`), `r(P3, S3)` was `-0.6755` due to small-sample noise (`df = 3`), while cross-rung `max |r|` was `0.9121` (bypassed on dev by the weaker dev rule in `run_d451.py:465`). On fresh `n = 20`, the structural redundancy surfaced cleanly and caused `run_d451.py` to output `overall_pass = False` (`5/6` empirical gates).
  - **Required Fix:** Replace `S3` with a genuinely orthogonal secondary contrast (e.g., `Sleep_TransitiveFoldCore_Archive - Sleep_ShuffledArchive_Null`, or cross-organ `W24-4` `Full_Integrated_Mind - Diagnostic_AwakeMemorySwap` drop) and re-run on fresh disjoint seeds.

### MAJORS (`3`)
- **[M1] `W24-4` (`LANGUAGE`) `Ablate_UnconstrainedNo4Phase_Only` Severely Handicapped by Hardcoded `1.00 : 1.65 : 1.15` Ratio — Removing Handicap Slashes Primary Margin Below Gate 4 (`+0.0961 < 0.14`):**
  - **Citations:** `d451_probes.py:1286-1307, 1480-1489`, `REPORT.md:81,93`.
  - **Why Handicapped:** `_base_question_logits` has Pos 0 `(ent=1.35, wh=1.05, aux=0.35, rel=0.10)` and Pos 1 `(rel=1.25, aux=1.15, wh=0.35)`. The hardcoded 1D vector `b_vec = [1.00*b (wh), 1.65*b (aux), 1.15*b (rel)]` forces `aux` to catch `wh` at Pos 0 (`1.95 vs 1.835`, margin only `0.115` vs `0.594` jitter diff std at `b = 0.90`) AND adds `+1.15*b` to `rel_tok` (unneeded at Pos 3, actively sabotaging `aux` at Pos 1!).
  - **Live Hostile Probe (strictly DEV-tuned on `45101..45105`, evaluated on FRESH `45111..45130`):**
    - Original handicapped 1D comparator (`b = 0.90`): `ExtWorld = 0.6047`, `MissQ = 0.3234`.
    - **100% position-blind** 3-param constant bias `(b_wh=2.0, b_aux=2.0, b_rel=0.5)` selected on DEV (`dev = 0.7688`): FRESH **`ExtWorld = 0.7945`**, **`MissQ = 0.7031`** (`+0.1898` jump; `Full - PosBlind = +0.0961 < 0.14`, `20/0/0`, `p = 1.91e-06`).
    - **100% position-blind** 4-param bias with filler suppression `(b_wh=2.8, b_aux=2.75, b_ent=0.0, b_rel=0.4, b_the=-2.0)`: FRESH **`ExtWorld = 0.8055`**, **`MissQ = 0.7250`** (`Full - PosBlind = +0.0852`, `20/0/0`, `p = 1.91e-06`).
  - **Takeaway:** 4-phase DFA genuinely still wins `20/0/0` (analytically, `(wh0-aux0)+(aux1-wh1) = 1.50` caps any position-blind simultaneous margin at `0.75` against `0.42` jitter), but the true non-handicapped margin is **`+0.085..+0.096`**, NOT `+0.1867`, violating Gate 4 (`vsCompMax >= 0.14`).

- **[M2] `W24-2` (`N2`) Locked `w2_relax_dt = 0.95` Exceeds the RK4 Linear Stability Limit (`0.7958`), Producing Numerical Oscillation Instead of Contraction and an Artifactual "Strictly Interior Peak":**
  - **Citations:** `d451_body.py:546, 607-617`, `d451_probes.py:1717-1740`, `artifacts/dev_selected_hyperparams.json:12, 82-105`, `REPORT.md:47, 52, 114`.
  - **Live Stability Analysis:** At all 8 roots of `StrictMinPotentialS1x3`, Hessian eigenvalues are `{2.0, 3.5, 3.5}`, giving RK4 linear stability bound `dt_max = 2.78529 / 3.5 = 0.7958`.
    - At locked `dt = 0.95`: `R(-3.5 * 0.95) = R(-3.325) = +2.1689 > 1.0` (linearly unstable!).
    - Starting from `th0 = [0.1, -0.1, 0.05]` (`d0 = 0.1499`):
      - `dt = 0.18`: `d12 = 0.0004 -> d100 = 0.0000` (true contraction).
      - `dt = 0.50`: `d12 = 0.0000 -> d100 = 0.0000` (true contraction).
      - `dt = 0.95` (LOCKED): `d12 = 0.1499 -> d100 = 0.1492` (stalled in spurious RK4 numerical oscillation!).
    - Across 500 random in-basin perturbations (`mean d_in = 0.7642`): `dt = 0.50` gives `mean d_out = 0.0000` (`0/500` non-contracting); locked `dt = 0.95` stalls at `mean d_out = 0.1499` (`max = 0.1507`, `2/500` expanding!).
    - Across all 20 fresh seeds: `dt = 0.18..0.70` achieves **`Goal = 0.8477..0.8500`**, **`Main_Dist = 0.3557..0.3706`** (vs `Abelian = 0.4406..0.4469`), strictly better than locked unstable `dt = 0.95` (`Goal = 0.8438`, `Main_Dist = 0.4841`).
  - **Impact:** The right-side drop at `dt = 1.50` (`R(-5.25) = +17.07`) used to claim `strictly_interior_peak = True` (Unit Check #14) is pure RK4 blowup, not a physical interior optimum — on the true ODE flow, accuracy is monotone to a flat plateau across `dt in [0.18, 0.70]`. Substantive `W24-2` separation (`+0.40+`) is even stronger in the stable regime (`dt <= 0.50`)!

- **[M3] `W24-4` (`LANGUAGE`) Per-Token PoE Degenerates to 1-Hot Singleton Masks (Completely Cancelling `p_base`), While `SentenceThresholdGate` Is Boundary-Truncated at `64x` and Converges to `0.8820` at `512x`:**
  - **Citations:** `d451_probes.py:1415-1440, 1449-1464, 1856-1871`, `artifacts/dev_selected_hyperparams.json:262-286`, `REPORT.md:72, 80, 122`.
  - **Live Verification:**
    - In both known-answer (`L1415-1419`) and missing-question (`L1449-1461`) branches of `Full_Integrated_Mind`, `masks[pos]` and `dfa_mk * ground_masks[pos]` have **1 nonzero entry** out of 24. `per_token_poe_step_probs(p_base, mask)` returns the exact 1-hot vector (`max = 1.0`, `sum_other = 0.00e+00`), so `p_base` plays **zero role** in `Full_Integrated_Mind`'s token selection.
    - Live `SentenceThresholdGate` sweep across all 20 fresh seeds (locked `nsamp = 64` hit the upper dev grid boundary):
      - `nsamp = 64, temp = 0.90` (locked): `ExtWorld = 0.6961` (`Known = 0.4969`, margin `+0.1945`)
      - `nsamp = 128, temp = 1.05`: `ExtWorld = 0.7789` (`Known = 0.6625`, margin `+0.1117 < 0.14`)
      - `nsamp = 256, temp = 1.20`: `ExtWorld = 0.8477` (`Known = 0.8000`, margin `+0.0429`)
      - `nsamp = 512, temp = 1.20`: **`ExtWorld = 0.8820`** (`Known = 0.8688`, margin **`+0.0086`** vs `Full = 0.8906`!).
  - **Takeaway:** While `1x` vs `~512x` sample efficiency is real (and `§6` notes the `64x` cap), using a 1-hot singleton mask collapses "per-token multiplicative PoE" into deterministic slot-filling; a multi-token semantic support mask (e.g., 2–3 grounded paraphrases/synonyms where `p_base` genuinely selects among valid grounded tokens) is needed to make PoE non-degenerate.

### MINORS (`4`)
- **[m1] `W24-3` (`ARCHIVE`) In-Loop `FoldCoreArchive` Copy vs Haar Round-Trip, Transient Sleep Buffers, and `-16.1%` Day-2 `B->C` Interference:**
  - `evaluate_w24_3_seed` (`d451_probes.py:950-960`) calls `pbv.fold_product_page` / `unfold_product_pages` with `gauge_fold_op=None, content_frame_pos=0` (verified live: SHA-256 checked, returns `0.0` diff bit-exact copy of `day1_mean`). Haar `SO(48)` vault export/import is verified only in Unit Check #11 (live round-trip probe on real Day-1 means confirmed `4.27e-14` equivariance error, `procrustes_residual = 1.53e-14`).
  - Runtime `W` parity is genuinely **`18,432 B`** across all 5 arms (`48x48 float64`). However, `Sleep_TransitiveFoldCore_Archive`'s `total_live_nbytes = 27,648 B` (`L981`) omits transient sleep-time buffers `w2_orth` (`18,432 B`) and `c_day2_mean` (`4,608 B`) used inside `c3_sleep_transitive_consolidate` (`L961-965`).
  - `Sleep` drops Day-2 `B->C` from `0.9781` to `0.8167` (`-16.1%`) due to Day-1 observation noise leaking from `a_day1_mean` into `V_B` (`||B @ k1_orth^T||_F = 0.6996`, `||C @ delta_w @ B^T||_F = 0.5731` on seed `45111`).
- **[m2] `W24-2` (`N2`) `SymbolicTable16 + StrictMinPotential` Hybrid Exactly Ties `StrictMin_NonAbelian_N2`:**
  - Live 20-seed probe: `SymbolicTable16 + StrictMinPotential` achieves `Goal = 0.8438, Mid = 0.9016, Both = 0.8109` at `dt = 0.95` (vs `Main = 0.8438, 0.9016, 0.8102`) and `Goal = 0.8477, Both = 0.8109` at `dt = 0.18` (vs `Main = 0.8477, 0.8102`). Already honestly scoped out in `REPORT.md §6`, so strictly a Minor confirming the exact scope boundary.
- **[m3] `W24-1` (`THOUGHT`) Un-tuned `AbelianCommuting_Thought_Null` `tau_haz` & Pacemaker Schedule Equivalence:**
  - `AbelianCommuting_Thought_Null` shares `tau_main = 0.06` (`d451_probes.py:479`), but live 20-seed sweep across `[-0.60 .. +0.48]` shows tuning adds only `+0.0036` (`0.6651 -> 0.6687` at `tau = -0.05`; even noiseless true-operator `AltProcrustes` caps at `0.6906`).
  - `Pacemaker_PathHazard_FreeRoll` still manually calls `reg.restore_inner_start(x0_in)` per branch (`L395`), and its onset schedule (`96/96` opens on all 20 seeds, `0` inter-opens) is functionally equivalent to a fixed-tick `tick % 9 == 0` counter gate; credit should be scoped to autonomous continuous-time realization of the periodic protection gate (note: live probe confirmed `AlwaysOpen` overwriting only `h_outer` still collapses to `0.4688` on seed `45111`).
- **[m4] `W24-4` Benign Comparator Boundary Touches & External Lean 4 Reference:**
  - `w4_euc_diag_shrink = 0.0` and `w4_pol_blind_thresh = 0.99` touch dev grid boundaries (`dev_selected_hyperparams.json:217,243`), but live 20-seed sweeps confirm both are completely benign (`Euclidean` peaks at `0.6375` across raw/diag/shrink/ridge; `PolarityBlind` sits at `0.4297..0.4492`, `PolAcc ~ 0.50` across `[0.0, 1.01]`).
  - Cited Lean 4 file `Foundation/Rung0_Substrate/PathHazardThoughtTransitiveConsolidationAndPolarityLaws.lean` (`REPORT.md:4`) is not present in `wt-d451-wave24-tnal` or the adjacent `foundation` directory; cite exact commit/repo path.

---

## 3. Empirical Gate Falsifiability Audit (`REPORT.md §4`, 6 Gates)

| Gate | Clauses | Falsifiable vs Algebraic/Constructional? | Live Status |
|---|---|---|---|
| 1. `w24_1_path_hazard_thought_empirical_separation` | `main>=0.85 & vsCompMax>=0.18 & myopic>=0.58 & abelian>=0.55` | **Strictly falsifiable** (noisy learned ops + noisy states; algebraic `M_0==M_1` & `0` drift cleanly separated into Unit Check #8) | **PASS** (rock-solid under wide `tau` & true-op `AltProcrustes` stress) |
| 2. `w24_2_continuous_phase_n2_empirical_separation` | `main>=0.80 & vsCompMax>=0.25 & vsNoRelax>=0.30 & altProc>=0.40` | **Strictly falsifiable** (continuous drift + learned `SO(48)` + Sym+Skew `AltProcrustes`; Hessian/commutators in Unit Check #9) | **PASS** (even stronger in RK4-stable `dt=0.18..0.50`; see **M2**) |
| 3. `w24_3_transitive_sleep_archive_empirical_consolidation` | `sleepJoint>=0.85 & sleepAC>=0.82 & vsCompMax>=0.18 & awakeAB>=0.88 & rlsAB>=0.85` | **Strictly falsifiable** (noisy Day-1/Day-2 streams & test queries; analytic zero-AC & vault invariance in Unit Checks #10–11) | **PASS** (rock-solid across wide `Awake`/`RLS` `lam x ff` sweeps) |
| 4. `w24_4_integrated_lang_ext_world_empirical_separation` | `full>=0.80 & vsCompMax>=0.14 & sgTuned>=0.52 & no4p>=0.52 & euc>=0.52` | **Falsifiable**, **BUT** `vsCompMax>=0.14` holds only under the handicapped 1D `no4p` ratio (**M1**: breaks to `+0.0961`) and `64x` `sg` cap (**M3**: breaks to `+0.1117` at `128x`, `+0.0086` at `512x`) | **FRAGILE / BROKEN UNDER M1 & M3** |
| 5. `w24_4_cross_organ_live_w_sleep_coupling` | `awakeSwapDrop>=0.30 & awakeSwapKnown<=0.15` | **Strictly falsifiable** live cross-organ causal wiring check (`W_sleep` `sub_energy` `[0.823, 1.360]` vs `W_awake_orth` `[0.055, 0.335]` against `thresh = 0.52`) | **PASS** (`+0.440` drop, `swapKnown = 0.000`) |
| 6. `nonredundant_primary_secondary_low_correlation` | `zero_dups & max_abs_r < 0.80` | **Strictly falsifiable** (caught genuine `P3`–`S3` structural overlap!) | **FAIL** (`r = +0.8270`, **B1**) |

*(All 14 `unit_checks` are properly segregated from `empirical_gates`; algebraic/constructional invariants like `MaskedRandomLM` `100%` syntax and `BannedMainVerb` `0%` missing answerability are NOT double-counted as empirical gates.)*

---

## 4. Per-Rung Audit Summary (`W24-1 .. W24-4`)

| Rung | Verified Live Result (n=20) | Verified Credit | Required Scoping | Blockers / Majors / Minors |
|---|---|---|---|---|
| **`W24-1` (`THOUGHT`)** | `Main = 0.9198` vs `Abelian = 0.6651`, `Myopic = 0.6203`, `Stateless = 0.4771` (`+0.2495`, `20/0/0`). Verified `M_0 == M_1` (`1.08e-14`), exact `{r,r,f,f}` multiset across all 1920 eps, `96/96` onset opens. Wide `tau` sweep & true-op `AltProcrustes` cap comparators at `0.6687` / `0.6906`. | **STRONGEST RUNG.** Non-Abelian `D_4 subset SO(32)` multi-step path-hazard rollout genuinely beats stateless endpoint, `k=1` myopic, always-open context overwrite (even `h_only = 0.4688`), and commuting wires by `+0.22..+0.25`. | Autonomous continuous-time realization of periodic context gate (functionally isomorphic to `tick % 9 == 0`, with per-branch `restore_inner_start`); non-physical string-oracle extractors out of scope (`§6`). | `0B / 0M / 1m` (`m3`) |
| **`W24-2` (`N2`)** | `Main = 0.8438` vs `AltProc = 0.4336`, `PowerPair = 0.4297`, `NoRelax = 0.4234`, `SymTab16 = 0.3922`, `Saddle = 0.1445` (`+0.3570`, `20/0/0`). Verified `0` state teleportation, `AltProcrustes` strictly commuting (`2.74e-14`) & involutive (`tr = 73.97 vs 42.98`), 32-restart `AltProcrustes` still `~0.41`. | **SOLID MECHANISM, UNSTABLE LOCKED `dt`.** Genuinely proves (a) `StrictMinPotential` continuous-phase drift stabilization (`+0.42`) and (b) non-Abelian `D_4 subset SO(48)` advantage over commuting `SO(48)` wires (`+0.41`). Even stronger at RK4-stable `dt = 0.18..0.50` (`0.8477..0.8500`, `Dist = 0.3557`). | Must restrict `w2_relax_dt` strictly inside RK4 stability bound (`< 0.7958`) and drop artifactual interior-peak claim on `dt`; `SymbolicTable16 + StrictMinPotential` ties `Main` (`0.8438 == 0.8438`), confirming credit vs `SymTab16` is continuous relaxation, not `SO(48)` over discrete Cayley table. | `0B / 1M / 1m` (`M2`, `m2`) |
| **`W24-3` (`ARCHIVE`)** | `Sleep = 0.9056` Joint (`AC = 0.9240`, `AB = 0.9760`, `BC = 0.8167`) vs `AwakeOrth = 0.6833` (`AC = 0.0896`), `OnlineRLS = 0.6816` (`AC = 0.0948`) (`+0.2142`, `20/0/0`). Verified `18,432 B` `W` parity, `OnlineRLS` genuine `48x48` `P` carryover (`||P_d2 - P_d1||_F = 1.132`), wide `lam_orth` & `lam_rls x ff` sweeps NEVER exceed `AC = 0.1125`. | **SOLID CONSOLIDATION, FAILED GATE 6.** Offline `C3` sleep replay genuinely bridges separated Day-1 `(A->B)` + Day-2 `(B->C)` into 1-step `A->C` (`0.9240 vs <=0.1125`) inside a fixed `18,432 B` synaptic matrix. | Matched 1-step `W @ q` latency & strictly separated feed-forward Day-1/Day-2 streams (`§6`); disclose transient sleep buffers (`w2_orth`, `c_day2_mean`), same-frame in-loop vault copy (vs unit-tested Haar `SO(48)` round-trip), and `-16.1%` Day-2 `B->C` noise interference. Replace redundant `S3`. | `1B / 0M / 1m` (`B1`, `m1`) |
| **`W24-4` (`LANGUAGE`)** | `Full = 0.8906` vs `SentGate64 = 0.6961`, `EucSense = 0.6359`, `No4Phase = 0.6047`, `PolBlind = 0.4484`, `AwakeSwap = 0.4508` (`Known -> 0.0000`), `MaskedRandLM = 0.0203` (`100%` syntax). | **PARTIALLY EARNED; TWO MAJOR COMPARATOR FLAWS.** Stage 4A SPD whitening (`+0.258`, robust), Stage 4B `Z_2` quaternion polarity (`+0.440`, robust), and live `W24-3 W_sleep` cross-organ coupling (`+0.440`, `Known -> 0.0000`) are **rock-solid**. Stage 4B/4C utterance emission has real `1x` vs `~512x` sampling efficiency and `+0.085..+0.096` (`20/0/0`) edge over optimal position-blind bias, but reported `+0.1867` margin relies on handicapped 1D `no4p` and 1-hot PoE vs `64x` cap. | Closed 24-token grounded micro-language (`§6`); must un-handicap `Ablate_UnconstrainedNo4Phase_Only` to tune `(b_wh, b_aux, b_rel)` freely on dev, use non-degenerate multi-token PoE support masks (so `p_base` actually participates), and explicitly frame `SentenceThresholdGate` as compute-matched efficiency (`1x` vs `Nx`). | `0B / 2M / 1m` (`M1`, `M3`, `m4`) |

---

## 5. Minimum Concrete Remediation Checklist for Stage S11-v3 (`d452`)
1. **[Fix B1]** Replace `S3_W24_3_SleepTransitive_vs_MaxAwake_AC_Only` with a truly orthogonal secondary contrast (e.g., `W24-4` cross-organ `Full_Integrated_Mind - Diagnostic_AwakeMemorySwap`, or `W24-3` `Sleep_TransitiveFoldCore_Archive - Sleep_ShuffledArchive_Null`) and verify `4x4` `max |r| < 0.80` on fresh `n = 20`.
2. **[Fix M1]** Un-handicap `Ablate_UnconstrainedNo4Phase_Only` by tuning independent position-blind `(b_wh, b_aux, b_rel)` on dev seeds (and either adjust `_base_question_logits` or calibrate Gate 4's threshold honestly to the true non-handicapped separation).
3. **[Fix M2]** Restrict `w2_relax_dt` strictly inside the RK4 linear stability bound (`dt <= 0.50`, e.g., `[0.005, 0.02, 0.06, 0.18, 0.45]`) or tune a genuinely interior physical parameter (`alpha_2`/`kappa_c` under noise trade-off) rather than relying on RK4 blowup at `dt = 1.50`.
4. **[Fix M3]** Make `W24-4` per-token PoE genuinely multi-token (e.g., 2+ semantically grounded surface variants per slot so `p_base` actively ranks within grounded support) and report `SentenceThresholdGate` as a `1x` vs `64x` compute-matched baseline with explicit disclosure of asymptotic convergence at `~512x`.
5. **[Address m1–m4]** Optionally pipe `W24-3` Day-1 archive through a live Haar `SO(48)` vault export/import in-loop, account sleep-time transient buffers cleanly alongside `18,432 B` runtime `W`, tune `W24-1` `Abelian` `tau_haz` on dev, and cite the exact repo/commit for the Wave 24 Lean 4 file.
