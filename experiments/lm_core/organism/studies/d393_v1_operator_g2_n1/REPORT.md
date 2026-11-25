# Promotion Packet 4b (`v1_operator_g2_n1`): Real `v1` `G2` Output-Relabel & Learned-Readout-Phase Falsifier, N4 Bit-Identity, S1/S2 Direct Counterfactuals, and S9 Trained-Module False-Trigger Audit

> **Promotable Claim (Packet 4b — fresh seeds `221–240`, `n = 20`, preregistered `2026-11-25T20:32:29Z`).**
>
> **Scope:** Real `v1` `Organism` (`lm_core/organism/*.py` + `fast_lattice` pinned tree SHA-256 `3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52`, bit-identical across all 6 commits `ea49c9566`, `9a811025e`, `2be72ef75`, `66c58db62`, `416f92198`, `24190250c`; all 17 `v1`-core files have mtime `≤ 2026-11-23T00:56:37Z`, predating cohort start `~2026-11-25T20:32:45Z`; `ORGANISM_SPARSE=0`, `ORGANISM_NOISE_THREAD=0`; `v1` mouth `action_codes` have no pairwise-overlap order prior (`G = I_4`, `max |G_ab| < 1e-12`), higher-order code structure is quarter-wise `Z_4` Fourier characters (`worlds.py:61-75, 127-129`, so relabeling by `π = [0, 2, 1, 3]` cannot be undone by a site permutation plus per-site phase shift), and behavioural equivariance (`learned_g2_perm = 0.502 ≥ learned_g2 = 0.463`, `p = 0.8274`) bounds any `v1`-side order effect at `n = 20`), coupled at `J_mouth = 1.6` to an operator organ. Two built-in priors remain in the organ: (i) a hard-coded sensory half-split slot router (`[0:W/2]`, `[W/2:W]`) with `2 × 8 × 32` learned half-key banks, and (ii) rank-1 `U(1)` phase-addition composition (`14` real transport parameters: `4 U + 4 R + 2 W + 4` readout angles).
>
> 1. **Confirmed N1 falsifier (`E1` PASS).** `v2`'s fixed quadrant readout `c_a = exp(i a π/2)` cannot express the non-affine relabeling `π = [0, 2, 1, 3]`: held-out accuracy on fresh seeds `221–240` is **`0.161`** (`95% t-CI [0.108, 0.214]`, `0/20` perfect — significantly below the random-reward null `0.259`, two-sided Wilcoxon `p = 0.0028`). On paired dev seeds `101–105`, the same readout scores `0.874` on unrelabeled `G2` versus `0.164` on `G2_perm`. `v2`'s `G2` generalization relied on a built-in output-order prior.
> 2. **Preregistered negative for order-free rescue (`E2`, `E3`, `E5`, `E7` FAIL).** Four learned unit-circle readout angles (`c_a = exp(i θ_a)`, i.i.d. uniform initialization on `S^1`, local reward-only two-phase symmetric EP on a Boltzmann readout free energy, EP–FD cosine `0.999918` at init and `≥ 0.999996` across all `120` trained runs) yield **`0.463`** (`[0.296, 0.629]`) on `G2` and **`0.502`** (`[0.317, 0.686]`) on `G2_perm`. The two are statistically indistinguishable (paired difference `-0.039`, `95% t-CI [-0.314, +0.236]`, two-sided Wilcoxon `p = 0.8274`), consistent with `S_4` equivariance. However, they **fail** preregistered survival (`E2`/`E3`: lower 95% CI `> 0.50`), rule specificity over structurally impossible `XOR` (`E5`: `G2` `p = 0.0628`, `G2_perm` `p = 0.0158`), and superiority over the rate-matched null at `p < 0.01` (`E7`: `G2` `p = 0.0855` — `8.6×` above `0.01`, failing `0.05` too; `G2_perm` `p = 0.0336`). **`E4`** (`learned_g2_perm` > `fixed_g2_perm`, `+0.341`, `p = 9.21e-04`) passes by construction against an inexpressive baseline. **Order-free rescue of `G2` is not established.**
> 3. **Bounded exploratory signal (post-hoc).** Across the two learned cyclic-group arms, **`11/20` distinct seeds** (`12/40` runs: `5/20` on `G2`, `7/20` on `G2_perm`; only seed `225` in both) achieved literal coupled `test_acc = 1.000` (all `12/12` verified `== 1.000` and exact `16/16` on `op_action_grid_4x4`), versus **`0/20` seeds** across the two reward-null arms (post-hoc exact 1-sided sign test **`p = 2^-11 = 4.88e-04`**; per-arm exact 1-sided McNemar vs rate-matched null: `5/20 vs 0/20`, `p = 0.0312`; `7/20 vs 0/20`, `p = 0.0078`). In those `12` exact runs, learned readout phases sit in the rule's exact cyclic order with min gaps `59.2–86.9°` (mean `73.3°`; all gaps `59.2–117.9°`), and permuting `U_ops` destroys generalization (paired Wilcoxon `p = 2.97e-04` for `G2`, `p = 0.0043` for `G2_perm`, both surviving Holm correction). Label-order-free cyclic readout learning genuinely occurs in `12/40` runs (`11/20` seeds), but is unreliable.
> 4. **Integration hazards.** The `I_op = 0` active op-branch path is bit-identical to unmodified `v1` (N4: seed `101`, `1316/1316` op-branch reads, `0` digest diffs). At `J_mouth = 1.6`, `I_op` dominates `v1`'s mouth (`op_off` held-out `0.000`). On random Gate cue streams (`S9`), triggers occur almost exclusively on newly carved random-stream slots (`26/27` at `n64`/`n256 cap=32`; `376/376` at `n256 uncapped`, `1.84%` trigger rate) and flip `v1`'s mouth action in `70.4%–73.5%` of checked triggers on the three larger streams (with a small-`n` outlier of `20.0%`, `1/5`, at `n64 uncapped`, `P(X ≤ 1 | n=5, p=0.75) = 0.016`) — consistent on the larger streams with the `75%` expectation of a random 4-action override. Mouth arbitration remains unsolved.

