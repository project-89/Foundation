# Audit-Ready Package (Post-Opus-5.5 Round-2 Sign-Off Cleanups): Mute-Home Bell Readout Fix — Part A Dev Archive & Pre-Lock Engineering Spec

> [!CAUTION]
> **PROMOTION BLOCKER — PART B FRESH SEEDS, `PREREG_LOCK.json`, AND EMPIRICAL `Pacemaker` JOIN ARE NOT YET RUN.**
>
> - **What IS on disk and verified here (Part A Repairs 1–6 + Round-2 Cleanups 1–8 + C1–C6 + Dev Pre-Lock Diagnostics):**
>   1. Passive post-hoc census across `134` stored lives (`15` distinct seeds, `5405` homes, `1072` context homes) + offline 2-unit ODE evaluation (`855` homes) in `../mute_home_census/` + offline 2-unit Stuart–Landau proxy & `key_weight` balance across all `5405` stored homes plus live `KG16_106_t0` `r0` (`A.7`).
>   2. **Part A development-only archive** (`mute_home_test/`): bit-identity & byte-identical pickle-SHA parity (`seed=105`), real `72`-cycle Pacemaker code-path parity smoke (`A2`), full code-safety, direct phase-tracking, and hand-verified `75/75` core + `studies/` consumer audit (`C1–C6`, `A.6`), all 4 live dev Gate seeds `101–104` across all 3 arms (`monopole`, `power_ceiling`, `unit0_phasor`, `FCXP0KSL`, `write_keys="none"`, no pacemaker) + own-control Gate bell-sensitivity positive controls (`A.12`), live same-harness `KG16_106_t0` 3-arm comparison (`seed=106, depth=16, P=48`, with full recursive `__dict__` explanation of the `+192 B` pickle delta vs `d1233`, `A3`), `read_cert.py` dev dry-run (`A.8`), `SD_Delta` & null-window calibration (`A.10`/`A.11`), `S4`/`S7`/`S10` quantitative pre-lock calculations, and archived standalone 4-root freshness audit (`freshness_audit.py`) across `2501–2516`, `2601–2616`, `2701–2708`, and `2801–2824`.
> - **What is NOT on disk (blocking Part B promotion into `project-89/Foundation`):** **Zero Part B fresh-seed runs**, **no `PREREG_LOCK.json`**, **zero empirical `Pacemaker` join runs** (Pacemaker has only a `72`-trial default-OFF code-path parity smoke, NOT Gate or sequence evaluations), **zero converged (`P=256`) mute-home replays**, and **zero confirmatory `read_cert.py` runs**.
> - **Epistemic classification:** **Strictly Part A development-only mechanism & readiness archive + pre-lock Part B engineering specification (`E1–E11`, `S1–S10`, `A.9`). Do NOT promote as a Part B fresh-seed or Pacemaker-join claim.**

---

## 0. Executive Summary (Dynamically Recomputed from Raw Artifacts)

1. **Exact patch scope (`dynamics.py:425`, `C2`/`C3`):** The lit-gated bell channel runs solely in Numba `@njit` `dynamics._steps` (`STEP_LOOPS["exact"]` / `STEP_LOOPS["fast"]`; `fast_lattice` has `0` references in core `lm_core/organism/*.py`). Leaving `power = |w0|^2 + |w1|^2`, channel conductance `g = bank_channel * max(power - lit_threshold, 0)`, and `bank_resource` untouched:
   - `"monopole"` (unmodified `v1` baseline, `0` body lines changed): `slot_target[m] = bank_scale * target / max(abs(target), 1e-300)`
   - `"power_ceiling"` (`(b1)`, `1` body line changed): `slot_target[m] = complex(bank_scale, 0.0)`
   - `"unit0_phasor"` (`(c3)`, `2` body lines changed): `w0_bell = state[b, first_hidden + m * per_register]` then `slot_target[m] = bank_scale * w0_bell / max(abs(w0_bell), 1e-300)`
2. **Default-OFF bit-identity & real `72`-cycle Pacemaker code-path parity (`A1`/`A2`):**
   - Archived smoke (`seed=105, K=8, d=4, P=6`): `smoke_unmodified.final.pkl` and `smoke_monopole.final.pkl` are **byte-identical** (`pkl_sha_equal = True`, `trace_sha_equal = True`).
   - Live `v1` HEAD (`bf889d76d`) `FCXP0KSL` (`6` trials): `unmodified == monopole` (`pickle_sha_equal = True`).
   - Real Pacemaker code-path smoke (`72` trials, `pacemaker=64`, `cycle="exact"`, `one_turn=True`, `write_keys="none"`): **`cycles_completed = 72`**, `cut = 0`, `floored = 0`, `unmodified == monopole` across all fields including `_pacemaker.zr`, `_pacemaker.zi`, `_pacemaker.phase`, `_pacemaker.cycles`, `_pacemaker._lengths`, and **byte-identical pickle SHA (`pickle_sha_equal = True`)** (`32.95s`); `unit0_phasor` live `max abs(Δbank) = 11.7498`. *(Code-path parity smoke ONLY — NOT an empirical Pacemaker join test.)*
3. **Code safety, direct phase tracking & hand-verified consumer audit (`C1–C6`, `A.6`):**
   - `C1`: `first_hidden + m * per_register == body.register_units(m)[0]` verified `True` for all `m` on 64-reg and 128-reg bodies. Direct phase tracking on live lit slots of trained `KG16_106_t0` proves **`unit0_phasor` tracks `arg(w0)` to `cos = 0.99812` across all 8 contexts (`0.99966` on mute home 19)**, whereas `power_ceiling` locks to constant phase `0 rad` (`cos(arg z) = 0.99864`, `cos(z, w0) = -0.04420`) and `monopole` tracks `arg(w0+w1)` on non-mute homes (`0.99773`) and collapses on mute home 19 (`-0.03856`).
   - `C5` poison-pill (`slot_target = NaN`, tested on `STEP_LOOPS["exact"]`, which Part B locks via `E7`; `_steps_fast` not separately poison-pilled): bank becomes non-finite on all 4 execution paths (sequence training, `respond(learn=False)`, Gate controls, Pacemaker `one_turn`).
   - `C6` first-divergence map: **within one `substrate.run` call (`use_context=False`), `bank_state` diverges at step `1` while `substrate.state`/`body.C`/`bank_resource` remain strictly identical through 20 steps (readout-only inside `_steps`)**; across closed-loop trials, between-presentation `|bank_state|` reads (`_gain_onset`, `write_gate="bells"`) cause `amp_mean`, `bank_resource`, `substrate.state`, `body.C`, `body.ctx_w`, and `body.key_weight` to diverge by sequence `1`.
   - `A.6` hand-verified audit (`a6_hand_audit.json`, `75/75` core lines + `run_probe.py` + `read_cert.py` + `studies/`): In standing Part B config, all active downstream organism reads (`organism.py:2231`, `3368`) take `np.abs(sub.bank_state[0])`; all core phase-reading consumers (`gate_phase`, `read_phase`, `phase_bells`, Stage-2 linear `context_in`) are OFF; `studies/d1213_law/run_probe.py:182` (`frozen` null) takes the **complex mean** `np.mean(before, axis=0)`.
4. **Live Dev Gate Non-Regression (`FCXP0KSL`, seeds `101–104`, ALL 3 arms live) & Own-Control Bell-Sensitivity (`A.12`):**
   - All 4 live `monopole` Gate seeds (`8/8` files) reproduce stored `d1244/gate_l` field-for-field (`diffs = []`, `config_equal = True`, and `cues`/`per_cue`/`eval_reps` asserted identical: `0 / 96 / 24`).
   - `monopole` (`20/20`), `power_ceiling` (`20/20`), and `unit0_phasor` (`20/20`) all pass `R1–R5` (`score_r15_from_raw == gate.seed_rungs` asserted `True`).
   - **Critical `A.12` honesty finding (with own-control scoring & `|bank|` manipulation check):** Killing the bell (`slot_g = 0`, collapsing `max |bank|` from `8.686` to `0.728`) or scrambling target phase every step (`max |bank| = 2.097`) on dev seed `101` STILL passes **`5/5`** and **`5/5`** on `R1–R5` when scored against their **own** perturbed `controls_101` (`dead_bell_g0` shifts `B_after_B` `1.000 -> 0.986` and `leak_eval` `+0.0335`). Thus **Gate `R1–R5` is empirically bell-insensitive** — a non-collapse / side-effect guard only, with 0/4 failures bounding per-seed failure rate only below `52.7%`.
5. **Same-Harness Live Closed-Loop `KG16_106_t0` Physical Readout Rescue (`A3`/`A4`/`A5`/`S10`):**
   - Full live `KG16_106_t0_monopole` twin (`2166.2s`) is **field-identical to stored `d1233/runs/KG16_106_t0` on the 11 compared fields (9 arrays plus `stats` and `elapsed`, including `amp_mean`) and on all trace and eval rows** (`eval_target = 0.6640625`, `by_combo_equal = True`, `ck48_rows_eq_eval_rows = True`); pickle bytes differ by `+192 B` (`18,029,573 B` vs `18,029,381 B`), caused exclusively by `13` new default-OFF `Organism.__init__` attributes added between `d1233` and HEAD (`_kept`, `_pacemaker`, `_turn_seen`, `_turn_steps`, `_turn_used`, `_window_clock`, `clear_form`, `failure_cut`, `keep_recall`, `measure_first`, `one_turn`, `pacemaker`, `pacemaker_noise`) with zero array or value differences across the entire recursive `__dict__` tree.
   - **Physical bell rescue (dominant source of mute-home collapse):** On mute ctx 3 (home 19, still carved inside `|δ−π| <= 0.0316 rad`: `0.0214` / `0.0158` / `0.0267 rad`), `slow_rel` rises from `0.401` to **`0.882`** (`power_ceiling`, `+0.480`) and **`0.908`** (`unit0_phasor`, `+0.507`), and `read_rel` rises from `0.1891` to **`0.9146`** and **`0.9505`** (while non-mute homes move at most `0.046` on `slow_rel`). Residual deficit on `eval_rd_rel` (`0.7985` / `0.8432` vs non-mute `0.931–1.113`) is explained cleanly by **`S10` squared-amplitude energy scaling**: `read_share` sums `rd[:, h]^2`, so `slow_rel^2 = 0.7772` / `0.8246` matches actual `eval_rd_rel = 0.7985` / `0.8432`, and a full coherent-sum grep confirms `dynamics.py:414` (`target += w`) is the **only** coherent `w0 + w1` register sum in the codebase. Line `425` is therefore the **dominant** source of mute-home attenuation (with residual `eval_rd_rel` reflecting normal per-home variance squared plus `amp_mean` adaptation, not a second coherent sum).
   - **Honest behavioural framing (`A5`):** Whole-life `eval_target` is `0.6641` (`monopole`), `0.6667` (`power_ceiling`, `+0.0026`), `0.7031` (`unit0_phasor`, `+0.0391`). Under `unit0_phasor`, ctx 3 swaps targets (`3_8: 0.792 -> 0.375`, `3_9: 0.250 -> 1.000`), and its `+0.1667` delta sits inside non-mute closed-loop divergence (`mean abs(Δ) = 0.1577`, worst `-0.4375`). **Behavioural rescue is NOT shown in `KG16_106_t0`; only physical readout rescue in 1 life is shown.**
