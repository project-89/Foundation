"""11.269 as amended by 11.274 (the review): THE RACE CLAUSE WITH STRAYS PRICED BY THEIR KEYS. A new measure.
11.215's instruments (race_k32.py, judge_pg.py) are not edited; race_k32.py is imported here only for its constants and
functions (gain_bar, flip, GAMMA, GAPS), so the bar gain and the flip price are literally its own.

What differs from race_k32.py, and nothing else:
- STRAYS. 11.215's family of a target is every slot that won at least two of its training presentations. A slot of that
  family is a STRAY of the target when all four hold: it is a context's home (it won more context presentations than
  target presentations in training); it won at most 4 of the target's training presentations; none of those in the
  second half of training; and it wins none of the target's evaluation onsets. A stray leaves the family. Every other
  slot stays and is counted exactly as 11.215 counts it (a context's home that keeps winning the target's races is a
  rival and stays a rival).
- THE LEAD needs the right home at neutral gain: an onset counts as led only if the best right-class home's gain is at
  least 17/20 as well as 3/20 above every wrong-class home's (the strays' pricing below assumes it).
- THE STRAYS' PRICE, from the trained organism's couplings (OUT.final.pkl; static, no dynamics): the key match of
  every slot with the target's cue on 200 noisy presentations (keys.all_key_matches; generator [seed, 11269]). On a
  presentation, a stray x is BEHIND when k_own * 17/20 - k_x * 7/5 >= 0.71 * 3/20, k_own the smallest key match among
  the target's counted homes on that presentation. Then x, even at the full gain 7/5, trails every counted home at
  neutral gain or above by the drive lead of a 3/20 gain lead (Lean RaceLowKey.drive_lead_of_low_key and
  low_key_as_built), and is priced like a wrong home: n_X, the strays at the onset, joins n_W. The share of
  presentations on which x is NOT behind is charged in full as onsets without a lead: v, summed over the target's strays.
  LOW KEY holds on a run when every stray is behind on the mean of its 200 margins.
- THE OUTSIDE CHARGE u: x = the counted onsets won by a slot that is neither a right-class nor a wrong-class home of the
  family (strays included); u = the one-sided 95% upper limit (Clopper-Pearson) of x over the counted onsets. Also
  reported: the largest such limit over the eight (class, target) units taken one at a time.
- THE BOUND: max(0, q (P(lead and neutral) - (n_W + n_X) Phi(-rho) - v - u)). It joins RaceLowKey's
  order_certificate_mixed (the strays priced by their keys) with the outside charge of order_certificate_excluded. No
  single Lean theorem states the joined form; it is a union of the three ways a counted onset can be lost.
Also reported: target races won by the slot that had just won the preceding context (training, evaluation); context
homes inside a 11.215 family, strays or not; each stray's wins, last win, key and margins.

With --family old the family is 11.215's, the lead is 11.215's and nothing is charged: the race block must then equal
race_k32.py's (control T-C2). Writes OUT.json.pgo.json (never OUT.json.pg.json). The organism package for the key
matches is the one under the environment's ORGANISM_PARENT when that is set (the driver sets it to the snapshot the
run executed from).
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
STRAY_MAX_WINS, N_PRES, CONF = 4, 200, 0.95


def upper_limit(x, n, conf=CONF):
    """The one-sided Clopper-Pearson upper limit for x events in n trials: the p with P(Bin(n, p) <= x) = 1 - conf."""
    if n == 0 or x >= n:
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
    """{target: array (N_PRES, registers)} of key matches from the trained organism's couplings, or None without it."""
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
        for _ in range(N_PRES):
            noisy, mask = world.present(int(t), rng, 1)
            ms.append(keys_.all_key_matches(org.body.C, org.body, keys_.cue_pattern(noisy[0], mask[0])))
        out[int(t)] = np.array(ms)
    return out


