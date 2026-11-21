"""
THE PACEMAKER: a noisy clock that times the windows of a presentation
======================================================================

As built, the organism's computer counts steps: 100 for the gap, 800 for the race, and so on (organism.py, Timing).
The pacemaker replaces the count with a physical clock (DESIGN 11.210, built in 11.236). It is OFF unless the organism
is made with `pacemaker=N`; with it off nothing in this file runs.

THE CLOCK
---------

N Stuart-Landau units, each  dz/dt = (MU + i omega - |z|^2) z + COUPLING (mean of z - z) + noise.

    MU = 1          each unit alone settles at amplitude 1
    COUPLING = 5    every unit is pulled toward the cluster's mean, so the units stay locked together
    omega           one turn of the mean phase per presentation (35 time units on the cycle "exact")
    noise           the substrate's own temperature: each step adds N(0, 2 TEMP DT) to each part of each unit, from
                    the pacemaker's own random stream

It is integrated with the substrate's step DT (Euler-Maruyama). Nothing couples it to the substrate, and nothing in
the substrate acts back on it.

THE WINDOWS
-----------

A cycle is one turn of the cluster's mean phase. The windows of a presentation end at THRESHOLDS on that phase, each
crossed by first passage: once the phase has reached a threshold the window is over, even if the noise carries the
phase back below it (a gate does not flicker). The thresholds sit at half steps of the as-built schedule:

    window     as-built steps      thresholds (in steps of the 3,500-step cycle, minus one half)
    gap        100                 100
    race       600 + 200           700 (the recorded end starts), 900
    tune       200                 1,100
    recall     600 + 200           1,700, 1,900
    learn      600 + 200           2,500, 2,700
    learn      600 + 200           3,300, 3,500

The recorded end of a race, a recall or a learning run has its own threshold. So every boundary the organism uses is
read off the one broadcast phase, and none is counted back from a window's end.

WITH THE NOISE OFF every window keeps its as-built length exactly, cycle after cycle (omega is set so that one Euler
step turns the phase by exactly one 3,500th of a turn; see Pacemaker.__init__). That is the pacemaker's twin: the
organism with a noiseless pacemaker must equal the cycle "exact" bit for bit.

WITH THE NOISE ON the mean phase diffuses at D = TEMP / (r^2 N), and a window of length tau varies with a coefficient
of variation sqrt(2 D / (omega^2 tau)): for N = 64 about 0.08 on an 800-step window, 0.16 on the tuning window, 0.22
on the gap, and 0.037 on the whole cycle (11.205 (a), 11.210).

WHAT THE ORGANISM'S COMPUTER STILL DOES (scaffolds, named in 11.210)
--------------------------------------------------------------------

- It advances the pacemaker ahead of the substrate: it runs the cluster to the next threshold, counts the steps, and
  then runs the substrate for that many steps. Because nothing couples the two, this gives the same result as stepping
  them side by side.
- EXTRA windows hold the pacemaker. A presentation's cycle has one gap, one race, one tuning window, one recall and
  two learning runs. Any further window (a second race after a rejection, the sibling search, the refile search, a
  replay) keeps its as-built length while the pacemaker stands still.
- The organism is still called once per item, and each call starts a cycle. If a call arrives before the last cycle
  finished (gate.observe, when no register accepted the cue, runs no learning runs), the new cycle starts from the
  phase the clock has at that moment. Such cuts are counted.
"""
from __future__ import annotations

import math

import numpy as np
from numba import njit

from .body import DT, TEMP

UNITS = 64              # the cluster's size (11.210; 128 is the named fallback)
MU = 1.0                # each unit's growth rate: amplitude 1 on its own
COUPLING = 5.0          # mean-field coupling: the units stay locked
WINDOWS = ("gap", "race", "tune", "recall", "learn", "learn")     # one cycle, in order
RECORDED = ("race", "recall", "learn")      # windows with a recorded end: two thresholds each
NOISE_ROWS = 512        # noise is drawn this many steps at a time; unused rows wait for the next window
MAX_TURNS = 4           # a threshold not reached within this many nominal cycles is an error


