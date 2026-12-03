# FORENSIC SENIOR REFEREE REPORT (`Neon xhigh`) — Stage S12 (`d448_world_agency_and_detachment_integration`)

- **VERDICT:** **`MAJOR_REVISIONS`**
- **Counts:** **`0 Blockers / 3 Majors / 5 Minors`**
- **Audit Scope:** Strictly read-only inspection + live counterfactual Python probes across all 20 fresh seeds (`44811..44830`) and 5 dev seeds (`44801..44805`) inside `experiments/lm_core/organism/studies/d448_world_agency_and_detachment_integration`.

---

## Executive Summary

**Custody, lock discipline, determinism, exact statistics, and pure-physics hygiene are spotless (`0 Blockers`).** However, live adversarial counterfactual probes uncovered **three substantive Major flaws** affecting baseline fairness, task non-degeneracy, and scoping honesty across `WAD-1`, `WAD-3`, and `WAD-4`:

1. **MAJOR 1 (`WAD-1` & `WAD-4` — Absorbing-Goal Exploit Makes Multi-Step Belief Memory Redundant):** Because `g_{t+1} = e` is an absorbing fixed point inside coset `c = 0 = {e, s_b}` and misses always land in the odd conjugacy class `{s_a, s_b, s_c}`, a **ZERO-MEMORY 18-entry reactive lookup table `(coset_hat, dist_hat) -> action`** (learned purely by coordinate ascent on dev `44801..44805` with **zero `S_3` code, zero `SO(12)`, zero multi-step state, zero language**) achieves **`0.8611`** on `WAD-1` (`LiveMind - Table = +0.0125`, `10W/1T/9L`, **`p = 0.1626` n.s.**) and **`0.8705`** on `WAD-4` (`LiveMind_Detached - Table = +0.0049`, `10W/1T/9L`, **`p = 0.5474` n.s.**). In the noiseless limit (`sigma = 0`), a memoryless static-prior `{e, s_a, s_c}` policy is **mathematically equivalent** to the exact optimal multi-step Bayes `S_3` filter (`1 - 0.5*(1/3)^t = 0.8752`).
2. **MAJOR 2 (`WAD-1` — Artificially Hobbled `AbelianNonId_Core` + Undisclosed Hand-Coded Ground-Truth `S_3` Operators):** Forcing `left_ops = right_ops = A_z6` (`d448_worlds.py:345-348`) breaks even the 1-step origin identity `a * e * d = e` for 4/5 non-identity disturbances (depressing viability to `0.3319`). A **still 100% commuting, non-identity `Z_6 subset SO(12)`** comparator with exact origin inverses (`A_L[a] = A_R[s3_inv(a)].T`) jumps from **`0.3319` -> `0.6976`** (though `LiveMind_S3Core = 0.8736` still beats it `+0.1760`, `20/0/0`, `p = 1.91e-6`), and a uniform-prior memoryless 1-step `S_3` baseline scores **`0.5090`**. Furthermore, `LiveMind_S3Core` receives **hand-coded analytical ground-truth `(L_s3, R_s3)`, `(coset_protos, dist_protos)`, and `_coset_lift`** (`d448_body.py:394-411, 474-488`; `d448_worlds.py:333-338`) with zero online learning, yet `REPORT.md` Section 6 completely omits this disclosure.
3. **MAJOR 3 (`WAD-3` — Asymmetric Local-Signal Privilege Denied to All Primary Comparators + Equal-Budget Periodic Heuristic Beats `LiveMind_OscAgency2`):** All 4 comparators inside `WAD-3`'s primary `comp_max` (`d448_worlds.py:812-817`) are denied access to the 2-sample burst coherence `<x1, x2>` (which separates signal `[0.89, 0.97]` from noise `[0.00, 0.60]`; ablating `coh = 1.0` crashes `LiveMind` from `0.9917` to `0.5747`!) and archive novelty `nov`. The sole comparator receiving `(coh, nov)` (`NoReplay_LearnOrSkip_Ablation = 0.7691`) is excluded from primary `comp_max` (inflating primary diff from `+0.2226` to `+0.4160`). Worse, giving `FixedPeriodicReplay` the **exact same equal-budget `(coh, nov)` learn-gating** (`if coh > 0.5 and nov > 0.5: learn; elif t % 4 == 0: replay; else: skip` — **zero `drift`, zero `threeOscAmpQuat`**) scores **`0.9972`**, **BEATING `LiveMind_OscAgency2` (`0.9917`)** (`Live - H4 = -0.0056`, `0W/18T/2L`, `p = 0.50`).

