"""CB-003M. Reuse CB-003L per-start scoring, with three planned D contrasts."""
from average_verdict import MEASURES, adjust, late, paired, series
from filter_paths import MODES, REPEATS


def evaluate(worlds, x, checks):
    assert [(w['batch'],w['rep']) for w in worlds]==[(b,i) for b in range(4) for i in range(8)]
    eligible = all(checks.values())
    modes = {m:dict(repeats=series(worlds,m,x)) for m in MODES}
    result = dict(eligible=eligible, modes=modes, comparisons={})
    if not eligible:
        return result
    for name, mode in modes.items():
        rows = [late(w,name,x) for w in worlds]
        mode['starts'] = rows
        mode.update({f:sum(r[f] for r in rows) for f in ('held','wide')})
        mode.update({f:sum(r[f] for r in rows)/len(rows)
                     for f in ('scatter','midpoint_sq','peak_gap','center_sq')})
        mode['target'] = mode['held']>=24 and all(t['legacy_counts'] for t in mode['repeats'].values())
    family = []
    treatment = 'full_filter'
    for base in ('full','elastic','thin_filter'):
        before, after = modes[base], modes[treatment]
        tests = {}
        for f in MEASURES:
            tests[f] = paired([r[f] for r in after['starts']], [r[f] for r in before['starts']],
                              higher=f=='held')
            family.append(tests[f])
        improved = (after['held']>before['held'] and after['wide']<before['wide'] and
                    all(after[f]<before[f] for f in ('scatter','midpoint_sq','peak_gap')))
        result['comparisons'][base] = dict(treatment=treatment, tests=tests, directions=improved)
    adjust(family)
    for comp in result['comparisons'].values():
        comp['passed'] = comp['directions'] and all(t['adjusted']<=.05 for t in comp['tests'].values())
    result['passed'] = modes[treatment]['target'] and all(c['passed'] for c in result['comparisons'].values())
    return result
