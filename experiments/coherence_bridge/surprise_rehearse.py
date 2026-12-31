"""CB-003S negative control. Supply recorded Q observations to every continuation.

The live and slow coordinates still exchange. Artificially breaking the
return path through the gauge observations must erase any policy gain.
"""
from pathlib import Path
from unittest.mock import patch

import numpy as np

import interacting_engine as engine
from matched_balance import anchors
from surprise_ledger import ledger
from surprise_paths import design, inspect_world, sample
from surprise_score import evaluate, world_score
from thickness_study import encode

HERE = Path(__file__).resolve().parent


class Playback:
    def __init__(self, tape, L, N, seed, hot, T):
        self._links = [np.zeros(2*N-1)]
        self.samples = iter(tape[seed])

    def step(self, h, v):
        self._links[0][:] = next(self.samples)
        return self.measure()

    def measure(self):
        p = self._links[0][None,:]
        return p[:,:11],p[:,11:]


def archived(start):
    with np.load(HERE/'receipts/cb-003q/world-{batch}-{rep}.npz'.format(**start),
                 allow_pickle=False) as raw:
        tape = {start['warm_seed']:raw['warm_plaq']}
        for i,r in enumerate('AB'):
            tape[start['settle_seeds'][i]] = raw[f'elastic_{r}_center_plaq'][:256]
            tape[start['gap_seeds'][i]] = raw[f'elastic_{r}_center_plaq'][256:320]
            tape[start['tail_seeds'][i]] = raw[f'elastic_{r}_minus_plaq'][256:]
        with patch.object(engine,'Chain',Playback):
            row = sample(tape,start,anchors()[1])
        for r in 'AB':
            np.testing.assert_array_equal(row[f'{r}_settle_post'],raw[f'elastic_{r}_center_post'][:16])
    return row


if __name__=='__main__':
    scores,records = [],[]
    for start in design():
        row = archived(start)
        checks = inspect_world(row,start,anchors()[1])
        assert checks['complete'] and checks['updates']==496 and checks['forks']==4
        records.append(ledger(row))
        scores.append(world_score(row))
    result = evaluate(scores)
    encode([result,records])
    assert not result['passed'] and all(t['ties']==32 for t in result['tests'].values())
    assert all(p==result['policies']['sham'] for p in result['policies'].values())
    print('Archived Q control. All selectors tied when observations cannot react to the write.')
    for f in ('residual','jump_error','state_error','source_error'):
        error = max(r[f] for r in records)
        assert error<1e-11
        print(f,error)
