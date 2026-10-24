#!/bin/bash
# d280b: the same trained memories read with physical selection under each gap (dev seeds, no claim).
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
B=~/workspace/foundation-runs/d280_bodies
one() {  # body seed cues reps
  for v in "--gap decoupled" "--gap decoupled --gap-every" "--gap spectral" "--gap spectral --gap-every" "--gap decoupled --gap-every --gain 0"; do
    $PY measure.py read --body $B/$1 --seed $2 --cues $3 --reps $4 --search $v
  done
}
one screen_A24_101_final.pkl 101 24 4 > logs/variants_A24_101.log 2>&1 &
one screen_A96_101_final.pkl 101 96 2 > logs/variants_A96_101.log 2>&1 &
one screen_A96_102_final.pkl 102 96 2 > logs/variants_A96_102.log 2>&1 &
wait
