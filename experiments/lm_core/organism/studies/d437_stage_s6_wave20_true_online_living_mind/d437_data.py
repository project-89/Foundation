"""
Strictly Read-Only Frozen Zero-NN Ear/Mouth (WikiText-2 & Penn Treebank 3rd-Look),
Real 3-Company Cross-Model Trace Loader (`exp_next_15`), & Symmetric Mahalanobis Pullback
(`W = G^{-1/2}`) Module (`d437_data.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy`, ZERO ML/autograd/optimization libraries, ZERO `pickle`, ZERO bare `assert`s!
  - Strictly enforces `test_parsed_at_load = False` for ALL THREE held-out corpora during
    `--mode dev` and `--write-lock`:
      1. `ptb.test.txt` (3rd sequential confirmatory look on Mikolov Penn Treebank)
      2. `wikitext-test.arrow` (WikiText-2 Probe A / B / S6-1 test partitions)
      3. `exp_next_15` `split == "test"` problems & 3-company traces (`fold_id = 0..19`)
  - Every frozen dataset file and every read-only external Python module is SHA-256 verified
    and locked in `PREREG_LOCK.json`.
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
_D436_DIR = _STUDY_DIR.parent / "d436_stage_s5_true_5organ_closed_loop_living_mind"
_D435_DIR = _STUDY_DIR.parent / "d435_stage_s4_closed_loop_unified_living_mind"
_D434_DIR = _STUDY_DIR.parent / "d434_stage_s3_unified_metriplectic_self_organizing_mind"
_D433_DIR = _STUDY_DIR.parent / "d433_stage_s1b_s2_metriplectic_dual_task_nonabelian"
_D432_DIR = _STUDY_DIR.parent / "d432_stage_s0b_s1_symmetric_metric_commit_slots"
_D431_DIR = _STUDY_DIR.parent / "d431_stage_s0_coherence_capital_body"
_D430_DIR = _STUDY_DIR.parent / "d430_organ4d_theorem_guided_lm"
_D425_DIR = _STUDY_DIR.parent / "d425_organ4_procrustes_gauge_npd"

for _ext_dir in (
    str(_D436_DIR),
    str(_D435_DIR),
    str(_D434_DIR),
    str(_D433_DIR),
    str(_D432_DIR),
    str(_D431_DIR),
):
    if _ext_dir not in sys.path:
        sys.path.append(_ext_dir)

from d436_data import (  # noqa: E402
    EXPECTED_EXP_NEXT_15_SHA256,
    EXPECTED_PTB_SHA256,
    EXPECTED_V4_DATASET_SHA256,
    EXPECTED_V4_MANIFOLDS_SHA256,
    EXPECTED_WT2_SHA256,
    EXP_NEXT_15_CACHE_DIR,
    EXP_NEXT_15_DONORS,
    EXTERNAL_READONLY_MODULES as _D436_EXTERNAL_READONLY_MODULES,
    FROZEN_DATASET_FILES,
    PLATONIC_ZERO_NN_DIR,
    PTB_CACHE_DIR,
    SymmetricMetricPullback,
    WIKIDATA_CACHE_DIR,
    WIKITEXT2_DIR,
    _require,
    build_causal_multiscale_context_stream,
    build_two_subspace_dom_basis,
    file_sha256,
    fill_mkn3_batch,
    get_frozen_ptb_ear_mouth as _d436_get_frozen_ptb_ear_mouth,
    get_frozen_wt2_ear_mouth as _d436_get_frozen_wt2_ear_mouth,
    load_exp_next_15_traces,
    load_ptb_dataset as _d436_load_ptb_dataset,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
    verify_all_frozen_dataset_digests,
)

# Keep d437 study directory strictly at sys.path[0]
for _other_dir in (
    str(_D425_DIR),
    str(_D430_DIR),
    str(_D431_DIR),
    str(_D432_DIR),
    str(_D433_DIR),
    str(_D434_DIR),
    str(_D435_DIR),
    str(_D436_DIR),
):
    if _other_dir in sys.path:
        sys.path.remove(_other_dir)
        sys.path.append(_other_dir)
if str(_STUDY_DIR) in sys.path:
    sys.path.remove(str(_STUDY_DIR))
sys.path.insert(0, str(_STUDY_DIR))

# Exact list of EVERY read-only external Python module executed by d437 (ALL locked & AST-audited; ZERO scipy!)
EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    **_D436_EXTERNAL_READONLY_MODULES,
    "d436_data.py": _D436_DIR / "d436_data.py",
    "d436_discovery.py": _D436_DIR / "d436_discovery.py",
    "d436_body.py": _D436_DIR / "d436_body.py",
}

# Kept strictly inside `d437_data` so isolated `Probe E` subprocess verifies BOTH caches are `{}`!
_FROZEN_EAR_MOUTH_CACHE: dict[tuple[int, int, int, int, float, int], dict[str, Any]] = {}
_FROZEN_PTB_EAR_MOUTH_CACHE: dict[tuple[int, int, int, float, int, int], dict[str, Any]] = {}


def get_frozen_wt2_ear_mouth(
    *,
    min_count: int = 2,
    dim_total: int = 128,
    cc_steps: int = 35,
    r_dom: int = 10,
    kappa: float = 1.8,
    atlas_seed: int = 431000,
) -> dict[str, Any]:
    """Build and freeze the removable Zero-NN WT-2 Ear/Mouth strictly on `train` (`include_test=False`)."""
    cache_key = (int(min_count), int(dim_total), int(cc_steps), int(r_dom), float(kappa), int(atlas_seed))
    if cache_key in _FROZEN_EAR_MOUTH_CACHE:
        return _FROZEN_EAR_MOUTH_CACHE[cache_key]
    bundle = _d436_get_frozen_wt2_ear_mouth(
        min_count=int(min_count),
        dim_total=int(dim_total),
        cc_steps=int(cc_steps),
        r_dom=int(r_dom),
        kappa=float(kappa),
        atlas_seed=int(atlas_seed),
    )
    _FROZEN_EAR_MOUTH_CACHE[cache_key] = bundle
    return bundle


def load_ptb_dataset(
    *,
    include_test: bool = False,
    sents_per_doc: int = 40,
) -> dict[str, Any]:
    """Load Mikolov PTB with explicit Stage S6 3rd-sequential-look provenance (`test_parsed_at_load=False` in dev/lock)."""
    raw = _d436_load_ptb_dataset(include_test=bool(include_test), sents_per_doc=int(sents_per_doc))
    prov = dict(raw["provenance"])
    prov["sequential_look_count"] = 3
    prov["sequential_look_note"] = "3rd sequential confirmatory look on ptb.test.txt (following d435 Look #1 and d436 Look #2)"
    out = dict(raw)
    out["provenance"] = prov
    return out


def get_frozen_ptb_ear_mouth(
    *,
    dim_total: int = 128,
    cc_steps: int = 35,
    r_dom: int = 10,
    kappa: float = 1.8,
    atlas_seed: int = 435000,
    sents_per_doc: int = 40,
) -> dict[str, Any]:
    """Build and freeze the removable Zero-NN PTB Ear/Mouth strictly on `ptb.train.txt` (`include_test=False`)."""
    cache_key = (int(dim_total), int(cc_steps), int(r_dom), float(kappa), int(atlas_seed), int(sents_per_doc))
    if cache_key in _FROZEN_PTB_EAR_MOUTH_CACHE:
        return _FROZEN_PTB_EAR_MOUTH_CACHE[cache_key]
    bundle = _d436_get_frozen_ptb_ear_mouth(
        dim_total=int(dim_total),
        cc_steps=int(cc_steps),
        r_dom=int(r_dom),
        kappa=float(kappa),
        atlas_seed=int(atlas_seed),
        sents_per_doc=int(sents_per_doc),
    )
    _FROZEN_PTB_EAR_MOUTH_CACHE[cache_key] = bundle
    return bundle


__all__ = [
    "EXPECTED_EXP_NEXT_15_SHA256",
    "EXPECTED_PTB_SHA256",
    "EXPECTED_V4_DATASET_SHA256",
    "EXPECTED_V4_MANIFOLDS_SHA256",
    "EXPECTED_WT2_SHA256",
    "EXP_NEXT_15_CACHE_DIR",
    "EXP_NEXT_15_DONORS",
    "EXTERNAL_READONLY_MODULES",
    "FROZEN_DATASET_FILES",
    "PLATONIC_ZERO_NN_DIR",
    "PTB_CACHE_DIR",
    "SymmetricMetricPullback",
    "WIKIDATA_CACHE_DIR",
    "WIKITEXT2_DIR",
    "_FROZEN_EAR_MOUTH_CACHE",
    "_FROZEN_PTB_EAR_MOUTH_CACHE",
    "_require",
    "build_causal_multiscale_context_stream",
    "build_two_subspace_dom_basis",
    "file_sha256",
    "fill_mkn3_batch",
    "get_frozen_ptb_ear_mouth",
    "get_frozen_wt2_ear_mouth",
    "load_exp_next_15_traces",
    "load_ptb_dataset",
    "load_wikitext2_fullvocab_dataset",
    "row_l2_normalize",
    "verify_all_frozen_dataset_digests",
]
