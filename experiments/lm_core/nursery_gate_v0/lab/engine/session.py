"""A LIVE ORGANISM: one process, one continuous trajectory, paced in wall-clock time, steered from the lab.

The organism is the experiments' organism (test_minimal_scaffold.make), followed by the probe, which streams every
recorded state to the server and, when recording is on, writes the life into the run store as a 'live' run. Between
commands it keeps living (free dynamics with its own noise) while anyone is watching.

Control commands act at once, between pieces of a substrate call: pause, resume, speed, stop (after the current
episode), abort (now), set (a physical parameter), kick (perturb a unit), clients. Programs queue: look (a frozen read
of a cue), teach (one episode, bandit or supervised), ask + judge (a bandit episode rewarded by the person),
train (a set), evaluate (a set), rest, restart (kill and restart), revise (change a cue's rule), custom (present any
phase pattern), key (play a register's key: present the pattern its couplings answer best), mech (adaptation and the
re-entrant beat), new (a new organism).
Messages out: ("json", str) and ("bin", bytes). Binary: b"FRMS" + u32 track + u32 count + FRAME records;
b"CMAT" + u32 track + u32 snapshot + u32 n + complex64 values on the track's coupling index.
"""

from __future__ import annotations

import collections
import queue as _queue
import struct
import time
import traceback
from dataclasses import replace

import numpy as np

from . import NG  # noqa: F401
from . import observables as OB
from . import probe as PR
from .store import RunWriter, dumps

import gate_life as GL  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402
from world1 import make_bandit_world, make_chain_world, make_factor_world  # noqa: E402

DEFAULT = {"seed": 191, "variant": "lv-resC-cal-L4-MV583-FEMSGH", "world": "bandit", "speed": 3.0, "stride": 5,
           "record": True, "record_idle": False, "idle": True}
CONTROL = {"pause", "resume", "speed", "stop", "abort", "set", "kick", "clients", "idle", "status", "record_idle", "jacobian"}
MECH = ("relay_gain", "relay_steps", "relay_clamp", "relay_cancel", "kappa", "tau_a")


def make_world(kind, seed):
    if kind == "chain":
        return make_chain_world(seed)
    if kind in ("G1", "G2"):
        return make_factor_world(seed, kind)
    if kind == "similar":
        return T.similar_world(seed)
    return make_bandit_world(seed)


def rest(sc, steps):
    """A free rest of the organism's own trajectory (named so the probe labels it 'rest')."""
    def delay():
        sc.sub.run(int(steps))
    delay()


class Pacer:
    piece = 20

    def __init__(self, s):
        self.s = s
        self.ref = None

    def tick(self, n, track):
        s = self.s
        s.poll()
        while s.paused and not s.abort_now:
            s.flush()
            s.poll(timeout=0.1)
        if s.abort_now:
            s.abort_now = False
            raise PR.Interrupt()
        s.maybe_status()
        if s.speed <= 0:
            self.ref = None
            return
        now = time.perf_counter()
        if self.ref is None or self.ref[2] != s.speed:
            self.ref = [now, 0, s.speed]
        self.ref[1] += n
        due = self.ref[0] + self.ref[1] / (s.speed * 100.0)
        if due > now:
            s.flush()
            time.sleep(due - now)
        elif now - due > 0.25:
            self.ref = [now, 0, s.speed]


