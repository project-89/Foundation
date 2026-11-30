# Stage 8 (`d428_grand_labyrinth_gauntlet`) — Post-Audit Report Addendum

**Study Status:** `overall_pass = false` (**`4/6`** primary confirmatory contrasts confirmed under Holm-Bonferroni `m = 6, alpha = 0.05`: `GL3`, `GL4`, `GL5`, `GL6` **CONFIRMED**; `GL1`, `GL2` **NOT_CONFIRMED**; **100%** of deterministic physical/mathematical invariants, `py == pyO` bit-exact parity, and **`12/12`** `PREREG_LOCK.json` SHA-256 hashes **PASS**).

---

## 1. Git & Preregistration Provenance Receipt

| Milestone | Receipt |
|---|---|
| Canonical Base Branch | `main @ acf248140` |
| Study Branch & Worktree | `exp/d428-grand-labyrinth-gauntlet` (`/Users/parzival/workspace/oneirocom/project89/wt-d428-grand-labyrinth`) |
| Pre-Fresh Preregistration Lock Commit | `2a3d6dd0e677aed584d2ea3aa1ea9c039fa14442` (`2a3d6dd0e`) |
| `PREREG_LOCK.json` Timestamp & SHA-256 | `2026-11-30T10:50:27Z`, SHA-256 `8e0986ddca0c2b6f1eb66a7b8349c39f92d527e01b656d4f9f6227312086333f` |
| `fresh_files_present_at_lock` | `[]` (strictly empty before any fresh seed ran) |
| Post-Fresh & Post-Audit Lock Verification | **`12/12 ALL MATCH`** (8 locked code files + 4 locked dev/baseline artifacts untouched) |
| Fresh `n = 20` Parity (`python3 == python3 -O`) | Seed `42811`: `identical = true`, `pooled_vs_parity_seed0_exact = true`, SHA-256 `b283c5635396b17c...` |
| Locked `generate_report.py` Line-252 Bug | Locked `generate_report.py` built & verified `audit_extract.json` (`12/12 ALL MATCH`) before hitting `AttributeError: 'list' object has no attribute 'items'` on `d426_sc.items()` (line 252). Left **100% unmodified** to preserve lock immutability; `REPORT.md` was rendered read-only by unlocked `render_report_postlock.py`. |

---

## 2. Independent Zero-Truncation Adversarial Audit Receipt

- **Auditor Model:** `claude-opus-4-6[1m]` (`1,000,000`-token context window, `--tools "" --permission-mode plan --max-turns 1 --output-format json`).
- **Quota Fallback Disclosure:** `claude-fable-5-2` hit its HTTP 429 quota limit (`resets Dec 2 at 5am`). Per explicit directive, the independent audit was executed on `claude-opus-4-6[1m]` and labeled honestly throughout.
- **Zero-Compaction Verification:** An initial audit attempt on the 200k-context `claude-opus-4-6` variant triggered Claude Code's automatic context compaction (`242,751 > 200,000` tokens) and hallucinated rung labels/p-values; that run was caught immediately upon inspection and superseded by the single-turn `claude-opus-4-6[1m]` run (`219,429 / 1,000,000` tokens = `21.9%` of window, `num_turns = 1`, `0%` compaction, `0%` truncation across all 13 verbatim files totaling `537,272` source bytes).
- **Archived Artifacts:**
  - Verbatim review: `reviews/opus46_r1_review.md` (`20,540` chars, `7,199` output tokens)
  - Raw CLI JSON receipt: `/Users/parzival/.gemini/antigravity/brain/dd0aceef-5284-4719-b3b6-f9bce135a51d/scratch/d428_opus46_audit.json`
  - Read-only diagnostic script & receipts: `reviews/run_opus46_diagnostics.py` -> `reviews/opus46_r1_diagnostics.json`
- **Audit Verdict:** **`MINOR_REVISIONS_ADDENDUM_ONLY`** (`1` CRITICAL interpretive finding `C1`, `3` MAJOR design/power findings `M2, M4, M6`, `5` MINOR findings `M1, M3, M5, M7, M8`, `3` NOTEs `N1–N3`).

