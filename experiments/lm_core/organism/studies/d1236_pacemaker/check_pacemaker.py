"""11.236 static checks of the pacemaker ALONE (pacemaker.py; no organism is built and no organism dynamics is run).
Expectations, written before the first run:
  P-C1  noise off, N = 64, OFF_CYCLES cycles (default 100,000), and N = 128, 2,000 cycles: every window has its
        as-built length exactly, gap (100, 0), race (600, 200), tune (200, 0), recall (600, 200), learn (600, 200)
        twice; no window hits its floor; the pacemaker's random stream is never drawn from.
  P-C2  noise on, N = 64, 3 streams x ON_CYCLES cycles (default 2,000 each): the realized coefficients of variation
        are within a tenth of sqrt(2 D / (omega^2 tau)), D = TEMP / N: cycle 0.0372, an 800-step window 0.0779, the
        tuning window 0.156, the gap 0.220, a 600-step head 0.0899, a recorded end 0.156; each mean length is within
        1% of its as-built length and the mean cycle within 0.5% of 3,500 steps; no window hits its floor.
  P-C3  the same at N = 128, the coefficients smaller by sqrt(2).
  P-C4  the cycle's pointer: a second race, and a learning run after the cycle's two, return None and are counted as
        held; asking for the tuning window before the race raises; a cycle cut short by the next begin() is counted.
  P-C5  a pickle round trip in the middle of a noisy run: the copy and the original give the same lengths afterwards.
Reported without a line: the share of learning runs whose recorded end starts before step 495 and before step 440
(the equilibrium-propagation windows settle by steps 440 to 495 of 800, 11.205 (a)). Expected from the normal
approximation: about 2 to 3% and 0.1 to 0.2% at N = 64, about 0.3% and near 0 at N = 128.
usage: check_pacemaker.py [OFF_CYCLES [ON_CYCLES]]   (exit status 0 only if P-C1 to P-C5 hold)"""
import json
import math
import pickle
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parents[4])]      # experiments/: the package by the studies' name
from lm_core.organism.body import DT, TEMP                     # noqa: E402
from lm_core.organism.organism import Timing                   # noqa: E402
from lm_core.organism.pacemaker import WINDOWS, Pacemaker      # noqa: E402

AS_BUILT = {"gap": (100, 0), "race": (600, 200), "tune": (200, 0), "recall": (600, 200), "learn": (600, 200)}


def cycle(pacemaker):
    pacemaker.begin()
    return [pacemaker.window(name) for name in WINDOWS]


def check_off(units, cycles):
    pacemaker = Pacemaker(Timing(), 105, 0, units=units, noise=False)
    stream = json.dumps(pacemaker._rng.bit_generator.state, default=str)
    wrong = 0
    for _ in range(cycles):
        wrong += int(any(got != AS_BUILT[name] for name, got in zip(WINDOWS, cycle(pacemaker))))
    untouched = stream == json.dumps(pacemaker._rng.bit_generator.state, default=str)
    res = {"units": units, "cycles": pacemaker.cycles, "cycles_with_a_wrong_length": wrong,
           "floored": pacemaker.floored, "stream_untouched": untouched, "phase_left": pacemaker.phase}
    return res, wrong == 0 and pacemaker.floored == 0 and untouched and pacemaker.cycles == cycles


