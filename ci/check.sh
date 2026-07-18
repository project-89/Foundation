#!/usr/bin/env bash
# foundation/ anti-drift gates. Run from the foundation/ directory (locally or in CI):
#   bash ci/check.sh
# Every gate is the compiler / a runnable artifact — never a human reading a doc.
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."

# Program tooling is stdlib-only, but numeric/empirical certs require numpy+scipy.
# Worktrees may live outside the parent project, so discover the shared repo's venv
# through git-common-dir before falling back to ordinary local candidates.
resolve_cert_python() {
  local common_dir common_root candidate
  common_dir="$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null || true)"
  common_root=""
  if [[ -n "$common_dir" ]]; then
    common_root="$(dirname "$common_dir")"
  fi
  for candidate in \
    "${FOUNDATION_PYTHON:-}" \
    "$PWD/.venv/bin/python" \
    "${common_root:+$common_root/../.venv/bin/python}" \
    "$PWD/../.venv/bin/python" \
    "$(command -v python3 || true)"
  do
    [[ -n "$candidate" && -x "$candidate" ]] || continue
    if "$candidate" -c 'import numpy, scipy' >/dev/null 2>&1; then
      printf '%s\n' "$candidate"
      return 0
    fi
  done
  echo "FAIL: no Python with numpy+scipy found." >&2
  echo "Create .venv and install requirements-certs.txt, or set FOUNDATION_PYTHON." >&2
  return 1
}

CERT_PYTHON="$(resolve_cert_python)"
export PYTHONDONTWRITEBYTECODE=1
echo "== Runtime: cert Python =="
"$CERT_PYTHON" -c 'import sys,numpy,scipy; print(sys.executable, "python="+sys.version.split()[0], "numpy="+numpy.__version__, "scipy="+scipy.__version__)'

echo "== Gate 0: lake build (the compiler is the source of truth) =="
lake build

echo "== Gate 1/2/3: gen_views axiom gate (no undeclared sorry; basis ⊆ allowlist; proven is real) =="
# Interpreted run — no native mathlib compile needed. Regenerates generated/registry.yaml and
# EXITS NON-ZERO if any `proven` node has a sorry or an off-allowlist axiom.
lake env lean --run Tools/GenViews.lean

echo "== Gate 3.4: Lean-exported finite-Gibbs EP floating reference =="
"$CERT_PYTHON" certs/finite_gibbs_ep/finite_gibbs_ep_cert.py

echo "== Gate 3.4.1: exact-real projected reciprocal transaction contract =="
lake build Foundation.Rung0_Substrate.ProjectedReciprocalUpdate

echo "== Gate 3.4.2: standalone projected reciprocal f32 transaction =="
"$CERT_PYTHON" certs/finite_gibbs_ep/projected_reciprocal_update/projected_reciprocal_update_cert.py

echo "== Gate 3.4.3: pinned clean-engine scalar writer rejection =="
lake build Foundation.Rung0_Substrate.EngineProjectedUpdateRejection
"$CERT_PYTHON" certs/finite_gibbs_ep/engine_projected_update_rejection/engine_projected_update_rejection_cert.py

echo "== Gate 3.4.4: apply-ready pair-atomic engine adapter candidate =="
lake build Foundation.Rung0_Substrate.EngineProjectedPairAdapter
"$CERT_PYTHON" certs/finite_gibbs_ep/engine_projected_pair_adapter/engine_projected_pair_adapter_cert.py

echo "== Gate 3.4.5: versioned visible-rail / total-counter adapter v2 candidate =="
lake build Foundation.Rung0_Substrate.EngineProjectedPairAdapterV2
"$CERT_PYTHON" certs/finite_gibbs_ep/engine_projected_pair_adapter_v2/engine_projected_pair_adapter_v2_cert.py

echo "== Gate 3.5: research-program graph + provider coordination CLI =="
./foundationctl check --strict
./foundationctl render --check
"$CERT_PYTHON" -m unittest discover -s tests -p 'test_foundationctl*.py'

echo "== Gate 3.6: quarantined N2 strict-minimum instrument regressions =="
# This is a schema-v1 self-test, not C9 feasibility evidence. Its three executable
# countermodels intentionally PASS when they reproduce a saddle, gauge null, and
# false sampled-chord barrier; exit zero must never be counted as a positive basin.
"$CERT_PYTHON" certs/n2_strict_minima/test_checker.py

echo "== Gate 7: generated/ is a pure function of the build + program records =="
git diff --exit-code generated/registry.yaml generated/program_status.md generated/program_graph.json \
  || { echo "FAIL: generated views are stale — run gen_views and './foundationctl render', then commit"; exit 1; }

echo "== Gate 4: numeric/empirical certs (standalone; no engine dependency) =="
"$CERT_PYTHON" certs/R0_value/r0_cert.py
"$CERT_PYTHON" certs/clr_repulsion/repel_cert.py
"$CERT_PYTHON" certs/alpha_readout/alpha_cert.py
"$CERT_PYTHON" certs/noise_band/noise_band_cert.py
"$CERT_PYTHON" certs/bessel_ratios/bessel_ratios_cert.py
"$CERT_PYTHON" certs/lt03_decalibration/decalibration_cert.py
"$CERT_PYTHON" certs/annealed_extinction/annealed_extinction_cert.py
"$CERT_PYTHON" certs/binding_verdict/verdict_record_cert.py
# Edge-arc measured layer (EMPIRICAL, cert-enforced). The instrument cert re-runs the frozen G2
# bidirectional calibration battery (~10s, well under the ~60s budget); heavy Edge-Law runs stay
# OUT (langevin_estimator 187s remains unwired — t5 heavy-run policy precedent).
"$CERT_PYTHON" certs/edge_memory_instrument/instrument_cert.py
"$CERT_PYTHON" certs/edge_verdicts/verdict_record_cert.py

echo ""
echo "ALL GATES PASS ✓"
