# Stage 7B Post-Confirmatory Addendum & Independent `claude-fable-5-2` Audit Response (`d426_stage7b_directional_chiral_obs`)

> **Immutability Guarantee:** ZERO locked study files (`__init__.py`, `d426_world.py`, `d426_engine.py`, `d426_tasks.py`, `check_seed_disjointness.py`, `run_d426.py`, `generate_report.py`, `artifacts/results_dev.json`, `artifacts/seed_disjointness.json`, `artifacts/py_pyo_parity_dev.json`) and ZERO confirmatory fresh outputs (`results_d426.json`, `REPORT.md`, `audit_extract.json`) were modified after the pre-fresh lock commit `07c1bcb8e4aaac04b14cca4a60739680026f8765`. `PREREG_LOCK.json` (`SHA-256: 1be7810a4b17867f8847fc1126c55556c67794cc0089f9469fecf2e3daa54256`) remains **`10/10 ALL MATCH`** bit-for-bit.

---

## 1. Independent Zero-Truncation `claude-fable-5-2` Audit Receipt

- **Auditor:** `claude-fable-5-2` (`--tools "" --permission-mode plan --output-format json`)
- **Zero-Truncation Bundle:** `455,057` bytes (`10,276` lines verbatim across all 10 locked/confirmatory files: `REPORT.md`, `PREREG_LOCK.json`, `audit_extract.json`, and all 7 locked `.py` files)
- **Duration & Cost:** `938.06 s`, **`$7.451494`** (`91,718` output tokens including `86,018` thinking tokens)
- **Verbatim Archive:** [`reviews/fable_r1_review.md`](reviews/fable_r1_review.md)
- **Read-Only Quantitative Diagnostics:** [`reviews/fable_r1_diagnostics.json`](reviews/fable_r1_diagnostics.json)
- **Top-Level Verdict:** **`MAJOR_ISSUES` — on single-factor attribution and hygiene wording, NOT on arithmetic or statistical honesty.**
  - Fable independently recomputed all six primary means, exact Wilcoxon rank sums/numerators (`S7B-1: 10/2^20`, `S7B-2: 2/2^20`, `S7B-5: 1268/2^20`, `S7B-6: 62/2^20`), Holm-Bonferroni (`m=6`), BH-FDR (`m=6`), Student-t CIs, and sign tests — **all matched cleanly**, and **`PARTIAL / FAIL (4/6 CONFIRMED)`** is confirmed strictly honest.
  - Fable confirmed **`S7B-2` closed `d424`'s `C1` pipeline confound structurally (`0.0` diff when `W_seq = off`)**, **`S7B-6` cleanly isolates single-factor portal coupling under noise**, and `observe()` leaks zero raw `(x, y)` coordinates with zero bare `assert`s, zero `pickle`, zero ML library imports, and zero discrete graph search.

---

## 2. Read-Only Quantitative Diagnostics Addressing Fable's Findings

Every diagnostic below was executed strictly read-only on top of the locked `d426` codebase (`reviews/fable_r1_diagnostics.json`):

### 2.1 External Git Provenance & Timeline Reconciliation (Fable Sec 1)
Fable did not have shell/git access and asked to verify `duration_s` and external lock anchoring:
- **External pre-fresh git commit:** `07c1bcb8e4aaac04b14cca4a60739680026f8765` committed at `2026-11-29T20:11:30-07:00` (`2026-11-30T03:11:30Z`, 11 s after `PREREG_LOCK.json` `locked_at_utc = 2026-11-30T03:11:19Z` with `fresh_files_present_at_lock = []`).
- **Fresh 20-seed cohort (`42611..42630`, `--workers 3`):** completed at `2026-11-30T03:16:22Z` with **`duration_s = 255.16 s`** (`4m 15s`).
- **Fresh `py == pyO` parity check (`seed 42611`):** completed at `2026-11-30T03:17:11Z` (`49 s` after cohort completion), reconciling the exact `5m 52s` window cleanly.

