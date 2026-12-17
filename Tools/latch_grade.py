"""Test prediction, first choice, targeted intervention and realized recovery separately."""
import numpy as np

from latch_outcomes import EPS, evaluate, judge_action, live_readings, ordering, snapshot, targets
from partner_physics import pick


def precommit(packet, t):
    touched = np.array(packet["touch"])
    return (touched < 0) | (touched > t*packet["ticks"])


def preference(scores):
    return np.argmax(scores >= scores.max(axis=1, keepdims=True)-EPS, axis=1)+1


def rank_snapshot(original, par, t, graded, reference):
    data = live_readings(original, par, t)
    committed = np.array(original["choice"])
    end = graded["C"][:, 1:, 2]
    # Ordering uses counterfactuals from this snapshot. Compare all decision
    # regrets on the same primary half-unit intervention, even for later readers.
    utility = reference
    shortcuts = {k:preference(x) for k, x in data.items()}
    result = {k:ordering(x, end, committed) for k, x in data.items()}
    return dict(untouched=int(precommit(original, t).sum()), ordering=result,
                predicts_commit={k:int(sum(q == committed)) for k, q in shortcuts.items()},
                choices={k:judge_action(q, utility) for k, q in shortcuts.items()})


def interventions(runs, reference, par):
    baseline = np.array(runs["living"]["choice"])
    ids = np.arange(len(baseline))
    result = {}
    for kind in ("swap", "silence", "sham"):
        totals = dict(changed=0, gained=0, lost=0, timing_changed=0, early_contact=0,
                      unchosen_trials=0, unchosen_changed=0, unchosen_to_target=0,
                      involves_winner=0, redirects=0, no_winner_in_pair_changed=0)
        for i in range(3):
            packet = runs[kind+str(i)]
            new = np.array(packet["choice"])
            diff = new != baseline
            first = baseline == i+1
            other = baseline == (i+1)%3+1
            loss = reference[ids, new]-reference[ids, baseline]
            unchosen = (baseline > 0) & ~first
            totals["changed"] += int(diff.sum())
            totals["timing_changed"] += int(sum(np.array(packet["event"]) != runs["living"]["event"]))
            totals["early_contact"] += int(sum(~precommit(packet, 1.5)))
            totals["gained"] += int(sum(loss > EPS))
            totals["lost"] += int(sum(loss < -EPS))
            if kind == "swap":
                opposite = np.where(first, (i+1)%3+1, i+1)
                totals["involves_winner"] += int(sum(first | other))
                totals["redirects"] += int(sum((first | other) & (new == opposite)))
                totals["no_winner_in_pair_changed"] += int(sum(unchosen & ~other & diff))
            else:
                totals["unchosen_trials"] += int(sum(unchosen))
                totals["unchosen_changed"] += int(sum(unchosen & diff))
                totals["unchosen_to_target"] += int(sum(unchosen & (new == i+1)))
        result[kind] = totals
    return result


def paired(worlds, runs, value, par):
    """The only difference in a pair is a single tip's remote pin stiffness."""
    groups = {}
    for j, row in enumerate(worlds):
        groups.setdefault(row["pair"], {})[row["variant"]] = j
    lo, hi = np.array([(g[0], g[1]) for g in groups.values()]).T
    moved = np.array([worlds[j]["changed"]+1 for j in lo])
    best = pick(value)
    base = runs["living"]
    first = np.array(base["choice"])
    read = preference(live_readings(base, par, 1.5)["latch"])
    changes = (best[lo] != best[hi])
    split = changes & (best[lo] > 0) & (best[hi] > 0)
    enters = split & ((best[lo] == moved) | (best[hi] == moved))
    # On the side where the changed tip was inferior, require it to be unchosen in the
    # ordinary run. The primary pair test retains all split cases regardless.
    inferior = np.where(best[lo] == moved, hi, lo)
    superior = np.where(best[lo] == moved, lo, hi)
    eligible = enters & (first[inferior] > 0) & (first[inferior] != moved)
    def both(action):
        return int(sum(split & (action[lo] == best[lo]) & (action[hi] == best[hi])))
    return dict(pairs=len(lo), optimal_changes=int(changes.sum()), open_reversals=int(split.sum()),
                changed_tip_reversals=int(enters.sum()),
                actual_changes=int(sum(first[lo] != first[hi])), correct_both=both(first),
                early_both=both(read), previously_unchosen=int(eligible.sum()),
                switched_to_new_winner=int(sum(eligible & (first[superior] == moved))))


