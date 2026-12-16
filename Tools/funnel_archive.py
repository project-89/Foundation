"""Seal score-only blind picks, then grade the same candidates before and after fitting.

Indices are zero-based within a target. Ranks start at one. Diagnostics contrast
the closest *input* among an arm's selected starts with its score winner. Keep the
older minimum-eq start convention separate. No geometry influences selection.
"""
from collections import defaultdict
from itertools import islice

import numpy as np
from scipy.spatial.distance import cdist

from contact_panel import jobs, ref, require
from tip_rank import _best, _panel


ARMS = tuple(f"L_{rule}_{law}" for rule in ("wide", "cone", "pin", "flex")
             for law in ("live", "fixed"))
DETAIL = ("L_flex_live", "L_cone_live", "L_wide_live", "L_flex_fixed")
BLIND_COUNT = 72


def _groups(rows):
    # contact_panel.jobs is target-major, then generator, then seed.
    schedule = jobs()
    require([k for k, job in enumerate(schedule) if job[0] == "blind"] ==
            list(range(BLIND_COUNT)), "blind prefix")
    groups = defaultdict(list)
    for (_, pid, gen, seed), row in zip(schedule[:BLIND_COUNT], rows, strict=True):
        groups[pid].append((gen, seed, row))
    return groups


def _scores(row, arm):
    return [r["score"] for r in row[arm]]


def choices(rows):
    """Only read trial scores. Exact ties keep the first start and archive row."""
    groups = _groups(rows)
    result = {}
    for arm in ARMS:
        result[arm] = {}
        for pid, group in groups.items():
            scores = [_scores(row, arm) for _, _, row in group]
            starts = [_best(s) for s in scores]
            values = [float(s[k]) for s, k in zip(scores, starts, strict=True)]
            order = sorted(range(len(group)), key=values.__getitem__)
            by_gen = {}
            for i in order:
                by_gen.setdefault(group[i][0], i)
            result[arm][pid] = dict(starts=starts, scores=values, order=order,
                                    pick=order[0], by_gen=by_gen)
    return result


def _area(bb, atoms):
    """Shrake-Rupley area loss in A^2, including both sides and adjacent residues."""
    from tip_metrics import BB, RAD

    k = np.arange(256)
    azimuth = k*np.pi*(3.-np.sqrt(5.))
    z = 1.-2.*(k+.5)/len(k)
    xy = np.sqrt(1.-z*z)
    sphere = np.column_stack((xy*np.cos(azimuth), xy*np.sin(azimuth), z))

    records = []
    for i, (frame, side) in enumerate(zip(bb, atoms, strict=True)):
        for name, pos in (*zip(BB, frame, strict=True), *sorted(side.items())):
            records.append((i, RAD[name[0]]+1.4, pos))
    ids, radii, centers = map(np.asarray, zip(*records))
    near = cdist(centers, centers) < radii[:, None] + radii
    np.fill_diagonal(near, False)
    isolated = chain = 0.
    for i, neighbors in enumerate(near):
        points = centers[i] + radii[i]*sphere
        occluded = cdist(points, centers[neighbors], "sqeuclidean") < radii[neighbors]**2
        same = ids[neighbors] == ids[i]
        area = 4.*np.pi*radii[i]**2/len(points)
        isolated += area*np.count_nonzero(~occluded[:, same].any(axis=1))
        chain += area*np.count_nonzero(~occluded.any(axis=1))
    return dict(isolated=float(isolated), chain=float(chain), buried=float(isolated-chain))


def _contacts(aa, hits):
    """Count positive group maxima, not individual atom pairs or H bonds."""
    charge = [int(ref.AA_LIST[a] in "KR") - int(ref.AA_LIST[a] in "DE") for a in aa]
    totals = dict(all=0, ionic=0, nonionic=0, all_ge025=0, ionic_ge025=0, nonionic_ge025=0)
    for i, g, j, h, strength in hits:
        kind = "ionic" if g == h == 5 and charge[i]*charge[j] < 0 else "nonionic"
        for key in ("all", kind):
            totals[key] += 1
            if strength >= .25:
                totals[key+"_ge025"] += 1
    return totals


def _budget(t, r):
    """Sitewise capped contact credit against frozen input B, unrelated to ASA units."""
    b = np.asarray(t["sites"])[:, 2]
    internal = np.asarray(r["I"])
    require(b.shape == internal.shape, "site ledger")
    credit = float(np.minimum(b, internal).sum())
    total = float(b.sum())
    unmet = total-credit
    require(abs(1.6*unmet-r["polar"]) < 1.e-6, "site deficit")
    return dict(input_B=total, final_I=float(internal.sum()), credit=credit, unmet=unmet,
                satisfaction=credit/total if total else None)


