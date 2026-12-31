"""CB-008 provenance ledger, deterministic archive writer, and Lean companion verifier."""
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

from su2_engine import C99_SHA256

BRIDGE_DIR = Path(__file__).resolve().parent

CODE_FILES = [
    "UnifiedSU2Substrate.lean",
    "su2_engine.py",
    "su2_controls.py",
    "su2_ledger.py",
    "su2_score.py",
    "su2_audit.py",
    "su2_rehearse.py",
    "su2_study.py",
    "cb-008.md",
]

SHARED_COMMITTED_MODULES = [
    "metric_engine.py",
    "metric_calib.py",
    "spin_engine.py",
    "spin_controls.py",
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
    lean_path = base_dir / "UnifiedSU2Substrate.lean"
    log_path = base_dir / "receipts" / "lean-008.log"
    lean_sha = sha256_file(lean_path) if lean_path.exists() else ""
    log_sha = sha256_file(log_path) if log_path.exists() else ""
    log_txt = log_path.read_text(encoding="utf-8") if log_path.exists() else ""
    has_sorry = ("sorryAx" in log_txt) or ("uses 'sorry'" in log_txt)
    has_error = ("error:" in log_txt)
    n_theorems = log_txt.count("'CoherenceBridge.UnifiedSU2Substrate.")
    return {
        "lean_file": "UnifiedSU2Substrate.lean",
        "lean_sha256": lean_sha,
        "log_file": "receipts/lean-008.log",
        "log_sha256": log_sha,
        "n_verified_theorems": int(n_theorems),
        "zero_sorry": bool(not has_sorry),
        "zero_error": bool(not has_error),
        "ok": bool(lean_sha and log_sha and (not has_sorry) and (not has_error) and n_theorems >= 26),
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
    star_bowls: dict[str, Any],
    star_gravity: dict[str, Any],
    sky_block: dict[str, Any],
    pillar4: dict[str, Any],
) -> dict[str, str]:
    """Write deterministic per-block JSON + compressed NPZ field archive (zero timestamps)."""
    bdir = out_dir / "blocks"
    bdir.mkdir(parents=True, exist_ok=True)
    npz_path = bdir / f"block_{block_id:02d}.npz"
    np.savez_compressed(
        npz_path,
        K_star_near_mean=star_bowls["near"]["K_mean"],
        K_star_near_sc=star_bowls["near"]["K_sc_phys"],
        K_star_far_mean=star_bowls["far"]["K_mean"],
        K_sky_mean=sky_block["sky_bowl_arrays"]["K_mean"],
        K_sky_sc=sky_block["sky_bowl_arrays"]["K_sc_phys"],
    )
    npz_sha = sha256_file(npz_path)

    star_meta = {
        "near": {k: v for k, v in star_bowls["near"].items() if not isinstance(v, np.ndarray)},
        "far": {k: v for k, v in star_bowls["far"].items() if not isinstance(v, np.ndarray)},
        "amp_near_over_far": star_bowls["amp_near_over_far"],
        "dK_uclr_static_tot": star_bowls["dK_uclr_static_tot"],
        "uclr_vs_thermal_rel": star_bowls["uclr_vs_thermal_rel"],
        "radial_profile_near": star_bowls["radial_profile_near"],
    }
    sky_meta = {k: v for k, v in sky_block.items() if k != "sky_bowl_arrays"}

    record = {
        "block_id": int(block_id),
        "calib": calib,
        "star_bowls": star_meta,
        "star_gravity": star_gravity,
        "skyrmion_block": sky_meta,
        "pillar4": pillar4,
        "npz_file": f"blocks/block_{block_id:02d}.npz",
        "npz_sha256": npz_sha,
    }
    json_path = bdir / f"block_{block_id:02d}.json"
    json_sha = write_json_canonical(json_path, record)
    return {
        "json_file": f"blocks/block_{block_id:02d}.json",
        "json_sha256": json_sha,
        "npz_file": f"blocks/block_{block_id:02d}.npz",
        "npz_sha256": npz_sha,
    }


def write_manifest(
    out_dir: Path,
    run_mode: str,
    n_blocks: int,
    stage_ids: dict[str, int],
    git_head: str,
    git_dirty: bool,
    bundle_sha: str,
    file_digests: dict[str, str],
    lean_info: dict[str, Any],
    block_hashes: list[dict[str, str]],
    det_sha: str,
    summary_sha: str,
) -> str:
    shared_digests = {
        name: sha256_file(BRIDGE_DIR / name)
        for name in SHARED_COMMITTED_MODULES
        if (BRIDGE_DIR / name).exists()
    }
    manifest = {
        "experiment": "CB-008",
        "run_mode": run_mode,
        "philox_namespace": "0xCB08",
        "n_blocks": int(n_blocks),
        "stage_ids": {str(k): int(v) for k, v in stage_ids.items()},
        "git_head": git_head,
        "git_dirty": bool(git_dirty),
        "pre_run_bundle_sha256": bundle_sha,
        "c99_sha256": C99_SHA256,
        "code_file_sha256": file_digests,
        "shared_module_sha256": shared_digests,
        "lean_companion": lean_info,
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "machine": platform.machine(),
            "system": platform.system(),
            "cpu_count": int(os.cpu_count() or 1),
        },
        "blocks": block_hashes,
        "deterministic_file": "deterministic.json",
        "deterministic_sha256": det_sha,
        "summary_file": "summary.json",
        "summary_sha256": summary_sha,
    }
    return write_json_canonical(out_dir / "manifest.json", manifest)
