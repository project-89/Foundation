"""Bitwise A/B: original kernel vs the worktree's _steps, on captured calls and synthetic random inputs."""
import copy, pickle, sys, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import kernels as K
from kernels import D

def same(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape: return False
    return a.tobytes() == b.tobytes()        # bitwise (also distinguishes -0.0 / NaN payloads)

def compare(names, args, label):
    d0 = dict(zip(names, copy.deepcopy(args)))
    d1 = dict(zip(names, copy.deepcopy(args)))
    n0 = K.steps_orig(*[d0[n] for n in names])
    ex = K.extra_args(d1)
    n1 = D._steps(*[d1[n] for n in names], *ex)
    bad = [n for n in K.MUTABLE if not same(d0[n], d1[n])]
    if n0 != n1: bad.append("n_recorded")
    print(("OK  " if not bad else "DIFF"), label, bad, flush=True)
    return not bad

names = K.steps_orig.py_func.__code__.co_varnames[:K.steps_orig.py_func.__code__.co_argcount]
ok = True
for path in sys.argv[1:]:
    data = pickle.load(open(path, "rb"))
    for key, calls in data["calls"].items():
        for i, a in enumerate(calls):
            ok &= compare(data["names"], a, f"{path.rsplit('/',1)[1]} {key} #{i}")

# ---- synthetic: every flag combination, random couplings, hot states so the rail and caps clip sometimes
def synth(seed, flags, n_copies=1, width=8, registers=5, per=2, bank=12, active=None):
    r = np.random.default_rng(seed)
    (sfh_on, mh_on, hfs_on, frozen, ff, plastic, bank_mode, hold, mm_on, ctx, ctx_pl, cap_finite) = flags
    nh = registers * per
    n_units = 2 * width + nh
    cz = lambda *s: (r.standard_normal(s) + 1j * r.standard_normal(s))
    T = 300
    d = dict(state=2.5 * cz(n_copies, n_units),
             sensory_from_hidden=cz(width, nh), mouth_from_hidden=cz(width, nh) * mh_on,
             hidden_from_sensory=cz(nh, width) * hfs_on, hidden_from_mouth=cz(nh, width) * mh_on,
             within_register=cz(registers, per, per),
             excitability=r.standard_normal((n_copies, n_units)), cubic=r.standard_normal(n_units),
             quintic=np.abs(r.standard_normal(n_units)), drive=cz(n_copies, n_units),
             lateral_rate=8.0, lit_threshold=0.55, frozen_field=np.abs(r.standard_normal((n_copies, nh))),
             field_is_frozen=bool(frozen), dt=0.01, noise=r.standard_normal((T, 2, n_copies, n_units)),
             noise_size=0.5, amp_max=3.0, steps_before=3, record_every=7,
             records=np.zeros((T // 7 + 2, n_copies, n_units), complex), n_recorded=0,
             feedforward_gain=1.3 if ff else 0.0, feedforward_floor=0.1,
             key_row_norms=None, plasticity=0.7 if plastic else 0.0, key_length=1.1,
             key_weight=np.abs(r.standard_normal(nh)) + 0.5, feedback_scale=0.6 if sfh_on else 0.0,
             tuned=np.zeros(nh, bool),
             use_sensory_from_hidden=bool(sfh_on), use_mouth_from_hidden=bool(mh_on),
             use_hidden_from_sensory=bool(hfs_on), use_hidden_from_mouth=bool(mh_on),
             mouth_from_mouth=cz(width, width), use_mouth_from_mouth=bool(mm_on),
             bank_state=cz(n_copies, bank), bank_in=cz(bank, nh if bank_mode == 3 else width),
             bank_rate=np.abs(r.standard_normal(bank)), bank_sd=0.1 * np.abs(r.standard_normal(bank)),
             bank_cap=1.5 if cap_finite else np.inf, bank_noise=r.standard_normal((T, 2, n_copies, bank)),
             use_bank=bank_mode > 0, bank_reads_hidden=bank_mode == 3, bank_channel=2.0 if bank_mode == 1 else 0.0,
             bank_reg=r.integers(-1, registers, bank), bank_scale=1.7, bank_heat=0.001, bank_hold=bool(hold),
             use_context=bool(ctx), hidden_from_bank=cz(nh, bank), context_read=np.abs(r.standard_normal(bank)),
             context_trace=np.abs(r.standard_normal(nh)), context_length=0.9, context_plastic=bool(ctx_pl),
             bank_mean=0.3 * cz(bank))
    if not sfh_on:
        d["sensory_from_hidden"] = d["sensory_from_hidden"] * 0.0
    if mh_on and r.random() < 0.8:          # some hidden units without answers (exact zeros, some -0.0)
        zc = r.random(nh) < 0.6; zr = r.random(nh) < 0.6
        d["mouth_from_hidden"][:, zc] = 0.0; d["hidden_from_mouth"][zr, :] = -0.0 if r.random() < 0.5 else 0.0
    d["key_row_norms"] = (np.linalg.norm(d["hidden_from_sensory"], axis=1) if ff else np.ones(1))
    if not hfs_on:
        d["key_row_norms"] = np.linalg.norm(d["hidden_from_sensory"], axis=1) if ff else np.ones(1)
    return [d[n] for n in names]

count = 0
r = np.random.default_rng(0)
for flags in itertools.product([0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1, 2, 3], [0, 1], [0, 1],
                               [0, 1], [0, 1], [0, 1]):
    (sfh_on, mh_on, hfs_on, frozen, ff, plastic, bank_mode, hold, mm_on, ctx, ctx_pl, capf) = flags
    if plastic and not hfs_on: continue                 # run() asserts this
    if ctx and bank_mode != 1: continue                 # use_context needs the channel
    if ctx_pl and not ctx: continue
    if r.random() > 0.35: continue                      # a random third of the combinations
    nc = 1 if plastic else int(r.integers(1, 3))
    ok &= compare(names, synth(count, flags, n_copies=nc), f"synth {flags} copies={nc}")
    count += 1
print("ALL BITWISE EQUAL" if ok else "SOME DIFFER", count, "synthetic cases")
