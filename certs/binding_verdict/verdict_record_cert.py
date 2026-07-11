#!/usr/bin/env python3
"""Drift guard for the frozen binding-versus-reservoir verdict artifact."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RESULT = ROOT / "experiments/ep_kuramoto/binding_reservoir_null_results.json"
PREREG = ROOT / "docs/BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md"
RESULT_SHA256 = "79f4635ee8b8369b3ce68b4c865e4ce73bb8915c594eebf7d2814782ca411afc"
PREREG_SHA256 = "5ff0eba95f7d08c7bc01bf5a9f88efca625c4502c826f6d7f1d9ce2609f6a271"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")
    print(f"[OK] {message}")


def main() -> None:
    require(sha256(RESULT) == RESULT_SHA256, "binding result bytes match the frozen receipt")
    require(sha256(PREREG) == PREREG_SHA256, "binding prereg bytes match the frozen receipt")
    data = json.loads(RESULT.read_text(encoding="utf-8"))
    verdict = data["VERDICT"]
    require(data["mode"] == "reservoir_null_verdict", "artifact is the verdict-scale reservoir-null run")
    require(data["K_INT_GRID"] == [0.3, 0.9, 1.5, 3.0], "structured arm selection grid is frozen")
    require(data["RHO_GRID"] == [1.2, 3.6, 6.0, 12.0], "reservoir arm selection grid is frozen")
    require(verdict["TOKEN"] == "BINDING-SURVIVES-RESERVOIR", "verdict token is exact")
    require(abs(verdict["S"] - 0.13291666666666666) < 1e-15, "structured lift S is exact")
    require(abs(verdict["R"] - 0.0125) < 1e-15, "reservoir lift R is exact")
    require(abs(verdict["S_minus_R"] - 0.12041666666666666) < 1e-15, "S-R margin is exact")
    require(verdict["S_minus_R"] >= 0.10, "predeclared S-R >= 0.10 positive margin holds")
    require(
        verdict["leave_one_out"] == ["BINDING-SURVIVES-RESERVOIR"] * 3,
        "all three leave-one-seed-out verdicts agree",
    )
    require(sorted(data["seed_S"]) == ["101", "102", "103"], "three structured verdict seeds are present")
    require(sorted(data["seed_R"]) == ["101", "102", "103"], "three reservoir verdict seeds are present")
    print("PASS: frozen binding result survives the matched reservoir null; scope remains this toy vehicle.")


if __name__ == "__main__":
    main()