6. **Key Pre-Lock Diagnostics (`A.7`, `A.8`, `A.10`, `A.11`, `S4`, `S7`, Freshness v2):**
   - **`A.7` Offline proxy + `key_weight` + live `KG16` `r0`:** Across all `5405` stored homes, `r0_key` lies in `[0.49916, 0.50083]`, `body.key_weight` balance `r0_kw` lies in `[0.498987, 0.501034]`, the **offline 2-unit Stuart–Landau proxy** (with `k0`-matched cue bias disclosed) gives `r0` in `[0.4775, 0.5274]`, and **live `KG16_106_t0` 8-context `r0`** lies in `[0.48117, 0.51155]` (`monopole`, home 19 = `0.49018`) and `[0.48245, 0.51028]` (`unit0_phasor`, home 19 = `0.48848`).
   - **`S7` & `S4` Pre-Lock Discovery:** On ALL depth-32 non-band homes (`n = 2853`), `36.6%` have `slow_rel < 0.65` because `write_gate="bells"` intentionally suppresses predictable **filler homes** (`P(false FAIL | perfect fix) = 93.5%` on 6 homes!). On depth-32 non-band **context homes** (`n = 505`), only **`10/505 = 1.98%`** have `slow_rel < 0.65` (`P(false FAIL)` = `11.3%` in 6 / `14.8%` in 8 — both `< 20%`). Meanwhile, `S4` shows `N = 8` lives have only `E = 1.29–1.85` band **context** homes (`P(< 4) = 88.7–96.0%`), whereas across **all carved band homes** (`~357` homes in 8 lives), `E = 5.78` (`P(< 4) = 16.9%`, and `0.3%` at `N = 16`). Part B (§7) therefore pairs **context-only closed-loop `B1(i)`** with the **all-carved-band open-loop swap `S6`** (zeroed bank, `bank_resource=None`, removing `write_gate` suppression)!
   - **Archived Freshness Audit v2 (`freshness_audit.py`):** Across `791,472` text files in all 4 roots covering **`2501–2516`, `2601–2616`, `2701–2708`, AND `2801–2824`**, `0` non-hex external filename hits, `0` actual JSON seed collisions across `13,902` parsed candidate JSONs (`0` parse errors; all `16` recursive hits are `ep_vehicle` `per_seed.42` step/depth counts `2608`/`2609`), and `0` seed-range sweeps (`71` hits are non-seed index/dimension/bin loops). `DESIGN.md` L36963 & `review.md` L50/L279 mention `2501–2508` only; **`2801–2824`, `2601–2616`, and `2701–2708` are verified collision-free and hashed.**

---

## 1. Repository State, Default-OFF Parity & Real Pacemaker Code-Path Smoke (`A1`/`A2`)

- **`foundation-lean-integrate2` HEAD:** `bf889d76d5149e9a8af50721e881bdcf5df4b41f` (`bf889d76d` — `organism: promote d396 SU(2) shared-twin v2.4-sym & Option 4(b) (DESIGN 11.366, Opus 5.5 PASS)`), `tracked_clean = True` (`status_short = []`).
- **`foundation-organism` HEAD:** `bf889d76d5149e9a8af50721e881bdcf5df4b41f` (`bf889d76d` — `organism: promote d396 SU(2) shared-twin v2.4-sym & Option 4(b) (DESIGN 11.366, Opus 5.5 PASS)`), `tracked_clean = True` (`status_short = ['?? experiments/lm_core/organism/studies/d334_k16/probe/inuse.pid']`).

| Check | Config / Target | `unmodified == monopole` | `power_ceiling` `max abs(Δbank)` | `unit0_phasor` `max abs(Δbank)` | Scope Label |
|---|---|---|---:|---:|---|
| Archived smoke `.final.pkl` + `.trace.npz` | `seed=105, K=8, d=4, P=6`, `wk="none"` | **`True`** (byte-identical `.pkl` & `.npz` SHAs; `np.array_equal` 100%) | `21.9816` | `18.0161` | Dev bit-identity |
| Live `v1` HEAD (`bf889d76d`) `FCXP0KSL` | `seed=105`, `6` trials, `wk="none"` | **`True`** (`pickle_sha_equal = True`, `12.98s`) | `6.8679` | `4.9797` | Live default-OFF parity |
| Live `v1` HEAD (`bf889d76d`) Real Pacemaker (`A2`) | `seed=105`, `72` trials, `pm=64, ot=True, wk="none"` | **`True`** (`cycles=72`, `_pacemaker.zr/zi/phase/cycles/_lengths` equal, `pickle_sha_equal = True`, `32.95s`) | `22.8925` | `11.7498` | **Code-path parity smoke ONLY** (NOT empirical Pacemaker join!) |
| Live Gate `monopole` vs stored `d1244/gate_l` | `FCXP0KSL`, seeds `101–104` (`8/8` files) | **`True`** (exact field, config & `cues/per_cue/eval_reps` match on all 4 seeds) | — | — | Cross-snapshot verification |
| Full live `KG16_106_t0_monopole` vs `d1233` (`A3`) | `seed=106, d=16, P=48` (`768` train + `384` eval seq) | **`True` (field-identical)** (11 compared fields incl. `amp_mean`, all trace & eval rows; `+192 B` pickle diff = 13 new default-OFF attrs) | — | — | Full-run harness identity |

---

## 2. Code Safety, Phase-Tracking & Hand-Verified Consumer Audit (`C1–C6`, `A.6`)

- **`C2` (Archived patched sources, diffs & AST guard):** Full patched `_steps` sources and unified diffs vs `dynamics.py` are archived in `patched_sources/_steps_{monopole,power_ceiling,unit0_phasor}.{py,diff}` (hashed in §8; verified equivalent to `run_rescue._build_steps_for_mode`). Python `ast` verification confirms the `slot_target[m]` assignment in every mode sits inside the exact same `for m in range(n_registers):` loop at `col_offset = 20` (`ast_parent_chain_identical = True` for all 3 modes; body lines changed: `monopole = 0`, `power_ceiling = 1`, `unit0_phasor = 2`). `fast_lattice` has `0` references in core `lm_core/organism/*.py`.
- **`C3` (Stage-mismatch AST check):** Inside `dynamics._steps`, `slot_target[m]` sits at file line `425` (function-relative line `156`) inside Section 0 (bank update), with `0` writes to `state[...]` preceding it (`stage_mismatch_possible = False`). For the in-repo Part B implementation, `w0` will still be cached inside the `u`-loop.
- **`C1` (Unit-index layout & direct phase-tracking test):** `first_hidden + m * per_register == body.register_units(m)[0]` verified `True` for all `m` on both `64`-register (`FCXP0KSL`) and `128`-register (`KG16`) bodies. Direct phase tracking on live lit slots of trained `KG16_106_t0` (zeroed bank prior to each cue presentation, measuring slow-band `z_slow` phase vs `arg(w0_m)`, `arg(w0_m + w1_m)`, and `0 rad`):

| Mode | All-8 `mean cos(arg z − arg w0)` | All-8 Resultant `R(z, w0)` | Non-mute 7 `mean cos(arg z − arg(w0+w1))` | All-8 `mean cos(arg z)` | Mute Home 19 `cos(arg z − arg w0)` | Mute Home 19 `abs(z_slow)` |
|---|---:|---:|---:|---:|---:|---:|
| `monopole` | 0.45300 | 0.47620 | 0.99773 | -0.04729 | -0.03856 | 1.7696 |
| `unit0_phasor` | 0.99812 | 0.99837 | 0.51817 | -0.04986 | 0.99966 | 4.2735 |
| `power_ceiling` | -0.04420 | 0.11942 | 0.07282 | 0.99864 | -0.47884 | 4.1522 |

- **`C5` (Poison-pill `slot_target = NaN` coverage on `STEP_LOOPS["exact"]`):** Verified `bank_state` becomes non-finite (`True`) on all 4 execution paths under the `exact` kernel (Part B locks `KERNEL="exact"` and aborts `"fast"` via `E7`; `_steps_fast` was not separately poison-pilled):
  - Sequence training (`learn_from_reward`): `bank_nonfinite = True` (`768` NaN bells)
  - Label-free inference (`respond(learn=False)`): `bank_nonfinite = True` (`768` NaN bells)
  - Gate controls (`frozen` / `shuffled`): `frozen_nonfinite = True` (`384` NaNs), `shuffled_nonfinite = True` (`384` NaNs)
  - Pacemaker (`pacemaker=64, one_turn=True`): `bank_nonfinite = True` (`384` NaNs, `cycles = 1`)
- **`C6` (First-divergence map: `monopole` vs `unit0_phasor`):**
  - *Within a single `substrate.run` (`20` steps on a lit slot, `context_mode="gain"` so `use_context=False`):* `bank_state` diverges at **step `1`** (`max_diff = 0.005143`), while `bank_resource`, `substrate.state`, `body.C`, `body.ctx_w`, and `body.key_weight` remain **strictly equal (`None`) across all 20 steps**. Thus inside `_steps`, the bell bank is strictly readout-only under `context_mode="gain"`.
  - *Closed-loop trial-by-trial (`KG16_106_t0` sequence training):* Between presentations, `organism.py` reads `|bank_state|` via `_gain_onset`, `_read_bells`, and `write_gate="bells"`, feeding back into excitability gains and learning gates. Consequently, by **sequence `1`** (`17` presentations), `bank_state` (`4.4412`), `amp_mean` (`2.1325`), `bank_resource` (`0.00258`), `substrate.state` (`0.00189`), `body.C` (`0.000188`), `body.ctx_w` (`0.04627`), and `body.key_weight` (`8.61e-07`) all diverge (`filing.stats` by sequence `2`).

### 2.1 Hand-Verified `A.6` Consumer Audit (Core `75/75` Lines + Out-of-Core `studies/`)

> **Heuristic vs. hand-verified reconciliation:** Our Round-1 automated regex pass was a **heuristic** that misclassified `dynamics.py:425` (`slot_target[m] = bank_scale * target / max(abs(target), 1e-300)`) as `"amplitude-only"` due to its `abs(` substring and left 4 alias lines (`organism.py:2206, 3300, 3319, 3534`) under `"inspect/other"`. The hand-verified audit below (`a6_hand_audit.json`, exact `75/75` bijection with the regex hit set) follows every alias (`z = sub.bank_state[0]`, `all_bells = bank_state`) and inspects out-of-core harnesses in `studies/`:

| Consumer Group (Core `lm_core/organism/*.py` — 75/75 lines accounted) | Lines | Classification | Gating Flag | Active in Part B? |
|---|---:|---|---|---|
| Active downstream onset read (_gain_onset -> _read_bells) | 1 | AMPLITUDE-ONLY (abszabs) | `context_mode='gain'` | **YES** |
| Active write-gate fast-bell read (_fast_strikes) | 1 | AMPLITUDE-ONLY (abszabs) | `write_gate='bells'` | **YES** |
| Active lit-gated channel target & complex bank update (_steps) | 5 | COMPLEX BELL-TARGET / STATE UPDATE | `bank_channel > 0.0 (bank_source='slots')` | **YES** |
| Active plumbing, signatures, shape checks, initialization & storage | 14 | PLUMBING / STATE-STORAGE (NO PHASE READ) | `bank > 0` | **YES** |
| Inactive linear-drive bank_in path (_steps elif) | 2 | COMPLEX BANK UPDATE (INACTIVE) | `bank_channel == 0.0 (bank_source != 'slots')` | NO (OFF) |
| Inactive Stage-2 linear drive context_in & bank_mean adaptation | 10 | PHASE-SENSITIVE (STAGE-2 LINEAR DRIVE; OFF) | `context_mode='drive' (context_length > 0)` | NO (OFF) |
| Inactive reduced-sparse closed-form quiet bells | 4 | CLOSED-FORM BANK DECAY / STORAGE (OFF) | `sparse=True and sparse_noise='reduced'` | NO (OFF) |
| Inactive phase-reading consumers (read_phase, phase_bells, gate_phase) — alias-followed | 3 | PHASE-SENSITIVE (OPT-IN PHASE FEATURE; OFF) | `gate_phase=True / read_phase=True / phase_bells is not None` | NO (OFF) |
| Inactive onset phase rotations (phase_tick, phase_bells) | 2 | COMPLEX PHASE ROTATION (OPT-IN; OFF) | `phase_tick is not None / phase_bells is not None` | NO (OFF) |
| Inactive phase-bell & additive-strike config/validation/flag lines | 29 | OPT-IN FLAG / GUARD / DOC (OFF) | `bank_strike='add' / read_phase / phase_bells` | NO (OFF) |
| Inactive optional scaffolds (claim_bells, awaken) | 4 | AMPLITUDE-ONLY / PHASE-PRESERVING SCAFFOLD (OFF) | `claim_bells > 0.0 / awaken > 0.0` | NO (OFF) |

