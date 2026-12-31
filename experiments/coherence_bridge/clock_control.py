"""CB-003W. The third write can move earlier, with no change of allowance."""
import numpy as np

from observer_control import BUDGET, DIRECTIONS, I, SIZE, STEP, WALL, state
from strength_control import act

TIMES = (5,6,7,8)
FIXED = tuple(f'f{t}' for t in TIMES)
THRESHOLDS = {5:.016,6:.015,7:.014}
PROJECT = {d:np.linalg.matrix_power(STEP,12-d)[WALL] for d in (4,*TIMES)}


def urgency(d,k,s,j):
    """Forecast the larger absolute wall miss relative to home at 12 if left alone."""
    return float(abs(PROJECT[d]@state(k,s,j)).max())


def scheduled(e):
    return next((d for d,h in THRESHOLDS.items() if e>=h),8)


def tick(previous,d,k,s,j):
    # A decision is final. Only the current state is needed when still waiting.
    if previous is not None:
        return previous
    if d==8 or urgency(d,k,s,j)>=THRESHOLDS[d]:
        return d
    return None


def finish(d,k,s,j,remaining):
    """U's greedy direction, now at the actual delivery time."""
    assert d in TIMES and 0<remaining<BUDGET
    z = state(k,s,j)
    z[SIZE+I] = z[I]
    lag = (s-k)[I]
    radius = np.sqrt(lag@lag+2*remaining)
    p = PROJECT[d]
    errors = p@z+radius*DIRECTIONS@p[:,SIZE+I].T
    idx = int(np.argmin(abs(errors).max(axis=1)+np.mean(errors**2,axis=1)/.02))
    changed = s.copy()
    changed[I] = k[I]+radius*DIRECTIONS[idx]
    return changed,idx


def initial(k,s,j):
    return act('adaptive',0,k,s,j,BUDGET)


def second(k,s,j,first):
    partner,idx,amount = act('adaptive',4,k,s,j,BUDGET-first)
    return partner,idx,amount,BUDGET-first-amount
