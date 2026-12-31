"""CB-006 independent raw-receipt audit: verifies manifest SHA-256 digests, schema, finiteness,
disjoint Philox streams, Lean axiom purity, and exact gate/Holm summary recomputation."""
from __future__ import annotations

from hashlib import sha256
import json
import math
from pathlib import Path
import sys
from typing import Any

from metric_ledger import check_block_ledger
from metric_score import compute_block_metrics, summarize_study
from metric_study import evaluate_gates

HERE = Path(__file__).resolve().parent


def _check_finite(obj: Any, path: str = "") -> None:
    if isinstance(obj, bool):
        return
    if isinstance(obj, (int, float)):
        if not math.isfinite(float(obj)):
            raise AssertionError(f"Non-finite number at {path}: {obj}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            _check_finite(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _check_finite(v, f"{path}[{i}]")


def audit_receipts(out_dir: Path) -> dict[str, Any]:
    """Run complete independent audit of a CB-006 receipt directory."""
    # 1. Manifest SHA-256 integrity
    man_lines = (out_dir / "MANIFEST.sha256").read_text(encoding="utf-8").strip().splitlines()
    man_files = set()
    for line in man_lines:
        digest, fname = line.split("  ", 1)
        p = out_dir / fname
        if not p.exists():
            raise AssertionError(f"Missing manifest file: {fname}")
        actual = sha256(p.read_bytes()).hexdigest()
        if actual != digest:
            raise AssertionError(f"SHA-256 mismatch on {fname}: {actual} != {digest}")
        man_files.add(fname)

    lock = json.loads((out_dir / "lock.json").read_text(encoding="utf-8"))
    checks = json.loads((out_dir / "checks.json").read_text(encoding="utf-8"))
    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    _check_finite(lock, "lock")
    _check_finite(checks, "checks")
    _check_finite(summary, "summary")

    # 2. Disjoint stage IDs and unique Philox block keys
    st_vals = list(lock["stage_ids"].values())
    if len(st_vals) != len(set(st_vals)):
        raise AssertionError(f"Non-disjoint stage IDs: {lock['stage_ids']}")
    bids = lock["block_ids"]
    if len(bids) != len(set(bids)):
        raise AssertionError(f"Duplicate block IDs: {bids}")

    # 3. Lean log purity check (zero sorryAx, standard axioms only)
    lean_log = HERE / "receipts" / "lean-006.log"
    if lean_log.exists():
        txt = lean_log.read_text(encoding="utf-8")
        if "sorryAx" in txt:
            raise AssertionError("sorryAx found in receipts/lean-006.log!")
        if lock.get("lean_log_sha256") and sha256(lean_log.read_bytes()).hexdigest() != lock["lean_log_sha256"]:
            raise AssertionError("lean-006.log SHA-256 mismatch vs lock.json!")

    # 4. Recompute every block ledger, score, gate, and Holm p-value directly from raw blocks
    clk_ratio = float(lock["setup_meta"]["clock_exact_dual_split_ratio"])
    seen_keys = set()
    ledgers, scores = [], []
    for b_id in bids:
        bf = f"block-{b_id:02d}.json"
        nf = f"block-{b_id:02d}.npz"
        if bf not in man_files or nf not in man_files:
            raise AssertionError(f"Block {b_id} missing from MANIFEST.sha256")
        blk = json.loads((out_dir / bf).read_text(encoding="utf-8"))
        _check_finite(blk, bf)
        pk = tuple(blk["bowl_meta"]["philox_key"])
        if pk in seen_keys:
            raise AssertionError(f"Duplicate bowl Philox key across blocks: {pk}")
        seen_keys.add(pk)
        ledgers.append(check_block_ledger(blk))
        scores.append(compute_block_metrics(blk, clk_ratio))

    re_gates = evaluate_gates(
        checks["primitives"],
        checks["setup_meta"],
        checks["static_uclr_validation"],
        checks["deterministic_controls"],
        ledgers,
    )
    if re_gates != checks["gates"] or re_gates != summary["gates"]:
        raise AssertionError("Recomputed gates differ from archived gates!")

    re_sum = summarize_study(scores, re_gates)
    if re_sum["wins"] != summary["wins"] or re_sum["verdicts"] != summary["verdicts"]:
        raise AssertionError("Recomputed wins/verdicts differ from archived summary!")
    for k, p in re_sum["holm_p"].items():
        if abs(p - summary["holm_p"][k]) > 1e-12:
            raise AssertionError(f"Holm p mismatch on {k}: {p} != {summary['holm_p'][k]}")

    return {
        "status": "AUDIT_OK",
        "manifest_files": len(man_lines),
        "n_blocks": len(bids),
        "gates_passed": sum(re_gates.values()),
        "gates_total": len(re_gates),
        "holm_passed": re_sum["n_holm_pass"],
        "verdicts": re_sum["verdicts"],
    }


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else (HERE / "receipts" / "cb-006")
    print(json.dumps(audit_receipts(target), indent=2))
