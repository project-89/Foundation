"""Offline privileged response construction, NOT a sampled learner or EP update."""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
import time
import unittest
from unittest.mock import patch

import numpy as np

from ..rr03_b7_protected_write_v1 import admission as A, experiment as E

HERE = Path(__file__).parent
INPUT = HERE.parent / "rr03_b7_protected_write_v1/artifacts/admission_v1/rows.jsonl"
INPUT_SHA = "ea814135b741c403df9ceaefa72436c88d5f9bea787de2a1ccf2afcbb089c8d0"
OUT = HERE / "artifacts/probe_v1"
ORIGINS = ("base8", "base24", "guard8", "guard24")
OPERATORS = ("identity", "saved_primitive", "acquisition_only", "protected")
STEPS = 256
TOLERANCE = Fraction(1, 4096)
RESERVE = Fraction(1, 32)
LIMIT = 16 * 1024**2


def require(condition, message):
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=65537)
def cutoff(k):
    return A.R.cutoff(k)


def response(k):
    return (cutoff(k) - cutoff(-k)) / 131072


def mean(values, cue):
    active = A.B.active_cue(cue, len(values))
    return Fraction(63 * sum(65536 - cutoff(-s * values[i]) for i, s in active),
                    64 * 65536 * len(active))


def margin(value, target):
    A.R.boolean(target)
    return value - Fraction(1, 2) if target else Fraction(62, 128) - value


def classify(value):
    return True if value > Fraction(1, 2) else False if value < Fraction(62, 128) else None


def ratio(value):
    return [value.numerator, value.denominator]


def domain():
    table = np.array([response(k) for k in range(-32768, 32769)], dtype=np.float64)
    require(np.all(np.diff(table) >= 0) and table[0] < table[-1], "nonmonotone response domain")
    return table


def quantize(z, table):
    require(np.all(np.isfinite(z)), "nonfinite terminal proposal")
    result = []
    for value in z:
        right = min(int(np.searchsorted(table, value, side="left")), len(table) - 1)
        left = max(0, right - 1)
        chosen = left if abs(table[left] - value) <= abs(table[right] - value) else right
        # Repeated table values always select their smallest coordinate.
        chosen = int(np.searchsorted(table, table[chosen], side="left"))
        result.append(chosen - 32768)
    return tuple(result)


def construct(old, rows, desired, table):
    matrix = np.asarray(rows, dtype=np.float64)
    rhs = np.asarray(desired, dtype=np.float64)
    require(matrix.ndim == 2 and matrix.shape[1] == len(old) and
            rhs.shape == (len(rows),) and np.all(np.isfinite(matrix)) and
            np.all(np.isfinite(rhs)), "affine shape/domain")
    inverse = np.linalg.pinv(matrix, rcond=1e-12)
    z = np.array([response(k) for k in old])
    for _ in range(STEPS):
        z = np.clip(z + inverse @ (rhs - matrix @ z), table[0], table[-1])
    require(np.all(np.isfinite(z)), "nonfinite projection")
    values = quantize(z, table)
    return values, {"iterations": STEPS,
                    "rank": int(np.linalg.matrix_rank(matrix, tol=1e-12)),
                    "equations": len(rows),
                    "terminal_max_affine_residual": float(np.max(np.abs(matrix @ z - rhs))),
                    "quantized_max_affine_residual": float(np.max(np.abs(
                        matrix @ np.array([response(k) for k in values]) - rhs)))}


def verify(old, new, cues, targets, protected):
    A.B.coordinates(old)
    A.B.coordinates(new)
    require(len(old) == len(new), "changed dimension")
    target_margins = {str(atom): margin(mean(new, cues[atom]), target)
                      for atom, target in targets.items()}
    deltas = {str(atom): abs(mean(new, cues[atom]) - mean(old, cues[atom]))
              for atom in protected}
    changed_labels = [atom for atom in protected
                      if classify(mean(new, cues[atom])) != classify(mean(old, cues[atom]))]
    acquired = all(m > RESERVE for m in target_margins.values())
    preserved = all(d <= TOLERANCE for d in deltas.values())
    return {"acquired": acquired, "preserved": preserved, "joint": acquired and preserved,
            "current_acquired": all(target_margins[str(a)] > RESERVE for a in targets if a < 51),
            "history_acquired": all(target_margins[str(a)] > RESERVE for a in targets if a >= 51),
            "target_margins": {k: ratio(v) for k, v in target_margins.items()},
            "protected_deltas": {k: ratio(v) for k, v in deltas.items()},
            "min_target_margin": ratio(min(target_margins.values())),
            "max_protected_delta": ratio(max(deltas.values(), default=Fraction(0))),
            "changed_old_classifications": changed_labels,
            "changed_coordinates": sum(a != b for a, b in zip(old, new, strict=True)),
            "protected_count": len(protected), "empty_protection": not protected}


