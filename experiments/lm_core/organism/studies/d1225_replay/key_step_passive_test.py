"""Passive test of key_step.py's bookkeeping: no dynamics is run; an in-memory copy is perturbed by hand."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import key_step as ks, replay
run_dir, name, studies, wjson = sys.argv[1:5]
rp, r, world, fillers, ev = replay.load(run_dir, name, studies)
pats = np.exp(1j * np.asarray(world.cue_codes))
own, tab = ks.own_cues(run_dir, name, ev.body.registers, pats.shape[0], 50)
bases = ks.span_bases(pats)
t0 = ks.table(ev, own, pats)
w = {h["home"]: h for h in json.load(open(wjson))["homes"]}
d = [abs(row[5] - w[int(row[0])]["r"]) for row in t0]
print("homes", len(t0), "own cue agrees", all(int(row[1]) == w[int(row[0])]["own"] for row in t0),
      "max |r - key_wear r|", max(d), "max |n - key_wear n|", max(abs(row[2] - w[int(row[0])]["n_eff"]) for row in t0))
start = replay.digest(ev)
events, cur = {"i": [], "f": []}, {"pres": 0, "cue": 3, "mask": None, "pn": None}
sync = ks.attach(ev, own, pats, bases, events, cur)
sync(2); print("events with nothing changed:", len(events["i"]))
body = ev.body; W = body.width; rng = np.random.default_rng(1)
h = int(t0[0][0]); units = body.register_units(h); pat = pats[own[h]]
mask = np.zeros(W, bool); mask[rng.permutation(W)[:43]] = True
pn = np.where(mask, np.exp(1j * rng.uniform(0, 6.28, W)), 0.0)
cur.update(mask=mask, pn=pn)
# (1) a write-like step: a random multiple of the presented pattern's conjugate on the shown senses
x0 = body.C[np.ix_(units, np.arange(W))].copy()
xi = 0.01 * (rng.normal(size=2) + 1j * rng.normal(size=2))
delta = xi[:, None] * np.conj(pn)[None, :]
body.C[np.ix_(units, np.arange(W))] = x0 + delta
sync(1)
f = dict(zip(ks.EV_FLT, events["f"][-1])); i = dict(zip(ks.EV_INT, events["i"][-1]))
exp_d2 = np.mean([np.linalg.norm(ks.split(dl, pat)[1]) ** 2 for dl in delta])
print("write event:", i, "d2", f["d2"], "expected", exp_d2, "along_p", f["along_p"], "hidden", f["hidden"], "cos12", f["cos12"])
r_before = np.mean([np.linalg.norm(ks.split(x, pat)[1]) ** 2 / abs(ks.split(x, pat)[0]) ** 2 for x in x0])
print("r before from event", f["o0"] / f["a0"], "direct", r_before)
# (2) a tuning-like step: the trace gains inc; the key is the trace's direction at the old length
x1 = body.C[np.ix_(units, np.arange(W))].copy(); fh = body.first_hidden
w0 = body.key_weight[units - fh].copy()
inc = 146.0 * (np.conj(pat)[None, :] / np.sqrt(W) * np.exp(1j * np.angle(x1 @ pat))[:, None] * 8.0
               + (rng.normal(size=(2, W)) + 1j * rng.normal(size=(2, W))) / np.sqrt(2 * W) * 8.0) / 8.0
tr = w0[:, None] * x1 / np.linalg.norm(x1, axis=1)[:, None] + inc
body.key_weight[units - fh] = np.linalg.norm(tr, axis=1)
body.C[np.ix_(units, np.arange(W))] = tr / np.linalg.norm(tr, axis=1)[:, None] * np.linalg.norm(x1, axis=1)[:, None]
sync(0)
f = dict(zip(ks.EV_FLT, events["f"][-1]))
ia = np.mean([abs(ks.split(v, pat)[0]) ** 2 for v in inc]); io = np.mean([np.linalg.norm(ks.split(v, pat)[1]) ** 2 for v in inc])
print("tune event: ia2", f["ia2"], "expected", ia, "io2", f["io2"], "expected", io, "align", f["align"], "n0", f["n0"], "n1", f["n1"])
t1 = ks.table(ev, own, pats)
ev_r = {}
for ii, ff in zip(events["i"], events["f"]):
    ev_r[ii[2]] = ev_r.get(ii[2], 0.0) + dict(zip(ks.EV_FLT, ff))["r1"] - dict(zip(ks.EV_FLT, ff))["r0"]
print("telescoping: start r + sum of event steps", t0[0][5] + ev_r[h], "end table r", t1[0][5])
print("events", len(events["i"]), "kinds", [e[1] for e in events["i"]])