# No numba cache here, on purpose. A cached kernel is stored under the name its module was imported by, and this package
# is imported by two names (lm_core.organism by the studies, experiments.lm_core.organism by other tools): a cache
# written under one name fails to load under the other. The kernel compiles in about a second.
@njit(nogil=True)
def _run_to(zr, zi, phase, level, limit, noise, row, noisy, omega, noise_size):
    """Step the cluster until its mean phase (unwrapped, since the cycle's onset) reaches `level`, for at most `limit`
    steps, or until the noise rows run out. zr, zi (the units' real and imaginary parts) are changed in place.
    Returns (steps taken, the phase, the next unused noise row)."""
    n = zr.shape[0]
    rows = noise.shape[0]
    mean_r, mean_i = 0.0, 0.0
    for j in range(n):
        mean_r += zr[j]
        mean_i += zi[j]
    mean_r /= n
    mean_i /= n
    steps = 0
    while phase < level and steps < limit:
        if noisy and row >= rows:
            break
        new_r, new_i = 0.0, 0.0
        for j in range(n):
            a, b = zr[j], zi[j]
            growth = MU - (a * a + b * b)
            da = growth * a - omega * b + COUPLING * (mean_r - a)
            db = growth * b + omega * a + COUPLING * (mean_i - b)
            a += DT * da
            b += DT * db
            if noisy:
                a += noise_size * noise[row, j]
                b += noise_size * noise[row, n + j]
            zr[j], zi[j] = a, b
            new_r += a
            new_i += b
        if noisy:
            row += 1
        new_r /= n
        new_i /= n
        # the mean's turn in this step, between -pi and pi: the angle of (new mean) x conj(old mean)
        phase += math.atan2(new_i * mean_r - new_r * mean_i, new_r * mean_r + new_i * mean_i)
        mean_r, mean_i = new_r, new_i
        steps += 1
    return steps, phase, row


