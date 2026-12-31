"""CB-003U. Causal controllers and matched net storage allocation."""
import numpy as np

from average_paths import SIZE, WALL
from interior_design import I
from observer_model import read

ARMS = ('sham','single','broad','plan','refresh','adaptive','coast4','coast8')
ANCHOR, STEP, DIRECTIONS = read()
POWER = {d:np.linalg.matrix_power(STEP,d) for d in (4,8,12)}
BUDGET = .04**2/2
assert (ANCHOR[WALL]==.9575).all()


def state(k,s,j):
    return np.r_[k-ANCHOR,s-ANCHOR,1.,j]


def radius(z,n=3):
    lag = z[SIZE+I]-z[I]
    return np.sqrt(lag@lag+2*BUDGET/n)


def predict(z,d):
    return POWER[d][WALL]@z


def choose(z,d,correction=0.):
    """Penalize the worst wall and squared error at 12, assuming no later pulse."""
    base = z.copy()
    base[SIZE+I] = z[I]
    gain = POWER[12-d][np.ix_(WALL,SIZE+I)]
    errors = predict(base,12-d)+correction+radius(z)*DIRECTIONS@gain.T
    # When both errors have one sign, a common shift cancels in a pure
    # worst-wall ranking. The quadratic term also prices midpoint magnitude.
    risk = abs(errors).max(axis=1)+np.mean(errors**2,axis=1)/.02
    return int(np.argmin(risk))


def precommit(z):
    """After the common first write, simulate both remaining choices at launch."""
    ordered = {}
    for d in (4,8):
        z = POWER[4]@z
        ordered[d] = idx = choose(z,d)
        z[SIZE+I] = z[I]+radius(z)*DIRECTIONS[idx]
    return ordered


class Controller:
    def __init__(self,arm,k,s,j):
        assert arm in ARMS
        self.arm,self.j = arm,j
        self.initial = 0 if k[WALL].mean()<.9575 else 32
        self.accum = np.zeros(2)
        self.indices = {}
        self.forecasts = {}

    def step(self,d,k,s):
        a = self.arm
        if a=='sham' or (d and a in ('single','coast4')) or (d==8 and a=='coast8'):
            return s
        z = state(k,s,self.j)
        idx = self.initial
        if d:
            if a=='plan':
                idx = self.order[d]
            elif a=='refresh':
                idx = choose(z,d)
            elif a in ('adaptive','coast8'):
                self.accum += z[WALL]-predict(self.previous,4)
                shift = ((12-d)//4)*self.accum/(1+d//4)
                fresh = predict(z,12-d)
                self.forecasts[d] = dict(stale=predict(self.previous,16-d),fresh=fresh,
                                         learned=fresh+shift,correction=shift.copy())
                idx = choose(z,d,shift)
            else:
                assert a=='broad'
        self.indices[d] = idx
        changed = s.copy()
        changed[I] = k[I]+radius(z,1 if a=='single' else 3)*DIRECTIONS[idx]
        if a in ('adaptive','coast8'):
            self.previous = state(k,changed,self.j)
        if a=='plan' and d==0:
            self.order = precommit(state(k,changed,self.j))
        return changed