---

## 1. Provenance, P1 Resolution, Lock Integrity & Unlocked-Diagnostic Disclosures

### 1.1 Resolution of P1 (Concurrent Repo Commits vs Bit-Identical `v1` Core)
During the `~2026-11-25T20:32:45Z` start (first record ended `2026-11-25T20:33:58Z`) to `2026-11-25T21:58:02Z` fresh cohort, concurrent threads committed `MotherSpineSU2SL`, `d391`, `d392`, and view renders directly in `foundation-lean-integrate2` (`W2`, the import root itself) across `ea49c9566..24190250c` (exact commits hashed: `ea49c9566`, `9a811025e`, `2be72ef75`, `66c58db62`, `416f92198`, `24190250c`). Exact `git ls-tree`, `git diff --name-status`, and `os.stat` mtime checks confirm **zero lines of `v1` organism code changed** (committed or uncommitted):

| Repository | At `n4_v1` (`20:30:05Z`, recorded) | At Cohort End (`21:58Z`, `git reflog`) | `lm_core/organism/*.py` + `fast_lattice` Tree SHA-256 (`14` entries) |
|---|---|---|---|
| `foundation-lean-integrate2` (W2, import root) | `2be72ef75` (`dirty=False`) | `24190250c` (`dirty` not recorded at cohort end) | `3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52` (identical across all 6 commits) |
| `foundation-organism` (reference mirror) | `ea49c9566` (`dirty=True`, untracked `d334_k16/probe/inuse.pid`) | `24190250c` (`dirty` not recorded at cohort end) | `3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52` (identical across all 6 commits) |

- `git diff --stat ea49c9566..24190250c -- ':(glob)experiments/lm_core/organism/*.py' 'experiments/lm_core/organism/fast_lattice'`: **empty (0 files changed, 0 insertions, 0 deletions)**.
- `git diff --name-status ea49c9566..24190250c -- experiments/lm_core`: **`25` strictly added (`A`) files** inside `experiments/lm_core/organism/studies/d391_su2_pattern_sep_v23/` and `studies/d392_nonabelian_so4_centerpiece/`, plus **`4` modified (`M`) documentation/map files** (`nursery_gate_v0/v15/DESIGN.md`, `reconciliation/FORMAL_DECLARATION_MAP_2026-08-07.md`, and `reconciliation/formal_map/formal_declaration_map.{json,tsv}`), with **`0` `.py` files modified anywhere under `experiments/lm_core/`** (full file list archived in `audit_verification.json`).
- **Uncommitted-edit check (`os.stat` UTC mtimes):** Across all `17` `v1`-core files (all `13` top-level `experiments/lm_core/organism/*.py` modules + all `4` files in `experiments/lm_core/organism/fast_lattice/`), the latest filesystem modification time is **`2026-11-23T00:56:37Z`** (`organism/organism.py`) — predating cohort start `~2026-11-25T20:32:45Z` by nearly 3 days, ruling out uncommitted in-place edits during the cohort.
- Full `git log`, `git reflog`, `git diff --name-status`, per-file UTC mtimes, and per-commit tree hashes are archived in [audit_verification.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/audit_verification.json).

### 1.2 Lock Timing & Scratch-Code Pinning
- [PREREG_LOCK.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/PREREG_LOCK.json) was locked at **`2026-11-25T20:32:29Z`** with `fresh_runs_present_at_lock_time = 0`.
- Records are timestamped when each run **ends**. The earliest fresh record (`fresh_fixed_g2_perm_s221.json`) ended at **`2026-11-25T20:33:58Z`** after `72.8s`, placing Worker A/B startup at **`~2026-11-25T20:32:45Z`** (`~16 s` after lock), and the final fresh record (`fresh_learned_random_reward_null_s240.json`) ended at **`2026-11-25T21:58:02Z`** (`n = 140` fresh runs total).
- Locked script SHA-256 digests (verified bit-exact across `PREREG_LOCK.json`, `runs/n4_v1.json`, and all `140/140` fresh run JSONs):
  - [operator_organ.py](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/operator_organ.py): `b8b243c1979aad75f9b2eb277d90d2fc0d3c07594e0b3ce27e7cd28a3e4ddd30`
  - [run_experiments.py](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/run_experiments.py): `9fd10fbf65e5275e655e12678fcf632804421d2c22f78881e35f408fdda88c75`
  - [aggregate_results.py](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/aggregate_results.py): `ec5fb77259768e69561ab8ae76ec43391e7e5521a9081b57dd07e7636901641c`
  - [dev_tune.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/dev_tune.json): `82b870fc5b830da5c356a7cb767925bef751a156f08b332c1bbe405444048537`
