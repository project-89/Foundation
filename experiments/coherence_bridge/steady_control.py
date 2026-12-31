"""CB-003Z. Parity-decoupled Pythagorean reset, batch-scaled schedules, and 13 branch specs."""
import numpy as np

from handoff_model import ramp_loads
from interior_design import HIGH, I
from observer_model import read as read_observer
from steady_model import HORIZON, PHASE1_LEN, read_model

MODEL = read_model()
_, _, _DIRS = read_observer()
SKEW = _DIRS[16].copy()
assert abs(float(HIGH @ SKEW)) < 1e-14
assert float(np.abs(SKEW + SKEW[::-1]).max()) < 1e-14

BRANCH_KEYS = (
    'full_support',
    'full_support_shock',
    'sham',
    'coast',
    'trickle',
    'maint_sparse',
    'trickle_distance',
    'trickle_shock',
    'coast_shock',
    'grad_plus',
    'grad_minus',
    'grad_sparse',
    'grad_distance',
)

BRANCH_SPEC = {
    'full_support':       dict(load_mode='full', even_kind='none',           odd_kind='none',     odd_sign=0.0,  shock=False),
    'full_support_shock': dict(load_mode='full', even_kind='none',           odd_kind='none',     odd_sign=0.0,  shock=True),
    'sham':               dict(load_mode='off',  even_kind='none',           odd_kind='none',     odd_sign=0.0,  shock=False),
    'coast':              dict(load_mode='off',  even_kind='coast',          odd_kind='none',     odd_sign=0.0,  shock=False),
    'trickle':            dict(load_mode='off',  even_kind='trickle',        odd_kind='none',     odd_sign=0.0,  shock=False),
    'maint_sparse':       dict(load_mode='off',  even_kind='maint_sparse',   odd_kind='none',     odd_sign=0.0,  shock=False),
    'trickle_distance':   dict(load_mode='off',  even_kind='trickle_dist',   odd_kind='none',     odd_sign=0.0,  shock=False),
    'trickle_shock':      dict(load_mode='off',  even_kind='trickle',        odd_kind='none',     odd_sign=0.0,  shock=True),
    'coast_shock':        dict(load_mode='off',  even_kind='coast',          odd_kind='none',     odd_sign=0.0,  shock=True),
    'grad_plus':          dict(load_mode='off',  even_kind='trickle',        odd_kind='dense',    odd_sign=1.0,  shock=False),
    'grad_minus':         dict(load_mode='off',  even_kind='trickle',        odd_kind='dense',    odd_sign=-1.0, shock=False),
    'grad_sparse':        dict(load_mode='off',  even_kind='trickle',        odd_kind='sparse',   odd_sign=1.0,  shock=False),
    'grad_distance':      dict(load_mode='off',  even_kind='trickle',        odd_kind='distance', odd_sign=1.0,  shock=False),
}
assert tuple(BRANCH_SPEC) == BRANCH_KEYS

ZERO_SUPPORT_KEYS = tuple(k for k in BRANCH_KEYS if BRANCH_SPEC[k]['load_mode'] == 'off')


def loads_for(branch_key, j0):
    """External wall load schedule j(d) for d = 0..39."""
    spec = BRANCH_SPEC[branch_key]
    if spec['load_mode'] == 'full':
        return np.full(HORIZON, float(j0), dtype=np.float64)
    return ramp_loads(float(j0), 1.0, HORIZON)


def expected_constraints(branch_key, batch):
    """Return exact expected storage/travel invariants over a full 40-update trajectory."""
    spec = BRANCH_SPEC[branch_key]
    bp = MODEL['batches'][batch]
    even_budget, p1_budget, p2_dist = None, None, None
    if spec['even_kind'] == 'none':
        even_budget = 0.0
    elif spec['even_kind'] == 'coast':
        even_budget = float(bp['b_ramp'])
    elif spec['even_kind'] in ('trickle', 'maint_sparse'):
        even_budget = float(bp['b_trickle_total'])
    elif spec['even_kind'] == 'trickle_dist':
        p1_budget = float(bp['b_ramp'])
        p2_dist = float(bp['maint_p2_nominal_distance'])

    odd_budget, odd_dist = None, None
    if spec['odd_kind'] == 'none':
        odd_budget = 0.0
        odd_dist = 0.0
    elif spec['odd_kind'] in ('dense', 'sparse'):
        odd_budget = float(MODEL['b_skew_total'])
    elif spec['odd_kind'] == 'distance':
        odd_dist = float(MODEL['grad_nom_dist'])

    return dict(even_budget=even_budget, p1_budget=p1_budget, p2_dist=p2_dist,
                odd_budget=odd_budget, odd_dist=odd_dist)


