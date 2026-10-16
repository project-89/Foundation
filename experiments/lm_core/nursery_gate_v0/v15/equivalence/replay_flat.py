#!/usr/bin/env python3
"""Replay recorded legacy steps (record_legacy.py) through a flat learner class and compare EXACTLY.

For every snapshot: the flat learner gets the legacy learner's pre-call state and a deep copy of the pre-call organism
(same RNG state), runs the same call, and must reproduce the legacy return value, organism (C, T, rng state) and every
learner state field. IGNORE lists fields that a deliberate fix is allowed to change.
argv: FLAT_SPEC (module:Class) SNAPDIR [--ignore k1,k2] [--max N] [--kinds episode,sleep,respond] [--stop-first]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, copy, glob, gzip, importlib, json, pickle, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V15 = os.path.dirname(HERE)
sys.path.insert(0, V15)
sys.path.insert(0, os.path.join(os.path.dirname(V15), "v09"))


def diff(a, b, path="", out=None, limit=12):
    out = [] if out is None else out
    if len(out) >= limit:
        return out
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        a2, b2 = np.asarray(a), np.asarray(b)
        if a2.shape != b2.shape or not np.array_equal(a2, b2, equal_nan=a2.dtype.kind in "fc"):
            mx = float(np.max(np.abs(a2 - b2))) if a2.shape == b2.shape and a2.dtype.kind in "fcib" else None
            out.append(f"{path}: arrays differ (shape {a2.shape} vs {b2.shape}, max|d| {mx})")
        return out
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(a) | set(b):
            if k not in a or k not in b:
                out.append(f"{path}.{k}: present in {'legacy' if k in a else 'flat'} only")
            else:
                diff(a[k], b[k], f"{path}.{k}", out, limit)
        return out
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        if len(a) != len(b):
            out.append(f"{path}: length {len(a)} vs {len(b)}")
            return out
        for i, (x, y) in enumerate(zip(a, b)):
            diff(x, y, f"{path}[{i}]", out, limit)
        return out
    if isinstance(a, set) and isinstance(b, set):
        if a != b:
            out.append(f"{path}: sets differ {sorted(a ^ b)[:6]}")
        return out
    if isinstance(a, np.random.Generator) and isinstance(b, np.random.Generator):
        if a.bit_generator.state != b.bit_generator.state:
            out.append(f"{path}: rng state differs")
        return out
    if isinstance(a, float) and isinstance(b, float) and np.isnan(a) and np.isnan(b):
        return out
    try:
        same = a == b
        if isinstance(same, np.ndarray):
            same = bool(same.all())
        if not same:
            out.append(f"{path}: {a!r:.80} vs {b!r:.80}")
    except Exception:
        if repr(a) != repr(b):
            out.append(f"{path}: {type(a).__name__} differs")
    return out


def org_state(org):
    d = {"C": org.C, "T": org.T, "rng": org.rng}
    for k in ("t_cap", "t_scope"):
        d[k] = getattr(org, k, None)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("flat")
    ap.add_argument("snapdir")
    ap.add_argument("--ignore", default="")
    ap.add_argument("--max", type=int, default=0)
    ap.add_argument("--kinds", default="episode,sleep,respond")
    ap.add_argument("--stop-first", action="store_true")
    ap.add_argument("--cover", default="", help="write executed line numbers of the flat learner's file here (JSON)")
    a = ap.parse_args()
    mod, cname = a.flat.split(":")
    Flat = getattr(importlib.import_module(mod), cname)
    hits = set()
    if a.cover:
        target = os.path.abspath(sys.modules[mod].__file__)

        def local(frame, event, arg):
            if event == "line":
                hits.add(frame.f_lineno)
            return local

        def glob_tr(frame, event, arg):
            if frame.f_code.co_filename == target:
                hits.add(frame.f_lineno)
                return local
            return None
        sys.settrace(glob_tr)
    ignore = set(x for x in a.ignore.split(",") if x)
    files = sorted(f for f in glob.glob(os.path.join(a.snapdir, "*.pkl.gz")) if os.path.basename(f).split("_")[0] in a.kinds.split(","))
    if a.max:
        files = files[:a.max]
    t0 = time.time()
    n_ok = n_bad = 0
    bad = []
    for f in files:
        with gzip.open(f, "rb") as fh:
            snap = pickle.load(fh)
        pre, post = snap["pre"], snap["post"]
        lr = Flat.__new__(Flat)
        lr.__dict__.update(copy.deepcopy(pre["lr"]))
        lr._org_ref = None
        org = copy.deepcopy(pre["org"])
        args = copy.deepcopy(pre["args"])
        if pre["kind"] == "episode":
            table = args[4]
            args[4] = lambda act, t=table: bool(t[act])
        ret = getattr(lr, pre["kind"])(org, *args, **pre["kw"])
        d = []
        diff(post["ret"], ret, "ret", d)
        diff(org_state(post["org"]), org_state(org), "org", d)
        st = {k: v for k, v in lr.__dict__.items() if k not in ("_org_ref",)}
        legacy = {k: v for k, v in post["lr"].items() if k not in ("_org_ref",)}
        for k in ignore:
            st.pop(k, None); legacy.pop(k, None)
        diff(legacy, st, "lr", d)
        if d:
            n_bad += 1
            bad.append({"file": os.path.basename(f), "diffs": d})
            print(json.dumps({"MISMATCH": os.path.basename(f), "diffs": d[:6]}), flush=True)
            if a.stop_first:
                break
        else:
            n_ok += 1
    if a.cover:
        sys.settrace(None)
        old = set(json.load(open(a.cover))) if os.path.exists(a.cover) else set()
        json.dump(sorted(old | hits), open(a.cover, "w"))
    print(json.dumps({"flat": a.flat, "snapdir": os.path.basename(a.snapdir.rstrip('/')), "steps": n_ok + n_bad,
                      "exact": n_ok, "mismatch": n_bad, "secs": round(time.time() - t0, 1)}), flush=True)
    sys.exit(1 if n_bad else 0)


if __name__ == "__main__":
    main()
