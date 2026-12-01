"""
Strictly Read-Only Frozen Zero-NN Ear/Mouth, WikiText-2 Loader & Exact Rank-r Two-Subspace
Symmetric Mahalanobis Pullback (`W = G^{-1/2}`) Builder (`d434_data.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy`, ZERO ML/autograd/optimization libraries, ZERO `pickle`, ZERO bare `assert`s!
  - ZERO external dependency on `gauge_coherence_capital.py` (all Module 25/26 math is
    implemented cleanly and self-contained inside `d434_body.py` in pure NumPy/stdlib).

Strictly read-only external modules (ALL cryptographically locked in `PREREG_LOCK.json` & AST-audited):
  - `d433_data.py`, `d433_body.py` (unmodified `d433` `BlindFixedBgHbar` & `SU(2)_tiled` comparators)
  - `d432_data.py`, `d432_body.py` (`SymmetricMetricPullback`)
  - `d431_data.py`, `d431_body.py` (frozen train-only Ear/Mouth helpers & unmodified legacy `S0` comparator)
  - `d430_data.py`, `d425_data.py` (SHA-256-verified WikiText-2 Arrow IPC + Wikidata digests;
    `test_parsed_at_load = false` during `--mode dev` and `--write-lock`!)
  - `platonic-manifolds/zero_nn/nematic_lohe.py`
  - `platonic-manifolds/zero_nn/causal_nematic.py`
"""
from __future__ import annotations

import os
from pathlib import Path
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

_STUDY_DIR = Path(__file__).resolve().parent
_D433_DIR = _STUDY_DIR.parent / "d433_stage_s1b_s2_metriplectic_dual_task_nonabelian"
_D432_DIR = _STUDY_DIR.parent / "d432_stage_s0b_s1_symmetric_metric_commit_slots"
_D431_DIR = _STUDY_DIR.parent / "d431_stage_s0_coherence_capital_body"
_D430_DIR = _STUDY_DIR.parent / "d430_organ4d_theorem_guided_lm"
_D425_DIR = _STUDY_DIR.parent / "d425_organ4_procrustes_gauge_npd"

for _ext_dir in (str(_D433_DIR), str(_D432_DIR), str(_D431_DIR)):
    if _ext_dir not in sys.path:
        sys.path.append(_ext_dir)

from d433_data import (  # noqa: E402
    EXPECTED_V4_DATASET_SHA256,
    EXPECTED_V4_MANIFOLDS_SHA256,
    EXPECTED_WT2_SHA256,
    FROZEN_DATASET_FILES,
    PLATONIC_ZERO_NN_DIR,
    SymmetricMetricPullback,
    WIKIDATA_CACHE_DIR,
    WIKITEXT2_DIR,
    _require,
    build_causal_multiscale_context_stream,
    build_two_subspace_dom_basis,
    file_sha256,
    fill_mkn3_batch,
    get_frozen_wt2_ear_mouth as _d433_get_frozen_wt2_ear_mouth,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
    verify_all_frozen_dataset_digests,
)

# Keep d434 study directory strictly at sys.path[0]
for _other_dir in (str(_D425_DIR), str(_D430_DIR), str(_D431_DIR), str(_D432_DIR), str(_D433_DIR)):
    if _other_dir in sys.path:
        sys.path.remove(_other_dir)
        sys.path.append(_other_dir)
if str(_STUDY_DIR) in sys.path:
    sys.path.remove(str(_STUDY_DIR))
sys.path.insert(0, str(_STUDY_DIR))

# Exact list of EVERY read-only external Python module executed by d434 (ALL locked & AST-audited; ZERO scipy!)
EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    "d425_data.py": _D425_DIR / "d425_data.py",
    "d430_data.py": _D430_DIR / "d430_data.py",
    "d431_data.py": _D431_DIR / "d431_data.py",
    "d431_body.py": _D431_DIR / "d431_body.py",
    "d432_data.py": _D432_DIR / "d432_data.py",
    "d432_body.py": _D432_DIR / "d432_body.py",
    "d433_data.py": _D433_DIR / "d433_data.py",
    "d433_body.py": _D433_DIR / "d433_body.py",
    "platonic_zero_nn/nematic_lohe.py": PLATONIC_ZERO_NN_DIR / "nematic_lohe.py",
    "platonic_zero_nn/causal_nematic.py": PLATONIC_ZERO_NN_DIR / "causal_nematic.py",
}

# Kept strictly inside `d434_data` so isolated `Probe E` subprocess verifies
# `_FROZEN_EAR_MOUTH_CACHE == {}` (0 language artifacts loaded!).
_FROZEN_EAR_MOUTH_CACHE: dict[tuple[int, int, int, int, float, int], dict[str, Any]] = {}


def get_frozen_wt2_ear_mouth(
    *,
    min_count: int = 2,
    dim_total: int = 128,
    cc_steps: int = 35,
    r_dom: int = 10,
    kappa: float = 1.8,
    atlas_seed: int = 431000,
) -> dict[str, Any]:
    """
    Build and freeze the removable Zero-NN Language Ear/Mouth strictly on WikiText-2 `train`
    (`include_test = False` — NEVER parses `wikitext-test.arrow`!).

    Uses identical `atlas_seed = 431000` to Stages `S0`/`S0B`/`S1`/`S2` (`d431`/`d432`/`d433`) so
    every cross-stage comparison is 100% apples-to-apples with ZERO Ear/Mouth confound.
    """
    cache_key = (int(min_count), int(dim_total), int(cc_steps), int(r_dom), float(kappa), int(atlas_seed))
    if cache_key in _FROZEN_EAR_MOUTH_CACHE:
        return _FROZEN_EAR_MOUTH_CACHE[cache_key]
    bundle = _d433_get_frozen_wt2_ear_mouth(
        min_count=int(min_count),
        dim_total=int(dim_total),
        cc_steps=int(cc_steps),
        r_dom=int(r_dom),
        kappa=float(kappa),
        atlas_seed=int(atlas_seed),
    )
    _FROZEN_EAR_MOUTH_CACHE[cache_key] = bundle
    return bundle


__all__ = [
    "EXPECTED_V4_DATASET_SHA256",
    "EXPECTED_V4_MANIFOLDS_SHA256",
    "EXPECTED_WT2_SHA256",
    "EXTERNAL_READONLY_MODULES",
    "FROZEN_DATASET_FILES",
    "PLATONIC_ZERO_NN_DIR",
    "SymmetricMetricPullback",
    "WIKIDATA_CACHE_DIR",
    "WIKITEXT2_DIR",
    "_FROZEN_EAR_MOUTH_CACHE",
    "_require",
    "build_causal_multiscale_context_stream",
    "build_two_subspace_dom_basis",
    "file_sha256",
    "fill_mkn3_batch",
    "get_frozen_wt2_ear_mouth",
    "load_wikitext2_fullvocab_dataset",
    "row_l2_normalize",
    "verify_all_frozen_dataset_digests",
]
