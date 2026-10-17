#!/usr/bin/env python3
"""d159 probe: the activity gate on the dense store ONLY (the rule organ always on), plain and exact-gradient forms
(gated_read.gated_langevin2), on the d152 end states (capacity, similar14, G1, G2 U3 snapshots).

d152 gated both organs together and lost G2 held-out (the rule organ, the generalizer, was muted whenever a register
answered) and capacity. d158 located R5's stale answer in the dense store alone (registers without the organs revise
correctly). If the gate is the arbitration, it must leave the end-state reads intact; this probe checks that.
Presentations and settle noise as d152 ([seed, 1520, len(set)], [seed, 1522]), so free_g0.25_r2 reproduces d152.
Output: v09/artifacts/dev/probe_d159_<state>.json
argv: STATE_PKL [READ_SET: '' (default) | two | drive | drive2 | drive3] [N_OBS (default 8)]   (PYTHONPATH must include v15; run from v09)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys, time  # noqa: E401,E402
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
import suites_v013 as S13  # noqa: E402
import gated_read as GR2  # noqa: E402
from world1 import make_bandit_world, make_factor_world  # noqa: E402

# the reference read (d152's best), the gate that restored revision on the d158 bandit states (a0 1.5, g 0.25; a0 ~ the
# novelty power 1.55), its exact-gradient form, and the higher-contrast settings probed for pressure (d158 set2)
READS = [("free_g0.25_r2", dict(g=0.25))] + [
    (f"{'grad' if grad else 'gate'}T{a0:g}{'p%g' % p if p != 2 else ''}_g{g:g}_r2", dict(g=g, a0=a0, grad=grad, p=p))
    for a0, g, grad, p in ((1.5, 0.25, False, 2.0), (1.5, 0.25, True, 2.0), (1.5, 0.5, False, 2.0), (1.0, 0.5, False, 2.0),
                           (1.0, 1.0, False, 2.0), (0.75, 1.0, False, 2.0), (1.5, 0.5, False, 4.0), (2.0, 1.0, False, 4.0),
                           (2.5, 0.5, False, 2.0))]
# set 'two' (d159b): exclusive arbitration by the body (gated_read.two_phase_read), the d158c settings
READS_TWO = [("free_g0.25_r2", dict(g=0.25))] + [
    (f"twophase{th:g}_g{g:g}", dict(theta=th, g=g, two=True)) for th, g in ((1.55, 0.25), (1.55, 0.5), (1.55, 1.0),
                                                                           (1.2, 0.25), (1.2, 1.0), (2.0, 0.25), (2.0, 1.0))]
# set 'drive' (d159c): familiarity from the registers' input drive (gated_read.drive_gated_read), the d158d settings
READS_DRIVE = [("free_g0.25_r2", dict(g=0.25))] + [
    (f"drive{th:g}_g{g:g}{'_com' if com else ''}", dict(theta=th, g=g, drive=True, com=com))
    for th, g, com in ((0.5, 0.25, False), (0.5, 0.5, False), (0.5, 1.0, False), (0.45, 0.25, False), (0.55, 0.25, False),
                       (0.55, 1.0, False), (0.5, 0.25, True))]
# set 'drive2' (d159d): the drive gate with the store at a small gain in the familiar branch, the d158e settings
READS_DRIVE2 = [("free_g0.25_r2", dict(g=0.25))] + [
    (f"drive{th:g}_f{gf:g}_g{g:g}", dict(theta=th, g=g, drive=True, com=False, gf=gf)) for th, gf, g in (
        (0.5, 0.05, 0.25), (0.5, 0.1, 0.25), (0.5, 0.15, 0.25), (0.5, 0.1, 1.0), (0.55, 0.1, 0.25), (0.55, 0.15, 0.25))]
# set 'drive3' (d159e): the read threshold as U3's own size-aware rule theta_join(n_acc[w]) per register (L1 law, with the
# code's f = 2/3 and with the derived f = 11/16, MaskOverlap.lean), against fixed 0.55 and 0.6; store off when familiar
READS_DRIVE3 = [("free_g0.25_r2", dict(g=0.25)),
                ("drive0.55_g0.25", dict(theta=0.55, g=0.25, drive=True, com=False)),
                ("drive0.6_g0.25", dict(theta=0.6, g=0.25, drive=True, com=False)),
                ("drive_tj_g0.25", dict(theta=0.55, g=0.25, drive=True, com=False, tj="code")),
                ("drive_tj1116_g0.25", dict(theta=0.55, g=0.25, drive=True, com=False, tj="11/16"))]


def theta_join_per_register(lr, f_obs=None):
    """U3's size-aware read threshold for each register: theta_join(n_acc[w]) = (P95_OTHER + S(n)) / 2,
    S(n) = f R^2 / sqrt(1/n + (1 - 1/n) f R^2); f_obs overrides the code's f (2/3), e.g. the derived 11/16."""
    import inspect
    mod = inspect.getmodule(LV.theta_join)
    f = mod._F if f_obs is None else f_obs
    R2 = mod._R1 ** 2
    out = []
    for n in np.asarray(lr.n_acc, dtype=int):
        n = max(int(n), 1)
        out.append(0.5 * (mod.P95_OTHER + f * R2 / np.sqrt(1.0 / n + (1.0 - 1.0 / n) * f * R2)))
    return np.array(out)


