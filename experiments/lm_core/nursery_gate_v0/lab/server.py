#!/usr/bin/env python3
"""The Living Substrate Lab server (lab/README.md).

  python3 lab/server.py [--port 8890] [--no-live]      then open http://localhost:8890

Serves the web app (lab/web), the run store (REST), the experiments registry, recording jobs (each a separate
`python -m engine.record` process that survives the server), and the live organism (one session process, streamed over
the WebSocket /ws/live to every open tab). Everything runs on this machine; nothing is sent anywhere else.
"""

from __future__ import annotations

import argparse
import asyncio
import json
from contextlib import asynccontextmanager
import multiprocessing as mp
import os
import signal
import subprocess
import sys
import time

LAB = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, LAB)

import numpy as np  # noqa: E402
import uvicorn  # noqa: E402
from fastapi import Body, FastAPI, HTTPException, Request, WebSocket, WebSocketDisconnect  # noqa: E402
from fastapi.responses import FileResponse, JSONResponse, Response  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402

from engine import NG, RUNS, store  # noqa: E402
from engine import experiments as EX  # noqa: E402

WEB = os.path.join(LAB, "web")
PY = sys.executable
MAX_JOBS = int(os.environ.get("LAB_MAX_JOBS", "2"))      # the machine-wide cap is 8 dev workers; the lab takes few

# ---------------------------------------------------------------- the live organism
class Live:
    def __init__(self):
        self.proc = None
        self.cmd_q = self.out_q = None
        self.clients: set[WebSocket] = set()
        self.cache: dict = {}
        self.track_meta: dict = {}
        self.cmat: dict = {}
        self.task = None

    def start(self, cfg=None):
        from engine.session import session_main
        ctx = mp.get_context("spawn")
        self.cmd_q, self.out_q = ctx.Queue(), ctx.Queue()
        self.proc = ctx.Process(target=session_main, args=(self.cmd_q, self.out_q, cfg), daemon=True)
        self.proc.start()
        self.task = asyncio.get_running_loop().create_task(self.pump())

    def alive(self):
        return self.proc is not None and self.proc.is_alive()

    def command(self, cmd: dict):
        if self.alive():
            self.cmd_q.put(cmd)

    async def pump(self):
        loop = asyncio.get_running_loop()
        while True:
            kind, data = await loop.run_in_executor(None, self.out_q.get)
            if kind == "json":
                msg = json.loads(data)
                t = msg.get("type")
                if t in ("session", "status"):
                    self.cache[t] = data
                    if t == "session":
                        self.track_meta.clear()
                        self.cmat.clear()
                        for key in [x for x in self.cache if x.startswith("couplings")]:
                            del self.cache[key]
                elif t == "track":
                    self.track_meta[msg.get("track")] = data
                elif t == "couplings":
                    self.cache[f"couplings{msg.get('track')}"] = data
                await self.broadcast(data)
            else:
                if data[:4] == b"CMAT":
                    k = int.from_bytes(data[4:8], "little")
                    self.cmat[k] = data
                await self.broadcast(data)

    async def broadcast(self, data):
        dead = []
        for ws in list(self.clients):
            try:
                if isinstance(data, (bytes, bytearray)):
                    await ws.send_bytes(data)
                else:
                    await ws.send_text(data)
            except Exception:                                      # noqa: BLE001
                dead.append(ws)
        for ws in dead:
            self.clients.discard(ws)
        if dead:
            self.command({"cmd": "clients", "n": len(self.clients)})


LIVE = Live()
ARGS = argparse.Namespace(live=True)


@asynccontextmanager
async def lifespan(_app):
    if ARGS.live:
        LIVE.start()
    yield
    if LIVE.proc is not None:                       # SIGTERM: the session closes its live run, then exits
        LIVE.proc.terminate()
        LIVE.proc.join(5)


app = FastAPI(title="Living Substrate Lab", lifespan=lifespan)


