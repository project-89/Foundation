#!/bin/bash
# pool_cap.sh CAP JOBFILE: run each line of JOBFILE as a shell command, starting the next one only while fewer than
# CAP simulation workers (python measure.py / probe.py processes, machine-wide) are running; wait for all.
CAP=$1
count() { pgrep -f "^/Users/parzival/.pyenv/versions/3.11.2/bin/python3 .*(measure.py|probe.py)" | wc -l | tr -d ' '; }
while IFS= read -r line || [ -n "$line" ]; do
  [ -z "$line" ] && continue
  while [ "$(count)" -ge "$CAP" ]; do sleep 30; done
  sh -c "$line" &
  sleep 15          # let the new worker appear before counting again
done < "$2"
wait