### 2.2 Why `S7B-3` Was `NOT_CONFIRMED`: Corridor Contact-Gating Blocked `72.78%` of `act` Ticks! (Fable Sec 3)
Fable predicted analytically that gating the 44D SM directional blend on `not in_wall_contact` (threshold `0.138`) would shut off `∇_ego I_t` inside every one-cell passage (corridor half-width `0.115 - 0.010 = 0.105 < 0.138`). Read-only replay on fresh seeds `42611..42615` (`540` `act` ticks in `multiroom_hidden_reloc`) **confirmed Fable's prediction dramatically**:
- **`in_wall_contact_ticks = 393 / 540` (`72.78%`):** blocked `∇_ego I_t` on **`388 / 393`** ticks where the directional gradient was actively nonzero (`mean |∇_ego I_t| = 0.2218`)!
- **`open_blend_eligible_ticks = 147 / 540` (`27.22%`):** the organ was only permitted to act in a quarter of steps (`140 / 147` nonzero, `mean |∇_ego I_t| = 0.3523`).
- Even with `72.78%` suppression, `Intact` still improved goals `27/60` vs `21/60` and halved zero-goal seeds (`4/20` vs `8/20`), explaining why the locked effect (`+0.572 ± 3.179`, `10/1/9`, `p = 0.651`) was positive yet underpowered (`d ≈ 0.18`).

### 2.3 Per-Tick Calibrated Thermo Ledger Probe: Natural Dynamic Falsification on `α = 1.00`! (Fable Sec 3)
Fable showed algebraically that evaluating the calibrated dimensionless ledger `W/T_act + sum I_t - (C_T - C_0)` **only at end-of-arm** makes it non-binding after ~160 `act` ticks, and suggested evaluating it **per-tick** with the `α = 1.00` unfiltered arm as a dynamic negative control. Running that exact read-only per-tick probe on `seed 42611` (`S7B-6`, `200` ticks) produced a **striking physical separation**:
- **`Intact (α = 0.18)`:** `n_carved = 3`, **`0` negative-margin ticks**, `min_per_tick_margin = +0.7529 nats` (tick `0`), `end_margin = +3.2897 nats`.
- **`Unfiltered (α = 1.00)` (noise-driven spurious floor carving):** `n_carved = 6`, **`50` negative-margin ticks**, dropping to **`min_per_tick_margin = -0.94917 nats`** at tick `14` before accumulated `act` work masked the early violation back to `+1.4237 nats` by tick `200`!
This confirms BOTH Fable's critique of end-of-arm evaluation AND Fable's Stage 7C prescription: per-tick thermodynamic monitoring naturally catches spurious noise-carved coherence capital!

### 2.4 `S7B-2` Gate Decomposition (`SNR` vs `Hill g_nov`) (Fable Sec 3)
Read-only instrumentation on fresh seeds `42611..42615` (`67` Phase-2 ticks with an active `W_seq` waypoint) decomposed the two gates:
- **`hill_only (> 0.30) = 22` ticks**, **`both (> 0.30) = 10` ticks**, **`snr_only (> 0.30) = 0` ticks**, `neither = 35` ticks.
While this shows the Hill novelty gate `g_nov` fires first upon encountering the newly opened side doorway, Fable is strictly correct that `S7B-2`'s confirmatory control removed `(1 - w_psi)`, `(1 - g_nov)`, and value-weight normalization together, so `S7B-2` proves combined arbitration under zero pipeline confound (`0.0` diff when `W_seq = off`), not isolated Hill-only attribution.

### 2.5 `S7B-4` Open-Arena Parity (`Intact` vs `SymmetricWhisker`) & `S4` BH-FDR Sensitivity (Fable Sec 1 & 3)
- **Open-Arena `Intact` vs `SymmetricWhisker` (unreported in `REPORT.md`):** Mean Diff = `+0.4299 ± 3.5047` (median `+0.1207`), Wins/Ties/Losses = `12/1/7`, Exact DP Wilcoxon `p = 0.5412` (`283,754 / 524,288`). Contact-gating completely eliminated `d424`'s open-space chiral capital starvation (`chiral_cap` stayed `0.877 -> 0.862`, and `Intact` matched/slightly exceeded `SymmetricWhisker` in open space), while open-space release happened via the contact gate `if not in_wall_contact` rather than capital decay.
- **`S4` BH-FDR sensitivity:** Under the preregistered `m = 6` secondary family (`S1..S6`), `S4` clears BH at `q = 0.0462 < 0.05`. Under Fable's stricter non-redundant `m = 3` family (`{S3, S4, S5}`, excluding `S1/S2/S6` which co-move with confirmed primaries), **`S4` gets `q = 0.0577` (borderline / NOT significant at `0.05`)**, while `S5` clears cleanly at `q = 0.0030`. We report both figures transparently.

