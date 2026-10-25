#!/bin/bash
# pool.sh N JOBFILE: run each line of JOBFILE as a shell command, at most N at a time; wait for all.
# (Replaces `xargs -P N -I{} sh -c '{}'`: macOS xargs refuses replacement lines over 255 bytes.)
N=$1
while IFS= read -r line || [ -n "$line" ]; do
  [ -z "$line" ] && continue
  while [ "$(jobs -rp | wc -l | tr -d ' ')" -ge "$N" ]; do sleep 5; done
  sh -c "$line" &
done < "$2"
wait
