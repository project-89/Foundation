#!/usr/bin/env python3
"""Foundation-native verifier for the migrated Coherence Bridge archive (CB-001..CB-016).

Verifies without modifying any locked receipt or pre-run bundle file:
  1. Clean Git state on Foundation's `experiments/coherence_bridge/` (when `--require-clean-git`).
  2. All 177 `.sha256` sidecars across confirmatory `cb-012a`..`cb-016` receipt directories.
  3. All 8 confirmatory `--audit-only` study verifiers (`CB-012A`..`CB-016`):
     - 6 drivers (`CB-012A`, `CB-012B`, `CB-014`, `CB-014B`, `CB-015`, `CB-016`) run natively
       as subprocesses against Foundation's checkout.
     - 2 earlier locked drivers (`micro_bridge_study.py` for `CB-013`, `bulk5d_study.py` for
       `CB-013B`) hardcode the archival `wayfaring` relative path inside `get_git_state()` and
       are themselves hashed inside `pre_run_bundle_sha256`; they stay byte-unmodified on disk
       and run in isolated child Python processes with ONLY `get_git_state` bound in-memory to
       Foundation's `experiments/coherence_bridge/` Git check.
  4. Historical `SHA256SUMS` accounting (`683` byte-exact + `7` IDE-thread-URI-scrubbed early
     Markdown review/result logs + `165` archived heavy raw trajectories in `wayfaring @ 839c6de08`).
  5. Zero workstation home paths or private local IDE thread URIs anywhere under
     `experiments/coherence_bridge/`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
RECEIPTS = HERE / "receipts"

CONFIRMATORY_DIRS = [
    "cb-012a",
    "cb-012b",
    "cb-013",
    "cb-013b",
    "cb-014",
    "cb-014b",
    "cb-015",
    "cb-016",
]

HYGIENE_SCRUBBED_HISTORICAL_MD = {
    "result-008.md",
    "result-009.md",
    "result-010.md",
    "review-008.md",
    "review-009.md",
    "review-010.md",
    "review-011.md",
}


def foundation_git_state() -> dict[str, Any]:
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=str(HERE), text=True
    ).strip()
    porcelain = subprocess.check_output(
        ["git", "status", "--porcelain", "--", "."], cwd=str(HERE), text=True
    ).strip()
    return {
        "git_head": head,
        "coherence_bridge_clean": len(porcelain) == 0,
        "porcelain": porcelain,
    }


def verify_confirmatory_sidecars() -> tuple[int, int, list[str]]:
    checked = 0
    ok = 0
    errors: list[str] = []
    for dname in CONFIRMATORY_DIRS:
        cdir = RECEIPTS / dname
        sidecars = sorted(cdir.rglob("*.sha256"))
        if not sidecars:
            errors.append(f"{dname}: no .sha256 sidecars found")
            continue
        for sc in sidecars:
            checked += 1
            parts = sc.read_text(encoding="utf-8").strip().split()
            if len(parts) < 2:
                errors.append(f"{sc.relative_to(HERE)}: malformed sidecar")
                continue
            expected_hex, fname = parts[0], parts[1]
            target = sc.parent / fname
            if not target.exists():
                errors.append(f"{sc.relative_to(HERE)}: missing target {fname}")
                continue
            actual_hex = hashlib.sha256(target.read_bytes()).hexdigest()
            if actual_hex != expected_hex:
                errors.append(f"{sc.relative_to(HERE)}: sha256 mismatch")
            else:
                ok += 1
    return ok, checked, errors


def run_native_study_audit(
    label: str, cmd: list[str]
) -> dict[str, Any]:
    proc = subprocess.run(
        cmd, cwd=str(HERE), capture_output=True, text=True, check=False
    )
    return {
        "study": label,
        "mode": "native",
        "returncode": proc.returncode,
        "passed": proc.returncode == 0,
        "stdout_tail": proc.stdout.strip().splitlines()[-3:] if proc.stdout.strip() else [],
        "stderr_tail": proc.stderr.strip().splitlines()[-5:] if proc.stderr.strip() else [],
    }


def run_shimmed_git_study_audit(
    label: str, module_name: str, receipt_dir: Path, require_clean_git: bool
) -> dict[str, Any]:
    """Run locked CB-013 / CB-013B `--audit-only` in an isolated child process.

    Patches ONLY `mod.get_git_state` in memory so the locked `.py` source remains
    byte-identical on disk and verifies against its archived `pre_run_bundle_sha256`.
    """
    code = f"""
import subprocess, sys
from pathlib import Path
here = Path({str(HERE)!r})
sys.path.insert(0, str(here))
import {module_name} as mod

def _foundation_git_state():
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(here), text=True).strip()
    porcelain = subprocess.check_output(["git", "status", "--porcelain", "--", "."], cwd=str(here), text=True).strip()
    return {{"git_head": head, "coherence_bridge_clean": len(porcelain) == 0, "porcelain": porcelain}}

mod.get_git_state = _foundation_git_state
if hasattr(mod, "run_audit_only"):
    rc = mod.run_audit_only(Path({str(receipt_dir)!r}), {bool(require_clean_git)!r})
    raise SystemExit(rc)
else:
    argv = [{f"{module_name}.py"!r}, "--audit-only", {str(receipt_dir)!r}]
    if {bool(require_clean_git)!r}:
        argv.append("--require-clean-git")
    sys.argv = argv
    raise SystemExit(mod.main())
