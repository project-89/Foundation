import numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("pw", "power.py")
src = open("power.py").read().split("for s_seed, s_int in")[0]
ns = {}; exec(src, ns)
sim, TRUTH = ns["sim"], ns["TRUTH"]
for s_int in (0.0, 0.10):
    n_fit, n_conf = 8, 8
    cal = sim(TRUTH["T1 power b=0.24"], n_fit, n_conf, 0.22, s_int)
    hw_dev = np.quantile(np.abs(cal[:, 3]), 0.95); hw_fr = np.quantile(np.abs(cal[:, 4]), 0.95)
    print(f"95% lines, slope sd {s_int}: PI half-width dev {hw_dev:.3f}, fresh {hw_fr:.3f}")
    for name, tr in TRUTH.items():
        r = sim(tr, n_fit, n_conf, 0.22, s_int, reps=8000)
        curv_ok = np.abs(r[:, 2]) <= 2.365; dev_ok = np.abs(r[:, 3]) <= hw_dev; fr_ok = np.abs(r[:, 4]) <= hw_fr
        print(f"   {name:20s}: curvature {curv_ok.mean():.2f} dev {dev_ok.mean():.2f} fresh {fr_ok.mean():.2f} all {(curv_ok&dev_ok&fr_ok).mean():.2f}")
