"""d181: per-write key vs output change of the learner's EP write, against the amplitude-stiffness prediction
ratio = a_P * 16 |C_lh| / (a_h * k_amp), k_amp = 5 a_h^4 - 3 a_h^2 + 0.2 (hidden radial stiffness, mu_h -0.2, g_h 1,
s6_h 1), a_P from a^3 - a = clamp (96). Clear a register's outputs, write n times toward its owner cue's code; per write
record mean |dC| on output entries and on key entries at clamped (unmasked) and free (masked) sites.
Run from v09, PYTHONPATH=../v15. argv: capture_sub k n_writes [regs...]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015  # noqa: E402,F401
import organism_w1 as ow  # noqa: E402
from learner_v015 import STEPS, init_state, organ_off, settle_gated  # noqa: E402
sub, k, nw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
blob = pickle.load(open(os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub, f"s{k}.pkl"), "rb"))
org0, lr0, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
codes = world.action_codes
cexp = np.exp(1j * np.asarray(codes))
LX, PX = np.arange(16, 32), np.arange(16)
aP = np.roots([1, 0, -1, -org0.phys.clamp_strength]); aP = float(np.real(aP[np.isreal(aP)]).max())
owner = getattr(lr0, "owner", {})
regs_all = lr0._regs(org0)
cand = [int(w) for w in np.flatnonzero(lr0.carved & lr0.committed) if int(owner.get(int(w), -1)) >= 0]
regs = [int(x) for x in sys.argv[4:]] or cand[:3]
print(f"a_P {aP:.3f}")
allr = []
for w in regs:
    org, lr = ow.Organism.from_checkpoint(org0.checkpoint_bytes()), pickle.loads(pickle.dumps(lr0))
    units = np.atleast_1d(regs_all[w])
    cue_i = int(owner[w]); t = int(world.rule[cue_i])
    C = org.C.copy(); C[np.ix_(units, LX)] = 0; C[np.ix_(LX, units)] = 0; org.C = C
    rng = np.random.default_rng([182, w])
    for n in range(nw):
        v = org.C[np.ix_(LX, units)]
        act = float((np.linalg.norm(np.conj(cexp) @ v, axis=1) / 4.0)[t])
        cue, mask = world.present(cue_i, rng, 1)
        B = lr.reps
        cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
        mu = lr.engage(org, lr._regs(org), w)
        with organ_off(org):
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
        a_h = float(np.abs(free[:, units]).mean())
        kamp = 5 * a_h ** 4 - 3 * a_h ** 2 + 0.2
        C0 = org.C.copy()
        with organ_off(org):
            lr.write__TwoSystemEP(org, free, units, cue_b, mask_b, codes[t], +1.0, mu)
        dC = np.abs(org.C - C0)
        d_out = dC[np.ix_(units, LX)].mean()
        um = mask[0]
        d_key_c = dC[np.ix_(units, PX[um])].mean()
        d_key_f = dC[np.ix_(units, PX[~um])].mean() if (~um).any() else np.nan
        Clh = np.abs(v).mean()
        K0 = C0[np.ix_(units, PX[um])]; dK = (org.C - C0)[np.ix_(units, PX[um])]
        par = float(np.mean([np.real(np.vdot(K0[i], dK[i])) / np.linalg.norm(K0[i]) for i in range(len(units))]) / np.sqrt(um.sum()))
        perp = float(np.mean([np.linalg.norm(dK[i] - np.real(np.vdot(K0[i], dK[i])) / np.linalg.norm(K0[i]) ** 2 * K0[i]) for i in range(len(units))]) / np.sqrt(um.sum()))
        pred = aP * 16 * Clh / (a_h * kamp)
        allr.append((act, d_key_c / d_out, pred, par / d_out, perp / d_out))
        print(f"reg {w} write {n + 1}: act {act:.3f} a_h {a_h:.3f} | mean|dC| out {d_out:.2e} key(clamped) {d_key_c:.2e} "
              f"key(masked) {d_key_f:.2e} | ratio clamped {d_key_c / d_out:.4f} pred {pred:.4f}", flush=True)
a = np.array(allr)
sel = a[:, 0] > 0.05
sel2 = a[:, 0] > 0.05
print("parallel (systematic) ratio: mean", round(float(a[sel2, 3].mean()), 4), "| perpendicular ratio: mean", round(float(a[sel2, 4].mean()), 4),
      "| predicted", round(float(a[sel2, 2].mean()), 4), "| corr(par, pred)", round(float(np.corrcoef(a[sel2, 3], a[sel2, 2])[0, 1]), 3))
for lo, hi in ((0.05, 0.2), (0.2, 0.35), (0.35, 0.6)):
    m = (a[:, 0] > lo) & (a[:, 0] <= hi)
    print(f"  act ({lo}, {hi}]: n {int(m.sum())} par {a[m, 3].mean():.4f} perp {a[m, 4].mean():.4f} pred {a[m, 2].mean():.4f}")
print("writes with act > 0.05: mean measured ratio", round(float(a[sel, 1].mean()), 4), "mean predicted", round(float(a[sel, 2].mean()), 4),
      "corr", round(float(np.corrcoef(a[sel, 1], a[sel, 2])[0, 1]), 3))
