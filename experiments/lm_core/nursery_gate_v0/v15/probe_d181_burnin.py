"""d181: the first EP write's size vs the nudged settles' burn-in. Theory (EPWriteGrowth.firstWrite_eq): the step is
(sqrt2/8) eta a_h <1 - e^{-T t}>/T over the sampling window [burn, burn + 64*4 steps] at dt 0.01. Clear a captured
register's outputs and make one learner-style write with burn-in B (STEPS = B + 256). Run from v09, PYTHONPATH=../v15.
argv: capture_sub k [regs...]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015  # noqa: E402,F401
from learner_v015 import STEPS, init_state, organ_off, settle_gated, pair_moments, project  # noqa: E402
import organism_w1 as ow  # noqa: E402
sub, k = sys.argv[1], int(sys.argv[2])
blob = pickle.load(open(os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub, f"s{k}.pkl"), "rb"))
org0, lr0, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
codes = world.action_codes; cexp = np.exp(1j * codes)
LX = np.arange(16, 32)
regs = [int(x) for x in sys.argv[3:]] or [0, 1, 2, 3]
T, dt, eta = org0.phys.T, org0.phys.dt, lr0.eta
for burn in (300, 600, 1200):
    steps = burn + 64 * 4
    tt = (burn + 4 * np.arange(1, 65)) * dt
    vals, ahs = [], []
    for w in regs:
        for rep in range(3):
            org, lr = ow.Organism.from_checkpoint(org0.checkpoint_bytes()), pickle.loads(pickle.dumps(lr0))
            units = lr._regs(org)[w]
            C = org.C.copy(); C[np.ix_(units, LX)] = 0; C[np.ix_(LX, units)] = 0; org.C = C
            c = int(lr.owner[w]); t = int(world.rule[c])
            cue, mask = world.present(c, np.random.default_rng([184, w, rep]), 1)
            B = lr.reps
            cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
            mu = lr.engage(org, lr._regs(org), w)
            with organ_off(org):
                free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
                ahs.append(float(np.abs(free[:, units]).mean()))
                tgt = np.repeat(codes[t][None, :], B, axis=0)
                sd = int(org.rng.integers(2 ** 63))
                _, s_to = settle_gated(free, org, np.random.default_rng(sd), steps, cue_b, mask_b, tgt, +lr.nu, burn, 64, 4, mu_extra=mu)
                _, s_aw = settle_gated(free, org, np.random.default_rng(sd), steps, cue_b, mask_b, tgt, -lr.nu, burn, 64, 4, mu_extra=mu)
                contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * lr.nu)
                Wm = np.zeros((org.N, org.N), bool); Wm[np.ix_(units, np.arange(32))] = True; Wm[np.ix_(np.arange(32), units)] = True
                org.C = project(np.where(Wm, org.C + eta * contrast, org.C), org.mask, org.body.hermitian, org.phys.entry_cap)
            v = org.C[np.ix_(LX, units)]
            vals.append(float((np.linalg.norm(np.conj(cexp) @ v, axis=1) / 4)[t]))
    a_h = float(np.mean(ahs))
    pred = np.sqrt(2) / 8 * eta * a_h * np.mean(1 - np.exp(-T * tt)) / T
    print(f"burn-in {burn:5d}: first write measured {np.mean(vals):.3f} ± {np.std(vals) / np.sqrt(len(vals)):.3f} (n {len(vals)}), predicted {pred:.3f} (a_h {a_h:.2f})", flush=True)