---

## 3. Point-by-Point Honest Response & Read-Only Quantitative Receipts

All diagnostics below were executed strictly read-only (`reviews/opus46_r1_diagnostics.json`) without modifying any file in `PREREG_LOCK.json`.

### `C1` (CRITICAL — Accepted & Quantitatively Confirmed): `GL3` (`10x10`) `Intact` vs `Wiped` (`S3`)
- **Critique:** While `GL3` (`Intact` vs `DeadReckon`) confirmed strongly (`+1.0353`, `13/6/1`, `p_adj = 9.766e-4`), secondary `S3` (`Intact` vs `Wiped`) was `NOT_CONFIRMED` (`+0.1003`, `11/2/7`, `p = 0.5226`), implying the `52D` SLAM benefit on `10x10` is predominantly online intra-life drift correction rather than inter-life spatial-map reuse.
- **Read-Only Diagnostic Receipt (`D3`):** Stratifying the 20 fresh `10x10` seeds by whether `Intact` discovered the Goal on Life 1:
  - **`Intact` discovered Goal on Life 1 (`n = 13` seeds):** `Intact - Wiped = +0.2892` (`286.3` vs `318.1` steps, exact Wilcoxon `p = 0.1465`, still non-significant!).
  - **`Intact` missed Goal on Life 1 (`n = 7` seeds):** `Intact - Wiped = -0.2503` (stale exposure/partial cuts from an unsuccessful Life 1 slightly slowed Life 2–3 re-exploration relative to a clean reset!).
- **Candid Conclusion:** We **fully accept `C1`**. On `10x10` (~78 walls), `d428`'s `52D` orthonormal zero-GPS SLAM yields a massive, unambiguous **intra-life drift-stabilization gain** (`S8`: `20/0/0`, `p = 1.907e-6`, cutting mean SLAM error from `1.146` to `0.130` and raising completion from `5.0%` to `57.5%`), whereas **inter-life cognitive-map transfer on `10x10` remains weak (`+0.100` overall; `+0.289` conditioned on Life-1 discovery)** and is an explicit target for future refinement.

