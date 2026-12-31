"""Rebuild the inline data used by the standalone CB-003C readout, from raw K and summary."""
import json
from pathlib import Path
import numpy as np

from interacting_study import filename
from interacting_stats import REPLICAS, N

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003c'


def data():
    boxes = json.loads((OUT/'summary.json').read_bytes())['boxes']
    rows = []
    for box in boxes:
        L, T = box['L'], box['T']
        item = dict(L=L, T=T, cutoff=box['living']['threshold'])
        for label in ('living', 'frozen'):
            a = box[label]
            item[label] = [a['planes']['zero']['difference']['lag2'], *a['screen_range']]
        history = []
        for r in range(REPLICAS):
            with np.load(OUT/filename(L, T, True, r)) as run:
                history.append(run['couplings'][:, [0, N-1, N, 2*N-2]])
        history = np.stack(history)
        item['paths'] = [history[i::2].mean(axis=0).tolist() for i in (0, 1)]
        rows.append(item)
    return rows


if __name__ == '__main__':
    page = (HERE/'walls-003c.html').read_text()
    embedded = page.split('const boxes=')[1].split(';')[0]
    assert data() == json.loads(embedded)
    print('Three box summaries and all displayed mean K trajectories match the receipts.')
