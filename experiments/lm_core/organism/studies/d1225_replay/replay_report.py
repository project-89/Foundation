"""11.225 part R: WHO WINS THE FIRST RACE OF A SEARCH THAT ACCEPTS NOTHING. Reads replay.py's hooked pass
(OUT_PREFIX.hooked.npz), the run's training trace (for each home's own cue and role) and the saved organism (for the
keys as saved: each home's match with its cue clean and fully visible, and its bar). Definitions (DESIGN 11.225):
- a presentation's MAIN SEARCH is its first search; the search's FIRST RACE is its first race; X is that race's winner;
- own[h]: the cue home h won most often in the run's training (the trace's "pres");
- OWN: own[X] is the presented cue. PREV (if not OWN): X is the winner of the presentation before (its main or its last
  search). OTHER: neither.
usage: replay_report.py RUN_DIR NAME SNAPSHOT_STUDIES OUT_PREFIX   (writes OUT_PREFIX.report.json, prints the report)"""
import collections
import json
import os
import pickle
import sys

import numpy as np


def main():
    run_dir, name, studies, out = sys.argv[1:5]
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp
    r = json.load(open(f"{run_dir}/{name}.json"))
    seed, K, depth = int(r["seed"]), int(r["K"]), int(r["depth"])
    world, _ = rp.hw.make_history_world(seed, K, depth, 2, width=64)
    ev = pickle.load(open(f"{run_dir}/{name}.final.pkl", "rb"))
    body, filing = ev.body, ev.filing
    R, W = body.registers, body.width
    codes = np.asarray(world.cue_codes)
    tp = np.asarray(np.load(f"{run_dir}/{name}.json.trace.npz", allow_pickle=True)["pres"])
    tab = np.zeros((R, len(codes)), int)
    np.add.at(tab, (tp[:, 3], tp[:, 2]), 1)
    own = np.where(tab.sum(1) > 0, tab.argmax(1), -1)
    role_of_cue = lambda q: "context" if q < K else ("target" if q < K + 2 else "filler")
    keys_all = body.C[body.first_hidden:, :W]
    kn = np.linalg.norm(keys_all, axis=1)

    def clean(h, q):                                         # keys as saved, the cue clean and fully visible
        pat = np.exp(1j * codes[q])
        per_unit = np.abs(keys_all @ pat) / (kn * np.linalg.norm(pat) + 1e-12)
        return float(per_unit.reshape(R, -1).mean(axis=1)[h])

    bar0 = np.array([filing.acceptance_bar(h) for h in range(R)])
    z = np.load(out + ".hooked.npz")
    pres, race, race_f, search, match = z["pres"], z["race"], z["race_f"], z["search"], z["match"]
    by_pres = collections.defaultdict(list)
    for s in range(len(search)):
        by_pres[int(search[s, 0])].append(s)
    lo = np.concatenate([[0], search[:-1, 6]])               # a search's races: [lo, search[s, 6])
    cats = collections.Counter()
    acc_own = [0, 0]                                         # accepted as familiar: searches, first race OWN
    acc_new = 0
    rows = []
    for i in range(len(pres)):
        if not by_pres[i]:
            continue
        s = by_pres[i][0]
        if search[s, 6] <= lo[s]:
            cats["no race recorded"] += 1
            continue
        k = int(lo[s])
        X, q = int(race[k, 2]), int(pres[i, 2])
        is_own = own[X] == q
        if search[s, 2]:
            if search[s, 3]:
                acc_own[0] += 1
                acc_own[1] += int(is_own)
            else:
                acc_new += 1
            continue
        prev = set()
        if i > 0 and by_pres[i - 1]:
            prev = {int(search[by_pres[i - 1][0], 1]), int(search[by_pres[i - 1][-1], 1])}
        cat = "OWN" if is_own else ("PREV" if X in prev else "OTHER")
        cats[cat] += 1
        homes_q = np.flatnonzero(own == q)
        passing = [h for h in homes_q if match[k, h] >= bar0[h]]
        rows.append({"cat": cat, "role": role_of_cue(q), "x_role": role_of_cue(int(own[X])) if own[X] >= 0 else "none",
                     "noisy": float(race_f[k, 0]), "bar": float(race_f[k, 1]),
                     "clean_ok": bool(is_own and clean(X, q) >= race_f[k, 1]), "copy_would_pass": bool(passing),
                     "races": int(search[s, 6] - lo[s]), "end_own": bool(own[int(search[s, 1])] == q)})
    n = len(rows)
    share = lambda f: (sum(1 for x in rows if f(x)) / n) if n else float("nan")
    owns = [x for x in rows if x["cat"] == "OWN"]
    res = {"name": name, "presentations": int(len(pres)), "searches": int(len(search)),
           "no_accept_all_searches": float(np.mean(search[:, 2] == 0)), "main_no_accept": n,
           "main_no_accept_share": n / max(len(pres), 1),
           "OWN": share(lambda x: x["cat"] == "OWN"), "PREV": share(lambda x: x["cat"] == "PREV"),
           "OTHER": share(lambda x: x["cat"] == "OTHER"),
           "own_clean_above_bar": (sum(x["clean_ok"] for x in owns) / len(owns)) if owns else float("nan"),
           "filler_share": share(lambda x: x["role"] == "filler"),
           "by_role": {ro: {"n": sum(1 for x in rows if x["role"] == ro),
                            "of_presentations": sum(1 for x in rows if x["role"] == ro)
                            / max(int(sum(1 for q in pres[:, 2] if role_of_cue(int(q)) == ro)), 1)}
                       for ro in ("context", "filler", "target")},
           "other_winner_roles": dict(collections.Counter(x["x_role"] for x in rows if x["cat"] != "OWN")),
           "accepted_familiar_main": acc_own[0], "accepted_familiar_first_race_own": acc_own[1] / max(acc_own[0], 1),
           "accepted_new_main": acc_new,
           "a_copy_would_pass": share(lambda x: x["copy_would_pass"]), "ends_on_own": share(lambda x: x["end_own"]),
           "noisy_minus_bar_mean_OWN": float(np.mean([x["noisy"] - x["bar"] for x in owns])) if owns else None,
           "second_race_ran": share(lambda x: x["races"] >= 2), "uncounted": dict(cats)}
    json.dump(res, open(out + ".report.json", "w"), indent=1)
    for k2, v in res.items():
        print(f"{k2}: {v}")


if __name__ == "__main__":
    main()