| Out-of-Core Consumer (`studies/`) | Function & Lines | Classification | Notes |
|---|---|---|---|
| `studies/d1213_law/run_probe.py` | `onset_reading(org)` (L50,52) | AMPLITUDE-ONLY (abszabs) | Calls org._read_bells(np.abs(sub.bank_state[0])) and casts to float32 for trace logging (read-only). |
| `studies/d1213_law/run_probe.py` | `evaluate_copy (normal & shuffled)` (L151,156,180) | PHASE-PRESERVING COPY / SWAP | Saves full complex ev.substrate.bank_state.copy() before each target onset and swaps it verbatim in the shuffled null. |
| `studies/d1213_law/run_probe.py` | `evaluate_copy (frozen null)` (L182,184) | PHASE-SENSITIVE COMPLEX MEAN (NULL HARNESS) | mean_state = np.mean(np.array(before), axis=0) computes the COMPLEX mean across eval trials before _gain_onset takes np.abs(mean_state). Phase-constant arms (power_ceiling, arg=0) retain larger absmean_stateabs than phase-varying arms (monopole, unit0_phasor), though frozen injects the same constant state on every trial (chance accuracy). |
| `studies/d1215_k32/run_probe.py` | `main -> evaluate (K=32 guard harness)` (L115,120,142,144) | PHASE-PRESERVING COPY/SWAP + COMPLEX-MEAN FROZEN NULL | Identical save/shuffle/complex-mean frozen pattern to d1213_law/run_probe.py. |
| `studies/d1215_homeostasis/read_cert.py` | `certify` (L135,137,141,143) | NO DIRECT bank_state READ (INDIRECT AMPLITUDE-ONLY) | Never touches bank_state directly; invokes rp.onset_reading(ev) (L141) and ev.respond(...) (L135, 137, 143). |
| `studies/ (other historical study scripts)` | `d315/d317/d318/d337/d348/d378/d1225 scripts` (Lmultiple) | HISTORICAL DIAGNOSTIC / ABLATION HARNESSES (NOT IN PART B) | Diagnostic scripts saving bank_state snapshots, testing d348_transfer amplitude-reset preserving z/abszabs (trace_ablate.py:64-65), hashing bank_state (d1225_replay/replay.py:54), and d378_long phase-bank prototypes. None are invoked by the Part B runner. |

**Takeaway from `A.6`:** Under the standing Part B config (`context_mode="gain"`, `write_gate="bells"`, `read_phase=False`, `phase_bells=None`, `phase_tick=None`, `gate_phase=False`, `bell_omega=None`, `awaken=0.0`, `claim_bells=0.0`, `bank_strike="relax"`), the ONLY active downstream organism reads (`organism.py:2231, 3368`) are strictly amplitude-only (`|z|`), while `dynamics.py:425, 435–453` updates complex `bank_state` (where intra-strike phase alignment affects `|z|` growth). Out-of-core, `run_probe.py:182` (`frozen` null) takes the **complex mean** `np.mean(before, axis=0)`, making `|mean_state|` larger for phase-constant arms (`power_ceiling`) than phase-varying arms (`monopole`, `unit0_phasor`), though every trial still sees the identical constant bank vector.

---

## 3. Dev Gate Non-Regression (`FCXP0KSL`, Seeds `101–104`) & Own-Control Bell-Sensitivity (`A.12`)

**Arm-identity & completeness note:** All 24 Gate JSON files (`3` modes × `4` seeds × `2` parts) were executed live in `mute_home_test/gate/`. All 8 live `monopole` files match stored `d1244/gate_l` field-for-field (`diffs = []`, `config_equal = True`, and `cues = 0`, `per_cue = 96`, `eval_reps = 24` asserted identical on `8/8` files). Arm identity in Part A JSONs lives in the top-level `"mode"` key and filename/directory path (`"config"` holds the shared `FCXP0KSL` base dict; no pacemaker, `write_keys = "none"`). `score_r15_from_raw == gate.seed_rungs` is asserted `True` for all 12 `(mode, seed)` pairs.

### 3.1 Complete Per-Seed Gate Table (`N = 4` Live Dev Seeds `101–104`)

| Mode | Seed | Source | `R1–R5` | `A_after_A` | `A_restart` | `B_after_B` | `A_after_B` | `rev_new` | `rev_others` | `train_A` | `train_B` | `leak_eval` | `frozen_A` | `shuf_A` | `shuf_B` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `monopole` | 101 | live (=d1244) | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9809 | 0.9740 | 0.1144 | 0.229 | 0.375 | 0.285 |
| `monopole` | 102 | live (=d1244) | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9878 | 0.9774 | 0.1026 | 0.243 | 0.278 | 0.306 |
| `monopole` | 103 | live (=d1244) | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9861 | 0.9792 | 0.0987 | 0.215 | 0.250 | 0.104 |
| `monopole` | 104 | live (=d1244) | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9757 | 0.9861 | 0.1043 | 0.194 | 0.292 | 0.382 |
| `power_ceiling` | 101 | live | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9809 | 0.9705 | 0.1058 | 0.229 | 0.090 | 0.222 |
| `power_ceiling` | 102 | live | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9878 | 0.9653 | 0.1010 | 0.243 | 0.396 | 0.243 |
| `power_ceiling` | 103 | live | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9861 | 0.9792 | 0.0958 | 0.215 | 0.347 | 0.167 |
| `power_ceiling` | 104 | live | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9757 | 0.9844 | 0.1013 | 0.194 | 0.264 | 0.188 |
| `unit0_phasor` | 101 | live | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9809 | 0.9740 | 0.1089 | 0.229 | 0.465 | 0.021 |
| `unit0_phasor` | 102 | live | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9878 | 0.9653 | 0.1013 | 0.243 | 0.097 | 0.222 |
| `unit0_phasor` | 103 | live | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9861 | 0.9792 | 0.0985 | 0.215 | 0.306 | 0.438 |
| `unit0_phasor` | 104 | live | 5/5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 | 0.9757 | 0.9861 | 0.1043 | 0.194 | 0.278 | 0.292 |

### 3.2 Exact Paired Statistics on Dev Gate (`N = 4` Live Seeds, Candidate minus `monopole`)

> **Power & bell-sensitivity disclosure (`A7`/`A.12`):** At $N = 4$, the minimum achievable 2-sided exact sign-flip permutation p-value is $2/2^{4} = 0.1250$ (Holm floor across `8` metrics = `1.0000`), and 0 failures in 4 seeds bounds the per-seed failure rate only below `1 - 0.05^(1/4) = 52.7%`. Moreover, our live own-control positive test (`A.12`, Section 3.3) proves Gate `R1–R5` is **bell-insensitive**.

| Comparison (`cand - monopole`, $N=4$ live dev seeds) | Metric | Cand Mean ± SD | Base Mean ± SD | Δ Mean [95% $t$-CI] | Exact $p_{\text{perm}}$ (2s) | Exact $p_{\text{Wilcox}}$ (2s) | Holm $p_{\text{adj}}$ (8 tests) |
|---|---|---:|---:|---|---:|---:|---:|
| `power_ceiling` vs `monopole` | `A_after_A` | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `power_ceiling` vs `monopole` | `B_after_B` | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `power_ceiling` vs `monopole` | `A_after_B` | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `power_ceiling` vs `monopole` | `rev_new` | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `power_ceiling` vs `monopole` | `rev_others_abs` | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `power_ceiling` vs `monopole` | `train_success_A` | 0.9826 ± 0.0055 | 0.9826 ± 0.0055 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `power_ceiling` vs `monopole` | `train_success_B` | 0.9748 ± 0.0086 | 0.9792 ± 0.0051 | -0.0043 [-0.0129, +0.0042] | 0.2500 | 0.2500 | 1.0000 |
| `power_ceiling` vs `monopole` | `leak_eval` | 0.1010 ± 0.0041 | 0.1050 ± 0.0067 | -0.0041 [-0.0090, +0.0009] | 0.1250 | 0.1250 | 1.0000 |
| `unit0_phasor` vs `monopole` | `A_after_A` | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `unit0_phasor` vs `monopole` | `B_after_B` | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `unit0_phasor` vs `monopole` | `A_after_B` | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `unit0_phasor` vs `monopole` | `rev_new` | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `unit0_phasor` vs `monopole` | `rev_others_abs` | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `unit0_phasor` vs `monopole` | `train_success_A` | 0.9826 ± 0.0055 | 0.9826 ± 0.0055 | +0.0000 [+0.0000, +0.0000] | 1.0000 | 1.0000 | 1.0000 |
| `unit0_phasor` vs `monopole` | `train_success_B` | 0.9761 ± 0.0088 | 0.9792 ± 0.0051 | -0.0030 [-0.0127, +0.0066] | 1.0000 | 1.0000 | 1.0000 |
| `unit0_phasor` vs `monopole` | `leak_eval` | 0.1033 ± 0.0044 | 0.1050 ± 0.0067 | -0.0018 [-0.0059, +0.0024] | 0.1250 | 0.1250 | 1.0000 |

### 3.3 Gate Bell-Sensitivity Positive Control (`A.12`, Dev Seed `101`, Own-Control Scoring + `|bank|` Manipulation Check)

- **18-trial `|bank|` manipulation check (`FCXP0KSL`, seed 101):**
  - `monopole` baseline: `max |bank| = 8.6864`, `mean |bank| = 0.6527`, `max amp_mean = 5.1795`
  - `dead_bell_g0` (`slot_g = 0`): `max |bank| = 0.7276` (thermal noise floor), `mean |bank| = 0.2067`, `max amp_mean = 0.4215`
  - `scrambled_phase_target` (random target phase each step): `max |bank| = 2.0967`, `mean |bank| = 0.3143`, `max amp_mean = 1.3261`

| Positive Control (`life_101` + own `controls_101`, `FCXP0KSL`) | `R1–R5` (Own Ctrl) | `A_after_A` | `B_after_B` (`Δ`) | `rev_new` | `train_B` (`Δ`) | `leak_eval` (`Δ`) | Own `frozen_A` / `shuf_A` / `shuf_B` |
|---|---:|---:|---|---:|---|---|---|
| `dead_bell_g0` (`slot_g = 0`, zero bell drive) | **5/5** | 1.000 | 0.986 (`-0.014`) | 1.000 | 0.9757 (`+0.0017`) | 0.1479 (`+0.0335`) | 0.229 / 0.194 / 0.417 |
| `scrambled_phase_target` (random phase every step) | **5/5** | 1.000 | 1.000 (`+0.000`) | 1.000 | 0.9740 (`+0.0000`) | 0.1077 (`-0.0068`) | 0.229 / 0.257 / 0.438 |

**Verdict on Gate:** Even a completely dead bell (whose `max |bank|` collapses `8.69 -> 0.73`) passes `5/5` on `R1–R5` when scored against its own perturbed `controls_101` (`B_after_B` dips `1.000 -> 0.986` and `leak_eval` rises `+0.0335`, while `train_success_B` shifts `+0.0017`). Accordingly, Gate `R1–R5` is strictly a **non-collapse / side-effect guard**, NOT a bell-function assay.

---

## 4. Same-Harness Live Closed-Loop `KG16_106_t0` Rescue (`A3`/`A4`/`A5`/`S10`, Dev Seed `106`)

**Harness identity & `+192 B` pickle reconciliation (`A3`, Item 1):** All 3 arms (`monopole`, `power_ceiling`, `unit0_phasor`) ran through the exact same `run_rescue.py replay_kg16` harness (`seed=106, K=8, T=2, depth=16, P=48, write_keys="none"`, no pacemaker). The live `monopole` twin (`2166.2s`) is **field-identical to stored `d1233/runs/KG16_106_t0` on the 11 compared fields (9 arrays plus `stats` and `elapsed`, including `amp_mean`) and on all trace and eval rows** (`eval_target = 0.6640625`, `by_combo_equal = True`, `pres_array_equal = True`, `ck48_rows_eq_eval_rows = True`). Pickle bytes differ by `+192 B` (`18,029,573 B` vs `18,029,381 B`), explained 100% by a recursive full-`__dict__` diff (`r2_cleanups.json`): exactly `13` new default-OFF `Organism.__init__` attributes added between `d1233` and HEAD (`_kept`, `_pacemaker`, `_turn_seen`, `_turn_steps`, `_turn_used`, `_window_clock`, `clear_form`, `failure_cut`, `keep_recall`, `measure_first`, `one_turn`, `pacemaker`, `pacemaker_noise`), with zero value or array differences anywhere in the object graph.

### 4.1 Full 8-Context Same-Harness Breakdown (`KG16_106_t0`)

