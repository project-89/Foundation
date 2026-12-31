"""CB-003X negative control. Supply recorded Q observations to all nine arms.

When gauge observations cannot react to interior slow-partner writes, all nine
arms must produce identical wall trajectories and tie on every paired test.
"""
from pathlib import Path
from unittest.mock import patch

import numpy as np

import interacting_engine as engine
import cadence_audit as audit
from cadence_ledger import ledger
from cadence_paths import design, inspect_world, sample
from cadence_score import evaluate, world_score
from matched_balance import anchors
from surprise_rehearse import Playback
from thickness_study import encode

HERE = Path(__file__).resolve().parent


def archived(start):
    with np.load(HERE / 'receipts/cb-003q/world-{batch}-{rep}.npz'.format(**start),
                 allow_pickle=False) as raw:
        tape = {start['warm_seed']: raw['warm_plaq']}
        for i, r in enumerate('AB'):
            tape[start['settle_seeds'][i]] = raw[f'elastic_{r}_center_plaq'][:256]
            tape[start['shock_seeds'][i]] = raw[f'elastic_{r}_minus_plaq'][192:512]
        with patch.object(engine, 'Chain', Playback):
            row = sample(tape, start, anchors()[1])
        for r in 'AB':
            np.testing.assert_array_equal(row[f'{r}_settle_post'], raw[f'elastic_{r}_center_post'][:16])
    return row


if __name__ == '__main__':
    scores, records, independent = [], [], []
    ref = audit.load_reference()
    for start in design():
        row = archived(start)
        checks = inspect_world(row, start, anchors()[1])
        assert checks['complete'] and checks['updates'] == 752 and checks['forks'] == 4
        records.append(ledger(row))
        scores.append(world_score(row, records[-1]))
        independent.append(audit.world(row, scores[-1], *ref, ledger_rec=records[-1]))
    result = evaluate(scores)
    audit.totals(independent, result)
    audit.family(independent, result['tests'])
    encode([result, records])
    assert not result['pacing_passed'] and not result['passed']
    assert all(t['ties'] == 32 for t in result['tests'].values())
    sham_wall = {k: v for k, v in result['policies']['sham'].items() if k != 'ledger'}
    for name, pol in result['policies'].items():
        wall_only = {k: v for k, v in pol.items() if k != 'ledger'}
        assert wall_only == sham_wall, f'Mismatch on {name}'
    print('Archived Q control. All 9 arms tied identically when observations cannot react to writes.')
    for f in ('residual', 'jump_error', 'state_error', 'source_error'):
        error = max(r[f] for r in records)
        assert error < 1e-11
        print(f, error)
