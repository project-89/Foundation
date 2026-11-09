"""THE MOUTH'S RESPONSE gamma (FillerLoop's one unmeasured input; post hoc, development, no line). Named run_probe.py
so the drivers count it as a worker.

On a pickled organism, the evaluation's normal pass (run_probe.evaluate_copy's presentations and streams) for the first
N trials. At each TARGET recall, from the state after the race, the recall window (recall - record steps, then the
recorded end) is replayed on deep copies of the substrate with the same noise (deep copies of the recall's rng):
  x = 0 (as built), and a push of size x along a wrong action b's unit code c_b, through the nudge
  (drive = (nudge / W) exp(i phi_b) on every mouth unit, so c_b^H drive = nudge / sqrt(W) = x).
Per replay, means over the recorded samples of:
  z_b = c_b^H m (the mouth's complex overlap with b), f_b = c_b^H (C[mouth, fillers] w_fillers) (the fillers' push
  along b; fillers = every hidden unit outside the winner register), the winner's push along the read action a,
  the mouth units' mean amplitude, the winner's power P.
Per (recall, b, x): dz = z_b(x) - z_b(0), df = f_b(x) - f_b(0);
  gamma = |dz| / |x + df|   (the mouth's response to the total push along b)
  g     = |df| / |x + df|   (the loop's gain: the fillers' share of the total push change; linear loop: df = g (x + df))
  rho   = |df| / |dz|       (the fillers' return per unit overlap; FillerLoop: rho <= sum_k beta_k^2 / J)
with beta_k = |c_b^H A_k| (unit k's answer column, fillers only), J = 8 (P - LIT) - 1/20 (lateral strength 4, LIT the
lit power), and the phase model's estimate gamma_pm = r_m sqrt(W) / (2 |winner push along a|).
The original substrate is untouched; the recall then runs as built, so the evaluation goes on as built.
usage: run_probe.py SNAP PKL OUT.json SEED K DEPTH [N] [XS]   (N 48; XS "0.1,0.2,0.4")"""
import copy
import json
import os
import pickle
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP, PKL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SEED, K, DEPTH = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
N = int(sys.argv[7]) if len(sys.argv) > 7 else 48
XS = [float(v) for v in (sys.argv[8] if len(sys.argv) > 8 else "0.1,0.2,0.4").split(",")]
sys.path = [os.path.join(SNAP, "d1213_law")] + [p for p in sys.path[1:] if os.path.abspath(p or ".") != HERE]
import run_probe as rp  # noqa: E402

assert os.path.dirname(os.path.abspath(rp.__file__)) == os.path.join(SNAP, "d1213_law"), rp.__file__
hw = rp.hw
t0 = time.time()
world, fillers = hw.make_history_world(SEED, K, DEPTH, 2, width=64)
contexts, targets = list(range(K)), list(range(K, K + 2))
combos = [(c, t) for c in contexts for t in targets]
ev = pickle.load(open(PKL, "rb"))
body = ev.body
first, R = body.first_hidden, body.registers
per = (body.n_units - first) // R
mouth = np.asarray(ev._mouth_units)
W = len(mouth)
phases = np.asarray(ev.action_codes, float)
codes = np.exp(1j * phases) / np.sqrt(W)                     # unit-normalized action codes, (n_actions, W)
LIT = float(ev.substrate.lit_threshold)
A_all = body.C[np.ix_(mouth, np.arange(first, body.n_units))]  # the answers, (W, hidden units)
orig = ev._clamped_window
flag = {"on": False}
recs = []


def means(samples, win):
    s = np.asarray(samples).reshape(-1, body.n_units)
    m = s[:, mouth]
    h = s[:, first:]
    wu = np.arange(win * per, (win + 1) * per)
    fill = np.ones(h.shape[1], bool)
    fill[wu] = False
    z = m @ codes.conj().T                                     # (samples, actions)
    f = (h[:, fill] @ A_all[:, fill].T) @ codes.conj().T       # the fillers' push along each action
    pw = (h[:, wu] @ A_all[:, wu].T) @ codes.conj().T          # the winner's push along each action
    P = (np.abs(h[:, wu]) ** 2).sum(axis=1)
    return z.mean(axis=0), f.mean(axis=0), pw.mean(axis=0), float(np.abs(m).mean()), float(P.mean())


