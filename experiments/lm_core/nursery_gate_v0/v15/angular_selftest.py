#!/usr/bin/env python3
"""Self-test of angular_arms.AngularIdentityU3 on captured U3 learners (no organism run: no settle, no training).

States: v09/artifacts/v015_states/eval_capture/lean_bandit_102/s2.pkl and lean_similar14_10{1..8}/s2.pkl (U3 at the
Lean f = 11/16; V4 / d187b train identically up to the read). Each captured learner is re-classed as AngularIdentityU3
(a fresh instance with the captured __dict__, as run_v014_dev.make_build builds arms). For every committed register
with >= 3 own observations whose own centroid identifies a world cue (match >= 0.6), synthetic failures are drawn
from the W1 noise model (kappa 4, 5 of 16 sites masked) and counted only if they pass the register's REAL evidence
floor through its REAL key couplings (_evidence_match_floor, key_match). Sources:
    same     presentations of the register's own cue (a genuine rule change)        -> should be 'changed'
    near0.8  a fresh rho = 0.8 near copy per trial (code + VM(0, 2.8713) per site) -> should be split
    partner  (similar14 only) the world's real near-copy partner of the cue           -> should be split
Decisions follow _confirm_change__V014h's schedule (looks at k = 3, 4, 5 at ALPHA_EARLY, 6 at ALPHA_LATE; split first,
then the near-copy test; undecided at the late look), computed through the arm's own _two_class_p / _l1_stat /
_near_p. For a subset of trials the SAME decisions are re-made by calling the learner's real _confirm_change on a
slim copy (run_list and _cur_u set to the failures), and the outcomes are compared. Reference rates: the table's
held-out rates at each register's n (identity_tables_angular.py, typical regime) and the research toy at n = 32.
Run (bytecode writes off, so nothing is written next to the foundation-v08 sources):
    OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -I -B angular_selftest.py
Writes angular_selftest.json next to this file."""
import os
import sys

sys.dont_write_bytecode = True
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
os.environ["D158_CAPTURE"] = "0"          # capture_eval's wrappers off (we only unpickle captured learners)
import copy  # noqa: E402
import json  # noqa: E402
import pickle  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
NG = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0"
V15, V09 = os.path.join(NG, "v15"), os.path.join(NG, "v09")
CAP = os.path.join(V09, "artifacts", "v015_states", "eval_capture")
sys.path[:0] = [HERE, V15, V09, NG]

import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
from alloc_arms import TopUpWeakestRecycleU3  # noqa: E402
import angular_arms as AA  # noqa: E402
import identity_tables_angular as TB  # noqa: E402

STATES = ["lean_bandit_102"] + [f"lean_similar14_{s}" for s in range(101, 109)]
T_SAME, T_NEAR, T_PARTNER, N_INT, POOL = 300, 300, 200, 8, 40
KAPPA_NEAR08 = TB.a1_inv(0.8)
TOY_N32 = {"same": {"changed": 0.931, "split": 0.047, "undecided": 0.022},
           "near0.8": {"changed": 0.003, "split": 0.996, "undecided": 0.001}}   # identity_selected.json, angular


