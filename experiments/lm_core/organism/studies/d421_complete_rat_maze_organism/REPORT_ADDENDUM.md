# Stage 5B Audit Addendum & Errata: `d421_complete_rat_maze_organism`

> **Seal & Immutability Notice:** All `9/9` files locked in `PREREG_LOCK.json` (`e1b49b17f7bbf4e90a4f381397d5e5c3acdda779d49c5178066ac1651925a1be`, git-committed pre-fresh at `4f7b5a332` on `2026-11-29T09:16:01Z` with `fresh_files_present_at_lock = []`) and `results_d421.json` remain **bit-exact untouched**. This addendum documents the independent zero-truncation adversarial audit by `claude-fable-5-2` (`reviews/fable_r1_review.md`), exact read-only diagnostics (`reviews/fable_r1_diagnostics.json`), and mandatory errata / scope clarifications for `REPORT.md`.

## 1. Independent Adversarial Audit Verdict (`claude-fable-5-2`)

- **Model & Mode:** `claude-fable-5-2` (`--tools ""`, zero file/shell access, zero-truncation `363,510`-byte / `355.0 KB` bundle containing 100% of locked source files, `PREREG_LOCK.json`, `REPORT.md`, and receipts).
- **Verdict:** **`PASS_WITH_NOTES` (`0` BLOCKING findings)**.
- **Accounting:** `89,568` output tokens (`85,134` thinking tokens), exact API cost `\$6.5705`, `is_error = False`.
- **Clean Structural Boundaries Confirmed:**
  - **Zero-(x,y)-GPS Position:** Clean — every `observe()` channel uses strictly relative geometry within local sensor range and wall occlusion; organism never reads `step`, `viability`, or `last_outcome`. *(Clarification: `landmarks[8:16]` carries local oriented bearing phase `exp(i(hd - grain_ang))` within `0.30` of a landmark, so "Zero-GPS" strictly means zero `(x, y)` world position.)*
  - **Tunnel-Proof Wall Integrity:** Clean — every movement leg is tested against wall centerlines and any detected crossing cancels the step (`0` crossings across `261,982` unique ticks and `266,115` movement legs).
  - **Sanitized Consequences:** Clean — only `{"outcome_shock", "starved"}` pass to the organism.
  - **Zero Oracle on Intact Arms:** Clean — `set_pose_oracle_control` is invoked solely in the `S5` `PoseReset_DeadReckon` control arm.
- **Sealed Preregistered Verdict Stands:** **`PARTIAL (4/6 CONFIRMED)`** (`C1`, `C2`, `C4`, `C5` CONFIRMED; `C3`, `C6` NOT_CONFIRMED).

---

## 2. Mandatory Errata & Scope Calibrations (Fable Minor Notes `N1–N7`)

