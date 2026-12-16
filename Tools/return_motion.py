"""Post-grade motion accounting on the already selected start.

A term is necessary for a recorded decrease if dropping only its change
loses the solver's strict descent test. This is arithmetic on fixed endpoints.
It does not say which move a search with a different objective would choose.
"""
from collections import Counter
from math import fsum

import numpy as np

from check_twist_results import ca_rmsd

TERMS = ("clash", "polar", "internal", "lag")
DESCENT = 1.e-10
RMSD_TIE = 1.e-8


def _account(terms):
    """Several terms can be necessary together, or none individually."""
    necessary = [k for k in TERMS if fsum(terms[j] for j in TERMS if j != k) >= -DESCENT]
    decreasing = [k for k in TERMS if terms[k] < -DESCENT]
    # A unique necessary term can have helpers that also reduce the cost.
    sole = necessary[0] if len(necessary) == 1 else None
    driver = sole if decreasing == necessary else None
    return necessary, sole, driver


def motion(t, r, ref):
    """Four chronological steps with aligned CA RMSD and signed post-minus-pre costs.

    Slots and sweeps are zero-based. Width is anchor separation in sequence
    positions for a crankshaft. Other proposals retain their raw indices and
    have null width. A joint step has no single axis or angle in the ledger.
    """
    bb = np.asarray(t["bb"], float)
    ledger, trace, steps = (np.asarray(r[k], float) for k in ("moves", "trace", "steps"))
    if (bb.shape != ref.shape or bb.shape != (len(bb), 4, 3) or not len(bb)
            or ledger.shape != (4, 12+bb.size) or trace.shape != (97,) or steps.shape != (4, 3)
            or not all(np.isfinite(x).all() for x in (bb, ref, ledger, trace, steps))):
        raise ValueError("motion input layout or nonfinite values")

    before = ca_rmsd(bb, ref)
    rows = []
    for slot, row in enumerate(ledger):
        sweep = 3 + 8*slot
        i, j, theta, probes = row[:4].tolist()
        tries, peak, gain = steps[slot].tolist()
        moved = gain > 0.
        # Adjacent trace entries bracket this movement, after packing and
        # before any field update. The final ranking score omits lag.
        pre, post = row[4:8], row[8:12]
        cost_before, cost_after = fsum(pre), fsum(post)
        terms = dict(zip(TERMS, (post-pre).tolist(), strict=True))
        total = fsum(terms.values())
        a, b = trace[1+3*sweep:3+3*sweep]
        if max(abs(cost_before-a), abs(cost_after-b), abs(total+gain)) > 1.e-7:
            raise ValueError(f"motion cost mismatch at sweep {sweep}")

        frame = row[12:].reshape(bb.shape)
        if moved:
            if total >= -DESCENT or not b < a:
                raise ValueError(f"accepted motion without descent at sweep {sweep}")
        elif gain != 0. or not np.array_equal(pre, post) or not np.array_equal(frame, bb):
            raise ValueError(f"rejected motion changed state at sweep {sweep}")

        after = ca_rmsd(frame, ref)
        delta = after-before
        direction = "rejected"
        necessary, sole, driver = [], None, None
        if moved:
            direction = "outward" if delta > RMSD_TIE else "inward" if delta < -RMSD_TIE else "tie"
            necessary, sole, driver = _account(terms)
        rows.append(dict(slot=slot, sweep=sweep, i=int(i), j=int(j), theta=theta,
                         width=int(j-i) if j > 0 else None, probes=int(probes),
                         tries=int(tries), peak=peak, moved=moved, direction=direction,
                         before=before, after=after, delta=delta, cost_before=cost_before,
                         cost_after=cost_after, total=total, terms=terms, necessary=necessary,
                         sole_necessary=sole, sole_driver=driver))
        bb, before = frame, after
    if not np.array_equal(bb, r["bb"]):
        raise ValueError("last motion frame differs from returned backbone")
    return rows


def _summary(rows):
    """Count a sole driver only when no other term falls by more than DESCENT."""
    def counts(key):
        return {k: sum(row[key] == k for row in rows) for k in TERMS}

    return dict(count=len(rows), delta=fsum(row["delta"] for row in rows),
                total=fsum(row["total"] for row in rows),
                terms={k: fsum(row["terms"][k] for row in rows) for k in TERMS},
                necessary={k: sum(k in row["necessary"] for row in rows) for k in TERMS},
                sole_necessary=counts("sole_necessary"), sole_driver=counts("sole_driver"))


def aggregate(trials):
    """Pool steps descriptively. Rejections do not contribute to accepted ties."""
    if any(len(trial) != 4 for trial in trials):
        raise ValueError("expected four motion slots per start")
    accepted = [row for trial in trials for row in trial if row["moved"]]
    widths = Counter(str(row["width"]) for row in accepted if row["width"] is not None)
    sides = {s: _summary([row for row in accepted if row["direction"] == s])
             for s in ("outward", "inward", "tie")}
    return dict(trials=len(trials), slots=4*len(trials), accepted=len(accepted),
                rejected=4*len(trials)-len(accepted), widths=dict(widths), by_direction=sides,
                **{s: group["count"] for s, group in sides.items()})
