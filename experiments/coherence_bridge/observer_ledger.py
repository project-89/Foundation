"""CB-003U. Reconstruct every exchange step and sum the actual storage jumps."""
from itertools import product

import numpy as np

from interior_design import I
from interior_paths import REPEATS, KICKS, WALL, stem
from observer_control import BUDGET
from surprise_ledger import segments
from observer_paths import ARMS, DELAYS

FLOW = ('rate_work','dissipation','partner_loss','correction','weighted',
        'align_work','cost','source_in','source_out','source_net')


def ledger(row):
    paths = list(product(REPEATS,KICKS,ARMS))
    settle = [r+'_settle' for r in REPEATS]
    groups = [segments(row,settle)]
    for d in DELAYS:
        groups.append(segments(row,[f'{stem(*p)}_{d}' for p in paths]))
    accounts = {k:v for group in groups for k,v in group['accounts'].items()}
    residual = max(g['residual'] for g in groups)
    jump_error = 0.
    def motion(names):
        # Splits mark potential reset times, not independent runs.
        return float(np.stack([abs(row[n+'_post']-row[n+'_pre']).max(axis=0)
                               for n in names]).max(axis=0).min())
    minimum = min(motion([n]) for n in settle)
    totals = {}
    for r,kick,arm in paths:
        prefix = r+'_settle'
        name = stem(r,kick,arm)
        parts = [f'{name}_{d}' for d in DELAYS]
        minimum = min(minimum,motion(parts))
        shock = row[parts[0]+'_pre'][0]-row[prefix+'_post'][-1]
        transfer = 10*float(row['j'])*float(shock[WALL].sum())
        prev = prefix
        inputs,distances = [],[]
        count = dict(sham=0,single=1,coast4=1,coast8=2).get(arm,3)
        portion = BUDGET if arm=='single' else BUDGET/3
        for i,n in enumerate(parts):
            diff = accounts[n]['initial_storage']-accounts[prev]['final_storage']
            inputs.append(diff)
            distances.append(float(np.linalg.norm((row[n+'_slow'][0]-row[prev+'_slow'][-1])[I])))
            jump_error = max(jump_error,abs(diff-(portion if i<count else 0.)))
            prev = n
        jump = sum(inputs)
        jump_error = max(jump_error,abs(jump-count*portion))
        total = {f:sum(accounts[n][f] for n in [prefix,*parts]) for f in FLOW}
        final = accounts[prev]['final_storage']
        balance = (total['rate_work']+jump-total['dissipation']-total['partner_loss']
                   -total['correction']-final)
        source = 10*float(row['j'])*float((row[prev+'_post'][-1]-row['warm_K'])[WALL].sum())
        residual = max(residual,abs(balance),abs(total['source_net']+transfer-source))
        totals[name] = dict(**total,shock_transfer=transfer,write=jump,reset_distance=sum(distances),
                            jumps=inputs,distances=distances,terminal=final)
    return dict(paths=totals,jump_error=jump_error,residual=residual,min_motion=minimum,
                min_block=min(g['min_block'] for g in groups),
                source_error=max(g['source_error'] for g in groups),
                state_error=max(g['state_error'] for g in groups))
