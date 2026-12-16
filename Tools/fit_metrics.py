"""Grade selected starts against the prior common-atom audit, after prediction."""
from collections import Counter, defaultdict

from centered_contact import ref
from tip_metrics import SITES

_CHARGE = {ref.AA_TO_IDX[code]: rows[0][-1] for code, rows in SITES.items()}


def _partners(pairs):
    out = defaultdict(set)
    for a, b in pairs:
        out[a].add(b)
        out[b].add(a)
    return out


def _pair_sets(pairs, empty, sequence):
    def ionic(a, b):
        (i, g), (j, h) = a, b
        return g == h == 5 and _CHARGE[sequence[i]] * _CHARGE[sequence[j]] < 0

    # Remove even dual-role contacts from both sides of the H-bond diagnostic.
    hb = {(a, b) for a, b in pairs if not ionic(a, b)}
    touching = {(a, b) for a, b in pairs if a in empty or b in empty}
    return dict(all_pairs=pairs, empty_pairs=touching, all_hb_pairs=hb, empty_hb_pairs=touching & hb)


def _target(groups, hits, sequence):
    empty = {(g["i"], g["slot"]) for g in groups if g["B"] > g["I"] == 0}
    # An atom contact can occur at both ends and at several atoms of one group.
    known = {tuple(sorted(((g["i"], g["slot"]), (j, h))))
             for g in groups for j, h, *_ in g["atom_hits"]}
    found = {((i, g), (j, h)) for i, g, j, h, _ in hits}
    # A disjoint, nonempty partner guess is both a false call and a miss.
    truth, prediction, common = _partners(known), _partners(found), _partners(known & found)
    measured, predicted, matched = (empty & d.keys() for d in (truth, prediction, common))
    sites = dict(empty=len(empty), measured=len(measured), predicted=len(predicted),
                 tp=len(matched), wrong_partner=len((measured & predicted) - matched))
    labels = [dict(site=list(s), measured=sorted(map(list, truth[s])),
                   predicted=sorted(map(list, prediction[s])), matched=sorted(map(list, common[s])))
              for s in sorted(empty)]
    counts = dict(sites=sites)
    observed = _pair_sets(known, empty, sequence)
    for name, pairs in _pair_sets(found, empty, sequence).items():
        counts[name] = dict(measured=len(observed[name]), predicted=len(pairs),
                            tp=len(pairs & observed[name]))
    return counts, labels


def _rates(counts):
    result = {}
    for name, row in counts.items():
        tp, n, m = row["tp"], row["predicted"], row["measured"]
        result[name] = dict(row, fp=n-tp, fn=m-tp,
                            precision=tp/n if n else None, recall=tp/m if m else None)
    return result


def partner_grade(packet, audit):
    """Pool counts across targets before computing precision and recall."""
    grades = {}
    for arm in next(iter(packet.values()))["rows"]:
        total, parts = defaultdict(Counter), {}
        for pid, case in packet.items():
            groups = audit["native"]["living"][pid]["common"]["groups"]
            row = case["rows"][arm][case["picks"][arm]]
            counts, labels = _target(groups, row["hits"], case["sequence"])
            for name, values in counts.items():
                total[name].update(values)
            parts[pid] = dict(_rates(counts), site_labels=labels)
        grades[arm] = dict(total=_rates(total), by_target=parts)
    return grades