class Session:
    def __init__(self, cmd_q, out_q, cfg=None):
        self.cmd_q, self.out_q = cmd_q, out_q
        self.cfg = dict(DEFAULT, **(cfg or {}))
        self.speed = float(self.cfg["speed"])
        self.paused = False
        self.abort_now = False
        self.stop_after = False
        self.clients = 0
        self.queue = collections.deque()
        self.buf, self.buf_n, self.buf_t = [], 0, time.time()
        self.status_t = 0.0
        self.program = None
        self.pending = None
        self.run = None
        self.pacer = Pacer(self)
        self.new_organism(self.cfg)

    # -- output
    def out(self, kind, data):
        self.out_q.put((kind, data))

    def send(self, type_, data=None, **kw):
        self.flush()
        self.out("json", dumps({"type": type_, "data": data, **kw}))

    def flush(self):
        if self.buf:
            by = {}
            for k, b in self.buf:
                by.setdefault(k, []).append(b)
            for k, bs in by.items():
                payload = b"".join(bs)
                self.out("bin", b"FRMS" + struct.pack("<II", k, len(payload) // 264) + payload)
            self.buf, self.buf_n = [], 0
        self.buf_t = time.time()

    def sink(self, track, kind, payload):
        if kind == "frames":
            self.buf.append((track.k, payload.tobytes()))
            self.buf_n += len(payload)
            if self.buf_n >= 24 or time.time() - self.buf_t > 0.03:
                self.flush()
        elif kind == "couplings":
            info, vals = payload
            self.send("couplings", info, track=track.k)
            self.out("bin", b"CMAT" + struct.pack("<III", track.k, int(info["i"]), len(vals)) + vals.tobytes())
        else:
            self.send(kind, payload, track=track.k)

    def maybe_status(self, force=False):
        now = time.time()
        if force or now - self.status_t > 0.5:
            self.status_t = now
            tr = self.track
            self.send("status", {"speed": self.speed, "paused": self.paused, "program": self.program,
                                 "queue": [c.get("cmd") for c in self.queue], "t": tr.t, "episodes": tr.n_episodes,
                                 "run": self.run.id if self.run else None, "recording": self.run is not None,
                                 "pending": self.pending is not None and {"action": self.pending[2],
                                                                          "register": self.pending[3],
                                                                          "cue": self.pending[4]},
                                 "idle": self.cfg["idle"], "clients": self.clients, "mech": self.mech_state(),
                                 "phys": {"T": float(self.sc.organism.phys.T),
                                          "clamp": float(np.mean(np.atleast_1d(self.sc.organism.phys.clamp_strength))),
                                          "lam": float(self.sc.organism.body.lam)}})

    # -- the organism
    def new_organism(self, cfg):
        if self.run is not None:
            self.track.close_implicit()
            self.run.close_or_discard("complete")
        self.cfg.update(cfg)
        c = self.cfg
        seed, variant = int(c["seed"]), c["variant"]
        self.world = make_world(c["world"], seed)
        self.rng = np.random.default_rng([seed, 5150])
        short = variant.replace("lv-resC-cal-L4-MV583-", "")
        self.run = RunWriter(f"live {short} seed {seed} {c['world']}", "live",
                             {"variant": variant, "seed": seed, "world": c["world"], "session": True},
                             int(c["stride"]), ["live"]) if c["record"] else None
        self.probe = PR.Probe(run=self.run, stride=int(c["stride"]), sink=self.sink, pacer=self.pacer, heavy_every=4)
        PR.install(self.probe)
        self.send("session", {"cfg": self.cfg, "run": self.run.id if self.run else None,     # first: clients reset
                              "world": c["world"], "sets": {k: list(map(int, v)) for k, v in self.world.sets.items()}})
        self.sc = T.make(seed, variant, self.world)                                          # the track follows
        self.track = self.probe.tracks[-1]
        self.writer = self.track.writer
        self.restarts = 0
        self.pending = None
        self.maybe_status(True)

    def mech_state(self):
        sc = self.sc
        return {"relay_gain": float(getattr(sc, "relay_gain", 0.0)), "relay_steps": int(getattr(sc, "relay_steps", 0)),
                "relay_clamp": bool(getattr(sc, "relay_clamp", False)),
                "relay_cancel": bool(getattr(sc, "relay_cancel", False)),
                "kappa": float(getattr(sc.sub, "kappa", 0.0)), "tau_a": float(getattr(sc.sub, "tau_a", 10.0)),
                "available": hasattr(sc, "relay_gain")}

    # -- commands
    def poll(self, timeout=None):
        try:
            while True:
                cmd = self.cmd_q.get(timeout=timeout) if timeout else self.cmd_q.get_nowait()
                timeout = None
                if cmd.get("cmd") in CONTROL:
                    self.control(cmd)
                else:
                    self.queue.append(cmd)
                    self.maybe_status(True)
        except _queue.Empty:
            pass

    def control(self, cmd):
        c, sc = cmd["cmd"], self.sc
        if c == "pause":
            self.paused = True
        elif c == "resume":
            self.paused = False
        elif c == "speed":
            self.speed = float(cmd.get("value", 3.0))
        elif c in ("stop", "abort"):
            self.queue.clear()
            self.stop_after = True
            if self.pending is not None:                      # an unanswered question is withdrawn, nothing written
                self.pending = None
                self.track.end_episode()
            elif c == "abort" and self.program is not None:
                self.abort_now = True
            self.paused = False
        elif c == "clients":
            self.clients = int(cmd.get("n", 0))
        elif c == "idle":
            self.cfg["idle"] = bool(cmd.get("on", True))
        elif c == "record_idle":
            self.cfg["record_idle"] = bool(cmd.get("on", False))
        elif c == "kick":
            u = int(cmd["unit"])
            z = float(cmd.get("amp", 1.0)) * np.exp(1j * float(cmd.get("phase", 0.0)))
            sc.sub.w[:, u] += z
            self.track.event({"ev": "kick", "unit": u, "amp": float(cmd.get("amp", 1.0)),
                              "phase": float(cmd.get("phase", 0.0))})
        elif c == "set":
            self.set_param(cmd["param"], cmd["value"])
        elif c == "jacobian":                 # the relaxation spectrum at this moment, under the drive in force now
            cue, mask, mu = getattr(self.track, "last_drive", (None, None, None))
            cue = None if cue is None else np.atleast_2d(cue)[0]
            mask = None if mask is None else np.atleast_2d(mask)[0]
            try:
                out = OB.jacobian(sc.organism, sc.sub.w[0].copy(), cue, mask, mu)
                out["t"] = self.track.t
                self.send("jacobian", out)
            except Exception as e:                                  # noqa: BLE001
                self.send("error", {"error": f"jacobian: {e!r}"})
        self.maybe_status(True)

    def set_param(self, p, v):
        org = self.sc.organism
        if p == "T":
            org.phys = replace(org.phys, T=float(v))
        elif p == "clamp":
            org.phys = replace(org.phys, clamp_strength=float(v))
        elif p == "lam":
            org.body = replace(org.body, lam=float(v))
        elif p in ("kappa", "tau_a"):
            if hasattr(self.sc.sub, p):
                setattr(self.sc.sub, p, float(v))
                if p == "kappa":
                    self.sc.sub.mode = "mu"
        elif p in MECH:
            if hasattr(self.sc, "relay_gain"):
                setattr(self.sc, p, type(getattr(self.sc, p))(v))
        else:
            return
        self.track.event({"ev": "set", "param": p, "value": v})

    def execute(self, cmd):
        c = cmd["cmd"]
        self.program = c
        self.stop_after = False
        self.maybe_status(True)
        sc, w = self.sc, self.world
        tr = self.track
        if c == "look":
            cue = int(cmd["cue"])
            noisy, mask = w.present(cue, self.rng, 1)
            tr.begin_episode(cue=cue, teach="look", world=w, mode="play")
            sc.present(noisy[0], mask[0], learn=False, rng=self.rng)
            tr.end_episode()
        elif c == "teach":
            cue = int(cmd["cue"])
            noisy, mask = w.present(cue, self.rng, 1)
            GL.teach_one(sc, cmd.get("teach", "bandit"), w, cue, noisy[0], mask[0])
        elif c == "ask":
            cue = int(cmd["cue"]) if cmd.get("cue") is not None else None
            if cue is not None:
                noisy, mask = w.present(cue, self.rng, 1)
                ph, mk = noisy[0], mask[0]
            else:
                ph, mk = np.asarray(cmd["phases"], float), np.asarray(cmd.get("mask", [1] * 16), bool)
            tr.begin_episode(cue=cue, teach="judge", world=w, mode="train")
            _, a, reg = sc.present(ph, mk)
            self.pending = (ph, mk, int(a), int(reg), cue)
            self.send("ask", {"action": int(a), "register": int(reg), "cue": cue,
                              "correct": int(w.rule[cue]) if cue is not None and cue in w.rule else None})
        elif c == "judge":
            if self.pending is None:
                return
            ph, mk, a, reg, cue = self.pending
            self.pending = None
            ok = bool(cmd.get("reward"))
            sc._trial_target = sc.codes[a] if ok else None
            new = sc.after_trial(reg, ph, mk, ok)
            sc._current_register = new
            if ok:
                sc.reward(ph, mk, sc.codes[a], True)
            elif new == reg:
                sc.depress()
            tr.end_episode(ok)
        elif c == "train":
            cues = w.cues(cmd.get("set", "A"))
            order = [x for x in cues for _ in range(int(cmd.get("per_cue", 8)))]
            self.rng.shuffle(order)
            for i, x in enumerate(order):
                if self.stop_after:
                    break
                noisy, mask = w.present(x, self.rng, 1)
                GL.teach_one(sc, cmd.get("teach", "bandit"), w, x, noisy[0], mask[0])
                self.send("progress", {"program": "train", "done": i + 1, "of": len(order)})
        elif c == "evaluate":
            T.CFG["eval_reps"] = int(cmd.get("reps", 4))
            acc, per = T.evaluate(sc, w, cmd.get("set", "A"), int(cmd.get("key", 0)))
            self.send("evaluation", {"set": cmd.get("set", "A"), "accuracy": acc, "per_cue": per})
        elif c == "rest":
            rest(sc, int(cmd.get("steps", 1000)))
        elif c == "restart":
            self.restarts += 1
            self.sc = GL.restart(sc, [int(self.cfg["seed"]), 909, self.restarts])
        elif c == "revise":
            self.world = w.revise(int(cmd["cue"]), int(cmd["action"]))
        elif c == "custom":
            ph = np.asarray(cmd["phases"], float)
            mk = np.asarray(cmd.get("mask", [1] * 16), bool)
            tr.begin_episode(cue=None, teach="custom", world=w, mode="play")
            sc.present(ph, mk, learn=False, rng=self.rng)
            tr.end_episode()
        elif c == "key":
            r = int(cmd["register"])
            K = sc.organism.C[np.ix_(OB.REGS[r], np.arange(16))]
            v = np.linalg.svd(K)[2][0]
            ph = np.angle(np.conj(v))
            tr.begin_episode(cue=None, teach=f"key {r}", world=w, mode="play")
            sc.present(ph, np.ones(16, bool), learn=False, rng=self.rng)
            tr.end_episode()
        elif c == "mech":
            for k in MECH:
                if k in cmd:
                    self.set_param(k, cmd[k])
        elif c == "new":
            self.new_organism({k: cmd[k] for k in ("seed", "variant", "world", "record", "stride") if k in cmd})
        self.program = None
        self.maybe_status(True)

    def idle_step(self):
        tr = self.track
        writer = tr.writer
        if not self.cfg["record_idle"]:
            tr.writer = None
        try:
            self.sc.sub.run(100)
        finally:
            tr.writer = writer

    def loop(self):
        while True:
            try:
                if self.queue and self.pending is None:
                    self.execute(self.queue.popleft())
                elif self.queue and self.pending is not None and self.queue[0].get("cmd") == "judge":
                    self.execute(self.queue.popleft())
                elif (self.cfg["idle"] and self.clients > 0 and not self.paused and self.pending is None):
                    self.idle_step()
                else:
                    self.flush()
                    self.poll(timeout=0.2)
                    self.maybe_status()
            except PR.Interrupt:
                self.program = None
                tr = self.track
                tr.ep, tr.modes, tr.mode = None, [], ""
                self.send("interrupted", {"t": tr.t})
            except Exception as e:                                  # noqa: BLE001  (the organism outlives a bad command)
                self.program = None
                self.send("error", {"error": repr(e), "trace": traceback.format_exc()[-3000:]})


def session_main(cmd_q, out_q, cfg=None):
    import signal
    import sys
    s = Session(cmd_q, out_q, cfg)

    def bye(*_):                                    # a stopped server closes the live run (or drops it if empty)
        if s.run is not None:
            s.track.close_implicit()
            s.run.close_or_discard("stopped")
        sys.exit(0)
    signal.signal(signal.SIGTERM, bye)
    s.loop()
