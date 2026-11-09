#!/bin/bash
# exit when the trace launcher has finished both pickles (its log resumes the worker) or failed
L=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214/trace/trace.log
until grep -q "resumed \|on battery\|Error\|Traceback" $L 2>/dev/null; do sleep 20; done
cat $L
