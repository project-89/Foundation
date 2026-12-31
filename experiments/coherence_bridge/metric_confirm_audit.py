"""Independent receipt auditor for CB-006B: recomputes SHA-256 manifest, block ledgers,
all 5 Pillar I & II integrity gates, 7-test Holm-Bonferroni p-values, and verdicts."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import sys
from typing import Any

from metric_confirm_study import (
    check_v2_block_ledger,
    compute_v2_block_metrics,
    evaluate_v2_gates,
    summarize_v2_study,
)


def audit_receipts(out_dir: Path) -> dict[str, Any]:
    man_path = out_dir / "MANIFEST.sha256"
    if not man_path.exists():
        raise AssertionError(f"Missing {man_path}")
    lines = [l for l in man_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    seen = set()
    for line in lines:
        digest, fname = line.split("  ", 1)
        fp = out_dir / fname
        if not fp.exists():
            raise AssertionError(f"Missing manifest file {fname}")
        actual = sha256(fp.read_bytes()).hexdigest()
        if actual != digest:
            raise AssertionError(f"Digest mismatch for {fname}: {actual} != {digest}")
        seen.add(fname)

    lock = json.loads((out_dir / "lock.json").read_text(encoding="utf-8"))
    checks = json.loads((out_dir / "checks.json").read_text(encoding="utf-8"))
    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))

    bids = lock["block_ids"]
    if len(set(bids)) != len(bids):
        raise AssertionError("Duplicate block IDs in lock.json")
    for b_id in bids:
        for ext in ("json", "npz"):
            fn = f"block-{b_id:02d}.{ext}"
            if fn not in seen:
                raise AssertionError(f"{fn} missing from MANIFEST.sha256")

    clk_ratio = float(lock["setup_meta"]["clock_exact_dual_split_ratio"])
    ledgers, scores = [], []
    for b_id in bids:
        blk = json.loads((out_dir / f"block-{b_id:02d}.json").read_text(encoding="utf-8"))
        lg = check_v2_block_ledger(blk)
        sc = compute_v2_block_metrics(blk, clk_ratio)
        if lg != blk["ledger"]:
            raise AssertionError(f"Block {b_id} ledger mismatch!")
        if sc["wins"] != blk["score"]["wins"]:
            raise AssertionError(f"Block {b_id} win mismatch!")
        ledgers.append(lg)
        scores.append(sc)

    re_gates = evaluate_v2_gates(
        checks["primitives"],
        checks["setup_meta"],
        checks["static_uclr_validation"],
        checks["deterministic_controls"],
        ledgers,
    )
    if re_gates != checks["gates"] or re_gates != summary["gates"]:
        raise AssertionError("Recomputed gates do not match checks.json / summary.json")

    re_sum = summarize_v2_study(scores, re_gates)
    if re_sum["wins"] != summary["wins"] or re_sum["verdicts"] != summary["verdicts"]:
        raise AssertionError("Recomputed wins/verdicts mismatch!")
    for k, pv in re_sum["holm_p"].items():
        if abs(pv - summary["holm_p"][k]) > 1e-12:
            raise AssertionError(f"Holm p mismatch on {k}: {pv} != {summary['holm_p'][k]}")

    return {
        "status": "AUDIT_OK",
        "manifest_files": len(lines),
        "n_blocks": len(bids),
        "gates_passed": int(sum(re_gates.values())),
        "gates_total": len(re_gates),
        "holm_passed": int(re_sum["n_holm_pass"]),
        "holm_total": len(re_sum["holm_pass"]),
        "verdicts": re_sum["verdicts"],
    }


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else (Path(__file__).resolve().parent / "receipts" / "cb-006b")
    print(json.dumps(audit_receipts(target), indent=2))
