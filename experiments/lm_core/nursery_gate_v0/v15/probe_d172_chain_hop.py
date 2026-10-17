#!/usr/bin/env python3
"""d172: why the physical read (DI_KW_V3, d171) loses the chain suite (R6: chained x -> a 0.23 vs U3 0.98), and a
physical hop.

U3 answers a chained cue x with the controller's HOP (respond__V010): x is unfamiliar to the dense store's prototypes,
so the controller engages the best-matching carved register (the one phase A' wrote by observation: x -> o's pattern on
the output layer L), settles with every other register disconnected and the store off, reads L's phase pattern p and,
if p is familiar, answers the read of p (o -> a). The observation-written registers are carved but never committed
(commits come from rewarded successes only), so the physical read (committed registers qualify) sends x to the novel
branch, which knows nothing of the chain.

Modes (run from v09, PYTHONPATH=../v15):
  snap SEED [CLASS_SPEC]   train the chain suite's CHAIN variant exactly as gate_w1.suite_chain does (tag 70: observe
                           x -> o, then reward o -> a), save to artifacts/v015_states/d172_chain/<Class>_CHAIN_<seed>.pkl
                           and print the suite's two accuracies (a reproduction check against the dev JSON)
  probe STATE_PKL          per-presentation attribution (U3's hop, register status and drives) and the read variants
                           on the suite's own presentations (gate_w1.evaluate streams); writes
                           artifacts/dev/probe_d172_<state>.json
NURSERY_F_SITE: as in probe_d167."""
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
if os.environ.get("NURSERY_F_SITE"):
    _a, _b = os.environ["NURSERY_F_SITE"].split("/")
    LV.F_SITE = float(_a) / float(_b)
import organism_w1 as ow  # noqa: E402
import gated_read as GR2  # noqa: E402

STATES = os.path.join(V09, "artifacts", "v015_states", "d172_chain")
DI_KW_V3 = dict(theta=0.5, g=0.25, r=2.0, r_fam=2.0, margin=0.05, index=True, committed_only=True, excess_wta=0.05,
                reg_count="own", index_keys="phys")


def snap(seed, spec, per_cue=96):
    import run_v014_dev as R
    G = R.G13.G
    arm = R.arm_for(spec)
    world = G.make_chain_world(seed)
    org, lr = G.build(arm, "native", seed, 70)
    rng, rr = np.random.default_rng([seed, 7, 70]), np.random.default_rng([seed, 8, 70])
    G.train(lr, org, world, world.cues("x"), per_cue, rng, rr, False, observe=True)
    G.train(lr, org, world, world.cues("o"), per_cue, rng, rr, False)
    os.makedirs(STATES, exist_ok=True)
    pk = os.path.join(STATES, f"{spec.split(':')[1]}_CHAIN_{seed}.pkl")
    with open(pk + ".tmp", "wb") as f:
        pickle.dump({"org": org.checkpoint_bytes(), "lr": pickle.dumps(lr, protocol=5), "class": spec,
                     "suite": "chain_CHAIN", "seed": seed, "per_cue": per_cue, "F_SITE": float(LV.F_SITE)}, f, protocol=5)
    os.replace(pk + ".tmp", pk)
    acc_x, _ = G.evaluate(lr, org, world, "x", 0)
    acc_o, _ = G.evaluate(lr, org, world, "o", 1)
    print(json.dumps({"state": pk, "chained_x_to_a": acc_x, "B_prime_o_to_a": acc_o}), flush=True)


def settle_L(org, lr, rng, C, M, T, lam, connected):
    """One settle per presentation (lr.reps replicas) with dense coupling T and only the `connected` registers' units
    attached (None: all); returns each presentation's output-layer phase pattern (the circular mean over replicas)
    and its mouth answer."""
    B, N = lr.reps, org.N
    Cc = np.array(org.C, copy=True)
    if connected is not None:
        regs = lr._regs(org)
        keep = set(u for w in connected for u in np.atleast_1d(regs[w]).tolist())
        drop = np.array(sorted(set(np.arange(N)[org.body.hidden].tolist()) - keep), dtype=int)
        if drop.size:
            Cc[drop, :] = 0.0
            Cc[:, drop] = 0.0
    o = replace(org, C=Cc, T=T, body=replace(org.body, lam=lam))
    n = C.shape[0]
    fin, _ = LV.settle_raw(LV.init_state(rng, n * B, N), o, rng, org.phys.query_steps, np.repeat(C, B, 0),
                           np.repeat(M, B, 0))
    p = np.angle(np.exp(1j * np.angle(fin[:, LV.L])).reshape(n, B, -1).mean(1))
    return p, None


