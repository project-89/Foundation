# Review of the 11.244 driver (`build_1244/d1244_confirm/run_1244.sh`)

Independent reviewer of the driver, 2026-11-12. Read line by line against DESIGN 11.244 (D 28112-28237),
`d1243_reviews/review_lever.md` section 6, and the templates (run_1235.sh, run_1233.sh, run_1215s.sh `lad()`,
run_1215c.sh `run64()`, run_pg.sh `pg()`). Nothing under `foundation-runs/d1235` was opened or listed. No organism was
run, no repository was edited and no git command was used. Line numbers refer to `run_1244.sh` as it stands now.

## What I ran and checked

- `bash -n run_1244.sh` passes. `/bin/bash` here is 3.2.57. I tested `local x=$7` with JSON containing spaces, and
  `${seeds//,/ }`, under 3.2. Both work.
- **Check mode**, run on the builder's stand-in snapshot (`bash run_1244.sh build_1244/snapcheck check`, niced). It
  runs only `find`, `cmp`, `python -c` and `pgrep`, so no organism runs. Output: SEEDS UNUSED, L-C0 HOLDS, the four
  configurations, and "workers now 8" (the bridge is running). It wrote nothing, and it took 1.3 s.
- **Diffs against the templates.**
  - `probe()` is byte-identical to run_1233.sh 28-39 and run_1235.sh 26-37.
  - `kworld()` and `gate_cj()` are byte-identical to run_1235.sh.
  - The environment exports, `PY`, `mine()`, `slot()`, `say()` and `quiet()` are byte-identical to run_1235.sh.
  - `gate()` has two changes, and both are sound. First, it takes its arguments (NAME, CONFIG, SEEDS, FOLDER, PARTS)
    where the template hard-coded them. Second, it writes the score file only when `run_experiments.py` returns 0, via
    `.part` then `mv`. On restart, `run_experiments.py` re-runs only the missing jobs. Its records are written
    atomically (`.tmp` then `os.replace`), so a crashed Gate resumes safely.
- **Run arguments**, set against the template for the same kind of run:
  - A matches `lad()`: `s 8 32 out 256 "{X}" 24,48,96,160` with `PROBE_FINAL_PKL` and `PROBE_CERT=1`, from
    d388_vocab, with no noise_tag (path 0).
  - B matches `run64()`: `s 8 64 out 120 "{X}" 48,96` with pickle and certificate, path 0.
  - C matches `pg()`: `s 32 out 512 "{X}"` from d385_fcx_claims, then race_k32, with no certificate.
  - The smokes match the bridge's: seed 105, 4 back, 6 per combination; K world at K = 8, 8 per combination.
  - S64 runs at 2 per combination with no checkpoint or certificate. That is acceptable as a code-identity check;
    see SHOULD 10.
- **Snapshots.**
  - C64f ran from **run-4d4a32cce**. Sources: `d1215/arm.txt` ("KS run-4d4a32cce …") and `d1215/run_1215c.log`
    line 2 ("arm KS (run-4d4a32cce, fcxp0ks_r128.json)").
  - 11.233 ran from run-d8bfa76f1 (`d1233/run_1233.log` line 1).
  - Both folders exist, with `d388_vocab` and `d1213_law`.
  - These files are byte-identical between run-4d4a32cce, run-d8bfa76f1 and repo HEAD 3110f22a9:
    `d1213_law/run_probe.py`, `read_cert.py`, `history_world.py`, `history_world_vocab.py`, `gate.py`,
    `run_experiments.py`, `body.py` and `filing.py`. Only `organism.py` differs, which is expected.
  - These files are identical between d8bfa76f1 and HEAD: `d1225_replay/{replay,key_step,key_wear}.py`,
    `d1215_k32/*` and `same_run.py`.
