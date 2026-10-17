#!/usr/bin/env python3
"""d163 attribution: on U3's end states (the d152 snapshots: capacity, similar14, G1, G2), which part of U3's routed read
answers the presentations that the drive-gated physical read gets wrong (d160: the read twin trails U3 on near-copy
retention and capacity, DESIGN.md 7.19).

Per presentation (the d152 / d159 presentations and seeds):
  routed  U3's read (respond = respond__V014q3), and its inner layers recomputed with the same random stream:
          V010y (authority and identity reads over the two-system read) and V010z (+ the familiar register read);
          V014q3 adds the consolidated-memory read: t_read when the best consolidated centroid's size-aware excess
          (match - S(n_ex)) beats every committed register centroid's by READ_MARGIN; the store then answers alone
  drive   the drive-gated read (theta 0.55, store 0.25, rule organ 2, store off when familiar), its branch, the
          winning register, its input drive and n_acc, and the register's size-aware excess drive - S(n_acc)
  store   the store alone: U3's store-only settle (dense T, registers disconnected) for every presentation
  regs    the drive read's familiar branch (registers compete, store off, rule organ 2) for every presentation
  oracle  the drive read with U3's t_read presentations answered by U3's store-only settle
  phys_m  the drive read with familiar presentations answered by the store when the best consolidated centroid's
          excess beats the winning register's physical excess (drive - S(n_acc)) by m (m in MARGINS)
Output: v09/artifacts/dev/probe_d163_<state>.json (summary and per-row arrays)
argv: STATE_PKL [N_OBS (default 8)]   (PYTHONPATH must include v15; run from v09)"""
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
if os.environ.get("NURSERY_F_SITE"):                # reproduce a run under another L1-law f (e.g. "2/3" for runs before
    _a, _b = os.environ["NURSERY_F_SITE"].split("/")  # the Lean f): S_law / theta_join read LV.F_SITE when called
    LV.F_SITE = float(_a) / float(_b)
import organism_w1 as ow  # noqa: E402
import suites_v013 as S13  # noqa: E402
import gated_read as GR2  # noqa: E402
from world1 import make_bandit_world, make_factor_world  # noqa: E402

THETA, G, R = 0.55, 0.25, 2.0
MARGINS = (0.0, 0.02, 0.05, 0.1)


def suite_sets(suite, seed):
    if suite == "capacity":
        world = make_bandit_world(seed, n_a=24)
        return world, {"trained": world.cues("A")}
    if suite == "similar14":
        world, _ = S13.similar_world(seed, 0.8)
        return world, {"A": world.cues("A"), "S": world.cues("S")}
    world = make_factor_world(seed, suite)
    return world, {"trained": world.cues("train"), "held_out": world.cues("test")}


def consolidated_rows(lr, C, M):
    """U3's consolidated-read decision per presentation (respond__V014q3 with READ_EXCESS), no random draws."""
    n = C.shape[0]
    out = {"t_read": np.zeros(n, bool), "m_c": np.zeros(n), "n_c": np.zeros(n, int), "e_c": np.full(n, np.nan),
           "x_r": np.full(n, np.nan)}
    cons = getattr(lr, "consol", {}) or {}
    if not cons or lr.committed is None:
        return out
    cents = lr._read_centroids()
    for i in range(n):
        m_c, k = lr._consol_best(C[i:i + 1], M[i:i + 1])
        out["m_c"][i] = m_c
        if k is None or m_c < lr.theta_new:
            continue
        u = LV.unit_obs(C[i], M[i])
        x_r = max((abs(np.vdot(c, u)) - LV.S_law(nn) for c, nn in cents), default=-1.0)
        nc = len(cons[k]["ex"])
        out["n_c"][i], out["e_c"][i], out["x_r"][i] = nc, m_c - LV.S_law(nc), x_r
        out["t_read"][i] = out["e_c"][i] > x_r + lr.READ_MARGIN
    return out


def settle_answers(org, rng, B, C, M, codes, store_only_lr=None):
    n, N, steps = C.shape[0], org.N, org.phys.query_steps
    w0 = LV.init_state(rng, n * B, N)
    Cr, Mr = np.repeat(C, B, 0), np.repeat(M, B, 0)
    if store_only_lr is not None:
        fin, _ = store_only_lr._settle_store_only(w0, org, rng, steps, Cr, Mr)
    else:
        fin, _ = LV.settle_raw(w0, org, rng, steps, Cr, Mr)
    return LV.mouth_scores(fin, codes).reshape(n, B, -1).mean(1).argmax(1)