def checks():
    """Static integration checks: method resolution, the two D implementations agree, table constants."""
    out = {}
    A = AA.AngularIdentityU3
    out["confirm_change_is_V014h"] = A._confirm_change is LV.NurseryV015._confirm_change__V014h
    out["cons_decide_is_V014q2"] = A._cons_decide is LV.NurseryV015._cons_decide__V014q2
    out["d187b_had_U3_statistics"] = all(getattr(TopUpWeakestRecycleU3, m) is getattr(LV.NurseryV015, m)
                                         for m in ("_two_class_p", "_l1_stat", "_near_p"))
    out["arm_overrides_statistics"] = all(m in A.__dict__ for m in ("_two_class_p", "_l1_stat", "_near_p"))
    out["arm_overrides_nothing_else"] = sorted(k for k in A.__dict__ if not k.startswith("__")) == sorted(
        ["ANGULAR_RHO0", "ANGULAR_TABLE", "_angular_table", "_angular_cell", "_angular_D", "_two_class_p", "_l1_stat",
         "_near_p"])
    rng = np.random.default_rng(5)
    diffs = []
    for _ in range(200):
        n, k = int(rng.integers(3, 33)), int(rng.integers(3, 17))
        code = rng.uniform(-np.pi, np.pi, 16)
        own = TB.present(np.repeat(code[None], n, 0), rng) / np.sqrt(11)          # unit_obs rows
        fails = TB.present(np.repeat(code[None] + rng.vonmises(0, 5.3, 16), k, 0), rng) / np.sqrt(11)
        tab = AA.load_table()
        d1 = AA.angular_D(own, fails, AA.KAPPA, tab["meta"]["kappa0"])
        d2 = float(TB.angular_D(AA.phasor_sum(own), AA.phasor_sum(fails), TB.KAPPA, TB.a1_inv(0.9)))
        diffs.append(abs(d1 - d2))
    out["D_impl_max_abs_diff"] = float(max(diffs))
    m = AA.load_table()["meta"]
    out["table"] = {"path": AA.load_table()["path"], "rho0": m["rho0"], "kappa": m["kappa"], "kappa0": m["kappa0"],
                    "arm_kappa": AA.KAPPA, "learner_R1": float(LV.R1), "M_same": m["M_same"], "M_near": m["M_near"]}
    return out


def present(code, rng, shape):
    """Raw W1 presentations of one code: phases x and masks m, shape (..., 16)."""
    x = (code + rng.vonmises(0.0, TB.KAPPA_WORLD, shape + (16,)) + np.pi) % (2 * np.pi) - np.pi
    m = np.ones(shape + (16,), bool)
    idx = np.argsort(rng.random(shape + (16,)), axis=-1)[..., :TB.N_MASK]
    np.put_along_axis(m, idx, False, axis=-1)
    return x, m


def key_match_vec(K, x, m):
    """key_match__RewardSegEP (learner_v015.py:2087-2091), vectorised: mean over the register's units of
    |K_u . u| / (|K_u| |u|) with u the masked presentation phasors."""
    U = np.where(m, np.exp(1j * x), 0.0)
    num = np.abs(U @ K.T)                                           # (..., units)
    return (num / (np.linalg.norm(K, axis=1) * np.linalg.norm(U, axis=-1, keepdims=True) + 1e-12)).mean(-1)


def counted_failures(K, floor, codes, rng):
    """For each trial's source code (T, 16): the first 6 presentations whose key match passes the floor, as unit_obs
    rows (T, 6, 16); trials that cannot fill 6 from the pool are dropped."""
    x, m = present(codes[:, None, :], rng, (codes.shape[0], POOL))
    ok = key_match_vec(K, x, m) >= floor
    order = np.argsort(~ok, axis=1, kind="stable")[:, :6]
    valid = np.take_along_axis(ok, order, axis=1).all(1)
    U = np.where(m, np.exp(1j * x), 0.0) / np.sqrt(11.0)            # unit_obs: 11 sites seen in every presentation
    F = np.take_along_axis(U, order[..., None], axis=1)
    return F[valid], int((~valid).sum()), float(ok.mean())


def helper_decide(al, own, F):
    """_confirm_change__V014h's decision schedule through the arm's statistics (looks 3-6)."""
    for k in range(3, 7):
        late = k >= al.K_REV
        a = al.ALPHA_LATE if late else al.ALPHA_EARLY
        p, _ = al._two_class_p(np.stack(own), np.stack(F[:k]), None)
        if p <= a:
            return "split", k
        pn = al._near_p(len(own), k, al._l1_stat(own, list(F[:k])))
        if pn <= a:
            return "changed", k
        if late:
            return "undecided", k
    return "open", 6


def slim_copy(al):
    L = copy.copy(al)
    for name in ("splits", "split_n", "cus", "run_list"):
        if hasattr(al, name):
            setattr(L, name, copy.deepcopy(getattr(al, name)))
    return L