def measure(run, family="own", with_keys=True, override=None, write=True):
    """override (the static teeth controls only): {"pres": array, "rows": array, "keys": {target: array}}.
    Nothing is written when write is False or an override is given."""
    override = override or {}
    js = json.load(open(run))
    pj = json.load(open(run + ".probe.json"))
    d = np.load(run + ".trace.npz")
    pres = np.asarray(override.get("pres", d["pres"])).astype(int)
    rows = np.asarray(override.get("rows", d["rows"])).astype(int)
    M = d["match"].astype(float)
    K, seed = int(js["K"]), int(js["seed"])
    n_trials = int(pres[:, 0].max()) + 1
    half = n_trials // 2
    cx, tg = pres[pres[:, 1] == 0], pres[pres[:, 1] == 1]
    ctx = {int(x[0]): int(x[2]) for x in cx}
    cwin, twin = Counter(cx[:, 3].tolist()), Counter(tg[:, 3].tolist())
    targets = sorted(int(t) for t in np.unique(tg[:, 2]))
    wins = {t: Counter(tg[tg[:, 2] == t, 3].tolist()) for t in targets}
    late = {t: Counter(tg[(tg[:, 2] == t) & (tg[:, 0] >= half), 3].tolist()) for t in targets}
    last = {t: {int(h): int(tg[(tg[:, 2] == t) & (tg[:, 3] == h), 0].max()) for h in wins[t]} for t in targets}
    ewin = {t: Counter(rows[rows[:, 1] == t, 3].tolist()) for t in targets}
    fam_old = {t: {int(h) for h, n in w.items() if n >= 2} for t, w in wins.items()}
    context_home = {h for h in set(cwin) | set(twin) if cwin[h] > twin[h]}
    stray = {t: {h for h in fam_old[t] if h in context_home and wins[t][h] <= STRAY_MAX_WINS and late[t][h] == 0
                 and ewin[t][h] == 0} for t in targets}
    old = family == "old"
    fam = fam_old if old else {t: fam_old[t] - stray[t] for t in targets}
    cls = {}
    for part in (tg[:, 0] >= half, np.ones(len(tg), bool)):               # as race_k32.py
        ans = defaultdict(Counter)
        for x in tg[part]:
            if x[4]:
                ans[(int(x[2]), int(x[3]))][ctx[int(x[0])] % 4] += 1
        for key, v in ans.items():
            cls.setdefault(key, v.most_common(1)[0][0])
    km = None
    if not old:
        km = override.get("keys") if "keys" in override else (key_matches(run, seed, K, targets) if with_keys else None)
    counted = {t: sorted(h for h in fam[t] if (t, h) in cls) for t in targets}
    stray_rows, v_t = [], {t: 0.0 for t in targets}
    for t in targets:
        if old:
            break
        k_own = km[t][:, counted[t]].min(axis=1) if (km is not None and counted[t]) else None
        for h in sorted(stray[t]):
            row = {"target": t, "slot": int(h), "wins_on_target": int(wins[t][h]), "last_win_trial": last[t][h],
                   "context_wins": int(cwin[h]), "classed": bool((t, h) in cls), "key_match": None, "margin": None,
                   "margin_min": None, "not_behind_share": None, "low": None}
            if k_own is not None:
                mg = k_own * NEUTRAL - km[t][:, h] * FULL
                share = float(np.mean(mg < LEAD - 1e-12))
                row.update(key_match=float(km[t][:, h].mean()), margin=float(mg.mean()), margin_min=float(mg.min()),
                           not_behind_share=share, low=bool(mg.mean() >= LEAD - 1e-12))
                v_t[t] = min(1.0, v_t[t] + share)
            stray_rows.append(row)
    lead = defaultdict(list)
    nW, nX, rwin, qv, outside, neutral, vq, none_right = [], [], [], [], [], [], [], 0
    unit_out = defaultdict(list)
    for i in range(len(rows)):
        c, t, w, ok = int(rows[i, 0]), int(rows[i, 1]), int(rows[i, 3]), int(rows[i, 5])
        homes = [h for h in fam.get(t, ()) if (t, h) in cls]
        right = [h for h in homes if cls[(t, h)] == c % 4]
        wrong = [h for h in homes if cls[(t, h)] != c % 4]
        if not right:
            none_right += 1
            continue
        nW.append(len(wrong))
        nX.append(0 if old else len(stray[t]))
        gr = max(R0.gain_bar(M[i, h]) for h in right)
        gw = max((R0.gain_bar(M[i, h]) for h in wrong), default=0.0)
        at_neutral = bool(gr >= NEUTRAL - 1e-12)
        for g in R0.GAPS:
            lead[g].append(bool(gr - gw >= g - 1e-12) and (old or at_neutral))
        rwin.append(w in right)
        out_ = w not in right and w not in wrong
        outside.append(out_)
        unit_out[(c % 4, t)].append(out_)
        neutral.append(at_neutral)
        vq.append(0.0 if old else v_t[t])
        if w in right:
            qv.append(ok)
    q = float(np.mean(qv)) if qv else float("nan")
    nw = float(np.mean(nW)) if nW else float("nan")
    nx = float(np.mean(nX)) if nX else 0.0
    v = float(np.mean(vq)) if vq else 0.0
    p_lead = {str(g): float(np.mean(lead[g])) for g in R0.GAPS}
    x_out, n_on = int(np.sum(outside)), len(outside)
    u = 0.0 if old else upper_limit(x_out, n_on)
    u_unit = 0.0 if old else max((upper_limit(int(np.sum(o)), len(o)) for o in unit_out.values()), default=1.0)
    bounds = {str(g): max(0.0, q * (p_lead[str(g)] - (nw + nx) * R0.flip(g) - v - u)) for g in R0.GAPS}
    keys_known = km is not None
    low_key = None if (old or not keys_known) else bool(all(r["low"] is True for r in stray_rows))
    tw_by_trial = {int(x[0]): int(x[3]) for x in tg}
    cw_by_trial = {int(x[0]): int(x[3]) for x in cx}
    same_train = int(sum(1 for i, w in tw_by_trial.items() if cw_by_trial.get(i) == w))
    same_eval = int(np.sum(rows[:, 3] == rows[:, 2])) if len(rows) else 0
    in_use_train = pres[:, 5]
    R = int(pj["registers"])
    out = {"run": run.split("/")[-1], "seed": seed, "K": K, "T": int(js.get("T", 2)), "registers": R, "family_rule": family,
           "accuracy": float(rows[:, 5].mean()) if len(rows) else None,
           "eval_target": js["eval"]["target"], "eval_context": js["eval"]["context"],
           "nulls": [js["shuffled"]["target"], js["frozen"]["target"]],
           "cap": {"max_in_use_training": int(in_use_train.max()), "in_use_end": int(js["in_use"]),
                   "never_full": bool(int(in_use_train.max()) <= R - 1 and int(js["in_use"]) <= R - 1)},
           "race": {"gamma": R0.GAMMA, "onsets": int(len(rows)), "onsets_without_right_home": none_right,
                    "q": q, "n_W": nw, "n_X": nx, "p_lead": p_lead, "bound": bounds, "bound_at_gamma": bounds[str(R0.GAMMA)],
                    "outside_wins": x_out, "counted_onsets": n_on, "outside_charge": u, "outside_charge_worst_unit": u_unit,
                    "not_behind_charge": v, "family_price": nw * R0.flip(R0.GAMMA),
                    "right_class_wins": float(np.mean(rwin)) if rwin else None,
                    "right_gain_neutral_or_above": float(np.mean(neutral)) if neutral else None},
           "families": {"family_size": {str(t): len(fam[t]) for t in targets},
                        "family_size_11215": {str(t): len(fam_old[t]) for t in targets},
                        "strays": stray_rows, "low_key": low_key, "lead_over_D0": LEAD, "keys_read": keys_known,
                        "context_homes_in_11215_families": int(sum(len(fam_old[t] & context_home) for t in targets)),
                        "context_homes_kept_as_rivals": [{"target": t, "slot": int(h), "wins_on_target": int(wins[t][h]),
                                                          "late_wins": int(late[t][h]), "evaluation_wins": int(ewin[t][h])}
                                                         for t in targets for h in sorted((fam_old[t] & context_home) - stray[t])],
                        "smallest_own_key": None if not keys_known else
                        {str(t): (float(km[t][:, counted[t]].mean(axis=0).min()) if counted[t] else None) for t in targets}},
           "same_slot_as_preceding_context": {"training": same_train, "evaluation": same_eval},
           "probe": {"one_respond_each": pj["one_respond_each"], "max_answer_column": pj["max_answer_column"]}}
    if not old and write and not override:
        with open(run + ".pgo.json", "w") as f:
            json.dump(out, f, indent=1)
    return out


