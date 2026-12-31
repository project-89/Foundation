"""Rebuild or verify the chart data from the CB-003E measurements."""
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
PAGE = HERE/'stiffness-003e.html'
RUN = HERE/'receipts/cb-003e'


def charts():
    rows = []
    for b in json.loads((RUN/'summary.json').read_text())['boxes']:
        L, T = b['L'], b['T']
        f = b['fixed']
        paths = []
        for r in range(8):
            with np.load(RUN/f'L{L}-T{T}-live-{r}.npz', allow_pickle=False) as raw:
                k = raw['K']
                paths.append(k[:, [0, 11]].mean(axis=1).round(6).tolist())
        rows.append(dict(L=L, T=T, status=b['status'], matched=b['living']['candidate'],
                         leading=f['leading'], high=f['sensitivity_max'], low=f['min_estimate'],
                         even=f['parities']['even'][-1], odd=f['parities']['odd'][-1],
                         paths=paths))
    return rows


if __name__ == '__main__':
    left, part = PAGE.read_text().split('const boxes=', 1)
    raw, right = part.split(';', 1)
    data = json.dumps(charts(), separators=(',', ':'), allow_nan=False)
    if sys.argv[1:] == ['write']:
        PAGE.write_text(left+'const boxes='+data+';'+right)
    else:
        assert data == raw
        print('Chart data match all three box summaries and 24 wall histories.')
