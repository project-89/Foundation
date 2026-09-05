#!/usr/bin/env python3
"""Independent V1.4 validator binding with absolute oracle control arithmetic."""

from __future__ import annotations

from contextlib import contextmanager
import json
from pathlib import Path
import sys
from typing import Any, Iterator, Mapping, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1_2 import (
    validate_results as v1,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_4 import model, runner


_validator = v1._validator
_BASE_TRANSPORT = _validator._transport
_BASE_ENDPOINT = _validator._endpoint


def _endpoint(row: Any, *, prefix: int, requested: int) -> dict[str, Any]:
    endpoint = _BASE_ENDPOINT(row, prefix=prefix, requested=requested)
    error = _validator._scalar(
        endpoint["output_requested_error"], "requested output error", nonnegative=True
    )
    # Production copies this exact vector element, without a new computation.
    # A tolerance larger than the scoring floor could fabricate specificity.
    model.require(
        error == endpoint["output_distance_by_address"][requested - 1],
        "requested output error must exactly equal raw distance-vector element",
    )
    return endpoint


def _median(rows: Sequence[dict[str, Any]]) -> float:
    values = np.asarray(
        [row["output_requested_error"] for row in rows], dtype=np.float64
    )
    model.require(
        values.size > 0 and bool(np.isfinite(values).all()),
        "oracle validator median drift",
    )
    return float(np.median(values))


def _oracle_summary(
    cue: Sequence[dict[str, Any]],
    release: Sequence[dict[str, Any]],
    no_cue: Sequence[dict[str, Any]],
) -> dict[str, Any]:
    """Recompute V1.4 control semantics without calling the model adjudicator."""

    count = len(cue)
    model.require(
        count > 0 and len(release) == len(no_cue) == count,
        "oracle validator census drift",
    )
    cue_correct = sum(bool(row["requested_output_correct"]) for row in cue)
    release_correct = sum(bool(row["requested_output_correct"]) for row in release)
    cue_fidelity = cue_correct / count
    release_fidelity = release_correct / count
    cue_error = _median(cue)
    release_error = _median(release)
    relative = float(
        np.median(
            np.asarray(
                [
                    1.0
                    - left["output_requested_error"]
                    / max(right["output_requested_error"], 1e-15)
                    for left, right in zip(cue, no_cue, strict=True)
                ],
                dtype=np.float64,
            )
        )
    )
    entry = bool(
        cue_fidelity >= model.CUE_FIDELITY_MIN
        and cue_error <= model.CUE_OUTPUT_ERROR_MAX
    )
    fidelity_drop = cue_fidelity - release_fidelity
    release_passed = bool(
        release_fidelity >= model.RELEASE_FIDELITY_MIN
        and release_error <= model.RELEASE_OUTPUT_ERROR_MAX
        and fidelity_drop <= model.RELEASE_FIDELITY_DROP_MAX + 1e-15
    )
    return {
        "cue_correct": cue_correct,
        "cue_fidelity": cue_fidelity,
        "cue_output_error_median": cue_error,
        "entry_passed": entry,
        "paired_no_cue_relative_advantage_median": relative,
        "paired_untrained_relative_advantage_median": None,
        "release_correct": release_correct,
        "release_fidelity": release_fidelity,
        "release_fidelity_drop": fidelity_drop,
        "release_output_error_median": release_error,
        "release_passed": release_passed,
        "retained_entry_passed": bool(entry and release_passed),
        "trial_count": count,
    }


def _learned_summary(cue, release, no_cue, untrained):
    """Independent arithmetic: never call model.transport_summary/paired_advantage."""
    import math
    from statistics import median

    count = len(cue)
    model.require(count > 0 and len(release) == len(no_cue) == count, "transport census drift")
    if untrained is not None:
        model.require(len(untrained) == count, "untrained census drift")
    for rows in (cue, release, no_cue, untrained):
        if rows is not None:
            for row in rows:
                x = row["output_requested_error"]
                model.require(isinstance(x, (int, float)) and not isinstance(x, bool)
                              and math.isfinite(x) and x >= 0, "invalid transport error")
    def advantage(comparator):
        values = []
        for left, right in zip(cue, comparator, strict=True):
            l, c = left["output_requested_error"], right["output_requested_error"]
            l = l if l > 1e-15 else 1e-15
            c = c if c > 1e-15 else 1e-15
            value = 1.0 - l / c
            model.require(math.isfinite(value), "nonfinite advantage")
            values.append(value)
        return float(median(values))
    cue_correct = sum(bool(row["requested_output_correct"]) for row in cue)
    release_correct = sum(bool(row["requested_output_correct"]) for row in release)
    cue_fidelity, release_fidelity = cue_correct / count, release_correct / count
    cue_error = float(median(row["output_requested_error"] for row in cue))
    release_error = float(median(row["output_requested_error"] for row in release))
    no_cue_advantage = advantage(no_cue)
    untrained_advantage = None if untrained is None else advantage(untrained)
    entry = bool(cue_fidelity >= 0.75 and cue_error <= 0.25
                 and no_cue_advantage >= 0.30
                 and (untrained_advantage is None or untrained_advantage >= 0.30))
    drop = cue_fidelity - release_fidelity
    released = bool(release_fidelity >= 0.75 and release_error <= 0.25
                    and drop <= 0.05 + 1e-15)
    return {
        "cue_correct": cue_correct, "cue_fidelity": cue_fidelity,
        "cue_output_error_median": cue_error, "entry_passed": entry,
        "paired_no_cue_relative_advantage_median": no_cue_advantage,
        "paired_untrained_relative_advantage_median": untrained_advantage,
        "release_correct": release_correct, "release_fidelity": release_fidelity,
        "release_fidelity_drop": drop, "release_output_error_median": release_error,
        "release_passed": released, "retained_entry_passed": bool(entry and released),
        "trial_count": count,
    }


def _transport(actual, cue, release, no_cue, untrained, label):
    model.require(label in {"learned", "dropout", "half", "oracle", "untrained"}, "unknown transport arm")
    if label in {"learned", "dropout", "half"}:
        model.require(untrained is not None, "mandatory untrained comparator absent")
    else:
        model.require(untrained is None, "diagnostic acquired untrained comparator")
    row = _validator._exact(actual, _validator.TRANSPORT_KEYS, label)
    expected = (_oracle_summary(cue, release, no_cue) if label == "oracle"
                else _learned_summary(cue, release, no_cue, untrained))
    _validator._same(row, expected, label)
    return row


@contextmanager
def bound_validator() -> Iterator[None]:
    previous_model = _validator.model
    previous_runner = _validator.runner
    previous_transport = _validator._transport
    previous_endpoint = _validator._endpoint
    _validator.model = model
    _validator.runner = runner
    _validator._transport = _transport
    _validator._endpoint = _endpoint
    try:
        yield
    finally:
        _validator.model = previous_model
        _validator.runner = previous_runner
        _validator._transport = previous_transport
        _validator._endpoint = previous_endpoint


def validate_result(result: Any, *, governed: bool) -> dict[str, Any]:
    with bound_validator():
        return _validator.validate_result(result, governed=governed)


def validate_corpus(out: Path, *, governed: bool) -> dict[str, Any]:
    with bound_validator():
        return _validator.validate_corpus(out, governed=governed)


def main() -> int:
    with bound_validator():
        return _validator.main()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.AssociationError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)
