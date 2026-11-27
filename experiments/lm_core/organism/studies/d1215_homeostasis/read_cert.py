"""11.215: THE READ CERTIFICATE, MEASURED (DESIGN 11.215, lines H-BOUND and H-READ). For one run of the depth law's
probe (studies/d1213_law/run_probe.py): its trained organism (RUN.final.pkl, pickled before the run's own evaluation
under PROBE_FINAL_PKL), its JSON (RUN.json) and its trace (RUN.json.trace.npz).

- H-BOUND: every hidden unit's coupling column to the mouth, ||C[mouth, k]||, is at most answer_bound (+1e-9). Also
  counted: the units at the bound (within 1e-6), by slot role.
- THE REPLAY: run_probe.evaluate_copy's NORMAL pass on the pickled organism, with the same presentations and
  evaluation streams. Every TARGET recall's 800-step window is traced with recall_trace.py's hook (DESIGN 11.214):
  record_every only copies the state; the noise and the dynamics are unchanged. VALIDITY: the replay's rows (context,
  target, winner, action, ok) equal the run's own evaluation rows (the trace's ck{PER_COMBO}_rows).
- ROLES. A slot's role is the position it was the race's winner at most often in training (the trace's "pres"):
  context, filler or target. A unit is (class = context mod 4, target). Its OWNER is its most frequent right-answering
  winner in the evaluation.
- PER OWNER RECALL, before any filler slot lights: the winner's smallest power P_rec and the mouth's largest norm
  M_rec. Also recorded: whether any filler slot lights in the window, and whether a slot other than the winner is lit
  at the window's end.
- KEY CURRENTS: each filler slot unit's |K e^{i theta}| at the target cues (K = C[unit, sensory]; theta the clean cue
  code). H is their largest.
- THE CERTIFICATE PER RECALL (MouthCapture.column_capped_held_out, unit by unit): every filler unit k, with its own
  key current H_k at the recall's target and its own column kappa_k, has H_k + kappa_k M_rec <= r_th 8 (P_rec - LIT),
  with r_th = 0.525731 (the lower root of r^4 - r^2 + 1/5) and LIT the organism's lit threshold. Reported: the share of
  owner recalls it certifies, the smallest margin, the looser pairing (the largest H with the largest column), and the
  budget at the 5% winner power and the 95% mouth norm.
usage: read_cert.py RUN.json [SNAPSHOT_STUDIES]   (writes RUN.json.cert.json; importable: certify(run_json, studies))"""
import collections
import json
import os
import pickle
import sys
import time

import numpy as np

RT = float(np.sqrt((1.0 - np.sqrt(1.0 - 0.8)) / 2.0))      # the switching amplitude, 0.525731
EVERY = 8


