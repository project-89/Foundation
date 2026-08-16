#!/usr/bin/env python3
"""Single-command runner for frozen Fable successor Lane A V4.

`--qualify-only` is deterministic and never constructs a cohort RNG.
`--execute` is the explicit one-shot boundary and refuses an existing output.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from experiments.lm_core.sandboxes.fable_k_succ import core


REQUIRED_OUTPUTS = (
    "LABEL.txt", "command.json", "config.json", "environment.json", "events.jsonl",
    "manifest.json", "nulls_and_failures.json", "raw_arrays.npz", "results.json", "summary.md",
)


def json_safe(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(item) for item in value]
    if isinstance(value, np.generic):
        return json_safe(value.item())
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


def stable_json(value: Any) -> str:
    return json.dumps(json_safe(value), sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False)


def write_json(path: Path, value: Any) -> None:
    path.write_text(stable_json(value) + "\n", encoding="utf-8")


def file_identity(path: Path) -> dict[str, Any]:
    data = path.read_bytes()
    return {"path": path.name, "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--out-dir", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--qualify-only", action="store_true")
    mode.add_argument("--execute", action="store_true")
    return parser.parse_args(argv)


def validate_output_path(path: Path) -> Path:
    if path.is_absolute():
        raise core.LaneError("INVALID-EXECUTION: --out-dir must be repository-relative")
    root = Path.cwd().resolve()
    resolved = (root / path).resolve()
    if root != resolved and root not in resolved.parents:
        raise core.LaneError("INVALID-EXECUTION: output escapes repository")
    if resolved.exists():
        raise core.LaneError("INVALID-EXECUTION: output already exists; retries are forbidden")
    return resolved


def render_summary(config: dict[str, Any], qualification: dict[str, Any],
                   result: dict[str, Any], statuses: dict[str, str]) -> str:
    lines = [
        "# Fable successor Lane A V4 result",
        "",
        f"**{config['standing_label']}**",
        "",
        f"- Python: `{statuses['python']}`",
        f"- Rust fixture characterization: `{statuses['rust']}`",
        f"- Cross-rule relation: `{statuses['cross_rule']}`",
        f"- Eligible independent units: `{result['eligible_units']}/10`",
        f"- Qualification passed: `{str(qualification['passed']).lower()}`",
        "",
        "A null, unresolved status, or incompatible mapping is an accepted result. This lane",
        "does not establish runtime efficacy, Rust/Python equivalence, N2 capability, theorem",
        "certification, integration readiness, or Foundation rung credit.",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        config, config_bytes = core.load_frozen_config(args.config)
        qualification = core.qualify(config)
        if args.qualify_only:
            print(stable_json({"config_sha256": core.CONFIG_SHA256,
                               "cohort_rng_initialized": False,
                               "qualification": qualification}))
            return 0 if qualification["passed"] else 2

        if args.out_dir is None:
            raise core.LaneError("INVALID-EXECUTION: --execute requires --out-dir")
        environment = core.environment_record(config)
        if not environment["passed"]:
            print(stable_json({"status": config["environment"]["mismatch_status"],
                               "environment": environment}), file=sys.stderr)
            return 3
        if not qualification["passed"]:
            print(stable_json({"status": "UNRESOLVED", "qualification": qualification}),
                  file=sys.stderr)
            return 4
        output = validate_output_path(args.out_dir)
        output.mkdir(parents=True, exist_ok=False)
        started_ns = time.time_ns()
        # The marker is written before the first cohort RNG. A crash after this point is terminal.
        write_json(output / "command.json", {
            "argv": sys.argv, "cwd": str(Path.cwd()), "execution_started_unix_ns": started_ns,
            "one_shot": True, "retries": 0,
        })
        (output / "config.json").write_bytes(config_bytes)
        write_json(output / "environment.json", environment)

        result, raw, events = core.execute_cohort(config)
        rust_status = "CHARACTERIZED" if qualification["rust_passed"] else "UNRESOLVED"
        cross = ("COMPATIBLE-MAPPING-IDENTITY" if qualification["passed"]
                 else "INCOMPATIBLE-SEMANTICS")
        statuses = {"python": result["python_status"], "rust": rust_status,
                    "cross_rule": cross}
        full_result = {"schema": "fable-successor-lane-a-result-v1",
                       "config_sha256": core.CONFIG_SHA256,
                       "standing_label": config["standing_label"],
                       "statuses": statuses, "qualification": qualification,
                       "cohort": result}
        write_json(output / "results.json", full_result)
        failures = []
        for unit in result["units"]:
            if not unit.get("path_sufficient"):
                failures.append({"unit_id": unit["unit_id"], "kind": "PATH-INSUFFICIENT"})
            elif not unit.get("controls_passed") or not unit.get("alignments_passed"):
                failures.append({"unit_id": unit["unit_id"], "kind": "CONTROL-OR-ALIGNMENT"})
            elif not unit.get("arms_passed"):
                failures.append({"unit_id": unit["unit_id"], "kind": "ARM-GATE"})
        write_json(output / "nulls_and_failures.json", {
            "nulls_retained": True, "failures": failures,
            "repair_or_retry_permitted": False,
        })
        with (output / "events.jsonl").open("w", encoding="utf-8") as handle:
            handle.write(stable_json({"event": "execution_started", "unix_ns": started_ns}) + "\n")
            for event in events:
                handle.write(stable_json(event) + "\n")
            handle.write(stable_json({"event": "execution_finished", "unix_ns": time.time_ns(),
                                      "statuses": statuses}) + "\n")
        np.savez_compressed(output / "raw_arrays.npz", **raw)
        (output / "LABEL.txt").write_text(
            f"PYTHON={statuses['python']}\nRUST={statuses['rust']}\nCROSS_RULE={statuses['cross_rule']}\n",
            encoding="utf-8")
        (output / "summary.md").write_text(
            render_summary(config, qualification, result, statuses), encoding="utf-8")
        manifest_files = [file_identity(output / name) for name in REQUIRED_OUTPUTS
                          if name != "manifest.json"]
        write_json(output / "manifest.json", {
            "schema": "fable-successor-lane-a-output-manifest-v1",
            "config_sha256": core.CONFIG_SHA256, "allow_extra": False,
            "files": manifest_files,
        })
        actual = sorted(path.name for path in output.iterdir())
        if actual != sorted(REQUIRED_OUTPUTS):
            raise core.LaneError("INVALID-EXECUTION: output contract mismatch")
        print(stable_json({"out_dir": str(args.out_dir), "statuses": statuses}))
        return 0
    except core.LaneError as exc:
        print(str(exc), file=sys.stderr)
        return 125


if __name__ == "__main__":
    raise SystemExit(main())