def snapshots():
    """Authenticate the archived chains; expose only current input and own state."""
    require(sha256(INPUT.read_bytes()).hexdigest() == INPUT_SHA, "B7 input digest")
    states = {(case, arm): A.Memory(arm) for case in (0, 1) for arm in A.ARMS}
    expected = {E.identity(case, arm, tick, kind, key, at): (key, value)
                for case in (0, 1) for arm in A.ARMS
                for tick, kind, key, at, value, _ in E.operations(case)}
    completed, proposals, result = set(), {}, []
    with INPUT.open() as source:
        for line in source:
            row = json.loads(line)
            if row["kind"] not in ("proposal_complete", "complete"):
                continue
            ident = row["id"]
            require(ident in expected, "unexpected B7 operation")
            if row["kind"] == "proposal_complete":
                require(ident not in proposals, "duplicate B7 proposal")
                proposals[ident] = A.D.Memory.restore(bytes.fromhex(row["checkpoint_hex"]))
                continue
            require(ident not in completed, "duplicate B7 completion")
            completed.add(ident)
            case_text, arm, tick_text, kind, *_ = ident.split(":")
            case, tick = int(case_text), int(tick_text)
            old = states[case, arm]
            require(sha256(old.checkpoint()).hexdigest() == row["before_sha256"], "B7 before chain")
            after = A.Memory.restore(bytes.fromhex(row["checkpoint_hex"]))
            require(after.arm == arm and sha256(after.checkpoint()).hexdigest() == row["after_sha256"],
                    "B7 after chain")
            key, value = expected[ident]
            require(row["operation"] == kind and row["key"] == key.wire(), "B7 operation metadata")
            if kind == "observe":
                require(ident in proposals and row["detail"]["truth"] == value, "B7 observation source")
                candidate = proposals.pop(ident)
                require(candidate.config == old.config and candidate.clock == tick, "B7 candidate config/clock")
                if arm in ORIGINS:
                    code = old.schema.encode(key, value)
                    targets = {address * 3 + bit: bool(code >> bit & 1)
                               for address in (old.schema.index(key), len(old.schema.keys) + old.cursor)
                               for bit in range(3)}
                    protected = tuple(atom for atom in range(old.bank.atoms)
                                      if old.bank.known(atom) and atom not in targets)
                    require(len(targets) == 6, "six distinct target bits")
                    result.append({"id": ident, "case": case, "origin": arm, "tick": tick,
                                   "old": old, "saved": candidate.bank.values,
                                   "targets": targets, "protected": protected,
                                   "b7_admitted": row["detail"]["admitted"]})
            else:
                require(old.checkpoint() == after.checkpoint(), "query mutated saved state")
            states[case, arm] = after
    require(len(completed) == len(expected) == 624 and not proposals and len(result) == 192,
            "full B7/B8 census")
    require({(r["case"], r["origin"], r["tick"]) for r in result} ==
            {(c, a, t) for c in (0, 1) for a in ORIGINS for t in range(1, 25)}, "snapshot census")
    return result


def bounds(start):
    require(time.monotonic() - start < 780, "soft wall stop")
    require(shutil.disk_usage(HERE).free >= 5 * 1024**3, "5 GiB disk stop")


