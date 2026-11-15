"""11.269 (DESIGN 11.269, the pacemaker's K = 32 line retested): THE RACE CLAUSE WITH A FAMILY OF THE TARGET'S OWN HOMES.
A new measure. 11.215's instruments (race_k32.py, judge_pg.py) are not edited and are imported here only for their
constants and functions (gain_bar, flip, GAMMA, GAPS), so the bar gain and the flip price are literally theirs.

What differs from race_k32.py, and nothing else:
- THE FAMILY. 11.215: every slot that won at least two of the target's training presentations. Here: of those, only
  the slots that are not a context's home. A slot is a CONTEXT'S HOME when it won more context presentations than
  target presentations in training. (11.267: a context's home that took two of a target's races early in training
  was counted as that target's rival; in sixteen stored runs such a slot's key matches the target's cue at 0.11 to
  0.23, against 0.59 to 0.72 for the target's own homes.)
- THE OUTSIDE CHARGE u. The certificate counts the classed homes of the family. Every other slot is charged by
  measurement: x = the evaluation onsets (those with a right-class home) won by a slot that is neither a right-class
  nor a wrong-class home of the family; u = the one-sided 95% upper limit (Clopper-Pearson) of x / onsets.
- THE BOUND: max(0, q (P(lead) - n_W Phi(-rho) - u)) (Lean RaceLowKey.order_certificate_excluded).
Also reported, from the trained organism (OUT.final.pkl, when it is there; static, no dynamics): the key match of every
excluded slot and of the family's homes with the target's cue (keys.all_key_matches, the mean over 32 noisy
presentations from the generator [seed, 11269]). LOW KEY holds when, for every excluded slot x of a target,
    k_own * 17/20 - k_x * 7/5 >= 0.71 * 3/20,
k_own the smallest key match among that target's counted (classed) homes and k_x the excluded slot's. Then x, even at
the full bar gain 7/5, is behind every counted home that stands at the neutral gain 17/20 or above by at least the
drive lead of a 3/20 gain lead at the certificate's key 0.71 (RaceOrderCertificate.order_race_as_built: 3.35475 at
D0 = 31.5). Also reported: the share of counted onsets where the best right-class home's gain is at least 17/20.

With --family old the family is 11.215's and u is 0: the race block must then equal race_k32.py's (control T-C2).
Writes OUT.json.pgo.json (never OUT.json.pg.json). The organism package for the key matches is the one under the
environment's ORGANISM_PARENT when that is set (the driver sets it to the snapshot the run executed from).
usage: race_own.py [--family old] OUT.json [...]"""
import json
import math
import os
import pickle
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1215_k32"))
import race_k32 as R0  # noqa: E402  (frozen: constants and functions only)

NEUTRAL, FULL = 17.0 / 20.0, 7.0 / 5.0      # the bar gain's neutral plateau and its top
LEAD = R0.KEY * R0.GAMMA                    # the certificate's drive lead over D0: 0.71 * 3/20
CONF = 0.95


def upper_limit(x, n, conf=CONF):
    """The one-sided Clopper-Pearson upper limit for x events in n trials: the p with P(Bin(n, p) <= x) = 1 - conf."""
    if n == 0:
        return 1.0
    if x >= n:
        return 1.0

    def cdf(p):
        logs = [math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log1p(-p)
                for k in range(x + 1)]
        m = max(logs)
        return math.exp(m) * sum(math.exp(v - m) for v in logs)

    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if mid <= 0.0 or cdf(mid) > 1.0 - conf:
            lo = mid
        else:
            hi = mid
    return hi