1. **`N1` (`C2` — Critical Scope Erratum on Surprise Gate):**
   - `REPORT.md` §1 describes `C2` as exercising the pure-ODE `ConfidenceSurpriseGate` recurrence with zero heuristic masks. Fable 5.2 correctly caught that:
     - `surprise_gate_step_failure` / `surprise_gate_step_success` were called only inside `verify_all_pillar_invariants`, while `surp_leak` and `surp_thresh` were unused at runtime.
     - The live tick loop instead invoked `_nb_apply_surprise_gate_patch`, which accumulates `s += 0.9 * mis * max(c, 0.65 * M)` against `max(0.45, c)` (opening in `1` tick at `c = 0.5` and `2` ticks at `c = 0.9` — the opposite protection ordering of `ConfidenceSurpriseGate.lean`'s rare-vs-established property!) and, upon opening, applies a local Gaussian erase mask (`r = 0.28`) to `M_bank`, stamps local exposure, and zeroes `W_seq`.
     - Continuous `mem_res` (`StrikeDepression`) genuinely runs in both arms, but resets over the inter-life rest window.
   - **Honest Narrowed Interpretation of `C2`:** `C2` (`+2.6456 ± 2.7288`, `12/6/2`, Holm `0.005127`; `S3` `+1.20` lives faster rediscovery, `11/8/1`, BH `q = 0.00293`) genuinely proves that **threshold-triggered local memory extinction + `W_seq` clearing** beats a stubborn non-extinguishing map under hidden opposite-corner goal relocation in a 23-wall `6×6` rat labyrinth — it must **NOT** be cited as an empirical runtime confirmation of `ConfidenceSurpriseGate.lean` or a pure-ODE mask-free extinction mechanism. *(Direct lesson enforced in Stage 6 `d422`: every pillar invariant must call the exact live runtime function!)*
2. **`N2` (`S5` Duration-Matched Pure In-Trial Drift Verification):**
   - Because `Intact_WSeq` captures goals earlier (`676.85` mean steps) than `PoseReset_DeadReckon` (`759.40`), we computed the duration-matched clean comparison **`PoseReset_DeadReckon` (`759.40` steps, `0.29847` RMS err) vs `NoWSeq` (`756.75` steps, `0.14404` RMS err)**:
     - **`S5_clean = +0.15444 ± 0.06428`, `20/0/0` UNANIMOUS, exact DP Wilcoxon `p = 1.907e-6` (`2 / 1,048,576`)** (`2.07×` lower pure in-trial odometry drift under identical episode duration!).
3. **`N3` (Exact Per-Rung Interior Wall Counts):**
   - `REPORT.md` §1 hardcoded `"23-25"` interior walls. Actual per-rung interior wall counts across all `20` fresh seeds (`25 - n_braid`) are: **`C1 = 21`**, **`C2 = 23`**, **`C3 = 22`** (each of 2 balanced mazes), **`C4 = 25`**, **`C6 = 21`** (range **`21–25`** for `6×6` rat labyrinths; `33` in `grand_rat_maze_7x7`).
4. **`N4` (Effective Capital Budget Total):**
   - Because `4` coupling blocks each receive `B/3 = 0.24`, the true total squared-coupling ceiling is **`0.96`** (`4 × 0.24`), matching the observed `Intact` maxima (`0.944` in `C1`, `0.875` mean / `0.960` max in `C6`), not `0.72`.
5. **`N5` (Chiral Ring Autonomous Drive):**
   - `min_chiral_current = 0.81986` is the autonomous first-tick value of the 8-node Stuart-Landau ring recursion; with `I_chiral >= 0.50`, `cpg_drive` saturates at `1.0` for intact arms (leaving a `±12%` curiosity modulation), whereas `FrozenPacemaker` (`I_chiral = 0.0`) operates as a `12%`-thrust passive baseline.
6. **`N6` (Pillars Inert During `d421` Runs):**
   - Every `d421` task sets `n_sheets = 1`, so `ContextGain`, `CenteredReading`, and the bell phase row were **not exercised** by `C1–C6`; `FeedforwardScreen` slots were exercised only in `C5 SlotOnly` (`4.0` slots; `0.0` in intact); and the asymptotic Bessel branch (`κ > 18`) was never reached (`max_ep_kappa <= 14.05`). Those pillars are NOT claimed as newly validated by `d421`.
7. **`N7` (Docstring / Initialization Scope):**
   - `_nb_apply_surprise_gate_patch` docstring cites `0.13 / BOTH / 0.24` where code uses `0.14 / EITHER / 0.28`; `body_C(0) = 0` strictly describes the motor-hidden coupling block.

---

## 3. Idle-Floor & Specificity Receipts (`reviews/fable_r1_diagnostics.json`)

- **`C1` (`Intact_ByteRestart` vs `0.0` idle floor):** Mean Life-3 score **`+6.599 ± 4.302`** (`1.90` goals, `7.60` nutrients, `0.70` toxins), **`19/0/1`**, exact DP Wilcoxon **`p = 3.815e-6` (`4 / 1,048,576`)**. *(Note: byte restart coincides with start-cell respawn `±0.03, ±0.20 rad`, so `C1` verifies serialization persistence, not arbitrary-pose relocalization.)*
- **`C2` (`Intact` vs `NoSurprise`):** `Intact = +4.816` (`2.40` post-reloc goals) vs `NoSurprise = +2.171` (`1.10` goals); `12/6/2`, Holm `0.005127`.
- **`C4` (`Intact_WSeq` vs `NoWSeq`):** `Intact = +2.797` (`1.60` goals) vs `NoWSeq = +1.168` (`0.75` goals); `13/2/5`, Holm `0.041611` *(weakest of the 4 passes; directedness vs symmetrized/shuffled `W_seq` remains to be tested)*.
- **`C5` (`Intact_FactorTriad` vs `0.50` chance directly):** Mean held-out zero-shot accuracy **`77.92%`** (`+27.92%` above `50%` chance), **`18/0/2`**, exact DP Wilcoxon **`p = 4.196e-5` (`44 / 1,048,576`)**; beats `SlotOnly` (`54.2%`, `74.2%` train) by `+23.75%` (`17/1/2`, Holm `0.006218`), `EP_Off` (`52.9%`, `17/1/2`), and `BellsZero` (`19.6%`, `19/1/0`, BH `q = 1.14e-5`).

### Per-Seed Primary Contrasts (`n = 20`, Fresh Seeds `42111..42130`)

| Seed | `C1` | `C2` | `C3` | `C4` | `C5` | `C6` |
|---:|---:|---:|---:|---:|---:|---:|
| `42111` | `+13.927` | `+3.437` | `+0.950` | `+5.955` | `+0.250` | `+3.850` |
| `42112` | `+2.979` | `+5.658` | `-1.199` | `+1.842` | `+0.333` | `+4.300` |
| `42113` | `-1.750` | `+3.963` | `-0.896` | `+3.249` | `+0.167` | `-0.550` |
| `42114` | `+5.299` | `+0.000` | `-4.600` | `+3.857` | `+0.250` | `+3.150` |
| `42115` | `+4.376` | `+4.132` | `-1.250` | `+5.489` | `-0.333` | `-9.550` |
| `42116` | `+8.221` | `+0.000` | `-1.363` | `+1.589` | `+0.500` | `+1.700` |
| `42117` | `-0.777` | `+0.000` | `-0.650` | `-0.415` | `+0.583` | `-1.950` |
| `42118` | `+3.911` | `+3.972` | `+0.550` | `-2.647` | `+0.083` | `+5.050` |
| `42119` | `+3.250` | `+6.180` | `+0.225` | `+1.416` | `+0.250` | `-18.150` |
| `42120` | `+6.263` | `+0.000` | `-0.450` | `-0.129` | `+0.167` | `+9.900` |
| `42121` | `+6.469` | `+3.904` | `+0.000` | `+2.008` | `+0.500` | `+2.250` |
| `42122` | `+5.605` | `+0.000` | `+2.255` | `+2.201` | `+0.333` | `-9.600` |
| `42123` | `-1.450` | `+3.340` | `-1.400` | `+0.000` | `+0.500` | `+6.300` |
| `42124` | `+2.522` | `+5.741` | `+1.196` | `+5.537` | `+0.083` | `+3.600` |
| `42125` | `-0.275` | `+5.643` | `+0.350` | `-2.548` | `+0.167` | `-6.350` |
| `42126` | `+11.613` | `+4.324` | `-0.450` | `+0.000` | `+0.000` | `+1.950` |
| `42127` | `-2.578` | `+0.000` | `-1.900` | `+4.660` | `+0.583` | `-12.900` |
| `42128` | `-0.700` | `+6.178` | `+0.000` | `+2.976` | `+0.167` | `+0.350` |
| `42129` | `+5.350` | `-2.178` | `+1.500` | `+0.056` | `+0.417` | `-1.900` |
| `42130` | `-1.732` | `-1.381` | `-0.080` | `-2.531` | `-0.250` | `+3.050` |

---

## 4. Root-Cause Diagnosis of `C3` and `C6` (`NOT_CONFIRMED`)

- **Why `C3` (`SNRCuriosity`, `-0.3613`, `7/2/11`, Holm `0.923`) Failed:** In a blind Kruskal tree with no clean fork separating the turbulent decoy from the goal route, `noise_var` was stamped only after entering turbulence, and the lag-1 estimator fired false alarms on normal corridor reversals; `BareCuriosity`'s stronger raw drive actually collected more nutrients (`2.50` vs `1.80`).
- **Why `C6` (`CapitalBudget`, `-0.2750`, `11/0/9`, Holm `0.923`) Failed:** While `BudgetRule` physically conserved squared coupling capital **`14.4×`** (`0.875` vs `12.577`, `S8 = +11.701`, **`19/0/1`, BH `q = 1.14e-5`**), per-bank budgets do not compete across banks, readout saturation (`v/(0.008+v)`) occurs far below the cap, and `NoBudget`'s own `14.44` clip prevented overflow — while simultaneous triple disruption + 10-tick toxin re-arm produced `SD = 7.49`.

---

## 5. Interactive Darkfield Rat-Maze Observatory (`d421_server.py`, Port `18422`)

Built and verified strictly outside `PREREG_LOCK.json` (`9/9` hashes untouched):
- **`11,468`-particle WebGL2 Darkfield Rat-Maze** (`6×6` 21–25-wall & `7×7` 33-wall Kruskal labyrinths) with `56×56` `"Inside Head"` overlay, 6-band Phase Bells, Surprise Gate meter, live 8-node Chiral Ring phase wheel, `W_seq` corridor waypoint diamond, Capital Budget gauge, live **`Kill & Restart (Bytes)`** (`R3` byte receipt), **`Relocate Goal`**, **`Flip Polarity`**, **`New Trial (Keep Map)`**, and 144-node 3D Coupled-Oscillator Brain.
- **Verification:** `7/7` Fable 5.2 security controls PASS (`test_d421_server_security.py`), `120/120` `d414` replay valid, headless Chrome `1440×900` visual inspection (`0` console/page/WebGL errors, `0` layout overflow).
