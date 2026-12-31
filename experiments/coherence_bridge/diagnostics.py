"""Descriptive checks on the locked CB-001 summary. No additional decision tests."""
import json
from pathlib import Path


def describe(summary):
    def gap(row):
        slopes = [row['D_phi'], row['D_psi'], *(v['intrinsic'] for v in row['TT'])]
        return max(slopes) - min(slopes)

    rows = summary['results']
    masses = sorted({r['M'] for r in rows})
    grouped = []
    for test in summary['contrasts']:
        key = {k: test[k] for k in ('p', 'beta', 'mapping')}
        subset = [r for r in rows if all(r[k] == val for k, val in key.items())]
        gaps = [dict(M=m, max_gap=max(gap(r) for r in subset if r['M'] == m))
                for m in masses]
        assert max(v['max_gap'] for v in gaps) == test['max_gap']
        grouped.append(dict(**key, by_mass=gaps))

    # At fixed n, M and q the time-corrected mixed vertex is linear in
    # (log bond, log b, log mass squared). Use both metric components.
    half_error, shift_error = [], []
    for point in sorted({(r['n'], r['M'], r['scale']) for r in rows}):
        matches = {(r['p'], r['beta'], r['mapping']): r for r in rows
                   if (r['n'], r['M'], r['scale']) == point}
        for name in ('D_phi', 'D_psi'):
            half_error.append(abs(matches[0,1,'mid'][name] - matches[1,0,'mid'][name]/2))
            shifts = [matches[p,b,'ends'][name] - matches[p,b,'mid'][name]
                      for p,b in ((1,0), (0,1), (0,0))]
            shift_error.append(max(shifts) - min(shifts))
    return dict(by_prescription=grouped, max_midpoint_half_residual=max(half_error),
                max_shift_range=max(shift_error))


if __name__ == '__main__':
    path = Path(__file__).resolve().parent/'receipts/cb-001/summary.json'
    print(json.dumps(describe(json.loads(path.read_bytes())), indent=2, allow_nan=False))
