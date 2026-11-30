"""Organ 4B (`d427_organ4b_fiber_bundle_lm`) — Fiber-Bundle Zero-NN Compositional Language Engine."""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

__all__ = [
    "d427_data",
    "d427_engine",
    "d427_tasks",
]
