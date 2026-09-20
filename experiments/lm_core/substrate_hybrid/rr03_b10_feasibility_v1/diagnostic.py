"""Prospectively bounded first-failure diagnosis; no old experiment rerun."""
from bisect import bisect_left
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
import time
import unittest
from unittest.mock import patch
from . import exact_lp as L
from ..rr03_b9_margin_construction_v1 import mechanism as M

P, A, E = M.P, M.A, M.E
HERE = Path(__file__).parent
INPUT = HERE.parent / "rr03_b9_margin_construction_v1/artifacts/margins_v1/rows.jsonl"
INPUT_SHA = "b8af79780a99e10741c5ef20499aaa3a4802adc9e7696a0735cb6e7fee20a813"
OUT = HERE / "artifacts/feasibility_v1"
BASE, SCALE, PAD = F(63, 128), F(63, 64), F(1, 4096)
MODES = ("outer", "interior", "nominal")


def encode(value):
    if type(value) is F:
        return [value.numerator, value.denominator]
    raise TypeError(type(value).__name__)


def domain():
    z, even = [], []
    for k in range(-32768, 32769):
        plus, minus = P.cutoff(k), P.cutoff(-k)
        odd, error = F(plus - minus, 131072), F(65536 - plus - minus, 131072)
        for sign, cutoff in ((1, minus), (-1, plus)):
            L.require(F(63 * (65536 - cutoff), 64 * 65536) ==
                      BASE + SCALE * (sign * odd + error), "exact response identity")
        z.append(odd)
        even.append(error)
    L.require(all(x <= y for x, y in zip(z, z[1:])), "monotone inverse")
    return z, {"count": len(z), "z_min": min(z), "z_max": max(z),
               "e_min": min(even), "e_max": max(even), "identity_checks": 2 * len(z)}


def quantize(values, table):
    result = []
    for value in values:
        right = min(bisect_left(table, value), len(table) - 1)
        left = max(0, right - 1)
        chosen = left if abs(table[left] - value) <= abs(table[right] - value) else right
        result.append(bisect_left(table, table[chosen]) - 32768)
    return result


def own_interval(mean):
    lab = True if mean > F(1, 2) else False if mean < F(31, 64) else None
    if lab is None:
        return F(31, 64), F(1, 2)
    floor = min(mean - F(1, 2) if lab else F(31, 64) - mean, F(1, 32))
    return (F(1, 2) + floor, None) if lab else (None, F(31, 64) - floor)


def system(state, targets, mode, limits):
    """Compile original-state bounds, then a necessary/sufficient/nominal model."""
    L.require(mode in MODES and len(targets) == 6, "system domain")
    rows, rhs, names = [], [], []
    atoms = sorted(targets) + [a for a in range(state.atoms) if state.known(a) and a not in targets]
    for atom in atoms:
        cue = [F(s, 4) for s in A.partitioned_cue(state, atom)]
        if atom in targets:
            reserve = F(1, 16) if mode == "nominal" else F(1, 32) + (PAD if mode == "interior" else 0)
            low, high = ((F(1, 2) + reserve, None) if targets[atom]
                         else (None, F(31, 64) - reserve))
        else:
            low, high = own_interval(P.mean(state.values, A.partitioned_cue(state, atom)))
            if mode != "outer":
                low = None if low is None else low + PAD
                high = None if high is None else high - PAD
        lower_error = F(0) if mode == "nominal" else limits["e_max" if mode == "outer" else "e_min"]
        upper_error = F(0) if mode == "nominal" else limits["e_min" if mode == "outer" else "e_max"]
        if low is not None:
            rows.append([-v for v in cue]); rhs.append(-((low - BASE) / SCALE - lower_error))
            names.append(f"atom:{atom}:lower")
        if high is not None:
            rows.append(cue); rhs.append((high - BASE) / SCALE - upper_error)
            names.append(f"atom:{atom}:upper")
    used = [j for j in range(128) if any(row[j] for row in rows)]
    matrix = [[row[j] for j in used] for row in rows]
    shifted = [b - limits["z_min"] * sum(row) for row, b in zip(matrix, rhs)]
    for j, coord in enumerate(used):
        matrix.append([F(int(k == j)) for k in range(len(used))])
        shifted.append(limits["z_max"] - limits["z_min"])
        names.append(f"coordinate:{coord}:upper")
    return matrix, shifted, used, names


def selected():
    L.require(sha256(INPUT.read_bytes()).hexdigest() == INPUT_SHA, "B9 input digest")
    streams = {f"margin:{h}:{c}": [] for h in (8, 24) for c in (0, 1)}
    with INPUT.open() as source:
        for line in source:
            row = json.loads(line)
            if row["phase"] == "trajectory" and row["stream"] in streams:
                streams[row["stream"]].append(row)
    selections = []
    for name, rows in streams.items():
        _, hs, cs = name.split(":"); h, case = int(hs), int(cs)
        last = M.Memory("margin", h).checkpoint()
        first = None
        operations = list(E.operations(case))
        L.require(len(rows) == len(operations) == 52, "full selected stream census")
        for row, op in zip(rows, operations, strict=True):
            tick, kind, key, at, value, cohort = op
            L.require((row["tick"], row["operation"], row["key"], row["at"], row["cohort"]) ==
                      (tick, kind, key.wire(), at, cohort), "frozen operation drift")
            before, after = bytes.fromhex(row["before_hex"]), bytes.fromhex(row["after_hex"])
            L.require(before == last, "B9 chain")
            old, new = M.Memory.restore(before), M.Memory.restore(after)
            L.require(old.operator == new.operator == "margin" and old.inner.config == new.inner.config,
                      "selected arm/config")
            if kind == "observe":
                targets = M.target_atoms(old.inner, key, value)
                L.require(row["detail"]["targets"] == {str(a): v for a, v in targets.items()}, "targets")
                if not row["detail"]["admitted"]:
                    L.require(before == after, "rejection rollback")
                    if first is None:
                        first = (row, old.inner.bank, targets)
            else:
                L.require(before == after, "query purity")
            last = after
        L.require(first is not None and first[0]["tick"] == 5, "first-failure selector")
        row, state, targets = first
        L.require(M.verify(state, tuple(row["detail"]["proposal"]), targets) == row["detail"]["metrics"],
                  "saved first-failure exact metrics")
        selections.append(first)
    L.require(len(selections) == 4, "four selected states")
    return selections


