#!/bin/bash
# gamma_launch.sh JOBFILE: pause the ladder worker that started most recently (verified by its command line), run each
# line of JOBFILE ("SNAP PKL OUT SEED K DEPTH N XS") through the probe in turn, then resume the worker (on AC power;
# on battery it is left to the power guard). Log: gamma/launch.log.
G=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1215/gamma
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
LOG=$G/launch.log
W=$($PY - <<'PYEOF'
import subprocess
out = subprocess.run(["ps", "-ax", "-o", "pid=,etime=,stat=,command="], capture_output=True, text=True).stdout
best = None
for line in out.splitlines():
    f = line.split()
    if len(f) < 5 or not f[3].endswith("/python3") or not f[4].endswith("d1213_law/run_probe.py") or "T" in f[2]:
        continue
    pid, et = f[:2]
    days, _, hms = et.rpartition("-")
    parts = [int(x) for x in hms.split(":")]
    secs = sum(v * 60 ** k for k, v in enumerate(reversed(parts))) + (int(days) * 86400 if days else 0)
    if best is None or secs < best[0]:
        best = (secs, pid)
print(best[1] if best else "")
PYEOF
)
c=$(ps -o command= -p "$W" 2>/dev/null)
case "$c" in *d1213_law/run_probe.py*) ;; *) echo "$(date '+%T') no ladder worker to pause ($W)" >> $LOG; exit 1 ;; esac
kill -STOP "$W" && echo "$(date '+%T') paused $W: $(echo $c | cut -c1-140)" >> $LOG
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=0 HISTORY_VOCAB=16
while read -r SNAP PKL OUT SEED K DEPTH N XS; do
  [ -z "$SNAP" ] && continue
  ( cd "$SNAP/d388_vocab" && $PY $G/run_probe.py "$SNAP" "$PKL" "$OUT" $SEED $K $DEPTH $N $XS ) >> $LOG 2>&1
  echo "$(date '+%T') rc $? $(basename $OUT)" >> $LOG
done < "$1"
if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT "$W" && echo "$(date '+%T') resumed $W" >> $LOG; else echo "$(date '+%T') on battery: $W left to the power guard" >> $LOG; fi