| Ctx | `monopole` `home` / `abs(δ−π)` | `monopole` `slow_rel` / `read_rel` / `eval_rd_rel` / `eval` | `power_ceiling` `home` / `abs(δ−π)` | `power_ceiling` `slow_rel` / `read_rel` / `eval_rd_rel` / `eval` (`Δ`) | `unit0_phasor` `home` / `abs(δ−π)` | `unit0_phasor` `slow_rel` / `read_rel` / `eval_rd_rel` / `eval` (`Δ`) |
|---:|---|---|---|---|---|---|
| 0 | h49 / 0.3248 | 1.047 / 0.8610 / 1.0451 / 0.3750 | h49 / 0.3195 | 1.078 / 0.8710 / 1.0218 / 0.6875 (+0.3125) | h49 / 0.3315 | 1.056 / 0.8341 / 1.0191 / 0.4583 (+0.0833) |
| 1 | h42 / 2.9752 | 1.112 / 0.8901 / 0.9400 / 0.5625 | h42 / 2.9749 | 1.151 / 0.8846 / 0.9768 / 0.4792 (-0.0833) | h42 / 2.9737 | 1.141 / 1.0359 / 1.0064 / 0.9167 (+0.3542) |
| 2 | h87 / 1.3488 | 1.071 / 0.9294 / 1.0615 / 0.7500 | h87 / 1.3594 | 1.117 / 1.1200 / 1.0151 / 0.7083 (-0.0417) | h87 / 1.3529 | 1.084 / 0.9450 / 1.0260 / 0.8125 (+0.0625) |
| **3 (MUTE)** | h19 / 0.0214 | 0.401 / 0.1891 / 0.1749 / 0.5208 | h19 / 0.0158 | 0.882 / 0.9146 / 0.7985 / 0.7708 (+0.2500) | h19 / 0.0267 | 0.908 / 0.9505 / 0.8432 / 0.6875 (+0.1667) |
| 4 | h35 / 0.5617 | 0.860 / 1.0970 / 1.0374 / 0.5417 | h35 / 0.5578 | 0.834 / 0.9135 / 0.9851 / 0.4375 (-0.1042) | h35 / 0.5580 | 0.849 / 0.9750 / 0.9936 / 0.5000 (-0.0417) |
| 5 | h92 / 2.2231 | 0.955 / 1.0912 / 1.0237 / 0.7083 | h92 / 2.2215 | 0.931 / 1.1433 / 1.0269 / 0.5208 (-0.1875) | h92 / 2.2146 | 0.947 / 1.1036 / 0.9311 / 0.8333 (+0.1250) |
| 6 | h55 / 1.1892 | 1.076 / 1.0760 / 0.9551 / 0.8750 | h89 / 0.6812 | 1.074 / 1.1031 / 1.1135 / 0.7917 (-0.0833) | h55 / 1.2070 | 1.069 / 1.0996 / 1.0226 / 0.8750 (+0.0000) |
| 7 | h3 / 0.2449 | 0.901 / 1.0764 / 0.9769 / 0.9792 | h3 / 0.2503 | 0.906 / 1.0934 / 0.9707 / 0.9375 (-0.0417) | h3 / 0.2497 | 0.939 / 1.0257 / 0.9787 / 0.5417 (-0.4375) |

- **Life-level totals:**
  - `monopole` (live twin == `d1233`): `eval_target = 0.664062`, `train_target = 0.3841`, `in_use = 53`, `all-8 slow_rel min/med/max = 0.401 / 1.001 / 1.112`, `all-8 read_rel min/med/max = 0.189 / 1.003 / 1.097`.
  - `power_ceiling` (`(b1)`): `eval_target = 0.666667` (`+0.002604`), `train_target = 0.4062`, `in_use = 53`, `all-8 slow_rel min/med/max = 0.834 / 1.003 / 1.151`, `all-8 read_rel min/med/max = 0.871 / 1.004 / 1.143`.
  - `unit0_phasor` (`(c3)`): `eval_target = 0.703125` (`+0.039062`), `train_target = 0.3945`, `in_use = 54`, `all-8 slow_rel min/med/max = 0.849 / 1.001 / 1.141`, `all-8 read_rel min/med/max = 0.834 / 1.000 / 1.104`.

### 4.2 Descriptive Within-Life Summaries & `S10` Residual Audit (`KG16_106_t0` — `N_lives = 1`, No Pseudo-Replicated p-Values)

> **Framing (`A4`/`A5`/`S10`):** Context-level p-values are intentionally omitted because all 8 contexts share one organism (`N_lives = 1`, unconverged `P=48`). The **physical bell rescue** on mute home 19 (`slow_rel`: `0.401` → `0.882` / `0.908`; `read_rel`: `0.1891` → `0.9146` / `0.9505`) stands out cleanly above non-mute `slow_rel` drift (`max abs(Δ) <= 0.0457`). For `A4`'s residual on `eval_rd_rel` (`0.7985` / `0.8432` vs non-mute `0.931–1.113`), **`S10` band decomposition** shows home 19's `amp_mean` ratios across bands `0–5` are `[1.234, 1.377, 1.799, 1.656, 0.969, 0.908]` (`unit0_phasor`) and `[1.242, 1.386, 1.914, 1.592, 0.995, 0.882]` (`power_ceiling`): bands 0–4 sit at or above `1.0`, while band 5 (`slow_rel = 0.882 / 0.908`, still above non-mute ctx 4 at `0.834 / 0.849`) squares into `read_share` (`sum(rd[:, h]^2)`) to yield `slow_rel^2 = 0.7772 / 0.8246` vs actual `eval_rd_rel = 0.7985 / 0.8432`! Static coherent-sum grep (`3` total hits across core/probe/cert) confirms `dynamics.py:414` (`target += w`) is the **only** coherent `w0 + w1` register sum in the codebase. By contrast, the **behavioural effect** on ctx 3 (`3_8`/`3_9` swap under `unit0_phasor`) is indistinguishable from mid-transient closed-loop divergence (`non-mute mean abs(Δ) = 0.1220` / `0.1577`).

| Same-Harness Comparison (`N_lives = 1`, descriptive only) | Subset & Metric | $N_{\text{ctx}}$ | Cand Mean ± SD | Base Mean ± SD | Δ Mean | Mean `abs(Δ)` | Max `abs(Δ)` | Range `[min Δ, max Δ]` |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `power_ceiling` vs `monopole` | All 8 ctx `slow_rel` | 8 | 0.9966 ± 0.1213 | 0.9280 ± 0.2312 | +0.0686 | 0.0816 | 0.4804 | [-0.0259, +0.4804] |
| `power_ceiling` vs `monopole` | All 8 ctx `read_rel` | 8 | 1.0054 ± 0.1188 | 0.9013 ± 0.3036 | +0.1042 | 0.1514 | 0.7255 | [-0.1835, +0.7255] |
| `power_ceiling` vs `monopole` | All 8 ctx `eval_rd_rel` | 8 | 0.9885 ± 0.0890 | 0.9018 ± 0.2970 | +0.0867 | 0.1188 | 0.6236 | [-0.0523, +0.6236] |
| `power_ceiling` vs `monopole` | All 8 ctx `ctx_eval` | 8 | 0.6667 ± 0.1736 | 0.6641 ± 0.2009 | +0.0026 | 0.1380 | 0.3125 | [-0.1875, +0.3125] |
| `power_ceiling` vs `monopole` | Non-mute 7 ctx `slow_rel` | 7 | 1.0130 ± 0.1210 | 1.0032 ± 0.0975 | +0.0098 | 0.0246 | 0.0457 | [-0.0259, +0.0457] |
| `power_ceiling` vs `monopole` | Non-mute 7 ctx `read_rel` | 7 | 1.0184 ± 0.1220 | 1.0030 ± 0.1046 | +0.0154 | 0.0694 | 0.1906 | [-0.1835, +0.1906] |
| `power_ceiling` vs `monopole` | Non-mute 7 ctx `eval_rd_rel` | 7 | 1.0157 ± 0.0487 | 1.0057 ± 0.0478 | +0.0100 | 0.0467 | 0.1584 | [-0.0523, +0.1584] |
| `power_ceiling` vs `monopole` | Non-mute 7 ctx `ctx_eval` | 7 | 0.6518 ± 0.1819 | 0.6845 ± 0.2078 | -0.0327 | 0.1220 | 0.3125 | [-0.1875, +0.3125] |
| `unit0_phasor` vs `monopole` | All 8 ctx `slow_rel` | 8 | 0.9990 ± 0.1018 | 0.9280 ± 0.2312 | +0.0710 | 0.0778 | 0.5069 | [-0.0117, +0.5069] |
| `unit0_phasor` vs `monopole` | All 8 ctx `read_rel` | 8 | 0.9962 ± 0.0895 | 0.9013 ± 0.3036 | +0.0949 | 0.1448 | 0.7614 | [-0.1220, +0.7614] |
| `unit0_phasor` vs `monopole` | All 8 ctx `eval_rd_rel` | 8 | 0.9776 ± 0.0626 | 0.9018 ± 0.2970 | +0.0758 | 0.1252 | 0.6683 | [-0.0926, +0.6683] |
| `unit0_phasor` vs `monopole` | All 8 ctx `ctx_eval` | 8 | 0.7031 ± 0.1819 | 0.6641 ± 0.2009 | +0.0391 | 0.1589 | 0.4375 | [-0.4375, +0.3542] |
| `unit0_phasor` vs `monopole` | Non-mute 7 ctx `slow_rel` | 7 | 1.0119 ± 0.1026 | 1.0032 ± 0.0975 | +0.0087 | 0.0164 | 0.0378 | [-0.0117, +0.0378] |
| `unit0_phasor` vs `monopole` | Non-mute 7 ctx `read_rel` | 7 | 1.0027 ± 0.0946 | 1.0030 ± 0.1046 | -0.0003 | 0.0567 | 0.1458 | [-0.1220, +0.1458] |
| `unit0_phasor` vs `monopole` | Non-mute 7 ctx `eval_rd_rel` | 7 | 0.9968 ± 0.0336 | 1.0057 ± 0.0478 | -0.0089 | 0.0477 | 0.0926 | [-0.0926, +0.0675] |
| `unit0_phasor` vs `monopole` | Non-mute 7 ctx `ctx_eval` | 7 | 0.7054 ± 0.1963 | 0.6845 ± 0.2078 | +0.0208 | 0.1577 | 0.4375 | [-0.4375, +0.3542] |

---

## 5. Pre-Lock Diagnostics (`A.7`, `A.8`, `A.10`, `A.11`, Freshness v2) & Linked Passive Census

### 5.1 Hopf-Fibration Topology, Offline `A.7` Proxy, `key_weight` & Live `KG16` `r0`

Because the lit region `{|w0|^2 + |w1|^2 > theta}` retracts onto the simply connected 3-sphere $S^3$, any continuous $U(1)$-phase-equivariant target law $f(e^{i\phi} w) = e^{i\phi} f(w)$ must vanish or become discontinuous somewhere: `monopole` vanishes at `{w0 = -w1}` (forced by unit-exchange symmetry), `unit0_phasor` shifts the singular locus to `{w0 = 0}`, and `power_ceiling` is singularity-free at the cost of dropping phase.

To test empirically whether real organisms ever populate `unit0_phasor`'s singular locus `{w0 ≈ 0}`:
- **Stored key-norm & `key_weight` balance across all `5405` homes (`134` lives, `>= 64` pres):**
  - `r0_key = ||k0||^2 / (||k0||^2 + ||k1||^2)`: `[0.499162, 0.500830]` (`0/5405` below `0.45`).
  - `body.key_weight` check (`dynamics.py:135, 682–692`): `key_weight[k]` stores the running Hebbian trace norm `|trace_k|` (inertia during tuning only; `C[u, :64]` is always renormalized to exact length `KEY_LENGTH` and is NOT multiplied by `key_weight` during inference). Even on `key_weight` itself across all `5405` homes, `r0_key_weight = w0_kw^2 / (w0_kw^2 + w1_kw^2)` spans **`[0.498987, 0.501034]`** (`0/5405 < 0.40`).
