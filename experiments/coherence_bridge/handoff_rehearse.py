"""CB-003Y negative control. Supply recorded Q observations to all twelve branches.

When gauge observations cannot react to interior slow-partner writes:
- Every interior policy within half_off must produce identical wall trajectories.
- Every interior policy within full_off must produce identical wall trajectories.
- All four confirmatory Holm tests must tie (32/32 ties), while full_support,
  half_off, and full_off still separate due to their different external wall loads.
"""
from pathlib import Path
from unittest.mock import patch

import numpy as np

import interacting_engine as engine
import handoff_audit as audit
from handoff_control import BRANCH_KEYS, BRANCH_SPEC
from handoff_ledger import ledger
from handoff_paths import design, inspect_world, sample
from handoff_score import evaluate, world_score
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
            # Full 32-update (512-sweep) archived block covers both 20- and 32-update branches.
            tape[start['handoff_seeds'][i]] = raw[f'elastic_{r}_minus_plaq']
        with patch.object(engine, 'Chain', Playback):
            row = sample(tape, start, anchors()[1])
        for r in 'AB':
            np.testing.assert_array_equal(row[f'{r}_settle_post'], raw[f'elastic_{r}_center_post'][:16])
    return row


if __name__ == '__main__':
    scores, records, independent = [], [], []
    anchor, sched = audit.load_reference()
    for start in design():
        row = archived(start)
        checks = inspect_world(row, start, anchors()[1])
        assert checks['settle_complete'] and checks['full_support_complete'] and checks['upper_ok']
        records.append(ledger(row))
        scores.append(world_score(row, records[-1]))
        independent.append(audit.world(row, scores[-1], anchor, sched, ledger_rec=records[-1]))
    zero_ok = all(r['zero_tail_ok'] for r in records)
    assert zero_ok
    result = evaluate(scores, zero_tail_verified=zero_ok)
    audit.family_and_verdicts(independent, result)
    encode([result, records])

    # All four confirmatory tests must tie completely.
    assert not any(result['verdicts'][k] for k in (
        'half_off_substitution_passed', 'half_off_pacing_passed',
        'full_off_substitution_passed', 'full_off_pacing_passed', 'all_passed'))
    assert all(t['ties'] == 32 for t in result['tests'].values())

    # Within each regime, every interior policy must tie identically on wall outcomes (updates 12..20).
    ignore = {'ledger', 'coast_32', 'intact_32', 'walls_32', 'mean_32', 'coast_16_20'}
    for reg in ('half_off', 'full_off'):
        sham = {k: v for k, v in result['branches'][f'{reg}_sham'].items() if k not in ignore}
        for bkey in BRANCH_KEYS:
            if BRANCH_SPEC[bkey]['regime'] == reg:
                sub = {k: v for k, v in result['branches'][bkey].items() if k not in ignore}
                assert sub == sham, f'Regime wall mismatch on {bkey}'

    # Regimes themselves must still separate because external wall load j(d) differs.
    m_full = result['branches']['full_support']['mean_signed']
    m_half = result['branches']['half_off_sham']['mean_signed']
    m_zero = result['branches']['full_off_sham']['mean_signed']
    assert m_full > m_half > m_zero, f'Expected regime separation, got {m_full}, {m_half}, {m_zero}'

    print('Archived Q control passed: all interior policies tied within each regime while regimes separated.')
    print(f'Regime mean signed wall (12..20): full_support={m_full:+.5f}, half_off={m_half:+.5f}, full_off={m_zero:+.5f}')
    for f in ('residual', 'jump_error', 'state_error', 'source_error'):
        error = max(r[f] for r in records)
        assert error < 1e-11
        print(f, error)
