#!/usr/bin/env python3
"""Run the Lean <-> organism correspondence tests and hold every row's verdict to expected_verdicts.json.

Each test_<Module>.py (cwd = its group directory) runs sequentially under the venv python with single-threaded BLAS and
no bytecode.  It writes its rows next to itself (rows_<Module>.json, or results_<Module>.json for G1); this runner
reads them, compares (group, test, row index) -> verdict with expected_verdicts.json, writes results/summary.json and
exits 1 if any verdict differs from expected, any expected row is missing / any row is new, or any test crashed.

  run_all.py                          every test (51), writes results/summary.json
  run_all.py --group G1_evidence      subset (repeatable; "G1" also works); writes results/summary_subset.json
  run_all.py --test Spine --test CLR  subset by Lean module name
  run_all.py --update-expected        rewrite expected_verdicts.json from this run (never on a crash)
  run_all.py --list                   list the tests and exit
Raw per-test stdout/stderr go to results/logs/<group>/<Module>.log.  Standard library only.
"""
import argparse
import collections
import datetime as dt
import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent                    # <repo>/experiments/lm_core/nursery_gate_v0/lean_correspondence
REPO_ROOT = HERE.parents[3]
EXPECTED = HERE / "expected_verdicts.json"
RESULTS = HERE / "results"
DEFAULT_PYTHON = "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python"
TEST_ENV = {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "1", "MKL_NUM_THREADS": "1",
            "PYTHONDONTWRITEBYTECODE": "1"}
VERDICTS = ("MATCH", "PARTIAL", "NOT_IMPLEMENTED", "NOT_TESTABLE", "MISMATCH")
SCHEMA = 1


def discover():
    """[(group, module, path)] for every group directory G<k>_* holding test_<Module>.py, in sorted order."""
    out = []
    for gdir in sorted(p for p in HERE.iterdir() if p.is_dir() and re.fullmatch(r"G\d+_\w+", p.name)):
        for t in sorted(gdir.glob("test_*.py")):
            out.append((gdir.name, t.stem[len("test_"):], t))
    return out


def load_rows(path):
    """Rows of one test as [{row, lean_module, lean_decls, verdict}], from a list, {"rows": [...]} or a single-row file."""
    data = json.loads(path.read_text())
    if isinstance(data, dict):
        data = data["rows"] if "rows" in data else [data]
    if not isinstance(data, list) or not data:
        raise ValueError("no rows")
    return [dict(row=i, lean_module=r["lean_module"], lean_decls=list(r["lean_decls"]), verdict=r["verdict"]) for i, r in enumerate(data)]


def run_one(py, env, group, module, path, timeout):
    """Run one test; returns a result dict.  A stale rows file is deleted first so it can never be mistaken for fresh output."""
    outs = [path.parent / f"rows_{module}.json", path.parent / f"results_{module}.json"]
    for o in outs:
        o.unlink(missing_ok=True)
    log = RESULTS / "logs" / group / f"{module}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    status, rc, err = "ok", None, None
    with open(log, "w") as lf:
        proc = subprocess.Popen([str(py), str(path)], cwd=str(path.parent), env=env, stdout=lf, stderr=subprocess.STDOUT,
                                start_new_session=True)
        try:
            rc = proc.wait(timeout=timeout)
            if rc != 0:
                status, err = "crashed", f"exit code {rc}"
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()
            status, err = "timeout", f"killed after {timeout:.0f}s"
        except BaseException:
            os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()
            raise
    secs = round(time.time() - t0, 1)
    rows = []
    if status == "ok":
        out = next((o for o in outs if o.exists()), None)
        if out is None:
            status, err = "crashed", "exited 0 but wrote no rows file"
        else:
            try:
                rows = load_rows(out)
            except Exception as e:  # noqa: BLE001
                status, err = "crashed", f"unreadable {out.name}: {e!r}"
    res = dict(group=group, test=module, status=status, returncode=rc, seconds=secs, rows=rows)
    if status != "ok":
        res["error"] = err
        res["log_tail"] = log.read_text(errors="replace").splitlines()[-12:]
    return res


def tally(rows):
    c = collections.Counter(r["verdict"] for r in rows)
    return {**{v: c.get(v, 0) for v in VERDICTS}, **{k: n for k, n in c.items() if k not in VERDICTS}}


def counts(rows):
    """rows: [{group, verdict, ...}] -> {rows, by_verdict, by_group{group: {rows, <verdicts>}}}."""
    by_group = {}
    for g in sorted({r["group"] for r in rows}):
        grp = [r for r in rows if r["group"] == g]
        by_group[g] = {"rows": len(grp), **tally(grp)}
    return {"rows": len(rows), "by_verdict": tally(rows), "by_group": by_group}


