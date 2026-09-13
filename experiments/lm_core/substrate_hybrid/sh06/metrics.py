"""Finite-census ruler. No learner, transformer, filesystem or seed access."""
from collections import defaultdict
from fractions import Fraction

ARMS = ('treatment', 'substrate_reset', 'no_learning', 'whole_memory_scramble',
        'context_only', 'lookup', 'recurrent', 'unchanged_world_twin',
        'transformer_bypass')
THRESHOLD = Fraction(1, 128)


def correct(row):
    return int(type(row['action']) is bool and row['action'] is row['truth'])


def mean(values):
    values = list(values)
    if not values:
        raise ValueError('empty metric denominator')
    return Fraction(sum(values), len(values))


def number(value):
    value = Fraction(value)
    return {'numerator': value.numerator, 'denominator': value.denominator,
            'value': float(value)}


def summarize(rows):
    """Caller first authenticates exact full row census and truth independently."""
    grouped = defaultdict(list)
    for row in rows:
        grouped[row['arm']].append(row)
    if set(grouped) != set(ARMS):
        raise ValueError('missing metric arm')
    result = {}
    exposed = {}
    for arm in ARMS:
        data = grouped[arm]
        select = lambda boundary, cell: [r for r in data
                                        if r['boundary'] == boundary and r['cell'] == cell]
        accuracy = lambda boundary, cell: mean(correct(r) for r in select(boundary, cell))
        exposed[arm] = mean(correct(r) for r in data
                            if (r['cell'] == 0 and r['boundary'] >= 1) or
                               (r['cell'] == 1 and r['boundary'] >= 4))
        # New-world rescoring of pre-change actions is explicit, not old accuracy.
        old_for_new = mean(int(type(r['action']) is bool and
                              r['action'] is (r['truth'] if arm == 'unchanged_world_twin'
                                             else not r['truth'])) for r in select(4, 0))
        result[arm] = {
            'boundary_cell_accuracy': [[number(accuracy(b, c)) for c in range(2)]
                                       for b in range(14)],
            'acquisition_A': number(accuracy(1, 0)-accuracy(0, 0)),
            'acquisition_B': number(accuracy(4, 1)-accuracy(3, 1)),
            'revision_A': number(accuracy(13, 0)-old_for_new),
            'new_A_prechange_rescore': number(old_for_new),
            'A_retention_after_B': number(accuracy(4, 0)-accuracy(3, 0)),
            'B_revision_retention': [number(accuracy(b, 1)-accuracy(4, 1))
                                     for b in range(4, 14)],
            'exposed_accuracy': number(exposed[arm]),
        }
    contrasts = {arm: number(exposed['treatment']-exposed[arm])
                 for arm in ARMS if arm != 'treatment'}
    strongest = max(exposed['lookup'], exposed['recurrent'])
    contrasts['strongest_memory_comparator'] = number(exposed['treatment']-strongest)
    gains = [Fraction(result['treatment'][name]['numerator'],
                      result['treatment'][name]['denominator'])
             for name in ('acquisition_A', 'acquisition_B', 'revision_A')]
    causal = [exposed['treatment']-exposed[arm] for arm in
              ('substrate_reset', 'no_learning', 'whole_memory_scramble')]
    return {'arms': result, 'contrasts': contrasts,
            'descriptive_flags': {
                'acquisition_and_revision': all(x >= THRESHOLD for x in gains),
                'all_three_memory_ablations': all(x >= THRESHOLD for x in causal),
                'strongest_memory_comparator_advantage': exposed['treatment']-strongest >= THRESHOLD,
                'transformer_advantage': exposed['treatment']-exposed['transformer_bypass'] >= THRESHOLD},
            'inference_scope': 'exact finite corpus only; no population confidence claim'}
