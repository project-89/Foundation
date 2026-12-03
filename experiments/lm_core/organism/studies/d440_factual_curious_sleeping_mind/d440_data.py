"""
Strictly Read-Only Frozen WikiText-2, Penn Treebank (6th-Look), & Live `FoldCoreArchive v0.2.2`
Docking Loader (`d440_data.py`) for Stage S9 Factual, Curious, Sleeping Living Mind (`d440`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `d437`/`FoldCoreArchive`):
  - ZERO `scipy`, ZERO ML/autograd/optimization libraries, ZERO `pickle`, ZERO bare `assert`s.
  - Strictly enforces `test_parsed_at_load = False` for BOTH held-out test corpora during
    `--mode dev` and `--write-lock`:
      1. `wikitext-test.arrow` (WikiText-2 held-out Wikipedia prose articles)
      2. `ptb.test.txt` (6th sequential confirmatory look on Mikolov Penn Treebank, explicitly disclosed!)
  - Locks EVERY executed read-only external Python module INCLUDING `clr_runtime/__init__.py`.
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
_STUDIES_ROOT = _STUDY_DIR.parent
_D439_DIR = _STUDIES_ROOT / "d439_role_bound_fluent_mind_speech"
_D438_DIR = _STUDIES_ROOT / "d438_fluent_mind_driven_speech"
_D437_DIR = _STUDIES_ROOT / "d437_stage_s6_wave20_true_online_living_mind"
_D436_DIR = _STUDIES_ROOT / "d436_stage_s5_true_5organ_closed_loop_living_mind"
_D435_DIR = _STUDIES_ROOT / "d435_stage_s4_closed_loop_unified_living_mind"
_D434_DIR = _STUDIES_ROOT / "d434_stage_s3_unified_metriplectic_self_organizing_mind"
_D433_DIR = _STUDIES_ROOT / "d433_stage_s1b_s2_metriplectic_dual_task_nonabelian"
_D432_DIR = _STUDIES_ROOT / "d432_stage_s0b_s1_symmetric_metric_commit_slots"
_D431_DIR = _STUDIES_ROOT / "d431_stage_s0_coherence_capital_body"
_D430_DIR = _STUDIES_ROOT / "d430_organ4d_theorem_guided_lm"
_D425_DIR = _STUDIES_ROOT / "d425_organ4_procrustes_gauge_npd"

COHERENCE_COMPRESSION_ROOT = Path(
    "/Users/parzival/workspace/oneirocom/project89/coherence-lattice/coherence-compression"
)
CLR_RUNTIME_DIR = COHERENCE_COMPRESSION_ROOT / "clr_runtime"
FOLDCORE_ARCHIVE_DIR = CLR_RUNTIME_DIR / "foldcore_archive"

for _ext_dir in (
    str(_D437_DIR),
    str(_D436_DIR),
    str(_D435_DIR),
    str(_D434_DIR),
    str(_D433_DIR),
    str(_D432_DIR),
    str(_D431_DIR),
    str(COHERENCE_COMPRESSION_ROOT),
):
    if _ext_dir not in sys.path:
        sys.path.append(_ext_dir)

from d437_data import (  # noqa: E402
    EXPECTED_PTB_SHA256,
    EXPECTED_WT2_SHA256,
    EXTERNAL_READONLY_MODULES as _D437_EXTERNAL_READONLY_MODULES,
    PTB_CACHE_DIR,
    SymmetricMetricPullback,
    WIKITEXT2_DIR,
    _require,
    file_sha256,
    load_ptb_dataset as _d437_load_ptb_dataset,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
)
from clr_runtime.foldcore_archive import (  # noqa: E402
    ArchivePageDescriptor,
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    LivingMindArchiveAdapter,
    PortableVaultHeader,
    __version__ as FOLDCORE_ARCHIVE_VERSION,
)

# Keep d440 study directory strictly at sys.path[0]
for _other_dir in (
    str(_D425_DIR),
    str(_D430_DIR),
    str(_D431_DIR),
    str(_D432_DIR),
    str(_D433_DIR),
    str(_D434_DIR),
    str(_D435_DIR),
    str(_D436_DIR),
    str(_D437_DIR),
    str(_D438_DIR),
    str(_D439_DIR),
    str(COHERENCE_COMPRESSION_ROOT),
):
    if _other_dir in sys.path:
        sys.path.remove(_other_dir)
        sys.path.append(_other_dir)
if str(_STUDY_DIR) in sys.path:
    sys.path.remove(str(_STUDY_DIR))
sys.path.insert(0, str(_STUDY_DIR))

# Exact list of EVERY frozen dataset file used by d440 (WT-2 & PTB; SHA-256 locked & verified!)
FROZEN_DATASET_FILES: dict[str, Path] = {
    "wikitext2/wikitext-train.arrow": WIKITEXT2_DIR / "wikitext-train.arrow",
    "wikitext2/wikitext-validation.arrow": WIKITEXT2_DIR / "wikitext-validation.arrow",
    "wikitext2/wikitext-test.arrow": WIKITEXT2_DIR / "wikitext-test.arrow",
    "ptb/ptb.train.txt": PTB_CACHE_DIR / "ptb.train.txt",
    "ptb/ptb.valid.txt": PTB_CACHE_DIR / "ptb.valid.txt",
    "ptb/ptb.test.txt": PTB_CACHE_DIR / "ptb.test.txt",
}

# Exact list of EVERY read-only external Python module executed by d440 (ALL locked & AST-audited; ZERO scipy!)
EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    **_D437_EXTERNAL_READONLY_MODULES,
    "d437_data.py": _D437_DIR / "d437_data.py",
    "d437_body.py": _D437_DIR / "d437_body.py",
    "d437_discovery.py": _D437_DIR / "d437_discovery.py",
    "clr_runtime/__init__.py": CLR_RUNTIME_DIR / "__init__.py",
    "foldcore_archive/__init__.py": FOLDCORE_ARCHIVE_DIR / "__init__.py",
    "foldcore_archive/contracts.py": FOLDCORE_ARCHIVE_DIR / "contracts.py",
    "foldcore_archive/foldcore_vault.py": FOLDCORE_ARCHIVE_DIR / "foldcore_vault.py",
    "foldcore_archive/portable_o_d_codec.py": FOLDCORE_ARCHIVE_DIR / "portable_o_d_codec.py",
}


def verify_all_frozen_dataset_digests() -> dict[str, str]:
    """Verify SHA-256 digests of ALL frozen WT-2 & PTB corpus files WITHOUT parsing held-out test sets."""
    digests: dict[str, str] = {}
    for sp_name, expected in EXPECTED_WT2_SHA256.items():
        fpath = WIKITEXT2_DIR / f"wikitext-{sp_name}.arrow"
        _require(fpath.is_file(), f"Missing frozen WT-2 file: {fpath}")
        actual = file_sha256(fpath)
        _require(actual == expected, f"WT-2 {sp_name} SHA-256 mismatch: {actual} != {expected}")
        digests[f"wikitext2/wikitext-{sp_name}.arrow"] = actual
    for fname, expected in EXPECTED_PTB_SHA256.items():
        fpath = PTB_CACHE_DIR / fname
        _require(fpath.is_file(), f"Missing frozen PTB file: {fpath}")
        actual = file_sha256(fpath)
        _require(actual == expected, f"PTB {fname} SHA-256 mismatch: {actual} != {expected}")
        digests[f"ptb/{fname}"] = actual
    return digests


def load_wt2_prose_dataset(*, include_test: bool = False) -> dict[str, Any]:
    """
    Load frozen WikiText-2 (`wikitext-2-raw-v1`, punctuation preserved) strictly respecting
    `include_test`: when `False` (dev & pre-fresh lock), `wikitext-test.arrow` is SHA-256
    verified ONLY and NEVER parsed (`test_parsed_at_load = False`).
    """
    raw = load_wikitext2_fullvocab_dataset(min_count=2, include_test=bool(include_test))
    _require(
        bool(raw["provenance"]["test_parsed_at_load"]) == bool(include_test),
        "WT-2 test_parsed_at_load invariant violated!",
    )
    if not include_test:
        _require(raw["test_raw"] is None and raw["test_articles"] is None, "WT-2 test leaked under include_test=False!")
    return raw


def load_ptb_prose_dataset(*, include_test: bool = False, sents_per_doc: int = 40) -> dict[str, Any]:
    """
    Load frozen Mikolov Penn Treebank with explicit 6th-sequential-look provenance
    (`test_parsed_at_load = False` in dev & pre-fresh lock).
    """
    raw = _d437_load_ptb_dataset(include_test=bool(include_test), sents_per_doc=int(sents_per_doc))
    _require(
        bool(raw["provenance"]["test_parsed_at_load"]) == bool(include_test),
        "PTB test_parsed_at_load invariant violated!",
    )
    if not include_test:
        _require(
            raw["test_articles"] is None and raw["test_chunks_20"] is None,
            "PTB test leaked under include_test=False!",
        )
    prov = dict(raw["provenance"])
    prov["sequential_look_count"] = 6
    prov["sequential_look_note"] = (
        "6th sequential confirmatory look on ptb.test.txt (following d435 Look #1, d436 Look #2, "
        "d437 Look #3, d438 Look #4, d439 Look #5)"
    )
    out = dict(raw)
    out["provenance"] = prov
    return out


__all__ = [
    "ArchivePageDescriptor",
    "CLR_RUNTIME_DIR",
    "COHERENCE_COMPRESSION_ROOT",
    "EXPECTED_PTB_SHA256",
    "EXPECTED_WT2_SHA256",
    "EXTERNAL_READONLY_MODULES",
    "FOLDCORE_ARCHIVE_DIR",
    "FOLDCORE_ARCHIVE_VERSION",
    "FROZEN_DATASET_FILES",
    "FoldCoreArchive",
    "FoldCoreArchiveConfig",
    "LivingMindArchiveAdapter",
    "PTB_CACHE_DIR",
    "PortableVaultHeader",
    "SymmetricMetricPullback",
    "WIKITEXT2_DIR",
    "_require",
    "file_sha256",
    "load_ptb_prose_dataset",
    "load_wt2_prose_dataset",
    "row_l2_normalize",
    "verify_all_frozen_dataset_digests",
]
