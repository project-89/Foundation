#!/bin/bash
# The single owner of cap-d377 for the rest of the night: cap = 8 - R, R the development lanes still running or waiting
# (P1b; 11.153's three lanes; 11.154's two once it starts), so d377 and the development lanes never reach for the same
# slot. Resumes the paused seed-106 run (PID 48918) once the machine is at 8 or fewer running jobs. Ends at cap 8.
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CAP=/Users/parzival/workspace/foundation-runs/cap-d377
L3=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/p1153/run_1153.log; L4=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/p1154/run_1154.log
paused=48918
while true; do
  R=0
  ps -p 29267 > /dev/null 2>&1 && R=$((R+1))
  grep -q "pool_d16_108 done" $L3 2>/dev/null || R=$((R+1))
  grep -q "pool_d32_105 done" $L3 2>/dev/null || R=$((R+1))
  grep -q "pool_d16_105_full done" $L3 2>/dev/null || R=$((R+1))
  if grep -q "11.154 starting" $L4 2>/dev/null && ! grep -q "11.154 done" $L4 2>/dev/null; then
    R=$((R + 2 - $(grep -c " done: " $L4)))
  elif ! grep -q "11.154 done" $L4 2>/dev/null; then
    :   # 11.154 not started yet: it reserves nothing until it starts
  fi
  c=$((8 - R)); [ $c -lt 1 ] && c=1
  [ "$(cat $CAP 2>/dev/null)" = "$c" ] || { echo $c > $CAP; echo "$(date '+%T') cap-d377 $c (R $R)"; }
  if [ -n "$paused" ]; then
    run=$(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + $(ps -axo stat,command | grep -E "^R.* $PY -u (probe_trace|probe_trace2|history_world)" | grep -v grep | wc -l) ))
    if [ $run -lt 8 ]; then kill -CONT $paused && echo "$(date '+%T') resumed $paused (running $run)"; paused=""; fi
  fi
  if grep -q "11.154 done" $L4 2>/dev/null && ! ps -p 29267 > /dev/null 2>&1 && grep -q "pool_d32_105 done" $L3 && grep -q "pool_d16_105_full done" $L3 && grep -q "pool_d16_108 done" $L3; then
    echo 8 > $CAP; echo "$(date '+%T') all development done; cap-d377 8"; exit 0
  fi
  sleep 20
done