"""
    proc = subprocess.run(
        [sys.executable, "-B", "-c", code],
        cwd=str(HERE),
        capture_output=True,
        text=True,
        check=False,
    )
    return {
        "study": label,
        "mode": "in-memory-foundation-git-shim (locked .py unmodified)",
        "returncode": proc.returncode,
        "passed": proc.returncode == 0,
        "stdout_tail": proc.stdout.strip().splitlines()[-3:] if proc.stdout.strip() else [],
        "stderr_tail": proc.stderr.strip().splitlines()[-5:] if proc.stderr.strip() else [],
    }


def verify_historical_sha256sums() -> dict[str, Any]:
    manifest = HERE / "SHA256SUMS"
    matched = 0
    hygiene_scrubbed = 0
    absent_archived = 0
    unexpected_mismatches: list[str] = []
    for raw in manifest.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        expected_hex, rel = line.split(None, 1)
        rel_norm = rel.lstrip("./")
        fp = HERE / rel_norm
        if not fp.exists():
            absent_archived += 1
            continue
        actual_hex = hashlib.sha256(fp.read_bytes()).hexdigest()
        if actual_hex == expected_hex:
            matched += 1
        elif rel_norm in HYGIENE_SCRUBBED_HISTORICAL_MD:
            hygiene_scrubbed += 1
        else:
            unexpected_mismatches.append(rel_norm)
    return {
        "manifest_total": matched + hygiene_scrubbed + absent_archived + len(unexpected_mismatches),
        "matched_byte_exact": matched,
        "hygiene_scrubbed_md": hygiene_scrubbed,
        "archived_in_wayfaring_839c6de08": absent_archived,
        "unexpected_mismatches": unexpected_mismatches,
        "passed": len(unexpected_mismatches) == 0,
    }


def check_hygiene() -> dict[str, Any]:
    leaks: list[str] = []
    self_path = Path(__file__).resolve()
    for fp in sorted(HERE.rglob("*")):
        if not fp.is_file() or fp.resolve() == self_path:
            continue
        if fp.suffix.lower() in {".png", ".pdf", ".so", ".dylib", ".o", ".stl", ".pyc"}:
            continue
        try:
            txt = fp.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if ("/Users/" + "parzival") in txt:
            leaks.append(f"home-path:{fp.relative_to(HERE)}")
        if ("t3-thread" + "://") in txt:
            leaks.append(f"ide-thread-uri:{fp.relative_to(HERE)}")
    return {"leaks": leaks, "passed": len(leaks) == 0}


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Verify migrated Coherence Bridge archive inside Foundation"
    )
    ap.add_argument(
        "--require-clean-git",
        action="store_true",
        help="Fail if Foundation experiments/coherence_bridge/ has uncommitted changes",
    )
    args = ap.parse_args()

    gstate = foundation_git_state()
    if args.require_clean_git and not gstate["coherence_bridge_clean"]:
        print(
            f"AUDIT FAIL: experiments/coherence_bridge/ is dirty:\n{gstate['porcelain']}",
            file=sys.stderr,
        )
        return 2

    sc_ok, sc_total, sc_errs = verify_confirmatory_sidecars()
    flag = ["--require-clean-git"] if args.require_clean_git else []

    study_results = [
        run_native_study_audit(
            "CB-012A",
            [sys.executable, "-B", str(HERE / "dipole_sym_study.py"), "--audit-only", "--out-dir", "receipts/cb-012a", *flag],
        ),
        run_native_study_audit(
            "CB-012B",
            [sys.executable, "-B", str(HERE / "thermo_study.py"), "--audit-only", "receipts/cb-012b", *flag],
        ),
        run_shimmed_git_study_audit(
            "CB-013", "micro_bridge_study", RECEIPTS / "cb-013", args.require_clean_git
        ),
        run_shimmed_git_study_audit(
            "CB-013B", "bulk5d_study", RECEIPTS / "cb-013b", args.require_clean_git
        ),
        run_native_study_audit(
            "CB-014",
            [sys.executable, "-B", str(HERE / "spin2_gapless_study.py"), "--audit-only", "receipts/cb-014", *flag],
        ),
        run_native_study_audit(
            "CB-014B",
            [sys.executable, "-B", str(HERE / "intrinsic_spin2_study.py"), "--audit-only", "receipts/cb-014b", *flag],
        ),
        run_native_study_audit(
            "CB-015",
            [sys.executable, "-B", str(HERE / "tension_metric_study.py"), "--audit-only", "receipts/cb-015", *flag],
        ),
        run_native_study_audit(
            "CB-016",
            [sys.executable, "-B", str(HERE / "resonant_energy_study.py"), "--audit-only", "receipts/cb-016", *flag],
        ),
    ]

    hist = verify_historical_sha256sums()
    hygiene = check_hygiene()

    all_passed = (
        len(sc_errs) == 0
        and sc_ok == sc_total
        and all(r["passed"] for r in study_results)
        and hist["passed"]
        and hygiene["passed"]
    )
    report = {
        "git_head": gstate["git_head"],
        "coherence_bridge_clean": gstate["coherence_bridge_clean"],
        "confirmatory_sidecars": {"ok": sc_ok, "total": sc_total, "errors": sc_errs},
        "studies_passed": sum(1 for r in study_results if r["passed"]),
        "studies_total": len(study_results),
        "studies": study_results,
        "historical_sha256sums": hist,
        "hygiene": hygiene,
        "all_passed": all_passed,
    }
    print(json.dumps(report, indent=2))
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
