"""CB-003Y. Causal controllers for full-support reference and half/full support withdrawal."""
import numpy as np

from average_paths import SIZE
from handoff_model import (COAST_HORIZON, DENSE_TIMES, HORIZON, SINGLE_TIMES,
                           SPARSE_TIMES, ramp_loads, read_model)
from interior_design import HIGH, I

MODEL = read_model()

# Branch specifications: (branch_key, regime, arm, alpha, horizon)
BRANCHES = (
    ('full_support', 'full_support', 'sham', 0.0, COAST_HORIZON),
    ('half_off_sham', 'half_off', 'sham', 0.5, HORIZON),
    ('half_off_single', 'half_off', 'single', 0.5, HORIZON),
    ('half_off_sparse', 'half_off', 'sparse', 0.5, HORIZON),
    ('half_off_dense', 'half_off', 'dense', 0.5, HORIZON),
    ('half_off_dense_distance', 'half_off', 'dense_distance', 0.5, HORIZON),
    ('full_off_sham', 'full_off', 'sham', 1.0, COAST_HORIZON),
    ('full_off_single', 'full_off', 'single', 1.0, HORIZON),
    ('full_off_sparse', 'full_off', 'sparse', 1.0, HORIZON),
    ('full_off_dense', 'full_off', 'dense', 1.0, COAST_HORIZON),
    ('full_off_dense_distance', 'full_off', 'dense_distance', 1.0, HORIZON),
    ('full_off_dense_half', 'full_off', 'dense_half', 1.0, HORIZON),
)

BRANCH_KEYS = tuple(b[0] for b in BRANCHES)
BRANCH_SPEC = {b[0]: dict(regime=b[1], arm=b[2], alpha=b[3], horizon=b[4]) for b in BRANCHES}


def batch_params(regime, batch):
    """Return batch-scaled budget, nominal distance, and schedule arrays from frozen P model."""
    if regime == 'full_support':
        return dict(budget=0.0, nominal_distance=0.0)
    return MODEL['regimes'][regime]['batches'][batch]


def loads_for(branch_key, j0):
    spec = BRANCH_SPEC[branch_key]
    return ramp_loads(float(j0), spec['alpha'], spec['horizon'])


def expected_budget(branch_key, batch):
    spec = BRANCH_SPEC[branch_key]
    arm = spec['arm']
    if arm == 'sham':
        return 0.0
    params = batch_params(spec['regime'], batch)
    if arm == 'dense_half':
        return 0.25 * float(params['budget'])
    if arm == 'dense_distance':
        return None
    return float(params['budget'])


def expected_distance(branch_key, batch):
    spec = BRANCH_SPEC[branch_key]
    if spec['arm'] == 'sham':
        return 0.0
    if spec['arm'] == 'dense_distance':
        return float(batch_params(spec['regime'], batch)['nominal_distance'])
    return None


def radius_write_high(k, s, fuel):
    """Radius-corrected interior lag reset along fixed positive +HIGH."""
    assert fuel > 0.0
    lag = (s - k)[I]
    radius = float(np.sqrt(lag @ lag + 2.0 * fuel))
    changed = s.copy()
    changed[I] = k[I] + radius * HIGH
    return changed


class Controller:
    """Fixed positive +HIGH interior controller for CB-003Y support substitution."""

    def __init__(self, branch_key, batch):
        spec = BRANCH_SPEC[branch_key]
        self.branch_key = branch_key
        self.regime = spec['regime']
        self.arm = spec['arm']
        self.batch = int(batch)
        params = batch_params(self.regime, self.batch)
        if self.arm == 'sham':
            self.schedule = {}
        elif self.arm == 'single':
            self.schedule = {0: float(params['budget'])}
        elif self.arm == 'sparse':
            self.schedule = dict(zip(SPARSE_TIMES, params['sparse_fuels'], strict=True))
        elif self.arm == 'dense':
            self.schedule = dict(zip(DENSE_TIMES, params['dense_fuels'], strict=True))
        elif self.arm == 'dense_half':
            self.schedule = dict(zip(DENSE_TIMES, params['dense_half_fuels'], strict=True))
        elif self.arm == 'dense_distance':
            self.schedule = dict(zip(DENSE_TIMES, params['distance_jumps'], strict=True))
        else:
            raise AssertionError(self.arm)

    def step(self, d, k, s):
        """Return (new_slow, active_flag_0_or_neg1, prescribed_or_realized_storage)."""
        if d not in self.schedule:
            return s, -1, 0.0
        val = float(self.schedule[d])
        if self.arm == 'dense_distance':
            lag = (s - k)[I]
            jump = val * HIGH
            changed = s.copy()
            changed[I] = s[I] + jump
            realized = float(lag @ jump + 0.5 * (val * val))
            return changed, 0, realized
        return radius_write_high(k, s, val), 0, val
