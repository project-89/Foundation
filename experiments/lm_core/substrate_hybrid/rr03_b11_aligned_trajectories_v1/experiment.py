"""Two fixed rational proposal systems, unchanged nonlinear admission and scorer."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
import time
import unittest
from unittest.mock import patch
from ..rr03_b10_feasibility_v1 import diagnostic as D

L, M, A, E = D.L, D.M, D.A, D.E
HERE = Path(__file__).parent
OUT = HERE / "artifacts/trajectories_v1"
B9 = HERE.parent / "rr03_b9_margin_construction_v1/artifacts/margins_v1"
ARMS = ("aligned", "nominal", "kv")
MAGIC = b"R3B111"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), default=D.encode, allow_nan=False).encode()


class Memory:
    def __init__(self, operator, horizon=0):
        L.require(operator in ARMS, "operator")
        L.require(horizon == 0 if operator == "kv" else horizon in (8, 24), "horizon")
        self.operator = operator
        self.inner = M.Memory("kv" if operator == "kv" else "margin", horizon).inner

    def checkpoint(self):
        raw = MAGIC + bytes([ARMS.index(self.operator)]) + self.inner.checkpoint()
        L.require(len(raw) <= 16384, "inclusive state cap")
        return raw

    @classmethod
    def restore(cls, raw):
        L.require(type(raw) is bytes and 8 <= len(raw) <= 16384 and raw[:6] == MAGIC and
                  raw[6] < len(ARMS), "B11 checkpoint")
        inner = A.D.Memory.restore(raw[7:])
        result = cls(ARMS[raw[6]], inner.config.get("history_slots", 0))
        L.require(result.inner.config == inner.config, "configuration drift")
        result.inner = inner
        L.require(result.checkpoint() == raw, "noncanonical checkpoint")
        return result

    def observe(self, key, value, tick, table, limits, bounds):
        A.S.integer(tick, self.inner.clock + 1)
        if self.operator == "kv":
            self.inner.observe(key, value, tick)
            return {"admitted": True, "solver": None, "proposal": None, "metrics": None,
                    "reason": "exact_kv"}
        targets = M.target_atoms(self.inner, key, value)
        mode = "interior" if self.operator == "aligned" else "nominal"
        a, b, _, _ = D.system(self.inner.bank, targets, mode, limits)
        result = L.solve(a, b, bounds)
        checked = D.inspect_result(self.inner.bank, targets, mode, limits, table, result)
        constraint_keys = ("coordinates", "row_names", "matrix", "rhs")
        system_hash = sha256(canonical({k: checked[k] for k in constraint_keys})).hexdigest()
        checked.pop("matrix")
        candidate = checked.pop("candidate", None)
        metrics = checked.pop("original_metrics", None)
        admitted = candidate is not None and metrics["joint"]
        if admitted:
            self.inner = M.commit_bank(self.inner, tuple(candidate), targets, key, tick)
        reason = ("accepted_original_gate" if admitted else "rounded_original_gate_failed"
                  if candidate is not None else "auxiliary_infeasible" if result["status"] == "infeasible"
                  else "bounded_unresolved")
        return {"admitted": admitted, "mode": mode, "targets": targets, "solver": result,
                "constraint_sha256": system_hash, "constraints": checked,
                "proposal": candidate, "metrics": metrics, "reason": reason}

    def read(self, key, at=None):
        return M.Memory.read(self, key, at)


def counts():
    return {"observations": 0, "admitted": 0, "queries": 0, "correct": 0,
            "unavailable_history": 0, "max_checkpoint_bytes": 0, "cohorts": {}}


def expected_answer(truth, key, at):
    return [v for t, k, v in truth if k == key and (at is None or t <= at)][-1]


def score(actual, expected):
    return type(actual) is type(expected) and actual == expected


def tally(cell, kind, detail, cohort, before, after):
    if kind == "observe":
        cell["observations"] += 1; cell["admitted"] += int(detail["admitted"])
    else:
        cell["queries"] += 1; cell["correct"] += int(detail["correct"])
        cell["unavailable_history"] += int(detail.get("unavailable_history", False))
        sub = cell["cohorts"].setdefault(cohort, {"queries": 0, "correct": 0})
        sub["queries"] += 1; sub["correct"] += int(detail["correct"])
    cell["max_checkpoint_bytes"] = max(cell["max_checkpoint_bytes"], len(before), len(after))


def archives():
    digests = {"rows.jsonl": "b8af79780a99e10741c5ef20499aaa3a4802adc9e7696a0735cb6e7fee20a813",
               "summary.json": "f74de92a0fb06c0b7b51f8a46448f8953d4cbea100f32382621ee05e98943515"}
    for name, digest in digests.items():
        L.require(sha256((B9 / name).read_bytes()).hexdigest() == digest, "B9 archive digest")
    records = {}
    with (B9 / "rows.jsonl").open() as stream:
        for line in stream:
            row = json.loads(line)
            if row["phase"] == "trajectory":
                records.setdefault(row["stream"], []).append(row)
    totals, kv_answers = {}, {}
    expected_names = {f"{arm}:{h}:{c}" for h in (8, 24) for arm in M.ARMS[:-1] for c in (0, 1)}
    expected_names |= {f"kv:0:{c}" for c in (0, 1)}
    L.require(set(records) == expected_names, "historical stream census")
    for name, rows in records.items():
        arm, hs, cs = name.split(":"); h, case = int(hs), int(cs)
        last, truth, cell = M.Memory(arm, h).checkpoint(), [], counts()
        operations = list(E.operations(case)); L.require(len(rows) == len(operations) == 52, "historical op census")
        for number, (row, op) in enumerate(zip(rows, operations, strict=True)):
            tick, kind, key, at, value, cohort = op
            L.require((row["tick"], row["operation"], row["key"], row["at"], row["cohort"]) ==
                      (tick, kind, key.wire(), at, cohort), "historical input drift")
            before, after = bytes.fromhex(row["before_hex"]), bytes.fromhex(row["after_hex"])
            L.require(before == last, "historical checkpoint chain")
            detail = row["detail"]
            if kind == "observe":
                L.require(detail["observation"] == value, "historical observation")
                truth.append((tick, key, value))
                if not detail["admitted"]:
                    L.require(before == after, "historical rollback")
            else:
                expected = expected_answer(truth, key, at)
                L.require(detail["expected"] == expected and detail["correct"] == score(detail["actual"], expected),
                          "historical scoring")
                L.require(before == after, "historical query mutation")
                if arm == "kv":
                    kv_answers[case, number] = detail["actual"]
            tally(cell, kind, detail, cohort, before, after); last = after
        totals[name] = cell
    L.require(totals == json.loads((B9 / "summary.json").read_text())["trajectories"], "historical summary drift")
    return totals, kv_answers


class Writer:
    def __init__(self, start):
        self.start, self.bytes = start, 0
        self.stream = (OUT / "rows.jsonl").open("x")

    def bounds(self):
        L.require(time.monotonic() - self.start < 780, "780s soft stop")
        L.require(shutil.disk_usage(HERE).free >= 5 * 1024**3, "5 GiB disk stop")

    def emit(self, row):
        raw = canonical(row) + b"\n"; self.bytes += len(raw)
        L.require(self.bytes < 31 * 1024**2, "32 MiB artifacts cap")
        self.stream.write(raw.decode()); self.stream.flush()


def trajectories(writer, table, limits, kv_answers):
    streams = [(h, arm, case) for h in (8, 24) for arm in ARMS[:-1] for case in (0, 1)]
    streams += [(0, "kv", case) for case in (0, 1)]
    totals = {}
    for horizon, operator, case in streams:
        name = f"{operator}:{horizon}:{case}"
        memory, truth, cell = Memory(operator, horizon), [], counts()
        extra = {"first_rejection": None, "reasons": {}, "solver_statuses": {},
                 "target_failures": 0, "protection_failures": 0, "seconds": 0.}
        for number, (tick, kind, key, at, value, cohort) in enumerate(E.operations(case)):
            writer.bounds(); before = memory.checkpoint(); memory = Memory.restore(before)
            L.require(memory.checkpoint() == before, "restore drift")
            began = time.monotonic()
            if kind == "observe":
                detail = memory.observe(key, value, tick, table, limits, writer.bounds)
                detail["observation"] = value; truth.append((tick, key, value))
                reason = detail["reason"]; extra["reasons"][reason] = extra["reasons"].get(reason, 0) + 1
                if detail["solver"] is not None:
                    status = detail["solver"]["status"]
                    extra["solver_statuses"][status] = extra["solver_statuses"].get(status, 0) + 1
                if detail["metrics"] is not None:
                    extra["target_failures"] += int(not detail["metrics"]["acquired"])
                    extra["protection_failures"] += int(not detail["metrics"]["preserved"])
                if not detail["admitted"]:
                    L.require(memory.checkpoint() == before, "rejection state drift")
                    if extra["first_rejection"] is None:
                        extra["first_rejection"] = tick
            else:
                actual, readout = memory.read(key, at); expected = expected_answer(truth, key, at)
                detail = {"actual": actual, "expected": expected, "correct": score(actual, expected), **readout}
                L.require(memory.checkpoint() == before, "query mutation")
                if operator == "kv":
                    L.require(score(actual, kv_answers[case, number]), "fresh/historical KV semantic drift")
            elapsed = time.monotonic() - began; extra["seconds"] += elapsed
            after = memory.checkpoint(); tally(cell, kind, detail, cohort, before, after)
            writer.emit({"stream": name, "operator": operator, "horizon": horizon, "case": case,
                         "tick": tick, "operation": kind, "key": key.wire(), "at": at, "cohort": cohort,
                         "detail": detail, "before_hex": before.hex(), "after_hex": after.hex(), "seconds": elapsed})
            print(json.dumps({"stream": name, "operation": number + 1, "kind": kind}), flush=True)
        L.require(cell["observations"] == 24 and cell["queries"] == 28, "fresh stream census")
        totals[name] = {**cell, **extra}
    L.require(len(totals) == 10 and sum(c["observations"] for c in totals.values()) == 240 and
              sum(c["queries"] for c in totals.values()) == 280, "fresh full census")
    return totals


def run():
    started = time.monotonic()
    L.require(not OUT.exists(), "output exists; no retry")
    L.require(shutil.disk_usage(HERE).free >= 5 * 1024**3, "5 GiB preflight")
    OUT.mkdir(parents=True); writer = Writer(started)
    summary = {"complete": False, "errors": [], "new_sampled_endpoints": 0, "model_calls": 0,
               "python": sys.version, "exact_response_only": True, "fresh_trajectories": {},
               "historical_b9_trajectories": {}}
    try:
        suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromName(name) for name in
            (D.__package__ + ".test_source", __package__ + ".test_source"))
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        summary["tests"] = {"run": result.testsRun, "failures": len(result.failures), "errors": len(result.errors)}
        L.require(result.wasSuccessful() and result.testsRun == 32, "planted fixtures")
        table, limits = D.domain(); summary["domain"] = limits
        history, kv_answers = archives(); summary["historical_b9_trajectories"] = history
        summary["fresh_trajectories"] = trajectories(writer, table, limits, kv_answers)
        summary["complete"] = True
    except BaseException as error:
        summary["errors"].append(type(error).__name__ + ": " + str(error)); raise
    finally:
        writer.stream.close(); summary["seconds"] = time.monotonic() - started
        (OUT / "summary.json").write_bytes(canonical(summary) + b"\n")
        files = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p.read_bytes()).hexdigest()}
                 for p in sorted(OUT.iterdir()) if p.is_file()}
        (OUT / "manifest.json").write_text(json.dumps(files, sort_keys=True, indent=2) + "\n")


def main():
    with patch.object(A.R, "endpoint_at", side_effect=AssertionError("no sampled endpoints")), \
         patch.object(A.R, "guarded_train", side_effect=AssertionError("no primitive training")), \
         patch.object(A.D.secrets, "token_bytes", side_effect=AssertionError("no random nonce")):
        run()
