#!/usr/bin/env python3
"""EP-taught lattice (theory scratch, 2026-09-29; creditless).
QUESTION (before running): can plasticity driven by an EXTERNAL teacher (equilibrium propagation, the organisms' channel)
build and hold a structure the agreement-only CLR lets die, and does that structure persist (memory) or dissolve
(dissipative) when the teacher stops?
Lattice L x L, open boundaries. Couplings C_e = k_e exp(i psi_e): H = -sum_e k_e cos(dtheta_e - psi_e),
dtheta_e = theta_src - theta_dst. Overdamped Langevin at T_NOISE.
Target: a single vortex phi*(x,y) = atan2(y - yc, x - xc) (centre between sites).
Teacher (EP): each learning episode = free settle S steps (record <cos d>, <sin d>), then nudged settle S steps with
beta sin(phi*_i - theta_i) on a fixed random 25% of sites; a_e = k cos psi, b_e = k sin psi get
  a += eta_ep (<cos d>_nudged - <cos d>_free)/beta,  b += eta_ep (<sin d>_nudged - <sin d>_free)/beta.
CLR (agreement) on the magnitude k with alignment cos(d - psi), phase psi unchanged, every step.
Arms:
  clr_only        start AT the vortex (theta = phi*), k = k*, psi = 0 (no stored pattern), CLR on, no teacher
  ep              start random, k = 1, psi = 0; teacher on for N_ON episodes, then off for N_OFF (free + CLR only)
  ep_forget       as ep, and psi decays toward 0 at rate LAM every step (forgetting)
Measures: fidelity |mean e^{i(theta - phi*)}|, vortex count (plaquette windings), winding at the centre plaquette,
capital sum k cos(d - psi) - sum U(k), teacher power beta sum sin(phi* - theta) * dtheta/dt over nudged steps."""
import json, os
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad

L, R = 16, 6.92
ETA = float(os.environ.get("ETA", "0.5")); ETA_EP = float(os.environ.get("ETA_EP", "0.05"))
BETA = float(os.environ.get('BETA', '0.5')); T_NOISE, DT, S = 0.05, 0.05, 100
FRAC = float(os.environ.get('FRAC', '0.25'))
N_ON, N_OFF = int(os.environ.get("N_ON", "150")), int(os.environ.get("N_OFF", "150"))
LAM = float(os.environ.get("LAM", "0.002"))
R0 = lambda k: i1e(k) / i0e(k)
idx = lambda x, y: x * L + y
E = [(idx(x, y), idx(x + 1, y)) for x in range(L - 1) for y in range(L)] + [(idx(x, y), idx(x, y + 1)) for x in range(L) for y in range(L - 1)]
SRC, DST = np.array([e[0] for e in E]), np.array([e[1] for e in E])
xs, ys = np.divmod(np.arange(L * L), L)
PHI = np.arctan2(ys - (L - 1) / 2, xs - (L - 1) / 2)
PSI_STAR = (PHI[SRC] - PHI[DST] + np.pi) % (2 * np.pi) - np.pi   # the vortex's own bond offsets
_U = {}
def U(k):
    kk = round(float(k), 3)
    if kk not in _U:
        _U[kk] = quad(lambda s: 2 * s / (R * R0(s)), 1.0, max(kk, 1e-6))[0]
    return _U[kk]


def wrap(a): return (a + np.pi) % (2 * np.pi) - np.pi


def vortex_count(th):
    t = th.reshape(L, L)
    a = wrap(t[1:, :-1] - t[:-1, :-1]); b = wrap(t[1:, 1:] - t[1:, :-1]); c = wrap(t[:-1, 1:] - t[1:, 1:]); d = wrap(t[:-1, :-1] - t[:-1, 1:])
    w = np.round((a + b + c + d) / (2 * np.pi))
    ci = (L - 1) // 2
    return int(np.sum(np.abs(w))), int(w[ci, ci])