---

## 3. Candid Acknowledgment of Valid Audit Findings & Stage 7C Roadmap

We accept every valid code, attribution, and reporting defect identified by `claude-fable-5-2` without minimization:
1. **Multi-factor bundling (`S7B-1`, `S7B-2`, `S7B-4`, `S7B-5`):** Only **`S7B-6`** (and the null **`S7B-3`**) changed strictly one code path. `S7B-1` bundled sphere projection + `eff_mult` + `self_amp=0.55` + 12 substeps; `S7B-2` bundled SNR + Hill + value normalization; `S7B-4` had unmatched thrust/curiosity gains and string-branched control; `S7B-5`'s isolated control lacked passive decay and had `B/4` headroom. **Stage 7C fix:** Run clean `2×2` factorials (for `S7C-1` and `S7C-2`, plus default-regime tests), exact headroom/decay-matched controls (`S7C-5`), and `Ω = 0` same-branch control with sign-driven handedness (`S7C-4`).
2. **Dead code & report prose inaccuracies:** `I_field` is initialized, stamped, and serialized (making `_persisted_arrays_dict` **17** arrays rather than the **16** stated in `REPORT.md`), yet never read by `_nb_assemble_fields_d426` (`sm_info_*` params unused). `REPORT.md` also has hardcoded claim prose ("closing every d424 failure", "zero dead code") from `generate_report.py`, and `S7B-5`'s symmetric `scent_range_override = 0.35` (identical on both arms) was omitted from `PREREG_LOCK.json`'s `per_rung_overrides`. **Stage 7C fix:** Wire or delete `I_field`, remove unused fields, make report prose verdict-conditional, and list every per-rung world override in `PREREG_LOCK.json`.
3. **S7B-3 / S7B-4 task & sensor hardening for Stage 7C:** Widen corridors or allow peak-ray `∇_ego I_t` in wall contact with forgetting (`S ← λS + zzᵀ`) for `S7C-3`; evaluate per-tick thermo ledger violations across `α ∈ {0.18, 0.35, 0.60, 1.00}`; generate distinct maze topologies per seed instead of rotating/mirroring a single layout per rung; move landmarks off goal coordinates in `S7C-2`.

---

## 4. Stage 7B Darkfield Observatory (`127.0.0.1:18425`) Verification Receipts

Built strictly read-only atop the locked `d426` engine (`d426_observatory.py`, `d426_server.py`, `web/{index.html, observatory.css, petri.js, app.js}`, `test_d426_server_security.py`):
- **Lock & Hygiene:** `PREREG_LOCK.json` `10/10 ALL MATCH` before & after; **`0` bare `assert`s** and **`0` forbidden imports** across all 10 `.py` files in `d426`.
- **Hardened Local Security (`127.0.0.1:18425`):** **`7/7` Fable 5.2 security controls PASS** (rejects `0.0.0.0`, rejects forbidden ports `18419..18424`, bad `Host` -> `403`, streaming `> 8 MiB` -> `413`, pre-swap `NaN`/`Infinity`/`1e999` -> `400`, safe snapshot framing, malformed `Origin: http://[` -> `403`/WS `1008`, binary WS -> `1003` & `ws_max_size` -> `1009`, strict `64`-wall cap).
- **Stage 7B Showcase Replay:** `artifacts/d426_stage7b_replay.jsonl` (`7,451,655 B` `< 8 MiB`), **`120/120` frames valid** against read-only `d414` `ObservatoryAdapter` (`144` nodes).
- **Functional & Visual Verification (`1440×900` Headless Chrome CDP):** All **7 Stage 7B presets** and all **7 Wave-12 ablation dropdowns** verified (`0` wall crossings, `0` Lyapunov violations, `sm_logdet_err < 1e-10`), live `Relocate Goal` and `R3 Kill & Restart (Bytes)` (`276,921 B`, `0.0` round-trip error) verified, **`0` console errors, `0` page errors, `0` WebGL errors (`glErr=0`), `scrollOverflowX=0`, `scrollOverflowY=0`, `rowOverflows=[0, 0, 0, 0]`**, preview saved to `/Users/parzival/.gemini/antigravity/brain/dd0aceef-5284-4719-b3b6-f9bce135a51d/scratch/d426_observatory_preview.png`, and port `18425` cleanly torn down after verification.
