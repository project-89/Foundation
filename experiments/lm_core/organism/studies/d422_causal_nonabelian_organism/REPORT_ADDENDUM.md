# Stage 6 Audit Addendum & Honest Scope Calibrations: `d422_causal_nonabelian_organism`

> **Seal & Immutability Notice:** All `10/10` files locked in `PREREG_LOCK.json` (`05dab5fd866ba36f8ee9d03036e84efe4a4c804a4acdb3b1f1f9f37fa8581a15`, git-committed pre-fresh at `e8108051a` on `2026-11-29T10:27:52Z` with `fresh_files_present_at_lock = []`) and `results_d422.json` remain **bit-exact untouched**. This addendum archives the independent zero-truncation adversarial audit by `claude-fable-5-2` (`reviews/fable_r1_review.md`), exact read-only diagnostics (`reviews/fable_r1_diagnostics.json`), and disciplined claim boundaries for every rung (`ST1–ST5`).

## 1. Independent Adversarial Audit Verdict (`claude-fable-5-2`)

- **Model & Mode:** `claude-fable-5-2` (`--tools ""`, zero file/shell access, zero-truncation `415,923`-byte / `406.2 KB` bundle including 100% of locked source files, `PREREG_LOCK.json`, `REPORT.md`, and compact 20-seed contrasts/invariants).
- **Verdict:** **`PASS_WITH_NOTES` (`0` BLOCKING findings against the sealed verdict)**.
- **Accounting:** `99,456` output tokens (`95,025` thinking tokens), exact API cost `\$7.4627`, `is_error = False`.
- **Independent Verification Confirmed by Fable 5.2:**
  - **Every statistic recomputed by hand matches:** exact DP Wilcoxon counts (`ST1`: `102,034`; `ST2`: `1,502`; `ST4`: `2,082`; `ST3a/ST3b/ST5`: `2`; `S3/S4/S8`: `338/10/4`; `S2`: `60/128`; DP unit check `74/512`), all 6 Holm-Bonferroni adjusted p-values, all 7 BH q-values, all 5 sign-test patterns, and means/t-CIs match `REPORT.md` verbatim.
  - **Zero `(x, y)` GPS position leak, zero tunneling loophole, clean sanitized consequences, sealed goal chamber (motion + line of sight), shared world seeds across paired arms.**
  - **Sealed Preregistered Verdict Stands:** **`PARTIAL / FAIL (5/6 CONFIRMED, overall_pass = false)`** (`ST2`, `ST3a`, `ST3b`, `ST4`, `ST5` CONFIRMED; `ST1` NOT_CONFIRMED at two-sided Holm `p = 0.0973`).

---

## 2. Read-Only Mechanistic Dissections Requested by Fable (`reviews/fable_r1_diagnostics.json`)

### A. `ST4` (`7×7` 33-Wall Grand Rat Maze) — Pre- vs Post-Relocation Goals Breakdown
| Arm | Pre-Reloc Goals (Lives 2–3, mean / total of 40) | Post-Reloc Goals (Lives 4–5, mean / total of 40) | Total Goals (Lives 2–5, mean) | Net Score (`lives24_score`, covers Lives 2–5) |
|---|---:|---:|---:|---:|
| `Intact_FullStack_ByteRestart` | `0.35` (`7/40`) | `1.10` (`22/40`) | `1.45` | **`+3.814`** |
| `Wiped_BlankSlate` | `0.35` (`7/40`) | `1.25` (`25/40`) | `1.60` | `+0.977` |
| `NoSubgoalNoSurprise` | `0.25` (`5/40`) | `0.95` (`19/40`) | `1.20` | `+3.526` |

