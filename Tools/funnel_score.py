"""Descriptive energy ordering and relaxation on one target's controlled ladder.

Lower energies should accompany smaller distances. Paths and pair comparisons
reuse starts and are not independent observations for significance testing.
Run this file directly to check the scoring conventions on synthetic rows.
"""
from collections import Counter
from itertools import combinations, pairwise, product
from math import isfinite
from statistics import correlation, fmean, median

GOALS = (1., 2., 3., 4.5, 6.5, 9.)
BANDS = dict(near=GOALS[:3], middle=GOALS[3:4], far=GOALS[4:], all=GOALS)
TOL = 1.e-8


def _index(rows):
    table = {(r["path"], r["goal"]): r for r in rows}
    paths = {p for p, _ in table}
    if len(table) != len(rows) or len(paths) != 8 or table.keys() != set(product(paths, GOALS)):
        raise ValueError("expected one row per path and goal on the eight-path ladder")
    if not all(isfinite(r[k]) for r in rows for k in ("before", "after", "energy")):
        raise ValueError("nonfinite ladder value")
    return dict(sorted(table.items()))


def _ranks(values):
    """Average occupied ranks for each exact tie."""
    ranks = {}
    lower = 0
    for v, count in sorted(Counter(values).items()):
        ranks[v] = lower + (count + 1) / 2
        lower += count
    return [ranks[v] for v in values]


def _correlations(rows, field):
    x = [r[field] for r in rows]
    y = [r["energy"] for r in rows]
    if len(set(x)) < 2 or len(set(y)) < 2:
        return dict(pearson=None, spearman=None)
    return dict(pearson=correlation(x, y), spearman=correlation(_ranks(x), _ranks(y)))


def _accuracy(pairs, field):
    n = matched = 0
    score = matched_score = 0.
    for a, b in pairs:
        # Never compare identical design levels, even if their endpoints differ.
        if a["goal"] == b["goal"] or a[field] == b[field]:
            continue
        credit = .5 if a["energy"] == b["energy"] else float(
            (a["energy"] < b["energy"]) == (a[field] < b[field]))
        n += 1
        score += credit
        if a["path"] == b["path"]:
            matched += 1
            matched_score += credit
    return dict(pairs=n, accuracy=score/n if n else None, matched_pairs=matched,
                matched_accuracy=matched_score/matched if matched else None)


def _ordering(pairs):
    pairs = list(pairs)
    return dict(**_accuracy(pairs, "goal"), final=_accuracy(pairs, "after"))


def _movement(rows):
    delta = [float(r["after"] - r["before"]) for r in rows]
    return dict(n=len(rows), mean_delta=fmean(delta), median_delta=median(delta),
                improved=sum(d < -TOL for d in delta))


def _groups(table):
    levels = {g: [r for (_, goal), r in table.items() if goal == g] for g in GOALS}
    bands = {name: [r for g in goals for r in levels[g]] for name, goals in BANDS.items()}
    return levels, bands


def summarize(rows):
    """Group by assigned goal throughout, including the final-distance sensitivity."""
    levels, bands = _groups(_index(rows))
    result = {}
    for name, group in bands.items():
        stats = _ordering(combinations(group, 2))
        stats.update(_movement(group), **_correlations(group, "goal"))
        stats["final"].update(_correlations(group, "after"))
        result[name] = stats
    by_goal = result["by_goal"] = {}
    for goal, group in levels.items():
        energies = [float(r["energy"]) for r in group]
        by_goal[f"{goal:g}"] = dict(**_movement(group),
            mean_before=fmean(r["before"] for r in group),
            mean_after=fmean(r["after"] for r in group),
            mean_energy=fmean(energies), median_energy=median(energies))
    result["adjacent"] = {f"{a:g}-{b:g}": _ordering(product(levels[a], levels[b]))
                          for a, b in pairwise(GOALS)}
    result["between"] = {f"{a}-{b}": _ordering(product(bands[a], bands[b]))
                         for a, b in combinations(("near", "middle", "far"), 2)}
    return result


def _differences(diffs):
    closer = sum(d < -TOL for d in diffs)
    farther = sum(d > TOL for d in diffs)
    return dict(n=len(diffs), closer=closer, farther=farther, tied=len(diffs)-closer-farther,
                mean_diff=fmean(diffs), median_diff=median(diffs))


def paired(living, fixed):
    """Living minus fixed-control endpoint distance, matched by path and goal."""
    a, b = _index(living), _index(fixed)
    if a.keys() != b.keys():
        raise ValueError("unmatched living and fixed paths")
    levels, bands = _groups({k: float(a[k]["after"] - b[k]["after"]) for k in a})
    return dict({name: _differences(d) for name, d in bands.items()},
                by_goal={f"{g:g}": _differences(d) for g, d in levels.items()})


def _self_test():
    rows = [dict(path=p, goal=g, before=g+1.e-6, after=g, energy=g)
            for p, g in product(range(8), GOALS)]
    s = summarize(rows)
    assert s["all"]["spearman"] == s["all"]["accuracy"] == 1
    assert s["all"]["improved"] == 48
    assert (s["all"]["pairs"], s["all"]["matched_pairs"]) == (960, 120)
    assert s["near"]["pairs"] == 192 and s["far"]["pairs"] == 64
    assert s["middle"]["accuracy"] is s["middle"]["pearson"] is None
    assert s["adjacent"]["3-4.5"]["pairs"] == 64
    assert s["between"]["near-middle"]["matched_pairs"] == 24
    flat = summarize([dict(r, energy=0., after=1.) for r in rows])["all"]
    assert flat["spearman"] is None and flat["accuracy"] == .5
    assert flat["final"]["accuracy"] is None
    reverse = summarize([dict(r, after=10-r["goal"]) for r in rows])["near"]
    assert reverse["accuracy"] == 1 and reverse["final"]["accuracy"] == 0
    offset = summarize([dict(r, energy=r["energy"] + 10*r["path"]) for r in rows])["all"]
    assert offset["matched_accuracy"] == 1 and offset["accuracy"] == 36/64
    living = [dict(r, after=r["after"] + (-.1, 1.e-10, .2, 0.)[r["path"] % 4])
              for r in reversed(rows)]
    diff = paired(living, rows)["by_goal"]["1"]
    assert (diff["closer"], diff["tied"], diff["farther"]) == (2, 4, 2)
    assert 0.025 < diff["mean_diff"] < 0.025000001


if __name__ == "__main__":
    _self_test()