Conversely, **`WAD-2` (`AGENCY-1`) is clean, well-scoped, and earns full credit**, `WAD-3`'s **3-way vs 2-way (`NoReplay`) replay necessity** (`+0.2226` overall, `+0.6323` Dom 0, `20/0/0`) is real, `WAD-1`'s **non-Abelian order sensitivity** (`Live 0.8736` vs `OrderReversed 0.2618` and vs `Commuting Z6 Origin-Inverse 0.6976`, `20/0/0`) is real, and `WAD-4`'s **`LeakyCore_LangCoupled`** is verified as a genuinely working utterance-routed memory loop (NOT a fake `if lang is None` switch).

---

## Key Verified Custody, Parity, Stats & Probe Receipts

- `run_d448.py --verify-lock`: `12/12 ALL MATCH`, `lock_sha256 = e8ec347883dabdb015efe155447e7afa77bdd12ac5ccceed83e2af74b49d378d`.
- Independent fresh seed `44830`: `py3 == py3 -O == results_fresh.json[44830]` (`sha256 = 6ad2e3883c7c223d4fc25dea14d2447a066471b9e1ff32087ca3578553b7479a`).
- Exact `2^20` DP Wilcoxon + Holm + BH-FDR reproduced to `< 1e-15` on all 4 primaries and 4 secondaries.
- **`WAD-1` live probes (`n = 20`):** `Dev-Learned 18-Entry Memoryless Table = 0.8611` (`p = 0.1626` n.s.); `AbelianZ6_ExactOriginInverse = 0.6976` (`Live - AbZ6 = +0.1760`, `20/0/0`, `p = 1.91e-6`); `Memoryless_1Step_ExactS3 = 0.5090`.
- **`WAD-2` live probes (`n = 20`):** `LiveMind_RK4 = +0.7332` agrees `960/960` (`100%`) with `g_wait > g_speak`; `Dev-Tuned Single Threshold (s < 1.480) = +0.7342`; `Hindsight Oracle = +0.8533`.
- **`WAD-3` live probes (`n = 20`):** `H0 RK4 == H1 DirectArgmax = 0.9917`; `H6 AblateBurstCoh = 0.5747`; `H4 CohNovGated_PeriodicReplay = 0.9972` (beats LiveMind `0W/18T/2L`); `NoReplay_LearnOrSkip = 0.7691` (`Live - NoReplay = +0.2226`, `20/0/0`).
- **`WAD-4` live probes:** `LeakyCore` utterance-perturbation confirms genuine token parsing (`Attached 0.8639` -> `Corrupt State 0.7236` -> `Corrupt Action 0.2514` -> `Shuffled History 0.2542` -> `Detached 0.5208`), while zero-memory static prior ties `LiveMind_Detached` (`0.8712` vs `0.8753`, `p = 0.6017` n.s.).
- **Minors (`m1–m5`):** (m1) post-RK4 2-way/3-way comparison chains inside `d448_body.py:296, 328-333`; (m2) `FixedNorm_Gate` equals `AlwaysWait`; (m3) `81/256` dev configs saturate at `1.0000` in `WAD-3`; (m4) `ReadOnlyLangInterface` is deterministic finite-vocabulary template-slot synthesis; (m5) Gate #4 (`>= 16` distinct utterances) is passed (`22 >= 16`) by a dead `Always-Hold` core echoing exogenous `dist_probs`.