- **Honest Interpretation (Fable Notes 1–3):** `ST4`'s confirmed `+2.8367` (`15/0/5`, Holm `0.0043`) win over `Wiped` reflects **byte-restored `R3` learned color-bank valences (toxin avoidance + nutrient mastery) and 33-wall map persistence beating a blank slate**, NOT extra goal captures or causal-subgoal dominance (`S5` vs `NoSubgoalNoSurprise` was null at `+0.288`, `9/0/11`, `p = 0.674`; relocation moved the goal to an open corner; `lives24_score` spans Lives 2–5 and `life4_reloc_goal` spans Lives 4–5; `R3` is an in-process rebuild verifying 3 of 19 arrays with `exposure` and `bank_is_periodic` transient).

### B. `ST5` (64-Byte Phase-Coded `MOUTH → EAR` Transfer Across `60` Unseen Twin `6×6` Mazes)
| Naive Listener Arm | Mean Score (3 mazes) | Nutrients (mean / total of 60) | **Toxins (mean / total of 60)** | Keys (mean / total) | Goals (mean / total) |
|---|---:|---:|---:|---:|---:|
| `Naive_VeteranBroadcast` | **`+4.980`** | `9.55` (`191`) | **`0.20` (`4`)** | `1.35` (`27`) | `0.45` (`9`) |
| `Naive_Silent` | `+0.368` | `10.00` (`200`) | `8.90` (`178`) | `2.05` (`41`) | `0.95` (`19`) |
| `Naive_ScrambledBroadcast` | `-3.574` | `6.15` (`123`) | `10.45` (`209`) | `0.90` (`18`) | `0.25` (`5`) |

- **Honest Interpretation (Fable Notes 4–6):**
  1. Even with unbiased Haar-uniform `U(0, 2π)` phase scrambling, randomizing phases against a fixed `Re`/`Im` decoding frame turns true broadcasts into false sign-inverted cues (`-3.574`, `3.94` below `Silent`). Therefore, **cite `S8` (`Naive_VeteranBroadcast − Naive_Silent = +4.6122 ± 2.5228`, `19/0/1`, `p = 3.815e-6`, BH `q = 1.335e-5`)** as the clean unbiased transfer effect, NOT `+8.55` vs `Scrambled`.
  2. The breakdown above reveals the exact transfer mechanism: the 64-byte 4-channel phase-coded wave **slashes unseen-maze toxin hits `44.5×` (`178 → 4` across 60 unseen mazes!)** via shared fixed channel-to-bank valence encoding (zero matrix copying, though it exports `tanh`-squashed per-bank summary readouts over a shared channel convention). It does **not** raise key/goal counts above `Silent` (`9` vs `19` goals), because learned toxin avoidance steers the naive listener conservatively away from toxin-guarded corridors.
  3. `S7` (`veteran_sever_abs_diff == 0.0`) holds by construction because `mouth_broadcast()` is a pure read-only emission with zero feedback into the Veteran (`ear_wave = 0`).

### C. `ST2` (Endogenous `BellTransport` `ρ = 2.0` Periodic Patch Foraging, `600`-Tick Eval)
| Arm | Mean Eval Harvests | Mean Premature Visits | Harvest Efficiency | Net Score |
|---|---:|---:|---:|---:|
| `Intact_TimeCells_Rho2` | `8.15` | **`2.60`** | **`80.5%`** | **`+5.436`** |
| `NoTimeCells_StaticMemory` | `10.10` | `8.85` (`3.4×` higher!) | `54.8%` | `+3.170` |
| `SingleTimescale_1Band` | `3.65` (`2.23×` lower!) | `0.50` | `90.1%` | `+2.693` |

- **Honest Scope Notes (Fable Notes 10–12):** Patch detection (`bank_is_periodic`) is genuinely endogenous (zero harness mode flag), though the engine embeds reasonable structural priors (shock window `(-0.32, -0.05)` bracketing `-0.22` premature cost, 2-patch curiosity decay, octave-ladder periods `34/102`, `n_sheets=1`). `NoTimeCells` drops premature penalties and uses curiosity `0.14` vs `0.04`; `SingleTimescale_1Band` also shares weights/bias across patches and differs in feature competition and LR scaling, so `S3` (`+2.74`, `16/0/4`, `q = 5.64e-4`) reflects the multi-band per-patch architecture bundle rather than timescale count alone.

