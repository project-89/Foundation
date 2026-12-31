"""CB-007 provenance ledger, deterministic archive writer, and raw-row extractor."""
from __future__ import annotations

from hashlib import sha256
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from typing import Any

import numpy as np

from spin_engine import C99_SHA256

BRIDGE_DIR = Path(__file__).resolve().parent

CODE_FILES = [
    "MicroscopicInertia.lean",
    "spin_engine.py",
    "spin_controls.py",
    "spin_ledger.py",
    "spin_score.py",
    "spin_audit.py",
    "spin_rehearse.py",
    "spin_study.py",
    "cb-007.md",
]


def sha256_file(path: Path) -> str:
    h = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def compute_code_bundle_sha256(base_dir: Path = BRIDGE_DIR) -> tuple[str, dict[str, str]]:
    digests: dict[str, str] = {}
    h = sha256()
    for name in CODE_FILES:
        p = base_dir / name
        d = sha256_file(p)
        digests[name] = d
        h.update(f"{name}:{d}\n".encode("utf-8"))
    return h.hexdigest(), digests


def git_head_and_dirty(cwd: Path = BRIDGE_DIR) -> tuple[str, bool]:
    try:
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=cwd, text=True).strip()
        st = subprocess.check_output(
            ["git", "status", "--porcelain", "--", "experiments/physics/coherence_bridge"],
            cwd=cwd.parents[2], text=True,
        ).strip()
        return head, bool(st)
    except Exception:
        return "UNKNOWN", True


def check_lean_companion(base_dir: Path = BRIDGE_DIR) -> dict[str, Any]:
    lean_path = base_dir / "MicroscopicInertia.lean"
    log_path = base_dir / "receipts" / "lean-007.log"
    lean_sha = sha256_file(lean_path) if lean_path.exists() else ""
    log_sha = sha256_file(log_path) if log_path.exists() else ""
    log_txt = log_path.read_text(encoding="utf-8") if log_path.exists() else ""
    has_sorry = ("sorryAx" in log_txt) or ("uses 'sorry'" in log_txt)
    has_error = ("error:" in log_txt)
    n_theorems = log_txt.count("'CoherenceBridge.MicroscopicInertia.")
    return {
        "lean_file": "MicroscopicInertia.lean",
        "lean_sha256": lean_sha,
        "log_file": "receipts/lean-007.log",
        "log_sha256": log_sha,
        "n_verified_theorems": int(n_theorems),
        "zero_sorry": bool(not has_sorry),
        "zero_error": bool(not has_error),
        "ok": bool(lean_sha and log_sha and (not has_sorry) and (not has_error) and n_theorems >= 23),
    }


def _to_builtin(obj: Any) -> Any:
    if isinstance(obj, (bool, np.bool_)):
        return bool(obj)
    if isinstance(obj, (int, np.integer)):
        return int(obj)
    if isinstance(obj, (float, np.floating)):
        return float(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, dict):
        return {str(k): _to_builtin(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_to_builtin(v) for v in obj]
    return obj


def write_json_canonical(path: Path, obj: Any) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    txt = json.dumps(_to_builtin(obj), indent=2, sort_keys=True) + "\n"
    path.write_text(txt, encoding="utf-8")
    return sha256(txt.encode("utf-8")).hexdigest()


def save_block_archive(
    out_dir: Path,
    block_id: int,
    calib: dict[str, Any],
    bowl: dict[str, Any],
    fly_conf: dict[str, Any],
    ruler_clk: dict[str, Any],
    active: dict[str, Any],
    pillar3: dict[str, Any],
) -> dict[str, str]:
    """Write deterministic per-block JSON record + compressed NPZ field archive (no wall-clock times!)."""
    bdir = out_dir / "blocks"
    bdir.mkdir(parents=True, exist_ok=True)
    npz_path = bdir / f"block_{block_id:02d}.npz"
    np.savez_compressed(
        npz_path,
        K_oh=bowl["K_oh"],
        K_sc_phys=bowl["K_sc_phys"],
        K_final=bowl["K_final"],
        tail_series=bowl["tail_series"],
    )
    npz_sha = sha256_file(npz_path)

    bowl_meta = {
        k: v for k, v in bowl.items()
        if k not in ("K_mean", "K_oh", "K_sc_phys", "K_final", "tail_series")
    }
    bowl_meta["npz_file"] = f"blocks/block_{block_id:02d}.npz"
    bowl_meta["npz_sha256"] = npz_sha

    rec = {
        "block_id": int(block_id),
        "calib": calib,
        "bowl": bowl_meta,
        "fly_conf": fly_conf,
        "ruler_clk": ruler_clk,
        "active": active,
        "pillar3": pillar3,
    }
    json_path = bdir / f"block_{block_id:02d}.json"
    json_sha = write_json_canonical(json_path, rec)
    return {
        f"blocks/block_{block_id:02d}.json": json_sha,
        f"blocks/block_{block_id:02d}.npz": npz_sha,
    }


def build_manifest(
    run_mode: str,
    n_blocks: int,
    stage_ids: dict[str, int],
    artifact_hashes: dict[str, str],
    base_dir: Path = BRIDGE_DIR,
) -> dict[str, Any]:
    bundle_sha, code_digests = compute_code_bundle_sha256(base_dir)
    head, dirty = git_head_and_dirty(base_dir)
    return {
        "experiment": "CB-007",
        "run_mode": run_mode,
        "n_blocks": int(n_blocks),
        "philox_namespace": "0xCB07",
        "stage_ids": stage_ids,
        "git_head": head,
        "git_bridge_dirty": dirty,
        "c99_sha256": C99_SHA256,
        "code_bundle_sha256": bundle_sha,
        "code_digests": code_digests,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "python_version": sys.version.split()[0],
        "numpy_version": np.__version__,
        "cpu_count": os.cpu_count(),
        "artifact_sha256": dict(sorted(artifact_hashes.items())),
    }
