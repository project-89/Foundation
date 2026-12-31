"""CB-003Z negative control & detachment stress test on archived CB-003Q playback.

When gauge observations cannot react to interior slow-partner writes:
- Every unshocked zero-support arm must produce identical wall trajectories.
- Every shocked zero-support arm (`trickle_shock`, `coast_shock`) must produce identical wall trajectories.
- All 8 policy-vs-policy Holm tests must tie 32/32 (0 wins, 0 losses, 32 ties).
- All 7 operational verdicts must be False.
- Full work/source/shock ledger residuals must close below 1e-11.
- Independent audit (`steady_audit.py`) must agree identically on playback AND detachment stress.
"""
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

import numpy as np

import interacting_engine as engine
from average_paths import WALL
from matched_balance import anchors
from steady_audit import audit as independent_audit
from steady_control import BRANCH_KEYS, BRANCH_SPEC
from steady_ledger import ledger
from steady_model import HORIZON, PHASE1_LEN
from steady_paths import design, inspect_world, sample
from steady_score import TEST_ORDER, summarize, world_record
from surprise_rehearse import Playback
from thickness_study import encode

HERE = Path(__file__).resolve().parent


def check_all_prior_seeds_disjoint():
    """Verify all 160 CB-003Z seeds are disjoint from all archived CB-003P..Y seeds on disk."""
    z_seeds = set()
    for st in design():
        z_seeds.update([int(st['warm_seed']), *[int(x) for x in st['settle_seeds']],
                        *[int(x) for x in st['branch_seeds']]])
    assert len(z_seeds) == 160

    prior_seeds = set()
    for tag in ('p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y'):
        rdir = HERE / f'receipts/cb-003{tag}'
        for path in sorted(rdir.glob('world-*.npz')):
            with np.load(path, allow_pickle=False) as f:
                prior_seeds.add(int(f['case'][5]))
                for key in f.files:
                    if key.endswith('_seeds'):
                        prior_seeds.update(int(x) for x in np.ravel(f[key]))
    assert z_seeds.isdisjoint(prior_seeds), f'Seed overlap: {z_seeds & prior_seeds}'
    return len(prior_seeds)


def archived(start, scale_plaq=1.0):
    with np.load(HERE / 'receipts/cb-003q/world-{batch}-{rep}.npz'.format(**start),
                 allow_pickle=False) as raw:
        tape = {start['warm_seed']: raw['warm_plaq']}
        for i, r in enumerate('AB'):
            tape[start['settle_seeds'][i]] = raw[f'elastic_{r}_center_plaq'][:256]
            # 512 sweeps (32 updates) + 128 sweeps (8 updates) = 640 sweeps (40 updates).
            ext = np.concatenate([raw[f'elastic_{r}_minus_plaq'],
                                  raw[f'elastic_{r}_plus_plaq'][:128]], axis=0)
            tape[start['branch_seeds'][i]] = ext * scale_plaq
        with patch.object(engine, 'Chain', Playback):
            row = sample(tape, start, anchors()[1])
        for r in 'AB':
            np.testing.assert_array_equal(row[f'{r}_settle_post'], raw[f'elastic_{r}_center_post'][:16])
    return row


def detachment_stress_check():
    """Trigger ordinary lower detachments (0.15) AND terminal shock-triggered exits (0.40)."""
    st = design()[0]
    row = archived(st, scale_plaq=0.15)
    info = inspect_world(row, st, anchors()[1])
    assert info['settle_complete'] and info['upper_ok']
    assert len(info['lower_detachments']) >= 20, f'Expected detachments, got {info["lower_detachments"]}'
    led = ledger(row)
    assert led['residual'] < 1e-11 and led['jump_error'] < 1e-11 and led['state_error'] < 1e-11
    assert led['zero_tail_ok']
    rec = world_record(row, led['paths'])
    assert not rec['arms']['sham']['intact_40']
    assert rec['arms']['sham']['mse_21_40'] is None
    assert rec['arms']['sham']['unavail_win_reps'] > 0
    assert not rec['arms']['trickle_shock']['intact_40']

    # Terminal shock-triggered detachment stress (`scale_plaq=0.40`, rep A full_support_shock exits at d=16).
    row_sh = archived(st, scale_plaq=0.40)
    info_sh = inspect_world(row_sh, st, anchors()[1])
    assert info_sh['settle_complete'] and info_sh['upper_ok']
    assert row_sh['A_full_support_shock_exit_info'].tolist() == [16, 1, 0, 1]
    led_sh = ledger(row_sh)
    assert led_sh['residual'] < 1e-11 and led_sh['jump_error'] < 1e-11 and led_sh['state_error'] < 1e-11
    assert led_sh['zero_tail_ok']
    j0 = float(row_sh['j'])
    np.testing.assert_allclose(led_sh['paths']['A_full_support_shock']['shock_source_delta'],
                               0.4 * j0, atol=1e-15, rtol=0)
    assert led_sh['paths']['A_trickle_shock']['shock_source_delta'] == 0.0
    assert led_sh['paths']['A_coast_shock']['shock_source_delta'] == 0.0
    return len(info['lower_detachments']), led['residual'], led_sh['residual']