def inspect_result(state, targets, mode, limits, table, result):
    # Rebuild from the authenticated state; trust neither simplex rows nor status alone.
    a, b, used, names = system(state, targets, mode, limits)
    detail = {"coordinates": used, "row_names": names, "matrix": a, "rhs": b}
    if result["status"] == "feasible":
        x = result["primal"]
        L.require(L.check_primal(a, b, x), "invalid primal certificate")
        z = [v + limits["z_min"] for v in x]
        candidate = list(state.values)
        for j, value in zip(used, quantize(z, table), strict=True):
            candidate[j] = value
        detail["candidate"] = candidate
        detail["original_metrics"] = M.verify(state, tuple(candidate), targets)
        shifted = [table[candidate[j] + 32768] - limits["z_min"] for j in used]
        detail["quantized_linear_feasible"] = L.check_primal(a, b, shifted)
    elif result["status"] == "infeasible":
        L.require(L.check_dual(a, b, result["dual"]), "invalid dual certificate")
        detail["dual_dot_rhs"] = sum(v * w for v, w in zip(result["dual"], b))
        detail["lower_box_weights"] = [sum(result["dual"][i] * a[i][j] for i in range(len(b)))
                                       for j in range(len(used))]
    else:
        L.require(result["status"] == "unresolved", "unknown solver status")
    return detail


def run():
    started = time.monotonic()
    def bounds():
        L.require(time.monotonic() - started < 780, "780s soft stop")
        L.require(shutil.disk_usage(HERE).free >= 5 * 1024**3, "5 GiB disk stop")
    bounds()
    L.require(not OUT.exists(), "output exists; no retry")
    OUT.mkdir(parents=True)
    summary = {"complete": False, "errors": [], "new_sampled_endpoints": 0, "model_calls": 0,
               "python": sys.version, "systems": [], "conclusions": {}}
    written = 0
    try:
        suite = unittest.defaultTestLoader.loadTestsFromName(__package__ + ".test_source")
        tests = unittest.TextTestRunner(verbosity=2).run(suite)
        summary["tests"] = {"run": tests.testsRun, "failures": len(tests.failures), "errors": len(tests.errors)}
        L.require(tests.wasSuccessful() and tests.testsRun == 20, "planted fixtures")
        table, limits = domain(); summary["domain"] = limits
        selections = selected()
        with (OUT / "rows.jsonl").open("x") as stream:
            for saved, state, targets in selections:
                witness, obstruction = False, False
                for mode in MODES:
                    bounds(); began = time.monotonic()
                    a, b, _, _ = system(state, targets, mode, limits)
                    result = L.solve(a, b, bounds)
                    detail = inspect_result(state, targets, mode, limits, table, result)
                    joint = detail.get("original_metrics", {}).get("joint", False)
                    witness |= joint
                    obstruction |= mode == "outer" and result["status"] == "infeasible"
                    record = {"stream": saved["stream"], "tick": saved["tick"], "mode": mode,
                              "before_hex": saved["before_hex"], "targets": targets,
                              "saved_b9_numerical": saved["detail"]["numerical"],
                              "result": result, "check": detail, "seconds": time.monotonic() - began}
                    raw = json.dumps(record, sort_keys=True, separators=(",", ":"), default=encode) + "\n"
                    written += len(raw.encode()); L.require(written < 15 * 1024**2, "16 MiB artifacts cap")
                    stream.write(raw); stream.flush()
                    cell = {"stream": saved["stream"], "mode": mode, "status": result["status"],
                            "pivots": result["pivots"], "integer_witness": joint,
                            "seconds": record["seconds"]}
                    summary["systems"].append(cell); print(json.dumps(cell), flush=True)
                L.require(not (witness and obstruction), "fatal contradictory certificates")
                summary["conclusions"][saved["stream"]] = ("FEASIBLE_WITNESS" if witness else
                    "INFEASIBLE_CERTIFICATE" if obstruction else "UNRESOLVED")
        L.require(len(summary["systems"]) == 12, "twelve systems")
        summary["complete"] = True
    except BaseException as error:
        summary["errors"].append(type(error).__name__ + ": " + str(error))
        raise
    finally:
        summary["seconds"] = time.monotonic() - started
        (OUT / "summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2, default=encode) + "\n")
        files = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p.read_bytes()).hexdigest()}
                 for p in sorted(OUT.iterdir()) if p.is_file()}
        (OUT / "manifest.json").write_text(json.dumps(files, sort_keys=True, indent=2) + "\n")


def main():
    with patch.object(A.R, "endpoint_at", side_effect=AssertionError("no sampled endpoint")), \
         patch.object(A.R, "guarded_train", side_effect=AssertionError("no primitive training")), \
         patch.object(A.D.secrets, "token_bytes", side_effect=AssertionError("no random nonce")):
        run()
