#!/bin/bash
# cert_free.sh JOBFILE: run each line of JOBFILE ("STUDIES RUN.json OUT.json") through the per-recall certificate in
# turn, in a lane that is already free (no worker is paused; cert_launch.sh pauses one when all 8 lanes are full).
# The tool is named run_probe.py, so the drivers count it. Log: cert_detail/launch.log.
D=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1215/cert_detail
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
LOG=$D/launch.log
echo "$(date '+%T') cert_free: $1 (no worker paused)" >> $LOG
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=0 HISTORY_VOCAB=16
while read -r STUDIES RUN OUT; do
  [ -z "$STUDIES" ] && continue
  ( cd "$STUDIES/d388_vocab" && $PY $D/run_probe.py "$STUDIES" "$RUN" "$OUT" ) >> $LOG 2>&1
  echo "$(date '+%T') rc $? $(basename $OUT)" >> $LOG
done < "$1"
echo "$(date '+%T') cert_free done: $1" >> $LOG