def hop_read(org, lr, C, M, codes, rng, beat1="best", theta_hop=0.5, kw=DI_KW_V3):
    """The physical read with a RE-ENTRANT BEAT. Beat 0 is drive_index_read. A presentation it sends to the novel
    branch (no committed register qualifies, no index claim) gets a first beat with the dense store off and the carved
    registers chosen by `beat1` attached ("best": the carved register with the strongest input current, a WTA on
    currents; "q": every carved register whose current reaches theta_hop; "all": every carved register); the output
    layer's settled phase pattern p is re-entered on the sensory layer (all 16 sites) and read again by drive_index_read
    when p drives a committed register to theta (kw["theta"]); otherwise the novel answer stands.
    Returns (answers, stats)."""
    ans, br = GR2.drive_index_read(org, lr, C, M, codes, rng, **kw)
    drv_all = GR2.register_drive(org, lr, C, M)
    com = np.asarray(lr.carved, bool) & np.asarray(lr.committed, bool)
    carved = np.asarray(lr.carved, bool)
    qual = ((drv_all >= kw["theta"]) & com[None, :]).any(1)
    # the rows drive_index_read answered from the novel branch: no committed register qualifies and no index claim
    # (index claims need consolidated memories; the chain suite has none, the check below covers the general case)
    _, e_c = GR2.index_claims_phys(org, lr, C, M) if kw.get("index_keys") == "phys" else GR2.index_claims(lr, C, M)
    nov = np.flatnonzero(~qual & ~np.isfinite(e_c))
    st = {"novel_rows": int(nov.size), "hop_tried": 0, "hop_taken": 0, "p_drive": []}
    if not nov.size or not carved.any():
        return ans, st
    groups = {}
    for i in nov:
        d = np.where(carved, drv_all[i], -np.inf)
        if beat1 == "best":
            keep = (int(d.argmax()),)
        elif beat1 == "q":
            keep = tuple(np.flatnonzero(d >= theta_hop).tolist())
        else:
            keep = tuple(np.flatnonzero(carved).tolist())
        if keep:
            groups.setdefault(keep, []).append(i)
    for keep, rows in groups.items():
        rows = np.array(rows)
        st["hop_tried"] += int(rows.size)
        p, _ = settle_L(org, lr, rng, C[rows], M[rows], np.zeros_like(org.T), kw.get("lam", 3.0), keep)
        Mp = np.ones_like(p, dtype=bool)
        dp = GR2.register_drive(org, lr, p, Mp)
        dpc = np.where(com[None, :], dp, -np.inf).max(1)
        st["p_drive"] += [round(float(x), 3) for x in dpc]
        take = dpc >= kw["theta"]
        if take.any():
            a2, _ = GR2.drive_index_read(org, lr, p[take], Mp[take], codes, rng, **kw)
            ans[rows[take]] = a2
            st["hop_taken"] += int(take.sum())
    return ans, st


def probe(path):
    import gate_v013 as G13
    G = G13.G
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed = int(d["seed"])
    world = G.make_chain_world(seed)
    codes = world.action_codes
    out = {"state": os.path.basename(path), "seed": seed, "F_SITE": float(LV.F_SITE), "sets": {}}
    regs = lr._regs(org)
    out["registers"] = {"carved": np.flatnonzero(lr.carved).tolist(), "committed": np.flatnonzero(lr.carved & lr.committed).tolist(),
                        "n_acc": [int(x) for x in lr.n_acc]}
    t0 = time.time()
    for which, key in (("x", 0), ("o", 1)):
        rng = np.random.default_rng([G.EVAL_SEED, key])
        C, M, T, ids = [], [], [], []
        for c in world.cues(which):
            x, m = world.present(c, rng, G.EVAL_REPS)
            C.append(x); M.append(m); T += [world.rule[c]] * G.EVAL_REPS; ids += [c] * G.EVAL_REPS
        C, M, T = np.concatenate(C), np.concatenate(M), np.array(T)
        res = {}
        h0 = getattr(lr, "hops", 0)
        u3 = np.asarray(lr.respond(org, None, C, M, world, rng=np.random.default_rng([G.EVAL_SEED, 2, key])))
        res["u3"] = float((u3 == T).mean())
        res["u3_hops"] = int(getattr(lr, "hops", 0) - h0)
        drv = GR2.register_drive(org, lr, C, M)
        com = np.asarray(lr.carved, bool) & np.asarray(lr.committed, bool)
        unc = np.asarray(lr.carved, bool) & ~com
        res["drive_committed_max"] = [round(float(x), 3) for x in np.where(com[None, :], drv, -1).max(1)[::G.EVAL_REPS]]
        res["drive_uncommitted_max"] = [round(float(x), 3) for x in np.where(unc[None, :], drv, -1).max(1)[::G.EVAL_REPS]]
        res["best_carved"] = [int(x) for x in np.where(lr.carved[None, :], drv, -1).argmax(1)[::G.EVAL_REPS]]
        a, br = GR2.drive_index_read(org, lr, C, M, codes, np.random.default_rng([seed, 1722]), **DI_KW_V3)
        res["v3"] = float((a == T).mean()); res["v3_branches"] = br
        for b1 in ("best", "q", "all"):
            a, br = GR2.drive_index_read(org, lr, C, M, codes, np.random.default_rng([seed, 1723]), hop=b1, **DI_KW_V3)
            res[f"hop_{b1}"] = float((a == T).mean()); res[f"hop_{b1}_branches"] = br
            _, st = hop_read(org, lr, C, M, codes, np.random.default_rng([seed, 1723]), beat1=b1)
            res[f"hop_{b1}_stats"] = {k: (v if k != "p_drive" else v[::G.EVAL_REPS]) for k, v in st.items()}
        out["sets"][which] = res
        print(which, json.dumps({k: v for k, v in res.items() if not isinstance(v, list)}), flush=True)
    out["secs"] = round(time.time() - t0, 1)
    od = os.path.join(V09, "artifacts", "dev")
    os.makedirs(od, exist_ok=True)
    name = os.path.join(od, f"probe_d172_{os.path.basename(path).replace('.pkl', '')}.json")
    json.dump(out, open(name, "w"), indent=1, default=float)
    print(name, out["secs"], flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "snap":
        snap(int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else "learner_v015:NurseryV015U3")
    else:
        probe(sys.argv[2])