---

## 3. Additional Scope Calibrations (Fable Notes `7–9`, `13–16`)

- **`ST3a` & `ST3b` (Fable Notes 7–9):** Both `20/0/0` passes are clean algebraic demonstrations of non-Abelian `SU(2)` sufficiency (`100%` vs `U(1)` `50%`, `±0.0002`) and two-regime active probing (`0/160` Clear vs `160/160` Masked detours, `+0.215` over best fixed policy). Because `q_hat` takes binary values `0` (Masked) and `~1` (Clear) and `w_z` is untrained, `ST3b` verifies two-regime uncertainty-gated probing rather than a continuous `q_hat` phase boundary; as disclosed in `REPORT.md` §1, `_maybe_step_portal_labyrinth` uses hardcoded birth-frame Y-fork corridor waypoints (`0.53, 0.535, 0.75, 0.83, ±0.30`) and `begin_new_portal_trial` resets per-trial portal state identically across all arms.
- **Why `ST1` (`Key→Door→Goal`) Was `NOT_CONFIRMED` & Organ 1 Status:** No Stage 6 contrast confirmed necessity of the causal bridge `C_causal` (`ST1` `+1.12 ± 2.97`, `13/0/7`, two-sided `p = 0.0973`; `S2` null `p = 0.469`; `S5` null `+0.29`, `p = 0.674`). Key reasons identified by Fable: `Myopic` still reached the Key in `2.50/3` lives via frontier curiosity + `W_seq`, init RNG diverged at tick 1 because `n_sheets` differed (`2` vs `1`), and `Intact` logged Key approach transitions to `sheet 1` while `sheet 0` was active when the door was locked. Closing `ST1` cleanly in a follow-up stage requires paired `n_sheets = 2` init RNG, gating `W_seq` transitions on the active pre-key sheet, and placing the Key off the default curiosity corridor.
- **Cross-Cutting Transparency (Fable Notes 13–16):** `REPORT.md` §4's heading `"Idle-Floor Proof > 0.0"` applies to **all 6 Intact arms** (every Intact arm scores strictly `> 0.0`: `+4.86, +5.44, +0.97, +0.77, +3.81, +4.98`), while two control arms (`Abelian U(1) = -0.227`, `Scrambled = -3.574`) are negative; `door_open` is a global sensory boolean, landmark orientation carries absolute heading within range (matching `REPORT.md` §1, overriding the older world docstring), `W_pol`/`w_time` gradcheck cosines check directional sign, and `overall_pass = false` (`5/6` CONFIRMED) remains the headline sealed outcome.

---

## 4. Interactive Stage 6 Darkfield Strategic Labyrinth Observatory (`d422_server.py`, Port `18423`)

Built and verified strictly outside `PREREG_LOCK.json` (`10/10` locked hashes untouched):
- **`12,240`-particle WebGL2 Darkfield Strategic Labyrinth** (`7×7` `33`-wall Grand Rat Gauntlet default + all 5 Stage 6 presets) with amber/red Locked Door vs emerald Open Door, cyan Key Switch diamond, dual-sheet `56×56` `"Inside Head"` overlay (`S0 LOCK` / `S1 OPEN`), 8-band `ρ = 2.0` Time-Cell equalizer, live `SU(2)` Bloch dial + `q̂` gauge, `64 B` `MOUTH`/`EAR` phasor dial (`Broadcast MOUTH`), 8-node Chiral Ring wheel, live `Kill & Restart (Bytes)` (`R3`), `Relocate Goal`, `Toggle Door`, and 7-region 144-node 3D Oscillator Brain.
- **Verification:** `7/7` Fable 5.2 security controls PASS (`test_d422_server_security.py`), `120/120` `d414` replay valid (`7.10 MiB`), headless Chrome `1440×900` visual inspection (`0` console/page/WebGL errors, `0` layout overflow).
