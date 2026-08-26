#!/usr/bin/env bash
# foundation/ anti-drift gates. Run from the foundation/ directory (locally or in CI):
#   bash ci/check.sh
# Every gate is the compiler / a runnable artifact — never a human reading a doc.
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."

# The dependency cache is shared between Git worktrees, so all commands which
# may refresh Lake metadata run under the exact toolchain+manifest cache lock.
LEAN_LOCK_KEY="$(python3 -I -S ci/lean_cache.py --repo "$PWD" key)"
if [[ "${FOUNDATION_LEAN_LOCK_KEY:-}" != "$LEAN_LOCK_KEY" ]]; then
  exec python3 -I -S ci/lean_workspace.py --repo "$PWD" \
    lock-run -- bash ci/check.sh
fi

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

# A fresh worktree must never turn a missing prebuilt Mathlib cache into an
# accidental source rebuild.  Ordinary/default gates are offline here: cache
# acquisition is a separate explicit command.  Only the weekly/release job may
# select forensic-rebuild, and it must begin without inherited cache artifacts.
LEAN_BUILD_MODE="${FOUNDATION_LEAN_BUILD_MODE:-default}"
case "$LEAN_BUILD_MODE" in
  default)
    "$CERT_PYTHON" -I -S ci/lean_cache.py --repo "$PWD" verify
    ;;
  forensic-rebuild)
    "$CERT_PYTHON" -I -S ci/lean_cache.py --repo "$PWD" assert-forensic
    ;;
  *)
    echo "FAIL: FOUNDATION_LEAN_BUILD_MODE must be default or forensic-rebuild" >&2
    exit 42
    ;;
esac

MEASURE_GATE="experiments/lm_core/reconciliation/control_plane_measurement/measure_gate.py"
TELEMETRY_ENABLED=1
TELEMETRY_SEQUENCE=0
TELEMETRY_LABELS=()
if [[ -t 1 || -t 2 ]]; then
  TELEMETRY_ENABLED=0
else
  if [[ -n "${FOUNDATION_TELEMETRY_OUTPUT_DIR:-}" ]]; then
    TELEMETRY_OUTPUT_DIR="$FOUNDATION_TELEMETRY_OUTPUT_DIR"
    [[ -d "$TELEMETRY_OUTPUT_DIR" && ! -L "$TELEMETRY_OUTPUT_DIR" ]] \
      || { echo "FAIL: FOUNDATION_TELEMETRY_OUTPUT_DIR must be a pre-created directory" >&2; exit 1; }
  else
    TELEMETRY_OUTPUT_DIR="$(mktemp -d "/tmp/foundation-telemetry.XXXXXX")"
  fi
fi

run_gate() {
  local label="$1" gate_status
  shift
  if [[ "$TELEMETRY_ENABLED" -eq 0 ]]; then
    "$@" || { gate_status=$?; return "$gate_status"; }
    return 0
  fi
  TELEMETRY_LABELS+=("$label")
  "$CERT_PYTHON" -I -S "$MEASURE_GATE" \
    --label "$label" \
    --output-dir "$TELEMETRY_OUTPUT_DIR" \
    --repo "$PWD" \
    --sequence "$TELEMETRY_SEQUENCE" \
    --require-clean-repository \
    -- "$@" \
    || { gate_status=$?; return "$gate_status"; }
  TELEMETRY_SEQUENCE=$((TELEMETRY_SEQUENCE + 1))
  return 0
}

echo "== Gate 0: lake build (the compiler is the source of truth) =="
run_gate lean-build lake --no-cache build

echo "== Gate 1/2/3: gen_views axiom gate (no undeclared sorry; basis ⊆ allowlist; proven is real) =="
# Interpreted run — no native mathlib compile needed. Regenerates generated/registry.yaml and
# EXITS NON-ZERO if any `proven` node has a sorry or an off-allowlist axiom.
run_gate genviews-axiom lake env lean --run Tools/GenViews.lean

echo "== Gate 3.5: research-program graph + provider coordination CLI =="
run_gate program-strict ./foundationctl check --strict
run_gate program-views ./foundationctl render --check
run_gate research-hypotheses ./researchctl hypotheses --check --json
run_gate research-backlog ./researchctl backlog check --json
run_gate living-mind-status "$CERT_PYTHON" experiments/lm_core/render_status.py --check
run_gate foundation-tests "$CERT_PYTHON" -m unittest discover -s tests -p 'test_foundationctl*.py'
run_gate living-mind-tests "$CERT_PYTHON" -m unittest discover -s experiments/lm_core/tests -p 'test_*.py'

echo "== Gate 3.6: quarantined N2 strict-minimum instrument regressions =="
# This is a schema-v1 self-test, not C9 feasibility evidence. Its three executable
# countermodels intentionally PASS when they reproduce a saddle, gauge null, and
# false sampled-chord barrier; exit zero must never be counted as a positive basin.
run_gate n2-regressions "$CERT_PYTHON" certs/n2_strict_minima/test_checker.py

echo "== Gate 7: generated/ is a pure function of the build + program records =="
if run_gate generated-diff git diff --exit-code \
    generated/registry.yaml \
    generated/program_status.md \
    generated/program_graph.json \
    generated/living_mind_status.md \
    generated/living_mind_inventory.json \
    experiments/lm_core/STATUS.md
then
  :
else
  gate_status=$?
  echo "FAIL: generated views are stale — run gen_views and './foundationctl render', then commit"
  exit "$gate_status"
fi

echo "== Gate 4: numeric/empirical certs (standalone; no engine dependency) =="
run_gate cert-r0-value "$CERT_PYTHON" certs/R0_value/r0_cert.py
run_gate cert-clr-repulsion "$CERT_PYTHON" certs/clr_repulsion/repel_cert.py
run_gate cert-alpha-readout "$CERT_PYTHON" certs/alpha_readout/alpha_cert.py
run_gate cert-noise-band "$CERT_PYTHON" certs/noise_band/noise_band_cert.py
run_gate cert-bessel-ratios "$CERT_PYTHON" certs/bessel_ratios/bessel_ratios_cert.py
run_gate cert-lt03-decalibration "$CERT_PYTHON" certs/lt03_decalibration/decalibration_cert.py
run_gate cert-annealed-extinction "$CERT_PYTHON" certs/annealed_extinction/annealed_extinction_cert.py
run_gate cert-binding-verdict "$CERT_PYTHON" certs/binding_verdict/verdict_record_cert.py
# Edge-arc measured layer (EMPIRICAL, cert-enforced). The instrument cert re-runs the frozen G2
# bidirectional calibration battery (~10s, well under the ~60s budget); heavy Edge-Law runs stay
# OUT (langevin_estimator 187s remains unwired — t5 heavy-run policy precedent).
run_gate cert-edge-memory-instrument "$CERT_PYTHON" certs/edge_memory_instrument/instrument_cert.py
run_gate cert-edge-verdicts "$CERT_PYTHON" certs/edge_verdicts/verdict_record_cert.py

if [[ "$TELEMETRY_ENABLED" -eq 1 ]]; then
  verify_args=()
  for label in "${TELEMETRY_LABELS[@]}"; do
    verify_args+=(--expected-label "$label")
  done
  "$CERT_PYTHON" -I -S "$MEASURE_GATE" verify-run \
    --output-dir "$TELEMETRY_OUTPUT_DIR" \
    --repo "$PWD" \
    "${verify_args[@]}"
fi

echo ""
echo "ALL GATES PASS ✓"
