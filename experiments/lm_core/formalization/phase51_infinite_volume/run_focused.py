"""Bounded Phase51 developer invocations; output/log generation only."""
import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import shutil
import signal
import subprocess
import sys
import threading
import time

ROOT = pathlib.Path(__file__).resolve().parents[4]
BASE = pathlib.Path(__file__).resolve().parent
START = dt.datetime(2026, 9, 3, 20, 16, 45, tzinfo=dt.timezone.utc)
SOURCES = [
    "Foundation/Rung0_Substrate/SquareChainLocalLearning.lean",
    "Foundation/Rung0_Substrate/CountableMarkedLocalClocks.lean",
    "Foundation/Rung0_Substrate/FiniteRangeLineGraphicalProcess.lean",
    "Foundation/Rung0_Substrate/SquareChainInfiniteVolume.lean",
    "Foundation.lean",
]

def now():
    return dt.datetime.now(dt.timezone.utc)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cost", type=int, default=1)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command
    if command and command[0] == "--":
        command = command[1:]
    if not command or args.cost < 1:
        raise SystemExit("Explicit nonempty command and positive invocation cost required")
    runs = BASE / "invocations"
    runs.mkdir(exist_ok=True)
    prior = sorted(runs.glob("*/record.json"))
    used = sum(json.loads(p.read_text())["invocation_cost"] for p in prior)
    elapsed = (now() - START).total_seconds()
    if elapsed >= 240 * 60 or used + args.cost > 140:
        raise SystemExit(f"AUTHORING_BUDGET_EXHAUSTED elapsed={elapsed} used={used}")
    number = used + 1
    folder = runs / f"{number:03d}"
    folder.mkdir()
    snapshot = folder / "source"
    snapshot.mkdir()
    hashes = {}
    for relative in SOURCES:
        src = ROOT / relative
        if src.exists():
            dest = snapshot / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
            hashes[relative] = hashlib.sha256(src.read_bytes()).hexdigest()
    record = {
        "invocation_number": number,
        "invocation_cost": args.cost,
        "argv": command,
        "cwd": str(ROOT),
        "start_utc": now().isoformat(),
        "authoring_elapsed_at_start_seconds": elapsed,
        "input_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "source_sha256": hashes,
        "status": "running",
    }
    target = folder / "record.json"
    target.write_text(json.dumps(record, indent=2) + "\n")
    started = time.monotonic()
    print(f"PHASE51_INVOCATION {number} cost={args.cost} argv={command}", flush=True)
    with (folder / "raw.log").open("wb") as output:
        process = subprocess.Popen(command, cwd=ROOT, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, start_new_session=True)
        timeout_state = {"expired": False}
        def expire():
            timeout_state["expired"] = True
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        timer = threading.Timer(max(0.01, 240 * 60 - (now() - START).total_seconds()), expire)
        timer.daemon = True
        timer.start()
        assert process.stdout is not None
        for chunk in iter(lambda: process.stdout.read1(65536), b""):
            output.write(chunk)
            output.flush()
            sys.stdout.buffer.write(chunk)
            sys.stdout.buffer.flush()
        code = process.wait()
        timer.cancel()
    record.update(end_utc=now().isoformat(), elapsed_seconds=time.monotonic()-started,
                  exit_code=code, status="timed_out" if timeout_state["expired"] else "finished")
    target.write_text(json.dumps(record, indent=2) + "\n")
    print(f"PHASE51_INVOCATION_END {number} exit={code} used={used+args.cost}", flush=True)
    return code

if __name__ == "__main__":
    raise SystemExit(main())
