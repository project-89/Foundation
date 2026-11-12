# 11.244 build notes (builder worker, 2026-11-11/12)

> **Fixed after two independent reviews (2026-11-12): see `build_1244/FIX_NOTES.md`.** The builder's files as
> reviewed are kept in `build_1244/d1244_confirm_before_fix/`. Superseded below: CHOICE 7 (a failing control now
> exits 3), CHOICE 14/15 (the similar part now runs last, after L-C3), the "lead must verify" item on runs whose JSON
> exists without their later outputs (the driver now stops at launch), and the stated exit statuses (a missing judging
> tool is "missing", status 1; any unreadable input is status 2 with no verdict printed).

Specification: DESIGN 11.244 (D 28112-28237), section 6 of `studies/d1243_reviews/review_lever.md`, and 11.233,
11.235, 11.237, 11.215 for detail. Where they differ, 11.244 rules (part A on 1301-1308, both arms; "7 of 8").
Nothing here ran organism dynamics. No repository was edited and no git command that writes was run.

## Files

| file | what it does |
|---|---|
| `run_1244.sh` | The driver. Stage 0: unused-seed check. Stage 1: L-C0. Stage 2: L-C2 (`check_write_keys.py`). Stage 3: eight short runs, then L-C1, L-C1D, L-C1L, L-C1b (`d1233_keylever/same_run.py`, unchanged) and `judge_1244.py smoke`. Stage 4: the launch guard, which is the lever on the Gate (101-104) and needs R1-R5 on 20 of 20. Stage 5: the batch. Part B (8 runs) goes first, then part A (16 runs, interleaved by seed), then part C (8 runs), then the fresh Gate for both arms, then the similar part. Then completeness checks. Stage 6: `key_wear.py` on the 24 organisms of A and B. Stage 7: L-C3, which is `key_step.py` on A32l_1301 and B64l_1301 plus `replay.py plain`/`compare` on A32l_1301, then `judge_1244.py lc3`. Then a last completeness check and `11.244 done`. It keeps the bridge's conventions: env exports, `mine()`/`slot()` (cap 8, the Gate counts 2, replays count 1), `say`, `quiet`, `probe`, `kworld`, `gate_cj`, `gate`. It stops at the first failing control with a line containing "stops", skips any output that already exists and prints no accuracy. `check` mode runs stages 0 and 1, prints the configurations and writes nothing. |
| `judge_1244.py` | `smoke DIR`: checks the short runs (exit 0 iff `SMOKE HOLDS`). `lc3 DIR`: the L-C3 control (exit 0 iff `L-C3 HOLDS`). `lines DIR [C64F_DIR] [K6_DIR] [--dry]`: controls first, then every line of 11.244's table with asked / found / verdict, then the described quantities. It writes `DIR/judge_lines.json`. Exit status: 1 if a file is missing, 2 if a file is malformed, otherwise 0, whatever the verdicts. It reuses `law`, `acc`, `share`, `wear`, `last_line` (copied unchanged from judge_1233/1235), `judge_1214.valid`, judge_1233's H-BOUND formula, judge_1235's rung count and Gate audit, and runs `judge_c6s.py` and `judge_pg.py` unchanged as subprocesses. A traceback from either tool is treated as a malformed input (status 2), not as a failed line. |
| `check_write_keys.py` | L-C2. Clauses A-E are d1233's, unchanged (verified by diff: only `flush=True` and the last label "L-C2" differ). New clause F: on identical states one tuning call gives the same key rows under both settings. **F runs organism dynamics** (4 learning presentations and one `_tune` window on each of two organisms, a few seconds), so the driver runs it under `slot`. I did not run it. |
| `fcxp0ks_r128.json` | Byte-identical copy of `d1215/fcxp0ks_r128.json` (sha256 66fa00c9…27d3, the same as d1233's copy). |

Which snapshot ran C64f: **run-4d4a32cce**. Sources: `d1215/arm.txt` ("KS run-4d4a32cce … fcxp0ks_r128.json") and
`d1215/run_1215c.log` line 2 ("arm KS (run-4d4a32cce, fcxp0ks_r128.json)"). This is also the ladder's snapshot, so
S_old and S64_old both come from it.

Outputs, all under `foundation-runs/d1244`:

- `runs32/A32{b,l}_<s>.*` and `runs64/B64l_<s>.*`
- `runs_k32/CK{b,l}_<s>.*`
- `smoke/`: the short runs and the control verdict files `seeds.txt lc0.txt lc2.txt lc1.txt lc1d.txt lc1l.txt lc1b.txt smoke.txt guard.txt`
- Gate folders: `gate_l` (lever, 101-104), `gate_lf` (lever, 1801-1808), `gate_bf` (as built, 1801-1808) and `gate_sim_b`/`gate_sim_l`, each with `<folder>_score.txt` and `<folder>.log`
- `wear/W_<run>.json`
- `ks/` (L-C3 files and `lc3.txt`)
- `judge_lines.json`

## CHOICES for the lead to rule on

1. **Gate names and folders.** The lever's Gate configuration is named `FCXP0KSL`, so its files are `FCXP0KSL_R64_W64_<part>_<seed>.json`. Folders: `gate_l` (guard), `gate_lf`, `gate_bf`, `gate_sim_b`, `gate_sim_l`. A score file is written only when `run_experiments.py` returns 0, through a `.part` file and `mv`. A crashed Gate therefore leaves no score and runs again on restart. The bridge always wrote the score file.
2. **L-C0 has one assertion more than 11.244.** The as-built Gate configuration built now must equal the `config` recorded in `d1215/gate_ks/FCXP0KS_R64_W64_life_101.json`, which is the Gate that earned 20 of 20. It also asserts `registers` 128 and the answer bound on the probe configuration (redundant with byte identity). Both pass today in `check` mode.
3. **The seed check.** It is done by file name, not content: `-name '*_130[1-8][._]*' -o '*_170[1-4][._]*' -o '*_180[1-8][._]*'` over `foundation-runs`. Excluded from the search: `d1235`, the snapshots `run-*`, this run's `d1244` and the builder's `build_1244`. For 1301-1308 the only names allowed are `C64f_130N.*`, `W_C64f_130N.json` and `P_C64f_130N.json` (d1215/runs64_ks and d1225/k6). Any other hit stops the driver. Today there are no hits.
4. **L-C2 clause F design.** A fresh pair of organisms (seed 105, tag 0). Each takes 4 `learn_from_reward` presentations of cue 0 with the write forced to "all", from stream `[1244, 2]`. Then F1 checks they are identical (C, state, bells, key_weight, filing arrays and counters, last competition). Then each gets back its own setting and takes one `_tune(0)` call. F2: identical after the call, every key row in particular. **F3: the call must change at least one key entry. A vacuous pass counts as a FAIL and stops the driver.** The alternative is to report a vacuous result and pass it.
5. **Smoke details.** S64_old and S64_new use seed 105, because 11.244 names no seed for L-C1D. No smoke carries the certificate (11.233's smokes did not either). KS_b and KS_l use K = 8, 8 per combination, seed 105, as in the bridge. The content of `judge_1244.py smoke` is mine: records, `judge_c6s` on all five short runs, the traced probe plus `race_k32` on KS_b and KS_l, and the answer column ≤ 2 on SL_new and KS_l.
6. **L-C3.** `replay.py plain` and `compare` run on A32l_1301 only, as the reviewer proposed; 11.244 does not require the hook control. The driver checks L-C3 through a third judge mode, `lc3`, so that a failure stops the driver with a "stops" line. `lines` recomputes it.
7. **What the judge does when a control fails.** If any control except L-C4 fails (outside `--dry`), the judge prints "the lines are not read", writes `judge_lines.json` with `lines_read: false` and exits 0. That follows "non-zero only for missing or malformed files". The alternative is a distinct non-zero status.
8. **L-C4.** It can only be judged after the batch, so it never stops the driver. If it fails, A-WEAR and A-ACCEPT are reported `NOT TESTABLE` and every other line is still read. I read 11.244's specific clause as overriding its general "no line is read".
9. **Runs without qualifying homes.** A run with no filler home of ≥ 2,000 hearings counts as not meeting A-WEAR/B-WEAR (judge_1233 does the same). It also counts as not meeting L-C4's rate clause.
10. **A-LEARN and B-LEARN** are computed as the mean of per-seed paired differences, with no epsilon. This equals the difference of means, since all eight seeds are required. **H-BOUND** reads every checkpoint up to the end (24…256, or 48/96/120), the certificate's `bound.holds`, and `answer_gain_cut > 0` at the end checkpoint.
11. **PHYSICS-ALL** is `judge_c6s` on the lever runs of A, B and C plus the Gate audit (judge_1235's adaptation of `judge_c6s.audit_gate` to another file name) on the lever's 12 Gate lives (101-104 and 1801-1808). The similar records are not audited.
12. **D-GATE-FRESH** counts R1-R5 passes from the score files. A seed without all five rung lines is treated as malformed (exit 2), not as a failure.
13. **Described quantities.**
    - "The spread late in a run" is each run's last checkpoint minus the one before it, plus each arm's sd over the 8 seeds. A within-seed sd is impossible with one run per arm per seed.
    - Births are counted as `carved_events`, and judge_1233's sum is printed beside it (see Findings).
    - r·n is the median of r·n_eff over filler homes with ≥ 2,000 hearings, the reviewer's `recheck.py` definition.
    - C64f's wear tables are read from `d1225/k6`, made by the byte-identical `key_wear.py` with MIN_WINS 50, rather than recomputed.
    - Part C's "curve" is the training reward share by quarter, from `train_curve`.
    - The similar part gets per-seed values and means only. The reviewer's 0.10 flag is not implemented as a verdict.
14. **The similar part runs by default** (`SIMILAR=0` skips it): both arms on 101-104 and 1801-1808, last in the batch. If it is missing the driver logs that and continues.
15. **Order.** B first, then A interleaved by seed (A32b_s, A32l_s), then C interleaved, then gate_bf, gate_lf, then similar. Wear tables run only after the whole batch, and L-C3 after the wear tables.
16. **`D1244_STUDIES` environment override** of the studies folder in the judge, for testing outside the snapshot.

## How I tested

- `bash -n run_1244.sh` passes. Both Python files pass `py_compile`. No shellcheck or pyflakes is installed.
- **Driver `check` mode** ran against a stand-in snapshot, `build_1244/snapcheck`, whose studies folders are symlinks to the repo's plus `d1244_confirm` linked to this folder. The seed check printed SEEDS UNUSED. L-C0 held, the gate_ks config equality included. The workers count was 8, because the bridge is running. Nothing was written.
- **The seed-check pipeline** ran on a synthetic tree in the scratchpad. It caught `A32b_1301.json`, `…_life_1801.json`, `CKl_1701.json.pg.json` and a non-canonical `C64f_1301_copy.json`. It allowed C64f's own files and pruned d1235, run-*, d1244 and build_1244.
- **L-C0 assertions** were run on four failing cases, each giving its assertion message: an extra key in the lever, `write_keys` in as built, the Gate lever differing, and the Gate as built differing from gate_ks.
- **Judge on stand-ins** (`build_1244/standin`). It is built by symlinks from saved runs (`tests/make_standin.py`):
  - A32b = L32 t0-2 / HZ32 t3
  - A32l = KL32 (two reused)
  - B64l = C64f itself
  - CKb = CKl = PG_K32_1401-1404
  - the Gate taken from d1215/gate_ks, cycled for the 1801-1808 names; the two fresh score files are composed from gate_ks_score.txt's blocks
  - ks taken from d1233/ks
  - smoke/lc1, lc1b, lc2 taken from d1233/smoke

  Output: `standin/judge_lines_dry.txt`, `standin/judge_lines.json`, `standin/smoke/smoke.txt`. Every line computes. On stand-ins:
  - B-WEAR and B-ACCEPT FAIL, as they must on as-built organisms.
  - The judge's numbers reproduce the record:
    - lever r·n 1.257 to 1.290 (the reviewer)
    - C64f's share over 96-120, 0.0261 to 0.0508 (the reviewer's 0.026 to 0.051)
    - the as-built 32-back L-C4 numbers (0.034-0.077)
    - PG 3 of 4, with 1402 at 0.618
    - the K-C3 counts of 11.237
  - Smoke mode FAILS on KS_l (no write_keys, as it must).
- **Branch tests** on synthetic variants (`tests/variants.py`, scratchpad only, never a record):

  | variant | result |
  |---|---|
  | file missing | exit 1 |
  | checkpoint missing | exit 2 |
  | all controls hold | lines read, exit 0 |
  | guard fails | lines not read, exit 0 |
  | L-C4 fails | NOT TESTABLE |
  | R5 fails on two lever seeds | D-GATE-FRESH FAILS (6 < 7) |
  | an as-built key-step pass as B64l_1301 | L-C3 FAILS, 5,609 changes at writes |
  | KS_l with write_keys written in | SMOKE HOLDS |
  | synthetic similar records | described block |

- **Clause F of `check_write_keys.py`** was tested only on a fake organism (`tests/stub_cwk.py`). It holds when `_tune` ignores the setting, fails F2 when `_tune` reads it, and fails F3 when `_tune` changes nothing. I checked by grep that every attribute it uses exists in `organism.py`/`body.py`/`filing.py`, and that `substrate.run` with no rng uses `body.rng`, which is the same in both organisms.

## Not tested (cannot be without running an organism)

- Clause F on the real organism: whether 4 presentations plus one `_tune` light a register (F3), and whether anything raises.
- Every run, the smokes, same_run, the Gate with `write_keys` (never run before), the K world with the lever (never run before), key_wear and key_step at 64 back on a lever organism, and `replay.py compare` on these runs.
- Whether L-C1, L-C1D and L-C1L hold on the new snapshot.

## Estimated schedule (8 workers)

- **Before the batch, about 2 h.** S64_old and S64_new are the critical path. One 64-back evaluation takes about 1.5 h (a C64f checkpoint takes 4,900-5,600 s), so each S64 smoke is about 1.6 h even at 2 per combination. The 4-back smokes take about 5 min. The guard takes about 12 min.
- **The batch, about 33-35 h**, from a greedy simulation:
  - A: 16 runs × 9.4-10.0 h (L32 took 33,662 s; to 256 within KL32/HZ32_t4 about 35,900 s)
  - B: 8 × 10.6-11.1 h (C64f 10.4-10.9 h, plus 1-2%)
  - C: 8 × 3.06-3.25 h
  - the Gates in minutes
- **Then wear (seconds) and L-C3, about 0.7-1 h.** key_step at 64 back is about 2× the 20 min at 32 back.
- **Total about 36-38 h wall, about 265-280 core-hours.** 11.244 says about 35 h and 270 core-hours; the difference is the S64 smokes and the tail.

## The lead must verify by hand

- The snapshot holds `studies/d1244_confirm/` (these 4 files), `d1225_replay`, `d1233_keylever`, `d1213_law`, `d1215_k32`, `d1215_homeostasis`, `d388_vocab`, `d385_fcx_claims`, `d381_xpsr_claims` and `d326_context_scale`. The driver checks only some of them.
- Run `mkdir -p d1244` before `nohup … > d1244/run_1244.log`. Start the power guard beside it. Commit the judge before the driver starts.
- Run `bash run_1244.sh run-<commit> check` on the real snapshot first.
- If a run's JSON exists but its certificate or measures do not, the driver stops and a restart skips that run. Delete its files by hand, as with the templates.
- The SIMILAR default (CHOICE 14). Whether F3's strictness is wanted (CHOICE 4).

## Findings while building (described only; no verdict is affected)

- **judge_1233's "births" counts every birth twice.** It sums born_novelty, born_open, born_race and born_recruit, and `born_open` is counted at every birth beside `born_<path>`. On KL32_105_t3, `born_open` = `carved_events` = 69 = born_race + born_novelty + born_recruit, and judge_1233 printed 138. 11.237's described births (138-172 against 122-182) and the reviewer's repetition of them are doubled. HZ32_105_t4 shows 63 slots in use with 61 births. I did not look further.
- **Incident (rule breach, reported plainly).** While looking for a Gate score file with a failing rung, I ran `grep -rl … /Users/parzival/workspace/foundation-runs/d12*/ --include='*score*.txt' | grep -v d1235`. The glob included d1235, so grep traversed that folder and opened any `*score*.txt` files in it. It printed nothing: no file anywhere matched "seeds pass -> fails", and nothing from d1235 reached me. All later searches pruned d1235 explicitly.
