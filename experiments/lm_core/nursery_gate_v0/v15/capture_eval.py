"""d158 capture: U3's training, unchanged (CaptureU3 is NurseryV015U3 under another name), with every DISTINCT state the
bandit (R5 revision) and pressure suites evaluate saved to disk, so read variants can be probed offline on exactly the
states those suites score. d156 (paired read twin): the fully physical read matches or beats U3's routed read on
capacity, similar14, G1 and G2 but loses revision (R5 0/4 vs 3/4) and pressure retention (maint 0.523 vs 0.694).

Importing this module (run_v014_dev.load_class does, for the class spec capture_eval:CaptureU3) wraps, for this process
only:
  gate_w1.evaluate     every in-process evaluation (bandit: every stage; pressure: A_pre, A_after_A, memory reset)
  suites_v014._step    pressure's fresh-process evaluations (mode 'eval'): the state handed to the step, whose world the
                       step rebuilds from (seed, n_a, n_b)
Neither wrapper draws from any random stream, so the suite's results are U3's. A state is saved once per fingerprint
(couplings C, slow store T, rule organ T_rule, the world's rule, learner clock and sleep epoch), with every (set, key)
evaluated on it and the calling lines. Output: v09/artifacts/v015_states/eval_capture/<suite>_<seed>/s<k>.pkl
({org, lr, world} bytes) and index.json. Environment D158_CAPTURE=0 disables the wrappers (offline probes)."""
import hashlib
import json
import os
import pickle
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from learner_v015 import NurseryV015U3  # noqa: E402
import substrate_arms as SA  # noqa: E402

V09 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v09")
OUT = os.path.join(V09, "artifacts", "v015_states", "eval_capture")
KEYS = {"A": [0, 100, 101, 102, 103], "B": [1, 200, 201, 202, 203]}
_STATE = {}


class CaptureU3(NurseryV015U3):
    """NurseryV015U3, unchanged; the class name routes the job through this module's capture wrappers."""


class CaptureCLS(SA.OnlineSlowStore2TReplayU3):
    """d162: the CLS arm's training (OnlineSlowStore2TReplayU3, d151; d161 = the same training with the drive read),
    unchanged, captured to eval_capture/cls_<suite>_<seed>."""
    CAPTURE_PREFIX = "cls_"


class CaptureU3L(NurseryV015U3):
    """d166: U3 with the L1 law's f from Lean (learner_v015.F_SITE = 11/16, MaskOverlap.lean), captured to
    eval_capture/lean_<suite>_<seed>. Refuses to capture under any other f.

    Also records, for every consolidated memory, the PHYSICAL key it came from: the released (or demoted) register's
    sensory -> register coupling rows at that moment, and the register's n_acc then (index_keys_phys[k] = (rows,
    n_acc)), so the store's index can be read through the register's own couplings rather than the example centroid
    (d167: record centroids match fresh observations about 0.035 above physical keys). Bookkeeping only: no random
    draws, no state the learner reads, so training is U3's."""
    CAPTURE_PREFIX = "lean_"

    def _keep_index_keys(self, before, K, n0):
        new = set(getattr(self, 'consol', {}) or {}) - before
        if new:
            self.index_keys_phys = getattr(self, 'index_keys_phys', {})
            for k in new:
                self.index_keys_phys[k] = (K, n0)

    def _release__V014r(self, org, regs, v, ex, t):
        before = set(getattr(self, 'consol', {}) or {})
        K, n0 = np.array(org.C[np.ix_(regs[int(v)], np.arange(16))], copy=True), int(self.n_acc[int(v)])
        NurseryV015U3._release__V014r(self, org, regs, v, ex, t)
        self._keep_index_keys(before, K, n0)

    def _demote(self, org, w):
        before = set(getattr(self, 'consol', {}) or {})
        regs = self._regs(org)
        K, n0 = np.array(org.C[np.ix_(regs[int(w)], np.arange(16))], copy=True), int(self.n_acc[int(w)])
        NurseryV015U3._demote(self, org, w)
        self._keep_index_keys(before, K, n0)


