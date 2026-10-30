#!/bin/bash
# stop the learned gate + row_average probe as soon as it starts (moot: row_average 0.02 erased the oracle's gain)
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/ll
while true; do
  P=$(pgrep -f "^$PY history_world.py 105 8 8 $S/wgra_d8_105.json")
  if [ -n "$P" ]; then
    for p in $P; do kill $p; done
    echo "$(date '+%T') stopped wgra pid $P (moot after ra_e0)"
    exit 0
  fi
  if grep -q "batch 3 done" $S/run_batch3.log 2>/dev/null; then echo "batch done, wgra never seen"; exit 0; fi
  sleep 3
done