def real_decide(al, w, F):
    """The same decision made by the learner's real _confirm_change (one call per look, on a slim copy)."""
    for k in range(3, 7):
        L = slim_copy(al)
        L.run_list = dict(getattr(L, "run_list", {}) or {})
        L.run_list[w] = [(int(L.clock), F[i]) for i in range(k - 1)]
        L._cur_u = F[k - 1]
        L._reopen_demote = None
        s0, c0, d0 = (getattr(L, "splits_made", 0), getattr(L, "strong_changes", 0), getattr(L, "misroute_defers", 0))
        ret = L._confirm_change(w)
        if getattr(L, "splits_made", 0) > s0:
            return "split", k
        if ret and getattr(L, "strong_changes", 0) > c0:
            return "changed", k
        if ret and getattr(L, "_reopen_demote", None) == w:
            return "undecided", k
        if ret:
            return "other", k
        if getattr(L, "misroute_defers", 0) <= d0:
            return "other", k
    return "open", 6


def kappa_hat(own):
    """kappa from the own observations' per-site resultant lengths: A1^2 = sum_j (|R_j|^2 - n_j) / sum_j n_j (n_j - 1)."""
    U = np.stack(own)
    P = np.where(np.abs(U) > 0, U / np.maximum(np.abs(U), 1e-300), 0)
    R, nj = np.abs(P.sum(0)), (np.abs(U) > 0).sum(0)
    den = float((nj * (nj - 1)).sum())
    a1sq = float(((R ** 2 - nj).sum()) / den) if den > 0 else float("nan")
    return TB.a1_inv(np.sqrt(a1sq)) if 0 < a1sq < 1 else float("nan")


def run_state(name, rng, refs):
    path = os.path.join(CAP, name, "s2.pkl")
    blob = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(blob["org"])
    lr0 = pickle.loads(blob["lr"])
    world = pickle.loads(blob["world"])
    al = AA.AngularIdentityU3.__new__(AA.AngularIdentityU3)
    al.__dict__.update(lr0.__dict__)
    regs = al._regs(org)
    sets = {s: list(world.sets[s]) for s in ("A", "B", "S") if s in world.sets}
    cue_ids = sorted({c for v in sets.values() for c in v})
    codes = np.asarray(world.cue_codes)
    partner = {}
    if "S" in sets:
        for a_c, s_c in zip(sets["A"], sets["S"]):
            partner[a_c], partner[s_c] = s_c, a_c
    own_all = getattr(al, "own_list", {}) or {}
    rows, tally = [], {}
    km_checks = []
    for w in np.flatnonzero(np.asarray(al.carved, bool) & np.asarray(al.committed, bool)):
        w = int(w)
        own = list(own_all.get(w, []))
        if len(own) < 3:
            continue
        c_own = np.sum(own, axis=0)
        c_own = c_own / np.linalg.norm(c_own)
        ms = [abs(np.vdot(c_own, np.exp(1j * codes[c]) / 4.0)) for c in cue_ids]
        cue, mbest = cue_ids[int(np.argmax(ms))], float(max(ms))
        if mbest < 0.6:
            continue
        K = org.C[np.ix_(regs[w], np.arange(16))]
        floor = float(al._evidence_match_floor(w))
        x, m = present(codes[cue], rng, (3,))                       # key_match_vec == the learner's key_match
        km_checks.append(max(abs(key_match_vec(K, x[i], m[i]) - al.key_match(org, x[i:i + 1], m[i:i + 1], regs[w]))
                             for i in range(3)))
        srcs = {"same": np.repeat(codes[cue][None], T_SAME, 0),
                "near0.8": codes[cue][None] + rng.vonmises(0.0, KAPPA_NEAR08, (T_NEAR, 16))}
        if cue in partner:
            srcs["partner"] = np.repeat(codes[partner[cue]][None], T_PARTNER, 0)
        row = {"state": name, "w": w, "n_own": len(own), "n_acc": int(al.n_acc[w]), "cue": int(cue),
               "own_match": round(mbest, 3), "floor": round(floor, 4), "kappa_hat": round(kappa_hat(own), 3)}
        if cue in partner:
            row["partner_overlap"] = round(float(np.abs(np.exp(1j * (codes[partner[cue]] - codes[cue])).mean())), 3)
        for sname, scodes in srcs.items():
            F, dropped, pass_rate = counted_failures(K, floor, scodes, rng)
            out = {"split": 0, "changed": 0, "undecided": 0, "open": 0}
            agree, n_int = 0, 0
            for t in range(F.shape[0]):
                dec, kk = helper_decide(al, own, list(F[t]))
                out[dec] += 1
                if t < N_INT:
                    n_int += 1
                    agree += int(real_decide(al, w, list(F[t])) == (dec, kk))
            nv = max(F.shape[0], 1)
            row[sname] = {k: round(v / nv, 4) for k, v in out.items()}
            row[sname].update({"trials": int(F.shape[0]), "dropped": dropped, "pass_rate": round(pass_rate, 3),
                               "real_confirm_change_agree": f"{agree}/{n_int}"})
            tal = tally.setdefault(sname, {"split": 0, "changed": 0, "undecided": 0, "open": 0, "trials": 0,
                                           "agree": 0, "n_int": 0, "ref": np.zeros(3), "ref_w": 0})
            for k2 in ("split", "changed", "undecided", "open"):
                tal[k2] += out[k2]
            tal["trials"] += F.shape[0]
            tal["agree"] += agree
            tal["n_int"] += n_int
            if sname in refs:
                ni = min(max(len(own), 3), 32) - 3
                tal["ref"] += refs[sname][ni] * F.shape[0]
                tal["ref_w"] += F.shape[0]
        rows.append(row)
        print(json.dumps(row), flush=True)
    return rows, tally, (max(km_checks) if km_checks else None)


