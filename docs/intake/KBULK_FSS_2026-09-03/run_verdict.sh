#!/usr/bin/env bash
# Registered-command wrapper: runs the frozen verdict stage in the monorepo worktree.
set -euo pipefail
MONO="${KBULK_MONO:-/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice}"
PY="${KBULK_PY:-$MONO/.venv/bin/python}"
cd "$MONO"
exec "$PY" experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v4.json --stage verdict "$@"
