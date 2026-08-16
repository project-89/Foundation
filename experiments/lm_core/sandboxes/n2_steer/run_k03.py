#!/usr/bin/env python3
"""LM-CORE-scoped adapter for the preregistered N2 K_int=0.3 panel."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path


K_INT = 0.3
SOURCE = Path("experiments/n2_strict_minima/steer_integration.py")


def load_source():
    source = (Path.cwd() / SOURCE).resolve()
    spec = importlib.util.spec_from_file_location("foundation_n2_steer_source", source)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frozen N2 steering source")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def output_path(value: str) -> Path:
    path = Path(value)
    if path.is_absolute():
        raise ValueError("output must be repository-relative")
    root = Path.cwd().resolve()
    resolved = (root / path).resolve()
    if root != resolved and root not in resolved.parents:
        raise ValueError("output escapes repository")
    if resolved.exists():
        raise ValueError("output already exists; retries are forbidden")
    return resolved


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check-only", action="store_true")
    mode.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    module = load_source()
    if args.check_only:
        print(json.dumps({"cohort_started": False, "kint": K_INT, "source": str(SOURCE)},
                         sort_keys=True))
        return 0
    if not args.output:
        parser.error("--execute requires --output")
    target = output_path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    module.run_cell(K_INT, False, str(target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
