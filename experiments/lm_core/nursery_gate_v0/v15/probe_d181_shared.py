"""d181: shared-register interference on captured capacity states. For each carved register with archive entries
(successes while uncommitted = its writes), settle each archived cue with the register engaged (organ off) to get the
hidden phases, and compute the coherence of the written bond: R = |sum_k n_k e^{-i phi(k)}| / sum_k n_k (per hidden
unit, averaged), plus the alignment of each cue's drive with the actual bond. Compare act along the best code for
single-cue vs multi-cue registers, and act vs R. Run from v09, PYTHONPATH=../v15. argv: capture_subs..."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys  # noqa: E401,E402
from collections import Counter  # noqa: E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015  # noqa: E402,F401
from learner_v015 import STEPS, init_state, organ_off, settle_gated  # noqa: E402
import organism_w1 as ow  # noqa: E402
LX = np.arange(16, 32)
rows = []
for sub in sys.argv[1:]:
    d = os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub)
    idx = json.load(open(os.path.join(d, "index.json")))
    k = max(e["k"] for e in idx)
    blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
    org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
    if lr.carved is None:
        continue
    codes = world.action_codes; cexp = np.exp(1j * codes)
    pool = world.cue_codes[:24]
    regs = lr._regs(org)
    rng = np.random.default_rng([181, k])

    def cue_of(c, m):
        u = np.where(m, np.exp(1j * c), 0)
        return int(np.abs(np.exp(-1j * pool) @ u).argmax())
    for w in np.flatnonzero(lr.carved):
        w = int(w)
        ents = [e for e in lr.archive if e['reg'] == w]
        if not ents:
            continue
        v = org.C[np.ix_(LX, regs[w])]
        per = np.linalg.norm(np.conj(cexp) @ v, axis=1) / 4
        t = int(per.argmax()); act = float(per[t])
        if act < 0.05:
            continue
        cnt = Counter((cue_of(e['cue'], e['mask']), e['action']) for e in ents)
        cnt_t = {c: n for (c, a), n in cnt.items() if a == t}
        if not cnt_t:
            continue
        proj = np.conj(cexp[t]) @ v / 16
        ph = {}
        for c in cnt_t:
            cue, mask = world.present(c, rng, 1)
            mu = lr.engage(org, regs, w)
            with organ_off(org):
                fin, _ = settle_gated(init_state(org.rng, 8, org.N), org, org.rng, STEPS, np.repeat(cue, 8, 0), np.repeat(mask, 8, 0), mu_extra=mu)
            z = fin[:, regs[w]]
            ph[c] = np.angle(np.mean(z / np.abs(z), axis=0))
        ntot = sum(cnt_t.values())
        R = float(np.mean(np.abs(sum(n * np.exp(-1j * ph[c]) for c, n in cnt_t.items())) / ntot))
        al = {c: float(np.mean(np.cos(ph[c] + np.angle(proj)))) for c in cnt_t}
        rows.append({"sub": sub, "w": w, "committed": bool(lr.committed[w]), "act": act, "ncues": len(cnt_t), "nwrites": ntot,
                     "R": R, "min_align": min(al.values())})
a = rows
single = [r for r in a if r["ncues"] == 1]
multi = [r for r in a if r["ncues"] >= 2]
print(f"registers: {len(a)} (single-cue {len(single)}, multi-cue {len(multi)})")
for name, g in (("single-cue", single), ("multi-cue", multi)):
    if g:
        print(f"  {name}: act mean {np.mean([r['act'] for r in g]):.3f}  R mean {np.mean([r['R'] for r in g]):.3f}  "
              f"writes mean {np.mean([r['nwrites'] for r in g]):.1f}  committed {sum(r['committed'] for r in g)}")
m = [r for r in multi if r["nwrites"] >= 4]
if len(m) > 3:
    print(f"  multi-cue, >= 4 writes: corr(act, R) {np.corrcoef([r['act'] for r in m], [r['R'] for r in m])[0, 1]:.3f} (n {len(m)})")
    lo = [r for r in m if r["R"] < 0.7]; hi = [r for r in m if r["R"] >= 0.7]
    print(f"    R < 0.7: n {len(lo)} act {np.mean([r['act'] for r in lo]) if lo else float('nan'):.3f}; R >= 0.7: n {len(hi)} act {np.mean([r['act'] for r in hi]) if hi else float('nan'):.3f}")
    neg = [r for r in multi if r["min_align"] < 0]
    print(f"  multi-cue registers with a cue whose drive is anti-aligned with the bond: {len(neg)} of {len(multi)}")
json.dump(rows, open(os.path.join(V09, "artifacts", "dev", "d181", "shared_registers.json"), "w"))