def run():
    start = time.monotonic()
    bounds(start)
    require(not OUT.exists(), "output exists; no retry/overwrite")
    OUT.mkdir(parents=True)
    counts = {arm: {op: {"snapshots": 0, "acquired": 0, "preserved": 0, "joint": 0,
                         "current_acquired": 0, "history_acquired": 0,
                         "empty_protection": 0, "old_classification_changes": 0,
                         "cases": {str(c): {"snapshots": 0, "acquired": 0, "preserved": 0, "joint": 0}
                                   for c in (0, 1)}}
                    for op in OPERATORS} for arm in ORIGINS}
    summary = {"complete": False, "origin_counts": counts, "snapshots": 0,
               "operators": 0, "errors": [], "input_sha256": INPUT_SHA,
               "python": sys.version, "numpy": np.__version__, "new_sampled_endpoints": 0,
               "model_calls": 0, "offline_snapshot_only": True}
    byte_count = 0
    try:
        suite = unittest.defaultTestLoader.loadTestsFromName(__package__ + ".test_probe")
        tests = unittest.TextTestRunner(verbosity=2).run(suite)
        summary["tests"] = {"run": tests.testsRun, "failures": len(tests.failures), "errors": len(tests.errors)}
        require(tests.wasSuccessful() and tests.testsRun == 12, "planted machinery tests")
        table = domain()
        inputs = snapshots()
        with (OUT / "rows.jsonl").open("x") as stream:
            for snap in inputs:
                bounds(start)
                old = snap["old"].bank.values
                cues = [A.partitioned_cue(snap["old"].bank, atom)
                        for atom in range(snap["old"].bank.atoms)]
                target_rows = [np.array(cues[a]) / 4 for a in snap["targets"]]
                target_rhs = [1/14 if target else -1/14 for target in snap["targets"].values()]
                old_z = np.array([response(k) for k in old])
                protected_rows = [np.array(cues[a]) / 4 for a in snap["protected"]]
                for operator in OPERATORS:
                    began = time.monotonic()
                    numerical = None
                    if operator == "identity":
                        new = old
                    elif operator == "saved_primitive":
                        new = snap["saved"]
                    else:
                        extra = protected_rows if operator == "protected" else []
                        new, numerical = construct(old, target_rows + extra,
                            target_rhs + [float(row @ old_z) for row in extra], table)
                    metrics = verify(old, new, cues, snap["targets"], snap["protected"])
                    record = {k: snap[k] for k in ("id", "case", "origin", "tick", "b7_admitted")}
                    record.update(operator=operator, before=list(old), after=list(new),
                                  targets=snap["targets"], protected=list(snap["protected"]),
                                  metrics=metrics, numerical=numerical,
                                  construction_verification_seconds=time.monotonic() - began)
                    encoded = json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n"
                    byte_count += len(encoded.encode())
                    require(byte_count < LIMIT - 1024**2, "artifact cap")
                    stream.write(encoded)
                    stream.flush()
                    cell = counts[snap["origin"]][operator]
                    cell["snapshots"] += 1
                    for field in ("acquired", "preserved", "joint", "empty_protection",
                                  "current_acquired", "history_acquired"):
                        cell[field] += int(metrics[field])
                    case_cell = cell["cases"][str(snap["case"])]
                    case_cell["snapshots"] += 1
                    for field in ("acquired", "preserved", "joint"):
                        case_cell[field] += int(metrics[field])
                    cell["old_classification_changes"] += len(metrics["changed_old_classifications"])
                    summary["operators"] += 1
                summary["snapshots"] += 1
                print(json.dumps({"snapshot": summary["snapshots"], "id": snap["id"]}), flush=True)
        require(summary["snapshots"] == 192 and summary["operators"] == 768, "output census")
        summary["complete"] = True
    except BaseException as error:
        summary["errors"].append(type(error).__name__ + ": " + str(error))
        raise
    finally:
        summary["seconds"] = time.monotonic() - start
        (OUT / "summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2, allow_nan=False) + "\n")
        files = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p.read_bytes()).hexdigest()}
                 for p in sorted(OUT.iterdir()) if p.is_file()}
        (OUT / "manifest.json").write_text(json.dumps(files, sort_keys=True, indent=2) + "\n")


def main():
    # Fail rather than accidentally sampling/training in a purported offline diagnostic.
    with patch.object(A.R, "endpoint_at", side_effect=AssertionError("B8 no sampled endpoints")), \
         patch.object(A.R, "guarded_train", side_effect=AssertionError("B8 no primitive training")), \
         patch.object(A.D.secrets, "token_bytes", side_effect=AssertionError("B8 no random nonce")):
        run()