if __name__ == '__main__':
    n_prior = check_all_prior_seeds_disjoint()
    print(f'Seed disjointness verified: 160 fresh CB-003Z seeds disjoint from {n_prior} archived P..Y seeds.')

    k_anchor = anchors()[1]
    records, ledgers = [], []
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        for st in design():
            row = archived(st, scale_plaq=1.0)
            info = inspect_world(row, st, k_anchor)
            assert info['settle_complete'] and info['full_support_complete'] and info['upper_ok']
            led = ledger(row)
            ledgers.append(led)
            records.append(world_record(row, led['paths']))
            np.savez(tmp_path / f"world-{st['batch']}-{st['rep']}.npz", **row)

            # Verify identical wall paths within unshocked off-load group and within shocked off-load group.
            for rep in ('A', 'B'):
                sham_post = row[f'{rep}_sham_post'][:, WALL]
                for bk in BRANCH_KEYS:
                    sp = BRANCH_SPEC[bk]
                    if sp['load_mode'] == 'off' and not sp['shock']:
                        np.testing.assert_array_equal(row[f'{rep}_{bk}_post'][:, WALL], sham_post)
                np.testing.assert_array_equal(row[f'{rep}_trickle_shock_post'][:, WALL],
                                              row[f'{rep}_coast_shock_post'][:, WALL])

        gates = dict(
            engine=True,
            response=True,
            settle=True,
            reference=True,
            domain=True,
            living=True,
            reconstruction=all(l['state_error'] < 1e-11 and l['source_error'] < 1e-10 for l in ledgers),
            work=all(l['residual'] < 1e-11 and l['jump_error'] < 1e-11 for l in ledgers),
            zero_tail=all(l['zero_tail_ok'] for l in ledgers),
        )
        assert all(gates.values()), gates
        summary = summarize(records, gates)
        (tmp_path / 'summary.json').write_bytes(encode(summary))
        independent_audit(tmp_path)

        # Also check withheld verdict handling when a gate is False.
        bad_gates = dict(gates, work=False)
        bad_sum = summarize(records, bad_gates)
        assert bad_sum['result'] is None
        (tmp_path / 'summary.json').write_bytes(encode(bad_sum))
        independent_audit(tmp_path)

    # All 8 policy-vs-policy tests must tie 32/32 on frozen-observation playback.
    policy_tests = [k for k in TEST_ORDER if k != 'trickle_shock_attenuation']
    for k in policy_tests:
        t = summary['tests'][k]
        assert (t['wins'], t['losses'], t['ties']) == (0, 0, 32), (k, t)
        assert not t['passed']

    # Every operational verdict must be False on frozen-observation playback.
    for vkey in ('persistence_passed', 'maint_pacing_passed', 'shock_recovery_passed',
                 'grad_reversal_passed', 'grad_pacing_passed', 'gauge_reversal_passed',
                 'core_physics_passed', 'probe_readiness_passed', 'all_passed'):
        assert not summary['result'][vkey], (vkey, summary['result'][vkey])

    # Load regimes must still separate cleanly.
    m_fs = summary['arms']['full_support']['mean_err_21_40']
    m_sh = summary['arms']['sham']['mean_err_21_40']
    assert m_fs > m_sh, (m_fs, m_sh)

    n_det, det_res, sh_det_res = detachment_stress_check()
    print('Archived Q negative control passed: all 8 policy tests tied 32/32, all 7 verdicts False.')
    print(f'  full_support mean_21_40={m_fs:+.5f} vs sham={m_sh:+.5f}')
    for fld in ('residual', 'jump_error', 'state_error', 'source_error'):
        err = max(l[fld] for l in ledgers)
        assert err < 1e-11 if fld != 'source_error' else err < 1e-10
        print(f'  max {fld}: {err:.3e}')
    print(f'Detachment stress passed: {n_det} ordinary detachments (res={det_res:.3e}), '
          f'terminal shock-exit source jump verified (res={sh_det_res:.3e})')
