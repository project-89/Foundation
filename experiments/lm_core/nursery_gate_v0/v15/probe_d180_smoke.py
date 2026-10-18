"""d180 smoke test on a captured state: PhysCommitTopUpU3._top_up on one register. Run from v09, PYTHONPATH=../v15.
argv: capture_sub k reg cue"""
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
import commit_arms as CA  # noqa: E402
sub, k, reg, cs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
d = os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub)
blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
lr.__class__ = CA.PhysCommitTopUpU3
regs = lr._regs(org)
codes = world.action_codes
units = np.atleast_1d(regs[reg])
LX = np.arange(16, 32)


def act(C):
    v = C[np.ix_(LX, units)]
    per = np.linalg.norm(np.conj(np.exp(1j * np.asarray(codes))) @ v, axis=1) / 4.0
    return per.max(), int(per.argmax()), per.max() / np.linalg.svd(v, compute_uv=False)[0]


a0 = act(org.C)
print(f"reg {reg}: committed {bool(lr.committed[reg])} auth {reg in getattr(lr, 'authority', set())} auth_action "
      f"{getattr(lr, 'auth_action', {}).get(reg)} rule[{cs}] {world.rule[cs]}; act {a0[0]:.3f} code {a0[1]} align {a0[2]:.2f} "
      f"phys {CA.phys_committed_units(org, units, codes)}")
cue, mask = world.present(cs, np.random.default_rng([4249, 1]), 1)
C0 = org.C.copy()
lr._top_up(org, reg, cue, mask, codes, world.rule[cs])
dC = org.C - C0
blk = np.zeros_like(dC, bool)
blk[np.ix_(units, LX)] = True
blk[np.ix_(LX, units)] = True
a1 = act(org.C)
print(f"after top-up: act {a1[0]:.3f} code {a1[1]} align {a1[2]:.2f} phys {CA.phys_committed_units(org, units, codes)}; "
      f"topups {getattr(lr, 'topups', 0)} writes {getattr(lr, 'topup_writes', 0)} capped {getattr(lr, 'topup_capped', 0)}; "
      f"max|dC| output block {np.abs(dC[blk]).max():.4f} elsewhere {np.abs(dC[~blk]).max():.2e}")
lr._top_up(org, reg, cue, mask, codes, world.rule[cs])
print(f"second call (already committed): writes {getattr(lr, 'topup_writes', 0)} checks {getattr(lr, 'topup_checks', 0)}")