### `M1` (MINOR — Directly Verified on Live Engine Kernel): Pixel-Exact `_nb_update_atlas_bonds` Doorway Audit
- **Critique:** `_audit_conductance_doorway_widths` in `d428_tasks.py` stamped walls via an analytic Gaussian proximity formula rather than executing the engine's live `_nb_update_atlas_bonds` whisker-cutting kernel.
- **Read-Only Diagnostic Receipt (`D6`):** Sweeping the engine's **actual** `_nb_update_atlas_bonds` kernel across all 100 cell centers of all 20 fresh `10x10` procedural mazes (`2,040` interior openings audited directly on `org.gx[0]` and `org.gy[0]`):
  - **`live_engine_n_pinched`: `0 / 2,040` (`0.00%`)** (vs unmodified `d426`'s `21.64%`),
  - **`live_engine_n_lt3_open`: `0 / 2,040` (`0.00%`)** (vs unmodified `d426`'s `66.33%`),
  - **`live_engine_min_open_cells`: `4`**, **`live_engine_mean_open_cells`: `4.1975`** (even cleaner than the analytic proxy's `3.4451`!).

### `M2`, `M3` (MAJOR/MINOR — Accepted): `GL1` (`rat_labyrinth_8x8` Habit Pruning) Underpowered
- **Critique:** `GL1` (`+0.3508`, `10/3/7`, `p_adj = 0.7058`) used a `250×` screening override (`wave_kappa_slow = 0.55`) and high-variance unweighted mean efficiency (`sd = 1.951`), leaving `n = 20` drastically underpowered.
- **Read-Only Diagnostic Receipt (`D1`):**
  - Observed `Cohen's d = 0.1798` -> estimated two-sided Wilcoxon power at `n = 20`: **`12.3%`** (`α = 0.05`) / **`3.2%`** (`α/6` Holm). Required `N` for 80% power: **`255`** (`α = 0.05`) / **`393`** (Holm).
  - Conditioned on seeds where both arms captured `>= 2` Phase-1 goals (`n = 15`): mean diff `+0.4959`; conditioned on both arms capturing in Phase-2 eval (`n = 15`): mean diff `+0.0445`.
- **Candid Conclusion:** Accepted — random `8x8` maze topology variance overwhelms the `W_seq` shared-pool habit-pruning advantage at `n = 20` in the `kappa_slow = 0.55` regime. `GL1` stands honestly as **`NOT_CONFIRMED`**.

### `M4` (MAJOR — Accepted with Portal Correlation Receipt): `GL2` (`causal_quest_8x8` Noisy Regime + Sym `R3`)
- **Critique:** Under severe regime noise (`σ = 0.52`, `dropout = 0.22`), `Coupled` vs `NoPortal_SymR3` was `NOT_CONFIRMED` (`+0.1559`, `9/2/9`, `p_adj = 0.7058`), while `S2` (`α = 0.18` vs `α = 1.00`, `20/0/0`) tests resonator filtering/thermodynamic falsification rather than portal coupling.
- **Read-Only Diagnostic Receipt (`D1`, `D2`):**
  - Observed `Cohen's d = 0.1834` -> power **`12.6%`** (`N = 245` / `377` Holm).
  - Discovery was NOT the bottleneck: **`95%` (`19/20`)** of both `Coupled` and `NoPortal` seeds discovered the Vault on Life 1 (`9/1/9` on those 19 seeds, mean diff `+0.1641`).
  - Within the `Coupled` arm, **`corr(portals_learned_count, post_r3_mean_score) = +0.5368`** (`corr(n_carved, score) = +0.2372`), demonstrating that portal formation correlates strongly with post-`R3` Vault score, while `NoPortal` was still able to rediscover `Switch A -> Door A -> Switch B -> Vault` via frontier curiosity within `420` steps on random `8x8` layouts. `GL2` stands honestly as **`NOT_CONFIRMED`**, while `S2` (`α = 0.18` vs `α = 1.00`) remains a clean **`20/0/0` (`p = 1.907e-6`)** dynamic falsification of the per-tick thermodynamic ledger (`0` vs `256` violations across `19/20` seeds).

### `M5` (MINOR — Addressed via Exact Interaction & Simple-Effect Tests): `GL4` `2x2` Factorial
- **Critique:** Unique cells visited is an exploration proxy, and the `+4.15` `SM × Chiral` interaction was not formally tested.
- **Read-Only Diagnostic Receipt (`D4`):**
  - `SM × Chiral (+0.55)` interaction: `+4.15` cells, exact Wilcoxon **`p = 0.1847`** (non-significant); mirror `SM × Chiral (-0.55)` interaction: `+2.75` cells, **`p = 0.4962`** (non-significant).
  - Simple effect `GradSM` at `Chiral = 0`: **`+7.05` cells, `p = 0.00748`** (independently significant even with zero Hall rotation!).
  - Simple effect `Chiral +0.55` at `SM = ON`: **`+6.50` cells, `p = 0.00970`**; at `SM = OFF`: `+2.35` cells (`p = 0.4105`).
  - Main effects remain cleanly confirmed and mirror-symmetric: `GradSM = +9.125` (`18/0/2`, `p_adj = 2.384e-4`), `Chiral +0.55 = +4.425` (`14/0/6`, `q = 0.0144`), `Chiral -0.55 = +3.925` (`16/0/4`, `q = 0.0374`).

### `M6` (MAJOR — Accepted & Decomposed): `GL6` Full-Stack Integration vs Single-Factor `S7`
- **Critique:** `GL6` (`+0.7321`, `15/0/5`, `p_adj = 6.706e-3`) ablates 6 factors simultaneously, while strict single-factor `S7` (`SharedPool` vs `IsolatedHeadroomMatched`) was `NOT_CONFIRMED` (`p = 0.1362`).
- **Read-Only Diagnostic Receipt (`D5`):**
  - **`Intact - SingleFactor_IsoMatch` (pure cross-bank EP shared-pool capital, `S7`):** `+0.3332` (**`45.5%`** of total `GL6` gain, `12/1/7`, `p = 0.1362`, `NOT_CONFIRMED`).
  - **`SingleFactor_IsoMatch - Ablated_Null` (SLAM + SM + Chiral + portals + `W_seq` stack):** `+0.3990` (**`54.5%`** of total `GL6` gain, `p = 0.0289`).
- **Candid Conclusion:** `GL6` confirms integrated multi-subsystem survival under non-stationary bank shifts, dead-end toxins, and `R3` kill-and-restart, with its gain splitting `45.5% / 54.5%` between cross-bank EP capital competition (non-significant alone at `n = 20`) and the spatial-navigation stack.

### `M7`, `M8`, `N1–N3` (Provenance, Verdict Framing & Full LOO/Bootstrap Robustness Table)
- **`M8` Verdict Framing:** We explicitly emphasize that **`overall_pass` is `false`** under the preregistered 6/6 gate (`4/6` primary contrasts confirmed: `GL3`, `GL4`, `GL5`, `GL6`; `2/6` not confirmed: `GL1`, `GL2`).
- **`N2`/`N3` Full LOO & Bootstrap 95% CI Table (`D7`, `B = 20,000`, `n = 20` fresh seeds):**

| Rung | Mean Diff | SD | Cohen's `d` | Bootstrap 95% CI | LOO Mean Range | LOO Same Dir | Exact `p` | Holm `p_adj` | Verdict |
|---|---:|---:|---:|---:|---:|---|---:|---:|---|
| **GL1** | `+0.3508` | `1.9511` | `+0.1798` | `[-0.4910, +1.1893]` | `[+0.0956, +0.5818]` | YES | `0.3529` | `0.7058` | **NOT_CONFIRMED** |
| **GL2** | `+0.1559` | `0.8501` | `+0.1834` | `[-0.2072, +0.5177]` | `[+0.0706, +0.2640]` | YES | `0.4683` | `0.7058` | **NOT_CONFIRMED** |
| **GL3** | `+1.0353` | `0.9667` | `+1.0710` | `[+0.6199, +1.4414]` | `[+0.9776, +1.1489]` | YES | `2.441e-4` | `9.766e-4` | **CONFIRMED** |
| **GL4** | `+9.1250` | `7.3924` | `+1.2344` | `[+5.9250, +12.2250]` | `[+8.4211, +10.2105]` | YES | `4.768e-5` | `2.384e-4` | **CONFIRMED** |
| **GL5** | `+1.7058` | `1.0040` | `+1.6990` | `[+1.2756, +2.1190]` | `[+1.5880, +1.7945]` | YES | `1.907e-6` | `1.144e-5` | **CONFIRMED** |
| **GL6** | `+0.7321` | `0.9210` | `+0.7950` | `[+0.3490, +1.1243]` | `[+0.6192, +0.8318]` | YES | `2.235e-3` | `6.706e-3` | **CONFIRMED** |

- **`D8` Per-Tick Filtered (`α = 0.18`) Minimum Thermo Margin by Rung:** `GL1: +0.6583`, `GL2: +0.3448`, `GL3: +0.5610`, `GL4: +0.5463`, `GL5: +0.6256`, `GL6: +0.00425` nats (`0` violations across all filtered runs vs `256` violations across `19/20` seeds in unfiltered `α = 1.00`).

---

## 4. Pillar 2 Clean Grand Labyrinth Observatory (`18426`) Read-Only Readiness

Locked `d428_world.py` and `d428_engine.py` expose complete, verified read-only mounting interfaces so Pillar 2 can build and serve the Clean Grand Labyrinth Observatory (`18426`) without modifying any file in `PREREG_LOCK.json`:
- **World (`d428_world.py`):** `PRESET_METADATA` (all 6 procedural random-maze presets: `rat_labyrinth_8x8`, `causal_quest_8x8`, `grand_gauntlet_10x10`, `branching_deadend_8x8`, `tolman_rewiring_8x8`, `full_stack_survival_8x8`), `GrandLabyrinthWorld.get_narrator_state()`, `to_snapshot()`, `load_snapshot()`, `from_snapshot()`.
- **Organism (`d428_engine.py`):** `GrandLabyrinthOrganism.get_narrator_telemetry()`, `serialize_to_bytes()` / `from_bytes()` (exact `0.0` round-trip error across all 15 active arrays), `to_snapshot()` / `from_snapshot()`, and direct read-only access to `gx`, `gy`, `psi_slow`, `psi_fast`, `psi_eff`, `psi_cur`, `M_bank`, `mem_res`, `gamma_portal`, `chiral_p`, `last_sm_ray_gains`, and `compute_calibrated_thermo_ledger()`.

---

## 5. Stage 8 Clean Grand Labyrinth Observatory (`127.0.0.1:18426`) Verification Receipts

Built strictly **read-only** atop the locked `d428_grand_labyrinth_gauntlet` engine (`d428_observatory.py`, `d428_server.py`, `test_d428_server_security.py`, `web/{index.html, observatory.css, petri.js, app.js}`) and verified end-to-end without modifying any file in `PREREG_LOCK.json`:

| Verification Gate | Verified Receipt |
|---|---|
| `PREREG_LOCK.json` Immutability | **`12/12 ALL MATCH`** (before & after; `git diff 2a3d6dd0e` on all 12 locked files strictly empty) |
| Pure-Physics & Hygiene AST Audit | **`0` bare `assert`s** across all 13 `.py` files; **`0` forbidden AI/ML/pickle imports** |
| Hardened Local Security (`127.0.0.1:18426`) | **`7/7` Fable Controls PASS** (loopback-only `--host`, forbidden ports `18419..18425` rejected, bad `Host` -> `403`, streaming `> 8 MiB` -> `413`, pre-swap `NaN`/`Infinity`/`1e999` -> `400`, safe snapshot framing `{**frame, "type": "snapshot"}`, malformed `Origin: http://[` -> `403`/WS `1008`, binary WS -> `1003` & `ws_max_size` -> `1009`, strict `160`-wall cap for `10x10` mazes) |
| `d414` Replay Validation | `artifacts/d428_stage8_replay.jsonl` — **`120/120` frames valid** against read-only `d414` `ObservatoryAdapter` (`144` nodes), **`7,121,834` bytes (`6.79 MiB < 8 MiB`)**, live HTTP upload `200 OK` |
| `R3` Zero-Pickle Byte Restart | `/api/kill_restart_bytes` **`784,251` bytes** (`sha=c33437271d8a`), exact **`0.0` round-trip error**, all `88×88` learned wall scars preserved across rebirth |
| `New Maze` Wall-Geometry Diff | Live UI button verified: seed `42811` (`26251d2d3e557965`) → seed `892277` (`f4e3554a745de328`), `changed = true` |
| Procedural Presets Verified (UI + WS) | `rat_labyrinth_8x8` (`48w`), `grand_gauntlet_10x10` (`78w`), `causal_quest_8x8` (`49w`), `tolman_rewiring_8x8` (`49w`), `full_stack_survival_8x8` (`48w`), `branching_deadend_8x8` (`49w`) — `0` wall crossings, `0` Lyapunov violations, `SM logdet err < 1e-10` |
| Headless Chrome (`1440×900`) Clean Lab Mode | `Physics Inspector` **collapsed by default** (`aria-expanded="false"`), maze canvas **`894×712` (`62.08% ≥ 58%` viewport width)**, exactly **3 sidebar cards**, live plain-English narrator active, **`scrollOverflowX == 0`**, **`scrollOverflowY == 0`**, **`0` console / `0` page / `0` WebGL errors (`glErr == 0`)** |
| Headless Chrome (`1440×900`) Inspector Drawer | Toggled OPEN (`496×828` slide-over, `scrollOverflowX == 0`, `scrollOverflowY == 0`, `glErr == 0`) with all Wave-12/13 telemetry & single-factor ablation controls, then toggled CLOSED cleanly |
| Post-Test Server Cleanup | Test server terminated cleanly; `lsof -i :18426` verified **`PORT_18426_FREE`** |
| Verification Screenshots | `d428_observatory_preview.png` (Clean Lab) and `d428_observatory_inspector.png` (Physics Inspector) |
