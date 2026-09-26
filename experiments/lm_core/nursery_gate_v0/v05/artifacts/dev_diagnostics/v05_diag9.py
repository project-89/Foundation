"""v0.5 dev diagnostic 1 (seeds 101-102): does cue-selective module engagement emerge, and does native ungated
EP on the amplitude substrate learn A and keep it through B? Unregistered, creditless."""
import itertools, json, multiprocessing as mp, os, sys
V = os.path.expanduser("~/workspace/foundation-nursery-v05/experiments/lm_core/nursery_gate_v0/v05")
sys.path.insert(0, V); sys.path.insert(1, os.path.dirname(V))
import numpy as np
from learners import EPAmp
from organism import L, Body, Organism, decode
from world import make_world

def evaluate(org, w, which, reps=24):
    k = 0 if which == "A" else 1
    rng = np.random.default_rng([424242, k]); dyn = np.random.default_rng([424242, 2, k])
    cues, masks, truth = [], [], []
    for c in w.cues(which):
        n, m = w.present(c, rng, reps); cues.append(n); masks.append(m); truth += [w.rule[c]] * reps
    fin = org.settle(np.concatenate(cues), np.concatenate(masks), rng=dyn)
    return float(np.mean(decode(fin[:, L], w.outcome_codes) == np.array(truth))), fin

def selectivity(org, w, seed):
    rng = np.random.default_rng([seed, 61]); dyn = np.random.default_rng([seed, 62])
    shares, winners, cons = [], [], []
    for c in range(12):
        n, m = w.present(c, rng, 8)
        fin = org.settle(n, m, rng=dyn)
        A = np.abs(fin[:, 32:]).reshape(8, org.body.modules, -1).mean(axis=2)          # (reps, modules)
        shares.append(float((A.max(1) / A.sum(1)).mean()))
        win = A.argmax(1); modal = np.bincount(win, minlength=org.body.modules).argmax()
        winners.append(int(modal)); cons.append(float(np.mean(win == modal)))
    return round(float(np.mean(shares)), 3), len(set(winners)), round(float(np.mean(cons)), 3)

def job(a):
    (nmod, eta_rf, mm), seed = a; commit = 0.05; kind = "sub"
    mu_h, g, s6, lam, ph = (-0.2, 1.0, 1.0, 1.0, 0.3) if kind == "sub" else (-0.5, -1.0, 0.0, 2.0, 0.6)
    w = make_world(seed)
    org = Organism.grow(Body(mu_h=mu_h, g_h=g, s6_h=s6, lam=lam, init_ph=ph, modules=nmod), [seed, 101], [seed, 202, 0])
    sel0 = selectivity(org, w, seed)
    lr = EPAmp(eta=0.05, nu=1.0, decay=0.0, eta_rf=eta_rf, mismatch=mm, reset=True, commit=commit)
    rng = np.random.default_rng([seed, 7])
    for cue_set in ("A", "B"):
        order = [c for c in w.cues(cue_set) for _ in range(96)]; rng.shuffle(order)
        for c in order:
            n, m = w.present(c, rng, 1); lr.episode(org, c, n, m, w.consequence(c), w)
        if cue_set == "A":
            A_acc, finA = evaluate(org, w, "A"); selA = selectivity(org, w, seed)
            ampA = float(np.abs(finA[:, 32:]).mean())
    B_acc, _ = evaluate(org, w, "B"); AB, _ = evaluate(org, w, "A")
    sel1 = selectivity(org, w, seed)
    nA = 6*96; logA, logB = lr.log[:nA], lr.log[nA:]
    return dict(kind=nmod, commit=eta_rf, modsA=sorted({x[2] for x in logA}), modsB=sorted({x[2] for x in logB}), resetsA=sum(x[3] for x in logA), resetsB=sum(x[3] for x in logB), modA_by_cue={str(c): int(np.bincount([x[2] for x in logA if x[0]==c], minlength=org.body.modules).argmax()) for c in range(6)}, modB_by_cue={str(c): int(np.bincount([x[2] for x in logB if x[0]==c], minlength=org.body.modules).argmax()) for c in range(6,12)}, mu_h=mu_h, lam=lam, ph=ph, eta_rf=eta_rf, mm=mm, seed=seed, A=round(A_acc, 3), B=round(B_acc, 3), A_after_B=round(AB, 3),
                sel_before=sel0, sel_afterA=selA, sel_after=sel1, hidden_amp_A=round(ampA, 3),
                C_HL=round(float(np.abs(org.C[32:, 16:32]).mean()), 3), C_PH=round(float(np.abs(org.C[0:16, 32:]).mean()), 3), C_LL=round(float(np.abs(org.C[16:32, 16:32]).mean()), 3))

if __name__ == "__main__":
    grid = [(nm, rf, mm) for nm in (8,) for rf in (0.05, 0.2, 0.5) for mm in (False, True)]
    jobs = [(g, s) for g in grid for s in (101, 102)]
    with mp.get_context("spawn").Pool(8) as p:
        for r in p.imap_unordered(job, jobs):
            print(json.dumps(r), flush=True)
