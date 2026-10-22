"""THE PROBE: records an organism's life without changing it.

How it watches:
- The SUBSTRATE. attach() swaps the substrate's class for a subclass (ProbedLivingSubstrate, ProbedFatigueSubstrate)
  whose run() asks the underlying run() to also record the states the probe wants. Recording only copies states: the
  Euler steps, the noise draws and their order are the substrate's own. In a paced live session a run is split into
  pieces of whole adaptation chunks; the steps and draws are again the same (the Langevin integrator carries nothing
  across calls but the state, and FatigueSubstrate's chunks keep their alignment). selftest.py checks bit-identity.
- The SCAFFOLD. present, after_trial, reward, depress and the filing writes are wrapped at the class level (never on
  the instance, so an organism still pickles, restarts and deep-copies as before) to report reads, routing and writes.
- The PROTOCOL. Module functions the experiments use (test_minimal_scaffold.make / evaluate / observe / episode,
  gate_life.teach_one / delay / restart, World1.present / revise) are wrapped to report episodes, the true cue of a
  presentation, rests and restarts. Any experiment function can therefore be run under the probe as it is.
A phase label for every substrate call is read from the call stack (gap, race, recall, beat, read, learn+/-, rest).
"""

from __future__ import annotations

import functools
import math
import sys
from dataclasses import asdict

import numpy as np

from . import NG  # noqa: F401  (paths)
from . import observables as OB
from .store import MODE_ID, PHASE_ID, pack_frames

import gate_life as GL  # noqa: E402
import living_substrate as LS  # noqa: E402
import physical_filing as PF  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402
import world1  # noqa: E402

L = slice(16, 32)
P = slice(0, 16)


class Interrupt(Exception):
    """Raised inside a substrate call to stop a paced program (the organism keeps the state it reached)."""


# ---------------------------------------------------------------- the substrate
class _Probed:
    def run(self, steps, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None, record_every=0):
        tr = self.__dict__.get("_probe")
        if tr is None or steps <= 0:
            return super().run(steps, cue, cue_mask, target, nudge, mu_extra, rng, record_every)
        return tr.run(self, super().run, steps, cue, cue_mask, target, nudge, mu_extra, rng, record_every)

    def __getstate__(self):
        d = dict(self.__dict__)
        d.pop("_probe", None)
        return d


class ProbedLivingSubstrate(_Probed, LS.LivingSubstrate):
    pass


class ProbedFatigueSubstrate(_Probed, PF.FatigueSubstrate):
    pass


_PROBED = {LS.LivingSubstrate: ProbedLivingSubstrate, PF.FatigueSubstrate: ProbedFatigueSubstrate,
           ProbedLivingSubstrate: ProbedLivingSubstrate, ProbedFatigueSubstrate: ProbedFatigueSubstrate}


def track_of(sc):
    sub = sc.__dict__.get("sub") if hasattr(sc, "__dict__") else None
    return None if sub is None else sub.__dict__.get("_probe")


# ---------------------------------------------------------------- labels
def _stack_names(depth=3, n=18):
    f, out = sys._getframe(depth), []
    while f is not None and len(out) < n:
        out.append(f.f_code.co_name)
        f = f.f_back
    return out


def _label(names, cue, target, nudge):
    if target is not None and nudge:
        return "learn+" if nudge > 0 else "learn-"
    if "_relay_beat" in names:
        return "beat"
    if "_contrast" in names:
        return "learn"
    if cue is None:
        if "delay" in names:
            return "rest"
        if names and names[0] in ("_compete", "_settle"):
            return "gap"
        return "free"
    if "_compete" in names:
        return "race"
    if names and names[0] == "find_or_assign_register":
        return "recall"
    if names and names[0] in ("_window", "_settle"):
        return "read"
    return "clamp"


def _blocks(dC):
    out = []
    for m, u in enumerate(OB.REGS):
        key = float(np.linalg.norm(dC[np.ix_(u, np.arange(16))]))
        ans = float(np.linalg.norm(dC[np.ix_(np.arange(16, 32), u)]))
        intra = float(np.linalg.norm(dC[np.ix_(u, u)]))
        if key + ans + intra > 1e-12:
            out.append({"r": m, "key": round(key, 6), "ans": round(ans, 6), "intra": round(intra, 6)})
    return out


