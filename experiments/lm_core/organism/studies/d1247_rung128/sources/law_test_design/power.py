"""Worker scratch: closed-form Monte Carlo of the proposed program in SHIFT units (log2 P50), using variance components
measured on saved runs (shifts.out): path+snapshot sd per run grows with depth (0.12 at 16, 0.19-0.22 at 32, 0.26 at
64; assumed 0.30 at 96); seed sd about 0.20-0.25 (C64f total 0.33 at 64 incl. path); seed x depth slope sd unknown
(0 to 0.15 per octave; dev seeds cannot separate it from noise). No organism is run."""
import numpy as np
rng = np.random.default_rng(1)
X = {16: 0.0, 32: 1.0, 64: 2.0, 96: np.log2(6)}
SR = {16: 0.12, 32: 0.21, 64: 0.26, 96: 0.30}
TRUTH = {"T1 power b=0.24": {16: 0, 32: .24, 64: .48, 96: .24 * np.log2(6)},
         "T2 rise then flat": {16: 0, 32: .35, 64: .40, 96: .42},
         "T3 old fit b=0.44": {16: 0, 32: .44, 64: .88, 96: .44 * np.log2(6)},
         "T4 log b=0.21": {D: np.log2(1 + .21 * X[D]) for D in X},
         "T5 flat beyond 64": {16: 0, 32: .24, 64: .48, 96: .48}}
def sim(truth, n_fit, n_conf, s_seed, s_int, reps=20000, rungs=(16, 32, 64)):
    xs = np.array([X[D] for D in rungs]); xc = X[96]
    out = []
    for _ in range(reps):
        u = rng.normal(0, s_seed, n_fit); v = rng.normal(0, s_int, n_fit)
        S = np.array([[truth[D] + v[i] * X[D] / max(1, 1) * (1 if D > 16 else 0) * 1.0 + u[i] + rng.normal(0, SR[D])
                       for D in rungs] for i in range(n_fit)])
        xm = xs.mean()
        slopes = ((S - S.mean(1, keepdims=True)) * (xs - xm)).sum(1) / ((xs - xm) ** 2).sum()
        b = slopes.mean()
        pop = (S.mean(1) - b * xm).mean() + b * xc            # predicted population shift at 96
        # curvature contrast (3 rungs at x 0,1,2 only)
        curv = ((S[:, 0] - 2 * S[:, 1] + S[:, 2]) / 2) if len(rungs) == 3 else np.zeros(n_fit)
        tcurv = curv.mean() / (curv.std(ddof=1) / np.sqrt(n_fit))
        # dev confirmation: same seeds at 96, per-seed prediction with pooled slope
        dev_pred = S.mean(1) + b * (xc - xm)
        dev_obs = np.array([truth[96] + v[i] * 1.0 + u[i] + rng.normal(0, SR[96]) for i in range(n_fit)])
        # fresh confirmation: new seeds
        u2 = rng.normal(0, s_seed, n_conf); v2 = rng.normal(0, s_int, n_conf)
        fr_obs = (truth[96] + v2 + u2 + rng.normal(0, SR[96], n_conf)).mean()
        out.append((b, pop, tcurv, (dev_obs - dev_pred).mean(), fr_obs - pop, fr_obs))
    return np.array(out)
for s_seed, s_int in ((0.22, 0.0), (0.22, 0.10), (0.22, 0.15)):
    for n_fit, n_conf in ((8, 8), (12, 8)):
        cal = sim(TRUTH["T1 power b=0.24"], n_fit, n_conf, s_seed, s_int)
        hw_dev = np.quantile(np.abs(cal[:, 3]), 0.90); hw_fr = np.quantile(np.abs(cal[:, 4]), 0.90)
        print(f"seed sd {s_seed}, slope sd {s_int}, fit seeds {n_fit}, confirm seeds {n_conf}: se(beta) {cal[:,0].std():.3f}; "
              f"90% PI half-width at 96 (shift units): dev {hw_dev:.3f}, fresh {hw_fr:.3f}")
        for name, tr in TRUTH.items():
            r = sim(tr, n_fit, n_conf, s_seed, s_int, reps=8000)
            curv_ok = np.abs(r[:, 2]) <= 1.895   # two-sided t at 90%, 7 dof approx
            dev_ok = np.abs(r[:, 3]) <= hw_dev; fr_ok = np.abs(r[:, 4]) <= hw_fr
            allok = curv_ok & dev_ok & fr_ok
            print(f"   truth {name:20s}: mean beta-hat {r[:,0].mean():.3f}; P(curvature line holds) {curv_ok.mean():.2f}; "
                  f"P(dev holds) {dev_ok.mean():.2f}; P(fresh holds) {fr_ok.mean():.2f}; P(all three) {allok.mean():.2f}")