class Pacemaker:
    """One pacemaker (the text at the top of this file). The organism asks it, window by window, how many steps the
    window lasts.

    timing      the organism's Timing: the as-built schedule the thresholds are set from
    seed, tag   the organism's seed and noise tag; the pacemaker's own stream is [seed, 507, tag]
    units       the cluster's size N
    noise       False: no noise at all, and nothing is drawn (the twin)
    """

    def __init__(self, timing, seed=None, tag=0, *, units=UNITS, noise=True):
        if int(units) != units or units < 2:
            raise ValueError(f"the pacemaker needs a whole number of units, at least 2 (got {units!r})")
        self.units = int(units)
        self.noise = bool(noise)
        # The thresholds, in steps of the as-built cycle: one at each window's end and one where a recorded end starts.
        # The floors: a window lasts at least one step, a recorded end at least one record.
        lengths = {"gap": timing.gap, "race": timing.race, "tune": timing.tune, "recall": timing.recall,
                   "learn": timing.learn}
        ends, floors, start = [], [], 0
        for name in WINDOWS:
            if name in RECORDED:
                ends.append((start + lengths[name] - timing.record, start + lengths[name]))
                floors.append((1, timing.record_every))
            else:
                ends.append((start + lengths[name],))
                floors.append((1,))
            start += lengths[name]
        self.cycle_steps = start
        turn = 2.0 * math.pi / self.cycle_steps             # the phase one as-built step is worth
        self._levels = [tuple((s - 0.5) * turn for s in window) for window in ends]
        self._floors = floors
        self._record_every = timing.record_every            # `timed` below (11.343)
        # OMEGA. One Euler step multiplies a locked, noiseless cluster by 1 + DT (MU - r^2) + i omega DT. At the radius
        # where that factor has size 1 the step turns the phase by asin(omega DT). So omega = sin(turn) / DT makes one
        # step exactly one cycle_steps-th of a turn, and r0 below is that radius. (omega = turn / DT would run each
        # cycle short by 5e-7 of itself: half a step after about 260 cycles, and the twin would break.)
        self.omega = math.sin(turn) / DT
        r0 = math.sqrt(MU + (1.0 - math.cos(turn)) / DT)
        self.zr, self.zi = np.full(self.units, r0), np.zeros(self.units)
        self.phase = 0.0                                    # the mean phase since this cycle's onset
        self.position = len(WINDOWS)                        # the cycle's next window; len(WINDOWS): no cycle is open
        self._noise_size = math.sqrt(2.0 * TEMP * DT)       # the substrate's own, at temperature scale 1
        self._rng = np.random.default_rng([0 if seed is None else int(seed), 507, int(tag)])
        self._rows, self._row = np.empty((0, 2 * self.units)), 0
        self.cycles = 0             # cycles completed
        self.cut = 0                # cycles a new presentation cut short
        self.floored = 0            # windows the noise would have made shorter than their floor
        self.held = {}              # extra windows, by name: the pacemaker stood still
        self._lengths = {}          # label -> [number, sum, sum of squares] of realized lengths, in steps
        self._cycle_length = 0

    def begin(self):
        """A presentation starts: open a cycle. If the last cycle did not finish, the new one starts from the phase
        the clock has now (the units are not touched), and the cut is counted."""
        if self.position < len(WINDOWS):
            self.cut += 1
            self.phase = 0.0
        self.position, self._cycle_length = 0, 0

    def window(self, name):
        """The organism is about to run the window `name`. Returns its lengths in steps as (before the recorded end,
        the recorded end); the gap and the tuning window return (length, 0). Returns None for an EXTRA window, one
        the cycle no longer has: it keeps its as-built length and the pacemaker is held. Raises if the cycle expects
        an earlier window first (the presentation skipped one)."""
        if name not in WINDOWS:
            raise ValueError(f"the pacemaker has no window named {name!r}")
        if name not in WINDOWS[self.position:]:
            self.held[name] = self.held.get(name, 0) + 1
            return None
        if WINDOWS[self.position] != name:
            raise RuntimeError(f"the pacemaker's cycle expects the {WINDOWS[self.position]} window next, but the "
                               f"organism asked for {name}: a window was skipped")
        parts = [self._to_threshold(level, floor)
                 for level, floor in zip(self._levels[self.position], self._floors[self.position])]
        self._note(name, sum(parts))
        if name in RECORDED:
            self._note(name + ", recorded end", parts[1])
        self._cycle_length += sum(parts)
        self.position += 1
        if self.position == len(WINDOWS):                   # the turn is complete: the next cycle's phase starts here
            self.phase -= 2.0 * math.pi
            self.cycles += 1
            self._note("cycle", self._cycle_length)
        return (parts[0], parts[1]) if name in RECORDED else (parts[0], 0)

    def timed(self, label, start, nominal, record):
        """THE TURN'S OWN COUNT (organism.py, `one_turn`; DESIGN 11.343). A window of `nominal` as-built steps, the last
        `record` of them its recorded end, that begins `start` as-built steps into the turn. Its thresholds sit where
        the as-built schedule would put them: at start + nominal - record and at start + nominal, less one half. For
        the cycle's own windows in their own order these are the thresholds of `window`. Returns (before the recorded
        end, the recorded end). A window that ends at the turn's end completes the cycle."""
        turn = 2.0 * math.pi / self.cycle_steps
        end = start + nominal
        if record:
            parts = [self._to_threshold((end - record - 0.5) * turn, 1),
                     self._to_threshold((end - 0.5) * turn, self._record_every)]
        else:
            parts = [self._to_threshold((end - 0.5) * turn, 1)]
        self._note(label, sum(parts))
        if record:
            self._note(label + ", recorded end", parts[1])
        self._cycle_length += sum(parts)
        if end >= self.cycle_steps:                         # the turn is complete: the next cycle's phase starts here
            self.position = len(WINDOWS)
            self.phase -= 2.0 * math.pi
            self.cycles += 1
            self._note("cycle", self._cycle_length)
        return (parts[0], parts[1]) if record else (parts[0], 0)

    def _to_threshold(self, level, floor):
        """Run the cluster to its first passage of `level`, for at least `floor` steps. Returns the steps taken."""
        steps = self._advance(level, MAX_TURNS * self.cycle_steps)
        if self.phase < level:
            raise RuntimeError(f"the pacemaker did not reach its threshold in {MAX_TURNS} nominal cycles")
        if steps < floor:
            self.floored += 1
            steps += self._advance(math.inf, floor - steps)
        return steps

    def _advance(self, level, limit):
        """Step the cluster until its phase reaches `level`, for at most `limit` steps. Returns the steps taken."""
        steps = 0
        while self.phase < level and steps < limit:
            if self.noise and self._row >= len(self._rows):
                self._rows, self._row = self._rng.standard_normal((NOISE_ROWS, 2 * self.units)), 0
            done, self.phase, self._row = _run_to(self.zr, self.zi, self.phase, level, limit - steps, self._rows,
                                                  self._row, self.noise, self.omega, self._noise_size)
            steps += done
        return steps

    def _note(self, label, steps):
        entry = self._lengths.setdefault(label, [0, 0, 0])
        entry[0] += 1
        entry[1] += int(steps)
        entry[2] += int(steps) * int(steps)

    def report(self):
        """The counts, and the realized lengths in steps: label -> their number, mean and coefficient of variation."""
        lengths = {}
        for label, (n, total, squares) in self._lengths.items():
            mean = total / n
            lengths[label] = {"n": n, "mean": mean, "cv": math.sqrt(max(squares / n - mean * mean, 0.0)) / mean}
        return {"units": self.units, "noise": self.noise, "cycles": self.cycles, "cut": self.cut,
                "floored": self.floored, "held": dict(self.held), "lengths": lengths}
