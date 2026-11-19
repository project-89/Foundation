"""My own check of the rate-law worker's claim on the stored kink runs of 11.287 (post hoc; statics + stored records).
The plain rule K' = eta (R0(K) c - 2K/r): a bond rests where U'(K) = 2K/(r R0(K)) equals its alignment c, and moving
the couplings costs power sum K'^2 / (eta R0(K)). Prediction with nothing fitted: drag coefficient kappa / eta with
kappa = sum (dK/dX)^2 / R0(K) over the rest kink; a kink of inertia S_theta kicked to v0 stops after S_theta v0 eta / kappa."""
import glob, json, os, sys
import numpy as np
from scipy.linalg import solve_banded
sys.path.insert(0, "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d1277_form2d")
import form2d
R, H = 6.0, 0.05
Kb = form2d.k_uniform(R)
KG = np.linspace(1e-6, 8.0, 400001)
UP = 2 * KG / (R * form2d.R0_cf(KG))                     # U'(K), rising from 4/r
def Keq(c):  return np.interp(c, UP, KG, left=0.0)
def dKeq(c): return (Keq(c + 1e-6) - Keq(c - 1e-6)) / 2e-6
def rest(n_half, centre):
    x = np.arange(-n_half, n_half + 1.0) if centre == "site" else np.arange(-n_half, n_half) + 0.5
    th = 4 * np.arctan(np.exp(x * np.sqrt(H / Kb))); th[0], th[-1] = 0.0, 2 * np.pi
    for _ in range(3000):
        D = np.diff(th); c = np.cos(D); K = Keq(c)
        dU, d2U = K * np.sin(D), K * c - np.sin(D) ** 2 * dKeq(c)
        g = -(dU[1:] - dU[:-1]) + H * np.sin(th[1:-1])
        ab = np.zeros((3, len(g))); ab[1] = d2U[1:] + d2U[:-1] + H * np.cos(th[1:-1]); ab[0, 1:] = -d2U[1:-1]; ab[2, :-1] = -d2U[1:-1]
        st = solve_banded((1, 1), ab, -g); big = np.abs(st).max()
        th[1:-1] += st * min(1.0, 0.2 / big); th = 0.5 * (th + (2 * np.pi - th[::-1]))
        if big < 1e-13: break
    return th
ts, tb = rest(400, "site"), rest(400, "bond")
th = np.empty(len(ts) + len(tb)); th[0::2], th[1::2] = ts, tb
kap = np.full_like(th, Kb); kap[1:-1] = Keq(np.cos(th[2:] - th[:-2]))
def d4(f):
    o = np.zeros_like(f); o[3:-3] = (27 * (f[4:-2] - f[2:-4]) - (f[6:] - f[:-6])) / 24.0; return o
dth, dk = d4(th), d4(kap)
S_th = float((dth ** 2)[0::2].sum())
kappa = float((dk ** 2 / form2d.R0(kap))[0::2].sum())
S_K = float((dk ** 2)[0::2].sum())
print(f"plain rule, r 6, h 0.05: K_b {Kb:.4f}; rest kink: steepest bond {np.max(th[2:] - th[:-2]):.4f}, width 2/steepest {2 / np.max(th[2:] - th[:-2]):.2f}, K at the centre {kap.min():.4f}")
print(f"  S_theta {S_th:.5f}; S_K {S_K:.6f}; kappa = sum (dK/dX)^2 / R0 {kappa:.6f}")
for f in sorted(glob.glob("/Users/parzival/workspace/foundation-runs/d1281/kink/*.json")):
    j = json.load(open(f))
    if j.get("arm") != "rule" or abs(j["h"] - H) > 1e-9: continue
    rec = j["records"]; t = np.array([q["t"] for q in rec]); x = np.array([q["x"] for q in rec])
    E = np.array([q["kin"] + q["bond"] + q["pin"] + q["kin_K"] for q in rec])
    v = np.gradient(x, t)
    m = (t >= 25) & (v > 0.05)
    geta = float(np.sum(-np.diff(E[m])) / np.sum(0.5 * (v[m][1:] ** 2 + v[m][:-1] ** 2) * np.diff(t[m]))) * j["par"] if m.sum() > 3 else float("nan")
    print(f"  eta {j['par']:g} v0 {j['v0']}: distance {j['distance']:.1f} (predicted to stop after {S_th * j['v0'] * j['par'] / kappa:.1f}); "
          f"power lost over speed squared, times eta: {geta:.5f} (kappa {kappa:.5f}); speed at the end {j['speed_last']:.3f}")
