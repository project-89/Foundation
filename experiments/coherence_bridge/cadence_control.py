"""CB-003X. Causal controllers for sparse, dense, half-budget, distance-matched, and rollout arms."""
import numpy as np

from average_paths import SIZE, WALL
from cadence_model import DENSE_TIMES, SPARSE_TIMES, read_model
from clock_control import finish as w_finish, initial as w_initial, second as w_second
from observer_control import BUDGET, DIRECTIONS, I, STEP, state

ARMS = ('sham', 'single', 'sparse', 'w_f6', 'dense', 'dense_half',
        'dense_distance', 'dense_plan', 'dense_live')

MODEL = read_model()
SPARSE_FUELS = dict(zip(SPARSE_TIMES, MODEL['sparse']['fuels'], strict=True))
DENSE_FUELS = np.array(MODEL['dense']['fuels'], dtype=float)
DENSE_HALF_FUELS = np.array(MODEL['dense_half']['fuels'], dtype=float)
DENSE_DIST_JUMPS = np.array(MODEL['dense_distance']['jumps'], dtype=float)
SPARSE_NOMINAL_DISTANCE = float(MODEL['sparse']['nominal_distance'])
STEP_T = STEP.T.copy()


def opposing_index(k):
    """Initial opposing HIGH direction from the observed wall mean at launch."""
    return 0 if float(k[WALL].mean()) < 0.9575 else 32


def radius_write(k, s, idx, fuel):
    """Set interior slow partners to radius sqrt(||lag||^2 + 2*fuel) along DIRECTIONS[idx]."""
    assert fuel > 0.0
    lag = (s - k)[I]
    radius = float(np.sqrt(lag @ lag + 2.0 * fuel))
    changed = s.copy()
    changed[I] = k[I] + radius * DIRECTIONS[idx]
    return changed


def choose_rollout(z, d, fuels, opp_dir):
    """Choose direction at step d minimizing full-window (t=12..20) wall loss.

    Propagates all 64 unit directions in the (HIGH, skew) plane through the
    exact remaining scheduled opposing-HIGH writes (d+1..10) with carryover
    radius updates, then scores worst-wall and mean-squared wall error over
    updates 12..20.
    """
    assert 1 <= d <= 10
    lag = z[SIZE + I] - z[I]
    r0 = float(np.sqrt(lag @ lag + 2.0 * fuels[d]))
    batch = np.tile(z, (len(DIRECTIONS), 1))
    batch[:, SIZE + I] = batch[:, I] + r0 * DIRECTIONS
    window = []
    for step_idx in range(d, 20):
        batch = batch @ STEP_T
        nxt = step_idx + 1
        if nxt <= 10:
            lg = batch[:, SIZE + I] - batch[:, I]
            rt = np.sqrt(np.sum(lg * lg, axis=1) + 2.0 * fuels[nxt])
            batch[:, SIZE + I] = batch[:, I] + rt[:, None] * opp_dir[None, :]
        if nxt >= 12:
            window.append(batch[:, WALL])
    errors = np.stack(window, axis=1)
    loss = abs(errors).max(axis=(1, 2)) + np.mean(errors * errors, axis=(1, 2)) / 0.02
    return int(np.argmin(loss))


def plan_directions(k0, s0_after_0, j, opp_idx):
    """Precompute rollout directions for d=1..10 from launch state immediately after d=0 write."""
    opp_dir = DIRECTIONS[opp_idx]
    z = state(k0, s0_after_0, j)
    picks = {0: opp_idx}
    for d in range(1, 11):
        z = STEP @ z
        idx = choose_rollout(z, d, DENSE_FUELS, opp_dir)
        picks[d] = idx
        lag = z[SIZE + I] - z[I]
        rd = float(np.sqrt(lag @ lag + 2.0 * DENSE_FUELS[d]))
        z[SIZE + I] = z[I] + rd * DIRECTIONS[idx]
    return picks


class Controller:
    """Causal per-history controller implementing all nine CB-003X arms."""

    def __init__(self, arm, k0, j):
        assert arm in ARMS
        self.arm = arm
        self.j = float(j)
        self.opp_idx = opposing_index(k0)
        self.opp_dir = DIRECTIONS[self.opp_idx]
        self.w_first = None
        self.w_last = None
        self.planned = None

    def step(self, d, k, s):
        """Return (new_slow, direction_idx_or_neg1, prescribed_or_realized_fuel)."""
        a = self.arm
        if a == 'sham' or d not in DENSE_TIMES:
            return s, -1, 0.0
        if a == 'single':
            if d != 0:
                return s, -1, 0.0
            return radius_write(k, s, self.opp_idx, BUDGET), self.opp_idx, BUDGET
        if a == 'sparse':
            if d not in SPARSE_FUELS:
                return s, -1, 0.0
            fuel = SPARSE_FUELS[d]
            return radius_write(k, s, self.opp_idx, fuel), self.opp_idx, fuel
        if a == 'w_f6':
            if d == 0:
                changed, idx, first = w_initial(k, s, self.j)
                self.w_first = float(first)
                return changed, int(idx), float(first)
            if d == 4:
                changed, idx, amount, last = w_second(k, s, self.j, self.w_first)
                self.w_last = float(last)
                return changed, int(idx), float(amount)
            if d == 6:
                changed, idx = w_finish(6, k, s, self.j, self.w_last)
                return changed, int(idx), float(self.w_last)
            return s, -1, 0.0
        if a == 'dense':
            fuel = float(DENSE_FUELS[d])
            return radius_write(k, s, self.opp_idx, fuel), self.opp_idx, fuel
        if a == 'dense_half':
            fuel = float(DENSE_HALF_FUELS[d])
            return radius_write(k, s, self.opp_idx, fuel), self.opp_idx, fuel
        if a == 'dense_distance':
            amp = float(DENSE_DIST_JUMPS[d])
            lag = (s - k)[I]
            jump = amp * self.opp_dir
            changed = s.copy()
            changed[I] = s[I] + jump
            realized_fuel = float(lag @ jump + 0.5 * (amp * amp))
            return changed, self.opp_idx, realized_fuel
        if a == 'dense_plan':
            fuel = float(DENSE_FUELS[d])
            if d == 0:
                changed = radius_write(k, s, self.opp_idx, fuel)
                self.planned = plan_directions(k, changed, self.j, self.opp_idx)
                return changed, self.opp_idx, fuel
            idx = self.planned[d]
            return radius_write(k, s, idx, fuel), idx, fuel
        if a == 'dense_live':
            fuel = float(DENSE_FUELS[d])
            if d == 0:
                return radius_write(k, s, self.opp_idx, fuel), self.opp_idx, fuel
            idx = choose_rollout(state(k, s, self.j), d, DENSE_FUELS, self.opp_dir)
            return radius_write(k, s, idx, fuel), idx, fuel
        raise AssertionError(a)
