#!/usr/bin/env python3
"""V1.1 binding of the shared cue-association corpus validator."""

from __future__ import annotations

from contextlib import contextmanager
import json
from pathlib import Path
import sys
from typing import Any, Iterator

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1 import (
    validate_results as v1,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_1 import model, runner


@contextmanager
def bound_validator() -> Iterator[None]:
    previous_model = v1.model
    previous_runner = v1.runner
    v1.model = model
    v1.runner = runner
    try:
        yield
    finally:
        v1.model = previous_model
        v1.runner = previous_runner


def validate_result(result: Any, *, governed: bool) -> dict[str, Any]:
    with bound_validator():
        return v1.validate_result(result, governed=governed)


def validate_corpus(out: Path, *, governed: bool) -> dict[str, Any]:
    with bound_validator():
        return v1.validate_corpus(out, governed=governed)


def main() -> int:
    with bound_validator():
        return v1.main()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.AssociationError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)
