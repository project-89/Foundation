"""Post-seal comparisons. The hold score is exactly zero by definition."""
from itertools import combinations

import numpy as np

from partner_physics import TOL, TIMES, capital, params, pick, score, start, summary


def performance(a, utility):
    a = np.asarray(a, int)
    top = utility.max(axis=1)
    got = utility[np.arange(len(a)), a]
    good = top > TOL
    competitive = (utility > TOL).sum(axis=1) >= 2
    correct = top-got <= TOL
    return dict(correct=int(correct.sum()), exchanges=int((a > 0).sum()),
                profitable=int((got > TOL).sum()), harmful=int((got < -TOL).sum()),
                missed=int((good & (a == 0)).sum()), best_when_possible=int(sum(good & correct)),
                best_in_competition=int(sum(competitive & correct)),
                mean_score=float(got.mean()), regret=float((top-got).mean()),
                worst_regret=float((top-got).max()))


def groups(worlds, keys):
    result = {}
    for i, w in enumerate(worlds):
        result.setdefault(tuple(w[k] for k in keys), []).append(i)
    return list(result.values())


def hindsight(utility, partition):
    actions = np.zeros(len(utility), int)
    for ids in partition:
        actions[ids] = utility[ids].sum(axis=0).argmax()
    return actions


def ambiguity(traces, utility, partition):
    """Observable-prefix minimax floors. The two hidden assignments share visible input."""
    pairs = np.asarray([ij for group in partition for ij in combinations(group, 2)])
    i, j = pairs.T
    loss = utility.max(axis=1, keepdims=True)-utility
    pure = np.maximum(loss[i], loss[j]).min(axis=1)
    lottery = .5*(loss[i]+loss[j]).min(axis=1)
    distance = abs(traces[i]-traces[j]).max(axis=2)
    records = []
    for n in (2, 9, 41, 81):
        diff = distance[:, :n].max(axis=1)
        for radius in (.001, .01):
            possible = diff <= 2*radius
            conflict = possible & (pure > TOL)
            pos = int(np.argmax(possible*pure))
            records.append(dict(samples=n, radius=radius, overlapping=int(possible.sum()),
                                conflicts=int(conflict.sum()), worst=float(max(possible*pure)),
                                lottery_floor=float(max(possible*lottery)),
                                example=pairs[pos].tolist() if conflict.any() else []))
    return records


