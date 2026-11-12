# 11.244 fixer's notes (2026-11-12)

Inputs: the builder's `d1244_confirm/` and the two reviews (`REVIEW_DRIVER.md`, `REVIEW_JUDGE.md`). Specification:
DESIGN 11.244 (D 28112-28236), `review_lever.md` section 6, and 11.233, 11.235, 11.237 and 11.215 for detail.

**What I touched.**
- The builder's folder, copied unchanged first to `build_1244/d1244_confirm_before_fix/` (`diff -r` was identical
  before any edit).
- Edits:
  - `d1244_confirm/run_1244.sh`
  - `d1244_confirm/judge_1244.py`
  - a pointer paragraph at the top of `d1244_confirm/BUILD_NOTES.md`
- Left unchanged: `check_write_keys.py` and `fcxp0ks_r128.json` (byte-identical, checked with `cmp`).
- The diffs are in `tests_fix/fix_driver.diff` and `tests_fix/fix_judge.diff`.
- Tests and stand-ins:
  - `build_1244/tests_fix/`
  - `build_1244/standin_fix/` (a copy of the reviewer's `standin_review`, which I did not modify, plus my own trees)

**What I did not do.**
- I edited no repository and ran no git command.
- I ran no organism and executed no driver run. The only driver executions were `bash -n`, `check` mode, and
  line-cut fragments run on synthetic files.
- I signalled no process. My fragment test started two short sleeping processes (one python, one bash), and both
  ended by themselves.
- I opened nothing under `d1235`. The driver's own seed check lists the top of `foundation-runs` and prunes `d1235`
  without entering it.
- One command was refused by a safety check: an `rm -f outs/*` on my own test outputs. I did not retry it. Instead I
  renamed that folder to `tests_fix/outs_discarded_first_attempt_wrong_tree_paths`, a first attempt that pointed at
  the wrong tree paths and is not used anywhere below.

**Which snapshot ran C64f: run-4d4a32cce.** I checked this myself:
- `d1215/arm.txt` reads "KS run-4d4a32cce … fcxp0ks_r128.json".
- Line 2 of `d1215/run_1215c.log` reads "arm KS (run-4d4a32cce, fcxp0ks_r128.json)".
- `run_1215c.sh` reads that `arm.txt`.

`d1213_law/run_probe.py` and `d1215_homeostasis/read_cert.py` are byte-identical across run-4d4a32cce, run-d8bfa76f1
and repository HEAD 3110f22a9 (sha256 335259a5df45…, 0dea87f36a04…).

## Every defect: applied or not, and why

### Driver (`run_1244.sh`)

| # | defect | done | how / why |
|---|---|---|---|
| M1 | A restart from another snapshot reuses old outputs, so the controls "hold" for code that never ran | **applied** | `d1244/snapshot.txt` is written once, right after L-C0 holds. A start from a different snapshot stops before stage 0. I changed the stop message to say "move d1244 aside first (out of foundation-runs, whose run names the seed check reads)". **The reviewers missed this:** once the batch has started, a d1244 moved elsewhere inside `foundation-runs` makes stage 0 find `A32b_1301…` and stop with "SEEDS USED". |
| M2 | A crashed or partly scored guard Gate is recorded as the "do not adopt" verdict | **applied** | The guard now needs 20 scored rung lines (`R[1-5]: [01]/1 seeds pass`) before it reads 20 passes. Otherwise it stops as "a set-up fault, no verdict" and writes no `guard.txt`. The message adds "to score again, remove d1244/gate_l_score.txt". A partial score file would otherwise be skipped on every restart. |
| S3 | Missing tools are found only after about 35 h | **applied, extended** | The start-of-run block checks every file the reviewer listed. It also checks `judge_1214.py`, `judge_c6k.py`, `read_cert.py` (both snapshots), `decision_d385.json`, `run_d381.sh` and both copies of `fcxp0ks_r128.json`, plus C64f's 24 run, law and certificate files. It runs in `check` mode too, since it only reads. |
| S4 | A restart while the old runs are still alive launches duplicates | **applied, pattern tightened** | I used `pgrep -f "^$PY .*\.py .*$D/"` in place of the reviewer's `"\.py .*$D/"`. Every process the driver launches starts with `$PY` (`nice` execs it). The anchor keeps the check from matching a shell wrapper whose argument text mentions d1244 (the known pgrep-on-shells trap). The check is skipped in `check` mode. **Tested:** a live `python sleeper.py …/d1244/…` stops it; a `bash -c "… run_probe.py …/d1244/…"` does not. |
| S5 | A run whose JSON exists without its later outputs is skipped, and the failure shows only after the batch | **applied** | Before the batch, every existing A/B JSON needs law, certificate and pickle, and every existing K JSON needs pg and probe. Otherwise the driver stops and says which files to delete by hand. `run_probe.py` writes the JSON before the law file and the certificate (I checked lines 275, 301, 310, 333 and 335). |
| S6 | The smoke check reports a missing file as a failed control | **applied** | The six probe smokes need JSON, law, trace and pickle. KS_b and KS_l need JSON, probe, pg and pickle. Each stops with "did not finish (see …log)". `same_run.py` reads `trace.npz` and `law.json`. |
| S7 | `cd … \|\| exit 1` stops without a "stops" line | **applied** | All three places. |
| S8 | A crashed replay or key-step pass is reported as "L-C3 does not hold" | **applied** | The driver checks `plain.json`, `hooked.json` (key_step writes it; checked in `key_step.py` 216-220), both `steps.npz` and `compare.json` before `judge_1244.py lc3`. |
| S9 | The similar part has no cost check, and its `wait` holds up L-C3 and "done" | **applied in part** | Moved to a new stage 8, after L-C3 holds and before the final completeness checks. It can no longer delay any control or input of the lines. **Not applied:** a cost criterion. No measurement of the similar part's cost exists. I searched for `*_similar_*.json` with `find` to depth 4 in `foundation-runs`, pruning d1235, `run-*`, `trace-*` and `build_1244`, and found none. I did not invent a rule. The default stays the builder's `SIMILAR=1`. See CHOICE 1. |
| S10 | L-C1D does not reach the checkpoint or certificate code | **applied, placed earlier** | `cmp` of `d1213_law/run_probe.py` and `d1215_homeostasis/read_cert.py` against run-4d4a32cce. I put it in the static start-of-run block rather than after L-C1D, so a difference stops the driver in seconds (and in `check` mode) instead of after the 1.6 h S64 smokes. This is a stop that 11.244 does not list; see CHOICE 4. |
| S11 | The launch comment has the wrong path | **applied** | `nohup bash run-<commit>/experiments/lm_core/organism/studies/d1244_confirm/run_1244.sh run-<commit> > d1244/run_1244.log 2>&1 &`, run from `foundation-runs`. |
| S12 (optional) | Check L-C5 on the guard's records before the batch | **applied** | Python reads all 8 lever Gate records (life and controls, 101-104) and requires `config.write_keys == "none"`. A missing or unreadable record also stops the driver, as a set-up fault. I used JSON rather than `grep` so that spacing cannot matter. |

### Judge (`judge_1244.py`)

| # | defect | done | how / why |
|---|---|---|---|
| M1 | Up to 18 verdicts are printed before "MALFORMED" | **applied** | `judge()` runs under `contextlib.redirect_stdout`, and any `Exception` gives status 2 with nothing printed. The traceback goes to stderr. This also fixes S3. The docstring is updated. |
| M2 | A missing judging tool is recorded as FAILS with exit 0 | **applied, extended** | `needed()` now includes `judge_c6s.py`, `judge_pg.py`, `judge_c6k.py` (imported by judge_c6s) and `decision_d385.json` (read by judge_c6k at import), so a missing tool is status 1. `run_tool()` raises Malformed on a traceback or on any status other than 0 or 1. Both tools return only 0 or 1 (checked in `judge_pg.py:37` and `judge_c6s.py:58`). |
| S1 | Run identity is not checked | **applied** | New `identity()`, run before any other read. Runs of A, B and C64f: law, run and certificate must record (seed, depth, budget, noise path 0, last checkpoint = budget) equal to the name's. K runs: (seed, K 32, 512, noise 0). Every Gate record, the similar records included: (name, part, seed). Outside `--dry` a mismatch is malformed (status 2). Under `--dry` (stand-ins only) mismatches are printed and recorded, not fatal. The real C64f files pass. |
| S2 | When L-C4 fails, the record still says `controls_hold: true` | **applied** | Adds `lc4_holds`. `controls_hold` is false when L-C4 fails. SUMMARY says "controls hold except L-C4". The lines are still read, as the builder read 11.244. **The ruling is open** (CHOICE 2). |
| S3 | Uncaught errors exit 1 | **subsumed by M1** | |
| S4 | A failing control exits 0 | **applied** | Now `return 3`. The templates `judge_1233.py` and `judge_1235.py` both exit non-zero when a control fails. 3 is used so it does not collide with 1 (missing) or 2 (malformed). This reverses the builder's CHOICE 7 (see CHOICE 3). |
| S5 | `--dry` writes the record file | **applied** | `--dry` writes `judge_lines_dry.json`. |
| S6 | The smoke L-C5 leaves out SL_old, S_old and S64_old | **applied** | Records are checked on all eight. `judge_c6s` still runs on this snapshot's five only. |
| S7 | `rungs()` takes another arm's block, lets a repeated seed block override the first, and reads `k/n` | **applied** | `rungs(path, name)`: malformed on another arm's name, a repeated seed block, a repeated rung, a rung line before any block, or a count over other than one seed. `rung_count` also requires the blocks to be exactly the expected seeds. |
| S8 | No provenance in the record | **applied, extended** | `inputs`: the d1244, c64f, k6 and studies paths, the identity mismatches, and sha256 of `judge_1244.py`, the four tools and all 24 C64f run, law and certificate files. The law prefixes match the reviewer's (e2f84d7c6fde…). |
| S9 | The driver records a Gate crash as the guard failing | = driver M2 | |

**Refused outright: none.** Every MUST and SHOULD checked out against the specification and the templates. I
departed from the reviewers' exact text in four places: the S4 pattern, the S10 placement, the extra S3 and S8
files, and the M1 message. The reasons are in the tables above.

**Not changed, noted.** The judge's default `STUDIES = HERE/..` follows a symlink's `..`. In the builder's stand-in
snapshot `snapcheck`, where `d1244_confirm` is a symlink, it resolves to `build_1244` and the import of `judge_1214`
fails. In a real git-archive snapshot `d1244_confirm` is a real folder, so this does not happen. Test on stand-ins
with `D1244_STUDIES` set.

## Tests re-run, with their outputs

All of these ran niced, with one thread and `python3 -B`. Outputs are in `build_1244/tests_fix/`.

1. **Static checks** (`static_out.txt`):
   - `bash -n run_1244.sh`: OK, bash 3.2.57.
   - `py_compile` of `judge_1244.py` and `check_write_keys.py`: OK.
2. **`check` mode** on `build_1244/snapcheck` (which links to the fixed folder):
   - Printed SEEDS UNUSED, L-C0 HOLDS, the four configurations, and "workers now 6".
   - Took 1.3 s. Afterwards `d1244` does not exist.
3. **Start-of-run checks** (`preflight_out.txt`), on two broken stand-in snapshots in `tests_fix/`:
   - Without `judge_pg.py`, the driver stops: "…/d1215_k32/judge_pg.py is missing: stops".
   - With a changed `read_cert.py`, it stops: "d1215_homeostasis/read_cert.py differs from the snapshot that ran
     C64f …: stops".
4. **Driver fragments** (`frag_test.sh` → `frag_test_out_short.txt`). Each fragment is cut from the driver by line
   number and run on synthetic files under the scratchpad. All 29 cases behaved as intended:
   - **M1:**
     - no record: passes, and the record is written.
     - same snapshot: passes.
     - other snapshot: stops.
     - an existing record is never overwritten.
   - **S4:**
     - none alive: passes.
     - a live python process with a d1244 path: stops and lists its PID.
     - the same in `check` mode: passes.
     - a shell-only match: passes.
   - **M2:**
     - the real `gate_ks_score.txt` renamed to FCXP0KSL: passes.
     - R3 failing on 102: "does not hold", and `guard.txt` reads DOES NOT HOLD.
     - three seeds scored, no score file, or an empty score file: stops as "a set-up fault, no verdict", with no
       `guard.txt` written.
   - **S12:**
     - all records hold `none`: passes.
     - one record without it: stops.
     - one record missing: stops.
   - **S5:**
     - nothing yet, or complete: passes.
     - B64l without its certificate: stops.
     - CKb without pg: stops.
   - **S6:** all present passes; a missing trace, law or pg file each stops with "did not finish".
   - **S8:** all present passes; a missing hooked or B steps file stops.
   - **S7:** stops with a "stops" line.
5. **Judge, before against after**, on 62 cases (`run_cases.sh`, `cases.txt` → `cases_out_aa.txt`,
   `cases_out_ab.txt`, `before_after_compare.txt`).
   - **Setup:** each case ran the builder's judge and the fixed judge on the same stand-in tree, through
     `noident.py`, a test wrapper that turns `identity()` off. It is needed because stand-ins are other runs under
     11.244's names.
   - **Harness check:** my "before" runs reproduce the reviewer's saved outputs byte for byte on all 51 cases where
     the reviewer saved stdout alone. The four malformed cases differ only by the traceback the reviewer captured
     into the same file.
   - **52 of 62:** stdout byte-identical before and after. That includes every line variant at its failing and
     boundary values.
   - **47 records:** equal apart from the new `inputs` and `lc4_holds` fields.
   - **The intended changes:**
     - The 7 control-failure cases (`v_ctl_lc1d`, `v_lc3_hooks`, `v_lc3_write`, `v_lc5_asbuilt`, `v_lc5_gate`,
       `v_lc5_lever`, `v_c64f_wk`): exit 0 → 3, with the same text.
     - The 3 late-malformed cases (`v_malformed_score`, `v_malformed_gatelife`, `v_malformed_kjson`): 16/17/18
       verdicts printed → 0 verdicts, still status 2.
     - `v_malformed_cfgtype`: exit 1 → 2.
     - `v_dup_seed_block` and `v_wrong_arm_score`: read silently → status 2.
     - `nojpg` (no `judge_pg.py`): C-PG FAILS with exit 0 → status 1, "missing".
     - `jpg_status2` (a tool that exits 2): exit 0 → status 2.
     - `v_lc4_*_6of8`: SUMMARY reads "controls hold except L-C4", and the record has `controls_hold` false and
       `lc4_holds` false.
     - Both `--dry` cases write `judge_lines_dry.json` and no `judge_lines.json`.
6. **Identity, with the check on** (`make_idtree.py`, `ident_out.txt`):
   - **`id_ok`:** allhold with only the identity fields rewritten in copies. The fixed judge holds on every line,
     exits 0, and its stdout equals the pre-fix judge's.
   - **The eight one-change variants all give status 2 and no verdict:**
     - A32b_1308 holds 1307's files.
     - A run at 512.
     - B on noise path 2.
     - A K run at K = 8.
     - A Gate life holding another seed's record.
     - An as-built Gate record named as the lever.
     - A rung "2/2".
     - A fifth seed's block in the guard score.
   - **`id_wrong_seed --dry`:** prints the IDENTITY line, reads the lines, exits 0, and writes
     `judge_lines_dry.json`.
7. **Smoke mode** (`make_smoke.py`, `run_smoke.sh` → `smoke_out.txt`):
   - `sf_ok` HOLDS.
   - Four new variants pass under the old judge and FAIL now, as intended:
     - SL_old without write_keys.
     - S_old with write_keys "all".
     - S64_old with write_keys.
     - S64_old missing.
   - The reviewer's seven variants give the same verdicts before and after.
8. **lc3 mode** (`lc3_out.txt`): unchanged. HOLDS on allhold and base; FAILS with status 1 on `v_lc3_write` and
   `v_lc3_hooks`.

## Open CHOICES for the lead (rule before the judge is committed)

1. **The similar part.** The default is `SIMILAR=1`, and it now runs last, after L-C3.
   - 11.244 says "if its cost allows"; `review_lever` 6.1 says "under 10 min a seed". No cost has been measured.
   - Life costs about 221 s a seed (review 6.5). The similar part trains A, then S, then evaluates, so I expect it to
     be cheaper than life, but that is an inference.
   - Run it, set `SIMILAR=0`, or name a criterion.
2. **L-C4 fails: are the other lines read?**
   - 11.244 says both "A control fails … Nothing is judged" and, for L-C4 alone, "A-WEAR and A-ACCEPT are reported
     as 'not testable'".
   - The judge reads L-C4's own clause: the other lines are read, and the record says `controls_hold: false` and
     `lc4_holds: false`.
   - Confirm this, and state it in the record.
3. **Exit status of a failing control: now 3.** The builder chose 0 (its CHOICE 7). The templates exit non-zero.
4. **Stops beyond the preregistration.** Each can only stop the run; none can let a failing line pass:
   - `run_probe.py` and `read_cert.py` byte-identical to run-4d4a32cce (driver S10).
   - L-C5 on the guard's records before the batch (S12).
   - The builder's gate_ks equality in L-C0 (its CHOICE 2).
5. **The repair procedure.** After any repair, a new snapshot needs an empty `d1244`. The old one is moved out of
   `foundation-runs`. This is "repair and run again" read literally. A control that fails late (L-C3, after about
   35 h) then costs the whole batch. The alternative is a deliberate, recorded hand edit of `snapshot.txt`, which the
   lead would have to justify.
6. **`--dry` tolerates identity mismatches** (for stand-ins only). Is that acceptable?
7. The builder's other CHOICES are unchanged: F3's strictness, seed 105 for S64, births = carved_events, and so on.

## What still cannot be verified without running an organism (residual risks, most serious first)

1. **None of the dynamics has run.**
   - The smokes, and whether L-C1, L-C1D, L-C1L and L-C1b hold on the real snapshot.
   - Clause F of `check_write_keys.py` on a real organism.
   - The lever on the Gate: the guard will be its first run ever.
   - The lever in the K world.
   - `key_step.py` and `key_wear.py` at 64 back on a lever organism, and `replay.py compare` on these runs.
   - Timings.
2. **Whether the switch is live in the Gate and K worlds.** No 11.244 control tests this: L-C1b and L-C3 test only
   the probe world, and L-C5 and S12 check records only. A dead switch there would let C-PG, C-OUT and the Gate lines
   hold vacuously. Code reading says it is live, since all three paths use the same `Organism._write`. A passive
   comparison of the couplings in KS_b and KS_l, after unpickling, would test it, but it is not preregistered and I
   did not add it.
3. **The real snapshot.**
   - `check` mode ran only on stand-ins. The lead must run `bash …/run_1244.sh run-<commit> check` on the real
     snapshot.
   - The new snapshot's `judge_pg.py`, `judge_c6s.py`, `judge_c6k.py` and `judge_1214.py` are assumed equal to
     today's. The judge now records their sha256.
4. **Real output formats are unseen.** These were never read; the judge was tested only on stand-ins built from
   other runs:
   - the FCXP0KSL Gate records
   - the lever's K-world JSON
   - `steps.npz` at 64 back
   - the similar records

   The identity checks assume `name`, `part`, `seed`, `K`, `depth`, `per_combo` and `noise_tag` as recorded today
   (checked in `run_probe.py` and `gate_ks`).
5. **The shared worker cap.** A second driver launching at the same time, such as a pacemaker test after the bridge,
   can push the shared cap to 9.
6. **Disk.** It is 97% full, with 29 GiB free. The run needs under 1 GB.
7. **The process check.** It does not see an orphaned Gate pool child whose parent has died. It stops, safely, on any
   unrelated python process whose arguments contain `…/d1244/`.
8. **The similar part's cost is unmeasured.** It now runs last and cannot delay any control.
