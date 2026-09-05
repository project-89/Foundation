#!/usr/bin/env bash
set -euo pipefail
# No implicit begin: launch authority and the immutable pre-edit begin are prior.
# The runner charges the fixed build and combined audit as two individual calls.
exec python3 -B experiments/lm_core/formalization/il01_learning_liveness/run_focused.py check