def main():
    t0 = time.time()
    res = {"checks": checks()}
    print("checks", json.dumps(res["checks"]), flush=True)
    z = np.load(AA.load_table()["path"])
    refs = {"same": z["ref_same"], "near0.8": z["ref_near08"]}      # columns: changed, split, undecided
    rng = np.random.default_rng([20261019, 9])
    all_rows, total, km = [], {}, []
    for name in STATES:
        rows, tally, kmc = run_state(name, rng, refs)
        all_rows += rows
        km.append(kmc)
        for s, t in tally.items():
            T = total.setdefault(s, {"split": 0, "changed": 0, "undecided": 0, "open": 0, "trials": 0, "agree": 0,
                                     "n_int": 0, "ref": np.zeros(3), "ref_w": 0})
            for k in ("split", "changed", "undecided", "open", "trials", "agree", "n_int", "ref_w"):
                T[k] += t[k]
            T["ref"] += t["ref"]
        print(name, "registers", len(rows), {s: {k: round(t[k] / max(t["trials"], 1), 4)
                                                for k in ("changed", "split", "undecided")} for s, t in tally.items()},
              round(time.time() - t0, 1), "s", flush=True)
    summary = {}
    for s, T in total.items():
        n = max(T["trials"], 1)
        summary[s] = {"changed": round(T["changed"] / n, 4), "split": round(T["split"] / n, 4),
                      "undecided": round(T["undecided"] / n, 4), "trials": T["trials"],
                      "real_confirm_change_agree": f"{T['agree']}/{T['n_int']}"}
        if T["ref_w"]:
            r = T["ref"] / T["ref_w"]
            summary[s]["table_reference_at_registers_n"] = {"changed": round(float(r[0]), 4),
                                                            "split": round(float(r[1]), 4),
                                                            "undecided": round(float(r[2]), 4)}
        if s in TOY_N32:
            summary[s]["toy_n32"] = TOY_N32[s]
    kh = [r["kappa_hat"] for r in all_rows if np.isfinite(r["kappa_hat"])]
    res.update({"summary": summary, "registers": all_rows, "n_registers": len(all_rows),
                "n_own_quartiles": np.percentile([r["n_own"] for r in all_rows], [0, 25, 50, 75, 100]).tolist(),
                "kappa_hat_median_iqr": [float(np.median(kh)), float(np.percentile(kh, 25)), float(np.percentile(kh, 75))],
                "key_match_vec_max_abs_diff": float(max(x for x in km if x is not None)),
                "secs": round(time.time() - t0, 1)})
    json.dump(res, open(os.path.join(HERE, "angular_selftest.json"), "w"), indent=1, default=float)
    print("SUMMARY", json.dumps(summary, indent=1))
    print("registers", len(all_rows), "n_own quartiles", res["n_own_quartiles"], "kappa_hat median/IQR",
          [round(x, 3) for x in res["kappa_hat_median_iqr"]], "key_match max diff", res["key_match_vec_max_abs_diff"],
          "secs", res["secs"])


if __name__ == "__main__":
    main()