class Controller:
    """Parity-decoupled causal interior actuator (reads only current k, s at update d)."""

    def __init__(self, branch_key, batch):
        self.branch_key = branch_key
        self.spec = BRANCH_SPEC[branch_key]
        self.batch = int(batch)
        bp = MODEL['batches'][self.batch]

        ek = self.spec['even_kind']
        if ek == 'none':
            self.even_sched = [0.0] * HORIZON
            self.even_p2_mode = 'radius'
        elif ek == 'coast':
            self.even_sched = list(bp['coast_fuels'])
            self.even_p2_mode = 'radius'
        elif ek == 'trickle':
            self.even_sched = list(bp['trickle_fuels'])
            self.even_p2_mode = 'radius'
        elif ek == 'maint_sparse':
            self.even_sched = list(bp['maint_sparse_fuels'])
            self.even_p2_mode = 'radius'
        elif ek == 'trickle_dist':
            self.even_sched = list(bp['phase1_fuels']) + list(bp['trickle_distance_p2_jumps'])
            self.even_p2_mode = 'distance'
        else:
            raise ValueError(f'Unknown even_kind: {ek}')

        ok = self.spec['odd_kind']
        if ok == 'none':
            self.odd_sched = [0.0] * HORIZON
            self.odd_mode = 'radius'
        elif ok == 'dense':
            self.odd_sched = list(MODEL['grad_dense_fuels'])
            self.odd_mode = 'radius'
        elif ok == 'sparse':
            self.odd_sched = list(MODEL['grad_sparse_fuels'])
            self.odd_mode = 'radius'
        elif ok == 'distance':
            self.odd_sched = list(MODEL['grad_distance_jumps'])
            self.odd_mode = 'distance'
        else:
            raise ValueError(f'Unknown odd_kind: {ok}')
        self.odd_sign = float(self.spec['odd_sign'])

    def step(self, d, k, s):
        """Return (s_new, fuel_even, fuel_odd, dist_even, dist_odd) for update d."""
        ev = float(self.even_sched[d])
        ov = float(self.odd_sched[d])
        if ev == 0.0 and ov == 0.0:
            return s.copy(), 0.0, 0.0, 0.0, 0.0

        lag = s[I] - k[I]
        lag_e = 0.5 * (lag + lag[::-1])
        lag_o = 0.5 * (lag - lag[::-1])
        delta = np.zeros_like(lag)
        fuel_e, fuel_o, dist_e, dist_o = 0.0, 0.0, 0.0, 0.0

        if ev != 0.0:
            if self.even_p2_mode == 'distance' and d >= PHASE1_LEN:
                de = ev * HIGH
                fuel_e = float(lag_e @ de + 0.5 * ev * ev)
            else:
                rad_e = float(np.sqrt(float(lag_e @ lag_e) + 2.0 * ev))
                de = rad_e * HIGH - lag_e
                fuel_e = ev
            dist_e = float(np.linalg.norm(de))
            delta = delta + de

        if ov != 0.0:
            if self.odd_mode == 'distance':
                do = (self.odd_sign * ov) * SKEW
                fuel_o = float(lag_o @ do + 0.5 * ov * ov)
            else:
                rad_o = float(np.sqrt(float(lag_o @ lag_o) + 2.0 * ov))
                do = (self.odd_sign * rad_o) * SKEW - lag_o
                fuel_o = ov
            dist_o = float(np.linalg.norm(do))
            delta = delta + do

        s_new = s.copy()
        s_new[I] = s[I] + delta
        return s_new, fuel_e, fuel_o, dist_e, dist_o
