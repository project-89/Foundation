"""CB-003V. Allocate storage from causal forecasts. Every arm uses its own steering."""
import numpy as np

from observer_control import BUDGET, DIRECTIONS, I, POWER, SIZE, WALL, predict, state

ARMS = ('sham','single','equal','early','adaptive','swap')
FIXED = dict(sham=(0.,)*3, single=(BUDGET,0.,0.), equal=(BUDGET/3,)*3,
             early=(BUDGET/2,BUDGET/3,BUDGET/6))
H = .01


def allocate(z,d,remaining):
    """Future writes each reserve weight 2h². The current weight is h²+e²."""
    if d==8:
        return remaining
    e = float(abs(predict(z,12-d)).max())
    weight = e**2+H**2
    return remaining*weight/(weight+(2-d//4)*2*H**2)


def act(arm,d,k,s,j,remaining,donation=None):
    z = state(k,s,j)
    if arm=='adaptive':
        fuel = allocate(z,d,remaining)
    elif arm=='swap':
        # No donor direction, wall value or outcome is supplied.
        fuel = float(donation)
    else:
        fuel = FIXED[arm][d//4]
    if fuel==0.:
        assert arm in ('single','sham')
        return s,-1,0.
    assert 0<fuel<=remaining+1e-16
    lag = (s-k)[I]
    radius = np.sqrt(lag@lag+2*fuel)
    if d==0:
        idx = 0 if k[WALL].mean()<.9575 else 32
    else:
        # CB-003U fresh forecast with the chosen radius and no error extrapolation.
        z[SIZE+I] = z[I]
        gain = POWER[12-d][np.ix_(WALL,SIZE+I)]
        errors = predict(z,12-d)+radius*DIRECTIONS@gain.T
        loss = abs(errors).max(axis=1)+np.mean(errors**2,axis=1)/.02
        idx = int(np.argmin(loss))
    changed = s.copy()
    changed[I] = k[I]+radius*DIRECTIONS[idx]
    return changed,idx,fuel
