# d1216_famlaw: the family-growth law's data (DESIGN 11.216; development, no line)

- `run_probe.py`: the birth recorder. A read-only replay of an 11.215 ladder run to STOP trials, with hooks at every
  target presentation (births, counters, every slot's state at the onset). `check_identity.py` compares its
  presentation rows with the original run's trace.
- `launch.sh`, `launch_birth.sh`: the launchers used. Each pauses one off-critical-path ladder worker and resumes it
  after the replay.
- The traces: ~/workspace/foundation-runs/d1216_famlaw/{L24_105_t1,L16_106_t0}_birth.npz (to P84; both identical to
  the runs, see out/*.launch.log).
- `birth_analysis.py`: each birth's kind (M0/M1/M3).
- `settle.py`: where each newborn settled in the full run, and the stray decomposition.
- `newborn_paths.py`: each newborn's first wins.
- `fam_timeline.py`, `fam_marks.py`, `copies_table.py`: families and marks from the ladder traces.
- `private_power.py`: class s0 against homes.
- `sim_lottery.py`: the fair lottery against the measured families.
- `out/`: the outputs quoted in DESIGN 11.216.
- Note: `sim_lottery.py` reads every finished ladder run when rerun. DESIGN 11.216 quotes the 22 families of the 11
  runs complete at 16:12 (L32_106_t1 and the tag-2 runs came later).
- `split_numbers.py` (DESIGN 11.217, Lean CopiesSplit): for n copies lit together at drives 20-27.5, the copies' power,
  the split rate μ_n and the drive on the line, by arithmetic from the law. Output: `out/split_numbers.txt`.
