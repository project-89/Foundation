"""Choose from scores alone, then grade the sealed starts on archived backbones."""
from collections import defaultdict
from itertools import combinations
from math import isfinite
from statistics import mean, pstdev

from contact_panel import jobs, require


def _panels(rows):
    groups = defaultdict(list)
    for (bank, pid, gen, _), row in zip(jobs(), rows, strict=True):
        groups[bank, pid].append((gen, row))
    return groups


def _best(row):
    require(len(row) == 3 and all(map(isfinite, row)), "three finite start scores")
    return min(range(3), key=row.__getitem__)


def choices(scores):
    """Indices are panel-local. Stable minima keep the first start and archive row."""
    result = {}
    for arm, rows in scores.items():
        require(arm.startswith(("L_", "F_")), "backbone source")
        banks = result[arm] = {}
        for (bank, pid), group in _panels(rows).items():
            starts = [_best(row) for _, row in group]
            values = [float(row[k]) for (_, row), k in zip(group, starts, strict=True)]
            order = sorted(range(len(group)), key=values.__getitem__)
            by_gen = {}
            for i in order:
                by_gen.setdefault(group[i][0], i)
            banks.setdefault(bank, {})[pid] = dict(starts=starts, scores=values, order=order,
                                                   pick=order[0], by_gen=by_gen)
    return result


def _accuracy(values, errors, pairs):
    """Skip equal distances. Count strict wins and award half credit for score ties."""
    n = wins = ties = 0
    for i, j in pairs:
        if errors[i] == errors[j]:
            continue
        n += 1
        if values[i] == values[j]:
            ties += 1
        elif (values[i] < values[j]) == (errors[i] < errors[j]):
            wins += 1
    return dict(n=n, wins=wins, ties=ties, accuracy=(wins + .5*ties)/n if n else None)


def _panel(sel, names, errors, probe):
    values = sel["scores"]
    pairs = list(combinations(range(len(errors)), 2))
    same = [(i, j) for i, j in pairs if names[i] == names[j]]
    cross = [(i, j) for i, j in pairs if names[i] != names[j]]

    def ranks(pick, ids):
        closest = min(ids, key=errors.__getitem__)
        order = [i for i in sel["order"] if i in ids]
        return dict(pick=pick, picked_rmsd=errors[pick],
                    picked_rank=1 + sum(errors[i] < errors[pick] for i in ids),
                    closest_index=closest, closest_rmsd=errors[closest],
                    closest_energy_rank=1 + order.index(closest))

    by_gen = {}
    for gen, pick in sel["by_gen"].items():
        ids = [i for i, name in enumerate(names) if name == gen]
        by_gen[gen] = dict(**ranks(pick, ids), **_accuracy(values, errors, combinations(ids, 2)))
    k = _best(probe)
    native = float(probe[k])
    spread = pstdev(values)
    return dict(**ranks(sel["pick"], range(len(errors))), rmsd=errors, by_gen=by_gen,
                overall=_accuracy(values, errors, pairs), within=_accuracy(values, errors, same),
                cross=_accuracy(values, errors, cross), native_start=k, native_score=native,
                native_rank=1 + sum(v <= native for v in values),
                z=(native - mean(values))/spread if spread else None)


def grade(scores, probe_scores, selection):
    """Replay every decision before accessing measured geometry or native scores."""
    require(choices(scores) == selection, "candidate selection replay")
    require(scores.keys() == probe_scores.keys(), "probe arms")
    from centered_contact import ref
    from check_elastic_results import measured
    from check_twist_results import ca_rmsd
    from tip_archive import cases

    targets = {pid: measured(pid)[1] for pid in ref.PRIMARY_PDBS}
    panels = _panels(cases())
    result = {}
    for arm, banks in selection.items():
        source = "living" if arm.startswith("L_") else "frozen"
        probes = dict(zip(ref.PRIMARY_PDBS, probe_scores[arm], strict=True))
        out = result[arm] = {}
        for (bank, pid), group in panels.items():
            sel = banks[bank][pid]
            names = [gen for gen, _ in group]
            errors = [ca_rmsd(row["arms"][source][k]["bb"], targets[pid])
                      for (_, row), k in zip(group, sel["starts"], strict=True)]
            out.setdefault(bank, {})[pid] = _panel(sel, names, errors, probes[pid])
    return result