- **The lever reaches the organism in all three worlds.**
  - `gate.make_organism` passes the configuration as `Organism(**config)`, and `write_keys` is a constructor
    argument that is checked to be "all" or "none".
  - The probe, the K-world probe (`extra`) and `run_experiments.py` (configuration, then `gate.run_part`, then
    `make_organism`) all pass the configuration through.
  - `_write` (organism.py 4013) drops the sensory part under "none". L-C0's assertions, together with the added
    equality to `d1215/gate_ks`'s recorded configuration, are correct.
- **Worker cap.**
  - `probe` and `kworld` wait until `mine` < 8, then add 1. The Gate waits until `mine` < 7, then adds 2. Replay and
    key_step wait until `mine` < 8, then add 1.
  - Each python process is exec'd right after a `cd`, so the 30 s and 20 s sleeps are far longer than the time a
    launch takes to appear in `pgrep`.
  - The Gate's pool children are spawned (`mp.get_context("spawn")`). They do not match the patterns, so the Gate
    counts as exactly 2.
  - Some processes are not counted, as in the templates: L-C2's clause F (runs dynamics for a few seconds, after
    `slot`), race_k32 (passive), key_wear, same_run and the judges.
- **Launch guard.** The guard's count, `R[1-5]: 1/1 seeds pass -> PASSES` = 20, matches the format of
  `gate_ks_score.txt` (20 lines on 101-104).
- **Outputs.**
  - Output names cannot collide: smoke and control files, runs32, runs64, runs_k32, the five Gate folders, wear, and
    ks. Replay and key_step share the prefix `ks/A32l_1301` but write different suffixes.
  - The final completeness checks cover every file in `judge_1244.needed()` except two. C64f's files are reused and
    not checked by the driver at all. gate_l's records are implied by the 20 rung lines.
- **Accuracy.** The driver prints none. Gate summaries and run evaluations go to per-run logs, as in the templates.
- **Seeds.**
  - With the driver's own patterns there are no hits today.
  - I also ran a wider search (seed numbers delimited by non-digits, pruning d1235, run-*, trace-* and build_1244).
    It found no 1701-1704 or 1801-1808, and found 1301-1308 only in C64f files (48 in d1215/runs64_ks, 16 in
    d1225/k6).
- **Disk and folders.** `d1244` does not exist yet. The disk has 29 GiB free (97% used). Each run is about 19 MB.
- **Replacement fragments.** I tested MUST 1, MUST 2 and SHOULD 5 under bash 3.2 on synthetic files in my
  scratchpad. The guard held on the real `gate_ks_score.txt`. It failed as a verdict when one rung failed, and failed
  as a set-up fault on a truncated or missing score.

## MUST FIX

**1. Lines 99 and 131. A restart from another snapshot silently reuses this folder's outputs.**

The driver skips any run whose JSON exists, and any control file (`lc2.txt`) or Gate score that exists. 11.244 says
a failed control means "Repair and run again". If the lead repairs the code, makes a new snapshot and restarts, these
outputs are all skipped:

- S_new, SL_new, S64_new, KS_b and KS_l
- L-C2
- gate_l
- every finished batch run

L-C1, L-C1D, L-C1L and L-C1b would then be recomputed on the OLD snapshot's outputs and "hold" for code they never
ran, and the batch would mix two snapshots. Insert after line 99:

```bash
if [ -s "$D/snapshot.txt" ] && [ "$(cat "$D/snapshot.txt")" != "$SNAP" ]; then
  stops "d1244 holds outputs made from $(cat "$D/snapshot.txt"), not $SNAP: move d1244 aside before starting from another snapshot"
fi
```

and after line 131 (`say "L-C0 holds; …"`):

```bash
[ -s "$D/snapshot.txt" ] || echo "$SNAP" > "$D/snapshot.txt"
```

**2. Lines 165-166. A Gate that crashed or was not fully scored is recorded as a verdict.**

The lever has never run on the Gate. If `run_experiments.py` fails, `gate()` writes no score and `nk` is empty. The
driver then writes `guard.txt` "LAUNCH GUARD DOES NOT HOLD" and stops with "the lever breaks a standing rung". That
is the "do not adopt" outcome in 11.244, given for a set-up fault. Replace lines 165-166 with:

