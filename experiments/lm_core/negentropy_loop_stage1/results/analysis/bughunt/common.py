"""EXPLORATORY / POST-HOC bug-hunt helpers. Imports negloop READ-ONLY (no bytecode written).

Nothing here is part of the frozen stage-1 run. Diagnostics use VAL sets (T3: val and the
diagnostics-only val_heldout); the TEST split is touched only to check that a retrained model
reproduces the frozen per-seed number bit-for-bit (no choice is made on it).
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = os.path.dirname(os.path.abspath(__file__))
NEG = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if NEG not in sys.path:
    sys.path.insert(0, NEG)

import json  # noqa: E402
import pickle  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

from negloop.learners import ARMS  # noqa: E402
from negloop.metrics import info_summary, predictive_info_items  # noqa: E402
from negloop.sampling import predict_oscillator  # noqa: E402
from negloop.world import make_task  # noqa: E402

OUT = HERE
SEL = {  # selected hp in the frozen run (results/stage1_main/*.json)
    "T1": {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5},
    "T2": {"eta": 0.005, "lam": 0.0001, "n_hid": 6, "init_scale": 0.5},
    "T3": {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5},
}


def rng_val(task_seed: int = 0):
    """Identical to run_stage1.rng_val."""
    return np.random.default_rng(np.random.SeedSequence([int(task_seed), 5, 0]))


def rng_test(task_seed: int, learner_seed: int, which: int = 0):
    """Identical to run_stage1.rng_test."""
    return np.random.default_rng(np.random.SeedSequence([int(task_seed), 6, int(learner_seed), int(which)]))


_TASKS = {}


def task(name: str, seed: int = 0, cfg: dict | None = None):
    key = (name, seed, json.dumps(cfg or {}, sort_keys=True))
    if key not in _TASKS:
        c = {"n_train": 3000}
        c.update(cfg or {})
        _TASKS[key] = make_task(name, c, seed)
    return _TASKS[key]


def bits_params(params, n_vis, eset, prior, n_bins=16, rng=None, T=1.0, dt=0.02, proto=None):
    cue, mask, tg = eset
    rng = rng_val() if rng is None else rng
    probs = predict_oscillator(params, n_vis, cue, mask, n_bins, rng, T, dt, proto)
    s = info_summary(probs, tg, prior)
    return s, probs


def items(probs, eset, prior):
    return predictive_info_items(probs, eset[2], prior).mean(1)


def save(name, obj):
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        pickle.dump(obj, f)
    return path


def load(name):
    with open(os.path.join(OUT, name), "rb") as f:
        return pickle.load(f)


def dump_json(name, obj):
    def conv(o):
        if isinstance(o, dict):
            return {str(k): conv(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [conv(v) for v in o]
        if isinstance(o, np.ndarray):
            return conv(o.tolist())
        if isinstance(o, (np.floating,)):
            return float(o)
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, complex):
            return [o.real, o.imag]
        return o
    path = os.path.join(OUT, name)
    with open(path, "w") as f:
        json.dump(conv(obj), f, indent=1)
    return path


class Timer:
    def __init__(self):
        self.t0 = time.perf_counter()

    def __call__(self):
        return time.perf_counter() - self.t0