@app.websocket("/ws/live")
async def ws_live(ws: WebSocket):
    await ws.accept()
    if not LIVE.alive():
        await ws.send_text(json.dumps({"type": "offline", "data": {"reason": "the live organism is not running"}}))
    LIVE.clients.add(ws)
    for key in ("session", "status"):
        if key in LIVE.cache:
            await ws.send_text(LIVE.cache[key])
    for k in sorted(LIVE.track_meta):
        await ws.send_text(LIVE.track_meta[k])
        if f"couplings{k}" in LIVE.cache:
            await ws.send_text(LIVE.cache[f"couplings{k}"])
    for k in sorted(LIVE.cmat):
        await ws.send_bytes(LIVE.cmat[k])
    LIVE.command({"cmd": "clients", "n": len(LIVE.clients)})
    try:
        while True:
            msg = await ws.receive_text()
            try:
                cmd = json.loads(msg)
            except json.JSONDecodeError:
                continue
            if cmd.get("cmd") == "restart_session":
                if LIVE.proc is not None:
                    LIVE.proc.terminate()
                LIVE.start(cmd.get("cfg"))
                continue
            LIVE.command(cmd)
    except WebSocketDisconnect:
        pass
    finally:
        LIVE.clients.discard(ws)
        LIVE.command({"cmd": "clients", "n": len(LIVE.clients)})


# ---------------------------------------------------------------- runs
def _err(e):
    if isinstance(e, FileNotFoundError):
        raise HTTPException(404, str(e))
    raise HTTPException(400, str(e))


@app.get("/api/runs")
def runs():
    return store.list_runs()


@app.get("/api/runs/{run_id}")
def run(run_id: str):
    try:
        return store.manifest(run_id)
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.patch("/api/runs/{run_id}")
def run_patch(run_id: str, body: dict = Body(...)):
    try:
        return store.set_meta(run_id, **body)
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.delete("/api/runs/{run_id}")
def run_delete(run_id: str):
    try:
        store.delete_run(run_id)
        return {"deleted": run_id}
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.get("/api/runs/{run_id}/t/{k}/organism")
def organism(run_id: str, k: int):
    try:
        out = store.organism(run_id, k)
        out["n_frames"] = store.n_frames(run_id, k)
        return out
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.get("/api/runs/{run_id}/t/{k}/frames")
def frames(run_id: str, k: int, start: int = 0, count: int = 4096):
    try:
        return Response(store.frames_bytes(run_id, k, start, min(count, 200_000)), media_type="application/octet-stream",
                        headers={"X-Frames-Total": str(store.n_frames(run_id, k))})
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.get("/api/runs/{run_id}/t/{k}/segments")
def segments(run_id: str, k: int, start: int = 0, limit: int | None = None):
    try:
        return store.read_jsonl(store.track_path(run_id, k, "segments.jsonl"), start, limit)
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.get("/api/runs/{run_id}/t/{k}/events")
def events(run_id: str, k: int, start: int = 0, limit: int | None = None, ev: str | None = None):
    try:
        rows = store.read_jsonl(store.track_path(run_id, k, "events.jsonl"), start, None)
        if ev:
            keep = set(ev.split(","))
            rows = [r for r in rows if r.get("ev") in keep]
        return rows[:limit] if limit else rows
    except Exception as e:                                          # noqa: BLE001
        _err(e)


EP_KEEP = ("k", "t0", "t1", "frame0", "frame1", "mode", "teach", "cue", "action", "correct", "reward", "register",
           "to", "accepted", "reads", "gate", "coupling", "events")
OBS_KEEP = ("mouth", "coh_P", "coh_L", "coh_H", "amp_P", "amp_L", "amp_H", "energy", "reg_amp")


@app.get("/api/runs/{run_id}/t/{k}/episodes")
def episodes(run_id: str, k: int, full: bool = False):
    """The episode table (compact unless full): what the learning curves and the timeline need."""
    try:
        rows = [r for r in store.read_jsonl(store.track_path(run_id, k, "events.jsonl")) if r.get("ev") == "episode"]
    except Exception as e:                                          # noqa: BLE001
        _err(e)
    if full:
        return rows
    out = []
    for r in rows:
        d = {key: r.get(key) for key in EP_KEEP if key in r}
        obs = r.get("obs") or {}
        d["obs"] = {key: obs.get(key) for key in OBS_KEEP if key in obs}
        canon = obs.get("canon") or {}
        d["obs"].update({key: canon.get(key) for key in ("full_I_phase", "full_NPD", "Q_NPD", "I_E", "hidden_block_lock",
                                                         "full_N_active", "full_K_bar", "full_B_fb", "full_C")})
        if "clr" in obs:
            d["obs"]["clr_above"] = obs["clr"].get("above_line")
            d["obs"]["clr_strong_above"] = obs["clr"].get("strong_above_line")
        if "structural" in obs:
            d["obs"]["eff_rank"] = obs["structural"].get("full_effective_rank")
            d["obs"]["NPD_spec"] = obs["structural"].get("full_NPD_spec")
        if "key_match" in obs:
            d["obs"]["key_match"] = obs["key_match"]
        d["registers"] = r.get("registers")
        out.append(d)
    return out