```bash
[ -s "$D/gate_l_score.txt" ] && [ "$(grep -cE "R[1-5]: [01]/1 seeds pass" "$D/gate_l_score.txt")" = 20 ] \
  || stops "the launch guard's Gate did not finish or was not scored on all four seeds (see $D/gate_l.log): a set-up fault, no verdict"
nk=$(grep -cE "R[1-5]: 1/1 seeds pass -> PASSES" "$D/gate_l_score.txt")
if [ "$nk" != 20 ]; then note guard.txt "LAUNCH GUARD DOES NOT HOLD"; stops "the launch guard does not hold (the lever breaks a standing rung): the batch is not launched"; fi
```

## SHOULD FIX

**3. Lines 97-98. Pre-flight checks are incomplete.**

Missing `judge_pg.py`, `key_wear.py`, `key_step.py` or `replay.py`, or any of the reused C64f files, is found only
after about 33-35 h. Add after line 98:

```bash
for f in "$ST/d1213_law/run_probe.py" "$ST/d1215_k32/run_probe.py" "$ST/d1215_k32/race_k32.py" "$ST/d1215_k32/judge_pg.py" \
  "$ST/d1215_homeostasis/judge_c6s.py" "$ST/d1233_keylever/same_run.py" "$RP/key_wear.py" "$RP/key_step.py" "$RP/replay.py" \
  "$HERE/judge_1244.py" "$HERE/check_write_keys.py" "$OLD/d1213_law/run_probe.py" "$OLDL/d1213_law/run_probe.py" \
  "$W/d1215/gate_ks/FCXP0KS_R64_W64_life_101.json"; do [ -s "$f" ] || stops "$f is missing"; done
for s in $SEEDS; do for e in .json .json.law.json .json.cert.json; do
  [ -s "$W/d1215/runs64_ks/C64f_$s$e" ] || stops "C64f_$s$e (part B's as-built side) is missing"; done; done
```

**4. After line 99. A restart while runs of an earlier start are still alive launches duplicates.**

If the driver alone dies, its runs live on. Duplicates write to the same files and waste up to about 80 core-hours.
Add:

```bash
[ $CHECK = 1 ] || ! pgrep -f "\.py .*$D/" > /dev/null || stops "processes of an earlier start still write into d1244 (PIDs $(pgrep -f "\.py .*$D/" | tr '\n' ' ')): let them end first"
```

The pattern matches the bridge's live processes when `$D` is d1235. I checked this by count only.

**5. Before line 170. A run whose JSON exists but whose later outputs do not is skipped, and the driver fails only
after the whole batch.**

`run_probe.py` writes the JSON before `law.json`, `trace.npz` and the certificate. Fail fast instead:

```bash
for n in $(for s in $SEEDS; do echo runs64/B64l_$s runs32/A32b_$s runs32/A32l_$s; done); do
  [ -e "$D/$n.json" ] && { [ -s "$D/$n.json.law.json" ] && [ -s "$D/$n.json.cert.json" ] && [ -s "$D/$n.final.pkl" ] || stops "$n.json exists without all its outputs: delete $D/$n.* by hand, then start again"; }
done
for s in $KSEEDS; do for n in CKb_$s CKl_$s; do
  [ -e "$KO/$n.json" ] && { [ -s "$KO/$n.json.pg.json" ] && [ -s "$KO/$n.json.probe.json" ] || stops "$n.json exists without its measures: delete $KO/$n.* by hand, then start again"; }
done; done
```

**6. Line 149. A missing smoke `law.json` or `trace.npz` (or the K-world measures) is reported as the wrong
control.**

It shows up as "L-C1 does not hold (… not the ladder's code)" or as a smoke failure. Replace line 149 with:

```bash
for n in S_old S_new S64_old S64_new SL_old SL_new; do [ -s "$SM/$n.json" ] && [ -s "$SM/$n.json.law.json" ] && [ -s "$SM/$n.json.trace.npz" ] && [ -s "$SM/$n.final.pkl" ] || stops "$n did not finish"; done
for n in KS_b KS_l; do [ -s "$SM/$n.json" ] && [ -s "$SM/$n.json.probe.json" ] && [ -s "$SM/$n.json.pg.json" ] && [ -s "$SM/$n.final.pkl" ] || stops "$n did not finish"; done
```

**7. Lines 114, 150 and 199. `|| exit 1` stops without a "stops" line.** Replace each with:

```bash
|| stops "no folder $ST/d388_vocab"
```

**8. Before line 221. A crashed replay or key-step pass is reported as "the switch is not live".** Insert:

```bash
for f in A32l_1301.plain.json A32l_1301.hooked.json A32l_1301.steps.npz B64l_1301.steps.npz A32l_1301.compare.json; do
  [ -s "$KS/$f" ] || stops "$f is missing (a replay or key-step pass failed; see $KS/*.log): a set-up fault, not L-C3"; done
```

**9. Lines 178-182. The `similar` part has no cost criterion and blocks the run.**

11.244 says "if its cost allows", and the review set "under 10 min a seed". The driver runs it on 24 seed-arms by
default, and line 182's `wait` holds the completeness checks, L-C3 and "done" until it ends. Delete lines 178-181
and insert after line 223:

```bash
if [ "${SIMILAR:-1}" != 0 ]; then   # described only: after every input of the lines is complete and L-C3 holds
  gate FCXP0KS "$CJB" $DEV,$FRESH "$D/gate_sim_b" similar
  gate FCXP0KSL "$CJL" $DEV,$FRESH "$D/gate_sim_l" similar
  wait
fi
```

The default (1 or 0) needs the lead's ruling.

**10. After line 154. L-C1D does not cover the checkpoint or certificate code.**

S64 runs without checkpoints or the certificate, but B-LEARN reads C64f's checkpoint 96. The files are identical
today. Add:

```bash
for f in d1213_law/run_probe.py d1215_homeostasis/read_cert.py; do cmp -s "$OLD/$f" "$ST/$f" || stops "$f differs from the snapshot that ran C64f (L-C1D does not reach the checkpoints or the certificate)"; done
```

**11. Line 30. The launch line uses a relative script path that does not exist in `foundation-runs`.** Replace with:

```bash
# Launch: mkdir -p d1244; nohup bash run-<commit>/experiments/lm_core/organism/studies/d1244_confirm/run_1244.sh run-<commit> > d1244/run_1244.log 2>&1 &
```

**12. Optional, after line 168: check L-C5 on the Gate before the batch.** Add:

```bash
grep -q '"write_keys": "none"' "$D/gate_l/FCXP0KSL_R64_W64_life_101.json" || stops "the lever's Gate record lacks write_keys none (L-C5)"
```

## What I could not verify

- **Anything that needs an organism to run:**
  - whether L-C1, L-C1D, L-C1L and L-C1b hold
  - clause F of L-C2
  - whether the Gate runs at all with `write_keys` (the guard is its first run)
  - key_step and replay at 64 back on a lever organism
  - timings, and the cost of the similar part
- **Whether the switch is live in the Gate and K worlds.** No 11.244 control tests this: L-C1b and L-C3 test only the
  probe world. Code reading says it is live (same `Organism._write`). Comparing pickle bytes cannot show it, because
  the attribute itself differs.
- **The real snapshot's contents.** I ran check mode on the stand-in only. The lead must run check mode on the real
  snapshot.
- **Other drivers.** A second driver launching at the same time (for example a pacemaker test after the bridge) can
  push the shared cap to 9. The shared cap holds only if the drivers do not launch together.
- **Disk.** It is 97% full. The run needs less than 1 GB, but other work may fill the disk.
- **The judge and `check_write_keys.py`.** I reviewed only the interfaces the driver uses, not their logic. I did not
  read d1235, so I do not know whether the bridge's B-C1 held.