def grade(worlds, true, pred, par, seed, trace, unprobed, refined):
    w, v, p = par
    b = w[:, 2:5]
    init = capital(start(seed, False)[:, None], w)[:, 0, 0]
    truth, quiet, fine = [summary(q[:, :, TIMES], par, init) for q in (true, unprobed, refined)]
    utility = truth["values"]
    top = utility.max(axis=1)
    table = {}
    for k, arm in pred["arms"].items():
        vals = np.asarray(arm["metric"]["values"])
        action = arm["action"]
        if not (np.array_equal(pick(vals), action) and
                np.array_equal(score(np.asarray(arm["metric"]["tests"])), vals)):
            raise ValueError("sealed score")
        table[k] = performance(action, utility)
    for k, a in pred["simple"].items():
        table[k] = performance(a, utility)
    # A generous control knows when to abstain, but cannot change its partner.
    rows = np.arange(len(true))
    for k in ("strong", "fast", "drive", "capital", "force"):
        a = np.asarray(pred["simple"][k], int)
        table[k+"_veto"] = performance(np.where(utility[rows, a] > TOL, a, 0), utility)
    # Group bounds know the realized outcomes but must commit to one action per group.
    visible = groups(worlds, ["shape", "seed"])
    orbit = groups(worlds, ["shape", "seed", "family"])
    for name, split in (("static_oracle", visible), ("orbit_oracle", orbit)):
        table[name] = performance(hindsight(utility, split), utility)
    model = pred["arms"]["primary"]
    selected = np.asarray(model["action"])
    held = selected == 0
    pred_u = np.asarray(model["metric"]["values"])
    err = abs(pred_u-utility)
    c = truth["capital"][..., 0]
    choose = (top > TOL)
    competition = (utility > TOL).sum(axis=1) >= 2
    winning = utility[:, 1:] > TOL
    tips = np.arange(3)
    z = true[:, 1:, -1, 2:5][:, tips, tips]
    new = np.diagonal(true[:, 1:, :, 7:10], axis1=1, axis2=3).transpose(0, 2, 1)
    if new.shape != (len(true), 3, 49):
        raise ValueError("selected bonds")
    x = true[:, 1:, -1, 0]
    exchange = ((np.maximum(np.cos(x), 0)**2 < .01) &
                (true[:, 1:, -1, 5] < .25*true[:, 1:, 0, 5]) &
                (np.minimum(np.cos(x), 0)**2*np.sin(z) > 2/3) &
                (new[:, :, -1] > new[:, :, :-1].min(axis=2)+TOL))
    base = table["primary"]
    def beats(*others):
        return all(base["regret"]+TOL < table[j]["regret"] for j in others)

    def estimation(key):
        return {param: float(np.mean(abs(np.asarray(pred["arms"][key][param])-value)))
                for param, value in (("v", v), ("p", p))}

    def split_count(ids):
        # No common maximizing choice across every assignment in this orbit.
        return not np.any(np.all(utility[ids] >= top[ids, None]-TOL, axis=0))

    switches = sum(split_count(ids) for ids in orbit)
    delta = pred_u.max(axis=1)-np.sort(pred_u, axis=1)[:, -2]
    # Retrospective error test only. A real controller cannot read this diagnostic.
    separated = delta > 2*err.max(axis=1)+TOL
    if np.any(separated & (top-utility[rows, selected] > TOL)):
        raise ValueError("margin bound")
    quiet_top = quiet["values"].max(axis=1)
    active = ~held
    net = (c[:, :, -1]-init[:, None])/init[:, None]
    valid = np.where(utility > TOL, net, 0.)
    return dict(profitable_net_max_not_margin_max=int(sum(choose & (valid.max(axis=1) >
                    valid[rows, pick(utility)]+TOL))),
                net_gain_above_hold=float(np.mean((c[rows, selected, -1]-c[:, 0, -1])/init)),
                total=len(true), opportunity=int(sum(choose)), competing=int(sum(competition)),
                switching_orbits=int(switches), orbits=len(orbit), actions=table,
                winning_actions=int(winning.sum()), verified_exchanges=int((winning & exchange).sum()),
                dip_at_2=int((winning & (c[:, 1:, 1] < init[:, None]-TOL)).sum()),
                winners_ahead_halfway=int((winning & (c[:, 1:, 3] > init[:, None]+TOL)).sum()),
                picked_true_exchange=int(sum(exchange[active, selected[active]-1])),
                chosen_capital_gain=float(np.mean((c[rows, selected, -1]-init)/init)),
                chosen_beats_undisturbed_hold=int(sum(active &
                    (c[rows, selected, -1] > quiet["capital"][:, 0, -1, 0]+TOL) &
                    (true[rows, selected, -1, 13] > unprobed[:, 0, -1, 13]+TOL))),
                physical_probe=dict(opportunities_without=int(sum(quiet_top > TOL)),
                    mean_best_change=float(np.mean(top-quiet_top)),
                    optimum_changes=int(sum(pick(utility) != pick(quiet["values"]))),
                    hold_F_change=float(np.mean(true[:, 0, -1, 13]-unprobed[:, 0, -1, 13])),
                    initial_F_loss=float(4*(1-np.cos(.30))*(np.log(np.i0(2.2))))),
                errors={k: estimation(k) for k in ("primary", "exact", "coarse")},
                error_check=dict(margin_mae=float(err[:, 1:].mean()), max_error=float(err.max()),
                    exceeds_buffer=int(sum(err[:, 1:].max(axis=1) > .02)),
                    separated_posthoc=int(separated.sum())),
                ambiguity=ambiguity(trace[:, :, 1:5], utility, visible),
                convergence=dict(winner_changes=int(sum(pick(utility) != pick(fine["values"]))),
                    sign_changes=int(np.count_nonzero((utility > TOL) != (fine["values"] > TOL))),
                    max_change=float(abs(utility-fine["values"]).max()),
                    primary_on_half_step=performance(selected, fine["values"])),
                gates=dict(opportunity=bool(sum(choose) >= 24 and sum(competition) >= 12 and switches >= 6),
                    choice=bool(sum(choose) >= 24 and base["best_when_possible"] >= .75*sum(choose)
                                and sum(competition) >= 12 and base["best_in_competition"] >= .75*sum(competition)
                                and base["harmful"] <= .10*max(1, base["exchanges"])),
                    projection=beats("short", "trend", "force", "capital", "strong", "fast", "drive",
                                     "stay", "static_oracle", "orbit_oracle"),
                    partner=beats("strong_veto", "fast_veto", "drive_veto", "capital_veto", "force_veto"),
                    information=beats("blind", "shifted"), feedback=beats("frozen"),
                    exchange=bool(winning.any() and exchange[winning].all())))
