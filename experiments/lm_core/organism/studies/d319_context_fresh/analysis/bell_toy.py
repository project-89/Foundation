"""Toy of the slots bank in the context world (real amplitudes; strike = 25% of the way to the ceiling 16; bell k decays
at 3^-k per presentation; read weight (1-e^-r)/(1-e^-1); adaptation mean, 100 presentations). Ideal filing after the
splits: P->A, Q->B, X after P->C, X after Q->D, Y after P->E, Y after Q->F. Race at +0.3 of a presentation, strike at
+0.6 (the recall). Seen from memory C (X after P): its own row excluded."""
import numpy as np
rng = np.random.default_rng(0)
K = 6; r = 3.0 ** -np.arange(K); w = (1 - np.exp(-r)) / (1 - np.exp(-1))
slots = "ABCDEF"; S = len(slots)
b = np.zeros((S, K)); mean = np.zeros((S, K)); t = 0.0
alpha = 1 - np.exp(-1 / 100)
def advance(dt):
    global b
    b *= np.exp(-r * dt)
def strike(s):
    b[s] += 0.25 * (16 - b[s])
snaps = {("P", "C"): [], ("Q", "C"): []}; births = []; fulls = {}
N = 20000
for n in range(N):
    ctx = "P" if rng.random() < 0.5 else "Q"; tgt = "X" if rng.random() < 0.5 else "Y"
    # context presentation
    advance(0.3); advance(0.3); strike(0 if ctx == "P" else 1); advance(0.4); mean += alpha * (b - mean)
    # target presentation: race at +0.3
    advance(0.3)
    full = (w * (b - mean)).copy()
    x = full.copy(); x[2] = 0          # memory C's view: own row excluded
    if tgt == "X" and n > 2000:
        snaps[(ctx, "C")].append(x.ravel()); fulls.setdefault(ctx, []).append(full.ravel())
    win = {("P", "X"): 2, ("Q", "X"): 3, ("P", "Y"): 4, ("Q", "Y"): 5}[(ctx, tgt)]
    advance(0.3); strike(win)
    if tgt == "X" and ctx == "Q" and n > 2000:
        # a parent C that won in the wrong context: struck now instead of D; the child's birth view (own row = child's)
        bb = b.copy(); bb[2] += 0.25 * (16 - bb[2]); bb[3] = b[3]
        xb = w * (bb - mean); xb[3] = 0                # child's view (child takes D's slot here, own row excluded)
        births.append(xb.ravel())
    advance(0.4); mean += alpha * (b - mean)
XP, XQ = np.array(snaps[("P", "C")]), np.array(snaps[("Q", "C")])
allx = np.vstack([XP, XQ])
def cosm(A):
    A = A / np.linalg.norm(A, axis=1, keepdims=True); G = A @ A.T; n = len(A)
    return (G.sum() - n) / (n * (n - 1))
sub = lambda A: A[rng.choice(len(A), 600, replace=False)]
rho = cosm(sub(XP)); print("rho, same context (P):", round(rho, 3), " cross-context cos:", round(float(np.mean((sub(XP)/np.linalg.norm(sub(XP),axis=1,keepdims=True)) @ (sub(XQ)/np.linalg.norm(sub(XQ),axis=1,keepdims=True)).T)), 3))
s = (XP.mean(0) - XQ.mean(0)) / 2
print("signal share of power |s|^2 / E|x|^2:", round(float(s @ s / np.mean(np.sum(allx**2, 1))), 3))
print("predicted |S| (leaky 0.3 mean of unit vectors):", round(float(np.sqrt(0.176 + 0.824 * rho)), 3))
row = XP.mean(0); row /= np.linalg.norm(row)
dP, dQ = XP @ row / np.linalg.norm(XP, axis=1), XQ @ row / np.linalg.norm(XQ, axis=1)
print("mature row (mean of own-context snapshots): cos in own context %.3f +- %.3f, wrong context %.3f +- %.3f, d' %.2f"
      % (dP.mean(), dP.std(), dQ.mean(), dQ.std(), (dP.mean() - dQ.mean()) / np.sqrt((dP.var() + dQ.var()) / 2)))
one = XP[rng.choice(len(XP), 400)]
c_own = [float(o @ x / np.linalg.norm(o) / np.linalg.norm(x)) for o, x in zip(one, XP[rng.choice(len(XP), 400)])]
c_wrong = [float(o @ x / np.linalg.norm(o) / np.linalg.norm(x)) for o, x in zip(one, XQ[rng.choice(len(XQ), 400)])]
print("one-sample row (a newborn, clean): own %.3f +- %.3f, wrong %.3f +- %.3f" % (np.mean(c_own), np.std(c_own), np.mean(c_wrong), np.std(c_wrong)))
B = np.array(births); e = (B ** 2)
print("child's birth view, share of power on the parent's row: %.2f, on Q's row: %.2f, P's: %.2f, other targets: %.2f"
      % (e[:, 12:18].sum() / e.sum(), e[:, 6:12].sum() / e.sum(), e[:, 0:6].sum() / e.sum(), e[:, 24:].sum() / e.sum()))
# a child born from that view (it sits in D's slot; its view excludes D's row and includes the parent C's)
FQ, FP = np.array(fulls["Q"]), np.array(fulls["P"])
FQ[:, 18:24] = 0; FP[:, 18:24] = 0
born = B[rng.choice(len(B), 400)]
co = [float(o @ x / np.linalg.norm(o) / np.linalg.norm(x)) for o, x in zip(born, FQ[rng.choice(len(FQ), 400)])]
cw = [float(o @ x / np.linalg.norm(o) / np.linalg.norm(x)) for o, x in zip(born, FP[rng.choice(len(FP), 400)])]
print("child born from that view, at later races: own (Q) %.3f +- %.3f, wrong (P) %.3f +- %.3f" % (np.mean(co), np.std(co), np.mean(cw), np.std(cw)))