def step_dyn(th, k, psi, rng, nudge_mask=None):
    d = th[SRC] - th[DST]
    s = k * np.sin(d - psi)
    vel = np.zeros(L * L)
    np.add.at(vel, SRC, -s); np.add.at(vel, DST, s)
    pw = 0.0
    if nudge_mask is not None:
        push = BETA * np.sin(PHI - th) * nudge_mask
        vel = vel + push
        pw = float(np.sum(push * vel))
    th = th + DT * vel + np.sqrt(2 * T_NOISE * DT) * rng.standard_normal(L * L)
    k = np.maximum(k + DT * ETA * (R0(k) * np.cos(d - psi) - 2 * k / R), 0.0)
    return th, k, d, pw


def run(arm, seed=0):
    rng = np.random.default_rng([3131, seed])
    mask = (rng.random(L * L) < FRAC).astype(float)
    if arm == "clr_only":
        th = PHI.copy(); k = np.full(len(E), 2.7); psi = np.zeros(len(E))
    else:
        th = rng.uniform(-np.pi, np.pi, L * L); k = np.ones(len(E)); psi = np.zeros(len(E))
    log = []
    for ep in range(N_ON + N_OFF):
        teach = ep < N_ON and arm != "clr_only"
        cf = np.zeros(len(E)); sf = np.zeros(len(E))
        for _ in range(S):                                       # free phase
            th, k, d, _ = step_dyn(th, k, psi, rng)
            cf += np.cos(d); sf += np.sin(d)
            if arm == "ep_forget":
                psi = psi * (1 - LAM)
        power = 0.0
        if teach:
            cn = np.zeros(len(E)); sn = np.zeros(len(E))
            for _ in range(S):                                   # nudged phase
                th, k, d, pw = step_dyn(th, k, psi, rng, mask)
                cn += np.cos(d); sn += np.sin(d); power += pw
                if arm == "ep_forget":
                    psi = psi * (1 - LAM)
            a, b = k * np.cos(psi), k * np.sin(psi)
            a += ETA_EP * (cn - cf) / S / BETA; b += ETA_EP * (sn - sf) / S / BETA
            k, psi = np.hypot(a, b), np.arctan2(b, a)
        if ep % 10 == 0 or ep == N_ON - 1 or ep == N_ON + N_OFF - 1:
            nv, wc = vortex_count(th)
            d = th[SRC] - th[DST]
            log.append({"episode": ep, "teaching": teach, "fidelity": round(float(np.abs(np.mean(np.exp(1j * (th - PHI))))), 3),
                        "vortices": nv, "centre_winding": wc, "mean_k": round(float(k.mean()), 3),
                        "psi_rms": round(float(np.sqrt(np.mean(psi ** 2))), 3),
                        "psi_match": round(float(np.mean(np.cos(psi - PSI_STAR))), 3),
                        "capital": round(float(np.sum(k * np.cos(d - psi)) - sum(U(x) for x in k)), 1),
                        "teacher_power": round(power / S, 3)})
    np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"final_{arm}.npz"), th=th, k=k, psi=psi)
    return log


def psi_flux(psi):
    """Gauge-invariant stored flux: circulation of the learned offsets around each plaquette, in units of 2 pi."""
    P = {e: i for i, e in enumerate(E)}
    out = np.zeros((L - 1, L - 1))
    for x in range(L - 1):
        for y in range(L - 1):
            a, b, c, dd = idx(x, y), idx(x + 1, y), idx(x + 1, y + 1), idx(x, y + 1)
            # bond (s, d) carries offset psi for d(theta) = theta_s - theta_d; circulation a->b->c->d->a
            circ = -psi[P[(a, b)]] - psi[P[(b, c)]] + psi[P[(dd, c)]] + psi[P[(a, dd)]]
            out[x, y] = circ / (2 * np.pi)
    return out


if __name__ == "__main__":
    out = {}
    for arm in os.environ.get("ARMS", "clr_only,ep,ep_forget").split(","):
        log = run(arm); out[arm] = log
        on = [r for r in log if r["teaching"]] or log[:1]; off = [r for r in log if not r["teaching"]]
        f = lambda r: {k: r[k] for k in ("episode", "fidelity", "vortices", "centre_winding", "mean_k", "psi_rms", "psi_match", "capital", "teacher_power")}
        print(f"{arm}\n  start : {f(log[0])}\n  on-end: {f(on[-1])}\n  off-mid: {f(off[len(off)//2])}\n  off-end: {f(off[-1])}", flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("OUT", "ep_lattice.json")), "w"), indent=1)