- **Offline 2-unit Stuart–Landau proxy (`A.7`, 4-trial mean across `5405` homes — NOT a live full-organism rollout; uses `k0`-matched cue `arg(conj(k0))` which slightly favors unit 0):** `r0_proxy = |w0|^2 / (|w0|^2 + |w1|^2)` spans `[0.477508, 0.527386]` (`p001 = 0.480452`, `median = 0.499997`; worst single trial `0.448726`; `0/5405 < 0.40`).
- **Live full-organism `KG16_106_t0` `r0 = |w0|^2 / (|w0|^2 + |w1|^2)` across all 8 context homes (using actual world cues, NO `k0` bias):**
  - `monopole`: **`[0.48117, 0.51155]`** (mute home 19: `|w0|=2.2425, |w1|=2.2870, r0=0.49018`).
  - `unit0_phasor`: **`[0.48245, 0.51028]`** (mute home 19: `|w0|=2.4443, |w1|=2.5013, r0=0.48848`).
  - Part B additionally adds live Python-side `|w0|^2`/`|w1|^2` logging on every fresh-seed life (`E6`) and hard safety guard `B1(ii)`.

### 5.2 `A.10` / `A.11` Chaos Floor (`SD_Delta`) & Null-Window Calibration (Post-Hoc Disclosures)

- **Stored same-seed different-`noise_tag` calibration (`A.10a` — post-hoc selection disclosed):**
  - **Post-hoc disclosure (Item 8):** The converged 32-back non-crash subset (`P >= 256`, `min eval >= 0.85`, excluding the `F107` crash outlier, `df = 29`) giving **`SD_Delta = 0.0125`** was chosen **post-hoc** after inspecting stored lives, and most stored multi-tag depth-32 groups used `write_keys="all"` (only `KL32 P=512` used `write_keys="none"`). For transparency, the unfiltered converged 32-back set including crash outliers (`df = 31`) has `SD_Delta = 0.1504`, and the pooled all-depths set (`df = 43`) has `SD_Delta = 0.1314`. The `-0.020` Part B non-inferiority margin is therefore explicitly framed as a design margin calibrated against non-crash converged variance (`SD_Delta ≈ 0.0125`), paired with an exact sign-flip permutation test (`S1`) and baseline-crash handling (`S2`).
- **Dev depth-16 rounding-only placebo (`A.10b`, `seed=106, d=16, P=4`, `exact` vs `fastmath`):** Floating-point reassociation perturbed continuous state digests (`C`, `state`, `bank_state`, `amp_mean`, `ctx_w`, `key_weight`, `stats`), while discrete decisions stayed identical over 64 early sequences (`delta_eval_target = +0.0000`, `train_curve_agree_frac = 1.0000`). **Because `P=4` is at chance level (`eval_target ≈ 0.25`), this placebo is NOT cited as support for the `-0.020` behavioural margin** — only as evidence that ULP reassociation perturbs continuous state without immediately flipping discrete actions over 64 sequences.
- **Empirical null-window calibration (`A.11`):**
  - Stored sequence lives (`n = 134`): `shuffled_target` spans `[0.1693, 0.2839]` (`95% [0.1988, 0.2760]`, `100.0%` in `[0.15, 0.35]`); `frozen_target` spans `[0.2005, 0.3151]` (`95% [0.2240, 0.2786]`, `100.0%` in `[0.15, 0.35]`).
  - Stored Gate `controls` (`n = 24`): `frozen_A` spans `[0.1875, 0.2986]` (`100.0%` in `[0.15, 0.35]`), **but `shuffled_A` spans `[0.0694, 0.6389]` (`95% [0.0814, 0.5271]`, only `54.2%` in `[0.15, 0.35]`) and `shuffled_B` spans `[0.0764, 0.3889]` (`62.5%` in `[0.15, 0.35]`)**. Part B therefore applies a one-sided candidate safety ceiling (`<= 0.35`, `S3`) ONLY to sequence nulls and uses Gate's built-in `R2`/`R4` margin rule (`>= 0.20` over `max(frozen, shuffled)`).

### 5.3 `A.8` `read_cert.py` Dry-Run on Dev Smoke Seeds

| Dry-Run Case (`seed=105, d=4, P=6`) | Replay Mode | `replay_identical` | `bound_holds` | `max_column` | Runtime |
|---|---|---:|---:|---:|---:|
| `smoke_unmodified` | `unmodified` | **`True`** | **`True`** | `1.1633` | `121.9s` |
| `smoke_unit0_phasor` | `unit0_phasor` (matched) | **`True`** | **`True`** | `1.1706` | `122.6s` |
| `smoke_unit0_phasor` | `monopole` (intentional mismatch) | **`False`** | `True` | `1.1706` | `122.6s` |
| `smoke_power_ceiling` | `power_ceiling` (matched) | **`True`** | **`True`** | `1.1571` | `120.4s` |

### 5.4 Archived Standalone Freshness Audit v2 (`freshness_audit.py` — All 4 Roots, All 4 Part B Blocks)

Executed archived standalone `freshness_audit.py` across all 4 roots (`foundation-runs`, `foundation-scratch`, `foundation-lean-integrate2`, `foundation-organism`; NO run/study prunes, skipping only `['.git', '.lake', '.numba_cache', '__pycache__', 'node_modules', 'numba_cache']` and binary extensions) covering **`2501–2516`, `2601–2616` (Cohort 2 + Gate reserve `2609–2616`), `2701–2708`, and `2801–2824` (Cohort 1 `2801–2808` + extension `2809–2816` + replacement `2817–2824`)** (`freshness_audit_v2.json` and `freshness_audit_v2.log` hashed in §8):

- **Files scanned:** `791,472` text files (`637.81s`); `13,902` candidate JSON files parsed recursively (`json_parse_errors = 0`).
- **Filename/dirname hits (`223` total, 100% accounted):** `{'hex_hash_file': 222, 'hex_hash_dir': 1}` → **`0` non-hex external name hits**.
- **Complete recursive JSON integer walk under any key containing `seed` (`16` raw hits):** All `16/16` are nested step/depth counts (`settle_steps[3] = 2609`, `n_star_final = 2608`) under `per_seed.42` in 4 copies of `experiments/ep_vehicle/*.json` (where the seed itself is `42`). **`0` actual seed integers in any of the 4 blocks!**
- **`range()` / `{a..b}` / `seq` sweep grep across all `.py`/`.sh`/`.md` files (`71` raw hits):** All `71/71` are non-seed integer loops (`range(1, 20001)` sample-size/grid loops, `range(4, 4097)` matrix-dimension loops, `range(0, 4096, 256)` 256-trial block bins hitting `2816`). **`0` seed-range sweeps touch any of the 4 blocks!**
- **`DESIGN.md` / `review.md` check:** Only `2501–2508` is named (`DESIGN.md` L36963, `review.md` L50/L279, unregistered unexecuted draft). **`2801–2824`, `2601–2616`, and `2701–2708` have ZERO seed mentions anywhere across all `791,472` files.**

| Content-Hit Category (Mutually Exclusive, 100% Accounting) | Total Files | `2501–2516` | `2601–2616` | `2701–2708` | `2801–2824` |
|---|---:|---:|---:|---:|---:|
| `float_decimal_only` | 7194 | 2140 | 3257 | 2711 | 3887 |
| `json_non_seed_numeric_or_hex` | 7009 | 3563 | 1647 | 1002 | 3148 |
| `hex_hash_only` | 5874 | 1708 | 1505 | 1112 | 2791 |
| `other_external_text_numeric` | 2603 | 963 | 734 | 573 | 1073 |
| `historical_program_receipt_or_hash` | 106 | 51 | 72 | 0 | 17 |
| `own_partA_or_opus_doc` | 21 | 17 | 13 | 13 | 12 |
| `design_md_or_law_review_unregistered_draft` | 9 | 9 | 8 | 8 | 8 |
| **TOTAL (exact sum = `22816`)** | **22816** | — | — | — | — |

### 5.5 Linked Passive Census & Offline ODE Context (`../mute_home_census/`)

Strictly **post-hoc passive analysis of stored runs — NOT preregistered** (`134` non-smoke lives, `15` distinct seeds, `5405` homes, `1072` context homes; offline 2-unit ODE on `855` homes):

| Readout Candidate | Mute (`<= 0.0316`, $n=51$) `min / med / p95` | Near-mute (`0.0316–0.0633`, $n=55$) `min / med / p95` | Normal (`> 0.451`, $n=400$) `min / med / p95` |
|---|---|---|---|
| `(a1) monopole` (current `v1`) | 0.088 / 0.273 / 0.526 (`100.0% < 0.8`) | 0.528 / 0.740 / 0.890 (`72.7% < 0.8`) | 0.914 / 1.000 / 1.053 (`0.0% < 0.8`) |
| `(b1) power_ceiling` | 0.930 / 0.999 / 1.060 (`0.0% < 0.8`) | 0.936 / 0.997 / 1.051 (`0.0% < 0.8`) | 0.916 / 1.000 / 1.058 (`0.0% < 0.8`) |
| `(c1) bond_align` (fails on tiny/misaligned bonds) | 0.911 / 0.994 / 1.056 (`0.0% < 0.8`) | 0.933 / 0.999 / 1.051 (`0.0% < 0.8`) | 0.853 / 1.000 / 1.057 (`0.0% < 0.8`) |
| `(c3) unit0_phasor` (`DESIGN 8.9`) | 0.929 / 0.998 / 1.060 (`0.0% < 0.8`) | 0.936 / 0.997 / 1.051 (`0.0% < 0.8`) | 0.916 / 1.000 / 1.057 (`0.0% < 0.8`) |

---

## 6. Brutally Honest Scope Audit: What IS Shown vs. What Is NOT Shown

### What IS Shown (Part A Dev Archive — Repairs 1–6 & Round-2 Cleanups 1–8 Closed)
1. **Exact mechanism & surgical patch (`C1–C6`, `A.6`, `S10`):** `dynamics._steps` line `425` is the **dominant** source of mute-home bell collapse and the **only** coherent `w0 + w1` register sum in the codebase; `unit0_phasor` (`2` lines) tracks `arg(w0)` to `cos = 0.99812` (`0.99966` on mute home 19), while `power_ceiling` (`1` line) locks to `0 rad`; default-OFF `monopole` matches unmodified `v1` byte-for-byte on smoke, `FCXP0KSL`, `72`-cycle Pacemaker, all 4 Gate seeds `101–104` vs `d1244/gate_l`, and field-for-field on full `KG16_106_t0` vs `d1233` (`+192 B` pickle delta fully explained by 13 new default-OFF attrs).
2. **In-situ physical readout rescue (`KG16_106_t0`, `N_lives = 1`):** Mute home 19 (`|δ−π| = 0.0158 / 0.0267 rad`) recovers from `slow_rel = 0.401` to `0.882 / 0.908` and `read_rel = 0.1891` to `0.9146 / 0.9505`; the `eval_rd_rel` residual (`0.7985 / 0.8432`) matches `slow_rel^2` (`0.7772 / 0.8246`).
3. **Hopf-singularity safety (`A.7`, `key_weight`, live `KG16` `r0`):** `0/5405` stored homes approach `{w0 ≈ 0}` on key norms, `key_weight` (`[0.49899, 0.50103]`), or offline 2-unit proxy (`min = 0.4775`); live `KG16_106_t0` 8-context `r0` lies in `[0.4812, 0.5115]` (`monopole`) and `[0.4824, 0.5103]` (`unit0_phasor`).
4. **Verified collision-free Part B seed blocks (`freshness_audit.py`):** `2801–2824`, `2601–2616`, and `2701–2708` have zero seed collisions across all `791,472` files.

### What Is Explicitly NOT Shown (Blocking Part B Promotion)
1. **NO Part B fresh-seed runs & NO `PREREG_LOCK.json`:** Zero fresh-seed lives or fresh Gate seeds have been executed.
2. **NO behavioural rescue proven in `KG16_106_t0` (`A5`):** Single unconverged `P=48` life; ctx 3 target swap sits inside non-mute closed-loop divergence.
3. **NO empirical `Pacemaker` join evidence (`A2`):** Pacemaker has ONLY a `72`-trial default-OFF parity smoke (`cycles=72`), zero Gate or sequence runs. The `monopole` + `pacemaker=64` + `one_turn` + `write_keys="none"` baseline is itself an open LEDGER item and MUST be closed on its own preregistration before any 2×2 Pacemaker × `bank_target` join on `2701–2708`.
4. **Gate `R1–R5` is bell-insensitive (`A.12`):** `dead_bell_g0` passes `5/5` even against its own controls (`B_after_B = 0.986`, `leak_eval +0.0365`), so `20/20` on `101–104` only rules out collapse (`<= 52.7%` failure rate bound at $N=4$).
5. **No live `write_keys="all"` replay, no converged 32-back (`P=256`) pilot yet, and no `read_phase=True` test.**