_CURVES: dict = {}


@app.get("/api/runs/{run_id}/t/{k}/curve")
def curve(run_id: str, k: int, points: int = 120):
    """The run's learning at a glance: the reward rate of training episodes (moving window 24) and every evaluation's
    accuracy (the share of rewarded frozen reads per evaluate call), downsampled."""
    try:
        p = store.track_path(run_id, k, "events.jsonl")
        mt = os.path.getmtime(p)
    except Exception as e:                                          # noqa: BLE001
        _err(e)
    hit = _CURVES.get((run_id, k))
    if hit and hit[0] == mt:
        return hit[1]
    train, evals, cur = [], [], None
    for r in store.read_jsonl(p):
        ev = r.get("ev")
        if ev == "context" and r.get("mode") == "eval":
            cur = {"k": None, "which": r.get("which"), "n": 0, "ok": 0, "t": r.get("t")}
            evals.append(cur)
        elif ev == "episode":
            if r.get("mode") == "train" and r.get("reward") is not None:
                train.append((r["k"], int(bool(r["reward"]))))
            elif r.get("mode") == "eval" and cur is not None and r.get("reward") is not None:
                cur["n"] += 1
                cur["ok"] += int(bool(r["reward"]))
                cur["k"] = r["k"]
    rate = []
    for i in range(len(train)):
        w = train[max(0, i - 23): i + 1]
        rate.append((train[i][0], sum(x for _, x in w) / len(w)))
    step = max(1, len(rate) // points)
    out = {"reward": rate[::step] + (rate[-1:] if rate and (len(rate) - 1) % step else []),
           "evals": [{"k": e["k"], "which": e["which"], "acc": e["ok"] / e["n"]} for e in evals if e["n"]],
           "n_train": len(train)}
    _CURVES[(run_id, k)] = (mt, out)
    return out


_EP_INDEX: dict = {}


@app.get("/api/runs/{run_id}/t/{k}/episode/{n}")
def episode(run_id: str, k: int, n: int):
    """One episode's full record (all its observables), found through a byte-offset index of the events file."""
    try:
        p = store.track_path(run_id, k, "events.jsonl")
        mt = os.path.getmtime(p)
    except Exception as e:                                          # noqa: BLE001
        _err(e)
    idx = _EP_INDEX.get((run_id, k))
    if not idx or idx[0] != mt:
        offs, pos = {}, 0
        with open(p, "rb") as f:
            for line in f:
                if b'"ev":"episode"' in line:
                    try:
                        offs[json.loads(line)["k"]] = pos
                    except Exception:                               # noqa: BLE001
                        pass
                pos += len(line)
        idx = (mt, offs)
        _EP_INDEX[(run_id, k)] = idx
    if n not in idx[1]:
        raise HTTPException(404, "no such episode")
    with open(p, "rb") as f:
        f.seek(idx[1][n])
        return json.loads(f.readline())


@app.get("/api/runs/{run_id}/t/{k}/couplings")
def couplings_index(run_id: str, k: int):
    try:
        return store.read_jsonl(store.track_path(run_id, k, "couplings.jsonl"))
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.get("/api/runs/{run_id}/t/{k}/couplings/{i}")
def couplings(run_id: str, k: int, i: int):
    try:
        n = len(store.organism(run_id, k)["c_index"])
        return Response(store.couplings_bytes(run_id, k, i, n), media_type="application/octet-stream")
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.get("/api/runs/{run_id}/t/{k}/jacobian")
def jacobian(run_id: str, k: int, frame: int):
    """The relaxation spectrum at a recorded moment: the state of `frame`, the couplings in force then, and the clamp
    and excitability offsets of the substrate call it belongs to."""
    from engine import observables as OB
    try:
        meta = store.organism(run_id, k)
        rec = store.frames(run_id, k, frame, 1)[0]
        snaps = store.read_jsonl(store.track_path(run_id, k, "couplings.jsonl"))
        snap = max((s for s in snaps if (s.get("frame") or 0) <= frame), key=lambda s: s["i"], default=snaps[0])
        vals = np.frombuffer(store.couplings_bytes(run_id, k, snap["i"], len(meta["c_index"])), dtype=np.complex64)
        org = OB.organism_from_meta(meta, vals.astype(np.complex128))
        x = rec["w"].astype(np.float64)
        w = x[0::2] + 1j * x[1::2]
        seg = None
        for s in store.read_jsonl(store.track_path(run_id, k, "segments.jsonl")):
            if s.get("frame0") is not None and s["frame0"] <= frame < (s.get("frame1") or 0):
                seg = s
                break
        cue = mask = mu = None
        if seg and seg.get("cue") is not None:
            cue, mask = np.array(seg["cue"]), np.array(seg["mask"], bool)
        if seg and seg.get("mu") is not None:
            mu = np.zeros(64)
            for m, u in enumerate(OB.REGS):
                mu[u] = seg["mu"][m]
        out = OB.jacobian(org, w, cue, mask, mu)
        out.update({"frame": frame, "t": int(rec["t"]), "phase": seg.get("phase") if seg else None, "snapshot": snap["i"]})
        return out
    except Exception as e:                                          # noqa: BLE001
        _err(e)


# ---------------------------------------------------------------- recording jobs
@app.get("/api/protocols")
def protocols():
    from engine.record import PROTOCOLS
    return {k: v[2] for k, v in PROTOCOLS.items()}


def _running_jobs():
    return [m for m in store.list_runs() if m.get("kind") == "protocol" and m.get("status") == "running"]


@app.post("/api/jobs")
def job_start(body: dict = Body(...)):
    if len(_running_jobs()) >= MAX_JOBS:
        raise HTTPException(409, f"{MAX_JOBS} recordings are already running (the lab keeps the machine's cap of 8 dev "
                                 "workers in mind); wait for one to finish")
    proto = body.get("protocol", "train")
    seed = int(body.get("seed", 191))
    run_id = f"{time.strftime('%Y%m%d-%H%M%S')}-{store._slug(body.get('title') or f'{proto} seed {seed}')}"
    cmd = [PY, "-m", "engine.record", "--protocol", proto, "--seed", str(seed), "--run-id", run_id,
           "--variant", body.get("variant", "lv-resC-cal-L4-MV583-FEMSG"), "--teach", body.get("teach", "bandit"),
           "--stride", str(int(body.get("stride", 20))), "--eval-reps", str(int(body.get("eval_reps", 24)))]
    for key, flag in (("per_cue", "--per-cue"), ("title", "--title"), ("sets", "--sets"), ("notes", "--notes")):
        if body.get(key):
            cmd += [flag, str(body[key])]
    if body.get("mech"):
        cmd += ["--mech", json.dumps(body["mech"])]
    if body.get("tags"):
        cmd += ["--tags", ",".join(body["tags"])]
    os.makedirs(RUNS, exist_ok=True)
    log = open(os.path.join(RUNS, f"{run_id}.log"), "w")
    subprocess.Popen(cmd, cwd=LAB, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    return {"run_id": run_id, "cmd": " ".join(cmd[1:])}


@app.post("/api/jobs/{run_id}/stop")
def job_stop(run_id: str):
    m = store.manifest(run_id)
    if m.get("pid"):
        try:
            os.kill(int(m["pid"]), signal.SIGINT)
        except OSError:
            pass
    return {"stopping": run_id}


@app.get("/api/jobs/{run_id}/log")
def job_log(run_id: str):
    p = os.path.join(RUNS, f"{run_id}.log")
    if not os.path.exists(p):
        raise HTTPException(404, "no log")
    return Response(open(p, errors="replace").read()[-20000:], media_type="text/plain")


# ---------------------------------------------------------------- experiments, artifacts, docs
@app.get("/api/experiments")
def experiments():
    return EX.listing()


@app.get("/api/experiments/{eid:path}")
def experiment(eid: str):
    try:
        return EX.entry(eid)
    except KeyError:
        raise HTTPException(404, eid)


@app.get("/api/artifact")
def artifact(path: str):
    try:
        return Response(EX.read_artifact(path), media_type="text/plain; charset=utf-8")
    except Exception as e:                                          # noqa: BLE001
        _err(e)


@app.get("/api/info")
def info():
    return {"ng": NG, "runs": RUNS, "live": LIVE.alive(), "max_jobs": MAX_JOBS, "running_jobs": len(_running_jobs())}


app.mount("/", StaticFiles(directory=WEB, html=True), name="web")


@app.middleware("http")
async def no_cache(request: Request, call_next):
    resp = await call_next(request)
    if request.url.path.endswith((".js", ".css", ".html", ".md")) or request.url.path == "/":
        resp.headers["Cache-Control"] = "no-cache"
    return resp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8890)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--no-live", action="store_true")
    a = ap.parse_args()
    ARGS.live = not a.no_live
    print(f"Living Substrate Lab: http://localhost:{a.port}  (runs in {RUNS})", flush=True)
    uvicorn.run(app, host=a.host, port=a.port, log_level="warning")


if __name__ == "__main__":
    main()
