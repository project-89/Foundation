"""d182b: does a register written with the register-referenced nudge conflict with the slow store when both drive the
outputs? On U3's captured capacity states (the trained store, capture s1), clear a committed register's outputs, write
it 5 times toward its owner cue's code with the absolute or the referenced nudge, then read the cue with the register
engaged, organ off (register alone) and organ on (register + store), and report decode accuracy and output coherence.
Run from v09, PYTHONPATH=../v15. argv: capture_subs..."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import functools, pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015  # noqa: E402,F401
from learner_v015 import STEPS, init_state, organ_off, settle_gated, pair_moments, project, decode, L  # noqa: E402
import organism_w1 as ow  # noqa: E402
import relnudge as RN  # noqa: E402
LX = np.arange(16, 32)
tot = {}


def ep_write(lr, org, free, units, cue_b, mask_b, target, mu, settle):
    phys = org.phys
    tgt = np.repeat(target[None, :], cue_b.shape[0], axis=0)
    sd = int(org.rng.integers(2 ** 63))
    _, s_to = settle(free, org, np.random.default_rng(sd), STEPS, cue_b, mask_b, tgt, +lr.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu)
    _, s_aw = settle(free, org, np.random.default_rng(sd), STEPS, cue_b, mask_b, tgt, -lr.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu)
    contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * lr.nu)
    W = np.zeros((org.N, org.N), dtype=bool)
    W[np.ix_(units, np.arange(0, 32))] = True; W[np.ix_(np.arange(0, 32), units)] = True; W[np.ix_(units, units)] = True
    org.C = project(np.where(W, org.C + lr.eta * contrast, org.C), org.mask, org.body.hermitian, phys.entry_cap)


for sub in sys.argv[1:]:
    blob = pickle.load(open(os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub, "s1.pkl"), "rb"))
    lr0, world = pickle.loads(blob["lr"]), pickle.loads(blob["world"])
    codes = world.action_codes
    owner = getattr(lr0, "owner", {})
    regs = [int(w) for w in np.flatnonzero(lr0.carved & lr0.committed) if int(owner.get(int(w), -1)) >= 0][:4]
    for name in ("absolute", "regref"):
        for w in regs:
            org, lr = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"])
            units = lr._regs(org)[w]
            settle = settle_gated if name == "absolute" else functools.partial(RN.settle_gated_regref, ref_units=units[:1])
            C = org.C.copy(); C[np.ix_(units, LX)] = 0; C[np.ix_(LX, units)] = 0; org.C = C
            c = int(owner[w]); t = int(world.rule[c])
            rng = np.random.default_rng([189, w])
            for _ in range(5):
                cue, mask = world.present(c, rng, 1)
                cb, mb = np.repeat(cue, 4, 0), np.repeat(mask, 4, 0)
                mu = lr.engage(org, lr._regs(org), w)
                with organ_off(org):
                    free, _ = settle_gated(init_state(org.rng, 4, org.N), org, org.rng, STEPS, cb, mb, mu_extra=mu)
                    ep_write(lr, org, free, units, cb, mb, codes[t], mu, settle)
            n, m = world.present(c, rng, 24)
            mu = lr.engage(org, lr._regs(org), w)
            for mode in ("off", "on"):
                if mode == "off":
                    with organ_off(org):
                        fin, _ = settle_gated(init_state(rng, 24, org.N), org, rng, org.phys.query_steps, n, m, mu_extra=mu)
                else:
                    fin, _ = settle_gated(init_state(rng, 24, org.N), org, rng, org.phys.query_steps, n, m, mu_extra=mu)
                acc = float(np.mean(decode(fin[:, L], codes) == t))
                tot.setdefault((name, mode), []).append(acc)
for k, v in sorted(tot.items()):
    print(f"{k[0]:9s} organ {k[1]:3s}: decode accuracy of the register's own cue {np.mean(v):.3f} (n {len(v)} registers)")
