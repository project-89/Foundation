#!/usr/bin/env bash
# foundation/ anti-drift gates. Run from the foundation/ directory (locally or in CI):
#   bash ci/check.sh
# Every gate is the compiler / a runnable artifact — never a human reading a doc.
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."

echo "== Gate 0: lake build (the compiler is the source of truth) =="
lake build

echo "== Gate 1/2/3: gen_views axiom gate (no undeclared sorry; basis ⊆ allowlist; proven is real) =="
# Interpreted run — no native mathlib compile needed. Regenerates generated/registry.yaml and
# EXITS NON-ZERO if any `proven` node has a sorry or an off-allowlist axiom.
lake env lean --run Tools/GenViews.lean

echo "== Gate 7: generated/ is a pure function of the build =="
git diff --exit-code generated/registry.yaml \
  || { echo "FAIL: generated/registry.yaml is stale — run gen_views and commit it"; exit 1; }

echo "== Gate 4: numeric/empirical certs (standalone; no engine dependency) =="
python3 certs/R0_value/r0_cert.py
python3 certs/clr_repulsion/repel_cert.py
python3 certs/alpha_readout/alpha_cert.py
python3 certs/noise_band/noise_band_cert.py
python3 certs/bessel_ratios/bessel_ratios_cert.py
python3 certs/lt03_decalibration/decalibration_cert.py
python3 certs/annealed_extinction/annealed_extinction_cert.py

echo ""
echo "ALL GATES PASS ✓"