---

## 7. Pre-Lock Part B Engineering & Preregistration Specification (Incorporating All Opus 5.5 `E1–E11`, `S1–S10`, and `A.9`)

### 7.1 Mandatory Pre-Lock Engineering Checklist (`E1–E11`, Before Locking `PREREG_LOCK.json`)
- **`E1` (Required positional `bank_target` kernel argument):** Pass `bank_target` (`0=monopole`, `1=unit0`, `2=power`) as a **required positional integer argument** (NO default value, NO module global) to BOTH `_steps` and `_steps_fast` (or dispatch to dedicated `@njit` kernels per integer mode), caching `w0` inside the `u`-loop (`C3`).
- **`E2` (Single source of truth on `Substrate`):** Store canonical `bank_target: str = "monopole"` on `Substrate` (mirrored on `Organism.bank_target`); assert `org.bank_target == org.substrate.bank_target` on every construction, evaluation, Gate restart, and `read_cert` load path.
- **`E3` (Strict config validation):** Reject any unknown `bank_target` value and any unknown config key in the Part B runner/config loader (raising `ValueError` immediately; never silently falling back to `"monopole"`).
- **`E4` (Default-omission config hashing):** Omit default-valued keys (`bank_target == "monopole"`) from config tags/hashes so existing `v1` baseline tags/hashes remain unchanged.
- **`E5` (Pickle backward compatibility vs. Part B strictness):** Allow `getattr(sub, "bank_target", "monopole")` fallback ONLY when loading pre-Part-B archived pickles; Part B runners and `read_cert.py` MUST refuse (`AssertionError`) any Part B pickle lacking an explicit `substrate.bank_target` attribute, and retain the `A.8` intentional-mismatch negative control (`replay_identical == False`) in unit tests.
- **`E6` (Live Python-side `|w0|^2`/`|w1|^2` telemetry without changing dynamics):** Log per-home live lit `|w0|^2` and `|w1|^2` (hence exact live `r0`) from Python hooks outside `_steps`, accompanied by a pickle-SHA identity check proving the logging hook does not alter RNG streams or final organism state.
- **`E7` (Lock `KERNEL="exact"`):** Hard-lock `ORGANISM_KERNEL="exact"` (and `ORGANISM_SPARSE=0`, `ORGANISM_NOISE_THREAD=0`) in the Part B runner and **abort immediately** if `dynamics.KERNEL != "exact"` or `substrate.kernel == "fast"`.
- **`E8` (Exact Cohort-1 depth-32 `P=256` prefix identity check):** Run a short prefix identity check (`P=2` sequences) on the exact Cohort-1 `depth=32, K=8, write_keys="none"` config verifying `in-repo bank_target="monopole"` == unmodified parent commit byte-for-byte, and `in-repo bank_target="unit0"` == Part A monkeypatch `unit0_phasor` byte-for-byte.
- **`E9` (Arm-wiring runtime guard):** In every paired same-seed run, assert that `monopole` and `unit0` produce strictly distinct `bank_state` arrays (aborting immediately if a miswired CLI flag ever ran the same arm twice).
- **`E10` (`--exposure-only` mode on frozen analysis script):** Implement `--exposure-only` on the frozen Part B analysis script that outputs ONLY band-home counts and `monopole`-arm assay-sensitivity counts (printing ZERO candidate efficacy, `eval_target`, or `slow_rel(unit0)` numbers!) for the `S5` extension decision.
- **`E11` (`read_cert` `C6` field naming):** Expose `share_other_lit_at_end` explicitly as `c6_other_lit_at_end_count` (and keep `share_other_lit_at_end` for backward compatibility) in `read_cert.py` output and verify it in both `A.8` dry-run and confirmatory `B3`.
- **`A.9` (Single pre-lock dev pilot — seed `1303`):** Before locking `PREREG_LOCK.json`, run ONE full-scale dev pilot on **dev seed `1303`** (chosen because stored `A32b_1303`/`A32l_1303` have known converged d32 mute context home `h=102, |δ−π|=0.0015 rad`) at exact Cohort-1 settings (`depth=32, P=256, write_keys="none"`, `{monopole, unit0}`), time `read_cert.py` at `P=256`, calibrate `B1(iii)` (`S8`), and execute the frozen analysis script end-to-end (including `--exposure-only`).

### 7.2 Locked Design, Seed Blocks & Statistical Decision Rules (`S1–S10`)
1. **Claim scope & exclusions:** Standing config (`write_keys="none"`, `context_mode="gain"`, `read_phase=False`, `KERNEL="exact"`, **NO pacemaker**), 32-back `P=256` and Gate `FCXP0KSL`. Explicitly **excludes** `write_keys="all"`, `read_phase=True`, and `Pacemaker` (separate 2×2 preregistration on `2701–2708` AFTER the `monopole` + `Pacemaker` baseline join closes in `LEDGER.md`).
2. **Arm roles & locked `S9` decision on `power`:**
   - `monopole`: mandatory paired twin on all cohorts.
   - `unit0` (`unit0_phasor`): **sole confirmatory candidate**.
   - `power` (`power_ceiling`, **`S9` locked decision — no contingent/optional arms**): **INCLUDED** as a pre-declared exploratory singularity-free arm on **Gate Cohort 2 (`2601–2608`) ONLY** (fast, ~15 min total) and **EXCLUDED** from Cohort 1 (`2801–2808`), keeping compute budget and design 100% fixed at lock time. **No-switching rule:** if `unit0` fails and `power` passes, that is a new hypothesis requiring a fresh seed block.
3. **Verified collision-free seed blocks (`S5`, already verified by `freshness_audit.py` and re-hashed into `PREREG_LOCK.json` at lock time):**
   - **Cohort 1 (32-back `P=256`, `write_keys="none"`, `PROBE_FINAL_PKL=1`, `PROBE_CERT=1`):** Primary `N = 8` (`2801–2808`), pre-declared exposure-extension block `2809–2816` (invoked ONLY via `--exposure-only` if `S4` exposure is unmet), and separate baseline-crash replacement block `2817–2824` (`S2`, used ONLY if a `monopole` baseline seed fails assay/convergence).
   - **Cohort 2 (Fresh Gate `FCXP0KSL`, `write_keys="none"`, `N = 8`):** Primary `2601–2608` (3 arms: `monopole`, `unit0`, exploratory `power`), with pre-declared Gate baseline-replacement reserve `2609–2616` (`S2`). Explicit `31.2%` per-seed failure-rate bound and bell-insensitivity disclosure.