def main():
    path = sys.argv[1]
    n_obs = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    world, sets = suite_sets(suite, seed)
    codes, B = world.action_codes, lr.reps
    Tr = getattr(lr, "T_rule", None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    h = np.arange(org.N)[org.body.hidden]
    n_acc = np.asarray(lr.n_acc, dtype=int)
    o_regs = replace(org, T=R * Tr, body=replace(org.body, lam=3.0))
    out = {"state": os.path.basename(path), "suite": suite, "seed": seed, "read_margin": float(lr.READ_MARGIN),
           "theta_new": float(lr.theta_new), "summary": {}, "rows": {}}
    t0 = time.time()
    for name, cues in sets.items():
        rng = np.random.default_rng([seed, 1520, len(name)])
        C, M, T = [], [], []
        for c in cues:
            x, m = world.present(c, rng, n_obs)
            C.append(x); M.append(m); T += [world.rule[c]] * n_obs
        C, M, T = np.concatenate(C), np.concatenate(M), np.array(T)
        G0 = lambda: np.random.default_rng([seed, 1521])  # noqa: E731
        aQ = np.asarray(lr.respond(org, None, C, M, world, rng=G0()))
        aZ = np.asarray(lr.respond__V010z(org, None, C, M, world, rng=G0()))
        aY = np.asarray(lr.respond__V010y(org, None, C, M, world, rng=G0()))
        cr = consolidated_rows(lr, C, M)
        ad, _, fam = GR2.drive_gated_read(org, lr, C, M, codes, np.random.default_rng([seed, 1522]), THETA, G, r=R)
        drv = GR2.register_drive(org, lr, C, M)
        w_d = drv.argmax(1)
        known = fam >= THETA
        reg_exc = fam - np.array([LV.S_law(max(int(n_acc[w]), 1)) for w in w_d])
        s_u3 = settle_answers(org, np.random.default_rng([seed, 1631]), B, C, M, codes, store_only_lr=lr)
        r_only = settle_answers(o_regs, np.random.default_rng([seed, 1633]), B, C, M, codes)
        oracle = ad.copy()
        oracle[cr["t_read"]] = s_u3[cr["t_read"]]
        ok = lambda a: (a == T)  # noqa: E731
        summ = {"n": int(len(T)), "routed": float(ok(aQ).mean()), "V010z": float(ok(aZ).mean()),
                "V010y": float(ok(aY).mean()), "drive": float(ok(ad).mean()), "store_u3": float(ok(s_u3).mean()),
                "regs_only": float(ok(r_only).mean()), "oracle_tread": float(ok(oracle).mean()),
                "known": int(known.sum()), "t_read": int(cr["t_read"].sum()),
                "t_read_known": int((cr["t_read"] & known).sum())}
        for mg in MARGINS:
            tp = known & np.isfinite(cr["e_c"]) & (np.nan_to_num(cr["e_c"], nan=-9.0) > reg_exc + mg)
            a = ad.copy()
            a[tp] = s_u3[tp]
            summ[f"phys_{mg:g}"] = float(ok(a).mean())
            summ[f"phys_{mg:g}_rows"] = int(tp.sum())
        gap = ok(aQ) & ~ok(ad)
        rev = ok(ad) & ~ok(aQ)
        summ["gap_rows"] = int(gap.sum())
        summ["gap_t_read"] = int((gap & cr["t_read"]).sum())
        summ["gap_V010z_right"] = int((gap & ok(aZ)).sum())
        summ["gap_known"] = int((gap & known).sum())
        summ["gap_store_right"] = int((gap & ok(s_u3)).sum())
        summ["rev_rows"] = int(rev.sum())
        summ["rev_t_read"] = int((rev & cr["t_read"]).sum())
        out["summary"][name] = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in summ.items()}
        out["rows"][name] = {"T": T.tolist(), "routed": aQ.tolist(), "V010z": aZ.tolist(), "V010y": aY.tolist(),
                             "drive": ad.tolist(), "store_u3": s_u3.tolist(), "regs_only": r_only.tolist(),
                             "t_read": cr["t_read"].astype(int).tolist(), "m_c": np.round(cr["m_c"], 4).tolist(),
                             "n_c": cr["n_c"].tolist(), "e_c": [None if not np.isfinite(v) else round(float(v), 4) for v in cr["e_c"]],
                             "x_r": [None if not np.isfinite(v) else round(float(v), 4) for v in cr["x_r"]],
                             "fam": np.round(fam, 4).tolist(), "w_d": w_d.tolist(), "n_acc_w": n_acc[w_d].tolist(),
                             "reg_exc": np.round(reg_exc, 4).tolist(), "cue": np.repeat(np.arange(len(cues)), n_obs).tolist()}
    out["secs"] = round(time.time() - t0, 1)
    dst = os.path.join(V09, "artifacts", "dev", f"probe_d163_{os.path.basename(path).replace('.pkl', '')}.json")
    json.dump(out, open(dst + ".tmp", "w"))
    os.replace(dst + ".tmp", dst)
    print(json.dumps({"state": out["state"], "summary": out["summary"], "secs": out["secs"]}))


if __name__ == "__main__":
    main()
