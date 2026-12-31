"""CB-009 provenance ledger, deterministic archive writer, and Lean companion verifier."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys
from typing import Any

import numpy as np

from ctrl_engine import C99_SHA256

BRIDGE_DIR = Path(__file__).resolve().parent

CODE_FILES = [
    "ActiveGravityControl.lean",
    "ctrl_engine.py",
    "ctrl_controls.py",
    "ctrl_ledger.py",
    "ctrl_score.py",
    "ctrl_audit.py",
    "ctrl_rehearse.py",
    "ctrl_study.py",
    "cb-009.md",
]

SHARED_COMMITTED_MODULES = [
    "metric_engine.py",
    "metric_calib.py",
    "spin_engine.py",
    "spin_controls.py",
    "su2_engine.py",
    "su2_controls.py",
]

REQUIRED_NPZ_KEYS = (
    "K_anti_near_mean",
    "K_anti_near_sc",
    "K_anti_far_mean",
    "K_sky_only_sc",
    "K_sky_cloak_sc",
    "K_sky_overcool_sc",
    "K_sky_bal_sc",
    "K_sky_excess_sc",
    "K_dip_plus_mean",
    "K_dip_minus_mean",
)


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
            cwd=cwd.parents[2],
            text=True,
        ).strip()
        return head, bool(st)
    except Exception:
        return "UNKNOWN", True


def check_lean_companion(base_dir: Path = BRIDGE_DIR) -> dict[str, Any]:
    lean_path = base_dir / "ActiveGravityControl.lean"
    log_path = base_dir / "receipts" / "lean-009.log"
    lean_sha = sha256_file(lean_path) if lean_path.exists() else ""
    log_sha = sha256_file(log_path) if log_path.exists() else ""
    log_txt = log_path.read_text(encoding="utf-8") if log_path.exists() else ""
    has_sorry = ("sorryAx" in log_txt) or ("uses 'sorry'" in log_txt)
    has_error = ("error:" in log_txt) or ("Try this:" in log_txt)
    n_theorems = log_txt.count("'CoherenceBridge.ActiveGravityControl.")
    return {
        "lean_file": "ActiveGravityControl.lean",
        "lean_sha256": lean_sha,
        "log_file": "receipts/lean-009.log",
        "log_sha256": log_sha,
        "n_verified_theorems": int(n_theorems),
        "zero_sorry": bool(not has_sorry),
        "zero_error": bool(not has_error),
        "ok": bool(lean_sha and log_sha and (not has_sorry) and (not has_error) and n_theorems >= 18),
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
    txt = json.dumps(_to_builtin(obj), indent=2, sort_keys=True, allow_nan=False) + "\n"
    path.write_text(txt, encoding="utf-8")
    return sha256(txt.encode("utf-8")).hexdigest()


def save_block_archive(
    out_dir: Path,
    block_id: int,
    calib: dict[str, Any],
    p1_rec: dict[str, Any],
    p1_arrays: dict[str, np.ndarray],
    p2_rec: dict[str, Any],
    p2_arrays: dict[str, np.ndarray],
    p3_rec: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, str]]:
    """Save deterministic per-block JSON + compressed NPZ field snapshot (ZERO timing fields or host paths)."""
    blk_dir = out_dir / "blocks"
    blk_dir.mkdir(parents=True, exist_ok=True)
    npz_rel = f"blocks/block_{block_id:02d}.npz"
    json_rel = f"blocks/block_{block_id:02d}.json"
    npz_path = out_dir / npz_rel
    json_path = out_dir / json_rel

    all_arrays = {}
    all_arrays.update(p1_arrays)
    all_arrays.update(p2_arrays)
    np.savez_compressed(npz_path, **{k: np.asarray(all_arrays[k], dtype=np.float64) for k in REQUIRED_NPZ_KEYS})
    npz_sha = sha256_file(npz_path)

    rec = {
        "block_id": int(block_id),
        "npz_file": npz_rel,
        "npz_sha256": npz_sha,
        "calib": calib,
        "pillar1_antibowl": p1_rec,
        "pillar2_skyrmion_control": p2_rec,
        "pillar3_live_pacing": p3_rec,
    }
    json_sha = write_json_canonical(json_path, rec)
    entry = {
        "block_id": int(block_id),
        "json_file": json_rel,
        "json_sha256": json_sha,
        "npz_file": npz_rel,
        "npz_sha256": npz_sha,
    }
    return rec, entry


def capture_pre_run_provenance(base_dir: Path = BRIDGE_DIR) -> dict[str, Any]:
    """Capture immutable pre-run provenance BEFORE any simulation writes files into out_dir."""
    bundle_sha, file_digests = compute_code_bundle_sha256(base_dir)
    shared_digests = {
        fn: sha256_file(base_dir / fn) for fn in SHARED_COMMITTED_MODULES if (base_dir / fn).exists()
    }
    head, dirty = git_head_and_dirty(base_dir)
    lean_info = check_lean_companion(base_dir)
    return {
        "git_head": head,
        "git_dirty": bool(dirty),
        "c99_sha256": C99_SHA256,
        "pre_run_bundle_sha256": bundle_sha,
        "code_file_sha256": file_digests,
        "shared_module_sha256": shared_digests,
        "lean_companion": lean_info,
    }


def write_study_archive(
    out_dir: Path,
    run_mode: str,
    stage_ids: dict[str, int],
    n_blocks: int,
    deterministic: dict[str, Any],
    block_entries: list[dict[str, Any]],
    evaluation: dict[str, Any],
    timings: dict[str, Any],
    base_dir: Path = BRIDGE_DIR,
    pre_run_provenance: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Write deterministic manifest.json, deterministic.json, summary.json, and non-replayed timings.json."""
    out_dir.mkdir(parents=True, exist_ok=True)
    prov = pre_run_provenance if pre_run_provenance is not None else capture_pre_run_provenance(base_dir)

    det_sha = write_json_canonical(out_dir / "deterministic.json", deterministic)
    summary_obj = {
        "experiment": "CB-009",
        "run_mode": run_mode,
        "n_blocks": int(n_blocks),
        "pre_run_bundle_sha256": prov["pre_run_bundle_sha256"],
        "evaluation": evaluation,
    }
    sum_sha = write_json_canonical(out_dir / "summary.json", summary_obj)

    manifest = {
        "experiment": "CB-009",
        "philox_namespace": "0xCB09",
        "run_mode": run_mode,
        "n_blocks": int(n_blocks),
        "stage_ids": stage_ids,
        "git_head": prov["git_head"],
        "git_dirty": bool(prov["git_dirty"]),
        "c99_sha256": prov["c99_sha256"],
        "pre_run_bundle_sha256": prov["pre_run_bundle_sha256"],
        "code_file_sha256": prov["code_file_sha256"],
        "shared_module_sha256": prov["shared_module_sha256"],
        "lean_companion": prov["lean_companion"],
        "deterministic_sha256": det_sha,
        "summary_sha256": sum_sha,
        "blocks": sorted(block_entries, key=lambda e: int(e["block_id"])),
        "platform": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "machine": platform.machine(),
            "system": platform.system(),
        },
    }
    write_json_canonical(out_dir / "manifest.json", manifest)
    write_json_canonical(out_dir / "timings.json", timings)
    return manifest
