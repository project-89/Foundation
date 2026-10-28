import copy, pickle, sys, time, json
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import kernels as K
from kernels import D
reps = 7
MIX = {"race": 0.291, "recall": 0.288 * 0.7, "recall+mm": 0.288 * 0.3, "ep": 0.312, "gap": 0.036, "tune": 0.072}
def kind(key):
    sfh, mfh, hfs, frozen, ff, plastic, hold, mm, rec = key
    if plastic: return "tune"
    if frozen: return "ep"
    if not hfs: return "gap"
    if not sfh: return "race"
    return "recall+mm" if mm else "recall"
results = {}
for path in sys.argv[1:]:
    data = pickle.load(open(path, "rb")); names = data["names"]
    kern = {"ref": lambda d: K.steps_orig(*[d[n] for n in names]),
            "exact": lambda d: D._steps(*[d[n] for n in names], *K.extra_args(d)),
            "fast": lambda d: D._steps_fast(*[d[n] for n in names], *K.extra_args(d))}
    per = {}
    for key, calls in data["calls"].items():
        a = calls[0]
        d0 = dict(zip(names, a))
        n = d0["noise"].shape[0]
        units, bank = d0["state"].shape[1], d0["bank_state"].shape[1]
        for kname, f in kern.items():
            best = 1e9
            for _ in range(reps):
                dd = dict(zip(names, copy.deepcopy(a)))
                t = time.perf_counter(); f(dd); best = min(best, time.perf_counter() - t)
            per.setdefault(kind(key), {}).setdefault(kname, []).append(1e6 * best / n)
    r = np.random.default_rng(0)
    t = time.perf_counter()
    for _ in range(20): r.standard_normal((200, 2, 1, units)); r.standard_normal((200, 2, 1, bank))
    noise = 1e6 * (time.perf_counter() - t) / (20 * 200)
    row = {k: {kn: float(np.mean(v)) for kn, v in kv.items()} for k, kv in per.items()}
    w = {kn: sum(MIX[k] * row[k][kn] for k in MIX) for kn in ("ref", "exact", "fast")}
    label = path.rsplit("/", 1)[1].replace("calls_", "").replace(".pkl", "")
    results[label] = {"units": units, "bank": bank, "per_kind": row, "weighted": w, "noise_us_per_step": noise}
    print(f"{label:9s} units {units:4d} bank {bank:5d} | weighted kernel us/step ref {w['ref']:6.1f} exact {w['exact']:6.1f} "
          f"fast {w['fast']:6.1f} | exact x{w['ref']/w['exact']:.2f} fast x{w['ref']/w['fast']:.2f} (fast/exact x{w['exact']/w['fast']:.2f}) | noise {noise:5.1f} us/step", flush=True)
    for k in MIX:
        v = row[k]
        print(f"      {k:10s} ref {v['ref']:6.1f}  exact {v['exact']:6.1f}  fast {v['fast']:6.1f}")
json.dump(results, open(__file__.rsplit("/", 1)[0] + "/sweep_results.json", "w"), indent=1)