def key(r):
    return (r["group"], r["test"], r["row"])


def compare(expected_rows, actual_rows, ran, crashed):
    """Compare only the tests that ran.  Rows of crashed tests are reported as crashes, not as missing rows."""
    exp = {key(r): r for r in expected_rows if (r["group"], r["test"]) in ran and (r["group"], r["test"]) not in crashed}
    act = {key(r): r for r in actual_rows}
    changes, missing, new, meta = [], [], [], []
    for k in sorted(set(exp) | set(act)):
        e, a = exp.get(k), act.get(k)
        where = dict(group=k[0], test=k[1], row=k[2])
        if e and a:
            if e["verdict"] != a["verdict"]:
                changes.append(dict(where, lean_decls=a["lean_decls"], expected=e["verdict"], actual=a["verdict"]))
            elif e["lean_decls"] != a["lean_decls"]:
                meta.append(dict(where, expected_decls=e["lean_decls"], actual_decls=a["lean_decls"]))
        elif e:
            missing.append(dict(where, lean_decls=e["lean_decls"], expected=e["verdict"]))
        else:
            new.append(dict(where, lean_decls=a["lean_decls"], actual=a["verdict"]))
    return changes, missing, new, meta


def git(*args):
    try:
        return subprocess.run(["git", "-C", str(REPO_ROOT), *args], capture_output=True, text=True, timeout=60).stdout.rstrip("\n")
    except Exception:  # noqa: BLE001
        return None


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1) + "\n")
    tmp.replace(path)


def selected(tests, groups, modules):
    out = tests
    if groups:
        out = [t for t in out if any(t[0].startswith(g) for g in groups)]
    if modules:
        out = [t for t in out if t[1] in modules]
    return out


