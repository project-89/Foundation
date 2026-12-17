"""Exploratory. Read completed trajectories without changing any registered outcome."""
import sys
from pathlib import Path

import numpy as np

from free_latch import initial
from latch_outcomes import EPS, evaluate
from partner_physics import FSCALE
from port_study import get, put
from reversible_swivel import SAMPLES, seat
from standby_power import FRACTIONS, name, PRIMARY
from standby_results import DELAYS, scores
from standby_study import PREV, probe_key, unpack


def departures(arm, n):
    exit_step = np.full(n, 48*arm["ticks"]+1)
    for step, i, contact in arm["events"]:
        if step < exit_step[i]:
            exit_step[i] = step
    return exit_step


def inspect(folder):
    motions, summary = get(folder/"motions.json.gz"), get(folder/"results.json")
    probes = get(folder/"probes.json.gz")
    anchor = get(PREV/"alternatives.json.gz")
    seed, par, _ = unpack(motions["rows"])
    n = len(seed)
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    output = {}
    for key in ("primary", "fine"):
        report = summary[key]
        arms = motions[key]["arms"]
        base = arms["passive"]
        start = np.asarray(motions[key]["start"])
        first = seat(start[:, :3])-1
        base_end = np.array(report["codes"]["passive"])
        natural = departures(base, n)
        before = np.array(SAMPLES)[None, :]*base["ticks"] <= natural[:, None]
        # Exclude the two funded link coordinates but include incumbent K.
        structural = np.ones((n, 19), dtype=bool)
        structural[:, 10:13] = np.eye(3)[first]
        leave = {}
        for k, arm in arms.items():
            if k.split("_")[0] not in ("rivals", "one", "late"):
                continue
            turn = departures(arm, n)
            end = np.array(report["codes"][k])
            delta = abs(np.asarray(arm["states"])-np.asarray(base["states"]))
            leave[k] = dict(exit_changes=(turn != natural).sum(),
                max_pre_exit_change=delta[before[:, :, None] & structural[:, None, :]].max(),
                code_changes=(base_end != end).sum(),
                different_stable=((base_end > 0) & (end > 0) & (base_end != end)).sum(),
                gained_seat=((base_end == 0) & (end > 0)).sum(),
                lost_seat=((base_end > 0) & (end == 0)).sum())
        cap, f = evaluate(np.asarray(anchor[key])[:, :1, -1], par)
        ref = cap[:, 0, 0], f[:, 0]
        details = {}
        for t in DELAYS:
            levels = (PRIMARY, 1.) if key == "fine" else FRACTIONS
            hold = np.array(report["records"]["stay"]["margin"])
            values = []
            for frac in levels:
                packet = probes[key][probe_key(t, frac)]
                ceiling, gap, _ = scores(np.array(packet["states"])[:, :, 1:], par, ref, c0)
                work = np.array(packet["work"])
                # Both rivals must be restored to the same terminal stores.
                # Time-varying nonnegative supply must pay at least this much.
                impulse = work*3*(-np.expm1(-t/3))/t
                def viable(cost):
                    m = np.minimum(ceiling, (gap-cost[:, None])/FSCALE)
                    hurdle = np.maximum.reduce((np.zeros(n), m[:, 0], hold))
                    return m[:, 1:].max(axis=1) > hurdle+EPS
                full = viable(work)
                if full.sum() != report["probes"][probe_key(t, frac)]["paid"]["useful"]:
                    raise ValueError("probe recount")
                # A ceiling on prices for beating the unfunded incumbent and zero.
                # This omits the extra funded-incumbent hurdle.
                floor = np.maximum(0., hold)[:, None]
                tolerable = np.where(ceiling[:, 1:] > floor+EPS,
                                     (gap[:, 1:]-floor*FSCALE)/work[:, None], 0.)
                price = np.maximum(tolerable.max(axis=1), 0.)
                values.append((viable(np.zeros(n)), full, viable(impulse), price))
                details[probe_key(t, frac)] = dict(full_work_mean=work.mean(), last_instant_mean=impulse.mean(),
                    last_instant_useful=values[-1][2].sum(), free=values[-1][0].sum(),
                    max_price_upper=price.max(), median_positive_price=np.median(price[price>0]) if price.max()>0 else None)
            union = np.stack(values)
            details[f"{t}_any"] = dict(free=np.any(union[:, 0], axis=0).sum(),
                paid=np.any(union[:, 1], axis=0).sum(), impulse=np.any(union[:, 2], axis=0).sum())
        output[key] = dict(departures=leave, pricing=details)
    return output


if __name__ == "__main__":
    put(Path(sys.argv[2]), inspect(Path(sys.argv[1])))
