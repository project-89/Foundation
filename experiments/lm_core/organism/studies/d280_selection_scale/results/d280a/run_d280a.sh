#!/bin/bash
# d280a: the quick measurement (dev seeds, no claim). Snapshot of 72f88278a + measure.py.
cd /Users/parzival/workspace/foundation-runs/run-d280a/experiments/lm_core/organism/studies/d280_selection_scale
/Users/parzival/.pyenv/versions/3.11.2/bin/python3 measure.py train --seed 101 --cues 96 --selection screen > logs/screen_A96_101.log 2>&1 &
/Users/parzival/.pyenv/versions/3.11.2/bin/python3 measure.py train --seed 102 --cues 96 --selection screen > logs/screen_A96_102.log 2>&1 &
/Users/parzival/.pyenv/versions/3.11.2/bin/python3 measure.py train --seed 103 --cues 96 --selection screen > logs/screen_A96_103.log 2>&1 &
/Users/parzival/.pyenv/versions/3.11.2/bin/python3 measure.py train --seed 101 --cues 24 --selection screen > logs/screen_A24_101.log 2>&1 &
/Users/parzival/.pyenv/versions/3.11.2/bin/python3 measure.py train --seed 101 --cues 96 --selection physical --trials 2000 --checkpoints 500,1000,1500,2000 --log > logs/physical_A96_101.log 2>&1 &
/Users/parzival/.pyenv/versions/3.11.2/bin/python3 measure.py train --seed 101 --cues 24 --selection physical --checkpoints 500,1000,1500 --log > logs/physical_A24_101.log 2>&1 &
wait