def main():
    path = sys.argv[1]
    rest = sys.argv[2:]
    rset = rest.pop(0) if rest and not rest[0].isdigit() else ""
    n_obs = int(rest[0]) if rest else 8
    reads = {"": READS, "two": READS_TWO, "drive": READS_DRIVE, "drive2": READS_DRIVE2, "drive3": READS_DRIVE3}[rset]
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    if suite == "capacity":
        world = make_bandit_world(seed, n_a=24); sets = {"trained": world.cues("A")}
    elif suite == "similar14":
        world, _ = S13.similar_world(seed, 0.8); sets = {"A": world.cues("A"), "S": world.cues("S")}
    else:
        world = make_factor_world(seed, suite); sets = {"trained": world.cues("train"), "held_out": world.cues("test")}
    codes, B, N, steps = world.action_codes, lr.reps, org.N, org.phys.query_steps
    regs = lr._regs(org)
    Tr = getattr(lr, "T_rule", None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    o3 = replace(org, body=replace(org.body, lam=3.0))
    out = {"state": os.path.basename(path), "suite": suite, "seed": seed, "routed": {}, "free": {}}
    t0 = time.time()
    for name, cues in sets.items():
        rng = np.random.default_rng([seed, 1520, len(name)])
        C, M, T = [], [], []
        for c in cues:
            n, m = world.present(c, rng, n_obs)
            C.append(n); M.append(m); T += [world.rule[c]] * n_obs
        C, M, T = np.concatenate(C), np.concatenate(M), np.array(T)
        rows = C.shape[0]
        ans = lr.respond(org, None, C, M, world, rng=np.random.default_rng([seed, 1521]))
        out["routed"][name] = round(float((np.asarray(ans) == T).mean()), 4)
        Cr, Mr = np.repeat(C, B, 0), np.repeat(M, B, 0)
        for key, sp in reads:
            r2 = np.random.default_rng([seed, 1522])
            if sp.get("drive"):
                treg = None
                if sp.get("tj"):
                    treg = theta_join_per_register(lr, None if sp["tj"] == "code" else 11.0 / 16.0)
                a = GR2.drive_gated_read(org, lr, C, M, codes, r2, sp["theta"], sp["g"], committed_only=sp["com"],
                                         g_fam=sp.get("gf", 0.0), theta_reg=treg)[0]
                out["free"].setdefault(key, {})[name] = round(float((a == T).mean()), 4)
                continue
            if sp.get("two"):
                a = GR2.two_phase_read(org, lr, C, M, codes, r2, sp["theta"], sp["g"])[0]
                out["free"].setdefault(key, {})[name] = round(float((a == T).mean()), 4)
                continue
            w0 = LV.init_state(r2, rows * B, N)
            if "a0" not in sp:
                fin, _ = LV.settle_raw(w0, replace(o3, T=sp["g"] * org.T + 2.0 * Tr), r2, steps, Cr, Mr)
            else:
                fin = GR2.gated_langevin2(w0, o3, r2, steps, Cr, Mr, sp["g"] * org.T, 2.0 * Tr, sp["a0"], regs, grad=sp["grad"],
                                          p=sp["p"])
            a = LV.mouth_scores(fin, codes).reshape(rows, B, -1).mean(1).argmax(1)
            out["free"].setdefault(key, {})[name] = round(float((a == T).mean()), 4)
    out["secs"] = round(time.time() - t0, 1)
    dst = os.path.join(V09, "artifacts", "dev", f"probe_d159{'_' + rset if rset else ''}_{os.path.basename(path).replace('.pkl', '')}.json")
    json.dump(out, open(dst + ".tmp", "w"), indent=1)
    os.replace(dst + ".tmp", dst)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
