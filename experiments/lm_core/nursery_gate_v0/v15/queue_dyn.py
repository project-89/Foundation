#!/usr/bin/env python3
"""Dynamic dev queue: worker loops share one EDITABLE job-list file and a machine-wide slot directory, so priorities
can change while jobs run (edit the file; every pick re-reads it).

Job list: one job per line 'TAG CLASS_SPEC SUITE SEED', run in file order; blank lines and '#' comments are ignored;
a line 'STOP' makes idle loops exit. A line 'CMD TAG NAME ARGV...' runs ARGV (no shell; cwd v09, PYTHONPATH v15) as a job:
its output marker is <TAG>/<NAME>.json (written by the queue on rc 0) and its stdout/stderr go to <TAG>/<NAME>.log. A job is skipped if its output JSON exists or its .claim file exists (claims are
O_EXCL, so loops and the pool queues of queue_dev.py never duplicate work). A failed job keeps its claim, rewritten as
'failed rc=N', and is not retried.
Slots: <v014_dev>/.slots/slot_<i> files hold '<pid> <owner>'; a slot whose pid has died is reaped, so in-flight jobs
of other queues can hold slots by writing their worker pid into a free slot file (--external PID,PID,...).
Each job runs in a fresh subprocess (python3 -c 'run_v014_dev.run_job(...)').
Run from v09 with PYTHONPATH=../v15:  python3 ../v15/queue_dyn.py --jobs FILE [--slots 8] [--loops 8] [--external PIDS]"""
import argparse, json, os, subprocess, sys, threading, time  # noqa: E401

HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
DEV = os.path.join(V09, "artifacts", "v014_dev")
SLOTS = os.path.join(DEV, ".slots")
LOCK = threading.Lock()


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def log(fh, **kw):
    with LOCK:
        fh.write(json.dumps({"t": time.strftime("%H:%M:%S"), **kw}) + "\n")
        fh.flush()


def acquire(nslots, owner):
    while True:
        with LOCK:
            for i in range(nslots):
                f = os.path.join(SLOTS, f"slot_{i}")
                try:
                    pid = int(open(f).read().split()[0])
                    if not alive(pid):
                        os.remove(f)
                except (FileNotFoundError, ValueError, IndexError):
                    pass
                try:
                    fd = os.open(f, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                    os.write(fd, f"{os.getpid()} {owner}".encode())
                    os.close(fd)
                    return f
                except FileExistsError:
                    continue
        time.sleep(15)


def pick(jobs_file):
    """(spec, suite, seed, outdir, claim, name) of the first runnable job, claimed (('CMD', argv, None, ...) for a CMD
    line); None if none; 'STOP' on STOP."""
    with LOCK:
        for line in open(jobs_file):
            line = line.split("#")[0].strip()
            if not line:
                continue
            if line == "STOP":
                return "STOP"
            parts = line.split()
            if parts[0] == "CMD":
                tag, name, argv = parts[1], parts[2], parts[3:]
            else:
                tag, spec, suite, seed = parts
                name = f"{spec.split(':')[1]}_{suite}_{seed}"
            outdir = os.path.join(DEV, tag)
            os.makedirs(outdir, exist_ok=True)
            if os.path.exists(os.path.join(outdir, name + ".json")):
                continue
            claim = os.path.join(outdir, name + ".claim")
            try:
                fd = os.open(claim, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, str(os.getpid()).encode())
                os.close(fd)
            except FileExistsError:
                continue
            if parts[0] == "CMD":
                return "CMD", argv, None, outdir, claim, name
            return spec, suite, int(seed), outdir, claim, name
    return None


def loop(k, a, fh):
    env = dict(os.environ, PYTHONPATH=os.path.join(os.path.dirname(HERE), "v15"))
    while True:
        slot = acquire(a.slots, f"loop{k}")
        job = pick(a.jobs)
        if job is None or job == "STOP":
            os.remove(slot)
            if job == "STOP":
                log(fh, loop=k, event="stop")
                return
            time.sleep(60)
            continue
        spec, suite, seed, outdir, claim, name = job
        log(fh, loop=k, event="start", job=name, tag=os.path.basename(outdir), slot=os.path.basename(slot))
        t0 = time.time()
        if spec == "CMD":
            with open(os.path.join(outdir, name + ".log"), "a") as jl:
                rc = subprocess.run(suite, cwd=V09, env=env, stdout=jl, stderr=jl).returncode
            if rc == 0:
                with open(os.path.join(outdir, name + ".json"), "w") as mk:
                    json.dump({"cmd": suite, "rc": rc, "secs": round(time.time() - t0, 1)}, mk)
        else:
            code = (f"import sys; sys.path[:0] = [{V09!r}, {HERE!r}]; import run_v014_dev as R; "
                    f"print(R.run_job(({spec!r}, {suite!r}, {seed}, 96, {outdir!r})))")
            with open(os.path.join(DEV, "queue_dyn_jobs.log"), "a") as jl:
                rc = subprocess.run([sys.executable, "-c", code], cwd=V09, env=env, stdout=jl, stderr=jl).returncode
        ok = rc == 0 and os.path.exists(os.path.join(outdir, name + ".json"))
        if ok:
            os.remove(claim)
        else:
            open(claim, "w").write(f"failed rc={rc}")
        os.remove(slot)
        log(fh, loop=k, event="done" if ok else "failed", job=name, rc=rc, secs=round(time.time() - t0, 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", required=True)
    ap.add_argument("--slots", type=int, default=8)
    ap.add_argument("--loops", type=int, default=8)
    ap.add_argument("--external", default="", help="comma-separated pids of in-flight external workers to hold slots")
    a = ap.parse_args()
    os.makedirs(SLOTS, exist_ok=True)
    for pid in [int(x) for x in a.external.split(",") if x]:
        if alive(pid):
            f = acquire(a.slots, f"external{pid}")
            open(f, "w").write(f"{pid} external")
    fh = open(os.path.join(DEV, "queue_dyn.log"), "a")
    log(fh, event="begin", loops=a.loops, slots=a.slots, external=a.external)
    th = [threading.Thread(target=loop, args=(k, a, fh), daemon=False) for k in range(a.loops)]
    for t in th:
        t.start()
    for t in th:
        t.join()
    log(fh, event="end")


if __name__ == "__main__":
    main()
