"""
Strictly Read-Only Real Data Loader Bridge (`d427_data.py`) for Organ 4B Study (`d427`).

Imports strictly read-only from the frozen local WikiText-2 (`wikitext-2-raw-v1`)
and frozen local Wikidata `Z_math` (`Z_L3_fc_lohe_g10` / `Z_NULL_haar_random`)
loaders verified in `d425_data.py` (never modifying `d425`, `platonic-manifolds/`,
or `wayfaring/`), with zero ML libraries, zero `pickle`, and zero bare `assert`s.
"""
from __future__ import annotations

import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

_D425_DIR = Path(__file__).resolve().parent.parent / "d425_organ4_procrustes_gauge_npd"
if str(_D425_DIR) not in sys.path:
    sys.path.insert(0, str(_D425_DIR))

from d425_data import (  # noqa: E402
    EXPECTED_V4_DATASET_SHA256,
    EXPECTED_V4_MANIFOLDS_SHA256,
    EXPECTED_WT2_SHA256,
    WIKIDATA_REL_PROPS,
    file_sha256,
    load_wikidata_zmath_dataset,
    load_wikitext2_dataset,
)

__all__ = [
    "EXPECTED_V4_DATASET_SHA256",
    "EXPECTED_V4_MANIFOLDS_SHA256",
    "EXPECTED_WT2_SHA256",
    "WIKIDATA_REL_PROPS",
    "file_sha256",
    "load_wikidata_zmath_dataset",
    "load_wikitext2_dataset",
]
