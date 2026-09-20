"""Frozen paired probe and full exact-response trajectories; scorer separated."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
import time
import unittest
from unittest.mock import patch
from . import mechanism as M

P, A, E = M.P, M.A, M.E
HERE = Path(__file__).parent
OUT = HERE / "artifacts/margins_v1"
B8 = HERE.parent / "rr03_b8_constructive_probe_v1/artifacts/probe_v1/rows.jsonl"
B8_SHA = "e3292782f653d96ae2b343c3b2f57e65eb5d330742622470e9ece44b422fccc1"
OPERATORS = ("identity", "saved_primitive", "b8_protected", "acquire", "margin")


class Writer:
    def __init__(self, start):
        self.start, self.bytes = start, 0
        self.stream = (OUT / "rows.jsonl").open("x")

    def bounds(self):
        P.require(time.monotonic() - self.start < 780, "soft wall stop")
        P.require(shutil.disk_usage(HERE).free >= 5 * 1024**3, "5 GiB disk stop")

    def emit(self, record):
        raw = json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n"
        self.bytes += len(raw.encode())
        P.require(self.bytes < 31 * 1024**2, "32 MiB artifact cap")
        self.stream.write(raw)
        self.stream.flush()


def archives():
    P.require(sha256(B8.read_bytes()).hexdigest() == B8_SHA, "B8 rows digest")
    records = {}
    with B8.open() as stream:
        for line in stream:
            row = json.loads(line)
            key = (row["id"], row["operator"])
            P.require(key not in records, "duplicate B8 output")
            records[key] = row
    P.require(len(records) == 768, "B8 output census")
    return records


def retrospective(writer, table):
    records, snapshots = archives(), P.snapshots()
    totals = {origin: {op: Counter() for op in OPERATORS} for origin in P.ORIGINS}
    for number, snap in enumerate(snapshots, 1):
        writer.bounds()
        old, targets = snap["old"].bank, snap["targets"]
        archived = records[snap["id"], "protected"]
        P.require(tuple(archived["before"]) == old.values and
                  archived["targets"] == {str(a): v for a, v in targets.items()}, "B8 snapshot binding")
        for operator in OPERATORS:
            began = time.monotonic()
            numerical = None
            if operator == "saved_primitive":
                new = snap["saved"]
            elif operator == "b8_protected":
                new = tuple(archived["after"])
            else:
                new, numerical = M.propose(old, targets, operator, table)
            metrics = M.verify(old, new, targets)
            writer.emit({"phase": "snapshot", "id": snap["id"], "origin": snap["origin"],
                         "case": snap["case"], "tick": snap["tick"], "operator": operator,
                         "before": list(old.values), "after": list(new), "targets": targets,
                         "metrics": metrics, "numerical": numerical,
                         "seconds": time.monotonic() - began})
            cell = totals[snap["origin"]][operator]
            cell["snapshots"] += 1
            for field in ("acquired", "preserved", "joint", "empty_protection"):
                cell[field] += int(metrics[field])
            cell["b8_joint"] += int(metrics["b8"]["joint"])
            cell["nonempty_joint"] += int(metrics["joint"] and not metrics["empty_protection"])
            cell["late_snapshots"] += int(snap["tick"] > 3)
            cell["late_joint"] += int(snap["tick"] > 3 and metrics["joint"])
        print(json.dumps({"phase": "snapshot", "completed": number}), flush=True)
    P.require(sum(v["snapshots"] for arms in totals.values() for v in arms.values()) == 960,
              "B9 retrospective census")
    return totals


def trajectories(writer, table):
    totals = {}
    streams = [(h, op, case) for h in (8, 24) for op in M.ARMS[:-1] for case in (0, 1)]
    streams += [(0, "kv", case) for case in (0, 1)]
    for horizon, operator, case in streams:
        name = f"{operator}:{horizon}:{case}"
        memory, truth = M.Memory(operator, horizon), []
        counts = {"observations": 0, "admitted": 0, "queries": 0, "correct": 0,
                  "unavailable_history": 0, "max_checkpoint_bytes": 0, "cohorts": {}}
        for tick, kind, key, at, value, cohort in E.operations(case):
            writer.bounds()
            before = memory.checkpoint()
            memory = M.Memory.restore(before)
            P.require(memory.checkpoint() == before, "B9 restore drift")
            started = time.monotonic()
            if kind == "observe":
                detail = memory.observe(key, value, tick, table)
                truth.append((tick, key, value))
                detail["observation"] = value
                counts["observations"] += 1
                counts["admitted"] += int(detail["admitted"])
                if not detail["admitted"]:
                    P.require(memory.checkpoint() == before, "rejection state drift")
            else:
                actual, readout = memory.read(key, at)
                expected = [v for t, k, v in truth if k == key and (at is None or t <= at)][-1]
                correct = type(actual) is type(expected) and actual == expected
                detail = {"actual": actual, "expected": expected, "correct": correct, **readout}
                counts["queries"] += 1
                counts["correct"] += int(correct)
                counts["unavailable_history"] += int(readout.get("unavailable_history", False))
                cell = counts["cohorts"].setdefault(cohort, {"queries": 0, "correct": 0})
                cell["queries"] += 1
                cell["correct"] += int(correct)
                P.require(memory.checkpoint() == before, "query mutated state")
            after = memory.checkpoint()
            counts["max_checkpoint_bytes"] = max(counts["max_checkpoint_bytes"], len(before), len(after))
            writer.emit({"phase": "trajectory", "stream": name, "operator": operator,
                         "horizon": horizon, "case": case, "tick": tick, "operation": kind,
                         "key": key.wire(), "at": at, "cohort": cohort, "detail": detail,
                         "before_hex": before.hex(), "after_hex": after.hex(),
                         "seconds": time.monotonic() - started})
        P.require(counts["observations"] == 24 and counts["queries"] == 28, "trajectory census")
        totals[name] = counts
        print(json.dumps({"phase": "trajectory", "stream": name, **counts}), flush=True)
    P.require(len(totals) == 18 and sum(c["observations"] for c in totals.values()) == 432 and
              sum(c["queries"] for c in totals.values()) == 504, "full trajectory census")
    return totals


def run():
    start = time.monotonic()
    P.require(not OUT.exists(), "output exists; no retry/overwrite")
    P.require(shutil.disk_usage(HERE).free >= 5 * 1024**3, "5 GiB preflight")
    OUT.mkdir(parents=True)
    writer = Writer(start)
    summary = {"complete": False, "errors": [], "python": sys.version, "numpy": M.np.__version__,
               "new_sampled_endpoints": 0, "model_calls": 0, "exact_response_only": True}
    try:
        suite = unittest.defaultTestLoader.loadTestsFromName(__package__ + ".test_source")
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        summary["tests"] = {"run": result.testsRun, "failures": len(result.failures), "errors": len(result.errors)}
        P.require(result.wasSuccessful() and result.testsRun == 20, "planted machinery tests")
        table = P.domain()
        summary["snapshots"] = retrospective(writer, table)
        summary["trajectories"] = trajectories(writer, table)
        summary["complete"] = True
    except BaseException as error:
        summary["errors"].append(type(error).__name__ + ": " + str(error))
        raise
    finally:
        writer.stream.close()
        summary["seconds"] = time.monotonic() - start
        (OUT / "summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2, allow_nan=False) + "\n")
        files = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p.read_bytes()).hexdigest()}
                 for p in sorted(OUT.iterdir()) if p.is_file()}
        (OUT / "manifest.json").write_text(json.dumps(files, sort_keys=True, indent=2) + "\n")


def main():
    with patch.object(A.R, "endpoint_at", side_effect=AssertionError("B9 no sampled endpoints")), \
         patch.object(A.R, "guarded_train", side_effect=AssertionError("B9 no primitive training")), \
         patch.object(A.D.secrets, "token_bytes", side_effect=AssertionError("B9 no random nonce")):
        run()
