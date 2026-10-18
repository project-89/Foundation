"""d181: the EP write's growth curve past the commit point. On a captured state, clear a committed register's outputs
(C[units, L] = 0) and apply n learner writes (organ off, as every register write) toward its owner cue's rewarded code,
each on a fresh presentation; record the output current along that code (act), alignment, key change and the L units'
free-state alignment with the code. Run from v09, PYTHONPATH=../v15. argv: capture_sub k n_writes [regs...]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
from learner_v015 import STEPS, init_state, organ_off, settle_gated, L  # noqa: E402
sub, k, nw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
d = os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub)
blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
org0, lr0, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
codes = world.action_codes
cexp = np.exp(1j * np.asarray(codes))
LX, PX = np.arange(16, 32), np.arange(16)
owner = getattr(lr0, "owner", {})
regs_all = lr0._regs(org0)
cand = [int(w) for w in np.flatnonzero(lr0.carved & lr0.committed) if int(owner.get(int(w), -1)) >= 0]
regs = [int(x) for x in sys.argv[4:]] or cand[:4]
out = {"sub": sub, "k": k, "regs": {}}
for w in regs:
    org, lr = ow.Organism.from_checkpoint(org0.checkpoint_bytes()), pickle.loads(pickle.dumps(lr0))
    units = np.atleast_1d(regs_all[w])
    cue_i = int(owner[w]); t = int(world.rule[cue_i])
    C = org.C.copy(); C[np.ix_(units, LX)] = 0; C[np.ix_(LX, units)] = 0; org.C = C
    rng = np.random.default_rng([181, w])
    K0 = org.C[np.ix_(units, PX)].copy()
    rows = []
    for n in range(nw + 1):
        v = org.C[np.ix_(LX, units)]
        per = np.linalg.norm(np.conj(cexp) @ v, axis=1) / 4.0
        sig = np.linalg.svd(v, compute_uv=False)[0] if np.abs(v).max() > 0 else 0.0
        cue, mask = world.present(cue_i, rng, 1)
        B = lr.reps
        cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
        mu = lr.engage(org, lr._regs(org), w)
        with organ_off(org):
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
        zl = free[:, L]
        m_t = float(np.abs(np.mean(np.exp(1j * (np.angle(zl) - codes[t])), axis=1)).mean())   # free L alignment with code t
        a_h = float(np.abs(free[:, units]).mean())
        rows.append({"n": n, "act_t": round(float(per[t]), 4), "act_best": round(float(per.max()), 4), "best": int(per.argmax()),
                     "align": round(float(per.max() / sig), 4) if sig else None, "m_free": round(m_t, 4), "a_h": round(a_h, 3),
                     "dK": round(float(np.abs(org.C[np.ix_(units, PX)] - K0).max()), 5)})
        if n == nw:
            break
        with organ_off(org):
            lr.write__TwoSystemEP(org, free, units, cue_b, mask_b, codes[t], +1.0, mu)
    out["regs"][w] = {"cue": cue_i, "action": t, "rows": rows}
    print(w, "cue", cue_i, "act_t:", [r["act_t"] for r in rows], flush=True)
    print("   m_free:", [r["m_free"] for r in rows], "a_h", rows[-1]["a_h"], "dK", rows[-1]["dK"], flush=True)
json.dump(out, open(os.path.join(V09, "artifacts", "dev", "d181", f"growth_{sub}_{k}.json"), "w"))