def _f(x, nd=4):
    return None if x is None else round(float(x), nd)


# ---------------------------------------------------------------- one followed organism
class Track:
    def __init__(self, probe, k, sc, world, label, writer=None):
        self.probe, self.k, self.sc, self.world, self.label, self.writer = probe, k, sc, world, label, writer
        self.t = 0
        self.mode = ""
        self.modes = []
        self.ep = None
        self.n_episodes = 0
        self.n_segments = 0
        org = sc.organism
        self.c_index = np.argwhere(np.triu(org.mask, 1))
        self.C_last = None
        self.snap_i = -1
        self.last_read = None

    # -- static facts
    def meta(self):
        sc, org, w = self.sc, self.sc.organism, self.world
        phys = asdict(org.phys)
        phys["clamp_strength"] = float(np.mean(np.atleast_1d(phys["clamp_strength"])))
        params = {}
        for name in ("window", "record", "gap", "vigilance", "max_resets", "search_quench", "nu", "eta", "quench",
                     "enc_f", "isolation", "n_mature", "v_write", "alpha_revise", "relay_gain", "relay_steps",
                     "relay_clamp", "fatigue_kappa", "fatigue_tau"):
            v = getattr(sc, name, None)
            if isinstance(v, (int, float, str, bool, np.integer, np.floating)):
                params[name] = v.item() if hasattr(v, "item") else v
        sub = sc.sub
        if hasattr(sub, "kappa"):
            params["kappa"], params["tau_a"], params["fatigue_mode"] = float(sub.kappa), float(sub.tau_a), sub.mode
        world_d = None
        if w is not None:
            world_d = {"cue_codes": np.round(w.cue_codes, 5).tolist(), "action_codes": np.round(w.action_codes, 5).tolist(),
                       "rule": {str(k): int(v) for k, v in w.rule.items()}, "sets": {k: list(map(int, v)) for k, v in w.sets.items()},
                       "outcome": {str(k): np.round(v, 5).tolist() for k, v in w.outcome.items()},
                       "kappa": float(w.kappa), "mask_frac": float(w.mask_frac)}
        return {"label": self.label, "variant": getattr(sc, "_lab_variant", None), "seed": getattr(sc, "_lab_seed", None),
                "tag": getattr(sc, "_lab_tag", None), "class": type(sc).__name__,
                "mro": [c.__name__ for c in type(sc).__mro__][:12], "doc": (type(sc).__doc__ or "").strip()[:2000],
                "body": asdict(org.body), "phys": phys, "N": int(org.N),
                "registers": [u.tolist() for u in OB.REGS], "codes": np.round(sc.codes, 5).tolist(),
                "world": world_d, "params": params, "c_index": self.c_index.tolist(),
                "stride": self.probe.stride, "dt": float(org.phys.dt)}

    # -- the substrate call
    def run(self, sub, orig, steps, cue, cue_mask, target, nudge, mu_extra, rng, r):
        probe = self.probe
        probe.active = self
        names = _stack_names(3)
        phase = _label(names, cue, target, nudge)
        s = probe.stride
        rr = math.gcd(int(r), s) if r else s
        pacer = probe.pacer
        if pacer is None:
            piece = steps
        else:                     # whole adaptation chunks (FatigueSubstrate updates a_i per chunk from the call start)
            chunk = int(getattr(sub, "chunk", 1)) if getattr(sub, "kappa", 0.0) else 1
            unit = rr * chunk // math.gcd(rr, chunk)
            piece = max(unit, (pacer.piece // unit) * unit)
        org = sub.organism
        clamp = org.phys.clamp_strength
        seg = {"i": self.n_segments, "t0": self.t, "steps": int(steps), "phase": phase, "mode": self.mode,
               "frame0": self.writer.n_frames if self.writer else None,
               "cue": None if cue is None else np.round(np.atleast_2d(cue)[0], 4).tolist(),
               "mask": None if cue_mask is None else np.atleast_2d(cue_mask)[0].astype(int).tolist(),
               "clamp": (np.round(np.atleast_2d(clamp)[0], 3).tolist() if np.ndim(clamp) else float(clamp)),
               "target": None if target is None else np.round(np.atleast_2d(target)[0], 4).tolist(),
               "nudge": float(nudge or 0.0),
               "mu": None if mu_extra is None else [round(float(np.mean(mu_extra[u])), 3) for u in OB.REGS]}
        self.n_segments += 1
        self.last_drive = (cue, cue_mask, mu_extra)
        probe.emit(self, "segment_start", seg)
        caller, done = [], 0
        mode_id = MODE_ID.get(self.mode, 0)
        ph_id = PHASE_ID[phase]
        while done < steps:
            n = min(piece, steps - done)
            rec = orig(n, cue, cue_mask, target, nudge, mu_extra, rng, rr)
            if len(rec):
                local = done + rr * np.arange(1, len(rec) + 1)
                if r:
                    caller.append(rec[local % r == 0])
                sel = local % s == 0
                if sel.any():
                    self._frames(self.t + local[sel], ph_id, mode_id, rec[sel, 0])
            done += n
            if done == steps and steps % s:
                self._frames(np.array([self.t + steps]), ph_id, mode_id, sub.w[:1])
            if pacer is not None:
                pacer.tick(n, self)
        self.t += int(steps)
        if hasattr(sub, "a") and getattr(sub, "kappa", 0.0) and sub.a is not None:
            seg["fatigue"] = np.round(sub.a, 4).tolist()
        seg["frame1"] = self.writer.n_frames if self.writer else None
        if self.writer:
            self.writer.segment(seg)
        probe.emit(self, "segment_end", {"i": seg["i"], "t1": self.t, "fatigue": seg.get("fatigue")})
        if r:
            return np.concatenate(caller) if caller else np.empty((0,) + sub.w.shape, dtype=np.complex128)
        return np.empty((0,) + sub.w.shape, dtype=np.complex128)

    def _frames(self, t, ph, mode, w):
        rec = pack_frames(np.asarray(t, dtype=np.uint32), np.full(len(t), ph, np.uint8),
                          np.full(len(t), mode, np.uint8), np.asarray(w))
        if self.writer:
            self.writer.frames(rec)
        self.probe.emit(self, "frames", rec)

    # -- events
    def event(self, d):
        d = {"t": self.t, "frame": self.writer.n_frames if self.writer else None, **d}
        if self.writer:
            self.writer.event(d)
        self.probe.emit(self, "event", d)
        if self.ep is not None and d.get("ev") not in ("episode",):
            self.ep.setdefault("events", []).append(d["ev"] if d["ev"] != "write" else f"write:{d.get('kind')}")
        return d

    def push_mode(self, mode):
        self.modes.append(self.mode)
        self.mode = mode

    def pop_mode(self):
        self.close_implicit()
        self.mode = self.modes.pop() if self.modes else ""

    # -- episodes
    def begin_episode(self, cue=None, teach=None, world=None, mode=None, implicit=False):
        self.close_implicit()
        if mode:
            self.push_mode(mode)
        self.ep = {"k": self.n_episodes, "t0": self.t, "frame0": self.writer.n_frames if self.writer else None,
                   "mode": self.mode, "teach": teach, "cue": None if cue is None else int(cue), "implicit": implicit,
                   "_world": world or self.probe.ctx_world or self.world, "_pushed": bool(mode)}
        self.probe.emit(self, "episode_start", {k: v for k, v in self.ep.items() if not k.startswith("_")})

    def close_implicit(self):
        if self.ep is not None and self.ep.get("implicit"):
            self.end_episode()

    def end_episode(self, ok=None):
        ep, self.ep = self.ep, None
        if ep is None:
            return
        world = ep.pop("_world", None)
        pushed = ep.pop("_pushed", False)
        ep["t1"] = self.t
        ep["frame1"] = self.writer.n_frames if self.writer else None
        c = ep.get("cue")
        if world is not None and c is not None and c in world.rule:
            ep["correct"] = int(world.rule[c])
        if ok is not None:
            ep["reward"] = bool(ok)
        elif "action" in ep and "correct" in ep:
            ep["reward"] = bool(ep["action"] == ep["correct"])
        read = ep.pop("_read", None)
        if read is not None:
            w_read, samples, cue_ph, mask = read
            try:
                ep["obs"] = OB.episode_observables(self.sc, w_read, samples, cue_ph, mask, self.sc.codes)
                if self.probe.heavy_every and self.n_episodes % self.probe.heavy_every == 0:
                    ep["obs"]["structural"] = OB.structural(self.sc.organism.C, self.sc.organism.mask)
            except Exception as e:                              # noqa: BLE001  (an observable never stops a life)
                ep["obs_error"] = repr(e)
        snap = self.snapshot(reason="episode", episode=ep["k"])
        if snap is not None:
            ep["coupling"] = snap
        ep["registers"] = OB.register_table(self.sc)
        ep["ev"] = "episode"
        self.n_episodes += 1
        d = {"t": self.t, "frame": ep["frame1"], **{k: v for k, v in ep.items() if not k.startswith("_")}}
        if self.writer:
            self.writer.event(d)
            self.writer.flush()
            if self.probe.run is not None and self.n_episodes % 5 == 0:
                self.probe.run.save()
        self.probe.emit(self, "episode", d)
        if pushed:
            self.mode = self.modes.pop() if self.modes else ""

    def snapshot(self, reason, episode=None, force=False):
        C = self.sc.organism.C
        if not force and self.C_last is not None and np.array_equal(C, self.C_last):
            return None
        self.C_last = C.copy()
        vals = C[self.c_index[:, 0], self.c_index[:, 1]]
        info = {"t": self.t, "frame": self.writer.n_frames if self.writer else None, "episode": episode,
                "reason": reason, "eig": np.round(OB.spectrum_C(C), 5).tolist()}
        if self.writer:
            info["i"] = self.writer.coupling(vals, info)
        else:
            self.snap_i += 1
            info["i"] = self.snap_i
        self.probe.emit(self, "couplings", (info, vals.astype(np.complex64)))
        return info["i"]

    # -- scaffold calls (class-level wrappers land here)
    def call(self, name, orig, sc, args, kwargs):
        if name == "present":
            return self._present(orig, sc, args, kwargs)
        if name == "find_or_assign_register":
            st0 = dict(getattr(sc, "addr_stats", {}))
            win = orig(sc, *args, **kwargs)
            st1 = getattr(sc, "addr_stats", {})
            learn = kwargs.get("learn", args[2] if len(args) > 2 else True)
            self.event({"ev": "route", "winner": int(win), "accepted": bool(getattr(sc, "_accepted", True)),
                        "learn": bool(learn), "resets": int(st1.get("resets", 0) - st0.get("resets", 0)),
                        "carved": int(np.sum(sc.carved)) if hasattr(sc, "carved") else None})
            if self.ep is not None:
                self.ep.setdefault("route", int(win))
            return win
        if name == "after_trial":
            st0 = dict(getattr(sc, "addr_stats", {}))
            reg = args[0]
            success = kwargs.get("success", args[3] if len(args) > 3 else None)
            new = orig(sc, *args, **kwargs)
            st1 = getattr(sc, "addr_stats", {})
            gate = {k: int(st1.get(k, 0) - st0.get(k, 0)) for k in ("eg_opened", "eg_held", "eg_refiled", "eg_refile_none")
                    if st1.get(k, 0) != st0.get(k, 0)}
            self.event({"ev": "after_trial", "from": int(reg), "to": int(new), "success": success, "gate": gate})
            if self.ep is not None:
                self.ep["to"] = int(new)
                if gate:
                    self.ep["gate"] = gate
            return new
        C0 = sc.organism.C.copy()
        out = orig(sc, *args, **kwargs)
        dC = sc.organism.C - C0
        nrm = float(np.linalg.norm(dC))
        d = {"ev": "write", "kind": {"reward": "ep", "depress": "depress", "_crm": "key", "_merge_pair": "merge",
                                     "_free": "free", "_eg_undo": "undo", "_recycle": "recycle"}.get(name, name),
             "norm": round(nrm, 6), "blocks": _blocks(dC) if nrm > 0 else []}
        if name == "reward":
            d["register"] = int(getattr(sc, "_current_register", -1))
            d["success"] = bool(kwargs.get("success", args[3] if len(args) > 3 else True))
        elif name == "depress":
            d["register"] = int(getattr(sc, "_current_register", -1))
        elif name == "_crm":
            d["register"] = int(args[2])
        elif name == "_merge_pair":
            d["src"], d["dst"] = int(args[0]), int(args[1])
        elif name in ("_free", "_recycle"):
            d["register"] = int(args[0])
        self.event(d)
        return out

    def _present(self, orig, sc, args, kwargs):
        cue = np.atleast_2d(args[0])[0] if args else None
        mask = np.atleast_2d(args[1])[0] if len(args) > 1 else None
        register = kwargs.get("register", args[2] if len(args) > 2 else None)
        learn = kwargs.get("learn", args[3] if len(args) > 3 else True)
        if self.ep is None or (self.ep.get("implicit") and self.ep.get("action") is not None and register is None):
            self.begin_episode(cue=self.probe.last_cue, implicit=True)
        out = orig(sc, *args, **kwargs)
        w, a, reg = out
        so = getattr(sc, "_search_out", None)
        samples = None
        if so is not None and so[1] is not None and len(so[1]):
            samples = np.asarray(so[1])[:, 0, :]
        m = OB.mouth(w[0, L], sc.codes)
        self.event({"ev": "read", "action": int(a), "register": int(reg), "learn": bool(learn),
                    "forced": register is not None, "accepted": bool(getattr(sc, "_accepted", True)),
                    "mouth": np.round(m, 4).tolist()})
        if self.ep is not None:
            self.ep["reads"] = self.ep.get("reads", 0) + 1
            if "action" not in self.ep:
                self.ep.update(action=int(a), register=int(reg), accepted=bool(getattr(sc, "_accepted", True)))
                self.ep["_read"] = (w[0].copy(), samples, cue, mask)
        self.last_read = w[0].copy()
        return out


# ---------------------------------------------------------------- the probe
class Probe:
    def __init__(self, run=None, stride=10, sink=None, pacer=None, auto_attach=True, heavy_every=8):
        self.run, self.stride, self.sink, self.pacer = run, int(stride), sink, pacer
        self.auto_attach, self.heavy_every = auto_attach, heavy_every
        self.tracks: list[Track] = []
        self.last_cue = None
        self.ctx_world = None
        self.active = None

    def emit(self, track, kind, payload):
        if self.sink is not None:
            self.sink(track, kind, payload)

    def attach(self, sc, world=None, label=None) -> Track:
        _wrap_scaffold_class(type(sc))
        sub = sc.sub
        if type(sub) in _PROBED:
            sub.__class__ = _PROBED[type(sub)]
        else:
            raise TypeError(f"no probe for substrate {type(sub).__name__}")
        label = label or f"{getattr(sc, '_lab_variant', type(sc).__name__)} seed {getattr(sc, '_lab_seed', '?')}"
        k = len(self.tracks)
        tr = Track(self, k, sc, world, label)
        if self.run is not None:
            tr.writer = self.run.track(label, tr.meta())
        sub._probe = tr
        self.tracks.append(tr)
        self.emit(tr, "track", tr.meta())
        tr.snapshot(reason="birth", force=True)
        return tr

    def rebind(self, tr: Track, sc):
        """The same organism continues in a new object (a restart): same track, same clock."""
        _wrap_scaffold_class(type(sc))
        sub = sc.sub
        if type(sub) in _PROBED:
            sub.__class__ = _PROBED[type(sub)]
        tr.sc = sc
        sub._probe = tr

    def detach_all(self):
        for tr in self.tracks:
            tr.close_implicit()
            sub = tr.sc.__dict__.get("sub")
            if sub is not None:
                sub.__dict__.pop("_probe", None)


# ---------------------------------------------------------------- class-level scaffold wrappers
_SCAFFOLD_METHODS = ("present", "find_or_assign_register", "after_trial", "reward", "depress", "_crm", "_merge_pair",
                     "_free", "_eg_undo", "_recycle")


def _wrap_scaffold_class(cls):
    if cls.__dict__.get("_lab_wrapped"):
        return
    for name in _SCAFFOLD_METHODS:
        orig = getattr(cls, name, None)
        if orig is None:
            continue

        def make(name, orig):
            @functools.wraps(orig)
            def f(self, *args, **kwargs):
                tr = track_of(self)
                if tr is None:
                    return orig(self, *args, **kwargs)
                return tr.call(name, orig, self, args, kwargs)
            return f
        setattr(cls, name, make(name, orig))
    cls._lab_wrapped = True


# ---------------------------------------------------------------- module-level protocol wrappers
_PROBE: Probe | None = None
_INSTALLED = False


def install(probe: Probe | None):
    """Make `probe` the process's probe and wrap the protocol functions (once per process)."""
    global _PROBE, _INSTALLED
    _PROBE = probe
    if _INSTALLED:
        return
    _INSTALLED = True

    o_make = T.make

    def make(seed, variant, world, tag=0):
        sc = o_make(seed, variant, world, tag)
        sc._lab_variant, sc._lab_seed, sc._lab_tag = variant, seed, tag
        if _PROBE is not None and _PROBE.auto_attach:
            _PROBE.attach(sc, world, f"{variant.replace('lv-resC-cal-L4-MV583-', '')} seed {seed}" + (f" tag {tag}" if tag else ""))
        return sc
    T.make = make

    o_present = world1.World1.present

    def w_present(self, cue, rng, n=1):
        if _PROBE is not None:
            _PROBE.last_cue = int(cue)
        return o_present(self, cue, rng, n)
    world1.World1.present = w_present

    o_revise = world1.World1.revise

    def w_revise(self, cue, new_action):
        out = o_revise(self, cue, new_action)
        if _PROBE is not None and _PROBE.active is not None:
            _PROBE.active.event({"ev": "revise", "cue": int(cue), "old": int(self.rule[cue]), "new": int(new_action)})
        return out
    world1.World1.revise = w_revise

    o_teach = GL.teach_one

    def teach_one(sc, teach, world, c, cue, mask, shuffled_rng=None):
        tr = track_of(sc)
        if tr is None:
            return o_teach(sc, teach, world, c, cue, mask, shuffled_rng)
        tr.begin_episode(cue=c, teach=teach + ("-shuffled" if shuffled_rng is not None else ""), world=world, mode="train")
        ok = o_teach(sc, teach, world, c, cue, mask, shuffled_rng)
        tr.end_episode(ok)
        return ok
    GL.teach_one = teach_one

    o_episode = T.episode

    def episode(sc, cue, cue_mask, reward_fn, supersede_budget=5):
        tr = track_of(sc)
        if tr is None or (tr.ep is not None and not tr.ep.get("implicit")):
            return o_episode(sc, cue, cue_mask, reward_fn, supersede_budget)
        tr.begin_episode(cue=_PROBE.last_cue if _PROBE else None, teach="supervised", mode="train")
        out = o_episode(sc, cue, cue_mask, reward_fn, supersede_budget)
        tr.end_episode(out[1] > 0.5)
        return out
    T.episode = episode

    def moded(fn, mode, world_arg=1):
        @functools.wraps(fn)
        def f(sc, *args, **kwargs):
            tr = track_of(sc)
            if tr is None:
                return fn(sc, *args, **kwargs)
            prev = _PROBE.ctx_world if _PROBE else None
            if _PROBE is not None and len(args) >= world_arg:
                _PROBE.ctx_world = args[world_arg - 1]
            tr.push_mode(mode)
            tr.event({"ev": "context", "mode": mode, "fn": fn.__name__,
                      "which": args[1] if (fn.__name__ == "evaluate" and len(args) > 1) else None})
            try:
                return fn(sc, *args, **kwargs)
            finally:
                tr.pop_mode()
                if _PROBE is not None:
                    _PROBE.ctx_world = prev
        return f
    T.evaluate = moded(T.evaluate, "eval")
    T.evaluate_chain = moded(T.evaluate_chain, "eval")
    T.observe = moded(T.observe, "observe")

    o_delay = GL.delay

    def delay(sc):
        tr = track_of(sc)
        if tr is not None:
            tr.close_implicit()
            tr.event({"ev": "delay", "steps": GL.DELAY_STEPS})
        return o_delay(sc)
    GL.delay = delay

    o_restart = GL.restart

    def restart(sc, seed_key):
        tr = track_of(sc)
        sc2 = o_restart(sc, seed_key)
        if tr is not None and _PROBE is not None:
            _PROBE.rebind(tr, sc2)
            tr.event({"ev": "restart", "key": list(np.atleast_1d(seed_key).tolist())})
            tr._frames(np.array([tr.t]), PHASE_ID["free"], MODE_ID.get(tr.mode, 0), sc2.sub.w[:1])
        return sc2
    GL.restart = restart
