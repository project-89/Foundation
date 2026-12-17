"""Reconstruct the contact histories and compare decisions separately from realized returns."""
import numpy as np

from latch_outcomes import EPS, evaluate
from partner_physics import FSCALE
from reversible_swivel import seat, SAMPLES


def history(packet, first):
    """A final choice needs uninterrupted contact over the last four time units."""
    ticks = packet["ticks"]
    state = first.copy()
    last = first.copy()
    count = np.zeros_like(first)
    left = np.zeros_like(first, bool)
    at = np.zeros_like(first)
    contacts, times = [], []
    loc = 0
    events = packet["events"]
    for t in SAMPLES:
        while loc < len(events) and events[loc][0] <= round(t*ticks):
            step, i, choice = events[loc]
            if choice == state[i]:
                raise ValueError("spurious transition")
            if choice:
                count[i] += choice != last[i]
                last[i] = choice
            state[i], at[i], left[i] = choice, step, True
            loc += 1
        contacts.append(state.copy())
        times.append(at.copy())
    if loc != len(events):
        raise ValueError("transition outside run")
    states = np.asarray(packet["states"])
    contacts = np.stack(contacts, axis=1)
    raw = seat(states[:, :, :3].reshape(-1, 3)).reshape(contacts.shape)
    if not np.array_equal(contacts, raw):
        raise ValueError("transition reconstruction")
    def stable(t):
        i = SAMPLES.index(t)
        return np.where(times[i] <= (t-4)*ticks, contacts[:, i], 0)
    return stable(48), stable(24), dict(departed=left.sum(), ever_switched=(count > 0).sum(),
                                        multiple=(count > 1).sum(), transitions=count.sum())


