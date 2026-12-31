"""CB-003S. One timed choice, made before seeing any continuation."""
from itertools import product

import numpy as np

from average_paths import WALL
from interior_design import HIGH, I
from interior_score import X
from moving_calibration import INSIDE
from moving_score import calibration

RADII = dict(large=.04, medium=.008, small=.0014)
SIGNS = ('up', 'down')
TREATMENTS = ('sham',) + tuple(f'{a}_{s}' for a,s in product(RADII,SIGNS))
SENSORS = ('wall','interior')
Q = calibration()['pooled']
RESPONSE = np.linalg.solve(Q['D'], Q['B'])


def write(k,s,arm):
    """Replace nine interior lags. Opposite writes have identical final storage."""
    assert arm in TREATMENTS
    new = s.copy()
    if arm != 'sham':
        size, polarity = arm.split('_')
        a = RADII[size] if polarity == 'up' else -RADII[size]
        new[I] = k[I]+a*HIGH
    return new


def sign(error):
    return 'up' if error < 0 else 'down'


def plan(walls):
    return sign(walls.mean()-X)


def measure(walls, before_inside, current_inside):
    """Two separate sensors. The interior rule receives neither wall in its input."""
    shift = RESPONSE @ (current_inside-before_inside)
    return dict(wall=walls.mean()-X, interior=shift.mean())