def certify(run_json, studies=None, rp=None, *, allow_legacy_pickle=False, check_bank_target=True):
    """rp: the depth law's probe module (run_probe.py's own module when called from inside it); otherwise imported
    from STUDIES/d1213_law (its imports install the vocabulary world).
    allow_legacy_pickle: False by default (E5); set True ONLY when certifying pre-Part-B archived pickles.
    check_bank_target: True by default (E2/E5); asserts pickle substrate.bank_target matches run JSON extra."""
    t0 = time.time()
    if rp is None:
        if studies is not None:
            sys.path.insert(0, os.path.join(studies, "d1213_law"))
        import run_probe as rp
    hw = rp.hw
    r = json.load(open(run_json))
    seed, K, depth, per_combo = int(r["seed"]), int(r["K"]), int(r["depth"]), int(r["per_combo"])
    kappa_rule = (r.get("extra") or {}).get("answer_bound")
    expected_bt = (r.get("extra") or {}).get("bank_target", "monopole")
    pkl = run_json[:-len(".json")] + ".final.pkl" if run_json.endswith(".json") else run_json + ".final.pkl"
    tz = np.load(run_json + ".trace.npz", allow_pickle=True)
    world, fillers = hw.make_history_world(seed, K, depth, 2, width=64)
    contexts, targets = list(range(K)), list(range(K, K + 2))
    combos = [(c, t) for c in contexts for t in targets]
    ev = pickle.load(open(pkl, "rb"))
    if "bank_target" not in getattr(ev.substrate, "__dict__", {}):
        if allow_legacy_pickle:
            ev.substrate._allow_legacy_bank_target = True
        else:
            raise ValueError(
                f"Pickle {pkl} is missing explicit substrate.bank_target (E5); "
                "pass allow_legacy_pickle=True only for pre-Part-B archived pickles"
            )
    actual_bt = ev.substrate.__dict__.get("bank_target", "monopole")
    if check_bank_target and actual_bt != expected_bt:
        raise ValueError(
            f"bank_target mismatch in read_cert (E2/E5): pickle has {actual_bt!r}, run JSON expects {expected_bt!r}"
        )
    body = ev.body
    first, R, W = body.first_hidden, body.registers, body.width
    per = (body.n_units - first) // R
    mouth = np.asarray(ev._mouth_units)
    C = body.C
    codes = np.exp(1j * np.asarray(ev.action_codes, float))
    codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)
    nA = codes.shape[0]
    # ---- roles (training presentations: trial, position, cue, winner, 1) ----------------------------------------------
    p = np.asarray(tz["pres"])
    rc = collections.defaultdict(collections.Counter)
    for q in range(len(p)):
        rc[int(p[q, 3])][0 if p[q, 1] == 0 else (2 if p[q, 1] == depth else 1)] += 1
    role = {h: c.most_common(1)[0][0] for h, c in rc.items()}
    fill = np.array([role.get(s, -1) == 1 for s in range(R)])
    # ---- H-BOUND: every hidden unit's mouth column ------------------------------------------------------------------
    hidden = np.arange(first, body.n_units)
    cols = np.linalg.norm(C[np.ix_(mouth, hidden)], axis=0).reshape(R, per)
    bound = {"max_column": float(cols.max()), "rule": kappa_rule,
             "holds": bool(kappa_rule is None or cols.max() <= float(kappa_rule) + 1e-9)}
    if kappa_rule is not None:
        at = np.abs(cols - float(kappa_rule)) < 1e-6
        names = {0: "context", 1: "filler", 2: "target", -1: "unused"}
        bound["units_at_bound"] = {names[k]: int(at[[role.get(s, -1) == k for s in range(R)]].sum())
                                   for k in names}
    fill_cols = cols[fill]
    kappa = float(fill_cols.max()) if fill.any() else 0.0
    rnames = {0: "context", 1: "filler", 2: "target", -1: "unused"}
    roles = np.array([role.get(s, -1) for s in range(R)])
    bound["max_column_by_role"] = {rnames[k]: (float(cols[roles == k].max()) if (roles == k).any() else None)
                                   for k in rnames}
    # the loop below the threshold is a population sum (scale/REPORT.md): per action b, the filler units' summed
    # squared overlap with b's code, sum_k |c_b^H A_k|^2 (the top singular value squared of their stacked answers on b)
    Af = C[np.ix_(mouth, np.concatenate([body.register_units(int(s_)) for s_ in np.flatnonzero(fill)]))] \
        if fill.any() else np.zeros((len(mouth), 0))
    bound["filler_sum_sq_by_action"] = [float(v) for v in (np.abs(codes.conj() @ Af) ** 2).sum(axis=1)]
    # ---- key currents of filler units at the target cues ------------------------------------------------------------
    # per filler unit (in slot order, `per` units each): its key current at each target cue and its own mouth column
    fidx = np.flatnonzero(fill)
    unit_cols = cols[fidx].reshape(-1) if fill.any() else np.zeros(0)
    Hk = {}
    for t in targets:
        cue = np.exp(1j * np.asarray(world.cue_codes[t], float))
        Hk[t] = (np.concatenate([np.abs(C[np.ix_(body.register_units(int(s)), np.arange(W))] @ cue) for s in fidx])
                 if fill.any() else np.zeros(0))
    H = max((float(v.max()) for v in Hk.values() if len(v)), default=0.0)
    # ---- the replay, with the target recalls traced ----------------------------------------------------------------
    def summary(states):
        s = np.asarray(states).reshape(-1, body.n_units)
        pw = (np.abs(s[:, first:]) ** 2).reshape(len(s), R, per).sum(axis=2)
        m = s[:, mouth]
        return np.concatenate([pw, np.abs(m @ codes.conj().T), (np.abs(m) ** 2).sum(axis=1, keepdims=True)], axis=1)

    orig = ev._clamped_window
    flag = {"on": False, "traj": None}

    def traced(cue, mask, target=None, nudge=0.0, rng=None):
        if not flag["on"] or target is not None:
            return orig(cue, mask, target, nudge, rng)
        quench = ev.search_quench.copy()
        tm = ev.timing
        start = ev.substrate.state.copy()
        a = ev.substrate.run(tm.recall - tm.record, cue, mask, target, nudge, excitability_offset=quench, rng=rng,
                             record_every=EVERY)
        samples = ev.substrate.run(tm.record, cue, mask, target, nudge, excitability_offset=quench, rng=rng,
                                   record_every=tm.record_every)
        flag["traj"] = (summary(start), summary(a), summary(samples))
        return ev.substrate.state.copy(), samples

    ev._clamped_window = traced
    erng = np.random.default_rng([seed, 1326])
    pairs = [combo for combo in combos for _ in range(hw.EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), [world.present(f, erng, 1) for f in fillers],
                      world.present(t, erng, 1)) for c, t in pairs]
    claims = getattr(ev, "claim_bells", 0.0) > 0.0
    rows, starts, trajs = [], [], []
    for i, ((c, t), ((cn, cm), fp, (tn, tmk))) in enumerate(zip(pairs, presentations)):
        ev.oracle_class = None
        ev.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
        for j, (f, (fn, fm)) in enumerate(zip(fillers, fp)):
            ev.respond(fn[0], fm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 2 + j]))
        if claims:
            ev._claim_decay()
        ev.oracle_class = c % 4
        rp.onset_reading(ev)
        flag["on"], flag["traj"] = True, None
        res = ev.respond(tn[0], tmk[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 1]))
        flag["on"] = False
        rows.append((c, t, int(res.register), int(res.action), int(world.reward_after(c, t, res.action))))
        s0, a, b = flag["traj"]
        starts.append(s0[0])
        trajs.append(np.concatenate([a, b], axis=0))
    ref = np.asarray(tz[f"ck{per_combo}_rows"])
    identical = bool(len(ref) == len(rows) and all(tuple(int(v) for v in ref[k, [0, 1, 3, 4, 5]]) == rows[k]
                                                    for k in range(len(rows))))
    # ---- per owner recall --------------------------------------------------------------------------------------------
    thr = float(ev.substrate.lit_threshold)
    units = [(int(x[0]) % 4, int(x[1])) for x in rows]
    win = collections.defaultdict(collections.Counter)
    for k, x in enumerate(rows):
        if x[4]:
            win[units[k]][int(x[2])] += 1
    owner = {u: c.most_common(1)[0][0] for u, c in win.items()}
    P_rec, M_rec, lit_any, other_end, ok_own, tgt = [], [], [], [], [], []
    for k, x in enumerate(rows):
        w = int(x[2])
        if owner.get(units[k]) != w:
            continue
        pw, mp = trajs[k][:, :R], trajs[k][:, R + nA]
        lit_f = (pw[:, fill] > thr).any(axis=1) if fill.any() else np.zeros(len(pw), bool)
        tf = int(np.argmax(lit_f)) if lit_f.any() else len(pw)
        pre = slice(0, max(tf, 1))
        P_rec.append(float(pw[pre, w].min()))
        M_rec.append(float(np.sqrt(max(float(starts[k][R + nA]), float(mp[pre].max())))))
        lit_any.append(bool(lit_f.any()))
        end_lit = np.flatnonzero(pw[-1] > thr)
        other_end.append(bool(any(int(s) != w for s in end_lit)))
        ok_own.append(int(x[4]))
        tgt.append(int(x[1]))
    P_rec, M_rec = np.array(P_rec), np.array(M_rec)
    budget = RT * 8.0 * (P_rec - thr)
    # per recall, every filler unit with its own key current at this target and its own column (the theorem, unit by
    # unit); and the looser pairing of the largest key current with the largest column (reported)
    lhs = np.array([float(np.max(Hk[t] + unit_cols * m)) if len(unit_cols) else 0.0 for t, m in zip(tgt, M_rec)])
    certified = lhs <= budget
    certified_loose = (H + kappa * M_rec) <= budget
    P5 = float(np.percentile(P_rec, 5)) if len(P_rec) else float("nan")
    M95 = float(np.percentile(M_rec, 95)) if len(M_rec) else float("nan")
    out = {"run": os.path.basename(run_json), "seed": seed, "depth": depth, "per_combo": per_combo,
           "bank_target": actual_bt,
           "replay_identical": identical, "target_accuracy_replay": float(np.mean([x[4] for x in rows])),
           "bound": bound, "kappa_filler_max": kappa, "H_filler_key_max": H, "lit_threshold": thr, "r_th": RT,
           "owner_recalls": int(len(P_rec)), "owner_right": float(np.mean(ok_own)) if ok_own else None,
           "share_no_filler_lit": float(1.0 - np.mean(lit_any)) if lit_any else None,
           "share_other_lit_at_end": float(np.mean(other_end)) if other_end else None,
           "c6_other_lit_at_end_count": int(sum(other_end)),
           "share_certified": float(np.mean(certified)) if len(certified) else None,
           "share_certified_loose": float(np.mean(certified_loose)) if len(certified_loose) else None,
           "min_margin": float(np.min(budget - lhs)) if len(lhs) else None,
           "winner_power_5pct": P5, "winner_power_median": float(np.median(P_rec)) if len(P_rec) else None,
           "mouth_norm_95pct": M95, "mouth_norm_max": float(M_rec.max()) if len(M_rec) else None,
           "budget_at_5_95": {"lhs": H + kappa * M95, "rhs": RT * 8.0 * (P5 - thr),
                              "holds": bool(H + kappa * M95 <= RT * 8.0 * (P5 - thr))},
           "filler_slots": int(fill.sum()), "seconds": time.time() - t0}
    with open(run_json + ".cert.json", "w") as f:
        json.dump(out, f, indent=1)
    return out


if __name__ == "__main__":
    o = certify(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(o, indent=1))