- Environment overrides enforced across all runs: `PYTHONDONTWRITEBYTECODE=1`, `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `NUMBA_NUM_THREADS=1`, **`ORGANISM_SPARSE=0`**, **`ORGANISM_NOISE_THREAD=0`**. All "real `v1`" claims apply specifically to this exact-path configuration.

### 1.3 Disclosures of Pre-Lock Dev History & Minor Key Naming (Opus P2, P3, P5)
- **P2 (Dev-tuning history):** [dev_tune.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/dev_tune.json) documents all 8 real-`v1` dev (`101–105`) candidates explored on earlier, unlocked iterations of the scratch code prior to locking `PREREG_LOCK.json` (**those pre-lock iterations of `operator_organ.py` / `run_experiments.py` were overwritten in place and cannot be recovered**, and the candidate accuracies in `dev_tune.json` were transcribed by hand from inline dev-sweep logs). Early exploratory runs tested an explicit pairwise phase-dispersion term (`sep_c ∈ {0.03, 0.08}` in archived pre-lock [dev_precheck.py](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/dev_precheck.py), removed after dev testing showed it froze initial `S^1` cyclic orders; `dev_precheck.py` is archived as-run and does not run against locked `operator_organ.py`), as well as exploratory settings (`J_mouth = 1.8`, `neg_scale = 0.8`, `J_damp = 1.0`) that the locked runner's `DEV_CANDIDATES` dict cannot express. **The winning candidate (`S1_ch1_g07_lrc50_lrop35`, promoted verbatim into locked `LEARNED_PHASE_CONFIG`) ran with `sep_c` completely removed (`sep_c = 0`, pure Boltzmann readout free energy).** Six of the eight candidate names in `dev_tune.json` were executed via inline dev sweeps rather than `DEV_CANDIDATES`, and `DEV_CANDIDATES['cdisk_ch1_g25_lrc15_wd12_ic10']` in locked `run_experiments.py` inherits `LEARNED_PHASE_CONFIG`. None of the fresh seeds `221–240` were touched during dev tuning.
- **P3 (Unlocked dev diagnostics `S1/S2` and `S9`):** `S1/S2` (`19:23–20:00Z`) and `S9` (`19:07–19:20Z`) ran on dev seeds `101–105` prior to `PREREG_LOCK.json` and do not carry per-record code SHAs; they are therefore **unlocked dev diagnostics**. Parity on the fixed-config `J = 1.6` path is confirmed (`[0.458, 1.000, 0.910, 1.000, 1.000]` matches identically across `S1/S2`, `S9` pre-stream `G2`, and `dev_tune.json`).
- **P5 (`n4_v1.json` gradcheck key name):** In [runs/n4_v1.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/runs/n4_v1.json), the key `gradchecks.boltzmann_n_ch2` actually stores the `n_ch = 1` complex-disk Boltzmann gradcheck at `γ = 2.5` (as recorded in its own `n_ch: 1`, `boltz_gamma: 2.5` fields).

---

## 2. Test 1 — N4 Op-Branch Bit-Identity, S11 Coupling Audit & `v1` `action_codes` Gram Audit

### 2.1 N4 Active Op-Branch Bit-Identity (`I_op = 0`)
Source: [runs/n4_v1.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/runs/n4_v1.json)

- `extra_drive` is sized from `self.body.first_hidden` and indexed via `extra_drive[self.body.mouth]`, with startup assertions `body.mouth == slice(width, 2 * width)` and `body.first_hidden == 2 * width` matching `dynamics.py:1320-1323, 1397-1398`.
- Running `OperatorOrganism(..., operator_organ=True, op_force_zero_current=True)` vs unmodified `lm_core.organism.Organism` on canonical `G2` seed `101` (`per_cue = 96`, `eval_reps = 24`, `tag = 60`):
  - **`op_clamped_branch_calls = 1316`** (`== factored_reads = 1316` out of `1344` total reads).
  - **`train_reward_rate`:** `0.778125 == 0.778125` | **`train_acc`:** `0.900000 == 0.900000` | **`test_acc`:** `0.000000 == 0.000000`.
  - **`organism_digest` SHA-256 diffs across all 11 mutable arrays/counters (`C`, `state`, `in_use`, `presentations`, `stats`, `elapsed`, `bank_state`, `amp_mean`, `bank_resource`, `key_weight`, `ctx_w`):** **`{}` (PASS — bit-exact)**.
- Scope limit: N4 covers seed `101` under the `v2` config and verifies zero-current equivalence; placement of nonzero current into the mouth is corroborated by `S1` (`op_off` held-out `0.000` vs `v1_zeroed` `0.900`) plus the `body.mouth` slice assertion.

### 2.2 S11 `organism.py` Coupling Audit
- **Recall windows per `respond`:** Exactly `1` (`organism.py:3001-3005`, `_route` is the sole site setting `_window_clock = 'recall'` and clears it in `finally`).
- **`v1` EP rule:** Symmetric two-phase (`organism.py:4270-4298`, `_ep_measure` computes `(pair_correlations(+nudge) - pair_correlations(-nudge)) / (2 * nudge)` with `_window_clock = 'learn'` and `target != None`), so `I_op = 0` in both EP phases. There is no spurious free-vs-nudged contrastive term; `I_op` influences `_ep_measure` only via the continuous-trajectory starting state (before 600 settling steps) and the `frozen_inhibition` snapshot at recall end.

### 2.3 Audit of `v1` `action_codes` Constructor, Gram Matrix & Higher-Order Structure (Opus #13 / B1)
Source: [audit_verification.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/audit_verification.json) (`action_codes_gram_audit`)

- **Canonical-world parity:** Verified `np.array_equal` between `make_canonical_factor_rule_world(seed, rule, width=64).action_codes` and `make_factor_world(seed, 'G2', width=64).action_codes` across all `20` fresh seeds `221–240` and all `5` dev seeds `101–105` for every rule `['G2', 'G2_perm', 'xor', 'random_table']` (`canonical_world_action_codes_equal_all_rules = True`).
- **Constructor (`worlds.py:61-75, 127-129`):** `_actions(rng, width)` calls `fourier_codes(rng.uniform(-π, π, width), _quarter_of_site(width))`, producing **quarter-wise `Z_4` DFT/Fourier characters** `A_a[k] = base[k] + a · q(k) · (π/2) (mod 2π)` where `q(k) ∈ {0, 1, 2, 3}` partitions the `64` mouth sites into 4 quarters (`exact_z4_character_structure_all_seeds = True`).
- **Pairwise Gram matrix (`G = I_4`):** Across all `20` fresh seeds `221–240` (and dev `101–105`), `G_ab = (1/W) <exp(i A_a), exp(i A_b)>` is exact identity up to floating-point rounding (`offdiag_abs_max_raw = 2.22e-16 < 1e-12`). Paired adjacent-vs-opposite `t`-tests on those `~1e-16` floating-point residuals give `p = 0.0164` (`|G|`) and `p = 0.0081` (`Re G`) on `221–240` (and `p = 0.1892` / `0.2454` on dev `101–105`).
- **Higher-order structure & non-exchangeability under `π = [0, 2, 1, 3]`:** Because the codes are quarter-wise `Z_4` characters (`c_a ⊙ c_b ∝ c_{(a+b) mod 4}`), sitewise superposition amplitudes `|exp(i A_a[k]) + exp(i A_b[k])|` take `[0.0, 1.414214, 2.0]` (`{0, √2, 2}`) for adjacent pairs vs `[0.0, 2.0]` (`{0, 2}`) for opposite pairs. Since that multiset is invariant under site permutations plus per-site phase shifts, relabeling by `π = [0, 2, 1, 3]` (which swaps adjacent `(0, 1)` with opposite `(0, 2)`) **cannot be undone by any site permutation plus per-site phase shift** (`pi_0213_undoable_by_site_perm_and_phase_shift = False`).
- **Conclusion:** `v1`'s `action_codes` have **no pairwise-overlap order prior (`G = I_4`)**; higher-order code structure is quarter-wise `Z_4` Fourier characters; **behavioural equivariance (`learned_g2_perm = 0.502 ≥ learned_g2 = 0.463`, paired diff `-0.039`, CI `[-0.314, +0.236]`, `p = 0.8274`) bounds any `v1`-side order effect at `n = 20`.**

---

## 3. Learned Readout Phases, Exact EP Gradcheck & Dev Tuning (`101–105`)

- **Anti-collapse mechanism:** Under `v2`'s MSE loss `L_+(o; c_a) = 0.5 |o - c_a|^2`, freeing all four `c_a` creates a trivial zero-loss collapse fixed point `c_0 = c_1 = c_2 = c_3 = c*`. Using the `S_4`-permutation-equivariant local Boltzmann readout free energy `L_+^boltz(o; c, a) = -Re(o* c_a) + (1/γ) log sum_b exp(γ Re(o* c_b))` (with `L_-(o; c_a) = +α Re(o* c_a)`) requires **no hand-added dispersion term** — the log-sum-exp normalization provides principled anti-collapse repulsion while preserving exact local two-phase symmetric EP (`O(β^2)` accuracy on all parameters `U, R, W, c_0..c_3`).
- **Remaining built-in priors & parameter accounting:** The locked learned-phase organ (`S1_ch1_g07_lrc50_lrop35`) retains (i) the hard-coded sensory half-split router (`[0:W/2]`, `[W/2:W]`) with `2 × 8 × 32` complex learned half-key entries, and (ii) rank-1 `U(1)` multiplicative phase composition (`14` real transport parameters: `4 U` angles + `4 R` angles + `2 W` real components + `4` unit-circle readout angles `c_a`).

### Mixed-Reward Finite-Difference EP Gradcheck (Init + Trained S3)

| Configuration | Ideal (`β=1e-3, tol=1e-12`) All / `c`-only cos | Actual (`β=0.05, 250 steps, tol=1e-6`) All / `c`-only cos | S3 Trained Fresh `221–240` All min / mean (and `c`-only min / mean) |
|---|---|---|---|
| **Locked learned-phase (`S^1`, `n_ch=1`, `γ=0.7`)** | `1.0000000000` / `1.0000000000` | `0.9999181` / `0.9999681` | `0.999996` / `0.999999` (`c`-only `0.999993` / `0.999999`, `n=120`) |
| `v2` frozen fixed (`MSE`, `n_ch=2`) | `1.0000000000` / `1.0000000000` | `0.9999665` / `0.9999874` | `0.999812` / `0.999986` (`fixed_g2_perm`, `n=20`) |

- **Convergence & trace assertions (S3, S10):** Across all `120` fresh learned-phase runs, `max_free_residual <= 2.00e-06` and `max_nudged_residual <= 6.00e-06`. On `fixed_g2_perm` (`v2` `n_ch = 2` config), training residuals reach `max_free = 8.51e-03` and `max_nudged = 1.60e-02` (some reads do not reach `1e-6` within 250 steps). `s10_all_trace_matches_gate = True` on all `140/140` fresh runs.
- **Dev tuning (`101–105` only):** Unmodified `v1` alone on dev `101–105` achieved `0–15/96` wins on the hardest cue (`per_seed min cue wins: [5, 0, 15, 0, 2]`). Order-free rank-1 `Z_4` identifiability holds on `4/5` dev (`19/20` `v2`-fresh `201–220`) splits for unrestricted `g, h` and `5/5` (`20/20`) for bijective `g, h`. Full dev tuning table is in [dev_tune.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/dev_tune.json).

---

## 4. Test 2 — N1 Decisive Fresh-Seed Cohort (`221–240`, `n = 20`, Canonical `10/6`)

Source: [results.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/results.json)

### 4.1 Executive Arm Summary (All 7 Arms Paired on Identical Splits, Cue Codes & `tag = 60`)

| Arm (`n = 20`, `221–240`) | Realized Train RR | Train Acc (Mean ± SD) | Held-Out Test Acc (Mean ± SD) | 95% `t`-CI | 95% Bootstrap CI | Exact (`≥0.95`) | Test `I_v1` / `I_op` RMS |
|---|---|---|---|---|---|---|---|
| `fixed_g2_perm` (`v2` fixed `e^{iaπ/2}`, `π=[0,2,1,3]`) | `0.825` | `0.964 ± 0.045` | **`0.161 ± 0.113`** | `[0.108, 0.214]` | `[0.113, 0.210]` | `0/20` | `0.632` / `1.296` |
| `learned_g2` (4 learned `S^1` angles, `G2`) | `0.764` | `0.871 ± 0.108` | **`0.463 ± 0.355`** | `[0.296, 0.629]` | `[0.318, 0.619]` | `5/20` | `0.631` / `2.057` |
| `learned_g2_perm` (4 learned `S^1` angles, `π=[0,2,1,3]`) | `0.781` | `0.899 ± 0.109` | **`0.502 ± 0.394`** | `[0.317, 0.686]` | `[0.339, 0.675]` | `7/20` | `0.623` / `2.069` |
| `learned_xor` (`f1 XOR f2`, rank-1 `U(1)`) | `0.759` | `0.836 ± 0.118` | **`0.308 ± 0.191`** | `[0.219, 0.398]` | `[0.228, 0.389]` | `0/20` | `0.624` / `2.058` |
| `learned_random_table` (leak detector) | `0.759` | `0.846 ± 0.070` | **`0.275 ± 0.172`** | `[0.194, 0.355]` | `[0.203, 0.351]` | `0/20` | `0.637` / `1.996` |
| `learned_random_reward_null` (`p = 0.25`) | `0.254` | `0.266 ± 0.097` | **`0.259 ± 0.093`** | `[0.216, 0.303]` | `[0.219, 0.298]` | `0/20` | `0.316` / `0.176` |
| `learned_rate_matched_null` (`p = 0.85`, S4) | `0.856` | `0.230 ± 0.114` | **`0.292 ± 0.166`** | `[0.214, 0.370]` | `[0.224, 0.363]` | `0/20` | `0.651` / `2.285` |

- **Current-dominance & null-matching caveats (Opus 3h / #12):**
  - In `learned_g2` and `learned_g2_perm`, `I_op` averages `2.057`–`2.069` RMS against `I_v1 ≈ 0.631` RMS (`I_op` on the `12` exact solutions averages `2.238` RMS, range `2.154–2.291`).
  - `learned_random_reward_null` (`p = 0.25`, realized RR `0.254`) has `I_op = 0` on **`17/20` seeds** (effectively a `v1`-alone null because `W` never grows under sparse random rewards). Only `learned_rate_matched_null` (`I_op = 0` on `0/20` seeds, mean `I_op = 2.285` RMS) tests a loud, uninformed op module.
  - `learned_rate_matched_null` (`p = 0.85`, realized RR `0.856`) was matched to `v2`'s training reward rate (`~0.86`); the learned arms realized slightly lower training reward rates (`0.764` and `0.781`).
- **Cross-cohort comparison caveat (Opus #6):** We do not attribute any fixed fraction of `v2`'s `0.808` held-out accuracy to the output-order prior: `v2`'s `0.808` was measured on a different cohort (`201–220`), there is no `fixed_g2` arm on `221–240`, and the learned arms changed four things simultaneously (`n_ch: 2→1`, MSE→Boltzmann, `γ`, `lr_c`). The `0.81 → ~0.48` difference conflates prior removal with those architecture changes; only the paired dev contrast (`fixed_g2 = 0.874` vs `fixed_g2_perm = 0.164`) directly isolates readout order.

### 4.2 Pre-Registered Endpoint Scorecard (Verbatim from `PREREG_LOCK.json`)

| Endpoint | Pre-Registered Criterion | Observed (`221–240`) | Verdict |
|---|---|---|---|
| **E1** | `fixed_g2_perm` mean `< 0.50` (confirms Opus N1 prior) | `mean = 0.161`, `CI [0.108, 0.214]` | **PASS** |
| **E2** | `learned_g2` lower 95% `t`-CI `> 0.50` | `mean = 0.463`, `CI [0.296, 0.629]` | **FAIL** |
| **E3** | `learned_g2_perm` lower 95% `t`-CI `> 0.50` | `mean = 0.502`, `CI [0.317, 0.686]` | **FAIL** |
| **E4** | `learned_g2_perm > fixed_g2_perm` (`diff > 0.25`, Wilcoxon 1-sided `p < 0.01`) | `diff = +0.341`, `p = 9.21e-04` | **PASS** (vs inexpressive baseline) |
| **E5** | Both `learned_g2` & `learned_g2_perm > learned_xor` (Wilcoxon 1-sided `p < 0.05`) | `G2: p = 0.0628`, `G2_perm: p = 0.0158` | **FAIL** (`G2` fails `0.05` vs impossible task) |
| **E6** | `learned_random_table` near chance (`0.25 ∈ CI` or `mean ≤ 0.30`) | `mean = 0.275`, `CI [0.194, 0.355]` | **PASS** (no leak) |
| **E7** | Both `G2` & `G2_perm > rate_matched_null` (Wilcoxon 1-sided `p < 0.01`) | `G2: p = 0.0855`, `G2_perm: p = 0.0336` | **FAIL** (`G2` is `8.6×` above `0.01`, fails `0.05` too) |

### 4.3 Paired Wilcoxon, Mann–Whitney U & Holm–Bonferroni Correction Across All 13 Tests (Opus S7, #5)

| Comparison | Mean Diff | Paired Wilcoxon (`pos/neg/tie`, raw `p`) | Holm-Adjusted `p` (`m = 13`) | Mann–Whitney (`U`, `r`, 1-sided `p`) |
|---|---|---|---|---|
| `learned_g2_perm` > `fixed_g2_perm` (E4) | `+0.3410` | `14/4/2`, `1s 9.21e-04` | **0.0111** | `U=305.0`, `r=+0.525`, `0.0021` |
| `learned_g2` vs `learned_g2_perm` (S_4 symmetry) | `-0.0392` | `11/7/2`, `2s 0.8274` | 0.8274 | `U=195.5`, `r=-0.022`, `0.5546` |
| `learned_g2` > `random_reward_null` (p=0.25) | `+0.2031` | `13/6/1`, `1s 0.0121` | 0.1089 | `U=265.0`, `r=+0.325`, `0.0403` |
| `learned_g2` > `rate_matched_null` (E7) | `+0.1705` | `11/8/1`, `1s 0.0855` | 0.2513 | `U=253.0`, `r=+0.265`, `0.0766` |
| `learned_g2` > `random_table` | `+0.1878` | `12/6/2`, `1s 0.0291` | 0.2035 | `U=258.5`, `r=+0.292`, `0.0575` |
| `learned_g2` > `learned_xor` (E5) | `+0.1542` | `12/8/0`, `1s 0.0628` | 0.2513 | `U=237.5`, `r=+0.188`, `0.1574` |
| `learned_g2_perm` > `random_reward_null` (p=0.25) | `+0.2424` | `11/9/0`, `1s 0.0768` | 0.2513 | `U=252.0`, `r=+0.260`, `0.0811` |
| `learned_g2_perm` > `rate_matched_null` (E7) | `+0.2097` | `12/8/0`, `1s 0.0336` | 0.2035 | `U=241.5`, `r=+0.207`, `0.1320` |
| `learned_g2_perm` > `random_table` | `+0.2271` | `11/8/1`, `1s 0.0383` | 0.2035 | `U=253.5`, `r=+0.268`, `0.0744` |
| `learned_g2_perm` > `learned_xor` (E5) | `+0.1934` | `14/6/0`, `1s 0.0158` | 0.1266 | `U=238.5`, `r=+0.193`, `0.1508` |
| `learned_g2` > `U_ops` random perm ablation | `+0.3340` | `16/1/3`, `1s 2.97e-04` | **0.0039** | `U=327.5`, `r=+0.637`, `2.43e-04` |
| `learned_g2_perm` > `U_ops` random perm ablation | `+0.2816` | `12/5/3`, `1s 0.0043` | **0.0429** | `U=281.5`, `r=+0.407`, `0.0136` |
| `fixed_g2_perm` vs `random_reward_null` (below chance) | `-0.0986` | `3/17/0`, `2s 0.0028` | **0.0310** | `U=100.0`, `r=-0.500`, `0.9968` |

- **Multiplicity check:** Only **4 of 13** contrasts survive Holm–Bonferroni correction at `α = 0.05`: both `U_ops` permutation ablations, `E4` (`learned_g2_perm > fixed_g2_perm`), and `fixed_g2_perm` scoring below `random_reward_null`. **None** of the learned-vs-null, learned-vs-random-table, or learned-vs-XOR mean-accuracy contrasts survive Holm correction.

### 4.4 Post-Hoc Per-Seed Exact Recovery & Conditional Phase-Order Diagnostics (Opus #3, #4)

- **Valid post-hoc per-seed test (unit of replication = seed `n = 20`):** Across `20` fresh seeds, **`11/20` distinct seeds** (`[224, 225, 228, 229, 230, 231, 233, 236, 237, 238, 240]`) achieved literal coupled `test_acc = 1.000` (and exact `16/16` on `op_action_grid_4x4`) in at least one of the two learned cyclic arms (`5/20` on `G2`: `[224, 225, 228, 236, 240]`; `7/20` on `G2_perm`: `[225, 229, 230, 231, 233, 237, 238]`; overlap on only `1` seed, `[225]`, vs `1.75` expected under independence), versus **`0/20` seeds** across the two reward-null arms:
  - Exact 1-sided sign test (`11` vs `0` discordant seeds): **`p = 2^-11 = 4.88e-04`** (post-hoc).
  - Per-arm exact 1-sided McNemar vs `rate_matched_null` (`0/20`): `learned_g2` (`5/20 vs 0/20`, `p = 0.0312`); `learned_g2_perm` (`7/20 vs 0/20`, `p = 0.0078`) (post-hoc).
- **Conditional cyclic-order rates (Opus #4 — why raw crossover count is NOT evidence):** With i.i.d. uniform initial angles on `S^1`, `2/3` (`66.7%`) of runs start outside any given dihedral class by base rate alone.
  - `P(end in target order | started wrong)` = `14/27` (`51.9%`) vs `P(end in target order | started right)` = `6/13` (`46.2%`) — initial cyclic order has no detectable effect.
  - Ending in the target cyclic order occurred in `20/40` learned cyclic runs (`10/20` `G2`, `10/20` `G2_perm`) and `18/40` reward-null runs (`8/20` random-reward, `10/20` rate-matched). Cyclic order alone is NOT a signal; only **order + phase separation (`min_gap = 59.2–86.9°`, mean `73.3°`, vs median `0.04°` / `7.46°` on the nulls) + exact held-out generalization** distinguishes the `12` exact solutions.
  - `U_ops` slot-permutation ablation on `learned_g2` collapses `0.463` → `0.128` (random perm) / `0.062` (derangement); on `learned_g2_perm`, `0.502` → `0.220` / `0.066`.

Learned readout phase geometry on all `12` exact (coupled `test_acc = 1.000`, op grid `16/16`) fresh runs (`min_gap = 59.2–86.9°`, mean `73.3°`):

| Arm | Seed | Initial Order | Final Order | Final `θ_0..θ_3` (deg) | Min Gap (deg) |
|---|---|---|---|---|---|
| `learned_g2` | `224` | `[0, 2, 1, 3]` | `[0, 1, 2, 3]` | `[+213.8, +124.8, +38.0, +307.4]` | `86.9°` |
| `learned_g2` | `225` | `[0, 1, 3, 2]` | `[0, 1, 2, 3]` | `[+356.1, +254.9, +157.2, +78.3]` | `78.9°` |
| `learned_g2` | `228` | `[0, 1, 3, 2]` | `[0, 1, 2, 3]` | `[+73.2, +153.7, +239.3, +334.6]` | `80.4°` |
| `learned_g2` | `236` | `[0, 1, 2, 3]` | `[0, 1, 2, 3]` | `[+81.8, +143.7, +215.4, +330.6]` | `61.9°` |
| `learned_g2` | `240` | `[0, 1, 2, 3]` | `[0, 1, 2, 3]` | `[+228.7, +142.5, +56.3, +317.8]` | `86.1°` |
| `learned_g2_perm` | `225` | `[0, 1, 3, 2]` | `[0, 2, 1, 3]` | `[+66.0, +227.1, +324.8, +148.2]` | `78.9°` |
| `learned_g2_perm` | `229` | `[0, 1, 2, 3]` | `[0, 2, 1, 3]` | `[+297.9, +170.7, +235.3, +52.8]` | `62.6°` |
| `learned_g2_perm` | `230` | `[0, 1, 3, 2]` | `[0, 2, 1, 3]` | `[+317.6, +156.0, +231.1, +62.1]` | `75.2°` |
| `learned_g2_perm` | `231` | `[0, 1, 2, 3]` | `[0, 2, 1, 3]` | `[+331.0, +200.1, +86.0, +264.3]` | `64.2°` |
| `learned_g2_perm` | `233` | `[0, 2, 1, 3]` | `[0, 2, 1, 3]` | `[+330.7, +181.4, +67.9, +271.6]` | `59.2°` |
| `learned_g2_perm` | `237` | `[0, 1, 3, 2]` | `[0, 2, 1, 3]` | `[+20.6, +225.5, +305.7, +122.1]` | `74.9°` |
| `learned_g2_perm` | `238` | `[0, 1, 3, 2]` | `[0, 2, 1, 3]` | `[+95.0, +239.3, +165.2, +349.5]` | `70.3°` |

### 4.5 Opus N2 Classification of `op_action_grid_4x4` With Bijectivity Filter (Opus #7)

Unfiltered `classify_action_grid_4x4` counts degenerate merged-row/column grids (even constant grids) as `Z_4`-additive, inflating null/random counts. Applying a **bijectivity filter** (`4` distinct rows and `4` distinct columns) cleanly isolates genuine `Z_4`-additive grids:

| Arm (`221–240`, `n = 20`) | Unfiltered `Z_4`-Additive (any `π`) | Bijective `Z_4`-Additive (any `π`) | Bijective `Z_4`-Additive (fixed `[0,1,2,3]`) | Exact Rule Match (`16/16`) | Aggregate Test Errors (`bit0` / `bit1` / `both`) |
|---|---|---|---|---|---|
| `learned_g2` | `10/20` | `6/20` (`[224, 225, 228, 234, 236, 240]`) | `6/20` (`[224, 225, 228, 234, 236, 240]`) | `6/20` | `18` / `22` / `21` |
| `learned_g2_perm` | `10/20` | `7/20` (`[225, 229, 230, 231, 233, 237, 238]`) | `0/20` (`[]`) | `7/20` | `17` / `19` / `19` |
| `learned_xor` | `11/20` | `3/20` (`[221, 225, 229]`) | `2/20` (`[221, 229]`) | `0/20` | `25` / `25` / `25` |
| `learned_random_table` | `10/20` | `0/20` (`[]`) | `0/20` (`[]`) | `0/20` | `26` / `29` / `32` |
| `learned_rate_matched_null` | `15/20` | `0/20` (`[]`) | `0/20` (`[]`) | `0/20` | `34` / `28` / `22` |
| `learned_random_reward_null` | `0/20` | `0/20` (`[]`) | `0/20` (`[]`) | `0/20` | `34` / `24` / `33` |

- **Op-only grid vs coupled test accuracy note:** Table 4.5 classifies the standalone operator readout grid `op_action_grid_4x4`. On `learned_g2`, seed `234` achieves an exact `16/16` op-only grid (`6/20` exact rule match) while coupled real-`v1` held-out accuracy is `0.646` (`5/20` coupled `≥ 0.95` in Table 4.1).
- **Aggregate `learned_xor` errors:** Exactly **`25` / `25` / `25`** across `bit0_only`, `bit1_only`, and `both_bits` — completely uniform in aggregate across the 20 seeds.
- **Algebraic consistency check on bijective fixed-order XOR grids:** Only `3/20` XOR grids (`[221, 225, 229]`) are bijectively `Z_4`-additive (vs `0/20` each on `random_table`, `rate_matched_null`, and `random_reward_null`). On the `2` bijective fixed-order XOR grids (`[221, 229]`; seed `237` has a degenerate column map `h`), **`5/5` (`100%`)** of held-out errors are `±2` (`bit1_only`), as algebraically expected for any fixed-order `Z_4`-additive approximation to XOR.

---

## 5. Test 3 — S1/S2 Direct Counterfactuals, `J_mouth` Sweep & Counterfactual Hygiene (Dev `101–105`, Unlocked Diagnostic)

Sources: [results.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/results.json) (`s1_s2_counterfactuals_and_J_sweep_dev_101_105`), [audit_verification.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/audit_verification.json) (`counterfactual_hygiene_audit`, `unmodified_v1_dev_101_105`).

### 5.1 Direct Eval Counterfactuals vs Self-Contained Unmodified `v1` Baseline (Dev `101–105`)
Every entry is a real `gate.evaluate(..., eval_reps=24)` run. Note: `v1_zeroed` zeroes only the `mouth ↔ hidden` blocks of `body.C` (`body.C[mouth, sensory]` and `body.C[mouth, mouth]` are already identically `0.0` per `body.py:92-96`, verified max abs `0.0` / `0.0`; transient `substrate.mouth_coupling` / `mouth_avoid` remains enabled during recall).

| Condition (`dev 101–105`, `n = 5`) | Train (`coupled` / `op_off` / `v1_zeroed`) | Test (`coupled` / `op_off` / `v1_zeroed`) | Test RMS `I_v1` / `I_op` (unclipped 95% `t`-CI) |
|---|---|---|---|
| **Unmodified `v1` alone** (`Organism`, no op organ) | `—` / **`0.871 ± 0.079`** / `—` | `—` / **`0.000`** / `—` | `—` |
| `J_mouth = 0.4` | `0.945` / `0.953` / `1.000` | **`0.004`** / `0.000` / `0.906` | `0.677` `[0.656, 0.699]` / `0.331` `[0.295, 0.366]` |
| `J_mouth = 0.8` | `0.953` / `0.838` / `0.960` | **`0.631`** / `0.000` / `0.800` | `0.665` `[0.631, 0.699]` / `0.671` `[0.626, 0.715]` |
| `J_mouth = 1.6` | `1.000` / `0.882` / `1.000` | **`0.874`** / `0.000` / `0.900` | `0.637` `[0.629, 0.645]` / `1.303` `[1.128, 1.479]` |
| `J_mouth = 3.2` | `0.980` / `0.893` / `0.980` | **`0.667`** / `0.000` / `0.667` | `0.621` `[0.590, 0.652]` / `2.477` `[2.207, 2.747]` |

- **Baseline correction (Opus #10):** Unmodified `v1` alone scores `0.871` on train (`per_seed = [0.9, 0.821, 0.971, 0.767, 0.896]`) and `0.000` on test. Standalone `v1` (`op_off`) train accuracy across `J ∈ {0.4, 0.8, 1.6, 3.2}` is non-monotone (`0.953`, `0.838`, `0.882`, `0.893`), and at `J = 1.6` (`0.882`) does **not** fall below unmodified `v1` (`0.871`; seed `101` is `0.900` in both). The earlier "`-7 pp` cost" wording was erroneous because it compared `J = 1.6` against `J = 0.4` rather than unmodified `v1`.
- **Crossover & student observation:** `I_op` crosses `I_v1` at `J = 0.8` (`0.671` vs `0.665`, coupled test `0.631`) and dominates at `J = 1.6` (`1.303` vs `0.637`, coupled test `0.874 ≈ 0.900` `v1_zeroed`). At `J = 0.4`, `v1` wins the mouth during both training and test (`coupled = 0.004`), yet `v1_zeroed` achieves `0.906` held-out because the op module learned cleanly as `v1`'s student.

### 5.2 Counterfactual Hygiene Spot Check (Opus #9 / B3)
Checked all 11 `organism_digest` fields on trained seed `101` (`J = 1.6`) across `gate.evaluate(..., learn=False)` and compared the 4-array restore used in `S1/S2` and `S9` against **clean `pickle.loads(pickle.dumps(org))` copies per condition** ([audit_verification.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/audit_verification.json)):
- Fields that changed during `learn=False` evaluation: `['amp_mean', 'bank_resource', 'bank_state', 'elapsed', 'state']`.
- Non-restored fields (`C`, `in_use`, `presentations`, `stats`, `amp_mean`, `key_weight`, `ctx_w`) that changed: **`['amp_mean']`** (unchanged: `['C', 'ctx_w', 'in_use', 'key_weight', 'presentations', 'stats']`).
- **Spot-check verification scope:** On the tested cases — seed `101` at `J = 1.6` (`6` S1 cells: `coupled`/`op_off`/`v1_zeroed` × `train`/`test`, **`max_abs_diff = 0.00000000`**, `exact_match = True`) and `5` `G2` test presentations (`_paired_mouth_flip_check`, **`5/5` exact action matches**, `exact_match = True`) — the `amp_mean` drift had zero effect on action selection. The remaining `19` `S1/S2` dev seed×`J` runs and `S9` random-stream triggers were not re-run on pickled copies.

---

## 6. Test 4 — S9 Trained-Module False-Trigger Audit (Dev `101–105`, Unlocked Diagnostic)

Source: [results.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/results.json) (`s9_trained_false_trigger_dev_101_105`)

Starting from a `G2`-trained `OperatorOrganism` (pre-stream `G2` test mean `0.874`, `4+4` carved slots), we streamed `64` and `256` random Gate bandit cues (`16` presentations/cue, `learn = True` on half-keys) and ran paired state-snapshot counterfactuals (`coupled` vs `op_off`) on triggered reads:

| Stream (`n = 5` dev seeds) | Mean Trigger Rate | Total Triggers (`on orig G2 slots` / `on newly carved slots`) | Mouth-Flip Rate Given Trigger |
|---|---|---|---|
| `n = 64`, `max_slots = 32` | `0.00527` (`0.53%`) | `27` (`1` G2 / `26` new) | **`70.4%`** (`19/27`) |
| `n = 64`, `uncapped` | `0.00098` (`0.10%`) | `5` (`0` G2 / `5` new) | **`20.0%`** (`1/5`) |
| `n = 256`, `max_slots = 32` | `0.00132` (`0.13%`) | `27` (`1` G2 / `26` new) | **`70.4%`** (`19/27`) |
| `n = 256`, `uncapped` | `0.01836` (`1.84%`) | `376` (`0` G2 / `376` new) | **`73.5%`** (`147/200`) |

- **Mechanism clarification (Opus #8 / B4):** Almost every false trigger (`26/27` at `n64 cap=32`, `26/27` at `n256 cap=32`, `376/376` at `n256 uncapped`) fired on **newly carved slots from the random cue stream itself**, NOT on the original `G2` slots — **likely** because `_match_half` accepts matches on `≥ 4` mutually visible masked sites, allowing unrelated cues to merge and satisfy `is_factored` (per-event overlap counts were not logged).
- **Random-override expectation (Opus B4):** On the three larger streams, flip rates (`70.4%–73.5%`) match the `~75%` expected flip rate when any random-phase current overrides a 4-action mouth; the `n64 uncapped` cell (`20.0%`, `1/5`) is a **small-`n` outlier** (`P(X ≤ 1 | n = 5, p = 0.75) = 0.016`). This demonstrates `I_op` current dominance whenever the router fires, not trained-knowledge specificity.
- **Set A coexistence scope retraction:** On 6-cue Set A trained after `G2`, `A_acc_coupled = 1.000` vs `A_acc_op_off = 1.000` with `0/720` triggers — but that `0`-trigger result is guaranteed by design (6 independent cues give each half-slot at most 1 partner, so `is_factored` cannot fire). A **post-random-stream** Set A trained-memory check was **not** implemented (`org_A_test` evaluated a clean copy of `org_with_A` without running a random-cue stream first); we retract any implication that trained Set A memories were tested after a 64/256-cue random stream.

---

## 7. Open Hypotheses Before Foundation Integration

The following explanations for why `~70%` of learned-phase cyclic runs (`28/40`) fail to reach exact generalization are **untested hypotheses** (not proven findings from this cohort):
1. **Early `I_op` self-teaching hypothesis:** Unlike `J = 0.4` (where the op module learned as `v1`'s student and scored `0.906` held-out when evaluated alone), the learned arms ran at `J = 1.6` with `I_op ≈ 2.06` RMS dominating `v1` from early training, potentially trapping the module in local minima.
2. **`v1` cue-coverage & `S^1` basin hypotheses:** Unmodified `v1` failed to reliably learn 1–2 cues on dev seeds `101–105` (`0–15/96` wins on hardest cues), and `5/10` `learned_g2` runs that ended in the target cyclic order were still non-exact. However, `G2` and `G2_perm` exact solutions overlap on only `1/11` distinct fresh seeds (`225`, vs `1.75` expected by independence), so shared seed-level `v1` cue failures cannot be the sole driver; testing `v1` cue coverage in the fresh cohort or decoupling training-phase `J` remains future work.
3. **Mouth arbitration & router selectivity:** Uncapped random-cue load drives false triggers to `1.84%` with `~73.5%` mouth takeover. Raising `_match_half`'s minimum site overlap and adding principled mouth arbitration are open engineering requirements before any Foundation integration.