_CAPTURED = (CaptureU3, CaptureCLS, CaptureU3L)


def _ctx():
    f = sys._getframe(2)
    while f is not None:
        if f.f_code.co_name == "run_job" and "suite" in f.f_locals and "seed" in f.f_locals:
            return str(f.f_locals["suite"]), int(f.f_locals["seed"])
        f = f.f_back
    return "unknown", -1


def _callers(depth=4):
    out, f = [], sys._getframe(3)
    while f is not None and len(out) < depth:
        out.append(f"{os.path.basename(f.f_code.co_filename)}:{f.f_code.co_name}:{f.f_lineno}")
        f = f.f_back
    return out


def _fp(org, lr, world):
    h = hashlib.md5()
    for a in (org.C, org.T, getattr(lr, "T_rule", None)):
        if a is not None:
            h.update(np.ascontiguousarray(a).tobytes())
    h.update(repr(sorted(world.rule.items())).encode())
    h.update(repr((int(getattr(lr, "clock", 0) or 0), int(getattr(lr, "_sleep_epoch", 0) or 0))).encode())
    return h.hexdigest()


def _save(org, lr, world, which, key, how):
    suite, seed = _ctx()
    if isinstance(lr, CaptureU3L):
        import learner_v015 as _LV
        assert abs(_LV.F_SITE - 11.0 / 16.0) < 1e-12, "CaptureU3L needs learner_v015.F_SITE = 11/16"
    d = os.path.join(OUT, f"{getattr(lr, 'CAPTURE_PREFIX', '')}{suite}_{seed}")
    os.makedirs(d, exist_ok=True)
    st = _STATE.setdefault(d, {"seq": {}, "index": []})
    fp = _fp(org, lr, world)
    if fp not in st["seq"]:
        k = len(st["index"])
        st["seq"][fp] = k
        blob = {"org": org.checkpoint_bytes(), "lr": pickle.dumps(lr, protocol=5), "world": pickle.dumps(world, protocol=5),
                "suite": suite, "seed": seed, "fp": fp}
        tmp = os.path.join(d, f"s{k}.pkl.tmp")
        with open(tmp, "wb") as fh:
            pickle.dump(blob, fh, protocol=5)
        os.replace(tmp, os.path.join(d, f"s{k}.pkl"))
        st["index"].append({"k": k, "fp": fp, "how": how, "callers": _callers(), "evals": [],
                            "rule": {str(c): int(a) for c, a in sorted(world.rule.items())}})
    st["index"][st["seq"][fp]]["evals"].append([which, int(key)])
    tmp = os.path.join(d, "index.json.tmp")
    with open(tmp, "w") as fh:
        json.dump(st["index"], fh, indent=1)
    os.replace(tmp, os.path.join(d, "index.json"))


def _install():
    if os.environ.get("D158_CAPTURE", "1") != "1":          # probes that only unpickle captured learners set "0"
        return
    gw = sys.modules.get("gate_w1")
    if gw is None:
        import gate_w1 as gw  # noqa: F401
    if getattr(gw.evaluate, "_d158", False):
        return
    orig_eval = gw.evaluate

    def evaluate(learner, org, world, which, key=0):
        if isinstance(learner, _CAPTURED) and org is not None:
            _save(org, learner, world, which, key, "eval")
        return orig_eval(learner, org, world, which, key)
    evaluate._d158 = True
    gw.evaluate = evaluate

    import suites_v014 as S14
    from world1 import make_bandit_world
    orig_step = S14._step

    def _step(mode, org, lr, seed, per_cue, **world_kw):
        if mode == "eval" and isinstance(lr, _CAPTURED):
            world = make_bandit_world(seed, n_a=int(world_kw.get("n_a", 6)), n_b=int(world_kw.get("n_b", 6)))
            for which in world_kw.get("sets", ["A", "B"]):
                for k in KEYS[which]:
                    _save(org, lr, world, which, k, "step")
        return orig_step(mode, org, lr, seed, per_cue, **world_kw)
    S14._step = _step


_install()