4. **Exposure, `S6` Open-Loop Swap & `S7` Calibrated `B1` Rules (`S4`, `S6`, `S7`, `S8`, `S10`):**
   - **Quantitative `S7` + `S4` calibration:** At depth 32, `write_gate="bells"` intentionally suppresses filler homes (`36.6%` of all non-band homes have `slow_rel < 0.65`, giving a `93.5%` false-fail rate if B1(i) were applied to fillers!), whereas on **context homes** only `10/505 = 1.98%` have `slow_rel < 0.65` (`P(false FAIL)` = `11.3%` in 6 / `14.8%` in 8, both `< 20%`). Conversely, `S4` shows `N = 8` lives have only `E = 1.29–1.85` band **context** homes (`P(< 4) = 88.7–96.0%`), while **all carved band homes** (`~357` homes in 8 lives) yield `E = 5.78` (`P(< 4) = 16.9%` at `N = 8`, `0.3%` at `N = 16`).
   - **Locked `S4` arm-specific exposure guard (checked via `--exposure-only` BEFORE any efficacy unblinding):** Require across the Cohort 1 lives: (a) `>= 4` carved `monopole` band homes (`|δ−π| <= 0.0633 rad`, `>= 64` pres) across `>= 3` lives for the **`S6` open-loop swap** AND `>= 2` of those with open-loop `monopole` bell collapse `< 0.65` (assay sensitivity; `P(INCONCLUSIVE) ≈ 16.9%` at `N = 8`, `0.3%` after `2809–2816` extension); AND (b) `>= 2` carved `unit0` band **context** homes (empirical `P(< 2) = 44.6%` at `N = 8`, dropping to `11.3%` after `2809–2816` extension). If unmet, run `2809–2816` (without unblinding `2801–2808` efficacy); if still unmet after `N = 16`, verdict is `INCONCLUSIVE` (never vacuous `PASS`).
   - **`B1` (Physical mute-home elimination — `S6` open-loop + context-only closed-loop + `r0` & absolute guards):**
     - **`B1(i-OL)` (`S6` Open-loop causal swap on EVERY carved `monopole`-arm band home, context/target/filler):** On each frozen trained `monopole` organism, reset bank to zero and `bank_resource = None` (removing `write_gate="bells"`), present each band home's cue under `monopole` vs `unit0`, and require `0` `unit0` band homes with open-loop `slow_rel < 0.65` (normalized to that life's non-band open-loop median).
     - **`B1(i-CL)` (In-situ closed-loop on `unit0`-arm band CONTEXT homes only, per `S7`):** Require `0` `unit0` band **context** homes (`|δ−π| <= 0.0633 rad`) with `slow_rel < 0.65` or `read_rel < 0.65` (normalized to each life's own non-band context median; false-fail rate `< 15% < 20%`).
     - **`B1(ii)` (Hopf singular-locus `r0` safety on ALL lit `unit0` homes):** Using `E6` live `r0` logs, require `0` lit `unit0` homes with `r0 < 0.25` AND `slow_rel < 0.65`.
     - **`B1(iii)` (`S8` Locked absolute-scale guard, calibrated on seed `1303` pilot):** Require **pooled** non-band context median `slow_mean(unit0)` within `±10%` of `monopole` AND every individual life's non-band context median `slow_mean(unit0)` within `±15%` of `monopole` (exact per-life tolerance verified on the `A.9` seed `1303` pilot before locking).
5. **Behavioural Non-Inferiority, Baseline-Crash Rule & Null Safety (`S1`, `S2`, `S3`, `B2`–`B4`):**
   - **`B2` (`S1` Exact paired sign-flip permutation primary test):** Define `Δ_i = eval_target(unit0_i) - eval_target(monopole_i)` across all valid paired lives (`N = 8`, or `N = 16` if extended). **Primary test (`S1`):** exact one-sided sign-flip permutation test of $H_0: \mathbb{E}[\Delta_i + 0.020] \le 0$ against $H_1: \mathbb{E}[\Delta_i + 0.020] > 0$ at $\alpha = 0.05$ (`p_perm_1s <= 0.05`; at $N = 8$, `1/256 = 0.0039` minimum p-value). **Secondary diagnostic:** one-sided 95% Student-$t$ lower bound on `Δ >= -0.020`. No per-life `|Δ|` bar; mute/non-mute life stratification taken from `monopole` arm only.
   - **`S2` (Baseline-failure rule):** If a `monopole` baseline seed crashes (`eval_target < 0.85` on Cohort 1 or fails any `R1–R5` on Cohort 2), mark that seed **`BASELINE_INVALID`**, report it transparently in full, and draw the next sequential seed from the pre-declared replacement block (`2817–2824` for Cohort 1; `2609–2616` for Cohort 2). The candidate `unit0` triggers `FAIL` ONLY on a discordant pair where `monopole` passed and `unit0` failed (or via the pooled `B2`/`B4` tests).
   - **`S3` (One-sided candidate sequence null safety bound):** Candidate `unit0` must satisfy `shuffled_target <= 0.35` and `frozen_target <= 0.35` on every Cohort 1 life (an excursion on the `monopole` arm flags an invalid assay / `S2` replacement rather than a candidate `FAIL`).
   - **`B3` (`read_cert` & `C6`):** `100%` of valid Cohort 1 lives satisfy `replay_identical == True`, `max_column <= 2.0001`, and `c6_other_lit_at_end_count == 0` (`E11`) in both arms (with `monopole` failures handled under `S2`).
   - **`B4` (Fresh Gate `2601–2608`):** Zero discordant `R1–R5` failures of `unit0` where `monopole` passed (target `40/40` in both arms; baseline failures replaced from `2609–2616` under `S2`), plus exact one-sided sign-flip permutation non-inferiority (`S1`) on `Δtrain_success_B + 0.020 > 0` and `-Δleak_eval + 0.020 > 0` (secondary: one-sided 95% $t$-bounds).
   - **Decision rule:** Conjunctive intersection–union (all of `B1`–`B4` pass → `PASS`; `S4` exposure/assay unmet even after `2809–2816` → `INCONCLUSIVE`; any `B1`–`B4` fails or candidate-induced NaN/overflow → `FAIL`). No interim efficacy looks; suppress rolling `tgt_win` prints during confirmatory execution; commit `PREREG_LOCK.json` + SHA-256 in `LEDGER.md` prior to launching any fresh seed.

---

## 8. Exact File & SHA-256 Provenance Table

| Scope | File | Bytes | UTC mtime | SHA-256 |
|---|---|---:|---|---|
| `mute_home_test` | `run_rescue.py` | 29328 | `2026-11-24T22:33:50Z` | `b6fa25e5b0734352990e5cbd591cd52a458744e572e0b0d4ebdf2445910a5723` |
| `mute_home_test` | `verify_audit_checks.py` | 17481 | `2026-11-26T01:34:02Z` | `3c178fddeb748ad55d1084f92159f1c365ba74dbe43f6186423a548b0047fae3` |
| `mute_home_test` | `run_partA_repairs_and_prelock.py` | 61365 | `2026-11-26T00:08:45Z` | `2fb6fe5773da9ded718fc2dd937f477bce108522a1dc2b2f0131f79e2fff3a6f` |
| `mute_home_test` | `run_r2_cleanups.py` | 23787 | `2026-11-26T01:05:30Z` | `9908a4841191e633886fcb4fb8d4e2d887ebadbe05ab50d17471e7553a0fdf9e` |
| `mute_home_test` | `freshness_audit.py` | 15453 | `2026-11-26T01:21:58Z` | `5d8dd17aac393226d303a02c3d9c22cf5609b7365aa72e2c703bcb3514f0ade8` |
| `mute_home_test` | `generate_report.py` | 99356 | `2026-11-26T01:40:40Z` | `8af4ff9cee3b4fcc536aa865269f5d077f5d8bafe524aba0a903b596126cc23d` |
| `mute_home_test` | `audit_checks.json` | 20823 | `2026-11-26T01:40:15Z` | `41e8be8b5f87a4947ffd6461aff514e6f17a81694d5e464a276254214fa3b3a8` |
| `mute_home_test` | `partA_repairs_and_prelock.json` | 6802579 | `2026-11-26T00:41:52Z` | `49a370cc7ff1027287fcab2c39594a0f681acf9a59262fddc01c3879980ba067` |
| `mute_home_test` | `r2_cleanups.json` | 14326 | `2026-11-26T01:10:05Z` | `04164e5083319226b290d738c4ea98541d75da4739f3cb7694e23d7d7355b70c` |
| `mute_home_test` | `a6_hand_audit.json` | 10638 | `2026-11-26T01:08:50Z` | `1261ba4877c2f0cccd0679b6138b46f9e74ac37d12edb5c2a57c0ba7de9f24ca` |
| `mute_home_test` | `s4_exposure_calc.json` | 1119 | `2026-11-26T01:12:11Z` | `cad3ce6982b690ba39ec1832df65e267d4071dc5adc27ca5186f1308b345637e` |
| `mute_home_test` | `freshness_audit_v2.json` | 53048 | `2026-11-26T01:32:46Z` | `6fc56ebf53c48b67d9bdf9af8b5f0ad6794fbd80649b5c4897ee460d13ed32a2` |
| `mute_home_test` | `freshness_audit_v2.log` | 29934 | `2026-11-26T01:32:46Z` | `319674a38d411f4d04eba498e88fd528d779b464f60d6e0d831131e9392f2608` |
| `mute_home_test` | `recomputed_stats.json` | 54359 | `2026-11-26T00:51:35Z` | `7585a1e6e731ba86c04ffe8ae2c8b8949aed8827df50b9b83e66ef191779c9cd` |
| `mute_home_test` | `freshness_search.log` | 4182666 | `2026-11-26T00:32:43Z` | `41e19bc08eabf4238ae8556c15df7d478347cfb23f679abd549a021dc19c429a` |
| `mute_home_test` | `freshness_seed_audit.json` | 1533931 | `2026-11-26T00:44:33Z` | `d7b4c430a499b9f57d5030d97ffb14482df079e86b11f006b381927400aaf1dd` |
| `mute_home_test` | `bit_identity.log` | 784 | `2026-11-24T22:46:33Z` | `a34d110acce791d3610c82f2d543301f68d901d0946f6c9353dc2da9e49f41bd` |
| `mute_home_test` | `gate_scores.log` | 2690 | `2026-11-26T00:07:43Z` | `4ab49cc304d153f54c2b3acc8f0c43409b1ef93cb7711c85d8d8ba098a67b2f9` |
| `mute_home_test` | `kg16_prefix_check.log` | 179 | `2026-11-24T22:48:12Z` | `ca4dea8f895c6779006649bb79eb5b6324970f384f63c8a5b594199af6a373d5` |
| `mute_home_test` | `kg16_monopole.log` | 1231 | `2026-11-26T00:27:33Z` | `814ecee00dd8c19c9dafdb4f6934163c4aa1e4f2b022d13f42153477822005ed` |
| `mute_home_test` | `kg16_power_ceiling.log` | 1273 | `2026-11-24T23:43:00Z` | `3bf6c0104b4ffd8ae159f54e53bde6fc530c45c4bfce7eea0dc514bd2f524dd1` |
| `mute_home_test` | `kg16_unit0_phasor.log` | 1265 | `2026-11-24T23:44:04Z` | `e947b8fbb11e872e1ea3e6357c39e2d68291b61e9323df7c6c0bf9f1766b24d0` |
| `bit_identity` | `bit_identity/bit_identity_summary.json` | 921 | `2026-11-24T22:46:33Z` | `c3189ff501989bb93d289ec30d9d3ff44b43eb209f11ec779183526a8ac99e6c` |
| `bit_identity` | `bit_identity/smoke_unmodified.json` | 7561 | `2026-11-24T22:37:25Z` | `d43e019d99418026b557d73e37624b27f4f9ee39bd67b7678faae642ad68b9a9` |
| `bit_identity` | `bit_identity/smoke_unmodified.final.pkl` | 17373487 | `2026-11-24T22:35:21Z` | `1a54fefc516424efd0fe79d9013553adc1659b514e0d6cde5cb160bba1729f18` |
| `bit_identity` | `bit_identity/smoke_unmodified.trace.npz` | 119219 | `2026-11-24T22:37:25Z` | `4fe5608ab385eb05fc2fa270142a436510cc602ec422e47a5ab8ee4e0a6b36fd` |
| `bit_identity` | `bit_identity/smoke_monopole.json` | 7559 | `2026-11-24T22:40:31Z` | `ab84e12ceedd9796843b014ca98513232e66d49d2bc17c78d8080fbfea1bd890` |
| `bit_identity` | `bit_identity/smoke_monopole.final.pkl` | 17373487 | `2026-11-24T22:38:29Z` | `1a54fefc516424efd0fe79d9013553adc1659b514e0d6cde5cb160bba1729f18` |
| `bit_identity` | `bit_identity/smoke_monopole.trace.npz` | 119219 | `2026-11-24T22:40:31Z` | `4fe5608ab385eb05fc2fa270142a436510cc602ec422e47a5ab8ee4e0a6b36fd` |
| `bit_identity` | `bit_identity/smoke_power_ceiling.json` | 7495 | `2026-11-24T22:43:33Z` | `e67f5b51945383594101ac7f92f10b1cb7c8d4ce08b800fc7849d198e869c750` |
| `bit_identity` | `bit_identity/smoke_power_ceiling.final.pkl` | 17439076 | `2026-11-24T22:41:32Z` | `7a9147d889fd211a283bc0f831ee79dba0f2b50a537df704347f8d8f3f244fca` |
| `bit_identity` | `bit_identity/smoke_power_ceiling.trace.npz` | 118452 | `2026-11-24T22:43:33Z` | `b5251f67a9016b8e0ddf491c3cac33eee704f2851c4ae332844330e64322d7d1` |
| `bit_identity` | `bit_identity/smoke_unit0_phasor.json` | 7638 | `2026-11-24T22:46:33Z` | `5661f683455b368bb52fd9e67b4fa6325f366dbd0750f2f8a57ed8432b0bd990` |
| `bit_identity` | `bit_identity/smoke_unit0_phasor.final.pkl` | 17307938 | `2026-11-24T22:44:33Z` | `9b0fba91f8ffc6501b60047ac07d758905559e4b57b76de9e3d2ae0e73fa0a06` |
| `bit_identity` | `bit_identity/smoke_unit0_phasor.trace.npz` | 119341 | `2026-11-24T22:46:33Z` | `c094e22a647b47ea84b2e4636925c47882a155f819e5e7de325b06bde88c11cf` |
| `patched_sources` | `patched_sources/_steps_monopole.py` | 30263 | `2026-11-26T00:09:25Z` | `4c80339edf4705e23ecc7df9c157b3b79b591712c1a5a6577c16e55caff1d7b9` |
| `patched_sources` | `patched_sources/_steps_monopole.diff` | 636 | `2026-11-26T00:09:25Z` | `75e82c39e279166c054ae4a66ad6b515cc514cc665089283358e42cf50e9ce67` |
| `patched_sources` | `patched_sources/_steps_power_ceiling.py` | 30232 | `2026-11-26T00:09:25Z` | `1d9d30ddfd68f79e834624a09e8df16a6d7b04367b7052405bd5a9c48bcb9b46` |
| `patched_sources` | `patched_sources/_steps_power_ceiling.diff` | 1214 | `2026-11-26T00:09:25Z` | `ccfc4acd95ee609faecca1b2e39b27cde4917be9f36071d57f32a7f870b6a1f7` |
| `patched_sources` | `patched_sources/_steps_unit0_phasor.py` | 30326 | `2026-11-26T00:09:25Z` | `2cea85e9c4503876f47cc35fc093de85af6f2bd6420b10a53dd58cbaa6a13d92` |
| `patched_sources` | `patched_sources/_steps_unit0_phasor.diff` | 1308 | `2026-11-26T00:09:25Z` | `33a85d87d910d79aa5b60bcb9aef551cc6e404bab138c055aa1b0779172e6f73` |
| `gate` | `gate/gate_summary.json` | 7499 | `2026-11-26T00:07:43Z` | `da64caa59cac9c17465d17e0840fb53b6860e425ebece60215d3b6fd4244fd47` |
| `gate` | `gate/monopole/controls_101.json` | 2165 | `2026-11-24T22:43:54Z` | `b7abc40a3a965242715707edd389d633a4fc2bf1cb7dee1d005a821eb0b4b2ec` |
| `gate` | `gate/monopole/life_101.json` | 4157 | `2026-11-24T22:47:51Z` | `7354be4466535cd9315671d8f2ea746d7c29585975bf8d7d97d1d17f52903e7a` |
| `gate` | `gate/monopole/controls_102.json` | 2181 | `2026-11-25T23:53:16Z` | `cd6e8b9d058bac6222ce187592e05f856a8421c2915ab684eb2bfdc9365b9d78` |
| `gate` | `gate/monopole/life_102.json` | 4029 | `2026-11-25T23:57:01Z` | `aba2540e59b8b166176c9b888089605076fdda6a21e23d22cf148b197cddcc1f` |
| `gate` | `gate/monopole/controls_103.json` | 2182 | `2026-11-25T23:58:33Z` | `a31c78eb4a50f34672fd7e7973d49dd5dd12e89ab127192ec50a079001f52127` |
| `gate` | `gate/monopole/life_103.json` | 3988 | `2026-11-26T00:02:15Z` | `a199845611de581fe21db2a33782eabaca3b5d8dad1971828099f2f4ece1caad` |
| `gate` | `gate/monopole/controls_104.json` | 2181 | `2026-11-26T00:03:47Z` | `83486def57f0d7812559258f9c9abadfa297575d63fdf42a23a89f85f5acb459` |
| `gate` | `gate/monopole/life_104.json` | 3999 | `2026-11-26T00:07:32Z` | `d76db8c3d5c1b9ffa66497ae0fce26707a419eb8292b4a37743e3b4527b14542` |
| `gate` | `gate/power_ceiling/controls_101.json` | 2185 | `2026-11-24T22:49:31Z` | `038bc83547731ca266750ec87ae09e5399cc682021f027811b426fe980588f1e` |
| `gate` | `gate/power_ceiling/life_101.json` | 4033 | `2026-11-24T22:53:08Z` | `4bb1cd6917e71b5827d930852d9413473122398b9904c6b5afa78db9281f5581` |
| `gate` | `gate/power_ceiling/controls_102.json` | 2187 | `2026-11-24T22:54:41Z` | `ddb723cacef6f57328ea524aecf732e175fd80a22c48b2db51f7b15323fb2be5` |
| `gate` | `gate/power_ceiling/life_102.json` | 4033 | `2026-11-24T22:58:16Z` | `00e9fdca4052b70b6c31df4f8224caa174291841383e44923d3cdbb017fb5a33` |
| `gate` | `gate/power_ceiling/controls_103.json` | 2187 | `2026-11-24T22:59:46Z` | `c2e52f054a55af1247e0515d2441d2a28dfa40962cc3b500a507a3c4e8787c2c` |
| `gate` | `gate/power_ceiling/life_103.json` | 4003 | `2026-11-24T23:03:21Z` | `63690e4a701f792b0ad38a7670d6e850c73b2d5542a75deea409c1bd279d1a27` |
| `gate` | `gate/power_ceiling/controls_104.json` | 2187 | `2026-11-24T23:04:49Z` | `1f30e9dbf363be3fe20b6c2fac24cb280e915da4da32e9af4f0519f9bed530db` |
| `gate` | `gate/power_ceiling/life_104.json` | 4025 | `2026-11-24T23:08:23Z` | `99e38149a31294b6f8dcfbffc1f814b1d06967e28b4f4aaac61dcdf7d6d3acb6` |
| `gate` | `gate/unit0_phasor/controls_101.json` | 2185 | `2026-11-24T22:49:58Z` | `b22ae786e4d412e702178c14c9ce570a60e068cfe869a0d45476df089df3ec5e` |
| `gate` | `gate/unit0_phasor/life_101.json` | 4034 | `2026-11-24T22:53:36Z` | `648abf808d85a6838baf1d7b13949b82006c7efb35a3f89eda9cf585e368f5a5` |
| `gate` | `gate/unit0_phasor/controls_102.json` | 2186 | `2026-11-24T22:55:08Z` | `55b2026d2cc318275a7a0bf2200c8974097e0b899992ff069ba8df094b0c707f` |
| `gate` | `gate/unit0_phasor/life_102.json` | 4024 | `2026-11-24T22:58:45Z` | `6f2837acfbc013ac468b9113290e5cec84df7bd476c2e9bc579921a2605435c7` |
| `gate` | `gate/unit0_phasor/controls_103.json` | 2172 | `2026-11-24T23:00:15Z` | `933ff97c79ae4750d52d7e49bcc192add98bb1f0cc5ae90d3cb5394ddb5bbeee` |
| `gate` | `gate/unit0_phasor/life_103.json` | 3988 | `2026-11-24T23:03:53Z` | `84df4d52284ad98f9130a43676d401669d4009785e88b4f8302b2d77411dffef` |
| `gate` | `gate/unit0_phasor/controls_104.json` | 2186 | `2026-11-24T23:05:23Z` | `57beeaa6e914219fdddd3c11348b7b71d04f9b27c1bbe312cf807dad2c067678` |
| `gate` | `gate/unit0_phasor/life_104.json` | 4018 | `2026-11-24T23:08:55Z` | `23dee059a2d98541b53021110de04f0e3e2a3aa5bb523c16d36e863c3eeb7ce0` |
| `gate_sensitivity` | `gate_sensitivity/life_101_dead_bell_g0.json` | 2274 | `2026-11-26T00:14:16Z` | `b2bf9b285c3726faaf92bea9d5220377376cf35906b748756a13c75d50502769` |
| `gate_sensitivity` | `gate_sensitivity/controls_101_dead_bell_g0.json` | 184 | `2026-11-26T01:08:37Z` | `d9f88b41e9a6e3c93b9bd806a5ecffc5a38d20022942a87c1c6a33a85ea885ea` |
| `gate_sensitivity` | `gate_sensitivity/life_101_scrambled_phase_target.json` | 2023 | `2026-11-26T00:18:03Z` | `f4ea30d705e368ef537f8a9e6fa9392d9b3f14fe40f84316798b13ee791de9d7` |
| `gate_sensitivity` | `gate_sensitivity/controls_101_scrambled_phase_target.json` | 171 | `2026-11-26T01:10:05Z` | `d8211a6f3f298b20784c39baa92c8354d0fd55aa16f0ad7d5edc2661a73d931e` |
| `kg16_106_t0` | `kg16_106_t0/a3_monopole_vs_d1233.json` | 1641 | `2026-11-26T00:37:28Z` | `1234b836c4241ee580ac5e77d61ddeecc9f2873774ba7cb8c7a5437c0db649a2` |
| `kg16_106_t0` | `kg16_106_t0/baseline_d1233_metrics.json` | 3351 | `2026-11-24T23:43:22Z` | `3b82564deccb309c1e9bd2392c1456e429a53519f800fc2d88ca84995a24048b` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_monopole.json` | 12918 | `2026-11-26T00:27:33Z` | `11c7b8b1ce3451a6f5a619ca17e997f44951388d1099d42962a5a5eaab718335` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_monopole.trace.npz` | 275107 | `2026-11-26T00:27:33Z` | `45e64ea5cd330c64cc4e218f0f5b63d0969d8d7f1bcef54856edcf8e24e9a9b9` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_monopole.final.pkl` | 18029573 | `2026-11-26T00:20:25Z` | `8f8460be985560bf31810bdc26132cb10e44cb46d8dc82fadfa910e6f74f2929` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_power_ceiling.json` | 12844 | `2026-11-24T23:43:00Z` | `fc87d8c3080de6aefdda7fbc52bccd7e4ab945c69fdf60c080b026a006e2570f` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_power_ceiling.trace.npz` | 273045 | `2026-11-24T23:43:00Z` | `d45de49fd16f4955eab222a2e4bd9648c48ca30ab1a730e181b1fbfc4d906fbc` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_power_ceiling.final.pkl` | 18029594 | `2026-11-24T23:36:18Z` | `767d6beb8f97e0f1025ee871d9ac94ca4d4f99a89dc21cac716561094e83369c` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_unit0_phasor.json` | 12870 | `2026-11-24T23:44:04Z` | `63104582e6dd33d2884cbe77b843afb2f4c02321c75985f77a6c79b95622ca29` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_unit0_phasor.trace.npz` | 280286 | `2026-11-24T23:44:04Z` | `ffe0c3269dec16de6d28a965ddf9debcd4b52490730e0190970f748c2099266a` |
| `kg16_106_t0` | `kg16_106_t0/KG16_106_t0_unit0_phasor.final.pkl` | 17898427 | `2026-11-24T23:37:14Z` | `fe76808eb1ebe3a17b2768df86fc5d69dc68b90c906b3dbc9a4b6a4b1e0de498` |
| `placebo_d16` | `placebo_d16/d16_106_P4_exact.json` | 7717 | `2026-11-26T00:36:58Z` | `2e8ffe7ad829c668997d634c967743b090ab8bc2d87247ccc261c511285daa4a` |
| `placebo_d16` | `placebo_d16/d16_106_P4_fastmath.json` | 7717 | `2026-11-26T00:41:42Z` | `2829eb2d94326e3996c119c33aa0ff5958f56b039b82f4b41271af009fa6646e` |
| `foundation-runs (RO)` | `d1233/runs/KG16_106_t0.json` | 5881 | `2026-11-11T06:32:18Z` | `b3b4ec05779a09f707a8e5a949799f6f4ceb965913bcb9fdc372a11f8868c93e` |
| `foundation-runs (RO)` | `d1233/runs/KG16_106_t0.final.pkl` | 18029381 | `2026-11-11T06:17:39Z` | `9c4bb16046ce014bd76b579cae5ce8a1153967292696af9d7d96c20b7d461f93` |
| `foundation-runs (RO)` | `d1233/runs/KG16_106_t0.json.trace.npz` | 413838 | `2026-11-11T06:32:18Z` | `a946d77adde994c1fe03f1a554741323b3b22e7ee82151d5a5c8cb398b3cb53b` |
| `foundation-runs (RO)` | `d1244/gate_l/FCXP0KSL_R64_W64_controls_101.json` | 2057 | `2026-11-13T12:05:29Z` | `71633fdba8baf08fc8514d403af01ce262a86fc248e163973952343c49011808` |
| `foundation-runs (RO)` | `d1244/gate_l/FCXP0KSL_R64_W64_life_101.json` | 3821 | `2026-11-13T12:08:51Z` | `d65970e1c51a814769e51cd240094d34ee5e425d858756dd704c5455556dfcba` |
| `foundation-runs (RO)` | `d1244/gate_l/FCXP0KSL_R64_W64_controls_102.json` | 2073 | `2026-11-13T12:05:31Z` | `2ace4c2d4d37f123adb831d569843d9af80efd966be4c5f04f4eb6e4a37681cf` |
| `foundation-runs (RO)` | `d1244/gate_l/FCXP0KSL_R64_W64_life_102.json` | 3709 | `2026-11-13T12:08:52Z` | `ec6e70069f50182c11a364bb037b56c6e91c242a7238174b95b3f49c2f36d7e6` |
| `foundation-runs (RO)` | `d1244/gate_l/FCXP0KSL_R64_W64_controls_103.json` | 2074 | `2026-11-13T12:06:28Z` | `34e4d6bebf6a19c50e890f806573c262cc1d56da9d0bb9948b5ceab0c9fd0fb9` |
| `foundation-runs (RO)` | `d1244/gate_l/FCXP0KSL_R64_W64_life_103.json` | 3670 | `2026-11-13T12:11:13Z` | `8190429757cb1e9eb61e7b3f5f60a495a627f70d3d8fd419e64f85f7d4f3f985` |
| `foundation-runs (RO)` | `d1244/gate_l/FCXP0KSL_R64_W64_controls_104.json` | 2073 | `2026-11-13T12:06:29Z` | `4a210ede2488ef1f65c2523f78f724275cf2b5f753e785360325d61cfba65bae` |
| `foundation-runs (RO)` | `d1244/gate_l/FCXP0KSL_R64_W64_life_104.json` | 3678 | `2026-11-13T12:11:15Z` | `a35c5290b9de9519a8b8431f70d473b6645eb02752204d783d1b0d8473252aaa` |
| `mute_home_census (RO)` | `../mute_home_census/census.py` | 46912 | `2026-11-24T21:49:09Z` | `fc1232188ec19ad9e9c2a3fb2de70b5cf5af0be41366b47ad0d24dcb41a6277d` |
| `mute_home_census (RO)` | `../mute_home_census/census_results.json` | 76839 | `2026-11-24T21:49:26Z` | `69a36d0b76de0a19099377893ff3f842690d66253dab0340aad9fe85b141c060` |
| `mute_home_census (RO)` | `../mute_home_census/REPORT.md` | 27297 | `2026-11-24T21:52:41Z` | `0d75a244f2bee1d2ef43a26f0ad56d68a4a537605d06b4812645e091d1a5fc06` |
| `v1_core (RO)` | `experiments/lm_core/organism/dynamics.py` | 111761 | `2026-11-07T13:27:29Z` | `5edc8a3de05d569437f6c52d6c94ee46c67c84efe8dfa323be502481be0502fa` |
| `v1_core (RO)` | `experiments/lm_core/organism/organism.py` | 329433 | `2026-11-23T00:56:37Z` | `27456fb2abe0aca51cc6bb64e2ae96e1b509f670d5557faefb72997c5ac94c67` |
| `v1_core (RO)` | `experiments/lm_core/organism/gate.py` | 32737 | `2026-11-07T13:27:29Z` | `116d1ba89b06dfd9aa45c58228b196e4f4a6922c97cca6c24306ac7d9695e894` |
| `v1_core (RO)` | `experiments/lm_core/organism/pacemaker.py` | 15016 | `2026-11-21T17:52:56Z` | `b19ed768ba7790518b9ce939e60580764911289fb05c7c923eed0d014426421f` |
