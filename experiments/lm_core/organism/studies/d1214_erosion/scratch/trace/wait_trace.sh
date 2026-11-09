#!/bin/bash
# exit when the recall trace has written its first result line (or failed)
L=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214/trace/trace.log
until grep -q "target \|Error\|Traceback\|no ladder" $L 2>/dev/null; do sleep 20; done
cat $L