def split(values):
    return [x for v in (values or []) for x in v.split(",") if x]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--group", action="append", help="run only this group, e.g. G1_evidence (repeatable / comma-separated)")
    ap.add_argument("--test", action="append", help="run only this Lean module, e.g. Spine (repeatable / comma-separated)")
    ap.add_argument("--update-expected", action="store_true", help="rewrite expected_verdicts.json from this run (refused after a crash)")
    ap.add_argument("--python", default=os.environ.get("LEAN_CORR_PYTHON", DEFAULT_PYTHON), help="interpreter for the tests (default: the project venv)")
    ap.add_argument("--timeout", type=float, default=7200.0, help="per-test timeout in seconds (default 7200); a timeout counts as a crash")
    ap.add_argument("--list", action="store_true", help="list the tests and exit")
    ap.add_argument("--summary", help="write the summary here instead of results/summary.json (full) / results/summary_subset.json (subset)")
    args = ap.parse_args()

    alltests = discover()
    groups, modules = split(args.group), split(args.test)
    tests = selected(alltests, groups, modules)
    if not tests:
        ap.error("no test matches --group/--test")
    if args.list:
        for g, m, p in tests:
            print(f"{g}/{m}")
        return 0
    full = len(tests) == len(alltests)
    py = Path(args.python)
    if not py.exists():
        print(f"WARNING: {py} not found; falling back to {sys.executable} (numpy/scipy versions may differ)", file=sys.stderr)
        py = Path(sys.executable)
    env = {**os.environ, **TEST_ENV}
    expected = json.loads(EXPECTED.read_text()) if EXPECTED.exists() else {"rows": []}
    if not EXPECTED.exists() and not args.update_expected:
        print(f"WARNING: {EXPECTED.name} is missing; every row will be reported as new", file=sys.stderr)

    pyenv = subprocess.run([str(py), "-c", "import sys, numpy, scipy; print(sys.version.split()[0], 'numpy', numpy.__version__, 'scipy', scipy.__version__)"],
                           capture_output=True, text=True).stdout.strip() or None
    git_head = (git("rev-parse", "HEAD") or "").strip() or None          # recorded BEFORE the run: the tree the verdicts belong to
    modified = [ln[3:] for ln in (git("status", "--porcelain", "--untracked-files=no", "--", "experiments/lm_core/nursery_gate_v0") or "").splitlines()
                if "lean_correspondence" not in ln]
    started = dt.datetime.now(dt.timezone.utc)
    t_start = time.time()
    print(f"[run_all] {len(tests)} test(s), python {py} ({pyenv}), per-test timeout {args.timeout:.0f}s", flush=True)
    results = []
    for i, (g, m, p) in enumerate(tests, 1):
        print(f"[{i:2d}/{len(tests)}] {g}/{m} ...", flush=True)
        res = run_one(py, env, g, m, p, args.timeout)
        results.append(res)
        vc = " ".join(f"{k}={n}" for k, n in tally(res["rows"]).items() if n)
        print(f"[{i:2d}/{len(tests)}] {g}/{m}: {res['status']} in {res['seconds']}s  rows={len(res['rows'])} {vc}"
              + (f"  ERROR {res['error']}" if res["status"] != "ok" else ""), flush=True)
    wall = round(time.time() - t_start, 1)

    ran = {(r["group"], r["test"]) for r in results}
    crashed = {(r["group"], r["test"]) for r in results if r["status"] != "ok"}
    actual_rows = [dict(group=r["group"], test=r["test"], **row) for r in results for row in r["rows"]]
    changes, missing, new, meta = compare(expected.get("rows", []), actual_rows, ran, crashed)
    exp_ran = [r for r in expected.get("rows", []) if (r["group"], r["test"]) in ran]

    summary = dict(
        schema=SCHEMA, scope="full" if full else "subset", groups_run=sorted({g for g, _ in ran}), tests_run=len(results),
        started_utc=started.isoformat(timespec="seconds"), finished_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        wall_seconds=wall, python=str(py), python_env=pyenv, git_head_at_start=git_head,
        modified_tracked_files_in_nursery_at_start=modified,
        counts=counts(actual_rows), expected_counts=counts(exp_ran),
        tests=[dict(group=r["group"], test=r["test"], status=r["status"], returncode=r["returncode"], seconds=r["seconds"], rows=len(r["rows"]),
                    verdicts={k: n for k, n in tally(r["rows"]).items() if n}) for r in results],
        verdict_changes=changes, missing_rows=missing, new_rows=new, metadata_changes=meta,
        crashed=[dict(group=r["group"], test=r["test"], status=r["status"], error=r.get("error"), log_tail=r.get("log_tail")) for r in results if r["status"] != "ok"],
    )
    differs = bool(changes or missing or new or crashed)

    if args.update_expected:
        if crashed:
            print("REFUSING --update-expected: tests crashed: " + ", ".join(f"{g}/{m}" for g, m in sorted(crashed)), file=sys.stderr)
        else:
            kept = [r for r in expected.get("rows", []) if (r["group"], r["test"]) not in ran]
            rows = sorted(kept + [dict(group=r["group"], test=r["test"], row=r["row"], lean_module=r["lean_module"], lean_decls=r["lean_decls"], verdict=r["verdict"])
                                  for r in actual_rows], key=key)
            note = ("Expected verdict of every Lean<->organism correspondence row, keyed by (group, test, row index). run_all.py exits 1 if a run differs. "
                    "Rewrite only deliberately: run_all.py --update-expected, then review the diff.")
            write_json(EXPECTED, dict(schema=SCHEMA, note=note, counts=counts(rows), rows=rows))
            print(f"[run_all] wrote {EXPECTED.name}: {len(rows)} rows ({len(changes)} verdict changes, {len(new)} new, {len(missing)} dropped accepted)")
            summary["expected_updated"] = True
            differs = False

    summary["ok"] = not differs
    out = Path(args.summary) if args.summary else RESULTS / ("summary.json" if full else "summary_subset.json")
    write_json(out, summary)

    c = summary["counts"]
    print("\n== summary ==")
    print(f"rows {c['rows']}: " + "  ".join(f"{k} {n}" for k, n in c["by_verdict"].items()))
    for g, d in c["by_group"].items():
        print(f"  {g:14s} " + "  ".join(f"{k} {n}" for k, n in d.items() if n))
    for r in results:
        print(f"  {r['seconds']:8.1f}s  {r['status']:8s} {r['group']}/{r['test']}")
    print(f"verdict changes vs expected: {len(changes)}   missing rows: {len(missing)}   new rows: {len(new)}   crashed tests: {len(crashed)}   metadata drift: {len(meta)}")
    for x in changes:
        print(f"  CHANGED {x['group']}/{x['test']} row {x['row']} {x['lean_decls']}: expected {x['expected']} -> actual {x['actual']}")
    for x in missing:
        print(f"  MISSING {x['group']}/{x['test']} row {x['row']} {x['lean_decls']} (expected {x['expected']})")
    for x in new:
        print(f"  NEW     {x['group']}/{x['test']} row {x['row']} {x['lean_decls']} ({x['actual']})")
    for x in summary["crashed"]:
        print(f"  CRASHED {x['group']}/{x['test']}: {x['status']} {x['error']}")
    print(f"wall {wall}s; summary: {out}")
    return 1 if differs else 0


if __name__ == "__main__":
    sys.exit(main())