def key_matches(run, seed, K, targets):
    """{target: one key match per register} from the trained organism's couplings, or None without the pickle."""
    pkl = run[:-len(".json")] + ".final.pkl"
    if not os.path.exists(pkl):
        return None
    sys.path.insert(0, os.environ.get("ORGANISM_PARENT") or os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")))
    from lm_core.organism import keys as keys_
    from lm_core.organism.worlds import make_context_world_k
    with open(pkl, "rb") as f:
        org = pickle.load(f)
    world = make_context_world_k(seed, K, 2, width=64)
    rng = np.random.default_rng([seed, 11269])
    out = {}
    for t in targets:
        ms = []
        for _ in range(32):
            noisy, mask = world.present(int(t), rng, 1)
            ms.append(keys_.all_key_matches(org.body.C, org.body, keys_.cue_pattern(noisy[0], mask[0])))
        out[int(t)] = np.mean(ms, axis=0)
    return out


def measure(run, family="own", with_keys=True):
    js = json.load(open(run))
    pj = json.load(open(run + ".probe.json"))
    d = np.load(run + ".trace.npz")
    pres, rows, M = d["pres"].astype(int), d["rows"].astype(int), d["match"].astype(float)
    K, seed = int(js["K"]), int(js["seed"])
    n_trials = int(pres[:, 0].max()) + 1
    ctx = {int(x[0]): int(x[2]) for x in pres[pres[:, 1] == 0]}
    tg = pres[pres[:, 1] == 1]
    cwin = Counter(pres[pres[:, 1] == 0][:, 3].tolist())
    twin = Counter(tg[:, 3].tolist())
    wins = {int(t): Counter(tg[tg[:, 2] == t, 3].tolist()) for t in np.unique(tg[:, 2])}
    fam_old = {t: {int(h) for h, n in w.items() if n >= 2} for t, w in wins.items()}
    context_home = {h for h in set(cwin) | set(twin) if cwin[h] > twin[h]}
    if family == "old":
        fam = fam_old
    else:
        fam = {t: {h for h in v if h not in context_home} for t, v in fam_old.items()}
    cls = {}
    for part in (tg[:, 0] >= n_trials // 2, np.ones(len(tg), bool)):      # as race_k32.py
        ans = defaultdict(Counter)
        for x in tg[part]:
            if x[4]:
                ans[(int(x[2]), int(x[3]))][ctx[int(x[0])] % 4] += 1
        for key, v in ans.items():
            cls.setdefault(key, v.most_common(1)[0][0])
    lead = defaultdict(list)
    nW, rwin, qv, outside, neutral, none_right = [], [], [], [], [], 0
    for i in range(len(rows)):
        c, t, w, ok = int(rows[i, 0]), int(rows[i, 1]), int(rows[i, 3]), int(rows[i, 5])
        homes = [h for h in fam.get(t, ()) if (t, h) in cls]
        right = [h for h in homes if cls[(t, h)] == c % 4]
        wrong = [h for h in homes if cls[(t, h)] != c % 4]
        if not right:
            none_right += 1
            continue
        nW.append(len(wrong))
        gr = max(R0.gain_bar(M[i, h]) for h in right)
        gw = max((R0.gain_bar(M[i, h]) for h in wrong), default=0.0)
        for g in R0.GAPS:
            lead[g].append(gr - gw >= g - 1e-12)
        rwin.append(w in right)
        outside.append(w not in right and w not in wrong)
        neutral.append(gr >= NEUTRAL - 1e-12)
        if w in right:
            qv.append(ok)
    q = float(np.mean(qv)) if qv else float("nan")
    nw = float(np.mean(nW)) if nW else float("nan")
    p_lead = {str(g): float(np.mean(lead[g])) for g in R0.GAPS}
    x_out, n_on = int(np.sum(outside)), len(outside)
    u = 0.0 if family == "old" else upper_limit(x_out, n_on)
    bounds = {str(g): max(0.0, q * (p_lead[str(g)] - nw * R0.flip(g) - u)) for g in R0.GAPS}
    km = key_matches(run, seed, K, sorted(wins)) if with_keys else None
    counted = {t: sorted(h for h in fam[t] if (t, h) in cls) for t in sorted(fam)}
    k_own = None if km is None else {t: (min(float(km[t][h]) for h in counted[t]) if counted[t] else None) for t in counted}
    excluded = []
    for t in sorted(fam_old):
        for h in sorted(fam_old[t] - fam[t]):
            kx = None if km is None else float(km[t][h])
            margin = None if (km is None or k_own[t] is None) else k_own[t] * NEUTRAL - kx * FULL
            excluded.append({"target": t, "slot": h, "wins_on_target": int(wins[t][h]), "context_wins": int(cwin[h]),
                             "target_wins": int(twin[h]), "classed": bool((t, h) in cls), "key_match": kx,
                             "margin": margin, "low": None if margin is None else bool(margin >= LEAD - 1e-12)})
    own_keys = None if km is None else {str(t): [float(km[t][h]) for h in counted[t]] for t in counted}
    low_key = None if km is None else bool(all(e["low"] is True for e in excluded))
    in_use_train = pres[:, 5]
    R = int(pj["registers"])
    out = {"run": run.split("/")[-1], "seed": seed, "K": K, "registers": R, "family_rule": family,
           "accuracy": float(rows[:, 5].mean()) if len(rows) else None,
           "eval_target": js["eval"]["target"], "eval_context": js["eval"]["context"],
           "nulls": [js["shuffled"]["target"], js["frozen"]["target"]],
           "cap": {"max_in_use_training": int(in_use_train.max()), "in_use_end": int(js["in_use"]),
                   "never_full": bool(int(in_use_train.max()) <= R - 1 and int(js["in_use"]) <= R - 1)},
           "race": {"gamma": R0.GAMMA, "onsets": int(len(rows)), "onsets_without_right_home": none_right,
                    "q": q, "n_W": nw, "p_lead": p_lead, "bound": bounds, "bound_at_gamma": bounds[str(R0.GAMMA)],
                    "outside_wins": x_out, "counted_onsets": n_on, "outside_charge": u,
                    "family_price": nw * R0.flip(R0.GAMMA), "right_class_wins": float(np.mean(rwin)) if rwin else None,
                    "right_gain_neutral_or_above": float(np.mean(neutral)) if neutral else None},
           "families": {"family_size": {str(t): len(v) for t, v in fam.items()},
                        "family_size_11215": {str(t): len(v) for t, v in fam_old.items()},
                        "excluded": excluded, "own_key_matches": own_keys, "low_key": low_key, "lead_over_D0": LEAD,
                        "smallest_own_key": None if k_own is None else {str(t): v for t, v in k_own.items()},
                        "mixed_slots": int(sum(1 for h in set(cwin) | set(twin) if min(cwin[h], twin[h]) > 0)),
                        "largest_minor_share": float(max((min(cwin[h], twin[h]) / (cwin[h] + twin[h])
                                                          for h in set(cwin) | set(twin)), default=0.0))},
           "probe": {"one_respond_each": pj["one_respond_each"], "max_answer_column": pj["max_answer_column"]}}
    if family != "old":
        with open(run + ".pgo.json", "w") as f:
            json.dump(out, f, indent=1)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    fam_rule = "own"
    if args and args[0] == "--family":
        fam_rule, args = args[1], args[2:]
    for run_ in args:
        o = measure(run_, fam_rule)
        r, fm = o["race"], o["families"]
        ex = "; ".join(f"slot {e['slot']} of target {e['target']} key "
                       + ("n/a" if e["key_match"] is None else f"{e['key_match']:.3f} margin {e['margin']:.3f}")
                       for e in fm["excluded"]) or "none"
        print(f"{o['run']} [{fam_rule}]: target {o['eval_target']:.3f}; q {r['q']:.3f} n_W {r['n_W']:.1f} "
              f"P(lead>=0.15) {r['p_lead']['0.15']:.3f} outside wins {r['outside_wins']} of {r['counted_onsets']} "
              f"(charge {r['outside_charge']:.4f}) bound {r['bound_at_gamma']:.3f}; right gain neutral or above "
              f"{r['right_gain_neutral_or_above']:.3f}; smallest own key {fm['smallest_own_key']}; excluded: {ex}; "
              f"low key {fm['low_key']} (asked margin {fm['lead_over_D0']:.4f})")