def check_on(units, cycles):
    omega, d = 2.0 * math.pi / 35.0, TEMP / units
    expected = {label: math.sqrt(2.0 * d / (omega * omega * steps * DT)) for label, steps in
                (("cycle", 3500), ("race", 800), ("recall", 800), ("learn", 800), ("tune", 200), ("gap", 100),
                 ("learn, recorded end", 200), ("race, recorded end", 200), ("recall, recorded end", 200))}
    nominal = {"cycle": 3500, "race": 800, "recall": 800, "learn": 800, "tune": 200, "gap": 100,
               "learn, recorded end": 200, "race, recorded end": 200, "recall, recorded end": 200}
    pooled, heads, floored = {}, [], 0
    for seed in (105, 106, 107):
        pacemaker = Pacemaker(Timing(), seed, 0, units=units, noise=True)
        for _ in range(cycles):
            lengths = cycle(pacemaker)
            heads += [lengths[4][0], lengths[5][0]]
        floored += pacemaker.floored
        for label, entry in pacemaker._lengths.items():
            total = pooled.setdefault(label, [0, 0, 0])
            for i in range(3):
                total[i] += entry[i]
    rows, ok = {}, floored == 0
    for label, (n, total, squares) in sorted(pooled.items()):
        mean = total / n
        cv = math.sqrt(squares / n - mean * mean) / mean
        tolerance = 0.005 if label == "cycle" else 0.01
        good = abs(cv / expected[label] - 1.0) <= 0.10 and abs(mean / nominal[label] - 1.0) <= tolerance
        rows[label] = {"n": n, "mean": round(mean, 2), "cv": round(cv, 4), "cv_expected": round(expected[label], 4),
                       "holds": good}
        ok = ok and good
    head_mean = sum(heads) / len(heads)
    head_cv = math.sqrt(sum(h * h for h in heads) / len(heads) - head_mean ** 2) / head_mean
    head_expected = math.sqrt(2.0 * d / (omega * omega * 600 * DT))
    head_good = abs(head_cv / head_expected - 1.0) <= 0.10 and abs(head_mean / 600.0 - 1.0) <= 0.01
    rows["learn, head"] = {"n": len(heads), "mean": round(head_mean, 2), "cv": round(head_cv, 4),
                           "cv_expected": round(head_expected, 4), "holds": head_good}
    early = {"before_495": sum(h < 495 for h in heads) / len(heads), "before_440": sum(h < 440 for h in heads) / len(heads),
             "shortest_head": min(heads)}
    return {"units": units, "floored": floored, "lengths": rows, "recorded_end_starts_early": early}, ok and head_good


def check_pointer():
    pacemaker = Pacemaker(Timing(), 105, 0, noise=False)
    before = pacemaker.window("race")                       # no cycle open: held
    pacemaker.begin()
    seen = [pacemaker.window(name) for name in ("gap", "race", "race", "gap", "tune", "recall", "recall", "learn",
                                                "learn", "learn", "race", "tune")]
    extras = [seen[i] for i in (2, 3, 6, 9, 10, 11)]
    clocked = [seen[i] for i in (0, 1, 4, 5, 7, 8)]
    pacemaker.begin()
    pacemaker.window("gap")
    try:
        pacemaker.window("tune")
        raised = False
    except RuntimeError:
        raised = True
    pacemaker.begin()                                       # the open cycle is cut short
    res = {"held_before_any_cycle": before is None, "extras_are_none": all(e is None for e in extras),
           "clocked_as_built": clocked == [AS_BUILT[name] for name in WINDOWS], "skip_raises": raised,
           "held": pacemaker.held, "cut": pacemaker.cut, "cycles": pacemaker.cycles}
    ok = (before is None and res["extras_are_none"] and res["clocked_as_built"] and raised and pacemaker.cut == 1
          and pacemaker.cycles == 1 and pacemaker.held == {"race": 3, "gap": 1, "recall": 1, "learn": 1, "tune": 1})
    return res, ok


def check_pickle():
    pacemaker = Pacemaker(Timing(), 105, 3, noise=True)
    for _ in range(7):
        cycle(pacemaker)
    pacemaker.begin()
    pacemaker.window("gap")
    pacemaker.window("race")                                # mid-cycle, with unused noise rows waiting
    copy = pickle.loads(pickle.dumps(pacemaker))
    rest = [name for name in WINDOWS[2:]]
    same = [pacemaker.window(n) for n in rest] == [copy.window(n) for n in rest]
    same = same and all(cycle(pacemaker) == cycle(copy) for _ in range(40))
    return {"same_after_round_trip": same, "cycles": pacemaker.cycles}, same and pacemaker.cycles == 48


def main():
    off_cycles = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    on_cycles = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    out, holds = {}, {}
    out["P-C1 N64"], a = check_off(64, off_cycles)
    out["P-C1 N128"], b = check_off(128, 2000)
    holds["P-C1"] = a and b
    out["P-C2"], holds["P-C2"] = check_on(64, on_cycles)
    out["P-C3"], holds["P-C3"] = check_on(128, on_cycles)
    out["P-C4"], holds["P-C4"] = check_pointer()
    out["P-C5"], holds["P-C5"] = check_pickle()
    print(json.dumps(out, indent=1))
    for line, ok in holds.items():
        print(line, "holds" if ok else "FAILS")
    print("the pacemaker's static checks", "HOLD" if all(holds.values()) else "FAIL")
    return 0 if all(holds.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
