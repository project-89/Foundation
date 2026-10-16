#!/usr/bin/env python3
"""d132 probe on a saved trained state (snap_states.py): where does the physics lose what the controller's records hold,
and could the registers address a cue by their own competition?

Per eval-style observation of every TRAINED cue:
  DECOMPOSITION (the learner unchanged):
    final    lr.respond: the learner's full physics read
    nb       the notebook twin's answer (twin_notebook.NotebookTwinU3: nearest labelled memory, size-aware)
    addr     the digital address: argmax key match over carved & committed registers; addr_ok = its recorded action is
             right (an address to a register that holds the right answer)
    reg      gated read of the addressed register (engage = quench + disconnect the others, organ off), as respond does;
             reg_true = it says its own recorded action; reg_ok = right
    store    the slow store alone (_settle_store_only); store_ok
  FREE COMPETITION (no quench, no disconnection: only the body's own inhibition), per variant (lam, clamp, organ):
    winner   per noise replica, argmax over registers of module power A_m = sum_k |w_k|^2 at the end of the settle
    agree    winner == the digital address;  own = the winner's recorded action is right
    margin   (A_1 - A_2) / A_1;  n_active = registers with A_m > 0.5 A_1
    free_ok  the action decoded from L (pooled over replicas)
Per observation of an UNTRAINED cue ('B'): max key match and max module power, for novelty AUCs.
Output: v09/artifacts/dev/probe_d132_<state>.json (summary) and .jsonl (rows).
argv: STATE_PKL [N_OBS (default 6)]   (PYTHONPATH must include v15; run from v09)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import contextlib, json, pickle, sys, time  # noqa: E401,E402
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import learner_v015 as LV  # noqa: E402  (sets up the body/world module paths)
import organism_w1 as ow  # noqa: E402
import suites_v013 as S13  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
from twin_notebook import NotebookTwinU3  # noqa: E402

# (lam, clamp, organ on, hidden-quiet start). lam is capped at 8: explicit Euler needs dt * |mu_eff| < 2, and
# |mu_eff| = 0.2 + 2 lam A_win; with transients above A_win ~ 6 the integrator leaves its stable range.
# d132 smoke (capacity 101): lam 8 diverged (module power pinned at the amplitude clip, 72), so lam <= 3 here.
# 5th element: SYNAPTIC SCALING of the keys. The L1 law says a key averaged over n presentations matches a fresh
# presentation of its own stimulus at S(n) (L1Law.lean sLaw), so a mature register out-drives a young one on a raw
# match (rawRead_prefers_larger). Scaling register m's sensory coupling rows by S(1)/S(n_m) keeps the expected own
# drive constant in n: the ratio read m / S(n), unbiased under the same-stimulus hypothesis like the notebook's
# m - S(n). Physically a homeostatic rescaling of a register's input couplings (synaptic scaling).
VARIANTS = [(1.0, 96.0, False, False, False), (2.0, 96.0, False, False, False), (3.0, 96.0, False, False, False),
            (1.0, 12.0, False, False, False), (3.0, 12.0, False, False, False), (1.0, 96.0, True, False, False),
            (2.0, 96.0, True, False, False), (3.0, 96.0, True, False, False), (3.0, 96.0, False, True, False),
            (3.0, 96.0, True, True, False), (1.0, 96.0, False, False, True), (2.0, 96.0, False, False, True),
            (1.0, 96.0, True, False, True), (2.0, 96.0, True, False, True)]


def vkey(v):
    return (f"lam{v[0]:g}_clamp{v[1]:g}_{'organ' if v[2] else 'noorgan'}{'_quiet' if v[3] else ''}"
            f"{'_scaled' if v[4] else ''}")


def scaled_C(org, lr, regs):
    """Key rows (sensory -> register couplings) of register m scaled by S(1)/S(n_m), n_m = its key-update count."""
    C = org.C.copy()
    P = np.arange(16)
    for m, u in enumerate(regs):
        n = int(lr.n_acc[m]) if lr.n_acc is not None else 0
        c = LV.S_law(1) / LV.S_law(max(n, 1))
        C[np.ix_(u, P)] *= c
        C[np.ix_(P, u)] *= c
    return C


def auc(pos, neg):
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    if not len(pos) or not len(neg):
        return None
    gt = (pos[:, None] > neg[None, :]).mean() + 0.5 * (pos[:, None] == neg[None, :]).mean()
    return float(gt)


def nb_answer(lr, c1, m1):
    mem = NotebookTwinU3._nb_centroids(lr)
    if not mem:
        return None
    u = LV.unit_obs(c1[0], m1[0])
    s = [abs(np.vdot(c, u)) - LV.S_law(n) for c, n, a in mem]
    return int(mem[int(np.argmax(s))][2])


def main():
    path = sys.argv[1]
    n_obs = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    if suite == "capacity":
        world = make_bandit_world(seed, n_a=24)
        trained = world.cues("A")
    elif suite == "similar14":
        world, _ = S13.similar_world(seed, 0.8)
        trained = world.cues("A") + world.cues("S")
    else:
        raise SystemExit(f"unsupported suite {suite}")
    novel = world.cues("B")
    codes, B, N, steps = world.action_codes, lr.reps, org.N, org.phys.query_steps
    regs = lr._regs(org)
    live = np.flatnonzero(lr.carved & lr.committed)
    act = getattr(lr, "mem_action", {}) or {}
    rng = np.random.default_rng([seed, 1320])
    rows, t0 = [], time.time()
    Cs = scaled_C(org, lr, regs)
    orgs = {v: replace(org, body=replace(org.body, lam=v[0]), phys=replace(org.phys, clamp_strength=v[1]),
                       C=(Cs if v[4] else org.C)) for v in VARIANTS}

    def free(v, c1, m1, r2):
        o = orgs[v]
        ctx = contextlib.nullcontext() if v[2] else LV.organ_off(o)
        w0 = LV.init_state(r2, B, N)
        if v[3]:
            w0[:, org.body.hidden] = 0.0                                          # registers start quiet
        with ctx:
            fin, _ = LV.settle_raw(w0, o, r2, steps, np.repeat(c1, B, 0), np.repeat(m1, B, 0))
        A = np.stack([(np.abs(fin[:, u]) ** 2).sum(1) for u in regs], axis=1)            # (B, n_regs)
        srt = np.sort(A, axis=1)
        win = A.argmax(1)
        return {"win": [int(x) for x in win], "Amax": [round(float(x), 3) for x in srt[:, -1]],
                "A_mean": [round(float(x), 3) for x in A.mean(0)],
                "margin": [round(float(x), 3) for x in (srt[:, -1] - srt[:, -2]) / np.maximum(srt[:, -1], 1e-12)],
                "n_active": [int(x) for x in (A > 0.5 * srt[:, -1:]).sum(1)],
                "ans": int(LV.mouth_scores(fin, codes).mean(0).argmax())}

    for c in trained + novel:
        is_tr = c in trained
        noisy, mask = world.present(c, rng, n_obs)
        for i in range(n_obs):
            c1, m1 = noisy[i:i + 1], mask[i:i + 1]
            r2 = np.random.default_rng([seed, 1321, c, i])
            km = np.array([lr.key_match(org, c1, m1, regs[w]) for w in live]) if live.size else np.zeros(0)
            row = {"cue": int(c), "trained": is_tr, "rule": int(world.rule[c]),
                   "km_max": round(float(km.max()), 4) if km.size else 0.0,
                   "km_all": [round(float(lr.key_match(org, c1, m1, regs[w])), 4) for w in range(len(regs))]}
            w = int(live[int(km.argmax())]) if km.size else -1
            row["addr"], row["addr_act"] = w, (None if w < 0 else act.get(w))
            if is_tr:
                mc, kc = lr._consol_best(c1, m1) if getattr(lr, "consol", None) else (0.0, None)
                t_read = False
                if kc is not None and mc >= lr.theta_new:                 # respond__V014q3's slow-store decision
                    u = LV.unit_obs(c1[0], m1[0])
                    x_r = max((abs(np.vdot(cc, u)) - LV.S_law(n) for cc, n in lr._read_centroids()), default=-1.0)
                    t_read = bool(mc - LV.S_law(len(lr.consol[kc]["ex"])) > x_r + lr.READ_MARGIN)
                row["path"] = "slow_store" if t_read else "register"
                row["consol_act"] = int(lr.consol[kc]["action"]) if kc is not None else None
                row["final"] = int(lr.respond(org, None, c1, m1, world, reps=1, rng=np.random.default_rng([seed, 1322, c, i]))[0])
                row["nb"] = nb_answer(lr, c1, m1)
                if w >= 0:
                    with LV.organ_off(org):
                        fin, _ = LV.settle_gated(LV.init_state(r2, B, N), org, r2, steps, np.repeat(c1, B, 0), np.repeat(m1, B, 0),
                                                 mu_extra=lr.engage(org, regs, w))
                    row["reg"] = int(LV.mouth_scores(fin, codes).mean(0).argmax())
                fin, _ = lr._settle_store_only(LV.init_state(r2, B, N), org, r2, steps, np.repeat(c1, B, 0), np.repeat(m1, B, 0))
                row["store"] = int(LV.mouth_scores(fin, codes).mean(0).argmax())
                row["free"] = {vkey(v): free(v, c1, m1, r2) for v in VARIANTS}
            else:
                row["free"] = {vkey(v): free(v, c1, m1, r2) for v in VARIANTS[:1] + VARIANTS[3:4]}
            rows.append(row)
    secs = round(time.time() - t0, 1)

    tr = [r for r in rows if r["trained"]]
    nv = [r for r in rows if not r["trained"]]
    f = lambda xs: float(np.mean(xs)) if len(xs) else None  # noqa: E731
    S = {"state": os.path.basename(path), "suite": suite, "seed": seed, "n_obs": n_obs, "n_trained_obs": len(tr),
         "n_live": int(live.size), "secs": secs}
    S["acc_final"] = f([r["final"] == r["rule"] for r in tr])
    S["acc_notebook"] = f([r["nb"] == r["rule"] for r in tr])
    S["addr_ok"] = f([r["addr_act"] == r["rule"] for r in tr])
    S["reg_ok"] = f([r.get("reg") == r["rule"] for r in tr])
    S["reg_true"] = f([r.get("reg") == r["addr_act"] for r in tr if r["addr"] >= 0])
    S["store_ok"] = f([r["store"] == r["rule"] for r in tr])
    err = [r for r in tr if r["final"] != r["rule"]]
    dec = {"n_final_errors": len(err)}
    for r in err:
        if r["path"] == "slow_store":
            k = "slow_store_routed_to_wrong_memory" if r["consol_act"] != r["rule"] else "slow_store_misexpresses_right_memory"
        elif r["addr_act"] != r["rule"]:
            k = "register_address_to_wrong_memory"
        elif r.get("reg") != r["addr_act"]:
            k = "register_misexpresses_its_label"
        else:
            k = "register_path_other"
        dec[k] = dec.get(k, 0) + 1
    S["path_slow_store_frac"] = f([r["path"] == "slow_store" for r in tr])
    S["acc_final_by_path"] = {p: f([r["final"] == r["rule"] for r in tr if r["path"] == p]) for p in ("register", "slow_store")}
    dec["notebook_right_on_final_errors"] = int(sum(r["nb"] == r["rule"] for r in err))
    S["final_error_decomposition"] = dec
    fc = {}
    for v in VARIANTS:
        k = vkey(v)
        xs = [r["free"][k] for r in tr]
        agree = [wi == r["addr"] for r, x in zip(tr, xs) for wi in x["win"]]
        own = [act.get(wi) == r["rule"] for r, x in zip(tr, xs) for wi in x["win"]]
        modal = [max(x["win"].count(wi) for wi in set(x["win"])) / len(x["win"]) for x in xs]
        fc[k] = {"agree_with_digital": f(agree), "winner_holds_right_answer": f(own), "replica_consistency": f(modal),
                 "free_read_ok": f([x["ans"] == r["rule"] for r, x in zip(tr, xs)]),
                 "margin_median": float(np.median([m for x in xs for m in x["margin"]])),
                 "n_active_mean": f([n for x in xs for n in x["n_active"]]),
                 "Amax_median": float(np.median([a for x in xs for a in x["Amax"]]))}
    S["free_competition"] = fc
    nov = {"digital_km_auc": auc([r["km_max"] for r in tr], [r["km_max"] for r in nv])}
    for v in VARIANTS[:1] + VARIANTS[3:4]:
        k = vkey(v)
        nov[f"physical_Amax_auc_{k}"] = auc([np.mean(r["free"][k]["Amax"]) for r in tr], [np.mean(r["free"][k]["Amax"]) for r in nv])
    S["novelty"] = nov
    if suite == "similar14":
        for grp in ("A", "S"):
            g = [r for r in tr if r["cue"] in world.cues(grp)]
            S[f"{grp}_acc_final"], S[f"{grp}_acc_notebook"] = f([r["final"] == r["rule"] for r in g]), f([r["nb"] == r["rule"] for r in g])
            S[f"{grp}_addr_ok"], S[f"{grp}_store_ok"] = f([r["addr_act"] == r["rule"] for r in g]), f([r["store"] == r["rule"] for r in g])
    out = os.path.join(V09, "artifacts", "dev", f"probe_d132_{os.path.basename(path).replace('.pkl', '')}")
    json.dump(S, open(out + ".json", "w"), indent=1, default=float)
    with open(out + ".jsonl", "w") as fh:
        for r in rows:
            fh.write(json.dumps(r, default=int) + "\n")
    print(json.dumps(S, indent=1, default=float))


if __name__ == "__main__":
    main()