def assess(bundle, rows, par, start, ref, c0):
    runs, prep = bundle["runs"], bundle["preparation"]
    first = seat(start[:, :3])
    ids = np.arange(len(first))
    same = np.array([r["unchanged"] for r in rows])
    value = ref["value"]
    best = value.max(axis=1)
    initial = value[ids, first]
    possible = best > EPS
    correct = best-initial <= EPS
    repairable = ~correct & possible
    def grade(a, mask):
        # Zero here means unresolved. The swivel cannot reopen the hub.
        earned = np.where(a > 0, value[ids, a], value[:, 1:].min(axis=1))
        optimal = (a > 0) & (best-earned <= EPS)
        switched = (a > 0) & (a != first)
        def how(q):
            return int(sum(mask & q))
        return dict(n=int(mask.sum()), stable=how(a > 0), switched=how(switched),
                    best=how(optimal), opportunities=how(possible),
                    repairable=how(repairable), repaired=how(repairable & optimal),
                    formerly_best=how(correct), retained=how(correct & (a == first)),
                    improved=how((a > 0) & (earned > initial+EPS)),
                    worsened=how((a > 0) & (earned < initial-EPS)),
                    regret=float((best-earned)[mask].mean()))
    all_rows = np.ones_like(same)
    control = {k:grade(a, all_rows) for k,a in (
        ("stay", first), ("soft", par[2].argmin(axis=1)+1),
        ("stiff", par[2].argmax(axis=1)+1), ("fast", par[1].argmax(axis=1)+1))}
    hold_c, hold_f = ref["C"][:, 0, -1], ref["F"][:, 0, -1]
    codes = dict(first=first, best=np.argmax(value, axis=1))
    outcomes, detail, mid = {}, {}, {}
    for key, packet in runs.items():
        path = np.asarray(packet["states"])
        if not np.array_equal(path[:, 0, :16], start[:, :16]):
            raise ValueError("unmatched start")
        final, half, turns = history(packet, first)
        codes[key], mid[key] = final, half
        if key == "restore":
            continue
        cap, f = evaluate(path[:, [SAMPLES.index(24.), -1], :16], par)
        early, end = cap[:, 0, 0], cap[:, 1, 0]
        gain = np.stack(((end-c0)/c0, (end-hold_c)/c0, (end-early)/c0, (f[:, 1]-hold_f)/FSCALE), axis=1)
        actual = gain.min(axis=1)
        positive = (actual > EPS) & (final > 0)
        detail[key] = dict(margin=actual, capital_ratio=end/c0, satisfied=positive)
        outcomes[key] = dict(**grade(final, all_rows), **turns,
            raw_positive=int(sum(actual > EPS)), recovered=int(positive.sum()),
            margin=float(actual.mean()), mean_C_ratio=float((end/c0).mean()),
            above_start=int(sum(end > c0+EPS)), hurdle_passes=(gain > EPS).sum(axis=0),
            unshifted=dict(**grade(final, same), recovered=int(positive[same].sum()),
                           margin=float(actual[same].mean())),
            shifted=dict(**grade(final, ~same), recovered=int(positive[~same].sum()),
                         margin=float(actual[~same].mean())))
        if key == "fixed":
            gap = abs(actual-initial).max()
            if gap > 1.e-7 or not np.array_equal(first, final):
                raise ValueError(("stationary seat differs from matching forced choice", gap))

    a = codes["memory"]
    comparison = {}
    for key, alt in outcomes.items():
        if key == "memory":
            continue
        baseline, u = detail[key], detail["memory"]
        gap = u["margin"]-baseline["margin"]
        good = u["satisfied"]
        comparison[key] = dict(changed=int(sum(a != codes[key])),
            different_seat=int(sum((a > 0) & (codes[key] > 0) & (a != codes[key]))),
            better=int(sum(gap > EPS)), worse=int(sum(gap < -EPS)), mean_gain=float(gap.mean()),
            rescued=int(sum(good & ~baseline["satisfied"])), lost=int(sum(~good & baseline["satisfied"])))
    if not np.array_equal(mid["memory"], mid["restore"]):
        raise ValueError("restoration prefix changed choices")
    until = SAMPLES.index(24.)+1
    if not np.array_equal(np.asarray(runs["memory"]["states"])[:, :until],
                          np.asarray(runs["restore"]["states"])[:, :until]):
        raise ValueError("restoration prefix changed states")
    eligible = ~same & (mid["memory"] > 0) & (mid["memory"] != first)
    yes, no = codes["restore"] == first, a == first
    restoration = dict(eligible=eligible.sum(), returned=(eligible & yes).sum(),
                       spontaneous=(eligible & no).sum(), only_restored=(eligible & yes & ~no).sum(),
                       only_untreated=(eligible & no & ~yes).sum())
    active, n = outcomes["memory"], len(first)
    def wins(key):
        ref_arm = outcomes[key]
        return bool(active["margin"] > ref_arm["margin"]+1.e-6 and
                    active["recovered"] > ref_arm["recovered"])
    gates = dict(
        reversible=bool(active["switched"] >= .10*n and active["stable"] >= .90*n),
        choice=bool(repairable.sum() >= 12 and correct.sum() >= 12 and
                    active["repaired"] >= .25*repairable.sum() and active["retained"] >= .80*correct.sum()
                    and active["regret"]+EPS < .9*control["stay"]["regret"]),
        recovery=wins("fixed"), memory=all(wins(k) for k in ("instant", "none")),
        historical_effect=bool(comparison["pulse"]["different_seat"] >= .05*n),
        rival_routing=bool(comparison["swap"]["different_seat"] >= .05*n and wins("swap")),
        reversal=bool(eligible.sum() >= 12 and restoration["returned"] >= .50*eligible.sum()
                      and restoration["returned"] > restoration["spontaneous"]))
    if "sham" in runs:
        sham_gap = float(abs(np.asarray(runs["sham"]["states"])-np.asarray(runs["memory"]["states"])).max())
        if sham_gap > 1.e-6 or runs["memory"]["events"] != runs["sham"]["events"]:
            raise ValueError(("sham mismatch", sham_gap))
        gates["living"] = wins("frozen")
    else:
        sham_gap = None
    return dict(arms=outcomes, comparisons=comparison, realized=detail, codes=codes,
                controls=control, restoration=restoration, gates=gates, sham_error=sham_gap,
                first_times=np.percentile(np.asarray(prep["entry"])/prep["ticks"], [0, 50, 100]))