def summarize(worlds, par, runs, counter, c0):
    original = runs["living"]
    free = np.asarray(original["choice"])
    grades = {k:targets(np.asarray(q), par, c0) for k, q in counter.items()}
    main = grades["0.5"]
    value = main["value"]
    n = len(free)
    ids = np.arange(n)
    compare = {k:judge_action(runs[k]["choice"], value)
               for k in ("living", "frozen", "quiet", "off")}
    for k, values in original["controls"].items():
        a = preference(np.asarray(values))
        a[np.asarray(original["touch"]) < 0] = 0
        compare[k] = dict(**judge_action(a, value), same_as_latch=int(sum(a == free)))
    compare["hold"] = judge_action(np.zeros(n, int), value)
    early = {k:rank_snapshot(original, par, float(k), g, value) for k, g in grades.items()}
    control = interventions(runs, value, par)
    match = paired(worlds, runs, value, par)
    live = np.stack([snapshot(original, j) for j in (2., 24., 48.)], axis=1)
    cap, f = evaluate(live, par)
    c = cap[..., 0]
    hold_c = main["C"][:, 0, -1]
    hold_f = main["F"][:, 0, -1]
    recovered = ((c[:, 2] > np.maximum.reduce([c0, hold_c, c[:, 1]])+EPS) &
                 (f[:, 2] > hold_f+EPS))
    tip = np.maximum(free-1, 0)
    used = (free > 0)
    end = live[:, -1]
    bond = np.array(original["states"])[ids, :, 10+tip]
    exchange = (used & (end[:, 8] < .55) & (np.sin(end[ids, 5+tip]) > 2/3) &
                (bond[:, -1] > bond[:, :-1].min(axis=1)+EPS))
    times = np.array(original["event"])[used]/original["ticks"]
    any_gain = (value > EPS).any(axis=1)
    sorted_c = main["C"][:, 1:, -1]
    best_c = preference(sorted_c)
    def beats(k, j):
        return compare[k]["regret"]+EPS < compare[j]["regret"]
    def predictive(q):
        r = q["ordering"]
        return (q["untouched"] == n and r["latch"]["unchosen"]["count"] >= .8*n and
                all(r["latch"][key]["accuracy"] >= .70 and
                    all(r["latch"][key]["accuracy"] > r[k][key]["accuracy"]+.02
                        for k in r if k != "latch") for key in ("all_pairs", "unchosen")))
    swap, sham, sil = control["swap"], control["sham"], control["silence"]
    return dict(n=n, choices=np.bincount(free, minlength=4), unstable=int(sum(original["changes"])),
                timing=np.percentile(times, [0, 50, 100]) if len(times) else [],
                early=early, compare=compare, perturbations=control, matched=match,
                best_C_among_tips=int(sum(best_c == free)), opportunities=int(any_gain.sum()),
                realized=dict(positive=int(recovered.sum()), positive_and_exchanged=int(sum(recovered & exchange)),
                    exchanges=int(sum(exchange)), mean_ratio=float(np.mean(c[:, 2]/c0)),
                    above_start=int(sum(c[:, 2] > c0+EPS)),
                    above_hold=int(sum(c[:, 2] > hold_c+EPS)),
                    forced_vs_realized_C_mae=float(abs(main["C"][ids, free, 2]-c[:, 2]).mean())),
                gates=dict(autonomous=bool(used.sum() >= .8*n and not any(original["changes"]) and
                          np.all(precommit(original, 1.5)) and compare["off"]["opened"] == 0),
                    prediction=all(predictive(q) for q in early.values()),
                    choice=bool(sum(any_gain) >= .1*n and
                        compare["living"]["best_when_possible"] >= .7*sum(any_gain) and
                        all(beats("living", k) for k in ("hold", "frozen", "last", "leaky", "linear", "total")) and
                        all(compare["living"]["regret"]+EPS < a["regret"]
                            for k, a in early["1.5"]["choices"].items() if k != "latch")),
                    wiring=bool(swap["involves_winner"] >= n and
                        swap["redirects"] >= .5*swap["involves_winner"] and
                        all(r["early_contact"] == 0 for r in control.values()) and
                        sham["changed"] == sham["timing_changed"] == 0),
                    unchosen=bool(sil["unchosen_changed"] >= .1*max(1, sil["unchosen_trials"])
                                  and sham["unchosen_changed"] == 0),
                    reversal=bool(match["open_reversals"] >= 12 and
                        match["correct_both"] >= .7*match["open_reversals"] and
                        match["early_both"] >= .7*match["open_reversals"]),
                    realized=bool(sum(recovered & exchange) >= .5*n)))
