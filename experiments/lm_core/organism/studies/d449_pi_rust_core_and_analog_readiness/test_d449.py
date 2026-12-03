"""
Pure-Physics Unit, Purity, Custody & Parity Verification Suite (`test_d449.py`) for Stage S13 (`d449`).

Strict hygiene: ZERO `scipy`, ZERO `pickle`, ZERO bare `assert` statements (uses `unittest.TestCase`).
"""
from __future__ import annotations

import ast
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d449_py_ref import (  # noqa: E402
    PyDampedSafeBgHbar,
    SchedulerViolationError,
    enforce_c1_scheduler_hard_off,
    enforce_local_gershgorin_cap,
    run_rust_python_parity_check,
)

CARGO_BIN = Path("/Users/parzival/.cargo/bin/cargo")
RUST_DIR = _PKG_DIR / "living_mind_pi_rs"
RUST_BIN = RUST_DIR / "target" / "release" / "living_mind_pi_rs"

FORBIDDEN_CORE_RS_TOKENS = ("argmax", "sort", "partial_cmp", "max_by", "min_by")
FORBIDDEN_PY_LINALG = ("svd", "eigh", "eig", "qr", "cholesky", "pinv", "lstsq", "solve", "det")


def check_core_rs_purity() -> dict[str, object]:
    """Verify ZERO argmax/sort/partial_cmp/max_by/min_by occurrences in `src/core.rs`."""
    core_rs = RUST_DIR / "src" / "core.rs"
    text = core_rs.read_text(encoding="utf-8")
    hits: dict[str, list[int]] = {}
    for tok in FORBIDDEN_CORE_RS_TOKENS:
        pattern = re.compile(rf"\b{re.escape(tok)}\b")
        lines = [idx + 1 for idx, line in enumerate(text.splitlines()) if pattern.search(line)]
        if lines:
            hits[tok] = lines
    return {"file": str(core_rs), "clean": len(hits) == 0, "hits": hits}


def check_python_purity_and_zero_bare_asserts() -> dict[str, object]:
    """Verify zero bare `assert`s across all executed Python modules and zero forbidden calls in core ref."""
    py_files = ["d449_py_ref.py", "run_d449.py", "test_d449.py"]
    bare_asserts: dict[str, list[int]] = {}
    forbidden_ref_calls: list[str] = []
    banned_imports: list[str] = []

    for rel in py_files:
        p = _PKG_DIR / rel
        if not p.is_file():
            continue
        tree = ast.parse(p.read_text(encoding="utf-8"), filename=rel)
        assert_lines = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Assert)]
        if assert_lines:
            bare_asserts[rel] = assert_lines
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    if top in ("scipy", "torch", "tensorflow", "jax", "sklearn", "pickle"):
                        banned_imports.append(f"{rel}:{node.lineno}:{alias.name}")
            elif isinstance(node, ast.ImportFrom) and node.module:
                top = node.module.split(".")[0]
                if top in ("scipy", "torch", "tensorflow", "jax", "sklearn", "pickle"):
                    banned_imports.append(f"{rel}:{node.lineno}:{node.module}")

    # AST audit of d449_py_ref.py for zero argmax / forbidden linalg
    ref_path = _PKG_DIR / "d449_py_ref.py"
    ref_tree = ast.parse(ref_path.read_text(encoding="utf-8"), filename="d449_py_ref.py")
    for node in ast.walk(ref_tree):
        if isinstance(node, ast.Attribute) and node.attr in (FORBIDDEN_PY_LINALG + ("argmax", "argsort")):
            forbidden_ref_calls.append(f"d449_py_ref.py:{node.lineno}:.{node.attr}")
        if isinstance(node, ast.Name) and node.id in ("argmax", "argsort"):
            forbidden_ref_calls.append(f"d449_py_ref.py:{node.lineno}:{node.id}")

    return {
        "clean": len(bare_asserts) == 0 and len(forbidden_ref_calls) == 0 and len(banned_imports) == 0,
        "bare_asserts": bare_asserts,
        "forbidden_ref_calls": forbidden_ref_calls,
        "banned_imports": banned_imports,
    }


def run_cargo_test_release() -> dict[str, object]:
    """Run `cargo test --release` and verify 0 warnings and 100% test pass."""
    proc = subprocess.run(
        [str(CARGO_BIN), "test", "--release"],
        cwd=str(RUST_DIR),
        capture_output=True,
        text=True,
        check=False,
    )
    combined = proc.stdout + "\n" + proc.stderr
    warning_lines = [ln for ln in combined.splitlines() if ln.strip().startswith("warning:")]
    passed_counts = [int(m) for m in re.findall(r"test result: ok\. (\d+) passed; 0 failed;", combined)]
    total_passed = sum(passed_counts)
    return {
        "returncode": int(proc.returncode),
        "total_passed": int(total_passed),
        "warning_count": len(warning_lines),
        "clean": proc.returncode == 0 and len(warning_lines) == 0 and total_passed >= 16,
        "warnings": warning_lines,
    }


class TestD449StageS13(unittest.TestCase):
    def test_01_core_rs_zero_argmax_sort_purity(self) -> None:
        res = check_core_rs_purity()
        self.assertTrue(res["clean"], f"core.rs purity violation: {res}")

    def test_02_python_purity_and_zero_bare_asserts(self) -> None:
        res = check_python_purity_and_zero_bare_asserts()
        self.assertTrue(res["clean"], f"Python purity violation: {res}")

    def test_03_cargo_test_release_and_zero_warnings(self) -> None:
        res = run_cargo_test_release()
        self.assertTrue(res["clean"], f"cargo test --release failed or warned: {res}")

    def test_04_rust_vs_python_parity_and_r3_vault_zero_byte_diff(self) -> None:
        if not RUST_BIN.is_file():
            subprocess.run([str(CARGO_BIN), "build", "--release"], cwd=str(RUST_DIR), check=True)
        res = run_rust_python_parity_check(RUST_BIN, seed=44901)
        self.assertTrue(res["float_parity_le_1e12"], f"Float parity > 1e-12: {res}")
        self.assertTrue(res["r3_vault_zero_byte_diff"], f"R3 vault byte diff != 0: {res}")
        self.assertTrue(res["r3_vault_discrete_fiber_exact"])
        self.assertEqual(res["py_max_outer_filler_drift"], 0.0)

    def test_05_python_scheduler_hard_off_and_homeostat(self) -> None:
        with self.assertRaises(SchedulerViolationError):
            enforce_c1_scheduler_hard_off(True, False)
        with self.assertRaises(SchedulerViolationError):
            enforce_c1_scheduler_hard_off(False, True)
        with self.assertRaises(SchedulerViolationError):
            enforce_c1_scheduler_hard_off(True, True)
        enforce_c1_scheduler_hard_off(False, False)

        hom = PyDampedSafeBgHbar()
        import numpy as np

        drives = np.array([0.85, 4.0, 4.0, 4.0], dtype=np.float64)
        for _ in range(200):
            hb = hom.update_from_masks(drives, [True] * 4, [True, False, False, False])
            self.assertLessEqual(hb, hom.safe_cap() + 1e-12)

    def test_06_local_gershgorin_cap(self) -> None:
        import numpy as np

        rng = np.random.default_rng(44901)
        w = rng.standard_normal((16, 16)) * 3.0
        w_cap, max_l1 = enforce_local_gershgorin_cap(w, 0.82)
        self.assertLessEqual(max_l1, 0.82 + 1e-12)
        self.assertLess(float(np.max(np.abs(w_cap - w_cap.T))), 1e-14)
        self.assertEqual(float(np.max(np.abs(np.diag(w_cap)))), 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
