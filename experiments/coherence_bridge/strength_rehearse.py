"""CB-003V negative control. Supply recorded Q observations to every continuation.

The live and slow coordinates still exchange. Artificially breaking the
return path through the gauge observations must erase any policy gain.
"""
from pathlib import Path
from unittest.mock import patch

import numpy as np

import interacting_engine as engine
from matched_balance import anchors
from surprise_rehearse import Playback
import strength_audit as audit
from strength_ledger import ledger
from strength_paths import design, inspect_world, sample
from strength_score import evaluate, world_score
from thickness_study import encode

HERE = Path(__file__).resolve().parent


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
    scores,records,independent = [],[],[]
    data = audit.geometry_u()
    for start in design():
        row = archived(start)
        checks = inspect_world(row,start,anchors()[1])
        assert checks['complete'] and checks['updates']==512 and checks['forks']==4
        records.append(ledger(row))
        scores.append(world_score(row))
        independent.append(audit.world(row,scores[-1],*data,ledger=records[-1]))
    result = evaluate(scores)
    audit.totals(independent,result)
    audit.family(independent,result['tests'])
    encode([result,records])
    assert not result['passed']
    assert all(t['ties']==32 for t in result['tests'].values())
    for p in result['policies'].values():
        assert p==result['policies']['sham']
    print('Archived Q control. All steering comparisons tied when observations cannot react to the write.')
    for f in ('residual','jump_error','state_error','source_error'):
        error = max(r[f] for r in records)
        assert error<1e-11
        print(f,error)