def replay(cue, mask, rng, quench, b, x):
    sub = copy.deepcopy(ev.substrate)
    r = copy.deepcopy(rng)
    t = ev.timing
    tgt = None if x == 0 else phases[b]
    nudge = 0.0 if x == 0 else x * np.sqrt(W)
    sub.run(t.recall - t.record, cue, mask, tgt, nudge, excitability_offset=quench, rng=r)
    return sub.run(t.record, cue, mask, tgt, nudge, excitability_offset=quench, rng=r, record_every=t.record_every)


def traced(cue, mask, target=None, nudge=0.0, rng=None):
    if not flag["on"] or target is not None:
        return orig(cue, mask, target, nudge, rng)
    quench = ev.search_quench.copy()
    s0 = np.asarray(ev.substrate.state).reshape(-1, body.n_units)
    pw0 = (np.abs(s0[:, first:]) ** 2).reshape(len(s0), R, per).sum(axis=2).mean(axis=0)
    win = int(np.argmax(pw0))
    base = means(replay(cue, mask, rng, quench, 0, 0.0), win)
    z0, f0, p0, rm, P = base
    a = int(np.argmax(np.abs(z0)))
    J = 8.0 * (P - LIT) - 0.05
    fill = np.ones(A_all.shape[1], bool)
    fill[np.arange(win * per, (win + 1) * per)] = False
    beta2 = (np.abs(codes.conj() @ A_all[:, fill]) ** 2).sum(axis=1)  # sum_k beta_k^2 per action, fillers only
    rec = {"win": win, "a": a, "P": P, "J": J, "r_m": rm, "push_a": float(abs(p0[a])), "z0": [float(abs(v)) for v in z0],
           "f0": [float(abs(v)) for v in f0], "beta2": beta2.tolist(), "resp": []}
    wrong = [b for b in range(len(phases)) if b != a]
    bmax = max(wrong, key=lambda b: beta2[b])
    plan = [(bmax, x) for x in XS] + [(b, XS[len(XS) // 2]) for b in wrong if b != bmax]
    for b, x in plan:
        z, f, _, _, _ = means(replay(cue, mask, rng, quench, b, x), win)
        dz, df = z[b] - z0[b], f[b] - f0[b]
        tot = x + df
        rec["resp"].append({"b": b, "x": x, "dz": float(abs(dz)), "df": float(abs(df)), "tot": float(abs(tot)),
                            "gamma": float(abs(dz) / abs(tot)), "g": float(abs(df) / abs(tot)),
                            "rho": float(abs(df) / max(abs(dz), 1e-12)), "dz_phase": float(np.angle(dz)),
                            "read_after": int(np.argmax(np.abs(z)))})
    recs.append(rec)
    return orig(cue, mask, target, nudge, rng)


ev._clamped_window = traced
erng = np.random.default_rng([SEED, 1326])
pairs = [combo for combo in combos for _ in range(hw.EVAL_PER_COMBO)]
erng.shuffle(pairs)
presentations = [(world.present(c, erng, 1), [world.present(f, erng, 1) for f in fillers],
                  world.present(t, erng, 1)) for c, t in pairs]
claims = getattr(ev, "claim_bells", 0.0) > 0.0
rows = []
for i, ((c, t), ((cn, cm), fp, (tn, tm))) in enumerate(zip(pairs[:N], presentations[:N])):
    ev.oracle_class = None
    r = ev.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 0]))
    for j, (f, (fn, fm)) in enumerate(zip(fillers, fp)):
        r = ev.respond(fn[0], fm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 2 + j]))
    if claims:
        ev._claim_decay()
    ev.oracle_class = c % 4
    rp.onset_reading(ev)
    flag["on"] = True
    r = ev.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 1]))
    flag["on"] = False
    rows.append((c, t, int(r.register), int(r.action), int(world.reward_after(c, t, r.action))))
json.dump({"pkl": PKL, "seed": SEED, "K": K, "depth": DEPTH, "W": W, "LIT": LIT, "XS": XS, "rows": rows, "recs": recs,
           "seconds": time.time() - t0}, open(OUT, "w"))
print(f"{os.path.basename(PKL)}: {len(recs)} target recalls, accuracy {np.mean([x[4] for x in rows]):.3f} "
      f"({time.time() - t0:.0f}s)", flush=True)