def _components(t, r):
    # exchange_model.trial stores raw and several diagnostics that are NOT
    # additive. The previous clash, polar and disulfide terms are removed.
    from bend_model import FIELDS

    inherited = {k: t["terms"][k] for k in (*FIELDS[2:], "excess")
                 if k not in ("clash", "raw", "disulfide")}
    inherited.update(rama=t["rama"], omega=t["omega"])
    offset = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    require(abs(sum(inherited.values())-offset) < 1.e-6, "inherited score")
    parts = dict(inherited, clash=r["clash"], polar=r["polar"], internal=r["internal"])
    require(abs(sum(parts.values())-r["score"]) < 1.e-6, "fitted score")
    return offset, parts


def _diagnostics(arm, sel, before, after, group, inputs, archive):
    def endpoint(i, j, initial, final):
        gen, seed, row = group[i]
        case = inputs[i][2]
        t = case["arms"]["living"][j]
        r = row[arm][j]
        offset, parts = _components(t, r)
        return dict(index=i, start=j, generator=gen, seed=seed, before=initial, after=final,
                    score=r["score"], offset=offset, components=parts, budget=_budget(t, r),
                    contacts=_contacts(case["sequence"], r["hits"]),
                    final_asa=_area(r["bb"], r["atoms"]))

    def selected(i):
        return endpoint(i, sel["starts"][i], before["rmsd"][i], after["rmsd"][i])

    close = selected(before["closest_index"])
    chosen = selected(sel["pick"])
    gap = {k: close[k]-chosen[k] for k in ("score", "offset", "before", "after")}
    for field in ("components", "budget", "contacts", "final_asa"):
        gap[field] = {k: v-chosen[field][k] if v is not None and chosen[field][k] is not None
                      else None for k, v in close[field].items()}
    result = dict(closest=close, chosen=chosen, gap=gap)
    initial, i, j, target = archive
    if (i, j) != (close["index"], close["start"]):
        from check_twist_results import ca_rmsd
        final = ca_rmsd(group[i][2][arm][j]["bb"], target)
        result["archive_closest"] = endpoint(i, j, initial, final)
    return result


def grade(blind, probe):
    """Replay the sealed decisions before accessing measured backbones."""
    require(blind["choices"] == choices(blind["rows"]), "blind selection replay")
    from tip_archive import INPUT, PROBE_INPUT, PINS, cases
    for packet, path in ((blind, INPUT), (probe, PROBE_INPUT)):
        require(packet["input_sha256"] == PINS[path], "archive input pin")
        for row, starts in zip(packet["rows"], packet["starts"], strict=True):
            require(set(row) == set(ARMS) and
                    starts == {a: _best(_scores(row, a)) for a in ARMS}, "start replay")

    from check_elastic_results import measured
    from check_twist_results import ca_rmsd
    inputs = _groups(islice(cases(), BLIND_COUNT))
    references = dict(zip(ref.PRIMARY_PDBS, probe["rows"], strict=True))
    panels, probes = ({a: {} for a in ARMS} for _ in range(2))
    diagnostics = {a: {} for a in DETAIL}
    for pid, item in zip(ref.PRIMARY_PDBS, cases(True), strict=True):
        target = measured(pid)[1]
        reference = references[pid]
        for arm in ARMS:
            j = _best(_scores(reference, arm))
            r = reference[arm][j]
            t = item["arms"]["living"][j]
            probes[arm][pid] = dict(start=j, score=r["score"],
                before=ca_rmsd(t["bb"], target), after=ca_rmsd(r["bb"], target))

    for pid, group in _groups(blind["rows"]).items():
        target = measured(pid)[1]
        names = [gen for gen, _, _ in group]
        starts = [item["arms"]["living"] for _, _, item in inputs[pid]]
        initial = [[ca_rmsd(t["bb"], target) for t in ts] for ts in starts]
        old = [_best([t["eq"] for t in ts]) for ts in starts]
        archive = min((initial[i][j], i, j) for i, j in enumerate(old))
        for arm in ARMS:
            sel = blind["choices"][arm][pid]
            first = [initial[i][j] for i, j in enumerate(sel["starts"])]
            last = [ca_rmsd(row[arm][j]["bb"], target)
                    for (_, _, row), j in zip(group, sel["starts"], strict=True)]
            scores = _scores(references[pid], arm)
            before = _panel(sel, names, first, scores)
            after = _panel(sel, names, last, scores)
            panels[arm][pid] = dict(after, before=before)
            if arm in DETAIL:
                diagnostics[arm][pid] = _diagnostics(arm, sel, before, after, group,
                                                       inputs[pid], (*archive, target))
    return dict(panels=panels, probes=probes, diagnostics=diagnostics)
