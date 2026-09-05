"""One fake-only regression of started-group cleanup, never the qualification body."""
import datetime as dt
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

BASE = Path(__file__).resolve().parent
OUT = BASE / "cleanup_regression_receipt"
spec = importlib.util.spec_from_file_location("il01_cleanup_target", BASE / "qualify_once.py")
target = importlib.util.module_from_spec(spec)
spec.loader.exec_module(target)

def record(name, value):
    with (OUT / name).open("x") as f:
        json.dump(value, f, sort_keys=True, indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    (OUT / name).chmod(0o444)

def main():
    OUT.mkdir(exist_ok=False)
    deadline = time.monotonic() + 90
    record("begin.json", {"kind": "fake_process_cleanup_only", "credit": False,
        "started_at": dt.datetime.now(dt.timezone.utc).isoformat(), "cases": 3,
        "maximum_seconds": 90, "qualification_body_calls": 0, "lake_calls": 0,
        "driver_sha256": hashlib.sha256((BASE / "qualify_once.py").read_bytes()).hexdigest()})
    rows = []
    writer = "import sys,time; print('CHILD_READY',flush=True); [(print('tick',flush=True),time.sleep(.02)) for _ in range(3000)]"
    try:
        for label, exit_code in [("exited_success", 0), ("exited_failure", 7), ("live_leader", None)]:
            proc = None
            path = OUT / (label + ".log")
            leader = ("import subprocess,sys,time; subprocess.Popen([sys.executable,'-u','-c',sys.argv[1]]); "
                + ("time.sleep(60)" if exit_code is None else "time.sleep(.1); sys.exit(" + str(exit_code) + ")"))
            try:
                with path.open("xb", buffering=0) as log:
                    proc = subprocess.Popen([sys.executable, "-u", "-c", leader, writer],
                        stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
                    limit = min(deadline, time.monotonic() + 10)
                    while True:
                        ready = b"CHILD_READY" in path.read_bytes()
                        state = proc.poll()
                        if ready and (state == exit_code if exit_code is not None else state is None):
                            break
                        assert time.monotonic() < limit, label
                        time.sleep(.01)
                    os.killpg(proc.pid, 0)  # The group still exists before cleanup.
                    cleanup = target.stop_started_group(proc)
                    assert cleanup["group_quiescent"] is True
                    stable = path.read_bytes()
                    time.sleep(.15)
                    assert path.read_bytes() == stable, "Writer survived cleanup"
                    rows.append({"case": label, "leader_before": state, "cleanup": cleanup,
                        "raw_bytes": len(stable), "raw_sha256": hashlib.sha256(stable).hexdigest()})
            finally:
                if proc is not None:
                    target.stop_started_group(proc)
                path.chmod(0o444)
            assert time.monotonic() < deadline
        record("result.json", {"status": "PASS", "credit": False,
            "kind": "fake_process_cleanup_only", "cases": rows, "lake_calls": 0,
            "qualification_body_calls": 0, "finished_at": dt.datetime.now(dt.timezone.utc).isoformat()})
        print("IL01_FAKE_CLEANUP_REGRESSION_OK cases=3 lake=0 qualification=0")
    except BaseException as exc:
        record("failure.json", {"status": "FAIL", "credit": False, "error": repr(exc), "cases": rows})
        raise

if __name__ == "__main__":
    main()
