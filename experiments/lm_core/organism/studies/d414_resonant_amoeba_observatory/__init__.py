"""
Stage 2 (`d414_resonant_amoeba_observatory`):
Unified, harness-free, non-linguistic Resonant Amoeba & 3D Brain Observatory.

Pure continuous-time coupled-oscillator physics and natural manifold geometry:
  - Zero AI, zero neural networks, zero fake animations.
  - Zero bare `assert` statements (uses `_require(cond, msg)`).
  - Single-thread BLAS/Numba pinning & `python3 == python3 -O` bit-exact determinism.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("ORGANISM_SPARSE", "0")
os.environ.setdefault("ORGANISM_NOISE_THREAD", "0")
os.environ.setdefault("ORGANISM_KERNEL", "exact")

_PKG_ROOT = Path(__file__).resolve().parent
_CACHE_DIR = _PKG_ROOT / ".numba_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("NUMBA_CACHE_DIR", str(_CACHE_DIR))


def _require(cond: bool, msg: str) -> None:
    """Runtime invariant guard immune to `python3 -O` (zero bare `assert`s)."""
    if not cond:
        raise ValueError(msg)


from .d414_amoeba_engine import AmoebaConfig, UnifiedResonantAmoeba  # noqa: E402
from .d414_world import AmoebaObservatorySession, PetriDishWorld, WorldConfig  # noqa: E402

__all__ = [
    "_require",
    "AmoebaConfig",
    "UnifiedResonantAmoeba",
    "WorldConfig",
    "PetriDishWorld",
    "AmoebaObservatorySession",
]