def fmt(x, spec=".3f"):
    return "n/a" if x is None else format(x, spec)


if __name__ == "__main__":
    args = sys.argv[1:]
    fam_rule = "own"
    if args and args[0] == "--family":
        fam_rule, args = args[1], args[2:]
    for run_ in args:
        o = measure(run_, fam_rule)
        r, fm = o["race"], o["families"]
        st = "; ".join(f"slot {e['slot']} of target {e['target']} ({e['wins_on_target']} wins, last at trial {e['last_win_trial']}) "
                       f"key {fmt(e['key_match'])} margin {fmt(e['margin'])} not behind {fmt(e['not_behind_share'], '.4f')}"
                       for e in fm["strays"]) or "none"
        print(f"{o['run']} [{fam_rule}]: target {o['eval_target']:.3f}; q {r['q']:.3f} n_W {r['n_W']:.1f} n_X {r['n_X']:.2f} "
              f"P(lead and neutral) {r['p_lead']['0.15']:.3f} outside wins {r['outside_wins']} of {r['counted_onsets']} "
              f"(charge {r['outside_charge']:.4f}; worst unit {r['outside_charge_worst_unit']:.4f}) not-behind charge "
              f"{r['not_behind_charge']:.4f} bound {r['bound_at_gamma']:.3f}; strays: {st}; kept as rivals: "
              f"{len(fm['context_homes_kept_as_rivals'])}; low key {fm['low_key']}")
